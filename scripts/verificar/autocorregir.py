# -*- coding: utf-8 -*-
"""autocorregir.py — el paso `autocorregir` de `editar.py` (Leandro 08-10): cuando el cierre da ROJO prueba los arreglos
DETERMINISTAS conocidos (hasta 2 intentos por rojo) y frena SÓLO en lo que pide criterio.

    python scripts/verificar/autocorregir.py <TANDA> <adN> [--vueltas 2] [--sin-cierre-previo] [--solo-diagnostico]
    En `editar.py`: `"autocorregir": true` en `_edicion.json` (pieza o `_default`). Apagado por default: sin la clave nada cambia.

⛔ CADA ARREGLO CODIFICA EL PORQUÉ DE LA REGLA, no sólo la acción (Leandro 08-10): si la condición de fondo no se cumple,
NO arregla y deja el rojo con la medida. Los arreglos (y su condición):

  1. texto_vs_cara_final · subtítulo sobre cara/cuello/pelo del que habla — PORQUÉ: el sub nunca tapa cabeza ni cuello, pero
     tampoco salta de zona («una sola zona de lectura por tramo»: ≤ 150 px entre carteles vecinos, si no «marea»).
       (a) tramo de a-roll CORTO entre dos cutaways (hueco ≤ 4 s) → alargar el cutaway vecino hasta cubrirlo, con el clip ≤ 3,0 s
           (≤ 2,5 preferido) y el borde nuevo en minipausa/oración/corte (`plan_broll`: se edita el «texto» del plan, se valida y
           se re-aplica: 0 rojos NUEVOS o se revierte);
       (b) si no se puede: `mv_zonas` en `_edicion.json` de la pieza (no en el job, que el build pisa), el MÍNIMO movimiento que
           libera la cara (medido en la línea del gate) + 25 px (60 en el 2.º intento), a ≤ 150 px de las zonas vecinas, dentro
           de la zona segura. Si hace falta más → NO arregla.
     Gate NO declarable: jamás se declara.
  2. qa_contraste_render (rojo o «SIN MEDIR») — PORQUÉ: el sombreado negro se tiene que VER (FOUNDER, piso 1,0), no declarable.
       (a) `silueta_fuerza` < 1,0 (o ausente) → 1,0 en `_edicion.json`; (b) ya en 1,0 y sigue rojo: debajo hay b-roll →
       «pide b-roll más oscuro» (criterio); persona sola → frena. Nunca declara.
  3. cuadro_intruso — PORQUÉ: un intruso en una COSTURA de tomas es el «corte bug» y NUNCA se declara. Se acepta SÓLO si TODAS
     las marcas caen dentro de una luz del fx Y la versión SIN luces (`edit/final_txt.mp4`/`final.mp4`) da 0 en esos instantes:
     entonces `_declaraciones` lleva la medida. Si no, el rojo queda.
  4. tramos_minipausa · borde de b-roll en plena voz — PORQUÉ: el tope de 3 s le gana a la minipausa (Leandro 08-10) pero sólo
     cuando no hay otra opción. Si existe una minipausa/oración/corte donde un clip de ≤ 3 s (y ≥ 0,8 s) podría cambiar → se MUEVE
     el borde ahí (plan + `plan_broll` + rebuild); si no existe ninguna en esa ventana → se acepta con la medida.
  5. Palabra de 0 s en el transcript (subs_vs_guion FALTA mientras la coherencia dice que el audio la trae) — PORQUÉ: la palabra
     SÍ está en el audio. Se parte el tramo (palabra de 0 s + vecina larga) en el mínimo de ENERGÍA entre las dos, en
     `transcripts/0N.json` y `timeline.json`, y se re-quema desde subs. Sin valle claro (< 4 dB) → no arregla.
  6. subs_vs_guion SUSTITUCIÓN / coherencia «se oye X donde el guión dice Y» — PORQUÉ: casi-homófono → gana el GUIÓN (Whisper no
     prueba nada); habla claramente distinta en FOUNDER → se corrige el GUIÓN (es lo que se dijo). Distancia fonética
     rioplatense (`sim_fonetica` ≥ UMBRAL_FON = 0,55) + SEGUNDO OÍDO (whisper-large-v3-turbo sobre la voz aislada): si turbo oye
     el guión, o discrepa de medium → casi-homófono → se corrige la PALABRA en el transcript (nunca un fix_seq de varias
     palabras: en `single` arma un solo cartel). Si turbo oye lo mismo que medium (y difiere del guión) → «habla real: proponer
     corrección de guión» y NO se toca. En coherencia el casi-homófono se declara con la medida (es el audio, no el sub).
  7. fin_de_toma / coherencia «falta X» al final de un bloque — PORQUÉ: preparación, no edición; reescribir un `0N.mp4` lo frena
     el permiso. Sólo MIDE (energía en el crudo según `_tomas.json`) y deja el comando ffmpeg exacto para Leandro.

NUNCA solo (frenar y listar): elegir/cambiar un b-roll por contenido, bordes_broll, costura_degrade, tamano_texto, guión.

Escribe `<pieza>/edit/_AUTOCORRECCION.md` (qué regla, la medida, qué cambió, resultado; y lo que queda para criterio).
Máx. 2 vueltas (arreglar → re-correr desde el paso mínimo → cierre). Sale 0 sólo si el último cierre queda sin ROJO.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "banco"))
sys.path.insert(0, str(EDIC / "scripts" / "cerebro"))

UMBRAL_FON = 0.55        # similitud fonética mínima para ser candidato a casi-homófono (ver sim_fonetica)
SAFETY_PX = (25, 60)     # px extra sobre el movimiento mínimo, 1.er y 2.º intento
ZONA_MAX_PX = 150        # «una sola zona de lectura por tramo»: ≤150 px entre carteles vecinos
HUECO_CORTO_S = 4.0      # tramo de a-roll «corto» entre dos cutaways
TOPE_S, PREF_S, PISO_S = 3.0, 2.5, 0.8


def _tope_clip(plano):
    """Tope del clip de ese plano: 2,0 s si es persona caminando (Leandro 08-10), si no TOPE_S — comun/tope_broll.py.
    17-11 (ritmo Magic Clean): el plano del a-roll va ANCLADO a palabras → sin tope fijo de 2,2 s (`tope_para(..., anclado=True)`
    = None); queda TOPE_S como techo propio del autocorrector y el fin de frase lo mide el gate (`broll_vs_reglas`)."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    import tope_broll as TB  # noqa: E402
    t = TB.tope_para(str(plano.get("clip") or plano.get("src") or ""), anclado=True)
    return TOPE_S if t is None else min(TOPE_S, t)
VALLE_DB = 4.0           # profundidad mínima del valle de energía para partir una palabra de 0 s
PASOS = ["listar", "transcribir", "qa_clips", "job", "anclar", "build", "qa_build", "subs", "qa_subs", "cartel", "fx",
         "qa_final", "cierre"]
VENV_VOZ = EDIC / ".venv-voz" / "Scripts" / "python.exe"
PY_STEPS = r"C:\Program Files\Python312\python.exe"


# ───────────────────────────────────────────────────────────── utilidades
def norm(s):
    t = unicodedata.normalize("NFD", str(s).lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ ]+", " ", t).split()


def run(cmd, timeout=3600, env=None):
    e = dict(os.environ)
    e.update({"PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "EDITAR_SIN_AUTOCORREGIR": "1"})
    if env:
        e.update(env)
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=e, cwd=str(EDIC), timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def py_steps():
    return PY_STEPS if Path(PY_STEPS).exists() else sys.executable


def ms(x):
    return f"{x:.2f}"


# ── fonética rioplatense simple ─────────────────────────────────────────────────────────────────
def clave_fonetica(txt):
    s = unicodedata.normalize("NFD", str(txt).lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn" or c == "\u0303")
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"[^a-zñ ]", "", s).replace(" ", "").replace("ñ", "ny")
    for a, b in (("ll", "y"), ("qu", "k"), ("gu(?=[ei])", "g")):
        s = re.sub(a, b, s)
    s = re.sub(r"c(?=[ei])", "s", s)
    s = re.sub(r"z", "s", s)
    s = re.sub(r"c", "k", s)
    s = re.sub(r"g(?=[ei])", "j", s)
    s = re.sub(r"h", "", s)
    s = re.sub(r"v", "b", s)
    s = re.sub(r"w", "u", s)
    s = re.sub(r"x", "ks", s)
    s = re.sub(r"y", "y", s)
    return re.sub(r"(.)\1+", r"\1", s)


_VOC = set("aeiou")
_CLASE = {"b": "p", "p": "p", "d": "t", "t": "t", "g": "k", "k": "k", "m": "n", "n": "n", "l": "r", "r": "r",
          "s": "s", "f": "s", "j": "s", "y": "y"}


def _sub(a, b):
    if a == b:
        return 0.0
    if a in _VOC and b in _VOC:
        return 0.5
    if a in _VOC or b in _VOC:
        return 1.0
    return 0.5 if _CLASE.get(a) == _CLASE.get(b) else 1.0


def _indel(c):
    return 0.45 if c in _VOC else 1.0


def sim_fonetica(a, b):
    """1 = suenan igual. Levenshtein ponderado sobre la clave fonética rioplatense (seseo, b/v, ll/y, h muda, qu/k, c/z/s):
    vocal sustituida 0,5 · vocal insertada/borrada 0,45 · consonante de la misma clase 0,5 · el resto 1. Umbral UMBRAL_FON."""
    x, y = clave_fonetica(a), clave_fonetica(b)
    if not x or not y:
        return 0.0
    n, m = len(x), len(y)
    D = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D[i][0] = D[i - 1][0] + _indel(x[i - 1])
    for j in range(1, m + 1):
        D[0][j] = D[0][j - 1] + _indel(y[j - 1])
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j] + _indel(x[i - 1]), D[i][j - 1] + _indel(y[j - 1]),
                          D[i - 1][j - 1] + _sub(x[i - 1], y[j - 1]))
    peso = max(sum(_indel(c) for c in x), sum(_indel(c) for c in y)) or 1
    return round(max(0.0, 1 - D[n][m] / peso), 3)


