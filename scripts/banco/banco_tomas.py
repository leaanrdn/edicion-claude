# -*- coding: utf-8 -*-
"""BANCO DE TOMAS UGC — las tomas que Flow YA hizo bien, con el prompt EXACTO que se mandó, su estado y para qué FORMA
de producto sirven (16-11, HERRAMIENTA H, desde H77). Para armar un UGC DESDE CERO (sin ref) con tomas POSIBLES.

    python -P -X utf8 scripts/banco/banco_tomas.py H77 --agregar                 # lee H77 (sólo lectura) -> Downloads/BANCO-TOMAS/
    python -P -X utf8 scripts/banco/banco_tomas.py H77 --agregar --sin-miniaturas
    python -P -X utf8 scripts/banco/banco_tomas.py --forma gotero                # UGC que sirven para un gotero (+ excluidas y por qué)
    python -P -X utf8 scripts/banco/banco_tomas.py --forma gotero --resumen      # sólo el conteo (🟢/🟡/⚪/excluidas); animado aparte
    python -P -X utf8 scripts/banco/banco_tomas.py --forma gotero --animado      # + el bloque «Animado 3D» (ref 6 de H77)
    python -P -X utf8 scripts/banco/banco_tomas.py --forma gotero --marca "Mentra Labs"   # se_diluye de la marca
    python -P -X utf8 scripts/banco/banco_tomas.py --forma gotero --json         # ofrecidas en JSON (para armar_bloques / la cola)
    python -P -X utf8 scripts/banco/banco_tomas.py --resumen
    (--banco <dir> = otro banco; por defecto Downloads/BANCO-TOMAS)

Escribe `Downloads/BANCO-TOMAS/`: tomas.json · BANCO-TOMAS.md · miniaturas/. De la tanda SÓLO LEE:
  _flow/extension/<id>.json   el prompt EXACTO enviado, modelos, variantes bajadas
  _flow/cola*.json            el ítem (modo, dur, fonemas, adjuntos, ingredientes; madre = depende_de / iniciar)
  _referencias/_analisis/<ref>_PLANOS.json   encuadre, postura, sexo, edad de la toma Tn (= planos[n-1])
  ad*/ (+ _orig/, viejo/, viejo/no_usadas/)  qué clip ENTRÓ (md5 contra _flow/bajadas; «-rc» = recorte de su _orig/)
  _flow/refs/«VL refN-Tn LIMPIO.jpg»         el cuadro de la ref (miniatura)
y las notas curadas `BANCO-TOMAS/_notas/<T>.json` (por qué falló un intento, clips recortados a mano, marcadores).

Toma = un a-roll sobre SU madre (madre «Tn» + a-roll «Tn»; madre sin número, p. ej. el animado «A» = cada a-roll).
«sigue» = otro a-roll sobre la MISMA madre = continuación de esa toma. Sufijo «r» = reintento (intento) de la toma; el
mismo id enviado dos veces baja como «-k (1).mp4» = 2.º envío («id#2»). Estado: probada (entró el 1.er intento, sin
madre fallada) · con_cuidado (entró después de un intento o madre fallados, o lo dicen las notas) · no_salio (no entró
ningún intento). Con OTRA forma de producto el estado sólo vale si la toma es universal: una adaptable es una PROPUESTA
`no_probada` («probada con polvo» ≠ «probada con gotero») y una «solo_su_forma» no se ofrece. VASO (coordinador 16-11):
gotero sublingual y frasco no tienen bebida → el vaso accesorio (delante, en la mesada) vuelve la toma adaptable (⚪ sin
vaso) y el vaso EN la acción (producto_y_vaso, hablar_con_vaso, revolver, sorbo, acercar) la deja sólo para marcas con
`se_diluye` (atributo de marca: VELIA sí, Mentra no).

Forma copiada de prompt_origen.py (docstring de uso, EDIC/DL, `_leer`, `construir([T])` -> JSON del banco + resumen).
ENGANCHE propuesto (no implementado; armar_bloques y cola.py no se tocan): TOOLING.md § banco_tomas.
"""
import datetime
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
BANCO = DL / "BANCO-TOMAS"
for _p in (EDIC / "scripts" / "comun",):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import etiqueta_mentra as EM  # noqa: E402  (la etiqueta dictada del gotero Mentra, no se copia)
import tanda_nombre as TN  # noqa: E402

ESTADOS = {"probada": "🟢", "con_cuidado": "🟡", "no_salio": "🔴", "no_probada": "⚪"}
FORMAS = {"polvo": ("🥄", "polvo / sobre que se diluye en agua (VELIA)"),
          "gotero": ("💧", "gotero SUBLINGUAL (Mentra: bajo la lengua, nunca en agua)"),
          "gotero_agua": ("🥛", "gotas que se diluyen en un vaso de agua"),
          "frasco": ("💊", "frasco de pastillas / cápsulas"),
          "otro": ("📦", "otro envase")}
TIPOS = {"universal": ("🌐", "cualquier producto: alcanza con {PRODUCTO}"),
         "adaptable": ("🔁", "misma intención, otra acción según la forma; la variante es PROPUESTA no_probada"),
         "solo_su_forma": ("📌", "sólo con la forma con que se generó"),
         "solo_diluido": ("📌🥤", "el vaso de bebida ES la acción: sólo marcas que se toman diluidas (se_diluye)")}
# ¿La marca se toma diluida en un vaso? (atributo de marca en los rellenos; por defecto, el de su forma). Sin bebida
# (gotero sublingual, frasco de pastillas) no hay vaso: las tomas con vaso no se ofrecen o se proponen sin vaso.
SE_DILUYE = {"polvo": True, "gotero_agua": True, "gotero": False, "frasco": False, "otro": False}
VASO_RE = re.compile(r"vaso|bebida|sorbete|\{BEBIDA(?:_CORTA)?\}", re.I)
PRODUCTOS_CONOCIDOS = {"productomentra.png": "gotero", "velia-paquete-entero.png": "polvo"}

# Categoría = la ACCIÓN GENÉRICA. `variantes`: forma -> la acción con esa forma (texto con marcadores; PROPUESTA).
CATEGORIAS = {
    "verter_cambia_color": {"nombre": "verter y el agua cambia de color", "tipo": "solo_su_forma", "variantes": {}},
    "verter": {"nombre": "preparar / tomar el producto en cámara", "tipo": "adaptable", "variantes": {
        "gotero": "Abre el {PRODUCTO}, saca la pipeta (adentro se ve {CONTENIDO}) y se la lleva a la boca con la cabeza "
                  "derecha y la boca apenas entreabierta: la punta entra y descarga bajo la lengua, sin ninguna gota "
                  "visible; gesto rápido y cotidiano, cierra el frasco y sigue hablando mirando al lente.",
        "gotero_agua": "Deja caer unas gotas del {PRODUCTO} en el vaso de agua, con la mirada en el vaso mientras habla.",
        "frasco": "Abre el {PRODUCTO}, saca una cápsula y la deja en la palma de la mano, con la mirada en la palma "
                  "mientras habla; después la muestra a cámara."}},
    "revolver": {"nombre": "revolver la bebida", "tipo": "solo_diluido", "variantes": {
        "gotero_agua": "Revuelve el vaso de agua con las gotas recién puestas mientras habla a cámara."}},
    "sorbo": {"nombre": "tomar un sorbo", "tipo": "solo_diluido", "variantes": {
        "gotero_agua": "Toma un sorbo del vaso de agua con las gotas, hace «mmm» y habla a cámara con una sonrisa."}},
    "acercar_vaso": {"nombre": "acercar la bebida a cámara", "tipo": "solo_diluido", "variantes": {
        "gotero_agua": "Acerca a cámara el vaso de agua con las gotas y habla mirando al lente."}},
    "tomar_gotero": {"nombre": "tomar el gotero bajo la lengua", "tipo": "adaptable", "variantes": {}},
    "entrar_con_productos": {"nombre": "entrar con varios productos y dejarlos", "tipo": "universal"},
    "varios_productos": {"nombre": "mostrar varios productos", "tipo": "universal"},
    "producto_y_vaso": {"nombre": "producto en una mano y el vaso en la otra", "tipo": "solo_diluido"},
    "mostrar_producto": {"nombre": "mostrar el producto a cámara", "tipo": "universal"},
    "hablar_con_vaso": {"nombre": "hablar con el vaso en la mano", "tipo": "solo_diluido"},
    "hablar_gesticulando": {"nombre": "hablar a cámara gesticulando", "tipo": "universal"},
    "hablar_a_camara": {"nombre": "hablar a cámara", "tipo": "universal"},
    "personaje_habla": {"nombre": "personaje animado que habla", "tipo": "universal"},
    "otra_accion": {"nombre": "otra acción", "tipo": "solo_su_forma", "variantes": {}},
}

