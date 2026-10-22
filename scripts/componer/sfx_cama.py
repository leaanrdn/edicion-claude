"""sfx_cama.py — pone un SFX de CAMA debajo de un tramo entero (p. ej. el pitido de tinnitus en todo el hook).

No abre tiempo ni toca el video: el sonido corre POR DEBAJO de la voz (Leandro, 2026-09-23, R64-c5:
*«todo el clip hook debe ir también encima el audio de tinnitus»*). Para un pitido que NO debe
pisar palabras se usa `pausa_sfx.py`.

  · el SFX se repite en loop (con crossfade de 60 ms en la costura, sin click) hasta cubrir el tramo;
  · el NIVEL se mide contra la voz del tramo (RMS de los 50 ms más fuertes = voz activa) y queda
    `db_bajo_voz` abajo — nunca un `volume=` a ojo (memoria pitido-en-el-hook-donde-el-motor-lo-actua);
  · fade de entrada y salida; el video va copiado.

Capa ENTRE build y subs. Config en `<edit>/sfx_cama.json`:
    {"sfx": "<wav>", "take": 0, "db_bajo_voz": 10, "fade_in": 0.05, "fade_out": 0.25}
    ("take": N cubre ese take entero según timeline.json; o "desde"/"hasta" en segundos)

    python scripts/componer/sfx_cama.py <carpeta edit/>
    python editar.py <TANDA> <pieza> --desde subs --seguir

⛔ `build.py` PISA av_nosubs.mp4: después de un build hay que volver a correr esto. Es idempotente:
parte siempre de `_compose/av_nosubs_precama.mp4`, que se refresca solo cuando el timeline no trae
la marca `sfx_cama` (= salió de un build nuevo). Si la pieza lleva también `pausa_sfx`, éste va DESPUÉS.
"""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf

EDIT = Path(sys.argv[1]).resolve()
CMP = EDIT / "_compose"; CMP.mkdir(exist_ok=True)
CFG = json.load(open(EDIT / "sfx_cama.json", encoding="utf-8"))
SR = 48000

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"!! ffmpeg falló:\n{r.stderr[-1500:]}")

TLP = EDIT / "timeline.json"
TL = json.load(open(TLP, encoding="utf-8"))
base = CMP / "av_nosubs_precama.mp4"
if "sfx_cama" not in TL or not base.exists():                  # build nuevo -> refrescar la copia
    shutil.copy(EDIT / "av_nosubs.mp4", base)
    print("fuente refrescada desde el build")

if "take" in CFG:
    tk = next(t for t in TL["takes"] if t["i"] == CFG["take"])
    t0, t1 = float(tk["out0"]), float(tk["out1"])
else:
    t0, t1 = float(CFG["desde"]), float(CFG["hasta"])

# --- audio del video (voz + música) a 48 kHz estéreo
wav = CMP / "_cama_in.wav"
run(["ffmpeg", "-y", "-v", "error", "-i", str(base), "-vn", "-ac", "2", "-ar", str(SR), str(wav)])
a, _ = sf.read(wav)
i0, i1 = int(t0 * SR), min(len(a), int(t1 * SR))

# --- nivel de la voz en el tramo: RMS de ventanas de 50 ms, percentil 90 (= voz activa)
seg = a[i0:i1].mean(1)
W = int(0.05 * SR)
rms = [np.sqrt((seg[k:k + W] ** 2).mean()) for k in range(0, len(seg) - W, W)]
voz = 20 * np.log10(np.percentile(rms, 90) + 1e-9)
obj = voz - float(CFG.get("db_bajo_voz", 10))

# --- el SFX en loop con crossfade en la costura
s, ssr = sf.read(CFG["sfx"])
s = s if s.ndim == 2 else np.stack([s, s], 1)
if ssr != SR:
    tmp = CMP / "_cama_sfx.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", CFG["sfx"], "-ac", "2", "-ar", str(SR), str(tmp)])
    s, _ = sf.read(tmp)
# el WAV trae sus propios fundidos (pitido-tinnitus-2s-norm: 50 ms mudo + 0,35 s de fade-out): en
# loop darían un bajón en cada costura. Se queda sólo el tramo ESTABLE (±6 dB de la mediana).
H = int(0.01 * SR); m = s.mean(1)
e = np.array([20 * np.log10(np.sqrt((m[k:k + H] ** 2).mean()) + 1e-9) for k in range(0, len(m) - H, H)])
ok = np.where(e > np.median(e) - 6)[0]
s = s[ok[0] * H:(ok[-1] + 1) * H]
X = int(0.06 * SR); n = i1 - i0
loop = s.copy()
while len(loop) < n:
    r = np.linspace(0, 1, X)[:, None]
    loop = np.concatenate([loop[:-X], loop[-X:] * (1 - r) + s[:X] * r, s[X:]])
loop = loop[:n]
g = 10 ** ((obj - 20 * np.log10(np.sqrt((loop ** 2).mean()) + 1e-9)) / 20)
loop = loop * g
fi, fo = int(CFG.get("fade_in", 0.05) * SR), int(CFG.get("fade_out", 0.25) * SR)
loop[:fi] *= np.linspace(0, 1, fi)[:, None]
loop[-fo:] *= np.linspace(1, 0, fo)[:, None]

out = a.copy(); out[i0:i1] += loop
pk = np.abs(out).max()
if pk > 0.98:
    out *= 0.98 / pk
    print(f"   (pico {pk:.2f} -> limitado a 0,98)")
mix = CMP / "_cama_mix.wav"
sf.write(mix, out, SR)

# --- mux: video copiado, audio nuevo
tmpv = CMP / "_cama_av.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(base), "-i", str(mix), "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(tmpv)])
shutil.move(str(tmpv), EDIT / "av_nosubs.mp4")

# --- verificación por envolvente: en el tramo MUDO del rango tiene que sonar el sfx
chk, _ = sf.read(mix); c = chk[i0:i1].mean(1); o = a[i0:i1].mean(1)
q = [(20 * np.log10(np.sqrt((o[k:k + W] ** 2).mean()) + 1e-9),
      20 * np.log10(np.sqrt((c[k:k + W] ** 2).mean()) + 1e-9)) for k in range(0, len(o) - W, W)]
mudos = [d for antes, d in q if antes < voz - 25]
TL["sfx_cama"] = {"t0": round(t0, 3), "t1": round(t1, 3), "db": round(obj, 1)}
json.dump(TL, open(TLP, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"cama {Path(CFG['sfx']).name} en {t0:.2f}-{t1:.2f} s · voz {voz:.1f} dB -> sfx {obj:.1f} dB"
      + (f" · en los huecos mudos suena a {np.median(mudos):.1f} dB" if mudos else ""))