# ── edición TEXTUAL de _edicion.json (a mano, una línea por pieza: no se reformatea) ─────────────
def _fin_str(t, i):
    j = i + 1
    while j < len(t):
        if t[j] == "\\":
            j += 2
            continue
        if t[j] == '"':
            return j + 1
        j += 1
    raise ValueError("cadena sin cerrar")


def _fin_valor(t, i):
    c = t[i]
    if c == '"':
        return _fin_str(t, i)
    if c in "{[":
        d, j = 0, i
        while j < len(t):
            if t[j] == '"':
                j = _fin_str(t, j)
                continue
            if t[j] in "{[":
                d += 1
            elif t[j] in "}]":
                d -= 1
                if d == 0:
                    return j + 1
            j += 1
        raise ValueError("valor sin cerrar")
    j = i
    while j < len(t) and t[j] not in ",}\n":
        j += 1
    return j


def _claves_obj(t, i0, i1):
    """{clave: (ini_valor, fin_valor)} de las claves a profundidad 1 del objeto t[i0:i1] ('{' ... '}')."""
    out, j = {}, i0 + 1
    while j < i1 - 1:
        if t[j] == '"':
            fin = _fin_str(t, j)
            k = json.loads(t[j:fin])
            m = re.match(r"\s*:\s*", t[fin:])
            if m:
                vi = fin + m.end()
                ve = _fin_valor(t, vi)
                out[k] = (vi, ve)
                j = ve
                continue
            j = fin
            continue
        j += 1
    return out


def edicion_set(path, pieza, clave, valor):
    """Pone `clave` = valor en la entrada de `pieza` de `_edicion.json` SIN reformatear el resto. → texto previo."""
    txt = Path(path).read_text(encoding="utf-8")
    m = re.search(rf'^  "{re.escape(pieza)}"\s*:\s*', txt, re.M)
    if not m or txt[m.end()] != "{":
        raise KeyError(f"_edicion.json no tiene la entrada de la pieza «{pieza}»")
    i0 = m.end()
    i1 = _fin_valor(txt, i0)
    ks = _claves_obj(txt, i0, i1)
    nuevo = json.dumps(valor, ensure_ascii=False)
    if clave in ks:
        a, b = ks[clave]
        out = txt[:a] + nuevo + txt[b:]
    else:
        cuerpo = txt[i0:i1 - 1].rstrip()
        out = txt[:i0] + cuerpo + f',\n          "{clave}": {nuevo}' + txt[i1 - 1:]
    json.loads(out)
    Path(path).write_text(out, encoding="utf-8")
    return txt


