# -*- coding: utf-8 -*-
"""cartel_obligatorio.py — qué dice la ficha / el prellenado del CARTEL de una pieza (12-11, H74).

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun import cartel_obligatorio as CO
    CO.linea(ed, "ad2", hook)   -> "CARTEL OBLIGATORIO: …"   (ed = dict de `<T>/_edicion.json`; hook = TEXTO HOOK del guión o None)
    CO.tipo(ed, "ad1")          -> "caja negra letra blanca (d), arriba" | None   (`_diversificacion.carteles[<p>]`)
    CO.escrito(ed, "ad1")       -> "¿Pitido en el oído?" | None                    (`_edicion.json[<p>].cartel`, lista o texto)
    CO.FALTA                    -> el texto de cuando no hay cartel escrito

REGLA VIGENTE (reglas/SUBS-CARTELES-OVERLAYS.md § 29-10 20:2x, Leandro, TODAS las renovadas, FOUNDER incluido; pisa la de
28-09 «sin texto del doc → SIN cartel» que la ficha y el prellenado seguían citando): CARTEL / TEXTO ESTÁTICO EN TODOS LOS VIDEOS.
Texto = el TEXTO HOOK del guión, verbatim · si el guión no lo trae, lo ESCRIBE EL COORDINADOR en `_edicion.json[<p>].cartel`
antes de lanzar el editor. Tipo y posición VARÍAN por video: los decide el coordinador en
`_edicion.json[_diversificacion].carteles[<p>]` (diversidad de textos, 11-11). RÉPLICA: el arranque copia su referencia
(§ RÉPLICA 24-10: ref sin cartel al arranque → réplica sin cartel). SIN VOZ (text-stack/slideshow): el cartel es el texto fijo
de `<p>/slideshow.json`, no `_edicion.json`.
La usan: `scripts/guion/ficha_pieza.py` (`linea_cartel` = `linea`: sección «Guión» y DECISIONES auto) y
`scripts/guion/prellenar_edicion.py` (aviso ⛔ `FALTA` cuando ni el guión ni `_edicion.json` traen el texto).
Test: scripts/verificar/test_ficha_cartel.py.
"""
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

FALTA = "CARTEL OBLIGATORIO: falta texto → el coordinador lo completa en `_edicion.json`"
REGLA = "cartel / texto estático en TODOS los videos: SUBS-CARTELES-OVERLAYS § 29-10 20:2x; réplica: el arranque copia su ref"


def tipo(ed, pieza):
    """El tipo de cartel decidido para la pieza (`_edicion.json[_diversificacion].carteles[<p>]`) o None."""
    t = (((ed or {}).get("_diversificacion") or {}).get("carteles") or {}).get(pieza)
    return (str(t).strip() or None) if t else None


def escrito(ed, pieza):
    """El texto del cartel ya escrito en `_edicion.json[<p>].cartel` (lista de {texto, opts} o texto) en una línea, o None."""
    c = ((ed or {}).get(pieza) or {}).get("cartel")
    if isinstance(c, list):
        c = " / ".join(str(x.get("texto") if isinstance(x, dict) else x) for x in c if x)
    c = " ".join(str(c).split()) if c else ""
    return c or None


def linea(ed, pieza, hook=None):
    """UNA línea con el cartel de la pieza: de dónde sale el texto (o que falta) + el tipo decidido."""
    from comun import tipo_pieza
    if tipo_pieza.sin_voz(ed, pieza):
        s = "CARTEL OBLIGATORIO (pieza SIN VOZ): el texto fijo del text-stack en `slideshow.json` (no `_edicion.json`)"
    elif hook:
        s = f"CARTEL OBLIGATORIO: «{hook}» = TEXTO HOOK del guión, VERBATIM"
    elif escrito(ed, pieza):
        s = f"CARTEL OBLIGATORIO: el guión no trae TEXTO HOOK → ya completado en `_edicion.json`: «{escrito(ed, pieza)}»"
    else:
        s = "⛔ " + FALTA
    t = tipo(ed, pieza)
    s += f" · tipo decidido (`_diversificacion.carteles`): {t}" if t else \
        " · tipo: — sin decidir (el coordinador lo fija en `_edicion.json[_diversificacion].carteles`, varía por video)"
    return f"{s} ({REGLA})"

