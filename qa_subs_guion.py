# -*- coding: utf-8 -*-
"""Diff palabra por palabra del GUIÓN contra lo que va a quedar en el CARTEL.

Corre entre el build y `subs.py`, y es el último control antes de quemar los subtítulos.
`armar_job.py` propone el fix dict mirando transcript↔guión, pero su umbral fonético deja pasar
cosas que suenan igual y se escriben distinto —la tilde del voseo, «Ginkgo» oído como «cinco»,
la marca partida en dos tokens—. Esto aplica el diccionario del job sobre el `timeline.json` y
muestra **lo que quedaría escrito** frente a lo que el bloque dice.

Lo que aparece es de dos clases y NO se tratan igual:

· **suena IGUAL y se escribe distinto** → error de Whisper. Si es UN token, va al `fix` del job;
  si cambia la cantidad de palabras, o la palabra suelta es ambigua (aparece bien en otro lado
  de la pieza), va parcheado en el `timeline.json` **por secuencia de texto, nunca por tiempo**.
· **suena DISTINTO** → es lo que se dijo en cámara. **Se ADOPTA** en el doc/guión, no se
  "arregla": el clip ya está filmado [[clips-distintos-vs-bloques]].

⚠ La clave del fix se arma EXACTAMENTE como la arma `subs.py`: minúscula y sin puntuación, pero
**CON TILDES**. En una versión anterior yo pelaba la tilde acá antes de buscar en el diccionario,
así que `garantías→garantía` no enganchaba nunca y el diff reportaba un desajuste que en el video
no existía — un gate mintiendo sobre su propio trabajo [[gates-ciegos-y-gates-que-mienten]]. Las
tildes se pelan **sólo** para comparar guión contra cartel, que es otra cosa.

    python qa_subs_guion.py "<proyecto>" <guion.md> 6 7 8
    python qa_subs_guion.py "<proyecto>" <guion.md>          # todos los adN que tengan timeline
"""
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# ⚠ `subs.py` convierte los números escritos a CIFRA al quemar («siete» → «7», «sesenta» → «60»).
# El timeline conserva la palabra, así que midiendo sólo ahí el gate hacía las dos cosas mal:
# **reportaba** como diferencia los números que Whisper ya traía en cifra —seis por corrida, el
# ruido que entrena a ignorar el gate— y **no veía** los que subs.py convierte después. Se aplica
# la misma tabla a los dos lados. Se importa del motor, no se copia, para que no se desincronice.
# ⚠ Se LEE del archivo, no se importa: `subs.py` corre al importarse (parsea argv) y el import
# fallaba en silencio cayendo al respaldo — un gate midiendo con una tabla vieja sin decirlo.
NUM = {}
try:
    _s = (Path.home() / ".claude" / "skills" / "edicion-aroll" / "subs.py").read_text(
        encoding="utf-8")
    _m = re.search(r"^NUM\s*=\s*\{(.*?)\}", _s, re.S | re.M)
    NUM = dict(re.findall(r'"([^"]+)"\s*:\s*"([^"]+)"', _m.group(1))) if _m else {}
except Exception:
    pass
if not NUM:
    NUM = {"dos": "2", "tres": "3", "cuatro": "4", "cinco": "5", "seis": "6", "siete": "7",
           "ocho": "8", "nueve": "9", "diez": "10"}
    print("  ~ no pude leer la tabla NUM de subs.py: uso el respaldo (puede estar vieja)")

# Los que NO convierte subs.py pero **Whisper ya transcribe en cifra**: para el gate dan lo mismo,
# porque en los dos casos el cartel termina mostrando el número.
NUM = {**NUM, "uno": "1", "once": "11", "doce": "12", "trece": "13", "catorce": "14",
       "quince": "15", "veinte": "20", "treinta": "30", "cuarenta": "40", "cincuenta": "50",
       "sesenta": "60", "setenta": "70", "ochenta": "80", "noventa": "90", "cien": "100"}


def pelar(w):
    """Sólo para COMPARAR: minúscula, sin tildes, sin puntuación, y el número en CIFRA
    (que es como lo va a quemar `subs.py`)."""
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn").strip(".,¿?¡!:;\"“”…—-")
    return NUM.get(w, w)


