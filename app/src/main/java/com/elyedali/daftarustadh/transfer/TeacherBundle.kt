package com.elyedali.daftarustadh.transfer

import androidx.room.withTransaction

import com.elyedali.daftarustadh.data.DaftarDatabase
import com.elyedali.daftarustadh.data.GradeEntity
import com.elyedali.daftarustadh.data.TeacherSubjectEntity
import org.json.JSONArray
import org.json.JSONObject

/**
 * حزمة سجلات الأستاذ: ترسلها الإدارة لكل أستاذ عبر واتساب.
 * تحمل كل أقسامه (لوائح الطلاب) مع المواد التي يدرّسها في كل قسم،
 * فيجد عند فتحها سجلات النتائج جاهزة للرصد.
 */
data class TeacherBundle(
    val teacherName: String,
    val schoolName: String,
    val schoolYear: String,
    val classes: List<Pair<ClassFile, List<String>>>,  // (ملف القسم للأساتذة، رموز المواد)
    val timetable: TimetableFile? = null               // جدول الأستاذ المعتمد
) {
    fun toJson(format: String, type: String): JSONObject = JSONObject()
        .put("format", format).put("version", 1).put("type", type)
        .put("exportedAt", System.currentTimeMillis())
        .put("teacherName", teacherName)
        .put("schoolName", schoolName)
        .put("schoolYear", schoolYear)
        .put("classes", JSONArray().apply {
            classes.forEach { (file, subjects) ->
                put(JSONObject().put("file", ClassFileCodec.toJson(file)).put("subjects", JSONArray(subjects)))
            }
        })
        .apply { timetable?.let { put("timetable", it.toJson(format, TransferCodec.TYPE_TIMETABLE)) } }

    /** اسم الملف بالعربية والفرنسية ليفهمه الأستاذ في واتساب. */
    fun fileName(): String {
        val safe = "$teacherName - $schoolName - $schoolYear".replace(Regex("[\\\\/:*?\"<>|]"), " ")
        return "سجلات النتائج - Registres de notes - $safe.dsq"
    }

    companion object {
        fun fromJson(json: JSONObject): TeacherBundle {
            val arr = json.getJSONArray("classes")
            val classes = (0 until arr.length()).map { k ->
                val o = arr.getJSONObject(k)
                val s = o.getJSONArray("subjects")
                ClassFileCodec.fromJson(o.getJSONObject("file")) to (0 until s.length()).map { s.getString(it) }
            }
            if (classes.isEmpty()) throw InvalidClassFileException()
            val tt = json.optJSONObject("timetable")?.let { TimetableFile.fromJson(it) }
            return TeacherBundle(json.optString("teacherName"), json.optString("schoolName"), json.optString("schoolYear"), classes, tt)
        }
    }
}

/** نتيجة فتح الحزمة: الأقسام المضافة، والأقسام المرفوضة لأنها موجودة من مصدر آخر. */
data class BundleOutcome(val saved: List<String>, val conflicts: List<String>, val subjects: Int, val periods: Int)

class TeacherBundleImporter(private val db: DaftarDatabase) {
    companion object {
        fun nameKey(institutionId: String) = "bundle_teacher_name|$institutionId"
        /** مواد الأستاذ في هذا القسم أسندتها الإدارة في الحزمة: لا يختارها الأستاذ بنفسه. */
        fun subjectsKey(classId: String) = "bundle_subjects|$classId"
    }
    private val classImporter = ClassFileImporter(db)

    // نفس توحيد اسم المؤسسة عند الإدارة (RecordImporter): «اعدادية» = «إعدادية»
    private fun norm(t: String) = t.trim().lowercase().replace(Regex("[\\u064B-\\u0652\\u0670\\u0640]"), "")
        .replace(Regex("[أإآ]"), "ا").replace('ة', 'ه').replace('ى', 'ي').replace(Regex("\\s+"), " ")

