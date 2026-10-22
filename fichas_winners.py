# -*- coding: utf-8 -*-
"""LA FICHA DE CADA WINNER, en un solo doc y lista para calcar.

    python fichas_winners.py                     # regenera analisis/WINNERS-FICHAS.md
    python fichas_winners.py --uno v11            # imprime una sola ficha por consola

Por qué existe: los winners se usan como referencia **todo el tiempo** —el método de la semana es
literalmente calcarlos— y hasta ahora había que correr `estructura_winner.py`, abrir el transcript
y acordarse de memoria cuál ya habíamos calcado. Esto lo deja escrito, y **se regenera del disco**,
así que no se desactualiza como se desactualizaría una nota a mano.

Por pieza junta las cuatro cosas que hacen falta para calcar:

  1. LA FICHA      — duración · cortes/min · plano medio · palabras · pal/min · frases · preguntas
  2. EL TRANSCRIPT — completo, frase por frase, con `t`, fonemas y la marca **?** de las preguntas
                     (en un QA-DUALCAST esa columna sola dibuja el ida y vuelta)
  3. QUÉ HAY QUE CAMBIARLE — detecta solo la fórmula vieja y la dosis vieja en lo que DICE
  4. QUIÉN YA LO CALCÓ — cruza el transcript contra TODAS nuestras tandas entregadas por n-gramas
                     de 6 palabras. Es el dato que más caro sale olvidar: en R41 el c8 salía
                     idéntico a una pieza de R32 porque las dos calcaban el v09, y eso se vio
                     recién al final ([[explotacion-choca-con-nuestras-tandas]]).

Lo que NO puede derivar del disco —el concepto, el escenario, quién habla— sale de `_fichas.json`
al lado de los videos, que se escribe a mano una vez por video. Si falta, la ficha lo dice en vez
de inventarlo.
"""
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).parent
VIDEOS = Path(r"C:\Users\user\Downloads\VIDEOS REFERENCIA")
GUIONES = RAIZ / "guiones"
OUT = RAIZ / "analisis" / "WINNERS-FICHAS.md"
N = 6

sys.path.insert(0, str(RAIZ))
try:
    from fonemas import fonemas
except Exception:
    fonemas = lambda t: len(re.sub(r"[^a-záéíóúñü]", "", t.lower()))

# Lo que el winner dice y nosotros ya no podemos decir [[formula-nueva-2026-08-12]].
VIEJO = {
    "fórmula vieja": r"(l\s*-?\s*te+a?nina|etanina|esperidina|hesperidina|fosfatidil|"
                     r"fofatidil|\bzinc\b|[aá]cido f[oó]lico)",
    "dosis vieja":   r"(dos o tres got|\bdos gotas\b|\btres gotas\b|una sola vez al d[ií]a|"
                     r"una vez al d[ií]a)",
    "promete revertir": r"\brevertir\b|\bse revierte\b",
}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ ]", " ", s)


def ngramas(txt):
    w = norm(txt).split()
    return {" ".join(w[i:i + N]) for i in range(len(w) - N + 1)}


def frases(d):
    """[(t0, t1, texto)] del transcript, partido por puntuación."""
    j = json.loads((d / "transcript.json").read_text(encoding="utf-8"))
    out, cur, ini = [], [], None
    fin = None
    for w in (j.get("words") or []):
        x = (w.get("text") or "").strip()
        if not x:
            continue
        if ini is None:
            ini = w["start"]
        cur.append(x); fin = w["end"]
        if re.search(r"[.!?…]+$", x):
            out.append((ini, fin, " ".join(cur))); cur, ini = [], None
    if cur:
        out.append((ini, fin, " ".join(cur)))
    return out


def nuestras_tandas():
    """{nombre: set(n-gramas)} de cada tanda entregada."""
    out = {}
    for p in sorted(GUIONES.rglob("mentra-[rh]*-*.md")):
        if any(x in p.name for x in ("avatar-bloques", "PRODUCCION", "-VO", "brolls")):
            continue
        try:
            md = p.read_text(encoding="utf-8")
        except Exception:
            continue
        ini = md.find("# PARTE 1")
        fin = md.find("# PARTE 2")
        tramo = md[ini if ini >= 0 else 0: fin if fin > 0 else len(md)]
        txt = " ".join(re.findall(r"^`\[[^\]]+\]`\s*(.+)$", tramo, re.M))
        if txt:
            out[p.stem] = ngramas(txt)
    return out