# ── contexto ──────────────────────────────────────────────────────────────────────────────────────
class Ctx:
    def __init__(self, tanda, pieza):
        self.tanda = Path(tanda)
        self.pieza = pieza
        self.d = self.tanda / pieza
        self.edit = self.d / "edit"
        self.ed_path = self.tanda / "_edicion.json"
        self.logdir = self.tanda / "_logs" / f"{pieza}_cierre"
        try:
            self.T = str(self.tanda.resolve().relative_to(DL.resolve())).replace("\\", "/")
        except ValueError:
            self.T = None
        self.respaldo = {}
        self.intentos = {}
        self.estado_p = self.edit / "_autocorreccion_estado.json"
        if self.estado_p.exists():
            try:
                self.intentos = json.loads(self.estado_p.read_text(encoding="utf-8"))
            except Exception:
                self.intentos = {}

    def ed(self):
        try:
            return json.loads(self.ed_path.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def cfg(self):
        e = self.ed()
        return {**(e.get("_default") or {}), **(e.get(self.pieza) or {})}

    def job(self):
        p = self.edit / "job.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

    def pieza_nombre(self):
        return self.cfg().get("pieza") or self.pieza

    def entregable(self):
        try:
            import editar
            return editar.entregable(self.tanda, self.pieza, editar.Cfg(self.tanda))[0]
        except Exception:
            return None

    def guardar(self, *paths):
        for p in paths:
            p = Path(p)
            if p not in self.respaldo and p.exists():
                self.respaldo[p] = p.read_bytes()

    def revertir(self):
        for p, b in self.respaldo.items():
            p.write_bytes(b)
        self.respaldo = {}

    def soltar(self):
        self.respaldo = {}

    def intento(self, clave):
        """Nº de intento que SERÍA (los ya aplicados + 1). No cuenta hasta `anotar`: sólo gastan intento los arreglos que
        de verdad cambiaron algo; un «criterio» no lo gasta."""
        return self.intentos.get(clave, 0) + 1

    def anotar(self, clave):
        self.intentos[clave] = self.intentos.get(clave, 0) + 1
        try:
            self.estado_p.write_text(json.dumps(self.intentos, ensure_ascii=False, indent=1), encoding="utf-8")
        except Exception:
            pass

    def limpiar_estado(self):
        try:
            self.estado_p.unlink()
        except Exception:
            pass

    def log_de(self, label):
        for n in (label, label.replace("(", "_").replace(")", "")):
            p = self.logdir / f"{n}.log"
            if p.exists():
                return p.read_text(encoding="utf-8", errors="replace")
        return ""


class Res:
    """estado: 'arreglado' (cambió algo: hay que re-correr desde `desde`) · 'aceptado' (declarado con la medida, sin cambio de
    video) · 'criterio' (no se arregla solo)."""

    def __init__(self, label, estado, regla, medida, cambio="", desde=None, comando=None):
        self.label, self.estado, self.regla, self.medida = label, estado, regla, medida
        self.cambio, self.desde, self.comando = cambio, desde, comando
        self.resultado = ""
        self.clave = None            # si el arreglo se aplicó, la clave del intento que gasta (Ctx.anotar)

    def con(self, clave):
        self.clave = clave
        return self


def declarar(ctx, texto):
    """Agrega una frase a `_declaraciones` de la pieza (la lee `cierre_pieza.buscar_declarado`)."""
    previo = (json.loads(ctx.ed_path.read_text(encoding="utf-8")).get(ctx.pieza) or {}).get("_declaraciones") or ""
    if isinstance(previo, list):
        previo = " ".join(map(str, previo))
    if texto in previo:
        return                      # ya estaba (una vuelta posterior re-mide el mismo rojo)
    ctx.guardar(ctx.ed_path)
    edicion_set(ctx.ed_path, ctx.pieza, "_declaraciones", (previo + " " + texto).strip())


# ───────────────────────────────────────────────────────────── el cierre
def correr_cierre(ctx):
    rc, txt = run([py_steps(), EDIC / "scripts" / "verificar" / "cierre_pieza.py", ctx.tanda, ctx.pieza], timeout=3600)
    if rc == 2 and "no existe el entregable" in txt:
        # el rojo vino de qa_subs ANTES de fx: se arma el entregable (con --seguir) y se mide el cierre entero
        print("   (falta el entregable: se corre editar.py --desde qa_subs --hasta fx --seguir antes del cierre)")
        run([py_steps(), EDIC / "editar.py", ctx.tanda, ctx.pieza, "--desde", "qa_subs", "--hasta", "fx", "--seguir"], timeout=7200)
        rc, txt = run([py_steps(), EDIC / "scripts" / "verificar" / "cierre_pieza.py", ctx.tanda, ctx.pieza], timeout=3600)
    rojos = []
    for m in re.finditer(r"^\s+!!\s+(\S+)\s+ROJO\s+(.*)$", txt, re.M):
        rojos.append((m.group(1), m.group(2).strip()))
    return rc, txt, rojos


def correr_editar(ctx, desde, hasta="fx"):
    # --seguir: un gate en rojo DENTRO de la re-corrida no corta (el cierre lo mide después); el rc que importa es el del cierre
    cmd = [py_steps(), EDIC / "editar.py", ctx.tanda, ctx.pieza, "--desde", desde, "--hasta", hasta, "--seguir"]
    return run(cmd, timeout=7200)


# ───────────────────────────────────────────────────────────── plan de b-roll (cutaways)
class PlanB:
    """Envoltorio de `plan_broll`: edita el «texto» de los cutaways del plan, valida (0 rojos NUEVOS) y re-aplica."""

    def __init__(self, ctx):
        import plan_broll as PB
        import tramos_minipausa as TM
        self.PB, self.TM, self.ctx = PB, TM, ctx
        self.path = ctx.d / "_PLAN-BROLL.json"
        if not self.path.exists() or not ctx.T:
            raise FileNotFoundError("sin _PLAN-BROLL.json (la pieza no se armó con plan_broll)")
        self.plan = json.loads(self.path.read_text(encoding="utf-8"))
        self.W, self.Bs, self.tl = TM.bordes(ctx.T, ctx.pieza)
        self.spans = self._spans(self.plan)
        self.planos, self.prob0, *_ = PB.armar(ctx.T, ctx.pieza, self.plan)
        self.cod0 = Counter(c for c, _ in self.prob0)
        if len(self.planos) != len([c for c in self.plan.get("cutaways") or []]) or any(s is None for s in self.spans):
            raise ValueError("el plan no se resuelve entero contra el transcript (TEXTO) — no se edita")

    def _spans(self, plan):
        out, desde = [], 0
        for c in plan.get("cutaways") or []:
            r = self.PB._buscar(self.W, c.get("texto", ""), desde)
            out.append(r)
            if r:
                desde = r[1] + 1
        return out

    def borde(self, k):
        return next((b for b in self.Bs if b["i"] == k), None)

    def t_salida(self, k):
        bd = self.borde(k)
        if not bd:
            return None
        return self.PB.fr(max(min(self.W[k]["e"] + 0.04, bd["hi"]), bd["lo"]))

    def t_entrada(self, k):
        """entrada tras el borde que cae DESPUÉS de la palabra k (el clip arranca en la palabra k+1)."""
        bd = self.borde(k)
        if not bd or k + 1 >= len(self.W):
            return None
        return self.PB.fr(min(max(self.W[k + 1]["s"] - 0.08, bd["lo"]), bd["hi"]))

    def texto(self, i0, i1):
        return " ".join(w["text"] for w in self.W[i0:i1 + 1])

    def probar(self, cambios):
        """cambios = {n_cutaway(0-based): (i0, i1)} → (planos nuevos, plan nuevo) o (None, motivo)."""
        plan = json.loads(json.dumps(self.plan))
        for n, (i0, i1) in cambios.items():
            plan["cutaways"][n]["texto"] = self.texto(i0, i1)
        try:
            planos, prob, *_ = self.PB.armar(self.ctx.T, self.ctx.pieza, plan)
        except Exception as e:  # noqa: BLE001
            return None, f"plan_broll.armar falló ({type(e).__name__}: {e})"
        nuevos = Counter(c for c, _ in prob) - self.cod0
        if nuevos:
            return None, "rojos NUEVOS en plan_broll: " + ", ".join(f"{k}×{v}" for k, v in nuevos.items())
        return (planos, plan), ""

    def aplicar(self, plan):
        ctx = self.ctx
        ctx.guardar(self.path, ctx.edit / "split.json", ctx.d / "_FICHA.md", ctx.tanda / "_BROLL-USADOS.md")
        self.path.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
        rc, out = run([sys.executable, EDIC / "scripts" / "banco" / "plan_broll.py", ctx.T, ctx.pieza, "--aplicar"])
        if rc != 0:
            return False, out[-400:]
        return True, out[-300:]


# ───────────────────────────────────────────────────────────── 1. texto_vs_cara_final
RE_TVC = re.compile(r"!!\s+t=(?P<a>[\d.]+)-(?P<b>[\d.]+) s\s+(?P<tipo>TEXTO SOBRE CARA|TEXTO SOBRE TEXTO|SPLIT[^\[]*)\s*"
                    r"\[(?P<modo>[\w-]+)\]\s*(?P<resto>.*)")
RE_CARA = re.compile(r"(?P<et>.+?) «(?P<tx>.*?)» x(?P<bx0>[\d.]+)-(?P<bx1>[\d.]+) y(?P<by0>[\d.]+)-(?P<by1>[\d.]+)\s+vs "
                     r"(?P<nom>\w+) x(?P<fx0>[\d.]+)-(?P<fx1>[\d.]+) y(?P<fy0>[\d.]+)-(?P<fy1>[\d.]+) \(holgura (?P<hol>-?\d+)px\)")
MARGEN_DE = {"cara": 30, "cuello": 5, "cabeza": 5}


def mv_en(zonas, base, t):
    for a, b, m in zonas:
        if a <= t <= b:
            return m
    return base


def fusionar_zona(fijas, a, b, mv):
    """Quita de `fijas` lo que se superpone con [a,b] (parte las zonas que lo cruzan) y agrega la nueva."""
    quedan = []
    for fa, fb, fm in fijas:
        for x0, x1 in ((fa, min(fb, a)), (max(fa, b), fb)):
            if x1 - x0 > 0.05:
                quedan.append([round(x0, 3), round(x1, 3), fm])
    return sorted(quedan + [[round(a, 3), round(b, 3), mv]])


def arreglo_cutaway(ctx, a, b):
    """(a) del arreglo 1. → (Res parcial dict | None, motivo si no)."""
    try:
        P = PlanB(ctx)
    except Exception as e:  # noqa: BLE001
        return None, f"(a) no aplica: {e}"
    pl = sorted(P.planos, key=lambda p: p["t0"])
    prev = max([i for i, p in enumerate(P.planos) if p["t1"] <= a + 0.06], key=lambda i: P.planos[i]["t1"], default=None)
    sig = min([i for i, p in enumerate(P.planos) if p["t0"] >= b - 0.06], key=lambda i: P.planos[i]["t0"], default=None)
    if prev is None or sig is None:
        return None, "(a) no aplica: el tramo no queda ENTRE dos cutaways"
    hueco = P.planos[sig]["t0"] - P.planos[prev]["t1"]
    if hueco > HUECO_CORTO_S:
        return None, f"(a) no aplica: el hueco de a-roll entre cutaways es de {hueco:.1f} s (> {HUECO_CORTO_S:.0f} s, no es «corto»)"
    cands = []
    i0, i1 = P.spans[prev]
    lim = P.spans[sig][0] - 1
    for k in range(i1 + 1, lim + 1):                       # alargar el de ATRÁS hacia adelante
        t = P.t_salida(k)
        if t is None:
            continue
        dur = t - P.planos[prev]["t0"]
        if t >= b + 0.05 and dur <= _tope_clip(P.planos[prev]):
            cands.append((t - P.planos[prev]["t1"], dur > PREF_S, "salida", prev, (i0, k), t, dur))
            break
    j0, j1 = P.spans[sig]
    for k in range(j0 - 2, i1 - 1, -1):                    # alargar el de ADELANTE hacia atrás (borde tras la palabra k)
        t = P.t_entrada(k)
        if t is None:
            continue
        dur = P.planos[sig]["t1"] - t
        if t <= a - 0.05 and dur <= _tope_clip(P.planos[sig]):
            cands.append((P.planos[sig]["t0"] - t, dur > PREF_S, "entrada", sig, (k + 1, j1), t, dur))
            break
    if not cands:
        return None, "(a) no se puede: ningún borde (minipausa/oración/corte) deja el clip vecino ≤ 3,0 s y cubriendo el tramo"
    cands.sort(key=lambda c: (c[1], c[0]))                 # ≤ 2,5 s primero, después el menor alargue
    motivos = []
    for ext, largo, lado, n, span, t, dur in cands:
        res, motivo = P.probar({n: span})
        if res is None:
            motivos.append(f"{lado} {t:.2f}: {motivo}")
            continue
        planos, plan = res
        pn = planos[n]
        cubre = pn["t0"] <= a + 0.05 and pn["t1"] >= b - 0.05 or (lado == "salida" and pn["t1"] >= b - 0.05) \
            or (lado == "entrada" and pn["t0"] <= a + 0.05)
        if not cubre:
            motivos.append(f"{lado}: tras validar no cubre {a:.2f}-{b:.2f} ({pn['t0']:.2f}-{pn['t1']:.2f})")
            continue
        ok, o = P.aplicar(plan)
        if not ok:
            ctx.revertir()
            return None, f"(a) plan_broll --aplicar falló: {o}"
        return {"lado": lado, "t": t, "dur": dur, "ext": ext, "clip": Path(pn["clip"]).stem,
                "texto": P.texto(*span)}, ""
    return None, "(a) validación de plan_broll rechazó: " + " · ".join(motivos)


def zona_de_eventos(ctx, a, b):
    """`mv_zonas` se aplica por el INICIO de cada cartel del sub (subs.py: a ≤ t < b): la zona tiene que contener el inicio de
    TODOS los carteles que se ven en [a, b] y ninguno más (08-10: [38,3 ; 39,3] no tomó «Si no», que arranca en 38,27)."""
    ass = ctx.edit / "master.ass"
    ini = []
    if ass.exists():
        for ln in ass.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"Dialogue:\s*1,(\d+):(\d+):([\d.]+),(\d+):(\d+):([\d.]+),Sub,", ln)
            if m:
                s_ = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
                e_ = int(m.group(4)) * 3600 + int(m.group(5)) * 60 + float(m.group(6))
                ini.append((s_, e_))
    ini.sort()
    dentro = [s_ for s_, e_ in ini if s_ < b + 0.05 and e_ > a - 0.05]
    if not dentro:
        return max(0.0, a - 0.1), b + 0.1
    antes = [s_ for s_, _ in ini if s_ < dentro[0] - 1e-6]
    despues = [s_ for s_, _ in ini if s_ > dentro[-1] + 1e-6]
    z0 = max(dentro[0] - 0.05, (antes[-1] + 0.01) if antes else 0.0)
    z1 = min(dentro[-1] + 0.05, (despues[0] - 0.01) if despues else dentro[-1] + 0.05)
    return round(z0, 3), round(max(z1, dentro[-1] + 0.01), 3)


