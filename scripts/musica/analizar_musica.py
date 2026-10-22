"""analizar_musica.py — la ficha de cada canción del pool: compás, secciones y ÁNIMO medido.

Leandro, 2026-09-24: la música se CLAVA según el guión — (4) la canción se ELIGE por pieza cruzando
su ánimo con el tono del guión, y (1) los cortes juegan con el compás con ORDEN y SORPRESA (ver
`cortes_al_compas.py`). Esto es lo que ambos leen.

    python scripts/musica/analizar_musica.py                 # todo MUSIC/monton/ (lo que falte)
    python scripts/musica/analizar_musica.py <pista.WAV> …   # esas
    flags: --rehacer

Escribe `MUSIC/<carpeta>/_analisis/<pista>.json`:
  bpm, beats[], compases[] (el 1 de cada 4), tonalidad + confianza, energía cada 0,5 s,
  secciones (saltos de energía ≥3 dB entre ventanas de 4 s), y los rasgos del ÁNIMO:
  pulso (onsets/s), percusion (fracción percusiva, HPSS), brillo (centroide Hz), dinamica (dB p90-p10).

⚠ Lo que MIDE vs lo que ESTIMA (medido 2026-09-24 sobre las 7 de monton):
  · beats y BPM: firmes (el BPM puede salir a la MITAD o al DOBLE; los beats caen igual en la grilla).
  · tonalidad: floja (confianza ~0,6 en 6 de 7; confunde relativas: «Do menor» = Mi♭ mayor). Pesa poco.
  · el ÁNIMO no se oye: lo que manda es `_animo.json` (etiqueta de Leandro, una palabra por pista);
    los rasgos sólo desempatan y cubren pistas nuevas sin etiquetar.
"""
import json, sys
from pathlib import Path
import numpy as np
import librosa

RAIZ = Path(__file__).resolve().parents[2]
POOL = RAIZ / "MUSIC" / "monton"
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
NOTAS = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]
SR = 22050


def analizar(p: Path) -> dict:
    y, sr = librosa.load(str(p), sr=SR, mono=True, duration=180)
    onset = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, bf = librosa.beat.beat_track(onset_envelope=onset, sr=sr)
    beats = librosa.frames_to_time(bf, sr=sr)
    # compás: de las 4 fases posibles, la que junta más fuerza de ataque en sus beats es el «1»
    fuerza = [onset[bf[k::4]].sum() if len(bf[k::4]) else 0 for k in range(4)]
    fase = int(np.argmax(fuerza))
    compases = beats[fase::4]
    ch = librosa.feature.chroma_cqt(y=y, sr=sr).mean(1)
    cand = [(float(np.corrcoef(np.roll(MAJ, k), ch)[0, 1]), NOTAS[k], "mayor") for k in range(12)] + \
           [(float(np.corrcoef(np.roll(MIN, k), ch)[0, 1]), NOTAS[k], "menor") for k in range(12)]
    conf, nota, modo = max(cand)
    rms = librosa.feature.rms(y=y)[0]; tr = librosa.times_like(rms, sr=sr)
    db = 20 * np.log10(rms + 1e-9)
    energia = [round(float(db[(tr >= a) & (tr < a + 0.5)].mean()), 1) for a in np.arange(0, tr[-1] - 0.5, 0.5)]
    v4 = [float(db[(tr >= a) & (tr < a + 4)].mean()) for a in np.arange(0, tr[-1] - 4, 4)]
    secciones = [{"t": 4.0 * (i + 1), "salto_db": round(v4[i + 1] - v4[i], 1)}
                 for i in range(len(v4) - 1) if abs(v4[i + 1] - v4[i]) >= 3]
    har, per = librosa.effects.hpss(y)
    ons = librosa.onset.onset_detect(onset_envelope=onset, sr=sr, units="time")
    return {
        "pista": p.name, "dur": round(len(y) / sr, 2),
        "bpm": round(float(np.atleast_1d(tempo)[0]), 1),
        "beats": [round(float(b), 3) for b in beats], "compases": [round(float(b), 3) for b in compases],
        "tonalidad": f"{nota} {modo}", "modo": modo, "tonalidad_conf": round(conf, 2),
        "energia_05s": energia, "secciones": secciones,
        "rasgos": {
            "pulso": round(len(ons) / (len(y) / sr), 2),
            "percusion": round(float(np.sum(per ** 2) / (np.sum(har ** 2) + np.sum(per ** 2) + 1e-9)), 3),
            "brillo": round(float(librosa.feature.spectral_centroid(y=y, sr=sr).mean()), 0),
            "dinamica": round(float(np.percentile(db, 90) - np.percentile(db, 10)), 1),
        },
    }


def ficha(p: Path, rehacer=False) -> dict:
    out = p.parent / "_analisis" / (p.stem + ".json")
    if out.exists() and not rehacer and out.stat().st_mtime > p.stat().st_mtime:
        return json.load(open(out, encoding="utf-8"))
    out.parent.mkdir(exist_ok=True)
    d = analizar(p)
    json.dump(d, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    return d


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pistas = [Path(a) for a in args] or sorted(POOL.glob("*.[wWmM][aApP][vV3]"))
    for p in pistas:
        d = ficha(p, "--rehacer" in sys.argv)
        r = d["rasgos"]
        print(f"{d['pista'][:26]:26} {d['bpm']:5.0f} BPM · {d['tonalidad']:10} ({d['tonalidad_conf']:.2f}) · "
              f"pulso {r['pulso']:.1f}/s · perc {r['percusion']:.2f} · brillo {r['brillo']:.0f} Hz · "
              f"secciones {len(d['secciones'])} · 1er compás {d['compases'][0] if d['compases'] else '—'}")
