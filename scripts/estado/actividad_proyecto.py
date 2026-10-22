# -*- coding: utf-8 -*-
"""actividad_proyecto.py — ¿otra sesión está trabajando AHORA en este proyecto? Correrlo ANTES de lanzar agentes
`editor` de corrección sobre un proyecto ya entregado.

    python scripts/estado/actividad_proyecto.py FOUNDER/FOUNDER-R4-MADRE [FOUNDER/FOUNDER-R4-SUSC] [--min 15]

Imprime, por pieza (adN), cuántos archivos se escribieron en los últimos N minutos (default 15) y el último, más los
procesos vivos cuya línea de comando nombra el proyecto (editar.py, cierre, remotion, ffmpeg…). Termina con
`LIBRE` (exit 0) u `OCUPADO` (exit 1).
Por qué (07-10): con R4-MADRE «sin tocar desde las 10:21» se lanzaron 4 agentes de corrección a las 11:20 y OTRA sesión
estaba re-armando ad3, aplicando texto en ad2 y cerrando ad5/ad6 en ese mismo momento; los agentes frenaron por la
línea del brief «si algo de edit/ cambió en los últimos 15 min, pará» — ese chequeo es esto, hecho una vez y local.
"""
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402  (sin ventana de consola, 09-10)

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"


def main():
    a = sys.argv[1:]
    mins = 15
    if "--min" in a:
        i = a.index("--min"); mins = float(a[i + 1]); del a[i:i + 2]
    lim = time.time() - mins * 60
    ocupado = False
    for proy in a:
        base = Path(proy) if Path(proy).is_absolute() else DL / proy
        if not base.is_dir():                     # 16-10: carpeta con el TIPO (H29-REF)
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
            import tanda_nombre as _TN
            base = _TN.dl_dir(proy)
        por = defaultdict(lambda: [0, 0.0, ""])
        for f in base.rglob("*"):
            try:
                if f.is_file() and f.stat().st_mtime > lim:
                    pieza = f.relative_to(base).parts[0]
                    e = por[pieza]
                    e[0] += 1
                    if f.stat().st_mtime > e[1]:
                        e[1], e[2] = f.stat().st_mtime, str(f.relative_to(base))
            except OSError:
                pass
        print(f"== {base.name}: escrituras en los últimos {mins:g} min")
        for pieza, (n, t, ult) in sorted(por.items()):
            print(f"   {pieza:14} {n:4} archivos · último {time.strftime('%H:%M:%S', time.localtime(t))}  {ult[:70]}")
            if pieza.startswith(("ad", "c")):
                ocupado = True
        if not por:
            print("   (nada)")
        r = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "Get-CimInstance Win32_Process | % { \"$($_.ProcessId) $($_.Name) $($_.CommandLine)\" }"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           **kwargs_sin_ventana())
        vivos = [l for l in r.stdout.splitlines() if base.name in l and "actividad_proyecto" not in l
                 and any(x in l for x in ("python", "ffmpeg", "node"))]
        for l in vivos[:8]:
            print(f"   PROCESO {l[:150]}")
        ocupado = ocupado or bool(vivos)
    print("OCUPADO — otra sesión está trabajando: no lanzar correcciones; pasarle la lista o esperar" if ocupado
          else "LIBRE")
    return 1 if ocupado else 0


if __name__ == "__main__":
    sys.exit(main())