def h_texto_vs_cara(ctx, rojo_txt):
    log = ctx.log_de("texto_vs_cara_final") or rojo_txt
    grupos, otros = {}, []
    for ln in log.splitlines():
        m = RE_TVC.search(ln)
        if not m:
            continue
        a, b = float(m.group("a")), float(m.group("b"))
        if m.group("tipo") != "TEXTO SOBRE CARA":
            otros.append((m.group("tipo"), a, b, ln.strip()))
            continue
        c = RE_CARA.search(m.group("resto"))
        if not c:
            otros.append(("TEXTO SOBRE CARA (no leí la línea)", a, b, ln.strip()))
            continue
        grupos.setdefault((a, b), []).append((m.group("modo"), c.groupdict()))
    res = []
    for tipo, a, b, ln in otros:
        res.append(Res("texto_vs_cara_final", "criterio", "no es «sub sobre cara»",
                       f"{tipo} {a:.1f}-{b:.1f} s: {ln[:160]}"))
    cfg = ctx.cfg()
    job = ctx.job()
    base = int(job.get("mv") or cfg.get("mv") or 470)
    fijas = [[float(x[0]), float(x[1]), int(x[2])] for x in (ctx.ed().get(ctx.pieza) or {}).get("mv_zonas") or []]
    for (a, b), lst in sorted(grupos.items()):
        modos = {m for m, _ in lst}
        if modos & {"split"}:
            res.append(Res("texto_vs_cara_final", "criterio", "sub en split", f"{a:.1f}-{b:.1f} s modo split: el sub va EN LA COSTURA por diseño"))
            continue
        no_sub = [d["et"] for _, d in lst if not d["et"].lower().startswith("subt")]
        if no_sub:
            res.append(Res("texto_vs_cara_final", "criterio", "no es el subtítulo",
                           f"{a:.1f}-{b:.1f} s: choca «{no_sub[0]}» (cartel/preset/rótulo): decisión de edición, no del sub"))
            continue
        clave = f"tvc:{round(a, 1)}"
        n = ctx.intento(clave)
        if n > 2:
            res.append(Res("texto_vs_cara_final", "criterio", "2 intentos", f"{a:.1f}-{b:.1f} s: ya se probaron 2 arreglos y el gate sigue rojo"))
            continue
        # (a) el cutaway vecino (sólo en el 1.er intento: cambia el b-roll, se prueba una vez)
        if n == 1:
            ra, motivo_a = arreglo_cutaway(ctx, a, b)
            if ra:
                res.append(Res("texto_vs_cara_final", "arreglado", "1a: alargar el cutaway vecino",
                               f"sub sobre la cara en {a:.1f}-{b:.1f} s; hueco de a-roll corto entre cutaways; "
                               f"{ra['lado']} movida {ra['ext']:.2f} s → clip «{ra['clip']}» {ra['dur']:.2f} s "
                               f"({'≤ 2,5' if ra['dur'] <= PREF_S else '≤ 3,0'}), borde en minipausa/oración/corte",
                               f"_PLAN-BROLL.json texto → «{ra['texto']}» + plan_broll --aplicar", desde="build").con(clave))
                continue
        else:
            motivo_a = "(a) ya se probó en el intento 1"
        # (b) mv_zonas: el MÍNIMO movimiento que libera la cara/cuello/cabeza. Modelo del sub: caja = [pos−H, pos] con
        # pos = 1920 − mv (anclaje \an2 de subs.py) y H = max(alto medido por el gate, 1,1 × el cuerpo de letra).
        mid = (a + b) / 2
        todas = fijas + [[float(x[0]), float(x[1]), int(x[2])] for x in (job.get("mv_zonas") or [])]
        mv_cur = mv_en(todas, base, mid)
        seg = SAFETY_PX[min(n, 2) - 1]
        fs = float(job.get("sub") or cfg.get("sub") or 134)
        H = max(max(float(d["by1"]) - float(d["by0"]) for _, d in lst), 1.1 * fs)
        det, cotas_abajo, cotas_arriba = [], [], []
        for _, d in lst:
            mg = MARGEN_DE.get(d["nom"], 30)
            fy0, fy1 = float(d["fy0"]), float(d["fy1"])
            cotas_abajo.append(1920 - H - fy1 - mg - seg)         # mv máximo para que el tope del sub quede bajo la cara
            cotas_arriba.append(1920 - fy0 + mg + seg)            # mv mínimo para que la base del sub quede sobre la cara
            det.append(f"{d['nom']} y{fy0:.0f}-{fy1:.0f} vs sub y{float(d['by0']):.0f}-{float(d['by1']):.0f} "
                       f"(holgura {d['hol']} px, margen {mg})")
        opciones = []
        mv_ab = int(min(cotas_abajo))
        if mv_ab < mv_cur:
            opciones.append(("abajo", mv_cur - mv_ab, mv_ab))
        mv_ar = int(max(cotas_arriba)) + 1
        if mv_ar > mv_cur and (1920 - mv_ar - H) >= 0:                    # el tope del sub sigue dentro del cuadro (T1 22-10: zona segura FUERA; era >= 230)
            opciones.append(("arriba", mv_ar - mv_cur, mv_ar))
        opciones.sort(key=lambda o: o[1])
        vecinos = [mv_en(fijas, base, a - 0.5), mv_en(fijas, base, b + 0.5)]
        elegido = next((o for o in opciones if o[2] >= 300 and all(abs(o[2] - v) <= ZONA_MAX_PX for v in vecinos)), None)
        if not elegido:
            res.append(Res("texto_vs_cara_final", "criterio", "1b: mv_zonas",
                           f"{a:.1f}-{b:.1f} s: liberar la cara pide mv {[o[2] for o in opciones] or '—'} (desde {mv_cur}); las zonas "
                           f"vecinas están en mv {vecinos} (tope {ZONA_MAX_PX} px de diferencia), mv ≥ 300 o fuera de la zona segura. "
                           f"{motivo_a}. " + " · ".join(det)))
            continue
        lado, px, mv_new = elegido
        z0, z1 = zona_de_eventos(ctx, a, b)
        ctx.guardar(ctx.ed_path)
        nuevas = fusionar_zona(fijas, z0, z1, mv_new)
        edicion_set(ctx.ed_path, ctx.pieza, "mv_zonas", nuevas)
        fijas = [[float(x[0]), float(x[1]), int(x[2])] for x in nuevas]
        res.append(Res("texto_vs_cara_final", "arreglado", "1b: mv_zonas",
                       f"sub sobre la cara en {a:.1f}-{b:.1f} s ({'; '.join(det)}); {motivo_a}; mínimo = {px:.0f} px {lado} "
                       f"(caja del sub H={H:.0f} px, incluye {seg} px de seguridad, intento {n}); vecinos mv {vecinos} → diferencia "
                       f"{max(abs(mv_new - v) for v in vecinos)} px ≤ {ZONA_MAX_PX}",
                       f"_edicion.json[{ctx.pieza}].mv_zonas += [{z0:.2f}, {z1:.2f}, {mv_new}] (mv {mv_cur} → {mv_new})",
                       desde="subs").con(clave))
    if not res:
        res.append(Res("texto_vs_cara_final", "criterio", "sin líneas legibles", rojo_txt[:200]))
    return res


# ───────────────────────────────────────────────────────────── 2. contraste
def h_contraste(ctx, rojo_txt):
    log = ctx.log_de("qa_contraste_render") or rojo_txt
    sin_medir = "SIN MEDIR" in log or "sin texto medible" in log
    ed = (ctx.ed().get(ctx.pieza) or {})
    job = ctx.job()
    cur = ed.get("silueta_fuerza", job.get("silueta_fuerza"))
    try:
        cur_f = float(cur) if cur is not None else None
    except (TypeError, ValueError):
        cur_f = None
    if cur_f is not None and 1.0 < cur_f <= 2.0:
        cur_f = 1.0          # bug 08-10: un valor entre 1 y 2 se toma como 1,0 (editar.silueta_normal)
    elif cur_f is not None and cur_f > 2.0:
        cur_f = cur_f / 100.0
    t = re.search(r"t=\s*([\d.]+) s", log)
    t = float(t.group(1)) if t else None
    pide = re.findall(r'"silueta_fuerza":\s*([\d.]+)', log)
    n = ctx.intento("contraste")
    if (cur_f is None or cur_f < 1.0 - 1e-6) and n <= 2:
        ctx.guardar(ctx.ed_path)
        edicion_set(ctx.ed_path, ctx.pieza, "silueta_fuerza", 1.0)
        return [Res("qa_contraste_render", "arreglado", "2a: silueta_fuerza 1,0",
                    f"silueta_fuerza = {cur_f if cur_f is not None else 'ausente'} (<1,0: el sombreado negro tiene que VERSE, "
                    f"FOUNDER ≥ 1,0); el gate " + ("no pudo medir" if sin_medir else f"pide {pide[-1] if pide else 'más sombra'}"),
                    f"_edicion.json[{ctx.pieza}].silueta_fuerza = 1.0 (el build/subs lo copia al job)", desde="subs").con("contraste")]
    # (b) ya está en 1,0 o sigue rojo: ¿qué hay debajo?
    debajo = "persona sola (a-roll)"
    sp = ctx.edit / "split.json"
    if t is not None and sp.exists():
        try:
            for p in json.loads(sp.read_text(encoding="utf-8")).get("planos") or []:
                if p["t0"] - 0.05 <= t <= p["t1"] + 0.05:
                    debajo = f"b-roll «{Path(p['clip']).stem}» ({p['t0']:.2f}-{p['t1']:.2f})"
                    break
        except Exception:
            pass
    if debajo.startswith("b-roll"):
        return [Res("qa_contraste_render", "criterio", "2b: pide b-roll más oscuro",
                    f"silueta_fuerza ya {cur_f} y el gate sigue rojo en t={t} s; debajo del texto: {debajo} → cambiar ese clip por "
                    f"uno más oscuro es elegir b-roll por contenido (criterio). Nunca se declara.")]
    return [Res("qa_contraste_render", "criterio", "2b: persona sola",
                f"silueta_fuerza ya {cur_f} y sigue rojo en t={t} s con {debajo}: criterio (no se declara).")]


