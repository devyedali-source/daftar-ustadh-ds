package com.elyedali.daftarustadh.ui

import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.elyedali.daftarustadh.data.PracticeBlock

/** عناوين الشاشة بلغة المادة نفسها (الأستاذ قد لا يفهم لغة أخرى). */
private data class PracticeLabels(val exercise: String, val proposal: String, val show: String, val hide: String, val covers: String)

/** «[[كلمة]]» في نص الامتحان = كلمة تحتها خط (أعرب ما تحته خط)؛ وتُكتب بالخط العريض لتبقى واضحة. */
private fun marked(t: String): androidx.compose.ui.text.AnnotatedString = androidx.compose.ui.text.buildAnnotatedString {
    var i = 0
    Regex("\\[\\[(.+?)]]").findAll(t).forEach { m ->
        append(t.substring(i, m.range.first))
        pushStyle(androidx.compose.ui.text.SpanStyle(textDecoration = androidx.compose.ui.text.style.TextDecoration.Underline,
            fontWeight = FontWeight.Bold))
        append(m.groupValues[1]); pop()
        i = m.range.last + 1
    }
    append(t.substring(i))
}

private fun labelsFor(lang: String) = when (lang) {
    "fr" -> PracticeLabels("Exercice", "Proposition", "Afficher la solution", "Masquer la solution", "Révision de")
    "en" -> PracticeLabels("Exercise", "Proposal", "Show the answer", "Hide the answer", "Review of")
    else -> PracticeLabels("التمرين", "المقترح", "إظهار الحل", "إخفاء الحل", "مراجعة")
}

/** سلسلة تمارين أسبوع الإدماج/التقويم/العلاج، أو مقترحات أسبوع الامتحان، مع الحلول. */
@Composable
fun PracticeDialog(block: PracticeBlock, lang: String, subjectLabel: String, word: String = "",
                   /** مقترح امتحان ← ورقة A4 في «تحريراتي» (برأسية الأستاذ، تُعدَّل وتُسحب PDF). */
                   onToPaper: ((com.elyedali.daftarustadh.data.PracticeItem) -> Unit)? = null,
                   onDismiss: () -> Unit) {
    val L = labelsFor(lang).let { if (word.isNotBlank()) it.copy(exercise = word) else it }
    val shown = remember { mutableStateMapOf<Int, Boolean>() }
    val isExam = block.kind == "exam" || block.kind == "official"
    CompositionLocalProvider(LocalLayoutDirection provides if (lang == "ar") LocalLayoutDirection.current else LayoutDirection.Ltr) {
        Dialog(onDismissRequest = onDismiss, properties = DialogProperties(usePlatformDefaultWidth = false, securePolicy = ScreenSecurity.dialogPolicy)) {
            Surface(Modifier.fillMaxSize(), color = MaterialTheme.colorScheme.background) {
                // النافذة تُرسم تحت شريط الحالة وأزرار الهاتف: نترك لهما مساحتهما حتى لا يختفي أسفل المحتوى تحتها
                Column(Modifier.fillMaxSize().safeDrawingPadding()) {
                    Row(Modifier.fillMaxWidth().background(if (isExam) Color(0xFFC62828) else Color(0xFFE65100))
                        .padding(horizontal = 14.dp, vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text(block.title, color = Color.White, fontWeight = FontWeight.Black, fontSize = 17.sp)
                            Text("$subjectLabel — ${block.week} · ${block.items.size}", color = Color.White.copy(alpha = .85f), fontSize = 12.sp)
                        }
                        Text(if (LocalLayoutDirection.current == LayoutDirection.Ltr) "✕" else "✕", color = Color.White, fontSize = 22.sp,
                            modifier = Modifier.clip(RoundedCornerShape(50)).clickable(onClick = onDismiss).padding(8.dp))
                    }
                    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                        if (block.covers.isNotEmpty()) item {
                            Text("${L.covers} : " + block.covers.joinToString(" · "), fontSize = 12.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                        itemsIndexed(block.items) { i, it ->
                          // ورقة بلغة غير لغة المادة (موضوع رسمي قديم بالعربية مثلا): تُعرض باتجاه لغتها
                          val dir = when (it.lang) { "" -> LocalLayoutDirection.current; "ar" -> LayoutDirection.Rtl; else -> LayoutDirection.Ltr }
                          CompositionLocalProvider(LocalLayoutDirection provides dir) {
                            Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp)).background(MaterialTheme.colorScheme.surface)
                                .padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                                Text(if (isExam) it.title else "${L.exercise} ${i + 1} — ${it.title}",
                                    fontWeight = FontWeight.Bold, fontSize = 15.sp, color = if (isExam) Color(0xFFC62828) else Color(0xFFB23A1F))
                                ExamText(it.text, 14.5f, 23f)
                                if (isExam && onToPaper != null) {
                                    val item = it
                                    androidx.compose.material3.Button(onClick = { onToPaper(item) }, modifier = Modifier.fillMaxWidth()) {
                                        Text("📄 " + androidx.compose.ui.res.stringResource(com.elyedali.daftarustadh.R.string.exam_to_paper), maxLines = 2)
                                    }
                                }
                                if (it.solution.isNotBlank()) {
                                    val open = shown[i] == true
                                    Text((if (open) "▲ " + L.hide else "▼ " + L.show), color = Color(0xFF2E7D32), fontWeight = FontWeight.Bold,
                                        fontSize = 13.sp, modifier = Modifier.clip(RoundedCornerShape(8.dp)).clickable { shown[i] = !open }.padding(vertical = 4.dp))
                                    if (open) Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(8.dp)).background(Color(0xFFEEF7EE)).padding(10.dp)) {
                                        ExamText(it.solution, 14f, 22f)
                                    }
                                }
                            }
                          }
                        }
                    }
                }
            }
        }
    }
}

/** نص موضوع أو حل: «[[كلمة]]» تحتها خط، وسطر «{{fig:id}}» شكلٌ من المواضيع الرسمية (assets/official/fig). */
@Composable
private fun ExamText(text: String, size: Float, line: Float) {
    val fig = com.elyedali.daftarustadh.data.OfficialExams.FIG
    if (!fig.containsMatchIn(text)) { Text(marked(text), fontSize = size.sp, lineHeight = line.sp); return }
    val context = androidx.compose.ui.platform.LocalContext.current
    Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
        var i = 0
        fig.findAll(text).forEach { m ->
            text.substring(i, m.range.first).trim('\n').takeIf { it.isNotBlank() }?.let { Text(marked(it), fontSize = size.sp, lineHeight = line.sp) }
            val bmp = remember(m.groupValues[1]) {
                com.elyedali.daftarustadh.data.OfficialExams.figure(context, m.groupValues[1])
                    ?.let { b -> android.graphics.BitmapFactory.decodeByteArray(b, 0, b.size)?.asImageBitmap() }
            }
            if (bmp != null) androidx.compose.foundation.Image(bmp, null,
                Modifier.fillMaxWidth().clip(RoundedCornerShape(6.dp)).background(Color.White).padding(4.dp),
                contentScale = androidx.compose.ui.layout.ContentScale.FillWidth)
            i = m.range.last + 1
        }
        text.substring(i).trim('\n').takeIf { it.isNotBlank() }?.let { Text(marked(it), fontSize = size.sp, lineHeight = line.sp) }
    }
}
