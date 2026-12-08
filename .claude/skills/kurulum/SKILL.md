---
name: kurulum
description: İkinci Beyin klasörünü kullanıcının işine, rolüne ve çalışma tarzına göre sıfırdan kurar; 5 kısa soruyla 00-profil/ben.md, son-oturum.md ve ilk proje MASTER.md dosyalarını oluşturur. "Sistemi kur", "işime göre ayarla", "sıfırdan başlayalım" veya "/kurulum" dendiğinde kullan.
---

# İlk Kurulum ve İşe Uyarlama Sihirbazı

## Amaç
Bu şablonu yeni açan kullanıcının işine ve çalışma düzenine göre 3 dakikada kişiselleştirmek; gereksiz teknik detaylara boğmadan sistemi hemen çalışır hale getirmek.

## Adımlar
1. **Kısa özet (maks. 3 cümle):** Bu klasörün nasıl çalıştığını anlat (`00-profil/` hafıza ve devir kartı, `10-projeler/` aktif işler, `00-inbox/` hızlı notlar; Claude Code bunları otomatik takip eder).
2. **Tek mesajda 5 kısa soru sor:**
   1. Adın / sana nasıl hitap edeyim, ne iş yapıyorsun (rol & sektör)?
   2. Şu an odaklandığın 1–3 ana sorumluluk alanı neler? *(Örn: operasyon, satış, ürün, müşteri yönetimi, kişisel projeler)*
   3. Çalışma tempon ve benden beklediğin iletişim tonu/dili nasıl olsun? *(Örn: Türkçe/İngilizce, kısa-net, proaktif uyarıcı)*
   4. Hemen takip etmek istediğin ilk 1–2 aktif proje (veya müşteri/iş) hangisi?
   5. Obsidian kullanacak mısın ve Private GitHub yedeklemesi kurmamı ister misin?
3. **Cevaplar gelince dosyaları oluştur:**
   - `00-profil/ben.md` dosyasını kullanıcının cevaplarıyla doldur.
   - İlk aktif projeler için `10-projeler/<proje-kodu>/MASTER.md` + `notlar/` klasörünü aç.
   - Varsa sürekli sorumluluk alanları için `40-areas/<alan>/MASTER.md` aç.
   - `00-profil/son-oturum.md` dosyasını bugünün tarihi ve kullanıcının ilk 3 somut adımıyla güncelle.
   - `10-projeler/_ornek-proje/` klasörünü silmek isteyip istemediğini sor *(onay almadan silme)*.
4. **İşe özel ek skill teklifi:** Kullanıcının rolüne göre 1–2 faydalı ek skill öner *(örn. toplantı özeti, haftalık yönetici raporu, müşteri/teklif takibi)*; isterse `.claude/skills/` altında hemen oluştur.
5. **Doğrulama:** `python3 scripts/beyin-ara.py sync` *(Windows'ta `python`)* ve `python3 scripts/beyin-doktor.py` çalıştırıp sistemin hazır olduğunu onayla.

## Sert Kısıtlar
- Kullanıcının vermediği bilgiyi uydurma.
- Onay almadan mevcut dosyaları silme.
- Şifre, API key, IBAN veya kimlik numarası isteme ve dosyalara yazma.
