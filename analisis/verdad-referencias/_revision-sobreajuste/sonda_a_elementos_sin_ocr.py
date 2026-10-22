"""Sonda A (revision de sobreajuste, SOLO LECTURA de R68, CPU): corre eventos_video.analizar(ocr=False) por referencia y
vuelca (1) candidatos de escalon y overlays SIN el filtro de OCR, (2) la composicion en cada corte parcial (ig_fill del pip),
(3) la verdad de overlays/pip/insert para compararlos.

Uso:  .venv-voz/Scripts/python.exe <este archivo> <dir_videos> <dir_verdad> <dir_salida> [jj3 jj5 ...]
Sin rutas dentro. No toca GPU (ocr=False). Libera la memoria de cada referencia antes de la siguiente.
"""
import gc
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
sys.path.insert(0, str(RAIZ))
import eventos_video as ev  # noqa: E402


def main(argv):
    vid, ver, out = map(Path, argv[:3])
    cache = Path(argv[3])           # copia del cache de OCR de pocos cuadros (no se escribe sobre el original)
    solo = set(argv[4:])
    out.mkdir(parents=True, exist_ok=True)
    for i in range(1, 8):
        k = f"jj{i}"
        if solo and k not in solo:
            continue
        v = json.loads((ver / f"R68-{k}.json").read_text(encoding="utf-8"))
        res = ev.analizar(vid / f"R68-{k}.mp4", ocr=True, cache_ocr=cache / f"R68-{k}_sub.json", cache_el=cache / f"R68-{k}_el.json")
        res["_descartados_ocr"] = res.get("_descartados")
        interno = res.pop("_cache")
        info = interno["info"]
        E = interno["E"]
        r = {
            "ref": k, "dur_s": res["dur_s"], "n_cortes": len(res["cortes"]),
            "banda": res["banda_subtitulo_filas"], "sub": {a: res["subtitulo"].get(a) for a in ("hay", "y_centro")},
            "n_eventos_escalon_crudos": len(E), "n_eventos_corte_crudos": sum(1 for e in E if e["corte"]),
            "n_candidatos_overlay": res["_candidatos_escalon"],
            "candidatos": [{kk: c[kk] for kk in ("t", "t_ini", "t_fin", "caja_f", "nmax", "kind", "step", "stab_a", "stab_b")} for c in res["_cand"]],
            "elementos_sin_ocr": [{kk: e.get(kk) for kk in ("tipo", "t0", "t1", "caja", "fuente", "cortes", "dist_base")} for e in res["elementos"]],
            "descartados_por_falta_de_texto": res.get("_descartados_ocr"),
            "ocr_de_cache": res.get("_ocr_de_cache"),
            "splits": res["composiciones_parciales"],
            "info_cortes_parciales": [{kk: x[kk] for kk in ("t", "ig_big", "ch_big", "ig_fill", "ch_fill", "ig_caja", "ch_caja")}
                                      for x in info if x["ig_big"] >= ev.PARCIAL_IG and x["ch_big"] >= ev.PARCIAL_CH],
            "verdad_overlays": [(o["t0"], o["t1"], o["tipo"], o.get("texto")) for o in (v.get("overlays") or [])],
            "verdad_pip_insert": [(p["t0"], p["t1"], p["composicion"], p.get("caja")) for p in v["planos"] if p["composicion"] in ("pip", "insert")],
        }
        (out / f"A_{k}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=ev._json_np), encoding="utf-8")
        print(k, "cortes", r["n_cortes"], "esc_crudos", r["n_eventos_escalon_crudos"], "cand", r["n_candidatos_overlay"],
              "elementos_sin_ocr", [(e["tipo"], e["t0"], e["t1"]) for e in r["elementos_sin_ocr"]], flush=True)
        del res, interno, info, E
        gc.collect()


if __name__ == "__main__":
    main(sys.argv[1:])
