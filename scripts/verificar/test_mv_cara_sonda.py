# -*- coding: utf-8 -*-
"""test_mv_cara_sonda.py — la altura del sub se mide SOLA aunque no haya `master.ass` (12-11, H74 ad4/ad5, HERRAMIENTA ítem 10).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía (filas EDITOR 12-11 de IMPREVISTOS, H74 ad4/ad5):
  1) huevo-gallina: `subs.py` da ROJO «sin altura medida» si el job no trae `mv` ni `mv_zonas`, y `mv_cara.py` (la que mide esa
     altura) cortaba con «falta master.ass», que sólo existe DESPUÉS de subs. Los editores: `mv` 470 provisorio en el job →
     `--desde subs --hasta subs` (un quemado entero) → `mv_cara --ass` → sacar el `mv`.
  2) con k-bold (capa nítida sin halo) un texto ANGOSTO («Y», «Sí») no llega a 120 px por fila y `sondear` cortaba TODO con
     «sonda sin caja … (fuente no encontrada?)»; el editor de ad5 reescribió la sonda a mano con «HgHgHgHg».
Ahora: `mv_cara.ass_sonda(edit)` arma `edit/_master_sonda.ass` corriendo subs.py SIN quemar (`SUBS_SIN_QUEMAR`) sobre una copia del
job con `mv` provisorio (la altura no entra en la medida: la sonda re-posiciona); `sondear` saltea los textos angostos y una clave
sin ninguno medible se sondea con «HgHgHgHg»; y el paso `subs` de `editar.py` corre `mv_cara` ANTES de subs.py cuando la pieza no
tiene altura, re-lee `_edicion.json` y copia las zonas al job (como `cartel_auto` en el paso cartel).
Trabaja sobre COPIAS TEMPORALES de H70-LEAN ad4 (k-bold) y lee H72-LEAN ad2; no toca H74 ni ninguna pieza real. Tarda ~2-4 min
(rembg en el paso de editar).

    python scripts/verificar/test_mv_cara_sonda.py
    python scripts/verificar/test_mv_cara_sonda.py <mv_cara.py> [<editar.py>]   # p. ej. los backups de _viejos (FALLAN)
"""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
DL = EDIC.parent
MC = EDIC / "scripts" / "componer" / "mv_cara.py"
ED = EDIC / "editar.py"
SRC_MC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else MC
SRC_ED = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else ED
SUBS = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll") / "subs.py"
ANGOSTA = DL / "H72-LEAN" / "ad2" / "edit"        # k-bold con «Sí»: la sonda vieja cortaba
ORIG = DL / "H70-LEAN" / "ad4"                    # k-bold (estilo 5), pieza terminada
COPIAR = ("job.json", "timeline.json", "split_modos.json", "split.json", "compose.json", "av_nosubs.mp4", "carteles_split.json")

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def cargar(src, real, nombre):
    ns = {"__name__": nombre, "__file__": str(real)}
    exec(compile(Path(src).read_text(encoding="utf-8"), str(real), "exec"), ns)
    return ns


def clave(g):
    return (round(g["t0"], 2), g["nl"], g["txt"], g["firma"])


print(f"mv_cara: {SRC_MC}\neditar: {SRC_ED}\n")
if not ((ANGOSTA / "master.ass").exists() and (ORIG / "edit" / "av_nosubs.mp4").exists()):
    print("(sin H72-LEAN ad2 / H70-LEAN ad4 en disco: no hay con qué probar)")
    sys.exit(0)
M = cargar(SRC_MC, MC, "mv_cara_test")

# ---------------------------------------------------------------- 1 · texto angosto en k-bold (sin halo)
cab, ev = M["leer_ass"](ANGOSTA / "master.ass")
gr = M["grupos"](ev)
try:
    son = M["sondear_todo"](ANGOSTA, cab, gr)
    chk("H72-LEAN ad2 (k-bold, «Sí»): la sonda mide sin cortar y TODA clave (firma, renglones) tiene caja",
        {(g["firma"], g["nl"]) for g in gr} <= set(son), f"→ {len(son)} clave(s)")
except SystemExit as ex:
    chk("H72-LEAN ad2 (k-bold, «Sí»): la sonda mide sin cortar y TODA clave (firma, renglones) tiene caja", False, f"→ {str(ex)[:120]}")
solo = [dict(g, txt="Y") for g in gr[:3]]            # una clave cuyos textos son TODOS angostos (H74 ad5 «Y»)
try:
    son1 = M["sondear_todo"](ANGOSTA, cab, solo)
    v = son1.get((solo[0]["firma"], solo[0]["nl"]))
    chk("clave con SÓLO textos angostos («Y»): se sondea con «HgHgHgHg» (lo que hacía el editor a mano) y da una caja",
        bool(v) and v["top"] > v["bot"], f"→ {v}")
except SystemExit as ex:
    chk("clave con SÓLO textos angostos («Y»): se sondea con «HgHgHgHg» (lo que hacía el editor a mano) y da una caja", False,
        f"→ {str(ex)[:120]}")

