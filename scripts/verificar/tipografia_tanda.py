# -*- coding: utf-8 -*-
"""tipografia_tanda.py — la TIPOGRAFÍA de los textos de todas las referencias de una renovada, MEDIDA, en un comando.
Sin Claude ni Gemini: `tipografia_referencia.py` (píxeles del glifo contra las fuentes candidatas de `fonts/`).

    "/c/Program Files/Python312/python.exe" scripts/verificar/tipografia_tanda.py <Downloads/RNN> [--solo G7,G9] [--n 4]

Origen: Leandro 03-10 («las tipografías… entonces sí»): las auditorías decían «Poppins negrita» o «tipo TikTok» a ojo.
Por cada video de `<RNN>/_referencias/`:
  1. OCR crudo: el de la corrida del análisis (`_analisis/_work_sin_gemini/<ref>/ocr_denso.json` o
     `_analisis/_work/_paso-A/_ocr/<ref>.json`); si no hay, lo genera `texto_en_video.py --cache` (`.venv-voz`).
  2. PALABRAS: el vocabulario son las palabras de ≥ 5 letras SIN tilde de los textos citados «…» en las auditorías
     de la tanda (`_auditoria/*.md`; sin tilde porque la referencia a veces la omite y una tilde cambia la caja), más
     las que el OCR lee solas en una línea; se eligen hasta `--n` apariciones en líneas DISTINTAS del OCR, con
     confianza ≥ 0,95, repartidas por el video.
  3. `tipografia_referencia.py` por referencia → `_referencias/_tipografia/<ref>.json`.
Salida: `_referencias/_TIPOGRAFIA.md` (por referencia: color, contraste, contorno/sombra por palabra y las 3 fuentes
que más se parecen en promedio) + una línea por referencia en stdout.
⚠ Mide la forma contra las fuentes QUE HAY en `fonts/`: si la de la referencia no está, gana la más parecida (el
puntaje lo dice: IoU < 0,6 = ninguna se parece de verdad).
"""
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EC = Path(__file__).resolve().parents[2]
PY_SIS = r"C:\Program Files\Python312\python.exe"
PY_VOZ = str(EC / ".venv-voz" / "Scripts" / "python.exe")


