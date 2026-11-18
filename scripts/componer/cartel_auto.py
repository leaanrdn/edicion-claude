# -*- coding: utf-8 -*-
"""cartel_auto.py — el CARTEL del hook al TAMAÑO de su referencia, en el ESPACIO libre, sin iterar flags a mano.

    python scripts/componer/cartel_auto.py <TANDA> <pieza> [--aplicar] [--ref <video|jjN>] [--texto "…"]
        [--paso 0.25] [--margen 30] [--base <video sin cartel>]

Hace el loop que en R68 (04-10) los agentes hacían a mano con `texto_pantalla.py` (`--fs`, `--ancho-pct`, `--y`,
`--tapar-cabeza`) midiendo con rembg/OCR hasta que el cartel cumpliera:
  1. TEXTO: `cartel` de `_edicion.json` (str o lista `{texto, opts}`) o, si la pieza compone con `marco_pip`,
     `carteles` de `edit/compose.json` (ahí vive el cartel de las piezas con PIP: IMPREVISTOS 04-10). `--texto` pisa.
  2. REFERENCIA: `_referencias/_musica.json` `mapa` → `estructura_referencia.winner_de` → `--ref`.
     TAMAÑO OBJETIVO = mediana OCR del alto de línea de la ref, MISMA medida y ventana que el gate
     `tamano_texto.py` (60 s, 1 fps, misma caché) y nunca bajo el piso de lectura 0,024 (46 px).
  3. ESPACIO: `espacio_libre.py` (rembg, con `Python312`) sobre el video SIN cartel ni subs → cabeza+cuello de cada
     persona cuadro a cuadro; el SUBTÍTULO = diferencia `final.mp4` − `av_nosubs.mp4`; inserts de `split.json` /
     `compose.json` y PIPs (por geometría: el PIP sale fundido para rembg) como cajas. Split → la costura se corta
     en el alfa (si no, la persona de arriba se funde con el b-roll de abajo).
  4. CUERPO: calibra fs → alto OCR con el propio cartel (`.venv-voz`, RapidOCR) y elige el MENOR fs ≥ objetivo.
     Nunca achica la letra: si no entra prueba MÁS RENGLONES (más angosto) y otra banda; si nada entra, sale 2.
  5. POSICIÓN: UNA sola para toda la ventana, centrada en X; preferencia ARRIBA de la cabeza (pegado a ella con el
     margen), si no la banda libre más grande (centrado en ella). Sin zona segura (22-10 T1): bordes 0-1920.
  6. VERIFICA: renderiza con `texto_pantalla.py --out <tmp>` (sin `--video`) y mide el PNG por OCR; la caja contra
     cabeza/cuello/subs/inserts, en números.
Imprime ≤ 8 líneas. `--aplicar` escribe `cartel_opts` (o el `opts` de cada cartel de la lista) en `_edicion.json`,
o `cx/cy/fs/texto` en `edit/compose.json`, con backup en `<tanda>/_backup/`. Después: `editar.py <T> <p> --desde
cartel` (compose: `marco_pip.py <edit>` → `editar.py … --desde subs`).

Nació el 04-10 (R68 ad1/ad3/ad5/ad7: los carteles salían chicos —«poco legibles», Leandro— y los agentes iteraban
fs/y/ancho a mano). `editar.py` lo llama con `--aplicar` si la pieza tiene `"cartel_auto": true`.
"""
import argparse
import hashlib
import json
import math
import os
import re
import shutil
import statistics as st
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
PY312 = Path(r"C:\Program Files\Python312\python.exe")
VENV = EDIC / ".venv-voz" / "Scripts" / "python.exe"
W, H = 1080, 1920
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import zonas as Z  # noqa: E402  F1-b (03-11): bordes y centro del hueco = los de zonas.py (los mide cartel_centro_hueco)
SAFE = (Z.BORDE_SUP, Z.BORDE_INF)  # 22-10 (T1): SIN zona segura; los bordes son 0 / 1920
PISO_ARRIBA = 0            # 22-10 (T1): sin piso; el techo es el borde del cuadro
ANCHO_MAX = 864            # 80 % — el render final de texto_pantalla envuelve SIEMPRE a esto (IMPREVISTOS 04-10)
PISO_LECTURA = 0.024       # tamano_texto.py --piso
M_CAPA = 20                # aire contra subtítulo / insert
CACHE = Path(tempfile.gettempdir()) / "cartel_auto"
TT_CACHE = Path(tempfile.gettempdir()) / "tamano_texto"   # la MISMA caché que el gate


def _necesita_312():
    try:
        import numpy  # noqa: F401
        from PIL import Image  # noqa: F401
        return False
    except ImportError:
        return True


