package com.elyedali.daftarustadh.ui

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Matrix
import android.net.Uri
import android.os.Handler
import android.os.Looper
import android.util.Base64
import android.webkit.JavascriptInterface
import android.webkit.WebView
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
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.TextRange
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.TextFieldValue
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import com.elyedali.daftarustadh.R
import com.elyedali.daftarustadh.data.DocType
import com.elyedali.daftarustadh.data.DocumentEntity
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONObject
import org.json.JSONTokener
import java.io.ByteArrayOutputStream
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.UUID

@Composable
fun docTypeLabel(t: String): String = stringResource(
    when (t) {
        DocType.TEST -> R.string.doc_test; DocType.EXAM -> R.string.doc_exam; DocType.SERIES -> R.string.doc_series
        DocType.LESSON -> R.string.doc_lesson; DocType.REQUEST -> R.string.doc_request
        DocType.ANNOUNCE -> R.string.adoc_announce; DocType.CIRCULAR -> R.string.adoc_circular; DocType.NOTE -> R.string.adoc_note
        DocType.CONVOCATION -> R.string.adoc_convocation; DocType.MINUTES -> R.string.adoc_minutes; DocType.LETTER -> R.string.adoc_letter
        else -> R.string.doc_other
    }
)

private val dateFmt get() = SimpleDateFormat("dd/MM/yyyy HH:mm", Locale.US)

