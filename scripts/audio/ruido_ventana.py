"""ruido_ventana.py — RUIDO BLANCO ROSA bajo la voz en una ventana del entregable, SIN música en esa ventana (08-10, R4-ANG ad10 «single»).

    python scripts/audio/ruido_ventana.py <proyecto> <adN> [--desde 0] [--hasta T] [--db DB] [--lufs -30] [--entrada final.mp4]

Config (si faltan flags) en `<proyecto>/_edicion.json[adN]["ruido_blanco"] = {"desde": 0, "hasta": 2.37, "lufs": -30, "fade_in": 0.2, "fade_out": 0.05, "musica_in": 0.25}`.

Qué hace sobre `edit/final.mp4` (el video va por stream copy; sólo cambia el audio):
  1. Ruido ROSA (`anoisesrc`), calibrado por EBU R128 integrado en la ventana a `lufs` (default −30; `--db` = ganancia fija).
     Fade-in 0,2 s, fade-out 0,05 s que TERMINA en `hasta`. Se SUMA (el sonido de apertura de la luz no se toca).
  2. MÚSICA fuera de la ventana: se reconstruye la música con la MISMA cadena de `voz_fv4_en_base.py` (loudnorm, fades,
     recorte al largo) y se RESTA de la ventana (1 − g(t)); g = 0 hasta `hasta`, rampa lineal de `musica_in` s (default
     0,25) y 1 después → la música entra con fade corto justo en el corte. No hace falta tocar el build.
  3. Idempotente: la primera vez guarda `edit/final.sin_ruido.mp4`; se re-aplica sobre esa copia mientras `final.mp4` sea
     el que este script escribió (guarda su tamaño+mtime en `edit/_ruido_estado.json`); si subs/fx re-quemaron
     `final.mp4`, la copia se refresca sola. Correr DESPUÉS de fx (y de cualquier `--desde subs`).
  4. Mide y imprime: LUFS del ruido, de la voz (lo que queda) y energía de la música dentro/fuera de la ventana.
Python312 + numpy + soundfile; ffmpeg en el PATH.
"""
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf

E = Path(__file__).resolve().parents[2]
MUSDIR = E / "MUSIC"
SR = 48000


def run(cmd, cap=False):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit("!! " + " ".join(str(c) for c in cmd[:3]) + "\n" + r.stderr[-800:])
    return r


def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout)


def lufs_de(wav, desde=0.0, hasta=None):
    x, sr = sf.read(str(wav), dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    x = x[int(desde * sr):int((hasta if hasta else len(x) / sr) * sr)]
    tmp = wav.with_name("_m.wav")
    sf.write(str(tmp), x, sr)
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(tmp), "-af", "ebur128=peak=none", "-f", "null", "-"],
                       capture_output=True, text=True)
    tmp.unlink()
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else float("-inf")


