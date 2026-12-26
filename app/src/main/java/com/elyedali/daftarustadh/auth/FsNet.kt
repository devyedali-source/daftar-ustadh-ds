package com.elyedali.daftarustadh.auth

import com.google.android.gms.tasks.Task
import com.google.firebase.firestore.DocumentReference
import com.google.firebase.firestore.DocumentSnapshot
import com.google.firebase.firestore.Query
import com.google.firebase.firestore.QuerySnapshot
import com.google.firebase.firestore.Source
import kotlinx.coroutines.delay
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlinx.coroutines.withTimeoutOrNull

/**
 * الخادم مع إنترنت ضعيف (كما في دفتر المعلم): مهلة لكل محاولة وإعادة تلقائية،
 * والقراءة من الخادم نفسه (لا من نسخة الهاتف) حين يتوقف عليها قرار: نسخة قديمة أو فارغة لا تُحسب جوابًا.
 */
object FsNet {
    private suspend fun <T> once(perTryMs: Long, task: () -> Task<T>): Result<T>? = withTimeoutOrNull(perTryMs) {
        suspendCancellableCoroutine<Result<T>> { cont ->
            task().addOnSuccessListener { if (cont.isActive) cont.resumeWith(Result.success(Result.success(it))) }
                .addOnFailureListener { e -> if (cont.isActive) cont.resumeWith(Result.success(Result.failure(e))) }
        }
    }

    /** يكرر المهمة حتى تنجح (أو تنفد المحاولات). null = لم يصل الخادم. */
    suspend fun <T> retry(attempts: Int = 4, perTryMs: Long = 15_000L, task: () -> Task<T>): T? {
        for (i in 1..attempts) {
            once(perTryMs, task)?.getOrNull()?.let { return it }
            if (i < attempts) delay(1_500L * i)
        }
        return null
    }

    suspend fun serverQuery(q: Query, attempts: Int = 4, perTryMs: Long = 15_000L): QuerySnapshot? =
        retry(attempts, perTryMs) { q.get(Source.SERVER) }

    suspend fun serverDoc(ref: DocumentReference, attempts: Int = 4, perTryMs: Long = 15_000L): DocumentSnapshot? =
        retry(attempts, perTryMs) { ref.get(Source.SERVER) }

    /**
     * كتابة يجب أن يؤكدها الخادم. الكتابات هنا آمنة للتكرار (نفس الوثيقة ونفس القيم)، فإعادتها لا تضاعف شيئًا.
     * حتى إن انتهت المهلة تبقى الكتابة في قائمة انتظار Firestore على الهاتف وتصل حين يتحسن الاتصال.
     */
    suspend fun write(attempts: Int = 3, perTryMs: Long = 20_000L, task: () -> Task<Void>): Boolean {
        for (i in 1..attempts) {
            // نجاح كتابة Firestore نتيجته null (Void): يُعرف بالنجاح لا بالقيمة
            if (once(perTryMs, task)?.isSuccess == true) return true
            if (i < attempts) delay(1_500L * i)
        }
        return false
    }
}
