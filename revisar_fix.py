# -*- coding: utf-8 -*-
"""revisar_fix.py — el control del FIX DICT, que es el paso que más veneno mete.

    python revisar_fix.py <…/adN/edit/job.json> [--karaoke-color &H003CFF] [--aplicar]

`armar_job.py` deduce los reemplazos alineando transcript↔guión, y **un fix se aplica a TODAS las
apariciones del token**. Dos formas de envenenar el creativo entero, las dos ya vistas:

- **COLISIÓN**: el guión usa esa misma palabra en otro lado, legítimamente. `mientras→mentra`
  convirtió «funciona mientras suena» en «funciona mentra suena» (R34-c7), y `parece→aparece`
  habría hecho «y aparece propio» de «y parece propio».
- **CAJA**: el reemplazo viene capitalizado porque la palabra abría una oración, y aplicado a otra
  aparición deja una mayúscula en el medio — «Lo que **E**scuchás no es un daño».

Este control los busca comparando cada fix contra el texto de los bloques del propio job. En seco
avisa; con `--aplicar` saca los colisionados y baja la caja de los otros.
"""
import argparse
import json
import re
from pathlib import Path


def revisar(job_path, color=None, aplicar=False):
    p = Path(job_path)
    j = json.loads(p.read_text(encoding="utf-8"))
    guion = " ".join(t["g"] for t in j["takes"])
    bajo = guion.lower()
    fuera, recaja = [], []

    for k, v in list(j["fix"].items()):
        if k == v.lower() or not re.search(r"\b" + re.escape(k) + r"\b", bajo):
            continue                                  # no toca este guión: inofensivo
        # ¿el guión usa ese token en algún lado? entonces el fix lo rompería.
        # ⛔ 2026-08-21: esto buscaba en `guion` (con mayúsculas) y las claves del dict son SIEMPRE
        # minúsculas, así que **un token que abre oración era invisible**: `mientras→mentra` pasó
        # limpio en la c9 porque el guión escribe «**M**ientras el nervio siga…». Es exactamente
        # el caso que documenta R34-c7, o sea el que este control existe para atrapar.
        # Las correcciones de PURA CAJA (`melisa→Melisa`, `b12→B12`) ya salieron arriba por
        # `k == v.lower()`, así que buscar sin distinguir mayúsculas no las marca de más.
        if re.search(r"\b" + re.escape(k) + r"\b", bajo):
            fuera.append(f"{k!r}->{v!r}")
            if aplicar:
                del j["fix"][k]
            continue
        # el token no está tal cual, pero el reemplazo puede venir capitalizado de más
        if v[:1].isupper() and not re.search(r"(?:^|[.:;!?]\s+|\"\s*)" + re.escape(v), guion):
            recaja.append(f"{k!r}: {v!r} -> {v.lower()!r}")
            if aplicar:
                j["fix"][k] = v[0].lower() + v[1:]

    if color:
        j["karaoke_color"] = color
    if aplicar:
        p.write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")

    nom = p.parent.parent.name
    print(f"  {nom}: colisiones {fuera or 'ninguna'} · caja {recaja or 'ok'}"
          + (f" · karaoke {color}" if color else "") + ("  [aplicado]" if aplicar else "  [en seco]"))
    return len(fuera) + len(recaja)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("job"); ap.add_argument("--karaoke-color"); ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    revisar(a.job, a.karaoke_color, a.aplicar)
