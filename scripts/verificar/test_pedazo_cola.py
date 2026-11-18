# -*- coding: utf-8 -*-
"""Prueba del FIN de cada take en `build.py`: pedazo SIN palabra después de la última pausa interna recortada.

    python -P scripts/verificar/test_pedazo_cola.py

⛔ POR QUÉ EXISTE (18-11, H77 ad3 V2 «corte bug en 0:41», Leandro): c3-PRODUCTO-4 — Whisper ESTIRA «pasos,» a
4,22–5,06 y un soplido en ~5,02 hace que el silencio [4,6–5,0] NO llegue al fin de la ventana → `internal_pauses_env`
lo toma como pausa INTERNA (no como cola) y lo recorta: queda [4,925–5,12] sin ninguna palabra y el AIRE sale de
`-ss a1` = 5,12, cuando el actor ya levantó el vaso. Entregado: 7 cuadros de otra pose antes de la costura (V2) y,
con el `removed` manual del V3 [4,68→fin] recortado a a1, 1 cuadro de vaso en la boca (41,800 s del final V3).
`absorber_pedazo_cabeza` (16-11) es el espejo en la cabeza; la cola no lo tenía.

Copié la forma de `scripts/verificar/test_cabeza_ruido.py:28-59` (se extrae la función sola de build.py con exec:
importarlo lo ejecuta) y sus casos 4-5 (RED / CONTROL del pedazo suelto).

Casos:
  1. REAL V2   [[0,1.065],[2.99,3.15],[4.63,4.925]] a1 5,12, última palabra arranca 4,22 → a1 4,63, sin la pausa
  2. REAL V3   + el manual [4,68→a1] (llega al fin) → mismo a1 4,63
  3. CONTROL   el pedazo después de la pausa TIENE una palabra → no se toca
  4. CONTROL   pedazo sin palabra pero ≥ 0,4 s (gesto final largo) → no se toca
  5. RED       dos pedazos sin palabra seguidos → se absorben los dos
  6. CONTROL   sólo el recorte de cabeza (no hay pausa interna) → no se toca
"""
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BUILD = Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py"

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


absorber = extraer("absorber_pedazo_cola")
ok = True


def chequeo(bien, nom, detalle):
    global ok
    ok &= bool(bien)
    print(f"  {'✅' if bien else '⛔'} {nom}")
    print(f"       {detalle}")


def w(texto, s, e):
    return {"text": texto, "start": s, "end": e}


# c3-PRODUCTO-4__v1_x106 (transcript real: H77/ad3/edit/transcripts/c3-PRODUCTO-4__v1_x106.json): «… de diez pasos,»
# estirada a 5,06 y el «Corte» sin transcribir
WS_P4 = [w("Sin", 1.02, 1.56), w("estimulantes,", 1.56, 2.1), w("sin", 2.38, 2.44), w("bajón,", 2.44, 3.06),
         w("sin", 3.38, 3.5), w("rutinas", 3.5, 3.84), w("de", 3.84, 4.04), w("diez", 4.04, 4.22),
         w("pasos,", 4.22, 5.06)]


def caso(nom, removed, a1, ws, esperado_a1, esperado_removed):
    if absorber is None:
        chequeo(False, nom, "build.py NO tiene `absorber_pedazo_cola` (el pedazo sin palabra queda y el aire sale de a1)")
        return
    r, a = absorber(removed, a1, ws)
    r = [(round(s, 3), round(e, 3)) for s, e in r]
    bien = abs(a - esperado_a1) < 1e-6 and r == esperado_removed
    chequeo(bien, nom, f"a1 {a1:.3f} → {a:.3f} (esperado {esperado_a1:.3f}) · removed {r}")


print("1-2 · REAL H77 ad3 c3-PRODUCTO-4 (V2 y V3)")
caso("V2: pausa interna [4,63–4,925] + pedazo sin palabra hasta 5,12 → fin en 4,63",
     [(0.0, 1.065), (2.99, 3.15), (4.63, 4.925)], 5.12, WS_P4, 4.63, [(0.0, 1.065), (2.99, 3.15)])
caso("V3: + manual [4,68→a1] → fin en 4,63 (el aire ya no sale de 5,12)",
     [(0.0, 1.065), (2.99, 3.15), (4.63, 4.925), (4.68, 5.12)], 5.12, WS_P4, 4.63, [(0.0, 1.065), (2.99, 3.15)])

# c3-PRODUCTO-5__v1 del V3 (H77/ad3/edit/timeline.json): el editor sacó «a todos lados» REPETIDO con el manual [7,4→fin];
# el aire salía de 8,455 (después de lo sacado) → salto de pose de 4 cuadros en 47,05 del final V3
WS_P5 = [w("ver", 7.3, 7.4), w("a", 7.82, 7.94), w("todos", 7.94, 8.1), w("lados.", 8.1, 8.72)]
caso("V3 PRODUCTO-5: manual [7,4→a1] que saca palabras repetidas → fin en 7,4 (no en 8,455)",
     [(0.0, 0.33), (2.99, 3.19), (4.129104, 5.03), (5.58, 6.36), (7.4, 8.455)], 8.455, WS_P5, 7.4,
     [(0.0, 0.33), (2.99, 3.19), (4.129, 5.03), (5.58, 6.36)])

print("3-6 · CONTROLES y RED")
caso("CONTROL: el pedazo tiene una palabra («días») → intacto",
     [(0.0, 1.0), (2.0, 2.4)], 3.5, [w(" y", 1.1, 1.9), w(" días", 2.45, 3.3)], 3.5, [(0.0, 1.0), (2.0, 2.4)])
caso("CONTROL: pedazo sin palabra de 0,6 s (≥ 0,4) → intacto",
     [(0.0, 1.0), (2.0, 2.4)], 3.0, [w(" sí", 1.1, 1.9)], 3.0, [(0.0, 1.0), (2.0, 2.4)])
caso("RED: dos pedazos sin palabra (0,2 + 0,15 s) → se absorben los dos",
     [(0.0, 1.0), (2.0, 2.3), (2.5, 2.7)], 2.85, [w(" sí", 1.1, 1.9)], 2.0, [(0.0, 1.0)])
caso("CONTROL: sólo cabeza, sin pausa interna → intacto",
     [(0.0, 1.0)], 2.2, [w(" sí", 1.1, 2.1)], 2.2, [(0.0, 1.0)])
caso("CONTROL: sin transcript (ws vacío) → intacto (no hay cómo saber que no hay palabra)",
     [(0.0, 1.0), (2.0, 2.3)], 2.5, [], 2.5, [(0.0, 1.0), (2.0, 2.3)])

# el cableado: la función se llama ANTES de la costura (`fin_voz_audible(f, a1)`) para que `_fa` y el aire salgan del a1 nuevo
i_call = src.find("= absorber_pedazo_cola(removed")
i_fa = src.find("_fa = fin_voz_audible(f, a1)")
chequeo(i_call > 0 and i_fa > 0 and i_call < i_fa, "cableado: se llama en el loop de takes ANTES de la costura",
        f"llamada en {i_call} · `_fa = fin_voz_audible` en {i_fa}")

print("\n" + ("✅ test_pedazo_cola OK" if ok else "⛔ test_pedazo_cola FALLA"))
sys.exit(0 if ok else 1)
