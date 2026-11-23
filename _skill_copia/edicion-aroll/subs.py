"""ugc-aroll-ad subs — burns u7-style subtitles onto av_nosubs.mp4 -> final.mp4.
Reads <edit>/job.json (sub/mv/maxw/subcap/proper/concepts/fix) and <edit>/timeline.json (words).
Style: Poppins Bold, white + black outline, sentence-case, digits for numbers, list markers "1)",
one uniform font size per video. Usage: python subs.py edit/job.json

Estilos «4»/«5» = KARAOKE-BOLD (caja de color detrás de la palabra activa). Reformado 2026-09-25
con la mini-animación de pop (la caja crece, no aparece de golpe) — ver la nota junto a KCAJA_PAD.
"""
import json, math, subprocess, sys
from pathlib import Path
from PIL import ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
from venc import venc   # ⛔ 28-09: NVENC si hay GPU (CQ=CRF+4), si no libx264

JOB=Path(sys.argv[1]) if len(sys.argv)>1 else Path("edit/job.json")
J=json.load(open(JOB,encoding="utf-8")); EDIT=JOB.resolve().parent
tl=json.load(open(EDIT/"timeline.json",encoding="utf-8"))
words=tl["words"]; OUT_END=tl["out_end"]
# ⛔ FIX POR SECUENCIA — UNIR palabras que Whisper partió (2026-09-27, gate `subs_vs_guion.py`).
# El `fix` es token→texto: PARTE una palabra pegada («provémentra» → «probé mentra») pero no puede
# UNIR dos tokens en uno («pro bémentra» → «probé mentra»), ni corregir una palabra sólo en su
# contexto. `fix_seq` en el job: {"tok1 tok2 …": "reemplazo"}, con cada token como lo arma el `fix`
# (minúscula, sin puntuación, CON tildes). Los N tokens consecutivos se funden en UNA palabra del
# timeline (s del primero, e del último, take del primero) y conservan la puntuación de los bordes,
# así el cierre de oración y el chunker siguen viendo el punto. Va en el JOB, no en el timeline:
# el build reescribe el timeline y se llevaría el parche [[parches-viven-en-el-job]].
_FSEQ={tuple(k.lower().split()):v for k,v in (J.get("fix_seq") or {}).items() if k.split()}
if _FSEQ:
    _k=lambda t:t.strip().lower().strip('.,¿?¡!:;"“”')
    _nw=[]; _i=0; _n_seq=0
    while _i<len(words):
        _hit=None
        for _seq,_rep in sorted(_FSEQ.items(),key=lambda kv:-len(kv[0])):
            _L=len(_seq)
            if _i+_L<=len(words) and tuple(_k(w["text"]) for w in words[_i:_i+_L])==_seq \
               and len({w.get("take",0) for w in words[_i:_i+_L]})==1:
                _hit=(_L,_rep); break
        if _hit:
            _L,_rep=_hit; _a,_b=words[_i],words[_i+_L-1]
            _pre="¿" if _a["text"].strip().startswith("¿") else ""
            _raw=_b["text"].strip(); _suf=_raw[len(_raw.rstrip('.,?!:;"”…')):]
            _nw.append({**_a,"text":_pre+_rep+_suf,"e":_b["e"]}); _i+=_L; _n_seq+=1
        else:
            _nw.append(words[_i]); _i+=1
    words=_nw; tl["words"]=words
    print(f"fix_seq: {_n_seq} secuencia(s) fundida(s)")
# ⛔ NÚMEROS DE VARIAS PALABRAS → UNA palabra en cifra (14-11, revisión real H70–H75). La tabla NUM convertía palabra por
# palabra: «treinta y cuatro» salía «30 y 4», «cinco mil» «5 mil», y el «77» + «.990» que escribe Whisper se quemaba
# «77 990 pesos» (H73-LEAN ad4). La regla vive en `numeros_es.py` (la misma que usan los controles `subs_vs_guion`,
# `qa_subs_guion`, `qa_clips_generados` y el buscador de presets). Se funde COMO `fix_seq` (copiado de arriba): s del
# primero, e del último, take del primero; «¿» y la puntuación final quedan. Nunca cruza takes ni una corrida colapsada
# por un `removed` (palabras de duración cero en el mismo instante: el audio no las dice).
import numeros_es as _NUMES
_nw,_n_num=_NUMES.fundir_palabras(words)   # = ugc_dinamico.cargar (los desde/hasta de los presets se buscan acá)
if _n_num:
    words=_nw; tl["words"]=words
    print(f"números: {_n_num} en cifra ({', '.join(w['text'] for w in words if any(c.isdigit() for c in w['text']))[:120]})")
# ⛔ PALABRA DE DURACIÓN CERO (18-11, HERRAMIENTA «sin rojo»; H77 ad4/ad1 «Mmm,» 44,875–44,875): sola salía en un cartel de
# 0,00 s (subs_vs_guion INVISIBLE + EXTRA) y el editor la pegaba a mano con `fix_seq`. Se funde con su vecina del mismo take
# (`presets_texto.fundir_ceros`, junto a `cortada`: una corrida ≥ 3 de un `removed` no se toca). Sin palabras de duración
# cero no se importa nada y master.ass queda igual. Test: EdicionClaude/scripts/verificar/test_sin_rojo_1811.py subs.
# 19-11 (H77 ad3 «a todos lados. lados»): también DESCARTA el pedacito < 40 ms que un corte dejó al lado de su gemela
# dicha (timelines de antes de build.resto_del_corte) → la guarda mira < 40 ms. Test: test_sin_rojo_1811.py resto.
if any(w["e"]-w["s"]<0.040 for w in words):
    sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\presets")
    import presets_texto as _PT0
    _nw,_n0=_PT0.fundir_ceros(words)
    if _n0:
        words=_nw; tl["words"]=words
        print(f"duración cero / resto de corte: {_n0} palabra(s) fundida(s) con su vecina o descartada(s)")
# ⚠ 2026-08-20: la fuente estaba FIJA en Poppins en cuatro lugares (el Style del ASS, la
# auto-provisión de EDIT/fonts y las dos mediciones de PIL). Pedir otra obligaba a parchear el
# script, así que ahora sale del job (`"font": "Montserrat"`). El default no cambia.
# El TTF se resuelve en el banco del estudio: fonts/<Familia>/<Familia>-Bold.ttf, y si esa
# familia sólo trae variable, fonts/<Familia>/static/<Familia>-Bold.ttf.
# ⛔ LOS CUATRO ESTILOS DE SUBTÍTULO DE LA CASA (Leandro, 2026-08-23; reordenado el 28-08).
# ⭐ EL ESTÁNDAR es `montserrat2`. `poppins` (el ex `u7`) queda como el alternativo.
# Se piden por NOMBRE (`"estilo": "montserrat2" | "poppins" | "montserrat" | "inter"`) y quedan
# fijados fuente, contorno, sombra, karaoke y TRACKING de una — antes había que acertarle a cinco
# campos sueltos y cualquier combinación era posible, así que "el estilo" no existía como objeto:
# existía como costumbre.
# Un campo suelto del job SIGUE pisando al preset (para el ajuste puntual: `mv`, `sub`, etc.).
ESTILOS={
 # POPPINS — Poppins Bold + SILUETA: tres capas de sombra negra difusa que abrazan cada letra,
 # y el texto SIN contorno (la forma la da la sombra). Karaoke a criterio de la pieza.
 # ⚠ Se llamaba `u7` hasta el 2026-08-28; el nombre viejo sigue funcionando (ver ALIAS).
 "poppins":   {"font":"Poppins",    "sub_bord":4, "sub_shadow":2, "shadow_style":"silueta"},
 # MONTSERRAT — sin sombra y sin capas de contraste, contorno FINO (2 = la mitad del estándar),
 # karaoke amarillo puro. Es el estilo limpio que ya se había probado a mano en KILO.
 # ⛔ y va SIEMPRE EN MAYÚSCULAS (Leandro, 2026-08-23) — es parte del estilo, no una opción suelta.
 "montserrat":{"font":"Montserrat", "sub_bord":2, "sub_shadow":0, "shadow_style":"off",
               "karaoke":True, "karaoke_color":"&H00FFFF", "mayus":True},
 # INTER — blanco pelado: sin sombra, sin contraste, SIN contorno y SIN karaoke.
 # ⚠ Es el único sin ninguna defensa de legibilidad: sobre un fondo claro el blanco se pierde.
 # Va en piezas de fondo oscuro o parejo, y se mira por frame antes de entregar.
 # ⛔ (22-11, Leandro) INTERLETRADO −74/1000 del em = `tracking_pct` −7,4 como ESTÁNDAR (PISA el «sin tracking» de antes):
 # es la letra del reel instagram.com/reels/Df_DgQvgHOd (SF Pro Display Bold muy apretada; Inter Bold a −74 iguala su ancho).
 # reglas/SUBS-CARTELES-OVERLAYS.md § INTER = INTERLETRADO −74. El `\fsp` se pasa a px con el em de INTER (`_fsp_ass`).
 "inter":     {"font":"Inter",      "sub_bord":0, "sub_shadow":0, "shadow_style":"off",
               "karaoke":False, "tracking_pct":-7.4},
 # ─── LOS TRES ESTILOS DE KARAOKE, numerados (Leandro, 2026-08-30) ────────────────────────────
 # Se piden por número (`"estilo": "1"`) y son los tres que se alternan dentro de una tanda. Los
 # tres LLEVAN KARAOKE: lo que cambia es la fuente y el color de la palabra activa.
 #   1 · POPPINS + karaoke AMARILLO   — la silueta de poppins, palabra activa amarillo puro
 #   2 · POPPINS + karaoke NARANJA    — igual, con la activa en naranja
 #   3 · MONTSERRAT + karaoke AMARILLO — MAYÚSCULAS y contorno fino (= el preset `montserrat`)
 # ⚠ El amarillo es PURO `&H00FFFF`, nunca el crema `&HA0E9FF`: el pastel se lava contra la piel
 # y la ropa clara y deja de marcar la palabra.
 # ⚠ El color va en BGR (formato ASS), no en RGB: el naranja #FF7A00 se escribe `&H007AFF`.
 "1": {"font":"Poppins", "sub_bord":4, "sub_shadow":2, "shadow_style":"silueta",
       "karaoke":True, "karaoke_color":"&H00FFFF"},
 "2": {"font":"Poppins", "sub_bord":4, "sub_shadow":2, "shadow_style":"silueta",
       "karaoke":True, "karaoke_color":"&H007AFF"},
 "3": {"font":"Montserrat", "sub_bord":2, "sub_shadow":0, "shadow_style":"off",
       "karaoke":True, "karaoke_color":"&H00FFFF", "mayus":True},
 # MONTSERRAT2 — Montserrat Bold en MINÚSCULA, blanco, sin contorno duro y sin karaoke, con el
 # espaciado entre letras APRETADO A −12 % del cuerpo (Leandro, 2026-08-28).
 # Es un estilo de bloque: a −12 % las letras se tocan en casi todos los pares y la palabra se
 # lee como una sola mancha — está elegido así, no es un efecto colateral.
 # ⚠ Si Leandro pide «un poco más separado», el valor es **−8 %**: `"tracking_pct": -8` en el job
 # (el campo suelto pisa al preset). −8 % es el más bajo donde cada letra conserva su forma.
 # ⭐ EL ESTÁNDAR desde el 2026-08-28 (Leandro). Lleva una silueta BASE de 0,23 —el piso que
 # midió el gate para los fondos más benignos, con el margen de +8 que pidió— y el gate la SUBE
 # por pieza cuando el fondo lo pide (`qa_contraste_render.py`). Sin ese piso, el estándar
 # quedaría sin ninguna defensa y 7 de cada 10 piezas no pasarían el contraste.
 "montserrat2":{"font":"Montserrat","sub_bord":0, "sub_shadow":2, "shadow_style":"silueta",
               "silueta_fuerza":0.23, "karaoke":False, "mayus":False, "tracking_pct":-12},
 # CAJA — texto NEGRO sobre CAJA BLANCA (2026-09-23). Es el subtítulo de 9 de las 14 referencias
 # de R64/R65 (`analisis/composicion/`). ⛔ NO es el estándar: Leandro, mismo día: *«crealo por si
 # acaso, pero al editar sigue con el estilo predeterminado/estándar nuestro»* — se pide por
 # nombre y nada más. Caja = `BorderStyle 3` de ASS; `sub_bord` es el PADDING de la caja.
 # ⚠ libass no redondea las esquinas: la «pastilla» de las referencias sale RECTA.
 # Letra más chica y frase más larga que el estándar, como en las referencias (1-2 renglones).
 "caja":      {"font":"Montserrat", "caja":True, "sub_bord":14, "sub_shadow":0,
               "shadow_style":"off", "karaoke":False, "mayus":False, "sub":96, "maxw":5},
 # 4 · KARAOKE DE CAJA ROJA · 5 · KARAOKE DE CAJA NARANJA (2026-09-23) — la palabra activa va
 # sobre una CAJA de color, el resto blanco con contorno fino, MAYÚSCULAS. Es el subtítulo de los
 # b-roll puros de R64 (tinn6 roja, tinn7 naranja, tinn3). ⛔ Como `caja`: se piden por número y
 # NO son el estándar. ⚠ La referencia usa una condensada (Bebas/Oswald); va Montserrat porque es
 # la que está en el banco de fuentes. La «caja» es un contorno grueso: sale con esquinas suaves.
 "4": {"font":"Montserrat", "sub_bord":2, "sub_shadow":0, "shadow_style":"off", "mayus":True,
       "karaoke":True, "karaoke_color":"&HFFFFFF", "karaoke_caja":"&H0000FF"},
 "5": {"font":"Montserrat", "sub_bord":2, "sub_shadow":0, "shadow_style":"off", "mayus":True,
       "karaoke":True, "karaoke_color":"&HFFFFFF", "karaoke_caja":"&H007AFF"},
 # PRESETS (2026-09-29, Leandro): «LOS SUBTITULOS NO DEBEN SER DISTINTO ESTILO… subtítulos con la misma
 # tipografía que renglón superior de los presets. lo único que cambia a los subtítulos estándar es la
 # diferencia de tipografía, contraste negro/sombreado negro; el resto igual (posición, movimientos,
 # karaoke)». = montserrat2 con Montserrat SEMIBOLD (la del renglón chico de presets_texto), sin el
 # tracking −12 %, y la silueta negra ENTERA (1.0) en vez del piso 0,23. Se aplica SOLO en todo job con
 # "presets" (ver abajo); se pide a mano con `"estilo": "presets"`.
 # 2ª vuelta 29-09: la silueta entera fue «demasiado» → el MISMO halo de los presets, un poco más fuerte
 # (shadow_style "preset", abajo).
 # PALABRA (07-10, Leandro: «como el estándar, únicamente que sólo aparece 1 sola palabra a la vez, en seco
 # (no aparición) (o 2 en caso de que sean 2 palabras con 3 letras o menos)»). = montserrat2 EXACTO (fuente,
 # tracking, silueta, mv, zonas); sólo cambia la segmentación (ver PAL abajo). Se pide `"estilo": "palabra"`.
 "palabra":   {"font":"Montserrat","sub_bord":0, "sub_shadow":2, "shadow_style":"silueta",
               "silueta_fuerza":0.23, "karaoke":False, "mayus":False, "tracking_pct":-12, "una_palabra":True},
 "presets":   {"font":"Montserrat", "peso":"SemiBold", "sub_bord":0, "sub_shadow":0, "shadow_style":"preset",
               "karaoke":False, "mayus":False, "tracking_pct":0},
}
# ⚠ ALIAS: hasta el 28-08 el estilo de Poppins se llamaba `u7`, y hay decenas de `job.json`
# entregados que lo piden por ese nombre. Sin esto, `subs.py` moriría en cada re-render viejo.
ALIAS={"u7":"poppins", "single":"palabra", "1palabra":"palabra"}   # (07-10) `palabra` = `single` = `1palabra` (Leandro)
# el estilo se puede pedir como número (1) o como string ("1"): se normaliza a string
if isinstance(J.get("estilo"), int): J["estilo"]=str(J["estilo"])
_EST=ALIAS.get(J.get("estilo","montserrat2"), J.get("estilo","montserrat2"))
_PEDIDO_PALABRA=(_EST=="palabra")   # sobrevive al forzado a `presets` de abajo (la segmentación es del pedido)
# (29-09) con presets de texto el subtítulo NO puede ser de otro estilo (Leandro) → `presets`, siempre
if J.get("presets") and _EST!="presets":
    print(f"estilo: '{_EST}' → 'presets' (la pieza lleva presets de texto: el subtítulo va con su tipografía, 29-09)")
    _EST="presets"
# ⛔ (11-11, Leandro) «de ahora en adelante no nos manejamos más con subtítulos con fondo»: NINGÚN sub con caja de
# FRASE — ni el estilo `caja` (caja blanca detrás del subtítulo) ni las claves sueltas `caja`/`caja_color` del job
# (las pone el editor del artifact). Se pidan como se pidan, salen sin fondo.
# ✓ El KARAOKE BOLD «4»/«5» (`karaoke_caja`: caja de color detrás de la palabra activa) SÍ se puede (Leandro 11-11).
# Re-render TAL CUAL de algo entregado antes del 11-11 y SÓLO si Leandro lo pide: `"fondo_ok_pre1111": true` en el job.
SUB_CON_FONDO = ("caja",)
if not J.get("fondo_ok_pre1111"):
    if _EST in SUB_CON_FONDO:
        print(f"!! estilo '{_EST}' lleva FONDO detrás del sub → 'montserrat2' (Leandro 11-11: sin subtítulos con fondo)")
        _EST = "montserrat2"
    for _k in ("caja", "caja_color"):
        if J.get(_k):
            print(f"!! `{_k}` en el job = fondo detrás del sub → se ignora (Leandro 11-11: sin subtítulos con fondo)")
            J.pop(_k)
if _EST not in ESTILOS: sys.exit(f"!! estilo '{_EST}' no existe. Los cuatro son: {', '.join(ESTILOS)}")
_P=ESTILOS[_EST]
def cfg(k,default):
    """job > preset del estilo > default histórico."""
    return J[k] if k in J else _P.get(k,default)
