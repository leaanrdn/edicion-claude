# -*- coding: utf-8 -*-
"""ram_commit.py — ¿se puede lanzar otro editor/agente/control pesado? Commit de RAM contra el tope ÚNICO (12-11, H74)

    python scripts/comun/ram_commit.py          # «commit 67 % · OK lanzar (< 90)» (rc 0) · «… · ESPERAR (≥ 90)» (rc 1)
    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun.ram_commit import UMBRAL_COMMIT_PCT, commit_pct, puede_lanzar
    commit_pct()        -> 67.3   (None si no se pudo medir)
    memoria()           -> (commit_pct, ram_fisica_pct)
    puede_lanzar(pct)   -> pct < UMBRAL_COMMIT_PCT  (sin medir → True: la medición rota nunca frena)
    linea(pct)          -> la línea del CLI

UNA sola fuente (antes el 85/90 estaba repetido en 3 scripts y noche.py mezclaba 90 para entrar y 85 para salir; el
coordinador frenó editores de H74 con commit 89 % creyendo que el tope era 85). El umbral es una DECISIÓN de Leandro:
`scripts/comun/decisiones/ram_commit.json` → `umbral_commit_pct` (90 desde el 10-11). La medición es la de siempre, sin
PowerShell: ctypes `GlobalMemoryStatusEx`, commit = (ullTotalPageFile − ullAvailPageFile) / ullTotalPageFile.
La usan: el COORDINADOR antes de lanzar cada editor (este CLI), `scripts/noche/noche.py` (correr), `scripts/verificar/
cierre_pieza.py` (`_commit_pct` + default de CIERRE_RAM_MAX), `scripts/estado/quien_frena.py` (TOPE + medición; de ahí
`scripts/componer/fab_motor.esperar_ram`) y `scripts/estado/muestreo_maquina.py` (`_memoria`).
Test: scripts/verificar/test_ram_commit.py.
"""
import math
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
from comun import decisiones  # noqa: E402

UMBRAL_COMMIT_PCT = float(decisiones.valor("ram_commit", "umbral_commit_pct"))


def memoria():
    """(commit_pct, ram_pct): commit sobre el LÍMITE de commit (el que corta renders) · ram = memoria física en uso.
    (None, None) si no se puede medir (no Windows / ctypes)."""
    try:
        import ctypes

        class MS(ctypes.Structure):
            _fields_ = [("l", ctypes.c_ulong), ("m", ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in
                                                                          ("tf", "af", "tp", "ap", "tv", "av", "ae")]
        m = MS()
        m.l = ctypes.sizeof(MS)
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
            return None, None
        commit = 100.0 * (m.tp - m.ap) / m.tp if m.tp else None
        ram = 100.0 * (m.tf - m.af) / m.tf if m.tf else None
        return commit, ram
    except Exception:  # noqa: BLE001
        return None, None


def commit_pct():
    return memoria()[0]


def puede_lanzar(pct=None):
    pct = commit_pct() if pct is None else pct
    return pct is None or pct < UMBRAL_COMMIT_PCT


def _n(x):
    return f"{x:.0f}" if float(x).is_integer() else f"{x:g}"


def linea(pct=None):
    """El % se TRUNCA (89,6 → «89 %», nunca «90 % · OK»): la cifra que se lee coincide con la comparación."""
    pct = commit_pct() if pct is None else pct
    if pct is None:
        return f"commit ? % · no se pudo medir (tope {_n(UMBRAL_COMMIT_PCT)}) — no frena"
    if pct < UMBRAL_COMMIT_PCT:
        return f"commit {math.floor(pct)} % · OK lanzar (< {_n(UMBRAL_COMMIT_PCT)})"
    return f"commit {math.floor(pct)} % · ESPERAR (≥ {_n(UMBRAL_COMMIT_PCT)})"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    pct = commit_pct()
    print(linea(pct))
    sys.exit(0 if puede_lanzar(pct) else 1)
