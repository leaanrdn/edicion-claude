# -*- coding: utf-8 -*-
"""hoja_espacios_todos.py — VERIFICAR A OJO el matching de ESPACIOS: TODOS los planos de una ref, en orden, cada uno
con el color y la sigla de su espacio.

Leandro 07-11: «para verificar la identificación/matching correcta de espacios/escenografías, dame una muestra con
todos los planos y señalá cuáles son del mismo espacio (el espacio no es estrictamente el mismo plano: puede haber un
plano general y luego un plano a una sola persona u objeto)».

    python scripts/verificar/hoja_espacios_todos.py <Downloads/X> <ref> [--por-fila 8] [--filas 6] [--sin-muestra]
    python scripts/verificar/hoja_espacios_todos.py <Downloads/X> <ref> --por-espacio [--por-fila 8]
      → UNA imagen por espacio con sus planos uno al lado del otro (Leandro 07-11: «una imagen por planos con mismo
        espacio, uno al lado del otro»): `Downloads/MUESTRA-POR-ESPACIO/<ref>/E01_<lugar>_<n>pl.jpg` + `<ref>-POR-ESPACIO.pdf` (una página por espacio); los «únicos»
        y «sin lugar» no salen (no comparten lugar con nadie).

Lee `<X>/_referencias/_analisis/<ref>_PLANOS.json` (+ cuadros de `_planos/`, los de `planos_a_cuadros.py`):
  · mismo COLOR y misma sigla «E3» = el detector dice MISMO LUGAR (aunque cambie el encuadre: general / persona / objeto)
  · borde gris «único»     = lugar que no se repite en la ref
  · borde oscuro «sin lugar» = placa / 3D anatómico (no se compara; `espacios_sin_lugar` del _PLANOS.json — 07-11:
    una escena ANIMADA con lugar sí se compara y lleva su color)
  · «?» en el rótulo = habla dudosa; al pie, los pares DUDOSOS de espacio («¿mismo lugar? P17~P23»)
Arriba de cada hoja, la leyenda de los espacios que aparecen en ella (≈ lugar tentativo · cuántos planos).
Sale `_planos/<ref>_ESPACIOS-TODOS-NN.jpg` y una copia `Downloads/MUESTRA-<ref>_ESPACIOS-TODOS-NN.jpg`. 0 tokens.
"""
import colorsys
import json
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
SIN_LUGAR = {"placa", "render_3d", "ilustracion_2d"}   # sólo si el _PLANOS.json es viejo (sin `espacios_sin_lugar`)
SIGLA = {"habla_a_camara": "HC", "habla_sin_mirar": "HP", "mira_sin_hablar": "MC"}
CW, CH, BORDE, GAP = 180, 320, 8, 10


def fuente(n):
    for f in ("arialbd.ttf", "C:/Windows/Fonts/arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, n)
        except OSError:
            continue
    return ImageFont.load_default()


def colores(ids):
    """Un color por espacio, repartidos en la rueda (alterna saturación/brillo para que vecinos no se parezcan)."""
    n = max(len(ids), 1)
    out = {}
    for i, e in enumerate(ids):
        h = (i * 0.618034) % 1.0
        s, v = (0.9, 1.0) if i % 2 == 0 else (0.65, 0.85)
        r, g, b = colorsys.hsv_to_rgb(h, s, v)
        out[e] = (int(r * 255), int(g * 255), int(b * 255))
    return out if n else {}


def texto_sobre(c):
    return "black" if (0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]) > 150 else "white"


def chip(dr, x, y, txt, color, f):
    w = int(dr.textlength(txt, font=f)) + 16
    dr.rounded_rectangle([x, y, x + w, y + 34], radius=6, fill=color)
    dr.text((x + 8, y + 5), txt, fill=texto_sobre(color), font=f)
    return w