/**
 * «تحريراتي» لمستوى (في البرنامج السنوي): يكتب الأستاذ اختبارًا أو امتحانًا أو سلسلة تمارين أو درسًا
 * على الورقة نفسها كما ستُطبع (رأس، نص منسق، معادلات، جداول، منحنيات، آيات، صور، وطابعه في آخرها)،
 * ويتصفحها ويكبّرها بالأصابع، ويسحبها PDF.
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
    onLastHeader: (String) -> Unit = {},
    /** وثيقة تُفتح مباشرة (مثل ورقة امتحان أُنشئت من مقترحات الامتحانات). */
    openId: String? = null,
    onOpened: () -> Unit = {}
) {
    var viewingId by rememberSaveable { mutableStateOf<String?>(null) }
    LaunchedEffect(openId, documents.any { it.id == openId }) {
        if (openId != null && documents.any { it.id == openId }) { viewingId = openId; onOpened() }
    }
    var editing by remember { mutableStateOf<DocumentEntity?>(null) }
    var toDelete by remember { mutableStateOf<DocumentEntity?>(null) }
    var editStamp by remember { mutableStateOf(false) }
    // بلا طابع لا يُسحب تحرير: يُطلب الطابع أولًا ثم يُسحب
    var exportAfterStamp by remember { mutableStateOf<DocumentEntity?>(null) }
    fun export(d: DocumentEntity) { if (stamp.isBlank() && !com.elyedali.daftarustadh.data.DocType.timed(d.type)) { exportAfterStamp = d; editStamp = true } else onExport(d) }
    fun subjectName(code: String) = levelSubjects.firstOrNull { it.first == code }?.second
    val stampLines = stamp.lines().map { it.trim() }.filter { it.isNotEmpty() }
    val appContext = LocalContext.current.applicationContext

    if (editStamp) StampDialog(stamp, onSave = { s ->
        onSaveStamp(s); editStamp = false
        exportAfterStamp?.let { d -> if (s.isNotBlank()) onExport(d) }; exportAfterStamp = null
    }, onDismiss = { editStamp = false; exportAfterStamp = null })
    toDelete?.let { d ->
        SensitiveConfirmDialog(stringResource(R.string.doc_delete), d.title.ifBlank { docTypeLabel(d.type) },
            onConfirm = { onDelete(d); toDelete = null; if (viewingId == d.id) viewingId = null }, onDismiss = { toDelete = null })
    }

    editing?.let { cur ->
        PaperEditor(cur, isNew = documents.none { it.id == cur.id }, levelSubjects, stampLines, frUi, subjectNameFor,
            onSave = { onSave(it); onLastHeader(it.header); viewingId = it.id; editing = null },
            onExport = { onSave(it); onLastHeader(it.header); export(it) },
            onEditStamp = { editStamp = true }, onClose = { editing = null })
        return
    }
    documents.firstOrNull { it.id == viewingId }?.let { d ->
        val lang = DocLang.forDoc(d.subjectCode, frUi, DocHead.parse(d.header))
        val html = DocSheet.html(appContext, d.type, d.title, d.body, d.images, DocHead.parse(d.header),
            d.subjectCode.takeIf { it.isNotBlank() }?.let { subjectNameFor(it, lang) }, lang, stampLines, DocMode.VIEW)
        DocumentView(d, subjectName(d.subjectCode), html,
            onEdit = { editing = d }, onExport = { export(d) }, onDelete = { toDelete = d },
            onEditStamp = { editStamp = true }, stampMissing = stamp.isBlank() && !com.elyedali.daftarustadh.data.DocType.timed(d.type), onClose = { viewingId = null })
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
                // رأس الورقة الجديدة: آخر رأس استعمله الأستاذ (المؤسسة، القسم، اسمه)؛ التاريخ يُقترح حسب لغة المادة
                val last = DocHead.parse(lastHeader)
                val head = last.copy(teacher = last.teacher.ifBlank { stampLines.firstOrNull().orEmpty() }, date = "", lang = "")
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

/** تصفح تحرير وقراءته: الورقة كما ستُطبع (تُكبَّر بالأصابع)، مع التعديل والسحب والحذف. */
@Composable
private fun DocumentView(d: DocumentEntity, subject: String?, html: String, onEdit: () -> Unit, onExport: () -> Unit,
                         onDelete: () -> Unit, onEditStamp: () -> Unit, stampMissing: Boolean, onClose: () -> Unit) {
    androidx.activity.compose.BackHandler(onBack = onClose)
    Column(Modifier.fillMaxSize().padding(vertical = 8.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            TextButton(onClick = onClose, contentPadding = PaddingValues(0.dp)) { Text("→ " + stringResource(R.string.doc_back_list)) }
            Spacer(Modifier.weight(1f))
            Text(listOfNotNull(docTypeLabel(d.type), subject).joinToString(" — "), fontSize = 12.sp,
                color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        FlowRowButtons {
            Button(onClick = onEdit) { Text("✏️ " + stringResource(R.string.edit)) }
            OutlinedButton(onClick = onExport) { Text("📄 " + stringResource(R.string.doc_pdf)) }
            if (stampMissing) TextButton(onClick = onEditStamp) { Text("🔖 " + stringResource(R.string.doc_stamp_write)) }
            TextButton(onClick = onDelete) { Text(stringResource(R.string.delete), color = MaterialTheme.colorScheme.error) }
        }
        Text(stringResource(R.string.doc_updated, dateFmt.format(Date(d.updatedAt))) + " — " + stringResource(R.string.doc_zoom_hint),
            fontSize = 11.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
        DocSheetPreview(html, Modifier.fillMaxWidth().weight(1f))
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun FlowRowButtons(content: @Composable () -> Unit) {
    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) { content() }
}

/** طلب تعديل عنصر على الورقة (لمسة على معادلة أو منحنى أو صورة أو الرأس…). */
private data class EditReq(val kind: String, val key: String, val data: String)

/** جسر صفحة الورقة: تُستدعى من JavaScript في خيط آخر، فتُنقل إلى الخيط الرئيسي. */
private class PaperBridge(
    private val context: android.content.Context,
    private val onEdit: (EditReq) -> Unit,
    private val onChanged: () -> Unit
) {
    private val main = Handler(Looper.getMainLooper())
    @JavascriptInterface fun quran(ref: String): String = DocSheet.quranJson(context, ref)?.toString() ?: "null"
    @JavascriptInterface fun edit(kind: String, key: String, data: String) { main.post { onEdit(EditReq(kind, key, data)) } }
    @JavascriptInterface fun changed() { main.post { onChanged() } }
    @JavascriptInterface fun ready() {}
}

private fun q(s: String): String = JSONObject.quote(s)

/** نتيجة evaluateJavascript لنص: سلسلة JSON. */
private fun jsString(v: String?): String? = try { JSONTokener(v ?: "null").nextValue() as? String } catch (e: Exception) { null }

/**
 * محرر الورقة: يكتب الأستاذ على الورقة نفسها كما ستُطبع، ويكبّرها بالأصابع للكتابة أو التصفح.
 * أزرار التنسيق تعمل على الكلمات المحددة (أو على ما سيُكتب بعد المؤشر)، وأزرار الإدراج تضع العنصر عند المؤشر.
 * لمسة على معادلة أو منحنى أو صورة أو سطور الإجابة تفتح تعديلها، ولمسة على الرأس تفتح بيانات الورقة.
 */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun PaperEditor(
    doc: DocumentEntity,
    isNew: Boolean,
    levelSubjects: List<Pair<String, String>>,
    stampLines: List<String>,
    frUi: Boolean,
    subjectNameFor: (String, DocLang) -> String?,
    onSave: (DocumentEntity) -> Unit,
    onExport: (DocumentEntity) -> Unit,
    onEditStamp: () -> Unit,
    onClose: () -> Unit,
    admin: AdminInfo? = null
) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var type by remember { mutableStateOf(doc.type) }
    var subject by remember { mutableStateOf(doc.subjectCode) }
    var title by remember { mutableStateOf(doc.title) }
    var head by remember {
        mutableStateOf(DocHead.parse(doc.header).let { h ->
            when {
                h.date.isNotBlank() -> h
                admin != null -> h.copy(date = SimpleDateFormat("dd/MM/yyyy", Locale.US).format(Date()))
                else -> h.copy(date = DocSheet.monthYear(DocLang.of(doc.subjectCode, frUi)))
            }
        })
    }
    // نص الورقة كما حُفظ آخر مرة في هذه الشاشة (يُحدَّث قبل إعادة رسم الورقة فقط)
    var body by remember { mutableStateOf(doc.body) }
    val images = remember {
        mutableStateMapOf<String, String>().apply {
            try { val o = JSONObject(doc.images); o.keys().forEach { k -> put(k, o.getString(k)) } } catch (_: Exception) {}
        }
    }
    var dirty by remember { mutableStateOf(false) }
    var web by remember { mutableStateOf<WebView?>(null) }
    var req by remember { mutableStateOf<EditReq?>(null) }
    var metaDialog by remember { mutableStateOf(isNew) }
    var newMath by remember { mutableStateOf(false) }
    var newGraph by remember { mutableStateOf(false) }
    var newQuran by remember { mutableStateOf(false) }
    var newLines by remember { mutableStateOf(false) }
    var askClose by remember { mutableStateOf(false) }
    var showHelp by remember { mutableStateOf(false) }
    val lang = if (admin != null) DocLang.ofAdmin(head) else DocLang.forDoc(subject, frUi, head)
    val stampEmpty = stringResource(R.string.doc_stamp_tap)

    fun imagesJson(html: String): String {
        val used = JSONObject().apply { images.forEach { (k, v) -> if ("data-id=\"$k\"" in html || "[[img:$k" in html) put(k, v) } }
        return if (used.length() == 0) "" else used.toString()
    }
    fun pageHtml(b: String) = DocSheet.html(context, type, title, b, imagesJson(b), head,
        subject.takeIf { it.isNotBlank() }?.let { subjectNameFor(it, lang) }, lang, stampLines, DocMode.EDIT, stampEmpty, admin)
    fun js(code: String) { web?.evaluateJavascript(code, null) }
    /** نص الورقة الحالي من الصفحة. */
    fun withBody(then: (String) -> Unit) {
        val w = web ?: return then(body)
        w.evaluateJavascript("window.DOCED ? DOCED.get() : null") { v -> then(jsString(v) ?: body) }
    }
    fun entity(html: String) = doc.copy(type = type, title = title.trim(), body = html, updatedAt = System.currentTimeMillis(),
        subjectCode = subject, header = head.toJson(), images = imagesJson(html))
    /** إعادة رسم الورقة (بعد تغيير بياناتها أو الطابع) مع الاحتفاظ بما كُتب. */
    fun reload() { withBody { b -> body = b; web?.let { w -> w.tag = null } ; web?.loadDataWithBaseURL(DocSheet.BASE_URL, pageHtml(b), "text/html", "utf-8", null) } }
    LaunchedEffect(stampLines) { if (web != null) reload() }

    val bridge = remember {
        PaperBridge(context.applicationContext, onEdit = { r ->
            when (r.kind) { "head" -> metaDialog = true; "stamp" -> onEditStamp(); else -> req = r }
        }, onChanged = { dirty = true })
    }

    // صورة تنتظر القص: جديدة (id فارغ) أو موجودة في الورقة (id الصورة ومفتاح موضعها)
    var cropSrc by remember { mutableStateOf<Triple<Bitmap, String, String>?>(null) }
    fun insertImage(b64: String?) {
            when {
                b64 == null -> android.widget.Toast.makeText(context, context.getString(R.string.doc_img_fail), android.widget.Toast.LENGTH_SHORT).show()
                images.values.sumOf { it.length } + b64.length > MAX_IMAGES_CHARS ->
                    // الوثيقة تُحفظ في سطر واحد من قاعدة البيانات: حدّ لحجم صورها حتى لا يتعذر فتحها
                    android.widget.Toast.makeText(context, context.getString(R.string.doc_img_limit), android.widget.Toast.LENGTH_LONG).show()
                else -> {
                    val id = UUID.randomUUID().toString().take(8)
                    images[id] = b64
                    js("DOCED.image(${q(id)}, ${q(b64)})")
                    dirty = true
                }
            }
    }
    val pickImage = rememberLauncherForActivityResult(ActivityResultContracts.GetContent()) { uri: Uri? ->
        if (uri != null) scope.launch {
            val bmp = withContext(Dispatchers.IO) { loadImage(context, uri) }
            if (bmp == null) insertImage(null) else cropSrc = Triple(bmp, "", "")
        }
    }
    cropSrc?.let { (bmp, id, k) ->
        ImageCropDialog(bmp, showWhole = id.isEmpty(), onDismiss = { cropSrc = null }, onDone = { out ->
            cropSrc = null
            scope.launch {
                val b64 = withContext(Dispatchers.IO) { encodeBitmap(out) }
                if (id.isEmpty() || b64 == null) insertImage(b64)
                else {
                    // قص صورة موجودة: تُستبدل بياناتها في مكانها
                    images[id] = b64
                    js("DOCED.replaceImage(${q(k)}, ${q(id)}, ${q(b64)})")
                    dirty = true
                }
            }
        })
    }

    androidx.activity.compose.BackHandler { if (dirty) askClose = true else onClose() }

    // ---- النوافذ ----
    if (metaDialog && admin != null) AdminMetaDialog(type, title, head,
        onDone = { t, ti, h -> type = t; title = ti; head = h; metaDialog = false; dirty = true; reload() },
        onDismiss = { metaDialog = false })
    else if (metaDialog) MetaDialog(type, subject, title, head, levelSubjects, frUi,
        onDone = { t, s, ti, h0 ->
            val langChanged = DocLang.of(s, frUi) != lang
            // تغيير المادة يعيد الورقة إلى لغة المادة
            val h = if (s != subject) h0.copy(lang = "") else h0
            type = t; subject = s; title = ti
            // التاريخ المقترح يتبع لغة المادة ما لم يغيّره الأستاذ
            head = if (langChanged && h.date == DocSheet.monthYear(lang)) h.copy(date = DocSheet.monthYear(DocLang.of(s, frUi))) else h
            metaDialog = false; dirty = true; reload()
        }, onDismiss = { metaDialog = false })
    if (newMath) MathDialog("", false, isNew = true, onDone = { tex, d -> newMath = false; if (tex.isNotBlank()) js("DOCED.math(${q(tex)}, $d)") },
        onDelete = null, onDismiss = { newMath = false })
    if (newGraph) GraphDialog("", onInsert = { spec -> newGraph = false; js("DOCED.graph(${q(spec)})") }, onDelete = null, onDismiss = { newGraph = false })
    if (newQuran) QuranDialog(level = if (admin != null) null else doc.levelCode, onInsert = { ref -> newQuran = false; js("DOCED.quran(${q(ref)})") }, onDismiss = { newQuran = false })
    if (newLines) NumberDialog(stringResource(R.string.doc_tool_lines), 3, 1, 40, onDone = { n -> newLines = false; js("DOCED.lines($n)") },
        onDelete = null, onDismiss = { newLines = false })
    req?.let { r ->
        when (r.kind) {
            "math" -> MathDialog(r.data.drop(1), r.data.startsWith("D"), isNew = false,
                onDone = { tex, d -> req = null; js("DOCED.setMath(${q(r.key)}, ${q(tex)}, $d)") },
                onDelete = { req = null; js("DOCED.remove(${q(r.key)})") }, onDismiss = { req = null })
            "graph" -> GraphDialog(r.data, onInsert = { spec -> req = null; js("DOCED.setGraph(${q(r.key)}, ${q(spec)})") },
                onDelete = { req = null; js("DOCED.remove(${q(r.key)})") }, onDismiss = { req = null })
            "lines" -> NumberDialog(stringResource(R.string.doc_tool_lines), r.data.toIntOrNull() ?: 3, 1, 40,
                onDone = { n -> req = null; js("DOCED.setLines(${q(r.key)}, $n)") },
                onDelete = { req = null; js("DOCED.remove(${q(r.key)})") }, onDismiss = { req = null })
            "image" -> {
                // «العرض|معرّف الصورة»
                val imgId = r.data.substringAfter('|', "")
                NumberDialog(stringResource(R.string.doc_img_width), r.data.substringBefore('|').toIntOrNull() ?: 60, 15, 100,
                    onDone = { n -> req = null; js("DOCED.setImage(${q(r.key)}, $n)") },
                    onDelete = { req = null; js("DOCED.remove(${q(r.key)})") }, onDismiss = { req = null }, step = 5, unit = "%",
                    extra = images[imgId]?.let { b64 -> ("✂️ " + stringResource(R.string.doc_crop_btn)) to {
                        req = null
                        val bytes = Base64.decode(b64, Base64.DEFAULT)
                        BitmapFactory.decodeByteArray(bytes, 0, bytes.size)?.let { cropSrc = Triple(it, imgId, r.key) }
                        Unit
                    } })
            }
            "quran" -> AlertDialog(onDismissRequest = { req = null },
                title = { Text("📖 " + stringResource(R.string.doc_quran_title)) },
                text = { Text(stringResource(R.string.doc_quran_fixed)) },
                confirmButton = { TextButton(onClick = { req = null }) { Text(stringResource(R.string.ok)) } },
                dismissButton = { TextButton(onClick = { req = null; js("DOCED.remove(${q(r.key)})") }) {
                    Text(stringResource(R.string.delete), color = MaterialTheme.colorScheme.error) } })
            else -> {}
        }
    }
    if (askClose) AlertDialog(onDismissRequest = { askClose = false },
        title = { Text(stringResource(R.string.doc_unsaved)) },
        confirmButton = { TextButton(onClick = { askClose = false; withBody { onSave(entity(it)) } }) { Text(stringResource(R.string.save)) } },
        dismissButton = {
            Row {
                TextButton(onClick = { askClose = false; onClose() }) { Text(stringResource(R.string.doc_discard), color = MaterialTheme.colorScheme.error) }
                TextButton(onClick = { askClose = false }) { Text(stringResource(R.string.cancel)) }
            }
        })
    if (showHelp) AlertDialog(onDismissRequest = { showHelp = false },
        title = { Text(stringResource(R.string.doc_help_title)) },
        text = { Text(stringResource(R.string.doc_help), fontSize = 13.sp, lineHeight = 20.sp, modifier = Modifier.verticalScroll(rememberScrollState())) },
        confirmButton = { TextButton(onClick = { showHelp = false }) { Text(stringResource(R.string.ok)) } })

    // ---- الشاشة ----
    val exLabel = when (lang) { DocLang.AR -> "التمرين 1" to "(… ن)"; DocLang.FR -> "Exercice 1" to "(… points)"; DocLang.EN -> "Exercise 1" to "(… marks)" }
    Column(Modifier.fillMaxSize().padding(vertical = 6.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            OutlinedButton(onClick = { metaDialog = true }, contentPadding = PaddingValues(horizontal = 10.dp)) {
                Text("⚙ " + stringResource(R.string.doc_meta), fontSize = 13.sp)
            }
            Text(listOfNotNull(docTypeLabel(type), levelSubjects.firstOrNull { it.first == subject }?.second, title.takeIf { admin != null && it.isNotBlank() }).joinToString(" — "),
                fontSize = 12.sp, modifier = Modifier.weight(1f), maxLines = 1)
            TextButton(onClick = { showHelp = true }, contentPadding = PaddingValues(0.dp)) { Text("❔") }
        }
        // شريط التنسيق
        ToolRow {
            Tool("B", bold = true) { js("DOCED.cmd('bold')") }
            Tool("I", italic = true) { js("DOCED.cmd('italic')") }
            Tool("U", underline = true) { js("DOCED.cmd('underline')") }
            Tool("A+") { js("DOCED.size(1)") }
            Tool("A−") { js("DOCED.size(-1)") }
            Tool(stringResource(R.string.doc_t_title)) { js("DOCED.title()") }
            Tool("▭ " + stringResource(R.string.doc_t_box)) { js("DOCED.box()") }
            Tool("( )") { js("DOCED.wrap('(', ')')") }
            Tool("[ ]") { js("DOCED.wrap('[', ']')") }
            Tool("« »") { js("DOCED.wrap('«', '»')") }
            if (DocTools.quran(subject, admin != null)) Tool("﴿ ﴾") { js("DOCED.wrap('﴿', '﴾')") }
            Tool("⇥ " + stringResource(R.string.doc_t_right)) { js("DOCED.align('right')") }
            Tool("☰ " + stringResource(R.string.doc_t_center)) { js("DOCED.align('center')") }
            Tool("⇤ " + stringResource(R.string.doc_t_left)) { js("DOCED.align('left')") }
            Tool("1.") { js("DOCED.cmd('insertOrderedList')") }
            Tool("•") { js("DOCED.cmd('insertUnorderedList')") }
            Tool("↶") { js("DOCED.cmd('undo')") }
            Tool("↷") { js("DOCED.cmd('redo')") }
            Tool("✕ " + stringResource(R.string.doc_t_clear)) { js("DOCED.cmd('removeFormat')") }
        }
        // شريط الإدراج
        ToolRow {
            if (admin == null) Tool("# " + stringResource(R.string.doc_tool_exercise)) { js("DOCED.exercise(${q(exLabel.first)}, ${q(exLabel.second)})") }
            // أدوات خاصة بالمادة: لا يظهر للمادة إلا ما تحتاجه
            if (DocTools.formula(subject, admin != null)) Tool("∑ " + stringResource(R.string.doc_tool_formula)) { newMath = true }
            if (DocTools.quran(subject, admin != null)) Tool("📖 " + stringResource(R.string.doc_tool_quran)) { newQuran = true }
            if (DocTools.graph(subject, admin != null)) Tool("📈 " + stringResource(R.string.doc_tool_graph)) { newGraph = true }
            Tool("🖼 " + stringResource(R.string.doc_tool_image)) { pickImage.launch("image/*") }
            Tool("▦ " + stringResource(R.string.doc_tool_table)) { js("DOCED.table(3, 3)") }
            Tool("+ " + stringResource(R.string.doc_t_row)) { tableOp(web, "addRow", context) }
            Tool("+ " + stringResource(R.string.doc_t_col)) { tableOp(web, "addCol", context) }
            Tool("− " + stringResource(R.string.doc_t_row)) { tableOp(web, "delRow", context) }
            Tool("− " + stringResource(R.string.doc_t_col)) { tableOp(web, "delCol", context) }
            if (DocTools.verse(subject, admin != null)) Tool("✒ " + stringResource(R.string.doc_tool_verse)) { js("DOCED.bayt()") }
            if (DocTools.text(subject, admin != null)) Tool("📃 " + stringResource(R.string.doc_tool_text)) { js("DOCED.ntext()") }
            Tool("…… " + stringResource(R.string.doc_tool_lines)) { newLines = true }
            Tool("☐") { js("DOCED.text('☐ ')") }
            if (DocTools.arrows(subject, admin != null)) {
                Tool("↗") { js("DOCED.text('↗')") }
                Tool("↘") { js("DOCED.text('↘')") }
            }
            Tool("⤓ " + stringResource(R.string.doc_tool_page)) { js("DOCED.pagebreak()") }
        }
        // الورقة
        AndroidView(modifier = Modifier.fillMaxWidth().weight(1f), factory = { ctx ->
            WebView(ctx).apply {
                setupSheet(this)
                addJavascriptInterface(bridge, "Bridge")
                loadDataWithBaseURL(DocSheet.BASE_URL, pageHtml(body), "text/html", "utf-8", null)
                web = this
            }
        }, onRelease = { w -> if (web === w) web = null; w.destroy() })
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button(onClick = { withBody { onSave(entity(it)) } }) { Text(stringResource(R.string.save)) }
            OutlinedButton(onClick = { withBody { onExport(entity(it)) } }) { Text(stringResource(R.string.doc_pdf)) }
            TextButton(onClick = { if (dirty) askClose = true else onClose() }) { Text(stringResource(R.string.close)) }
        }
    }
}

private fun tableOp(web: WebView?, op: String, context: android.content.Context) {
    web?.evaluateJavascript("DOCED.tableOp('$op')") { v ->
        if (v != "true") android.widget.Toast.makeText(context, context.getString(R.string.doc_t_in_table), android.widget.Toast.LENGTH_SHORT).show()
    }
}

@Composable
private fun ToolRow(content: @Composable RowScope.() -> Unit) {
    CompositionLocalProvider(LocalLayoutDirection provides LocalLayoutDirection.current) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(4.dp), content = content)
    }
}

@Composable
private fun Tool(label: String, bold: Boolean = false, italic: Boolean = false, underline: Boolean = false, onClick: () -> Unit) {
    OutlinedButton(onClick = onClick, contentPadding = PaddingValues(horizontal = 10.dp, vertical = 0.dp), modifier = Modifier.height(36.dp)) {
        Text(label, fontSize = 13.sp, maxLines = 1,
            fontWeight = if (bold) FontWeight.Black else null,
            fontStyle = if (italic) FontStyle.Italic else null,
            textDecoration = if (underline) TextDecoration.Underline else null)
    }
}

/** بيانات وثيقة الإدارة: النوع، الموضوع، الرقم، مكان التحرير وتاريخه، اسم المدير، ولغة الوثيقة. */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun AdminMetaDialog(type0: String, title0: String, head0: DocHead, onDone: (String, String, DocHead) -> Unit, onDismiss: () -> Unit) {
    var type by remember { mutableStateOf(type0) }
    var title by remember { mutableStateOf(title0) }
    var number by remember { mutableStateOf(head0.number) }
    var place by remember { mutableStateOf(head0.place) }
    var date by remember { mutableStateOf(head0.date) }
    var director by remember { mutableStateOf(head0.director) }
    var lang by remember { mutableStateOf(head0.lang.ifBlank { "ar" }) }
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text("⚙ " + stringResource(R.string.doc_meta)) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    (DocType.ADMIN_ALL + listOf(type0).filter { it !in DocType.ADMIN_ALL }).forEach { t ->
                        FilterChip(selected = type == t, onClick = { type = t }, label = { Text(docTypeLabel(t)) })
                    }
                }
                Text(stringResource(R.string.adoc_lang), fontSize = 13.sp, fontWeight = FontWeight.Bold)
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    FilterChip(selected = lang == "ar", onClick = { lang = "ar" }, label = { Text("العربية") })
                    FilterChip(selected = lang == "fr", onClick = { lang = "fr" }, label = { Text("Français") })
                }
                OutlinedTextField(title, { title = it }, label = { Text(stringResource(R.string.adoc_subject)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(number, { number = it }, label = { Text(stringResource(R.string.adoc_number)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(place, { place = it }, label = { Text(stringResource(R.string.adoc_place)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(date, { date = it }, label = { Text(stringResource(R.string.adoc_date)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(director, { director = it }, label = { Text(stringResource(R.string.adoc_director)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
            }
        },
        confirmButton = {
            TextButton(onClick = {
                onDone(type, title.trim(), head0.copy(number = number.trim(), place = place.trim(), date = date.trim(), director = director.trim(), lang = lang))
            }) { Text(stringResource(R.string.ok)) }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) } })
}

/**
 * «منشورات الإدارة»: إعلان، منشور، مذكرة مصلحة، استدعاء، محضر، مراسلة — بالرأسية الرسمية للمؤسسة،
 * يكتبها المدير على الورقة نفسها كما ستُطبع، ويوقعها باسمه وتاريخها، ويسحبها PDF.
 */
@Composable
fun AdminDocuments(
    admin: AdminInfo,
    documents: List<DocumentEntity>,
    lastHeader: String,
    onSave: (DocumentEntity) -> Unit,
    onDelete: (DocumentEntity) -> Unit,
    onExport: (DocumentEntity) -> Unit,
    onLastHeader: (String) -> Unit,
    institutionId: String,
    onBack: () -> Unit
) {
    var viewingId by rememberSaveable { mutableStateOf<String?>(null) }
    var editing by remember { mutableStateOf<DocumentEntity?>(null) }
    var toDelete by remember { mutableStateOf<DocumentEntity?>(null) }
    val appContext = LocalContext.current.applicationContext
    toDelete?.let { d ->
        SensitiveConfirmDialog(stringResource(R.string.doc_delete), d.title.ifBlank { docTypeLabel(d.type) },
            onConfirm = { onDelete(d); toDelete = null; if (viewingId == d.id) viewingId = null }, onDismiss = { toDelete = null })
    }
    editing?.let { cur ->
        PaperEditor(cur, isNew = documents.none { it.id == cur.id }, emptyList(), emptyList(), false, { _, _ -> null },
            onSave = { onSave(it); onLastHeader(it.header); viewingId = it.id; editing = null },
            onExport = { onSave(it); onLastHeader(it.header); onExport(it) },
            onEditStamp = {}, onClose = { editing = null }, admin = admin)
        return
    }
    documents.firstOrNull { it.id == viewingId }?.let { d ->
        val head = DocHead.parse(d.header)
        val html = DocSheet.html(appContext, d.type, d.title, d.body, d.images, head, null, DocLang.ofAdmin(head), emptyList(), DocMode.VIEW,
            admin = admin)
        DocumentView(d, d.title.takeIf { it.isNotBlank() }, html,
            onEdit = { editing = d }, onExport = { onExport(d) }, onDelete = { toDelete = d },
            onEditStamp = {}, stampMissing = false, onClose = { viewingId = null })
        return
    }
    androidx.activity.compose.BackHandler(onBack = onBack)
    LazyColumn(Modifier.fillMaxSize().padding(horizontal = 16.dp), contentPadding = PaddingValues(vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp)) {
        item {
            Row(verticalAlignment = Alignment.CenterVertically) {
                TextButton(onClick = onBack, contentPadding = PaddingValues(0.dp)) { Text("→") }
                Text("📢 " + stringResource(R.string.adoc_title), fontWeight = FontWeight.Black, fontSize = 17.sp,
                    color = MaterialTheme.colorScheme.primary)
            }
        }
        item { Text(admin.schoolName, fontWeight = FontWeight.Bold) }
        item {
            ActionCard(Icons.Filled.Create, stringResource(R.string.adoc_new), stringResource(R.string.adoc_new_desc),
                tint = MaterialTheme.colorScheme.secondary) {
                // الوثيقة الجديدة: اسم المدير ومكان التحرير واللغة من آخر وثيقة، وتاريخ اليوم
                val last = DocHead.parse(lastHeader)
                val head = DocHead(place = last.place, director = last.director, lang = last.lang.ifBlank { "ar" },
                    date = SimpleDateFormat("dd/MM/yyyy", Locale.US).format(Date()))
                editing = DocumentEntity(UUID.randomUUID().toString(), institutionId, DocType.ANNOUNCE, "", "", System.currentTimeMillis(),
                    levelCode = DocType.ADMIN_LEVEL, header = head.toJson())
            }
        }
        if (documents.isEmpty()) item { Text(stringResource(R.string.doc_none), color = MaterialTheme.colorScheme.onSurfaceVariant) }
        items(documents, key = { it.id }) { d ->
            Card(Modifier.fillMaxWidth().clickable { viewingId = d.id }) {
                Row(Modifier.padding(12.dp)) {
                    Column(Modifier.weight(1f)) {
                        Text(d.title.ifBlank { docTypeLabel(d.type) }, style = MaterialTheme.typography.titleMedium)
                        Text(listOf(docTypeLabel(d.type), DocHead.parse(d.header).date.ifBlank { dateFmt.format(Date(d.updatedAt)) }).joinToString(" — "),
                            style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    TextButton(onClick = { onExport(d) }) { Text(stringResource(R.string.doc_pdf)) }
                }
            }
        }
    }
}

/** بيانات الورقة: النوع، المادة، العنوان، ورأس الورقة. */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun MetaDialog(
    type0: String, subject0: String, title0: String, head0: DocHead, levelSubjects: List<Pair<String, String>>, frUi: Boolean,
    onDone: (String, String, String, DocHead) -> Unit, onDismiss: () -> Unit
) {
    var type by remember { mutableStateOf(type0) }
    var subject by remember { mutableStateOf(subject0) }
    var title by remember { mutableStateOf(title0) }
    var school by remember { mutableStateOf(head0.school) }
    var cls by remember { mutableStateOf(head0.cls) }
    var teacher by remember { mutableStateOf(head0.teacher) }
    var date by remember { mutableStateOf(head0.date) }
    var duration by remember { mutableStateOf(head0.duration) }
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text("⚙ " + stringResource(R.string.doc_meta)) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    (DocType.ALL + listOf(type0).filter { it !in DocType.ALL }).forEach { t ->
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
                OutlinedTextField(title, { title = it }, label = { Text(stringResource(R.string.doc_title)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                Text("🧾 " + stringResource(R.string.doc_head_title), fontWeight = FontWeight.Bold)
                OutlinedTextField(school, { school = it }, label = { Text(stringResource(R.string.doc_head_school)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(cls, { cls = it }, label = { Text(stringResource(R.string.doc_head_class)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(teacher, { teacher = it }, label = { Text(stringResource(R.string.doc_head_teacher)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(date, { date = it }, label = { Text(stringResource(R.string.doc_head_date)) }, singleLine = true, modifier = Modifier.fillMaxWidth())
                if (DocType.timed(type)) OutlinedTextField(duration, { duration = it }, label = { Text(stringResource(R.string.doc_head_duration)) },
                    singleLine = true, modifier = Modifier.fillMaxWidth())
            }
        },
        confirmButton = {
            TextButton(onClick = {
                onDone(type, subject, title.trim(), DocHead(school.trim(), cls.trim(), teacher.trim(), date.trim(), duration.trim()))
            }) { Text(stringResource(R.string.ok)) }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) } })
}

/** زر في نافذة المعادلة: نص يُدرج عند المؤشر؛ ‸ مكان المؤشر بعد الإدراج. */
private data class Snip(val label: String, val text: String)

private val MATH_SNIPS = listOf(
    Snip("a/b", "\\frac{‸}{}"), Snip("√", "\\sqrt{‸}"), Snip("ⁿ√", "\\sqrt[‸]{}"), Snip("xⁿ", "^{‸}"), Snip("xₙ", "_{‸}"),
    Snip("AB→", "\\overrightarrow{‸}"), Snip("|x|", "\\left|‸\\right|"), Snip("( )", "\\left(‸\\right)"),
    Snip("lim", "\\displaystyle\\lim_{x \\to +\\infty} ‸"), Snip("∫", "\\displaystyle\\int_{a}^{b} ‸ \\,dx"),
    Snip("Σ", "\\displaystyle\\sum_{k=0}^{n} ‸"), Snip("{ ⋮", "\\begin{cases} ‸ \\\\  \\end{cases}"),
    Snip("( ⋮ )", "\\begin{pmatrix} ‸ & \\\\  & \\end{pmatrix}"), Snip("Cⁿₖ", "\\binom{‸}{}"),
    Snip("ln", "\\ln(‸)"), Snip("eˣ", "e^{‸}"), Snip("sin", "\\sin "), Snip("cos", "\\cos "), Snip("tan", "\\tan "),
    Snip("ℝ", "\\mathbb{R}"), Snip("ℕ", "\\mathbb{N}"), Snip("ℤ", "\\mathbb{Z}"), Snip("ℚ", "\\mathbb{Q}"), Snip("ℂ", "\\mathbb{C}"),
    Snip("∈", "\\in "), Snip("∉", "\\notin "), Snip("∞", "\\infty"), Snip("≤", "\\leq "), Snip("≥", "\\geq "), Snip("≠", "\\neq "),
    Snip("≈", "\\approx "), Snip("±", "\\pm "), Snip("×", "\\times "), Snip("÷", "\\div "), Snip("·", "\\cdot "),
    Snip("⇒", "\\Rightarrow "), Snip("⇔", "\\Leftrightarrow "), Snip("→", "\\to "), Snip("∀", "\\forall "), Snip("∃", "\\exists "),
    Snip("∪", "\\cup "), Snip("∩", "\\cap "), Snip("⊂", "\\subset "), Snip("∅", "\\emptyset "), Snip("[a;b]", "\\left[‸\\,;\\,\\right]"),
    Snip("ÂBC", "\\widehat{‸}"), Snip("z̄", "\\overline{‸}"), Snip("°", "^{\\circ}"), Snip("∥", "\\parallel "), Snip("⊥", "\\perp "),
    Snip("π", "\\pi"), Snip("α", "\\alpha"), Snip("β", "\\beta"), Snip("γ", "\\gamma"), Snip("θ", "\\theta"), Snip("Δ", "\\Delta"),
    Snip("λ", "\\lambda"), Snip("μ", "\\mu"), Snip("σ", "\\sigma"), Snip("φ", "\\varphi"), Snip("ω", "\\omega"), Snip("Ω", "\\Omega"),
    Snip("unité", "\\ \\text{‸}"), Snip("⚗ ce", "\\ce{‸}"), Snip("⚗ →", "\\ce{‸ -> }"), Snip("⚗ ⇌", "\\ce{‸ <=> }")
)

/** معادلة: تُكتب بالأزرار (أو بـLaTeX مباشرة) وتظهر منظمة تحتها كما ستكون على الورقة. */
@Composable
private fun MathDialog(tex0: String, display0: Boolean, isNew: Boolean, onDone: (String, Boolean) -> Unit,
                       onDelete: (() -> Unit)?, onDismiss: () -> Unit) {
    var tex by remember { mutableStateOf(TextFieldValue(tex0, TextRange(tex0.length))) }
    var display by remember { mutableStateOf(display0) }
    fun insert(raw: String) {
        val v = tex
        val before = v.text.substring(0, v.selection.min)
        var s = raw; if (!s.contains('‸')) s += "‸"
        val cur = s.indexOf('‸'); s = s.replace("‸", "")
        tex = TextFieldValue(before + s + v.text.substring(v.selection.max), TextRange(before.length + cur))
    }
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text("∑ " + stringResource(R.string.doc_tool_formula)) },
        text = {
            CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr) {
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    MathPreview(tex.text, display, Modifier.fillMaxWidth().height(90.dp))
                    OutlinedTextField(tex, { tex = it }, modifier = Modifier.fillMaxWidth(), minLines = 2,
                        textStyle = LocalTextStyle.current.copy(fontSize = 14.sp))
                    Column(Modifier.heightIn(max = 170.dp).verticalScroll(rememberScrollState())) {
                        FlowRowButtons { MATH_SNIPS.forEach { s -> OutlinedButton(onClick = { insert(s.text) },
                            contentPadding = PaddingValues(horizontal = 8.dp), modifier = Modifier.height(34.dp)) { Text(s.label, fontSize = 13.sp) } } }
                    }
                    Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.clickable { display = !display }) {
                        Checkbox(display, { display = it })
                        Text(stringResource(R.string.doc_math_display), fontSize = 13.sp)
                    }
                }
            }
        },
        confirmButton = { TextButton(enabled = tex.text.isNotBlank(), onClick = { onDone(tex.text.trim(), display) }) {
            Text(stringResource(if (isNew) R.string.doc_insert else R.string.ok)) } },
        dismissButton = {
            Row {
                if (onDelete != null) TextButton(onClick = onDelete) { Text(stringResource(R.string.delete), color = MaterialTheme.colorScheme.error) }
                TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) }
            }
        })
}

/** المعادلة كما ستظهر على الورقة. */
@Composable
private fun MathPreview(tex: String, display: Boolean, modifier: Modifier) {
    val html = remember(tex, display) {
        """<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="katex.min.css"><script src="katex.min.js"></script><script src="mhchem.min.js"></script>
<style>body{margin:0;padding:6px;background:#fff;color:#000;font-size:18px;text-align:center}</style></head>
<body><div id="m"></div><script>try{katex.render(${q(tex)},document.getElementById('m'),{displayMode:$display,throwOnError:false,strict:'ignore'})}catch(e){}</script></body></html>"""
    }
    AndroidView(modifier = modifier, factory = { ctx ->
        WebView(ctx).apply { settings.javaScriptEnabled = true; settings.allowFileAccess = false; settings.textZoom = 100; setBackgroundColor(android.graphics.Color.WHITE) }
    }, update = { w ->
        if (w.tag != html) { w.tag = html; w.loadDataWithBaseURL(DocSheet.BASE_URL, html, "text/html", "utf-8", null) }
    })
}

/** عدد بين حدين (سطور الإجابة، عرض الصورة)، مع الحذف للعنصر الموجود. */
@Composable
private fun NumberDialog(title: String, value0: Int, min: Int, max: Int, onDone: (Int) -> Unit, onDelete: (() -> Unit)?,
                         onDismiss: () -> Unit, step: Int = 1, unit: String = "", extra: Pair<String, () -> Unit>? = null) {
    var v by remember { mutableStateOf(value0.coerceIn(min, max)) }
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text(title) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    OutlinedButton(onClick = { v = (v - step).coerceAtLeast(min) }) { Text("−") }
                    Text("$v$unit", fontSize = 22.sp, fontWeight = FontWeight.Bold)
                    OutlinedButton(onClick = { v = (v + step).coerceAtMost(max) }) { Text("+") }
                }
                // زر إضافي (قص الصورة)
                extra?.let { (label, action) -> OutlinedButton(onClick = action, modifier = Modifier.fillMaxWidth()) { Text(label) } }
            }
        },
        confirmButton = { TextButton(onClick = { onDone(v) }) { Text(stringResource(R.string.ok)) } },
        dismissButton = {
            Row {
                if (onDelete != null) TextButton(onClick = onDelete) { Text(stringResource(R.string.delete), color = MaterialTheme.colorScheme.error) }
                TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) }
            }
        })
}

/** إدراج آيات من المصحف: السورة ومن آية إلى آية؛ النص يُؤخذ من المصحف المحفوظ في التطبيق. */
@Composable
private fun QuranDialog(level: String?, onInsert: (String) -> Unit, onDismiss: () -> Unit) {
    val context = LocalContext.current
    val names = remember { try { com.elyedali.daftarustadh.data.QuranText.suraNames(context) } catch (e: Exception) { emptyList() } }
    // ورقة مادة: الآيات المقررة في المستوى فقط (من البرنامج السنوي)، لا كل السور. وثائق الإدارة: المصحف كله.
    val passages = remember(level) { level?.let { com.elyedali.daftarustadh.data.QuranText.syllabus(context, it) } }
    var query by remember { mutableStateOf("") }
    var sura by remember { mutableStateOf(0) }
    // حدود المقطع المقرر المختار (hi = 0: السورة كلها، في المصحف الكامل للإدارة)
    var lo by remember { mutableStateOf(1) }
    var hi by remember { mutableStateOf(0) }
    var from by remember { mutableStateOf("1") }
    var to by remember { mutableStateOf("") }
    val count = remember(sura) { if (sura > 0) com.elyedali.daftarustadh.data.QuranText.ayahCount(context, sura) else 0 }
    val a1 = from.trim().toIntOrNull()
    val a2 = to.trim().toIntOrNull() ?: a1
    val top = if (hi > 0) hi else count
    val ok = sura > 0 && a1 != null && a2 != null && a1 >= lo && a2 >= a1 && a2 <= top && a2 - a1 < 60
    val previewText = remember(sura, a1, a2, ok) {
        if (!ok) "" else com.elyedali.daftarustadh.data.QuranText.ayat(context, sura, a1!!, a2!!).joinToString(" ") { (a, t) -> "$t ($a)" }
    }
    AlertDialog(onDismissRequest = onDismiss,
        title = { Text("📖 " + stringResource(R.string.doc_quran_title)) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                if (sura == 0 && passages != null) {
                    if (passages.isEmpty()) Text(stringResource(R.string.doc_quran_none))
                    else {
                        Text(stringResource(R.string.doc_quran_syllabus), fontSize = 13.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        LazyColumn(Modifier.fillMaxWidth().heightIn(max = 320.dp)) {
                            items(passages) { (s, a, b) ->
                                Text("سورة " + names.getOrElse(s - 1) { "" } + " — " + (if (a == b) "$a" else "$a–$b"),
                                    modifier = Modifier.fillMaxWidth().clickable { sura = s; lo = a; hi = b; from = "$a"; to = "$b" }.padding(vertical = 9.dp))
                            }
                        }
                    }
                } else if (sura == 0) {
                    OutlinedTextField(query, { query = it }, label = { Text(stringResource(R.string.doc_quran_sura)) }, singleLine = true,
                        modifier = Modifier.fillMaxWidth())
                    val shown = names.mapIndexed { k, n -> (k + 1) to n }
                        .filter { (k, n) -> query.isBlank() || n.contains(query.trim()) || k.toString() == query.trim() }
                    LazyColumn(Modifier.fillMaxWidth().heightIn(max = 260.dp)) {
                        items(shown, key = { it.first }) { (k, n) ->
                            Text("$k. $n", modifier = Modifier.fillMaxWidth().clickable { sura = k; lo = 1; hi = 0; from = "1"; to = "" }.padding(vertical = 9.dp))
                        }
                    }
                } else {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("سورة " + names.getOrElse(sura - 1) { "" } + " — " +
                            (if (hi > 0) (if (lo == hi) "$lo" else "$lo–$hi") else stringResource(R.string.doc_quran_count, count)),
                            fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
                        TextButton(onClick = { sura = 0 }) { Text(stringResource(R.string.doc_quran_change)) }
                    }
                    // داخل المقطع المقرر يمكن أخذ جزء منه فقط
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
            TextButton(enabled = ok, onClick = { onInsert("$sura:$a1-$a2") }) { Text(stringResource(R.string.doc_insert)) }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) } })
}

/** منحنى: الدالة (ودالة ثانية اختيارًا)، المجالان، نقاط مسماة ومقاربات. spec0 لتعديل منحنى موجود. */
@Composable
private fun GraphDialog(spec0: String, onInsert: (String) -> Unit, onDelete: (() -> Unit)?, onDismiss: () -> Unit) {
    val parts = remember(spec0) {
        val m = HashMap<String, String>()
        var fn = 0
        spec0.split(';').map { it.trim() }.filter { it.isNotEmpty() }.forEach { p ->
            when {
                p.startsWith("pts=") -> m["pts"] = p.removePrefix("pts=")
                p.startsWith("asy=") -> m["asy"] = p.removePrefix("asy=")
                Regex("""^x\s*=\s*(-?[\d.,]+)\s*\.\.\s*(-?[\d.,]+)$""").find(p)?.let { r -> m["x1"] = r.groupValues[1]; m["x2"] = r.groupValues[2] } != null -> {}
                Regex("""^y\s*=\s*(-?[\d.,]+)\s*\.\.\s*(-?[\d.,]+)$""").find(p)?.let { r -> m["y1"] = r.groupValues[1]; m["y2"] = r.groupValues[2] } != null -> {}
                else -> { m[if (fn == 0) "f" else "g"] = p.substringAfter("=", p).trim(); fn++ }
            }
            Unit
        }
        m
    }
    var f by remember { mutableStateOf(parts["f"] ?: "") }
    var g by remember { mutableStateOf(parts["g"] ?: "") }
    var x1 by remember { mutableStateOf(parts["x1"] ?: "-4") }
    var x2 by remember { mutableStateOf(parts["x2"] ?: "4") }
    var y1 by remember { mutableStateOf(parts["y1"] ?: "") }
    var y2 by remember { mutableStateOf(parts["y2"] ?: "") }
    var pts by remember { mutableStateOf(parts["pts"] ?: "") }
    var asy by remember { mutableStateOf(parts["asy"] ?: "") }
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
                val out = mutableListOf("f(x)=${f.trim()}")
                if (g.isNotBlank()) out += "g(x)=${g.trim()}"
                out += "x=${x1.trim()}..${x2.trim()}"
                if (n(y1) != null && n(y2) != null && n(y1)!! < n(y2)!!) out += "y=${y1.trim()}..${y2.trim()}"
                if (pts.isNotBlank()) out += "pts=" + pts.trim().replace(';', ',')
                if (asy.isNotBlank()) out += "asy=" + asy.trim().replace(';', ',')
                onInsert(out.joinToString(" ; "))
            }) { Text(stringResource(if (onDelete == null) R.string.doc_insert else R.string.ok)) }
        },
        dismissButton = {
            Row {
                if (onDelete != null) TextButton(onClick = onDelete) { Text(stringResource(R.string.delete), color = MaterialTheme.colorScheme.error) }
                TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel)) }
            }
        })
}

