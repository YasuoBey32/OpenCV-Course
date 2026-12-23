<!-- OpenCV-Course :: OP-16 TRACK-NET -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-16 ]  TRACK-NET                                     ║
║ > /16-Nesne-Takibi-Cizgi-Sayimi                          ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-16 — Nesne Takibi ve Çizgi Sayımı

> `[ OP-16 ]` · `[ TRACK-NET ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, görüntüde tespit edilen nesneleri kareler arasında merkez noktalarına göre takip eder. Nesnelere ID verir, hareket izlerini çizer ve sayım çizgisini geçen nesneleri sayar.

## ▸ Programın yaptığı işlemler

- Örnek bir hareketli sahne oluşturur veya isteğe bağlı video/kamera kaynağını kullanır.
- Görüntüyü gri tona dönüştürür, Gaussian Blur ve eşikleme uygular.
- Opening ve Closing ile maskeyi temizler.
- Konturları bulur ve küçük alanlı nesneleri eler.
- Her nesnenin Bounding Box merkezini hesaplar.
- Merkezler arasındaki mesafeye göre nesneleri kareler arasında eşleştirir.
- Nesnelere benzersiz ID verir ve kısa süre kaybolan nesneleri belirli bir süre takipte tutar.
- Nesnelerin hareket izlerini çizer.
- Yatay sayım çizgisini aşağı veya yukarı yönde geçen nesneleri sayar.

## ▸ Önemli sınıflar

- **MerkezIzleyici:** Nesne merkezlerini ve kimliklerini kareler arasında eşleştirir.
- **CizgiSayaci:** Nesnelerin sayım çizgisini hangi yönde geçtiğini hesaplar.

## ▸ Çalıştırma

```bash
pip install opencv-python numpy
python d16-nesne-takibi-cizgi-sayimi.py
```

Program varsayılan olarak yapay hareketli sahneyi kullanır. `calistir()` fonksiyonuna kamera indeksi (örneğin `0`) veya video dosyası yolu verilirse gerçek görüntü kaynağı kullanılabilir.

Not: Takip işlemi merkezler arasındaki en yakın mesafe eşleştirmesine dayanır. Nesneler birbirine çok yaklaştığında veya kesiştiğinde kimlik eşleşmeleri her zaman kusursuz olmayabilir.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
