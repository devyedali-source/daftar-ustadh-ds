package com.elyedali.daftarustadh.ui

import android.annotation.SuppressLint
import android.content.Context
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.viewinterop.AndroidView
import com.elyedali.daftarustadh.data.DocType
import com.elyedali.daftarustadh.data.QuranText
import com.elyedali.daftarustadh.data.SubjectNames
import org.json.JSONObject
import java.util.Calendar

/**
 * رأس ورقة «تحريراتي»: يُحفظ JSON في الوثيقة، وآخر رأس مستعمل يُقترح للورقة الجديدة.
 * number/place/director/lang لتحريرات الإدارة (رقم المراسلة، مكان التحرير، اسم المدير، لغة الوثيقة).
 */
data class DocHead(
    val school: String = "",
    val cls: String = "",
    val teacher: String = "",
    val date: String = "",
    val duration: String = "",
    val number: String = "",
    val place: String = "",
    val director: String = "",
    val lang: String = ""
) {
    fun toJson(): String = JSONObject().put("school", school).put("cls", cls).put("teacher", teacher)
        .put("date", date).put("duration", duration).put("number", number).put("place", place)
        .put("director", director).put("lang", lang).toString()

    companion object {
        fun parse(s: String): DocHead = try {
            val o = JSONObject(s)
            DocHead(o.optString("school"), o.optString("cls"), o.optString("teacher"), o.optString("date"), o.optString("duration"),
                o.optString("number"), o.optString("place"), o.optString("director"), o.optString("lang"))
        } catch (e: Exception) { DocHead() }
    }
}

/** بيانات المؤسسة لتحريرات الإدارة (الرأسية الرسمية). */
data class AdminInfo(val schoolName: String, val wilayaAr: String, val wilayaFr: String, val schoolNameFr: String = "")

/** لغة الورقة: المواد التي تُدرَّس بالفرنسية فرنسية، والإنجليزية إنجليزية، وغيرها عربية. */
enum class DocLang { AR, FR, EN;
    companion object {
        /** لغة وثيقة الإدارة: يختارها المدير (عربية افتراضيًا). */
        fun ofAdmin(head: DocHead): DocLang = if (head.lang == "fr") FR else AR
        /** لغة ورقة الأستاذ: لغة الورقة المحفوظة في رأسها إن وُجدت (موضوع رسمي قديم بالعربية مثلا)، وإلا لغة المادة. */
        fun forDoc(subjectCode: String, frUi: Boolean, head: DocHead): DocLang = when (head.lang) {
            "ar" -> AR; "fr" -> FR; "en" -> EN; else -> of(subjectCode, frUi)
        }
        fun of(subjectCode: String, frUi: Boolean): DocLang = when {
            subjectCode == "ANG" -> EN
            subjectCode in SubjectNames.TAUGHT_IN_FRENCH -> FR
            subjectCode.isBlank() && frUi -> FR
            else -> AR
        }
    }
}

enum class DocMode { EDIT, VIEW, PRINT }

object DocSheet {
    fun typeLabel(type: String, lang: DocLang): String = when (lang) {
        DocLang.AR -> when (type) { DocType.TEST -> "اختبار"; DocType.EXAM -> "امتحان"; DocType.SERIES -> "سلسلة تمارين"
            DocType.LESSON -> "درس"; DocType.REQUEST -> "طلب"; DocType.ANNOUNCE -> "إعلان"; DocType.CIRCULAR -> "منشور"
            DocType.NOTE -> "مذكرة مصلحة"; DocType.CONVOCATION -> "استدعاء"; DocType.MINUTES -> "محضر"; DocType.LETTER -> "مراسلة"; else -> "" }
        DocLang.FR -> when (type) { DocType.TEST -> "Devoir"; DocType.EXAM -> "Composition"; DocType.SERIES -> "Série d'exercices"
            DocType.LESSON -> "Cours"; DocType.REQUEST -> "Demande"; DocType.ANNOUNCE -> "Avis"; DocType.CIRCULAR -> "Circulaire"
            DocType.NOTE -> "Note de service"; DocType.CONVOCATION -> "Convocation"; DocType.MINUTES -> "Procès-verbal"; DocType.LETTER -> "Correspondance"; else -> "" }
        DocLang.EN -> when (type) { DocType.TEST -> "Test"; DocType.EXAM -> "Exam"; DocType.SERIES -> "Exercises"
            DocType.LESSON -> "Lesson"; DocType.REQUEST -> "Request"; DocType.ANNOUNCE -> "Announcement"; DocType.CIRCULAR -> "Circular"
            DocType.NOTE -> "Memo"; DocType.CONVOCATION -> "Notice of meeting"; DocType.MINUTES -> "Minutes"; DocType.LETTER -> "Letter"; else -> "" }
    }

