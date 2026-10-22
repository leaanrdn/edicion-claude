# -*- coding: utf-8 -*-
"""Cada PROMPT de imagen con una persona, al lado del PLANO de la referencia que replica — y qué le falta.

    python scripts/verificar/prompts_vs_planos.py R68 [--todos] [--solo c1]

Leandro, 2026-10-01: del análisis de la referencia tienen que llegar a CADA prompt la mirada, la postura
(sentado / de pie), frente a qué (escritorio, mesa), la orientación (diagonal = sólo «persona no mira a
cámara»), el ÁNIMO y el TONO de la imagen (R68 «c1-PASTILLAS-COCINA» salió sin nada de eso). Esto arma la
hoja de trabajo en TEXTO para no leer el `_PREFLIGHT.md` entero ni adivinar el plano:

  · toma los prompts de `guiones/RNN/_raw/broll-planos.json` y de `guiones/RNN/_raw/c*-planos.md`
    (lo que después vuelca `spec_desde_md.py` al spec);
  · ubica el plano por el TIEMPO que cita la nota («en la ref va en 14,7-19,1 s» / «ref 1,9-4,7 s») sobre
    `Downloads/RNN/_referencias/_preflight/<ref>.planos.txt` — por tiempo y no por número: al re-correr el
    preflight Gemini re-parte los planos y la numeración cambia;
  · imprime prompt + plano (mira · orientación · postura · frente a · ánimo · tono) + «FALTA: …».

Por default sólo los que tienen algo que agregar; `--todos` imprime todos los que tienen persona.
No corrige nada: los prompts se editan en el `_raw/` y se regenera (`spec_desde_md.py` → `armar_bloques.py`).
Los renders 3D / pixar / placas no entran (no son la toma de una persona). ⚠ Los regex de FALTA son un
aviso para mirar, no un gate: el gate es `qa_prompts_imagen.py`.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]

PERSONA = r"\b(mujer|hombre|se[ñn]ora?|m[eé]dic[oa]|doctora?|otorrino\w*|enfermer[ao]|paciente|abuel[ao]|pareja|obrero)\b"
NO_TOMA = r"^\s*(render 3d|3d render|escaneo 3d|ilustraci[oó]n 2d|ilustraci[oó]n 3d|3d pixar|3d digital|3d m[eé]dic|placa|cartel|captura)"
SOLO_MANOS = r"(close-up|primer plano)( centrado)? de (una|unas|la|las|dos|los) (manos?|oreja|ojos)\b"
FALTAS = [
    ("postura", r"dormid|sentad|de pie|parad[ao]|acostad|recostad|agachad|caminando|arrodillad|apoyad|durmiendo|duerme"),
    ("mirada",  r"mira a c[áa]mara|mira al espejo|no mira|de espaldas|ojos cerrados|durmiendo|duerme|mirando"),
    ("ánimo",   r"amable|perdid[oa]|confiad|estresad|seren[oa]|desesperad|agobiad|sufrimiento|solemne|decidid|segur[oa]\b|cansad|agotad|resignad|frustrad|abatid|preocupad|angustiad|fastidi|molest|irritad|tens[ao]|triste|"
                r"dolorid|aturdid|pensativ|concentrad|seri[ao]s?\b|aliviad|tranquil|relajad|content|feliz|alegr|sonr[ií]|"
                r"sorprend|asustad|nervios|esc[eé]ptic|atent[ao]|ceño|gesto de|expresi[oó]n|cara de|con (alivio|calma|dolor)|pl[aá]cid"),
    ("tono",    r"\bluz\b|c[áa]lid|fr[ií][oa]|tenue|apagad|luminos|blanco y negro|escala de gris|foto retro|sepia|contraluz"),
]


def planos_de(txt):
    """[(n, desde, hasta, linea, extra)] de un `<ref>.planos.txt`."""
    out, ls = [], txt.splitlines()
    for i, l in enumerate(ls):
        m = re.match(r"\s*(\d+)\.\s+([\d.]+)-\s*([\d.]+)\s+(.*)$", l)
        if m:
            extra = ls[i + 1].strip() if i + 1 < len(ls) and ls[i + 1].startswith("        ") and not ls[i + 1].strip().startswith("suena:") else ""
            out.append((int(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4).strip(), extra))
    return out


def plano_en(planos, d0, d1):
    """El plano que más se solapa con [d0, d1]."""
    mejor = max(planos, key=lambda p: min(p[2], d1) - max(p[1], d0), default=None)
    return mejor if mejor and min(mejor[2], d1) - max(mejor[1], d0) > 0 else None


def tiempo(s):
    m = re.search(r"(\d+[,.]\d+)\s*-\s*(\d+[,.]\d+)\s*s", s)
    return (float(m.group(1).replace(",", ".")), float(m.group(2).replace(",", "."))) if m else None


def entradas(raw):
    """(id, pieza, ref, (d0, d1), prompt) de todo lo que hay en `_raw/`."""
    bj = raw / "broll-planos.json"
    if bj.exists():
        for b in json.loads(bj.read_text(encoding="utf-8")):
            nota = b.get("nota", "")
            ref = re.search(r"\b(jj\d+|f\d+)\b", nota)
            yield b["id"], b["id"].split("-")[0], ref.group(1) if ref else None, tiempo(nota), b.get("nanobanana", "")
    for md in sorted(raw.glob("c*-planos.md")):
        txt = md.read_text(encoding="utf-8")
        ref = re.search(r"\b(jj\d+|f\d+)\b", txt[:600])
        pieza = md.stem.split("-")[0]
        for m in re.finditer(r"^### ▸ Clip \*\*([^*]+)\*\*([^\n]*)\n(.*?)(?=^### |\Z)", txt, re.M | re.S):
            p = re.search(r"`Nanobanana Pro:`\s*`([^`]+)`", m.group(3))
            if p:
                yield f"{pieza}-{m.group(1).strip()}", pieza, ref.group(1) if ref else None, tiempo(m.group(2)), p.group(1)


def main():
    a = sys.argv[1:]
    todos = "--todos" in a
    solo = a[a.index("--solo") + 1] if "--solo" in a else None
    tanda = next((x for x in a if re.fullmatch(r"R\d{2}", x, re.I)), None)
    if not tanda:
        sys.exit(__doc__)
    tanda = tanda.upper()
    raw = RAIZ / "guiones" / tanda / "_raw"
    pre = RAIZ.parent / tanda / "_referencias" / "_preflight"
    cache, n_pers, n_falta, sin_plano = {}, 0, 0, []
    for ide, pieza, ref, t, prompt in entradas(raw):
        if solo and pieza != solo:
            continue
        if re.match(NO_TOMA, prompt, re.I) or not re.search(PERSONA, prompt, re.I) or re.search(SOLO_MANOS, prompt, re.I):
            continue
        n_pers += 1
        falta = [n for n, rx in FALTAS if not re.search(rx, prompt, re.I)]
        if ref and ref not in cache:
            f = pre / f"{ref}.planos.txt"
            cache[ref] = planos_de(f.read_text(encoding="utf-8")) if f.exists() else []
        pl = plano_en(cache.get(ref, []), *t) if ref and t else None
        if not pl:
            sin_plano.append(ide)
        if not falta and not todos:
            continue
        n_falta += bool(falta)
        donde = f"{ref} {t[0]:g}-{t[1]:g} s → plano {pl[0]}" if pl else f"{ref or 'sin ref'} {t or ''} → SIN PLANO en el preflight"
        print(f"\n■ {ide}  [{donde}]" + (f"  FALTA: {' · '.join(falta)}" if falta else "  completo"))
        print(f"   prompt ({len(prompt.split())} pal.): {prompt}")
        if pl:
            print(f"   ref: {pl[3]}")
            if pl[4]:
                print(f"        {pl[4]}")
    print(f"\n{tanda}: {n_pers} prompts con persona · {n_falta} con algo que agregar"
          + (f" · {len(sin_plano)} sin plano ubicado (nota sin tiempo o preflight sin ese video): {', '.join(sin_plano[:12])}" if sin_plano else ""))
    if any("ánimo:" not in "".join(p[4] for p in pls) for pls in cache.values() if pls):
        print("⚠ hay preflight SIN los campos del 01-10 (ánimo/tono/postura): `preflight_referencias.py Downloads/RNN --rehacer`")


if __name__ == "__main__":
    main()
