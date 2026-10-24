# -*- coding: utf-8 -*-
"""Arma el `edit/job.json` de un a-roll desde cero, mapeando los clips POR DIÁLOGO.

    python armar_job.py <carpeta del CREATIVO: …/VIE7/ad3> <guion.md> <N> \n           [--estilo montserrat2|poppins|montserrat|inter] [--karaoke] [--mv N (sin él: job SIN mv; 22-10 T6)] [--sub-tamano grande|chico] [--music X.WAV]

`montserrat2` (28-08) es Montserrat Bold en minúscula, sin contorno ni sombra, con el tracking
apretado a **−12 %** del cuerpo. Si Leandro pide «un poco más separado», va **−8 %**: se agrega
`"tracking_pct": -8` al job (el campo suelto pisa al preset del estilo).

⛔ `transitions` sale **`false` SIEMPRE** desde 2026-08-23: las dos únicas transiciones son la
rápida de LUZ (`fx_pass --every 1`, después de subs) y el WHIP ESPEJO (`whip_espejo.py`, antes de
subs), y las dos se aplican DESPUÉS del build. `--sin-transiciones` quedó sin efecto.

⚠ El primer argumento es la carpeta del CREATIVO (`…/VIE7/ad3`), NO la raíz del
proyecto: los transcripts se buscan en `<esa carpeta>/edit/transcripts`. Pasarle la
raíz devuelve «faltan transcripts» y parece que faltara transcribir.

El orden del spine **nunca** sale del nombre de archivo: el motor numera mal y los nombres mienten
(`Woman_speaking_about_hearing` era el bloque DOS). Cada clip se compara contra el texto de cada
bloque del guión y se asigna por mejor par global — el mismo criterio de `qa_clips_generados.py`.

Escribe el job con el orden correcto, el diccionario de correcciones de Whisper del estudio y los
parámetros de subtítulo. El b-roll se agrega después.
"""
import json, re, sys, unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# Los valores con MAYÚSCULA propia (L-Teanina, B12) van así a propósito: subs.py solo aplica
# `capitalize()` a lo que está en `proper`, y `capitalize()` dejaría «L-teanina». Un valor ya
# bien escrito pasa intacto.
# ⚠ `"mientras": "mentra"` SOLO sirve en piezas que nombran la marca: en R34-c7 convirtió
# «mientras tapás un ruido» en «Mentra tapás». Sacarlo del job cuando la pieza no la nombra.
FIXW = {"jingo": "ginkgo", "jinggo": "ginkgo", "gingo": "ginkgo", "shingo": "ginkgo",
        "djingo": "ginkgo", "xingo": "ginkgo", "chingo": "ginkgo",   # R39-c8: el mismo clip lo dijo «jingo» y «xingo»
        "gingoviloba": "Ginkgo Biloba", "ginkgoviloba": "Ginkgo Biloba",
        "mentral": "mentra", "apps": "labs", "mientras": "mentra", "laps": "labs",
        "esperidina": "hesperidina",
        # ⛔ FUERA «riesgo»→«riego» (2026-08-14): desde el 13-08 la palabra «riego» está PROHIBIDA
        # (va «sangre»), así que este fix hacía lo contrario de lo que hay que hacer — metía la
        # palabra vetada en el cartel. Si un clip la dice, el problema es el clip, no el subtítulo.
        "eletianina": "L-Teanina", "eleteanina": "L-Teanina", "etanina": "L-Teanina",
        "-tanina": "L-Teanina", "-teanina": "L-Teanina", "-tianina": "L-Teanina",
        "-labs": "Labs", "-lab": "Labs",   # R40: Whisper parte «Mentra Labs» en «MENTRA» + «-LABS»
        "tanina": "L-Teanina", "l": "",   # Whisper parte «L-Teanina» en «L» + «-Tanina»
        "fosfatidinserina": "Fosfatidilserina", "fosfatidilserina": "Fosfatidilserina",
        "fosfatidilcerina": "Fosfatidilserina", "fosfatidilserina,": "Fosfatidilserina",
        "caula": "causa",                                  # R40-c1: «acompaña la caula en lugar de»
        "b12": "B12", "b6": "B6", "b9": "B9", "d3": "D3", "zinc": "Zinc",
        # FÓRMULA NUEVA (2026-08-12): Melisa · Ginkgo biloba · Selenio · B6 · B12 · B9 · D3.
        # Los viejos (L-Teanina, Hesperidina, Fosfatidilserina, Zinc) quedan en el dict porque
        # el material ya generado los dice; el copy nuevo no los nombra más.
        "melisa": "Melisa", "melissa": "Melisa", "selenio": "Selenio", "selenium": "Selenio",
        # ⛔ Sin «EGb 761»: el activo es «Ginkgo biloba» a secas (2026-08-12), así que
        # ningún clip lo va a decir y las correcciones de ese código sobran.
        # El voseo del CTA: Whisper lo peninsulariza. «Tenéis el link» quedó quemado en R40-c2
        # y es lo primero que delata que el subtítulo no lo escribió un argentino.
        "tenéis": "tenés", "teneis": "tenés", "tenés": "tenés",
        "podéis": "podés", "queréis": "querés", "sabéis": "sabés", "vais": "vas",
        # …y el voseo SIN tilde, que es como Whisper lo escribe cuando sí oye la forma correcta.
        # ⚠ `notas` es también un sustantivo real: en este corpus siempre es el verbo, pero si una
        # pieza llegara a hablar de notas musicales hay que sacarlo de ESE job.
        "notas": "notás", "recomendas": "recomendás", "escuchas": "escuchás",
        "necesitas": "necesitás", "sentis": "sentís", "vivis": "vivís"}
