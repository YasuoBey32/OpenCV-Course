<!-- OpenCV-Course :: OP-18 PRIVACY-SHIELD -->
```text
╔══════════════════════════════════════════════════════════╗
║ [ OP-18 ]  PRIVACY-SHIELD                                ║
║ > /18-KVKK-Maskeleme                                     ║
║ > STATUS: ACTIVE   ::   OPERATOR: YUSUF ALPER            ║
╚══════════════════════════════════════════════════════════╝
```

# ▓ OP-18 — KVKK Maskeleme: Yüz ve Plaka Gizleme

> `[ OP-18 ]` · `[ PRIVACY-SHIELD ]` · ⟵ [Karargâh / Ana README](../README.md)

---

Bu uygulama, görüntü ve videolarda yüzleri ve plaka olabilecek bölgeleri tespit etmeyi; bu bölgeleri bulanıklaştırma, mozaikleme veya düz renk ile kapatma yöntemleriyle maskelemeyi amaçlar.

## ▸ Programın yaptığı işlemler

- Haar Cascade modeli ile yüz tespiti yapar.
- Kenar algılama, morfolojik kapama ve kontur özellikleriyle plaka adayı bölgeleri bulur.
- Tespit kutularını biraz genişleterek maskeleme alanını artırır.
- Üç maskeleme yöntemi sunar: Gaussian Blur, mozaik ve düz renk ile kapatma.
- Kamera, video veya seçilen resim üzerinde çalışabilir.
- İşaretleme kutularını gösterip gizlemeyi ve maskelenmiş çıktıyı kaydetmeyi sağlar.
- Yapay plaka sahnesi üzerinde maskeleme yöntemlerini karşılaştırır.

## ▸ Kontroller

- **y:** Maskeleme yöntemini değiştirir.
- **i:** Tespit kutularını gösterir veya gizler.
- **s:** Maskelenmiş kareyi/resmi `ciktilar/` klasörüne kaydeder.
- **q:** Programdan çıkar.

## ▸ Kurulum

```bash
pip install opencv-python numpy
```

Tkinter, Python kurulumunda bulunmalıdır. Yüz tespiti için OpenCV'nin Haar Cascade dosyası kullanılır. Program önce OpenCV'nin kendi Haar Cascade klasöründe, sonra `veri/modeller/` klasöründe modeli arar.

## ▸ Çalıştırma

```bash
python d18-kvkk-maskeleme.py
```

Program açıldığında kamera, resim seçimi veya yöntem karşılaştırması seçeneklerinden biri seçilebilir.

## ▸ Önemli uyarı

Bu uygulama eğitim amaçlı bir örnektir; KVKK uyumluluğunu veya tam anonimleştirmeyi garanti etmez. Haar Cascade yüzleri kaçırabilir. Plaka tespiti ise yapay zekâ tabanlı bir tanıma modeli değil, kontur ve en-boy oranı gibi geometrik kurallara dayalı aday bulma yöntemidir. Bu nedenle yüz veya plaka tespit edilmeyebilir ya da yanlış bölgeler tespit edilebilir.

Bulanıklaştırma ve mozaikleme her koşulda geri döndürülemez anonimleştirme sağlamaz. Hassas görüntüleri paylaşmadan önce sonucu elle kontrol edin; güçlü gizlilik gerektiğinde düz renk ile kapatma yöntemini tercih edin ve orijinal dosyayı paylaşmayın.

---

<sub>▓ OpenCV-Course · Operatör: <a href="https://yusufalper.com.tr">Yusuf Alper</a> · Orijinal kaynak ve kod atfı: <a href="../KAYNAK.md">KAYNAK.md</a></sub>
