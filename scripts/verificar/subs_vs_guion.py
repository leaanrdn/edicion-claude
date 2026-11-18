# -*- coding: utf-8 -*-
"""subs_vs_guion.py — GATE: lo que QUEDÓ QUEMADO en los subtítulos contra el texto de los BLOQUES.

    python scripts/verificar/subs_vs_guion.py R66 c5
    python scripts/verificar/subs_vs_guion.py R66 c1 c2 c4 c6
    python scripts/verificar/subs_vs_guion.py R65 ad1 … --guion guiones/R65/mentra-r65-martes-7.md

Sale 1 si hay alguna diferencia NO declarada. Corre en `editar.py` entre `subs` y `cartel` (paso
`qa_subs`): en rojo NO se entrega.

⛔ POR QUÉ EXISTE (Leandro, 27-09: *«siento que no VERIFICAS los guiones de los bloques para los
subtítulos… debes verificar par a par transcripción-bloques»*). En R66-c5 el subtítulo de 21,38 s
decía «Provémentra sin» donde el bloque dice «Probé Mentra sin», y se entregó con todo en verde:
  · `qa_final_video` transcribe el entregable pero NO lo compara contra el guión.
  · `qa_subs_guion.py` (en `qa_build`) SÍ lo vio — pero mide el `timeline.json`, no el `.ass`, y
    **sale siempre 0**: imprime y deja pasar. Un gate que no corta es un aviso que nadie lee.
Este mide lo que de verdad se quema (`edit/master.ass`, sin tags y sin las capas duplicadas de la
silueta/karaoke) contra el texto de cada bloque, y CORTA.

DE DÓNDE SALE CADA LADO
  · SUB: `edit/master.ass`. Las capas de sombra repiten el renglón y el karaoke lo repite una vez
    por palabra: se funden por (texto, ventana). El tiempo de cada palabra es el del evento de
    karaoke que la resalta; sin karaoke, el del renglón.
  · GUIÓN: el `.md` de la tanda (`_edicion.json` → `guion`), sección `## N ·`, una línea `[SECCIÓN]`
    por bloque, sin rótulos de hablante (`A:` / `VO:`). El ORDEN y la selección de bloques salen
    de los takes del job/timeline (el `seccion` de cada take; bloque repartido en dos takes se
    cuenta una vez). Take sin `seccion` (R65 y antes) → su `g`. Sin takes (VO sobre b-roll,
    `build_av`) → todos los bloques de la pieza en orden.
  · NO son guión y NO se esperan: el RELLENO (`relleno` / `relleno_inicio` del spec
    `_bloques-*.json`) y el ancla «Corte.». Si aparecen en el sub se reportan como RELLENO: es
    audio que el corte dejó pasar, no un error de subtítulo.

LA COMPARACIÓN: minúscula, sin puntuación, sin tildes, número escrito = cifra («sesenta» = «60»,
«5.000» = «5000», y desde el 14-11 también los de VARIAS palabras: «treinta y cuatro» = «34», «cinco mil» =
«5 .000», «tres por dos» = «3x2», «noventa por ciento» = «90%» — regla única en `numeros_es.py` de la skill). Tipos: PEGADA (dos del guión en una del sub: «Provémentra» ↔ «Probé Mentra»),
PARTIDA (al revés), SUSTITUCIÓN, FALTA (el guión la dice y el sub no), EXTRA, RELLENO.

QUÉ SE HACE CON CADA UNA
  · Error de Whisper (suena igual, se escribe distinto) → `fix` del job (token → texto; también
    PARTE: `"provémentra": "probé mentra"`) o `fix_seq` (secuencia → texto; UNE:
    `"pro bémentra": "probé mentra"`) y `editar.py <T> <p> --desde subs`. Nunca el `.ass` a mano.
  · Habla REAL distinta del guión (el clip dijo otra cosa) → el sub sigue al AUDIO y se DECLARA en
    `edit/subs_declarado.json`:
        {"declaradas": [{"sub": "aguantate", "guion": "aguantátelo", "motivo": "el clip lo dice así"}]}
    `sub`/`guion` se comparan normalizados; sin `motivo` no cuenta.
  · FALTA/EXTRA grandes → es el corte (take mal recortado), no el sub: `qa_cortes` / el job.
"""
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _ruta import edit as _edit, tanda as _tanda  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]

