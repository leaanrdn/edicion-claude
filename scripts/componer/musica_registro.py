# -*- coding: utf-8 -*-
"""musica_registro.py — qué música tiene MEZCLADA el entregable de una pieza (26-10, FOUNDER-H49).

`edit/_musica_mezclada.json` = {"archivo": "monton/X.WAV", "lufs": -32, "origen": "build|musica_cambiar", "ts": epoch}.
Lo escribe `editar.py` al terminar el paso `build` (la música que dijo el job.json en ESE momento) y `musica_cambiar.py`
al re-mezclar. Lo lee el gate `musica` de `cierre_pieza.py` (ROJO si ≠ `_edicion.json[pieza].music`).
Módulo importable: escribir(edit_dir, archivo, lufs, origen) · leer(edit_dir) · norm(nombre) · sincronizar_job(tanda_dir, pieza).
"""
import json
import time
from pathlib import Path

NOMBRE = "_musica_mezclada.json"


def norm(m):
    return str(m or "").replace("\\", "/").strip()


def escribir(edit_dir, archivo, lufs, origen):
    if not archivo:
        return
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


def sincronizar_job(tanda_dir, pieza, ed=None):
    """job.json ← `_edicion.json[pieza].music` (sólo la clave `music`; `music_lufs` no se toca). Devuelve (viejo, nuevo) si
    cambió algo, o None. No rehace el job (parche, como `parchar_job.py --musica`)."""
    tanda_dir = Path(tanda_dir)
    jf = tanda_dir / pieza / "edit" / "job.json"
    try:
        if ed is None:
            ed = json.loads((tanda_dir / "_edicion.json").read_text(encoding="utf-8"))
        quiere = norm((ed.get(pieza) or {}).get("music"))
        job = json.loads(jf.read_text(encoding="utf-8"))
    except Exception:
        return None
    if not quiere or norm(job.get("music")) == quiere:
        return None
    viejo = job.get("music")
    job["music"] = quiere
    tmp = jf.with_name(jf.name + ".tmp")
    tmp.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(jf)
    return viejo, quiere
