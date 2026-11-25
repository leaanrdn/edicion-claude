# -*- coding: utf-8 -*-
"""html_produccion.py — el GEMELO .html del PDF de producción, 0 tokens por tanda (07-11).

Leandro 07-11: «lo mismo que los pdf, pero sin los renglones coloreados para copiar y un botón para copiar cada prompt
+ las referencias visuales posibles, y de guión»; «que sea un sistema, que no requiera de mucho uso de claude».

    python scripts/pdf/html_produccion.py <config.json> [--out X.html] [--cache DIR]

Lo llama SOLO `pdf_auditoria.build` justo después del .md (no fatal; `"html": false` en el config lo apaga), así que
todo PDF de producción que sale de la fábrica trae su `MENTRA-<T>-PRODUCCION.html` al lado. La CLI es para una tanda
ya hecha (no toca el config ni el PDF: escribe sólo el .html y los JPG de caché).

Qué trae (mismas secciones, mismo orden y mismo texto legible que el PDF — sale de la MISMA copia de `legible.py`):
  · sin los 4 renglones de color; en su lugar UN botón Copiar por prompt que copia EXACTAMENTE el mismo texto
    (`pdf_auditoria.texto_copiable` / `partes_celda`, la función que también usa el PDF). Naranja = Nanobanana y
    PROMPT DE IMAGEN · morado = Veo y bloque completo · gris = la ruta del clip en las filas DEL BANCO.
  · cuadros de la referencia (JPG 360 px, caché en `analisis/_img-<t>/clips/`, adentro del .html como data URI → un
    solo archivo que anda sin internet): REFERENCIA, CLIPS SUPERIMPORTANTES, ENDCARD · 3 por b-roll a generar
    (15/50/85 % de su plano en la ref, de la nota `PRxx plano N · t0-t1 s`) · 1 del clip real en DEL BANCO · en los
    bloques, el de su plano si la nota lo trae, si no el de REFERENCIA. Sin video o sin tiempo: sin cuadro y aviso.
  · guión: arriba de cada pieza, el guión corrido por bloque (`legible._guion`) o la cita de EL VO; cada b-roll con
    su oración y el tramo en azul (legible) o «entra en [ETIQUETA] · PRxx @ t s» si el doc no trae tramo.
El diseño vive en `plantilla_html_produccion/index.html` (UN archivo); acá sólo se arman los datos. La misma plantilla
SIN datos es el visor publicado en claude.ai: se le suelta el .html y lo dibuja.

07-11 (Leandro aprobó el rediseño del doc de producción: «si, hazlo»; spec `diseno_doc/project/Html.dc.html`): una pieza
que trae GUIÓN + BLOQUES DE PRODUCCIÓN + PROMPT DE IMAGEN (o `"omni": {"doc": …}`) sale en ORDEN DE FLUJO — cabecera con
4 datos y la miniatura de la referencia · «El video, en orden» · «Orden de trabajo» como riel (madre = cuadro relleno,
derivada = cuadro de contorno con el nombre de su madre, video = círculo) con un botón por paso. El orden y los textos
salen de `flujo_produccion.py`, la MISMA fuente que el PDF: los botones van en `flujo_produccion.orden_copias` (el orden
de los renglones del PDF). Si la pieza no cierra (ValueError) o no es de producción, layout viejo. Pieza omni = sólo el
aviso «va en Google Omni». Los datos del flujo van en `P["flujo"]`; `P["secciones"]` lleva sólo las `extras`.
"""
import argparse
import base64
import contextlib
import copy
import hashlib
import io
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
E = AQUI.parents[1]                                   # EdicionClaude (este archivo vive en scripts/pdf/)
if not (E / "pdf_auditoria.py").is_file():            # copia de prueba fuera del repo
    E = Path(r"C:\Users\user\Downloads\EdicionClaude")
DL = E.parent                                         # Downloads
BANCO = DL / "BANCO CLIPS MENTRA LABS"                # las rutas del <code> de DEL BANCO son relativas a esta carpeta
PLANTILLA = AQUI / "plantilla_html_produccion" / "index.html"
ANCHO = 360                                           # px de cada cuadro (JPG)
CALIDAD_FFMPEG = 5                                    # -q:v (2 = mejor … 31 = peor): 5 ≈ 20 KB a 360 px
CALIDAD_PIL = 78
FRACCIONES = ((0.15, "inicio"), (0.50, "medio"), (0.85, "final"))   # dentro del plano, lejos del corte

for p in (E, E / "scripts" / "pdf", AQUI):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import frames_clave as FC                             # noqa: E402  buscar_video · tramo · frame (ffmpeg)
import legible as L                                   # noqa: E402  legible · _guion · _entra · _etqs
import flujo_produccion as F                          # noqa: E402  pieza · orden_copias · extras (el mismo que el PDF)
if str(E / "scripts" / "comun") not in sys.path:
    sys.path.insert(0, str(E / "scripts" / "comun"))
import etiqueta_mentra as EM                          # noqa: E402  FOTO · con_frasco

# 07-11 (Leandro): «si un prompt necesita el frasco Mentra de referencia, debes poner "C:\\Users\\user\\Downloads\\
# AVATARS\\productoMentra.png" ahí a la izquierda» → caja a la IZQUIERDA del prompt: miniatura + ruta + «Copiar ruta»
FOTO_FRASCO = EM.FOTO
_GOTERO_REF = re.compile(r"MENTRA LABS dropper (?:bottle )?image", re.I)


def necesita_frasco(texto):
    """¿el prompt (Nanobanana u Omni) pide el frasco Mentra en cuadro? Sí si declara la imagen del gotero («MENTRA LABS
    dropper image», Omni) o si nombra Mentra FUERA de las comillas: en Omni la voz va entre comillas y puede decir
    «Mentra» sin que el frasco esté; el gotero DIBUJADO («MENTRA» en mayúscula, entre comillas) no pide la foto."""
    import html as _h
    t = _h.unescape(L._txt(texto) if "<" in str(texto or "") else str(texto or ""))   # el texto copiable trae &quot;
    if _GOTERO_REF.search(t):
        return True
    return EM.con_frasco(re.sub(r'"[^"]*"|“[^”]*”', " ", t))


