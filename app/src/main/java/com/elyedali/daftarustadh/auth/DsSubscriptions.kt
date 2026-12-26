package com.elyedali.daftarustadh.auth

import com.elyedali.daftarustadh.data.AppMetaEntity
import com.elyedali.daftarustadh.data.ClassActivation
import com.elyedali.daftarustadh.data.DaftarDatabase
import com.elyedali.daftarustadh.data.InstitutionEntity
import com.elyedali.daftarustadh.data.TeacherActivation
import com.google.firebase.firestore.FieldValue
import com.google.firebase.firestore.FirebaseFirestore
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.tasks.await
import org.json.JSONArray
import org.json.JSONObject
import java.util.Calendar

/**
 * الاشتراكات على الخادم: مربوطة بالحساب والمؤسسة (لكل مؤسسة اشتراكها) والسنة الدراسية.
 *  - ds_activation_requests: طلب التفعيل (معلّق) يُنشئه المستخدم، ثم يرسل رمزه على واتساب.
 *  - ds_subscriptions: الاشتراك المفعّل، لا يكتبه إلا صاحب التطبيق من لوحة التحكم.
 * تُحفظ نسخة منها على الهاتف، وتُحسب صلاحيتها بالساعة الموثوقة فيعمل التطبيق بلا إنترنت.
 */
object DsSubscriptions {
    const val CACHE_KEY = "ds_subs_cache"
    const val APP_ADMIN = "admin"
    const val APP_TEACHER = "teacher"
    /** طلب تعديل بيانات المؤسسة (اسمها وولايتها) بعد تفعيلها: يقبله صاحب التطبيق فيُفتح التعديل مرة واحدة. */
    const val APP_EDIT = "edit_inst"
    /** طلبات التعديل المقبولة لهذه المؤسسة («id|مفتاح المؤسسة» في كل سطر)، والمعلّقة. */
    const val EDIT_APPROVED_KEY = "inst_edit_approved"
    const val EDIT_PENDING_KEY = "inst_edit_pending"
    /** طلبات التعديل التي استُعملت (حُفظ بها تعديل): لا تفتح التعديل مرة ثانية. */
    const val EDIT_USED_KEY = "inst_edit_used"

    private fun norm(t: String?) = t.orEmpty().trim().replace(Regex("\\s+"), " ").lowercase()

    /** مفتاح المؤسسة: رمزها في لائحة المدارس، وإلا اسمها وولايتها. */
    fun institutionKey(inst: InstitutionEntity?): String =
        inst?.schoolListId?.takeIf { it.isNotBlank() }?.let { "L$it" } ?: "N${norm(inst?.schoolName)}|${norm(inst?.wilaya)}"

    /**
     * رقم المستخدم الخاص بمؤسسته وسنته الدراسية (6 أرقام، ثابت): يُرسل في رسالة التفعيل،
     * ويبحث به مدير الأقسام في لوحة التحكم فيجد طلبات هذا الحساب لهذه المؤسسة وهذه السنة.
     */
    fun userNumber(uid: String, instKey: String, schoolYear: String): String {
        val h = java.security.MessageDigest.getInstance("SHA-256").digest("$uid|$instKey|${schoolYear.trim()}".toByteArray())
        val n = ((h[0].toLong() and 0xFF) shl 24) or ((h[1].toLong() and 0xFF) shl 16) or ((h[2].toLong() and 0xFF) shl 8) or (h[3].toLong() and 0xFF)
        return (100000 + n % 900000).toString()
    }

    /** توثيق المؤسسة: ما وصل الخادم منها لكل سنة («السنة|مفتاح المؤسسة|الاسم» في كل سطر). */
    const val VERIFIED_KEY = "inst_verified"

    fun verifiedLine(inst: InstitutionEntity, schoolYear: String) = "${schoolYear.trim()}|${institutionKey(inst)}|${norm(inst.schoolName)}"

