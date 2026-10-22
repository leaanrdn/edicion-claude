# -*- coding: utf-8 -*-
"""PDF de presentación de una renovación — formato fijo del estudio.

Portada (título + subtítulo + tabla de la tanda) · una card por creativo con los bloques
etiquetados con el arco Lalanne · página final de notas de producción.

**Los bloques se LEEN del .md de la renovación** (PARTE 1, líneas `[ETIQUETA]` texto), así que
el PDF nunca se desincroniza del copy verificado. Solo hay que escribir el META de la tanda.

Uso:
    python pdf_reno.py config.json
    python pdf_reno.py --demo          # imprime el esquema del config

config.json:
{
  "md":      "guiones/R27-MIERCOLES/mentra-r27-miercoles-12.md",
  "out":     "C:/Users/user/`guiones/R27-MIERCOLES/R27-MIERCOLES-guiones.pdf",
  "titulo":  "MENTRA LABS — R27 · MIÉRCOLES",
  "subtitulo": "texto con <b>html</b> permitido",
  "intro_titulo": "Qué se testea en esta tanda",
  "intro":   "bullets con <br/>",
  "creativos": [
    {"n":1, "publico":"...", "formato":"...", "dur":"34,4 s", "subs":"estáticos",
     "hook":"...", "archivo":"mentra_ugc_r27-c1_madrugada41"}
  ],
  "notas": [["Título de la nota", "cuerpo con <b>html</b>"]]
}
"""
import json, re, sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
sys.stdout.reconfigure(encoding="utf-8")

FONTS = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins")
pdfmetrics.registerFont(TTFont("Pop",   str(FONTS / "Poppins-Regular.ttf")))
pdfmetrics.registerFont(TTFont("PopB",  str(FONTS / "Poppins-Bold.ttf")))
pdfmetrics.registerFont(TTFont("PopSB", str(FONTS / "Poppins-SemiBold.ttf")))

# --- guarda de glifos -------------------------------------------------------------------------
# Poppins NO tiene ★ → ✓ ⚠ ● ▸. Un caracter sin glifo sale como CAJA VACIA y reportlab no dice
# nada: el ★ que marcaba las dinámicas nuevas salió en blanco en el PDF de R34 ya entregado, y
# recién se vio leyendo el texto del PDF. Se sustituye por algo que la fuente sí sepa dibujar y
# se avisa por consola con la lista de lo que faltó.
_CMAP = set(pdfmetrics.getFont("Pop").face.charToGlyph)
_SUST = {"★": "•", "☆": "•", "●": "•", "◆": "•", "■": "•", "▪": "•", "▸": "›",
         "→": "->", "⇒": "=>", "✓": "OK", "✔": "OK", "✗": "×", "✘": "×", "⚠": "(!)"}
_FALTAN = set()


def g(t):
    if not isinstance(t, str):
        return t
    # EL `&` SUELTO SE COME LA LETRA SIGUIENTE. Paragraph de reportlab lee marcado, así que
    # «Q&A» sale «Q&A;»: interpreta `&A` como el arranque de una entidad y la cierra sola. Pasó
    # en el PDF de R41 con las cinco piezas de dualcast, que declaran «Q&A» en el formato.
    # Se escapa sólo el `&` que NO abre una entidad válida — el markup intencional del doc
    # (`<font …>`, `&amp;` ya escrito) tiene que seguir pasando.
    t = re.sub(r"&(?!(?:[A-Za-z]+|#\d+);)", "&amp;", t)
    if t.isascii():
        return t
    out = []
    for ch in t:
        if ch.isascii() or ord(ch) in _CMAP:
            out.append(ch)
        else:
            out.append(_SUST.get(ch, "?")); _FALTAN.add(ch)
    return "".join(out)


INK  = colors.HexColor("#1a1a1a"); MUT = colors.HexColor("#666666")
ACC  = colors.HexColor("#0F6E56"); BG  = colors.HexColor("#F4F1EA")
LINE = colors.HexColor("#DDD8CC")

st_t   = ParagraphStyle("t",   fontName="PopB",  fontSize=22, leading=26, textColor=INK)
st_s   = ParagraphStyle("s",   fontName="Pop",   fontSize=10, leading=14.5, textColor=MUT)
st_h   = ParagraphStyle("h",   fontName="PopB",  fontSize=12.5, leading=16, textColor=INK,
                        spaceBefore=3, spaceAfter=2)
st_h2  = ParagraphStyle("h2",  fontName="PopSB", fontSize=10.5, leading=14, textColor=ACC,
                        spaceBefore=6, spaceAfter=2)
st_b   = ParagraphStyle("b",   fontName="Pop",   fontSize=8.7, leading=12.4, textColor=INK)
st_bs  = ParagraphStyle("bs",  fontName="Pop",   fontSize=8.1, leading=11.4, textColor=INK)
st_tc  = ParagraphStyle("tc",  fontName="Pop",   fontSize=7.5, leading=10, textColor=INK)
st_tcb = ParagraphStyle("tcb", fontName="PopSB", fontSize=7.5, leading=10, textColor=INK)
st_tch = ParagraphStyle("tch", fontName="PopSB", fontSize=7.5, leading=10, textColor=colors.white)
st_note= ParagraphStyle("note",fontName="Pop",   fontSize=7.6, leading=10.6, textColor=MUT)

