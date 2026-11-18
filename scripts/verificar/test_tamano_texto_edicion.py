# -*- coding: utf-8 -*-
"""test_tamano_texto_edicion.py — 16-11 (HERRAMIENTA A2, H77 ad1-ad6): `tamano_texto` daba ROJO en las 6 piezas (67 % de entrada,
71 % sigue tras «arreglar», 28 % declarado) por el OCR del RÓTULO del paquete VELIA («ACOMPAÑA», «FRUTOS ROJOS», «elmtacsnno»):
mide TODO el texto del cuadro, y del lado de la referencia también (ref 1 = etiquetas «CLINICALLY STUDIED»… mediana 0,0177 contra
subtítulos de ~0,04). El `--ignorar` por pieza era un regex que crecía pieza a pieza. Ahora el gate mide SÓLO el texto que pone la
edición: entregable = eventos del master.ass + carteles (`final_txt*.json`); referencia = lo que transcribe su voz
(`clasificar_texto.cobertura_voz`, la misma regla del analizador) + sus carteles (`_analisis/<ref>.json` overlays).
Forma copiada de test_cartel_contraste_real.py (chk/fallas, casos sintéticos + el caso real si está en disco).
Uso: .venv-voz/Scripts/python.exe scripts/verificar/test_tamano_texto_edicion.py   (exit 0 = pasa)"""
import json
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import tamano_texto as TT  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra else ""))
    if not ok:
        fallas.append(n)


def L(t, txt, h, y0=0.6):
    return {"t": t, "txt": txt, "sc": 0.95, "x0": 0.2, "y0": y0, "x1": 0.8, "y1": y0 + h}


# ── 1. entregable: sub del master.ass + cartel del sidecar quedan; el rótulo del paquete se va ──────────────────────
eventos = [(0.0, 2.0, "Si tomás uno por día"), (2.0, 4.0, "bajás de peso"), (0.0, 3.0, "ADIÓS ANTOJOS")]
E = [L(0.5, "Si tomás uno por día", 0.042), L(2.5, "bajás de peso", 0.041), L(1.0, "ADIÓS ANTOJOS", 0.05, 0.2),
     L(0.5, "ACOMPAÑA FRUTOS ROJOS", 0.012, 0.8), L(2.5, "elmtacsnno", 0.011, 0.8), L(3.0, "BIENESTARDIARIO", 0.013, 0.8),
     L(5.5, "bajás de peso", 0.041)]   # fuera de la vida del evento (5,5 s vs 2-4 s): no es el sub
try:
    sal = TT.solo_edicion(E, eventos)
    txts = [l["txt"] for l in sal]
    chk("entregable: quedan sub + cartel (3 líneas)", len(sal) == 3, str(txts))
    chk("entregable: el rótulo del paquete NO cuenta", not any(x in txts for x in ("ACOMPAÑA FRUTOS ROJOS", "elmtacsnno",
                                                                                     "BIENESTARDIARIO")), str(txts))
except AttributeError as ex:
    chk("entregable: solo_edicion existe", False, str(ex))

# ── 1b. H77 ad3: el sub DICE «activador del metabolismo» mientras el paquete lo tiene IMPRESO → casa por texto y tiempo; lo
#        separa el lugar y el tamaño del evento del ASS (y_base 1123, fs 134): el rótulo es 0,33·fs de alto ────────────────
geo = {"yb": 1123.0, "fs": 134.0}
try:
    sal = TT.solo_edicion([L(10.0, "nuestro activador", 0.040, 0.540), L(10.0, "Activadordel", 0.0240, 0.600),
                           L(11.0, "metabolismo", 0.0219, 0.620), L(11.0, "del metabolismo", 0.041, 0.541)],
                          [(9.8, 10.6, "nuestro activador", geo), (10.6, 11.5, "del metabolismo", geo)])
    chk("ad3: rótulo con el mismo texto que el sub NO cuenta (2 líneas)",
        [l["txt"] for l in sal] == ["nuestro activador", "del metabolismo"], str([l["txt"] for l in sal]))
except (AttributeError, TypeError, IndexError) as ex:
    chk("ad3: geometría del evento", False, str(ex))

# ── 2. referencia: lo que dice la voz (subtítulo) + sus carteles; las etiquetas del frasco se van ───────────────────
words = [{"text": w, "start": 0.2 + 0.25 * i, "end": 0.4 + 0.25 * i, "type": "word"}
         for i, w in enumerate("If you drink just one of these every day".split())]
R = [L(0.5, "If you drink just one", 0.042), L(1.5, "of these every day,", 0.046),
     L(0.5, "CLINICALLY STUDIED", 0.0209, 0.65), L(0.5, "WELLNESSSYSTEM", 0.0177, 0.65), L(9.0, "Metabolism Booster", 0.016),
     L(6.0, "LOSE 12 POUNDS", 0.05, 0.2)]
