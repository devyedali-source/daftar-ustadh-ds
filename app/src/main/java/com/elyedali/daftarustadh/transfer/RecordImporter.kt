package com.elyedali.daftarustadh.transfer

import androidx.room.withTransaction

import com.elyedali.daftarustadh.data.ClassEntity
import com.elyedali.daftarustadh.data.DaftarDatabase
import com.elyedali.daftarustadh.data.GradeEntity
import com.elyedali.daftarustadh.data.SubjectRecordEntity
import com.elyedali.daftarustadh.data.TestsMode

/** نتيجة فحص سجل أستاذ قبل رفعه عند الإدارة. */
sealed class RecordCheck {
    /** القسم غير موجود عندك: السجل من مؤسسة أو قسم أو سنة أخرى. */
    data class WrongClass(val file: RecordFile) : RecordCheck()
    /** القسم موجود عندك لكن ليس في وضع الإدارة. */
    data class NotManaged(val file: RecordFile) : RecordCheck()
    data class Ready(
        val file: RecordFile,
        val schoolClass: ClassEntity,
        val matched: Int,
        val unknownStudents: List<String>,   // في السجل وليسوا في القسم عندك
        val missingStudents: List<String>,   // في القسم عندك وليسوا في السجل
        val alreadyUploaded: SubjectRecordEntity?,
        val hasGrades: Boolean,
        /** طالب السجل ← طالب القسم عندك (بالرقم الخفي، وإلا برقم النداء). */
        val mapping: Map<String, String> = emptyMap(),
        /** عدد الطلاب الذين طوبقوا برقم النداء لأن رقمهم الخفي تغيّر (طالب أُعيد تسجيله). */
        val byRoll: Int = 0,
        /** القسم نفسه عرفناه باسمه (المؤسسة والسنة والقسم) لأن رمزه تغيّر (أُعيد إنشاؤه أو أُعيد تثبيت التطبيق). */
        val classByName: Boolean = false,
        /** السجل أقدم من سجل هذه المادة الذي رُفع من قبل (أُرسل قبله): رفعه يُرجع نقاطًا قديمة. */
        val older: Boolean = false,
        /** آخر فصل في السجل (الفصل الذي يخصه). */
        val term: Int = 1,
        /** سجل من الوضع الحر: عدد التلاميذ مطابق، فطوبقوا حسب ترتيبهم في القائمة دون أرقام النداء أو الأسماء. */
        val byOrder: Boolean = false,
        /** اسم المؤسسة في السجل لا يطابق مؤسستك (أستاذ في العمل الحر كتب اسمها بنفسه): القسم عُرف بمستواه ورقمه وسنته فقط. */
        val otherSchool: Boolean = false,
        /** طلاب طوبقوا برقم النداء أو بالترتيب واسمهم في السجل يختلف عن اسمهم عندك («3. أحمد ← محمد»): تُعرض قبل الرفع. */
        val nameDiffs: List<String> = emptyList()
    ) : RecordCheck()
}

class RecordImporter(private val db: DaftarDatabase) {

    /**
     * نفس التلميذ رغم اختلاف الكتابة: الحركات والهمزات والمسافات و«ولد/بنت/منت» لا تهم،
     * ويكفي تطابق الاسمين الأولين («محمد أحمد» = «محمد ولد أحمد سالم»، و«محمد ولد أحمد» ≠ «محمد ولد سالم»).
     */
    private fun nameWords(t: String): List<String> {
        val links = setOf("ولد", "بنت", "منت", "ابن", "بن", "ould", "mint", "ben")
        return t.lowercase().replace(Regex("[\\u064B-\\u0652\\u0670\\u0640]"), "")
            .replace(Regex("[أإآ]"), "ا").replace('ة', 'ه').replace('ى', 'ي')
            .replace(Regex("[^\\p{L}\\p{N}]+"), " ").trim().replace(Regex("(^|\\s)عبد\\s+"), "$1عبد")
            .split(" ").filter { it.isNotBlank() && it !in links }
    }

