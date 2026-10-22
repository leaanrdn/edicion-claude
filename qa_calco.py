# -*- coding: utf-8 -*-
"""¿Cada creativo de la tanda CALCA al winner que la guía le asignó?

    python qa_calco.py guiones/R41-LUNES/
    python qa_calco.py guiones/R41-LUNES/mentra-r41-lunes-10.md --detalle

**El agujero que tapa.** Desde el método nuevo (2026-08-12) una renovación no se escribe: se
**calca** un winner y se le cambia el hook. Pero ningún gate miraba al winner:

- `qa_tanda` mira la tanda **hacia adentro** (que las diez no se parezcan entre sí),
- `qa_cruzado` mira **hacia atrás** (que no repitan tandas ya entregadas),
- y **nadie miraba hacia el modelo**. Las dos primeras empujan a ALEJARSE del original; ninguna
  tira para el otro lado. Con dos fuerzas en un solo sentido, la tanda se aleja del winner sola,
  sin que nadie lo decida — pasó en R41: nueve de diez piezas conservaron entre 0 y 7 % de las
  frases que las REGLAS FIJAS **no** obligaban a cambiar.

**Reescrito el 2026-08-13 sobre la jerarquía de Leandro — 1 FORMATO · 2 HOOK · 3 el resto**
([[orden-de-importancia-formato-hook]]): el gate corta en los dos primeros escalones y el
tercero sólo informa. Antes cortaba duración y turnos de VO — eso empujaba a calcar la
superficie (lo que el modelo de Meta LEE) en vez de lo que convierte
[[calco-eje-conversion-no-features]].

CORTA (rojo):

1. **FORMATO** — la sección nombra su winner (`## 3 · BASE v10 · …`), ese winner existe en el
   corpus, y si la guía semanal está en Downloads, es EL winner que la guía asigna a ese slot
   del día. Sin base declarada no hay calco que verificar.
2. **HOOK** — el hook semilla que la guía dicta para ese slot tiene que seguir adentro del
   `[HOOK]`: ≥40 % de sus palabras de contenido (40-60 % avisa `~hook` en amarillo — el hook se
   EXPANDE con las tres patas, no se reemplaza). Sin la guía a mano no se exige.
   **`CALCO LIBRE` NO exime el hook**: el texto puede reescribirse entero, el hook dictado no
   se suelta.
3. **FIDELIDAD TEXTUAL** — cuántas frases del winner sobreviven literales. Pero no todas se
   pueden calcar, y la cuenta lo descuenta en dos pasos:
   - **FORZADAS** — las que una regla fija obliga a cambiar (activo viejo, dosis vieja, promesa
     de cura, retención-bait). Cambiarlas es la orden, no una desviación.
   - **QUEMADAS** — las que **ya dijimos en una tanda entregada**. Calcarlas al pie pondría rojo
     a `qa_cruzado`, y con razón: la audiencia ya las escuchó en boca nuestra. Este es el choque
     de fondo entre los dos gates, y acá queda explícito en vez de resolverse por descuido.
   Lo que queda —**libre y sin quemar**— es lo único que se PODÍA calcar. **Corta en 0 %** sobre
   ese resto: una réplica que no conservó nada de lo que tenía permitido conservar no es una
   réplica, es un guión original con la estructura del winner puesta encima.

   El número importa al elegir el winner: del corpus de LUNES, el v09 estaba **96 % quemado**
   (R32) y el v13 **57 %** (R34), mientras que el v17 y el v18 estaban intactos. Un winner
   quemado sólo se puede reinterpretar; uno intacto se puede calcar de verdad.

INFORMA (escalón 3 — desde 2026-08-13 NO corta):

- **duración** contra el winner (`~dur` si sale de ±15 %) y **turnos de voz en off** (`~VO` si
  difiere en más de 1). Ritmo, duración y turnado son «el resto»: se imprimen para el ojo,
  pero apartarse ahí es decisión de escritura, no un desvío del calco.

**EXCEPCIÓN — `CALCO LIBRE:`** el mismo mecanismo que `EXCEPCIÓN DECLARADA` en variedad.py y
`FRASE EXENTA` en qa_cruzado: se escribe en la sección del creativo, con el motivo, se exime SOLO
a esa pieza y **se imprime en cada corrida**. Existe por un choque real: cuando la guía manda el
MISMO winner dos veces en el mismo día (LUNES: v11 en c1 y c2, v10 en c3 y c4), calcar los dos al
pie deja dos piezas gemelas y ahí es `qa_tanda` el que corta. La salida sana es **una literal y
una variada**, y la variada lo dice por escrito.

Sale 1 si algo queda en rojo.
"""
import json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EC = Path(__file__).resolve().parent
REF = Path.home() / "Downloads" / "VIDEOS REFERENCIA"
N = 6
TOL_DUR = 0.15