# ───────────────────────────────────────────────────────────── 3. cuadro_intruso
def h_cuadro_intruso(ctx, rojo_txt):
    log = ctx.log_de("cuadro_intruso") or rojo_txt
    marcas = [float(x) for x in re.findall(r"CUADRO INTRUSO t=([\d.]+)s", log)]
    if not marcas:
        return [Res("cuadro_intruso", "criterio", "sin marcas legibles", rojo_txt[:200])]
    luces, tipo = [], ""
    try:
        import bordes_broll as BB
        fr_luces, fr_ap = BB.luces_fx(ctx.tanda, ctx.pieza, ctx.edit)
        luces = [f / 30.0 for f in fr_luces]
        if fr_ap:                                   # `apertura` = nº de cuadros de la luz de apertura (arranca en 0 s)
            luces.append(0.0)
        tipo = f"{len(fr_luces)} luces del fx + apertura {fr_ap / 30:.2f} s" if fr_ap else f"{len(fr_luces)} luces del fx"
    except Exception as e:  # noqa: BLE001
        return [Res("cuadro_intruso", "criterio", "sin luces del fx", f"no pude planear las luces ({type(e).__name__}: {e}); marcas {marcas}")]
    fuera = [t for t in marcas if not any(l - 0.30 <= t <= l + 0.80 for l in luces)]
    if fuera:
        return [Res("cuadro_intruso", "criterio", "3: costura de tomas / fuera de luz",
                    f"marcas {marcas}; {fuera} NO caen en una luz del fx ({tipo}) → es el «corte bug» de imagen (último/primer cuadro "
                    f"del crudo ya del plano siguiente, o un salto): recortar ese cuadro o taparlo con b-roll. NO se declara.")]
    sl = [ctx.edit / "final_txt.mp4", ctx.edit / "final.mp4"]
    sl = next((p for p in sl if p.exists()), None)
    if sl is None:
        return [Res("cuadro_intruso", "criterio", "3: sin versión sin luces", f"marcas {marcas} caen en luz pero no existe edit/final.mp4 para medir 0")]
    rc, out = run([sys.executable, EDIC / "scripts" / "verificar" / "cuadro_intruso.py", sl])
    sin = [float(x) for x in re.findall(r"CUADRO INTRUSO t=([\d.]+)s", out)]
    persisten = [t for t in marcas if any(abs(t - s) <= 0.10 for s in sin)]
    if persisten:
        return [Res("cuadro_intruso", "criterio", "3: persiste sin luces",
                    f"marcas {marcas} caen en luz ({tipo}) PERO {sl.name} (sin luces) también las da en {persisten}: es un defecto de imagen real. NO se declara.")]
    medida = (f"marcas {[f'{t:.3f}' for t in marcas]} s dentro de luz del fx ({tipo}); {sl.name} (sin luces) = 0 intrusos en esos instantes "
              f"(medido por autocorregir {time.strftime('%d-%m %H:%M')})")
    declarar(ctx, f"{ctx.pieza} cuadro_intruso aceptado: {medida}.")
    return [Res("cuadro_intruso", "aceptado", "3: luz del fx + 0 sin luces", medida,
                f"_edicion.json[{ctx.pieza}]._declaraciones += «cuadro_intruso aceptado …»")]


# ───────────────────────────────────────────────────────────── 4. tramos_minipausa
RE_TM = re.compile(r"!!\s+(?P<k>\w+)\s+«(?P<n>[^»]*)»\s+\[(?P<m>[\w-]+)\]\s+(?P<v>sale|entra)\s+en\s+(?P<t>[\d.]+) s EN PLENA VOZ"
                   r"(?: \(borde más cercano a (?P<d>\d+) ms\))?")


def h_tramos_minipausa(ctx, texto):
    viol = [m.groupdict() for m in RE_TM.finditer(texto)]
    otros = [l.strip() for l in texto.splitlines() if "EN PLENA VOZ" in l and not RE_TM.search(l)]
    res = [Res("tramos_minipausa", "criterio", "no es un cutaway", l[:200]) for l in otros]
    if not viol:
        return res
    try:
        P = PlanB(ctx)
    except Exception as e:  # noqa: BLE001
        return res + [Res("tramos_minipausa", "criterio", "sin plan_broll", f"{len(viol)} borde(s) en plena voz y {e}")]
    hechos = set()
    for v in viol:
        t = float(v["t"])
        if v["k"] != "broll":
            res.append(Res("tramos_minipausa", "criterio", f"recurso {v['k']}", f"{v['n']} {v['v']} en {t:.2f} s en plena voz"))
            continue
        if round(t, 1) in hechos:
            continue
        hechos.add(round(t, 1))
        # el plano y su vecino pegado
        idx = [i for i, p in enumerate(P.planos) if abs(p["t1"] - t) <= 0.06 or abs(p["t0"] - t) <= 0.06]
        if not idx:
            res.append(Res("tramos_minipausa", "criterio", "plano no ubicado", f"{v['n']} {v['v']} {t:.2f}"))
            continue
        izq = next((i for i in idx if abs(P.planos[i]["t1"] - t) <= 0.06), None)
        der = next((i for i in idx if abs(P.planos[i]["t0"] - t) <= 0.06), None)
        # ventana en la que el borde podría estar
        if izq is not None and der is not None:
            a0, b1 = P.planos[izq]["t0"], P.planos[der]["t1"]
            lo, hi = a0 + PISO_S, b1 - PISO_S
            lo, hi = max(lo, b1 - TOPE_S), min(hi, a0 + TOPE_S)
            nombre = f"{Path(P.planos[izq]['clip']).stem[:24]}→{Path(P.planos[der]['clip']).stem[:24]}"
        elif izq is not None:
            a0 = P.planos[izq]["t0"]
            lo, hi = a0 + PISO_S, a0 + TOPE_S
            b1 = None
            nombre = Path(P.planos[izq]["clip"]).stem[:30]
        else:
            b1 = P.planos[der]["t1"]
            lo, hi = b1 - TOPE_S, b1 - PISO_S
            a0 = None
            nombre = Path(P.planos[der]["clip"]).stem[:30]
        usables = []
        for bd in P.Bs:
            k = bd["i"]
            tt = P.t_salida(k) if izq is not None else P.t_entrada(k)
            if tt is not None and lo - 1e-6 <= tt <= hi + 1e-6 and abs(tt - t) > 0.05:
                usables.append((abs(tt - t), tt, k, bd["tipo"]))
        usables.sort()
        ventana = f"ventana donde un clip de ≤{TOPE_S:.0f} s (≥{PISO_S}) puede cambiar: {lo:.2f}-{hi:.2f} s"
        if not usables:
            medida = (f"borde en {t:.2f} s ({nombre}) sin minipausa/oración/corte en la {ventana}"
                      + (f" (los dos clips suman {b1 - a0:.2f} s > {TOPE_S:.0f} s: lo FUERZA el tope)" if a0 is not None and b1 is not None else
                         " (la frase que lo contiene no tiene ninguna minipausa utilizable ahí)")
                      + f"; borde más cercano de minipausa a {v.get('d') or '?'} ms")
            if a0 is not None and b1 is not None and b1 - a0 <= TOPE_S:
                res.append(Res("tramos_minipausa", "criterio", "4: un solo clip alcanzaría",
                               f"{medida}: los dos clips juntos ({b1 - a0:.2f} s) caben en uno → fusionarlos es decisión de b-roll"))
                continue
            declarar(ctx, f"{ctx.pieza} tramos_minipausa aceptado: {medida} (el tope de 3 s le gana a la minipausa, Leandro 08-10; medido por autocorregir).")
            res.append(Res("tramos_minipausa", "aceptado", "4: forzado por el tope de 3 s", medida,
                           f"_edicion.json[{ctx.pieza}]._declaraciones += «tramos_minipausa aceptado …»"))
            continue
        _, tt, k, tipo = usables[0]
        # mover: texto del cutaway izquierdo termina en la palabra k, el derecho empieza en k+1
        cam = {}
        if izq is not None and der is not None:
            cam[izq] = (P.spans[izq][0], k)
            cam[der] = (k + 1, P.spans[der][1])
        elif izq is not None:
            cam[izq] = (P.spans[izq][0], k)
        else:
            cam[der] = (k + 1, P.spans[der][1])
        bad = [n for n, (i0, i1) in cam.items() if i1 < i0]
        if bad:
            res.append(Res("tramos_minipausa", "criterio", "4: no se puede mover", f"borde {t:.2f}: el borde usable {tt:.2f} deja un cutaway sin palabras"))
            continue
        ok_, motivo = P.probar(cam)
        if ok_ is None:
            res.append(Res("tramos_minipausa", "criterio", "4: plan_broll rechaza el movimiento",
                           f"borde {t:.2f} → {tt:.2f} ({tipo}): {motivo}"))
            continue
        planos, plan = ok_
        okk, o = P.aplicar(plan)
        if not okk:
            ctx.revertir()
            res.append(Res("tramos_minipausa", "criterio", "4: --aplicar falló", o))
            continue
        res.append(Res("tramos_minipausa", "arreglado", "4: mover el borde a una minipausa",
                       f"borde {t:.2f} s ({nombre}) EN PLENA VOZ y existe {tipo} en {tt:.2f} s dentro de la {ventana}",
                       f"_PLAN-BROLL.json texto → borde tras «{P.W[k]['text']}» ({tt:.2f} s) + plan_broll --aplicar", desde="build"))
        P = PlanB(ctx)       # re-leer: el plan cambió
    return res


def correr_tramos(ctx):
    cfg = ctx.edit
    if not ((cfg / "timeline.json").exists() and ((cfg / "split.json").exists() or (cfg / "compose.json").exists())) or not ctx.T:
        return None
    rc, out = run([sys.executable, EDIC / "scripts" / "verificar" / "tramos_minipausa.py", ctx.tanda, ctx.pieza])
    if rc != 1:
        return None
    decl = (ctx.ed().get(ctx.pieza) or {}).get("_declaraciones") or ""
    decl = " ".join(map(str, decl)) if isinstance(decl, list) else decl
    quedan = []
    for ln in out.splitlines():
        m = RE_TM.search(ln)
        if m and f"tramos_minipausa aceptado: borde en {float(m.group('t')):.2f} s" in decl:
            continue                # ya declarado con su medida (autocorregir): no vuelve a contar como rojo
        if "EN PLENA VOZ" in ln:
            quedan.append(ln)
    return "\n".join(quedan) if quedan else None


# ───────────────────────────────────────────────────────────── transcripts / audio / segundo oído
def transcript_files(ctx):
    return sorted((ctx.edit / "transcripts").glob("*.json"))


def cargar_tl(ctx):
    return json.loads((ctx.edit / "timeline.json").read_text(encoding="utf-8"))


