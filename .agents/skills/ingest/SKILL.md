---
name: ingest
description: 00-inbox klasöründeki ham notları veya kullanıcının chat üzerinden doğrudan aktardığı gelişmeleri projelere, wiki'ye ve sorumluluk alanlarına dağıtır; ilgili MASTER.md, 00-profil/son-oturum.md, 30-wiki/INDEX.md ve 30-wiki/log.md dosyalarını günceller. "Inbox'ı işle", "ingest yap", "notları dağıt" veya "bunu kaydet/işle" dendiğinde kullan; mevcut wiki sağlık kontrolü veya proje durum raporu için kullanma.
---

# Ingest — Ham Bilgi İşleme ve Dağıtım

## Amaç
`00-inbox/` içindeki işlenmemiş notları (veya kullanıcının sohbette doğrudan verdiği yeni gelişmeleri) tek tek özetleyip doğru PARA klasörüne taşımak, ilgili proje `MASTER.md`, `00-profil/son-oturum.md` ve `30-wiki/` indekslerini güncel tutmak.

## Adımlar
1. **Kaynak belirle:**
   - Kullanıcı chat'te yeni bir gelişme anlattıysa önce `00-inbox/DD-MM-YYYY-konu.md` olarak ham kayıt öner veya oluştur.
   - Kullanıcı belirli bir dosya verdiyse sadece onu, vermediyse `00-inbox/` altındaki tüm işlenmemiş dosyaları listele.
2. **Oku ve analiz et:** Her dosya için 1 cümlelik özet, anahtar kavramlar, kişi/kurum adları ve tarihleri (`DD/MM/YYYY`) çıkar.
3. **Hedef belirle ve ONAY İSTE:** Dosya taşıma/silme öncesi kullanıcıya önerilen hedefi sun:
   - Proje → `10-projeler/<proje>/notlar/`
   - Kişi/kurum → `20-kisiler-kurumlar/<ad>/`
   - Genel bilgi → `30-wiki/<konu>.md`
   - Sorumluluk alanı → `40-areas/<alan>/`
   - Referans → `50-resources/`
   - İşe yaramaz/eski → `99-arsiv/`
4. **Onay sonrası uygula:**
   - Kaynak dosyayı **taşı** (üzerine yazma).
   - İlgili proje `MASTER.md` dosyasını aç (yoksa [master-sablon.md](./references/master-sablon.md) şablonuyla oluştur); "Son Gelişmeler" en üstüne tarih + kaynak satırı ekle; "Durum" değiştiyse kullanıcıya sor.
   - Bugün/yarın için acil yeni bir adım çıktıysa `00-profil/son-oturum.md` dosyasına ekle.
   - `30-wiki/INDEX.md` ve `30-wiki/log.md` dosyalarını güncelle.

## Sert Kısıtlar
- **Taşıma/silme öncesi daima onay al.**
- Şifre, API key, IBAN veya kimlik numarası içeren ham dosyaları otomatik işleme; kullanıcıyı uyar ve atla.
- `Durum` değişikliğini tahmin etme, emin değilsen sor.
