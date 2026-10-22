# -*- coding: utf-8 -*-
"""musica_sin_aroll_ref.py — la música EXTRAÍDA de una referencia, con su A-ROLL (la persona que habla) BAJADO.

    python scripts/musica/musica_sin_aroll_ref.py <TANDA> <ref> [--db -45] [--fade 0.15] [--tramos 0-4.07,8.97-11.1]

⛔ Leandro 05-10 (R70-ad5): «NUNCA JAMÁS se debe escuchar un clip a-roll de video de referencia, lo solucionas bajando el
volumen en ese momento de la música que extrajiste». La separación (`musica_referencias.py`) deja RESTOS de la voz de la
ref en la pista de música; donde la ref es a-roll (alguien habla a cámara) esos restos se oyen — bajo nuestra voz y, peor,
en los tramos mudos donde la música va a −17/−21 LUFS.

Qué hace: lee los planos `aroll` de la AUDITORÍA (`Downloads/<T>/_referencias/_auditoria/<ref>.md`, columna «quien»;
o `--tramos` a mano para refs sin auditoría), y en `MUSIC/referencias/<T>-<ref>.wav` baja esos tramos `--db` (default −45 dB,
inaudible) con rampas de `--fade` s. Escribe `MUSIC/referencias/<T>-<ref>-sin-aroll.wav` (la original no se toca) e
imprime los tramos bajados. Úsese ESA pista en toda pieza que replica una ref con a-roll; y en un tramo mudo nuestro,
elegir el `musica_offset` en una parte de la ref SIN a-roll (si no, suena el hueco).
"""
import re
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

DL = Path.home() / "Downloads"
MUSIC = Path(__file__).resolve().parents[2] / "MUSIC" / "referencias"


def tramos_aroll(tanda, ref):
    _t = DL / tanda
    if not _t.is_dir():                           # 16-10: carpeta con el TIPO (H29-REF)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        _t = _TN.dl_dir(tanda)
    aud = _t / "_referencias" / "_auditoria" / f"{ref}.md"
    if not aud.exists():
        sys.exit(f"!! no hay auditoría {aud}: pasá --tramos a,b,c-d")
    out = []
    for ln in aud.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*\d+\s*\|\s*([\d,\.]+)\s*-\s*([\d,\.]+)\s*\|\s*([^|]+)\|", ln)
        if m and "aroll" in m.group(3).lower().replace("-", ""):
            out.append((float(m.group(1).replace(",", ".")), float(m.group(2).replace(",", "."))))
    return out


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    pos = [a for a in argv if not a.startswith("--")]
    if len(pos) < 2:
        print(__doc__)
        return 2
    tanda, ref = pos[0], pos[1]
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    db, fade = float(opt("--db", -45)), float(opt("--fade", 0.15))
    if "--tramos" in argv:
        tr = [tuple(float(x) for x in t.split("-")) for t in opt("--tramos", "").split(",") if t]
    else:
        tr = tramos_aroll(tanda, ref)
    src = MUSIC / f"{tanda}-{ref}.wav"
    dst = MUSIC / f"{tanda}-{ref}-sin-aroll.wav"
    sr, x = wavfile.read(src)
    dtype = x.dtype
    y = x.astype(np.float64)
    n = len(y)
    g = np.ones(n)
    piso = 10 ** (db / 20)
    t = np.arange(n) / sr
    for a, b in tr:
        # rampa de bajada que TERMINA en `a` y de subida que EMPIEZA en `b`: el tramo a-roll entero queda al piso
        env = np.ones(n)
        env[(t >= a) & (t <= b)] = piso
        baja = (t > a - fade) & (t < a)
        env[baja] = 1 - (1 - piso) * (t[baja] - (a - fade)) / fade
        sube = (t > b) & (t < b + fade)
        env[sube] = piso + (1 - piso) * (t[sube] - b) / fade
        g = np.minimum(g, env)
    y = y * (g[:, None] if y.ndim == 2 else g)
    if np.issubdtype(dtype, np.integer):
        info = np.iinfo(dtype)
        y = np.clip(np.round(y), info.min, info.max)
    wavfile.write(dst, sr, y.astype(dtype))
    print(f"{ref}: a-roll bajado {db:.0f} dB en {', '.join(f'{a:.2f}-{b:.2f}' for a, b in tr) or '(ninguno)'} "
          f"→ {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