    /**
     * يسجّل المؤسسة وسنتها على الخادم (في سجل المستخدم: ds_users/uid ← institutions ← رقم المستخدم)،
     * فتصير «موثّقة». بلا إنترنت يرجع false ويُعاد لاحقًا. (لا يحتاج تغييرًا في قواعد الخادم: المستخدم يكتب سجله.)
     */
    suspend fun verifyInstitution(db: DaftarDatabase, inst: InstitutionEntity, schoolYear: String): Boolean {
        val u = DsAuth.user ?: return false
        val key = institutionKey(inst)
        val code = userNumber(u.uid, key, schoolYear)
        return try {
            val ref = FirebaseFirestore.getInstance().collection("ds_users").document(u.uid)
            val entry = hashMapOf<String, Any>(
                "userCode" to code, "institutionKey" to key, "schoolYear" to schoolYear.trim(),
                "institutionName" to inst.schoolName, "institutionNameFr" to inst.nameFr, "wilaya" to inst.wilaya,
                "verifiedAt" to FieldValue.serverTimestamp())
            // set+merge: يعمل ولو لم يُنشأ سجل المستخدم بعد (أول دخول بإنترنت ضعيف)
            val ok = FsNet.write { ref.set(hashMapOf("uid" to u.uid, "institutions" to hashMapOf(code to entry)), com.google.firebase.firestore.SetOptions.merge()) }
            if (!ok) return false
            val old = db.appMetaDao().get(VERIFIED_KEY).orEmpty().lines().filter { it.isNotBlank() }
            putIfChanged(db, VERIFIED_KEY, (old + verifiedLine(inst, schoolYear)).distinct().sorted().joinToString("\n"))
            true
        } catch (e: Exception) { false }
    }

    /** نهاية السنة الدراسية «2026-2027»: آخر يوم من أغسطس 2027. */
    fun yearEnd(schoolYear: String): Long {
        val end = schoolYear.substringAfter('-').trim().toIntOrNull() ?: (Calendar.getInstance().get(Calendar.YEAR) + 1)
        return Calendar.getInstance().apply { set(end, Calendar.AUGUST, 31, 23, 59, 59); set(Calendar.MILLISECOND, 0) }.timeInMillis
    }

    /** يجلب اشتراكات الحساب من الخادم ويحفظها على الهاتف ثم يطبّقها. */
    suspend fun refresh(db: DaftarDatabase): Boolean {
        val u = DsAuth.user ?: return false
        return try {
            // من الخادم نفسه: نسخة الهاتف قد تكون فارغة (تثبيت جديد) فتمحو تفعيلات سارية
            val snap = FsNet.serverQuery(FirebaseFirestore.getInstance().collection("ds_subscriptions").whereEqualTo("uid", u.uid))
                ?: return false
            val arr = JSONArray()
            snap.documents.forEach { d ->
                arr.put(JSONObject()
                    .put("app", d.getString("app") ?: "")
                    .put("inst", d.getString("institutionKey") ?: "")
                    .put("year", d.getString("schoolYear") ?: "")
                    .put("classIds", JSONArray((d.get("classIds") as? List<*>)?.map { it.toString() } ?: emptyList<String>()))
                    .put("packs", JSONArray((d.get("packs") as? List<*>)?.map { it.toString() } ?: emptyList<String>()))
                    .put("expiresAt", d.getLong("expiresAt") ?: 0L))
            }
            putIfChanged(db, CACHE_KEY, arr.toString())
            // الطلبات التي ما زالت تنتظر (المقبولة أو المرفوضة لا تبقى «⏳ قيد الانتظار»)
            val allReq = FsNet.serverQuery(FirebaseFirestore.getInstance().collection("ds_activation_requests")
                .whereEqualTo("uid", u.uid))?.documents
            if (allReq == null) { apply(db); return true }   // الاشتراكات حُفظت؛ حال الطلبات يُحدَّث في المرة القادمة
            val pending = allReq.filter { it.getString("status") == "pending" }
            if (com.elyedali.daftarustadh.AppRole.isAdmin) {
                val edits = allReq.filter { it.getString("app") == APP_EDIT }
                putIfChanged(db, EDIT_APPROVED_KEY, edits.filter { it.getString("status") == "approved" }
                    .map { it.id + "|" + it.getString("institutionKey").orEmpty() }.sorted().joinToString("\n"))
                putIfChanged(db, EDIT_PENDING_KEY, edits.filter { it.getString("status") == "pending" }
                    .map { it.getString("institutionKey").orEmpty() }.distinct().sorted().joinToString("\n"))
            }
            if (com.elyedali.daftarustadh.AppRole.isAdmin)
                putIfChanged(db, ClassActivation.REQUESTED_KEY, ClassActivation.encode(pending.filter { it.getString("app") == APP_ADMIN }
                    .flatMap { (it.get("classIds") as? List<*>)?.map { x -> x.toString() }.orEmpty() }.toSet()))
            else putIfChanged(db, TeacherActivation.REQUESTED_KEY, TeacherActivation.encode(pending.filter { it.getString("app") == APP_TEACHER }
                .mapNotNull { it.getString("schoolYear") }.toSet()))
            apply(db)
            true
        } catch (e: Exception) { false }
    }

