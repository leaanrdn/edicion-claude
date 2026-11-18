# -*- coding: utf-8 -*-
"""¿Cada plano de la REFERENCIA que pide material tiene un prompt/clip nuestro? (réplica plano a plano)

    python scripts/verificar/planos_vs_prompts.py <TANDA> [--hasta 70]

Por pieza del spec (`guiones/<TANDA>/_bloques-*.json`, campo `winner` = la referencia):
  · lee los planos del preflight (`Downloads/<TANDA>/_referencias/_preflight/<ref>.planos.txt`);
  · PIEZA A-ROLL: piden material los planos `mudo` (b-roll a pantalla completa) y los que traen algo
    ENCIMA del que habla («pantalla dividida», «insert», «recuadro»). Cada uno tiene que estar citado
    en la `nota` de una entrada de b-roll de la pieza (`broll` / `broll_files`) como «<ref> plano N»;
  · PIEZA VO SOBRE B-ROLL (existe `_raw/cN-planos.md`): TODOS los planos piden clip; cada plano tiene
    que caer dentro del tramo «ref a-b s» de algún `### ▸ Clip NN`.
Lo que se deja afuera a propósito se declara en la sección de la pieza del guión:
    PLANO FUERA: jj1 plano 13, 18 — la otorrino a pantalla completa: es nuestro a-roll
`--hasta S` (default 70 en a-roll): sólo los planos que EMPIEZAN antes de S — las referencias largas
(jj1, 5 min) se replican en su primer minuto; el resto es un plano largo del que habla.
Sale 1 si falta alguno. Nació el 01-10: R68-c1 llegó a edición sin los 4 planos del hook (3 splits +
1 insert) porque el doc decía «los genera Leandro» y ningún control contaba planos contra prompts.

07-11 (Leandro: «habla a cámara» + «misma escenografía entre planos»), sólo si el análisis trae lo medido
(`_analisis/<ref>_PLANOS.json` o `<ref>.json` con `habla_camara` / `espacio` por plano; tandas viejas → se saltea):
  · ROJO: dos entradas de b-roll cuyo plano es del MISMO espacio (E2) declaran `"lugar"` distinto (mismo lugar =
    mismas palabras en todos sus prompts). Si el detector se equivocó y son lugares distintos: «OTRO ESPACIO» en la nota.
  · aviso: entrada con `lugar` cuyo prompt de imagen no lo nombra · entrada de un espacio sin `lugar`.
  · aviso (07-11, Leandro: «si existen diferencias entre planos de un mismo espacio, debes promptear también esas
    diferencias»): dos entradas del mismo espacio, de planos DISTINTOS, con prompts casi iguales sin el lugar
    (≥ U_IGUALES) → no escribieron lo que cambia (quién, dónde está, hacia dónde mira/de perfil, objetos).
  · aviso: PLANO FUERA con un plano medido MUDO seguro (mira sin hablar / persona muda / sin cara) en una ref que habla
    A CÁMARA (en entrevistas el que escucha también es a-roll: no se mira). Medido sobre H70–H73: 51 de 306 planos
    FUERA saltaban (la mitad, PR03/S13 = entrevista) → aviso «mirá el cuadro», no rojo.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import tanda_nombre as TN  # noqa: E402  (16-10) H29 nuevo / R76 viejo: la carpeta de Downloads y la de guiones salen del resolvedor
DIR_TANDA = {}   # `--dl <carpeta>` fuerza la de Downloads (ya no hace falta: la resuelve tanda_nombre)


def _dl(T):
    return DL / DIR_TANDA[T] if T in DIR_TANDA else TN.dl_dir(T)
ENCIMA = re.compile(r"pantalla dividida|insert|recuadro|superpuest", re.I)


def num(s):
    return float(s.replace(",", "."))


def _id(s):
    """Número de plano: «12» → 12 · «3b» → "3b" (plano compuesto de la auditoría)."""
    s = s.strip().lower()
    return int(s) if s.isdigit() else s


def _ids(s):
    """Todos los números de plano citados en un texto («plano 3b, 4 y 7» → {"3b", 4, 7}; «1-5» → 1..5).
    06-11 (SPEC H70): el rango «1-5» se leía como 1 y 5 → el agente tuvo que escribir 69 planos uno por uno."""
    s = s.lower()
    out = set()
    for a, b in re.findall(r"(?<![\d.,])(\d+)\s*[-–]\s*(\d+)(?!\d|[.,]\d|[a-z])", s):
        if int(a) < int(b) <= int(a) + 200:
            out |= set(range(int(a), int(b) + 1))
    return out | {_id(z) for z in re.findall(r"\d+[a-z]?(?![a-z])", s)}


AROLL_RE = re.compile(r"nuestro a-?roll", re.I)


def fuera_de(seccion):
    """Planos de las líneas `PLANO FUERA:` de UNA pieza → (todos, sólo los de «es nuestro a-roll»).
    07-11: las líneas mezclan a-roll y «sin equivalente en nuestro texto» (b-roll que sobra): el aviso de a-roll mudo
    y la marca «MISMO ESPACIO que el A-ROLL» miran SÓLO las de a-roll."""
    todos, aroll = set(), set()
    for l in re.findall(r"^PLANO FUERA:(.*)$", seccion or "", re.M):
        ids = _ids(l.split("—")[0].split("plano", 1)[-1])
        todos |= ids
        if AROLL_RE.search(l):
            aroll |= ids
    return todos, aroll


def guion_de(T):
    gdir = TN.guiones_dir(T)
    return next((p.read_text(encoding="utf-8") for p in sorted(gdir.glob("mentra-*.md"))
                 if "avatar-bloques" not in p.name and "PARTE 1" in p.read_text(encoding="utf-8")), "")


def seccion_de(guion, n):
    sec = re.search(rf"^## {n} ·.*?$(.*?)(?=^## \d+ ·|\Z)", guion, re.S | re.M)
    return sec.group(1) if sec else ""


def _orden(z):
    return (int(re.match(r"\d+", str(z)).group()), str(z))


def planos_de(T, ref):
    """[(n, t0, t1, modo, resto)] de la referencia. Fuente, en orden (03-10, R70/R71 no tienen preflight y el
    gate salía «sin preflight» = verde ciego): la AUDITORÍA (`_auditoria/<ref>.md`, manda) → el análisis del
    sistema (`_analisis/<ref>.json`, `analizar_referencias.py`) → el preflight viejo (`_preflight/<ref>.planos.txt`).
    `modo`: «mudo» para b-roll y placa, «habla» para a-roll."""
    R = _dl(T) / "_referencias"
    au = R / "_auditoria" / f"{ref}.md"
    if au.exists():
        out = []
        en_tabla = False
        for ln in au.read_text(encoding="utf-8").splitlines():
            # SÓLO la tabla de planos (la que tiene encabezado «| # | s | tipo |»): la auditoría trae otras
            # tablas con filas «| n | a-b |» (jj3: «5. Plano de referencia → nuestro plan» → 103 en vez de 55)
            if ln.startswith("|") and re.match(r"^\|\s*#\s*\|\s*s\s*\|\s*tipo\b", ln, re.I):
                en_tabla = True
                continue
            if en_tabla and not ln.startswith("|"):
                if out:
                    break
                continue
            # tipo = la celda ENTERA (03-10: jj4 dice «VIDEO (render cinematográfico…)»; con `\w+` sólo
            # entraban las filas de tipo de una palabra y de 47 se leía 1 → «26 clips» falso)
            # ✅ 04-10: también filas con número COMPUESTO («3b», jj1) y tiempos aproximados o con nota
            # («6,60-~7,10», «~7,2-9,10», «143,87-144,59 (0,7 s)»): jj3 leía 48 de 55. Las transiciones «(T1)» no son planos.
            m = re.match(r"^\|\s*(\d+[a-z]?)\s*\|\s*~?\s*([\d,.]+)\s*-\s*~?\s*([\d,.]+)[^|]*\|([^|]*)\|(.*)$", ln) \
                if en_tabla else None
            if m:
                out.append((_id(m.group(1)), num(m.group(2)), num(m.group(3)),
                            "habla" if re.match(r"\s*a-?roll\b", m.group(4), re.I) else "mudo", m.group(5)))
        if out:
            return out
    an = R / "_analisis" / f"{ref}.json"
    if an.exists():
        pl = json.loads(an.read_text(encoding="utf-8")).get("planos", [])
        return [(i + 1, float(p["t0"]), float(p["t1"]), "habla" if p.get("quien") == "aroll" else "mudo",
                 f"{p.get('composicion', '')} {p.get('desc', '')}") for i, p in enumerate(pl)]
    pf = R / "_preflight" / f"{ref}.planos.txt"
    if pf.exists():
        return [(int(k), float(t0), float(t1), modo, resto) for k, t0, t1, modo, resto in
                re.findall(r"^\s*(\d+)\.\s+([\d.]+)-\s*([\d.]+)\s+(\S+)\s+(.*(?:\n\s{6,}.*)?)$", pf.read_text(encoding="utf-8"), re.M)]
    return []


PALABRA = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+")
MUDOS = {"mira_sin_hablar": "mira sin hablar", "persona_muda": "persona muda", "sin_cara": "sin cara"}
U_IGUALES = 0.90   # parecido (difflib) de 2 prompts del mismo espacio, sin el lugar, desde el que «no dice qué cambia»


def planos_de_nota(nota, planos, ref):
    """Planos de la ref que cubre UNA entrada: por TIEMPO («a-b s» → el que más solapa) o, sin tiempo, los citados."""
    t = re.search(r"([\d]+(?:,\d+)?)\s*-\s*([\d]+(?:,\d+)?)\s*s\b", nota)
    if t:
        x, y = num(t.group(1)), num(t.group(2))
        mejor = max(planos, key=lambda p: min(p[2], y) - max(p[1], x))
        if min(mejor[2], y) - max(mejor[1], x) > 0:
            return {mejor[0]}
    out = set()
    for m in re.finditer(rf"{ref}\s+planos?\s+((?:\d+[a-z]?(?![a-z])|[,\s-]|\by\b)+)", nota):
        out |= _ids(m.group(1))
    return out


def reuso_ref(T, ref, planos):
    """07-11 noche (Leandro «como la referencia»): grupos de planos que en la ref son el MISMO clip (igual o espejado)
    y mosaicos 2×2, mapeados a los `planos` del gate por TIEMPO (la auditoría numera distinto que el análisis).
    -> [(tipo, ids, fuentes)]: «mismo clip» (fuentes = ids) o «mosaico» (ids = [el mosaico], fuentes = sus cuartos).
    [] si el `_PLANOS.json` no trae `repetidos` (anterior a espacios v4)."""
    pj = _dl(T) / "_referencias" / "_analisis" / f"{ref}_PLANOS.json"
    if not pj.exists() or not planos:
        return []
    d = json.loads(pj.read_text(encoding="utf-8"))
    if "repetidos" not in d:
        return []
    tt = {p["plano"]: (float(p["t0"]), float(p["t1"])) for p in d.get("planos", [])}

    def mapa(k):
        if k not in tt:
            return None
        x, y = tt[k]
        mejor = max(planos, key=lambda p: min(p[2], y) - max(p[1], x))
        return mejor[0] if min(mejor[2], y) - max(mejor[1], x) > 0 else None
    out = []
    for g in d["repetidos"]:
        ids = [i for i in map(mapa, g["planos"]) if i is not None]
        out.append(("mismo clip", ids, ids))
    for m in d.get("mosaicos") or []:
        a = mapa(m["plano"])
        if a is not None:
            out.append(("mosaico", [a], [i for i in map(mapa, m["de"]) if i is not None]))
    return out


def medido(T, ref):
    """[(t0, t1, habla_camara|None, espacio|None)] del análisis (07-11) o [] si no trae nada medido."""
    an = _dl(T) / "_referencias" / "_analisis"
    for js in (an / f"{ref}_PLANOS.json", an / f"{ref}.json"):
        if js.exists():
            d = json.loads(js.read_text(encoding="utf-8"))
            pl = d.get("planos") or []
            if any(p.get("habla_camara") or p.get("espacio") for p in pl):
                return [(float(p["t0"]), float(p["t1"]), p.get("habla_camara"), p.get("espacio")) for p in pl], \
                    d.get("habla_camara")
    return [], None


def _sin_tildes(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def control_medido(T, ref, n, planos, fuera, entradas):
    """07-11: espacios + habla a cámara contra lo que escribió el agente → (rojos, avisos, líneas).
    `fuera` = sólo los planos de las líneas PLANO FUERA «es nuestro a-roll» (`fuera_de(...)[1]`)."""
    M, res_hc = medido(T, ref)
    if not M:
        return 0, 0, []
    por_n = {p[0]: p for p in planos}

    def en(p):   # plano de `planos_de` (auditoría o análisis) → fila medida que más solapa por tiempo
        best = max(M, key=lambda m: min(m[1], p[2]) - max(m[0], p[1]))
        return best if min(best[1], p[2]) - max(best[0], p[1]) > 0 else None
    rojos = avisos = 0
    L = []
    # habla: PLANO FUERA con un plano medido mudo (sólo si la ref habla A CÁMARA, no entrevista)
    pc = (res_hc or {}).get("pct") or {}
    entrevista = pc.get("habla_sin_mirar", 0) >= 0.15 and pc.get("habla_sin_mirar", 0) >= pc.get("habla_a_camara", 0)
    if not entrevista:
        mudos = []
        for k in sorted(fuera, key=_orden):
            m = en(por_n[k]) if k in por_n else None
            h = (m[2] if m else None) or {}
            if h.get("modo") in MUDOS and h.get("seguro"):
                mudos.append(f"{k} ({MUDOS[h['modo']]})")
        if mudos:
            avisos += 1
            L.append(f"   ⚠ PLANO FUERA con planos medidos MUDOS: {', '.join(mudos[:8])}{' …' if len(mudos) > 8 else ''} — "
                     "mirá el cuadro: si no habla a cámara es b-roll (selfie muda = VO), no a-roll")
    # espacios: mismo espacio → mismo `lugar`
    grupos, difs = {}, {}
    for b in entradas:
        nota = b.get("nota", "")
        esp = {m[3] for k in planos_de_nota(nota, planos, ref) if k in por_n
               for m in [en(por_n[k])] if m and m[3]}
        if len(esp) != 1 or "otro espacio" in nota.lower():
            continue
        e = esp.pop()
        lug = (b.get("lugar") or "").strip()
        nb = b.get("nanobanana") or ""
        grupos.setdefault(e, []).append((b.get("id", "?"), lug))
        if nb and not nb.startswith("Sobre «") and "ENDCARD" not in nb:
            difs.setdefault(e, []).append((b.get("id", "?"), frozenset(planos_de_nota(nota, planos, ref)), lug, nb,
                                           (b.get("cambia") or "").strip()))
        if not lug:
            avisos += 1
            L.append(f"   ⚠ {b.get('id')}: su plano es del espacio {e} (lugar repetido en la ref) y la entrada no declara \"lugar\"")
        elif not nb.startswith("Sobre «") and "ENDCARD" not in nb and _sin_tildes(lug) not in _sin_tildes(nb):
            avisos += 1
            L.append(f"   ⚠ {b.get('id')}: espacio {e} · el prompt de imagen no dice su lugar «{lug}»")
    for e, xs in sorted(grupos.items()):
        distintos = {lug for _, lug in xs if lug}
        if len(distintos) > 1:
            rojos += 1
            L.append(f"   ⛔ espacio {e}: {len(distintos)} lugares distintos en el mismo espacio ("
                     + " · ".join(f"{i} «{lug}»" for i, lug in xs if lug)[:300]
                     + ") → las MISMAS palabras en todas (o «OTRO ESPACIO» en la nota si de verdad son lugares distintos)")
    # 07-11 (Leandro): mismo espacio, OTRO plano → el prompt escribe lo que CAMBIA (quién está, dónde está dentro del
    # lugar, hacia dónde mira / de perfil, objetos en mano o del fondo que aparecen/faltan, encuadre). Dos prompts de
    # planos distintos casi iguales sin el lugar = no se escribieron las diferencias → aviso (puede que no haya ninguna).
    # Cada entrada que NO es el 1.er plano del espacio declara `"cambia"` (lo distinto, con las mismas palabras que su
    # nanobanana; «nada» si de verdad no cambia nada); el prompt tiene que contener esas palabras.
    from difflib import SequenceMatcher
    for e, xs in sorted(difs.items()):
        if len({p for x in xs for p in x[1]}) < 2:
            continue
        xs = sorted(xs, key=lambda x: min((_orden(p) for p in x[1]), default=(9e9,)))
        sin = [x[0] for x in xs[1:] if not x[4]]
        if sin:
            avisos += 1
            L.append(f"   ⚠ espacio {e}: {', '.join(sin[:6])}{' …' if len(sin) > 6 else ''} sin \"cambia\" — qué tiene ese "
                     f"plano distinto del 1.º del espacio ({xs[0][0]}): quién está, dónde está en el lugar, hacia dónde "
                     "mira/de perfil, objetos en mano o del fondo")
        for ia, _, _, na, cam in xs[1:]:
            if not cam or _sin_tildes(cam) in ("nada", "ninguno", "ninguna"):
                continue
            pal = [w for w in PALABRA.findall(_sin_tildes(cam)) if len(w) >= 4]
            if pal and sum(w in _sin_tildes(na) for w in pal) < len(pal) / 2:
                avisos += 1
                L.append(f"   ⚠ {ia}: declara \"cambia\" «{cam[:80]}» pero su prompt de imagen no lo dice")
        for i in range(len(xs)):
            for j in range(i + 1, len(xs)):
                (ia, pa, la, na, _), (ib, pb, lb, nb_, _) = xs[i], xs[j]
                if not pa or not pb or pa == pb:
                    continue
                sa, sb = (_sin_tildes(x).replace(_sin_tildes(lg), " ") if lg else _sin_tildes(x)
                          for x, lg in ((na, la), (nb_, lb)))
                if SequenceMatcher(None, sa, sb).ratio() >= U_IGUALES:
                    avisos += 1
                    L.append(f"   ⚠ espacio {e}: {ia} y {ib} son planos distintos con prompts casi iguales — escribí lo "
                             "que CAMBIA (quién está, dónde está en el lugar, hacia dónde mira/de perfil, objetos)")
    return rojos, avisos, L


def clips_para_cubrir(T, ref, planos, seccion):
    """VO sobre b-roll (Leandro 03-10: «si el video de referencia b-roll tiene menos texto que el guión, es
    necesario implementar más planos que cubran el guión»). Nuestra VO = las líneas `[ETQ]` de la sección de la
    pieza; la de la ref = su transcripción (`_referencias/edit/transcripts/<ref>.json`). Nuestra VO dura lo que
    tardaría la voz de la ref en decirla (sus palabras/s) y se cubre al ritmo de corte de la ref (su largo medio
    de plano). → (clips necesarios, palabras nuestras, palabras ref, s de VO, s por plano) o None si no es más
    largo o se declaró `CLIPS DECLARADOS: cN`. Lo contrario (guión MÁS CORTO) es el DESCANSO VISUAL, otra regla."""
    if re.search(r"^CLIPS DECLARADOS:", seccion, re.M):
        return None
    nuestras = sum(len(PALABRA.findall(re.sub(r"`\[[^\]]*\]`", "", l)))
                   for l in seccion.splitlines() if l.startswith("`["))
    tj = _dl(T) / "_referencias" / "edit" / "transcripts" / f"{ref}.json"
    if not nuestras or not tj.exists() or not planos:
        return None
    w = [x for x in json.loads(tj.read_text(encoding="utf-8")).get("words", []) if PALABRA.search(x.get("word", x.get("text", "")))]
    if len(w) < 5:
        return None
    span = max(float(w[-1]["end"]) - float(w[0]["start"]), 1.0)
    if nuestras <= len(w) * 1.05:
        return None
    vo = nuestras / (len(w) / span)
    medio = (planos[-1][2] - planos[0][1]) / len(planos)
    import math
    return math.ceil(vo / medio), nuestras, len(w), vo, medio


def control_off_screen(sj, md, broll=None):
    """12-11 (Leandro, H74 c4: «en los planos del video de referencia, no se ven ojos… 'super close-up en la boca, ojos
    off-screen'»): lo que el spec declara FUERA DE CUADRO (`off_screen`, scripts/comun/off_screen.py) contra el doc de
    bloques. ⛔ madre o bloque que nombra la mirada/«ojos» con ojos o cara fuera · «gesticula … manos» con las manos
    fuera · falta la frase. No usa la referencia: corre aunque la tanda no tenga planos medidos. → (rojos, líneas)"""
    broll = [b for b in (sj.get("broll", []) if broll is None else broll) if b.get("off_screen")]
    cre = {n: c for n, c in (sj.get("creativos") or {}).items() if c.get("off_screen")}
    if not (cre or broll):
        return 0, []                                # sin off_screen: ni importa el parser (la tanda sale igual que antes)
    import off_screen as OS
    sys.path.insert(0, str(EDIC / "scripts" / "pdf"))
    import pdf_produccion_desde_bloques as PB      # el parser del doc: madres, bloques y b-roll por pieza
    if not md or not Path(md).exists():
        return 1, ["   ⛔ off-screen: el spec declara `off_screen` y no está el doc `*-avatar-bloques.md`"]
    doc, L = PB.piezas_del_doc(md), []
    ok = lambda oc: oc and not OS.validar(oc)      # noqa: E731  (mal declarado → lo dice armar_bloques)
    for n, c in sorted(cre.items(), key=lambda kv: int(kv[0])):
        pz = doc.get(int(n)) or {"imagenes": [], "bloques": []}
        vistas = {nom for nom, _, _ in pz["imagenes"]}
        L += [f"   ⛔ off-screen c{n}: «{nom}» declarada y no está en el doc" for nom in c["off_screen"] if nom not in vistas]
        for nom, _, pr in pz["imagenes"]:
            oc = OS.de_imagen(c, nom)
            L += [f"   ⛔ off-screen c{n} madre «{nom}»: {p}" for p in (OS.revisar(pr or "", oc, nom in c["off_screen"])
                                                                    if ok(oc) else [])]
        for img, et, bl in pz["bloques"]:
            oc = OS.de_imagen(c, img)
            L += [f"   ⛔ off-screen c{n} [{et}] «{img}»: {p}" for p in (OS.revisar(bl, oc) if ok(oc) else [])]
    nb = {b["id"]: b.get("nanobanana") or "" for p in doc.values() for b in p["broll"]}
    for b in broll:
        L += [f"   ⛔ off-screen b-roll {b.get('id')}: {p}" for p in
              (OS.revisar(nb.get(b.get("id"), ""), b["off_screen"]) if ok(b["off_screen"]) else [])]
    return len(L), L


def main():
    a = sys.argv[1:]
    hasta = 70.0
    if "--hasta" in a:
        i = a.index("--hasta")
        hasta = float(a[i + 1])
        del a[i:i + 2]
    if not a:
        print(__doc__)
        return 2
    T = a[0]
    if "--dl" in a:
        DIR_TANDA[T] = a[a.index("--dl") + 1]
    gdir = TN.guiones_dir(T)
    spec = next(iter(sorted(gdir.glob("_bloques-*.json"))), None)
    if spec is None:
        print(f"no encontré el spec en `{gdir}`")
        return 2
    sj = json.loads(spec.read_text(encoding="utf-8"))
    todos = list(sj.get("broll", []))
    for bf in sj.get("broll_files", []):
        if (spec.parent / bf).exists():
            todos += json.loads((spec.parent / bf).read_text(encoding="utf-8"))
    guion = guion_de(T)
    faltan = avisos = cortos = espacio_rojo = 0
    off_rojo, lineas = control_off_screen(sj, next(iter(sorted(gdir.glob("*-avatar-bloques.md"))), None), todos)
    for ln in lineas:
        print(ln)
    for n, cr in sorted((sj.get("creativos") or {}).items(), key=lambda kv: int(kv[0])):
        ref = cr.get("winner")
        planos = planos_de(T, ref) if ref else []
        if not planos:
            print(f"c{n}: — sin referencia o sin planos medidos (auditoría, análisis ni preflight de `{ref}`)")
            avisos += 1
            continue
        sec = re.search(rf"^## {n} ·.*?$(.*?)(?=^## \d+ ·|\Z)", guion, re.S | re.M)
        fuera, fuera_aroll = fuera_de(sec.group(1) if sec else "")
        raw = gdir / "_raw" / f"c{n}-planos.md"
        if raw.exists():   # VO sobre b-roll: todo plano pide clip, se cruza por el tramo «ref a-b s»
            tramos = [(num(x), num(y)) for x, y in re.findall(r"ref\s+([\d,.]+)\s*-\s*([\d,.]+)\s*s", raw.read_text(encoding="utf-8"))]
            piden = planos
            nclips = len(re.findall(r"^### ▸ Clip", raw.read_text(encoding="utf-8"), re.M))
            pide = clips_para_cubrir(T, ref, planos, sec.group(1) if sec else "")
            if pide and nclips < pide[0]:
                print(f"c{n} ({ref}): ⚠ GUIÓN MÁS LARGO que la referencia ({pide[1]} vs {pide[2]} palabras, ~{pide[3]:.0f} s de VO) → "
                      f"hacen falta ≥ {pide[0]} clips al ritmo de la ref ({pide[4]:.1f} s por plano) y hay {nclips}: "
                      f"agregar {pide[0] - nclips} plano(s) que cubran el guión (o `CLIPS DECLARADOS: c{n} — motivo`)")
                cortos += 1
            if not tramos:   # raw sin «ref a-b s» por clip (formato viejo, R68-c3): sólo se puede comparar la CUENTA
                dif = len(planos) - nclips
                print(f"c{n} ({ref}): {len(planos)} planos · {nclips} clips · el raw no declara «ref a-b s» por clip → "
                      + ("cuenta OK" if dif <= 0 else f"⚠ {dif} plano(s) más que clips (no se puede decir cuáles: agregar «ref a-b s» a cada clip)"))
                avisos += dif > 0
                continue
            cubre = lambda p: any(min(p[2], y) - max(p[1], x) > 0.2 for x, y in tramos)   # se solapan >0,2 s
            tipo = f"VO · {len(tramos)} clip(s) con tramo de la ref"
        else:              # a-roll: piden material los mudos y los que traen algo encima
            piden = [p for p in planos if p[1] < hasta and (p[3] == "mudo" or ENCIMA.search(p[4]))]
            # ⛔ Por TIEMPO, no por número de plano: re-correr el preflight RENUMERA (jj6: la nota «plano 8 ·
            # 15,5-17,0 s» es hoy el plano 6). Cada entrada cubre UN plano: el que más solapa con su «a-b s».
            # Sin tiempo en la nota, vale el número citado («<ref> plano N»).
            citados = set()
            for b in todos:
                if not (b.get("id", "").startswith(f"c{n}-") or f"c{n} " in b.get("para", "")):
                    continue
                citados |= planos_de_nota(b.get("nota", ""), planos, ref)
            cubre = lambda p: p[0] in citados
            tipo = f"a-roll · planos cubiertos por las entradas (por tiempo): {sorted(citados, key=_orden) or '—'}"
        # 07-11 noche (Leandro «como la referencia»): el plano que en la ref REUSA un clip (igual/espejado) o es un
        # MOSAICO de otros NO pide otro prompt si su clip fuente ya tiene entrada → se reusa en edición
        con = {p[0] for p in planos if cubre(p)}
        reus = set()
        for _t, ids, fuentes in reuso_ref(T, ref, planos):
            if con & set(fuentes):
                reus |= set(ids) - con
        sin = [p for p in piden if not cubre(p) and p[0] not in fuera and p[0] not in reus]
        print(f"c{n} ({ref}): {len(planos)} planos · piden material {len(piden)} · declarados fuera {len(fuera & {p[0] for p in piden})} · "
              f"SIN prompt {len(sin)}   [{tipo}]")
        r_piden = sorted((reus & {p[0] for p in piden}) - set(fuera), key=_orden)   # FUERA (condensado) no se reusa
        if r_piden:
            print(f"   reusa como la ref (07-11): plano(s) {', '.join(map(str, r_piden))} = mismo clip / mosaico de un plano "
                  "con prompt → sin prompt propio (se reusa en edición; lo lista la ficha)")
        for p in sin[:8]:
            print(f"   falta: plano {p[0]} · {p[1]:.1f}-{p[2]:.1f} s · {p[3]} · {' '.join(p[4].split())[:120]}")
        if len(sin) > 8:
            print(f"   … y {len(sin) - 8} más")
        faltan += len(sin)
        entradas = [b for b in todos if b.get("id", "").startswith(f"c{n}-") or f"c{n} " in b.get("para", "")]
        r_, a_, lineas = control_medido(T, ref, n, planos, fuera_aroll, entradas)
        for ln in lineas:
            print(ln)
        espacio_rojo += r_
        avisos += a_
    print("\n" + ("OK — cada plano de las referencias tiene su prompt o está declarado fuera" if not faltan else
                  f"{faltan} plano(s) sin prompt: agregar la entrada (citando «<ref> plano N» en la `nota`) o declarar "
                  "`PLANO FUERA: <ref> plano N — motivo` en la sección de la pieza"))
    if cortos:
        print(f"{cortos} pieza(s) VO con el guión más largo que la referencia y menos clips de los que lo cubren")
    if espacio_rojo:
        print(f"{espacio_rojo} espacio(s) con lugares distintos entre sus prompts (mismo lugar = mismas palabras)")
    if off_rojo:
        print(f"{off_rojo} prompt(s) que contradicen su `off_screen` (nombran lo que queda fuera de cuadro)")
    return 1 if faltan or cortos or espacio_rojo or off_rojo else 0


if __name__ == "__main__":
    sys.exit(main())
