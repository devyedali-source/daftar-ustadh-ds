package com.elyedali.daftarustadh.transfer

import com.elyedali.daftarustadh.data.GradeEntity
import com.elyedali.daftarustadh.data.GradeSlot
import com.elyedali.daftarustadh.data.StudentEntity
import org.json.JSONArray
import org.json.JSONObject
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.util.zip.GZIPInputStream
import java.util.zip.GZIPOutputStream

/** طالب كما في سجل الأستاذ: الرقم الخفي، ورقم النداء والاسم لعرض الفروق إن وُجدت. */
data class RecordStudent(
    val id: String, val roll: Int, val name: String, val grades: Map<String, Double>,
    val marks: Map<String, String> = emptyMap()   // علامات الغياب لكل خانة (AJ / AN)
)

/**
 * سجل نتائج مادة يرسله الأستاذ إلى المكلّف بالقسم (ملف ‎.dsq).
 * يحمل بصمة المؤسسة وبصمة القسم كما وصلتا في ملف القسم، فيُتحقق منهما عند الرفع.
 */
data class RecordFile(
    val institutionId: String,
    val wilaya: String,
    val schoolName: String,
    val schoolListId: String?,
    val classId: String,
    val schoolYear: String,
    val levelCode: String,
    val number: Int,
    val subjectCode: String,
    val subjectNameAr: String,
    val subjectNameFr: String,
    val teacherName: String,
    val testsMode: String,
    val students: List<RecordStudent>,
    val exportedAt: Long = 0L,  // وقت إرسال الأستاذ للسجل: عند تكرار نفس السجل يُؤخذ الأحدث
    /** الفصل الذي اختاره الأستاذ عند الرفع (ملف سجلات الأستاذ كلها)؛ 0 = غير معروف (يُستنتج من الامتحانات). */
    val term: Int = 0,
    /** القسم وصل الأستاذَ من إدارة مؤسسته (ملف أو حزمة)، لا عمل حر كتب هو اسم مؤسسته. */
    val fromAdmin: Boolean = false
) {
    val className: String get() = "$levelCode$number"
}

/** سجلات أستاذ لكل أقسامه وموادّه في ملف واحد (رفع نتائج فصل). */
data class RecordsBundle(
    val teacherName: String,
    val schoolName: String,
    val schoolYear: String,
    val term: Int,
    val records: List<RecordFile>
)

/** يقرأ أي ملف ‎.dsq: ملف قسم، أو سجل نتائج أستاذ، أو سجل غياب أستاذ. */
object TransferCodec {
    private const val FORMAT = "daftar-ustadh-ds"
    const val TYPE_RECORD = "teacher_record"
    const val TYPE_ABSENCE = "teacher_absence"
    const val TYPE_TIMETABLE = "teacher_timetable"
    const val TYPE_BUNDLE = "teacher_bundle"
    const val TYPE_RECORDS = "teacher_records"
    const val FORMAT_NAME = FORMAT

    private fun gzip(json: JSONObject): ByteArray {
        val out = ByteArrayOutputStream()
        GZIPOutputStream(out).use { it.write(json.toString().toByteArray(Charsets.UTF_8)) }
        return out.toByteArray()
    }

    /** يرجع ClassFile أو RecordFile أو AbsenceFile، أو يرمي InvalidClassFileException. */
    fun decodeAny(bytes: ByteArray): Any {
        val json = try {
            JSONObject(GZIPInputStream(ByteArrayInputStream(bytes)).use { it.readBytes() }.toString(Charsets.UTF_8))
        } catch (e: Exception) {
            throw InvalidClassFileException()
        }
        if (json.optString("format") != FORMAT) throw InvalidClassFileException()
        return when (json.optString("type")) {
            TYPE_RECORD -> decodeRecord(json)
            TYPE_RECORDS -> decodeRecords(json)
            TYPE_ABSENCE -> AbsenceFile.fromJson(json)
            TYPE_TIMETABLE -> TimetableFile.fromJson(json)
            TYPE_BUNDLE -> TeacherBundle.fromJson(json)
            AdminFullFile.TYPE -> AdminFullFile(json)
            else -> ClassFileCodec.decode(bytes)
        }
    }

