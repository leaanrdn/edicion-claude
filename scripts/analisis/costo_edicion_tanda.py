# -*- coding: utf-8 -*-
"""costo_edicion_tanda.py — cuántos tokens de CLAUDE gasta EDITAR una tanda (agentes + coordinador), y en qué.

    python scripts/analisis/costo_edicion_tanda.py R69 --inicio          # REGISTRO: marca que empieza la edición
    python scripts/analisis/costo_edicion_tanda.py R69                   # mide desde el inicio registrado
    python scripts/analisis/costo_edicion_tanda.py R69 --cerrar          # mide, guarda el informe y cierra el registro
    python scripts/analisis/costo_edicion_tanda.py R68 --desde "2026-10-01 22:00" --hasta "2026-10-04 12:00"

Leandro 04-10: «cuántos tokens gasta Claude en la edición de una renovada… estimados correctos, no alejados;
agenda un registro para la próxima renovada a editar».

Unidad = la de `costo_edicion.py` (tokens reales = input + cache_write + cache_read + output; «eq» aparte).
- AGENTES: los subagentes cuyo pedido lleva `[TAREA: EDICION|CORRECCION · R<NN> …]` (o la pieza nombra la tanda).
- COORDINADOR: cada paso de una sesión principal se atribuye al TEMA del último pedido de Leandro en esa sesión:
  un pedido que nombra `R<NN>` fija el tema; uno que no nombra tanda («sigue», «¿y en qué?») hereda el anterior.
  Los avisos de agentes (task-notification) no cambian el tema. Cada pedido se clasifica además en
  EDICION / ESTADO / REGLAS / ENTREGA / COSTO por palabras, para decir EN QUÉ se fue.
Ventana: el registro (`analisis/_costos/registro-edicion.json`) separa la edición de la etapa de docs, que ocurre antes.
"""
import argparse, datetime as dt, json, re, sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from costo_agentes import analizar, categoria  # noqa: E402
from costo_edicion import BASE, ts, prompt_de, tarea_de, pieza_de  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
REG = RAIZ / "analisis/_costos/registro-edicion.json"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import tanda_nombre as TN  # noqa: E402
TANDA = re.compile(r"\b([RH]\d{2})\b", re.I)    # (16-10) R<NN> viejo y H<NN> nuevo
AVISO = re.compile(r"task-notification|SYSTEM NOTIFICATION|Subagent hand-back|agent-message|^\s*<", re.I)
CLASE = [  # primera que matchea
    ("COSTO",   r"token|cu[aá]nto (cuesta|gast)|costo|ahorro"),
    ("REGLAS",  r"a[ñn]ad|al sistema|regla|asent|protocolo|imprevist"),
    ("ESTADO",  r"estado|qu[eé] falta|\bahora\?|est[aá]n? bien|ya est[aá]n|c[oó]mo va"),
    ("ENTREGA", r"descargas|p[aá]same|dame (el|la)|archivo"),
]


def leer_reg():
    try:
        return json.loads(REG.read_text(encoding="utf-8"))
    except Exception:
        return {}


def clase_de(txt):
    for n, rx in CLASE:
        if re.search(rx, txt, re.I):
            return n
    return "EDICION"


def texto_pedido(d):
    """Texto de un pedido REAL de Leandro (línea user con bloques de texto, sin tool_result); None si no lo es."""
    if d.get("type") != "user":
        return None
    c = (d.get("message") or {}).get("content")
    if isinstance(c, str):
        t = c
    elif isinstance(c, list):
        if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
            return None
        t = " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
    else:
        return None
    t = t.strip()
    return None if not t or AVISO.search(t[:200]) else t