    private val MONTHS_AR = listOf("يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر")
    private val MONTHS_FR = listOf("Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre")
    private val MONTHS_EN = listOf("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")

    /** تاريخ الورقة المقترح: الشهر والسنة بلغة الورقة (مثل: Novembre 2026). */
    fun monthYear(lang: DocLang, now: Calendar = Calendar.getInstance()): String {
        val m = now.get(Calendar.MONTH)
        val name = when (lang) { DocLang.AR -> MONTHS_AR[m]; DocLang.FR -> MONTHS_FR[m]; DocLang.EN -> MONTHS_EN[m] }
        return "$name ${now.get(Calendar.YEAR)}"
    }

    /** آيات مرجع «س:آ-آ» من المصحف المحفوظ: {s: اسم السورة، v: [{a، t}]}، أو null. */
    fun quranJson(context: Context, ref: String): JSONObject? {
        val m = Regex("""^\s*(\d+)\s*:\s*(\d+)\s*(?:-\s*(\d+))?\s*$""").find(ref) ?: return null
        val su = m.groupValues[1].toIntOrNull() ?: return null
        val a1 = m.groupValues[2].toIntOrNull() ?: return null
        val a2 = m.groupValues[3].toIntOrNull() ?: a1
        val ayat = try { QuranText.ayat(context, su, a1, a2) } catch (e: Exception) { emptyList() }
        if (ayat.isEmpty()) return null
        val suras = try { QuranText.suraNames(context) } catch (e: Exception) { emptyList() }
        return JSONObject().put("s", "سورة " + suras.getOrElse(su - 1) { "" })
            .put("v", org.json.JSONArray(ayat.map { (a, t) -> JSONObject().put("a", a).put("t", t) }))
    }

    /**
     * صفحة HTML كاملة للورقة: للكتابة عليها مباشرة (EDIT)، أو للتصفح (VIEW)، أو للـPDF (PRINT).
     * تستعمل KaTeX ورسم المنحنيات وخط المصحف من assets/doc.
     */
    fun html(
        context: Context,
        type: String, title: String, body: String, images: String, head: DocHead,
        subjectName: String?, lang: DocLang, stampLines: List<String>, mode: DocMode, stampEmpty: String = "",
        admin: AdminInfo? = null
    ): String {
        // الآيات المشار إليها في الورقة تُؤخذ من نص المصحف المحفوظ في التطبيق
        val quran = JSONObject()
        (QuranText.REF.findAll(body).map { "${it.groupValues[1]}:${it.groupValues[2]}-${it.groupValues[3].ifBlank { it.groupValues[2] }}" } +
            QuranText.REF_HTML.findAll(body).map { it.groupValues[1] }).distinct().forEach { ref ->
            quranJson(context, ref)?.let { quran.put(ref, it) }
        }
        val labels = when (lang) {
            DocLang.AR -> JSONObject().put("teacher", "الأستاذ:").put("subject", "المادة:").put("duration", "المدة:").put("cls", "القسم:")
            DocLang.FR -> JSONObject().put("teacher", "Prof :").put("subject", "Matière :").put("duration", "Durée :").put("cls", "Classe :")
            DocLang.EN -> JSONObject().put("teacher", "Teacher:").put("subject", "Subject:").put("duration", "Duration:").put("cls", "Class:")
        }
        val signature = when (lang) {
            DocLang.AR -> "توقيع الأستاذ"; DocLang.FR -> "Signature du professeur"; DocLang.EN -> "Teacher's signature"
        }
        val imgs = try { if (images.isBlank()) JSONObject() else JSONObject(images) } catch (e: Exception) { JSONObject() }
        val doc = JSONObject()
            .put("mode", mode.name.lowercase())
            .put("title", title).put("typeLabel", typeLabel(type, lang)).put("subject", subjectName ?: "")
            .put("labels", labels).put("signature", signature).put("stampEmpty", stampEmpty)
            .put("head", JSONObject(head.copy(duration = if (DocType.timed(type)) head.duration else "").toJson()))
            .put("body", body).put("images", imgs)
            .put("stamp", org.json.JSONArray(stampLines))
            // الاختبار والامتحان ورقة للطالب: اسم الأستاذ في الرأسية فقط، بلا طابع ولا توقيع في الأسفل
            .put("noStamp", com.elyedali.daftarustadh.data.DocType.timed(type))
            .put("quran", quran)
        if (admin != null) {
            val fr = lang == DocLang.FR
            doc.put("admin", JSONObject()
                .put("ar", org.json.JSONArray(com.elyedali.daftarustadh.pdf.OfficialHeader.AR))
                .put("fr", org.json.JSONArray(com.elyedali.daftarustadh.pdf.OfficialHeader.FR))
                .put("seal", sealBase64(context))
                .put("school", if (fr) admin.schoolNameFr.ifBlank { admin.schoolName } else admin.schoolName)
                .put("wilaya", if (fr) admin.wilayaFr.ifBlank { admin.wilayaAr } else admin.wilayaAr)
                .put("labels", if (fr) JSONObject().put("school", "Établissement :").put("wilaya", "Wilaya :").put("number", "N° :")
                    .put("place", "Fait à").put("at", "le").put("director", "Le Directeur").put("year", "Année scolaire :")
                    else JSONObject().put("school", "المؤسسة:").put("wilaya", "الولاية:").put("number", "الرقم:")
                    .put("place", "حرر في").put("at", "بتاريخ").put("director", "المدير").put("year", "السنة الدراسية:")))
        }
        val dir = if (lang == DocLang.AR) "rtl" else "ltr"
        val code = when (lang) { DocLang.AR -> "ar"; DocLang.FR -> "fr"; DocLang.EN -> "en" }
        // على الهاتف: الصفحة بعرض ورقة A4 كاملة (تُصغَّر لتظهر كلها، وتُكبَّر بالأصابع)
        val viewport = if (mode == DocMode.PRINT) "width=device-width, initial-scale=1" else "width=820, user-scalable=yes"
        val page = if (mode == DocMode.PRINT) "<style>@page { size: A4; margin: 12mm 12mm 14mm 12mm; }</style>" else ""
        // JSONObject يكتب «</» بـ «<\/» فلا يُغلق السكربت مبكرًا
        return """<!DOCTYPE html><html lang="$code" dir="$dir"><head><meta charset="utf-8">
<meta name="viewport" content="$viewport">
<link rel="stylesheet" href="katex.min.css"><link rel="stylesheet" href="doc.css">$page
<script src="katex.min.js"></script><script src="mhchem.min.js"></script><script src="auto-render.min.js"></script><script src="plot.js"></script>
</head><body><div id="doc"></div>
<script>window.DOC = $doc;</script><script src="doc.js"></script></body></html>"""
    }

