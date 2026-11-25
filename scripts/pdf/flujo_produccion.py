"""07-11 (Leandro aprobó el rediseño del doc de producción: «si, hazlo»): EL ORDEN DEL FLUJO DE TRABAJO de una pieza
de producción, una sola fuente para el PDF (`pdf_auditoria.build`) y el .html gemelo (`html_produccion.py`), así no
pueden divergir.

Una pieza «de producción» (`es_produccion`) trae BLOQUES DE PRODUCCIÓN (los bloques de Veo 3.1) + PROMPT DE IMAGEN
(Nanobanana). Qué imagen lleva cada bloque sale de la tabla «GUIÓN» (AROLL-PENDIENTES) o, si no está, de «ÍNDICE DE
BLOQUES DE GUIÓN» (columna «lo dice»: los docs de tanda de la fábrica); sin ninguna de las dos, sólo si la pieza tiene
UNA imagen (todos los bloques la llevan). Lo dicho sale del GUIÓN o, si no, de los Audioline (sin relleno ni «VO:»).

`pieza(v)` la reordena en FAMILIAS, en el orden en que se genera: cada imagen madre (por su primera aparición en el
video) → enseguida sus videos → cada derivada suya (por primer uso) → sus videos → la madre siguiente. El padre de una
derivada sale del «Sobre «X»» de su prompt.

Un video con `"omni": {"doc": "<ruta>"}` en el config no tiene pasos: sale sólo el aviso «Va en Google Omni: <doc>».

Si la pieza no cierra (un bloque nombra una imagen sin prompt, guión y bloques con distinta cantidad, un «Sobre «X»» que
no existe, un ciclo, varias imágenes sin tabla que diga cuál va en cada bloque), `pieza` levanta ValueError: el que
llama avisa y dibuja la pieza con el layout viejo. Nada de acá modifica el video que recibe (trabaja sobre copias)."""
import copy
import re
import sys
import unicodedata
from pathlib import Path

T_GUION = "GUIÓN"
T_INDICE = "ÍNDICE DE BLOQUES DE GUIÓN"
T_BLOQUES = "BLOQUES DE PRODUCCIÓN"
T_PROMPT = "PROMPT DE IMAGEN"
FLUJO_T = (T_GUION, T_INDICE, T_BLOQUES, T_PROMPT)     # las secciones que el flujo absorbe
SIN_DIBUJO = ("REFERENCIA", "RELLENO")    # REFERENCIA va en la cabecera; RELLENO lo dice la leyenda (tijera roja)
NUM_CELDA = re.compile(r"<font size=13><b>(\d+)</b></font>")   # n.º grande de la casilla 0 (legible lo arma así)
NUM_CRUDO = re.compile(r"^\s*(?:<b>)?(\d+)(?:</b>)?\s*(?:<br/>|$)")  # «1<br/>…» (config crudo) · «<b>1</b>» · «1»
ROJO = re.compile(r"<font color=['\"]#D32F2F['\"]>(.*?)</font>", re.S | re.I)
SOBRE = re.compile(r"Sobre «([^»]+)»")
DUR = re.compile(r"≈?\s*(\d+(?:[.,]\d+)?)\s*s\b")
QUIEN = re.compile(r"(?:(?<=^)|(?<=\s))[A-ZÁÉÍÓÚÑ][\wáéíóúñ]*:\s+")   # «VO: » «A: » del dualcast (= legible.QUIEN_RE)
AVATARS = Path(r"C:\Users\user\Downloads\AVATARS")
_CODE = re.compile(r"<code>([^<]+)</code>")


def adjuntos(sec):
    """25-11 (Leandro, H79-MX: «aca deberias poner la imagen del avatar asi yo se cual es el que tengo que adjuntar»):
    los ARCHIVOS de la línea de Flow de una imagen («adjuntá: `m (59).png` + `productoEmma.png` → renombrar …», la pone
    avatar_a_adjuntar en `sec['flow']`/`sec['texto']`) que existen en AVATARS, en orden, sin repetir -> [Path].
    Las imágenes de Flow («la imagen «…»») no tienen archivo y quedan fuera. Consumidores: pdf_flujo._fila_imagen
    (columna «Adjuntá» del PDF) y html_produccion.pieza_flujo (caja «Adjuntá» del .html)."""
    if not (sec or {}).get("flow"):
        return []
    out = []
    for nom in _CODE.findall(str(sec.get("texto") or "").split("→", 1)[0]):
        p = AVATARS / nom.strip()
        if p.is_file() and p not in out:
            out.append(p)
    return out


