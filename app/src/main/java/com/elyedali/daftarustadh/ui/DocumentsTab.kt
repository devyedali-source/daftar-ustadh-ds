package com.elyedali.daftarustadh.ui

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Matrix
import android.net.Uri
import android.util.Base64
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Create
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.TextRange
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.TextFieldValue
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.elyedali.daftarustadh.R
import com.elyedali.daftarustadh.data.DocType
import com.elyedali.daftarustadh.data.DocumentEntity
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONObject
import java.io.ByteArrayOutputStream
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.UUID

@Composable
fun docTypeLabel(t: String): String = stringResource(
    when (t) {
        DocType.TEST -> R.string.doc_test; DocType.EXAM -> R.string.doc_exam; DocType.SERIES -> R.string.doc_series
        DocType.LESSON -> R.string.doc_lesson; DocType.REQUEST -> R.string.doc_request; else -> R.string.doc_other
    }
)

private val dateFmt get() = SimpleDateFormat("dd/MM/yyyy HH:mm", Locale.US)

/**
 * «تحريراتي» لمستوى (في البرنامج السنوي): يكتب الأستاذ اختبارًا أو امتحانًا أو سلسلة تمارين أو درسًا،
 * في ورقة منظمة: رأس (المؤسسة، القسم، المادة، الأستاذ، التاريخ، المدة)، نص بمعادلات وجداول ومنحنيات وصور،
 * وطابعه في آخرها. يعاينها كما ستُطبع ويسحبها PDF.
 * subjectNameFor: اسم المادة بلغة الورقة (للرأس).
 */
