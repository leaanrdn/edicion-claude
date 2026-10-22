# -*- coding: utf-8 -*-
"""Mapea los clips MUDOS de una pieza animada a sus prompts, por el NOMBRE DE ARCHIVO.

    python mapear_mudos.py <carpeta de clips> <doc de bloques>.md <N del creativo>

POR QUÉ EXISTE (Leandro, 2026-08-11): *«¿cómo identificás qué clip corresponde a cada prompt? si
te fijás, Veo 3.1 da pista con los nombres de los archivos, cada nombre tiene que ver con lo puesto
en los prompts»*. En un a-roll el clip se mapea por **diálogo** (`armar_job.py`); en una pieza
animada **no hay diálogo** —los clips son mudos— y el único dato es el nombre, que Veo arma
parafraseando la línea `Acción:` del prompt. `Golden_wave_pulses_near_ear` sale de
*«Slow push-in toward the ear while the golden wave pulses once»*.

⚠ CONSECUENCIA PARA EL PROMPTEO: **dos clips no pueden compartir la descripción de movimiento.**
Si dos prompts dicen «slow push-in», Veo les pone nombres casi iguales y el mapeo se vuelve
adivinanza. La acción distinta no es sólo ritmo: es lo que hace identificable al archivo.
"""
import re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
VACIAS = {"the", "a", "an", "of", "on", "in", "to", "and", "as", "at", "with", "into", "over",
          "from", "by", "its", "it", "camera", "shot", "slow", "very", "no", "text", "dialogue"}


def fichas(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return {w for w in re.split(r"[^a-z]+", s) if len(w) > 2 and w not in VACIAS}


def raiz(w):                      # travels/traveling/travelling -> travel
    for suf in ("ling", "ing", "ies", "es", "s", "ed"):
        if len(w) > 5 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def puntaje(a, b):
    A, B = {raiz(x) for x in a}, {raiz(x) for x in b}
    return len(A & B) / max(1, min(len(A), len(B)))


def main(carpeta, doc, n):
    clips = sorted(p for p in Path(carpeta).glob("*.mp4"))
    txt = Path(doc).read_text(encoding="utf-8")
    sec = re.split(r"^## ", txt, flags=re.M)
    bloque = next((s for s in sec if s.lstrip().startswith(str(n) + " ")), None)
    if not bloque:
        sys.exit(f"no encontré el creativo {n} en {doc}")
    # (nombre del clip en el doc, línea de acción del prompt de Veo)
    prompts = []
    for m in re.finditer(r"### ▸ Clip \*\*(\d+ · [^*]+)\*\*.*?`Veo 3\.1:` `([^`]+)`", bloque, re.S):
        prompts.append((m.group(1).strip(), m.group(2).strip()))
    if not prompts:
        sys.exit("no encontré prompts `Veo 3.1:` — ¿es la pieza animada?")

    pares = [(puntaje(fichas(c.stem), fichas(a)), c, nom, a)
             for c in clips for nom, a in prompts]
    pares.sort(key=lambda x: -x[0])
    usados_c, usados_p, asig = set(), set(), {}
    for s, c, nom, a in pares:
        if c in usados_c or nom in usados_p or s <= 0:
            continue
        usados_c.add(c); usados_p.add(nom); asig[nom] = (c, s)

    print(f"{len(clips)} clips · {len(prompts)} prompts\n")
    flojos = []
    for nom, _ in prompts:
        if nom in asig:
            c, s = asig[nom]
            marca = "  <-- FLOJO, verificá a ojo" if s < 0.34 else ""
            if marca:
                flojos.append(nom)
            print(f"  {nom[:44]:<44} {s:4.2f}  {c.name[:52]}{marca}")
        else:
            flojos.append(nom)
            print(f"  {nom[:44]:<44}  ——  SIN CLIP")
    sobran = [c.name for c in clips if c not in usados_c]
    if sobran:
        print("\n  clips sin prompt (tomas repetidas o de más):")
        for x in sobran:
            print(f"    {x}")
    print(f"\n{len(asig)}/{len(prompts)} mapeados" + (f" · {len(flojos)} a verificar" if flojos else ""))
    return 1 if len(asig) < len(prompts) else 0


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3]))
