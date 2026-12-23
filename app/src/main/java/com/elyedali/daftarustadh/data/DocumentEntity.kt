package com.elyedali.daftarustadh.data

import androidx.room.ColumnInfo
import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Entity
import androidx.room.Index
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.PrimaryKey
import androidx.room.Query
import kotlinx.coroutines.flow.Flow

/**
 * «تحريراتي»: وثيقة يكتبها الأستاذ (امتحان، طلب، درس...) لمستوى دراسي، في البرنامج السنوي لذلك المستوى،
 * ويسحبها PDF بطابعه. levelCode = المستوى (1AS...)، وsubjectCode = مادة الامتحان إن وُجدت.
 * classId: للوثائق القديمة التي كُتبت داخل قسم (تبقى، وتظهر في مستوى ذلك القسم).
 */
@Entity(tableName = "document", indices = [Index(value = ["classId"])])
data class DocumentEntity(
    @PrimaryKey val id: String,
    val classId: String,
    val type: String,       // exam | request | lesson | other
    val title: String,
    val body: String,
    val updatedAt: Long,
    @ColumnInfo(defaultValue = "") val levelCode: String = "",
    @ColumnInfo(defaultValue = "") val subjectCode: String = "",
    /** رأس الورقة (JSON): المؤسسة، القسم، الأستاذ، التاريخ، المدة. */
    @ColumnInfo(defaultValue = "") val header: String = "",
    /** صور الورقة (JSON: المعرّف ← JPEG بـbase64)، ويشير إليها النص بـ [[img:المعرّف]]. */
    @ColumnInfo(defaultValue = "") val images: String = ""
)

object DocType {
    const val TEST = "test"         // اختبار
    const val EXAM = "exam"         // امتحان
    const val SERIES = "series"     // سلسلة تمارين
    const val LESSON = "lesson"     // درس
    // نوعان قديمان: يبقيان لعرض الوثائق التي كُتبت بهما، ولا يُختاران في وثيقة جديدة
    const val REQUEST = "request"
    const val OTHER = "other"
    val ALL = listOf(TEST, EXAM, SERIES, LESSON)
    // تحريرات الإدارة (منشوراتها)، يوقعها المدير
    const val ANNOUNCE = "announce"       // إعلان
    const val CIRCULAR = "circular"       // منشور
    const val NOTE = "note"               // مذكرة مصلحة
    const val CONVOCATION = "convocation" // استدعاء
    const val MINUTES = "minutes"         // محضر
    const val LETTER = "letter"           // مراسلة
    val ADMIN_ALL = listOf(ANNOUNCE, CIRCULAR, NOTE, CONVOCATION, MINUTES, LETTER)
    /** مستوى وثائق الإدارة في جدول الوثائق (classId = المؤسسة). */
    const val ADMIN_LEVEL = "@admin"
    /** للاختبار والامتحان مدة في رأس الورقة. */
    fun timed(t: String) = t == TEST || t == EXAM
}

@Dao
interface DocumentDao {
    @Query("SELECT * FROM document WHERE classId = :classId ORDER BY updatedAt DESC")
    fun observeByClass(classId: String): Flow<List<DocumentEntity>>

    /** تحريرات الأستاذ لمستوى، الأحدث أولًا. */
    @Query("SELECT * FROM document WHERE levelCode = :level ORDER BY updatedAt DESC")
    fun observeByLevel(level: String): Flow<List<DocumentEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun save(d: DocumentEntity)

    @Delete
    suspend fun delete(d: DocumentEntity)

    /** عند حذف قسم: وثائقه تبقى للأستاذ في مستواه (تحريراته لا تُحذف مع القسم). */
    @Query("UPDATE document SET classId = '' WHERE classId = :classId")
    suspend fun deleteByClass(classId: String)

    @Query("UPDATE document SET classId = :to WHERE classId = :from")
    suspend fun moveClass(from: String, to: String)
}
