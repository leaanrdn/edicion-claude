# -*- coding: utf-8 -*-
# REGLA DURA (Leandro 2026-09-19): al terminar la edición de TODO video, correr esta verificación
# sobre el ENTREGABLE final. Transcribe con Whisper medium y marca los defectos que se rompen en
# silencio y sólo se oyen: (1) "Corte" audible en el cuerpo, (2) relleno/muletilla colado tras el
# ancla, (3) una oración/bloque DUPLICADO (el defecto de R61-MA-2). Sale 1 si algo se marca.
# uso: python qa_final_video.py <video1.mp4> [video2.mp4 ...]
import re, sys, os, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.comun.gpu_lock import cargar_whisper  # 07-10: turno de Whisper del sistema (uno en la máquina; importa whisper)
from scripts.comun.ancla import indices_ancla  # 12-11: UNA regla del ancla (antes un set + 2 parches sueltos acá)
RELLENO=[ "suscribete","suscribe","gracias por ver","amara.org","no debe de ir","es relleno",
          "te lo muestro en un minuto","asi que atento","comparte este video","dale like",
          "no hay nada aprendido" ]
def norm(s):
    s=unicodedata.normalize("NFD",s.lower()); s="".join(c for c in s if unicodedata.category(c)!="Mn")
    return re.sub(r"[^a-z0-9 ]","",s).strip()
def anclas_audibles(words):
    """«Corte» audible en el entregable (words de Whisper con `word`/`start`). QUÉ es ancla = `scripts/comun/ancla.py`:
    «corte» siempre; corto/cortó/cort/curte/korte/corten sólo como oración suelta. Así «te quedás corto con el silencio»
    (R64-c6) y «me lo cortó Mentra» (H74 ad1) no dan rojo sin parches por palabra anterior."""
    return [f'«Corte» audible en t={words[i]["start"]:.2f} ({words[i]["word"].strip()!r})' for i in indices_ancla(words)]
def check(path):
    m=check.m
    r=m.transcribe(path, language="es", word_timestamps=True)
    words=[w for s in r["segments"] for w in s.get("words",[])]
    txt=r["text"].strip(); low=norm(txt)
    flags=[]
    # ANCLA audible: word-level (Whisper la escribe "Corte"/"Cort."/"Corté"… — text-level la pierde)
    flags += anclas_audibles(words)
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