    /** يطبّق الاشتراكات المحفوظة (السارية بالساعة الموثوقة) على قفل الأقسام وسنوات الأستاذ. */
    suspend fun apply(db: DaftarDatabase) {
        val text = db.appMetaDao().get(CACHE_KEY) ?: return   // لم يتصل بالخادم بعد: لا نغيّر شيئًا
        val now = TrustedClock.now()
        val arr = try { JSONArray(text) } catch (e: Exception) { return }
        val classes = HashSet<String>(); val expired = HashSet<String>(); val years = HashSet<String>()
        val packs = ArrayList<TeacherActivation.Pack>()
        for (i in 0 until arr.length()) {
            val o = arr.getJSONObject(i)
            val valid = o.optLong("expiresAt") > now
            when (o.optString("app")) {
                APP_ADMIN -> o.optJSONArray("classIds")?.let { a -> for (k in 0 until a.length()) (if (valid) classes else expired) += a.getString(k) }
                APP_TEACHER -> if (valid) {
                    val year = o.optString("year")
                    years += year
                    // كل تفعيل: 3 مواد في 4 مستويات؛ اشتراك بلا تفاصيل (قديم) يفتح كل المواد والمستويات
                    val p = o.optJSONArray("packs")
                    if (p == null || p.length() == 0) packs += TeacherActivation.Pack(year, emptySet(), emptySet())
                    else for (k in 0 until p.length()) packs += TeacherActivation.parsePack(year, p.getString(k))
                }
            }
        }
        if (com.elyedali.daftarustadh.AppRole.isAdmin) {
            // الكشوف تبقى متاحة للأقسام التي دُفع اشتراكها ولو انتهت سنتها، ورصد نتائجها يُقفل
            putIfChanged(db, ClassActivation.EXPIRED_KEY, ClassActivation.encode(expired - classes))
            putIfChanged(db, ClassActivation.KEY, ClassActivation.encode(classes + expired))
        }
        else {
            putIfChanged(db, TeacherActivation.PACKS_KEY, TeacherActivation.encodePacks(packs))
            putIfChanged(db, TeacherActivation.KEY, TeacherActivation.encode(years))
        }
    }

    /** لا يكتب إلا إذا تغيّرت القيمة (حتى لا تُحسب تغييرًا يحتاج مزامنة). */
    private suspend fun putIfChanged(db: DaftarDatabase, key: String, value: String) {
        if (db.appMetaDao().get(key) != value) {
            com.elyedali.daftarustadh.sync.DriveSync.quiet()
            db.appMetaDao().put(AppMetaEntity(key, value))
        }
    }

    /** رابط التفعيل الذي يُرسل على واتساب: يفتح الطلب مباشرة في لوحة التحكم (كما في دفتر المعلم). */
    fun activationLink(requestId: String) = "https://$LINK_HOST$LINK_PATH?r=$requestId"
    const val LINK_HOST = "daftar-ustadh.web.app"
    const val LINK_PATH = "/ds-activate"
    /** رابط تفعيل إعلان التبادل. */
    fun exchangeLink(adId: String) = "https://$LINK_HOST$LINK_PATH?e=$adId"
    fun shortCode(requestId: String) = requestId.take(6).uppercase()

