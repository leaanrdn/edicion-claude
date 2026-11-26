"""FOUNDER: cambia la VOZ de `edit/av_nosubs.mp4` por la voz aislada con FV4, sin tocar el video (30-09, Leandro:
«la tool se usa siempre en los FOUNDER»).

    python scripts/audio/voz_fv4_en_base.py <proyecto> <adN>        (Python312; el FV4 lo corre en .venv-voz)

1. `edit/spine.wav` → `edit/spine_fv4.wav` (aislar_voz.py --motor voz-llena; si ya existe, se reusa).
2. Re-mezcla con la MISMA cadena de build.py::music_mux (loudnorm −14 · vvol · música job["music"] a music_lufs,
   fades 0,5/2 s, amix + alimiter 0.9) y largo = dur(spine).
3. Verifica sincronía por ENVOLVENTE contra el audio actual de av_nosubs (lag 0 ±10 ms, corr ≥0,8) — si la
   composición hubiera corrido el audio, frena.
4. Backup `edit/_old/pre-fv4/av_nosubs.mp4` y remux (video copy). Después: `editar.py … --desde subs --seguir`.
Sirve para piezas cuya música la mezcló el build (R1/R2-GON). Hook + cuerpo pegado → `pegar_hook_solovoz.py --spine`.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

E = Path(__file__).resolve().parents[2]
VENV = E / ".venv-voz" / "Scripts" / "python.exe"
MUSDIR = E / "MUSIC"


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(f"!! rc={r.returncode}: {' '.join(map(str, cmd))[:300]}\n{r.stderr[-800:]}")
    return r


def dur(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)


def recortar_al_spine():
    """X1 (auditoría 24-10): ¿la rama SIN música lleva `-t <largo del spine>` como la rama con música? CAMBIA la salida (quita 33-67 ms de
    silencio del final de los entregables): la decisión vive en scripts/comun/decisiones/fv4_audio.json (campo
    `recortar_audio_al_spine_sin_musica`; env FV4_AUDIO_AL_SPINE=0|1 la pisa). Sin el archivo: apagado (salida de siempre)."""
    import os
    v = os.environ.get("FV4_AUDIO_AL_SPINE")
    if v is not None:
        return v.strip() not in ("", "0", "false", "no")
    try:
        d = json.loads((E / "scripts" / "comun" / "decisiones" / "fv4_audio.json").read_text(encoding="utf-8"))
        return bool(d.get("recortar_audio_al_spine_sin_musica", False))
    except Exception:  # noqa: BLE001
        return False


def cmd_sin_musica(fv4, vox, adur, nuevo, recortar=None):
    """ffmpeg de la rama SIN música. Con `recortar` lleva `-t {adur:.3f}` (loudnorm rellena hasta el siguiente múltiplo de 100 ms)."""
    recortar = recortar_al_spine() if recortar is None else recortar
    cmd = ["ffmpeg", "-y", "-i", fv4, "-af", vox, "-c:a", "aac", "-b:a", "192k"]
    if recortar:
        cmd += ["-t", f"{adur:.3f}"]
    return cmd + [nuevo]


def dur_stream(f, sel="a:0"):
    r = run(["ffprobe", "-v", "error", "-select_streams", sel, "-show_entries", "stream=duration", "-of", "csv=p=0", f]).stdout.split()
    return float(r[0]) if r else 0.0


def fps_video(f):
    try:
        a, b = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                    "-of", "csv=p=0", f]).stdout.strip().split("/")
        return float(a) / float(b)
    except Exception:  # noqa: BLE001
        return 30.0


def audio_vs_video_ok(f):
    """(ok, dif_s): el stream a:0 mide lo del v:0 con ≤ ½ cuadro de diferencia."""
    dif = dur_stream(f, "a:0") - dur_stream(f, "v:0")
    return abs(dif) <= 0.5 / fps_video(f), dif


def env(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", "16000",
                                      "-f", "f32le", "-"], capture_output=True).stdout, dtype=np.float32)
    m = len(x) // 160
    return np.log(np.sqrt((x[:m * 160].reshape(m, 160) ** 2).mean(1)) + 1e-4)


def main():
    # 30-09: ruta relativa como editar.py (cwd → EdicionClaude → Downloads); antes buscaba sólo en el cwd y
    # `FOUNDER/FOUNDER-R2-GON` desde EdicionClaude daba FileNotFoundError.
    P = Path(sys.argv[1])
    if not P.is_absolute():
        P = next((b / P for b in (Path.cwd(), E, Path.home() / "Downloads") if (b / P).is_dir()), P)
    ED = P.resolve() / sys.argv[2] / "edit"
    J = json.load(open(ED / "job.json", encoding="utf-8"))
    base, spine, fv4 = ED / "av_nosubs.mp4", ED / "spine.wav", ED / "spine_fv4.wav"
    # 08-10: `editar.py` corre esto solo tras cada `build` en FOUNDER. Si el rebuild cambió la VOZ (otras tomas), el
    # `spine_fv4.wav` viejo no sirve: huella (md5 de spine.wav) en `spine_fv4.json`; distinta → se re-aísla.
    import hashlib
    huella = hashlib.md5(spine.read_bytes()).hexdigest()
    hj = ED / "spine_fv4.json"
    vieja = json.loads(hj.read_text(encoding="utf-8")).get("spine_md5") if hj.exists() else None
    if fv4.exists() and vieja is None and abs(dur(fv4) - dur(spine)) > 0.002:
        vieja = "otra"                  # sin huella (FV4 de antes del 08-10): el largo distinto delata otra voz
    if fv4.exists() and vieja not in (None, huella):
        print("[fv4] spine.wav cambió desde el último FV4 (rebuild con otras tomas): se re-aísla")
        fv4.unlink()
    if not fv4.exists():
        run([VENV, E / "scripts" / "audio" / "aislar_voz.py", spine, "--out", ED, "--motor", "voz-llena"])
        (ED / "spine_voz_voz-llena.wav").replace(fv4)
    hj.write_text(json.dumps({"spine_md5": huella}), encoding="utf-8")
    adur = dur(spine)
    print(f"[fv4] spine {adur:.3f} s · fv4 {dur(fv4):.3f} s")

    nuevo = ED / "_audio_fv4.m4a"
    vox = f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,volume={J.get('vvol', 1.0)}"
    if J.get("music"):
        lufs = J.get("music_lufs", -31)
        # música más corta que el video → sin loop: degradé al final y el resto sin música (Leandro 03-10)
        mdur = dur(MUSDIR / J["music"])
        fin, fd = (mdur, float(J.get("music_fade_s", 3.0))) if mdur < adur - 0.05 else (adur, 2.0)
        fc = (f"[0:a]{vox},aformat=sample_rates=48000:channel_layouts=mono[v];"
              f"[1:a]atrim=0:{adur:.3f},asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,"
              f"loudnorm=I={lufs}:TP=-2.0:LRA=11,aresample=48000,afade=t=in:st=0:d=0.5,"
              f"afade=t=out:st={max(0, fin - fd):.3f}:d={fd:.3f}[m];"
              f"[v][m]amix=inputs=2:duration=first:normalize=0[mx];[mx]alimiter=limit=0.9:level=false[a]")
        run(["ffmpeg", "-y", "-i", fv4, "-i", MUSDIR / J["music"], "-filter_complex", fc,
             "-map", "[a]", "-t", f"{adur:.3f}", "-c:a", "aac", "-b:a", "192k", nuevo])
    else:
        run(cmd_sin_musica(fv4, vox, adur, nuevo))   # X1: con el flag, `-t {adur}` igual que la rama con música

    ea, eb = env(base), env(nuevo)
    m = min(len(ea), len(eb))
    rho, lag = max((float(np.corrcoef(ea[15:m - 15], eb[15 + l:m - 15 + l])[0, 1]), l * 10) for l in range(-15, 16))
    print(f"[sync] envolvente nueva vs av_nosubs actual: lag {lag:+d} ms · corr {rho:.2f}")
    if abs(lag) > 10 or rho < 0.8:
        nuevo.unlink()
        sys.exit("!! SINCRONÍA: el audio de av_nosubs no es el del build (¿la composición lo movió?) — no se toca")

    bk = ED / "_old" / "pre-fv4"
    bk.mkdir(parents=True, exist_ok=True)
    if not (bk / "av_nosubs.mp4").exists():
        shutil.copy2(base, bk / "av_nosubs.mp4")
    # 01-10 (R2-GON ad5): el VIDEO sale SIEMPRE del av_nosubs ACTUAL — antes salía del backup `pre-fv4/` y, tras una
    # re-composición, dejaba el video viejo (58,23 s) con el audio nuevo (56,93 s) diciendo OK. El video del actual es el
    # mismo aunque ya tenga voz FV4 (sólo cambia el audio).
    src = ED / "_av_nosubs_src.mp4"
    shutil.copy2(base, src)
    tmp = ED / "_av_nosubs_fv4.mp4"
    run(["ffmpeg", "-y", "-i", src, "-i", nuevo, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
         "-c:a", "copy", tmp])   # sin -shortest: le comía 1 cuadro al video (GON ad1 1549→1548)
    src.unlink()
    vdur = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration",
                                 "-of", "csv=p=0", str(tmp)], capture_output=True, text=True).stdout.strip().rstrip(",") or 0)
    if abs(vdur - adur) > 0.02:   # video vs voz (no el contenedor: un audio viejo más largo lo estiraba, GON ad4)
        tmp.unlink()
        sys.exit(f"!! video {vdur:.3f} s ≠ voz {adur:.3f} s — ¿el spine es de otra composición? no se toca")
    if recortar_al_spine():   # X1: el audio también mide lo que el video (antes sólo se comparaba el video contra el spine)
        ok_av, dif_av = audio_vs_video_ok(tmp)
        if not ok_av:
            tmp.unlink()
            sys.exit(f"!! audio a:0 {dif_av * 1000:+.0f} ms respecto del video (tope ½ cuadro) — no se toca")
    tmp.replace(base)
    nuevo.unlink()
    print(f"OK av_nosubs con voz FV4 · video {dur(base):.3f} s · backup {bk / 'av_nosubs.mp4'}")


if __name__ == "__main__":
    main()
