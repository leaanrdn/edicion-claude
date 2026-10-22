# -*- coding: utf-8 -*-
"""costo_edicion.py — LA MEDICIÓN de base para toda optimización (framework: analisis/OPTIMIZAR-FRAMEWORK.md).

    python scripts/analisis/costo_edicion.py                         # últimos 7 días, por pieza
    python scripts/analisis/costo_edicion.py --desde 2026-09-25 --hasta 2026-09-28
    python scripts/analisis/costo_edicion.py --corte "2026-09-28 12:00"   # ANTES vs DESPUÉS de un cambio
    python scripts/analisis/costo_edicion.py --json analisis/_costos/base-2026-09-28.json

Lee TODAS las transcripciones del proyecto (sesiones principales + agentes) y mide, por agente:
  pasos (respuestas de la API, agrupadas por `message.id` — ⚠ contar por LÍNEA infla 1,5-3×: una respuesta
  se guarda en varias líneas con el mismo `usage`; error cometido el 28-09 antes de este script) ·
  tokens reales (input + cache_write + cache_read + output) · costo equivalente (cache_read ×0,1 ·
  cache_write ×1,25 · output ×5) · minutos reales (primer → último paso) · corridas de `editar.py` ·
  reparto por categoría (de costo_agentes.py) · la PIEZA (del prompt del agente: «R67 c5», «adMA3», «lejo4»).
Con `--corte` imprime mediana y p75 por pieza ANTES y DESPUÉS: es la única forma de decir «ahorró X» con certeza.
"""
import argparse, datetime as dt, json, re, statistics, sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from costo_agentes import analizar  # noqa: E402  (misma cuenta por message.id y mismas categorías)

BASE = Path.home() / ".claude/projects/C--Users-user-Downloads-EdicionClaude"
PIEZA = re.compile(r"\b(R\d{2})\b[\s/\-·,]*(?:pieza\s*)?\b((?:c|ad)[A-Z]*\d+[a-z]?)\b|\b(FOUNDER)\b.*?\b(lejo\d|adh\d)\b|\b(lejo\d|adh\d)\b", re.I | re.S)


# ⛔ TIPO DE TAREA (28-09, Leandro: «lo de hoy fueron solamente tareas de transcripciones»): la base mezclaba
# ediciones completas con correcciones puntuales, herramientas, análisis y PDFs — comparar eso como «costo por
# edición» es comparar peras con manzanas. Se clasifica por el PEDIDO del agente; el orden importa (la primera
# que matchea gana: una «vuelta» sobre una pieza es CORRECCION aunque diga «Pieza»).
# ⚠ Se mira sólo el COMIENZO del pedido (VENTANA): el 28-09, buscando en los primeros 1500 caracteres, 18 de 20
# «TRANSCRIBIR» eran ediciones cuyo brief NOMBRA un paso («quitar la marca antes de transcribir»). Lo que se pide
# está al principio; los pasos, más abajo. Verificar la clasificación con `--piezas` antes de creerle.
VENTANA = 300
TAREAS = [
    ("OTRA",        r"^\s*\[SYSTEM NOTIFICATION"),
    ("ANALISIS",    r"\bAN[ÁA]LISIS\b|\bAnaliz[áa]|\bficha VISUAL|\bdesglos"),
    ("HERRAMIENTA", r"\bConstru[íi]|\bVALID[ÁA]\b|\bcre[áa] (el |un )?script"),
    ("PDF",         r"\bPDF\b"),
    ("CORRECCION",  r"esta vuelta|\bRetom[áa]|re-?entregar|re-?quemar|\bdarle M[ÁA]S|\breemplazar\b|\balargar\b|"
                    r"punto \d+ de «DECISIONES|\bTarea acotada|\bcorreg|ya entregada"),
    ("TRANSCRIBIR", r"\btranscrib|\bWhisper\b"),
    ("EDICION",     r"\bEdit[áa]r?\b|\bPieza\b|\bcompleto\b|hac[ée] la tarea de"),
]


# ⛔ LA ETIQUETA MANDA (28-09): todo pedido a un agente empieza con `[TAREA: <TIPO> · <pieza>]` (CLAUDE.md,
# Protocolo). Con etiqueta la clasificación es EXACTA; lo de abajo (adivinar por texto) queda sólo para los
# agentes viejos, sin etiqueta.
ETIQUETA = re.compile(r"\[TAREA:\s*([A-ZÁÉÍÓÚ]+)\s*(?:·\s*([^\]]*))?\]", re.I)


def etiqueta_de(txt):
    m = ETIQUETA.search(txt[:400])
    return (m.group(1).upper().replace("Ó", "O").replace("Á", "A").replace("Í", "I"), (m.group(2) or "").strip().upper() or None) if m else (None, None)


def tarea_de(txt):
    t, _ = etiqueta_de(txt)
    if t:
        return t
    for nombre, rx in TAREAS:
        if re.search(rx, txt[:VENTANA], re.I):
            return nombre
    return "OTRA"


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone().replace(tzinfo=None) if s else None


def prompt_de(p):
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines()[:6]:
        try:
            d = json.loads(l)
        except Exception:
            continue
        m = d.get("message") or {}
        if d.get("type") == "user":
            c = m.get("content")
            return c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))
    return ""


def pieza_de(txt):
    _, p = etiqueta_de(txt)
    if p:
        return p
    m = PIEZA.search(txt[:3000])
    if not m:
        return "?"
    g = [x for x in m.groups() if x]
    return " ".join(g[:2]).upper() if len(g) > 1 else g[0].upper()


