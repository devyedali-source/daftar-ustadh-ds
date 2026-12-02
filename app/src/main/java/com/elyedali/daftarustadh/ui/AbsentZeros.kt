package com.elyedali.daftarustadh.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.elyedali.daftarustadh.R
import com.elyedali.daftarustadh.data.ClassEntity
import com.elyedali.daftarustadh.data.GradeEntity
import com.elyedali.daftarustadh.data.GradeMark
import com.elyedali.daftarustadh.data.GradeSlot
import com.elyedali.daftarustadh.data.StudentEntity

/**
 * هل الخانة تدخل في كشف هذا الفصل؟ ف1: امتحانه واختباراته؛ ف2 كذلك؛
 * الكشف السنوي (3): كل الخانات، لأن معدله يجمع امتحانات الفصول الثلاثة وكل الاختبارات.
 */
fun slotInTerm(slot: String, term: Int): Boolean =
    term >= 3 || slot == GradeSlot.exam(term) || GradeSlot.testTerm(slot) == term

/** نقاط الغياب بدون تبرير (0) في هذا الفصل، مرتبة حسب القسم والمادة ورقم النداء. */
fun unjustifiedZeros(grades: List<GradeEntity>, term: Int): List<GradeEntity> =
    grades.filter { it.mark == GradeMark.UNJUSTIFIED && slotInTerm(it.slot, term) }

/**
 * تنبيه الإدارة: الطلاب الذين أخذوا 0 لغيابهم بدون تبرير في هذا الفصل، في كل الأقسام.
 * إن كان الغياب مبررًا تضغط «مبرَّر» فتصير النقطة 10، ويبقى تصحيحها ولو أعاد الأستاذ إرسال ملفه.
 */
@Composable
fun UnjustifiedZerosCard(
    term: Int,
    grades: List<GradeEntity>,
    classes: List<ClassEntity>,
    students: List<StudentEntity>,
    subjectLabel: (String) -> String,
    /** false داخل القسم الواحد: لا يُكتب اسم القسم في كل سطر. */
    showClass: Boolean,
    onJustify: (GradeEntity) -> Unit
) {
    val zeros = unjustifiedZeros(grades, term)
    if (zeros.isEmpty()) return
    val classOf = classes.associateBy { it.id }
    val studentOf = students.associateBy { it.id }
    val sorted = zeros.sortedWith(compareBy({ classOf[it.classId]?.name.orEmpty() }, { it.subjectCode },
        { studentOf[it.studentId]?.rollNumber ?: 0 }, { it.slot }))
    var all by rememberSaveable(term) { mutableStateOf(false) }
    val testLabel = stringResource(R.string.test_short)
    val examLabel = stringResource(R.string.exam_short)
    Card(Modifier.fillMaxWidth(), colors = CardDefaults.cardColors(containerColor = Color(0xFFFFF3E0))) {
        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
            Text("🚫 " + stringResource(R.string.az_title, zeros.size), fontWeight = FontWeight.Black, fontSize = 15.sp, color = Color(0xFFBF360C))
            Text(stringResource(R.string.az_hint), fontSize = 12.sp)
            (if (all) sorted else sorted.take(6)).forEach { g ->
                val st = studentOf[g.studentId]
                // في الكشف السنوي تُذكر خانة الفصل: «امتحان ف1»، «اختبار ف2»...
                val termTag = if (term >= 3) " " + (if (g.slot.startsWith("E")) g.slot.drop(1) else (GradeSlot.testTerm(g.slot) ?: "").toString()).let { "($it)" } else ""
                val slotName = (if (g.slot.startsWith("E")) examLabel else
                    testLabel + (GradeSlot.testIndex(g.slot).takeIf { it > 1 }?.let { " $it" } ?: "")) + termTag
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(
                        (if (showClass) (classOf[g.classId]?.name.orEmpty() + " — ") else "") + subjectLabel(g.subjectCode) + " — " +
                            (st?.let { "${it.rollNumber}. " + it.nameAr.ifBlank { it.nameFr } } ?: "") + " ($slotName)",
                        fontSize = 13.sp, modifier = Modifier.weight(1f)
                    )
                    OutlinedButton(onClick = { onJustify(g) }, shape = RoundedCornerShape(10.dp)) {
                        Text(stringResource(R.string.az_justify), fontSize = 12.sp, fontWeight = FontWeight.Bold)
                    }
                }
            }
            if (sorted.size > 6) TextButton(onClick = { all = !all }) {
                Text(if (all) stringResource(R.string.az_less) else stringResource(R.string.az_more, sorted.size))
            }
        }
    }
}
