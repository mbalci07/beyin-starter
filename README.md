# İkinci Beyin — Antigravity & Obsidian Starter Şablonu

Kişisel bilgi tabanı, proje takibi ve unutmayan yapay zekâ asistanı için sıfırdan kuruluma hazır, sade **PARA + Obsidian + Antigravity** şablonu.

> **Neden bu şablon?**  
> Yapay zekâ her yeni sohbette sizi sıfırdan tanımak zorunda kalmasın diye: **Obsidian** sizin okuma/görselleştirme arayüzünüz, **Antigravity** (veya Claude Code) ise notları düzenleyen, arayan ve projeleri takip eden çalışma motorunuzdur.

---

## 5 Dakikada Kurulum (Sıfırdan Başlayanlar İçin)

### 1. Bu Şablonu Kendi Hesabına Kopyala
1. Sağ üstten **"Use this template" → "Create a new repository"** butonuna tıkla.
2. Repo ayarını mutlaka **Private (Özel)** seç *(kendi notların sadece sende kalsın)*.
3. Repoyu bilgisayarına indir (`git clone <repo-linki>` veya **GitHub Desktop** / **Download ZIP**).

### 2. Obsidian'ı Kur ve Klasörü Aç
1. [Obsidian](https://obsidian.md/) uygulamasını indirip kur (ücretsiz).
2. Açılışta **"Open folder as vault"** (Klasörü kasa olarak aç) seçeneğini seçip indirdiğin bu klasörü göster.

### 3. Antigravity'yi Aç ve İlk Komutu Ver
1. **Google Antigravity** uygulamasında bu klasörü (workspace olarak) aç.
2. Sohbete şu cümleyi yapıştır:
   > **"Bu benim yeni İkinci Beyin klasörüm. Bana sistemi kısaca anlat, beni tanımak için 5 kısa soru sor, cevaplarımla `00-profil/ben.md` dosyamı doldur ve ilk aktif projemi oluştur."**

Bundan sonra sistem kendi kendini yönetmeye başlar.

---

## Başlangıç Videoları (Tavsiye)

Bu yaklaşımın mantığını ("unutmayan yapay zekâ", Obsidian + AI çalışma düzeni) sıfırdan görmek için **Avenox** YouTube kanalındaki şu videolara göz atabilirsin:
- *"Bu Yapay Zeka 130 Gündür Kendi Hafızasını Kendisi Yazıyor (Claude + Obsidian)"*
- *"Claude'a Kendimi Bir Daha Baştan Anlatmıyorum (Obsidian + Claude Code)"*
- Arama linki: [YouTube — Avenox İkinci Beyin Videoları](https://www.youtube.com/results?search_query=Avenox+ikinci+beyin+Obsidian)
- Orijinal ilham kaynağı: [avenox.io/beyin.md](https://avenox.io/beyin.md) · [github.com/avenoxai/avenoxbeyin](https://github.com/avenoxai/avenoxbeyin)

---

## Klasör Yapısı (PARA)

| Klasör | Ne İşe Yarar? |
|---|---|
| `00-profil/` | Seni tanıtan kısa kart (`ben.md`) ve günlük devir panosu (`son-oturum.md`) |
| `00-inbox/` | Aklına gelen ham notlar, hızlı fikirler (`DD-MM-YYYY-konu.md`) |
| `10-projeler/` | Bitiş hedefi olan aktif projeler (her projede `MASTER.md` + `notlar/`) |
| `20-kisiler-kurumlar/` | Kişi ve kurum notları |
| `30-wiki/` | Düzenlenmiş kalıcı bilgi, `INDEX.md`, `log.md` |
| `40-areas/` | Sürekli sorumluluk alanları (sağlık, finans, aile, kariyer) |
| `50-resources/` | Referanslar, şablonlar, faydalı kaynaklar |
| `99-arsiv/` | Tamamlanan veya emekli işler |

---

## Günlük Nasıl Kullanılır? (Skill İsimlerini Ezberlemene Gerek Yok)

Arka planda 4 hazır skill (`ingest`, `proje-takip`, `bakim`, `arama-yardimci`) ve 2 yerel Python aracı (`scripts/beyin-ara.py`, `scripts/beyin-doktor.py`) bulunur. **Bunları sen elle çalıştırmazsın** — normal Türkçe konuşursun, asistan ilgili aracı kendisi kullanır:

- **Sabah masa başına oturunca:** *"Bugünkü işler neler?"*
- **Akşam kapatırken:** *"Bugün bitti, şunları yarına yaz: ..."*
- **Dağınık not biriktiğinde:** *"Inbox'ı işle"*
- **Tüm projelere bakmak için:** *"Proje durumu ne?"*
- **Eski bir notu bulmak için:** *"Notlarımda şu konuda ne yazmışım?"*
- **Karmaşa / kırık link kontrolü için:** *"Sistem sağlık kontrolü yap"*

---

## Otomatik Günlük GitHub Yedeği (Her Akşam 21:00)

Notlarının her gün otomatik olarak kendi **Private** GitHub repona yedeklenmesi için 2 kolay yol var:

1. **Windows — Her Akşam 21:00 Otomatik Push *(Önerilen)*:**
   PowerShell'de şu tek komutu çalıştır *(bilgisayar 21:00'de kapalıysa ilk açılışta otomatik yedekler)*:
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/gunluk-yedek-kur.ps1
   ```
   *(Arka planda `scripts/yedekle-github.ps1` çalışır; değişiklik varsa tarihli commit atıp `git push` yapar.)*
2. **Obsidian İçinden *(Kodsuz — Windows & Mac)*:**
   Obsidian → **Settings → Community Plugins → Obsidian Git** eklentisini kurup otomatik yedeklemeyi açabilirsin.
3. **Antigravity'ye Söyle:**
   Sohbete *"Her akşam 21:00'de GitHub'a otomatik yedeklemeyi kur"* demen yeterli.

---

## Güvenlik Kuralı
- Kişisel kopyanı GitHub'da mutlaka **Private** tut.
- Şifre, API key, IBAN, kimlik/pasaport numarası gibi hassas verileri düz metin notlara yazma; `[IBAN]`, `[KIMLIK]` gibi yer tutucular kullan.
