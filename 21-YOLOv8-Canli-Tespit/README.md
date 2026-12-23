<!-- OpenCV-Course :: OP-21 NEURAL-EYE -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-21 ]  NEURAL-EYE                                    ║
║ > /21-YOLOv8-Canli-Tespit                                ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-21 — 21. Ders - YOLOv8 Canlı Tespit

> `[ OP-21 ]` · `[ NEURAL-EYE ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, YOLOv8 modeli ile kamera, resim veya video üzerinde nesne tespiti yapar.

## ▸ Özellikler

- YOLOv8s modeliyle nesneleri algılama.
- Trafikle ilgili sınıfları filtreleme: yaya, bisiklet, otomobil, motosiklet, otobüs, kamyon, trafik lambası ve dur tabelası.
- Nesnelerin etrafına kutu çizme, sınıf adını ve güven değerini gösterme.
- Tespit edilen nesneleri sınıflarına göre sayma.
- Canlı görüntüde FPS ve çıkarım süresini gösterme.
- Güven eşiğinin (confidence) sonuçlara etkisini karşılaştırma.
- YOLOv8n ve YOLOv8s modellerinin hızını ve tespit sayılarını karşılaştırma.

## ▸ Kurulum

Gerekli paketleri yükleyin:

```bash
pip install opencv-python numpy ultralytics
```

`ultralytics` kurulumu PyTorch bağımlılıklarını da getirir. İlk çalıştırmada `yolov8s.pt` model dosyası internet üzerinden indirilebilir.

## ▸ Çalıştırma

```bash
python d21-yolov8-canli-tespit.py
```

Program açıldığında:

1. Kamera ile canlı tespit.
2. Bilgisayardan resim seçerek güven eşiği ve model karşılaştırması.
3. Bilgisayardan video seçerek tespit.

Resim seçilmezse önce `veri/resim/trafik.jpg` aranır; bulunamazsa Ultralytics paketindeki `bus.jpg` örneği kullanılır.

## ▸ Kontroller

| Tuş | İşlev |
|---|---|
| `+` / `-` | Güven eşiğini artırma / azaltma |
| `t` | Yalnızca trafik sınıfları / tüm sınıflar |
| `q` | Programdan çıkış |

## ▸ Notlar

- Modelin varsayılan sınıfları COCO veri kümesine dayanır. Bu uygulama trafikle ilgili seçilmiş sınıfları gösterir; özel bir trafik işareti veya her tür araç için eğitilmiş özel bir model değildir.
- Güven eşiği yükseldikçe bazı belirsiz tespitler elenir; ancak küçük, uzak veya kısmen görünen nesneler de kaçırılabilir.
- FPS değeri donanım, görüntü boyutu ve model çalıştırma ortamına göre değişir. CUDA destekli GPU kullanımı her sistemde otomatik olarak etkinleşmeyebilir.
- Model karşılaştırmasında ilk tahmin ısınma amacıyla yapılır; ardından sekiz tahminin ortalaması ölçülür.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
