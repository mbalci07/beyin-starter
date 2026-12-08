# İkinci Beyin — Claude Code Starter Şablonu

İş projeleri, toplantı notları, müşteri/operasyon takibi ve unutmayan yapay zekâ asistanı için sıfırdan kuruluma hazır **PARA + Claude Code** (opsiyonel **Obsidian**) bilgi tabanı şablonu.

> **Neden bu şablon?**  
> Claude Code her yeni oturumda seni ve işini baştan tanımak zorunda kalmasın diye: Tüm bağlam, aktif projeler ve günlük devir panosu sade Markdown dosyalarında yaşar. **Claude Code** bu klasörü doğrudan okur, günceller, arar ve takip eder; istersen **Obsidian** ile görsel arayüzden de okuyabilirsin.

---

## 3 Dakikada Kurulum (Claude Code ile)

### Seçenek A — En Hızlı Yol (Claude Code'a Direkt Ver)
1. Bu repoyu kendi GitHub hesabında **"Use this template" → "Create a new repository"** ile **Private (Özel)** olarak kopyala *(notların sadece sende kalsın)* veya doğrudan indir:
   ```bash
   git clone <kendi-repo-linkin> ikinci-beynim
   cd ikinci-beynim
   claude
   ```
2. Claude Code açıldığında şu tek komutu yaz (veya `/kurulum` çalıştır):
   > **`/kurulum`**  
   > *(veya düz Türkçe: "Bu benim yeni İkinci Beyin klasörüm. Bana 5 kısa soru sor, işime ve çalışma tarzıma göre sistemi kur ve ilk projemi oluştur.")*

Claude Code `CLAUDE.md` yönergesini otomatik okur, sana 5 kısa soru sorar ve tüm yapıyı (`00-profil/ben.md`, `00-profil/son-oturum.md`, ilk projelerin ve gerekirse işine özel ek skiller) birkaç dakikada senin için ayarlar.

### Seçenek B — Görsel Okuma İçin Obsidian Ekle *(Opsiyonel)*
1. [Obsidian](https://obsidian.md/) uygulamasını indir (ücretsiz).
2. **"Open folder as vault"** diyerek aynı klasörü seç.
3. Claude Code arka planda notları düzenlerken, sen Obsidian'dan temiz bir arayüz ve grafik görünümle okuyabilirsin.

---

## Klasör Yapısı (PARA)

| Klasör | Ne İşe Yarar? |
|---|---|
| `00-profil/` | Seni ve işini tanıtan kısa kart (`ben.md`) + sıcak günlük devir panosu (`son-oturum.md`) |
| `00-inbox/` | Hızlı notlar, toplantı taslakları, anlık fikirler (`DD-MM-YYYY-konu.md`) |
| `10-projeler/` | Bitiş hedefi olan aktif projeler (her projede tek kaynak `MASTER.md` + `notlar/`) |
| `20-kisiler-kurumlar/` | Müşteri, ekip, iş ortağı ve kurum notları |
| `30-wiki/` | Düzenlenmiş kalıcı bilgi, süreçler, kararlar (`INDEX.md`, `log.md`) |
| `40-areas/` | Sürekli sorumluluk alanları (operasyon, satış, ürün, finans, ekip) |
| `50-resources/` | Şablonlar, referanslar, faydalı kaynaklar |
| `99-arsiv/` | Tamamlanan veya emekli işler |

---

## Günlük Nasıl Kullanılır?

Arka planda `.claude/skills/` altında **5 hazır skill** ve `scripts/` altında **2 yerel Python aracı** (harici paket gerektirmez, sıfır token harcar) bulunur. İster slash komutuyla ister normal konuşarak kullanabilirsin:

| Ne Yapmak İstiyorsun? | Doğal Konuşma | Slash Komutu |
|---|---|---|
| İlk kurulum / işe uyarlama | *"Sistemi benim işime göre kur"* | `/kurulum` |
| Güne başlarken | *"Bugün nerede kalmıştık? Öncelikler neler?"* | — |
| Ham notları / toplantıyı işleme | *"Inbox'ı işle"* veya *"Şu toplantı notunu kaydet"* | `/ingest` |
| Tüm projeleri tek ekranda görme | *"Proje durumu ne? Neler bekliyor?"* | `/proje-takip` |
| Eski bir notu hızlıca bulma | *"Notlarımda X konusunda ne yazmışım?"* | `/ara` |
| Kırık link ve gizlilik denetimi | *"Sistem sağlık kontrolü yap"* | `/bakim` |
| Akşam kapatırken | *"Bugün şunları bitirdim, yarına bunları yaz"* | — |

---

## Otomatik Günlük GitHub Yedeği *(Opsiyonel)*

Notlarının her gün kendi **Private** GitHub repona yedeklenmesi için:

- **macOS / Linux:**
  ```bash
  chmod +x scripts/yedekle-github.sh
  ./scripts/yedekle-github.sh
  ```
  Her akşam 21:00'de otomatik çalışması için Claude Code'a *"Bu klasör için her akşam 21:00'de `scripts/yedekle-github.sh` çalıştıracak cron job kur"* demen yeterli.
- **Windows (PowerShell):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File scripts/gunluk-yedek-kur.ps1
  ```
- **Obsidian İçinden *(Kodsuz — Mac & Windows)*:**
  Obsidian → **Settings → Community Plugins → Obsidian Git** eklentisi ile otomatik yedekleme açabilirsin.

---

## Güvenlik ve Gizlilik Kuralları
- Kendi kopyanı GitHub'da mutlaka **Private (Özel)** tut.
- Şifre, API key, IBAN, kart veya kimlik numaralarını düz metin `.md` dosyalarına yazma; `[IBAN]`, `[KIMLIK]` gibi yer tutucular kullan.
- Ham/hassas belgeler için proje içinde `ham-belgeler/` klasörü kullan (`.gitignore` ile GitHub dışında tutulur).
- Kişisel/makineye özel Claude Code ayarları için `.gitignore` içindeki `CLAUDE.local.md` dosyasını kullanabilirsin.

---

<details>
<summary>İlham Kaynakları ve Çoklu Araç Uyumluluğu</summary>

- **İlham:** Bu yaklaşım PARA metodu + Markdown tabanlı "unutmayan yapay zekâ" pratiklerinden uyarlanmıştır ([avenox.io/beyin.md](https://avenox.io/beyin.md) · [github.com/avenoxai/avenoxbeyin](https://github.com/avenoxai/avenoxbeyin)).
- **Araç Uyumluluğu:** Şablon doğrudan **Claude Code** (`CLAUDE.md` + `.claude/skills/`) için optimize edilmiştir; standart Markdown + Python yapısı sayesinde diğer AI kod asistanlarıyla da çalışır.

</details>