def ficha(v, mano, tandas):
    d = VIDEOS / "analisis" / v
    if not (d / "meta.json").exists():
        return [f"## {v} — SIN ANÁLISIS (corré extract.py)\n"]
    m = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    sc = m.get("scene_cuts") or {}
    cortes, dur = sc.get("times") or [], m.get("duration_s") or 0
    fs = frases(d)
    texto = " ".join(t for _, _, t in fs)
    pal = sum(len(t.split()) for _, _, t in fs)
    preg = [i for i, (_, _, t) in enumerate(fs) if t.rstrip().endswith("?")]
    h = mano.get(v, {})

    L = [f"## {v} — {h.get('titulo', '(sin título: falta en _fichas.json)')}\n"]
    L.append(f"**{dur:.1f} s · {len(cortes)} cortes · {len(cortes)/dur*60 if dur else 0:.1f} "
             f"cortes/min · plano medio {sc.get('avg_shot_s', 0):.1f} s · {pal} palabras · "
             f"{pal/dur*60 if dur else 0:.0f} pal/min · {len(fs)} frases · {len(preg)} preguntas**\n")
    L.append(f"- **Concepto:** {h.get('concepto', '⚠ sin declarar')}"
             f"  ·  **Escenario:** {h.get('escenario', '⚠ sin declarar')}"
             f"  ·  **Quién habla:** {h.get('quien', '⚠ sin declarar')}\n")
    # el AVATAR es lo que hace falta para calcar: edad aparente, aspecto y escenario, mirado por
    # frame. `quien` sólo da el rol, y estaba deducido del transcript en 12 de los 18.
    L.append(f"- **Avatar en cuadro** [{h.get('avatar_verificado', '⚠ sin verificar')}]"
             f"**:** {h.get('avatar', '⚠ sin declarar')}\n")
    if h.get("nota"):
        L.append(f"> {h['nota']}\n")

    # --- qué hay que cambiarle
    hay = [f"**{k}**" for k, rx in VIEJO.items() if re.search(rx, texto, re.I)]
    if h.get("texto_en_cuadro"):
        hay.append(f"**texto en el cuadro**: {h['texto_en_cuadro']}")
    L.append(f"- ⛔ **Hay que cambiarle:** {' · '.join(hay) if hay else 'nada de lo detectable'}\n")

    # --- voz en off: dónde entra (solo si hay preguntas)
    if preg:
        ubic = " · ".join(f"f{i+1}" for i in preg)
        L.append(f"- 🎙 **Voz en off en {len(preg)} frases** ({ubic}) · "
                 f"1ª a los {fs[preg[0]][0]:.1f} s · última a los {fs[preg[-1]][0]:.1f} s "
                 f"(quedan {dur - fs[preg[-1]][1]:.1f} s de cierre sin ella)\n")

    # --- quién ya lo calcó
    mios = ngramas(texto)
    hits = Counter()
    for nom, gs in tandas.items():
        c = len(mios & gs)
        if c >= 3:
            hits[nom] = c
    if hits:
        L.append("- ♻ **Ya lo calcamos en:** " +
                 " · ".join(f"`{n}` ({c} frases)" for n, c in hits.most_common(4)) +
                 "  — al volver a usarlo, **calcar la estructura y cambiar las palabras**\n")
    else:
        L.append("- ♻ **Sin calcar todavía.**\n")

    L.append("\n| # | t | dur | fon | pal | ? | texto |")
    L.append("|---|---|---|---|---|---|---|")
    for i, (a, b, t) in enumerate(fs, 1):
        q = "**?**" if t.rstrip().endswith("?") else ""
        L.append(f"| {i} | {a:.1f} | {b-a:.1f}s | {fonemas(t)} | {len(t.split())} | {q} | {t} |")
    L.append("")
    return L


def main(argv):
    mano = {}
    fj = VIDEOS / "_fichas.json"
    if fj.exists():
        mano = json.loads(fj.read_text(encoding="utf-8"))
    tandas = nuestras_tandas()
    vids = sorted((VIDEOS / "analisis").glob("v*"), key=lambda p: p.name)

    if "--uno" in argv:
        v = argv[argv.index("--uno") + 1]
        print("\n".join(ficha(v, mano, tandas))); return 0

    L = ["# WINNERS — fichas de referencia", "",
         f"**{len(vids)} videos** en `Downloads/VIDEOS REFERENCIA/`. Generado con "
         "`python fichas_winners.py` — **no se edita a mano**, se regenera.", "",
         "> Cada ficha trae lo que hace falta para calcar: la métrica, el transcript completo, "
         "qué hay que cambiarle (fórmula y dosis viejas) y **qué tanda nuestra ya lo calcó**.", ""]

    # --- índice
    L += ["## Índice", "",
          "| video | qué es | dur | cortes/min | pal | pal/min | preg | ya calcado por |",
          "|---|---|---|---|---|---|---|---|"]
    for p in vids:
        v = p.name
        try:
            m = json.loads((p / "meta.json").read_text(encoding="utf-8"))
        except Exception:
            continue
        sc = m.get("scene_cuts") or {}
        dur = m.get("duration_s") or 0
        fs = frases(p)
        pal = sum(len(t.split()) for _, _, t in fs)
        preg = sum(1 for _, _, t in fs if t.rstrip().endswith("?"))
        mios = ngramas(" ".join(t for _, _, t in fs))
        hits = sorted(((len(mios & gs), n) for n, gs in tandas.items() if len(mios & gs) >= 3),
                      reverse=True)
        ya = ", ".join(n.split("-")[1] for _, n in hits[:2]) if hits else "—"
        h = mano.get(v, {})
        L.append(f"| **{v}** | {h.get('titulo', '⚠')} | {dur:.0f}s | "
                 f"{len(sc.get('times') or [])/dur*60 if dur else 0:.1f} | {pal} | "
                 f"{pal/dur*60 if dur else 0:.0f} | {preg} | {ya} |")
    L.append("")

    for p in vids:
        L += ["---", ""] + ficha(p.name, mano, tandas)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(L), encoding="utf-8")
    sinmano = [p.name for p in vids if p.name not in mano]
    print(f"-> {OUT}  ({len(vids)} fichas)")
    if sinmano:
        print(f"~~ sin ficha a mano en _fichas.json ({len(sinmano)}): {', '.join(sinmano)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
