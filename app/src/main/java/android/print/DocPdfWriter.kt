package android.print

import android.os.CancellationSignal
import android.os.ParcelFileDescriptor
import java.io.File

/**
 * يكتب PrintDocumentAdapter (صفحة WebView) في ملف PDF مباشرة، دون نافذة الطباعة.
 * في هذه الحزمة لأن منشئي LayoutResultCallback وWriteResultCallback محصوران فيها.
 */
object DocPdfWriter {
    fun write(adapter: PrintDocumentAdapter, attrs: PrintAttributes, out: File, done: (Boolean) -> Unit) {
        adapter.onStart()
        adapter.onLayout(null, attrs, CancellationSignal(), object : PrintDocumentAdapter.LayoutResultCallback() {
            override fun onLayoutFinished(info: PrintDocumentInfo?, changed: Boolean) {
                val pfd = try {
                    ParcelFileDescriptor.open(out, ParcelFileDescriptor.MODE_READ_WRITE or
                        ParcelFileDescriptor.MODE_CREATE or ParcelFileDescriptor.MODE_TRUNCATE)
                } catch (e: Exception) { adapter.onFinish(); done(false); return }
                adapter.onWrite(arrayOf(PageRange.ALL_PAGES), pfd, CancellationSignal(), object : PrintDocumentAdapter.WriteResultCallback() {
                    override fun onWriteFinished(pages: Array<out PageRange>?) {
                        try { pfd.close() } catch (_: Exception) {}
                        adapter.onFinish(); done(true)
                    }
                    override fun onWriteFailed(error: CharSequence?) {
                        try { pfd.close() } catch (_: Exception) {}
                        adapter.onFinish(); done(false)
                    }
                    override fun onWriteCancelled() {
                        try { pfd.close() } catch (_: Exception) {}
                        adapter.onFinish(); done(false)
                    }
                })
            }
            override fun onLayoutFailed(error: CharSequence?) { adapter.onFinish(); done(false) }
            override fun onLayoutCancelled() { adapter.onFinish(); done(false) }
        }, null)
    }
}
