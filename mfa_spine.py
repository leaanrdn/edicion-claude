# -*- coding: utf-8 -*-
"""MFA sobre el SPINE (av_nosubs) para TIMING FINO de subtitulos karaoke.

    python mfa_spine.py <adN> <guion.md> <N>

Por que existe: MFA por-clip (mfa_align.py) se cae a Whisper en hook/CTA porque el AUDIO del clip
trae relleno post-"Corte." que no esta en el guion. El `av_nosubs` en cambio ya viene RECORTADO por
build.py —dice exactamente el guion, sin relleno— asi que alinear el guion concatenado contra el
audio del spine da tiempos de palabra limpios y EN LA LINEA DE TIEMPO FINAL (lo que necesita el
karaoke). Complementa a `normalizar_ancla` (ese arregla el TRANSCRIPT; esto arregla el AUDIO usando
el spine ya recortado). Sale -> edit/transcript_mfa_spine.json  (words: [{word,start,end}]).
"""
import subprocess, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
CONDA = Path(r"C:\Users\user\miniforge3\Scripts\conda.exe"); ENV = "aligner"
DICT = "mentra_es"; ACOUSTIC = "spanish_mfa"
BASURA = {"", "spn", "sil", "sp", "spn_s"}

def mfa(*a): return subprocess.run([str(CONDA), "run", "-n", ENV, "mfa", *a],
                                   capture_output=True, text=True, encoding="utf-8", errors="replace")
def norm(t):
    t = re.sub(r"\bcorte\b\.?\s*$", "", t.strip(), flags=re.I)
    t = re.sub(r"[«»\"''\(\)\[\]…]", " ", t); t = re.sub(r"[.,;:!?¡¿—–-]", " ", t)
    return re.sub(r"\s+", " ", t).strip().lower()
def bloques_md(md, creativo):
    out, n = [], None
    for ln in Path(md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+) · ", ln)
        if m: n = int(m.group(1))
        m = re.match(r"^`\[([^\]]+)\]`\s*(.+)$", ln)
        if m and n == creativo:
            txt = re.sub(r"^(VO|A|B|C):\s*", "", m.group(2)); txt = re.sub(r"\s*/\s*(A|B|C|VO):\s*", " ", txt)
            out.append(txt.strip())
    return out
def leer_textgrid(p):
    txt = p.read_text(encoding="utf-8"); tiers, cur = {}, None
    for m in re.finditer(r'name = "([^"]+)"|intervals \[\d+\]:\s*xmin = ([\d.]+)\s*xmax = ([\d.]+)\s*text = "([^"]*)"', txt):
        if m.group(1): cur = m.group(1); tiers[cur] = []
        elif cur: tiers[cur].append((float(m.group(2)), float(m.group(3)), m.group(4)))
    return tiers

def main(proy, md, n):
    root = Path(proy); edit = root / "edit"
    corpus = edit / "mfa_spine_corpus"; out = edit / "mfa_spine_out"
    corpus.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)
    bl = bloques_md(md, n)
    if not bl: sys.exit(f"!! sin bloques para la seccion {n} en {md}")
    text = " ".join(norm(b) for b in bl).strip()
    (corpus / "spine.lab").write_text(text, encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-i", str(edit / "av_nosubs.mp4"), "-vn", "-ac", "1", "-ar", "16000",
                    "-c:a", "pcm_s16le", str(corpus / "spine.wav")], capture_output=True)
    r = mfa("align", "--clean", "--single_speaker", "-j", "4", str(corpus), DICT, ACOUSTIC, str(out))
    if r.returncode != 0: sys.exit("ERROR MFA:\n" + (r.stderr or r.stdout)[-2000:])
    tg = out / "spine.TextGrid"
    if not tg.exists(): sys.exit("!! no salio el TextGrid")
    tiers = leer_textgrid(tg)
    pal = next((v for k, v in tiers.items() if k.lower().startswith("word")), [])
    fon = next((v for k, v in tiers.items() if k.lower().startswith("phone")), [])
    words = [{"word": w, "start": round(a, 3), "end": round(b, 3)}
             for a, b, w in pal if w.strip() and w.strip().lower() not in BASURA]
    reales = [(a, b) for a, b, p in fon if p.strip() and p.strip().lower() not in BASURA]
    for w in words:                                      # recortar al ultimo fonema real
        dentro = [b for a, b in reales if a >= w["start"] - 0.01 and b <= w["end"] + 0.01]
        if dentro: w["end"] = round(min(w["end"], max(dentro)), 3)
    fuera = [(round(a, 3), round(b, 3)) for a, b, p in fon if p.strip().lower() in ("spn", "spn_s") and b - a > 0.15]
    (edit / "transcript_mfa_spine.json").write_text(json.dumps(
        {"language": "es", "text": " ".join(w["word"] for w in words), "words": words,
         "fuera_de_guion": fuera}, ensure_ascii=False), encoding="utf-8")
    ng = len(text.split())
    print(f"MFA spine: {len(words)}/{ng} palabras del guion alineadas -> edit/transcript_mfa_spine.json")
    print(f"  fuera de guion (spn>150ms): {len(fuera)} tramo(s)  {'OK limpio' if not fuera else fuera[:3]}")

if __name__ == "__main__":
    if len(sys.argv) != 4: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
