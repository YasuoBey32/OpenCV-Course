"""Operasyon başlatıcı (isteğe bağlı).

Seçilen dersi, ders kodunu hiç değiştirmeden çalıştırır; öncesinde yalnızca
terminale bir banner yazdırır. Dersleri eskisi gibi doğrudan da çalıştırabilirsiniz.

Kullanım (depo kök klasöründen):
    python run_op.py            # operasyon listesini gösterir
    python run_op.py 12         # 12-Adaptif-Esikleme dersini başlatır
    python run_op.py 02.2       # 02-Resim-ve-Kamera/02-2-Kamera
"""
from __future__ import annotations

import os
import runpy
import sys
from pathlib import Path

from _ops.banner import banner

KOK = Path(__file__).resolve().parent

# kod -> (kod adı, ders betiğinin depo köküne göre yolu)
OPERASYONLAR: dict[str, tuple[str, str]] = {
    "00": ("BOOTSTRAP", "00-Kurulum/d00_ilk-kurulum.py"),
    "01": ("PIXEL-RECON", "01-Dijital-Goruntu/d01.py"),
    "02.1": ("OPTIC-LINK // STILL", "02-Resim-ve-Kamera/02-1-Resim-Okuma/d02-1.py"),
    "02.2": ("OPTIC-LINK // LIVE", "02-Resim-ve-Kamera/02-2-Kamera/d02-2.py"),
    "03": ("SECTOR-ZOOM", "03-ROI-Rotation-Zoom/d03.py"),
    "04": ("GHOST-MARK", "04-Canli-Filigran/d04.py"),
    "05": ("FRAME-FORGE", "05-Video-Processing/d05.py"),
    "06": ("SPECTRUM-SCAN", "06-Histogram-Analizi/d06-histogram.py"),
    "07": ("SIGNAL-BOOST", "07-Kontrast-Gelistirme/d07-kontrast-gelistirme.py"),
    "08": ("LIVE-SPECTRUM", "08-Canli-Histogram/d08-canli-histogram.py"),
    "09": ("NOISE-JAMMER", "09-Gurultu-ve-Filtreleme/d09-gurultu-ve-filtreleme.py"),
    "10": ("CLEAN-FEED", "10-Canli-Gurultu-Temizleme/d10-canli-gurultu-temizleme.py"),
    "11": ("EDGE-TRACE", "11-Kenar-Algilama/d11-kenar-algilama.py"),
    "12": ("THRESHOLD-GATE", "12-Adaptif-Esikleme/d12-adaptif-esikleme.py"),
    "13": ("SHAPE-SHIFT", "13-Morfolojik-Islemler/d13-morfolojik-islemler.py"),
    "14": ("CHROMA-LOCK", "14-Renk-Maskesi-Morfoloji/d14-renk-maskesi-morfoloji.py"),
    "15": ("CONTOUR-MAP", "15-Kontur-Bounding-Box-Centroid/d15-kontur-bounding-box-centroid.py"),
    "16": ("TRACK-NET", "16-Nesne-Takibi-Cizgi-Sayimi/d16-nesne-takibi-cizgi-sayimi.py"),
    "17": ("WORKBENCH", "17-Goruntu-Isleme-Atolye-Arayuzu/d17-goruntu-isleme-atolye-arayuzu.py"),
    "18": ("PRIVACY-SHIELD", "18-KVKK-Maskeleme/d18-kvkk-maskeleme.py"),
    "19": ("SEA-WATCH", "19-Su-Ustu-Hedef-Tespiti/d19-su-ustu-hedef-tespiti.py"),
    "20": ("COMMAND-ASSIST", "20-Otonom-Karar-Destek-Sistemi/d20-otonom-karar-destek-sistemi.py"),
    "21": ("NEURAL-EYE", "21-YOLOv8-Canli-Tespit/d21-yolov8-canli-tespit.py"),
    "22": ("ROAD-SENTINEL", "22-Gercek-Zamanli-Yol-Guvenligi-Analizi/d22-gercek-zamanli-yol-guvenligi-analizi.py"),
}


def listele() -> None:
    """Tüm operasyonları kod, kod adı ve betik yoluyla listeler."""
    print("\n  KOD    KOD ADI                 BETİK")
    print("  " + "─" * 78)
    for kod, (ad, yol) in OPERASYONLAR.items():
        print(f"  OP-{kod:<4} {ad:<23} {yol}")
    print("\n  Kullanım: python run_op.py <kod>   (ör. python run_op.py 12)\n")


def calistir(kod: str) -> None:
    """Ders betiğini banner'dan sonra, kodu değiştirmeden çalıştırır.

    Çalışma dizini depo kökü olur; böylece derslerdeki `veri/` ve `ciktilar/`
    göreli yolları ana README'deki gibi depo kökünden çözülür.
    """
    kod = kod.upper().removeprefix("OP-")
    if "." not in kod:
        kod = kod.zfill(2)
    if kod not in OPERASYONLAR:
        print(f"[!] Bilinmeyen operasyon: {kod}")
        listele()
        sys.exit(1)
    ad, yol = OPERASYONLAR[kod]
    betik = KOK / yol
    banner(f"OP-{kod}", ad, yol)
    os.chdir(KOK)
    sys.path.insert(0, str(betik.parent))  # ders klasöründeki yardımcı modüller için
    sys.argv = [str(betik)]
    runpy.run_path(str(betik), run_name="__main__")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        listele()
    else:
        calistir(sys.argv[1])
