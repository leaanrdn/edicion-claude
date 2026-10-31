# -*- coding: utf-8 -*-
"""detras_visible.py — GATE de los inserts declarados DETRÁS de la persona (`edit/inserts_detras.json`, 30-10, Leandro: «se debe
tapar apenas para percibir que está detrás pero sin bloquear visibilidad»). Herramienta: scripts/componer/inserts_detras.py.

    python scripts/verificar/detras_visible.py <edit/> [--modo visible|texto|todo]

Un insert DETRÁS no es rojo por solaparse con la cabeza (para eso está detrás); se mide otra cosa, con el MISMO recorte con que
se compuso (`_compose/video_concat_alfa.mp4`, persona = alfa > 127), sobre el recuadro redondeado del spec (cuadro SIN zoom):
--modo visible  (etapa av, antes de subs; label `detras_visible`)
  !! TAPADO               la persona tapa > COB_MAX del recuadro durante >= RACHA cuadros seguidos (bloquea lo que muestra)
  !! NO SE PERCIBE DETRÁS la MEDIANA del tramo < COB_MIN: casi nada de la cabeza pisa el borde → parece pegado al lado
  !! NO ESTÁ              el recuadro en av_nosubs (o av_nosubs_sin_zoom) es igual a la copia previa: un build lo pisó y no se
                          re-aplicó (o falta la copia previa: inserts_detras no corrió tras el último build)
--modo texto    (etapa texto, antes de fx; label `detras_vs_texto`)
  !! TEXTO ENCIMA         sub/cartel/eventual sobre el insert: píxeles que cambian entre av_nosubs y final_txt.mp4 (o final.mp4)
                          dentro del recuadro (llevado al cuadro CON zoom si lo hay) > TEXTO_MAX en >= 2 cuadros muestreados
  !! NO LLEGÓ             el recuadro difiere casi entero (> NO_LLEGO) del av_nosubs: el texto se renderizó antes de los inserts
UMBRALES (medidos 30-10 en la COPIA de H68-R2 ad4, tramo 4,0-6,0 s, 2 inserts 330x412 SUGERIDOS con solape 12 %, recuadro corrido
dx px hacia la cabeza (+) / hacia afuera (−), mismo recorte y misma función que este gate — scratch `calibrar_umbrales.py`):
      dx −30: mediana 0,7-0,8 %                        → !! NO SE PERCIBE DETRÁS
      dx   0: mediana 7,2 / 7,5 %, máx 12,0 / 9,8 %   → OK (el sugerido)
      dx +30: mediana 15,1 / 15,4 %, máx 20,5 / 18,1 % → izq: 12 cuadros seguidos > 20 % → !! TAPADO; der: OK (al límite)
      dx +60: mediana ≈ 24 %, máx 27-30 %              → !! TAPADO      · dx +90: mediana ≈ 33 % → !! TAPADO
  COB_MAX 0,20 (el pedido: «~20 %» = ya se pierde un quinto de lo que muestra; deja ~2,5× de aire sobre el sugerido) · RACHA 3
  cuadros (0,1 s: un parpadeo del recorte no cuenta, un gesto sí) · COB_MIN 0,02 (2 % de 330x412 ≈ 2 700 px² = una media luna
  de pelo de ~10 px × 270 px: lo mínimo que se ve; separa limpio dx −30 de dx 0) · PRESENCIA_MIN 8 (media |Δ| 0-255 en la
  parte visible del recuadro; los 2 inserts reales dieron 74 y 93, el ruido de códec < 2) · TEXTO_DIF 24 sobre bloques de 4×4 px
  (las letras sobreviven, el ruido de re-codificar el clip no) · TEXTO_MAX 0,01 · NO_LLEGO 0,6.
Exit 0 = OK (línea «OK …») · 1 = rojo (líneas «!!»). Sin `edit/inserts_detras.json` (o vacío) → OK «no aplica».
"""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "componer"))
import inserts_detras as I  # noqa: E402

COB_MAX = 0.20
RACHA = 3
COB_MIN = 0.02
PRESENCIA_MIN = 8.0
TEXTO_DIF = 24
TEXTO_MAX = 0.01
NO_LLEGO = 0.60
W, H, FPS_ZOOM = I.W, I.H, 30


def rachas(flags):
    """[(i0, i1)] de tramos seguidos en True."""
    out, i0 = [], None
    for k, f in enumerate(list(flags) + [False]):
        if f and i0 is None:
            i0 = k
        elif not f and i0 is not None:
            out.append((i0, k))
            i0 = None
    return out


