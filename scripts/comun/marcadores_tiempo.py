# -*- coding: utf-8 -*-
"""marcadores_tiempo.py — `HOOK_FIN` y compañía en las opts de un cartel → segundos del armado (18-11, HERRAMIENTA «sin rojo»).

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun import marcadores_tiempo as MT
    MT.secciones(edit)              -> {"HOOK": (0.0, 4.43), "PRODUCTO": (4.43, 28.5), "PRODUCTO_1": (4.43, 9.40), …}
    MT.resolver("--desde 0 --hasta HOOK_FIN", edit) -> ("--desde 0 --hasta 4.430", [])        (faltan = [] → todo resuelto)
    MT.resolver("--hasta CUERPO_FIN", edit)         -> ("--hasta CUERPO_FIN", ["CUERPO_FIN (no hay sección …)"])

⛔ POR QUÉ EXISTE: en H77 (15-11) el coordinador dejó `"--hasta HOOK_FIN"` en `_edicion.json[<p>].cartel[].opts` para que el
editor lo cambiara «por el fin del bloque HOOK»; nadie lo cambió y `texto_pantalla.py` cayó 3 veces con rc=2 («invalid float
value: 'HOOK_FIN'», `H77/_logs/texto_pantalla.log`). Ahora el marcador es parte del idioma: `<SECCIÓN>_INI` / `<SECCIÓN>_FIN`
= dónde arranca / termina esa sección en el armado (`edit/timeline.json` out0/out1 de los takes cuyo `seccion` en
`edit/job.json` es esa, alineados por índice como en `aire_bloques.py`). «PRUEBA SOCIAL 1» responde a `PRUEBA_SOCIAL_1_FIN`
y a `PRUEBA_SOCIAL_FIN` (todas las partes); «HOOK + DOLOR» responde a las dos. Lo que no se puede resolver NO se inventa:
vuelve en `faltan` y el que llama frena ANTES de `texto_pantalla.py` con el mensaje.
La usan: `editar.py` (paso `cartel`, las 3 cadenas de texto_pantalla) y `scripts/componer/cartel_auto.py` (`resolver`).
Forma copiada de `scripts/comun/cartel_obligatorio.py` (módulo chico de `comun`, funciones puras + docstring de uso).
Test: scripts/verificar/test_sin_rojo_1811.py placeholder.
"""
import json
import re
from pathlib import Path

MARCA = re.compile(r"\b([A-Z][A-Z0-9_]*?)_(INI|FIN)\b")
TIEMPO = re.compile(r"--(desde|hasta)\s+(\S+)")


def _nombres(seccion):
    """«PRUEBA SOCIAL 1» → ["PRUEBA_SOCIAL_1", "PRUEBA_SOCIAL"]; «HOOK + DOLOR» → ["HOOK", "DOLOR"]."""
    out = []
    for parte in str(seccion or "").upper().split("+"):
        p = re.sub(r"[^A-Z0-9ÁÉÍÓÚÑ]+", "_", parte.strip()).strip("_")
        if not p:
            continue
        out.append(p)
        base = re.sub(r"_\d+$", "", p)
        if base != p:
            out.append(base)
    return out


def secciones(edit):
    """{NOMBRE: (ini, fin)} en segundos del armado; {} si falta el job o el timeline o no se alinean."""
    edit = Path(edit)
    try:
        job = json.loads((edit / "job.json").read_text(encoding="utf-8"))
        tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    jt, tt = job.get("takes") or [], tl.get("takes") or []
    if not jt or len(jt) != len(tt):
        return {}
    res = {}
    for j, t in zip(jt, tt):
        if "out0" not in t or "out1" not in t:
            continue
        for n in _nombres(j.get("seccion")):
            a, b = res.get(n, (t["out0"], t["out1"]))
            res[n] = (min(a, t["out0"]), max(b, t["out1"]))
    return res


def resolver(texto, edit):
    """(texto con cada `<SECCIÓN>_INI|_FIN` cambiado por sus segundos, [marcadores que no se pudieron resolver])."""
    s = str(texto or "")
    if not MARCA.search(s) and not TIEMPO.search(s):
        return s, []
    sec = secciones(edit) if MARCA.search(s) else {}
    faltan = []

    def _uno(m):
        n, lado = m.group(1), m.group(2)
        if n in sec:
            return f"{sec[n][0 if lado == 'INI' else 1]:.3f}"
        disp = ", ".join(sorted(sec)) or "ninguna: falta edit/timeline.json (el build no corrió) o el job no trae `seccion`"
        faltan.append(f"{m.group(0)} (secciones del armado: {disp})")
        return m.group(0)

    s = MARCA.sub(_uno, s)
    # «--hasta HASTA» (H77 ad4, 3 rc=2 más): un tiempo que no es número ni marcador también frena con su nombre
    for flag, v in TIEMPO.findall(s):
        if not MARCA.fullmatch(v):
            try:
                float(v)
            except ValueError:
                faltan.append(f"--{flag} {v} (no es un número ni un marcador `<SECCIÓN>_INI|_FIN`)")
    return s, faltan