with tempfile.TemporaryDirectory() as td:
    T = Path(td) / "TEST-MV"
    e = T / "ad4" / "edit"
    e.mkdir(parents=True)
    for n in COPIAR:
        if (ORIG / "edit" / n).exists():
            shutil.copy2(ORIG / "edit" / n, e / n)
    shutil.copytree(ORIG / "edit" / "fonts", e / "fonts")
    ed = json.loads((DL / "H70-LEAN" / "_edicion.json").read_text(encoding="utf-8"))
    for k in ("ad4", "_default"):
        for c in ("mv", "mv_hook", "mv_zonas"):
            (ed.get(k) or {}).pop(c, None)
    (T / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    # referencia: el master.ass que subs.py arma con la altura REAL (job con su `mv`/`mv_zonas`), sin quemar
    r = subprocess.run([sys.executable, str(SUBS), str(e / "job.json")], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env={**os.environ, "SUBS_SIN_QUEMAR": "1"}, cwd=str(EDIC), timeout=300)
    ref = e / "_ref.ass"
    chk("(preparación) subs.py arma el master.ass de referencia sin quemar", r.returncode == 0 and (e / "master.ass").exists(),
        f"→ rc {r.returncode} {(r.stdout + r.stderr).strip()[-160:]}")
    if (e / "master.ass").exists():
        (e / "master.ass").replace(ref)
    # la pieza «sin altura»: el job sin `mv`/`mv_hook`/`mv_zonas` (H74 ad4/ad5 antes de medir)
    jj = json.loads((e / "job.json").read_text(encoding="utf-8"))
    for c in ("mv", "mv_hook", "mv_hookonly", "mv_zonas"):
        jj.pop(c, None)
    (e / "job.json").write_text(json.dumps(jj, ensure_ascii=False, indent=1), encoding="utf-8")
    job_antes = (e / "job.json").read_bytes()

    # ------------------------------------------------------------ 2 · mv_cara arma su propia sonda (sin master.ass)
    fn = M.get("ass_sonda")
    chk("existe mv_cara.ass_sonda(edit) (sonda propia cuando falta master.ass)", callable(fn))
    if callable(fn):
        try:
            sa = Path(fn(e))
            ok = sa.exists()
        except SystemExit as ex:
            sa, ok = None, False
            print("   ", str(ex)[:200])
        chk("ass_sonda → `edit/_master_sonda.ass`; no deja master.ass, final.mp4 ni `_job_sonda.json`; job.json intacto",
            ok and sa.name == "_master_sonda.ass" and not (e / "master.ass").exists() and not (e / "final.mp4").exists()
            and not (e / "_job_sonda.json").exists() and (e / "job.json").read_bytes() == job_antes)
        if ok:
            g1 = sorted(map(clave, M["grupos"](M["leer_ass"](sa)[1])), key=repr)
            g0 = sorted(map(clave, M["grupos"](M["leer_ass"](ref)[1])), key=repr)
            chk("la sonda SIN altura mide lo mismo que el master.ass CON altura (mismos eventos, renglones, textos y capas)",
                g1 == g0 and len(g0) > 10, f"→ {len(g1)} vs {len(g0)} grupos")
            sa.unlink()

    # ------------------------------------------------------------ 3 · el paso `subs` de editar mide solo (dry y real)
    EDT = cargar(SRC_ED, ED, "editar_test")
    cfg = EDT["Cfg"](T)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        EDT["_cmds_pieza"]("subs", T, "ad4", cfg, {}, False, dry=True)
    chk("editar -n · pieza sin `mv` ni `mv_zonas`: el paso subs anuncia `mv_cara.py` ANTES de subs.py",
        "mv_cara.py" in buf.getvalue(), f"→ {[ln.strip()[:100] for ln in buf.getvalue().splitlines() if 'mv' in ln][:3]}")
    ed2 = json.loads((T / "_edicion.json").read_text(encoding="utf-8"))
    ed2.setdefault("ad4", {})["mv"] = 470
    cfg2 = EDT["Cfg"](T)
    cfg2.ed = ed2
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        EDT["_cmds_pieza"]("subs", T, "ad4", cfg2, {}, False, dry=True)
    chk("editar -n · pieza CON `mv` declarado: no mide (nada cambia)", "mv_cara.py" not in buf.getvalue())
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        cs = EDT["_cmds_pieza"]("subs", T, "ad4", cfg, {}, False, dry=False)
    out = buf.getvalue()
    jj = json.loads((e / "job.json").read_text(encoding="utf-8"))
    edz = (json.loads((T / "_edicion.json").read_text(encoding="utf-8")).get("ad4") or {}).get("mv_zonas")
    chk("editar (real) · el paso subs midió: `_edicion.json[ad4].mv_zonas` guardadas y copiadas al job",
        bool(edz) and jj.get("mv_zonas") == sorted([float(x[0]), float(x[1]), x[2]] for x in edz),
        f"→ edicion {edz} · job {jj.get('mv_zonas')} · {[ln.strip()[:120] for ln in out.splitlines() if '!!' in ln or 'MV_ZONAS' in ln][:3]}")
    chk("editar (real) · sin master.ass de más (la sonda es `_master_sonda.ass`) y el paso sigue con subs.py",
        not (e / "master.ass").exists() and bool(cs) and any("subs.py" in str(x) for x in cs[-1]))
    if jj.get("mv_zonas"):
        r = subprocess.run([sys.executable, str(SUBS), str(e / "job.json")], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env={**os.environ, "SUBS_SIN_QUEMAR": "1"}, cwd=str(EDIC), timeout=300)
        chk("subs.py con el job medido: sin ROJO «sin altura medida»", r.returncode == 0 and "sin altura medida" not in r.stdout + r.stderr,
            f"→ rc {r.returncode} {(r.stdout + r.stderr).strip()[-160:]}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
