#!/bin/bash
# فحص الواجهات على أحجام هواتف وإعدادات مختلفة: لقطات كل شاشات التطبيقين في كل إعداد (out/<الإعداد>/<التطبيق>/).
set -x
run() {  # الاسم، العرض×الارتفاع، الكثافة، حجم الخط، اللغة
  name=$1; size=$2; dens=$3; font=$4; lang=$5
  adb shell wm size $size; adb shell wm density $dens
  adb shell settings put system font_scale $font
  sleep 3
  for app in teacher admin; do
    if [ $app = teacher ]; then FL=Teacher; CL=TutorialTeacher; PKG=com.elyedali.daftarustadh.teacher; else FL=Admin; CL=TutorialAdmin; PKG=com.elyedali.daftarustadh; fi
    adb shell run-as $PKG rm -rf files/store 2>/dev/null
    gradle connected${FL}DebugAndroidTest --no-daemon -PstoreShots -Pandroid.testInstrumentationRunnerArguments.lang=$lang \
      -Pandroid.testInstrumentationRunnerArguments.class=com.elyedali.daftarustadh.$CL \
      -Pandroid.injected.androidTest.leaveApksInstalledAfterRun=true > out/$name-$app.txt 2>&1 || echo FAILED >> out/$name-$app.txt
    mkdir -p out/$name/$app
    for f in $(adb shell run-as $PKG ls files/store | tr -d '\r' | grep png); do adb exec-out run-as $PKG cat files/store/$f > out/$name/$app/$f; done
  done
}
mkdir -p out
run 1-normal-ar      1080x1920 420 1.0 ar
run 2-normal-fr      1080x1920 420 1.0 fr
run 3-small-ar       720x1280  360 1.0 ar
run 4-font130-ar     1080x1920 420 1.3 ar
run 5-font200-fr     1080x1920 420 2.0 fr
run 6-display-big-ar 1080x1920 560 1.15 ar
run 7-tablet-fr      1600x2560 320 1.0 fr
adb shell wm size reset; adb shell wm density reset; adb shell settings put system font_scale 1.0
ls -R out | head -50
