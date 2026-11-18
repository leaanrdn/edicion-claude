# -*- coding: utf-8 -*-
# REGLA DURA (Leandro 2026-09-19): al terminar la edición de TODO video, correr esta verificación
# sobre el ENTREGABLE final. Transcribe con Whisper medium y marca los defectos que se rompen en
# silencio y sólo se oyen: (1) "Corte" audible en el cuerpo, (2) relleno/muletilla colado tras el
# ancla, (3) una oración/bloque DUPLICADO (el defecto de R61-MA-2). Sale 1 si algo se marca.
# uso: python qa_final_video.py <video1.mp4> [video2.mp4 ...]
import whisper, re, sys, os, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.comun.gpu_lock import cargar_whisper  # 07-10: turno de Whisper del sistema (uno en la máquina)
RELLENO=[ "suscribete","suscribe","gracias por ver","amara.org","no debe de ir","es relleno",
          "te lo muestro en un minuto","asi que atento","comparte este video","dale like",
          "no hay nada aprendido" ]
def norm(s):
    s=unicodedata.normalize("NFD",s.lower()); s="".join(c for c in s if unicodedata.category(c)!="Mn")
    return re.sub(r"[^a-z0-9 ]","",s).strip()
# variantes del ancla como las oye Whisper (mismas que INEQ de asmr61) — normalizadas
ANCLA={"corte","corto","cort","curte","korte","corten"}   # "corten": R64-c2, 2026-09-23
def check(path):
    m=check.m
    r=m.transcribe(path, language="es", word_timestamps=True)
    words=[w for s in r["segments"] for w in s.get("words",[])]
    txt=r["text"].strip(); low=norm(txt)
    flags=[]
    # ANCLA audible: word-level (Whisper la escribe "Corte"/"Cort."/"Corté"… — text-level la pierde)
    for i,w in enumerate(words):
        # «quedás/quedó/quedarse CORTO» es el modismo del guión, no el ancla (R64-c6, 2026-09-23:
        # «te quedás corto con el silencio» daba rojo). Sólo «corto», y sólo tras una forma de QUEDAR.
        if norm(w["word"])=="corto" and i and norm(words[i-1]["word"]).startswith("qued"):
            continue
        # 12-11 (H74-ad1): «me lo cortó» (guión: «ese círculo me lo cortó Mentra») = verbo del guión, no el ancla.
        if norm(w["word"])=="corto" and i and norm(words[i-1]["word"])=="lo":
            continue
        if norm(w["word"]) in ANCLA:
            flags.append(f'«Corte» audible en t={w["start"]:.2f} ({w["word"].strip()!r})')
    for ph in RELLENO:
        if norm(ph) in low: flags.append(f'relleno: "{ph}"')
    # oraciones duplicadas (>=5 palabras, aparecen 2+ veces)
    sents=[norm(s) for s in re.split(r"[.?!]", txt) if len(norm(s).split())>=5]
    seen={}
    for s in sents:
        seen[s]=seen.get(s,0)+1
    for s,c in seen.items():
        if c>=2: flags.append(f'oración duplicada ×{c}: "{s[:50]}…"')
    return txt, flags
def main(paths):
    check.m=cargar_whisper("medium", "qa_final_video")
    bad=0
    for p in paths:
        name=os.path.basename(p)
        if not os.path.exists(p): print(f"{name}: NO EXISTE"); bad+=1; continue
        txt,flags=check(p)
        if flags:
            bad+=1; print(f"\n⚠⚠ {name} — DEFECTOS:")
            for f in flags: print(f"    - {f}")
        else:
            print(f"✅ {name} — limpio")
    print(f"\n{'TODO LIMPIO' if not bad else str(bad)+' CON DEFECTO'}")
    return 1 if bad else 0
if __name__=="__main__":
    sys.exit(main(sys.argv[1:]))
