# -*- coding: utf-8 -*-
"""quien_frena.py — «¿por qué está lenta la máquina?» en ≤15 líneas (12-10, R74: 5 editores lentos).

    python scripts/estado/quien_frena.py          (sin argumentos; salida 1 si el commit de RAM ≥ UMBRAL_COMMIT_PCT = 90 %)
    (sólo el sí/no para lanzar otro editor: `python scripts/comun/ram_commit.py`, una línea, sin PowerShell)

Muestra: % de commit de RAM · los 6 procesos con más memoria privada (pid, GB, línea de comando) · quién tiene los
turnos de GPU y Whisper (`comun/gpu_lock`) · y marca «OTRA SESIÓN» si un proceso trae el scratchpad de otra sesión.
Sin ventanas (usa `sistema/sin_ventana`). No mata nada: frenar un proceso de otra sesión se le pregunta a Leandro.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
sys.path.insert(0, str(RAIZ))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
try:
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # noqa: BLE001
    def kwargs_sin_ventana(**_):
        return {"creationflags": 0x08000000} if sys.platform == "win32" else {}

from comun.ram_commit import UMBRAL_COMMIT_PCT, commit_pct  # noqa: E402,F401  12-11: tope y medición ÚNICOS (ctypes)
TOPE = UMBRAL_COMMIT_PCT   # lo lee también scripts/componer/fab_motor.esperar_ram (por el rc de este script)
SCRATCH = re.compile(r"claude[\\/]+([^\\/\s\"']+)[\\/]+([0-9a-f]{8}-[0-9a-f-]{27,})[\\/]+scratchpad", re.I)


def _ps(cmd):
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", cmd], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=60, **kwargs_sin_ventana())
    return r.stdout.strip()


def procesos(n=6):
    """Los n con más memoria privada; cada uno con `_padre` = «pid nombre línea-corta» de su proceso padre (12-10)."""
    s = _ps("Get-CimInstance Win32_Process | Select-Object "
            "ProcessId,ParentProcessId,Name,PrivatePageCount,CommandLine | ConvertTo-Json -Compress")
    try:
        d = json.loads(s)
    except ValueError:
        return []
    d = [d] if isinstance(d, dict) else d
    por_pid = {p.get("ProcessId"): p for p in d}
    d.sort(key=lambda p: p.get("PrivatePageCount") or 0, reverse=True)
    top = d[:n]
    for p in top:
        pa = por_pid.get(p.get("ParentProcessId"))
        if pa:
            cl = (pa.get("CommandLine") or "").replace("\n", " ")
            cl = re.sub(r"^\"?[^\"]*?([^\\/\"]+?\.exe)\"?\s*", r"\1 ", cl)
            p["_padre"] = f"{pa.get('ProcessId')} {pa.get('Name')} {cl[:70]}".rstrip()
        else:
            p["_padre"] = f"{p.get('ParentProcessId')} (ya no existe)"
    return top


def turnos():
    try:
        from comun.gpu_lock import LOCK, WLOCK, quien_lo_tiene
        return [("gpu", quien_lo_tiene(LOCK)), ("whisper", quien_lo_tiene(WLOCK))]
    except Exception:  # noqa: BLE001
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "comun" / "gpu_lock.py"), "--estado"],
                           capture_output=True, text=True, **kwargs_sin_ventana())
        return [(l.split(None, 1)[0], l.split(None, 1)[1]) for l in r.stdout.splitlines() if " " in l]


def main():
    pct = commit_pct()
    print(f"commit de RAM: {pct:.0f} %{'  ← ALTO (≥ %d)' % TOPE if pct is not None and pct >= TOPE else ''}"
          if pct is not None else "commit de RAM: no se pudo medir")
    # uuid de ESTA sesión: el que aparece en el entorno heredado (TEMP/TMP/CLAUDE_*) o en el cwd
    import os
    txt = " ".join(list(os.environ.values()) + [os.getcwd()]).lower()
    PROPIA = {u.lower() for _, u in SCRATCH.findall(txt)}
    for p in procesos():
        cl = (p.get("CommandLine") or p.get("Name") or "").replace("\n", " ")
        gb = (p.get("PrivatePageCount") or 0) / 1e9
        marca = ""
        m = SCRATCH.search(cl)
        if m and m.group(2).lower() not in PROPIA:
            marca = "  ⚠ OTRA SESIÓN → preguntar a Leandro antes de frenarlo"
        elif m:
            marca = "  (esta sesión)"
        print(f"  pid {p['ProcessId']:>6}  {gb:5.1f} GB  {cl[:120]}{marca}")
        print(f"                       ↑ padre: {p.get('_padre', '?')}")
    for n, t in turnos():
        print(f"turno {n}: {t}")
    return 1 if pct is not None and pct >= TOPE else 0


if __name__ == "__main__":
    sys.exit(main())
