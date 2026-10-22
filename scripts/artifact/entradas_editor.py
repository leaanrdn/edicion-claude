"""V9c — ENTRADA del b-roll en el editor de retoques (lectura/escritura de luz y whip en el inicio de cada b-roll).

La entrada de un b-roll es lo que pasa en el cuadro donde ARRANCA (t0), entre las cosas que el motor ya sabe hacer:
  corte  — de golpe (el default de la casa para el b-roll)
  luz    — la luz rápida (`fx_pass`): se agrega t0 a los cortes con luz → flags `--cuts … --every 1 [--salvo …]` dentro del `fx` de
           `_edicion.json` (mismo lugar donde V8b guarda la apertura). La guarda «dos luces a < 2 s» la sigue poniendo fx_pass.
  whip   — el whip espejo (`whip_espejo.py`): se aplica sobre `av_nosubs.mp4` ANTES de subs (RUNBOOK PASO 4.ter); queda
           `edit/av_nosubs_sinwhip.mp4` (el original) y `edit/whips.json` {t:[…], av_mtime}. Un rebuild o un zoom re-hacen
           `av_nosubs.mp4` y se llevan los whips: `aplicar_editor` los vuelve a poner (por eso `whips.json` sólo vale mientras
           `av_nosubs.mp4` no cambió desde `av_mtime`).
  asienta — (sólo INSERT, split.json `apertura` s): la imagen nace más grande y desenfocada y se asienta (default 0,2 s).
Un corte con whip va SIN luz (RUNBOOK): sale de la luz con `--salvo`.
"""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL = Path.home() / ".claude" / "skills" / "edicion-aroll"
EDIC = Path(__file__).resolve().parents[2]
WHIP = EDIC / "whip_espejo.py"
TOL = 0.1          # un b-roll arranca «en» una luz/whip si están a menos de esto (s)
MIN_SEP = 2.0      # dos luces a menos de esto se leen como un parpadeo (fx_pass.MIN_SEP)


def _fx_pass():
    """el módulo fx_pass (sólo se IMPORTA: plan_luces/cuts_from_timeline; no se modifica)."""
    if "fx_pass" in sys.modules:
        return sys.modules["fx_pass"]
    sys.path.insert(0, str(SKILL))
    sp = importlib.util.spec_from_file_location("fx_pass", SKILL / "scripts" / "fx_pass.py")
    m = importlib.util.module_from_spec(sp)
    # V19d: SIN redirigir stdout al importar — fx_pass hace `sys.stdout.reconfigure(...)` y un StringIO no lo tiene: el import fallaba
    # en silencio (`luces_vigentes` devolvía [] siempre y la página no veía las luces ya aplicadas).
    sp.loader.exec_module(m)
    sys.modules["fx_pass"] = m
    return m


def _flotes(tok, i):
    """tokens numéricos que siguen a tok[i] → (lista, índice siguiente)."""
    out, j = [], i + 1
    while j < len(tok):
        try:
            out.append(float(tok[j]))
        except ValueError:
            break
        j += 1
    return out, j


def parse_fx(fx):
    """fx (string) → {every, cuts|None, salvo, min_sep, resto (tokens que no son de luces)}."""
    t, p, resto, i = str(fx).split(), {"every": 1, "cuts": None, "salvo": [], "min_sep": MIN_SEP, "luz_ms": {}}, [], 0
    while i < len(t):
        k = t[i]
        if k == "--luz-ms":       # V19d: `T=MS` por luz
            i += 1
            while i < len(t) and "=" in t[i] and not t[i].startswith("-"):
                try:
                    a_, b_ = t[i].split("=")
                    p["luz_ms"][float(a_)] = float(b_)
                except ValueError:
                    pass
                i += 1
        elif k == "--cuts":
            p["cuts"], i = _flotes(t, i)
        elif k == "--salvo":
            p["salvo"], i = _flotes(t, i)
        elif k in ("--every", "--min-sep") and i + 1 < len(t):
            try:
                p["every" if k == "--every" else "min_sep"] = int(float(t[i + 1])) if k == "--every" else float(t[i + 1])
            except ValueError:
                pass
            i += 2
        else:
            resto.append(k)
            i += 1
    p["resto"] = resto
    return p