FONT=cfg("font","Montserrat"); SUB=cfg("sub",134); MV=J.get("mv"); _MVS=MV if MV is not None else 470   # 22-10 T6: sin `mv` explícito NO hay altura por defecto (postag da ROJO si falta una zona); _MVS sólo llena el MarginV del Style, que \pos siempre pisa
MAXW=cfg("maxw",3); SUBCAP=J.get("subcap",13)   # standard: fs 134, MarginV 470 (Leandro)
# ⚠ 2026-08-20: el CONTORNO y la SOMBRA del Style salen del job (`sub_bord`, `sub_shadow`).
# Estaban en duro (4 y 2), así que «borde fino y sin sombra» obligaba a parchear el motor. Van
# ACÁ ARRIBA y no junto a SHADOW_LAYERS: el `HDR` es un f-string que se evalúa antes.
# La combinación que pidió Leandro para KILO: `shadow_style:"off"` apaga las capas difusas de la
# silueta y `sub_bord:2` deja un contorno nítido, la mitad del estándar.
SBORD=cfg("sub_bord",4); SSHADOW=cfg("sub_shadow",2)
PAL=bool(cfg("una_palabra",False)) or _PEDIDO_PALABRA  # estilo `palabra`: un cartel por palabra (o 2 si ambas <=3 letras), en seco
CAJA=bool(cfg("caja",False))   # estilo `caja`: BorderStyle 3 → texto negro sobre caja blanca
# (V19a, 11-10, Leandro: «la Caja de frase que tenga un poco más de padding») padding de la caja (Outline de BorderStyle 3) = sub_bord × 1,45
# (14 → 20 px). Sin caja no se toca (master.ass idéntico). La página (`index.html`) usa el mismo 20 (constante CAJA_PAD).
CAJA_K=1.45; CAJA_PAD=round(cfg("sub_bord",4)*CAJA_K)
# (V8a, 11-10, editor de retoques) `caja_color`: color de la caja de la frase (nombre de la paleta del kbold o &HBBGGRR). Sin la clave: blanca,
# texto negro (byte a byte igual). Con una caja OSCURA (luminancia < 0,45) la letra pasa a blanco para que se lea.
_CC=cfg("caja_color",None)
_CC_PAL={"naranja":"&H007AFF","azul":"&HFF8A00","amarillo":"&H00D4FF","rosa":"&HFF80FF","verde":"&H40CC2E","rojo":"&H1B02D0","blanco":"&HFFFFFF","negro":"&H000000"}
if isinstance(_CC,str) and _CC.lower() in _CC_PAL: _CC=_CC_PAL[_CC.lower()]
CAJA_COL=(_CC if isinstance(_CC,str) and _CC.upper().startswith("&H") else "&HFFFFFF")
try:
    _bb,_gg,_rr=(int(CAJA_COL[2:].zfill(6)[i:i+2],16) for i in (0,2,4))
    CAJA_TXT="&H00FFFFFF" if (0.299*_rr+0.587*_gg+0.114*_bb)/255<0.45 else "&H00000000"
except Exception:
    CAJA_TXT="&H00000000"
PROPER=set(J.get("proper",["ginkgo","biloba","hesperidina","mentra","labs","roberto","carolina","jorge","frankfurt"]))
# ⚠ 2026-08-18: un CONCEPT se capitaliza SIEMPRE, también a mitad de oración — sólo van NOMBRES
# (patología, activo, término técnico), nunca la palabra común del síntoma: «Escuchás un Zumbido»
# se lee como error de tipeo y el destaque ya lo hace el karaoke. Salió «pitido» de este default.
CONCEPTS=set(J.get("concepts",["microcirculación","tinnitus","flavonoides"]))
FIX=J.get("fix",{})
# Etiquetas que ANUNCIAN lo que viene. Ampliable por pieza con "rotulos" en el job.
ROTULOS=set(J.get("rotulos",["mito","dato","ojo","atencion","atención","aviso","importante","resumen","conclusion","conclusión","spoiler","clave","error","verdad"]))
KCAJA=cfg("karaoke_caja",None); KCAJA_PAD=cfg("karaoke_caja_pad",30)   # estilos «4»/«5»: color (BGR) y padding = RADIO de las esquinas de la caja (28-09: 16→30; caja ≈164 px = 1,75× la mayúscula, la proporción medida en Leva)
# ⛔ PALETA ESTÁNDAR del kbold (Leandro 27-09: «puede ser de cualquier color pero estándar naranja, azul,
# amarillo, rosa, verde»). En el job va el NOMBRE (`"karaoke_caja": "rosa"`) o un &HBBGGRR libre.
# Rosa = el de la referencia medida (analisis/KBOLD-REFERENCIA-LEVA.md, #FF80FF). Alternar en la tanda.
KCAJA_PALETA={"naranja":"&H007AFF","azul":"&HFF8A00","amarillo":"&H00D4FF","rosa":"&HFF80FF","verde":"&H40CC2E",
              "rojo":"&H1B02D0"}   # rojo (03-10): jj4 de R68, #D0021B medido; BGR de #D0021B = 1B02D0
if isinstance(KCAJA,str) and KCAJA.lower() in KCAJA_PALETA: KCAJA=KCAJA_PALETA[KCAJA.lower()]
# ⛔ MINI-ANIMACIÓN DE LA CAJA — "karaoke-bold" (Leandro, 2026-09-25: *«que 2 de los videos sean
# karaoke-bold... reformá karaoke-bold para que la casilla de color que acentúa tenga esta mini
# animación»*, sobre `I had such a good time with Leva...mp4`). Estilos «4»/«5» pasan de «existen,
# no se usan por default» a USADOS — éste es el pedido explícito.
# MEDIDO sobre la referencia (720x1280, 30fps — el fps del fuente es el límite de resolución
# temporal, no se puede medir más fino) con `measure_box.py` ad hoc: bbox por diferencia de color
# de la casilla, frame a frame. Resultado, sobre 3 palabras consecutivas («TOO», «BIG», «STICK»):
# la casilla NACE ya cerca de su ancho final dentro de UN frame (33 ms; el pop real es más rápido
# que el fps y no se resuelve mejor) y sigue creciendo un 4-7 % más, SIMÉTRICA respecto de su
# propio centro (el borde izq. y el borde der. se mueven la misma cantidad hacia afuera — no es
# un slide ni un crecimiento de-izquierda-a-derecha, es un scale-in), hasta asentarse en 2-4
# frames (67-130 ms) más. Sin cambio de color, posición ni alto — sólo el ancho/grosor crece, con
# curva ease-out (rápido al arranque, se frena al final).
# ⛔ 28-09: la caja ES UN RECTÁNGULO (Leandro corrigió el contorno del glifo): estilo `KCaja`,
# BorderStyle 3, donde `\bord` es el PADDING del rectángulo — la animación de abajo sigue igual.
# (Texto viejo:) Como la caja de esta casa NO es un rectángulo vectorial sino el CONTORNO grueso del propio glifo
# (`\bord{KCAJA_PAD}` — el truco que evita medir la posición de cada palabra a mano: la posición
# ya la resuelve libass con el mismo layout que el texto), el patrón medido —crece simétrica desde
# el centro— es EXACTAMENTE lo que hace animar `\bord` de 0 a KCAJA_PAD con `\t`: el borde crece
# hacia afuera desde el glifo por igual en todas direcciones. `\t(t1,t2,accel,tags)` en ASS es
# relativo al Start del propio evento, y el evento de la palabra activa YA arranca en `ws` (cuándo
# se vuelve activa) — no hace falta ningún cálculo de tiempo extra. `accel<1` = ease-out (rápido-
# luego-lento), la curva medida (a los 33 ms ya está cerca del tamaño final).
# `kbold_anim:false` en el job vuelve a la caja ESTÁTICA de antes (compat con jobs viejos: el
# default de acá adentro es True, así que un job viejo que pida «4»/«5» sale MEJOR, no distinto —
# nadie pierde nada por no declarar el flag).
KBOLD_ANIM=bool(cfg("kbold_anim",True))
KBOLD_POP_MS=int(cfg("kbold_pop_ms",100))            # duración del pop; medido 67-130 ms -> 100 ms
KBOLD_POP_ACCEL=cfg("kbold_pop_accel",0.45)          # <1 ease-out (medido: ya ~90%+ en el 1er frame)
KAR=cfg("karaoke",False); KCOL=cfg("karaoke_color","&H00FFFF")   # palabra activa: AMARILLO PURO (BGR)
# ⚠ El default era &HA0E9FF —RGB(255,233,160), un amarillo crema— y Leandro lo corrigió el
# 2026-08-16: *«el karaoke amarillo siempre debe ser amarillo no suave, chillante»*. En un feed
# el pastel se lava contra la piel y la ropa clara y deja de marcar la palabra, que es lo único
# que el karaoke tiene que hacer. Amarillo puro = &H00FFFF (B=00 G=FF R=FF).
# La palabra SUELTA en cifra («sesenta» → 60, «ochocientos» → 800, Leandro 11-11). 14-11: la tabla vive en numeros_es.py
# (antes era un literal acá que tres controles LEÍAN con regex: se desincronizaba). Los números de varias palabras ya
# vienen fundidos de arriba. ⚠ Respaldo del literal viejo: EdicionClaude/_backup-motor/2026-11-14-numeros/subs.py.
NUM=_NUMES.NUM
MARK={**NUM,"uno":"1","primero":"1","segundo":"2","tercero":"3","cuarto":"4","quinto":"5"}   # list markers only

# casing: lowercase default; capitalize proper nouns / concepts / first word of a clip. numbers -> digits. lists -> "N)"
disp=[]
for idx,w in enumerate(words):
    raw=w["text"].strip()
    newclip=(idx==0) or (w.get("take",0)!=words[idx-1].get("take",0))
    prev=words[idx-1]["text"].strip() if idx>0 else ""
    # ⭐ 2026-08-17: capitalizar también la primera palabra de una ORACIÓN NUEVA, no sólo la de un
    # clip. Un clip puede traer dos oraciones («…a la noche? Eso tiene nombre.») y la segunda
    # salía en minúscula — el casing miraba el corte de CLIP, que es de montaje, no el de frase.
    # La regla de la casa es lowercase por default; ese default aplica ADENTRO de la oración.
    newclip = newclip or prev.endswith(('.', '?', '!', '…'))
    r2=raw.rstrip('.,'); mnum=r2 if r2.isdigit() else MARK.get(r2.lower())
    if raw and raw[-1] in '.,' and mnum and 1<=int(mnum)<=9 and (newclip or prev.endswith(('.','?','!'))):
        disp.append(mnum+")"); continue      # list marker: "1." / "Uno," / "2." etc.
    key=raw.lower().strip('.,¿?¡!:;"“”')
    # El «?» de cierre SÍ va (Leandro, 2026-08-09). El estilo de la casa pela toda la puntuación,
    # y con eso la pregunta se lee como afirmación — en dualcast el cartel de la voz en off queda
    # sonando a sentencia. Solo el de CIERRE: el «¿» de apertura cae en otro cartel (los carteles
    # son de ~13 caracteres) y ahí no aporta nada.
    cierre="?" if raw.rstrip('".,”\'') .endswith("?") else ""
    # ROTULO DE APERTURA (Leandro, 2026-08-11): una palabra que ANUNCIA lo que viene («Mito,»
    # «Dato,» «Ojo,») no es parte de la frase: es una etiqueta. Va con DOS PUNTOS y **sola en su
    # cartel** (el corte lo hace el chunker mas abajo). Sin esto salia «Mito el», que no significa
    # nada y ademas entierra el rotulo, que es el gancho de la pieza.
    # Es NARROW a proposito: solo palabras de la lista y solo si abren clip u oracion. Sin eso
    # «Bueno,» o «Mira,» —que son muletillas, no etiquetas— se llenarian de dos puntos.
    if key in ROTULOS and raw.rstrip().endswith((',',':')) and (newclip or prev.endswith(('.','?','!'))):
        disp.append(key[:1].upper()+key[1:]+":"); continue
    if key in NUM: disp.append(NUM[key]+cierre); continue
    # (14-11) la SALIDA de un `fix` / `fix_seq` también va en cifra: jobs viejos pasaban la cifra a palabras para callar
    # al control (12× "2x1": "dos por uno", H70-LEAN ad5 "34": "treinta y cuatro") → se queman «2x1» / «34» sin tocar los jobs.
    d=_NUMES.a_cifras(FIX.get(key,key),sueltas=True); parts=d.split()
    if any(p in PROPER for p in parts): d=" ".join(p.capitalize() if p in PROPER else p for p in parts)
    # ⚠ `if`, no `elif` (2026-09-27, R66-c5): un `fix` que PARTE una palabra en dos con un nombre
    # propio adentro («provémentra» → «probé mentra») entraba por la rama de PROPER y se salteaba
    # la mayúscula de arranque de oración — quemaba «probé Mentra sin» en minúscula.
    if d and (d in CONCEPTS or newclip): d=d[:1].upper()+d[1:]
    # keep_commas (Leandro 11-09): excepción al «se pela la puntuación» — conserva la coma final para
    # que una ENUMERACIÓN («oído, sangre, señal») se lea como tal y no como run-on. Job field por pieza.
    _coma="," if (cfg("keep_commas",False) and raw.rstrip('"”\'').endswith(",")) else ""
    disp.append(d+_coma+cierre)

# ⛔ MAYÚSCULAS (estilo `montserrat`, Leandro 2026-08-23). Va ACÁ, apenas armado el `disp` y ANTES
# de medir y de armar los carteles: la mayúscula es más ANCHA, así que si se aplicara después, el
# chunker (`ancho()`) y el tamaño uniforme (`fit_fs`) estarían midiendo un texto que no es el que
# se quema — carteles que se pasan de `subw` y ninguna guarda enterándose.
# Todo el casing de arriba (nombres propios, conceptos, primera de oración) queda absorbido; lo que
# NO se toca son los marcadores de lista («1)») ni el «?» de cierre, que no tienen caja.
MAYUS=cfg("mayus",False)
if MAYUS: disp=[d.upper() for d in disp]

# ⛔ PRESETS DE TEXTO (28-09, Leandro: «armá presets de subtítulos/textos (con sus animaciones)… cada
# conjunto de cada plano» de Downloads/videomm.mp4). El job puede traer
#   "presets": [{"preset": "...", "desde": "<primeras palabras>", "hasta": "<últimas>", "textos": [...], "acento": "dorado"}]
# En ese tramo el texto del preset REEMPLAZA al subtítulo normal (decisión de Leandro); afuera sigue el normal.
# La biblioteca vive en EdicionClaude/scripts/presets/presets_texto.py (doc: analisis/PRESETS-VIDEOMM.md).
# Sin "presets" en el job, _PID queda vacío y NADA cambia: master.ass byte a byte igual (verificado 28-09 en R65/ad6).
PRESETS=J.get("presets") or []
_PID={}
if PRESETS:
    sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\presets")
    import presets_texto as _PT
    _TRAMOS=_PT.resolver(PRESETS, words); _PID=_PT.indices(_TRAMOS)
    # (11-10, editor de retoques V9a) `"oculta_sub": false` en un preset = el texto NO oculta al subtítulo: sus palabras
    # salen del mapa y el subtítulo normal se dibuja debajo. Sin la clave (o true) = lo de siempre, master.ass idéntico.
    _SINOCU={k for k,tr in enumerate(_TRAMOS) if tr["spec"].get("oculta_sub") is False}
    if _SINOCU: _PID={j:k for j,k in _PID.items() if k not in _SINOCU}
    # (29-09) palabras de un `removed` del job (corrida de duración cero, _PT.cortada): el audio no las dice → no
    # llevan subtítulo. Un «tramo» propio las separa de sus vecinas y la línea 596 las saltea (FOUNDER ad2).
    for _i in range(len(words)):
        if _i not in _PID and _PT.cortada(words, _i): _PID[_i]="_cortada"
    _PINI=_PT.inicio(_TRAMOS, words, disp, OUT_END)   # el 1er texto de cada tramo (cifra/lista/CTA se adelantan)
    if _SINOCU: _PINI=[t for k,t in enumerate(_PINI) if k not in _SINOCU]   # el que no oculta no corta al subtítulo anterior

