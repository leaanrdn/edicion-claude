# -*- coding: utf-8 -*-
"""sombra_tanda.py — corre la SOMBRA de H61 (armada con `preparar_sombra.py`) y mide cada paso (auditoría 24-10, F3). 0 tokens.

    python scripts/analisis/sombra_tanda.py --corrida A1 [--paralelo 1] [--piezas ad1,…] [--completos] [--sin-preparar]

Por pieza, la cadena LIMPIA de la última corrida buena de H61 v1 (sacada de sus transcripciones: los editores llegaron
ahí con reintentos; acá se corre una sola vez sobre el estado final congelado):
  1. editar.py <sombra> adN --desde build --hasta qa_build --seguir
  2. zoom_tramos.py <edit> <edit>/zooms.json --aplicar          (si la pieza tiene zooms)
  3. editar.py <sombra> adN --desde subs --seguir                 (subs → cartel → fx → qa_final → cierre)
  4. hook_mas_cuerpo.py … --out-dir golden/<corrida>/COMPLETOS     (con --completos)
--paralelo N = N piezas a la vez (1 = en serie). Usa el `editar.py` del VIVO (lo que corre en producción);
`--repo <worktree>` corre los scripts de ESE repo (control vivo contra tratamiento rama, 24-10 D2). La guardia sigue
mirando los registros del VIVO. Además de timeline/master.ass/job.json guarda `av_nosubs.mp4` por pieza (X1 vive ahí).

Mide: `golden/<corrida>/_sombra.jsonl` (pieza, paso, ini, fin, seg, rc), los logs de cada paso, `maquina.jsonl`
(muestreo_maquina.py cada 1 s con etiqueta) y `_cierre_<corrida>.tsv` (CIERRE_TIEMPOS).
⛔ GUARDIA: foto (tamaño, mtime) de `FINAL CLAUDE/` entero, de la carpeta REAL de H61 y de los registros del repo antes y
después; si algo cambió → lo lista y sale con rc 3 (nada de la sombra puede escribir fuera de golden/ y de la sombra).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
EDIC = DL / "EdicionClaude"
REPO = EDIC  # de dónde salen editar.py y los scripts (--repo); la guardia mira siempre el VIVO
AUD = DL / "AUDITORIA-SISTEMA-2026-10-24"
SOMBRA = DL / "FOUNDER" / "_SOMBRA-AUDITORIA-2410"
REAL = DL / "FOUNDER" / "FOUNDER-H61-RENOVADA-5"
FINAL = DL / "FINAL CLAUDE"
PY = r"C:\Program Files\Python312\python.exe"
CUERPO = FINAL / "FOUNDER-CUERPO-RENOVADAS" / "FOUNDER-CUERPO-RENOVADAS-sinmusica.mp4"
REGISTROS = [EDIC / "registro-edicion.json", EDIC / "RENOVADAS-REGISTRO.json", EDIC / "IMPREVISTOS.md"]
CREATE_NO_WINDOW = 0x08000000
SOLO_CIERRE = False
_lock = threading.Lock()


def foto():
    f = {}
    for base in (FINAL, REAL):
        for p in base.rglob("*"):
            if p.is_file():
                st = p.stat()
                f[str(p)] = (st.st_size, st.st_mtime_ns)
    for p in REGISTROS:
        if p.exists():
            st = p.stat()
            f[str(p)] = (st.st_size, st.st_mtime_ns)
    return f


def correr(cmd, log, env, fila, out):
    t0 = time.time()
    with open(log, "w", encoding="utf-8", errors="ignore") as fh:
        fh.write("$ " + " ".join(f'"{c}"' if " " in c else c for c in cmd) + "\n")
        fh.flush()
        rc = subprocess.run(cmd, cwd=str(REPO), env=env, stdout=fh, stderr=subprocess.STDOUT,
                            creationflags=CREATE_NO_WINDOW).returncode
    t1 = time.time()
    fila.update(ini=time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t0)),
                fin=time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t1)), seg=round(t1 - t0, 1), rc=rc)
    with _lock:
        with open(out / "_sombra.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps(fila, ensure_ascii=False) + "\n")
        print(f"  {fila['pieza']} {fila['paso']:14s} {fila['seg']:7.1f} s  rc {rc}", flush=True)
    return rc


def tiene_zooms(p):
    z = SOMBRA / p / "edit" / "zooms.json"
    try:
        d = json.loads(z.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return bool(d.get("tramos") if isinstance(d, dict) else d)


def cadena(p, corrida, out, env, completos):
    logs = out / "_logs_sombra"
    logs.mkdir(exist_ok=True)
    base = {"corrida": corrida, "pieza": p}
    ed = [PY, str(REPO / "editar.py"), str(SOMBRA), p]
    if SOLO_CIERRE:
        return p, {"cierre": correr(ed + ["--solo", "cierre"], logs / f"{p}_cierre.log", env, {**base, "paso": "cierre"}, out)}
    pasos = [("build..qa_build", ed + ["--desde", "build", "--hasta", "qa_build", "--seguir"])]
    if tiene_zooms(p):
        e = SOMBRA / p / "edit"
        pasos.append(("zoom_tramos", [PY, str(REPO / "scripts" / "componer" / "zoom_tramos.py"), str(e),
                                      str(e / "zooms.json"), "--aplicar"]))
    pasos.append(("subs..cierre", ed + ["--desde", "subs", "--seguir"]))
    if completos:
        pasos.append(("completo", [PY, str(REPO / "scripts" / "componer" / "hook_mas_cuerpo.py"), str(SOMBRA), p,
                                   "--cuerpo", str(CUERPO), "--out-dir", str(out / "COMPLETOS"), "--sin-luz",
                                   "--sin-insert"]))
    rcs = {}
    for nombre, cmd in pasos:
        rcs[nombre] = correr(cmd, logs / f"{p}_{nombre.replace('..', '-')}.log", env, {**base, "paso": nombre}, out)
        if nombre == "build..qa_build" and rcs[nombre] and "corrimiento de cuadros" in _rojo(p):
            rcs["receta_v1_split"] = receta_v1_split(p, logs, env, base, out)
    return p, rcs


def _rojo(p):
    try:
        return (SOMBRA / p / "edit" / "_ROJO.md").read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def receta_v1_split(p, logs, env, base, out):
    """La receta A MANO de H61 v1 (IMPREVISTOS «23-10, EDITOR H61 ad4»): `voz_fv4_en_base` deja av_nosubs con el AUDIO más
    largo que el video y `split_aroll` cuenta los cuadros por la duración del CONTENEDOR → «unión 196, deben ser 198».
    Arreglo de los editores: recortar av_nosubs a la duración del VIDEO (-c copy) y correr `split_aroll --job` a mano.
    Se mide como paso propio (es RE-TRABAJO: la ruta oficial no reconstruye la pieza)."""
    e = SOMBRA / p / "edit"
    av = e / "av_nosubs.mp4"
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of",
                        "csv=p=0", str(av)], capture_output=True, text=True, creationflags=CREATE_NO_WINDOW)
    try:
        vd = float(r.stdout.strip().rstrip(","))
    except ValueError:
        return 9
    tmp = e / "_av_nosubs_recorte.mp4"
    # medio cuadro por DEBAJO del video (la V1 usó 6,52 con video 6,533): con -c copy el último paquete de audio AAC
    # (21 ms) igual estira el contenedor; recortando justo en la duración del video daba «196, deben ser 197»
    t = round(vd * 30) / 30 - 0.5 / 30
    rc = correr(["ffmpeg", "-v", "error", "-y", "-i", str(av), "-t", f"{t:.3f}", "-c", "copy", str(tmp)],
                logs / f"{p}_receta_v1_recorte.log", env, {**base, "paso": "receta_v1_recorte", "retrabajo": True}, out)
    if rc:
        return rc
    os.replace(tmp, av)
    return correr([PY, str(REPO / "scripts" / "componer" / "split_aroll.py"), str(e), "--job"],
                  logs / f"{p}_receta_v1_split.log", env, {**base, "paso": "receta_v1_split", "retrabajo": True}, out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corrida", required=True)
    ap.add_argument("--paralelo", type=int, default=1)
    ap.add_argument("--piezas", default="ad1,ad2,ad3,ad4,ad5,ad6")
    ap.add_argument("--completos", action="store_true")
    ap.add_argument("--sin-preparar", action="store_true")
    ap.add_argument("--repo", default=str(EDIC), help="repo cuyos editar.py/scripts se corren (default: el VIVO)")
    ap.add_argument("--v2-cierre", action="store_true",
                    help="sombra de lo ENTREGADO (V2, `preparar_sombra --desde-real`) y SÓLO el cierre: codo de paralelismo")
    a = ap.parse_args()
    global SOMBRA, SOLO_CIERRE, REPO
    REPO = Path(a.repo).resolve()
    SOLO_CIERRE = a.v2_cierre
    if a.v2_cierre:
        SOMBRA = SOMBRA.with_name(SOMBRA.name + "-V2")
    piezas = [x.strip() for x in a.piezas.split(",") if x.strip()]
    out = AUD / "golden" / a.corrida
    if not a.sin_preparar:
        r = subprocess.run([PY, str(Path(__file__).with_name("preparar_sombra.py")), "--corrida", a.corrida,
                            "--piezas", ",".join(piezas), *(["--desde-real"] if a.v2_cierre else [])],
                           creationflags=CREATE_NO_WINDOW)
        if r.returncode:
            sys.exit(r.returncode)
    out.mkdir(parents=True, exist_ok=True)
    (out / "_sombra.jsonl").unlink(missing_ok=True)
    env = {**os.environ, "FINAL_CLAUDE": str(out), "WHISPER_ESPERA_TURNO": "3600",
           "CIERRE_TIEMPOS": str(out / f"_cierre_{a.corrida}.tsv"), "PYTHONIOENCODING": "utf-8"}
    antes = foto()
    parar = out / "_parar_muestreo.txt"
    parar.unlink(missing_ok=True)
    mues = subprocess.Popen([PY, str(REPO / "scripts" / "estado" / "muestreo_maquina.py"), "--segundos", "0",
                             "--parar", str(parar), "--etiqueta", f"sombra-{a.corrida}", "--out", str(out / "maquina.jsonl")],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=CREATE_NO_WINDOW)
    t0 = time.time()
    print(f"sombra {a.corrida}: {len(piezas)} piezas · de a {a.paralelo} · repo {REPO.name} · {time.strftime('%H:%M:%S')}", flush=True)
    try:
        with ThreadPoolExecutor(max_workers=max(1, a.paralelo)) as ex:
            res = list(ex.map(lambda p: cadena(p, a.corrida, out, env, a.completos), piezas))
    finally:
        parar.write_text("fin", encoding="utf-8")
        try:
            mues.wait(timeout=30)
        except subprocess.TimeoutExpired:
            mues.kill()
    reloj = time.time() - t0
    if (SOMBRA / "_logs").exists():
        shutil.copytree(SOMBRA / "_logs", out / "_logs_editar", dirs_exist_ok=True)
    for p in piezas:
        for f in ("timeline.json", "master.ass", "job.json", "av_nosubs.mp4"):
            src = SOMBRA / p / "edit" / f
            if src.exists():
                (out / p).mkdir(exist_ok=True)
                shutil.copy2(src, out / p / f)
        if (SOMBRA / p / "_INFORME.json").exists():
            shutil.copy2(SOMBRA / p / "_INFORME.json", out / p / "_INFORME.json")
    despues = foto()
    cambios = sorted(k for k in set(antes) | set(despues) if antes.get(k) != despues.get(k))
    resumen = {"corrida": a.corrida, "repo": str(REPO), "paralelo": a.paralelo, "piezas": piezas, "reloj_s": round(reloj, 1),
               "rcs": {p: r for p, r in res}, "fuera_de_sombra_cambiados": cambios[:50]}
    (out / "_resumen.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"reloj {reloj / 60:.1f} min · rc por pieza {resumen['rcs']}")
    if cambios:
        for c in cambios[:20]:
            print(f"  !! CAMBIÓ FUERA DE LA SOMBRA: {c}")
        print(f"ABORTA: {len(cambios)} archivos reales cambiaron durante la sombra")
        sys.exit(3)
    print(f"guardia OK: FINAL CLAUDE, H61 real y registros sin cambios · → {out}")


if __name__ == "__main__":
    main()