    /**
     * قسم وصل من قبل بنفس المؤسسة (بالاسم) والسنة والمستوى والرقم لكن برمز آخر:
     * الإدارة أعادت إنشاء القسم أو أعادت تثبيت تطبيقها. يُستبدل القديم بالجديد، وتُنقل نقاط الأستاذ
     * من طلاب القسم القديم إلى طلاب الجديد بأرقام النداء، فلا يُرفض الملف ولا يضيع ما رصده.
     */
    /** ما يُنقل من القسم القديم إلى الجديد: النقاط، وحصص الغياب مع غائبيها. */
    private class Moved(val grades: List<GradeEntity>, val sessions: List<Pair<com.elyedali.daftarustadh.data.AbsenceSessionEntity, List<String>>>,
                        /** طريقة معدل الاختبارات التي اختارها الأستاذ لكل مادة في القسم القديم (أفضل نتيجة...). */
                        val modes: Map<String, String> = emptyMap())

    private suspend fun replaceOld(file: ClassFile): Moved {
        val incoming = file.schoolClass
        // قسم العمل الحر (أنشأه الأستاذ قبل أن يصله ملف الإدارة) يُستبدل أيضًا وتُنقل نقاطه إلى قسم الإدارة
        // فقط حين يصل قسم الإدارة أول مرة يحلّ محلّ قسم العمل الحر: إعادة إرسال الحزمة لا تمسّ قسم عمل حر بقي إلى جانبه
        val firstArrival = db.classDao().getById(incoming.id) == null
        val candidates = (db.classDao().findTeaching(incoming.schoolYear, incoming.levelCode, incoming.number) +
            (if (com.elyedali.daftarustadh.AppRole.isAdmin || !firstArrival) emptyList()
             else db.classDao().findSelfWork(incoming.schoolYear, incoming.levelCode, incoming.number))).distinctBy { it.id }
            .filter { firstArrival || db.institutionDao().getById(it.institutionId)?.isOwn != true }
        val olds = candidates.filter { old ->
            old.id != incoming.id && (old.institutionId == incoming.institutionId ||
                db.institutionDao().getById(old.institutionId)?.let {
                    // نفس المؤسسة: نفس الاسم والولاية، أو نفس المدرسة المختارة من لائحة المدارس (ولو كُتب اسمها بشكل آخر)
                    (norm(it.schoolName) == norm(file.institution.schoolName) && norm(it.wilaya) == norm(file.institution.wilaya)) ||
                        (it.schoolListId != null && it.schoolListId == file.institution.schoolListId) } == true)
        }
        if (olds.isEmpty()) return Moved(emptyList(), emptyList())
        val newByRoll = file.students.associateBy { it.rollNumber }
        val moved = ArrayList<GradeEntity>()
        val sessions = ArrayList<Pair<com.elyedali.daftarustadh.data.AbsenceSessionEntity, List<String>>>()
        val modes = HashMap<String, String>()
        olds.forEach { old ->
            db.gradeDao().listTeacherSubjects(old.id).forEach { ts -> if (ts.testsMode.isNotBlank()) modes[ts.subjectCode] = ts.testsMode }
            val oldStudents = db.studentDao().listByClass(old.id).associateBy { it.id }
            // طالب القسم القديم ← طالب الإدارة: برقم النداء أولًا (هو الأساس)؛ إلا إن اختلف الاسمان اختلافًا كبيرًا
            // (لا كلمة مشتركة) وطابق الاسمُ طالبًا آخر عند الإدارة: فهو ذلك الطالب (الأستاذ رقّم قائمته بترتيب آخر)
            val target = HashMap<String, String>()
            val taken = HashSet<String>()
            fun same(a: com.elyedali.daftarustadh.data.StudentEntity, b: com.elyedali.daftarustadh.data.StudentEntity) =
                sameName(a.nameAr, b.nameAr) || sameName(a.nameFr, b.nameFr) || sameName(a.nameAr, b.nameFr) || sameName(a.nameFr, b.nameAr)
            fun big(a: com.elyedali.daftarustadh.data.StudentEntity, b: com.elyedali.daftarustadh.data.StudentEntity): Boolean {
                val wa = words(a.nameAr) + words(a.nameFr); val wb = words(b.nameAr) + words(b.nameFr)
                return wa.isNotEmpty() && wb.isNotEmpty() && !same(a, b) && wa.none { it in wb }
            }
            val moveByName = oldStudents.values.mapNotNull { os ->
                val to = newByRoll[os.rollNumber]
                if (to != null && !big(os, to)) return@mapNotNull null
                file.students.filter { same(os, it) }.singleOrNull()?.let { os.id to it.id }
            }.toMap()
            moveByName.forEach { (o, n) -> if (n !in taken) { target[o] = n; taken += n } }
            oldStudents.values.filter { it.id !in target }.sortedBy { it.rollNumber }.forEach { os ->
                val to = newByRoll[os.rollNumber] ?: return@forEach
                if (to.id in taken) return@forEach
                target[os.id] = to.id; taken += to.id
            }
            db.gradeDao().listClasses(listOf(old.id)).forEach { g ->
                val to = target[g.studentId] ?: return@forEach
                moved += g.copy(studentId = to, classId = incoming.id)
            }
            // الغياب الذي سجّله الأستاذ في القسم القديم (مثل العمل الحر) يُنقل أيضًا بأرقام النداء، ولا يُحذف
            val absents = db.absenceDao().listAbsencesOfClass(old.id).groupBy { it.sessionId }
            db.absenceDao().listSessionsOfClass(old.id).forEach { s ->
                val ns = s.copy(id = com.elyedali.daftarustadh.data.AbsenceSessionEntity.idOf(incoming.id, s.subjectCode, s.date, s.period),
                    classId = incoming.id)
                val ids = absents[s.id].orEmpty().mapNotNull { a -> target[a.studentId] }.distinct()
                sessions += ns to ids
            }
            db.documentDao().moveClass(old.id, incoming.id)
            db.gradeDao().deleteByClass(old.id)
            db.gradeDao().deleteRecordsByClass(old.id)
            db.gradeDao().deleteTeacherSubjectsByClass(old.id)
            db.studentDao().deleteByClass(old.id)
            db.absenceDao().deleteAbsencesByClass(old.id)
            db.absenceDao().deleteSessionsByClass(old.id)
            db.classDao().delete(old)
            // جدول المؤسسة القديمة (برمزها القديم) يُحذف، فيحلّ محله جدول الملف الجديد
            if (old.institutionId != incoming.institutionId)
                db.timetableDao().clearTeacherTimetable(old.institutionId, old.schoolYear)
        }
        return Moved(moved, sessions, modes)
    }