def _pa():
    """pdf_auditoria (texto_copiable · partes_celda · normalizar_cierre). Si el que corre es el propio
    pdf_auditoria (`__main__`), se usa ése: importarlo de nuevo registra las fuentes otra vez."""
    m = sys.modules.get("__main__")
    if m is not None and hasattr(m, "texto_copiable") and hasattr(m, "partes_celda"):
        return m
    import pdf_auditoria
    return pdf_auditoria


# ───────────────────────────── marcado reportlab → HTML seguro ─────────────────────────────

# los colores del config pasan a TOKENS de la plantilla (claro/oscuro): un hex suelto no se lee en el tema oscuro
COLORES = {"#1565C0": "c-azul", "#D32F2F": "c-relleno", "#2E7D32": "c-producto", "#00838F": "c-espacio",
           "#E65100": "c-persona", "#7B1FA2": "c-derivada", "#C0392B": "c-rojo", "#C62828": "c-rojo",
           "#B23A2E": "c-rojo", "#888888": "c-mut", "#666666": "c-mut", "#555555": "c-mut", "#6B6B6B": "c-mut",
           "#333333": "c-ink2", "#0F6E56": "c-acc", "#FF6A00": "c-naranja", "#8B00FF": "c-morado",
           "#7A00E6": "c-morado", "#E35D00": "c-img"}     # 07-11: colores del rediseño (pdf_flujo)
_TAGS = {"b": "b", "strong": "b", "i": "i", "em": "i", "u": "u", "code": "code", "super": "sup", "sup": "sup",
         "sub": "sub", "strike": "s"}
COLOR_SIN_TOKEN = set()


def _clases_font(attrs):
    cl = []
    m = re.search(r"color\s*=\s*['\"]?(#[0-9A-Fa-f]{6})", attrs)
    if m:
        c = COLORES.get(m.group(1).upper())
        if c:
            cl.append(c)
        else:
            COLOR_SIN_TOKEN.add(m.group(1).upper())
    m = re.search(r"size\s*=\s*['\"]?([\d.]+)", attrs)
    if m:
        s = float(m.group(1))
        cl.append("fs-xs" if s <= 7 else "fs-s" if s < 10 else "fs-l")
    return cl


def a_html(s):
    """marcado de reportlab (<b> <i> <br/> <font color/size> <code>) → HTML con sólo etiquetas permitidas y clases de
    la plantilla. Lo que no se conoce se cae (el texto queda). El visor vuelve a filtrar al dibujar."""
    if s is None:
        return ""
    out = []
    for parte in re.split(r"(<[^>]*>)", str(s)):
        if not parte:
            continue
        if not parte.startswith("<"):
            out.append(re.sub(r"&(?!#?\w+;)", "&amp;", parte).replace(">", "&gt;"))
            continue
        m = re.match(r"<\s*(/?)\s*([a-zA-Z]+)([^>]*?)/?\s*>$", parte)
        if not m:
            out.append(parte.replace("<", "&lt;").replace(">", "&gt;"))
            continue
        cierre, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if tag == "br":
            out.append("<br>")
        elif tag == "font":
            out.append("</span>" if cierre else f"<span class=\"{' '.join(_clases_font(attrs))}\">")
        elif tag in _TAGS:
            out.append(f"<{cierre}{_TAGS[tag]}>")
    return "".join(out)


def _sin_rotulo(trozo):
    """«<b>Veo:</b><br/>prompt» → «prompt» (el rótulo lo pone la plantilla, al lado del botón)."""
    return re.sub(r"^\s*<b>(?:Nanobanana|Veo|Omni):</b>(?:<br/>)?\s*", "", trozo)


# ───────────────────────────── cuadros (caché + data URI) ─────────────────────────────

class Cuadros:
    """Cada imagen una vez: JPG de 360 px en la caché (si ya está, no se rehace) → data URI en `imgs` del .html."""

    def __init__(self, cache):
        self.cache = Path(cache)
        self.imgs = {}                  # clave → data URI
        self.hechos = self.reusados = 0
        self.avisos = []

    def _uri(self, p):
        clave = p.stem
        if clave not in self.imgs:
            self.imgs[clave] = "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode("ascii")
        return clave

    def foto(self, src):
        """Una imagen que el PDF ya trae (REFERENCIA, superimportantes, endcard) → 360 px. None si no está."""
        src = Path(str(src))
        if not src.is_file():
            self.avisos.append(f"falta la imagen {src}")
            return None
        dst = self.cache / f"{src.stem}-{ANCHO}.jpg"
        if dst.is_file() and dst.stat().st_mtime >= src.stat().st_mtime:
            self.reusados += 1
            return self._uri(dst)
        from PIL import Image
        self.cache.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            im = im.convert("RGB")
            if im.width > ANCHO:
                im = im.resize((ANCHO, max(2, round(im.height * ANCHO / im.width))), Image.LANCZOS)
            im.save(dst, "JPEG", quality=CALIDAD_PIL, optimize=True, progressive=True)
        self.hechos += 1
        return self._uri(dst)

    def ref(self, src, alto=240):
        """La foto de referencia (PNG con transparencia) sobre blanco, ≤ `alto` px → clave. None si no está."""
        src = Path(str(src))
        if not src.is_file():
            self.avisos.append(f"falta la foto de referencia {src}")
            return None
        dst = self.cache / f"ref-{src.name}-{alto}.jpg"   # 25-11: con extensión (m (24).png ≠ m (24).jpeg en AVATARS)
        if dst.is_file() and dst.stat().st_mtime >= src.stat().st_mtime:
            self.reusados += 1
            return self._uri(dst)
        from PIL import Image
        self.cache.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            im = im.convert("RGBA")
            fondo = Image.new("RGBA", im.size, (255, 255, 255, 255))
            fondo.alpha_composite(im)
            im = fondo.convert("RGB")
            if im.height > alto:
                im = im.resize((max(2, round(im.width * alto / im.height)), alto), Image.LANCZOS)
            im.save(dst, "JPEG", quality=CALIDAD_PIL, optimize=True, progressive=True)
        self.hechos += 1
        return self._uri(dst)

    def cuadro(self, video, t, prefijo=None):
        """El cuadro del segundo `t` de `video` (ffmpeg, `frames_clave.frame`) → clave. None si falla."""
        video = Path(video)
        nombre = f"{prefijo or video.stem}@{t:07.2f}".replace(".", "_")
        dst = self.cache / f"{re.sub(r'[^A-Za-z0-9_@-]', '', nombre)}.jpg"
        if dst.is_file() and dst.stat().st_size > 0:
            self.reusados += 1
            return self._uri(dst)
        if not FC.frame(video, t, dst, ancho=ANCHO, calidad=CALIDAD_FFMPEG):
            self.avisos.append(f"ffmpeg no sacó el cuadro {video.name} @ {t:.2f} s")
            return None
        self.hechos += 1
        return self._uri(dst)


