# -*- coding: utf-8 -*-
"""MFA para el estudio: alinea un clip contra el TEXTO CONOCIDO del guión y devuelve
word/phone timestamps en el mismo formato que `edit/transcripts/<stem>.json`.

A diferencia de Whisper, MFA no transcribe: recibe el texto exacto y solo calcula el CUÁNDO.
No puede errar la palabra — «Ginkgo», «Mentra Labs», «Hesperidina» y el voseo salen bien por
construcción, y el timestamp cae en la palabra correcta.

Uso:
  python mfa_align.py todo     <proyecto> <tanda.md> <N>   # las 4 etapas de una
  python mfa_align.py preparar <proyecto> <tanda.md> <N>   # corpus (wav + .lab desde el guión)
  python mfa_align.py alinear  <proyecto>                  # corre MFA -> TextGrid
  python mfa_align.py importar <proyecto>                  # TextGrid -> edit/transcripts_mfa/
  python mfa_align.py integrar <proyecto>                  # pisa transcripts/ (backup automático)
  python mfa_align.py revertir <proyecto>                  # vuelve a los de Whisper
"""
import json, re, shutil, subprocess, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")

CONDA = Path(r"C:\Users\user\miniforge3\Scripts\conda.exe")
ENV = "aligner"
DICT = "mentra_es"   # base MFA + las palabras del estudio (ver mfa_dict.py)
ACOUSTIC = "spanish_mfa"

def mfa(*args, **kw):
    return subprocess.run([str(CONDA), "run", "-n", ENV, "mfa", *args],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)

def norm(t):
    """lo que se le da a MFA: sin puntuación, minúsculas, sin el ancla."""
    t = re.sub(r"\bcorte\b\.?\s*$", "", t.strip(), flags=re.I)
    t = re.sub(r"[«»\"''\(\)\[\]……]", " ", t)
    t = re.sub(r"[.,;:!?¡¿—–-]", " ", t)
    return re.sub(r"\s+", " ", t).strip().lower()

def bloques_md(md, creativo):
    """los bloques del creativo N tal como están en el guión (fuente de verdad del texto)."""
    out, n = [], None
    for ln in Path(md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+) · ", ln)
        if m:
            n = int(m.group(1))
        m = re.match(r"^`\[([^\]]+)\]`\s*(.+)$", ln)
        if m and n == creativo:
            txt = m.group(2)
            txt = re.sub(r"^(VO|A|B|C):\s*", "", txt)          # marcadores de hablante
            txt = re.sub(r"\s*/\s*(A|B|C|VO):\s*", " ", txt)
            out.append((m.group(1), txt.strip()))
    return out

# ---------------------------------------------------------------- preparar
def preparar(proy, md, creativo):
    root = Path(proy); corpus = root / "edit" / "mfa_corpus"
    corpus.mkdir(parents=True, exist_ok=True)
    job = json.loads((root / "edit" / "job.json").read_text(encoding="utf-8"))
    bl = bloques_md(md, creativo)
    if len(bl) != len(job["takes"]):
        print(f"  OJO: {len(bl)} bloques en el guión vs {len(job['takes'])} takes en el job")
    n = 0
    for i, t in enumerate(job["takes"]):
        if i >= len(bl):
            break
        clip = next((p for p in root.glob("*.mp4") if t["m"].lower().replace(".mp4", "") in p.name.lower()), None)
        if clip is None:
            print(f"  sin clip: {t['m']}"); continue
        stem = clip.stem
        wav = corpus / f"{stem}.wav"
        subprocess.run(["ffmpeg", "-y", "-i", str(clip), "-vn", "-ac", "1", "-ar", "16000",
                        "-c:a", "pcm_s16le", str(wav)], capture_output=True)
        (corpus / f"{stem}.lab").write_text(norm(bl[i][1]), encoding="utf-8")
        n += 1
    print(f"corpus listo: {n} pares wav+lab en {corpus}")

