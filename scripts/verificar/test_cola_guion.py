# -*- coding: utf-8 -*-
"""Prueba del corte de la COLA POR GUIÓN en `build.py` (el take termina en la última palabra de su bloque).

    python -P scripts/verificar/test_cola_guion.py      (exit 0 = todo pasa)

⛔ POR QUÉ EXISTE (16-11, HERRAMIENTA B; IMPREVISTOS 15-11 EDITOR H77 ad1): el guión cierra «…porque te ponen
re acelerada.» y Whisper escribió «…te ponen reacelerada. Posta, re recomendable.». La cola del guión se buscaba
PALABRA POR PALABRA («ponen re acelerada» ≠ «ponen reacelerada») → no matcheaba → el ad-lib de Veo quedaba en el
entregable y `coherencia` daba ROJO («sobran 3 palabras: posta, re recomendable», H77 ad1 y ad4). Se arreglaba a
mano re-transcribiendo o recortando el clip (-rc). Ahora la cola se compara SIN espacios (palabras pegadas o
separadas valen igual) en UNA función, `fin_guion`.

El test corre el BLOQUE REAL de build.py (desde `_g=(t.get("g") …` hasta `fw=ws[0]…`), antes y después del
arreglo: falla por la razón de verdad, no porque falte una función.
Copié la forma de `scripts/verificar/test_cabeza_ruido.py:31-46` (se extrae el código de build.py con exec:
importarlo lo ejecuta) y sus controles que no deben cambiar.
"""
import re
import sys
import textwrap
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BUILD = Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py"
src = BUILD.read_text(encoding="utf-8")
ns = {"re": re}

if "def fin_guion(" in src:
    ini = src.index("def fin_guion(")
    exec(src[ini:src.index("\ndef ", ini + 10)], ns)
A = '        _g=(t.get("g") or "")'
B = '        fw=ws[0]["start"]; lw=ws[-1]["end"]'
bloque = textwrap.dedent(src[src.index(A):src.index(B, src.index(A))])
exec("def bloque_cola(ws, t, f):\n    corte_s = None\n" + textwrap.indent(bloque, "    ") + "\n    return ws, corte_s\n", ns)


class _F:
    stem = "take-de-prueba"


def palabras(texto, t0=0.0, paso=0.3):
    return [{"text": w, "start": round(t0 + i * paso, 3), "end": round(t0 + i * paso + 0.25, 3)}
            for i, w in enumerate(texto.split())]


ok = True


def caso(nom, guion, dicho, quedan):
    global ok
    ws = palabras(dicho)
    r, corte = ns["bloque_cola"](ws, {"g": guion}, _F())
    bien = " ".join(w["text"] for w in r) == quedan
    ok &= bien
    print(f"  {'✅' if bien else '⛔'} {nom}\n       queda «{' '.join(w['text'] for w in r)}»" + ("" if bien else f"\n       esperado «{quedan}»"))


print("=== 1. REAL (H77 ad1/ad4 PRODUCTO-4): palabra pegada en el transcript, separada en el guión\n")
G = "Y no tienen nada de cafeína, porque sé que a mucha gente le preocupan los supresores del apetito o cualquier cosa del metabolismo, porque te ponen re acelerada."
caso("«re acelerada» (guión) = «reacelerada» (Whisper) → se corta «Posta, re recomendable.»", G,
     "cualquier cosa del metabolismo porque te ponen reacelerada. Posta, re recomendable.",
     "cualquier cosa del metabolismo porque te ponen reacelerada.")
caso("al revés: «reacelerada» (guión) = «re acelerada» (Whisper)", G.replace("re acelerada", "reacelerada"),
     "porque te ponen re acelerada. Posta. Re recomendable.", "porque te ponen re acelerada.")

print("\n=== 1b. REAL (25-11, H79-MX ad1 DOLOR 3/4): rótulos de hablante «A:»/«VO:» en el `g` del take\n")
caso("la cola es «internet un 3», no «a un 3» (el rótulo «A:» no se dice) → se corta el relleno",
     "A: Te lo venden para todo y no es para esto. / VO: ¿Y los probióticos que venden por internet? / A: Un 3.",
     "¿Y los probióticos que venden por internet? Un 3. Esto lo tendría que saber todo el mundo. Ojo con esto.",
     "¿Y los probióticos que venden por internet? Un 3.")
caso("rótulo al final de un turno corto: «VO: ¿Y después? / A: Comés.»",
     "VO: ¿Y después? / A: Comés y no te inflás.", "¿Y después? Comés y no te inflás. Posta.",
     "¿Y después? Comés y no te inflás.")

print("\n=== 2. CONTROLES (no cambian)\n")
caso("mismas palabras → corta el ad-lib (como antes)", G,
     "porque te ponen re acelerada. Posta. Re recomendable.", "porque te ponen re acelerada.")
caso("termina justo en el guión → no toca nada", G, "porque te ponen re acelerada.", "porque te ponen re acelerada.")
caso("R64 c3: el relleno repite la cola tras «Corte» → corta ANTES del ancla",
     "Se pone debajo de la lengua.", "Se pone debajo de la lengua. Corte, abajo de la lengua.",
     "Se pone debajo de la lengua.")
caso("número = palabra (R67-c2): «7 activos» = «siete activos»", "Tiene 7 activos.",
     "Tiene siete activos. Eso es todo.", "Tiene siete activos.")
caso("«clic» = «click» (H29 ad4)", "Tocá clic.", "Tocá click. Eso es lo que quiero que entiendas.", "Tocá click.")
caso("transcript CORTO (Whisper se comió la cola) → no toca nada", G, "porque te ponen", "porque te ponen")
caso("la cola no puede empezar a mitad de palabra («...ponen re acelerada» ≠ «...openen reacelerada»)", G,
     "y te openen reacelerada. Posta.", "y te openen reacelerada. Posta.")

print("\n" + ("✅ PASA" if ok else "⛔ FALLA"))
sys.exit(0 if ok else 1)
