# -*- coding: utf-8 -*-
"""tema_sesion.py — DE QUÉ TANDA O TEMA habla un texto (pedido de Leandro, paso del modelo, brief de un agente).

Fuente ÚNICA (18-11, «una tanda por sesión corta», Leandro «si a todo») de lo que antes estaba copiado en
`scripts/analisis/costo_total_renovada.py` (L75-77) y `scripts/analisis/costo_renovacion.py` (L81-83). Consumidores:
  · `costo_total_renovada.py` — atribución de costo por tanda (re-exporta TANDA/RANGO/OTRA_COSA/menciones/
    tandas_en_disco/_canon para `costo_clips_tropiezos.py`).
  · `costo_renovacion.py` — el costo de los docs (TANDA, OTRA_COSA).
  · `.claude/hooks/candados.py` — SESIÓN CORTA: lanzar EDICION/CORRECCION en una sesión que ya trabajó OTRA tanda o
    tema → relevo a chat nuevo (`huella`; y `tareas_edicion` para saber QUÉ lanza un Agent/Workflow).
  · `.claude/hooks/control_contexto.py` — SIN MANOS (18-11): la sesión principal que lanzó una EDICION/CORRECCION no
    corre editar.py/ffmpeg/`python -c` sobre la tanda (`tareas_edicion`).
Forma copiada de `costo_total_renovada.py` (los mismos regex, mudados acá sin cambiar los de antes).

    TANDA, RANGO            H<NN>/R<NN> y «H70-H73» (un H pegado a «R<NN>-» o «FOUNDER-» es etiqueta, no tanda)
    menciones(texto, validas) -> {canon}   sólo tandas que existen en disco (`tandas_en_disco()`); R76 = H29 (alias)
    TEMAS                   (etiqueta, regex, fuera) — fuera=True: NO es costo de una renovada (corta la herencia)
    OTRA_COSA               unión de los temas «fuera» (FOUNDER, Gonza, Zilvora… + 18-11: HERRAMIENTA, XC, Cola Flow)
    TRABAJO_SISTEMA         {HERRAMIENTA, XC, COLA FLOW}: trabajo sobre el sistema; ni el agente ni el paso del
                            coordinador que lo lanza se cargan a la tanda aunque la nombren («medido en H77»)
    temas(texto) -> {etiqueta}   incluye FLOW (generar en Google Flow: claude-in-chrome, mcp__cola-flow__, scripts/flow/
                            salvo desempacar_aroll/ordenar_ads). FLOW NO es «fuera»: es la etapa FLOW de la renovada.
    huella(leido, validas, objetivo, exentos) -> {etiqueta: n}   cuántos pedidos/pasos hablan de OTRA tanda o tema
    RE_TAREA                el rótulo «[TAREA: <TIPO> · <pieza>]» (era el de candados.py, mudado sin cambiarlo)
    tareas_edicion(texto, solo_primera=True) -> [«[TAREA: EDICION · …]»]   lo que LANZA un brief: el PRIMER rótulo de
                            los 3000 car. si es EDICION/CORRECCION (un brief HERRAMIENTA que cita uno no es edición; un
                            aviso «⚠ En paralelo…» antes del rótulo sí se salta: en H77 lo corrió al car. 911/1953 y
                            candados, que miraba 300, no lo vio) · solo_primera=False: todos (script de un Workflow)
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
DL = RAIZ.parent

TANDA = re.compile(r"(?<![A-Za-z0-9])(?:R(\d{2})|(?<!R\d\d-)(?<!FOUNDER-)H(\d{2}))(?![0-9])", re.I)
RANGO = re.compile(r"(?<![A-Za-z0-9])H(\d{2})\s*(?:-|–|a|al)\s*H(\d{2})(?![0-9])", re.I)
TEMAS = [
    ("FOUNDER", r"\bFOUNDER\b|\blejo\d|\badh\d|\bALEJO\b", True),
    ("GONZA", r"\bGONZA\b", True),
    ("VIDEOMM", r"videomm", True),
    ("ZILVORA", r"zilvora", True),
    ("MIMOPET", r"mimopet", True),
    ("HERRAMIENTA", r"\[TAREA:\s*HERRAMIENTA\b", True),
    ("XC", r"_recursos-xception|\bXCEPTION\b|(?-i:\bXC\b)", True),
    ("COLA FLOW", r"\bCola[ -]Flow\b", True),          # el MCP «mcp__cola-flow__…» no (eso es generar = FLOW)
    ("FLOW", r"claude-in-chrome|mcp__cola-flow__|flow\.google|\bGoogle Flow\b|"
             r"scripts[/\\]+flow[/\\]+(?!desempacar_aroll|ordenar_ads)", False),
]
_TEMAS_RX = [(e, re.compile(rx, re.I), fuera) for e, rx, fuera in TEMAS]
OTRA_COSA = re.compile("|".join(f"(?:{rx})" for _e, rx, fuera in TEMAS if fuera), re.I)
TRABAJO_SISTEMA = {"HERRAMIENTA", "XC", "COLA FLOW"}
_RECORDATORIO = re.compile(r"<system-reminder>[\s\S]*?</system-reminder>")
RE_TAREA = re.compile(r"\[TAREA:\s*([A-ZÁÉÍÓÚÑ_]+)\s*[·\-]\s*([^\]]*?)\s*\]")
TIPOS_EDICION = ("EDICION", "CORRECCION")
VENTANA_TAREA = 3000          # la misma ventana del medidor (`medidor_uso.RE_TAREA_TXT` sobre prompt[:3000])


def _es_edicion(m):
    return m.group(1).upper().replace("Ó", "O") in TIPOS_EDICION


def tareas_edicion(texto, solo_primera=True):
    """Los rótulos EDICION/CORRECCION que un brief LANZA (ver docstring del módulo)."""
    texto = str(texto or "")
    if not solo_primera:
        return [m.group(0) for m in RE_TAREA.finditer(texto) if _es_edicion(m)]
    m = RE_TAREA.search(texto[:VENTANA_TAREA])
    return [m.group(0)] if m and _es_edicion(m) else []


def _alias():
    try:
        if str(AQUI) not in sys.path:
            sys.path.insert(0, str(AQUI))
        import tanda_nombre
        return dict(getattr(tanda_nombre, "ALIAS_R_A_H", {}))
    except Exception:  # noqa: BLE001
        return {"R76": "H29", "R77": "H30"}


ALIAS = _alias()


def tandas_en_disco():
    s = set()
    for base in (DL, RAIZ / "guiones"):
        for p in base.iterdir():
            m = re.match(r"([RH]\d{2})(?![0-9])", p.name, re.I)
            if m:
                s.add(m.group(1).upper())
    s |= set(ALIAS)
    return s


def _canon(x):
    x = x.upper()
    return ALIAS.get(x, x)


def menciones(texto, validas):
    out = set()
    for m in RANGO.finditer(texto):
        a, b = int(m.group(1)), int(m.group(2))
        if 0 < b - a <= 6:
            out |= {f"H{n}" for n in range(a, b + 1)}
    for m in TANDA.finditer(texto):
        t = f"R{m.group(1)}" if m.group(1) else f"H{m.group(2)}"
        if t.upper() in validas:
            out.add(_canon(t))
    return out


def temas(texto):
    return {e for e, rx, _f in _TEMAS_RX if rx.search(texto or "")}


def huella(leido, validas, objetivo=(), exentos=()):
    """{etiqueta: n} — cuántos pedidos de Leandro y pasos con herramienta (`leido` = (ev, pasos) de
    `costo_total_renovada.leer`) hablan de OTRA tanda o de un tema (`temas`) SIN nombrar la tanda `objetivo`.
    Un evento que nombra el objetivo no cuenta (es trabajo de esa tanda); sin objetivo sólo cuentan los temas.
    Los recordatorios del sistema (<system-reminder>) que vienen pegados al pedido no son el pedido."""
    ev, pasos = leido
    objetivo, exentos = set(objetivo or ()), set(exentos or ())
    cuenta = {}
    for kind, x in ev:
        txt = _RECORDATORIO.sub("", x) if kind == "u" else "\n".join(pasos[x]["txt"])
        if not txt.strip():
            continue
        ts = menciones(txt, validas)
        if objetivo & ts:
            continue
        for e in ((ts if objetivo else set()) | temas(txt)) - exentos:
            cuenta[e] = cuenta.get(e, 0) + 1
    return cuenta
