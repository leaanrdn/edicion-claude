# -*- coding: utf-8 -*-
"""textos_renglones.py — texto en pantalla de 2 renglones = DOS elementos independientes, un renglón a la vez
(Leandro 15-10, H35, elegido sobre MUESTRA-RENGLONES-H35; regla en reglas/SUBS-CARTELES-OVERLAYS.md §15-10).

    python scripts/componer/textos_renglones.py <tanda> <adN> [--aplicar] [--sombra normal|fuerte]
    <tanda>: ruta absoluta o relativa a Downloads (FOUNDER/FOUNDER-H35). Sin --aplicar sólo imprime la tabla (no escribe).

Lee de `<tanda>/_edicion.json` → `<adN>` → `"textos"`:
    "textos": [{"r1": "Después de", "r2": "TRES SEMANAS", "p1": "después", "p2": "semanas", "n1": 1, "n2": 1}]
  r1 = conector (minúsculas, opcional); r2 = CLAVE (MAYÚSCULAS); p1/p2 = la palabra HABLADA donde entra cada renglón
  (n1/n2 = nª aparición, default 1). Texto de UN renglón: sin r1.

Calcula con los tiempos de palabra de `edit/timeline.json` (la fuente con la que `subs.py` arma master.ass):
  · entrada de cada renglón = ataque de SU palabra −2 cuadros (30 fps). r1 entra con SUBE (5 cuadros), r2 con POP (6 cuadros).
  · salida COMÚN de corte seco en la primera minipausa REAL de la voz (`pausas_audio`, spine_fv4.wav) a partir de
    la lectura (letras de r1+r2 / 20 s, piso 0,5 s, contada desde la entrada del renglón 2), sin pasar del fin del tramo.
  · tamaño: bloque de 810 px (75 %, Leandro 15-10; antes 85 %), fs2 ≤ 200 (texto_pantalla.rg_layout); renglón 1 = 0,6 × el 2; sombra `fuerte`.
  · tramos = lo que dicen compose.json (pips, inserts contiguos = un bloque de b-roll), split.json y mv_zonas del job. Posición: CY del
    bloque = centro de la banda del subtítulo de ESE tramo (yb − sub/3, yb = 1920 − mv de la zona); sólo cambia entre tramos.
  ROJO (y no escribe nada): el texto no cabe en su tramo · no alcanza la lectura antes del fin del tramo · toca ojos/boca ·
  no encuentra la palabra · dos textos a la vez · r1 se adelanta más de 12 cuadros al tramo.
  Modo FRASE (15-10): `"sale": "siguiente"` en un texto = sigue la frase hablada (URGENTE 6): corte seco al entrar el texto
  siguiente (piso 2 cuadros, sin regla de letras/20; < 6 cuadros entra con corte). UNA palabra por texto (Leandro 15-10).
  La última palabra del tramo lleva `"sale": "tramo"` → queda hasta el fin del tramo (UN estilo por tramo: sin sub en ese tramo).
Con --aplicar escribe `cartel` (una entrada por renglón, estilo `renglon`) en `_edicion.json` y `ocultar_sub` en `edit/job.json`
(cuadro-exacto, redondeado ABAJO al centisegundo del .ass; reemplaza las ventanas viejas). Después:
    python editar.py <tanda> <adN> --desde subs --hasta fx
y el gate `scripts/verificar/sub_vs_texto.py <tanda> <adN>` (CERO cuadros con sub mientras hay texto).

── MODO --script (XCEPTION 17-11, P13 DINÁMICO-SCRIPT; nota de Leandro en la ficha 41 R1; reglas/SUBS-CARTELES-OVERLAYS.md
§ REFORMA DE DEFINICIÓN (a)/(c)) ──────────────────────────────────────────────────────────────────────────────────────────
Esta ES la herramienta de TEXTO DINÁMICO CORRIDO que ya existía (la PIRÁMIDE v16 vive sólo en `particulas_detras.py`, una
MUESTRA del 02-11 «no vigente», y NO se toca): se extiende con un modo aparte, opt-in. Sin `--script` nada cambia (golden
byte-igual en scripts/verificar/test_dinamico_script.py).
    python -P scripts/componer/textos_renglones.py <tanda> <adN> --script [--aplicar] [--sombra normal|fuerte]
Lee `<tanda>/_edicion.json` → `<adN>` → `"dinamico_script"` (SÓLO donde el que lee el guión lo pide; nunca densidad/cadencia/cuota):
    "dinamico_script": [{"r2": "círculo", "por": "círculo"}, {"r2": "a mil", "por": "mil#2", "r1": "la cabeza"}]
  por = palabras HABLADAS (timeline.json) donde entra el r2; «#n» o "n" elige entre repetidas (no está → ERROR con «Parecidas»,
  repetida sin n → ERROR con los candidatos). r2 = texto del renglón 2 (default: lo dicho). r1 = transcribe: automático = las
  palabras justo antes del ancla (frena en puntuación, minipausa real, borde del tramo, otro bloque, `r1_max_palabras`), o
  explícito (tiene que ser lo que se dice; "" = sin r1). "fuente": "Pinyon Script" pisa el script default.
  · r1: la A del video, ascendente = el del SUB (PISO = SUB, master.ass), corte seco en su 1.ª palabra −2 cuadros.
  · r2: script del BANCO (`fuente` de decisiones/dinamico_script.json, nunca EventualA) con ascendente ×`ratio` el del r1; entra
    con el tipo `blur` de entradas.json (cuadros/curva de la TABLA: no se pasa --entrada-cuadros) en el ataque −2; sin caja.
    No entra en el ancho del bloque (RG_ANCHO) → se achica con AVISO; bajo `ratio_min` → ROJO.
  · salida común de corte: la 1.ª minipausa real desde la lectura (r1+r2 desde r1, r2 desde r2, piso 0,5 s) o el fin del tramo;
    AVISO con lo hablado que queda sin transcribir. Altura = la línea del sub REAL del tramo (pos de master.ass; sin pos,
    la del job como el modo textos); cara/cuello/borde = los del modo textos (misma función `cara_y_cuello`).
  · cara: si falta `_rasgos_cara.json`/`_cabeza_cuello.json` los mide sobre av_nosubs.mp4 (ugc_dinamico); sin video ni medida = ROJO.
Con --aplicar FUNDE (no pisa): `cartel` conserva lo ajeno y reemplaza sólo las entradas `"_por": "dinamico_script"`;
`job.ocultar_sub` conserva las ventanas ajenas (las propias de la pasada anterior quedan en `edit/dinamico_script.json`): correrlo
dos veces = mismo archivo. Cada renglón = `texto_pantalla.py --estilo renglon` (r2 con `--fuente-script`).
Forma copiada de: este mismo archivo (tramos, CY del sub, salida en minipausa, chequeo cara/cuello, escritura), del ancla de
`emoji_sticker.partir_por/resolver` (con las primitivas de zoom_palabra; emoji_sticker no se importa: arrastra card_redonda) y del
dict de `texto_pantalla.rg_layout`.
"""
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import texto_pantalla as TP  # noqa: E402
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import anclas as _AN  # noqa: E402  (fix 7 XC 17-11: anclas compartidas)

