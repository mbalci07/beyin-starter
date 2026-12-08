---
name: proje-takip
description: 10-projeler ve 40-areas altındaki tüm MASTER.md dosyalarını tarayıp güncel stand-up durum panosu ve bayatlama/takip uyarıları çıkarır. "Proje durumu", "haftalık takip", "neler bekliyor", "projelere bakalım" veya "/proje-takip" dendiğinde kullan.
---

# Proje Takip Panosu

## Amaç
Tüm aktif projelerin (`10-projeler/*/MASTER.md`) ve sorumluluk alanlarının (`40-areas/*/MASTER.md`) son durumunu tek bir stand-up panosunda toplamak, bekleyen veya bayatlayan işleri görünür kılmak.

## Adımlar
1. `10-projeler/` ve `40-areas/` altındaki tüm `MASTER.md` dosyalarını tara ve oku.
2. Her proje için şu 4 alanı çıkar: **Durum**, **Son hareket tarihi (`DD/MM/YYYY`)**, **Bekleyen taraf**, **Sıradaki adım**.
3. `durum: beklemede` olan projeleri ana listede öne çıkarma; tablonun altında tek satırda özetle.
4. Otomatik uyarı kurallarını uygula:
   - Durum `"aktif"` olup **7+ gündür** yeni gelişme yoksa → `[BAYATLADI]` uyarısı.
   - Durum `"bekliyor"` olup **14+ gün** geçmişse → `[TAKİP ET]` hatırlatması (kimin beklendiğiyle).
   - `MASTER.md` dosyası eksik olan proje klasörü varsa → `[MASTER EKSİK]` uyarısı.
5. Panoyu ve uyarı listesini kısa, net şekilde sun; kullanıcı güncelleme isterse **değişiklik öncesi onay al**.

## Sert Kısıtlar
- Dosyada tarih/durum yoksa uydurma, `"belirtilmemiş"` yaz.
- Kullanıcı onayı olmadan `MASTER.md` dosyalarını değiştirme.
