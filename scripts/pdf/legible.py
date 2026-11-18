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
import html
import re
import sys

import oracion_por_clip as O

MARCA_RE = re.compile(r"<br/><font size=7 color='#[0-9A-Fa-f]{6}'><b>■ .*?</b></font>")
GRIS = "#666666"
AZUL = "#1565C0"
RELLENO_RE = re.compile(r"<font color='#D32F2F'>.*?</font>", re.S)     # relleno en rojo: se corta, no es guión
QUIEN_RE = re.compile(r"(?:(?<=^)|(?<=\s))[A-ZÁÉÍÓÚÑ][\wáéíóúñ]*:\s+")  # «VO: » «A: » del dualcast


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def _tramo(fila):
    """06-11 (Leandro: «el texto de abajo … está de más para mi visual … ahí pon la oración del guión + en azul donde se
    ubica el clip. eso en cada b-roll»): el tramo del guión donde cae el clip. Fuente: `Tramo: «…»` de la nota (lo escribe
    `armar_bloques.py` desde el `tramo` del spec); si no, la cita «…» pegada a «acá:» de la «Función en la ref».
    La «Función en la ref» ya NO se muestra: queda en el spec y en el config."""
    for c in fila:
        m = re.search(r"Tramo: «([^»]+)»", c) or re.search(r"acá:\s*«([^»]+)»", c)
        if m:
            return _txt(m.group(1))
    return ""


NUM_BLOQUE_RE = re.compile(r"^\s*(?:<font size=13>)?(?:<b>)?(\d+)(?:</b>)?(?:</font>)?\s*(?:<br/>|$)")


def _num_bloque(celda, i):
    """07-11: el n.º de bloque se lee de la CASILLA («1<br/>…» crudo o «<font size=13><b>1</b></font><br/>…» ya
    legible); sólo si no lo trae, el índice de fila. Una tabla de bloques partida por pasos no vuelve a contar desde 1."""
    m = NUM_BLOQUE_RE.match(str(celda or ""))
    return int(m.group(1)) if m else i


def _guion(secs):
    """[(n.º de bloque | None, lo que se dice)] — audiolines sin relleno ni «VO:»/«A:»; el VO corrido sin número."""
    out = []
    for s in secs:
        t, tb = s.get("t", ""), s.get("tabla")
        if t.startswith("EL VO") and s.get("cita"):
            out.append((None, _txt(s["cita"])))
        elif tb and t.startswith(("BLOQUES DE PRODUCCIÓN", "BLOQUES A-ROLL (POV")):
            for i, fila in enumerate(tb["rows"], 1):
                m = re.search(r'Audioline:[^"]*"(.*?)"', _txt(RELLENO_RE.sub(" ", " ".join(fila[1:]))))
                if m:
                    n = _num_bloque(fila[0], i) if t.startswith("BLOQUES DE PRODUCCIÓN") else i
                    out.append((n, re.sub(r"\s+/\s+", " ", QUIEN_RE.sub("", m.group(1))).strip()))
    return out


def _oracion(guion, tramo, preferidos):
    """-> (n.º de bloque | None, HTML de la(s) oración(es) con el tramo en AZUL) · (None, None) si no está textual."""
    q = O._norm(tramo)[0].strip()
    if not q:
        return None, None
    hits = [(i, t) for i, t in guion if q in O._norm(t)[0]]
    if not hits:
        return None, None
    i, t = next((h for h in hits if h[0] in preferidos), hits[0])
    n, idx = O._norm(t)
    a = n.find(q)
    ini, fin = idx[a], idx[a + len(q) - 1] + 1
    while fin < len(t) and t[fin] in "»”" and t[ini:fin].count("«") > t[ini:fin].count("»"):
        fin += 1                                    # «Y yo soy el «acostumbrate»»: la comilla que abrió, cierra en azul
    cs = O.cortes(t)
    o_ini = max([c for c in cs if c <= ini] or [0])
    o_fin = min([c for c in cs if c >= fin] or [len(t)])
    e = lambda x: html.escape(x, quote=False)  # noqa: E731
    return i, (e(t[o_ini:ini]) + f"<font color='{AZUL}'><b>{e(t[ini:fin])}</b></font>" + e(t[fin:o_fin])).strip()


