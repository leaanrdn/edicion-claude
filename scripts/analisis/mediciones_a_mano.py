"""mediciones_a_mano.py — ranking de las MEDICIONES A MANO (ffprobe, ffmpeg -i, python -c, cat/head/tail de json/log,
Get-Content) que coordinador y agentes hacen en vez de usar un script, y QUÉ HACER con cada una.  (09-10)

Por qué: en R71 el coordinador gastó 41,9 M de 106,5 M en «OTRO» (medir a mano). El hook `control_contexto.py`
ya avisa a la 3.ª/8.ª/15.ª y ANEXA cada medición a ~/.claude/control_contexto/mediciones.jsonl; este script las
agrupa por PATRÓN (rutas -> <ruta>, números -> <n>, adN -> <pieza>, RNN -> <T>) y por cada una dice la acción:
  · cubierta por un script existente  -> «usar <script> <subcomando>»  (el agente/coordinador debía usarlo)
  · sin script y repetida (>= 2)      -> ⭐ «candidato a flag de pieza_info.py» (Leandro / coordinador decide agregarlo)
  · una sola vez                      -> «dejar»

Fuentes: (a) mediciones.jsonl (de ahora en más) y (b) HISTÓRICO: los transcripts de ~/.claude/projects/<proy>/
(coordinador *.jsonl y <sesion>/subagents/*.jsonl, tipo en el .meta.json gemelo). Se deduplican por (sesión, cmd).
Tokens aprox. = suma del contexto del paso donde ocurrió (input+cache_read+cache_creation): lo que costó RELEER
todo el hilo por ese paso (no el costo del comando). Los del jsonl no traen contexto (0).

Uso:
    python scripts/analisis/mediciones_a_mano.py                       # todo, top 15, escribe el .md
    python scripts/analisis/mediciones_a_mano.py --desde 2026-10-02 --hasta 2026-10-09
    python scripts/analisis/mediciones_a_mano.py --desde 2026-10-05 --hasta 2026-10-05 --top 15   # R70/R71
    python scripts/analisis/mediciones_a_mano.py --registrar           # + historial fechado en el .json
Salida: pantalla (top N) + analisis/_costos/mediciones-a-mano.md (+ .json con --registrar).
Sólo LEE transcripts; no toca nada más.
"""
import argparse
import datetime as dt
import importlib.util
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HOOK = REPO / ".claude" / "hooks" / "control_contexto.py"
PROYECTO_CC = Path(os.path.expanduser("~/.claude/projects/c--Users-user-Downloads-EdicionClaude"))
JSONL = Path(os.path.expanduser("~/.claude/control_contexto/mediciones.jsonl"))
SALIDA_MD = REPO / "analisis" / "_costos" / "mediciones-a-mano.md"
SALIDA_JSON = REPO / "analisis" / "_costos" / "mediciones-a-mano.json"

# RE_MEDICION: se importa del hook (una sola definición); copia de respaldo idéntica a control_contexto.py (09-10).
try:
    _spec = importlib.util.spec_from_file_location("control_contexto", HOOK)
    _m = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_m)
    RE_MEDICION = _m.RE_MEDICION
    RE_LEER = _m.RE_LEER          # leer estado a mano (cat/head/tail de json/log, Get-Content): el hook ahora también lo registra (09-10)
except Exception:
    RE_MEDICION = re.compile(r"\bffprobe\b|\bffmpeg\b[^|&;]*\s-i\s|\bpython3?(\.exe)?\s+(-X\s*\S+\s+)?-c\s")
    RE_LEER = re.compile(r"\b(cat|head|tail|type)\b[^|&;]*\.(json|log|ass|txt)\b|\bGet-Content\b", re.I)


def es_medicion(cmd):
    return bool(RE_MEDICION.search(cmd) or RE_LEER.search(cmd))


# ── normalización ───────────────────────────────────────────────────────────────────────────────
RE_RUTA = re.compile(r"[A-Za-z]:[\\/][^\s\"']+|(?:[\w.\-~$]+[\\/])+[\w.\-]+|\b[\w\-]+\.(?:mp4|mov|wav|mp3|json|ass|png|jpg|md|log|txt)\b")


RE_CLAVE = re.compile(r"(job|timeline|_edicion|storyboard|split|compose|slideshow|_ROJO|_FICHA|_SIGUIENTE|_HISTORIAL|_INFORME|transcript|\.output|tasks)", re.I)


def _ruta(m):
    """<ruta> conservando extensión y, si lo hay, el nombre-clave (job, timeline, _ROJO…): sin eso `cat <ruta>` no dice qué se lee."""
    t = m.group(0)
    base = re.split(r"[\\/]", t)[-1]
    ext = os.path.splitext(base)[1].lower()
    clave = RE_CLAVE.search(t)
    return "<ruta" + (":" + clave.group(1) if clave else "") + (ext if ext and len(ext) <= 7 else "") + ">"


