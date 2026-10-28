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
  · 28-10 (H66 cuerpo «60 días de garantía», FALSO ROJO 1,4:1 que Leandro leyó perfecto): en los estilos SIN caja
    (sombra · contorno · mayuscula · renglon), cuando la letra NO aclara el cuadro (no hay «texto»), se ubica por su
    COLOR (el del estilo + los de `--palabras-estilo`; el DOMINANTE): píxel que cambió, cerca de ese color y que NO es el
    fondo oscurecido por la sombra. Núcleo = esa letra erosionada; anillo = 1-6 px alrededor en `final_txt` (la sombra/nube
    que tiene REALMENTE atrás) → WCAG con la luminancia de R,G,B (la letra es de color; el atajo gris subestima el dorado:
    4,4 vs 4,8). Modo «letra». Antes, una letra que OSCURECE el cuadro (dorado #C8941E sobre pared clara) caía en «caja»:
    tomaba la PARED entre letras (184) como letra y la letra dorada + sombra (153) como fondo. Si el color no aparece,
    sigue «caja» como siempre; estilos CON caja y letras que aclaran: sin cambios.
Salida del rojo (SUBS-CARTELES-OVERLAYS § CARTEL INICIAL): sombreado más fuerte (`--sombra fuerte`) o CARTEL CON FONDO.
  · 28-10 (H66 cuerpo): si el texto es EVENTUAL (misma vara que texto_pantalla: `--eventual`, o `--desde` > 0 sin `--cartel`) la
    caja está PROHIBIDA → la salida que se sugiere es «mové el texto a la zona del sub o usá la sombra MEDIDA de su tercio»
    (`contraste_tercios.py`; antes decía «subí `--sombra-ganancia`», y eso terminó en la sombra de todo el video, #93).
  · 28-10 (regla PERMANENTE de Leandro, H66 caja verde 3,3:1): MÍNIMO POR TEXTO. CARTEL (no eventual, con su línea en
    `_edicion.json`) con MAYÚSCULA ≥ 50 px → 3:1 (WCAG «texto grande»); todo lo demás 4,5. Tamaño = `cap_px` del sidecar de
    texto_pantalla, si no `fs` × alto de la «H» de la fuente; sin tamaño medible → 4,5. Valores en
    `scripts/comun/decisiones/cartel_contraste.json`. El encabezado de cada texto dice qué mínimo usó y por qué.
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
# 28-10 (H66): color de la LETRA por estilo SIN caja (espejo de texto_pantalla.ESTILOS[estilo][2]) y nombres de
# `--palabras-estilo` (espejo de texto_pantalla._COL_NOM). Estilos CON caja → [] = modo «letra» apagado (sigue «caja»).
LETRA_SIN_CAJA = {"sombra": (255, 255, 255), "contorno": (255, 255, 255), "mayuscula": (255, 255, 255),
                  "renglon": (255, 255, 255)}
COL_NOM = {"amarillo": (255, 216, 0), "dorado": (224, 156, 36), "blanco": (255, 255, 255), "rojo": (230, 32, 40),
           "negro": (16, 16, 16)}
TOL_COLOR = 40       # distancia máx. por canal entre el píxel quemado y el color de la letra (compresión)
TOL_SOMBRA = 14      # residuo RGB bajo el cual un píxel es «el fondo oscurecido» (sombra negra), no letra


def _f(mask, k, maxf=True):
    m = Image.fromarray((mask * 255).astype("uint8"))
    return np.asarray(m.filter(ImageFilter.MaxFilter(k) if maxf else ImageFilter.MinFilter(k)), dtype=bool)


def colores_letra(estilo, opts):
    """28-10: colores RGB con que se pintó la letra (estilo SIN caja + `--palabras-estilo`); [] si el estilo lleva caja."""
    import re
    base = LETRA_SIN_CAJA.get((estilo or "").strip())
    if base is None:
        return []
    cols = [base]
    o = opts or ""
    i = o.find("--palabras-estilo")
    for c in (re.findall(r"color\W+([0-9A-Fa-f]{6}\b|[A-Za-z]+)", o[i:]) if i >= 0 else []):
        rgb = COL_NOM.get(c.lower())
        if rgb is None and re.fullmatch(r"[0-9A-Fa-f]{6}", c):
            rgb = (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))
        if rgb and rgb not in cols:
            cols.append(rgb)
    return cols


def _lum(rgb):
    """Luminancia relativa WCAG de un color sRGB 0-255 (por canal, no del gris)."""
    c = np.asarray(rgb, dtype=float) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return float(0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2])