@Composable
fun LevelDocuments(
    level: String,
    levelSubjects: List<Pair<String, String>>,   // (الرمز، الاسم)
    documents: List<DocumentEntity>,
    stamp: String,
    onSaveStamp: (String) -> Unit,
    onSave: (DocumentEntity) -> Unit,
    onDelete: (DocumentEntity) -> Unit,
    onExport: (DocumentEntity) -> Unit,
    lastHeader: String = "",
    frUi: Boolean = false,
    subjectNameFor: (String, DocLang) -> String? = { _, _ -> null },
    onLastHeader: (String) -> Unit = {}
) {
    var viewingId by rememberSaveable { mutableStateOf<String?>(null) }
    var editing by remember { mutableStateOf<DocumentEntity?>(null) }
    var toDelete by remember { mutableStateOf<DocumentEntity?>(null) }
    var editStamp by remember { mutableStateOf(false) }
    // بلا طابع لا يُسحب تحرير: يُطلب الطابع أولًا ثم يُسحب
    var exportAfterStamp by remember { mutableStateOf<DocumentEntity?>(null) }
    fun export(d: DocumentEntity) { if (stamp.isBlank()) { exportAfterStamp = d; editStamp = true } else onExport(d) }
    fun subjectName(code: String) = levelSubjects.firstOrNull { it.first == code }?.second
    val stampLines = stamp.lines().map { it.trim() }.filter { it.isNotEmpty() }
    val appContext = LocalContext.current.applicationContext
    fun sheet(d: DocumentEntity): String {
        val lang = DocLang.of(d.subjectCode, frUi)
        return DocSheet.html(appContext, d.type, d.title, d.body, d.images, DocHead.parse(d.header),
            d.subjectCode.takeIf { it.isNotBlank() }?.let { subjectNameFor(it, lang) }, lang, stampLines, screen = true)
    }

    if (editStamp) StampDialog(stamp, onSave = { s ->
        onSaveStamp(s); editStamp = false
        exportAfterStamp?.let { d -> if (s.isNotBlank()) onExport(d) }; exportAfterStamp = null
    }, onDismiss = { editStamp = false; exportAfterStamp = null })
    toDelete?.let { d ->
        SensitiveConfirmDialog(stringResource(R.string.doc_delete), d.title.ifBlank { docTypeLabel(d.type) },
            onConfirm = { onDelete(d); toDelete = null; if (viewingId == d.id) viewingId = null }, onDismiss = { toDelete = null })
    }

    editing?.let { cur ->
        DocumentEditor(cur, levelSubjects, stamp, frUi, ::sheet,
            onSave = { onSave(it); onLastHeader(it.header); viewingId = it.id; editing = null },
            onExport = { onSave(it); onLastHeader(it.header); export(it) },
            onEditStamp = { editStamp = true }, onClose = { editing = null })
        return
    }
    documents.firstOrNull { it.id == viewingId }?.let { d ->
        DocumentView(d, subjectName(d.subjectCode), sheet(d),
            onEdit = { editing = d }, onExport = { export(d) }, onDelete = { toDelete = d },
            onEditStamp = { editStamp = true }, stampMissing = stamp.isBlank(), onClose = { viewingId = null })
        return
    }

    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(vertical = 10.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        item {
            Text("✍️ " + stringResource(R.string.doc_my_title, level), fontWeight = FontWeight.Black, fontSize = 17.sp,
                color = MaterialTheme.colorScheme.primary)
        }
        item {
            ActionCard(Icons.Filled.Create, stringResource(R.string.doc_new), stringResource(R.string.doc_new_desc),
                tint = MaterialTheme.colorScheme.secondary) {
                // رأس الورقة الجديدة: آخر رأس استعمله الأستاذ (المؤسسة، القسم، اسمه)، بتاريخ الشهر الحالي
                val last = DocHead.parse(lastHeader)
                val head = last.copy(teacher = last.teacher.ifBlank { stampLines.firstOrNull().orEmpty() }, date = "")
                editing = DocumentEntity(UUID.randomUUID().toString(), "", DocType.TEST, "", "", System.currentTimeMillis(),
                    levelCode = level, header = head.toJson())
            }
        }
        if (documents.isEmpty()) item { Text(stringResource(R.string.doc_none), color = MaterialTheme.colorScheme.onSurfaceVariant) }
        items(documents, key = { it.id }) { d ->
            Card(Modifier.fillMaxWidth().clickable { viewingId = d.id }) {
                Row(Modifier.padding(12.dp)) {
                    Column(Modifier.weight(1f)) {
                        Text(d.title.ifBlank { docTypeLabel(d.type) }, style = MaterialTheme.typography.titleMedium)
                        Text(listOfNotNull(docTypeLabel(d.type), subjectName(d.subjectCode), dateFmt.format(Date(d.updatedAt))).joinToString(" — "),
                            style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    TextButton(onClick = { export(d) }) { Text(stringResource(R.string.doc_pdf)) }
                }
            }
        }
        item { StampCard(stamp) { editStamp = true } }
    }
}

/** الطابع كما يظهر في آخر التحريرات وفي الـPDF. */
@Composable
private fun StampCard(stamp: String, onEdit: () -> Unit) {
    Column(Modifier.fillMaxWidth().padding(top = 6.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
        Text("🔖 " + stringResource(R.string.doc_stamp_title), fontWeight = FontWeight.Bold)
        if (stamp.isBlank()) Text(stringResource(R.string.doc_stamp_empty), fontSize = 13.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
        else StampBox(stamp)
        OutlinedButton(onClick = onEdit) { Text(stringResource(if (stamp.isBlank()) R.string.doc_stamp_write else R.string.doc_stamp_edit)) }
    }
}

@Composable
private fun StampBox(stamp: String) {
    val ink = androidx.compose.ui.graphics.Color(0xFF1F3A93)
    Column(Modifier.border(1.5.dp, ink, RoundedCornerShape(8.dp)).padding(horizontal = 14.dp, vertical = 8.dp),
        verticalArrangement = Arrangement.spacedBy(2.dp)) {
        stamp.lines().filter { it.isNotBlank() }.forEach { Text(it.trim(), color = ink, fontWeight = FontWeight.Bold, fontSize = 13.sp) }
    }
}

@Composable
private fun StampDialog(current: String, onSave: (String) -> Unit, onDismiss: () -> Unit) {
    var text by remember { mutableStateOf(current) }
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text("🔖 " + stringResource(R.string.doc_stamp_title)) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text(stringResource(R.string.doc_stamp_hint), fontSize = 13.sp)
                OutlinedTextField(text, { text = it }, modifier = Modifier.fillMaxWidth().heightIn(min = 140.dp),
                    placeholder = { Text(stringResource(R.string.doc_stamp_placeholder)) })
            }
        },
        confirmButton = { TextButton(onClick = { onSave(text.lines().map { it.trim() }.filter { it.isNotEmpty() }.joinToString("\n")) }) { Text(stringResource(R.string.save)) } },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) } })
}