# Lo que hizo salir la toma (se busca en el prompt EXACTO; la plantilla lo conserva).
CLAVES = [
    (r"Cámara estática\. encuadre fijo\.", "sin esto el motor mueve o reencuadra la cámara"),
    (r"misma imagen exacta\.", "arranca del cuadro 0 de la madre, sin reinventar la escena"),
    (r"no hay sobres chicos, sachets ni sticks[^.]*", "sin esto copiaba los sticks/sobres de la ref (H77)"),
    (r"con la mirada en el [a-záéíóú]+", "la mirada en lo que hace: el gesto se lee natural"),
    (r"MANOS, del primer al último cuadro[^.]*\.", "qué objeto en cada mano todo el clip; sin esto el paquete/vaso "
                                                  "flotaba (ad2 T4/T5) — regla MANOS 16-11"),
    (r"Son los dos únicos objetos[^.]*\.", "nunca más objetos que manos (ad2 T5: vaso + paquete + mezclador -> flota)"),
    (r"Cada uno queda en SU mano todo el clip[^.]*\.", "nada se suelta, cambia de mano ni flota"),
    (r"en lugar del stick[^,.]*", "SÓLO al recrear una ref con sticks: dice qué ocupa esa mano (desde cero se saca)"),
    (r"Los sobres chicos o sticks de la foto adjunta 1 desaparecen[^.]*\.", "madre: sin esto copiaba el stick de la ref "
                                                                            "(ref3 T1)"),
    (r"no hay ningún stick ni sobrecito suelto[^.]*", "madre: ídem, en la mesada"),
    (r"El paquete siempre de frente a cámara\.", "etiqueta de frente y legible"),
    (r"ninguna letra cambia", "las letras de la etiqueta no se reinventan"),
    (r"perfect lipsync\.", "labios sincronizados"),
    (r"audio sin microfono, voz no aislada\.", "suena a celular, no a estudio"),
    (r"Habla SOLO [^,;.]*", "varios personajes: sólo uno mueve la boca"),
    (r"los demás personajes escuchan callados, con la boca cerrada", "los otros no hablan"),
    (r"off-screen[^.]*", "close-up: el resto fuera de cuadro todo el clip (nadie más habla)"),
    (r"argentina, porteña", "sin esto la voz salió con acento español (ref6 V5)"),
    (r"Primer plano fijo de [^,.]*", "el que habla DOMINA el cuadro (regla 16-11)"),
]

# Rellenos de producto propios del estudio (los de cada tanda salen de sus notas).
RELLENOS_BASE = {
    "Mentra Labs": {
        "forma": "gotero", "se_diluye": False, "adjunto": str(EM.FOTO),
        "PRODUCTO": "frasco de gotero Mentra", "PRODUCTOS": "frascos de gotero Mentra",
        "ETIQUETA": {"madre": EM.LINEA_NB, "aroll": EM.LINEA_VEO},
        "BEBIDA": "un vaso de vidrio con agua", "BEBIDA_CORTA": "agua",
        "CONTENIDO": "el líquido de COLOR ROSA", "COLOR": None, "MARCA": "Mentra", "EDAD": "45",
        "requisitos": [
            "madre = avatar + productoMentra.png adjuntos; el gotero VISIBLE con la etiqueta legible (nunca sólo texto)",
            "si el prompt nombra Mentra, el producto va SIEMPRE adjunto (también copias y derivadas)",
            "etiqueta dictada: etiqueta_mentra.LINEA_NB en la madre y LINEA_VEO en el video "
            "(etiqueta_mentra.con_etiqueta_nb / con_etiqueta_veo)",
            "la toma del gotero = el molde: cabeza derecha, boca apenas entreabierta, la punta entra y descarga bajo la "
            "lengua, cero gotas visibles, gesto rápido (skill marcas § LA TOMA DEL GOTERO)",
            "pipeta afuera -> «el líquido que se ve adentro de la pipeta es de COLOR ROSA»",
            "sublingual: nunca en agua; sin revolver ni sorbo",
            "a-roll SIEMPRE Video·Ingredientes (madre + producto), ≥720p; avatar ~45 (40-55)"]},
    "frasco (genérico)": {
        "forma": "frasco", "se_diluye": False, "adjunto": "<foto del frasco>",
        "PRODUCTO": "frasco de cápsulas {MARCA}", "PRODUCTOS": "frascos de cápsulas {MARCA}",
        "ETIQUETA": {"madre": "La etiqueta del frasco se lee tal cual la foto adjunta; ninguna letra cambia, ningún otro "
                              "texto ni logo. El frasco siempre de frente a cámara.",
                     "aroll": "The label keeps reading exactly as in the image; the letters never change."},
        "BEBIDA": "un vaso de vidrio con agua", "BEBIDA_CORTA": "agua", "CONTENIDO": "cápsulas", "COLOR": None,
        "MARCA": "<marca>", "requisitos": ["foto del frasco adjunta como ingrediente", "una cápsula por vez"]},
}


