# -*- coding: utf-8 -*-
"""test_hook_mas_cuerpo_costura.py — 28-10 (H66-R1 completos): `hook_mas_cuerpo.py`
(1) `--musica` GANA sobre la música de `_edicion.json` (aviso «PISA» de una línea) y no toca los json; sin `--musica`, la de
    `_edicion.json`; el `edit/job.json` del hook ya NO cuenta (28-10 tarde, A6: sin las dos → frena pidiendo --musica);
(2) el chequeo `!! MICRO-PLANO` de la costura con LUZ mide los cortes sobre la composición SIN la luz: la luz (leak 2,4×)
    da 2 «cortes» falsos al scene-detect (subida + apagado ~0,27 s después), pero un plano real corto sigue saliendo.
Uso: python scripts/verificar/test_hook_mas_cuerpo_costura.py   (exit 0 = pasa; videos sintéticos 270×480 en tmp, ~10 s)
"""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import hook_mas_cuerpo as H  # noqa: E402
import micro_plano as MP  # noqa: E402

# 03-11 (F2): MUSIC/ no está versionada; en un worktree la música se lee del VIVO por RUTA ABSOLUTA (sólo lectura).
VIVO_MUSIC = Path.home() / "Downloads" / "EdicionClaude" / "MUSIC"
if not H.MUSICA.exists() and VIVO_MUSIC.exists():
    H.MUSICA = VIVO_MUSIC

NOW = 0x08000000 if sys.platform == "win32" else 0
LEAK = Path.home() / ".claude" / "skills" / "edicion-aroll" / "assets" / "lightleak-calido.mp4"
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def musica(proy, ad, dada):
    H.MUSICA_DADA = dada
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        p = H.musica_de(proy, ad)
    return p, buf.getvalue()


def color(c, d):
    return ["-f", "lavfi", "-i", f"color={c}:s=270x480:r=30:d={d}"]


def main():
    tmp = Path(tempfile.mkdtemp(prefix="test_hmc_"))
    # ---- (1) precedencia de la música ----
    proy = tmp / "PROY"
    (proy / "ad1" / "edit").mkdir(parents=True)
    (proy / "ad2" / "edit").mkdir(parents=True)
    (proy / "_edicion.json").write_text(json.dumps({"ad1": {}, "ad2": {"music": "monton/HappyUpbeat.WAV"}}), encoding="utf8")
    (proy / "ad1" / "edit" / "job.json").write_text(json.dumps({"music": "monton/Corporate Inspirational.WAV"}), encoding="utf8")
    (proy / "ad2" / "edit" / "job.json").write_text(json.dumps({"music": ""}), encoding="utf8")
    antes = {q: q.read_bytes() for q in proy.rglob("*.json")}
    p, o = musica(proy, "ad1", "monton/Chill Coffee Groove.WAV")
    chk("--musica gana (el job.json del hook ya no cuenta, 28-10)", p.name == "Chill Coffee Groove.WAV", p.name)
    chk("una línea, sin «PISA» por el job.json del hook (28-10)", o.count("\n") == 1 and "PISA" not in o, o)
    p, o = musica(proy, "ad2", "monton/Lounge Sax Groove.WAV")
    chk("--musica pisa la de _edicion.json", p.name == "Lounge Sax Groove.WAV" and "PISA" in o and "_edicion.json" in o, o)
    p, o = musica(proy, "ad1", "monton/Corporate Inspirational.WAV")
    chk("misma canción que el json: sin aviso PISA", p.name == "Corporate Inspirational.WAV" and "PISA" not in o, o)
    try:
        p, o = musica(proy, "ad1", None)
        chk("sin --musica y sin _edicion.json: FRENA (ya no cae al job.json del hook, 28-10)", False, p)
    except SystemExit as ex:
        chk("sin --musica y sin _edicion.json: FRENA (ya no cae al job.json del hook, 28-10)",
            "--musica" in str(ex.code) and "job.json" in str(ex.code), ex.code)
    p, o = musica(proy, "ad2", None)
    chk("sin --musica: la de _edicion.json (como antes)", p.name == "HappyUpbeat.WAV", p.name)
    chk("los json del hook NO se tocan", all(q.read_bytes() == b for q, b in antes.items()))
    if (H.MUSICA / "Funky Day.WAV").exists() and (H.MUSICA / "monton" / "Funky Day.WAV").exists():
        p, o = musica(proy, "ad1", "Funky Day.WAV")
        chk("sólo el nombre: la de monton/ (no la homónima recuperada de MUSIC/)", p.parent.name == "monton", str(p))
    H.MUSICA_DADA = None
    # ---- (2) micro-plano de la costura con luz ----
    norm = "setpts=PTS-STARTPTS,fps=30,format=yuv420p"
    # dos planos (hook rojo 2 s → cuerpo azul 2 s): UN corte real en 2,0
    ins2 = color("red", 2) + color("blue", 2)
    fc2 = f"[0:v]{norm}[h];[1:v]{norm}[b];[h][b]concat=n=2:v=1:a=0[v0]"
    cs = H.cortes_costura(ins2, fc2, 0.5, 3.5, tmp)
    chk("sin luz: 1 corte en la costura (2,0 s)", len(cs) == 1 and abs(cs[0] - 2.0) < 0.05, cs)
    # tres planos con uno real de 0,2 s en el medio (la vieja cola de crudo): se sigue viendo
    ins3 = color("red", 2) + color("white", 0.2) + color("blue", 2)   # luma distinta (rojo→verde casi no puntúa)
    fc3 = f"[0:v]{norm}[h];[1:v]{norm}[t];[2:v]{norm}[b];[h][t][b]concat=n=3:v=1:a=0[v0]"
    cs3 = H.cortes_costura(ins3, fc3, 0.5, 3.7, tmp)
    mic3 = H.micros_costura(cs3, MP.PISO - MP.TOL)
    chk("plano REAL de 0,2 s: sigue saliendo MICRO-PLANO", len(mic3) == 1 and abs(mic3[0][1] - mic3[0][0] - 0.2) < 0.05, (cs3, mic3))
    # la luz de la costura sobre los dos planos: el scene-detect del mp4 FINAL ve más «cortes» (el falso), la medición nueva 1
    if LEAK.exists():
        lkd, vel = 1.001 / 2.4, 2.4
        ts = max(0.0, 2.0 + H.GAP / 2 - (0.5 / 1.001) * lkd)
        out = tmp / "con_luz.mp4"
        fc = (fc2 + f";[2:v]setpts=PTS/{vel},scale=270:480,fps=30,format=gbrp,tpad=start_duration={ts:.3f}:start_mode=add:"
              f"stop_duration=0.2:stop_mode=add:color=black[lk];[v0]format=gbrp[v1];"
              f"[v1][lk]blend=all_mode=screen:shortest=0:repeatlast=1,format=yuv420p[v]")
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", *ins2, "-i", str(LEAK), "-filter_complex", fc, "-map", "[v]", "-t", "4",
                            "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(out)],
                           capture_output=True, text=True, creationflags=NOW)
        cs_out = MP.scene_cortes(out, desde=0.5, hasta=3.5) if not r.returncode else []
        chk("con luz el mp4 final da >1 «corte» (el falso positivo de H66)", len(cs_out) > len(cs), (r.stderr[-200:], cs_out))
        chk("con luz la medición nueva (sin luz) da 0 micro-planos",
            not H.micros_costura(cs, MP.PISO - MP.TOL))
    else:
        print("(sin el leak de la skill: casos con luz salteados)")
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{'OK' if not fallas else 'FALLAN ' + str(len(fallas))}")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