def _cerrar_font(s):
    """07-11: el título de un b-roll sale de partir la casilla por «<br/>»; si un <font> abría antes del corte y cerraba
    después (r74/r75 10s-omni), el trozo queda desparejo y reportlab no arma el PDF. Se empareja acá; un trozo parejo
    no cambia."""
    abre, cierra = len(re.findall(r"<font\b", s)), s.count("</font>")
    if abre > cierra:
        return s + "</font>" * (abre - cierra)
    for _ in range(cierra - abre):
        i = s.rfind("</font>")
        s = s[:i] + s[i + len("</font>"):]
    return s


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
                    bloque_de.setdefault(_txt(partes[2]), _num_bloque(fila[0], i))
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

    def bloques_de(entra):
        ns = []
        for e in _etqs(entra):
            k = bloque_de.get(e)
            if k and k not in ns:
                ns.append(k)
        return ns

    def va_en(entra):
        etqs, ns = _etqs(entra), bloques_de(entra)
        if ns and len(ns) == len(etqs):
            return ("va en el BLOQUE " if len(ns) == 1 else "va en los BLOQUES ") + " y ".join(map(str, ns))
        return " + ".join(etqs) or _txt(entra)      # VO corrida (sin bloques): el tramo del guión

    guion = _guion(secs)
    for s in secs:
        t, tb = s.get("t", ""), s.get("tabla")
        if tb and t.startswith(("B-ROLL", "BLOQUES A-ROLL (POV")):
            pov = t.startswith("BLOQUES A-ROLL (POV")
            for fila in tb["rows"]:
                ident = _ident(fila[0])
                partes = fila[0].split("<br/>")
                titulo = _cerrar_font(partes[1]) if len(partes) > 1 else ""
                entra = _entra(fila[0])
                donde = " + ".join(_etqs(entra)) if pov else va_en(entra)
                ora = ""
                if not pov and "DEL BANCO" not in fila[1]:
                    tramo = _tramo(fila)
                    k, ora = _oracion(guion, tramo, bloques_de(entra)) if tramo else (None, None)
                    if ora is None:
                        SIN_ORACION.append(f"{nombres.get(ident, ident)} ({ident})" + (f" «{tramo}» no está textual"
                                                                                          if tramo else " sin tramo"))
                        ora = ""
                    elif k and k not in bloques_de(entra):      # manda dónde se DICE el tramo
                        donde = f"va en el BLOQUE {k}"
                marcas = "".join(traducir(m) for m in MARCA_RE.findall(fila[0]))
                fila[0] = (f"<font size=12><b>{nombres.get(ident, ident)}</b></font><br/>{titulo}"
                           f"<br/><font size=7 color='{GRIS}'>{donde}</font>"
                           + (f"<br/><font size=8 color='#333333'>{ora}</font>" if ora else "") + marcas)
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
    """-> copia del config lista para dibujar. Si no es un doc de producción, la devuelve igual.
    06-11: `"ya_legible": true` = el config ya pasó por acá ANTES de filtrar filas (doc de LO QUE FALTA armado de varias
    tandas: cada B-ROLL conserva el número de su doc original); volver a numerar por posición lo rompería."""
    if cfg.get("ya_legible") or not es_doc_produccion(cfg):
        return cfg
    cfg = copy.deepcopy(cfg)
    del SIN_ORACION[:]
    for v in cfg["videos"]:
        _video(v)
    if SIN_ORACION:
        print(f"~~ legible: {len(SIN_ORACION)} b-roll SIN su oración en azul (falta `tramo` en el spec): "
              + " · ".join(SIN_ORACION[:8]) + (" …" if len(SIN_ORACION) > 8 else ""), file=sys.stderr)
    return cfg


SIN_ORACION = []
