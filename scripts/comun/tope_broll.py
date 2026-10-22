# -*- coding: utf-8 -*-
"""tope_broll.py — UN solo lugar para el tope de duración de un b-roll en pantalla (Leandro 07-10).

⛔ NINGÚN B-ROLL > 2,2 s EN PANTALLA, siempre (Leandro 10-10: promedio ~1,9 s; pisa el 3,0 del 07-10 y el 4 viejo). Cuenta todo clip a pantalla completa, cutaway,
plano de un split y fondo de pantalla verde; la ENDCARD queda afuera. Si un tramo pide más, se agrega un 2.º clip.
Los topes más estrictos siguen: ~2,5 s sobre a-roll (`broll_vs_reglas.py` B3), 2,5 s en rehook.

⛔ CLIP DE PERSONA CAMINANDO → máx. 2,0 s (Leandro 08-10, R70-ad1 0:15 `Man_walking_toward_camera_smiling`, 4 s:
«muy monótono, no pasa mucho»). Se detecta por el NOMBRE del clip («walk», «camin») o por la DESCRIPCIÓN del índice del
banco («camina…»); vale para todo tipo de video (a-roll, VO, slideshow). Si el tramo pide más, otro clip.
"""
import json
import re
from pathlib import Path

TOPE_BROLL_S = 2.2          # Leandro 10-10: promedio ~1,9 s, tope 2,2 s (pisa 3,0)
TOPE_CAMINANDO_S = 2.0
TOLERANCIA_S = 0.04          # 1 cuadro a 30 fps de redondeo (2,233 s se acepta como 2,2)
_ENDCARD = ("endcard", "placa_publicitaria", "placa publicitaria", "animar_endcard")
_CAMINA = re.compile(r"walk|camin|strol", re.I)
_BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")
_DESC = None                 # basename → descripción (índice Gemini del banco), se carga una vez


def es_endcard(nombre):
    n = str(nombre or "").lower()
    return any(k in n for k in _ENDCARD)


def _descripcion(nombre):
    global _DESC
    if _DESC is None:
        _DESC = {}
        try:
            g = json.loads((_BANCO / "_INDICE_GEMINI.json").read_text(encoding="utf-8"))
            for k, v in g.items():
                if isinstance(v, dict):
                    _DESC[Path(k).name.lower()] = v.get("descripcion") or ""
        except (OSError, ValueError):
            pass
    return _DESC.get(Path(str(nombre or "").replace("\\", "/")).name.lower(), "")


def es_caminando(nombre, desc=None):
    """True si el clip es de una persona CAMINANDO (nombre o descripción del índice)."""
    if es_endcard(nombre):
        return False
    d = desc if desc is not None else _descripcion(nombre)
    d = re.split(r"\bmientras\b", d or "", maxsplit=1)[0]   # sólo el sujeto principal («…árbol… mientras dos personas caminan al fondo» no)
    return bool(_CAMINA.search(Path(str(nombre or "")).name) or _CAMINA.search(d))


def tope_para(nombre="", desc=None):
    """Tope en segundos para el clip `nombre`: 2,0 si es persona caminando, si no 2,2 (`TOPE_BROLL_S`)."""
    return TOPE_CAMINANDO_S if es_caminando(nombre, desc) else TOPE_BROLL_S


def excede(dur, nombre="", desc=None):
    """True si el b-roll de `dur` segundos (clip `nombre`) viola su tope; la endcard queda afuera."""
    return dur > tope_para(nombre, desc) + TOLERANCIA_S and not es_endcard(nombre) and not es_captura_fondo(nombre)


def es_captura_fondo(nombre):
    """12-10 (FOUNDER H25): `fondo_captura*.mp4` = la CAPTURA de una reseña (PNG) a pantalla completa con el resaltado,
    generada por `captura_resaltada.py`; es el fondo de todo el hook, NO un clip de b-roll → fuera del tope."""
    return Path(str(nombre or "").replace("\\", "/")).name.lower().startswith("fondo_captura")
