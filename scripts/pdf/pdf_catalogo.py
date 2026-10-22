# -*- coding: utf-8 -*-
"""PDF de CATÁLOGO VISUAL — una imagen por recurso, en grilla, con su nombre y qué se ve (13-10).

    "/c/Program Files/Python312/python.exe" scripts/pdf/pdf_catalogo.py \
        analisis/_pdf-recursos-edicion.json  C:/Users/user/Downloads/_CATALOGO-RECURSOS  <salida.pdf>

- El JSON del informe (`pdf_informe.py`) da portada, aviso, ORDEN de secciones y el ESTADO de cada
  nombre (columna 3 de sus tablas). Las secciones sin imágenes (sonido, «no existe») salen como tabla.
- Los manifiestos `<carpeta>/*.json` (los escriben los agentes del catálogo) son listas de
  `{seccion, nombre, texto, img|null, tipo: frame|tira|tarjeta, fuente, verificado}`; `img` es relativa
  a la carpeta. `frame` (9:16) va de a 4 por fila; `tira`/`tarjeta` (apaisadas) de a 2.
- Sin imagen → celda gris con el motivo (`texto`). Verificado «no» → se marca «sin verificar».
"""
import json, re, sys
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

sys.stdout.reconfigure(encoding="utf-8")
FONTS = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins")
pdfmetrics.registerFont(TTFont("Pop", str(FONTS / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("PopB", str(FONTS / "Poppins-Bold.ttf")))
pdfmetrics.registerFont(TTFont("PopSB", str(FONTS / "Poppins-SemiBold.ttf")))

_CMAP = set(pdfmetrics.getFont("Pop").face.charToGlyph)
_SUST = {"→": "->", "✓": "sí", "✔": "sí", "⭐": "", "★": "", "⚠": "(!)", "·": "·"}
_FALTAN = set()


def g(t):
    if not isinstance(t, str):
        return "" if t is None else str(t)
    t = t.replace("&", "y")
    out = []
    for ch in t:
        if ch.isascii() or ord(ch) in _CMAP:
            out.append(ch)
        else:
            out.append(_SUST.get(ch, "?")); _FALTAN.add(ch)
    return "".join(out)


INK = colors.HexColor("#1a1a1a"); MUT = colors.HexColor("#666666")
ACC = colors.HexColor("#0F6E56"); BG = colors.HexColor("#F4F1EA"); LINE = colors.HexColor("#DDD8CC")
W = 176 * mm
st_t = ParagraphStyle("t", fontName="PopB", fontSize=22, leading=26, textColor=INK)
st_s = ParagraphStyle("s", fontName="Pop", fontSize=10, leading=14.5, textColor=MUT)
st_h = ParagraphStyle("h", fontName="PopB", fontSize=14, leading=18, textColor=INK, spaceAfter=4)
st_n = ParagraphStyle("n", fontName="PopB", fontSize=9.5, leading=11.5, textColor=INK)
st_e = ParagraphStyle("e", fontName="PopSB", fontSize=7, leading=9, textColor=ACC)
st_x = ParagraphStyle("x", fontName="Pop", fontSize=7.6, leading=10, textColor=INK)
st_b = ParagraphStyle("b", fontName="Pop", fontSize=8.6, leading=12, textColor=INK)
st_bb = ParagraphStyle("bb", fontName="PopB", fontSize=8.6, leading=12, textColor=INK)

ANCHO = {"frame": (4, 40 * mm), "tira": (2, 84 * mm), "tarjeta": (2, 84 * mm)}
ALTO_MAX = {"frame": 72 * mm, "tira": 56 * mm, "tarjeta": 30 * mm}


def num(sec):
    m = re.match(r"\s*(\d+)", sec or "")
    return int(m.group(1)) if m else 99


def estados(cfg):
    """{(n_seccion, NOMBRE): estado} desde las tablas del informe."""
    est = {}
    for s in cfg["secciones"]:
        if s.get("tipo") != "tabla":
            continue
        n = num(s.get("titulo"))
        for f in s["filas"]:
            for nom in re.split(r"\s*/\s*", f[0]):
                est[(n, nom.strip().upper())] = f[2] if len(f) > 2 else ""
    return est


def celda(it, base, est, ancho):
    tipo = it.get("tipo") or "frame"
    flows = []
    img = it.get("img")
    p = (base / img) if img else None
    if p and p.exists():
        w, h = PILImage.open(p).size
        aw = ancho - 4 * mm
        ah = aw * h / w
        if ah > ALTO_MAX.get(tipo, 72 * mm):
            ah = ALTO_MAX.get(tipo, 72 * mm); aw = ah * w / h
        flows.append(Image(str(p), width=aw, height=ah))
    else:
        caja = Table([[Paragraph(g("sin imagen"), st_e)]], colWidths=[ancho - 4 * mm],
                     rowHeights=[22 * mm])
        caja.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LINE),
                                  ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                  ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
        flows.append(caja)
    nom = it.get("nombre", "")
    base_nom = re.split(r"[-\s]", nom)[0].upper()
    e = est.get((num(it.get("seccion")), nom.upper())) or est.get((num(it.get("seccion")), base_nom), "")
    flows.append(Spacer(1, 2))
    flows.append(Paragraph(g(nom), st_n))
    ver = str(it.get("verificado", ""))
    marca = " · sin verificar" if ver.lower().startswith("no") else ""
    if e or marca:
        flows.append(Paragraph(g((e or "") + marca), st_e))
    flows.append(Paragraph(g(it.get("texto", "")), st_x))
    return flows


def clase_por_forma(it, base):
    """La grilla la decide la FORMA real de la imagen, no el `tipo` del manifiesto (cada agente
    escribió el suyo: frame/tira/tarjeta/generado). Vertical → frame · ≥2,4:1 → tarjeta · resto → tira."""
    img = it.get("img")
    p = (base / img) if img else None
    if not (p and p.exists()):
        return "frame"
    w, h = PILImage.open(p).size
    if h > w * 1.2:
        return "frame"
    return "tarjeta" if w >= h * 2.4 else "tira"


def grilla(items, base, est):
    out, grupo, clase = [], [], None
    def vaciar():
        if not grupo:
            return
        n, ancho = ANCHO[clase]
        filas = [grupo[i:i + n] for i in range(0, len(grupo), n)]
        for f in filas:
            cells = [celda(it, base, est, ancho) for it in f] + [""] * (n - len(f))
            t = Table([cells], colWidths=[W / n] * n)
            t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                   ("LEFTPADDING", (0, 0), (-1, -1), 2 * mm),
                                   ("RIGHTPADDING", (0, 0), (-1, -1), 2 * mm),
                                   ("BOTTOMPADDING", (0, 0), (-1, -1), 4 * mm)]))
            out.append(t)
    for it in items:
        c = clase_por_forma(it, base)
        it["tipo"] = c
        if c != clase:
            vaciar(); grupo = []; clase = c
        grupo.append(it)
    vaciar()
    return out


