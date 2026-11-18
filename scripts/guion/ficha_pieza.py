# -*- coding: utf-8 -*-
"""ficha_pieza.py — la FICHA DE PIEZA: todo lo que un agente `editor` necesita para editar UNA pieza, en una
página, para que NO lea cola + historial + reglas + spec (auditoría 27-09: leer esos docs sumaba 25-45k tokens
de contexto que después se re-leían en cada paso — R67-c2: ~7 M tokens sólo por eso; y la decisión puntual
del spec que el agente no leyó causó 2 vueltas en R67-c3).

    python scripts/guion/ficha_pieza.py <TANDA> <pieza>            # escribe Downloads/<TANDA>/<pieza>/_FICHA.md
    python scripts/guion/ficha_pieza.py R67 c5 --stdout

Junta, sin interpretar: los bloques del guión (+ TEXTO HOOK del cliente), la entrada del spec `_bloques-*.json`
(referencia, notas, decisiones `_…`, objeto en mano, rellenos, b-roll de la pieza), la config de edición y lo que
YA usaron las otras piezas de la tanda (estilos de cartel, karaoke, música → la alternancia sale de ahí), las
líneas de la cola que nombran a la pieza, las REGLAS CON NÚMEROS y los comandos. Deja al final la sección
«DECISIONES DEL COORDINADOR» para que el hilo principal (Opus) escriba lo nuevo de esta pieza ANTES de lanzar
al agente. Si algo no se encuentra, lo dice («— no está en X») en vez de callarlo.
RÉPLICA (03-10): sección «ESTRUCTURA DE LA REFERENCIA» (≤45 líneas, `scripts/verificar/estructura_referencia.py`)
y `<pieza>/_MAPA-REFERENCIA.md` con el mapa entero evento de la ref → palabra de nuestro guión.
SIN VOZ (05-10): si la pieza es sin voz (`sin_voz` en `_edicion.json` o «(sin voz» en el título del guión sin bloques),
«## Comandos» da la ruta del slideshow (`slideshow.json` + `slideshow_sin_voz.py`, plantilla, mapa clip→plano por
sello de fecha, endcard reciclada con `velocidad` = 6,00 / largo de la endcard de la ref, medir cabeza antes de
quemar, cierre `--solo cierre`) en vez de `mapear_pieza`/`editar.py`. `--out <archivo>` = ficha a otro lado (no pisa).
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent

REGLAS = """- **Costura:** cabeza JUSTO antes de la 1ª palabra (nunca la muerde); hueco fin audible→ataque: punto y aparte **0,185 s ±0,03** · coma/seguido **0,080 s ±0,03**. Silencios SIEMPRE recortados. Nunca freeze (sin material → cuadros del crudo + luz tapando).
- **Subtítulo:** jamás sobre cabeza ni cuello del que HABLA (pegado a cabeza+cuello del lado con más aire, casi siempre abajo; SIN zona segura, el borde es y=1920; sin cara medida = ROJO, no hay altura por defecto; sobre b-roll FULLSCREEN = la altura del plano anterior; PIP → centrado); sobre una persona de B-ROLL no importa. ⛔ Estilo SIN estándar (20-10): VARÍA por video = el de «Subtítulo de ESTA pieza», abajo (tipografía + UNA animación según el modo: 2 renglones → REVELA/REVELA SECO · 1 renglón → karaoke/k-bold/REVELA/REVELA SECO · palabra por encuadre → POP/SECO; tamaño GRANDE/CHICO); FOUNDER sin karaoke ni k-bold; colores de texto LIBRES (29-10: estilos de redes, contraste medido, 1 base + ≤2 acentos). Par a par contra el guión: casi-homófono → gana el GUIÓN (`fix`/`fix_seq` del job).
- **Cartel del hook:** texto del cliente VERBATIM si el guión lo trae (si no, ≤5 palabras con el ángulo); desde 0 s, UNA posición, centrado en X, SIN zona segura (22-10: bordes y=0 / y=1920), renglón más largo al 75 % del ancho (≤15 car. en MAYÚSCULA / ≤22 en oración, ≤3 renglones), lado con MÁS aire (centro del hueco); no tapa cabeza/cuello de NINGUNA persona ni subs ni inserts → medir con `capa_vs_persona.py` (margen **≥30 px**).
- **Inserts/placas:** nunca tapan cabeza ni cuello (≥30 px, `capa_vs_persona.py`); insert flotante arriba de la cabeza y centrado salvo que la referencia lo ubique en otro lado; si en la referencia es VIDEO → video (nunca foto congelada); lo del competidor (Tinicalm: parche/caja/bolsa) no va. ⛔ 01-11: un INSERT (b-roll chico, la persona en cuadro) NO tiene tope de 2,2 s y puede cruzar el punto: su tramo + 1 (máx. + 2 → ≤ 3 tramos, gate `broll_vs_reglas`; ventana: `plan_broll.py <T> <p> --ventana-insert "texto" [--tramos-mas 2]`) y corta en el cambio de objeto, de b-roll o de formato, entre palabras.
- **B-roll:** a pantalla completa `cover`, mudo, sin placa ni borde; cuenta lo que la voz nombra; dura lo que se dicen sus palabras ancla, SIN tope fijo, techo = fin de frase, acción ≥ 2,2 s, planos de 0,5-1 s valen (17-11 ritmo Magic Clean; full, split y fondo de pip/croma; los inserts aparte, 01-11; ≤2,0 s persona caminando; gate `broll_vs_reglas`); ≤3 seguidos y ≤5 s sin la persona; pocos b-rolls → más ruedo; la pipeta nunca entra a la boca en UGC (corte al 3D sublingual).
- **Transiciones:** NUNCA luz (20-10) salvo salto de plano dentro de la voz (la pone el motor sola), hook→cuerpo compartido y réplica con luz en su ref; whip donde ya se usa; nunca dos luces a <2 s; el sonido de apertura jamás se quita. Los de ESTA pieza (réplica o no), MEDIDOS: «Cortes de ESTA pieza», abajo.
- **Música:** una de `MUSIC/monton/` por video, sin repetir en la tanda (`elegir_musica.py`); voz −14 LUFS, música −32.
- **Frames:** NO se miran; todo se verifica en texto (gates). JAMÁS pdf viewer. Toda verificación VISUAL de un b-roll (Gemma, `leer_frames.py`) usa los tiempos del ARMADO (`python scripts/estado/pieza_info.py <T> <p> timeline`), nunca los del plan, y su resultado va al `_INFORME.json` (28-10, #67: «sin audífonos» a los 9,1 s fue un falso aviso por tiempos del plan).
- **Nada de bucles de espera:** comandos largos en primer plano con timeout ≤600000 ms."""


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _tipo_founder(tdir):
    """28-10: "cuerpo" | "hook" | None (scripts/comun/tipo_pieza.py)."""
    try:
        sys.path.insert(0, str(EDIC / "scripts"))
        from comun.tipo_pieza import tipo_founder
        return tipo_founder(tdir)
    except Exception as ex:  # noqa: BLE001
        print(f"  ⚠ tipo_pieza no cargó ({type(ex).__name__}: {ex})")
        return None


MUSICA_REGLA = "- **Música:** una de `MUSIC/monton/` por video, sin repetir en la tanda (`elegir_musica.py`); voz −14 LUFS, música −32."
MUSICA_SUELTO = ("- **Música:** ⛔ {tf} FOUNDER suelto = SIN música (Leandro 28-10, PERMANENTE): `music: \"\"` (lo fuerza `editar.py`); "
                 "la canción va SÓLO en el completo (`hook_mas_cuerpo.py --musica`), porque al concatenar se mezclan.")
HUECO_CUERPO = ("- **Hueco de a-roll (CUERPO FOUNDER, gate `huecos_broll_4s`, NO declarable):** Gonza en a-roll a pantalla completa "
                "nunca > ~4 s seguidos; la cuenta la corta SÓLO un cambio de formato (b-roll full/cutaway, pip, croma sobre b-roll, "
                "split, insert a pantalla completa). Zoom, texto eventual e insert flotante NO la cortan. Convive con «cada 3 s pasa "
                "algo» (`huecos_broll`, ése sí cuenta zoom/texto/insert): son DOS reglas, no se mezclan en el plan.")


def bloques(md_txt, n):
    m = re.search(rf"^## {n} ·.*?$(.*?)(?=^## \d+ ·|\Z)", md_txt, re.S | re.M)
    if not m:
        return None, None, []
    sec = m.group(1)
    hook = re.search(r"TEXTO HOOK[^:]*:\s*(.+)", sec)
    decl = [l.strip() for l in sec.splitlines() if re.match(r"\s*(REFERENCIA|LISTA DECLARADA|LÉXICO DECLARADO|EXCEPCIÓN|YA GENERADO|FRASE EXENTA|CONTEXTO VISUAL|TEXTO DEL CLIENTE)", l)]
    bl = re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M)
    return bl, (hook.group(1).strip() if hook else None), decl


def linea_cartel(ecfg, P, hook):
    """12-11 (H74: las 6 fichas decían «SIN cartel … derogada 28-09» con 5 carteles ya escritos y el tipo decidido):
    la línea del cartel sale de `scripts/comun/cartel_obligatorio.linea` (regla vigente SUBS-CARTELES-OVERLAYS § 29-10
    20:2x: cartel en TODOS los videos). La usan la sección «Guión» y DECISIONES auto. Test: test_ficha_cartel.py."""
    if str(EDIC / "scripts") not in sys.path:
        sys.path.insert(0, str(EDIC / "scripts"))
    from comun import cartel_obligatorio as CO
    return CO.linea(ecfg, P, hook)


AUTO_INI = "<!-- AUTO: `ficha_pieza.py --decisiones-auto` — se REGENERA; lo del coordinador va fuera de este bloque -->"
AUTO_FIN = "<!-- /AUTO -->"
PLACEHOLDER = "- (vacío: lo completa el hilo principal antes de lanzar)"


def _f(x):
    return f"{x:.1f}".replace(".", ",")


HASTA_REF = 70.0   # = `planos_vs_prompts.py --hasta` (default): más allá, la ref larga se CONDENSÓ y sus planos no tienen lugar


def reuso_ref(T, ref, n, t0=None, t1=None):
    """07-11 (Leandro «como la referencia»): planos donde la REF reusa un clip (igual o espejado) o arma un MOSAICO 2×2
    (`<ref>_PLANOS.json` con espacios v4: `repetidos`, `mosaicos`) → la réplica hace LO MISMO con el clip de esa entrada
    del doc: excepción declarada a «ningún clip repetido en el video», SÓLO en esos planos. -> líneas para la ficha."""
    pj = DL / Path(T).name / "_referencias" / "_analisis" / f"{ref}_PLANOS.json"
    if not pj.exists():
        return []
    man = json.loads(pj.read_text(encoding="utf-8"))
    if "repetidos" not in man:
        return [f"- **Reuso de la ref:** — `{pj.name}` es anterior a espacios v4 → `planos_a_cuadros.py` + "
                "`copiar_analisis_tanda.py` antes de editar"]
    pl = {p["plano"]: p for p in man.get("planos", [])}
    def dentro(k):
        p = pl.get(k)
        return p is not None and p["t0"] < HASTA_REF and \
            (t0 is None or t0 - 0.05 <= (p["t0"] + p["t1"]) / 2 <= (t1 if t1 is not None else 1e9))
    ids = {}   # plano → id de la entrada del doc cuya `nota` dice «<ref> plano N»
    for js in (EDIC / "guiones").glob(f"H*/_raw/broll-c{n}.json"):
        try:
            for e in json.loads(js.read_text(encoding="utf-8")):
                m = re.search(rf"\b{re.escape(ref)}\b planos? ([\d, y+\-]+)", str(e.get("nota", "")))
                for k in (re.findall(r"\d+", m.group(1)) if m else []):
                    ids.setdefault(int(k), e.get("id"))
        except (ValueError, TypeError):
            continue
    # PLANO FUERA de esta ref en los guiones (condensado: «la ref dura 382 s y nuestro guión 56 s») → no se reusa
    fuera = set()
    try:
        import planos_vs_prompts as PVP
        for g in (EDIC / "guiones").glob("H*/*.md"):
            for m in re.finditer(rf"^PLANO FUERA:\s*{re.escape(ref)}\s+planos?\s+([^—\n]+)", g.read_text(encoding="utf-8"), re.M):
                fuera |= {int(re.match(r"\d+", str(z)).group()) for z in PVP._ids(m.group(1))}
    except Exception:  # noqa: BLE001 — sin el parser, se listan todos (el editor ve la declaración en el guión)
        pass

    def nom(k):
        p = pl.get(k, {})
        return f"P{k}" + (f" ({_f(p['t0'])} s)" if "t0" in p else "") + (f" `{ids[k]}`" if k in ids else "")
    out = []
    for g in man.get("repetidos") or []:
        cab = next((k for k in g["planos"] if k in ids), None)
        if cab is None:   # ningún plano del grupo tiene entrada → no hay clip nuestro que reusar
            continue
        # sólo los planos que están en NUESTRA edición sin prompt propio (con entrada = su propio clip, ya decidido)
        otros = [k for k in g["planos"] if k != cab and dentro(k) and k not in ids and k not in fuera]
        if not otros:
            continue
        esp = [k for k in otros if (k in g.get("espejo", [])) != (cab in g.get("espejo", []))]
        out.append(f"  - {', '.join(nom(k) for k in otros)} = el MISMO clip que {nom(cab)} → reusar ese clip"
                   + (f"; ESPEJADO en {', '.join(f'P{k}' for k in esp)} (hflip)" if esp else ""))
    for m in man.get("mosaicos") or []:
        if dentro(m["plano"]) and m["plano"] not in ids and m["plano"] not in fuera:
            cu = m.get("cuadrantes") or (m["de"] if len(m["de"]) == 4 else None)
            if cu:
                txt = " · ".join(f"{q} {nom(k) if k else '¿? (mirar la ref)'}"
                                 for q, k in zip(("arriba-izq", "arriba-der", "abajo-izq", "abajo-der"), cu))
            else:
                txt = ", ".join(nom(k) for k in m["de"]) + " (posiciones: mirar la ref)"
            out.append(f"  - {nom(m['plano'])} = MOSAICO 2×2: {txt}")
    if not out:
        return []
    # 07-11: la declaración vive en el PLANO (`reuso_ref`), no en diferencias_declaradas (edicion_vs_referencia no mide reuso);
    # espejo y mosaico ya los dibujan los 3 motores (contrato y helper: ~/.claude/skills/edicion-aroll/broll_fx.py)
    return ["- **Reuso de la ref (07-11, Leandro «como la referencia»):** la ref repite clips → se COPIA igual: "
            "excepción a «ningún clip repetido en el video» SÓLO en estos planos, DECLARADA con `reuso_ref` («S05 P26 = P7») "
            "en el plano que reusa: job.json `broll_fx[ix]` (build.py) · plano de `split.json` (split_aroll) · beat del "
            "`storyboard.json` (build_av). ESPEJO = `espejo: true`; MOSAICO 2×2 = `mosaico` [4 ix/clips TL, TR, BL, BR] + "
            "`espejo` [4 true/false] — los hace el motor (contrato en ~/.claude/skills/edicion-aroll/broll_fx.py). Sin "
            "`reuso_ref` el repetido se sigue marcando; NO va en `diferencias_declaradas.json`"] + out


def _f2(x):
    return f"{x:.2f}".replace(".", ",")


def ref_de(tdir, P, cr):
    """18-11: la ref de la pieza = `winner` del spec o, sin spec (H77: la ref vive sólo en el `mapa` de
    `_referencias/_musica.json`), el resolvedor COMPARTIDO `comun/costura._ref_de` (= `cartel_auto.referencia`: mapa →
    `estructura_referencia.winner_de`; el mismo del motor, `aire_bloques` y el cierre). None = no es réplica."""
    if (cr or {}).get("winner"):
        return cr["winner"]
    if str(EDIC / "scripts" / "comun") not in sys.path:
        sys.path.append(str(EDIC / "scripts" / "comun"))
    import costura as _COS
    return _COS._ref_de(tdir, P)


def medir_ref(T, P, tdir, ref):
    """La estructura MEDIDA de la ref en el tramo que replica la pieza (`estructura_referencia`: cargar → resumen →
    tramo_replicado) -> (R, s, t0, t1, motivo), o None si la ref no tiene verdad ni análisis."""
    if str(EDIC / "scripts" / "verificar") not in sys.path:
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    import estructura_referencia as er
    R = er.cargar(T, ref)
    if R is None:
        return None
    s = er.resumen(R)
    t0, t1, motivo, parcial = er.tramo_replicado(R, s, tdir / P)
    return R, (er.resumen_tramo(s, t0, t1) if parcial else s), t0, t1, motivo


def linea_cortes(ref, M):
    """18-11: «Cortes de ESTA pieza» (forma copiada de «Costura de ESTA pieza», 16-11): los NÚMEROS de corte de SU ref
    (`medir_ref`) en la ficha, en vez de «medir sus cortes» en `reglas/TRANSICIONES-RITMO-SONIDO.md`. El `fx` seco es
    `comun/fx_default.FX_NUEVO` (la única fuente del default)."""
    from fx_default import FX_NUEVO
    cab = "- **Cortes de ESTA pieza:** "
    if not ref:
        return (cab + f"no es réplica (ni `winner` en el spec ni `mapa` en `_musica.json`) → SECOS: `\"fx\": \"{FX_NUEVO}\"`; "
                "la luz la pone el motor sólo en saltos de plano dentro de la voz.")
    if M is None:
        return cab + f"RÉPLICA de `{ref}` SIN estructura medida (ni verdad ni análisis): PARAR y pedirla (`analizar_referencias.py`)."
    s = M[1]
    con_b = [p["t1"] - p["t0"] for p in s["planos"] if p.get("_modo") in ("broll", "capa")]
    br = (f"b-roll en la ref: {len(con_b)}, mediana {_f(sorted(con_b)[len(con_b) // 2])} s (el largo de cada uno sale de la ref)"
          if con_b else f"la ref no tiene b-roll (persona sola {round(s['pct_sola'] * 100)} %)")
    if not s["trans"]:
        return (cab + f"RÉPLICA de `{ref}`: la ref tiene 0 transiciones → SECOS: `\"fx\": \"{FX_NUEVO}\"` (la apertura y su sonido "
                "quedan)" + (", cada unión de tomas TAPADA por un b-roll · " if con_b else " · ") + br + ".")
    xs = " · ".join(f"{_f(x['t'])} s {x.get('tipo')}" for x in s["trans"][:6])
    return (cab + f"RÉPLICA de `{ref}`: {len(s['trans'])} transición(es) en la ref ({xs}) → las de luz/whip en el t de NUESTRA "
            "palabra (`edit/timeline.json`): `\"fx\": \"--every 1 --solo-apertura --cuts <t>\"`; el resto SECO (ninguna luz/whip → "
            f"`{FX_NUEVO}`) · " + br + ".")


def linea_sub(T, P, ecfg):
    """18-11: «Subtítulo de ESTA pieza»: la celda `sub` de la fila de la pieza en el plan de edición de la tanda (el
    parser del gate N1, `plan/variedad_tanda.leer_plan`) + el `estilo` de `_edicion.json`; antes la ficha mandaba a
    leer `_PLAN-EDICION.md` (que en H74-H77 ni existe)."""
    e, d = ecfg.get(P, {}) or {}, ecfg.get("_default", {}) or {}
    est = e.get("estilo", d.get("estilo"))
    cel = None
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "plan"))
        import variedad_tanda as _vt
        pf = _vt.archivo_plan(_vt.resolver(T))
        if pf.exists():
            fila = next((f for f in _vt.leer_plan(pf.read_text(encoding="utf-8"))["filas"] if f["id"] == P.lower()), None)
            cel = ((fila or {}).get("celdas") or {}).get("sub")
    except Exception:  # noqa: BLE001
        cel = None
    return ("- **Subtítulo de ESTA pieza:** " + (f"plan de edición, fila {P}: «{cel[:220]}»" if cel else "sin fila en un plan de edición de la tanda")
            + (f" · `_edicion.json`: `estilo` `{est}`" if est else " · `_edicion.json` sin `estilo`")
            + (" (karaoke)" if e.get("karaoke") else "") + ".")


def linea_endcard(tdir, P, M, coord=""):
    """18-11: «Endcard de ESTA pieza» con su largo MEDIDO por ffprobe (`comun/anclar_broll.dur_ffprobe`), para que el
    editor no lo mida a mano: el sufijo `edit/prefijo_sufijo.json` (`post`), el .mp4 de endcard que nombran las
    DECISIONES, y la ENDCARD de SU ref (estructura medida)."""
    if str(EDIC / "scripts" / "comun") not in sys.path:
        sys.path.append(str(EDIC / "scripts" / "comun"))
    from anclar_broll import dur_ffprobe
    clips = []
    try:
        post = json.loads((tdir / P / "edit" / "prefijo_sufijo.json").read_text(encoding="utf-8")).get("post") or {}
    except Exception:  # noqa: BLE001
        post = {}
    if post.get("clip"):
        clips.append((str(post["clip"]), f" · el sufijo usa `in` {_f(float(post.get('in', 0)))} → `dur` {_f(float(post['dur']))} s"
                      " (`edit/prefijo_sufijo.json`)" if post.get("dur") else " (`edit/prefijo_sufijo.json`)"))
    for c in re.findall(r"[A-Za-z]:[\\/][^`|*\n]*?\.mp4", coord or ""):
        if "endcard" in c.lower() and all(Path(c) != Path(x) for x, _ in clips):
            clips.append((c, " (la nombran las DECISIONES)"))
    partes = []
    for c, extra in clips[:3]:
        d = dur_ffprobe(c) if Path(c).is_file() else None
        partes.append(f"`{c}` = " + (f"**{_f2(d)} s**" if d else "⛔ no está en disco") + extra)
    if M and M[1]["placas"]:
        p = M[1]["placas"][0]
        partes.append(f"la ref tiene ENDCARD {_f(p['t0'])}-{_f(p['t1'])} s (**{_f2(p['t1'] - p['t0'])} s**, estructura medida)")
    return "- **Endcard de ESTA pieza:** " + (" · ".join(partes) if partes else
                                              "ninguna (ni sufijo en `edit/prefijo_sufijo.json`, ni en DECISIONES, ni en la ref).")


def decisiones_auto(T, P, tdir, cr, ecfg):
    """Lo MEDIDO que antes escribía el coordinador a mano en «DECISIONES» (04-10: R68 ~45 M tokens midiendo
    referencias y escribiendo decisiones). Sin modelo: verdad/análisis de la ref, spec, plan y `_edicion.json`.
    -> líneas (bloque AUTO)."""
    sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    sys.path.insert(0, str(EDIC / "scripts" / "guion"))
    L = [AUTO_INI, f"**AUTO (medido {__import__('time').strftime('%d-%m %H:%M')}; si algo no cuadra, lo corrige el CRITERIO de abajo):**"]
    ref = ref_de(tdir, P, cr)   # 18-11: sin spec (H77), la ref del `mapa` — antes decía «Sin referencia»
    e = ecfg.get(P, {}) or {}
    d = ecfg.get("_default", {}) or {}
    n = int(re.sub(r"\D", "", P) or 0)
    # 1-3) cortes, largos y formato de la referencia
    if ref:
        try:
            import estructura_referencia as er
            M = medir_ref(T, P, tdir, ref)
            if M is None:
                L.append(f"- Referencia `{ref}`: — sin verdad ni análisis → `analizar_referencias.py` antes de decidir cortes")
            else:
                R, s, t0, t1, motivo = M
                L.append(f"- Referencia `{ref}` ({R['fuente'].split(' + ')[0][:80]}) · tramo {_f(t0)}-{_f(t1)} s ({motivo[:70]})")
                bl, _, _ = er.guion_pieza(T, P)
                mapa = er.Mapa(R["words"], bl)
                if not s["trans"]:
                    L.append("- **Cortes:** la ref tiene 0 transiciones → SECOS → `\"fx\": \"--every 0 --solo-apertura\"` "
                             "(la apertura y su sonido no se quitan); cada unión de tomas tapada con b-roll full")
                else:
                    partes, sin_motor = [], 0
                    for x in s["trans"][:6]:
                        pal = ""
                        if mapa.ok:
                            _, pal, _, _ = mapa.equivalente(x["t"])
                        tipo = str(x.get("tipo"))
                        motor = "luz" if "luz" in tipo else ("whip" if "whip" in tipo else None)
                        sin_motor += motor is None
                        partes.append(f"{_f(x['t'])} s {tipo}" + (f" → nuestra «{pal}»" if pal else "")
                                      + ("" if motor else " (sin motor: SECA + `diferencias_declaradas.json`)"))
                    L.append(f"- **Cortes:** {len(s['trans'])} transición(es) en la ref: " + " · ".join(partes)
                             + " → el resto SECO: `\"fx\": \"--every 1 --solo-apertura --cuts <t de la palabra de cada luz en NUESTRO `edit/timeline.json`>\"` "
                             "(el t sale del timeline después del build, no del storyboard; `--every 0` = ninguna luz aunque haya --cuts)"
                             + (" · si ninguna es luz: `--every 0 --solo-apertura`" if sin_motor == len(s["trans"][:6]) else ""))
                con_b = [(k, p) for k, p in enumerate(s["planos"], 1) if p.get("_modo") in ("broll", "capa")]
                if con_b:
                    largos = [p["t1"] - p["t0"] for _, p in con_b]
                    med = sorted(largos)[len(largos) // 2]
                    txt = " · ".join(f"P{k:02d} {_f(p['t1'] - p['t0'])}" for k, p in con_b[:24])
                    L.append(f"- **Largo de cada b-roll en la ref** ({len(con_b)}; mediana {_f(med)} s; > 3 s (tope 07-10: "
                             f"nuestro b-roll nunca > 3,0 s, 2.º clip): {sum(1 for x in largos if x > 3.04)}): {txt}" + (" …" if len(con_b) > 24 else ""))
                comp = {}
                for _, p in con_b:
                    c = (p.get("composicion") or "full")
                    if c.startswith("split") and p.get("costura"):
                        c += f" {round(p['costura'] * 100)} %"
                    comp[c] = comp.get(c, 0) + 1
                if comp:
                    L.append("- **Formato (medido en la verdad/análisis):** " + " · ".join(f"{k}×{v}" for k, v in comp.items())
                             + f" · persona sola {round(s['pct_sola'] * 100)} %")
                L.append(f"- Planos de la ref en el tramo: {len(s['planos'])}" + (f" · endcard {_f(s['placas'][0]['t1'] - s['placas'][0]['t0'])} s" if s["placas"] else ""))
                L += reuso_ref(T, ref, n, t0, t1)
        except Exception as ex:  # noqa: BLE001
            L.append(f"- ⛔ estructura de la ref no se pudo medir ({type(ex).__name__}: {ex})")
    else:
        L.append("- Sin referencia (ni `winner` en el spec ni `mapa` en `_musica.json`): no es réplica (cortes: «Cortes de ESTA pieza»)")
    # 4) subtítulo: sin estándar desde 20-10 → 18-11 va en «Subtítulo de ESTA pieza» (Reglas, `linea_sub`), no acá
    # 5) material: planos sin clip
    try:
        if (tdir / P / "storyboard.json").exists() or (EDIC / "guiones" / Path(T).name / "_raw" / f"c{n}-planos.md").exists():
            import armar_storyboard as asb
            sb, log, _ = asb.armar(T, P)
            malos = [x for x in log if x.startswith(("⛔", "⚠"))]
            faltan = [x for x in malos if "NO hay archivo" in x]
            banco = [x for x in malos if "BANCO sin archivo" in x]
            largos = [x for x in malos if "> 3 s" in x or "> 4 s" in x or "endcard" in x]
            if sb:
                L.append(f"- **Plan vs material** (`armar_storyboard.py {Path(T).name} {P} --seco`): {len(sb['beats'])} clips · "
                         f"FALTAN {len(faltan)} sin archivo" + (": " + ", ".join(re.search(r"clip (\S+)", x).group(1) for x in faltan) if faltan else "")
                         + f" · BANCO a buscar {len(banco)}" + (": " + ", ".join(re.search(r"clip (\S+)", x).group(1) for x in banco) if banco else "")
                         + f" · tramos largos {len(largos)}")
                L += [f"  - {x[:200]}" for x in largos[:6]]
                por_orden = [x for x in malos if "POR ORDEN" in x]
                L += [f"  - {x[:160]}" for x in por_orden]
            else:
                L += [f"- Plan vs material: {x}" for x in log if x.startswith("⛔")]
        else:
            import estructura_referencia as er
            fl = er.faltan_planos(T, P)
            L.append("- **Planos de la ref sin material:** " + ("; ".join(fl) if fl else "ninguno contado (spec contra disco)"))
    except Exception as ex:  # noqa: BLE001
        L.append(f"- Plan vs material: — no se pudo contar ({type(ex).__name__}: {ex})")
    # 6) música
    mus = e.get("music")
    mref = None
    mj = EDIC.parent / Path(T).name / "_referencias" / "_musica.json"
    if mj.exists():
        if str(EDIC / "scripts") not in sys.path:
            sys.path.insert(0, str(EDIC / "scripts"))
        from comun import musica_ref_pendiente as MRP   # 16-11: ref PARCIAL → "" (sin música de fondo)
        mref = MRP.piezas_musica(json.loads(mj.read_text(encoding="utf-8"))).get(P)
    tf = _tipo_founder(tdir)
    if tf:
        L.append(f"- **Música:** SIN música ({tf} FOUNDER suelto, regla Leandro 28-10): `editar.py` fuerza `music: \"\"` y el "
                 "gate `musica` (NO declarable) frena si aparece una canción; la canción va SÓLO en el completo "
                 "(`hook_mas_cuerpo.py --cuerpo <entregable del cuerpo> --musica <pista>`). NO correr `elegir_musica.py`.")
    elif mus == "" or (mus is None and mref == ""):   # 16-11: "" = SIN música (pedido o ref parcial), no «elegir»
        L.append("- **Música:** SIN música de fondo (" + ("`\"music\": \"\"` de `_edicion.json`" if mus == "" else
                 "SU referencia tiene música PARCIAL: Leandro 16-11; `editar.py` la deja sin cama sola") + ")"
                 + (f" · {e['music_pedido']}" if e.get("music_pedido") else "") + ". NO correr `elegir_musica.py`.")
    elif mus:
        L.append(f"- **Música:** `{mus}` (de `_edicion.json`)" + (f"; la de su ref sería `{mref}`" if mref and mref != mus else "")
                 + (f" · {e['music_pedido']}" if e.get("music_pedido") else ""))
    elif mref:
        L.append(f"- **Música:** `{mref}` = la de SU referencia sin voz (`_musica.json`; `editar.py` la toma sola). Si la voz es más larga: suena UNA vez con degradé")
    else:
        L.append(f"- **Música:** la ref no tiene → `python scripts/musica/elegir_musica.py {Path(T).name}` (tono × ánimo, sin repetir) o `prellenar_edicion.py`")
    # 7) cartel
    gpath = e.get("guion") or d.get("guion")
    hook = None
    if gpath and (EDIC / gpath).exists():
        _, hook, _ = bloques((EDIC / gpath).read_text(encoding="utf-8"), n)
    comp = tdir / P / "edit" / "compose.json"
    # 12-11: cartel OBLIGATORIO en todos los videos (antes: «no trae TEXTO HOOK → SIN cartel», regla derogada) → linea_cartel
    if hook and comp.exists() and json.loads(comp.read_text(encoding="utf-8")).get("carteles"):
        donde = " · vive en `edit/compose.json` (`carteles`, pieza con PIP): `cartel_auto.py` lo lee de ahí"
    elif hook:
        donde = " · tamaño y lugar: `\"cartel_auto\": true`"
    else:
        donde = ""
    L.append("- **Cartel del hook:** " + linea_cartel(ecfg, P, hook) + donde)
    # 7b) ⛔⛔ 02-11 (Leandro): letra A del TEXTO DINÁMICO — la elige el sistema (una por video, sin repetir en la renovada);
    # si la pieza no la tiene y no está editada, se asigna acá y se escribe en `_edicion.json` (backup en `_backup/`).
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import eventual_tipografia as ET
        ea = ET.a_de_cfg(e)
        if not ea and not e.get(ET.CLAVE):
            agrega, _av = ET.asignar(ecfg, [P], Path(tdir).name, tdir)
            if agrega and ET.escribir(tdir, agrega):
                ecfg.setdefault(P, {})[ET.CLAVE] = agrega[P][0]
                ea = ET.resolver_a(agrega[P][0])
                print(f"  (letra A del texto dinámico asignada a {P}: {agrega[P][1]} → `_edicion.json`)")
        L.append(ET.linea_ficha(ea))
    except Exception as ex:  # noqa: BLE001
        L.append(f"- **Texto dinámico (02-11):** — no se pudo leer/asignar la letra A ({type(ex).__name__}: {ex})")
    # 8) inserts (Leandro 01-11, reglas/BROLL.md § «INSERTS: su tramo + hasta 2 tramos más»): fuera del tope · ≤ 3 tramos
    L.append(f"- **Inserts (01-11):** fuera del tope, pueden cruzar el punto; su tramo + 1 por default (máx. + 2) → "
             f"`python scripts/banco/plan_broll.py {T} {P} --ventana-insert \"<texto>\" [--tramos-mas 2]`; cortan en el cambio de "
             "objeto/b-roll/formato, entre palabras (el cambio de objeto lo decide el coordinador; el gate mide ≤ 3 tramos)")
    if (tdir / P / "edit" / "timeline.json").exists():
        try:
            import broll_vs_reglas as BR
            ins = [x for x in BR.inserts_pieza(T, P) if x["t0"] is not None]
            ts = BR.tramos_pieza(T, P) if ins else None
            for x in ins[:6]:
                W = ts["words"]
                ks = BR.TB.tramos_de_ventana(ts["tramos"], W, x["t0"], x["t1"])
                i0 = next((i for i, w in enumerate(W) if (w["s"] + w["e"]) / 2 > x["t0"]), None)
                v = BR.ventana_insert(T, P, i0, ts=ts, ignorar=(x["t0"], x["t1"])) if i0 is not None else None
                def f2(t):
                    return f"{t:.2f}".replace(".", ",")
                L.append(f"  - insert {f2(x['t0'])}-{f2(x['t1'])} s · {len(ks)} tramo(s) ({x['fuente']})"
                         + (" · ⛔ > 3 tramos: cortarlo en el cambio de objeto" if len(ks) > BR.TB.TRAMOS_INSERT_MAX else "")
                         + (f" · default (su tramo + {v['mas_dado']}): {f2(v['t0'])}-{f2(v['t1'])} s" if v else "")
                         + (f" · ⚠ {v['avisos'][0][:90]}" if v and v["avisos"] else ""))
        except Exception as ex:  # noqa: BLE001
            L.append(f"  - inserts: — no se pudieron medir ({type(ex).__name__}: {ex})")
    L.append(AUTO_FIN)
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--stdout", action="store_true")
    ap.add_argument("--decisiones-auto", action="store_true",
                    help="pre-llena DECISIONES DEL COORDINADOR con lo MEDIDO (bloque AUTO); no borra lo escrito")
    ap.add_argument("--out", help="escribir la ficha acá en vez de <pieza>/_FICHA.md (el mapa va al lado)")
    a = ap.parse_args()
    T, P = a.tanda, a.pieza
    tdir = _dlx(T, True)
    n = int(re.sub(r"\D", "", P) or 0)
    ecfg = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8")) if (tdir / "_edicion.json").exists() else {}
    gpath = (ecfg.get(P, {}) or {}).get("guion") or (ecfg.get("_default", {}) or {}).get("guion")
    out = [f"# FICHA · {T} {P}", "",
           "> Generada por `scripts/guion/ficha_pieza.py`. **Leé SÓLO esto** (no la cola, el historial, `reglas/` ni el "
           "RUNBOOK). Síntoma raro → `grep -n -i \"<síntoma>\" IMPREVISTOS.md IMPREVISTOS-ARCHIVO.md` (nunca enteros) · "
           "flags de un script → `python -P scripts/sistema/receta.py <script>`.", ""]
    # Path(T).name: con un proyecto dado por ruta absoluta (FOUNDER) el join daba `…\FOUNDER-R1-GON-ad6.mp4` (29-09)
    # 24-10 (H63-V2): `_edicion.json[P].entrega` (carpeta) manda; si no, la ficha mostraba la ruta de la V1 en una re-edición
    ent = (ecfg.get(P, {}) or {}).get("entrega")
    ent = Path(ent) / f"{Path(T).name}-{P}.mp4" if ent else DL / 'FINAL CLAUDE' / f'{Path(T).name}-{P}.mp4'
    out += ["## Rutas", f"- Pieza: `{tdir / P}`", f"- Entregable: `{ent}`",
            f"- Guión: `{EDIC / gpath}`" if gpath else "- Guión: — no está en `_edicion.json`", ""]
    # guión
    bl = None
    if gpath and (EDIC / gpath).exists():
        bl, hook, decl = bloques((EDIC / gpath).read_text(encoding="utf-8"), n)
        if bl is None:
            out += [f"## Guión — no encontré la sección `## {n} ·`", ""]
        else:
            out += [f"## Guión ({len(bl)} bloques)", "- **Cartel:** " + linea_cartel(ecfg, P, hook)]
            out += [f"- {d}" for d in decl] + [f"{i+1}. `[{e}]` {t}" for i, (e, t) in enumerate(bl)] + [""]
    # spec — 03-11: la carpeta de guiones puede llevar el TIPO (H29 → guiones/H29-REF): tanda_nombre.guiones_dir
    if str(EDIC / "scripts" / "comun") not in sys.path:
        sys.path.append(str(EDIC / "scripts" / "comun"))
    import tanda_nombre as _TN
    gdir = _TN.guiones_dir(T)
    spec = next(iter(sorted(gdir.glob("_bloques-*.json"))), None) if gdir.exists() else None
    if spec is None and gpath and (EDIC / gpath).parent.exists():
        # 11-11: `guiones/H72-LEAN/` con sólo `_raw/` (planos de las VO) tapaba el spec de `guiones/H72/`
        # → se busca también en la carpeta del guión de la pieza.
        spec = next(iter(sorted((EDIC / gpath).parent.glob("_bloques-*.json"))), None)
    if spec:
        sj = json.loads(spec.read_text(encoding="utf-8"))
        cr = (sj.get("creativos") or {}).get(str(n), {})
        out += [f"## Spec (`{spec.name}` creativo {n})"]
        for k in ("titulo", "winner", "genero", "edad", "generacion", "clip_s", "objeto_en_mano", "nota"):
            if k in cr:
                out.append(f"- **{k}:** {cr[k]}")
        for k, v in cr.items():
            if k.startswith("_"):
                out.append(f"- **{k}:** {v}")
        if cr.get("relleno"):
            out.append("- **relleno por bloque (se corta en edición):** " + " · ".join(f"[{b}] «{r}»" for b, r in cr["relleno"].items()))
        if cr.get("imagenes"):
            out.append("- **imágenes:** " + " · ".join(f"{im[0]} ({im[1]})" for im in cr["imagenes"] if isinstance(im, list) and len(im) > 1))
        # ⛔ 01-10 (R68-c1): el b-roll plano a plano vive en `broll_files` (p. ej. `_raw/broll-planos.json`), no en
        # `broll` — la ficha decía «ninguno en el spec» con 13 clips esperando y el coordinador los mapeó a mano.
        todos = list(sj.get("broll", []))
        for bf in sj.get("broll_files", []):
            if (spec.parent / bf).exists():
                todos += json.loads((spec.parent / bf).read_text(encoding="utf-8"))
        br = [b for b in todos if b.get("id", "").startswith(f"c{n}-") or f"c{n} " in b.get("para", "")]
        esperados = len(br)
        if br:
            out.append(f"- **b-roll de la pieza ({len(br)}; la `nota` dice CÓMO va en la referencia — split / insert / pantalla completa):**")
            out += [f"  - `{b['id']}` {b.get('titulo','')} → {b.get('para','')} · {'IMAGEN' if not b.get('veo') else 'VIDEO'} · {b.get('nota','')[:230]}" for b in br]
        else:
            out.append("- **b-roll de la pieza:** ninguno en el spec ni en `broll_files`")
        raw = spec.parent / "_raw" / f"c{n}-planos.md"
        if raw.exists():
            out.append(f"- **plano a plano de la pieza (VO sobre b-roll):** `{raw}` — cada `### ▸ Clip NN` trae su frase y su estilo.")
        ref = cr.get("winner")
        if ref:
            for etq, p in (("planos de la referencia (texto)", tdir / "_referencias" / "_preflight" / f"{ref}.planos.txt"),
                           ("transcripción de la referencia", tdir / "_referencias" / "edit" / "transcripts" / f"{ref}.json")):
                if p.exists():
                    out.append(f"- **{etq}:** `{p}`" + (f" → frase por plano: `python scripts/verificar/frase_por_plano.py {T} {ref}`" if "planos" in etq else ""))
        out.append("")
    else:
        out += ["## Spec — no encontré `guiones/<TANDA>/_bloques-*.json`", ""]
        esperados, cr = 0, {}
    # ⛔ MATERIAL EN DISCO (01-10): qué llegó de verdad, contado contra lo que el spec espera. R68: los clips de ad2
    # cayeron en `Downloads/ad2/` (fuera de la tanda) y a c1 le faltaban los 4 planos del hook sin que nada lo dijera.
    MEDIA = {".mp4", ".mov", ".jpg", ".jpeg", ".png", ".mp3", ".wav", ".m4a"}
    pdir = tdir / P
    out += ["## Material en disco"]
    if not pdir.exists():
        suelta = DL / P
        out.append(f"- ⛔ `{pdir}` NO existe." + (f" Hay una carpeta suelta `{suelta}` con {sum(1 for f in suelta.rglob('*') if f.suffix.lower() in MEDIA)} "
                   "archivos: ¿es el material de esta pieza? Copiarla adentro de la tanda antes de editar." if suelta.exists() else ""))
    else:
        raiz = sorted(f.name for f in pdir.iterdir() if f.is_file() and f.suffix.lower() in MEDIA)
        # 12-11 (H74 ad6 «espera 5 … hay 19 … SOBRAN 14»): las TOMAS a-roll de Flow caen en la raíz con el id de su
        # bloque (`c6-DOLOR__v1`; `scripts/flow/flow_ids.ids_bloques` + `es_id`, los mismos que mapear_pieza) → no son b-roll.
        tomas = []
        if bl:
            sys.path.insert(0, str(EDIC / "scripts" / "flow"))
            import flow_ids as _fid
            _ids = _fid.ids_bloques(n, [e for e, _t in bl])
            tomas = [f for f in raiz if any(_fid.es_id(Path(f).stem, i) for i in _ids)]
        bdir = next((d for d in (pdir / "b-roll", pdir / "broll") if d.exists()), None)
        bfiles = sorted(f.name for f in bdir.iterdir() if f.suffix.lower() in MEDIA) if bdir else []
        out.append(f"- En `{P}/`: {len(raiz)} archivo(s)" + (": " + " · ".join(raiz) if raiz else ""))
        if bdir or esperados:
            out.append(f"- En `{P}/b-roll/`: {len(bfiles)} archivo(s)" + (": " + " · ".join(bfiles) if bfiles else ""))
        # b-roll suelto en la RAÍZ (R69 ad3 04-10: Leandro deja el b-roll en la raíz y el a-roll en `a-roll/`)
        # cuenta también; los planos «DEL BANCO (no se genera)» del doc no llegan como archivo.
        if tomas:
            out.append(f"- De esos, {len(tomas)} son TOMAS a-roll (id de bloque `{Path(tomas[0]).stem}`…): no cuentan como b-roll.")
        hay = len(bfiles) + (len(raiz) - len(tomas) if not bfiles else 0)
        if esperados and hay != esperados:
            out.append(f"- ⛔ **El spec espera {esperados} b-roll y hay {hay}** ({len(bfiles)} en `b-roll/` + {hay - len(bfiles)} en la raíz): "
                       f"{'FALTAN ' + str(esperados - hay) if hay < esperados else 'SOBRAN ' + str(hay - esperados)} — descontar antes los planos "
                       "«DEL BANCO (no se genera)» del doc de producción (no llegan como archivo). "
                       "Lo que siga faltando: identificar cada archivo por contenido (nombre del archivo; si no alcanza `leer_frames.py --local`) y avisar a Leandro.")
        if (pdir / "edit").exists():
            viejos = sorted(f.name for f in (pdir / "edit").iterdir() if f.is_file() and f.suffix.lower() in {".mp4", ".json"})
            out.append(f"- ⚠ Ya hay un `edit/` ({len(viejos)} archivos: {' · '.join(viejos[:8])}…): decir en DECISIONES qué sirve y qué se rehace.")
    out.append("")
    # ⛔ ESTRUCTURA DE LA REFERENCIA (03-10, RETRO 02-10 E1-E3): tramos b-roll/persona sola, formato de cada plano,
    # transiciones exactas, carteles literales, subtítulo → estilo del motor, endcard y el MAPA evento→frase nuestra.
    # Antes el agente recibía sólo las «notas» del spec y armaba la edición de la casa (R68-ad1: 11 luces contra 0).
    ref = (cr or {}).get("winner")
    texto_ref = ""
    if ref:
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
        try:
            import estructura_referencia as er
            sec, completo = er.seccion_ficha(T, P, ref)
            texto_ref = "\n".join(list(sec) + list(completo))
            out += sec
            mapa_dst = (Path(a.out).with_name(Path(a.out).stem + ".MAPA-REFERENCIA.md") if a.out
                        else tdir / P / "_MAPA-REFERENCIA.md")
            if (tdir / P).exists() and not a.stdout:
                mapa_dst.write_text("\n".join(completo) + "\n", encoding="utf-8")
                out.insert(len(out) - 1, f"- (mapa completo escrito en `{mapa_dst}`)")
        except Exception as ex:  # noqa: BLE001 — la ficha sale igual, pero lo dice
            out += ["## ESTRUCTURA DE LA REFERENCIA", f"- ⛔ no se pudo armar ({type(ex).__name__}: {ex}) → "
                    f"`python scripts/verificar/estructura_referencia.py {T} {ref} --pieza {P}` y avisar", ""]
    es_vo = bool(re.search(r"VO sobre b-roll|VO SOBRE B-ROLL", json.dumps(cr, ensure_ascii=False)))
    # pieza SIN VOZ (slideshow de textos, 05-10): 12-11 UNA condición = `comun/tipo_pieza.sin_voz` (la de editar.py y el cierre)
    try:
        sys.path.insert(0, str(EDIC / "scripts"))
        from comun.tipo_pieza import sin_voz as _sin_voz
        sin_voz = _sin_voz(ecfg, P)
    except Exception:  # noqa: BLE001
        sin_voz = bool((ecfg.get(P) or {}).get("sin_voz"))
    # edición y alternancias
    out += ["## Edición: lo que ya usaron las otras piezas (para ALTERNAR)"]
    d = ecfg.get("_default", {})
    out.append(f"- default: estilo `{d.get('estilo')}` · mv {d.get('mv')} · fx `{d.get('fx')}`")
    for k, v in ecfg.items():
        if k.startswith("_") or not isinstance(v, dict):
            continue
        est = re.search(r"--estilo (\w+)", v.get("cartel_opts", "") or "")
        _ea = v.get("eventual_a")          # 02-11: letra A del texto dinámico (una por video, sin repetir)
        out.append(f"- {k}: cartel `{est.group(1) if est else '—'}` · subs `{v.get('estilo', d.get('estilo'))}`"
                   f"{' karaoke' if v.get('karaoke') else ''} · caja `{v.get('karaoke_caja', '—')}` · música `{v.get('music', '—')}`"
                   + (f" · A `{Path(str(_ea)).stem}`" if _ea else "")
                   + ("  ← ESTA PIEZA (ya tiene entrada)" if k == P else ""))
    out.append("- Alternancias de la casa: cartel `negra`/`amarilla` por pieza en orden · karaoke `1` amarillo / `2` naranja "
               "si no hay b-roll · kbold: naranja·azul·amarillo·rosa·verde · música sin repetir.")
    out.append("")
    # cola
    cola = tdir / "_SIGUIENTE-SESION.md"
    if cola.exists():
        ls = [l.strip() for l in cola.read_text(encoding="utf-8").splitlines()
              if re.search(rf"\b{P}\b|\bc{n}\b", l) and len(l.strip()) > 3]
        out += ["## Cola: líneas que nombran a la pieza"] + [f"- {l[:600]}" for l in ls[:12]] + [""]
    # 28-10 (H66 errores A7/B5): cuerpo/hook FOUNDER suelto = SIN música; el cuerpo trae además la regla de 4 s
    _tf = _tipo_founder(tdir)
    reglas = REGLAS.replace(MUSICA_REGLA, MUSICA_SUELTO.format(tf=_tf)) if _tf else REGLAS
    if _tf == "cuerpo":
        reglas += "\n" + HUECO_CUERPO
    # 16-11 (Leandro, H77 ad6): RÉPLICA de una ref PAUSADA → el aparte es la pausa de SU ref (el mismo valor que usan el motor
    # y `aire_bloques`: `comun/costura.py`), no el 0,185 de la línea de arriba.
    if str(EDIC / "scripts" / "comun") not in sys.path:
        sys.path.append(str(EDIC / "scripts" / "comun"))
    import costura as _COS
    _pr = _COS.pausas_ref(tdir / P / "edit")
    if _pr:
        reglas += "\n- **Costura de ESTA pieza:** " + _COS.linea(_pr) + " — lo hace el motor solo; la toma que no trae la pausa NO se estira (queda anotada en `timeline.json` `takes[].pausas_ref`)."
    # 18-11 (H77: 19 % del costo del editor en leer docs): los NÚMEROS de ESTA pieza en la ficha, con las funciones que ya
    # deciden (`ref_de` = resolvedor compartido, `estructura_referencia`, `fx_default`, `anclar_broll.dur_ffprobe`)
    ref_p = ref_de(tdir, P, cr)
    try:
        M = medir_ref(T, P, tdir, ref_p) if ref_p else None
    except Exception as ex:  # noqa: BLE001
        M = None
        print(f"  ⚠ estructura de la ref {ref_p} no se pudo medir ({type(ex).__name__}: {ex})")
    reglas += "\n" + linea_cortes(ref_p, M) + "\n" + linea_sub(T, P, ecfg)
    out += ["## Reglas con números (vigentes)", reglas, ""]
    i_reglas = len(out) - 2
    # ⛔ Pieza ya COMPUESTA (split/PIP): `editar.py` entero re-corre job+build y pisa la composición (29-09, FOUNDER).
    comp = tdir / P / "edit" / "_compose" / "compuesto_sin_texto.mp4"
    if comp.exists():
        out += ["## ⛔ PIEZA COMPUESTA — NO correr `editar.py` entero, ni `job` ni `build` (pisan la composición)",
                f"- Imagen final = `{comp}`. Si `edit/_compose/av_nosubs_ORIGINAL.mp4` no existe, respaldá ahí el `edit/av_nosubs.mp4` "
                "actual (si no es ya el compuesto: comparar tamaño); después copiá el compuesto sobre `edit/av_nosubs.mp4`.",
                "- Borrá `edit/_cabeza_cuello.json` y `edit/_rasgos_cara.json` (medidos sin componer).",
                f"- Sólo `python editar.py {T} {P} --desde subs --seguir` y `--solo cierre`. Rojos falsos esperables en compuesto: "
                "`aire_bloques` «spine NO mapea» (el spine es del video sin componer → se declara) · `qa_caption_face`/`capa_vs_persona` "
                "con presets (encodes distintos: medir el insert con rembg sobre `compuesto_sin_texto.mp4`). Otro rojo → "
                "`grep -n -i \"<control>\" IMPREVISTOS.md`.", ""]
    if sin_voz:
        # ⛔ PIEZA SIN VOZ (05-10, R70/R71: el coordinador corrigió lo mismo a mano en 12 piezas). Ruta real medida.
        m_end = re.search(r"endcard (\d+[,.]\d+) s", texto_ref, re.I)
        m_rng = re.search(r"ENDCARD (\d+[,.]\d+)\s*-\s*(\d+[,.]\d+)", texto_ref)
        if m_end:
            l_end = float(m_end.group(1).replace(",", "."))
        elif m_rng:
            l_end = float(m_rng.group(2).replace(",", ".")) - float(m_rng.group(1).replace(",", "."))
        elif M and M[1]["placas"]:
            l_end = M[1]["placas"][0]["t1"] - M[1]["placas"][0]["t0"]
        else:
            l_end = 0.0
        # 18-11: el largo de la reciclada MEDIDO (antes «6,00» fijo y, sin endcard en la ref, «medirlo con ffprobe»)
        from anclar_broll import dur_ffprobe
        END_REC = "C:/Users/user/Downloads/R68/ad7/animar_endcard_20261004005542.mp4"
        l_rec = dur_ffprobe(END_REC) or 0.0
        vel_txt = (f"`\"velocidad\": {l_rec / l_end:.3f}` (= {l_rec:.2f} / {l_end:.2f} s de la endcard de la ref, calculado con los tiempos de la ficha)"
                   if l_end and l_rec else "velocidad 1 (sin `\"velocidad\"`: la ref no tiene ENDCARD medida)")
        plantillas = [f"`{x.relative_to(DL)}`" for x in sorted(tdir.glob("*/slideshow.json")) if x.parent.name != P][:4]
        reus = {}
        try:
            reus = json.loads((tdir / "_referencias" / "_analisis" / "_reusadas.json").read_text(encoding="utf-8")).get(ref or ref_p or "", {})
        except Exception:  # noqa: BLE001
            pass
        orig = ""
        if reus.get("origen"):
            odir = _dlx(reus["origen"].split("/")[0])
            otros = [f"`{x.relative_to(DL)}`" for x in sorted(odir.glob("*/slideshow.json"))[:3]] if odir.exists() else []
            orig = (f" · la ref {ref} está marcada «{reus.get('como', '?')}» de `{reus['origen']}`: plantilla de su tanda → "
                    + (", ".join(otros) if otros else "(sin slideshow.json en esa tanda)"))
        out += ["## Comandos — PIEZA SIN VOZ (slideshow de textos; NO `mapear_pieza.py`, NO `editar.py` entero)",
                f"1. `{P}/slideshow.json` + `python scripts/componer/slideshow_sin_voz.py {tdir / P}`. Plantilla: un slideshow ya entregado de la misma tanda "
                f"({', '.join(plantillas) if plantillas else 'ninguno todavía'}){orig}. Claves: `fuente`/`tam`/`contorno`/`sombra`, `planos` (`id`, `clip`, `ss`, `dur`, `velocidad`, `foco_y`), `textos` (`texto`, `planos`, `y`), `music`.",
                f"2. **Mapa clip → plano por el ORDEN del sello de fecha del nombre** (`…_AAAAMMDDhhmmss.mp4`: el generador los emite en el orden de los planos); "
                "`python scripts/verificar/leer_frames.py --local` sólo para el par dudoso (p. ej. dos planos parecidos), UNA llamada.",
                f"3. Endcard reciclada: `{END_REC}` = **{_f2(l_rec)} s** (ffprobe) con {vel_txt}; `dur` del plano = "
                + (f"{_f2(l_end)} s (la endcard de la ref)." if l_end else f"{_f2(l_rec)} s."),
                f"4. **Medir la cabeza de cada plano con texto ANTES de quemar:** render con `\"textos\": []` y `python scripts/verificar/capa_vs_persona.py <con_texto> <sin_texto>`; el texto va donde hay espacio (`y` por plano), nunca sobre cabeza/cuello.",
                f"5. Música: `\"music\"` de la pieza en `_edicion.json` (`prellenar_edicion.py` la saca de `REFERENCIA:`, de preferencia `-sin-aroll.wav`).",
                f"6. Cierre: `python editar.py {T} {P} --solo cierre` (sin voz: el cierre ya no arma qa_build/qa_subs/qa_final_video — `comun/tipo_pieza.sin_voz`; nada que declarar). Corrección de textos: `slideshow_sin_voz.py … --solo texto`.", ""]
    elif es_vo:
        # ⛔ VO SOBRE B-ROLL (01-10, R68-ad2): la ruta a-roll no aplica (`mapear_pieza` da FALTA en todo, `editar.py`
        # entero corre `build.py`). Ruta medida en R68-ad2 (37 min); antes cada agente la re-descubría.
        out += ["## Comandos — VO SOBRE B-ROLL (motor `~/.claude/skills/ugc-broll-ad/build_av.py`; NO `build.py`, NO `mapear_pieza.py`)",
                f"1. `python scripts/audio/transcribir_vo.py {tdir / P} <VO>` → `{P}/edit/transcripts/<vo>.json`. LEER lo que dice contra los bloques "
                "(Whisper inventa: «Día 0. 7,» por «Día 7»). Pausa LARGA con clic/inhalación adentro → `scripts/audio/recortar_tramos_vo.py` sobre el crudo.",
                f"2. `{P}/storyboard.json` (ejemplo: `Downloads/R68/ad2/`; sin `root`): `audio` · `\"guion\": {{\"md\", \"n\"}}` · `music` (relativo a `MUSIC/`; si es más "
                "corta que la voz suena UNA vez con degradé al final y el resto sin música, nunca loop — Leandro 03-10; si la pista "
                "termina en silencio, cortarla en su `silence_start` para que el degradé se oiga) · `beats`: `{\"t\", \"clip\", \"in\"}` — el clip puede ser una IMAGEN; `\"zoom\": [z0, z1]` y `\"foco\": [fx, fy]` "
                "para punch-in / 2ª toma; `\"max_plano\": N` SÓLO en el endcard; `\"bn\": true`. Ya NO se pre-arma nada en `_pre/`.",
                f"3. En `_edicion.json`, entrada `{P}`: `cartel` + `cartel_opts` · `\"rotulos\": [{{\"texto\": \"DÍA 0\", \"desde\", \"hasta\", \"y\", \"fs\"}}]` · "
                "`\"sub_zonas\": [[desde, hasta, y]]` (sub arriba sobre el endcard) · `\"music_pedido\"` si Leandro trajo OTRA música (apaga el aviso de MÚSICA) · `\"silueta_fuerza\"` (0,0-1,0; 1,0 = sombra completa, un valor >1 queda igual a 1,0) si `qa_subs` lo pide.",
                f"4. **UN comando:** `python editar.py {T} {P} --seguir` (con `storyboard.json` hace job mínimo → build_av → aire_bloques --vo → subs + zonas → "
                "rótulos + cartel → fx → qa_final → cierre; R68-ad2 piloto: 100 s hasta fx). Rojo → arreglar y `--desde <paso>`.",
                f"5. `{P}/_INFORME.json` + `python scripts/estado/cola_actualizar.py {T}` (la cola y el historial los escribe ese script: "
                "`_HISTORIAL.md` no se toca a mano); imprevistos: fila en `IMPREVISTOS.md` (`grep` antes).", ""]
    else:
        out += ["## Comandos (en este orden)",
                f"1. `python scripts/verificar/mapear_pieza.py {T} {P}` → si dice FALTA, PARAR y reportar.",
                f"2. `python editar.py {T} {P}` (ruta oficial; parches en el JOB; nunca build.py suelto ni timeline a mano).",
                f"   B-roll en PANTALLA DIVIDIDA (franja de abajo) → job con `inserts` vacío + `{P}/edit/split.json` (ejemplo `Downloads/R68/ad1/edit/split.json`): "
                "el paso `build` corre solo `split_aroll.py --job` después del build (también en cada `--desde build`); `capa_vs_persona` sobre split: `--sin-caja 0,<costura>,1080,1920`.",
                f"3. `python editar.py {T} {P} --solo cierre` → todos los controles en un paso; rojo = no se entrega.",
                f"4. `{P}/_INFORME.json` + `python scripts/estado/cola_actualizar.py {T}` (la cola y el historial los escribe ese script: "
                "`_HISTORIAL.md` no se toca a mano); imprevistos, hasta los mínimos: fila en `IMPREVISTOS.md` (`grep` antes).", ""]
    marca = "## DECISIONES DEL COORDINADOR"
    cab = marca + " (lo nuevo de esta pieza — manda sobre todo lo de arriba)"
    real = tdir / P / "_FICHA.md"
    # Re-generar NO borra lo que el coordinador ya escribió (29-09): se conserva su texto tal cual; el bloque AUTO
    # (04-10) se regenera con --decisiones-auto y, sin él, se conserva el que había.
    viejo_auto, coord = [], ""
    if real.exists():
        vs = real.read_text(encoding="utf-8")
        if marca in vs:
            cuerpo = vs.split(marca, 1)[1].split("\n", 1)[1] if "\n" in vs.split(marca, 1)[1] else ""
            if AUTO_INI in cuerpo and AUTO_FIN in cuerpo:
                a0, resto = cuerpo.split(AUTO_INI, 1)
                blk, a1 = resto.split(AUTO_FIN, 1)
                viejo_auto = [AUTO_INI] + blk.strip("\n").splitlines() + [AUTO_FIN]
                cuerpo = a0 + a1
            coord = "\n".join(l for l in cuerpo.strip("\n").splitlines() if l.strip() != PLACEHOLDER).strip()
            if coord:
                print("  (DECISIONES DEL COORDINADOR conservadas de la ficha anterior)")
    out[i_reglas] += "\n" + linea_endcard(tdir, P, M, coord)
    auto = decisiones_auto(T, P, tdir, cr, ecfg) if a.decisiones_auto else viejo_auto
    if auto and not coord:
        coord = "- CRITERIO (Opus): …"
    # 24-10 (N1): gate de VARIEDAD de la tanda sobre `_PLAN-EDICION.md`, ANTES del editor (va arriba de DECISIONES: lo de abajo se conserva tal cual)
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "plan"))
        import variedad_tanda as _vt
        _v = _vt.resumen_para_ficha(T)
    except Exception:  # noqa: BLE001
        _v = None
    if _v:
        out += [f"## Variedad de la tanda (gate N1): {_v[0]}"] + [f"- {x}" for x in _v[1]] + (
            ["- ⛔ ROJO: corregir el plan (o `VARIEDAD DECLARADA: <dimensión> — <motivo>`) ANTES de lanzar editores; `python scripts/plan/variedad_tanda.py " + str(T) + "`"]
            if _v[0] == "ROJO" else []) + [""]
    out += [cab] + auto + ([""] if auto else []) + [coord or PLACEHOLDER, ""]
    txt = "\n".join(out)
    if a.stdout:
        print(txt)
        return 0
    dst = Path(a.out) if a.out else real
    dst.write_text(txt, encoding="utf-8")
    print(f"OK -> {dst} ({len(txt)} caracteres ≈ {len(txt)//4} tokens)" + (f" · AUTO {len(auto)} líneas" if auto else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
