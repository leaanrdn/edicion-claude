# -*- coding: utf-8 -*-
"""chip_pildora.py — CHIP / PÍLDORA que entra EN la palabra que lo justifica (XCEPTION 17-11, P3 STICKERS-CHIPS: C05 ubicación ·
promo · sonido · @marca + verificado; C06 `--tipo lower_third`; I08 tarjeta `follow`). Misma regla 17-11 que emoji_sticker.py:
cada chip lleva `por` = palabras TEXTUALES del guión (no está → ERROR con parecidas · repetida → «texto#n»); `--sugerir` sólo
imprime; dos elementos a < 2 s → AVISO anti-spam. El chip ES una píldora por diseño de la referencia (no es una caja de texto); el
lower_third va SIN caja (letras serif amarillas + sombra suave).

    python -P scripts/componer/chip_pildora.py <edit/> [--chip TIPO "TEXTO" "PALABRAS[#n]"]... [--pos auto|…|x,y] [--dura …]
        [--entrada crece|baja|pop|resorte|sube|seco] [--retraso 0] [--video <edit>/final.mp4] [--sin-medir] [--probar] [--sugerir]
    python -P scripts/componer/chip_pildora.py <edit/> --tipo lower_third --texto "Nombre real" [--texto2 "Cargo real"]
        --fuente "de dónde sale (marcas/…, guión del cliente)" --por "PALABRAS"
    python -P scripts/componer/chip_pildora.py <edit/> --tipo marca --texto "@handle" --verificado --por "Mentra" --dura fin
    python -P scripts/componer/chip_pildora.py <edit/> --aplicar --video IN.mp4 --out-video OUT.mp4     (= emoji_sticker --aplicar)

Sin --chip/--tipo lee `_edicion.json[adN].chips`: [{"tipo", "texto", "texto2"?, "por", "n"?, "pos"?, "dura"?, "entrada"?,
"retraso"?, "fuente"? (lower_third: OBLIGATORIA, dato real), "verificado"?, "boton"? (follow), "imagen"? (follow: avatar/logo)}].
TIPOS (medidas en `scripts/comun/decisiones/stickers.json` › chips, con su `medido`):
  promo        naranja #FF8C00, blanco Poppins Bold, ancho 62 % (crece con el texto hasta 90 %), alto 3,7 %, y 78 %, crece 25→100 %
               en 6 cuadros (chip_crece), 4 s
  ubicacion    blanca radio máx, pin violeta, Inter #333, alto 3,2 %, centro (70 %, 15 %), baja con blur 6 cuadros (chip_baja), 1,6 s,
               sale en fade 7 cuadros
  marca        negra 70 %, blanco, y 89,5 %, + tilde azul con `verificado` · sonido: gris .85 radio 14 px + nota, y 66 % (NO crece
               mientras se escribe) · lower_third: serif #F5CF3C (68 %, 23 %), ≤ 50 % de ancho, 1,5 s, seco · follow: tarjeta blanca
               66 %, y 61 %, radio 20 px, botón azul «Seguir»
Todo lo demás (anclas, tiempos, medir cara/PRODUCTO/texto, ubicar, render ProRes 4444, fusión de edit/stickers.json, post_fx
`overlay_card`) es el de emoji_sticker.py (`correr`), que esta herramienta importa: forma copiada de emoji_sticker.py / card_redonda.py.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
if str(AQUI) not in sys.path:
    sys.path.insert(0, str(AQUI))
import emoji_sticker as ES  # noqa: E402

POR = "chip_pildora"
CH = ES.CFG["chips"]
W, H, REPO, ErrorAncla = ES.W, ES.H, ES.REPO, ES.ErrorAncla
SS = 4                      # se dibuja a 4× y se achica premultiplicado (bordes y letras sin escalón)


def rgba(hexs):
    h = str(hexs).lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16) if len(h) == 8 else 255)


def fuente(ruta, cap_px):
    """La fuente a SS× con la MAYÚSCULA de `cap_px` px (medida con la «H» de esa misma fuente)."""
    f = ImageFont.truetype(str(REPO / ruta), 400)
    cap400 = -f.getbbox("H", anchor="ls")[1]
    return ImageFont.truetype(str(REPO / ruta), max(4, int(round(cap_px * 400.0 / cap400 * SS))))


def ancho_txt(f, txt):
    return f.getlength(txt) / SS


def final(img4, w, h):
    return img4.convert("RGBa").resize((int(w), int(h)), Image.LANCZOS).convert("RGBA")


def pildora(w, h, radio, fondo):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    r = h * SS / 2.0 if radio == "max" else float(radio) * SS
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], radius=r, fill=rgba(fondo))
    return im


def texto_en(im, xy, txt, f, color, anchor="ls"):
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).text(xy, txt, font=f, fill=rgba(color), anchor=anchor)
    im.alpha_composite(capa)


def icono_pin(im, cx, cy, h, color):
    d = ImageDraw.Draw(im)
    r = 0.24 * h
    yc = cy - 0.10 * h
    d.polygon([(cx - r * 0.92, yc + r * 0.38), (cx + r * 0.92, yc + r * 0.38), (cx, cy + 0.33 * h)], fill=rgba(color))
    d.ellipse([cx - r, yc - r, cx + r, yc + r], fill=rgba(color))
    ri = r * 0.42
    d.ellipse([cx - ri, yc - ri, cx + ri, yc + ri], fill=(255, 255, 255, 255))


def icono_nota(im, cx, cy, h, color):
    d = ImageDraw.Draw(im)
    c = rgba(color)
    hx, hy, rw, rh = cx - 0.06 * h, cy + 0.17 * h, 0.12 * h, 0.085 * h
    d.ellipse([hx - rw, hy - rh, hx + rw, hy + rh], fill=c)
    sx = hx + rw - 0.035 * h
    d.rectangle([sx, cy - 0.27 * h, sx + 0.045 * h, hy], fill=c)
    d.polygon([(sx, cy - 0.27 * h), (sx + 0.20 * h, cy - 0.12 * h), (sx + 0.20 * h, cy - 0.04 * h), (sx + 0.045 * h, cy - 0.15 * h)], fill=c)


def icono_verificado(im, cx, cy, diam, color):
    d = ImageDraw.Draw(im)
    r = diam / 2.0
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba(color))
    d.line([(cx - 0.42 * r, cy + 0.02 * r), (cx - 0.10 * r, cy + 0.34 * r), (cx + 0.45 * r, cy - 0.30 * r)], fill=(255, 255, 255, 255),
           width=max(1, int(round(0.22 * r))), joint="curve")


# ---------------------------------------------------------------- un cuerpo por tipo (RGBA justo, en reposo, px de 1080)
def chip_texto(el, c, icono=None):
    """promo · ubicacion · marca · sonido: píldora [icono] texto [verificado]."""
    h = int(round(c["alto_pct"] / 100.0 * H))
    cap = c["cap_rel"] * h
    f = fuente(c["fuente"], cap)
    txt = el["texto"].upper() if c.get("mayus") else el["texto"]
    tw = ancho_txt(f, txt)
    pad = 0.6 * h if el["tipo"] == "promo" else 0.45 * h
    ic = 0.5 * h if icono else 0.0
    gap = 0.18 * h if icono else 0.0
    ver = 1.15 * cap if el.get("verificado") else 0.0
    gv = 0.25 * cap if ver else 0.0
    w = int(round(pad + ic + gap + tw + gv + ver + pad))
    if c.get("ancho_pct"):
        w = max(w, int(round(c["ancho_pct"] / 100.0 * W)))
    tope = c.get("ancho_max_pct", 90) / 100.0 * W
    if w > tope:
        raise ErrorAncla(f"{el['tipo']}: «{txt}» no entra ({w} px > {tope:.0f} px = {c.get('ancho_max_pct', 90)} % del ancho): acortalo")
    im = pildora(w, h, c["radio"], c["fondo"])
    x = (w - (ic + gap + tw + gv + ver)) / 2.0 if c.get("ancho_pct") else pad
    base = (h + cap) / 2.0
    if icono:
        icono(im, (x + ic / 2.0) * SS, h / 2.0 * SS, h * SS, c.get("icono_color", c["color"]))
    texto_en(im, ((x + ic + gap) * SS, base * SS), txt, f, c["color"])
    if ver:
        icono_verificado(im, (x + ic + gap + tw + gv + ver / 2.0) * SS, (base - cap / 2.0) * SS, ver * SS, c["verificado_color"])
    return final(im, w, h), []


def lower_third(el, c):
    cap1 = c["cap_pct"] / 100.0 * H
    cap2 = c["rel2"] * cap1
    f1, f2 = fuente(c["fuente"], cap1), fuente(c["fuente2"], cap2)
    t1, t2 = el["texto"], str(el.get("texto2") or "")
    tw = max(ancho_txt(f1, t1), ancho_txt(f2, t2) if t2 else 0)
    tope = c["ancho_max_pct"] / 100.0 * W
    if tw > tope:
        raise ErrorAncla(f"lower_third: «{t1}» / «{t2}» mide {tw:.0f} px > {tope:.0f} px ({c['ancho_max_pct']} %): acortalo")
    m = cap1                                           # margen para descendentes/acentos; después se recorta a la tinta
    alto = cap1 + (c["interlineado"] * cap1 + cap2 if t2 else 0) + 2 * m
    im = Image.new("RGBA", (int((tw + 2 * m) * SS), int(alto * SS)), (0, 0, 0, 0))
    b1 = m + cap1
    texto_en(im, (m * SS, b1 * SS), t1, f1, c["color"])
    if t2:
        texto_en(im, (m * SS, (b1 + c["interlineado"] * cap1 + cap2) * SS), t2, f2, c.get("color2", c["color"]))
    bb = im.getchannel("A").getbbox()
    x0, y0 = bb[0] // SS * SS, bb[1] // SS * SS
    x1, y1 = -(-bb[2] // SS) * SS, -(-bb[3] // SS) * SS
    im = im.crop((x0, y0, x1, y1))
    return final(im, im.width // SS, im.height // SS), []


def follow(el, c):
    w, h = int(round(c["ancho_pct"] / 100.0 * W)), int(round(c["alto_pct"] / 100.0 * H))
    im = pildora(w, h, c["radio"], c["fondo"])
    pad, av = 0.18 * h, 0.62 * h
    d = ImageDraw.Draw(im)
    ax, ay = pad, (h - av) / 2.0
    if el.get("imagen"):
        a = Image.open(str(el["imagen"])).convert("RGBA").resize((int(av * SS), int(av * SS)), Image.LANCZOS)
        mk = Image.new("L", a.size, 0)
        ImageDraw.Draw(mk).ellipse([0, 0, a.width - 1, a.height - 1], fill=255)
        a.putalpha(Image.fromarray(np.minimum(np.asarray(a.getchannel("A")), np.asarray(mk))))
        im.alpha_composite(a, (int(ax * SS), int(ay * SS)))
    else:
        d.ellipse([ax * SS, ay * SS, (ax + av) * SS, (ay + av) * SS], fill=(224, 224, 224, 255))
    cap = 0.17 * h
    f = fuente(c["fuente"], cap)
    bt = str(el.get("boton") or c["boton_texto"])
    fb = fuente(c["fuente"], 0.14 * h)
    bw, bh = ancho_txt(fb, bt) + 0.5 * h, 0.42 * h
    bx = w - pad - bw
    d.rounded_rectangle([bx * SS, (h - bh) / 2.0 * SS, (w - pad) * SS, (h + bh) / 2.0 * SS], radius=0.12 * h * SS, fill=rgba(c["boton"]))
    texto_en(im, ((bx + bw / 2.0) * SS, (h + 0.14 * h) / 2.0 * SS), bt, fb, "#FFFFFF", anchor="ms")
    tx = ax + av + 0.16 * h
    tw = ancho_txt(f, el["texto"])
    ver = 1.15 * cap if el.get("verificado") else 0.0
    if tx + tw + (0.25 * cap + ver if ver else 0) > bx - 0.1 * h:
        raise ErrorAncla(f"follow: «{el['texto']}» no entra al lado del botón: acortalo")
    texto_en(im, (tx * SS, (h + cap) / 2.0 * SS), el["texto"], f, c["color"])
    if ver:
        icono_verificado(im, (tx + tw + 0.25 * cap + ver / 2.0) * SS, h / 2.0 * SS, ver * SS, c["verificado_color"])
    return final(im, w, h), []


def armar(el):
    c = CH[el["tipo"]]
    if el["tipo"] == "lower_third":
        return lower_third(el, c)
    if el["tipo"] == "follow":
        return follow(el, c)
    return chip_texto(el, c, {"pin": icono_pin, "nota": icono_nota}.get(c.get("icono")))


# ---------------------------------------------------------------- pedidos
def chips_de(a, ed):
    if a.chip or a.tipo:
        crudas = [{"tipo": t, "texto": x, "por": p} for t, x, p in (a.chip or [])]
        if a.tipo:
            crudas.append({"tipo": a.tipo, "texto": a.texto, "texto2": a.texto2, "por": a.por, "fuente": a.fuente,
                           "verificado": a.verificado, "boton": a.boton, "imagen": a.imagen})
        for c in crudas:
            c.update({k: v for k, v in (("pos", a.pos), ("entrada", a.entrada), ("dura", a.dura), ("retraso", a.retraso)) if v is not None})
    else:
        crudas = ed.get("chips") or []
        if isinstance(crudas, dict):
            crudas = [crudas]
    out = []
    for k, c in enumerate(crudas):
        c = dict(c) if isinstance(c, dict) else {}
        tipo = c.get("tipo")
        if tipo not in CH:
            raise ErrorAncla(f"chip {k + 1}: tipo {tipo!r} ({' | '.join(CH)})")
        cf = CH[tipo]
        por, n = ES.partir_por(c.get("por"), c.get("n"))
        if not por:
            raise ErrorAncla(f"chip {k + 1} ({tipo}): sin `por` (cada chip lleva las palabras que lo justifican; sin palabra = sin chip)")
        texto = str(c.get("texto") or "").strip()
        if not texto:
            raise ErrorAncla(f"«{por}» {tipo}: falta `texto`" + (" (el nombre REAL del especialista)" if tipo == "lower_third" else ""))
        if cf.get("requiere_fuente") and not str(c.get("fuente") or "").strip():
            raise ErrorAncla(f"«{por}» {tipo}: falta `fuente` (de dónde sale la credencial: /marcas, guión del cliente, ficha del "
                             "especialista) — dato real, nunca inventado")
        try:
            retraso = float(c.get("retraso") or 0.0)
        except (TypeError, ValueError):
            raise ErrorAncla(f"«{por}»: retraso {c.get('retraso')!r} no es un número")
        if not 0 <= retraso <= ES.CFG["sticker"]["retraso_max"] + ES.EPS:
            raise ErrorAncla(f"«{por}»: retraso {retraso:g} s fuera de 0-{ES.CFG['sticker']['retraso_max']:g} s")
        pos = str(c.get("pos") or "auto")
        auto = list(cf["auto"])
        for p in ([pos] if pos != "auto" else []) + auto:
            ES.centro_de(p)
        datos = {"tipo": tipo, "texto": texto, **{x: c[x] for x in ("texto2", "fuente", "verificado", "boton", "imagen") if c.get(x)}}
        out.append({"por": por, "n": n, "tipo": tipo, "texto": texto, "texto2": c.get("texto2"), "verificado": bool(c.get("verificado")),
                    "boton": c.get("boton"), "imagen": c.get("imagen"), "retraso": retraso, "pos": pos, "auto": auto,
                    "entrada": ES.tipo_entrada(c.get("entrada", cf["entrada"]), "chip"),
                    "dura": ES.validar_dura(c.get("dura", cf.get("dura", "efimero")), por), "dura_s": float(cf["dura_s"]),
                    "salida_fade": int(cf.get("salida_fade") or 0), "sombra": cf.get("sombra"), "slug": f"chip-{tipo}", "datos": datos})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ES.comunes(ap)
    ap.add_argument("--chip", nargs=3, action="append", metavar=("TIPO", "TEXTO", "POR"),
                    help=f"{' | '.join(CH)} + texto + palabras TEXTUALES del guión («texto#n»); repetible")
    ap.add_argument("--tipo", choices=list(CH), help="un chip con más campos (lower_third: --texto2 --fuente; marca: --verificado)")
    ap.add_argument("--texto")
    ap.add_argument("--texto2", help="lower_third: 2.º renglón (cargo real)")
    ap.add_argument("--por", help="palabras TEXTUALES del guión del --tipo («texto#n»)")
    ap.add_argument("--fuente", help="lower_third: de dónde sale el dato (obligatorio: dato real)")
    ap.add_argument("--verificado", action="store_true", help="marca/follow: tilde azul")
    ap.add_argument("--boton", help="follow: texto del botón (default «Seguir»)")
    ap.add_argument("--imagen", help="follow: avatar/logo (PNG/JPG)")
    a = ap.parse_args()
    try:
        P = ES.cargar(a.edit, a.out)
    except ErrorAncla as e:
        print(f"!! {e}")
        return 2
    if a.aplicar:
        return ES.aplicar(P, a)
    if a.sugerir:
        ES.sugerir(P["words"], ES.CFG["sugerir"]["chips"], "chip", "chips")
        return 0
    try:
        elems = chips_de(a, P["ed"])
    except ErrorAncla as e:
        print(f"!! ERROR {e}")
        return 2
    if not elems:
        propios = [e for e in ES.leer_plan(P["OUT"]) if e.get("_por") == POR]
        print(f"   sin anclas (ni --chip/--tipo ni _edicion.json[{P['E'].parent.name}].chips) = sin chip: no escribo nada"
              + (f" (⚠ quedan {len(propios)} de antes en stickers.json)" if propios else ""))
        return 0
    if (a.chip or a.tipo) and P["ed"].get("chips"):
        print(f"   (--chip/--tipo pisa a _edicion.json[{P['E'].parent.name}].chips)")
    return ES.correr(P, elems, POR, armar, a, "chip")


if __name__ == "__main__":
    sys.exit(main())
