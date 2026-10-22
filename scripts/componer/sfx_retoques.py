# -*- coding: utf-8 -*-
"""sfx_retoques.py — sonidos sueltos del EDITOR DE RETOQUES (V19c): «+ Sonido» del banco de `SONIDOS/` sobre el entregable.

    python scripts/componer/sfx_retoques.py <carpeta-de-la-pieza> <entregable.mp4> [--dry]

Lo llama `sonido_broll.py` AL FINAL (va dentro del paso `fx` de editar.py, después del tinnitus/ambiente), así que toda
corrida que rehace el entregable lo vuelve a poner. Lee `<pieza>/edit/sfx_retoques.json` (lo escribe `aplicar_editor.py`):

    {"agregar": [{"id": "n1", "archivo": "Ding.WAV", "t": 22.5, "vol_db": -9.0}],
     "existentes": {"tinnitus": {"desp": 1.2, "vol_db": -14}, "ambiente": {"borrar": true}}}

`agregar[].t` = instante del ATAQUE (segundos del video): el sonido se pone en `t − ataque_del_archivo` (ataque = 1.ª muestra al
10 % del pico; memoria `sfx-se-alinea-por-el-ataque`, nunca por la muestra 0). `vol_db` = nivel del sonido RESPECTO DE LA VOZ
(50 ms más fuertes del sonido contra el p95 de los 50 ms de la voz en la pieza; 0 = tan fuerte como la voz, −9 = 9 dB abajo).
`existentes` lo consume `sonido_broll.py` (tinnitus/ambiente) y fx_pass (whoosh de apertura: `--apertura-ataque`, `--sfx-vol`).
La mezcla de la pieza NO se toca: si la suma pasara de 0,95 se baja SOLO el sonido agregado (por bloques de 10 ms).
Idempotente: base = `edit/_sfx_retoques_base.mp4` (el entregable antes de este paso); informe en `edit/_sfx_retoques.json`.
Sin `agregar` no hace nada (salida idéntica).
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
EDIC = Path(__file__).resolve().parents[2]
SND = EDIC / "SONIDOS"
SR = 48000


def sonido_ruta(nombre):
    for f in SND.iterdir():
        if f.is_file() and f.name.lower() == str(nombre).lower():
            return f
    return None


def leer(src, ch, ss=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{ss:.3f}"] if ss else []) + ["-i", str(src)]
    cmd += (["-t", f"{dur:.3f}"] if dur else []) + ["-vn", "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode or not r.stdout:
        return None
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, ch).copy()


def canales(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels",
                        "-of", "csv=p=0", str(src)], capture_output=True, text=True)
    try:
        return int(r.stdout.strip().splitlines()[0])
    except (ValueError, IndexError):
        return 2


def frames_db(x, ms=50):
    n = int(ms / 1000 * SR)
    k = len(x) // n
    if not k:
        return np.zeros(0)
    y = x[:k * n].reshape(k, n, -1)
    return 10 * np.log10(np.mean(np.square(y), axis=(1, 2)) + 1e-12)


def ataque_s(mono, thr=0.10):
    """1.ª muestra que llega al 10 % del pico (como fx_pass.onset_s), en segundos."""
    pk = float(np.max(np.abs(mono))) if len(mono) else 0.0
    if pk <= 0:
        return 0.0
    return int(np.argmax(np.abs(mono) >= thr * pk)) / SR


def ref_voz_db(mix):
    f = frames_db(mix)
    f = f[f > -40]
    return float(np.percentile(f, 95)) if len(f) else -20.0


def preparar(item, ch):
    """→ (audio (n,ch) float32, ataque_s, nivel_db 50 ms) o None."""
    f = sonido_ruta(item.get("archivo", ""))
    if f is None:
        print(f"   !! sfx_retoques: no existe «{item.get('archivo')}» en SONIDOS/")
        return None
    a = leer(f, ch)
    if a is None or not len(a):
        return None
    fr = frames_db(a)
    return a, ataque_s(a.mean(axis=1)), float(fr.max()) if len(fr) else -60.0


def restaurar_si_mio(edit, ent):
    """Guarda para `sonido_broll.py` corrido SOLO sobre un entregable que ya tiene estos sonidos: devuelve el entregable a su
    estado previo (la base de este paso) para que no se sumen dos veces."""
    inf, base = edit / "_sfx_retoques.json", edit / "_sfx_retoques_base.mp4"
    try:
        d = json.loads(inf.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    st = ent.stat()
    if d.get("salida") == [st.st_size, st.st_mtime_ns] and base.exists():
        shutil.copy2(base, ent)
        st = ent.stat()
        sb = edit / "_sonido_broll.json"
        try:
            j = json.loads(sb.read_text(encoding="utf-8"))
            j["salida"] = [st.st_size, st.st_mtime_ns]
            sb.write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
        except (OSError, ValueError):
            pass
        inf.unlink(missing_ok=True)
        return True
    return False


def aplicar(pieza, ent, dry=False):
    pieza, ent = Path(pieza), Path(ent)
    edit = pieza / "edit"
    cfg = {}
    try:
        cfg = json.loads((edit / "sfx_retoques.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    agregar = [x for x in (cfg.get("agregar") or []) if x.get("archivo") and x.get("t") is not None and not x.get("borrar")]
    inf, base = edit / "_sfx_retoques.json", edit / "_sfx_retoques_base.mp4"
    if not agregar:
        inf.unlink(missing_ok=True)
        base.unlink(missing_ok=True)
        return 0
    if not ent.exists():
        print(f"   sfx_retoques: no existe {ent}")
        return 1
    try:
        prev = json.loads(inf.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        prev = {}
    st = ent.stat()
    if prev.get("salida") != [st.st_size, st.st_mtime_ns] or not base.exists():
        if not dry:
            shutil.copy2(ent, base)
    fuente = base if base.exists() else ent
    ch = canales(fuente)
    mix = leer(fuente, ch)
    if mix is None:
        print("   sfx_retoques: el entregable no tiene audio")
        return 1
    ref = ref_voz_db(mix)
    out, hechos = mix.copy(), []
    for it in agregar:
        pr = preparar(it, ch)
        if pr is None:
            continue
        a, atk, nivel = pr
        t = float(it["t"])
        vol = float(it.get("vol_db", -9.0))
        ini = t - atk
        if ini < 0:                      # el ataque pedido cae antes de que el archivo pueda arrancar: se recorta el aire inicial
            a = a[int(-ini * SR):]
            ini = 0.0
        i0 = int(round(ini * SR))
        g = 10 ** ((ref + vol - nivel) / 20)
        a = a * g
        n = min(len(a), len(out) - i0)
        if n <= 0:
            print(f"   !! sfx_retoques: «{it['archivo']}» en t={t:g} s cae fuera del video: se ignora")
            continue
        out[i0:i0 + n] += a[:n]
        hechos.append({"id": it.get("id"), "archivo": it["archivo"], "t": round(t, 3), "inicio": round(i0 / SR, 4),
                       "ataque_archivo": round(atk, 4), "vol_db": vol, "ganancia_db": round(20 * np.log10(g), 1),
                       "ref_voz_db": round(ref, 1)})
        print(f"   sfx_retoques: «{it['archivo']}» ataque en {t:.3f} s (inicio {i0 / SR:.3f}, ataque del archivo {atk * 1000:.0f} ms) "
              f"· {vol:+g} dB sobre la voz (p95 {ref:.1f} dB)")
    if dry or not hechos:
        return 0
    add = out - mix
    lim = np.ones(len(out), dtype=np.float32)
    k = 1.0
    if np.any(np.abs(out) > 0.95):
        g = np.min(np.clip((0.95 - np.abs(mix)) / np.maximum(np.abs(add), 1e-9), 0.0, 1.0), axis=1)
        b = 480
        nb = -(-len(g) // b)
        gb = np.minimum.reduceat(g, np.arange(0, len(g), b))
        gb = np.minimum(gb, np.minimum(np.r_[gb[1:], 1.0], np.r_[1.0, gb[:-1]]))
        lim = np.minimum(np.interp(np.arange(len(g)), np.arange(nb) * b + b / 2, gb).astype(np.float32), g)
        out = mix + add * lim[:, None]
        k = float(lim.min())
        print(f"   sfx_retoques: agregados bajados en {100 * float(np.mean(lim < 0.999)):.2f} % de las muestras (mín ×{k:.2f})")
    tmp_raw, tmp_mp4 = edit / "_sfx_retoques.f32", edit / "_sfx_retoques_tmp.mp4"
    out.astype(np.float32).tofile(tmp_raw)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-f", "f32le", "-ar", str(SR), "-ac", str(ch),
                        "-i", str(tmp_raw), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", str(tmp_mp4)], capture_output=True, text=True)
    tmp_raw.unlink(missing_ok=True)
    if r.returncode:
        print("   !! sfx_retoques: ffmpeg falló:\n" + r.stderr[-800:])
        return 1
    os.replace(tmp_mp4, ent)
    st = ent.stat()
    inf.write_text(json.dumps({"salida": [st.st_size, st.st_mtime_ns], "agregados": hechos, "limite_x": round(k, 3)},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pieza")
    ap.add_argument("entregable")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    return aplicar(a.pieza, a.entregable, a.dry)


if __name__ == "__main__":
    sys.exit(main())
