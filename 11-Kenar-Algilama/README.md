<!-- OpenCV-Course :: OP-11 EDGE-TRACE -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-11 ]  EDGE-TRACE                                    ║
║ > /11-Kenar-Algilama                                     ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-11 — 11. Kenar Algılama

> `[ OP-11 ]` · `[ EDGE-TRACE ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, görüntülerdeki kenarları bulmak için Gaussian Blur, Sobel ve Canny yöntemlerini karşılaştırır.

## ▸ Programın yaptığı işlemler

1. **Test görüntüsü:** `veri/resim/ornek.jpg` dosyasını gri tonlamalı olarak açar. Dosya bulunamazsa şekiller ve rastgele gürültü içeren örnek bir görüntü oluşturur.
2. **Gaussian Blur ve Canny:** Bulanıklaştırma öncesi ve sonrası Canny sonuçlarını karşılaştırır. Böylece gürültünün kenar algılamasını nasıl etkilediği görülür.
3. **Sobel:** Sobel X ve Sobel Y ile farklı yönlerdeki yoğunluk değişimlerini gösterir. Ayrıca iki yönün birleşik büyüklüğünü hesaplar.
4. **Canny eşikleri:** Dört farklı alt ve üst eşik değerini karşılaştırır ve bulunan kenar pikseli sayılarını ekrana yazdırır.

## ▸ Kullanılan kütüphaneler

- OpenCV (`cv2`)
- NumPy (`numpy`)

## ▸ Çalıştırma

Proje ana klasöründeyken:

```bash
python 11-Kenar-Algilama/d11-kenar-algilama.py
```

Gerekli kütüphaneler kurulu değilse:

```bash
pip install opencv-python numpy
```

## ▸ Klavye kullanımı

Program her görüntü karşılaştırmasında bir tuşa basılmasını bekler. Sonraki aşamaya geçmek için görüntü penceresine tıklayıp herhangi bir tuşa basın.

## ▸ Not

Giriş resmi bulunamazsa program kendi test görüntüsünü üretir. Program üç ayrı görüntü penceresi açar.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
