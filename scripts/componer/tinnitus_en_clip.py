# -*- coding: utf-8 -*-
"""tinnitus_en_clip.py — pone el TONO de tinnitus (SONIDOS/tinnitus-4000hz.mp3) sobre UN b-roll elegido a mano.

    python scripts/componer/tinnitus_en_clip.py <carpeta pieza> <entregable.mp4> T0 T1 [--db 12] [--dry]

Para cuando `sonido_broll.py` no elige el clip pedido (p. ej. «el b-roll que entra DESPUÉS de decir pitido en el oído»:
el script sólo toma el clip que CONTIENE el inicio de la mención). Misma receta que sonido_broll: nivel = `--db` (12)
por debajo de la voz de ese tramo (RMS de los 50 ms más fuertes), fades 0,06/0,25 s, la mezcla de la pieza no se toca
(limitador local por bloques de 10 ms sólo sobre lo agregado). Parte de `edit/_sonido_broll_base.mp4` si el entregable
es el que dejó sonido_broll (idempotente); si no, del entregable tal cual. Va DESPUÉS de `editar.py --hasta fx`
(con `"sonido_broll": {"ambiente": false}` para que no suene el ambiente en ese mismo clip: nunca dos sonidos a la vez).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sonido_broll as SB  # noqa: E402

TONO_MIN_S = 1.2  # Leandro 24-10: el tinnitus nunca dura menos de 1,2 s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pieza")
    ap.add_argument("entregable")
    ap.add_argument("t0", type=float)
    ap.add_argument("t1", type=float)
    ap.add_argument("--db", type=float, default=12.0)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    # 24-10 (Leandro): «el sonido de tinnitus NO debe durar menos de 1.2segs» (H63-V2 ad2/ad4/ad5 salieron con 0,70-0,84 s).
    if a.t1 - a.t0 < TONO_MIN_S - 1e-6:
        sys.exit(f"⛔ tono de {a.t1 - a.t0:.2f} s: el tinnitus dura como MÍNIMO {TONO_MIN_S} s (Leandro 24-10). "
                 f"Ventana ≥ {TONO_MIN_S} s (reglas/TRANSICIONES-RITMO-SONIDO.md § Sonido sobre el b-roll).")
    pieza, ent = Path(a.pieza), Path(a.entregable)
    edit = pieza / "edit"
    base, info_p = edit / "_sonido_broll_base.mp4", edit / "_sonido_broll.json"
    st = ent.stat()
    info = json.loads(info_p.read_text(encoding="utf-8")) if info_p.exists() else {}
    if info.get("salida") == [st.st_size, st.st_mtime_ns] and base.exists():
        src = base                                   # el entregable ya es base + sonidos: se parte de la base limpia
    else:
        src = ent                                    # entregable recién salido de fx = base limpia
        if not a.dry:
            shutil.copy2(ent, base)
            src = base
    SB.CH = SB.canales(src)
    mix = SB.leer_audio(src)
    d = a.t1 - a.t0
    tono = SB.leer_audio(SB.TONO, 0, d)
    ref = SB.voz_db(mix, a.t0, a.t1)
    g = 10 ** ((ref - a.db - SB.rms_db(tono)) / 20)
    tono = SB.fades(tono * g, 0.06, 0.25)
    out = mix.copy()
    i0 = int(a.t0 * SB.SR)
    n = min(len(tono), len(out) - i0)
    out[i0:i0 + n] += tono[:n]
    print(f"   tinnitus_en_clip: {a.t0:.3f}-{a.t1:.3f} s ({a.db:g} dB bajo la voz {ref:.1f} dB)")
    if a.dry:
        return 0
    add = out - mix
    lim = np.ones(len(out), dtype=np.float32)
    if np.any(np.abs(out) > 0.95):
        gg = np.min(np.clip((0.95 - np.abs(mix)) / np.maximum(np.abs(add), 1e-9), 0.0, 1.0), axis=1)
        b = 480
        nb = -(-len(gg) // b)
        gb = np.minimum.reduceat(gg, np.arange(0, len(gg), b))
        gb = np.minimum(gb, np.minimum(np.r_[gb[1:], 1.0], np.r_[1.0, gb[:-1]]))
        lim = np.minimum(np.interp(np.arange(len(gg)), np.arange(nb) * b + b / 2, gb).astype(np.float32), gg)
        out = mix + add * lim[:, None]
    print(f"   tinnitus_en_clip: pico {float(np.max(np.abs(out))):.3f} (base {float(np.max(np.abs(mix))):.3f})")
    tmp_wav, tmp_mp4 = edit / "_tin_clip.f32", edit / "_tin_clip_tmp.mp4"
    out.astype(np.float32).tofile(tmp_wav)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-f", "f32le", "-ar", str(SB.SR), "-ac", str(SB.CH),
                        "-i", str(tmp_wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", str(tmp_mp4)], capture_output=True, text=True)
    tmp_wav.unlink(missing_ok=True)
    if r.returncode:
        print("   !! ffmpeg falló:\n" + r.stderr[-800:])
        return 1
    os.replace(tmp_mp4, ent)
    st = ent.stat()
    info_p.write_text(json.dumps({"salida": [st.st_size, st.st_mtime_ns],
                                  "sonidos": [{"tipo": "tinnitus", "t0": a.t0, "t1": a.t1, "voz_db": round(ref, 1),
                                               "db_bajo_voz": a.db, "clip": "manual"}], "agregados_x": 1.0},
                                 ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
