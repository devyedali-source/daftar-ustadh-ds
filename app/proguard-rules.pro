# قواعد R8 لدفتر الأستاذ DS
# Room و ML Kit يجلبان قواعدهما تلقائيا؛ لا انعكاس (reflection) في شيفرة التطبيق.
-dontwarn org.slf4j.**

# «تحريراتي»: صفحة الورقة تستدعي Bridge.ready() من JavaScript
-keepclassmembers class * {
    @android.webkit.JavascriptInterface <methods>;
}
