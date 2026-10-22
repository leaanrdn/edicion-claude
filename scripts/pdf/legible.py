# -*- coding: utf-8 -*-
"""legible.py — la versión PARA LEER del doc de producción (13-10, Leandro: «lo que debo copiar se debe mantener tal cual
por obvias razones, pero el resto debe gestionarse … sintetizarlo en lo posible. quiero que incluso estos nombres
c1-P07b-CHARLA no me aparezcan, sino CLIP 1 … necesito optimizar la legibilidad»).

Lo llama `pdf_auditoria.py` antes de dibujar (PDF y .md gemelo), sobre una COPIA del config: el config en disco sigue con
los ids y las notas de la referencia, que leen `frames_clave.py` (tramo) y `marcar_mismo_avatar.py`.
  · prompts de Nanobanana / Veo (y los bloques de avatar, y las citas): TAL CUAL — se copian.
  · casilla izquierda: «BLOQUE n» / «B-ROLL n» grande · qué es · en qué BLOQUE va · marcas ■ (DERIVADA / MISMA PERSONA /
    PRODUCTO MENTRA). El estilo (ACTING, 3D…) y la nota de la referencia (tiempos, caja_sobre_aroll…) no se muestran.
  · los ids (c1-P07b-CHARLA) se cambian por su número en todo lo que NO se copia (marcas, pies de los frames).
"""
import copy
import re

MARCA_RE = re.compile(r"<br/><font size=7 color='#[0-9A-Fa-f]{6}'><b>■ .*?</b></font>")
GRIS = "#666666"


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def _ident(celda):
    m = re.search(r"<b>([^<]+)</b>", celda)
    return m.group(1).strip() if m else ""


def _entra(celda):
    m = re.search(r"entra en ([^<]*)</font>", celda)     # [^<]: «frasco Mentra en la mesada» no cuenta
    return m.group(1) if m else ""


def _etqs(s):
    return re.findall(r"\[([^\]]+)\]", _txt(s))


def es_doc_produccion(cfg):
    return any(str(s.get("t", "")).startswith(("B-ROLL", "BLOQUES A-ROLL (POV", "BLOQUES DE PRODUCCIÓN"))
               for v in cfg.get("videos", []) for s in v.get("secciones") or [])


def _video(v):
    secs = v.get("secciones") or []
    bloque_de, nombres, nb = {}, {}, 0      # etiqueta -> n.º de bloque · id -> «BLOQUE n» / «B-ROLL n»
    for s in secs:
        t, tb = s.get("t", ""), s.get("tabla")
        if not tb:
            continue
        if t.startswith("BLOQUES DE PRODUCCIÓN"):
            for i, fila in enumerate(tb["rows"], 1):
                partes = fila[0].split("<br/>")
                if len(partes) >= 3:
                    bloque_de.setdefault(_txt(partes[2]), i)
        elif t.startswith("BLOQUES A-ROLL (POV"):
            for i, fila in enumerate(tb["rows"], 1):
                nombres[_ident(fila[0])] = f"BLOQUE {i}"
                for e in _etqs(_entra(fila[0])):
                    bloque_de.setdefault(e, i)
        elif t.startswith("B-ROLL"):
            for fila in tb["rows"]:
                nb += 1
                nombres[_ident(fila[0])] = f"B-ROLL {nb}"
    orden = sorted(nombres, key=len, reverse=True)

    def traducir(s):
        for ident in orden:
            s = s.replace(f"«{ident}»", nombres[ident]).replace(ident, nombres[ident])
        return s

    def va_en(entra):
        etqs = _etqs(entra)
        ns = []
        for e in etqs:
            k = bloque_de.get(e)
            if k and k not in ns:
                ns.append(k)
        if ns and len(ns) == len(etqs):
            return ("va en el BLOQUE " if len(ns) == 1 else "va en los BLOQUES ") + " y ".join(map(str, ns))
        return " + ".join(etqs) or _txt(entra)      # VO corrida (sin bloques): el tramo del guión

    for s in secs:
        t, tb = s.get("t", ""), s.get("tabla")
        if tb and t.startswith(("B-ROLL", "BLOQUES A-ROLL (POV")):
            pov = t.startswith("BLOQUES A-ROLL (POV")
            for fila in tb["rows"]:
                ident = _ident(fila[0])
                partes = fila[0].split("<br/>")
                titulo = partes[1] if len(partes) > 1 else ""
                entra = _entra(fila[0])
                donde = " + ".join(_etqs(entra)) if pov else va_en(entra)
                marcas = "".join(traducir(m) for m in MARCA_RE.findall(fila[0]))
                fila[0] = (f"<font size=12><b>{nombres.get(ident, ident)}</b></font><br/>{titulo}"
                           f"<br/><font size=7 color='{GRIS}'>{donde}</font>{marcas}")
                der = fila[1]
                if der.endswith("</i>") and "<br/><i>" in der:          # fuera la nota de la referencia
                    der = der.rsplit("<br/><i>", 1)[0]
                m = re.match(r"<b>DEL BANCO \(no se genera\):</b>\s*(.*)$", der, re.S)
                if m:                                                    # banco: sin ruta, sólo qué se ve
                    der = "<b>DEL BANCO</b> (no se genera) — " + m.group(1).split(" — ")[-1]
                # 13-10 (Leandro: «que los prompts no compartan renglón con 'Nanobanana:' o 'Veo:' para facilitar el
                # copiado»): el rótulo en su renglón y el prompt abajo, solo
                der = re.sub(r"<b>(Nanobanana|Veo):</b>\s*", r"<b>\1:</b><br/>", der)
                # 13-10 (Leandro «si»): la derivada dice sobre qué imagen con el NÚMERO que se ve en el PDF —
                # «Sobre «BLOQUE 1»:» y no «Sobre «c3-P01-MANOS-CAJA»:» (Nanobanana no lee el nombre: se le sube la imagen)
                der = re.sub(r"Sobre «([^»]+)»", lambda m: f"Sobre «{nombres.get(m.group(1), m.group(1))}»", der)
                fila[1] = der.replace("<br/><b>Veo:</b>", "<br/><br/><b>Veo:</b>")
        elif tb and t.startswith("BLOQUES DE PRODUCCIÓN"):
            for fila in tb["rows"]:
                fila[0] = re.sub(r"^(\d+)<br/>", r"<font size=13><b>\1</b></font><br/>", fila[0])
        for clave in ("img_cap", "texto"):
            if s.get(clave):
                s[clave] = _sin_tramo(traducir(s[clave]))
        for x in s.get("imgs") or []:
            if x.get("cap"):
                x["cap"] = _sin_tramo(traducir(x["cap"]))
        if s.get("bullets"):
            s["bullets"] = [traducir(b) for b in s["bullets"]]


def _sin_tramo(cap):
    """«… · t10 @ 3,85 s (2,4-5,3 s)» → «…» (el tiempo en la referencia no lo usa Leandro)."""
    return re.sub(r"\s*·\s*t\d+\s*@\s*[\d,]+\s*s\s*\([^)]*\)\s*$", "", cap)


def legible(cfg):
    """-> copia del config lista para dibujar. Si no es un doc de producción, la devuelve igual."""
    if not es_doc_produccion(cfg):
        return cfg
    cfg = copy.deepcopy(cfg)
    for v in cfg["videos"]:
        _video(v)
    return cfg
