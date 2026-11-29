# Beyin — İkinci Beynim

Bu klasör kişisel bilgi tabanımdır. Obsidian okuma/görselleştirme arayüzü, yapay zekâ ise derleme/yazma motorudur.

## İlk Kurulum / Rehberlik Modu
Kullanıcı **"bunu nasıl kullanacağım"**, **"bana kurdur"**, **"sıfırdan başlayalım"** veya benzeri bir ifade kullanırsa:
1. Sistemi 3 cümleyle sade şekilde anlat (Obsidian = vitrin/okuma, Antigravity = düzenleyici asistan).
2. Obsidian kurulu değilse [obsidian.md](https://obsidian.md/) adresinden kurup bu klasörü **"Open folder as vault"** ile açmasını yönlendir; isterse `README.md` içindeki Avenox başlangıç videolarını hatırlat.
3. Kullanıcıyı tanımak için 5 kısa soru sor (ad/hitap, odaklandığı 1–3 ana alan, çalışma temposu, iletişim tonu tercihi, ilk açmak istediği proje) ve cevaplarla `00-profil/ben.md` ile ilk `10-projeler/<proje>/MASTER.md` dosyasını oluştur.
4. Son olarak her akşam **21:00'de otomatik GitHub yedeklemesi** kurmak isteyip istemediğini sor (`scripts/gunluk-yedek-kur.ps1` veya Obsidian Git eklentisi).

## Klasör Yapısı (PARA)
- `00-profil/` → Kişisel tercihler (`ben.md`) ve günlük devir panosu (`son-oturum.md`)
- `00-inbox/` → Yeri henüz belli olmayan ham notlar, anlık fikirler (`DD-MM-YYYY-konu.md`)
- `10-projeler/<proje>/` → Aktif projeler (`MASTER.md`, varsa `BAGLAM.md` ve `notlar/`)
- `20-kisiler-kurumlar/` → Kişiler ve kurumlar
- `30-wiki/` → Düzenlenmiş bilgi, `INDEX.md`, `log.md`
- `40-areas/` → Sürekli sorumluluk alanları (kariyer, sağlık, finans, aile)
- `50-resources/` → Referanslar, linkler, şablonlar
- `99-arsiv/` → Bitmiş veya emekli işler

## Çalışma ve Hafıza Kuralları
1. **Oturum Devri (Otomatik):** Yeni oturumda bağlam gerekiyorsa ilk olarak `00-profil/son-oturum.md` ve `00-profil/ben.md` okunur. **Kullanıcı hatırlatmasa bile** önemli bir iş, karar veya proje adımı tamamlandığında asistan `00-profil/son-oturum.md` dosyasını (en fazla ~35 satır — bugünün/yarının 3–5 işi + aktif parçacıklar) güncel tutar. Detaylı proje görevleri ilgili `10-projeler/<proje>/MASTER.md` (veya `40-areas/<alan>/MASTER.md`) içinde tutulur.
2. **Not Girişi (Proje vs Inbox):** Konusu belli olan notlar doğrudan ilgili `10-projeler/<proje>/notlar/` altına yazılır. Yeri belli olmayan veya yeni proje adayı ham notlar `00-inbox/DD-MM-YYYY-konu.md` olarak kaydedilir; "inbox'ı işle" dendiğinde ilgili yere taşınır (üzerine yazılmaz), gerekiyorsa `10-projeler/<yeni-proje>/` altında yeni proje açılır.
3. **Proje Bağlamı:** Bir proje üzerinde çalışırken önce varsa `10-projeler/<proje>/BAGLAM.md` ve `MASTER.md` okunur; doğrulanmamış veri/rakam uydurulmaz.
4. **Tek Kaynak & YAML Frontmatter:** Aynı bilgiyi iki yere uzun uzun kopyalama; özet + `[[wikilink]]` kullan. Yeni notların başına kısa frontmatter ekle:
   ```yaml
   ---
   tarih: DD/MM/YYYY
   alan: proje | wiki | alan | kisisel
   durum: aktif | bekliyor | tamamlandi
   hassasiyet: normal | private
   ---
   ```
5. **Yerel Araçlar (Token Tasarrufu):**
   - Notlarda arama: `python scripts/beyin-ara.py ara "<sorgu>"` (güncelleme: `python scripts/beyin-ara.py sync`)
   - Sistem sağlık kontrolü: `python scripts/beyin-doktor.py`

## Dil, Format ve Güvenlik
- **Dil:** Türkçe konuş; kısa, net ve dürüst ol (gereksiz övgü yok, riskleri proaktif söyle).
- **Tarih formatı:** Metin içinde `DD/MM/YYYY`, dosya adlarında `DD-MM-YYYY-konu.md`.
- **Güvenlik:** Silme / taşıma / üzerine yazma öncesi onay al. Kimlik, pasaport, IBAN, şifre veya API key gibi hassas verileri dosyalara veya dış aramalara yazma (`[IBAN]`, `[ADRES]` yer tutucu kullan). `hassasiyet: private` notlar dış servislere gönderilmez.
