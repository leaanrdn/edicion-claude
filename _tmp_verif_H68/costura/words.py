# -*- coding: utf-8 -*-
import sys, json
from pathlib import Path
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude")
from scripts.comun.gpu_lock import cargar_whisper
sys.stdout.reconfigure(encoding="utf-8")
D = "C:/Users/user/Downloads"
OUT = Path(f"{D}/EdicionClaude/_tmp_verif_H68/costura")
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
m = cargar_whisper("medium", "verif_costura_H68")
for i in map(int, sys.argv[1:]):
    p = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    r = m.transcribe(p, language="es", word_timestamps=True)
    words = [(w["word"].strip(), round(w["start"], 2), round(w["end"], 2)) for s in r["segments"] for w in s["words"]]
    json.dump({"segments": [(round(s["start"], 2), round(s["end"], 2), s["text"].strip()) for s in r["segments"]], "words": words}, open(OUT / f"words_ad{i}.json", "w", encoding="utf-8"), ensure_ascii=False)
    seam = NH[i] / 30
    print(f"== ad{i} seam {seam:.2f}")
    for s in r["segments"][:3]:
        print(f"  {s['start']:.2f}-{s['end']:.2f} {s['text'].strip()}")
    print("  primeras palabras:", words[:4])
    near = [w for w in words if seam - 2.2 <= w[1] <= seam + 2.2]
    print("  alrededor del seam:", near)
    print("  últimas 10 palabras:", words[-10:])
    print("  fin voz (última palabra end):", words[-1][2], " dur completo", r["segments"][-1]["end"])