    private fun sameStudentName(a: String, b: String): Boolean {
        val links = setOf("ولد", "بنت", "منت", "ابن", "بن", "ould", "mint", "ben")
        fun w(t: String) = t.lowercase().replace(Regex("[\\u064B-\\u0652\\u0670\\u0640]"), "")
            .replace(Regex("[أإآ]"), "ا").replace('ة', 'ه').replace('ى', 'ي')
            .replace(Regex("[^\\p{L}\\p{N}]+"), " ").trim().replace(Regex("(^|\\s)عبد\\s+"), "$1عبد")
            .split(" ").filter { it.isNotBlank() && it !in links }
        val x = w(a); val y = w(b)
        if (x.isEmpty() || y.isEmpty()) return false
        return x == y || (x.size >= 2 && y.size >= 2 && x.take(2) == y.take(2))
    }

    // اسم المؤسسة كما يكتبه الناس: «اعدادية» = «إعدادية»، والحركات والمسافات لا تهم
    private fun norm(t: String) = t.trim().lowercase().replace(Regex("[\\u064B-\\u0652\\u0670\\u0640]"), "")
        .replace(Regex("[أإآ]"), "ا").replace('ة', 'ه').replace('ى', 'ي').replace(Regex("\\s+"), " ")

    suspend fun check(file: RecordFile): RecordCheck {
        val byId = db.classDao().getById(file.classId)
        // التحقق: بصمة القسم تتضمن المؤسسة والسنة والمستوى والرقم؛ ويُتحقق منها صراحةً أيضًا
        val idOk = byId != null && byId.institutionId == file.institutionId && byId.schoolYear == file.schoolYear &&
            byId.levelCode == file.levelCode && byId.number == file.number
        var classByName = false
        var otherSchool = false
        val c: ClassEntity = if (idOk) byId!! else {
            // رمز القسم لا يوافق (أُعيد إنشاء القسم أو أُعيد تثبيت تطبيق الإدارة بعد إرسال الملفات للأساتذة):
            // يُعرف القسم باسمه في مؤسستك: نفس اسم المؤسسة والسنة والمستوى والرقم، ثم يُطابق الطلاب بأرقام النداء
            val own = db.institutionDao().getOwn() ?: return RecordCheck.WrongClass(file)
            // المؤسسة نفسها: نفس رمزها في لائحة المدارس، أو نفس الاسم والولاية (سجل الوضع الحر)
            val sameList = own.schoolListId != null && own.schoolListId == file.schoolListId
            val sameName = norm(own.schoolName) == norm(file.schoolName) && norm(own.wilaya) == norm(file.wilaya)
            // قسم من مؤسسة أخرى لها إدارتها (وصل الأستاذَ في ملف منها) واسمها غير اسم مؤسستك: ليس من أقسامك أبدًا.
            // (الاسم نفسه برمز آخر = إدارتك أعادت تثبيت تطبيقها: يُقبل)
            if (file.fromAdmin && !sameList && !sameName) return RecordCheck.WrongClass(file)
            val slot = db.classDao().findSlot(own.id, file.schoolYear, file.levelCode, file.number)
                ?: return RecordCheck.WrongClass(file)
            classByName = true
            // مؤسسة باسم آخر (كتبه الأستاذ بنفسه في العمل الحر): لا يُرفض، بل يُرفع بعد تأكيد الإدارة
            otherSchool = !sameList && !sameName
            slot
        }
        if (!classByName) {
            val owner = db.institutionDao().getById(c.institutionId)
            if (owner == null ||
                (owner.schoolListId != null && file.schoolListId != null && owner.schoolListId != file.schoolListId)
            ) return RecordCheck.WrongClass(file)
        }
        if (!c.managed) return RecordCheck.NotManaged(file)

        val students = db.studentDao().listByClass(c.id)
        val ids = students.map { it.id }.toSet()
        // المطابقة: بالرقم الخفي أولًا؛ ومن بقي يُطابق برقم النداء (ثابت طوال السنة) إن كان ذلك الرقم لم يُطابق بعد
        val mapping = HashMap<String, String>()
        file.students.filter { it.id in ids }.forEach { mapping[it.id] = it.id }
        val usedTargets = mapping.values.toMutableSet()
        fun sameName(fs: RecordStudent, st: com.elyedali.daftarustadh.data.StudentEntity) =
            sameStudentName(fs.name, st.nameAr) || sameStudentName(fs.name, st.nameFr)
        // اختلاف كبير: لا كلمة مشتركة بين الاسمين. سجل بلا أسماء (الأستاذ رصد على أرقام النداء فقط) لا يُعدّ اختلافًا
        fun bigDiff(fs: RecordStudent, st: com.elyedali.daftarustadh.data.StudentEntity) =
            fs.name.isNotBlank() && (st.nameAr.isNotBlank() || st.nameFr.isNotBlank()) && !sameName(fs, st) &&
                nameWords(fs.name).none { it in nameWords(st.nameAr) || it in nameWords(st.nameFr) }
        val byRollNumber = students.filter { it.id !in usedTargets }.associateBy { it.rollNumber }
        var byRoll = 0
        val nameDiffs = ArrayList<String>()
        fun note(fs: RecordStudent, st: com.elyedali.daftarustadh.data.StudentEntity) {
            if (bigDiff(fs, st)) nameDiffs += "${st.rollNumber}. ${fs.name} ← ${st.nameAr.ifBlank { st.nameFr }}"
        }
        // ثم برقم النداء (هو الأساس في الإعدادية والثانوية)
        file.students.filter { it.id !in mapping && it.roll > 0 }.forEach { fs ->
            val target = byRollNumber[fs.roll]
            // القسم عُرف برمزه (أرسلته الإدارة): طالب لا يُعرف برقمه الخفي حذفته الإدارة غالبًا،
            // فلا تُكتب نقاطه على طالب آخر أخذ رقم ندائه إلا إن كان الاسم نفسه (طالب أُعيد إدخاله).
            // العمل الحر: يُطابق برقم النداء، والاسم المختلف اختلافًا كبيرًا يُعرض على الإدارة قبل الرفع
            if (target != null && target.id !in usedTargets && (classByName || fs.name.isBlank() || sameName(fs, target))) {
                mapping[fs.id] = target.id; usedTargets += target.id; byRoll++; note(fs, target)
            }
        }
        // من بقي (رقم نداء غير موجود عندك): بالاسم إن طابق طالبًا واحدًا لم يُطابق بعد
        file.students.filter { it.id !in mapping && it.name.isNotBlank() }.forEach { fs ->
            val hits = students.filter { it.id !in usedTargets && sameName(fs, it) }
            if (hits.size == 1) { mapping[fs.id] = hits[0].id; usedTargets += hits[0].id }
        }
        // الوضع الحر (القسم عُرف باسمه): إن كان عدد التلاميذ مطابقًا يُطابقون حسب ترتيبهم في القائمة،
        // ولا يهم اختلاف أرقام النداء أو الأسماء
        var byOrder = false
        // لا تُستعمل إلا إذا لم يُطابق أي تلميذ برقمه الخفي ولا برقم النداء: المطابقة الجزئية برقم النداء أدق،
        // والمطابقة بالترتيب فوقها قد تُزيح نقاط التلاميذ إن اختلف ترتيب القائمتين
        if (classByName && file.students.isNotEmpty() && file.students.size == students.size && mapping.isEmpty()) {
            mapping.clear(); usedTargets.clear(); byRoll = 0; nameDiffs.clear()
            file.students.sortedBy { it.roll }.zip(students.sortedBy { it.rollNumber }).forEach { (fs, st) ->
                mapping[fs.id] = st.id; usedTargets += st.id; note(fs, st)
            }
            byOrder = true
        }
        // «أقدم» داخل الفصل نفسه فقط: تصحيح الفصل الأول بعد إرسال الفصل الثاني لا يجعل سجل الفصل الثاني قديمًا
        val lastSent = db.appMetaDao().get(exportedKey(c.id, file.subjectCode, termOf(file)))?.toLongOrNull() ?: 0L
        return RecordCheck.Ready(
            older = file.exportedAt > 0 && file.exportedAt < lastSent,
            term = termOf(file),
            file = file,
            schoolClass = c,
            matched = mapping.size,
            unknownStudents = file.students.filter { it.id !in mapping }.map { "${it.roll}. ${it.name}" },
            missingStudents = students.filter { it.id !in usedTargets }.sortedBy { it.rollNumber }
                .map { "${it.rollNumber}. ${it.nameAr.ifBlank { it.nameFr }}" },
            alreadyUploaded = db.gradeDao().getRecord(c.id, file.subjectCode),
            hasGrades = db.gradeDao().countGrades(c.id, file.subjectCode) > 0,
            mapping = mapping,
            byRoll = byRoll,
            classByName = classByName,
            byOrder = byOrder,
            otherSchool = otherSchool,
            nameDiffs = nameDiffs
        )
    }