def normalizar(cmd):
    """Patrón = SÓLO la parte que mide (desde el match), sin el `cd …; export …;` de adelante (si no, 3.100 patrones únicos)."""
    s = " ".join(cmd.split())
    m = RE_MEDICION.search(s) or RE_LEER.search(s)
    if m:
        s = s[m.start():]
        if not re.match(r"python", s):          # ffprobe/cat/tail: se corta en el primer pipe / ; / &&
            s = re.split(r"\s*(?:\||;|&&)\s*", s, maxsplit=1)[0]
    s = RE_RUTA.sub(_ruta, s)
    s = re.sub(r"\bR\d+(?:-[A-Z]+)?\b", "<T>", s)
    s = re.sub(r"\bad\d+\b", "<pieza>", s)
    s = re.sub(r"(?<![\w])\d+(?:\.\d+)?", "<n>", s)      # no toca «mp4», «utf8», «ad3»
    return s[:90]


# ── QUÉ HACER ───────────────────────────────────────────────────────────────────────────────────
# (regex sobre el comando normalizado, acción). El primero que matchea gana. Sólo apunta a scripts que EXISTEN
# (pieza_info.py config|timeline|texto|media, estado_reno.py, _ROJO.md, _RECETAS.md).
REGLAS = [
    (re.compile(r"sleep|time\.sleep|while time\.time", re.I),
     "es una ESPERA, no una medición: `run_in_background` (avisa solo) o Monitor con until-loop; nunca `python -c` para dormir"),
    (re.compile(r"\.output|tasks|\\Temp|/tmp", re.I),
     "leer el .output / log de una tarea o agente: NO (CLAUDE.md «aviso de agente = 1 línea»); esperar su aviso y correr `estado_reno.py <T>`"),
    (re.compile(r"Get-CimInstance|OperatingSystem|commit", re.I),
     "chequeo de RAM del tope de agentes (CLAUDE.md «TOPE DE AGENTES»): ⭐ candidato a `estado_reno.py --ram` (hoy no hay script)"),
    (re.compile(r"fonemas", re.I),
     "receta ya escrita (scripts/_RECETAS-MANUAL.md, fonemas en lote); si se repite, candidato a CLI `scripts/guion/fonemas`"),
    # 09-10: subcomandos nuevos de pieza_info.py (informe, rojo, log, json, probe) — van ANTES de las reglas por nombre-clave.
    (re.compile(r"_INFORME", re.I),
     "usar `pieza_info.py <T> <p> informe` (una línea por campo del `_INFORME.json`) en vez de `cat`"),
    (re.compile(r"_ROJO|diagnostico", re.I),
     "usar `pieza_info.py <T> <p> rojo` (o `<pieza>/edit/_ROJO.md` / `diagnostico_rojo.py`) en vez de `cat`"),
    (re.compile(r"(cat|head|tail|type|Get-Content)\b.*<ruta[^>]*\.(log|txt)>|_logs", re.I),
     "usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log"),
    (re.compile(r"ffprobe.*(-show_entries|-of|-v)|ffprobe", re.I),
     "duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]`"),
    (re.compile(r"ffmpeg.*\s-i\s.*(ebur128|lufs)", re.I),
     "LUFS de un archivo: `pieza_info.py <T> <p> probe <archivo> lufs`"),
    (re.compile(r"ffmpeg.*\s-i\s.*(freezedetect|silencedetect|volumedetect|loudnorm)", re.I),
     "ya lo miden los gates del cierre (`ver_freeze`, `qa_final_video`, `pausas_audio`); leer el log de `editar.py`"),
    (re.compile(r"ffmpeg.*\s-i\s", re.I),
     "usar `pieza_info.py <T> <p> media`; para cuadros/frases `leer_frames.py --local` o `frase_por_plano.py`"),
    (re.compile(r"(_ROJO|diagnostico)", re.I), "usar `<pieza>/edit/_ROJO.md` (lo escribe `editar.py`) / `diagnostico_rojo.py`"),
    (re.compile(r"(timeline|transcripts?)", re.I), "usar `pieza_info.py <T> <p> timeline|texto`"),
    (re.compile(r"(_edicion|job|storyboard|split|compose|slideshow|config)", re.I),
     "usar `pieza_info.py <T> <p> config` (config RESUELTA + job/storyboard/split/compose)"),
    (re.compile(r"(_logs|\.log)", re.I), "el log de `editar.py` está en `<tanda>/_logs/`; el estado: `scripts/estado/estado_reno.py <T>`"),
    (re.compile(r"(cola|_SIGUIENTE|_HISTORIAL)", re.I), "usar `scripts/estado/estado_reno.py <T>` / `cola_actualizar.py` (no leer la cola a mano)"),
    (re.compile(r"(cat|head|tail|type|Get-Content)\b.*<ruta[^>]*\.json>", re.I),
     "usar `pieza_info.py <T> <p> json <archivo>` (vista compacta de cualquier json de la pieza/edit/tanda) en vez de `cat`/`head`"),
    (re.compile(r"python.* -c .*json", re.I), "usar `pieza_info.py <T> <p> config|timeline|texto` en vez de `python -c` sobre JSON"),
]


