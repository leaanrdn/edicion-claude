# -*- coding: utf-8 -*-
"""musica_registro.py — qué música tiene MEZCLADA el entregable de una pieza (26-10, FOUNDER-H49).

`edit/_musica_mezclada.json` = {"archivo": "monton/X.WAV", "lufs": -32, "origen": "build|musica_cambiar", "ts": epoch}.
Lo escribe `editar.py` al terminar el paso `build` (la música que dijo el job.json en ESE momento) y `musica_cambiar.py`
al re-mezclar. Lo lee el gate `musica` de `cierre_pieza.py` (ROJO si ≠ `_edicion.json[pieza].music`).
Módulo importable: escribir(edit_dir, archivo, lufs, origen) · leer(edit_dir) · norm(nombre) · sincronizar_job(tanda_dir, pieza)
· cancion_mezclada(edit_dir).
28-10 (H66 errores A3): un build SIN música también se anota (`"archivo": ""`; antes no se escribía y quedaba el registro de
un build anterior CON canción: H66 ad4/ad5/ad6) y `sincronizar_job` respeta `"music": ""` (o `quiere=""` de un cuerpo/hook
FOUNDER suelto): saca la canción del job.
"""
import json
import time
from pathlib import Path

NOMBRE = "_musica_mezclada.json"


def norm(m):
    return str(m or "").replace("\\", "/").strip()


def escribir(edit_dir, archivo, lufs, origen):
    try:
        (Path(edit_dir) / NOMBRE).write_text(json.dumps(
            {"archivo": norm(archivo), "lufs": lufs, "origen": origen, "ts": time.time()}, ensure_ascii=False, indent=1),
            encoding="utf-8")
    except OSError:
        pass


def leer(edit_dir):
    try:
        return json.loads((Path(edit_dir) / NOMBRE).read_text(encoding="utf-8"))
    except Exception:
        return None


def cancion_mezclada(edit_dir):
    """28-10: (canción, de dónde) que la pieza tiene o tendrá MEZCLADA; ("", "") = ninguna. `job.json` con canción manda (la
    próxima mezcla la usa); si no, el registro, salvo que sea más viejo que el último build (`spine.wav`): hasta el 28-10 un
    build sin música no reescribía el registro. Lo usan el gate `musica` (cuerpo/hook suelto) y `hook_mas_cuerpo --cuerpo`."""
    e = Path(edit_dir)
    try:
        job = norm(json.loads((e / "job.json").read_text(encoding="utf-8")).get("music"))
    except Exception:
        job = ""
    if job:
        return job, "job.json"
    reg = leer(e) or {}
    arch = norm(reg.get("archivo"))
    if not arch:
        return "", ""
    sp = e / "spine.wav"
    try:
        ts = float(reg.get("ts") or (e / NOMBRE).stat().st_mtime)
        if sp.exists() and sp.stat().st_mtime > ts + 1:
            return "", ""          # registro de un build ANTERIOR (el último build mezcló sin música)
    except OSError:
        pass
    return arch, NOMBRE


def sincronizar_job(tanda_dir, pieza, ed=None, quiere=None):
    """job.json ← `_edicion.json[pieza].music` (sólo la clave `music`; `music_lufs` no se toca). `quiere` (p. ej. "" para un
    cuerpo/hook FOUNDER suelto) pisa a `_edicion.json`. Devuelve (viejo, nuevo) si cambió algo, o None. No rehace el job
    (parche, como `parchar_job.py --musica`)."""
    tanda_dir = Path(tanda_dir)
    jf = tanda_dir / pieza / "edit" / "job.json"
    try:
        if quiere is None:
            if ed is None:
                ed = json.loads((tanda_dir / "_edicion.json").read_text(encoding="utf-8"))
            pz = ed.get(pieza) or {}
            # 28-10: `"music": ""` explícito = SIN música (antes se ignoraba y el job conservaba la canción del default)
            quiere = "" if ("music" in pz and not norm(pz.get("music"))) else (norm(pz.get("music")) or None)
        else:
            quiere = norm(quiere)
        job = json.loads(jf.read_text(encoding="utf-8"))
    except Exception:
        return None
    if quiere is None or norm(job.get("music")) == quiere:
        return None
    viejo = job.get("music")
    job["music"] = quiere
    tmp = jf.with_name(jf.name + ".tmp")
    tmp.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(jf)
    return viejo, quiere
