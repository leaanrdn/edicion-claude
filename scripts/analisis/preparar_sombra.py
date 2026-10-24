# -*- coding: utf-8 -*-
"""preparar_sombra.py — arma la SOMBRA de H61 v1 para medir el motor sin tocar nada real (auditoría 24-10, F3). 0 tokens.

    python scripts/analisis/preparar_sombra.py --corrida <nombre> [--piezas ad1,ad4] [--entradas <dir>] [--golden <dir>]

- Copia las entradas CONGELADAS (`golden/_entradas_v1/`: adN/01.mp4, _tomas.json, edit/*.json, transcripts, _edicion.json)
  a `Downloads/FOUNDER/_SOMBRA-AUDITORIA-2410/` (bajo FOUNDER → se encienden FV4 y verdes_auto; con «_» → los ledgers de
  b-roll la podan; sin H/R → `tanda_nombre` no la resuelve como H61 ni registra costo).
- Reescribe en TODOS los .json de la sombra cada ruta a la carpeta real de H61 → la sombra, y `entrega` de
  `_edicion.json` → `golden/<corrida>/` (lo que `editar.py` entrega va ahí; `FINAL_CLAUDE` lo exporta `sombra_tanda.py`).
- ABORTA (rc 3) si después de reescribir queda algún string con «FINAL CLAUDE» o con la carpeta real de H61.
"""
import argparse
import json
import re
import shutil
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
AUD = DL / "AUDITORIA-SISTEMA-2026-10-24"
SOMBRA = DL / "FOUNDER" / "_SOMBRA-AUDITORIA-2410"
ORIG = DL / "FOUNDER" / "FOUNDER-H61-RENOVADA-5"
PIEZAS = [f"ad{i}" for i in range(1, 7)]
RX_ORIG = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+user[\\/]+Downloads[\\/]+FOUNDER[\\/]+FOUNDER-H61-RENOVADA-5", re.I)
RX_ORIG_POSIX = re.compile(r"/c/Users/user/Downloads/FOUNDER/FOUNDER-H61-RENOVADA-5", re.I)
RX_FINAL = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+user[\\/]+Downloads[\\/]+FINAL CLAUDE[\\/]+FOUNDER-H61-RENOVADA-5[^\"\\/]*", re.I)
# prohibido = una ruta ABSOLUTA a FINAL CLAUDE o a la carpeta real (un NOMBRE de archivo con «H61» o `guiones/…` relativo
# al repo —sólo se lee— no cuenta)
PROHIBIDO = re.compile(r"Downloads[\\/]+FINAL CLAUDE|" + RX_ORIG.pattern + "|" + RX_ORIG_POSIX.pattern, re.I)


def reescribir(v, entrega):
    """Recorre el json y cambia cada string que apunta a H61 real (carpeta o entrega) por la sombra / golden."""
    if isinstance(v, dict):
        return {k: reescribir(x, entrega) for k, x in v.items()}
    if isinstance(v, list):
        return [reescribir(x, entrega) for x in v]
    if isinstance(v, str):
        s = RX_FINAL.sub(entrega.as_posix(), v)
        s = RX_ORIG.sub(SOMBRA.as_posix(), s)
        s = RX_ORIG_POSIX.sub(SOMBRA.as_posix(), s)
        return s
    return v


