#!/bin/sh
# Build a real, signed Android APK without Gradle.
set -e
cd "$(dirname "$0")"

SDK_JAR="${SDK_JAR:-$(cd .. && pwd)/android.jar}"
OUT="${OUT:-out}"
KS="${KS:-$HOME/.khoroch-keystore.jks}"
STOREPASS="expense123"

rm -rf gen obj dex "$OUT" sources.txt
mkdir -p gen obj dex "$OUT"

echo "[1/5] aapt: resources + R.java"
aapt package -f -m -J gen -M AndroidManifest.xml -S res -I "$SDK_JAR"

echo "[2/5] javac: compiling java"
find src gen -name "*.java" > sources.txt
javac -source 8 -target 8 -nowarn \
      -bootclasspath "$SDK_JAR" -classpath "$SDK_JAR" \
      -d obj @sources.txt 2>&1 | grep -v "^warning:" || true
[ -f obj/com/antigem/expense/MainActivity.class ] || { echo "compile failed"; exit 1; }

echo "[3/5] d8: dexing"
d8 --release --lib "$SDK_JAR" --output dex $(find obj -name "*.class")

echo "[4/5] aapt: packaging apk"
ABS_OUT=$(cd "$OUT" && pwd)
aapt package -f -M AndroidManifest.xml -S res -A assets -I "$SDK_JAR" -F "$ABS_OUT/base.apk"
(cd dex && aapt add "$ABS_OUT/base.apk" classes.dex)

echo "[5/5] apksigner: signing"
if [ ! -f "$KS" ]; then
  keytool -genkeypair -keystore "$KS" -alias app -keyalg RSA -keysize 2048 \
          -validity 10000 -storepass "$STOREPASS" -keypass "$STOREPASS" \
          -dname "CN=Expense Tracker, O=AntiGem, C=BD" >/dev/null 2>&1
fi
apksigner sign --ks "$KS" --ks-pass "pass:$STOREPASS" --key-pass "pass:$STOREPASS" \
          --out "$OUT/ExpenseTracker.apk" "$OUT/base.apk"

echo "--- verify ---"
apksigner verify --print-certs "$OUT/ExpenseTracker.apk" | head -6
ls -lh "$OUT/ExpenseTracker.apk"
echo "BUILD_OK"