/** عرض تحرير: الورقة كما ستُطبع، مع التعديل والسحب والحذف. */
@Composable
private fun DocumentView(d: DocumentEntity, subject: String?, html: String, onEdit: () -> Unit, onExport: () -> Unit,
                         onDelete: () -> Unit, onEditStamp: () -> Unit, stampMissing: Boolean, onClose: () -> Unit) {
    androidx.activity.compose.BackHandler(onBack = onClose)
    Column(Modifier.fillMaxSize().padding(vertical = 10.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        TextButton(onClick = onClose, contentPadding = PaddingValues(0.dp)) { Text("→ " + stringResource(R.string.doc_back_list)) }
        Text(listOfNotNull(docTypeLabel(d.type), subject).joinToString(" — ") + "\n" +
            stringResource(R.string.doc_updated, dateFmt.format(Date(d.updatedAt))),
            fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
        FlowRowButtons {
            Button(onClick = onEdit) { Text("✏️ " + stringResource(R.string.edit)) }
            OutlinedButton(onClick = onExport) { Text("📄 " + stringResource(R.string.doc_pdf)) }
            if (stampMissing) TextButton(onClick = onEditStamp) { Text("🔖 " + stringResource(R.string.doc_stamp_write)) }
            TextButton(onClick = onDelete) { Text(stringResource(R.string.delete), color = MaterialTheme.colorScheme.error) }
        }
        Card(Modifier.fillMaxWidth().weight(1f), colors = CardDefaults.cardColors(containerColor = androidx.compose.ui.graphics.Color.White)) {
            DocSheetPreview(html, Modifier.fillMaxSize())
        }
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun FlowRowButtons(content: @Composable () -> Unit) {
    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) { content() }
}

/** زر في شريط الكتابة: نص يُدرج عند المؤشر؛ ‸ مكان المؤشر بعد الإدراج. math = معادلة (تُحاط بـ $ إن لم تكن داخل معادلة). */
private data class Snip(val label: String, val text: String, val math: Boolean = true)

private val MATH_SNIPS = listOf(
    Snip("a/b", "\\frac{‸}{}"), Snip("√", "\\sqrt{‸}"), Snip("xⁿ", "^{‸}"), Snip("xₙ", "_{‸}"),
    Snip("AB→", "\\overrightarrow{‸}"), Snip("|x|", "\\left|‸\\right|"), Snip("lim", "\\displaystyle\\lim_{x \\to +\\infty} ‸"),
    Snip("∫", "\\displaystyle\\int_{a}^{b} ‸ \\,dx"), Snip("Σ", "\\displaystyle\\sum_{k=0}^{n} ‸"), Snip("{ ⋮", "\\begin{cases} ‸ \\\\  \\end{cases}"),
    Snip("ln", "\\ln(‸)"), Snip("eˣ", "e^{‸}"), Snip("ℝ", "\\mathbb{R}"), Snip("∈", "\\in "), Snip("∞", "\\infty"),
    Snip("≤", "\\leq "), Snip("≥", "\\geq "), Snip("≠", "\\neq "), Snip("±", "\\pm "), Snip("×", "\\times "),
    Snip("π", "\\pi"), Snip("α", "\\alpha"), Snip("β", "\\beta"), Snip("θ", "\\theta"), Snip("Δ", "\\Delta"),
    Snip("λ", "\\lambda"), Snip("ω", "\\omega"), Snip("μ", "\\mu"), Snip("σ", "\\sigma"), Snip("φ", "\\varphi"),
    Snip("( ⋮ )", "\\begin{pmatrix} ‸ & \\\\  & \\end{pmatrix}"), Snip("Cⁿₖ", "\\binom{‸}{}"), Snip("ÂBC", "\\widehat{‸}"),
    Snip("z̄", "\\overline{‸}"), Snip("°", "^{\\circ}"), Snip("⇒", "\\Rightarrow "), Snip("⇔", "\\Leftrightarrow "),
    Snip("∀", "\\forall "), Snip("∃", "\\exists "), Snip("∪", "\\cup "), Snip("∩", "\\cap "), Snip("⊂", "\\subset "),
    Snip("≈", "\\approx "), Snip("·", "\\cdot "), Snip("[a;b]", "\\left[‸\\,;\\,\\right]"),
    Snip("unité", "\\ \\text{‸}"), Snip("⚗ ce", "\\ce{‸}"), Snip("⚗ →", "\\ce{ ‸ -> }")
)

/** محرر الورقة: النوع، المادة، رأس الورقة، العنوان، والنص مع شريط المعادلات والجداول والمنحنيات والصور، ومعاينة. */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun DocumentEditor(
    doc: DocumentEntity,
    levelSubjects: List<Pair<String, String>>,
    stamp: String,
    frUi: Boolean,
    sheet: (DocumentEntity) -> String,
    onSave: (DocumentEntity) -> Unit,
    onExport: (DocumentEntity) -> Unit,
    onEditStamp: () -> Unit,
    onClose: () -> Unit
) {
    androidx.activity.compose.BackHandler(onBack = onClose)
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var type by remember { mutableStateOf(doc.type) }
    var subject by remember { mutableStateOf(doc.subjectCode) }
    var title by remember { mutableStateOf(doc.title) }
    var body by remember { mutableStateOf(TextFieldValue(doc.body)) }
    val head0 = remember { DocHead.parse(doc.header) }
    var school by remember { mutableStateOf(head0.school) }
    var cls by remember { mutableStateOf(head0.cls) }
    var teacher by remember { mutableStateOf(head0.teacher) }
    var date by remember { mutableStateOf(head0.date) }
    var duration by remember { mutableStateOf(head0.duration) }
    val images = remember {
        mutableStateMapOf<String, String>().apply {
            try { val o = JSONObject(doc.images); o.keys().forEach { k -> put(k, o.getString(k)) } } catch (_: Exception) {}
        }
    }
    var preview by remember { mutableStateOf(false) }
    var graphDialog by remember { mutableStateOf(false) }
    var quranDialog by remember { mutableStateOf(false) }
    var showHelp by remember { mutableStateOf(false) }
    val lang = DocLang.of(subject, frUi)
    // تاريخ الورقة الجديدة: الشهر الحالي بلغة المادة (يتبع المادة حتى يكتبه الأستاذ بيده)
    var dateTouched by remember { mutableStateOf(head0.date.isNotBlank()) }
    LaunchedEffect(lang) { if (!dateTouched) date = DocSheet.monthYear(lang) }

    fun current(): DocumentEntity {
        val text = body.text
        // الصور التي حُذفت إشاراتها من النص لا تُحفظ
        val used = JSONObject().apply { images.forEach { (k, v) -> if ("[[img:$k" in text) put(k, v) } }
        return doc.copy(type = type, title = title.trim(), body = text, updatedAt = System.currentTimeMillis(), subjectCode = subject,
            header = DocHead(school.trim(), cls.trim(), teacher.trim(), date.trim(), duration.trim()).toJson(),
            images = if (used.length() == 0) "" else used.toString())
    }

    fun insert(raw: String, math: Boolean) {
        val v = body
        val before = v.text.substring(0, v.selection.min)
        val insideMath = before.count { it == '$' } % 2 == 1
        var snippet = if (math && !insideMath) "\$" + raw + "\$" else raw
        if (!snippet.contains('‸')) snippet += "‸"
        val cursor = snippet.indexOf('‸')
        snippet = snippet.replace("‸", "")
        val text = before + snippet + v.text.substring(v.selection.max)
        body = TextFieldValue(text, TextRange(before.length + cursor))
    }

    val pickImage = rememberLauncherForActivityResult(ActivityResultContracts.GetContent()) { uri: Uri? ->
        if (uri != null) scope.launch {
            val b64 = withContext(Dispatchers.IO) { encodeImage(context, uri) }
            if (b64 == null) {
                android.widget.Toast.makeText(context, context.getString(R.string.doc_img_fail), android.widget.Toast.LENGTH_SHORT).show()
            } else if (images.values.sumOf { it.length } + b64.length > MAX_IMAGES_CHARS) {
                // الوثيقة تُحفظ في سطر واحد من قاعدة البيانات: حدّ لحجم صورها حتى لا يتعذر فتحها
                android.widget.Toast.makeText(context, context.getString(R.string.doc_img_limit), android.widget.Toast.LENGTH_LONG).show()
            } else {
                val id = UUID.randomUUID().toString().take(8)
                images[id] = b64
                insert("\n[[img:$id]]\n", math = false)
            }
        }
    }

    if (quranDialog) QuranDialog(onInsert = { ref -> quranDialog = false; insert("\n[[قرآن: $ref]]\n", math = false) },
        onDismiss = { quranDialog = false })
    if (graphDialog) GraphDialog(onInsert = { spec -> graphDialog = false; insert("\n[[courbe: $spec]]\n", math = false) },
        onDismiss = { graphDialog = false })
    if (showHelp) AlertDialog(onDismissRequest = { showHelp = false },
        title = { Text(stringResource(R.string.doc_help_title)) },
        text = { Text(stringResource(R.string.doc_help), fontSize = 13.sp, lineHeight = 20.sp,
            modifier = Modifier.verticalScroll(rememberScrollState())) },
        confirmButton = { TextButton(onClick = { showHelp = false }) { Text(stringResource(R.string.ok)) } })

    Column(Modifier.fillMaxSize().padding(vertical = 10.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            FilterChip(selected = !preview, onClick = { preview = false }, label = { Text("✏️ " + stringResource(R.string.doc_write)) })
            FilterChip(selected = preview, onClick = { preview = true }, label = { Text("👁 " + stringResource(R.string.doc_preview)) })
        }
        if (preview) {
            Card(Modifier.fillMaxWidth().weight(1f), colors = CardDefaults.cardColors(containerColor = androidx.compose.ui.graphics.Color.White)) {
                DocSheetPreview(sheet(current()), Modifier.fillMaxSize())
            }
        } else Column(Modifier.fillMaxWidth().weight(1f).verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                (DocType.ALL + listOf(doc.type).filter { it !in DocType.ALL }).forEach { t ->
                    FilterChip(selected = type == t, onClick = { type = t }, label = { Text(docTypeLabel(t)) })
                }
            }
            if (levelSubjects.isNotEmpty()) {
                Text(stringResource(R.string.doc_subject), fontSize = 13.sp, fontWeight = FontWeight.Bold)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    levelSubjects.forEach { (code, name) ->
                        FilterChip(selected = subject == code, onClick = { subject = if (subject == code) "" else code }, label = { Text(name) })
                    }
                }
            }
            // رأس الورقة
            Card(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(10.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("🧾 " + stringResource(R.string.doc_head_title), fontWeight = FontWeight.Bold)
                    OutlinedTextField(school, { school = it }, label = { Text(stringResource(R.string.doc_head_school)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(cls, { cls = it }, label = { Text(stringResource(R.string.doc_head_class)) }, singleLine = true, modifier = Modifier.weight(1f))
                        OutlinedTextField(date, { date = it; dateTouched = true }, label = { Text(stringResource(R.string.doc_head_date)) }, singleLine = true, modifier = Modifier.weight(1f))
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(teacher, { teacher = it }, label = { Text(stringResource(R.string.doc_head_teacher)) }, singleLine = true, modifier = Modifier.weight(1f))
                        if (DocType.timed(type)) OutlinedTextField(duration, { duration = it }, label = { Text(stringResource(R.string.doc_head_duration)) },
                            singleLine = true, modifier = Modifier.weight(1f))
                    }
                }
            }
            OutlinedTextField(title, { title = it }, label = { Text(stringResource(R.string.doc_title)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
            // شريط الكتابة: معادلات، عناوين التمارين، إطار، جدول، منحنى، صورة
            val exLabel = when (lang) { DocLang.AR -> "التمرين 1 || (‸ ن)"; DocLang.FR -> "Exercice 1 || (‸ points)"; DocLang.EN -> "Exercise 1 || (‸ marks)" }
            Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                ToolChip("# " + stringResource(R.string.doc_tool_exercise)) { insert("\n# $exLabel\n", math = false) }
                ToolChip("▭ " + stringResource(R.string.doc_tool_box)) { insert("\n> ‸\n", math = false) }
                ToolChip("▦ " + stringResource(R.string.doc_tool_table)) { insert("\n| x | ‸ |  |  |\n| f(x) |  |  |  |\n", math = false) }
                ToolChip("📈 " + stringResource(R.string.doc_tool_graph)) { graphDialog = true }
                ToolChip("🖼 " + stringResource(R.string.doc_tool_image)) { pickImage.launch("image/*") }
                ToolChip("📖 " + stringResource(R.string.doc_tool_quran)) { quranDialog = true }
                ToolChip("$ " + stringResource(R.string.doc_tool_formula)) { insert("$‸$", math = false) }
                ToolChip("✒ " + stringResource(R.string.doc_tool_verse)) { insert("\n‸ *** \n", math = false) }
                ToolChip("«»") { insert("«‸»", math = false) }
                ToolChip("📃 " + stringResource(R.string.doc_tool_text)) { insert("\n[[نص]]\n‸\n[[/نص]]\n", math = false) }
                ToolChip("…… " + stringResource(R.string.doc_tool_lines)) { insert("\n[[سطور: 3]]\n", math = false) }
                ToolChip("☐") { insert("☐ ", math = false) }
                ToolChip("⇔ " + stringResource(R.string.doc_tool_center)) { insert("\n^ ‸", math = false) }
                ToolChip("⤓ " + stringResource(R.string.doc_tool_page)) { insert("\n[[صفحة]]\n", math = false) }
                ToolChip("↗") { insert("↗", math = false) }
                ToolChip("↘") { insert("↘", math = false) }
                ToolChip("**B**") { insert("**‸**", math = false) }
                ToolChip("❔") { showHelp = true }
            }
            CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr) {
                Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                    MATH_SNIPS.forEach { s -> ToolChip(s.label) { insert(s.text, s.math) } }
                }
            }
            OutlinedTextField(body, { body = it }, label = { Text(stringResource(R.string.doc_body)) },
                textStyle = LocalTextStyle.current.copy(textDirection = TextDirection.Content),
                modifier = Modifier.fillMaxWidth().heightIn(min = 320.dp))
            StampCard(stamp, onEditStamp)
        }
        val canSave = body.text.isNotBlank() || title.isNotBlank()
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button(onClick = { onSave(current()) }, enabled = canSave) { Text(stringResource(R.string.save)) }
            OutlinedButton(enabled = canSave, onClick = { onExport(current()) }) { Text(stringResource(R.string.doc_pdf)) }
            TextButton(onClick = onClose) { Text(stringResource(R.string.cancel)) }
        }
    }
}

@Composable
private fun ToolChip(label: String, onClick: () -> Unit) {
    AssistChip(onClick = onClick, label = { Text(label, fontSize = 13.sp, maxLines = 1) })
}

/** إدراج آيات من المصحف: السورة ومن آية إلى آية؛ النص يُؤخذ من المصحف المحفوظ في التطبيق. */
@Composable
private fun QuranDialog(onInsert: (String) -> Unit, onDismiss: () -> Unit) {
    val context = LocalContext.current
    val names = remember { try { com.elyedali.daftarustadh.data.QuranText.suraNames(context) } catch (e: Exception) { emptyList() } }
    var query by remember { mutableStateOf("") }
    var sura by remember { mutableStateOf(0) }
    var from by remember { mutableStateOf("1") }
    var to by remember { mutableStateOf("") }
    val count = remember(sura) { if (sura > 0) com.elyedali.daftarustadh.data.QuranText.ayahCount(context, sura) else 0 }
    val a1 = from.trim().toIntOrNull()
    val a2 = to.trim().toIntOrNull() ?: a1
    val ok = sura > 0 && a1 != null && a2 != null && a1 >= 1 && a2 >= a1 && a2 <= count && a2 - a1 < 60
    val previewText = remember(sura, a1, a2, ok) {
        if (!ok) "" else com.elyedali.daftarustadh.data.QuranText.ayat(context, sura, a1!!, a2!!).joinToString(" ") { (a, t) -> "$t ($a)" }
    }
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text("📖 " + stringResource(R.string.doc_quran_title)) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                if (sura == 0) {
                    OutlinedTextField(query, { query = it }, label = { Text(stringResource(R.string.doc_quran_sura)) }, singleLine = true,
                        modifier = Modifier.fillMaxWidth())
                    val shown = names.mapIndexed { k, n -> (k + 1) to n }
                        .filter { (k, n) -> query.isBlank() || n.contains(query.trim()) || k.toString() == query.trim() }
                    LazyColumn(Modifier.fillMaxWidth().heightIn(max = 260.dp)) {
                        items(shown, key = { it.first }) { (k, n) ->
                            Text("$k. $n", modifier = Modifier.fillMaxWidth().clickable { sura = k; from = "1"; to = "" }.padding(vertical = 9.dp))
                        }
                    }
                } else {
                    Row(verticalAlignment = androidx.compose.ui.Alignment.CenterVertically) {
                        Text("سورة " + names.getOrElse(sura - 1) { "" } + " — " + stringResource(R.string.doc_quran_count, count),
                            fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
                        TextButton(onClick = { sura = 0 }) { Text(stringResource(R.string.doc_quran_change)) }
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(from, { from = it.filter(Char::isDigit) }, label = { Text(stringResource(R.string.doc_quran_from)) },
                            singleLine = true, modifier = Modifier.weight(1f))
                        OutlinedTextField(to, { to = it.filter(Char::isDigit) }, label = { Text(stringResource(R.string.doc_quran_to)) },
                            singleLine = true, modifier = Modifier.weight(1f))
                    }
                    if (previewText.isNotEmpty()) Text(previewText, fontSize = 15.sp, lineHeight = 26.sp,
                        modifier = Modifier.heightIn(max = 180.dp).verticalScroll(rememberScrollState()))
                }
            }
        },
        confirmButton = {
            TextButton(enabled = ok, onClick = { onInsert(if (a1 == a2) "$sura:$a1" else "$sura:$a1-$a2") }) { Text(stringResource(R.string.doc_insert)) }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) } })
}

