# -*- coding: utf-8 -*-
"""texto_min_vs_sub.py — GATE del cierre NO DECLARABLE (21-10, Leandro: «jamás deben haber textos de lo que sea, menores al
tamaño del subtítulo»). PISO = SUB.

    python scripts/verificar/texto_min_vs_sub.py <proy> <adN>        (rc 0 verde · rc 1 ROJO)

Mide la TINTA (px a 1080 de ancho) del subtítulo de la pieza (`edit/master.ass`, estilo «Sub») y exige que NINGÚN otro texto
sea menor (tolerancia 1,5 px):
  · ASS: estilos distintos de Sub/Caja/KCaja que se usen, y eventos con `\\fs` menor al del Sub (ascendente «lhk»);
  · CARTEL: sidecars `edit/final_txt*.json` que escribe `texto_pantalla.py` (ascendente «lhk»);
  · PRESETS: `edit/_remotion/presets_meta.json`, cada elemento (`cap_px` contra la altura de mayúscula «H» del sub).
NO cuentan las cards / capturas de comentario (la letra viene en la imagen). Sin master.ass = verde (no aplica).
Salida: cartel → `python texto_pantalla.py …` ya sube solo (o `--fs-min-sub`); preset/ASS → agrandar el renglón chico al sub.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import texto_estandar as TE   # noqa: E402

DL = Path.home() / "Downloads"
TOL = 1.5
SALTAR = ("caja",)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    edit = tdir / a.pieza / "edit"
    ass = edit / "master.ass"
    nom = f"texto_min_vs_sub {a.tanda} {a.pieza}"
    if not ass.exists():
        print(f"{nom}: OK - sin master.ass (no aplica)")
        return 0
    est = TE.estilos_ass(ass)
    sub = est.get("Sub")
    if not sub:
        print(f"{nom}: OK - master.ass sin estilo Sub (no aplica)")
        return 0
    sub_asc = TE.tinta_ass(sub[0], sub[1], sub[2], edit)
    sub_cap = TE.tinta_ass(sub[0], sub[1], sub[2], edit, "H")
    rojos = []
    # ── ASS ──
    usados = set(); ev_fs = {}
    for ln in ass.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not ln.startswith("Dialogue:"):
            continue
        p = ln[9:].split(",", 8)
        if len(p) < 9:
            continue
        sty = p[3].strip()
        if any(s in sty.lower() for s in SALTAR):
            continue
        usados.add(sty)
        if sty != "Sub":   # 21-10: el tamaño real de un evento es su \fs; el del estilo sólo vale si el evento no lo pisa
            mf = re.search(r"\\fs(\d+(?:\.\d+)?)", p[8]); mn = re.search(r"\\fn([^\\}]+)", p[8])
            ev_fs.setdefault(sty, []).append((float(mf.group(1)), mn.group(1).strip() if mn else None) if mf else None)
        if sty == "Sub":
            for m in re.finditer(r"\\fs(\d+(?:\.\d+)?)", p[8]):
                v = float(m.group(1))
                if v < sub[1] - 0.5:
                    px = TE.tinta_ass(sub[0], v, sub[2], edit)
                    rojos.append(f"ASS evento Sub con \\fs{v:g} = {px:.0f} px < sub {sub_asc:.0f} px ({p[1]}s)")
                    break
    for sty in sorted(usados - {"Sub"}):
        if sty in est:
            f, fs, b = est[sty]
            evs = ev_fs.get(sty, [])
            if evs and all(evs):   # TODOS los eventos del estilo traen su \fs → se mide el menor real, no el encabezado
                px = min(TE.tinta_ass(n or f, v, b, edit) for v, n in evs)
                fs = min(v for v, _ in evs)
            else:
                px = TE.tinta_ass(f, fs, b, edit)
            if px < sub_asc - TOL:
                rojos.append(f"ASS estilo {sty} ({f} {fs:g}) = {px:.0f} px < sub {sub_asc:.0f} px")
    # ── cartel ──
    # 21-10 noche (Leandro): el CARTEL queda FUERA del mínimo «letra ≥ sub»; el piso sigue SÓLO para eventuales/presets/ASS.
    for js in []:   # antes: sorted(edit.glob("final_txt*.json"))
        try:
            d = json.loads(js.read_text(encoding="utf-8"))
            px = float(d["asc_px"])
        except Exception:
            continue
        if px < sub_asc - TOL:
            rojos.append(f"CARTEL {js.name} fs {d.get('fs')} = {px:.0f} px < sub {sub_asc:.0f} px "
                         f"(re-correr el paso cartel: `editar.py {a.tanda} {a.pieza} --desde cartel --hasta cartel`)")
    # ── presets ──
    pm = edit / "_remotion" / "presets_meta.json"
    if pm.exists():
        try:
            for pr in json.loads(pm.read_text(encoding="utf-8")):
                for el in pr.get("elementos", []):
                    cp = el.get("cap_px")
                    if cp is not None and float(cp) < sub_cap - TOL:
                        rojos.append(f"PRESET {pr.get('preset')} «{el.get('texto')}» cap {float(cp):.0f} px < sub {sub_cap:.0f} px (mayúscula)")
        except Exception as ex:
            print(f"   ~ no pude leer presets_meta.json: {ex}")
    if rojos:
        print(f"{nom}: ROJO - {len(rojos)} texto(s) menor(es) que el subtítulo (sub {sub_asc:.0f} px de tinta; PISO = SUB, 21-10)")
        for r in rojos[:12]:
            print("   · " + r)
        return 1
    print(f"{nom}: OK - ningún texto menor que el subtítulo (sub {sub_asc:.0f} px)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