    private fun exportedKey(classId: String, subject: String, term: Int) = "record_exported|$classId|$subject|$term"

    /** الإدارة اختارت طريقة حساب الفروض بنفسها لهذه المادة: لا يغيّرها سجل يصل بعد ذلك من الأستاذ. */
    fun adminModeKey(classId: String, subject: String) = "mode_admin|$classId|$subject"
    private fun recordTimesKey(classId: String, subject: String) = "record_times|$classId|$subject"

    /**
     * فصل السجل: الفصل الذي اختاره الأستاذ عند الرفع إن عُرف، وإلا آخر فصل وصلت امتحاناته في السجل.
     * (سجل فصل لم تُرصد امتحاناته بعد كان يُعدّ من الفصل السابق، فلا تحلّ اختباراته الجديدة محلّ القديمة.)
     */
    fun termOf(file: RecordFile): Int = if (file.term in 1..3) file.term else
        (3 downTo 1).firstOrNull { t -> file.students.any { it.grades.containsKey(com.elyedali.daftarustadh.data.GradeSlot.exam(t)) } } ?: 1

    /**
     * يرفع نتائج المادة. السجل يخص فصله فقط:
     * - سجل الفصل الأول: امتحان الفصل الأول.
     * - سجل الفصل الثاني: امتحان الفصل الثاني.
     * - السجل الأخير: امتحان الفصل الثالث والاختبارات.
     * خانات الفصول السابقة في السجل لا تُكتب إلا إذا كانت فارغة عند الإدارة، فلا يُمسّ ما صحّحته الإدارة
     * (مثل الغائب بتبرير من 0 إلى 10) حين يصل سجل الفصل الموالي.
     */
    suspend fun apply(ready: RecordCheck.Ready) = db.withTransaction { applyNow(ready) }