    /** ينشئ طلب تفعيل على الخادم ويعيد معرّفه (رمزه القصير = أول 6 أحرف)، أو null بلا إنترنت. */
    suspend fun request(
        app: String, inst: InstitutionEntity?, schoolYear: String,
        classIds: List<String>, classNames: List<String>, amount: Int, teacherName: String = "",
        subjects: List<String> = emptyList(), levels: List<String> = emptyList(),
        /** ولاية الأستاذ (من مؤسساته) لإحصائيات لوحة التحكم؛ الإدارة: ولاية مؤسستها. */
        wilaya: String = ""
    ): String? {
        val u = DsAuth.user ?: return null
        // طلب واحد في كل مرة: ضغطات متكررة تنتظر الطلب الأول ولا تُنشئ طلبات جديدة
        return requestLock.withLock { requestOnce(u, app, inst, schoolYear, classIds, classNames, amount, teacherName, subjects, levels, wilaya) }
    }

    private val requestLock = kotlinx.coroutines.sync.Mutex()

    private suspend fun requestOnce(
        u: com.google.firebase.auth.FirebaseUser, app: String, inst: InstitutionEntity?, schoolYear: String,
        classIds: List<String>, classNames: List<String>, amount: Int, teacherName: String,
        subjects: List<String>, levels: List<String>, wilaya: String = ""
    ): String? {
        val instKey = if (app == APP_ADMIN) institutionKey(inst) else ""
        // طلب معلّق مطابق من نفس الحساب (نفس التطبيق والمؤسسة والسنة والمحتوى): يُعاد استعماله ولا يتكرر في لوحة التحكم
        try {
            // من الخادم فقط: طلب ما زال في انتظار الإرسال على الهاتف لا يُعدّ واصلًا
            val mine = FsNet.serverQuery(FirebaseFirestore.getInstance().collection("ds_activation_requests")
                .whereEqualTo("uid", u.uid), attempts = 2)?.documents.orEmpty()
            mine.firstOrNull { d ->
                d.getString("status") == "pending" && d.getString("app") == app && d.getString("schoolYear") == schoolYear &&
                    d.getString("institutionKey").orEmpty() == instKey &&
                    (d.get("classIds") as? List<*>)?.map { it.toString() }.orEmpty().toSet() == classIds.toSet() &&
                    (d.get("subjects") as? List<*>)?.map { it.toString() }.orEmpty().toSet() == subjects.toSet() &&
                    (d.get("levels") as? List<*>)?.map { it.toString() }.orEmpty().toSet() == levels.toSet()
            }?.let { return it.id }
        } catch (e: Exception) { }
        return try {
            val ref = FirebaseFirestore.getInstance().collection("ds_activation_requests").document()
            val data = hashMapOf(
                "uid" to u.uid, "email" to (u.email ?: ""), "name" to (u.displayName ?: teacherName),
                "app" to app, "status" to "pending",
                "institutionKey" to instKey,
                "institutionName" to (inst?.schoolName ?: ""), "wilaya" to (inst?.wilaya ?: wilaya),
                "schoolYear" to schoolYear, "classIds" to classIds, "classNames" to classNames,
                "amount" to amount, "code" to ref.id.take(6).uppercase(),
                "userCode" to userNumber(u.uid, instKey, schoolYear),
                // تفعيل الأستاذ: المواد الثلاث والمستويات الأربع التي اختارها
                "subjects" to subjects, "levels" to levels,
                "createdAt" to FieldValue.serverTimestamp()
            )
            // نفس الوثيقة في كل محاولة (لا طلبات مكررة)، ثم التأكد أنها على الخادم قبل فتح الواتساب
            FsNet.write { ref.set(data) }
            if (FsNet.serverDoc(ref)?.exists() == true) ref.id else null
        } catch (e: Exception) { null }
    }
}