# ───────── texto ─────────
def _sin_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", str(s or ""))).replace("&amp;", "&").replace(
        "&lt;", "<").replace("&gt;", ">").strip()


def norm(s):
    """Clave de comparación de un nombre de imagen: sin tags, sin acentos, sólo letras/números, MAYÚSCULA."""
    s = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", str(s or "")))
    return re.sub(r"\W", "", "".join(c for c in s if not unicodedata.combining(c))).upper()


def nombre_sec(t):
    """«PROMPT DE IMAGEN (Nanobanana) — FRASCOCUENTA · derivada ← Frasco …» → «FRASCOCUENTA»."""
    if "—" not in t:
        raise ValueError(f"prompt sin nombre (falta «— NOMBRE»): {t!r}")
    return t.split("—", 1)[1].split("·")[0].strip()


def visible(nombre):
    """«FRASCOCUENTA» → «Frascocuenta» · «DOLOR 1/2» → «Dolor 1/2» (todo mayúscula → sólo la 1.ª); «Frasco» queda."""
    s = _sin_tags(nombre)
    return s[:1].upper() + s[1:].lower() if s.isupper() or s.islower() else s


def num_bloque(celda, i=None):
    """N.º de bloque leído de la CASILLA (`<font size=13><b>N</b></font>`, «N<br/>…», «<b>N</b>» o «N»); si la casilla
    no lo trae, `i` (el índice de fila). Así una tabla partida por pasos no vuelve a numerar desde 1."""
    s = str(celda or "")
    m = NUM_CELDA.search(s) or NUM_CRUDO.match(s)
    return int(m.group(1)) if m else i


def _dur(s):
    m = DUR.search(_sin_tags(s))
    return f"{m.group(1).replace('.', ',')} s" if m else None


def _dur_f(d):
    return float(d.replace(" s", "").replace(",", ".")) if d else None


def _limpio(habla):
    """Lo dicho para leer: sin «VO: »/«A: » del dualcast ni « / »."""
    return re.sub(r"\s+/\s+", " ", QUIEN.sub("", habla)).strip()


# ───────── pdf_auditoria (texto_copiable · partes_celda): EL texto que se copia vive allá, no se reescribe ─────────
def _pa():
    m = sys.modules.get("__main__")
    if m is not None and hasattr(m, "texto_copiable") and hasattr(m, "partes_celda"):
        return m
    if "pdf_auditoria" in sys.modules:
        return sys.modules["pdf_auditoria"]
    e = Path(__file__).resolve().parents[2]
    if not (e / "pdf_auditoria.py").is_file():
        e = Path(r"C:\Users\user\Downloads\EdicionClaude")
    if str(e) not in sys.path:
        sys.path.insert(0, str(e))
    import pdf_auditoria
    return pdf_auditoria


# ───────── qué es cada pieza ─────────
def _secs(v, prefijo):
    return [s for s in (v.get("secciones") or []) if str(s.get("t", "")).startswith(prefijo)]


def es_omni(v):
    o = v.get("omni")
    return isinstance(o, dict) and bool(o.get("doc"))


def es_produccion(v):
    """True si la pieza trae BLOQUES DE PRODUCCIÓN (con tabla) + algún PROMPT DE IMAGEN. Que además CIERRE (que se sepa
    qué imagen lleva cada bloque) lo dice `pieza`: si no, ValueError y layout viejo."""
    return any(s.get("tabla") for s in _secs(v, T_BLOQUES)) and bool(_secs(v, T_PROMPT))


def usa_flujo(v):
    """Candidata al layout nuevo: es de producción o va en Omni (igual hay que llamar a `pieza` y atajar ValueError)."""
    return es_omni(v) or es_produccion(v)


def motivo_viejo(v):
    """Por qué una pieza sale con el layout viejo ("" si sale con el nuevo)."""
    if es_omni(v):
        return ""
    if not es_produccion(v):
        t = " · ".join(sorted({str(s.get("t", "")).split(" ")[0] for s in v.get("secciones") or []}))
        falta = [x for x, ok in (("BLOQUES DE PRODUCCIÓN", any(s.get("tabla") for s in _secs(v, T_BLOQUES))),
                                 ("PROMPT DE IMAGEN", bool(_secs(v, T_PROMPT)))) if not ok]
        return f"sin {' ni '.join(falta)} (secciones: {t})"
    try:
        pieza(v)
        return ""
    except ValueError as e:
        return str(e)