FPS = 30
PISO_LECTURA_S = 0.5
AJUSTE_MAX = 12          # cuadros que r1 puede correrse hacia adelante para no cruzar el inicio de su tramo (más = ROJO)
MARGEN_CARA = 8          # px alrededor de ojos/boca
HOLGURA_CUELLO = 34      # px mínimos entre el bloque y cabeza+cuello (el gate capa_vs_persona pide ≥30 sobre la capa con su sombra)
MAX_BOT = 1920           # 22-10 noche: zona segura fuera (T1); antes 1500 (UI de IG)
FRASE_PISO = 2           # modo FRASE: duración mínima en cuadros. 15-10 Leandro: UNA palabra a la vez (no bloques de 1-3 como
                         # URGENTE 6), así que hay palabras de 2-5 cuadros: entran con corte seco (ver ent2)


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _j(p):
    p = Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def resolver_tanda(t):
    p = Path(t)
    for c in (p, DL / t, DL / "FOUNDER" / t, _dlx(t)):
        if c.is_absolute() and (c / "_edicion.json").exists():
            return c
    sys.exit(f"no encuentro la tanda «{t}» (con _edicion.json)")


def piso_cs(t):
    """Redondeo ABAJO al centisegundo (el .ass tiene centésimas): ocultar_sub nunca llega tarde al cuadro de entrada."""
    return math.floor(t * 100 + 1e-6) / 100


def _ventanas(o, out):
    """Junta (t0, t1) de cualquier dict con t0/t1 (o desde/hasta, start/end) dentro de un JSON."""
    if isinstance(o, dict):
        for a, b in (("t0", "t1"), ("desde", "hasta"), ("start", "end")):
            if isinstance(o.get(a), (int, float)) and isinstance(o.get(b), (int, float)) and o[b] > o[a]:
                out.append((float(o[a]), float(o[b]), o))
                break
        for v in o.values():
            _ventanas(v, out)
    elif isinstance(o, list):
        for v in o:
            _ventanas(v, out)


def tramos_de(edit, job, out_end):
    """(tramos, notas): [(t0, t1, tipo)] con tipo 'pip' | 'b-roll' | 'a-roll'. Bordes: pips, bloques de b-roll (inserts
    CONTIGUOS = un bloque; cutaways «full» de split.json también, 17-11), split.json, zonas del subtítulo (mv_zonas). Un b-roll que sigue a otro b-roll NO es un borde de
    tramo (la posición del texto y del sub no cambia), pero se avisa."""
    comp, split = _j(edit / "compose.json"), _j(edit / "split.json")
    bordes, notas = {0.0, round(out_end, 3)}, []
    ins = [(float(x["t0"]), float(x["t1"])) for x in (comp.get("inserts") or []) if "t0" in x and "t1" in x]
    # XC 17-11 (fix 9b): los cutaways «full» de split.json (plan_broll) tapan a la persona igual que un insert → bloque de b-roll
    # (antes sólo ponían bordes y el tramo quedaba «a-roll»: chequeo de ojos/cuello contra una cara que no está en cuadro)
    planos = split.get("planos") if isinstance(split.get("planos"), list) else []
    full = [x for x in planos if isinstance(x, dict) and x.get("modo") == "full" and "t0" in x and "t1" in x]
    ins = sorted(ins + [(float(x["t0"]), float(x["t1"])) for x in full])
    if full:
        split = dict(split, planos=[x for x in planos if x not in full])
    bloques = []
    for a, b in ins:
        if bloques and a - bloques[-1][1] < 1.5 / FPS:
            notas.append(f"b-roll→b-roll en {a:.2f} s (dentro del bloque {bloques[-1][0]:.2f}-{b:.2f})")
            bloques[-1] = (bloques[-1][0], b)
        else:
            bloques.append((a, b))
    pips = [(float(x["t0"]), float(x["t1"])) for x in (comp.get("pips") or []) if "t0" in x and "t1" in x]
    if isinstance(comp.get("pip"), dict) and "t0" in comp["pip"]:
        pips.append((float(comp["pip"]["t0"]), float(comp["pip"]["t1"])))
    extra = []
    _ventanas(split, extra)
    for a, b in bloques + pips + [(x[0], x[1]) for x in extra]:
        bordes |= {round(a, 3), round(b, 3)}
    for z in (job.get("mv_zonas") or []) + (job.get("sub_zonas") or []):
        bordes |= {round(float(z[0]), 3), round(float(z[1]), 3)}
    bs = sorted(b for b in bordes if 0 <= b <= out_end + 1e-6)
    lim = []
    for b in bs:
        if not lim or b - lim[-1] >= 1.5 / FPS:
            lim.append(b)
    out = []
    for a, b in zip(lim, lim[1:]):
        m = (a + b) / 2
        tipo = "pip" if any(p0 <= m < p1 for p0, p1 in pips) else ("b-roll" if any(i0 <= m < i1 for i0, i1 in bloques) else "a-roll")
        out.append((a, b, tipo))
    return out, notas


def yb_sub(job, a, b):
    """Línea base (px de 1920) del subtítulo en el tramo [a, b]: la mv_zona que cubre su punto medio, si no `mv` del job."""
    m = (a + b) / 2
    for z in job.get("mv_zonas") or []:
        if float(z[0]) <= m < float(z[1]):
            return 1920 - float(z[2])
    return 1920 - float(job.get("mv") or 470)


def _cierra(txt, i):
    """Índice del `]`/`}` que cierra el `[`/`{` en txt[i], respetando strings JSON."""
    abre, prof, en_str, esc = txt[i], 0, False, False
    cierra = {"[": "]", "{": "}"}[abre]
    for k in range(i, len(txt)):
        c = txt[k]
        if en_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                en_str = False
            continue
        if c == '"':
            en_str = True
        elif c == abre:
            prof += 1
        elif c == cierra:
            prof -= 1
            if prof == 0:
                return k
    raise ValueError("JSON sin cerrar")


def _pieza_en(txt, ad):
    """El match de `"<ad>": {` de PRIMER nivel en el texto de _edicion.json (o None), con CUALQUIER indentación.
    17-11 (XC consolidación, prueba integral H77 ad1): antes se buscaba `^  "ad1": {` (2 espacios) y H73–H77 tienen indent 1
    → «ad1 no está en _edicion.json»: ni `textos` ni `dinamico_script` se podían aplicar. Un `"ad1"` anidado (p. ej. dentro de
    `_default`) no cuenta: se recorre el JSON contando la profundidad (strings con escapes, como `_cierra`)."""
    pat = re.compile(r'"%s"\s*:\s*\{' % re.escape(ad))
    prof, en_str, esc = 0, False, False
    for k, c in enumerate(txt):
        if en_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                en_str = False
            continue
        if c == '"':
            if prof == 1:
                m = pat.match(txt, k)
                if m:
                    return m
            en_str = True
        elif c in "{[":
            prof += 1
        elif c in "}]":
            prof -= 1
    return None