def coordinador(p, tanda, desde, hasta):
    """Pasos de una sesión principal atribuidos a `tanda`, por clase de pedido y por categoría de herramienta."""
    tema, clase = set(), "EDICION"
    grupos, orden = {}, []
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(l)
        except Exception:
            continue
        t = texto_pedido(d)
        if t is not None:
            nombradas = {TN.canon(x.upper()) for x in TANDA.findall(t)}
            if nombradas:
                tema = nombradas
            clase = clase_de(t)
            continue
        m = d.get("message") or {}
        if d.get("type") != "assistant" or not m.get("usage") or tanda not in tema:
            continue
        mid = m.get("id") or d.get("uuid")
        if mid not in grupos:
            grupos[mid] = dict(u=m["usage"], tools=[], ts=d.get("timestamp"), clase=clase)
            orden.append(mid)
        grupos[mid]["tools"] += [c for c in (m.get("content") or []) if c.get("type") == "tool_use"]
    por_clase, por_cat, n = defaultdict(float), defaultdict(float), 0
    eq_tot = 0.0
    for mid in orden:
        g = grupos[mid]
        t0 = ts(g["ts"])
        if not t0 or t0 < desde or t0 > hasta:
            continue
        u = g["u"]
        raw = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("output_tokens", 0)
        eq_tot += u.get("input_tokens", 0) + 1.25 * u.get("cache_creation_input_tokens", 0) + 0.1 * u.get("cache_read_input_tokens", 0) + 5 * u.get("output_tokens", 0)
        por_clase[g["clase"]] += raw
        cats = [categoria(x["name"], x.get("input") or {}) for x in g["tools"]] or ["TEXTO"]
        for c in cats:
            por_cat[c] += raw / len(cats)
        n += 1
    return n, por_clase, por_cat, eq_tot


def medir(tanda, desde, hasta):
    ag = dict(n=0, pasos=0, tok=0.0, eq=0.0, piezas=defaultdict(float), cat=defaultdict(float))
    co = dict(n=0, sesiones=0, tok=0.0, eq=0.0, clase=defaultdict(float), cat=defaultdict(float))
    for p in BASE.rglob("*.jsonl"):
        if dt.datetime.fromtimestamp(p.stat().st_mtime) < desde:
            continue
        if p.parent.name == "subagents":
            pr = prompt_de(p)
            pieza = pieza_de(pr).upper()
            if tarea_de(pr) not in ("EDICION", "CORRECCION") or not re.search(r"\b(" + "|".join(re.escape(n) for n in (TN.resolver(tanda).nombres if re.fullmatch(r"[RH]\d{1,3}", tanda) else [tanda])) + r")\b", pieza + " " + pr[:300].upper()):
                continue
            pasos, _ = analizar(p)
            pasos = [x for x in pasos if ts(x[3]) and desde <= ts(x[3]) <= hasta]
            if not pasos:
                continue
            tok = sum(x[0] for x in pasos)
            ag["n"] += 1; ag["pasos"] += len(pasos); ag["tok"] += tok; ag["eq"] += sum(x[1] for x in pasos)
            ag["piezas"][re.sub(r"^" + tanda + r"\s*", "", pieza) or "?"] += tok
            for raw, _, cats, _ in pasos:
                for c in cats:
                    ag["cat"][c] += raw / len(cats)
        elif p.parent.name.lower() == BASE.name.lower():   # sesión principal (la carpeta difiere en mayúsculas)
            n, pc, pcat, eq = coordinador(p, tanda, desde, hasta)
            if not n:
                continue
            co["n"] += n; co["sesiones"] += 1; co["eq"] += eq
            for k, v in pc.items():
                co["clase"][k] += v; co["tok"] += v
            for k, v in pcat.items():
                co["cat"][k] += v
    return ag, co


def pct(d, tot):
    return " · ".join(f"{k} {v / 1e6:.1f} M ({100 * v / tot:.0f} %)" for k, v in sorted(d.items(), key=lambda kv: -kv[1])) if tot else "—"