def cs(t):
    t=max(0.0,t); h=int(t//3600); m=int((t%3600)//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
def tk(i): return words[i].get("take",0)
# El motor necesita EDIT/fonts (PIL mide anchos y libass renderiza desde ahí). En un proyecto
# nuevo la carpeta no existe y el subs entero moría con "cannot open resource" (MIER5): ahora se
# auto-provisiona desde el banco de fuentes del estudio.
PESO=cfg("peso","Bold")   # (29-09) el estilo `presets` va en SemiBold
_TTF=f"{FONT}-{PESO}.ttf"
if not (EDIT/"fonts"/_TTF).exists():
    import shutil
    BANCO=Path(r"C:\Users\user\Downloads\EdicionClaude\fonts")
    # algunas familias del banco sólo traen la variable en la raíz y los pesos en static/
    _src=next((p for p in (BANCO/FONT/_TTF, BANCO/FONT/"static"/_TTF,
                           BANCO/"gotham-similar-fonts"/FONT/"static"/_TTF) if p.exists()), None)
    # ⚠ FAMILIAS CON TAMAÑO ÓPTICO (Inter): el banco no trae `Inter-Bold.ttf` sino
    # `Inter_18pt-Bold.ttf`, `Inter_24pt-Bold.ttf`, `Inter_28pt-Bold.ttf`. Para un subtítulo a
    # fs 134 el corte correcto es el de DISPLAY, o sea el pt MÁS GRANDE — los ópticos chicos traen
    # el espaciado y el grosor pensados para texto de párrafo.
    if _src is None:
        _op=sorted((BANCO/FONT/"static").glob(f"{FONT}_*pt-Bold.ttf"),
                   key=lambda p:int(p.stem.split("_")[1].split("pt")[0])) if (BANCO/FONT/"static").exists() else []
        if _op: _src=_op[-1]
    if _src is None:
        sys.exit(f"!! no encontré {_TTF} en el banco de fuentes ({BANCO})")
    (EDIT/"fonts").mkdir(parents=True,exist_ok=True)
    shutil.copy(_src, EDIT/"fonts"/_TTF)
_MF=str(EDIT/"fonts"/_TTF); _USABLE=J.get("subw",1400)
# ⛔ EL `Fontname` DEL ASS ES LA FAMILIA INTERNA DEL TTF, NO EL NOMBRE QUE PEDIMOS (2026-08-23).
# `Inter_28pt-Bold.ttf` se llama por dentro **«Inter 28pt»**: con `Fontname: Inter` libass no la
# encuentra, **cae a una fuente cualquiera y no falla** — el video sale con otra tipografía y nada
# avisa. Es la familia de [[gates-ciegos-y-gates-que-mienten]]. Se lee del archivo y listo.
FONT=ImageFont.truetype(_MF,64).getname()[0]
if PESO!="Bold":
    # (29-09) FreeType da la familia tipográfica («Montserrat») y con Bold y SemiBold en EDIT/fonts libass
    # puede tomar cualquiera: se usa la familia de NOMBRE 1 del TTF («Montserrat SemiBold»), como presets_texto
    from fontTools.ttLib import TTFont as _TT
    _n1=_TT(_MF)["name"].getName(1,3,1,0x409)
    if _n1: FONT=str(_n1)
# (22-10 noche, portado del PLAYGROUND) DOS TAMAÑOS DE SUB por altura de letra: job `"sub_tamano": "grande"|"chico"` (uno para todo el video).
# grande = fs 134 Montserrat (el de todo lo entregado), chico = fs 100 (85/63 px de «l»); con otra tipografía `texto_estandar.fs_sub` da el
# Fontsize que conserva la misma altura de mayúscula (si no existe en el vigente: fallback local 134/100). Sin la clave (o con `sub`
# explícito en el job) = comportamiento de siempre.
if J.get("sub_tamano") and "sub" not in J:
    if "instrument" in (FONT+Path(_MF).name).lower() and str(J["sub_tamano"]).lower()=="chico":
        raise SystemExit("ROJO sub_tamano chico con Instrument Serif: va SÓLO en GRANDE (Leandro 22-10, «CHICO ESTÁ MAL»)")
    _SUB0=SUB
    try:
        sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\comun")
        from texto_estandar import fs_sub as _fs_sub
        SUB=_fs_sub(J["sub_tamano"],_MF)
    except Exception as _e:
        SUB=100 if str(J["sub_tamano"]).lower()=="chico" else 134
        print(f"  ~ texto_estandar.fs_sub no disponible ({_e}): fallback local {SUB}")
    print(f"sub_tamano '{J['sub_tamano']}': Fontsize {_SUB0} → {SUB} ({FONT} {Path(_MF).name})")
# (22-10 noche, REGLA DURA de Leandro: «cuando es UNA SOLA PALABRA A LA VEZ debe ser tamaño GRANDE, no el chico», FOUNDER y
# cualquier otro) palabra por encuadre (estilo `palabra`, incluido el par de 2 palabras ≤3 letras) = SÓLO GRANDE. Atrapa
# `sub_tamano: chico` y también un `sub` explícito que quede más cerca del CHICO que del GRANDE de ESA tipografía.
if PAL:
    if str(J.get("sub_tamano","")).lower()=="chico":
        raise SystemExit("ROJO sub_tamano chico con palabra por encuadre: va SÓLO en GRANDE (Leandro 22-10 noche). reglas/SUBS-CARTELES-OVERLAYS.md")
    try:
        sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\comun")
        from texto_estandar import fs_sub as _fs_sub
        _G,_C=_fs_sub("grande",_MF),_fs_sub("chico",_MF)
    except Exception:
        _G,_C=134,100
    if SUB<(_G+_C)/2:
        raise SystemExit(f"ROJO sub {SUB} con palabra por encuadre = tamaño CHICO ({FONT}: grande {_G} / chico {_C}): va SÓLO en GRANDE (Leandro 22-10 noche)")
_FSUB=ImageFont.truetype(_MF,SUB)
# (11-10, V4 del editor de retoques) ESTILO POR PALABRA: `"palabras_estilo": [{"s": <s de la palabra en timeline.json>,
# "color"?: "amarillo|dorado|blanco|&HBBGGRR", "font"?: "<familia>[ <peso>]", "escala"?: 0.6-1.8}]`. Se engancha por el
# TIEMPO (tolerancia 0,06 como `colores`; `fix_seq` corre índices). font → `\fn<familia interna>` (+`\b`) y escala →
# `\fscx\fscy`, en la capa nítida Y en las de sombra (la sombra tiene que seguir la forma); color sólo en la nítida (se une a
# `colores`). Después de la palabra se restaura el estilo base. El ancho que usa el chunker/`fit_fs` se mide con ESA fuente
# y ESA escala. Sin la clave, master.ass byte a byte igual.
# (17-11, XC P2b) + `"tracking_pct"?: -20..150` por palabra = la interletra de ESA palabra con la convención de P12
# (`presets_texto._px_trk`: % del em de SU fuente a \fs; el \fsp vuelve al del estilo ANTES de la última letra). Manda sobre el
# `tracking_pct` del estilo sólo en esa palabra; entra en la medida (chunker, fit_fs, libass) como la fuente y la escala.
_PE={}; _PEF={}
def _fuente_palabra(nombre):
    """«Anton» · «Montserrat SemiBold» · «Poppins» → (ruta TTF en EDIT/fonts, familia interna, bold?, itálica?) o None."""
    if nombre in _PEF: return _PEF[nombre]
    BANCO_=Path(r"C:\Users\user\Downloads\EdicionClaude\fonts"); toks=str(nombre).split(); res=None
    dirs={d.name.lower().replace("_","").replace(" ",""):d for d in BANCO_.iterdir() if d.is_dir()} if BANCO_.exists() else {}
    for k in range(len(toks),0,-1):
        fam="".join(toks[:k]); peso="".join(toks[k:]); d=dirs.get(fam.lower())
        if not d: continue
        pesos=[peso] if peso else ["Bold","Regular"]
        for ps in pesos:
            for base in (d, d/"static", BANCO_/"gotham-similar-fonts"/d.name/"static"):
                f=base/f"{d.name}-{ps}.ttf"
                if f.exists(): res=f; break
            if res: break
        if res: break
    if res is None:
        print(f"  ⚠ palabras_estilo: no encontré la fuente «{nombre}» en el banco (se ignora)"); _PEF[nombre]=None; return None
    (EDIT/"fonts").mkdir(parents=True,exist_ok=True)
    if not (EDIT/"fonts"/res.name).exists():
        import shutil; shutil.copy(res, EDIT/"fonts"/res.name)
    from fontTools.ttLib import TTFont as _TTf
    _t=_TTf(str(res)); _n1=_t["name"].getName(1,3,1,0x409); _n2=_t["name"].getName(2,3,1,0x409)
    # (17-11, XC P2b) 4.º elemento = ITÁLICA (nombre 2 con «italic»): sin `\i1` libass elige la DERECHA de la misma familia cuando
    # las dos están en edit/fonts («Poppins BoldItalic» + el Poppins-Bold del sub salía derecha). Lo usa `_fse`.
    _PEF[nombre]=(str(EDIT/"fonts"/res.name), str(_n1) if _n1 else ImageFont.truetype(str(res),64).getname()[0],
                  str(_n2 or "").lower().startswith("bold"), "italic" in str(_n2 or "").lower())
    return _PEF[nombre]
for _p in (J.get("palabras_estilo") or []):
    if not words or "s" not in _p: continue
    _jp=min(range(len(words)), key=lambda j: abs(words[j]["s"]-float(_p["s"])))
    if abs(words[_jp]["s"]-float(_p["s"]))>=0.06:
        print(f"  ⚠ palabras_estilo: ninguna palabra empieza en {_p['s']} s (se ignora)"); continue
    _d=_PE.setdefault(_jp,{})
    if _p.get("color"): _d["color"]=_p["color"]
    if _p.get("font"):
        _ff=_fuente_palabra(_p["font"])
        if _ff: _d["font"]=_ff
    if _p.get("escala") and abs(float(_p["escala"])-1)>1e-6: _d["escala"]=max(0.3,min(3.0,float(_p["escala"])))
    if _p.get("tracking_pct") is not None:   # (17-11, XC P2b) igual al del estilo = no cambia nada (no se guarda)
        _tp=max(-20.0,min(150.0,float(_p["tracking_pct"])))
        if abs(_tp-float(cfg("tracking_pct",0) or 0))>1e-9: _d["trk"]=_tp
_PE={j:d for j,d in _PE.items() if d}
# (17-11, XC P2b) KARAOKE_ESCALA: `"karaoke_escala": true | 1.05-2.0` — la palabra ACTIVA del karaoke crece ×k (true = 1,45, la de los
# recortes 11_1/11_5: activa de color y más grande, misma línea base) SIN REFLOW: cada palabra RESERVA el ancho que tiene activa (dos
# clones invisibles a los lados cuando no lo está, `_kesc_pal`), así las demás no se mueven y el cartel sigue en UN renglón (el ancho
# reservado entra en toda la medida: `_ancho_pal`/`_ink_pal`/`_real_pal`/`_txt_ass` → `_parte_un_renglon`). La base del renglón queda
# donde la del sub estándar (`_kdy`). Sólo karaoke de renglón (no k-bold, no palabra por encuadre). Regla 17-11: crece la palabra que
# se DICE (la activa), sin parámetro de densidad ni cadencia. Sin la clave, KESC=1 y master.ass byte a byte igual.
_KE=J.get("karaoke_escala"); KESC=1.0
if _KE is True or (_KE not in (None,False) and not isinstance(_KE,bool) and abs(float(_KE)-1)>1e-9):
    _kv=1.45 if _KE is True else max(1.05,min(2.0,float(_KE)))
    if not KAR or KCAJA or PAL or CAJA:
        print(f"  ⚠ karaoke_escala se ignora: va sólo con karaoke de renglón (karaoke={bool(KAR)} · k-bold={bool(KCAJA)} · palabra={bool(PAL)} · caja={bool(CAJA)})")
    else: KESC=_kv
_KM=KESC   # factor de MEDIDA de toda la cadena de anchos (= KESC; vale 1 sólo mientras se calcula el tamaño uniforme GFS)
def _propio(j):
    """la palabra j lleva fuente/escala/tracking propios (se mide palabra por palabra)."""
    return j in _PE and ("font" in _PE[j] or "escala" in _PE[j] or "trk" in _PE[j])
_EMR={}
def _em_ratio(path):
    """UPM/(winAscent+winDescent) de la fuente = su em a \\fs 1 (la convención de `presets_texto._px_trk`, P12)."""
    if path not in _EMR:
        from fontTools.ttLib import TTFont as _TTe
        _o=_TTe(str(path)); _EMR[path]=_o["head"].unitsPerEm/float(_o["OS/2"].usWinAscent+_o["OS/2"].usWinDescent)
    return _EMR[path]
def _px_trk_pal(j,fs):
    """(XC P2b) px de pantalla del `tracking_pct` PROPIO de la palabra j a \\fs fs (P12 `_px_trk`: fs × em × pct/100)."""
    return fs*_em_ratio(_PE[j]["font"][0] if "font" in _PE[j] else _MF)*_PE[j]["trk"]/100.0
_FPIL={}
def _pil_palabra(j):
    d=_PE.get(j,{}); path=d["font"][0] if "font" in d else _MF
    if path not in _FPIL: _FPIL[path]=ImageFont.truetype(path,SUB)
    return _FPIL[path]
def _ancho_pal(j,txt):
    """ancho PIL de la palabra j a fs SUB con SU fuente y SU escala (más el tracking del estilo, o el SUYO); ×KESC = lo que reserva."""
    b=_pil_palabra(j).getbbox(txt) if txt else (0,0,0,0)
    _tk=SUB*_PE[j]["trk"]/100.0*_PE[j].get("escala",1.0) if "trk" in _PE.get(j,{}) else _fsp(SUB)
    return (((b[2]-b[0])*_PE.get(j,{}).get("escala",1.0)) + (_tk*max(0,len(txt)-1) if txt else 0))*_KM
# ⛔ CAJA DEL KBOLD = RECTÁNGULO CON ESQUINAS REDONDEADAS (Leandro 28-09, captura del «NO» rosa: «el
# recuadro debe tener bordeado, esquinas redondas»). Ni el contorno del glifo (sigue las letras) ni
# BorderStyle 3 (esquinas en punta). Truco para no medir la posición de cada palabra: una COPIA de la
# fuente con los MISMOS avances y kerning, donde cada glifo es un rectángulo macizo de la línea de base
# −4 % a la altura de mayúscula +4 %. libass la ubica EXACTO como el texto, las letras de una palabra
# se tocan (un solo rectángulo) y el `\bord` redondea las esquinas con radio = `\bord` (el stroker de
# libass usa uniones redondas). La animación de `\bord` sigue igual. Se genera sola en EDIT/fonts.
KFONT=None
if KCAJA:
    _KTTF=EDIT/"fonts"/f"{_TTF[:-4]}-KCaja.ttf"; KFONT=f"{FONT} KCaja"
    if True:   # se regenera siempre (~0,3 s): una copia vieja con otro margen no queda pegada en EDIT/fonts
        from fontTools.ttLib import TTFont
        from fontTools.pens.ttGlyphPen import TTGlyphPen
        _f=TTFont(_MF); _upm=_f["head"].unitsPerEm
        _cap=getattr(_f["OS/2"],"sCapHeight",0) or int(0.7*_upm); _m=int(0.04*_upm)
        for _t in ("fpgm","prep","cvt ","hdmx","VDMX","LTSH","gasp"):
            if _t in _f: del _f[_t]
        _gl=_f["glyf"]
        for _g in _f.getGlyphOrder():
            _adv=_f["hmtx"][_g][0]; _p=TTGlyphPen(None)
            if _adv>0 and _g not in ("space","uni00A0","nbspace"):
                _p.moveTo((0,-_m)); _p.lineTo((0,_cap+_m)); _p.lineTo((_adv,_cap+_m)); _p.lineTo((_adv,-_m)); _p.closePath()
            _gl[_g]=_p.glyph(); _gl[_g].recalcBounds(_gl)
            _f["hmtx"][_g]=(_adv,_gl[_g].xMin if _gl[_g].numberOfContours else 0)
        for _r in _f["name"].names:
            if _r.nameID in (1,4,16): _r.string=KFONT
            elif _r.nameID==6: _r.string=KFONT.replace(" ","")+"-Bold"
        _f.save(str(_KTTF))
# ⛔ EL TRACKING ENTRA EN LA MEDICIÓN, NO SÓLO EN EL QUEMADO (2026-08-28, con `montserrat2`).
# Es el espejo exacto de la trampa de MAYÚSCULAS: allá el texto quemado es más ANCHO que el
# medido y los carteles se pasan; acá es más ANGOSTO, así que el chunker y `fit_fs` sobrestiman
# y bajan el cuerpo sin necesidad — que es justo lo contrario de para qué se aprieta la letra.
# `\fsp` de libass suma su valor DESPUÉS de cada glifo, así que el ancho real de N caracteres es
# el ancho PIL + (N-1) x fsp. Con tracking 0 esto es idénticamente lo de antes.
#
# ⛔ Y EL TRACKING NO SE LE APLICA AL ESPACIO ENTRE PALABRAS (2026-08-28, visto en el primer
# quemado real de `montserrat2`): `\fsp` encoge TODOS los avances, el de la barra espaciadora
# incluido, así que a −12 % «Te muestro» salía «Temuestro» y «Óír te anda bien» un solo bloque.
# El espacio se devuelve a su ancho natural apagando el fsp sólo en ese glifo (`SEP`, más abajo),
# y por eso acá los huecos con tracking son (N-1) MENOS la cantidad de espacios.
TRACK_PCT=cfg("tracking_pct",0)
# ⛔ `Fontsize` DE ASS NO ES EL `size` DE PIL — Y EL `\fsp` VA EN PÍXELES DE PANTALLA
# (2026-08-28, después de que el −12 % del video no coincidiera con el −12 % de la muestra).
# Medido sobre Montserrat: `Fontsize 134` en libass dibuja la letra del tamaño que PIL dibuja a
# size 86 — 1,56x más chica. Todo lo que se mide acá (`ancho`, `fit_fs`, `subw`) está en ESPACIO
# PIL y es consistente entre sí; el `\fsp`, en cambio, lo consume libass en píxeles de PANTALLA.
# Sin convertir, el mismo «−12 %» sale 1,56x más apretado en el video que en cualquier cálculo.
# Se re-mide con `scratchpad/medir_em.py`; si algún día se cambia de fuente, hay que re-medirlo.
PIL_A_PANTALLA=0.642
# ⛔ (22-11, Inter −74) el 0,642 es el em de MONTSERRAT (UPM/(winAscent+winDescent) = 0,640): con otra fuente el mismo «−7,4 %»
# salía al −6,8 % del em de Inter (0,699). Montserrat sigue con 0,642 (montserrat2/palabra: master.ass byte a byte igual); toda
# otra fuente pasa a px con SU em (`_em_ratio`, la convención de `presets_texto._px_trk`). La MEDICIÓN (`_fsp`, espacio PIL) no cambia.
_TRK_PANT=PIL_A_PANTALLA if str(FONT).startswith("Montserrat") else _em_ratio(_MF)   # FONT = familia interna («Montserrat SemiBold»)
def _fsp(fs): return fs*TRACK_PCT/100.0                    # espacio PIL: para MEDIR
def _fsp_ass(fs): return _fsp(fs)*_TRK_PANT                # px de pantalla: para el \fsp
def _huecos(txt): return max(0,len(txt)-1-txt.count(" "))
def ancho(txt):
    """Ancho del cartel a fs SUB, con el tracking del estilo. <= subw = entra en UNA linea."""
    if not txt: return 0
    b=_FSUB.getbbox(txt); return (b[2]-b[0]) + _fsp(SUB)*_huecos(txt)

# UN CARTEL NUNCA CRUZA EL PUNTO (Leandro, 2026-08-05): si la oracion cierra en la palabra i, el
# cartel termina ahi y la siguiente oracion arranca en un cartel aparte. Sin esto salen carteles
# tipo "ventilador anda" (fin de "...con el ventilador." + arranque de "Anda y consulta."), que se
# leen como una frase que no existe. Vale para . ? ! y los puntos suspensivos.
FIN_ORACION=('.','?','!','…')
def cierra_oracion(i):
    t=words[i]["text"].strip().rstrip('"”\'')
    if not t.endswith(FIN_ORACION): return False
    if t.endswith('...') or t.endswith('…'): return True
    # El marcador de lista se reconoce por el DISPLAY ("1)"), no por "el token es un numero":
    # descartar todo numero con punto se comia el cierre real de "...el martes a las 10." y pegaba
    # el arranque de la oracion siguiente (R34-c4).
    if disp[i].endswith(")") and disp[i][:-1].isdigit(): return False
    return len(t[:-1])>1                              # "L." abreviatura de una letra, no cierra

# ⛔ NO PARTIR NOMBRES COMPUESTOS entre carteles (Leandro, 2026-09-09): un nombre de dos palabras
# —«vitamina B12», «ginkgo biloba»— va SIEMPRE junto; nunca «…vitamina» en un cartel y «B12» en el
# siguiente, ni «ginkgo» separado de «biloba». `_glue(j)` = la palabra j y la j+1 no se separan.
import re as _re
# ⛔ LA MINI-PAUSA TAMBIÉN CORTA EL CARTEL (Leandro, 2026-09-22): *«en cada mini pausa debe cortar
# el subtítulo — no dejar de mostrarlo, sino no colocar la palabra próxima en la misma línea»*.
# La referencia en el guión es **la coma**: «Soy el doctor Martín, médico otorrino…» salía como
# «Martín médico» en el mismo cartel, pisando la pausa que el avatar hace al hablar. El cartel
# tiene que respirar donde respira la voz.
# ⚠ Y se acepta el cartel de UNA palabra: *«podés poner "Martín" en una línea única, aislado»*.
# Por eso la pasada de huérfanas NO puede volver a fusionar a través de una coma — si lo hiciera,
# desharía el corte que acaba de hacer el chunker, que es el mismo agujero que ya tuvo el rótulo.
def corta_pausa(j):
    if j < 0 or j >= len(words): return False
    return words[j]["text"].strip().rstrip('"”\'').endswith((',', ';'))
def _glue(j):
    if j<0 or j+1>=len(words): return False
    a=disp[j].lower().strip('.,;:'); b=disp[j+1].lower().strip('.,;:')
    if a=="ginkgo" and b.startswith("bilob"): return True
    if a=="vitamina" and _re.match(r'^[a-e]\d{0,2}$', b): return True
    return False
# ⛔ CORTES FORZADOS (27-09, Leandro: «el pip croma no lo puedes switchear cuando se te plazca, sino en una
# minipausa o recorte»): el job puede traer `"cortes_forzados": [t, …]` (tiempos de SALIDA donde cambia el
# encuadre, ya puestos en una minipausa por `alinear_modos_a_subs.py`). El cartel se corta ANTES de la palabra
# que arranca en ese instante → encuadre y subtítulo cambian en el mismo cuadro, sin partir un cartel.
_CF=[float(x) for x in J.get("cortes_forzados",[])]
FORZ={min(range(len(words)),key=lambda k:abs(words[k]["s"]-t)):t for t in _CF} if words and _CF else {}
# el cartel forzado ARRANCA en el instante del corte (no en el `s` de Whisper, que yerra ~0,1 s): así el
# cambio de encuadre y el de subtítulo caen en el MISMO cuadro.
def _letras(j): return len(_re.sub(r'[^0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]','',disp[j]))
def _par_corto(a,b): return 0<_letras(a)<=3 and 0<_letras(b)<=3   # estilo palabra: dos palabras de <=3 letras van juntas
chunks=[]; i=0
while i<len(words):
    c=[i]
    while len(c)<MAXW and i<len(words)-1:
        if PAL and not (len(c)==1 and _par_corto(i,i+1)): break                      # estilo palabra: 1 palabra (o 2 cortas)
        if tk(i+1)!=tk(c[0]): break
        if (i+1) in FORZ: break                                                      # cambio de encuadre: cartel nuevo
        if _PID and _PID.get(i+1)!=_PID.get(c[0]): break                             # borde de un tramo de PRESET (28-09)
        if cierra_oracion(i): break                                                 # el punto corta el cartel
        if corta_pausa(i): break                                                     # y la coma también: es la mini-pausa
        if disp[i].endswith(':'): break                                              # el ROTULO va solo
        if disp[i+1] and disp[i+1][0].isdigit() and disp[i+1].endswith(")"): break   # list marker starts fresh
        if _glue(i+1) and len(c)>=1: break                                            # el compuesto arranca fresco
        if words[i+1]["s"]-words[i]["e"]>0.5: break
        cur=" ".join(x for x in (disp[j] for j in c) if x)
        if len(c)>=2 and len(cur+" "+disp[i+1])>SUBCAP and not _glue(i): break        # no cortar el compuesto por ancho
        i+=1; c.append(i)
    chunks.append(c); i+=1
# HUERFANA: un cartel de UNA sola palabra ("es", "para", "Pitido") se lee como un parpadeo — y con
# la regla del punto aparecen seguido, porque el final de oracion corta donde caiga. Se resuelve
# SIEMPRE dentro de la misma oracion y del mismo take, asi la regla del punto queda intacta:
#   1) absorberla en el cartel ANTERIOR si entran juntos (<=MAXW palabras y una sola linea);
#   2) si no, robarle una palabra al anterior (3+1 se vuelve 2+2);
#   3) si no, fusionarla hacia ADELANTE;
#   4) (14-11) si no, REPARTIR con el ante-anterior: 3+2+1 → 2+2+2, o 2+2+1 → 3+2 (H73-LEAN ad5: al fundir
#      «tres por dos» en «3x2» quedó «el 3x2 es | solamente hasta | hoy»). Sólo corre si 1-3 no la resolvieron,
#      así un video sin huérfanas sale igual byte a byte. Test: EdicionClaude/scripts/verificar/test_huerfana_subs.py.
# El tope de ancho NO es SUBCAP (que son caracteres y se queda corto): es el ancho PIL real contra
# `subw`, el mismo criterio con el que se elige el cuerpo — asi el cartel nunca salta a dos lineas.
def _pegable(a,b):
    # un rotulo («Mito:») NUNCA se pega a lo que sigue: si se pegara, la pasada de
    # huerfanas lo volveria a fusionar y perderiamos el corte que acaba de hacer el chunker.
    return (tk(a)==tk(b) and not cierra_oracion(a) and not disp[a].endswith(':')
            and not corta_pausa(a)          # no se fusiona a través de la mini-pausa
            and b not in FORZ               # ni a través de un cambio de encuadre (cortes_forzados)
            and _PID.get(a)==_PID.get(b)    # ni a través del borde de un tramo de PRESET (28-09)
            and words[b]["s"]-words[a]["e"]<=0.5)
def _marca_lista(j): return bool(disp[j]) and disp[j][0].isdigit() and disp[j].endswith(")")   # «1)» arranca cartel (= chunker)
def _txt(c): return " ".join(x for x in (disp[j] for j in c) if x)
def _anc_c(c):
    """ancho PIL del cartel c: igual que `ancho(_txt(c))`, salvo si alguna palabra lleva fuente/escala propia (V4)."""
    if _KM==1.0 and not any(_propio(j) for j in c): return ancho(_txt(c))
    ws=[j for j in c if disp[j]]
    return sum(_ancho_pal(j,disp[j]) for j in ws) + _FSUB.getlength(" ")*max(0,len(ws)-1)
k=0
while k<len(chunks):
    cur=chunks[k]
    if PAL: break                                        # estilo palabra: el cartel de 1 palabra ES el estilo, no hay huérfanas
    if len(cur)==1 and not disp[cur[0]].endswith(':'):   # el rotulo se queda solo, no es huerfana
        prev=chunks[k-1] if k>0 else None
        nxt=chunks[k+1] if k+1<len(chunks) else None
        if prev and _pegable(prev[-1],cur[0]) and len(prev)+1<=MAXW and _anc_c(prev+cur)<=_USABLE:
            chunks[k-1]=prev+cur; chunks.pop(k); continue
        if prev and len(prev)>=3 and _pegable(prev[-1],cur[0]) and not _glue(prev[-2]):
            chunks[k]=[prev[-1]]+cur; chunks[k-1]=prev[:-1]
        elif nxt and len(nxt)<MAXW and _pegable(cur[0],nxt[0]) and _anc_c(cur+nxt)<=_USABLE:
            chunks[k+1]=cur+nxt; chunks.pop(k); continue
        elif k>1 and len(prev)==2 and _pegable(chunks[k-2][-1],prev[0]) and _pegable(prev[-1],cur[0]) \
                and not _glue(prev[0]) and not _marca_lista(prev[0]) and not _marca_lista(cur[0]) \
                and _anc_c([prev[1]]+cur)<=_USABLE:
            pp=chunks[k-2]
            if len(pp)>=3 and not _glue(pp[-2]) and _anc_c([pp[-1],prev[0]])<=_USABLE:       # 3+2+1 → 2+2+2
                chunks[k-2]=pp[:-1]; chunks[k-1]=[pp[-1],prev[0]]; chunks[k]=[prev[1]]+cur
            elif len(pp)+1<=MAXW and _anc_c(pp+[prev[0]])<=_USABLE:                          # 2+2+1 → 3+2
                chunks[k-2]=pp+[prev[0]]; chunks[k-1]=[prev[1]]+cur; chunks.pop(k); continue
    k+=1
# (11-10, V11b) ⛔ UN SUBTÍTULO NUNCA TIENE 2 RENGLONES (Leandro: «recordá que los subtítulos NO deben tener 2 renglones; en ese
# caso se organizan UNO A LA VEZ»). Con el cuerpo grande (editor: sub al 150 %, otra fuente, más ancha) un cartel de 2-3 palabras
# puede pasar el ancho útil y libass lo envuelve en 2 renglones. Todo cartel que no entra en UNO se parte en carteles de un
# renglón que salen UNO A LA VEZ, cada uno con los tiempos de sus propias palabras (`_ini` = arranque de su 1.ª palabra, `_fin` =
# arranque del siguiente). El corte prefiere la pausa más larga entre palabras, nunca deja una palabra sola si hay otra forma,
# no separa un compuesto (`_glue`). Los carteles que ya entraban no cambian (master.ass byte a byte igual).
# (V11 corrección 1) MEDIDA REAL POR FUENTE: el ancho se calibra con libass (`ratio_fuente.py`: px que dibuja libass por px PIL; Montserrat
# ≈0,64 · Inter 0,70 · Instrument Serif 0,76 · Bebas 0,77 · Passion One 0,89) y se compara con los 960 px útiles al tamaño que de
# verdad se quema (GFS, no el pedido SUB). Con Montserrat el tope (1473 PIL) queda por encima de `subw` (1400): salida idéntica.
try:
    sys.path.insert(0,str(Path(__file__).resolve().parent)); import ratio_fuente as _RF
    _RB=_RF.ratio(_MF,FONT,PESO=="Bold")
except Exception as _ex:
    print(f"  ⚠ ratio_fuente: {_ex} (se usa {PIL_A_PANTALLA})"); _RF=None; _RB=PIL_A_PANTALLA
_RATP={}
def _rat_path(path):
    """px de libass por px PIL de la fuente `path` (la base o la de una palabra con `font`)."""
    if path==_MF or _RF is None: return _RB
    if path not in _RATP:
        d=next((v for v in _PEF.values() if v and v[0]==path),None)
        _RATP[path]=_RF.ratio(path,d[1],d[2]) if d else _RB
    return _RATP[path]
_BUDG=(1080-2*60)*0.985     # 946 px de pantalla: cuadro − MarginL/R con 1,5 % de aire (medida real por fuente: el 3 % de antes sobraba)
def _ink_pal(j,txt):
    """ancho PIL (tinta, sin tracking) de la palabra j a fs SUB, con SU fuente y SU escala."""
    b=_pil_palabra(j).getbbox(txt) if txt else (0,0,0,0)
    return (b[2]-b[0])*_PE.get(j,{}).get("escala",1.0)*_KM
def _real_pal(j,txt,fs):
    """ancho de PANTALLA (px) de la palabra j dibujada a `fs`: tinta × ratio de libass de SU fuente + el \\fsp del estilo (o el SUYO,
    que libass escala con \\fscx); ×KESC con karaoke_escala."""
    _tk=_px_trk_pal(j,fs)*_PE[j].get("escala",1.0) if "trk" in _PE.get(j,{}) else _fsp_ass(fs)
    return _ink_pal(j,txt)*_rat_path(_PE.get(j,{}).get("font",(_MF,))[0])*fs/SUB + (_tk*_KM*max(0,len(txt)-1) if txt else 0)
def _anc_real(c):
    """ancho de PANTALLA (px) del cartel c al tamaño que se QUEMA (GFS): tinta × ratio de libass de cada fuente + los \\fsp (que no escalan)."""
    if _KM==1.0 and not any(_propio(j) for j in c):
        t=_txt(c); b=_FSUB.getbbox(t) if t else (0,0,0,0)
        return (b[2]-b[0])*_RB*GFS/SUB + _fsp_ass(GFS)*_huecos(t)
    ws=[j for j in c if disp[j]]; esp=_FSUB.getlength(" ")*_RB*GFS/SUB*max(0,len(ws)-1)
    return sum(_real_pal(j,disp[j],GFS) for j in ws) + esp
def _num(v): return ("%.2f"%v).rstrip("0").rstrip(".")
def _fse(j,kx=1.0,ky=None,fx=False):
    """(abre, cierra) los tags de fuente/escala de la palabra j; ("","") si no lleva (⇒ salida idéntica a la de antes).
    (XC P2b) itálica → \\i1/\\i0 · `kx`/`ky` = factor extra de escala (activa/clones de karaoke_escala; `fx` la escribe aunque sea 1)
    · tracking propio → \\fsp al abrir (`_w` lo devuelve al del estilo antes de la última letra)."""
    ky=kx if ky is None else ky
    d=_PE.get(j) or {}; a=b=""
    if "font" in d:
        _it=len(d["font"])>3 and d["font"][3]
        a+=f"\\fn{d['font'][1]}\\b{1 if d['font'][2] else 0}"+("\\i1" if _it else ""); b+=f"\\fn{FONT}\\b{1 if PESO=='Bold' else 0}"+("\\i0" if _it else "")
    if "escala" in d or kx!=1.0 or ky!=1.0 or fx:
        e=d.get("escala",1.0)
        if kx==1.0 and ky==1.0 and not fx: e=int(round(e*100)); a+=f"\\fscx{e}\\fscy{e}"
        else: a+=f"\\fscx{_num(e*kx*100)}\\fscy{_num(e*ky*100)}"
        b+="\\fscx100\\fscy100"
    if "trk" in d and len(disp[j])>1: a+=f"\\fsp{_px_trk_pal(j,GFS):.1f}"
    return a,b
def _w(j,w):
    """(XC P2b) la palabra j con su tracking propio: el \\fsp vuelve al del estilo ANTES de la última letra (P12 `_pintar`)."""
    if "trk" not in _PE.get(j,{}) or len(w)<2: return w
    return w[:-1]+"{\\fsp"+(f"{_fsp_ass(GFS):.1f}" if TRACK_PCT else "0")+"}"+w[-1]
MF=_MF; USABLE=J.get("subw",1400)   # PIL-width budget for the uniform fit; libass renders ~0.564x this. Standard 1400 lets the fs-134 size through
def _tope_real(real):
    """(V11 c1) nunca más ancho que el cuadro útil con la fuente REAL: `real` = ancho de pantalla a fs SUB."""
    return SUB if real<=_BUDG else max(56,int(SUB*_BUDG/real))
def fit_fs(txt):
    if not txt: return SUB
    f=ImageFont.truetype(MF,SUB); wpx=f.getbbox(txt)[2]-f.getbbox(txt)[0]
    ink=wpx
    wpx+=_fsp(SUB)*_huecos(txt)               # el tracking angosta lo que se va a quemar
    r=SUB if wpx<=USABLE else max(56,int(SUB*USABLE/wpx))
    return min(r,_tope_real(ink*_RB+_fsp_ass(SUB)*_huecos(txt)))
def _fit_fs_j(j):
    if not disp[j]: return SUB
    if _KM==1.0 and not _propio(j): return fit_fs(disp[j])
    wpx=_ancho_pal(j,disp[j])
    r=SUB if wpx<=USABLE else max(56,int(SUB*USABLE/wpx))
    return min(r,_tope_real(_real_pal(j,disp[j],SUB)))
_KM=1.0   # (XC P2b) el tamaño uniforme es el del sub estándar: karaoke_escala no achica la pieza (el cartel que no entra crece menos, `_kc`)
GFS=min([_fit_fs_j(j) for j,w in enumerate(disp) if w]+[SUB])            # uniform size (fits the longest single word)
_KM=KESC
sz=f"\\fs{GFS}" if GFS<SUB else ""
_MIN_T=float(J.get("palabra_min",0.14))
def _dur_p(p): return words[p[-1]]["e"]-words[p[0]]["s"]
# MEDIDA EXACTA donde hace falta: la estimación (PIL × ratio) no tiene el kerning que libass sí aplica (sobrestima hasta ~7 % en frases
# con «Po», «Me», «tr»…). Los carteles cuyo ancho estimado es >= 940 px (y todos sus sub-tramos) se miden con libass de verdad
# (una sola corrida de ffmpeg, WrapStyle 2, `\an7\pos(0,20)`): envuelve a partir de 960 px de tinta (probado: 959 no, 963 sí).
_REAL={}
_TOPE_M=959       # px de tinta medidos con libass que todavía entran en una línea (probado: 959 no envuelve, 963 sí)
def _txt_ass(c):
    sep=" " if not TRACK_PCT else f"{{\\fsp0}} {{\\fsp{_fsp_ass(GFS):.1f}}}"
    return sep.join((f"{{{_fse(j,_KM)[0]}}}{_w(j,disp[j])}{{{_fse(j,_KM)[1]}}}" if _fse(j,_KM)[0] else disp[j]) for j in c if disp[j])
def _medir_libass(tx):
    """{texto_ass: px de tinta} de cada texto, dibujado con el estilo real a GFS; {} si ffmpeg falla (se usa la estimación)."""
    import numpy as _np
    tx=sorted(set(tx))
    if not tx: return {}
    _tg=(f"\\fs{GFS}" if GFS<SUB else "")+(f"\\fsp{_fsp_ass(GFS):.1f}" if TRACK_PCT else "")
    _hd=(f"[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n"
         f"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
         f"Style: Sub,{FONT},{SUB},&H00FFFFFF,&H000000FF,&H00000000,&H00000000,{1 if PESO=='Bold' else 0},0,0,0,100,100,0,0,1,0,0,7,0,0,0,1\n\n"
         f"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text\n")
    import tempfile as _tf
    _d=Path(_tf.mkdtemp())
    try:
        def _t(k): return f"0:00:{k*0.04:05.2f}"
        (_d/"m.ass").write_text(_hd+"".join(f"Dialogue: 0,{_t(k)},{_t(k+1)},Sub,,0,0,,{{\\an7\\pos(0,20){_tg}}}{t}\n" for k,t in enumerate(tx)),encoding="utf-8")
        _e=lambda p: Path(p).as_posix().replace(":","\\:")
        _r=subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i",f"color=c=black:s=1080x1920:r=25:d={len(tx)*0.04+0.1:.2f}","-vf",
                           f"ass='{_e(_d/'m.ass')}':fontsdir='{_e(EDIT/'fonts')}',crop=1080:360:0:0","-frames:v",str(len(tx)),"-f","rawvideo","-pix_fmt","gray","-"],capture_output=True)
        _a=_np.frombuffer(_r.stdout,dtype=_np.uint8)
        if _a.size!=len(tx)*1080*360: return {}
        _a=_a.reshape(len(tx),360,1080); out={}
        for k,t in enumerate(tx):
            _c=_np.where((_a[k]>96).any(axis=0))[0]
            if _c.size: out[t]=int(_c[-1]-_c[0]+1)
        return out
    except Exception as _ex:
        print(f"  ⚠ medida libass: {_ex} (se usa la estimación)"); return {}
    finally:
        import shutil as _sh; _sh.rmtree(_d,ignore_errors=True)