P  = lambda x, s=st_b: Paragraph(g(x), s)
C  = lambda x, s=st_tc: Paragraph(g(x), s)
CH = lambda x: Paragraph(g(x), st_tch)


def tbl(data, widths):
    t = Table(data, colWidths=widths, repeatRows=1)
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.4, LINE),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
            ("BACKGROUND", (0, 0), (-1, 0), ACC)]
    cmds += [("BACKGROUND", (0, i), (-1, i), BG) for i in range(2, len(data), 2)]
    t.setStyle(TableStyle(cmds)); return t


def rule():
    return Table([[""]], colWidths=[176 * mm], rowHeights=[0.6],
                 style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), LINE)]))


def leer_bloques(md_path, conv=None):
    """{n: [(etiqueta, texto), ...]} desde la PARTE 1 del .md de la renovación.

    `conv` transforma el texto de cada bloque (default `_md`, a tags de ReportLab para el PDF).
    Pasar `conv=lambda x: x` devuelve el texto crudo del .md (lo usa el gemelo)."""
    if conv is None:
        conv = _md
    md = Path(md_path).read_text(encoding="utf-8")
    ini = md.index("# PARTE 1")
    fin = md.index("# PARTE 2") if "# PARTE 2" in md else len(md)
    out = {}
    for sec in re.split(r'^## ', md[ini:fin], flags=re.M)[1:]:
        m = re.match(r'(\d+)', sec.splitlines()[0])
        if not m: continue
        out[int(m.group(1))] = [(a, conv(b.strip())) for a, b in
                                re.findall(r'^`\[([^\]]+)\]`\s*(.+)$', sec, re.M)]
    return out


def _md(t):
    """El markdown del bloque a tags de ReportLab (dualcast: `VO: *pregunta*` y `(solo)`)."""
    t = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', t)
    t = re.sub(r'^VO:', '<font color="#8A8A8A">VO:</font>', t)
    t = re.sub(r'^\(solo\)', '<font color="#8A8A8A">(solo)</font>', t)
    return t


def _pl(t):
    """El markup de ReportLab del CONFIG (no de los bloques) a texto plano/markdown, para el gemelo."""
    t = str(t)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"</?b>", "**", t)
    t = re.sub(r"</?i>", "_", t)
    t = re.sub(r"<font[^>]*>", "", t)
    t = re.sub(r"</font>", "", t)
    t = re.sub(r"<[^>]+>", "", t)
    return t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


# ⛔ EL PDF LLEVA SU GEMELO .md (Leandro, 2026-09-23, memoria `pdf-lleva-gemelo-md`): pdf_reno.py NO
# lo emitía (a diferencia de pdf_auditoria.py::a_md) — se agrega acá, MISMO patrón: sale del MISMO
# config y de los MISMOS bloques leídos del .md de la tanda, así que no puede desincronizarse del
# PDF. `BLOCKS` acá viene SIN convertir a tags de ReportLab (conv=lambda x: x): el gemelo es para
# leer/verificar en una sesión, no para render.
def a_md(cfg, out, BLOCKS_RAW):
    cre = cfg["creativos"]
    L = [f"# {_pl(cfg['titulo'])}", ""]
    if cfg.get("subtitulo"):
        L += [_pl(cfg["subtitulo"]), ""]
    L += [f"> Gemelo del PDF `{out.name}`, generado por `pdf_reno.py` desde el mismo config "
          f"(mismos bloques que lee del .md de la tanda). No se edita a mano: se regenera con el PDF.", ""]

    L += [f"## Los {len(cre)} creativos", "",
          "| # | Público | Base + condimentos | Hook | Archivo | Dur. | Subs |",
          "|---|---|---|---|---|---|---|"]
    for c in cre:
        arch = f"`{c['archivo']}.mp4`" if c.get("archivo") else "—"
        hook = _pl(c["hook"]).replace("\n", " ").replace("|", "\\|")
        L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            c["n"], _pl(c["publico"]), _pl(c["formato"]), hook, arch, _pl(c["dur"]), _pl(c["subs"])))
    L.append("")

    if cfg.get("intro"):
        L += [f"## {_pl(cfg.get('intro_titulo', 'Qué se testea en esta tanda'))}", "",
              _pl(cfg["intro"]), ""]

    for c in cre:
        L += ["---", "", f"## {c['n']} · {_pl(c['publico'])}", "",
              f"**Formato:** {_pl(c['formato'])} · **Duración:** {_pl(c['dur'])} · **Subs:** {_pl(c['subs'])}", ""]
        if c.get("archivo"):
            L += [f"**Archivo:** `{c['archivo']}.mp4`", ""]
        for lab, txt in BLOCKS_RAW.get(int(c["n"]), []):
            L.append(f"`[{lab}]` {txt}")
        if BLOCKS_RAW.get(int(c["n"])):
            L.append("")

    if cfg.get("notas"):
        L += ["---", "", "## Notas de producción", ""]
        for k, v in cfg["notas"]:
            L += [f"**{_pl(k)}.** {_pl(v)}", ""]

    p = out.with_suffix(".md")
    p.write_text("\n".join(L) + "\n", encoding="utf-8")
    return p