def tabla(s):
    filas = [[Paragraph(g(h), st_bb) for h in s["header"]]]
    filas += [[Paragraph(g(c), st_bb if j == 0 else st_b) for j, c in enumerate(f)] for f in s["filas"]]
    t = Table(filas, colWidths=[a * mm for a in s["anchos"]], repeatRows=1)
    t.setStyle(TableStyle([("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG]),
                           ("GRID", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t


def main(cfg_path, base, out):
    cfg = json.loads(Path(cfg_path).read_text(encoding="utf-8"))
    base = Path(base)
    est = estados(cfg)
    items = []
    for m in sorted(base.glob("*.json")):
        try:
            data = json.loads(m.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"(!) manifiesto ilegible {m.name}: {e}"); continue
        items += data if isinstance(data, list) else data.get("items", [])
    por_sec = {}
    for it in items:
        por_sec.setdefault(num(it.get("seccion")), []).append(it)

    story = [Paragraph(g(cfg["titulo"] + " — visual"), st_t), Spacer(1, 4),
             Paragraph(g("Cada recurso con un cuadro real de cómo se ve. Lo que se mueve va en tira: "
                         "ANTES · MOVIMIENTO (rastro fantasma) · DESPUÉS."), st_s), Spacer(1, 8)]
    if cfg.get("aviso"):
        story += [Paragraph(g(cfg["aviso"]), st_b), Spacer(1, 10)]
    n_img = 0
    for s in cfg["secciones"]:
        if s.get("tipo") != "tabla":
            continue
        n = num(s["titulo"])
        story.append(PageBreak())
        story.append(Paragraph(g(s["titulo"]), st_h))
        if s.get("nota"):
            story += [Paragraph(g(s["nota"]), st_s), Spacer(1, 4)]
        its = por_sec.get(n)
        if its:
            n_img += sum(1 for i in its if i.get("img") and (base / i["img"]).exists())
            story += grilla(its, base, est)
        else:
            story.append(tabla(s))
    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=17 * mm, rightMargin=17 * mm,
                            topMargin=15 * mm, bottomMargin=15 * mm, title=g(cfg["titulo"]))
    doc.build(story)
    # gemelo .md (regla: todo PDF lleva su .md): mismo orden, con la imagen y de dónde sale
    md = [f"# {cfg['titulo']} — visual", "", f"Gemelo de `{Path(out).name}`. Imágenes en `{base}`.", ""]
    for s in cfg["secciones"]:
        if s.get("tipo") != "tabla":
            continue
        n = num(s["titulo"])
        md += [f"## {s['titulo']}", ""]
        if por_sec.get(n):
            md += ["| nombre | qué se ve | imagen | de dónde sale | verificado |", "|---|---|---|---|---|"]
            for it in por_sec[n]:
                md.append("| " + " | ".join(str(it.get(k) or "—").replace("|", "/")
                                             for k in ("nombre", "texto", "img", "fuente", "verificado")) + " |")
        else:
            md += ["| " + " | ".join(s["header"]) + " |", "|" + "---|" * len(s["header"])]
            md += ["| " + " | ".join(f) + " |" for f in s["filas"]]
        md.append("")
    Path(out).with_suffix(".md").write_text("\n".join(md), encoding="utf-8")
    print(f"OK -> {out} (+ .md) · {len(items)} recursos · {n_img} imágenes")
    if _FALTAN:
        print("glifos sustituidos:", "".join(sorted(_FALTAN)))


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
