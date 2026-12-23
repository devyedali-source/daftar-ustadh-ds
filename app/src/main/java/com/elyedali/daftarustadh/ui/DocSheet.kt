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

/** رأس ورقة «تحريراتي»: يُحفظ JSON في الوثيقة، وآخر رأس مستعمل يُقترح للورقة الجديدة. */
data class DocHead(
    val school: String = "",
    val cls: String = "",
    val teacher: String = "",
    val date: String = "",
    val duration: String = ""
) {
    fun toJson(): String = JSONObject().put("school", school).put("cls", cls).put("teacher", teacher)
        .put("date", date).put("duration", duration).toString()

    companion object {
        fun parse(s: String): DocHead = try {
            val o = JSONObject(s)
            DocHead(o.optString("school"), o.optString("cls"), o.optString("teacher"), o.optString("date"), o.optString("duration"))
        } catch (e: Exception) { DocHead() }
    }
}

/** لغة الورقة: المواد التي تُدرَّس بالفرنسية فرنسية، والإنجليزية إنجليزية، وغيرها عربية. */
enum class DocLang { AR, FR, EN;
    companion object {
        fun of(subjectCode: String, frUi: Boolean): DocLang = when {
            subjectCode == "ANG" -> EN
            subjectCode in SubjectNames.TAUGHT_IN_FRENCH -> FR
            subjectCode.isBlank() && frUi -> FR
            else -> AR
        }
    }
}

object DocSheet {
    fun typeLabel(type: String, lang: DocLang): String = when (lang) {
        DocLang.AR -> when (type) { DocType.TEST -> "اختبار"; DocType.EXAM -> "امتحان"; DocType.SERIES -> "سلسلة تمارين"
            DocType.LESSON -> "درس"; DocType.REQUEST -> "طلب"; else -> "" }
        DocLang.FR -> when (type) { DocType.TEST -> "Devoir"; DocType.EXAM -> "Composition"; DocType.SERIES -> "Série d'exercices"
            DocType.LESSON -> "Cours"; DocType.REQUEST -> "Demande"; else -> "" }
        DocLang.EN -> when (type) { DocType.TEST -> "Test"; DocType.EXAM -> "Exam"; DocType.SERIES -> "Exercises"
            DocType.LESSON -> "Lesson"; DocType.REQUEST -> "Request"; else -> "" }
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

    /**
     * صفحة HTML كاملة للورقة (معاينة في التطبيق أو PDF): تستعمل KaTeX ورسم المنحنيات من assets/doc.
     * screen = للمعاينة على الهاتف (هوامش داخلية)، وإلا للطباعة (هوامش صفحة A4).
     */
    fun html(
        context: Context,
        type: String, title: String, body: String, images: String, head: DocHead,
        subjectName: String?, lang: DocLang, stampLines: List<String>, screen: Boolean
    ): String {
        // الآيات المشار إليها في النص تُؤخذ من نص المصحف المحفوظ في التطبيق
        val quran = JSONObject()
        val suras = try { QuranText.suraNames(context) } catch (e: Exception) { emptyList() }
        QuranText.REF.findAll(body).forEach { m ->
            val su = m.groupValues[1].toIntOrNull() ?: return@forEach
            val a1 = m.groupValues[2].toIntOrNull() ?: return@forEach
            val a2 = m.groupValues[3].toIntOrNull() ?: a1
            val ayat = try { QuranText.ayat(context, su, a1, a2) } catch (e: Exception) { emptyList() }
            if (ayat.isNotEmpty()) quran.put("$su:$a1-$a2", JSONObject()
                .put("s", "سورة " + suras.getOrElse(su - 1) { "" })
                .put("v", org.json.JSONArray(ayat.map { (a, t) -> JSONObject().put("a", a).put("t", t) })))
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
            .put("title", title).put("typeLabel", typeLabel(type, lang)).put("subject", subjectName ?: "")
            .put("labels", labels).put("signature", signature)
            .put("head", JSONObject(head.copy(duration = if (DocType.timed(type)) head.duration else "").toJson()))
            .put("body", body).put("images", imgs)
            .put("stamp", org.json.JSONArray(stampLines))
            .put("quran", quran)
        val dir = if (lang == DocLang.AR) "rtl" else "ltr"
        val code = when (lang) { DocLang.AR -> "ar"; DocLang.FR -> "fr"; DocLang.EN -> "en" }
        // JSONObject يكتب «</» بـ «<\/» فلا يُغلق السكربت مبكرًا
        return """<!DOCTYPE html><html lang="$code" dir="$dir"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="katex.min.css"><link rel="stylesheet" href="doc.css">
${if (screen) "" else "<style>@page { size: A4; margin: 12mm 12mm 14mm 12mm; }</style>"}
<script src="katex.min.js"></script><script src="mhchem.min.js"></script><script src="auto-render.min.js"></script>
</head><body${if (screen) " class=\"screen\"" else ""}><div id="doc"></div>
<script>window.DOC = $doc;</script><script src="doc.js"></script></body></html>"""
    }

    const val BASE_URL = "file:///android_asset/doc/"
}

/** معاينة الورقة كما ستُطبع (في التطبيق). */
@SuppressLint("SetJavaScriptEnabled")
@Composable
fun DocSheetPreview(html: String, modifier: Modifier = Modifier) {
    AndroidView(modifier = modifier, factory = { ctx ->
        WebView(ctx).apply {
            settings.javaScriptEnabled = true
            settings.allowFileAccess = false
            settings.builtInZoomControls = true
            settings.displayZoomControls = false
            webViewClient = WebViewClient()
            setBackgroundColor(android.graphics.Color.WHITE)
        }
    }, update = { w ->
        if (w.tag != html) {
            w.tag = html
            w.loadDataWithBaseURL(DocSheet.BASE_URL, html, "text/html", "utf-8", null)
        }
    })
}