def desfase_take(tl_words, tr_words):
    """mediana de (tiempo de salida − tiempo del clip) para las palabras con el mismo texto."""
    d = []
    cuenta = Counter(norm(w["text"])[0] if norm(w["text"]) else "" for w in tr_words)
    for tw in tl_words:
        k = (norm(tw["text"]) or [""])[0]
        if not k or cuenta.get(k, 0) != 1:
            continue
        for w in tr_words:
            if (norm(w["text"]) or [""])[0] == k:
                d.append(tw["s"] - w["start"])
    if not d:
        return None
    d.sort()
    return d[len(d) // 2]


def ubicar_palabra(ctx, t, texto_norm, tol=1.5):
    """Palabra del timeline (tiempo de salida) más cercana a t con ese texto → (índice en tl['words'], take, archivo, índice en
    transcript, desfase)."""
    tl = cargar_tl(ctx)
    best = None
    for i, w in enumerate(tl["words"]):
        if (norm(w["text"]) or [""])[0] == texto_norm and abs(w["s"] - t) <= tol:
            if best is None or abs(w["s"] - t) < abs(tl["words"][best]["s"] - t):
                best = i
    if best is None:
        return None
    w = tl["words"][best]
    take = tl["takes"][w["take"]]
    f = ctx.edit / "transcripts" / f"{take['m']}.json"
    if not f.exists():
        return None
    tr = json.loads(f.read_text(encoding="utf-8"))
    ws = tr["words"]
    tw_take = [x for x in tl["words"] if x["take"] == w["take"]]
    off = desfase_take(tw_take, ws)
    if off is None:
        return None
    cand = [(abs(x["start"] + off - w["s"]), j) for j, x in enumerate(ws) if (norm(x["text"]) or [""])[0] == texto_norm]
    if not cand:
        return None
    j = min(cand)[1]
    return best, w["take"], f, j, off, tl, tr


def envolvente_clip(ctx, take_m):
    import pausas_audio as PA
    clip = ctx.d / f"{take_m}.mp4"
    return PA.envolvente(clip)


def oir_turbo(wav, ini, fin):
    """Segundo oído: whisper-large-v3-turbo sobre [ini, fin] de `wav`. → texto o None. Corre en un proceso aparte con el turno
    de la GPU (gpu_lock) para no cargar dos modelos a la vez."""
    rc, out = run([py_steps(), Path(__file__), "--_oir", wav, f"{ini:.3f}", f"{fin:.3f}"], timeout=900)
    m = re.search(r"^OIR:(.*)$", out, re.M)
    return m.group(1).strip() if m else None


def _oir_child(wav, ini, fin):
    import subprocess as sp
    import numpy as np
    from scripts.comun.gpu_lock import gpu
    raw = sp.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, ini):.3f}", "-t", f"{fin - max(0.0, ini):.3f}", "-i", str(wav),
                  "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    with gpu("autocorregir segundo oído (turbo)"):
        import torch
        from transformers import pipeline
        dev = "cuda:0" if torch.cuda.is_available() else "cpu"
        m = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo",
                     torch_dtype=torch.float16 if dev != "cpu" else torch.float32, device=dev)
        r = m({"raw": a, "sampling_rate": 16000}, generate_kwargs={"language": "spanish", "task": "transcribe"})
        print("OIR:" + (r.get("text") or "").strip())


def veredicto_sustitucion(ctx, sw, gw, t, largo_s=None):
    """→ (clase, medida): 'homofono' | 'real' | 'sin_oido' | 'lejana'."""
    s_ = sim_fonetica(sw, gw)
    # (sim < UMBRAL_FON no descarta sola: Whisper medium a veces pierde un pedazo — «sin igual» → «igual» por «sublingual» —;
    # el segundo oído decide: si turbo oye el guión es error de medium; si no, y la fonética es lejana → palabras distintas)
    wav = ctx.edit / "spine_fv4.wav"
    if not wav.exists():
        wav = ctx.edit / "spine.wav"
    if not wav.exists():
        return "sin_oido", f"similitud {s_:.2f} pero no hay voz aislada para el segundo oído"
    dur = largo_s or max(0.8, 0.12 * len(sw))
    texto = oir_turbo(wav, max(0.0, t - 0.8), t + dur + 0.6)       # la palabra puede arrancar antes del instante que dice el gate
    if texto is None:
        return "sin_oido", f"similitud {s_:.2f}; el segundo oído (turbo) no corrió"
    toks = norm(texto)
    j = " ".join(toks)
    # se compara contra cada tramo de 1-3 palabras oídas («sin lingual» ≈ «sublingual»)
    grams = [" ".join(toks[i:i + n]) for n in (1, 2, 3) for i in range(0, max(0, len(toks) - n + 1))]
    g_hit = max([sim_fonetica(x, gw) for x in grams] + [0.0])
    s_hit = max([sim_fonetica(x, sw) for x in grams] + [0.0])
    exacto_g = any(x == " ".join(norm(gw)) for x in toks) or " ".join(norm(gw)) in j
    exacto_s = " ".join(norm(sw)) in j
    medida = f"similitud fonética {s_:.2f}; turbo oye «{texto.strip()}» (parecido al guión {g_hit:.2f}, a lo de medium {s_hit:.2f})"
    if exacto_g or g_hit >= 0.80 and g_hit >= s_hit:
        return "homofono", medida + " → turbo oye el guión: error de Whisper medium"
    if exacto_s or s_hit >= 0.90 and s_hit > g_hit:
        return "real", medida + " → los dos modelos oyen lo mismo y difiere del guión: habla real"
    if s_ < UMBRAL_FON:
        return "lejana", medida + f" → turbo no oye el guión y la fonética es lejana (< {UMBRAL_FON}): palabras distintas"
    return "homofono", medida + " → los dos modelos DISCREPAN entre sí: casi-homófono, gana el guión"


# ───────────────────────────────────────────────────────────── 5 y 6. subs_vs_guion
RE_SVG = re.compile(r"!!\s+(?P<t>[\d.]+)s\s+\[(?P<bl>[^\]]*)\]\s+(?P<tipo>\S+)\s+sub «(?P<sw>.*?)»\s+·\s+guión «(?P<gw>.*?)»")


