# -*- coding: utf-8 -*-
"""test_avisos_flow_audio.py — el error de AUDIO de Flow es fallo PASAJERO y prende «sin sonido» (13-11, H76 c2-broll-B12).

Flow real 13-11 22:22:26 dijo «Error No se ha podido generar el audio. …» (no «No se pudo generar el audio», el de H72 y de
la maqueta). `avisos_flow.pasajero` sólo tenía «no se pudo generar» y `sin_sonido.audio_error_regex` «no se (pudo generar el|ha
generado) audio»: la tarjeta salió «desconocida» → PAUSA en vez de reintentar con «Proporcionar vídeos silenciosos» prendido.
Copia la forma de test_asistido_derivada_broll.py (chk + fallas + exit 1). Replica `claseTarjeta` (content.js ~352, prioridad
cuenta > inusual > políticas > límite de modelo > límite > pasajero; substring sobre CF.norm) y `sinSonidoQuiero` (~3768).
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

SEL = Path(__file__).resolve().parents[1] / "flow" / "extension-v2" / "selectores-v2.json"
J = json.loads(SEL.read_text(encoding="utf-8"))
AV = J["avisos_flow"]
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def norm(s):   # CF.norm (comun.js:73): sin tildes, comillas/guiones planos, minúsculas, espacios simples
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s.replace("’", "'").lower()).strip()


def lista(k):
    return [norm(x) for x in AV.get(k) or [] if norm(x)]


def clase(texto):
    t = norm(texto)
    menos = lambda a, b: [x for x in a if x not in set(b)]
    lim = lista("limite_pagina") + lista("limite")
    pruebas = [("cuenta", menos(menos(lista("cuenta"), lista("limite")), lista("inusual"))), ("inusual", lista("inusual")),
               ("politicas", lista("politicas")), ("limite_modelo", lista("limite_modelo")), ("limite", lim),
               ("pasajero", lista("pasajero"))]
    for c, ls in pruebas:
        s = next((x for x in ls if x in t), None)
        if s:
            return c, s
    return "desconocida", None


AUDIO_RE = re.compile(J["sin_sonido"]["audio_error_regex"], re.I)
REAL = {
    "13-11 22:22 (H76 c2-B12)": "Error No se ha podido generar el audio. Prueba con otra petición o envíanos tus comentarios. "
                                "Puedes actualizar la para generar vídeos silenciosos.",
    "H72 / maqueta": "No se pudo generar el audio",
}
for nombre, txt in REAL.items():
    c, s = clase(txt)
    chk(f"{nombre}: clase pasajero", c == "pasajero", f"(salió {c}, «{s}»)")
    chk(f"{nombre}: audio_error_regex prende «sin sonido»", bool(AUDIO_RE.search(norm(txt))), f"(regex {AUDIO_RE.pattern!r})")

# que el arreglo no se coma otros avisos: inusual sigue inusual, políticas sigue políticas
otros = {"inusual": "Error Hemos detectado actividad inusual. Ten en cuenta que las extensiones del navegador que modifican "
                    "la página pueden causar problemas."}
for esperada, txt in otros.items():
    c, _ = clase(txt)
    chk(f"«{txt[:40]}…» sigue {esperada}", c == esperada, f"(salió {c})")

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
