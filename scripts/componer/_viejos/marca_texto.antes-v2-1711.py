# -*- coding: utf-8 -*-
"""marca_texto.py — TEXTO DINÁMICO que se MARCA: `tachado` (D05, mito → verdad) y `subrayado` (D06), overlay con alfa (XC P4, 17-11).

    python -P scripts/componer/marca_texto.py tachado --out <adN>/broll/<id>.mov --texto "no es el estrés" --reemplazo "es el oído"
        [--desde T0] [--dur 4.0] [--video IN.mp4 --out-video OUT.mp4] [--edit <adN>/edit] [--pelo PX --menton PX]
        [--lado auto|arriba|abajo] [--y PX] [--eventual-a N|archivo] [--fuente TTF] [--color "#FFFFFF"] [--color-raya "#E0262A"]
        [--escala-reemplazo 1.6] [--glitch 0|1|2] [--sombra nube|no] [--fps 30] [--forzar]
    python -P scripts/componer/marca_texto.py subrayado --out <…>.mov --texto "falta de tiempo" [--subrayar tiempo] [--dur 2.0] [igual]

TACHADO (ficha 33 R7, medido a 30 fps): la línea 1 (el texto del guión, VERBATIM) entra en fade de 6 cuadros (el cuadro 0 ya se ve:
el sub se apaga en ese mismo cuadro); a los 15 cuadros (0,5 s) una raya ROJA #E0262A horizontal (0,12 × mayúscula) se DIBUJA de
izquierda a derecha en 2 cuadros (el golpe: en t0 nada, t0+1 parcial, t0+2 completa) y con la raya completa entra DEBAJO el
reemplazo en rojo, mayúscula ×1,6 (`--glitch 1|2` = aberración RGB de la ref en sus 3 primeros cuadros; default sin). 4 s, corte seco.
SUBRAYADO (ficha 33 R5): el texto entra en el mismo fade y, completo (cuadro 6), una raya BLANCA de 3 px se dibuja bajo `--subrayar`
(una palabra o varias seguidas; default todo el texto) en 4 cuadros. 2 s, corte seco.

Forma copiada de `eventual_barra.py` (CLI `--out/--texto/--dur/--fuente/--eventual-a/--fps/--forzar`, .mov ProRes 4444 + `<out>.json`
con `tinta`/`px`/`lienzo`/`pegar`/`tipografia_ab`, la A con `letra_a` = su `letra_y_texto`) + el `aplicar` del sidecar de
`card_redonda.py` (y su `escribir_mov` BT.709). Trazo = el de `iconos_tachados.cruz` (línea + tapas redondas dibujadas a SS× y
LANCZOS); draw-on = `flecha_circulo.ease`. Sin caja: la nube de `texto_pantalla._nube` (la sombra de los eventuales).
Curvas: defaults medidos de abajo, pisados por `scripts/comun/decisiones/entradas.json` `tipos.tachado` / `tipos.subrayado` si
existen (la tabla ÚNICA de P1; acá sólo se LEE; hoy no las trae → defaults). Letra: la A del video (regla 02-11): `--eventual-a` o `"eventual_a"` de la pieza dueña de `--out`;
sin B → MAYÚS; la línea 1 del tachado marcada `_…_` va en la B (Instrument Serif Italic, la cursiva de la ref; son 2 renglones reales);
el reemplazo SIEMPRE en la A. Con A, `--fuente` se IGNORA con aviso; sin A = `--fuente` o la A de la referencia (ET.REF_A).
Tamaño: el renglón más ancho al 75 % (`texto_estandar.fs_cartel`, tope de mayúscula 140 px el reemplazo / 140/1,6 la línea 1).
Posición = la del cartel (`zonas.lado_cartel` / `espacio_cartel` / `y_centrado`, centro de las mayúsculas en el centro del espacio)
con la cabeza MEDIDA: `--pelo/--menton` > YuNet sobre el a-roll de la pieza (`pelo_aroll.pelo_tramo` + `cartel_centro_hueco.
menton_tramo`; `--edit` o la carpeta de `--video`) > haar sobre `--video` (`texto_pantalla.banda_cabeza`); la tinta nunca entra en
la cara (± `zonas.MARGEN_CARA`). Sin cabeza → mitad de abajo con aviso. Centrado en x.
Es TEXTO DINÁMICO: REEMPLAZA al sub → el sidecar trae `ocultar_sub` = [editar._inicio_oculto(desde), hasta + 0,05] (la misma
ventana que `editar.ocultar_sub_carteles` da a un eventual) para `_edicion.json[adN].ocultar_sub`.
Pegar: `overlay_alfa.py <mov> --video IN --out-video OUT --t0 <desde> --hasta <desde+dur> --x 0 --y <pegar.y>` (lo corre solo si
vienen `--video` y `--out-video`) o el paso `overlay_card` de `post_fx`. Nunca pisa: `--forzar`.
"""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920
EDIC = Path(__file__).resolve().parents[2]
for _p in ("scripts/verificar", "scripts/componer", "scripts", "scripts/comun"):   # el último queda primero en sys.path
    sys.path.insert(0, str(EDIC / _p))
