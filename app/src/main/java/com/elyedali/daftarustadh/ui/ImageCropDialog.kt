package com.elyedali.daftarustadh.ui

import android.graphics.Bitmap
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Button
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.min
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.elyedali.daftarustadh.R

/**
 * قص صورة قبل وضعها في الورقة (أو صورة موجودة فيها): تُسحب حواف الإطار وزواياه لإبقاء الجزء المطلوب فقط
 * (حذف رأسية ورقة مصوَّرة، أو أخذ تمرين واحد منها)، ويُسحب الإطار كله من وسطه.
 * [showWhole]: زر «الصورة كاملة» عند إدراج صورة جديدة.
 */
@Composable
fun ImageCropDialog(src: Bitmap, showWhole: Boolean, onDone: (Bitmap) -> Unit, onDismiss: () -> Unit) {
    // حدود الإطار كنسب من عرض الصورة وارتفاعها
    var l by remember { mutableFloatStateOf(0f) }
    var t by remember { mutableFloatStateOf(0f) }
    var r by remember { mutableFloatStateOf(1f) }
    var b by remember { mutableFloatStateOf(1f) }
    // ما يُسحب: بتات الحواف (1 يسار، 2 يمين، 4 أعلى، 8 أسفل)، 16 الإطار كله
    var grab by remember { mutableIntStateOf(0) }
    val img = remember(src) { src.asImageBitmap() }
    val touch = with(LocalDensity.current) { 28.dp.toPx() }
    val minFrac = 0.05f

    Dialog(onDismissRequest = onDismiss, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Surface(Modifier.fillMaxSize(), color = Color(0xFF111111)) {
            Column(Modifier.fillMaxSize().padding(12.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Text("✂️ " + stringResource(R.string.doc_crop_hint), color = Color.White, fontSize = 15.sp,
                    textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth())
                BoxWithConstraints(Modifier.weight(1f).fillMaxWidth(), contentAlignment = Alignment.Center) {
                    val ratio = src.width.toFloat() / src.height
                    val w = min(maxWidth, maxHeight * ratio)
                    val h = w / ratio
                    Box(Modifier.size(w, h)) {
                        Image(img, null, Modifier.fillMaxSize(), contentScale = ContentScale.FillBounds)
                        Canvas(Modifier.fillMaxSize().pointerInput(src) {
                            detectDragGestures(
                                onDragStart = { o ->
                                    val W = size.width.toFloat(); val H = size.height.toFloat()
                                    val x0 = l * W; val x1 = r * W; val y0 = t * H; val y1 = b * H
                                    val inY = o.y in (y0 - touch)..(y1 + touch)
                                    val inX = o.x in (x0 - touch)..(x1 + touch)
                                    var g = 0
                                    if (inY && kotlin.math.abs(o.x - x0) < touch) g = g or 1
                                    else if (inY && kotlin.math.abs(o.x - x1) < touch) g = g or 2
                                    if (inX && kotlin.math.abs(o.y - y0) < touch) g = g or 4
                                    else if (inX && kotlin.math.abs(o.y - y1) < touch) g = g or 8
                                    if (g == 0 && o.x in x0..x1 && o.y in y0..y1) g = 16
                                    grab = g
                                },
                                onDragEnd = { grab = 0 }, onDragCancel = { grab = 0 },
                                onDrag = { change, d ->
                                    change.consume()
                                    val dx = d.x / size.width; val dy = d.y / size.height
                                    val g = grab
                                    if (g == 16) {
                                        val mx = dx.coerceIn(-l, 1f - r); val my = dy.coerceIn(-t, 1f - b)
                                        l += mx; r += mx; t += my; b += my
                                    } else {
                                        if (g and 1 != 0) l = (l + dx).coerceIn(0f, r - minFrac)
                                        if (g and 2 != 0) r = (r + dx).coerceIn(l + minFrac, 1f)
                                        if (g and 4 != 0) t = (t + dy).coerceIn(0f, b - minFrac)
                                        if (g and 8 != 0) b = (b + dy).coerceIn(t + minFrac, 1f)
                                    }
                                })
                        }) {
                            val W = size.width; val H = size.height
                            val x0 = l * W; val x1 = r * W; val y0 = t * H; val y1 = b * H
                            val dim = Color.Black.copy(alpha = .6f)
                            // ما سيُحذف معتم
                            drawRect(dim, Offset(0f, 0f), Size(W, y0))
                            drawRect(dim, Offset(0f, y1), Size(W, H - y1))
                            drawRect(dim, Offset(0f, y0), Size(x0, y1 - y0))
                            drawRect(dim, Offset(x1, y0), Size(W - x1, y1 - y0))
                            val c = Color(0xFFFFC107)
                            drawRect(c, Offset(x0, y0), Size(x1 - x0, y1 - y0), style = Stroke(3.dp.toPx()))
                            // مقابض: الزوايا ومنتصفات الحواف
                            val hr = 7.dp.toPx()
                            listOf(Offset(x0, y0), Offset(x1, y0), Offset(x0, y1), Offset(x1, y1),
                                Offset((x0 + x1) / 2, y0), Offset((x0 + x1) / 2, y1), Offset(x0, (y0 + y1) / 2), Offset(x1, (y0 + y1) / 2))
                                .forEach { drawCircle(c, hr, it) }
                        }
                    }
                }
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterHorizontally),
                    verticalAlignment = Alignment.CenterVertically) {
                    TextButton(onClick = onDismiss) { Text(stringResource(R.string.cancel), color = Color.White) }
                    if (showWhole) OutlinedButton(onClick = { onDone(src) }) { Text(stringResource(R.string.doc_crop_whole), color = Color.White) }
                    Button(onClick = {
                        val x = (l * src.width).toInt().coerceIn(0, src.width - 1)
                        val y = (t * src.height).toInt().coerceIn(0, src.height - 1)
                        val cw = ((r - l) * src.width).toInt().coerceIn(1, src.width - x)
                        val ch = ((b - t) * src.height).toInt().coerceIn(1, src.height - y)
                        onDone(if (x == 0 && y == 0 && cw == src.width && ch == src.height) src else Bitmap.createBitmap(src, x, y, cw, ch))
                    }) { Text("✂️ " + stringResource(R.string.doc_crop_ok)) }
                }
            }
        }
    }
}
