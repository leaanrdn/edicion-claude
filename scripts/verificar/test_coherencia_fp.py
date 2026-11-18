# -*- coding: utf-8 -*-
"""`coherencia` sin sus 3 falsos positivos medidos (16-11, HERRAMIENTA B).

    python -P scripts/verificar/test_coherencia_fp.py      (exit 0 = todo pasa)

⛔ POR QUÉ EXISTE. `coherencia` (gate de cierre) dio 23 % de rojo de entrada y 38 % siguió rojo tras re-chequear. De
los rojos clasificados el 16-11, tres eran del INSTRUMENTO, no de la edición:
  1. H70-LEAN ad5 (10-11): Whisper alucina «Subtítulos realizados por la comunidad de Amara.org» sobre la música de
     la cola. `oido()` quitaba sólo los trozos listados («subtitulos realizados», «amara») → quedaban «por la .org»
     = «⚠ sobran 3 palabras». Ahora se quita la frase ENTERA.
  2. H77 ad6 (15-11 23:33): el pase largo oyó «lab» por «lado» → «oración no termina: falta lado». La re-transcripción
     AISLADA usaba sólo el hueco entre las palabras vecinas ±0,25 s (14,02-14,16 → 0,64 s de audio) y Whisper devolvió
     «» (está en la caché de ventanas de esa corrida). El editor lo resolvió a mano transcribiendo 12,3-14,5 s
     («…laboratorios de mi lado»). Ahora la ventana aislada tiene ≥ 2 s de contexto (IMPREVISTOS 08-10: en pedacitos
     cortos Whisper falla o inventa).
  3. H74 ad3 (12-11): Whisper oye «chingo» por «ginkgo» (8 veces en los crudos) → «palabra cortada». Va a
     `coherencia_equivalencias.json`, el lugar de lo que Whisper oye mal y no es error de edición.
Control que NO cambia: H77 ad1 (15-11 21:01) con el ad-lib de Veo «posta, re recomendable» sigue en ROJO.

Fixture `fixtures_coherencia_fp/coherencia_fp.json` = las transcripciones REALES de esas corridas (caché de coherencia)
y el texto esperado de su guión congelado. El audio viejo de H77 ad6 ya no existe (se re-editó): el Whisper del caso 2
es un doble que repite las dos respuestas reales (ventana corta → «», ventana con contexto → la del editor).
Copié la forma de `scripts/verificar/test_o2_coherencia_cache.py:10-45` (Whisper FALSO, caché en carpeta temporal,
`chk` y la tabla de resultados).
"""
import json
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC))
sys.stdout.reconfigure(encoding="utf-8")
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))  # noqa: E731
T = Path(tempfile.mkdtemp(prefix="test_coher_fp_"))
FIX = json.loads((Path(__file__).with_name("fixtures_coherencia_fp") / "coherencia_fp.json").read_text(encoding="utf-8"))

import coherencia as C  # noqa: E402

C.CACHE = T / "cache"
VIDEO = T / "entregable.mp4"
VIDEO.write_bytes(b"")
VENTANAS = []


class _Whisper:
    """Doble de Whisper para el caso 2: ventana < 1 s → «» (lo que dio de verdad a las 23:33); con contexto → lo del editor."""
    def transcribe(self, wav, **k):
        ini, fin = VENTANAS[-1]
        return {"text": "" if fin - ini < 1.0 else " tengo a los laboratorios de mi lado, y vos"}


def _a_wav(src, ini=None, fin=None):
    VENTANAS.append((ini or 0.0, fin))
    w = T / f"v{len(VENTANAS)}.wav"
    w.write_bytes(b"")
    return str(w)


C.a_wav = _a_wav
C.modelo = lambda: (_Whisper(), "cpu")
C._hash = lambda src: None
C.SVG.spec_rellenos = lambda *a, **k: []
C._entregable_proy = lambda Tdir, p: VIDEO
C.esperado_madre = lambda *a: (None, "")


def correr(caso):
    f = FIX[caso]
    C.transcribir_entregable = lambda src: (f["words"], f["dur"], "fixture")
    C.esperado_md = lambda *a: (f["E"], f"fixture {caso}")
    VENTANAS.clear()
    rc, lineas, info = C.revisar(str(T), "ad1")
    return rc, lineas


# 1. alucinación de la cola sobre la música (H70-LEAN ad5)
rc, lin = correr("h70_ad5_cola_musica")
chk("H70-LEAN ad5: «Subtítulos realizados por la comunidad de Amara.org» sobre la música → verde", rc == 0, " | ".join(lin)[:160])
cola = [o[3] for o in C.oido(FIX["h70_ad5_cola_musica"]["words"]) if o[1] >= 54.4]
chk("   oido() no deja NINGUNA palabra de la frase alucinada", cola == [], str(cola))

# 2. «lado» oído «lab»: la ventana aislada necesita contexto (H77 ad6 23:33)
rc, lin = correr("h77_ad6_lado_2333")
chk("H77 ad6: falta «lado» → la re-transcripción aislada con contexto lo oye → verde", rc == 0, " | ".join(lin)[:160])
chk("   la ventana aislada dura ≥ 2 s", bool(VENTANAS) and min(b - a for a, b in VENTANAS) >= 2.0,
    str([(round(a, 2), round(b, 2)) for a, b in VENTANAS]))

# 3. «chingo» = «ginkgo» (H74 ad3)
gm, raras, extras = C.alinear(["el", "ginkgo", "biloba", "ayuda"], ["el", "chingo", "biloba", "ayuda"])
chk("H74 ad3: «chingo» (Whisper) = «ginkgo» (guión) → ni rara ni sobra", not raras and not extras and gm.get(1) == 1,
    f"raras {raras} extras {extras}")

# CONTROLES (no cambian)
rc, lin = correr("h77_ad1_adlib_2101")
chk("control H77 ad1: el ad-lib de Veo «posta, re recomendable» sigue en ROJO",
    rc == 1 and any("sobran" in x and "posta" in x.lower() for x in lin), " | ".join(lin)[:160])
gm, raras, extras = C.alinear(["el", "ginkgo", "biloba"], ["el", "gingo", "biloba"])
chk("control: «gingo» (palabra cortada, no equivalente) sigue siendo rara o sigue pareada por parecido",
    gm.get(1) == 1 or raras, f"gm {gm} raras {raras}")

print()
for n, r, d in RES:
    print(f"  {'✅' if r == 'PASA' else '⛔'} {n}" + (f"\n       {d}" if d and r != "PASA" else ""))
ok = all(r == "PASA" for _, r, _ in RES)
print("\n" + ("✅ PASA" if ok else "⛔ FALLA"))
sys.exit(0 if ok else 1)
