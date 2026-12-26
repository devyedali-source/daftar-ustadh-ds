package com.elyedali.daftarustadh.ui

import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Tab
import androidx.compose.material3.TabRow
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.foundation.horizontalScroll
import androidx.compose.ui.unit.sp
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.onFocusChanged
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.elyedali.daftarustadh.R
import com.elyedali.daftarustadh.data.ClassEntity
import com.elyedali.daftarustadh.data.CurriculumSubject
import com.elyedali.daftarustadh.data.GradeEntity
import com.elyedali.daftarustadh.data.GradeMark
import com.elyedali.daftarustadh.data.GradeMath
import com.elyedali.daftarustadh.data.GradeSlot
import com.elyedali.daftarustadh.data.RemarkLevel
import com.elyedali.daftarustadh.data.RemarkScale
import com.elyedali.daftarustadh.data.StudentEntity
import com.elyedali.daftarustadh.data.TestsMode

/**
 * إدراج نتائج مادة في قسم: لكل فصل خانتا الاختبار والامتحان، ثم معدل المادة وملاحظته.
 * كل خانة تُحفظ فور كتابة نقطة صحيحة (0 إلى 20)، والخانة الفارغة تُمسح.
 */
@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
@Composable
fun GradesScreen(
    schoolClass: ClassEntity,
    subject: CurriculumSubject,
    students: List<StudentEntity>,
    grades: List<GradeEntity>,
    testsMode: String,
    scale: List<RemarkLevel>,
    /** mark: علامة الغياب (GradeMark) أو null لنقطة عادية. */
    onSetGrade: (studentId: String, slot: String, value: Double?, mark: String?) -> Unit,
    onTestsMode: (String) -> Unit,
    /** true = سجل فارغ بـ70 خانة بلا أسماء؛ false = سجل بأسماء طلاب القسم وخانات فارغة. */
    onPrintRecord: (blank: Boolean) -> Unit,
    /** null عند الإدارة: إرسال السجل خاص بالأستاذ. */
    /** الفصل الذي تُفتح عليه الصفحة (من الإدخال السريع عند الإدارة). */
    initialTerm: Int = 1,
    /** إعدادات سجل هذه المادة (ملاحظاتها حسب المعدل) بلغة تدريسها. */
    onRemarksSettings: () -> Unit = {},
    onBack: () -> Unit
) {
    val isFr = LocalConfiguration.current.locales[0].language == "fr"
    var term by rememberSaveable { mutableIntStateOf(initialTerm) }
    val byStudent: Map<String, Map<String, Double>> = remember(grades) {
        grades.groupBy { it.studentId }.mapValues { e -> e.value.associate { it.slot to it.value } }
    }
    val marksBy: Map<String, Map<String, String>> = remember(grades) {
        grades.filter { it.mark != null }.groupBy { it.studentId }.mapValues { e -> e.value.associate { it.slot to it.mark!! } }
    }
    // نفس قاعدة الاكتمال المعتمدة في الكشوف وفي إرسال السجل
    val complete = students.count { s -> GradeMath.isComplete(term, byStudent[s.id].orEmpty()) }
    /** الطالب الذي فُتحت نافذة غيابه (بالضغط على اسمه). */
    var absentFor by remember { mutableStateOf<StudentEntity?>(null) }


    Surface(Modifier.fillMaxSize(), color = MaterialTheme.colorScheme.background) {
        Column(Modifier.fillMaxSize().padding(horizontal = 12.dp, vertical = 8.dp)) {
            ScreenHeader(
                if (isFr) subject.nameFr else subject.nameAr, onBack,
                listOf("${schoolClass.name} — ${stringResource(R.string.coefficient)} ${subject.coefficient}")
            ) {
                var printMenu by remember { mutableStateOf(false) }
                androidx.compose.foundation.layout.Box {
                    HeaderAction(stringResource(R.string.print_record)) { printMenu = true }
                    androidx.compose.material3.DropdownMenu(expanded = printMenu, onDismissRequest = { printMenu = false }) {
                        androidx.compose.material3.DropdownMenuItem(text = { Text(stringResource(R.string.print_with_names)) },
                            onClick = { printMenu = false; onPrintRecord(false) })
                        androidx.compose.material3.DropdownMenuItem(text = { Text(stringResource(R.string.print_blank_70)) },
                            onClick = { printMenu = false; onPrintRecord(true) })
                    }
                }
            }
            // تحت الرأس (لا داخله) حتى لا يضيق اسم المادة فينكسر على سطرين
            TextButton(onClick = onRemarksSettings) { Text("⚙️ " + stringResource(R.string.remarks_settings)) }
            TabRow(selectedTabIndex = term - 1) {
                listOf(R.string.term_1, R.string.term_2, R.string.term_3).forEachIndexed { i, res ->
                    Tab(selected = term == i + 1, onClick = { term = i + 1 }, text = { Text(stringResource(res)) })
                }
            }
            Text(
                stringResource(R.string.grades_complete, complete, students.size),
                style = MaterialTheme.typography.bodySmall,
                modifier = Modifier.padding(top = 6.dp)
            )
            Text(
                stringResource(
                    when (term) { 1 -> R.string.rule_term_1; 2 -> R.string.rule_term_2; else -> R.string.rule_term_3 }
                ),
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
            // الغياب عن اختبار أو امتحان: الضغط على اسم الطالب (بتبرير = 10، بدون تبرير = 0)
            Text(stringResource(R.string.gm_tip), style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.primary)
            if (term == 3) {
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.padding(vertical = 4.dp)) {
                    FilterChip(
                        selected = testsMode == TestsMode.AVERAGE,
                        onClick = { onTestsMode(TestsMode.AVERAGE) },
                        label = { Text(stringResource(R.string.tests_mode_average)) }
                    )
                    FilterChip(
                        selected = testsMode == TestsMode.BEST,
                        onClick = { onTestsMode(TestsMode.BEST) },
                        label = { Text(stringResource(R.string.tests_mode_best)) }
                    )
                }
            }
            // عدد أعمدة الاختبار في هذا الفصل: ما أُدرج منها، أو أكثر إن أضاف الأستاذ «اختبارًا آخر»
            var added by rememberSaveable(term) { mutableIntStateOf(0) }
            val usedTests = byStudent.values.maxOfOrNull { g -> GradeSlot.testsOf(term, g).maxOfOrNull { GradeSlot.testIndex(it.first) } ?: 0 } ?: 0
            val testCount = maxOf(1, usedTests) + added
            androidx.compose.material3.OutlinedButton(onClick = { added++ },
                shape = androidx.compose.foundation.shape.RoundedCornerShape(10.dp),
                modifier = Modifier.padding(vertical = 2.dp)) { Text("➕ " + stringResource(R.string.add_test)) }
            // الجدول يُمرَّر أفقيًا إن كثرت الاختبارات
            val colW = 60.dp
            val tableW = maxOf(with(androidx.compose.ui.platform.LocalDensity.current) { androidx.compose.ui.platform.LocalContext.current.resources.displayMetrics.widthPixels.toDp() } - 24.dp, 130.dp + colW * (testCount + 1) + 48.dp)
            val hScroll = androidx.compose.foundation.rememberScrollState()
            Column(Modifier.weight(1f).horizontalScroll(hScroll)) {
            Column(Modifier.width(tableW)) {
            // رأس الجدول
            Row(Modifier.fillMaxWidth().padding(vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                Text(stringResource(R.string.student), Modifier.weight(1f), fontWeight = FontWeight.Bold)
                (1..testCount).forEach { n ->
                    Text(stringResource(R.string.test_short) + if (testCount > 1) " $n" else "", Modifier.width(colW),
                        textAlign = TextAlign.Center, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                }
                Text(stringResource(R.string.exam_short), Modifier.width(colW), textAlign = TextAlign.Center, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                Text(stringResource(R.string.average_short), Modifier.width(48.dp), textAlign = TextAlign.Center, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            }
            HorizontalDivider()
            LazyColumn {
                items(students, key = { it.id }) { s ->
                    val g = byStudent[s.id].orEmpty()
                    val exempt = GradeMath.isExempt(g)
                    val avg = if (exempt) null else GradeMath.subjectAverage(term, g, testsMode)
                    val remark = RemarkScale.remarkFor(avg, scale)
                    Row(Modifier.fillMaxWidth().padding(vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f).clickable { absentFor = s }) {
                            Text("${s.rollNumber}. " + (if (isFr && s.nameFr.isNotBlank()) s.nameFr else s.nameAr.ifBlank { s.nameFr }), maxLines = 2)
                            if (exempt) Text(stringResource(R.string.gm_short_exempt), style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.tertiary, fontWeight = FontWeight.Bold)
                            if (remark != null) {
                                Text(RemarkScale.textFor(remark, subject.code), style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.primary)
                            }
                        }
                        val mk = marksBy[s.id].orEmpty()
                        (1..testCount).forEach { n ->
                            val ts = GradeSlot.test(term, n)
                            GradeField(s.id, ts, g[ts], mk[ts], onSetGrade, Modifier.width(colW))
                        }
                        GradeField(s.id, GradeSlot.exam(term), g[GradeSlot.exam(term)], mk[GradeSlot.exam(term)], onSetGrade, Modifier.width(colW))
                        Text(GradeMath.format(avg), Modifier.width(48.dp), textAlign = TextAlign.Center, fontWeight = FontWeight.Bold)
                    }
                    HorizontalDivider()
                }
            }
            }
            }
            absentFor?.let { s ->
                val mk = marksBy[s.id].orEmpty()
                val slots = (1..testCount).map { n -> GradeSlot.test(term, n) to (stringResource(R.string.test_short) + if (testCount > 1) " $n" else "") } +
                    (GradeSlot.exam(term) to stringResource(R.string.exam_short))
                androidx.compose.material3.AlertDialog(
                    onDismissRequest = { absentFor = null },
                    title = { Text(stringResource(R.string.gm_dialog_title, "${s.rollNumber}. " + s.nameAr.ifBlank { s.nameFr })) },
                    text = {
                        Column(androidx.compose.ui.Modifier.verticalScroll(androidx.compose.foundation.rememberScrollState()), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            // الإعفاء من المادة للسنة كلها (مثل الإعفاء الطبي من التربية البدنية)
                            val isExempt = mk[GradeSlot.EXEMPT] == GradeMark.EXEMPT
                            FilterChip(selected = isExempt, onClick = {
                                if (isExempt) onSetGrade(s.id, GradeSlot.EXEMPT, null, null)
                                else onSetGrade(s.id, GradeSlot.EXEMPT, 0.0, GradeMark.EXEMPT)
                            }, label = { Text(stringResource(R.string.gm_exempt)) })
                            if (isExempt) Text(stringResource(R.string.gm_exempt_hint), style = MaterialTheme.typography.bodySmall)
                            HorizontalDivider()
                            Text(stringResource(R.string.gm_dialog_intro), style = MaterialTheme.typography.bodySmall)
                            slots.forEach { (slot, label) ->
                                val cur = mk[slot]
                                Text(label, fontWeight = FontWeight.Bold)
                                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                                    FilterChip(selected = cur == null, onClick = {
                                        // الرجوع إلى نقطة عادية: تُمسح علامة الغياب ونقطتها، ويكتب الأستاذ النقطة بنفسه
                                        if (cur != null) onSetGrade(s.id, slot, null, null)
                                    }, label = { Text(stringResource(R.string.gm_present)) })
                                    FilterChip(selected = cur == GradeMark.JUSTIFIED, onClick = {
                                        onSetGrade(s.id, slot, GradeMark.valueOf(GradeMark.JUSTIFIED), GradeMark.JUSTIFIED)
                                    }, label = { Text(stringResource(R.string.gm_justified)) })
                                    FilterChip(selected = cur == GradeMark.UNJUSTIFIED, onClick = {
                                        onSetGrade(s.id, slot, GradeMark.valueOf(GradeMark.UNJUSTIFIED), GradeMark.UNJUSTIFIED)
                                    }, label = { Text(stringResource(R.string.gm_unjustified)) })
                                }
                            }
                        }
                    },
                    confirmButton = { TextButton(onClick = { absentFor = null }) { Text(stringResource(R.string.ok)) } }
                )
            }
        }
    }
}

@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
private fun GradeField(
    studentId: String,
    slot: String,
    value: Double?,
    mark: String?,
    onSetGrade: (String, String, Double?, String?) -> Unit,
    modifier: Modifier
) {
    // الغياب يُعرض «غ.م» (بتبرير = 10) أو «غ» (بدون تبرير = 0)
    val markLabel = when (mark) {
        GradeMark.JUSTIFIED -> stringResource(R.string.gm_short_justified)
        GradeMark.UNJUSTIFIED -> stringResource(R.string.gm_short_unjustified)
        else -> null
    }
    // الخانة تعرض دائمًا النقطة المحفوظة؛ ولا تُعرض الكتابة الجارية إلا أثناء الكتابة فيها
    var focused by remember(studentId, slot) { mutableStateOf(false) }
    var text by remember(studentId, slot) { mutableStateOf(GradeMath.format(value)) }
    val shown = if (focused) text else markLabel ?: GradeMath.format(value)
    val invalid = focused && text.isNotBlank() && GradeMath.parse(text) == null
    // حشوة داخلية صغيرة: الحقل ضيّق (60dp) والحشوة الافتراضية (16dp لكل جانب) كانت تُخفي النقاط العشرية مثل 12.75
    val interaction = remember { androidx.compose.foundation.interaction.MutableInteractionSource() }
    val textStyle = MaterialTheme.typography.bodyMedium.copy(textAlign = TextAlign.Center, color = MaterialTheme.colorScheme.onSurface)
    androidx.compose.foundation.text.BasicTextField(
        value = shown,
        onValueChange = { v ->
            // 6 حروف تكفي لـ«12,125» (تُقرَّب 12.13)؛ المسافة في أولها أو آخرها لا تُحسب حرفًا
            val t = v.trim().take(6)
            // لا تُقبل كتابة نقطة خارج 0–20 (مثل 30): يبقى ما كان مكتوبًا ولا تُحفظ نقطة خاطئة.
            // وتُقبل بداية نقطة لم تكتمل («,» ثم «5» = 0.5) دون حفظ حتى تكتمل
            if (!GradeMath.acceptsTyping(t)) return@BasicTextField
            text = t
            if (text.isBlank()) onSetGrade(studentId, slot, null, null)
            else if (GradeMath.parse(text) == null) Unit
            else GradeMath.parse(text)?.let { onSetGrade(studentId, slot, it, null) }
        },
        singleLine = true,
        textStyle = textStyle,
        cursorBrush = androidx.compose.ui.graphics.SolidColor(MaterialTheme.colorScheme.primary),
        interactionSource = interaction,
        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal, imeAction = ImeAction.Next),
        modifier = modifier.padding(horizontal = 2.dp).heightIn(min = 52.dp).onFocusChanged { f ->
            if (f.isFocused && !focused) text = if (mark != null) "" else GradeMath.format(value)
            focused = f.isFocused
        }
    ) { inner ->
        androidx.compose.material3.OutlinedTextFieldDefaults.DecorationBox(
            value = shown, innerTextField = inner, enabled = true, singleLine = true,
            visualTransformation = androidx.compose.ui.text.input.VisualTransformation.None,
            interactionSource = interaction, isError = invalid,
            contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 2.dp, vertical = 14.dp)
        )
    }
}
