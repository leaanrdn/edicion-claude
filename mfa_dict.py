# -*- coding: utf-8 -*-
"""Arma el diccionario de pronunciación del estudio: el de español latinoamericano de MFA
+ todas las palabras nuestras que le faltan (marca, activos, voseo, rioplatense).

Sin esto MFA marca esas palabras como `spn` (out-of-vocabulary) y NO las alinea — en R32-c6
se caían «pitido», «ginkgo», «esperándome» y «jubilé», que son el centro del copy.

Uso:
  python mfa_dict.py oov  <md1.md> [md2.md ...]   # qué palabras faltan
  python mfa_dict.py armar <md1.md> [md2.md ...]  # genera mentra_es.dict con G2P
"""
import re, subprocess, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")

CONDA = Path(r"C:\Users\user\miniforge3\Scripts\conda.exe")
ENV = "aligner"
MFAROOT = Path.home() / "Documents" / "MFA" / "pretrained_models"
BASE = MFAROOT / "dictionary" / "spanish_latin_america_mfa.dict"
G2P = "spanish_latin_america_mfa"
SALIDA = MFAROOT / "dictionary" / "mentra_es.dict"

# pronunciaciones a mano: lo que el G2P no puede saber (marca, extranjerismos)
# fonemas del set MFA español. «Ginkgo» se dice /'xiŋ ko/ en rioplatense, no /gink go/.
MANUAL = {
    "ginkgo":    "x i ŋ k o",
    "mentra":    "m e̞ n t̪ ɾ a",
    "labs":      "l a p s",
    "mentralabs": "m e̞ n t̪ ɾ a l a p s",
    "biloba":    "b i l o β a",
    "l-teanina": "e̞ l e̞ t̪ e̞ a n i n a",
    "teanina":   "t̪ e̞ a n i n a",
    "hesperidina": "e̞ s p e̞ ɾ i ð i n a",
}

def palabras_de(md):
    txt = Path(md).read_text(encoding="utf-8")
    out = set()
    for ln in txt.splitlines():
        m = re.match(r"^`\[([^\]]+)\]`\s*(.+)$", ln)
        if not m:
            continue
        t = m.group(2)
        t = re.sub(r"^(VO|A|B|C):\s*", "", t)
        t = re.sub(r"\s*/\s*(A|B|C|VO):\s*", " ", t)
        t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
        t = re.sub(r"[«»\"''\(\)\[\].,;:!?¡¿—–……]", " ", t)
        for w in t.lower().split():
            w = w.strip("-")
            if w and not w.isdigit():
                out.add(w)
    return out

def dicc_actual():
    return {ln.split("\t")[0].lower() for ln in BASE.read_text(encoding="utf-8").splitlines() if ln.strip()}

def oov(mds):
    tengo = dicc_actual()
    todas = set()
    for md in mds:
        todas |= palabras_de(md)
    falta = sorted(w for w in todas if w not in tengo)
    print(f"palabras del corpus: {len(todas)}  ·  ya en el diccionario: {len(todas)-len(falta)}  ·  FALTAN: {len(falta)}")
    for w in falta:
        marca = "  (manual)" if w in MANUAL else ""
        print(f"  {w}{marca}")
    return falta

def sin_tilde(w):
    """el modelo G2P de MFA fue entrenado sobre texto SIN tildes y descarta en silencio toda
    palabra que las traiga (se perdían «acordás», «fonoaudióloga», «finísimos»...). En español
    la tilde no cambia los fonemas, solo el acento prosódico —que MFA no usa para alinear—,
    así que se consulta sin tilde y se registra la entrada con la forma real."""
    return "".join(c for c in unicodedata.normalize("NFD", w)
                   if unicodedata.category(c) != "Mn" or c == "̃")   # la ñ se conserva

def armar(mds):
    falta = oov(mds)
    auto = [w for w in falta if w not in MANUAL]
    # consulta (sin tilde) -> lista de formas reales que comparten esa pronunciación
    mapa = {}
    for w in auto:
        mapa.setdefault(sin_tilde(w), []).append(w)
    tmp = Path("_oov.txt")
    tmp.write_text("\n".join(sorted(mapa)) + "\n", encoding="utf-8", newline="\n")
    gen = Path("_oov.dict")
    print(f"\ncorriendo G2P sobre {len(mapa)} formas ({len(auto)} palabras)...")
    r = subprocess.run([str(CONDA), "run", "-n", ENV, "mfa", "g2p", str(tmp), G2P, str(gen), "--clean"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print("ERROR g2p:", r.stderr[-1500:]); return
    lineas = BASE.read_text(encoding="utf-8").splitlines()
    # el formato de MFA lleva 4 columnas de probabilidad entre la palabra y los fonemas
    for w, fon in MANUAL.items():
        lineas.append(f"{w}\t0.99\t0.5\t1.0\t1.0\t{fon}")
    n = 0
    for ln in gen.read_text(encoding="utf-8").splitlines():
        p = ln.split("\t")
        if len(p) < 2:
            continue
        for real in mapa.get(p[0], [p[0]]):
            lineas.append(f"{real}\t0.99\t0.5\t1.0\t1.0\t{p[-1]}"); n += 1
    SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8", newline="\n")
    faltaron = [w for w in auto if not any(sin_tilde(w) == k for k in mapa)]
    tmp.unlink(missing_ok=True); gen.unlink(missing_ok=True)
    print(f"\n{SALIDA.name}: {len(lineas)} entradas ({n} por G2P + {len(MANUAL)} a mano)")
    if len(n_falt := [w for w in auto if w not in {l.split(chr(9))[0] for l in lineas[-n-len(MANUAL):]}]):
        print(f"  sin pronunciación: {len(n_falt)} -> {', '.join(n_falt[:12])}")

if __name__ == "__main__":
    cmd, mds = sys.argv[1], sys.argv[2:]
    (oov if cmd == "oov" else armar)(mds)
