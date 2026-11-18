# -*- coding: utf-8 -*-
"""claves_xc.py — CABLEADO de las claves XCEPTION de `_edicion.json[adN]` en `editar.py` (XC consolidación 17-11).

Forma copiada de `comun/apertura_fx.py` (clave de la pieza → flags/comandos; editar.py los suma al paso). Este módulo sólo
TRADUCE claves a comandos de las herramientas que ya existen (nunca dibuja ni mide nada): sin ninguna clave devuelve [] / {} y
editar.py arma EXACTAMENTE los mismos comandos que antes (golden: scripts/verificar/test_cableado_xc.py).

| clave                      | herramienta                                         | paso editar.py                          |
|----------------------------|-----------------------------------------------------|-----------------------------------------|
| zoom_palabra               | componer/zoom_palabra.py <edit>                      | build (antes de reaplicar_tras_build)   |
| letterbox                  | componer/letterbox.py --formato 1x1 --difuminado 0   | build (después de reaplicar_tras_build) + subs: mv_zona del sub (mv_letterbox) |
| dinamico_script            | componer/textos_renglones.py <T> <p> --script --aplicar | subs (antes de subs.py)              |
| keywords                   | plan/keywords_auto.py <T> <p> --segun-edicion --escribir | subs (antes de subs.py)             |
| tachado / subrayado        | ocultar_sub (subs) + componer/marca_texto.py (fx) → post_fx overlay_card |                     |
| cartel_entrada             | texto_pantalla.py --entrada (rota entre piezas)      | cartel                                   |
| cartel_chat                | componer/cartel_chat.py --estilo burbuja (regla INSERT) | cartel (último eslabón del texto)     |
| stickers / chips / collage | emoji_sticker / chip_pildora / collage_bordes → edit/stickers.json → post_fx overlay_card | fx |
| contador                   | ocultar_sub (subs; texto dinámico = reemplaza al sub) + componer/contador_placa.py --alfa → post_fx overlay_card | subs + fx |

ROTAN entre piezas (diversidad de textos 11-11): `cartel_entrada` true/"auto" y la variante del `letterbox` sin `fondo`
→ la opción (n−1) mod k, n = número de la pieza (ad3 → la 3.ª). Un valor explícito manda.
Énfasis = lo que se DICE (17-11): todo tiempo sale de un ancla `por` textual (comun/anclas.py); ninguna clave trae densidad,
cadencia ni reloj. Cifras del contador: SÓLO las que trae la clave (de /marcas); acá no se inventa ni redondea nada.
Los overlays de post_fx que escribe esta capa llevan `"_origen": "xc_overlays"` (post_fx.py --sincronizar-overlays las
reemplaza en cada corrida; las declaradas a mano no se tocan).
"""
import json
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
if str(EDIC / "scripts") not in sys.path:
    sys.path.insert(0, str(EDIC / "scripts"))
from comun import anclas as AN  # noqa: E402
from comun import entradas as EN  # noqa: E402

COMP = EDIC / "scripts" / "componer"
ORIGEN = "xc_overlays"
LETTERBOX_FONDOS = ("negro", "blanco", "desenfocado")        # Leandro 17-11 «Las tres. Cada una es una variante»
LETTERBOX_RENGLONES = "2"                                    # 1x1: 2 renglones de titular (decisión del coordinador 17-11)
FUENTE_DEF = EDIC / "fonts" / "Poppins" / "Poppins-ExtraBold.ttf"
POR_DE = {"stickers": "emoji_sticker", "chips": "chip_pildora", "collage": "collage_bordes"}   # = POR de cada herramienta
SCRIPT_DE = {"stickers": "emoji_sticker.py", "chips": "chip_pildora.py", "collage": "collage_bordes.py"}
MARCAS = ("tachado", "subrayado")
CLAVES_OVERLAY = ("stickers", "chips", "collage", "tachado", "subrayado", "contador")


class ErrorClave(Exception):
    pass


def entradas_cartel():
    """Las 6 entradas aprobadas (Leandro 17-11 «me encantaron las 6»): pop + las curvas de texto de entradas.json."""
    return ("pop",) + tuple(EN.tipos("texto"))


def num(folder):
    m = re.search(r"(\d+)$", str(folder))
    return int(m.group(1)) if m else 1


def rotar(opciones, folder):
    return opciones[(num(folder) - 1) % len(opciones)]


def lista(v):
    if not v:
        return []
    return list(v) if isinstance(v, list) else [v]