def _leer(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def _hash(p):
    m = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            m.update(b)
    return m.hexdigest()


def _num(etq):
    m = re.fullmatch(r"T(\d+)([a-z]*)", etq or "")
    return (int(m.group(1)), m.group(2)) if m else (None, None)


def _ref(x):
    m = re.match(r"ref(\d+)-", x)
    return int(m.group(1)) if m else None


# ---------------------------------------------------------------- lectura de la tanda (sólo lectura)
def _items(D):
    """{id: ítem} (de cada id, el de la cola más nueva) + {id: [envíos distintos, en orden]} + {id: extension}."""
    items, hist = {}, {}
    for f in sorted((D / "_flow").glob("cola*.json"), key=lambda p: p.stat().st_mtime):
        for it in (_leer(f) or {}).get("items") or []:
            items[it["id"]] = {**it, "_cola": f.name}
            p = it.get("prompt_video") or it.get("prompt_imagen")
            h = hist.setdefault(it["id"], [])
            if p and (not h or h[-1]["prompt"] != p):
                h.append({"prompt": p, "cola": f.name, "depende_de": it.get("depende_de"), "iniciar": it.get("iniciar"),
                          "ingredientes": it.get("ingredientes")})
    ext = {}
    for f in (D / "_flow" / "extension").glob("*.json"):
        d = _leer(f)
        if isinstance(d, dict) and d.get("id") and not f.name.startswith("_"):
            ext[d["id"]] = d
    for i, e in ext.items():
        if i not in items:   # p. ej. una madre que se rehízo con otro id y ya no está en ninguna cola
            tit = (e.get("imagen_elegida") or {}).get("titulo")
            items[i] = {"id": i, "tipo": e.get("tipo"), "etiqueta": i.rsplit("-", 1)[-1], "titulo": tit, "ren": tit,
                        "adjuntos": None, "depende_de": [], "ref": _ref(i), "_cola": None}
    return items, hist, ext


def usos_entrega(D, notas):
    """{stem de la bajada: [{en, uso, nota}]} + [entrega sin origen]. uso: usada (ad*/ y _orig/) · reemplazada (viejo/)
    · alternativa (viejo/no_usadas/). md5 contra _flow/bajadas con prefiltro por tamaño; «-rc» = recorte de su _orig/;
    lo recortado a mano sale de notas.usos_manuales."""
    por_tam = {}
    for p in (D / "_flow" / "bajadas").rglob("*.mp4"):
        por_tam.setdefault(p.stat().st_size, []).append(p)
    manual = notas.get("usos_manuales") or {}
    hb, usos, sin = {}, {}, []
    for p in sorted(D.glob("ad*/**/*.mp4")):
        partes = p.relative_to(D).parts
        if "edit" in partes or "entrega" in p.stem:   # «H77-ad6-entrega-2230.mp4» = un render entero, no un clip
            continue
        rel = "/".join(partes)
        uso = "alternativa" if "no_usadas" in partes else "reemplazada" if "viejo" in partes else "usada"
        if rel in manual:
            if manual[rel].get("variante"):
                usos.setdefault(manual[rel]["variante"], []).append({"en": rel, "uso": uso, "nota": manual[rel].get("nota")})
            continue
        hit, cands = None, por_tam.get(p.stat().st_size, [])
        if cands:
            h = _hash(p)
            for c in cands:
                hb.setdefault(c, _hash(c))
                if hb[c] == h:
                    hit = c
                    break
        if hit:
            usos.setdefault(hit.stem, []).append({"en": rel, "uso": uso})
        elif not (p.stem.endswith("-rc") and (p.parent / "_orig" / (p.stem[:-3] + p.suffix)).exists()):
            sin.append(rel)
    return usos, sin


def _planos(D, ref, etq):
    n, _ = _num(etq)
    d = _leer(D / "_referencias" / "_analisis" / f"{ref}_PLANOS.json") or {}
    pl = [p for p in d.get("planos") or [] if p.get("plano") == n] if n else []
    if not pl:
        return {}
    p, per = pl[0], pl[0].get("persona") or {}
    lug = next((e.get("lugar_tentativo") for e in d.get("espacios") or [] if n in (e.get("planos") or [])), None)
    return {"composicion": p.get("composicion"), "tipo_imagen": p.get("tipo_imagen"), "toma": p.get("toma"),
            "postura": per.get("postura"), "mirada_camara": per.get("mirada"), "orient": per.get("orient"),
            "sexo": per.get("sexo"), "edad": per.get("edad"), "animo": per.get("animo"), "lugar_ref": lug,
            "dice_ref": p.get("dice")}


# ---------------------------------------------------------------- texto: acción, plantilla, claves, categoría
def _accion(prompt, etiqueta_txt=None):
    p = prompt or ""
    m = re.search(r"Acción:\s*(.*?)\s*(?=El paquete es el de la foto|\{ETIQUETA\}|Sin texto, subtítulos|Audioline:|$)",
                  p, re.S)
    if etiqueta_txt and m:
        a = m.group(1).split(etiqueta_txt[:40])[0].strip()
        return a
    if m:
        return m.group(1).strip()
    h = re.search(r"(Primer plano fijo de [^.]*\.)?.*?(Habla SOLO [^.]*\.)", p, re.S)
    return " ".join(x for x in (h.group(1), h.group(2)) if x).strip() if h else ""


def sin_vaso(tpl):
    """La plantilla SIN el vaso de bebida (para un producto que no se diluye: gotero sublingual, frasco de pastillas):
    «el vaso de {BEBIDA_CORTA} delante» → «el {PRODUCTO} apoyado en la mesa delante»; cada frase o cláusula (`;`) que
    nombra el vaso / la bebida / el sorbete se saca. PROPUESTA: nunca se probó así en Flow."""
    t = tpl or ""
    ya = "{PRODUCTO}" in t.split("Acción:")[0] and "Acción:" in t   # la escena ya lo pone en cuadro: no se duplica
    t = re.sub(r",? (?:el|un) vaso (?:de|con) \{BEBIDA(?:_CORTA)?\}(?: con sorbete)? delante",
               "" if ya else ", el {PRODUCTO} apoyado en la mesa delante", t)
    out = []
    for parte in re.split(r"(?<=[.;])\s+", t):
        if VASO_RE.search(parte):
            if parte.endswith(".") and out and out[-1].endswith(";"):
                out[-1] = out[-1][:-1] + "."
            continue
        out.append(parte)
    if out and out[-1].endswith(";"):
        out[-1] = out[-1][:-1] + "."
    return " ".join(out)


def tipo_forma(cat, accion, escena):
    """(forma_tipo, vaso) de una toma. vaso: «accion» = el vaso ES la acción (producto_y_vaso, hablar_con_vaso,
    revolver, sorbo, acercar) → sólo marcas que se diluyen · «accesorio» = el vaso sólo está (delante, en la mesada)
    → adaptable: sin bebida se propone sin vaso · None. Verter tiene sus variantes propias (CATEGORIAS)."""
    tipo = CATEGORIAS[cat]["tipo"]
    hay = bool(VASO_RE.search(f"{accion} {escena}"))
    if tipo == "solo_diluido" or cat.startswith("verter"):
        return tipo, ("accion" if hay else None)
    if tipo == "universal" and hay:
        return "adaptable", "accesorio"
    return tipo, None


def _escena(prompt):
    m = re.search(r"Escena:\s*(.*?)\s*(?=MANOS,|Acción:|Habla SOLO|$)", prompt or "", re.S)
    return m.group(1).strip() if m else ""


def _manos(prompt):
    m = re.search(r"(MANOS, del primer al último cuadro.*?)\s*(?=Acción:|$)", prompt or "", re.S)
    return m.group(1).strip() if m else None


def _audioline(prompt):
    m = re.search(r'Audioline:\s*"(.*?)"', prompt or "", re.S)
    return m.group(1) if m else None


def categoria(accion, estilo):
    if estilo == "animado_3d":
        return "personaje_habla"
    a = re.sub(r"no hay [^.;]*|no hay$", "", (accion or "").lower())
    a = re.sub(r"el (polvo|líquido) (se vierte|sale) directo[^.]*", "", a)
    vert = re.search(r"\bviert|\bverter\b|vierte\b", a)
    if vert and re.search(r"se pone roj|queda roj|se vuelve roj|cambia de color", a):
        return "verter_cambia_color"
    if vert:
        return "verter"
    if "revuelve" in a:
        return "revolver"
    if "sorbo" in a:
        return "sorbo"
    if re.search(r"gotero|pipeta|bajo la lengua", a):
        return "tomar_gotero"
    if "entra caminando" in a:
        return "entrar_con_productos"
    if re.search(r"\b(dos|tres|cuatro) paquetes|paquetes", a):
        return "varios_productos"
    prod, vaso = re.search(r"paquete|producto|frasco", a), "vaso" in a
    if prod and vaso:
        return "producto_y_vaso"
    if re.search(r"acerca (el|un|la) vaso", a):
        return "acercar_vaso"
    if prod:
        return "mostrar_producto"
    if vaso and re.search(r"en la (otra )?mano|en una mano|sostiene", a):
        return "hablar_con_vaso"
    if re.search(r"gesticul|mano abierta|manos abiertas|índice", a):
        return "hablar_gesticulando"
    if vaso:
        return "hablar_con_vaso"
    return "hablar_a_camara" if "habla" in a else "otra_accion"


def _sub(pat, rep, t):
    return re.sub(pat[3:], lambda _m: rep, t) if pat.startswith("re:") else t.replace(pat, rep)


def plantilla(txt, marcadores):
    """El prompt EXACTO con marcadores: {SEXO}/{EDAD} de la cabecera, {AUDIOLINE}, y los de las notas (en orden).
    Se saca lo que sólo vale al recrear una ref («, en lugar del stick…,»)."""
    t = txt or ""
    t = re.sub(r", en lugar del stick(?: y de la [^,]+)?,", "", t)
    t = re.sub(r"\[UGC, (?:FEMALE|MALE), \d+, ([A-Z]+)\.\]", r"[UGC, {SEXO}, {EDAD}, \1.]", t)
    t = re.sub(r'Audioline:\s*"[^"]*"', 'Audioline: "{AUDIOLINE}"', t)
    for pat, rep in marcadores:
        t = _sub(pat, rep, t)
    return t


def madre_desde_cero(tpl, estilo, escena=None, derivada=False):
    """Madre para un UGC SIN ref: sin «Recreá la foto adjunta 1…», sin los cambios contra la ref ni los sticks;
    adjunta 1 = la foto del AVATAR, adjunta 2 = el producto. Animado: la sala y los personajes salen de la Escena del
    a-roll (la madre original sólo decía «recreá la ref»); `derivada` = un close-up hecho desde la madre del plano general."""
    frases = re.split(r"(?<=[.])\s+", tpl)
    fuera = re.compile(r"Recreá|Cambios:|Único cambio|adjunta 1|stick", re.I)
    resto = [f for f in frases if not fuera.search(f)]
    if estilo == "animado_3d":
        if derivada:
            cab = ("Imagen de animación 3D estilo Pixar, encuadre vertical, DERIVADA de la madre del plano general "
                   "(imagen adjunta): misma sala, mismos personajes, misma luz.")
            return " ".join([cab] + resto)
        cab = "Imagen de animación 3D estilo Pixar, encuadre vertical. El {PRODUCTO} es el de la imagen adjunta."
        esc = [f for f in re.split(r"(?<=[.])\s+", escena or "") if f and not fuera.search(f)]
        resto = [f for f in resto if f not in esc]
        return " ".join([cab] + esc + resto)
    cab = ("La persona es la de la foto adjunta 1 (misma cara, ropa y pelo: la foto del avatar) y el producto que se ve "
           "es el {PRODUCTO} de la foto adjunta 2.")
    if resto and resto[0].lower().startswith("ugc"):
        return " ".join([resto[0], cab] + resto[1:])
    return " ".join([cab] + resto)


def claves(prompt_aroll, prompt_madre, extra=()):
    out = []
    for donde, p in (("a-roll", prompt_aroll or ""), ("madre", prompt_madre or "")):
        for pat, por in list(CLAVES) + [(x["re"], x["por_que"]) for x in extra]:
            m = re.search(pat, p)
            if m and not any(o["texto"] == m.group(0) for o in out):
                out.append({"texto": m.group(0), "por_que": por, "donde": donde})
    return out


def _qmatch(prompt, marcadores, marca):
    """El texto ORIGINAL que el marcador `marca` reemplaza (p. ej. el avatar o el lugar de la toma)."""
    for pat, rep in marcadores:
        if marca in rep:
            m = re.search(pat[3:], prompt) if pat.startswith("re:") else (pat if pat in prompt else None)
            if m:
                return m.group(0).rstrip(", ") if hasattr(m, "group") else m
    return None


# ---------------------------------------------------------------- armado de la tanda
def _forma(notas):
    if notas.get("forma"):
        return notas["forma"]
    return PRODUCTOS_CONOCIDOS.get(str(notas.get("producto_adjunto", "")).lower(), "otro")


def leer_tanda(T, notas):
    D = TN.dl_o(T, True)
    items, hist, ext = _items(D)
    usos, sin_origen = usos_entrega(D, notas)
    marc = [tuple(x) for x in notas.get("marcadores") or []]
    forma = _forma(notas)
    imgs = {i for i, it in items.items() if it.get("tipo") == "imagen"}
    por_nombre = {}
    for i in imgs:
        for n in (items[i].get("ren"), items[i].get("titulo"), (ext.get(i, {}).get("imagen_elegida") or {}).get("titulo")):
            if n:
                por_nombre[n] = i
    arolls = sorted(i for i, it in items.items() if str(it.get("tipo", "")).startswith("video"))

    def madre_de(it):
        for d in it.get("depende_de") or []:
            if d in imgs:
                return d
        for n in [it.get("iniciar")] + list(it.get("ingredientes") or []):
            if n in por_nombre:
                return por_nombre[n]
        return None

    # variantes bajadas -> (id del a-roll, envío, parte)
    baj = {}
    for p in sorted((D / "_flow" / "bajadas").rglob("*.mp4")):
        m = re.fullmatch(r"(.+)-(\d+)(?: \((\d+)\))?", p.stem)
        if not m:
            continue
        x, envio = m.group(1), int(m.group(3) or 0) + 1
        dueno, parte = (x, None) if x in items else ((x[:-1], x[-1]) if x[:-1] in items else (None, None))
        if dueno:
            baj.setdefault((dueno, envio), []).append({"archivo": p.name, "ruta": str(p), "parte": parte,
                                                       "usos": usos.get(p.stem, [])})

    n_int = notas.get("intentos") or {}

    def intentos_de(aid):
        """Un intento por envío del id (el último envío = el prompt de la extension)."""
        e = ext.get(aid, {})
        envios = sorted({k[1] for k in baj if k[0] == aid}) or [1]
        ep = e.get("prompt_video")
        previos = [h for h in hist.get(aid, []) if h["prompt"] != ep]
        out = []
        for j, env in enumerate(envios):
            ultimo = j == len(envios) - 1
            h = None if ultimo else (previos[-(len(envios) - 1 - j)] if len(previos) >= len(envios) - 1 - j else None)
            iid = aid if env == 1 else f"{aid}#{env}"
            it = items[aid] if ultimo or not h else {**items[aid], **h}
            var = baj.get((aid, env), [])
            us = [u for v in var for u in v["usos"]]
            est = ("usada" if any(u["uso"] == "usada" for u in us) else
                   "no_salio" if any(u["uso"] == "reemplazada" for u in us) else
                   "no_usada" if us else "sin_rastro")
            auto = {"usada": "entró: " + ", ".join(sorted({u["en"] for u in us if u["uso"] == "usada"})),
                    "no_salio": "reemplazada (viejo/): " + ", ".join(sorted({u["en"] for u in us})),
                    "no_usada": "sólo como alternativa (viejo/no_usadas/)",
                    "sin_rastro": "no aparece en ninguna pieza"}[est]
            out.append({"id": iid, "aroll_id": aid, "envio": env, "estado": est,
                        "porque": (n_int.get(iid) or {}).get("porque") or auto, "auto": auto,
                        "madre_id": madre_de(it), "prompt_aroll": (h or {}).get("prompt") if h else ep,
                        "modelo": (e.get("modelos") or {}).get("video"), "res": (e.get("modelos") or {}).get("res_video"),
                        "item": it, "variantes": var})
        return out

    # bases (sin la «r» del reintento) -> sus intentos
    def base_de(aid):
        etq = items[aid].get("etiqueta") or aid.rsplit("-", 1)[-1]
        m = re.fullmatch(r"(.*\d)(r+)", etq)
        b = aid[:-len(m.group(2))] if m else aid
        return b if b in items else aid

    bases = {}
    for a in arolls:
        bases.setdefault(base_de(a), []).append(a)
    for b in bases:
        bases[b].sort(key=lambda a: (len(a), a))

    def es_toma(b):
        md = madre_de(items[b])
        mn, _ = _num((items.get(md) or {}).get("etiqueta"))
        bn, bs = _num(items[b].get("etiqueta"))
        return mn is None or (bn == mn and not bs)

    madre_toma = {madre_de(items[b]): b for b in bases if es_toma(b)}
    usadas_como_madre = {x["madre_id"] for b in bases for a in bases[b] for x in intentos_de(a)}

    def registro(b, tipo):
        it0 = items[b]
        ints = [x for a in bases[b] for x in intentos_de(a)]
        usad = [x for x in ints if x["estado"] == "usada"]
        receta = (usad or ints)[-1]
        e_m = ext.get(receta["madre_id"] or "", {})
        p_a, p_m = receta["prompt_aroll"] or "", e_m.get("prompt_imagen") or (items.get(receta["madre_id"]) or {}).get("prompt_imagen") or ""
        estilo = "animado_3d" if re.search(r"\[ANIMADO|Pixar", p_a) else "ugc_realista"
        ref = it0.get("ref") or _ref(b)
        etq = it0.get("etiqueta") or b.rsplit("-", 1)[-1]
        madre0 = madre_de(it0)
        n_m, _ = _num((items.get(madre0) or {}).get("etiqueta"))
        fall_m = [{"id": i, "prompt": (ext.get(i) or {}).get("prompt_imagen"),
                   "porque": ((notas.get("madres") or {}).get(i) or {}).get("porque") or "madre que no usó ningún a-roll"}
                  for i in sorted(imgs - usadas_como_madre) if tipo == "toma" and n_m is not None
                  and _ref(i) == ref and _num(items[i].get("etiqueta"))[0] == n_m]
        auto = ("no_salio" if not usad else
                "probada" if ints[0]["estado"] == "usada" and not fall_m
                and all(x["estado"] != "no_salio" for x in ints) else "con_cuidado")
        nt = (notas.get("tomas") or {}).get(b) or {}
        acc = _accion(p_a, (notas.get("rellenos") or {}).get("ETIQUETA"))
        cat = categoria(acc, estilo)
        ri = receta["item"]
        adj_m = (items.get(receta["madre_id"]) or {}).get("adjuntos") or []
        ref_img = next((a for a in ((items.get(madre0) or {}).get("adjuntos") or []) if "LIMPIO" in a), None)
        pl = _planos(D, ref, etq) if estilo == "ugc_realista" else {}
        cab = re.search(r"\[UGC, (FEMALE|MALE), (\d+)", p_a)
        tpl_a, tpl_m = plantilla(p_a, marc), plantilla(p_m, marc)
        md0 = madre_desde_cero(tpl_m, estilo, _escena(tpl_a), derivada=any("MADRE" in a for a in adj_m))
        f_tipo, vaso = tipo_forma(cat, acc, _escena(p_a))
        var_usada = next((v for x in usad[-1:] for v in x["variantes"] if any(u["uso"] == "usada" for u in v["usos"])),
                         None) or next((v for v in receta["variantes"]), None)
        r = {"id": f"{T}-ref{ref}-{etq}", "tanda": T, "estilo": estilo, "ref": ref, "toma": etq, "aroll_id": b,
             "madre_id": receta["madre_id"], "receta": receta["id"], "categoria": cat,
             "accion_generica": CATEGORIAS[cat]["nombre"], "accion": acc, "escena": _escena(p_a), "manos": _manos(p_a),
             "audioline": _audioline(p_a), "guion": ri.get("guion"), "relleno_txt": ri.get("relleno_txt"),
             "voz": ri.get("voz"),
             "sexo": ({"FEMALE": "mujer", "MALE": "hombre"}[cab.group(1)] if cab else pl.get("sexo")),
             "edad_prompt": cab.group(2) if cab else None, "edad_ref": pl.get("edad"),
             "encuadre": {k: pl.get(k) for k in ("composicion", "tipo_imagen", "toma", "postura", "mirada_camara",
                                                  "orient", "animo")} if pl else {},
             "lugar": _qmatch(p_a, marc, "{LUGAR}") or pl.get("lugar_ref"), "avatar": _qmatch(p_a, marc, "{AVATAR}"),
             "producto_en_mano": bool(re.search(r"(sostiene|agarra|toma|levanta|inclina|muestra|acerca|en la mano)"
                                                r"[^.;]{0,60}\b(paquete|frasco|producto|gotero)"
                                                r"|(paquete|frasco|producto|gotero)s?\b[^.;]{0,30}abrazad", p_a, re.I)),
             "marca": notas.get("marca"), "forma_origen": forma, "forma_tipo": f_tipo, "vaso": vaso,
             "estado": nt.get("estado") or auto, "estado_auto": auto,
             "defecto": nt.get("defecto"), "como_se_evito": nt.get("como_se_evito"), "nota": nt.get("nota"),
             "reemplazo": nt.get("reemplazo"),
             "prompt_madre": p_m, "prompt_aroll": p_a,
             "aroll": {"modelo": receta["modelo"], "res": receta["res"], "modo": ri.get("modo"), "dur": ri.get("dur"),
                       "fonemas": ri.get("fonemas"), "copias": ri.get("copias"), "adjuntos": ri.get("adjuntos"),
                       "ingredientes": ri.get("ingredientes"), "iniciar": ri.get("iniciar")},
             "madre": {"id": receta["madre_id"], "modelo": (e_m.get("modelos") or {}).get("imagen"),
                       "titulo": (items.get(receta["madre_id"]) or {}).get("titulo"), "adjuntos": adj_m},
             "intentos": [{k: v for k, v in x.items() if k not in ("item", "prompt_aroll")}
                          | ({"prompt_aroll": x["prompt_aroll"]} if x["prompt_aroll"] != p_a else {}) for x in ints],
             "madres_falladas": fall_m,
             "claves": claves(p_a, p_m),
             "plantilla": {"aroll": tpl_a, "madre": tpl_m, "madre_desde_cero": md0},
             "variantes": {f: v for f, v in (CATEGORIAS[cat].get("variantes") or {}).items() if f != forma},
             "sin_vaso": ({"accion": _accion(sin_vaso(tpl_a)), "plantilla_aroll": sin_vaso(tpl_a),
                           "plantilla_madre": sin_vaso(md0)} if vaso == "accesorio" else None),
             "continuaciones": [], "_clip": var_usada["ruta"] if var_usada else None,
             "_ref_img": str(D / "_flow" / "refs" / ref_img) if ref_img else None}
        for x in r["intentos"]:
            for v in x["variantes"]:
                v.pop("ruta", None)
        return r

    tomas, conts = [], []
    for b in sorted(bases, key=lambda b: (_ref(b) or 0, b)):
        if es_toma(b) or madre_de(items[b]) not in madre_toma:
            tomas.append(registro(b, "toma"))
    por_aroll = {t["aroll_id"]: t for t in tomas}
    for b in sorted(bases, key=lambda b: (_ref(b) or 0, b)):
        if b in por_aroll:
            continue
        t = por_aroll[madre_toma[madre_de(items[b])]]
        c = registro(b, "continuacion")
        c["continuacion_de"] = t["aroll_id"]
        conts.append(c)
        t["continuaciones"].append(c["id"])
    meta = {"tanda": T, "carpeta": str(D), "marca": notas.get("marca"), "forma": forma,
            "producto_adjunto": notas.get("producto_adjunto"), "fecha": notas.get("fecha"),
            "tomas": len(tomas), "continuaciones": len(conts), "entrega_sin_origen": sin_origen,
            "se_diluye": notas.get("se_diluye", SE_DILUYE.get(forma, False)),
            "rellenos": {**(notas.get("rellenos") or {}), "forma": forma,
                         "se_diluye": notas.get("se_diluye", SE_DILUYE.get(forma, False)),
                         "adjunto": notas.get("producto_adjunto")}}
    return tomas, conts, meta


# ---------------------------------------------------------------- miniaturas y md
def _miniaturas(banco_dir, tomas):
    from ref_cache import duracion   # noqa: E402  (ffprobe; reuso)
    md = banco_dir / "miniaturas"
    md.mkdir(parents=True, exist_ok=True)
    for t in tomas:
        clip, ref = t.get("_clip"), t.get("_ref_img")
        if clip and Path(clip).exists():
            dst = md / f"{t['id']}.jpg"
            mitad = max(0.0, duracion(clip) / 2)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{mitad:.2f}", "-i", clip, "-frames:v", "1",
                            "-vf", "scale=270:-2", "-q:v", "4", str(dst)], capture_output=True)
            t["miniatura"] = f"miniaturas/{dst.name}" if dst.exists() else None
        if ref and Path(ref).exists():
            dst = md / f"{t['id']}-ref.jpg"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ref, "-vf", "scale=270:-2", "-q:v", "4", str(dst)],
                           capture_output=True)
            t["miniatura_ref"] = f"miniaturas/{dst.name}" if dst.exists() else None


