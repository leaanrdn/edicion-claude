# -*- coding: utf-8 -*-
"""qa_subs_vs_guion_founder.py — diff palabra por palabra del GUIÓN (`guion-hooks.md`) contra lo
que va a quedar quemado en el cartel de cada pieza FOUNDER ALEJO.

Nació 2026-09-25 (Leandro: *«corregís las transcripciones antes de poner los subtítulos, ¿no?»*):
en la ruta de la casa eso lo garantizan `anclar_bloques.py` + `qa_subs_guion.py`, pero FOUNDER no
tiene guión .md de los hooks así que nada comparaba — así pasó «sacarme entra» en vez de «sacar
Mentra» en lejo7 (y errores parecidos en lejo2/3/4/5/6). Este script es el equivalente para
FOUNDER: lee `guion-hooks.md` (una sección `## lejoN` por hook + `## Cuerpo + CTA`) y la compara
contra el `timeline.json` que realmente va a `subs.py` (el de `adhN/pip/` para los hooks —ya
escalado por la cadencia—, el de `ad1/edit/` para el cuerpo+CTA), aplicando el `fix` dict del job
igual que hace `subs.py`. Sale con código 1 si queda alguna diferencia real.

    python scripts/verificar/qa_subs_vs_guion_founder.py <FOUNDER/ALEJO-EDIT>
"""
import json
import re
import sys
import difflib
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
MD = ROOT / "guion-hooks.md"


def norm(w):
    return re.sub(r"[^\wáéíóúñ]", "", w.lower())


def secciones(md_text):
    out = {}
    cur = None
    buf = []
    for line in md_text.splitlines():
        m = re.match(r"^##\s+(.+)$", line)
        if m:
            if cur:
                out[cur] = " ".join(buf).strip()
            cur = m.group(1).strip()
            buf = []
        elif cur and line.strip() and not line.startswith("#"):
            buf.append(line.strip())
    if cur:
        out[cur] = " ".join(buf).strip()
    return out


def diff_piece(nombre, guion_text, timeline_path, job_path):
    if not timeline_path.exists():
        print(f"  ~ {nombre}: falta {timeline_path}, salteado")
        return True
    tl = json.load(open(timeline_path, encoding="utf-8"))
    fix = {}
    if job_path and job_path.exists():
        job = json.load(open(job_path, encoding="utf-8"))
        fix = job.get("takes", [{}])[0].get("fix", job.get("fix", {})) or {}
    tl_words = [w["text"] for w in tl["words"]]
    tl_fixed = [fix.get(t.lower(), t) for t in tl_words]
    g_words = re.findall(r"[\wáéíóúñÁÉÍÓÚÑ]+", guion_text)
    gn, tn = [norm(w) for w in g_words], [norm(w) for w in tl_fixed]
    sm = difflib.SequenceMatcher(None, gn, tn)
    ops = [op for op in sm.get_opcodes() if op[0] != "equal"]
    if not ops:
        print(f"  OK  {nombre}")
        return True
    print(f"  ROJO  {nombre}:")
    for tag, i1, i2, j1, j2 in ops:
        print(f"        {tag}: guion={g_words[i1:i2]!r}  quemado={tl_words[j1:j2]!r}")
    return False


def main():
    if not MD.exists():
        sys.exit(f"falta {MD}")
    secs = secciones(MD.read_text(encoding="utf-8"))
    ok = True
    for i in range(1, 8):
        key = f"lejo{i}"
        if key not in secs:
            continue
        tl_path = ROOT / f"adh{i}" / "pip" / "timeline.json"
        job_path = ROOT / f"adh{i}" / "edit" / "job.json"
        ok &= diff_piece(key, secs[key], tl_path, job_path)
    cta_key = [k for k in secs if k.lower().startswith("cuerpo")]
    if cta_key:
        tl_path = ROOT / "ad1" / "edit" / "timeline.json"
        job_path = ROOT / "ad1" / "edit" / "job.json"
        ok &= diff_piece("cuerpo+CTA", secs[cta_key[0]], tl_path, job_path)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