def que_hacer(patron, veces):
    for rx, accion in REGLAS:
        if rx.search(patron):
            return accion, False
    if veces >= 2:
        return "⭐ sin script: candidato a flag de `pieza_info.py` (o script nuevo); lo decide el coordinador", True
    return "dejar (1 vez)", False


# ── lectura de fuentes ──────────────────────────────────────────────────────────────────────────
def fecha_de(ts):
    try:
        return dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00")).astimezone().date()
    except Exception:
        return None


def leer_transcripts(desde, hasta):
    """Devuelve lista de dicts {sesion, agente(bool), tipo, cmd, ctx, fecha}."""
    out, vistos, pasos = [], set(), set()
    if not PROYECTO_CC.exists():
        return out
    archivos = list(PROYECTO_CC.glob("*.jsonl")) + list(PROYECTO_CC.glob("*/subagents/*.jsonl"))
    for p in archivos:
        try:
            if desde and dt.date.fromtimestamp(p.stat().st_mtime) < desde:
                continue
        except OSError:
            continue
        es_ag = p.parent.name == "subagents"
        sesion = p.parent.parent.name if es_ag else p.stem
        tipo = "coordinador"
        if es_ag:
            tipo = "agente"
            try:
                meta = json.loads(p.with_suffix(".meta.json").read_text(encoding="utf-8"))
                tipo = meta.get("agentType") or "agente"
            except Exception:
                pass
        try:
            with open(p, encoding="utf-8", errors="replace") as f:
                for raw in f:
                    if '"tool_use"' not in raw or ("Bash" not in raw and "PowerShell" not in raw):
                        continue
                    try:
                        d = json.loads(raw)
                    except ValueError:
                        continue
                    if d.get("type") != "assistant":
                        continue
                    msg = d.get("message") or {}
                    fch = fecha_de(d.get("timestamp"))
                    if fch is None or (desde and fch < desde) or (hasta and fch > hasta):
                        continue
                    u = msg.get("usage") or {}
                    ctx = (u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0)
                    mid = msg.get("id")
                    if mid:                 # el mismo message.id se repite por bloque de contenido: su contexto cuenta una vez
                        if mid in pasos:
                            ctx = 0
                        pasos.add(mid)
                    for b in msg.get("content") or []:
                        if not isinstance(b, dict) or b.get("type") != "tool_use" or b.get("name") not in ("Bash", "PowerShell"):
                            continue
                        if b.get("id") in vistos:
                            continue
                        vistos.add(b.get("id"))
                        cmd = str((b.get("input") or {}).get("command", ""))
                        if es_medicion(cmd):
                            # el contexto de un PASO se suma UNA vez aunque el mensaje traiga varias mediciones (09-10)
                            out.append({"sesion": sesion, "agente": es_ag, "tipo": tipo, "cmd": cmd, "ctx": ctx, "fecha": fch})
                            ctx = 0
        except OSError:
            continue
    return out


def leer_jsonl(desde, hasta):
    out = []
    if not JSONL.exists():
        return out
    for raw in JSONL.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(raw)
        except ValueError:
            continue
        fch = fecha_de(d.get("t"))
        if fch is None or (desde and fch < desde) or (hasta and fch > hasta):
            continue
        out.append({"sesion": d.get("sesion", ""), "agente": bool(d.get("agente")), "tipo": d.get("agent_type") or ("agente" if d.get("agente") else "coordinador"),
                    "cmd": d.get("cmd", ""), "ctx": 0, "fecha": fch})
    return out


def _clave(f):
    """(sesión, cmd): el jsonl ya viene truncado a 300 ANTES de normalizar espacios → se hace igual con los dos (09-10)."""
    return (f["sesion"], " ".join(f["cmd"][:300].split()))


def juntar(desde, hasta):
    filas = leer_transcripts(desde, hasta)
    claves = {_clave(f) for f in filas}
    for f in leer_jsonl(desde, hasta):
        if _clave(f) not in claves:
            filas.append(f)
    return filas


