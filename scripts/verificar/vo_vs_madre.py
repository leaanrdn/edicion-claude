# -*- coding: utf-8 -*-
"""¿El texto de cada «EL VO — una sola lectura» del doc de producción es el guión del DOC MADRE, entero?

    python scripts/verificar/vo_vs_madre.py <doc_produccion.md> [--tanda R68 ...]

Por cada sección `## R<NN> · c<N> · …` que trae un bloque «EL VO», busca `GUION <N>` en el doc madre de
su tanda (`Downloads/<H<NN>|R<NN>>/_referencias/*.docx.md`), junta las citas «"…"» de sus tramos `[a-bs · ETQ]`
y compara palabra por palabra (sin mayúsculas ni puntuación). Imprime lo que FALTA y lo que SOBRA.
Además da la duración de lectura estimada (2,6-3,2 palabras/s, medido: R68-c2 ElevenLabs Diego 3,2; R68-c3 2,7)
para comparar con el audio que llegue.
Sale 1 si algún VO no coincide.

Nació el 03-10 (Leandro: «EL VO DEBE VENIR DEL GUIÓN DEL DOC MADRE»): la VO de R68-c3 llegó cortada en
«…la mala circulación al oído.» y no había un control que dijera, texto contra texto, qué tiene que decir.
"""
import difflib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import tanda_nombre as tn  # noqa: E402  (16-10: H<NN> y R<NN>)
PAL = re.compile(r"[a-záéíóúüñ0-9]+", re.I)


def palabras(t):
    return [w.lower() for w in PAL.findall(t)]


def guiones_madre(tanda):
    """{n: texto} de `GUION n` del doc madre de la tanda."""
    docs = sorted((tn.dl_dir(tanda) / "_referencias").glob("*.docx.md"))
    if not docs:
        return {}
    md = docs[0].read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^GUION (\d+)\b.*?$(.*?)(?=^GUION \d+\b|\Z)", md, re.S | re.M):
        citas = re.findall(r"^\[[^\]]*\]\s*[\"“](.*?)[\"”]\s*$", m.group(2), re.M)
        out[int(m.group(1))] = " ".join(citas)
    return out


def vos_del_doc(doc):
    """[(tanda, n, titulo, texto_vo)] de cada sección con bloque «EL VO»."""
    md = Path(doc).read_text(encoding="utf-8")
    out = []
    for m in re.finditer(r"^## ([RH]\d+) · c(\d+) · (.*?)$(.*?)(?=^## [RH]\d+ · c\d+ ·|\Z)", md, re.S | re.M):
        vo = re.search(r"^###[^\n]*EL VO[^\n]*\n+```\n(.*?)\n```", m.group(4), re.S | re.M)
        if vo:
            out.append((m.group(1), int(m.group(2)), m.group(3).strip(), vo.group(1)))
    return out


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return 2
    malos = 0
    madres = {}
    for tanda, n, tit, vo in vos_del_doc(a[0]):
        if tanda not in madres:
            madres[tanda] = guiones_madre(tanda)
        madre = madres[tanda].get(n)
        if madre is None:
            print(f"{tanda} c{n}: ⚠ no encontré `GUION {n}` en el doc madre de {tanda}")
            malos += 1
            continue
        A, B = palabras(madre), palabras(vo)
        falta, sobra = [], []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=A, b=B, autojunk=False).get_opcodes():
            if op in ("delete", "replace"):
                falta.append(" ".join(A[i1:i2]))
            if op in ("insert", "replace"):
                sobra.append(" ".join(B[j1:j2]))
        estado = "OK" if not falta and not sobra else "NO COINCIDE"
        print(f"{tanda} c{n} · {tit[:60]} — {estado} · madre {len(A)} palabras · VO {len(B)} · "
              f"lectura ≈ {len(A) / 3.2:.0f}-{len(A) / 2.6:.0f} s · termina «…{' '.join(A[-4:])}»")
        for x in falta:
            print(f"   FALTA en el VO: «{x}»")
        for x in sobra:
            print(f"   SOBRA en el VO: «{x}»")
        malos += estado != "OK"
    print("\n" + ("OK — cada VO es el guión del doc madre, entero" if not malos else f"{malos} VO(s) no coinciden con el doc madre"))
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