    fun encodeAbsence(a: AbsenceFile): ByteArray = gzip(a.toJson(FORMAT, TYPE_ABSENCE))

    fun encodeTimetable(t: TimetableFile): ByteArray = gzip(t.toJson(FORMAT, TYPE_TIMETABLE))

    fun encodeBundle(b: TeacherBundle): ByteArray = gzip(b.toJson(FORMAT, TYPE_BUNDLE))

    fun encodeRecord(r: RecordFile): ByteArray = gzip(recordJson(r, System.currentTimeMillis()))

    /**
     * كل سجلات الأستاذ (كل أقسامه وموادّه) في ملف واحد: يرسله مرة واحدة، وتُرفع نتائجه كلها عند الإدارة دفعة واحدة.
     * كل سجل داخله يحمل وقت إرسال الملف نفسه.
     */
    fun encodeRecords(b: RecordsBundle): ByteArray {
        val now = System.currentTimeMillis()
        return gzip(JSONObject()
            .put("format", FORMAT).put("version", 1).put("type", TYPE_RECORDS)
            .put("exportedAt", now)
            .put("teacherName", b.teacherName).put("schoolName", b.schoolName).put("schoolYear", b.schoolYear).put("term", b.term)
            .put("records", JSONArray().apply { b.records.forEach { put(recordJson(it, now)) } }))
    }

    private fun recordJson(r: RecordFile, exportedAt: Long): JSONObject =
        JSONObject()
            .put("format", FORMAT).put("version", 1).put("type", TYPE_RECORD)
            .put("exportedAt", exportedAt)
            .put("institution", JSONObject()
                .put("id", r.institutionId).put("wilaya", r.wilaya).put("schoolName", r.schoolName)
                .put("schoolListId", r.schoolListId ?: JSONObject.NULL)
                .put("fromAdmin", r.fromAdmin))
            .put("class", JSONObject()
                .put("id", r.classId).put("schoolYear", r.schoolYear)
                .put("levelCode", r.levelCode).put("number", r.number))
            .put("subject", JSONObject()
                .put("code", r.subjectCode).put("nameAr", r.subjectNameAr).put("nameFr", r.subjectNameFr))
            .put("teacherName", r.teacherName)
            .put("testsMode", r.testsMode)
            .put("students", JSONArray().apply {
                r.students.forEach { s ->
                    val g = JSONObject()
                    s.grades.forEach { (slot, v) -> g.put(slot, v) }
                    val mk = JSONObject()
                    s.marks.forEach { (slot, m) -> mk.put(slot, m) }
                    put(JSONObject().put("id", s.id).put("roll", s.roll).put("name", s.name).put("grades", g).put("marks", mk))
                }
            })

    private fun decodeRecords(json: JSONObject): RecordsBundle {
        val arr = try { json.getJSONArray("records") } catch (e: Exception) { throw InvalidClassFileException() }
        val term = json.optInt("term", 0).takeIf { it in 1..3 } ?: 0
        // كل سجل يحمل الفصل الذي اختاره الأستاذ عند الرفع
        val records = (0 until arr.length()).map { decodeRecord(arr.getJSONObject(it)).copy(term = term) }
        if (records.isEmpty()) throw InvalidClassFileException()
        return RecordsBundle(json.optString("teacherName"), json.optString("schoolName"), json.optString("schoolYear"),
            if (term == 0) 1 else term, records)
    }