def luces_vigentes(edit, fx):
    """tiempos (s de video) donde el `fx` actual pone una LUZ. [] si no hay cortes/timeline o `--every 0`."""
    p = parse_fx(fx)
    try:
        fp = _fx_pass()   # (20-10: luces de salto de plano con --every 0, sólo piezas nuevas — scripts/comun/fx_default.py)
        cuts = p["cuts"] or (fp.cuts_from_timeline(str(Path(edit) / "timeline.json")) if (Path(edit) / "timeline.json").exists() else [])
        # 20-10: con `--every 0` quedan las luces de SALTO DE PLANO dentro de la voz (mismo criterio que fx_pass.main)
        if str(EDIC / "scripts") not in sys.path:
            sys.path.insert(0, str(EDIC / "scripts"))
        from comun import fx_default as _fxd
        saltos = fp.saltos_from_timeline(str(Path(edit) / "timeline.json")) if (p["every"] == 0 and not p["cuts"] and _fxd.saltos_activos(edit)
                                                                                 and (Path(edit) / "timeline.json").exists()) else None
        with contextlib.redirect_stdout(io.StringIO()):
            return list(fp.plan_luces(cuts, p["every"], p["salvo"], p["min_sep"], saltos)[0])
    except Exception:  # noqa: BLE001
        return []


LUZ_MS_MIN, LUZ_MS_MAX = 150, 900     # V19d: rango de la duración por luz (= fx_pass.LUZ_MS_*)
LUZ_MS_DEF = 417                       # 1,001 s del asset / SPEED 2,4 (la luz de siempre)


def ms_vigentes(fx):
    """V19d: {t: ms} de las luces con duración propia en el `fx` (`--luz-ms T=MS`)."""
    return dict(parse_fx(fx)["luz_ms"])


def escribir_fx(fx, luces, whips, luz_ms=None):
    """fx nuevo: los flags que no son de luces quedan igual; luces → `--cuts … --every 1`, sin luces → `--every 0`;
    los cortes con whip van en `--salvo` (sin luz). V19d: `luz_ms` = {t: ms} (None = conservar los del fx actual que sigan
    cayendo en una luz; {} = ninguno) → `--luz-ms T=MS …` (sólo los que difieren del default)."""
    p = parse_fx(fx)
    out = list(p["resto"])
    if luces:
        out += ["--cuts", *[f"{t:g}" for t in sorted(luces)], "--every", "1"]
        if p["min_sep"] != MIN_SEP:
            out += ["--min-sep", f"{p['min_sep']:g}"]
        if whips:
            out += ["--salvo", *[f"{t:g}" for t in sorted(whips)]]
        lm = p["luz_ms"] if luz_ms is None else luz_ms
        lm = {t: m for t, m in lm.items() if cerca(luces, t, 0.06)}
        if lm:
            out += ["--luz-ms", *[f"{t:g}={int(round(m))}" for t, m in sorted(lm.items())]]
    else:
        out += ["--every", "0"]
    return " ".join(out)


def cerca(lista, t, tol=TOL):
    return any(abs(x - t) <= tol for x in lista)


def separacion_ok(luces, min_sep=MIN_SEP):
    """→ lista de luces que fx_pass dejaría SECAS por estar a < min_sep de la anterior."""
    secas, ult = [], -1e9
    for t in sorted(luces):
        if t - ult < min_sep:
            secas.append(t)
        else:
            ult = t
    return secas


def ms_defecto(luces, leak_speed=2.4, min_sep=MIN_SEP):
    """V19d: {t: ms de siempre} de cada luz que fx_pass pone (alterna A/B; las SECAS no cuentan): A = 1001/velocidad (≈417),
    B = A/1,18 (≈353). Con `--luz-ms` la luz dura lo pedido, en A y en B."""
    secas = separacion_ok(luces, min_sep)
    out, k = {}, 0
    for t in sorted(luces):
        if t in secas:
            continue
        out[t] = round(1001.0 / (leak_speed if k % 2 == 0 else leak_speed * 1.18))
        k += 1
    return out


