# -*- coding: utf-8 -*-
"""liberar_disco.py — cuánto espacio hay en C:, QUÉ lo ocupa y qué se puede liberar sin riesgo. Borra SÓLO con --aplicar
y sólo las categorías que se le pasen (Leandro decide; el modo automático deniega borrar sin su OK, 07-10).

    python scripts/sistema/liberar_disco.py                       # diagnóstico, no borra nada
    python scripts/sistema/liberar_disco.py --aplicar temp        # borra Temp con > 2 días
    python scripts/sistema/liberar_disco.py --necesito 6.5        # ¿entran 6,5 GB? (antes de bajar un modelo)

Por qué (07-10): el disco pasó de 15 a 0,8 GB libres en minutos SIN ningún archivo nuestro: Windows agrandó
`C:\\pagefile.sys` a 40 GB bajo presión de RAM/VRAM (se achica al reiniciar). Se perdió una vuelta buscando archivos.
Categorías: temp (`%TEMP%` > 2 días) · pip (caché de pip) · hf-sin-uso (modelos del caché de Hugging Face que ningún
script del repo nombra) — el pagefile sólo se informa (lo achica un reinicio).
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sin_ventana import kwargs_sin_ventana  # noqa: E402  (nunca abrir ventanas de consola, 09-10)

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
GB = 1024 ** 3


def tam(p):
    t = 0
    for r, _, fs in os.walk(p):
        for f in fs:
            try:
                t += os.path.getsize(os.path.join(r, f))
            except OSError:
                pass
    return t


def temp_viejos(dias=2):
    lim, out = time.time() - dias * 86400, []
    for r, _, fs in os.walk(os.environ.get("TEMP", "")):
        for f in fs:
            p = os.path.join(r, f)
            try:
                if os.path.getmtime(p) < lim:
                    out.append((p, os.path.getsize(p)))
            except OSError:
                pass
    return out


def hf_sin_uso():
    hub = Path.home() / ".cache" / "huggingface" / "hub"
    if not hub.exists():
        return []
    codigo = ""
    for f in (RAIZ / "scripts").rglob("*.py"):
        try:
            codigo += f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            pass
    out = []
    for d in hub.glob("models--*"):
        nombre = d.name.split("--", 2)[-1]          # p. ej. gemma-4-E4B-it-GGUF
        if nombre not in codigo and nombre.split("-GGUF")[0] not in codigo:
            out.append((str(d), tam(d)))
    return out


def main():
    a = sys.argv[1:]
    if "--aplicar" in a and a[a.index("--aplicar") + 1:a.index("--aplicar") + 2] == ["tandas"]:
        import liberar_tandas      # §32 (24-10): medios de UNA tanda cerrada, con OK y control de broll_reuso_founder
        return liberar_tandas.aplicar(a)
    libre =shutil.disk_usage("C:\\").free
    print(f"C: libre {libre / GB:.1f} GB")
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "Get-CimInstance Win32_PageFileUsage | % { \"$($_.Name) asignado $($_.AllocatedBaseSize) MB - "
                        "uso $($_.CurrentUsage) MB - pico $($_.PeakUsage) MB\" }"],   # sin «·»: PowerShell sale en cp1252
                       capture_output=True, text=True, encoding="utf-8", errors="replace", **kwargs_sin_ventana())
    print("pagefile: " + " ".join(l.strip() for l in r.stdout.splitlines() if l.strip()) +
          " (asignado mucho mayor que el uso = lo achica REINICIAR la PC)")
    print("  ⚠ hf-sin-uso = ningún .py del repo lo nombra; puede usarlo otro entorno (whisper de video-use, TTS): "
          "preguntar a Leandro antes de --aplicar hf-sin-uso")
    cats = {"temp": temp_viejos(), "pip": [(str(p), tam(p)) for p in
                                            [Path(os.environ.get("LOCALAPPDATA", "")) / "pip" / "Cache"] if p.exists()],
            "hf-sin-uso": hf_sin_uso()}
    for c, items in cats.items():
        print(f"  {c:11} {sum(s for _, s in items) / GB:6.1f} GB  ({len(items)} {'archivos' if c == 'temp' else 'carpetas'})"
              + ("" if c == "temp" else "  " + ", ".join(Path(p).name for p, _ in items[:6])))
    if "--necesito" in a:
        n = float(a[a.index("--necesito") + 1])
        ok = libre / GB - n >= 2
        print(("ENTRA" if ok else "NO ENTRA") + f": quedarían {libre / GB - n:.1f} GB (piso de seguridad 2 GB para renders)")
        if not ok:
            return 1
    if "--aplicar" in a:
        borrar = [x for x in a[a.index("--aplicar") + 1:] if not x.startswith("--")]
        lib = 0
        for c in borrar:
            for p, s in cats.get(c, []):
                try:
                    (shutil.rmtree if os.path.isdir(p) else os.remove)(p)
                    lib += s
                except OSError:
                    pass
        print(f"liberado {lib / GB:.1f} GB · C: libre {shutil.disk_usage('C:/').free / GB:.1f} GB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
