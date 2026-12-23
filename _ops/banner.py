"""Terminal banner yardımcısı.

Ders betiklerinin davranışını değiştirmez; yalnızca `run_op.py` tarafından,
bir ders başlatılmadan önce ekrana operasyon bilgisini yazdırmak için kullanılır.
"""
from __future__ import annotations

import os
import sys
from datetime import datetime

YESIL = "\033[38;5;46m"
GRI = "\033[38;5;240m"
KALIN = "\033[1m"
SIFIRLA = "\033[0m"

LOGO = r"""
 ██████╗ ██████╗ ███████╗███╗   ██╗ ██████╗██╗   ██╗
██╔═══██╗██╔══██╗██╔════╝████╗  ██║██╔════╝██║   ██║
██║   ██║██████╔╝█████╗  ██╔██╗ ██║██║     ██║   ██║
██║   ██║██╔═══╝ ██╔══╝  ██║╚██╗██║██║     ╚██╗ ██╔╝
╚██████╔╝██║     ███████╗██║ ╚████║╚██████╗ ╚████╔╝
 ╚═════╝ ╚═╝     ╚══════╝╚═╝  ╚═══╝ ╚═════╝  ╚═══╝   C O U R S E
"""


def _renk_destekli() -> bool:
    """Terminal ANSI renklerini destekliyorsa True döner."""
    if os.environ.get("NO_COLOR"):
        return False
    return sys.stdout.isatty()


def banner(kod: str, ad: str, klasor: str) -> None:
    """Operasyon kodu, kod adı ve ders klasörüyle banner yazdırır."""
    renk = _renk_destekli()
    y, g, k, s = (YESIL, GRI, KALIN, SIFIRLA) if renk else ("", "", "", "")
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"{y}{LOGO}{s}")
    print(f"{g}{'─' * 64}{s}")
    print(f"  {k}{y}[ {kod} ]{s}  {k}{ad}{s}")
    print(f"  {g}hedef   :{s} {klasor}")
    print(f"  {g}zaman   :{s} {zaman}")
    print(f"  {g}operatör:{s} Yusuf Alper  ·  yusufalper.com.tr")
    print(f"{g}{'─' * 64}{s}\n")
