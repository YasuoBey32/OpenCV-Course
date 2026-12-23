<!-- OpenCV-Course :: OP-14 CHROMA-LOCK -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-14 ]  CHROMA-LOCK                                   ║
║ > /14-Renk-Maskesi-Morfoloji                             ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-14 — Renk Maskesi ve Morfolojik İşlemler

> `[ OP-14 ]` · `[ CHROMA-LOCK ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, kameradan alınan görüntüde belirli bir rengi HSV renk uzayında bulur ve maske oluşturur.

## ▸ Programın yaptığı işlemler

- Görüntüyü BGR formatından HSV formatına dönüştürür.
- H, S ve V değerleri için kaydırıcılarla alt ve üst sınırları ayarlamayı sağlar.
- `p` tuşuyla ekranın ortasındaki bölgeden rengi öğrenir.
- Kırmızı gibi HSV aralığı iki parçaya ayrılabilen renkleri destekler.
- `inRange` ile ham renk maskesi oluşturur.
- Opening ve Closing işlemleriyle maskeyi temizler.
- Ham maske ve temizlenmiş maskede parça ve delik sayılarını karşılaştırır.
- Oluşan maskeyi orijinal görüntüye uygular.

## ▸ Kontroller

| Tuş | İşlev |
|---|---|
| `p` | Ekranın ortasındaki cismin rengini öğrenir |
| `m` | Morfolojik işlemleri açar veya kapatır |
| `q` | Programdan çıkar |

HSV sınırları ve morfolojik çekirdek boyutu, **Ayarlar** penceresindeki kaydırıcılarla değiştirilebilir.

## ▸ Çalıştırma

```bash
pip install opencv-python numpy
python d14-renk-maskesi-morfoloji.py
```

Program varsayılan olarak kamerayı kullanır. Kamera açılamazsa `veri/video/ornek.mp4` dosyasını denemeye çalışır.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
