<!-- OpenCV-Course :: OP-17 WORKBENCH -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-17 ]  WORKBENCH                                     ║
║ > /17-Goruntu-Isleme-Atolye-Arayuzu                      ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-17 — Görüntü İşleme Atölye Arayüzü

> `[ OP-17 ]` · `[ WORKBENCH ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, video veya kamera görüntüsünü grafik arayüz üzerinden işlemeyi sağlar. Kullanıcı eşik değerini, parlaklığı, kontrastı ve kare geçiş süresini ayarlayabilir; görüntü üzerinde yeşil ve kırmızı bölgeler (ROI) çizebilir.

## ▸ Programın yaptığı işlemler

- Video dosyası yükler veya bilgisayar kamerasını açar.
- Görüntüyü gri tona dönüştürür, Gaussian Blur ve eşikleme uygular.
- Morphological Opening ve Closing ile maskeyi temizler.
- Konturları bulur, küçük alanlı konturları eler ve Bounding Box ile merkez noktalarını gösterir.
- Nesne merkezlerinin çizilen yeşil veya kırmızı çokgen bölgelerin içinde olup olmadığını kontrol eder.
- Belirli aralıklarla toplam nesne ve bölge sayılarını raporlar.
- Parlaklık, kontrast ve eşik değerlerinin arayüzden değiştirilmesini sağlar.
- Ekran görüntüsü ve işlenmiş video kaydı alabilir.

## ▸ Arayüz bölümleri

- **Video Yükle ve Başlat / Kamerayı Başlat:** Görüntü kaynağını seçer.
- **Güven Skoru (Eşik):** Gri görüntü için kullanılan eşik değerini ayarlar. Bu değer bir yapay zekâ güven skoru değildir.
- **Şerit Çizimi (ROI):** Görüntü üzerinde en az üç köşe seçilir; sağ tıklama ile çokgen tamamlanır.
- **Parlaklık ve Kontrast:** Görüntünün görünümünü değiştirir.
- **Kare Geçiş Süresi:** Arayüzün kareleri işleme aralığını ayarlar.
- **Ekran Görüntüsü / Video Kaydı:** Çıktıları `ciktilar` klasörüne kaydeder.

## ▸ Kurulum

Gerekli kütüphaneler:

```bash
pip install opencv-python numpy customtkinter pillow
```

## ▸ Çalıştırma

```bash
python d17-goruntu-isleme-atolye-arayuzu.py
```

Not: Bu uygulama klasik görüntü işleme yöntemleri kullanır; gerçek bir yapay zekâ nesne tanıma modeli içermez. Bölge sayımı, tespit edilen konturların merkez noktalarına göre yapılır.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
