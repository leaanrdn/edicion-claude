# -*- coding: utf-8 -*-
"""test_parche_ventana_0111.py — lo que cambió el 01-11 para corregir por VENTANA una pieza con `sub_encima_cartel` (H66 R4 ad2:
el cartel ocupa todo el hook → ventana = video entero):
(1) `parche_integridad.leer_cuadros` con > 40 índices (el `select` de ffmpeg con ~100 términos fallaba → None → a3 rojo sin motivo) ·
(2) `parche_integridad.alineacion_entera` (a3 sin solape): texto cambiado en todo el video = VERDE, el mismo cambio corrido 1 cuadro =
ROJO, video idéntico = VERDE · (3) `editar.dir_entrega`: con `FINAL_CLAUDE` en el entorno una `entrega` ABSOLUTA al FINAL CLAUDE real
se re-enraíza dentro de la prueba (01-11 la prueba de ruta completa escribió el V2 REAL); sin la variable, igual que siempre.
Todo sintético en un temporal; nada se escribe fuera de él.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_parche_ventana_0111.py   (exit 0 = todo pasa)"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import parche_integridad as PI  # noqa: E402

PY = "C:/Program Files/Python312/python.exe" if Path("C:/Program Files/Python312/python.exe").exists() else sys.executable
RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


def ff(*a):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stderr[-600:]


tmp = Path(tempfile.mkdtemp(prefix="test_parche_0111_"))
try:
    viejo, ok_, corrido = tmp / "viejo.mp4", tmp / "nuevo_ok.mp4", tmp / "nuevo_corrido.mp4"
    x264 = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-g", "30"]
    ff("-f", "lavfi", "-i", "testsrc2=s=540x960:r=30:d=6", *x264, viejo)
    caja = "drawbox=x=60:y=120:w=420:h=160:color=0xF0D020:t=fill"          # el «cartel» nuevo, de punta a punta
    ff("-i", viejo, "-vf", caja, *x264, ok_)
    ff("-i", viejo, "-vf", f"trim=start_frame=1,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop=1,{caja}", "-frames:v", "180", *x264, corrido)

    # ── 1. leer_cuadros de a 40
    idx = list(range(0, 180, 1))[:150]
    c = PI.leer_cuadros(viejo, idx)
    chk("leer_cuadros: 150 índices → 150 cuadros (antes None: «Cannot allocate memory»)", c is not None and sorted(c) == idx,
        None if c is None else len(c))
    c2 = PI.leer_cuadros(viejo, [5, 77, 140])
    chk("leer_cuadros: pocos índices = los mismos cuadros que en el lote grande", c is not None and c2 is not None
        and all(float(abs(c[k] - c2[k]).max()) == 0 for k in (5, 77, 140)))

    # ── 2. alineacion_entera
    def correr(nuevo):
        out = []
        PI.alineacion_entera(viejo, nuevo, 180, lambda n, ok, d="": out.append((n, bool(ok), d)))
        return out[0] if out else ("", False, "sin resultado")

    r = correr(ok_)
    chk("a3 alineación: cartel cambiado en TODO el video, sin corrimiento → VERDE", r[1], r[2])
    r = correr(corrido)
    chk("a3 alineación: el mismo cambio CORRIDO 1 cuadro → ROJO (con los cuadros corridos)", not r[1] and "CORRIDOS" in r[2], r[2])
    r = correr(viejo)
    chk("a3 alineación: video idéntico → VERDE", r[1], r[2])

    # ── 3. editar.dir_entrega (en un proceso aparte: ENTREGA se fija al importar editar)
    T = tmp / "TT"
    (T / "ad1").mkdir(parents=True)
    real = (Path.home() / "Downloads" / "FINAL CLAUDE").resolve()
    prueba = tmp / "final_claude_prueba"
    (T / "_edicion.json").write_text(json.dumps({
        "ad1": {"pieza": "ad1", "entrega": (real / "TT-V2").as_posix()},
        "ad2": {"pieza": "ad2", "entrega": (prueba / "sub").as_posix()},
        "ad3": {"pieza": "ad3", "entrega": (tmp / "otra" / "TT-V3").as_posix()},
        "ad4": {"pieza": "ad4"}}), encoding="utf-8")
    cod = ("import sys, json; sys.path.insert(0, sys.argv[1]); import editar; from pathlib import Path; T = Path(sys.argv[2]); "
           "cfg = editar.Cfg(T); print(json.dumps({a: str(editar.dir_entrega(cfg, a)) for a in ('ad1', 'ad2', 'ad3', 'ad4')}))")

    def dirs(final_claude):
        env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
        env.pop("FINAL_CLAUDE", None)
        if final_claude:
            env["FINAL_CLAUDE"] = str(final_claude)
        p = subprocess.run([PY, "-c", cod, str(EDIC), str(T)], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
        try:
            return {k: Path(v) for k, v in json.loads(p.stdout.strip().splitlines()[-1]).items()}
        except Exception:  # noqa: BLE001
            return {"error": p.stdout[-300:] + p.stderr[-600:]}

    con, sin = dirs(prueba), dirs(None)
    if "error" in con or "error" in sin:
        chk("dir_entrega: corre", False, con.get("error") or sin.get("error"))
    else:
        P = prueba.resolve()
        chk("dir_entrega + FINAL_CLAUDE: «entrega» al FINAL CLAUDE REAL → misma subcarpeta DENTRO de la prueba", con["ad1"].resolve() == P / "TT-V2",
            con["ad1"])
        chk("dir_entrega + FINAL_CLAUDE: «entrega» ya dentro de la prueba → igual", con["ad2"].resolve() == P / "sub", con["ad2"])
        chk("dir_entrega + FINAL_CLAUDE: «entrega» absoluta a otro lado → <prueba>/<su nombre>", con["ad3"].resolve() == P / "TT-V3", con["ad3"])
        chk("dir_entrega + FINAL_CLAUDE: sin «entrega» → la prueba", con["ad4"].resolve() == P, con["ad4"])
        chk("dir_entrega SIN FINAL_CLAUDE: lo de siempre (la absoluta manda; sin ella, FINAL CLAUDE)",
            sin["ad1"].resolve() == real / "TT-V2" and sin["ad3"].resolve() == (tmp / "otra" / "TT-V3").resolve() and sin["ad4"].resolve() == real,
            sin)
        chk("dir_entrega: no creó carpetas", not prueba.exists() and not (real / "TT-V2").exists())
finally:
    shutil.rmtree(tmp, ignore_errors=True)

for n, e_, x in RES:
    print(f"{e_:6} {n}" + (f"  [{x}]" if e_ != "PASA" else ""))
sys.exit(1 if any(e_ == "FALLA" for _, e_, _ in RES) else 0)
