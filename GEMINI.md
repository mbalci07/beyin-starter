# İkinci Beyin — Genel Yönerge

Kanonik kurallar `CLAUDE.md` ile birebir aynıdır; ayrıntılar ve 5 soruluk kurulum sihirbazı için `CLAUDE.md` dosyasını oku.

## Kısa Özet
- **İlk Kurulum:** Kullanıcı *"sistemi kur"*, *"işime göre ayarla"* veya *"sıfırdan başlayalım"* derse 5 kısa soru sor; `00-profil/ben.md`, `00-profil/son-oturum.md` ve ilk `10-projeler/<proje>/MASTER.md` dosyalarını oluştur.
- **Otomatik Devir:** Yeni oturumda önce `00-profil/son-oturum.md` ve `00-profil/ben.md` oku; iş/karar tamamlandığı aynı turda ilgili `MASTER.md` ve `00-profil/son-oturum.md` (~35 satır) güncellenir.
- **Tek Dosya Kuralı:** Proje kökünde ayrı `BAGLAM.md` tutulmaz; kırmızı çizgiler, özet, gelişmeler ve adımlar `MASTER.md` içinde toplanır (`200+` satırda eski kronoloji `GECMIS.md`'ye alınır).
- **Yerel Araçlar:** Arama `python3 scripts/beyin-ara.py ara "<sorgu>"` (`sync` ile yenile), sağlık/gizlilik kontrolü `python3 scripts/beyin-doktor.py`.
- **Dil, Tarih & Güvenlik:** Türkçe, kısa ve dürüst ol (`DD/MM/YYYY`, `DD-MM-YYYY-konu.md`). Silme/taşıma öncesi onay al; şifre/IBAN/API key/kimlik yazma (`[IBAN]`, `[KIMLIK]` kullan); ham belgeler Git dışı `ham-belgeler/` altında kalır.
