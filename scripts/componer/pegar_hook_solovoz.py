"""FOUNDER R2-LEJO: pega hook + cuerpo con el audio del hook SOLO VOZ (arregla «Música DUPLICADA en el hook»).

El build mezcla job["music"] en el av_nosubs del hook, hook_pip_founder le aplica atempo=cadencia, y el pegado
(_COMPOSICION.md §4) vuelve a mezclar la canción -> dos copias desfasadas. Acá la voz se reconstruye desde
edit/spine.wav (la voz del build, sin música) con la MISMA cadena (comun/voz_lufs: −14 lineal + vvol + atempo cadencia),
se verifica sincronía contra el audio del hook actual (correlación cruzada) y recién ahí se pega + música UNA vez + fx.

uso: python pegar_hook_solovoz.py <proyecto> <adN> [--pad S] [--cuts "a b c"] [--musica monton/X.WAV] [--cuerpo ruta]
salida: <adN>/_pegado/final_fx.mp4 (lo demás intermedio se borra). NO copia a FINAL CLAUDE (lo hace el que llama).
"""
import argparse, json, subprocess, sys, os
from pathlib import Path
import numpy as np

try:   # 30-09 (R2-LEJO ad3): con el python de video-use fx_pass cae EN SILENCIO a la apertura estándar («no cv2»)
    import cv2  # noqa: F401
except ImportError:
    sys.exit('!! este python no tiene cv2 (¿video-use/.venv?): correr con "C:/Program Files/Python312/python" sin VIRTUAL_ENV')

E = Path(__file__).resolve().parents[2]
# 25-11 (Leandro: «los a-rolls deben tener siempre el MISMO LUFS»): voz y música = `comun/voz_lufs.py` (= build.py::music_mux).
# Antes acá había dos copias del `loudnorm` dinámico (voz del hook y total) que separaban las tomas 0,3-0,4 LU.
sys.path.insert(0, str(E / "scripts" / "comun"))
import voz_lufs as VL  # noqa: E402
FX =Path.home() / ".claude/skills/edicion-aroll/scripts/fx_pass.py"

ap = argparse.ArgumentParser()
ap.add_argument("proyecto"); ap.add_argument("pieza")
ap.add_argument("--pad", type=float, default=0.0)
ap.add_argument("--cuts", default="")
ap.add_argument("--musica", default="")
ap.add_argument("--cuerpo", default="")
ap.add_argument("--antes", default="")  # final viejo, para medir el piso p5 antes/después
# 30-09 (Leandro: «la tool se usa siempre en los FOUNDER»): voz del hook aislada con scripts/audio/aislar_voz.py
# (edit/spine_fv4.wav) y el cuerpo con su audio aislado; mismo largo que el original, la sincronía se verifica igual.
ap.add_argument("--spine", default="")
a = ap.parse_args()
P = Path(a.proyecto).resolve() / a.pieza
ED = P / "edit"; PG = P / "_pegado"; PG.mkdir(exist_ok=True)
job = json.load(open(ED / "job.json", encoding="utf-8"))
fac = json.load(open(ED / "compose.json", encoding="utf-8")).get("cadencia", 1.0)
musica = a.musica or job["music"]
cuerpo = a.cuerpo or str(P.parent.parent / "ALEJO-EDIT" / "CUERPO-CTA-ALEJO-split.mp4")
H = ED / "final.mp4"


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"!! ffmpeg rc={r.returncode}: {' '.join(map(str, cmd))[:300]}\n{r.stderr[-600:]}")
    return r


def dur(f, s):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration",
                        "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return float(r.stdout.split()[0])


