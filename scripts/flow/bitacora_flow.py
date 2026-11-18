# -*- coding: utf-8 -*-
"""bitacora_flow.py — lo que sólo el que mira Flow sabe, con su hora; y el prompt al portapapeles para pegarlo con ctrl+V.

Leandro 10-11: «siempre debes anotar los tiempos de generación: cada momento que apretás generar, los tiempos en
relación al clip generado, cuánto tardás en apretar generar, generaciones en 1 minuto» · «yo lo que hago es CTRL + V».

    python -P scripts/flow/bitacora_flow.py <T> pegar <adN> <bK> [archivo.txt|-]   # prompt → portapapeles + PEGAR
    python -P scripts/flow/bitacora_flow.py <T> esperar <min_s> <max_s>            # pausa al azar + PAUSA (no apura)
    python -P scripts/flow/bitacora_flow.py <T> LISTO <adN> <bK> [nota]            # 1.ª vez que lo vio TERMINADO
    python -P scripts/flow/bitacora_flow.py <T> AVISO "<texto del aviso>"
    python -P scripts/flow/bitacora_flow.py <T> NOTA|DESCARGA|ERROR "<detalle>"

`pegar` lee el prompt de un archivo o de stdin (`-`, heredoc) y lo deja en el portapapeles de Windows (API Win32 por
ctypes: sin PowerShell ni palabras clave en la línea de comandos, por Avast) y lo relee para verificar. En Flow: clic
en el texto → ctrl+a → ctrl+v (acción `key`), zoom para verificar, enviar.

Todo va a `Downloads/<T>-LEAN/_flow/bitacora.csv` (hora local con ms; evento; pieza; bloque; detalle). Los clics
exactos (pegar, enviar) los saca `tiempos_flow.py` de la transcripción; la bitácora pone las ETIQUETAS (qué bloque es
cada envío: el último PEGAR antes del clic) y lo que sólo se ve en pantalla (LISTO, AVISO).
"""
import csv
import ctypes
import random
import sys
import time
from ctypes import wintypes
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
EVENTOS = {"PEGAR", "PAUSA", "LISTO", "AVISO", "NOTA", "DESCARGA", "ERROR", "ENVIADO"}


def carpeta(T):
    T = T.upper()
    d = DL / (T if T.endswith("-LEAN") else f"{T}-LEAN")
    if not d.is_dir() and (DL / T).is_dir():   # tandas viejas sin -LEAN (H29, 11-11)
        d = DL / T
    if not d.is_dir():
        sys.exit(f"✗ no existe {d}")
    (d / "_flow").mkdir(exist_ok=True)
    return d / "_flow" / "bitacora.csv"


def anotar(T, evento, pieza="", bloque="", detalle=""):
    f = carpeta(T)
    nuevo = not f.exists()
    hora = datetime.now().astimezone().isoformat(timespec="milliseconds")
    with f.open("a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        if nuevo:
            w.writerow(["hora", "evento", "pieza", "bloque", "detalle"])
        w.writerow([hora, evento, pieza, bloque, detalle])
    print(f"· {hora[11:23]} {evento} {pieza} {bloque} {detalle}".rstrip())


# ── portapapeles (Win32) ────────────────────────────────────────────────────────────────────────────────────────
CF_UNICODETEXT, GMEM_MOVEABLE = 13, 0x0002
_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
_u32 = ctypes.WinDLL("user32", use_last_error=True)
_k32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
_k32.GlobalAlloc.restype = wintypes.HGLOBAL
_k32.GlobalLock.argtypes = [wintypes.HGLOBAL]
_k32.GlobalLock.restype = wintypes.LPVOID
_k32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
_k32.GlobalUnlock.restype = wintypes.BOOL
_k32.GlobalFree.argtypes = [wintypes.HGLOBAL]
_k32.GlobalFree.restype = wintypes.HGLOBAL
_u32.OpenClipboard.argtypes = [wintypes.HWND]
_u32.OpenClipboard.restype = wintypes.BOOL
_u32.EmptyClipboard.restype = wintypes.BOOL
_u32.CloseClipboard.restype = wintypes.BOOL
_u32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
_u32.SetClipboardData.restype = wintypes.HANDLE
_u32.GetClipboardData.argtypes = [wintypes.UINT]
_u32.GetClipboardData.restype = wintypes.HANDLE


def _abrir():
    for _ in range(20):
        if _u32.OpenClipboard(None):
            return
        time.sleep(0.05)
    sys.exit("✗ el portapapeles está ocupado por otro programa")


def copiar(texto):
    data = texto.encode("utf-16-le") + b"\x00\x00"
    _abrir()
    try:
        _u32.EmptyClipboard()
        h = _k32.GlobalAlloc(GMEM_MOVEABLE, len(data))
        p = _k32.GlobalLock(h)
        ctypes.memmove(p, data, len(data))
        _k32.GlobalUnlock(h)
        if not _u32.SetClipboardData(CF_UNICODETEXT, h):
            _k32.GlobalFree(h)
            sys.exit("✗ SetClipboardData falló")
    finally:
        _u32.CloseClipboard()


def leer():
    _abrir()
    try:
        h = _u32.GetClipboardData(CF_UNICODETEXT)
        if not h:
            return ""
        p = _k32.GlobalLock(h)
        try:
            return ctypes.wstring_at(p)
        finally:
            _k32.GlobalUnlock(h)
    finally:
        _u32.CloseClipboard()


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    T, ev = a[0], a[1]
    if ev.lower() == "pegar":
        if len(a) < 4:
            sys.exit("uso: <T> pegar <adN> <bK> [archivo.txt|-]")
        pieza, bloque = a[2], a[3]
        src = a[4] if len(a) > 4 else "-"
        if src == "-":
            sys.stdin.reconfigure(encoding="utf-8")
            texto = sys.stdin.read()
        else:
            texto = Path(src).read_text(encoding="utf-8")
        texto = texto.strip().replace("\r\n", "\n")
        if len(texto) < 20:
            sys.exit(f"✗ prompt vacío o muy corto ({len(texto)} car.)")
        copiar(texto.replace("\n", "\r\n"))
        ok = leer().replace("\r\n", "\n") == texto
        anotar(T, "PEGAR", pieza, bloque, f"{len(texto)} car." + ("" if ok else " · ✗ NO VERIFICADO"))
        if not ok:
            sys.exit("✗ el portapapeles no quedó igual al prompt: NO pegues")
        print(f"  portapapeles OK ({len(texto)} car.): «{texto[:60]}…» → clic en el texto, ctrl+a, ctrl+v")
        return 0
    if ev.lower() == "esperar":
        lo, hi = float(a[2]), float(a[3])
        s = round(random.uniform(lo, hi), 1)
        print(f"  pausa de {s} s (al azar entre {lo:g} y {hi:g})", flush=True)
        time.sleep(s)
        anotar(T, "PAUSA", "", "", f"{s} s")
        return 0
    E = ev.upper()
    if E not in EVENTOS:
        sys.exit(f"✗ evento desconocido «{ev}» (uno de: pegar, esperar, {', '.join(sorted(EVENTOS))})")
    if E in ("LISTO", "ENVIADO"):
        if len(a) < 4:
            sys.exit(f"uso: <T> {E} <adN> <bK> [nota]")
        anotar(T, E, a[2], a[3], " ".join(a[4:]))
    else:
        anotar(T, E, "", "", " ".join(a[2:]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