def corridas_editar(p):
    n = 0
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if "editar.py" in l and '"tool_use"' in l:
            try:
                for c in (json.loads(l).get("message") or {}).get("content") or []:
                    if c.get("type") == "tool_use" and "editar.py" in json.dumps(c.get("input"), ensure_ascii=False):
                        n += 1
            except Exception:
                pass
    return n


def medir(desde, hasta):
    filas = []
    for p in BASE.rglob("*.jsonl"):
        mt = dt.datetime.fromtimestamp(p.stat().st_mtime)
        if mt < desde:
            continue
        sub = p.parent.name == "subagents"
        tipo = "principal"
        if sub:
            meta = p.with_suffix("").with_suffix(".meta.json")
            tipo = json.loads(meta.read_text(encoding="utf-8")).get("agentType", "?") if meta.exists() else "?"
        pasos, docs = analizar(p)
        if not pasos:
            continue
        t0, t1 = ts(pasos[0][3]), ts(pasos[-1][3])
        if not t0 or t0 < desde or t0 > hasta:
            continue
        cat = defaultdict(float)
        for raw, eq, cats, _ in pasos:
            for c in cats:
                cat[c] += raw / len(cats)
        pr = prompt_de(p) if sub else ""
        filas.append(dict(tipo=tipo, archivo=p.stem, pieza=pieza_de(pr) if sub else "-",
                          tarea=tarea_de(pr) if sub else "SESION",
                          t0=t0.isoformat(timespec="minutes"), pasos=len(pasos),
                          tokens=sum(x[0] for x in pasos), eq=sum(x[1] for x in pasos),
                          minutos=round((t1 - t0).total_seconds() / 60, 1),
                          editar=corridas_editar(p) if sub else 0,
                          cat={k: round(v) for k, v in cat.items()}))
    return filas


def resumen(filas, titulo, tarea=None):
    ed = [f for f in filas if f["tipo"] != "principal" and (tarea is None or f["tarea"] == tarea)]
    pr = [f for f in filas if f["tipo"] == "principal"]
    print(f"\n### {titulo}" + (f" · sólo tarea {tarea}" if tarea else ""))
    if tarea is None and ed:
        cnt = defaultdict(list)
        for f in ed:
            cnt[f["tarea"]].append(f)
        print("  agentes por TIPO DE TAREA (⛔ comparar sólo dentro del mismo tipo — `--tarea EDICION`):")
        for t, g in sorted(cnt.items(), key=lambda x: -len(x[1])):
            md = lambda k: sorted(x[k] for x in g)[len(g) // 2]
            print(f"    {t:12} n={len(g):3} · mediana {md('pasos'):4} pasos · {md('tokens')/1e6:5.1f} M · {md('minutos'):5.0f} min · {md('editar'):3} corridas")
    for nombre, grupo in (("agentes (por agente)", ed), ("sesión principal (por sesión)", pr)):
        if not grupo:
            print(f"  {nombre}: sin datos"); continue
        def q(k, pct):
            v = sorted(f[k] for f in grupo); return v[min(len(v) - 1, int(pct * len(v)))]
        print(f"  {nombre}: n={len(grupo)}")
        for k, u, esc in (("pasos", "", 1), ("tokens", " M", 1e6), ("eq", " M eq", 1e6), ("minutos", " min", 1), ("editar", " corridas", 1)):
            if k == "editar" and nombre.startswith("sesión"):
                continue
            print(f"    {k:8} mediana {q(k, .5)/esc:8.1f}{u} · p75 {q(k, .75)/esc:8.1f}{u} · total {sum(f[k] for f in grupo)/esc:9.1f}{u}")
    if ed:
        tot = defaultdict(float)
        for f in ed:
            for c, v in f["cat"].items():
                tot[c] += v
        T = sum(tot.values()) or 1
        print("  reparto del gasto del editor por categoría: " + " · ".join(f"{c} {100*v/T:.0f}%" for c, v in sorted(tot.items(), key=lambda x: -x[1])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde"); ap.add_argument("--hasta"); ap.add_argument("--corte"); ap.add_argument("--json")
    ap.add_argument("--piezas", action="store_true", help="lista cada agente con su pieza y tipo de tarea")
    ap.add_argument("--tarea", help="EDICION · CORRECCION · HERRAMIENTA · ANALISIS · PDF · TRANSCRIBIR · OTRA")
    a = ap.parse_args()
    hasta = dt.datetime.fromisoformat(a.hasta) + dt.timedelta(days=1) if a.hasta else dt.datetime.now()
    desde = dt.datetime.fromisoformat(a.desde) if a.desde else hasta - dt.timedelta(days=7)
    filas = medir(desde, hasta)
    t = a.tarea.upper() if a.tarea else None
    if a.corte:
        c = dt.datetime.fromisoformat(a.corte)
        resumen([f for f in filas if dt.datetime.fromisoformat(f["t0"]) < c], f"ANTES de {a.corte}", t)
        resumen([f for f in filas if dt.datetime.fromisoformat(f["t0"]) >= c], f"DESPUÉS de {a.corte}", t)
    else:
        resumen(filas, f"{desde:%Y-%m-%d} → {hasta:%Y-%m-%d}", t)
    if a.piezas:
        print("\n  inicio            tarea        pieza        pasos   tokens   eq      min  editar.py")
        for f in sorted((f for f in filas if f["tipo"] != "principal" and (t is None or f["tarea"] == t)), key=lambda f: f["t0"]):
            print(f"  {f['t0']}  {f['tarea']:12} {f['pieza']:11} {f['pasos']:5} {f['tokens']/1e6:6.1f}M {f['eq']/1e6:5.2f}M {f['minutos']:6.0f}  {f['editar']:3}")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\n-> {a.json}")


if __name__ == "__main__":
    main()
