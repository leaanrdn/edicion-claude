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
"""
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DOWN = RAIZ.parent
LOG = RAIZ / "analisis" / "_tiempos" / "procesos.jsonl"
TRANSCRIPTS = Path.home() / ".claude/projects/c--Users-user-Downloads-EdicionClaude"

# Pasos en el orden de la edición. Cada proceso cae en UNO (el primero que matchea).
PASOS = [
    ("Preparar (transcribir, mapear, ficha, tomas)", r"^(transcrib|mapear|ficha|prellenar|tomas_|inicio_de_toma|fin_de_toma|"
     r"intentos|voz_|aislar|plan_|armar_job|anclar|aire_bloques|editar (inicio|listar|transcribir|qa_clips|job|armar))"),
    ("Recorte / croma / verdes", r"^(matte|recomponer_verdes|recortar|croma|marco_pip|verdes)"),
    ("Elegir y colocar b-roll", r"^(elegir_broll|broll|plan_broll|snap_broll|huecos_broll|sonido_broll|insert_|hoja_broll|bordes_broll)"),
    ("Build (armar el video)", r"^editar (build|qa_build|split)|^(build|split_)"),
    ("Subtítulos", r"^editar (subs|qa_subs)|^(subs|sub_|caja_sub|ocultar_sub)"),
    ("Cartel y textos", r"^editar cartel|^(cartel|texto_pantalla|iconos|card_|cards_|placas|rotulo|flecha|pegar_comentario|lista_carteles|tamano_texto)"),
    ("FX (zoom, luz, música, sonido)", r"^editar fx|^(fx_pass|musica|elegir_musica|congelar|tono|pausa_sfx|sfx|zoom|ruido)"),
    ("Cierre (controles finales)", r"^editar (cierre|qa_final|etapa)|^(cierre_pieza|etapa_pieza|qa_|texto_vs_cara|costura|micro_plano|"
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


def carpetas_tanda(t):
    pat = re.compile(rf"(^|[-_]){re.escape(t)}([-_]|$)", re.I)
    return [d for base in (DOWN, DOWN / "FOUNDER") if base.exists()
            for d in base.iterdir() if d.is_dir() and pat.search(d.name) and not d.name.endswith("CRUDOS")]


def leer_jsonl(p):
    out = []
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(ln))
            except Exception:
                pass
    return out


def nuevo():
    # datos[tipo][pieza] = {"reloj": seg de agentes, "agentes": n, "pasos": {paso: [veces, seg]}}
    return defaultdict(lambda: defaultdict(lambda: {"reloj": 0.0, "agentes": 0,
                                                     "pasos": defaultdict(lambda: [0, 0.0])}))


def sumar(datos, tipo, pieza, proceso, seg):
    q = datos[tipo][pieza]["pasos"][paso_de(proceso)]
    q[0] += 1
    q[1] += seg


def de_registro(t):
    pat = re.compile(rf"(^|[-_/\\ ]){re.escape(t)}([-_/\\ ]|$)", re.I)
    filas = leer_jsonl(LOG)
    datos = nuevo()
    agentes = {f["agente"]: f for f in filas if f.get("tipo") == "agente" and pat.search(f.get("proceso") or "")}
    for a in agentes.values():
        d = datos[tipo_de(a.get("proceso"))][a.get("pieza") or "?"]
        d["reloj"] += a.get("seg") or 0
        d["agentes"] += 1
    exactos = defaultdict(list)          # pasos exactos de editar.py, por pieza
    for d in carpetas_tanda(t):
        for f in leer_jsonl(d / "_logs" / "_tiempos_pasos.jsonl"):
            exactos[f["pieza"]].append(f)
    for f in filas:
        if f.get("tipo") != "comando":
            continue
        ag = agentes.get(f.get("agente"))
        if not (pat.search(f.get("cmd") or "") or ag):
            continue
        tipo = tipo_de((ag or {}).get("proceso")) if ag else "COORDINADOR"
        pz = f.get("pieza") or (ag or {}).get("pieza") or "?"
        if f["proceso"].startswith("editar") and exactos.get(pz):
            # el comando editar.py se reparte en sus pasos exactos (los que cayeron dentro de su ventana)
            dentro = [e for e in exactos[pz] if f["ini"] <= e["ini"] <= f["fin"]]
            if dentro:
                for e in dentro:
                    sumar(datos, tipo, pz, "editar " + e["paso"], e.get("seg") or 0)
                continue
        sumar(datos, tipo, pz, f["proceso"], f.get("seg") or 0)
    return datos


def de_transcripts(t, dia):
    datos = nuevo()
    for p in TRANSCRIPTS.rglob("*.jsonl"):
        if p.parent.name != "subagents" or datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d") != dia:
            continue
        uses, ini, fin, tarea, pz_ag = {}, None, None, None, None
        for ln in p.read_text(encoding="utf-8").splitlines():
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
                if tarea is None and t in c:
                    m = re.search(r"\[TAREA:[^\]]*\]", c)
                    tarea = m.group(0) if m else c[:80]
                    mp = re.search(rf"{t}\D[^\n]*?\b(ad\d+)", c)
                    pz_ag = mp.group(1) if mp else "varias"
                continue
            for b in c or []:
                if b.get("type") == "tool_use" and b.get("name") in ("Bash", "PowerShell"):
                    uses[b["id"]] = (ts, b["input"].get("command", ""))
                elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                    t0, cmd = uses.pop(b["tool_use_id"])
                    if tarea is None:
                        continue
                    sumar(datos, tipo_de(tarea), pz_ag, nombre_proceso(cmd), (ts - t0).total_seconds())
        if tarea and ini:
            d = datos[tipo_de(tarea)][pz_ag]
            d["reloj"] += (fin - ini).total_seconds()
            d["agentes"] += 1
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
        L += ["", "(n) = veces que se corrió. Reloj − comandos = lo que el agente pensó/leyó/escribió entre comando y comando.", ""]
    return "\n".join(L) + "\n"


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a:
        print(__doc__)
        return 2
    t = a[0]
    if "--transcripts" in sys.argv:
        dia = a[1] if len(a) > 1 else datetime.now().strftime("%Y-%m-%d")
        datos, fuente = de_transcripts(t, dia), f"transcripts de agentes del {dia}"
    else:
        datos, fuente = de_registro(t), "registro automático"
    txt = informe(t, datos, fuente)
    sys.stdout.reconfigure(encoding="utf-8")
    print(txt)
    if "--md" in sys.argv:
        for d in carpetas_tanda(t)[:1]:
            (d / "_TIEMPOS-PROCESOS.md").write_text(txt, encoding="utf-8")
            print(f"→ {d / '_TIEMPOS-PROCESOS.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
