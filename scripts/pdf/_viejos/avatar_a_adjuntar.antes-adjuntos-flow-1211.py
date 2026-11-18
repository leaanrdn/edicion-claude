# -*- coding: utf-8 -*-
"""avatar_a_adjuntar.py — pone en el doc de producción / de LO QUE FALTA el FRAME DEL AVATAR que hay que adjuntar en Flow,
con una copia en Descargas (Leandro 03-11: «si un b-roll dice necesita la MISMA PERSONA que el a-roll que ya se generó,
debes poner en el pdf un frame del avatar y ponerlo en la carpeta Descargas así la puedo utilizar»; 01-11: un bloque de
a-roll faltante lleva la imagen del avatar ya usado — antes se agregaba A MANO al config).

    python scripts/pdf/avatar_a_adjuntar.py <config.json> [--seco]
    después: python pdf_auditoria.py <config.json>   (Python312: reportlab) — o la fábrica, sola

Qué hace, por pieza (`v["n"]` = «H29 · c2» → tanda H29, pieza c2):
  · b-roll con «■ MISMA PERSONA que el a-roll» (o «que «<imagen>»») y el a-roll YA generado → sección
    «AVATAR A ADJUNTAR EN FLOW · <imagen>» justo antes de «B-ROLL A GENERAR» + en la casilla de cada fila marcada
    «■ ADJUNTAR <archivo>» (formato de marca: `legible.py` sólo conserva las marcas ■ al rearmar la casilla).
  · bloque de a-roll que falta (ÍNDICE DE BLOQUES: «lo dice» = la imagen) cuya imagen ya se generó y ya no trae su
    «PROMPT DE IMAGEN» → la misma sección antes de «BLOQUES DE PRODUCCIÓN».
  · copia la imagen a `Downloads/<T>-AVATAR-<pieza>-<imagen>.png`.
De dónde sale el avatar: `Downloads/<T>/_flow/subir/<pieza>-IMG-<imagen>.png|.jpg` (original de Nanobanana) y si no
está, `…-cuadro0.png` = el CUADRO 0 (el inicial) del clip a-roll ya generado. ⛔ Leandro 03-11: «el frame inicial de un
clip a-roll suele ser el ideal» — medido el mismo día: elegir «el más quieto con boca cerrada» por mediapipe + movimiento
dio en c1 un cuadro a mitad de palabra con la mano gesticulando, peor que el cuadro 0. No se re-elige. «que el a-roll» = la imagen madre: el cuadro0 cuyo .json
tiene `item` con HOOK. Sin avatar todavía (a-roll sin generar) → no inserta nada: el doc ya trae el prompt de la madre.
«MISMA PERSONA que «<b-roll>»» / «vuelve en …» (la persona sale de OTRO b-roll, no del a-roll) → no se toca.
Idempotente: borra las secciones «AVATAR A ADJUNTAR EN FLOW» y las marcas «■ ADJUNTAR» antes de volver a ponerlas.
Lo llama solo `pdf_produccion_desde_bloques.py` después de `marcar_mismo_avatar`; los docs de LO QUE FALTA, a mano.
"""
import json
import re
import shutil
import sys
from pathlib import Path