def informe(tanda, desde, hasta, ag, co, piezas_n=None):
    tot = ag["tok"] + co["tok"]
    n = piezas_n or len([k for k in ag["piezas"] if k != "?"]) or 1
    L = [f"# {tanda} — costo de EDICIÓN en tokens de Claude ({desde:%d-%m %H:%M} → {hasta:%d-%m %H:%M})", "",
         f"**TOTAL {tot / 1e6:.1f} M tokens** (eq {(ag['eq'] + co['eq']) / 1e6:.1f} M) · {n} piezas → **{tot / n / 1e6:.1f} M por pieza**", "",
         f"- AGENTES: {ag['tok'] / 1e6:.1f} M (eq {ag['eq'] / 1e6:.1f} M) · {ag['n']} agentes · {ag['pasos']} pasos",
         f"  - por pieza: " + " · ".join(f"{k} {v / 1e6:.1f}" for k, v in sorted(ag["piezas"].items())),
         f"  - en qué: {pct(ag['cat'], ag['tok'])}",
         f"- COORDINADOR: {co['tok'] / 1e6:.1f} M (eq {co['eq'] / 1e6:.1f} M) · {co['sesiones']} sesiones · {co['n']} pasos",
         f"  - por pedido: {pct(co['clase'], co['tok'])}",
         f"  - en qué: {pct(co['cat'], co['tok'])}", "",
         "Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y "
         "render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas."]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("--inicio", action="store_true", help="registra el comienzo de la edición de la tanda (ahora)")
    ap.add_argument("--cerrar", action="store_true", help="mide, guarda el informe y registra el cierre")
    ap.add_argument("--desde")
    ap.add_argument("--hasta")
    ap.add_argument("--piezas", type=int, help="cantidad de piezas (si no, las que nombran los agentes)")
    a = ap.parse_args()
    tanda = a.tanda.upper()
    if re.fullmatch(r"[RH]\d{1,3}", tanda):
        tanda = TN.canon(tanda)                  # (16-10) R76 = H29
    reg = leer_reg()
    for k in list(reg):                          # la fila escrita como R76 vive como H29
        if re.fullmatch(r"[RH]\d{1,3}", k) and TN.canon(k) != k and TN.canon(k) not in reg:
            reg[TN.canon(k)] = reg.pop(k)
    ahora = dt.datetime.now().replace(microsecond=0)
    if a.inicio:
        reg.setdefault(tanda, {})["inicio"] = ahora.isoformat(sep=" ")
        REG.parent.mkdir(parents=True, exist_ok=True)
        REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"registro: {tanda} edición desde {ahora:%Y-%m-%d %H:%M} → al cerrar: costo_edicion_tanda.py {tanda} --cerrar")
        return
    r = reg.get(tanda, {})
    # el inicio lo anota la 1.ª corrida de editar.py; la ficha y las decisiones del coordinador van ANTES → 3 h de margen
    # (la etapa de docs de la tanda es días antes, no entra; los pasos igual tienen que nombrar la tanda para contar)
    desde = (dt.datetime.fromisoformat(a.desde) if a.desde else
             dt.datetime.fromisoformat(r["inicio"]) - dt.timedelta(hours=3) if r.get("inicio") else None)
    if not desde:   # 19-10: FOUNDER/H<NN> nunca pasan por `--inicio` → inicio inferido = la _FICHA.md más vieja de la tanda (-3 h)
        try:
            dirs = [TN.dl_dir(tanda)] + sorted((TN.DL / "FOUNDER").glob(f"FOUNDER-{tanda}*")) + sorted(TN.DL.glob(f"{tanda}-*"))
            fi = [(f.stat().st_mtime, d.name) for d in dirs if d.is_dir() and not d.name.endswith("-CRUDOS")
                  for f in d.glob("ad*/_FICHA.md")]
            if fi:
                desde = dt.datetime.fromtimestamp(min(fi)[0]) - dt.timedelta(hours=3)
                print(f"(sin inicio registrado: inferido de la ficha más vieja de {min(fi)[1]} → desde {desde:%d-%m %H:%M}; "
                      f"el coordinador cuenta sólo los pedidos que nombran {tanda}; ajustar con --desde)")
        except Exception:  # noqa: BLE001
            desde = None
    if not desde:
        sys.exit(f"{tanda}: sin inicio registrado — `--inicio` al empezar a editar, o `--desde \"AAAA-MM-DD HH:MM\"`")
    hasta = dt.datetime.fromisoformat(a.hasta) if a.hasta else ahora
    ag, co = medir(tanda, desde, hasta)
    txt = informe(tanda, desde, hasta, ag, co, a.piezas)
    print(txt)
    if a.cerrar:
        out = RAIZ / f"analisis/_costos/{tanda}-costo-edicion.md"
        out.write_text(txt + "\n", encoding="utf-8")
        r.update(cierre=ahora.isoformat(sep=" "), total_M=round((ag["tok"] + co["tok"]) / 1e6, 1),
                 agentes_M=round(ag["tok"] / 1e6, 1), coordinador_M=round(co["tok"] / 1e6, 1))
        reg[tanda] = r
        REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nguardado: {out.relative_to(RAIZ)} · registro cerrado")
        # (09-10) piloto del plan de tokens: mide contra la base, registra en el ledger y dice QUE HACER; nunca rompe el cierre
        try:
            import subprocess
            pr = subprocess.run([sys.executable, str(Path(__file__).with_name("piloto_tokens.py")), tanda],
                                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
            print("\n--- piloto plan de tokens ---\n" + "\n".join((pr.stdout or pr.stderr or "sin salida").strip().split("\n")[:5]))
        except Exception as e:
            print(f"\n(aviso: piloto_tokens no corrió: {e}; el cierre quedó bien)")


if __name__ == "__main__":
    main()