import decisiones as D  # noqa: E402
import eventual_tipografia as ET  # noqa: E402
import texto_estandar as TE  # noqa: E402
import zonas as Z  # noqa: E402
from card_redonda import escribir_mov  # noqa: E402  (ProRes 4444 yuva444p10le BT.709, sin ventana)
from flecha_circulo import ease  # noqa: E402  (draw-on: 1 − (1 − x)³)
from iconos_tachados import SS  # noqa: E402  (supersampling del trazo)

ROJO = "#E0262A"
DEF = {   # ficha 33 (javipereez__) a 30 fps; si entradas.json trae la clave, manda la tabla
    "tachado": {"dur_s": 4.0, "fade_cuadros": 6, "raya_retardo_cuadros": 15, "raya_cuadros": 2, "reemplazo_retardo_cuadros": 0,
                "glitch_cuadros": 3, "raya_grosor_cap": 0.12, "escala_reemplazo": 1.6},
    "subrayado": {"dur_s": 2.0, "fade_cuadros": 6, "raya_retardo_cuadros": 6, "raya_cuadros": 4, "grosor_px": 3},
}
GAP_RENGLON = 0.35      # tachado: aire entre la tinta de la línea 1 y la del reemplazo (× mayúscula del reemplazo)
GAP_SUBRAYADO = 0.14    # subrayado: de la base de la letra a la raya (× mayúscula)


def curvas(modo, fps):
    """Defaults medidos pisados por `entradas.json["tipos"][modo]` (sólo claves conocidas). Cuadros @30 → `fps`."""
    c, de = dict(DEF[modo]), "defaults medidos (ficha 33)"
    try:
        e = (D.leer("entradas").get("tipos") or {}).get(modo)     # misma ubicación que los tipos de P1 (`tipos.<nombre>`)
        if isinstance(e, dict):
            c.update({k: v for k, v in e.items() if k in c})
            de = "scripts/comun/decisiones/entradas.json"
    except D.DecisionError:
        pass
    for k in [k for k in c if k.endswith("_cuadros")]:
        c[k] = int(round(c[k] * fps / 30.0))
    return c, de


def letra_a(eventual_a, fuente, out):
    """-> (entrada A | None, ttf, origen, avisos). = `eventual_barra.letra_y_texto` (02-11) sin el texto: `--eventual-a` > A de la
    pieza dueña de --out > sin A: --fuente o la A de la referencia. Con A, --fuente se IGNORA con una línea."""
    e, origen = None, None
    if eventual_a:
        e = ET.resolver_a(eventual_a)
        if not e:
            sys.exit(f"ERROR: --eventual-a «{eventual_a}» no es de la lista A (fonts/EventualA/)")
        origen = "--eventual-a"
    else:
        r = ET.a_de_video(out)
        if r:
            e, origen = r[0], f"`eventual_a` de {r[1].name}/{r[2]}"
    if not e:
        return None, str(fuente or ET.ruta(ET.REF_A)), None, [
            "texto dinámico SIN letra A asignada: " + (f"--fuente {Path(str(fuente)).name}" if fuente else
                                                       f"la A de la referencia ({Path(ET.REF_A).name})")]
    av = []
    if fuente and Path(str(fuente)).name.casefold() != Path(e["archivo"]).name.casefold():
        av.append(f"--fuente {Path(str(fuente)).name} IGNORADO → la A del video")
    return e, str(ET.ruta(e["archivo"])), origen, av


