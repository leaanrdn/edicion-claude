# -*- coding: utf-8 -*-
"""test_tinnitus_elegible.py — sonido de tinnitus ELEGIBLE (01-11, Leandro sobre H66 R4 ad4: «poné sonido de tinnitus GRILLO desde el
tramo que se nombre; si es muy poco tiempo, desde el anterior»).
(1) `sonido_tinnitus.resolver` (registro / archivo suelto / inexistente) · (2) `extender` (loop sin clic) · (3) `ventana_por_tramo`
(tramo propio, tramo < 1 s → el anterior, mínimo 1,2 s, palabra que no se dice) · (4) `post_fx --agregar tinnitus --sonido grillo
--desde-tramo-que-dice` declara t0/t1 al declarar, y sin `--sonido` el json no lleva la clave · (5) `post_fx --aplicar`: la energía de
la línea del grillo (4,6 kHz) sube SÓLO en la ventana y el sidecar dice «grillo» · (6) `exportar_editor._tinnitus_pcm`: nombre del
sonido usado y dibujo exacto (picos de 50 ms del sonido real). Todo sobre clips SINTÉTICOS en un temporal.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_tinnitus_elegible.py   (exit 0 = todo pasa; SKIP no cuenta)"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
for sub in ("comun", "componer", "artifact"):
    sys.path.insert(0, str(EDIC / "scripts" / sub))
import sonido_tinnitus as ST  # noqa: E402

PY = "C:/Program Files/Python312/python.exe" if Path("C:/Program Files/Python312/python.exe").exists() else sys.executable
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
ENV.pop("FINAL_CLAUDE", None)
RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


def skip(n, why):
    RES.append((n, "SKIP", why))


def run(args):
    return subprocess.run([PY, *map(str, args)], capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)


def audio(mp4, sr=48000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def banda_db(x, t0, t1, f0, f1, sr=48000):
    s = x[int(t0 * sr):int(t1 * sr)]
    P = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2
    F = np.fft.rfftfreq(len(s), 1 / sr)
    return 10 * np.log10(P[(F >= f0) & (F <= f1)].sum() / len(s) + 1e-20)


GRILLO_OK = ST.resolver("grillo")["ruta"].exists()
TONO_OK = ST.resolver("4000")["ruta"].exists()

# ── 1. resolver ───────────────────────────────────────────────────────────────────────────────────────────────────────────────
d = ST.resolver(None)
chk("resolver: sin sonido = el default «4000» legado", d["nombre"] == "4000" and d["legado"] and d["lineas_hz"] == [4000])
g = ST.resolver("GRILLO")
chk("resolver: «GRILLO» (mayúsculas) = grillo, 4600/6300 Hz, no legado", g["nombre"] == "grillo" and not g["legado"]
    and g["lineas_hz"] == [4600, 6300] and ST.bandas(g) == ([4500, 4700], [4100, 5100]))
chk("resolver: bandas del default = None (las globales de presencia_capas)", ST.bandas(d) is None)
try:
    ST.resolver("sonido-que-no-existe")
    chk("resolver: inexistente → ValueError", False)
except ValueError as ex:
    chk("resolver: inexistente → ValueError que lista los nombres", "grillo" in str(ex) and "4000" in str(ex), str(ex))
if GRILLO_OK:
    s = ST.resolver(str(g["ruta"]))
    chk("resolver: ruta absoluta = archivo suelto con los fades del default", s.get("archivo_suelto") and s["fades_s"] == d["fades_s"])
else:
    skip("resolver: archivo suelto", "falta SONIDOS/sonido tinnitus/Tinnitus grillos.WAV (junction a SONIDOS del vivo)")

# ── 2. extender: loop con crossfade, sin clic ─────────────────────────────────────────────────────────────────────────────────
sr = 48000
t = np.arange(int(1.5 * sr)) / sr
pulso = 0.5 * (1 + np.sign(np.sin(2 * np.pi * 4 * t))) * 0.3 * np.sin(2 * np.pi * 4600 * t)
pulso[: int(0.1 * sr)] *= np.linspace(0, 1, int(0.1 * sr))           # fundido de entrada (no es parte estable)
x = pulso[:, None].astype(np.float32)
y = ST.extender(x, 4 * sr)
salto = np.abs(np.diff(y[:, 0]))
chk("extender: largo exacto y el principio = el archivo tal cual", len(y) == 4 * sr and np.array_equal(y[: len(x) // 2], x[: len(x) // 2]))
chk("extender: sin clic en los empalmes (salto máx ≤ 1,2 × el del archivo)", salto.max() <= 1.2 * np.abs(np.diff(x[:, 0])).max(),
    f"{salto.max():.4f} vs {np.abs(np.diff(x[:, 0])).max():.4f}")
chk("extender: más corto que el archivo = recorte", np.array_equal(ST.extender(x, 1000), x[:1000]))

# ── 3. ventana_por_tramo sobre una pieza sintética ────────────────────────────────────────────────────────────────────────────
tmp = Path(tempfile.mkdtemp(prefix="test_tinnitus_"))
T = tmp / "TT"
E = T / "ad1" / "edit"
E.mkdir(parents=True)
FINAL = tmp / "FINAL"
FINAL.mkdir()
PAL = [("Tengo", .10, .40), ("un", .45, .55), ("zumbido", .60, 1.00), ("constante.", 1.05, 1.60), ("Es", 1.90, 2.00), ("como", 2.05, 2.25),
       ("un", 2.30, 2.40), ("grillo", 2.45, 2.80), ("en", 2.85, 2.95), ("el", 3.00, 3.10), ("oído.", 3.15, 3.60)]
(E / "timeline.json").write_text(json.dumps({"out_end": 4.0, "words": [{"text": w, "s": s, "e": e, "take": 0} for w, s, e in PAL]}),
                                 encoding="utf-8")
(E / "job.json").write_text(json.dumps({"takes": [{"g": " ".join(w for w, _, _ in PAL)}]}), encoding="utf-8")
TRAMOS = [(.10, 1.00, "TENGO UN ZUMBIDO"), (1.00, 1.65, "CONSTANTE"), (1.90, 2.40, "ES COMO UN"), (2.40, 2.95, "GRILLO EN"), (2.95, 3.65, "EL OÍDO")]


def ts(v):
    return f"0:00:{v:05.2f}"


ass = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for a_, b_, txt in TRAMOS:
    ass += [f"Dialogue: 0,{ts(a_)},{ts(b_)},Sub,,0,0,0,,{{\\an5}}{txt}", f"Dialogue: 1,{ts(a_)},{ts(b_)},Sombra,,0,0,0,,{txt}"]
(E / "master.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")
t0, t1, info = ST.ventana_por_tramo(T / "ad1", "grillo")
chk("tramo: «grillo» cae en un tramo de 0,55 s → arranca en el ANTERIOR (1,90) y termina con el tramo del fin de oración (3,65)",
    (t0, t1) == (1.9, 3.65) and info["anterior"] and info["tramo_anterior_texto"] == "es como un", (t0, t1, info))
t0, t1, info = ST.ventana_por_tramo(T / "ad1", "zumbido")
chk("tramo: «zumbido» (tramo de 0,9 s sin anterior) → desde su tramo hasta el fin de la oración", (t0, t1) == (0.1, 1.65) and not info["anterior"],
    (t0, t1, info))
t0, t1, info = ST.ventana_por_tramo(T / "ad1", "oído", tramo_min=0.5)
chk("tramo: ventana < 1,2 s → se adelanta t0 un tramo (2,40-3,65)", (t0, t1) == (2.4, 3.65) and info["estirado"] == ["t0←2.4"], (t0, t1, info))
t0, t1, info = ST.ventana_por_tramo(T / "ad1", "un", ocurrencia=2)
chk("tramo: --ocurrencia 2 = la 2.ª vez que se dice (2,30 s, tramo «es como un» de 0,5 s → desde el anterior, 1,00)",
    info["t_palabra"] == [2.3, 2.4] and t0 == 1.0 and info["anterior"], (t0, t1, info))
try:
    ST.ventana_por_tramo(T / "ad1", "perro")
    chk("tramo: palabra que no se dice → ValueError", False)
except ValueError as ex:
    chk("tramo: palabra que no se dice → ValueError", "perro" in str(ex))

# ── 4. post_fx: declarar ──────────────────────────────────────────────────────────────────────────────────────────────────────
(T / "_edicion.json").write_text(json.dumps({"_default": {}, "ad1": {"pieza": "ad1", "entrega": str(FINAL)}}), encoding="utf-8")
ENT = FINAL / "TT-ad1.mp4"
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=360x640:r=30:d=4", "-f", "lavfi", "-i",
                    "sine=f=300:r=48000:d=4", "-f", "lavfi", "-i", "anoisesrc=d=4:c=pink:r=48000:a=0.05", "-filter_complex",
                    "[1:a][2:a]amix=inputs=2:normalize=0[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "ultrafast",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(ENT)], capture_output=True, text=True)
assert r.returncode == 0, r.stderr
PF = EDIC / "scripts" / "componer" / "post_fx.py"
r1 = run([PF, T, "ad1", "--agregar", "tinnitus", "--desde-tramo-que-dice", "grillo", "--sonido", "grillo"])
pf = json.loads((T / "_edicion.json").read_text(encoding="utf-8"))["ad1"].get("post_fx") or []
p = pf[0] if pf else {}
chk("post_fx: --desde-tramo-que-dice declara t0/t1 YA calculados + sonido + la palabra", r1.returncode == 0 and len(pf) == 1
    and (p.get("t0"), p.get("t1"), p.get("sonido")) == (1.9, 3.65, "grillo") and "grillo" in json.dumps(p), (r1.stdout + r1.stderr)[-500:] + str(pf))
rx = run([PF, T, "ad1", "--agregar", "tinnitus", "--desde-tramo-que-dice", "grillo", "--t0", "1", "--t1", "3"])
chk("post_fx: --t0/--t1 junto con --desde-tramo-que-dice → rechazado", rx.returncode != 0, rx.stdout[-300:])
rx = run([PF, T, "ad1", "--agregar", "tinnitus", "--desde-tramo-que-dice", "perro"])
chk("post_fx: palabra que no se dice → rechazado, nada declarado", rx.returncode != 0
    and len(json.loads((T / "_edicion.json").read_text(encoding="utf-8"))["ad1"]["post_fx"]) == 1, rx.stdout[-300:])
rx = run([PF, T, "ad1", "--agregar", "tinnitus", "--t0", "0.2", "--t1", "1.5"])
pf2 = json.loads((T / "_edicion.json").read_text(encoding="utf-8"))["ad1"]["post_fx"]
chk("post_fx: sin --sonido el paso declarado NO lleva la clave (lo de siempre, bit a bit)", rx.returncode == 0 and len(pf2) == 2
    and "sonido" not in pf2[1], str(pf2))
run([PF, T, "ad1", "--quitar", "2"])

# ── 5. post_fx: aplicar el grillo ─────────────────────────────────────────────────────────────────────────────────────────────
if not GRILLO_OK:
    skip("aplicar grillo", "falta SONIDOS/sonido tinnitus/Tinnitus grillos.WAV (junction a SONIDOS del vivo)")
else:
    antes = audio(ENT)
    ra = run([PF, T, "ad1", "--aplicar", "--out", ENT])
    despues = audio(ENT)
    chk("aplicar: rc 0", ra.returncode == 0, (ra.stdout + ra.stderr)[-600:])
    dentro = banda_db(despues, 2.0, 3.5, 4500, 4700) - banda_db(antes, 2.0, 3.5, 4500, 4700)
    fuera = banda_db(despues, 0.2, 1.7, 4500, 4700) - banda_db(antes, 0.2, 1.7, 4500, 4700)
    tono = banda_db(despues, 2.0, 3.5, 3950, 4050) - banda_db(despues, 2.0, 3.5, 3700, 3800)
    chk("aplicar: la línea del grillo (4,5-4,7 kHz) sube ≥ 15 dB DENTRO de la ventana y < 1 dB fuera", dentro >= 15 and abs(fuera) < 1,
        f"dentro {dentro:+.1f} dB · fuera {fuera:+.1f} dB")
    chk("aplicar: no es el tono de 4 kHz (4000 ± 50 Hz no sobresale)", tono < 6, f"4000 vs 3750: {tono:+.1f} dB")
    sid = [f for f in (T / "ad1" / "edit").glob("*.json") if '"grillo"' in f.read_text(encoding="utf-8", errors="replace")]
    chk("aplicar: el sidecar de sonidos dice «grillo»", bool(sid), str(sorted(f.name for f in (T / "ad1" / "edit").glob("*.json"))))

# ── 6. exportar_editor: nombre y dibujo del sonido usado ──────────────────────────────────────────────────────────────────────
try:
    import exportar_editor as X  # noqa: E402

    def dibujo(a, sr_):
        k = int(sr_ * 0.05)
        m = len(a) // k
        b = np.asarray(a[:m * k], dtype=np.float64).reshape(m, k)
        return np.abs(b).max(axis=1) / max(np.sqrt(np.square(b).mean(axis=1)).max(), 1e-12)

    if TONO_OK:
        a, n = X._tinnitus_pcm(None, 2.0)
        chk("editor: sin «sonido» = «Tinnitus 4000 Hz» (como siempre)", n == "Tinnitus 4000 Hz" and a is not None and len(a) == 16000)
    a, n = X._tinnitus_pcm("sonido-borrado", 2.0)
    chk("editor: sonido que ya no existe = su nombre, sin onda inventada", n == "Tinnitus sonido-borrado" and not np.any(a))
    if GRILLO_OK:
        a, n = X._tinnitus_pcm("grillo", 2.0)
        real = dibujo(ST.senal(ST.resolver("grillo"), 2 * 48000, 1, sr=48000)[:, 0], 48000)
        dib = dibujo(a, 8000)
        chk("editor: grillo = «Tinnitus grillo» (antes «Tinnitus 4000 Hz»)", n == "Tinnitus grillo")
        chk("editor: el dibujo del grillo = los picos de 50 ms del sonido real (a 8 kHz salía MUDO)",
            float(np.abs(dib - real[:len(dib)]).max()) < 0.02 and dib.max() > 1.0, f"máx {dib.max():.2f} vs {real.max():.2f}")
except Exception as ex:  # noqa: BLE001
    chk("editor: _tinnitus_pcm", False, f"{type(ex).__name__}: {ex}")

shutil.rmtree(tmp, ignore_errors=True)
for n_, e_, x_ in RES:
    print(f"{e_:6} {n_}" + (f"  [{x_}]" if e_ != "PASA" else ""))
sys.exit(1 if any(e_ == "FALLA" for _, e_, _ in RES) else 0)