    /** كل الرفع في معاملة واحدة: إن توقف التطبيق في منتصفه لا يبقى سجل نصف مرفوع. */
    private suspend fun applyNow(ready: RecordCheck.Ready) {
        val gradeDao = db.gradeDao()
        val c = ready.schoolClass
        val file = ready.file
        val ids = db.studentDao().listByClass(c.id).map { it.id }.toSet()
        val now = System.currentTimeMillis()
        // طالب السجل ← طالب القسم (المطابقة التي عُرضت قبل الرفع)
        val target: (String) -> String? = { fid -> (ready.mapping[fid] ?: fid).takeIf { it in ids } }
        val term = termOf(file)
        val S = com.elyedali.daftarustadh.data.GradeSlot
        // خانات هذا الفصل التي يحلّ فيها السجل محلّ السابق: امتحانه واختباراته (كلها في الفصل الأخير)
        // الإعفاء من المادة (للسنة كلها): يحمله كل سجل كما هو عند الأستاذ الآن
        fun owns(slot: String) = slot == S.EXEMPT || slot == S.exam(term) ||
            (S.isTest(slot) && (term >= 3 || S.testTerm(slot) == term))
        val existing = gradeDao.listSubject(c.id, file.subjectCode).groupBy { it.studentId }
            .mapValues { e -> e.value.associateBy { it.slot } }
        // نقطة صحّحتها الإدارة بيدها بعد رفع السجل السابق (مثل الغائب بتبرير من 0 إلى 10):
        // لا يمحوها سجل يصل بعد ذلك من الأستاذ، حتى لو أعاد إرسال سجل الفصل نفسه
        // (السجل السابق من أستاذ؛ أما الإدخال اليدوي في الإدارة فيحلّ محله سجل الأستاذ حين يصل)
        val prevReceived = gradeDao.getRecord(c.id, file.subjectCode)?.takeIf { it.teacherName.isNotBlank() }?.receivedAt
        // أوقات كل السجلات التي رُفعت لهذه المادة في هذا القسم: النقطة التي كتبها سجل أستاذ تحمل وقت رفعه بالضبط،
        // وما عداها كتبته الإدارة بيدها. (المقارنة بآخر سجل وحده كانت تُرجع تصحيح الإدارة لاختبار الفصل الأول
        // إلى 0 حين يصل السجل الأخير الذي يحمل كل الاختبارات، لأن سجل الفصل الثاني وصل بعد التصحيح.)
        val timesKey = recordTimesKey(c.id, file.subjectCode)
        val times = db.appMetaDao().get(timesKey).orEmpty().split(',').mapNotNull { it.toLongOrNull() }.toSet()
        val tracked = times.minOrNull()
        fun editedByAdmin(g: GradeEntity?) = g != null && prevReceived != null &&
            (if (tracked != null && g.updatedAt >= tracked) g.updatedAt !in times else g.updatedAt > prevReceived)
        // فصل الخانة (امتحان E1..E3 أو اختبار T1.2...)
        fun slotTerm(slot: String): Int? = (1..3).firstOrNull { S.exam(it) == slot } ?: S.testTerm(slot)
        // آخر سجل وصل لكل فصل: سجلٌ أحدثُ منه يحمل حالة خانات ذلك الفصل كما هي عند الأستاذ الآن،
        // فتعديلُه نقطةً من فصل سابق يصل مع سجل الفصل الحالي (كان يضيع بصمت حتى يعيد سجل ذلك الفصل)
        val lastByTerm = (1..3).associateWith { k -> db.appMetaDao().get(exportedKey(c.id, file.subjectCode, k))?.toLongOrNull() ?: 0L }
        fun newerThanTerm(slot: String) = file.exportedAt > 0 && slotTerm(slot)?.let { k -> k < term && file.exportedAt > (lastByTerm[k] ?: 0L) } == true
        // فصول فيها اختبارات في السجل (لأي تلميذ): سجل لا يحمل أي اختبار من فصلٍ ما (أستاذ غيّر هاتفه وأعاد كتابة
        // الامتحانات فقط) لا يمحو اختبارات ذلك الفصل عند الإدارة. وسجل فارغ تمامًا لا يمحو شيئًا
        val termsWithTests = file.students.flatMap { it.grades.keys }.filter { S.isTest(it) }.mapNotNull { S.testTerm(it) }.toSet()
        val emptyFile = file.students.all { it.grades.isEmpty() }
        file.students.forEach { s ->
            val sid = target(s.id) ?: return@forEach
            val mine = existing[sid].orEmpty()
            // خانات هذا الفصل: تحلّ محلّ السابق (وتُفرَّغ إن لم تكن في السجل)
            // اختبار فصل سابق غاب من السجل الأخير يُمسح فقط إن كان السجل يحمل للتلميذ شيئًا من ذلك الفصل
            // (أستاذ غيّر هاتفه ولم يبق عنده إلا الفصل الأخير: لا تُمحى اختبارات الفصل الأول بصمت)
            val fileTerms = s.grades.keys.mapNotNull { slotTerm(it) }.toSet()
            fun mayClear(slot: String) = !emptyFile && (!S.isTest(slot) || S.testTerm(slot) in termsWithTests) &&
                (slotTerm(slot)?.let { k -> k >= term || k in fileTerms } ?: true)
            (mine.keys + S.exam(term)).filter { owns(it) && it !in s.grades && !editedByAdmin(mine[it]) && mayClear(it) }
                .forEach { slot -> gradeDao.clear(sid, file.subjectCode, slot) }
            // خانة فصل سابق مسحها الأستاذ بعد إرسال سجل ذلك الفصل: تُمسح أيضًا إن كان السجل أحدث منه
            // ويحمل للتلميذ نقاطًا أخرى من ذلك الفصل (فغيابها مسحٌ مقصود لا هاتف جديد)
            mine.keys.filter { !owns(it) && it !in s.grades && slotTerm(it)?.let { k -> k < term && k in fileTerms } == true &&
                newerThanTerm(it) && !editedByAdmin(mine[it]) }
                .forEach { slot -> gradeDao.clear(sid, file.subjectCode, slot) }
            s.grades.forEach { (slot, v) ->
                val old = mine[slot]
                // غائب برّرته الإدارة (بمبرر) ثم حضر امتحان استدراك: النقطة الحقيقية (بلا علامة غياب) تحلّ محل التبرير
                val makeUp = owns(slot) && old?.mark == com.elyedali.daftarustadh.data.GradeMark.JUSTIFIED && s.marks[slot] == null
                // خانة فصل سابق: تُحدَّث إن كان السجل أحدث من آخر سجل لذلك الفصل واختلفت القيمة، ولم تصحّحها الإدارة
                // (ولا تُمسح خانة فصل سابق غابت من السجل: قد يكون الأستاذ غيّر هاتفه ولم يبق عنده إلا الفصل الحالي)
                val earlierUpdate = !owns(slot) && old != null && newerThanTerm(slot) && !editedByAdmin(old) &&
                    (old.value != v || old.mark != s.marks[slot])
                if ((owns(slot) && !editedByAdmin(old)) || old == null || makeUp || earlierUpdate)
                    gradeDao.save(GradeEntity(sid, c.id, file.subjectCode, slot, v, now, s.marks[slot]))
            }
        }
        // وقت هذا الرفع (آخر 60 رفعًا تكفي لسنة دراسية)
        db.appMetaDao().put(com.elyedali.daftarustadh.data.AppMetaEntity(timesKey, (times.sorted() + now).takeLast(60).joinToString(",")))
        if (file.exportedAt > 0) {
            // هذا الفصل وكل فصل سابق: السجل يحمل حالتها عند تصديره، فسجلٌ أقدم منه لأي منها يُعدّ قديمًا
            (1..term).forEach { k ->
                val key = exportedKey(c.id, file.subjectCode, k)
                val prev = db.appMetaDao().get(key)?.toLongOrNull() ?: 0L
                if (file.exportedAt > prev) db.appMetaDao().put(com.elyedali.daftarustadh.data.AppMetaEntity(key, file.exportedAt.toString()))
            }
        }
        val adminMode = db.appMetaDao().get(adminModeKey(c.id, file.subjectCode))?.takeIf { it.isNotBlank() }
        gradeDao.saveRecord(
            SubjectRecordEntity(
                classId = c.id,
                subjectCode = file.subjectCode,
                teacherName = file.teacherName,
                testsMode = adminMode ?: file.testsMode.ifBlank { TestsMode.AVERAGE },
                receivedAt = now
            )
        )
    }
}