def _llenar(tpl, rell, donde="aroll"):
    out = tpl
    for k, v in rell.items():
        if isinstance(v, dict):
            v = v.get(donde)
        if isinstance(v, str):
            out = out.replace("{" + k + "}", v)
    return out


def se_diluye_de(banco, forma, marca=None):
    """¿El producto se toma diluido en un vaso? Atributo de la MARCA (rellenos[marca].se_diluye); si no, el de su forma."""
    r = (banco.get("rellenos") or {}).get(marca or "") or {}
    return r["se_diluye"] if "se_diluye" in r else SE_DILUYE.get(forma, False)


def clasificar(banco, forma, se_diluye=None, estados=None):
    """(ofrecidas, excluidas) para un producto de `forma`. Ofrecidas: 🌐 universal (su estado) · misma forma (su estado) ·
    🔁 adaptable con otra forma = PROPUESTA ⚪ no_probada (vaso accesorio sin bebida → sin el vaso; verter → su variante)
    · 📌🥤 vaso en la acción sólo si `se_diluye` (otra forma → ⚪) · 📌 solo_su_forma sólo con su forma. Excluidas:
    [{id, estilo, categoria, motivo}]. «probada con polvo» ≠ «probada con gotero»."""
    dil = SE_DILUYE.get(forma, False) if se_diluye is None else se_diluye
    out, exc = [], []
    for t in banco.get("tomas", []):
        cat = CATEGORIAS.get(t["categoria"], CATEGORIAS["otra_accion"])
        tipo, origen = t.get("forma_tipo") or cat["tipo"], t.get("forma_origen")
        base = {"id": t["id"], "tanda": t["tanda"], "estilo": t["estilo"], "categoria": t["categoria"],
                "accion_generica": t.get("accion_generica"), "forma_tipo": tipo, "forma_origen": origen,
                "vaso": t.get("vaso"), "plantilla_aroll": t["plantilla"]["aroll"],
                "plantilla_madre": t["plantilla"]["madre_desde_cero"]}
        propuesta = (f"PROPUESTA: la intención de «{t['accion']}» ({t['estado']} con {origen}) llevada a {forma}; "
                     "no salió nunca en Flow.")
        x, motivo = None, None
        if origen == forma:
            x = {"estado": t["estado"], "accion": t["accion"], "nota": ""}
        elif tipo == "universal":
            x = {"estado": t["estado"], "accion": _accion(t["plantilla"]["aroll"]) or t["accion"],
                 "nota": f"{t['estado']} con {origen}: el gesto no depende de la forma"}
        elif tipo == "solo_su_forma":
            motivo = f"sólo con {origen} («{cat['nombre']}»)"
        elif tipo == "solo_diluido":
            if not dil:
                motivo = f"el vaso de bebida es la acción y {forma} no se toma diluido"
            else:
                x = {"estado": "no_probada", "accion": (cat.get("variantes") or {}).get(forma) or t["accion"],
                     "nota": propuesta + " El vaso pasa a ser el de esta marca ({BEBIDA})."}
        elif t.get("vaso") == "accesorio":
            if dil:
                x = {"estado": t["estado"], "accion": t["accion"],
                     "nota": f"{t['estado']} con {origen}: el vaso queda, con la bebida de esta marca ({{BEBIDA}})"}
            else:
                sv = t.get("sin_vaso") or {}
                x = {"estado": "no_probada", "accion": sv.get("accion") or t["accion"],
                     "plantilla_aroll": sv.get("plantilla_aroll"), "plantilla_madre": sv.get("plantilla_madre"),
                     "nota": propuesta + f" {forma} no tiene bebida: SIN el vaso (madre y a-roll)."}
        elif forma in (cat.get("variantes") or {}):
            x = {"estado": "no_probada", "accion": cat["variantes"][forma], "plantilla_aroll": None,
                 "nota": propuesta + " La madre también cambia (el producto en la mano del cuadro 0)."}
        else:
            motivo = f"sin variante para {forma}"
        if motivo:
            exc.append({"id": t["id"], "estilo": t["estilo"], "categoria": t["categoria"], "forma_tipo": tipo,
                        "estado_origen": t["estado"], "motivo": motivo})
        elif not estados or x["estado"] in estados:
            out.append({**base, **x})
    return out, exc


