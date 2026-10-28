# -*- coding: utf-8 -*-
"""test_huecos_broll_sufijo.py — 28-10 (H67-SI ad1): `huecos_broll` (3 s y `--legacy --max 4.0`) trata el PREFIJO/SUFIJO de
`prefijo_sufijo.py` (endcard/placa/plano mudo) como cobertura «algo distinto», NO como a-roll full. Con prefijo, los datos de edit/
(compose, zooms…) se corren +prefijo_s y los de `_edicion.json` (cartel, post_fx) no. Un rojo REAL antes de la endcard sigue rojo.
Fixture sintético en tmp (av_nosubs de 16x16 negro con ffmpeg). Uso: python scripts/verificar/test_huecos_broll_sufijo.py (exit 0 = pasa)"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
GATE = EDIC / "scripts" / "verificar" / "huecos_broll.py"
FLAGS = (0x08000000 | 0x00004000) if sys.platform == "win32" else 0      # CREATE_NO_WINDOW | BELOW_NORMAL_PRIORITY_CLASS
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def correr(av, out_end, pre=0.0, post=0.0, aplicado=True, json_ps=True, pips=(), cartel=None, legacy=False):
    """pieza falsa: av_nosubs de `av` s; timeline con out_end (ya corrido +pre, como lo deja --aplicar); b-roll `pips` en tiempo
    del A-ROLL; `cartel` (desde, hasta) en tiempo del ENTREGABLE (_edicion.json). → (rc, salida)."""
    T = Path(tempfile.mkdtemp(prefix="test_huecos_suf_"))
    try:
        E = T / "ad1" / "edit"
        E.mkdir(parents=True)
        tl = {"out_end": out_end, "words": [], "takes": []}
        if aplicado:
            tl.update(prefijo_s=pre, sufijo_s=post, out_total=round(out_end + post, 3))
        (E / "timeline.json").write_text(json.dumps(tl), encoding="utf-8")
        if json_ps:
            cfg = {"musica": "x.wav"}
            if pre:
                cfg["pre"] = {"clip": "C:/x/plano_mudo.mp4", "in": 0, "dur": pre}
            if post:
                cfg["post"] = {"clip": "C:/x/animar_endcard_1.mp4", "in": 0, "dur": post}
            (E / "prefijo_sufijo.json").write_text(json.dumps(cfg), encoding="utf-8")
        (E / "compose.json").write_text(json.dumps({"pips": [{"t0": a, "t1": b} for a, b in pips]}), encoding="utf-8")
        ed = {"ad1": {}}
        if cartel:
            ed["ad1"]["cartel"] = [{"texto": "X", "opts": f"--desde {cartel[0]} --hasta {cartel[1]}"}]
        (T / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s=16x16:d={av}:r=30", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", str(E / "av_nosubs.mp4")], check=True, creationflags=FLAGS)
        args = [sys.executable, str(GATE), str(E)] + (["--legacy", "--max", "4.0"] if legacy else [])
        r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=FLAGS)
        return r.returncode, r.stdout + r.stderr
    finally:
        shutil.rmtree(T, ignore_errors=True)


# a-roll de 6 s con b-roll 2,5-3,5 (TH 2,5 s + 2,5 s) + endcard-sufijo de 4 s → av 10 s
for leg, m in ((False, "3 s"), (True, "4 s")):
    rc, out = correr(10, 6, post=4, pips=[(2.5, 3.5)], legacy=leg)
    chk(f"[{m}] sufijo endcard 6-10 aplicado y compuesto → verde (H67-SI)", rc == 0, out)
    rc, out = correr(10, 6, post=4, pips=[(2.5, 3.5)], aplicado=False, json_ps=False, legacy=leg)
    chk(f"[{m}] sin prefijo_sufijo (timeline sin claves) → la cola cuenta como a-roll → rojo (como antes)", rc == 1, out)
    rc, out = correr(10, 6, post=4, pips=[(2.5, 3.5)], aplicado=False, legacy=leg)
    chk(f"[{m}] prefijo_sufijo.json SIN --aplicar → no descuenta → rojo", rc == 1, out)
    rc, out = correr(6, 6, post=4, pips=[(2.5, 3.5)], legacy=leg)
    chk(f"[{m}] aplicado sin --fuentes (av = sólo a-roll 6 s) → verde", rc == 0, out)
    rc, out = correr(10, 6, post=4, pips=[(0.5, 1.0)], legacy=leg)
    chk(f"[{m}] rojo REAL antes de la endcard (a-roll 1-6 = 5 s) → sigue rojo", rc == 1 and "1.00-  6.00" in out, out)
    rc, out = correr(12, 6, post=4, pips=[(2.5, 3.5)], legacy=leg)
    chk(f"[{m}] av_nosubs de 12 s ≠ 6+4 → no descuenta (aviso) → rojo", rc == 1 and "no coincide" in out, out)
    # PREFIJO 4 s + a-roll 6 s + sufijo 4 s (av 14; out_end = 10, ya corrido): el b-roll 2,5-3,5 (a-roll) cae en 6,5-7,5
    rc, out = correr(14, 10, pre=4, post=4, pips=[(2.5, 3.5)], legacy=leg)
    chk(f"[{m}] prefijo + sufijo: b-roll de compose corrido +4 (6,5-7,5) → verde", rc == 0, out)
    rc, out = correr(10, 10, pre=4, pips=[(2.5, 3.5)], legacy=leg)
    chk(f"[{m}] sólo prefijo (sin sufijo, av 10 s) → verde", rc == 0, out)
    rc, out = correr(14, 10, pre=4, post=4, legacy=leg)
    chk(f"[{m}] prefijo + sufijo sin b-roll: a-roll 4-10 = 6 s → rojo (sólo se descuentan prefijo y sufijo)",
        rc == 1 and "4.00- 10.00" in out, out)
# 3 s: el cartel de _edicion.json va DESPUÉS de --aplicar (tiempo del entregable): NO se corre
rc, out = correr(14, 10, pre=4, post=4, cartel=(6.5, 7.5))
chk("[3 s] prefijo: cartel de _edicion.json 6,5-7,5 (tiempo del entregable, sin correr) → verde", rc == 0, out)
rc, out = correr(14, 10, pre=4, post=4, cartel=(2.5, 3.5))
chk("[3 s] prefijo: cartel 2,5-3,5 cae en el prefijo (no se corre) → a-roll 4-10 sin evento → rojo", rc == 1, out)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
