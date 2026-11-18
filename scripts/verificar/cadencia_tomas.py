# -*- coding: utf-8 -*-
"""cadencia_tomas.py — ¿qué tomas a-roll de una pieza YA EDITADA hablan más lento que lo planeado, y cuánto acelerarlas?
(Leandro 18-11, H77: «los clips a-roll que quedaron con cadencia de habla menor a lo planeado, podés aumentarle la
velocidad hasta un x1.06»). SOLO LECTURA.

    python -P scripts/verificar/cadencia_tomas.py <T> [adN ...] [--tope 1.06] [--umbral 1.02] [--json salida.json]

Por toma (de `edit/timeline.json`, palabras en tiempo de SALIDA = como se entregó, sin los silencios recortados):
sílabas del texto dicho / (fin de la última palabra − inicio de la primera) contra el OBJETIVO de su ref
(`_referencias/_cadencia.json[ref].sil_s_es_objetivo`, de `scripts/analisis/cadencia_ref.py`; la ref de cada pieza sale del
guion «## N · … RÉPLICA refM»). Factor = objetivo / medido, acotado a --tope; < --umbral → no se toca (ruido de las marcas
de Whisper ~±0,08 s). Sin ref medida → objetivo = 6,0 sil/s (castellano conversado). La aceleración se hace en el CLIP
FUENTE antes del job (setpts + atempo, conserva el tono) y se re-transcribe: reglas/EDICION-CORTES-Y-MOTOR.md § hook y CTA.
"""
import argparse
import json
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
from cadencia_ref import silabas_es  # noqa: E402

OBJ_DEFAULT = 6.0


def ref_de_piezas(T):
    """{n_pieza: n_ref} leyendo «## N · … RÉPLICA refM» del guion de la tanda."""
    out = {}
    g = EDIC / "guiones" / T.split("-")[0]
    for md in g.glob("*.md"):
        for m in re.finditer(r"^## (\d+) · .*?RÉPLICA ref(\d+)", md.read_text(encoding="utf-8"), re.M):
            out[int(m.group(1))] = m.group(2)
    return out


def medir(T, pieza, cad, refs, tope, umbral):
    tl = json.loads((DL / T / pieza / "edit" / "timeline.json").read_text(encoding="utf-8"))
    n = int(re.sub(r"\D", "", pieza) or 0)
    ref = refs.get(n)
    obj = (cad.get(ref) or {}).get("sil_s_es_objetivo", OBJ_DEFAULT) if ref else OBJ_DEFAULT
    filas = []
    for tk in tl["takes"]:
        ws = [w for w in tl["words"] if w.get("take") == tk["i"] and (w.get("text") or "").strip()]
        if len(ws) < 3:
            continue
        txt = " ".join(w["text"] for w in ws)
        dur = ws[-1]["e"] - ws[0]["s"]
        if dur < 1.0:
            continue
        v = silabas_es(txt) / dur
        f = obj / v
        f = round(min(f, tope), 3) if f >= umbral else 1.0
        filas.append({"i": tk["i"], "clip": tk["file"], "habla_s": round(dur, 2), "sil": silabas_es(txt),
                      "sil_s": round(v, 2), "objetivo": obj, "factor": f})
    return {"pieza": pieza, "ref": ref, "objetivo_sil_s": obj, "tomas": filas}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("T")
    ap.add_argument("piezas", nargs="*")
    ap.add_argument("--tope", type=float, default=1.06)
    ap.add_argument("--umbral", type=float, default=1.02)
    ap.add_argument("--json")
    a = ap.parse_args()
    H = DL / a.T
    cf = H / "_referencias" / "_cadencia.json"
    cad = json.loads(cf.read_text(encoding="utf-8")) if cf.exists() else {}
    refs = ref_de_piezas(a.T)
    piezas = a.piezas or sorted(p.name for p in H.glob("ad*") if (p / "edit" / "timeline.json").exists())
    res = []
    for p in piezas:
        r = medir(a.T, p, cad, refs, a.tope, a.umbral)
        res.append(r)
        acel = [t for t in r["tomas"] if t["factor"] > 1.0]
        print(f"\n## {a.T} {p} · ref {r['ref']} · objetivo {r['objetivo_sil_s']} sil/s · {len(acel)}/{len(r['tomas'])} a acelerar")
        for t in r["tomas"]:
            marca = f"×{t['factor']:.3f}" if t["factor"] > 1.0 else "ok"
            print(f"  {t['i']:>2} {t['clip']:<34} {t['sil_s']:>5.2f} sil/s ({t['sil']} sil / {t['habla_s']:.2f} s)  {marca}")
    if a.json:
        Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\n→ {a.json}")


if __name__ == "__main__":
    main()
