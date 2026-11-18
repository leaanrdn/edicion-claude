# -*- coding: utf-8 -*-
"""cadencia_ref.py — la CADENCIA de cada referencia, medida y local (Leandro 15-11, H77: «analices un poco la cadencia de una
partecita de cada video y lo replicas también»). Sin Claude ni modelos: Whisper ya corrió (analizar_referencias, paso T).

    .venv-voz/Scripts/python.exe -P scripts/analisis/cadencia_ref.py <Downloads/HNN> [--ingles <carpeta con transcript (N).txt>]
        [--idioma en]   transcribe cada ref en SU idioma (Whisper medium local, marcas por palabra, candado de GPU) a
                        `_referencias/_cadencia/<ref>.<idioma>.json` y mide con ESAS marcas (las de edit/transcripts salen
                        traducidas si transcribir.py forzó «es»: el texto no sirve y las pausas pueden correrse)

De `_referencias/edit/transcripts/<ref>.json` (marcas por palabra; aunque Whisper traduzca, los HUECOS y el tiempo de habla
son los del audio): tiempo de habla, pausas ≥ 0,35 s (cuántas por minuto y la mediana), frases entre pausas (s), y —con el
texto original en inglés (`--ingles`, el de Drive)— sílabas por segundo del original. Clasifica: RÁPIDA ≥ 5,0 sil/s
inglés · NORMAL 4,0–5,0 · PAUSADA < 4,0 (inglés conversado ~4,5; castellano ~6). Sale `_referencias/_cadencia.json` y una
línea por ref. El castellano a ese ritmo: sil/s inglés × 1,3 (`ES_POR_EN`, la relación de las dos lenguas al mismo tempo
percibido), y esa tasa fija la DURACIÓN de cada toma (`segundos_es`).
"""
import json, re, sys
from pathlib import Path
from statistics import median

PAUSA = 0.35
ES_POR_EN = 1.3
FON_POR_SIL = 2.24   # fonemas por sílaba, mediana medida (16-11, H77: 79 tomas, 2,0-2,7); misma que cadencia_fonemas


def silabas_en(texto):
    n = 0
    for w in re.findall(r"[a-zA-Z']+", texto.lower()):
        g = re.findall(r"[aeiouy]+", w)
        k = len(g) - (1 if w.endswith("e") and not w.endswith(("le", "ee")) and len(g) > 1 else 0)
        n += max(1, k)
    return n


def silabas_es(texto):
    """Sílabas aproximadas en castellano: grupos vocálicos (diptongo = 1), números como palabras si vienen escritos."""
    t = texto.lower()
    return sum(max(1, len(re.findall(r"[aeiouáéíóúü]+", w))) for w in re.findall(r"[a-záéíóúüñ0-9]+", t))


def segundos_es(texto, sil_s_en):
    return silabas_es(texto) / (sil_s_en * ES_POR_EN)


def transcribir(videos, idioma, salida):
    """Whisper medium (el de transcribir.py) en el idioma ORIGINAL, una vez por ref (caché en `salida`)."""
    falta = [v for v in videos if not (salida / f"{v.stem}.{idioma}.json").exists()]
    if not falta:
        return
    raiz = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(raiz))
    from scripts.comun.gpu_lock import gpu
    import whisper
    with gpu("cadencia_ref"):
        m = whisper.load_model("medium")
        for v in falta:
            x = m.transcribe(str(v), language=idioma, word_timestamps=True, fp16=True)
            words = [{"text": w["word"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3)}
                     for sg in x["segments"] for w in sg.get("words", [])]
            (salida / f"{v.stem}.{idioma}.json").write_text(json.dumps({"language": idioma, "text": x["text"].strip(),
                                                                         "words": words}, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"  {v.name}: {len(words)} palabras ({idioma})")
        del m


def medir(js, ingles=None):
    d = json.loads(Path(js).read_text(encoding="utf-8"))
    w = [x for x in d["words"] if x.get("type", "word") == "word"]
    if not w:
        return None
    if ingles is None and d.get("language") == "en":
        ingles = d["text"]
    gaps = [(w[i + 1]["start"] - w[i]["end"]) for i in range(len(w) - 1)]
    pausas = [g for g in gaps if g >= PAUSA]
    habla = (w[-1]["end"] - w[0]["start"]) - sum(pausas)
    frases, ini = [], w[0]["start"]
    for i, g in enumerate(gaps):
        if g >= PAUSA:
            frases.append(w[i]["end"] - ini); ini = w[i + 1]["start"]
    frases.append(w[-1]["end"] - ini)
    r = {"inicio_habla": round(w[0]["start"], 2), "fin_habla": round(w[-1]["end"], 2), "habla_s": round(habla, 1),
         "pausas": len(pausas), "pausas_por_min": round(len(pausas) / max(habla, 1) * 60, 1),
         "pausa_mediana_s": round(median(pausas), 2) if pausas else 0, "frase_mediana_s": round(median(frases), 1)}
    if ingles:
        s = silabas_en(ingles)
        r["silabas_en"] = s
        r["sil_s_en"] = round(s / habla, 2)
        r["cadencia"] = "RÁPIDA" if r["sil_s_en"] >= 5.0 else "NORMAL" if r["sil_s_en"] >= 4.0 else "PAUSADA"
        r["sil_s_es_objetivo"] = round(r["sil_s_en"] * ES_POR_EN, 2)
        # 16-11 (HERRAMIENTA F): el mismo objetivo en FONEMAS (la unidad del sistema; sílabas al lado, informativo)
        r["fon_s_es_objetivo"] = round(r["sil_s_es_objetivo"] * FON_POR_SIL, 1)
    return r


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    T = Path(a[0]); ing = None
    if "--ingles" in a:
        ing = Path(a[a.index("--ingles") + 1])
    tr = T / "_referencias" / "edit" / "transcripts"
    idioma = a[a.index("--idioma") + 1] if "--idioma" in a else None
    if idioma:
        tr = T / "_referencias" / "_cadencia"
        tr.mkdir(exist_ok=True)
        transcribir(sorted((T / "_referencias").glob("*.mp4")), idioma, tr)
    out = {}
    for js in sorted(tr.glob(f"*.{idioma}.json" if idioma else "*.json")):
        ref = js.stem.split(".")[0]
        txt = None
        if ing:
            f = ing / f"transcript ({ref}).txt"
            txt = f.read_text(encoding="utf-8", errors="replace") if f.exists() else None
            if txt and re.search(r"speaking in foreign language|I'm not sure what you're saying", txt):
                txt = None   # alucinación de la transcripción de Drive: no se mide en inglés
        r = medir(js, None if idioma else txt)
        if not r:
            continue
        out[ref] = r
        print(f"{ref}: habla {r['habla_s']} s · {r.get('sil_s_en', '–')} sil/s en ({r.get('cadencia', 'sin inglés')}) · "
              f"pausas {r['pausas']} ({r['pausas_por_min']}/min, mediana {r['pausa_mediana_s']} s) · frase mediana {r['frase_mediana_s']} s"
              + (f" → castellano a {r['sil_s_es_objetivo']} sil/s = {r['fon_s_es_objetivo']} fon/s" if "sil_s_es_objetivo" in r else ""))
    (T / "_referencias" / "_cadencia.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
