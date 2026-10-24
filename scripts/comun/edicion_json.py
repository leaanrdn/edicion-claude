# -*- coding: utf-8 -*-
"""edicion_json.py — escritura ATÓMICA y con CANDADO de UNA clave de UNA pieza en `<tanda>/_edicion.json` (24-10, § G).

Varios editores escriben el MISMO `_edicion.json` en paralelo (una pieza cada uno). La regla vigente es «cada uno toca SÓLO
su entrada»; esto la hace segura: toma un candado (`_edicion.json.lock`, O_EXCL; uno de >60 s se considera huérfano), RELEE el
archivo adentro del candado (nadie pisa lo que otro escribió un segundo antes), cambia SÓLO `[pieza][clave]`, escribe un
temporal y lo mueve con `os.replace`. No reordena ni reformatea nada más (indent=1, ensure_ascii=False, como el resto).

    from comun import edicion_json as EJ
    EJ.actualizar(tanda, "ad2", "post_fx", lambda viejo: (viejo or []) + [paso])   # devuelve el valor nuevo
    EJ.poner(tanda, "ad2", "mv_zonas", [[0, 2.5, 790]])

`fn(viejo)` devuelve el valor nuevo; `None` BORRA la clave. Si el valor no cambia no se escribe (mtime intacto).
"""
import json
import os
import time
from pathlib import Path

HUERFANO_S = 60.0
ESPERA_MAX_S = 30.0


class CandadoOcupado(RuntimeError):
    pass


def _tomar(lock, espera_max=ESPERA_MAX_S):
    t0 = time.time()
    while True:
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, f"{os.getpid()} {time.strftime('%F %T')}".encode())
            os.close(fd)
            return
        except (FileExistsError, PermissionError):      # Windows: crear un archivo «pendiente de borrar» da PermissionError, no FileExists
            try:
                if time.time() - lock.stat().st_mtime > HUERFANO_S:
                    lock.unlink()                       # huérfano (proceso muerto)
                    continue
            except FileNotFoundError:
                continue
            except OSError:
                pass
            if time.time() - t0 > espera_max:
                raise CandadoOcupado(f"candado {lock.name} ocupado > {espera_max:g} s")
            time.sleep(0.05)


def actualizar(tanda, pieza, clave, fn, espera_max=ESPERA_MAX_S):
    """Cambia `[pieza][clave]` de `<tanda>/_edicion.json`. Devuelve el valor que quedó. `_edicion.json` debe existir."""
    ed = Path(tanda) / "_edicion.json"
    if not ed.exists():
        raise FileNotFoundError(f"no existe {ed}")
    lock = ed.with_name(ed.name + ".lock")
    _tomar(lock, espera_max)
    try:
        for intento in range(40):                       # el LECTOR también puede chocar con un os.replace de otro proceso
            try:
                E = json.loads(ed.read_text(encoding="utf-8"))
                break
            except (PermissionError, FileNotFoundError, ValueError):
                if intento == 39:
                    raise
                time.sleep(0.05)
        ent = E.get(pieza)
        if not isinstance(ent, dict):
            ent = {}
        nuevo = fn(ent.get(clave))
        antes = json.dumps(E, ensure_ascii=False, sort_keys=False)
        if nuevo is None:
            ent.pop(clave, None)
        else:
            ent[clave] = nuevo
        E[pieza] = ent
        if json.dumps(E, ensure_ascii=False, sort_keys=False) != antes:
            tmp = ed.with_name(f"{ed.name}.tmp-{os.getpid()}")
            tmp.write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
            for intento in range(40):                   # Windows: un lector (otro editor, el antivirus) puede tener el archivo abierto un instante
                try:
                    os.replace(tmp, ed)
                    break
                except PermissionError:
                    if intento == 39:
                        raise
                    time.sleep(0.05)
        return nuevo
    finally:
        try:
            lock.unlink()
        except OSError:
            pass


def poner(tanda, pieza, clave, valor, espera_max=ESPERA_MAX_S):
    return actualizar(tanda, pieza, clave, lambda _v: valor, espera_max)
