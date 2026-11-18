# -*- coding: utf-8 -*-
"""COLA CERO con UN solo juez (Ola 1 · ítem 2, revisión real 14-11 B.3).

    python -P -X utf8 scripts/verificar/test_cola_cero.py

⛔ POR QUÉ EXISTE. `build.py` gritaba «!! COLA CERO … puede morder la última sílaba. ESCUCHAR»
sin medir nada. El agente no puede escuchar: re-corría build/anclar probando otro take — 33
vueltas en 14 piezas. El juez que MIDE si un corte muerde ya existía (`qa_cortes`, en
`qa_build`). Ahora build.py le pregunta a ESE juez (`qa_cortes.resumen_cola_cero`): si midió 0
mordidas, la cola cero es un DATO (ninguna línea que `editar.IMPORTA` suba a la consola); si
muerde, sigue el «!!».

CASO REAL: H71-LEAN ad7, corrida de las 23:24:11 del 10-11 (job con todos los `__v2`,
`edit/job.v2.bak.json`): «!! COLA CERO c7-PRODUCTO-OFERTA__v2» y «!! COLA CERO c7-OFERTA__v2» →
el editor volvió a `anclar` dos veces con la corrida ya terminada en verde.
Se corre el `build.py` REAL sobre una copia en un temporal (clips por hard link — sólo lectura;
sin música, que no toca los cortes) y se mide con el `qa_cortes` REAL.

CHEQUEOS
  R1  el caso se reproduce: el build deja esos dos takes con cola cero
  R2  qa_cortes (CLI, el mismo de qa_build) mide 0 mordidas en esos takes
  R3  ninguna línea del build que `editar.IMPORTA` levante habla de cola cero (el arreglo)
  S1  un corte que SÍ muerde (sintético, a mitad de palabra) mantiene el «!!» — no se afloja
  S2  un take que no se puede medir (sin clip) mantiene el «!!» — sin medir no es verde
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
BUILD = Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py"
QA = REPO / "qa_cortes.py"
PIEZA = Path(r"C:\Users\user\Downloads\H71-LEAN\ad7")
JOB_V2 = PIEZA / "edit" / "job.v2.bak.json"
CASO = ["c7-PRODUCTO-OFERTA__v2", "c7-OFERTA__v2"]
ENV = {**os.environ, "PYTHONUTF8": "1"}
sys.path.insert(0, str(REPO))
import editar  # noqa: E402  (IMPORTA: lo que sube a la consola del agente)
import qa_cortes  # noqa: E402


def _link(src, dst):
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def correr_qa(proy, carpeta):
    """Igual que `test_cortes.correr_qa`: el CLI real, veredicto por índice de take."""
    out = subprocess.run([sys.executable, str(QA), str(proy), carpeta], capture_output=True,
                         text=True, encoding="utf-8", env=ENV).stdout
    ver = {}
    for ln in out.splitlines():
        m = re.match(r"^\s{2}(\d+)\s.*?(ok|!! MUERDE|!! CHASQUIDO|· seco|· sin aire)", ln)
        if m:
            ver[int(m.group(1))] = m.group(2)
    return ver, out


def caso_real(tmp):
    res = []
    if not JOB_V2.exists():
        return [(False, f"falta el material del caso real: {JOB_V2}")]
    ad = tmp / "proy" / "ad7"; edit = ad / "edit"; (edit / "transcripts").mkdir(parents=True)
    job = json.load(io.open(JOB_V2, encoding="utf-8"))
    for t in job["takes"]:
        _link(PIEZA / f"{t['m']}.mp4", ad / f"{t['m']}.mp4")
        shutil.copy2(PIEZA / "edit" / "transcripts" / f"{t['m']}.json", edit / "transcripts" / f"{t['m']}.json")
    shutil.copy2(PIEZA / "edit" / "anclas.json", edit / "anclas.json")
    job.update(root=str(ad), music="")
    json.dump(job, io.open(edit / "job.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, str(BUILD), str(edit / "job.json")], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=ENV)
    out = r.stdout + r.stderr
    if r.returncode or not (edit / "timeline.json").exists():
        return [(False, f"build.py falló (rc {r.returncode}):\n{out[-2000:]}")]
    cc = [ln for ln in out.splitlines() if re.search(r"cola cero", ln, re.I)]
    _i = out.find("cola cero en ") if "cola cero en " in out else out.find("con COLA CERO")
    print("  build (cola cero):\n" + "\n".join("    " + ln for ln in cc
                                               + (out[_i:].splitlines()[1:4] if _i >= 0 else [])))
    for m in CASO:
        res.append((any(m in ln for ln in cc), f"R1 el build deja cola cero en {m}"))
    tl = json.load(io.open(edit / "timeline.json", encoding="utf-8"))
    idx = {t["m"]: t["i"] for t in tl["takes"]}
    ver, qout = correr_qa(tmp / "proy", "ad7")
    for m in CASO:
        res.append((ver.get(idx.get(m)) not in (None, "!! MUERDE"),
                    f"R2 qa_cortes en {m}: «{ver.get(idx.get(m), '—')}» (0 mordidas)"))
    suben = [ln for ln in out.splitlines() if editar.IMPORTA.search(ln) and re.search(r"cola cero", ln, re.I)]
    res.append((not suben, "R3 ninguna línea de cola cero sube a la consola (IMPORTA)"
                + ("".join(f"\n          {ln.strip()}" for ln in suben) if suben else "")))
    return res


def casos_sinteticos(tmp):
    """El juez no se afloja: corte a mitad de palabra = «!!»; sin poder medir = «!!»."""
    res = []
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import test_cortes as TC  # noqa: E402  (la síntesis de voz de la batería del corte)
    audio, ver, ws = TC.armar([TC.S(.3), TC.W("Hola", .35), TC.S(.12), TC.W("mundo.", .5), TC.S(.8)])
    TC.verdad_de_senal(audio, ver)
    clip = tmp / "muerde.mp4"; TC.a_mp4(audio, clip)
    tr = tmp / "muerde.json"
    json.dump({"words": ws}, io.open(tr, "w", encoding="utf-8"), ensure_ascii=False)
    a1 = TC.fonde(ver, "mundo.")["on"] + .3                     # = I1 de test_cortes
    lin = qa_cortes.resumen_cola_cero([("sint-muerde", clip, tr, a1)])
    sube = [ln for ln in lin if editar.IMPORTA.search(ln)]
    res.append((bool(sube) and any("sint-muerde" in ln for ln in lin),
                "S1 corte a mitad de palabra → sigue «!!» (sube a la consola)"))
    lin2 = qa_cortes.resumen_cola_cero([("sin-clip", tmp / "no-existe.mp4", tr, 1.0)])
    res.append((any(editar.IMPORTA.search(ln) for ln in lin2), "S2 take sin medir → sigue «!!»"))
    return res


def main():
    tmp = Path(tempfile.mkdtemp(prefix="test_cola_cero_"))
    try:
        print("=== COLA CERO · caso real H71-LEAN ad7 (job __v2 del 10-11 23:24)\n")
        res = caso_real(tmp)
        print("\n=== COLA CERO · el juez no se afloja (sintéticos)\n")
        try:
            res2 = casos_sinteticos(tmp)
        except AttributeError as e:          # antes del arreglo `qa_cortes` no tenía el resumen
            res2 = [(False, f"S1/S2 qa_cortes no expone resumen_cola_cero ({e})")]
        res += res2
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for ok, msg in res:
        print(f"  {'✓' if ok else '✗'} {msg}")
    print("\n" + "=" * 60)
    if all(ok for ok, _ in res):
        print("OK — cola cero: un solo juez (qa_cortes); sólo lo que muerde sube.")
        return 0
    print("!! FALLA — ver arriba.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
