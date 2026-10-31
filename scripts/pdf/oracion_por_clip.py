"""Leandro 30-10: en el doc de prompts de Flow, cada clip lleva la ORACIÓN del hook donde va, con las palabras
del tramo (donde aparece el clip) en DORADO. Reescribe el .md (idempotente: borra las líneas `<p class="oracion">`
viejas y las vuelve a poner) — así el .md gemelo y el PDF dicen lo mismo. Lo llama solo `prompts_md_a_pdf.py`.

Fuente del texto: `<proyecto>/adN/_tomas.json` (los tramos HOOK, `txt` = guión). El proyecto sale del renglón
«Cómo guardar: … `Downloads/FOUNDER/<PROYECTO>/adN/broll/`» o de `--proyecto`.
La cita «…» de la tabla (columna «tramo en el hook») es lo que va en dorado; si aparece 2 veces en el hook, gana
la más cercana a su tiempo. Las filas de STOCK (sin sección propia) van todas debajo de su tabla.
Uso: python scripts/pdf/oracion_por_clip.py <doc.md> [--proyecto <carpeta>]
"""
import argparse
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

DORADO = "#B8860B"
MARCA = '<p class="oracion">'
DOWNLOADS = Path(__file__).resolve().parents[3]
FILA = re.compile(r"^\|\s*(?:(\w+)\s*\|\s*)?(ad\d)\s*\|.*?([\d,]+)\s*→\s*([\d,]+)\s*«(.+?)»")


def _norm(s):
    """minúsculas sin tildes ni puntuación + el índice original de cada letra (para volver al texto)."""
    out, idx = [], []
    for i, ch in enumerate(s):
        c = unicodedata.normalize("NFD", ch.lower())[0]
        if c.isalnum():
            out.append(c)
            idx.append(i)
        elif out and out[-1] != " ":
            out.append(" ")
            idx.append(i)
    return "".join(out), idx


def _hook(proyecto, ad):
    f = proyecto / ad / "_tomas.json"
    if not f.exists():
        return None, 0.0
    d = json.loads(f.read_text(encoding="utf-8"))
    tr = [t for t in d.get("tramos", []) if t.get("etq", "HOOK").upper().startswith("HOOK")] or d.get("tramos", [])
    return " ".join(t["txt"].strip() for t in tr), sum(t["fin"] - t["ini"] for t in tr)


# 30-10: fin de oración = puntuación + (comilla/paréntesis) + ESPACIO o fin del texto. Así un punto entre dígitos
# («5.000», «1.500») o pegado a una letra («mentra.com») no corta; tampoco el punto de una abreviatura («Dr.»).
_FIN = re.compile(r"[.?!…]+[\"'»”)\]]*(?=\s|$)\s*")
ABREV = set("dr dra drs dras sr sra sres sras srta lic ing prof profa arq gral av nro num tel pag aprox vs ej p".split())


def cortes(txt):
    """posiciones (fin del espacio) donde termina cada oración de `txt`."""
    out = []
    for m in _FIN.finditer(txt):
        if m.group().rstrip() == ".":
            w = re.search(r"(\w+)$", txt[:m.start()])
            if w and _norm(w.group(1))[0] in ABREV:
                continue
        out.append(m.end())
    return out


def oracion(txt, dur, cita, t0):
    """HTML de la(s) oración(es) del hook que contienen la cita, con la cita en dorado. None si no la encuentra."""
    n, idx = _norm(txt)
    q = _norm(cita)[0].strip()
    if not q:
        return None
    hits = [m.start() for m in re.finditer(re.escape(q), n)]
    if not hits:
        return None
    esperado = (t0 / dur * len(n)) if dur else 0
    a = min(hits, key=lambda h: abs(h - esperado))
    ini, fin = idx[a], idx[a + len(q) - 1] + 1
    cs = cortes(txt)
    o_ini = max([c for c in cs if c <= ini] or [0])
    o_fin = min([c for c in cs if c >= fin] or [len(txt)])
    e = html.escape
    return (e(txt[o_ini:ini]) + f"<b style='color:{DORADO}'>{e(txt[ini:fin])}</b>" + e(txt[fin:o_fin])).strip()


SINTOMA = re.compile(r"\b(zumbido|pitido|tinnitus|acufeno)s?( en el oido)?\b")
RELLENO = set("el la los las un una y o con ese esa este esta de del en tu te le que a al se lo".split())


def _solo_sintoma(cita):
    """la cita es sólo «(con/ese/el) zumbido en el oído» → ancla al síntoma (sin nada propio del hook)."""
    n = _norm(cita)[0]
    if not SINTOMA.search(n):
        return False
    resto = [w for w in SINTOMA.sub(" ", n).split() if w not in RELLENO]
    return not resto


def _linea(cuerpo, quien=""):
    return f"{MARCA}<span style='color:#888'>Oración{quien}:</span> {cuerpo}</p>"


def aplicar(md, proyecto=None):
    # 1) sacar lo puesto antes (y el renglón vacío que se agregó con cada una)
    limpio = []
    for ln in md.read_text(encoding="utf-8").split("\n"):
        if ln.startswith(MARCA):
            if limpio and limpio[-1] == "":
                limpio.pop()
            continue
        limpio.append(ln)
    if proyecto is None:
        m = re.search(r"Downloads/FOUNDER/([^/`]+)/adN/", "\n".join(limpio))
        if not m:
            sys.exit("no encontré el proyecto en el doc (renglón «Cómo guardar») → pasar --proyecto")
        proyecto = DOWNLOADS / "FOUNDER" / m.group(1)
    proyecto = Path(proyecto)
    # 2) cada fila de tabla → su oración; los clips con sección (## n · adN ·) la llevan debajo del título
    clips, faltan, citas = {}, [], []
    out, en_stock, pend = [], False, []
    for ln in limpio:
        if pend and not ln.startswith("|"):   # terminó la tabla de STOCK: sus oraciones debajo
            for p in pend:
                out += ["", p]
            if ln != "":
                out.append("")
            pend = []
        out.append(ln)
        m = FILA.match(ln)
        if m:
            n, ad, t0, _t1, cita = m.groups()
            citas.append((n or f"stock {ad}", cita))
            txt, dur = _hook(proyecto, ad)
            o = oracion(txt, dur, cita, float(t0.replace(",", "."))) if txt else None
            if o is None:
                faltan.append(f"{n or 'stock'} {ad} «{cita}»")
            elif en_stock:
                pend.append(_linea(o, f" ({ad}, stock)"))
            if n and not en_stock:
                clips[n] = o
            continue
        if ln.startswith("## "):
            en_stock = "STOCK" in ln.upper()
            h = re.match(r"##\s+(\w+)\s*·", ln)
            if h and clips.get(h.group(1)):
                out += ["", _linea(clips[h.group(1)])]
    for p in pend:
        out += ["", p]
    md.write_text("\n".join(out), encoding="utf-8")
    # Leandro 30-10 «ES IMPORTANTÍSIMO»: ≤1 clip por renovada anclado SÓLO a la frase del síntoma
    sintoma = [f"{n} «{c}»" for n, c in citas if _solo_sintoma(c)]
    if len(sintoma) > 1:
        faltan.append(f"ANCLA AL SÍNTOMA ×{len(sintoma)} (≤1, BROLL § Posición): " + " · ".join(sintoma))
    return len([c for c in clips.values() if c]), faltan


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--proyecto")
    a = ap.parse_args()
    puestos, faltan = aplicar(Path(a.md).resolve(), a.proyecto)
    print(f"oraciones puestas: {puestos} clips" + "".join(f"\n  ⚠ {f}" for f in faltan))