def reemplazar_cartel(txt, ad, carteles):
    """Cambia SÓLO la clave `"cartel"` de la pieza `ad` en el texto de _edicion.json (el archivo está formateado a mano:
    no se re-serializa entero). Sin `"cartel"` en la pieza la agrega al final de su bloque."""
    m = _pieza_en(txt, ad)
    if not m:
        sys.exit(f"{ad} no está en _edicion.json")
    ini = m.end() - 1
    fin = _cierra(txt, ini)
    cuerpo = txt[ini:fin + 1]
    # XC 17-11 (P13): la entrada entera (las del modo textos = {"texto", "opts"}: mismo texto que antes; --script suma "_por")
    lista = ",\n".join("      " + json.dumps(c, ensure_ascii=False) for c in carteles)
    nuevo = '"cartel": [\n' + lista + "]"
    k = re.search(r'"cartel":\s*\[', cuerpo)
    if k:
        a = k.start()
        b = _cierra(cuerpo, k.end() - 1)
        cuerpo = cuerpo[:a] + nuevo + cuerpo[b + 1:]
    else:
        cuerpo = cuerpo[:-1].rstrip() + ",\n    " + nuevo + "}"
    cuerpo = re.sub(r'"cartel_opts":\s*"[^"]*",?\s*', "", cuerpo)
    return txt[:ini] + cuerpo + txt[fin + 1:]


def cara_y_cuello(L, cy, rehacer, ini, n_out, tr, cc, rasgos, notas, err):
    """El bloque contra la persona: cabeza+cuello, borde de abajo, ojos/boca. XC 17-11 (P13): sacado TAL CUAL del loop del modo
    textos para que `--script` use la misma función (golden byte-igual del modo textos en test_dinamico_script.py).
    `rehacer(cy)` = el layout del mismo bloque en otro CY. Devuelve (L, cy); suma a `notas`/`err`."""
    paso = float(rasgos.get("paso_s") or 0.5)
    paso_cc = float(cc.get("paso_s") or 0.5)
    # cabeza+cuello (la misma medida de `capa_vs_persona`/`_cabeza_cuello.json`): el bloque queda a ≥ HOLGURA_CUELLO px.
    # Si la banda del sub cae pegada al cuello, el bloque BAJA lo mínimo (entre tramos no se mueve: es el tramo entero).
    desplazo = 0
    cajas = (cc.get("cajas") or [])
    if cajas:
        # 15-10 (H35 ad9 «OÍDO»): sólo muestras que empiezan ANTES de la salida (la posterior daba falso rojo)
        i0 = int(ini / FPS / paso_cc)
        i1 = min(max(i0, math.ceil(n_out / FPS / paso_cc) - 1), len(cajas) - 1)
        bs = [c for k in range(i0, i1 + 1) for c in cajas[k]]
        cerca = [c for c in bs if c[1] < L["ink_top"] and c[3] > L["ink_top"] - HOLGURA_CUELLO]   # el cuello llega a la franja de arriba
        if cerca:
            desplazo = math.ceil(max(c[3] for c in cerca) + HOLGURA_CUELLO - L["ink_top"])
            cy += desplazo
            L = rehacer(cy)
            notas.append(f"bloque bajado {desplazo} px (CY {cy - desplazo}→{cy}) para quedar a ≥{HOLGURA_CUELLO} px del cuello (y {max(c[3] for c in cerca):.0f})")
        for c in bs:
            if c[1] >= L["ink_top"] - HOLGURA_CUELLO and c[1] < L["ink_bot"] + HOLGURA_CUELLO and c[3] > L["ink_top"]:
                err.append(f"el bloque (y {L['ink_top']:.0f}-{L['ink_bot']:.0f}) cae sobre cabeza+cuello {c}")
                break
    if L["ink_bot"] > MAX_BOT:
        err.append(f"el bloque llega a y={L['ink_bot']:.0f} (> {MAX_BOT}: zona de la UI de IG)")
    # ojos/boca (sólo si la persona está a la vista: tramo a-roll)
    if tr[2] == "a-roll" and rasgos.get("rasgos"):
        x0, x1 = (TP.W - L["ancho"]) / 2 - MARGEN_CARA, (TP.W + L["ancho"]) / 2 + MARGEN_CARA
        y0, y1 = L["ink_top"] - MARGEN_CARA, L["ink_bot"] + MARGEN_CARA
        # XC 17-11 (fix 9a): sólo muestras que arrancan ANTES de la salida (n_out ya no muestra el texto; si es un cutaway la
        # muestra siguiente mide otra cara → rojo falso). Misma regla que cabeza+cuello arriba (15-10 H35 ad9).
        k0 = int(ini / FPS / paso)
        for k in range(k0, max(k0, math.ceil(n_out / FPS / paso) - 1) + 1):
            rs = rasgos["rasgos"][min(k, len(rasgos["rasgos"]) - 1)]
            for nom in ("ojos", "boca"):
                b = rs.get(nom)
                if b and not (b[2] < x0 or b[0] > x1 or b[3] < y0 or b[1] > y1):
                    err.append(f"toca {nom} ({b}) hacia {k * paso:.1f} s: bloque x {x0:.0f}-{x1:.0f} y {y0:.0f}-{y1:.0f}")
                    break
            else:
                continue
            break
    return L, cy