# ───────── un bloque partido en lo que se ve ─────────
def partes_bloque(fila, i=None):
    """Fila de BLOQUES DE PRODUCCIÓN → {n, parte, dur, cast, habla, relleno, exp, acc, tec, copia, copias}.
    - n: de la casilla (o `i`); parte «Hook» / «Dolor 1/2»; dur «8,5 s» (sin «≈»);
    - cast: los renglones antes de «Audioline:» («[UGC, MALE, 40, ARGENTINIAN.]»);
    - habla: lo que se dice SIN el relleno (tal cual, con «VO:» si es dualcast) · relleno: lo rojo, "" si no hay;
    - exp / acc: el texto de «Expresiones:» / «ACCENT:» SIN el rótulo ("" si no está); tec: todos los renglones
      técnicos de después del Audioline, enteros y con su rótulo, en orden;
    - copia: EXACTAMENTE lo que copian hoy los renglones de color (`pdf_auditoria.partes_celda` → `texto_copiable`);
      copias: [(rótulo, texto)] por si una fila trajera más de un trozo copiable.
    Sin renglón «Audioline:», habla = la casilla entera en texto plano."""
    pa = _pa()
    c0 = str(fila[0]) if fila else ""
    trozos0 = c0.split("<br/>")
    dur = next((_dur(t) for t in trozos0[1:] if _dur(t)), None)
    parte = ""
    for t in trozos0[1:]:
        x = _sin_tags(t)
        if x and not DUR.fullmatch(x) and not re.fullmatch(r"de \d+", x):
            parte = visible(x)
            break
    copias = []
    for x in fila[1:] if fila else []:
        for _trozo, rotulo, txt in pa.partes_celda(x) or []:
            if rotulo and txt:
                copias.append((rotulo, txt))
    celda = next((str(x) for x in (fila[1:] if fila else []) if "Audioline" in str(x)),
                 str(fila[1]) if len(fila) > 1 else "")
    renglones = celda.split("<br/>")
    k = next((j for j, r in enumerate(renglones) if _sin_tags(r).startswith("Audioline")), None)
    if k is None:
        cast, habla, relleno, tec = "", _sin_tags(celda), "", []
    else:
        cast = " ".join(x for x in (_sin_tags(r) for r in renglones[:k]) if x)
        linea = renglones[k]
        relleno = " ".join(_sin_tags(m) for m in ROJO.findall(linea)).strip()
        dicho = _sin_tags(ROJO.sub(" ", linea))
        dicho = re.sub(r"^Audioline:\s*", "", dicho).strip()
        habla = re.sub(r'^"\s*|\s*"$', "", dicho).strip()
        tec = [x for x in (_sin_tags(r) for r in renglones[k + 1:]) if x]

    def rot(nombre):
        return next((re.sub(rf"^{nombre}:\s*", "", t) for t in tec if t.startswith(nombre + ":")), "")
    return {"n": num_bloque(c0, i), "parte": parte, "dur": dur, "cast": cast, "habla": habla, "relleno": relleno,
            "exp": rot("Expresiones"), "acc": rot("ACCENT"), "tec": tec,
            "copia": copias[0][1] if copias else "", "copias": copias}


# ───────── meta → datos ─────────
def _datos_meta(v):
    """→ (ref, nivel, carpeta, formato) leídos de `meta` (y del último paréntesis de `archivo` para el formato)."""
    meta = str(v.get("meta") or "")
    plano = _sin_tags(meta)
    m = re.search(r"Referencia\s+<b>([^<]+)</b>", meta) or re.search(r"Referencia\s+(\S+)", plano)
    ref = m.group(1).strip() if m else None
    nivel = None
    if ref and ref in plano:
        trozos = [t.strip(" .") for t in plano.split(ref, 1)[1].split("·")]
        nivel = trozos[1].split(".")[0].strip() if len(trozos) > 1 and trozos[1] else None
    c = re.search(r"van? a\s+<b>([^<]+)</b>", meta) or re.search(r"van? a\s+(\S+/)", plano)
    fm = re.search(r"Referencia\s+<b>[^<]*</b>\s*·[^·<]*·\s*<b>([^<]+)</b>", meta)
    if fm:
        formato = fm.group(1).strip()
    else:
        pa = re.findall(r"\(([^()]+)\)?", str(v.get("archivo") or ""))
        formato = _sin_tags(pa[-1]) if pa else None
    return ref, nivel or None, (c.group(1).strip() if c else None), (visible(formato) if formato else None)


