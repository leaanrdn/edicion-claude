# -*- coding: utf-8 -*-
"""flow_rapido.py — el lado LOCAL de flow_rapido.js (Flow a ritmo con Claude in Chrome, 29-11). Spec: scripts/flow/FLOW-RAPIDO.md.

    python -P scripts/flow/flow_rapido.py servir [--cola <cola.json>] [--puerto 8767]
        sirve scripts/flow/ (flow_rapido.js + extension-v2/comun.js) y la cola como /cola.json en 127.0.0.1, EN SEGUNDO
        PLANO con pythonw (sin ventana de consola); reusa el Handler de scripts/drive/servir_cors.py (CORS + Private-Network).
        `servir --parar` lo corta. El pid queda en scripts/flow/_flow_rapido_servidor.json.
    python -P scripts/flow/flow_rapido.py mover <cola.json> [--descargas <dir>] [--tope 300]
        vigía: cada `Downloads/<id>.mp4` (o `<id> (N).mp4`, el uniquify de Chrome) de un ítem de la cola → su `destino`
        (carpeta, o ruta .mp4), verifica con ffprobe 720p (lado corto = 720) y la duración (±0,6 s de `dur`), nunca pisa
        (ocupado → `-2`), anota cada movida en `<carpeta de la cola>/_flow_rapido.jsonl`. Termina cuando no falta ninguno o
        tras `--tope` s (5 min) sin novedades.
    python -P scripts/flow/flow_rapido.py ritmo <cola.json>
        clips/min medidos de `_flow_rapido.jsonl` (total y por minuto).

Formato de la cola (lista JSON): {id, tipo: video|imagen, prompt, menciones: [nombres], modo: Fotogramas|Ingredientes,
inicio: <nombre imagen de inicio>, destino: <carpeta|archivo>, dur: "4 s"|"6 s"|"8 s", bajar}. Test: scripts/verificar/test_flow_rapido.py
"""
import argparse
import filecmp
import functools
import http.server
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
AQUI = Path(__file__).resolve().parent
SCR = AQUI.parent
PID = AQUI / "_flow_rapido_servidor.json"
DESCARGAS = Path.home() / "Downloads"
sys.path.insert(0, str(SCR / "drive"))
from servir_cors import Handler as HandlerCors  # noqa: E402  (RESTAR: el mismo CORS + Private-Network)


# ------------------------------------------------------------------ servir
class Handler(HandlerCors):
    cola = None

    def translate_path(self, path):
        if self.cola and path.split("?")[0] == "/cola.json":
            return str(self.cola)
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):  # silencioso (pythonw no tiene consola)
        pass


def _vivo(pid):
    try:
        out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True,
                             creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout
        return str(pid) in out
    except Exception:
        return False