_cand=set()
for _c in chunks:
    if len(_c)<2 or _anc_real(_c)<940: continue
    for _i in range(len(_c)):
        for _j in range(_i+1,len(_c)+1):
            if _j-_i>=1 and _anc_real(_c[_i:_j])>=940: _cand.add(_txt_ass(_c[_i:_j]))
_REAL=_medir_libass(_cand)
def _anc_med(c): return _REAL.get(_txt_ass(c), _anc_real(c))
def _ancho_ok(c):
    m=_REAL.get(_txt_ass(c))
    return m<=_TOPE_M if m is not None else _anc_real(c)<=_BUDG
def _parte_un_renglon(c):
    if len(c)<2 or _ancho_ok(c): return [c]
    mejor=None
    for q in range(1,len(c)):
        if _glue(c[q-1]): continue
        A=_parte_un_renglon(c[:q]); B=_parte_un_renglon(c[q:])
        ps=A+B; sola=sum(1 for p in ps if len(p)==1)
        corto=sum(1 for p in ps if _dur_p(p)<_MIN_T)           # (V11 c1) un trozo de <0,14 s casi no se lee: se prefiere otro corte
        gap=words[c[q]]["s"]-words[c[q-1]]["e"]
        clave=(len(ps), corto, sola, -round(gap,2), max(_anc_med(p) for p in ps))
        if mejor is None or clave<mejor[0]: mejor=(clave,ps)
    return mejor[1] if mejor else [c]
