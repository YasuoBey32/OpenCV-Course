<!-- OpenCV-Course :: OP-09 NOISE-JAMMER -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-09 ]  NOISE-JAMMER                                  ║
║ > /09-Gurultu-ve-Filtreleme                              ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-09 — Gürültü ve Filtreleme

> `[ OP-09 ]` · `[ NOISE-JAMMER ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, görüntüye iki farklı gürültü türü ekler ve ortalama, Gauss ve medyan filtrelerini karşılaştırır.

## ▸ Deneyler

- **Gaussian gürültü:** Sensör kaynaklı kumlanmayı taklit eder.
- **Tuz-biber gürültüsü:** Görüntüde rastgele siyah ve beyaz pikseller oluşturur.
- **Filtre karşılaştırması:** Ortalama, Gauss ve medyan filtrelerinin sonuçlarını gösterir.
- **PSNR:** İşlenmiş görüntülerin temiz görüntüye ne kadar yakın olduğunu sayısal olarak karşılaştırır. Daha yüksek PSNR daha iyi sonuç anlamına gelir.

## ▸ Gerekli kütüphaneler

- OpenCV (opencv-python)
- NumPy

Kütüphaneleri depo ana dizinindeki requirements.txt dosyasından yükleyebilirsiniz.

## ▸ Çalıştırma

Bu klasörde terminal açıp şu komutu çalıştırın:

```bash
python d09-gurultu-ve-filtreleme.py
```

Program önce veri/resim/ornek.jpg dosyasını okumayı dener. Dosya bulunamazsa kendi örnek gri tonlu görüntüsünü üretir. Sonuçlar iki ayrı pencerede gösterilir.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