def pc(cfg, folder):
    """La entrada de la PIEZA en `_edicion.json` (las herramientas leen sus claves de ahí, no de `_default`)."""
    v = cfg.ed.get(folder) if hasattr(cfg, "ed") else (cfg or {}).get(folder)
    return v if isinstance(v, dict) else {}


PY_PASOS = sys.executable            # editar.py lo pisa con SU intérprete de pasos (PY_PASOS, con cv2) al importar este módulo


def py(script, *args):
    return [PY_PASOS, str(script), *args]


# ─────────────────────────────────────────────────────────────── tiempos (anclas textuales)
def timeline(edit):
    p = Path(edit) / "timeline.json"
    if not p.exists():
        raise ErrorClave(f"no existe {p} (las anclas `por` se buscan ahí)")
    return json.loads(p.read_text(encoding="utf-8"))


def t_ancla(tl, por, n=None):
    """(s, e) de la ocurrencia de `por` en tiempo de la PIEZA (= el de las herramientas: words + prefijo_s, linea_tiempo._off)."""
    off = float(tl.get("prefijo_s") or 0.0)
    try:
        s, e = AN.tiempo(tl.get("words") or [], por, n)
    except AN.ErrorAncla as ex:
        raise ErrorClave(f"«{por}»: {ex}")
    return round(s + off, 3), round(e + off, 3)


def _desde(it, tl):
    if it.get("desde") is not None:
        return float(it["desde"])
    if not it.get("por"):
        raise ErrorClave(f"{it!r}: falta «por» (palabras TEXTUALES de lo que se dice) o «desde»")
    return t_ancla(tl, it["por"], it.get("n"))[0]


# ─────────────────────────────────────────────────────────────── build
def zoom_palabra(edit, p):
    """[cmd] si la pieza declara `zoom_palabra` (escribe edit/zooms.json; lo aplica reaplicar_tras_build → zoom_tramos)."""
    if not p.get("zoom_palabra"):
        return []
    lb = p.get("letterbox")
    if lb and not (isinstance(lb, dict) and lb.get("tramo")):
        print("   ⚠ zoom_palabra + letterbox: el zoom de una pieza letterbox va DENTRO de la ventana (letterbox.py --zoom), "
              "no con zoom_tramos → zoom_palabra NO se corre")
        return []
    if lb:   # letterbox por TRAMO: fuera de su ventana el cuadro es el de siempre → los zooms van con zoom_tramos como en toda pieza
        print(f"   ⓘ zoom_palabra + letterbox con tramo {lb['tramo']}: los zooms corren; uno anclado DENTRO del tramo → letterbox.py "
              "da ERROR (ahí el zoom va con letterbox.py --zoom) → anclalos fuera")
    return [py(COMP / "zoom_palabra.py", str(edit))]


def fuente_letterbox(lb, p):
    if lb.get("fuente"):
        f = Path(str(lb["fuente"]))
        return f if f.is_absolute() else EDIC / f
    from comun import eventual_tipografia as ET
    e = ET.a_de_cfg(p)
    return ET.ruta(e["archivo"]) if e else FUENTE_DEF


def letterbox(edit, p, folder):
    """[cmd] 1:1 sin degradé, variante negro/blanco/desenfocado (rota) y titular de 2 renglones. `letterbox` = "TITULAR" o
    {"cita", "fondo"?, "renglones"?, "fuente"?, "tramo"?: {"por", "hasta"?} (lo que se dice; `tramo_letterbox`) | [t0, t1]}."""
    lb = p.get("letterbox")
    if not lb:
        return []
    lb = {"cita": lb} if isinstance(lb, str) else dict(lb)
    if not str(lb.get("cita") or "").strip():
        raise ErrorClave("letterbox sin «cita» (el titular de la barra de arriba)")
    fondo = lb.get("fondo") or rotar(LETTERBOX_FONDOS, folder)
    if fondo not in LETTERBOX_FONDOS:
        raise ErrorClave(f"letterbox.fondo «{fondo}»: {' | '.join(LETTERBOX_FONDOS)}")
    c = py(COMP / "letterbox.py", str(edit), "--formato", "1x1", "--difuminado", "0", "--fondo", fondo,
           "--cita", str(lb["cita"]), "--fuente", str(fuente_letterbox(lb, p)),
           "--cita-renglones", str(lb.get("renglones") or LETTERBOX_RENGLONES))
    if lb.get("tramo"):
        tr = tramo_letterbox(edit, lb)
        c += ["--tramo", *([f"{x:g}" for x in tr] if isinstance(lb["tramo"], dict) else [str(x) for x in lb["tramo"]])]
    return [c]