def textos_tachado(texto, reemplazo):
    """Regla A/B (02-11) sobre los DOS renglones reales. -> (línea 1, reemplazo, línea 1 en B?, avisos)."""
    av = []
    if "\n" in str(texto) or "\n" in str(reemplazo):
        av.append("tachado = 1 renglón tachado + 1 de reemplazo: «\\n» → espacio")
    t1, t2 = " ".join(str(texto).split()), " ".join(str(reemplazo).split())
    if "_" in t2:
        t2 = t2.replace("_", "")
        av.append("B marcada en el reemplazo IGNORADA: el reemplazo va en la A (rojo Bold)")
    lineas, av0 = ET.parsear_marcas(t1 + "\n" + t2)
    if len(lineas) != 2:
        sys.exit("ERROR: --texto y --reemplazo no pueden estar vacíos")
    if ET.hay_b(lineas[:1]) and not all(b for _, b in lineas[0]):
        av0.append("B en parte de la línea 1: la línea tachada va ENTERA en la B")
    lineas = [[(w, ET.hay_b(lineas[:1])) for w, _ in lineas[0]], [(w, False) for w, _ in lineas[1]]]
    lineas, av1 = ET.decidir(lineas)
    lineas = ET.mayusculas(lineas)
    return " ".join(w for w, _ in lineas[0]), " ".join(w for w, _ in lineas[1]), ET.hay_b(lineas[:1]), av + av0 + av1


def texto_subrayado(texto):
    """1 renglón → la A en MAYÚS, sin B (= `eventual_barra.letra_y_texto`). -> (texto, avisos)."""
    lineas, av = ET.parsear_marcas(texto)
    if ET.hay_b(lineas):
        av.append("B marcada en el subrayado (1 renglón): la B sólo va mezclada en 2+ renglones → A del video en MAYÚS")
    if len(lineas) > 1:
        av.append("subrayado = 1 renglón: «\\n» → espacio")
    return " ".join(w for f in lineas for w, _ in f).upper(), av


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def cap(font):
    return -font.getbbox("H", anchor="ls")[1]


def renglon(size, txt, font, base_y, color):
    """Capa RGBA del renglón centrado en x con la base en `base_y`. -> (capa, tinta [x0,y0,x1,y1], x de la pluma)."""
    bb = font.getbbox(txt, anchor="ls")
    x = int(round(W / 2 - (bb[0] + bb[2]) / 2))
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(im).text((x, base_y), txt, font=font, fill=hexrgb(color) + (255,), anchor="ls")
    return im, [x + bb[0], base_y + bb[1], x + bb[2], base_y + bb[3]], x


def trazo(size, xa, xb, y_top, grosor, p, color):
    """Raya horizontal que se DIBUJA de xa a xb (progreso p, 0 = nada), `grosor` px desde la fila `y_top`: el trazo de
    `iconos_tachados.cruz` (línea + tapas redondas a SS× y LANCZOS)."""
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    if p <= 0:
        return im
    pad = grosor
    x0, y0 = int(math.floor(xa - pad)), int(y_top - pad)
    w, h = int(math.ceil(xb + pad)) - x0, grosor + 2 * pad
    big = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    g, cy = grosor * SS, (y_top - y0 + grosor / 2) * SS
    ax, ex = (xa - x0) * SS, (xa + (xb - xa) * p - x0) * SS
    col = hexrgb(color) + (255,)
    d.line([ax, cy, ex, cy], fill=col, width=int(g))
    for cx in (ax, ex):
        d.ellipse([cx - g / 2, cy - g / 2, cx + g / 2, cy + g / 2], fill=col)
    im.paste(big.resize((w, h), Image.LANCZOS), (x0, y0))
    return im


