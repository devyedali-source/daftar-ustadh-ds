plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
    id("com.google.devtools.ksp")
    id("com.google.gms.google-services")
}

android {
    namespace = "com.elyedali.daftarustadh"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.elyedali.daftarustadh"
        minSdk = 24
        targetSdk = 36
        versionCode = 5
        versionName = "0.1.0"
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    // تطبيقان من مشروع واحد: «دفتر الإدارة DS» (وضع الإدارة) و«دفتر الأستاذ DS» (وضع الأستاذ)
    // الإدارة تحتفظ بالمعرّف القديم فتبقى بيانات النسخ المثبتة؛ والأستاذ تطبيق جديد يُثبَّت بجانبها.
    flavorDimensions += "role"
    productFlavors {
        create("admin") {
            dimension = "role"
            applicationId = "com.elyedali.daftarustadh"
            buildConfigField("String", "ROLE", "\"admin\"")
        }
        create("teacher") {
            dimension = "role"
            applicationId = "com.elyedali.daftarustadh.teacher"
            buildConfigField("String", "ROLE", "\"teacher\"")
        }
    }

    androidResources {
        generateLocaleConfig = false
    }

    // كتب تطبيق الأستاذ: حزمة لكل (مادة، مستوى) في bookpacks/، يختار الأستاذ ما يُنزَّل منها (BookPack).
    // نسخة التجربة (APK من GitHub) بلا كتب حتى يصغر تنزيلها (الإنترنت ضعيف)؛ الكتب تأتي من المتجر.
    val buildingAdmin = gradle.startParameter.taskNames.any { it.contains("Admin") }
    if (!buildingAdmin) assetPacks += rootProject.file("bookpacks")
        .listFiles { f -> f.isDirectory && File(f, "build.gradle.kts").exists() }.orEmpty()
        .map { ":" + it.name }.sorted()

    // R8: تصغير الشيفرة وحذف الموارد غير المستعملة (يُطبَّق على النسخة التي يبنيها GitHub)
    // مفتاح ثابت لنسخ التجربة: بصمته SHA-1 مسجلة في Firebase فيعمل الدخول بحساب Google في كل بناء
    signingConfigs {
        getByName("debug") {
            storeFile = file("debug.keystore")
            storePassword = "android"
            keyAlias = "androiddebugkey"
            keyPassword = "android"
        }
        // مفتاح الرفع إلى المتجر (كما في دفتر المعلم): يأتي من أسرار GitHub عند بناء نسخة المتجر فقط
        create("release") {
            val path = System.getenv("KEYSTORE_PATH")
            val pass = System.getenv("STORE_PASSWORD")
            if (path != null && file(path).exists() && !pass.isNullOrEmpty()) {
                storeFile = file(path)
                storePassword = pass
                keyAlias = System.getenv("KEY_ALIAS") ?: "upload"
                keyPassword = System.getenv("KEY_PASSWORD") ?: pass
            }
        }
    }

    buildTypes {
        debug {
            signingConfig = signingConfigs.getByName("debug")
            // نسخة التجربة لهواتف أندرويد الحقيقية فقط (أصغر حجمًا)؛ نسخة المتجر يقسّمها المتجر لكل هاتف تلقائيًا
            // لقطات المتجر على المحاكي (-PstoreShots): بلا تقليص وبكل المعماريات
            val storeShots = project.hasProperty("storeShots")
            if (!storeShots) ndk { abiFilters += listOf("arm64-v8a", "armeabi-v7a") }
            isMinifyEnabled = !storeShots
            isShrinkResources = !storeShots
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
        release {
            if (System.getenv("KEYSTORE_PATH") != null) signingConfig = signingConfigs.getByName("release")
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    buildFeatures {
        compose = true
        buildConfig = true
    }
}

dependencies {
    val composeBom = platform("androidx.compose:compose-bom:2024.10.01")
    implementation(composeBom)
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material:material-icons-core")
    implementation("androidx.compose.ui:ui-tooling-preview")
    debugImplementation("androidx.compose.ui:ui-tooling")

    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.activity:activity-compose:1.9.3")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")

    // قاعدة البيانات المحلية الخاصة بدفتر الأستاذ DS
    implementation("androidx.room:room-runtime:2.6.1")
    implementation("androidx.room:room-ktx:2.6.1")
    ksp("androidx.room:room-compiler:2.6.1")

    // تنزيل حزمة الكتب من المتجر ومتابعة تقدّمها (تطبيق الأستاذ)
    implementation("com.google.android.play:asset-delivery:2.2.2")
    // تنبيه التحديث من متجر Google Play (كما في دفتر المعلم)
    implementation("com.google.android.play:app-update:2.1.0")
    implementation("com.google.android.play:app-update-ktx:2.1.0")
    // مزامنة Drive الدورية في الخلفية كل 6 ساعات (كما في دفتر المعلم)
    implementation("androidx.work:work-runtime-ktx:2.9.1")

    // تدوير صور الطلاب حسب اتجاه الكاميرا
    implementation("androidx.exifinterface:exifinterface:1.3.7")

    // الخادم: الدخول بحساب Google وقاعدة البيانات (مشروع Firebase خاص بـ DS)
    implementation(platform("com.google.firebase:firebase-bom:33.5.1"))
    implementation("com.google.firebase:firebase-auth")
    implementation("com.google.firebase:firebase-firestore")
    implementation("com.google.android.gms:play-services-auth:21.2.0")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-play-services:1.8.1")

    // أمثلة الكشوف (اختبار على المحاكي فقط، لا يدخل في التطبيق)
    androidTestImplementation("androidx.test.ext:junit:1.2.1")
    androidTestImplementation("androidx.test:runner:1.6.2")
    // لقطات المتجر من الشاشات الحقيقية (على المحاكي فقط)
    androidTestImplementation(composeBom)
    androidTestImplementation("androidx.compose.ui:ui-test-junit4")
    debugImplementation("androidx.compose.ui:ui-test-manifest")
}
