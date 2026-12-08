---
name: ingest
description: 00-inbox klasöründeki ham notları veya kullanıcının sohbette aktardığı toplantı/proje gelişmelerini doğru PARA klasörüne işler; ilgili MASTER.md, 00-profil/son-oturum.md, 30-wiki/INDEX.md ve 30-wiki/log.md dosyalarını günceller. "Inbox'ı işle", "bunu kaydet", "notları dağıt" veya "/ingest" dendiğinde kullan.
---

# Ingest — Ham Bilgi İşleme ve Dağıtım

## Amaç
`00-inbox/` içindeki işlenmemiş notları (veya kullanıcının sohbette doğrudan verdiği yeni gelişmeleri) özetleyip doğru klasöre yerleştirmek, ilgili proje `MASTER.md`, `00-profil/son-oturum.md` ve `30-wiki/` indekslerini güncel tutmak.

## Adımlar
1. **Kaynak belirle:**
   - Kullanıcı sohbette yeni bir gelişme veya toplantı notu paylaştıysa önce `00-inbox/DD-MM-YYYY-konu.md` olarak ham kayıt öner veya doğrudan ilgili proje klasörüne yazmayı teklif et.
   - Kullanıcı belirli bir dosya verdiyse sadece onu, vermediyse `00-inbox/` altındaki tüm işlenmemiş dosyaları listele.
2. **Oku ve analiz et:** Her dosya için 1 cümlelik özet, alınan kararlar, kişi/kurum adları ve tarihleri (`DD/MM/YYYY`) çıkar.
3. **Hedef belirle ve ONAY İSTE:** Dosya taşıma/silme öncesi önerilen hedefi sun:
   - Proje → `10-projeler/<proje>/notlar/`
   - Kişi / müşteri / kurum → `20-kisiler-kurumlar/`
   - Kalıcı bilgi / süreç → `30-wiki/<konu>.md`
   - Sürekli sorumluluk alanı → `40-areas/<alan>/`
   - Referans / şablon → `50-resources/`
   - İşe yaramaz / eski → `99-arsiv/`
4. **Onay sonrası uygula:**
   - Kaynak dosyayı **taşı** (mevcut dosyanın üzerine yazma).
   - İlgili proje `MASTER.md` dosyasını aç (yoksa [master-sablon.md](./references/master-sablon.md) şablonuyla oluştur); "Son Gelişmeler" en üstüne tarih + kaynak satırı ekle; durum değiştiyse kullanıcıya sor.
   - Bugün/yarın için acil adım çıktıysa `00-profil/son-oturum.md` dosyasını güncelle.
   - Yeni wiki/proje eklendiyse `30-wiki/INDEX.md` ve `30-wiki/log.md` dosyalarını güncelle.

## Sert Kısıtlar
- **Taşıma ve silme öncesi daima onay al.**
- Şifre, API key, IBAN veya kimlik numarası içeren ham dosyaları otomatik işleme; kullanıcıyı uyar ve atla.
- Proje durum değişikliğini tahmin etme, emin değilsen sor.
