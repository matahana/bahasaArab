# Nabḍ: bungkus Android (APK) dari aplikasi web

Folder `www/` berisi aplikasi web yang sama dengan versi HTML/PWA. Folder `android/` adalah proyek Android hasil Capacitor 9 (minSdk 26, targetSdk 37; Google Play mensyaratkan targetSdk ≥ 36 sejak 31 Agustus 2026).

## Cara 1: build di laptop (Android Studio)
1. Pasang Node.js 24, JDK 21, dan Android Studio (Android SDK).
2. `npm ci`
3. `npm run apk:debug` → APK ada di `android/app/build/outputs/apk/debug/app-debug.apk`
4. Untuk Google Play: `npm run aab:release`, lalu tandatangani dengan keystore Anda (Android Studio → Build → Generate Signed Bundle).

## Cara 2: build otomatis di GitHub
Unggah folder ini ke repositori GitHub privat. Workflow `.github/workflows/android.yml` membangun APK debug dan menyimpannya sebagai artefak di tab Actions.

## Cara 3: tanpa kode (PWABuilder)
Pasang folder `www/` di hosting HTTPS (mis. GitHub Pages atau Netlify), lalu masukkan alamatnya di pwabuilder.com → Android → unduh paket.

## Catatan distribusi di Indonesia
Sejak 30 September 2026, perangkat Android bersertifikat di Indonesia hanya memasang aplikasi dari pengembang yang identitasnya terverifikasi Google. Akun distribusi terbatas gratis hanya untuk 50 perangkat. Untuk seluruh petugas PPIH, terbitkan lewat akun Play Console terverifikasi (institusi atau pemilik proyek).

## Memperbarui konten dan suara
1. Edit `tools/content.py` (3 level, setiap item: Arab berharakat, transliterasi, arti, arti per kata, versi Hijazi).
2. `python3 tools/content.py www/content.js`
3. `python3 tools/tts.py` lalu salin `build/audio/*.json` ke `www/audio/` (suara sintetis Arab untuk setiap kalimat, versi Hijazi, dan tiap kata).
4. Push ke `main`: APK dibangun ulang otomatis.
