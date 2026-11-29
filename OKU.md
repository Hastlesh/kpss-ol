# KPSS Ol — KPSS hazırlık uygulaması (Celik Games)

**Paket:** com.celikgames.kpssol · **Sürüm:** 1.0 (vc 1) · Kotlin Multiplatform + Compose (Android + iPhone, aynı kod)
**İlke:** üyelik yok, internetsiz, tamamen ücretsiz; reklam yalnız ana sekmelerde alt şerit + deneme sonunda en fazla 10 dk'da bir tam ekran (test ve kart çalışırken HİÇ reklam yok).

## Derleme
- Android: `powershell -ExecutionPolicy Bypass -File yap.ps1` → `KpssOl.apk` + `KpssOl.aab` (`-deneme -kur` telefona deneme sürümü "KPSS Ol K")
- İçerik: `python -I icerik\birlestir.py` → `composeApp\src\commonMain\composeResources\files\*.json` (denetler: 5 şık, tekrar, konu)
- Bilgisayarda ekran görüntüsü (telefon gerekmez): `gradle :composeApp:ekranlar` (+ `-Psenaryo=06_test`) → `ekran\*.png`; `python -I tasarim\pano.py` → 4'lü panolar
- iPhone: GitHub Actions (ios.yml simülatör + ekran görüntüsü, testflight.yml elle) — depo henüz AÇILMADI
- Simge: `python -I tasarim\ikon_yap.py` (renkli zemin + optik form + yeşil tik rozeti)
- İmza: `imza\imza.jks` (takma ad kpssol, şifre imza\imza_sifre.txt) — yedek `..\KpssOl_imza_yedek`. **Depoya koyma.**

## İçerik yazımı (icerik\)
- `dersler\<ders>.json`: konular, `hap` (konu özeti kartları; `**kalın**`, `•` madde), `kart` (bilgi kartı ön/arka), matematikte `uretec`
- `sorular\<ders>.json`: `{"k": konu, "s": soru, "c": [DOĞRU, yanlış×4], "a": açıklama, "p": paragraf?}` — ilk şık doğru, betik karıştırır;
  sayısal şıklar küçükten büyüğe dizilir; `"sirali": true, "d": n` ile sıra korunur. Kimlik metinden üretilir (soru eklemek ilerlemeyi bozmaz).
- Matematik soruları `Uretec.kt`'de üretilir (16 konu, sınırsız, çözümlü).
- Sorular bizim yazımımız; ÖSYM soruları KOPYALANMAZ (telif).

## Özellikler
Karşılama (ad, sınav türü, tarih, günlük hedef) · Ana: seri 🔥, seviye/XP, unvan, sınava kalan gün, günlük hedef halkası, Hızlı 10, Mini Deneme (30 soru, ÖSYM oranlı, süreli),
Yanlışlarım (Leitner), Bilgi Kartları, günün görevleri, günün sorusu · Dersler: renkli kartlar, konu yıldızları, konu özeti (kaydırmalı), konu testi, ders denemesi, Tam Deneme (120/130 dk)
· Test: anında geri bildirim, açıklama, seri bonusu, +XP uçan yazı, kaydetme · Sonuç: konfeti, net (4Y=1D), rozet, seviye atlama · Kartlar: çevirmeli kart, aralıklı tekrar
· Profil: istatistik, son 7 gün grafiği, ders başarısı, zayıf ders önerisi, rozetler (25), ayarlar, sıfırlama.

## Sıradakiler
1. AdMob'da "KPSS Ol" Android + iOS uygulaması ve birimleri → build.gradle.kts (REKLAM_TEST=false, kimlikler) + project.yml/Kopru.swift
2. GitHub deposu (Hastlesh/kpss-ol, herkese açık: ücretsiz bulut Mac) — **kullanıcı izni gerek**; docs\ → gizlilik sayfası
3. Telefonda deneme, Play Console + App Store Connect kaydı
4. Soru sayısını artırmak (hedef her konuda 30+)