# ───────── la pieza en orden de flujo ─────────
def _filas(secs, que):
    out = []
    for s in secs:
        out += list((s.get("tabla") or {}).get("rows") or [])
    if not out:
        raise ValueError(f"sin filas en {que}")
    return out


def _col(cols, *claves):
    """Índice de la columna cuyo encabezado (norm) empieza con alguna de las claves, o None."""
    for j, c in enumerate(cols or []):
        if any(norm(c).startswith(k) for k in claves):
            return j
    return None


def _celda(r, j):
    return str(r[j]) if j is not None and j < len(r) else ""


def _nombre_img(x):
    """«<b>FRASCO</b><br/>madre» → «FRASCO» · «Frasco» → «Frasco»."""
    m = re.search(r"<b>(.*?)</b>", x)
    return _sin_tags(m.group(1) if m else x.split("<br/>")[0])


def _guion_tabla(v):
    """(fuente, [(n, imagen, parte, dur, habla | None)]) desde GUIÓN o, si no, ÍNDICE DE BLOQUES DE GUIÓN ·
    (None, None) si no hay ninguna de las dos."""
    for pref in (T_GUION, T_INDICE):
        secs = [s for s in _secs(v, pref) if s.get("tabla")]
        if not secs:
            continue
        cols = secs[0]["tabla"].get("cols") or []
        # 12-11 (H74 c1): «lo dice» del ÍNDICE es la MADRE (quién habla), no la imagen del bloque; con `_col` por
        # orden de columna ganaba «lo dice» y «El video, en orden» ponía la madre en los 6 bloques. Manda «imagen».
        j_img = _col(cols, "IMAGEN")
        j_img = _col(cols, "LODICE") if j_img is None else j_img
        j_par = _col(cols, "PARTE", "ETIQUETA")
        j_dur = _col(cols, "DURACION")
        j_hab = _col(cols, "LOQUEDICE")
        if j_img is None:
            raise ValueError(f"la tabla «{secs[0]['t'][:40]}» no dice qué imagen lleva cada bloque")
        out = []
        for i, r in enumerate(_filas(secs, pref), 1):
            par = _celda(r, j_par)
            mp = re.search(r"<b>(.*?)</b>", par)
            parte = visible(_sin_tags(mp.group(1) if mp else par.split("<br/>")[0])) if par else ""
            out.append((num_bloque(r[0], i), _nombre_img(_celda(r, j_img)), parte,
                        _dur(_celda(r, j_dur)) or _dur(par), _sin_tags(_celda(r, j_hab)) if j_hab is not None else None))
        return pref, out
    return None, None


