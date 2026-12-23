<!-- OpenCV-Course :: OP-20 COMMAND-ASSIST -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-20 ]  COMMAND-ASSIST                                ║
║ > /20-Otonom-Karar-Destek-Sistemi                        ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-20 — 20. Otonom Karar Destek Sistemi

> `[ OP-20 ]` · `[ COMMAND-ASSIST ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, OpenCV ile su yüzeyindeki hedef adaylarını tespit edip takip eden ve basit karar destek bilgileri üreten bir örnektir. Varsayılan olarak yapay bir deniz sahnesi kullanır; `calistir(kaynak)` fonksiyonuna kamera veya video kaynağı da verilebilir.

## ▸ Kullanılan yöntemler

- **CLAHE ve HSV:** Görüntü kontrastını iyileştirir ve su rengini öğrenerek hedef maskesi oluşturur.
- **Morfolojik işlemler ve konturlar:** Maskeyi temizler, hedef adaylarını alan ve en-boy oranına göre filtreler.
- **Merkez tabanlı takip:** Nesnelere ID verir ve ardışık karelerde merkez noktalarını eşleştirir.
- **Komut üretimi:** Hedefin görüntü merkezine göre sola dön, sağa dön veya ileri git önerisi üretir.
- **Kalibrasyon ve hız takibi:** Varsayılan hedef boyutu, görüş açısı ve FPS değerleriyle yaklaşık mesafe ve hız hesaplar.
- **Yasak bölge:** Poligon içindeki hedefler için görsel alarm oluşturur.
- **Telemetri:** Belirli aralıklarla kararları ve alarm durumlarını `ciktilar/telemetri.json` dosyasına kaydeder.

## ▸ Kurulum

Gerekli kütüphaneler:

```bash
pip install opencv-python numpy
```

## ▸ Çalıştırma

```bash
python d20-otonom-karar-destek-sistemi.py
```

Program varsayılan olarak yapay deniz sahnesiyle başlar. Kamera kullanmak için dosyanın sonundaki `calistir(None)` çağrısı `calistir(0)` olarak değiştirilebilir. Video dosyası için dosya yolu verilebilir.

## ▸ Önemli notlar

Bu proje eğitim amaçlı bir karar destek simülasyonudur; gerçek bir otonom kontrol sistemi değildir ve herhangi bir araca komut göndermez. Hız ve mesafe değerleri varsayılan kalibrasyon kabullerine dayalı yaklaşık değerlerdir; gerçek ölçüm olarak kullanılmamalıdır. Merkez noktaları arasındaki en yakın eşleştirmeye dayalı takip, nesneler birbirine yaklaştığında ID karışıklığı yaşayabilir. Sonuçlar gerçek ortamda kullanılmadan önce bağımsız doğrulama ve uygun güvenlik önlemleri gerektirir.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
