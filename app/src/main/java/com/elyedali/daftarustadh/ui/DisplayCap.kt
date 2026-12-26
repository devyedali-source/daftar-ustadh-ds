package com.elyedali.daftarustadh.ui

import android.content.Context
import android.content.res.Configuration

/**
 * الواجهات ثابتة على كل الهواتف وإعداداتها (للنشاط كله: الصفحات والنوافذ المنبثقة والقوائم):
 * تكبير الخط في الهاتف يُحدّ بين 85% و110%، وتكبير «حجم العرض» أو شاشة ضيقة تُعامَل كعرض 360 على الأقل.
 */
object DisplayCap {
    const val MIN_WIDTH_DP = 360
    const val MAX_FONT = 1.1f
    const val MIN_FONT = 0.85f

    fun capped(src: Configuration): Configuration {
        val c = Configuration(src)
        c.fontScale = src.fontScale.coerceIn(MIN_FONT, MAX_FONT)
        val sw = src.smallestScreenWidthDp
        if (sw in 1 until MIN_WIDTH_DP && src.densityDpi > 0) {
            // لا يُصغَّر أكثر من الربع (هاتف صغير جدًا يبقى مقروءًا)
            val f = (sw.toFloat() / MIN_WIDTH_DP).coerceAtLeast(0.75f)
            val dpi = (src.densityDpi * f).toInt()
            c.densityDpi = dpi
            c.screenWidthDp = (src.screenWidthDp / f).toInt()
            c.screenHeightDp = (src.screenHeightDp / f).toInt()
            c.smallestScreenWidthDp = (sw / f).toInt()
        }
        return c
    }

    fun wrap(base: Context): Context {
        val cfg = base.resources.configuration
        val c = capped(cfg)
        return if (c.fontScale == cfg.fontScale && c.densityDpi == cfg.densityDpi) base else base.createConfigurationContext(c)
    }

    /** للاختبارات (نشاط عام): نفس الحدّ على موارد النشاط. */
    @Suppress("DEPRECATION")
    fun applyTo(context: Context) {
        val r = context.resources
        val c = capped(r.configuration)
        val dm = r.displayMetrics
        if (c.densityDpi != r.configuration.densityDpi) {
            dm.densityDpi = c.densityDpi; dm.density = c.densityDpi / 160f
        }
        dm.scaledDensity = dm.density * c.fontScale
        r.updateConfiguration(c, dm)
    }
}