def medir_visible(edit, L):
    alfa_p = edit / "_compose" / "video_concat_alfa.mp4"
    if not alfa_p.exists():
        return [f"!! falta {alfa_p.name}: sin el recorte no se puede medir (correr inserts_detras.py)"], []
    _, fps, _, _ = I.probe(alfa_p)
    obj, _ = I.objetivo_de(edit)
    pre = edit / I.PRE
    rojas, oks = [], []
    n_alfa, n_obj = I.cuadros(alfa_p), I.cuadros(obj)
    if n_alfa != n_obj:
        rojas.append(f"!! el recorte tiene {n_alfa} cuadros y {obj.name} {n_obj}: es de OTRO build (inserts_detras lo rehace)")
        return rojas, oks
    for k, ins in enumerate(L, 1):
        x, y, w, h = I.caja(ins)
        m = I.mascara(w, h, int(ins.get("radio", I.RADIO)))
        f0, f1 = I.tramo_cuadros(ins, fps, n_alfa)
        nom = Path(ins["fuente"]).name
        alfas = list(I.leer(alfa_p, gray=True, desde=f0, n=f1 - f0, fps=fps))
        if not alfas:
            rojas.append(f"!! INSERT {k} ({nom}): no leí el recorte en {ins['t0']}-{ins['t1']} s")
            continue
        c = np.array([I.cobertura(a, x, y, w, h, m) for a in alfas])
        tag = f"INSERT {k} ({nom}, {ins['t0']}-{ins['t1']} s, caja {x},{y} {w}x{h})"
        for i0, i1 in rachas(c > COB_MAX):
            if i1 - i0 >= RACHA:
                rojas.append(f"!! {tag} TAPADO: la persona tapa hasta {c[i0:i1].max():.0%} (> {COB_MAX:.0%}) en "
                             f"{(f0 + i0) / fps:.2f}-{(f0 + i1) / fps:.2f} s → alejarlo de la cabeza (--sugerir)")
        med = float(np.median(c))
        if med < COB_MIN:
            rojas.append(f"!! {tag} NO SE PERCIBE DETRÁS: la persona tapa {med:.1%} de mediana (< {COB_MIN:.0%}) → acercarlo para "
                         f"que la cabeza pise ~12 % del ancho por el borde interno (--sugerir)")
        # presencia: objetivo vs copia previa en la parte visible del recuadro
        if not pre.exists():
            rojas.append(f"!! {tag} NO ESTÁ: falta {I.PRE} (inserts_detras no corrió tras el último build)")
            continue
        idx = set(range(f0, f1, 3))
        difs = []
        for j, (a_o, a_p) in enumerate(zip(I.leer(obj, desde=f0, n=f1 - f0, fps=fps), I.leer(pre, desde=f0, n=f1 - f0, fps=fps)),
                                       start=f0):
            if j not in idx or j - f0 >= len(alfas):
                continue
            vis = (m > 0.5) & (alfas[j - f0][y:y + h, x:x + w] < 128)
            if vis.sum() < 100:
                continue
            d = np.abs(a_o[y:y + h, x:x + w].astype(np.int16) - a_p[y:y + h, x:x + w].astype(np.int16)).max(2)
            difs.append(float(d[vis].mean()))
        pres = float(np.median(difs)) if difs else 0.0
        if pres < PRESENCIA_MIN:
            rojas.append(f"!! {tag} NO ESTÁ en {obj.name} (|Δ| con la copia previa {pres:.1f} < {PRESENCIA_MIN}): un build lo pisó "
                         f"→ inserts_detras.py (o editar.py --desde build)")
        oks.append(f"{k}: tapa {med:.1%} mediana / {c.max():.1%} máx · |Δ| {pres:.0f}")
    return rojas, oks


