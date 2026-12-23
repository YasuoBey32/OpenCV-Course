<!-- OpenCV-Course :: OP-13 SHAPE-SHIFT -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-13 ]  SHAPE-SHIFT                                   ║
║ > /13-Morfolojik-Islemler                                ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-13 — 13. Morfolojik İşlemler

> `[ OP-13 ]` · `[ SHAPE-SHIFT ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, ikili (siyah-beyaz) görüntülerdeki küçük lekeleri ve delikleri temizlemek için morfolojik işlemleri karşılaştırır.

## ▸ Programın yaptığı işlemler

Program önce gürültü, küçük delikler ve çatlak içeren örnek bir maske oluşturur. Ardından altı farklı sonucu karşılaştırır:

1. **Orijinal maske:** Gürültü, delik ve çatlak içeren başlangıç görüntüsü.
2. **Aşınma (Erosion):** Beyaz alanları küçültür.
3. **Genişleme (Dilation):** Beyaz alanları büyütür.
4. **Açma (Opening):** Aşınma ve genişlemeyi birleştirerek küçük beyaz lekeleri temizlemeye yardımcı olur.
5. **Kapama (Closing):** Genişleme ve aşınmayı birleştirerek küçük siyah delikleri kapatmaya yardımcı olur.
6. **Açma + Kapama:** Önce dışarıdaki küçük lekeleri temizler, sonra nesnenin içindeki delik ve çatlakları kapatmayı dener.

Program her sonuç için parça ve delik sayısını, ayrıca beyaz piksel oranını terminale yazar. Kontur hiyerarşisi `cv2.RETR_CCOMP` ile incelenir.

## ▸ Kullanılan kütüphaneler

- OpenCV (`cv2`)
- NumPy (`numpy`)

## ▸ Çalıştırma

Proje ana klasöründeyken:

```bash
python 13-Morfolojik-Islemler/d13-morfolojik-islemler.py
```

Gerekli kütüphaneler kurulu değilse:

```bash
pip install opencv-python numpy
```

## ▸ Not

Bu uygulama gerçek bir dosya yerine kod içinde oluşturulan test maskesini kullanır. Sonuçları tek pencerede altı panel olarak gösterir. Pencereyi kapatmak için herhangi bir tuşa basın.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
