# -*- coding: utf-8 -*-
"""marcar_mismo_avatar.py — en el doc de producción, marca en VIOLETA cada b-roll donde aparece LA MISMA PERSONA del a-roll
(Leandro 05-10: «es importante marcar si el hombre del a-roll es el mismo en un clip b-roll (lo pones en color violeta, en el
mismo lugar que pones cuando un a-roll tiene objeto/producto en mano)»).

    python scripts/pdf/marcar_mismo_avatar.py <config.json> [--seco]
    después: python pdf_auditoria.py <config.json>   (Python312: reportlab)

Dónde: la casilla izquierda de la fila del b-roll (la de «plano»), debajo del estilo gris — el mismo lugar donde los bloques
del a-roll llevan en azul su imagen (p. ej. «ConsultorioFrasco»). Texto: «= MISMO HOMBRE DEL A-ROLL («Cocina»)» /
«= MISMA MUJER…».
Cuándo es la misma persona (lo dice el prompt, sin mirar imágenes):
  · el prompt del b-roll nombra a una persona del MISMO SEXO y la MISMA EDAD (±2) que el prompt-avatar de la pieza
    («Hombre argentino 45 años…» contra «Hombre argentino 45 años…»), o
  · ⛔ una derivada «Sobre «<plano>»: …» NO lleva esa marca: lleva «= SOBRE LA IMAGEN «<plano>»» — la imagen cuya ESCENA
    es la del plano en la referencia (b-roll o a-roll, la que diga su «Sobre»). Leandro 05-10: R71 c2-P02 marcado «MISMO
    HOMBRE DEL A-ROLL («Cocinataza»)» se partió de la cocina, y en G8 el gotero está en la selfie de la cama (b-roll P01).
  Una pareja, un paciente de otra edad o un render no se marcan (autoridad: el b-roll muestra a OTRO, R70 c4).
Sólo piezas con a-roll (las que tienen «PROMPT DE IMAGEN»). Idempotente: borra la marca vieja antes de poner la nueva.
Lo llama solo `pdf_produccion_desde_bloques.py` al reescribir un config.
"""
import json
import re
import sys
from pathlib import Path

VIOLETA = "#7B1FA2"   # ■ DERIVADA
NARANJA = "#E65100"   # ■ MISMA PERSONA (13-10)
VERDE = "#2E7D32"     # ■ PRODUCTO MENTRA (13-10)
MARCA_RE = re.compile(r"<br/><font size=[67] color='(?:" + "|".join((VIOLETA, NARANJA, VERDE)) + r")'>.*?</font>")
PERSONA_RE = re.compile(r"\b(hombre|mujer|m[eé]dico|m[eé]dica|doctor|doctora|var[oó]n|se[nñ]ora|se[nñ]or)\b[^.;]{0,40}?\b(\d{2})\s*a[nñ]os",
                        re.I)
# ⛔⛔ Leandro 06-11: «al entender que una persona es la misma en un clip b-roll, debe por lo menos verse la cabeza. he
# visto veces que promptear 'misma persona' para un clip que es solo close-up manos producto». Un B-ROLL sin cabeza en
# cuadro (manos, oído, POV, «sólo la mano en cuadro») NO lleva ■ MISMA PERSONA (ni entra en «vuelve en»): sin esa marca
# `avatar_a_adjuntar.py` tampoco le pega el avatar. Los BLOQUES A-ROLL (POV) siguen como estaban (13-10).
SIN_CABEZA_RE = re.compile(r"\bPOV\b|s[oó]lo (?:la |las |su |sus )?(?:mano|manos|oreja|o[ií]do|pies?)\b|"
                           r"close-?up (?:de )?(?:la |las |su |sus )?manos?\b|no se ve la cara|\bsin (?:la )?cara\b|"
                           r"primer plano (?:de|del) (?:la |las |el |su |sus )?(?:manos?|o[ií]do|oreja|pies?|boca)\b", re.I)
