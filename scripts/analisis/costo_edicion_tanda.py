# -*- coding: utf-8 -*-
"""costo_edicion_tanda.py — cuántos tokens de CLAUDE gasta EDITAR una tanda (agentes + coordinador), y en qué.

    python scripts/analisis/costo_edicion_tanda.py R69 --inicio          # REGISTRO: marca que empieza la edición
    python scripts/analisis/costo_edicion_tanda.py R69                   # mide desde el inicio registrado
    python scripts/analisis/costo_edicion_tanda.py R69 --cerrar          # mide, guarda el informe y cierra el registro
    python scripts/analisis/costo_edicion_tanda.py R68 --desde "2026-10-01 22:00" --hasta "2026-10-04 12:00"
    python scripts/analisis/costo_edicion_tanda.py FOUNDER-H61-RENOVADA-5 --desde "2026-10-22 21:00" --hasta "2026-10-23 02:30"

Leandro 04-10: «cuántos tokens gasta Claude en la edición de una renovada… estimados correctos, no alejados;
agenda un registro para la próxima renovada a editar».

TRES UNIDADES, siempre juntas (auditoría 24-10; antes cada medidor decía una y no se podían comparar):
  CRUDO     = input + cache_write + cache_read + output (lo que muestra el arnés; el «M» de siempre)
  EQ        = input + 1,25·cache_write + 0,1·cache_read + 5·output (la fórmula de costo_agentes.py)
  EQ_MODELO = EQ con el cache de 1 h a ×2 y el precio relativo del modelo (opus ×5/3, haiku ×1/3) — estimado
- AGENTES: los subagentes (también los de workflow: subagents/workflows/wf_*) cuyo `[TAREA: EDICION|CORRECCION · <tanda> adN]`
  nombra la tanda. La tanda se atribuye por NOMBRE EXACTO de carpeta (FOUNDER-H60-RENOVADA-7 ≠ -4) + alias del registro
  (FOUNDER-H59-RENOVADA-3 = H54). Nombre ambiguo («H60») → pide --desde/--hasta, nunca devuelve 0.
- COORDINADOR: cada paso de una sesión principal se atribuye al TEMA del último pedido de Leandro en esa sesión
  (un pedido que nombra la tanda lo fija; uno que nombra otra lo cambia; «sigue» hereda) y se cuenta SÓLO dentro de la
  ventana --desde/--hasta. Cada pedido se clasifica además en EDICION / ESTADO / REGLAS / ENTREGA / COSTO.
- piezas = adN/cN DISTINTOS (las correcciones de una pieza no suman pieza).
- ⚠ CERO SOSPECHOSO: si la tanda tiene entregables (FINAL CLAUDE con mp4, ENTREGA/, alias) y el total da 0 → rc 2 y NO se guarda.
Ventana: el registro (`analisis/_costos/registro-edicion.json`) separa la edición de la etapa de docs, que ocurre antes.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from costo_agentes import analizar, categoria  # noqa: E402
from costo_edicion import (BASE, ts, prompt_de, tarea_de, pieza_de, TC, TN, info_tanda, entregables,  # noqa: E402,F401
                           tarea_pieza, piezas_de, agente_es_de, fmt_u, fmt_modelos, u_json, parse_dt, CORTE_RENOMBRE)

RAIZ = Path(__file__).resolve().parents[2]
COSTOS = Path(os.environ.get("EDICION_COSTOS_DIR") or RAIZ / "analisis/_costos")   # el env es para probar sin tocar el árbol
REG = COSTOS / "registro-edicion.json"
TANDA = re.compile(r"\b([RH]\d{2})\b", re.I)    # (16-10) R<NN> viejo y H<NN> nuevo: «hay otra tanda nombrada»
AVISO = re.compile(r"task-notification|SYSTEM NOTIFICATION|Subagent hand-back|agent-message|^\s*<", re.I)
CLASE = [  # primera que matchea
    ("COSTO",   r"token|cu[aá]nto (cuesta|gast)|costo|ahorro"),
    ("REGLAS",  r"a[ñn]ad|al sistema|regla|asent|protocolo|imprevist"),
    ("ESTADO",  r"estado|qu[eé] falta|\bahora\?|est[aá]n? bien|ya est[aá]n|c[oó]mo va"),
    ("ENTREGA", r"descargas|p[aá]same|dame (el|la)|archivo"),
]
SIN_VENTANA = 0x08000000 if os.name == "nt" else 0     # CREATE_NO_WINDOW: ninguna consola a la vista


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


def coordinador(p, info, desde, hasta):
    """Pasos de una sesión principal atribuidos a la tanda (por tema del último pedido), DENTRO de la ventana.
    → (por_clase, por_cat, msgs) con msgs en el formato de transcripts_claude.unidades()."""
    on, clase = False, "EDICION"
    grupos, orden = {}, []
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(l)
        except Exception:
            continue
        t = texto_pedido(d)
        if t is not None:
            t_ped = ts(d.get("timestamp"))
            rx = info["rx_mencion_viejo"] if (t_ped and t_ped < CORTE_RENOMBRE) else info["rx_mencion"]
            if rx.search(t):
                on = True
            elif TANDA.search(t) or re.search(r"FOUNDER-H\d+", t, re.I):
                on = False                                  # habla de OTRA tanda: cambia el tema
            clase = clase_de(t)
            continue
        m = d.get("message") or {}
        if d.get("type") != "assistant" or not m.get("usage") or not on:
            continue
        mid = m.get("id") or d.get("uuid")
        if mid not in grupos:
            grupos[mid] = dict(u=m["usage"], tools=[], ts=d.get("timestamp"), clase=clase, modelo=m.get("model") or "")
            orden.append(mid)
        grupos[mid]["tools"] += [c for c in (m.get("content") or []) if isinstance(c, dict) and c.get("type") == "tool_use"]
    por_clase, por_cat, msgs = defaultdict(float), defaultdict(float), []
    for mid in orden:
        g = grupos[mid]
        t0 = ts(g["ts"])
        if not t0 or t0 < desde or t0 >= hasta:
            continue
        u = g["u"]
        raw = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("output_tokens", 0)
        msgs.append({"id": mid, "ts": t0, "modelo": g["modelo"], "usage": u})
        por_clase[g["clase"]] += raw
        cats = [categoria(x["name"], x.get("input") or {}) for x in g["tools"]] or ["TEXTO"]
        for c in cats:
            por_cat[c] += raw / len(cats)
    return por_clase, por_cat, msgs


def info_junta(infos):
    """Varias tandas editadas en la MISMA sesión (H54 + H59 el 20-10): el coordinador no se puede partir por tanda,
    se mide UNA vez con las menciones de todas (si no, cada una se cargaba la sesión entera)."""
    return dict(infos[0], rx_mencion=re.compile("|".join(i["rx_mencion"].pattern for i in infos), re.I),
                rx_mencion_viejo=re.compile("|".join(i["rx_mencion_viejo"].pattern for i in infos), re.I))


def medir(info, desde, hasta, con=()):
    infos = [info] + list(con)
    junto = info_junta(infos) if con else info
    ag = dict(n=0, piezas=defaultdict(float), piezas_set=set(), cat=defaultdict(float), msgs=[])
    co = dict(sesiones=0, clase=defaultdict(float), cat=defaultdict(float), msgs=[], ids=[])
    for tr in TC.iter_transcripts():               # coordinador + agentes + agentes de workflow (subagents/workflows/wf_*)
        p = tr["path"]
        if dt.datetime.fromtimestamp(p.stat().st_mtime) < desde:
            continue
        if tr["tipo"] != "coordinador":
            tipo, rotulo, pr = tarea_pieza(p)
            dueno = next((i for i in infos if agente_es_de(i, rotulo, pr)), None) if tipo in ("EDICION", "CORRECCION") else None
            if not dueno:
                continue
            ms = TC.mensajes(p, desde, hasta)
            if not ms:
                continue
            ag["n"] += 1
            ag["msgs"] += ms
            tok = TC.unidades(ms)["crudo"]
            pz = {(f"{dueno['h']}:" if con else "") + x for x in piezas_de(rotulo, pr)}
            ag["piezas_set"] |= pz
            ag["piezas"]["/".join(sorted(x.upper() for x in pz)) or "?"] += tok
            pasos, _ = analizar(p)
            for x in pasos:
                if ts(x[3]) and desde <= ts(x[3]) < hasta:
                    for c in x[2]:
                        ag["cat"][c] += x[0] / len(x[2])
        else:
            raw = p.read_text(encoding="utf-8", errors="replace")
            if not (junto["rx_mencion"].search(raw) or junto["rx_mencion_viejo"].search(raw)):
                continue                            # la sesión nunca nombra la tanda
            pc, pcat, msgs = coordinador(p, junto, desde, hasta)
            if not msgs:
                continue
            co["sesiones"] += 1
            co["ids"].append(tr["sesion"][:8])
            co["msgs"] += msgs
            for k, v in pc.items():
                co["clase"][k] += v
            for k, v in pcat.items():
                co["cat"][k] += v
    ag["u"], co["u"] = TC.unidades(ag["msgs"]), TC.unidades(co["msgs"])
    # campos de siempre (los lee piloto_tokens y el registro): tok = CRUDO, eq, pasos
    ag.update(tok=ag["u"]["crudo"], eq=ag["u"]["eq"], pasos=ag["u"]["pasos"])
    co.update(tok=co["u"]["crudo"], eq=co["u"]["eq"], n=co["u"]["pasos"])
    return ag, co


def pct(d, tot):
    return " · ".join(f"{k} {v / 1e6:.1f} M ({100 * v / tot:.0f} %)" for k, v in sorted(d.items(), key=lambda kv: -kv[1])) if tot else "—"


def informe(nombre, desde, hasta, ag, co, piezas_n=None):
    tot = ag["tok"] + co["tok"]
    eq, eqm = ag["u"]["eq"] + co["u"]["eq"], ag["u"]["eq_modelo"] + co["u"]["eq_modelo"]
    n = piezas_n or len(ag["piezas_set"]) or len([k for k in ag["piezas"] if k != "?"]) or 1
    L = [f"# {nombre} — costo de EDICIÓN en tokens de Claude ({desde:%d-%m %H:%M} → {hasta:%d-%m %H:%M})", "",
         f"**TOTAL {tot / 1e6:.1f} M tokens** (eq {eq / 1e6:.1f} M · eq_modelo {eqm / 1e6:.1f} M) · {n} piezas → **{tot / n / 1e6:.1f} M por pieza**", "",
         f"- AGENTES: {ag['tok'] / 1e6:.1f} M (eq {ag['eq'] / 1e6:.1f} M · eq_modelo {ag['u']['eq_modelo'] / 1e6:.1f} M) · {ag['n']} agentes · {ag['pasos']} pasos",
         f"  - unidades: {fmt_u(ag['u'])}",
         f"  - por modelo: {fmt_modelos(ag['u'])}",
         f"  - piezas ({len(ag['piezas_set'])} distintas: {', '.join(sorted(ag['piezas_set'])) or '—'}) · tokens por pieza: "
         + " · ".join(f"{k} {v / 1e6:.1f}" for k, v in sorted(ag["piezas"].items())),
         f"  - en qué: {pct(ag['cat'], ag['tok'])}",
         f"- COORDINADOR: {co['tok'] / 1e6:.1f} M (eq {co['eq'] / 1e6:.1f} M · eq_modelo {co['u']['eq_modelo'] / 1e6:.1f} M) · {co['sesiones']} sesiones · {co['n']} pasos",
         f"  - unidades: {fmt_u(co['u'])}",
         f"  - por modelo: {fmt_modelos(co['u'])}",
         f"  - sesiones: {', '.join(co['ids']) or '—'} · ventana {desde:%Y-%m-%d %H:%M} → {hasta:%Y-%m-%d %H:%M}",
         f"  - por pedido: {pct(co['clase'], co['tok'])}",
         f"  - en qué: {pct(co['cat'], co['tok'])}", "",
         "Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 "
         "y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).",
         "Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y "
         "render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas."]
    return "\n".join(L)


def cierre_extras(info, tanda, seco):
    """Al cerrar: tiempos por paso de la tanda + piloto del plan de tokens. NUNCA rompen el cierre (si fallan, avisan)."""
    nombre_t = info["clave"] or tanda
    cmds = [("tiempos por paso", [sys.executable, str(RAIZ / "scripts/estado/tiempos_procesos.py"), nombre_t, "--md"]),
            ("piloto plan de tokens", [sys.executable, str(Path(__file__).with_name("piloto_tokens.py")), tanda]),
            # 24-10 (§28): AVISO de autoría — quién tocó gates/cierre/motor + git diff --stat de esas rutas (nunca rojo)
            ("autoría del sistema", [sys.executable, str(RAIZ / "scripts/sistema/autoria_sistema.py")])]
    for rotulo, cmd in cmds:
        print(f"\n--- {rotulo} ---")
        if seco:
            print("(--seco-cierre) ejecutaría: " + " ".join(cmd[1:]))
            continue
        try:
            pr = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120,
                                cwd=str(RAIZ), creationflags=SIN_VENTANA)
            out = (pr.stdout or pr.stderr or "sin salida").strip().split("\n")
            print("\n".join(out[:5] if "piloto" in rotulo else (out[:30] if "autoría" in rotulo else out[-3:])) + (f"\n(rc {pr.returncode})" if pr.returncode else ""))
        except Exception as e:  # noqa: BLE001
            print(f"(aviso: {rotulo} no corrió: {e}; el cierre quedó bien)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda", help="H61 · FOUNDER-H61-RENOVADA-5 (nombre EXACTO de la carpeta; «FOUNDER-H60» es ambiguo)")
    ap.add_argument("--inicio", action="store_true", help="registra el comienzo de la edición de la tanda (ahora)")
    ap.add_argument("--cerrar", action="store_true", help="mide, guarda el informe y registra el cierre")
    ap.add_argument("--desde", help="«AAAA-MM-DD HH:MM» hora local")
    ap.add_argument("--hasta", help="«AAAA-MM-DD HH:MM» hora local (default: ahora)")
    ap.add_argument("--piezas", type=int, help="cantidad de piezas (si no, los adN/cN distintos que nombran los agentes)")
    ap.add_argument("--con", action="append", default=[], metavar="TANDA",
                    help="medir JUNTAS tandas editadas en la misma sesión (el coordinador se cuenta una vez); sólo informa, no con --cerrar")
    ap.add_argument("--seco-cierre", action="store_true", help="con --cerrar: muestra qué correría (tiempos, piloto) sin ejecutarlo")
    a = ap.parse_args()
    info = info_tanda(a.tanda)
    con = [info_tanda(x) for x in a.con]
    if con and a.cerrar:
        sys.exit("--con sólo informa (el registro es de UNA tanda): corré cada una con su ventana para --cerrar")
    tanda = info["arch"] + "".join("+" + c["arch"] for c in con)
    if con:
        info["ambiguo"] = info["ambiguo"] or any(c["ambiguo"] for c in con)
    if info["ambiguo"] and not a.desde:
        sys.exit(f"{a.tanda}: nombre AMBIGUO (matchea varias carpetas {info['prefijo']}-*). Pedí el nombre exacto de la carpeta "
                 f"(p. ej. FOUNDER-H60-RENOVADA-7) o una ventana: --desde \"AAAA-MM-DD HH:MM\" --hasta \"AAAA-MM-DD HH:MM\"")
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
    desde = (parse_dt(a.desde) if a.desde else
             dt.datetime.fromisoformat(r["inicio"]) - dt.timedelta(hours=3) if r.get("inicio") else None)
    if not desde:   # 19-10: FOUNDER/H<NN> nunca pasan por `--inicio` → inicio inferido = la _FICHA.md más vieja de la tanda (-3 h)
        try:
            if info["clave"]:
                dirs = [TN.dl_dir(info["clave"])]
            else:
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
    hasta = parse_dt(a.hasta) if a.hasta else ahora
    ag, co = medir(info, desde, hasta, con)
    txt = informe(tanda, desde, hasta, ag, co, a.piezas)
    print(txt)
    # ⚠ ALARMA DE CERO: una tanda con entregables NO puede costar 0 (H61 dio «0,0 M» por no ver los agentes de workflow)
    ent = [e for i in [info] + con for e in entregables(i)]
    if ent and (ag["pasos"] + co["n"] == 0 or ag["tok"] + co["tok"] == 0):
        print(f"\n⚠ CERO SOSPECHOSO: {tanda} tiene entregables ({'; '.join(ent)}) pero el medidor da 0 pasos / 0 tokens "
              f"en {desde:%Y-%m-%d %H:%M} → {hasta:%Y-%m-%d %H:%M}. NO se guarda nada. Revisar la ventana (--desde/--hasta) o el nombre de la tanda.")
        sys.exit(2)
    for quien, x, pasos in (("agentes", ag, ag["pasos"]), ("coordinador", co, co["n"])):
        if not pasos:
            print(f"(aviso: {quien} en 0 pasos en esta ventana{' — ¿ventana corta?' if quien == 'agentes' else ': ninguna sesión principal nombra la tanda ahí'})")
    if a.cerrar:
        out = COSTOS / f"{tanda}-costo-edicion.md"
        if a.seco_cierre:   # 28-10 (#74): el modo «ver sin escribir» escribía el informe y el registro igual
            print(f"\n(--seco-cierre) NO se escribe {out.name} ni se cierra el registro de {tanda}")
            cierre_extras(info, tanda, True)
            return
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(txt + "\n", encoding="utf-8")
        r.update(cierre=ahora.isoformat(sep=" "), total_M=round((ag["tok"] + co["tok"]) / 1e6, 1),
                 agentes_M=round(ag["tok"] / 1e6, 1), coordinador_M=round(co["tok"] / 1e6, 1),
                 # campos NUEVOS (24-10): las 3 unidades, pasos, piezas y ventana; los de arriba no cambian de nombre
                 ventana=[f"{desde:%Y-%m-%d %H:%M}", f"{hasta:%Y-%m-%d %H:%M}"],
                 agentes_u=u_json(ag["u"]), coordinador_u=u_json(co["u"]),
                 piezas_n=a.piezas or len(ag["piezas_set"]), piezas=sorted(ag["piezas_set"]),
                 total_crudo=ag["u"]["crudo"] + co["u"]["crudo"], total_eq=round(ag["u"]["eq"] + co["u"]["eq"]),
                 total_eq_modelo=round(ag["u"]["eq_modelo"] + co["u"]["eq_modelo"]),
                 total_pasos=ag["pasos"] + co["n"])
        reg[tanda] = r
        REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            rel = out.relative_to(RAIZ)
        except ValueError:
            rel = out
        print(f"\nguardado: {rel} · registro cerrado")
        # (09-10) piloto del plan de tokens + (24-10) tiempos por paso de la tanda; nunca rompen el cierre
        cierre_extras(info, tanda, a.seco_cierre)


if __name__ == "__main__":
    main()
