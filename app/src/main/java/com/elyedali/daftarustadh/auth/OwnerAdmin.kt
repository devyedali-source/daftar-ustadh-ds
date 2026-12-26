package com.elyedali.daftarustadh.auth

import com.google.firebase.firestore.AggregateSource
import com.google.firebase.firestore.FieldValue
import com.google.firebase.firestore.FirebaseFirestore
import com.google.firebase.firestore.Query
import com.google.firebase.firestore.SetOptions
import kotlinx.coroutines.tasks.await

/** عمليات لوحة التحكم (لحساب صاحب التطبيق فقط؛ قواعد الخادم تمنع غيره). */
object OwnerAdmin {
    private val fs get() = FirebaseFirestore.getInstance()

    data class Request(
        val id: String, val code: String, val uid: String, val email: String, val name: String,
        val app: String, val institutionKey: String, val institutionName: String, val wilaya: String,
        val schoolYear: String, val classIds: List<String>, val classNames: List<String>,
        val amount: Int, val status: String, val createdAt: Long,
        val subjects: List<String> = emptyList(), val levels: List<String> = emptyList(),
        /** رقم المستخدم لمؤسسته وسنته (يُبحث به). */
        val userCode: String = ""
    )

    data class YearStat(val year: String, val admin: Int, val teacher: Int, val classes: Int, val amount: Int)

    data class Stats(
        val adminUsers: Long, val teacherUsers: Long,
        val years: List<YearStat>,
        val exchangesActive: Long, val exchangesInactive: Long,
        val pending: Int
    )

    data class Exchange(val id: String, val code: String, val email: String, val wilaya: String, val specialties: List<String>, val active: Boolean)

    /** عدد من الخادم بمحاولات؛ مع إنترنت ضعيف جدًا: 0 بدل انتظار بلا نهاية (الإحصائيات فقط). */
    private suspend fun count(q: Query): Long = FsNet.retry(attempts = 2) { q.count().get(AggregateSource.SERVER) }?.count ?: 0L

    suspend fun stats(): Stats {
        val users = fs.collection("ds_users")
        val ex = fs.collection("ds_exchanges")
        val subs = read(fs.collection("ds_subscriptions")).documents
        val years = subs.groupBy { it.getString("schoolYear").orEmpty() }.map { (y, l) ->
            YearStat(y,
                l.count { it.getString("app") == DsSubscriptions.APP_ADMIN },
                l.count { it.getString("app") == DsSubscriptions.APP_TEACHER },
                l.sumOf { (it.get("classIds") as? List<*>)?.size ?: 0 },
                // المبالغ لكل طلب (amounts) + المبلغ المجمّع في الاشتراكات القديمة (amount، لم يعد يُزاد)
                l.sumOf { d -> ((d.get("amounts") as? Map<*, *>)?.values?.sumOf { (it as? Number)?.toInt() ?: 0 } ?: 0) +
                    (d.getLong("amount") ?: 0L).toInt() })
        }.sortedByDescending { it.year }
        return Stats(
            adminUsers = count(users.whereEqualTo("apps.admin", true)),
            teacherUsers = count(users.whereEqualTo("apps.teacher", true)),
            years = years,
            exchangesActive = count(ex.whereEqualTo("active", true)),
            exchangesInactive = count(ex.whereEqualTo("active", false)),
            pending = count(fs.collection("ds_activation_requests").whereEqualTo("status", "pending")).toInt()
        )
    }

    /** من الخادم (بمحاولات)، وإلا من نسخة الهاتف: اللوحة تفتح ولو ضعف الإنترنت. */
    private suspend fun read(q: Query): com.google.firebase.firestore.QuerySnapshot =
        FsNet.serverQuery(q, attempts = 3)
            ?: q.get(com.google.firebase.firestore.Source.CACHE).await().takeIf { !it.isEmpty }
            // لا خادم ولا نسخة: خطأ يُعرض معه زر «إعادة المحاولة» (لا «لا توجد طلبات» كاذبة)
            ?: throw IllegalStateException("offline")

    suspend fun requests(status: String): List<Request> =
        read(fs.collection("ds_activation_requests").whereEqualTo("status", status)).documents.map { d ->
            Request(d.id, d.getString("code") ?: d.id.take(6).uppercase(), d.getString("uid").orEmpty(), d.getString("email").orEmpty(),
                d.getString("name").orEmpty(), d.getString("app").orEmpty(), d.getString("institutionKey").orEmpty(),
                d.getString("institutionName").orEmpty(), d.getString("wilaya").orEmpty(), d.getString("schoolYear").orEmpty(),
                (d.get("classIds") as? List<*>)?.map { it.toString() }.orEmpty(), (d.get("classNames") as? List<*>)?.map { it.toString() }.orEmpty(),
                (d.getLong("amount") ?: 0L).toInt(), d.getString("status").orEmpty(), d.getTimestamp("createdAt")?.toDate()?.time ?: 0L,
                (d.get("subjects") as? List<*>)?.map { it.toString() }.orEmpty(), (d.get("levels") as? List<*>)?.map { it.toString() }.orEmpty(),
                // الطلبات القديمة بلا رقم: يُحسب بنفس الطريقة
                d.getString("userCode") ?: DsSubscriptions.userNumber(d.getString("uid").orEmpty(), d.getString("institutionKey").orEmpty(), d.getString("schoolYear").orEmpty()))
        }.sortedByDescending { it.createdAt }

