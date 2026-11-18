#!/usr/bin/env python
"""cartel_chat.py — carteles TIPO CHAT de una réplica (R69-c2, 04-10): caja blanca redondeada con ✅ VERDE dibujado
(`texto_pantalla.py --estilo blanca` no trae glifos de emoji: sale un cuadrado, IMPREVISTOS) y «Sin …» en caja ROJA plana
con texto blanco en negrita. Sobre un video ya quemado (p. ej. `edit/final_txt.mp4`), sin tocar el audio.

    python scripts/componer/cartel_chat.py <entrada.mp4> <salida.mp4> <items.json> [--fs 56] [--png-dir DIR]

items.json = [{"texto": "Menos Agotado", "tipo": "check"|"sin", "desde": 13.23, "hasta": 14.7, "y": 1185}, ...]
`y` = borde SUPERIOR del cartel en px sobre 1080x1920, centrado en X. Imprime la caja de cada cartel (x0,y0,x1,y1)
para medirla contra cabeza/cuello (`capa_vs_persona.py`) y el subtítulo.

BURBUJA iMessage (XCEPTION 17-11, P7 CARTEL-VARIANTES · ficha A01 ladymoskigna R1): `"tipo": "burbuja"` (o `--estilo burbuja` para
los items sin «tipo») = caja azul iMessage, letra blanca Inter Regular alineada a la IZQUIERDA y COLA abajo a la derecha. Forma
copiada del modo «✅ verde» de este mismo archivo (lienzo ×3, `rounded_rectangle`, resize LANCZOS, texto encima). Los números
medidos viven en `BURBUJA`; el azul se oscurece hasta el mínimo del gate `cartel_contraste` (decisiones/cartel_contraste.json, con
la `_lum` del propio gate). ⛔ 17-11 (Leandro «es un insert de mensaje»): sin «y» se coloca como un INSERT (`espacio_insert.decidir`,
PEGADA a cuello/sub, `y_de_burbuja`); sin persona o sin lugar pegado (o `--colocar cartel`, lo de antes) va al centro del hueco entre
el borde de arriba y la cabeza (`texto_pantalla.banda_cabeza`) o, sin cabeza, con el centro en el 19 % del alto; nunca tapa la cara (ROJO; `--tapar-cabeza` lo permite, como en texto_pantalla). Es TEXTO
BÁSICO (reforma 17-11): ESTÁTICA por defecto; la entrada es opt-in por item (`"entrada": "desliza_blur"`) o `--entrada`, con la curva
de entradas.json por `texto_pantalla._entrada_overlay` (los números no se copian acá).

    python -P scripts/componer/cartel_chat.py in.mp4 out.mp4 items.json --estilo burbuja [--entrada desliza_blur] [--tapar-cabeza]
    items.json = [{"texto": "¿Te zumban los oídos de noche?", "desde": 0.3, "hasta": 2.9, "entrada": "desliza_blur"}]
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
import texto_pantalla as TP  # noqa: E402  (fuente Poppins y colores de la casa)
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
from texto_estandar import ANCHO_MAX as ANCHO_STD, INTERLINEA, cap_ratio, fs_para  # noqa: E402  07-10 estándar fijo

# ── BURBUJA (P7): medido en _recursos-xception/edicion/recortes/01_1_cartel-burbuja-imessage.png (ref 720x1280): azul (34,140,246),
# em ≈ 35 px, radio ≈ 34 px (≈ 1 em = 22 % del alto de la caja de 2 renglones), padding ≈ 1 em arriba/abajo y ≈ 0,65 em al costado,
# cola ≈ 0,2 em afuera en las últimas filas con el borde de abajo-derecha RECTO. En fracciones de fs para que escale con la letra
# ESTÁNDAR: la «mayúscula 1,3 %» de la ficha es la altura de x de la ref y la letra de la casa no baja del estándar (ascendente 49 px),
# por eso el tope de ancho es 60 % y no 50 % (el mismo texto, con la letra de la casa, ocupa eso).
BURBUJA = {
    "caja": "#2F8CF0",                                  # azul iMessage de la ficha; se OSCURECE (luminosidad HLS) hasta el gate
    "letra": (255, 255, 255),
    "fuente": "Inter/static/Inter_18pt-Regular.ttf",    # «sistema iOS (SF Pro / tipo Inter), regular»
    "ancho_max_pct": 60,                                # tope del CUERPO (sin la cola), % de 1080
    "x_centro_pct": 53,                                 # centro del cuerpo (ficha: 53 % del ancho)
    "y_centro_pct": 19,                                 # sin cabeza en el cuadro (ficha: centro ≈ 19 % del alto)
    "radio_fs": 1.0,
    "pad_x_fs": 0.65,
    "pad_y_fs": 1.0,
    "cola_sale_fs": 0.2,                                # cuánto asoma la punta a la derecha del cuerpo
    "cola_alto_fs": 0.55,                               # desde qué altura (sobre el piso) arranca la curva de la cola
}


def _caja_legible(fs, ttf):
    """-> (rgb, contraste pedido, contraste final, mínimo): el azul de BURBUJA con la luminosidad HLS bajada (mismo tono) hasta el
    mínimo del gate `cartel_contraste` contra la letra: `minimo_grande` si la mayúscula ≥ `cap_grande_px`, si no `minimo`
    (decisiones/cartel_contraste.json). La luminancia es la `_lum` del propio gate (WCAG por canal)."""
    import colorsys
    import decisiones
    sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
    from cartel_contraste import _lum
    dc = decisiones.leer("cartel_contraste")
    minimo = dc["minimo_grande"] if cap_ratio(ttf) * fs >= dc["cap_grande_px"] else dc["minimo"]
    lt = _lum(BURBUJA["letra"])

    def ratio(c):
        lo, hi = sorted((_lum(c), lt))
        return (hi + 0.05) / (lo + 0.05)
    h = BURBUJA["caja"].lstrip("#")
    rgb = c = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    hh, ll, ss = colorsys.rgb_to_hls(*(v / 255 for v in rgb))
    while ratio(c) < minimo and ll > 0:
        ll = max(0.0, ll - 0.002)
        c = tuple(round(v * 255) for v in colorsys.hls_to_rgb(hh, ll, ss))
    return c, ratio(rgb), ratio(c), minimo


def medidas_burbuja(texto, fs=None):
    """-> dict con el armado de la burbuja, sin dibujar: fs (None = ESTÁNDAR FIJO de la fuente de la burbuja), renglones (corte
    entre palabras contra el tope de ancho, como `png`), paso (= el de `png`), pads, radio, cola, ancho/alto del CUERPO (el PNG =
    cuerpo + cola a la derecha) y el azul ya legible con sus contrastes."""
    ttf = TP.FONTS / BURBUJA["fuente"]
    fs = fs or fs_para(ttf, 1080)
    f = ImageFont.truetype(str(ttf), fs)
    pad_x, pad_y = round(fs * BURBUJA["pad_x_fs"]), round(fs * BURBUJA["pad_y_fs"])
    tope = round(BURBUJA["ancho_max_pct"] / 100 * 1080) - 2 * pad_x
    lineas, act = [], ""
    for w in texto.split():
        cand = (act + " " + w).strip()
        if f.getlength(cand) <= tope or not act:
            act = cand
        else:
            lineas.append(act)
            act = w
    lineas.append(act)
    bbs = [f.getbbox(l) for l in lineas]
    tw = max(b[2] - b[0] for b in bbs)
    top, th1 = min(b[1] for b in bbs), max(b[3] for b in bbs) - min(b[1] for b in bbs)   # misma base para todos los renglones
    paso = max(INTERLINEA, th1 + round(fs * 0.22))
    th = th1 + paso * (len(lineas) - 1)
    caja, c0, c1, minimo = _caja_legible(fs, ttf)
    return {"fs": fs, "font": f, "lineas": lineas, "bbs": bbs, "top": top, "paso": paso, "pad_x": pad_x, "pad_y": pad_y,
            "ancho": tw + 2 * pad_x, "alto": th + 2 * pad_y, "radio": round(fs * BURBUJA["radio_fs"]),
            "cola": round(fs * BURBUJA["cola_sale_fs"]), "cola_alto": round(fs * BURBUJA["cola_alto_fs"]),
            "caja": caja, "contraste": (c0, c1, minimo)}


def _png_burbuja(texto, fs):
    """Forma copiada del modo «✅ verde» de `png` (lienzo ×3, rounded_rectangle, LANCZOS, texto encima): cuerpo azul con la
    esquina de abajo-derecha RECTA + cola (curva cóncava, bezier cuadrática) que asoma abajo a la derecha; letra a la IZQUIERDA."""
    m = medidas_burbuja(texto, fs)
    W, H, c, S = m["ancho"], m["alto"], m["cola"], 3
    fill = tuple(m["caja"]) + (255,)
    im = Image.new("RGBA", ((W + c) * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W * S - 1, H * S - 1], radius=m["radio"] * S, fill=fill, corners=(True, True, False, True))
    xr, yb, ca = W * S - 1, H * S - 1, m["cola_alto"] * S
    p0, k, pt = (xr, yb - ca), (xr, yb), (xr + c * S, yb)
    curva = [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * k[0] + t * t * pt[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * k[1] + t * t * pt[1])
             for t in (i / 24 for i in range(25))]
    d.polygon(curva + [(xr - ca, yb), (xr - ca, yb - ca)], fill=fill)
    im = im.resize((W + c, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for i, (l, b) in enumerate(zip(m["lineas"], m["bbs"])):
        d.text((m["pad_x"] - b[0], m["pad_y"] - m["top"] + i * m["paso"]), l, font=m["font"], fill=tuple(BURBUJA["letra"]) + (255,))
    return im


def y_burbuja(alto, cabeza, y=None, tapar=False):
    """Borde de ARRIBA de la burbuja (px de 1920). `y` dado se respeta salvo que pise la cabeza (ROJO; `tapar` = a propósito). Sin
    `y`: con cabeza (`texto_pantalla.banda_cabeza` → (pelo, barbilla)) = centro del hueco entre el borde de arriba y el pelo −
    MARGEN_CABEZA (la regla de los carteles de arriba; ROJO si no entra con AIRE_MIN); sin cabeza = centro en `y_centro_pct`."""
    if y is not None:
        y = int(y)
        if cabeza and not tapar and y < cabeza[1] and y + alto > cabeza[0]:
            sys.exit(f"!! ROJO burbuja: y {y}-{y + alto} pisa la cabeza {cabeza[0]}-{cabeza[1]} (nunca tapa la cara; "
                     "--tapar-cabeza sólo si es a propósito)")
        return y
    if cabeza:
        pelo = cabeza[0] - TP.MARGEN_CABEZA
        if pelo - alto < 2 * TP.AIRE_MIN:
            sys.exit(f"!! ROJO burbuja: no entra arriba de la cabeza (hueco 0-{pelo} px, burbuja {alto} px + aire {TP.AIRE_MIN} por lado); "
                     "pasá «y» a mano o acortá el texto")
        return round((pelo - alto) / 2)
    return round(BURBUJA["y_centro_pct"] / 100 * 1920 - alto / 2)


def y_de_burbuja(entrada, it, alto, tapar=False, colocar="insert"):
    """(y, cabeza, nota) de una burbuja. ⛔ Leandro 17-11 («es un insert de mensaje»): la burbuja es un INSERT → sin «y» se coloca
    con la MISMA regla que los inserts (`espacio_insert.decidir`: PEGADA a cuello/sub del lado con más aire, hueco ≤ INSERT_HUECO_MAX;
    reglas/BROLL.md § Insert PEGADO), no en el hueco de arriba del cartel. Sin persona medida o sin lugar pegado → el hueco de arriba
    de antes (`y_burbuja`) con aviso. `colocar="cartel"` = el comportamiento de antes. «y» a mano se respeta (con el ROJO de cabeza)."""
    d, h = float(it["desde"]), float(it["hasta"])
    cab = TP.banda_cabeza(entrada, d, h)
    if it.get("y") is not None or colocar == "cartel":
        return y_burbuja(alto, cab, it.get("y"), tapar), cab, ("y a mano" if it.get("y") is not None else "hueco de arriba (--colocar cartel)")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import espacio_insert as EI
    y, info = EI.decidir(entrada, d, h, alto, "auto", Path(entrada).parent)
    if y is not None:
        return int(y), cab, (f"INSERT pegado ({info.get('lado')}: pelo {info.get('pelo')} · cuello {info.get('cuello')} · sub "
                             f"{info.get('sub')} · hueco {info.get('hueco')} px a {info.get('mas_cerca')})")
    return y_burbuja(alto, cab, None, tapar), cab, f"⚠ sin lugar de INSERT pegado ({info.get('error')}) → hueco de arriba"


def png(texto, tipo, fs):
    # ⛔ 07-10 ESTÁNDAR FIJO (scripts/comun/texto_estandar.py): fs None = ascendente 49 px; texto ≤ 784 px (más
    # renglones, nunca letra más chica); interlínea 85 px.
    if tipo == "burbuja":                                      # P7: iMessage (estándar de SU fuente, Inter Regular)
        return _png_burbuja(texto, fs)
    fs = fs or fs_para(TP.FONTS / "Poppins" / "Poppins-Bold.ttf", 1080)
    f = TP._fuente(fs)
    lineas, act = [], ""
    for w in texto.split():
        cand = (act + " " + w).strip()
        if f.getlength(cand) <= ANCHO_STD or not act:
            act = cand
        else:
            lineas.append(act)
            act = w
    lineas.append(act)
    texto = lineas[0] if len(lineas) == 1 else "\n".join(lineas)
    bbs = [f.getbbox(l) for l in lineas]
    bb = bbs[0]
    tw = max(b[2] - b[0] for b in bbs)
    th = max(b[3] - b[1] for b in bbs)
    paso = max(INTERLINEA, th + round(fs * 0.22))
    th = th + paso * (len(lineas) - 1)
    pad_x, pad_y = round(fs * 0.55), round(fs * 0.34)
    ic = round(fs * 0.95) if tipo == "check" else 0          # lado del ✅
    gap = round(fs * 0.30) if ic else 0
    W, H = tw + 2 * pad_x + ic + gap, max(th, ic) + 2 * pad_y
    # ×3 para suavizar el borde y el check
    S = 3
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if tipo == "check":
        d.rounded_rectangle([0, 0, W * S - 1, H * S - 1], radius=TP.RADIO * S, fill=(255, 255, 255, 255))
        cx, cy, r = (pad_x + ic // 2) * S, (H // 2) * S, ic * S // 2
        d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=r // 4, fill=(76, 175, 80, 255))
        pts = [(cx - r * 0.50, cy + r * 0.02), (cx - r * 0.12, cy + r * 0.42), (cx + r * 0.52, cy - r * 0.38)]
        d.line(pts, fill=(255, 255, 255, 255), width=max(3, r // 4), joint="curve")
        letra, tx = (0, 0, 0, 255), pad_x + ic + gap
    else:                                                      # «Sin …»: caja roja plana, texto blanco
        d.rectangle([0, 0, W * S - 1, H * S - 1], fill=(214, 40, 40, 255))
        letra, tx = (255, 255, 255, 255), pad_x
    im = im.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for i, (l, b) in enumerate(zip(lineas, bbs)):
        d.text((tx + (tw - (b[2] - b[0])) // 2 - b[0], (H - th) // 2 - b[1] + i * paso), l, font=f, fill=letra)
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida"); ap.add_argument("items")
    ap.add_argument("--fs", type=int, default=None, help="default = ESTÁNDAR FIJO 07-10 (antes 56); pisarlo sólo si Leandro lo pide")
    ap.add_argument("--png-dir")
    ap.add_argument("--estilo", choices=("check", "sin", "burbuja"), default=None,
                    help="P7: tipo de los items SIN «tipo» (burbuja = iMessage). Sin el flag, como siempre (el item trae su tipo)")
    ap.add_argument("--entrada", dest="entrada_anim", choices=("corte",) + TP.TIPOS_CURVA, default=None,
                    help="P7: entrada de los items sin «entrada» (curvas de entradas.json). Default seco = TEXTO BÁSICO estático")
    ap.add_argument("--tapar-cabeza", action="store_true",
                    help="burbuja con «y» a mano sobre la cabeza A PROPÓSITO (sin el ROJO); el nombre es el de texto_pantalla")
    ap.add_argument("--colocar", choices=("insert", "cartel"), default="insert",
                    help="burbuja sin «y»: insert = regla de INSERT pegado (Leandro 17-11 «es un insert de mensaje», default) · "
                         "cartel = el hueco de arriba de la cabeza (lo de antes)")
    a = ap.parse_args()
    # 17-11 (XC consolidación): entrada == salida → EN SITIO (editar.py la pone como último eslabón sobre final_txt.mp4, para que el
    # sidecar final_txt.json del cartel siga siendo el de ese archivo). ffmpeg no lee y escribe el mismo archivo: temporal + replace.
    final = Path(a.salida)
    en_sitio = final.resolve() == Path(a.entrada).resolve()
    if en_sitio:
        a.salida = str(final.with_name(final.stem + ".chat_tmp" + final.suffix))
    items = json.load(open(a.items, encoding="utf8"))
    pd = Path(a.png_dir) if a.png_dir else Path(tempfile.mkdtemp(prefix="cartel_chat_"))
    pd.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", a.entrada]
    filt, last = [], "0:v"
    for i, it in enumerate(items):
        tipo = it.get("tipo") or a.estilo
        if not tipo:
            sys.exit(f"!! item {i}: sin «tipo» y sin --estilo")
        im = png(it["texto"], tipo, it.get("fs", a.fs))
        p = pd / f"chat{i}.png"
        im.save(p)
        if tipo == "burbuja":
            m = medidas_burbuja(it["texto"], it.get("fs", a.fs))
            x0 = max(0, min(1080 - im.size[0], round(BURBUJA["x_centro_pct"] / 100 * 1080 - m["ancho"] / 2)))
            y0, cab, nota = y_de_burbuja(a.entrada, it, im.size[1], a.tapar_cabeza, a.colocar)
            print(f"   colocación: {nota}")
        else:
            x0 = (1080 - im.size[0]) // 2
            y0 = int(it["y"])
        print(f"[{i}] {it['texto']!r} {it['desde']}-{it['hasta']} s · caja x{x0}-{x0 + im.size[0]} y{y0}-{y0 + im.size[1]} "
              f"({im.size[0]}x{im.size[1]})")
        if tipo == "burbuja":
            c0, c1, mn = m["contraste"]
            print(f"   burbuja: caja #{'%02X%02X%02X' % tuple(m['caja'])} (pedido {BURBUJA['caja']} = {c0:.2f}:1 → {c1:.2f}:1, mínimo "
                  f"{mn:g} de cartel_contraste) · fs {m['fs']} · {len(m['lineas'])} renglón(es) · radio {m['radio']} px · cola "
                  f"{m['cola']} px · cabeza {cab or 'no detectada'} → centro y {(y0 + im.size[1] / 2) / 19.2:.1f} %")
        out = f"v{i}"
        ent = it.get("entrada", a.entrada_anim)
        if ent in (None, "corte"):
            cmd += ["-i", str(p)]
            filt.append(f"[{last}][{i + 1}:v]overlay={x0}:{y0}:enable='between(t,{it['desde']},{it['hasta']})'[{out}]")
        else:                                              # P7: curva de entradas.json (forma de texto_pantalla.sobre_video_fases)
            if ent not in TP.TIPOS_CURVA:
                sys.exit(f"!! item {i}: entrada «{ent}» no es una curva de entradas.json {TP.TIPOS_CURVA}")
            t0, t1 = float(it["desde"]), float(it["hasta"])
            ov = TP._entrada_overlay(p, t0, t1, ent, TP._EN.curva(ent)["ms"], None, 0, f"c{i}", y_png=y0)
            cmd += ov["args"]
            filt.append(f"[{i + 1}:v]format=rgba,setpts=PTS+{t0:.3f}/TB[c{i}]")
            filt.append(f"[{last}][c{i}]overlay={x0 - ov['padx']}:{y0 - ov['pady']}:enable='gte(t,{t0:.3f})*lt(t,{t1:.3f})'[{out}]")
        last = out
    cmd += ["-filter_complex", ";".join(filt), "-map", f"[{last}]", "-map", "0:a?", "-c:v", "libx264", "-crf", "16",
            "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", a.salida]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        Path(a.salida).unlink(missing_ok=True) if en_sitio else None
        print(r.stderr[-1500:]); sys.exit(1)
    if en_sitio:
        import os
        os.replace(a.salida, final)
        a.salida = str(final)
    print("OK ->", a.salida)


if __name__ == "__main__":
    main()
