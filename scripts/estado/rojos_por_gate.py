# -*- coding: utf-8 -*-
"""rojos_por_gate.py — cuántos ROJOS dio cada CONTROL (gate), en cuántas piezas y tandas, y cómo terminó cada uno. 0 tokens.

    python scripts/estado/rojos_por_gate.py                          top 20 de todo el historial (≤ 30 renglones)
    python scripts/estado/rojos_por_gate.py --desde 2026-11-03       sólo corridas desde esa fecha (antes → después de una fase)
    python scripts/estado/rojos_por_gate.py --hasta 02-11 --tanda H67    fechas «DD-MM» = año en curso · --tanda = parte del nombre (repetible)
    python scripts/estado/rojos_por_gate.py --control bordes_broll   detalle de UN control: pieza por pieza
    python scripts/estado/rojos_por_gate.py --top 40 | --json | --incluir-pruebas

⛔ POR QUÉ (02-11, plan «controles bien de entrada», F0): para saber si mover la regla de un control a su herramienta
(F1 zonas, F2 b-roll…) rinde, hay que contar sus rojos ANTES y DESPUÉS. No existía ningún conteo por control: el
inventario del 02-11 salió de lecturas sueltas con cotas.

QUÉ CUENTA (por control):
  rojos    = EPISODIOS: tramo de corridas de la pieza sin un OK de ese control en el medio (3 cierres seguidos en
             rojo hasta que pasa = 1 rojo de 3 vueltas). No cuenta los AVISOS (columna aparte).
  vueltas  = corridas en ROJO (cada una = volver a renderizar o a mirar) · piezas / tandas = cuántas tocó.
  cómo terminó cada episodio:
    arreg  (a) FRENÓ y se arregló: después hubo un OK de ese control.
    entr   (b) entregado con el OK de Leandro (`edit/rojos_entrega.json`, «rojo aceptado en la entrega»).
    decl   (c) declarado en la cola / `_edicion.json` («declarado en …») o sólo en `_INFORME.json`.
    abie   el último registro lo deja en ROJO (pieza sin terminar, abandonada o cerrada a mano fuera de editar.py).
    aviso  nunca frena por regla (tramos_minipausa · insert_cerca · cortes_al_compas): «declarado» en casi todo.

DE DÓNDE (en este orden; nada se corre, sólo se lee el disco):
  1. REGISTRO `analisis/_gates/rojos.jsonl` (lo escribe `cierre_pieza.py` desde el 02-11, cierre y etapas, TODA corrida,
     también la directa). Por tanda, manda desde su primera fila; lo anterior sale del retro.
  2. RETRO `<T>/_logs/cierre_pieza.log` y `etapa_pieza.log` (la tabla de cada corrida que hizo `editar.py`; con fecha
     desde el 24-10, antes ≈ fecha del archivo) · `<T>/_logs/<script>.log` de los pasos qa_build/qa_subs/qa_final/
     qa_clips (rc por corrida, desde el 24-10) · `_gates.jsonl` (etapas corridas sin log, p. ej. con --verbose).
  3. DECLARADOS SIN CORRIDA: `edit/rojos_entrega.json` y `_INFORME.json[rojos_aceptados]` que nombran un control que
     ningún log vio en rojo en esa pieza (el rojo pasó en una corrida que no quedó escrita) → se suman y se dicen.
Tandas: `Downloads/*` y `Downloads/FOUNDER/*` con `_logs/`; afuera `-CRUDOS`, `_old`, `_backup*`, `_SOMBRA*`, `_prueba*`,
todo lo que empieza con «_», BENCH* y MAQUETA* (`--incluir-pruebas` los suma).
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
REGISTRO = EDIC / "analisis" / "_gates" / "rojos.jsonl"

IGNORA = re.compile(r"(-CRUDOS$|_old\b|^_|^BENCH|^MAQUETA|_backup|_SOMBRA|_prueba|^EdicionClaude|^FINAL CLAUDE$)", re.I)
AVISOS = {"cortes_al_compas", "tramos_minipausa"}   # 03-11 (F1): insert_cerca salió: en el espacio es ROJO declarable
# pasos de editar.py cuyo log es un control (rc por corrida; mismo nombre que la etiqueta del cierre)
PASOS = {"qa_cortes": "qa_build", "fin_de_toma": "qa_build", "inicio_de_toma": "qa_build", "intentos_repetidos": "qa_build",
         "aire_bloques": "qa_build", "voz_recortada": "qa_build", "qa_orden_bloques": "qa_build", "qa_subs_guion": "qa_build",
         "qa_contraste_render": "qa_subs", "subs_vs_guion": "qa_subs", "qa_final_video": "qa_final",
         "qa_caption_face": "qa_final", "qa_clips_generados": "qa_clips", "edicion_vs_referencia": "cierre"}
CAB = re.compile(r"^\$ (?:\[(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) rc=(-?\d+) dur=([\d.]+)\] )?(.*)$")
FILA = re.compile(r"^\s{2}(✓|!!|~~|··)\s+(\S+)\s+(OK|ROJO|ACEPTADO|SIN DATOS)\s+(.*)$")
IDENT = re.compile(r"[`«\"']?([a-z0-9]+(?:_[a-z0-9]+)+(?:\([a-z]+\))?)")
# etiquetas con paréntesis que `_gates.jsonl` / los logs por control escriben con «_»
PAREN = {"capa_vs_persona_cartel": "capa_vs_persona(cartel)", "capa_vs_persona_inserts": "capa_vs_persona(inserts)",
         "pausas_audio_pip": "pausas_audio(pip)"}


def norm_label(x):
    x = str(x or "").strip()
    return PAREN.get(x, x)


def como_de(estado, resumen, label):
    """ROJO/ACEPTADO → rojo · entrega · declarado · aviso (misma lectura que `registrar_rojos` de cierre_pieza)."""
    if estado == "ROJO":
        return "rojo"
    s = resumen or ""
    if s.startswith("rojo aceptado en la entrega"):
        return "entrega"
    if label in AVISOS or s.startswith("AVISO") or "decisión 27-09" in s:
        return "aviso"
    return "declarado"


def parse_fecha(s, fin=False):
    if not s:
        return None
    s = s.strip()
    for f in ("%Y-%m-%d", "%d-%m-%Y", "%d-%m"):
        try:
            d = datetime.strptime(s, f)
        except ValueError:
            continue
        if f == "%d-%m":
            d = d.replace(year=datetime.now().year)
        return d + timedelta(days=1) - timedelta(seconds=1) if fin else d
    raise SystemExit(f"!! fecha «{s}» no válida (YYYY-MM-DD o DD-MM)")


def ts_de(s):
    try:
        return datetime.strptime(s, "%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError):
        return None


class Corrida:
    __slots__ = ("dir", "pieza", "etapa", "ts", "exacta", "orden", "fuente", "est")

    def __init__(self, dir_, pieza, etapa, ts, exacta, orden, fuente):
        self.dir, self.pieza, self.etapa, self.ts, self.exacta = dir_, pieza, etapa, ts, exacta
        self.orden, self.fuente = orden, fuente
        self.est = {}          # control → (estado, como)


# ── descubrimiento ────────────────────────────────────────────────────────────────────────────────────
def tandas(incluir_pruebas=False):
    out = []
    for base in (DL, DL / "FOUNDER"):
        if not base.is_dir():
            continue
        for d in sorted(base.iterdir()):
            if not d.is_dir() or d.name == "FOUNDER" or (not incluir_pruebas and IGNORA.search(d.name)):
                continue
            if (d / "_logs").is_dir() or (d / "_edicion.json").exists():
                out.append(d)
    return out


def rel(d):
    try:
        return Path(d).resolve().relative_to(DL.resolve()).as_posix()
    except ValueError:
        return Path(d).resolve().as_posix()


def nombres_de(tdir):
    """nombre de entregable → carpeta de la pieza (`_edicion.json[p].pieza` / `_mapa.json`), para los logs de qa_final."""
    m = {}
    for p in tdir.iterdir():
        if p.is_dir() and not p.name.startswith(("_", ".")):
            m[p.name.lower()] = p.name
    for fn, k in (("_edicion.json", "pieza"), ("_mapa.json", None)):
        try:
            d = json.loads((tdir / fn).read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        for folder, v in (d.items() if isinstance(d, dict) else []):
            nom = (v.get(k) if isinstance(v, dict) and k else (v[0] if isinstance(v, list) and v and not k else None))
            if isinstance(nom, str) and nom:
                m.setdefault(nom.lower(), folder)
    return m


def pieza_de_cmd(cmd, tdir, nombres):
    """La carpeta de la pieza en un comando de log: `<script> <tanda> <pieza>` · `…\\<tanda>\\<pieza>\\edit\\…` · `<T>-<nombre>.mp4`."""
    args = re.findall(r'"([^"]*)"|(\S+)', cmd)
    args = [a or b for a, b in args]
    tn = tdir.name.lower()
    for i, a in enumerate(args):
        al = a.replace("/", "\\").rstrip("\\").lower()
        if al.endswith("\\" + tn) and i + 1 < len(args):
            cand = args[i + 1].lower()
            if cand in nombres:
                return nombres[cand]
        mm = re.search(r"\\" + re.escape(tn) + r"\\([^\\]+)\\", al + "\\")
        if mm and mm.group(1) in nombres and mm.group(1) != "_logs":
            return nombres[mm.group(1)]
        mm = re.search(re.escape(tn) + r"-(.+?)\.mp4$", al)
        if mm and mm.group(1) in nombres:
            return nombres[mm.group(1)]
    return None


def bloques(log):
    """[(ts|None, rc|None, dur, cmd, texto)] de un log de editar.py (cada corrida empieza con «$ »)."""
    try:
        txt = log.read_text(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        return []
    out = []
    for parte in re.split(r"(?m)^(?=\$ )", txt):
        cab = parte.split("\n", 1)[0]
        m = CAB.match(cab)
        if not m:
            continue
        out.append((ts_de(m.group(1)), int(m.group(2)) if m.group(2) else None, float(m.group(3) or 0), m.group(4),
                    parte))
    return out


# ── lectura ───────────────────────────────────────────────────────────────────────────────────────────
class Lectura:
    def __init__(self, incluir_pruebas=False):
        self.corridas = []
        self.extra = []                 # (dir, pieza, control, como, ts, fuente) de rojos_entrega / _INFORME
        self.piezas_editadas = {}       # (dir, pieza) → fecha de su _INFORME.json / timeline.json
        self.n = defaultdict(int)       # contadores de confiabilidad
        self.sin_rc = defaultdict(int)  # dir → corridas de pasos sin rc (logs de antes del 24-10)
        self.incluir = incluir_pruebas
        self._orden = 0

    def _nueva(self, *a):
        self._orden += 1
        c = Corrida(*a[:5], self._orden, a[5])
        self.corridas.append(c)
        return c

    def leer(self):
        reg = self.leer_registro()
        for t in tandas(self.incluir):
            self.leer_tanda(t, reg.get(rel(t)))
        # un bloque sin fecha es de ANTES de que editar.py fechara los logs (24-10): se acota a esa 1.ª fecha exacta
        exactas = [c.ts for c in self.corridas if c.exacta and c.fuente != "registro"]
        if exactas:
            tope = min(exactas) - timedelta(seconds=1)
            for c in self.corridas:
                if not c.exacta and c.ts > tope:
                    c.ts = tope
        return self

    def leer_registro(self):
        """{dir: ts de su 1.ª fila} — y carga las corridas del registro."""
        primera = {}
        rutas = [p for p in sorted(REGISTRO.parent.glob(f"{REGISTRO.stem}-*.jsonl")) + [REGISTRO] if p.exists()]   # 03-11: + rotados > 50 MB
        if not rutas:
            return primera
        grupos = {}
        for l in (x for p in rutas for x in p.read_text(encoding="utf-8", errors="replace").splitlines()):
            try:
                f = json.loads(l)
            except ValueError:
                self.n["registro_ilegible"] += 1
                continue
            d = str(f.get("dir") or "")
            if not self.incluir and (Path(d).is_absolute() or any(IGNORA.search(p) for p in Path(d).parts)):
                continue
            ts = ts_de(f.get("ts"))
            if ts is None:
                continue
            k = (d, f.get("pieza"), f.get("etapa") or "cierre", f.get("ts"))
            if k not in grupos:
                grupos[k] = self._nueva(d, f.get("pieza"), k[2], ts, True, "registro")
                primera[d] = min(primera.get(d, ts), ts)
            c = grupos[k]
            ctl = norm_label(f.get("control"))
            if ctl == "_corrida":
                for x in f.get("ok") or []:
                    c.est.setdefault(norm_label(x), ("OK", ""))
                for x in f.get("sin_datos") or []:
                    c.est.setdefault(norm_label(x), ("SIN DATOS", ""))
            elif ctl:
                c.est[ctl] = (f.get("estado") or "ROJO", f.get("como") or como_de(f.get("estado"), f.get("resumen"), ctl))
        self.n["corridas_registro"] = len(grupos)
        return primera

    def leer_tanda(self, tdir, corte_registro):
        d = rel(tdir)
        logs = tdir / "_logs"
        nombres = nombres_de(tdir)
        for p in tdir.iterdir():
            if p.is_dir() and not p.name.startswith(("_", ".")):
                mts = [x.stat().st_mtime for x in (p / "_INFORME.json", p / "edit" / "timeline.json") if x.exists()]
                if mts:
                    self.piezas_editadas[(d, p.name)] = datetime.fromtimestamp(max(mts))
        vistos_etapa = []
        if logs.is_dir():
            for nombre, etapa_fija in (("cierre_pieza", "cierre"), ("etapa_pieza", None)):
                log = logs / f"{nombre}.log"
                bl = bloques(log)
                if not bl:
                    continue
                mt = datetime.fromtimestamp(log.stat().st_mtime)
                prim_ts = next((b[0] for b in bl if b[0]), mt)
                for ts, rc, dur, cmd, txt in bl:
                    m = re.search(r"(?:cierre|etapa)_pieza\.py\"?\s+(\"[^\"]+\"|\S+)\s+(\S+)(?:\s+(?:--etapa\s+)?(av|texto))?", cmd)
                    if not m:
                        continue
                    pieza = m.group(2)
                    etapa = m.group(3) or etapa_fija or "cierre"
                    if "--etapa" in cmd and etapa_fija == "cierre":
                        mm = re.search(r"--etapa\s+(av|texto)", cmd)
                        etapa = mm.group(1) if mm else etapa
                    fin = (ts + timedelta(seconds=dur)) if ts else None
                    if corte_registro and fin and fin >= corte_registro - timedelta(seconds=2):
                        self.n["log_cubierto_por_registro"] += 1
                        continue
                    filas = [FILA.match(l) for l in txt.splitlines()]
                    filas = [f for f in filas if f]
                    if not filas:
                        self.n["corridas_sin_tabla"] += 1
                        continue
                    c = self._nueva(d, pieza, etapa, ts or prim_ts, ts is not None,
                                    "log_cierre" if etapa == "cierre" else "log_etapa")
                    if ts is None:
                        self.n["corridas_sin_fecha"] += 1
                    for f in filas:
                        lab = norm_label(f.group(2))
                        c.est[lab] = (f.group(3), como_de(f.group(3), f.group(4), lab) if f.group(3) in ("ROJO", "ACEPTADO") else "")
                    if etapa != "cierre" and ts:
                        vistos_etapa.append((pieza, etapa, ts, fin))
            # pasos de editar.py: un control por corrida, rc 0 verde · 1 ROJO · otro = error (no cuenta)
            for stem, paso in PASOS.items():
                for ts, rc, dur, cmd, txt in bloques(logs / f"{stem}.log"):
                    if rc is None or ts is None:   # antes del 24-10 el log del paso no guardaba rc: no se sabe
                        self.sin_rc[d] += 1
                        continue
                    pieza = pieza_de_cmd(cmd, tdir, nombres)
                    if pieza is None:
                        self.n["pasos_sin_pieza"] += 1
                        continue
                    if rc not in (0, 1):
                        self.n["pasos_con_error"] += 1
                        continue
                    if stem == "aire_bloques" and re.search(r"INSTRUMENTO|No se juzga", txt):
                        self.n["pasos_con_error"] += 1
                        continue
                    c = self._nueva(d, pieza, f"paso {paso}", ts, True, "log_paso")
                    c.est[stem] = ("OK", "") if rc == 0 else ("ROJO", "rojo")
            # `_gates.jsonl`: etapas que no dejaron bloque en etapa_pieza.log (--verbose)
            gj = logs / "_gates.jsonl"
            if gj.exists():
                grupos = {}
                for l in gj.read_text(encoding="utf-8", errors="replace").splitlines():
                    try:
                        f = json.loads(l)
                    except ValueError:
                        continue
                    mm = re.match(r"etapa (av|texto)", str(f.get("motivo") or ""))
                    g = str(f.get("gate") or "")
                    if not mm or g.startswith("etapa_"):
                        continue
                    grupos.setdefault((f.get("pieza"), mm.group(1), f.get("ts")), []).append(f)
                for (pieza, etapa, tss), fs in grupos.items():
                    ts = ts_de(tss)
                    if ts is None:
                        continue
                    if corte_registro and ts >= corte_registro - timedelta(seconds=2):
                        continue
                    if any(p == pieza and e == etapa and t0 - timedelta(seconds=5) <= ts <= (f0 or t0) + timedelta(seconds=20)
                           for p, e, t0, f0 in vistos_etapa):
                        continue
                    c = self._nueva(d, pieza, etapa, ts, True, "gates_jsonl")
                    self.n["etapas_solo_gates_jsonl"] += 1
                    for f in fs:
                        lab = norm_label(f.get("gate"))
                        v = f.get("veredicto")
                        c.est[lab] = {"verde": ("OK", ""), "rojo": ("ROJO", "rojo")}.get(
                            v, ("ACEPTADO", "aviso" if lab in AVISOS else "declarado"))
        # declarados por pieza (se suman sólo si ningún log vio ese control en rojo en la pieza: ver `episodios`)
        for p in tdir.iterdir():
            if not p.is_dir() or p.name.startswith(("_", ".")):
                continue
            re_ = p / "edit" / "rojos_entrega.json"
            if re_.exists():
                try:
                    dd = json.loads(re_.read_text(encoding="utf-8"))
                    ts = datetime.fromtimestamp(re_.stat().st_mtime)
                    for g in (dd if isinstance(dd, dict) else {}):
                        self.extra.append((d, p.name, norm_label(g), "entrega", ts, "rojos_entrega.json"))
                except Exception:  # noqa: BLE001
                    self.n["rojos_entrega_ilegible"] += 1
            inf = p / "_INFORME.json"
            if inf.exists():
                try:
                    dd = json.loads(inf.read_text(encoding="utf-8"))
                except Exception:  # noqa: BLE001
                    self.n["informe_ilegible"] += 1
                    continue
                ra = dd.get("rojos_aceptados") if isinstance(dd, dict) else None
                if isinstance(ra, dict):
                    ra = list(ra)
                ts = datetime.fromtimestamp(inf.stat().st_mtime)
                for x in ra if isinstance(ra, list) else []:
                    s = x if isinstance(x, str) else str((x or {}).get("gate") or (x or {}).get("control") or "") \
                        if isinstance(x, dict) else ""
                    m = IDENT.match(s.strip())
                    if m:
                        lab = norm_label(m.group(1))
                        self.extra.append((d, p.name, lab, "aviso" if (lab in AVISOS or "aviso" in s.lower()) else "declarado",
                                           ts, "_INFORME.json"))


# ── episodios ─────────────────────────────────────────────────────────────────────────────────────────
def episodios(lect, desde=None, hasta=None, tanda=None):
    def entra(dir_, ts):
        if tanda and not any(t.lower() in dir_.lower() for t in tanda):
            return False
        if desde and ts < desde:
            return False
        if hasta and ts > hasta:
            return False
        return True

    ev = defaultdict(list)            # (dir, pieza, control) → [(ts, orden, estado, como, etapa)]
    corridas = [c for c in lect.corridas if entra(c.dir, c.ts)]
    for c in corridas:
        for lab, (e, como) in c.est.items():
            ev[(c.dir, c.pieza, lab)].append((c.ts, c.orden, e, como, c.etapa))
    controles_conocidos = {k[2] for k in ev}
    out = []
    for k, evs in ev.items():
        evs.sort(key=lambda x: (x[0], x[1]))
        cur = None
        for ts, _, e, como, etapa in evs:
            if e == "OK":
                if cur:
                    # nunca frenó (sólo ACEPTADO: declarado/aviso/entrega) → no es «arreglado», es cómo se aceptó
                    cur["fin"] = "arreglado" if cur["vueltas"] else cur["ultimo"][1]
                    out.append(cur)
                    cur = None
                continue
            if e not in ("ROJO", "ACEPTADO"):
                continue
            if cur is None:
                cur = {"dir": k[0], "pieza": k[1], "control": k[2], "desde": ts, "etapa": etapa, "vueltas": 0,
                       "ultimo": None, "como": set(), "sin_corrida": False}
            if e == "ROJO":
                cur["vueltas"] += 1
            else:
                cur["como"].add(como)
            cur["ultimo"] = (e, como)
        if cur:
            e, como = cur["ultimo"]
            cur["fin"] = "abierto" if e == "ROJO" else como
            out.append(cur)
    for ep in out:
        if ep["vueltas"] == 0 and "aviso" in ep["como"]:
            ep["fin"] = "aviso"          # un AVISO (tramos_minipausa, insert_cerca, cortes_al_compas) nunca es un rojo
    # declarados que ningún log vio en rojo en esa pieza (el rojo pasó en una corrida no escrita)
    ya = {(e["dir"], e["pieza"], e["control"]) for e in out}
    sumados = set()
    for d, p, lab, como, ts, fuente in lect.extra:
        if (d, p, lab) in ya or (d, p, lab) in sumados or not entra(d, ts):
            continue
        if lab not in controles_conocidos and lab not in AVISOS:
            continue
        sumados.add((d, p, lab))
        out.append({"dir": d, "pieza": p, "control": lab, "desde": ts, "etapa": "?", "vueltas": 0, "ultimo": None,
                    "como": {como}, "sin_corrida": True, "fin": como, "fuente": fuente})
    return out, corridas


def resumen(eps):
    por = defaultdict(lambda: {"rojos": 0, "vueltas": 0, "piezas": set(), "tandas": set(), "arreglado": 0, "entrega": 0,
                               "declarado": 0, "abierto": 0, "aviso": 0, "sin_corrida": 0})
    for e in eps:
        r = por[e["control"]]
        if e["fin"] == "aviso":
            r["aviso"] += 1
            continue
        r["rojos"] += 1
        r["vueltas"] += e["vueltas"]
        r["piezas"].add((e["dir"], e["pieza"]))
        r["tandas"].add(e["dir"])
        r[e["fin"]] += 1
        r["sin_corrida"] += e["sin_corrida"]
    return por


def main(argv=None):
    ap = argparse.ArgumentParser(description="rojos por control (gate)", add_help=True)
    ap.add_argument("--desde")
    ap.add_argument("--hasta")
    ap.add_argument("--tanda", action="append")
    ap.add_argument("--control")
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--incluir-pruebas", action="store_true")
    a = ap.parse_args(argv)
    desde, hasta = parse_fecha(a.desde), parse_fecha(a.hasta, fin=True)
    lect = Lectura(a.incluir_pruebas).leer()
    eps, corridas = episodios(lect, desde, hasta, a.tanda)
    por = resumen(eps)
    filas = sorted(por.items(), key=lambda kv: (-kv[1]["rojos"], -kv[1]["vueltas"], -kv[1]["aviso"], kv[0]))
    piezas_con_cierre = {(c.dir, c.pieza) for c in corridas if c.etapa == "cierre"}
    pe = {x for x, mt in lect.piezas_editadas.items()
          if (not a.tanda or any(t.lower() in x[0].lower() for t in a.tanda))
          and (not desde or mt >= desde) and (not hasta or mt <= hasta)}
    n = lect.n
    fuentes = defaultdict(int)
    for c in corridas:
        fuentes[c.fuente] += 1
    conf = {
        "corridas": len(corridas), "por_fuente": dict(fuentes),
        "tandas": len({c.dir for c in corridas}), "piezas": len({(c.dir, c.pieza) for c in corridas}),
        "corridas_sin_fecha_exacta": sum(1 for c in corridas if not c.exacta),
        "piezas_editadas": len(pe), "piezas_editadas_sin_cierre_registrado": len(pe - piezas_con_cierre),
        "rojos_sin_corrida": sum(1 for e in eps if e["sin_corrida"] and e["fin"] != "aviso"),
        "pasos_sin_rc": sum(v for d, v in lect.sin_rc.items() if not a.tanda or any(t.lower() in d.lower() for t in a.tanda)),
        "pasos_con_error": n["pasos_con_error"], "pasos_sin_pieza": n["pasos_sin_pieza"],
        "etapas_solo_gates_jsonl": n["etapas_solo_gates_jsonl"], "corridas_sin_tabla": n["corridas_sin_tabla"],
        "registro": str(REGISTRO), "registro_existe": REGISTRO.exists(), "corridas_registro": n["corridas_registro"],
        "primera_fecha": min((c.ts for c in corridas), default=None), "ultima_fecha": max((c.ts for c in corridas), default=None),
    }
    if a.control:
        lab = norm_label(a.control)
        mis = sorted((e for e in eps if e["control"] == lab), key=lambda e: e["desde"])
        if a.json:
            print(json.dumps([{**e, "como": sorted(e["como"]), "desde": str(e["desde"]), "ultimo": e["ultimo"]} for e in mis],
                             ensure_ascii=False, indent=1, default=str))
            return 0
        r = por.get(lab)
        if not r:
            print(f"{lab}: 0 rojos en {conf['corridas']} corridas (¿nombre? se escribe como en la tabla del cierre)")
            return 0
        print(f"{lab}: {r['rojos']} rojos · {r['vueltas']} vueltas · {len(r['piezas'])} piezas · {len(r['tandas'])} tandas · "
              f"arreg {r['arreglado']} · entr {r['entrega']} · decl {r['declarado']} · abie {r['abierto']} · aviso {r['aviso']}")
        for e in mis[:28]:
            print(f"  {e['desde']:%d-%m %H:%M}  {e['dir']}/{e['pieza']:<6} {e['etapa']:<14} vueltas {e['vueltas']:>2}  → {e['fin']}"
                  + ("  (sin corrida: " + e.get("fuente", "") + ")" if e["sin_corrida"] else ""))
        if len(mis) > 28:
            print(f"  … {len(mis) - 28} más (--json)")
        return 0
    if a.json:
        print(json.dumps({"filtro": {"desde": a.desde, "hasta": a.hasta, "tanda": a.tanda},
                          "controles": [{"control": k, **{x: (len(v) if isinstance(v, set) else v) for x, v in r.items()}}
                                        for k, r in filas],
                          "confiabilidad": conf}, ensure_ascii=False, indent=1, default=str))
        return 0
    filtro = " · ".join(x for x in (f"desde {a.desde}" if a.desde else "", f"hasta {a.hasta}" if a.hasta else "",
                                     ("tanda " + ",".join(a.tanda)) if a.tanda else "") if x) or "todo el historial"
    f0, f1 = conf["primera_fecha"], conf["ultima_fecha"]
    print(f"ROJOS POR CONTROL — {filtro} · {conf['corridas']} corridas · {conf['piezas']} piezas · {conf['tandas']} tandas"
          + (f" · {f0:%d-%m} → {f1:%d-%m}" if f0 else ""))
    print(f"{'control':<26}{'rojos':>6}{'vuelt':>6}{'pzas':>6}{'tand':>5} │{'arreg':>6}{'entr':>5}{'decl':>5}{'abie':>5} │{'aviso':>6}")
    vis = [kv for kv in filas if kv[1]["rojos"] or kv[1]["aviso"]][:a.top]
    for k, r in vis:
        print(f"{k[:26]:<26}{r['rojos']:>6}{r['vueltas']:>6}{len(r['piezas']):>6}{len(r['tandas']):>5} │{r['arreglado']:>6}"
              f"{r['entrega']:>5}{r['declarado']:>5}{r['abierto']:>5} │{r['aviso']:>6}")
    resto = len([kv for kv in filas if kv[1]["rojos"] or kv[1]["aviso"]]) - len(vis)
    if resto > 0:
        print(f"… {resto} control(es) más (--top N · --json)")
    pf = conf["por_fuente"]
    print(f"fuentes: registro {pf.get('registro', 0)} · cierre {pf.get('log_cierre', 0)} · etapa {pf.get('log_etapa', 0)}"
          f" · pasos {pf.get('log_paso', 0)} · _gates.jsonl {pf.get('gates_jsonl', 0)}"
          + ("" if conf["registro_existe"] else " (registro todavía vacío: todo es retro)"))
    viejo = not desde or desde < datetime(2026, 10, 24)
    print(f"confiable: {conf['corridas_sin_fecha_exacta']} corridas con fecha ≈ (antes del 24-10, orden sí) · "
          f"{conf['piezas_editadas_sin_cierre_registrado']}/{conf['piezas_editadas']} piezas editadas sin cierre escrito · "
          f"{conf['rojos_sin_corrida']} rojos sólo en rojos_entrega/_INFORME"
          + (f" · {conf['pasos_sin_rc']} pasos sin rc (antes del 24-10, no cuentan)" if viejo else ""))
    print("rojos = episodios (corridas seguidas en rojo hasta un OK); abie = el último registro lo deja en rojo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