def con_nube(im, fs, sombra):
    """La nube de los eventuales (`texto_pantalla._nube`) recortada al lienzo (el margen vertical ya la contiene)."""
    if sombra == "no":
        return im
    if str(EDIC) not in sys.path:
        sys.path.append(str(EDIC))
    import texto_pantalla as TP
    big = TP._nube(im, fs)
    m = TP.NUBE_MARGEN
    return big.crop((m, m, m + im.width, m + im.height))


def desplazar(im, dx):
    return im.transform(im.size, Image.AFFINE, (1, 0, -dx, 0, 1, 0))


def glitch(capa, g):
    """Aberración RGB de la ref (33 R7, 1–2 px): fantasma cian a +g y magenta a −g bajo la letra."""
    a = capa.split()[3].point(lambda v: int(v * 0.85))
    out = Image.new("RGBA", capa.size, (0, 0, 0, 0))
    for col, dx in (((0, 235, 255), g), ((255, 0, 200), -g)):
        f = Image.new("RGBA", capa.size, col + (0,))
        f.putalpha(a)
        out.alpha_composite(desplazar(f, dx))
    out.alpha_composite(capa)
    return out


def cabeza(a, t0, t1):
    """(pelo, mentón, de dónde) del tramo: --pelo/--menton > YuNet sobre el a-roll de la pieza > haar sobre --video > nada."""
    if a.pelo is not None or a.menton is not None:
        return a.pelo, a.menton, "--pelo/--menton"
    if t0 is None:
        return None, None, None
    import pelo_aroll as PA
    edit = Path(a.edit) if a.edit else (Path(a.video).parent if a.video and PA.fuente_aroll(Path(a.video).parent) else None)
    if edit is not None:
        from cartel_centro_hueco import menton_tramo
        r = PA.pelo_tramo(edit, t0, t1)
        if r:
            return r["pelo"], menton_tramo(edit, t0, t1), f"YuNet {edit.parent.name}/{edit.name}/{r['fuente']}"
    if a.video:
        if str(EDIC) not in sys.path:
            sys.path.append(str(EDIC))
        import texto_pantalla as TP
        b = TP.banda_cabeza(a.video, t0, t1)
        if b:
            return b[0], b[1], f"haar {Path(a.video).name}"
    return None, None, None


