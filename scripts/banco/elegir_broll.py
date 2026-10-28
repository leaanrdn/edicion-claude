# -*- coding: utf-8 -*-
"""elegir_broll.py — dada una FRASE del guión, los 3 mejores clips del banco de Mentra o «SIN B-ROLL» (07-10).

Leandro 07-10: «los b-rolls no pegan con el guión». Antes nadie elegía el CLIP por la frase (suggest_broll decide dónde
y qué tipo; el agente buscaba a mano con buscar_broll/clip_info). Este script junta: tensión → candidatos léxicos en
español → filtros duros → rerank con Gemma LOCAL (llama-server :8098, o uno propio; --api = por API; 0 tokens de Claude) → salida.

uso:
  python scripts/banco/elegir_broll.py "<frase>" [--oracion "<contexto>"] [--sexo M|F --edad 60] [--sin-persona]
        [--excluir clip1,clip2] [--ledger <proyecto>] [-n 3] [--json] [--sin-rerank] [--siglip] [--forzar]
  --api         rerank por Gemma API (camino viejo, ~91 s/frase); default = Gemma LOCAL; si lo local falla cae a la API y lo dice
  --sin-rerank  sólo puntaje léxico (sin API) · --siglip suma SigLIP en CPU (lento, opcional; nunca toca la GPU)
  --forzar      no corta por «tramo de tensión» (la frase se evalúa igual)
  --ledger      proyecto (ruta o nombre en Downloads): excluye lo ya usado en su _BROLL-USADOS.md y en los
                split.json / compose.json / _edicion.json de sus adN
Salida: `1. <clave>  [real|3d · sin persona]  — <por qué>` o `SIN B-ROLL: <motivo>`.
Reglas: reglas/BROLL.md (§ Posición del b-roll en la frase; endcard JAMÁS; ginkgo nombrado = REAL; ≥70 % sin persona).
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
from contextlib import nullcontext
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))

BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")
CACHE = RAIZ / "analisis" / "auditoria-broll" / "_cache_rerank.json"
GEMMA = "gemma-4-26b-a4b-it"
MODELO_LOCAL = "gemma-4-E4B-it llama.cpp Q4_K_M"   # = llama_local.MODELO
VERSION_PROMPT = "v5"   # v2: archivo como pista · v3: CRITERIOS por tipo de frase · v4: anterior + subtexto (07-10) · v5: homónimos (19-10)
DOWNLOADS = Path(r"C:/Users/user/Downloads")


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", str(s).lower()) if unicodedata.category(c) != "Mn")


def stem(w):
    w = re.sub(r"s$", "", w)
    return w[:5]


STOP = set(norm("""de la el los las un una unos unas y o u e a al del en con por para que se su sus lo le les me te nos mi tu
es son era fue ser esta este eso esto ese esa estos estas ya mas menos muy tan asi como pero porque cuando donde si no ni
tambien solo todo todos toda todas bien algo nada hay habia tiene tienen tener hacer hace hacen dijo dicen usan usa
usar uso arme armo vos tenes sos soy son estoy esta estan fui voy van vas puede pueden poder quiero quiere sin sobre
entre hasta desde cada otro otra otros otras mismo misma ante tras hoy aca alla aqui ahi""").split())

# grupos de sinónimos de la casa (se comparan por raíz)
GRUPOS = [
    "pitido zumbido tinnitus tinitus oido oidos silbido ruido acufeno",
    "frasco gotero mentra botella",
    "persona personas gente clientes cliente comunidad usuarios usuario",
    "dormir cama noche almohada sueno insomnio acostar",
    "tele television televisor pantalla",
    "cerebro neurona neuronas nervio",
    "sangre circulacion flujo vaso vasos",
    "gota gotas gotitas lengua sublingual",
    "feliz alegre sonrisa risa contento festejar festejando",
    "silencio calma tranquilidad paz",
    "medico doctor doctora otorrino especialista",
    "pastilla pastillas capsula capsulas",
]
SIN = {}
for g in GRUPOS:
    ss = {stem(norm(w)) for w in g.split()}
    for s in ss:
        SIN.setdefault(s, set()).update(ss)

INGRED = [  # (regex sobre frase normalizada, raíces que debe contener el clip)
    (r"ginkgo|gingko|ginko", {"ginkg", "gingk"}),
    (r"melisa", {"melis"}),
    (r"magnesio", {"magne"}),
    (r"selenio", {"selen"}),
    (r"vitamin", {"vitam"}),
    (r"\bb\s?(6|9|12)\b|\bd\s?3\b", {"vitam", "b6", "b9", "b12", "d3"}),
    (r"\bzinc\b", {"zinc"}),
    (r"teanina", {"tean"}),
]

TENSION = [
    r"\?", r"y lo que (paso|encontre|descubri|vino|viene)", r"pero (hay|ahi|aca) (algo|una|un)\b", r"\bnadie te (dice|cuenta|dijo)",
    r"seguro (ya )?(le|te|me|les) (dijeron|dijo|dijeron)", r"lo que (nadie|no te|casi nadie)", r"\bte voy a (contar|decir)",
    r"\besper[aá]\b", r"adivin[aá]", r"lo (que|peor) (viene|sigue)", r"(que|lo que) (paso|pasa) (despues|ahora)\b",
    r"no vas a creer", r"\bsecreto\b", r"(seguro|capaz) (ya )?(te|le) (dijeron|dijo)", r"se acostumbre",
]


def cargar(p):
    import time
    for _ in range(5):
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            time.sleep(1.5)
    return {}


def tension(frase):
    f = norm(frase)
    for r in TENSION:
        if re.search(r, f):
            return r
    return None


def es_3d(k, g, loc):
    r = g.get("real_o_3d")
    if r in ("real", "3d"):
        return r == "3d"
    est = norm(g.get("estilo") or "")
    kn = k.lower()
    if "3d" in est or "/3d/" in kn or "3d_digital" in kn or "_3d_" in kn or "cinematic" in kn:
        return True
    zs = ((loc.get("siglip") or {}).get("zero_shot") or {})
    return (zs.get("render3d") or 0) > 0.6 and "real" not in kn


def tipo_persona(g, loc):
    """→ (sin_persona: bool, [(M/F, edad)])"""
    ps = g.get("personas") or []
    pose = (loc.get("pose") or {}).get("frac_con_persona")
    cara = (loc.get("cara") or {}).get("frac_con_cara") or 0
    if g.get("hay_persona") is False and not ps:
        return True, []
    if ps:
        out = []
        for x in ps:
            gn = norm(x.get("genero") or "")
            sx = "M" if gn in ("hombre", "masculino", "varon", "male", "man") else ("F" if gn in ("mujer", "femenino", "female", "woman") else None)
            out.append((sx, x.get("edad_aprox")))
        return False, out
    if g.get("hay_persona") is True or g.get("cantidad_personas"):
        return False, []
    if pose is not None:
        return (pose < 0.15 and cara < 0.1), []
    return False, []     # sin dato: no se asume sin persona


# Leandro 07-10: «los nombres de los clips pueden dar info extra, no lo dejes de lado». Los nombres vienen casi todos
# en INGLÉS (los puso Veo/Flow) y la frase en español: sin traducir no coincidían nunca. El prompt de Veo con que se
# generó (`_PROMPT_ORIGEN.json`) es lo más fiable después de la descripción: dice qué se pidió que muestre.
EN_ES = {w.split("=")[0]: w.split("=")[1] for w in """man=hombre men=hombres woman=mujer women=mujeres person=persona
people=personas crowd=gente bottle=frasco bottles=frascos dropper=gotero drop=gota drops=gotas ear=oido ears=oidos
sleep=dormir sleeping=dormir bed=cama book=libro tv=tele television=tele pill=pastilla pills=pastillas capsule=capsula
leaf=hoja leaves=hojas brain=cerebro nerve=nervio nerves=nervios blood=sangre vessel=vaso vessels=vasos wave=ola
waves=olas light=luz water=agua hand=mano hands=manos box=caja coffee=cafe cup=taza phone=celular laptop=computadora
comments=comentarios comment=comentario doctor=medico family=familia dinner=cena table=mesa kitchen=cocina walk=caminar
walking=caminar smile=sonrisa smiling=sonrisa laugh=risa laughing=risa tired=cansado headache=dolor calm=calma
morning=manana noise=ruido sound=sonido ringing=pitido buzz=zumbido molecule=molecula molecules=moleculas
stomach=estomago tongue=lengua mouth=boca child=hijo kids=hijos mother=madre mom=madre gift=regalo flowers=flores
store=tienda delivery=envio truck=camion driver=conductor conveyor=fabrica factory=fabrica lab=laboratorio
office=oficina work=trabajo working=trabajo desk=escritorio reading=leer reads=leer pillow=almohada night=noche
restless=inquieto awake=despierto anxious=ansioso stress=estres relief=alivio relaxed=relajado happy=feliz
sad=triste covers=tapa covering=tapa listening=escuchar listen=escuchar music=musica headphones=auriculares
glass=vidrio liquid=liquido pink=rosa gold=dorado golden=dorado shore=orilla sea=mar""".split()}
_PO = None

PITIDO_RX = r"pitido|zumbido|tinnitus|tinitus|silbido|acufeno|ruido en (el|los) oido"

# Criterios de Leandro (auditoría R4-MADRE, 07-10). rx sobre la frase normalizada → carpetas/palabras que suman,
# `solo` = carpetas OBLIGATORIAS, `pista` = lo que se le dice a Gemma en el rerank.
INTENCIONES = [
    # «solo» sublingual/ entero MENOS sublingual/ugc/ (la pipeta en la boca nunca en UGC); el clip de referencia de la
    # casa `sublingual/the_drops_absorb_und_*` vive en la RAÍZ de sublingual/, no en 3d/
    {"rx": r"(debajo|abajo) de la lengua|sublingual", "solo": ["sublingual/3d/", "sublingual/the_", "sublingual/NEW"],
     "carpetas": ["sublingual/3d/", "sublingual/the_"],
     "palabras": r"lengua|sublingual|absorb", "peso": 3.0,
     "pista": "La frase nombra la vía sublingual: va un clip SUBLINGUAL 3D (gotas que se absorben debajo de la lengua), "
              "es la única y mejor oportunidad de mostrarlo; preferí el que no tiene cara."},
    # Leandro 08-10: `pitido/first pitido/` = los clips que MÁS IMPACTO tienen para transmitir el pitido → primeros
    # candidatos cuando la frase lo nombra (no exclusivos: si ya se usaron todos, sigue el resto del banco)
    {"rx": PITIDO_RX, "solo": None,
     "carpetas": ["pitido/first pitido/"], "palabras": None, "peso": 12.0,   # 4,0 perdía contra 4 palabras sueltas
     "pista": "La frase nombra el PITIDO: preferí los clips de `pitido/first pitido/` (los que más impacto tienen para "
              "transmitirlo, elegidos por Leandro): el oído/la cabeza con el pitido o una persona sufriéndolo."},
    {"rx": r"no (escucha|oye|te escucha|entiende)|no le (escucha|oye)|se toca el oido|no oye", "solo": None,
     "carpetas": [], "palabras": r"oido|oreja|se toca|tapa|escuch|mano al", "peso": 1.5,
     "pista": "La frase es un SÍNTOMA: va una persona VIVIÉNDOLO (se toca el oído, no escucha, se esfuerza por oír), "
              "no el lugar donde pasa (una mesa o una cena sola no cuenta el síntoma)."},
    {"rx": r"\bbaj(a|o|ar)\b|dormis mejor|duerme mejor|con las semanas|se calm|alivi|se fue|desaparec|mejor[oa]",
     "solo": None, "carpetas": [], "palabras": r"se calma|se atenu|disminu|cambia|luego|despues|pasa de|se relaj|alivi|transform",
     "peso": 1.2,
     "pista": "La frase cuenta un RESULTADO/PROGRESO: preferí un clip de TRANSFORMACIÓN en el mismo plano (empieza con el "
              "síntoma —ondas rojas, tensión— y termina aliviado). Una persona ya tranquila desde el principio no lo cuenta."},
    {"rx": r"\bsin (cafeina|azucar|quimic|conservant|efectos|gluten|estimulant)", "solo": None,
     "carpetas": ["ingredientes/3d/", "oido/circulacion/", "frasco/real/", "ingredientes/real/"],
     "palabras": r"molecul|organismo|cuerpo|celul|frasco|natural|hoja", "peso": 1.0,
     "pista": "La frase NIEGA un componente o dice una CARACTERÍSTICA del producto (sin cafeína, sin azúcar, sin gluten, "
              "sin estimulantes): no muestres el objeto negado (una taza); va el componente en 3D, el BENEFICIO en el "
              "organismo, algo NATURAL o el PRODUCTO (el frasco), porque habla de sus características."},
    {"rx": r"sin que tengas que|no te tenes que acordar|facil de tomar|lo llevas|cabe en", "solo": None,
     "carpetas": ["frasco/real/", "sublingual/3d/"], "palabras": r"frasco|gotero|sublingual", "peso": 1.0,
     "pista": "La frase es un BENEFICIO DE USO abstracto: va el frasco o el sublingual; un celular o una app es poco "
              "atractivo."},
    {"rx": r"\b(b6|b9|b12|vitamina|selenio|magnesio|zinc|melisa|ginkgo)\b", "solo": None, "carpetas": ["ingredientes/real/"],
     "palabras": None, "peso": 0.8,
     "pista": "La frase nombra INGREDIENTES: un clip específico de ESE ingrediente (real); frascos genéricos de "
              "suplementos no sirven."},
    {"rx": r"\d+ ?(mil )?personas|miles de personas", "solo": None, "carpetas": [], "palabras": r"comentari|gente|personas|comunidad",
     "peso": 0.5,
     "pista": "Prueba social con número: lo carga el subtítulo y la persona; si va clip, que sea neutro de comunidad "
              "(comentarios, mucha gente), nunca un lugar ajeno (almacén, camionero)."},
]


# 19-10 (regla reglas/BROLL.md): sin literal libre → clip del BANCO según el BLOQUE de la estructura Lalanne del tramo.
# `carpetas` suman peso_c, `palabras` (sobre la descripción del índice) suman peso_p; `persona`: True = prefiere gente
# viviendo el bloque, False = prefiere sin persona. Es un FALLBACK por contenido, no un literal: no reemplaza al elegido.
BLOQUES = {
    "hook": {"pista": "BLOQUE HOOK (miedo): el clip de más impacto para sentir el pitido: el oído/la cabeza con el pitido o una "
                      "persona sufriéndolo; legible, sin texto.",
             "carpetas": ["pitido/first pitido/", "pitido/ugc/", "pitido/3d/"], "persona": None,
             "palabras": r"oido|pitido|zumbido|ondas|se toca|tapa|mano al|cabeza", "peso_c": 1.5, "peso_p": 1.0},
    "dolor": {"pista": "BLOQUE DOLOR: una persona VIVIENDO el problema (cansada, aislada, preocupada, tocándose el oído, sola con "
                       "el celular); se entiende a simple vista, sin texto ni efectos.", "carpetas": ["insomnio/ugc/", "niebla-fatiga/ugc/", "aislamiento/ugc/", "pitido/ugc/"], "persona": True,
              "palabras": r"cansad|agobi|preocup|se toca|oido|sentad|sofa|cama|despiert|insomn|sin dormir|tension|molest|mano",
              "peso_c": 1.5, "peso_p": 1.0},
    "semilla": {"pista": "BLOQUE SEMILLA DE CONSECUENCIA: lo que pasa si no se atiende (cansancio, niebla mental, aislamiento, "
                         "insomnio) en persona, o el cerebro/oído en 3D.", "carpetas": ["niebla-fatiga/ugc/", "niebla-fatiga/3d/", "aislamiento/ugc/", "insomnio/ugc/", "oido/cerebro-nervio/"],
                "persona": None, "palabras": r"cansad|niebla|olvid|distraid|aisl|solo|cerebro|nervio|concentr|trabajo",
                "peso_c": 1.5, "peso_p": 1.0},
    "producto": {"pista": "BLOQUE PRODUCTO: el frasco/gotero, la vía sublingual o el ingrediente; sin persona.", "carpetas": ["frasco/real/", "sublingual/3d/", "ingredientes/real/", "ingredientes/3d/"], "persona": False,
                 "palabras": r"frasco|gotero|gota|sublingual|lengua|ingrediente|hoja|natural", "peso_c": 1.5, "peso_p": 1.0},
    "prueba": {"pista": "BLOQUE PRUEBA SOCIAL: gente real contenta o aliviada, comentarios, comunidad.", "carpetas": ["alivio/ugc/", "otros/varios/", "medico/ugc/"], "persona": True,
               "palabras": r"comentari|sonri|feliz|alivi|tranquil|duerm|descans|familia|gente|comunidad", "peso_c": 1.2, "peso_p": 1.0},
    "oferta": {"pista": "BLOQUE OFERTA/CTA: el frasco, la caja, el envío o el carrito; sin persona.", "carpetas": ["frasco/real/", "web-carrito/", "frasco/unboxing/"], "persona": False,
               "palabras": r"frasco|caja|envio|entrega|carrito|compra|paquete", "peso_c": 1.5, "peso_p": 1.0},
}


def intenciones(frase):
    fn = norm(frase)
    return [it for it in INTENCIONES if re.search(it["rx"], fn)]


def prompt_origen(k):
    global _PO
    if _PO is None:
        _PO = cargar(BANCO / "_PROMPT_ORIGEN.json") or {}
    po = _PO.get(k)
    if isinstance(po, dict):
        return " ".join(str(po.get(c, "")) for c in ("prompt_imagen", "prompt_veo", "prompt") if po.get(c))
    return str(po or "")


def nombre_es(k):
    """Carpeta + nombre del archivo, con las palabras inglesas traducidas (se conservan también las originales)."""
    crudo = re.sub(r"[_\-./]+|\d{6,}", " ", k.rsplit(".", 1)[0]).lower()
    return crudo + " " + " ".join(EN_ES[w] for w in crudo.split() if w in EN_ES)


def doc_clip(k, g):
    partes = [g.get("descripcion"), g.get("accion"), " ".join(g.get("sirve_para") or []), " ".join(g.get("tags") or []),
              (g.get("punto_focal") or {}).get("que"), prompt_origen(k)]
    return norm(" ".join(str(x) for x in partes if x)), norm(nombre_es(k))


def raices(texto):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", norm(texto)) if w not in STOP and (len(w) >= 3 or re.fullmatch(r"[bd]\d+", w))]


def usados_ledger(proy, pieza=None):
    """Texto de lo ya usado en `proy`. 19-10: con `pieza` NO cuenta lo de esa misma pieza (filas `| adN |` de
    `_BROLL-USADOS.md` y `adN/edit/*.json`): re-elegir el b-roll de una pieza ya editada devolvía «ya usado» su propio clip."""
    p = Path(proy)
    if not p.exists():
        p = DOWNLOADS / proy
    if not p.exists():                            # 16-10: carpeta con el TIPO (H29-REF)
        import tanda_nombre as _TN
        p = _TN.dl_dir(str(proy))
    if not p.exists():
        print(f"(aviso) --ledger: no existe {proy}", file=sys.stderr)
        return ""
    txt = []
    for pat in ("_BROLL-USADOS.md", "*/_BROLL-USADOS.md", "*/edit/split.json", "*/edit/compose.json", "*/_edicion.json",
                "*/storyboard.json", "*/slideshow.json"):
        for f in p.glob(pat):
            if pieza and f.parent.name != "edit" and f.parent.name.lower() == str(pieza).lower():
                continue
            if pieza and f.parent.name == "edit" and f.parent.parent.name.lower() == str(pieza).lower():
                continue
            try:
                t = f.read_text(encoding="utf-8", errors="ignore")
                if pieza and f.name == "_BROLL-USADOS.md":
                    t = "\n".join(ln for ln in t.splitlines()
                                  if not re.match(r"\|\s*" + re.escape(str(pieza)) + r"\s*\|", ln, re.I))
                txt.append(t)
            except OSError:
                pass
    return norm("\n".join(txt))


FOUNDER_USADOS = set()   # stems que `broll_reuso_founder.py` frenaría (11-10); se llena con --ledger FOUNDER/...


def cargar_founder_usados(proy, pieza=None):
    """Si `proy` es FOUNDER, carga lo que el gate de reuso FOUNDER rechazaría (misma función, sin duplicar lógica)."""
    global FOUNDER_USADOS
    try:
        import broll_reuso_founder as BRF
        if BRF.es_founder(proy):
            FOUNDER_USADOS = BRF.usados_por_otros(proy, pieza)
    except SystemExit as e:
        print(f"(aviso) reuso FOUNDER no cargado: {e}", file=sys.stderr)
    return FOUNDER_USADOS


# ---------------------------------------------------------------------------------------------------------------------
# 19-10 (H40 ad2): el elegidor ofreció `insomnio/ugc/r70-ad2_man-covers-ear-in-bed.mp4` (plano nocturno B/N tipo CCTV,
# luma 30 / contraste ~0) y Gemma lo rechazó 7/7: nada medía si un clip SE ENTIENDE. Ahora cada clip candidato se mide UNA
# vez (3 cuadros: 20/50/80 %; luminancia media, contraste p5-p95, % de píxeles oscuros, saturación) y se cachea.
# ---------------------------------------------------------------------------------------------------------------------
LEG_CACHE = RAIZ / "analisis" / "auditoria-broll" / "_legibilidad.json"
NO_ELEGIR = RAIZ / "analisis" / "auditoria-broll" / "_NO_ELEGIR.json"   # {clip: motivo}: lista negra manual (se amplía con asentar)
LEG_V = 1
_LEG = None
RX_METAFORA = r"metafor|simbol|representa (la|el|una|un) (idea|sensacion|angustia|soledad)|concepto abstracto"


def _kw():
    sys.path.insert(0, str(RAIZ / "scripts"))
    try:
        from sistema.sin_ventana import kwargs_sin_ventana
        return kwargs_sin_ventana()
    except Exception:  # noqa: BLE001
        return {}


def medir_legibilidad(k):
    """→ {lum, contraste, oscuro, sat, v, sz} de 3 cuadros del clip (ffmpeg → numpy, sin ventana) o None si no se pudo."""
    import subprocess
    try:
        import numpy as np
    except ImportError:
        return None
    p = BANCO / k
    if not p.exists():
        return None
    kw = _kw()
    try:
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                 capture_output=True, text=True, timeout=30, **kw).stdout.strip() or 0)
    except Exception:  # noqa: BLE001
        d = 0.0
    ts = [d * f for f in (0.2, 0.5, 0.8)] if d > 0.6 else [0.0]
    lums, p5, p95, osc, sat = [], [], [], [], []
    for t in ts:
        try:
            r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1", "-vf",
                                "scale=96:-2,format=rgb24", "-f", "rawvideo", "-"], capture_output=True, timeout=60, **kw)
        except Exception:  # noqa: BLE001
            continue
        b = np.frombuffer(r.stdout, dtype=np.uint8)
        if b.size < 96 * 3 * 8 or b.size % 3:
            continue
        px = b.reshape(-1, 3).astype(np.float32)
        y = 0.299 * px[:, 0] + 0.587 * px[:, 1] + 0.114 * px[:, 2]
        lums.append(float(y.mean()))
        q5, q95 = np.percentile(y, [5, 95])
        p5.append(float(q5)); p95.append(float(q95))
        osc.append(float((y < 40).mean()))
        sat.append(float((px.max(axis=1) - px.min(axis=1)).mean()))
    if not lums:
        return None
    st = p.stat()
    return {"lum": round(sum(lums) / len(lums), 1), "lum_max": round(max(lums), 1),
            "contraste": round(sum(b - a for a, b in zip(p5, p95)) / len(p5), 1),
            "oscuro": round(sum(osc) / len(osc), 2), "sat": round(sum(sat) / len(sat), 1), "v": LEG_V,
            "sz": st.st_size}


def legibilidad(k, guardar=True):
    """Medida cacheada en `_legibilidad.json` (clave = ruta; se invalida si cambió el tamaño del archivo)."""
    global _LEG
    if _LEG is None:
        _LEG = cargar(LEG_CACHE) if LEG_CACHE.exists() else {}
    h = _LEG.get(k)
    p = BANCO / k
    if h and h.get("v") == LEG_V and p.exists() and h.get("sz") == p.stat().st_size:
        return h
    h = medir_legibilidad(k)
    if h:
        _LEG[k] = h
        if guardar:
            LEG_CACHE.parent.mkdir(parents=True, exist_ok=True)
            LEG_CACHE.write_text(json.dumps(_LEG, ensure_ascii=False), encoding="utf-8")
    return h


# umbrales (calibrados con `--medir-banco`, ver IMPREVISTOS 19-10): real oscuro = no se entiende; el 3D es oscuro por diseño
# Medido sobre los 1029 clips del banco (19-10): el banco es oscuro en general (mediana real 120, 3D 83; p2 real 38, 3D 30);
# los ilegibles de verdad son pocos y extremos: r70-ad2 (luma 17, contraste 57, saturación 0 = B/N tipo CCTV) y CCTV-Z1
# (luma 17, contraste 58). El clip nocturno pero legible que Leandro aprobó (adulto-mayor__ugc_iphone…, luma 33, contraste
# 114) y los 3D oscuros por diseño (luma 25-35) PASAN.
LUM_MIN_REAL, LUM_MIN_3D = 20.0, 14.0     # luma MEDIA bajo esto = no se entiende
LUM_DIM, CONTRASTE_MIN = 45.0, 62.0       # oscuro (<45) Y plano (contraste p5-p95 < 62) = no se entiende


def ilegible(k, t3):
    """→ motivo (str) si el clip está demasiado oscuro / sin contraste para entenderse, o None."""
    h = legibilidad(k)
    if not h:
        return None
    lm = LUM_MIN_3D if t3 else LUM_MIN_REAL
    if h["lum"] < lm:
        return f"oscuro (luma {h['lum']:.0f} < {lm:.0f}" + (", B/N" if h["sat"] < 2 else "") + ")"
    if not t3 and h["lum"] < LUM_DIM and h["contraste"] < CONTRASTE_MIN:
        return f"oscuro y sin contraste (luma {h['lum']:.0f}, contraste {h['contraste']:.0f})"
    return None


def lista_negra():
    return cargar(NO_ELEGIR) if NO_ELEGIR.exists() else {}


def es_metafora(g):
    """El índice Gemma lo describe como símbolo/metáfora (Leandro 18-10: CLIPS METÁFORA prohibidos)."""
    t = norm(" ".join(str(x) for x in [g.get("descripcion"), " ".join(g.get("tags") or []), " ".join(g.get("sirve_para") or [])] if x))
    return bool(re.search(RX_METAFORA, t))


HOOK_USADOS = set()    # 27-10: hook H66 «banco_nunca_usado» → stems (clave de broll_reuso_founder.stem) con algún uso
HOOK_STEM = [None]


def clave_usada(k, texto_ledger, excl):
    if HOOK_USADOS and HOOK_STEM[0] and HOOK_STEM[0](k) in HOOK_USADOS:
        return True
    nm = re.sub(r"\s*-\s*copia(\s*\(\d+\))?$", "", Path(k).stem.lower())   # «x - copia» (first pitido) = «x»
    if FOUNDER_USADOS and (Path(k).stem.lower() in FOUNDER_USADOS or nm in FOUNDER_USADOS):
        return True
    if any(e and (e in k.lower() or e in nm) for e in excl):
        return True
    return bool(texto_ledger) and len(nm) >= 8 and norm(nm) in texto_ledger


def cuarentena_efectiva(R, G, L):
    """07-10: `_RESUMEN_BANCO.json` `motivos` dejaba afuera 295 de 909 clips con detectores crudos. Se levanta el motivo
    cuando otra fuente lo desmiente: Gemini ya lo despejó (`C_despejado`, 80 de los 295) · «noche» en un 3D (fondo
    oscuro ≠ noche; el 3D está exento) o Gemma dice noche=false · «quieto» con un tramo que se mueve (`quieto_con_tramo`)
    · «texto» (OCR, cuenta etiquetas) si la descripción dice que no hay texto superpuesto · «exterior» si Gemma dice que no.
    «habla» y los duplicados siguen afuera."""
    desp, qt = set(R.get("C_despejado") or []), R.get("quieto_con_tramo") or {}
    out = {}
    for k, ms in (R.get("motivos") or {}).items():
        if k in desp:
            continue
        g, loc = G.get(k) or {}, L.get(k) or {}
        quedan = []
        for m in ms:
            if m == "noche" and (es_3d(k, g, loc) or g.get("noche") is False):
                continue
            if m == "quieto" and k in qt:
                continue
            if m == "texto" and g.get("descripcion") and not (g.get("texto_visible") or g.get("es_endcard")):
                continue
            if m == "exterior" and g.get("exterior") is False:
                continue
            quedan.append(m)
        if quedan:
            out[k] = quedan
    return out


def filtrar_legibles(filas, descartes, quedan=40, tope=150):
    """19-10: mide (con caché) los candidatos en orden de puntaje y saca los oscuros/sin contraste hasta juntar `quedan`
    legibles (o medir `tope`); el resto del final queda sin medir (nunca llega al top)."""
    out, medidos = [], 0
    for i, f in enumerate(filas):
        if len([x for x in out if x[0] is not None]) >= quedan or medidos >= tope:
            out.extend(filas[i:])
            break
        medidos += 1
        mot = ilegible(f[1], f[4])
        if mot:
            descartes["ilegible (luz/contraste)"] = descartes.get("ilegible (luz/contraste)", 0) + 1
            _ILEG[f[1]] = mot
            continue
        out.append(f)
    return out


_ILEG = {}   # clip → motivo del descarte por legibilidad (para el informe)


def candidatos(frase, oracion, a, G, L, motivos, texto_ledger, excl, descartes, bloque=None):
    import banco_para_doc as b
    q = raices(frase)
    q2 = [r for r in raices(oracion or "") if r not in q]
    negra = lista_negra()
    bl = BLOQUES.get(bloque) if bloque else None
    ing = None
    fn = norm(frase)
    for rx, ss in INGRED:
        if re.search(rx, fn):
            ing = (ing or set()) | ss
    # first pitido (Leandro 08-10): sus copias heredan la ficha del original y el original no se ofrece (mismo clip)
    import first_pitido as FP
    sombra, _ = FP.alias(G, L)
    # IDF sobre el banco
    docs = {}
    for k in L.keys() | G.keys():
        if k.startswith(("_DESCARTADOS", "_DUPLICADOS")) or not (BANCO / k).exists() or k in sombra:
            continue   # un clip movido a _DESCARTADOS (Leandro: «quitalo del banco») sigue en los índices viejos
        g = G.get(k) or {}
        if g.get("_error"):
            g = {}
        docs[k] = (g, *doc_clip(k, g))
    N = len(docs)
    df = {}
    todos = set(q) | set(q2)
    for k, (g, d, nm) in docs.items():
        rs = set(raices(d + " " + nm))
        for s in todos:
            if rs & SIN.get(s, {s}):
                df[s] = df.get(s, 0) + 1
    import math
    idf = {s: math.log((N + 1) / (df.get(s, 0) + 1)) + 0.2 for s in todos}
    filas = []
    ints = intenciones(frase)
    solo = [c for it in ints for c in (it["solo"] or [])]
    for k, (g, d, nm) in docs.items():
        loc = L.get(k, {})
        if solo and not any(k.startswith(c) for c in solo):
            descartes["fuera de la carpeta obligatoria"] = descartes.get("fuera de la carpeta obligatoria", 0) + 1
            continue
        if k in motivos:
            descartes["cuarentena"] = descartes.get("cuarentena", 0) + 1
            continue
        if b.es_oferta(k, g, loc):
            descartes["endcard/oferta"] = descartes.get("endcard/oferta", 0) + 1
            continue
        if k in negra:
            descartes["lista negra"] = descartes.get("lista negra", 0) + 1
            continue
        meta = es_metafora(g)    # penaliza ×0,5 (el índice puede llamar «metáfora» a un 3D literal; el descarte duro es la lista negra)
        tv = norm(g.get("texto_visible") or "")
        # 07-10: 147 descartes eran la ETIQUETA del frasco transcripta («MENTRA LABS SUPLEMENTO ALIMENTARIO LÍQUIDO…»):
        # clips de producto, no texto quemado. La etiqueta deformada ya la saca la cuarentena (`etiqueta_deformada`).
        etiqueta = "mentra" in tv or "suplemento" in tv or "60 ml" in tv
        first = FP.es_first(k)   # curados por Leandro (08-10): el texto no los saca, sólo los pone después (×0,85)
        if tv and not etiqueta and tv.strip(" .") not in ("", "m") and not first:
            descartes["texto visible"] = descartes.get("texto visible", 0) + 1
            continue
        if (loc.get("ocr") or {}).get("tiene_texto") and not (g.get("frasco_mentra") or {}).get("aparece") and not first:
            descartes["OCR texto"] = descartes.get("OCR texto", 0) + 1
            continue
        if (g.get("noche") or g.get("exterior") or g.get("calle")) and not FP.es_first(k):   # first pitido: curado (3D oscuro ≠ noche)
            descartes["noche/exterior"] = descartes.get("noche/exterior", 0) + 1
            continue
        if str(g.get("pasa_algo", "")).lower() == "no":
            descartes["quieto"] = descartes.get("quieto", 0) + 1
            continue
        t3 = es_3d(k, g, loc)
        if ing:
            reales = (k.startswith("ingredientes/real") or g.get("real_o_3d") == "real" or
                      (not t3 and "/real/" in k.lower()) or (not t3 and not k.startswith("ingredientes/3d")
                                                              and norm(g.get("estilo") or "") in ("producto-real", "escena-sin-persona")))
            # «sólo real» es para las PLANTAS (Leandro 07-10: ginkgo nombrado → planta real); para vitaminas y minerales
            # el 3D del compuesto es justo lo que pidió («poner un b-roll 3d sobre un compuesto químico»)
            planta = re.search(r"ginkgo|gingko|ginko|melisa", fn)
            if planta and (not reales or t3):
                descartes["ingrediente: sólo real"] = descartes.get("ingrediente: sólo real", 0) + 1
                continue
            if not (set(raices(d + " " + nm)) & ing):
                descartes["ingrediente: no lo nombra"] = descartes.get("ingrediente: no lo nombra", 0) + 1
                continue
        sinp, pers = tipo_persona(g, loc)
        if a.sin_persona and not sinp:
            descartes["con persona"] = descartes.get("con persona", 0) + 1
            continue
        if a.sexo and not sinp and pers:
            if any(sx and sx != a.sexo for sx, _ in pers) or (a.edad and any(
                    e and abs(e - a.edad) > 12 for sx, e in pers if sx == a.sexo)):
                descartes["sexo/edad"] = descartes.get("sexo/edad", 0) + 1
                continue
        if clave_usada(k, texto_ledger, excl):
            descartes["ya usado"] = descartes.get("ya usado", 0) + 1
            continue
        rd, rn = set(raices(d)), set(raices(nm))
        sc, hit = 0.0, []
        for s in q:
            m = SIN.get(s, {s})
            if rd & m:
                sc += idf[s]; hit.append(s)
            elif rn & m:
                sc += idf[s] * 0.6; hit.append(s)
        for s in q2:
            m = SIN.get(s, {s})
            if (rd | rn) & m:
                sc += idf[s] * 0.25
        bonus = 0.0
        for it in ints:
            if any(k.startswith(c) for c in it["carpetas"]) or (it["palabras"] and re.search(it["palabras"], d)):
                bonus += it["peso"]
        if bl:   # fallback por BLOQUE: carpeta + palabras del bloque (sin frase)
            if any(k.startswith(c) for c in bl["carpetas"]):      # tiene que estar en una carpeta del bloque
                bonus += bl["peso_c"]
                mp = sorted(set(re.findall(bl["palabras"], d)))
                if mp:
                    bonus += bl["peso_p"] + 0.15 * min(3, len(mp))
                    hit = hit + mp[:4]
                if bl["persona"] is not None and bool(bl["persona"]) != sinp:
                    bonus += 0.5
            else:
                bonus = 0
        if not hit and not bonus:
            continue
        sc += bonus
        if not g.get("descripcion"):
            sc *= 0.7        # sólo nombre de archivo: menos fiable
        if meta:
            sc *= 0.5
            descartes["penalizados por metáfora"] = descartes.get("penalizados por metáfora", 0) + 1
        if sinp:
            sc *= 1.08
        if first and (tv and not etiqueta or (loc.get("ocr") or {}).get("tiene_texto")):
            sc *= 0.85
        filas.append((sc, k, g, loc, t3, sinp, pers, hit))
    filas.sort(key=lambda f: -f[0])
    if not getattr(a, "sin_legibilidad", False):
        filas = filtrar_legibles(filas, descartes)
    # Leandro 08-10 (2.ª vez): «firstpitido son los PRIMEROS que deben elegirse al referirse al pitido/zumbido» → si la
    # frase lo nombra y queda alguno de la carpeta sin usar, SÓLO esos pasan (el rerank de Gemma elige entre ellos);
    # el resto del banco recién cuando se agotaron
    if re.search(PITIDO_RX, fn) and any(FP.es_first(f[1]) for f in filas):
        n0 = len(filas)
        filas = [f for f in filas if FP.es_first(f[1])]
        descartes["fuera de first pitido"] = n0 - len(filas)
    return filas


def siglip_cpu(frase, claves):
    """Opcional: puntaje SigLIP en CPU con los embeddings guardados (nunca cuda)."""
    try:
        import os
        os.environ["CUDA_VISIBLE_DEVICES"] = ""
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        import numpy as np
        import torch
        from transformers import AutoModel, AutoProcessor
        import indexar_local as il
        from resumen_banco import embeddings
        mod, proc = AutoModel.from_pretrained(il.SIGLIP).eval(), AutoProcessor.from_pretrained(il.SIGLIP)
        with torch.no_grad():
            te = mod.get_text_features(**proc(text=[frase], padding="max_length", return_tensors="pt"))
            te = getattr(te, "pooler_output", te)
            te = (te / te.norm(dim=-1, keepdim=True)).numpy()[0]
        emb = embeddings(set(claves))
        return {k: float((e @ te).max()) for k, e in emb.items()}
    except Exception as e:  # noqa: BLE001
        print(f"(aviso) SigLIP no disponible: {str(e)[:120]}", file=sys.stderr)
        return {}


def desc_pers(sinp, pers):
    if sinp:
        return "sin persona"
    if not pers:
        return "con persona"
    return "con persona: " + ", ".join(f"{sx or '?'} {e or ''}".strip() for sx, e in pers[:2])


def prompt_rerank(frase, oracion, cands, anterior=None, criterio_extra=""):
    lin = []
    for i, (sc, k, g, loc, t3, sinp, pers, hit) in enumerate(cands, 1):
        lin.append(f"{i}. [{'3D' if t3 else 'real'} · {desc_pers(sinp, pers)} · estilo {g.get('estilo') or '?'}] "
                   f"{(g.get('descripcion') or Path(k).stem)[:230]}"
                   + (f" | acción: {str(g.get('accion'))[:80]}" if g.get("accion") else "")
                   + f" | archivo (pista, puede mentir): {k.rsplit('.', 1)[0][:90]}")
    return (
        "Sos editor de anuncios UGC en español rioplatense. Elegís b-roll (clip mudo que se ve mientras la voz dice una frase).\n"
        f"FRASE QUE DICE LA VOZ: «{frase}»\n" + (f"ORACIÓN COMPLETA (contexto): «{oracion}»\n" if oracion else "")
        + "".join(f"CRITERIO: {it['pista']}\n" for it in intenciones(frase)) + (f"CRITERIO: {criterio_extra}\n" if criterio_extra else "") +
        "\nCANDIDATOS:\n" + "\n".join(lin) + "\n\n"
        + (f"CLIP ANTERIOR (ya está justo antes, NO elijas uno que cuente lo mismo ni del mismo tipo): {anterior}\n"
           if anterior else "") +
        "Leé lo que la ORACIÓN CUENTA, no las palabras sueltas: si alguien dice que está bien pero oculta el problema "
        "(«probablemente te diga bien»), se muestra el problema sin resolver.\n"
        "Test: sin el audio, ¿el clip hace entender lo que la voz dice? Elegí hasta 3 que CUENTAN la idea o la acción de la frase, "
        "del mejor al peor. Un clip que sólo comparte el tema o el ambiente pero no la ACCIÓN no sirve. No sirve el que muestra "
        "otra cosa (ej.: una celebración en un almacén para «más de 5000 personas lo usan»; un camionero para «armé Mentra»). "
        "Tampoco sirve el que coincide sólo en una PALABRA usada con otro sentido (ej.: «los que nos escriben» = nos mandan "
        "mensajes, NO alguien escribiendo en una laptop; «lo tienen hace años» = el tiempo con el problema, NO un objeto). "
        "Si hay empate, preferí el que NO tiene personas. Si la frase es de suspenso/retención (bucle abierto, algo que se "
        "revela después) poné tension=true. Si ninguno pega de verdad, ninguno=true y elegidos=[].\n"
        'Respondé SÓLO un JSON: {"tension":false,"ninguno":false,"elegidos":[{"id":1,"por_que":"…"}]}')


def parse_json(txt):
    txt = (txt or "").strip()
    m = re.search(r"\{.*\}", txt, re.S)
    if not m:
        raise ValueError("sin JSON: " + txt[:120])
    return json.loads(m.group(0))


def _cache_get(h):
    cache = cargar(CACHE) if CACHE.exists() else {}
    return cache, cache.get(h)


def _cache_put(cache, h, out):
    # 19-10: se RELEE el archivo justo antes de escribir (otros agentes corren el elegidor a la vez; con el dict viejo
    # en memoria se pisaban las entradas de los demás) y se escribe por archivo temporal + reemplazo
    try:
        fresco = cargar(CACHE) if CACHE.exists() else {}
    except Exception:  # noqa: BLE001
        fresco = {}
    fresco.update(cache)
    fresco[h] = out
    cache.update(fresco)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CACHE.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(fresco, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, CACHE)


def rerank_local(pr, h):
    """Gemma LOCAL (llama-server :8098, texto, temperature 0). Con el vivo no lo toca; sin vivo arranca uno propio
    (gpu_lock) y lo cierra al terminar (para varias frases: `rerank_lote`, un solo arranque)."""
    import llama_local as ll
    cache, _ = _cache_get(h)
    try:
        with (nullcontext(False) if ll.viva() else ll.servidor()):
            t0 = time.time()
            try:
                txt, _pt, _ct = ll.consultar(pr, json_obj=True)
            except Exception:  # noqa: BLE001  (algún build rechaza response_format)
                txt, _pt, _ct = ll.consultar(pr, json_obj=False)
            out = parse_json(txt)
        _cache_put(cache, h, out)
        return out, f"rerank Gemma LOCAL ({time.time() - t0:.0f} s)"
    except Exception as e:  # noqa: BLE001
        return None, "local falló (" + str(e)[:100] + ")"


def rerank(frase, oracion, cands, api=False, anterior=None, criterio_extra=""):
    """→ (dict | None, nota). Local por default; `api=True` = camino viejo; si lo local falla cae a la API y lo dice.
    La caché lleva el modelo en la clave: no se mezclan respuestas de API y local."""
    pr = prompt_rerank(frase, oracion, cands, anterior, criterio_extra)
    clave = lambda m: hashlib.sha1((VERSION_PROMPT + "|" + m + "|" + pr).encode("utf-8")).hexdigest()  # noqa: E731
    alt = bool(os.environ.get("LLAMA_LOCAL_MODELO", "").strip()) and os.environ["LLAMA_LOCAL_MODELO"].strip() != "default"
    if not api:
        if alt:        # --modelo X (bench-local 14-10): otro GGUF local; la clave de caché lleva su nombre
            import llama_local as ll
            h = clave(ll.modelo_id())
        else:
            h = clave(MODELO_LOCAL)
        _, hit = _cache_get(h)
        if hit is not None:
            return hit, "rerank (caché local)"
        out, nota = rerank_local(pr, h)
        if out is not None:
            return out, nota
        if alt:        # un modelo que se está MIDIENDO nunca cae a la API ni al léxico: sería medir otra cosa
            raise RuntimeError(f"--modelo {os.environ['LLAMA_LOCAL_MODELO']}: {nota}")
        prev = nota + " → fallback API: "
    else:
        prev = ""
    h = clave(GEMMA)
    _, hit = _cache_get(h)
    if hit is not None:
        return hit, prev + "rerank (caché API)"
    out, n2 = rerank_api(pr, h)
    return out, prev + n2


def rerank_lote(items, api=False):
    """items = [(frase, oracion, cands)] → [(dict|None, nota)]. Arranca el servidor local UNA vez para todo el lote
    (o usa el vivo) y lo cierra al terminar sólo si lo arrancó esta llamada."""
    if api:
        return [rerank(f, o, c, api=True) for f, o, c in items]
    import llama_local as ll
    try:
        with ll.servidor():
            return [rerank(f, o, c) for f, o, c in items]
    except Exception as e:  # noqa: BLE001
        if os.environ.get("LLAMA_LOCAL_MODELO", "").strip() not in ("", "default"):
            raise
        print(f"(aviso) servidor local no disponible ({str(e)[:100]}): API", file=sys.stderr)
        return [rerank(f, o, c, api=True) for f, o, c in items]


def rerank_api(pr, h):
    """Camino viejo: Gemma por API de Gemini (lento, 1-90 s, a veces no responde). → (dict | None, nota)"""
    cache, _ = _cache_get(h)
    try:
        import gemini
        from google import genai
        from google.genai import types
        ks = gemini.claves()
        if not ks:
            return None, "sin claves de Gemini"
        ultimo = ""
        for ki, k in enumerate(ks):
            if gemini.clave_muerta(k, GEMMA):      # 24-10: cuota diaria agotada hoy (estado compartido en ~/.gemini_uso)
                ultimo = "cuota_dia: clave muerta hoy"
                continue
            try:
                # referencia viva (sin ella el GC cierra el cliente a mitad del pedido) y tope de 100 s por intento
                cli = genai.Client(api_key=k, http_options=types.HttpOptions(timeout=100_000))
                r = cli.models.generate_content(
                    model=GEMMA, contents=[pr], config=types.GenerateContentConfig(temperature=0))
                out = parse_json(r.text)
                _cache_put(cache, h, out)
                return out, f"rerank Gemma API (clave {ki + 1})"
            except Exception as e:  # noqa: BLE001
                ultimo = f"{gemini.clasificar(e)}: {str(e)[:100]}"
                if gemini.clasificar(e) == "sobrecarga":
                    import time
                    time.sleep(4)
        return None, "API falló (" + ultimo + ")"
    except Exception as e:  # noqa: BLE001
        return None, "API no disponible (" + str(e)[:100] + ")"


ANATOMICO = r"oido|cerebro|nervio|coclea|timpano|neurona|anatom|organ|circulacion|sangre|vaso"


def es_anatomico(k, g):
    return bool(re.search(ANATOMICO, norm(k + " " + str(g.get("descripcion") or "") + " " + " ".join(g.get("tags") or []))))


def verificar_clip(k, g, frase):
    """19-10 (H40: el E4B leyó un oído 3D como «riñón» y lo tuvo que mirar Claude): 1 cuadro del medio del clip →
    `leer_frames.py --modelo gemma-4-26b-a4b-it` (API, modelo grande) contra la DESCRIPCIÓN del índice. → {ok, texto}.
    ok = True/False, o None si no se pudo verificar (sin red/claves): nunca se inventa un sí."""
    import subprocess
    import tempfile
    p = BANCO / k
    if not p.exists():
        return {"ok": None, "texto": "clip no encontrado"}
    kw = _kw()
    tmp = Path(tempfile.mkdtemp(prefix="eb_ver_"))
    img = tmp / (hashlib.sha1(k.encode()).hexdigest()[:10] + ".jpg")
    try:
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                 capture_output=True, text=True, timeout=30, **kw).stdout.strip() or 0)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{d * 0.45:.2f}", "-i", str(p), "-frames:v", "1", "-vf",
                        "scale=540:-2", str(img)], capture_output=True, timeout=60, **kw)
        if not img.exists():
            return {"ok": None, "texto": "no se pudo sacar el cuadro"}
        anat = es_anatomico(k, g)
        q = (f"Es un cuadro de un clip mudo para usar de b-roll sobre la frase «{frase}». El índice del banco dice que muestra: "
             f"«{str(g.get('descripcion') or '(sin descripción)')[:260]}». Contestá en 'respuesta' EMPEZANDO con SI o NO: "
             "SI = el cuadro se entiende a simple vista (no está oscuro, borroso ni ilegible), no tiene texto ni logos y coincide con "
             "esa descripción. NO = se ve oscuro/ilegible, tiene texto o muestra otra cosa. "
             + ("Es un render 3D anatómico: nombrá la parte del cuerpo que ves (oído/cóclea, cerebro, nervio, vasos…) y NO "
                "la confundas con otro órgano. " if anat else "") + "En 'por_que' una línea con lo que ves.")
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "verificar" / "leer_frames.py"), str(img), "--modelo",
                            GEMMA, "--pregunta", q], capture_output=True, text=True, encoding="utf-8", errors="ignore",
                           timeout=240, **kw)
        m = re.search(r"\{.*\}", r.stdout or "", re.S)
        if not m:
            return {"ok": None, "texto": "sin respuesta de Gemma 26B (" + (r.stderr or r.stdout or "")[-100:].strip() + ")"}
        j = json.loads(m.group(0))
        resp = str(j.get("respuesta") or "").strip()
        ok = True if norm(resp)[:2] == "si" else (False if norm(resp)[:2] == "no" else None)
        return {"ok": ok, "texto": (resp[:90] + " — " + str(j.get("por_que") or "")[:140]).strip(" —"), "modelo": j.get("_modelo")}
    except Exception as e:  # noqa: BLE001
        return {"ok": None, "texto": "verificación falló: " + str(e)[:100]}
    finally:
        try:
            for f in tmp.glob("*"):
                f.unlink()
            tmp.rmdir()
        except OSError:
            pass


def medir_cli(a):
    if a.medir:
        h = medir_legibilidad(a.medir)
        t3 = es_3d(a.medir, {}, {})
        print(a.medir, json.dumps(h), "→", ilegible(a.medir, t3) or "legible")
        return 0
    G, L = cargar(BANCO / "_INDICE_GEMINI.json"), cargar(BANCO / "_INDICE_LOCAL.json")
    ks = sorted(k for k in (G.keys() | L.keys()) if not k.startswith(("_DESCARTADOS", "_DUPLICADOS")) and (BANCO / k).exists())
    hechos, t0 = 0, time.time()
    for i, k in enumerate(ks, 1):
        if legibilidad(k, guardar=False) is not None and i % 25 == 0:
            LEG_CACHE.parent.mkdir(parents=True, exist_ok=True)
            LEG_CACHE.write_text(json.dumps(_LEG, ensure_ascii=False), encoding="utf-8")
        hechos += 1
        if i % 100 == 0:
            print(f"  {i}/{len(ks)} ({time.time() - t0:.0f} s)", flush=True)
    LEG_CACHE.write_text(json.dumps(_LEG, ensure_ascii=False), encoding="utf-8")
    print(f"legibilidad: {len(_LEG)} clips en {LEG_CACHE} ({time.time() - t0:.0f} s)")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frase", nargs="?", default="")
    ap.add_argument("--medir-banco", action="store_true", help="19-10: mide la legibilidad (luz/contraste) de TODO el banco y la "
                    "cachea en analisis/auditoria-broll/_legibilidad.json (una vez; retoma); con --medir <clip> sólo ese clip")
    ap.add_argument("--medir", default=None, help="clip del banco (ruta relativa): imprime su legibilidad")
    ap.add_argument("--bloque", choices=list(BLOQUES), default=None, help="19-10: bloque de la estructura Lalanne del tramo "
                    "(hook·dolor·semilla·producto·prueba·oferta) → 'fallback_bloque': 3 clips del banco por el BLOQUE cuando "
                    "no hay literal libre (regla 19-10) · sin el flag no cambia nada")
    ap.add_argument("--verificar", action="store_true", help="19-10: mira 1 cuadro de cada elegido con Gemma 26B por API "
                    "(`leer_frames --modelo gemma-4-26b-a4b-it`; el E4B lee mal los 3D anatómicos) y saca los que no se entienden / "
                    "no son lo que dice el índice. Solo para el TOP-3, no el banco")
    ap.add_argument("--sin-legibilidad", action="store_true", help="no filtra por luz/contraste (como antes del 19-10)")
    ap.add_argument("--oracion", default="")
    ap.add_argument("--sexo", choices=["M", "F"])
    ap.add_argument("--edad", type=int)
    ap.add_argument("--sin-persona", action="store_true")
    ap.add_argument("--excluir", default="")
    ap.add_argument("--ledger")
    ap.add_argument("--pieza", default=None, help="con --ledger FOUNDER: pieza propia (sus clips no cuentan como reuso)")
    ap.add_argument("-n", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sin-rerank", action="store_true")
    ap.add_argument("--siglip", action="store_true")
    ap.add_argument("--forzar", action="store_true")
    ap.add_argument("--api", action="store_true", help="rerank por Gemma API (camino viejo) en vez de Gemma local")
    ap.add_argument("--modelo", default=None, help="rerank con OTRO GGUF local (bench-local 14-10): gemma-4-e4b · qwen3-8b · "
                    "qwen3-30b-a3b · gemma-4-26b-a4b (llama_local.MODELOS_ALT). Sin el flag: Gemma E4B de siempre, sin cambio")
    ap.add_argument("--anterior", default="", help="clip del banco que va JUSTO ANTES (Leandro 07-10: clips seguidos "
                    "deben contar algo distinto; no dos «persona sentada con bienestar» ni dos «persona con el frasco»)")
    ap.add_argument("--tramo-s", type=float, default=0.0, help="duración en pantalla que pide el tramo: > 3,0 s (tope global, "
                    "Leandro 07-10) → se eligen 2+ clips CONSECUTIVOS y distintos (-n al menos ceil(tramo/3)); ~2,5 s sobre a-roll")
    ap.add_argument("--tanda", default=None, help="24-10 (opcional): tanda a la que se anotan los pedidos a Gemini (rerank --api, "
                    "--verificar) en ~/.gemini_uso; sin el flag se deduce de --ledger, o queda «SIN-TANDA»")
    a = ap.parse_args()
    if a.modelo:
        os.environ["LLAMA_LOCAL_MODELO"] = a.modelo
    from tanda_nombre import fijar_tanda_pedido      # los hijos (leer_frames --verificar) heredan MENTRA_TANDA
    fijar_tanda_pedido(a.tanda, [a.ledger] if a.ledger else [])
    sys.stdout.reconfigure(encoding="utf-8")
    if a.tramo_s > 3.0:
        k = -(-int(a.tramo_s * 100) // 300)
        print(f"(tramo de {a.tramo_s:.1f} s > 3,0 s: NINGÚN b-roll puede durar más de 3,0 s → poné {k} clips seguidos y DISTINTOS "
              f"de ≤ {a.tramo_s / k:.1f} s; usá los {k} primeros de abajo y --anterior para el 2.º)")

    ctx = {}

    def fila_json(f, why):
        h = legibilidad(f[1], guardar=False) if not a.sin_legibilidad else None
        return {"clip": f[1], "tipo": "3d" if f[4] else "real", "persona": desc_pers(f[5], f[6]),
                "puntaje": round(f[0], 2), "por_que": why + (f" · luz {h['lum']:.0f}/contraste {h['contraste']:.0f}" if h else "")}

    def enriquecer(res):
        """19-10: fallback por BLOQUE (si --bloque) y verificación visual con Gemma 26B (si --verificar)."""
        if a.bloque and "G" in ctx:
            d2 = {}
            fl = candidatos("", "", a, ctx["G"], ctx["L"], ctx["motivos"], ctx["tl"], ctx["excl"], d2, bloque=a.bloque)
            pe = {c["clip"] for c in res["clips"]}
            fl = [f for f in fl if f[1] not in pe]
            pr_por = {}
            if fl and not a.sin_rerank:     # el léxico no ve el sentido: Gemma ordena los 10 primeros según la función del bloque
                try:
                    o2, via2 = rerank(a.frase, a.oracion, fl[:10], api=a.api, criterio_extra=BLOQUES[a.bloque]["pista"]
                                      + " Ningún clip cuenta la frase literalmente: elegí los que mejor acompañan la función "
                                        "del bloque (ordenalos; nunca ninguno=true).")
                    if o2:          # el fallback sólo se ORDENA con Gemma, no se vetea (el veto lo hacen luz, lista negra y --verificar)
                        orden = []
                        for e in o2.get("elegidos") or []:
                            try:
                                f_e = fl[int(e["id"]) - 1]
                            except (KeyError, ValueError, IndexError, TypeError):
                                continue
                            if f_e not in orden:
                                orden.append(f_e); pr_por[f_e[1]] = str(e.get("por_que") or "")
                        fl = orden + [f for f in fl if f not in orden]
                except Exception as e:  # noqa: BLE001
                    res["nota_fallback"] = "rerank del fallback falló (" + str(e)[:80] + "): orden léxico"
            res["fallback_bloque"] = [fila_json(f, f"fallback bloque {a.bloque.upper()}: {f[1].rsplit('/', 1)[0]}"
                                                + (" · " + ", ".join(f[7]) if f[7] else "")
                                                + (" · " + pr_por[f[1]] if pr_por.get(f[1]) else "")) for f in fl][:3]
            ctx["fb_filas"] = fl
        # 3D anatómico (oído/cerebro/nervio…): el E4B lo leyó mal (oído → «riñón»). Con --verificar se miran con Gemma 26B;
        # sin el flag (para no sumar llamadas a API en exportar_editor/bench) sólo se AVISA qué clips conviene verificar.
        anat = [c["clip"] for c in res.get("clips", []) + res.get("fallback_bloque", [])
                if c["tipo"] == "3d" and es_anatomico(c["clip"], ctx.get("G", {}).get(c["clip"]) or {})]
        if anat and not a.verificar:
            res["nota"] = (res.get("nota") or "") + f" · 3D anatómico SIN verificar con modelo grande ({len(anat)}): repetir con --verificar"
        if a.verificar:
            res["verificacion"] = {}
            for lista in ("clips", "fallback_bloque"):
                keep = []
                for c in res.get(lista, []):
                    g_c = ctx.get("G", {}).get(c["clip"]) or {}
                    v = verificar_clip(c["clip"], g_c, a.frase)
                    res["verificacion"][c["clip"]] = v
                    c["verificado"] = v["ok"]
                    if v["ok"] is False:
                        c["por_que"] += " · ⛔ RECHAZADO por Gemma 26B: " + v["texto"]
                    else:
                        keep.append(c)
                res[lista] = keep
            if res.get("clips") == [] and not res["sin_broll"]:
                res["sin_broll"], res["motivo"] = True, "todos los elegidos fallaron la verificación visual (Gemma 26B)"
        return res

    def salir(res):
        res = enriquecer(res)
        if a.json:
            print(json.dumps(res, ensure_ascii=False, indent=1))
        else:
            if res["sin_broll"]:
                print("SIN B-ROLL: " + res["motivo"])
            for i, c in enumerate(res["clips"], 1):
                print(f"{i}. {c['clip']}  [{c['tipo']} · {c['persona']}]  — {c['por_que']}")
            for i, c in enumerate(res.get("fallback_bloque") or [], 1):
                print(f"FALLBACK BLOQUE {a.bloque.upper()} {i}. {c['clip']}  [{c['tipo']} · {c['persona']}]  — {c['por_que']}")
            if res.get("nota"):
                print("(" + res["nota"] + ")")
        return 0

    if a.medir or a.medir_banco:
        return medir_cli(a)
    if not a.frase:
        ap.error("falta la frase (o --medir / --medir-banco)")
    t = None if a.forzar else tension(a.frase + " " + "")
    if t:
        return salir({"frase": a.frase, "sin_broll": True, "motivo": "tramo de tensión (retención): queda la persona, "
                      "sin b-roll hasta que llegue el contenido", "clips": [], "nota": "regla léxica: " + t})
    G, L = cargar(BANCO / "_INDICE_GEMINI.json"), cargar(BANCO / "_INDICE_LOCAL.json")
    motivos = cuarentena_efectiva(cargar(BANCO / "_RESUMEN_BANCO.json"), G, L)
    excl = [x.strip().lower() for x in a.excluir.split(",") if x.strip()]
    if a.ledger:   # 27-10 (Leandro): HOOK FOUNDER H67-H69 → del banco NO se propone nada (FLOW nuevo o STOCK NUEVO);
        try:       # H66 («banco_nunca_usado»): sólo clips con 0 usos en TODO Downloads (HOOK_USADOS, ver clave_usada)
            import broll_reuso_founder as BRF
            _h, _mot, _us = BRF.prohibidos_hook(a.ledger, a.pieza)
        except SystemExit:
            _h = None
        if _h == "banco_nunca_usado":
            HOOK_USADOS.update(_us); HOOK_USADOS.add("\0")   # no vacío aunque el índice lo esté
            HOOK_STEM[0] = BRF.stem
        elif _h:
            return salir({"frase": a.frase, "sin_broll": True, "clips": [], "nota": _mot,
                          "motivo": "HOOK FOUNDER H66-H69: ningún clip del banco vale (regla 27-10) → FLOW nuevo (prompts "
                                    "R74/R75) o STOCK NUEVO (scripts/banco/stock_video.py), nunca usado en otro entregado"})
    tl = usados_ledger(a.ledger, a.pieza) if a.ledger else ""
    if a.ledger:
        cargar_founder_usados(a.ledger, a.pieza)
    ctx.update(G=G, L=L, motivos=motivos, tl=tl, excl=excl)
    desc = {}
    filas = candidatos(a.frase, a.oracion, a, G, L, motivos, tl, excl, desc)
    nota = "descartes: " + ", ".join(f"{k} {v}" for k, v in sorted(desc.items(), key=lambda x: -x[1])[:6])
    if a.siglip and filas:
        sg = siglip_cpu(a.frase, [f[1] for f in filas[:200]])
        if sg:
            filas = sorted(filas, key=lambda f: -(f[0] + 6 * sg.get(f[1], 0)))
    if not filas:
        return salir({"frase": a.frase, "sin_broll": True, "motivo": "ningún clip del banco coincide con lo que dice la voz "
                      "(queda la persona / zoom progresivo)", "clips": [], "nota": nota})
    ant_txt = None
    if a.anterior:
        ka = a.anterior.replace("\\", "/").split("BANCO CLIPS MENTRA LABS/")[-1]
        ga = G.get(ka) or {}
        ant_txt = f"{ka} — {ga.get('descripcion') or ''}"[:220]
        ra = set(raices(doc_clip(ka, ga)[0]))
        carp = ka.rsplit("/", 1)[0]
        aj = []
        for f in filas:
            if f[1] == ka:
                continue
            parecido = len(ra & set(raices(doc_clip(f[1], f[2])[0]))) / max(1, len(ra))
            factor = (0.75 if f[1].rsplit("/", 1)[0] == carp else 1.0) * (1 - 0.5 * min(1.0, parecido * 2))
            aj.append((f[0] * factor,) + tuple(f[1:]))
        filas = sorted(aj, key=lambda f: -f[0])
    top = filas[:30]
    por = fila_json
    if FOUNDER_USADOS:
        nota += f" · reuso FOUNDER activo ({len(FOUNDER_USADOS)} claves ya usadas fuera)"
    if _ILEG:
        nota += " · ilegibles: " + "; ".join(f"{Path(k).stem[:34]} → {m}" for k, m in list(_ILEG.items())[:3])
    if a.sin_rerank:
        return salir({"frase": a.frase, "sin_broll": False, "motivo": "", "nota": "sin rerank: sólo puntaje léxico. " + nota,
                      "clips": [por(f, "coincide: " + ", ".join(f[7])) for f in top[:a.n]]})
    c10 = top[:10]
    extra = ("Con --bloque hay un clip de reserva por el bloque: sólo elegí un clip si MUESTRA lo que la frase cuenta (el objeto, la "
             "acción o la persona viviéndolo); si lo único que hay son coincidencias de palabras sueltas o de ambiente, "
             "ninguno=true." if a.bloque else "")
    out, via = rerank(a.frase, a.oracion, c10, api=a.api, anterior=ant_txt, criterio_extra=extra)
    if out is None:
        return salir({"frase": a.frase, "sin_broll": False, "motivo": "", "nota": f"{via}: cae al léxico. " + nota,
                      "clips": [por(f, "léxico: " + ", ".join(f[7])) for f in top[:a.n]]})
    if out.get("tension") and not a.forzar:
        return salir({"frase": a.frase, "sin_broll": True, "motivo": "tramo de tensión (lo marcó el rerank)", "clips": [],
                      "nota": via})
    el = []
    for e in out.get("elegidos") or []:
        try:
            f = c10[int(e["id"]) - 1]
        except (KeyError, ValueError, IndexError, TypeError):
            continue
        if f[1] not in [x[0][1] for x in el]:
            el.append((f, str(e.get("por_que") or "")))
    if out.get("ninguno") or not el:
        return salir({"frase": a.frase, "sin_broll": True, "motivo": "ningún candidato cuenta lo que dice la voz: queda la "
                      "persona / zoom progresivo", "clips": [], "nota": f"{via}. {nota}"})
    return salir({"frase": a.frase, "sin_broll": False, "motivo": "", "nota": f"{via}. {nota}",
                  "clips": [por(f, w) for f, w in el[:a.n]]})


if __name__ == "__main__":
    sys.exit(main())
