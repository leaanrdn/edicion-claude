# -*- coding: utf-8 -*-
"""PISO DE CONTEXTO: registro automatico + veredicto con ACCION (Leandro 09-10: «lo que necesites
registrar dejalo sistematizado para que se registre y que se debe hacer con ello»).

Por que existe: el costo es PASOS x CONTEXTO. El 09-10 se aplico el «plan de tokens» (CLAUDE.md
100 -> 11,8 KB, editor.md podado, 8 plugins knowledge-work apagados, cortes nuevos en
control_contexto.py). Faltaba medir si el PISO (contexto del 1.er paso de cada sesion) bajo de verdad
y que cada medicion diga QUE HACER. Esto lo mide en el DISCO (los transcripts .jsonl), 0 tokens.

BASE medida 09-10 (5-7 dias): main 108 k · editor 98 k · general-purpose 91 k · Explore 29 k.
OBJETIVO del piso: <= 55 k. Edicion por pieza: R70 16,2 M, R71 23,9 M; objetivo 9-13 M.

Como se detecta que los plugins SIGUEN cargados: cada transcript trae un adjunto `skill_listing`
(`skillCount`, `names`, `content`) = la lista de skills que el modelo ve. Si trae `sales:*`,
`finance:*` etc. despues del corte del plan, los plugins no se apagaron (el `enabledPlugins` del
proyecto no alcanza: se apagan en claude.ai > Settings > Plugins, lo hace Leandro). Los
subagentes tambien traen su `skill_listing`.

Transcripts: ~/.claude/projects/c--Users-user-Downloads-EdicionClaude/*.jsonl (main) y
**/subagents/*.jsonl (agentes; tipo en el .meta.json gemelo, clave agentType). Lectura INCREMENTAL:
analisis/_costos/piso-contexto.json guarda archivo -> (mtime, size, registro); solo se relee lo
nuevo o crecido.

Uso:
  python scripts/analisis/piso_contexto.py                  informe corto (<= 25 lineas)
  python scripts/analisis/piso_contexto.py --registrar      escanea lo nuevo y guarda el dia (idempotente)
  python scripts/analisis/piso_contexto.py --veredicto      SOLO los avisos vigentes de la ultima registracion
  python scripts/analisis/piso_contexto.py --desde 2026-10-02
Lo lanza solo .claude/hooks/registro_tokens.py (SessionStart) una vez por dia.
"""
import argparse
import datetime as dt
import glob
import json
import os
import statistics
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, "scripts", "comun"))
import transcripts_claude as TC
TRANSCRIPTS = os.path.expanduser("~/.claude/projects/c--Users-user-Downloads-EdicionClaude")
ESTADO = os.path.join(RAIZ, "analisis", "_costos", "piso-contexto.json")
CLAUDE_MD = os.path.join(RAIZ, "CLAUDE.md")

# ── UMBRALES (un solo lugar) ─────────────────────────────────────────────────────────────────
OBJ_PISO = 55_000                      # objetivo del contexto del 1.er paso
BASE = {"main": 108_000, "editor": 98_000, "general-purpose": 91_000, "Explore": 29_000}
TOPE_CLAUDE_MD = 20_000                # bytes
CORTE_PASO = 150_000                   # contexto por paso que se cuenta como «pesado»
MIN_MUESTRA = 3                        # sesiones minimas del tipo para dar veredicto
PLUGINS = ("sales", "finance", "marketing", "data", "product-management", "productivity",
           "design", "engineering")
# sesiones que empiezan despues de esto ya deberian traer el plan aplicado (hora local)
CORTE_PLAN = dt.datetime(2026, 10, 9, 0, 50).astimezone()
TIPOS = ("main", "editor", "general-purpose", "Explore")


def _k(n):
    return "-" if n is None else "%d k" % round(n / 1000)


def _ts(s):
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone()
    except Exception:
        return None