def rep_txt(p):
    """07-11 noche: « · =P8 esp» si el plano REUSA el clip de otro (espejado), « · MOSAICO» si es un 2×2 de otros."""
    m = p.get("mismo_clip")
    if m:
        return f" · =P{m['de']}{' esp' if m.get('espejo') else ''}"
    return " · MOSAICO" if p.get("mosaico_de") else ""


def hojas(an, ref, por_fila=8, filas=6):
    d = json.loads((an / f"{ref}_PLANOS.json").read_text(encoding="utf-8"))
    planos, esp = d["planos"], d.get("espacios") or []
    info = {e["id"]: e for e in esp}
    col = colores([e["id"] for e in esp])
    dud = d.get("espacios_dudosos") or []
    fuera = set(d["espacios_sin_lugar"]) if "espacios_sin_lugar" in d else None
    f_rot, f_t, f_ley, f_tit = fuente(26), fuente(18), fuente(20), fuente(30)
    W = GAP + por_fila * (CW + 2 * BORDE + GAP)
    por_hoja = por_fila * filas
    salida = []
    for h0 in range(0, len(planos), por_hoja):
        grupo = planos[h0:h0 + por_hoja]
        en_hoja = [e for e in dict.fromkeys(p.get("espacio") for p in grupo) if e]
        # leyenda: chips que se acomodan en renglones
        tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
        x, y_ley = GAP, 56
        for e in en_hoja:
            txt = f"{e} {(info[e].get('lugar_tentativo') or '').strip()} · {len(info[e]['planos'])} pl"
            w = int(tmp.textlength(txt, font=f_ley)) + 16
            if x + w > W - GAP:
                x, y_ley = GAP, y_ley + 42
            x += w + 8
        cab = y_ley + 42 + 46
        ultima = h0 + por_hoja >= len(planos)
        pie = 40 + 30 * ((min(len(dud), 18) + 5) // 6) if ultima and dud else 0
        n_filas = (len(grupo) + por_fila - 1) // por_fila
        H = cab + n_filas * (CH + 2 * BORDE + 34 + GAP) + pie
        hoja = Image.new("RGB", (W, H), (18, 18, 18))
        dr = ImageDraw.Draw(hoja)
        dr.text((GAP, 12), f"{ref} · planos {grupo[0]['plano']}-{grupo[-1]['plano']} de {len(planos)} · {len(esp)} espacios"
                f" — MISMO COLOR + MISMA SIGLA = MISMO LUGAR (aunque cambie el encuadre)", fill="white", font=f_tit)
        x, y = GAP, 56
        for e in en_hoja:
            txt = f"{e} {(info[e].get('lugar_tentativo') or '').strip()} · {len(info[e]['planos'])} pl"
            w = int(dr.textlength(txt, font=f_ley)) + 16
            if x + w > W - GAP:
                x, y = GAP, y + 42
            x += chip(dr, x, y, txt, col[e], f_ley) + 8
        y = y + 42
        x = GAP
        x += chip(dr, x, y, "gris = único (no se repite)", (158, 158, 158), f_ley) + 8
        chip(dr, x, y, "oscuro = sin lugar (placa / 3D anatómico)", (60, 60, 60), f_ley)
        for i, p in enumerate(grupo):
            fx, fy = i % por_fila, i // por_fila
            x0 = GAP + fx * (CW + 2 * BORDE + GAP)
            y0 = cab + fy * (CH + 2 * BORDE + 34 + GAP)
            e = p.get("espacio")
            sin_lugar = (p["plano"] in fuera) if fuera is not None else (
                p.get("tipo_imagen") in SIN_LUGAR or p.get("quien") == "placa")
            c = col[e] if e else ((60, 60, 60) if sin_lugar else (158, 158, 158))
            dr.rectangle([x0, y0 + 34, x0 + CW + 2 * BORDE - 1, y0 + 34 + CH + 2 * BORDE - 1], fill=c)
            img = an / "_planos" / Path(p.get("img") or "").name
            if img.is_file():
                im = Image.open(img).convert("RGB")
                im.thumbnail((CW, CH))
                hoja.paste(im, (x0 + BORDE + (CW - im.width) // 2, y0 + 34 + BORDE + (CH - im.height) // 2))
            hc = p.get("habla_camara") or {}
            sig = SIGLA.get(hc.get("modo"), "")
            rot = f"P{p['plano']} · " + (e or ("sin lugar" if sin_lugar else "único")) + rep_txt(p)
            dr.rectangle([x0, y0, x0 + CW + 2 * BORDE - 1, y0 + 32], fill=c)
            dr.text((x0 + 6, y0 + 3), rot, fill=texto_sobre(c), font=f_rot)
            pie_c = f"{p['t0']:.1f}s" + (f" · {sig}{'' if hc.get('seguro', True) else '?'}" if sig else "")
            ty = y0 + 34 + CH + 2 * BORDE - 26
            dr.rectangle([x0 + BORDE, ty, x0 + BORDE + int(dr.textlength(pie_c, font=f_t)) + 10, ty + 22], fill=(0, 0, 0))
            dr.text((x0 + BORDE + 5, ty + 1), pie_c, fill="white", font=f_t)
        if pie:
            yp = H - pie + 8
            dr.text((GAP, yp), "DUDOSOS (el detector no se decidió): ¿mismo lugar?", fill=(255, 167, 38), font=f_ley)
            for k, x_ in enumerate(dud[:18]):
                a, b = x_["planos"]
                dr.text((GAP + (k % 6) * 260, yp + 30 + (k // 6) * 30), f"P{a} ~ P{b} ({x_['p']:.2f})", fill="white", font=f_ley)
        out = an / "_planos" / f"{ref}_ESPACIOS-TODOS-{h0 // por_hoja + 1:02d}.jpg"
        hoja.save(out, quality=85)
        salida.append(out)
    return salida


def por_espacio(an, ref, por_fila=8):
    """Una imagen por ESPACIO (E1, E2…): sus planos uno al lado del otro, grandes, en orden (Leandro 07-11). Al pie, los
    pares DUDOSOS que tocan a ese espacio. Sale `_planos/<ref>_POR-ESPACIO/E01_….jpg`."""
    d = json.loads((an / f"{ref}_PLANOS.json").read_text(encoding="utf-8"))
    por_n = {p["plano"]: p for p in d["planos"]}
    esp = d.get("espacios") or []
    col = colores([e["id"] for e in esp])
    dud = d.get("espacios_dudosos") or []
    cw, ch, gap, rot_h = 270, 480, 14, 40
    f_tit, f_rot, f_pie = fuente(34), fuente(26), fuente(22)
    dst = an / "_planos" / f"{ref}_POR-ESPACIO"
    dst.mkdir(exist_ok=True)
    for viejo in dst.glob("E*.jpg"):          # sólo lo que generó esta misma función
        viejo.unlink()
    salida = []
    for k, e in enumerate(esp, 1):
        ps = [por_n[n] for n in sorted(e["planos"]) if n in por_n]
        cols = min(len(ps), por_fila)
        filas = (len(ps) + por_fila - 1) // por_fila
        mios = set(e["planos"])
        sus_dud = [x for x in dud if mios & set(x["planos"])]
        W = max(gap + cols * (cw + gap), 900)
        cab = 64
        pie = (24 + 32 * ((min(len(sus_dud), 12) + 3) // 4)) if sus_dud else 0
        H = cab + filas * (rot_h + ch + gap) + pie + gap
        c = col[e["id"]]
        hoja = Image.new("RGB", (W, H), (18, 18, 18))
        dr = ImageDraw.Draw(hoja)
        dr.rectangle([0, 0, W, cab - 10], fill=c)
        lugar = (e.get("lugar_tentativo") or "").strip()
        dr.text((gap, 12), f"{ref} · {e['id']} {lugar} · {len(ps)} planos — MISMO LUGAR según el detector",
                fill=texto_sobre(c), font=f_tit)
        for i, p in enumerate(ps):
            x0 = gap + (i % por_fila) * (cw + gap)
            y0 = cab + (i // por_fila) * (rot_h + ch + gap)
            hc = p.get("habla_camara") or {}
            sig = SIGLA.get(hc.get("modo"), "")
            rot = f"P{p['plano']} · {p['t0']:.1f}s" + (f" · {sig}{'' if hc.get('seguro', True) else '?'}" if sig else "") + rep_txt(p)
            dr.rectangle([x0, y0, x0 + cw - 1, y0 + rot_h - 4], fill=c)
            dr.text((x0 + 8, y0 + 3), rot, fill=texto_sobre(c), font=f_rot)
            img = an / "_planos" / Path(p.get("img") or "").name
            if img.is_file():
                im = Image.open(img).convert("RGB")
                im.thumbnail((cw, ch))
                hoja.paste(im, (x0 + (cw - im.width) // 2, y0 + rot_h + (ch - im.height) // 2))
        if sus_dud:
            yp = H - pie - gap + 4
            dr.text((gap, yp), "Dudosos (¿mismo lugar?):", fill=(255, 167, 38), font=f_pie)
            for j, x_ in enumerate(sus_dud[:12]):
                a, b = x_["planos"]
                dr.text((gap + (j % 4) * 230, yp + 28 + (j // 4) * 32), f"P{a} ~ P{b} ({x_['p']:.2f})",
                        fill="white", font=f_pie)
        import unicodedata   # nombre SIN tildes: «jardín»/«baño» rompían el link en el chat (07-11)
        sin_t = "".join(c_ for c_ in unicodedata.normalize("NFD", lugar) if unicodedata.category(c_) != "Mn")
        limpio = "-".join("".join(ch_ if ch_.isascii() and ch_.isalnum() else " " for ch_ in sin_t).split())
        num = e["id"][1:]
        nombre = (f"E{int(num):02d}" if num.isdigit() else f"{k:02d}_{e['id']}") + (f"_{limpio}" if limpio else "") \
            + f"_{len(ps)}pl.jpg"
        out = dst / nombre
        hoja.save(out, quality=88)
        salida.append(out)
    return dst, salida


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if len(argv) < 2:
        print(__doc__)
        return 2
    carpeta, ref = Path(argv[0]), argv[1]
    opt = {k: int(argv[argv.index(k) + 1]) for k in ("--por-fila", "--filas") if k in argv}
    an = carpeta / "_referencias" / "_analisis"
    if "--por-espacio" in argv:
        dst, hs = por_espacio(an, ref, opt.get("--por-fila", 8))
        if "--sin-muestra" not in argv:
            m = RAIZ.parent / "MUESTRA-POR-ESPACIO" / ref
            m.mkdir(parents=True, exist_ok=True)
            for viejo in m.glob("E*.jpg"):
                viejo.unlink()
            for h in hs:
                shutil.copy(h, m / h.name)
            dst = m
            if hs:   # un PDF por ref, una página por espacio (un solo link para Leandro; los links a carpetas no abren)
                pags = [Image.open(h).convert("RGB") for h in hs]
                pdf = m.parent / f"{ref}-POR-ESPACIO.pdf"
                pags[0].save(pdf, save_all=True, append_images=pags[1:], resolution=150)
                print(pdf)
        print(f"{len(hs)} espacios → {dst}")
        return 0
    hs = hojas(an, ref, opt.get("--por-fila", 8), opt.get("--filas", 6))
    for h in hs:
        if "--sin-muestra" not in argv:
            dst = RAIZ.parent / f"MUESTRA-{h.name}"
            shutil.copy(h, dst)
            print(dst)
        else:
            print(h)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