def main():
    arg =[x for x in sys.argv[1:] if not x.startswith("--")]
    aplicar = "--aplicar" in sys.argv
    sombra = "fuerte"
    if "--sombra" in sys.argv:
        sombra = sys.argv[sys.argv.index("--sombra") + 1]
        arg = [x for x in arg if x != sombra]
    if len(arg) < 2:
        sys.exit(__doc__)
    tanda, ad = resolver_tanda(arg[0]), arg[1]
    edit = tanda / ad / "edit"
    ed_txt = (tanda / "_edicion.json").read_text(encoding="utf-8")
    ed = json.loads(ed_txt)
    pieza = ed.get(ad) or {}
    if "--script" in sys.argv:                   # XC 17-11 (P13 DINÁMICO-SCRIPT): modo aparte, opt-in (ver el docstring)
        return main_script(tanda, ad, edit, ed_txt, pieza, aplicar, sombra if "--sombra" in sys.argv else None)
    textos = pieza.get("textos") or []
    if not textos:
        sys.exit(f"{tanda.name}/{ad}: no hay \"textos\" en _edicion.json → {ad}")
    # ⛔⛔ 02-11 (Leandro, TEXTO DINÁMICO bien de entrada): el RENGLÓN va en la letra A del video (`eventual_a` de la pieza);
    # cada renglón es un elemento aparte → sin B; las mayúsculas de su diseño (r1 conector · r2 CLAVE) no cambian.
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import eventual_tipografia as ET
    ea = ET.a_de_cfg(pieza)
    fuente_a = ET.ruta(ea["archivo"]) if ea else None
    if ea:
        print(f"   TEXTO DINÁMICO (02-11): RENGLÓN en la A del video = {ea['n']:02d} {ea['nombre']} {ea['peso']} (sin B: un renglón por elemento)")
    else:
        print(f"   ~ TEXTO DINÁMICO: {ad} SIN letra A asignada → Poppins ExtraBold como antes "
              f"(pieza nueva: `python scripts/comun/eventual_tipografia.py <T> --asignar --piezas {ad}`)")
    tl, job = _j(edit / "timeline.json"), _j(edit / "job.json")
    words = tl.get("words") or []
    out_end = float(tl.get("out_end") or 0)
    tramos, notas_tr = tramos_de(edit, job, out_end)
    sub_fs = float(job.get("sub") or 134)
    rasgos = _j(edit / "_rasgos_cara.json")
    cc = _j(edit / "_cabeza_cuello.json")

    import pausas_audio as PA
    audio = next((edit / n for n in ("spine_fv4.wav", "spine.wav", "av_nosubs.mp4") if (edit / n).exists()), None)
    pausas = PA.pausas(PA.envolvente(audio), 50, 28)[0] if audio else []
    p_cuadros = sorted(round(p[0] * FPS) for p in pausas)

    print(f"{tanda.name}/{ad} · {len(textos)} texto(s) · tramos: " +
          " | ".join(f"{a:.2f}-{b:.2f} {t}" for a, b, t in tramos))
    for n_ in notas_tr:
        print(f"   · {n_}")
    print(f"   minipausas reales (cuadro): {p_cuadros}  [{audio.name if audio else 'SIN AUDIO'}]")

    filas, rojos, carteles, ocultar = [], [], [], []
    ya = []                                   # (n_in, n_out) de los textos ya calculados (no se pisan)
    for ti, t in enumerate(textos, 1):
        r1, r2 = (t.get("r1") or "").strip(), (t.get("r2") or "").strip()
        err = []

        def palabra(p, n):
            c = [w for w in words if norm(w.get("text", "")) == norm(p)]
            return c[int(n) - 1] if p and len(c) >= int(n) else None
        w2 = palabra(t.get("p2"), t.get("n2", 1))
        w1 = palabra(t.get("p1"), t.get("n1", 1)) if r1 else None
        if w2 is None:
            err.append(f"no encuentro la palabra p2 «{t.get('p2')}» (n{t.get('n2', 1)}) en el timeline")
        if r1 and w1 is None:
            err.append(f"no encuentro la palabra p1 «{t.get('p1')}» (n{t.get('n1', 1)}) en el timeline")
        if err:
            rojos.append((ti, err)); print(f"\n[{ti}] «{r1}» / «{r2}»  ROJO: " + "; ".join(err)); continue
        n2 = max(0, round(w2["s"] * FPS) - 2)          # 15-10: la 1.ª palabra del video (s=0) no cae antes del cuadro 0
        n1 = (round(w1["s"] * FPS) - 2) if r1 else None
        tr = next((x for x in tramos if round(x[0] * FPS) <= n2 < round(x[1] * FPS)), None)
        if tr is None:
            rojos.append((ti, ["r2 cae fuera de todo tramo"])); print(f"\n[{ti}] ROJO: r2 cae fuera de todo tramo"); continue
        tf0, tf1 = round(tr[0] * FPS), round(tr[1] * FPS)
        notas = []
        if r1:
            if n1 < tf0:
                if tf0 - n1 <= AJUSTE_MAX:
                    notas.append(f"r1 ajustado +{tf0 - n1} cuadros (el ataque −2 caía antes del tramo)")
                    n1 = tf0
                else:
                    err.append(f"r1 entraría en el cuadro {n1}, {tf0 - n1} cuadros antes de su tramo ({tr[0]:.2f} s): no entra en un tramo")
            if n1 >= n2:
                err.append(f"r1 (cuadro {n1}) no es anterior a r2 (cuadro {n2}): los renglones no pueden compartir tempo")
        letras = len(re.sub(r"[^0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]", "", r1 + r2))
        need_f = max(math.ceil(PISO_LECTURA_S * FPS), math.ceil(letras / 20 * FPS))
        # 15-10 modo FRASE ("sale": "siguiente"): el texto sigue la frase hablada (URGENTE 6) y se corta seco al entrar el
        # siguiente; la lectura es la voz misma → piso FRASE_PISO cuadros, no letras/20. El último de la frase sale normal.
        sig = None
        if t.get("sale") == "siguiente" and ti < len(textos):
            tn = textos[ti]
            wn = palabra(tn.get("p1") if (tn.get("r1") or "").strip() else tn.get("p2"),
                         tn.get("n1", 1) if (tn.get("r1") or "").strip() else tn.get("n2", 1))
            sig = max(0, round(wn["s"] * FPS) - 2) if wn else None
            if sig is None:
                err.append("«sale: siguiente» pero no encuentro la palabra del texto siguiente")
        if t.get("sale") == "tramo":                     # 15-10: última palabra de un tramo FRASE → hasta el fin del tramo
            need_f, t_need = FRASE_PISO, n2 + FRASE_PISO   # (un estilo por tramo: el sub no vuelve en ese tramo)
            n_out, motivo = tf1, "fin del tramo (FRASE)"
            sig = -1
        elif sig is not None:
            need_f = FRASE_PISO
            t_need = n2 + need_f
            n_out, motivo = min(sig, tf1), ("entra el siguiente" if sig <= tf1 else "fin del tramo")
            if n_out < t_need:
                err.append(f"dura {(n_out - n2)} cuadros (< {FRASE_PISO}): juntar con el texto siguiente")
        else:
            t_need = n2 + need_f
            if tf1 < t_need:
                err.append(f"el tramo termina en el cuadro {tf1} ({tr[1]:.2f} s) y la lectura pide hasta el {t_need} "
                           f"({t_need / FPS:.2f} s): tiene {(tf1 - n2) / FPS:.2f} s y necesita {need_f / FPS:.2f} s")
            p_ok = [c for c in p_cuadros if c >= t_need]
            n_out = min(p_ok[0], tf1) if p_ok else tf1
            motivo = "minipausa" if p_ok and p_ok[0] < tf1 else "fin del tramo"
        ini = n1 if r1 else n2
        for (a_, b_) in ya:
            if ini < b_ and n_out > a_:
                err.append(f"se pisa con otro texto (cuadros {a_}-{b_})")
        yb, yb_de = yb_ass(edit, job, tr)                # XC 17-11 (fix 9c): la línea del sub REAL (master.ass), como --script
        if not yb_de.startswith("job"):
            notas.append(f"línea del sub = {yb_de} (yb {yb:.0f}; el job dice {yb_sub(job, tr[0], tr[1]):.0f})")
        cy = round(yb - sub_fs / 3)
        cy = max(cy, int(t.get("cy_min") or 0))           # 15-10 modo FRASE: misma altura para toda la frase (texto quieto)
        tope = float(t.get("tope") or TP.RG_TOPE)        # 15-10 (una palabra): tope de letra por texto (default 200)
        ent2 = t.get("entrada") or "pop"                 # 15-10: entrada del renglón 2 / palabra sola: pop | sube | corte
        if sig is not None and not t.get("entrada") and n_out - n2 < 6:
            ent2 = "corte"                               # FRASE: palabra de < 6 cuadros no llega a hacer el POP → corte seco
        if ent2 not in ("pop", "sube", "corte"):
            err.append(f"entrada «{ent2}» no válida (pop|sube|corte)")
        r1, r2 = r1.replace("_", ""), r2.replace("_", "")      # 02-11: «_» = marca de la B; el RENGLÓN no lleva B
        L = TP.rg_layout(r1, r2, cy, font=fuente_a, tope=tope)
        L, cy = cara_y_cuello(L, cy, lambda c_: TP.rg_layout(r1, r2, c_, font=fuente_a, tope=tope), ini, n_out, tr, cc, rasgos,
                              notas, err)
        fila = dict(i=ti, r1=r1, r2=r2, L=L, cy=cy, yb=yb, n1=n1, n2=n2, n_out=n_out, motivo=motivo, tramo=tr,
                    letras=letras, need=need_f / FPS, tiene=(n_out - n2) / FPS, notas=notas, err=err, w1=w1, w2=w2)
        filas.append(fila)
        ya.append((ini, n_out))
        if err:
            rojos.append((ti, err))
        f_ = lambda n: f"{n / FPS:6.3f} s (cuadro {n})"
        print(f"\n[{ti}] «{r1}» / «{r2}»   tramo {tr[0]:.2f}-{tr[1]:.2f} ({tr[2]}) · sub yb={yb:.0f} → CY={cy}")
        print(f"     fs1 {L['fs1']:.1f} · fs2 {L['fs2']:.1f} · interlínea {L['interlinea']:.1f} px · ancho {L['ancho']:.0f} px "
              f"(r1 {L['w1']:.0f} · r2 {L['w2']:.0f}) · tinta y {L['ink_top']:.0f}-{L['ink_bot']:.0f}")
        if r1:
            print(f"     entra r1 SUBE {f_(n1)}  [«{w1['text']}» s={w1['s']:.3f}]")
        print(f"     entra r2 POP  {f_(n2)}  [«{w2['text']}» s={w2['s']:.3f}]")
        print(f"     sale (corte) {f_(n_out)}  [{motivo}]")
        print(f"     lectura: tiene {(n_out - n2) / FPS:.2f} s · necesita {need_f / FPS:.2f} s ({letras} letras / 20)")
        for n_ in notas:
            print(f"     ~ {n_}")
        for e in err:
            print(f"     ROJO: {e}")
        if not err:
            print("     OK")
        fuente = str(fuente_a or TP.RG_FONT).replace("\\", "/")
        top = int(L["ink_top"])
        base_o = (f"--estilo renglon --fuente {fuente} --sombra {sombra} --fs-ref {L['fs2']:.3f}")
        if r1:
            carteles.append({"texto": r1, "opts": f"{base_o} --desde {n1 / FPS:.4f} --hasta {n_out / FPS:.4f} "
                             f"--fs {round(L['fs1'])} --fs-px {L['fs1']:.3f} --base-y {L['base1']:.2f} --entrada sube "
                             f"--entrada-cuadros 5 --y {int(L['ink_top'])} --y-manual {int(L['ink_top'])}"})
        carteles.append({"texto": r2, "opts": f"{base_o} --desde {n2 / FPS:.4f} --hasta {n_out / FPS:.4f} "
                         f"--fs {round(L['fs2'])} --fs-px {L['fs2']:.3f} --base-y {L['base2']:.2f} --entrada {ent2} "
                         f"--entrada-cuadros {6 if ent2 == 'pop' else (5 if ent2 == 'sube' else 1)} --y {int(L['ink_top2'])} --y-manual {int(L['ink_top2'])}"})
        ocultar.append([piso_cs(ini / FPS), piso_cs(n_out / FPS)])

    print()
    if rojos:
        print(f"ROJO: {len(rojos)} texto(s) con problema — no se escribe nada. Opciones: otra palabra (p1/p2), menos letras, "
              f"mover el borde del tramo o dejar ese texto como preset.")
        sys.exit(1)
    if not aplicar:
        print("OK (sin --aplicar: no se escribió nada)")
        return 0
    nuevo_txt = reemplazar_cartel(ed_txt, ad, carteles)
    json.loads(nuevo_txt)                      # tiene que seguir siendo JSON válido (el resto del archivo no se toca)
    (tanda / "_edicion.json").write_text(nuevo_txt, encoding="utf-8")
    job["ocultar_sub"] = ocultar
    jt = (edit / "job.json").read_text(encoding="utf-8")
    sang = re.match(r"\{\n( +)", jt)
    (edit / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=len(sang.group(1)) if sang else 2) +
                                   ("\n" if jt.endswith("\n") else ""), encoding="utf-8")
    print(f"APLICADO: {len(carteles)} entradas en cartel de _edicion.json · job.ocultar_sub = {ocultar}")
    print(f"   siguiente: python editar.py {tanda} {ad} --desde subs --hasta fx   y   python scripts/verificar/sub_vs_texto.py {tanda} {ad}")
    return 0