# ── números (14-11): LA regla de `numeros_es.py`, la misma con la que `subs.py` quema. Antes se LEÍA la tabla NUM de
# subs.py con regex, palabra por palabra: «34» contra «treinta y cuatro» daba ROJO y la sugerencia de abajo mandaba a
# poner `fix: "34": "treinta y cuatro"` → 11 piezas entregadas con el número en palabras (H70-LEAN, H72-LEAN, H73-LEAN).
# Ahora cada lado se FUNDE (`_N.fundir`: un número de varias palabras = un ítem) y se compara en forma canónica.
sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll"))
import numeros_es as _N  # noqa: E402


def pelar(w):
    """Sólo para COMPARAR: minúscula, sin tildes, sin puntuación, número en cifra canónica («cinco mil» = «5.000» =
    «5 .000» → «5000»). `w` puede ser un ítem fundido de varias palabras."""
    return " ".join(_N.comparables(w))


def palabras(txt):
    """Las palabras de un texto, con cada número de varias palabras fundido en un ítem."""
    return _N.fundir([p for p in txt.split() if pelar(p)])


# ────────────────────────────────────────────────────────────────── el SUB (master.ass)

def leer_ass(ass, fiel=False):
    """[(palabra_tal_cual, t)] en orden de pantalla, sin duplicados de capa."""
    evs = []
    # ⚠ La cantidad de campos sale del `Format:` de [Events] (subs.py escribe 9, no los 10 del
    # estándar) y el texto trae comas adentro (`\pos(540,1450)`): partir a ciegas en 10 mezcla
    # los tags con el texto.
    nf = 10
    _lineas = ass.read_text(encoding="utf-8").splitlines()
    _kbold = any(l.startswith("Dialogue:") and ",KCaja," in l for l in _lineas)   # 11-11: k-bold con caja (karaoke de caja)
    hay_sub = sum(1 for l in _lineas if l.startswith("Dialogue:") and ",Sub," in l) >= 30
    # (11-10, editor de retoques, piloto R74P ad2) `subs.py` SACA el Sub donde pone un preset (`_PID`): ignorar todo Preset
    # con ≥30 Sub dejaba esas palabras sin contar → FALTA. Un Preset cuenta si NINGÚN Sub cubre su tiempo.
    def _t(s):
        h, m, x = s.strip().split(":")
        return int(h) * 3600 + int(m) * 60 + float(x)
    _sub_iv = [(_t(l.split(",")[1]), _t(l.split(",")[2])) for l in _lineas if l.startswith("Dialogue:") and ",Sub," in l]

    def _cubierto(a, b):
        return any(min(b, y) - max(a, x) > 0.05 for x, y in _sub_iv)
    for l in _lineas:
        if l.startswith("Format:") and "Text" in l and "Layer" in l:
            nf = len(l.split(":", 1)[1].split(","))
        # 29-09: un preset con permiso «detrás de cabeza» queda como Comment (estilo PresetDetras) en master.ass:
        # detras_cabeza.py lo quema DEBAJO de la persona, pero está en pantalla igual → se lee como uno más
        if not (l.startswith("Dialogue:") or (l.startswith("Comment:") and ",PresetDetras," in l)):
            continue
        f = l.split(",", nf - 1)
        if f[3].strip() == "PresetDetras":
            f[3] = "Preset"
        # (11-10, editor de retoques V21) RENGLÓN EXTRA del subtítulo (el «+» del borde de la caja): texto declarado a mano, NO es voz →
        # no entra a la comparación contra el guión (subs.py lo marca con Name «renglon_extra»).
        if len(f) > 4 and f[4].strip() == "renglon_extra":
            continue
        # 29-09 noche (modo CURADO, FOUNDER ad4): hay subtítulo estándar (estilo Sub, un evento por palabra) Y carteles
        # Preset ESCRITOS AL FINAL del archivo → en orden de archivo el bloque de carteles salía como un EXTRA gigante
        # (233 palabras de sub + 57). Los carteles duplican palabras que el Sub ya dice y su fidelidad la mide
        # `ugc_dinamico --plan` → con ≥30 eventos Sub, los Preset no entran a la comparación.
        # (11-10) en modo FIEL (ugc-dinámico, FOUNDER) sigue como antes: sus Preset son cuadros de animación de
        # 0,03 s (FOUNDER-R2-GON ad1/ad2 daban INVISIBLE/EXTRA) → con ≥30 Sub se ignoran todos.
        if f[3].strip() == "Preset" and hay_sub and (fiel or _cubierto(_t(f[1]), _t(f[2]))):
            continue
        if _kbold and f[3].strip() == "KCaja":
            continue                        # 11-11 H29 ad7: la capa de la CAJA del k-bold repite el texto del Sub (no es voz)
        if len(f) < nf or "\\p1" in f[-1]:
            continue                        # la caja del title card es un dibujo, no texto
        raw = f[-1]
        txt = re.sub(r"\{[^}]*\}", "", raw).replace("\\N", " ").replace("\\n", " ")
        txt = " ".join(txt.split())
        if not txt:
            continue
        # la palabra RESALTADA del karaoke: la que abre un \1c de color que no es blanco ni negro
        hl = None
        m = re.search(r"\\1c&H[0-9A-Fa-f]{6}&" if (_kbold and f[3].strip() == "Sub") else r"\\1c&H(?!FFFFFF&)(?!000000&)[0-9A-Fa-f]{6}&", raw)   # 11-11 k-bold: la activa va en blanco sobre la caja
        if m:
            pre = re.sub(r"\{[^}]*\}", "", raw[:m.start()]).replace("\\N", " ")
            hl = len(pre.split())
        evs.append((ts(f[1]), ts(f[2]), txt, hl, int(f[0].split(":")[1].strip() or 0), f[3].strip()))
    # ⚠ Se agrupa en el ORDEN DEL ARCHIVO, no por tiempo: subs.py escribe cartel por cartel (capas
    # de sombra + un evento de karaoke por palabra). Ordenar por tiempo mezcla carteles cuando el
    # timeline colapsa palabras en el mismo instante (R66-c5 10,65 s: tres carteles con st igual)
    # y el gate reportaba EXTRA un cartel que en realidad estaba. Un cartel = eventos seguidos con
    # el mismo texto (dos carteles idénticos seguidos se funden: sale FALTA, se declara).
    chunks = []                             # [st, en, txt, {idx: t}, en_chunk]
    # (11-10) con Sub estándar, los Preset que reemplazan al Sub (ver `_cubierto`) van escritos AL FINAL del archivo:
    # se agrupan aparte y se INTERCALAN por tiempo entre los carteles del Sub (el orden del Sub no se toca)
    pre_evs = [e for e in evs if e[5] == "Preset"] if hay_sub else []
    if pre_evs:
        evs = [e for e in evs if e[5] != "Preset"]
    for st, en, txt, hl, lay, sty in evs:
        c = chunks[-1] if chunks else None
        # (08-10, R4-ANG ad2 «más y más y más», sub `palabra`): dos carteles IGUALES seguidos («y más» / «y más») se
        # fundían → FALTA falso. Las capas de UN cartel se SUPERPONEN en el tiempo; el cartel siguiente arranca cuando el
        # anterior termina → sólo se funde si se superpone (o si es un segmento de animación de Preset, que va pegado).
        if c is not None and c[2] == txt and (sty == "Preset" or st < c[1] - 0.005 or (_kbold and hl is not None and st <= c[1] + 0.005)):   # 11-11 k-bold: eventos por palabra seguidos, no superpuestos
            c[0], c[1] = min(c[0], st), max(c[1], en)
            if hl is not None:
                c[3].setdefault(hl, st)
            elif sty == "Preset":
                # 28-09: un renglón de PRESET se escribe como segmentos de animación de ~33 ms seguidos + un evento
                # quieto: lo que está en pantalla es el TRAMO entero, no el evento más largo (daba INVISIBLE falso)
                c[4] = max(c[4], c[1] - c[0])
            else:
                c[4] = max(c[4], en - st)
        else:
            chunks.append([st, en, txt, {hl: st} if hl is not None else {},
                           (en - st) if hl is None else 0.0])
    if pre_evs:
        pch = []
        for st, en, txt, hl, lay, sty in sorted(pre_evs, key=lambda e: e[0]):
            # (11-10, V9c) un renglón de DOS PALABRAS en capas distintas (LEVANTÁNDOTE capa 6 / CANSADO capa 7) intercala sus
            # segmentos de animación: se junta con el último chunk del MISMO texto que sigue pegado en el tiempo
            c = next((x for x in reversed(pch[-4:]) if x[2] == txt and st <= x[1] + 0.005), None)
            if c is not None:
                c[0], c[1] = min(c[0], st), max(c[1], en)
                c[4] = max(c[4], c[1] - c[0])
            else:
                pch.append([st, en, txt, {}, en - st])
        for pc in pch:
            k = next((i for i, c in enumerate(chunks) if c[0] > pc[0]), len(chunks))
            chunks.insert(k, pc)
    out = []
    for st, en, txt, hls, dur in chunks:
        dur = dur or (en - st)
        for k, w in enumerate(txt.split()):
            out.append((w, hls.get(k, st), dur))
    return _N.fundir([x for x in out if pelar(x[0])])   # 14-11: un .ass viejo puede traer «5 mil» en dos palabras