def corregir_palabra_transcript(ctx, t, sw, gw):
    """Reemplaza en transcripts/0N.json y timeline.json las palabras `sw` (1-3) por `gw` (1-3) cerca de t. → (ok, detalle)."""
    sws, gws = sw.split(), gw.split()
    if not sws or not gws or len(sws) > 3 or len(gws) > 3:
        return False, "frase de más de 3 palabras: no es una palabra"
    u = ubicar_palabra(ctx, t, (norm(sws[0]) or [""])[0], tol=1.2)
    if u is None:
        return False, f"no encontré «{sws[0]}» cerca de {t:.2f} s en timeline/transcripts"
    i, take, f, j, off, tl, tr = u
    ws = tl["words"]
    if [(norm(ws[i + k]["text"]) or [""])[0] for k in range(len(sws)) if i + k < len(ws)] != [(norm(x) or [""])[0] for x in sws]:
        return False, "las palabras del timeline no coinciden con el sub"
    trw = tr["words"]
    s0, e0 = ws[i]["s"], ws[i + len(sws) - 1]["e"]
    ctx.guardar(ctx.edit / "timeline.json", f)
    # repartir [s0, e0] entre las palabras del guión por largo en letras
    pesos = [max(1, len(x)) for x in gws]
    tot, acu, nuevas = float(sum(pesos)), s0, []
    for x, p in zip(gws, pesos):
        fin = acu + (e0 - s0) * p / tot
        nuevas.append({"take": take, "text": x, "s": round(acu, 3), "e": round(fin, 3)})
        acu = fin
    ws[i:i + len(sws)] = nuevas
    cl = []
    for nw in nuevas:
        d = {"type": "word", "text": nw["text"], "start": round(nw["s"] - off, 3), "end": round(nw["e"] - off, 3), "speaker_id": None}
        cl.append(d)
    trw[j:j + len(sws)] = cl
    (ctx.edit / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    f.write_text(json.dumps(tr, ensure_ascii=False, indent=1), encoding="utf-8")
    return True, f"transcripts/{f.name} y timeline.json: «{sw}» → «{gw}» ({s0:.2f}-{e0:.2f} s)"


def partir_palabra_cero(ctx, t, gw):
    """5. La palabra de 0 s (z) y su vecina larga (n): partir el tramo en el valle de energía. → (ok, detalle)."""
    import numpy as np
    tl = cargar_tl(ctx)
    ws = tl["words"]
    objetivo = (norm(gw) or [""])[0]
    cand = [i for i, w in enumerate(ws) if abs(w["s"] - t) <= 2.0 and (w["e"] - w["s"]) <= 0.021]
    cand.sort(key=lambda i: (0 if (norm(ws[i]["text"]) or [""])[0] == objetivo else 1, abs(ws[i]["s"] - t)))
    for iz in cand:
        z = ws[iz]
        for vec in (iz + 1, iz - 1):                      # la vecina larga
            if not (0 <= vec < len(ws)) or ws[vec]["take"] != z["take"]:
                continue
            n = ws[vec]
            if n["e"] - n["s"] < 0.30:
                continue
            take = tl["takes"][z["take"]]
            f = ctx.edit / "transcripts" / f"{take['m']}.json"
            tr = json.loads(f.read_text(encoding="utf-8"))
            off = desfase_take([x for x in ws if x["take"] == z["take"]], tr["words"])
            if off is None:
                continue
            a, b = min(z["s"], n["s"]), max(z["e"], n["e"])          # tramo en tiempo de salida
            db = envolvente_clip(ctx, take["m"])
            ca, cb = int((a - off) / 0.01), int((b - off) / 0.01)
            tramo = db[ca:cb + 1]
            if len(tramo) < 12:
                continue
            k = np.ones(3) / 3
            lis = np.convolve(tramo, k, mode="same")
            lo, hi = 6, len(lis) - 6                                      # ≥ 60 ms por lado
            if hi <= lo:
                continue
            m_ix = lo + int(np.argmin(lis[lo:hi]))
            pico_i, pico_d = lis[:m_ix].max(), lis[m_ix:].max()
            prof = min(pico_i, pico_d) - lis[m_ix]
            corte = round(a + m_ix * 0.01, 3)
            if prof < VALLE_DB:
                return False, (f"hay una palabra de 0 s «{z['text']}» junto a «{n['text']}» ({a:.2f}-{b:.2f} s) pero la energía no "
                               f"tiene un valle claro entre ellas (profundidad {prof:.1f} dB < {VALLE_DB}): no se parte")
            ctx.guardar(ctx.edit / "timeline.json", f)
            primero = z if z["s"] <= n["s"] else n
            segundo = n if primero is z else z
            viejo = {id(primero): primero["s"], id(segundo): segundo["s"]}      # dónde estaban (tiempo de salida)
            primero["s"], primero["e"] = round(a, 3), corte
            segundo["s"], segundo["e"] = corte, round(b, 3)
            for w_ in (primero, segundo):                                        # mismo cambio en el transcript del clip
                tx = (norm(w_["text"]) or [""])[0]
                mejores = [x for x in tr["words"] if (norm(x["text"]) or [""])[0] == tx]
                if mejores:
                    x = min(mejores, key=lambda y: abs(y["start"] + off - viejo[id(w_)]))
                    x["start"], x["end"] = round(w_["s"] - off, 3), round(w_["e"] - off, 3)
            (ctx.edit / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
            f.write_text(json.dumps(tr, ensure_ascii=False, indent=1), encoding="utf-8")
            return True, (f"«{primero['text']}» {a:.2f}-{corte:.2f} / «{segundo['text']}» {corte:.2f}-{b:.2f}: valle de energía de "
                          f"{prof:.1f} dB en {corte:.2f} s (transcripts/{f.name} + timeline.json)")
    return False, "no hay una palabra de 0 s con una vecina larga (≥ 0,30 s) cerca de ese instante"


def h_subs_vs_guion(ctx, rojo_txt, rojos_cierre):
    log = ctx.log_de("subs_vs_guion") or rojo_txt
    filas = [m.groupdict() for m in RE_SVG.finditer(log)]
    coh_rojo = any(l == "coherencia" for l, _ in rojos_cierre)
    res = []
    for f in filas:
        t, tipo, sw, gw = float(f["t"]), f["tipo"], f["sw"], f["gw"]
        if tipo == "FALTA":
            clave = f"cero:{round(t, 1)}"
            if ctx.intento(clave) > 2:
                res.append(Res("subs_vs_guion", "criterio", "2 intentos", f"FALTA «{gw}» {t:.2f} s: ya se probó"))
                continue
            if coh_rojo:
                res.append(Res("subs_vs_guion", "criterio", "5: la coherencia también la echa en falta",
                               f"FALTA «{gw}» en {t:.2f} s y coherencia en rojo: el audio puede no traer la palabra → no se parte nada"))
                continue
            ok, det = partir_palabra_cero(ctx, t, gw)
            if ok:
                res.append(Res("subs_vs_guion", "arreglado", "5: palabra de 0 s",
                               f"FALTA «{gw}» ({t:.2f} s) con la coherencia en verde (el audio la trae); {det}",
                               "transcripts + timeline partidos en el valle de energía", desde="subs").con(clave))
            else:
                res.append(Res("subs_vs_guion", "criterio", "5: no se pudo partir", f"FALTA «{gw}» {t:.2f} s: {det}"))
        elif tipo == "SUSTITUCIÓN":
            clave = f"sust:{round(t, 1)}"
            if ctx.intento(clave) > 2:
                res.append(Res("subs_vs_guion", "criterio", "2 intentos", f"SUSTITUCIÓN {t:.2f} s: ya se probó"))
                continue
            clase, med = veredicto_sustitucion(ctx, sw, gw, t)
            if clase == "homofono":
                ok, det = corregir_palabra_transcript(ctx, t, sw, gw)
                if ok:
                    res.append(Res("subs_vs_guion", "arreglado", "6: casi-homófono → gana el guión",
                                   f"sub «{sw}» · guión «{gw}» ({t:.2f} s): {med}", det, desde="subs").con(clave))
                else:
                    res.append(Res("subs_vs_guion", "criterio", "6: no pude corregir la palabra", f"«{sw}»→«{gw}» {t:.2f} s: {det}"))
            elif clase == "real":
                res.append(Res("subs_vs_guion", "criterio", "6: habla real — proponer corrección de GUIÓN",
                               f"sub «{sw}» · guión «{gw}» ({t:.2f} s): {med}. NO se toca el guión: proponerle a Leandro decir «{sw}» "
                               f"(o declarar en edit/subs_declarado.json)."))
            elif clase == "lejana":
                res.append(Res("subs_vs_guion", "criterio", "6: no es casi-homófono",
                               f"sub «{sw}» · guión «{gw}» ({t:.2f} s): {med}. Habla distinta → proponer corrección de guión."))
            else:
                res.append(Res("subs_vs_guion", "criterio", "6: sin segundo oído", f"«{sw}»/«{gw}» {t:.2f} s: {med}"))
        else:
            res.append(Res("subs_vs_guion", "criterio", f"{tipo}", f"{t:.2f} s sub «{sw}» · guión «{gw}»: tipo sin regla automática"))
    if not filas:
        res.append(Res("subs_vs_guion", "criterio", "sin líneas legibles", rojo_txt[:200]))
    return res


# ───────────────────────────────────────────────────────────── coherencia
RE_COH_SUST = re.compile(r"⚠ palabra cortada / que no existe \(~(?P<t>[\d.]+) s\): se oye «(?P<h>[^»]*)» donde el guión dice «(?P<g>[^»]*)»")


def h_coherencia(ctx, rojo_txt):
    log = ctx.log_de("coherencia") or rojo_txt
    res = []
    for ln in log.splitlines():
        m = RE_COH_SUST.search(ln)
        if m:
            t, h, g = float(m.group("t")), m.group("h"), m.group("g")
            if ctx.intento(f"coh:{round(t, 1)}") > 2:
                res.append(Res("coherencia", "criterio", "2 intentos", ln.strip()))
                continue
            clase, med = veredicto_sustitucion(ctx, h, g, t)
            if clase == "homofono":
                declarar(ctx, f"{ctx.pieza} coherencia aceptado: casi-homófono «{h}»/«{g}» ({t:.1f} s): {med}; gana el guión "
                              f"(medido por autocorregir).")
                res.append(Res("coherencia", "aceptado", "6: casi-homófono (audio)", f"se oye «{h}» donde el guión dice «{g}» ({t:.1f} s): {med}",
                               f"_edicion.json[{ctx.pieza}]._declaraciones += «coherencia aceptado …»").con(f"coh:{round(t, 1)}"))
            else:
                res.append(Res("coherencia", "criterio", "6: habla real/otra palabra — proponer corrección de GUIÓN",
                               f"se oye «{h}» donde el guión dice «{g}» ({t:.1f} s): {med}"))
        elif ln.strip().startswith("⚠"):
            if re.search(r"falta|no termina|ÚLTIMA", ln):
                res.append(h7_falta(ctx, ln.strip()))
            else:
                res.append(Res("coherencia", "criterio", "sin regla", ln.strip()[:200]))
    if not res:
        res.append(Res("coherencia", "criterio", "sin líneas legibles", rojo_txt[:200]))
    return res


# ───────────────────────────────────────────────────────────── 7. fin de toma
def h7_falta(ctx, linea):
    """Mide y deja el comando; NO reescribe el clip."""
    tj = ctx.d / "_tomas.json"
    if not tj.exists():
        return Res("coherencia", "criterio", "7: toma sin última palabra", f"{linea[:160]} · no hay _tomas.json para medir")
    d = json.loads(tj.read_text(encoding="utf-8"))
    crudo = d.get("crudo")
    tr = d.get("tramos") or []
    t = re.search(r"~([\d.]+) s", linea)
    info = [f"{linea[:140]}"]
    cmd = None
    if crudo and tr:
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
        try:
            import fin_de_toma as FT
        except Exception:
            FT = None
        # la toma cuyo clip termina más cerca del instante dicho (o la última)
        tl = cargar_tl(ctx)
        objetivo = None
        if t:
            tt = float(t.group(1))
            for k, tk in enumerate(tl["takes"]):
                if tk["out0"] - 0.5 <= tt <= tk["out1"] + 1.5:
                    objetivo = tk["m"]
        toma = next((x for x in tr if x["clip"].startswith(objetivo or "__")), tr[-1])
        sug = None
        if FT is not None:
            try:
                sug = FT.silencio_tras(crudo, float(toma["fin"]) + 0.02, 1.5)
            except Exception:
                sug = None
        info.append(f"toma {toma['clip']} [{toma['etq']}] ini {toma['ini']:.2f} fin {toma['fin']:.2f}; silencio real tras el fin → fin sugerido {sug}")
        if sug:
            clip = ctx.d / toma["clip"]
            bak = ctx.tanda.parent / f"_bak_{ctx.pieza}_{toma['clip']}"
            cmd = (f'copy "{clip}" "{bak}" && ffmpeg -y -ss {max(0.0, toma["ini"] - 0.4):.3f} -to {float(sug):.3f} -i "{crudo}" '
                   f'-c:v libx264 -crf 14 -pix_fmt yuvj420p -r 30 -c:a aac -ar 44100 "{clip}" && del "{ctx.edit / "transcripts" / (Path(toma["clip"]).stem + ".json")}" '
                   f'&& python editar.py {ctx.tanda.name} {ctx.pieza} --solo transcribir && python editar.py {ctx.tanda.name} {ctx.pieza} --desde build')
    return Res("coherencia", "criterio", "7: toma sin su última palabra (preparación)",
               " · ".join(info) + " · NO se reescribe el clip (lo frena el permiso): correrlo Leandro", comando=cmd)


def h_fin_de_toma(ctx, rojo_txt):
    log = ctx.log_de("fin_de_toma") or rojo_txt
    res = []
    for ln in log.splitlines():
        if "!!" in ln:
            r = h7_falta(ctx, ln.strip())
            r.label = "fin_de_toma"
            m = re.search(r"fin sugerido ([\d.]+)", ln)
            clip = re.search(r"(\d\d\.mp4)", ln)
            if m and clip:
                tj = json.loads((ctx.d / "_tomas.json").read_text(encoding="utf-8"))
                toma = next((x for x in tj["tramos"] if x["clip"] == clip.group(1)), None)
                if toma:
                    cl = ctx.d / toma["clip"]
                    bak = ctx.tanda.parent / f"_bak_{ctx.pieza}_{toma['clip']}"
                    r.comando = (f'copy "{cl}" "{bak}" && ffmpeg -y -ss {max(0.0, toma["ini"] - 0.4):.3f} -to {float(m.group(1)):.3f} '
                                 f'-i "{tj["crudo"]}" -c:v libx264 -crf 14 -pix_fmt yuvj420p -r 30 -c:a aac -ar 44100 "{cl}" && '
                                 f'del "{ctx.edit / "transcripts" / (Path(toma["clip"]).stem + ".json")}" && '
                                 f'python editar.py {ctx.tanda.name} {ctx.pieza} --solo transcribir && '
                                 f'python editar.py {ctx.tanda.name} {ctx.pieza} --desde build')
            res.append(r)
    return res or [Res("fin_de_toma", "criterio", "7: sin líneas legibles", rojo_txt[:200])]


# ───────────────────────────────────────────────────────────── despacho
NUNCA = {"bordes_broll": "elegir/cambiar b-roll: criterio", "costura_degrade": "pantalla dividida con corte recto: criterio",
         "micro_plano": "plano < 0,3 s: estirar el último cutaway al fin / mover el borde (plan_broll, criterio)",
         "sub_vs_cabeza_pip": "sub sobre cabeza/cuello del pip: mover el sub con mv_zonas (11-10; nunca achicar el pip)",
         "tamano_texto": "tamaño de texto vs la referencia: criterio", "broll_3s": "cruza el fin de frase / caminando > 2,0 s (insert: > 3 tramos): cortar en el punto o 2.º clip (criterio de b-roll)"}


def despachar(ctx, rojos, extra_tramos):
    """→ lista de Res."""
    res = []
    for label, resumen in rojos:
        try:
            if label == "texto_vs_cara_final":
                res += h_texto_vs_cara(ctx, resumen)
            elif label == "qa_contraste_render":
                res += h_contraste(ctx, resumen)
            elif label == "cuadro_intruso":
                res += h_cuadro_intruso(ctx, resumen)
            elif label == "subs_vs_guion":
                res += h_subs_vs_guion(ctx, resumen, rojos)
            elif label == "coherencia":
                res += h_coherencia(ctx, resumen)
            elif label == "fin_de_toma":
                res += h_fin_de_toma(ctx, resumen)
            elif label in NUNCA:
                res.append(Res(label, "criterio", "nunca solo", f"{NUNCA[label]} · {resumen[:140]}"))
            else:
                res.append(Res(label, "criterio", "sin regla automática", resumen[:200]))
        except Exception as e:  # noqa: BLE001
            ctx.revertir()
            res.append(Res(label, "criterio", "error del autocorregir", f"{type(e).__name__}: {e} — se revirtió lo tocado"))
    if extra_tramos:
        try:
            res += h_tramos_minipausa(ctx, extra_tramos)
        except Exception as e:  # noqa: BLE001
            ctx.revertir()
            res.append(Res("tramos_minipausa", "criterio", "error del autocorregir", f"{type(e).__name__}: {e}"))
    return res


def escribir_informe(ctx, vueltas, estado_final, ultimo_cierre):
    L = [f"# AUTOCORRECCIÓN · {ctx.tanda.name}/{ctx.pieza} · {time.strftime('%Y-%m-%d %H:%M')}", "",
         f"Resultado: **{estado_final}** · vueltas usadas: {len(vueltas)} (máx. 2)", ""]
    for n, (rs, rc_edit, rc_cierre, secs) in enumerate(vueltas, 1):
        L.append(f"## Vuelta {n}  ({secs:.0f} s) · re-corrida: {rc_edit} · cierre después: {rc_cierre}")
        for r in rs:
            L.append(f"- **{r.label}** · {r.estado.upper()} · regla: {r.regla}")
            L.append(f"  - medida: {r.medida}")
            if r.cambio:
                L.append(f"  - cambió: {r.cambio}")
            if r.resultado:
                L.append(f"  - resultado: {r.resultado}")
            if r.comando:
                L.append(f"  - comando para Leandro: `{r.comando}`")
        L.append("")
    crit = [r for rs, *_ in vueltas for r in rs if r.estado == "criterio"]
    if crit or estado_final.startswith("ROJO"):
        L.append("## Queda para criterio")
        for r in crit:
            L.append(f"- {r.label} ({r.regla}): {r.medida}")
        L.append("")
    if ultimo_cierre:
        L.append("## Último cierre (tabla)")
        L.append("```")
        L += [l for l in ultimo_cierre.splitlines() if re.match(r"^\s+(✓|!!|~~|··)\s", l)][:40]
        L.append("```")
    (ctx.edit / "_AUTOCORRECCION.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main(argv):
    if argv and argv[0] == "--_oir":
        _oir_child(argv[1], float(argv[2]), float(argv[3]))
        return 0
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--vueltas", type=int, default=2)
    ap.add_argument("--solo-diagnostico", action="store_true", help="no cambia nada: dice qué arreglaría")
    ap.add_argument("--cierre-previo", help="usar el stdout de un cierre ya corrido (archivo) en vez de correrlo")
    a = ap.parse_args(argv)
    tanda = Path(a.tanda)
    if not tanda.is_absolute():
        for base in (Path.cwd(), EDIC, DL):
            if (base / a.tanda).is_dir():
                tanda = (base / a.tanda).resolve()
                break
    ctx = Ctx(tanda, a.pieza)
    if not ctx.d.is_dir():
        print(f"!! no encuentro {ctx.d}")
        return 2
    vueltas, ultimo = [], ""
    estado_final = "ROJO"
    for v in range(1, a.vueltas + 1):
        t0 = time.time()
        if v == 1 and a.cierre_previo:
            txt = Path(a.cierre_previo).read_text(encoding="utf-8", errors="replace")
            rojos = [(m.group(1), m.group(2).strip()) for m in re.finditer(r"^\s+!!\s+(\S+)\s+ROJO\s+(.*)$", txt, re.M)]
            rc = 1 if rojos else 0
        else:
            print(f"== autocorregir · vuelta {v}: cierre de {ctx.pieza} …")
            rc, txt, rojos = correr_cierre(ctx)
        ultimo = txt
        tram = correr_tramos(ctx)
        if rc == 0 and not tram:
            estado_final = "VERDE"
            if v > 1 or not vueltas:
                pass
            break
        if rc not in (0, 1) and not rojos:
            print(f"!! el cierre salió con rc={rc} sin tabla: {txt[-400:]}")
            estado_final = "ROJO (el cierre no corrió)"
            break
        print(f"   rojos: {[r[0] for r in rojos] or '—'}" + (" + tramos_minipausa en plena voz" if tram else ""))
        ctx.soltar()
        rs = despachar(ctx, rojos, tram)
        if a.solo_diagnostico:
            ctx.revertir()
            vueltas.append((rs, "—", "—", time.time() - t0))
            estado_final = "DIAGNÓSTICO (no se cambió nada)"
            break
        for r in rs:
            if r.clave and r.estado in ("arreglado", "aceptado"):
                ctx.anotar(r.clave)          # sólo los arreglos aplicados gastan intento (máx. 2 por rojo)
        cambios = [r for r in rs if r.estado == "arreglado"]
        aceptados = [r for r in rs if r.estado == "aceptado"]
        rc_edit = "—"
        if cambios:
            desde = min((r.desde for r in cambios), key=lambda p: PASOS.index(p))
            print(f"   arreglos: {[r.label + ':' + r.regla for r in cambios]} → editar.py --desde {desde} --hasta fx")
            ent = ctx.entregable()
            antes = ent.stat().st_mtime if ent and ent.exists() else 0
            rce, out = correr_editar(ctx, desde)
            rc_edit = f"rc={rce}"
            regenerado = bool(ent and ent.exists() and ent.stat().st_mtime > antes)
            if not regenerado:          # con --seguir un gate en rojo no corta: lo que importa es que el entregable se rehizo
                ctx.revertir()
                for r in cambios:
                    r.resultado = f"REVERTIDO: la re-corrida desde {desde} salió en rojo ({out[-300:].strip()})"
                    r.estado = "criterio"
                rs = [r for r in rs]
        elif aceptados:
            print("   (sólo declaraciones: no hay video que rehacer)")
        ctx.soltar()
        rc2, txt2, rojos2 = correr_cierre(ctx) if (cambios or aceptados) else (rc, txt, rojos)
        tram2 = correr_tramos(ctx) if (cambios or aceptados) else tram
        ultimo = txt2
        faltan = {l for l, _ in rojos2} | ({"tramos_minipausa"} if tram2 else set())
        for r in rs:
            if r.estado in ("arreglado", "aceptado"):
                r.resultado = ("VERDE" if r.label not in faltan else "sigue ROJO") + f" tras la re-corrida"
        vueltas.append((rs, rc_edit, f"{len(rojos2)} rojo(s)" + (" + tramos" if tram2 else ""), time.time() - t0))
        if rc2 == 0 and not tram2:
            estado_final = "VERDE"
            break
        if not cambios and not aceptados:
            estado_final = "ROJO (nada que arreglar solo: queda para criterio)"
            break
        estado_final = "ROJO" if v == a.vueltas else "ROJO (sigue)"
    if estado_final == "VERDE":
        ctx.limpiar_estado()
    escribir_informe(ctx, vueltas, estado_final, ultimo)
    print(f"\nautocorregir {ctx.tanda.name}/{ctx.pieza}: {estado_final} → {ctx.edit / '_AUTOCORRECCION.md'}")
    for rs, *_ in vueltas:
        for r in rs:
            print(f"  [{r.estado}] {r.label} · {r.regla} · {r.medida[:140]}" + (f" → {r.resultado}" if r.resultado else ""))
    return 0 if estado_final == "VERDE" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