# Lo que las REGLAS FIJAS de la guía semanal obligan a reescribir. Una frase del winner que cae
# acá NO cuenta como calco perdido: cambiarla es la orden, no una desviación.
FORZADA = [
    ("activo viejo", r"teanina|esperidina|hesperidina|fofat|fosfatidil|\bzinc\b|picolinato|alpha|bacopa"),
    ("dosis vieja", r"dos gotas|tres gotitas|2 3 gotas|una sola vez al dia|una vez al dia"),
    ("promesa de cura", r"revertir"),
    ("retención-bait", r"presta (mucha )?(a|te)nsion|sentate|no te vayas|hasta el final"),
]
CALCO_LIBRE = re.compile(r"^\s*>?\s*\**CALCO LIBRE\**:\s*(.+)$", re.M)
# HOOK NUEVO: el escalón 2 también tiene excepción DECLARADA (2026-08-13, R42-c1): cuando
# Leandro ordena cambiar el eje/ángulo de una pieza, el hook semilla de la guía muere con él.
# Igual que CALCO LIBRE: no silencia el gate — se imprime en CADA corrida.
HOOK_NUEVO = re.compile(r"^\s*>?\s*\**HOOK NUEVO\**:\s*(.+)$", re.M)

# La guía semanal del cliente: winner + hook semilla por slot del día. Si está, FORMATO y HOOK
# se verifican contra ella; si no está (otra semana, otro método), esos dos checks se saltean.
GUIA = Path.home() / "Downloads" / "MENTRA_RENOVADA_SEMANAL_winners.md"
STOP = set("el la los las un una unas unos y o u de del al a en con por para que se lo le".split())


def guia_del_dia(md_name):
    """{n: (vNN, hook semilla)} de la sección del día en la guía. {} si no se puede leer."""
    m = re.search(r"-[rh]\d+-([a-z]+)-", md_name)
    if not m or not GUIA.exists():
        return {}
    try:
        t = GUIA.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return {}
    sec = re.search(rf"^###[^\n]*\b{m.group(1).upper()}\b[^\n]*\n(.*?)(?=^###|\Z)",
                    t, re.M | re.S)
    if not sec:
        return {}
    return {int(g.group(1)): (g.group(2), g.group(3))
            for g in re.finditer(r"^(\d+)\.\s+BASE (v\d\d)[^«\n]*«([^»]+)»", sec.group(1), re.M)}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return " ".join(re.sub(r"[^\w ]", " ", s).split())


def gr(t, n=N):
    w = norm(t).split()
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def corpus():
    """{vNN: (frases, duración, turnos de voz en off)} de los videos de referencia.

    ⚠ Los turnos de VO **no se cuentan acá**: salen de `VO_WINNER` en armar_bloques.py, que está
    contado sobre el video. Contar los «?» del transcript da de menos —Whisper fusiona pregunta y
    respuesta cuando no hay pausa— y con ese número el gate marcaba en rojo piezas que calcaban
    bien (v11 daba 3 en vez de 5). El transcript es la fuente para el TEXTO, no para el turnado.
    """
    try:
        sys.path.insert(0, str(EC))
        from armar_bloques import VO_WINNER
    except Exception:
        VO_WINNER = {}
    out = {}
    if not REF.exists():
        return out
    for p in REF.rglob("transcript.txt"):
        m = re.search(r"(v\d\d)", str(p))
        if not m:
            continue
        txt = re.sub(r"\[[^\]]*\]", "", p.read_text(encoding="utf-8", errors="ignore"))
        frases = [f.strip() for f in re.split(r"(?<=[.?!])\s+", txt) if len(f.strip()) > 12]
        meta = p.parent / "meta.json"
        dur = 0.0
        if meta.exists():
            try:
                dur = float(json.loads(meta.read_text(encoding="utf-8")).get("duration_s") or 0)
            except Exception:
                pass
        out[m.group(1)] = (frases, dur, VO_WINNER.get(m.group(1), 0))
    return out


