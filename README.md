# খরচের হিসাব · Khoroch

**সহজ, সম্পূর্ণ অফলাইন খরচের হিসাব রাখার অ্যাপ** — বাংলা ইন্টারফেস, কোনো ইন্টারনেট লাগে না, কোনো পারমিশন চায় না।

[![Download APK](https://img.shields.io/badge/⬇_Download-Khoroch.apk-0f766e?style=for-the-badge)](https://github.com/mdm078/khoroch-tracker/releases/latest/download/Khoroch.apk)
[![Android](https://img.shields.io/badge/Android-5.0%2B-3ddc84?style=flat-square&logo=android&logoColor=white)](https://github.com/mdm078/khoroch-tracker/releases)
[![No permissions](https://img.shields.io/badge/permissions-0-0f766e?style=flat-square)](#-প্রাইভেসি)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

<img src="docs/icon.png" width="96" alt="Khoroch icon">

A tiny, fully offline expense tracker for Android with a Bangla UI.
Zero permissions, zero dependencies, no Gradle — the APK is built by hand with
`aapt` + `javac` + `d8` + `apksigner`.

---

## ✨ ফিচার

- 💰 **খরচ যোগ করুন** — টাকা, ক্যাটাগরি আর ছোট নোট দিয়ে
- 🗂️ **৬টি ক্যাটাগরি** — খাবার 🍚, যাতায়াত 🚌, বিল 💡, কেনাকাটা 🛍️, স্বাস্থ্য 💊, অন্যান্য 📦
- 📅 **মাস অনুযায়ী দেখা** — ‹ › দিয়ে আগের/পরের মাসে যাওয়া
- 📊 **খাতভিত্তিক চার্ট** — কোন খাতে কত খরচ হচ্ছে, এক নজরে
- 🧮 **মোট ও গড়** — মাসের মোট খরচ এবং প্রতি খরচের গড়
- 🗑️ **মুছে ফেলা** — ভুল হলে এক ট্যাপে (কনফার্মেশন সহ)
- 📴 **১০০% অফলাইন** — ডেটা ফোনের ভেতরেই (localStorage), কোথাও পাঠায় না
- 🔒 **শূন্য পারমিশন** — অ্যাপে `INTERNET` পারমিশনই নেই

## 📥 ইনস্টল

1. [Releases](../../releases) থেকে `Khoroch.apk` ডাউনলোড করুন
2. ফোনে "Unknown sources / অজানা সোর্স" থেকে ইনস্টল অনুমতি দিন
3. ইনস্টল → খুলুন → খরচ যোগ করা শুরু করুন

> Android 5.0 (API 21) এবং তার উপরের সব ভার্সনে চলে।

## 🛠️ নিজে বিল্ড করুন (Termux / Linux)

কোনো Android Studio বা Gradle লাগবে না — শুধু JDK আর কয়েকটা ছোট টুল:

```bash
pkg install openjdk-17 aapt d8 apksigner

# android.jar (API 35) নামান
curl -LO https://dl.google.com/android/repository/platform-35_r02.zip
unzip platform-35.zip -d platform35
cp platform35/android-35/android.jar .

cd app
SDK_JAR=$PWD/../android.jar ./build.sh
```

আউটপুট: `out/ExpenseTracker.apk` (সাইন করা, ইনস্টল করার জন্য প্রস্তুত)।

### বিল্ড ধাপে ধাপে

| ধাপ | টুল | কাজ |
|---|---|---|
| ১ | `aapt package -m` | `res/` কম্পাইল + `R.java` তৈরি |
| ২ | `javac` | Java সোর্স → `.class` |
| ৩ | `d8` | `.class` → `classes.dex` |
| ৪ | `aapt package -A assets` | dex + assets + resources একসাথে APK |
| ৫ | `apksigner` | রিলিজ 키 দিয়ে সাইন |

## 🧩 প্রজেক্ট স্ট্রাকচার

```
app/
├── AndroidManifest.xml        # অ্যাপ কনফিগ (কোনো পারমিশন নেই)
├── assets/index.html          # পুরো UI — HTML + CSS + JS, একটাই ফাইল
├── res/
│   ├── values/strings.xml     # অ্যাপের নাম
│   ├── values/styles.xml      # থিম (teal)
│   └── mipmap-*/ic_launcher.png
├── src/com/antigem/expense/
│   └── MainActivity.java      # WebView শেল + ব্যাক বাটন
├── tools/gen_icon.py          # আইকন জেনারেটর (কোনো লাইব্রেরি ছাড়া)
└── build.sh                   # Gradle-বিহীন বিল্ড স্ক্রিপ্ট
```

## 🔐 প্রাইভেসি

অ্যাপটি কোনো নেটওয়ার্ক অ্যাক্সেস চায় না (ম্যানিফেস্টে একটাও `uses-permission` নেই)।
সব খরচ আপনার ফোনের `localStorage`-এ থাকে। অ্যাপ আনইনস্টল করলে ডেটাও মুছে যায়।

## 📄 লাইসেন্স

[MIT](LICENSE)
