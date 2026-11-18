# -*- coding: utf-8 -*-
"""noche.py — edición NOCTURNA sin coordinador: una SESIÓN NUEVA de `claude -p --agent editor` por pieza, de a una.

    python scripts/noche/noche.py R75                         PLAN: qué piezas correría (no lanza nada)
    python scripts/noche/noche.py R75 --correr                corre hasta terminar, --hasta o el STOP
    python scripts/noche/noche.py R74 R75 --piezas ad1 ad3 --correr --hasta 07:30 --max-piezas 6

Qué pieza entra (sin --piezas): no entregada, con material, sin «falta» en `estado_reno.py`, con
`<pieza>/_FICHA.md` y la línea `NOCHE: OK` en la ficha — la pone el coordinador cuando terminó las
DECISIONES (de noche no hay nadie para decidir criterio). Con --piezas, la lista explícita alcanza.

Por pieza: chequea `Downloads/_NOCHE-STOP` (si existe, para) · hora límite · RAM comprometida < 85 %
(espera hasta 10 min) → lanza `claude -p "[TAREA: EDICION · <T> <p>] …" --agent editor --model sonnet
--permission-mode auto --output-format json` desde la raíz del repo, con tope de tiempo (mata el árbol).
Log crudo en `<T>/_logs/noche/<p>-<hora>.json`; resumen en `Downloads/_NOCHE-<fecha>.md`, reescrito tras
cada pieza (veredicto del `_INFORME.json`, turnos, costo, session_id para `claude --resume <id>`).
Dos piezas seguidas sin `_INFORME.json` → para (casi siempre: límite de uso o algo roto en el sistema).
Mientras corre, Windows no se duerme (SetThreadExecutionState; no cambia la configuración de energía).
⛔ No reintenta una pieza en la misma noche. ⛔ De a UNA pieza (RAM 15 GB; ver «TOPE DE AGENTES»).
"""
import argparse
import ctypes
import json
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC / "scripts"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402  (sin ventanas de consola)
STOP = DL / "_NOCHE-STOP"
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

PROMPT = """[TAREA: EDICION · {t} {p}] Editá la pieza {p} de la tanda {t}. Brief = `Downloads/{t}/{p}/_FICHA.md` (leé SÓLO eso, como dice tu definición).
⛔ CORRIDA NOCTURNA SIN COORDINADOR: nadie va a contestar preguntas ni a leer este chat. Si algo pide CRITERIO que la ficha no resuelve (FALTA material, decisión no tomada, un rojo que sólo se arregla decidiendo), NO lo decidas ni lo declares aceptado: anotalo en `pendiente_leandro` del `_INFORME.json` y terminá.
Terminá SIEMPRE con: `_INFORME.json` escrito (paso 10) · `python scripts/estado/cola_actualizar.py {t}` · imprevistos asentados en IMPREVISTOS.md. Respuesta final: una línea."""


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def commit_pct():
    """Memoria comprometida (commit charge) en %, la misma que mide Get-CimInstance."""
    class MS(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
    m = MS()
    m.dwLength = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return 100.0 * (m.ullTotalPageFile - m.ullAvailPageFile) / m.ullTotalPageFile


def no_dormir(on):
    ES_CONTINUOUS, ES_SYSTEM_REQUIRED = 0x80000000, 0x00000001
    ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | (ES_SYSTEM_REQUIRED if on else 0))


def estado(t):
    r = subprocess.run([sys.executable, str(EDIC / "scripts/estado/estado_reno.py"), t, "--json"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=EDIC, **kwargs_sin_ventana())
    s = r.stdout
    return json.loads(s[s.index("{"):]) if "{" in s else {"piezas": []}


def candidatas(tandas, piezas):
    out, saltadas = [], []
    for t in tandas:
        for x in estado(t).get("piezas", []):
            p = x["pieza"]
            if piezas and p not in piezas:
                continue
            ficha = _dlx(t) / p / "_FICHA.md"
            fase = x.get("fase") or ""
            motivo = ("ya entregada" if fase.startswith("entregada") else
                      "sin material" if not x.get("material") else
                      f"falta {x['falta']}" if x.get("falta") else
                      "sin _FICHA.md" if not ficha.exists() else
                      "ficha sin «NOCHE: OK»" if not piezas and "NOCHE: OK" not in ficha.read_text("utf-8", "replace")
                      else None)
            (saltadas if motivo else out).append((t, p, motivo))
    vistas = {p for _, p, _ in out + saltadas}
    saltadas += [("?", p, "no existe en esas tandas") for p in (piezas or []) if p not in vistas]
    return out, saltadas


def informe(t, p):
    f = _dlx(t) / p / "_INFORME.json"
    if not f.exists():
        return None
    try:
        return json.loads(f.read_text("utf-8"))
    except Exception:
        return {"veredicto_cierre": "_INFORME.json ilegible"}


def correr(t, p, a, logdir):
    if commit_pct() >= 90:   # 10-11 Leandro: 85 → 90
        print(f"   RAM comprometida {commit_pct():.0f} % — espero hasta 10 min")
        for _ in range(10):
            time.sleep(60)
            if commit_pct() < 85:
                break
        else:
            return {"estado": "SALTADA: RAM ≥ 85 %"}
    claude = shutil.which("claude") or "claude"
    cmd = [claude, "-p", PROMPT.format(t=t, p=p), "--agent", "editor", "--model", a.model,
           "--permission-mode", a.permisos, "--output-format", "json"]
    if a.tope_usd:
        cmd += ["--max-budget-usd", str(a.tope_usd)]
    antes = (_dlx(t) / p / "_INFORME.json").stat().st_mtime if (_dlx(t) / p / "_INFORME.json").exists() else 0
    log = logdir / f"{p}-{datetime.now():%m%d-%H%M}.json"
    t0 = time.time()
    with open(log, "w", encoding="utf-8") as fo:
        pr = subprocess.Popen(cmd, cwd=EDIC, stdout=fo, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                              **kwargs_sin_ventana())
        try:
            pr.wait(timeout=a.timeout_min * 60)
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(pr.pid)], capture_output=True,
                           **kwargs_sin_ventana())
            pr.wait()
    res = {"min": round((time.time() - t0) / 60), "rc": pr.returncode, "log": str(log)}
    try:
        s = log.read_text("utf-8", "replace")
        d = json.loads(s[s.index("{"):])
        res.update(turnos=d.get("num_turns"), usd=d.get("total_cost_usd"), sesion=d.get("session_id"),
                   error=d.get("is_error"), final=(d.get("result") or "")[:200])
    except Exception:
        res["final"] = "sin JSON (¿timeout o caída?) — ver log"
    inf = informe(t, p)
    nuevo = inf is not None and (_dlx(t) / p / "_INFORME.json").stat().st_mtime > antes
    res["informe"] = nuevo
    res["estado"] = (inf.get("veredicto_cierre", "?") if nuevo else
                     f"TIMEOUT {a.timeout_min} min" if time.time() - t0 >= a.timeout_min * 60 else "SIN _INFORME.json")
    res["pendiente"] = (inf or {}).get("pendiente_leandro", []) if nuevo else []
    return res


