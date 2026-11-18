# -*- coding: utf-8 -*-
"""analizar_por_tandas.py — análisis local de referencias EN TANDAS CHICAS, para lanzar cada agente apenas su ref está lista.

    .venv-voz/Scripts/python.exe scripts/verificar/analizar_por_tandas.py <Downloads/X> "S05,S17;P01,P03,S01;…" [--hilos 2]

Por qué (06-11, Leandro: «mas esfuerzo de maquina. si se puede analizar las refes y apenas termine uno lanzar el agente»):
`analizar_referencias.py --sin-gemini` escribe el resultado final de CADA ref (`_analisis/<ref>.json`) recién cuando
terminan TODAS (Gemma V, música M y fusión F corren al final para todas juntas) → con 26 refs ningún agente arrancaba
antes de ~2-3 h. Acá cada tanda chica es una corrida `--solo` (las etapas ya hechas salen del caché `_work_sin_gemini/`)
seguida de `planos_a_cuadros.py` para esas refs; al terminar cada una se agrega a `<X>/_logs/por_tandas.log`:
    LISTO S05,S17 · rc 0 · 4.1 min
(las que fallan: `FALLO <ref>: …`). El coordinador vigila ese log (Monitor) y lanza los agentes de ANÁLISIS de esas refs.
Una tanda a la vez (la GPU es una sola: Gemma pide ~8 GB). Al final corre UNA pasada completa sin `--solo` (todo en
caché) para dejar `_ESTRUCTURA.md` entero y el caché global (`ref_cache`) guardado.
"""
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
PY = sys.executable


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    carpeta = Path(a[0]).resolve()
    tandas = [[r.strip() for r in t.split(",") if r.strip()] for t in a[1].split(";") if t.strip()]
    hilos = a[a.index("--hilos") + 1] if "--hilos" in a else "2"
    log_p = carpeta / "_logs" / "por_tandas.log"
    log_p.parent.mkdir(parents=True, exist_ok=True)
    an = carpeta / "_referencias" / "_analisis"

    def log(m):
        with open(log_p, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%H:%M:%S')} {m}\n")
        print(m, flush=True)

    log(f"=== {len(tandas)} tandas · {sum(map(len, tandas))} refs · hilos {hilos} ===")
    for refs in tandas:
        t0 = time.time()
        log(f"ANALIZANDO {','.join(refs)}")
        rc = subprocess.run([PY, str(EDIC / "scripts" / "verificar" / "analizar_referencias.py"), str(carpeta), "--sin-gemini",
                             "--solo", ",".join(refs), "--hilos", hilos], cwd=EDIC,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
        ok = [r for r in refs if (an / f"{r}.json").exists()]
        for r in refs:
            if r not in ok:
                log(f"FALLO {r}: sin _analisis/{r}.json (ver _logs/analizar_referencias.log)")
        if ok:
            p = subprocess.run([PY, str(EDIC / "scripts" / "verificar" / "planos_a_cuadros.py"), str(carpeta), *ok], cwd=EDIC,
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            if p.returncode:
                log(f"FALLO planos_a_cuadros {','.join(ok)}: {(p.stderr or p.stdout)[-300:]}")
            ok = [r for r in ok if (an / f"{r}_PLANOS.json").exists()]
            # refs largas (≥40 planos) → hojas de contacto para que el agente vea TODOS los planos (06-11, S05 = 184)
            subprocess.run([PY, "-P", str(EDIC / "scripts" / "verificar" / "hoja_contacto_planos.py"), str(carpeta), *ok, "--min", "40"],
                           cwd=EDIC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        log(f"LISTO {','.join(ok) or '-'} · rc {rc} · {(time.time() - t0) / 60:.1f} min")
    t0 = time.time()
    rc = subprocess.run([PY, str(EDIC / "scripts" / "verificar" / "analizar_referencias.py"), str(carpeta), "--sin-gemini",
                         "--hilos", hilos], cwd=EDIC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
    # 06-11 (PR13/O07): la pasada final RECUPERA refs que fallaron (candado GPU) pero sin esto quedaban sin
    # `_PLANOS.json` ni cuadros → el agente no tenía qué mirar. Las recuperadas pasan por planos + hojas y dan su LISTO.
    rec = [r for r in sum(tandas, []) if (an / f"{r}.json").exists() and not (an / f"{r}_PLANOS.json").exists()]
    if rec:
        p = subprocess.run([PY, str(EDIC / "scripts" / "verificar" / "planos_a_cuadros.py"), str(carpeta), *rec], cwd=EDIC,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if p.returncode:
            log(f"FALLO planos_a_cuadros {','.join(rec)}: {(p.stderr or p.stdout)[-300:]}")
        rec = [r for r in rec if (an / f"{r}_PLANOS.json").exists()]
        subprocess.run([PY, "-P", str(EDIC / "scripts" / "verificar" / "hoja_contacto_planos.py"), str(carpeta), *rec, "--min", "40"],
                       cwd=EDIC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        log(f"LISTO {','.join(rec) or '-'} · recuperadas en la pasada final")
    log(f"=== FIN · pasada completa rc {rc} · {(time.time() - t0) / 60:.1f} min ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