def variantes(luces, min_sep=MIN_SEP):
    """V19d: {t: 'A'|'B'} (alternancia de fx_pass sobre las luces que SÍ salen)."""
    secas = separacion_ok(luces, min_sep)
    return {t: ("A" if k % 2 == 0 else "B") for k, t in enumerate([x for x in sorted(luces) if x not in secas])}


def leak_preview(out_dir):
    """V19d: vista previa LIVIANA de los dos lightleak-calido REALES para la página (modo `screen` sobre el video): 270×480 (mismo
    estiramiento 9:16 que fx_pass), 30 cuadros, h264 sin audio. → dict `leak` para los datos de la pieza (siempre se devuelve; los
    archivos se hacen una vez). Ver `analisis/EDITOR-RETOQUES-PROGRESO.md` § V19d."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    arch = {}
    for var, nombre in (("A", "lightleak-calido.mp4"), ("B", "lightleak-calido-b.mp4")):
        src, dst = SKILL / "assets" / nombre, out_dir / f"leak-{var.lower()}.mp4"
        if src.exists() and (not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime):
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", "scale=270:480,fps=30,format=yuv420p", "-an",
                            "-c:v", "libx264", "-crf", "27", "-preset", "slow", "-movflags", "+faststart", str(dst)],
                           capture_output=True, **_SV())
        if dst.exists():
            arch[var] = dst.name
    return {"archivos": arch, "dur_nativa_ms": 1001, "pico_ms": 500, "blend": "screen", "ms_def": {"A": LUZ_MS_DEF, "B": round(1001 / (2.4 * 1.18))},
            "ms_min": LUZ_MS_MIN, "ms_max": LUZ_MS_MAX,
            "como": "reproducir leak-<A|B>.mp4 con mix-blend-mode:screen sobre el cuadro; velocidad = 1001/ms; el pico (a los 500 ms nativos = ms/2) cae en el corte"}


def _SV():
    try:
        sys.path.insert(0, str(EDIC / "scripts"))
        from sistema.sin_ventana import kwargs_sin_ventana
        return kwargs_sin_ventana()
    except Exception:  # noqa: BLE001
        return {}


# ---------- whip ----------
def leer_whips(edit):
    """tiempos con whip VIGENTES en `av_nosubs.mp4` (los de whips.json, si el av no cambió desde que se aplicaron)."""
    edit = Path(edit)
    f, av = edit / "whips.json", edit / "av_nosubs.mp4"
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
        if av.exists() and av.stat().st_mtime <= float(d.get("av_mtime", 0)) + 2:
            return [float(x) for x in d.get("t") or []]
    except Exception:  # noqa: BLE001
        pass
    return []


def aplicar_whips(edit, tiempos, correr, py):
    """Deja `av_nosubs.mp4` con whips en `tiempos` (s de video) partiendo SIEMPRE de la base sin whip. [] = sin whips.
    `correr(cmd, seco)` = el runner del aplicador. → rc."""
    edit = Path(edit)
    av, sin, wj = edit / "av_nosubs.mp4", edit / "av_nosubs_sinwhip.mp4", edit / "whips.json"
    valido = wj.exists() and av.exists() and _vigente(wj, av)
    if valido and sin.exists():
        base = sin                              # el av trae whips: la base limpia es el respaldo
    else:
        shutil.copy2(av, sin)                   # el av es limpio (recién build/zoom): ese es el respaldo
        base = sin
    if not tiempos:
        if valido and sin.exists():
            shutil.copy2(sin, av)
        wj.unlink(missing_ok=True)
        return 0
    tmp = edit / "av_nosubs_whip.mp4"
    rc = correr([py, str(WHIP), str(base), str(tmp), "--en", *[f"{t:.3f}" for t in sorted(tiempos)]], False)
    if rc or not tmp.exists():
        tmp.unlink(missing_ok=True)
        return rc or 1
    os.replace(tmp, av)
    wj.write_text(json.dumps({"t": [round(t, 3) for t in sorted(tiempos)], "av_mtime": av.stat().st_mtime}), encoding="utf-8")
    return 0


def _vigente(wj, av):
    try:
        return av.stat().st_mtime <= float(json.loads(wj.read_text(encoding="utf-8")).get("av_mtime", 0)) + 2
    except Exception:  # noqa: BLE001
        return False