def servir(a):
    if a.parar:
        if PID.exists():
            d = json.loads(PID.read_text(encoding="utf-8"))
            subprocess.run(["taskkill", "/PID", str(d["pid"]), "/F"], capture_output=True,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            PID.unlink()
            print("servidor cortado (pid", d["pid"], ")")
        else:
            print("no había servidor")
        return 0
    if a.primer_plano:
        Handler.cola = Path(a.cola).resolve() if a.cola else None
        h = functools.partial(Handler, directory=str(AQUI))
        http.server.ThreadingHTTPServer(("127.0.0.1", a.puerto), h).serve_forever()
        return 0
    if PID.exists():
        d = json.loads(PID.read_text(encoding="utf-8"))
        if _vivo(d["pid"]) and d.get("cola") == (str(Path(a.cola).resolve()) if a.cola else None) and d.get("puerto") == a.puerto:
            print(f"ya sirve en http://127.0.0.1:{a.puerto}/ (pid {d['pid']})")
            return 0
        if _vivo(d["pid"]):
            subprocess.run(["taskkill", "/PID", str(d["pid"]), "/F"], capture_output=True,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    exe = Path(sys.executable)
    pyw = exe.with_name("pythonw.exe") if exe.with_name("pythonw.exe").exists() else exe
    cmd = [str(pyw), "-P", str(Path(__file__).resolve()), "servir", "--primer-plano", "--puerto", str(a.puerto)]
    if a.cola:
        cmd += ["--cola", str(Path(a.cola).resolve())]
    fl = getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(subprocess, "DETACHED_PROCESS", 0)
    p = subprocess.Popen(cmd, creationflags=fl, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True)
    PID.write_text(json.dumps({"pid": p.pid, "puerto": a.puerto, "cola": str(Path(a.cola).resolve()) if a.cola else None,
                               "desde": datetime.now().isoformat(timespec="seconds")}), encoding="utf-8")
    time.sleep(0.8)
    print(f"sirviendo scripts/flow/ en http://127.0.0.1:{a.puerto}/ (pid {p.pid})" + (" · /cola.json = " + a.cola if a.cola else ""))
    print("En Flow (javascript_tool):")
    print(f"  const b='http://127.0.0.1:{a.puerto}/'; let c=''; for (const f of ['extension-v2/comun.js','flow_rapido.js']) "
          "c+=await (await fetch(b+f,{cache:'no-store'})).text()+'\\n;'; localStorage.FR_code=c; eval(c); "
          + ("await FR.cargar(b+'cola.json')" if a.cola else "FR.estado()"))
    return 0


# ------------------------------------------------------------------ mover
def leer_cola(ruta):
    d = json.loads(Path(ruta).read_text(encoding="utf-8"))
    if isinstance(d, dict):
        d = d.get("items") or d.get("cola") or []
    out = []
    for o in d:
        tipo = "imagen" if str(o.get("tipo", "")).lower().startswith("im") else "video"
        bajar = o.get("bajar", tipo == "video") is not False if tipo == "video" else o.get("bajar") is True
        if bajar:
            out.append({"id": str(o["id"]), "tipo": tipo, "destino": o.get("destino"),
                        "dur": float(str(o.get("dur", "8")).replace("s", "").strip()) if tipo == "video" else None})
    return out


def candidatos(desc, iid):
    """Los archivos de Downloads que son de este id: <id>.ext o <id> (N).ext (uniquify de Chrome), terminados."""
    rx = re.compile(rf"^{re.escape(iid)}(?: \(\d+\))?\.(mp4|webm|mov|png|jpe?g|webp)$", re.I)
    return sorted((p for p in desc.iterdir() if rx.match(p.name)), key=lambda p: p.stat().st_mtime)


def destino_de(it, cola_dir):
    d = it.get("destino")
    if not d:
        d = str(cola_dir / "_flow_rapido")
    d = Path(d)
    if not d.is_absolute():
        d = cola_dir / d
    return d


def libre(p):
    if not p.exists():
        return p
    k = 2
    while (q := p.with_name(f"{p.stem}-{k}{p.suffix}")).exists():
        k += 1
    return q


def ffprobe(p):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration",
                            "-of", "json", str(p)], capture_output=True, text=True, timeout=30,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        j = json.loads(r.stdout or "{}")
        s = (j.get("streams") or [{}])[0]
        return int(s.get("width", 0)), int(s.get("height", 0)), float((j.get("format") or {}).get("duration", 0) or 0)
    except Exception:
        return 0, 0, 0.0


def verificar(p, it, probe=ffprobe):
    """→ '' si está bien · texto del problema (no frena: se mueve igual y se anota)."""
    if it["tipo"] != "video":
        return ""
    w, h, dur = probe(p)
    prob = []
    if min(w, h) != 720:
        prob.append(f"resolución {w}x{h} (no 720p)")
    if it.get("dur") and abs(dur - it["dur"]) > 0.6:
        prob.append(f"dura {dur:.2f} s (pedido {it['dur']:.0f} s)")
    return " · ".join(prob)


def estable(p, espera=0.6):
    try:
        a = p.stat().st_size
        time.sleep(espera)
        return a > 0 and a == p.stat().st_size
    except FileNotFoundError:
        return False


def mover_una_vez(items, cola_dir, desc, hechos, bitacora, probe=ffprobe, espera_estable=0.6):
    """Una pasada: mueve lo que haya. → lista de ids movidos en esta pasada."""
    movidos = []
    for it in items:
        if it["id"] in hechos:
            continue
        for p in candidatos(desc, it["id"]):
            if not estable(p, espera_estable):
                continue
            d = destino_de(it, cola_dir)
            dest = d if d.suffix.lower() in (".mp4", ".png", ".jpg", ".jpeg", ".webp") else d / f"{it['id']}{p.suffix.lower()}"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest = libre(dest)
            t_archivo = p.stat().st_mtime
            prob = verificar(p, it, probe)
            os.replace(p, dest)
            hechos.add(it["id"])
            movidos.append(it["id"])
            reg = {"id": it["id"], "t_bajado": round(t_archivo, 2), "t_movido": round(time.time(), 2), "a": str(dest), "problema": prob}
            with open(bitacora, "a", encoding="utf-8") as f:
                f.write(json.dumps(reg, ensure_ascii=False) + "\n")
            print(f"{datetime.now():%H:%M:%S} ⬇ {it['id']} → {dest}" + (f"  ⚠ {prob}" if prob else ""), flush=True)
            break
    return movidos


COLA_S = 15   # (IMPREVISTOS 29-11) el vigía sigue 15 s tras el último movido: Flow a veces baja el último clip 2 veces


def apartar_duplicados(items, cola_dir, desc, bitacora, espera_estable=0.6, avisados=None):
    """Copias que Flow bajó DE MÁS de un id ya movido (IMPREVISTOS 29-11: t4-v8 bajó 2 veces, idéntico, 2 s después): idéntica byte
    a byte a la movida → `<cola>/_flow_rapido/_duplicados/` (nunca se borra); distinta → queda en Downloads y se avisa una vez.
    → ids con alguna copia apartada en esta pasada."""
    movido = {}
    if bitacora.exists():
        for ln in bitacora.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(ln)
                movido[r["id"]] = Path(r["a"])
            except Exception:
                pass
    out = []
    for it in items:
        a = movido.get(it["id"])
        if not a or not a.is_file():
            continue
        for p in candidatos(desc, it["id"]):
            if not estable(p, espera_estable):
                continue
            if p.stat().st_size == a.stat().st_size and filecmp.cmp(p, a, shallow=False):
                d = libre(cola_dir / "_flow_rapido" / "_duplicados" / p.name)
                d.parent.mkdir(parents=True, exist_ok=True)
                os.replace(p, d)
                if it["id"] not in out:
                    out.append(it["id"])
                print(f"{datetime.now():%H:%M:%S} ⧉ {it['id']}: copia idéntica de más → {d}", flush=True)
            elif avisados is not None and p.name not in avisados:
                avisados.add(p.name)
                print(f"⚠ {p.name}: otro archivo de {it['id']} (ya movido) y NO es idéntico: queda en Downloads, miralo", flush=True)
    return out


def ya_hechos(bitacora):
    h = set()
    if bitacora.exists():
        for ln in bitacora.read_text(encoding="utf-8").splitlines():
            try:
                h.add(json.loads(ln)["id"])
            except Exception:
                pass
    return h


def mover(a):
    cola = Path(a.cola).resolve()
    items = leer_cola(cola)
    desc = Path(a.descargas)
    bit = cola.parent / "_flow_rapido.jsonl"
    hechos = ya_hechos(bit)
    ult = time.time()
    falta = [i["id"] for i in items if i["id"] not in hechos]
    print(f"vigía: {len(falta)} por bajar de {len(items)} · Downloads = {desc} · tope {a.tope} s sin novedades", flush=True)
    avisados, cola_s = set(), getattr(a, "cola_s", COLA_S)
    while True:
        if mover_una_vez(items, cola.parent, desc, hechos, bit):
            ult = time.time()
        apartar_duplicados(items, cola.parent, desc, bit, avisados=avisados)
        falta = [i["id"] for i in items if i["id"] not in hechos]
        if not falta and time.time() - ult >= cola_s:   # sigue cola_s tras el último: la bajada doble llega ~2 s después
            print("✓ todos bajados y movidos")
            return 0
        if time.time() - ult > a.tope:
            print(f"⏱ {a.tope} s sin novedades · faltan {len(falta)}: {', '.join(falta[:12])}")
            return 1
        time.sleep(1.5)


# ------------------------------------------------------------------ ritmo
def ritmo_de(regs):
    ts = sorted(r["t_bajado"] for r in regs)
    if not ts:
        return {"clips": 0, "min": 0.0, "por_min": 0.0, "minutos": {}}
    dur = max((ts[-1] - ts[0]) / 60.0, 1 / 60)
    porm = {}
    for t in ts:
        k = datetime.fromtimestamp(t).strftime("%H:%M")
        porm[k] = porm.get(k, 0) + 1
    return {"clips": len(ts), "min": round(dur, 2), "por_min": round(len(ts) / dur, 2) if len(ts) > 1 else 0.0, "minutos": porm}


def ritmo(a):
    bit = Path(a.cola).resolve().parent / "_flow_rapido.jsonl"
    regs = [json.loads(x) for x in bit.read_text(encoding="utf-8").splitlines() if x.strip()] if bit.exists() else []
    r = ritmo_de(regs)
    probs = sum(1 for x in regs if x.get("problema"))
    print(f"{r['clips']} clips en {r['min']} min = {r['por_min']} clips/min (meta 3) · {probs} con problema de 720p/duración")
    print("por minuto: " + " · ".join(f"{k} {v}" for k, v in r["minutos"].items()))
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("servir")
    s.add_argument("--cola")
    s.add_argument("--puerto", type=int, default=8767)
    s.add_argument("--parar", action="store_true")
    s.add_argument("--primer-plano", action="store_true", help=argparse.SUPPRESS)
    m = sub.add_parser("mover")
    m.add_argument("cola")
    m.add_argument("--descargas", default=str(DESCARGAS))
    m.add_argument("--tope", type=int, default=300)
    m.add_argument("--cola-s", type=int, default=COLA_S, help="segundos que sigue mirando tras el último (copias de más)")
    r = sub.add_parser("ritmo")
    r.add_argument("cola")
    a = ap.parse_args()
    return {"servir": servir, "mover": mover, "ritmo": ritmo}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
