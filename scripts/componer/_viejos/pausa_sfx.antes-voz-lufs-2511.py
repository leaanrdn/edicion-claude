"""pausa_sfx.py — abre una PAUSA entre dos palabras y pone un SFX adentro (p. ej. el pitido del hook).

El hueco que deja el motor entre dos palabras (R64-c1: «esto.» → «Molesto», 0,47 s) no alcanza para
un sonido de 1,5 s, y el sonido NO puede pisar las palabras (Leandro, 2026-09-23). Entonces:
  · el VIDEO del hueco se RALENTIZA (interpolado, no congelado) hasta aire + sfx + aire;
  · la VOZ del hueco se reemplaza por silencio + el sfx (lo que había ahí era una respiración);
  · la MÚSICA se re-mezcla entera con la misma cadena que `build.py::music_mux`;
  · `timeline.json` corre todo lo posterior, así subs / fx / qa siguen alineados.

Capa ENTRE build y subs. Config en `<edit>/pausa_sfx.json`:
    {"take": 0, "despues_de": "esto.", "antes_de": "Molesto,", "sfx": "<wav>",
     "sfx_dur": 1.5, "aire": 0.12, "db_bajo_voz": 10,
     "clicks": {"wav": "<click.WAV>", "inserts": ["<key del job>", …], "pico_db": -17}}   # opcional
Los clicks van en la MISMA pasada porque un SFX sumado después del master no entra
(memoria `sfx-post-master-no-entra`).

    python scripts/componer/pausa_sfx.py <carpeta edit/>
    python editar.py <TANDA> <pieza> --desde subs --seguir

⛔ `build.py` PISA av_nosubs.mp4 / spine.wav / timeline.json: después de un build hay que volver a
correr esto. Es idempotente: parte siempre de las copias `_compose/*_prepausa.*`, que se refrescan
solas cuando el timeline no trae la marca `pausa_sfx` (= salió de un build nuevo).
"""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf

EDIT = Path(sys.argv[1]).resolve()
CMP = EDIT / "_compose"; CMP.mkdir(exist_ok=True)
CFG = json.load(open(EDIT / "pausa_sfx.json", encoding="utf-8"))
J = json.load(open(EDIT / "job.json", encoding="utf-8"))
FPS = 30
VOX = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"          # = build.py VOX
MUSDIR = Path(r"C:\Users\user\Downloads\EdicionClaude\MUSIC")    # = build.py MUSDIR

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"!! ffmpeg falló:\n{r.stderr[-1500:]}")

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                 "csv=p=0", str(p)], capture_output=True, text=True).stdout)

# --- fuentes: siempre las del build, nunca una salida anterior de este script
TL = json.load(open(EDIT / "timeline.json", encoding="utf-8"))
src = {"av": CMP / "av_nosubs_prepausa.mp4", "sp": CMP / "spine_prepausa.wav", "tl": CMP / "timeline_prepausa.json"}
if "pausa_sfx" not in TL:                                         # build nuevo -> refrescar copias
    shutil.copy(EDIT / "av_nosubs.mp4", src["av"]); shutil.copy(EDIT / "spine.wav", src["sp"])
    shutil.copy(EDIT / "timeline.json", src["tl"])
    print("fuentes refrescadas desde el build")
TL = json.load(open(src["tl"], encoding="utf-8"))

# --- las dos palabras
ws = [w for w in TL["words"] if w["take"] == CFG["take"]]
norm = lambda s: s.strip().lower()
ia = next((k for k, w in enumerate(ws) if norm(w["text"]) == norm(CFG["despues_de"])), None)
if ia is None or ia + 1 >= len(ws) or norm(ws[ia + 1]["text"]) != norm(CFG["antes_de"]):
    sys.exit(f"!! no encuentro «{CFG['despues_de']}» seguido de «{CFG['antes_de']}» en el take {CFG['take']}")
wa, wb = ws[ia], ws[ia + 1]

