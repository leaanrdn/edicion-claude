# -*- coding: utf-8 -*-
"""QA de AUDIO: cuánto sobresale la voz por encima de la música, medido rama por rama.

    python qa_audio.py "<proyecto>"            # todos los adN con edit/
    python qa_audio.py "<proyecto>" ad3 ad7    # sólo esos

**Qué mide.** Lo que decide si una pieza se entiende en un feed no es el volumen general: es
**cuánto sobresale la voz por encima de la cama**. Acá se reconstruyen las **dos ramas exactamente
como las arma el builder** —la voz con su `loudnorm`, la música con el suyo— y se mide el LUFS
integrado de cada una:

    SEPARACIÓN = LUFS(voz) − LUFS(música)

⚠ **Por qué no se mide sobre el render.** El primer intento buscaba los huecos sin palabra para
oír la música sola. No funciona en esta casa: el trim de silencios deja **0,0-0,5 s** sin voz en
piezas de 40 s, y con eso no se mide nada. El gate lo decía («no se puede medir»), que es lo
correcto, pero no servía. Midiendo las ramas el número sale igual de real y no depende de que la
pieza tenga silencios.

**De dónde sale el objetivo.** `build.py` normaliza la voz a **-14 LUFS**; `armar_job.py` emite
`music_lufs: -37`. La separación de diseño de la casa son **23 dB**. El gate comprueba que lo
entregado se parezca a eso, y sobre todo que **todas las piezas se parezcan entre sí**: la
dispersión es lo que obliga a escuchar una por una.

⛔ **El agujero que este gate existe para tapar:** `build_av.py` —el pipeline de VO sobre b-roll—
mezcla la música con una **ganancia lineal** (`music_vol`), sin normalizar. Dos tracks distintos
al mismo `0.10` pueden quedar a 10 dB de diferencia y no hay forma de enterarse sin medir.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

MUSDIR = Path(r"C:\Users\user\Downloads\EdicionClaude\MUSIC")
VOZ_LUFS = -14.0                 # lo que aplica build.py a la voz
# El par de diseño es voz -14 / música -37 = 23 dB, pero `loudnorm` no aterriza clavado en el
# target: medido sobre 8 piezas, la voz sale a -15,0 y la música a -36,1, o sea **21 dB reales**.
# La banda se centra en lo MEDIDO, no en lo declarado — si no, todo sale «al borde» y el gate
# se vuelve ruido que se aprende a ignorar.
# ⚠ 2026-08-25: Leandro bajó la música 8 dB (music_lufs -37 -> -45). El par de diseño pasa a
# voz -14 / música -45 = **31 dB**, y lo medido ronda los 29. La banda se corre con él.
OBJETIVO = (27.0, 35.0)
AMARILLO = 1.0
DISPERSION_MAX = 3.0             # dB entre la pieza más separada y la menos, dentro de una tanda
LUFS_DISP_MAX = 2.0              # dB de diferencia de volumen entre entregables de la misma tanda


def lufs(path, af=None):
    """LUFS integrado de un archivo, opcionalmente pasándolo antes por un filtro."""
    cmd = ["ffmpeg", "-v", "info", "-i", str(path)]
    if af:
        cmd += ["-af", f"{af},ebur128=peak=true"]
    else:
        cmd += ["-af", "ebur128=peak=true"]
    cmd += ["-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    val = tp = None
    for ln in r.stderr.splitlines():
        s = ln.strip()
        if s.startswith("I:") and "LUFS" in s:
            val = float(s.split()[1])
        elif s.startswith("Peak:") and "dBFS" in s:
            tp = float(s.split()[1])
    return val, tp


def rama_musica(job):
    """(LUFS de la música tal como entra al mix, cómo se fijó). None si la pieza no lleva."""
    nom = job.get("music")
    if not nom:
        return None, "sin música"
    src = MUSDIR / nom if not Path(nom).is_absolute() else Path(nom)
    if not src.exists():
        return None, f"falta {src.name}"
    if "music_lufs" in job:                       # a-roll: normalizada, el número ES el nivel
        v, _ = lufs(src, f"loudnorm=I={job['music_lufs']}:TP=-2.0:LRA=11")
        return v, f"loudnorm {job['music_lufs']}"
    vol = job.get("music_vol")                    # VO: ganancia lineal, hay que medirla
    if vol is None:
        return None, "sin nivel declarado"
    v, _ = lufs(src, f"volume={vol}")
    return v, f"volume {vol} (SIN normalizar)"


def medir(edit):
    job_p = edit / "job.json"
    sb = next(iter(edit.parent.glob("storyboard.json")), None)
    job = json.loads(job_p.read_text(encoding="utf-8")) if job_p.exists() else {}
    if sb:                                        # el pipeline de VO manda su config aparte
        job = {**json.loads(sb.read_text(encoding="utf-8")), **{
            k: v for k, v in job.items() if k not in ("music", "music_vol", "music_lufs")}}

    voz_src = next((edit / n for n in ("spine.wav", "voice_trimmed.wav") if (edit / n).exists()),
                   None)
    if voz_src is None:
        return None
    v_voz, _ = lufs(voz_src, f"loudnorm=I={VOZ_LUFS}:TP=-1.5:LRA=11")
    v_mus, como = rama_musica(job)

    entregable = next((edit / n for n in ("final_fx.mp4", "final.mp4") if (edit / n).exists()),
                      None)
    v_fin, tp_fin = lufs(entregable) if entregable else (None, None)
    return {"voz": v_voz, "musica": v_mus, "como": como,
            "declarada": job.get("musica_declarada"),
            "sep": (v_voz - v_mus) if (v_voz is not None and v_mus is not None) else None,
            "lufs": v_fin, "tp": tp_fin}


def main(base, ads):
    lo, hi = OBJETIVO
    filas, malos = [], 0
    for ad in ads:
        edit = base / ad / "edit"
        if not edit.is_dir():
            continue
        m = medir(edit)
        if m is None:
            print(f"  {ad:5} ?? sin pista de voz (spine.wav / voice_trimmed.wav) — no se mide")
            malos += 1
            continue
        sep = m["sep"]
        if sep is None:
            print(f"  {ad:5} ?? {m['como']} · voz {m['voz']:6.1f} · "
                  f"final {m['lufs']:6.1f} LUFS  pico {m['tp']:5.1f}")
            malos += 1
            continue
        if sep < lo or sep > hi:
            est = f"!! FUERA (objetivo {lo:.0f}-{hi:.0f})"
            malos += 1
        elif sep < lo + AMARILLO or sep > hi - AMARILLO:
            est = "~  al borde"
        else:
            est = "ok"
        # Excepción declarada, misma familia que `EXCEPCIÓN DECLARADA` / `LISTA DECLARADA`: una
        # pieza puede salirse del nivel de la tanda si el job dice POR QUÉ. Se imprime siempre y
        # queda fuera del cálculo de dispersión — sin esto, un ajuste pedido a mano deja el gate
        # en rojo para siempre y se aprende a ignorarlo.
        if m["declarada"]:
            est += f"   · DECLARADA: {m['declarada']}"
        else:
            filas.append((ad, m))
        print(f"  {ad:5} sep {sep:5.1f} dB   voz {m['voz']:6.1f}   música {m['musica']:6.1f}   "
              f"final {m['lufs']:6.1f} LUFS  pico {m['tp']:5.1f}   [{m['como']}]   {est}")

    if filas:
        # ⭐ La DISPERSIÓN importa más que el valor absoluto: una pieza 4 dB fuera del resto es la
        # que obliga a escuchar las ocho. Por eso se mide entre piezas, no sólo contra la vara.
        seps = [m["sep"] for _, m in filas]
        fin = [m["lufs"] for _, m in filas if m["lufs"] is not None]
        d_sep = max(seps) - min(seps)
        print(f"\n  {len(filas)} piezas · separación {min(seps):.1f}–{max(seps):.1f} dB "
              f"(dispersión {d_sep:.1f}) · objetivo {lo:.0f}-{hi:.0f}")
        if d_sep > DISPERSION_MAX:
            print(f"  !! la tanda NO ES PAREJA: {d_sep:.1f} dB entre la pieza más separada y la "
                  f"menos (tope {DISPERSION_MAX:.0f}) — se van a escuchar distinto entre sí")
            malos += 1
        if fin:
            d_fin = max(fin) - min(fin)
            print(f"  entregables · {min(fin):.1f} a {max(fin):.1f} LUFS "
                  f"(dispersión {d_fin:.1f} dB)")
            if d_fin > LUFS_DISP_MAX:
                print(f"  !! y una suena más fuerte que otra: {d_fin:.1f} dB de diferencia "
                      f"(tope {LUFS_DISP_MAX:.0f})")
                malos += 1
    print(f"  {'TODO EN ORDEN' if not malos else f'{malos} pieza(s) para mirar'}")
    return 1 if malos else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    BASE = Path(sys.argv[1])
    if not BASE.is_dir():
        sys.exit(f"!! no existe la carpeta {BASE}")
    ADS = [a for a in sys.argv[2:] if not a.startswith("--")] or \
        sorted((d.name for d in BASE.glob("ad*") if d.is_dir()),
               key=lambda n: int(n[2:]) if n[2:].isdigit() else 0)
    sys.exit(main(BASE, ADS))
