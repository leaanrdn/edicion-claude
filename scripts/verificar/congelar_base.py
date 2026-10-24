#!/usr/bin/env python
"""congelar_base.py <T> <pieza> [--dest <dir>] [--sin-copia-mp4] — ONE-SHOT F0.

Copia a _pg/oneshot/base/<T>__<pieza>/ (T con '/' -> '_') lo necesario para comparar después con
comparar_salida.py: final.mp4, master.ass, edit/*.json, _INFORME.json, _etapas.json, logs/ (gates del cierre),
framemd5_video.txt / framemd5_audio.txt (precalculados) y meta.json.
Lee el PLAYGROUND (Downloads/<T>/<pieza>). Decodifica el final UNA vez (CPU, sin GPU).
rc 0 = congelado · 2 = falta algo.
"""
import argparse
import hashlib
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import comparar_salida as cs  # noqa: E402

PG = Path(__file__).resolve().parents[4]  # .../PLAYGROUND (scripts/verificar -> EdicionClaude -> Downloads -> PLAYGROUND)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--dest", default=None, help="carpeta destino (def.: PLAYGROUND/_pg/oneshot/base/<T>__<pieza>)")
    ap.add_argument("--sin-copia-mp4", action="store_true", help="no copia el mp4 (sólo framemd5 + sha)")
    ap.add_argument("--mp4", default=None, help="entregable explícito (24-10 auditoría: sombra / V1 en FINAL CLAUDE)")
    a = ap.parse_args()
    # 24-10 (auditoría F3): <tanda> puede ser una ruta ABSOLUTA (la sombra en FOUNDER/_SOMBRA-…, o H61 real para la V1)
    pdir = (Path(a.tanda) if Path(a.tanda).is_absolute() else PG / "Downloads" / a.tanda) / a.pieza
    ed = pdir / "edit"
    if not ed.is_dir():
        print(f"ERROR: no existe {ed}", file=sys.stderr)
        return 2
    dest = Path(a.dest) if a.dest else PG / "_pg" / "oneshot" / "base" / f"{a.tanda.replace('/', '_')}__{a.pieza}"
    (dest / "edit").mkdir(parents=True, exist_ok=True)
    meta = {"tanda": a.tanda, "pieza": a.pieza, "congelado": time.strftime("%F %T"), "archivos": {}}

    mp4 = Path(a.mp4) if a.mp4 else ed / "final.mp4"
    if not mp4.exists():  # fallback: el entregable por nombre
        for c in (PG / "Downloads" / "FINAL CLAUDE").rglob(f"*{a.pieza}*.mp4"):
            mp4 = c
            break
    if not mp4.exists():
        print("ERROR: no hay final.mp4 ni entregable", file=sys.stderr)
        return 2
    meta["mp4_origen"] = str(mp4)
    meta["mp4_sha"] = sha(mp4)
    if not a.sin_copia_mp4:
        shutil.copy2(mp4, dest / "final.mp4")
    for st, nom in (("v", "framemd5_video.txt"), ("a", "framemd5_audio.txt")):
        fm, err = cs.framemd5(mp4, st)
        if fm is None:
            print(f"AVISO {nom}: {err}", file=sys.stderr)
            continue
        (dest / nom).write_text(_fm_txt(fm), encoding="utf-8")
        meta["archivos"][nom] = len(fm)
    for nombre, origen, rel in (
        ("master.ass", ed / "master.ass", "master.ass"),
        ("_INFORME.json", pdir / "_INFORME.json", "_INFORME.json"),
        ("_etapas.json", ed / "_etapas.json", "_etapas.json"),
    ):
        if origen.exists():
            shutil.copy2(origen, dest / rel)
            meta["archivos"][nombre] = origen.stat().st_size
    n = 0
    for j in sorted(ed.glob("*.json")):
        if j.name == "_etapas.json":
            continue
        shutil.copy2(j, dest / "edit" / j.name)
        n += 1
    meta["archivos"]["edit/*.json"] = n
    lg = pdir.parent / "_logs" / f"{a.pieza}_cierre"
    if lg.is_dir():
        (dest / "logs").mkdir(exist_ok=True)
        k = 0
        for f in lg.glob("*.log"):
            shutil.copy2(f, dest / "logs" / f.name)
            k += 1
        meta["archivos"]["logs/*.log"] = k
    (dest / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"congelado -> {dest}  ({meta['archivos']})")
    return 0


def _fm_txt(fm):
    # formato mínimo que parse_framemd5 entiende: stream,dts,pts,dur,size,md5 con tb 1/1 y t en segundos
    # (guardamos el tiempo ya en segundos: pts = t con #tb 1/1000000 para no perder precisión)
    L = ["#tb 0: 1/1000000"]
    for t, m in fm:
        L.append(f"0, 0, {int(round(t * 1000000))}, 0, 0, {m}")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    sys.exit(main())
