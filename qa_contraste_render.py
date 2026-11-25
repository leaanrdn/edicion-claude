# -*- coding: utf-8 -*-
r"""¿CUÁNTA SOMBRA HACE FALTA? — se mide sobre el RENDER y se escala hasta que pasa (2026-08-28).

    python qa_contraste_render.py "<proyecto>" [adN ...] --estilo montserrat2
        [--aplicar]   (18-11) lo que pide la escalera → _edicion.json + job (editar.py lo corre ANTES de quemar el sub)
        [--forzar]    (18-11) mide aunque haya sello verde con la misma huella (`<pieza>/edit/_contraste_verde.json`)

Hermano de `qa_contraste_subs.py`, que mide el FONDO. Este mide **el frame ya quemado**, que es la
única forma de decidir una sombra: la sombra no cambia el fondo, cambia lo que rodea a la letra.

CÓMO MIDE — por DIFERENCIA, no por color:
  · máscara del texto = donde `final.mp4` se aclaró respecto de `av_nosubs.mp4`. Es la técnica del
    cartel [[cartel-no-tapa-la-cabeza]]: buscar «píxeles casi blancos» se come una remera crema.
  · NÚCLEO = esa máscara erosionada (la panza del glifo, blanco pleno).
  · ANILLO = los 6 px inmediatamente alrededor del glifo, en el frame FINAL — o sea, ya con la
    sombra puesta. Ahí es donde la sombra hace su trabajo.
  · contraste = WCAG entre el núcleo y el anillo. Con `off` el anillo ES el fondo; con silueta el
    anillo es negro y el contraste se dispara.

Y ESCALA: prueba los niveles de sombra en orden de menos a más y se queda con **el primero que
pasa**, para no ponerle a una pieza más sombra de la que necesita.
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

sys.stdout.reconfigure(encoding="utf-8")
import os
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude/skills/edicion-aroll")   # (24-10, D2) igual que editar.py: con EDICION_AROLL el gate re-quema con el MISMO subs.py
# ⛔ EL UMBRAL DEPENDE DE LO QUE EL ESTILO YA TRAE (2026-08-29). Estaba fijo en 4,5 —el de un
# estilo SIN NINGUNA defensa— y se lo aplicaba también a `montserrat`, que lleva contorno fino:
# medido contra la vara equivocada, el gate pedía silueta para un estilo cuya definición es NO
# tener sombra. Los tres valores son los de `qa_contraste_subs.DEFENSA`, que ya los tenía
# escritos: es la misma escala de WCAG (4,5 texto normal · 3,0 texto grande).
MINIMO = 4.5
MINIMO_DE = {"palabra": 4.5,   # (07-10) = montserrat2
             "montserrat": 3.0, "3": 3.0,  # contorno fino: aguanta 3,0. El resto va contra 4,5.
             "4": 3.0, "5": 3.0}           # karaoke de caja (2026-09-23): mismo contorno fino que el 3
SEG = 2.5

# ⛔ La escalera es la MISMA silueta de `u7`, cada vez más fuerte — no contornos duros.
# El contorno nítido cambia el carácter de la letra; la silueta la deja igual y sólo le pone un
# halo detrás, que es lo que hace falta. `silueta_fuerza` escala bord, blur y opacidad de las
# tres capas; 1.0 es la de u7.
NIVELES = [("sin nada", {"sub_bord": 0, "sub_shadow": 0, "shadow_style": "off"})] + [
    ("silueta %.0f %%" % (f * 100),
     {"sub_bord": 0, "sub_shadow": 2, "shadow_style": "silueta", "silueta_fuerza": f})
    # ⛔ 2026-08-29: **cada peldaño subió 10 puntos, salvo el último** (Leandro). Era
    # 0,15 · 0,25 · 0,35 · 0,50 · 0,70 · 1,00 y quedó 0,25 · 0,35 · 0,45 · 0,60 · 0,80 · 1,00.
    # El motivo es lo que se vio en R51: con la escalera vieja las piezas quedaban **al borde** —
    # el gate elegía el primer peldaño que pasaba y varias se entregaban con la sombra justa. Un
    # piso más alto deja margen sin cambiar el carácter de la letra, porque la silueta sólo agrega
    # halo. El **último no se toca**: 1,00 es la silueta completa de `poppins` y es el techo.
    # ⛔ 2026-08-29 (2ª pasada, Leandro): **el segundo peldaño va en 0,40**, mirando el frame —
    # el caso que lo fijó es la remera estampada de la c9 de R51, donde 0,35 todavía dejaba el
    # dibujo del fondo metiéndose en la letra. Y **se retiró el 0,45**: a 5 puntos del anterior
    # no se distingue a ojo, así que era una corrida más del gate que no cambiaba ninguna
    # decisión. Queda `0,25 · 0,40 · 0,60 · 0,80 · 1,00`, con saltos de 15-20.
    for f in (0.25, 0.40, 0.60, 0.80, 1.0)]


# Cuánta silueta trae cada estilo de fábrica. Espeja los presets de `subs.py`: si allá se agrega
# un estilo, acá también — si no, la escalera arranca de un piso equivocado y no escala nada.
SILUETA_DE = {"poppins": 1.0, "u7": 1.0, "montserrat": 0.0, "inter": 0.0,
              "montserrat2": 0.23,   # el estándar ya trae un piso de silueta
              "palabra": 0.23,       # (07-10) = montserrat2 con un cartel por palabra: mismo look, misma vara
              # ⛔ LOS ESTILOS NUMERADOS (2026-08-30). Al dar de alta un estilo en `subs.py` hay
              # que tocarlo en TRES lugares: el preset, esta tabla y `MINIMO_DE`. Si no, el gate
              # lo mide contra la vara de un estilo sin defensa y le pide sombra a uno que ya la
              # trae — o peor, se la pide a `3`, que se define por NO tener sombra.
              "1": 1.0, "2": 1.0, "3": 0.0,
              # estilos de CAJA (2026-09-23): no llevan silueta y el gate los exime (ESTILOS_CAJA)
              "caja": 0.0, "4": 0.0, "5": 0.0,
              "presets": 0.0}   # (29-09) sub de piezas con presets: SemiBold + el HALO de los presets (shadow_style
                                # "preset"), escalado por silueta_fuerza; su escalera va aparte (ver `probar`)
ESTILOS_CAJA = {"caja"}   # «4» y «5» (karaoke de caja de color) sólo encajan la PALABRA activa: se miden


def run(c, **kw):
    r = subprocess.run(c, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit("!! %s falló:\n%s" % (c[0], (r.stderr or r.stdout)[-1000:]))
    return r


def rel(l):
    c = l / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def contraste(a, b):
    x, y = rel(max(a, b)), rel(min(a, b))
    return (x + 0.05) / (y + 0.05)


def medir(sin_subs, con_subs):
    """(contraste núcleo/anillo, luma del núcleo, luma del anillo) sobre el frame quemado."""
    a0 = np.asarray(Image.open(sin_subs).convert("L"), dtype=float)
    a1 = np.asarray(Image.open(con_subs).convert("L"), dtype=float)
    dif = (a1 - a0) > 45                       # el texto ACLARA el frame; la sombra lo oscurece
    if dif.sum() < 400:
        return None
    m = Image.fromarray((dif * 255).astype("uint8"))
    nucleo = np.asarray(m.filter(ImageFilter.MinFilter(5)), dtype=bool)   # erosión: la panza
    fuera = np.asarray(m.filter(ImageFilter.MaxFilter(13)), dtype=bool)   # dilatación
    anillo = fuera & ~np.asarray(m.filter(ImageFilter.MaxFilter(3)), dtype=bool)
    if nucleo.sum() < 200 or anillo.sum() < 200:
        return None
    ln, la = float(a1[nucleo].mean()), float(a1[anillo].mean())
    return contraste(ln, la), ln, la


DT_VENTANA = (0.0, -0.05, 0.05, -0.10, 0.10)   # (08-10) palabra suelta de 0,1-0,3 s: si en el cuadro exacto no hay texto medible, se prueba en los vecinos


# ---- (11-10) CUADROS EN TRANSICIÓN: no se miden --------------------------------------------------------------
# Un cuadro dentro de un fundido / «sube» / «pop» / salida «baja» del texto es texto SEMITRANSPARENTE o corrido:
# no mide la sombra, mide la transición (falso rojo V10a: salida fundido de toda la pieza, 52,06 s). Las ventanas
# salen del master.ass que acaba de escribir subs.py en el recorte (\fad, \move, \t de escala/alfa, y los eventos
# partidos de la salida «baja»). Sin ninguna de esas marcas, `ok()` siempre dice True y NADA cambia.
def _seg_ass(x):
    h, m, s = x.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def ventanas_transicion(ass):
    """[(ini, fin, texto, [(w0, w1), ...])] por evento Dialogue; ventanas en segundos del recorte."""
    out = []
    if not ass.exists():
        return out
    for ln in ass.read_text(encoding="utf-8").splitlines():
        if not ln.startswith("Dialogue:"):
            continue
        mm = re.match(r"Dialogue: \d+,([^,]+),([^,]+),[^{]*?,,(?:0,0,,)?(.*)$", ln)   # subs.py escribe «Sub,,0,0,,{tags}texto»
        if not mm:
            continue
        a, b = _seg_ass(mm.group(1)), _seg_ass(mm.group(2))
        cuerpo = mm.group(3)
        tags = "".join(re.findall(r"\{([^}]*)\}", cuerpo))
        txt = re.sub(r"\{[^}]*\}", "", cuerpo).strip()
        vs = []
        for m in re.finditer(r"\\fad\((\d+),(\d+)\)", tags):
            i, o = int(m.group(1)) / 1000.0, int(m.group(2)) / 1000.0
            if i > 0: vs.append((a, a + i))
            if o > 0: vs.append((b - o, b))
        for m in re.finditer(r"\\move\(([-\d.]+),([-\d.]+),([-\d.]+),([-\d.]+)(?:,(-?\d+),(-?\d+))?\)", tags):
            if (m.group(1), m.group(2)) == (m.group(3), m.group(4)):
                continue
            t1, t2 = (int(m.group(5)), int(m.group(6))) if m.group(5) is not None else (0, int(round((b - a) * 1000)))
            vs.append((a + max(0, t1) / 1000.0, a + max(0, t2) / 1000.0))
        for m in re.finditer(r"\\t\((-?\d+),(-?\d+),(?:[\d.]+,)?([^)]*)\)", tags):
            if re.search(r"\\(fsc|\da|alpha)", m.group(3)):
                vs.append((a + max(0, int(m.group(1))) / 1000.0, a + max(0, int(m.group(2))) / 1000.0))
        out.append((a, b, txt, vs))
    return out


def instante_estable(evs, t, margen=0.03, min_cand=4):
    """(t_estable, info). Si `t` no cae en ninguna ventana de transición -> (t, None). Si cae: el instante estable MÁS
    CERCANO de la misma frase (mismo texto); (None, info) si la frase no tiene ninguno."""
    wins = [(w0 - margen, w1 + margen) for _, _, _, vs in evs for w0, w1 in vs]
    def en_trans(x): return any(w0 <= x <= w1 for w0, w1 in wins)
    if not en_trans(t):
        return t, None
    act = [e for e in evs if e[0] - 1e-6 <= t <= e[1] + 1e-6]
    txts = {e[2] for e in act} or {""}
    mis = [e for e in evs if e[2] in txts]
    a, b = min(e[0] for e in mis), max(e[1] for e in mis)
    cand, x = [], a
    while x <= b + 1e-9:
        if not en_trans(x) and any(e[0] <= x <= e[1] for e in mis):
            cand.append(x)
        x += 0.01
    info = "cuadro en transición («%s»)" % "/".join(sorted(txts))[:40]
    if len(cand) < min_cand and margen == 0.0:   # V11 c1: el borde EXACTO entre dos ventanas (fin de la entrada = inicio de la salida) es un instante quieto
        raw = [(w0, w1) for _, _, _, vs in evs for w0, w1 in vs]
        pts = sorted({w1 for _, w1 in raw})        # sólo el FIN de una ventana (la entrada ya terminó); el inicio de una entrada es texto invisible
        cand = [p for p in pts if a <= p <= b and any(e[0] <= p <= e[1] - 0.02 for e in mis)
                and not any(w0 + 1e-6 < p < w1 - 1e-6 for w0, w1 in raw)]
    if len(cand) < min_cand:
        return None, info
    return min(cand, key=lambda c: abs(c - t)), info


def medir_cerca(tmp, t_rel, con_png_stem, ok=None):
    """(08-10, estilo `palabra`) mide en t_rel y, si no hay texto medible (palabra que recién entra o ya salió),
    en cuadros vecinos de la MISMA ventana, nunca se saltea en silencio. Devuelve (medida, png_con)."""
    ult = None
    for k, dt in enumerate(DT_VENTANA):
        t = min(max(0.0, t_rel + dt), SEG - 0.04)
        if ok is not None and not ok(t):
            continue   # (11-10) cuadro vecino dentro de una transición: no se mide
        sin = tmp / ("sin_%d.png" % k)
        con = tmp / ("%s_%d.png" % (con_png_stem, k))
        run(["ffmpeg", "-y", "-v", "error", "-ss", "%.2f" % t, "-i", str(tmp / "edit" / "av_nosubs.mp4"),
             "-frames:v", "1", str(sin)])
        run(["ffmpeg", "-y", "-v", "error", "-ss", "%.2f" % t, "-i", str(tmp / "edit" / "final.mp4"),
             "-frames:v", "1", str(con)])
        m = medir(sin, con)
        ult = con
        if m:
            return m, con
    return None, ult


def probar(ad, t_peor, estilo, tmpbase):
    edit = ad / "edit"
    desde = max(0.0, t_peor - SEG / 2)
    tmp = tmpbase / ("ct_" + ad.parent.name + "_" + ad.name)   # 12-10: con proyecto (H25 ad7 y H26 ad7 se pisaban)
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / "edit").mkdir(parents=True)

    run(["ffmpeg", "-y", "-v", "error", "-ss", "%.2f" % desde, "-t", "%.2f" % SEG,
         "-i", str(edit / "av_nosubs.mp4"), "-c:v", "libx264", "-crf", "16",
         "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac",
         str(tmp / "edit" / "av_nosubs.mp4")])
    tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))
    ws = [dict(w, s=round(w["s"] - desde, 3), e=round(w["e"] - desde, 3))
          for w in tl["words"] if w["e"] > desde and w["s"] < desde + SEG]
    for w in ws:
        w["s"] = max(0.0, w["s"]); w["e"] = min(SEG, w["e"])
    if not ws:
        return None
    (tmp / "edit" / "timeline.json").write_text(
        json.dumps({**tl, "words": ws, "out_end": SEG}, ensure_ascii=False), encoding="utf-8")

    base = json.loads((edit / "job.json").read_text(encoding="utf-8"))
    propio = base.get("estilo", "montserrat2")
    base = {**base, "estilo": estilo, "root": str(tmp), "broll": {}, "inserts": {}, "title": None}
    base.pop("ocultar_sub", None)   # 15-10: sus tiempos son de la pieza entera, no del recorte → ocultaba TODO el sub y daba «SIN MEDIR»
    if base.get("presets"):
        # 29-09: sólo los presets que caen ENTEROS en el recorte de 2,5 s (el resto no existe en ese timeline y
        # subs.py muere con «no encuentro …»)
        sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts" / "presets"))
        import presets_texto as _PT
        keep = []
        for sp in _PT.expandir_fases(base["presets"]):   # 21-10: «fases» = un tramo por fase (misma expansión que resolver)
            i0 = _PT._buscar(sp["desde"], ws, 0)
            if i0 is not None and _PT._buscar(sp.get("hasta", sp["desde"]), ws, i0) is not None:
                keep.append(sp)
        base["presets"] = keep
    # ⛔ Al forzar OTRO estilo hay que sacar los campos sueltos del job: pisan al preset y se
    # termina midiendo una mezcla. (Y la defensa del estilo NO se lee del job — ahí están los
    # defaults del estilo viejo; sale de la tabla de abajo, que espeja los presets de subs.py.)
    if estilo != propio:
        for k in ("font", "karaoke", "karaoke_color", "sub_bord", "sub_shadow",
                  "shadow_style", "silueta_fuerza", "mayus", "tracking_pct"):
            base.pop(k, None)
    else:
        # (24-10, H63 ad3) NO se saca "font": con estilo propio subs.py medía el sub explícito (Helvetica 99) contra GRANDE/CHICO de Montserrat 134/100.
        for k in ("karaoke", "karaoke_color"):
            base.pop(k, None)

    sin = tmp / "sin.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", "%.2f" % (t_peor - desde),
         "-i", str(tmp / "edit" / "av_nosubs.mp4"), "-frames:v", "1", str(sin)])

    # ⛔ EL PRIMER PELDAÑO ES LA PIEZA COMO ESTÁ, sin overrides. Arrancar la escalera en
    # «sin nada» medía a las piezas `u7` SIN su silueta y reportaba como «lo que tiene» un
    # contraste que no era el suyo. La escalera sólo puede SUBIR desde lo que ya hay.
    escalera = [("tal cual", {})]
    _propia = base.get("silueta_fuerza", SILUETA_DE.get(estilo, 0.0))
    escalera += [(e, c) for e, c in NIVELES
                 if c.get("silueta_fuerza", 0.0) > _propia]
    if estilo == "presets":
        # ⛔ 29-09 (Leandro: «el contraste/sombreado negro … en relación al umbral contraste texto-fondo»): el HALO
        # de los presets y su sub se elige ENTERO por el umbral — la escalera arranca DESDE ABAJO (no desde lo que
        # tiene: el default 0,8 puede sobrar) y queda el primero que pasa + uno. Mueve sub y presets juntos.
        escalera = [("halo %.0f %%" % (c["silueta_fuerza"] * 100),
                     {"shadow_style": "preset", "silueta_fuerza": c["silueta_fuerza"]})
                    for _, c in NIVELES if "silueta_fuerza" in c]

    salida = []
    _est = {"t": t_peor - desde, "ok": None, "hecho": False}   # (11-10) instante ajustado a uno ESTABLE (fuera de fundidos)
    for etq, campos in escalera:
        j = {**base, **campos}
        (tmp / "edit" / "job.json").write_text(json.dumps(j, ensure_ascii=False, indent=1),
                                               encoding="utf-8")
        shutil.rmtree(tmp / "edit" / "fonts", ignore_errors=True)
        run([sys.executable, str(SKILL / "subs.py"), str(tmp / "edit" / "job.json")])
        if not _est["hecho"]:
            _est["hecho"] = True
            evs = ventanas_transicion(tmp / "edit" / "master.ass")
            if any(vs for _, _, _, vs in evs):
                _wins = [(w0 - 0.03, w1 + 0.03) for _, _, _, vs in evs for w0, w1 in vs]
                _est["ok"] = lambda x, _w=_wins: not any(w0 <= x <= w1 for w0, w1 in _w)
                tn, info = instante_estable(evs, t_peor - desde)
                if info and tn is None:
                    # (V11 c1) frase corta con entrada + salida LATERALES (250 ms + 250 ms): la entrada termina donde empieza la salida,
                    # no sobra un tramo quieto con margen. El instante EXACTO del borde sí es estable (texto en su sitio y opaco):
                    # se mide ahí, con margen 0 (antes se salteaba y bajaba la cobertura del gate).
                    tn2, info2 = instante_estable(evs, t_peor - desde, margen=0.0, min_cand=1)
                    if tn2 is not None:
                        tn, info = tn2, info + " (borde de la transición)"
                        _wins0 = [(w0 + 0.005, w1 - 0.005) for _, _, _, vs in evs for w0, w1 in vs]
                        _est["ok"] = lambda x, _w=_wins0: not any(w0 <= x <= w1 for w0, w1 in _w)
                if info:
                    if tn is None:
                        print("  %-6s t=%5.2f s   SALTEADO: %s y la frase no tiene un instante estable (no se mide)"
                              % (ad.name, t_peor, info))
                        return [("SALTEADO", None, None)]
                    print("  %-6s t=%5.2f s   %s -> medido en t=%5.2f s (estable)" % (ad.name, t_peor, info, tn + desde))
                    _est["t"] = tn
        m, con = medir_cerca(tmp, _est["t"], "con_%s" % etq.replace(" ", "_").replace("%", "p"), _est["ok"])
        salida.append((etq, m, con))
        if m and m[0] >= MINIMO_DE.get(estilo, MINIMO):
            # ⛔ Y SÓLO SI HIZO FALTA SUBIR (2026-08-29). Si «tal cual» ya pasa, la pieza NO
            # está al borde y no hay nada que compensar: proponer el peldaño siguiente ahí hace
            # que el gate **nunca converja** —aplicás lo que pide y la corrida siguiente pide
            # otro más—, que es la definición de un rojo que enseña a ignorar los rojos.
            if etq == "tal cual":
                break
            # ⛔ UN ESCALÓN MÁS QUE EL MÍNIMO (Leandro, 2026-08-28): *«no lo hagas al mínimo
            # mínimo, sino un poquito más oscuro»*. El primero que pasa queda justo en el borde
            # del umbral, y el umbral es una escala prestada (WCAG), no una medición nuestra —
            # así que el que se elige es el SIGUIENTE, si existe.
            i = [e for e, _ in escalera].index(etq)
            if i + 1 < len(escalera):
                etq2, campos2 = escalera[i + 1]
                j = {**base, **campos2}
                (tmp / "edit" / "job.json").write_text(
                    json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
                shutil.rmtree(tmp / "edit" / "fonts", ignore_errors=True)
                run([sys.executable, str(SKILL / "subs.py"), str(tmp / "edit" / "job.json")])
                m2, con2 = medir_cerca(tmp, _est["t"], "con_%s" % etq2.replace(" ", "_").replace("%", "p"), _est["ok"])
                salida.append((etq2, m2, con2))
            break
    return salida


def peor_momento(ad):
    """El instante más comprometido de la pieza, medido sobre el FONDO (barato, sin quemar).
    Reusa `qa_contraste_subs`, que ya sabe recortar el rectángulo donde cae el cartel."""
    import qa_contraste_subs as F
    r = F.analizar(ad)
    if not r or not r[3]:
        return None
    return min(r[3], key=lambda x: x[3])[0]


N_INSTANTES = 5   # (08-10) instantes medidos por pieza (los más comprometidos, ≥ 1,5 s entre sí); `--instantes N`


def peores_momentos(ad, n):
    """Los `n` instantes más comprometidos por el FONDO, separados ≥ 1,5 s. (Antes UNO solo: una pieza con sombra casi
    invisible daba verde si el peor instante estimado caía sobre fondo cómodo — estilo `palabra`, R4-ANG 08-10.)"""
    import qa_contraste_subs as F
    r = F.analizar(ad)
    if not r or not r[3]:
        return []
    elegidos = []
    for f in sorted(r[3], key=lambda x: x[3]):
        if all(abs(f[0] - e) >= 1.5 for e in elegidos):
            elegidos.append(f[0])
        if len(elegidos) >= n:
            break
    return elegidos


# ⛔ 18-11 (HERRAMIENTA «sin rojo», H77 ad2: 3 corridas IGUALES en rojo «silueta 60 %» hasta que el editor la escribió a
# mano). `editar.py` (paso `subs`) corre esto con `--aplicar` ANTES de quemar: lo que pide la escalera va a
# `_edicion.json[<pieza>]` y al job, y el sub sale bien de entrada. Y una medición VERDE deja sello con su huella: el
# `qa_subs` que sigue (o un subs re-corrido sin cambios) no vuelve a quemar 5 instantes para dar lo mismo. Forma del sello
# copiada de `editar.firma_build` / `cierre_pieza.rojo_previo`. Test: scripts/verificar/test_sin_rojo_1811.py subs.
SELLO = "_contraste_verde.json"   # en <pieza>/edit/: {"huella", "cuando"} de la última medición VERDE


def huella(ad, estilo):
    """Lo que lee la medición: job.json y timeline.json (contenido), av_nosubs.mp4 (tamaño+mtime), el estilo pedido,
    N_INSTANTES y el código que mide y quema (este archivo, qa_contraste_subs, subs.py, presets_texto). Misma huella =
    misma medida (el quemado de `probar` es determinista)."""
    import hashlib
    e = ad / "edit"
    partes = [str(estilo), str(N_INSTANTES)]
    for f in (e / "job.json", e / "timeline.json"):
        try:
            partes.append(hashlib.md5(f.read_bytes()).hexdigest())
        except OSError:
            partes.append(f.name + ":-")
    aqui = Path(__file__).resolve().parent
    for f in (e / "av_nosubs.mp4", aqui / "qa_contraste_render.py", aqui / "qa_contraste_subs.py", SKILL / "subs.py",
              aqui / "scripts" / "presets" / "presets_texto.py"):
        try:
            st = f.stat()
            partes.append("%s:%d:%d" % (f.name, st.st_size, st.st_mtime_ns))
        except OSError:
            partes.append(f.name + ":-")
    return hashlib.md5("|".join(partes).encode("utf-8")).hexdigest()[:16]


def verde_previo(ad, estilo):
    """Cuándo dio VERDE la última medición con ESTA MISMA huella, o None."""
    try:
        d = json.loads((ad / "edit" / SELLO).read_text(encoding="utf-8"))
    except Exception:
        return None
    return d.get("cuando") if d.get("huella") == huella(ad, estilo) else None


def sellar_verde(ad, estilo):
    import time
    try:
        (ad / "edit" / SELLO).write_text(json.dumps({"huella": huella(ad, estilo),
                                                     "cuando": time.strftime("%Y-%m-%d %H:%M:%S")}), encoding="utf-8")
    except OSError:
        pass


def claves_pedido(niv):
    """Lo que pide el rojo, como claves del job: «silueta 60 %» → {"shadow_style": "silueta", "silueta_fuerza": 0.6} ·
    «fuerza 0.80» (estilo presets) → {"silueta_fuerza": 0.8} · «SIN MEDIR» → None. UNA cuenta para lo que se imprime y lo
    que escribe `--aplicar` (el «60/100» → 60 de R68 no vuelve)."""
    if niv.startswith("fuerza "):
        return {"silueta_fuerza": float(niv.split()[1])}
    if "%" in niv:
        try:
            return {"shadow_style": "silueta",
                    "silueta_fuerza": float("%g" % (float(niv.split()[-2].replace(",", ".")) / 100))}
        except ValueError:
            return None
    return None


def aplicar_claves(proj, pieza, claves):
    """`_edicion.json[<pieza>]` (atómico + candado, `comun/edicion_json`, como `mv_cara.py`) y el job de la pieza."""
    sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts" / "comun"))
    import edicion_json as EJ
    if (proj / "_edicion.json").exists():
        for k, v in claves.items():
            EJ.poner(proj, pieza, k, v)
    jp = proj / pieza / "edit" / "job.json"
    j = json.loads(jp.read_text(encoding="utf-8"))
    if any(j.get(k) != v for k, v in claves.items()):
        jp.write_text(json.dumps({**j, **claves}, ensure_ascii=False, indent=1), encoding="utf-8")


def main(proj, ads, estilo, tmpbase, aplicar=False, forzar=False):
    proj = Path(proj)
    carpetas = [proj / a for a in ads] if ads else sorted(
        d for d in proj.iterdir() if d.is_dir() and d.name.lower().startswith("ad"))
    otros = " · ".join("%s %.1f:1" % (k, v) for k, v in sorted(MINIMO_DE.items()))
    print("  contraste núcleo/anillo sobre el RENDER · mínimo %.1f:1  (%s)\n" % (MINIMO, otros))
    faltan = []
    saltadas = []
    pares = []
    no_alcanza, medidas = set(), {}
    for ad in carpetas:
        if not (ad / "edit" / "av_nosubs.mp4").exists():
            continue
        cuando = None if forzar else verde_previo(ad, estilo)
        if cuando:
            print("  %-6s verde el %s con ESTE mismo job, timeline y base → no se re-mide (`--forzar` mide igual)"
                  % (ad.name, cuando))
            continue
        ts = peores_momentos(ad, N_INSTANTES)
        if not ts:
            print("  %-6s no pude ubicar el peor momento" % ad.name)
        pares += [(ad, t) for t in ts]
    vistos = set()
    for ad, t in pares:
        _job = json.loads((ad / "edit" / "job.json").read_text(encoding="utf-8"))
        est = estilo or _job.get("estilo", "montserrat2")
        if _job.get("presets"): est = "presets"   # 29-09: con presets subs.py quema SIEMPRE el estilo `presets`
        # ⛔ LOS ESTILOS DE CAJA NO SE MIDEN (2026-09-23): la caja opaca ES la defensa — texto negro
        # sobre blanco pleno, sea cual sea el fondo. Además la escalera de silueta pisaría
        # `sub_bord`, que en `caja` es el PADDING: la «corrección» rompería el estilo.
        if est in ESTILOS_CAJA:
            if ad.name not in vistos:
                print("  %-6s estilo %s: caja opaca — exento del contraste" % (ad.name, est))
            vistos.add(ad.name); continue
        if est == "presets":   # su escalera es entera por pieza (halo de sub + presets): un solo instante
            if ad.name in vistos:
                continue
            vistos.add(ad.name)
        r = probar(ad, t, est, tmpbase)
        if not r:
            continue
        if r[0][0] == "SALTEADO":   # (11-10) el motivo ya se imprimió; no cuenta como medido
            saltadas.append((ad.name, t))
            continue
        medidas[ad.name] = ad
        # el ELEGIDO es el último de la lista: `probar` corta en el primero que pasa y agrega
        # uno más (el margen que pidió Leandro). Si ninguno pasó, la lista está entera.
        paso = [x for x in r if x[1] and x[1][0] >= MINIMO_DE.get(est, MINIMO)]
        gana = r[-1] if paso else None
        prim = r[0][1]
        if est == "presets" and gana is not None:   # 29-09: la fuerza ES la del umbral; se compara con la del job
            f_gana = int(gana[0].split()[1]) / 100
            jf = json.loads((ad / "edit" / "job.json").read_text(encoding="utf-8")).get("silueta_fuerza")
            print("  %-6s %-12s t=%5.2f s   halo elegido por el umbral: %s (%.1f:1) · job: %s"
                  % (ad.name, est, t, gana[0], gana[1][0], jf if jf is not None else "sin medir"))
            # 06-10 (FOUNDER R4 ad1): el umbral da el PISO, no el valor (Leandro 02-10: «el sombreado negro se tiene
            # que VER», FOUNDER ≥ 1,0). Antes exigía IGUALDAD y un job en 1,0 con piso 0,80 salía rojo (se declaraba a
            # mano en cada pieza: R3 ad1, R4 ad1). Ahora sólo falla si el job tiene MENOS sombra que el umbral.
            if jf is None or float(jf) < f_gana - 1e-6:
                faltan.append((ad.name, "fuerza %.2f" % f_gana))
            continue
        if gana is None:
            # ⚠ `r` puede traer TODAS las mediciones vacías: pasa cuando la máscara del texto sale
            # vacía en ese instante (un cartel que todavía no entró, o un frame sin subtítulo).
            # Sin esta guarda, `max()` sobre la lista vacía **mata la corrida entera** y las
            # piezas siguientes se quedan sin medir — un gate que se cae es peor que uno que
            # marca de más [[gates-ciegos-y-gates-que-mienten]].
            medidos = [x[1][0] for x in r if x[1]]
            if not medidos:
                # 24-11 (H79 ad8, sub «Sí» de 2 letras): con «!!» para que `rojos_entrega.json` pueda aceptarlo
                # (sin línea «!!»/«ROJO:» el cierre no tenía qué casar y el rojo era inaceptable aunque Claude lo mirara).
                print("  !! %-6s %-12s t=%5.2f s   sin texto medible en ese instante — se mira a mano"
                      % (ad.name, est, t))
                faltan.append((ad.name, "SIN MEDIR"))
                continue
            print("  %-6s %-12s t=%5.2f s   ni la silueta completa alcanza (mejor %.1f:1)"
                  % (ad.name, est, t, max(medidos)))
            faltan.append((ad.name, "silueta 100 %"))
            no_alcanza.add(ad.name)   # 18-11: `--aplicar` no lo «arregla»: sombreado fuerte o caja es criterio
        elif gana is r[0]:
            print("  %-6s %-12s t=%5.2f s   %5.1f:1  ok tal cual" % (ad.name, est, t, prim[0]))
        else:
            print("  %-6s %-12s t=%5.2f s   %5.1f:1 con lo que tiene  ->  %s da %.1f:1"
                  % (ad.name, est, t, prim[0] if prim else 0, gana[0], gana[1][0]))
            faltan.append((ad.name, gana[0]))
    print()
    # (08-10) varios instantes por pieza: se queda con lo MÁS ALTO que pidió alguno (un solo renglón por pieza)
    def _rango(niv):
        n = re.findall(r"[\d.]+", niv.replace(",", "."))
        if niv == "SIN MEDIR": return -1.0
        if niv == "silueta 100 %": return 1.01
        return (float(n[0]) / (100 if "%" in niv else 1)) if n else 0.0
    mejor = {}
    for n_, niv_ in faltan:
        if n_ not in mejor or _rango(niv_) > _rango(mejor[n_]):
            mejor[n_] = niv_
    faltan = list(mejor.items())
    for n_, ad_ in medidas.items():
        if n_ not in mejor:
            sellar_verde(ad_, estilo)
    if aplicar:   # 18-11: lo que pide la escalera va a _edicion.json + job ANTES de quemar (editar.py, paso subs)
        hechos = []
        for n_, niv_ in faltan:
            c = None if n_ in no_alcanza else claves_pedido(niv_)
            if c and n_ in medidas:
                aplicar_claves(proj, n_, c)
                hechos.append(n_)
                print("  %-6s APLICADO antes de quemar (%s): %s → _edicion.json[%s] y job"
                      % (n_, niv_, ", ".join('"%s": %s' % (k, json.dumps(v)) for k, v in c.items()), n_))
        faltan = [(n_, niv_) for n_, niv_ in faltan if n_ not in hechos]
    if faltan:
        print("  %d pieza(s) piden más sombra (o, en estilo presets, fijar en el job la fuerza que eligió el umbral):"
              % len(faltan))
        for n, niv in faltan:
            if niv.startswith("fuerza "):   # 29-09: estilo presets → sólo la fuerza (sub + presets)
                print("     %-6s -> \"silueta_fuerza\": %s   (estilo presets: halo del sub y de los presets)" % (n, niv.split()[1]))
                continue
            # ✅ 04-10: imprimía «60/100» y se escribía `60` en el job (subs.py va en 0-1: 60 = silueta COMPLETA,
            # R68 ad3/ad4). Ahora el valor listo para pegar: 0.6.
            c = claves_pedido(niv)   # 18-11: la misma cuenta que escribe `--aplicar`
            val = "%g" % c["silueta_fuerza"] if c else niv
            print("     %-6s -> \"shadow_style\": \"silueta\", \"silueta_fuerza\": %s" % (n, val))
    else:
        print("  TODO EN ORDEN")
    if saltadas:
        print("  (%d instante(s) SALTADO(S) por estar en una transición sin instante estable: %s)"
              % (len(saltadas), ", ".join("%s %.2f s" % x for x in saltadas)))
    if faltan and aplicar:   # 18-11: la herramienta hizo lo que pudo; el rojo de lo que queda lo da el qa_subs (alarma)
        print("  ⚠ --aplicar: lo de arriba NO se eligió solo (SIN MEDIR / ni la silueta completa) — qa_subs da el rojo")
        return 0
    return 1 if faltan else 0

if __name__ == "__main__":
    a = sys.argv[1:]
    est, tmp, pos, i = None, Path("."), [], 0
    while i < len(a):
        if a[i] == "--estilo":
            est = a[i + 1]; i += 2
        elif a[i] == "--instantes":
            N_INSTANTES = int(a[i + 1]); i += 2
        elif a[i] == "--tmp":
            tmp = Path(a[i + 1]); i += 2
        elif a[i] in ("--aplicar", "--forzar"):   # 18-11: elegir y escribir la sombra antes de quemar · medir aunque haya sello
            pos.append(a[i]); i += 1
        else:
            pos.append(a[i]); i += 1
    flags = {x for x in pos if x.startswith("--")}
    pos = [x for x in pos if not x.startswith("--")]
    if not pos:
        sys.exit(__doc__)
    sys.exit(main(pos[0], pos[1:], est, tmp, aplicar="--aplicar" in flags, forzar="--forzar" in flags) or 0)
