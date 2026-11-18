# -*- coding: utf-8 -*-
"""test_ancla.py — el ancla «Corte.» se reconoce con UNA regla (`scripts/comun/ancla.py`), no con 5 listas (12-11, H74 ad3).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía en H74:
  1. ad3 [DÓNDE NACE] dice «…la zona se queda corta y te avisa con ese ruido. Te juro.» → `qa_clips_generados`
     daba `!! ANCLA c3-DONDE-NACE__v1/v2 — habla después de «Corte»` y `normalizar_ancla.py` TRUNCABA el transcript
     en «corta» (se perdía «y te avisa con ese ruido»).
  2. ad1 [PRODUCTO] «me lo cortó Mentra. Trae…» → la misma lista vieja (corto = cortó sin tilde) también lo agarraba.
  3. Lo que SÍ es ancla tiene que seguir agarrándose: «…pocas unidades. Corte. Dale, mandale mecha.» (ad-lib
     después del ancla, el caso que motivó normalizar_ancla) y un «Corta.» suelto como oración.
  4. La lista estaba copiada con contenidos distintos en normalizar_ancla, qa_clips_generados, partir_multitoma,
     mfa_align y combo_layout → todos importan `comun.ancla` y ninguno trae su propia lista de variantes.
  5. (12-11, 2.ª vuelta) `scripts/watcher/qa_final_video.py` (Corte audible en el ENTREGABLE) tenía otra convención:
     su set + parches sueltos por palabra anterior («tras qued-», y el editor de ad1 sumó «tras lo» a mano). Sin el
     parche, «me lo cortó Mentra» daba «Corte audible». Ahora `anclas_audibles(words)` = comun.ancla. Ídem
     suggest_combos.py (ancla al final) y test_cortes.py --reales (ancla adentro del take).
Los transcripts de H74 se LEEN y se copian a un temporal; nada de H74 se escribe.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DLR = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


AD3 = DLR / "H74" / "ad3" / "edit" / "transcripts" / "c3-DONDE-NACE__v1.json"
AD3B = DLR / "H74" / "ad3" / "edit" / "transcripts" / "c3-DONDE-NACE__v2.json"
AD1 = DLR / "H74" / "ad1" / "edit" / "transcripts" / "c1-PRODUCTO__v1.json"
GUION = EDIC / "guiones" / "H74" / "mentra-h74-jueves-6.md"


def palabras(texto, paso=0.4):
    return [{"text": t, "start": round(k * paso, 2), "end": round(k * paso + paso - 0.05, 2)}
            for k, t in enumerate(texto.split())]


ADLIB = palabras("Quedan pocas unidades. Corte. Dale, mandale mecha.")
SUELTA = palabras("Te avisa con ese ruido. Corta.")
PREGUNTA = palabras("Quedan pocas unidades. ¿Corto? Dale, mandale.")


def leer(p):
    return [w for w in json.loads(p.read_text(encoding="utf-8")).get("words", []) if w.get("text", "").strip()]


# ---------------------------------------------------------------- 1 · la función compartida
try:
    from comun.ancla import es_ancla, indices_ancla  # noqa: E402
except ImportError as e:
    es_ancla = indices_ancla = None
    chk("existe scripts/comun/ancla.py con es_ancla(words, i) e indices_ancla(words)", False, f"({e})")

if es_ancla:
    for p in (AD3, AD3B):
        ws = leer(p)
        chk(f"{p.parent.parent.parent.name}/{p.stem}: «se queda corta y te avisa» NO es ancla",
            indices_ancla(ws) == [], f"→ {[ws[i]['text'] for i in indices_ancla(ws)]}")
    ws = leer(AD1)
    chk("ad1/c1-PRODUCTO__v1: «me lo cortó Mentra. Trae…» NO es ancla", indices_ancla(ws) == [],
        f"→ {[ws[i]['text'] for i in indices_ancla(ws)]}")
    chk("«…pocas unidades. Corte. Dale, mandale mecha.» → ancla en «Corte.»", indices_ancla(ADLIB) == [3],
        f"→ {indices_ancla(ADLIB)}")
    chk("«…ese ruido. Corta.» suelta → ancla", indices_ancla(SUELTA) == [5], f"→ {indices_ancla(SUELTA)}")
    chk("«…unidades. ¿Corto? Dale…» (entonación de pregunta) → ancla", indices_ancla(PREGUNTA) == [3],
        f"→ {indices_ancla(PREGUNTA)}")
    chk("strings sueltos también: es_ancla(['Corta.'], 0)", es_ancla(["Corta."], 0) is True)
    chk("«corte» exacta cuenta aunque no sea oración suelta («un corte de luz»)",
        es_ancla(palabras("Hubo un corte de luz."), 2) is True)
    chk("…salvo que el guión del bloque la diga (guion=)",
        es_ancla(palabras("Hubo un corte de luz."), 2, guion="Hubo un corte de luz.") is False)
    chk("el «Corte.» del final del guión NO exime al ancla (guion con «Corte.» al cierre)",
        indices_ancla(ADLIB, guion="Quedan pocas unidades. Corte.") == [3], f"→ {indices_ancla(ADLIB, guion='Quedan pocas unidades. Corte.')}")
    chk("formato `t` de combo_layout ([{t, s}])", es_ancla([{"t": "listo.", "s": 0}, {"t": "Corte.", "s": 1}], 1) is True)

# ---------------------------------------------------------------- 2 · consumidores, de verdad (en un temporal)
tmp = Path(tempfile.mkdtemp(prefix="test_ancla_"))
try:
    tr = tmp / "ad3" / "edit" / "transcripts"
    tr.mkdir(parents=True)
    shutil.copy(AD3, tr / AD3.name)
    shutil.copy(AD1, tr / "c3-PRODUCTO__v1.json")           # el texto de ad1, en la carpeta de prueba
    (tr / "c3-CIERRE-OFERTA__v1.json").write_text(json.dumps(
        {"text": " ".join(w["text"] for w in ADLIB), "words": ADLIB}, ensure_ascii=False), encoding="utf-8")
    for p in tr.glob("*.json"):                              # sin su mp4 qa_clips lo saltea como FANTASMA
        (tmp / "ad3" / (p.stem + ".mp4")).write_bytes(b"")

    # qa_clips_generados: sin falso «!! ANCLA» en DÓNDE NACE ni en PRODUCTO; el ad-lib real sigue en rojo
    r = subprocess.run([sys.executable, str(EDIC / "qa_clips_generados.py"), str(tmp), str(GUION), "ad3"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(EDIC))
    anclas = [ln.strip() for ln in r.stdout.splitlines() if "!! ANCLA" in ln]
    chk("qa_clips_generados: DÓNDE NACE no da «!! ANCLA»", not any("DONDE-NACE" in a for a in anclas), f"{anclas}")
    chk("qa_clips_generados: «me lo cortó Mentra» no da «!! ANCLA»", not any("PRODUCTO" in a for a in anclas), f"{anclas}")
    chk("qa_clips_generados: el ad-lib después de «Corte.» SIGUE en rojo", any("CIERRE-OFERTA" in a for a in anclas),
        f"{anclas or r.stderr[-300:]}")

    # normalizar_ancla: no trunca lo que es guión; sí trunca el ad-lib
    r = subprocess.run([sys.executable, str(EDIC / "normalizar_ancla.py"), str(tmp)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(EDIC))
    n3 = len(leer(tr / AD3.name))
    n1 = len(leer(tr / "c3-PRODUCTO__v1.json"))
    nc = [w["text"] for w in leer(tr / "c3-CIERRE-OFERTA__v1.json")]
    chk("normalizar_ancla: DÓNDE NACE queda ENTERO", n3 == len(leer(AD3)), f"({n3} de {len(leer(AD3))} palabras) {r.stderr[-200:]}")
    chk("normalizar_ancla: PRODUCTO («cortó Mentra») queda ENTERO", n1 == len(leer(AD1)), f"({n1} de {len(leer(AD1))})")
    chk("normalizar_ancla: el ad-lib se corta en «Corte.»", nc and nc[-1] == "Corte.", f"→ …{' '.join(nc[-3:])}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# ---------------------------------------------------------------- 3 · qa_final_video (entregable: words de Whisper con `word`)
def whisper_fmt(ws):
    return [{"word": " " + w["text"], "start": w["start"], "end": w["end"]} for w in ws]


try:
    sys.path.insert(0, str(EDIC))
    from scripts.watcher import qa_final_video as QF  # noqa: E402
    audibles = getattr(QF, "anclas_audibles", None)
except Exception as e:  # noqa: BLE001
    audibles = None
    print("   (qa_final_video no importa:", e, ")")
chk("qa_final_video.anclas_audibles(words) existe (la regla sale de comun.ancla)", audibles is not None)
if audibles:
    chk("qa_final_video: «me lo cortó Mentra» (H74 ad1) NO es «Corte» audible", audibles(whisper_fmt(leer(AD1))) == [],
        f"{audibles(whisper_fmt(leer(AD1)))}")
    r64 = palabras("Y te quedás corto con el silencio de la noche.")
    chk("qa_final_video: «te quedás corto con el silencio» (R64-c6) NO", audibles(whisper_fmt(r64)) == [])
    chk("qa_final_video: «…pocas unidades. Corte. Dale…» SÍ", len(audibles(whisper_fmt(ADLIB))) == 1,
        f"{audibles(whisper_fmt(ADLIB))}")
    chk("qa_final_video: «…de noche. Cort.» SÍ", len(audibles(whisper_fmt(palabras("Te pita de noche. Cort.")))) == 1)

# ---------------------------------------------------------------- 4 · nadie trae su propia lista
VARIANTE = re.compile(r"""["'](?:corta|corto|cortá|cortó|cort|curte|korte|courting|cording|quarting)["']""")
for f in ("normalizar_ancla.py", "qa_clips_generados.py", "partir_multitoma.py", "mfa_align.py", "combo_layout.py",
          "suggest_combos.py", "scripts/watcher/qa_final_video.py", "scripts/verificar/test_cortes.py"):
    src = (EDIC / f).read_text(encoding="utf-8")
    propia = VARIANTE.findall(src) + re.findall(r"^def es_ancla\(", src, re.M) + re.findall(r'==\s*"lo"', src)
    chk(f"{f}: usa comun.ancla y no trae lista propia", "comun.ancla" in src and not propia, f"{propia[:4]}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