def prohibidos(v, donde, out):
    if isinstance(v, dict):
        for k, x in v.items():
            prohibidos(x, f"{donde}.{k}", out)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            prohibidos(x, f"{donde}[{i}]", out)
    elif isinstance(v, str) and PROHIBIDO.search(v):
        out.append((donde, v[:160]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corrida", required=True)
    ap.add_argument("--piezas", default=",".join(PIEZAS))
    ap.add_argument("--entradas", default=str(AUD / "golden" / "_entradas_v1"))
    ap.add_argument("--golden", default=str(AUD / "golden"))
    ap.add_argument("--desde-real", action="store_true",
                    help="copia la pieza REAL entera (con intermedios y su entregable de `entrega`) a `<sombra>-V2`: para "
                         "medir el CIERRE (codo de paralelismo) sobre lo ya entregado, sin tocar lo real")
    a = ap.parse_args()
    global SOMBRA
    piezas = [p.strip() for p in a.piezas.split(",") if p.strip()]
    entrega = Path(a.golden) / a.corrida
    if a.desde_real:
        SOMBRA = SOMBRA.with_name(SOMBRA.name + "-V2")
        ent = ORIG
        ed_real = json.loads((ORIG / "_edicion.json").read_text(encoding="utf-8"))
    else:
        ent = Path(a.entradas)
    if not ent.is_dir() or any(not (ent / p / "01.mp4").exists() for p in piezas):
        sys.exit(f"!! faltan entradas en {ent}")
    entrega.mkdir(parents=True, exist_ok=True)
    SOMBRA.mkdir(parents=True, exist_ok=True)
    for p in piezas:
        if (SOMBRA / p).exists():
            shutil.rmtree(SOMBRA / p)
        shutil.copytree(ent / p, SOMBRA / p, ignore=shutil.ignore_patterns("edit_v1", "_old*", "*.bak*"))
        for viejo in ("_INFORME.json", "edit/_ROJO.md", "edit/_etapas.json"):   # estado anterior: lo rehace el cierre
            (SOMBRA / p / viejo).unlink(missing_ok=True)
        if a.desde_real:                                   # el entregable REAL, con el nombre que buscará el cierre
            e_dir = Path((ed_real.get(p) or {}).get("entrega") or "")
            src = e_dir / f"{ORIG.name}-{p}.mp4"
            if not src.exists():
                sys.exit(f"!! no encuentro el entregable de {p}: {src}")
            shutil.copy2(src, entrega / f"{SOMBRA.name}-{p}.mp4")
    if (SOMBRA / "_logs").exists():
        shutil.rmtree(SOMBRA / "_logs")
    for f in ("_edicion.json", "_DECISIONES.md", "_DECISIONES-COORDINADOR.md"):
        if (ent / f).exists():
            shutil.copy2(ent / f, SOMBRA / f)
    # `fin_de_toma` lee las transcripciones de los CRUDOS en `<tanda>-CRUDOS/transcripts/` (sólo lectura; copia)
    cr_real, cr_sombra = ORIG.with_name(ORIG.name + "-CRUDOS") / "transcripts", SOMBRA.with_name(SOMBRA.name + "-CRUDOS") / "transcripts"
    if cr_real.is_dir():
        shutil.copytree(cr_real, cr_sombra, dirs_exist_ok=True)
    malos, n = [], 0
    for j in [SOMBRA / "_edicion.json", *[q for p in piezas for q in (SOMBRA / p).rglob("*.json")]]:
        try:
            d = json.loads(j.read_text(encoding="utf-8"))
        except (ValueError, UnicodeDecodeError):
            continue
        d = reescribir(d, entrega)
        if j.name == "_edicion.json":
            for k, v in d.items():
                if isinstance(v, dict) and (k.startswith("ad") or k == "_default"):
                    v["entrega"] = entrega.as_posix()
        prohibidos(d, j.relative_to(SOMBRA).as_posix(), malos)
        j.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        n += 1
    (SOMBRA / "_SOMBRA.json").write_text(json.dumps({
        "corrida": a.corrida, "preparado": time.strftime("%Y-%m-%d %H:%M:%S"), "entradas": ent.as_posix(),
        "entrega": entrega.as_posix(), "piezas": piezas, "origen_real": ORIG.as_posix()}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    if malos:
        for donde, v in malos[:20]:
            print(f"  !! {donde}: {v}")
        print(f"ABORTA: {len(malos)} rutas siguen apuntando a FINAL CLAUDE o a H61 real")
        sys.exit(3)
    print(f"sombra lista: {len(piezas)} piezas · {n} json reescritos · entrega → {entrega} · {SOMBRA}")


if __name__ == "__main__":
    main()
