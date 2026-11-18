# -*- coding: utf-8 -*-
"""fabrica.py — la FÁBRICA DE PDFs: arma sola, sin Claude ni tokens, cada PDF regular apenas cambia su fuente.

    python scripts/pdf/fabrica.py                  vigila (lo arranca Windows al iniciar sesión, sin ventana)
    python scripts/pdf/fabrica.py --plan           qué fabricaría ahora (fuente más nueva que su PDF), sin hacerlo
    python scripts/pdf/fabrica.py --una            fabrica eso y sale
    python scripts/pdf/fabrica.py --archivo <f>…   fabrica ESAS fuentes ya (lo usa `Downloads/ARMAR-PDF.bat` al arrastrar)
    python scripts/pdf/fabrica.py --estado         ¿está viva? + las últimas fabricaciones
    python scripts/pdf/fabrica.py --instalar | --desinstalar   arranque con Windows (acceso directo en Inicio)

Por qué (03-11, Leandro: «que los pdf regulares (produccion/bloques, foco visual, etc) se fabriquen sin uso de
Claude»): los renderers ya eran locales; lo que costaba era ORQUESTARLOS — correr la cadena, leer la salida, volver
a correr, copiar a PRODUCCIÓN. La etapa PDF de una renovación midió mediana 4,2 M tokens · 17 pasos de hilo
(`costo_renovacion.py --plan`, n=14). Ahora quien escribe (Claude o Leandro) sólo GUARDA la fuente; esto hace el
resto: es el mismo esquema que un generador de facturas (evento → datos → plantilla), con el «guardar» de evento.

RECETAS (fuente → qué corre → PDF):
  flow        Downloads/*PROMPTS-FLOW*.md → prompts_md_a_pdf.py (su gate adentro: ROJO = sin PDF) → <mismo nombre>.pdf
  produccion  analisis/_pdf-*-produccion.json + su guiones/<T>/*-avatar-bloques.md → qa_reno.py (ROJO = sin PDF) →
              pdf_produccion_desde_bloques → frames_clave (si falta la ref, sigue) → pdf_auditoria → bloques_pendientes
              → copia PDF + .md + .html a PRODUCCIÓN/<carpeta de la T> (si hay UNA; nunca pisa una copia que cambió a mano)
  config      los demás analisis/_pdf-*.json y guiones/*/_pdf-*.json → pdf_auditoria («videos») · pdf_informe
              («secciones») · pdf_reno («creativos») · pdf_analisis («img_dir»)
  informe     Downloads/*.md con `<!-- pdf -->` en los 3 primeros renglones → md_a_pdf.py
  foco        Downloads/FOCO VISUAL/*.mp4|mov → vinet_saliency.py (GPU con candado) → <video>_saliency/<video>_foco.pdf
  foco-renovada  FINAL CLAUDE/<T>/ (los finales que deja editar.py) o una carpeta soltada en FOCO VISUAL/ → el foco de
              cada video nuevo o cambiado → FOCO VISUAL/<T>/FOCO-<T>.pdf (portada con tabla + un capítulo por video).
              Espera a que no corra ningún editar.py y suelta la GPU entre video y video.
  Los dos foco corren en un hilo aparte (uno a la vez): un foco de una hora no frena el PDF de producción.

Cuándo fabrica: la fuente cambió de CONTENIDO (hash) y quedó quieta ESTABLE_S. Al arrancar por primera vez toma lo que
hay como visto (no re-fabrica los ~30 PDF viejos); `--una`/`--plan` miran fuente más nueva que su PDF. Lo que el
renderer reescribe de su propia fuente (la oración dorada de flow, las secciones del config) se guarda como visto
DESPUÉS de fabricar: no hay bucle. Un rojo o un error → `analisis/_fabrica/ROJO-<fuente>.txt` + aviso de Windows;
el arreglo de la fuente lo vuelve a intentar solo. Registro: `analisis/_fabrica/fabrica.log` · estado `estado.json`.
"""
import argparse
import hashlib
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