SEXO = {"hombre": "H", "medico": "H", "médico": "H", "doctor": "H", "varon": "H", "varón": "H", "señor": "H", "senor": "H",
        "mujer": "M", "medica": "M", "médica": "M", "doctora": "M", "señora": "M", "senora": "M"}


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def persona(prompt):
    """-> (sexo 'H'|'M', edad) de la primera persona con edad del prompt; None si no hay (o si es una pareja)."""
    t = _txt(prompt)
    # 05-10 (R72-c5): «Luz pareja» (= uniforme) NO es una pareja de personas — descartaba el avatar entero
    if re.search(r"(?<!luz )(?<!iluminación )\bpareja\b", t, re.I):
        return None
    # todo prompt de persona dice «argentino/argentina» (regla de la casa): da el sexo aunque el sustantivo sea
    # «otorrino», «otorrinolaringóloga», «fonoaudióloga»…
    m = re.search(r"\bargentin([oa])\b[^.;]{0,30}?\b(\d{2})\s*a[nñ]os", t, re.I)
    if m:
        return ("H" if m.group(1).lower() == "o" else "M", int(m.group(2)))
    m = PERSONA_RE.search(t)
    return (SEXO.get(m.group(1).lower()), int(m.group(2))) if m else None


def _avatares(v):
    """-> [((sexo, edad), nombre)] de TODAS las imágenes madre del a-roll. 05-10 (R72-c4): una pieza con dos avatares
    (la mujer del auto 40 + la señora 62) sólo comparaba contra el primero y la señora en la cama quedaba sin marca."""
    out = []
    for s in v["secciones"]:
        t = s.get("t", "")
        if t.startswith("PROMPT DE IMAGEN") and "derivada" not in t:
            p = persona(s.get("cita") or s.get("texto") or "")
            if p:
                out.append((p, t.split("—")[-1].strip().capitalize()))
    return out


def _avatar(v):
    av = _avatares(v)
    return av[0] if av else (None, None)


def _foto_frasco(tanda):
    """07-11: ¿la tanda va con la etiqueta dictada + foto adjunta (H74+)? Sin dato o sin el módulo → no."""
    if not tanda:
        return False
    try:
        sys.path.append(str(Path(__file__).resolve().parents[1] / "comun"))
        import etiqueta_mentra
        return etiqueta_mentra.aplica(tanda)
    except Exception:  # noqa: BLE001
        return False


def _marca(color, texto):
    return f"<br/><font size=7 color='{color}'><b>■ {texto}</b></font>"