# ═══ XC 17-11 · P13 DINÁMICO-SCRIPT (modo --script; ver el docstring) ═══════════════════════════════════════════════════════
POR_DS = "dinamico_script"                     # marca `_por` de las entradas de `cartel` que escribe este modo (las demás no se tocan)
PAUSA_R1_S = 0.04                              # s de minipausa REAL dentro del hueco entre dos palabras que frena el r1 automático
CIERRE_R1 = re.compile(r"[.,;:?!…]\W*$")       # palabra que cierra frase/inciso: el r1 automático no la cruza hacia atrás
LETRAS = re.compile(r"[^0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]")   # = el conteo de letras del modo textos (lectura = letras / 20 por s)


def partir_por(por, n=None):
    """«texto#n» → (texto, n). Fix 7 XC 17-11: la de scripts/comun/anclas.py (compartida con zoom_palabra/emoji_sticker)."""
    return _AN.partir_por(por, n)


def resolver_ancla(ZP, words, por, n):
    """(i0, i1) de words: la ocurrencia n de `por` (palabras HABLADAS). Fix 7 XC 17-11: scripts/comun/anclas.resolver (mismos
    errores `ZP.ErrorAncla` = anclas.ErrorAncla: no está → «Parecidas» · repetida sin n → candidatos #1/#2 con contexto)."""
    return ZP.AN.resolver(words, por, n)


def fuente_script(nombre, D):
    """(Path, "fonts/…" para las opts) del script del renglón 2: nombre de `D["fuentes"]` (sin importar mayúsculas) o ruta del
    banco fonts/**. Nunca EventualA (la A del video es la del renglón 1). (None, error) si no es del banco."""
    fu = D.get("fuentes") or {}
    nombre = nombre or D.get("fuente")
    rel = next((v for k, v in fu.items() if k.lower() == str(nombre).lower()), str(nombre))
    p = (Path(rel) if Path(rel).is_absolute() else EDIC / rel).resolve()
    try:
        r = p.relative_to((EDIC / "fonts").resolve())
    except ValueError:
        r = None
    if r is None or not p.exists() or "eventuala" in str(r).lower():
        return None, (f"fuente script «{nombre}» no es del banco fonts/** (nunca EventualA): " + " · ".join(fu))
    return p, ("fonts/" + r.as_posix())


def caras_de(edit):
    """(rasgos, cabeza_cuello) para el chequeo de cara: medidos sobre av_nosubs.mp4 (ugc_dinamico: cache con vencimiento) o, sin
    video, las caches ya medidas. (None, None) = no hay cómo saber dónde está la cara."""
    if (edit / "av_nosubs.mp4").exists():
        sys.path.insert(0, str(EDIC / "scripts" / "presets"))
        import ugc_dinamico as UD
        return UD.rasgos(edit), UD.cabezas(edit)
    r, c = edit / "_rasgos_cara.json", edit / "_cabeza_cuello.json"
    if r.exists() and c.exists():
        return _j(r), _j(c)
    return None, None