# un cartel que dura menos que esto no se llega a leer: el timeline COLAPSÓ sus palabras (en
# R66-c5 «había solución» quedó en 0,00 s porque el recorte interno se comió ese audio). 0,08 y
# no 0,15: un cartel de 2 palabras rápidas mide 0,14 s de habla real (R66-c4 «y lo») y eso es
# ritmo del chunker, no un colapso.
INVISIBLE_S = 0.08


def ts(s):
    h, m, x = s.strip().split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


# ────────────────────────────────────────────────────────────────── el GUIÓN (bloques)

ROTULO = re.compile(r"(?:(?<=\s)|^|(?<=/))\s*[A-ZÁÉÍÓÚÑ]{1,12}\d?\s*:(?=\s)")


def bloques_md(md, n):
    """{seccion: texto} + orden, de la sección `## n ·` del guión."""
    ms = list(re.finditer(r"^## (\d+)\s*·", md, re.M))
    i = next((k for k, m in enumerate(ms) if m.group(1) == str(n)), None)
    if i is None:
        return None, []
    sec = md[ms[i].start(): ms[i + 1].start() if i + 1 < len(ms) else len(md)]
    d, orden = {}, []
    for l in sec.splitlines():
        m = re.match(r"^`\[([^\]]+)\]`\s*(.*)$", l.strip())
        if not m:
            continue
        d[m.group(1).strip()] = limpiar(m.group(2))
        orden.append(m.group(1).strip())
    return d, orden