def pcm(f, sr=16000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def p5(f, t0, t1):
    x = pcm(f, 16000)
    w = 1600
    n = len(x) // w
    rms = np.array([np.sqrt(np.mean(x[i * w:(i + 1) * w] ** 2) + 1e-12) for i in range(n)])
    db = 20 * np.log10(rms)
    seg = db[int(t0 * 10):int(t1 * 10)]
    return float(np.percentile(seg, 5))


dH_a = dur(H, "a:0"); dH_v = dur(H, "v:0")
voz = PG / "voz.wav"
_sp = a.spine or ED / "spine.wav"
run(["ffmpeg", "-y", "-i", _sp, "-af",
     f"{VL.vox_lineal(_sp)},volume={job.get('vvol', 1.0)},atempo={fac}",
     "-t", f"{dH_a:.4f}", voz])
# sincronía: voz nueva vs audio actual del hook (la música va a -32, la voz manda la correlación)
x = pcm(H); y = pcm(voz)
# atempo (WSOLA) parte distinto con y sin música: la FORMA DE ONDA no correlaciona (0,15-0,4); la ENVOLVENTE
# (rms 10 ms, log) sí: ~0,9 en lag 0 si están sincronizadas.
def env(z, w=160):
    m = len(z) // w
    return np.log(np.sqrt((z[:m * w].reshape(m, w) ** 2).mean(1)) + 1e-4)
ex, ey = env(x), env(y)
m = min(len(ex), len(ey)); ex, ey = ex[:m], ey[:m]
res = sorted((float(np.corrcoef(ex[15:m - 15], ey[15 + l:m - 15 + l])[0, 1]), l * 10) for l in range(-15, 16))
rho, lag_ms = res[-1]
print(f"[sync] envolvente voz-nueva vs hook actual: mejor lag {lag_ms:+d} ms · corr={rho:.2f} · dur audio {dH_a:.3f} / video {dH_v:.3f}")
if abs(lag_ms) > 10 or rho < 0.8:
    sys.exit("!! SINCRONÍA: la voz reconstruida no coincide con la del hook (lag>10 ms o corr<0.8) — usar rebuild con music null")

hs = PG / "hook_solovoz.mp4"
run(["ffmpeg", "-y", "-i", H, "-i", voz, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
     "-b:a", "192k", hs])
if a.pad > 0:
    hp = PG / "hook_pad.mp4"
    run(["ffmpeg", "-y", "-i", hs, "-vf", f"tpad=stop_mode=clone:stop_duration={a.pad}", "-af",
         f"apad=whole_dur={dH_v + a.pad:.4f}", "-c:v", "libx264", "-crf", "16", "-c:a", "aac", "-b:a", "192k", hp])
else:
    hp = PG / "hook_pad.mp4"
    run(["ffmpeg", "-y", "-i", hs, "-af", f"apad=whole_dur={dH_v:.4f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", hp])
dHP = dur(hp, "v:0")
cc_ = PG / "concat.mp4"
run(["ffmpeg", "-y", "-i", hp, "-i", cuerpo, "-filter_complex",
     "[0:v]setsar=1[v0];[1:v]setsar=1[v1];[v0][0:a][v1][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
     "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", cc_])
D = dur(cc_, "v:0")
am = PG / "avmusic.mp4"
lufs = job.get("music_lufs", -32)
# 25-11: música = build.py::music_mux (voz_lufs.musica_cadena: UNA vez, sin `-stream_loop`; degradé al fin audible si es
# más corta — regla 03-10, que este script de 30-09 no tenía). La voz del pegado (hook + cuerpo) va lineal a −14.
_maf, _, _ = VL.musica_cadena(E / "MUSIC" / musica, D, lufs, job.get("music_fade_s", 3.0))
run(["ffmpeg", "-y", "-i", cc_, "-i", E / "MUSIC" / musica, "-filter_complex",
     f"[0:a]{VL.vox_lineal(cc_)}[v];[1:a]{_maf}[m];[v][m]amix=inputs=2:duration=first:normalize=0[mx];"
     f"[mx]alimiter=limit=0.9:level=false[a]", "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
     "-b:a", "192k", "-t", f"{D:.3f}", am])
cuts = a.cuts.split() if a.cuts else [f"{dHP:.3f}"]
for old in PG.glob("_ap_final_fx.mp4"):
    old.unlink()
fx = PG / "final_fx.mp4"
env = dict(os.environ, EDICION_NO_NVENC="1", PYTHONUTF8="1")
r = subprocess.run([sys.executable, str(FX), str(am), str(fx), "--cuts", *cuts, "--solo-apertura",
                    "--apertura-sfx", str(E / "SONIDOS" / "Ding.WAV")], env=env)
if r.returncode or not fx.exists():
    sys.exit("!! fx_pass falló")
if abs(dur(fx, "v:0") - D) > 0.05:   # 30-09 (R2-LEJO ad1): fx_pass con ENOMEM dejó un final_fx de 2,7 s y rc 0
    sys.exit(f"!! final_fx TRUNCADO: {dur(fx, 'v:0'):.3f} s vs {D:.3f} s esperado — no copiar a FINAL CLAUDE")
if a.antes:
    print(f"[piso p5 ANTES] hook {p5(a.antes, 1.0, dHP - 0.5):.1f} dB · cuerpo {p5(a.antes, dHP + 1.0, D - 3.0):.1f} dB")
ph = p5(fx, 1.0, dHP - 0.5); pb = p5(fx, dHP + 1.0, D - 3.0)
pv = p5(voz, 1.0, dH_a - 0.5)
esp = 10 * np.log10(10 ** (pv / 10) + 10 ** (lufs / 10))
print(f"[piso p5 hook] medido {ph:.1f} dB · esperado con UNA copia de música (voz sola {pv:.1f} ⊕ música {lufs}) {esp:.1f} dB · dif {ph - esp:+.1f} (ok ±1.5; con dos copias sube 2-3 dB)")
print(f"[piso p5] hook {ph:.1f} dB · cuerpo {pb:.1f} dB · (el hook es habla continua: su p5 de voz sola es más alto que el del cuerpo; NO exigir hook≈cuerpo) · dur final {dur(fx, 'v:0'):.3f} · durHookPad {dHP:.3f}")
for f in (voz, hs, hp, cc_, am, PG / "_ap_final_fx.mp4"):
    try:
        Path(f).unlink()
    except OSError:
        pass
