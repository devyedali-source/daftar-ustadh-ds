package com.elyedali.daftarustadh.data

import java.math.BigDecimal
import java.math.RoundingMode

/**
 * قواعد حساب معدل المادة (على 20):
 * - الفصل الأول: امتحان الفصل الأول وحده.
 * - الفصل الثاني: امتحان الفصل الثاني وحده.
 * - الفصل الثالث (الأخير): (معدل الاختبارات × 3 + امتحان ف1 × 1 + امتحان ف2 × 2 + امتحان ف3 × 3) ÷ 9
 *   ومعدل الاختبارات = معدل الاختبارات المدرجة، أو أفضل نتيجة اختبار، حسب اختيار الأستاذ.
 * يُرجع null إن نقصت نقطة لازمة.
 */
object GradeMath {

    /**
     * تقريب لرقمين بعد الفاصلة (0.005 تُرفع) بحساب عشري دقيق.
     * كل معدل يُقرَّب قبل استعماله، فما يُطبع في الكشف يتطابق مع الحساب باليد.
     */
    fun round2(v: Double): Double = BigDecimal.valueOf(v).setScale(2, RoundingMode.HALF_UP).toDouble()

    /**
     * قسمة عشرية دقيقة مقرّبة لرقمين: القسمة بالأعداد العادية (Double) تعطي مثلًا 133.7 ÷ 28 = 4.7749999…
     * فتُقرَّب خطأً إلى 4.77 بدل 4.78. هنا يُقسم المجموع كما يُقسم باليد.
     */
    fun div2(sum: BigDecimal, n: Int): Double = sum.divide(BigDecimal(n), 2, RoundingMode.HALF_UP).toDouble()

    private fun dec(v: Double): BigDecimal = BigDecimal.valueOf(v)

    fun testsAverage(grades: Map<String, Double>, mode: String): Double? {
        // كل الاختبارات المدرجة في الفصول الثلاثة، بما فيها الاختبارات الإضافية
        val tests = GradeSlot.allTests(grades)
        if (tests.isEmpty()) return null
        return if (mode == TestsMode.BEST) round2(tests.max()) else div2(tests.fold(BigDecimal.ZERO) { a, x -> a + dec(x) }, tests.size)
    }

    fun subjectAverage(term: Int, grades: Map<String, Double>, testsMode: String): Double? = when (term) {
        1 -> grades[GradeSlot.E1]?.let { round2(it) }
        2 -> grades[GradeSlot.E2]?.let { round2(it) }
        else -> {
            val t = testsAverage(grades, testsMode)
            val e1 = grades[GradeSlot.E1]; val e2 = grades[GradeSlot.E2]; val e3 = grades[GradeSlot.E3]
            if (t == null || e1 == null || e2 == null || e3 == null) null
            else div2(dec(t) * BigDecimal(3) + dec(e1) + dec(e2) * BigDecimal(2) + dec(e3) * BigDecimal(3), 9)
        }
    }

    /** يقرأ نقطة كتبها المستخدم: يقبل الفاصلة أو النقطة، والأرقام العربية، ومن 0 إلى 20 (مقرّبة لرقمين). */
    fun parse(text: String): Double? {
        val t = normalize(text)
        if (t.isEmpty()) return null
        val v = t.toDoubleOrNull() ?: return null
        // تُحفظ النقطة مقرّبة لرقمين بعد الفاصلة: ما يظهر في الخانة والكشف هو نفسه ما يدخل في الحساب
        return if (v in 0.0..20.0) round2(v) else null
    }

    /** الأرقام العربية والفارسية ← لاتينية، والفاصلة (, ٫ ،) ← نقطة. */
    private fun normalize(text: String): String = text.trim()
        .map { c -> when (c) { in '٠'..'٩' -> '0' + (c - '٠'); in '۰'..'۹' -> '0' + (c - '۰'); ',', '٫', '،' -> '.'; else -> c } }
        .joinToString("")

    /**
     * نص يمكن قبوله أثناء الكتابة في خانة النقطة: نقطة صحيحة، أو بداية نقطة لم تكتمل بعد
     * (فاصلة وحدها «,» قبل «5»، أو «12,»)، ولا يتجاوز 20. (كانت الفاصلة في أول النقطة تُرفض فتصير «,5» خمسة.)
     */
    fun acceptsTyping(text: String): Boolean {
        val t = normalize(text)
        if (t.isEmpty()) return true
        if (!Regex("^[0-9]{0,2}\\.?[0-9]*$").matches(t)) return false
        val v = (if (t.startsWith(".")) "0$t" else t).trimEnd('.').toDoubleOrNull() ?: return t == "."
        return v in 0.0..20.0
    }

    /** عرض النقطة بأرقام لاتينية وبرقمين بعد الفاصلة على الأكثر: 12.5، 13.75، 14. */
    fun format(v: Double?): String =
        if (v == null) "" else BigDecimal.valueOf(v).setScale(2, RoundingMode.HALF_UP).stripTrailingZeros().toPlainString()

    /** هل نتائج الطالب في المادة مكتملة لكشف هذا الفصل؟ */
    /**
     * اكتمال رصد الأستاذ قبل رفع الفصل: في الفصل الثالث يكفي امتحانه واختبار واحد على الأقل،
     * فالأستاذ الذي استلم المادة وسط السنة (رصد الفصلين الأولين غيره) يرفع فصله. الإدارة تجمع الفصول وتتحقق بـ isComplete.
     */
    fun isCompleteForTeacher(term: Int, grades: Map<String, Double>): Boolean =
        if (term < 3 || isExempt(grades)) isComplete(term, grades) else grades[GradeSlot.E3] != null && GradeSlot.allTests(grades).isNotEmpty()

    /** الطالب معفى من المادة: لا نقاط تُطلب منه، ولا تدخل المادة في معدله. */
    fun isExempt(grades: Map<String, Double>): Boolean = grades.containsKey(GradeSlot.EXEMPT)

    fun isComplete(term: Int, grades: Map<String, Double>): Boolean = if (isExempt(grades)) true else when (term) {
        1 -> grades[GradeSlot.E1] != null
        2 -> grades[GradeSlot.E2] != null
        else -> GradeSlot.allTests(grades).isNotEmpty() &&
            grades[GradeSlot.E1] != null && grades[GradeSlot.E2] != null && grades[GradeSlot.E3] != null
    }
}