def norm(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn" and c.isalnum())


def ocr_de(R, ref, video):
    for p in (R / "_analisis" / "_work_sin_gemini" / ref / "ocr_denso.json", R / "_analisis" / "_work" / "_paso-A" / "_ocr" / f"{ref}.json"):
        if p.exists():
            try:
                if "lineas" in json.loads(p.read_text(encoding="utf-8")):
                    return p
            except Exception:  # noqa: BLE001
                pass
    p = R / "_tipografia" / f"{ref}.ocr.json"
    if not p.exists():
        subprocess.run([PY_VOZ, str(EC / "scripts/verificar/texto_en_video.py"), str(video), "--cache", str(p),
                        "--out", str(p.with_suffix(".res.json"))], capture_output=True, text=True,
                       env={**__import__("os").environ, "PYTHONUTF8": "1"})
    return p if p.exists() else None


def vocabulario(R):
    """Las citas «…» de las auditorías de la tanda, tal como las transcribió el auditor (con o sin tilde, como se ven)."""
    citas = []
    for md in (R / "_auditoria").glob("*.md"):
        citas += [c for c in re.findall(r"«([^»]+)»", md.read_text(encoding="utf-8")) if len(c.split()) >= 1]
    return citas


def linea_con_espacios(s, citas):
    """El texto CON ESPACIOS de una línea del OCR (que llega pegada: «SisufresdeTinnitus»): la sub-secuencia de palabras
    de alguna cita cuya concatenación normalizada es la línea. Medir la LÍNEA entera evita recortar la palabra por
    proporción dentro de la caja (03-10: con el recorte la forma no se parecía a ninguna fuente)."""
    for c in citas:
        ws = re.findall(r"[^\s.…,;:!?¡¿\"“”]+", c)
        for i in range(len(ws)):
            acc = ""
            for j in range(i, len(ws)):
                acc += norm(ws[j])
                if acc == s:
                    return " ".join(ws[i:j + 1])
                if not s.startswith(acc):
                    break
    return None


def elegir(lineas, citas, n):
    """hasta n (t, texto de la línea con espacios) en líneas distintas, repartidas en el tiempo."""
    cand, vistas = [], set()
    for l in sorted(lineas, key=lambda l: l["t"]):
        if l.get("sc", 0) < 0.95:
            continue
        s = norm(l["txt"])
        if s in vistas or len(s) < 5:
            continue
        txt = linea_con_espacios(s, citas)
        if txt:
            cand.append((l["t"], txt, s))
            vistas.add(s)
    if len(cand) <= n:
        return [(t, w) for t, w, _ in cand]
    paso = len(cand) / n
    return [(cand[int(i * paso)][0], cand[int(i * paso)][1]) for i in range(n)]


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return 2
    R = Path(a[0]) / "_referencias"
    solo = set(a[a.index("--solo") + 1].split(",")) if "--solo" in a else None
    n = int(a[a.index("--n") + 1]) if "--n" in a else 4
    out_dir = R / "_tipografia"
    out_dir.mkdir(exist_ok=True)
    voc = vocabulario(R)
    filas = [f"# Tipografía de las referencias de {Path(a[0]).name} (MEDIDA: `tipografia_tanda.py`, sin Claude ni Gemini)\n",
             "> Por palabra: color · contraste · anillo oscuro 1-6 px (contorno) · sombra corrida (px). Fuentes: las 3 de mayor "
             "puntaje promedio (IoU de la forma; < 0,6 = ninguna de `fonts/` se parece de verdad).\n"]
    for v in sorted(R.glob("*.mp4"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0)):
        ref = v.stem
        if solo and ref not in solo:
            continue
        o = ocr_de(R, ref, v)
        if not o:
            print(f"{ref}: sin OCR")
            filas.append(f"## {ref}\n- sin OCR\n")
            continue
        pal = elegir(json.loads(o.read_text(encoding="utf-8"))["lineas"], voc, n)
        if not pal:
            print(f"{ref}: sin palabras medibles (sin texto en pantalla, o ninguna línea del vocabulario)")
            filas.append(f"## {ref}\n- sin palabras medibles\n")
            continue
        js = out_dir / f"{ref}.json"
        cmd = [PY_SIS, str(EC / "scripts/verificar/tipografia_referencia.py"), str(v), "--ocr", str(o), "--out", str(js)]
        for t, w in pal:
            cmd += ["--palabra", f"{t:.2f}:{w}"]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env={**__import__("os").environ, "PYTHONUTF8": "1"})
        if not js.exists():
            print(f"{ref}: falló ({(r.stderr or r.stdout)[-160:].strip()})")
            filas.append(f"## {ref}\n- falló la medición\n")
            continue
        d = json.loads(js.read_text(encoding="utf-8"))
        top = d.get("total", [])[:3]
        filas.append(f"## {ref}\n")
        for p in d.get("palabras", []):
            mejor = (p.get("ranking") or [{}])[0]
            filas.append(f"- «{p['texto']}» {p['t']:.2f} s · {p.get('color')} {'claro' if p.get('positivo') else 'OSCURO'} · "
                         f"contraste {p.get('contraste')}:1 · tinta {p.get('alto_tinta_px')} px alto · anillo {p.get('oscurece_anillo_1a6px')} · "
                         f"sombra corrida {p.get('sombra_corrida_px')} · mejor: {mejor.get('fuente')} (IoU {mejor.get('iou')})")
        filas.append("- **fuente (promedio):** " + " · ".join(f"{x['fuente']} {x['promedio']}" for x in top) + "\n")
        print(f"{ref}: {len(d.get('palabras', []))}/{len(pal)} palabras · " + " · ".join(f"{x['fuente']} {x['promedio']}" for x in top))
    (R / "_TIPOGRAFIA.md").write_text("\n".join(filas) + "\n", encoding="utf-8")
    print(f"-> {R / '_TIPOGRAFIA.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
