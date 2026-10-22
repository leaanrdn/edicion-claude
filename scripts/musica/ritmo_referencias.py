# -*- coding: utf-8 -*-
"""ritmo_referencias.py — cómo están CORTADAS las referencias contra su música, MEDIDO (local: sin Claude ni Gemini).

    .venv-voz/Scripts/python.exe scripts/musica/ritmo_referencias.py <Downloads/RNN> [--solo G7,G9]

Origen: Leandro 03-10 («sonido: sin tokens, cierto?»): las auditorías dejaban «música y sonido: no determinado».
Por cada referencia con música (`_referencias/_musica.json` → `MUSIC/referencias/RNN-<ref>.wav`, la música aislada SIN
voz, en el mismo tiempo que el video):
  · BEATS y compases de esa música (`analizar_musica.ficha`, librosa).
  · CORTES de la referencia: los de la auditoría (`_auditoria/<ref>.md`, manda) o, sin auditoría, los del análisis
    (`_analisis/<ref>.json`).
  · cada corte se clasifica igual que `cortes_al_compas.py`: sobre (|d| ≤ 40 ms, ★ si es el 1 del compás) · antes
    (−160…−40 ms) · después (40…160 ms) · libre (más lejos).
  · GOLPE EN EL CORTE: pico de ataque (onset) del audio sin voz a ±0,15 s del corte, ≥ 2× la mediana de los ataques
    del tema — un efecto de sonido (whoosh, clic, impacto) o un acento de la música que el editor usó. No distingue
    entre los dos: lo dice como «golpe».
Salida: `_referencias/_RITMO.md` (≤ 4 líneas por referencia) + una línea por referencia en stdout.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analizar_musica as AM  # noqa: E402


def num(s):
    return float(s.replace(",", "."))


def cortes_de(R, ref):
    au = R / "_auditoria" / f"{ref}.md"
    if au.exists():
        t1 = [num(m.group(2)) for m in re.finditer(r"^\|\s*\d+\s*\|\s*([\d,.]+)\s*-\s*([\d,.]+)\s*\|", au.read_text(encoding="utf-8"), re.M)]
        if t1:
            return t1[:-1], "auditoría"
    an = R / "_analisis" / f"{ref}.json"
    if an.exists():
        pl = json.loads(an.read_text(encoding="utf-8")).get("planos", [])
        return [float(p["t1"]) for p in pl[:-1]], "análisis"
    return [], "—"


def clase(d):
    a = abs(d)
    return "sobre" if a <= 0.040 else ("antes" if -0.160 <= d < -0.040 else "despues" if 0.040 < d <= 0.160 else "libre")


def golpes(wav, cortes):
    import librosa
    y, sr = librosa.load(str(wav), sr=22050, mono=True)
    env = librosa.onset.onset_strength(y=y, sr=sr)
    tt = librosa.times_like(env, sr=sr)
    med = float(np.median(env[env > 0])) if (env > 0).any() else 1.0
    out = []
    for c in cortes:
        m = (tt >= c - 0.15) & (tt <= c + 0.15)
        pk = float(env[m].max()) if m.any() else 0.0
        out.append(pk / med if med else 0.0)
    return out


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return 2
    R = Path(a[0]) / "_referencias"
    solo = set(a[a.index("--solo") + 1].split(",")) if "--solo" in a else None
    mus = json.loads((R / "_musica.json").read_text(encoding="utf-8")).get("referencias", {})
    filas = [f"# Ritmo de las referencias de {Path(a[0]).name} (MEDIDO: `ritmo_referencias.py`, local)\n",
             "> Cortes contra el beat de su música aislada: sobre ≤ 40 ms (★ = 1 del compás) · antes/después ≤ 160 ms (jugada) · "
             "libre. «Golpe» = ataque fuerte del audio sin voz a ±0,15 s del corte (efecto de sonido o acento de la música).\n"]
    for ref, info in sorted(mus.items(), key=lambda kv: int(re.sub(r"\D", "", kv[0]) or 0)):
        if solo and ref not in solo:
            continue
        cortes, fuente = cortes_de(R, ref)
        wav = EC / "MUSIC" / info["archivo"] if info.get("archivo") else None
        if not info.get("musica") or not wav or not wav.exists():
            print(f"{ref}: sin música aislada")
            filas.append(f"## {ref}\n- sin música aislada\n")
            continue
        f = AM.ficha(wav)
        beats, comp = np.array(f["beats"]), set(round(x, 3) for x in f.get("compases", []))
        if not len(beats) or not cortes:
            filas.append(f"## {ref}\n- sin beats o sin cortes\n")
            continue
        gs = golpes(wav, cortes)
        det, cuenta = [], {"sobre": 0, "antes": 0, "despues": 0, "libre": 0}
        for c, g in zip(cortes, gs):
            i = int(np.argmin(np.abs(beats - c)))
            d = c - beats[i]
            k = clase(d)
            cuenta[k] += 1
            estrella = "★" if k == "sobre" and round(float(beats[i]), 3) in comp else ""
            det.append(f"{c:.2f}{'' if k == 'sobre' else ' ' + k}{estrella} ({d * 1000:+.0f} ms){' GOLPE ×%.1f' % g if g >= 2 else ''}")
        n = len(cortes)
        ngolpe = sum(g >= 2 for g in gs)
        res = (f"{f['bpm']} bpm · {n} cortes ({fuente}): sobre {cuenta['sobre']} · antes {cuenta['antes']} · después "
               f"{cuenta['despues']} · libre {cuenta['libre']} · golpe en {ngolpe}/{n} cortes")
        print(f"{ref}: {res}")
        filas.append(f"## {ref}\n- {res}\n- cortes: " + " · ".join(det) + "\n")
    (R / "_RITMO.md").write_text("\n".join(filas) + "\n", encoding="utf-8")
    print(f"-> {R / '_RITMO.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