def _duracion(video):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                           capture_output=True, text=True, timeout=30)
        return float(r.stdout.strip())
    except Exception:  # noqa: BLE001
        return None


def _fmt(x):
    return FC.fmt(x)


# ───────────────────────────── contexto de la tanda ─────────────────────────────

def _tandas(cfg):
    """«MENTRA-H72-PRODUCCION» → [H72] · «…H70-H73…» → [H70, H71, H72, H73] (doc de LO QUE FALTA de varias)."""
    nombre = Path(str(cfg.get("out", ""))).stem
    m = re.search(r"\b([RH])(\d{2,3})-[RH]?(\d{2,3})\b", nombre, re.I)
    if m and int(m.group(3)) >= int(m.group(2)):
        return [f"{m.group(1).upper()}{n}" for n in range(int(m.group(2)), int(m.group(3)) + 1)]
    return [x.upper() for x in re.findall(r"\b([RH]\d{2,3})\b", nombre, re.I)]


def _carpetas(tandas):
    """Downloads/<T>*/ con `_referencias/` (la misma regla que `fabrica.receta_config`)."""
    out = []
    for T in tandas:
        out += [d for d in sorted(DL.glob(f"{T}*")) if d.is_dir() and re.fullmatch(rf"{T}(-[A-Z0-9]+)*", d.name, re.I)]
    return out


def _cache_por_defecto(cfg, tandas):
    for v in cfg.get("videos", []):
        for s in v.get("secciones") or []:
            if s.get("t") == "REFERENCIA" and s.get("img"):
                return Path(s["img"]).parent / "clips"
    return E / "analisis" / f"_img-{(tandas[0] if tandas else 'x').lower()}" / "clips"


def _nota(fila):
    """La nota de la referencia (último <i>…</i> de la casilla de prompts) del config CRUDO."""
    m = re.findall(r"<i>(.*?)</i>", str(fila[-1]), re.S)
    return m[-1] if m else ""


def _ref_de(nota, ref_pieza):
    m = re.search(r"\b([A-Z]{1,4}\d{1,3}[a-z]?)\s+planos?\b", L._txt(nota))
    return m.group(1) if m else ref_pieza


_PLANO_RE = re.compile(r"\b([A-Z]{1,4}\d{1,3}[a-z]?)\s+planos?\s+(\d+[a-z]?)(?:\s*\([^)]*\))?"
                       r"(?:\s*·\s*(\d+(?:,\d+)?)\s*(?:-|a)\s*(\d+(?:,\d+)?)\s*s)?")


def _plano_nota(nota):
    """«PR05 plano 48 (mitad izquierda) · 104,8-108,0 s» → ("PR05", "48", (104.8, 108.0)) · sin tiempo → (…, None).
    `frames_clave.tramo` no ve el tiempo cuando hay un paréntesis entre el plano y el «·»."""
    m = _PLANO_RE.search(L._txt(nota))
    if not m:
        return None, None, None
    tr = (FC.num(m.group(3)), FC.num(m.group(4))) if m.group(3) else None
    return m.group(1), m.group(2), tr


def _tramo_ref(fila, todo=True, planos=None):
    """(t0, t1) del plano en la ref: la nota (`_plano_nota`, después `frames_clave.tramo`); si la nota nombra el plano
    sin tiempo («PR01 plano 4 (estilo) · clip extra»), el tiempo de ESE plano en otra fila de la pieza (`planos`);
    `todo` = por último la fila entera, como `frames_clave`. En los bloques sólo la nota: un audioline con
    «de 2,5 a 3» no es un tiempo."""
    nota = _nota(fila)
    stem, plano, tr = _plano_nota(nota)
    tr = tr or (FC.tramo([nota]) if nota else None)
    if not tr and stem and planos:
        tr = planos.get((stem, plano))
    return tr or (FC.tramo(fila) if todo else None)


def _planos_de(secs):
    """{(ref, plano): (t0, t1)} con todos los tiempos que traen las notas de la pieza."""
    out = {}
    for s in secs:
        for fila in (s.get("tabla") or {}).get("rows") or []:
            stem, plano, tr = _plano_nota(_nota(fila))
            if stem and tr:
                out.setdefault((stem, plano), tr)
    return out


def _sin_nota(s):
    """Lo mismo que hace legible con la casilla de prompts: fuera la nota de la referencia del final."""
    s = str(s)
    return s.rsplit("<br/><i>", 1)[0] if s.endswith("</i>") and "<br/><i>" in s else s


# ───────────────────────────── el armado ─────────────────────────────

def _uno(n, sing, plur):
    return f"{n} {sing if n == 1 else plur}"


