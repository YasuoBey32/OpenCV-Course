<!-- OpenCV-Course :: OP-08 LIVE-SPECTRUM -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-08 ]  LIVE-SPECTRUM                                 ║
║ > /08-Canli-Histogram                                    ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-08 — Canlı Histogram

> `[ OP-08 ]` · `[ LIVE-SPECTRUM ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, kameradan veya yedek videodan alınan görüntünün histogramını gerçek zamanlı gösterir.

## ▸ Özellikler

- Görüntünün orijinal hâlini gösterme.
- Germe (Normalization) ile parlaklık aralığını düzenleme.
- Histogram eşitleme uygulama.
- CLAHE ile yerel kontrastı iyileştirme.
- Ortalama parlaklık, kontrast ve histogram teşhisini ekranda gösterme.

## ▸ Kontroller

- `o`: Orijinal görüntü
- `g`: Germe
- `e`: Histogram eşitleme
- `c`: CLAHE
- `q`: Programdan çıkış

## ▸ Gerekli dosyalar

- `d08-canli-histogram.py`: Ana uygulama.
- `d03_01_histogram_analizi.py`: Histogram çizimi ve teşhis fonksiyonları. Yardımcı dosya bu klasörde bulunduğu için uygulama doğrudan çalıştırılabilir.

## ▸ Çalıştırma

Bu klasörde terminal açıp şu komutu çalıştırın:

```bash
python d08-canli-histogram.py
```

Program varsayılan olarak bilgisayarın kamerasını kullanır. Kamera açılamazsa `veri/video/ornek.mp4` konumundaki yedek videoyu açmayı dener. Gerekli kütüphaneleri depo ana dizinindeki `requirements.txt` dosyasından yükleyebilirsiniz.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
