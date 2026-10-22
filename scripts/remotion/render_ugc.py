# -*- coding: utf-8 -*-
"""render_ugc.py — ugc-dinámico con REMOTION (Leandro 02-10: «quisiera que ugc-dinámico sea con REMOTION… lo único
para criticarle [al ejemplo] es que los tiempos de lectura no son apropiados» · «no cerremos remotion a lo que ya
ugc-dinamico es, sino expandirlo»). Doc: `analisis/UGC-DINAMICO-REMOTION.md`.

    python scripts/remotion/render_ugc.py <TANDA> <pieza> [--palabra gdr1|todos|ninguno] [--anim ejemplo|medida] [--solo-props]
                                          [--desde-s A --hasta-s B] [args extra → subs.py]

Qué hace (lo llama `editar.py` en el paso `subs` cuando la pieza es ugc-dinámico; motor ASS sólo con
`"motor": "ass"` en `_edicion.json`):
  1. `subs.py` con `PRESETS_META` + `SUBS_SIN_QUEMAR` → `master.ass` (lo leen subs_vs_guion y lista_carteles, igual
     que siempre) + el meta de cada renglón de los presets (geometría, tiempos, lectura: los MISMOS que el ASS) y,
     si hay presets «detrás», `av_nosubs_detras.mp4` (esos siguen en ASS, debajo de la persona).
  2. Props de Remotion: cada renglón con su animación medida + la entrada PALABRA POR PALABRA del ejemplo en los
     renglones chicos de la base (GDR 1); las PLACAS de `_edicion.json` → `"placas"` (contador · comparacion ·
     lista · linea_tiempo · producto · titulo · barras), ubicadas por el ESPACIO (insert arriba de la cabeza /
     abajo del cuello, o pantalla completa).
  3. GATE DE LECTURA de las placas (la crítica de Leandro al ejemplo, medida: 7 de 16 placas en pantalla 16-60 %
     de lo que pide leerlas): una placa queda QUIETA y COMPLETA ≥ max(0,8 s, letras/17) desde que entra su último
     elemento · ≤ 34 letras (`"largo_declarado": true` lo vuelve aviso; la lectura no) · no pisa a la siguiente ·
     dentro del safe zone · el insert no toca cabeza ni cuello ni los renglones. Rojo = no se renderiza.
  4. Render Remotion (h264, sin audio) sobre av_nosubs → mux con el audio ORIGINAL (copia) → `final.mp4`.
     Si `master.ass` trae eventos que no son presets (subtítulo normal fuera de los tramos, title card), se
     queman después sobre la salida de Remotion.
Cada renglón chico de la base entra palabra por palabra, pero queda COMPLETO ≥ 0,5 s (piso de renglón) antes
de salir: la última palabra nunca aparece y se va.
`--solo-props` arma props + gate sin renderizar; `--desde-s/--hasta-s` renderiza un tramo (prueba rápida → `_remotion/tramo.mp4`).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
REM = EDIC / "remotion"
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "presets"))
import presets_texto as PT  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

SAFE = (0, 1920)                # 22-10 noche: zona segura FUERA (T1): bordes del cuadro
SAFE_X = (0, 1080)              # tarjetas: bordes del cuadro (T1)
MARGEN = 30                     # aire contra cabeza/cuello y contra los renglones
PISO_COMPLETO_S = PT.LECT["piso_elemento_s"]   # 0,5 s: el renglón palabra por palabra queda completo al menos esto
PLACA_LPS = 17                  # letras/s SIN voz que las lea (tope de subtítulos sin audio; la ref medida pasa con ≤29 letras)
PLACA_PISO_S = PT.LECT["piso_cartel_s"]         # 0,8 s
PLACA_ADELANTO_S = 0.40         # la placa entra antes de su palabra (03-10 Leandro: «que ingrese un poco más antes»; era 0,15)
                                # — por placa: "adelanto" en su spec; nunca pisa a la placa anterior (+0,1 s)
INSERT_MIN_H = 260              # alto mínimo de un espacio para que una placa vaya como insert
INSERT_MIN_K = 0.42             # escala mínima de la tarjeta en un insert (más chica no se lee: va full)
RITMO = {"entra": 0.15, "escalon": 0.22, "cuenta": 0.7, "sale": 0.2}
ELEM_S = 0.25                   # duración de la aparición de cada elemento (Placas.tsx: Aparece; la del ejemplo)
SALE_S = 0.10                   # salida animada de un renglón de la base cuando hay hueco después (la del ejemplo)
SALE_HUECO_S = 0.12             # hueco mínimo para animar la salida; con menos, corte seco (el ejemplo: «al ritmo de la voz»)
# ── ESTILO DE TEXTO (Leandro 02-10: «también replicar estilo (tipografía, animación, etc.) de subtítulos/texto»).
# «robles» = el ejemplo de Remotion, MEDIDO (analisis/UGC-DINAMICO-REMOTION.md § Estilo): GRANDE Roboto 800 en
# minúsculas (tipografia_referencia.py: 81-94 % de la forma), chico Roboto 600 en oración (derivado: el chico es
# chico para medirlo; Gemini: Inter/Roboto/DM Sans 600), mayúscula 97 / 56 px, blanco, SIN contorno, sombra difusa
# suave; sobre placa clara: oscuro #111 + clave azul #0052FF, abajo. Placas: fondo claro con grilla de puntos o azul
# pleno, tarjetas radio 22 con borde, cifras cromadas, serif cursiva y mono, corte seco, whoosh/pop/clic, final a negro.
# «videomm» = lo de antes (Montserrat/Anton, halo negro, placas sobre video desenfocado).
ESTILOS = {
    "robles": {
        "chico": ("Roboto SemiBold", "Roboto/static/Roboto-SemiBold.ttf", 56),
        "grande": ("Roboto ExtraBold", "Roboto/static/Roboto-ExtraBold.ttf", 97),
        "minusculas": True, "interlinea": 1.35, "ancho_max": 860, "color": "#FFFFFF",
        # sombra difusa, MEDIDA con tipografia_referencia.py: la ref oscurece el fondo ~10 niveles junto a la letra y ~4 a
        # 11 px; con op 0,5 la nuestra oscurecía 17-36 y 21 a 6 px (3× más) → 0,3 (= el «#000 30 %» de Gemini). El
        # contraste resultante lo mide el gate de la capa (verificar_render.py) y avisa si baja de 3:1.
        "halo": {"bord": 0, "blur": 16, "op": 0.3, "shad": 0, "shad_op": 0, "modo": "difusa"},
        "sobre_placa": {"claro": {"color": "#111111", "grande": "#0052FF"}, "azul": {"color": "#FFFFFF", "grande": "#FFFFFF"},
                        "abajo": 1920},
        "tema": {"acento": "#0052FF", "tarjeta": "#FFFFFF", "texto": "#111111", "texto2": "#5B6270", "borde": "#E3E8EF",
                 "ok": "#16A34A", "no": "#DC2626", "fondo_full": "claro", "radio": 22, "estilo": "robles",
                 "f": {"semi": "Roboto SemiBold", "bold": "Roboto ExtraBold", "black": "Roboto Black",
                       "serif": "Instrument Serif", "mono": "Roboto Mono Medium"}},
        "fuentes": [("Roboto SemiBold", "Roboto/static/Roboto-SemiBold.ttf", "normal"),
                    ("Roboto ExtraBold", "Roboto/static/Roboto-ExtraBold.ttf", "normal"),
                    ("Roboto Black", "Roboto/static/Roboto-Black.ttf", "normal"),
                    ("Roboto Mono Medium", "RobotoMono/static/RobotoMono-Medium.ttf", "normal"),
                    ("Instrument Serif", "InstrumentSerif/InstrumentSerif-Italic.ttf", "normal")],
        "fondo_tipo": {"contador": "azul", "karaoke": "azul"},   # la ref: cifra cromada y karaoke sobre azul pleno
        "final_negro_s": 0.5, "sfx": True,
    },
    "videomm": {
        # 03-10 Leandro: «el estándar es sin el amarillo» → el acento de las placas tampoco es amarillo (antes #FFD400)
        "tema": {"acento": "#0052FF", "tarjeta": "#FFFFFF", "texto": "#111111", "texto2": "#5B6270", "borde": "transparent",
                 "ok": "#22C55E", "no": "#EF4444", "fondo_full": "video", "radio": 44, "estilo": "videomm",
                 "f": {"semi": "Montserrat", "bold": "Montserrat", "black": "Anton", "serif": "Montserrat", "mono": "Montserrat"}},
        "fuentes": [("Montserrat", "Montserrat/static/Montserrat-SemiBold.ttf", "600"),
                    ("Montserrat", "Montserrat/static/Montserrat-Bold.ttf", "700"),
                    ("Montserrat", "Montserrat/static/Montserrat-ExtraBold.ttf", "800"),
                    ("Anton", "Anton/Anton-Regular.ttf", "normal")],
        "fondo_tipo": {}, "final_negro_s": 0, "sfx": False,
    },
}
PROPIOS = {"mentra", "ginkgo", "melisa", "selenio", "google"}   # en la GRANDE en minúsculas, éstos van con mayúscula
ANCHOR = {1: "start", 2: "middle", 3: "end", 5: "middle"}
CONCURRENCIA = int(os.environ.get("REMOTION_CONCURRENCIA", "4"))
# formato de la capa con alfa: prores (rápido, se puede saltar a cualquier cuadro; ~1 GB por pieza de 90 s) si hay
# ≥ 4 GB libres, si no vp8 (125× más liviano, ~3× más lento; su alfa sólo se lee de corrido). REMOTION_CAPA lo fuerza.
CAPA = os.environ.get("REMOTION_CAPA") or ("prores" if shutil.disk_usage(Path.home()).free >= 4e9 else "vp8")
DEC = ["-c:v", "libvpx"]   # ⛔ ffmpeg decodifica VP8 con su decodificador nativo y PIERDE el alfa: hay que pedir libvpx


def rutas(tanda, pieza):
    T = Path(tanda) if Path(tanda).is_absolute() else DL / tanda
    if not T.is_dir():                            # 16-10: carpeta con el TIPO (H29-REF)
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import tanda_nombre as _TN
        T = _TN.dl_dir(tanda)
    return T, T / pieza, T / pieza / "edit"


def ffprobe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(p)],
                       capture_output=True, text=True)
    d = json.loads(r.stdout)
    n, m = d["streams"][0]["r_frame_rate"].split("/")
    return {"w": d["streams"][0]["width"], "h": d["streams"][0]["height"], "fps": float(n) / float(m),
            "dur": float(d["format"]["duration"])}


def ass_color(c):
    h = re.sub(r"[^0-9A-Fa-f]", "", (c or "").replace("&H", ""))[-6:].rjust(6, "F")
    return "#" + h[4:6] + h[2:4] + h[0:2]


def luego_de(e):
    out = []
    for (a, b), tags in zip(e.get("luego") or [], e.get("luego_tags") or []):
        x = {"t0": a, "t1": b}
        m = re.search(r"\\1c(&H[0-9A-Fa-f]+&?)", tags)
        if m: x["color"] = ass_color(m.group(1))
        m = re.search(r"\\1a&H([0-9A-Fa-f]{2})", tags)
        if m: x["op"] = 1 - int(m.group(1), 16) / 255
        out.append(x)
    return out


def fs_css(fuente, cap_px):
    _, _, cap, _, _, upm = PT.FUENTES[fuente]
    return cap_px * upm / cap


def palabras_de(texto, pal, t0, t1):
    """instante de cada palabra del renglón (en orden), buscando hacia adelante en lo dicho del tramo; la que no
    se encuentra (resumen, cifra) entra con la anterior. Nunca antes del renglón ni después de t1 − piso."""
    out, j, prev = [], 0, t0
    tope = max(t0, t1 - PISO_COMPLETO_S)
    for tok in texto.split(" "):
        n = PT.norm(tok); t = None
        for k in range(j, len(pal)):
            if n and PT.norm(pal[k][0]) == n:
                t, j = pal[k][1], k + 1
                break
        t = prev if t is None else t
        t = min(max(t, t0), tope)
        out.append({"texto": tok, "t": round(t, 3)}); prev = t
    return out


def renglones(meta, modo_palabra, anim="ejemplo"):
    """`anim` = "ejemplo": la base GDR 1 se anima como el ejemplo de Remotion (02-10, medido: palabra que sube con
    fundido · GRANDE desenfocada→nítida con pop · salida animada si hay hueco); los presets de oportunidad (GDR 2/3)
    conservan su animación medida de videomm. "medida": todo con la de videomm."""
    rs = []
    for k_tr, tr in enumerate(meta):
        if tr.get("detras"): continue   # ya quemado debajo de la persona (av_nosubs_detras.mp4)
        gdr = PT.catalogo(tr["preset"])["gdr"]
        # 07-10 (Leandro): el renglón de ABAJO de un preset de dos renglones SIEMPRE en MAYÚSCULAS (red de seguridad: un
        # presets_meta.json viejo; el default vive en presets_texto.abajo_mayus). `str.upper()` conserva tildes y cifras.
        els_ = [x for x in tr["elementos"] if x.get("rol") != "cartel"]
        abajo_ = max(els_, key=lambda x: x.get("base", 0)) if tr["preset"] in getattr(PT, "DOS_RENGLONES", ()) and len(els_) >= 2 else None
        # 07-10 noche (MADRE ad2 «2X1 / DÍA DE LA MADRE»): preset de dos renglones con ≥ 2 líneas y TODAS en mayúsculas a propósito
        # (ninguna chica) → ninguna baja a minúsculas (caso_grande volvía «2x1 / día de la / MADRE»)
        todo_may_ = tr["preset"] in getattr(PT, "DOS_RENGLONES", ()) and len(els_) >= 2 and all(PT.es_grande(x["texto"]) for x in els_)
        for e in tr["elementos"]:
            es_abajo = (e is abajo_) or todo_may_   # 07-10: marca para que estilar() no lo baje a minúsculas (SUSC ad4 «en 6 meses»)
            if es_abajo and any(ch.islower() for ch in e["texto"]):
                e = {**e, "texto": e["texto"].upper()}
            if getattr(PT, "fijas_mayus", None) and PT.fijas_mayus(e["texto"]) != e["texto"]:
                e = {**e, "texto": PT.fijas_mayus(e["texto"])}   # 07-10: «ENVÍO GRATIS» siempre en mayúsculas
            a = e.get("anim") or {}
            r = {"texto": e["texto"], "fuente": PT.FUENTES[e["fuente"]][0], "fs_css": round(fs_css(e["fuente"], e["cap_px"]), 2),
                 "cap_px": e["cap_px"], "x": e["x"], "base": e["base"], "anchor": ANCHOR.get(e.get("an", 2), "middle"),
                 "t0": e["t0"], "t1": e["t1"], "color": ass_color(e["color"]), "op_final": e.get("op_final", 1.0),
                 "anim": {"fade_ms": a.get("fade_ms", 0), "op0": a.get("op0", 1.0), "mov_ms": a.get("mov_ms", 0),
                          "sube_px": a.get("sube", 0) * PT.K, "pop_ms": a.get("pop_ms", 0), "pop_de": a.get("pop_de", 1.0),
                          "revela_ms": a.get("revela_ms", 0)},
                 "luego": luego_de(e), "preset": tr["preset"], "rol": e.get("rol", ""),
                 "caja": e["caja1080"],   # la que mide verificar_render.py contra el render
                 "tramo": k_tr, "grande": PT.es_grande(e["texto"]), "_pal": tr["palabras"], "_abajo": es_abajo}
            chico = not PT.es_grande(e["texto"])
            if modo_palabra == "todos" or (modo_palabra == "gdr1" and gdr == 1 and chico):
                if len(e["texto"].split(" ")) > 1:
                    r["palabras"] = palabras_de(e["texto"], tr["palabras"], e["t0"], e["t1"])
            if anim == "ejemplo" and gdr == 1:
                r["anim_ej"] = True
            rs.append(r)
    return rs


# ───────────────────────── modo ROBLES (03-10: «con Remotion, sin ugc-dinámico») ─────────────────────────
# Las órdenes del ejemplo SIN el sistema de presets (GDR, oportunidades, base fija): los carteles salen de lo DICHO
# (palabras del timeline, cortadas en puntuación, pausa ≥ PAUSA_S, cambio de modo o `robles_maxw` palabras) y cada uno
# se arma como el ejemplo: chico (palabra por palabra) / GRANDE (la palabra clave, entra cuando se dice) / chico. Dónde:
# UNA zona por modo (`mv_zonas` del job), por el ESPACIO, ARRIBA de la cabeza primero (el ejemplo); si arriba sólo
# entran 2 renglones → COMPACTO: chico / GRANDE y el cartel termina en su GRANDE (lo que sigue abre el próximo; si son
# sólo palabras vacías, pasan al arranque de la frase siguiente); split = sobre la costura. La GRANDE: número > palabra
# de contenido más larga; Opus la pisa con `"grandes": {"<texto candidato de _ROBLES-GRANDES.txt>": "<palabra>"}`.
# subs.py igual escribe master.ass (job sin presets) para los gates que lo leen (subs_vs_guion).
PAUSA_S = 0.30
MARCA_K, MARCA_GAP = 0.95, 0.28   # insignia ✓/✕: diámetro y aire contra la GRANDE, en mayúsculas de la GRANDE
STOP = {PT.norm(w) for w in (
    "a al algo alguna alguno ante así aunque bueno cada como con cual de del desde donde el ella ellas ellos en entre "
    "es esa ese eso esta este esto está están estás hay la las le les lo los me mi muy más ni no nos o para pero por "
    "que qué se si sí sin sobre son su sus te tu tú un una uno unos unas va van vas y ya yo ahí acá ahora vos tenés "
    "voy vamos así hasta recién").split()}


def grande_de(toks, forzada=None, compacto=False):
    """(i, j): la GRANDE = toks[i:j]. Un número va con su sustantivo («15 gotas»). En COMPACTO se prefiere la palabra
    de contenido más TARDÍA (el cartel termina en su GRANDE: así no queda picado en pedazos)."""
    ns = [PT.norm(t) for t in toks]
    if forzada:
        fz = PT.norm(forzada).split()
        for i in range(len(ns) - len(fz) + 1):
            if ns[i:i + len(fz)] == fz: return i, i + len(fz)
    best, bi = -1.0, 0
    for i, n in enumerate(ns):
        if not n: continue
        sc = (100 if any(c.isdigit() for c in n) else 0) + (0 if n in STOP else 10 + len(n)) + i * (3 if compacto else 0.01)
        if sc > best: best, bi = sc, i
    bj = bi + 1
    if any(c.isdigit() for c in ns[bi]) and bj < len(ns) and ns[bj] and ns[bj] not in STOP and not any(c.isdigit() for c in ns[bj]):
        bj += 1
    return bi, bj


def robles(T, P, E, job, pc, est, dur):
    """renglones del modo robles + el `meta` mínimo que piden `placas` y la cabeza medida (para las placas)."""
    import ugc_dinamico as UD
    jr = {k: v for k, v in job.items() if k not in ("presets", "curado", "revela", "mv_zonas")}
    jr["maxw"] = pc.get("robles_maxw", 5); jr["subcap"] = pc.get("robles_subcap", 26)   # cartel del ejemplo: 3-5 palabras
    jp = E / "job_robles.json"; jp.write_text(json.dumps(jr, ensure_ascii=False, indent=1), encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k != "PRESETS_META"}
    env.update(SUBS_SIN_QUEMAR="1", PYTHONUTF8="1")
    r = subprocess.run([sys.executable, str(SKILL / "subs.py"), str(jp)], env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:]); raise SystemExit("!! subs.py (robles) falló")
    _, tl, words, _, _ = UD.cargar(T, P, E)
    words = [dict(w) for w in words]
    # el TEXTO es el del GUIÓN (mayúsculas, tildes, puntuación: «Agarrás», «Mentra»), alineado palabra a palabra con lo
    # dicho con el mismo lector que el gate subs_vs_guion; donde el audio dijo otra cosa queda lo dicho
    g = pc.get("guion")
    if g:
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
        import subs_vs_guion as SG
        from difflib import SequenceMatcher
        gp = Path(g) if Path(g).is_absolute() else EDIC / g
        md_bl, orden = SG.bloques_md(gp.read_text(encoding="utf-8"), pc.get("n", 1))
        gw = [p for p, _ in SG.guion_de_pieza(E, md_bl, orden)[0]] if md_bl else []
        A, B = [SG.pelar(w["text"]) for w in words], [SG.pelar(x) for x in gw]
        n_ok = 0
        for op, i1, i2, j1, j2 in SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
            if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
                for k in range(i2 - i1): words[i1 + k]["text"] = gw[j1 + k]; n_ok += 1
        print(f"   texto del guión: {n_ok}/{len(words)} palabras ({gp.name})")
    else:
        print("   ⚠ sin `guion` en _edicion.json: el texto es el de Whisper")
    pal = [(w["text"], w["s"], w["e"]) for w in words]
    cab = UD.suavizar(UD.solo_hablante(UD.cabezas(E), UD.zonas_hablante(E)))
    # modos: los tramos del job (mv_zonas) y los split (split_modos.json → subtítulo sobre la costura)
    tramos = [(float(a), float(b)) for a, b, *_ in (job.get("mv_zonas") or [])] or [(0.0, dur)]
    sm = E / "split_modos.json"
    splits = [(x["t0"], x["t1"]) for x in (json.loads(sm.read_text(encoding="utf-8")) if sm.exists() else [])
              if x.get("modo") == "split"]
    sj = E / "split.json"
    costura = (json.loads(sj.read_text(encoding="utf-8")).get("costura_y") if sj.exists() else None) or 1056
    c, G, il = est["chico"][2], est["grande"][2], est["interlinea"]
    H3 = c + il * G + il * c + 0.25 * c + 24   # bloque de 3 renglones (+ aire de descendentes)
    H2 = c + il * G + 0.25 * c + 24            # compacto: chico / GRANDE
    K_MIN = 0.8
    # (03-10) `"robles_zonas": [[t0, t1, "arriba"|"abajo"|"libre"]]`: Opus fuerza la zona de un tramo (p. ej. abajo
    # del cuello donde no hay demostración y entran los renglones enteros; «libre» = sin persona en cuadro, b-roll full:
    # 3 renglones a tamaño pleno a la altura del ejemplo). El borde va en una pausa (fin de oración / corte de plano)
    ov = [(float(a), float(b), str(n)) for a, b, n in (pc.get("robles_zonas") or [])]
    if ov:
        bordes = sorted({x for a, b in tramos for x in (a, b)} | {x for a, b, _ in ov for x in (a, b) if 0 < x < dur})
        tramos = [(a, b) for a, b in zip(bordes, bordes[1:]) if b - a > 0.05]
    zona = []   # (t0, t1, centro y, escala, nombre, compacto)
    for a, b in tramos:
        fz = next((n for x, y, n in ov if x <= (a + b) / 2 < y), None)
        if fz is None and any(min(b, y) - max(a, x) > 0.5 * (b - a) for x, y in splits):
            zona.append((a, b, costura, 1.0, "costura del split", False)); continue
        if fz == "libre":
            zona.append((a, b, SAFE[0] + H3 / 2 + 20, 1.0, "libre (sin persona) · 3 renglones (forzada)", False)); continue
        libres = {n: (s0, s1) for n, s0, s1 in (espacios(cab, a, b, []) if cab else [])}
        hecho = False
        for n in ((fz,) if fz in ("arriba", "abajo") else ("arriba", "abajo")):
            if n not in libres: continue
            s0, s1 = libres[n]; h = s1 - s0
            for alto, comp in ((H3, False), (H2, True)):
                if h >= K_MIN * alto:
                    k = min(1.0, h / alto); y = (s0 + s1) / 2 if n == "arriba" else s0 + k * alto / 2
                    zona.append((a, b, y, k, f"{n} {'compacto (chico/GRANDE)' if comp else '3 renglones'}"
                                 + (f" ×{k:.2f}" if k < 1 else "") + f" · lugar {h:.0f} px", comp)); hecho = True; break
            if hecho: break
        if not hecho:
            if libres:
                n, (s0, s1) = max(libres.items(), key=lambda z: z[1][1] - z[1][0]); k = K_MIN
                zona.append((a, b, (s0 + s1) / 2, k, f"{n} compacto ×{k:.2f} ⚠ NO ENTRA ({s1 - s0:.0f} px)", True))
            else:
                zona.append((a, b, 480.0, 1.0, "sin hablante", False))
    for a, b, y, k, n, _ in zona: print(f"   zona {a:6.2f}-{b:6.2f} s · centro y {y:5.0f} · {n}")
    zona_de = lambda t: next((z for z in zona if z[0] <= t < z[1]), zona[-1])   # noqa: E731
    # frases de lo dicho: puntuación, pausa, cambio de modo, tope de palabras
    maxw = pc.get("robles_maxw", 5)
    cortes = sorted({float(x) for x in job.get("cortes_forzados") or []} | {a for a, _ in tramos[1:]})
    fr, cur = [], []
    for i, w in enumerate(words):
        if cur:
            p = words[i - 1]
            if (re.search(r"[.,;:!?…]$", p["text"]) or w["s"] - p["e"] >= PAUSA_S or len(cur) >= maxw
                    or any(p["s"] < x <= w["s"] + 0.05 for x in cortes)):
                fr.append(cur); cur = []
        cur.append(i)
    if cur: fr.append(cur)
    limpio = lambda t: re.sub(r"[.,;:…]+$", "", t)   # noqa: E731
    forz = {PT.norm(k): v for k, v in (pc.get("grandes") or {}).items()}
    carteles, elegidas, arrastre = [], [], []
    for n_f, f in enumerate(fr):
        rest = arrastre + f; arrastre = []
        while rest:
            toks = [limpio(words[i]["text"]) for i in rest]
            cand = " ".join(toks)
            comp = zona_de(words[rest[0]]["s"])[5]
            gi, gj = grande_de(toks, forz.get(PT.norm(cand)), comp)
            if comp and gj < len(rest):
                cola = rest[gj:]
                vacia = all(PT.norm(words[i]["text"]) in STOP for i in cola)
                sig = fr[n_f + 1] if n_f + 1 < len(fr) else None
                if vacia and re.search(r"[.?!…]$", words[cola[-1]]["text"]):
                    sig = None   # cierra su oración («no es un chorro así.»): la GRANDE se la lleva, no pasa a la otra
                if vacia and sig and words[sig[0]]["s"] - words[cola[-1]]["e"] < 0.6 \
                        and not any(words[cola[-1]]["s"] < x <= words[sig[0]]["s"] for x in cortes):
                    carteles.append((rest[:gj], gi, gj)); arrastre = cola; rest = []
                elif vacia:   # sin frase siguiente o fin de oración: la GRANDE se extiende hasta el final
                    carteles.append((rest, gi, len(rest))); rest = []
                else:
                    carteles.append((rest[:gj], gi, gj)); rest = cola
            else:
                carteles.append((rest, gi, gj)); rest = []
            _, a_, b_ = carteles[-1]
            elegidas.append(f"{words[carteles[-1][0][0]]['s']:6.2f}  «{cand}» → {' '.join(toks[a_:b_])}")
    rs = []
    marcas = {PT.norm(k): v for k, v in (pc.get("robles_marcas") or {}).items()}
    for k_ev, (idx, gi, gj) in enumerate(carteles):
        t0 = words[idx[0]]["s"]; fin_voz = words[idx[-1]]["e"]
        t1 = carteles[k_ev + 1] and words[carteles[k_ev + 1][0][0]]["s"] if k_ev + 1 < len(carteles) else dur
        t1 = min(t1, fin_voz + 0.6, dur, *[x for x in cortes if x > t0 + 0.2] or [dur])
        t1 = round(max(t1, fin_voz + 0.05), 3)
        _, _, y, esc, _, comp = zona_de(t0)
        toks = [limpio(words[i]["text"]) for i in idx]
        tt = [round(words[i]["s"], 3) for i in idx]
        lineas = [(list(range(0, gi)), "chico"), (list(range(gi, gj)), "grande"), (list(range(gj, len(idx))), "chico")]
        lineas = [x for x in lineas if x[0]]
        caps = [(G if rol == "grande" else c) * esc for _, rol in lineas]
        alto = caps[0] + sum(il * cp for cp in caps[1:]) + 0.25 * caps[-1]
        b = y - alto / 2 + caps[0]
        for j, ((ks, rol), cp) in enumerate(zip(lineas, caps)):
            if j: b += il * cp
            r = {"texto": " ".join(toks[q] for q in ks), "fuente": "", "fs_css": 0, "cap_px": round(cp, 1), "x": 540,
                 "base": round(b, 1), "anchor": "middle", "t0": round(min(tt[ks[0]], t1 - 0.3), 3), "t1": t1,
                 "color": est["color"], "op_final": 1.0,
                 "anim": {"fade_ms": 0, "op0": 1.0, "mov_ms": 0, "sube_px": 0, "pop_ms": 0, "pop_de": 1.0, "revela_ms": 0},
                 "luego": [], "preset": "robles", "rol": rol, "tramo": k_ev, "grande": rol == "grande", "anim_ej": True}
            if rol == "chico":
                r["palabras"] = [{"texto": toks[q], "t": round(min(tt[q], t1 - PISO_COMPLETO_S), 3)} for q in ks]
            else:   # (03-10) `"robles_marcas": {"<GRANDE>": "ok"|"no"}` → insignia ✓/✕ (el par queda centrado)
                mk = marcas.get(PT.norm(r["texto"]))
                if mk in ("ok", "no"):
                    r["marca"] = mk; r["x"] = round(540 + (MARCA_K + MARCA_GAP) * cp / 2, 1)
            rs.append(r)
    (P / "_ROBLES-GRANDES.txt").write_text(
        "# texto candidato → GRANDE · para cambiarla: \"grandes\": {\"<texto candidato>\": \"<palabra>\"} en _edicion.json\n"
        + "\n".join(elegidas), encoding="utf-8")
    print(f"   robles: {len(fr)} frases · {len(carteles)} carteles · {len(rs)} renglones · GRANDE → {P.name}/_ROBLES-GRANDES.txt")
    return rs, [{"palabras": pal, "preset": "todos_repiten"}], cab


def salidas(rs):
    """salida animada sólo donde hay HUECO: si lo siguiente en esa misma franja entra enseguida, corte seco."""
    for r in rs:
        if not r.get("anim_ej"): continue
        a0, a1 = r["base"] - 1.3 * r["cap_px"], r["base"] + 0.4 * r["cap_px"]
        sig = [o["t0"] for o in rs if o is not r and o["t0"] >= r["t1"] - 0.05
               and o["base"] - 1.3 * o["cap_px"] < a1 + 40 and o["base"] + 0.4 * o["cap_px"] > a0 - 40]
        hueco = (min(sig) - r["t1"]) if sig else 9.0
        if hueco >= SALE_HUECO_S: r["sale_s"] = round(min(SALE_S, hueco - 0.02), 3)
    return rs


# ───────────────────────── estilo de texto ─────────────────────────
_PIL, _MET = {}, {}


def _ft(rel, fs):
    from PIL import ImageFont
    k = (rel, int(round(fs)))
    if k not in _PIL: _PIL[k] = ImageFont.truetype(str(PT.BANCO / rel), max(1, int(round(fs))))
    return _PIL[k]


def _metr(rel):
    """(unidades por em, alto de mayúscula) de la fuente."""
    if rel not in _MET:
        from fontTools.ttLib import TTFont
        f = TTFont(PT.BANCO / rel); _MET[rel] = (f["head"].unitsPerEm, f["OS/2"].sCapHeight)
    return _MET[rel]


def caso_grande(texto):
    """la GRANDE de la referencia va en minúsculas («presentado», «cabeza»); nombres propios con mayúscula
    («Google»), siglas con dígito tal cual (B6, D3), «2X1» → «2x1»."""
    out = []
    for tok in texto.split(" "):
        if re.fullmatch(r"\d+x\d+", tok.lower()): out.append(tok.lower())
        elif any(ch.isdigit() for ch in tok): out.append(tok)
        elif PT.norm(tok) in PROPIOS: out.append(tok[:1].upper() + tok[1:].lower())
        else: out.append(tok.lower())
    return " ".join(out)


def conjuntos(rs):
    """renglones a la vista JUNTOS: mismo tramo y tiempos que se pisan (un par de `atributos` que reemplaza al
    anterior es otro conjunto)."""
    out, vistos = [], set()
    for i, r in enumerate(rs):
        if i in vistos: continue
        g, pend = [i], [i]; vistos.add(i)
        while pend:
            a = rs[pend.pop()]
            for j, o in enumerate(rs):
                if j in vistos or o["tramo"] != a["tramo"]: continue
                if o["t0"] < a["t1"] and a["t0"] < o["t1"]: vistos.add(j); g.append(j); pend.append(j)
        out.append([rs[k] for k in sorted(g, key=lambda k: rs[k]["base"])])
    return out


def _caja(r):
    """caja de la TINTA real (no del avance ni de la mayúscula): la que mide verificar_render.py. Con la GRANDE en
    minúsculas la tinta empieza a la altura de la x y baja con las descendentes (piloto 02-10: «personas» +25/+20)."""
    w = r["_w"]; x = r["x"]
    x0 = x if r["anchor"] == "start" else (x - w / 2 if r["anchor"] == "middle" else x - w)
    ft = _ft(r["_rel"], r["fs_css"]); asc = ft.getmetrics()[0]
    # getbbox de PIL da el AVANCE en x, no la tinta («1»: 11 y 25 px de margen) → la máscara dibujada
    m, (ox, oy) = ft.getmask2(r["texto"]); bb = m.getbbox() or (0, 0, 0, 0)
    r["caja"] = [round(x0 + ox + bb[0]), round(r["base"] - asc + oy + bb[1]), round(x0 + ox + bb[2]),
                 round(r["base"] - asc + oy + bb[3])]


def estilar(rs, est):
    """El estilo de texto de la REFERENCIA sobre la geometría del plan (qué va, dónde y cuándo lo decidió
    `ugc_dinamico`, con su gate de espacio y lectura): fuente, caja y tamaño medidos; cada conjunto se re-apila con
    la interlínea de la ref, CENTRADO donde estaba. Sólo ACHICA (tamaño ≤ el del plan): el bloque nuevo queda dentro
    del que el plan ya ubicó, sin tocar cabeza/cuello. Si un renglón pasa `ancho_max`, se achica la letra."""
    if not est.get("chico"): return
    for r in rs:
        r["_b0"], r["_c0"] = r["base"], r["cap_px"]
        fam, rel, cap = est["grande"] if r["grande"] else est["chico"]
        upm, capu = _metr(rel)
        if r["grande"] and est["minusculas"] and not r.get("_abajo") and r.get("preset") != "lista_apilada": r["texto"] = PT.fijas_mayus(caso_grande(r["texto"]))   # 07-10: «ENVÍO GRATIS» sobrevive al minúsculas del estilo robles
        cap = min(cap, r["cap_px"])
        fs = cap * upm / capu
        w = _ft(rel, fs).getlength(r["texto"])
        if w > est["ancho_max"]:
            fs *= est["ancho_max"] / w; cap = fs * capu / upm; w = est["ancho_max"]
        r.update(fuente=fam, fs_css=round(fs, 2), cap_px=round(cap, 1), color=(r["color"] if str(r.get("color", "")).upper() == "#E09C24" else est["color"]), _w=w, _rel=rel)   # 07-10 tarde: el DORADO declarado (acento) sobrevive al blanco del estilo robles
        r["luego"] = [{k: v for k, v in l.items() if k != "color"} for l in r.get("luego") or []]   # la ref: todo blanco
    for g in conjuntos(rs):
        centro = lambda r, b, c: b - c / 2   # noqa: E731
        fila = any(abs(a["_b0"] - b["_b0"]) < 0.6 * min(a["_c0"], b["_c0"]) for a in g for b in g if a is not b)
        if len(g) == 1 or fila or any(r["anchor"] != "middle" for r in g):
            for r in g: r["base"] = round(centro(r, r["_b0"], r["_c0"]) + r["cap_px"] / 2, 1)
        else:
            top0 = min(r["_b0"] - r["_c0"] for r in g); bot0 = max(r["_b0"] + 0.25 * r["_c0"] for r in g)
            bs = [0.0]
            for k in range(1, len(g)): bs.append(bs[-1] + est["interlinea"] * g[k]["cap_px"])
            top1 = bs[0] - g[0]["cap_px"]; bot1 = bs[-1] + 0.25 * g[-1]["cap_px"]
            dy = (top0 + bot0) / 2 - (top1 + bot1) / 2
            for r, b in zip(g, bs): r["base"] = round(b + dy, 1)
            # la interlínea de la ref es muy apretada: una GRANDE con descendente (g, j, p, q, y) tocaba el renglón de
            # abajo (piloto 02-10, «D3 y»). Entre la TINTA de una línea y la de la siguiente, ≥ 12 % de la mayúscula
            # de abajo; lo agregado se reparte (el bloque queda centrado donde estaba)
            for r in g: _caja(r)
            extra = 0.0
            for k in range(1, len(g)):
                falta = g[k - 1]["caja"][3] + 0.12 * g[k]["cap_px"] - g[k]["caja"][1]
                if falta > 0:
                    for r in g[k:]: r["base"] = round(r["base"] + falta, 1); _caja(r)
                    extra += falta
            if extra:
                for r in g: r["base"] = round(r["base"] - extra / 2, 1)
        for r in g: _caja(r)


# escalera de la sombra difusa (estilo robles): 1er peldaño = la de la ref; después más densa cerca de la letra (más
# opacidad, después expansión = trazo negro desenfocado), nunca un contorno duro. (bord px, blur, op)
ESCALERA_SOMBRA = [(0, 16, 0.30), (0, 16, 0.55), (2, 14, 0.70), (4, 12, 0.85), (6, 12, 1.0), (8, 10, 1.0)]
CONTRASTE_OBJ = 4.5   # la casa (qa_contraste_render): primer peldaño que pasa 4,5:1 + uno; la ref mide 3,8-8,2:1 (mediana ~5)


def escalera_sombra(rs, base, pls, n=30):
    """Elige la fuerza de la sombra POR PIEZA (como `qa_contraste_render` con el subtítulo): emula en numpy el texto
    blanco + su sombra sobre los cuadros reales de av_nosubs (máscara PIL de la misma fuente) y mide el contraste contra
    el fondo inmediato (anillo de 2-8 px, el 90 % más claro). → (halo, informe). 02-10: con la sombra de la ref
    (op 0,3) R65/ad6 daba 1,6-1,8:1 — el subtítulo va sobre ropa clara, el de la ref sobre una pared gris."""
    import cv2
    import numpy as np
    cand = [r for r in rs if r["t1"] - r["t0"] >= 0.4 and not r.get("sobre")
            and not any(p["t0"] <= r["t1"] - 0.15 < p["t1"] for p in pls if p["modo"] == "full")]
    if not cand: return None, "sin renglones para medir"
    paso = max(1, len(cand) // n); muestra = cand[::paso][:n]
    datos = []
    for r in muestra:
        t = r["t1"] - 0.15
        p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(base), "-frames:v", "1", "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-"], capture_output=True)
        if len(p.stdout) != 1080 * 1920 * 3: continue
        B = np.frombuffer(p.stdout, np.uint8).reshape(1920, 1080, 3).astype(np.float32) / 255.0
        ft = _ft(r["_rel"], r["fs_css"]); asc = ft.getmetrics()[0]
        mk, (ox, oy) = ft.getmask2(r["texto"]); mk = np.array(mk, dtype=np.uint8).reshape(mk.size[1], mk.size[0])
        x0 = r["x"] if r["anchor"] == "start" else (r["x"] - r["_w"] / 2 if r["anchor"] == "middle" else r["x"] - r["_w"])
        X, Y = int(round(x0 + ox)), int(round(r["base"] - asc + oy))
        M = np.zeros((1920, 1080), np.float32)
        h, w = mk.shape; ya, xa = max(0, Y), max(0, X); yb, xb = min(1920, Y + h), min(1080, X + w)
        if yb <= ya or xb <= xa: continue
        M[ya:yb, xa:xb] = mk[ya - Y:yb - Y, xa - X:xb - X] / 255.0
        datos.append((B, M, (ya, yb, xa, xb)))
    if not datos: return None, "sin cuadros"

    def lum(x):
        c = np.where(x <= 0.03928, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
        return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]
    res = []
    for bord, blur, op in ESCALERA_SOMBRA:
        ks = []
        for B, M, (ya, yb, xa, xb) in datos:
            ya, yb, xa, xb = max(0, ya - 40), min(1920, yb + 40), max(0, xa - 40), min(1080, xb + 40)
            m = M[ya:yb, xa:xb]; g = (m > 0.5).astype(np.uint8)
            s = cv2.dilate(m, np.ones((2 * bord + 1,) * 2, np.uint8)) if bord else m
            s = np.clip(op * cv2.GaussianBlur(s, (0, 0), blur * 0.55), 0, 1)
            comp = B[ya:yb, xa:xb] * (1 - s[..., None])
            comp = comp * (1 - m[..., None]) + m[..., None]   # el texto blanco arriba
            d2 = cv2.dilate(g, np.ones((5, 5), np.uint8)); d8 = cv2.dilate(g, np.ones((17, 17), np.uint8))
            an = (d8 > 0) & (d2 == 0)
            if an.any(): ks.append(1.05 / (float(np.percentile(lum(comp)[an], 90)) + 0.05))
        ks.sort(); res.append((bord, blur, op, ks[len(ks) // 10] if ks else 0.0, ks[len(ks) // 2] if ks else 0.0))
    i = next((k for k, x in enumerate(res) if x[3] >= CONTRASTE_OBJ), len(res) - 1)
    # SIN el «+ uno» de qa_contraste_render (02-10, decisión a revisar con Leandro): en R65/ad6 el primer peldaño que
    # pasa ya da 5,0/5,4:1 — el nivel de la ref (mediana ~5:1) — y el siguiente 8,4/8,9:1, el doble de oscuro que la ref.
    # El gate de la capa mide el contraste REAL después del render y avisa si algo queda abajo.
    bord, blur, op, p10, med = res[i]
    inf = (f"sombra (escalera, {len(datos)} renglones): " + " · ".join(f"{'▶' if k == i else ''}op {x[2]} bord {x[0]}: {x[3]:.1f}/{x[4]:.1f}"
                                                                        for k, x in enumerate(res)) + "  (peor 10 % / mediana, :1)")
    return {"bord": bord, "blur": blur, "op": op, "shad": 0, "shad_op": 0, "modo": "difusa"}, inf


def caja_full(rs, t0, t1):
    """la tarjeta de una placa a pantalla completa: el alto libre más grande del safe zone sin los renglones."""
    hu = [(SAFE[0], SAFE[1])]
    for (y0, y1) in bandas_de(rs, t0, t1):
        hu = [s for (a, b) in hu for s in ((a, min(b, y0 - MARGEN)), (max(a, y1 + MARGEN), b)) if s[1] - s[0] > 0]
    a, b = max(hu, key=lambda s: s[1] - s[0]) if hu else SAFE
    return [SAFE_X[0], a, SAFE_X[1], b]


def sobre_placa(rs, pls, est):
    """Como la ref: durante una placa a pantalla completa (fondo claro o azul) el subtítulo BAJA al tercio inferior
    (borde de abajo en `abajo`, dentro del safe zone) y cambia de color (oscuro + clave azul sobre claro; blanco
    sobre azul), sin sombra. Un conjunto que arranca ≤ 0,25 s antes o termina ≤ 0,35 s después de la placa estira la
    placa para quedar entero adentro; el que la cruza más, sólo cambia de color mientras la placa está."""
    sp = est.get("sobre_placa")
    if not sp: return
    full = [p for p in pls if p["modo"] == "full" and p.get("fondo") in ("claro", "azul")]
    for g in conjuntos(rs):
        a, b = min(r["t0"] for r in g), max(r["t1"] + (r.get("sale_s") or 0) for r in g)
        for p in full:
            if b <= p["t0"] or a >= p["t1"]: continue
            col = sp[p["fondo"]]
            dentro = a >= p["t0"] - 0.25 and b <= p["t1"] + 0.35
            if dentro:
                p["t0"], p["t1"] = round(min(p["t0"], a - 0.02), 3), round(max(p["t1"], b), 3)
                dy = sp["abajo"] - max(r["base"] + 0.25 * r["cap_px"] for r in g)
                for r in g: r["base"] = round(r["base"] + dy, 1); _caja(r)
            for r in g:
                r.setdefault("sobre", []).append({"t0": p["t0"] if not dentro else a - 0.05, "t1": p["t1"],
                                                  "color": col["grande"] if r["grande"] else col["color"]})
    full.sort(key=lambda p: p["t0"])
    for p, q in zip(full, full[1:]):   # el estirón no puede pisar a la placa siguiente
        if p["t1"] > q["t0"] - 0.05: p["t1"] = round(q["t0"] - 0.05, 3)
    for p in full:
        p["caja"] = [round(v) for v in caja_full(rs, p["t0"], p["t1"])]


def sfx_placas(pls):
    """los sonidos de la ref (Gemini, 02-10): whoosh suave al entrar cada placa, pop en los elementos que aparecen
    después (≥ 0,3 s del sonido anterior: /ritmo, ≤ 2 altos en 0,5 s), clics rápidos mientras cuenta un contador."""
    ev = []
    for p in pls:
        if p["tipo"] == "conteo":   # (03-10) la cápsula chica entra con un pop; un clic suave en cada número dicho (la ref)
            ev.append({"t": p["t0"], "tipo": "pop", "texto": "conteo", "preset": "placa", "rol": "entrada"})
            ev += [{"t": k["t"], "tipo": "click", "texto": "conteo", "preset": "placa", "rol": f"n{k['n']}"}
                   for k in p["datos"].get("_ticks", []) if k["t"] - p["t0"] >= 0.15]
            continue
        ev.append({"t": p["t0"], "tipo": "whoosh", "texto": p["tipo"], "preset": "placa", "rol": "entrada"})
        r = p["ritmo"]; d = p["datos"]; ult = p["t0"]
        n = {"lista": len(d.get("items", [])) + (1 if d.get("titulo") else 0), "linea_tiempo": len(d.get("hitos", [])),
             "comparacion": 2, "producto": 2 + (1 if d.get("linea") else 0), "titulo": 2 if d.get("chico") else 1}.get(p["tipo"], 0)
        for k in range(n):
            t = p["t0"] + r["entra"] + k * r["escalon"]
            if t - ult >= 0.3: ev.append({"t": round(t, 3), "tipo": "pop", "texto": p["tipo"], "preset": "placa", "rol": f"elemento{k + 1}"}); ult = t
        if p["tipo"] in ("contador", "barras"):
            t0 = p["t0"] + r["entra"] + (0.1 if p["tipo"] == "contador" else 0)
            for k in range(int(r["cuenta"] / 0.09)):
                ev.append({"t": round(t0 + k * 0.09, 3), "tipo": "click", "texto": p["tipo"], "preset": "placa", "rol": "cuenta"})
    return ev


# ───────────────────────── placas ─────────────────────────
def letras(*ts):
    return sum(len(re.sub(r"\s", "", str(t or ""))) for t in ts)


def fmt_num(n, dec=0):
    s = f"{n:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def perfil(tipo, d, r):
    """→ (letras visibles, segundos hasta que entra el ÚLTIMO elemento, [ancho, alto] de diseño). Espejo de
    Placas.tsx: si cambia el ritmo allá, cambia acá."""
    e, k = r["entra"], r["escalon"]
    if tipo == "conteo":   # (03-10) cápsula chica «n/total» + barra (Placas.tsx: Conteo)
        tot = int(d.get("total", 15))
        return letras(f"{tot}/{tot}"), e + ELEM_S, [190, 100]
    if tipo == "contador":
        num = f"{d.get('prefijo', '')}{fmt_num(float(d.get('numero', 0)), int(d.get('decimales', 0)))}{d.get('sufijo', '')}"
        return letras(num, d.get("rotulo"), d.get("pildora")), max(e + r["cuenta"], e + k + ELEM_S), [900, 520 + (90 if d.get("pildora") else 0)]
    if tipo == "comparacion":
        a, b = d.get("a", {}), d.get("b", {})
        return letras(a.get("titulo"), a.get("linea"), b.get("titulo"), b.get("linea")), e + k + 0.35, [920, 560]
    if tipo == "lista":
        it = d.get("items", []); ti = 1 if d.get("titulo") else 0
        return letras(d.get("titulo"), *it), e + k * (ti + len(it) - 1) + ELEM_S, [900, 140 + 120 * len(it) + 90 * ti]
    if tipo == "linea_tiempo":
        h = d.get("hitos", [])
        return (letras(*[x.get("rotulo") for x in h], *[x.get("sub") for x in h]),
                e + k * max(0, len(h) - 1) + ELEM_S, [960, 400])
    if tipo == "producto":
        n = 2 + (1 if d.get("linea") else 0)
        return letras(d.get("nombre"), d.get("linea")), e + k * (n - 1) + ELEM_S, [860, 760]
    if tipo == "titulo":
        n = (2 if d.get("chico") else 1) + (1 if d.get("pildora") else 0)
        return (letras(d.get("chico"), d.get("grande"), d.get("pildora")), e + k * (n - 1) + 0.52,
                [940, 400 + (100 if d.get("pildora") else 0)])
    if tipo == "karaoke":   # todo el texto a la vista (atenuado) desde que entra: la lectura corre desde ahí
        return letras(d.get("texto")), e + ELEM_S, [920, 520]
    if tipo == "barras":
        it = d.get("items", [])
        return (letras(*[x.get("rotulo") for x in it], *[fmt_num(float(x.get("valor", 0))) + str(x.get("sufijo", "")) for x in it]),
                e + k * max(0, len(it) - 1) + r["cuenta"], [920, 620])
    raise SystemExit(f"!! placa de tipo desconocido: {tipo}")


def buscar(frase, W, desde=0):
    toks = [PT.norm(x) for x in str(frase).split() if PT.norm(x)]
    for i in range(desde, len(W) - len(toks) + 1):
        if all(W[i + k][0] == toks[k] for k in range(len(toks))): return i, i + len(toks) - 1
    return None


def espacios(cab, t0, t1, bandas):
    """regiones verticales libres [y0, y1] del safe zone en [t0, t1]: arriba de la cabeza y abajo del cuello del que
    habla, sin las bandas de los renglones activos."""
    import ugc_dinamico as UD
    regs = []
    if cab:
        ks = UD._hb_ks(cab, t0, t1)
        if ks:
            top = min(hb[1] for k in ks for hb in cab["cajas"][k]); bot = max(hb[3] for k in ks for hb in cab["cajas"][k])
            regs = [("arriba", SAFE[0], top - MARGEN), ("abajo", bot + MARGEN, SAFE[1])]
    if not regs: return []
    out = []
    for nom, a, b in regs:
        segs = [(a, b)]
        for (y0, y1) in bandas:
            nxt = []
            for (s0, s1) in segs:
                if y1 + MARGEN <= s0 or y0 - MARGEN >= s1: nxt.append((s0, s1)); continue
                if y0 - MARGEN > s0: nxt.append((s0, y0 - MARGEN))
                if y1 + MARGEN < s1: nxt.append((y1 + MARGEN, s1))
            segs = nxt
        out += [(nom, s0, s1) for (s0, s1) in segs if s1 - s0 > 0]
    return out


def bandas_de(rs, t0, t1):
    bs = []
    for r in rs:
        if r["t1"] <= t0 or r["t0"] >= t1: continue
        bs.append((r["base"] - 1.3 * r["cap_px"], r["base"] + 0.4 * r["cap_px"]))
    bs.sort(); out = []
    for b in bs:
        if out and b[0] <= out[-1][1] + 10: out[-1] = (out[-1][0], max(out[-1][1], b[1]))
        else: out.append(b)
    return out


def tiempos(sp, W, cur=0, dur=1e9, piso=0.0):
    """tiempos de UNA placa contra lo dicho W = [(norm, s, e)] → dict o None si no encuentra la frase. Lo usan
    `placas` (acá) y `ugc_dinamico.py` (frecuencia: la placa es LA oportunidad de esa frase). `piso` = no entra antes
    (el fin de la placa anterior + 0,1 s): el adelanto se achica, nunca pisa."""
    tipo = sp["tipo"]; d = sp.get("datos", {}); rit = {**RITMO, **(sp.get("ritmo") or {})}
    ij = buscar(sp["desde"], W, cur); ij2 = buscar(sp.get("hasta", sp["desde"]), W, ij[0] if ij else cur)
    if not ij or not ij2: return None
    nl, listo, dis = perfil(tipo, d, rit)
    lect = max(PLACA_PISO_S, nl / PLACA_LPS)
    ws = W[ij[0]][1]
    t0 = max(0.0, min(piso, ws), ws - float(sp.get("adelanto", PLACA_ADELANTO_S)))
    # la DURACIÓN la decide la lectura, no la voz (la crítica al ejemplo): si la frase termina antes, la placa
    # se queda hasta cumplirla; si eso pisa a la siguiente, es rojo
    t1 = min(dur, max(W[ij2[1]][2] + 0.3, t0 + listo + lect + rit["sale"]))
    return {"t0": t0, "t1": t1, "listo": listo, "lect": lect, "nl": nl, "dis": dis, "rit": rit, "i": ij[0], "j": ij2[1]}


def ventanas(specs, words):
    """[(t0, t1, "placa_<tipo>")] de las placas de una pieza, con las palabras del timeline ({text, s, e})."""
    W = [(PT.norm(w["text"]), w["s"], w["e"]) for w in words]
    out, cur = [], 0
    for sp in specs or []:
        x = tiempos(sp, W, cur, piso=out[-1][1] + 0.1 if out else 0.0)
        if x: out.append((x["t0"], x["t1"], "placa_" + sp["tipo"])); cur = x["i"]
    return out


def placas(specs, meta, rs, cab, dur, est=None):
    est = est or ESTILOS["videomm"]
    W = [(PT.norm(p[0]), p[1], p[2]) for tr in meta for p in tr["palabras"]]
    out, rojos, avisos, cur = [], [], [], 0
    for n, sp in enumerate(specs):
        tipo = sp["tipo"]; d = sp.get("datos", {})
        x = tiempos(sp, W, cur, dur, piso=out[-1]["t1"] + 0.1 if out else 0.0)
        if not x:
            rojos.append(f"placa {n + 1} ({tipo}): no encuentro «{sp['desde']}» / «{sp.get('hasta')}» en lo dicho"); continue
        cur = x["i"]; t0, t1, listo, lect, nl, dis, rit = (x[k] for k in ("t0", "t1", "listo", "lect", "nl", "dis", "rit"))
        if tipo == "karaoke":   # cada palabra del texto se enciende cuando la voz la dice (la que no coincide, con la anterior)
            pal, k, prev = [], x["i"], W[x["i"]][1]
            for tok in str(d.get("texto", "")).split():
                n_ = PT.norm(tok)
                for q in range(k, x["j"] + 1):
                    if n_ and W[q][0] == n_: prev, k = W[q][1], q + 1; break
                pal.append({"texto": tok, "t": round(prev, 3)})
            d = {**d, "_palabras": pal}
        if tipo == "conteo":   # (03-10) cada número dicho en el tramo enciende la cuenta
            tk = [{"n": int(W[q][0]), "t": round(W[q][1], 3)} for q in range(x["i"], x["j"] + 1) if W[q][0].isdigit()]
            d = {**d, "_ticks": tk}
        if nl > PT.MAX_LETRAS:
            (avisos if sp.get("largo_declarado") else rojos).append(
                f"placa {n + 1} ({tipo}): {nl} letras > {PT.MAX_LETRAS} (Leandro 28-09: «máximo 34 letras por preset»)")
        # dónde: el ESPACIO decide (Leandro 02-10: «todo»: full, insert y según el espacio)
        modo = sp.get("modo", "auto"); bandas = bandas_de(rs, t0, t1)
        caja = None
        if sp.get("caja"):   # (03-10) caja FIJA (rótulo/conteo en una esquina): insert; ningún renglón la puede tocar
            caja, modo = [float(v) for v in sp["caja"]], "insert"
            for r in rs:
                if r["t1"] <= t0 or r["t0"] >= t1 or not r.get("caja"): continue
                c_ = r["caja"]
                if c_[0] < caja[2] + 8 and c_[2] > caja[0] - 8 and c_[1] < caja[3] + 8 and c_[3] > caja[1] - 8:
                    rojos.append(f"placa {n + 1} ({tipo}): su caja fija toca el renglón «{r['texto']}» ({r['t0']:.2f} s)")
        if modo in ("auto", "insert") and caja is None:
            libres = sorted(espacios(cab, t0, t1, bandas), key=lambda r: (r[0] != "arriba", -(r[2] - r[1])))
            for nom, a, b in libres:
                k = min((SAFE_X[1] - SAFE_X[0]) / dis[0], (b - a) / dis[1])
                if b - a >= INSERT_MIN_H and k >= INSERT_MIN_K:
                    caja, modo = [SAFE_X[0], a, SAFE_X[1], b], "insert"; break
            if caja is None and sp.get("modo") == "insert":
                rojos.append(f"placa {n + 1} ({tipo}): pidió insert y no hay espacio ≥ {INSERT_MIN_H} px libre de cabeza/cuello/renglones")
        if caja is None:
            modo = "full"
            caja = caja_full(rs, t0, t1)
        k = min((caja[2] - caja[0]) / dis[0], (caja[3] - caja[1]) / dis[1])
        # fondo de la placa full: el del estilo (robles: claro con grilla; contador y karaoke sobre azul pleno, como
        # la ref) o el pedido; un insert no tiene fondo propio (la persona sigue en cuadro)
        fondo = sp.get("fondo") or est["fondo_tipo"].get(tipo) or est["tema"]["fondo_full"]
        p = {"id": f"p{n + 1}", "tipo": tipo, "modo": modo, "t0": round(t0, 3), "t1": round(t1, 3), "caja": [round(v) for v in caja],
             "diseno": dis, "ritmo": rit, "datos": d, "fondo": fondo if modo == "full" else "ninguno",
             "transicion": sp.get("transicion", "corte")}
        quieta = t1 - (t0 + listo) - rit["sale"]
        info = (f"placa {n + 1} {tipo:12} {modo:6} {t0:6.2f}-{t1:6.2f} s · {nl} letras · completa {t0 + listo:6.2f} s · "
                f"quieta {quieta:4.2f} s (pide {lect:4.2f}) · caja y {caja[1]:.0f}-{caja[3]:.0f} · escala {k:.2f} · fondo {p['fondo']}")
        p["_info"] = info
        if quieta + 1e-6 < lect: rojos.append(info + " → NO SE LEE")
        if out and out[-1]["t1"] > t0 - 0.1:
            rojos.append(f"placa {n + 1} pisa a la anterior ({out[-1]['t1']:.2f} > {t0:.2f}): acortar texto o mover")
        out.append(p)
    # frecuencia (29-09: ≤ 2 oportunidades DISTINTAS cada 8 s): el plan de presets ya la cumple; una placa suma una
    ops = [(tr["palabras"][0][1], tr["preset"]) for tr in meta if PT.catalogo(tr["preset"])["gdr"] >= 2 and tr["palabras"]]
    ops += [(p["t0"], "placa_" + p["tipo"]) for p in out]
    for p in out:
        izq = {n for (t, n) in ops if p["t0"] - 8 < t <= p["t0"]}; der = {n for (t, n) in ops if p["t0"] <= t < p["t0"] + 8}
        if max(len(izq), len(der)) > 2:
            avisos.append(f"{p['id']} ({p['tipo']}): {max(len(izq), len(der))} oportunidades distintas en 8 s "
                          f"({', '.join(sorted(izq if len(izq) >= len(der) else der))}) — el tope es 2 (29-09)")
    return out, rojos, avisos


# ───────────────────────── armado ─────────────────────────
def proxy(base, pub, fps):
    """copia de TRABAJO del video base para Remotion: GOP corto (15), sin B-frames, cuadros constantes, CRF 12 (casi sin
    pérdida; el entregable sale a CRF 18). 02-10: con av_nosubs tal cual (GOP largo, B-frames) Remotion cortaba
    intermitente con «Compositor error: No frame found at position …» o «delayRender … not cleared». Se rehace sólo si
    el base es más nuevo."""
    dst = pub / f"{base.stem}_remotion.mp4"
    if dst.exists() and dst.stat().st_mtime >= base.stat().st_mtime: return dst
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(base), "-an", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "12", "-g", "15", "-bf", "0", "-pix_fmt", "yuv420p", "-fps_mode", "cfr", "-r", f"{fps:.6f}",
                    str(dst)], check=True)
    return dst


def enlazar(src, dst):
    if dst.exists() and dst.stat().st_size == src.stat().st_size and dst.stat().st_mtime >= src.stat().st_mtime: return
    if dst.exists(): dst.unlink()
    try: os.link(src, dst)
    except OSError: shutil.copy2(src, dst)


def guardar_capa_sin_perdida(src, pub, v, base, props_p):
    """(08-10) deja la capa con alfa del render COMPLETO en `capa_guardada.mkv` (FFV1, SIN PÉRDIDA) + `capa_guardada.json`, para que
    `parche_ventana.py --capas video` componga una ventana sin volver a llamar a Remotion. FFV1 con el MISMO pix_fmt con que ffmpeg
    decodifica la capa original (ProRes → yuva444p12le; VP8 con `-c:v libvpx` → yuva420p): medido 08-10 `framemd5` de 969 cuadros
    IDÉNTICO en los dos casos; ProRes 60 MB → mkv 77 MB (+6 s) para 32 s. Tope `REMOTION_CAPA_MAX_MB` (400): si pasa, no se guarda."""
    import hashlib
    t_c = time.time()
    orig = "vp8" if src.suffix == ".webm" else "prores"
    dst = pub / "capa_guardada.mkv"
    for old in pub.glob("capa_guardada.*"): old.unlink(missing_ok=True)
    dec = DEC if src.suffix == ".webm" else []
    pf = subprocess.run(["ffprobe", "-v", "error", *dec, "-select_streams", "v:0", "-show_entries", "stream=pix_fmt", "-of", "csv=p=0", str(src)],
                        capture_output=True, text=True).stdout.strip() or ("yuva420p" if orig == "vp8" else "yuva444p12le")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", *dec, "-i", str(src), "-c:v", "ffv1", "-level", "3", "-g", "1", "-pix_fmt", pf, "-an", str(dst)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode or not dst.exists():
        print("   ⚠ no se pudo guardar la capa en FFV1 (" + (r.stderr or "")[-200:].strip() + "): el parche por ventana la re-renderizará")
        dst.unlink(missing_ok=True); src.unlink(missing_ok=True); return
    mb = dst.stat().st_size / 1e6
    if mb > float(os.environ.get("REMOTION_CAPA_MAX_MB", "400")):
        print(f"   ⚠ la capa guardada pesaría {mb:.0f} MB (> tope): no se guarda")
        dst.unlink(missing_ok=True); src.unlink(missing_ok=True); return
    (pub / "capa_guardada.json").write_text(json.dumps(
        {"ext": ".mkv", "formato_original": orig, "pix_fmt": pf, "codec": "ffv1",
         "cuadros": [0, int(round(v["dur"] * v["fps"])) - 1], "fps": v["fps"], "base": base.name,
         "props_sha": hashlib.sha256(props_p.read_bytes()).hexdigest(), "mb": round(mb, 1), "segundos_conversion": round(time.time() - t_c, 1)}),
        encoding="utf-8")
    src.unlink(missing_ok=True)
    print(f"   capa con alfa guardada → {dst} (FFV1 {pf}, {mb:.0f} MB, +{time.time() - t_c:.0f} s)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    ap.add_argument("--palabra", choices=["gdr1", "todos", "ninguno"], default="gdr1")
    ap.add_argument("--anim", choices=["ejemplo", "medida"], default="ejemplo",
                    help="base GDR 1 con la animación del ejemplo de Remotion (default) o todo con la medida de videomm")
    ap.add_argument("--estilo", choices=sorted(ESTILOS), help="estilo de texto (default: `estilo_texto` de la pieza o robles)")
    ap.add_argument("--solo-props", action="store_true")
    ap.add_argument("--robles", action="store_true",
                    help="(03-10) las órdenes del ejemplo SIN ugc-dinámico: subtítulo de lo dicho, chico/GRANDE/chico (también `\"estilo\": \"robles\"`)")
    ap.add_argument("--desde-s", type=float); ap.add_argument("--hasta-s", type=float)
    ap.add_argument("--solo-capa", action="store_true",
                    help="(07-10, parche por ventana) renderiza SÓLO la capa con alfa del tramo (`--desde-s/--hasta-s`) y "
                         "sale: imprime `CAPA <ruta> <cuadro0> <cuadro1>`; no compone ni escribe tramo_v.mp4")
    ap.add_argument("--guardar-capa", action="store_true",
                    help="(07-10) en un render COMPLETO deja la capa con alfa en `_remotion/capa_guardada.<ext>` (también "
                         "`\"guardar_capa\": true` en la pieza). Con ella `parche_ventana.py` re-compone una ventana SIN "
                         "re-renderizar Remotion cuando sólo cambió el video de abajo. (08-10: ya es el DEFAULT de todo render "
                         "completo; la capa se guarda en FFV1 sin pérdida, ~77 MB para 32 s)")
    ap.add_argument("--sin-guardar-capa", action="store_true",
                    help="(08-10) NO deja `capa_guardada.mkv` (también `\"guardar_capa\": false` en la pieza)")
    a, extra = ap.parse_known_args()
    T, P, E = rutas(a.tanda, a.pieza)
    pub = E / "_remotion"; pub.mkdir(exist_ok=True)
    ecfg = json.loads((T / "_edicion.json").read_text(encoding="utf-8")) if (T / "_edicion.json").exists() else {}
    pc = {**(ecfg.get("_default") or {}), **(ecfg.get(P.name) or {})}
    modo_robles = a.robles or pc.get("estilo") == "robles"
    t_ini = time.time()
    job = json.loads((E / "job.json").read_text(encoding="utf-8"))
    est = ESTILOS[a.estilo or pc.get("estilo_texto") or "robles"]
    PT.fijar_fuerza(job.get("silueta_fuerza")); halo = est.get("halo") or PT.sombra()
    cab = None

    if modo_robles:
        base = E / "av_nosubs.mp4"; v = ffprobe(base)
        rs, meta, cab = robles(T, P, E, job, pc, est, v["dur"])
    else:
        # 1 · subs.py sin quemar → master.ass + meta
        meta_p = pub / "presets_meta.json"
        env = {**os.environ, "PRESETS_META": str(meta_p), "SUBS_SIN_QUEMAR": "1", "PYTHONUTF8": "1"}
        r = subprocess.run([sys.executable, str(SKILL / "subs.py"), str(E / "job.json"), *extra], env=env,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print(r.stdout[-1500:], r.stderr[-1500:]); raise SystemExit("!! subs.py falló")
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        base = E / "av_nosubs_detras.mp4" if any(tr.get("detras") for tr in meta) else E / "av_nosubs.mp4"
        v = ffprobe(base)
        # 2 · props
        rs = renglones(meta, a.palabra, a.anim)
    estilar(rs, est)
    salidas(rs)
    specs = pc.get("placas")
    if not isinstance(specs, list) and not modo_robles:   # 03-10: sin placas declaradas → las de placas_auto
        fa = P / "_placas_auto.json"
        specs = json.loads(fa.read_text(encoding="utf-8")).get("placas", []) if fa.exists() else []
    specs = specs if isinstance(specs, list) else []
    if specs and cab is None:
        import ugc_dinamico as UD
        cab = UD.suavizar(UD.solo_hablante(UD.cabezas(E), UD.zonas_hablante(E)))
    pls, rojos, avisos = placas(specs, meta, rs, cab, v["dur"], est)
    sobre_placa(rs, pls, est)
    for r in rs:   # (03-10) insignia ✓/✕ a la izquierda de la GRANDE (tinta medida), del alto de su mayúscula
        if r.get("marca") and r.get("caja"):
            s_ = MARCA_K * r["cap_px"]; bx1 = r["caja"][0] - MARCA_GAP * r["cap_px"]; cy = r["base"] - r["cap_px"] / 2
            r["marca_caja"] = [round(bx1 - s_), round(cy - s_ / 2), round(bx1), round(cy + s_ / 2)]
            r["marca_color"] = est["tema"]["acento"] if r["marca"] == "ok" else est["tema"]["no"]
    if est.get("chico") and not pc.get("sombra"):   # la fuerza de la sombra, por pieza (contraste medido)
        h_, inf = escalera_sombra(rs, base, pls)
        if h_: halo = h_
        print("   " + inf)
    elif pc.get("sombra"): halo = {**halo, **pc["sombra"]}
    for r in rs:
        for k in [k for k in r if k.startswith("_")]: del r[k]
    fuentes = []
    for key, (fam, rel, *_r) in PT.FUENTES.items():
        enlazar(PT.BANCO / rel, pub / Path(rel).name); fuentes.append({"family": fam, "archivo": Path(rel).name})
    for fam, rel, w in est["fuentes"]:
        enlazar(PT.BANCO / rel, pub / Path(rel).name); fuentes.append({"family": fam, "archivo": Path(rel).name, "weight": w})
    for p in pls:
        img = p["datos"].get("imagen")
        if img:
            src = Path(img) if Path(img).is_absolute() else (T / img if (T / img).exists() else EDIC / img)
            if not src.exists(): rojos.append(f"{p['id']}: no existe la imagen {img}"); continue
            enlazar(src, pub / src.name); p["datos"]["imagen"] = src.name
    # 02-10: Remotion dibuja SÓLO la capa (texto + placas, con alfa) y ffmpeg la compone sobre el video: con el video
    # adentro (OffthreadVideo) Remotion cortaba intermitente («No frame found at position…» = su caché de cuadros sin
    # memoria: 2,1 GB libres de 15,2). Sólo una placa con fondo «video» (desenfoque, estilo videomm) necesita el video.
    completo = any(p["modo"] == "full" and p.get("fondo") == "video" for p in pls)
    vid = proxy(base, pub, v["fps"]) if completo else None
    props = {"video": vid.name if vid else "", "base": base.name, "fps": v["fps"], "width": v["w"], "height": v["h"], "duracion_s": v["dur"],
             "fuentes": fuentes, "halo": halo, "renglones": rs,
             "placas": [{k: x for k, x in p.items() if not k.startswith("_")} for p in pls],
             "tema": {**est["tema"], **(pc.get("tema") or {})}, "final_negro_s": pc.get("final_negro_s", est["final_negro_s"])}
    props_p = pub / "props.json"; props_p.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")

    npal = sum(1 for r in rs if r.get("palabras"))
    print(f"== ugc-dinámico REMOTION · {T.name}/{P.name} · {len(rs)} renglones ({npal} palabra por palabra) · "
          f"{len(pls)} placas · base {base.name} · {v['dur']:.2f} s @ {v['fps']:.3f}")
    for p in pls: print("   " + p["_info"])
    for x in avisos: print("   aviso: " + x)
    for x in rojos: print("   ROJO: " + x)
    if rojos: raise SystemExit("!! gate de placas en rojo: no se renderiza (corregir `placas` en _edicion.json)")
    if a.solo_props: print(f"   props → {props_p}"); return

    # 3 · ¿quedan eventos ASS que no son presets? (subtítulo normal fuera de tramos, title card)
    ass = (E / "master.ass").read_text(encoding="utf-8").splitlines()
    # (robles: master.ass ES el subtítulo que ya dibujó Remotion → no se quema nada encima)
    resto = [] if modo_robles else [l for l in ass if l.startswith("Dialogue:") and ",Preset," not in l]
    crf = 10 if resto else 18

    # 4 · render
    tramo = a.desde_s is not None or a.hasta_s is not None
    if completo:
        out_v = pub / ("tramo_v.mp4" if tramo else "remotion_v.mp4")
        formato = ["--codec=h264", f"--crf={crf}", "--pixel-format=yuv420p", "--jpeg-quality=95"]
    elif CAPA == "prores":   # capa con alfa: ProRes 4444 (rápido, pero ~1,5-2 GB por pieza de 90 s)
        out_v = pub / ("tramo_capa.mov" if tramo else "capa.mov")
        formato = ["--codec=prores", "--prores-profile=4444", "--pixel-format=yuva444p10le", "--image-format=png"]
    else:   # capa con alfa: WebM VP8 (default 02-10: el disco C: quedó en 1,7 GB libres y la ProRes no entró)
        out_v = pub / ("tramo_capa.webm" if tramo else "capa.webm")
        formato = ["--codec=vp8", "--pixel-format=yuva420p", "--image-format=png", "--crf=8"]
    cmd = ["node", str(REM / "node_modules" / "@remotion" / "cli" / "remotion-cli.js"), "render", "src/index.ts",
           "UgcDinamico", str(out_v), f"--props={props_p}", f"--public-dir={pub}", *formato, "--muted", "--log=error",
           # 02-10 (piloto R65/ad6): con la concurrencia por defecto (8 pestañas en 16 núcleos) el compositor no llegaba
           # a extraer los cuadros de av_nosubs (GOP largo) y cortaba a los 28 s de delayRender → más tiempo, menos pestañas
           f"--concurrency={CONCURRENCIA}", "--timeout=180000"]
    f0 = int(round((a.desde_s or 0) * v["fps"])); f1 = int(round((a.hasta_s or v["dur"]) * v["fps"])) - 1
    if tramo: cmd.append(f"--frames={f0}-{f1}")
    t_r = time.time()
    rr = subprocess.run(cmd, cwd=str(REM), capture_output=True, text=True, encoding="utf-8", errors="replace", shell=False)
    (pub / "render.log").write_text(rr.stdout + "\n" + rr.stderr, encoding="utf-8")
    if rr.returncode != 0:
        print(rr.stdout[-2000:], rr.stderr[-2000:]); raise SystemExit("!! Remotion falló (log: _remotion/render.log)")
    seg_r = time.time() - t_r

    # 4.bis · GATE sobre la CAPA (alfa = la tinta exacta): cada renglón donde Python lo ubicó (±8 px) y cada placa
    # presente. Rojo = no se compone ni se entrega (02-10: medir sobre el compuesto daba falsos rojos por el fondo)
    if not completo:
        vr = subprocess.run([sys.executable, str(EDIC / "scripts" / "remotion" / "verificar_render.py"), str(E),
                             "--capa", str(out_v), "--offset", f"{f0 / v['fps']:.4f}", "--n", "60"],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
        (pub / "verificar.log").write_text(vr.stdout + vr.stderr, encoding="utf-8")
        print("   gate capa: " + " · ".join(l.strip() for l in vr.stdout.splitlines()
                                            if l.startswith(("renglones", "contraste", "verde", "ROJO"))))
        if vr.returncode != 0:
            print(vr.stdout[-1500:]); raise SystemExit("!! el render no quedó donde lo ubicó el plan (log: _remotion/verificar.log)")

    if a.solo_capa:
        if completo: raise SystemExit("!! --solo-capa: esta pieza lleva una placa con fondo «video» (no hay capa con alfa sola)")
        print(f"CAPA {out_v} {f0} {f1}"); return

    # 5 · composición: base (con su audio, copiado) + capa (+ lo que quede del ASS) en UNA pasada de codificación
    sys.path.insert(0, str(SKILL)); from venc import venc
    fin = pub / "tramo_v.mp4" if tramo else E / "final.mp4"
    vf = []
    if resto:
        sin = pub / "resto.ass"
        sin.write_text("\n".join(l for l in ass if not (l.startswith("Dialogue:") and ",Preset," in l)), encoding="utf-8")
        assp = sin.as_posix().replace(":", "\\:"); fd = (E / "fonts").as_posix().replace(":", "\\:")
        vf = [f"subtitles='{assp}':fontsdir='{fd}'"]
    rec = ["-ss", f"{f0 / v['fps']:.6f}", "-t", f"{(f1 - f0 + 1) / v['fps']:.6f}"] if tramo else []
    if completo:
        cmd2 = ["ffmpeg", "-y", "-v", "error", "-i", str(out_v), *rec, "-i", str(base), "-map", "0:v:0", "-map", "1:a:0?"]
        cmd2 += (["-vf", ",".join(vf), *venc(job.get("crf", 18)), "-pix_fmt", "yuv420p"] if vf else ["-c:v", "copy"])
        cmd2 += ["-c:a", "copy", "-shortest", str(fin)]
    else:
        fc = "[0:v][1:v]overlay=0:0:format=auto:eof_action=pass" + ("," + ",".join(vf) if vf else "") + ",format=yuv420p[v]"
        dec = DEC if out_v.suffix == ".webm" else []
        cmd2 = ["ffmpeg", "-y", "-v", "error", *rec, "-i", str(base), *dec, "-i", str(out_v), "-filter_complex", fc,
                "-map", "[v]", "-map", "0:a:0?", *venc(job.get("crf", 18)), "-c:a", "copy", str(fin)]
    subprocess.run(cmd2, check=True)
    if resto: print(f"   + {len(resto)} eventos ASS que no son presets, quemados encima")
    if not completo and not tramo:
        # 07-10 la capa queda para el parche por ventana; 08-10 es el DEFAULT (se apaga con --sin-guardar-capa o "guardar_capa": false)
        if not a.sin_guardar_capa and pc.get("guardar_capa", True) is not False:
            guardar_capa_sin_perdida(out_v, pub, v, base, props_p)
        else:
            (pub / "capa_guardada.json").unlink(missing_ok=True)
            for old in pub.glob("capa_guardada.*"): old.unlink(missing_ok=True)
            out_v.unlink(missing_ok=True)
    if tramo:
        print(f"   tramo → {fin} · render {seg_r:.0f} s"); return
    d_out = ffprobe(fin)["dur"]
    print(f"   render Remotion {seg_r:.0f} s · total {time.time() - t_ini:.0f} s · duración {d_out:.2f} s "
          f"(av {v['dur']:.2f}) → {fin}")
    if abs(d_out - v["dur"]) > 0.1: raise SystemExit("!! la duración cambió: revisar el render")

    # 6 · SONIDO de las placas (la ref: whoosh al entrar, pop en los elementos, clics del contador) + los pops de
    # presets con "sfx": true que dejó subs.py → sfx_presets.py (por tipo, sutiles bajo la voz, re-mux del audio)
    if est.get("sfx") and pls and not pc.get("sin_sfx"):
        sf = E / "presets_sfx.json"
        d = json.loads(sf.read_text(encoding="utf-8")) if sf.exists() else {"sfx": []}
        d["sfx"] = [x for x in d.get("sfx", []) if x.get("preset") != "placa"] + sfx_placas(pls) \
            + [{"t": r["t0"], "tipo": "pop", "texto": r["texto"], "preset": "placa", "rol": "marca"} for r in rs if r.get("marca")]
        sf.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        rs_ = subprocess.run([sys.executable, str(EDIC / "scripts" / "presets" / "sfx_presets.py"), str(E)],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        if rs_.returncode != 0: print(rs_.stdout[-1200:], rs_.stderr[-1200:]); raise SystemExit("!! sfx_presets.py falló")
        print("   " + next((l for l in rs_.stdout.splitlines() if l.startswith("SFX de presets")), "SFX mezclados"))


if __name__ == "__main__":
    main()
