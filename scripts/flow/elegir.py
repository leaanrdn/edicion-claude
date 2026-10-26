# -*- coding: utf-8 -*-
"""elegir.py — elige la MEJOR variante de cada cosa que Flow bajó, sin Claude ni Gemini (plan flow, punto 4).

    python scripts/flow/elegir.py <TANDA> [--id X] [--seco] [-v]

Lee `Downloads/<T>/_flow/cola.json` (qué se pidió) y `_flow/estado.json` (qué se bajó). Procesa los ítems
en estado `bajado` (con `--id X`, ése aunque ya esté `elegido`: re-elige). Por ítem:

  video_aroll   Whisper medium (el MISMO `transcribir.transcribir` que usa el editor) · similitud contra el
                `audioline` (motor de `qa_clips_generados`: norm/dicho) · FINAL CORTADO (palabras con duración real
                end-start>0,01; de las últimas 3 de ≥4 letras deben oírse 2 — el control de `mapear_pieza`) ·
                acento (regex NEUTRO de `qa_clips_generados`) · cadencia fon/s (misma cuenta que `cadencia_clip.py`,
                con las palabras ya transcriptas: no se carga un 2.º Whisper). Gana el que dice el bloque completo;
                ninguno → fallo «audio cortado» / «no dice el bloque» / «acento».
  video_broll   FILTRO, no juez (26-10): `freezedetect` (cuadro congelado > 0,5 s descarta) + Gemma local
                (`leer_frames --local`) sobre 3 cuadros: ¿se ve <lo pedido: prompt_imagen sin formato/edad/nacionalidad/
                pelo/luz/emoción, ≤30 palabras por cláusula>? (ORDENA) · ¿se ve <el sujeto: «Mujer», «Frasco de gotero
                Mentra»…>? (descarta sólo si no está NI el sujeto NI lo pedido en ≥2 de 3; escena distinta = ⚠ aviso) ·
                ¿texto/subtítulos superpuestos? (≥2 de 3 descarta, 1 penaliza) · ¿pipeta/gotero en la boca? (sólo si el
                prompt habla de gotero/boca; ≥1 descarta). El gusto de Leandro entre variantes que pasan NO se mide.
  imagen / imagen_fija   Gemma: ¿coincide con el prompt? (si no, ¿está el sujeto? → pasa con aviso) y, si el prompt
                nombra Mentra, ¿se ve la etiqueta del frasco?
  --seco con `favorito_leandro` (❤ en Flow) en estado.json: marca el ❤ y cuenta si pasa / si queda 1.º.

El ganador se COPIA a `destino` (estado `elegido` + `puntajes`). Sin ganador: estado `fallo` + `motivo`, y
`"regenerar": true` si `intentos` < 3. `--seco`: puntúa e imprime, no copia ni toca estado.json.

GPU: Whisper y Gemma se cargan UNA vez por corrida (primero Whisper, se libera, después Gemma), cada uno dentro de
`gpu_lock`; si hay OOM o poca VRAM se espera y se reintenta. Transcripts en caché en `<carpeta>/_variantes/_trans/`.
Rutas del contrato relativas («Downloads/…») se resuelven contra el HOME; absolutas se respetan.
0 tokens de Claude, 0 de Gemini.
"""
import gc
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

