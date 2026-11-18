# -*- coding: utf-8 -*-
"""test_prefijo_sufijo_musica.py — `prefijo_sufijo.py` completa la música desde el job (12-11, H74 ad1/ad5).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía:
  con el JSON mínimo de la ficha/CRITERIO `{"post": {"clip", "in", "dur", "musica": true}}`, `prefijo_sufijo.py <T> <p>
  --musica` daba `KeyError: 'musica_post'` (y después `'musica'`): el script exigía `musica`/`musica_post`/`musica_lufs` que
  sólo vive en el `job.json`. Los editores de H74 ad1/ad5 los agregaron a mano (filas EDITOR 12-11 de IMPREVISTOS); ad4
  (sufijo mudo, `musica: false`) puso `"musica": spine.wav` «sólo para que ganancias() no falle».
Ahora: `prefijo_sufijo.completar_musica(cfg, edit)` llena lo que falta (sin escribir el JSON): `musica` = `job.json`
`music` (relativa a `MUSIC/`), `musica_lufs` = `job.json` `music_lufs`, `musica_post` = `edit/_musica_post.wav`; y
`ganancias` no pide música cuando ningún tramo la lleva.
Trabaja en una tanda TEMPORAL (scratch): no toca H74 ni ninguna pieza real.

    python scripts/verificar/test_prefijo_sufijo_musica.py
    python scripts/verificar/test_prefijo_sufijo_musica.py <otro prefijo_sufijo.py>   # p. ej. el backup de _viejos (FALLA)
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
PS = EDIC / "scripts" / "componer" / "prefijo_sufijo.py"
SRC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else PS
WAV = "monton/HappyTimeStores.WAV"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def correr(tanda, pieza, *flags):
    prog = ("import sys; sys.argv = [%r, %r, %r, *%r]; src = open(%r, encoding='utf-8').read(); "
            "exec(compile(src, %r, 'exec'), {'__name__': '__main__', '__file__': %r})"
            % (str(PS), str(tanda), pieza, list(flags), str(SRC), str(PS), str(PS)))
    r = subprocess.run([sys.executable, "-c", prog], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(EDIC), timeout=300)
    return r.returncode, r.stdout + r.stderr


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


print(f"prefijo_sufijo: {SRC}\n")
if not (EDIC / "MUSIC" / WAV).exists():
    print(f"(sin {WAV}: no hay con qué probar)")
    sys.exit(0)
with tempfile.TemporaryDirectory() as td:
    T = Path(td) / "TEST-PS"
    # ---------------------------------------------------------------- 1 · el JSON mínimo de H74 ad1 (sólo post con música)
    e1 = T / "ad1" / "edit"
    e1.mkdir(parents=True)
    (e1 / "job.json").write_text(json.dumps({"music": WAV, "music_lufs": -30}), encoding="utf-8")
    (e1 / "prefijo_sufijo.json").write_text(json.dumps(
        {"post": {"clip": "endcard.mp4", "in": 0, "dur": 4.0, "musica": True}}), encoding="utf-8")
    rc, out = correr(T, "ad1", "--musica")
    chk("H74 ad1 · JSON mínimo `{post: {…, musica: true}}` + `--musica`: sin KeyError, rc 0",
        rc == 0 and "KeyError" not in out, f"→ rc {rc} {out.strip()[-160:]}")
    chk("H74 ad1 · crea `edit/_musica_post.wav` (sin pre: la misma pista entera)",
        (e1 / "_musica_post.wav").exists() and abs(dur(e1 / "_musica_post.wav") - dur(EDIC / "MUSIC" / WAV)) < 0.2)
    chk("H74 ad1 · el JSON de la pieza NO se reescribe (los defaults viven en memoria)",
        json.loads((e1 / "prefijo_sufijo.json").read_text(encoding="utf-8")) == {"post": {"clip": "endcard.mp4", "in": 0,
                                                                                         "dur": 4.0, "musica": True}})
    # ---------------------------------------------------------------- 2 · con prefijo de 2 s: musica_post = musica[2:]
    e2 = T / "ad2" / "edit"
    e2.mkdir(parents=True)
    (e2 / "job.json").write_text(json.dumps({"music": WAV}), encoding="utf-8")
    (e2 / "prefijo_sufijo.json").write_text(json.dumps(
        {"pre": {"clip": "doc.mp4", "in": 0, "dur": 2.0}, "post": {"clip": "endcard.mp4", "in": 0, "dur": 4.0}}),
        encoding="utf-8")
    rc, out = correr(T, "ad2", "--musica")
    chk("pre 2 s · `--musica` sin `musica` en el JSON: recorta la del job desde 2 s",
        rc == 0 and (e2 / "_musica_post.wav").exists()
        and abs(dur(e2 / "_musica_post.wav") - (dur(EDIC / "MUSIC" / WAV) - 2.0)) < 0.2, f"→ rc {rc} {out.strip()[-160:]}")
    # ---------------------------------------------------------------- 3 · en memoria: defaults y ganancias sin música
    ns = {"__name__": "prefijo_sufijo_test", "__file__": str(PS)}
    exec(compile(SRC.read_text(encoding="utf-8"), str(PS), "exec"), ns)
    cm = ns.get("completar_musica")
    chk("existe prefijo_sufijo.completar_musica(cfg, edit)", callable(cm))
    if callable(cm):
        cfg = {"post": {"clip": "x.mp4", "in": 0, "dur": 4.0, "musica": True}}
        cm(cfg, e1)
        chk("defaults: musica = MUSIC/<job.music> · musica_lufs = job.music_lufs (-30) · musica_post = edit/_musica_post.wav",
            Path(cfg.get("musica", "")) == EDIC / "MUSIC" / WAV and cfg.get("musica_lufs") == -30
            and Path(cfg.get("musica_post", "")) == e1 / "_musica_post.wav", f"→ {cfg}")
        cfg = {"post": {"clip": "x.mp4", "musica": True}, "musica": "C:/otra.wav", "musica_lufs": -28}
        cm(cfg, e1)
        chk("lo escrito a mano manda (musica / musica_lufs no se pisan)",
            cfg["musica"] == "C:/otra.wav" and cfg["musica_lufs"] == -28, f"→ {cfg}")
    try:
        g = ns["ganancias"]({"post": {"clip": "x.mp4", "dur": 8.4, "musica": False}}, None,
                            {"clip": "x.mp4", "dur": 8.4, "musica": False})
        chk("H74 ad4 · sufijo MUDO sin `musica` en el JSON: ganancias() no falla (0 dB)", g == (0.0, 0.0, 0.0), f"→ {g}")
    except Exception as ex:  # noqa: BLE001
        chk("H74 ad4 · sufijo MUDO sin `musica` en el JSON: ganancias() no falla (0 dB)", False, f"→ {type(ex).__name__}: {ex}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
