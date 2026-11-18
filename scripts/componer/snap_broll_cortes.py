# -*- coding: utf-8 -*-
"""snap_broll_cortes.py — bordes de b-roll que caen en un CORTE del a-roll: cubrir el corte, sesgado al clip que se debe ver.

    python scripts/componer/snap_broll_cortes.py <proyecto> adN [adM …] [--aplicar]

Regla y fórmula: scripts/comun/cortes_aroll.py (Leandro 07-10, reglas/BROLL.md § «B-ROLL EN UN CORTE DEL A-ROLL = CUBRE EL CORTE»).
Lee t0/t1 de edit/split.json (planos), edit/compose.json (inserts) y edit/_broll_extra.json (tramos). Por cada borde a ≤ 0,25 s de un
corte (fin de toma o recorte interno): salida ≥ corte (ceil, hasta +3 cuadros, ≤ ataque de la palabra siguiente); entrada ≤ corte
(floor, hasta −3 cuadros, ≥ fin de la palabra anterior). Sin --aplicar: tabla y sale 1 si algo está fuera de regla.
Con --aplicar: reescribe esos t0/t1 (backup <json>.bak) y IMPRIME la receta de re-composición (no la corre).
"""
import json
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import cortes_aroll as CA  # noqa: E402
import tope_broll as TB  # noqa: E402


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def listas(e):
    """[(archivo, objeto-dict, etiqueta)] con t0/t1 editables."""
    out = []
    s = e / "split.json"
    if s.exists():
        d = json.loads(s.read_text(encoding="utf-8"))
        out.append((s, d, [(x, f"split plano {i + 1}") for i, x in enumerate(d.get("planos", []))]))
    c = e / "compose.json"
    if c.exists():
        d = json.loads(c.read_text(encoding="utf-8"))
        out.append((c, d, [(x, f"verde insert {i + 1}") for i, x in enumerate(d.get("inserts", []))]))
    b = e / "_broll_extra.json"
    if b.exists():
        d = json.loads(b.read_text(encoding="utf-8"))
        out.append((b, d, [(x, f"extra {x.get('tipo', '?')} {i + 1}") for i, x in enumerate(d.get("tramos", []))]))
    return out


def revisar(proy, ad, aplicar):
    e = proy / ad / "edit"
    if not (e / "timeline.json").exists():
        print(f"== {ad}: sin timeline.json (no se puede ubicar los cortes)"); return 0
    cs, W, fps = CA.cortes(e), CA.palabras(e), CA.fps_de(e)
    print(f"== {proy.name} {ad} · {len(cs)} cortes · {fps} fps")
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
        import bordes_broll as BB
        TR = BB.tramos(e)[0]
    except Exception:
        TR = []
    filas, tocados = [], {}
    for arch, d, objs in listas(e):
        for x, et in objs:
            for k, tipo in (("t0", "entrada"), ("t1", "salida")):
                if k not in x:
                    continue
                r = CA.evaluar(x[k], tipo, cs, W, fps)
                if r is None:
                    continue
                if "t0" in x and "t1" in x and CA.toca_otro_broll(x[k], tipo, (x["t0"], x["t1"]), TR, fps):
                    print(f"   (exento) {et} {k} {x[k]:.3f}: toca a otro b-roll en el corte {r['corte']:.3f}")
                    continue
                filas.append((et, arch.name, k, tipo, r, x[k]))
                if not r["ok"] and "t0" in x and "t1" in x:
                    # 07-10: tope global 3,0 s por b-roll (comun/tope_broll.py): el snap no puede alargar un b-roll por encima
                    n0, n1 = (r["propuesto"], x["t1"]) if k == "t0" else (x["t0"], r["propuesto"])
                    nombre = str(x.get("src") or x.get("clip") or "")
                    # 01-11 (Leandro): un INSERT (plano `insert` de split · recuadro de compose) no tiene tope → el snap lo puede mover
                    es_insert = not et.startswith("extra") and (
                        x.get("modo") == "insert" or (not x.get("card") and TB.zona_es_recuadro(x.get("zona"))))
                    # 17-11 (ritmo Magic Clean): b-roll anclado a palabras → sin tope fijo; sólo la persona caminando (2,0 s)
                    if not es_insert and TB.excede(n1 - n0, nombre, anclado=True) and not TB.excede(x["t1"] - x["t0"], nombre, anclado=True):
                        print(f"   ⚠ {et} {k}: el snap lo alargaría a {n1 - n0:.2f} s > {TB.tope_para(nombre, anclado=True)} s (persona caminando) → NO se aplica "
                              "(partir en 2 clips o mover el otro borde)")
                        continue
                if not r["ok"]:
                    tocados.setdefault(arch, (d, []))[1].append((x, k, r["propuesto"]))
    malos = [f for f in filas if not f[4]["ok"]]
    if filas:
        print("   borde            | corte   | actual  | propuesto | motivo")
        for et, an, k, tipo, r, v in filas:
            marca = "ok " if r["ok"] else "!! "
            prop = f"{r['propuesto']:.3f}" if not r["ok"] else "  -  "
            print(f"   {marca}{et[:18]:18s} {k} {tipo:7s}| {r['corte']:7.3f} | {v:7.3f} | {prop:9s} | {r['motivo'] or 'dentro de la ventana'} "
                  f"[{r['lo']:.3f}-{r['hi']:.3f}]")
    else:
        print("   ningún borde de b-roll cae en un corte (±0,25 s)")
    if aplicar and tocados:
        for arch, (d, cambios) in tocados.items():
            shutil.copy2(arch, str(arch) + ".bak")
            for x, k, v in cambios:
                x[k] = round(v, 3)
            arch.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"   -> reescrito {arch.name} ({len(cambios)} bordes; backup .bak)")
        print("   RECETA (no se corre sola): split.json → `python scripts/componer/split_aroll.py … --job` o `editar.py <T> <pieza> --desde build`; "
              "pantallas verdes (compose.json) → re-aplicar `marco_pip`/verdes; luego `--desde qa_build` y `bordes_broll.py` + `costura_degrade.py`.")
    return len(malos)


def main():
    aplicar = "--aplicar" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    p = Path(args[0])
    proy = p if p.is_absolute() else _dlx(args[0], True)
    rojos = sum(revisar(proy.resolve(), ad, aplicar) for ad in args[1:])
    sys.exit(1 if rojos and not aplicar else 0)


if __name__ == "__main__":
    main()