def agrupar(filas):
    g = defaultdict(lambda: {"veces": 0, "sesiones": set(), "coord": 0, "agente": 0, "ctx": 0, "ejemplo": ""})
    for f in filas:
        k = normalizar(f["cmd"])
        x = g[k]
        x["veces"] += 1
        x["sesiones"].add(f["sesion"])
        x["coord" if not f["agente"] else "agente"] += 1
        x["ctx"] += f["ctx"]
        x["ejemplo"] = x["ejemplo"] or " ".join(f["cmd"].split())[:160]
    filas_g = []
    for k, x in g.items():
        accion, estrella = que_hacer(k, x["veces"])
        filas_g.append({"patron": k, "veces": x["veces"], "sesiones": len(x["sesiones"]), "coord": x["coord"], "agente": x["agente"],
                        "ctx_M": round(x["ctx"] / 1e6, 2), "accion": accion, "estrella": estrella, "ejemplo": x["ejemplo"]})
    filas_g.sort(key=lambda r: (-r["veces"], -r["ctx_M"]))
    return filas_g


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    def fecha(s):
        try:
            return dt.date.fromisoformat(s)
        except ValueError:
            raise argparse.ArgumentTypeError(f"fecha inválida «{s}» (formato AAAA-MM-DD)")
    ap.add_argument("--desde", type=fecha)
    ap.add_argument("--hasta", type=fecha)
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--registrar", action="store_true", help="guarda un resumen fechado en mediciones-a-mano.json (historial)")
    ap.add_argument("--no-md", action="store_true")
    a = ap.parse_args()
    desde, hasta = a.desde, a.hasta
    if desde and hasta and desde > hasta:
        ap.error(f"--desde ({desde}) es posterior a --hasta ({hasta})")
    filas = juntar(desde, hasta)
    gr = agrupar(filas)
    total = len(filas)
    rango = f"{desde or 'inicio'}..{hasta or 'hoy'}"
    tot_coord = sum(1 for f in filas if not f["agente"])
    tot_ctx = round(sum(f["ctx"] for f in filas) / 1e6, 1)
    enc = f"Mediciones a mano {rango}: {total} ({tot_coord} coordinador, {total - tot_coord} agentes), {len(gr)} patrones, ≈{tot_ctx} M de contexto releído"
    lineas = [enc, ""]
    for i, r in enumerate(gr[:a.top], 1):
        est = "⭐ " if r["estrella"] else ""
        lineas.append(f"{i:>2}. {r['veces']:>4}x · {r['sesiones']} ses · coord {r['coord']}/ag {r['agente']} · {r['ctx_M']} M · {est}{r['patron']}")
        lineas.append(f"      -> {r['accion']}")
    print("\n".join(lineas))
    if not a.no_md:
        md = [f"# Mediciones a mano — {rango}", "", f"_Generado {dt.date.today()} por `scripts/analisis/mediciones_a_mano.py`. {enc}._", "",
              "«M» = millones de tokens de contexto releídos en el paso de la medición (no el costo del comando). ⭐ = repetida y sin script que la cubra.", "",
              "| # | veces | sesiones | coord/ag | M | patrón | QUÉ HACER |", "|---|---|---|---|---|---|---|"]
        for i, r in enumerate(gr[:max(a.top, 30)], 1):
            pat = r["patron"].replace("|", "\\|")
            md.append(f"| {i} | {r['veces']} | {r['sesiones']} | {r['coord']}/{r['agente']} | {r['ctx_M']} | `{pat}` | {'⭐ ' if r['estrella'] else ''}{r['accion']} |")
        md += ["", "## Ejemplos literales", ""]
        for i, r in enumerate(gr[:a.top], 1):
            md.append(f"{i}. `{r['ejemplo'].replace('`', chr(39))}`")
        SALIDA_MD.parent.mkdir(parents=True, exist_ok=True)
        SALIDA_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
        print(f"\n-> {SALIDA_MD}")
    if a.registrar:
        hist = []
        if SALIDA_JSON.exists():
            try:
                hist = json.loads(SALIDA_JSON.read_text(encoding="utf-8"))
            except ValueError:
                hist = []
        reg = {"fecha": str(dt.date.today()), "rango": rango, "total": total, "coordinador": tot_coord, "contexto_M": tot_ctx,
               "patrones": len(gr), "top": [{k: r[k] for k in ("patron", "veces", "sesiones", "ctx_M", "estrella")} for r in gr[:a.top]]}
        # sin duplicar: mismo (fecha, rango) REEMPLAZA al anterior (09-10; correr --registrar dos veces dejaba 4 filas idénticas)
        hist = [h for h in hist if (h.get("fecha"), h.get("rango")) != (reg["fecha"], reg["rango"])]
        hist.append(reg)
        SALIDA_JSON.write_text(json.dumps(hist, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"-> historial {SALIDA_JSON} ({len(hist)} registros)")


if __name__ == "__main__":
    main()
