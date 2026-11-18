# -*- coding: utf-8 -*-
"""PDF de AUDITORÍA de creativos — formato fijo del estudio.

Hermano de `pdf_reno.py` (que presenta una renovación). Este presenta una AUDITORÍA:
tablero de métricas + una card por anuncio con veredicto, correcciones y capturas +
changelog de lo que se corrigió en el sistema.

    python pdf_auditoria.py auditorias/<config>.json

El contenido se escribe en el JSON; las capturas salen de `feedback/_img-<fecha>/`.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts" / "comun"))
from interprete import asegurar  # noqa: E402  (05-10: sin reportlab se relanza con Python312)
asegurar("reportlab")
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, Image)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

sys.stdout.reconfigure(encoding="utf-8")

FONTS = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins")
pdfmetrics.registerFont(TTFont("Pop",   str(FONTS / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("PopB",  str(FONTS / "Poppins-Bold.ttf")))
pdfmetrics.registerFont(TTFont("PopSB", str(FONTS / "Poppins-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("PopI",  str(FONTS / "Poppins-Italic.ttf")))
# 03-11 (H29 v11): Poppins no trae «→» ni «■» → se dibujaban EN BLANCO («X  acá: Y», «  MISMA PERSONA»). Todo carácter
# que Poppins no tiene va en Segoe UI Symbol; el .md no cambia (`_md` quita las etiquetas).
SYM = Path(r"C:\Windows\Fonts\seguisym.ttf")
if SYM.exists():
    pdfmetrics.registerFont(TTFont("Sym", str(SYM)))
_POP_CMAP = pdfmetrics.getFont("Pop").face.charToGlyph
_SYM_CMAP = pdfmetrics.getFont("Sym").face.charToGlyph if SYM.exists() else {}
_Paragraph = Paragraph


def _glifos(t):
    """caracteres fuera de Poppins (fuera de las etiquetas) → <font name='Sym'>."""
    return re.sub(r"(<[^>]*>)|([^\x00-\x7f])",
                  lambda m: m.group(1) or (f"<font name='Sym'>{m.group(2)}</font>"
                                           if ord(m.group(2)) not in _POP_CMAP and ord(m.group(2)) in _SYM_CMAP
                                           else m.group(2)), t)


def Paragraph(text, *a, **k):      # noqa: N802 — reemplaza al de reportlab en todo el módulo
    return _Paragraph(_glifos(text) if isinstance(text, str) else text, *a, **k)

INK  = colors.HexColor("#1a1a1a"); MUT = colors.HexColor("#6b6b6b")
ACC  = colors.HexColor("#0F6E56")                 # verde estudio
WARN = colors.HexColor("#B23A2E")                 # rojo corrección
GOOD = colors.HexColor("#0F6E56")
BG   = colors.HexColor("#F4F1EA"); LINE = colors.HexColor("#DDD8CC")
QUOT = colors.HexColor("#EDEAE1")

st_t    = ParagraphStyle("t",    fontName="PopB",  fontSize=23, leading=27, textColor=INK)
st_sub  = ParagraphStyle("sub",  fontName="Pop",   fontSize=10, leading=14.5, textColor=MUT)
st_h1   = ParagraphStyle("h1",   fontName="PopB",  fontSize=15, leading=19, textColor=INK,
                         spaceBefore=2, spaceAfter=4)
st_h2   = ParagraphStyle("h2",   fontName="PopSB", fontSize=10.5, leading=14, textColor=ACC,
                         spaceBefore=7, spaceAfter=2)
st_h2w  = ParagraphStyle("h2w",  parent=st_h2, textColor=WARN)
st_b    = ParagraphStyle("b",    fontName="Pop",   fontSize=8.8, leading=12.6, textColor=INK)
st_bi   = ParagraphStyle("bi",   fontName="Pop",   fontSize=8.8, leading=12.6, textColor=INK,
                         leftIndent=9, bulletIndent=2)
st_q    = ParagraphStyle("q",    fontName="PopI",  fontSize=8.6, leading=12.2, textColor=colors.HexColor("#3a3a3a"))
st_tc   = ParagraphStyle("tc",   fontName="Pop",   fontSize=7.4, leading=9.8, textColor=INK)
st_tcb  = ParagraphStyle("tcb",  fontName="PopSB", fontSize=7.4, leading=9.8, textColor=INK)
st_tch  = ParagraphStyle("tch",  fontName="PopSB", fontSize=7.2, leading=9.4, textColor=colors.white)
st_note = ParagraphStyle("note", fontName="Pop",   fontSize=7.6, leading=10.6, textColor=MUT)
st_cap  = ParagraphStyle("cap",  fontName="Pop",   fontSize=7.0, leading=9.4, textColor=MUT)

W = 176 * mm
P  = lambda x, s=st_b: Paragraph(x, s)
C  = lambda x, s=st_tc: Paragraph(x, s)
CH = lambda x: Paragraph(x, st_tch)


def bullets(items, style=st_bi):
    return [Paragraph(f"•&nbsp;&nbsp;{i}", style) for i in items]


def quote(txt):
    """Cita textual de Gonza, en caja."""
    t = Table([[Paragraph(f"“{txt}”", st_q)]], colWidths=[W])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), QUOT),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                           ("LINEBEFORE", (0, 0), (0, -1), 2.2, ACC)]))
    return t


def tbl(data, widths, head_bg=ACC):
    t = Table(data, colWidths=widths, repeatRows=1)
    cmds = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("GRID", (0, 0), (-1, -1), 0.4, LINE),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
            ("BACKGROUND", (0, 0), (-1, 0), head_bg)]
    cmds += [("BACKGROUND", (0, i), (-1, i), BG) for i in range(2, len(data), 2)]
    t.setStyle(TableStyle(cmds)); return t


def img(path, w_mm=W / mm, cap=None):
    p = Path(path)
    if not p.exists():
        return [Spacer(1, 1)]         # 07-11: lista (los que llaman hacen «[...] + img(...)»; un Spacer suelto rompía)
    iw, ih = ImageReader(str(p)).getSize()
    w = w_mm * mm
    out = [Image(str(p), width=w, height=w * ih / iw)]
    if cap:
        out.append(Spacer(1, 1.5 * mm)); out.append(Paragraph(cap, st_cap))
    return out


def rule(color=LINE, h=0.6):
    return Table([[""]], colWidths=[W], rowHeights=[h],
                 style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), color)]))


def badge(txt, color):
    t = Table([[Paragraph(f"<font color='white'>{txt}</font>", st_tcb)]], colWidths=[None])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), color),
                           ("LEFTPADDING", (0, 0), (-1, -1), 6),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                           ("TOPPADDING", (0, 0), (-1, -1), 3),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t


# 25-10 (Leandro 19-10 y 20-10): bajo cada prompt/bloque del doc de producción, 4 copias del MISMO texto, cada una
# en UN renglón (letra mínima), para copiarlo con triple clic · naranja = Nanobanana Pro · morado = Veo 3.1
NARANJA = colors.HexColor("#FF6A00"); MORADO = colors.HexColor("#8B00FF")


def _plano(t):
    return re.sub(r"\s+", " ", _md(t).replace("**", "").replace("`", "")).strip()


def texto_copiable(txt):
    """07-11 (Leandro: «lo mismo que los pdf, pero sin los renglones coloreados para copiar y un botón para copiar cada
    prompt»): EL texto que se copia de un prompt o de un bloque. Una sola fuente para los 4 renglones del PDF (`copias`)
    y el botón Copiar del .html gemelo (`scripts/pdf/html_produccion.py`): si cambia acá, cambian los dos juntos.
    "" = no se copia (endcard reciclada, clip del banco)."""
    t = _plano(txt)
    if not t or t.upper().startswith(("ENDCARD RECICLADA", "DEL BANCO")):
        return ""
    return t


def partes_celda(x):
    """07-11: la casilla partida en lo que se VE y lo que se COPIA → [(trozo, rótulo, texto_copiable)]. rótulo =
    «Nanobanana» / «Veo» (b-roll y bloques POV) / «Omni» (prompt Omni, 07-11) / «Audioline» (bloque de producción) / None (trozo sin prompt).
    None = la casilla no trae nada para copiar. La usan `_celda` (PDF) y `html_produccion.py` (botones)."""
    s = str(x)
    if "<b>Nanobanana:</b>" in s or "<b>Veo:</b>" in s or "<b>Omni:</b>" in s:
        out = []
        for trozo in re.split(r"(?:<br/>)+(?=<b>(?:Nanobanana|Veo|Omni):</b>)", s):
            m = re.match(r"<b>(Nanobanana|Veo|Omni):</b>(?:<br/>)?\s*(.*)$", trozo, re.S)
            out.append((trozo, m.group(1), texto_copiable(m.group(2))) if m else (trozo, None, ""))
        return out
    if "Audioline" in s:
        return [(s, "Audioline", texto_copiable(s))]
    return None


def _renglones(t, ancho, color):
    """Los 4 renglones de color del PDF con el texto `t` (ya pasado por `texto_copiable`)."""
    if not t:
        return []
    fs = min(7.0, 0.97 * ancho / max(pdfmetrics.stringWidth(t, "Pop", 1), 1))
    st = ParagraphStyle("una", fontName="Pop", fontSize=fs, leading=fs * 1.2 + 0.6, textColor=color)
    esc = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return [Spacer(1, 1.2)] + [Paragraph(esc, st) for _ in range(4)]


def copias(txt, ancho, color):
    return _renglones(texto_copiable(txt), ancho, color)


def _celda(x, ancho):
    """Casilla de una tabla: si trae prompts (b-roll Nanobanana + Veo) o un bloque (Audioline), suma sus 4 copias."""
    partes = partes_celda(x)
    if partes is None:
        return C(x)
    out = []
    for trozo, rotulo, txt in partes:
        out.append(C(trozo))
        if rotulo:
            out += _renglones(txt, ancho, NARANJA if rotulo == "Nanobanana" else MORADO)
    return out


def normalizar_cierre(cierre):
    """12-10 (R74): `cierre` puede venir como lista [{t, secciones}] (formato canónico), como un dict
    ({t, secciones} o {t, texto}) o como un string (= un bloque «Cierre» con ese texto)."""
    if not cierre:
        return []
    if isinstance(cierre, (str, dict)):
        cierre = [cierre]
    out = []
    for b in cierre:
        if isinstance(b, str):
            b = {"t": "Cierre", "secciones": [{"texto": b}]}
        b = dict(b)
        b.setdefault("t", "Cierre")
        secs = b.get("secciones")
        if secs is None:
            secs = [{k: b.pop(k) for k in ("texto", "cita", "bullets", "tabla") if k in b}]
        elif isinstance(secs, (str, dict)):
            secs = [secs]
        b["secciones"] = [{"texto": x} if isinstance(x, str) else x for x in secs]
        out.append(b)
    return out


def _piezas_flujo(cfg, avisar=True):
    """07-11 (Leandro aprobó el rediseño del doc de producción): las piezas que salen con el LAYOUT NUEVO (orden del
    flujo de trabajo, riel de pasos, íconos de madre/derivada) → {id(video): pieza de `flujo_produccion`}. Entra toda
    pieza con PROMPT DE IMAGEN + BLOQUES DE PRODUCCIÓN (o `"omni"`); si no cierra (`pieza` levanta ValueError), avisa
    y esa pieza sale con el layout de siempre. Sin ninguna pieza nueva el doc sale EXACTAMENTE como antes."""
    d = str(Path(__file__).resolve().parent / "scripts" / "pdf")
    if d not in sys.path:
        sys.path.insert(0, d)
    import flujo_produccion as FP
    out = {}
    for v in cfg.get("videos") or []:
        if not FP.usa_flujo(v):
            continue
        try:
            out[id(v)] = FP.pieza(v)
        except ValueError as e:
            if avisar:
                print(f"~~ flujo: {v.get('n')} va con el layout viejo ({e})", file=sys.stderr)
    return out


def build(cfg):
    cfg = {**cfg, "cierre": normalizar_cierre(cfg.get("cierre"))}
    # 13-10: doc de producción → versión PARA LEER (números en vez de ids, sin notas de la ref; los prompts tal cual)
    sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts" / "pdf"))
    from legible import legible
    crudo = cfg                       # 07-11: el .html gemelo lee las notas de la ref (tiempos) que legible borra
    cfg = legible(cfg)
    piezas = _piezas_flujo(cfg)
    if piezas:
        import pdf_flujo as PF
    WF = W - 12                       # 07-11: el ancho ÚTIL del Frame (padding 6+6) = el de la spec; el flujo viejo sigue con W
    out = Path(cfg["out"])
    doc = SimpleDocTemplate(str(out), pagesize=A4,
                            leftMargin=17 * mm, rightMargin=17 * mm,
                            topMargin=15 * mm, bottomMargin=14 * mm,
                            title=cfg["titulo"], author="EdicionClaude")
    F = []
    # ---- portada -------------------------------------------------------------
    if piezas:                        # 07-11: h1 · índice con cuadritos · leyenda · resumen (pdf_flujo)
        F += PF.portada(cfg, piezas, WF)
    else:
        F += _portada_vieja(cfg)

    # ---- una card por anuncio ------------------------------------------------
    for v in cfg["videos"]:
        p = piezas.get(id(v))
        if p is not None:             # 07-11: layout nuevo (las Omni siguen en la misma página)
            F += PF.pieza(v, p, WF) + ([Spacer(1, 42)] if p["omni"] else [PageBreak()])
            continue
        F += _card_vieja(v)

    # ---- secciones finales ---------------------------------------------------
    F += _cierre(cfg)

    def deco(canv, d):
        canv.saveState()
        canv.setFont("Pop", 7.2); canv.setFillColor(MUT)
        canv.drawString(17 * mm, 8 * mm, cfg["pie"])
        canv.drawRightString(A4[0] - 17 * mm, 8 * mm, str(canv.getPageNumber()))
        canv.restoreState()

    doc.build(F, onFirstPage=deco, onLaterPages=deco)
    print("OK ->", out)
    print("OK ->", a_md(cfg, out, piezas))
    # 07-11 (Leandro: «lo mismo que los pdf, pero sin los renglones coloreados para copiar y un botón para copiar cada
    # prompt + las referencias visuales posibles, y de guión»; «que sea un sistema, que no requiera de mucho uso de
    # claude»): todo doc de PRODUCCIÓN sale también como .html al lado del PDF. NO fatal: si falla, el PDF y el .md ya
    # están; avisa y sigue. `"html": false` en el config lo apaga; `"html_cache": "<carpeta>"` manda los JPG a otro lado
    # (las pruebas: `scripts/verificar/test_html_produccion.py`, para no escribir en analisis/_img-<t>/clips/).
    if crudo.get("html", True):
        try:
            from html_produccion import escribir_html
            h = escribir_html(crudo, out.with_suffix(".html"), cache=crudo.get("html_cache"))
            if h:
                print("OK ->", h)
        except Exception as e:  # noqa: BLE001
            print(f"~~ html_produccion: no salió el .html ({type(e).__name__}: {e}) — el PDF y el .md están bien",
                  file=sys.stderr)


def _portada_vieja(cfg):
    F = [P(cfg["titulo"], st_t), Spacer(1, 2 * mm), P(cfg["subtitulo"], st_sub),
         Spacer(1, 5 * mm), rule(ACC, 1.6), Spacer(1, 6 * mm)]

    if cfg.get("resumen"):
        F += [P("RESUMEN EJECUTIVO", st_h1)]
        for t, b in cfg["resumen"]:
            F += [P(t, st_h2), P(b, st_b)]
        F += [Spacer(1, 5 * mm)]

    # ---- tablero -------------------------------------------------------------
    # El título salía hardcodeado («los 8 anuncios auditados») y quedó mintiendo en la primera
    # auditoría que no era de ocho anuncios. Va por config; y una auditoría puede no tener
    # tablero (la del 9/8 es un pase de material, no una revisión con métricas).
    if cfg.get("tablero"):
        F += [P(cfg["tablero"].get("titulo", "TABLERO"), st_h1), Spacer(1, 2 * mm)]
        head = [CH(h) for h in cfg["tablero"]["cols"]]
        rows = [head]
        for r in cfg["tablero"]["rows"]:
            rows.append([C(r[0], st_tcb)] + [C(x) for x in r[1:]])
        F += [tbl(rows, cfg["tablero"]["widths"])]
        if cfg["tablero"].get("nota"):
            F += [Spacer(1, 3 * mm), P(cfg["tablero"]["nota"], st_note)]

    for t, b in cfg.get("lectura", []):
        F += [P(t, st_h2), P(b, st_b)]

    return F + [PageBreak()]


def _card_vieja(v):
    F = []
    blk = [P(f"{v['n']} · {v['archivo']}", st_h1),
           P(v["meta"], st_note), Spacer(1, 2 * mm),
           badge(v["veredicto_badge"], WARN if v.get("mal") else GOOD),
           Spacer(1, 3 * mm)]
    if v.get("metricas_img"):
        blk += img(v["metricas_img"], cap=v.get("metricas_cap"))
        blk += [Spacer(1, 3 * mm)]
    F += [KeepTogether(blk)]
    for sec in v["secciones"]:
        s = [P(sec["t"], st_h2w if sec.get("warn") else st_h2)]
        if sec.get("cita"):
            s += [quote(sec["cita"])]
            if sec["t"].startswith("PROMPT DE IMAGEN"):
                s += copias(sec["cita"], W - 16, NARANJA)
            s += [Spacer(1, 2 * mm)]
        if sec.get("texto"):
            s += [P(sec["texto"], st_b)]
        if sec.get("bullets"):
            s += bullets(sec["bullets"])
        if sec.get("img"):
            s += [Spacer(1, 2 * mm)] + img(sec["img"], w_mm=sec.get("img_w", W / mm),
                                           cap=sec.get("img_cap"))
        if sec.get("imgs"):   # varias en FILA, cada una con su leyenda (05-10: clips superimportantes del hook)
            ims = sec["imgs"]
            wmm = sec.get("img_w", min(44, (W / mm - 4 * (len(ims) - 1)) / len(ims)))
            fila = [[img(x["img"], w_mm=wmm, cap=x.get("cap")) for x in ims]]
            t = Table(fila, colWidths=[(wmm + 4) * mm] * len(ims), hAlign="LEFT")
            t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                   ("RIGHTPADDING", (0, 0), (-1, -1), 4 * mm)]))
            s += [Spacer(1, 2 * mm), t]
        if sec.get("tabla"):
            tb = sec["tabla"]
            rr = [[CH(h) for h in tb["cols"]]] + [[_celda(x, tb["widths"][j] - 8) for j, x in enumerate(r)]
                                                  for r in tb["rows"]]
            s += [Spacer(1, 2 * mm), tbl(rr, tb["widths"], WARN if sec.get("warn") else ACC)]
        F += [KeepTogether(s)] if len(s) < 6 else s
    F += [Spacer(1, 4 * mm), rule(), PageBreak()]
    return F


def _cierre(cfg):
    F = []
    for blkcfg in cfg["cierre"]:
        F += [P(blkcfg["t"], st_h1), Spacer(1, 2 * mm)]
        for sec in blkcfg["secciones"]:
            if sec.get("t"):
                F += [P(sec["t"], st_h2w if sec.get("warn") else st_h2)]
            if sec.get("cita"):
                F += [quote(sec["cita"]), Spacer(1, 2 * mm)]
            if sec.get("texto"):
                F += [P(sec["texto"], st_b)]
            if sec.get("bullets"):
                F += bullets(sec["bullets"])
            if sec.get("tabla"):
                tb = sec["tabla"]
                rr = [[CH(h) for h in tb["cols"]]] + [[C(x) for x in r] for r in tb["rows"]]
                F += [Spacer(1, 2 * mm), tbl(rr, tb["widths"])]
        if blkcfg is not cfg["cierre"][-1]:
            F += [PageBreak()]
    return F


# ⛔ EL PDF LLEVA SU GEMELO .md (Leandro, 2026-09-23): el PDF es para mandar afuera; para
# CONSULTARLO desde una sesión, leer el PDF cuesta imágenes y texto desarmado. El .md sale del
# MISMO config en el mismo build, así que no puede divergir. Se escribe al lado del PDF.
def _md(t):
    t = str(t)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"</?b>", "**", t)
    t = re.sub(r"</?i>", "_", t)
    t = re.sub(r"</?code>", "`", t)
    t = re.sub(r"<[^>]+>", "", t)
    return t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


def _md_tabla(tb):
    rows = tb["rows"]
    # 13-10: b-roll y bloques POV (Nanobanana + Veo): cada prompt en SU bloque de código, el rótulo afuera
    if rows and len(rows[0]) == 2 and any(("<b>Nanobanana:</b>" in str(r[1]) or "<b>Omni:</b>" in str(r[1]))
                                          for r in rows):
        out = []
        for r in rows:
            out += [f"**{' · '.join(x.strip('* ') for x in _md(r[0]).split(chr(10)) if x.strip())}**", ""]
            for trozo in re.split(r"<br/>(?:<br/>)?(?=<b>(?:Nanobanana|Veo|Omni):</b>)", str(r[1])):
                m = re.match(r"<b>(Nanobanana|Veo|Omni):</b>(?:<br/>)?\s*(.*)$", trozo, re.S)
                if m:
                    out += [f"{m.group(1)}:", "```", _md(m.group(2)).replace("\n", " ").strip(), "```"]
                else:
                    out += [_md(trozo).replace("\n", " ").strip()]
            out += [""]
        return out
    # tabla de bloques de producción: un bloque de código por fila, listo para copiar
    if rows and len(rows[0]) == 2 and "Audioline" in str(rows[0][1]):
        out = []
        # la casilla «#» trae: n · ≈duración · etiqueta · [imagen, azul en el PDF] — antes sólo se
        # tomaban las dos primeras líneas y el gemelo perdía la etiqueta y la imagen (27-09)
        for r in rows:
            partes = [x.strip("* ") for x in _md(r[0]).split("\n") if x.strip()]
            # 13-10: en los BLOQUES A-ROLL POV la 4.ª línea es «entra en …» o una marca «■ …» (no una imagen)
            if len(partes) >= 4 and not partes[3].startswith(("entra en", "■")):
                partes[3] = "imagen: " + partes[3]
            out += [f"**{' · '.join(partes)}**", "```", _md(r[1]).replace("\n", " "), "```", ""]
        return out
    cel = lambda x: _md(x).replace("\n", " · ").replace("|", "\\|")
    return (["| " + " | ".join(cel(c) for c in tb["cols"]) + " |",
             "|" + "---|" * len(tb["cols"])]
            + ["| " + " | ".join(cel(c) for c in r) + " |" for r in rows] + [""])


def _md_sec(sec, nivel="###"):
    L = [f"{nivel} {_md(sec['t'])}" + (" ⚠" if sec.get("warn") else ""), ""] if sec.get("t") else []
    if sec.get("cita"):
        L += ["```", _md(sec["cita"]), "```", ""]
    if sec.get("texto"):
        L += [_md(sec["texto"]), ""]
    if sec.get("bullets"):
        L += [f"- {_md(b)}" for b in sec["bullets"]] + [""]
    if sec.get("img"):
        L += [f"_imagen: `{sec['img']}`_" + (f" — {_md(sec['img_cap'])}" if sec.get("img_cap") else ""), ""]
    for x in sec.get("imgs") or []:
        L += [f"_imagen: `{x['img']}`_" + (f" — {_md(x['cap'])}" if x.get("cap") else ""), ""]
    if sec.get("tabla"):
        L += _md_tabla(sec["tabla"])
    return L


def a_md(cfg, out, piezas=None):
    """`piezas` = las de `_piezas_flujo` (07-11): esas salen en el MISMO orden del PDF nuevo (`pdf_flujo.md_pieza`)."""
    if piezas is None:
        piezas = _piezas_flujo(cfg, avisar=False)
    cfg = {**cfg, "cierre": normalizar_cierre(cfg.get("cierre"))}
    L = [f"# {_md(cfg['titulo'])}", "", _md(cfg["subtitulo"]), "",
         f"> Gemelo del PDF `{out.name}`, generado por `pdf_auditoria.py` desde el mismo config. "
         "No se edita a mano: se regenera con el PDF.", ""]
    for t, b in cfg.get("resumen", []):
        L += [f"**{_md(t)}** — {_md(b)}", ""]
    if cfg.get("tablero"):
        L += [f"## {_md(cfg['tablero'].get('titulo', 'TABLERO'))}", ""] + _md_tabla(cfg["tablero"])
        if cfg["tablero"].get("nota"):
            L += [_md(cfg["tablero"]["nota"]), ""]
    for t, b in cfg.get("lectura", []):
        L += [f"**{_md(t)}** — {_md(b)}", ""]
    for v in cfg["videos"]:
        if id(v) in piezas:
            import pdf_flujo as PF
            L += PF.md_pieza(v, piezas[id(v)], _md, _md_sec)
            continue
        L += ["---", "", f"## {_md(v['n'])} · {_md(v['archivo'])}", "",
              _md(v["meta"]) + f" · **{_md(v['veredicto_badge'])}**", ""]
        for sec in v["secciones"]:
            L += _md_sec(sec)
    for blk in cfg.get("cierre", []):
        L += ["---", "", f"## {_md(blk['t'])}", ""]
        for sec in blk["secciones"]:
            L += _md_sec(sec)
    p = out.with_suffix(".md")
    p.write_text("\n".join(L) + "\n", encoding="utf-8")
    return p


if __name__ == "__main__":
    build(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
