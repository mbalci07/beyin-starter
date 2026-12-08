---
name: ara
description: Bilgi tabanındaki tüm düzenlenmiş notlar arasında yerel SQLite FTS5 arama aracı (`scripts/beyin-ara.py`) ile konu, kişi veya tarih bazlı hızlı arama yapar. "Şu konuda notum var mı", "geçen ay ne yazmışım", "notlarımda ara" veya "/ara" dendiğinde kullan.
---

# Hızlı Arama Yardımcısı (Yerel SQLite FTS5)

## Amaç
Tüm klasörleri tek tek okuyup bağlamı şişirmeden, yerel SQLite FTS5 indeksi üzerinden ilgili notları saniyeler içinde ve kısa kesitlerle bulmak.

## Adımlar
1. Önce yerel arama aracını çalıştır:
   `python3 scripts/beyin-ara.py ara "<anahtar kelimeler>"` *(Windows'ta `python`)*
2. İndeks yoksa veya yeni dosyalar eklendiyse önce senkronla:
   `python3 scripts/beyin-ara.py sync`
3. Dönen dosya yolu ve kesitlere bak; yalnızca gerçekten gerekli olan 1–3 dosyayı tam olarak oku.
4. Sonucu kısa özet + dosya yollarıyla sun.

## Sert Kısıtlar
- Gereksiz yere tüm `30-wiki/` veya `10-projeler/` dosyalarını tek tek açıp bağlamı doldurma.
- `hassasiyet: private` işaretli notları dış servislere veya web aramalarına taşıma.