    const val BASE_URL = "file:///android_asset/doc/"

    @Volatile private var seal: String? = null
    /** شعار الجمهورية (للرأسية الرسمية لتحريرات الإدارة)، مصغرًا. */
    fun sealBase64(context: Context): String = seal ?: synchronized(this) {
        seal ?: try {
            val bmp = android.graphics.BitmapFactory.decodeResource(context.resources, com.elyedali.daftarustadh.R.drawable.img_mauritania_seal)
            val small = android.graphics.Bitmap.createScaledBitmap(bmp, 220, (220f * bmp.height / bmp.width).toInt().coerceAtLeast(1), true)
            val out = java.io.ByteArrayOutputStream()
            small.compress(android.graphics.Bitmap.CompressFormat.PNG, 100, out)
            android.util.Base64.encodeToString(out.toByteArray(), android.util.Base64.NO_WRAP)
        } catch (e: Exception) { "" }.also { seal = it }
    }
}

/** تصفح الورقة وقراءتها كما ستُطبع: ورقة A4 كاملة، تُكبَّر وتُصغَّر بالأصابع. */
@SuppressLint("SetJavaScriptEnabled")
@Composable
fun DocSheetPreview(html: String, modifier: Modifier = Modifier) {
    AndroidView(modifier = modifier, factory = { ctx ->
        WebView(ctx).apply { setupSheet(this) }
    }, update = { w ->
        if (w.tag != html) {
            w.tag = html
            w.loadDataWithBaseURL(DocSheet.BASE_URL, html, "text/html", "utf-8", null)
        }
    })
}

/** إعدادات صفحة الورقة في WebView: عرض الورقة كاملة أولًا، والتكبير بالأصابع. */
@SuppressLint("SetJavaScriptEnabled")
fun setupSheet(w: WebView) {
    w.settings.javaScriptEnabled = true
    w.settings.allowFileAccess = false
    w.settings.builtInZoomControls = true
    w.settings.displayZoomControls = false
    w.settings.useWideViewPort = true
    w.settings.loadWithOverviewMode = true
    w.settings.textZoom = 100
    w.webViewClient = WebViewClient()
    w.setBackgroundColor(android.graphics.Color.rgb(0x8d, 0x8d, 0x8d))
}