def rms_db(x):
    v = float(np.sqrt(np.mean(np.square(x)))) if len(x) else 0.0
    return 20 * np.log10(v) if v > 0 else -120.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proy"); ap.add_argument("pieza")
    ap.add_argument("--desde", type=float); ap.add_argument("--hasta", type=float)
    ap.add_argument("--db", type=float, help="ganancia fija del ruido (anula --lufs)")
    ap.add_argument("--lufs", type=float)
    ap.add_argument("--entrada", default="final.mp4")
    a = ap.parse_args()
    proy = Path(a.proy)
    if not proy.is_absolute():
        proy = Path("C:/Users/user/Downloads") / proy
    ED = proy / a.pieza / "edit"
    cfg = {}
    ej = proy / "_edicion.json"
    if ej.exists():
        cfg = json.loads(ej.read_text(encoding="utf-8")).get(a.pieza, {}).get("ruido_blanco", {}) or {}
    t0 = a.desde if a.desde is not None else float(cfg.get("desde", 0.0))
    t1 = a.hasta if a.hasta is not None else cfg.get("hasta")
    if t1 is None:
        sys.exit("!! falta --hasta (o _edicion.json[pieza].ruido_blanco.hasta)")
    t1 = float(t1)
    lufs = a.lufs if a.lufs is not None else float(cfg.get("lufs", -30))
    f_in, f_out, m_in = float(cfg.get("fade_in", 0.2)), float(cfg.get("fade_out", 0.05)), float(cfg.get("musica_in", 0.25))

    J = json.loads((ED / "job.json").read_text(encoding="utf-8"))
    fin = Path(a.entrada) if Path(a.entrada).is_absolute() else ED / a.entrada   # el entregable (post-fx) = ruta absoluta de FINAL CLAUDE
    sin = ED / (Path(a.entrada).stem + ".sin_ruido.mp4")
    est = ED / "_ruido_estado.json"
    firma = lambda p: [p.stat().st_size, int(p.stat().st_mtime)]
    if sin.exists() and est.exists() and json.loads(est.read_text()).get("firma") == firma(fin):
        pass   # final.mp4 es el que escribí yo → parto de la copia limpia
    else:
        shutil.copy2(fin, sin)
    adur = dur(sin)

    W = ED / "_ruido_tmp"; W.mkdir(exist_ok=True)
    base = W / "base.wav"
    run(["ffmpeg", "-y", "-i", sin, "-vn", "-ac", "1", "-ar", SR, base])
    x, _ = sf.read(str(base), dtype="float64")
    n = len(x)

    # música reconstruida (misma cadena que voz_fv4_en_base.py)
    mus = np.zeros(n)
    if J.get("music"):
        mp = MUSDIR / J["music"]
        mdur = dur(mp)
        fin_m, fd = (mdur, float(J.get("music_fade_s", 3.0))) if mdur < adur - 0.05 else (adur, 2.0)
        mw = W / "musica.wav"
        run(["ffmpeg", "-y", "-i", mp, "-af",
             f"atrim=0:{adur:.3f},asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,"
             f"loudnorm=I={J.get('music_lufs', -31)}:TP=-2.0:LRA=11,aresample=48000,afade=t=in:st=0:d=0.5,"
             f"afade=t=out:st={max(0, fin_m - fd):.3f}:d={fd:.3f}", "-t", f"{adur:.3f}", "-ar", SR, mw])
        m, _ = sf.read(str(mw), dtype="float64")
        if m.ndim > 1:
            m = m.mean(1)
        mus[:min(n, len(m))] = m[:n]
    # la música del entregable llega desplazada unos ms (priming del AAC / fx): se estima el lag y la ganancia por correlación
    # sobre un tramo CON voz (la voz no correlaciona con la música) y se aplica antes de restar
    if J.get("music") and mus.any():
        a_, b_ = int(min(3.0, adur * 0.1) * SR), int(min(adur - 1, 30.0) * SR)
        mejor = (-9, 0, 1.0)
        for lag in range(-3000, 3001, 24):
            mm_ = mus[a_ - lag:b_ - lag]; bb_ = x[a_:b_]
            if len(mm_) != len(bb_) or not mm_.any():
                continue
            c = float(bb_ @ mm_ / (np.linalg.norm(bb_) * np.linalg.norm(mm_) + 1e-12))
            if c > mejor[0]:
                mejor = (c, lag, float(bb_ @ mm_ / (mm_ @ mm_)))
        c, lag, gan_m = mejor
        mus = np.roll(mus, lag) * (gan_m if 0.7 < gan_m < 1.4 else 1.0)
        if lag > 0: mus[:lag] = 0
        print(f"[musica] lag estimado {lag / SR * 1000:+.1f} ms · corr {c:.3f} · ganancia {gan_m:.2f}")
    t = np.arange(n) / SR
    g =np.clip((t - t1) / max(m_in, 1e-3), 0, 1)           # 0 hasta t1, rampa, 1
    quitar = np.where(t < t1 + m_in, 1 - g, 0.0)             # fracción de música a restar
    y = x - mus * quitar

    # ruido rosa calibrado
    nw = W / "ruido.wav"
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anoisesrc=color=pink:amplitude=0.5:seed=7:sample_rate={SR}:duration={t1 - t0:.3f}",
         "-ar", SR, "-ac", 1, nw])
    r, _ = sf.read(str(nw), dtype="float64")
    if a.db is not None:
        gan = a.db
    else:
        gan = lufs - lufs_de(nw)
    r = r * 10 ** (gan / 20)
    L = len(r)
    env = np.ones(L)
    k = int(f_in * SR); env[:k] = np.linspace(0, 1, k)
    k2 = int(f_out * SR); env[-k2:] = np.minimum(env[-k2:], np.linspace(1, 0, k2))
    i0 = int(t0 * SR)
    y[i0:i0 + L] += (r * env)[:max(0, min(L, n - i0))]
    pico = float(np.max(np.abs(y[:int((t1 + m_in) * SR)])))   # sólo la zona tocada (el resto ya traía su pico)
    out = W / "mezcla.wav"
    sf.write(str(out), y, SR)
    aac = W / "mezcla.m4a"
    # la voz ya viene al techo del limitador (0,90): el ruido sumado puede pasar de 0,95 → limitador suave 0,95 (inactivo donde no llega)
    tmp = ED / "_final_ruido.mp4"
    cut = 0   # muestras a recortar del inicio: el AAC re-codificado vuelve desplazado unas decenas de muestras (priming) → se mide y se compensa
    for _ in range(3):
        af = "alimiter=limit=0.95:level=false:attack=2:release=30" + (f",atrim=start_sample={cut},asetpts=N/SR/TB,apad" if cut else "")
        run(["ffmpeg", "-y", "-i", out, "-af", af, "-t", f"{adur:.3f}", "-c:a", "aac", "-b:a", "192k", aac])
        run(["ffmpeg", "-y", "-i", sin, "-i", aac, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-t", f"{adur:.3f}", tmp])
        dz = W / "dec.wav"
        run(["ffmpeg", "-y", "-i", tmp, "-vn", "-ac", "1", "-ar", SR, dz])
        d_, _ = sf.read(str(dz), dtype="float64")
        s0, s1 = int(min(5.0, adur * 0.2) * SR), int(min(adur - 1, 15.0) * SR)
        lag = max(range(-400, 401), key=lambda l: float(d_[s0 + l:s1 + l] @ y[s0:s1]) / (np.linalg.norm(d_[s0 + l:s1 + l]) + 1e-12))
        print(f"[sync] desfase del audio nuevo contra el original: {lag} muestras ({lag / SR * 1000:+.2f} ms)")
        if lag == 0:
            break
        cut += lag
    else:
        sys.exit("!! no se pudo alinear el audio (desfase)")
    tmp.replace(fin)
    est.write_text(json.dumps({"firma": firma(fin), "t0": t0, "t1": t1, "lufs": lufs}), encoding="utf-8")

    # medición sobre lo escrito
    z = W / "chk.wav"
    run(["ffmpeg", "-y", "-i", fin, "-vn", "-ac", "1", "-ar", SR, z])
    yy, _ = sf.read(str(z), dtype="float64")
    s = lambda a_, b_: slice(int(a_ * SR), int(b_ * SR))
    print(f"[ruido] ventana {t0:.2f}-{t1:.2f} s · ganancia {gan:+.1f} dB · ruido solo {lufs_de(nw) + gan:.1f} LUFS")
    print(f"[ruido] mezcla en ventana: {lufs_de(z, t0, t1):.1f} LUFS · voz+apertura sin ruido: {lufs_de(base, t0, t1):.1f} LUFS (base con música)")
    print(f"[musica] RMS de la música reconstruida: ventana {rms_db(mus[s(t0, t1)]):.1f} dBFS · {t1 + m_in:.2f}-{t1 + m_in + 2:.2f} s {rms_db(mus[s(t1 + m_in, t1 + m_in + 2)]):.1f} dBFS")
    resid = yy[s(t0, t1)] - (r * env)[:int((t1 - t0) * SR)][:len(yy[s(t0, t1)])] if False else None
    print(f"[musica] resta aplicada: 100 % hasta {t1:.2f} s, rampa {m_in:.2f} s · pico final {pico:.2f}")
    shutil.rmtree(W, ignore_errors=True)


if __name__ == "__main__":
    main()
