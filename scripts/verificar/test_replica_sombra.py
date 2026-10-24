# -*- coding: utf-8 -*-
"""test_replica_sombra.py — pruebas de la prueba de réplica R75-H19 ad1 (24-10):
  1. `banco_b_quien_comp.caja_hasta_abajo` / `es_aroll_limpio`: la persona sentada tras un escritorio (caja ~0,78) cuenta como a-roll
     limpio; una costura (caja corta, cara a medias) o una persona chica NO. + caso REAL t8 (si están las cachés y el video).
  2. `preparar_sombra.py --origen`: reescribe `Downloads\\R75\\` y `Downloads\\R75-H19\\` y FINAL CLAUDE, quita intermedios, aborta si el
     destino se resuelve como tanda; y el modo H61 sigue reescribiendo igual.
Uso: python scripts/verificar/test_replica_sombra.py   (exit 0 = todo pasa; SKIP no cuenta como falla)"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(EDIC / "scripts" / "analisis"), str(EDIC / "scripts" / "verificar"), str(EDIC / "scripts" / "comun"), str(EDIC)]
import banco_b_quien_comp as Q  # noqa: E402
import preparar_sombra as PS  # noqa: E402

RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


def skip(n, why):
    RES.append((n, "SKIP", why))


def q(**k):
    base = {"hablando": True, "t0": 0.0, "t1": 3.0, "pers_n": 1.0, "pers_bot": 0.78, "pers_area": 0.7, "cara_frac": 1.0, "pers_frac": 1.0}
    base.update(k)
    return base


# ---- 1. a-roll limpio -------------------------------------------------------------------------------------
chk("doctor tras escritorio (bot .78, area .7, cara 1) = limpio", Q.es_aroll_limpio(q()))
chk("persona de cuerpo entero (bot 1.0) sigue limpia (regla vieja)", Q.es_aroll_limpio(q(pers_bot=1.0, pers_area=0.3, cara_frac=0.5)))
chk("caja .78 con la cara a medias (costura) NO", not Q.es_aroll_limpio(q(cara_frac=0.6)))
chk("caja .6 (cortada por una costura) NO", not Q.es_aroll_limpio(q(pers_bot=0.6)))
chk("persona chica (area .3) con caja .78 NO", not Q.es_aroll_limpio(q(pers_area=0.3)))
chk("sin hablar NO", not Q.es_aroll_limpio(q(hablando=False)))
chk("dos personas NO", not Q.es_aroll_limpio(q(pers_n=2.0)))

# ---- 1b. caso real t8 (R75-H19) ---------------------------------------------------------------------------
R = Path.home() / "Downloads" / "R75-H19" / "_referencias"
W = R / "_analisis" / "_work_sin_gemini" / "t8"
if (R / "t8.mp4").exists() and (W / "b_boca.json").exists():
    import sin_gemini as SG  # noqa: E402
    ff = json.loads((W / "b_features.json").read_text(encoding="utf-8"))
    boca = json.loads((W / "b_boca.json").read_text(encoding="utf-8"))
    d = json.loads((R / "_analisis" / "t8.json").read_text(encoding="utf-8"))
    cl, _ = SG.clasificar_b(str(R / "t8.mp4"), d["dur_s"], [{"t0": p["t0"], "t1": p["t1"]} for p in d["planos"]], ff, boca, None)
    quien = [c["quien"][0] for c in cl]
    doctor = [2, 3, 5, 6, 8, 12, 13, 17]     # planos (1-based) con el médico a cámara, mirados en cuadros (sheet) el 24-10
    chk("REAL t8: el médico (8 planos) sale a-roll", all(quien[i - 1] == "a" for i in doctor), "".join(quien))
    chk("REAL t8: la mujer del plano 10 (b-roll VO) ya NO es a-roll", quien[9] == "b", "")
    chk("REAL t8: 3D, manos, endcard no son a-roll", all(quien[i - 1] != "a" for i in (4, 9, 14, 16)), "")
else:
    skip("REAL t8", "no está R75-H19/_referencias")

# ---- 2. preparar_sombra --origen ----------------------------------------------------------------------------
T = Path(tempfile.mkdtemp(prefix="test_sombra_"))
orig = T / "R99-H88"
(orig / "ad1" / "edit" / "segs").mkdir(parents=True)
(orig / "ad1" / "clip.mp4").write_bytes(b"x")
(orig / "ad1" / "edit" / "final.mp4").write_bytes(b"x")
(orig / "ad1" / "edit" / "anclas.json").write_text("{}", encoding="utf-8")
(orig / "ad1" / "_INFORME.json").write_text("{}", encoding="utf-8")
(orig / "ad2").mkdir()
(orig / "b-roll").mkdir()
(orig / "b-roll" / "a.mp4").write_bytes(b"x")
job = {"proy": r"C:\Users\user\Downloads\R99\ad1", "otro": "C:/Users/user/Downloads/R99-H88/ad1/clip.mp4",
       "posix": "/c/Users/user/Downloads/R99-H88/x", "fin": r"C:\Users\user\Downloads\FINAL CLAUDE\R99-ad1.mp4",
       "banco": r"C:\Users\user\Downloads\BANCO CLIPS MENTRA LABS\a.mp4", "NO": r"C:\Users\user\Downloads\R990\ad1"}
(orig / "ad1" / "edit" / "job.json").write_text(json.dumps(job), encoding="utf-8")
(orig / "ad1" / "_FICHA.md").write_text(r"ver C:\Users\user\Downloads\R99\_referencias\_analisis\t8.json", encoding="utf-8")
(orig / "_edicion.json").write_text(json.dumps({"_default": {"entrega": r"C:\Users\user\Downloads\FINAL CLAUDE"},
                                                 "ad1": {"music": "referencias/R99-t8.wav"}, "ad2": {"music": "x"}}), encoding="utf-8")
(orig / "_referencias").mkdir()
(orig / "_referencias" / "t8.mp4").write_bytes(b"x")
dest, ent = T / "_SOMBRA-X", T / "_SOMBRA-X" / "_ENTREGA"
cmd = [sys.executable, str(EDIC / "scripts" / "analisis" / "preparar_sombra.py"), "--origen", str(orig), "--piezas", "ad1",
       "--destino", str(dest), "--entrega", str(ent), "--refs", "t8"]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
chk("--origen: rc 0", r.returncode == 0, (r.stdout + r.stderr)[-300:])
j = json.loads((dest / "ad1" / "edit" / "job.json").read_text(encoding="utf-8")) if (dest / "ad1" / "edit" / "job.json").exists() else {}
d_posix = dest.as_posix()
chk("alias `R99` y nombre `R99-H88` → sombra", j.get("proy", "").startswith(d_posix) and j.get("otro", "").startswith(d_posix) and j.get("posix", "").startswith(d_posix), str(j)[:200])
chk("FINAL CLAUDE → entrega con el mismo nombre de archivo", j.get("fin") == ent.as_posix() + "/R99-ad1.mp4", j.get("fin", ""))
chk("`R990` (otra carpeta) y BANCO CLIPS no se tocan", j.get("NO", "").endswith("R990\\ad1") and "BANCO CLIPS" in j.get("banco", ""), "")
chk("ficha de texto reescrita", d_posix in (dest / "ad1" / "_FICHA.md").read_text(encoding="utf-8"), "")
chk("sin intermedios (final.mp4, segs/, _INFORME.json)", not (dest / "ad1" / "edit" / "final.mp4").exists() and not (dest / "ad1" / "edit" / "segs").exists()
    and not (dest / "ad1" / "_INFORME.json").exists() and (dest / "ad1" / "clip.mp4").exists() and (dest / "b-roll" / "a.mp4").exists(), "")
ed = json.loads((dest / "_edicion.json").read_text(encoding="utf-8"))
chk("_edicion.json reducido a ad1 + entrega a la sombra", set(ed) == {"_default", "ad1"} and ed["ad1"]["entrega"] == ent.as_posix(), str(list(ed)))
chk("la referencia t8.mp4 se copió", (dest / "_referencias" / "t8.mp4").exists(), "")
chk("el destino no se resuelve como tanda", PS.nombre_sin_token(dest) == [], str(PS.nombre_sin_token(dest)))
chk("el destino real `_SOMBRA-REPLICA-2410` no se resuelve como tanda", PS.nombre_sin_token(Path("C:/Users/user/Downloads/_SOMBRA-REPLICA-2410")) == [],
    str(PS.nombre_sin_token(Path("C:/Users/user/Downloads/_SOMBRA-REPLICA-2410"))))
r2 = subprocess.run(cmd[:cmd.index("--destino") + 1] + [str(T / "H88-sombra")] + cmd[cmd.index("--destino") + 2:], capture_output=True, text=True, encoding="utf-8", errors="replace")
chk("destino con token H88 → aborta (no es rc 0)", r2.returncode != 0 and "tanda" in (r2.stdout + r2.stderr), (r2.stdout + r2.stderr)[-120:])
# ---- 3. modo H61 igual que antes ------------------------------------------------------------------------------
s = PS.reescribir(r"C:\Users\user\Downloads\FOUNDER\FOUNDER-H61-RENOVADA-5\ad1\01.mp4", Path("C:/g/corr"))
chk("modo H61: carpeta real → sombra", s.startswith(PS.SOMBRA.as_posix()), s)
s2 = PS.reescribir(r"C:\Users\user\Downloads\FINAL CLAUDE\FOUNDER-H61-RENOVADA-5-ad1.mp4", Path("C:/g/corr"))
chk("modo H61: FINAL CLAUDE → carpeta golden", s2 == "C:/g/corr", s2)
sc = subprocess.run([sys.executable, str(EDIC / "scripts" / "analisis" / "preparar_sombra.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
chk("modo H61 sin --corrida sale con aviso", sc.returncode != 0, (sc.stdout + sc.stderr)[-100:])

w = max(len(x[0]) for x in RES)
for n, e, dd in RES:
    print(f"{e:5} {n.ljust(w)}  {dd}")
f = [x for x in RES if x[1] == "FALLA"]
print(f"\n{sum(x[1] == 'PASA' for x in RES)} pasan · {len(f)} fallan · {sum(x[1] == 'SKIP' for x in RES)} skip")
sys.exit(1 if f else 0)