def limpiar(t):
    t = re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", t)       # acotaciones
    t = ROTULO.sub(" ", " " + t)
    t = t.replace("/", " ").replace("—", " ").replace("–", " ")
    t = re.sub(r"\bCorte\.", " ", t)                  # ancla vieja: no es guión
    return " ".join(t.split())


def spec_rellenos(tanda_nom, n):
    fs = sorted((EDIC / "guiones" / tanda_nom).glob("_bloques-*.json"))
    out = []
    for f in fs:
        try:
            c = json.loads(f.read_text(encoding="utf-8")).get("creativos", {}).get(str(n), {})
        except Exception:
            continue
        for k in ("relleno", "relleno_inicio"):
            for sk, v in (c.get(k) or {}).items():
                if not sk.startswith("_") and isinstance(v, str):
                    out.append((sk, [pelar(p) for p in palabras(v)]))
    return out


def guion_de_pieza(E, md_bl, orden):
    """[(palabra, bloque)] en el orden en que la pieza montó los takes."""
    job = json.loads((E / "job.json").read_text(encoding="utf-8")) if (E / "job.json").exists() else {}
    jt = job.get("takes") or []
    tl = json.loads((E / "timeline.json").read_text(encoding="utf-8")) if (E / "timeline.json").exists() else {}
    tt = tl.get("takes") or []
    avisos, seq, prev = [], [], None
    if tt and jt:
        for k, t in enumerate(tt):
            j = jt[t["i"]] if isinstance(t.get("i"), int) and t["i"] < len(jt) else (jt[k] if k < len(jt) else {})
            sec = j.get("seccion")
            if sec and md_bl and sec in md_bl:
                if sec == prev:
                    continue
                txt, rot = md_bl[sec], sec
                g = limpiar(j.get("g", ""))
                if g and _N.comparables(g) != _N.comparables(txt):
                    avisos.append(f"~ drift job↔guión en [{sec}]: el `g` del take no es el bloque del .md "
                                  f"(se compara contra el .md)")
            else:
                txt, rot = limpiar(j.get("g", "")), sec or j.get("m") or t.get("m") or f"take{k}"
            prev = sec
            seq += [(p, rot) for p in palabras(txt)]
    elif md_bl:
        avisos.append("~ sin takes en el job (VO sobre b-roll): se compara contra TODOS los bloques en orden")
        for sec in orden:
            seq += [(p, sec) for p in palabras(md_bl[sec])]
    return seq, avisos


