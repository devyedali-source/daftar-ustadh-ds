package com.elyedali.daftarustadh.ui

/**
 * مقترح امتحان (نص عادي) ← نص ورقة «تحريراتي» (HTML): النص في إطار، الأبيات بشطرين،
 * «[[كلمة]]» تحتها خط، والعناوين (أولا/ثانيا، Exercice، Problème) بالخط العريض. لا اسم للطالب ولا رقم.
 */
object ExamSheet {
    private fun esc(s: String) = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    private fun inline(s: String) = Regex("\\[\\[(.+?)]]").replace(esc(s)) { "<u><b>${it.groupValues[1]}</b></u>" }

    fun body(text: String, lang: DocLang = DocLang.AR): String {
        val out = StringBuilder("<!--html-->")
        val lines = text.lines()
        var i = 0
        // النص (العربية): من «النص:» إلى «الأسئلة:» داخل إطار
        val start = lines.indexOfFirst { it.trim() == "النص:" }
        val qs = lines.indexOfFirst { it.trim() == "الأسئلة:" }
        if (start >= 0 && qs > start) {
            out.append("<h3>النص:</h3><div class=\"exbox\">")
            lines.subList(start + 1, qs).forEach { l ->
                val t = l.trim()
                when {
                    t.isEmpty() -> {}
                    "***" in t -> { val p = t.split("***", limit = 2); out.append("<div class=\"bayt\"><span>${inline(p[0].trim())}</span><span>${inline(p[1].trim())}</span></div>") }
                    t.startsWith("(") && t.endsWith(")") && t.length < 120 -> out.append("<p class=\"src\">${inline(t)}</p>")
                    else -> out.append("<p>${inline(t)}</p>")
                }
            }
            out.append("</div><h3>الأسئلة:</h3>")
            i = qs + 1
        }
        lines.drop(i).forEach { l ->
            val t = l.trim()
            when {
                t.isEmpty() -> {}
                Regex("^(أولا|ثانيا|ثالثا|رابعا)\\s*[:—-]").containsMatchIn(t) ||
                    Regex("^(Exercice \\d+|Problème|Exercise \\d+|Problem)\\b").containsMatchIn(t) -> {
                    // «Exercice 1 (5 points) : titre» ← العنوان يمينًا والنقاط في الطرف الآخر
                    val m = Regex("^(.*?)\\s*\\(([^)]*points?)\\)\\s*:?\\s*(.*)$").find(t)
                    if (m != null) out.append("<h3><span>${inline(m.groupValues[1] + " : " + m.groupValues[3])}</span><span class=\"r\">(${esc(m.groupValues[2])})</span></h3>")
                    else out.append("<h3>${inline(t)}</h3>")
                }
                else -> {
                    // سؤال بنقاطه «… (2ن)»: النقاط في الطرف الآخر من السطر
                    val m = Regex("^(.*?)\\s*\\((\\d+(?:\\.5)?ن)\\)\\s*$").find(t)
                    if (m != null) out.append("<p class=\"q\"><span>${inline(m.groupValues[1])}</span><span class=\"r\">(${m.groupValues[2]})</span></p>")
                    else out.append("<p>${inline(t)}</p>")
                }
            }
        }
        // في أسفل الورقة عبارة تمنٍّ للطلاب (تُعدَّل كأي سطر في الورقة)
        val wish = when (lang) { DocLang.AR -> "بالتوفيق والسداد"; DocLang.FR -> "Bonne chance"; DocLang.EN -> "Good luck" }
        out.append("<p class=\"wish\">$wish</p>")
        return out.toString()
    }
}