def colocar(a, ink_top, ink_bot, off, t0, t1, avisos):
    """-> (y del lienzo en el cuadro, info). Lado/espacio/centro = los del cartel (zonas); la tinta nunca entra en la cara."""
    if a.y is not None:
        return a.y, {"y_manual": a.y}
    pelo, menton, de = cabeza(a, t0, t1)
    if pelo is None and menton is None:
        avisos.append("cabeza SIN medir (pasá --video/--edit con --desde, o --pelo/--menton): mitad de abajo")
        lado, (z0, z1) = "abajo", (H // 2, H)
    else:
        pelo = 0 if pelo is None else int(pelo)
        lado = Z.lado_cartel(pelo, menton, a.lado)
        z0, z1 = Z.espacio_cartel(lado, pelo, menton)
    y = Z.y_centrado(0, z0, z1, off)
    if lado == "abajo" and menton is not None:
        y = max(y, int(menton) + Z.MARGEN_CARA - ink_top)
    elif lado == "arriba" and pelo is not None and menton is not None:
        y = min(y, pelo - Z.MARGEN_CARA - ink_bot)
    if y + ink_top < 0 or y + ink_bot > H:
        avisos.append(f"la tinta se sale del cuadro ({y + ink_top}→{y + ink_bot}): texto más corto o --lado")
    return y, {"pelo": pelo, "menton": menton, "de": de, "lado": lado, "espacio": [z0, z1]}


def ventana_sub(desde, hasta):
    """La ventana de `editar.ocultar_sub_carteles` para un eventual: [_inicio_oculto(desde), hasta + despues_s]."""
    if str(EDIC) not in sys.path:
        sys.path.append(str(EDIC))
    import editar
    m = editar.MARGEN_OCULTAR_SUB
    ini = editar._inicio_oculto(desde) if m[2] == "cuadro" else round(max(0.0, desde - m[0]), 3)
    return [[ini, round(hasta + m[1], 3)]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modo", choices=("tachado", "subrayado"))
    ap.add_argument("--out", required=True, help=".mov ProRes 4444 (se le agrega .mov si no lo trae); sidecar <out>.json")
    ap.add_argument("--texto", required=True, help="tachado: la línea que se tacha (VERBATIM del guión) · subrayado: el renglón")
    ap.add_argument("--reemplazo", default=None, help="tachado: lo que entra debajo en rojo")
    ap.add_argument("--subrayar", default=None, help="subrayado: palabra(s) seguidas a subrayar (default: todo el texto)")
    ap.add_argument("--desde", type=float, default=None, help="s de la PIEZA donde entra (ocultar_sub, medición, pegado)")
    ap.add_argument("--dur", type=float, default=None, help="s en pantalla (default 4 tachado / 2 subrayado), corte seco")
    ap.add_argument("--video", default=None, help="video donde se mide la cabeza y, con --out-video, donde se pega")
    ap.add_argument("--out-video", default=None)
    ap.add_argument("--edit", default=None, help="carpeta edit/ de la pieza: mide pelo/mentón en su a-roll (YuNet)")
    ap.add_argument("--pelo", type=int, default=None)
    ap.add_argument("--menton", type=int, default=None)
    ap.add_argument("--lado", default="auto", choices=("auto", "arriba", "abajo"))
    ap.add_argument("--y", type=int, default=None, help="tope del lienzo a mano (saltea la medición)")
    ap.add_argument("--fuente", default=None, help="sólo sin A asignada; con A del video se ignora (02-11)")
    ap.add_argument("--eventual-a", default=None, help="(02-11) letra A: n.º, archivo o nombre de fonts/EventualA/ "
                                                        "(default: `eventual_a` de la pieza dueña de --out)")
    ap.add_argument("--color", default="#FFFFFF", help="letra de la línea 1 / del subrayado")
    ap.add_argument("--color-raya", default=None, help=f"default {ROJO} tachado / blanco subrayado")
    ap.add_argument("--color-reemplazo", default=ROJO)
    ap.add_argument("--escala-reemplazo", type=float, default=None, help="mayúscula del reemplazo ÷ la de la línea 1 (1,6)")
    ap.add_argument("--grosor", type=int, default=None, help="px de la raya (default 0,12 × mayúscula tachado / 3 subrayado)")
    ap.add_argument("--glitch", type=int, default=0, help="tachado: px de aberración RGB del reemplazo al entrar (ref 1–2)")
    ap.add_argument("--sombra", default="nube", choices=("nube", "no"))
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()

    out = Path(a.out if a.out.lower().endswith(".mov") else a.out + ".mov")
    if out.exists() and not a.forzar:
        sys.exit(f"ERROR: {out} ya existe (--forzar)")
    if a.modo == "tachado" and not a.reemplazo:
        sys.exit("ERROR: tachado sin --reemplazo")
    if a.out_video and not (a.video and a.desde is not None):
        sys.exit("ERROR: --out-video pide --video y --desde")
    out.parent.mkdir(parents=True, exist_ok=True)
    c, curvas_de = curvas(a.modo, a.fps)
    dur = a.dur if a.dur is not None else c["dur_s"]
    n = int(round(dur * a.fps))
    t0 = a.desde
    t1 = round(t0 + dur, 3) if t0 is not None else None
    e, ttf_a, origen, avisos = letra_a(a.eventual_a, a.fuente, out)
    pct, capmax = TE.ANCHO_PCT_CARTEL, TE.CAP_MAX_CARTEL
    kf = c["fade_cuadros"]
    alfa_fade = lambda k: min(1.0, (k + 1) / (kf + 1))    # cuadro 0 ya visible; lleno en el cuadro `kf`
    ab = None
    if e:
        ab = {"a": e["archivo"], "a_n": e["n"], "a_nombre": e["nombre"], "origen": origen, "b": None, "renglones": 1}

    if a.modo == "tachado":
        t1x, t2x, en_b, av = textos_tachado(a.texto, a.reemplazo)
        avisos += av
        ttf1 = str(ET.ruta(ET.ARCH_B)) if en_b else ttf_a
        k = a.escala_reemplazo or c["escala_reemplazo"]
        cr1, cr2 = TE.cap_ratio(ttf1), TE.cap_ratio(ttf_a)
        fs1max = TE.fs_cartel([t1x], ttf1, ancho_pct=pct, cap_max=capmax / k)
        fs2max = TE.fs_cartel([t2x], ttf_a, ancho_pct=pct, cap_max=capmax)
        c1 = min(fs1max * cr1, fs2max * cr2 / k)
        fs1, fs2 = max(8, int(round(c1 / cr1))), max(8, int(round(k * c1 / cr2)))
        f1, f2 = ImageFont.truetype(ttf1, fs1), ImageFont.truetype(ttf_a, fs2)
        cap1, cap2 = cap(f1), cap(f2)
        for f_, fs_, nom in ((ttf1, fs1, "línea 1"), (ttf_a, fs2, "reemplazo")):
            mn = TE.fs_minimo_tipografia(f_)
            if mn and fs_ < mn:
                avisos.append(f"{nom} con letra {fs_} < mínimo {mn} de esa tipografía: reescribir más corto")
        if ab:
            ab.update(renglones=2, b=ET.ARCH_B if en_b else None)
        bb1, bb2 = f1.getbbox(t1x, anchor="ls"), f2.getbbox(t2x, anchor="ls")
        mv = int(round(nube_margen_fs() * max(fs1, fs2))) + 4 if a.sombra == "nube" else 8
        b1 = mv - bb1[1]
        b2 = int(round(b1 + bb1[3] + GAP_RENGLON * cap2 - bb2[1]))
        Hc = b2 + bb2[3] + mv
        size = (W, Hc)
        L1, tin1, _ = renglon(size, t1x, f1, b1, a.color)
        R, tin2, _ = renglon(size, t2x, f2, b2, a.color_reemplazo)
        grosor = a.grosor or max(6, int(round(c["raya_grosor_cap"] * cap1)))
        medio = cap1 / 2 if t1x == t1x.upper() else -f1.getbbox("x", anchor="ls")[1] / 2
        r_top = int(round(b1 - medio - grosor / 2))
        ext = max(6, int(round(0.08 * cap1)))
        xa, xb = tin1[0] - ext, tin1[2] + ext
        color_raya = a.color_raya or ROJO
        kr, nr = c["raya_retardo_cuadros"], max(1, c["raya_cuadros"])
        k_rep = kr + nr + c["reemplazo_retardo_cuadros"]
        off = (b1 - cap1 + b2) / 2.0
        ink_top, ink_bot = min(tin1[1], r_top), tin2[3]
        N = {}

        def capas(k):
            p = ease((k - kr) / nr) if k > kr else 0.0
            rep = k >= k_rep
            g = (a.glitch if (k - k_rep) % 2 == 0 else -a.glitch) if (a.glitch and rep and k - k_rep < c["glitch_cuadros"]) else 0
            return round(p, 4), rep, g

        def cuadro(k):
            p, rep, g = capas(k)
            if (p, rep, g) not in N:
                if "L1" not in N:
                    N["L1"] = con_nube(L1, fs1, a.sombra)
                S = trazo(size, xa, xb, r_top, grosor, p, color_raya)
                fr = N["L1"].copy()
                if p > 0:
                    fr.alpha_composite(con_nube(S, fs1, a.sombra))
                if rep:
                    if "RN" not in N:
                        N["RN"] = con_nube(R, fs2, a.sombra)
                    fr.alpha_composite(N["RN"])
                fr.alpha_composite(L1)           # letras encima de TODAS las nubes (la del reemplazo no ensucia la línea 1)
                if p > 0:
                    fr.alpha_composite(S)
                if rep:
                    fr.alpha_composite(glitch(R, g) if g else R)
                N[(p, rep, g)] = fr
            fr = N[(p, rep, g)]
            al = alfa_fade(k)
            if al < 1.0:
                fr = fr.copy()
                fr.putalpha(fr.split()[3].point(lambda v: int(round(v * al))))
            return fr

        info_modo = {"texto": t1x, "reemplazo": t2x, "px": fs1, "px_reemplazo": fs2, "cap_texto": cap1, "cap_reemplazo": cap2,
                     "escala_reemplazo": round(cap2 / cap1, 3), "fuente_texto": Path(ttf1).name,
                     "color_reemplazo": a.color_reemplazo, "reemplazo_cuadro": k_rep, "glitch": a.glitch}
        tintas = {"tinta_texto": tin1, "tinta_reemplazo": tin2}
        raya = {"cuadro": kr, "cuadros": nr, "y": r_top, "grosor": grosor, "x": [xa, xb], "color": color_raya}
        pedido = {"tachado": [{"texto": a.texto, "reemplazo": a.reemplazo, "t0": t0, "t1": t1}]}
    else:
        tx, av = texto_subrayado(a.texto)
        avisos += av
        fs = TE.fs_cartel([tx], ttf_a, ancho_pct=pct, cap_max=capmax)
        mn = TE.fs_minimo_tipografia(ttf_a)
        if mn and fs < mn:
            avisos.append(f"letra {fs} < mínimo {mn} de esa tipografía: reescribir más corto")
        f = ImageFont.truetype(ttf_a, fs)
        capx = cap(f)
        bb = f.getbbox(tx, anchor="ls")
        mv = int(round(nube_margen_fs() * fs)) + 4 if a.sombra == "nube" else 8
        b1 = mv - bb[1]
        grosor = a.grosor or c["grosor_px"]
        u_top = int(round(b1 + max(4, GAP_SUBRAYADO * capx)))
        Hc = max(b1 + bb[3], u_top + grosor) + mv
        size = (W, Hc)
        T, tin, xpen = renglon(size, tx, f, b1, a.color)
        pal = tx.split()
        norm = lambda w: w.strip(".,;:¿?¡!\"«»()…*").casefold()
        objetivo = [norm(w) for w in (a.subrayar or tx).split()]
        i0 = next((i for i in range(len(pal) - len(objetivo) + 1) if [norm(w) for w in pal[i:i + len(objetivo)]] == objetivo),
                  None)
        if i0 is None:
            sys.exit(f"ERROR: --subrayar «{a.subrayar}» no está en «{tx}»")
        pre = " ".join(pal[:i0]) + (" " if i0 else "")
        x_i = xpen + f.getlength(pre)
        frag = " ".join(pal[i0:i0 + len(objetivo)])
        bw = f.getbbox(frag, anchor="ls")
        xa, xb = int(round(x_i + bw[0])), int(round(x_i + bw[2]))
        tinp = [xa, b1 + bw[1], xb, b1 + bw[3]]
        color_raya = a.color_raya or "#FFFFFF"
        ks, nr = c["raya_retardo_cuadros"], max(1, c["raya_cuadros"])
        off = b1 - capx / 2.0
        ink_top, ink_bot = tin[1], max(tin[3], u_top + grosor)
        N = {}

        def cuadro(k):
            p = round(ease((k - ks) / nr), 4) if k > ks else 0.0
            if p not in N:
                if "T" not in N:
                    N["T"] = con_nube(T, fs, a.sombra)
                U = trazo(size, xa, xb, u_top, grosor, p, color_raya)
                fr = N["T"].copy()
                if p > 0:
                    fr.alpha_composite(con_nube(U, fs, a.sombra))
                    fr.alpha_composite(T)
                    fr.alpha_composite(U)
                N[p] = fr
            fr = N[p]
            al = alfa_fade(k)
            if al < 1.0:
                fr = fr.copy()
                fr.putalpha(fr.split()[3].point(lambda v: int(round(v * al))))
            return fr

        info_modo = {"texto": tx, "subrayar": frag, "px": fs, "cap_texto": capx}
        tintas = {"tinta_texto": tin, "tinta_palabra": tinp}
        raya = {"cuadro": ks, "cuadros": nr, "y": u_top, "grosor": grosor, "x": [xa, xb], "color": color_raya}
        pedido = {"subrayado": [{"texto": a.texto, "palabra": a.subrayar or a.texto, "t0": t0, "t1": t1}]}

    y, pos = colocar(a, ink_top, ink_bot, off, t0, t1, avisos)
    # el lienzo se recorta al cuadro (nada en y < 0 ni > 1920): pegar siempre con y ≥ 0
    c0, c1 = max(0, -y), min(Hc, H - y)
    y_pegar = y + c0
    sh = lambda bx: [bx[0], bx[1] - c0, bx[2], bx[3] - c0]
    frames = (cuadro(k).crop((0, c0, W, c1)) for k in range(n))
    escribir_mov(frames, (W, c1 - c0), a.fps, out)

    if ab:
        ab["avisos"] = list(avisos)
        print(f"   TEXTO DINÁMICO (02-11): A = {ab['a_n']:02d} {ab['a_nombre']} ({ab['origen']})"
              + (" · línea 1 en la B" if ab.get("b") else " · MAYÚS"))
    for x in avisos:
        print(f"   ⚠ {x}")
    oc = ventana_sub(t0, t1) if t0 is not None else None
    rel = lambda p: str(p).replace("\\", "/")
    info = {"script": "marca_texto.py", "modo": a.modo, **info_modo, **{k_: sh(v) for k_, v in tintas.items()},
            "raya": {**raya, "y": raya["y"] - c0}, "fade_cuadros": kf, "curvas": c, "curvas_de": curvas_de,
            "color": a.color, "sombra": a.sombra, "cuadros": n, "fps": a.fps, "dur_s": dur, "lienzo": [W, c1 - c0],
            "pegar": {"x": 0, "y": y_pegar}, "posicion": pos, "fuente": Path(ttf_a).name,
            **({"tipografia_ab": ab} if ab else {}), "avisos": avisos, "desde": t0, "hasta": t1,
            "ocultar_sub": oc,
            "aplicar": {
                "overlay_alfa": f"python -P scripts/componer/overlay_alfa.py {rel(out)} --video IN --out-video OUT "
                                f"--t0 {t0 if t0 is not None else 'T0'} --hasta {t1 if t1 is not None else 'T1'} --x 0 --y {y_pegar}",
                "post_fx": {"paso": "overlay_card", "imagen": rel(out), "desde": t0, "hasta": t1, "x": 0, "y": y_pegar},
                "edicion_json": {**pedido, "ocultar_sub": oc},
                "nota": "TEXTO DINÁMICO: reemplaza al sub → `ocultar_sub` a _edicion.json[adN] (editar.py lo suma a job.json)"}}
    Path(str(out) + ".json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK -> {out} · {a.modo} · {n} cuadros · lienzo {W}x{c1 - c0} · pegar y={y_pegar} ({pos.get('lado', 'manual')}"
          f"{'' if not pos.get('de') else ', ' + pos['de']})" + (f" · ocultar_sub {oc}" if oc else ""))
    if a.out_video:
        cmd = [sys.executable, "-P", str(EDIC / "scripts" / "componer" / "overlay_alfa.py"), str(out), "--video", a.video,
               "--out-video", a.out_video, "--t0", f"{t0}", "--hasta", f"{t1}", "--x", "0", "--y", str(y_pegar)]
        if a.forzar:
            cmd.append("--forzar")
        r = subprocess.run(cmd)
        if r.returncode:
            sys.exit(f"ERROR: overlay_alfa rc {r.returncode}")


def nube_margen_fs():
    """Margen de la nube (× fs) = `texto_pantalla.NUBE_MARGEN_FS` (sin importar texto_pantalla si no hace falta)."""
    if str(EDIC) not in sys.path:
        sys.path.append(str(EDIC))
    import texto_pantalla as TP
    return TP.NUBE_MARGEN_FS


if __name__ == "__main__":
    main()