DESCARGAS = Path(__file__).resolve().parents[3]          # scripts/pdf/x.py → EdicionClaude → Downloads
NARANJA = "#E65100"
TITULO = "AVATAR A ADJUNTAR EN FLOW"
ADJ_RE = re.compile(r"<br/><font size=7 color='" + NARANJA + r"'><b>■ ADJUNTAR [^<]*</b></font>")
MISMA_RE = re.compile(r"<b>■ MISMA PERSONA que (el a-roll|«([^»]+)»)</b>")
N_RE = re.compile(r"^\s*(\S+)\s*·\s*(c\d+)\b")


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def _y(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " y " + xs[-1]


def _imagenes(tanda, pieza):
    """-> {imagen_minúscula: {nombre, fuente, original, item}} de las imágenes ya generadas de la pieza."""
    subir = DESCARGAS / tanda / "_flow" / "subir"
    out = {}
    for f in sorted(subir.glob(f"{pieza}-IMG-*")) if subir.is_dir() else []:
        m = re.match(rf"{pieza}-IMG-(.+?)(-cuadro0)?\.(png|jpe?g)$", f.name, re.I)
        if not m:
            continue
        e = out.setdefault(m.group(1).lower(), {"nombre": m.group(1), "fuente": None, "original": False, "item": ""})
        if m.group(2):                                   # cuadro 0 del clip ya generado (+ su .json con el item)
            try:
                e["item"] = json.loads(f.with_suffix(".json").read_text(encoding="utf-8")).get("item", "")
            except Exception:  # noqa: BLE001
                pass
            if not e["original"]:
                e["fuente"] = f
        else:                                            # el original de Nanobanana gana al cuadro 0
            e["fuente"], e["original"] = f, True
    # (03-11, H29 c6) pieza bajada por la extensión a `ad*/_variantes/` sin pasar por _flow/subir: el original de
    # Nanobanana es `<pieza>-IMG-<imagen>__vN.jpg|png` — la favorita de Leandro del descarga.json, si no la única variante
    for var in sorted((DESCARGAS / tanda).glob("ad*/_variantes")):
        fav = ""
        try:
            d = json.loads((var / "descarga.json").read_text(encoding="utf-8"))
            fav = d.get("favorito_leandro", "") if d.get("pieza") == pieza else ""
        except Exception:  # noqa: BLE001
            pass
        por_img = {}
        for f in sorted(var.glob(f"{pieza}-IMG-*__v*")):
            m = re.match(rf"{pieza}-IMG-(.+?)__v\d+\.(png|jpe?g)$", f.name, re.I)
            if m:
                por_img.setdefault(m.group(1), []).append(f)
        for nombre, fs in por_img.items():
            elegida = next((f for f in fs if f.name == fav), fs[0] if len(fs) == 1 else None)
            e = out.setdefault(nombre.lower(), {"nombre": nombre, "fuente": None, "original": False, "item": ""})
            if elegida and not e["original"]:
                e["fuente"], e["original"] = elegida, True
    return out


def _madre(imgs):
    hook = next((k for k, e in imgs.items() if "HOOK" in e["item"].upper()), None)
    if hook is None and len(imgs) == 1:              # una sola imagen en la pieza (03-11, c6): es la madre
        return next(iter(imgs))
    return hook


def adjuntar_video(v, copiar=True):
    """-> {imagen: {"broll": [n…], "bloques": [etiqueta…], "archivo": ruta}} de UNA pieza; además, para el informe,
    "_sin_avatar": n.º de b-roll MISMA PERSONA del a-roll que todavía no tienen avatar."""
    secs = v.get("secciones") or []
    v["secciones"] = secs = [s for s in secs if not str(s.get("t", "")).startswith(TITULO)]
    m = N_RE.match(v.get("n", ""))
    if not m:
        return {}
    tanda, pieza = m.group(1), m.group(2)
    imgs = _imagenes(tanda, pieza)
    madre = _madre(imgs)
    usos, sin_avatar, filas_de = {}, 0, {}
    prompts = {_txt(s["t"].split("—")[-1]).split("·")[0].strip().lower()
               for s in secs if str(s.get("t", "")).startswith("PROMPT DE IMAGEN")}
    nb = 0
    for s in secs:
        t, tb = str(s.get("t", "")), s.get("tabla")
        if not tb:
            continue
        if t.startswith("B-ROLL"):
            for fila in tb["rows"]:
                nb += 1
                fila[0] = ADJ_RE.sub("", fila[0])
                mm = MISMA_RE.search(fila[0])
                if not mm:
                    continue
                del_aroll = mm.group(1) == "el a-roll"
                k = madre if del_aroll else mm.group(2).lower()
                if k not in imgs:              # a-roll sin generar todavía · o la persona sale de OTRO b-roll
                    sin_avatar += del_aroll
                    continue
                usos.setdefault(k, {"broll": [], "bloques": []})["broll"].append(nb)
                filas_de.setdefault(k, []).append(fila)
        elif t.startswith("ÍNDICE DE BLOQUES"):
            for fila in tb["rows"]:
                k = _txt(fila[1]).lower() if len(fila) > 2 else ""
                if k in imgs and k not in prompts:
                    usos.setdefault(k, {"broll": [], "bloques": []})["bloques"].append(
                        f"BLOQUE {_txt(fila[0])} ({_txt(fila[2])})")
    for k, u in usos.items():
        nombre, fuente, original = imgs[k]["nombre"], imgs[k]["fuente"], imgs[k]["original"]
        destino = DESCARGAS / f"{tanda}-AVATAR-{pieza}-{nombre}{fuente.suffix.lower()}"
        u["archivo"], u["imagen"] = str(destino), nombre
        if copiar and (not destino.exists() or destino.stat().st_size != fuente.stat().st_size):
            shutil.copy(fuente, destino)   # copy, no copy2: fecha de HOY, que aparezca arriba en Descargas (03-11)
        for fila in filas_de.get(k, []):
            fila[0] += f"<br/><font size=7 color='{NARANJA}'><b>■ ADJUNTAR {destino.name}</b></font>"
        para = []
        if u["bloques"]:
            para.append(("como imagen del " if len(u["bloques"]) == 1 else "como imagen de los ") + _y(u["bloques"]))
        if u["broll"]:
            para.append(("en el B-ROLL " if len(u["broll"]) == 1 else "en los B-ROLL ") + _y(u["broll"])
                        + " (MISMA PERSONA)")
        que = "original de Nanobanana" if original else f"cuadro 0 limpio del a-roll ya generado de {pieza}"
        sec = {"t": f"{TITULO} · {nombre} (la misma persona del a-roll de {pieza}, ya generado)",
               "img": destino.as_posix(), "img_w": 50,
               "img_cap": f"avatar a adjuntar en Flow · archivo: {destino} ({que}; adjuntarlo {' y '.join(para)})"}
        antes = "BLOQUES DE PRODUCCIÓN" if u["bloques"] else "B-ROLL"
        i = next((i for i, s in enumerate(secs) if str(s.get("t", "")).startswith(antes)), len(secs))
        secs.insert(i, sec)
    if sin_avatar:
        usos["_sin_avatar"] = sin_avatar
    return usos


def adjuntar(cfg, copiar=True):
    return {v["n"]: adjuntar_video(v, copiar) for v in cfg["videos"]}


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    p = Path(argv[0])
    seco = "--seco" in argv
    cfg = json.loads(p.read_text(encoding="utf-8"))
    res = adjuntar(cfg, copiar=not seco)
    for n, usos in res.items():
        falta = usos.pop("_sin_avatar", 0)
        for img, u in usos.items():
            qu = []
            if u["bloques"]:
                qu.append(f"a-roll {_y(u['bloques'])}")
            if u["broll"]:
                qu.append(f"{len(u['broll'])} b-roll MISMA PERSONA (B-ROLL {_y(u['broll'])})")
            print(f"{n}: avatar {u['imagen']} → {Path(u['archivo']).name} · {' + '.join(qu)}")
        if falta:
            print(f"{n}: {falta} b-roll MISMA PERSONA — sin avatar todavía (a-roll sin generar): no se inserta nada")
    if not seco:
        p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