def hay_pausa(pausas, t0, t1):
    """¿Una minipausa real de la voz ocupa ≥ PAUSA_R1_S del hueco [t0, t1] entre dos palabras?"""
    return any(min(t1, float(p[1])) - max(t0, float(p[0])) >= PAUSA_R1_S for p in pausas)


def yb_ass(edit, job, tr):
    """Línea de abajo (px de 1920) del SUBTÍTULO REAL en el tramo: mediana de los «an2 + pos(x,y)» de los Dialogue «Sub» de
    edit/master.ass que arrancan en el tramo (subs.py lo pega a cabeza+cuello sin escribir `mv` en el job: H74 ad6 = 1130 con
    el job diciendo 470). Sin pos en el tramo → yb_sub(job) (lo del modo textos). Forma copiada de sub_vs_texto.eventos_ass."""
    ys, ass = [], edit / "master.ass"
    if ass.exists():
        for ln in ass.read_text(encoding="utf-8", errors="ignore").splitlines():
            if not ln.startswith("Dialogue:"):
                continue
            q = ln[9:].split(",", 8)
            if len(q) < 9 or q[3].strip() != "Sub":
                continue
            h, m_, s_ = q[1].strip().split(":")
            t0 = int(h) * 3600 + int(m_) * 60 + float(s_)
            m = re.search(r"\\an2[^}]*\\pos\(\s*[\d.]+\s*,\s*([\d.]+)\s*\)", q[8])
            if m and tr[0] - 1e-3 <= t0 < tr[1]:
                ys.append(float(m.group(1)))
    if not ys:
        return yb_sub(job, tr[0], tr[1]), "job (mv/mv_zonas)"
    ys.sort()
    return ys[len(ys) // 2], f"master.ass pos ({len(ys)} ev.)"


def ds_ancho(t, fs, f):
    b = TP._rg_f(fs, f).getbbox(t, anchor="ls")
    return b[2] - b[0]


def ds_asc(f, fs):
    """Tinta del ascendente «lhk» a tamaño `fs` (la vara de texto_estandar.asc_px / gate texto_min_vs_sub), lineal desde 200."""
    return -TP._rg_f(200, f).getbbox("lhk", anchor="ls")[1] / 200 * fs


def ds_layout(r1, r2, cy, fa, fsc, fs1, fs2, gap_x1):
    """Mismo dict que texto_pantalla.rg_layout (lo leen cara_y_cuello y las opts) para r1 (A, fs1) + r2 (script, fs2). Ref 41:
    línea base del r1 → tope de la x del r2 = gap_x1 × alto de x del r1 (las astas del script rozan la base del 1). El bloque
    (tinta de arriba → línea base del r2, sin descendentes) centrado en `cy`, como rg_layout (tope del r1 → base del r2)."""
    bb = lambda t, s, f: TP._rg_f(s, f).getbbox(t, anchor="ls")
    b2 = bb(r2, fs2, fsc)
    x2 = -bb("x", fs2, fsc)[1]
    if r1:
        b1 = bb(r1, fs1, fa)
        rel2 = gap_x1 * -bb("x", fs1, fa)[1] + x2      # base2 − base1
        top = min(b1[1], rel2 + b2[1])
        base1 = cy - (top + rel2) / 2
        base2 = base1 + rel2
    else:
        b1, base1 = None, None
        base2 = cy - b2[1] / 2
    w1, w2 = (b1[2] - b1[0]) if r1 else 0, b2[2] - b2[0]
    ink_top2, ink_bot2 = base2 + b2[1], base2 + b2[3]
    return dict(fs1=fs1 if r1 else 0.0, fs2=fs2, cap2=-bb("H", fs2, fsc)[1], asc1=-b1[1] if r1 else 0.0, base1=base1,
                base2=base2, w1=w1, w2=w2, ancho=max(w1, w2), interlinea=(base2 - base1) if r1 else 0.0,
                ink_top=min(base1 + b1[1], ink_top2) if r1 else ink_top2,
                ink_bot=max(base1 + b1[3], ink_bot2) if r1 else ink_bot2,
                ink_top1=(base1 + b1[1]) if r1 else None, ink_top2=ink_top2, ink_bot1=(base1 + b1[3]) if r1 else None)


def _cartel_a_lista(txt, ad):
    """`"cartel": "texto"` (+ cartel_opts) de la pieza → `"cartel": []` en el texto (reemplazar_cartel cambia sólo listas)."""
    m = _pieza_en(txt, ad)
    if not m:
        return txt
    ini = m.end() - 1
    fin = _cierra(txt, ini)
    cuerpo = re.sub(r'"cartel":\s*"(?:[^"\\]|\\.)*"', '"cartel": []', txt[ini:fin + 1], count=1)
    return txt[:ini] + cuerpo + txt[fin + 1:]


def main_script(tanda, ad, edit, ed_txt, pieza, aplicar, sombra_cli):
    """XC 17-11 (P13): `dinamico_script` de la pieza → entradas `cartel` (r1 A del video + r2 script del banco) + ocultar_sub."""
    for d_ in ("comun", "componer"):
        if str(EDIC / "scripts" / d_) not in sys.path:
            sys.path.insert(0, str(EDIC / "scripts" / d_))
    import decisiones
    import eventual_tipografia as ET
    import pausas_audio as PA
    import texto_estandar as TE
    import zoom_palabra as ZP
    D = decisiones.leer("dinamico_script")
    pedidos = pieza.get("dinamico_script") or []
    if not pedidos:
        sys.exit(f"{tanda.name}/{ad}: no hay \"dinamico_script\" en _edicion.json → {ad} "
                 f"([{{\"r2\": \"<texto>\", \"por\": \"<palabras habladas>[#n]\"}}], SÓLO donde se pide)")
    sombra = sombra_cli or D.get("sombra", "fuerte")
    ratio, rmin, gap = float(D["ratio"]), float(D["ratio_min"]), float(D["gap_x1"])
    ea = ET.a_de_cfg(pieza)
    fa = Path(ET.ruta(ea["archivo"])) if ea else TP.RG_FONT
    if ea:
        print(f"   DINÁMICO-SCRIPT (P13): renglón 1 en la A del video = {ea['n']:02d} {ea['nombre']} {ea['peso']}")
    else:
        print(f"   ~ DINÁMICO-SCRIPT: {ad} SIN letra A asignada → renglón 1 en Poppins ExtraBold "
              f"(pieza nueva: `python scripts/comun/eventual_tipografia.py <T> --asignar --piezas {ad}`)")
    tl, job = _j(edit / "timeline.json"), _j(edit / "job.json")
    words = tl.get("words") or []
    out_end = float(tl.get("out_end") or 0)
    tramos, notas_tr = tramos_de(edit, job, out_end)
    sub_fs = float(job.get("sub") or 134)
    piso = TE.sub_tinta_px(edit / "master.ass")
    if piso is None:
        sys.exit(f"!! ROJO {tanda.name}/{ad}: sin edit/master.ass con estilo «Sub» no hay PISO = SUB para el renglón 1 "
                 f"(primero los subs: editar.py {tanda.name} {ad} --hasta subs)")
    fs1 = float(TE.fs_para_asc(fa, piso))
    rasgos, cc = caras_de(edit)
    if rasgos is None:
        sys.exit(f"!! ROJO {tanda.name}/{ad}: sin medida de cara (edit/_rasgos_cara.json + _cabeza_cuello.json) ni av_nosubs.mp4 "
                 f"para medirla: el texto dinámico no se pone a ciegas sobre la cara")
    audio = next((edit / n for n in ("spine_fv4.wav", "spine.wav", "av_nosubs.mp4") if (edit / n).exists()), None)
    pausas = PA.pausas(PA.envolvente(audio), 50, 28)[0] if audio else []
    ancho = TP.RG_ANCHO
    blur_n = TP._EN.cuadros(TP._EN.curva(D.get("entrada_r2", "blur")))
    print(f"{tanda.name}/{ad} · {len(pedidos)} pedido(s) · tramos: " + " | ".join(f"{a:.2f}-{b:.2f} {t}" for a, b, t in tramos))
    for n_ in notas_tr:
        print(f"   · {n_}")
    print(f"   r1 {fa.name} fs {fs1:.0f} (PISO = SUB: tinta {piso:.1f} px) · r2 script ×{ratio} el ascendente del r1 · entrada r2 "
          f"«{D.get('entrada_r2', 'blur')}» {blur_n:g} cuadros (entradas.json) · sombra {sombra} · ancho {ancho} px")
    print(f"   minipausas reales (cuadro): {sorted(round(p[0] * FPS) for p in pausas)}  [{audio.name if audio else 'SIN AUDIO'}]")

    rojos, items = [], []
    for k, p in enumerate(pedidos, 1):
        por, n = partir_por(p.get("por"), p.get("n"))
        try:
            i0, i1 = resolver_ancla(ZP, words, por, n)
        except ZP.ErrorAncla as e:
            rojos.append(k)
            print(f"\n[{k}] por «{p.get('por')}»  ROJO: {e}")
            continue
        items.append((i0, i1, k, p))
    items.sort(key=lambda x: (x[0], x[2]))

    ajenos = pieza.get("cartel")
    ajenos = ([{"texto": ajenos, "opts": pieza.get("cartel_opts") or ""}] if isinstance(ajenos, str) and ajenos.strip()
              else [c for c in (ajenos or []) if isinstance(ajenos, list) and not (isinstance(c, dict) and c.get("_por") == POR_DS)])
    ya, carteles, ocultar = [], [], []
    f_ = lambda n_: f"{n_ / FPS:6.3f} s (cuadro {n_})"
    for i0, i1, k, p in items:
        err, notas = [], []
        w2 = words[i0]
        n2 = max(0, round(float(w2["s"]) * FPS) - 2)
        tr = next((x for x in tramos if round(x[0] * FPS) <= n2 < round(x[1] * FPS)), None)
        if tr is None:
            rojos.append(k)
            print(f"\n[{k}] por «{p.get('por')}»  ROJO: r2 cae fuera de todo tramo")
            continue
        tf0, tf1 = round(tr[0] * FPS), round(tr[1] * FPS)
        prev_out = max((b_ for _, b_ in ya), default=0)
        fsc, fsc_rel = fuente_script(p.get("fuente"), D)
        if fsc is None:
            err.append(fsc_rel)
            fsc, fsc_rel = fuente_script(None, D)
        r2 = str(p.get("r2") or "").strip() or " ".join(ZP.limpio(words[j]["text"]) for j in range(i0, i1 + 1) if ZP.norm(words[j]["text"]))
        # ── renglón 1: transcribe lo dicho justo antes del ancla ──
        if "r1" in p:                                       # explícito: tiene que ser lo que se dice ("" = sin renglón 1)
            r1 = str(p.get("r1") or "").strip()
            js = []
            if r1:
                obj = [ZP.norm(x) for x in r1.split() if ZP.norm(x)]
                js = [j for j in range(i0) if ZP.norm(words[j]["text"])][-len(obj):] if obj else []
                if [ZP.norm(words[j]["text"]) for j in js] != obj:
                    dicho = " ".join(str(words[j]["text"]) for j in range(max(0, i0 - 6), i0))
                    err.append(f"r1 «{r1}» no es lo que se dice justo antes de «{w2['text']}»: se dice «…{dicho}» "
                               f"(r1 = esas palabras tal cual, o \"\" = sin renglón 1)")
                    js = []
                elif ds_ancho(r1, fs1, fa) > ancho:
                    err.append(f"r1 «{r1}» no entra en {ancho} px a la letra del sub: más corto")
        else:                                               # automático: hacia atrás hasta puntuación / minipausa / borde / tope
            js, j = [], i0 - 1
            while j >= 0 and len(js) < int(D.get("r1_max_palabras", 3)):
                w = words[j]
                if not ZP.norm(w.get("text")):
                    j -= 1
                    continue
                nf = round(float(w["s"]) * FPS) - 2
                if (CIERRE_R1.search(str(w.get("text", "")).strip()) or nf < tf0 or nf < prev_out
                        or hay_pausa(pausas, float(w["e"]), float(words[js[0] if js else i0]["s"]))):
                    break
                js.insert(0, j)
                j -= 1
            while js and ds_ancho(" ".join(ZP.limpio(words[j]["text"]) for j in js), fs1, fa) > ancho:
                js.pop(0)
            r1 = " ".join(ZP.limpio(words[j]["text"]) for j in js)
        n1 = (round(float(words[js[0]]["s"]) * FPS) - 2) if (r1 and js) else None
        if n1 is not None:
            if n1 < tf0:
                if tf0 - n1 <= AJUSTE_MAX:
                    notas.append(f"r1 ajustado +{tf0 - n1} cuadros (el ataque −2 caía antes del tramo)")
                    n1 = tf0
                else:
                    err.append(f"r1 entraría en el cuadro {n1}, {tf0 - n1} cuadros antes de su tramo ({tr[0]:.2f} s): r1 \"\" u otra palabra")
            if n1 >= n2:
                err.append(f"r1 (cuadro {n1}) no es anterior a r2 (cuadro {n2}): los renglones no pueden compartir tempo")
        if r1 and n1 is None:
            r1 = ""
        # ── renglón 2: ×ratio el ascendente del r1; si no entra en el ancho, se achica (AVISO) y bajo ratio_min = ROJO ──
        a1 = ds_asc(fa, fs1)
        fs2 = ratio * a1 / ds_asc(fsc, 1)
        if ds_ancho(r2, fs2, fsc) > ancho:
            fs2 *= ancho / ds_ancho(r2, fs2, fsc)
            while ds_ancho(r2, fs2, fsc) > ancho:
                fs2 -= 0.25
        r_real = ds_asc(fsc, fs2) / a1
        if r_real < ratio - 1e-3:
            if r_real < rmin:
                err.append(f"r2 «{r2}» no entra en {ancho} px ni a ×{rmin} (quedaría ×{r_real:.2f}): reescribir más corto")
            else:
                notas.append(f"AVISO r2 «{r2}» no entra en {ancho} px a ×{ratio}: achicado a ×{r_real:.2f}")
        # ── salida: la 1.ª minipausa real desde la lectura (r2 desde r2 · r1+r2 desde r1 · piso) o el fin del tramo ──
        ini = n1 if r1 else n2
        t_need = max(n2 + math.ceil(PISO_LECTURA_S * FPS), n2 + math.ceil(len(LETRAS.sub("", r2)) / 20 * FPS),
                     ini + math.ceil(len(LETRAS.sub("", r1 + r2)) / 20 * FPS))
        if tf1 < t_need:
            err.append(f"el tramo termina en el cuadro {tf1} ({tr[1]:.2f} s) y la lectura pide hasta el {t_need} ({t_need / FPS:.2f} s)")
        cand = [max(round(float(q[0]) * FPS), t_need) for q in pausas if round(float(q[1]) * FPS) > t_need]
        n_out = min([c for c in cand if c < tf1], default=tf1)
        motivo = "minipausa" if n_out < tf1 else "fin del tramo"
        sin = [str(w["text"]) for w in words[i1 + 1:] if float(w["s"]) < n_out / FPS - 0.05]
        if sin:
            notas.append(f"AVISO sin transcribir (el sub está oculto mientras está el bloque): «{' '.join(sin)}»")
        for a_, b_ in ya:
            if ini < b_ and n_out > a_:
                err.append(f"se pisa con otro bloque del dinámico-script (cuadros {a_}-{b_}): otra palabra o r1 \"\"")
        for c in ajenos:
            o = str(c.get("opts", "")) if isinstance(c, dict) else ""
            d_, h_ = re.search(r"--desde\s+([\d.]+)", o), re.search(r"--hasta\s+([\d.]+)", o)
            if d_ and h_ and ini < round(float(h_.group(1)) * FPS) and n_out > round(float(d_.group(1)) * FPS):
                (err if "--estilo renglon" in o else notas).append(
                    f"{'se pisa' if '--estilo renglon' in o else 'AVISO convive'} con el cartel «{c.get('texto')}» "
                    f"({d_.group(1)}-{h_.group(1)} s)")
        # ── posición: la banda del sub del tramo (como el modo textos) + cara/cuello/borde (misma función) ──
        yb, yb_de = yb_ass(edit, job, tr)
        cy = round(yb - sub_fs / 3)
        lay = lambda c_: ds_layout(r1, r2, c_, fa, fsc, fs1, fs2, gap)
        L, cy = cara_y_cuello(lay(cy), cy, lay, ini, n_out, tr, cc, rasgos, notas, err)
        ya.append((ini, n_out))
        if err:
            rojos.append(k)
        print(f"\n[{k}] por «{p.get('por')}» → «{r1}» / «{r2}»   tramo {tr[0]:.2f}-{tr[1]:.2f} ({tr[2]}) · sub yb={yb:.0f} [{yb_de}] → CY={cy}")
        print(f"     fs1 {fs1:.1f} ({fa.name}) · fs2 {fs2:.1f} ({fsc.name}, ×{r_real:.2f}) · ancho {L['ancho']:.0f} px "
              f"(r1 {L['w1']:.0f} · r2 {L['w2']:.0f}) · tinta y {L['ink_top']:.0f}-{L['ink_bot']:.0f}")
        if r1:
            print(f"     entra r1 {D.get('entrada_r1', 'corte').upper()} {f_(n1)}  [«{words[js[0]]['text']}» s={float(words[js[0]]['s']):.3f}]")
        print(f"     entra r2 {D.get('entrada_r2', 'blur').upper()} {f_(n2)}  [«{w2['text']}» s={float(w2['s']):.3f}]")
        print(f"     sale (corte) {f_(n_out)}  [{motivo}]")
        for n_ in notas:
            print(f"     ~ {n_}")
        for e in err:
            print(f"     ROJO: {e}")
        if not err:
            print("     OK")
        ent = lambda e_: f"--entrada {e_}" + (" --entrada-cuadros 1" if e_ == "corte" else "")   # tipos de la tabla: sus cuadros
        cola = f"--sombra {sombra} --fs-ref {fs1:.3f}"
        if r1:
            carteles.append({"texto": r1, "opts": f"--estilo renglon --fuente {str(fa).replace(chr(92), '/')} {cola} "
                             f"--desde {n1 / FPS:.4f} --hasta {n_out / FPS:.4f} --fs {round(fs1)} --fs-px {fs1:.3f} "
                             f"--base-y {L['base1']:.2f} {ent(D.get('entrada_r1', 'corte'))} "
                             f"--y {int(L['ink_top1'])} --y-manual {int(L['ink_top1'])}", "_por": POR_DS})
        carteles.append({"texto": r2, "opts": f"--estilo renglon --fuente-script {fsc_rel} {cola} "
                         f"--desde {n2 / FPS:.4f} --hasta {n_out / FPS:.4f} --fs {round(fs2)} --fs-px {fs2:.3f} "
                         f"--base-y {L['base2']:.2f} {ent(D.get('entrada_r2', 'blur'))} "
                         f"--y {int(L['ink_top2'])} --y-manual {int(L['ink_top2'])}", "_por": POR_DS})
        ocultar.append([piso_cs(ini / FPS), piso_cs(n_out / FPS)])

    print()
    if rojos:
        print(f"ROJO: {len(set(rojos))} pedido(s) con problema — no se escribe nada (otra palabra en `por`, «#n», r1 \"\", r2 más corto).")
        sys.exit(1)
    print(f"{len(pedidos)} pedido(s) → {len(pedidos)} bloque(s) (sólo donde se pidió)")
    if not aplicar:
        print("OK (sin --aplicar: no se escribió nada)")
        return 0
    nuevo_txt = reemplazar_cartel(_cartel_a_lista(ed_txt, ad), ad, ajenos + carteles)
    json.loads(nuevo_txt)                      # tiene que seguir siendo JSON válido (el resto del archivo no se toca)
    (tanda / "_edicion.json").write_text(nuevo_txt, encoding="utf-8")
    sc = edit / "dinamico_script.json"         # ventanas de ocultar_sub de la pasada anterior (las ajenas no se tocan)
    previas = _j(sc).get("ocultar_sub") or []
    job["ocultar_sub"] = sorted([v for v in (job.get("ocultar_sub") or []) if v not in previas] + ocultar)
    jt = (edit / "job.json").read_text(encoding="utf-8")
    sang = re.match(r"\{\n( +)", jt)
    (edit / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=len(sang.group(1)) if sang else 2) +
                                   ("\n" if jt.endswith("\n") else ""), encoding="utf-8")
    sc.write_text(json.dumps({"_que_es": "XC 17-11 P13: lo que escribió textos_renglones.py --script (la próxima pasada reemplaza "
                                         "SÓLO esto en job.ocultar_sub)", "pedidos": len(pedidos), "carteles": len(carteles),
                              "ocultar_sub": ocultar}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"APLICADO: {len(carteles)} entradas `_por: {POR_DS}` en cartel de _edicion.json (+ {len(ajenos)} ajena(s) intactas) · "
          f"job.ocultar_sub += {ocultar}")
    print(f"   siguiente: python editar.py {tanda} {ad} --desde subs --hasta fx   y   python scripts/verificar/sub_vs_texto.py {tanda} {ad}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