def leer_sesion(ruta, tipo):
    """Un transcript -> registro compacto (o None si no tiene pasos)."""
    pasos = {}          # message.id -> (ctx, out, model)
    orden = []
    primera = None
    skills = None
    with open(ruta, encoding="utf-8", errors="replace") as f:
        for linea in f:
            esta = '"assistant"' in linea and '"usage"' in linea
            sk = '"skill_listing"' in linea
            if not (esta or sk):
                continue
            try:
                d = json.loads(linea)
            except Exception:
                continue
            if sk and skills is None:
                a = d.get("attachment") or {}
                if a.get("type") == "skill_listing":
                    nombres = a.get("names") or []
                    cont = a.get("content") or ""
                    if nombres and isinstance(nombres[0], str):
                        plug = sum(1 for n in nombres if n.split(":")[0] in PLUGINS and ":" in n)
                    else:
                        plug = sum(cont.count("- %s:" % p) for p in PLUGINS)
                    skills = {"n": a.get("skillCount") or len(nombres), "plug": plug,
                              "bytes": len(cont)}
                continue
            if d.get("type") != "assistant":
                continue
            m = d.get("message") or {}
            u = m.get("usage") or {}
            if not u:
                continue
            mid = m.get("id") or d.get("uuid")
            ctx = ((u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0)
                   + (u.get("cache_creation_input_tokens") or 0))
            if mid not in pasos:
                orden.append(mid)
            pasos[mid] = (ctx, u.get("output_tokens") or 0, m.get("model") or "")
            if primera is None:
                primera = d.get("timestamp")
    if not orden:
        return None
    ctxs = [pasos[i][0] for i in orden]
    modelos = {}
    for i in orden:
        mo = pasos[i][2]
        if mo and not mo.startswith("<"):
            modelos[mo] = modelos.get(mo, 0) + 1
    t = _ts(primera) if primera else None
    return {
        "tipo": tipo, "ini": t.isoformat() if t else None,
        "dia": t.strftime("%Y-%m-%d") if t else None,
        "pasos": len(ctxs), "ctx1": ctxs[0], "ctx_prom": int(sum(ctxs) / len(ctxs)),
        "pesados": sum(1 for c in ctxs if c > CORTE_PASO),
        "tok": sum(ctxs) + sum(pasos[i][1] for i in orden),
        "modelos": modelos, "skills": skills,
    }


def listar_archivos():
    """(ruta, tipo) de todos los transcripts."""
    out = []
    # 24-10: iter_transcripts ve también <sesion>/subagents/workflows/wf_*/ (el glob viejo no bajaba a esa carpeta)
    for tr in TC.iter_transcripts(TRANSCRIPTS):
        if tr["tipo"] == "coordinador":
            out.append((str(tr["path"]), "main"))
        else:
            out.append((str(tr["path"]), tr["meta"].get("agentType") or "otros"))
    return out


def cargar():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            e = json.load(f)
    except Exception:
        e = {}
    e.setdefault("archivos", {})
    e.setdefault("dias", {})
    return e


def guardar(e):
    os.makedirs(os.path.dirname(ESTADO), exist_ok=True)
    tmp = ESTADO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(e, f, ensure_ascii=True, separators=(",", ":"))
    os.replace(tmp, ESTADO)


def escanear(e, desde):
    """Actualiza e['archivos'] solo con lo nuevo/crecido. Devuelve cuantos releyo."""
    n = 0
    corte_mtime = dt.datetime.combine(desde, dt.time.min).timestamp() - 86400
    for ruta, tipo in listar_archivos():
        try:
            st = os.stat(ruta)
        except OSError:
            continue
        if st.st_mtime < corte_mtime:
            continue
        rel = os.path.relpath(ruta, TRANSCRIPTS)
        previo = e["archivos"].get(rel)
        if previo and previo["mtime"] == st.st_mtime and previo["size"] == st.st_size:
            continue
        try:
            rec = leer_sesion(ruta, tipo)
        except Exception as ex:  # un transcript roto no corta el resto
            rec = None
            sys.stderr.write("aviso: %s: %s\n" % (rel, ex))
        e["archivos"][rel] = {"mtime": st.st_mtime, "size": st.st_size, "rec": rec}
        n += 1
    return n


def sesiones(e, desde, hasta=None):
    out = []
    for v in e["archivos"].values():
        r = v.get("rec")
        if not r or not r["dia"]:
            continue
        if r["dia"] < desde.isoformat():
            continue
        if hasta and r["dia"] > hasta.isoformat():
            continue
        out.append(r)
    return out


def p90(xs):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(0.9 * (len(xs) - 1))))]