/** إدراج منحنى: الدالة (ودالة ثانية اختيارًا) ومجال x (ومجال y اختيارًا). */
@Composable
private fun GraphDialog(onInsert: (String) -> Unit, onDismiss: () -> Unit) {
    var f by remember { mutableStateOf("") }
    var g by remember { mutableStateOf("") }
    var x1 by remember { mutableStateOf("-4") }
    var x2 by remember { mutableStateOf("4") }
    var y1 by remember { mutableStateOf("") }
    var y2 by remember { mutableStateOf("") }
    var pts by remember { mutableStateOf("") }
    var asy by remember { mutableStateOf("") }
    fun n(s: String) = s.trim().replace(',', '.').toDoubleOrNull()
    val ok = f.isNotBlank() && n(x1) != null && n(x2) != null && n(x1)!! < n(x2)!!
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text("📈 " + stringResource(R.string.doc_graph_title)) },
        text = {
            CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr) {
                Column(Modifier.verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    OutlinedTextField(f, { f = it }, label = { Text("f(x) =") }, singleLine = true, placeholder = { Text("x^2 - 2x + 1") })
                    OutlinedTextField(g, { g = it }, label = { Text("g(x) = (" + stringResource(R.string.doc_optional) + ")") }, singleLine = true,
                        placeholder = { Text("ln(x)") })
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(x1, { x1 = it }, label = { Text("x min") }, singleLine = true, modifier = Modifier.weight(1f))
                        OutlinedTextField(x2, { x2 = it }, label = { Text("x max") }, singleLine = true, modifier = Modifier.weight(1f))
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(y1, { y1 = it }, label = { Text("y min") }, singleLine = true, modifier = Modifier.weight(1f))
                        OutlinedTextField(y2, { y2 = it }, label = { Text("y max") }, singleLine = true, modifier = Modifier.weight(1f))
                    }
                    OutlinedTextField(pts, { pts = it }, label = { Text(stringResource(R.string.doc_graph_points)) }, singleLine = true,
                        placeholder = { Text("A(1,2) B(0,-1)") }, modifier = Modifier.fillMaxWidth())
                    OutlinedTextField(asy, { asy = it }, label = { Text(stringResource(R.string.doc_graph_asy)) }, singleLine = true,
                        placeholder = { Text("x=1, y=2") }, modifier = Modifier.fillMaxWidth())
                    Text(stringResource(R.string.doc_graph_hint), fontSize = 12.sp)
                }
            }
        },
        confirmButton = {
            TextButton(enabled = ok, onClick = {
                val parts = mutableListOf("f(x)=${f.trim()}")
                if (g.isNotBlank()) parts += "g(x)=${g.trim()}"
                parts += "x=${x1.trim()}..${x2.trim()}"
                if (n(y1) != null && n(y2) != null && n(y1)!! < n(y2)!!) parts += "y=${y1.trim()}..${y2.trim()}"
                if (pts.isNotBlank()) parts += "pts=" + pts.trim().replace(';', ',')
                if (asy.isNotBlank()) parts += "asy=" + asy.trim().replace(';', ',')
                onInsert(parts.joinToString(" ; "))
            }) { Text(stringResource(R.string.doc_insert)) }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) } })
}