ov_ref = [(5.5, 7.0, "LOSE 12 POUNDS")]
try:
    sal = TT.solo_edicion(R, ov_ref, words=words)
    txts = [l["txt"] for l in sal]
    chk("referencia: quedan subtítulo (voz) + cartel (3 líneas)", len(sal) == 3, str(txts))
    chk("referencia: etiquetas NO cuentan", not any("CLINICALLY" in x or "WELLNESS" in x or "Booster" in x for x in txts),
        str(txts))
except (AttributeError, TypeError) as ex:
    chk("referencia: solo_edicion(words=) existe", False, str(ex))

# ── 2b. referencia con la voz TRADUCIDA (H77: Whisper en «es» sobre una ref en inglés): vale la BANDA del subtítulo que midió
#        eventos_video (y0-y1 + alto de letra); la etiqueta de otro alto o fuera de la banda no entra ─────────────────────────
try:
    sal = TT.solo_edicion([L(0.5, "If you drink just one", 0.042, 0.61), L(0.5, "CLINICALLY STUDIED", 0.0209, 0.646),
                           L(3.0, "Evident Metabolism", 0.0594, 0.671), L(4.0, "WELLNESS SYSTEM", 0.016, 0.615)],
                          [], words=None, banda=(0.609, 0.657, 0.0422))
    chk("ref con voz traducida: la banda del sub separa (1 línea)", [l["txt"] for l in sal] == ["If you drink just one"],
        str([l["txt"] for l in sal]))
except (AttributeError, TypeError) as ex:
    chk("ref: solo_edicion(banda=) existe", False, str(ex))

# ── 3. sin eventos ni voz → no se filtra (comportamiento viejo, no hay con qué separar) ─────────────────────────────
try:
    chk("sin eventos: no filtra", len(TT.solo_edicion(E, [])) == len(E))
except AttributeError as ex:
    chk("sin eventos: no filtra", False, str(ex))

# ── 4. eventos de la pieza = master.ass + sidecars del cartel ──────────────────────────────────────────────────────
with tempfile.TemporaryDirectory() as td:
    ed = Path(td)
    (ed / "master.ass").write_text(
        "[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
        "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        "Style: Sub,Poppins,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,2,0,0,600,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
        "Dialogue: 0,0:00:00.00,0:00:02.00,Sub,,0,0,0,,{\\fs90}Si tomás uno por día\n", encoding="utf-8")
    (ed / "final_txt.json").write_text(json.dumps({"texto": "ADIÓS\nANTOJOS", "desde": 0.0, "hasta": 3.0}), encoding="utf-8")
    try:
        ev = TT.eventos_pieza(ed)
        tx = " | ".join(e[2] for e in ev)
        chk("eventos_pieza lee el ASS", any("tomás uno" in e[2] for e in ev), tx)
        chk("eventos_pieza lee el cartel (un evento por renglón)", any(e[2] == "ADIÓS" for e in ev) and any(e[2] == "ANTOJOS" for e in ev), tx)
    except AttributeError as ex:
        chk("eventos_pieza existe", False, str(ex))

# ── 5. caso REAL H77 (si está en disco): ad2 con el OCR ya cacheado del entregable + la ref 2 ──────────────────────
DL = Path.home() / "Downloads"
cache = Path(tempfile.gettempdir()) / "tamano_texto"
ed2 = DL / "H77" / "ad2" / "edit"
ocr_e = sorted(cache.glob("final_50738205_*.ocr.json"))
ref2 = DL / "H77" / "_referencias" / "2.mp4"
ocr_r = next((c for c in (cache / f"2_{ref2.stat().st_size}_60.ocr.json", cache / "2_60.ocr.json") if c.exists()),
             cache / "2_60.ocr.json") if ref2.exists() else cache / "-"
if ed2.is_dir() and ocr_e and ocr_r.exists() and hasattr(TT, "eventos_pieza"):
    E = [l for l in json.loads(ocr_e[0].read_text(encoding="utf-8"))["lineas"] if len(l["txt"].replace(" ", "")) >= 8
         and l.get("sc", 0) >= 0.80]
    e = TT.resumen(TT.solo_edicion(E, TT.eventos_pieza(ed2)))
    R = [l for l in json.loads(ocr_r.read_text(encoding="utf-8"))["lineas"] if len(l["txt"].replace(" ", "")) >= 8
         and l.get("sc", 0) >= 0.80]
    r = TT.resumen(TT.solo_edicion(R, **TT.eventos_ref(ref2)))
    chicas = [l["txt"] for l in TT.solo_edicion(E, TT.eventos_pieza(ed2)) if l["y1"] - l["y0"] < 0.024]
    chk("H77 ad2 real: sin líneas bajo el piso (eran 70 de rótulo)", not chicas, str(chicas[:6]))
    chk("H77 ad2 real: texto ≥ 85 % de la ref (era 75 %)", bool(e and r and e["med"] >= 0.85 * r["med"]),
        f"ent {e} · ref {r}")
else:
    print("(sin el caso real H77 ad2 en disco / caché: se saltea)")

print("\nTODO PASA" if not fallas else f"\n{len(fallas)} FALLA(S): {fallas}")
sys.exit(1 if fallas else 0)