# ────────────────────────────────────────────────────────────────── diff

def clasificar(op, g, s):
    jg, js = "".join(pelar(x) for x in g), "".join(pelar(x) for x in s)
    if op == "delete":
        return "FALTA"
    if op == "insert":
        return "EXTRA"
    if len(g) != len(s):
        parecido = SequenceMatcher(None, jg, js).ratio()
        if jg == js or parecido >= 0.75:
            return "PEGADA" if len(s) < len(g) else "PARTIDA"
    return "SUSTITUCIÓN"


def es_relleno(s_norm, rellenos):
    if not s_norm:
        return False
    for _, r in rellenos:
        if not r:
            continue
        txt_r = " " + " ".join(r) + " "
        if " " + " ".join(s_norm) + " " in txt_r:
            return True
    return False


def declaradas(E):
    f = E / "subs_declarado.json"
    if not f.exists():
        return []
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"   !! {f.name} no se pudo leer ({e})")
        return []
    out = []
    for x in d.get("declaradas", []):
        if not str(x.get("motivo", "")).strip():
            print(f"   ~ declarada sin motivo, NO cuenta: {x}")
            continue
        out.append((" ".join(pelar(p) for p in palabras(x.get("sub", ""))),
                    " ".join(pelar(p) for p in palabras(x.get("guion", ""))), x["motivo"]))
    return out


CASI_HOMOFONO = 0.70


def casi_homofono(sub_norm, guion_norm):
    """⛔ Casi-homófono → GANA EL GUIÓN, no se declara (Leandro 27-09). R65-ad5 llegó con «seca»/«se calma»,
    «pierde»/«pierda», «atendía»/«atendí a» y «fuiste un»/«fuiste a un» declarados como «habla real»
    (Whisper small+medium «confirmaban») y el gate los dejó pasar. Whisper no prueba nada ahí.
    Mide sin espacios: igual, parecido ≥ 0,70, o una elisión de ≤2 letras (FALTA/EXTRA de «a», «de»)."""
    a, b = sub_norm.replace(" ", ""), guion_norm.replace(" ", "")
    if not a or not b:
        return len(a or b) <= 2
    return a == b or SequenceMatcher(None, a, b).ratio() >= CASI_HOMOFONO


def es_subsecuencia(sub, gui):
    it = iter(gui)
    return all(any(x == y for y in it) for x in sub)