/** مجموع حجم صور الورقة الواحدة (base64)، نحو 8 صور عادية. */
private const val MAX_IMAGES_CHARS = 1_200_000

/** صورة للورقة: تُدار حسب EXIF، وتُصغَّر إلى 1200 بكسل، والخلفية الشفافة بيضاء. */
private fun loadImage(context: android.content.Context, uri: Uri): Bitmap? = try {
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
    out
} catch (e: Exception) { null }

/** الصورة (بعد القص) ← JPEG بـbase64 كما تُحفظ في الوثيقة. */
private fun encodeBitmap(bmp: Bitmap): String? = try {
    val buf = ByteArrayOutputStream()
    bmp.compress(Bitmap.CompressFormat.JPEG, 82, buf)
    Base64.encodeToString(buf.toByteArray(), Base64.NO_WRAP)
} catch (e: Exception) { null }

/**
 * أدوات الإدراج حسب مادة الورقة: لا تظهر أداة لا تحتاجها المادة
 * (لا آيات في الرياضيات، ولا دوال ومعادلات في التربية الإسلامية...).
 * الأدوات العامة (تمرين، صورة، جدول، أسطر، فاصل صفحة، التنسيق) تظهر لكل المواد.
 * وثائق الإدارة أو ورقة بلا مادة: كل الأدوات.
 */
