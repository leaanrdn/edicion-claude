# -*- coding: utf-8 -*-
"""De una TOMA LARGA CRUDA saca los fragmentos buenos: agrupa los intentos repetidos
y se queda con EL ULTIMO de cada grupo.

    python extraer_tomas.py <transcript.json> [--gap 0.8] [--sim 0.62] [--md out.md]
    python extraer_tomas.py <transcript.json> --json tomas.json     # para el spine

Cuando alguien graba de corrido, repite cada linea hasta que le sale. La ultima suele ser
la buena — dijo Leandro, y coincide con como se graba: se repite HASTA que sale bien, no
despues. Contar archivos no sirve porque es UN archivo; hay que partirlo por lo que se dice.

Como: los word-timestamps de Whisper dan los silencios reales. Un hueco > `gap` corta un
intento. Despues se agrupan los intentos por parecido de texto (difflib sobre el texto
normalizado) y de cada grupo queda el ULTIMO por tiempo.

Lo que NO decide solo, y por eso lo IMPRIME:
  · los grupos de 1 sola toma (puede ser una linea que salio a la primera, o un descarte)
  · los intentos basura (contar, "otra vez", toser) -> los marca `?` por cortos
  · si el ultimo intento de un grupo cae ANTES que el de un grupo anterior, avisa
    ORDEN: el actor volvio atras a rehacer una linea vieja y el orden por tiempo miente.
"""
import argparse, json, re, sys, unicodedata
from difflib import SequenceMatcher

sys.stdout.reconfigure(encoding="utf-8")


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s)).strip()


def palabras(tr):
    """Todas las palabras con tiempo, en orden."""
    out = []
    for seg in tr.get("segments", []):
        for w in seg.get("words", []):
            t = w.get("word", "").strip()
            if t:
                out.append({"t": t, "a": float(w["start"]), "b": float(w["end"])})
    return out


def partir(ws, gap):
    """Corta en intentos donde hay un silencio mayor a `gap`."""
    if not ws:
        return []
    chunks, cur = [], [ws[0]]
    for prev, w in zip(ws, ws[1:]):
        if w["a"] - prev["b"] > gap:
            chunks.append(cur)
            cur = []
        cur.append(w)
    chunks.append(cur)
    # 2do pase: partir los intentos que se encadenaron SIN pausa
    finos = [sub for c in chunks if c for sub in partir_por_reinicio(c)]
    out = []
    for c in finos:
        txt = " ".join(w["t"] for w in c)
        out.append({"a": c[0]["a"], "b": c[-1]["b"], "txt": txt, "n": norm(txt),
                    "pal": len(c)})
    return out


def partir_por_reinicio(chunk, k=3, min_pal=5):
    """Parte un chunk donde el hablante VUELVE A EMPEZAR la misma frase.

    El silencio no alcanza: en la toma de prueba encadeno dos intentos sin ninguna pausa
    (el hueco mas grande adentro fue 0.48 s, contra 1.7 s entre el 2do y el 3ro). La señal
    que si esta es el texto — repetir las primeras `k` palabras es arrancar de nuevo.
    """
    ns = [norm(w["t"]) for w in chunk]
    cab = [x for x in ns[:k] if x]
    if len(cab) < k:
        return [chunk]
    cortes = []
    i = min_pal
    while i <= len(ns) - k:
        if ns[i:i + k] == cab:
            cortes.append(i)
            i += min_pal
        else:
            i += 1
    if not cortes:
        return [chunk]
    out, prev = [], 0
    for c in cortes + [len(chunk)]:
        if c - prev >= 2:
            out.append(chunk[prev:c])
        prev = c
    return out