def revisar(tanda_nom, pieza, guion_md, n, fiel=False):
    """fiel=True (SÓLO piezas `"estilo": "ugc-dinamico"`, Leandro 28-09: los carteles RESUMEN «lo más fiel al
    guión posible»): que falten palabras del guión (FALTA) no es rojo; sí lo es toda palabra del sub que no esté
    en el guión en ese orden (EXTRA / SUSTITUCIÓN / PEGADA / PARTIDA)."""
    E = _edit(tanda_nom, pieza)
    ass = E / "master.ass"
    print(f"===== {tanda_nom} {pieza}  (guión {Path(guion_md).name} · pieza {n})"
          + ("  · modo FIEL ugc-dinámico: el cartel puede resumir, no inventar ni desordenar" if fiel else ""))
    if not ass.exists():
        print(f"   !! no existe {ass} — ¿se quemaron los subs?")
        return 1
    md = Path(guion_md).read_text(encoding="utf-8")
    md_bl, orden = bloques_md(md, n)
    if md_bl is None:
        print(f"   !! el guión no tiene una sección `## {n} ·`")
        return 1
    g, avisos = guion_de_pieza(E, md_bl, orden)
    for a in avisos:
        print(f"   {a}")
    s = leer_ass(ass, fiel)
    if not g:
        print("   !! no pude armar el texto de los bloques")
        return 1
    rell = spec_rellenos(Path(tanda_nom).name, n)
    decl = declaradas(E)
    pg, ps = [pelar(w) for w, _ in g], [pelar(x[0]) for x in s]
    sm = SequenceMatcher(None, pg, ps, autojunk=False)
    rojos = declaradas_usadas = resumidas = 0
    filas = []
    try:
        ocultos = [(float(a_), float(b_)) for a_, b_ in (json.loads((E / "job.json").read_text(encoding="utf-8")).get("ocultar_sub") or [])]
    except Exception:
        ocultos = []
    # ⛔ INVISIBLE: palabras que están en el .ass pero en un cartel de <0,15 s — el texto «coincide»
    # y aun así el espectador no lo lee. Pasa cuando el timeline colapsa varias palabras en el mismo
    # instante (R66-c5 10,65 s: «había solución» 0,00 s en pantalla). Es del TIMELINE, no del fix.
    k = 0
    while k < len(s):
        if s[k][2] < INVISIBLE_S:
            j = k
            while j < len(s) and s[j][2] < INVISIBLE_S:
                j += 1
            filas.append((s[k][1], "—", "INVISIBLE", " ".join(x[0] for x in s[k:j]),
                          f"cartel de {s[k][2]:.2f} s en pantalla", None, [], []))
            rojos += 1
            k = j
        else:
            k += 1
    # ⛔ NÚMERO EN PALABRAS (14-11, Leandro 11-11 «800, no ochocientos»): subs.py quema la cifra sola (numeros_es); si
    # igual aparece «cinco mil» / «77 990» / «5000» en el .ass, algo saltó la regla → ROJO acá, no en el ojo de Leandro.
    # Modo FIEL (ugc-dinámico): los carteles son texto escrito a mano, no se miden por esto.
    if not fiel:
        _crudo = [(p, t_) for w, t_, _ in s for p in w.split()]
        for a_, b_, t_ in _N.grupos([p for p, _ in _crudo], "mostrar"):
            filas.append((_crudo[a_][1], "—", "NÚMERO", " ".join(p for p, _ in _crudo[a_:b_]),
                          f"va «{t_}» (subs.py lo quema así solo: ¿un `fix`/estilo lo pisó?)", None, [], []))
            rojos += 1
    for op, a0, a1, b0, b1 in sm.get_opcodes():
        if op == "equal":
            continue
        gw, sw = [w for w, _ in g[a0:a1]], [x[0] for x in s[b0:b1]]
        if fiel and (op == "delete" or (op == "replace" and es_subsecuencia(ps[b0:b1], pg[a0:a1]))):
            resumidas += a1 - a0 - (b1 - b0)   # el cartel resume: lo que muestra está en el guión, en orden
            continue
        # (15-10, Leandro: «subtítulo y texto NUNCA a la vez») palabras del guión que faltan porque `job.ocultar_sub`
        # tapó el sub en ese hueco (entre la palabra anterior y la siguiente del sub) NO son error: las dice la voz.
        if op == "delete" and ocultos:
            _t0 = s[b0 - 1][1] if b0 > 0 else 0.0
            _t1 = s[b0][1] if b0 < len(s) else 1e9
            if any(a_ < _t1 + 0.05 and b_ > _t0 - 0.05 for a_, b_ in ocultos):
                continue
        t = s[b0][1] if b0 < len(s) and b1 > b0 else (s[b0 - 1][1] if b0 > 0 else 0.0)
        bl = g[a0][1] if a0 < len(g) and a1 > a0 else (g[a0 - 1][1] if a0 > 0 else g[0][1])
        tipo = clasificar(op, gw, sw)
        if tipo == "EXTRA" and es_relleno(ps[b0:b1], rell):
            tipo = "RELLENO"
        clave = (" ".join(ps[b0:b1]), " ".join(pg[a0:a1]))
        dec = next((m for ss, gg, m in decl if (ss, gg) == clave), None)
        # 29-09 (FOUNDER ad2 «té»): una palabra EXTRA con TILDE no es la elisión de «te/de/a» — la tilde la
        # distingue y la normalización la borraba («té» → «te», rechazada como casi-homófono sin guión enfrente)
        con_tilde = not clave[1] and any(c in "áéíóú" for c in " ".join(sw).lower())
        if dec and casi_homofono(*clave) and not con_tilde:
            print(f"   !! declaración RECHAZADA (casi-homófono, gana el GUIÓN): sub «{clave[0]}» · guión "
                  f"«{clave[1]}» → va al `fix`/`fix_seq` del job, no a subs_declarado.json")
            dec = None
        filas.append((t, bl, tipo, " ".join(sw) or "—", " ".join(gw) or "—", dec, sw, gw))
        if dec:
            declaradas_usadas += 1
        else:
            rojos += 1
    print(f"   {len(g)} palabras de guión · {len(s)} en el sub"
          + (f" · {resumidas} del guión fuera de los carteles (resumen permitido)" if fiel else ""))
    for t, bl, tipo, sw, gw, dec, swl, gwl in filas:
        marca = "ok declarada" if dec else "!!"
        print(f"   {marca} {t:6.2f}s  [{bl}]  {tipo:11}  sub «{sw}»  ·  guión «{gw}»"
              + (f"   ({dec})" if dec else ""))
        if not dec and tipo in ("PEGADA", "PARTIDA", "SUSTITUCIÓN") and len(swl) <= 3:
            k = " ".join(x.lower().strip('.,¿?¡!:;"“”') for x in swl)
            # 14-11: la sugerencia va SIEMPRE con el número en cifra (antes mandaba a escribirlo en palabras)
            v = _N.a_cifras(" ".join(x.strip('.,¿?¡!:;"“”«»') for x in gwl).lower(), sueltas=True)
            campo = "fix" if len(swl) == 1 else "fix_seq"
            print(f"        → si es Whisper: job `{campo}`: \"{k}\": \"{v}\"  ·  si el clip lo dice así: "
                  f"declarar en edit/subs_declarado.json")
    if rojos:
        print(f"   ROJO — {rojos} diferencia(s) sin declarar"
              + (f" · {declaradas_usadas} declarada(s)" if declaradas_usadas else ""))
        return 1
    print(f"   verde — " + ("cada palabra de los carteles está en el guión y en su orden" if fiel else "el sub dice el guión")
          + (f" ({declaradas_usadas} diferencia(s) declaradas: habla real)" if declaradas_usadas else ""))
    return 0


def main(a):
    if len(a) < 2:
        raise SystemExit(__doc__)
    guion = None
    if "--guion" in a:
        i = a.index("--guion")
        guion = a[i + 1]
        a = a[:i] + a[i + 2:]
    tanda_nom, piezas = a[0], a[1:]
    T = _tanda(tanda_nom)
    cfg = {}
    if (T / "_edicion.json").exists():
        cfg = json.loads((T / "_edicion.json").read_text(encoding="utf-8"))
    rc = 0
    for p in piezas:
        c, d = cfg.get(p, {}), cfg.get("_default", {})
        g = guion or c.get("guion") or d.get("guion")
        if not g:
            print(f"===== {p}: !! sin `guion` (en _edicion.json o --guion)")
            rc = 1
            continue
        gp = Path(g) if Path(g).is_absolute() else EDIC / g
        n = c.get("n") or int(re.search(r"\d+", p).group())
        # 28-09 (Leandro): en ugc-dinámico los carteles resumen «lo más fiel al guión posible» → modo FIEL
        rc |= revisar(tanda_nom, p, gp, n, fiel=(c.get("estilo") or d.get("estilo")) == "ugc-dinamico")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