if __import__("os").environ.get("SUBS_DEBUG_ANCHO"):   # diagnóstico: ancho estimado (px de pantalla al tamaño que se quema) de cada cartel
    for _c in chunks: print(f"ANCHO {_anc_real(_c):.0f} {_anc_med(_c):.0f} {words[_c[0]]['s']:.2f} {_txt(_c)}")
_n_ch=len(chunks); _ch2=[]; _SPLIT=set()
for _c in chunks:
    _ps=_parte_un_renglon(_c)
    if len(_ps)>1: _SPLIT.update(range(len(_ch2),len(_ch2)+len(_ps)))
    _ch2+=_ps
chunks=_ch2; _PARTIDOS=len(chunks)-_n_ch
if _PARTIDOS: print(f"  V11b: {_PARTIDOS} carteles partidos en carteles de UN renglón (no entraban al ancho útil)")
events=[]
def _ini(c): return FORZ.get(c[0], words[c[0]]["s"])   # cartel forzado: arranca en el corte de encuadre
PAL_PAUSA=float(J.get("palabra_pausa",0.35))
def _fin(ci,c):
    """Fin del cartel: arranque del siguiente. Estilo palabra: si hay una pausa real (> PAL_PAUSA) entre el fin de
    la última palabra y el siguiente cartel, sale al fin de la palabra (sin hueco negro DENTRO de una frase)."""
    if ci+1>=len(chunks): return min(OUT_END,words[c[-1]]["e"]+0.4)
    en=_ini(chunks[ci+1])
    if PAL and en-words[c[-1]]["e"]>PAL_PAUSA: en=max(_ini(c)+0.05,words[c[-1]]["e"])
    return en
# ⛔ DURACIÓN MÍNIMA en el estilo palabra (08-10, R4-ANG «single»: Whisper da «y», «de», «estar», «abrir» de 0,02-0,08 s
# y el cartel de UNA palabra no llega a verse → `subs_vs_guion` INVISIBLE; los agentes le robaban tiempo a mano en
# `timeline.json`, que se pierde en cada `--desde build`). Cada cartel queda ≥ `palabra_min` (0,14 s) tomando la falta
# de la SIGUIENTE (que no baje del mínimo) o de la ANTERIOR; sólo corre tiempos (un cartel sigue siendo una palabra).
_SE=[[_ini(c),_fin(ci,c)] for ci,c in enumerate(chunks)]
if PAL or _SPLIT:   # (V11 c1) también los trozos que nacen de partir un cartel en UN renglón (un trozo de 0,04 s no se ve: INVISIBLE en subs_vs_guion)
    PAL_MIN=float(J.get("palabra_min",0.14))
    for ci in range(len(_SE)):
        if not PAL and ci not in _SPLIT: continue
        falta=PAL_MIN-(_SE[ci][1]-_SE[ci][0])
        if falta<=1e-4: continue
        if ci+1<len(_SE) and abs(_SE[ci+1][0]-_SE[ci][1])<1e-3:            # pegado a la siguiente
            da=min(falta,max(0.0,(_SE[ci+1][1]-_SE[ci+1][0])-PAL_MIN))
            _SE[ci][1]+=da; _SE[ci+1][0]+=da; falta-=da
        elif ci+1>=len(_SE) or _SE[ci+1][0]-_SE[ci][1]>=falta:              # hay hueco después: se extiende
            _SE[ci][1]+=falta; falta=0
        if falta>1e-4 and ci>0 and abs(_SE[ci-1][1]-_SE[ci][0])<1e-3:      # el resto, de la anterior
            da=min(falta,max(0.0,(_SE[ci-1][1]-_SE[ci-1][0])-PAL_MIN))
            _SE[ci][0]-=da; _SE[ci-1][1]-=da; falta-=da
        if falta>1e-4:
            print(f"  ⚠ palabra «{disp[chunks[ci][0]]}» {_SE[ci][1]-_SE[ci][0]:.2f} s en pantalla (< {PAL_MIN}): sin vecina de donde tomar")
# ⛔ (21-10, Leandro: «el subtítulo no debe perder palabras muy cortas») REPARTO en estilo palabra: lo de arriba sólo toma de UNA
# vecina inmediata que quede ≥ mínimo; en tramos densos («como si te» de 0,06-0,08 s cada una) no alcanzaba → INVISIBLE. Acá, por cada
# corrida de carteles PEGADOS, se reparte el tiempo de la corrida: ninguno baja de PALABRA_MIN_S, la falta se saca de los más largos;
# si la corrida entera no alcanza, se reparte parejo (nunca se borra una palabra). No cruza el inicio/fin de la corrida. Sólo PAL.
PALABRA_MIN_S=float(J.get("palabra_min_s",0.15))
# (21-10 tarde, coordinador) la regla vale para TODO subtítulo: también REVELA / REVELA SECO (sin karaoke). Los carteles pegados se reparten igual.
if PAL or ((J.get("revela") or J.get("revela_seco")) and not KAR):
    _i=0
    while _i<len(_SE):
        _k=_i
        while _k+1<len(_SE) and abs(_SE[_k+1][0]-_SE[_k][1])<1e-3: _k+=1
        _d=[_SE[x][1]-_SE[x][0] for x in range(_i,_k+1)]; _T=sum(_d); _n=len(_d)
        if _n>1 and min(_d)<PALABRA_MIN_S-1e-4:
            if _T<_n*PALABRA_MIN_S: _nd=[_T/_n]*_n
            else:
                _lo,_hi=0.0,max(_d)                      # corte `cut` a los largos: d' = max(MIN, d-cut) con suma = _T
                for _ in range(60):
                    _m=(_lo+_hi)/2
                    if sum(max(PALABRA_MIN_S,x-_m) if x>PALABRA_MIN_S else PALABRA_MIN_S for x in _d)>_T: _lo=_m
                    else: _hi=_m
                _nd=[max(PALABRA_MIN_S,x-_hi) if x>PALABRA_MIN_S else PALABRA_MIN_S for x in _d]
            _t=_SE[_i][0]
            for _x,_dd in zip(range(_i,_k+1),_nd): _SE[_x][0]=_t; _t+=_dd; _SE[_x][1]=_t
            _SE[_k][1]=_SE[_k][1]  # (fin de la corrida intacto salvo redondeo)
        _i=_k+1
for ci,c in enumerate(chunks):
    st,en=_SE[ci]
    events.append((st,en," ".join(x for x in (disp[j] for j in c) if x)))

# (16-11, test_sub_estilo_real) el Style Sub/KCaja lleva el tamaño QUEMADO (GFS), no el pedido: cada evento ya trae `\fs{GFS}`, así que el
# quemado no cambia, pero texto_min_vs_sub / sub_tinta_px / aplicar_zonas_pip leían un sub de 134 que no existía (ROJO falso «\fs112 < sub»).
HDR=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: {2 if _PARTIDOS else 0}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{FONT},{GFS},{CAJA_TXT if CAJA else '&H00FFFFFF'},&H000000FF,{('&H00'+CAJA_COL[2:].zfill(6)) if CAJA else '&H00000000'},&H80000000,{1 if PESO=='Bold' else 0},0,0,0,100,100,0,0,{3 if CAJA else 1},{CAJA_PAD if CAJA else SBORD},{SSHADOW},2,60,60,{_MVS},1
{f"Style: KCaja,{KFONT},{GFS},&H00FFFFFF,&H000000FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,{KCAJA_PAD},0,2,60,60,{_MVS},1" if KCAJA else ""}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text
"""
SBLUR=J.get("shadow_blur",24); SALPHA=J.get("shadow_alpha","30")   # (compat viejo) copia negra borrosa detras del texto.
# ESTÁNDAR = "nube" (Leandro, 2026-08-10, resuelto después de comparar las tres sobre fondos
# claro/medio/oscuro): *«el más oscuro es el más atractivo»*. El argumento no es legibilidad, es
# COMPOSICIÓN: nuestros cuadros salen pálidos y sin punto focal (saturación media 35 %, y las
# piezas de autoridad en 48-58), así que el cartel oscuro construye el foco — y encima es donde
# está la información. "media" y "suave" quedan disponibles para pedir a mano.
# ESTÁNDAR = "silueta" (Leandro, 2026-08-12, contra el video de referencia del tinnitus): el
# difuminado tiene que ABRAZAR CADA LETRA, no manchar el renglón. La nube (blur 26/55/95 apilado)
# funde las letras en un rectángulo blando; la referencia lleva CONTORNO NEGRO GRUESO pegado al
# glifo + una difusión corta alrededor. Silueta = borde nítido por letra (bord 11 en el texto) +
# un halo corto (bord 18, blur 10, ~60% opaco). La nube queda disponible por job.
SSTYLE=cfg("shadow_style","silueta")   # "silueta" (ESTÁNDAR) | "nube"=C | "media"=B | "suave"=A | "off"/None
# cada capa = (bord, blur, alpha_hex). Alpha 00 = 100% opaco (negro pleno).
# OJO: el bord GRANDE desplaza la sombra hacia arriba (libass, con MarginV) -> se desalinea del texto.
# Por eso TODAS las capas usan bord chico = 4 (igual que el Outline del texto) para que aniden alineadas;
# la "nube" se logra apilando capas negras opacas con distinto blur (blur NO desplaza).
TEXT_BORD=SBORD                                                                # contorno del texto (Style Outline)
SH_DX=SH_DY=0.0     # (25-10) corrimiento de las capas de sombra (sólo la nube de la ref lo usa)
if SSTYLE in (None,"off","none") or SBLUR==0: SHADOW_LAYERS=[]
elif SSTYLE=="silueta":
    # v4 (2026-08-12, MEDIDA — las 3 anteriores fueron a ojo y las 3 se rebotaron).
    # Leandro: «no hay caso con los bordes negros, no debemos de usarlo (...) no tiene bordes, la
    # sombra de notoria forma de cada letra y al llegar hasta cierto límite, la sombra es aún mas
    # difuminada». O sea: SIN OUTLINE, y la sombra con densidad en GRADIENTE.
    #
    # Perfil medido en la referencia (distance-transform desde el glifo, oscurecimiento por anillo,
    # normalizado al máximo): 1-3px=100% · 3-5=75 · 5-8=58 · 8-12=58 · 12-16=50 · 16-22=33 ·
    # 22-30=17 · 30-40=17 · 40-55=4  -> cae rápido hasta 5px, MESETA hasta 16, y una COLA LARGA
    # que recién muere a ~55px (a 720 de ancho; nuestro 1080 escala x1.5).
    # v6 (2026-08-12): TRES capas, valores fijados por Leandro a ojo sobre el render.
    #   capa 0: bord8  blur20 a08 -> el núcleo, con la forma de cada letra
    #   capa 1: bord14 blur40 a08 -> el cuerpo intermedio
    #   capa 2: bord16 blur60 a45 -> la difusión larga, el "más difuminado" del límite
    # (Leandro escribió dos alphas en la 3ra —"a08 · blur 60 · a45"— y ninguno en la 2da; se tomó
    #  el a08 suelto como residuo del renglón anterior, o sea la progresión a08/a08/a45.)
    # El orden importa: la capa 0 se dibuja primero y queda ATRÁS; van de núcleo a cola.
    # TEXT_BORD=0: el texto va SIN contorno, la forma la da la sombra.
    # (histórico: v4 medida = [(14,60,"45"),(10,30,"08"),(4,7,"00")], err 5,0 pp contra el perfil de
    #  la referencia · v5 = [(20,40,"08"),(8,60,"45")], 10,4 pp. Las de Leandro arrastran más cola
    #  que el original a propósito.)
    SHADOW_LAYERS=[(8,20,"08"),(14,40,"08"),(16,60,"45")]
    TEXT_BORD=0
elif SSTYLE=="preset":
    # (29-09, Leandro: «es demasiado el contraste negro/sombreado negro. ten de referencia lo mismo de los presets,
    # pero subele un poco») → EL MISMO halo de los presets de texto (presets_texto.json → comun.sombra: bord 4 ·
    # blur 6 · 75 % opaco), una sola capa, texto sin contorno. Se lee del json para que sub y presets no se separen.
    # 4ª vuelta (29-09, «en relación al umbral contraste texto-fondo»): el halo a fuerza 1.0 es bord 6 · blur 6 ·
    # opaco, y `silueta_fuerza` (la que elige qa_contraste_render por pieza) lo escala con el bloque de abajo:
    # bord/blur = round(6·f), opacidad = f — la MISMA fórmula que presets_texto.sombra().
    SHADOW_LAYERS=[(6,6,"00")]
    TEXT_BORD=0
elif SSTYLE=="nube":
    # (25-10, Leandro) NUBE = la de la REFERENCIA (analisis/sombreado-nube-2026-10-25; calibrada con scripts/analisis/calibrar_nube_ass.py):
    # 2 capas negras, texto SIN contorno, todo en fracciones de H (alto d..g de la letra) y corrida abajo-derecha (SH_DX/SH_DY vía \pos en
    # las capas de sombra): ancha (dilat. 0,145 H · blur 0,105 H · opaca 0,72) + angosta (0,030 · 0,040 · 0,42) → pico 0,84-0,86, alcance
    # 0,35 H, dif. media ≤ 0,008 / máx ≤ 0,03 de alfa contra la ref (Montserrat; el \blur de libass no es un gauss exacto).
    # Copia previa del motor: _backup-motor/2026-10-25-nube-ref/subs.py. (La C vieja era blur 26/55/95, pico ~1,0, alcance 0,6 H.)
    try:    _hb=ImageFont.truetype(_MF,1000).getbbox("dg"); _HK=(_hb[3]-_hb[1])/1000.0
    except Exception: _HK=0.96
    _HEF=_HK*_RB*GFS                                   # H en px de pantalla (libass dibuja la letra _RB veces el tamaño PIL)
    SHADOW_LAYERS=[(round(.145*_HEF,1),round(.105*_HEF,1),"%02X"%round(255*(1-.72))),(round(.030*_HEF,1),round(.040*_HEF,1),"%02X"%round(255*(1-.42)))]
    TEXT_BORD=0; SH_DX=round(.047*_HEF,1); SH_DY=round(.046*_HEF,1)
elif SSTYLE=="suave": SHADOW_LAYERS=[(4,45,"00")]                              # A: una capa suave
elif SSTYLE=="media": SHADOW_LAYERS=[(4,34,"00"),(4,75,"40")]                 # B: nucleo opaco + halo ANCHO traslucido (a40)
else:                 SHADOW_LAYERS=[(4,26,"00"),(4,55,"00"),(4,95,"10")]     # C (nube): nucleo + medio + halo ancho, apilados opacos
# ⛔ FUERZA DE LA SILUETA (2026-08-28). La silueta es lo que da contraste sin ensuciar el cuadro,
# pero venía en un solo tamaño: o la de u7 entera, o nada. Con `"silueta_fuerza": 0.0-1.0` se
# escala — bord y blur se achican y las capas se hacen más transparentes — para poder ponerle a
# cada pieza **la mínima que la haga legible** en vez de la máxima disponible.
# 1.0 = exactamente la de u7 (el default, nada cambia). El alfa va de FF (invisible) al de
# referencia; el bord y el blur, proporcionales, con un piso de 1 px para que la capa exista.
_FZA=float(cfg("silueta_fuerza",1.0))
if SSTYLE=="preset" and "silueta_fuerza" not in J:   # (29-09) sin medir: la fuerza por defecto de los presets
    try:
        _FZA=float(json.load(open(r"C:\Users\user\Downloads\EdicionClaude\scripts\presets\presets_texto.json",
                                  encoding="utf-8"))["comun"]["sombra"]["fuerza_default"])
    except Exception:
        _FZA=0.8
if SHADOW_LAYERS and _FZA<1.0:
    _esc=[]
    for _b,_bl,_al in SHADOW_LAYERS:
        _a=int(round(255-(255-int(_al,16))*_FZA))
        _esc.append((max(1,int(round(_b*_FZA))), max(1,int(round(_bl*_FZA))), "%02X"%min(255,_a)))
    SHADOW_LAYERS=_esc
elif SHADOW_LAYERS and _FZA>1.0 and J.get("silueta_crece"):
    # (V8a, 11-10, editor de retoques: «Sombreado / nube» hasta 200 %) sólo con `silueta_crece` en el job (las piezas viejas con
    # silueta_fuerza 1,2 quedan como estaban): bord y blur crecen con la fuerza, el alfa se acerca a opaco.
    _esc=[]
    for _b,_bl,_al in SHADOW_LAYERS:
        _a=int(round(int(_al,16)*max(0.0,2.0-_FZA)))
        _esc.append((int(round(_b*_FZA)), int(round(_bl*_FZA)), "%02X"%max(0,min(255,_a))))
    SHADOW_LAYERS=_esc
# B "media" (2026-08-10): el salto de A a C era muy grande. La diferencia con la nube no es la
# cantidad de capas sino la OPACIDAD del halo: el de C va a a10 (casi opaco) y por eso se ve como
# parche; el de B va a a60 (~38% transparente), así que da cuerpo sin manchar el fondo.
# CLAVE: anclar sombra Y texto al MISMO borde inferior con an2+pos -> el blur/bord ya NO desplaza la sombra (sin \pos, MarginV la sube y se ve doble).
# mv_hook (2026-09, Leandro): en el HOOK y el CTA (talking-head a cuadro completo) el sub baja al
# pecho para no tapar la cabeza; el CUERPO (split) sigue en MV, sobre la costura. Sin `mv_hook` en el
# job NADA cambia (todos los subs van en MV). Ventana de cuerpo = [out1 del hook .. out1 del último
# bloque no-CTA]; fuera de eso es hook o CTA.
MV_HOOK=J.get("mv_hook")
MV_HOOKONLY=J.get("mv_hookonly")   # posicion SOLO del hook (si difiere del CTA); si no, cae a mv_hook
_tks=tl.get("takes",[]); _gj=J.get("takes",[])
# no_hook: la pieza arranca en el CUERPO (split) sin hook; el mv_hook aplica SOLO al CTA
# ⛔ el CUERPO/split arranca en el bloque «Un problema que tiene…» (Leandro 11-09) — TODOS los
# bloques de hook antes de ése van a mv_hook (cuadro completo), no sólo el primero. Default idx 1
# = comportamiento viejo (out1 del take 0).
def _nrmg(x):
    import unicodedata as _u; return "".join(c for c in _u.normalize("NFD",(x or "").lower()) if _u.category(c)!="Mn")
_bi=next((i for i,tk in enumerate(_gj) if _nrmg(tk.get("g","")).startswith("un problema que tiene")), 1)
_BODY0=(-1.0 if J.get("no_hook") else (_tks[_bi]["out0"] if (_tks and _bi<len(_tks)) else (_tks[0]["out1"] if _tks else 0.0)))
def _is_cta_g(g): g=(g or "").lower(); return any(k in g for k in ("sesenta d","garant","link ac","tres por dos"))
_endi=len(_tks)-1
if len(_tks)>2 and _gj and _is_cta_g(_gj[-1].get("g","")): _endi=len(_tks)-2
_BODY1=_tks[_endi]["out1"] if _tks else 1e18
# (11-10, V4) `"sub_x"`: centro X global del subtítulo (px de 1080, default 540) y 4.º elemento opcional de cada zona
# `[t0, t1, mv, x]` (editor de retoques: el subtítulo se arrastra en los dos ejes). Sin ellos, `\pos(540,…)` como siempre.
_SX=int(J.get("sub_x",540))
_MVZ=[(float(z[0]),float(z[1]),int(z[2]),(int(z[3]) if len(z)>3 and z[3] is not None else None)) for z in (J.get("mv_zonas") or [])]
# (22-10 noche, T6) B-ROLL FULLSCREEN: el sub mantiene la altura del plano ANTERIOR (si el anterior también era b-roll full, la de ese);
# no en pip/croma/split/insert. Los planos salen de `split_modos.json` (lo que `split_aroll.py` aplicó); sin él no hay planos full.
_FULL=[]
try:
    _smp=EDIT/"split_modos.json"
    if _smp.exists():
        _FULL=sorted((float(m["t0"]),float(m["t1"])) for m in json.load(open(_smp,encoding="utf-8")) if m.get("modo")=="full")
except Exception as _e: print(f"  ~ split_modos.json ilegible ({_e}): sin regla de b-roll full")
def _t_antes_full(t):
    """t → instante del plano anterior al b-roll full que contiene t (encadena full seguidos); t si no está en un full."""
    for _k in range(len(_FULL)+1):
        _f=next(((a,b) for a,b in _FULL if a-1e-3<=t<b-1e-3), None)
        if _f is None: return t
        t=_f[0]-1/60 if _f[0]>0.1 else _f[1]+1/60   # b-roll full al arrancar la pieza: el plano que sigue
    return t
_AVISO_MVZ_FIN=[]
def _mv_en(t):
    """(MarginV, x|None) del subtítulo en t SIN la regla de b-roll full. MarginV None = ninguna altura medida para ese tramo."""
    # (29-09) `"mv_zonas": [[t0, t1, mv], …]` — el MarginV por TRAMO de salida (modo de cuadro: full → abajo del
    # cuello, PIP → centro, split → costura). Lo escribe `ugc_dinamico.py --curado`; manda sobre hook/cuerpo/CTA.
    _z=next(((m,x) for a,b,m,x in _MVZ if a<=t<b), None)
    if _z is not None: return _z[0],_z[1]
    if t<_BODY0:            mvv=MV_HOOKONLY or MV_HOOK or MV   # hook
    elif t>=_BODY1:         mvv=MV_HOOK or MV                  # CTA
    else:                   mvv=MV                            # cuerpo
    if mvv is None and _MVZ:
        # (24-10, auditoría X2) el ÚLTIMO subtítulo cae DESPUÉS del fin de la última zona de `mv_zonas` (repro: ad1 t=8,97 / ad4 t=6,53):
        # hereda la última altura medida y queda AVISADO (una vez). Un hueco ENTRE zonas, o antes de la primera, sigue siendo ROJO.
        _ult=max(_MVZ,key=lambda z:z[1])
        if t>=_ult[1]:
            if not _AVISO_MVZ_FIN:
                _AVISO_MVZ_FIN.append(1)
                print(f"  ⚠ subs.py: subtítulo en t={t:.2f}s después del fin de mv_zonas ({_ult[1]:.2f}s): hereda la última altura medida (mv={_ult[2]})")
            return _ult[2],_ult[3]
    return mvv,None
def postag(t,ancho=None):
    """(XC consolidación 17-11, fix 8) `ancho` = ancho REAL del renglón (px a GFS, `_anc_real`): la x (de la zona de 4 o `sub_x`) se
    limita para que el renglón entre entero en 0–1080 (una zona con x=1060 cortaba media frase). x=540 y renglón ≤1080 → sin cambio."""
    mvv,_zx=_mv_en(_t_antes_full(t))
    if mvv is None:   # (22-10 noche, T6) ya no hay y≈1450 por defecto: sin cara/altura medida es ROJO, no un valor inventado
        sys.exit(f"!! ROJO subs.py: el subtítulo en t={t:.2f}s no tiene altura medida (job sin `mv`, `mv_hook` ni `mv_zonas` para ese tramo). "
                 "Se mide la cara (split_aroll --job / ugc_dinamico --curado / `_edicion.json` mv_zonas) o se pide explícito `\"mv\": 470` en el job. "
                 "No se inventa una altura por defecto.")
    _x=_zx if _zx is not None else _SX
    if ancho:
        _h=math.ceil(float(ancho)/2+(CAJA_PAD if CAJA else 0))
        _x=540 if 2*_h>=1080 else min(max(_x,_h),1080-_h)
    return f"\\an2\\pos({_x},{1920-mvv})" + (f"\\fsp{_fsp_ass(GFS):.1f}" if TRACK_PCT else "")
POSTAG=postag(_BODY0)   # (cuerpo) fallback por compatibilidad
# El separador de palabras apaga el tracking SOLO en la barra espaciadora y lo restaura después:
# sin esto, apretar la letra junta también las palabras y el renglón se lee como una sola.
SEP=" " if not TRACK_PCT else f"{{\\fsp0}} {{\\fsp{_fsp_ass(GFS):.1f}}}"
TB=f"\\bord{TEXT_BORD}" if TEXT_BORD!=SBORD else ""   # silueta: \bord0 -> el texto NO lleva contorno (la forma la da la sombra)
lines=[HDR]
REVELA_SECO=bool(J.get("revela_seco")); REVELA=(bool(J.get("revela")) or REVELA_SECO) and not PAL; REVELA_MS=1 if REVELA_SECO else int(J.get("revela_ms",120))   # 21-10 REVELA SECO: \t de 1 ms = la palabra pasa de invisible a visible en su instante, sin fundido
if REVELA and KAR: print("  ⚠ \"revela\" se ignora con karaoke (son excluyentes)")
def cwords(c): return [(disp[j], words[j]["s"]) for j in c if disp[j]]
# (11-10) COLOR POR PALABRA (editor de retoques, `scripts/artifact/aplicar_editor.py`): `"colores": [{"s": <s de la
# palabra en timeline.json>, "color": "amarillo"|"dorado"|"blanco"|"&HBBGGRR"}]`. Se engancha por el TIEMPO de la palabra,
# no por índice: `fix_seq` funde tokens y corre los índices. Sólo la capa nítida (las capas de sombra siguen negras);
# con karaoke, la palabra activa manda (KCOL) y al pasar vuelve a su color. Sin la clave, master.ass byte a byte igual.
_CPAL={"amarillo":"&H00FFFF","dorado":"&H249CE0","blanco":"&HFFFFFF"}
def _acol(c):
    """nombre de la paleta, «&HBBGGRR» o (24-10, H63-V2) «#RRGGBB» → color ASS; antes «#…» se escribía tal cual (inválido)."""
    c=_CPAL.get(str(c).lower(), c)
    s=str(c or "")
    return "&H"+s[5:7]+s[3:5]+s[1:3] if len(s)==7 and s[0]=="#" else c
