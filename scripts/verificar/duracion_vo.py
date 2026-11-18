# -*- coding: utf-8 -*-
"""¿Cuánto tiene que durar cada voz en off que Leandro graba en ElevenLabs? (10-11, Leandro: «siempre que me des
para generar la voz en off de REF, dime cuánto debe durar aprox»)

    python -P scripts/verificar/duracion_vo.py <doc_voces.md> [--escribir]

El doc tiene una sección por pieza: `## H70 ad2 — …` + el texto en un bloque ```…```.
Por cada sección:
  1. busca la referencia de la pieza en el doc madre (`<T>-LEAN/_referencias/*.docx.md`, «GUION N · de P03 — …»);
  2. transcribe la referencia con Whisper (una vez; caché en `_referencias/_analisis/<REF>_voz.json`) y mide su ritmo:
     palabras ÷ (fin de la última palabra − inicio de la primera) = palabras por segundo, pausas incluidas;
  3. duración aprox. = palabras de NUESTRO texto ÷ ese ritmo, con un margen de ±8 %.
Si la referencia no tiene voz medible, usa el ritmo medido de ElevenLabs (2,6-3,2 pal/s, `vo_vs_madre.py`).

`--escribir` pone (o reemplaza) en cada sección la línea «**Duración aprox.:** …» abajo de «**Carpeta:**».
Es la duración de la VOZ sola: sin la endcard, que se recicla en la edición.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
sys.path.insert(0, str(RAIZ))
import tanda_nombre as tn  # noqa: E402

PAL = re.compile(r"[a-záéíóúüñ0-9]+", re.I)
ELEVEN = (2.6, 3.2)        # pal/s medidas en ElevenLabs (R68-c2 Diego 3,2 · R68-c3 2,7)
MARGEN = 0.08
SECC = re.compile(r"^## ([HR]\d+) ad(\d+)\b(.*?)$(.*?)(?=^## [HR]\d+ ad\d+\b|\Z)", re.S | re.M)


def palabras(t):
    return PAL.findall(t)


def ref_de(T, n):
    docs = sorted((tn.dl_dir(T) / "_referencias").glob("*.docx.md"))
    if not docs:
        # 13-11 (H76): réplica de refs sueltas (mp4 en `_referencias/`, sin doc madre .docx): la ref de la pieza n es
        # el `winner` del creativo n en el spec `guiones/<T>/_bloques-*.json` — la misma fuente que lee armar_bloques.
        for sp in sorted(tn.guiones_dir(T).glob("_bloques-*.json")):
            w = (json.loads(sp.read_text(encoding="utf-8")).get("creativos") or {}).get(str(n), {}).get("winner")
            if w:
                return w
        return None
    m = re.search(rf"^GUION {n} · de (\S+)", docs[0].read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


def dur_video(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def voz_ref(T, ref):
    """{'n','t0','t1','pps','dur'} de la voz de la referencia (Whisper, con caché)."""
    rd = tn.dl_dir(T) / "_referencias"
    mp4 = rd / f"{ref}.mp4"
    if not mp4.exists():
        return None
    cache = rd / "_analisis" / f"{ref}_voz.json"
    if cache.exists():
        words = json.loads(cache.read_text(encoding="utf-8"))["words"]
    else:
        from scripts.comun.gpu_lock import cargar_whisper
        r = cargar_whisper("medium", "duracion_vo").transcribe(str(mp4), language="es", word_timestamps=True,
                                                                fp16=False)
        words = [{"text": w["word"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3)}
                 for s in r["segments"] for w in s.get("words", [])]
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps({"ref": ref, "text": r["text"].strip(), "words": words}, ensure_ascii=False,
                                    indent=1), encoding="utf-8")
    words = [w for w in words if PAL.search(w["text"])]
    if len(words) < 20:
        return None
    t0, t1 = words[0]["start"], words[-1]["end"]
    n = sum(len(palabras(w["text"])) for w in words)
    return {"n": n, "t0": t0, "t1": t1, "pps": n / max(t1 - t0, 1e-6), "dur": dur_video(mp4)}


def es_aroll_con_voz_de_veo(T, n):
    """10-11 (Leandro: «pizarra faceless ES SIN VO, viene incluido en el a-roll de pizarra»): la pizarra faceless es
    a-roll — Veo genera la voz dentro de cada bloque — y NO se graba en ElevenLabs. Devuelve el motivo o None."""
    dl = tn.dl_dir(T).parent
    hit = sorted(dl.glob(f"MENTRA-*{T}*-C{n}-PIZARRA*.md"))
    if hit:
        return f"tiene doc de pizarra a-roll ({hit[0].name})"
    for d in sorted(dl.glob("MENTRA-*PRODUCCION*.md")):
        for ln in d.read_text(encoding="utf-8").splitlines():
            if re.match(rf"\|\s*\**{T} · c{n}\**\s*\|", ln) and re.search(r"PIZARRA FACELESS|a-roll de \d+ s", ln, re.I):
                return f"«{ln.split('|')[2].strip()}» en {d.name}"
    return None


def linea(T, n, texto):
    nw = len(palabras(texto))
    ref = ref_de(T, n)
    v = voz_ref(T, ref) if ref else None
    if v:
        s = nw / v["pps"]
        lo, hi = s * (1 - MARGEN), s * (1 + MARGEN)
        dur = f"{v['dur']:.0f} s" if v["dur"] else "?"
        nota = ""
        if v["pps"] > ELEVEN[1]:
            nota = (f" ⚠ La {ref} habla más rápido que ElevenLabs a velocidad normal (2,6-3,2 pal/s, o sea "
                    f"{nw / ELEVEN[1]:.0f}-{nw / ELEVEN[0]:.0f} s): si te sale largo, subí «Speed».")
        elif v["pps"] < ELEVEN[0]:
            nota = (f" ⚠ La {ref} habla más lento que ElevenLabs a velocidad normal: si te sale corto, bajá «Speed».")
        return s, (f"**Duración aprox.:** ~{s:.0f} s (entre {lo:.0f} y {hi:.0f} s) · {nw} palabras al ritmo de la "
                   f"referencia {ref} ({v['pps']:.1f} pal/s; la {ref} dura {dur} con su propio texto). "
                   f"Es la voz sola, sin endcard.{nota}")
    lo, hi = nw / ELEVEN[1], nw / ELEVEN[0]
    s = (lo + hi) / 2
    return s, (f"**Duración aprox.:** ~{s:.0f} s (entre {lo:.0f} y {hi:.0f} s) · {nw} palabras al ritmo medido de "
               f"ElevenLabs (2,6-3,2 pal/s; {'sin referencia' if not ref else f'la {ref} no tiene voz medible'}). "
               f"Es la voz sola, sin endcard.")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    doc = Path(a[0])
    escribir = "--escribir" in a
    md = doc.read_text(encoding="utf-8")
    nuevo, ultimo, hubo, malas = [], 0, False, []
    for m in SECC.finditer(md):
        T, n, cuerpo = m.group(1), int(m.group(2)), m.group(4)
        b = re.search(r"```\n(.*?)\n```", cuerpo, re.S)
        if not b:
            continue
        hubo = True
        motivo = es_aroll_con_voz_de_veo(T, n)
        if motivo:
            malas.append(f"{T} ad{n}")
            print(f"✗ {T} ad{n}: PIZARRA FACELESS = a-roll, la voz la genera Veo en cada bloque. NO va en ElevenLabs: "
                  f"sacala del doc ({motivo}).")
            continue
        s, ln = linea(T, n, b.group(1))
        print(f"{T} ad{n}: ~{s:.0f} s")
        print("   " + ln)
        if escribir:
            c2 = re.sub(r"^\*\*Duración aprox\.:\*\*.*\n", "", cuerpo, flags=re.M)
            if re.search(r"^\*\*Carpeta:\*\*.*$", c2, re.M):
                c2 = re.sub(r"^(\*\*Carpeta:\*\*.*\n)", lambda x: x.group(1) + ln + "\n", c2, count=1, flags=re.M)
            else:
                c2 = ln + "\n" + c2
            nuevo.append(md[ultimo:m.start(4)] + c2)
            ultimo = m.end(4)
    if not hubo:
        sys.exit("✗ no encontré secciones «## <T> adN — …» con un bloque ```texto```")
    if escribir:
        nuevo.append(md[ultimo:])
        doc.write_text("".join(nuevo), encoding="utf-8")
        print(f"✓ escrito en {doc}")
    return 1 if malas else 0


if __name__ == "__main__":
    sys.exit(main())