def marcar_video(v, tanda=None):
    """Marca las filas de b-roll (y de BLOQUES A-ROLL POV) de UNA pieza. -> lista de ids marcados.
    13-10 (Leandro: «sin tener nada más en cuenta que no sea una misma particular persona, producto Mentra, derivada»):
    tres marcas y nada más — ■ DERIVADA (violeta) · ■ MISMA PERSONA (naranja) · ■ PRODUCTO MENTRA (verde).
    07-11 (H74+, `tanda`): la verde suma «· adjuntá la foto del frasco» — la etiqueta va dictada en el prompt
    y la foto oficial adjunta (scripts/comun/etiqueta_mentra.py)."""
    foto = _foto_frasco(tanda)
    avs = _avatares(v)        # 12-10: sin a-roll (POV de R75 c3-c4) igual se marcan las DERIVADAS
    filas, previas = [], {}
    for s in v["secciones"]:
        # 12-10 (Leandro, R75 c3/c4): «marca el plano con indicaciones de 'derivada' con color» — los BLOQUES A-ROLL POV
        # (madre + derivadas con audioline) también llevan la marca; antes sólo la tenía el b-roll.
        t_sec = s.get("t", "")
        if not s.get("tabla") or not (t_sec.startswith("B-ROLL") or t_sec.startswith("BLOQUES A-ROLL (POV")):
            continue
        for fila in s["tabla"]["rows"]:
            # 03-11: pieza SIN prompt de avatar (doc de LO QUE FALTA con el a-roll ya generado: su «PROMPT DE IMAGEN»
            # no está) → no hay contra qué comparar: la marca MISMA PERSONA que ya traía la fila se conserva
            if not avs:
                previas[id(fila)] = "".join(m.group(0) for m in MARCA_RE.finditer(fila[0]) if "MISMA PERSONA" in m.group(0))
            fila[0] = MARCA_RE.sub("", fila[0])
            # el id es la 1.ª negrita que no es el número «BLOQUE 3» / «B-ROLL 5» (13-10)
            ident = next((x for x in re.findall(r"<b>([^<]+)</b>", fila[0])
                          if not re.match(r"(BLOQUE|B-ROLL) \d+$", x)), "")
            # 03-11: el doc de LO QUE FALTA (v8+) tiene 3 columnas «plano · oración · prompts» y la nota en la casilla
            # plano; leer fila[1] (= la oración) dejaba nb vacío y BORRABA todas las marcas → se busca la celda.
            celda_nb = next((c for c in fila[1:] if "Nanobanana:" in c), fila[1])
            nb = re.search(r"Nanobanana:</b>\s*(.*?)(?:<br/>|$)", celda_nb)
            nb = nb.group(1) if nb else ""
            celda_i = next((c for c in fila[1:] if "<i>" in c), fila[0] if "<i>" in fila[0] else "")
            nota = _txt(celda_i.rsplit("<i>", 1)[1]) if celda_i else ""
            filas.append((t_sec, fila, ident, _txt(nb), nota))
    # 13-10: la madre de un POV (a-roll sin «Sobre») es una persona más contra la que se compara (R75-c3 P04b = P01)
    for t_sec, _, ident, nb, _ in filas:
        if t_sec.startswith("BLOQUES A-ROLL (POV") and not nb.startswith("Sobre «") and persona(nb):
            avs.append((persona(nb), ident))
    ids = [f[2] for f in filas]
    sin_cab = {ident for t_sec, _, ident, nb, _ in filas if t_sec.startswith("B-ROLL") and SIN_CABEZA_RE.search(nb)}
    # misma persona DECLARADA en la nota del plano: «Misma mujer que P07 (misma ropa)» · «= misma mujer de P07»
    de = {}
    for _, _, ident, nb, nota in filas:
        m = re.search(r"\bmism[oa]s?\s+(?:mujer|hombre|persona|manos|señora|señor|chica|chico)\b[^.]{0,40}?"
                      r"\b(?:c\d+-)?(P\d+[a-z]?)\b", nota, re.I)
        org = m and next((x for x in ids if x != ident and x.split("-")[1:2] == [m.group(1)]), None)
        if org and not nb.startswith("Sobre «") and ident not in sin_cab and org not in sin_cab:
            de[ident] = org
    vuelve = {}
    for a, org in de.items():
        vuelve.setdefault(org, []).append(a)
    marcados = []
    for _, fila, ident, nb, nota in filas:
        antes = fila[0]
        der = re.match(r"Sobre «([^»]+)»", nb)
        if der:
            # ⛔ (Leandro 05-10, R71 c2-P02): una DERIVADA se genera sobre la imagen cuya ESCENA es la del plano en la
            # referencia — la que nombra su «Sobre «X»». No lleva además «misma persona»: ya sale de esa imagen.
            # textos cortos (13-10): `legible.py` cambia «<id>» por su número al dibujar → «DERIVADA de BLOQUE 1»
            fila[0] += _marca(VIOLETA, f"DERIVADA de «{der.group(1)}»")
        else:
            p = persona(nb)
            hit = next(((sx, nm) for (sx, ed), nm in avs if p and nm != ident and p[0] == sx and abs(p[1] - ed) <= 2), None)
            if ident in sin_cab:
                pass      # 06-11: sin cabeza en cuadro no hay «misma persona» (ver SIN_CABEZA_RE)
            elif ident in de:
                fila[0] += _marca(NARANJA, f"MISMA PERSONA que «{de[ident]}»")
            elif previas.get(id(fila)):
                fila[0] += previas[id(fila)]
            elif hit:
                fila[0] += _marca(NARANJA, f"MISMA PERSONA que «{hit[1]}»" if hit[1] in ids else
                                  "MISMA PERSONA que el a-roll")
            if ident in vuelve:
                fila[0] += _marca(NARANJA, "MISMA PERSONA: vuelve en " + ", ".join(f"«{x}»" for x in vuelve[ident]))
        titulo = _txt(antes.split("<font", 1)[0])      # no cortar en «entra en»: «frasco Mentra en la mesada» lo contiene
        if re.search(r"\bMentra\b", nb + " " + titulo) or nb.startswith("ENDCARD"):
            fila[0] += _marca(VERDE, "PRODUCTO MENTRA" + (" · adjuntá la foto del frasco" if foto else ""))
        if fila[0] != antes:
            marcados.append(ident)
    return marcados


def marcar(cfg):
    return {v["n"]: marcar_video(v, cfg.get("out") or cfg.get("titulo")) for v in cfg["videos"]}


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if not argv:
        print(__doc__)
        return 2
    p = Path(argv[0])
    cfg = json.loads(p.read_text(encoding="utf-8"))
    res = marcar(cfg)
    for n, ids in res.items():
        if ids:
            print(f"{n}: {len(ids)} b-roll con la misma persona del a-roll — {', '.join(ids)}")
    print(f"total: {sum(map(len, res.values()))} marcados")
    if "--seco" not in argv:
        p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