def _datos_txt(d):
    """Los 4 datos de la cabecera de una pieza en flujo (ícono + texto), como en la spec: «7 bloques de unos 8,5 s» ·
    «4 madres y 3 derivadas» · «Referencia S03, nivel solución» · la carpeta de los clips."""
    out = []
    if d.get("bloques"):
        t = _uno(d["bloques"], "bloque", "bloques")
        if d.get("dur_media"):
            t += f" de unos {_fmt_s(d['dur_media'])} s" if d["bloques"] > 1 else f" de {_fmt_s(d['dur_media'])} s"
        out.append({"i": "reloj", "t": t})
    if d.get("madres"):
        t = _uno(d["madres"], "madre", "madres")
        if d.get("derivadas"):
            t += " y " + _uno(d["derivadas"], "derivada", "derivadas")
        out.append({"i": "familia", "t": t})
    if d.get("ref"):
        t = f"Referencia {L._txt(d['ref'])}"
        if d.get("nivel"):
            t += f", nivel {L._txt(d['nivel']).lower()}"
        out.append({"i": "libro", "t": t})
    if d.get("carpeta"):
        out.append({"i": "carpeta", "t": L._txt(d["carpeta"])})
    return out


def _fmt_s(x):
    """8.5 → «8,5» · 8.0 → «8»."""
    t = f"{float(x):.1f}".rstrip("0").rstrip(".")
    return t.replace(".", ",")


