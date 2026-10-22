# -*- coding: utf-8 -*-
"""BANCO C - ANALIZAR UNA REFERENCIA con Gemma-4-E4B local (sin Gemini): lo que hoy sólo daba Gemini, en el esquema de la verdad.

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c_aplicar.py R68-jj3 [R68-jj4 ...]
        [--video <mp4>] [--planos <json banco B>] [--paso-b <json>] [--paso-a <json>] [--out <dir>] [--cortes]
        [--formas] [--actividad] [--solo tipo,persona,trans,overlays]

Entradas (por defecto las del banco para referencias de R68; para otra referencia se pasan las rutas):
  --planos   planos con quien/composicion/costura/caja: salida de banco_b_quien_comp.py (_banco/B/sistema[_cortes]/<ref>.json)
  --paso-b   transiciones deterministas (transiciones_video.py): _paso-B/<ref>.json
  --paso-a   OCR y overlays del paso A: _paso-A/<ref>.json (sólo los de fuente `ocr`)
Pasos (UNA carga de Gemma, int8, ~13 s; GPU dentro de `with gpu(...)`):
  tipo      (v2 03-10) tipo_imagen del esquema v2 por plano: 3 cuadros recortados al b-roll (banco_c_region) -> letra A-I + «manos o
            POV» con prefijo compartido -> habla_a_camara/persona/manos/pov/producto/render_3d(+estilo)/ilustracion_2d/placa(+medio)
            + toma (selfie/selfie_espejo/sobre_el_hombro). Detalle: sección «v2» más abajo e IMPREVISTOS §5 «Banco C v2»
  bn        blanco y negro por plano (cuadro del medio), una pregunta A/B (--sin-bn = como en producción)
  persona   (v2) SÓLO las preguntas que aplican al tipo: mirada, postura, orientación, sexo, edad, ánimo, tono, toma; desc de
            manos/pov/producto; el a-roll se suaviza (misma persona en toda la referencia)
  trans     segunda lectura de transiciones: candidatos de transiciones_video.candidatos(); por cada uno 6 cuadros del medio contra
            los extremos A y B («¿es mezcla de 1 y 2?», 280 tokens): disolvencia si algún cuadro >= U_MEZCLA
  overlays  grupos de texto del OCR: «flota (edición) / sobre un objeto / subtítulo»; se conservan los que flotan
  formas    (opcional) flecha y círculo por 1 fps, racha >= 2 s: tiene falsos positivos (mirar banco_c_eval2)
  actividad (opcional) una frase de <= 10 palabras por plano
Salida: <out>/<ref>.json en el esquema de la verdad (+ planos[].persona, planos[].actividad y _meta_banco_c con segundos por paso), listo para
  python scripts/verificar/sistema_vs_auditoria.py --carpetas <out> analisis/verdad-referencias
Nada va por nombre de archivo, video ni tiempo.

`analizar_planos(...)` (02-10) es la versión SIN verdad ni rutas de R68 que usa `scripts/analisis/sin_gemini.py`: el video, los
planos, las transiciones, los overlays del OCR, el horizonte (= la duración real, sin tope fijo) y la carpeta de caché son
ARGUMENTOS; no se importa `segunda_lectura` (arrastra Gemini) y el candado de GPU se EXIGE (`gpu_lock.exigir`).
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import CACHE, REFS, SALIDA, VERDAD, cuadro, gpu, hasta_de, recorte, video  # noqa: E402

U_MEZCLA = 0.7
NF_EV = 8             # cuadros por evento (ventana [t-0,2 ; t+dur+0,2])
TOK_EVENTO = 280
RACHA_FORMA = 2
U_FORMA = 0.5

BN_PROMPT = """Es un cuadro de un plano de un anuncio de video. ¿La imagen está en blanco y negro (escala de grises, sin colores)? Un tinte uniforme sepia o cálido NO cuenta como blanco y negro. Respondé SOLO una letra:
A = sí, blanco y negro
B = no, tiene color"""


def imagen(ruta):
    from PIL import Image
    return Image.open(ruta).convert("RGB")


def agrupar(overlays):
    """Une los overlays que son el mismo cartel visto como varias lineas: mismo tiempo (solape >= 60 % del mas corto),
    ambos con texto o ambos sin, y cajas pegadas (hueco vertical <= 0,04 y solape horizontal). -> lista de grupos.
    (Copia de `segunda_lectura.agrupar`: ese modulo arrastra Gemini y la integracion sin Gemini no lo importa.)"""
    grupos = []
    for o in sorted(overlays, key=lambda o: (o["t0"], (o.get("caja") or [0, 0])[1])):
        for g in grupos:
            sol = min(g["t1"], o["t1"]) - max(g["t0"], o["t0"])
            if sol <= 0.6 * min(g["t1"] - g["t0"], o["t1"] - o["t0"]) or bool(g["texto"]) != bool(o.get("texto")):
                continue
            a, b = g["caja"], o["caja"]
            hueco = max(a[1], b[1]) - min(a[3], b[3])
            if hueco <= 0.04 and min(a[2], b[2]) - max(a[0], b[0]) > 0:
                g["caja"] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                g["t0"], g["t1"] = min(g["t0"], o["t0"]), max(g["t1"], o["t1"])
                g["texto"] = (g["texto"] + " / " + o["texto"]) if o.get("texto") else g["texto"]
                g["miembros"].append(o)
                break
        else:
            grupos.append({"t0": o["t0"], "t1": o["t1"], "caja": list(o["caja"]), "texto": o.get("texto") or "",
                           "tipo": o.get("tipo"), "miembros": [o]})
    return grupos


def frames(ref, vpath, tiempos, ancho=540, hilos=4, cache=None):
    """{t: ruta} con un ffmpeg por cuadro (en paralelo; cachea en `cache`/frames, por defecto _banco/C/cache/frames)."""
    tiempos = sorted(set(round(t, 3) for t in tiempos))
    with ThreadPoolExecutor(hilos) as ex:
        rutas = list(ex.map(lambda t: cuadro(ref, t, ancho=ancho, video_path=vpath, cache=cache), tiempos))
    return dict(zip(tiempos, rutas))


def cargar_entradas(ref, a):
    def opt(n, defecto):
        return Path(a[a.index(n) + 1]) if n in a else defecto
    d_planos = opt("--planos", VERDAD / "_banco" / "B" / ("sistema_cortes" if "--cortes" in a else "sistema") / f"{ref}.json")
    planos = json.loads(d_planos.read_text(encoding="utf8"))["planos"]
    pb = json.loads(opt("--paso-b", VERDAD / "_paso-B" / f"{ref}.json").read_text(encoding="utf8"))
    pa = json.loads(opt("--paso-a", VERDAD / "_paso-A" / f"{ref}.json").read_text(encoding="utf8"))
    vpath = opt("--video", video(ref))
    return vpath, planos, pb, pa


# ================================================================================================ v2 (03-10): esquema v2
# tipo_imagen / toma / estilo / persona (mirada, orientación, postura, sexo, edad, ánimo, tono) / desc de manos-pov-producto.
# Vocabulario: scripts/comun/esquema_referencia.py · reglas «CÓMO SE NOMBRA» (reglas/PROMPTS-E-IMAGENES.md § Análisis).
# Varias preguntas sobre las MISMAS imágenes comparten el prefijo (`elegir_prefijo`: plantilla + imágenes UNA vez, cada pregunta
# sólo su texto): el costo de Gemma int8 es proporcional a los tokens (en LOTE con relleno NO baja: medido 03-10, IMPREVISTOS §5).
# Las decisiones son funciones PURAS de las probabilidades (`decidir_tipo`, `decidir_persona`): cada plano guarda `_sondeo` con lo
# preguntado y se recalibra sin GPU; `--sondeo` pregunta TODO en todos los planos.
F3 = (0.25, 0.5, 0.75)
U_MOV_PLACA = 2.0     # diferencia media de gris (0-255) entre los 3 cuadros de una placa: >= -> «animada» (cosas que entran)
UMBRAL = {"real": 0.5, "manos": 0.5, "pov": 0.5, "prod3d": 0.5, "hombro": 0.99}   # recalibrables desde `_sondeo` (una regla, sin casos)
SUAVIZAR_AROLL = ("sexo", "edad", "animo", "tono")   # la persona del a-roll es la MISMA en toda la referencia (mismo set y luz)
U_PROPIO, U_BASE = 0.85, 0.05                        # ánimo/tono: un plano a-roll conserva lo suyo sólo si es un cambio CLARO


def suavizar_aroll(letras_p, son, quien):
    """sexo, edad, ánimo y tono de los planos a-roll = la opción con más probabilidad SUMADA en todos ellos; en ánimo y tono un
    plano conserva su respuesta si la da con >= U_PROPIO y la de la base no llega a U_BASE (un cambio real de ánimo). In place."""
    ks = [k for k in range(len(letras_p)) if quien[k] == "aroll"]
    for c in SUAVIZAR_AROLL:
        kk = [k for k in ks if c in letras_p[k] and son[k].get(c)]
        if len(kk) < 2:
            continue
        tot = {}
        for k in kk:
            for o, v in son[k][c].items():
                tot[o] = tot.get(o, 0.0) + v
        base = max(tot, key=tot.get)
        for k in kk:
            pr = son[k][c]
            propio = max(pr, key=pr.get)
            if c in ("animo", "tono") and propio != base and pr[propio] >= U_PROPIO and pr[base] < U_BASE:
                continue
            letras_p[k][c] = base

# 1ª pregunta = TIPO_V["v1"] de banco_c_gemma_v2 (113/128 en R68 con el vocabulario viejo); acá se traduce al v2
TIPO_V1_A_V2 = {"A": "render_3d", "B": "ilustracion_2d", "C": "persona", "D": "persona", "E": "manos_pov", "F": "producto",
                "G": "placa", "H": "persona", "I": "render_3d"}     # I «otra cosa» = imagen rara/IA -> render 3d (nunca «otro»)
TOMA_DE_LETRA = {"C": "selfie", "D": "selfie_espejo"}

MANOS_POV_PROMPT = """Son cuadros de un plano de un anuncio en video vertical. ¿Qué muestran? Respondé SOLO una letra:
A = close-up de MANOS: las manos de una persona sostienen o usan un objeto y ocupan casi todo el cuadro; no se ve la cara
B = vista en PRIMERA PERSONA de una escena: lo que ven los ojos de quien filma (una pantalla de celular, una bandeja, las piernas, el lugar); las manos son una parte chica o no aparecen
C = se ve la cara de una persona
D = no hay personas ni manos"""
OPC_MP = ["A", "B", "C", "D"]

REAL_PROMPT = """Son cuadros de un plano de un anuncio en video. ¿La imagen es REAL, filmada con una cámara (personas y lugares reales), o GENERADA por computadora (render 3D, ilustración digital, escena de fantasía o hecha con IA: piel de plástico, luz irreal, cosas imposibles)? Respondé SOLO una letra:
A = real, filmada con cámara
B = generada por computadora o IA"""

ESTILO_PROMPT = """Es un cuadro de una imagen generada por computadora en un anuncio. ¿Qué muestra? Respondé SOLO una letra:
A = anatomía médica: oído interno, cerebro, nervios, células, órganos, o un cuerpo o una cabeza translúcidos
B = personas o escenas que parecen reales (render ultrarrealista), aunque sean de fantasía
C = personajes de dibujo animado 3D tipo Pixar (caricatura, ojos grandes)
D = un producto u objeto solo (caja, frasco, sobre) generado en 3D"""
OPC_EST = ["A", "B", "C", "D"]
ESTILO_DE = {"A": "medico", "B": "ultrarrealista", "C": "pixar"}

TOMA_PROMPT = """Es un cuadro de un plano de un anuncio en video. ¿Cómo está tomada la imagen de la persona? Respondé SOLO una letra:
A = selfie: la persona se filma a sí misma con el celular en el brazo extendido
B = selfie frente a un espejo: se ve el celular en la mano de la persona
C = desde atrás del hombro: la cámara está detrás o al costado del hombro de la persona (en un borde se ve un hombro o una nuca fuera de foco)
D = la filma otra persona o una cámara fija
E = no hay persona"""
TOMA_DE = {"A": "selfie", "B": "selfie_espejo", "C": "sobre_el_hombro", "D": None, "E": None}

EDAD_PROMPT = """¿Qué edad aparenta la persona principal de este cuadro? Respondé SOLO una letra:
A = menos de 25 años
B = entre 25 y 35
C = entre 35 y 50
D = entre 50 y 65
E = más de 65
F = no hay persona"""
EDAD_DE = {"A": "18-25", "B": "25-35", "C": "35-50", "D": "50-65", "E": "65+", "F": None}

ANIMO_PROMPT = """¿Qué ánimo muestra la persona principal de este cuadro (cara y cuerpo)? Respondé SOLO una letra:
A = serio
B = preocupado
C = con dolor o molestia
D = cansado
E = frustrado
F = resignado o triste
G = tranquilo
H = sonriente o alegre
I = aliviado
J = no hay persona o no se ve la cara"""
ANIMO_DE = {"A": "serio", "B": "preocupado", "C": "dolorido", "D": "cansado", "E": "frustrado", "F": "resignado",
            "G": "tranquilo", "H": "sonriente", "I": "aliviado", "J": None}

TONO_PROMPT = """¿Cómo es la luz de esta imagen? Respondé SOLO una letra:
A = luz natural de día, clara
B = luz cálida tenue, hogareña
C = luz dorada cálida, de sol bajo
D = luz fría, de consultorio u oficina
E = luz pareja de estudio, fondo liso
F = penumbra, oscura y contrastada"""
TONO_DE = {"A": "luz natural de día", "B": "luz cálida tenue", "C": "luz dorada cálida", "D": "luz fría de consultorio",
           "E": "luz pareja de estudio", "F": "penumbra contrastada"}

# ejemplos AJENOS a las referencias de calibración (el ejemplo se copia literal)
DESC_PROMPT = """Es un cuadro de un plano de un anuncio. En español y en MÁXIMO 18 palabras decí: qué hacen (verbo), el OBJETO principal (qué es, su color, la marca si se lee), sobre qué superficie o en qué lugar, y el fondo si se distingue. Sin adornos y sin nombrar las manos. Ejemplos: «cortando pan casero sobre una tabla de madera clara, cocina de fondo» · «sosteniendo una taza roja de café junto a la ventana, luz de mañana»."""
# manos cuyo objeto es un celular / su pantalla: es la vista de quien filma (POV), no «sólo manos» (CÓMO SE NOMBRA, punto 1)
PANTALLA = r"\b(celular|tel[eé]fono|m[oó]vil|smartphone)\b"

# preguntas por tipo (lo que no aplica no se pregunta: a un render no se le pide mirada ni ánimo; a un close-up de manos, nada)
PREG_PERSONA = ("mirada", "postura", "orient", "sexo", "edad", "animo", "tono", "toma")
PREG_POR_TIPO = {"persona": PREG_PERSONA, "habla_a_camara": PREG_PERSONA, "render_3d": ("postura", "orient", "sexo", "edad"),
                 "producto": ("sexo",)}
TIPOS_DESC = ("manos", "pov", "producto")


def _ids_opciones(tok, opciones):
    ids = [tok(o, add_special_tokens=False).input_ids[0] for o in opciones]
    if len(set(ids)) != len(ids):
        raise ValueError(f"opciones con el mismo primer token: {opciones} -> {ids}")
    return ids


def _lote_inputs(proc, grupo):
    convs = [[{"role": "user", "content": [{"type": "image", "image": im} for im in ims] + [{"type": "text", "text": tx}]}]
             for ims, tx in grupo]
    x = proc.apply_chat_template(convs, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",
                                 padding=True)
    return {k: (v.to("cuda") if hasattr(v, "to") else v) for k, v in x.items()}


def elegir_prefijo(modelo, proc, imagenes, preguntas, max_soft_tokens=140):
    """VARIAS preguntas cerradas sobre las MISMAS imágenes: el prefijo común (plantilla + imágenes) pasa UNA vez por Gemma
    (`use_cache`) y cada pregunta sólo procesa su texto sobre una copia de esa caché. Mismo criterio que `M.elegir` (logits del
    primer token de cada opción). preguntas = [(texto, opciones)] -> [(opcion, {opcion: prob})]."""
    import copy

    import torch
    proc.image_processor.max_soft_tokens = max_soft_tokens
    tok = proc.tokenizer
    xs = [proc.apply_chat_template([{"role": "user", "content": [{"type": "image", "image": im} for im in imagenes]
                                     + [{"type": "text", "text": tx}]}], add_generation_prompt=True, tokenize=True,
                                   return_dict=True, return_tensors="pt") for tx, _ in preguntas]
    ids = [x["input_ids"][0] for x in xs]
    L = min(len(i) for i in ids) - 1
    for i in ids[1:]:
        d = (ids[0][:L] != i[:L]).nonzero()
        if len(d):
            L = int(d[0])
    if len(ids) == 1:
        import banco_c_gemma_modelo as M
        return [M.elegir(modelo, proc, imagenes, preguntas[0][0], preguntas[0][1], max_soft_tokens=max_soft_tokens)]
    x0 = xs[0]
    seq = x0["input_ids"].shape[1]
    pre = {k: (v[:, :L] if torch.is_tensor(v) and v.dim() >= 2 and v.shape[1] == seq else v) for k, v in x0.items()}
    pre = {k: (v.to("cuda") if hasattr(v, "to") else v) for k, v in pre.items()}
    out = []
    with torch.no_grad():
        cache = modelo(**pre, use_cache=True, logits_to_keep=1).past_key_values
        for (tx, opc), x in zip(preguntas, xs):
            s = x["input_ids"].shape[1]
            n = s - L
            kw = {k: v[:, L:].to("cuda") for k, v in x.items()
                  if k != "attention_mask" and torch.is_tensor(v) and v.dim() >= 2 and v.shape[1] == s}
            kw.update(attention_mask=torch.ones((1, s), dtype=x["attention_mask"].dtype, device="cuda"),
                      past_key_values=copy.deepcopy(cache), use_cache=True,
                      cache_position=torch.arange(L, s, device="cuda"), logits_to_keep=1)
            lg = modelo(**kw).logits[0, -1].float()
            p = torch.stack([lg[k] for k in _ids_opciones(tok, opc)]).softmax(0).cpu().tolist()
            out.append((opc[max(range(len(p)), key=p.__getitem__)], dict(zip(opc, [round(v, 4) for v in p]))))
            del kw
    return out


def preguntar_lote(modelo, proc, items, max_nuevos=24, max_soft_tokens=280, lote=4):
    """items = [(imagenes, texto)] -> [texto] (greedy), `lote` por llamada a generate (relleno a la izquierda)."""
    import torch
    tok = proc.tokenizer
    proc.image_processor.max_soft_tokens = max_soft_tokens
    lado, tok.padding_side = tok.padding_side, "left"
    out = []
    try:
        for i in range(0, len(items), lote):
            x = _lote_inputs(proc, items[i:i + lote])
            n_in = x["input_ids"].shape[1]
            with torch.no_grad():
                g = modelo.generate(**x, max_new_tokens=max_nuevos, do_sample=False)
            out += [s.strip() for s in proc.batch_decode(g[:, n_in:], skip_special_tokens=True)]
    finally:
        tok.padding_side = lado
    return out


def movimiento(rutas):
    """Diferencia media de gris (0-255) entre los cuadros más distintos del plano (cuadro ENTERO, 96x170)."""
    import numpy as np
    from PIL import Image
    a = [np.asarray(Image.open(r).convert("L").resize((96, 170)), dtype=np.float32) for r in rutas]
    return round(max(float(np.abs(a[i] - a[j]).mean()) for i in range(len(a)) for j in range(i + 1, len(a))), 2)


def decidir_tipo(letra, quien, pr_mp=None, pr_real=None, pr_est=None, u=None):
    """FUNCIÓN PURA (se recalibra sin GPU): 1ª letra (TIPO_V v1) + preguntas de 2º nivel -> (tipo_imagen v2, toma, estilo)."""
    u = dict(UMBRAL, **(u or {}))
    tipo, toma, estilo = TIPO_V1_A_V2[letra], TOMA_DE_LETRA.get(letra), None
    if tipo == "manos_pov":
        tipo = "pov" if pr_mp and pr_mp["B"] > pr_mp["A"] else "manos"
    elif tipo == "persona" and quien != "aroll":
        if pr_real and pr_real["B"] >= u["real"]:                    # 3D con personajes = render 3d ultrarrealista
            tipo, toma, estilo = "render_3d", None, "ultrarrealista"
        elif pr_mp and pr_mp["A"] >= u["manos"]:                     # no se ve la cara: close-up de manos
            tipo, toma = "manos", None
        elif pr_mp and pr_mp["B"] >= u["pov"]:
            tipo, toma = "pov", None
    if tipo == "render_3d" and estilo is None and pr_est:
        if pr_est["D"] >= u["prod3d"]:                               # producto generado en 3D que gira = producto
            tipo = "producto"
        else:
            estilo = ESTILO_DE[max("ABC", key=lambda k: pr_est[k])]
    if tipo == "persona" and quien == "aroll":
        tipo = "habla_a_camara"
    return tipo, toma, estilo


def _femenino(adj):
    return adj[:-1] + "a" if adj and adj.endswith("o") else adj


def decidir_persona(tipo, r, bn=None):
    """FUNCIÓN PURA: letras de las preguntas de persona -> dict persona + orientación v2 (frente/perfil/no_mira_a_camara)."""
    from banco_c_gemma_v2 import PERSONA_MAP, PERSONA_MAP2
    pe = {}
    if "mirada" in r:
        pe["mirada"] = PERSONA_MAP["mirada"][r["mirada"]]
    if "postura" in r:
        pe["postura"] = PERSONA_MAP["postura"][r["postura"]]
    if "orient" in r:
        pe["orient"] = PERSONA_MAP2["orient"][r["orient"]]
    if "sexo" in r:
        pe["sexo"] = {"A": "hombre", "B": "mujer", "C": None}[r["sexo"]]
    if "edad" in r:
        pe["edad"] = EDAD_DE[r["edad"]]
    if "animo" in r:
        a = ANIMO_DE[r["animo"]]
        pe["animo"] = _femenino(a) if pe.get("sexo") == "mujer" else a
    if "tono" in r:
        pe["tono"] = "blanco y negro" if bn else TONO_DE[r["tono"]]
    o = pe.get("orient")
    if tipo == "render_3d":         # en un render el «de perfil» se queda; no se le agrega «no mira a cámara»
        orientacion = o if o in ("frente", "perfil") else None
    elif o == "perfil":
        orientacion = "perfil"
    elif o == "frente" and pe.get("mirada") is not False:
        orientacion = "frente"
    elif o is None and pe.get("mirada") is None:
        orientacion = None
    else:                           # de espaldas, o de frente sin mirar al lente: «no mira a cámara» (nunca «diagonal»)
        orientacion = "no_mira_a_camara"
    pe["orientacion"] = orientacion
    return pe


def _limpiar_desc(s):
    import re
    s = re.split(r"[\n]", s.strip())[0].strip().strip("«»\"'.· ")
    s = re.sub(r"^(las |unas )?manos (de una persona )?", "", s, flags=re.I)
    return s[:1].lower() + s[1:] if s else s


def desc_de(tipo, txt):
    from scripts.comun.esquema_referencia import PREFIJO_MANOS
    txt = _limpiar_desc(txt)
    return {"manos": f"{PREFIJO_MANOS} {txt}", "pov": f"POV: {txt}", "producto": f"producto: {txt}"}.get(tipo, txt)


def p_tipo_persona(M, modelo, proc, ref, vpath, planos, hasta, regiones, t, cache=None, con_bn=True, con_persona=True,
                   sondeo=False):
    """tipo_imagen v2 + toma + estilo + medio de placa (+ bn) + persona + desc. `sondeo` = TODAS las preguntas en TODOS los planos
    (guarda `_sondeo` con las probabilidades para recalibrar `decidir_*` sin GPU)."""
    from banco_c_gemma_v2 import PERSONA_Q, PERSONA_Q2, SEXO_PROMPT, TIPO_OPC, TIPO_V
    n = len(planos)
    with t("frames_tipo"):
        ts = [[round(p["t0"] + f * (min(p["t1"], hasta) - p["t0"]), 3) for f in F3] for p in planos]
        fr = frames(ref, vpath, [x for v in ts for x in v], cache=cache)
        llenos = [[fr[x] for x in v] for v in ts]
        mov = [movimiento(rr) for rr in llenos]
        rutas = [[recorte(r, reg["caja"], cache=cache) for r in rr] if reg["modo"] == "recorte" else rr
                 for rr, reg in zip(llenos, regiones)]
        ims3 = [[imagen(r) for r in rr] for rr in rutas]
        ims1 = [[x[1]] for x in ims3]                       # el cuadro del medio (del b-roll si el plano es compuesto)
    quien = [p.get("quien") for p in planos]
    son = [{"mov": mov[k]} for k in range(n)]
    # bloque 1 (3 cuadros, prefijo compartido): tipo + manos/pov SIEMPRE juntas (la de 2º nivel cuesta sólo su texto; pedirla
    # aparte, sólo donde hace falta, repetiría el prefijo de 3 imágenes = más caro). REAL_PROMPT («¿real o generada?») NO va:
    # en R68 dio 0,73-0,9999 de «generada» a personas reales igual que a los renders (17 planos persona -> render; IMPREVISTOS §5)
    p3 = [(TIPO_V["v1"], TIPO_OPC), (MANOS_POV_PROMPT, OPC_MP)]
    with t("gemma_tipo"):
        r3 = [elegir_prefijo(modelo, proc, x, p3, 140) for x in ims3]
    letras = [r[0][0] for r in r3]
    pre = [decidir_tipo(letras[k], quien[k], r3[k][1][1]) for k in range(n)]
    # bloque 2 (cuadro del medio, prefijo compartido): estilo del render + bn + las preguntas de persona que aplican al tipo
    qs = {"mirada": PERSONA_Q["mirada"], "postura": PERSONA_Q["postura"], "orient": PERSONA_Q2["orient"],
          "sexo": (SEXO_PROMPT, ["A", "B", "C"]), "edad": (EDAD_PROMPT, list("ABCDEF")),
          "animo": (ANIMO_PROMPT, list("ABCDEFGHIJ")), "tono": (TONO_PROMPT, list("ABCDEF")), "toma": (TOMA_PROMPT, list("ABCDE")),
          "estilo": (ESTILO_PROMPT, OPC_EST), "bn": (BN_PROMPT, ["A", "B"])}
    res, letras_p = [], []
    with t("gemma_persona"):
        for k in range(n):
            tipo0 = pre[k][0]
            campos = (["estilo"] if tipo0 == "render_3d" or sondeo else []) + (["bn"] if con_bn else [])
            if con_persona:
                campos += [c for c in (PREG_PERSONA if sondeo else PREG_POR_TIPO.get(tipo0, ())) if c not in campos]
            rr = elegir_prefijo(modelo, proc, ims1[k], [qs[c] for c in campos], 140) if campos else []
            lp = {c: op for c, (op, _) in zip(campos, rr)}
            son[k].update({c: pr for c, (_, pr) in zip(campos, rr)})
            tipo, toma, estilo = decidir_tipo(letras[k], quien[k], r3[k][1][1], None, son[k].get("estilo"))
            x = {"tipo_imagen": tipo, "_pr_tipo": max(r3[k][0][1].values()), "_letra": letras[k]}
            if toma:
                x["toma"] = toma
            if estilo:
                x["estilo"] = estilo
            if tipo == "placa":
                x["medio"] = "animada" if mov[k] >= U_MOV_PLACA else "foto"
            if con_bn:
                x.update(bn=son[k]["bn"]["A"] > 0.5, _pr_bn=son[k]["bn"]["A"])
            res.append(x)
            letras_p.append({c: v for c, v in lp.items() if c in PREG_POR_TIPO.get(tipo, ())})
    son = [dict(s, tipo=r[0][1], mp=r[1][1]) for s, r in zip(son, r3)]
    if con_persona:
        k_de = [k for k in range(n) if res[k]["tipo_imagen"] in TIPOS_DESC or (sondeo and quien[k] != "aroll")]
        with t("gemma_desc"):
            txt = preguntar_lote(modelo, proc, [([ims3[k][1]], DESC_PROMPT) for k in k_de], max_nuevos=32, max_soft_tokens=280)
        for k, s in zip(k_de, txt):
            son[k]["desc_txt"] = s
        cerrar_persona(res, letras_p, son, quien)
    for k in range(n):                  # probabilidades de lo preguntado: `decidir_*` se recalibra sin GPU (`--redecidir`)
        res[k]["_sondeo"] = son[k]
    return res


def cerrar_persona(res, letras_p, son, quien):
    """FUNCIÓN PURA (in place sobre `res`): suavizado del a-roll -> persona / toma / desc de cada plano."""
    import re
    suavizar_aroll(letras_p, son, quien)
    for k, x in enumerate(res):
        tipo = x["tipo_imagen"]
        if tipo == "manos" and re.search(PANTALLA, son[k].get("desc_txt") or "", re.I):
            tipo = x["tipo_imagen"] = "pov"     # pantalla de celular con contenido = vista en 1.ª persona, no «sólo manos» (reglas)
        if tipo in PREG_POR_TIPO:
            x["persona"] = decidir_persona(tipo, {c: v for c, v in letras_p[k].items() if c != "toma"}, x.get("bn"))
            tm = TOMA_DE.get(letras_p[k].get("toma"))
            if tm == "sobre_el_hombro" and son[k]["toma"]["C"] < UMBRAL["hombro"]:
                tm = None                       # sin caso en R68 para calibrar: sólo si lo dice casi seguro (IMPREVISTOS §5)
            if tipo in ("persona", "habla_a_camara") and tm and not x.get("toma"):
                x["toma"] = tm                  # la 1ª letra (selfie / espejo) manda; la pregunta suma «sobre el hombro»
        if tipo in TIPOS_DESC and son[k].get("desc_txt"):
            x["desc"] = desc_de(tipo, son[k]["desc_txt"])


def redecidir(carpeta, u=None):
    """`--redecidir <carpeta>`: rehace tipo/toma/estilo/medio de placa/persona/desc desde `_sondeo` (SIN GPU) con los umbrales
    actuales (o `u`); para recalibrar. Las preguntas de persona que no se hicieron (dependían del tipo de la corrida) quedan sin dato."""
    for f in sorted(Path(carpeta).glob("R*.json")):
        d = json.loads(f.read_text(encoding="utf8"))
        pl = d["planos"]
        quien = [p.get("quien") for p in pl]
        son = [p.get("_sondeo") or {} for p in pl]
        res, letras_p = [], []
        for p, s in zip(pl, son):
            for k in ("tipo_imagen", "toma", "estilo", "persona", "orientacion", "desc"):
                p.pop(k, None)
            if p.get("medio") in ("animada", "foto") and "tipo" in s:
                p.pop("medio")
            if not s.get("tipo"):
                res.append(p)
                letras_p.append({})
                continue
            tipo, toma, estilo = decidir_tipo(max(s["tipo"], key=s["tipo"].get), p.get("quien"), s.get("mp"), s.get("real"),
                                              s.get("estilo"), u)
            p.update({"tipo_imagen": tipo, **({"toma": toma} if toma else {}), **({"estilo": estilo} if estilo else {})})
            if tipo == "placa":
                p["medio"] = "animada" if s.get("mov", 0) >= U_MOV_PLACA else "foto"
            res.append(p)
            letras_p.append({c: max(s[c], key=s[c].get) for c in PREG_POR_TIPO.get(tipo, ()) if s.get(c)})
        cerrar_persona([p for p in res], letras_p, son, quien)
        for p in res:
            if (p.get("persona") or {}).get("orientacion"):
                p["orientacion"] = p["persona"]["orientacion"]
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
        print(f.name, "redecidido", flush=True)


def p_actividad(M, modelo, proc, ref, vpath, planos, hasta, t, cache=None):
    from banco_c_gemma_v2 import ACT_PROMPT
    with t("frames_actividad"):
        tiempos = []
        for p in planos:
            a, b = p["t0"], min(p["t1"], hasta)
            tiempos += [a + f * (b - a) for f in (0.25, 0.5, 0.75)]
        fr = frames(ref, vpath, tiempos, cache=cache)
    out = []
    with t("gemma_actividad"):
        for p in planos:
            a, b = p["t0"], min(p["t1"], hasta)
            ims = [imagen(fr[round(a + f * (b - a), 3)]) for f in (0.25, 0.5, 0.75)]
            txt, _ = M.preguntar(modelo, proc, ims, ACT_PROMPT.format(n=3), max_nuevos=22, max_soft_tokens=70)
            out.append(txt)
    return out


def p_trans(M, modelo, proc, ref, vpath, planos, hasta, trans_base, t, cache=None):
    import transiciones_video as TV
    from banco_c_gemma_v2 import MEZCLA3_PROMPT
    with t("candidatos_transicion"):
        cands = TV.candidatos(str(vpath), planos)["candidatos"]
        cands = [c for c in cands if c["t"] < hasta]
    with t("frames_trans"):
        ventanas = []
        for c in cands:
            d = max(c.get("dur") or 0.4, 0.1)
            a, b = max(c["t"] - 0.2, 0.0), c["t"] + d + 0.2
            ventanas.append([round(a + (b - a) * k / (NF_EV - 1), 3) for k in range(NF_EV)])
        fr = frames(ref, vpath, [x for v in ventanas for x in v], ancho=360, cache=cache)
    nuevas, detalle = [], []
    with t("gemma_trans"):
        for c, v in zip(cands, ventanas):
            A, B = imagen(fr[v[0]]), imagen(fr[v[-1]])
            ps = []
            for tt in v[1:-1]:
                _, pr = M.elegir(modelo, proc, [A, B, imagen(fr[tt])], MEZCLA3_PROMPT, ["A", "B"], max_soft_tokens=TOK_EVENTO)
                ps.append(round(pr["A"], 3))
            detalle.append({"t": c["t"], "origen": c["origen"], "p_mezcla": ps})
            if max(ps) >= U_MEZCLA and not any(abs(c["t"] - x["t"]) <= 0.4 for x in trans_base + nuevas):
                nuevas.append({"t": c["t"], "tipo": "disolvencia", "dur": c.get("dur"), "fuente": "banco_c_gemma"})
    return nuevas, detalle


def p_overlays(M, modelo, proc, ref, vpath, ocr, hasta, t, cache=None):
    """`ocr` = overlays con texto y caja [{t0,t1,texto,caja,tipo,fuente}] (del OCR o de los elementos de eventos_video); sólo
    los de `fuente` ocr/eventos con caja. Gemma decide si flotan (A: edición), están sobre un objeto (B) o son subtítulo (C)."""
    from PIL import ImageDraw

    from banco_c_gemma_v2 import OV_PROMPT
    ov = [o for o in ocr if o.get("fuente") in ("ocr", "eventos") and o.get("caja") and o["t0"] < hasta]
    grupos = agrupar(ov)
    with t("frames_overlays"):
        fr = frames(ref, vpath, [(g["t0"] + g["t1"]) / 2 for g in grupos], cache=cache)
    out, det = [], []
    with t("gemma_overlays"):
        for g in grupos:
            im = imagen(fr[round((g["t0"] + g["t1"]) / 2, 3)])
            w, h = im.size
            x0, y0, x1, y1 = g["caja"]
            rec = im.crop((int(max(x0 * w - 0.10 * w, 0)), int(max(y0 * h - 0.05 * h, 0)), int(min(x1 * w + 0.10 * w, w)),
                           int(min(y1 * h + 0.05 * h, h))))
            ImageDraw.Draw(im).rectangle([x0 * w - 4, y0 * h - 4, x1 * w + 4, y1 * h + 4], outline=(255, 0, 0), width=4)
            op, pr = M.elegir(modelo, proc, [im, rec], OV_PROMPT.format(txt=g["texto"] or "sin texto: gráfico"), ["A", "B", "C"],
                              max_soft_tokens=280)
            det.append({"t0": g["t0"], "t1": g["t1"], "texto": g["texto"], "op": op, "pr": pr})
            if op == "A":
                for m in g["miembros"]:
                    out.append(dict(m, fuente="banco_c_gemma"))
    return out, det


def p_formas(M, modelo, proc, ref, vpath, hasta, t, cache=None):
    import subprocess

    from banco_c_gemma_v2 import CIRCULO_PROMPT, FLECHA_PROMPT
    d = (Path(cache) if cache else CACHE) / "fps1" / f"{ref}_apl"
    d.mkdir(parents=True, exist_ok=True)
    with t("frames_formas"):
        if not list(d.glob("f_*.jpg")):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", f"{hasta:.2f}", "-i", str(vpath), "-an", "-vf",
                            "fps=1,scale=540:-2:flags=area", "-q:v", "3", str(d / "f_%05d.jpg")], check=True)
    pf, pc = {}, {}
    with t("gemma_formas"):
        for i, r in enumerate(sorted(d.glob("f_*.jpg"))):
            im = [imagen(r)]
            pf[i] = M.elegir(modelo, proc, im, FLECHA_PROMPT, ["A", "B"], max_soft_tokens=280)[1]["A"]
            pc[i] = M.elegir(modelo, proc, im, CIRCULO_PROMPT, ["A", "B"], max_soft_tokens=280)[1]["A"]
    out = []
    for tipo, pp in (("flecha", pf), ("circulo", pc)):
        cur = []
        for tt in sorted(pp) + [10 ** 9]:
            if tt < 10 ** 9 and pp[tt] >= U_FORMA and (not cur or tt - cur[-1] <= 1):
                cur.append(tt)
                continue
            if len(cur) >= RACHA_FORMA:
                out.append({"t0": cur[0], "t1": cur[-1] + 1.0, "tipo": tipo, "texto": None, "caja": None, "fuente": "banco_c_gemma"})
            cur = [tt] if tt < 10 ** 9 and pp[tt] >= U_FORMA else []
    return out


class Reloj:
    def __init__(self):
        self.s = {}

    def __call__(self, k):
        r = self

        class _C:
            def __enter__(s):
                s.t0 = time.perf_counter()

            def __exit__(s, *a):
                r.s[k] = round(r.s.get(k, 0.0) + time.perf_counter() - s.t0, 1)
        return _C()


def analizar_planos(M, modelo, proc, ref, vpath, planos, trans_base, overlays_ocr, hasta, solo, cache=None,
                    cortes_falsos=None, con_bn=True, sondeo=False):
    """Gemma sobre UNA referencia desde argumentos (sin verdad, sin rutas de R68, sin tope fijo: `hasta` = duración real).
    DENTRO de `with gpu(...)`. -> dict en el esquema de la verdad v2: planos[].tipo_imagen (v2) / toma / estilo / medio (sólo placa:
    animada|foto) / bn / persona {mirada, postura, orient, orientacion, sexo, edad, animo, tono} / orientacion / desc (manos, pov,
    producto), transiciones, overlays, _meta_banco_c. «persona» en `solo` exige «tipo» (las preguntas dependen del tipo)."""
    from scripts.comun import gpu_lock
    gpu_lock.exigir("banco C gemma")
    solo = set(solo)
    if "persona" in solo:
        solo.add("tipo")
    planos = [dict(p, t1=min(p["t1"], hasta)) for p in planos if p["t0"] < hasta]
    t = Reloj()
    out = {"ref": ref, "planos": [dict(p) for p in planos], "transiciones": list(trans_base or []),
           "cortes_falsos_scene": list(cortes_falsos or []), "overlays": []}
    meta = {"pasos": sorted(solo), "version_tipo_persona": "v2-03-10"}
    regiones = None
    if "tipo" in solo:
        from banco_c_region import region_planos
        with t("region"):
            regiones = region_planos(vpath, planos, hasta)
        r = p_tipo_persona(M, modelo, proc, ref, vpath, planos, hasta, regiones, t, cache=cache, con_bn=con_bn,
                           con_persona="persona" in solo, sondeo=sondeo)
        for p, x in zip(out["planos"], r):
            p.update({k: v for k, v in x.items() if not k.startswith("_") or k in ("_pr_tipo", "_letra", "_mov", "_sondeo")})
            if x.get("persona"):
                p["orientacion"] = x["persona"].get("orientacion")
                if p["orientacion"] is None:
                    del p["orientacion"]
    if "actividad" in solo:
        for p, x in zip(out["planos"], p_actividad(M, modelo, proc, ref, vpath, planos, hasta, t, cache=cache)):
            p["actividad"] = x
    if "trans" in solo:
        nuevas, det = p_trans(M, modelo, proc, ref, vpath, planos, hasta, out["transiciones"], t, cache=cache)
        out["transiciones"] = sorted(out["transiciones"] + nuevas, key=lambda x: x["t"])
        meta["trans_detalle"] = det
    if "overlays" in solo:
        ov, det = p_overlays(M, modelo, proc, ref, vpath, overlays_ocr or [], hasta, t, cache=cache)
        out["overlays"] += ov
        meta["overlays_detalle"] = det
    if "formas" in solo:
        out["overlays"] += p_formas(M, modelo, proc, ref, vpath, hasta, t, cache=cache)
    out["overlays"].sort(key=lambda o: o["t0"])
    meta["segundos"] = t.s
    meta["segundos_gemma_y_frames"] = round(sum(t.s.values()), 1)
    out["_meta_banco_c"] = meta
    return out


def analizar(M, modelo, proc, ref, a):
    solo = set(a[a.index("--solo") + 1].split(",")) if "--solo" in a else {"tipo", "persona", "trans", "overlays"}
    if "--formas" in a:
        solo.add("formas")
    if "--actividad" in a:
        solo.add("actividad")
    vpath, planos, pb, pa = cargar_entradas(ref, a)
    hasta = hasta_de(ref) if ref in REFS else 150.0     # (modo del banco sobre R68; la integración NO pasa por acá)
    return analizar_planos(M, modelo, proc, ref, vpath, planos, pb.get("transiciones") or [], pa.get("overlays") or [],
                           hasta, solo, cortes_falsos=pb.get("cortes_falsos_scene") or [], con_bn="--sin-bn" not in a,
                           sondeo="--sondeo" in a)


# ------------------------------------------------------------------------------------- evaluación (SÓLO R68, con la verdad)
def evaluar(carpeta, refs=None):
    """Puntúa una salida de este script contra la verdad v2 de R68 (tipo y manos_desc con el comparador; persona con los campos
    que DICE el .md (`banco_b_persona.VERDAD_MD`); sexo y edad contra la `desc` de la verdad; estilo y toma contra la verdad;
    consistencia del ánimo entre planos a-roll contiguos). Un campo que falta cuenta como fallo. -> dict."""
    import re
    import unicodedata
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
    import sistema_vs_auditoria as SVA
    from banco_b_persona import VERDAD_MD
    carpeta = Path(carpeta)
    refs = refs or [r for r in REFS if (carpeta / f"{r}.json").exists()]
    Mh = re.compile(r"\b(hombre|medico|doctor|anciano|abuelo|obrero|chico|joven|senor|varon)\b")
    Fm = re.compile(r"\b(mujer|medica|doctora|abuela|chica|senora)\b")
    c = {k: [0, 0] for k in ("tipo", "manos_desc", "mirada", "orient", "postura", "sexo", "edad", "estilo", "toma", "animo_aroll",
                             "medio_placa")}
    fallos, segs = [], {}

    def nota(k, ok, txt):
        c[k][1] += 1
        c[k][0] += bool(ok)
        if not ok:
            fallos.append(f"{k}: {txt}")
    for ref in refs:
        s = json.loads((carpeta / f"{ref}.json").read_text(encoding="utf8"))
        v = json.loads((VERDAD / f"{ref}.json").read_text(encoding="utf8"))
        m = SVA.medir(s, v)
        for k in ("tipo", "manos_desc"):
            c[k][0] += m[k]["num"]
            c[k][1] += m[k]["den"]
            fallos += [f"{k} {ref[-3:]} {x}" for x in m[k]["fallos"]]
        me = s.get("_meta_banco_c", {}).get("segundos", {})
        segs[ref[-3:]] = round(sum(x for k, x in me.items() if k in ("region", "frames_tipo") or k.startswith("gemma_tipo")
                                   or k in ("gemma_persona", "gemma_desc")), 1)
        sp, vp = s["planos"], v["planos"]
        for r, k, campo, val in VERDAD_MD:
            if r == ref:
                pe = (sp[k].get("persona") or {}) if k < len(sp) else {}
                nota(campo, pe.get(campo) == val, f"{ref[-3:]} k{k} verdad={val} sis={pe.get(campo)}")
        for k, q in enumerate(vp):
            if k >= len(sp) or q["t0"] >= hasta_de(ref):
                continue
            pe = sp[k].get("persona") or {}
            d = unicodedata.normalize("NFKD", q["desc"].lower()).encode("ascii", "ignore").decode()
            h, f = bool(Mh.search(d)), bool(Fm.search(d))
            if h != f:
                nota("sexo", pe.get("sexo") == ("hombre" if h else "mujer"), f"{ref[-3:]} {q['t0']} sis={pe.get('sexo')} | {q['desc'][:40]}")
            ed = re.search(r"~\s?(\d\d)", d)
            if ed and q["tipo_imagen"] in ("persona", "habla_a_camara", "render_3d"):
                e, rng = int(ed.group(1)), pe.get("edad") or ""
                lo, hi = (int(x) for x in (rng.replace("+", "-99").split("-")[:2])) if rng else (0, -1)
                nota("edad", lo - 3 <= e <= hi + 3, f"{ref[-3:]} {q['t0']} verdad~{e} sis={rng}")
            if q.get("estilo"):
                nota("estilo", sp[k].get("estilo") == q["estilo"], f"{ref[-3:]} {q['t0']} verdad={q['estilo']} sis={sp[k].get('estilo')}")
            if q.get("toma") or sp[k].get("toma"):
                nota("toma", sp[k].get("toma") == q.get("toma"), f"{ref[-3:]} {q['t0']} verdad={q.get('toma')} sis={sp[k].get('toma')}")
            if q["tipo_imagen"] == "placa" and q.get("medio"):
                nota("medio_placa", sp[k].get("medio") == q["medio"], f"{ref[-3:]} {q['t0']} verdad={q['medio']} sis={sp[k].get('medio')}")
        ar = [p for p in sp if p.get("quien") == "aroll" and (p.get("persona") or {}).get("animo")]
        for a, b in zip(ar, ar[1:]):
            nota("animo_aroll", a["persona"]["animo"] == b["persona"]["animo"],
                 f"{ref[-3:]} {a['t0']}->{b['t0']} {a['persona']['animo']}/{b['persona']['animo']}")
    return {"carpeta": str(carpeta), **{k: f"{a}/{b}" for k, (a, b) in c.items()}, "segundos_tipo_persona": segs, "fallos": fallos}


def prueba_lote(ref, planos_json):
    """`--prueba-lote <ref> <planos.json>`: misma pregunta uno por uno (`M.elegir`) y en lote (`elegir_lote`) -> tiempos y diferencia de
    probabilidades (para fijar que el lote no cambia las respuestas). Dentro de `with gpu(...)`."""
    import banco_c_gemma_modelo as M
    import torch
    from banco_c_gemma_v2 import PERSONA_Q, TIPO_OPC, TIPO_V
    pl = json.loads(Path(planos_json).read_text(encoding="utf8"))["planos"]
    with gpu("banco_c prueba lote " + ref):
        modelo, proc, _ = M.cargar(verbose=False)
        ts = [[round(p["t0"] + f * (p["t1"] - p["t0"]), 3) for f in F3] for p in pl]
        fr = frames(ref, video(ref), [x for v in ts for x in v])
        ims3 = [[imagen(fr[x]) for x in v] for v in ts]
        M.elegir(modelo, proc, ims3[0], TIPO_V["v1"], TIPO_OPC, max_soft_tokens=140)
        from banco_c_gemma_v2 import PERSONA_Q2, SEXO_PROMPT
        p8 = [PERSONA_Q["mirada"], PERSONA_Q["postura"], PERSONA_Q2["orient"], (SEXO_PROMPT, list("ABC")), (EDAD_PROMPT, list("ABCDEF")),
              (ANIMO_PROMPT, list("ABCDEFGHIJ")), (TONO_PROMPT, list("ABCDEF")), (ESTILO_PROMPT, OPC_EST)]
        p3 = [(TIPO_V["v1"], TIPO_OPC), (MANOS_POV_PROMPT, OPC_MP), (REAL_PROMPT, ["A", "B"])]
        for nombre, conj, pregs in (("8 preguntas 1 img", [[x[1]] for x in ims3], p8), ("3 preguntas 3 img", ims3, p3)):
            t0 = time.perf_counter()
            seq = [M.elegir(modelo, proc, im, tx, o, max_soft_tokens=140) for im in conj for tx, o in pregs]
            t1 = time.perf_counter()
            pre = [r for im in conj for r in elegir_prefijo(modelo, proc, im, pregs, 140)]
            t2 = time.perf_counter()
            dif = [round(max(abs(a[1][k] - b[1][k]) for k in a[1]), 3) for a, b in zip(seq, pre)]
            print(f"{nombre}: uno por uno {t1 - t0:.2f}s · prefijo compartido {t2 - t1:.2f}s · letras iguales "
                  f"{sum(a[0] == b[0] for a, b in zip(seq, pre))}/{len(seq)} · dif. máx. prob {max(dif)}", flush=True)
        t0 = time.perf_counter()
        g = preguntar_lote(modelo, proc, [([x[1]], DESC_PROMPT) for x in ims3[:4]], 24, 280, 4)
        print(f"desc lote 4: {time.perf_counter() - t0:.2f}s", g, f"VRAM pico {torch.cuda.max_memory_allocated() / 1e9:.2f} GB", flush=True)
        del modelo
        torch.cuda.empty_cache()


def main(argv):
    a = list(argv)
    if "--prueba-lote" in a:
        i = a.index("--prueba-lote")
        prueba_lote(a[i + 1], a[i + 2])
        return 0
    if "--redecidir" in a:
        redecidir(a[a.index("--redecidir") + 1])
        return 0
    if "--evaluar" in a:
        r = evaluar(a[a.index("--evaluar") + 1])
        print(json.dumps({k: v for k, v in r.items() if k != "fallos"}, ensure_ascii=False))
        if "--fallos" in a:
            print("\n".join(r["fallos"]))
        return 0
    refs = [x for x in a if x.startswith("R68-") or (x.startswith("R") and "-" in x and not x.startswith("--"))]
    if not refs:
        print(__doc__)
        return 2
    destino = Path(a[a.index("--out") + 1]) if "--out" in a else SALIDA / "sistema"
    destino.mkdir(parents=True, exist_ok=True)
    import banco_c_gemma_modelo as M
    import torch
    with gpu("banco_c aplicar " + ",".join(refs)):
        modelo, proc, info = M.cargar()
        for ref in refs:
            t0 = time.perf_counter()
            out = analizar(M, modelo, proc, ref, a)
            out["_meta_banco_c"]["segundos_total_ref"] = round(time.perf_counter() - t0, 1)
            (destino / f"{ref}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf8")
            print(f"{ref}: {out['_meta_banco_c']['segundos_total_ref']} s  {out['_meta_banco_c']['segundos']}", flush=True)
        del modelo
        torch.cuda.empty_cache()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