# ---------------------------------------------------------------- alinear
def alinear(proy):
    root = Path(proy); corpus = root / "edit" / "mfa_corpus"; out = root / "edit" / "mfa_out"
    out.mkdir(parents=True, exist_ok=True)
    r = mfa("align", "--clean", "--single_speaker", "-j", "4",
            str(corpus), DICT, ACOUSTIC, str(out))
    print(r.stdout[-2500:] if r.stdout else "")
    if r.returncode != 0:
        print("ERROR:", r.stderr[-2500:]); return False
    tg = list(out.glob("*.TextGrid"))
    print(f"alineados: {len(tg)} TextGrid en {out}")
    return True

# ---------------------------------------------------------------- importar
def leer_textgrid(p):
    """parser mínimo de TextGrid (formato largo de MFA): devuelve {tier: [(ini,fin,texto)]}."""
    txt = p.read_text(encoding="utf-8")
    tiers, cur = {}, None
    for m in re.finditer(r'name = "([^"]+)"|intervals \[\d+\]:\s*xmin = ([\d.]+)\s*xmax = ([\d.]+)\s*text = "([^"]*)"', txt):
        if m.group(1):
            cur = m.group(1); tiers[cur] = []
        elif cur:
            tiers[cur].append((float(m.group(2)), float(m.group(3)), m.group(4)))
    return tiers

# tokens que MFA emite cuando el audio NO corresponde al texto dado:
#   spn = spoken noise (alguien habla algo que no está en el guión — típico: el motor siguió
#         hablando, un ad-lib, el «Corte» si no se lo pasamos), sil/sp = silencio.
# NO son habla del guión: si se cuentan como palabra, el corte se va cientos de ms de más.
BASURA = {"spn", "sil", "sp", "", "<eps>", "spn_S"}

def importar(proy):
    root = Path(proy); out = root / "edit" / "mfa_out"
    dst = root / "edit" / "transcripts_mfa"; dst.mkdir(parents=True, exist_ok=True)
    n = 0
    for tg in sorted(out.glob("*.TextGrid")):
        tiers = leer_textgrid(tg)
        pal = next((v for k, v in tiers.items() if k.lower().startswith("word")), [])
        fon = next((v for k, v in tiers.items() if k.lower().startswith("phone")), [])
        words = [{"type": "word", "text": w, "start": round(a, 3), "end": round(b, 3), "speaker_id": None}
                 for a, b, w in pal if w.strip() and w.strip().lower() not in BASURA]
        if not words:
            continue
        # OJO: en el tier de PALABRAS, MFA hace que la última palabra ABSORBA el spn que viene
        # detrás (en R32-c6 «esperándome» llegaba hasta 7,43 cuando el habla real terminaba en
        # 5,99). El límite bueno está en el tier de FONEMAS: se recorta cada palabra al final
        # del último fonema REAL que cae adentro.
        reales = [(a, b) for a, b, p in fon if p.strip() and p.strip().lower() not in BASURA]
        for w in words:
            dentro = [b for a, b in reales if a >= w["start"] - 0.01 and b <= w["end"] + 0.01]
            if dentro:
                w["end"] = round(min(w["end"], max(dentro)), 3)
        # tramos de audio hablado que NO son del guión: se reportan aparte, son la señal de que
        # el motor improvisó o de que hay que revisar ese clip.
        ruido = [{"start": round(a, 3), "end": round(b, 3)}
                 for a, b, p in fon if p.strip().lower() in ("spn", "spn_s") and b - a > 0.15]
        (dst / f"{tg.stem}.json").write_text(json.dumps(
            {"language": "es", "text": " ".join(w["text"] for w in words), "words": words,
             "fuera_de_guion": ruido,
             "phones": [{"text": p, "start": round(a, 3), "end": round(b, 3)}
                        for a, b, p in fon if p.strip() and p.strip().lower() not in BASURA]},
            ensure_ascii=False, indent=1), encoding="utf-8")
        n += 1
        if ruido:
            tot = sum(r["end"] - r["start"] for r in ruido)
            print(f"  ! {tg.stem[:44]:44} {tot:.2f}s FUERA DE GUION en {len(ruido)} tramo(s)")
    print(f"importados: {n} transcripts en {dst}")