def bloques(guion, n):
    """Las palabras del guión de la pieza n, en orden, sin los rótulos de hablante."""
    ms = list(re.finditer(r"^## (\d+)\s*·", guion, re.M))
    try:
        i = next(k for k, m in enumerate(ms) if m.group(1) == str(n))
    except StopIteration:
        return None
    sec = guion[ms[i].start(): ms[i + 1].start() if i + 1 < len(ms) else len(guion)]
    # ⚠ Los rótulos de hablante de un dualcast van INLINE («VO: ¿…? / A: …»), no sólo al
    # principio de la línea. Anclando el regex en `^` quedaban adentro del guión y el diff
    # marcaba `VO: -> —` en cada turno: un gate ensuciando su propia salida justo en el formato
    # que más turnos tiene [[gates-ciegos-y-gates-que-mienten]].
    txt = " ".join(re.sub(r"\b(VO|A|B):", " ", l.split("`", 2)[-1]).replace("/", " ")
                   for l in sec.splitlines() if l.startswith("`["))
    return [p for p in txt.split() if pelar(p)]


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__.strip().splitlines()[-2].strip())
    P, G = Path(sys.argv[1]), Path(sys.argv[2])
    guion = G.read_text(encoding="utf-8")
    ns = [int(a) for a in sys.argv[3:]]
    if not ns:
        ns = sorted(int(re.search(r"\d+", d.name).group()) for d in P.iterdir()
                    if d.is_dir() and re.fullmatch(r"(ad|c)\d+", d.name, re.I)
                    and (d / "edit" / "timeline.json").exists())
    hallazgos = 0
    for n in ns:
        # la carpeta puede llamarse `adN` o `cN`: se prueban las dos antes de decir que no hay
        E = next((P / f"{p}{n}" / "edit" for p in ("ad", "c")
                  if (P / f"{p}{n}" / "edit" / "timeline.json").exists()), P / f"ad{n}" / "edit")
        if not (E / "timeline.json").exists():
            print(f"===== ad{n}/c{n}: sin timeline (¿falta el build?)")
            continue
        job = json.loads((E / "job.json").read_text(encoding="utf-8"))
        fix = job.get("fix", {})
        tl = json.loads((E / "timeline.json").read_text(encoding="utf-8"))
        dicho = []
        for w in tl["words"]:
            k = w["text"].lower().strip('.,¿?¡!:;"“”')   # ← igual que subs.py: CON tildes
            dicho += fix.get(k, w["text"]).split()
        g = bloques(guion, n)
        if g is None:
            print(f"===== ad{n}: !! el guión no tiene una pieza {n} — ¿numeración distinta?")
            hallazgos += 1
            continue
        print(f"===== ad{n}  ({len(g)} palabras de guión · {len(dicho)} en el cartel)")
        pg, pd = [pelar(x) for x in g], [pelar(x) for x in dicho]
        sm = SequenceMatcher(None, pg, pd)
        difs = [(op, a0, a1, b0, b1) for op, a0, a1, b0, b1 in sm.get_opcodes() if op != "equal"]

        # ⛔ Igualar el número por su valor esconde el caso que de verdad rompe: Whisper escribe
        # «30.» donde el guión dice «treinta:» y **el punto parte la oración en dos carteles**
        # (un cartel nunca cruza el punto), separando la mitad que argumenta. Pasó dos veces en
        # R49. Así que la cifra se normaliza para comparar, pero el CIERRE se mira aparte.
        puntos = []
        for op, a0, a1, b0, b1 in sm.get_opcodes():
            if op != "equal":
                continue
            for k in range(a1 - a0):
                if not pg[a0 + k].isdigit():
                    continue
                cg, cd = g[a0 + k].rstrip("»\"'"), dicho[b0 + k].rstrip("»\"'")
                if not cg.endswith((".", "!", "?")) and cd.endswith("."):
                    puntos.append((g[a0 + k], dicho[b0 + k]))
        if not difs and not puntos:
            print("   ✓ el cartel dice exactamente el guión")
        for op, a0, a1, b0, b1 in difs:
            hallazgos += 1
            print(f"   guión «{' '.join(g[a0:a1]) or '—'}»  ->  cartel "
                  f"«{' '.join(dicho[b0:b1]) or '—'}»")
        for cg, cd in puntos:
            hallazgos += 1
            print(f"   ⛔ PUNTO DE MÁS: guión «{cg}» -> cartel «{cd}» — parte la oración en dos "
                  f"carteles; va al fix con la forma del guión")
    print(f"\n{hallazgos} diferencia(s) — cada una se decide: fix dict / parche de timeline / "
          f"ADOPTAR en el guión")


main()
