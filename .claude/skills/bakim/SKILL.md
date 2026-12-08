---
name: bakim
description: Yerel sağlık kontrolü (`scripts/beyin-doktor.py`) çalıştırarak kırık `[[link]]` bağlantılarını, tarih formatı ihlallerini, `00-inbox` doluluğunu, şişkin dosyaları ve olası hassas veri (PII) sızıntılarını tespit eder. "Sistem sağlık kontrolü", "wiki bakımı yap", "kırık linkleri bul" veya "/bakim" dendiğinde kullan.
---

# Sistem ve Bilgi Tabanı Bakımı (Doktor)

## Amaç
Token harcamadan yerel Python sağlık kontrolüyle bilgi tabanındaki yapısal sorunları ve gizlilik risklerini tespit edip raporlamak.

## Adımlar
1. Önce sağlık kontrolünü çalıştır:
   `python3 scripts/beyin-doktor.py` *(Windows'ta `python scripts/beyin-doktor.py`)*
2. Çıktıdaki bulguları önceliklendir (varsa hassas veri uyarısı, kırık linkler, tarih formatı, bekleyen inbox, şişkin dosyalar).
3. Düzeltme önerilerini kullanıcıya kısa liste halinde sun; **onay almadan** dosya silme veya taşıma yapma.
4. Onay verilen düzeltmelerden sonra `python3 scripts/beyin-ara.py sync` ile arama indeksini güncelle.
