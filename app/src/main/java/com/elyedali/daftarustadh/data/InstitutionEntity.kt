package com.elyedali.daftarustadh.data

import androidx.room.ColumnInfo
import androidx.room.Entity
import androidx.room.PrimaryKey

/**
 * المؤسسة التي تسجّلها الإدارة.
 * id هو «بصمة المؤسسة»: يُنشأ مرة واحدة عند التسجيل ولا يتغيّر، وينتقل مع ملفات الأقسام.
 * schoolListId موجود فقط إذا اختيرت المؤسسة من اللائحة، ويكون فارغًا إذا كُتب اسمها يدويًا.
 */
@Entity(tableName = "institution")
data class InstitutionEntity(
    @PrimaryKey val id: String,
    val wilaya: String,
    val schoolName: String,
    val schoolListId: String?,
    val stage: String,      // college | lycee | both
    val schoolYear: String,
    val createdAt: Long,
    /** true = المؤسسة التي سجّلها المستخدم بنفسه؛ false = مؤسسة وصلت مع ملف قسم. */
    @ColumnInfo(defaultValue = "1") val isOwn: Boolean = true,
    /** اسم المؤسسة بالفرنسية كما تكتبه الإدارة (لائحة الوزارة عربية فقط)؛ فارغ = الاسم العربي. */
    @ColumnInfo(defaultValue = "") val nameFr: String = ""
) {
    /** الاسم في الواجهة الفرنسية والكتابات الفرنسية (الكشوف، الوثائق): الفرنسي إن كُتب، وإلا العربي. */
    val frName: String get() = nameFr.trim().ifBlank { schoolName }
    fun displayName(fr: Boolean): String = if (fr) frName else schoolName
}

object Stage {
    const val COLLEGE = "college"
    const val LYCEE = "lycee"
    const val BOTH = "both"
}