EDIC = Path(__file__).resolve().parents[2]
for _p in (str(EDIC / "scripts" / "verificar"), str(EDIC)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from _ruta import tanda as _tanda_dir                      # noqa: E402
from qa_clips_generados import norm, NEUTRO               # noqa: E402  (motor de comparación, ya probado)
import fonemas as _fon                                     # noqa: E402

import re as _re
_NEUTRO = _re.compile(NEUTRO, _re.I)

SIM_OK = 0.85            # similitud mínima contra el audioline para decir «dice el bloque»
FREEZE_MAX = 0.5         # s de cuadro congelado que descartan un b-roll
MATCH_MIN = 0.5          # fracción de cuadros (de 3) donde Gemma ve el sujeto
CAD_META = sum(_fon.ESTANDAR) / 2 / 8.0   # fon/s del estándar 112-119 en 8 s
MAX_INTENTOS = 3
COLA_AUDIO = re.compile(r"audio sin micr[oó]fono,? voz no aislada\.?|\bcorte\.?\s*$", re.I)
GOTERO = re.compile(r"gotero|pipeta|dropper|gotas|drops|lengua|tongue|boca|mouth|sublingual", re.I)
EXT_IMG = (".png", ".jpg", ".jpeg", ".webp")


# ─────────────────────────────────────────────── utilidades
def rp(p, tanda_dir):
    """Ruta del contrato -> Path real. Relativa «Downloads/…» = bajo el HOME; otra relativa = bajo la tanda."""
    q = Path(p)
    if q.is_absolute():
        return q
    if q.parts and q.parts[0].lower() == "downloads":
        return Path.home() / q
    return tanda_dir / q


def ascii_copia(f):
    """Windows: rutas con unicode -> copia temporal ASCII (ffmpeg/whisper). -> (ruta, es_temporal)."""
    s = str(f)
    if s.isascii():
        return s, False
    fd, t = tempfile.mkstemp(suffix=Path(s).suffix)
    os.close(fd)
    shutil.copyfile(s, t)
    return t, True


def duracion(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def tiene_audio(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                        "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return bool(r.stdout.strip())


def con_reintento(fn, que, intentos=4, espera=45):
    """OOM / VRAM justa -> esperar y reintentar (otro proceso usa la GPU)."""
    for i in range(intentos):
        try:
            return fn()
        except Exception as e:                       # noqa: BLE001
            m = str(e).lower()
            oom = "out of memory" in m or "libres" in m or "outofmemory" in type(e).__name__.lower()
            if not oom or i == intentos - 1:
                raise
            print(f"   ~ {que}: GPU sin memoria, espero {espera} s ({i + 1}/{intentos - 1})", file=sys.stderr)
            liberar_gpu()
            time.sleep(espera)


def liberar_gpu():
    gc.collect()
    try:
        import torch
        torch.cuda.empty_cache()
    except Exception:                                # noqa: BLE001
        pass


# ─────────────────────────────────────────────── estado.json (lectura-modificación por id: el runner escribe también)
class Estado:
    def __init__(self, path, seco):
        self.path, self.seco = path, seco

    def leer(self):
        return json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else {}

    def poner(self, id_, **campos):
        if self.seco:
            return
        est = self.leer()
        e = est.setdefault(id_, {})
        for k, v in campos.items():
            if v is None and k in ("regenerar",):
                e.pop(k, None)
            else:
                e[k] = v
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(est, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, self.path)


# ─────────────────────────────────────────────── A-ROLL
def transcribir_variante(f, modelo_w):
    """Transcript de una variante, con caché por (nombre, tamaño). -> (texto, words)."""
    cdir = Path(f).parent / "_trans"
    cp = cdir / (Path(f).stem + ".json")
    tam = Path(f).stat().st_size
    if cp.exists():
        try:
            j = json.loads(cp.read_text(encoding="utf-8"))
            if j.get("size") == tam:
                return j["texto"], j["words"]
        except Exception:                            # noqa: BLE001
            pass
    import transcribir as T
    ruta, tmp = ascii_copia(f)
    try:
        texto, words, _aviso = T.transcribir(ruta, modelo_w)
    finally:
        if tmp:
            os.unlink(ruta)
    cdir.mkdir(exist_ok=True)
    cp.write_text(json.dumps({"size": tam, "texto": texto, "words": words}, ensure_ascii=False), encoding="utf-8")
    return texto, words


def final_cortado(words, audioline):
    """Control de `mapear_pieza`: de las últimas 3 palabras (≥4 letras) del bloque deben oírse ≥2.
    Sólo cuentan palabras con duración real. Tolera variantes de escritura (cifras, tildes) con similitud ≥0,8.
    -> (cortado: bool, cola: [..])"""
    dichas = set(norm(" ".join(w["text"] for w in words if w.get("end", 0) - w.get("start", 0) > 0.01)).split())
    cola = [w for w in norm(audioline).split() if len(w) >= 4][-3:]
    if len(cola) < 2:
        return False, cola

    def oida(w):
        return w in dichas or any(SequenceMatcher(None, w, d).ratio() >= 0.8 for d in dichas)
    return sum(oida(w) for w in cola) < 2, cola


def puntuar_aroll(f, item, modelo_w):
    audioline = COLA_AUDIO.sub("", item.get("audioline") or "").strip()
    relleno = (item.get("relleno") or "").strip()
    if not tiene_audio(f):
        return {"ok": False, "motivo": "no dice el bloque (clip sin pista de audio)", "sim": 0.0, "score": 0.0}
    texto, words = transcribir_variante(f, modelo_w)
    dicho = norm(texto)
    if len(dicho.split()) < 3:
        return {"ok": False, "motivo": "no dice el bloque (sin voz)", "sim": 0.0, "score": 0.0, "texto": texto}
    base = norm(audioline)
    cand = [base] + ([norm(audioline + " " + relleno), norm(relleno + " " + audioline)] if relleno else [])
    sim = max(SequenceMatcher(None, dicho, c).ratio() for c in cand)
    cortado, cola = final_cortado(words, audioline)
    acentos = sorted(set(m.group(0).lower() for m in _NEUTRO.finditer(texto)))
    ws = [w for w in words if w.get("end", 0) - w.get("start", 0) > 0.01] or words
    habla = (ws[-1]["end"] - ws[0]["start"]) if ws else 0.0
    dur = duracion(f)
    fon = _fon.fonemas(texto)
    cad = round(float(fon / habla), 1) if habla > 0 else None
    cad_clip = fon / dur if dur else CAD_META
    r = {"sim": round(sim, 3), "fon": fon, "fon_s_hablando": cad, "fon_s_clip": round(cad_clip, 1),
         "dur": round(dur, 2), "texto": texto[:160], "ok": False}
    if cortado:
        r["motivo"] = "audio cortado (FINAL CORTADO: no se oye «" + " ".join(cola) + "»)"
    elif sim < SIM_OK:
        r["motivo"] = f"no dice el bloque (similitud {sim:.2f} < {SIM_OK})"
    elif acentos:
        r["motivo"] = "acento (" + ", ".join(acentos) + ")"
    else:
        r["ok"] = True
        r["motivo"] = None
    # desempate suave por cadencia (el motor ESTIRA la voz: más cerca del estándar = mejor)
    r["score"] = round(sim - 0.03 * min(1.0, abs(cad_clip - CAD_META) / 6.0), 4)
    return r


# ─────────────────────────────────────────────── VISUAL (Gemma local)
# 26-10: la pregunta salía de las 12 primeras palabras del prompt_imagen («selfie mirror shot», «Mujer argentina 60 años de
# pelo castaño…», «…mesa de madera junto») → Gemma decía «no» a 10 de 15 variantes buenas (4 ❤ de Leandro). Ahora se saca lo
# que un cuadro no puede confirmar (formato/cámara, nacionalidad, edad, pelo, encuadre, luz suelta, emoción) y se corta por
# cláusula, nunca a mitad de frase.
_FUERA = [
    r"^\s*sobre\s*«[^»]*»\s*:?",
    r"\bugc\b,?", r"\biphone( selfie)?( shot)?\b", r"\bselfie( mirror)?( shot)?\b:?", r"\bmirror shot\b",
    r"\bpov( en primera persona)?( de)?\b:?", r"\bvista cenital\b:?", r"\bcámara cenital( cercana)?\b", r"\ben plano cenital\b",
    r"\b(primer plano|plano detalle|plano medio|plano cercano|plano general|plano abierto|close-up)( corto| cercano| cenital| frontal)?"
    r"( del| de la| de los| de las| de)?\b:?",
    r"\brender 3d\b(( médico| pictórico| publicitario| ultrarrealista| realista| microscópico| macro| vertical| 9:16)\b)*( de tono \w+)?"
    r"( del| de la| de los| de las| de)?\b:?",
    r"\bover the shoulder( shot)?\b", r"\bmacro( shot)?( de| del)?\b:?", r"\b3d pixar\b", r"\b(vertical )?9:16\b", r"\bultrarrealista\b",
    r"\b(no text|sin texto|no dialogue)\b", r"\bnadie( más)? en cuadro( salvo [^.;]*)?", r"\bsin personas\b",
    r"(?<!de )\b(argentin[oa]s?|latin[oa]s?)\b", r"\b\d{1,2} años\b", r"\bcon canas\b",
    r"\b(de )?pelo (castaño|oscuro|negro|rubio|blanco|gris|canoso|corto|largo|lacio|liso|ondulado|enrulado|rizado|recogido|"
    r"suelto|teñido|rojo|colorado|morocho|entrecano|despeinado)[^,.;]*",          # el color/corte; «se acomoda el pelo» queda
    r"\b(no )?mira a cámara\b", r"\bvista de frente\b", r"\bde frente\b",
    r"\b((el|los|la|las) \w+ )?(llenan?|llenando) (medio|todo el) cuadro\b",
    r"\bs[oó]lo (las|la) manos?( en cuadro)?\b", r"\bfondo desenfocado\b", r"\bvista cercana\b",
]
_CLAUSULA_FUERA = re.compile(
    r"^((con )?luz\b|tono\b|mism[oa]s?\b|(vista )?(frontal|lateral)$|(de )?perfil$|"
    r"(cansad|angustiad|seren|aliviad|tranquil|preocupad|resignad|desanimad|frustrad|content|sonrient|expresiv|"
    r"relajad|feliz|triste|en calma|atent|concentrad|pensativ|molest|segur|seri)\w*$)", re.I)
_CORTE_NUCLEO = re.compile(r"\s(sobre|en|frente|junto|al lado|dentro|detrás|delante|debajo|bajo|encima|de pie|con|mientras|que|"
                           r"sentad\w*|acostad\w*|apoyad\w*|recostad\w*|parad\w*)\b", re.I)
_SOLO_MANOS = re.compile(r"^(las |unas |una |la )?manos?( de (una |un )?(mujer|hombre|persona))?$", re.I)
_GERUNDIO = re.compile(r"\b\w+(ando|iendo)\b[^,;]*", re.I)


def resumir(item, n=30):
    """Lo que se PIDIÓ ver (prompt_imagen sin lo que un cuadro no confirma), ≤n palabras cortando por cláusula.
    Override: item['sujeto']."""
    if item.get("sujeto"):
        return " ".join(item["sujeto"].split()[:n])
    t = (item.get("prompt_imagen") or item.get("prompt_video") or "").split("`")[0]   # colas viejas: «`Veo 3.1:`…»
    for pat in _FUERA:
        t = re.sub(pat, " ", t, flags=re.I)
    claus = []
    for frase in re.split(r"[.;:](?:\s|$)", t + " "):
        for c in frase.split(","):
            c = re.sub(r"\s+", " ", c).strip(" .,;:")
            if len(c) > 2 and not _CLAUSULA_FUERA.match(c):
                claus.append(c)
    out, nw = [], 0
    for c in claus:
        if out and nw + len(c.split()) > n:
            break
        out.append(c)
        nw += len(c.split())
    s = ", ".join(out)
    return s[:1].upper() + s[1:] if s else (item.get("id") or "")


def nucleo(item):
    """El sujeto/objeto principal (1.ª cláusula del resumen, sin dónde ni cómo): «Mujer», «Frasco de gotero Mentra»,
    «Manos de mujer sosteniendo la caja…». Es lo que tiene que estar sí o sí; lo demás (escena) sólo ordena."""
    if item.get("sujeto"):
        return item["sujeto"]
    r = resumir(item)
    # una cláusula que arranca con «desde/sobre/junto…» dice DÓNDE, no QUÉ («POV desde la cama»): se saltea
    claus = [x for x in r.split(", ") if not re.match(r"(desde|sobre|junto|frente|detrás|delante)\b", x, re.I)] or [r]
    s = re.sub(r"^(se ven? |en |de (?=una?\b))", "", claus[0].split("(")[0], flags=re.I).strip()
    c = _CORTE_NUCLEO.split(s, maxsplit=1)[0].strip(" ,.") or s
    if re.search(r"\s(un|una|el|la|los|las|de|del|y)$", c, re.I):
        c = s
    if _SOLO_MANOS.match(c):      # «Manos de mujer»: importa qué sostienen/hacen → el 1.er gerundio
        m = _GERUNDIO.search(r)
        if m:
            c += " " + _CORTE_NUCLEO.split(m.group(0), maxsplit=1)[0].strip(" ,.")
    return c[:1].upper() + c[1:]


def cuadros(f, n=3):
    """n cuadros (20 / 50 / 80 % de la duración) como jpg 480 px en un temp ASCII. -> (carpeta, [rutas])"""
    d = Path(tempfile.mkdtemp(prefix="elegir_"))
    ruta, tmp = ascii_copia(f)
    dur = duracion(ruta)
    out = []
    try:
        for i, fr in enumerate((0.2, 0.5, 0.8)[:n]):
            o = d / f"f{i}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur * fr:.2f}", "-i", ruta, "-frames:v", "1",
                            "-vf", "scale=480:-2", str(o)], capture_output=True)
            if o.exists():
                out.append(o)
    finally:
        if tmp:
            os.unlink(ruta)
    return d, out


def freeze_max(f):
    """Mayor tramo congelado (s) según ffmpeg freezedetect. Un congelado que llega hasta el final se cuenta hasta el final."""
    ruta, tmp = ascii_copia(f)
    try:
        r = subprocess.run(["ffmpeg", "-v", "info", "-i", ruta, "-map", "0:v:0", "-vf", "freezedetect=n=-60dB:d=0.5",
                            "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        dur = duracion(ruta)
    finally:
        if tmp:
            os.unlink(ruta)
    ini, mx = None, 0.0
    for l in r.stderr.splitlines():
        m = re.search(r"freeze_start: ([\d.]+)", l)
        if m:
            ini = float(m.group(1))
        m = re.search(r"freeze_duration: ([\d.]+)", l)
        if m:
            mx, ini = max(mx, float(m.group(1))), None
    if ini is not None:
        mx = max(mx, dur - ini)
    return round(mx, 2)


class Gemma:
    """Carga Gemma local UNA vez (dentro de gpu_lock) y contesta sí/no sobre un cuadro."""

    def __init__(self):
        self.carga = None
        self.lf = None

    def abrir(self):
        if self.carga:
            return
        import leer_frames as LF
        self.lf = LF
        t0 = time.time()
        self.carga = con_reintento(LF.local_cargar, "cargar Gemma")
        print(f"   gemma local cargado en {time.time() - t0:.0f} s", file=sys.stderr)

    def cerrar(self):
        if self.carga:
            self.carga[4].__exit__(None, None, None)
            self.carga = None
            liberar_gpu()

    def si(self, img, pregunta):
        self.abrir()
        q = pregunta + '\nRespondé SOLO un JSON: {"respuesta": "sí" o "no"}'
        r = con_reintento(lambda: self.lf.leer_local(self.carga, img, q), "Gemma")
        v = r.get("respuesta", r.get("_crudo", ""))
        if isinstance(v, bool):
            return v
        v = norm(str(v)).split()
        return bool(v) and v[0] in ("si", "true", "yes")


def puntuar_broll(f, item, gemma):
    fz = freeze_max(f)
    if fz > FREEZE_MAX:
        return {"ok": False, "score": 0.0, "freeze": fz, "motivo": f"cuadro congelado {fz:.1f} s"}
    suj, nuc = resumir(item), nucleo(item)
    d, fr = cuadros(f)
    try:
        if not fr:
            return {"ok": False, "score": 0.0, "freeze": fz, "motivo": "no se pudieron sacar cuadros"}
        ve = [gemma.si(x, f"¿Se ve en la imagen: {suj}?") for x in fr]          # parecido al pedido entero: ORDENA
        vn = [gemma.si(x, f"¿Se ve en la imagen: {nuc}?") for x in fr] if nuc != suj else ve   # el sujeto: FILTRA
        ctx = " ".join(str(item.get(k) or "") for k in ("prompt_imagen", "prompt_video", "id"))
        # un frasco Mentra / cartel trae texto legítimo y Gemma no distingue etiqueta de subtítulo: ahí no se pregunta
        tx = [] if re.search(r"mentra|frasco|etiqueta|label|cartel|sign", ctx, re.I) else \
            [gemma.si(x, "¿Hay subtítulos o texto escrito superpuesto sobre la imagen?") for x in fr]
        pip = [gemma.si(x, "¿Hay una pipeta o gotero metido dentro de la boca de una persona?") for x in fr] \
            if GOTERO.search(ctx) else []
    finally:
        shutil.rmtree(d, ignore_errors=True)
    match, pres = sum(ve) / len(fr), sum(vn) / len(fr)
    r = {"freeze": fz, "match": round(match, 2), "sujeto_visto": round(pres, 2), "cuadros_con_texto": sum(tx),
         "cuadros_con_pipeta": sum(pip), "sujeto": suj, "ok": False}
    # 26-10: FILTRO, no juez. Se descarta lo ROTO (no está el sujeto ni nada de lo pedido, pipeta, texto, congelado);
    # una escena distinta (otra mesa, otro fondo) no descarta: ordena y avisa (Leandro eligió así en H29 c4-P07).
    score = match + 0.1 * pres - (0.34 if sum(tx) == 1 else 0.0)
    r["score"] = round(score, 3)
    if sum(pip) >= 1:
        r["motivo"] = "pipeta/gotero dentro de la boca"
    elif max(match, pres) < MATCH_MIN:
        r["motivo"] = f"no se ve el sujeto («{nuc}»: {sum(vn)}/{len(fr)}) ni lo pedido ({sum(ve)}/{len(fr)})"
    elif sum(tx) >= 2:
        r["motivo"] = "texto/subtítulos quemados"
    else:
        r["ok"], r["motivo"] = True, None
        if match < MATCH_MIN:
            r["aviso"] = f"escena distinta a la pedida ({sum(ve)}/{len(fr)}); está «{nuc}»"
    return r


def puntuar_imagen(f, item, gemma):
    suj, nuc = resumir(item), nucleo(item)
    from PIL import Image
    with Image.open(f) as im:                       # chica: Gemma no necesita 2K
        im = im.convert("RGB")
        im.thumbnail((768, 768))
        d = Path(tempfile.mkdtemp(prefix="elegir_"))
        p = d / "i.jpg"
        im.save(p)
    try:
        coincide = gemma.si(p, f"¿La imagen coincide con esta descripción: {suj}?")
        # mismo criterio que el b-roll (26-10, sin medir en imágenes): si no coincide entera, ¿está al menos el sujeto?
        sujeto = coincide or (nuc != suj and gemma.si(p, f"¿Se ve en la imagen: {nuc}?"))
        ctx = (item.get("prompt_imagen") or "")
        mentra = bool(re.search(r"mentra", ctx, re.I))
        etiqueta = gemma.si(p, "¿Se ve el frasco con su etiqueta de texto legible?") if mentra else None
    finally:
        shutil.rmtree(d, ignore_errors=True)
    r = {"coincide": coincide, "sujeto_visto": bool(sujeto), "etiqueta": etiqueta, "sujeto": suj, "ok": False,
         "score": round(float(coincide) + 0.1 * bool(sujeto) + (0.5 if etiqueta else 0.0), 2)}
    if not sujeto:
        r["motivo"] = f"no se ve el sujeto («{nuc}») ni coincide con el prompt"
    elif etiqueta is False:
        r["motivo"] = "etiqueta del frasco Mentra no visible"
    else:
        r["ok"], r["motivo"] = True, None
        if not coincide:
            r["aviso"] = f"escena distinta a la pedida; está «{nuc}»"
    return r


# ─────────────────────────────────────────────── principal
def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    tanda_arg = argv[0]
    seco = "--seco" in argv
    verbose = "-v" in argv or "--verbose" in argv
    # --id X · --id X,Y · --id "c4-*" (26-10: varios o un patrón; re-elige aunque ya estén `elegido`)
    solo = [s for s in argv[argv.index("--id") + 1].split(",") if s] if "--id" in argv else None

    tdir = _tanda_dir(tanda_arg)
    cola_p, est_p = tdir / "_flow" / "cola.json", tdir / "_flow" / "estado.json"
    if not cola_p.exists():
        sys.exit(f"!! no existe {cola_p} — correr cola.py primero")
    items = {i["id"]: i for i in json.loads(cola_p.read_text(encoding="utf-8")).get("items", [])}
    estado = Estado(est_p, seco)
    est = estado.leer()

    from fnmatch import fnmatchcase
    def pedido(i):   # id exacto → siempre (como antes); patrón → sólo lo que ya tiene variantes bajadas
        return any(i["id"] == s or (fnmatchcase(i["id"], s) and est.get(i["id"], {}).get("variantes")) for s in solo)
    pend = [i for i in items.values()
            if (est.get(i["id"], {}).get("estado") == "bajado" and solo is None) or (solo and pedido(i))]
    for s in solo or []:
        if not any(fnmatchcase(k, s) for k in items):
            sys.exit(f"!! el id {s} no está en la cola")
    if not seco:   # lo que eligió Leandro (❤ en Flow) no se pisa; para medir contra su ❤: --seco
        lean = [i["id"] for i in pend if est.get(i["id"], {}).get("estado") == "elegido"
                and str(est[i["id"]].get("elegido_por", "")).startswith("Leandro")]
        for k in lean:
            print(f"SALTO {k}: lo eligió Leandro ({est[k].get('elegido')}), no se pisa — medir con --seco")
        pend = [i for i in pend if i["id"] not in lean]
    if not pend:
        print("nada para elegir (ningún ítem en estado `bajado`)")
        return 0
    aroll = [i for i in pend if i.get("tipo") == "video_aroll"]
    visual = [i for i in pend if i.get("tipo") != "video_aroll"]
    print(f"== elegir {tdir.name} · {len(pend)} ítem(s): {len(aroll)} a-roll · "
          f"{sum(i.get('tipo') == 'video_broll' for i in visual)} b-roll · "
          f"{sum(i.get('tipo', '').startswith('imagen') for i in visual)} imagen" + ("  [--seco]" if seco else ""))
    logp = tdir / "_logs" / "flow.log"
    res = {"elegido": 0, "fallo": 0, "con_fav": 0, "fav_ok": 0, "fav_1ro": 0}

    def cerrar(item, filas, tipo_pun):
        """filas = [(var_path, resultado)] -> elige, copia, anota estado."""
        id_ = item["id"]
        e = est.get(id_, {})
        puntajes = {Path(p).name: r for p, r in filas}
        buenas = [(p, r) for p, r in filas if r["ok"]]
        if buenas:
            gan, rg = max(buenas, key=lambda x: x[1]["score"])
            dst = rp(item["destino"], tdir)
            if not seco:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(gan, dst)
            estado.poner(id_, estado="elegido", elegido=Path(gan).name, puntajes=puntajes, motivo=None, regenerar=None)
            res["elegido"] += 1
            linea = f"OK   {id_:34.34} {Path(gan).stem.split('__')[-1]} de {len(filas)} · score {rg['score']}" \
                + (f"  ⚠ {rg['aviso']} — mirar" if rg.get("aviso") else "")
        else:
            mejor = max(filas, key=lambda x: x[1]["score"])[1] if filas else {"motivo": "sin variantes"}
            motivo = mejor.get("motivo") or "ninguna variante pasa"
            regen = int(e.get("intentos") or 0) < MAX_INTENTOS
            estado.poner(id_, estado="fallo", motivo=motivo, puntajes=puntajes, regenerar=regen)
            res["fallo"] += 1
            linea = f"FALLO {id_:33.33} {motivo}" + ("  → regenerar" if regen else f"  (intentos {e.get('intentos')})")
        # el ❤ de Leandro en Flow (registrar_bajadas) = la verdad para medir: ¿pasa el filtro? ¿queda 1.º?
        fav = e.get("favorito_leandro")
        rf = puntajes.get(fav) if fav else None
        if rf is not None:
            res["con_fav"] += 1
            res["fav_ok"] += bool(rf["ok"])
            res["fav_1ro"] += bool(rf["ok"]) and rf["score"] >= max(r["score"] for _, r in buenas)
            linea += "  ❤ " + ("pasa" if rf["ok"] else "DESCARTADO")
        print(linea)
        if verbose or seco:
            if filas and filas[0][1].get("sujeto"):
                print(f"       pregunta: «{filas[0][1]['sujeto']}»")
            for p, r in filas:
                extra = {k: v for k, v in r.items() if k not in ("texto", "sujeto", "motivo", "ok")}
                print(f"     {'❤' if Path(p).name == fav else ' '} {Path(p).name:34.34} {'ok ' if r['ok'] else 'NO '} {extra}"
                      + (f"  — {r['motivo']}" if r.get("motivo") else ""))
                if r.get("texto") and (verbose or seco):
                    print(f"         dice: «{r['texto'][:110]}»")
        if not seco:
            logp.parent.mkdir(exist_ok=True)
            with logp.open("a", encoding="utf-8") as lf:
                lf.write(f"{time.strftime('%H:%M')} elegir {id_} -> {linea.strip()[:160]}\n")

    def variantes(item):
        e = est.get(item["id"], {})
        vs = [rp(v, tdir) for v in e.get("variantes", [])]
        vs = [v for v in vs if v.exists()]
        return vs

    # fase A: a-roll con Whisper
    if aroll:
        from scripts.comun import gpu_lock
        with gpu_lock.gpu("elegir whisper"):
            import transcribir as T
            mw = con_reintento(T.cargar_modelo, "cargar Whisper")
            for it in aroll:
                vs = variantes(it)
                if not vs:
                    cerrar(it, [], "aroll")
                    continue
                cerrar(it, [(v, puntuar_aroll(v, it, mw)) for v in vs], "aroll")
            T._MODEL = None
            del mw
        liberar_gpu()

    # fase B: lo visual con Gemma
    if visual:
        g = Gemma()
        try:
            for it in visual:
                vs = variantes(it)
                if not vs:
                    cerrar(it, [], "visual")
                    continue
                if it.get("tipo") == "video_broll":
                    cerrar(it, [(v, puntuar_broll(v, it, g)) for v in vs], "broll")
                else:
                    cerrar(it, [(v, puntuar_imagen(v, it, g)) for v in vs], "imagen")
        finally:
            g.cerrar()

    print(f"-- {res['elegido']} elegido(s) · {res['fallo']} fallo(s)"
          + (f" · ❤ de Leandro: pasa {res['fav_ok']}/{res['con_fav']}, queda 1.º (o empatado) {res['fav_1ro']}/{res['con_fav']}"
             if res["con_fav"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