# --- bordes REALES por envolvente (Whisper erra ~80 ms): fin de voz de A, ataque de B
a, sr = sf.read(src["sp"]); a = a.mean(1) if a.ndim > 1 else a
H = int(0.01 * sr)
env = lambda t: 20 * np.log10(np.sqrt((a[int(t * sr):int(t * sr) + H] ** 2).mean()) + 1e-9)
voz = 20 * np.log10(np.sqrt((a[int(max(0, wa["s"] - 2) * sr):int(wa["e"] * sr)] ** 2).mean()) + 1e-9)
# voz − 23: con −30 una respiración del hueco (−33 dB en R64-c1) cuenta como voz y el ataque
# de B se va hasta el fin de A. Si igual falla, `x0`/`x1` a mano en el json.
umbral = CFG.get("umbral_db", voz - 23)
# x0: primer valle bajo umbral después del fin de A (cerca de su fin según Whisper)
x0 = next((t for t in np.arange(wa["e"] - 0.12, wb["s"], 0.01) if env(t) < umbral), wa["e"])
# x1: el ataque de B = inicio del último tramo continuo sobre el umbral antes de su start+0,15
t = min(wb["s"] + 0.15, wb["e"]); x1 = t
while t > x0 and env(t) > umbral: x1 = t; t -= 0.01
x0, x1 = round(float(CFG.get("x0", x0)), 3), round(float(CFG.get("x1", x1)), 3)
if x1 - x0 < 0.05: sys.exit(f"!! hueco inexistente ({x0}→{x1})")
AIRE, SD = CFG.get("aire", 0.12), CFG.get("sfx_dur", 1.5)
# todo a CUADRO entero: si audio y video cortan en tiempos que no son múltiplo de 1/30 se desfasan
x0, x1 = round(x0 * FPS) / FPS, round(x1 * FPS) / FPS
NF = round((AIRE + SD + AIRE) * FPS); G = NF / FPS; D = G - (x1 - x0); K = G / (x1 - x0)
print(f"voz {voz:.1f} dB · hueco {x0:.3f}→{x1:.3f} ({x1-x0:.3f} s) → {G:.3f} s · video ×{K:.2f} · +{D:.3f} s")

# --- VIDEO: antes | hueco ralentizado (interpolado) | después
vout = CMP / "_v_pausa.mp4"
fc = (f"[0:v]trim=0:{x0},setpts=PTS-STARTPTS[v0];"
      f"[0:v]trim={x0}:{x1},setpts=(PTS-STARTPTS)*{K:.5f},minterpolate=fps={FPS}:mi_mode=blend,"
      # minterpolate termina antes del borde y deja timestamps irregulares: `trim=0:G` daba 1,50 s
      # en vez de 1,74. Se rellena, se re-numera y se corta por CANTIDAD de cuadros.
      f"tpad=stop_mode=clone:stop_duration=1,setpts=N/{FPS}/TB,trim=end_frame={NF}[v1];"
      f"[0:v]trim={x1},setpts=PTS-STARTPTS[v2];[v0][v1][v2]concat=n=3:v=1:a=0,fps={FPS},format=yuv420p[v]")
run(["ffmpeg", "-y", "-i", str(src["av"]), "-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264",
     "-crf", "18", "-preset", "medium", "-video_track_timescale", "30000", str(vout)])

# --- VOZ: antes | silencio | después ; y el sfx aparte (después del loudnorm de la voz)
sp_new = EDIT / "spine.wav"
nueva = np.concatenate([a[:int(x0 * sr)], np.zeros(int(round(G * sr))), a[int(x1 * sr):]])
f = 0.004; ramp = int(f * sr)                                     # micro-fades en las dos costuras
i0 = int(x0 * sr); nueva[max(0, i0 - ramp):i0] *= np.linspace(1, 0, min(ramp, i0))
i1 = i0 + int(round(G * sr)); nueva[i1:i1 + ramp] *= np.linspace(0, 1, len(nueva[i1:i1 + ramp]))
sf.write(sp_new, nueva, sr)
SR = 48000
def carga(p):
    s, ssr = sf.read(p); s = s.mean(1) if s.ndim > 1 else s
    if ssr != SR: s = np.interp(np.arange(0, len(s) / ssr, 1 / SR), np.arange(len(s)) / ssr, s)
    return s
adur = len(nueva) / sr
pista = np.zeros(int(adur * SR) + SR)          # UNA pista de sfx: el pitido + los clicks

