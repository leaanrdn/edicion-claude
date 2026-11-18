# -*- coding: utf-8 -*-
"""Prueba del arranque de cada take en `build.py`: ruido NO vocal antes de la 1ª palabra.

    python -P scripts/verificar/test_cabeza_ruido.py

⛔ POR QUÉ EXISTE (16-11, H77 ad5 c5-PRUEBA-SOCIAL): el crudo arranca con 0,3 s de hielo + sorbete
(fuerte y TONAL, el VAD lo toma por voz) y Whisper ESTIRA la 1ª palabra «A» a 0,00–1,14 cuando la
voz arranca recién en ~1,10. `head_sin_leak` miraba la ventana alrededor de `ws[0]["start"]` = 0,0
— sólo veía el ruido — y el timeline salió [[0,0.015],[0.35,0.77]]: un pedazo suelto de ruido de
0,33 s, un salto, y la voz.

Copié la forma de `scripts/verificar/test_head_leak.py:25-31` (se extraen las funciones solas de
build.py con exec: importarlo lo ejecuta) y sus casos sintéticos de control (líneas 36-75).

Casos:
  1. REAL     el crudo (fixture) → la cabeza se mide al FINAL de la palabra estirada: leak y onset ≈1,10
  2. CONTROL  palabra larga continua desde 0 («Estoy» 0–0,90 estirada) → leak=False, no se recorta nada
  3. CONTROL  palabras no estiradas o que no arrancan en 0 → la referencia sigue siendo `start`
  4. RED      pedazo suelto < 0,4 s antes de la 1ª palabra → se absorbe en el recorte de cabeza
  5. CONTROL  pedazo que contiene la 1ª palabra («Y» corta, R66-c5) o ≥ 0,4 s → no se toca
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BUILD = Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py"
FIX = Path(__file__).parent / "fixtures_cabeza_ruido"

src = BUILD.read_text(encoding="utf-8")
ns = {"subprocess": subprocess, "re": re}


def extraer(nombre):
    """La función sola de build.py (o None si todavía no existe)."""
    if f"def {nombre}(" not in src:
        return None
    ini = src.index(f"def {nombre}(")
    fin = src.index("\ndef ", ini + 10)
    exec(src[ini:fin], ns)
    return ns[nombre]


head_sin_leak = extraer("head_sin_leak")
ref_cabeza = extraer("ref_cabeza") and extraer("primera_estirada") and ns["ref_cabeza"]
primera_estirada = ns.get("primera_estirada")
absorber = extraer("absorber_pedazo_cabeza")

TMP = Path(tempfile.gettempdir())
ok = True


def chequeo(bien, nom, detalle):
    global ok
    ok &= bool(bien)
    print(f"  {'✅' if bien else '⛔'} {nom}")
    print(f"       {detalle}")


def clip(nombre, tramos):
    """tramos = [(dur, amplitud)] — amplitud 0 es silencio (forma de test_head_leak.py:36)."""
    partes = []
    for k, (d, a) in enumerate(tramos):
        f = TMP / f"_cr{k}.wav"
        fuente = "anullsrc=r=16000:cl=mono" if a == 0 else f"sine=frequency=220:r=16000:d={d}"
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", fuente, "-t", f"{d}"]
        if a:
            cmd += ["-af", f"volume={a}"]
        subprocess.run(cmd + [str(f)], check=True)
        partes.append(f)
    lst = TMP / "_cr.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
    out = TMP / nombre
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", str(lst), "-ar", "16000", str(out)], check=True)
    return out


def ref(ws):
    # sin el arreglo, el motor mira alrededor de `ws[0]["start"]`
    return ref_cabeza(ws) if ref_cabeza else ws[0]["start"]


print("=== 1. CASO REAL (H77 ad5 c5-PRUEBA-SOCIAL, crudo)\n")
J = json.loads((FIX / "c5-PRUEBA-SOCIAL__v1_cabeza.json").read_text(encoding="utf-8"))
ws = J["words"]
r = ref(ws)
on, leak = head_sin_leak(FIX / "c5-PRUEBA-SOCIAL__v1_cabeza.wav", r)
chequeo(leak and on is not None and 1.05 <= on <= 1.15,
        "hielo+sorbete NO cuenta como voz: la cabeza va al onset real (~1,10)",
        f"referencia {r:.2f} → onset {on}  leak={leak}   (esperado 1,05–1,15 y leak=True)")

print("\n=== 2. CONTROL: palabra larga CONTINUA desde 0 (estirada, sin ruido antes)\n")
v = clip("_cr_continua.wav", [(1.20, 0.8), (0.40, 0)])
wsl = [{"text": "Estoy", "start": 0.0, "end": 0.90}, {"text": "harta", "start": 0.90, "end": 1.15}]
r = ref(wsl)
on, leak = head_sin_leak(v, r)
chequeo(not leak, "una voz que arranca en 0 no se toma por leak (no se recorta)",
        f"referencia {r:.2f} → onset {on}  leak={leak}   (esperado leak=False)")

print("\n=== 3. CONTROL: cuándo la referencia sigue siendo `start`\n")
for nom, w, esp in [("«Y» corta en 0,50 (R66-c5)", {"text": "Y", "start": 0.50, "end": 0.56}, False),
                    ("«Lo» 0,86–1,36 (no arranca en 0)", {"text": "Lo", "start": 0.86, "end": 1.36}, False),
                    ("«poquito» 0,00–0,60 (dura lo que mide)", {"text": "poquito", "start": 0.0, "end": 0.60}, False),
                    ("«A» 0,00–1,14 (estirada)", {"text": "A", "start": 0.0, "end": 1.14}, True)]:
    est = primera_estirada([w]) if primera_estirada else None
    chequeo(est is esp, nom, f"estirada={est}   (esperado {esp})")

print("\n=== 4/5. RED: pedazo suelto antes de la 1ª palabra\n")
casos = [
    ("4 REAL timeline de H77 ad5: [0,0.015]+[0.35,0.77], voz 1,14",
     [(0.0, 0.015), (0.35, 0.77)], 1.14, [(0.0, 0.77)]),
    ("4 sin recorte de cabeza: pedazo [0,0.20] + recorte [0.20,0.50], voz 0,70",
     [(0.20, 0.50)], 0.70, [(0.0, 0.50)]),
    ("5 el pedazo CONTIENE la 1ª palabra («Y» 0,50 y recorte desde 0,55)",
     [(0.0, 0.30), (0.55, 0.80)], 0.50, [(0.0, 0.30), (0.55, 0.80)]),
    ("5 pedazo de 0,5 s (≥ 0,4) antes de la voz",
     [(0.0, 0.10), (0.60, 0.90)], 1.00, [(0.0, 0.10), (0.60, 0.90)]),
    ("5 recortes DESPUÉS de la voz no se tocan",
     [(0.0, 0.10), (1.50, 1.80)], 0.30, [(0.0, 0.10), (1.50, 1.80)]),
]
for nom, rem, onset, esp in casos:
    res = absorber(rem, onset) if absorber else rem
    res = [(round(s, 3), round(e, 3)) for s, e in res]
    chequeo(res == esp, nom, f"{rem} → {res}   (esperado {esp})")

print("\n" + ("✅ PASA: el ruido de arranque no cuenta como voz ni deja pedazos sueltos" if ok
             else "⛔ FALLA"))
sys.exit(0 if ok else 1)
