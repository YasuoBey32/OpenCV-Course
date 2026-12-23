<!-- OpenCV-Course :: OP-12 THRESHOLD-GATE -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-12 ]  THRESHOLD-GATE                                ║
║ > /12-Adaptif-Esikleme                                   ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-12 — 12. Adaptif Eşikleme

> `[ OP-12 ]` · `[ THRESHOLD-GATE ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, canlı kamera görüntüsünde sabit eşikleme, Otsu eşikleme ve adaptif eşikleme yöntemlerini karşılaştırır.

## ▸ Programın yaptığı işlemler

1. **Orijinal görüntü:** Kameradan görüntü alır. Kamera açılamazsa `veri/video/ornek.mp4` dosyasını yedek kaynak olarak dener.
2. **Sabit eşikleme:** Belirlenen tek bir eşik değeriyle görüntüyü siyah-beyaz yapar.
3. **Otsu eşikleme:** Eşik değerini görüntüye göre otomatik seçer.
4. **Adaptif eşikleme:** Yerel komşuluk bölgelerine göre eşik hesaplar. Gaussian ve Mean yöntemleri arasında geçiş yapılabilir.

Program, dört paneli aynı pencerede gösterir. Farklı ışık koşullarında yazılı bir kâğıt kullanarak yöntemleri karşılaştırabilirsiniz.

## ▸ Klavye kontrolleri

| Tuş | İşlev |
|---|---|
| `w` / `s` | Sabit eşik değerini artırır / azaltır |
| `e` / `d` | Blok boyutunu artırır / azaltır |
| `r` / `f` | Adaptif eşiklemedeki C değerini artırır / azaltır |
| `m` | Gaussian ve Mean yöntemleri arasında geçiş yapar |
| `q` | Programdan çıkar |

## ▸ Kullanılan kütüphaneler

- OpenCV (`cv2`)
- NumPy (`numpy`)

## ▸ Çalıştırma

Proje ana klasöründeyken:

```bash
python 12-Adaptif-Esikleme/d12-adaptif-esikleme.py
```

Gerekli kütüphaneler kurulu değilse:

```bash
pip install opencv-python numpy
```

## ▸ Not

Kamera erişimi gerekir. Kamera açılamazsa program yedek video dosyasını kullanmayı dener. Yedek video dosyası depoda bulunmuyorsa program görüntü kaynağı olmadığını bildirerek kapanır.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
