<!-- OpenCV-Course :: OP-22 ROAD-SENTINEL -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-22 ]  ROAD-SENTINEL                                 ║
║ > /22-Gercek-Zamanli-Yol-Guvenligi-Analizi               ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-22 — 22. Ders - Gerçek Zamanlı Yol Güvenliği Analizi

> `[ OP-22 ]` · `[ ROAD-SENTINEL ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, YOLOv8 ve ByteTrack kullanarak videodaki araçları tespit eder ve takip eder. Görüntü üzerinde iki şerit bölgesi tanımlanır; araç yoğunluğu ve şeritlerden geçen benzersiz araç kimlikleri hesaplanır.

## ▸ Özellikler

- YOLOv8s ile otomobil, motosiklet, otobüs ve kamyon tespiti.
- ByteTrack ile araçlara takip kimliği (ID) verme.
- Araçların merkez noktasına göre sol ve sağ şerit bölgelerini belirleme.
- Her şeritte anlık araç sayısını ve görülen benzersiz ID sayısını gösterme.
- Araçların hareket izlerini çizme.
- FPS, çıkarım süresi, kare atlama ve güven eşiği bilgilerini gösterme.
- Her 30 karede bir analiz verilerini JSON dosyasına kaydetme.

## ▸ Kurulum

```bash
pip install opencv-python numpy ultralytics lap
```

İlk çalıştırmada `yolov8s.pt` model dosyası indirilebilir. PyTorch ve model dosyası için ek disk alanı ve internet bağlantısı gerekebilir.

## ▸ Çalıştırma

```bash
python d22-gercek-zamanli-yol-guvenligi-analizi.py
```

Program öncelikle `veri/video/trafik.mp4` dosyasını açmayı dener. Dosya bulunamazsa varsayılan kamera kullanılır.

## ▸ Kontroller

| Tuş | İşlev |
|---|---|
| `a` | Kare atlama değerini artırma |
| `z` | Kare atlama değerini azaltma |
| `+` / `-` | Güven eşiğini artırma / azaltma |
| `q` | Programdan çıkış |

## ▸ Çıktı

Program kapatıldığında analiz kayıtları varsa `ciktilar/trafik_analizi.json` dosyasına yazılır. Kayıtlar her 30 karede bir alınır ve FPS ile şeritlerin anlık/toplam araç sayılarını içerir.

## ▸ Önemli Notlar

- Şerit poligonları görüntü boyutuna göre sabit oranlarla tanımlanır. Farklı kamera açıları veya yollar için poligon koordinatlarının yeniden ayarlanması gerekir.
- Şerit yoğunluğu, o anda bölgede bulunan tespit sayısına göre sınıflandırılır; eşikler uygulama içinde 4 ve 8 araçtır.
- Toplam değer, şeritte en az bir kez görülen benzersiz takip ID'lerini sayar. Takip kimlikleri kusursuz değildir; örtüşme, ani hareket veya uzun süreli kayıplar sayımı etkileyebilir.
- Kare atlama performansı artırabilir; ancak takip ve anlık yoğunluk ölçümlerinin zamansal hassasiyetini azaltabilir.
- Bu uygulama eğitim amaçlı bir görüntü analizi örneğidir; gerçek trafik güvenliği veya resmi araç sayımı için tek başına güvenilir sistem olarak kullanılmamalıdır.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
