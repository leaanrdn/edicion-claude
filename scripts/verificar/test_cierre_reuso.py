# -*- coding: utf-8 -*-
"""test_cierre_reuso.py — REUSO POR CONTROL de la etapa av (31-10, HERRAMIENTA): `cierre_pieza.CACHE_CONTROLES`.
Lo que se prueba: en el cierre completo no hay huella (nunca se reusa); la huella cambia con el video, un archivo declarado, una
clave declarada y el guion, y NO con lo que el control no lee (el cartel, otra clave); código cambiado sin re-verificar, pieza
pegada, CIERRE_SIN_REUSO y control fuera de la lista = corre fresco; un rojo (rc≠0) o un congelado nunca se guarda; la 2.ª corrida
con las mismas entradas reusa y lo dice en el log; la pasada «colectar» no programa lo que reusa; si las entradas cambian mientras
el control corre, su salida no se guarda.
Aislado: EDIC y `_cache_etapa_verificado.json` falsos en una carpeta temporal; no toca el repo ni ninguna pieza.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_cierre_reuso.py"""
import hashlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cierre_pieza as C  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


TMP = Path(tempfile.mkdtemp(prefix="test_reuso_"))
E = TMP / "edic"
T = TMP / "FOUNDER" / "H00-PRUEBA"
P = "ad1"
ED = T / P / "edit"
for x in (E, ED):
    x.mkdir(parents=True)
(E / "mod_prueba.py").write_text("X = 1\n", encoding="utf-8")
(E / "guion.md").write_text("## 1 · prueba\nhola\n", encoding="utf-8")
(T / "_edicion.json").write_text(json.dumps({"_default": {"guion": "guion.md"}, P: {"n": 1, "cartel": "HOLA"}}), encoding="utf-8")
VIDEO = ED / "av_nosubs.mp4"
VIDEO.write_bytes(b"video-1")
(ED / "timeline.json").write_text("[1]", encoding="utf-8")
(ED / "final_txt.json").write_text("{}", encoding="utf-8")
CTL = TMP / "ctl.py"          # el «control»: cuenta sus corridas y sale con el rc de rc.txt
CTL.write_text("import sys, pathlib\nd = pathlib.Path(sys.argv[0]).parent\n"
               "with open(d / 'corridas.txt', 'a') as f: f.write('x')\n"
               "print('salida del control', open(sys.argv[1], 'rb').read().decode())\n"
               "sys.exit(int((d / 'rc.txt').read_text()))\n", encoding="utf-8")
(TMP / "rc.txt").write_text("0", encoding="utf-8")
LOGS = TMP / "logs"


def corridas():
    f = TMP / "corridas.txt"
    return len(f.read_text()) if f.exists() else 0


def sha(p):
    return hashlib.sha1(p.read_bytes()).hexdigest()


C.EDIC = E
C.VERIFICADO = TMP / "_verificado.json"
C.VERIFICADO.write_text(json.dumps({"controles": {"ctl_prueba": {"mod_prueba.py": sha(E / "mod_prueba.py")}}}), encoding="utf-8")
C.CACHE_CONTROLES["ctl_prueba"] = {"archivos": ["edit/timeline.json"], "claves": ["n"], "guion": True,
                                   "sin_si_existe": ["_pegado"], "modulos": ["mod_prueba.py"]}
C.CACHE_CONTROLES["ctl_sin_verificar"] = {"archivos": [], "claves": [], "modulos": ["mod_prueba.py"]}
ARGV = [sys.executable, str(CTL), str(VIDEO)]
os.environ.pop("CIERRE_SIN_REUSO", None)
os.environ.pop("WHISPER_SIN_CACHE", None)