def pieza(v):
    """Video (ya pasado por `legible`) → {omni, datos, guion, familias, resto, antes, despues}. No modifica `v`.
    - datos: {bloques, dur_media, madres, derivadas, ref, nivel, carpeta, formato};
    - guion: [{n, parte, dur, habla (sin relleno), imagen, madre_n, madre_nombre, es_derivada}] en el orden del video;
    - familias: [{madre_n, madre_nombre, filas}] · fila imagen {tipo, paso, es_madre, nombre, madre_n, madre_nombre,
      padre_nombre, sec (la sección PROMPT original), bloques} · fila video {tipo, n, fila (la original), partes};
    - resto: las secciones que no son GUIÓN / ÍNDICE DE BLOQUES / BLOQUES / PROMPT, en su orden;
    - antes / despues: las de `resto` que se DIBUJAN (sin REFERENCIA, que va en la cabecera, ni RELLENO, que lo dice
      la leyenda), según estaban en el config antes o después de los prompts/bloques: CLIPS SUPERIMPORTANTES / ENDCARD
      / AVATAR ESTRELLA van antes de «El video, en orden»; B-ROLL A GENERAR / DEL BANCO, después del «Orden de trabajo».
    ValueError si la pieza no cierra (el que llama vuelve al layout viejo)."""
    v = copy.deepcopy(v)
    ref, nivel, carpeta, formato = _datos_meta(v)
    if es_omni(v):
        return {"omni": {"doc": str(v["omni"]["doc"]), "nota": str(v["omni"].get("nota") or "")},
                "datos": {"bloques": 0, "dur_media": None, "madres": 0, "derivadas": 0, "ref": ref,
                          "nivel": nivel, "carpeta": carpeta, "formato": formato},
                "guion": [], "familias": [], "resto": [], "antes": [], "despues": []}
    if not es_produccion(v):
        raise ValueError("no es pieza de producción (falta BLOQUES DE PRODUCCIÓN o PROMPT DE IMAGEN)")
    secs = v.get("secciones") or []
    filas_b = _filas([s for s in _secs(v, T_BLOQUES) if s.get("tabla")], T_BLOQUES)
    nums_b = [num_bloque(r[0], i) for i, r in enumerate(filas_b, 1)]
    if len(set(nums_b)) != len(nums_b):
        raise ValueError(f"bloques con número repetido: {nums_b}")
    fila_de = dict(zip(nums_b, filas_b))

    por, nombre = {}, {}
    for s in _secs(v, T_PROMPT):
        nom = nombre_sec(s["t"])
        k = norm(nom)
        if not k or k in por:
            raise ValueError(f"prompt de imagen sin nombre o repetido: {nom!r}")
        por[k], nombre[k] = s, visible(nom)

    fuente, tg = _guion_tabla(v)
    if tg is None:
        if len(por) != 1:
            raise ValueError(f"sin GUIÓN ni ÍNDICE DE BLOQUES y {len(por)} imágenes: no se sabe qué imagen lleva cada "
                             "bloque")
        unica = next(iter(por))
        fuente, tg = "BLOQUES", [(n, unica, "", None, None) for n in nums_b]
    if len(tg) != len(filas_b):
        raise ValueError(f"{fuente} tiene {len(tg)} filas y BLOQUES {len(filas_b)}")
    if [t[0] for t in tg] != nums_b:
        raise ValueError(f"la numeración de {fuente} {[t[0] for t in tg]} no coincide con la de BLOQUES {nums_b}")

    def padre(k):
        m = SOBRE.search(_sin_tags(por[k].get("cita", "")))
        if not m:
            if "derivada" in por[k]["t"].lower():
                raise ValueError(f"«{nombre[k]}» dice derivada pero su prompt no arranca «Sobre «X»»")
            return None
        p = norm(m.group(1))
        if p == k:
            return None
        if p not in por:
            raise ValueError(f"«{nombre[k]}» es derivada de «{m.group(1)}», que no tiene prompt")
        return p

    def raiz(k):
        vistos = [k]
        while padre(k):
            k = padre(k)
            if k in vistos:
                raise ValueError(f"ciclo de derivadas: {' → '.join(nombre[x] for x in vistos)}")
            vistos.append(k)
        return k

    usos, img_de = {}, []
    for n, im, *_ in tg:
        k = norm(im)
        if k not in por:
            raise ValueError(f"el bloque {n} lleva la imagen «{im}», sin prompt")
        img_de.append(k)
        usos.setdefault(k, []).append(n)
    orden = {n: j for j, n in enumerate(nums_b)}               # posición en el video de cada n.º de bloque
    primero = lambda k: orden[usos[k][0]] if usos.get(k) else len(nums_b) + 1   # noqa: E731
    raices = {k: raiz(k) for k in por}
    orden_prompt = {k: j for j, k in enumerate(por)}           # desempate: el orden del config
    madres = sorted(set(raices.values()),
                    key=lambda m: (min(primero(x) for x in por if raices[x] == m), orden_prompt[m]))
    n_madre = {k: i for i, k in enumerate(madres, 1)}

    familias, paso = [], 0
    for mk in madres:
        fam = [mk] + sorted((k for k in por if k != mk and raices[k] == mk), key=lambda k: (primero(k), orden_prompt[k]))
        filas = []
        for k in fam:
            paso += 1
            ids = usos.get(k, [])
            p = padre(k)
            filas.append({"tipo": "imagen", "paso": paso, "es_madre": k == mk, "nombre": nombre[k],
                          "madre_n": n_madre[mk], "madre_nombre": nombre[mk],
                          "padre_nombre": nombre[p] if p else None, "sec": por[k], "bloques": list(ids)})
            for n in ids:
                fila = fila_de[n]
                filas.append({"tipo": "video", "n": n, "fila": fila, "partes": partes_bloque(fila, n)})
        familias.append({"madre_n": n_madre[mk], "madre_nombre": nombre[mk], "filas": filas})

    guion = []
    for (n, _im, parte, dur, habla), k in zip(tg, img_de):
        pb = partes_bloque(fila_de[n], n)
        guion.append({"n": n, "parte": parte or pb["parte"], "dur": dur or pb["dur"],
                      "habla": habla if habla is not None else _limpio(pb["habla"]), "imagen": nombre[k],
                      "madre_n": n_madre[raices[k]], "madre_nombre": nombre[raices[k]], "es_derivada": k != raices[k]})

    durs = [_dur_f(g["dur"]) for g in guion if g["dur"]]
    idx_flujo = [j for j, s in enumerate(secs) if str(s.get("t", "")).startswith(FLUJO_T)]
    resto, antes, despues = [], [], []
    for j, s in enumerate(secs):
        t = str(s.get("t", ""))
        if t.startswith(FLUJO_T):
            continue
        resto.append(s)
        if not t.startswith(SIN_DIBUJO):
            (antes if j < idx_flujo[0] else despues).append(s)
    return {"omni": None,
            "datos": {"bloques": len(filas_b), "dur_media": round(sum(durs) / len(durs), 1) if durs else None,
                      "madres": len(madres), "derivadas": len(por) - len(madres), "ref": ref, "nivel": nivel,
                      "carpeta": carpeta, "formato": formato},
            "guion": guion, "familias": familias, "resto": resto, "antes": antes, "despues": despues}