def resumen(filas, inicio, fin_motivo=None):
    f = DL / f"_NOCHE-{inicio:%Y-%m-%d}.md"
    L = [f"# Corrida nocturna — arrancó {inicio:%d-%m %H:%M}", ""]
    if fin_motivo:
        L += [f"**Terminó {datetime.now():%d-%m %H:%M}: {fin_motivo}**", ""]
    L += ["| pieza | hora | min | resultado | turnos | USD | pendiente de Leandro |", "|---|---|---|---|---|---|---|"]
    for t, p, h, r in filas:
        usd = f"{r['usd']:.2f}" if r.get("usd") is not None else "—"
        L.append(f"| {t} {p} | {h} | {r.get('min', '—')} | {r['estado']} | {r.get('turnos') or '—'} | {usd} | "
                 f"{'; '.join(map(str, r.get('pendiente') or [])) or '—'} |")
    L += ["", "Retomar una pieza: `claude --resume <session_id>` (está en el log) · estado: "
          "`python scripts/estado/estado_reno.py <T>` · logs: `<T>/_logs/noche/`"]
    for t, p, h, r in filas:
        if r.get("sesion") or r.get("final"):
            L.append(f"- {t} {p}: sesión `{r.get('sesion') or '—'}` · «{r.get('final', '')}»")
    f.write_text("\n".join(L) + "\n", encoding="utf-8")
    return f


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tandas", nargs="+")
    ap.add_argument("--piezas", nargs="+", help="lista explícita (no exige «NOCHE: OK» en la ficha)")
    ap.add_argument("--correr", action="store_true", help="sin esto sólo muestra el PLAN")
    ap.add_argument("--hasta", default="07:30", help="no ARRANCA una pieza después de esta hora (HH:MM)")
    ap.add_argument("--max-piezas", type=int, default=8)
    ap.add_argument("--timeout-min", type=int, default=120, help="tope por pieza; se mata el proceso")
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--permisos", default="auto", help="--permission-mode de claude")
    ap.add_argument("--tope-usd", type=float, help="--max-budget-usd por pieza (opcional)")
    a = ap.parse_args()

    cola, saltadas = candidatas(a.tandas, a.piezas)
    cola = cola[:a.max_piezas]
    print(f"PLAN ({len(cola)} pieza/s, de a una):")
    for t, p, _ in cola:
        print(f"  ▶ {t} {p}")
    for t, p, m in saltadas:
        print(f"  · {t} {p}: {m}")
    if not a.correr or not cola:
        print("\n(plan solamente: agregá --correr)" if cola else "\nNada para correr.")
        return 0

    inicio = datetime.now()
    hh, mm = map(int, a.hasta.split(":"))
    limite = inicio.replace(hour=hh, minute=mm, second=0, microsecond=0)
    if limite <= inicio:
        limite += timedelta(days=1)
    filas, sin_inf, motivo = [], 0, "terminó la cola"
    no_dormir(True)
    try:
        for t, p, _ in cola:
            if STOP.exists():
                motivo = f"encontró {STOP.name}"
                break
            if datetime.now() >= limite:
                motivo = f"llegó a las {a.hasta}"
                break
            logdir = _dlx(t, True) / "_logs" / "noche"
            logdir.mkdir(parents=True, exist_ok=True)
            h = f"{datetime.now():%H:%M}"
            print(f"{h} ▶ {t} {p}", flush=True)
            r = correr(t, p, a, logdir)
            print(f"      {r['estado']} · {r.get('min')} min · {r.get('turnos')} turnos", flush=True)
            filas.append((t, p, h, r))
            resumen(filas, inicio)
            sin_inf = 0 if r.get("informe") or r["estado"].startswith("SALTADA") else sin_inf + 1
            if sin_inf >= 2:
                motivo = "dos piezas seguidas sin _INFORME.json (¿límite de uso?)"
                break
    finally:
        no_dormir(False)
        f = resumen(filas, inicio, motivo)
    print(f"\n{motivo} → {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
