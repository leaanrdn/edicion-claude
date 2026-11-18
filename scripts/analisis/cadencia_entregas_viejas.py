# -*- coding: utf-8 -*-
"""cadencia_entregas_viejas.py — (16-11, HERRAMIENTA F) ¿el gate de fonemas por clip (`cadencia_fonemas`) hubiera frenado los
clips LENTOS de las entregas viejas, sin frenar los buenos? SOLO LECTURA (transcripts + _CLIPS.md + spec + cola de cada tanda).

    python -P scripts/analisis/cadencia_entregas_viejas.py          # H70-LEAN..H75 (Veo LP 8 s) y H77 (Omni/LP, con su ref)

Por clip: lo PEDIDO (guion + relleno del spec, o el Audioline de la cola), su piso (`cadencia_fonemas.piso_techo`),
la velocidad GENERADA (fonemas del transcript del clip / segundos de habla) y, en H77, contra el objetivo de SU ref.
LENTO = < 13,0 fon/s (85 % de 15,2, la mediana de H70-H75) o, con ref, < 90 % del objetivo de la ref.
"""
import json, re, sys
from pathlib import Path
from statistics import median
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC)); sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import cadencia_fonemas as CF            # noqa: E402
from fonemas import fonemas              # noqa: E402
DL = EDIC.parent
TANDAS = {"H70-LEAN": "H70", "H71-LEAN": "H71", "H72-LEAN": "H72", "H73-LEAN": "H73", "H74": "H74", "H75": "H75"}


def habla(tr):
    d = json.loads(Path(tr).read_text(encoding="utf-8"))
    ws = [w for w in d.get("words", []) if w.get("type", "word") == "word" and (w.get("text") or "").strip()]
    if len(ws) < 4:
        return None
    return fonemas(" ".join(w["text"] for w in ws)), ws[-1]["end"] - ws[0]["start"]


def filas():
    for T, g in TANDAS.items():
        spec = json.loads(next((EDIC / "guiones" / g).glob("_bloques*.json")).read_text(encoding="utf-8"))["creativos"]
        for ad in sorted((DL / T).glob("ad*")):
            cm, c = ad / "_CLIPS.md", spec.get(ad.name[2:])
            if not (cm.exists() and c):
                continue
            rel, ri = c.get("relleno") or {}, c.get("relleno_inicio") or {}
            for m in re.finditer(r"^\|\s*\d+ · ([^|]*?)\s*\|([^|]*)\|\s*([^|]*?)\.mp4", cm.read_text(encoding="utf-8"), re.M):
                lab, dice, stem = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
                tr = ad / "edit" / "transcripts" / f"{stem}.json"
                h = habla(tr) if tr.exists() else None
                if h and h[1] > 1.5:
                    it = {"id": f"{T}-{ad.name}-{lab}", "tipo": "video_aroll", "dur": f"{c.get('clip_s', 8)} s",
                          "audioline": " ".join([str(ri.get(lab, "")), dice]).strip(), "relleno": rel.get(lab)}
                    yield T, it, h[0] / h[1], None


def filas_h77():
    H = DL / "H77"; cad = json.loads((H / "_referencias" / "_cadencia.json").read_text(encoding="utf-8"))
    cola = {}
    for f in ("cola-h77-original.json", "cola-h77-v3.json", "cola-h77-v4.json", "cola-h77-v5.json", "cola-ref6v2.json", "cola.json"):
        for x in json.loads((H / "_flow" / f).read_text(encoding="utf-8"))["items"]:
            if x["tipo"] == "video_aroll" and x.get("guion"):
                cola[x["id"]] = x
    norm = lambda s: re.sub(r"\W+", " ", s.lower()).strip()[:40]
    bg = {norm(x["guion"]): x for x in cola.values()}
    for n in range(1, 7):
        for m in re.finditer(r"^\|[^|]*\|([^|]*)\|\s*([^|]*?)\.mp4", (H / f"ad{n}" / "_CLIPS.md").read_text(encoding="utf-8"), re.M):
            x, tr = bg.get(norm(m.group(1))), H / f"ad{n}" / "edit" / "transcripts" / f"{m.group(2).strip()}.json"
            h = habla(tr) if tr.exists() else None
            if x and h and h[1] > 1.5:
                yield "H77", x, h[0] / h[1], cad[str(x["ref"])]["sil_s_es_objetivo"] * CF.FON_POR_SIL


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for nom, gen in (("H70-H75 (Veo LP 8 s, piso 112)", filas()), ("H77 (Omni/LP, piso escalado por el script de tanda)", filas_h77())):
        R, vistos = [], set()
        for T, it, v, obj in gen:
            if it["id"] in vistos:
                continue
            vistos.add(it["id"])
            rojo = CF.revisar([it])[0][1] is not None
            lento = v < (0.9 * obj if obj else 13.0)
            R.append((rojo, lento, v, CF.fonemas(CF.pedido(it))))
        lentos = [r for r in R if r[1]]; bajo = [r for r in R if r[0]]
        tp = [r for r in lentos if r[0]]
        print(f"\n{nom}: {len(R)} clips · pedido mediana {median(r[3] for r in R)} · velocidad mediana {median(r[2] for r in R):.1f} fon/s")
        print(f"  bajo el piso (gate ROJO): {len(bajo)} · lentos reales: {len(lentos)}")
        print(f"  recall sobre lentos: {len(tp)}/{len(lentos)} · falsos (rojo y no lento): {len(bajo) - len(tp)} de {len(R) - len(lentos)} buenos")
        if bajo and len(bajo) != len(R):
            print(f"  velocidad mediana: bajo el piso {median(r[2] for r in bajo):.1f} · en/sobre el piso {median(r[2] for r in R if not r[0]):.1f} fon/s")


if __name__ == "__main__":
    main()