def entregadas(excluir):
    """N-gramas de TODAS las tandas ya entregadas. Lo que está acá adentro no se puede calcar
    literal aunque el winner lo permita: sería repetirnos, y eso lo corta `qa_cruzado`."""
    G = EC / "guiones"
    todo = set()
    for p in sorted(G.rglob("mentra-[rh]*-*.md")):
        if re.search(r"(avatar-bloques|PRODUCCION|-VO|brolls?)", p.name) or p.name == excluir:
            continue
        try:
            t = p.read_text(encoding="utf-8", errors="ignore")
            i = t.index("# PARTE 1") if "# PARTE 1" in t else 0
            f = t.index("# PARTE 2") if "# PARTE 2" in t else len(t)
            todo |= gr(" ".join(re.sub(r"\b(VO|A|R|E|S)\s*:", " ", x)
                                for x in re.findall(r"^`\[[^\]]+\]`\s*(.+)$", t[i:f], re.M)))
        except Exception:
            continue
    return todo


def secciones(md):
    """(n, base, texto de la sección) por creativo. Acepta `## 3 · BASE v10 · …` y `calco de **v10**`."""
    t = Path(md).read_text(encoding="utf-8")
    ini = t.index("# PARTE 1") if "# PARTE 1" in t else 0
    fin = t.index("# PARTE 2") if "# PARTE 2" in t else len(t)
    cuerpo = t[ini:fin]
    out = []
    for m in re.finditer(r"^## (\d+) [·\-] (.+)$", cuerpo, re.M):
        nxt = cuerpo.find("\n## ", m.end())
        sec = cuerpo[m.start(): nxt if nxt > 0 else len(cuerpo)]
        b = re.search(r"\bv\d\d\b", m.group(2))
        out.append((int(m.group(1)), b.group(0) if b else None, sec))
    return out