def referencia(p):
    """La sección REFERENCIA de la pieza (miniatura + leyenda de la cabecera) o None."""
    return next((s for s in p["resto"] if str(s.get("t", "")).startswith("REFERENCIA")), None)


def extras(p):
    """Las secciones que se dibujan con el renderer de siempre (con los tokens nuevos): `antes` + `despues`."""
    return list(p.get("antes") or []) + list(p.get("despues") or [])


def _tipo(rotulo):
    return {"Nanobanana": "nano", "Audioline": "bloque"}.get(rotulo, "veo")


def copias_seccion(sec):
    """[(tipo, texto)] de una sección dibujada con el renderer de siempre: la cita si es PROMPT DE IMAGEN y cada casilla
    de su tabla por fila (`partes_celda`), en el orden del PDF."""
    pa = _pa()
    out = []
    if sec.get("cita") and str(sec.get("t", "")).startswith(T_PROMPT):
        t = pa.texto_copiable(sec["cita"])
        if t:
            out.append(("nano", t))
    for r in (sec.get("tabla") or {}).get("rows") or []:
        for x in r:
            out += [(_tipo(rot), t) for _tr, rot, t in pa.partes_celda(x) or [] if rot and t]
    return out


def orden_copias(p):
    """Los textos copiables de una pieza en el orden en que se dibujan: [(tipo, texto)], tipo «nano» (prompt de imagen)
    · «bloque» (bloque de Veo) · «veo» (prompt Veo/Omni de una tabla de b-roll). Orden: `antes` → familias (imagen →
    sus bloques → derivada → sus bloques…) → `despues`. Es el orden de los renglones del PDF y de los botones del
    .html: el test los compara uno a uno."""
    pa = _pa()
    out = []
    for s in p.get("antes") or []:
        out += copias_seccion(s)
    for fam in p["familias"]:
        for f in fam["filas"]:
            if f["tipo"] == "imagen":
                t = pa.texto_copiable(f["sec"].get("cita", ""))
                if t:
                    out.append(("nano", t))
            else:
                out += [(_tipo(rot), t) for rot, t in f["partes"]["copias"]]
    for s in p.get("despues") or []:
        out += copias_seccion(s)
    return out


if __name__ == "__main__":                    # python -P flujo_produccion.py <config.json> [«H70 · c4»…]
    import json
    sys.stdout.reconfigure(encoding="utf-8")
    cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    if not cfg.get("ya_legible"):
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from legible import legible
        cfg = legible(cfg)
    quiero = set(sys.argv[2:])
    for v in cfg.get("videos", []):
        if quiero and v.get("n") not in quiero:
            continue
        mot = motivo_viejo(v)
        if mot:
            print(f"{v.get('n')}: layout viejo — {mot}")
            continue
        p = pieza(v)
        if p["omni"]:
            print(f"{v.get('n')}: Va en Google Omni: {p['omni']['doc']}")
            continue
        d = p["datos"]
        orden = " → ".join(f["nombre"] for fam in p["familias"] for f in fam["filas"] if f["tipo"] == "imagen")
        print(f"{v.get('n')}: FLUJO · {d['bloques']} bloques ~{d['dur_media']} s · {d['madres']} madres + "
              f"{d['derivadas']} derivadas · {orden} · antes {[s['t'][:22] for s in p['antes']]} · despues "
              f"{[s['t'][:22] for s in p['despues']]}")