def _gris(rgb):
    return float(0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2])


def medir_letra(c0, c1, colores):
    """28-10: (contraste, gris núcleo, gris anillo, "letra") o None, sobre dos cuadros RGB float del MISMO recorte.
    Letra = píxel que cambió, a ≤ TOL_COLOR de un color de la letra y que NO es el fondo oscurecido (c1 ≈ s·c0, s ≤ 1:
    eso es la sombra negra). Anillo = 1-6 px alrededor de la letra en el cuadro quemado (lo que tiene atrás de verdad)."""
    dif = np.abs(c1 - c0).max(axis=2) > UMBRAL
    if dif.sum() < MIN_PX:
        return None
    n0 = (c0 * c0).sum(axis=2)
    s = (c1 * c0).sum(axis=2) / np.maximum(n0, 1.0)
    resid = np.sqrt(((c1 - s[..., None] * c0) ** 2).sum(axis=2))
    sombra = (n0 > 900) & (s <= 1.0) & (resid < TOL_SOMBRA)
    capas = []
    for col in colores:
        cerca = np.abs(c1 - np.asarray(col, dtype=float)).max(axis=2) <= TOL_COLOR
        g = cerca & dif & (~sombra if _gris(col) > 60 else True)  # letra negra = color de sombra: no se descarta
        capas.append(_f(_f(g, 3, maxf=False), 3))                 # apertura: fuera píxeles sueltos
    todas = np.logical_or.reduce(capas)
    letra = max(capas, key=lambda g: int(g.sum()))                # el color DOMINANTE (no el promedio blanco+acento)
    if letra.sum() < MIN_PX:
        return None
    nuc = _f(letra, 5, maxf=False)
    anillo = _f(letra, 13) & ~_f(todas, 3)
    if nuc.sum() < 200 or anillo.sum() < 200:
        return None
    cn, ca = c1[nuc].mean(axis=0), c1[anillo].mean(axis=0)
    ln, la = _lum(cn), _lum(ca)
    return (max(ln, la) + 0.05) / (min(ln, la) + 0.05), _gris(cn), _gris(ca), "letra"


_RGB = {}


def _cuadro_rgb(ruta, t):
    """Cuadro RGB (H×W×3 uint8) o None; mismo ffmpeg que cartel_caracteres._cuadro pero rgb24."""
    import subprocess
    k = (str(ruta), round(t, 3))
    if k not in _RGB:
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(ruta), "-frames:v", "1",
               "-vf", f"scale={CC.W}:{CC.H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        raw = subprocess.run(cmd, capture_output=True, creationflags=getattr(CC, "NO_WINDOW", 0)).stdout
        _RGB[k] = np.frombuffer(raw, np.uint8).reshape(CC.H, CC.W, 3) if len(raw) == CC.W * CC.H * 3 else None
    return _RGB[k]


def medir(a0, a1, c0=None, c1=None, colores=None):
    """(contraste, luma núcleo, luma anillo, modo) o None, sobre dos cuadros gris float del MISMO recorte.
    Orden: «texto» (la letra ACLARA el cuadro) → 28-10 «letra» (estilo sin caja: `colores` + cuadros RGB `c0`/`c1`; la
    letra NO aclara, p. ej. dorado sobre pared clara) → «caja»."""
    sube = (a1 - a0) > UMBRAL
    if sube.sum() >= MIN_PX:
        nuc = _f(sube, 5, maxf=False)
        anillo = _f(sube, 13) & ~_f(sube, 3)
        if nuc.sum() >= 200 and anillo.sum() >= 200:
            ln, la = float(a1[nuc].mean()), float(a1[anillo].mean())
            return contraste(ln, la), ln, la, "texto"
    if colores and c0 is not None and c1 is not None:
        m = medir_letra(c0, c1, colores)
        if m is not None:
            return m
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


def es_eventual(opts):
    """28-10: la MISMA vara que texto_pantalla.py (`eventual = --eventual o (--desde > 0 y sin --cartel)`): ahí la caja está prohibida."""
    import re
    o = opts or ""
    if re.search(r"--eventual\b", o):
        return True
    m = re.search(r"--desde\s+(-?[\d.]+)", o)
    return bool(m) and float(m.group(1)) > 0 and not re.search(r"--cartel\b", o)