def zoom_en(edit, n):
    """(s, x0, y0) del zoom de zoom_tramos en el cuadro n (None = sin zoom). Misma fórmula que zoom_tramos (FPS 30)."""
    zp = edit / "zooms.json"
    if not zp.exists():
        return None
    try:
        Z = json.loads(zp.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None
    nv = I.cuadros(edit / "av_nosubs.mp4")
    res = None
    for z in (Z if isinstance(Z, list) else []):
        f = float(z.get("f", 1.08))
        tipo = z.get("tipo", "progresivo")
        s = None
        if tipo == "seco":
            a, b = (round(z["t0"] * FPS_ZOOM) - 0.5) / FPS_ZOOM, (round(z["t1"] * FPS_ZOOM) - 0.5) / FPS_ZOOM
            if a <= n / FPS_ZOOM <= b:
                s = f
        else:
            n0, n1 = round(z["t0"] * FPS_ZOOM), round(z["t1"] * FPS_ZOOM)
            n2 = min(nv, round(float(z.get("t_fin", nv / FPS_ZOOM)) * FPS_ZOOM)) if z.get("mantener") else n1
            if n0 <= n < n1:
                p = min((n - n0) / max(n1 - n0 - 1, 1), 1)
                e = 0.5 - 0.5 * math.cos(math.pi * p)
                s = f - (f - 1) * e if z.get("dir", "in") == "out" else 1 + (f - 1) * e
            elif n1 <= n < n2 and z.get("dir", "in") == "in":
                s = f
        if s:
            if "cy" in z:
                y0 = min(max(int(z["cy"]) - H / (2 * s), 0), H - H / s)
            else:
                y0 = min(max(float(z.get("ancla_y", 1300)) * (1 - 1 / s), 0), H - H / s)
            res = (s, (W - W / s) / 2, y0)
    return res


def medir_texto(edit, L):
    vid = next((edit / v for v in ("final_txt.mp4", "final.mp4") if (edit / v).exists()), None)
    av = edit / "av_nosubs.mp4"
    if vid is None or not av.exists():
        return [], [f"sin final_txt/final todavía (lo mide la etapa texto)"]
    if (edit / "encuadres.json").exists():
        print("   ⚠ encuadres.json: el recuadro se lleva al cuadro final sólo con el zoom (sin el encuadre)")
    _, fps, _, _ = I.probe(av)
    n_av = I.cuadros(av)
    rojas, oks = [], []
    for k, ins in enumerate(L, 1):
        x, y, w, h = I.caja(ins)
        f0, f1 = I.tramo_cuadros(ins, fps, n_av)
        nom = Path(ins["fuente"]).name
        tag = f"INSERT {k} ({nom}, {ins['t0']}-{ins['t1']} s)"
        fracs, ts = [], []
        for j, (a, b) in enumerate(zip(I.leer(av, desde=f0, n=f1 - f0, fps=fps), I.leer(vid, desde=f0, n=f1 - f0, fps=fps)), start=f0):
            if (j - f0) % 2:
                continue
            z = zoom_en(edit, int(round(j * FPS_ZOOM / fps)))      # zoom_tramos cuenta cuadros a 30 fps
            if z:
                s, zx, zy = z
                bx0, by0, bx1, by1 = (x - zx) * s, (y - zy) * s, (x + w - zx) * s, (y + h - zy) * s
            else:
                bx0, by0, bx1, by1 = x, y, x + w, y + h
            bx0, by0 = int(max(0, math.ceil(bx0))), int(max(0, math.ceil(by0)))
            bx1, by1 = int(min(W, math.floor(bx1))), int(min(H, math.floor(by1)))
            bx1, by1 = bx0 + (bx1 - bx0) // 4 * 4, by0 + (by1 - by0) // 4 * 4
            if bx1 - bx0 < 8 or by1 - by0 < 8:
                continue
            d = np.abs(b[by0:by1, bx0:bx1].astype(np.int16) - a[by0:by1, bx0:bx1].astype(np.int16)).max(2).astype(np.float32)
            d4 = d.reshape((by1 - by0) // 4, 4, (bx1 - bx0) // 4, 4).mean((1, 3))
            fracs.append(float((d4 > TEXTO_DIF).mean()))
            ts.append(j / fps)
        if not fracs:
            continue
        fr = np.array(fracs)
        if np.median(fr) > NO_LLEGO:
            rojas.append(f"!! {tag} NO LLEGÓ a {vid.name}: el recuadro difiere {np.median(fr):.0%} del av_nosubs (el texto se "
                         f"renderizó ANTES de los inserts) → editar.py <T> <adN> --desde subs")
            continue
        malos = [(t, f) for t, f in zip(ts, fr) if f > TEXTO_MAX]
        if len(malos) >= 2:
            rojas.append(f"!! {tag} TEXTO ENCIMA en {vid.name}: sub/cartel tapa hasta {max(f for _, f in malos):.0%} del recuadro "
                         f"en {malos[0][0]:.2f}-{malos[-1][0]:.2f} s → el sub va pegado a cabeza+cuello del lado con más aire, "
                         f"fuera de y {y}-{y + h} (mv_zonas)")
        oks.append(f"{k}: texto encima {fr.max():.1%} máx")
    return rojas, oks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--modo", choices=("visible", "texto", "todo"), default="todo")
    a = ap.parse_args()
    edit = Path(a.edit).resolve()
    if edit.name != "edit" and (edit / "edit").is_dir():
        edit = edit / "edit"
    spec = edit / I.SPEC
    L = I.cargar_spec(spec) if spec.exists() else []
    if not L:
        print("OK detras_visible: sin inserts detrás declarados (no aplica)")
        return 0
    rojas, oks = [], []
    if a.modo in ("visible", "todo"):
        r, o = medir_visible(edit, L)
        rojas += r
        oks += [f"visible {x}" for x in o]
    if a.modo in ("texto", "todo"):
        r, o = medir_texto(edit, L)
        rojas += r
        oks += [f"texto {x}" for x in o]
    for l in rojas:
        print(l)
    if rojas:
        print(f"ROJO detras_visible: {len(rojas)} hallazgo(s) en {len(L)} insert(s) detrás (umbrales: tapa {COB_MIN:.0%}-{COB_MAX:.0%}, "
              f"texto encima <= {TEXTO_MAX:.0%})")
        return 1
    print(f"OK detras_visible ({a.modo}): {len(L)} insert(s) · " + " · ".join(oks))
    return 0


if __name__ == "__main__":
    sys.exit(main())
