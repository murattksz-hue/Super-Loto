#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
B=${BUILD_TOOLS:-"$ANDROID_HOME/build-tools/35.0.0"}
J=${ANDROID_JAR:-"$ANDROID_HOME/platforms/android-35/android.jar"}
: "${KEYSTORE:?KEYSTORE gerekli}" "${KS_PASS:?KS_PASS gerekli}"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
mkdir -p "$out/classes" dist
java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -source 8 -target 8 -bootclasspath "$J:$B/core-lambda-stubs.jar" -d "$out/classes" Main.java
"$B/d8" --min-api 26 --lib "$J" --output "$out" "$out"/classes/tr/superloto/pano/*.class
"$B/aapt" package -f -M AndroidManifest.xml -S res -A assets -I "$J" -F "$out/app.apk"
(cd "$out" && zip -q app.apk classes.dex)
"$B/zipalign" -f -p 4 "$out/app.apk" "$out/ready.apk"
"$B/apksigner" sign --ks "$KEYSTORE" --ks-pass env:KS_PASS --out dist/SuperLoto.apk "$out/ready.apk"
"$B/apksigner" verify --verbose dist/SuperLoto.apk
