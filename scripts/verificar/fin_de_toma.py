"""fin_de_toma.py — ¿alguna toma de una grabación REAL (FOUNDER) se cortó en la ÚLTIMA palabra? (30-09)

⛔ POR QUÉ: R2-GON ad2 salió «…7 activos con gotas.» sin «sublinguales», ad3 «…no miente: la re—» y ad6 «…esta no—»,
con TODOS los gates en verde. `tomas_founder` tolera que Whisper oiga mal la última palabra del guión («linguales») y
cortaba tras la última que SÍ coincidió → el `fin` caía justo al empezar la palabra que faltaba. Después el anclaje
reinsertaba la palabra (con 0 s o un pedacito de 0,08 s) y el subtítulo, que sale del guión, la mostraba entera.
El filtro «palabra de duración 0 en el timeline» NO alcanza (ad3/ad6 tenían 0,08-0,10 s): la prueba va sobre el CRUDO.

Por cada tramo de `adN/_tomas.json`: la palabra del crudo que empieza en/justo antes del `fin` y termina después
(PARTIDA), o la que arranca pegada al `fin` y se parece (≥ 0,6) a la última palabra del guión (CORTADA) → ROJO con el
`fin` sugerido (silencio real después de la palabra, por envolvente).

    python scripts/verificar/fin_de_toma.py <carpeta del proyecto FOUNDER> [adN ...]
    python scripts/verificar/fin_de_toma.py C:/Users/user/Downloads/FOUNDER/FOUNDER-R2-GON

Correrlo DESPUÉS de `tomas_founder.py` (paso 3 de reglas/FOUNDER-GRABACION-REAL.md) y antes de editar. Sale 1 si hay rojo.
"""
import json
import re
import subprocess
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PARECIDO = 0.6
PEGADA_S = 0.4


def norm(txt):
    t = unicodedata.normalize("NFD", txt.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9x ]+", " ", t).split()


def silencio_tras(crudo, t0, dur=1.5):
    """primer instante tras t0 con 60 ms seguidos ≥ 25 dB bajo el p90 (envolvente 10 ms) → fin sugerido (+0,08 s)."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", str(crudo), "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float)
    if len(x) < 1600:
        return None
    e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(160) / 160, mode="valid")[::160]) + 1e-9)
    p90 = np.percentile(e, 90)
    for k in range(len(e) - 6):
        if (e[k:k + 6] < p90 - 25).all():
            return round(t0 + k * 0.01 + 0.08, 2)
    return None


def revisar(pieza):
    tj = pieza / "_tomas.json"
    if not tj.exists():
        return 0
    d = json.loads(tj.read_text(encoding="utf-8"))
    crudo = Path(d["crudo"])
    tr = crudo.parent / "transcripts" / f"{crudo.stem}.json"
    if not tr.exists():
        print(f"   !! {pieza.name}: sin transcript del crudo ({tr})")
        return 1
    ws = json.loads(tr.read_text(encoding="utf-8"))["words"]
    rojos = 0
    # ⛔ 30-09 (R2-GON ad7): con transcripts faltantes, `editar.py --desde job` armó 4 takes de 6 clips y dio TODO VERDE
    job = pieza / "edit" / "job.json"
    if job.exists():
        n_job = len(json.loads(job.read_text(encoding="utf-8")).get("takes", []))
        if n_job != len(d["tramos"]):
            rojos += 1
            falta = [c.stem for c in sorted(pieza.glob("[0-9][0-9].mp4"))
                     if not (pieza / "edit" / "transcripts" / f"{c.stem}.json").exists()]
            print(f"   !! {pieza.name}: el job tiene {n_job} takes y hay {len(d['tramos'])} tomas cortadas"
                  + (f" — sin transcript: {', '.join(falta)} → `editar.py … --hasta cortes` (transcribe) y "
                     f"`--desde job --rehacer-job`" if falta else ""))
    for t in d["tramos"]:
        # ⛔ 30-09 (R2-GON ad3 toma 03: «…no promete curarte» sin «Mentra» — Whisper oyó «Mientras»): el mismo error
        # al INICIO. La palabra del crudo justo antes de `ini` (pegada) que se parece a la 1ª del guión quedó afuera.
        pri = (norm(t["txt"]) or [""])[0]
        antes = [w for w in ws if w["end"] <= t["ini"] + 0.05]
        desde = [w for w in ws if w["start"] >= t["ini"] - 0.05]
        if antes and desde and pri and pri not in norm(desde[0]["text"]):
            prev = antes[-1]
            rp = SequenceMatcher(None, "".join(norm(prev["text"])), pri).ratio()
            partida_i = prev["end"] > t["ini"] + 0.1
            if (rp >= PARECIDO and desde[0]["start"] - prev["end"] < PEGADA_S) or partida_i:
                rojos += 1
                print(f"   !! {pieza.name} {t['clip']} [{t['etq']}] ini {t['ini']:.2f}: la PRIMERA palabra del guión "
                      f"«{pri}» queda AFUERA — el crudo dice «{prev['text']}» {prev['start']:.2f}-{prev['end']:.2f} "
                      f"(parecido {rp:.2f}) → ini sugerido {max(0, prev['start'] - 0.06):.2f}")
        ult = (norm(t["txt"]) or [""])[-1]
        fin = t["fin"]
        dentro = [w for w in ws if t["ini"] - 0.05 <= w["start"] and w["end"] <= fin + 0.02]
        despues = [w for w in ws if w["start"] >= fin - 0.1]
        if not despues:
            continue
        sig = despues[0]
        partida = sig["start"] < fin - 0.02 and sig["end"] > fin + 0.1
        ult_ok = dentro and ult in norm(dentro[-1]["text"])
        pegada = not dentro or sig["start"] - dentro[-1]["end"] < PEGADA_S
        r = SequenceMatcher(None, "".join(norm(sig["text"])), ult).ratio() if ult else 0
        cortada = not ult_ok and pegada and r >= PARECIDO
        if partida or cortada:
            rojos += 1
            sug = silencio_tras(crudo, sig["start"] + 0.1)
            print(f"   !! {pieza.name} {t['clip']} [{t['etq']}] fin {fin:.2f}: la última palabra del guión «{ult}» "
                  f"{'queda PARTIDA' if partida else 'queda AFUERA'} — el crudo dice «{sig['text']}» "
                  f"{sig['start']:.2f}-{sig['end']:.2f} (parecido {r:.2f}) → fin sugerido {sug}")
    return rojos


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    proy = Path(sys.argv[1])
    piezas = [proy / p for p in sys.argv[2:]] or sorted(p for p in proy.glob("ad*") if p.is_dir())
    rojos = sum(revisar(p) for p in piezas)
    n = sum(len(json.loads((p / "_tomas.json").read_text(encoding="utf-8"))["tramos"])
            for p in piezas if (p / "_tomas.json").exists())
    print(f"== fin_de_toma · {proy.name} · {n} tomas · " + (f"ROJO — {rojos} toma(s) cortada(s) en la última palabra"
                                                           if rojos else "verde — ninguna toma corta la última palabra"))
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
