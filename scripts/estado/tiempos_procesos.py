"""tiempos_procesos.py — cuánto TARDÓ cada PASO de edición de una tanda, por pieza, EDICIÓN y CORRECCIÓN aparte (0 tokens).

Leandro 20-10: «necesito SI O SI se registren los tiempos de CADA PROCESO en la próxima renovada».
Leandro 21-10: «separalo por pasos, y aparte los tiempos por corrección».
Fuentes (se escriben SOLAS, nadie tiene que acordarse):
  · analisis/_tiempos/procesos.jsonl  ← recordatorio automático `.claude/hooks/registro_tiempos.py`
      (cada comando de coordinador y agentes + cada agente entero al terminar, con su [TAREA: TIPO · …])
  · <tanda>/_logs/_tiempos_pasos.jsonl ← editar.py (cada paso interno EXACTO: build, subs, cartel, fx, cierre…)
  · --transcripts: tandas ANTERIORES al registro (H59/H60): reconstruye de los transcripts de los agentes.
    Ahí un `editar.py --desde X --hasta Y` es UN comando: se cuenta en el paso donde ARRANCA (X).

uso:
    python scripts/estado/tiempos_procesos.py H61            # informe
    python scripts/estado/tiempos_procesos.py H61 --md       # además escribe <tanda>/_TIEMPOS-PROCESOS.md
    python scripts/estado/tiempos_procesos.py H59 --transcripts 2026-10-20
    python scripts/estado/tiempos_procesos.py H61 --desde "2026-10-22 21:00" --hasta "2026-10-23 02:30"   # ventana

24-10 (auditoría): además de lo de arriba el informe trae (a) cuántos comandos FALLARON y cuánto tardaron (campos rc/fallo
del hook; las filas viejas no los tienen y cuentan como bien), (b) las esperas de GPU/Whisper de
`analisis/_tiempos/gpu_esperas.jsonl`, (c) los pasos de `_tiempos_pasos.jsonl` que ningún comando registrado cubre y
(d) «sin atribuir» = reloj de la tanda − lo cubierto por comandos/pasos (ver `sin_atribuir`). Los agentes de workflow
(`<sesion>/subagents/workflows/wf_*/`) se leen por `scripts/comun/transcripts_claude.py`; las carpetas con alias
(FOUNDER-H60-RENOVADA-4 = H59) se atribuyen a la H que usa Leandro (`tanda_nombre.ALIAS_CARPETA`).
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
import tanda_nombre as TN
import transcripts_claude as TC

DOWN = RAIZ.parent
LOG = RAIZ / "analisis" / "_tiempos" / "procesos.jsonl"
GPU_LOG = RAIZ / "analisis" / "_tiempos" / "gpu_esperas.jsonl"
TRANSCRIPTS = TC.BASE
HUECO = timedelta(minutes=30)       # una pausa mayor corta el «reloj de la tanda» (Leandro no estaba / se paró)
VENTANA = [None, None]              # --desde / --hasta (naive, hora local)
TRAMOS = []                         # tramos de actividad de la última corrida (para ubicar esperas de GPU sin tanda)
RE_TOK = re.compile(r"(?<![A-Za-z0-9])(?:FOUNDER-)?[HR]\d{2,3}(?!\d)(?:-(?!CRUDOS\b)[A-Za-z0-9]+)*", re.I)

# Pasos en el orden de la edición. Cada proceso cae en UNO (el primero que matchea).
PASOS = [
    ("Preparar (transcribir, mapear, ficha, tomas)", r"^(transcrib|mapear|ficha|prellenar|tomas_|inicio_de_toma|fin_de_toma|"
     r"intentos|voz_|aislar|plan_|armar_job|anclar|aire_bloques|editar (inicio|listar|transcribir|qa_clips|job|armar|anclar))"),
    ("Recorte / croma / verdes", r"^(matte|recomponer_verdes|recortar|croma|marco_pip|verdes)"),
    ("Elegir y colocar b-roll", r"^(elegir_broll|broll|plan_broll|snap_broll|huecos_broll|sonido_broll|insert_|hoja_broll|bordes_broll)"),
    ("Build (armar el video)", r"^editar (build|qa_build|split)|^(build|split_)"),
    ("Subtítulos", r"^editar (subs|qa_subs)|^(subs|sub_|caja_sub|ocultar_sub)"),
    ("Cartel y textos", r"^editar cartel|^(cartel|texto_pantalla|iconos|card_|cards_|placas|rotulo|flecha|pegar_comentario|lista_carteles|tamano_texto)"),
    ("FX (zoom, luz, música, sonido)", r"^editar fx|^(fx_pass|musica|elegir_musica|congelar|tono|pausa_sfx|sfx|zoom|ruido)"),
    ("Cierre (controles finales)", r"^editar (cierre|qa_final|etapa|test_cortes|diagnostico_rojo)|^(cierre_pieza|etapa_pieza|qa_|texto_vs_cara|costura|micro_plano|"
     r"cuadro_intruso|coherencia|verificar|leer_entregable|subs_vs_guion|broll_reuso|capa_vs|cartel_hook)"),
    ("Mirar cuadros (Gemma/Gemini)", r"^leer_frames"),
    ("Corrección por ventana", r"^parche_"),
    ("Hook + cuerpo (completos)", r"^(hook_mas_cuerpo|pegar_hook|rearmar_hook|final_sinmusica)"),
    ("Entregar / preview / Drive", r"^(entregar|preview_con_sonido|servir_cors|estado_reno|cola_actualizar)"),
]
OTROS = "Comandos sueltos (ls, ffprobe, leer, medir a mano)"


def paso_de(proceso):
    for nombre, pat in PASOS:
        if re.search(pat, proceso):
            return nombre
    return OTROS


def mins(s):
    return f"{s / 60:.0f} min" if s >= 90 else (f"{s / 60:.1f} min" if s >= 60 else f"{s:.0f} s")


def tipo_de(tarea):
    m = re.search(r"TAREA:\s*(\w+)", tarea or "")
    t = (m.group(1).upper() if m else "OTRA")
    return {"EDICION": "EDICIÓN", "CORRECCION": "CORRECCIÓN"}.get(t, t)


def nombre_proceso(cmd):
    cmd = re.sub(r"^\s*cd\s+\S+\s*(&&|;)\s*", "", cmd)
    m = re.search(r"([\w-]+)\.py\b", cmd)
    if not m:
        return (cmd.split() or ["?"])[0]
    nombre = m.group(1)
    if nombre == "editar":
        s = re.search(r"--solo\s+(\S+)", cmd)
        d = re.search(r"--desde\s+(\S+)", cmd)
        return f"editar {s.group(1) if s else d.group(1) if d else 'inicio'}"
    return nombre


def pertenece(t, texto):
    """¿el texto (comando, rótulo, nombre de carpeta) nombra la tanda `t`? Un nombre con alias
    (FOUNDER-H60-RENOVADA-4 = H59) cuenta SÓLO para la H de Leandro, no para la H que dice su nombre."""
    T = t.upper()
    for tok in RE_TOK.findall(texto or ""):
        if tok.upper() == T:
            return True
        al = TN.alias_carpeta(tok)
        if al:
            if al.upper() == T:
                return True
            continue
        if re.search(rf"(^|-){re.escape(T)}(-|$)", tok, re.I):
            return True
    return False


def carpetas_tanda(t):
    return [d for base in (DOWN, DOWN / "FOUNDER") if base.exists()
            for d in base.iterdir() if d.is_dir() and pertenece(t, d.name) and not d.name.endswith("CRUDOS")]


def a_dt(s):
    """'2026-10-23 00:54:35' (hora local, la que escriben el hook y editar.py) -> datetime naive; None si no parsea."""
    try:
        return datetime.strptime(str(s)[:19], "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None


def en_ventana(ini):
    if ini is None:
        return True
    return not ((VENTANA[0] and ini < VENTANA[0]) or (VENTANA[1] and ini >= VENTANA[1]))


def es_fallo(f):
    """Filas nuevas del hook: `fallo` True / `rc` != 0. Las viejas no traen ninguno de los dos -> no fallaron."""
    return bool(f.get("fallo")) or (f.get("rc") not in (None, 0))


def union(iv, hueco=timedelta(0)):
    """Une intervalos (ini, fin); `hueco` > 0 junta también los que quedan a menos de esa distancia."""
    out = []
    for a, b in sorted(x for x in iv if x[0] and x[1] and x[1] >= x[0]):
        if out and a <= out[-1][1] + hueco:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def largo(iv):
    return sum((b - a).total_seconds() for a, b in iv)


def leer_jsonl(p):
    out = []
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(ln))
            except Exception:
                pass
    return out


class Datos(defaultdict):
    """datos[tipo][pieza] = {"reloj": seg de agentes, "agentes": n, "pasos": {paso: [veces, seg]}, "fallos": [n, seg]}
    + lo que no es por tipo/pieza: intervalos (comandos/pasos cubiertos), agentes_iv, fallos_por_proceso, gpu, sin_comando."""
    def __init__(self):
        super().__init__(lambda: defaultdict(lambda: {"reloj": 0.0, "agentes": 0, "fallos": [0, 0.0], "rojos": [0, 0.0],
                                                      "pasos": defaultdict(lambda: [0, 0.0])}))
        self.intervalos, self.agentes_iv = [], []
        self.fallos_por_proceso = defaultdict(lambda: [0, 0.0])
        self.gpu = defaultdict(lambda: [0, 0.0])          # (pieza, motivo) -> [n, seg]
        self.gpu_ventana = 0                              # esperas sin tanda explícita, ubicadas por hora
        self.sin_comando = [0, 0.0]


def nuevo():
    return Datos()


def sumar(datos, tipo, pieza, proceso, seg, ini=None, fin=None, fallo=False):
    q = datos[tipo][pieza]["pasos"][paso_de(proceso)]
    q[0] += 1
    q[1] += seg
    if fallo:
        fl = datos[tipo][pieza]["fallos"]
        fl[0] += 1
        fl[1] += seg
        pf = datos.fallos_por_proceso[proceso]
        pf[0] += 1
        pf[1] += seg
    if ini and fin:
        datos.intervalos.append((ini, fin))


_AGENTES = {}


def _agente_wf(aid):
    """Transcript del agente por su id (los de workflow no dejan la [TAREA:] en la fila del hook: el rótulo queda
    detrás del preámbulo del harness y el hook corta a 160 car.). Mapa armado UNA vez."""
    if not _AGENTES:
        _AGENTES["_"] = None
        for tr in TC.iter_transcripts():
            if tr["agent_id"]:
                _AGENTES[tr["agent_id"]] = tr["path"]
    return _AGENTES.get(aid)


def rotulo_agente(a):
    """(texto del rótulo, pieza) de una fila `tipo: agente` del registro; resuelve los agentes de workflow."""
    txt, pz = a.get("proceso") or "", a.get("pieza")
    if txt.startswith("[Workflow harness"):
        p = _agente_wf(a.get("agente"))
        if p:
            tipo, pieza = TC.tarea(p)
            txt = f"[TAREA: {tipo} · {pieza}]" if tipo else TC.pedido_inicial(p)[:160]
            ps = TC.piezas([pieza or ""])
            pz = pz or (next(iter(ps)) if len(ps) == 1 else None)
    return txt, pz


def de_registro(t):
    filas = leer_jsonl(LOG)
    datos = nuevo()
    agentes, rot = {}, {}
    for f in filas:
        if f.get("tipo") != "agente" or not en_ventana(a_dt(f.get("ini"))):
            continue
        r = rotulo_agente(f)
        if pertenece(t, r[0]) or pertenece(t, f.get("tanda")):    # un agente reanudado deja 2 filas: vale la última QUE MATCHEA
            agentes[f["agente"]], rot[f["agente"]] = f, r
    for aid, a in agentes.items():
        txt, pz = rot[aid]
        d = datos[tipo_de(txt)][pz or "?"]
        d["reloj"] += a.get("seg") or 0
        d["agentes"] += 1
        datos.agentes_iv.append((a_dt(a.get("ini")), a_dt(a.get("fin"))))
    exactos = defaultdict(list)          # pasos exactos de editar.py, por pieza
    for d in carpetas_tanda(t):
        for f in leer_jsonl(d / "_logs" / "_tiempos_pasos.jsonl"):
            if en_ventana(a_dt(f.get("ini"))):
                exactos[f["pieza"]].append(f)
    usados = set()
    for f in filas:
        if f.get("tipo") != "comando" or not en_ventana(a_dt(f.get("ini"))):
            continue
        ag = agentes.get(f.get("agente"))
        if not (pertenece(t, (f.get("tanda") or "") + " " + (f.get("cmd") or "")) or ag):
            continue
        tipo = tipo_de(rot[f["agente"]][0]) if ag else "COORDINADOR"
        pz = f.get("pieza") or (rot[f["agente"]][1] if ag else None) or "?"
        fallo = es_fallo(f)
        i0, i1 = a_dt(f.get("ini")), a_dt(f.get("fin"))
        if f["proceso"].startswith("editar") and exactos.get(pz):
            # el comando editar.py se reparte en sus pasos exactos (los que cayeron dentro de su ventana)
            dentro = [e for e in exactos[pz] if f["ini"] <= e["ini"] <= f["fin"]]
            if dentro:
                for e in dentro:
                    usados.add(id(e))
                    sumar(datos, tipo, pz, "editar " + e["paso"], e.get("seg") or 0)
                    if es_fallo(e):
                        datos[tipo][pz]["rojos"][0] += 1
                        datos[tipo][pz]["rojos"][1] += e.get("seg") or 0
                datos.intervalos.append((i0, i1))
                if fallo:        # el comando entero salió con error: se cuenta una vez, aparte de sus pasos
                    fl = datos[tipo][pz]["fallos"]
                    fl[0] += 1
                    fl[1] += f.get("seg") or 0
                    pf = datos.fallos_por_proceso[f["proceso"]]
                    pf[0] += 1
                    pf[1] += f.get("seg") or 0
                continue
        sumar(datos, tipo, pz, f["proceso"], f.get("seg") or 0, i0, i1, fallo)
    # pasos de editar.py que ningún comando registrado cubre (corridas de otra sesión, hook apagado): también son tiempo
    for pz, lst in exactos.items():
        for e in lst:
            if id(e) in usados:
                continue
            i0, i1 = a_dt(e.get("ini")), a_dt(e.get("fin"))
            sumar(datos, "PASOS SIN COMANDO REGISTRADO", pz, "editar " + e["paso"], e.get("seg") or 0, i0, i1, es_fallo(e))
            datos.sin_comando[0] += 1
            datos.sin_comando[1] += e.get("seg") or 0
    de_gpu(t, datos)
    return datos


def de_gpu(t, datos):
    """Esperas de GPU/Whisper (`gpu_esperas.jsonl`: {ts = cuándo TERMINÓ la espera, espera_s, motivo, tanda, pieza}).
    Fila con tanda -> por nombre; sin tanda -> sólo si cae dentro de un tramo de actividad de esta tanda."""
    tramos = union(datos.intervalos + datos.agentes_iv, HUECO)
    for g in leer_jsonl(GPU_LOG):
        fin = a_dt(g.get("ts"))
        if not fin or not en_ventana(fin):
            continue
        if RE_TOK.search(g.get("tanda") or ""):
            if not pertenece(t, g["tanda"]):
                continue
        elif any(a <= fin <= b + timedelta(seconds=60) for a, b in tramos):
            datos.gpu_ventana += 1
        else:
            continue
        pz = (g.get("pieza") or "?") if re.match(r"^(ad|c)\d+$", g.get("pieza") or "", re.I) else "?"
        q = datos.gpu[(pz, g.get("motivo") or "?")]
        q[0] += 1
        q[1] += g.get("espera_s") or 0      # la espera ocurre DENTRO de un comando ya contado: no suma intervalos


def de_transcripts(t, dia):
    """Reconstruye de los transcripts de los agentes (también los de workflow: transcripts_claude.iter_transcripts).
    dia = 'AAAA-MM-DD' por mtime del archivo; con --desde el filtro es la ventana."""
    datos = nuevo()
    for tr in TC.iter_transcripts():
        p = tr["path"]
        if not TC.es_agente(p):
            continue
        mt = datetime.fromtimestamp(p.stat().st_mtime)
        if VENTANA[0]:
            if mt < VENTANA[0]:
                continue
        elif mt.strftime("%Y-%m-%d") != dia:
            continue
        ped = TC.pedido_inicial(p)          # sin el preámbulo del harness: la [TAREA:] y la tanda están en el pedido real
        if not pertenece(t, ped):
            continue
        tp, pieza = TC.tarea(p)
        tarea = f"TAREA: {tp}" if tp else ped[:80]
        ps = TC.piezas([pieza or ""])
        if len(ps) == 1:
            pz_ag = next(iter(ps))
        else:
            mp = re.search(rf"{re.escape(t)}\D[^\n]*?\b(ad\d+)", ped)
            pz_ag = mp.group(1) if mp else "varias"
        tipo = tipo_de(tarea)
        uses, ini, fin = {}, None, None
        for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                e = json.loads(ln)
            except Exception:
                continue
            if not e.get("timestamp"):
                continue
            ts = datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).astimezone()
            ini, fin = ini or ts, ts
            c = (e.get("message") or {}).get("content")
            if isinstance(c, str):
                continue
            for b in c or []:
                if b.get("type") == "tool_use" and b.get("name") in ("Bash", "PowerShell"):
                    uses[b["id"]] = (ts, b["input"].get("command", ""))
                elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                    t0, cmd = uses.pop(b["tool_use_id"])
                    n0 = t0.replace(tzinfo=None)
                    if not en_ventana(n0):
                        continue
                    sumar(datos, tipo, pz_ag, nombre_proceso(cmd), (ts - t0).total_seconds(),
                          n0, ts.replace(tzinfo=None), bool(b.get("is_error")))
        if ini and en_ventana(ini.replace(tzinfo=None)):      # el agente empezó dentro de la ventana
            d = datos[tipo][pz_ag]
            d["reloj"] += (fin - ini).total_seconds()
            d["agentes"] += 1
            datos.agentes_iv.append((ini.replace(tzinfo=None), fin.replace(tzinfo=None)))
    de_gpu(t, datos)
    return datos


def orden_pz(x):
    m = re.search(r"\d+", x)
    return (0, int(m.group())) if m else (1, x)


def informe(t, datos, fuente):
    L = [f"# {t} — tiempos por PASO", "",
         f"> `scripts/estado/tiempos_procesos.py` · fuente: {fuente} · {datetime.now():%d-%m %H:%M}", ""]
    if fuente.startswith("transcripts"):
        L += ["> Tanda anterior al registro automático: cada «re-render desde X» cuenta en el paso donde ARRANCA "
              "(incluye lo que sigue hasta donde llegó). Desde la próxima renovada los pasos son exactos.", ""]
    orden_tipos = ["EDICIÓN", "CORRECCIÓN"] + sorted(k for k in datos if k not in ("EDICIÓN", "CORRECCIÓN"))
    for tipo in [x for x in orden_tipos if x in datos]:
        piezas = sorted(datos[tipo], key=orden_pz)
        L += [f"## {tipo}", ""]
        L += ["| paso | " + " | ".join(piezas) + " | TOTAL |", "|---" * (len(piezas) + 2) + "|"]
        nombres = [n for n, _ in PASOS] + [OTROS]
        tot_pz = defaultdict(float)
        for n in nombres:
            fila, tot = [], 0.0
            for pz in piezas:
                v, s = datos[tipo][pz]["pasos"].get(n, [0, 0.0])
                fila.append(f"{mins(s)} ({v})" if v and s >= 1 else "—")
                tot += s
                tot_pz[pz] += s
            if tot >= 1:
                L.append(f"| {n} | " + " | ".join(fila) + f" | **{mins(tot)}** |")
        L.append("| **suma de comandos** | " + " | ".join(mins(tot_pz[p]) for p in piezas) +
                 f" | **{mins(sum(tot_pz.values()))}** |")
        reloj = [datos[tipo][p]["reloj"] for p in piezas]
        if any(reloj):
            L.append("| **reloj de los agentes** | " + " | ".join(
                f"{mins(r)} ({datos[tipo][p]['agentes']} ag.)" if r else "—" for r, p in zip(reloj, piezas)) +
                f" | **{mins(sum(reloj))}** |")
        fl = [datos[tipo][p]["fallos"] for p in piezas]
        if any(f[0] for f in fl):
            L.append("| **comandos que FALLARON** | " + " | ".join(
                f"{mins(f[1])} ({f[0]})" if f[0] else "—" for f in fl) +
                f" | **{mins(sum(f[1] for f in fl))} ({sum(f[0] for f in fl)})** |")
        ro = [datos[tipo][p]["rojos"] for p in piezas]
        if any(r[0] for r in ro):
            L.append("| **pasos de editar.py con rc≠0** | " + " | ".join(
                f"{mins(r[1])} ({r[0]})" if r[0] else "—" for r in ro) +
                f" | **{mins(sum(r[1] for r in ro))} ({sum(r[0] for r in ro)})** |")
        L += ["", "(n) = veces que se corrió. Reloj − comandos = lo que el agente pensó/leyó/escribió entre comando y comando.", ""]
    L += secciones_extra(datos)
    return "\n".join(L) + "\n"


def secciones_extra(datos):
    """Fallos por proceso · esperas de GPU/Whisper · pasos sin comando · sin atribuir (24-10)."""
    L = []
    if datos.fallos_por_proceso:
        tot = [sum(v[0] for v in datos.fallos_por_proceso.values()), sum(v[1] for v in datos.fallos_por_proceso.values())]
        L += [f"## Comandos que FALLARON: {tot[0]} · {mins(tot[1])}", "",
              "| proceso | veces | tiempo |", "|---|---|---|"]
        for pr, (n, s) in sorted(datos.fallos_por_proceso.items(), key=lambda kv: -kv[1][1])[:15]:
            L.append(f"| {pr} | {n} | {mins(s)} |")
        L += ["", "(sólo cuentan las filas nuevas del hook, con `rc`/`fallo`; las anteriores no distinguían un error.)", ""]
    if datos.gpu:
        n = sum(v[0] for v in datos.gpu.values())
        s = sum(v[1] for v in datos.gpu.values())
        L += [f"## Esperas de GPU / Whisper: {n} · {mins(s)}", "",
              "| pieza | motivo | veces | espera |", "|---|---|---|---|"]
        for (pz, mo), (k, sg) in sorted(datos.gpu.items(), key=lambda kv: (orden_pz(kv[0][0]), kv[0][1])):
            L.append(f"| {pz} | {mo} | {k} | {mins(sg)} |")
        extra = f" {datos.gpu_ventana} sin tanda en la fila (ubicadas por la hora)." if datos.gpu_ventana else ""
        L += ["", f"(La espera ocurre dentro de un comando ya contado en las tablas de arriba.{extra})", ""]
    if datos.sin_comando[0]:
        L += [f"## Pasos de editar.py sin comando registrado: {datos.sin_comando[0]} · {mins(datos.sin_comando[1])}", "",
              "Corridas de `editar.py` que el hook no vio (otra sesión, hook apagado): están en la tabla «PASOS SIN COMANDO "
              "REGISTRADO».", ""]
    L += sin_atribuir(datos)
    return L


def sin_atribuir(datos):
    """Reloj de la tanda − lo cubierto por comandos/pasos. RELOJ = unión de las ventanas de los agentes y de los
    comandos, juntando las que quedan a menos de 30 min (una pausa mayor = Leandro no estaba: no cuenta). CUBIERTO = unión
    de los intervalos de comandos/pasos (el trabajo en paralelo NO se suma dos veces). Lo que queda = coordinador/agente
    pensando, leyendo, esperando un aviso, tokens: tiempo que ningún comando explica."""
    tramos = union(datos.intervalos + datos.agentes_iv, HUECO)
    TRAMOS[:] = tramos
    if not tramos:
        return []
    reloj = largo(tramos)
    cub = largo(union(datos.intervalos))
    suma = sum(datos[ti][pz]["pasos"][p][1] for ti in datos for pz in datos[ti] for p in datos[ti][pz]["pasos"])
    L = ["## Sin atribuir", "",
         f"| reloj de la tanda | cubierto por comandos/pasos | **sin atribuir** | suma de comandos (con paralelo) |",
         "|---|---|---|---|",
         f"| {mins(reloj)} ({len(tramos)} tramos) | {mins(cub)} | **{mins(max(reloj - cub, 0))} "
         f"({max(reloj - cub, 0) / reloj * 100:.0f} %)** | {mins(suma)} |", "",
         "Reloj = unión de las ventanas de agentes y comandos (huecos < 30 min se juntan). «Sin atribuir» = reloj − unión de "
         "intervalos de comandos/pasos: tiempo de pensar/leer/esperar que ningún comando registrado explica.", ""]
    return L


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("t", nargs="?")
    ap.add_argument("dia", nargs="?")
    ap.add_argument("--transcripts", action="store_true")
    ap.add_argument("--md", action="store_true")
    ap.add_argument("--desde")
    ap.add_argument("--hasta")
    a = ap.parse_args()
    if not a.t:
        print(__doc__)
        return 2
    t = a.t
    for k, v in ((0, a.desde), (1, a.hasta)):
        if v:
            for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
                try:
                    VENTANA[k] = datetime.strptime(v, fmt)
                    break
                except ValueError:
                    pass
            else:
                sys.exit(f"!! --desde/--hasta «{v}»: usar «AAAA-MM-DD HH:MM»")
    vent = f" · ventana {a.desde or '…'} → {a.hasta or '…'}" if (a.desde or a.hasta) else ""
    if a.transcripts:
        dia = a.dia or datetime.now().strftime("%Y-%m-%d")
        datos, fuente = de_transcripts(t, dia), f"transcripts de agentes {'de la ventana' if VENTANA[0] else 'del ' + dia}{vent}"
    else:
        datos, fuente = de_registro(t), "registro automático" + vent
    txt = informe(t, datos, fuente)
    sys.stdout.reconfigure(encoding="utf-8")
    print(txt)
    if a.md:
        for d in carpetas_tanda(t)[:1]:
            (d / "_TIEMPOS-PROCESOS.md").write_text(txt, encoding="utf-8")
            print(f"→ {d / '_TIEMPOS-PROCESOS.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