class Armado:
    def __init__(self, cfg, cache):
        self.PA = _pa()
        self.tandas = _tandas(cfg)
        self.carpetas = _carpetas(self.tandas)
        self.cuadros = Cuadros(cache or _cache_por_defecto(cfg, self.tandas))
        self.videos = {}
        self.avisos = []
        self.n = {"nano": 0, "veo": 0, "bloque": 0, "ruta": 0, "broll_gen": 0, "broll_gen_3": 0, "banco": 0,
                  "banco_1": 0, "bloques": 0, "bloques_plano": 0, "bloques_ref": 0, "sin_cuadro": [],
                  "ref": 0, "flujo": 0, "omni": 0}
        self.ids = set()

    def video(self, stem):
        if stem not in self.videos:
            self.videos[stem] = FC.buscar_video(stem, self.carpetas) if stem else None
        return self.videos[stem]

    def ref_frasco(self):
        """La caja de la izquierda: foto oficial del frasco + su ruta para adjuntarla (07-11)."""
        self.n["ref"] += 1
        return {"k": self.cuadros.ref(FOTO_FRASCO), "ruta": str(FOTO_FRASCO), "t": "Referencia · frasco Mentra"}

    def ref_archivo(self, ruta):
        """25-11: la caja «Adjuntá» de UN archivo de la línea de Flow (avatar, frasco): miniatura + nombre + ruta."""
        self.n["ref"] += 1
        return {"k": self.cuadros.ref(ruta, alto=360), "ruta": str(ruta), "t": Path(ruta).name, "av": True}

    # ── una parte copiable ──
    def parte(self, h, tipo=None, texto=None):
        if tipo and texto:
            self.n[tipo] += 1
            return {"h": h, "tipo": tipo, "c": texto}
        return {"h": h}

    def celda(self, crudo, leg):
        """[partes] de una casilla: lo que se ve (legible) + el texto que se copia (el MISMO que el PDF)."""
        partes = self.PA.partes_celda(leg)
        if partes is None:
            return [self.parte(a_html(leg))]
        out = []
        for trozo, rotulo, txt in partes:
            if rotulo == "Nanobanana":
                out.append({**self.parte(a_html(_sin_rotulo(trozo)), "nano", txt), "rot": "Nanobanana",
                            "frasco": necesita_frasco(txt)})
            elif rotulo in ("Veo", "Omni"):     # 07-11: el prompt Omni copia igual que el Veo (morado)
                out.append({**self.parte(a_html(_sin_rotulo(trozo)), "veo", txt), "rot": rotulo,
                            "frasco": rotulo == "Omni" and necesita_frasco(txt)})
            elif rotulo == "Audioline":
                out.append({**self.parte(a_html(trozo), "bloque", txt), "rot": "Bloque completo"})
            else:
                out.append(self.parte(a_html(trozo)))
        # verificación de que legible NO reordenó: el Veo y el bloque (que legible no toca) dan igual en crudo y legible
        firma = lambda ps: [t for _, r, t in (ps or []) if r in ("Veo", "Omni", "Audioline")]   # noqa: E731
        if firma(self.PA.partes_celda(_sin_nota(crudo))) != firma(partes):
            raise ValueError("legible cambió el orden de las filas (el Veo/bloque crudo no coincide con el legible)")
        return out

    def seccion(self, sc, sl, ctx):
        S = {"t": a_html(sl.get("t", "")), "warn": bool(sl.get("warn"))}
        t = str(sl.get("t", ""))
        if sl.get("cita"):
            S["cita"] = a_html(sl["cita"])
            if ctx is not None and t.startswith("PROMPT DE IMAGEN"):   # el PDF le pone renglones naranja → el botón
                txt = self.PA.texto_copiable(sl["cita"])
                if txt:
                    self.n["nano"] += 1
                    S["copia"] = {"tipo": "nano", "c": txt, "rot": "Imagen"}
                if necesita_frasco(sl["cita"]):
                    S["ref"] = self.ref_frasco()
        if sl.get("texto"):
            S["texto"] = a_html(sl["texto"])
        if sl.get("bullets"):
            S["bullets"] = [a_html(b) for b in sl["bullets"]]
        if sl.get("img"):
            k = self.cuadros.foto(sl["img"])
            S["img"] = {"k": k, "cap": a_html(sl.get("img_cap", ""))}
        if sl.get("imgs"):
            S["imgs"] = [{"k": self.cuadros.foto(x["img"]), "cap": a_html(x.get("cap", ""))} for x in sl["imgs"]]
        if sl.get("tabla"):
            S["tabla"] = self.tabla(sc.get("tabla") or sl["tabla"], sl["tabla"], t, ctx)
        return S

    def tabla(self, tc, tl, t, ctx):
        filas_c, filas_l = tc.get("rows") or [], tl.get("rows") or []
        if len(filas_c) != len(filas_l):
            raise ValueError(f"«{t}»: legible cambió la cantidad de filas ({len(filas_c)} → {len(filas_l)})")
        cols = tl.get("cols") or []
        plano = len(cols) == 2 and t.startswith(("B-ROLL", "BLOQUES DE PRODUCCIÓN", "BLOQUES A-ROLL (POV"))
        T = {"modo": "plano" if plano else "tabla", "cols": [a_html(c) for c in cols],
             "widths": tl.get("widths") or [], "filas": []}
        for fc, fl in zip(filas_c, filas_l):
            if ctx is None:                                # tablas del cierre: el PDF no las pasa por _celda
                T["filas"].append({"celdas": [[{"h": a_html(x)}] for x in fl]})
                continue
            F = {"celdas": [self.celda(c, l) for c, l in zip(fc, fl)]}
            if any(p.get("frasco") for ps in F["celdas"] for p in ps):
                F["ref"] = self.ref_frasco()
            if plano:
                self.fila_plano(F, fc, fl, t, ctx)
            T["filas"].append(F)
        return T

    def fila_plano(self, F, fc, fl, t, ctx):
        """cuadros + «entra en …» + ruta del banco de una fila «plano | prompts»."""
        # la casilla EMPIEZA con «DEL BANCO» (la misma vara que `texto_copiable`): una nota de la ref que dice
        # «VIDEO (o DEL BANCO sublingual/)» es un b-roll a generar (H71 c5 B-ROLL 22, 07-11)
        banco = L._txt(str(fc[1])).upper().startswith("DEL BANCO")
        tr = _tramo_ref(fc, todo=t.startswith("B-ROLL"), planos=ctx["planos"])
        stem = _ref_de(_nota(fc), ctx["ref"])
        nombre = L._txt(re.split(r"<br\s*/?>", str(fl[0]))[0])
        F["cuadros"] = []
        if t.startswith("B-ROLL"):
            entra = L._entra(str(fc[0]))
            etqs = " + ".join(f"[{e}]" for e in L._etqs(entra)) or L._txt(entra)
            ora = "size=8 color='#333333'" in str(fl[0])
            if not ora:                                    # sin tramo en el doc: dónde entra y en qué segundo de la ref
                donde = f"entra en {etqs}" + (f" · {stem} @ {_fmt(tr[0])} s" if tr and stem else "")
                F["celdas"][0] = [{"h": a_html(_con_entra(str(fl[0]), donde))}]
        if banco:
            self.n["banco"] += 1
            m = re.search(r"<code>(.*?)</code>", str(fc[1]), re.S)
            rel = L._txt(m.group(1)) if m else ""
            if rel:
                ruta = BANCO / Path(rel)
                F["celdas"][1].append({**self.parte(f"<code>{a_html(rel)}</code>", "ruta", str(ruta)), "rot": "Ruta"})
                if ruta.is_file():
                    dm = re.search(r"</code>\s*\((\d+(?:[.,]\d+)?)\s*s\)", str(fc[1]))
                    dur = float(dm.group(1).replace(",", ".")) if dm else _duracion(ruta)
                    k = self.cuadros.cuadro(ruta, max(0.0, (dur or 1.0) / 2), prefijo=f"banco-{_corto(rel)}")
                    if k:
                        F["cuadros"].append({"k": k, "cap": "clip del banco"})
                        self.n["banco_1"] += 1
                else:
                    self._sin(F, nombre, ctx, f"no está el clip del banco «{rel}»")
            else:
                self._sin(F, nombre, ctx, "la fila DEL BANCO no trae la ruta")
            return
        if t.startswith("B-ROLL"):
            self.n["broll_gen"] += 1
            if not tr:
                return self._sin(F, nombre, ctx, "la nota no trae el tiempo del plano en la ref")
            v = self.video(stem)
            if not v:
                return self._sin(F, nombre, ctx, f"no encontré el video de {stem}")
            t0, t1 = tr
            for f, que in FRACCIONES:
                s = t0 + f * (t1 - t0)
                k = self.cuadros.cuadro(v, s)
                if k:
                    F["cuadros"].append({"k": k, "cap": f"{que} · {_fmt(s)} s"})
            if len(F["cuadros"]) == 3:
                self.n["broll_gen_3"] += 1
            else:
                self._sin(F, nombre, ctx, f"ffmpeg sacó {len(F['cuadros'])} de 3 cuadros")
            return
        # bloques (a-roll): el cuadro de su plano si la nota lo trae; si no, el de REFERENCIA
        self.n["bloques"] += 1
        v = self.video(stem) if tr else None
        if tr and v:
            s = (tr[0] + tr[1]) / 2
            k = self.cuadros.cuadro(v, s)
            if k:
                F["cuadros"].append({"k": k, "cap": f"su plano · {stem} @ {_fmt(s)} s"})
                self.n["bloques_plano"] += 1
                return
        if ctx.get("ref_k"):
            F["cuadros"].append({"k": ctx["ref_k"], "cap": "REFERENCIA"})
            self.n["bloques_ref"] += 1
        else:
            self._sin(F, nombre, ctx, "sin cuadro de REFERENCIA")

    def _sin(self, F, nombre, ctx, motivo):
        F["falta"] = motivo
        self.n["sin_cuadro"].append(f"{ctx['id']} {nombre}: {motivo}")

    def _ident(self, n):
        """id de la pieza para las anclas: «H70 · c4» → «c4»; si ya hay un «c4» (doc de varias tandas) → «h70-c4»."""
        corto = re.sub(r"[^a-z0-9-]", "", (n.split("·")[-1].strip() or n).replace(" ", "").lower()) or "pieza"
        ident = corto if corto not in self.ids else (re.sub(r"[^a-z0-9]+", "-", L._txt(n).lower()).strip("-") or corto)
        base, k = ident, 2
        while ident in self.ids:
            ident, k = f"{base}-{k}", k + 1
        self.ids.add(ident)
        return ident

    def pieza(self, vc, vl, tablero):
        if len(vc.get("secciones") or []) != len(vl.get("secciones") or []):
            raise ValueError(f"{vc.get('n')}: legible cambió la cantidad de secciones")
        n = str(vl.get("n", ""))
        for sc, sl in zip(vc["secciones"], vl["secciones"]):
            if sc.get("t") != sl.get("t"):
                raise ValueError(f"{n}: legible cambió el orden de las secciones («{sc.get('t')}» ≠ «{sl.get('t')}»)")
        ident = self._ident(n)
        fila_tab = next((r for r in (tablero or {}).get("rows", []) if L._txt(str(r[0])) == L._txt(n)), None)
        cols = [L._txt(str(c)).lower() for c in (tablero or {}).get("cols") or []]
        j = cols.index("formato") if "formato" in cols else 2        # tablero de a-roll: pieza · formato · …
        formato = L._txt(str(fila_tab[j])) if fila_tab and len(fila_tab) > j else ""
        if not formato:
            m = re.search(r"\(([^()]*)\)\s*$", L._txt(vl.get("archivo", "")))
            formato = m.group(1) if m else ""
        P = {"id": ident, "n": a_html(n), "archivo": a_html(vl.get("archivo", "")), "meta": a_html(vl.get("meta", "")),
             "badge": a_html(vl.get("veredicto_badge", "")), "mal": bool(vl.get("mal")), "formato": formato,
             "conteo": L._txt(vl.get("veredicto_badge", "")), "guion": None, "secciones": []}
        p = None
        if F.usa_flujo(vl):                 # 07-11: orden del flujo (la MISMA fuente que el PDF)
            try:
                p = F.pieza(vl)
            except ValueError as e:         # no cierra → layout viejo, como el PDF
                self.avisos.append(f"{L._txt(n)}: el orden del flujo no cierra ({e}) → layout viejo")
        if p is not None and p["omni"]:     # va en Google Omni: sólo el aviso (sin cuadros ni botones)
            doc = str(p["omni"]["doc"])
            P["flujo"] = {"omni": {"doc": doc, "archivo": Path(doc.replace("\\", "/")).name}}
            self.n["omni"] += 1
            return P
        ref = next((s for s in vc["secciones"] if s.get("t") == "REFERENCIA"), None)
        ref_stem = Path(ref["img"]).stem if ref and ref.get("img") else (
            (ref or {}).get("img_cap", "").split(" @")[0].strip() or None)
        ctx = {"id": ident, "ref": ref_stem, "planos": _planos_de(vc["secciones"]),
               "ref_k": self.cuadros.foto(ref["img"]) if ref and ref.get("img") else None}
        if vl.get("metricas_img"):
            P["metricas"] = {"k": self.cuadros.foto(vl["metricas_img"]), "cap": a_html(vl.get("metricas_cap", ""))}
        if p is not None:
            return self.pieza_flujo(P, vc, vl, p, ctx, ref)
        P["guion"] = self.guion(vc["secciones"])
        for sc, sl in zip(vc["secciones"], vl["secciones"]):
            P["secciones"].append(self.seccion(sc, sl, ctx))
        return P

    def _extra(self, sc, sl, ctx, mios):
        """una sección `antes`/`despues` con el renderer de siempre; suma sus copias a `mios` (orden del PDF)."""
        S = self.seccion(sc, sl, ctx)
        if S.get("copia"):
            mios.append((S["copia"]["tipo"], S["copia"]["c"]))
        for Fi in (S.get("tabla") or {}).get("filas", []):
            mios += [(x["tipo"], x["c"]) for celda in Fi.get("celdas", []) for x in celda
                     if x.get("tipo") and x.get("c") and x["tipo"] != "ruta"]
        return S

    def pieza_flujo(self, P, vc, vl, p, ctx, ref):
        """La pieza en ORDEN DE FLUJO (spec Html.dc.html): cabecera (formato + 4 datos + miniatura de la referencia) ·
        `antes` con el renderer de siempre · «El video, en orden» + «Orden de trabajo» (familias: imagen → sus videos
        → derivada → …) · `despues` con el renderer de siempre. Los textos que se copian: `pdf_auditoria.texto_copiable`
        (prompt) y `partes_bloque()["copias"]` (bloque), los mismos que pinta el PDF; al final se comparan con
        `flujo_produccion.orden_copias` (0 diferencias o aviso)."""
        d = p["datos"]
        self.n["flujo"] += 1
        formato = d.get("formato") or (F.visible(P["formato"]) if P["formato"] else "")
        FL = {"omni": None, "formato": formato, "datos": _datos_txt(d), "ref": None, "guion": [], "familias": [],
              "pasos": 0, "antes": [], "despues": []}
        if ref and ref.get("img") and ctx.get("ref_k"):
            cap = L._txt(ref.get("img_cap", ""))
            m = re.match(r"\s*(\S+)\s*@\s*([\d.,]+)\s*s", cap)
            corta = f"Referencia {m.group(1)} · {m.group(2).replace('.', ',')} s" if m else "Referencia"
            FL["ref"] = {"k": ctx["ref_k"], "cap": corta, "alt": cap or corta}
        for g in p["guion"]:
            FL["guion"].append({"n": g["n"], "parte": g["parte"] or "", "dur": g["dur"] or "", "imagen": g["imagen"],
                                "habla": g["habla"] or "", "madre_n": g["madre_n"], "madre_nombre": g["madre_nombre"],
                                "der": bool(g["es_derivada"])})
        # antes / despues: la sección CRUDA de cada una (trae las notas de la ref → cuadros), por posición en el config
        pos = {}
        for sc, sl in zip(vc["secciones"], vl["secciones"]):
            pos.setdefault(json.dumps(sl, ensure_ascii=False, sort_keys=True), []).append(sc)
        def cruda(sl):                                     # noqa: E306  p viene de un deepcopy: se empareja por valor
            lst = pos.get(json.dumps(sl, ensure_ascii=False, sort_keys=True)) or []
            return lst.pop(0) if lst else sl
        mios = []
        for sl in p.get("antes") or []:
            FL["antes"].append(self._extra(cruda(sl), sl, ctx, mios))
        for fam in p["familias"]:
            Fm = {"madre_n": fam["madre_n"], "madre_nombre": fam["madre_nombre"], "filas": []}
            for f in fam["filas"]:
                if f["tipo"] == "imagen":
                    FL["pasos"] += 1
                    sec = f["sec"]
                    R = {"tipo": "imagen", "paso": f["paso"], "madre": bool(f["es_madre"]), "nombre": f["nombre"],
                         "madre_n": f["madre_n"], "madre_nombre": f["madre_nombre"], "padre": f.get("padre_nombre"),
                         "bloques": list(f["bloques"]), "prompt": a_html(sec.get("cita", "")), "copia": None}
                    txt = self.PA.texto_copiable(sec.get("cita", ""))
                    if txt:
                        self.n["nano"] += 1
                        R["copia"] = {"tipo": "nano", "c": txt}
                        mios.append(("nano", txt))
                    fotos = F.adjuntos(sec)       # 25-11: la foto de cada archivo a adjuntar (= columna del PDF)
                    if fotos:
                        R["refs"] = [self.ref_archivo(x) for x in fotos]
                    elif necesita_frasco(sec.get("cita", "")):
                        R["ref"] = self.ref_frasco()
                    if sec.get("texto"):
                        R["texto"] = a_html(sec["texto"])
                    if sec.get("bullets"):
                        R["bullets"] = [a_html(b) for b in sec["bullets"]]
                else:
                    pb = f["partes"]
                    R = {"tipo": "video", "n": f["n"], "parte": pb["parte"] or "", "dur": pb["dur"] or "",
                         "cast": pb["cast"] or "", "habla": pb["habla"] or "", "relleno": pb["relleno"] or "",
                         "tec": list(pb["tec"] or []), "copias": []}
                    for rot, txt in pb["copias"]:
                        tipo = F._tipo(rot)
                        self.n[tipo] += 1
                        R["copias"].append({"tipo": tipo, "c": txt, "rot": rot})
                        mios.append((tipo, txt))
                Fm["filas"].append(R)
            FL["familias"].append(Fm)
        for sl in p.get("despues") or []:
            FL["despues"].append(self._extra(cruda(sl), sl, ctx, mios))
        oficial = F.orden_copias(p)
        if mios != oficial:
            dif = next((i for i, (a, b) in enumerate(zip(mios, oficial)) if a != b), min(len(mios), len(oficial)))
            self.avisos.append(f"{L._txt(P['n'])}: los botones NO coinciden con flujo_produccion.orden_copias "
                               f"({len(mios)} vs {len(oficial)}, primera diferencia #{dif})")
        P["flujo"] = FL
        return P

    def guion(self, secs):
        """El guión corrido arriba de la pieza: bloques numerados (sin relleno) y/o la cita de EL VO.
        07-11: el n.º sale de la CASILLA (`flujo_produccion.num_bloque`: `<font size=13><b>N</b></font>` o «N<br/>…»);
        el índice de fila sólo si la casilla no lo trae — partida la tabla por pasos, ya no vuelve a empezar en 1."""
        G = {"bloques": [], "vo": None}
        vo = next((s for s in secs if str(s.get("t", "")).startswith("EL VO") and s.get("cita")), None)
        if vo:
            G["vo"] = a_html(vo["cita"])
        k = 0
        for s in secs:
            t, tb = str(s.get("t", "")), s.get("tabla")
            if not (tb and t.startswith(("BLOQUES DE PRODUCCIÓN", "BLOQUES A-ROLL (POV"))):
                continue
            for fila in tb["rows"]:
                k += 1
                i = F.num_bloque(fila[0], k)
                partes = [L._txt(p) for p in re.split(r"<br\s*/?>", str(fila[0]))]
                etq = partes[2] if len(partes) > 2 and not partes[2].startswith("■") else ""
                # lo que se dice: la MISMA lectura que `legible._guion` (sin relleno ni «VO:»/«A:»), de esta fila sola
                for _i, txt in L._guion([{"t": t, "tabla": {"rows": [fila]}}]):
                    G["bloques"].append({"n": i, "etq": etq, "txt": txt})
        G["bloques"].sort(key=lambda b: b["n"])
        return G