def resumen(ses):
    """Agrega por tipo."""
    por = {}
    for r in ses:
        por.setdefault(r["tipo"], []).append(r)
    res = {}
    for t, rs in por.items():
        pasos = [r["pasos"] for r in rs]
        npas = sum(pasos)
        modelos = {}
        for r in rs:
            for m, c in r["modelos"].items():
                modelos[m] = modelos.get(m, 0) + c
        res[t] = {
            "n": len(rs), "ctx1": int(statistics.median(r["ctx1"] for r in rs)),
            "pasos_med": int(statistics.median(pasos)), "pasos_p90": p90(pasos),
            "ctx_prom": int(sum(r["ctx_prom"] * r["pasos"] for r in rs) / max(1, npas)),
            "pct_pesados": 100.0 * sum(r["pesados"] for r in rs) / max(1, npas),
            "tok": sum(r["tok"] for r in rs), "modelos": modelos,
        }
    return res


def veredictos(e, hoy):
    """Lista de (nivel, texto): nivel 'W' (aviso con accion) u 'OK'."""
    v = []
    post = [r for r in sesiones(e, CORTE_PLAN.date()) if r["ini"] and _ts(r["ini"]) >= CORTE_PLAN]
    por_post = resumen(post)
    # 1) plugins que siguen cargados
    con_skills = [r for r in post if r["skills"]]
    if len(con_skills) >= MIN_MUESTRA:
        carg = [r for r in con_skills if r["skills"]["plug"] > 0]
        if carg:
            n_plug = max(r["skills"]["plug"] for r in carg)
            v.append(("W", "plugins SIGUEN cargados: %d/%d sesiones posteriores al plan traen %d skills "
                      "sales:/finance:/... en su lista -> el enabledPlugins del proyecto no alcanza; "
                      "Leandro los apaga en claude.ai > Settings > Plugins (o /plugin en Claude Code)."
                      % (len(carg), len(con_skills), n_plug)))
        else:
            v.append(("OK", "plugins apagados: 0 skills de plugins en %d sesiones nuevas" % len(con_skills)))
    else:
        v.append(("OK", "plugins: sin muestra (%d sesiones con lista de skills tras el plan)" % len(con_skills)))
    # 2) piso por tipo
    for t in TIPOS:
        r = por_post.get(t)
        if not r or r["n"] < MIN_MUESTRA:
            v.append(("OK", "piso %s: sin muestra (n=%d tras el plan)" % (t, r["n"] if r else 0)))
            continue
        base = BASE.get(t)
        if t == "Explore" and r["ctx1"] <= OBJ_PISO:
            continue
        if r["ctx1"] > OBJ_PISO:
            cola = ""
            if t == "main":
                cola = " -> mirar CLAUDE.md/recordatorio/memoria (python scripts/sistema/indice_claude.py) y la lista de skills"
            elif t == "editor":
                cola = " -> podar .claude/agents/editor.md y la ficha_pieza; revisar si la lista de skills trae plugins"
            else:
                cola = " -> brief mas corto y agente con tools acotadas; revisar la lista de skills"
            v.append(("W", "piso %s %s > %s (base %s, n=%d)%s"
                      % (t, _k(r["ctx1"]), _k(OBJ_PISO), _k(base), r["n"], cola)))
        else:
            v.append(("OK", "piso %s %s (base %s, %+d %%)"
                      % (t, _k(r["ctx1"]), _k(base), round(100 * (r["ctx1"] - base) / base))))
        if r["pct_pesados"] > 25 and r["pasos_med"] >= 20:
            v.append(("W", "%s: %.0f %% de los pasos > %s -> cortar antes (control_contexto.py) o dividir la tarea"
                      % (t, r["pct_pesados"], _k(CORTE_PASO))))
    # 3) agentes en Opus (regla «agentes = Sonnet»); se mira toda la ventana de 7 dias
    sem = sesiones(e, hoy - dt.timedelta(days=2))  # 3 dias: un aviso viejo no debe quedar para siempre
    opus = {}
    for r in sem:
        if r["tipo"] in ("main", "Explore"):
            continue
        n = sum(c for m, c in r["modelos"].items() if "opus" in m.lower())
        if n:
            o = opus.setdefault(r["tipo"], [0, 0])
            o[0] += 1
            o[1] += r["tok"]
    for t, (ns, tok) in opus.items():
        v.append(("W", "agente %s corrio en Opus: %d sesiones, %.1f M -> falta model:\"sonnet\" en el Agent() "
                  "(regla agentes = Sonnet; no hace falta que lo haga Leandro)" % (t, ns, tok / 1e6)))
    # 4) CLAUDE.md
    try:
        tam = os.path.getsize(CLAUDE_MD)
        if tam > TOPE_CLAUDE_MD:
            v.append(("W", "CLAUDE.md %.1f KB > %d KB -> python scripts/sistema/indice_claude.py y podar a reglas/"
                      % (tam / 1000, TOPE_CLAUDE_MD // 1000)))
        else:
            v.append(("OK", "CLAUDE.md %.1f KB (tope %d KB)" % (tam / 1000, TOPE_CLAUDE_MD // 1000)))
    except OSError:
        pass
    return v


def informe(e, desde, hoy):
    ses = sesiones(e, desde)
    res = resumen(ses)
    L = ["PISO DE CONTEXTO %s..%s (%d sesiones; objetivo <= %s; plan aplicado %s)"
         % (desde, hoy, len(ses), _k(OBJ_PISO), CORTE_PLAN.strftime("%d-%m %H:%M"))]
    L.append("%-16s %4s %8s %8s %9s %8s %7s %8s  %s" % ("tipo", "n", "1.er paso", "base", "pasos m/p90",
                                                       "ctx prom", ">150k", "M tok", "modelo"))
    otros = [t for t in res if t not in TIPOS]
    for t in list(TIPOS) + otros:
        r = res.get(t)
        if not r:
            continue
        mo = max(r["modelos"], key=r["modelos"].get).replace("claude-", "") if r["modelos"] else "-"
        L.append("%-16s %4d %8s %8s %4d/%-4d %8s %6.0f%% %8.1f  %s" % (
            t, r["n"], _k(r["ctx1"]), _k(BASE.get(t)), r["pasos_med"], r["pasos_p90"],
            _k(r["ctx_prom"]), r["pct_pesados"], r["tok"] / 1e6, mo))
    L.append("por dia (n / 1.er paso mediano):  main · editor · general-purpose")
    d = desde
    while d <= hoy:
        dd = [r for r in ses if r["dia"] == d.isoformat()]
        if dd:
            cols = []
            for t in ("main", "editor", "general-purpose"):
                xs = [r["ctx1"] for r in dd if r["tipo"] == t]
                cols.append("%2d/%-6s" % (len(xs), _k(statistics.median(xs)) if xs else "-"))
            L.append("  %s  %s" % (d.strftime("%d-%m"), " ".join(cols)))
        d += dt.timedelta(days=1)
    pl = [r["skills"]["plug"] for r in ses if r["skills"]]
    sk = [r["skills"]["n"] for r in ses if r["skills"]]
    if sk:
        L.append("skills en la lista: mediana %d (de plugins: mediana %d, max %d)"
                 % (statistics.median(sk), statistics.median(pl), max(pl)))
    for nivel, txt in veredictos(e, hoy):
        L.append(("AVISO " if nivel == "W" else "ok    ") + txt)
    return L[:40]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--registrar", action="store_true")
    ap.add_argument("--veredicto", action="store_true")
    ap.add_argument("--desde", help="AAAA-MM-DD (default: hoy-6)")
    a = ap.parse_args()
    hoy = dt.date.today()
    desde = dt.date.fromisoformat(a.desde) if a.desde else hoy - dt.timedelta(days=6)

    if a.veredicto:
        e = cargar()
        for avisos in e.get("avisos", []):
            print(avisos)
        return
    e = cargar()
    if a.registrar or not e["archivos"]:
        # primera vez: desde la base (02-10) para que el informe tenga con que comparar
        d0 = min(desde, dt.date(2026, 10, 2)) if not e["archivos"] else desde
        n = escanear(e, d0)
        ses = sesiones(e, d0)
        e["dias"][hoy.isoformat()] = {"sesiones": len(ses), "por_tipo": resumen(ses)}
        e["registrado"] = hoy.isoformat()
        e["avisos"] = [t for nv, t in veredictos(e, hoy) if nv == "W"]
        guardar(e)
        print("registrado %s: %d transcripts releidos" % (hoy, n))
    else:
        n = escanear(e, desde)
        if n:
            guardar(e)
    for l in informe(e, desde, hoy):
        print(l)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
