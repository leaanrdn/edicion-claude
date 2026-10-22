# -*- coding: utf-8 -*-
"""first_pitido.py — la carpeta `pitido/first pitido/` del banco = los clips que MÁS IMPACTO tienen para transmitir el
pitido (curada por Leandro 08-10). Son COPIAS de clips que ya viven en `oido/…` y `pitido/…` (algunas re-exportadas).

- `alias(G, L)`: cada clip de la carpeta sin entrada propia en el índice hereda la del clip del MISMO nombre de otra
  carpeta («x - copia.mp4» = «x.mp4»), marcada `_alias_de`; devuelve las claves originales que quedan SOMBREADAS (el
  mismo clip no se ofrece dos veces: gana la ruta de first pitido). Lo llama `elegir_broll.py` al cargar el índice, así
  lo que Leandro agregue a la carpeta se toma solo.
- `es_first(clave)`: True si la clave está en la carpeta.
- CLI: `python scripts/banco/first_pitido.py` (informe) · `--aplicar` (graba los alias en `_INDICE_GEMINI.json` y
  `_INDICE_LOCAL.json`, idempotente; para los lectores que no pasan por `elegir_broll`: banco_para_doc, clip_info…).
  Los que no tienen original del mismo nombre se listan para `indexar_local.py --clips` + `indexar_gemma_local.py --solo`.
"""
import json
import re
import sys
from pathlib import Path

BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")
CARPETA = "pitido/first pitido/"


def _base(nombre):
    s = Path(nombre).stem.lower()
    return re.sub(r"\s*-\s*copia(\s*\(\d+\))?$", "", s).strip()


def claves():
    d = BANCO / CARPETA
    if not d.exists():
        return []
    return sorted(str(p.relative_to(BANCO)).replace("\\", "/") for p in d.rglob("*.mp4"))


def es_first(k):
    return str(k).replace("\\", "/").startswith(CARPETA)


def resolver(ruta):
    """Ruta (absoluta o relativa al banco) que ya no existe porque Leandro MOVIÓ el clip a first pitido (08-10:
    `pitido/ugc/r68-ad1_orange-light-pulsing-in-ear`, `r68-ad6_sound-waves-pulse-from-ear`, `adulto__r64-c7_hombre-overlay`)
    → la ruta nueva; si existe o no está en la carpeta, la devuelve igual."""
    p = Path(ruta)
    if not p.is_absolute():
        p = BANCO / p
    if p.exists():
        return Path(ruta)
    for k in claves():
        if _base(k) == _base(p.name):
            return BANCO / k
    return Path(ruta)


def alias(G, L):
    """Completa G y L (en memoria) con los clips de first pitido; devuelve (sombreadas, sin_original)."""
    fk = claves()
    por_base = {}
    for k in set(G) | set(L):
        if not es_first(k) and not k.startswith(("_DESCARTADOS", "_DUPLICADOS")):
            por_base.setdefault(_base(k), []).append(k)
    sombra, sin = set(), []
    for k in fk:
        origs = sorted(por_base.get(_base(k), []))
        if not origs:
            if k not in G and k not in L:
                sin.append(k)
            continue
        o = origs[0]
        sombra.update(origs)
        for idx in (G, L):
            if k not in idx and isinstance(idx.get(o), dict):
                idx[k] = dict(idx[o], _alias_de=o)
    return sombra, sin


def main():
    a = sys.argv[1:]
    fg, fl = BANCO / "_INDICE_GEMINI.json", BANCO / "_INDICE_LOCAL.json"
    G = json.loads(fg.read_text(encoding="utf-8"))
    L = json.loads(fl.read_text(encoding="utf-8"))
    n0 = (len(G), len(L))
    sombra, sin = alias(G, L)
    print(f"first pitido: {len(claves())} clips · {len(sombra)} originales sombreados · "
          f"nuevos en el índice: {len(G) - n0[0]} Gemini, {len(L) - n0[1]} local")
    for k in sin:
        print(f"  ⚠ sin original del mismo nombre (indexar): {k}")
    if "--aplicar" in a:
        if len(G) != n0[0]:
            fg.write_text(json.dumps(G, ensure_ascii=False, indent=1), encoding="utf-8")
        if len(L) != n0[1]:
            fl.write_text(json.dumps(L, ensure_ascii=False, indent=0), encoding="utf-8")
        print("grabado" if (len(G), len(L)) != n0 else "nada que grabar")


if __name__ == "__main__":
    main()
