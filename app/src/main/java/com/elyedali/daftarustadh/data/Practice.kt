package com.elyedali.daftarustadh.data

import android.content.Context
import org.json.JSONObject

/** تمرين أو وضعية أو مقترح امتحان، مع حلّه. */
data class PracticeItem(val title: String, val text: String, val solution: String,
                        /** لغة الورقة إن اختلفت عن لغة المادة (المواضيع الرسمية القديمة بالعربية مثلا). */ val lang: String = "")

/** سلسلة أسبوع إدماج/تقويم/علاج، أو مقترحات أسبوع امتحان، أو المراجعة العامة. */
data class PracticeBlock(val week: String, val term: Int, val kind: String, val title: String,
                         val covers: List<String>, val items: List<PracticeItem>)

data class PracticeSet(val lang: String, val blocks: List<PracticeBlock>, /** «الوضعية» بدل «التمرين» في المواد الأدبية. */ val word: String = "") {
    /** سلسلة/مقترحات أسبوع من التخطيط (بنفس عنوان الأسبوع). */
    fun forWeek(label: String): PracticeBlock? = blocks.firstOrNull { it.week == label }
}

/** سلاسل التمارين ومقترحات الامتحانات (assets/practice/{المادة}_{المستوى}.json) — تطبيق الأستاذ. */
object PracticeBank {
    private val cache = HashMap<String, PracticeSet?>()

    fun load(context: Context, subject: String, level: String): PracticeSet? = cache.getOrPut("${subject}_$level") {
        runCatching {
            val o = JSONObject(context.assets.open("practice/${subject}_$level.json").bufferedReader().use { it.readText() })
            fun blocks(key: String) = o.optJSONArray(key)?.let { a ->
                (0 until a.length()).map { i ->
                    val b = a.getJSONObject(i)
                    val its = b.getJSONArray("items"); val cv = b.optJSONArray("covers")
                    PracticeBlock(b.optString("week"), b.optInt("term"), b.optString("kind"), b.optString("title"),
                        cv?.let { c -> (0 until c.length()).map { c.getString(it) } }.orEmpty(),
                        (0 until its.length()).map { k -> its.getJSONObject(k).let { x ->
                            PracticeItem(x.optString("title"), x.optString("text"), x.optString("solution")) } })
                }
            }.orEmpty()
            PracticeSet(o.optString("lang", "ar"), blocks("series") + blocks("exams"), o.optString("word"))
        }.getOrNull()
    }
}

/**
 * المواضيع الرسمية للمسابقات الوطنية مع حلولها (تطبيق الأستاذ، بعد البرنامج السنوي):
 * ختم الدروس الإعدادية للسنتين الثالثة والرابعة إعدادية، والباكالوريا لكل شعبة من السابعة.
 * الملفات: assets/official/{BEPC|BAC_C|BAC_D|BAC_A|BAC_O}_{المادة}.json، والأشكال في assets/official/fig/{id}.jpg
 */
object OfficialExams {
    private const val DIR = "official"
    private val cache = HashMap<String, PracticeBlock?>()

    /** مجموعة المواضيع الخاصة بالمستوى (لا شيء للمستويات الأخرى). */
    fun setFor(level: String): String? = when {
        level == "3AS" || level == "4AS" -> "BEPC"
        level.length == 2 && level[0] == '7' && level[1] in "ACDO" -> "BAC_" + level[1]
        else -> null
    }

    /** هل الموضوع لمسابقة ختم الدروس الإعدادية (وإلا فللباكالوريا)؟ */
    fun isBepc(level: String) = setFor(level) == "BEPC"

    /** المواد التي لها مواضيع رسمية في هذا المستوى. */
    fun subjects(context: Context, level: String): Set<String> {
        val set = setFor(level) ?: return emptySet()
        return (context.assets.list(DIR) ?: emptyArray())
            .mapNotNull { Regex("""${set}_([A-Z]+)\.json""").matchEntire(it)?.groupValues?.get(1) }.toSet()
    }

    fun load(context: Context, subject: String, level: String): PracticeBlock? {
        val set = setFor(level) ?: return null
        return cache.getOrPut("${set}_$subject") {
            runCatching {
                val o = JSONObject(context.assets.open("$DIR/${set}_$subject.json").bufferedReader().use { it.readText() })
                val a = o.getJSONArray("items")
                val items = (0 until a.length()).map { k -> a.getJSONObject(k).let { x ->
                    PracticeItem(x.optString("title"), x.optString("text"), x.optString("solution"), x.optString("lang")) } }
                if (items.isEmpty()) null else {
                    val years = (0 until a.length()).mapNotNull { a.getJSONObject(it).optString("year").takeIf { y -> y.isNotBlank() } }
                    PracticeBlock(if (years.isEmpty()) "" else "${years.min()}–${years.max()}", 0, "official", set, emptyList(), items)
                }
            }.getOrNull()
        }
    }

    /** صورة شكل في موضوع ({{fig:id}}). */
    fun figure(context: Context, id: String): ByteArray? =
        runCatching { context.assets.open("$DIR/fig/$id.jpg").use { it.readBytes() } }.getOrNull()

    /** سطر الشكل داخل نص الموضوع. */
    val FIG = Regex("""\{\{fig:([\w-]+)\}\}""")
}