def main(arg, detalle=False):
    p = Path(arg)
    carpeta = p if p.is_dir() else p.parent
    if p.is_dir():
        g = [f for f in carpeta.glob("mentra-[rh]*-*.md")
             if not re.search(r"(avatar-bloques|PRODUCCION|-VO|brolls?)\b", f.name)]
        if not g:
            sys.exit(f"no encuentro el guión de la tanda en {carpeta}")
        p = g[0]

    W = corpus()
    if not W:
        print(f"ROJO — no encuentro el corpus de referencia en {REF}")
        return 1

    secs = secciones(p)
    if not secs:
        print("ROJO — el guión no tiene secciones `## N · …` (verde ciego: no hay nada que medir)")
        return 1

    # Una tanda de guiones propios no declara base en ninguna sección: no hay calco que auditar y
    # esto no es una falla. Rojo sólo si declara ALGUNAS y se olvidó de otras.
    if not any(b for _, b, _ in secs):
        print(f"{p.name} — ninguna sección declara `BASE vNN`: no es una tanda de calco, "
              f"nada que auditar acá.")
        return 0

    VIEJAS = entregadas(p.name)
    GDIA = guia_del_dia(p.name)
    rojos, libres_declarados, hooks_nuevos = [], [], []
    print(f"{p.name} — {len(secs)} creativos contra el corpus de {len(W)} winners"
          + (f" · guía del día: {len(GDIA)} slots" if GDIA else " · sin guía semanal a mano")
          + "\n")
    print(f"{'':6} {'base':5} | {'seg':>4} {'winner':>6} {'Δ%':>5} | {'VO':>3} {'win':>4} | "
          f"{'frases':>6} {'forz':>5} {'quem':>5} {'CALCABLES':>10} {'calcadas':>9}")
    for n, base, sec in secs:
        exc = CALCO_LIBRE.search(sec)
        if base is None:
            rojos.append(f"c{n}: la sección no dice de qué winner sale")
            print(f"c{n:<5} {'—':5} | sin BASE declarada")
            continue
        if base not in W:
            rojos.append(f"c{n}: BASE {base} no está en el corpus")
            print(f"c{n:<5} {base:5} | no está en {REF.name}")
            continue

        frases, dur, preg = W[base]
        bl = re.findall(r"^`\[[^\]]+\]`\s*(.+)$", sec, re.M)
        limpio = [re.sub(r"\b(VO|A|R|E|S)\s*:", " ", x) for x in bl]
        mios = gr(" ".join(limpio))
        vo = sum(1 for x in bl if re.search(r"\bVO\s*:", x))

        try:
            sys.path.insert(0, str(EC))
            from fonemas import fonemas as cont
            seg = sum(cont(x) for x in limpio) / 14.6
        except Exception:
            seg = sum(len(x.split()) for x in limpio) / 3.4

        forz, quem, calcable, calc, sueltas = 0, 0, 0, 0, []
        for f in frases:
            nf = norm(f)
            if any(re.search(rx, nf) for _, rx in FORZADA):
                forz += 1
                continue
            if gr(f) & VIEJAS:          # ya la dijimos: calcarla la pone en rojo en qa_cruzado
                quem += 1
                continue
            calcable += 1
            if gr(f) & mios:
                calc += 1
            else:
                sueltas.append(f)

        d = 100 * (seg - dur) / dur if dur else 0
        pct = 100 * calc // max(calcable, 1)
        marca = ""
        # ESCALÓN 3 — duración y turnos de VO INFORMAN, no cortan (2026-08-13): el orden es
        # FORMATO → HOOK → el resto, y ritmo/turnado son «el resto».
        if dur and abs(d) > TOL_DUR * 100:
            marca += " ~dur"
        if preg and abs(vo - preg) > 1:
            marca += " ~VO"
        # ESCALÓN 1 — el winner del slot es el que la guía asigna (si la guía está a mano)
        if n in GDIA and GDIA[n][0] != base:
            rojos.append(f"c{n}: la guía asigna {GDIA[n][0]} a este slot y la sección declara "
                         f"{base} — el formato es el escalón 1, no se cambia de winner")
            marca += " !base"
        # ESCALÓN 2 — el hook semilla dictado sigue adentro del [HOOK]. CALCO LIBRE no lo exime:
        # el texto puede reescribirse entero, el hook dictado no se suelta.
        if n in GDIA:
            hk = re.search(r"^`\[HOOK[^\]]*\]`\s*(.+)$", sec, re.M)
            sw = [w for w in norm(GDIA[n][1]).split() if w not in STOP and len(w) > 2]
            hw = set(norm(hk.group(1)).split()) if hk else set()
            ratio = sum(1 for w in sw if w in hw) / max(len(sw), 1)
            hn = HOOK_NUEVO.search(sec)
            if ratio < .4:
                if hn:
                    hooks_nuevos.append((n, hn.group(1).strip()))
                    marca += " (HOOK NUEVO)"
                else:
                    rojos.append(f"c{n}: el hook que la guía dicta para este slot no está en el "
                                 f"[HOOK] ({100 * ratio:.0f} % de sus palabras) — el hook es el "
                                 f"escalón 2: se expande, no se reemplaza")
                    marca += " !hook"
            elif ratio < .6:
                marca += " ~hook"
        # FIDELIDAD (texto del winner) — lo único que CALCO LIBRE exime: una reinterpretación
        # declarada no conserva frases por construcción.
        pieza_rojos = []
        # 2026-08-13 (Leandro): «seguir estructura sin guiarte de los guiones winners, pero SÍ
        # de lo que hay que evitar» — la fidelidad TEXTUAL dejó de cortar: el texto es propio
        # por regla, y conservar cero calcables es lo esperado, no un desvío. Informa nomás.
        if calc == 0 and calcable > 2:
            marca += "  ~ texto propio (regla 13-08: el texto no se guía por el winner)"
        if exc:
            libres_declarados.append((n, base, exc.group(1).strip()))
            if pieza_rojos:
                marca += " (CALCO LIBRE)"
        else:
            rojos.extend(pieza_rojos)
        if calcable <= 2 and not exc:
            marca += f"  ~ {base} agotado ({quem} frases ya dichas)"
        print(f"c{n:<5} {base:5} | {seg:4.0f} {dur:6.1f} {d:+5.0f} | {vo:>3} {preg:>4} | "
              f"{len(frases):>6} {forz:>5} {quem:>5} {calcable:>7} {calc:>7} ({pct:>2} %){marca}")
        if detalle and sueltas:
            for f in sueltas:
                print(f"        · {f[:104]}")

    if libres_declarados:
        print(f"\n(!) {len(libres_declarados)} pieza(s) con **CALCO LIBRE** declarado — se alejan "
              f"del winner a propósito:")
        for n, base, motivo in libres_declarados:
            print(f"      c{n} ({base}): {motivo[:100]}")
    if hooks_nuevos:
        print(f"\n(!) {len(hooks_nuevos)} pieza(s) con **HOOK NUEVO** declarado — el hook semilla "
              f"de la guía se reemplazó a propósito:")
        for n, motivo in hooks_nuevos:
            print(f"      c{n}: {motivo[:100]}")

    print()
    if rojos:
        print(f"NO CUMPLE — {len(rojos)} desvío(s) del calco:")
        for r in rojos:
            print("   " + r)
        print("\n   Para ver qué frase del winner se perdió en cada una: --detalle")
        print("   Si el alejamiento es deliberado, declaralo en la sección: `CALCO LIBRE: <motivo>`")
        return 1
    print(f"CALCO OK — los {len(secs)} creativos siguen a su winner")
    return 0