def tramo_letterbox(edit, lb):
    """[t0, t1] del letterbox. `tramo` = [t0, t1] en s (como antes) o lo que se DICE (17-11, 3.ª corrida integral H77: a ojo,
    41,2 cortaba el sub «No te acelera» que arranca en 41,19 → su altura salía del cuadro completo, sobre la cara):
    {"por": "frase", "hasta"?: "frase", "n"?} = desde que ARRANCA `por` hasta que TERMINA `hasta` (su 1.ª ocurrencia desde `por`;
    sin `hasta`, el fin de `por`). t0 redondeado para ABAJO al ms: el evento del sub que arranca con esa palabra cae adentro."""
    tr = lb.get("tramo")
    if not tr:
        return None
    if not isinstance(tr, dict):
        return [float(tr[0]), float(tr[1])]
    if not tr.get("por"):
        raise ErrorClave(f"letterbox.tramo {tr!r}: falta «por» (palabras TEXTUALES donde arranca) o dalo como [t0, t1]")
    tl = timeline(edit)
    words, off = tl.get("words") or [], float(tl.get("prefijo_s") or 0.0)
    try:
        i0, i1 = AN.resolver(words, *AN.partir_por(tr["por"], tr.get("n")))
        if tr.get("hasta"):
            occ = [o for o in AN.ocurrencias(AN.tokens(words), AN.objetivo(tr["hasta"])) if o[0] >= i0]
            if not occ:
                raise AN.ErrorAncla(f"«hasta» «{tr['hasta']}» no se dice desde «{tr['por']}» en adelante")
            i1 = occ[0][1]
    except AN.ErrorAncla as ex:
        raise ErrorClave(f"letterbox.tramo «{tr.get('por')}»: {ex}")
    import math
    return [math.floor((float(words[i0]["s"]) + off) * 1000 + 1e-6) / 1000, round(float(words[i1]["e"]) + off, 3)]


def mv_letterbox(edit, p):
    """[[t0, t1, mv]] = la altura del sub mientras dura el letterbox (la a-roll baja a la ventana: la medida en cuadro completo le
    pisa la cara). mv = `letterbox.mv_sub` sobre el `_letterbox.json` que dejó el build. Sin la clave o sin json: [] (golden)."""
    j = Path(edit) / "_letterbox.json"
    if not p.get("letterbox") or not j.exists():
        return []
    info = json.loads(j.read_text(encoding="utf-8"))
    if str(COMP) not in sys.path:
        sys.path.insert(0, str(COMP))
    import letterbox as LB
    t0, t1 = info["tramo"]
    return [[round(float(t0), 3), round(float(t1), 3), LB.mv_sub(info)]]


# ─────────────────────────────────────────────────────────────── subs
def ventanas_marca(edit, p, inicio_oculto, margen):
    """[[ini, fin]] de ocultar_sub de cada tachado/subrayado (TEXTO DINÁMICO: reemplaza al sub) = la ventana de
    `editar.ocultar_sub_carteles` / `marca_texto.ventana_sub`: [_inicio_oculto(desde), desde + dur + después].
    17-11 (coordinador, «una sola lectura por tramo»): el CONTADOR también es texto dinámico (animado) → su ventana
    (`ventana_contador`) entra igual. La cita del letterbox es texto básico (cartel fijo): convive con el sub, no entra."""
    if not any(p.get(m) for m in MARCAS + ("contador",)):
        return []
    out = []
    if p.get("contador"):
        d, h = ventana_contador(edit, p["contador"])
        ini = inicio_oculto(d) if margen[2] == "cuadro" else round(max(0.0, d - margen[0]), 3)
        out.append([ini, round(h + margen[1], 3)])
    if not any(p.get(m) for m in MARCAS):
        return out
    tl = timeline(edit)
    for modo in MARCAS:
        for it in lista(p.get(modo)):
            d = _desde(it, tl)
            h = d + float(it.get("dur") or dur_marca(modo))
            ini = inicio_oculto(d) if margen[2] == "cuadro" else round(max(0.0, d - margen[0]), 3)
            out.append([ini, round(h + margen[1], 3)])
    return out


def dur_marca(modo):
    sys.path.insert(0, str(COMP))
    import marca_texto as MT          # el default de la herramienta (DEF[modo]["dur_s"]), no una copia
    return float(MT.DEF[modo]["dur_s"])