    private fun decodeRecord(json: JSONObject): RecordFile {
        try {
            val i = json.getJSONObject("institution")
            val c = json.getJSONObject("class")
            val sub = json.getJSONObject("subject")
            val arr = json.getJSONArray("students")
            val students = (0 until arr.length()).map { k ->
                val s = arr.getJSONObject(k)
                val g = s.getJSONObject("grades")
                // تُقبل فقط النقاط الصحيحة (من 0 إلى 20) في خانات معروفة؛ ما سواها يُهمل فلا يُفسد المعدلات
                val raw = g.keys().asSequence().filter { GradeSlot.isKnown(it) }.toList()
                    .associateWith { g.optDouble(it, Double.NaN) }.filterValues { !it.isNaN() && it in 0.0..20.0 }
                val mk = s.optJSONObject("marks")
                val marks = if (mk == null) emptyMap() else raw.keys.filter { mk.has(it) }
                    .associateWith { mk.getString(it) }.filterValues { com.elyedali.daftarustadh.data.GradeMark.isValid(it) }
                // النقطة مقرّبة لرقمين؛ والغياب يأخذ قيمته الثابتة (بتبرير 10، بدون تبرير 0) مهما كُتب في الملف
                val grades = raw.mapValues { (slot, v) ->
                    marks[slot]?.let { com.elyedali.daftarustadh.data.GradeMark.valueOf(it) } ?: com.elyedali.daftarustadh.data.GradeMath.round2(v)
                }
                RecordStudent(s.getString("id"), s.optInt("roll"), s.optString("name"), grades, marks)
            }
            return RecordFile(
                institutionId = i.getString("id"),
                wilaya = i.getString("wilaya"),
                schoolName = i.getString("schoolName"),
                schoolListId = if (i.isNull("schoolListId")) null else i.getString("schoolListId"),
                classId = c.getString("id"),
                schoolYear = c.getString("schoolYear"),
                levelCode = c.getString("levelCode"),
                number = c.getInt("number"),
                subjectCode = sub.getString("code"),
                subjectNameAr = sub.optString("nameAr"),
                subjectNameFr = sub.optString("nameFr"),
                teacherName = json.optString("teacherName"),
                testsMode = json.optString("testsMode"),
                exportedAt = json.optLong("exportedAt"),
                students = students,
                fromAdmin = i.optBoolean("fromAdmin", false)
            )
        } catch (e: Exception) {
            throw InvalidClassFileException()
        }
    }

    fun buildRecordStudents(students: List<StudentEntity>, grades: List<GradeEntity>): List<RecordStudent> {
        val by = grades.groupBy { it.studentId }
        return students.sortedBy { it.rollNumber }.map { s ->
            val mine = by[s.id].orEmpty()
            RecordStudent(s.id, s.rollNumber, s.nameAr.ifBlank { s.nameFr }, mine.associate { it.slot to it.value },
                mine.mapNotNull { g -> g.mark?.let { g.slot to it } }.toMap())
        }
    }

    /** اسم ملف سجلات الأستاذ كلها. */
    fun recordsFileName(b: RecordsBundle): String {
        val termAr = when (b.term) { 1 -> "الفصل الأول"; 2 -> "الفصل الثاني"; else -> "الفصل الثالث" }
        val raw = "سجلات نتائج الأستاذ ${b.teacherName} - $termAr - ${b.schoolName} - " +
            "Relevés de notes T${b.term} - ${b.schoolYear}"
        return raw.replace(Regex("""[\\/:*?"<>|\r\n\t]"""), " ").replace(Regex("\\s+"), " ").trim().take(150) + ".dsq"
    }

    /** اسم كامل بالعربية والفرنسية حتى يعرف المتلقي محتواه من الواتساب. */
    fun recordFileName(r: RecordFile): String {
        val raw = "سجل ${r.subjectNameAr} - القسم ${r.className} - الأستاذ ${r.teacherName} - " +
            "Relevé ${r.subjectNameFr} - ${r.className} - ${r.schoolYear}"
        return raw.replace(Regex("""[\\/:*?"<>|\r\n\t]"""), " ").replace(Regex("\\s+"), " ").trim().take(150) + ".dsq"
    }
}