_COLW={}
for _c in (J.get("colores") or []):
    _cc=_acol(_c.get("color",""))
    if not words or "s" not in _c or not _cc: continue
    _jc=min(range(len(words)), key=lambda j: abs(words[j]["s"]-float(_c["s"])))
    if abs(words[_jc]["s"]-float(_c["s"]))<0.06: _COLW[_jc]=str(_cc).rstrip("&")
    else: print(f"  ⚠ colores: ninguna palabra empieza en {_c['s']} s (se ignora)")
# (V4) el color de `palabras_estilo` se une a `colores` (manda el de `palabras_estilo`); font/escala → `_fse(j)`.
for _j,_d in _PE.items():
    if "color" in _d:
        _cc=_acol(_d["color"])
        if _cc: _COLW[_j]=str(_cc).rstrip("&")
# (17-11, XC P2b) `"colores_zonas": [[t0, t1, color]]` — color del sub por TRAMO, mismo mecanismo que `mv_zonas` (la 1.ª zona que
# contiene el ARRANQUE de la palabra manda; color = nombre de la paleta, «&HBBGGRR» o «#RRGGBB»). Sólo llena las palabras sin color
# propio: manda `palabras_estilo` > `colores` > zona, y la activa del karaoke sigue en el suyo. Regla 17-11: el tramo lo marca quien
# edita por lo que se DICE (quién habla, la frase que se remarca); no hay parámetro de densidad ni cadencia. Sin la clave, igual.
_COZ=[]
for _z in (J.get("colores_zonas") or []):
    _cc=_acol(_z[2]) if len(_z)>2 and _z[2] else None
    if _cc and str(_cc).upper().startswith("&H"): _COZ.append((float(_z[0]),float(_z[1]),str(_cc).rstrip("&")))
    else: print(f"  ⚠ colores_zonas: {_z} sin color válido (paleta {sorted(_CPAL)}, &HBBGGRR o #RRGGBB): se ignora")
for _j,_wz in (enumerate(words) if _COZ else ()):
    _cz=next((c_ for a_,b_,c_ in _COZ if a_<=_wz["s"]<b_), None)
    if _cz and _j not in _COLW: _COLW[_j]=_cz
_PEFS=any(_fse(j)[0] for j in _PE)
def _pint(j,w,kcol=None,k=1.0):
    """palabra j en la capa NÍTIDA: color de `colores`/`palabras_estilo`/`colores_zonas` (o el activo del karaoke `kcol`) + fuente/escala
    (`k` = la activa de karaoke_escala)."""
    a,b=_fse(j,k); col=kcol or (_COLW.get(j) if j in _COLW else None)
    if col is None and not a: return w
    _o=("\\1c"+col+"&" if col else "")+a; _c2=("\\1c&HFFFFFF&" if col else "")+b
    return "{"+_o+"}"+_w(j,w)+"{"+_c2+"}"
def _psh(j,w,k=1.0):
    """palabra j en las capas de SOMBRA: sólo fuente/escala (el color sigue negro)."""
    a,b=_fse(j,k)
    return f"{{{a}}}{_w(j,w)}{{{b}}}" if a else w
def _kesc_pal(j,w,activa,al,col=None,k=None):
    """(XC P2b) karaoke_escala: palabra j en un evento del karaoke (`al` = alfa de la capa, `col` = color en la nítida, None en sombra).
    Activa = ×KESC. Las demás RESERVAN el mismo ancho: clon invisible + palabra a su tamaño + clon invisible, los clones a
    \\fscx e·(k−1)/2 (los dos suman lo que crece) y \\fscy e·k (el alto del renglón no cambia con la activa) → nada se mueve."""
    k=KESC if k is None else k; a,b=_fse(j,k)
    if activa: return "{"+("\\1c"+col+"&" if col else "")+a+"}"+_w(j,w)+"{"+("\\1c&HFFFFFF&" if col else "")+b+"}"
    cl="{\\1a&HFF&\\3a&HFF&"+_fse(j,(k-1)/2.0,k)[0]+"}"+_w(j,w)
    return (cl+"{"+f"\\1a&H{al}&\\3a&H{al}&"+("\\1c"+col+"&" if col else "")+_fse(j,1.0,1.0,True)[0]+"}"+_w(j,w)+cl
            +"{"+f"\\1a&H{al}&\\3a&H{al}&"+("\\1c&HFFFFFF&" if col else "")+b+"}")
_DSR={}
def _kdy(pt,c,k=None):
    """(XC P2b) los clones (×k de alto) agrandan el descendente del renglón y \\an2 lo sube: el \\pos baja eso (la base del renglón
    queda donde la del sub estándar; la activa crece hacia arriba). libass: descendente = \\fs·winDescent/(winAscent+winDescent)·\\fscy."""
    def dr(p):
        if p not in _DSR:
            from fontTools.ttLib import TTFont as _TTd
            _o=_TTd(str(p))["OS/2"]; _DSR[p]=_o.usWinDescent/float(_o.usWinAscent+_o.usWinDescent)
        return _DSR[p]
    ws=[j for j in c if disp[j]]; sp=[GFS*dr(_MF)] if len(ws)>1 else []
    dj=[GFS*_PE.get(j,{}).get("escala",1.0)*dr(_PE[j]["font"][0] if "font" in _PE.get(j,{}) else _MF) for j in ws]
    dy=int(round(max(sp+[(KESC if k is None else k)*x for x in dj])-max(sp+dj)))
    if not dy: return pt
    def _y(m_):
        y=m_.group(2); y=(int(y)+dy) if "." not in y else f"{float(y)+dy:.1f}"
        return f"\\pos({m_.group(1)},{y})"
    return _re.sub(r"\\pos\((-?[\d.]+),(-?[\d.]+)\)",_y,pt,count=1)
_KC=None
def _kc(c):
    """(XC P2b) cuánto crece la activa en el cartel c: KESC, o lo que entra en el cuadro cuando a ×KESC no entra (una palabra larga
    sola o un par pegado que no se parte; el tamaño uniforme GFS no se toca). Los carteles que rozan el ancho útil se miden con
    libass a ×1 (exacto; a ×KESC una palabra larga no cabe en el lienzo de 1080 de la medida) en UNA corrida para toda la pieza."""
    global _KC,_KM
    if _KC is None:
        _KC={}; _nec=[]
        for _c in chunks:
            _m=_REAL.get(_txt_ass(_c))
            if (_m is not None and _m<=_TOPE_M) or (_m is None and _anc_real(_c)<0.9*_BUDG): continue
            _KM,_k0=1.0,_KM; _t1=_txt_ass(_c); _KM=_k0
            _nec.append((tuple(_c),_t1))
        _m1=_medir_libass([t_ for _,t_ in _nec]) if _nec else {}
        for _c,_t1 in _nec:
            _esp=_FSUB.getlength(" ")*_RB*GFS/SUB*max(0,len([j for j in _c if disp[j]])-1)
            _W,_tope=((_m1[_t1]-_esp),_TOPE_M) if _m1.get(_t1) else ((_anc_real(list(_c))-_esp)/KESC,_BUDG)
            if _W<=0 or KESC*_W+_esp<=_tope: continue
            _KC[_c]=max(1.0,int((_tope-_esp)/_W*100)/100.0)
            print(f"  · karaoke_escala: «{_txt(list(_c))}» no entra a ×{KESC:g}: la activa crece ×{_KC[_c]:g}")
    return _KC.get(tuple(c),KESC)
# (11-10, editor de retoques V9c) ENTRADA del subtítulo: cómo aparece cada frase. `"sub_entrada": {"tipo": "fundido"|"sube"|"pop",
# "ms": 30-600}` para toda la pieza y `"sub_entrada_zonas": [[t0, t1, tipo|"corte", ms]]` por tramo (la primera zona que contiene
# el inicio de la frase manda; "corte" = de golpe). Sólo toca los eventos que EMPIEZAN con la frase (sombras + texto + caja de la
# 1.ª palabra): fundido = \fad · sube = \move 56 px + \fad · pop = nace al 65 % y crece. Sin las claves, master.ass byte a byte igual.
_ENT_G=J.get("sub_entrada") if isinstance(J.get("sub_entrada"),dict) else None
_ENT_Z=[(float(z[0]),float(z[1]),str(z[2]),int(z[3]) if len(z)>3 and z[3] else 0) for z in (J.get("sub_entrada_zonas") or [])]
# (22-10 noche, REGLA DURA DURÍSIMA, aviso de la sesión 6ee36c88) la APERTURA del sub existe SÓLO en PALABRA POR ENCUADRE:
# «sube» o «pop». En 1-2 renglones no hay apertura (sólo karaoke/k-bold/revela/revela seco) → rojo, no se renderiza.
_ENT_TIPOS={str(_ENT_G.get("tipo","")) if _ENT_G else ""}|{k for _a,_b,k,_m in _ENT_Z}
_ENT_MAL=sorted(t for t in _ENT_TIPOS-{"","corte"} if not (_PEDIDO_PALABRA and t in ("sube","pop")))
if _ENT_MAL:
    raise SystemExit(f"ROJO sub_entrada {_ENT_MAL}: la apertura del sub va SÓLO en palabra por encuadre (sube/pop); "
                     "en 1-2 renglones usá revela / revela_seco (o karaoke/k-bold en 1 renglón). reglas/SUBS-CARTELES-OVERLAYS.md")