# ─────────────────────────────────────────────────────────────── modo OCR (corre en .venv-voz)
def modo_ocr(spec_path):
    """Corre con .venv-voz: mide la ref con las funciones del gate y el alto OCR de cada PNG. Imprime JSON."""
    import cv2
    import numpy as np
    from PIL import Image
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    out = {}
    if spec.get("ref"):
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
        import tamano_texto as tt
        TT_CACHE.mkdir(parents=True, exist_ok=True)
        ref = Path(spec["ref"])
        ls = tt.lineas_ref(ref, spec["fps"], TT_CACHE, spec["ref_hasta"])   # 16-11: sólo su texto de edición, la caché del gate
        out["ref"] = tt.resumen(ls)
    if spec.get("pngs"):
        from rapidocr_onnxruntime import RapidOCR
        motor = RapidOCR()
        out["pngs"] = []
        for p in spec["pngs"]:
            im = Image.open(p["path"]).convert("RGBA")
            lienzo = Image.new("RGBA", (W, H), (110, 110, 110, 255))
            lienzo.alpha_composite(im, ((W - im.width) // 2, max(0, min(H - im.height, int(p.get("y", 600))))))
            fr = cv2.cvtColor(np.array(lienzo.convert("RGB")), cv2.COLOR_RGB2BGR)
            fr = cv2.resize(fr, (540, 960), interpolation=cv2.INTER_AREA)   # texto_en_video.MAX_ALTO = 960
            res, _ = motor(fr)
            hs = [{"txt": t.strip(), "h": (max(q[1] for q in b) - min(q[1] for q in b)) / 960, "sc": float(s)}
                  for b, t, s in (res or []) if float(s) >= 0.5 and len(t.strip()) >= 2]
            out["pngs"].append(hs)
    print("@@JSON " + json.dumps(out, ensure_ascii=False))


def ocr(spec):
    CACHE.mkdir(parents=True, exist_ok=True)
    sp = CACHE / f"ocr_{os.getpid()}_{int(time.time() * 1000)}.json"
    sp.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    py = VENV if VENV.exists() else Path(sys.executable)
    r = subprocess.run([str(py), str(Path(__file__).resolve()), "--_ocr", str(sp)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"})
    sp.unlink(missing_ok=True)
    m = re.search(r"^@@JSON (.*)$", r.stdout, re.M)
    if not m:
        sys.exit(f"!! OCR falló ({py.name}):\n{(r.stderr or r.stdout)[-1500:]}")
    return json.loads(m.group(1))


# ─────────────────────────────────────────────────────────────── pieza / config
def tanda_dir(t):
    p = Path(t)
    if p.is_absolute() and p.is_dir():
        return p
    for base in (Path.cwd(), EDIC, DL):
        if (base / t).is_dir():
            return (base / t).resolve()
    sys.exit(f"!! no encuentro la tanda «{t}»")


def leer_json(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def referencia(tdir, pieza, forzada):
    if forzada:
        f = Path(forzada)
        if f.exists():
            return f
        f = tdir / "_referencias" / (forzada if forzada.endswith(".mp4") else forzada + ".mp4")
        return f if f.exists() else None
    ref = (leer_json(tdir / "_referencias" / "_musica.json").get("mapa") or {}).get(pieza)
    if not ref:
        try:
            sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
            import estructura_referencia as er
            ref = er.winner_de(str(tdir), pieza)
        except Exception:  # noqa: BLE001
            ref = None
    f = tdir / "_referencias" / f"{ref}.mp4" if ref else None
    return f if f and f.exists() else None


def opt(opts, flag, default=None, tipo=str):
    m = re.search(rf"{re.escape(flag)}\s+(\S+)", opts or "")
    return tipo(m.group(1)) if m else default


# ─────────────────────────────────────────────────────────────── geometría del cartel
class Render:
    """Mide la caja del cartel como la dibuja SU motor: texto_pantalla.render (Poppins Bold, wrap a 864)
    o marco_pip.cartel_png (Poppins SemiBold, renglones explícitos con «\\n»)."""

    def __init__(self, modo, estilo):
        from PIL import ImageFont
        self.modo, self.estilo = modo, estilo
        self._f = {}
        self.FontT = ImageFont
        if modo == "tp":
            sys.path.insert(0, str(EDIC))
            import texto_pantalla as tp
            self.tp = tp
        # tp: el render final envuelve a 864 sí o sí. compose (marco_pip no envuelve): hasta 90 % = 972, lo que
        # Leandro aprobó en R68-ad5 «opción B» (caja blanca 4 renglones, ~960 px).
        self.ancho_max = ANCHO_MAX if modo == "tp" else 972
        self.max_w_render = None    # 28-10: con TAMAÑO POR RENGLÓN, el wrap del render final de texto_pantalla (75 % + padding)

    def fuente(self, fs):
        if fs not in self._f:
            peso = "Bold" if self.modo == "tp" else "SemiBold"
            self._f[fs] = self.FontT.truetype(str(EDIC / "fonts" / "Poppins" / f"Poppins-{peso}.ttf"), fs)
        return self._f[fs]

    def ancho_linea(self, l, fs):
        f = self.fuente(fs)
        if self.modo == "tp":
            b = f.getbbox(l)
            return b[2] - b[0] + 2 * round(fs * 0.55)
        return f.getlength(l) + 2 * int(fs * 0.45)

    def natural(self, palabras, fs):
        """renglones del wrap por palabra contra 864 (lo que hace el motor sin «\\n»)."""
        f, lin, act = self.fuente(fs), [], ""
        for w in palabras:
            cand = (act + " " + w).strip()
            if self.modo == "tp":
                cabe = f.getbbox(cand)[2] <= self.ancho_max - 2 * round(fs * 0.55)
            else:
                cabe = self.ancho_linea(cand, fs) <= self.ancho_max
            if cabe or not act:
                act = cand
            else:
                lin.append(act)
                act = w
        return lin + [act]

    def balanceado(self, palabras, n, fs):
        """n renglones minimizando el renglón más ancho (DP)."""
        k = len(palabras)
        if n >= k:
            return list(palabras)
        anch = {}

        def a(i, j):
            if (i, j) not in anch:
                anch[(i, j)] = self.ancho_linea(" ".join(palabras[i:j]), fs)
            return anch[(i, j)]
        INF = float("inf")
        best = [[(INF, None)] * (k + 1) for _ in range(n + 1)]
        best[0][0] = (0, None)
        for r in range(1, n + 1):
            for j in range(1, k + 1):
                for i in range(r - 1, j):
                    if best[r - 1][i][0] == INF:
                        continue
                    v = max(best[r - 1][i][0], a(i, j))
                    if v < best[r][j][0]:
                        best[r][j] = (v, i)
        lin, j = [], k
        for r in range(n, 0, -1):
            i = best[r][j][1]
            lin.insert(0, " ".join(palabras[i:j]))
            j = i
        return lin

    def caja(self, lineas, fs):
        """(ancho, alto) de la caja visible."""
        if self.modo == "tp":
            im, _ = self.tp.render("\n".join(lineas), self.estilo, fs, None, max_w=self.max_w_render)
            return im.size
        lh, padx, pady = int(fs * 1.25), int(fs * 0.45), int(fs * 0.28)
        f = self.fuente(fs)
        return int(max(f.getlength(l) for l in lineas)) + 2 * padx, lh * len(lineas) + 2 * pady

    def png(self, lineas, fs, path, texto_motor, fs_fijo=True):
        """el PNG que se quemaría (para el OCR). tp: por el CLI de texto_pantalla, como lo correrá editar.py.
        28-10: `fs_fijo=False` = SIN `--fs` (el tamaño por renglón de texto_pantalla, lo que se va a quemar); `--fs` queda sólo
        para la CALIBRACIÓN fs → alto OCR y para el tamaño aceptado con `--tolerancia`. Ya no se pasa `--ancho-pct 0` (default)."""
        if self.modo == "tp":
            r = subprocess.run([sys.executable, str(EDIC / "texto_pantalla.py"), texto_motor, "--estilo", self.estilo,
                                *(["--fs", str(fs)] if fs_fijo else []), "--tapar-cabeza", "--out", str(path)],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(CACHE))
            if r.returncode or not Path(path).exists():
                sys.exit(f"!! texto_pantalla falló:\n{r.stderr[-800:]}")
            return
        from PIL import Image, ImageDraw
        bw, bh = self.caja(lineas, fs)
        lh, pady = int(fs * 1.25), int(fs * 0.28)
        f = self.fuente(fs)
        im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=int(fs * 0.3), fill=(255, 255, 255, 255))
        for i, l in enumerate(lineas):
            d.text(((bw - f.getlength(l)) / 2, pady + i * lh), l, font=f, fill=(0, 0, 0, 255))
        im.save(path)


# ─────────────────────────────────────────────────────────────── obstáculos
def _firma(*partes):
    h = hashlib.md5()
    for p in partes:
        if isinstance(p, Path) and p.exists():
            s = p.stat()
            h.update(f"{p}|{s.st_size}|{int(s.st_mtime)}".encode())
        else:
            h.update(str(p).encode())
    return h.hexdigest()[:16]


def personas(base, desde, hasta, paso, sin_caja):
    """[(t, [(x0,y0,x1,y1), …])] cabeza+cuello de cada persona, de espacio_libre.py (rembg, Python312)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cf = CACHE / f"esp_{_firma(base, desde, hasta, paso, sin_caja)}.txt"
    if cf.exists():
        txt = cf.read_text(encoding="utf-8")
    else:
        py = PY312 if PY312.exists() else Path(sys.executable)
        cmd = [str(py), str(EDIC / "scripts" / "verificar" / "espacio_libre.py"), str(base), "--desde", f"{desde:.3f}",
               "--hasta", f"{hasta:.3f}", "--paso", str(paso), "--x", "0,1080", "--margen", "0"]
        for c in sin_caja:
            cmd += ["--sin-caja", c]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env={**os.environ, "PYTHONUTF8": "1"})
        if r.returncode:
            sys.exit(f"!! espacio_libre falló:\n{r.stderr[-1200:]}")
        txt = r.stdout
        cf.write_text(txt, encoding="utf-8")
    out = []
    for l in txt.splitlines():
        m = re.match(r"^\s+([\d.]+)s\s", l)
        if m:
            cajas = [tuple(int(v) for v in (x0, y0, x1, y1)) for y0, y1, x0, x1 in
                     re.findall(r"cabeza\+cuello y (-?\d+)-(-?\d+) x (-?\d+)-(-?\d+)", l)]
            out.append((float(m.group(1)), cajas))
    return out


def subtitulo(con_subs, sin_subs, desde, hasta, paso):
    """[(t, (y0, y1)|None)] — la capa del subtítulo = diferencia de los dos videos. None si no hay archivos."""
    if not (con_subs and sin_subs and con_subs.exists() and sin_subs.exists()):
        return None, "sin final.mp4/av_nosubs.mp4: subtítulo NO medido"
    import numpy as np
    sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    from sub_vs_cabeza_pip import leer_video
    n = max(1, int(round((hasta - desde) / paso)))
    A = leer_video(con_subs, W, H, desde, paso, n, gris=True)
    B = leer_video(sin_subs, W, H, desde, paso, n, gris=True)
    out, raros = [], 0
    for i in range(min(len(A), len(B))):
        d = np.abs(A[i].astype(np.int16) - B[i].astype(np.int16)) > 60
        filas = np.where(d.sum(1) >= 12)[0]
        if not len(filas):
            out.append((desde + i * paso, None))
            continue
        y0, y1 = int(filas.min()), int(filas.max())
        if y1 - y0 > 900:      # dos cuadros distintos (−ss antes de −i en un concat copy, IMPREVISTOS 04-10)
            raros += 1
            continue
        out.append((desde + i * paso, (y0, y1)))
    return out, (f"{raros} cuadro(s) de subtítulo descartados (diferencia de todo el cuadro)" if raros else "")


def libres(ocup, y0, y1):
    out, cur = [], y0
    for a, b in sorted(ocup):
        if b <= cur:
            continue
        if a > cur:
            out.append((cur, min(a, y1)))
        cur = max(cur, b)
        if cur >= y1:
            break
    if cur < y1:
        out.append((cur, y1))
    return [(a, b) for a, b in out if b - a > 0]


def ubicar(w, h, cabezas, capas, margen):
    """-> (y, tipo, margen_cabeza, margen_capa) o None. Una sola posición, centrada en X."""
    x0, x1 = (W - w) // 2, (W + w) // 2
    cab = [c for c in cabezas if c[2] + margen >= x0 and c[0] - margen <= x1]
    cap = [c for c in capas if c[2] + M_CAPA >= x0 and c[0] - M_CAPA <= x1]
    ocup = [(c[1] - margen, c[3] + margen) for c in cab] + [(c[1] - M_CAPA, c[3] + M_CAPA) for c in cap]
    techo_cab = min((c[1] for c in cab), default=None)
    opciones = []
    for lo in (SAFE[0], PISO_ARRIBA):
        for a, b in libres(ocup, lo, SAFE[1]):
            if b - a < h:
                continue
            if techo_cab is not None and b <= techo_cab - margen + 1:
                # F1-b (03-11): ARRIBA = centro del hueco 0→pelo (zonas.y_centrado, la regla de cartel_centro_hueco); si el centro
                # no deja el margen a la cabeza, pegado a ella como antes
                y, tipo = max(a, min(Z.y_centrado(h, Z.BORDE_SUP, techo_cab), b - h)), "arriba de la cabeza (centro 0→pelo)"
            else:
                y, tipo = int(a + (b - a - h) / 2), "banda libre"
            pref = (0 if tipo.startswith("arriba") else 1) + (0 if lo == SAFE[0] else 2)
            opciones.append((pref, -(b - a), y, tipo + ("" if lo == SAFE[0] else " (sobre el safe zone, ≥150)")))
        if opciones:
            break
    if not opciones:
        return None
    pref, _, y, tipo = min(opciones)

    def dist(cs):
        ds = []
        for c in cs:
            if c[3] <= y:
                ds.append(y - c[3])
            elif c[1] >= y + h:
                ds.append(c[1] - (y + h))
            else:
                ds.append(-1)
        return min(ds) if ds else None
    return y, tipo, dist(cab), dist(cap)


CHOQUES = {}     # (y, w, h) -> [t…] cuadros donde la caja pisa una cabeza (falsa cabeza a confirmar)


def ubicar_choque(w, h, pers, pips, capas, margen):
    """16-10 (R75-H19 ad5: ninguna altura libraba todos los planos y el editor PARTIÓ el cartel): si no hay banda libre
    en TODOS los planos, NO se parte — UNA sola y, la que pisa MENOS cuadros de cabeza (subs/inserts/PIP siguen duros).
    -> (y, tipo, None, margen_capa) o None. Los cuadros en choque quedan en CHOQUES para listarlos."""
    x0, x1 = (W - w) // 2, (W + w) // 2
    cap = [c for c in capas if c[2] + M_CAPA >= x0 and c[0] - M_CAPA <= x1]
    mejor = None
    for y in range(PISO_ARRIBA, SAFE[1] - h + 1, 10):
        if any(not (y + h <= c[1] - M_CAPA or y >= c[3] + M_CAPA) for c in cap):
            continue
        if any(p[2] + margen >= x0 and p[0] - margen <= x1 and not (y + h <= p[1] - margen or y >= p[3] + margen)
               for p in pips):
            continue
        ts = [t for t, cs in pers if any(c[2] + margen >= x0 and c[0] - margen <= x1 and
                                         not (y + h <= c[1] - margen or y >= c[3] + margen) for c in cs)]
        clave = (len(ts), 0 if y >= SAFE[0] else 1, abs(y - 1000))
        if mejor is None or clave < mejor[0]:
            mejor = (clave, y, ts)
    if not mejor:
        return None
    _, y, ts = mejor
    CHOQUES[(y, w, h)] = ts
    ds = [(y - c[3]) if c[3] <= y else (c[1] - (y + h)) for c in cap if c[3] <= y or c[1] >= y + h]
    return y, f"CHOCA con la cabeza en {len(ts)} de {len(pers)} cuadros (falsa cabeza a confirmar)", None, (min(ds) if ds else None)


def _es_con_cartel(p):
    """una base que YA trae el cartel quemado se mide contra sí misma (R75-H19 ad6 «chocaba consigo mismo»)."""
    n = Path(p).name.lower()
    return n.startswith(("final_txt", "final_rot", "final_fx")) or "FINAL CLAUDE" in str(p).replace("\\", "/")


def _o_resuelta(o, edit):
    """18-11 (HERRAMIENTA «sin rojo», H77 `--hasta HOOK_FIN`): `<SECCIÓN>_INI|_FIN` → segundos del armado con la MISMA función
    que `editar.py` (`scripts/comun/marcadores_tiempo.py`); lo que no se puede resolver frena acá, no en un float()."""
    if str(EDIC / "scripts") not in sys.path:
        sys.path.insert(0, str(EDIC / "scripts"))
    from comun import marcadores_tiempo as MT
    r, faltan = MT.resolver(o, edit)
    if faltan:
        sys.exit(f"!! marcador de tiempo sin resolver en el cartel → {'; '.join(faltan)}")
    return r


# ─────────────────────────────────────────────────────────────── principal
def resolver(a):
    tdir = tanda_dir(a.tanda)
    pdir = tdir / a.pieza
    if not pdir.is_dir():
        alt = [d.name for d in tdir.iterdir() if d.is_dir() and re.sub(r"\D", "", d.name) == re.sub(r"\D", "", a.pieza)]
        sys.exit(f"!! no existe {pdir}" + (f" — ¿quisiste {', '.join(alt)}?" if alt else ""))
    edit = pdir / "edit"
    ed = leer_json(tdir / "_edicion.json")
    pc = ed.get(a.pieza, {}) if isinstance(ed.get(a.pieza), dict) else {}
    comp = leer_json(edit / "compose.json")
    carteles = []          # [{texto, desde, hasta, opts, idx}]
    if comp.get("carteles"):
        modo = "compose"
        for i, c in enumerate(comp["carteles"]):
            carteles.append({"texto": c["texto"].replace("\n", " "), "desde": c.get("t0", 0.0),
                             "hasta": c.get("t1", 3.0), "opts": c, "idx": i})
    else:
        modo = "tp"
        cv = pc.get("cartel")
        if isinstance(cv, list):
            for i, c in enumerate(cv):
                o = _o_resuelta(str(c.get("opts", "")), edit)
                carteles.append({"texto": c["texto"], "desde": opt(o, "--desde", 0.0, float),
                                 "hasta": opt(o, "--hasta", 3.0, float), "opts": o, "idx": i})
        elif cv:
            o = _o_resuelta(str(pc.get("cartel_opts", "")), edit)
            carteles.append({"texto": cv, "desde": opt(o, "--desde", 0.0, float),
                             "hasta": opt(o, "--hasta", 3.0, float), "opts": o, "idx": None})
    if a.texto:
        if not carteles:
            carteles = [{"texto": a.texto, "desde": 0.0, "hasta": 3.0, "opts": "", "idx": None}]
        else:
            carteles[0]["texto"] = a.texto
    if not carteles:
        sys.exit(f"!! {a.pieza}: sin cartel en _edicion.json ni en edit/compose.json (y sin --texto)")
    return tdir, pdir, edit, ed, comp, modo, carteles


def base_sin_cartel(edit, modo, forzada):
    if forzada:
        return Path(forzada), ""
    if modo == "tp":
        return edit / "av_nosubs.mp4", ""
    # la MÁS NUEVA: en R68-ad5 `_sincartel/` era de antes del reencuadre de la opción B (cabezas en otro lugar)
    cands = [c for c in [edit / "_compose" / "_sincartel" / "av_nosubs.mp4",
                         *(edit / "_compose").glob("av_sin_cartel*.mp4")] if c.exists()]
    if cands:
        c = max(cands, key=lambda p: p.stat().st_mtime)
        av = edit / "av_nosubs.mp4"
        viejo = av.exists() and av.stat().st_mtime - c.stat().st_mtime > 300
        return c, (f"⚠ base sin cartel {c.name} es ANTERIOR a av_nosubs.mp4: re-hacerla si cambió el video" if viejo else "")
    return edit / "av_nosubs.mp4", ("⚠ sin base SIN cartel (compose): mido sobre av_nosubs CON el cartel actual — "
                                    "hacer `_compose/_sincartel/` (IMPREVISTOS «muestra de un cartel compuesto»)")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--ref")
    ap.add_argument("--texto")
    ap.add_argument("--base", help="video SIN cartel ni subtítulo (default: edit/av_nosubs.mp4 o _compose/_sincartel)")
    ap.add_argument("--paso", type=float, default=0.25)
    ap.add_argument("--margen", type=int, default=30, help="aire contra cabeza+cuello (px)")
    ap.add_argument("--ref-hasta", type=float, default=60.0)
    ap.add_argument("--fps", type=float, default=1.0)
    ap.add_argument("--tolerancia", type=float, default=1.0,
                    help="fracción del tamaño de la ref aceptada si a tamaño pleno no entra (0,85 = umbral del gate; "
                         "default 1 = no se acepta menos: sale 2 e informa lo más grande que entra)")
    a = ap.parse_args(argv)

    tdir, pdir, edit, ed, comp, modo, carteles = resolver(a)
    ref = referencia(tdir, a.pieza, a.ref)
    base, aviso_base = base_sin_cartel(edit, modo, a.base)
    if a.base and _es_con_cartel(base):
        sys.exit(f"!! --base {base.name} ya trae el cartel quemado: cartel_auto chocaría consigo mismo (R75-H19 ad6). "
                 f"Usar edit/av_nosubs.mp4 (sin cartel ni subs) o no pasar --base")
    if not base.exists():
        sys.exit(f"!! falta el video base {base}")
    split = leer_json(edit / "split.json")
    CACHE.mkdir(parents=True, exist_ok=True)
    out_lines, cambios, rc = [], [], 0
    donde = "edit/compose.json" if modo == "compose" else "_edicion.json"
    out_lines.append(f"cartel_auto {tdir.name} {a.pieza} · {len(carteles)} cartel(es) en {donde}"
                     + (f" · ref {ref.stem}" if ref else " · SIN referencia (sólo piso de lectura)")
                     + (f" · {aviso_base}" if aviso_base else ""))

    ocr_ref = ocr({"ref": str(ref), "ref_hasta": a.ref_hasta, "fps": a.fps}) if ref else {}
    rmed = (ocr_ref.get("ref") or {}).get("med")
    # 07-10 (Leandro): ESTÁNDAR FIJO de texto en pantalla (scripts/comun/texto_estandar.py: ascendente 49 px, texto ≤ 784 px,
    # interlínea 85); reemplaza el ×1,20 de la referencia (FACTOR_REF queda sólo como dato en tamano_texto.py). Si no
    # entra, más renglones, nunca letra más chica. El tamaño se calcula por cartel (fuente de su motor) más abajo.
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from texto_estandar import fs_para, ALTO_ASCENDENTE, ANCHO_MAX as ANCHO_STD
    objetivo = ALTO_ASCENDENTE * 1.0   # px de ascendente (informativo); el fs sale de fs_para()
    if ref:
        out_lines.append(f"ref {ref.stem}: mediana {rmed * H:.0f} px (sólo dato) · ESTÁNDAR FIJO 07-10: ascendente "
                         f"{ALTO_ASCENDENTE} px, texto ≤ {ANCHO_STD} px" if rmed else
                         f"ref {ref.stem}: sin texto medible · ESTÁNDAR FIJO 07-10 ascendente {ALTO_ASCENDENTE} px")

    # 16-10 (Leandro: «el cartel inicial siempre persiste en la misma altura»): los carteles del hook (arrancan ≤ 0,6 s,
    # encadenados con hueco ≤ 0,35 s; el estilo `renglon` apilado queda afuera) comparten UNA y: se miden sobre todo el
    # tramo y, tras el loop, se alinean al mismo borde superior. Nunca 2+ entradas a distinta y.
    cadena_hook = []
    _cs = sorted((x for x in carteles if "--estilo renglon" not in str(x["opts"]) and "renglon" not in str(x["opts"])),
                 key=lambda x: float(x["desde"]))
    if _cs and float(_cs[0]["desde"]) <= 0.6:
        cadena_hook = [_cs[0]]
        for x in _cs[1:]:
            if float(x["desde"]) <= float(cadena_hook[-1]["hasta"]) + 0.35:
                cadena_hook.append(x)
            else:
                break
    if len(cadena_hook) < 2:
        cadena_hook = []

    for c in carteles:
        estilo = (opt(c["opts"], "--estilo", "blanca") if modo == "tp" else "blanca")
        R = Render(modo, estilo)
        palabras = c["texto"].split()
        d0, d1 = float(c["desde"]), float(c["hasta"])
        if c in cadena_hook:      # 16-10: los carteles encadenados del hook se miden sobre TODO el tramo del hook
            d0, d1 = min(x["desde"] for x in cadena_hook), max(x["hasta"] for x in cadena_hook)
        # ── obstáculos de la ventana
        sin_caja, cajas_fijas = [], []
        costura = split.get("costura_y")
        if costura and any(p.get("modo") == "split" and p["t0"] < d1 and p["t1"] > d0 for p in split.get("planos", [])):
            # corta la fusión persona↔b-roll en la costura; desde 07-10 la costura es un DEGRADÉ de `fundido` px (130)
            # centrado → la franja de fusión es ±fundido/2, no ±8
            _f2 = int(split.get("fundido", 130)) // 2 + 8
            sin_caja.append(f"0,{costura - _f2},1080,{costura + _f2}")
        for p in split.get("planos", []):
            if p.get("modo") == "insert" and p.get("caja") and p["t0"] < d1 and p["t1"] > d0:
                x0, y0, x1, y1 = p["caja"]
                cajas_fijas.append((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
        for ins in comp.get("inserts", []):
            z = ins.get("zona")
            if z and z != [0, 0, W, H] and ins["t0"] < d1 and ins["t1"] > d0:
                cajas_fijas.append(tuple(z))
        pips = []
        for p in comp.get("pips", []):
            if p["t0"] < d1 and p["t1"] > d0:
                cw, ch = (p["crop"][2], p["crop"][3]) if p.get("crop") else (W, H)
                sys.path.insert(0, str(EDIC / "scripts" / "comun"))
                from pip_estandar import pips_ancho
                an = pips_ancho(p, cw, ch, H)
                alto = int(an * ch / max(1, cw))
                pips.append((p["x"], p["y"], p["x"] + an, p["y"] + alto))
        pers = personas(base, d0, d1, a.paso, sin_caja)
        cabezas = [b for _, cs in pers for b in cs] + pips
        sub, aviso_sub = subtitulo(edit / "final.mp4", edit / "av_nosubs.mp4", d0, d1, a.paso)
        capas = cajas_fijas + ([(0, s[0], W, s[1]) for _, s in sub if s] if sub else [])

        # ── cuerpo: calibrar fs → alto OCR con el propio cartel
        fs0 = 60
        nat0 = R.natural(palabras, fs0)
        cal = CACHE / f"cal_{os.getpid()}.png"
        R.png(nat0, fs0, cal, " ".join(palabras))
        res = ocr({"pngs": [{"path": str(cal), "y": 600}]})["pngs"][0]
        # una caja OCR que junta dos renglones (> 1,5 fs) no es un alto de línea
        hs = [x["h"] for x in res if x["h"] * H < 1.5 * fs0]
        k = (st.median(hs) * H / fs0) if hs else 1.0
        if os.environ.get("CARTEL_AUTO_DEBUG"):
            print("   [debug] calibración fs60:", [(x["txt"], round(x["h"] * H)) for x in res], f"k={k:.3f}")
        # ⛔ 07-10 ESTÁNDAR FIJO: el cuerpo lo da el estándar para la fuente de SU motor (ascendente 49 px), y el TEXTO
        # (sin el padding de la caja) ≤ 784 px: más renglones si no entra, nunca letra más chica.
        fs = fs_para(R.fuente(60).path, 1080)
        R.ancho_max = ANCHO_STD + 2 * (round(fs * 0.55) if modo == "tp" else int(fs * 0.45))
        # ⛔ 28-10 (H66 #71): en tp el cartel sale por el TAMAÑO POR RENGLÓN de texto_pantalla (default): letra y renglones los fija
        # `info_cartel` (el MISMO cálculo); acá sólo se busca la POSICIÓN y ya no se escribe `--ancho-pct 0 --fs` (ese camino viejo
        # apagaba el tamaño por renglón y `cartel_caracteres` daba rojo). Emoji / estilo renglon: el camino de antes.
        fijas = None
        _tp = getattr(R, "tp", None)
        if modo == "tp" and estilo != "renglon" and not any(_tp._es_emoji(ch) for ch in c["texto"]):
            _ttf = _tp.FONTS / _tp.FUENTE_ESTILO[estilo] if estilo in _tp.FUENTE_ESTILO else _tp.FONTS / "Poppins" / "Poppins-Bold.ttf"
            _caja = _tp.ESTILOS[estilo][0] is not None
            _inf = _tp.info_cartel(_tp._rojas_mayuscula(c["texto"]), _ttf, mayusculas=estilo in _tp.MAYUSCULAS, con_fondo=_caja,
                                   ancho_pct=_tp.ANCHO_PCT_CARTEL, cap_max=_tp.CAP_MAX_CARTEL)
            fs, fijas = _inf["fs"], _inf["renglones"]
            R.max_w_render = R.ancho_max = round(W * _tp.ANCHO_PCT_CARTEL / 100) + (0 if _caja else 2 * round(fs * 0.55)) + 6
            if _inf["aviso"]:
                out_lines.append(f"⚠ «{c['texto'][:40]}»: REESCRIBIR MÁS CORTO (≤3 renglones · MAYÚS ≤15 / oración ≤22 car.); no se achica")

        def probar(fs, choque=False):
            """mejor (pref, extra, renglones, w, h, ubicación) a este cuerpo, o None: más renglones antes que menos letra.
            28-10: con tamaño por renglón (`fijas`) los renglones son los de texto_pantalla y sólo se busca dónde entran."""
            if fijas:
                opciones = [(fijas, 0)]
            else:
                nat = R.natural(palabras, fs)
                opciones = [(nat if n == len(nat) else R.balanceado(palabras, n, fs), n - len(nat))
                            for n in range(len(nat), min(len(palabras), len(nat) + 3) + 1)]
            cands = []
            for lin, extra in opciones:
                w, h = R.caja(lin, fs)
                if w > R.ancho_max + 2:
                    continue
                u = ubicar(w, h, cabezas, capas, a.margen)
                if not u and choque:
                    u = ubicar_choque(w, h, pers, pips, capas, a.margen)
                if u:
                    pref = 0 if u[1].startswith("arriba") and "150" not in u[1] else (1 if "150" not in u[1] else 2)
                    cands.append((pref, extra, lin, w, h, u))
            return min(cands, key=lambda x: (x[0], x[1])) if cands else None

        nota_tol = ""
        if not probar(fs) and probar(fs, True):
            pass       # 16-10: una sola y con la MENOS choques (no se parte); abajo se lista la falsa cabeza a confirmar
        elif not probar(fs):
            # ¿cuánto es lo MÁS grande que entra? (informa; sólo se acepta con --tolerancia explícita)
            piso_fs = max(28, math.ceil(max(objetivo * a.tolerancia, PISO_LECTURA * H) / k))
            entra = next((f for f in range(fs - 1, 27, -1) if probar(f)), None)
            if entra and a.tolerancia < 1 and entra >= piso_fs:
                nota_tol = (f"⚠ a tamaño de ref NO entra: fs {entra} = lo más grande que entra, aceptado por "
                            f"--tolerancia {a.tolerancia:g}")
                fs = entra
            else:
                out_lines.append(f"!! «{c['texto'][:40]}…» {d0:.2f}-{d1:.2f} s: NO ENTRA en una posición a fs {fs} (≈ ref) "
                                 f"ni con +3 renglones; lo más grande que entra: "
                                 + (f"fs {entra} ≈ {entra * k:.0f} px = {entra * k / objetivo * 100:.0f} % del objetivo"
                                    if entra else "nada") + ". Acortar el texto o partirlo en dos tramos (o "
                                 "`--tolerancia 0.85` = el umbral del gate, decisión del coordinador)")
                out_lines.append(f"    espacio: cabezas y {min((b[1] for b in cabezas), default='—')}-"
                                 f"{max((b[3] for b in cabezas), default='—')} · subs "
                                 + (", ".join(sorted({f'{s[0]}-{s[1]}' for _, s in sub if s}))[:80] if sub else "—"))
                rc = 2
                continue
        elegido, medido = None, None
        for _ in range(5):
            mejor = probar(fs) or probar(fs, True)
            if not mejor:
                break
            _, extra, lin, w, h, u = mejor
            texto_motor = " ".join(palabras) if (modo == "tp" and extra == 0) else "\n".join(lin)
            fs_fijo = not fijas or bool(nota_tol)      # 28-10: con tamaño por renglón, `--fs` sólo si --tolerancia lo achicó
            if fijas:
                texto_motor = c["texto"] if not nota_tol else "\n".join(lin)   # el MISMO texto que recibirá texto_pantalla
            png = CACHE / f"fin_{os.getpid()}.png"
            R.png(lin, fs, png, texto_motor, fs_fijo=fs_fijo)
            from PIL import Image
            pw, ph = Image.open(png).size
            res = ocr({"pngs": [{"path": str(png), "y": u[0]}]})["pngs"][0]
            hs = [x["h"] for x in res if x["h"] * H < 1.5 * fs]
            medido = st.median(hs) * H if hs else 0
            if os.environ.get("CARTEL_AUTO_DEBUG"):
                print(f"   [debug] fs{fs}:", [(x["txt"], round(x["h"] * H)) for x in res])
            if (pw, ph) != (w, h) and modo == "tp":
                u2 = (ubicar(pw, ph, cabezas, capas, a.margen)
                      or (ubicar_choque(pw, ph, pers, pips, capas, a.margen) if u[1].startswith("CHOCA") else None))   # el motor partió distinto: re-ubicar con lo real
                if not u2:
                    break
                w, h, u = pw, ph, u2
            elegido = (fs, lin, w, h, u, texto_motor, extra if not (fijas and nota_tol) else 1)   # achicado: se escriben los renglones
            break      # 07-10: tamaño estándar fijo, sin subir el cuerpo hasta alcanzar un objetivo de la ref
        if not elegido:
            out_lines.append(f"!! «{c['texto'][:40]}…» {d0:.2f}-{d1:.2f} s: NO ENTRA en una sola posición a fs {fs} "
                             f"(≥ ref) ni con +3 renglones — acortar el texto o partirlo en dos tramos; nunca letra más chica")
            rc = 2
            continue
        fs, lin, w, h, u, texto_motor, extra = elegido
        y, tipo, mcab, mcap = u
        c["_y"], c["_h"] = y, h
        if tipo.startswith("CHOCA"):
            ts = CHOQUES.get((y, w, h), [])
            out_lines.append(f"⚠ FALSA CABEZA A CONFIRMAR → leer_frames + `texto_vs_cara_final --visto` (el cartel NO se parte ni "
                             f"se mueve): ninguna altura libra todos los planos; y {y} choca en t = "
                             + ", ".join(f"{t:.2f}" for t in ts[:12]) + (" …" if len(ts) > 12 else ""))
        if nota_tol:
            if rmed and medido < objetivo * a.tolerancia:
                nota_tol += f" — pero el OCR mide {medido:.0f} px < {a.tolerancia:g} × {objetivo:.0f}: NO se aplica"
                rc = 2
            out_lines.append("    " + nota_tol)
        pct =f"{medido / (rmed * H) * 100:.0f} % de la ref" if rmed and medido else "sin ref"
        out_lines.append(f"[{c['idx'] if c['idx'] is not None else 0}] {d0:.2f}-{d1:.2f} s · fs {fs} · {len(lin)} renglones"
                         f"{' (+' + str(extra) + ' para entrar)' if extra else ''} · caja {w}x{h} · y {y}-{y + h} "
                         f"({tipo}) · OCR {medido:.0f} px = {pct}")
        out_lines.append(f"    margen: cabeza {('—' if mcab is None else str(mcab) + ' px')} · subs/inserts "
                         f"{('—' if mcap is None else str(mcap) + ' px')}"
                         + (f" · {len(pips)} PIP por geometría" if pips else "") + (f" · {aviso_sub}" if aviso_sub else ""))
        if modo == "tp":
            # 28-10 (H66 #71): sin `--ancho-pct 0 --fs` → texto_pantalla usa el TAMAÑO POR RENGLÓN (default); `--fs` sólo si no
            # aplica (emoji) o si `--tolerancia` lo achicó (decisión del coordinador: la auditoría lo marca «tamaño a mano»)
            nuevo = (f"--estilo {estilo} --desde {d0:g} --hasta {d1:g}" + (f" --fs {fs}" if (not fijas or nota_tol) else "")
                     + f" --tapar-cabeza --y {y}")
            antes = c["opts"]
            out_lines.append(f"    opts: {nuevo}" + (f"  (antes: {antes})" if antes else ""))
            cambios.append((c, nuevo, texto_motor if extra else None))
        else:
            cy = y + h // 2
            o = c["opts"]
            out_lines.append(f"    compose: cx 540 cy {cy} fs {fs} texto «{' / '.join(lin)}»  (antes: cx {o.get('cx')} "
                             f"cy {o.get('cy')} fs {o.get('fs')}, {o['texto'].count(chr(10)) + 1} renglones)")
            cambios.append((c, {"cx": 540, "cy": cy, "fs": fs, "texto": "\n".join(lin)}, None))

    # 16-10: alinear los carteles del hook a UNA y (el borde superior de la caja más alta; las más bajas, mismo borde,
    # ocupan un subconjunto del alto y del ancho → siguen libres)
    ch_ok = [c for c in cadena_hook if "_y" in c]
    if len(ch_ok) > 1 and len(ch_ok) == len(cadena_hook):
        mayor = max(ch_ok, key=lambda c: c["_h"])
        y_u = mayor["_y"]
        cambios2 = []
        for c, nuevo, tx in cambios:
            if c in ch_ok:
                if modo == "tp":
                    nuevo = re.sub(r"--y \d+", f"--y {y_u}", nuevo)
                else:
                    nuevo = {**nuevo, "cy": y_u + c["_h"] // 2}
            cambios2.append((c, nuevo, tx))
        cambios = cambios2
        out_lines.append(f"✓ carteles del hook ({len(ch_ok)}) alineados a UNA y = {y_u}")
    if a.aplicar and cambios and rc == 0:
        bk = tdir / "_backup"
        bk.mkdir(exist_ok=True)
        ts = time.strftime("%Y%m%d-%H%M%S")
        if modo == "tp":
            shutil.copy2(tdir / "_edicion.json", bk / f"_edicion.json.{a.pieza}-cartel_auto-{ts}.bak")
            pc = ed[a.pieza]
            for c, nuevo, texto_nuevo in cambios:
                if c["idx"] is None:
                    pc["cartel_opts"] = nuevo
                    if texto_nuevo:
                        pc["cartel"] = texto_nuevo
                else:
                    pc["cartel"][c["idx"]]["opts"] = nuevo
                    if texto_nuevo:
                        pc["cartel"][c["idx"]]["texto"] = texto_nuevo
            (tdir / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            out_lines.append(f"✓ escrito en _edicion.json (backup _backup/) → `editar.py {tdir.name} {a.pieza} --desde cartel`")
        else:
            shutil.copy2(edit / "compose.json", bk / f"{a.pieza}-compose.json.cartel_auto-{ts}.bak")
            for c, nuevo, _ in cambios:
                comp["carteles"][c["idx"]].update(nuevo)
            (edit / "compose.json").write_text(json.dumps(comp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            out_lines.append(f"✓ escrito en edit/compose.json (backup _backup/) → `marco_pip.py {edit}` → "
                             f"`editar.py {tdir.name} {a.pieza} --desde subs`")
    elif not a.aplicar:
        out_lines.append("(sin --aplicar: nada escrito)")
    for l in out_lines[:8] if len(carteles) == 1 else out_lines:
        print(l)
    return rc


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--_ocr":
        modo_ocr(sys.argv[2])
        sys.exit(0)
    if _necesita_312() and PY312.exists() and Path(sys.executable).resolve() != PY312.resolve():
        sys.exit(subprocess.run([str(PY312), str(Path(__file__).resolve()), *sys.argv[1:]]).returncode)
    sys.exit(main(sys.argv[1:]))
