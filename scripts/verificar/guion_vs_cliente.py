# -*- coding: utf-8 -*-
"""¿El guión de trabajo (y el PDF de producción) dicen EXACTAMENTE lo que escribió el cliente?

    python scripts/verificar/guion_vs_cliente.py <TANDA> [--pdf <MENTRA-…-PRODUCCION.md>]

Toma cada bloque del guión de trabajo (`guiones/<TANDA>/mentra-*.md`, el que declara `_edicion.json`) y lo
busca, palabra por palabra (sin puntuación ni mayúsculas), dentro del documento del cliente
(`Downloads/<TANDA>/_referencias/*.docx.md`). Lo mismo contra el `.md` gemelo del PDF de producción.
Por pieza: bloques · cuántos NO están en el docx (y la palabra donde rompen) · cuántos NO están en el PDF.
Sale 1 si algún bloque difiere del docx sin estar declarado. El RELLENO de los audiolines no se mide (no es
guión: se corta en edición). Nació el 01-10 (Leandro: «¿en los PDF estás usando los guiones exactos del docx?»).
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import tanda_nombre as TN  # noqa: E402  (16-10)


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^0-9a-záéíóúüñ%]+", " ", s)).strip()


def main():
    a = sys.argv[1:]
    pdf_md = None
    if "--pdf" in a:
        i = a.index("--pdf")
        pdf_md = Path(a[i + 1])
        del a[i:i + 2]
    if not a:
        print(__doc__)
        return 2
    T = a[0]
    # 10-10: una VARIANTE de la tanda (`R74-10S`: las mismas piezas re-partidas, `scripts/guion/reclip.py`) tiene
    # su guión en `guiones/R74-10S/` y su PDF `MENTRA-R74-10S-PRODUCCION.md`; el docx y Downloads son los de R74.
    # Antes el gate comparaba el guión de R74 contra el PDF de la variante (el más nuevo del glob) y daba rojo.
    variante, T = T, re.sub(r"-.*", "", T)
    TN_ = TN.resolver(T)             # (16-10) H29 nuevo / R76 viejo / R75 (→ Downloads/R75-H19)
    T = TN_.canon if TN_ else T
    dl_t = TN.dl_dir(T)
    ed = dl_t / "_edicion.json"
    if variante != T:
        gp = next((p for p in sorted((EDIC / "guiones" / variante).glob("mentra-*.md"))
                   if "avatar-bloques" not in p.name and "PARTE 1" in p.read_text(encoding="utf-8")), None)
        if gp is None:
            print(f"no encontré el guión de trabajo en `guiones/{variante}/`")
            return 2
    elif ed.exists():
        gp = EDIC / json.loads(ed.read_text(encoding="utf-8"))["_default"]["guion"]
    else:  # tanda todavía sin config de edición: el guión de trabajo es el `.md` con «PARTE 1 — LOS GUIONES»
        gp = next((p for p in sorted(TN.guiones_dir(T).glob("mentra-*.md"))
                   if "avatar-bloques" not in p.name and "PARTE 1" in p.read_text(encoding="utf-8")), None)
        if gp is None:
            print(f"no encontré el guión de trabajo en `guiones/{T}/`")
            return 2
    g = gp.read_text(encoding="utf-8")
    docxs = sorted((dl_t / "_referencias").glob("*.docx.md"))
    if not docxs:
        print(f"FALTA el documento del cliente en `{dl_t / '_referencias'}` (*.docx.md)")
        return 2
    docx = norm(" ".join(d.read_text(encoding="utf-8") for d in docxs))
    if variante != T:
        pdf_md = pdf_md or next(iter(sorted(DL.glob(f"MENTRA-*{variante}-PRODUCCION.md"))), None)
    else:   # el PDF de la tanda, no el de una variante (`MENTRA-R74-10S-…`, `MENTRA-H70-C2-PIZARRA-10S-…`)
        # 06-11: el exacto `MENTRA-<T>-PRODUCCION.md` primero; el filtro viejo `<T>-[^-]*\d+S-` dejaba pasar el doc de
        # UNA pieza rehecha («H70-C2-PIZARRA-10S») y medía las 7 piezas contra él → rojo falso en todas.
        exacto = DL / f"MENTRA-{T}-PRODUCCION.md"
        pdf_md = pdf_md or (exacto if exacto.exists() else None) or next(
            iter(p for p in sorted(DL.glob(f"MENTRA-*{T}*-PRODUCCION.md"))
                 if not re.search(rf"{T}-.*\d+S-PRODUCCION", p.name)), None)
    pdf = norm(pdf_md.read_text(encoding="utf-8")) if pdf_md and pdf_md.exists() else None
    print(f"cliente: {', '.join(d.name for d in docxs)}\nPDF: {pdf_md.name if pdf is not None else '— no encontrado'}\n")
    # 06-11 (H70 c4 → ANIMADO): el gemelo ANTERIOR al guión no se mide. La fábrica corre este gate ANTES de rehacer el
    # PDF, así que un bloque re-partido daba «no aparece igual en el PDF» contra el PDF viejo y la fábrica no lo rehacía
    # nunca (círculo). El texto contra el docx se sigue midiendo; el PDF se mide en la corrida siguiente, ya rehecho.
    if pdf is not None and pdf_md.stat().st_mtime < gp.stat().st_mtime:
        print(f"   (!) {pdf_md.name} es ANTERIOR al guión: lo rehace la fábrica; «fuera del PDF» se mide después\n")
        pdf = None
    rojo = 0
    for sec in re.finditer(r"^## (\d+) ·.*?$(.*?)(?=^## \d+ ·|\Z)", g, re.S | re.M):
        n, cuerpo = sec.group(1), sec.group(2)
        bl = re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", cuerpo, re.M)
        hook = re.search(r"TEXTO HOOK[^:]*:\s*(.+)", cuerpo)
        # Por ORACIÓN, no por bloque: un bloque nuestro puede juntar el final de una sección del docx con el
        # principio de la siguiente (entre medio el docx trae su rótulo «[4-16s · DOLOR]») y daba falso distinto.
        def oraciones(t):
            # 07-10 (R74-c1 dualcast): «VO: …» / «A: …» y la barra «/» entre turnos son marcas de quién habla,
            # no se dicen ni están en el docx (armar_bloques también las saca al medir fonemas)
            t = re.sub(r"(?:^|\s/\s|\s)(?:VO|A):\s*", " ", t)
            return [o for o in re.split(r"(?<=[.?!…])\s+", t) if norm(o)]
        malos = [(e, o) for e, t in bl for o in oraciones(t) if norm(o) not in docx]
        # `CAMBIO DECLARADO: «palabra» — quién y cuándo lo decidió` en la sección de la pieza: pasa y se imprime.
        decl = [norm(x) for l in re.findall(r"^CAMBIO DECLARADO:(.*)$", cuerpo, re.M) for x in re.findall(r"«([^»]+)»", l)]
        for e, o in [m for m in malos if any(d in norm(m[1]) for d in decl)]:
            print(f"   (!) c{n} [{e}] CAMBIO DECLARADO: «{o}»")
        malos = [m for m in malos if not any(d in norm(m[1]) for d in decl)]
        # 07-10 (R74-c1 dualcast): en el PDF cada TURNO va aparte («mujer… DICE: "…" hombre…: "…"»), así que se
        # busca turno por turno (sin «VO:»/«A:» ni la barra), no el bloque entero
        _turnos = lambda t: [x for x in re.split(r"\s/\s(?=(?:VO|A):\s)", t) if x.strip()]
        _sin_marca = lambda x: re.sub(r"^(?:VO|A):\s*", "", x.strip())
        nopdf = [e for e, t in bl if pdf is not None and any(norm(_sin_marca(x)) not in pdf for x in _turnos(t))]
        hk = "—" if not hook else ("igual" if norm(hook.group(1)) in docx else "DISTINTO")
        print(f"c{n}: {len(bl)} bloques · distintos del docx: {len(malos)} · fuera del PDF: {len(nopdf)} · texto del hook: {hk}")
        for e, t in malos:
            ws = norm(t).split()
            k = next((i for i in range(1, len(ws) + 1) if " ".join(ws[:i]) not in docx), len(ws))
            print(f"   [{e}] difiere en: «… {' '.join(ws[max(0, k - 4):k + 3])} …»")
        for e in nopdf:
            print(f"   [{e}] no aparece igual en el PDF")
        rojo += len(malos) + len(nopdf)
    print("\n" + ("OK — todo verbatim" if not rojo else f"{rojo} diferencia(s): cada una se declara (decisión de Leandro) o se corrige"))
    return 1 if rojo else 0


if __name__ == "__main__":
    sys.exit(main())
