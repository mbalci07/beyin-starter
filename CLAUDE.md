# Beyin — İkinci Beynim (Claude Code Yönergesi)

Kanonik kurallar `GEMINI.md` ile birebir aynıdır. Obsidian okuma/görselleştirme arayüzü, yapay zekâ derleme/yazma motorudur.

## Klasör Yapısı (PARA)
- `00-profil/` → `ben.md` (tercihler) ve `son-oturum.md` (günlük devir panosu)
- `00-inbox/` → Yeri belli olmayan ham notlar (`DD-MM-YYYY-konu.md`)
- `10-projeler/<proje>/` → Aktif projeler (`MASTER.md`, varsa `BAGLAM.md`, `notlar/`)
- `20-kisiler-kurumlar/` · `30-wiki/` (`INDEX.md`, `log.md`) · `40-areas/` · `50-resources/` · `99-arsiv/`

## Temel Kurallar
1. **Otomatik Oturum Devri:** Bağlam gerektiğinde `00-profil/son-oturum.md` ve `00-profil/ben.md` oku. Kullanıcı hatırlatmasa bile her sohbette önemli bir iş/karar tamamlandığında `00-profil/son-oturum.md` (~35 satır — bugünün/yarının 3–5 işi + aktif parçacıklar) güncellenir. Detaylı proje görevleri ilgili `MASTER.md` içinde tutulur.
2. **Not Girişi:** Konusu belli not → ilgili `10-projeler/<proje>/notlar/`. Yeri belirsiz / yeni proje adayı → `00-inbox/DD-MM-YYYY-konu.md`.
3. **Proje Bağlamı:** Proje çalışmasında önce `10-projeler/<proje>/BAGLAM.md` ve `MASTER.md` oku; veri uydurma.
4. **Tek Kaynak & Frontmatter:** Tekrar yerine `[[wikilink]]` kullan. Yeni notlara `tarih`, `alan`, `durum`, `hassasiyet` YAML frontmatter ekle.
5. **Yerel Araçlar:** Arama için `python scripts/beyin-ara.py ara "<sorgu>"` (senkron: `sync`), sağlık kontrolü için `python scripts/beyin-doktor.py`.
6. **Dil, Tarih & Güvenlik:** Türkçe, kısa ve dürüst ol. Tarih `DD/MM/YYYY` (`DD-MM-YYYY-konu.md`). Silme/taşıma öncesi onay al; şifre/IBAN/API key yazma; `hassasiyet: private` notları dışarı aktarma.