/** مجموع حجم صور الورقة الواحدة (base64)، نحو 8 صور عادية. */
private const val MAX_IMAGES_CHARS = 1_200_000

/** صورة للورقة: تُدار حسب EXIF، وتُصغَّر إلى 1200 بكسل، وتُحفظ JPEG بـbase64. */
private fun encodeImage(context: android.content.Context, uri: Uri): String? = try {
    val bytes = context.contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: throw IllegalStateException()
    val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
    BitmapFactory.decodeByteArray(bytes, 0, bytes.size, bounds)
    var sample = 1
    while (maxOf(bounds.outWidth, bounds.outHeight) / (sample * 2) >= 1200) sample *= 2
    var bmp = BitmapFactory.decodeByteArray(bytes, 0, bytes.size, BitmapFactory.Options().apply { inSampleSize = sample })
        ?: throw IllegalStateException()
    val rot = try {
        when (androidx.exifinterface.media.ExifInterface(bytes.inputStream()).getAttributeInt(
            androidx.exifinterface.media.ExifInterface.TAG_ORIENTATION, androidx.exifinterface.media.ExifInterface.ORIENTATION_NORMAL)) {
            androidx.exifinterface.media.ExifInterface.ORIENTATION_ROTATE_90 -> 90f
            androidx.exifinterface.media.ExifInterface.ORIENTATION_ROTATE_180 -> 180f
            androidx.exifinterface.media.ExifInterface.ORIENTATION_ROTATE_270 -> 270f
            else -> 0f
        }
    } catch (_: Exception) { 0f }
    val scale = minOf(1f, 1200f / maxOf(bmp.width, bmp.height))
    if (rot != 0f || scale < 1f) {
        val m = Matrix().apply { postScale(scale, scale); postRotate(rot) }
        bmp = Bitmap.createBitmap(bmp, 0, 0, bmp.width, bmp.height, m, true)
    }
    // الخلفية الشفافة (PNG) تصير بيضاء
    val out = Bitmap.createBitmap(bmp.width, bmp.height, Bitmap.Config.ARGB_8888)
    android.graphics.Canvas(out).apply { drawColor(android.graphics.Color.WHITE); drawBitmap(bmp, 0f, 0f, null) }
    val buf = ByteArrayOutputStream()
    out.compress(Bitmap.CompressFormat.JPEG, 82, buf)
    Base64.encodeToString(buf.toByteArray(), Base64.NO_WRAP)
} catch (e: Exception) { null }