# ⛔ LOS FIX DE LA MARCA SÓLO VAN SI LA PIEZA LA NOMBRA (2026-08-14, automatizado).
# `"mientras": "mentra"` convirtió «mientras tapás un ruido» en «Mentra tapás» en R34-c7, y el
# recaudo estaba escrito pero era MANUAL: había que acordarse de sacarlo del job. Un recaudo que
# depende de la memoria no es un recaudo. Ahora se decide solo: si ningún bloque del creativo
# dice «mentra», los fix que existen únicamente para escribir bien la marca se caen del dict.
# Es el mismo criterio que el de los activos viejos: un reemplazo que no puede acertar sólo
# puede errar [[fix-dict-sale-del-guion]].
SOLO_MARCA = ("mientras", "mentral", "apps", "laps", "-labs", "-lab")


def _fix_base(texto_guion):
    if re.search(r"mentra", texto_guion, re.I):
        fix = dict(FIXW)
    else:
        fuera = {k: v for k, v in FIXW.items() if k in SOLO_MARCA}
        if fuera:
            print("  (la pieza NO nombra la marca: fuera del fix " +
                  ", ".join(f"{k}→{v}" for k, v in fuera.items()) + ")")
        fix = {k: v for k, v in FIXW.items() if k not in SOLO_MARCA}
    # ⛔ Un fix nunca reemplaza una palabra que el GUIÓN dice (29-09, FOUNDER ad8: el guión dice
    # «pastillas, apps» y `"apps": "labs"` quemó «Labs y todavía seguís igual»). Sólo los que
    # cambian la palabra (no los de mayúscula/tilde: «b12»→«B12», «notas»→«notás» se quedan).
    dice = set(norm(texto_guion).split())
    pisa = {k: v for k, v in fix.items()
            if len(k) >= 3 and not k.startswith("-") and k in dice and norm(k) != norm(v)}
    # (24-10, H63 ad5 quemó «escuchás» con el guión en neutro «escuchas»: TEXTO DEL CLIENTE) el de tilde también cae
    # si el guión escribe la forma SIN tilde y nunca la con tilde; `subs_vs_guion` no lo ve (compara sin tildes).
    crudo = set(re.findall(r"[a-záéíóúüñ]+", texto_guion.lower()))
    pisa.update({k: v for k, v in fix.items() if k in crudo and v.lower() not in crudo and norm(k) == norm(v)})
    if pisa:
        print("  (el guión DICE estas palabras: fuera del fix " +
              ", ".join(f"{k}→{v}" for k, v in pisa.items()) + ")")
    return {k: v for k, v in fix.items() if k not in pisa}