def corpus_quemado(excluir=None):
    """Cuánto de cada winner YA dijimos — se mira ANTES de repartir los bases del día.

    Es el insumo que faltaba en el PASO 1: la guía asigna un winner por creativo sin saber cuál
    ya gastamos. Un winner 96 % quemado (el v09, por R32) no se puede calcar: sólo reinterpretar,
    y entonces «calco del winner base» es una etiqueta que no describe lo que se va a hacer.

    `excluir` = la tanda en curso. Sin eso, una tanda escrita pero no entregada se cuenta como
    gasto propio y el winner que acabás de usar aparece quemado por vos mismo.
    """
    W, VIEJAS = corpus(), entregadas(excluir)
    if not W:
        print(f"no encuentro el corpus en {REF}")
        return 1
    filas = []
    for v, (frases, dur, _) in sorted(W.items()):
        libres = [f for f in frases
                  if not any(re.search(rx, norm(f)) for _, rx in FORZADA)]
        quem = [f for f in libres if gr(f) & VIEJAS]
        filas.append((len(quem) / max(len(libres), 1), v, len(frases), len(libres),
                      len(quem), len(libres) - len(quem)))
    print(f"(sin contar: {excluir or 'nada — todas las tandas escritas cuentan como gasto'})\n")
    print(f"{'winner':7} {'frases':>6} {'libres':>6} {'quemadas':>8} {'CALCABLES':>10}  estado")
    for pct, v, tot, lib, q, calc in sorted(filas):
        estado = ("intacto" if pct < .1 else "usable" if pct < .5 else
                  "gastado" if pct < .85 else "AGOTADO — sólo reinterpretar")
        print(f"{v:7} {tot:>6} {lib:>6} {q:>8} ({pct:4.0%}) {calc:>6}  {estado}")
    print("\nCALCABLES = frases que ninguna regla fija obliga a cambiar y que todavía no dijimos.")
    return 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--corpus" in sys.argv:
        exc = None
        if args:
            q = Path(args[0])
            g = [f for f in (q if q.is_dir() else q.parent).glob("mentra-[rh]*-*.md")
                 if not re.search(r"(avatar-bloques|PRODUCCION|-VO|brolls?)\b", f.name)]
            exc = g[0].name if g else None
        sys.exit(corpus_quemado(exc))
    if not args:
        print(__doc__); sys.exit(2)
    sys.exit(main(args[0], "--detalle" in sys.argv))