def agrupar(ints, sim):
    """Greedy: cada intento entra al primer grupo con el que se parece lo suficiente."""
    grupos = []
    for it in ints:
        for g in grupos:
            # compara contra el intento MAS LARGO del grupo: los cortados a la mitad
            # ("and if you are hi—") se parecen poco entre si pero mucho al completo
            ref = max(g["items"], key=lambda x: len(x["n"]))
            r = SequenceMatcher(None, ref["n"], it["n"]).ratio()
            # y tambien si uno es prefijo del otro (el intento abortado)
            corto, largo = sorted((ref["n"], it["n"]), key=len)
            pref = corto and largo.startswith(corto[:max(12, len(corto) - 4)])
            if r >= sim or (pref and len(corto) >= 12):
                g["items"].append(it)
                break
        else:
            grupos.append({"items": [it]})
    return grupos


def main():
    p = argparse.ArgumentParser()
    p.add_argument("transcript")
    p.add_argument("--gap", type=float, default=0.8, help="silencio que corta un intento (s)")
    p.add_argument("--sim", type=float, default=0.62, help="parecido para agrupar (0-1)")
    p.add_argument("--min-pal", type=int, default=4, help="menos palabras que esto = basura ?")
    p.add_argument("--md"); p.add_argument("--json")
    a = p.parse_args()

    tr = json.load(open(a.transcript, encoding="utf-8"))
    ws = palabras(tr)
    if not ws:
        print("el transcript no tiene word timestamps — re-transcribir con word_timestamps=True")
        return 2
    ints = partir(ws, a.gap)
    grupos = agrupar(ints, a.sim)

    elegidos, filas = [], []
    for i, g in enumerate(grupos, 1):
        items = sorted(g["items"], key=lambda x: x["a"])
        # el ULTIMO intento del grupo es el bueno
        best = items[-1]
        basura = best["pal"] < a.min_pal
        elegidos.append({"grupo": i, "a": best["a"], "b": best["b"], "txt": best["txt"],
                         "tomas": len(items), "dudoso": basura or len(items) == 1})
        filas.append((i, len(items), best, items, basura))

    # ¿el orden por tiempo miente? (volvio atras a rehacer una linea vieja)
    fuera = [e for prev, e in zip(elegidos, elegidos[1:]) if e["a"] < prev["a"]]

    buenos = [e for e in elegidos if not e["dudoso"]]
    dur = sum(e["b"] - e["a"] for e in buenos)
    L = []
    L.append(f"# Tomas de `{a.transcript}`")
    L.append(f"\n{len(ints)} intentos → **{len(grupos)} lineas distintas** · "
             f"gap {a.gap}s · sim {a.sim}")
    L.append(f"\nSumando la ULTIMA toma de cada linea (sin los `?`): "
             f"**{len(buenos)} bloques · {dur:.1f}s**\n")
    L.append("| # | tomas | elegida | texto |")
    L.append("|---|---|---|---|")
    for i, n, best, items, basura in filas:
        marca = " ?" if basura or n == 1 else ""
        prev = " · ".join(f"{x['a']:.1f}" for x in items[:-1])
        L.append(f"| {i}{marca} | {n} | **{best['a']:.2f}–{best['b']:.2f}** "
                 f"({best['b']-best['a']:.1f}s) | {best['txt'][:150]} |")
        if n > 1:
            L.append(f"| | | *descartadas: {prev}* | |")
    if fuera:
        L.append("\n⚠ **ORDEN**: " + ", ".join(f"grupo {e['grupo']}" for e in fuera) +
                 " — su ultima toma cae antes que la del grupo anterior. El actor volvio "
                 "atras: revisar el orden a mano antes de armar el spine.")
    L.append("\n`?` = una sola toma o menos de "
             f"{a.min_pal} palabras — mirar antes de usar (puede ser basura o una linea "
             "que salio a la primera).")
    txt = "\n".join(L)
    print(txt)
    if a.md:
        open(a.md, "w", encoding="utf-8").write(txt + "\n")
        print(f"\n→ {a.md}")
    if a.json:
        json.dump(elegidos, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"→ {a.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
