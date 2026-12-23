"""Görüntü üzerine 'ops' tarzı HUD çizen küçük yardımcı (isteğe bağlı).

Ders betikleri bu modülü kullanmaz; kendi denemelerinizde içe aktarabilirsiniz:

    from _ops.hud import hud_ciz
    kare = hud_ciz(kare, "OP-11 EDGE-TRACE", fps=29.7)
"""
from __future__ import annotations

from datetime import datetime

import cv2
import numpy as np

YESIL = (65, 255, 0)  # BGR


def hud_ciz(kare: np.ndarray, baslik: str, fps: float | None = None,
            tarama: bool = True) -> np.ndarray:
    """Kareye köşe çerçeveleri, artı imleci, zaman damgası ve isteğe bağlı
    tarama çizgileri ekleyip yeni bir kopya döndürür."""
    cikti = kare.copy()
    if cikti.ndim == 2:
        cikti = cv2.cvtColor(cikti, cv2.COLOR_GRAY2BGR)
    h, w = cikti.shape[:2]

    if tarama:
        cikti[::3] = (cikti[::3] * 0.82).astype(cikti.dtype)

    u = max(12, min(h, w) // 12)
    for (x, y, dx, dy) in ((4, 4, 1, 1), (w - 5, 4, -1, 1),
                           (4, h - 5, 1, -1), (w - 5, h - 5, -1, -1)):
        cv2.line(cikti, (x, y), (x + dx * u, y), YESIL, 2)
        cv2.line(cikti, (x, y), (x, y + dy * u), YESIL, 2)

    cx, cy = w // 2, h // 2
    cv2.circle(cikti, (cx, cy), u // 2, YESIL, 1, cv2.LINE_AA)
    cv2.line(cikti, (cx - u, cy), (cx + u, cy), YESIL, 1)
    cv2.line(cikti, (cx, cy - u), (cx, cy + u), YESIL, 1)

    yazi = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(cikti, baslik, (14, 26), yazi, 0.55, YESIL, 1, cv2.LINE_AA)
    zaman = datetime.now().strftime("%H:%M:%S")
    alt = zaman if fps is None else f"{zaman}  FPS {fps:5.1f}"
    cv2.putText(cikti, alt, (14, h - 14), yazi, 0.5, YESIL, 1, cv2.LINE_AA)
    return cikti
