# -*- coding: utf-8 -*-
"""Apertura POR PIEZA (§26, Leandro 24-10): traduce `_edicion.json[<pieza>].apertura` a flags de `fx_pass.py`.

Regla: reglas/TRANSICIONES-RITMO-SONIDO.md (24-10) — la apertura del cuadro 0 VARÍA por video: zoom-in borroso · zoom-out ·
corte seco · whip · SIN apertura; NO va cuando el arranque trae su propio formato (split, texto detrás, inserts, b-roll full);
el whoosh suena SÓLO donde hay apertura; la réplica copia la de su referencia.

Declaración (en `_edicion.json[adN]`):
  "apertura": "zoom_in_borroso" | "zoom_out" | "corte_seco" | "whip" | "sin"      (o {"tipo": "…"})
  "arranque_formato": "split" | "texto_detras" | "inserts" | "broll_full"          (opcional: fuerza «sin»)
SIN la clave `apertura` NO se agrega ningún flag: queda el comportamiento de HOY (fx_pass --apertura agresiva + whoosh).

Tipos -> flags de fx_pass:
  zoom_in_borroso  --apertura agresiva            (el actual: arranca cerrado y borroso, 300 ms; whoosh)
  zoom_out         --apertura estandar            (zoom-out 1,20x en 4 cuadros; whoosh)
  corte_seco       --apertura off                 (sin movimiento; queda el whoosh como golpe del corte)   [CONFIRMAR con Leandro]
  whip             --apertura whip                (barrido horizontal borroso de 6 cuadros; whoosh)   [requiere fx_pass con `whip`]
  sin              --apertura off --sin-whoosh    (nada: ni movimiento ni sonido)                       [requiere fx_pass con --sin-whoosh]
"""
TIPOS = ("zoom_in_borroso", "zoom_out", "corte_seco", "whip", "sin")
ARRANQUES_PROPIOS = ("split", "texto_detras", "inserts", "broll_full")
ALIAS = {"zoom-in": "zoom_in_borroso", "zoom_in": "zoom_in_borroso", "zoom-out": "zoom_out", "zoom_out": "zoom_out",
         "agresiva": "zoom_in_borroso", "estandar": "zoom_out", "seco": "corte_seco", "corte-seco": "corte_seco",
         "ninguna": "sin", "off": "sin", "none": "sin"}
FLAGS = {
    "zoom_in_borroso": ["--apertura", "agresiva"],
    "zoom_out": ["--apertura", "estandar"],
    "corte_seco": ["--apertura", "off"],
    "whip": ["--apertura", "whip"],
    "sin": ["--apertura", "off", "--sin-whoosh"],
}


def tipo_de(valor, arranque_formato=None):
    """-> (tipo|None, aviso|None). None = no declarada (comportamiento de hoy)."""
    if isinstance(valor, dict):
        valor = valor.get("tipo")
    t = None
    if valor not in (None, "", False):
        t = ALIAS.get(str(valor).strip().lower().replace(" ", "_"), str(valor).strip().lower().replace(" ", "_"))
        if t not in TIPOS:
            raise ValueError("apertura «%s» no existe; válidas: %s" % (valor, ", ".join(TIPOS)))
    if arranque_formato and str(arranque_formato).strip().lower() in ARRANQUES_PROPIOS:
        if t and t != "sin":
            return "sin", "apertura «%s» ignorada: el arranque trae su propio formato (%s) -> sin apertura" % (t, arranque_formato)
        return "sin", None
    return t, None


def flags_apertura(valor, arranque_formato=None):
    """-> (lista de flags para fx_pass, aviso|None). Lista vacía = no declarada (nada cambia)."""
    t, aviso = tipo_de(valor, arranque_formato)
    return (list(FLAGS[t]) if t else []), aviso
