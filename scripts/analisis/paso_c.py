# -*- coding: utf-8 -*-
"""PASO C del análisis de referencias SIN Claude: medio foto/video, caja de inserts, costura de splits y
música, medidos con el VIDEO (numpy + ffmpeg), sobre el JSON que dejó el piloto Gemini.

    python scripts/analisis/paso_c.py <dir_json_piloto> <dir_salida> [--videos referencias/verdad]
        [--musica <_musica.json>] [--solo R68-jj3] [--debug]

Por cada `<ref>.json` del piloto escribe `<salida>/<ref>.json` = copia con SÓLO estos campos pisados:
  medio       foto/video por plano. Se MIDE la diferencia entre cuadros consecutivos (mediana, 10 fps):
              < 0,6 → foto · > 1,5 → video · en medio (ambiguo) se queda el de Gemini. El a-roll
              (`quien=aroll`, una persona hablando) es siempre video. En un insert/pip se mide DENTRO de su caja.
  caja        de los planos `insert` (`scripts/verificar/caja_sobre_aroll.py`: cuadros limpios del a-roll
              tomados solos del JSON). Sólo se pisa si la geometría da un recuadro plausible; si no, Gemini.
  costura     de los planos `split_h`/`split_v`: la línea que es borde duro en todos los cuadros del plano.
              Sólo se pisa si el pico destaca; si no, Gemini.
  musica      sí/no desde `_musica.json` de `scripts/musica/musica_referencias.py` (no re-corre la separación).
Nada va por nombre de archivo ni por tiempo: el criterio es el mismo para todo video.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
from caja_sobre_aroll import caja_de_plano, costura_con_borde, decodificar, refs_limpios  # noqa: E402

FPS_MEDIO = 10
FPS_CAJA = 5
UMBRAL_FOTO = 0.6
UMBRAL_VIDEO = 1.5
VENTANA_COSTURA = 0.07


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def mov_mediano(fr, t0, t1, caja=None, afuera=False):
    """Mediana de la diferencia media entre cuadros consecutivos del plano (0-255). `caja` = [x0,y0,x1,y1]
    en fracciones: sólo esa zona, o todo MENOS esa zona con `afuera=True` (pip: la persona se mueve y lo que
    es foto/video es la imagen de atrás). Devuelve None si el plano no tiene 2 cuadros."""
    a = int(round((t0 + 0.06) * FPS_MEDIO))
    b = min(int(round((t1 - 0.06) * FPS_MEDIO)), len(fr) - 1)
    if b - a < 1:
        a = max(0, int(t0 * FPS_MEDIO))
        b = min(len(fr) - 1, max(a + 1, int(t1 * FPS_MEDIO) - 1))
    seg = fr[a:b + 1].astype(np.float32)
    if len(seg) < 2:
        return None
    d = np.abs(np.diff(seg, axis=0))
    if caja:
        h, w = seg.shape[1:]
        x0, y0, x1, y1 = caja
        ys, xs = slice(int(y0 * h), max(int(y0 * h) + 2, int(y1 * h))), slice(int(x0 * w), max(int(x0 * w) + 2, int(x1 * w)))
        if afuera:
            m = np.ones((h, w), bool)
            m[ys, xs] = False
            return float(np.median(d[:, m].mean(axis=1)))
        d = d[:, ys, xs]
    return float(np.median(d.mean(axis=(1, 2))))


def medio_de(p, mov):
    if p.get("quien") == "aroll":
        return "video"
    if mov is None:
        return None
    if mov < UMBRAL_FOTO:
        return "foto"
    if mov > UMBRAL_VIDEO:
        return "video"
    return None


def medio_sin_gemini(p, mov):
    """SIN Gemini que resuelva lo ambiguo (`medio_de` devuelve None entre UMBRAL_FOTO y UMBRAL_VIDEO y ahí decidía Gemini): UNA sola
    frontera en UMBRAL_FOTO (foto si < 0,6, video si >= 0,6). -> (medio | None, ambiguo: bool). `ambiguo` = la medida cae en la
    zona 0,6-1,5 donde el criterio de dos umbrales dudaba (se marca DUDOSO, no se esconde). Medido 02-10 sobre los planos de R68
    (ver `analisis/PREFLIGHT-DETERMINISTA-ALCANCE.md`): la frontera única acierta más que dejar la zona ambigua en blanco."""
    if p.get("quien") == "aroll":
        return "video", False
    if mov is None:
        return None, False
    return ("foto" if mov < UMBRAL_FOTO else "video"), bool(UMBRAL_FOTO <= mov <= UMBRAL_VIDEO)


def plausible_insert(c):
    """Recuadro con márgenes a los costados y que no es una franja ni una miniatura."""
    if not c:
        return False
    x0, y0, x1, y1 = c
    return (x1 - x0) >= 0.3 and (y1 - y0) >= 0.15 and x0 > 0.02 and x1 < 0.98


def procesar(sis, video, musica, debug=False):
    out = json.loads(json.dumps(sis))
    planos = out["planos"]
    t = time.time()
    fr10 = decodificar(video, FPS_MEDIO)
    fr5 = decodificar(video, FPS_CAJA)
    info = {"medio_pisados": 0, "medio_ambiguos": 0, "cajas_pisadas": 0, "costuras_pisadas": 0, "costuras_consenso": 0}
    fuertes, debiles = {}, {}
    for p in planos:
        t0, t1 = p["t0"], p["t1"]
        comp = p.get("composicion")
        caja_med = p.get("caja") if comp in ("insert", "pip") else None   # insert: dentro · pip: afuera
        # --- caja de insert (geometría contra el a-roll limpio)
        if comp == "insert":
            refs = refs_limpios(planos, fr5, FPS_CAJA, (t0 + t1) / 2)
            c = caja_de_plano(fr5, FPS_CAJA, t0, t1, refs)
            if debug:
                print(f"  insert {t0:.2f}-{t1:.2f} gemini={p.get('caja')} geom={c}")
            if plausible_insert(c):
                p["caja"] = c
                caja_med = c
                info["cajas_pisadas"] += 1
        # --- costura de split
        if comp in ("split_h", "split_v"):
            # Gemini da la costura gruesa; la geometría la afina SÓLO dentro de ±VENTANA_COSTURA (no salta a
            # otro borde duro del contenido). Sin costura de Gemini, se busca en 0,3-0,7.
            g = p.get("costura")
            rango = (max(0.05, g - VENTANA_COSTURA), min(0.95, g + VENTANA_COSTURA)) if g else (0.3, 0.7)
            # Si el máximo cae en el LÍMITE de la ventana, la costura real puede estar más allá (02-10: Gemini dio 0.50
            # y la costura estaba en 0.58): se corre ese límite de a VENTANA_COSTURA, hasta 3 veces. Un pico
            # interior no se mueve.
            eje = "h" if comp == "split_h" else "v"
            for _ in range(4):
                s, fuerza, borde = costura_con_borde(fr5, FPS_CAJA, t0, t1, eje, rango=rango)
                if borde == 0 or not g:
                    break
                rango = ((max(0.05, rango[0] - VENTANA_COSTURA), rango[1]) if borde < 0
                         else (rango[0], min(0.95, rango[1] + VENTANA_COSTURA)))
            if debug:
                print(f"  {comp} {t0:.2f}-{t1:.2f} gemini={p.get('costura')} geom={s} fuerza={fuerza:.1f}")
            if s is not None:
                p["costura"] = s
                info["costuras_pisadas"] += 1
                fuertes.setdefault(comp, []).append(s)
            else:
                debiles.setdefault(comp, []).append(p)
        # --- medio foto/video
        mov = mov_mediano(fr10, t0, t1, caja_med, afuera=(comp == "pip"))
        m = medio_de(p, mov)
        if m is None:
            info["medio_ambiguos"] += 1
        elif m != p.get("medio"):
            if debug:
                print(f"  medio {t0:.2f}-{t1:.2f} gemini={p.get('medio')} medido={m} mov={mov:.2f}")
            p["medio"] = m
            info["medio_pisados"] += 1
    # Los splits de UN video comparten la costura (el layout no cambia entre planos): donde la geometría de un plano
    # no destaca (pico < fuerza mínima) y su valor de Gemini se aleja >0,03 de la mediana de los planos que SÍ
    # la midieron (>= 2), se toma esa mediana. Sin esto la costura quedaba en lo que Gemini adivinó (0,50 por
    # defecto) en los planos de poco contraste.
    for comp, ps in debiles.items():
        if len(fuertes.get(comp, [])) >= 2:
            cons = float(np.median(fuertes[comp]))
            for p in ps:
                gv = p.get("costura")
                if gv is None or abs(gv - cons) > 0.03:
                    p["costura"] = round(cons, 3)
                    info["costuras_consenso"] += 1
    if musica is not None:
        out["musica"] = bool(musica.get("musica"))
    out.setdefault("_meta", {})["paso_c"] = {"seg": round(time.time() - t, 1), **info,
                                              "musica_fuente": "_musica.json" if musica is not None else None}
    return out, info


def main():
    a = sys.argv[1:]

    def val(flag, default):
        if flag in a:
            i = a.index(flag)
            v = a[i + 1]
            del a[i:i + 2]
            return v
        return default

    if a and a[0] == "--uno":    # --uno <piloto.json> <video> <salida.json>: UNA referencia, sin `_musica.json`
        sis = json.loads(Path(a[1]).read_text(encoding="utf8"))
        out, info = procesar(sis, Path(a[2]), None)
        Path(a[3]).parent.mkdir(parents=True, exist_ok=True)
        Path(a[3]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf8")
        print(info)
        return
    videos = Path(val("--videos", "referencias/verdad"))
    musica_p = val("--musica", None)
    solo = val("--solo", None)
    debug = "--debug" in a
    if debug:
        a.remove("--debug")
    if len(a) < 2:
        print(__doc__)
        sys.exit(2)
    din, dout = Path(a[0]), Path(a[1])
    dout.mkdir(parents=True, exist_ok=True)
    cache_musica = {}
    t_total = time.time()
    for f in sorted(din.glob("*.json")):
        if f.name.startswith("_") or (solo and f.stem != solo):
            continue
        sis = json.loads(f.read_text(encoding="utf8"))
        ref = sis.get("ref", f.stem)
        tanda, _, clave = ref.partition("-")
        mp = Path(musica_p) if musica_p else _dlx(tanda) / "_referencias" / "_musica.json"
        if mp not in cache_musica:
            cache_musica[mp] = json.loads(mp.read_text(encoding="utf8")).get("referencias", {}) if mp.exists() else {}
        musica = cache_musica[mp].get(clave)
        v = videos / f"{ref}.mp4"
        if not v.exists():
            print(f"(sin video para {ref}: {v})")
            continue
        t = time.time()
        out, info = procesar(sis, v, musica, debug)
        (dout / f.name).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf8")
        print(f"{ref}: {time.time() - t:.1f} s · {info} · musica={out.get('musica')}")
    print(f"TOTAL reloj: {time.time() - t_total:.1f} s")


if __name__ == "__main__":
    main()