def build(cfg):
    base = Path(cfg.get("root", r"C:\Users\user\Downloads\EdicionClaude"))
    md = Path(cfg["md"]);  md = md if md.is_absolute() else base / md
    BLOCKS = leer_bloques(md)
    BLOCKS_RAW = leer_bloques(md, conv=lambda x: x)
    cre = cfg["creativos"]

    S = [P(cfg["titulo"], st_t), P(cfg.get("subtitulo", ""), st_s),
         Spacer(1, 6), rule(), Spacer(1, 8), P("Los %d creativos" % len(cre), st_h2)]

    hay_arch = any(c.get("archivo") for c in cre)
    data = [[CH("#"), CH("Público"), CH("Base + condimentos"),
             CH("Hook" + (" · archivo" if hay_arch else "")), CH("Dur."), CH("Subs")]]
    for c in cre:
        # el nombre del archivo entregado va bajo el hook: es la referencia con la que el cliente
        # busca la pieza en la carpeta, tiene que estar en la tabla y no solo en la ficha
        hk = "“%s”" % c["hook"]
        if c.get("archivo"):
            # el nombre no tiene espacios: si lo dejo wrapear, reportlab lo parte por la mitad de la
            # extensión ("...mujer55.m / p4"). Se corta a mano por el último "_" -> dos líneas limpias.
            a = c["archivo"]
            i = a.rfind("_")
            nom = ("%s<br/>%s.mp4" % (a[:i], a[i + 1:])) if i > 0 else a + ".mp4"
            hk += '<br/><font size="6.2" color="#6B7280">%s</font>' % nom
        data.append([C("<b>%s</b>" % c["n"], st_tcb), C(c["publico"]), C(c["formato"]),
                     C(hk), C(c["dur"]), C(c["subs"])])
    S += [tbl(data, [8 * mm, 38 * mm, 39 * mm, 58 * mm, 13 * mm, 18 * mm]), Spacer(1, 8)]

    if cfg.get("intro"):
        S += [P(cfg.get("intro_titulo", "Qué se testea en esta tanda"), st_h2), P(cfg["intro"], st_b)]
    S += [PageBreak()]

    for c in cre:
        card = [P("%s · %s" % (c["n"], c["publico"]), st_h),
                P("<b>Formato:</b> %s &nbsp;·&nbsp; <b>Duración:</b> %s &nbsp;·&nbsp; <b>Subs:</b> %s"
                  % (c["formato"], c["dur"], c["subs"]), st_bs)]
        if c.get("archivo"):
            card.append(P("<font name='PopSB'>Archivo:</font> %s.mp4" % c["archivo"], st_note))
        card.append(Spacer(1, 3))
        for lab, txt in BLOCKS.get(int(c["n"]), []):
            card.append(Paragraph(g('<font name="PopSB" color="#0F6E56">[%s]</font> %s'
                                    % (lab, re.sub(r'\*\*(.+?)\*\*', r'\1', txt))), st_b))
        S += [KeepTogether(card), Spacer(1, 9)]

    if cfg.get("notas"):
        S += [PageBreak(), P("Notas de producción", st_h)]
        for k, v in cfg["notas"]:
            S += [P("<font name='PopSB'>%s.</font> %s" % (k, v), st_bs), Spacer(1, 4)]

    # EL PDF DE PRESENTACIÓN VA SIEMPRE A DESCARGAS (Leandro, 2026-08-13). Es el único archivo de
    # la tanda que se abre y se manda por fuera del repo, así que vive donde se lo busca — no
    # enterrado en `guiones/RNN-DIA/`. Se fuerza acá y no en cada config: hay quince configs
    # viejos apuntando a la carpeta de su tanda y ninguno hay que tocar.
    out = Path(cfg["out"])
    DESCARGAS = Path.home() / "Downloads"
    if out.parent.resolve() != DESCARGAS.resolve():
        out = DESCARGAS / out.name
    SimpleDocTemplate(str(out), pagesize=A4, leftMargin=17 * mm, rightMargin=17 * mm,
                      topMargin=14 * mm, bottomMargin=14 * mm,
                      title=cfg["titulo"], author="EdicionClaude").build(S)
    print("OK ->", out)
    print("OK ->", a_md(cfg, out, BLOCKS_RAW))
    print("bloques por creativo:", {c["n"]: len(BLOCKS.get(int(c["n"]), [])) for c in cre})
    if _FALTAN:
        print("⚠ Poppins no tiene estos caracteres y se sustituyeron:", " ".join(sorted(_FALTAN)))


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] == "--demo":
        print(__doc__)
    else:
        build(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