private object DocTools {
    private val SCIENCE = setOf("MATS", "PC", "SN")
    private val ISLAMIC_ARABIC = setOf("AR", "IR", "LEG", "PH")
    private val KNOWN = SCIENCE + ISLAMIC_ARABIC + setOf("FR", "ANG", "HG", "IC", "EPS", "TI")
    private fun any(subject: String, admin: Boolean) = admin || subject.isBlank() || subject !in KNOWN
    /** المعادلات والصيغ: المواد العلمية. */
    fun formula(subject: String, admin: Boolean) = any(subject, admin) || subject in SCIENCE
    /** المنحنيات والبيانات: المواد العلمية والتاريخ والجغرافيا (منحنيات السكان والمناخ). */
    fun graph(subject: String, admin: Boolean) = any(subject, admin) || subject in SCIENCE || subject == "HG"
    /** إدراج الآيات وقوسا القرآن ﴿ ﴾: العربية والتربية الإسلامية والتشريع والفكر. */
    fun quran(subject: String, admin: Boolean) = any(subject, admin) || subject in ISLAMIC_ARABIC
    /** البيت الشعري (صدر وعجز): المواد العربية. */
    fun verse(subject: String, admin: Boolean) = any(subject, admin) || subject in ISLAMIC_ARABIC
    /** إطار النص المقروء: كل المواد إلا الرياضيات والفيزياء. */
    fun text(subject: String, admin: Boolean) = any(subject, admin) || subject !in setOf("MATS", "PC")
    /** سهما جدول التغيرات: المواد العلمية. */
    fun arrows(subject: String, admin: Boolean) = any(subject, admin) || subject in SCIENCE
}
