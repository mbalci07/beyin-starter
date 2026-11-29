---
name: bakim
description: Beyin klasöründe yerel sağlık kontrolü (`scripts/beyin-doktor.py`) çalıştırarak kırık `[[link]]` bağlantılarını, tarih formatı ihlallerini, `00-inbox` doluluğunu, şişkin dosyaları ve indeks tazeliğini tespit eder. "Wiki bakımı yap", "kırık linkleri bul", "sistem sağlık kontrolü" dendiğinde kullan.
---

# Sistem ve Wiki Bakımı (Doktor)

## Amaç
Token harcamadan yerel Python sağlık kontrolüyle bilgi tabanındaki yapısal sorunları tespit edip raporlamak.

## Adımlar
1. Önce sağlık kontrolünü çalıştır:
   `python scripts/beyin-doktor.py`
2. Çıktıdaki bulguları önceliklendir (kırık linkler, tarih formatı, bekleyen inbox, şişkin dosyalar).
3. Düzeltme önerilerini kullanıcıya kısa liste halinde sun; **onay almadan** dosya silme veya taşıma yapma.
4. Onay verilen düzeltmelerden sonra `python scripts/beyin-ara.py sync` ile arama indeksini güncelle.