    /** نفس اسم الطالب رغم اختلاف الكتابة (الحركات، الهمزات، «ولد/بنت/منت»): يكفي تطابق الاسمين الأولين. */
    private fun words(t: String): List<String> {
        val links = setOf("ولد", "بنت", "منت", "ابن", "بن", "ould", "mint", "ben")
        return norm(t).replace(Regex("[^\\p{L}\\p{N}]+"), " ").trim().replace(Regex("(^|\\s)عبد\\s+"), "$1عبد")
            .split(" ").filter { it.isNotBlank() && it !in links }
    }

    private fun sameName(a: String, b: String): Boolean {
        val x = words(a); val y = words(b)
        if (x.isEmpty() || y.isEmpty()) return false
        return x == y || (x.size >= 2 && y.size >= 2 && x.take(2) == y.take(2))
    }

    private class ConflictAbort(val className: String) : Exception()

    suspend fun save(bundle: TeacherBundle): BundleOutcome {
        val saved = ArrayList<String>()
        val conflicts = ArrayList<String>()
        var subjects = 0
        // كل قسم في معاملة واحدة: إن رُفض (قسم آخر بنفس الرقم من مصدر آخر) يُرجَع كل شيء،
        // فلا يُحذف القسم القديم ولا تضيع نقاط الأستاذ التي كانت ستُنقل
        bundle.classes.forEach { (file, codes) -> try { db.withTransaction {
            val moved = replaceOld(file)
            when (val r = classImporter.save(file)) {
                is ImportOutcome.Success -> {
                    saved += r.className
                    codes.forEach { db.gradeDao().addTeacherSubject(TeacherSubjectEntity(file.schoolClass.id, it)); subjects++ }
                    // اختيار الأستاذ في القسم القديم (مثل «أفضل نتيجة») ينتقل مع نقاطه، ولا يرجع إلى «المعدل»
                    moved.modes.filterKeys { it in codes }.forEach { (code, mode) ->
                        db.gradeDao().saveTeacherSubject(TeacherSubjectEntity(file.schoolClass.id, code, mode))
                    }
                    // مادة سحبتها الإدارة منه في هذا القسم (أسندتها لأستاذ آخر): تُزال من قائمته فلا يرسل سجلها
                    db.gradeDao().listTeacherSubjects(file.schoolClass.id).filter { it.subjectCode !in codes }
                        .forEach { db.gradeDao().removeTeacherSubject(it.classId, it.subjectCode) }
                    moved.grades.forEach { db.gradeDao().save(it) }
                    // حزمة الإدارة هي اللائحة الرسمية: تلميذ حذفته الإدارة أو نقلته لا يبقى عند الأستاذ «شبحًا»
                    // (يتكرر رقم ندائه ويمنع اكتمال الرصد)
                    if (!com.elyedali.daftarustadh.AppRole.isAdmin) {
                        val official = file.students.map { it.id }.toSet()
                        db.studentDao().listByClass(file.schoolClass.id).filter { it.id !in official }.forEach { st ->
                            db.gradeDao().deleteByStudent(st.id); db.absenceDao().deleteByStudent(st.id); db.studentDao().delete(st)
                        }
                    }
                    // حصة موجودة في الجديد (وصلت من قبل) لا يُكتب فوقها
                    moved.sessions.forEach { (s, ids) ->
                        if (db.absenceDao().listAbsences(s.id).isEmpty() &&
                            db.absenceDao().listSessionsOfClass(s.classId).none { it.id == s.id })
                            db.absenceDao().saveSession(s, ids)
                    }
                    db.appMetaDao().put(com.elyedali.daftarustadh.data.AppMetaEntity(subjectsKey(file.schoolClass.id), codes.joinToString(",")))
                }
                is ImportOutcome.ConflictingSource -> throw ConflictAbort(r.className)
            }
        } } catch (e: ConflictAbort) { conflicts += e.className } }
        // قسم من هذه المؤسسة لم يعد في الحزمة: سحبت الإدارة منه كل مواد الأستاذ، فلا يبقى في قائمته (نقاطه تبقى)
        if (!com.elyedali.daftarustadh.AppRole.isAdmin && conflicts.isEmpty()) {
            val inBundle = bundle.classes.map { it.first.schoolClass.id }.toSet()
            bundle.classes.map { it.first.institution.id to it.first.schoolClass.schoolYear }.distinct().forEach { (instId, year) ->
                db.classDao().listByInstitution(instId).filter { it.schoolYear == year && it.id !in inBundle }.forEach { c ->
                    db.gradeDao().listTeacherSubjects(c.id).forEach { db.gradeDao().removeTeacherSubject(c.id, it.subjectCode) }
                }
            }
        }
        // اسم الأستاذ كما سجّلته إدارة هذه المؤسسة: يُكتب في سجلاته التي يرسلها إليها، فتتطابق مع إسنادها
        if (bundle.teacherName.isNotBlank()) bundle.classes.map { it.first.institution.id }.distinct().forEach { id ->
            db.appMetaDao().put(com.elyedali.daftarustadh.data.AppMetaEntity(nameKey(id), bundle.teacherName))
        }
        // جدول الأستاذ: يحلّ محلّ جدوله السابق من نفس المؤسسة والسنة
        val tt = bundle.timetable
        if (tt != null) db.timetableDao().replaceTeacherTimetable(tt.institutionId, tt.schoolYear, tt.toEntities(System.currentTimeMillis()))
        return BundleOutcome(saved, conflicts, subjects, tt?.entries?.size ?: 0)
    }
}