s = carga(CFG["sfx"])[:int(SD * SR)].copy(); fo = int(min(0.25, SD / 4) * SR)
s[-fo:] *= np.linspace(1, 0, fo); s[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
rms = 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
# voz post-VOX ≈ −14 LUFS ≈ −16 dBFS RMS; el sfx va `db_bajo_voz` por debajo
s *= 10 ** (((-16 - CFG.get("db_bajo_voz", 10)) - rms) / 20)
t_sfx = x0 + AIRE
pista[int(t_sfx * SR):int(t_sfx * SR) + len(s)] += s

# --- CLICKS en la entrada de b-roll (opcional: `"clicks": {"wav", "inserts": [keys], "pico_db"}`)
# El corte se DETECTA sobre el video ya ralentizado (snap/snap-valle mueven el insert ±0,2 s) y
# el click entra por su ATAQUE, no por la muestra 0 (click.WAV trae ~47 ms de aire adelante).
clicks = []
if CFG.get("clicks"):
    C = CFG["clicks"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(vout), "-vf", "scale=64:114,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 114, 64).astype(np.float32)
    dif = np.r_[0, np.abs(np.diff(fr, axis=0)).mean((1, 2))]
    orden = [t["m"] for t in J["takes"]]
    tk = {k["m"]: k for k in TL["takes"]}
    ck = carga(C["wav"]); onset = int(np.argmax(np.abs(ck) >= 0.1 * np.abs(ck).max()))
    ck *= 10 ** ((C.get("pico_db", -17) - 20 * np.log10(np.abs(ck).max())) / 20)
    for m, lst in J.get("inserts", {}).items():
        for it in lst:
            if it[2] not in C["inserts"]: continue
            k = tk[m]; esp = k["out0"] + (it[0] - k.get("cut0", 0))
            if esp >= x1 - 0.02: esp += D
            lo, hi = int((esp - 0.6) * FPS), int((esp + 0.6) * FPS)
            n = lo + int(np.argmax(dif[lo:hi])); tc = n / FPS
            if dif[n] < 4 * np.median(dif): print(f"!! click {it[2]}: no encuentro el corte cerca de {esp:.2f}"); continue
            i = int(tc * SR) - onset
            pista[i:i + len(ck)] += ck; clicks.append((it[2], round(tc, 3)))
    print(f"clicks (ataque a {onset/SR*1000:.0f} ms del archivo): " + " · ".join(f"{k} {t:.2f}" for k, t in clicks))
sfx_w = CMP / "_sfx_pausa.wav"; sf.write(sfx_w, pista, SR)

# --- MEZCLA = build.py::music_mux + la pista de sfx
if J.get("music"):
    # música más corta que el video → sin loop: degradé al final y el resto sin música (Leandro 03-10)
    mdur = dur(MUSDIR / J["music"])
    fin, fd = (mdur, float(J.get("music_fade_s", 3.0))) if mdur < adur - 0.05 else (adur, 2.0)
    fc = (f"[1:a]{VOX},volume={J.get('vvol',1.0)},aformat=sample_rates=48000:channel_layouts=mono[v];"
          f"[3:a]aformat=sample_rates=48000:channel_layouts=mono[s];"
          f"[2:a]atrim=0:{adur:.3f},asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,"
          f"loudnorm=I={J.get('music_lufs',-31)}:TP=-2.0:LRA=11,aresample=48000,afade=t=in:st=0:d=0.5,"
          f"afade=t=out:st={max(0,fin-fd):.3f}:d={fd:.3f}[m];"
          f"[v][s][m]amix=inputs=3:duration=first:normalize=0[mx];[mx]alimiter=limit=0.9:level=false[a]")
    ins = ["-i", str(vout), "-i", str(sp_new), "-i", str(MUSDIR / J["music"]), "-i", str(sfx_w)]
else:
    fc = (f"[1:a]{VOX}[v];[2:a]anull[s];"
          f"[v][s]amix=inputs=2:duration=first:normalize=0[a]")
    ins = ["-i", str(vout), "-i", str(sp_new), "-i", str(sfx_w)]
run(["ffmpeg", "-y", *ins, "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy",
     "-c:a", "aac", "-b:a", "192k", "-shortest", str(EDIT / "av_nosubs.mp4")])

# --- TIMELINE: todo lo que arranca en/after x1 se corre D
sh = lambda v: round(v + D, 3) if v >= x1 - 0.02 else v
for w in TL["words"]:
    w["s"], w["e"] = sh(w["s"]), sh(w["e"])
for tk in TL["takes"]:
    tk["out0"] = sh(tk["out0"]); tk["out1"] = round(tk["out1"] + D, 3) if tk["out1"] > x0 else tk["out1"]
TL["out_end"] = round(TL["out_end"] + D, 3)
TL["pausa_sfx"] = {"x0": x0, "x1": x1, "G": round(G, 3), "D": round(D, 3), "sfx_t0": round(t_sfx, 3),
                   "sfx_t1": round(t_sfx + SD, 3), "clicks": clicks}
json.dump(TL, open(EDIT / "timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# --- VERIFICACIÓN sobre la salida: el sfx suena en su ventana, las palabras quedan fuera
got = dur(EDIT / "av_nosubs.mp4"); exp = min(dur(src["av"]), dur(src["sp"])) + D
o = CMP / "_chk.wav"; run(["ffmpeg", "-y", "-i", str(EDIT / "av_nosubs.mp4"), "-ac", "1", "-ar", "48000", str(o)])
b, _ = sf.read(o)
lv = lambda t0, t1: 20 * np.log10(np.sqrt((b[int(t0 * 48000):int(t1 * 48000)] ** 2).mean()) + 1e-9)
print(f"dur {got:.2f} s (esperado {exp:.2f}) · sfx {t_sfx:.2f}→{t_sfx+SD:.2f} a {lv(t_sfx+0.1, t_sfx+SD-0.3):.1f} dB"
      f" · aire antes {lv(x0+0.02, t_sfx-0.02):.1f} dB · aire después {lv(t_sfx+SD+0.02, x0+G-0.02):.1f} dB"
      f" · voz hook {lv(max(0, x0-2), x0):.1f} dB")
if abs(got - exp) > 0.1: sys.exit("!! el largo no da: revisar")
print("OK -> av_nosubs.mp4 + timeline.json (marca `pausa_sfx`) · ahora: editar.py … --desde subs --seguir")
