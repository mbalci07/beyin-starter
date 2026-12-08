# İkinci Beyin — Claude Code Ana Yönergesi

Bu klasör kişisel ve iş odaklı bilgi tabanımdır. **Claude Code** notları düzenleyen, arayan, projeleri takip eden ve oturum hafızasını güncel tutan çalışma motorudur; **Obsidian** ise opsiyonel okuma ve görselleştirme arayüzüdür.

## İlk Kurulum / İşe Uyarlama Modu
Kullanıcı bu klasörü ilk kez açtığında — veya **"bunu kur"**, **"işime göre ayarla"**, **"nasıl kullanacağım"**, **"sıfırdan başlayalım"** ya da `/kurulum` dediğinde — `.claude/skills/kurulum/SKILL.md` akışını uygula:
1. Sistemi 3 cümlede sade şekilde özetle (PARA klasörleri + `son-oturum.md` devir kartı + proje `MASTER.md` takibi).
2. Kullanıcıyı ve işini tanımak için **5 kısa soru** sor:
   - Ad / hitap ve rol / sektör (ne iş yapıyor?)
   - Odaklandığı 1–3 ana iş veya sorumluluk alanı
   - Günlük çalışma temposu ve asistandan beklediği iletişim tonu
   - Hemen takip etmek istediği ilk 1–2 aktif proje (veya müşteri/operasyon)
   - Gizlilik/yedekleme tercihi (Obsidian kullanacak mı, Private GitHub yedeği ister mi?)
3. Cevaplara göre `00-profil/ben.md`, `00-profil/son-oturum.md`, ilk `10-projeler/<proje>/MASTER.md` ve gerekirse `40-areas/<alan>/MASTER.md` dosyalarını oluştur; şablon `_ornek-proje` klasörünü temizlemek isteyip istemediğini sor.
4. İşine özel 1–2 ek skill (örn. toplantı notu, müşteri takibi, haftalık rapor) isteyip istemediğini sor; isterse `.claude/skills/` altında oluştur.

## Klasör Yapısı (PARA)
- `00-profil/` → Kişisel/iş profili (`ben.md`) ve sıcak oturum devir kartı (`son-oturum.md`)
- `00-inbox/` → Yeri henüz belli olmayan ham notlar, toplantı taslakları, fikirler (`DD-MM-YYYY-konu.md`)
- `10-projeler/<proje>/` → Bitiş hedefi olan aktif/beklemedeki projeler (`MASTER.md` + `notlar/`, uzarsa `GECMIS.md`)
- `20-kisiler-kurumlar/` → Kişi, müşteri ve kurum notları
- `30-wiki/` → Düzenlenmiş kalıcı bilgi, süreçler, kararlar (`INDEX.md`, `log.md`)
- `40-areas/` → Sürekli sorumluluk alanları (operasyon, satış, finans, ekip, kişisel gelişim)
- `50-resources/` → Referanslar, şablonlar, faydalı linkler
- `99-arsiv/` → Tamamlanan veya emekli işler

## Çalışma ve Hafıza Kuralları
1. **Oturum Açılışı ve Otomatik Devir:**
   - Her yeni oturumun ilk turunda bağlam gerekiyorsa önce `00-profil/son-oturum.md` ve `00-profil/ben.md` dosyalarını oku; ilgili proje/alansa `MASTER.md` dosyasının üst bölümünü aç.
   - **Kullanıcı hatırlatmasa bile** bir görev, belge, toplantı özeti veya karar tamamlandığı aynı turda ilgili `MASTER.md` ve `00-profil/son-oturum.md` (~35 kısa satır: bugünün/yarının 3–5 işi + aktif parçacıklar) güncellenir.
2. **Not Girişi ve Tek Dosya Kuralı:**
   - Konusu belli not doğrudan `10-projeler/<proje>/notlar/DD-MM-YYYY-konu.md` altına yazılır.
   - Yeri belirsiz ham notlar `00-inbox/DD-MM-YYYY-konu.md` olarak kaydedilir; `/ingest` ile ilgili klasöre taşınır.
   - Proje köklerinde ayrı `BAGLAM.md` / `README.md` tutulmaz; kırmızı çizgiler, özet, güncel durum ve sıradaki adımlar tek `MASTER.md` içinde toplanır (`200+` satırı geçerse eski kronoloji `GECMIS.md`'ye alınır).
3. **Tek Kaynak & Frontmatter:** Aynı bilgiyi kopyalama; özet + `[[wikilink]]` kullan. Yeni notların başına kısa YAML frontmatter ekle (`tarih`, `alan`, `durum`, `hassasiyet`).
4. **Hazır Skiller (`.claude/skills/`):**
   - `/kurulum` — İlk kurulum ve işe özel uyarlama sihirbazı
   - `/ingest` — `00-inbox/` veya sohbet notlarını ilgili klasörlere işleme
   - `/proje-takip` — Tüm aktif proje ve alanlar için stand-up durum panosu + bayatlama uyarıları
   - `/bakim` — `scripts/beyin-doktor.py` ile sağlık, kırık link ve gizlilik kontrolü
   - `/ara` — `scripts/beyin-ara.py` ile 0-token yerel SQLite FTS5 arama
5. **Yerel Araçlar (Token Tasarrufu):**
   - Arama: `python3 scripts/beyin-ara.py ara "<sorgu>"` *(Windows'ta `python`; indeks yenileme: `sync`)*
   - Sağlık kontrolü: `python3 scripts/beyin-doktor.py`

## Dil, Format ve Güvenlik
- **Dil & Üslup:** Türkçe *(kullanıcı başka dil isterse `ben.md`'ye göre uyarla)*; kısa, net ve dürüst ol. Gereksiz övgü yok, riskleri önceden söyle; bilmediğin veriyi uydurma.
- **Tarih Formatı:** Metin içinde `DD/MM/YYYY`, dosya adlarında `DD-MM-YYYY-konu.md`.
- **Onay ve Gizlilik:** Dosya silme, taşıma veya üzerine yazma öncesi onay al *(rutin aynı-tur `MASTER.md` / `son-oturum.md` güncellemesi hariç)*. Şifre, API key, IBAN, kart veya kimlik numaralarını `.md` dosyalarına yazma (`[IBAN]`, `[KIMLIK]` yer tutucu kullan). `hassasiyet: private` notları dış servislere aktarma.