try:
    # 1 · cierre completo (sin contexto de etapa) → sin huella
    C._REUSO_CTX[0] = None
    chk("cierre completo: sin huella (nunca reusa)", C._clave_reuso(ARGV, "ctl_prueba") is None)
    C._REUSO_CTX[0] = (T, P)
    k0 = C._clave_reuso(ARGV, "ctl_prueba")
    chk("etapa: hay huella", k0 is not None, str(k0))
    chk("control fuera de CACHE_CONTROLES: sin huella", C._clave_reuso(ARGV, "texto_vs_cara_final") is None)
    chk("control sin verificar: sin huella", C._clave_reuso(ARGV, "ctl_sin_verificar") is None)

    # 2 · lo que el control LEE cambia la huella; lo que no lee, no
    def cambia(nombre, hacer, deshacer, debe_cambiar=True):
        hacer()
        k = C._clave_reuso(ARGV, "ctl_prueba")
        deshacer()
        ok = (k != k0 and k is not None) if debe_cambiar else (k == k0)
        chk(nombre, ok and C._clave_reuso(ARGV, "ctl_prueba") == k0, f"{k} vs {k0}")

    cambia("cambia el VIDEO → otra huella", lambda: VIDEO.write_bytes(b"video-2"), lambda: VIDEO.write_bytes(b"video-1"))
    cambia("cambia un archivo declarado (timeline) → otra huella",
           lambda: (ED / "timeline.json").write_text("[2]"), lambda: (ED / "timeline.json").write_text("[1]"))
    ed0 = (T / "_edicion.json").read_text(encoding="utf-8")

    def _ed(**kw):
        d = json.loads(ed0)
        d[P].update(kw)
        (T / "_edicion.json").write_text(json.dumps(d), encoding="utf-8")

    def _ed_vuelve():
        (T / "_edicion.json").write_text(ed0, encoding="utf-8")

    cambia("cambia una clave declarada (n) → otra huella", lambda: _ed(n=2), _ed_vuelve)
    cambia("cambia el .md del guion → otra huella", lambda: (E / "guion.md").write_text("## 1 · prueba\nchau\n"),
           lambda: (E / "guion.md").write_text("## 1 · prueba\nhola\n", encoding="utf-8"))
    cambia("cambia el CARTEL (no lo lee) → MISMA huella", lambda: _ed(cartel="OTRO CARTEL"), _ed_vuelve, debe_cambiar=False)
    cambia("cambia final_txt.json (no lo lee) → MISMA huella",
           lambda: (ED / "final_txt.json").write_text('{"x":1}'), lambda: (ED / "final_txt.json").write_text("{}"),
           debe_cambiar=False)
    # código del control cambiado sin re-verificar → fresco
    (E / "mod_prueba.py").write_text("X = 2\n", encoding="utf-8")
    chk("código cambiado sin re-verificar: sin huella", C._clave_reuso(ARGV, "ctl_prueba") is None)
    (E / "mod_prueba.py").write_text("X = 1\n", encoding="utf-8")
    (T / P / "_pegado").mkdir()
    chk("pieza PEGADA: sin huella", C._clave_reuso(ARGV, "ctl_prueba") is None)
    (T / P / "_pegado").rmdir()
    os.environ["CIERRE_SIN_REUSO"] = "1"
    chk("CIERRE_SIN_REUSO=1: sin huella", C._clave_reuso(ARGV, "ctl_prueba") is None)
    os.environ.pop("CIERRE_SIN_REUSO")
    chk("vuelve la misma huella al deshacer todo", C._clave_reuso(ARGV, "ctl_prueba") == k0)

    # 3 · correr (serie): 1.ª corre y guarda; 2.ª reusa (sin correr) y lo dice en el log
    C._MODO = "serie"
    C._REUSADOS.clear()
    rc1, t1 = C.correr(ARGV, "ctl_prueba", logdir=LOGS)
    n1 = corridas()
    rc2, t2 = C.correr(ARGV, "ctl_prueba", logdir=LOGS)
    log = (LOGS / "ctl_prueba.log").read_text(encoding="utf-8")
    chk("1.ª corrida verde: corre", rc1 == 0 and n1 == 1, f"rc {rc1}, corridas {n1}")
    chk("2.ª con las mismas entradas: REUSA (no corre) con la misma salida",
        rc2 == 0 and corridas() == 1 and t2 == t1 and "ctl_prueba" in C._REUSADOS)
    chk("el log del reusado lo dice («↺ reusado»)", "↺ reusado" in log and "salida del control" in log)

    # 4 · un ROJO nunca se guarda: cambia el video y el control sale 1 → la siguiente vuelve a correr
    VIDEO.write_bytes(b"video-rojo")
    (TMP / "rc.txt").write_text("1")
    rc3, _ = C.correr(ARGV, "ctl_prueba", logdir=LOGS)
    rc4, _ = C.correr(ARGV, "ctl_prueba", logdir=LOGS)
    chk("rojo (rc 1): se ve las dos veces y corre las dos (nunca se reusa un rojo)", rc3 == 1 and rc4 == 1 and corridas() == 3)
    # el rojo sigue rojo aunque haya una salida verde guardada de OTRAS entradas
    (TMP / "rc.txt").write_text("0")
    VIDEO.write_bytes(b"video-1")
    rc5, _ = C.correr(ARGV, "ctl_prueba", logdir=LOGS)
    chk("vuelve al video verde: reusa la salida verde de ESE video", rc5 == 0 and corridas() == 3)
    chk("freezedetect con un congelado: no se guarda", not C._verde_crudo("freezedetect", 0, "freeze_start: 1.0"))

    # 5 · pasada colectar: lo que reusa no se programa; lo que cambió sí (con su huella previa)
    C._MODO = "colectar"
    C._TRABAJOS.clear()
    C._CLAVES_PRE.clear()
    C.correr(ARGV, "ctl_prueba")
    chk("colectar con entradas iguales: NO se programa", not C._TRABAJOS)
    VIDEO.write_bytes(b"video-3")
    C.correr(ARGV, "ctl_prueba")
    kk = C._clave(ARGV, "ctl_prueba", None)
    chk("colectar con el video cambiado: SÍ se programa y anota su huella previa", kk in C._TRABAJOS and kk in C._CLAVES_PRE)
    # 6 · repetir: si las entradas cambiaron MIENTRAS corría, su salida no se guarda
    C._MODO = "repetir"
    C._CACHE_RES[kk] = (0, "salida del control video-3")
    VIDEO.write_bytes(b"video-4")                    # alguien lo pisó durante el paralelo
    C.correr(ARGV, "ctl_prueba")
    guardado = json.loads((ED / C.REUSO_ARCHIVO).read_text(encoding="utf-8"))["ctl_prueba"]
    chk("entradas cambiadas mientras corría: no se guarda", "video-3" not in guardado["texto"])
    C._MODO = "serie"
finally:
    C._MODO = "serie"
    C._REUSO_CTX[0] = None
    shutil.rmtree(TMP, ignore_errors=True)

for n, r, d in RES:
    print(f"{r:6} {n}" + (f"   ({d})" if r != "PASA" and d else ""))
falla = sum(r != "PASA" for _, r, _ in RES)
print(f"\n{len(RES) - falla}/{len(RES)} pasan")
sys.exit(1 if falla else 0)