    suspend fun request(id: String): Request? = try {
        val d = FsNet.serverDoc(fs.collection("ds_activation_requests").document(id), attempts = 3)
            ?: fs.collection("ds_activation_requests").document(id).get(com.google.firebase.firestore.Source.CACHE).await()
        if (!d.exists()) null else requests(d.getString("status") ?: "pending").firstOrNull { it.id == id }
    } catch (e: Exception) { null }

    /** معرّف الاشتراك: الحساب + التطبيق + المؤسسة (للإدارة) + السنة الدراسية. */
    private fun subId(r: Request) = listOf(r.uid, r.app, r.institutionKey.ifBlank { "T" }, r.schoolYear)
        .joinToString("_").replace(Regex("[/\\s]"), "-").take(1400)

    /** قبول الطلب: يُنشئ الاشتراك (أو يضيف الأقسام إلى اشتراك المؤسسة نفسها) وينتهي آخر السنة الدراسية. */
    suspend fun approve(r: Request) {
        // طلب تعديل بيانات المؤسسة: لا اشتراك ولا مبلغ، يُقبل فقط فيُفتح التعديل للمستخدم مرة واحدة
        if (r.app == DsSubscriptions.APP_EDIT) {
            commit(fs.batch().update(fs.collection("ds_activation_requests").document(r.id),
                mapOf("status" to "approved", "decidedAt" to FieldValue.serverTimestamp())))
            return
        }
        val batch = fs.batch()
        val sub = fs.collection("ds_subscriptions").document(subId(r))
        val data = hashMapOf<String, Any>(
            "uid" to r.uid, "email" to r.email, "name" to r.name, "app" to r.app,
            "institutionKey" to r.institutionKey, "institutionName" to r.institutionName, "wilaya" to r.wilaya,
            "schoolYear" to r.schoolYear, "expiresAt" to DsSubscriptions.yearEnd(r.schoolYear),
            // مبلغ كل طلب في خانته: قبول الطلب مرتين (إنترنت ضعيف) لا يضاعف المبلغ
            "amounts" to hashMapOf(r.id to r.amount),
            "approvedAt" to FieldValue.serverTimestamp(), "lastRequest" to r.id
        )
        if (r.classIds.isNotEmpty()) data["classIds"] = FieldValue.arrayUnion(*r.classIds.toTypedArray())
        // تفعيل الأستاذ: يُضاف (3 مواد في 4 مستويات) إلى تفعيلاته لهذه السنة
        if (r.subjects.isNotEmpty() || r.levels.isNotEmpty())
            data["packs"] = FieldValue.arrayUnion(com.elyedali.daftarustadh.data.TeacherActivation.packString(r.subjects, r.levels))
        batch.set(sub, data, SetOptions.merge())
        batch.update(fs.collection("ds_activation_requests").document(r.id),
            mapOf("status" to "approved", "decidedAt" to FieldValue.serverTimestamp()))
        commit(batch)
    }

    /**
     * كتابة لوحة التحكم مع إنترنت ضعيف: تنتظر تأكيد الخادم بمهلة. إن لم يصل تبقى في انتظار Firestore على الهاتف
     * وتصل وحدها حين يتحسن الاتصال (الكتابات آمنة للتكرار)، فيُبلَّغ صاحب التطبيق بذلك بدل الانتظار بلا نهاية.
     */
    class Queued : Exception()
    private suspend fun commit(batch: com.google.firebase.firestore.WriteBatch) {
        val ok = kotlinx.coroutines.withTimeoutOrNull(25_000) { batch.commit().await(); true } ?: false
        if (!ok) throw Queued()
    }

    /** مفتاح الطلبات المكررة: نفس الحساب والتطبيق والمؤسسة والسنة والمحتوى. */
    fun dupKey(r: Request) = listOf(r.uid, r.app, r.institutionKey, r.schoolYear,
        r.classIds.sorted().joinToString(","), r.subjects.sorted().joinToString(","), r.levels.sorted().joinToString(",")).joinToString("|")

    /** الطلبات المكررة لطلب قُبل أو رُفض: تُعلَّم «مكررة» فتختفي من المعلّقة. */
    suspend fun closeDuplicates(dups: List<Request>) {
        if (dups.isEmpty()) return
        val batch = fs.batch()
        dups.forEach { batch.update(fs.collection("ds_activation_requests").document(it.id),
            mapOf("status" to "duplicate", "decidedAt" to FieldValue.serverTimestamp())) }
        commit(batch)
    }

    suspend fun reject(r: Request) {
        commit(fs.batch().update(fs.collection("ds_activation_requests").document(r.id),
            mapOf("status" to "rejected", "decidedAt" to FieldValue.serverTimestamp())))
    }

    suspend fun exchanges(active: Boolean): List<Exchange> =
        fs.collection("ds_exchanges").whereEqualTo("active", active).get().await().documents.map { d ->
            Exchange(d.id, d.getString("code") ?: d.id.take(8).uppercase(), d.getString("email").orEmpty(), d.getString("wilaya").orEmpty(),
                (d.get("specialties") as? List<*>)?.map { it.toString() }.orEmpty(), active)
        }

    suspend fun setExchangeActive(id: String, active: Boolean) {
        fs.collection("ds_exchanges").document(id).update(mapOf("active" to active, "activatedAt" to FieldValue.serverTimestamp())).await()
    }
}