def antes_de_subs(tanda, folder, edit, p, job, cmd_subs):
    """[cmds] que van ANTES de subs.py: textos_renglones --script (escribe cartel + job.ocultar_sub; pide master.ass → si no
    hay, `cmd_subs` (el subs.py del paso) una vez antes) y keywords_auto (palabras_estilo; después de TODO lo que oculta sub)."""
    cs = []
    if p.get("dinamico_script"):
        if not (Path(edit) / "master.ass").exists():
            cs.append(list(cmd_subs))
        cs.append(py(COMP / "textos_renglones.py", str(tanda), folder, "--script", "--aplicar"))
    if p.get("keywords"):
        cs.append(py(EDIC / "scripts" / "plan" / "keywords_auto.py", str(tanda), folder, "--segun-edicion", "--escribir"))
    elif _keywords_viejas(job):
        cs.append(py(EDIC / "scripts" / "plan" / "keywords_auto.py", str(tanda), folder, "--quitar"))
    return cs


def _keywords_viejas(job):
    try:
        jj = json.loads(Path(job).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return any(isinstance(x, dict) and x.get("_origen") == "keywords_auto" for x in (jj.get("palabras_estilo") or []))


# ─────────────────────────────────────────────────────────────── cartel
def entrada_cartel(cfg, folder):
    """La entrada del cartel de ESTA pieza o None. `cartel_entrada`: "<tipo>" = ese · true/"auto" = ("rota", folder): la elige
    `con_entrada` para CADA cartel entre las que su estilo puede dibujar (17-11)."""
    v = cfg.get(folder, "cartel_entrada")
    if not v:
        return None
    ops = entradas_cartel()
    if v is True or v == "auto":
        return ("rota", folder)
    if v not in ops:
        raise ErrorClave(f"cartel_entrada «{v}»: {' | '.join(ops)} (o true/\"auto\" = rota entre piezas)")
    return v


def _opt(cmd, flag, default):
    v = [str(cmd[i + 1]) for i, x in enumerate(cmd[:-1]) if str(x) == flag]
    return v[-1] if v else default


def entrada_vale(cmd, entrada):
    """¿texto_pantalla puede dibujar ESTA entrada en este cartel? Copia NOMBRADA de texto_pantalla.py main (l. ~2424-2434: «--entrada
    pop sólo vale con --estilo renglon (cuadro-exacto) o con --estilo sombra --sombra nube»; defaults --estilo blanca, --sombra
    fuerte); las curvas de entradas.json valen con todo estilo (PNG entero). test_cableado_xc B mira que la regla siga ahí."""
    if entrada != "pop":
        return True
    estilo, sombra = _opt(cmd, "--estilo", "blanca"), _opt(cmd, "--sombra", "fuerte")
    return estilo == "renglon" or (estilo == "sombra" and sombra == "nube")


def con_entrada(cmd, entrada):
    """El comando de texto_pantalla con `--entrada` (sólo si no trae una propia). Rota (17-11, prueba integral H77 ad1: la 1.ª
    pieza rotaba a «pop» sobre un cartel blanca → texto_pantalla rc 1) = (n−1) mod k entre las entradas que ESTE cartel puede
    hacer (`entrada_vale`); una explícita pasa tal cual (manda; si su estilo no la hace, el rojo claro es el de texto_pantalla)."""
    if not entrada or "--entrada" in cmd:
        return cmd
    if isinstance(entrada, tuple):
        entrada = rotar([e for e in entradas_cartel() if entrada_vale(cmd, e)], entrada[1])
    return cmd + ["--entrada", entrada]


def items_chat(edit, p):
    """`cartel_chat` → items de cartel_chat.py (tiempos de la pieza). [{texto, tipo, desde|por, hasta|dura, entrada?}]."""
    v = lista(p.get("cartel_chat"))
    if not v:
        return []
    tl = None
    out = []
    for it in v:
        if not str(it.get("texto") or "").strip():
            raise ErrorClave(f"cartel_chat {it!r}: falta «texto»")
        if it.get("desde") is None:
            tl = tl or timeline(edit)
        d = _desde(it, tl)
        if it.get("hasta") is not None:
            h = float(it["hasta"])
        elif it.get("dura") is not None:
            h = d + float(it["dura"])
        else:
            raise ErrorClave(f"cartel_chat «{it['texto']}»: falta «hasta» o «dura»")
        x = {"texto": it["texto"], "tipo": it.get("tipo") or "burbuja", "desde": round(d, 3), "hasta": round(h, 3)}
        for k in ("entrada", "y", "fs"):
            if it.get(k) is not None:
                x[k] = it[k]
        out.append(x)
    return out


def cmd_chat(entrada, salida, items_json):
    return py(COMP / "cartel_chat.py", str(entrada), str(salida), str(items_json), "--estilo", "burbuja")


# ─────────────────────────────────────────────────────────────── fx (overlays → post_fx overlay_card)
def hay_overlays(p):
    return any(p.get(k) for k in CLAVES_OVERLAY)


def con_origen(pasos):
    """¿`post_fx` trae overlays escritos por esta capa? (sacada la clave, hay que sincronizar igual para que se vayan)."""
    return any(isinstance(x, dict) and x.get("_origen") == ORIGEN for x in (pasos or []))


def overlays(tanda, folder, edit, p, src):
    """[cmds] que dejan los .mov de los overlays (todos MIDEN sobre `src`, el video que entra a fx_pass)."""
    cs = []
    for k in ("stickers", "chips", "collage"):
        if p.get(k):
            cs.append(py(COMP / SCRIPT_DE[k], str(edit), "--video", str(src)))
    xc = Path(edit) / "xc"
    if any(p.get(m) for m in MARCAS):
        tl = timeline(edit)
        for modo in MARCAS:
            for i, it in enumerate(lista(p.get(modo)), 1):
                if not it.get("texto"):
                    raise ErrorClave(f"{modo} {it!r}: falta «texto» (VERBATIM del guión)")
                if modo == "tachado" and not it.get("reemplazo"):
                    raise ErrorClave(f"tachado «{it['texto']}»: falta «reemplazo»")
                c = py(COMP / "marca_texto.py", modo, "--out", str(xc / f"{modo}-{i}.mov"), "--texto", str(it["texto"]),
                       "--desde", f"{_desde(it, tl):g}", "--video", str(src), "--edit", str(edit), "--forzar")
                if it.get("reemplazo"):
                    c += ["--reemplazo", str(it["reemplazo"])]
                if it.get("subrayar"):
                    c += ["--subrayar", str(it["subrayar"])]
                if it.get("dur") is not None:
                    c += ["--dur", f"{float(it['dur']):g}"]
                if it.get("entrada"):
                    c += ["--entrada-reemplazo", str(it["entrada"])]
                if it.get("glitch"):
                    c += ["--glitch", str(int(it["glitch"]))]
                cs.append(c)
    if p.get("contador"):
        cs.append(cmd_contador(edit, p["contador"], xc))
    return cs


def tramos_contador(llegadas, sostener=1.0, tope=None):
    """Tramos ≤ tope (tope_broll; el contador NO está exento) desde que se DICE el 1.er valor hasta `sostener` s después del
    último, partidos en pedazos iguales (cada valor dentro de un tramo)."""
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tope_broll as TB
    tope = tope or TB.TOPE_BROLL_S
    t0, t1 = float(llegadas[0]), float(llegadas[-1]) + float(sostener)
    import math
    n = max(1, math.ceil((t1 - t0) / tope - 1e-9))
    paso = (t1 - t0) / n
    return [(round(t0 + k * paso, 3), round(t0 + (k + 1) * paso, 3)) for k in range(n)]


def tramos_de(edit, c):
    """[(t0, t1)] del contador `c`: los «tramos» a mano («t0@t1,…») o, sin ellos, `tramos_contador` desde que se DICE cada valor
    (los que recibe contador_placa --tramos)."""
    if c.get("tramos"):
        return [tuple(float(x) for x in t.split("@")) for t in str(c["tramos"]).split(",") if t.strip()]
    return tramos_contador(llegadas(edit, [str(x) for x in lista(c.get("en_palabras"))]), c.get("sostener", 1.0))


def ventana_contador(edit, c):
    """(t0, t1) en que el contador está en pantalla = la del overlay_card que pega fx (`overlay_cards`): 1.er t0 → t0 del
    último tramo + su mp4 (`contador_placa.cuadros_pieza`: plano + cola, con el tope). Para `job.ocultar_sub` (paso subs)."""
    sys.path.insert(0, str(COMP))
    import contador_placa as CP          # la cuenta de cuadros de la herramienta, no una copia
    trs = tramos_de(edit, c)
    if not trs:
        raise ErrorClave("contador: sin tramos (ni «tramos» ni «en_palabras» que se digan)")
    t0, t1 = trs[-1]
    return round(trs[0][0], 3), round(t0 + CP.cuadros_pieza(t1 - t0) / CP.FPS, 3)


def llegadas(edit, dice):
    """Cuándo se dice cada valor (la MISMA búsqueda de contador_placa.llegadas_por_palabras: en orden, «sesenta,» vale)."""
    tl = timeline(edit)
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from ancla import norm
    words, off = tl.get("words") or [], float(tl.get("prefijo_s") or 0.0)
    pw = [norm(w.get("text", "")) for w in words]
    out, desde = [], 0
    for it in dice:
        toks = [norm(x) for x in it.split() if norm(x)]
        hit = next((i for i in range(desde, len(pw) - len(toks) + 1)
                    if toks and all(pw[i + j].startswith(toks[j]) for j in range(len(toks)))), None)
        if hit is None:
            raise ErrorClave(f"contador: «{it}» no se dice en la pieza (timeline.json)")
        out.append(round(float(words[hit]["s"]) + off, 3))
        desde = hit + len(toks)
    return out


def cmd_contador(edit, c, xc):
    """`contador` = {"valores": [30,60,90], "en_palabras": ["treinta","sesenta","noventa"], "animar"?, "entrada_numero"?,
    "insignia"?, "anillo"?, "prefijo"?, "sufijo"?, "y"?, "x"?, "tramos"?: "t0@t1,…"}. Siempre --alfa (overlay sobre el a-roll)."""
    vals = [str(int(v)) for v in lista(c.get("valores"))]
    dice = [str(x) for x in lista(c.get("en_palabras"))]
    if not vals or len(vals) != len(dice):
        raise ErrorClave("contador: «valores» (cifras de /marcas) y «en_palabras» (lo que se DICE en cada una), uno por valor")
    tr = c.get("tramos") or ",".join(f"{a:g}@{b:g}" for a, b in tramos_de(edit, c))
    cmd = py(COMP / "contador_placa.py", "--alfa", "--out", str(Path(xc) / "contador.mov"), "--tramos", tr,
             "--valores", ",".join(vals), "--en-palabras", ",".join(dice), "--edit", str(edit))
    for k, flag in (("animar", "--animar-valores"), ("entrada_numero", "--entrada-numero"), ("insignia", "--insignia"),
                    ("prefijo", "--prefijo"), ("sufijo", "--sufijo"), ("y", "--y"), ("x", "--x")):
        if c.get(k) is not None:
            cmd += [flag, str(c[k])]
    if c.get("anillo"):
        cmd += ["--anillo"] + ([] if c["anillo"] is True else [str(c["anillo"])])
    return cmd


def overlay_cards(edit, p):
    """Los pasos `overlay_card` (post_fx) de los overlays de las claves PRESENTES, cada uno con `_origen: xc_overlays`."""
    E = Path(edit)
    out = []
    st = E / "stickers.json"
    tags = {POR_DE[k] for k in POR_DE if p.get(k)}
    if tags and st.exists():
        P = json.loads(st.read_text(encoding="utf-8"))
        for e in (P if isinstance(P, list) else (P.get("elementos") or [])):
            if e.get("_por") in tags and isinstance(e.get("post_fx"), dict):
                out.append({**e["post_fx"], "_origen": ORIGEN, "_de": e["_por"]})
    for modo in MARCAS:
        for i, _ in enumerate(lista(p.get(modo)), 1):
            sc = E / "xc" / f"{modo}-{i}.mov.json"
            if sc.exists():
                pf = dict(json.loads(sc.read_text(encoding="utf-8"))["aplicar"]["post_fx"])
                im = Path(pf["imagen"])
                pf["imagen"] = str(im if im.is_absolute() else (EDIC / im))
                out.append({**pf, "_origen": ORIGEN, "_de": modo})
    if p.get("contador"):
        ks = sorted((E / "xc").glob("contador-k*.mov.json"), key=lambda f: int(re.search(r"-k(\d+)\.mov\.json$", f.name).group(1)))
        sides = [json.loads(f.read_text(encoding="utf-8")) for f in ks]
        for j, (f, s) in enumerate(zip(ks, sides)):
            t0 = float(s["pieza_t0"])
            # el pedazo siguiente entra en SU t0: la cola del anterior no se superpone (dos cifras a la vez)
            t1 = float(sides[j + 1]["pieza_t0"]) if j + 1 < len(sides) else t0 + float(s["dur_mp4"])
            out.append({"paso": "overlay_card", "imagen": str(f.with_suffix("").resolve()), "desde": round(t0, 3),
                        "hasta": round(t1, 3), "x": 0, "y": 0, "_origen": ORIGEN, "_de": "contador"})
    return out
