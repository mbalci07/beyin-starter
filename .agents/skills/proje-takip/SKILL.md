---
name: proje-takip
description: 10-projeler ve 40-areas altındaki tüm MASTER.md dosyalarını tarayıp güncel durum panosu ve bayatlama uyarıları çıkarır. "Proje durumu", "haftalık takip", "neler bekliyor", "projelere bakalım" dendiğinde kullan; 00-inbox işleme için ingest kullan.
---

# Proje Takip Panosu

## Amaç
Tüm aktif projelerin (`10-projeler/*/MASTER.md`) ve sorumluluk alanlarının (`40-areas/*/MASTER.md`) son durumunu tek bir stand-up panosunda toplamak, bekleyen veya bayatlayan işleri görünür kılmak.

## Adımlar
1. `10-projeler/` ve `40-areas/` altındaki tüm `MASTER.md` dosyalarını tara ve oku.
2. Her proje için şu 4 alanı çıkar: **Durum**, **Son hareket tarihi (`DD/MM/YYYY`)**, **Bekleyen taraf**, **Sıradaki adım**.
3. Otomatik uyarı kurallarını uygula:
   - Durum `"aktif"` olup **7+ gündür** yeni gelişme yoksa → `[BAYATLADI]` uyarısı.
   - Durum `"bekliyor"` olup **14+ gün** geçmişse → `[TAKİP ET]` hatırlatması (kimin beklendiğiyle).
   - `MASTER.md` dosyası eksik olan proje klasörü varsa → `[MASTER EKSİK]` uyarısı.
4. Panoyu ve uyarı listesini sun; kullanıcı güncelleme kararı verirse **her `MASTER.md` değişikliğinden önce onay al**.

## Sert Kısıtlar
- Dosyada tarih/durum yoksa uydurma, `"belirtilmemiş"` yaz.
- Kullanıcı onayı olmadan `MASTER.md` dosyalarını değiştirme.