SALIDA_CARTEL = "sombreado fuerte o cartel con fondo"
# 28-10 (auditoría de tokens, #93): subir `--sombra-ganancia` a ciegas terminaba en la sombra de TODO el video más fuerte.
# La sombra se elige por TERCIO con lo medido (`contraste_tercios.py`); si el tercio no da, el texto se muda.
SALIDA_EVENTUAL = ("texto EVENTUAL (caja prohibida): mové el texto a la zona del sub o usá la sombra MEDIDA de su tercio "
                   "(`scripts/verificar/contraste_tercios.py <T> <adN>` → `edit/_contraste_tercios.json`); nunca la sombra de todo el video")


def _decision():
    """28-10: mínimos de `scripts/comun/decisiones/cartel_contraste.json` (regla 28-10: cartel grande 3:1, el resto 4,5)."""
    try:
        d = json.loads((AQUI.parents[1] / "scripts" / "comun" / "decisiones" / "cartel_contraste.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        d = {}
    return float(d.get("minimo_grande", 3.0)), float(d.get("cap_grande_px", 50))


MINIMO_GRANDE, CAP_GRANDE = _decision()


def tamano_cap(edit, it):
    """28-10: (alto de MAYÚSCULA en px de 1920, de dónde) o (None, por qué no). Primero el `cap_px` que texto_pantalla escribió en
    el sidecar del cartel; si no está, `fs` × alto de la «H» de la fuente del estilo."""
    sc = edit / f"{it.get('nombre')}.json"
    if sc.exists():
        try:
            cap = json.loads(sc.read_text(encoding="utf-8")).get("cap_px")
            if cap:
                return float(cap), f"sidecar {sc.name}"
        except Exception:  # noqa: BLE001
            pass
    if it.get("estilo") == "renglon":
        return None, "estilo renglon: cada renglón con su tamaño"
    fs = it.get("fs") or CC._num(it.get("opts") or "", "--fs")
    fuente = CC._resolver_fuente(it.get("opts") or "", it.get("estilo"))
    if fs and fuente:
        try:
            import texto_estandar as TE   # scripts/comun (ya en sys.path)
            return float(fs) * TE.cap_ratio(fuente), f"fs {float(fs):.0f} × {fuente.name}"
        except Exception as ex:  # noqa: BLE001
            return None, f"no pude medir la fuente ({type(ex).__name__})"
    return None, "sin sidecar con cap_px ni fs"


def umbral(edit, it, ev, minimo=4.5):
    """28-10 (regla PERMANENTE de Leandro): (mínimo, motivo) de UN texto. 3:1 sólo para el CARTEL (no eventual, con su línea en
    `_edicion.json`) con mayúscula ≥ CAP_GRANDE px; todo lo demás, y todo lo que no se puede medir, queda en `minimo` (4,5)."""
    if ev:
        return minimo, "texto eventual"
    if not (it.get("opts") or "").strip():
        return minimo, "sidecar sin cartel en _edicion.json"
    cap, de = tamano_cap(edit, it)
    if cap is None:
        return minimo, f"tamaño sin medir ({de})"
    if cap >= CAP_GRANDE:
        return min(minimo, MINIMO_GRANDE), f"cartel grande: mayúscula {cap:.0f} px ≥ {CAP_GRANDE:.0f} ({de})"
    return minimo, f"cartel chico: mayúscula {cap:.0f} px < {CAP_GRANDE:.0f} ({de})"


def ventanas(tdir, pieza, minimo=4.5):
    """[(nombre, texto, t0, t1, de_config, eventual, colores_letra, (mínimo, motivo))]; sin t0/t1 en la config, los tramos donde
    final_txt difiere de final."""
    items, avisos = CC.armar_items(tdir, pieza)
    edit = Path(tdir) / pieza / "edit"
    out, sin_v = [], []
    for it in items:
        ev = es_eventual(it.get("opts"))
        cols = colores_letra(it.get("estilo"), it.get("opts"))
        um = umbral(edit, it, ev, minimo)
        for k, f in enumerate(it["fases"]):
            nom = it["nombre"] + (f" fase {k + 1}" if len(it["fases"]) > 1 else "")
            if f.get("t0") is not None and f.get("t1") is not None and f["t1"] > f["t0"]:
                out.append((nom, f.get("texto") or it["texto"], float(f["t0"]), float(f["t1"]), True, ev, cols, um))
            else:
                sin_v.append((nom, f.get("texto") or it["texto"], ev, cols, um))
    if sin_v and items:
        segs = CC.detectar_segmentos(items[0]["previo"], items[0]["video"])
        usados = {(round(v[2], 1), round(v[3], 1)) for v in out}
        libres = [s for s in segs if not any(abs(s[0] - u[0]) < 0.5 for u in usados)]
        for i, (nom, tx, ev, cols, um) in enumerate(sin_v):
            if i < len(libres):
                out.append((nom, tx, libres[i][0], libres[i][1], False, ev, cols, um))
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
    vs, av = ventanas(tdir, pieza, minimo)
    res["avisos"] += av
    for nom, tx, t0, t1, de_cfg, ev, cols, (um, um_por) in vs:
        filas, malos = [], 0
        for fr in (0.15, 0.5, 0.85):
            t = t0 + fr * (t1 - t0)
            a0, a1 = CC._cuadro(base, t), CC._cuadro(video, t)
            if a0 is None or a1 is None:
                filas.append(f"{t:6.2f}s  sin cuadro")
                continue
            a0, a1 = a0.astype(float), a1.astype(float)
            rgb = []                                  # 28-10: cuadros RGB sólo si hacen falta (modo «letra»)

            def _rgb():
                if not rgb:
                    r0, r1 = _cuadro_rgb(base, t), _cuadro_rgb(video, t)
                    rgb.extend([r0.astype(float), r1.astype(float)] if r0 is not None and r1 is not None else [None, None])
                return rgb
            en_split = cy is not None and any(a <= t < b for a, b in tramos_split)
            partes = [("arriba", slice(0, cy)), ("abajo", slice(cy, CC.H))] if en_split else [("", slice(0, CC.H))]
            medidas = []
            for lado, sl in partes:
                d = np.abs(a1[sl] - a0[sl]) > UMBRAL
                if en_split and d.sum() < MIN_PX:
                    continue                      # el cartel no toca esta mitad
                m = medir(a0[sl], a1[sl])
                if cols and (m is None or m[3] != "texto"):   # 28-10: la letra no aclara → se ubica por su color
                    c0, c1 = _rgb()
                    if c0 is not None:
                        m = medir(a0[sl], a1[sl], c0[sl], c1[sl], cols)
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
                mal = k < um        # 28-10: el mínimo de ESTE texto (3:1 cartel grande · 4,5 el resto)
                malos += mal
                # ⛔ formato de la fila «!!» SIN CAMBIOS: `rojos_entrega.json` las compara textual (±1 cuadro)
                filas.append(f"{'!!' if mal else '  '} {t:6.2f}s{etq}  {k:5.1f}:1  ({modo}: núcleo {ln:.0f} · anillo {la:.0f})")
        res["textos"].append({"nombre": nom, "texto": tx, "t0": t0, "t1": t1, "filas": filas, "rojo": malos > 0, "eventual": ev,
                              "minimo": um, "minimo_por": um_por,
                              "salida": (SALIDA_EVENTUAL if ev else SALIDA_CARTEL) if malos else None})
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
        print(f"{'ROJO' if r['rojo'] else 'ok  '} {r['nombre']} {r['t0']:.2f}-{r['t1']:.2f}s «{r['texto'][:40]}»"
              + (" [eventual]" if r.get("eventual") else "")
              + (f" · mínimo {r['minimo']:g}:1 ({r.get('minimo_por')})" if r.get("minimo") is not None else ""))
        for f in r["filas"]:
            print(f"     {f}")
        if r.get("salida"):
            print(f"     → salida: {r['salida']}")
    for av in res["avisos"]:
        print(f"   ~ {av}")
    n_r = sum(r["rojo"] for r in res["textos"])
    rojos = [r for r in res["textos"] if r["rojo"]]
    salida = (SALIDA_EVENTUAL if all(r.get("eventual") for r in rojos) else
              SALIDA_CARTEL if not any(r.get("eventual") for r in rojos) else
              f"cartel: {SALIDA_CARTEL} · {SALIDA_EVENTUAL}") if rojos else SALIDA_CARTEL
    print(f"cartel_contraste {tdir.name} {a.pieza}: {'ROJO' if n_r else 'OK'} ({len(res['textos'])} texto(s), {n_r} en rojo; "
          f"mínimo {a.minimo:g}:1, cartel grande (mayúscula ≥ {CAP_GRANDE:.0f} px) {min(a.minimo, MINIMO_GRANDE):g}:1; salida: {salida})")
    return 1 if n_r else 0


if __name__ == "__main__":
    sys.exit(main())