def filtrar(banco, forma, estados=None, se_diluye=None):
    """Las tomas que sirven para `forma` (las ofrecidas de `clasificar`)."""
    return clasificar(banco, forma, se_diluye, estados)[0]


def _cel(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def _bloque_toma(t, conts):
    ic = ESTADOS.get(t["estado"], "⚪")
    ti, tn = TIPOS[t["forma_tipo"]]
    fi = FORMAS.get(t["forma_origen"], ("📦", ""))[0]
    L = [f"#### {ic} `{t['id']}` · {t['accion_generica']} · {ti} {t['forma_tipo']} · {fi} {t['forma_origen']}", ""]
    imgs = [f'<img src="{p}" width="135" alt="{a}">' for p, a in ((t.get("miniatura_ref"), "ref"),
                                                                    (t.get("miniatura"), "clip")) if p]
    if imgs:
        L += [" ".join(imgs) + "  ", "<sub>cuadro de la ref · mitad del clip</sub>", ""]
    est = f"{ic} **{t['estado']}**"
    if t.get("defecto"):
        est += f" — defecto: {t['defecto']}"
    if t.get("como_se_evito"):
        est += f" · cómo se evitó: {t['como_se_evito']}"
    if t.get("nota"):
        est += f" · {t['nota']}"
    if t.get("reemplazo"):
        est += f" · reemplazo: {t['reemplazo'].get('archivo')} ({t['reemplazo'].get('como')})"
    L.append(f"- **Acción (tal cual):** {t['accion']}")
    L.append(f"- **Estado:** {est}")
    enc = t.get("encuadre") or {}
    toma_txt = " · ".join(str(x) for x in (enc.get("toma"), enc.get("composicion"), enc.get("tipo_imagen"),
                                           enc.get("postura"), enc.get("orient"),
                                           "mira a cámara" if enc.get("mirada_camara") else None) if x)
    L.append(f"- **Toma:** {toma_txt or '—'} · {t.get('sexo') or '—'} {t.get('edad_prompt') or ''} (ref {t.get('edad_ref') or '—'})"
             f" · lugar: {t.get('lugar') or '—'} · avatar: {t.get('avatar') or '—'} · producto en mano: "
             f"{'sí' if t.get('producto_en_mano') else 'no'}")
    a, m = t["aroll"], t["madre"]
    L.append(f"- **Flow:** a-roll {' '.join(x for x in (a.get('modelo'), a.get('res')) if x)} · {a.get('modo')} · {a.get('dur')} · "
             f"{a.get('fonemas')} fonemas · ingredientes {', '.join(a.get('ingredientes') or []) or '—'} · madre "
             f"{m.get('modelo')} «{m.get('titulo')}» (adjuntos: {', '.join(m.get('adjuntos') or []) or '—'})")
    if t["claves"]:
        L.append("- **Claves que la hicieron salir:** " + " · ".join(f"«{c['texto']}» ({c['por_que']})" for c in t["claves"]))
    if t["variantes"]:
        L.append("- **Con otra forma (PROPUESTA, no_probada):** " + " · ".join(
            f"{FORMAS.get(f, ('📦',))[0]} {f}: «{v}»" for f, v in t["variantes"].items()))
    if t.get("sin_vaso"):
        L.append("- **Sin bebida (💧 gotero sublingual, 💊 frasco · PROPUESTA ⚪ no_probada):** madre y a-roll SIN el vaso → "
                 f"«{t['sin_vaso']['accion']}»")
    if t["forma_tipo"] == "solo_diluido":
        L.append("- **Otra forma:** 📌🥤 el vaso de bebida ES la acción → sólo marcas que se toman diluidas (`se_diluye`; "
                 "con otra forma diluida, ⚪ no_probada); gotero sublingual o frasco: no se ofrece.")
    if conts:
        L.append("- **Continuaciones (otra toma sobre la misma madre):** " + " · ".join(
            f"`{c['id']}` {ESTADOS.get(c['estado'], '⚪')} «{c['accion']}»" for c in conts))
    malos = [x for x in t["intentos"] if x["estado"] != "usada"] + t.get("madres_falladas", [])
    if malos:
        L.append("- **Intentos que no entraron:** " + " · ".join(
            f"{x['id']} ({x.get('estado', 'madre')}): {x['porque']}" for x in malos))
    L += ["", "<details><summary>Plantilla (a-roll · madre desde cero)</summary>", "", "```text", t["plantilla"]["aroll"],
          "", t["plantilla"]["madre_desde_cero"], "```", "", "</details>",
          "<details><summary>Prompts EXACTOS enviados (madre · a-roll)</summary>", "", "```text", t["prompt_madre"], "",
          t["prompt_aroll"], "```", "", "</details>", ""]
    return L


def escribir_md(banco, banco_dir):
    tomas, conts = banco["tomas"], banco["continuaciones"]
    c_por = {}
    for c in conts:
        c_por.setdefault((c["tanda"], c["continuacion_de"]), []).append(c)

    def conteo(ts):
        n = {}
        for t in ts:
            n[t["estado"]] = n.get(t["estado"], 0) + 1
        return " · ".join(f"{ESTADOS.get(k, '⚪')} {k} {v}" for k, v in sorted(n.items(), key=lambda kv: list(ESTADOS).index(kv[0]) if kv[0] in ESTADOS else 9))

    ugc = [t for t in tomas if t["estilo"] != "animado_3d"]
    anim = [t for t in tomas if t["estilo"] == "animado_3d"]
    L = ["# BANCO DE TOMAS UGC", "",
         f"Actualizado {banco['actualizado']} · tandas: {', '.join(sorted(banco['tandas']))} · generado por "
         "`scripts/banco/banco_tomas.py` (no editar a mano: se regenera; lo curado va en `_notas/<T>.json`).", "",
         "Tomas que Flow **ya demostró que puede hacer**, con el prompt EXACTO que se mandó, para armar un UGC **desde "
         "cero** (sin ref). Cada una trae su PLANTILLA con marcadores ({PRODUCTO}, {ETIQUETA}, {BEBIDA}, {AVATAR}, "
         "{LUGAR}, {AUDIOLINE}…) y las CLAVES que la hicieron salir.", "",
         "**Leyenda.** Estado: " + " · ".join(f"{v} {k}" for k, v in ESTADOS.items()) + ". Forma de la toma: " +
         " · ".join(f"{v[0]} {k} ({v[1]})" for k, v in TIPOS.items()) + ". Forma del producto: " +
         " · ".join(f"{v[0]} {k}" for k, v in FORMAS.items()) + ".", "",
         "⛔ «probada con polvo» NO es «probada con gotero»: con otra forma sólo vale el estado de una toma 🌐 universal; "
         "la variante de una 🔁 adaptable es PROPUESTA ⚪ no_probada hasta que salga en Flow. Un gotero sublingual o un "
         "frasco NO tienen bebida: la toma con el vaso de accesorio se propone ⚪ sin vaso, y la que tiene el vaso en la "
         "acción (📌🥤) sólo se ofrece a marcas que se diluyen (`se_diluye`).", "",
         f"**Conteo.** UGC realista: {len(ugc)} ({conteo(ugc)}) · Animado 3D: {len(anim)} ({conteo(anim)}) · "
         f"continuaciones: {len(conts)}.", "",
         "**Desde cero:** `banco_tomas.py --forma <polvo|gotero|gotero_agua|frasco> [--marca M] [--resumen] [--animado]` → "
         "elegir tomas 🟢 (o 🟡 leyendo su "
         "defecto) → copiar la plantilla → completar los marcadores con la fila de su producto (abajo) → madre desde "
         "cero (adjunta 1 = avatar, adjunta 2 = producto) → `armar_bloques` / cola de Flow (`cola.py <T> --revisar`).", "",
         "## Rellenos por producto", "", "| producto | forma | se diluye | {PRODUCTO} | {BEBIDA} | adjunto |", "|---|---|---|---|---|---|"]
    for k, r in banco["rellenos"].items():
        L.append(f"| {_cel(k)} | {FORMAS.get(r.get('forma'), ('📦',))[0]} {r.get('forma')} | "
                 f"{'sí' if r.get('se_diluye') else 'no'} | {_cel(r.get('PRODUCTO'))} | "
                 f"{_cel(r.get('BEBIDA'))} | {_cel(Path(str(r.get('adjunto'))).name)} |")
    L.append("")
    for k, r in banco["rellenos"].items():
        if r.get("requisitos"):
            L += [f"**{k}** — requisitos: " + " · ".join(r["requisitos"]), ""]
    L += ["## UGC realista", ""]
    for cat in CATEGORIAS:
        ts = sorted([t for t in ugc if t["categoria"] == cat],
                    key=lambda t: (list(ESTADOS).index(t["estado"]) if t["estado"] in ESTADOS else 9, t["id"]))
        if not ts:
            continue
        ti, tn = TIPOS[CATEGORIAS[cat]["tipo"]]
        L += [f"### {CATEGORIAS[cat]['nombre']} · {ti} {CATEGORIAS[cat]['tipo']} ({len(ts)})", "", f"<sub>{tn}</sub>", ""]
        for t in ts:
            L += _bloque_toma(t, c_por.get((t["tanda"], t["aroll_id"]), []))
    L += ["## Animado 3D", "", "Personajes animados que hablan (ref 6 de H77: el producto como personaje en un juicio). "
          "Regla: UNA madre por espacio; el que habla DOMINA el cuadro (si no, close-up de él solo).", ""]
    for t in sorted(anim, key=lambda t: t["id"]):
        L += _bloque_toma(t, c_por.get((t["tanda"], t["aroll_id"]), []))
    (banco_dir / "BANCO-TOMAS.md").write_text("\n".join(L), encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- banco
def cargar(banco=BANCO):
    return _leer(Path(banco) / "tomas.json") or {"version": 1, "tandas": {}, "tomas": [], "continuaciones": []}


def agregar(T, banco=BANCO, notas_dir=None, miniaturas=True, verbose=True):
    """Lee la tanda T (sólo lectura) y la (re)escribe en el banco: tomas.json + BANCO-TOMAS.md (+ miniaturas/)."""
    banco_dir = Path(banco)
    banco_dir.mkdir(parents=True, exist_ok=True)
    notas = _leer(Path(notas_dir or banco_dir / "_notas") / f"{T}.json") or {}
    tomas, conts, meta = leer_tanda(T, notas)
    b = cargar(banco_dir)
    b["tomas"] = [t for t in b["tomas"] if t["tanda"] != T] + tomas
    b["continuaciones"] = [c for c in b["continuaciones"] if c["tanda"] != T] + conts
    b["tandas"][T] = meta
    if miniaturas:
        _miniaturas(banco_dir, tomas)
    else:
        viejo = {t["id"]: t for t in cargar(banco_dir)["tomas"]}
        for t in tomas:
            for k in ("miniatura", "miniatura_ref"):
                if viejo.get(t["id"], {}).get(k):
                    t[k] = viejo[t["id"]][k]
    for t in tomas + conts:
        t.pop("_clip", None)
        t.pop("_ref_img", None)
    b["rellenos"] = dict(RELLENOS_BASE)
    for m in b["tandas"].values():
        r = dict(m.get("rellenos") or {})
        if isinstance(r.get("ETIQUETA"), str):
            r["ETIQUETA"] = {"madre": r["ETIQUETA"], "aroll": r["ETIQUETA"]}
        b["rellenos"][m.get("marca") or m["tanda"]] = r
    b["categorias"] = CATEGORIAS
    b["actualizado"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    b["tomas"].sort(key=lambda t: (t["tanda"], t["estilo"] == "animado_3d", t["ref"] or 0, t["id"]))
    (banco_dir / "tomas.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    escribir_md(b, banco_dir)
    if verbose:
        print(resumen(b, T))
        print(f"-> {banco_dir / 'tomas.json'} · {banco_dir / 'BANCO-TOMAS.md'}")
    return b


def resumen(b, T=None):
    ts = [t for t in b["tomas"] if not T or t["tanda"] == T]
    out = []
    for est in ("ugc_realista", "animado_3d"):
        n = {}
        for t in ts:
            if t["estilo"] == est:
                n[t["estado"]] = n.get(t["estado"], 0) + 1
        out.append(f"{est}: {sum(n.values())} " + str(n))
    out.append(f"continuaciones: {len([c for c in b['continuaciones'] if not T or c['tanda'] == T])}")
    sin = [x for m in b["tandas"].values() if not T or m["tanda"] == T for x in m.get("entrega_sin_origen", [])]
    if sin:
        out.append("entrega sin origen (ni hash ni notas): " + ", ".join(sin))
    return " · ".join(out)


def _linea(x):
    return (f"{ESTADOS.get(x['estado'], '⚪')} {x['id']:<16} {TIPOS[x['forma_tipo']][0]:<3} {x['categoria']:<21} "
            f"{x['accion'][:105]}")


def _conteo(ofr, exc):
    n = {k: sum(1 for x in ofr if x["estado"] == k) for k in ESTADOS}
    return " · ".join(f"{ESTADOS[k]} {v}" for k, v in n.items() if v) + f" · excluidas {len(exc)}"


def listar_forma(b, forma, marca=None, animado=False, solo_conteo=False):
    """`--forma`: las UGC realistas (y las excluidas con su motivo) y el conteo; el animado aparte (detalle con --animado)."""
    dil = se_diluye_de(b, forma, marca)
    ofr, exc = clasificar(b, forma, dil)
    ugc = [x for x in ofr if x["estilo"] != "animado_3d"]
    ani = [x for x in ofr if x["estilo"] == "animado_3d"]
    exu = [e for e in exc if e["estilo"] != "animado_3d"]
    exa = [e for e in exc if e["estilo"] == "animado_3d"]
    out = [f"FORMA {forma}{' · ' + marca if marca else ''} · se diluye: {'sí' if dil else 'no'}"]
    if not solo_conteo:
        out += [_linea(x) for x in ugc]
        out += [f"✖  {e['id']:<16} {TIPOS[e['forma_tipo']][0]:<3} {e['categoria']:<21} {e['motivo']}" for e in exu]
    out.append(f"UGC realista: {len(ugc)} ofrecidas ({_conteo(ugc, exu)})")
    if animado and not solo_conteo:
        out += ["── Animado 3D ──"] + [_linea(x) for x in ani]
        out += [f"✖  {e['id']:<16} {e['motivo']}" for e in exa]
    out.append(f"Animado 3D: {len(ani)} ofrecidas ({_conteo(ani, exa)})" + ("" if animado else " · detalle: --animado"))
    return "\n".join(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    banco_dir = Path(a[a.index("--banco") + 1]) if "--banco" in a else BANCO
    if "--forma" in a:
        forma = a[a.index("--forma") + 1]
        marca = a[a.index("--marca") + 1] if "--marca" in a else None
        b = cargar(banco_dir)
        if "--json" in a:
            print(json.dumps(filtrar(b, forma, se_diluye=se_diluye_de(b, forma, marca)), ensure_ascii=False, indent=1))
        else:
            print(listar_forma(b, forma, marca, animado="--animado" in a, solo_conteo="--resumen" in a))
    elif "--resumen" in a:
        print(resumen(cargar(banco_dir)))
    else:
        tandas = [x for x in a if not x.startswith("--") and x not in (str(banco_dir),)]
        if not tandas or "--agregar" not in a:
            print(__doc__)
            sys.exit(1)
        for T in tandas:
            agregar(T.upper(), banco=banco_dir, miniaturas="--sin-miniaturas" not in a)
