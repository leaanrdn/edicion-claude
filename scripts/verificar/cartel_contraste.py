# -*- coding: utf-8 -*-
"""cartel_contraste.py — GATE (22-10 noche, Leandro: «los textos iniciales o los hiciste demasiados chicos o con poco
contraste con el fondo»): el CARTEL (todo texto de `_edicion.json[adN].cartel` / sidecar `final_txt*.json`) se lee contra
el fondo REAL del tramo. NO declarable.

    python scripts/verificar/cartel_contraste.py <proy> <adN> [--minimo 4.5] [--json]
    (rc 0 verde · rc 1 ROJO · «sin medir: motivo» NO es rojo, se dice. <proy> relativo a Downloads o absoluto)

CÓMO MIDE (la misma vara que `qa_contraste_render.medir` / `contraste_capa.py`):
  · tinta real = `edit/final_txt.mp4` − `edit/final.mp4` (el cartel es lo único que cambia entre los dos).
  · 3 instantes por cartel (15 %, 50 %, 85 % de su ventana; ventana de `cartel_caracteres.armar_items`, y si no trae
    t0/t1 se deduce del video). Núcleo del glifo (el texto ACLARA el cuadro > 25 de luma, erosionado 5 px) contra el
    anillo de 6 px alrededor YA con la sombra o la caja → WCAG ≥ 4,5.
  · CON CAJA sobre fondo claro (el texto blanco casi no aclara la pared, la caja la oscurece): el núcleo son los píxeles
    claros dentro de la caja y el anillo, la caja.
  · PANTALLA DIVIDIDA (instante dentro de un plano `split` de `edit/split.json`): cada mitad (arriba/abajo de
    `costura_y`) se mide por SEPARADO; las dos tienen que llegar (Leandro 22-10 noche: «en split, las dos mitades»).
  · Un instante sin tinta medible con la ventana sacada de la config = «NO SE VE» (el texto no se separa del fondo) → rojo.
Salida del rojo (SUBS-CARTELES-OVERLAYS § CARTEL INICIAL): sombreado más fuerte (`--sombra fuerte`) o CARTEL CON FONDO.
NO CUBRE: subtítulos (los mide `qa_contraste_render.py`), textos eventuales de ugc-dinámico/remotion.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[1]))
sys.path.insert(0, str(AQUI.parents[1] / "scripts" / "comun"))
import cartel_caracteres as CC  # noqa: E402
from qa_contraste_render import contraste  # noqa: E402

DL = AQUI.parents[2]
UMBRAL = 25          # luma que el texto tiene que sumarle al cuadro para contar como tinta
MIN_PX = 400


def _f(mask, k, maxf=True):
    m = Image.fromarray((mask * 255).astype("uint8"))
    return np.asarray(m.filter(ImageFilter.MaxFilter(k) if maxf else ImageFilter.MinFilter(k)), dtype=bool)


def medir(a0, a1):
    """(contraste, luma núcleo, luma anillo, modo) o None, sobre dos cuadros gris float del MISMO recorte."""
    sube = (a1 - a0) > UMBRAL
    if sube.sum() >= MIN_PX:
        nuc = _f(sube, 5, maxf=False)
        anillo = _f(sube, 13) & ~_f(sube, 3)
        if nuc.sum() >= 200 and anillo.sum() >= 200:
            ln, la = float(a1[nuc].mean()), float(a1[anillo].mean())
            return contraste(ln, la), ln, la, "texto"
    baja = (a0 - a1) > UMBRAL                       # caja (o sombra) que oscurece: el texto vive adentro
    if baja.sum() >= 5000:
        zona = _f(baja, 9)
        lc = float(a1[baja].mean())
        claro = zona & (a1 > lc + 60)
        nuc = _f(claro, 5, maxf=False)
        anillo = _f(claro, 13) & ~_f(claro, 3) & baja
        if nuc.sum() >= 200 and anillo.sum() >= 200:
            ln, la = float(a1[nuc].mean()), float(a1[anillo].mean())
            return contraste(ln, la), ln, la, "caja"
    return None


def _split(edit):
    try:
        d = json.loads((edit / "split.json").read_text(encoding="utf-8"))
        return int(d.get("costura_y", 960)), [(p["t0"], p["t1"]) for p in d.get("planos", []) if p.get("modo") == "split"]
    except Exception:  # noqa: BLE001
        return None, []


def ventanas(tdir, pieza):
    """[(nombre, texto, t0, t1, de_config)]; sin t0/t1 en la config, los tramos donde final_txt difiere de final."""
    items, avisos = CC.armar_items(tdir, pieza)
    out, sin_v = [], []
    for it in items:
        for k, f in enumerate(it["fases"]):
            nom = it["nombre"] + (f" fase {k + 1}" if len(it["fases"]) > 1 else "")
            if f.get("t0") is not None and f.get("t1") is not None and f["t1"] > f["t0"]:
                out.append((nom, f.get("texto") or it["texto"], float(f["t0"]), float(f["t1"]), True))
            else:
                sin_v.append((nom, f.get("texto") or it["texto"]))
    if sin_v and items:
        segs = CC.detectar_segmentos(items[0]["previo"], items[0]["video"])
        usados = {(round(a, 1), round(b, 1)) for _, _, a, b, _ in out}
        libres = [s for s in segs if not any(abs(s[0] - u[0]) < 0.5 for u in usados)]
        for i, (nom, tx) in enumerate(sin_v):
            if i < len(libres):
                out.append((nom, tx, libres[i][0], libres[i][1], False))
            else:
                avisos.append(f"{nom}: sin ventana (ni en la config ni en el video)")
    return out, avisos


def medir_pieza(tdir, pieza, minimo=4.5):
    edit = tdir / pieza / "edit"
    base, video = edit / "final.mp4", edit / "final_txt.mp4"
    res = {"textos": [], "avisos": [], "rojo": False}
    if not CC._config(tdir, pieza) and not list(edit.glob("final_txt*.json")):
        return res
    if not (base.exists() and video.exists()):
        res["avisos"].append("sin medir: falta final.mp4 o final_txt.mp4")
        return res
    if base.stat().st_mtime > video.stat().st_mtime + 1:
        res["avisos"].append("sin medir: final.mp4 más nuevo que final_txt.mp4 (la diferencia ya no es el cartel)")
        return res
    cy, tramos_split = _split(edit)
    vs, av = ventanas(tdir, pieza)
    res["avisos"] += av
    for nom, tx, t0, t1, de_cfg in vs:
        filas, malos = [], 0
        for fr in (0.15, 0.5, 0.85):
            t = t0 + fr * (t1 - t0)
            a0, a1 = CC._cuadro(base, t), CC._cuadro(video, t)
            if a0 is None or a1 is None:
                filas.append(f"{t:6.2f}s  sin cuadro")
                continue
            a0, a1 = a0.astype(float), a1.astype(float)
            en_split = cy is not None and any(a <= t < b for a, b in tramos_split)
            partes = [("arriba", slice(0, cy)), ("abajo", slice(cy, CC.H))] if en_split else [("", slice(0, CC.H))]
            medidas = []
            for lado, sl in partes:
                d = np.abs(a1[sl] - a0[sl]) > UMBRAL
                if en_split and d.sum() < MIN_PX:
                    continue                      # el cartel no toca esta mitad
                m = medir(a0[sl], a1[sl])
                medidas.append((lado, m))
            if not medidas:
                medidas = [("", None)]
            for lado, m in medidas:
                etq = f" {lado}" if lado else ""
                if m is None:
                    if de_cfg:
                        malos += 1
                        filas.append(f"!! {t:6.2f}s{etq}  NO SE VE: el texto no se separa del fondo")
                    else:
                        filas.append(f"   {t:6.2f}s{etq}  sin tinta medible (ventana deducida)")
                    continue
                k, ln, la, modo = m
                mal = k < minimo
                malos += mal
                filas.append(f"{'!!' if mal else '  '} {t:6.2f}s{etq}  {k:5.1f}:1  ({modo}: núcleo {ln:.0f} · anillo {la:.0f})")
        res["textos"].append({"nombre": nom, "texto": tx, "t0": t0, "t1": t1, "filas": filas, "rojo": malos > 0})
        res["rojo"] |= malos > 0
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--minimo", type=float, default=4.5)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        try:
            import tanda_nombre as _TN
            tdir = _TN.dl_dir(a.tanda)
        except Exception:  # noqa: BLE001
            pass
    if not tdir.is_dir():
        print(f"cartel_contraste {a.tanda} {a.pieza}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    res = medir_pieza(tdir, a.pieza, a.minimo)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return 1 if res["rojo"] else 0
    if not res["textos"]:
        msg = "; ".join(res["avisos"]) or "sin cartel (no aplica)"
        print(f"cartel_contraste {tdir.name} {a.pieza}: OK - {msg}")
        return 0
    for r in res["textos"]:
        print(f"{'ROJO' if r['rojo'] else 'ok  '} {r['nombre']} {r['t0']:.2f}-{r['t1']:.2f}s «{r['texto'][:40]}»")
        for f in r["filas"]:
            print(f"     {f}")
    for av in res["avisos"]:
        print(f"   ~ {av}")
    n_r = sum(r["rojo"] for r in res["textos"])
    print(f"cartel_contraste {tdir.name} {a.pieza}: {'ROJO' if n_r else 'OK'} ({len(res['textos'])} texto(s), {n_r} en rojo; "
          f"mínimo {a.minimo}:1; salida: sombreado fuerte o cartel con fondo)")
    return 1 if n_r else 0


if __name__ == "__main__":
    sys.exit(main())
