"""partir_10s.py — reparte el guión del CLIENTE (texto verbatim) en bloques de 10 s.

Leandro, 2026-09-26: *«hazlas con bloques de 10 segundos … preferible 10 segundos»*. Es lo que en
R64/R65 se hizo a mano al pasar al formato «silencio» (clip de 10 s): bloques de 120-132 fonemas
(`fonemas.BLOQUE_10S`, techo 137), cortados en FIN DE ORACIÓN; si una oración sola no entra, en
«:» / «;» / «,». El texto no se toca: sólo se decide DÓNDE se corta.

    python scripts/guion/partir_10s.py "<cliente>.docx.md"            # borrador de la PARTE 1, a stdout

Lee los guiones con la forma del doc del cliente:
    GUION N · de <ref> — <título>
    Texto para hook en el video: …                 (opcional)
    [0-4s · HOOK CON MIEDO] "…"
    [4-16s · DOLOR] "…"   …
El HOOK se parte aparte (tiene imagen propia y puede ir desde 44 fonemas); el resto del cuerpo se
reparte de corrido, así que un bloque puede juntar dos beats («PRUEBA SOCIAL + OFERTA») y un beat
largo sale en partes («DOLOR 1/2»). El último bloque puede ir desde 44 (el CTA).
Cada bloque se imprime con sus fonemas y los segundos estimados de voz (13,3 fon/s).
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fonemas import fonemas, BLOQUE_10S, ESTANDAR  # noqa: E402

LO, HI = BLOQUE_10S          # 120, 132
TECHO, PISO_CORTO = 137, 44
FON_S = 13.3
# `--clip 8` (Leandro 26-09: «los bloques como antes, 8 segundos… sí relleno»): cuerpo 105-112,
# techo físico 112; el bloque que no llega lleva RELLENO en el spec (lo exige armar_bloques).
if "--clip" in sys.argv and sys.argv[sys.argv.index("--clip") + 1] == "8":
    LO, HI, TECHO, FON_S = ESTANDAR[0], ESTANDAR[1], ESTANDAR[1], 14.0   # 109-116 desde el 27-09
NOMBRE = [(r"HOOK", "HOOK"), (r"DOLOR", "DOLOR"), (r"SEMILLA", "SEMILLA DE CONSECUENCIA"),
          (r"PRODUCTO", "PRODUCTO"), (r"PRUEBA", "PRUEBA SOCIAL"), (r"OFERTA|CTA", "OFERTA")]


def beat(etq):
    e = etq.split("·")[-1].strip().upper()
    for pat, n in NOMBRE:
        if re.search(pat, e): return n
    return e


CLIP8 = LO == ESTANDAR[0]    # antes `LO == 105`: al mover el piso (27-09) se apagaba callado
# ⛔ A 8 s, CADA BLOQUE TERMINA EN PUNTO (Leandro 26-09, sobre R66-c1: «termina en "zumbido en tu
# oído," y el segundo empieza con "necesito que veas esto." … pésima distribución … cada bloque debe
# finalizar en un punto. El relleno es simplemente para completar el mínimo… no es fundamental»).
# Unidad = ORACIÓN ENTERA (fin en . ! ? o «…» seguido de mayúscula); se meten todas las que entren
# bajo el techo, con la MENOR cantidad de bloques; lo que quede corto lo completa el relleno.
# (la comilla de cierre queda PEGADA a su oración: el primer intento se la comía y alteraba el texto)
FIN_ORACION = re.compile(r"(?:(?<=[.!?…][\"'”’»])|(?<=[.!?…]))\s+(?=[¿¡\"'“‘«A-ZÁÉÍÓÚÑ0-9—])")
PARTIDAS = []     # oraciones que solas no entran en el clip y hubo que partir (se imprimen al final)
PARTIR_DESDE = 125
if CLIP8:
    TECHO = ESTANDAR[1]   # 115 hasta el 27-09 (116 con el rango nuevo) · este motor estira la voz: 113-115 fonemas en 8 s ≈ 15 fon/s, y evita partir
                  # en dos bloques cortos un par de oraciones que se pasa por 1-3 fonemas (26-09)


def _partir_oracion(s):
    """Una oración de más de TECHO no entra en 8 s (R67-j2: 183 fonemas ≈ 12 s): ÚNICA excepción a
    «cada bloque termina en punto» — se parte en «;» «:» «—» y, si no alcanza, en «,», en trozos
    parejos bajo el techo."""
    for sep in (r"(?<=[;:])\s+", r"\s+(?=—)|(?<=—)\s+", r"(?<=,)\s+"):
        partes = [p.strip() for p in re.split(sep, s) if p.strip()]
        if len(partes) < 2:
            continue
        trozos, cur = [], ""
        for p in partes:
            if cur and fonemas(cur + " " + p) > TECHO:
                trozos.append(cur); cur = p
            else:
                cur = (cur + " " + p).strip()
        trozos.append(cur)
        if all(fonemas(t) <= TECHO for t in trozos):
            return trozos
    return [s]


def unidades(texto):
    """Cláusulas: oraciones abiertas en «:» «;» «,» «—». Cada una sabe si cierra oración: el corte
    prefiere el fin de oración, pero con oraciones de 70-115 fonemas dos juntas pasan el techo y
    sólo cortando en la coma se llega a los 10 s (así se hizo a mano en R65).
    A 8 s (CLIP8): sólo oraciones ENTERAS."""
    if CLIP8:
        out = []
        for s in (x.strip() for x in FIN_ORACION.split(texto)):
            if not s:
                continue
            # hasta PARTIR_DESDE la oración va ENTERA aunque pase el techo (~16 fon/s: se prefiere a
            # cortarla en medio de una enumeración, R67-j3 hook «…ninguna pastilla, / ningún masaje…»)
            if fonemas(s) > PARTIR_DESDE:
                tr = _partir_oracion(s)
                if len(tr) > 1:
                    PARTIDAS.append(s)
                out += [(t, i == len(tr) - 1) for i, t in enumerate(tr)]
            else:
                out.append((s, True))
        return out
    out = []
    for s in (s.strip() for s in re.split(r"(?<=[.!?…])\s+(?=\S)", texto)):
        if not s: continue
        partes = [p.strip() for p in re.split(r"(?<=[:;,—])\s+", s) if p.strip()]
        out += [(p, i == len(partes) - 1) for i, p in enumerate(partes)]
    return out


CORTE_EN_COMA = 40    # castigo por cortar dentro de la oración: pesa MENOS que quedar corto
                      # (Leandro 26-09: «preferible 10 segundos»)
FACTOR_CORTO = 6
if CLIP8:             # clip de 8 s: el bloque corto se llena con RELLENO, así que manda el fin de
    CORTE_EN_COMA, FACTOR_CORTO = 400, 1   # oración (un relleno a mitad de frase se corta peor)


def partir(us, piso_ultimo):
    """DP: bloques ≤ TECHO, lo más cerca posible de 120-132; el último puede ser corto (≥ piso_ultimo)."""
    n = len(us); f = [fonemas(u[1]) for u in us]
    best = [0.0] + [float("inf")] * n; prev = [0] * (n + 1)
    for j in range(1, n + 1):
        tot = 0
        for i in range(j - 1, -1, -1):
            tot += f[i]
            if tot > TECHO and j - i > 1: break
            ultimo = j == n
            if CLIP8:     # menos bloques primero; a igual cantidad, el faltante más chico; un bloque
                # que termina a MITAD de una oración partida (sólo pasa con oraciones > TECHO) se evita
                c = (best[i] + 1000 + max(0, LO - tot) ** 2 + max(0, tot - TECHO) * 5000
                     + (0 if us[j - 1][2] else 3000))
                if c < best[j]: best[j], prev[j] = c, i
                continue
            if tot < LO: pen = (LO - tot) ** 2 * (1 if ultimo and tot >= piso_ultimo else FACTOR_CORTO)
            elif tot > HI: pen = (tot - HI) ** 2 * 4
            else: pen = 0
            if not us[j - 1][2]: pen += CORTE_EN_COMA
            c = best[i] + pen + 50       # +50 por bloque: no partir de más
            if c < best[j]: best[j], prev[j] = c, i
    cortes, j = [], n
    while j: cortes.append((prev[j], j)); j = prev[j]
    return [us[i:j] for i, j in reversed(cortes)]


def etiquetas(bloques):
    """Nombre por los beats que cubre; un beat repartido en varios bloques lleva i/k."""
    tot = {}     # sólo cuentan los bloques de UN beat: los mixtos llevan «A + B» y no numeran
    for b in bloques:
        ns = set(u[0] for u in b)
        if len(ns) == 1: n = ns.pop(); tot[n] = tot.get(n, 0) + 1
    vis, out = {}, []
    for b in bloques:
        ns = list(dict.fromkeys(u[0] for u in b))
        if len(ns) == 1 and tot[ns[0]] > 1:
            vis[ns[0]] = vis.get(ns[0], 0) + 1
            out.append(f"{ns[0]} {vis[ns[0]]}/{tot[ns[0]]}")
        else:
            out.append(" + ".join(ns))
    return out


def _corchetes(s):
    """[(ini, fin, contenido)] de los `[…]` de NIVEL SUPERIOR (admite anidados: el sticker de R74-t4
    trae `[sticker: Respondiendo a [EJEMPLO – …]: "…"]`)."""
    out, pila = [], []
    for i, ch in enumerate(s):
        if ch == "[":
            pila.append(i)
        elif ch == "]" and pila:
            ini = pila.pop()
            if not pila:
                out.append((ini, i + 1, s[ini + 1:i]))
    return out


def _limpiar_marcadores(s, notas):
    """Marcadores del cliente dentro de lo DICHO (formato «RENOVADA tN», R74/R75 07-10). Leandro 07-10:
    «tal cual el guión» → `[SOLO SI ES REAL: "x"]` / `[SOLO SI HAY UN CUPÓN REAL: "x"]` ENTRAN como x;
    `[CONFIRMAR CON DATO REAL]` se quita y el «___» queda literal (lo completa Leandro al generar);
    `[cartel …]`, `[sticker …]`, `[comentario en pantalla …]` no se dicen: van a `notas` (edición)."""
    out, pos = [], 0
    for ini, fin, c in _corchetes(s):
        out.append(s[pos:ini]); pos = fin
        m = re.match(r"\s*SOLO SI[^:]*:\s*[\"“](.*)[\"”]\s*$", c, re.S)
        if m:
            out.append(m.group(1))
        elif re.match(r"\s*CONFIRMAR", c, re.I):
            notas.append(f"[{c}] (queda literal: Leandro 07-10 «tal cual el guión»)")
        else:
            antes = re.sub(r"\s+", " ", "".join(out)).strip()
            notas.append(f"{c.strip()}" + (f" — después de «…{antes[-50:]}»" if antes else " — al arrancar el beat"))
    out.append(s[pos:])
    return re.sub(r"\s{2,}", " ", "".join(out)).strip()


_QUIEN = re.compile(r"^([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ ]{2,30}):\s+(.*)$")
_FIN_GUION = re.compile(r"^(Notas|Leyenda al pie|DUPLICADOS DE ÁNGULO|PENDIENTES ANTES)", re.I)


def leer(md):
    """Dos formas del doc del cliente:
    A (R64-R67): `GUION N · …` + `[0-4s · HOOK] "…"` (beat y texto en una línea).
    B (R74/R75 «RENOVADA tN», 07-10): `## GUION t1 · de <marca> — …` + `Referencia: t1.mp4 · …` +
       `### [0:00–0:10] HOOK CON MIEDO` y el texto en las líneas que siguen, con turnos `DOCTOR: …`
       (diálogo) y marcadores (`_limpiar_marcadores`). El beat termina en `Notas`/`Leyenda al pie`."""
    gs, g, cur = [], None, None
    for l in Path(md).read_text(encoding="utf-8").splitlines():
        l = l.strip()
        m = re.match(r"(?:#+\s*)?GUION\s+([bt]?\d+)\s*·\s*(.*)", l)   # (16-10, R76) también `GUION b23`
        if m:
            n = m.group(1)
            g = {"n": int(n) if n.isdigit() else n, "titulo": m.group(2).strip(), "hook_txt": None,
                 "beats": [], "ref": None, "notas": []}
            gs.append(g); cur = None; continue
        if g is None: continue
        m = re.match(r"Referencia:\s*(\S+?)\.mp4", l)
        if m: g["ref"] = m.group(1); continue
        m = re.match(r"Texto para hook en el video:\s*(.+)", l)
        if m: g["hook_txt"] = m.group(1).strip(); continue
        m = re.match(r"(?:#+\s*)?\[(\d+:\d+\s*[–-]\s*\d+:\d+)\]\s*(.+)$", l)
        if m:                                             # forma B: encabezado de beat
            cur = beat(m.group(2)); continue
        if _FIN_GUION.match(l):
            cur = None; continue
        if cur and l:                                     # forma B: texto del beat
            q = _QUIEN.match(l)
            quien, tx = (q.group(1).strip(), q.group(2)) if q else (None, l)
            tx = _limpiar_marcadores(tx, g["notas"])
            if tx:
                g["beats"].append((cur, tx, quien))
            continue
        m = re.match(r"\[([^\]]+)\]\s*[\"“](.*)[\"”]\s*$", l)
        if m: g["beats"].append((beat(m.group(1)), m.group(2).strip(), None))
        elif re.match(r"(VIDEO VISUAL|Pilares:)", l) and l.startswith("VIDEO"): g = None
    for g in gs:                                          # turno sin etiqueta = sigue el anterior
        ult = None; bs = []
        for b, t, q in g["beats"]:
            ult = q or ult; bs.append((b, t, ult))
        g["beats"] = bs
    return gs


def _texto_bloque(b, principal):
    """Texto del bloque. Diálogo (forma B con 2 voces): turnos `VO: … / A: …` (lo que lee
    `armar_bloques._turnos`); A = la voz PRINCIPAL de la pieza (la que más habla)."""
    if principal is None:
        return " ".join(u[1] for u in b)
    turnos = []
    for u in b:
        q = "A" if u[3] == principal else "VO"
        if turnos and turnos[-1][0] == q: turnos[-1][1].append(u[1])
        else: turnos.append((q, [u[1]]))
    if len(turnos) == 1 and turnos[0][0] == "A":
        return " ".join(turnos[0][1])                    # tirada del avatar solo
    return " / ".join(f"{q}: {' '.join(ts)}" for q, ts in turnos)


DECLARA = [
    "LÉXICO DECLARADO: la dosis («15 gotas»), «más de 5.000 personas» y «riego» van por pedido del cliente.",
]   # ⛔ nunca «YA GENERADO:» acá: esa línea APAGA rojos y sólo vale con los clips filmados


def main():
    """Sin flags: cada bloque con sus fonemas y segundos (para revisar). Con --md: las secciones de la
    PARTE 1 en el formato de R65 (REFERENCIA, declaraciones, TEXTO HOOK del cliente, bloques)."""
    sys.stdout.reconfigure(encoding="utf-8")
    md = "--md" in sys.argv
    # el valor de `--clip` («8») no es el archivo: antes se lo tomaba como ruta y cortaba
    # con FileNotFoundError (27-09), y `--clip8` pegado caía callado al modo de 10 s
    args = sys.argv[1:]
    if "--clip" in args:
        del args[args.index("--clip"):args.index("--clip") + 2]
    if "--out" in args:          # (07-10) escribe el borrador a un archivo: el chat no lo re-copia
        out = Path(args[args.index("--out") + 1]); del args[args.index("--out"):args.index("--out") + 2]
        out.parent.mkdir(parents=True, exist_ok=True)
        sys.stdout = open(out, "w", encoding="utf-8")
    for idx, g in enumerate(leer([a for a in args if not a.startswith("--")][0]), 1):
        hook = [(b, u, fin, q) for b, t, q in g["beats"] if b == "HOOK" for u, fin in unidades(t)]
        cuerpo = [(b, u, fin, q) for b, t, q in g["beats"] if b != "HOOK" for u, fin in unidades(t)]
        voces = {}
        for u in hook + cuerpo:
            if u[3]: voces[u[3]] = voces.get(u[3], 0) + fonemas(u[1])
        principal = max(voces, key=voces.get) if len(voces) > 1 else None
        # a 8 s hook y cuerpo van DE CORRIDO: separar el hook dejaba colas de 39 fonemas que había
        # que rellenar (R66-c1 «Soy otorrinolaringóloga…» sola). Si la pieza cambia de imagen en el
        # hook (diario, PIP), ese corte se hace a mano.
        if CLIP8:
            bl = partir(hook + cuerpo, PISO_CORTO)
        else:
            bl = (partir(hook, PISO_CORTO) if hook else []) + partir(cuerpo, PISO_CORTO)
        et = etiquetas(bl)
        num = g["n"] if isinstance(g["n"], int) else idx      # forma B: la pieza es su orden (t8 → 1)
        print(f"\n## {num} · {g['titulo']}\n")
        if md:
            ref = g.get("ref") or (lambda r: r.group(1) if r else "?")(re.match(r"de\s+(\S+)", g["titulo"]))
            print(f"REFERENCIA: {ref}")
            for d in DECLARA: print(d)
            print()
        if principal:
            otras = [v for v in voces if v != principal]
            print(f"> DIÁLOGO: A = {principal} · VO = {', '.join(otras)} (turnos `VO: … / A: …`)\n")
        for nt in g.get("notas", []):
            print(f"> EN PANTALLA (cliente): {nt}")
        if g.get("notas"): print()
        if g["hook_txt"]:
            print(f"TEXTO HOOK (cliente, verbatim): {g['hook_txt']}\n" if md else f"TEXTO HOOK CLIENTE: {g['hook_txt']}\n")
        for e, b in zip(et, bl):
            tx = _texto_bloque(b, principal); f = fonemas(" ".join(u[1] for u in b))
            flag = "" if LO <= f <= HI else ("  ⚠ corto" if f < LO else "  ⚠ largo")
            print(f"`[{e}]` {tx}")
            if not md: print(f"<!-- {f} fon · ~{f / FON_S:.1f} s{flag} -->")
    if PARTIDAS and not md:
        print("\n⚠ ORACIONES PARTIDAS (solas no entran en el clip; única excepción a «termina en punto»):")
        for s in PARTIDAS:
            print(f"   {fonemas(s)} fon · «{s[:110]}…»")


if __name__ == "__main__":
    main()