def _corto(rel):
    return re.sub(r"[^A-Za-z0-9-]", "", Path(rel).stem)[:24] + "-" + hashlib.sha1(rel.encode("utf-8")).hexdigest()[:8]


def _con_entra(celda, donde):
    """Casilla izquierda legible sin oración: la línea gris «va en …» pasa a decir también dónde entra en la ref."""
    m = re.search(r"<font size=7 color='#666666'>(.*?)</font>", celda)
    if not m:
        return celda + f"<br/><font size=7 color='#666666'>{donde}</font>"
    previo = m.group(1)
    nuevo = f"{previo} · {donde}" if previo.startswith("va en") else donde
    return celda[:m.start(1)] + nuevo + celda[m.end(1):]


def _firma(cfg):
    return hashlib.sha256(json.dumps(cfg, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def datos(cfg_crudo, cache=None, fuente=None):
    """config CRUDO → (dict de datos para la plantilla, Armado). No modifica `cfg_crudo` (se verifica)."""
    antes = _firma(cfg_crudo)
    PA = _pa()
    crudo = copy.deepcopy(cfg_crudo)
    crudo["cierre"] = PA.normalizar_cierre(crudo.get("cierre"))
    err = io.StringIO()
    with contextlib.redirect_stderr(err):              # su aviso «b-roll SIN su oración» ya lo dio el PDF
        leg = L.legible(copy.deepcopy(crudo))
    A = Armado(crudo, cache)
    A.aviso_legible = err.getvalue().strip()
    if len(leg.get("videos", [])) != len(crudo.get("videos", [])):
        raise ValueError("legible cambió la cantidad de piezas")
    tablero = crudo.get("tablero")
    D = {"v": 2, "tanda": " · ".join(A.tandas), "titulo": a_html(leg.get("titulo", "")),
         "titulo_txt": L._txt(leg.get("titulo", "")), "subtitulo": a_html(leg.get("subtitulo", "")),
         "pie": a_html(leg.get("pie", "")), "generado": datetime.now().strftime("%d-%m-%Y %H:%M"),
         "fuente": fuente or "", "pdf": Path(str(leg.get("out", ""))).name,
         "resumen": [[a_html(t), a_html(b)] for t, b in leg.get("resumen") or []],
         "lectura": [[a_html(t), a_html(b)] for t, b in leg.get("lectura") or []],
         "tablero": None, "piezas": [], "cierre": []}
    if tablero:
        D["tablero"] = {"titulo": a_html(tablero.get("titulo", "TABLERO")), "cols": [a_html(c) for c in tablero["cols"]],
                        "widths": tablero.get("widths") or [], "nota": a_html(tablero.get("nota", "")),
                        "filas": [{"celdas": [[{"h": a_html(x)}] for x in r]} for r in tablero["rows"]]}
    for vc, vl in zip(crudo["videos"], leg["videos"]):
        D["piezas"].append(A.pieza(vc, vl, tablero))
    for b in leg.get("cierre") or []:
        D["cierre"].append({"t": a_html(b.get("t", "")),
                            "secciones": [A.seccion(s, s, None) for s in b.get("secciones") or []]})
    D["imgs"] = A.cuadros.imgs
    n = A.n
    D["stats"] = {k: (len(v) if isinstance(v, list) else v) for k, v in n.items()}
    D["stats"]["sin_cuadro_lista"] = list(n["sin_cuadro"])
    if _firma(cfg_crudo) != antes:
        raise RuntimeError("el config cambió mientras se armaba el .html (no debería tocarse)")
    return D, A


def _json_seguro(D):
    """JSON adentro de <script>: sin «<» (ni «</script>» ni «<!--» pueden cortar el bloque)."""
    return json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def pagina(D):
    """plantilla (fragmento Artifact) + datos → documento completo para abrir con doble clic."""
    frag = PLANTILLA.read_text(encoding="utf-8")
    frag = re.sub(r'(<script type="application/json" id="datos-produccion">)(.*?)(</script>)',
                  lambda m: m.group(1) + _json_seguro(D) + m.group(3), frag, count=1, flags=re.S)
    titulo = f"{D.get('tanda') or 'Doc'} · producción"
    frag = re.sub(r"<title>.*?</title>", f"<title>{titulo}</title>", frag, count=1, flags=re.S)
    return envolver(frag)


def envolver(frag):
    """fragmento de la plantilla → documento local completo (doctype, lang, charset, viewport). Sin datos
    (`envolver(PLANTILLA.read_text())`) es el visor tal cual se publica en claude.ai, para probarlo en local."""
    cabeza, _, cuerpo = frag.partition("<!--CUERPO-->")
    return ("<!doctype html>\n<html lang=\"es\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
            + cabeza.strip() + "\n</head>\n<body>\n" + cuerpo.strip() + "\n</body>\n</html>\n")


def escribir_html(cfg_crudo, out_html, cache=None, fuente=None, avisar=True):
    """config CRUDO (con las notas de la ref) → `out_html`. Devuelve la ruta, o None si el config no es un doc de
    producción. Avisa por stderr las filas sin cuadro; nunca corta por un cuadro."""
    if not (L.es_doc_produccion(cfg_crudo) or any(F.usa_flujo(v) for v in cfg_crudo.get("videos") or [])):
        return None
    D, A = datos(cfg_crudo, cache, fuente)
    out_html = Path(out_html)
    out_html.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_html.with_suffix(".html.tmp")
    tmp.write_text(pagina(D), encoding="utf-8")
    tmp.replace(out_html)
    if avisar:
        s = D["stats"]
        print(f"   html: {len(D['piezas'])} piezas ({s['flujo']} en orden de flujo · {s['omni']} en Omni) · botones {s['nano']} naranja · {s['veo'] + s['bloque']} morado · "
              f"{s['ruta']} ruta · {s['ref']} ref. frasco · cuadros {A.cuadros.hechos} nuevos + {A.cuadros.reusados} de la caché "
              f"({A.cuadros.cache}) · {out_html.stat().st_size / 1e6:.1f} MB")
        if A.n["sin_cuadro"]:
            print(f"~~ html_produccion: {len(A.n['sin_cuadro'])} filas sin cuadro: "
                  + " · ".join(A.n["sin_cuadro"][:10]) + (" …" if len(A.n["sin_cuadro"]) > 10 else ""), file=sys.stderr)
        for a in A.cuadros.avisos[:10]:
            print(f"~~ html_produccion: {a}", file=sys.stderr)
        for a in A.avisos:
            print(f"~~ html_produccion: {a}", file=sys.stderr)
        if COLOR_SIN_TOKEN:
            print(f"~~ html_produccion: colores sin token en la plantilla (salen en el color del texto): "
                  f"{', '.join(sorted(COLOR_SIN_TOKEN))}", file=sys.stderr)
    return out_html


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description="gemelo .html del PDF de producción (botón Copiar + cuadros + guión)")
    ap.add_argument("config", help="el _pdf-<t>-produccion.json (no se modifica)")
    ap.add_argument("--out", help="el .html (por defecto: al lado del PDF, `out` del config con .html)")
    ap.add_argument("--cache", help="carpeta de los JPG (por defecto: analisis/_img-<t>/clips/)")
    a = ap.parse_args(argv)
    p = Path(a.config)
    h0 = hashlib.sha256(p.read_bytes()).hexdigest()
    cfg = json.loads(p.read_text(encoding="utf-8"))
    out = Path(a.out) if a.out else Path(str(cfg["out"])).with_suffix(".html")
    if out.is_dir() or (a.out and not out.suffix):
        out = out / Path(str(cfg["out"])).with_suffix(".html").name
    try:
        rel = p.resolve().relative_to(E).as_posix()
    except ValueError:
        rel = p.name
    r = escribir_html(cfg, out, cache=a.cache, fuente=rel)
    if hashlib.sha256(p.read_bytes()).hexdigest() != h0:
        print(f"!! el config {p} cambió en disco mientras corría (¿la fábrica?)", file=sys.stderr)
        return 1
    if r is None:
        print(f"!! {p.name} no es un doc de producción (sin B-ROLL ni BLOQUES): no hay .html", file=sys.stderr)
        return 2
    print("OK ->", r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
