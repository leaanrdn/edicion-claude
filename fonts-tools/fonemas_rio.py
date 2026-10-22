# -*- coding: utf-8 -*-
"""Contador de fonemas rioplatense (aprox. reglas /fonemas-rioplatense).
Reglas: dígrafos ch/ll/rr=1 · qu y gu+e/i = 1 (u muda) · h muda=0 · x=2 (ks) ·
gü+e/i => g+w+vocal · yeísmo/seseo no cambian el conteo (1 por letra) · números NO (van escritos).
Uso: from fonemas_rio import count; count('texto')  -> int
"""
import re, unicodedata

def _norm(w):
    w = w.lower()
    w = "".join(c for c in unicodedata.normalize("NFD", w) if unicodedata.category(c) != "Mn" or c in "̃")
    return re.sub(r"[^a-zñü ]", "", w)  # deja letras + ü + espacios

def count_word(w):
    w = _norm(w)
    if not w:
        return 0
    n = 0
    i = 0
    L = len(w)
    while i < L:
        c = w[i]
        nx = w[i+1] if i+1 < L else ""
        nn = w[i+2] if i+2 < L else ""
        two = c + nx
        if two in ("ch", "ll", "rr"):
            n += 1; i += 2; continue
        if c == "h":                       # h muda
            i += 1; continue
        if c == "q" and nx == "u":         # qu -> k (u muda)
            n += 1; i += 2; continue
        if c == "g" and nx == "u" and nn in "ei":   # gue/gui -> g (u muda)
            n += 1; i += 2; continue
        if c == "g" and nx == "̈":    # (por si acaso combining)
            i += 1; continue
        if c == "u" and nx == "̈":    # ü -> w (cuenta 1)
            n += 1; i += 2; continue
        if c == "x":                       # x -> ks
            n += 2; i += 1; continue
        n += 1; i += 1
    return n

def count(text):
    return sum(count_word(w) for w in text.split())

if __name__ == "__main__":
    import sys, json
    # calibración contra bloques MimoPet verificados (deben caer 105-112)
    tests = [
        "Conocés los saco cama de MimoPet para gatos y perritos chicos. Somos fabricantes, así que esto lo comprás directo de nuestra fábrica.",
        "Por dentro es todo sherpa: abriga un montón, va al lavarropas sin drama y aguanta gatos grandes de hasta doce kilos sin ningún problema.",
        "Se venden solos apenas los ponés en la góndola. Escribinos al WhatsApp mayorista y te paso la lista completa con despacho el mismo día.",
    ]
    for t in tests:
        print(count(t), "|", t[:50])
    if len(sys.argv) > 1:  # contar un archivo json {"blocks":[...]}
        for b in json.load(open(sys.argv[1], encoding="utf-8")):
            print(count(b), "|", b[:60])