def _ent(t,dmax_ms):
    """(tipo, ms) de la frase que empieza en t, o None (= de golpe, como siempre)."""
    z=next(((k,m) for a,b,k,m in _ENT_Z if a<=t<b), None)
    if z is None and _ENT_G: z=(str(_ENT_G.get("tipo","")),int(_ENT_G.get("ms",0) or 0))
    if z and z[0]=="fundido":   # (22-10 noche, T4) la entrada «fundido» sola se ELIMINA (sin fundido de alfa, nunca): default = «sube» + aviso
        if not globals().get("_AVISO_FUND"): globals()["_AVISO_FUND"]=True; print("  ⚠ sub_entrada «fundido» ya no existe (T4: sin fundido de alfa): se usa «sube» (movimiento)")
        z=("sube",z[1])
    if not z or z[0] not in ("sube","baja","pop","derecha","izquierda"): return None   # V11a: + lados · V21: + «baja» (entra bajando desde arriba)
    ms=z[1] or (_ENT_G or {}).get("ms") or (90 if z[0]=="pop" else 150)   # V11: Pop = 90 ms por defecto (default del MOTOR, no sólo de la página)
    return (z[0],max(30,min(int(ms),int(dmax_ms))))
POP_PCT=94; POP_T0=32; POP_T1=33   # (25-10) POP de la ref: 94 % → 100 % en 1 cuadro (33 ms a 30 fps)
def _shp(pt):
    """(25-10) corre las capas de SOMBRA (SH_DX, SH_DY) respecto de la letra: \\pos y \\move. Sin corrimiento (todos los estilos menos la nube de la ref): idéntico."""
    if not (SH_DX or SH_DY): return pt
    import re as _rs
    pt=_rs.sub(r"\\pos\((-?[\d.]+),(-?[\d.]+)\)",lambda m:f"\\pos({float(m.group(1))+SH_DX:.1f},{float(m.group(2))+SH_DY:.1f})",pt)
    return _rs.sub(r"\\move\((-?[\d.]+),(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)",
                   lambda m:f"\\move({float(m.group(1))+SH_DX:.1f},{float(m.group(2))+SH_DY:.1f},{float(m.group(3))+SH_DX:.1f},{float(m.group(4))+SH_DY:.1f}",pt)
def _con_ent(pt,ent):
    """`pt` (postag) + los tags de la entrada `ent`."""
    if not ent: return pt
    k,ms=ent
    import re as _r2
    m=_r2.search(r"\\pos\((-?\d+),(-?\d+)\)",pt)
    if k=="pop":
        # (25-10, Leandro) POP = el de la REFERENCIA: la palabra ENTERA (letra + sombra, mismas tags en todas las capas) aparece al 94 % UN cuadro y al
        # siguiente al 100 %, desde su centro, SIN fundido ni rebote. En CUADROS (no ms): a 30 fps = 33 ms → el salto va en t=32-33 ms (el 1.er
        # cuadro del evento cae en [0,33) → 94 %, el 2.º ya ≥ 33 → 100 %). \an2 escala desde la base: se compensa subiendo el \pos 3 % del alto
        # de la celda durante ese cuadro (el centro de la letra no se mueve, ref ±0,6 px). Antes: 65 % → 100 % en `ms`.
        tg=f"\\fscx{POP_PCT}\\fscy{POP_PCT}\\t({POP_T0},{POP_T1},\\fscx100\\fscy100)"
        if m:
            x,y=int(m.group(1)),int(m.group(2)); d=int(round((100-POP_PCT)/200.0*1.2*GFS))
            return pt.replace(m.group(0),f"\\move({x},{y-d},{x},{y},{POP_T0},{POP_T1})")+tg
        return pt+tg
    if not m: return pt          # (22-10 noche, T4) sin \pos no hay movimiento posible: seco, nunca \fad
    x,y=int(m.group(1)),int(m.group(2))
    if k in ("derecha","izquierda"):   # V11a: entra deslizándose desde ese lado (160 px); T4: SIN \fad
        return pt.replace(m.group(0),f"\\move({x+(160 if k=='derecha' else -160)},{y},{x},{y},0,{ms})")
    return pt.replace(m.group(0),f"\\move({x},{y+(-56 if k=='baja' else 56)},{x},{y},0,{ms})")   # V21: «baja» parte 56 px más arriba · T4: SIN \fad
# (11-10, editor de retoques V10a) SALIDA del subtítulo: cómo DESAPARECE cada frase (espejo de la entrada). `"sub_salida": {"tipo":
# "fundido"|"baja","ms"}` para toda la pieza y `"sub_salida_zonas": [[t0,t1,tipo|"corte",ms]]` por tramo (la zona que contiene el INICIO
# de la frase manda; "corte" = de golpe). Toca los eventos de la frase que terminan con ella: fundido = \fad(…,ms) · baja = \move 56 px
# hacia abajo en los últimos ms (+ \fad). Si la entrada ya es «sube» (usa el \move) la frase se parte en dos eventos en el corte
# de la salida. Sin las claves, master.ass byte a byte igual.
_SAL_G=J.get("sub_salida") if isinstance(J.get("sub_salida"),dict) else None
_SAL_Z=[(float(z[0]),float(z[1]),str(z[2]),int(z[3]) if len(z)>3 and z[3] else 0) for z in (J.get("sub_salida_zonas") or [])]
def _sal(t,dmax_ms):
    """(tipo, ms) de la salida de la frase que empieza en t, o None (= de golpe, como siempre)."""
    z=next(((k,m) for a,b,k,m in _SAL_Z if a<=t<b), None)
    if z is None and _SAL_G: z=(str(_SAL_G.get("tipo","")),int(_SAL_G.get("ms",0) or 0))
    if z and z[0]=="fundido":
        if not globals().get("_AVISO_FUNDS"): globals()["_AVISO_FUNDS"]=True; print("  ⚠ sub_salida «fundido» ya no existe (T4: sin fundido de alfa): sale de golpe")
        return None
    if not z or z[0] not in ("baja","sube","derecha","izquierda"): return None   # V11a: + lados · V21: + «sube» (sale hacia arriba)
    ms=z[1] or (_SAL_G or {}).get("ms") or 150
    return (z[0],max(30,min(int(ms),int(dmax_ms))))
def _sal_chunk(n0,st,en,PT,PTE):
    """aplica la salida a los eventos `lines[n0:]` de la frase [st,en] (los que terminan con ella)."""
    sal=_sal(st,(en-st)*1000)
    if not sal: return
    import re as _r3
    k,ms=sal; fin=cs(en)
    def _s(x): h,m,s_=x.split(":"); return int(h)*3600+int(m)*60+float(s_)
    def _fad(tg,mm_):
        return tg          # (22-10 noche, T4) las salidas NO llevan fundido de alfa: sólo movimiento (o de golpe)
    def _mov(tg,dt0,dt1):
        p=_r3.search(r"\\pos\((-?\d+),(-?\d+)\)",tg)
        if not p: return None
        x_,y_=int(p.group(1)),int(p.group(2))
        dx_=160 if k=="derecha" else (-160 if k=="izquierda" else 0)   # V11a: salida hacia un lado (sin tocar la «baja»)
        return tg.replace(p.group(0),"\\move(%d,%d,%d,%d,%d,%d)"%(x_,y_,x_+dx_,y_+(0 if dx_ else (-56 if k=="sube" else 56)),dt0,dt1))   # V21: «sube» sale 56 px hacia arriba
    nuevo=[]
    for ln in lines[n0:]:
        m=_r3.match(r"(Dialogue: \d+,)([^,]+),([^,]+),(\w+,(?:renglon_extra)?,0,0,,)\{([^}]*)\}(.*)$",ln,_r3.S)   # V21: + el renglón extra (Name «renglon_extra»)
        if not m or m.group(3)!=fin: nuevo.append(ln); continue
        a=_s(m.group(2)); b=_s(m.group(3)); d=int(round((b-a)*1000)); mm=min(ms,d)
        h1,h2,h3,tags,h5=m.group(1),m.group(2),m.group(3),m.group(5),m.group(6)
        h4=m.group(4)
        if k=="fundido":
            nuevo.append(h1+h2+","+h3+","+h4+"{"+_fad(tags,mm)+"}"+h5); continue
        mv=_mov(tags,d-ms,d)  # t1 puede ser < 0 (evento que nace dentro de la ventana de salida: libass lo recorta)
        if mv is not None:   # baja sin \move previo: un solo evento, el \move arranca en d-mm
            nuevo.append(h1+h2+","+h3+","+h4+"{"+_fad(mv,mm)+"}"+h5); continue
        # baja con la entrada «sube» (\move ya ocupado): se parte en d-mm; el 2.º evento va con PT (sin entrada)
        # V11a: cada mitad dura >= 120 ms y la 1.ª cubre la ENTRADA entera (si la frase es corta, la salida se acorta; sin lugar → sólo fundido)
        # (V11 corrección 1) todo lo de V11a (mitades >= 120 ms, solape de 1 cs) corre SÓLO con LADOS (derecha/izquierda en la entrada o
        # en la salida): con «sube»+«baja» la salida queda como en V10a (master.ass idéntico a antes de V11).
        _lat=k in ("derecha","izquierda") or any(a_!=b_ for a_,b_ in _r3.findall(r"\\move\((-?\d+),-?\d+,(-?\d+),",tags))
        _pm=_r3.search(r"\\move\([^)]*,0,(\d+)\)",tags); _em=int(_pm.group(1)) if _pm else 0
        mm2=min(mm,d-max(_em,120)) if _lat else mm
        if _lat:
            if d<=mm+20 or mm2<120: nuevo.append(h1+h2+","+h3+","+h4+"{"+_fad(tags,min(mm,max(30,d-_em)))+"}"+h5); continue
        elif d<=mm+20: nuevo.append(h1+h2+","+h3+","+h4+"{"+_fad(tags,mm)+"}"+h5); continue
        cut=cs(b-mm2/1000.0)
        t2=tags.replace(PTE,PT) if PTE in tags else tags
        mv2=_mov(t2,0,mm2)
        if mv2 is None: nuevo.append(ln); continue
        # con lados la 1.ª mitad se solapa 1 cs con la 2.ª: `subs_vs_guion.leer_ass` sólo junta eventos del mismo texto que se superponen (si no, lee 2 carteles)
        # V21 (prueba R74): con la entrada «baja» o la salida «sube» (vertical, pero NUEVAS) el solape de 1 cs también va: sin él `subs_vs_guion` lee la frase DOS veces
        # (EXTRA). Las combinaciones viejas (entrada sube + salida baja) quedan idénticas.
        _v21=k=="sube" or any(int(y0_)<int(y1_) for y0_,y1_ in _r3.findall(r"\\move\(-?\d+,(-?\d+),-?\d+,(-?\d+),",tags))
        nuevo.append(h1+h2+","+(cs(b-mm2/1000.0+0.01) if (_lat or _v21) else cut)+","+h4+"{"+tags+"}"+h5)
        nuevo.append(h1+cut+","+h3+","+h4+"{"+_fad(mv2,mm2)+"}"+h5)
    lines[n0:]=nuevo
for ci,c in enumerate(chunks):
    st,en=_SE[ci]          # (08-10) los mismos tiempos de `events`, con la duración mínima del estilo palabra
    dw=cwords(c)
    if not dw: continue
    if _PID:   # PRESETS (28-09): el tramo lo dibuja el preset; el cartel anterior se corta cuando el preset aparece
        if c[0] in _PID: continue
        en=min([en]+[t for t in _PINI if st<t<en])
    full=SEP.join(w for w,_ in dw)
    _dj=[j for j in c if disp[j]]
    fullc=SEP.join(_pint(j,w) for j,(w,_) in zip(_dj,dw)) if (_COLW or _PEFS) else full
    fulls=SEP.join(_psh(j,w) for j,(w,_) in zip(_dj,dw)) if _PEFS else full   # sombras: misma fuente/escala, color negro
    PT=postag(st,_anc_real(c))
    _K=_kc(c) if KESC!=1.0 else 1.0
    if KESC!=1.0: PT=_kdy(PT,c,_K)   # (XC P2b) karaoke_escala: la base del renglón donde la del sub estándar
    PTE=_con_ent(PT,_ent(st,((dw[1][1] if (KAR and len(dw)>1) else en)-st)*1000))   # V9c: PT + la entrada de la frase (= PT sin la clave)
    _n0=len(lines)   # V10a: dónde empiezan los eventos de ESTA frase (para su salida)
    # (29-09, Leandro, FOUNDER GON) «REVELA»: sin karaoke, un solo renglón y cada palabra se «revela» (opacidad 0→1 en
    # REVELA_MS) cuando se dice; las anteriores quedan. Se pide con `"revela": true` en el job. Los tags van por palabra
    # en el texto y en cada capa de sombra (si no, el halo de la palabra todavía no dicha se vería antes).
    # (24-10, H63-V2) `_pw` = cómo se dibuja la palabra: `_pint` en la capa nítida (acento de `colores`/`palabras_estilo`)
    # y `_psh` en las sombras; antes iba la palabra cruda y el acento no salía en REVELA. Sin estilos, master.ass idéntico.
    _rev=(lambda a_fin,_pw=(lambda k_,w_: w_): SEP.join(
        (f"{{\\1a&HFF&\\3a&HFF&\\t({max(0,int((ws_-st)*1000))},{max(0,int((ws_-st)*1000))+REVELA_MS},"
         f"\\1a&H{a_fin}&\\3a&H{a_fin}&)}}{_pw(k_,w_)}") if k_>0 else f"{{\\1a&H{a_fin}&\\3a&H{a_fin}&}}{_pw(k_,w_)}"
        for k_,(w_,ws_) in enumerate(dw))) if REVELA and not KAR else None
    for _b,_bl,_al in (SHADOW_LAYERS if KESC==1.0 else ()):   # capas de sombra nube (negro difuso, de atras hacia el nucleo); karaoke_escala: por palabra (abajo)
        _tl=_rev(_al,lambda k_,w_: _psh(_dj[k_],w_)) if _rev else fulls   # (XC 17-11) `_tl`, no `_txt`: pisaba la función _txt() que usa _anc_real
        lines.append(f"Dialogue: 0,{cs(st)},{cs(en)},Sub,,0,0,,{{{sz}{_shp(PTE)}\\bord{_b}\\shad0\\blur{_bl}\\1c&H000000&\\3c&H000000&\\1a&H{_al}&\\3a&H{_al}&}}{_tl}")
    if KAR:   # layer 1 = crisp text, active word soft yellow, one event per word
        for m,(wm,wsm) in enumerate(dw):
            ws=wsm if m>0 else st
            we=dw[m+1][1] if m+1<len(dw) else en
            if we<=ws: we=ws+0.05
            txt=SEP.join((_pint(_dj[k],wk,KCOL) if k==m else _pint(_dj[k],wk)) for k,(wk,_) in enumerate(dw))
            if KESC!=1.0:   # (XC P2b) la sombra sigue a la activa agrandada → una por palabra activa, con los mismos clones
                for _b,_bl,_al in SHADOW_LAYERS:
                    _stx=SEP.join(_kesc_pal(_dj[k],wk,k==m,_al,k=_K) for k,(wk,_) in enumerate(dw))
                    lines.append(f"Dialogue: 0,{cs(ws)},{cs(we)},Sub,,0,0,,{{{sz}{_shp(PTE if m==0 else PT)}\\bord{_b}\\shad0\\blur{_bl}\\1c&H000000&\\3c&H000000&\\1a&H{_al}&\\3a&H{_al}&}}{_stx}")
                txt=SEP.join(_kesc_pal(_dj[k],wk,k==m,"00",KCOL if k==m else _COLW.get(_dj[k]),k=_K) for k,(wk,_) in enumerate(dw))
            if KCAJA:
                # ⛔ KARAOKE DE CAJA (estilos «4»/«5», 2026-09-23): una capa DEBAJO del texto con la
                # misma línea, todas las palabras transparentes salvo la activa, que lleva la caja.
                # Mismo texto y mismos tags de posición = mismo layout, así que la caja cae exacta.
                # ⛔ 28-09 (Leandro: «es un recuadro… con esquinas redondas»): la capa va con el estilo
                # `KCaja` = la fuente de BLOQUES (ver KFONT) → cada palabra es un rectángulo macizo y
                # el \bord lo agranda con esquinas redondeadas (radio = \bord). Relleno Y contorno del
                # color de la caja. El espacio va FUERA de la caja (tag invisible después de la palabra).
                _inv="\\1a&HFF&\\3a&HFF&\\bord0"
                if KBOLD_ANIM:
                    # MINI-ANIMACIÓN (ver nota junto a KCAJA_PAD más arriba): la caja arranca en
                    # \bord0 (invisible, tamaño 0) y `\t` la anima hasta KCAJA_PAD — crece
                    # simétrica desde el glifo, que es la misma forma que se midió en la
                    # referencia. `_pop` se acota a la duración de la palabra (60 % de ws->we, piso
                    # 30 ms) para que una palabra muy corta no se quede con el pop a mitad de hacer.
                    _pop=max(30,min(KBOLD_POP_MS,int((we-ws)*1000*0.6)))
                    _box=(f"\\1a&H00&\\1c{KCAJA}&\\3a&H00&\\3c{KCAJA}&\\blur0\\bord0"
                          f"\\t(0,{_pop},{KBOLD_POP_ACCEL},\\bord{KCAJA_PAD})")
                else:
                    _box=f"\\1a&H00&\\1c{KCAJA}&\\3a&H00&\\3c{KCAJA}&\\bord{KCAJA_PAD}\\blur0"
                btxt=SEP.join(f"{{{_box if k==m else _inv}{_fse(_dj[k])[0]}}}{_w(_dj[k],wk)}{{{_inv}{_fse(_dj[k])[1]}}}" for k,(wk,_) in enumerate(dw))
                lines.append(f"Dialogue: 1,{cs(ws)},{cs(we)},KCaja,,0,0,,{{{sz}{PTE if m==0 else PT}\\shad0}}{btxt}")
            # ⛔ kbold (Leandro 28-09, captura «TAMBIÉN»): la letra lleva contorno negro MÁS sombra negra
            # sólida corrida abajo-derecha — `\bord4\shad5`, sombra opaca.
            _tsh="\\bord4\\shad5\\4c&H000000&\\4a&H00&" if KCAJA else f"{TB}\\shad0"
            lines.append(f"Dialogue: {2 if KCAJA else 1},{cs(ws)},{cs(we)},Sub,,0,0,,{{{sz}{PTE if m==0 else PT}{_tsh}}}{txt}")
    else:
        lines.append(f"Dialogue: 1,{cs(st)},{cs(en)},Sub,,0,0,,{{{sz}{PTE}{TB}\\shad0}}{_rev('00',lambda k_,w_: _pint(_dj[k_],w_)) if _rev else fullc}")
    if _SAL_G or _SAL_Z: _sal_chunk(_n0,st,en,PT,PTE)   # V10a: salida de la frase (sin las claves no corre)

