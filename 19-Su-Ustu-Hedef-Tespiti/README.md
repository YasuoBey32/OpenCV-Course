<!-- OpenCV-Course :: OP-19 SEA-WATCH -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-19 ]  SEA-WATCH                                     ║
║ > /19-Su-Ustu-Hedef-Tespiti                              ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-19 — 19. Su Üstü Hedef Tespiti

> `[ OP-19 ]` · `[ SEA-WATCH ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, OpenCV ile su yüzeyindeki hedef olabilecek nesneleri tespit etmeyi gösterir. Program varsayılan olarak yapay bir deniz sahnesi oluşturur; istenirse kamera veya video kaynağı da kullanılabilir.

## ▸ Kullanılan yöntemler

- **Renk tabanlı tespit:** Görüntüyü LAB/CLAHE ile dengeler, HSV renk uzayında su rengini öğrenir ve sudan farklı bölgeleri maske olarak çıkarır.
- **Parlama azaltma:** Çok parlak bölgeleri maske dışına alır.
- **Hareket tabanlı tespit:** MOG2 arka plan çıkarıcı ile hareketli bölgeleri bulur.
- **Kesişim:** Renk ve hareket maskelerini birleştirerek ortak bölgeleri seçer.
- **Morfolojik işlemler:** Açma ve kapama ile maskeleri temizler.
- **Kontur analizi:** Alan, en-boy oranı ve doluluk oranına göre hedef adaylarını filtreler; merkez noktalarını hesaplar.

## ▸ Çalıştırma

Gerekli kütüphaneler:

```bash
pip install opencv-python numpy
```

Programı çalıştırın:

```bash
python d19-su-ustu-hedef-tespiti.py
```

Varsayılan olarak yapay deniz sahnesi açılır. Kamera veya video kullanmak için kod içindeki `calistir(None)` çağrısına kaynak verilebilir; örneğin kamera için `calistir(0)`.

## ▸ Kontroller

| Tuş | Görev |
|---|---|
| `1` | Renk tabanlı tespit |
| `2` | MOG2 ile hareket tabanlı tespit |
| `3` | Renk ve hareket maskelerinin kesişimi |
| `o` | Su rengini yeniden öğren |
| `u` | Ufuk çizgisini yukarı taşı |
| `j` | Ufuk çizgisini aşağı taşı |
| `q` | Programdan çık |

## ▸ Not

Bu çalışma eğitim amaçlı bir görüntü işleme örneğidir. Tespit edilen bölgeler kesin olarak gerçek hedef veya nesne anlamına gelmez. Işık, su rengi, kamera açısı ve hareket koşulları sonuçları etkileyebilir.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
