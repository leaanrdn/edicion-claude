# -*- coding: utf-8 -*-
"""hoja_contacto_planos.py — HOJAS DE CONTACTO de los cuadros de una ref (para agentes de ANÁLISIS con refs largas).

    python -P scripts/verificar/hoja_contacto_planos.py <Downloads/X> [ref1 ref2 …] [--min 40] [--por 16]

Por qué (06-11, réplicas LEAN R78-R81): el brief pide mirar TODOS los cuadros de la ref («deducir el plano por
tiempos/texto NO vale»), pero S05 tiene 184 planos: a ~1,5 k tokens por cuadro no entran en el contexto de un agente
(el de R78 c5 miró 32 de 184 y llegó a 151 k). Una hoja de 16 cuadros numerados (4×4) cuesta como UN cuadro y alcanza
para ver escena, encuadre, persona y carteles/stickers; los planos que importan se abren después a tamaño completo.
Sale `<X>/_referencias/_analisis/_planos/<ref>_HOJA-01.jpg`, `-02`… (rótulo «P<n> · <t0>s» en cada celda).
Sin refs → todas las que tienen `<ref>_PLANOS.json` con ≥ --min planos (default 40) y sin hoja todavía.

07-11 (Leandro: «habla a cámara» + «misma escenografía entre planos»): el rótulo suma el ESPACIO y el modo de habla
medidos («P7 · 12.4s · E2 · HC»; HC habla a cámara · HP habla sin mirar · MC mira muda = VO; «?» = DUDOSO) y, para
toda ref con un lugar repetido, `<ref>_ESPACIOS-NN.jpg`: una fila por espacio (E1 ≈ depósito · sus planos) y al final
los pares DUDOSOS lado a lado («¿mismo lugar? P17 ~ P23»). `--an DIR` = leer `_PLANOS.json`/`_planos/` de otra
carpeta (la salida de `planos_a_cuadros.py --out`).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
COLS, W, H = 4, 360, 640


def fuente(tam):
    for f in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(f, tam)
        except OSError:
            pass
    return ImageFont.load_default()


SIGLA = {"habla_a_camara": "HC", "habla_sin_mirar": "HP", "mira_sin_hablar": "MC"}


def rotulo_extra(p):
    """« · E2 · HC» (+ «?» si el modo es DUDOSO) para el rótulo de una celda."""
    out = f" · {p['espacio']}" if p.get("espacio") else ""
    h = p.get("habla_camara") or {}
    if SIGLA.get(h.get("modo")):
        out += f" · {SIGLA[h['modo']]}" + ("" if h.get("seguro", True) else "?")
    return out


def hoja_espacios(an, ref, por_fila=6, filas_max=8):
    """Una fila por espacio (hasta `por_fila` cuadros repartidos entre sus planos) + filas de pares DUDOSOS.
    → `_planos/<ref>_ESPACIOS-NN.jpg`; [] si ningún lugar se repite."""
    d = json.loads((an / f"{ref}_PLANOS.json").read_text(encoding="utf-8"))
    esp, dud = d.get("espacios") or [], d.get("espacios_dudosos") or []
    if not esp:
        return []
    pl = {p["plano"]: p for p in d["planos"]}
    dirp = an / "_planos"
    CW, CH, LW = 200, 356, 240
    filas = []
    for e in esp:
        ns = e["planos"]
        if len(ns) > por_fila:     # repartidos a lo largo del espacio (primero y último siempre)
            ns = sorted({ns[round(i * (len(ns) - 1) / (por_fila - 1))] for i in range(por_fila)})
        filas.append(([e["id"], (e.get("lugar_tentativo") or "").strip(), f"{len(e['planos'])} planos · {e['seg']:.0f} s"],
                      ns, "yellow"))
    for k in range(0, min(len(dud), 9), 3):
        par = dud[k:k + 3]
        filas.append((["DUDOSO", "¿mismo lugar?"] + [f"P{x['planos'][0]}~P{x['planos'][1]} ({x['p']:.2f})" for x in par],
                      [n for x in par for n in x["planos"]], "orange"))
    f, fc = fuente(26), fuente(22)
    salida = []
    for h in range(0, len(filas), filas_max):
        grupo = filas[h:h + filas_max]
        hoja = Image.new("RGB", (LW + por_fila * CW, len(grupo) * CH), "black")
        dr = ImageDraw.Draw(hoja)
        for j, (txt, ns, color) in enumerate(grupo):
            y = j * CH
            for i, line in enumerate(txt):
                dr.text((10, y + 12 + i * 34), line, fill=color if i == 0 else "white", font=f if i == 0 else fc)
            for i, n in enumerate(ns[:por_fila]):
                x = LW + i * CW
                p = pl.get(n)
                img = dirp / Path(p["img"]).name if p else None
                if img is not None and img.exists():
                    im = Image.open(img).convert("RGB")
                    im.thumbnail((CW, CH))
                    hoja.paste(im, (x + (CW - im.width) // 2, y + (CH - im.height) // 2))
                rot = f"P{n}"
                dr.rectangle([x, y, x + 10 + int(dr.textlength(rot, font=fc)), y + 30], fill="black")
                dr.text((x + 5, y + 3), rot, fill=color, font=fc)
                dr.rectangle([x, y, x + CW - 1, y + CH - 1], outline="white", width=1)
            dr.line([0, y + CH - 1, hoja.width, y + CH - 1], fill=color, width=3)
        out = dirp / f"{ref}_ESPACIOS-{h // filas_max + 1:02d}.jpg"
        hoja.save(out, quality=82)
        salida.append(out.name)
    return salida


def hojas(an, ref, por):
    planos = json.loads((an / f"{ref}_PLANOS.json").read_text(encoding="utf-8"))["planos"]
    dirp = an / "_planos"
    f = fuente(30)
    salida = []
    for k in range(0, len(planos), por):
        grupo = planos[k:k + por]
        filas = (len(grupo) + COLS - 1) // COLS
        hoja = Image.new("RGB", (COLS * W, filas * H), "black")
        d = ImageDraw.Draw(hoja)
        for i, p in enumerate(grupo):
            x, y = (i % COLS) * W, (i // COLS) * H
            img = dirp / Path(p["img"]).name
            if img.exists():
                im = Image.open(img).convert("RGB")
                im.thumbnail((W, H))
                hoja.paste(im, (x + (W - im.width) // 2, y + (H - im.height) // 2))
            rot = f"P{p['plano']} · {p['t0']:.1f}s" + rotulo_extra(p)
            d.rectangle([x, y, x + 12 + int(d.textlength(rot, font=f)), y + 40], fill="black")
            d.text((x + 6, y + 4), rot, fill="yellow", font=f)
            d.rectangle([x, y, x + W - 1, y + H - 1], outline="white", width=2)
        out = dirp / f"{ref}_HOJA-{k // por + 1:02d}.jpg"
        hoja.save(out, quality=82)
        salida.append(out.name)
    return salida


def hojas_por_tiempo(carpeta, an, ref, cada=4.0, por=16):
    """Ref de UNA toma (≤3 planos, ≥15 s; 06-11: P01 = 1 plano de 49 s, S01 = 1 de 87 s): un cuadro cada `cada` s
    (`_planos/<ref>_t<seg>.jpg`) y hojas `<ref>_HOJA-T-NN.jpg` rotuladas «t <s>s · P<n>»."""
    import subprocess
    d = json.loads((an / f"{ref}_PLANOS.json").read_text(encoding="utf-8"))
    planos, dur = d["planos"], float(d["dur_s"])
    vid = carpeta / "_referencias" / f"{ref}.mp4"
    dirp = an / "_planos"
    celdas, t = [], cada / 2
    while t < dur:
        out = dirp / f"{ref}_t{int(round(t)):03d}.jpg"
        if not out.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(vid), "-frames:v", "1",
                            "-vf", f"scale={W}:-2", str(out)], check=False)
        n = next((p["plano"] for p in planos if p["t0"] <= t < p["t1"]), planos[-1]["plano"])
        celdas.append({"plano": n, "t0": t, "img": out.name,
                       "rot": f"t {t:.0f}s · P{n}" + rotulo_extra(next(p for p in planos if p["plano"] == n))})
        t += cada
    f = fuente(30)
    salida = []
    for k in range(0, len(celdas), por):
        grupo = celdas[k:k + por]
        filas = (len(grupo) + COLS - 1) // COLS
        hoja = Image.new("RGB", (COLS * W, filas * H), "black")
        dr = ImageDraw.Draw(hoja)
        for i, c in enumerate(grupo):
            x, y = (i % COLS) * W, (i // COLS) * H
            img = dirp / c["img"]
            if img.exists():
                im = Image.open(img).convert("RGB")
                im.thumbnail((W, H))
                hoja.paste(im, (x + (W - im.width) // 2, y + (H - im.height) // 2))
            dr.rectangle([x, y, x + 12 + int(dr.textlength(c["rot"], font=f)), y + 40], fill="black")
            dr.text((x + 6, y + 4), c["rot"], fill="yellow", font=f)
            dr.rectangle([x, y, x + W - 1, y + H - 1], outline="white", width=2)
        out = dirp / f"{ref}_HOJA-T-{k // por + 1:02d}.jpg"
        hoja.save(out, quality=82)
        salida.append(out.name)
    return salida


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    carpeta = Path(a[0]).resolve()
    an = Path(a[a.index("--an") + 1]) if "--an" in a else carpeta / "_referencias" / "_analisis"
    mn = int(a[a.index("--min") + 1]) if "--min" in a else 40
    por = int(a[a.index("--por") + 1]) if "--por" in a else 16
    sueltos = {a.index(x) + 1 for x in ("--min", "--por", "--an") if x in a}
    refs = [r for i, r in enumerate(a[1:], 1) if not r.startswith("--") and i not in sueltos]
    auto = not refs
    if auto:
        refs = [pj.name[:-len("_PLANOS.json")] for pj in sorted(an.glob("*_PLANOS.json"))]
    for r in refs:
        d = json.loads((an / f"{r}_PLANOS.json").read_text(encoding="utf-8"))
        n, dur = len(d["planos"]), float(d.get("dur_s") or 0)
        # 06-11 (S23): 12 planos en 133 s (médico + pizarra que cambia DENTRO del plano) → 1 cuadro por plano no
        # mostraba los estados de la pizarra; tomas largas (promedio ≥ 8 s por plano) también van por tiempo.
        if dur >= 15 and (n <= 3 or dur / max(n, 1) >= 8):
            if auto and (an / "_planos" / f"{r}_HOJA-T-01.jpg").exists():
                continue
            h = hojas_por_tiempo(carpeta, an, r, por=por)
            print(f"{r}: tomas largas ({n} planos, {dur:.0f} s) → {len(h)} hojas por tiempo ({h[0]} … {h[-1]})")
        elif n >= mn or not auto:
            if auto and (an / "_planos" / f"{r}_HOJA-01.jpg").exists():
                continue
            h = hojas(an, r, por)
            print(f"{r}: {len(h)} hojas ({h[0]} … {h[-1]})")
        # 07-11: hoja de ESPACIOS para TODA ref con un lugar repetido (no depende de --min)
        if d.get("espacios") and not (auto and (an / "_planos" / f"{r}_ESPACIOS-01.jpg").exists()):
            he = hoja_espacios(an, r)
            if he:
                print(f"{r}: {len(d['espacios'])} espacios → {', '.join(he)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