# ---------------------------------------------------------------- integrar / revertir
sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from comun.ancla import es_ancla  # noqa: E402  (12-11: UNA regla del ancla; «…se queda corta» al final no es ancla)

def integrar(proy, tol=0.25):
    """Pisa edit/transcripts/ con los de MFA, dejando SIEMPRE backup en transcripts_whisper/.
    El motor (build.py / subs.py) no se toca: lee la misma ruta y no le importa quién la escribió.

    Dos salvaguardas, clip por clip:
      · si MFA reportó audio FUERA DE GUION (el motor improvisó), ese clip queda con Whisper —
        MFA desalinea a partir de donde el audio deja de coincidir con el texto;
      · el ANCLA `Corte` se copia del transcript de Whisper. A MFA no se la pasamos (si el motor
        no la dijo, forzarla desalinearía el final), así que Whisper sigue siendo quien la detecta.
    """
    root = Path(proy); tr = root / "edit" / "transcripts"
    mfa_dir = root / "edit" / "transcripts_mfa"; bak = root / "edit" / "transcripts_whisper"
    if not mfa_dir.exists():
        print("no hay transcripts_mfa: correr preparar/alinear/importar primero"); return
    bak.mkdir(parents=True, exist_ok=True)
    usados = {"mfa": 0, "whisper": 0}
    for f in sorted(mfa_dir.glob("*.json")):
        orig = tr / f.name
        if not orig.exists():
            continue
        if not (bak / f.name).exists():                       # backup una sola vez
            shutil.copy(orig, bak / f.name)
        W = json.loads((bak / f.name).read_text(encoding="utf-8"))
        M = json.loads(f.read_text(encoding="utf-8"))
        fuera = sum(r["end"] - r["start"] for r in M.get("fuera_de_guion", []))
        if fuera > tol:
            usados["whisper"] += 1
            print(f"  {f.stem[:46]:46} WHISPER  ({fuera:.2f}s fuera de guión)")
            continue
        # el ancla viene de Whisper, que la detecta de forma tolerante
        wl = [w for w in W["words"] if w.get("text", "").strip()]
        if wl and es_ancla(wl, len(wl) - 1):
            M["words"] = M["words"] + [wl[-1]]
            M["text"] = M["text"] + " " + wl[-1]["text"]
        orig.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
        usados["mfa"] += 1
    print(f"\nintegrado: {usados['mfa']} clips con MFA · {usados['whisper']} quedaron con Whisper")
    print(f"backup en {bak}   (revertir: python mfa_align.py revertir \"{proy}\")")

def revertir(proy):
    root = Path(proy); tr = root / "edit" / "transcripts"; bak = root / "edit" / "transcripts_whisper"
    if not bak.exists():
        print("no hay backup que restaurar"); return
    n = 0
    for f in sorted(bak.glob("*.json")):
        shutil.copy(f, tr / f.name); n += 1
    print(f"revertidos {n} transcripts a Whisper desde {bak}")

# ---------------------------------------------------------------- todo junto
def todo(proy, md, creativo):
    preparar(proy, md, creativo)
    if alinear(proy):
        importar(proy)
        integrar(proy)

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preparar":
        preparar(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    elif cmd == "alinear":
        alinear(sys.argv[2])
    elif cmd == "importar":
        importar(sys.argv[2])
    elif cmd == "integrar":
        integrar(sys.argv[2])
    elif cmd == "revertir":
        revertir(sys.argv[2])
    elif cmd == "todo":
        todo(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    else:
        print(__doc__)