E = Path(__file__).resolve().parents[2]          # EdicionClaude
DL = E.parent                                    # Downloads
sys.path.insert(0, str(E / "scripts"))
sys.path.insert(0, str(E / "scripts" / "comun"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001 — pythonw: sin consola
    pass

PY = Path(r"C:\Program Files\Python312\python.exe")      # tiene reportlab, fitz, markdown y el torch con CUDA
SAL = Path.home() / "tools" / "saliency" / "scripts" / "vinet_saliency.py"
DIR = Path(os.environ.get("FABRICA_DIR") or E / "analisis" / "_fabrica")   # FABRICA_DIR = pruebas, sin tocar el real
ESTADO = DIR / "estado.json"
LOG = DIR / "fabrica.log"
PID = DIR / "fabrica.pid"
FOCO_DIR = DL / "FOCO VISUAL"
FINAL = DL / "FINAL CLAUDE"
PRODUCCION = DL / "PRODUCCIÓN"
ACCESO = Path(os.environ.get("APPDATA", "")) / r"Microsoft\Windows\Start Menu\Programs\Startup\Fabrica de PDFs.lnk"
POLL_S = 4
ESTABLE_S = 6           # la fuente quieta este tiempo (armar_bloques escribe varios archivos seguidos)
ESTABLE_VIDEO_S = 15    # un video que se está copiando crece; recién quieto se procesa
ESTABLE_CARPETA_S = 120  # la carpeta de una renovada: `editar.py` entrega pieza tras pieza; se espera que se calme
TOPE_S = {"foco": 3600, "produccion": 1800}   # el resto: 600 s (foco = por video)
VIDEO = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}
RECETAS = ("flow", "produccion", "config", "informe", "foco", "foco-renovada")
_LOCK = threading.RLock()   # el estado lo tocan el hilo principal y el de GPU


# ───────────────────────────── recetas: fuente → trabajo ─────────────────────────────

class Trabajo:
    """Una fuente con su receta: entradas que la disparan, PDF que sale y pasos en orden."""

    def __init__(self, receta, fuente, entradas, pdf, pasos, copia=None, nota="", gpu=False):
        self.receta, self.fuente, self.entradas, self.pdf = receta, Path(fuente), [Path(x) for x in entradas], Path(pdf)
        self.pasos = pasos        # [(nombre, [cmd…] | función → (rc, salida), fatal)]
        self.copia = copia        # carpeta de PRODUCCIÓN a la que se copian PDF + .md + .html
        self.nota = nota
        self.gpu = gpu            # foco: va al hilo de GPU (no traba al resto) y NO reescribe su fuente

    @property
    def clave(self):
        return str(self.fuente.resolve()).lower()


def _py(*a):
    return [str(PY), *map(str, a)]


def _cfg(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def receta_flow(md):
    return Trabajo("flow", md, [md], md.with_suffix(".pdf"),
                   [("prompts_md_a_pdf", _py(E / "scripts/pdf/prompts_md_a_pdf.py", md), True)])


def receta_informe(md):
    return Trabajo("informe", md, [md], md.with_suffix(".pdf"),
                   [("md_a_pdf", _py(E / "scripts/pdf/md_a_pdf.py", md), True)])


def _edicion_activa():
    try:
        import psutil
        return any("editar.py" in " ".join(p.info["cmdline"] or []) for p in psutil.process_iter(["cmdline"]))
    except Exception:  # noqa: BLE001
        return False


def correr_foco(video, out):
    """ViNet DHF1K | DIEM de UN video → `out/<video>_foco.pdf`. Cede la máquina a la edición: espera mientras corre un
    `editar.py` y toma el candado de GPU de a UN video (entre video y video lo suelta: un Whisper de un `editor` no
    espera la renovada entera)."""
    if _edicion_activa():
        log(f"   foco {video.name}: espera, hay una edición corriendo")
        while _edicion_activa():
            time.sleep(30)
    from gpu_lock import gpu
    with gpu(f"fabrica foco {video.name}"):
        return _correr([str(PY), "-P", str(SAL), str(video), "--out", str(out)], TOPE_S["foco"])


def _foco_hecho(video, out):
    pdf = out / f"{video.stem}_foco.pdf"
    return pdf.exists() and pdf.stat().st_mtime > video.stat().st_mtime


def _foco_si_falta(video, out):
    """Se mira al CORRER, no al armar la receta: lo que se hizo mientras el trabajo esperaba en la cola no se repite."""
    if _foco_hecho(video, out):
        return 0, "ya estaba"
    return correr_foco(video, out)


def receta_foco(video):
    out = video.with_name(video.stem + "_saliency")
    return Trabajo("foco", video, [video], out / f"{video.stem}_foco.pdf",
                   [("vinet_saliency", lambda: correr_foco(video, out), True)], gpu=True)


def receta_foco_renovada(carpeta):
    """Los videos de UNA renovada → el foco de cada uno (sólo los nuevos o cambiados) → UN PDF de la renovada.
    `FINAL CLAUDE/<T>/` (lo deja `editar.py`) analiza en `FOCO VISUAL/<T>/`: FINAL CLAUDE se sube a Drive y cada foco
    pesa ~120 MB de mapas. Una carpeta soltada en `FOCO VISUAL/` analiza al lado de sus videos."""
    carpeta = Path(carpeta)
    videos = sorted((v for v in carpeta.iterdir() if v.is_file() and v.suffix.lower() in VIDEO and not v.name.startswith(".")),
                    key=lambda v: [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", v.name)])   # ad2 antes que ad10
    if not videos:
        return None
    base = FOCO_DIR / carpeta.name if carpeta.parent.resolve() == FINAL.resolve() else carpeta
    pasos = [(f"foco {v.name}", (lambda v=v: _foco_si_falta(v, base / f"{v.stem}_saliency")), False) for v in videos]
    pasos.append(("juntar", lambda: juntar_foco(carpeta, base, videos), True))
    return Trabajo("foco-renovada", carpeta, videos, base / f"FOCO-{carpeta.name}.pdf", pasos, gpu=True)


def _duracion(v):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                           capture_output=True, text=True, timeout=30, **kwargs_sin_ventana())
        return float(r.stdout.strip())
    except Exception:  # noqa: BLE001
        return None


def juntar_foco(carpeta, base, videos):
    """Portada (md_a_pdf: tabla de videos con su página) + el `_foco.pdf` de cada video, con índice del PDF."""
    import fitz
    sys.path.insert(0, str(Path(__file__).parent))
    from md_a_pdf import renderizar
    hechos = [(v, base / f"{v.stem}_saliency" / f"{v.stem}_foco.pdf") for v in videos]
    hechos = [(v, p) for v, p in hechos if p.exists()]
    if not hechos:
        return 1, "ningún video con su foco (ver los pasos de arriba)"
    paginas = [fitz.open(p).page_count for _, p in hechos]
    faltan = [v.name for v in videos if v not in {h[0] for h in hechos}]
    out = base / f"FOCO-{carpeta.name}.pdf"
    base.mkdir(parents=True, exist_ok=True)
    md = base / f".FOCO-{carpeta.name}.portada.md"
    portada_pags = 1
    for _ in range(2):   # 2.ª vuelta sólo si la portada ocupó más de 1 página (corre los números)
        filas, pag = [], portada_pags + 1
        for (v, p), n in zip(hechos, paginas):
            try:
                ev = len(json.loads((p.parent / f"{v.stem}_eventos.json").read_text(encoding="utf-8")).get("eventos", []))
            except Exception:  # noqa: BLE001
                ev = "—"
            d = _duracion(v)
            filas.append(f"| {v.stem} | {f'{d:.1f} s' if d else '—'} | {ev} | {pag} |")
            pag += n
        md.write_text("\n".join([
            f"# Foco visual · {carpeta.name}",
            "",
            f"{len(hechos)} video{'s' if len(hechos) != 1 else ''} · mapa de calor DHF1K | DIEM lado a lado · "
            f"{datetime.now():%d-%m-%Y %H:%M} · armado por la fábrica de PDFs, sin tokens.",
            "",
            "| video | duración | elementos nuevos | página |",
            "|---|---|---|---|",
            *filas,
            "",
            "> **Cómo leerlo.** Cada video trae su recorrido y cada elemento nuevo en ANTES · APARECE · CAMBIA, con "
            "DHF1K a la izquierda y DIEM a la derecha. Un elemento nuevo se calienta 0,4-1,2 s tarde: mirar el mapa "
            "CAMBIA, no el de APARECE. En texto (subtítulo, cartel, CTA), DIEM es el piso, no el techo.",
            *([f"\n> **Sin análisis.** {', '.join(faltan)} — falló su foco (detalle en analisis/_fabrica/)."]
              if faltan else []),
        ]), encoding="utf-8")
        tmp, n_port = renderizar(md, base / f".FOCO-{carpeta.name}.portada.pdf", pie=False)
        if n_port == portada_pags:
            break
        portada_pags = n_port
    md.unlink(missing_ok=True)
    doc = fitz.open(tmp)
    toc, pag = [[1, "Portada", 1]], n_port + 1
    for (v, p), n in zip(hechos, paginas):
        doc.insert_pdf(fitz.open(p))
        toc.append([1, v.stem, pag])
        pag += n
    doc.set_toc(toc)
    nuevo = out.with_name(f".{out.stem}.tmp.pdf")
    doc.save(nuevo, garbage=3, deflate=True)
    doc.close()
    Path(tmp).unlink(missing_ok=True)
    nuevo.replace(out)
    return 0, f"{out.name}: portada + {len(hechos)} videos · {pag - 1} páginas" + (f" · sin foco: {faltan}" if faltan else "")


def _tanda_de_config(cfg_path):
    """`_pdf-r75-produccion.json` → «R75»; `_pdf-h29-produccion.json` → «H29»; juntas (`r68-r69`) → None."""
    m = re.fullmatch(r"_pdf-([rh]\d+)-produccion", cfg_path.stem, re.I)
    return m.group(1).upper() if m else None


def _carpeta_produccion(T):
    """La carpeta de PRODUCCIÓN de la tanda si hay UNA sola que empieza con su nombre («H29 REF», «R75-H19»)."""
    if not PRODUCCION.is_dir():
        return None
    c = [d for d in PRODUCCION.iterdir() if d.is_dir() and re.match(rf"{re.escape(T)}(\b|[ \-_])", d.name, re.I)]
    return c[0] if len(c) == 1 else None


def receta_config(cfg_path):
    cfg = _cfg(cfg_path)
    if not isinstance(cfg, dict) or not cfg.get("out"):
        return None
    if "COMPLETAR" in json.dumps(cfg, ensure_ascii=False):
        return None   # borrador de config_base.py: sin subtítulo/resumen/cierre todavía → no es fuente hasta completarlo
    pdf = Path(cfg["out"])
    if not pdf.is_absolute():
        pdf = E / pdf                     # los renderers corren con cwd = EdicionClaude
    if "creativos" in cfg and "videos" not in cfg:
        pdf = DL / pdf.name               # pdf_reno.py fuerza su salida a Downloads/
    T = _tanda_de_config(cfg_path) if "videos" in cfg else None
    if T:   # PRODUCCIÓN de una tanda: la cadena entera desde el doc de bloques
        fab = cfg.get("fabrica") or {}
        g = E / "guiones"
        carpetas = [d for d in g.glob(f"{T}*") if d.is_dir() and re.fullmatch(rf"{T}(-[A-Z]+)?", d.name, re.I)]
        bloques = [Path(fab["bloques"])] if fab.get("bloques") else \
            [b for d in carpetas for b in d.glob("*-avatar-bloques.md")]
        tdl = [d for d in DL.glob(f"{T}*") if d.is_dir() and re.fullmatch(rf"{T}(-[A-Z0-9]+)*", d.name, re.I)]
        if len(bloques) == 1:
            b = bloques[0]
            pasos = [("qa_reno", _py(E / "qa_reno.py", b.parent), True),
                     ("pdf_produccion_desde_bloques", _py(E / "scripts/pdf/pdf_produccion_desde_bloques.py", cfg_path, b,
                                                         fab.get("prefijo", T)), True)]
            if tdl:
                pasos.append(("frames_clave", _py(E / "scripts/pdf/frames_clave.py", cfg_path, tdl[0]), False))
            pasos.append(("pdf_auditoria", _py(E / "pdf_auditoria.py", cfg_path), True))
            if tdl:
                pasos.append(("bloques_pendientes", _py(E / "scripts/pdf/bloques_pendientes.py", b,
                                                        tdl[0] / f"_PENDIENTES-{b.stem.replace('-avatar-bloques', '')}.md"),
                              False))
            return Trabajo("produccion", cfg_path, [cfg_path, b], pdf, pasos, copia=_carpeta_produccion(T))
        nota = (f"no encontré el doc de bloques de {T}" if not bloques else f"{len(bloques)} docs de bloques para {T}") + \
            " → sólo pdf_auditoria (para la cadena entera: «fabrica»: {«bloques»: …} en el config)"
        return Trabajo("config", cfg_path, [cfg_path], pdf, [("pdf_auditoria", _py(E / "pdf_auditoria.py", cfg_path), True)],
                       copia=_carpeta_produccion(T), nota=nota)
    if "videos" in cfg:
        script = E / "pdf_auditoria.py"
    elif "secciones" in cfg:
        script = E / "pdf_informe.py"
    elif "creativos" in cfg:
        script = E / "pdf_reno.py"
    elif "img_dir" in cfg:
        script = E / "pdf_analisis.py"
    else:
        return None
    return Trabajo("config", cfg_path, [cfg_path], pdf, [(script.stem, _py(script, cfg_path), True)])


def _marca_pdf(md):
    try:
        with open(md, encoding="utf-8", errors="replace") as f:
            return any("<!-- pdf -->" in f.readline() for _ in range(3))
    except OSError:
        return False


def receta_de(f):
    """La receta de UNA fuente (o None si no es fuente de nada)."""
    f = Path(f)
    n = f.name
    if n.startswith(".") or n.startswith("~$"):
        return None
    if f.is_dir():   # `<video>_saliency/` trae su `_saliency.mp4`: no es una renovada
        if n.endswith("_saliency") or f.parent.resolve() not in (FINAL.resolve(), FOCO_DIR.resolve()):
            return None
        return receta_foco_renovada(f)
    if f.suffix.lower() == ".md":
        if "PROMPTS-FLOW" in n.upper():
            return receta_flow(f)
        return receta_informe(f) if _marca_pdf(f) else None
    if f.suffix.lower() == ".json" and n.startswith("_pdf-"):
        return receta_config(f)
    if f.suffix.lower() in VIDEO and f.parent.resolve() == FOCO_DIR.resolve():
        return receta_foco(f)
    return None


def fuentes():
    """Todas las fuentes vigiladas → {clave: Trabajo}. Barato: glob de 6 carpetas, sin recorrer Downloads entero."""
    cand = list(DL.glob("*.md")) + list((E / "analisis").glob("_pdf-*.json")) + list((E / "guiones").glob("*/_pdf-*.json"))
    if FOCO_DIR.is_dir():
        cand += [v for v in FOCO_DIR.iterdir() if v.suffix.lower() in VIDEO or v.is_dir()]
    if FINAL.is_dir():
        cand += [d for d in FINAL.iterdir() if d.is_dir()]
    out = {}
    for f in cand:
        t = receta_de(f)
        if t:
            out[t.clave] = t
    return out


# ───────────────────────────── estado, registro, aviso ─────────────────────────────

def _hash(paths):
    h = hashlib.sha1()
    for p in paths:
        try:
            if p.suffix.lower() in VIDEO:   # un video: tamaño + fecha (no se lee entero cada 4 s)
                st = p.stat()
                h.update(f"{p}|{st.st_size}|{st.st_mtime_ns}".encode())
            else:
                h.update(p.read_bytes())
        except OSError:
            h.update(b"<falta>")
    return h.hexdigest()


def _mtime(paths):
    return max((p.stat().st_mtime for p in paths if p.exists()), default=0)


def leer_estado():
    try:
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {"visto": {}, "copias": {}, "hechos": []}


def guardar_estado(st):
    DIR.mkdir(parents=True, exist_ok=True)
    tmp = ESTADO.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(ESTADO)


def log(msg):
    DIR.mkdir(parents=True, exist_ok=True)
    linea = f"{datetime.now():%d-%m %H:%M:%S}  {msg}"
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linea + "\n")
    try:
        print(linea, flush=True)
    except Exception:  # noqa: BLE001
        pass


def avisar(titulo, texto):
    """Aviso de Windows (toast). Por archivo .ps1 con -File: un comando largo en la línea dispara al antivirus."""
    ps1 = Path(__file__).with_name("aviso_windows.ps1")
    if os.environ.get("AVISO_SONIDO") == "0":   # el mismo interruptor de pruebas que avisar_listo.py
        return
    try:
        subprocess.Popen(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden",
                          "-File", str(ps1), "-Titulo", titulo[:60], "-Texto", texto[:180]],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kwargs_sin_ventana())
    except Exception:  # noqa: BLE001 — el aviso nunca frena la fábrica
        pass


# ───────────────────────────── fabricar ─────────────────────────────

def _correr(cmd, tope):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", AVISO_SONIDO="0")
    r = subprocess.run(cmd, cwd=str(E), capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=tope, env=env, **kwargs_sin_ventana())
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def _gemelos(pdf):
    """El PDF y lo que sale con él: el .md y (07-11) el .html de producción (`scripts/pdf/html_produccion.py`, lo
    escribe `pdf_auditoria.build`; Leandro 07-11: «lo mismo que los pdf, pero sin los renglones coloreados para copiar
    y un botón para copiar cada prompt»). Los tres van juntos a PRODUCCIÓN con la misma regla de no pisar."""
    return (pdf, pdf.with_suffix(".md"), pdf.with_suffix(".html"))


def _copiar_produccion(t, st, antes):
    """PDF + .md gemelo a PRODUCCIÓN/<T…>/ (regla 11-10: «respaldo del viejo; diff del .md para no perder nada que
    sólo esté en esa copia»). Se pisa SÓLO si la copia de allá es idéntica a la que dejó la fábrica o a la de
    Downloads de ANTES de regenerar (`antes`): entonces no tiene nada propio. Si tiene algo propio → no se toca y
    queda `DIFF-<nombre>.txt` en analisis/_fabrica/ para pasarlo a mano."""
    if not t.copia:
        return "sin carpeta única en PRODUCCIÓN → no se copió"
    pares = [(s, t.copia / s.name) for s in _gemelos(t.pdf) if s.exists()]
    for src, dst in pares:
        if dst.exists() and _hash([dst]) not in (st["copias"].get(str(dst).lower()), antes.get(str(src).lower())):
            md_src, md_dst = t.pdf.with_suffix(".md"), t.copia / t.pdf.with_suffix(".md").name
            if md_src.exists() and md_dst.exists():
                import difflib
                d = difflib.unified_diff(md_dst.read_text(encoding="utf-8", errors="replace").splitlines(),
                                         md_src.read_text(encoding="utf-8", errors="replace").splitlines(),
                                         f"PRODUCCIÓN/{t.copia.name}/{md_dst.name}", f"Downloads/{md_src.name} (nuevo)",
                                         lineterm="")
                (DIR / f"DIFF-{md_src.stem}.txt").write_text("\n".join(d), encoding="utf-8")
            return (f"⚠ {dst.name} en PRODUCCIÓN tiene cambios propios → NO se pisó · "
                    f"analisis/_fabrica/DIFF-{t.pdf.stem}.txt")
    hechas = []
    for src, dst in pares:
        clave = str(dst).lower()
        if dst.exists():
            (t.copia / "_backup").mkdir(exist_ok=True)
            shutil.copy2(dst, t.copia / "_backup" / f"{dst.stem}-{datetime.now():%Y%m%d-%H%M}{dst.suffix}")
        shutil.copy2(src, dst)
        st["copias"][clave] = _hash([dst])
        hechas.append(dst.name)
    (DIR / f"DIFF-{t.pdf.stem}.txt").unlink(missing_ok=True)
    return f"copiado a PRODUCCIÓN/{t.copia.name}: {', '.join(hechas)}" if hechas else "nada para copiar"


def fabricar(t, st):
    """Corre los pasos en orden. True si salió el PDF. Rojo/error → ROJO-<fuente>.txt + aviso."""
    DIR.mkdir(parents=True, exist_ok=True)
    rojo = DIR / f"ROJO-{t.fuente.stem}.txt"
    t0 = time.time()
    salida, fallo = [], None
    antes = {str(p).lower(): _hash([p]) for p in _gemelos(t.pdf) if t.copia and p.exists()}
    # foco no reescribe su fuente y dura mucho: lo «visto» es lo de ANTES (un video que llega mientras, se fabrica después)
    visto = _hash(t.entradas) if t.gpu else None
    for nombre, cmd, fatal in t.pasos:
        if t.gpu and len(t.pasos) > 1:
            log(f"   {nombre}")
        try:
            rc, out = cmd() if callable(cmd) else _correr(cmd, TOPE_S.get(t.receta, 600))
        except subprocess.TimeoutExpired as e:
            rc, out = -1, f"pasó el tope de {e.timeout:.0f} s"
        except Exception as e:  # noqa: BLE001 — un paso en Python que revienta es un rojo, no una fábrica caída
            rc, out = -1, repr(e)
        salida.append(f"── {nombre} (rc {rc})\n{out.strip()[-6000:]}")
        if rc != 0:
            if fatal:
                fallo = nombre
                break
            log(f"   aviso: {nombre} rc {rc} (no frena)")
    seg = time.time() - t0
    if fallo is None and not t.pdf.exists():
        fallo = "sin PDF"
    with _LOCK:
        return _cerrar(t, st, rojo, seg, salida, fallo, antes, visto)


def _cerrar(t, st, rojo, seg, salida, fallo, antes, visto):
    hecho = {"t": f"{datetime.now():%d-%m %H:%M}", "receta": t.receta, "fuente": t.fuente.name, "seg": round(seg)}
    if fallo:
        ya_rojo = rojo.exists()   # mientras se itera sobre los bloques, avisa el PRIMER rojo, no cada guardado
        rojo.write_text(f"{t.fuente}\nfalló: {fallo} · {datetime.now():%d-%m %H:%M}\n\n" + "\n\n".join(salida),
                        encoding="utf-8")
        log(f"⛔ {t.receta} · {t.fuente.name} → ROJO en {fallo} ({seg:.0f} s) · detalle {rojo.name}")
        if not ya_rojo:
            avisar(f"PDF frenado: {t.fuente.stem}", f"rojo en {fallo} · detalle en analisis/_fabrica/{rojo.name}")
        hecho.update(ok=False, fallo=fallo)
    else:
        rojo.unlink(missing_ok=True)
        extra = _copiar_produccion(t, st, antes) if t.copia else ""
        log(f"✅ {t.receta} · {t.fuente.name} → {t.pdf.name} ({seg:.0f} s){' · ' + extra if extra else ''}"
            f"{' · ' + t.nota if t.nota else ''}")
        avisar(f"PDF listo: {t.pdf.stem}", f"{t.receta} · {seg:.0f} s" + (f" · {extra}" if extra else ""))
        hecho.update(ok=True, pdf=str(t.pdf))
    st["hechos"] = (st.get("hechos", []) + [hecho])[-60:]
    st["visto"][t.clave] = visto or _hash(t.entradas)   # DESPUÉS: lo que el renderer reescribió de la fuente ya es «visto»
    guardar_estado(st)
    return not fallo


def desactualizadas(dias=7):
    """Fuente tocada en los últimos `dias` y más nueva que su PDF (o sin PDF). Para --plan / --una: sin la ventana,
    `--una` re-armaría los configs de tandas de agosto, ya cerradas y con sus medios borrados."""
    desde = time.time() - dias * 86400
    return [t for t in fuentes().values() if _mtime(t.entradas) >= desde and
            (not t.pdf.exists() or _mtime(t.entradas) > t.pdf.stat().st_mtime + 1)]


# ───────────────────────────── vigilar ─────────────────────────────

def _viva():
    try:
        pid = int(PID.read_text().split()[0])
        import psutil
        p = psutil.Process(pid)
        return pid if any("fabrica.py" in c for c in p.cmdline()) else None
    except Exception:  # noqa: BLE001
        return None


def vigilar():
    if _viva():
        log(f"ya hay una fábrica viva (pid {_viva()}) → salgo")
        return
    DIR.mkdir(parents=True, exist_ok=True)
    PID.write_text(f"{os.getpid()} {datetime.now():%d-%m %H:%M}")
    st = leer_estado()
    todas = fuentes()
    # receta que la fábrica no conocía (la primera vez, todas): lo que ya existe queda como visto. Sin esto, sumar
    # foco-renovada habría corrido el foco de las ~40 carpetas viejas de FINAL CLAUDE (horas de GPU)
    nuevas = [r for r in RECETAS if r not in st.get("recetas", [])]
    if nuevas:
        sembrar = {k: _hash(t.entradas) for k, t in todas.items() if t.receta in nuevas and k not in st["visto"]}
        st["visto"].update(sembrar)
        st["recetas"] = list(RECETAS)
        st.setdefault("sembrado", datetime.now().strftime("%d-%m-%Y %H:%M"))
        guardar_estado(st)
        log(f"recetas nuevas {', '.join(nuevas)}: {len(sembrar)} fuentes ya existentes tomadas como vistas")
    log(f"vigilando {len(todas)} fuentes · Downloads/*.md · analisis/_pdf-*.json · guiones/*/_pdf-*.json · "
        f"{FOCO_DIR.name}/ · {FINAL.name}/<T>/")
    cola, en_cola = queue.Queue(), set()

    def hilo_gpu():
        while True:
            k, t = cola.get()
            try:
                if t.fuente.exists():
                    t = receta_de(t.fuente) or t   # rearmada al salir de la cola: entran los videos llegados mientras
                    fabricar(t, st)
            except Exception as e:  # noqa: BLE001
                log(f"error en {t.receta} · {t.fuente.name}: {e!r}")
            finally:
                en_cola.discard(k)

    threading.Thread(target=hilo_gpu, daemon=True, name="gpu").start()
    cambio = {}   # clave → (hash, desde cuándo está quieto)
    while True:
        try:
            for k, t in fuentes().items():
                if k in en_cola:   # esperando o corriendo en el hilo de GPU
                    continue
                h = _hash(t.entradas)
                if st["visto"].get(k) == h:
                    cambio.pop(k, None)
                    continue
                prev = cambio.get(k)
                if not prev or prev[0] != h:
                    cambio[k] = (h, time.time())
                    continue
                quieto = {"foco": ESTABLE_VIDEO_S, "foco-renovada": ESTABLE_CARPETA_S}.get(t.receta, ESTABLE_S)
                if time.time() - prev[1] >= quieto:
                    cambio.pop(k, None)
                    log(f"→ {t.receta} · {t.fuente.name}" + (f" (a la cola de GPU, {cola.qsize()} antes)" if t.gpu else ""))
                    if t.gpu:
                        en_cola.add(k)
                        cola.put((k, t))
                    else:
                        fabricar(t, st)
        except Exception as e:  # noqa: BLE001 — la fábrica no se cae por una fuente rara
            log(f"error en la vuelta: {e!r}")
        time.sleep(POLL_S)


# ───────────────────────────── instalar / estado ─────────────────────────────

def instalar():
    import win32com.client
    pyw = PY.with_name("pythonw.exe")
    sc = win32com.client.Dispatch("WScript.Shell").CreateShortcut(str(ACCESO))
    sc.TargetPath = str(pyw)
    sc.Arguments = f'"{Path(__file__).resolve()}"'
    sc.WorkingDirectory = str(E)
    sc.Description = "Fábrica de PDFs (EdicionClaude): arma los PDF regulares sin Claude"
    sc.Save()
    if not _viva():
        subprocess.Popen([str(pyw), str(Path(__file__).resolve())], cwd=str(E), **kwargs_sin_ventana(detach=True))
    print(f"✅ arranca con Windows: {ACCESO}\n   y ya quedó corriendo (sin ventana). `--estado` para verla.")


def desinstalar():
    ACCESO.unlink(missing_ok=True)
    pid = _viva()
    if pid:
        import psutil
        psutil.Process(pid).kill()
    print("fábrica apagada y fuera del arranque" + (f" (pid {pid})" if pid else ""))


def estado():
    pid = _viva()
    print(f"fábrica: {'VIVA, pid ' + str(pid) if pid else 'APAGADA'} · arranque con Windows: "
          f"{'sí' if ACCESO.exists() else 'no'}")
    st = leer_estado()
    for h in st.get("hechos", [])[-15:]:
        print(f"  {h['t']}  {'✅' if h.get('ok') else '⛔'} {h['receta']:10s} {h['fuente']}  ({h['seg']} s)"
              + ("" if h.get("ok") else f"  → rojo en {h.get('fallo')}"))
    rojos = sorted(DIR.glob("ROJO-*.txt")) if DIR.is_dir() else []
    if rojos:
        print("rojos abiertos: " + " · ".join(r.name for r in rojos))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--plan", action="store_true")
    g.add_argument("--una", action="store_true")
    g.add_argument("--archivo", nargs="+")
    g.add_argument("--estado", action="store_true")
    g.add_argument("--instalar", action="store_true")
    g.add_argument("--desinstalar", action="store_true")
    ap.add_argument("--dias", type=int, default=7, help="--plan/--una: sólo fuentes tocadas en estos días (7)")
    a = ap.parse_args()
    if a.estado:
        estado()
    elif a.instalar:
        instalar()
    elif a.desinstalar:
        desinstalar()
    elif a.plan or a.una:
        ts = desactualizadas(a.dias)
        print(f"{len(ts)} fuente(s) de los últimos {a.dias} días más nueva(s) que su PDF")
        for t in ts:
            print(f"  {t.receta:10s} {t.fuente}  →  {t.pdf.name}" + (f"   ({t.nota})" if t.nota else ""))
        if a.una:
            st = leer_estado()
            for t in ts:
                fabricar(t, st)
    elif a.archivo:
        st = leer_estado()
        for f in a.archivo:
            p = Path(f).resolve()
            t = receta_de(p) or (receta_foco_renovada(p) if p.is_dir() else
                                 receta_informe(p) if p.suffix.lower() == ".md" else
                                 receta_foco(p) if p.suffix.lower() in VIDEO else None)
            if not t:
                print(f"⛔ {p.name}: no es fuente de ningún PDF (md · _pdf-*.json · video · carpeta con videos)")
                continue
            print(f"→ {t.receta} · {p.name}")
            fabricar(t, st)
    else:
        vigilar()