# (11-10, editor de retoques V21) RENGLÓN EXTRA del subtítulo: `"sub_renglones": [[t0, t1, "arriba"|"abajo", "texto", n]]` (n = a cuántos
# renglones del subtítulo, default 1). Lo agrega Leandro a mano con el «+» del borde de la caja: es texto EXTRA, no voz (el subtítulo de voz
# sigue siendo UN renglón). Se dibuja con el estilo del sub (sombras + texto + caja), pegado arriba o abajo del renglón de voz (a `n` pasos de
# alto de línea) sólo entre t0 y t1, y con la entrada/salida vigentes. Los eventos llevan Name «renglon_extra»: `subs_vs_guion` los salta (no son
# voz) y `sub_un_renglon` los mide aparte (cada uno en UN renglón). Sin la clave `lines` queda igual → master.ass byte a byte igual.
_RX=[(float(r[0]),float(r[1]),str(r[2]),str(r[3]).strip(),int(r[4]) if len(r)>4 and r[4] else 1) for r in (J.get("sub_renglones") or []) if len(r)>3 and str(r[3]).strip() and float(r[1])>float(r[0])]
if _RX:
    import re as _rxm
    for _t0,_t1,_lado,_txt,_nn in sorted(_RX):
        if MAYUS: _txt=_txt.upper()
        _fx=min(GFS,fit_fs(_txt))                                    # entra en UN renglón (si no, achica la letra)
        _pitch=int(round(_fx*1.4+2*CAJA_PAD)) if CAJA else int(round(_fx*1.18))
        _pt=postag(_t0)
        _m=_rxm.search(r"\\pos\((-?\d+),(-?\d+)\)",_pt)
        if not _m: continue
        _pt=_pt.replace(_m.group(0),"\\pos(%s,%d)"%(_m.group(1),int(_m.group(2))+_pitch*max(1,_nn)*(-1 if _lado=="arriba" else 1)))
        _szx=f"\\fs{_fx}" if _fx<SUB else ""
        _ptx=_con_ent(_pt,_ent(_t0,(_t1-_t0)*1000))
        _n0=len(lines)
        for _b,_bl,_al in SHADOW_LAYERS:
            lines.append(f"Dialogue: 0,{cs(_t0)},{cs(_t1)},Sub,renglon_extra,0,0,,{{{_szx}{_shp(_ptx)}\\bord{_b}\\shad0\\blur{_bl}\\1c&H000000&\\3c&H000000&\\1a&H{_al}&\\3a&H{_al}&}}{_txt}")
        lines.append(f"Dialogue: 1,{cs(_t0)},{cs(_t1)},Sub,renglon_extra,0,0,,{{{_szx}{_ptx}{TB}\\shad0}}{_txt}")
        if _SAL_G or _SAL_Z: _sal_chunk(_n0,_t0,_t1,_pt,_ptx)
        print(f"  renglón extra ({_lado}, {_t0:.2f}-{_t1:.2f} s): «{_txt}» fs{_fx}")

# (11-10, editor de retoques V9a) `"ocultar_sub": [[t0,t1],…]` = tramos en que el subtítulo NO se dibuja (un cartel que lo
# anula). Se recortan/parten los eventos ya armados (los del título y de los presets se agregan después: no se tocan).
# Sin la clave, `lines` queda idéntico → master.ass byte a byte igual.
_OCU=[(float(a),float(b)) for a,b in (J.get("ocultar_sub") or []) if float(b)>float(a)]
# (22-10 noche, T3/T6) PANTALLA DIVIDIDA: SIN sub mientras está el cartel. Los carteles que caen sobre un plano `split` (split_modos.json) ocultan
# el sub en la parte que se solapa. Fuentes: sidecar `<edit>/carteles_split.json` ([{"desde","hasta","split":true}]; `split:false` = no oculta) y,
# si no existe, la config `<tanda>/_edicion.json[<pieza>]["cartel"]` (`--desde/--hasta` dentro de `opts`).
def _carteles_cfg():
    out=[]
    _sc=EDIT/"carteles_split.json"
    if _sc.exists():
        try:
            for c in json.load(open(_sc,encoding="utf-8")):
                if c.get("split",True) and "desde" in c and "hasta" in c: out.append((float(c["desde"]),float(c["hasta"])))
            return out
        except Exception as _e: print(f"  ~ carteles_split.json ilegible ({_e})")
    try:
        _r=Path(J.get("root") or EDIT.parent); _ej=_r.parent/"_edicion.json"
        if _ej.exists():
            import re as _rc
            for c in (json.load(open(_ej,encoding="utf-8")).get(_r.name,{}).get("cartel") or []):
                _o=c.get("opts","") if isinstance(c,dict) else ""
                _d=_rc.search(r"--desde\s+([\d.]+)",_o); _h=_rc.search(r"--hasta\s+([\d.]+)",_o)
                if _d and _h: out.append((float(_d.group(1)),float(_h.group(1))))
    except Exception as _e: print(f"  ~ _edicion.json ilegible para los carteles ({_e})")
    return out
try:
    _SPL=[]
    _smp2=EDIT/"split_modos.json"
    if _smp2.exists(): _SPL=[(float(m["t0"]),float(m["t1"])) for m in json.load(open(_smp2,encoding="utf-8")) if m.get("modo")=="split"]
    if _SPL:
        for _c0,_c1 in _carteles_cfg():
            for _s0,_s1 in _SPL:
                _a,_b=max(_c0,_s0),min(_c1,_s1)
                if _b>_a+0.05 and (_a,_b) not in _OCU: _OCU.append((_a,_b)); print(f"  split: sub oculto {_a:.2f}-{_b:.2f} s (cartel sobre pantalla dividida)")
except Exception as _e: print(f"  ~ sub oculto por cartel en split: {_e}")
# (03-11, F1-b «la regla vive en la herramienta») UNA lectura por tramo: un cartel de `_edicion.json` sin fondo propio o eventual APAGA
# el sub mientras está (zonas.sub_oculto, la misma regla que editar.ocultar_sub_carteles). Normalmente el job ya trae esa ventana en
# `ocultar_sub` (con su margen) y acá no cambia nada (master.ass idéntico); si subs.py corre sin pasar por editar.py, la aplica igual.
# Sin scripts/comun/zonas.py en el repo (EDICION_REPO o el checkout principal) → no hace nada (como antes).
try:
    import os as _oz, re as _rz
    sys.path.insert(0, str(Path(_oz.environ.get("EDICION_REPO") or r"C:\Users\user\Downloads\EdicionClaude") / "scripts" / "comun"))
    import zonas as _Zs
    _rz_r=next((p_ for p_ in (EDIT.parent, Path(J.get("root") or EDIT.parent)) if (p_.parent/"_edicion.json").exists()), EDIT.parent); _ej2=_rz_r.parent/"_edicion.json"
    _cl=(json.load(open(_ej2,encoding="utf-8")).get(_rz_r.name,{}).get("cartel") or []) if _ej2.exists() else []
    for _cz in (_cl if isinstance(_cl,list) else []):
        if not isinstance(_cz,dict): continue
        _o=str(_cz.get("opts","")); _d=_rz.search(r"--desde\s+([\d.]+)",_o); _h=_rz.search(r"--hasta\s+([\d.]+)",_o)
        _es=_rz.search(r"--estilo\s+(\S+)",_o); _est=_cz.get("estilo") or (_es.group(1) if _es else "blanca")
        _sp=bool(_rz.search(r"--split\b",_o)) or bool(_cz.get("split"))
        if not (_d and _h) or not _Zs.sub_oculto(_est, eventual=bool(_cz.get("eventual")), con_sub=bool(_cz.get("con_sub")), split=_sp): continue
        _a,_b=float(_d.group(1)),float(_h.group(1))
        if _b>_a and not any(a_<=_a+0.1 and b_>=_b-0.1 for a_,b_ in _OCU):
            _OCU.append((_a,_b)); print(f"  una lectura por tramo: sub oculto {_a:.2f}-{_b:.2f} s (cartel «{_est}» sin fondo/eventual, zonas.sub_oculto)")
except ImportError: pass
except Exception as _e: print(f"  ~ una lectura por tramo (zonas): {_e}")
if _OCU:
    import re as _re
    def _t2s(x): h,m,s_=x.split(":"); return int(h)*3600+int(m)*60+float(s_)
    _nl=[]
    for _ln in lines:
        _m=_re.match(r"(Dialogue: \d+,)([^,]+),([^,]+)(,.*)$", _ln, _re.S) if _ln.startswith("Dialogue:") else None
        if not _m: _nl.append(_ln); continue
        _segs=[(_t2s(_m.group(2)),_t2s(_m.group(3)))]
        for _h0,_h1 in _OCU:
            _sg=[]
            for _a,_b in _segs:
                if _b<=_h0 or _a>=_h1: _sg.append((_a,_b)); continue
                # (22-10 noche) pedazo mínimo 0,08 s (= INVISIBLE_S de subs_vs_guion): con 0,02 un cartel inicial «sin sub» que
                # terminaba a mitad de palabra dejaba 1 cuadro de sub tras el cartel (parpadeo; el gate lo daba INVISIBLE: 162/1710
                # ventanas probadas en 15 piezas → 0 con 0,08). El pedazo descartado lo dice la voz dentro del tramo oculto.
                if _a<_h0-0.08: _sg.append((_a,_h0))
                if _b>_h1+0.08: _sg.append((_h1,_b))
            _segs=_sg
        if _segs==[(_t2s(_m.group(2)),_t2s(_m.group(3)))]: _nl.append(_ln); continue
        for _a,_b in _segs: _nl.append(f"{_m.group(1)}{cs(_a)},{cs(_b)}{_m.group(4)}")
    lines=_nl
# optional on-screen title card (white rounded box, black bold text) on the first clip — ABOVE the face
title=J.get("title")
if title:
    ttxt=title["text"]; tclip=title.get("clip",0); TF=title.get("fs",135)
    takes=tl.get("takes",[])
    t0=next((t["out0"] for t in takes if t.get("i")==tclip),0.0)
    tend=next((t["out1"] for t in takes if t.get("i")==tclip), OUT_END) or OUT_END
    padx=title.get("padx",35); pady=title.get("pady",35); r=title.get("r",28)
    mrg=title.get("margin",14); usable=title.get("usable", 1080-2*mrg-2*padx)
    ASSK=title.get("assk",0.564)   # libass renders Poppins ~0.564x the PIL getbbox width at the same fs
    aw=lambda ft: (ft.getbbox(ttxt)[2]-ft.getbbox(ttxt)[0])*ASSK
    # ALWAYS one line: shrink the font (max = requested) only if the real (libass) width doesn't fit
    tf=ImageFont.truetype(MF,TF)
    if aw(tf)>usable: TF=max(40,int(TF*usable/aw(tf))); tf=ImageFont.truetype(MF,TF)
    wl=[ttxt]; lgap=0
    twp=int(aw(tf))
    gh=tf.getbbox(ttxt)[3]-tf.getbbox(ttxt)[1]; _asc,desc=tf.getmetrics()
    bw=twp+2*padx; bh=len(wl)*gh+(len(wl)-1)*lgap+2*pady; bx=(1080-bw)//2
    # locate the head across the title span so the box never covers the face
    head=1920
    try:
        import cv2
        casc=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
        for tt in [t0+0.3,(t0+tend)/2,tend-0.3]:
            fpn=EDIT/"_face.png"
            subprocess.run(["ffmpeg","-y","-ss",f"{max(0,tt):.2f}","-i",str(EDIT/'av_nosubs.mp4'),"-frames:v","1",str(fpn)],capture_output=True)
            img=cv2.imread(str(fpn))
            if img is None: continue
            Hh,Ww=img.shape[:2]; gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            for (x,y,w,h) in casc.detectMultiScale(gray,1.1,6,minSize=(int(Ww*0.12),int(Ww*0.12))):
                head=min(head,(y-0.35*h)*1920/Hh)   # -0.35h to include forehead/hair
        try: (EDIT/"_face.png").unlink()
        except OSError: pass
    except Exception as e:
        print("face-detect skipped:",e)
    by=int(head-title.get("gap",22)-bh) if head<1920 else title.get("y",240)
    by=max(0,by)   # (22-10 noche, T1) ZONA SEGURA FUERA: ya no hay piso y230; el borde es y=0
    box=(f"m {bx+r} {by} l {bx+bw-r} {by} b {bx+bw} {by} {bx+bw} {by} {bx+bw} {by+r} "
         f"l {bx+bw} {by+bh-r} b {bx+bw} {by+bh} {bx+bw} {by+bh} {bx+bw-r} {by+bh} "
         f"l {bx+r} {by+bh} b {bx} {by+bh} {bx} {by+bh} {bx} {by+bh-r} "
         f"l {bx} {by+r} b {bx} {by} {bx} {by} {bx+r} {by}")
    lines.append(f"Dialogue: 1,{cs(t0)},{cs(tend)},Sub,,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\bord0\\shad0\\p1}}{box}")
    for i,l in enumerate(wl):
        ly=by+pady+gh//2+i*(gh+lgap)+desc//3
        lines.append(f"Dialogue: 2,{cs(t0)},{cs(tend)},Sub,,0,0,,{{\\an5\\pos(540,{ly})\\fs{TF}\\b1\\1c&H000000&\\bord0\\shad0}}{l}")
    print(f"title card: {ttxt!r} lines={len(wl)} box={by}..{by+bh} head_top={int(head)}")
if PRESETS:   # (28-09) estilo propio + eventos del preset en el MISMO master.ass, y sus fuentes a EDIT/fonts
    lines[0]=lines[0].replace("\n\n[Events]", "\n"+_PT.ESTILO+"\n\n[Events]",1)
    _PT.fijar_fuerza(J.get("silueta_fuerza"))   # (29-09) el halo de los presets = el del sub (umbral de contraste)
    try: _PT.fijar_sub(FONT, SUB, 1 if PESO=='Bold' else 0, EDIT)   # 21-10 PISO = SUB: presets nunca menores que el sub
    except Exception as _ex: print(f"   ~ fijar_sub: {_ex}")
    lines+=_PT.eventos(_TRAMOS, words, disp, OUT_END)
    _PT.copiar_fuentes(EDIT/"fonts")
    _PT.exportar_sfx(EDIT)   # (28-09) SFX opcional por preset ("sfx": true) → EDIT/presets_sfx.json; lo mezcla scripts/presets/sfx_presets.py
ass=EDIT/"master.ass"; ass.write_text("\n".join(lines),encoding="utf-8")
print("captions:",len(events),"| uniform fs:",GFS)
assp=ass.as_posix().replace(":","\\:"); fontsdir=(EDIT/"fonts").as_posix().replace(":","\\:")
out=EDIT/"final.mp4"
_BASE=EDIT/"av_nosubs.mp4"
if PRESETS and any(",PresetDetras," in l for l in lines):
    # (29-09) presets con permiso «detrás de cabeza»: se queman DEBAJO de la persona → av_nosubs_detras.mp4
    _rd=subprocess.run([sys.executable,r"C:\Users\user\Downloads\EdicionClaude\scripts\presets\detras_cabeza.py",str(EDIT)],
                       capture_output=True,text=True,encoding="utf-8",errors="replace")
    print(_rd.stdout.rstrip())
    if _rd.returncode!=0: print("DETRAS ERR:\n",_rd.stderr[-1400:]); sys.exit(1)
    _BASE=EDIT/"av_nosubs_detras.mp4"
import os as _os
if _os.environ.get("SUBS_SIN_QUEMAR"):
    # (02-10) ugc-dinámico con Remotion: scripts/remotion/render_ugc.py corre subs.py con PRESETS_META y esta
    # variable → deja master.ass + el meta de los presets (+ av_nosubs_detras si hay presets «detrás») y NO quema:
    # el quemado lo hace Remotion. Sin la variable, nada cambia.
    print("SUBS_SIN_QUEMAR: master.ass escrito, sin quemar (base:", _BASE.name + ")"); sys.exit(0)
r=subprocess.run(["ffmpeg","-y","-i",str(_BASE),
    "-vf",f"subtitles='{assp}':fontsdir='{fontsdir}'",
    # CRF 18 (configurable con "crf" en el job). Probamos subirlo a 14 pensando que la
    # generacion de mas agregaba centelleo, y salio AL REVES: medido en o1 sobre las tres
    # derivas, CRF 14+16 da 1,07 de centelleo contra 1,01 de 18+18, con la misma nitidez.
    # La compresion estaba TAPANDO parte del hervor de bordes. Se queda en 18.
    *venc(J.get("crf",18)),"-pix_fmt","yuv420p","-c:a","copy",str(out)],
    capture_output=True,text=True)
if r.returncode!=0: print("BURN ERR:\n",r.stderr[-1400:]); sys.exit(1)
# El estilo se IMPRIME: es lo que decide si la pieza salió como se pidió, y hasta ahora había que
# deducirlo mirando cinco campos del job. `FONT` acá ya es la familia REAL del TTF quemado.
# el fs que se imprime es el UNIFORME REAL (GFS), no el pedido: con mayúsculas el texto es más
# ancho y el motor achica solo para que el cartel más largo entre en una línea.
_TR=f"tracking {TRACK_PCT:+g} % (\\fsp {_fsp_ass(GFS):.1f}) · " if TRACK_PCT else ""
_KB=f" · caja {'ANIMADA' if KBOLD_ANIM else 'estática'} ({KBOLD_POP_MS}ms accel{KBOLD_POP_ACCEL})" if KCAJA else ""
print(f"estilo: {_EST} · {FONT} fs{GFS}{'' if GFS==SUB else f' (pedido {SUB})'} · bord {SBORD} · "
      f"{'UNA PALABRA en seco · ' if PAL else ''}sombra {SSTYLE or 'off'} · karaoke {'sí' if KAR else 'no'}{f' ×{KESC:g}' if KESC!=1.0 else ''} · "
      f"{'MAYÚSCULAS' if MAYUS else 'sentence-case'} · {_TR}mv {MV if MV is not None else 'zonas'}{_KB}")
print("OK ->",out)