PROPER = ["ginkgo", "biloba", "hesperidina", "mentra", "labs", "teanina"]
# ⚠ 2026-08-18: CONCEPTS capitaliza la palabra SIEMPRE, también a mitad de oración — así que sólo
# entra lo que es NOMBRE (una patología, un activo, un término técnico), nunca la palabra común
# del síntoma. «Escuchás un Zumbido y no se lo contás» se lee como error de tipeo, no como
# destaque; y el destaque ya lo hace el karaoke. Salieron «pitido» y «zumbido» (R45-c5/c9).
CONCEPTS = ["microcirculación", "tinnitus"]   # sin «riego» — prohibida 13-08


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"\b(vo|a|r|e|s)\s*:", " ", s)
    s = re.sub(r"[^\w ]", " ", s)
    return " ".join(w for w in s.split() if w and w != "corte")


def bloques(md, n):
    ini = md.index("# PARTE 1")
    fin = md.index("# PARTE 2") if "# PARTE 2" in md else len(md)
    for sec in re.split(r"^## ", md[ini:fin], flags=re.M)[1:]:
        m = re.match(r"(\d+)", sec)
        if m and int(m.group(1)) == n:
            return re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M)
    return []



# ---- EL GUIÓN ES LA VERDAD, EL TRANSCRIPT ES LA GUÍA -----------------------------------------
# Leandro, 2026-08-13: *«Whisper no es perfecto pero te da una idea/guía para seguir el guión,
# puede llegar a interpretar palabras similares»*.
#
# Los carteles salen del transcript, así que cada homófono que Whisper elige mal se imprime en
# pantalla: «no hay» por «no ahí», «mentholabs» por «Mentra Labs», «Gasten» por «Gasté en»,
# «las va pagando» por «apagando», «fíjate» por «fijate». Veníamos descubriéndolos de a uno
# LEYENDO los carteles del render — o sea, después de renderizar y sólo si a alguien se le
# ocurría mirar.
#
# Pero el bloque del guión dice exactamente lo que el clip tenía que decir. Alineando las dos
# secuencias palabra por palabra, cada diferencia que SUENA IGUAL es un error de Whisper y el
# reemplazo correcto es la palabra del guión. Eso se puede sacar solo.
#
# La similitud es fonética rioplatense: h muda · b=v · y=ll · s=z=c(e,i) · sin tildes · sin
# puntuación. Con eso «hay»≈«ahí», «pagando»≈«apagando», «probas»≈«probás», «gasten»≈«gasté en».
# Lo que NO suena parecido queda afuera: si el clip dice otra cosa, es DRIFT y lo reporta el QA,
# no se tapa con el fix dict.
def _fon(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = re.sub(r"[^a-zñ ]", "", w)
    for a, b in (("h", ""), ("v", "b"), ("ll", "y"), ("z", "s"), ("ce", "se"), ("ci", "si"),
                 ("qu", "k"), ("c", "k"), ("gui", "gi"), ("gue", "ge")):
        w = w.replace(a, b)
    return w.replace("y", "i")          # «hay»→«ai» = «ahí»→«ai»


def homofonos(dicho, guion):
    """{palabra del transcript: palabra del guión} para las que suenan igual y se escriben distinto."""
    d = [x for x in re.findall(r"[\wáéíóúñ]+", dicho, re.I) if x]
    g = [x for x in re.findall(r"[\wáéíóúñ]+", guion, re.I) if x]
    out = {}
    for op, i1, i2, j1, j2 in SequenceMatcher(None, [_fon(x) for x in d],
                                              [_fon(x) for x in g]).get_opcodes():
        # ⚠ «equal» TAMBIÉN cuenta, y es el caso más común. Si las dos palabras suenan IDÉNTICO
        # —«hay»/«ahí», «formula»/«fórmula», «probas»/«probás»— el alineador fonético las da por
        # iguales y nunca llegan a «replace». Mirando sólo los reemplazos se escapaba justo la
        # clase de error más frecuente: la tilde y la h.
        if op == "delete" or op == "insert" or (i2 - i1) != (j2 - j1):
            continue
        for a, b in zip(d[i1:i2], g[j1:j2]):
            # ⚠ MÍNIMO 4 LETRAS (2026-08-14, R42-c3): en palabras cortas el .8 se cumple solo —
            # «de»/«del» da exactamente 0,8— y el fix dict sale con `"de": "del"`, que reemplaza
            # TODOS los «de» del creativo. El fix es por token exacto, así que una palabra
            # función envenena el video entero. De 4 letras para arriba el .8 ya exige que
            # suenen igual de verdad («mira»/«Mirá», «probas»/«probás»), que es para lo que existe.
            if min(len(a), len(b)) < 4:
                continue
            # ⚠ Y EL UMBRAL SUBE DE .8 A .9 (2026-08-14, R42-c5). El .8 no separaba el homófono
            # del PARAFRASEO: el clip decía «bien explicada» donde el guión dice «viene
            # explicada» —que no suenan igual, sobra una sílaba— y salía `"bien": "viene"`, o sea
            # todos los «bien» del creativo convertidos en «viene». Los homófonos de verdad dan
            # 1,0 (hay/ahí, probás/probas, mira/Mirá) y el peor legítimo es «gingo»/«ginkgo» con
            # 0,909: en .9 entran todos ésos y queda afuera la sílaba de más, que es DRIFT — y el
            # drift no se tapa con el subtítulo, se reporta.
            if a.lower() != b.lower() and SequenceMatcher(None, _fon(a), _fon(b)).ratio() >= .9:
                out[a.lower()] = b
    return out


def main(proj, guion, n, karaoke, mv, music, sin_trans=False, estilo="montserrat2"):
    # 22-10 noche (Leandro, REGLA DURA): palabra por encuadre = SÓLO GRANDE; se frena acá antes de armar el job (subs.py también da ROJO).
    if estilo in ("palabra", "single", "1palabra") and "--sub-tamano" in sys.argv \
            and sys.argv[sys.argv.index("--sub-tamano") + 1].lower() == "chico":
        sys.exit("ROJO --sub-tamano chico con estilo palabra: palabra por encuadre va SÓLO en GRANDE (reglas/SUBS-CARTELES-OVERLAYS.md)")
    P = Path(proj)
    tdir = P / "edit" / "transcripts"
    tjs = sorted(tdir.glob("*.json"))
    bls = bloques(Path(guion).read_text(encoding="utf-8"), n)
    if not tjs or not bls:
        print("faltan transcripts o no encuentro el creativo en el guión"); return 1

    def dicho(p):
        j = json.loads(p.read_text(encoding="utf-8"))
        ws = j.get("words") or []
        return norm(" ".join(w.get("text", "") for w in ws) if ws else j.get("text", ""))

    filas = [(p.stem, dicho(p)) for p in tjs]
    crudo = {p.stem: (json.loads(p.read_text(encoding='utf-8')).get('text') or '')
             for p in tjs}
    # UN CLIP REGENERADO GANA POR NOMBRE, NO POR SCORE (2026-08-13). El reemplazo dice el MISMO
    # diálogo que el clip al que viene a corregir, así que el mapeo los empata… o peor: el nuevo
    # puede transcribirse un poco distinto y perder. Pasó en R41-c7 — el `[POR QUÉ]` regenerado,
    # el único con las flechas bien dibujadas, salió 0.928 contra 0.961 del viejo porque Whisper
    # le oyó «no hay» donde el otro decía «no ahí». Falla en silencio: el spine queda armado con
    # el clip defectuoso y nadie lo nota hasta ver el video.
    # Convención: si el nombre del archivo trae NUEVO / REGENERADO / v2 / BIS, ese clip tiene
    # prioridad absoluta sobre cualquier otro que compita por el mismo bloque.
    MARCA = re.compile(r"(nuevo|regenerad|\bv2\b|\bbis\b|corregid)", re.I)
    prio = {st: (1 if MARCA.search(st) else 0) for st, _ in filas}
    if any(prio.values()):
        print("  (clips marcados como regenerados, tienen prioridad: " +
              ", ".join(st[:38] for st, v in prio.items() if v) + ")")
    pares = sorted(((prio[st], SequenceMatcher(None, t, norm(b)).ratio(), i, j)
                    for i, (st, t) in enumerate(filas)
                    for j, (_, b) in enumerate(bls)), reverse=True)
    pares = [(s, i, j) for _p, s, i, j in pares]
    asig, uc, ub = {}, set(), set()
    for s, i, j in pares:
        if i in uc or j in ub:
            continue
        asig[j] = (filas[i][0], s); uc.add(i); ub.add(j)

    takes, fix_auto = [], {}
    for j in sorted(asig):
        stem, s = asig[j]
        # EL BLOQUE VIAJA CON EL TAKE. `build.py` lo usa para acotar el recorte por la ÚLTIMA
        # PALABRA DEL GUIÓN: si el motor siguió hablando antes del ancla, el ad-lib se corta;
        # si Whisper se comió la cola, se sabe que el transcript miente y manda el VAD.
        # `seccion` = la etiqueta del bloque (`[DOLOR]`, `[PRUEBA SOCIAL + OFERTA]`): `build.py` la
        # usa para el HUECO de la costura — cambio de sección del arco = punto y aparte (27-09).
        takes.append({"m": stem, "g": bls[j][1], "seccion": bls[j][0]})
        # el bloque del guión dice lo que el clip TENÍA que decir: cada diferencia que suena
        # igual es un error de Whisper, y el reemplazo correcto es la palabra del guión
        fix_auto.update(homofonos(crudo[stem], bls[j][1]))
        print(f"  {bls[j][0]:<16} <- {stem[:46]:48} {s:.2f}")
    sobran = [filas[i][0] for i in range(len(filas)) if i not in uc]
    if sobran:
        print("  ~ clips sin bloque (quedan afuera):", ", ".join(x[:44] for x in sobran))

    # ⛔ MÚSICA: el pool es `MUSIC/monton/` y va UNA CANCIÓN POR VIDEO, sin repetir dentro de la
    # tanda (Leandro, 2026-09-22). Y el nivel es **relativo a la voz**: con la voz en −14 LUFS,
    # −32 la deja 18 LU abajo. El −45 que había acá venía de una tabla «por canción afinada a
    # oído» y dejaba la música **31 LU por debajo de la voz: inaudible**
    # ([[umbral-lufs-voz-y-musica]]).
    job = {"type": "aroll", "root": str(P), "clips_dir": ".", "music": music, "music_lufs": -32,
           # ⛔ el banco con las carpetas por contenido es `Downloads/BANCO CLIPS MENTRA LABS` (el ledger
           # sigue en `EdicionClaude/MENTRALABS B-ROLL/_LEDGER.json`). El default viejo obligó a
           # corregirlo a mano en R66-c4, R66-c5 y R67-c2 (27-09).
           "broll_dir": r"C:\Users\user\Downloads\BANCO CLIPS MENTRA LABS",
           "takes": takes, "broll": {}, "inserts": {},
           # ⛔ SIN xfade — SIEMPRE (Leandro, 2026-08-23: *«que únicamente se utilicen: transición
           # rápida de luz y whip espejo»*). Las uniones de take van a CORTE SECO y la textura del
           # corte la pone la capa FX: `fx_pass --every 1` (luz rápida 1,8× en cada corte) y, donde
           # la pieza lo pida, `whip_espejo.py`. El slideleft/slideright de R36-R47 queda retirado.
           # Efecto lateral bueno: sin xfade desaparecen el truncado silencioso
           # [[xfade-un-frame-trunca]] y el choque con los inserts [[build-inserts-sin-transiciones]],
           # y los tiempos del timeline dejan de correrse (SHIFT = 0).
           # `--sin-transiciones` quedó sin efecto: ya es el único comportamiento.
           "transitions": False,
           "trans_dur": 0.15,
           # 22-10 (T6): SIN `--mv` el job NO lleva `mv` (subs.py da ROJO si ningún mv_zonas/mv_hook cubre el tramo: ya no hay y≈1450 inventada).
           # `--sub-tamano grande|chico` (85/63 px de «l») va en lugar de `sub` 134 (con `sub` explícito subs.py ignora `sub_tamano`).
           **({"sub": 134} if "--sub-tamano" not in sys.argv else {"sub_tamano": sys.argv[sys.argv.index("--sub-tamano") + 1]}),
           "subw": 1400, "maxw": 3, "subcap": 13, **({"mv": mv} if mv is not None else {}),
           # ⛔ EL ESTILO DE SUBTÍTULO SE PIDE POR NOMBRE (2026-08-23): "u7" (el actual: Poppins +
           # silueta) · "montserrat" (borde fino, sin sombra, karaoke amarillo) · "inter" (blanco
           # pelado). El preset fija fuente, contorno, sombra y karaoke de una — antes eran cinco
           # campos sueltos y cualquier mezcla era posible. `--estilo` lo elige; `--karaoke` sigue
           # valiendo y PISA al preset (el u7 lo lleva en ~1/3 del lote).
           "estilo": estilo,
           **({"karaoke": True, "karaoke_color": "&H00FFFF"} if karaoke else {}),
           "proper": PROPER, "concepts": CONCEPTS,
           "fix": {**_fix_base(" ".join(g for _, g in bls)), **fix_auto}}
    if fix_auto:
        print(f"  fix automático (homófonos guión↔transcript): " +
              ", ".join(f"{a}→{b}" for a, b in list(fix_auto.items())[:8]))
    out = P / "edit" / "job.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"-> {out}  ({len(takes)} takes, mv {mv}, estilo {estilo}"
          + (" + karaoke" if karaoke else "") + ")")

    # --- guarda de ORDINALES (R36-c6, 2026-08-07): si los clips DICEN «la primera / la segunda…»,
    # el orden del spine lo mandan los ordinales hablados, no el matcheo de texto. En el c6 los
    # clips venían con los ítems cruzados contra el guión y el mapeo por diálogo los hubiera hecho
    # sonar «la segunda… la primera…». Acá solo se AVISA: el arreglo es dar vuelta los takes.
    ORD = {"primera": 1, "primero": 1, "segunda": 2, "segundo": 2, "tercera": 3, "tercero": 3,
           "cuarta": 4, "cuarto": 4, "quinta": 5, "quinto": 5}
    dichos = []
    for t in takes:
        try:
            txt = json.loads((P / "edit" / "transcripts" / (t["m"] + ".json"))
                             .read_text(encoding="utf-8"))["text"].lower()
        except Exception:
            continue
        m = re.search(r"\bla?s? (primer[ao]|segund[ao]|tercer[ao]|cuart[ao]|quint[ao])\b", txt[:40])
        dichos.append(ORD[m.group(1)] if m else None)
    orden = [d for d in dichos if d is not None]
    if orden != sorted(orden):
        print(f"!! ORDINALES HABLADOS FUERA DE ORDEN: {dichos} — el spine sigue lo que DICEN los "
              f"clips; dar vuelta los takes en el job antes de armar.")
    return 0


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) < 3:
        print(__doc__); sys.exit(2)
    g = lambda f, d: (sys.argv[sys.argv.index(f) + 1] if f in sys.argv else d)
    sys.exit(main(a[0], a[1], int(a[2]), "--karaoke" in sys.argv,
                  (int(g("--mv", 0)) or None), g("--music", "monton/Corporate Inspirational.WAV"),
                  "--sin-transiciones" in sys.argv, g("--estilo", "montserrat2")))
