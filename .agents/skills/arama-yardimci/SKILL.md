---
name: arama-yardimci
description: Beyin klasöründeki tüm düzenlenmiş notlar arasında yerel SQLite FTS5 arama aracı (`scripts/beyin-ara.py`) ile konu, kişi veya tarih bazlı hızlı arama yapar. "Şu konuda notum var mı", "geçen ay ne yazmışım", "notlarımda ara" dendiğinde kullan; web araştırması veya inbox işleme (ingest) için kullanma.
---

# Arama Yardımcısı (Yerel SQLite FTS5)

## Amaç
Tüm klasörleri tek tek okuyup context'i şişirmeden, yerel SQLite FTS5 indeksi üzerinden ilgili notları saniyeler içinde ve kısa kesitlerle bulmak.

## Adımlar
1. Önce yerel arama aracını çalıştır:
   `python scripts/beyin-ara.py ara "<anahtar kelimeler>"`
2. İndeks eskiyse veya yeni dosya eklendiyse önce senkronla:
   `python scripts/beyin-ara.py sync`
3. Dönen dosya yolu ve kesitlere bak; yalnızca gerçekten gerekli olan 1–3 dosyayı tam olarak oku.
4. Sonucu kısa özet + tıklanabilir dosya linkleri ile sun.

## Sert Kısıtlar
- Gereksiz yere tüm `30-wiki/` veya `10-projeler/` dosyalarını tek tek açıp context doldurma.
- `hassasiyet: private` işaretli notları dış servislere veya web aramalarına taşıma.
