# -*- coding: utf-8 -*-
"""diagnostico_rojo.py — el ÚLTIMO rojo de una pieza + las filas de IMPREVISTOS.md que lo explican, sin tokens.

    python scripts/verificar/diagnostico_rojo.py <TANDA> <pieza> [--paso <paso de editar.py>]

Escribe `<pieza>/edit/_ROJO.md` (≤ 15 líneas) y lo imprime:
    gate · qué dijo (las líneas que fallan) · 1-3 filas de IMPREVISTOS.md (n.º de línea, ~300 car.) · comando
    sugerido (si la fila trae uno entre backticks) · otros rojos de la pieza.

⛔ POR QUÉ (04-10, medido en R68): los agentes `editor` gastaron ~22 M tokens leyendo `Downloads/<T>/_logs/` y
grepeando IMPREVISTOS.md para entender por qué un paso salió rojo. Esto es local: `editar.py` lo llama solo cuando
un paso termina en rojo; el agente lee `_ROJO.md` y no los logs.

DE DÓNDE SACA EL ROJO
  · `<T>/_logs/<script>.log` (los escribe `editar.py`, uno por SCRIPT y de TODA la tanda: cada corrida empieza con
    una línea «$ <comando>»). Se toma, por log, el ÚLTIMO bloque cuyo comando nombra la pieza (carpeta `adN` o el
    nombre del entregable) — `build.log` mezcla piezas de agentes en paralelo (IMPREVISTOS §2).
  · `<T>/_logs/<pieza>_cierre/<control>.log` (los escribe `cierre_pieza.py`, uno por control). El estado de cada
    control sale de la TABLA del último `cierre_pieza.log` de la pieza: un control ACEPTADO se marca así y pierde
    prioridad contra un rojo de verdad.
  · `--paso X` limita a los scripts que corre ese paso (si ahí no hay rojo, mira todos).

CÓMO RANKEA IMPREVISTOS.md: filas de tabla y viñetas; puntaje = Σ idf de las palabras del error que aparecen en la
fila (raíz de 6 letras), ×3 el nombre del gate y la excepción, +3 si la salida cita «IMPREVISTOS.md §N» y la fila es
de §N, +2 si la fila nombra esta pieza (`R68-ad6`). Sin Claude ni Gemini.
Sale 0 siempre que pudo diagnosticar (o no encontró rojo); 2 si no encuentra tanda/pieza.
"""
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

EDIC = Path(__file__).resolve().parents[2]
IMPREV = EDIC / "IMPREVISTOS.md"
ARCHIVO = EDIC / "IMPREVISTOS-ARCHIVO.md"
MAX_LINEAS = 14   # + la línea «(→ _ROJO.md)» = 15 en la consola de editar.py

# paso de editar.py → stems de los scripts que corre (el log se llama como el script)
PASO_LOGS = {
    "transcribir": ["transcribir"],
    "qa_clips": ["qa_clips_generados"],
    "job": ["armar_job", "transcribir_vo"],
    "anclar": ["anclar_bloques"],
    "build": ["build", "split_aroll", "build_av"],
    "qa_build": ["qa_cortes", "fin_de_toma", "inicio_de_toma", "intentos_repetidos", "aire_bloques", "voz_recortada",
                 "qa_orden_bloques", "qa_subs_guion"],
    "subs": ["subs", "ugc_dinamico", "render_ugc", "subs_zona"],
    "qa_subs": ["qa_contraste_render", "subs_vs_guion"],
    "cartel": ["cartel_auto", "rotulo_dia", "texto_pantalla"],
    "fx": ["fx_pass"],
    "qa_final": ["qa_final_video", "qa_caption_face"],   # 02-11: cortes_al_compas salió del cierre (sigue el guard de abajo)
    "cierre": ["cierre_pieza", "edicion_vs_referencia", "@cierre"],
    # 11-10: `etapa_pieza.py` (controles del cierre antes de subs/fx); su detalle vive en <pieza>_etapa_<x>/
    "etapa": ["etapa_pieza", "@etapa"],
}
ALIAS = {"cortes": "qa_build", "contraste": "qa_subs"}

FALLA = re.compile(r"!!|\bROJO\b|Traceback|\b\w*(Error|Exception)\b|MUERDE|CHASQUIDO|CONGELADO|"
                   r"CUADRO INTRUSO|CAPTION SOBRE|EN PLENA VOZ")
DETALLE = re.compile(r"\bLARGO\b|\bCORTO\b|colgando|fuera de (banda|rango)|muerde|bajo el piso|< ?\d+ ?%|"
                     r"\bfalta|no existe|no encuentro", re.I)
EXCEPCION = re.compile(r"\b(\w+(?:Error|Exception))\b")
CITA_SECCION = re.compile(r"IMPREVISTOS(?:\.md)?\s*§\s*(\d+)")
TABLA_CIERRE = re.compile(r"^\s*(!!|~~|✓|··)\s+(\S+)\s+(OK|ROJO|ACEPTADO|SIN DATOS)\b")
CMD = re.compile(r"`([^`\n]{6,200})`")
STOP = set("""
porque cuando donde desde hasta entre sobre antes despues mientras tambien siempre nunca ningun ninguna alguna algun
tiene tienen tenia estan estaba puede pueden quedo queda quedan salio sale salen mismo misma mismos mismas otros otras
otro otra cada todos todas todo toda solo sólo pieza piezas tanda corre corrio correr linea lineas este esta estos
estas esto ellos ellas nada menos medido medida control controles python program files users downloads user edicionclaude
scripts verificar declarado declarada aceptado aceptados sesion siguiente encontrado edicion json""".split())
# frase en MAYÚSCULAS de la salida («COLA CERO», «CUADRO INTRUSO»): si la fila la trae tal cual, es casi seguro ésa
FRASE_MAYUS = re.compile(r"\b[A-ZÁÉÍÓÚÑ]{3,}(?: [A-ZÁÉÍÓÚÑ]{3,})+\b")


def sin_tildes(t):
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()


def raiz(w):
    return w if "_" in w else w[:6]


def palabras(t):
    return {raiz(w) for w in re.findall(r"[a-z][a-z0-9_]{3,}", sin_tildes(t)) if w not in STOP}


def tanda_dir(t):
    p = Path(t)
    if p.is_absolute() and p.is_dir():
        return p
    for base in (Path.cwd(), EDIC, Path.home() / "Downloads"):
        if (base / t).is_dir():
            return (base / t).resolve()
    return None


def nombres_pieza(tdir, folder):
    """La carpeta + el nombre del entregable (`pieza` en _edicion.json), para reconocer la pieza en un comando."""
    out = {folder}
    try:
        ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8"))
        v = (ed.get(folder) or {}).get("pieza")
        if isinstance(v, str) and v.strip():
            out.add(v.strip())
    except Exception:  # noqa: BLE001
        pass
    return out


def nombra(cmd, nombres):
    return any(re.search(rf"(?<![\w]){re.escape(n)}(?![\w])", cmd) for n in nombres)


class Bloque:
    def __init__(self, label, texto, mtime, log, cmd=""):
        self.label, self.texto, self.mtime, self.log, self.cmd = label, texto, mtime, log, cmd
        self.aceptado = False

    def lineas_falla(self):
        ls = [l.rstrip() for l in self.texto.splitlines() if l.strip() and not l.startswith("$ ")]
        tb = [i for i, l in enumerate(ls) if l.startswith("Traceback")]
        out = []
        if tb:   # la excepción es la última línea no indentada después del Traceback
            exc = [l for l in ls[tb[-1] + 1:] if l and not l.startswith(" ")]
            out.append(("Traceback → " + exc[-1]) if exc else "Traceback (sin mensaje)")
            fil = [l.strip() for l in ls[tb[-1] + 1:] if l.strip().startswith("File ")]
            if fil:
                out.append(fil[-1])
        out += [l.strip() for l in ls if FALLA.search(l) and not l.startswith("Traceback")]
        out += [l.strip() for l in ls if DETALLE.search(l) and not FALLA.search(l)]
        vistos, res = set(), []
        for l in out:
            if l not in vistos and not any(l in v for v in res):
                vistos.add(l)
                res.append(l)
        return res

    def es_rojo(self):
        # 24-10 (X12): «NO APLICA» (p. ej. cortes_al_compas sin música) y el AVISO de cortes_al_compas (decisión 27-09) no son rojo:
        # antes un «!!» de ese log hacía culpable a un gate que el cierre da por verde/aceptado. 02-11: salió del cierre, pero
        # el guard queda — los logs viejos (y `editar.py` mientras lo siga corriendo en qa_final) traen cortes_al_compas.log.
        if "Traceback" not in self.texto and (self.label == "cortes_al_compas" or re.search(r"\bNO APLICA\b", self.texto)):
            return False
        return bool(FALLA.search(self.texto))


def bloques_de_log(log, nombres):
    """El último bloque de ese log cuyo comando nombra la pieza."""
    try:
        txt = log.read_text(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        return None
    partes = re.split(r"(?m)^(?=\$ )", txt)
    for p in reversed(partes):
        cab = p.split("\n", 1)[0]
        if cab.startswith("$ ") and nombra(cab, nombres):
            return Bloque(log.stem, p, log.stat().st_mtime, log, cab[2:])
    return None


def tabla_cierre(tdir, nombres):
    """{control: estado} del último cierre_pieza.log de la pieza (para saber qué está ACEPTADO)."""
    b = bloques_de_log(tdir / "_logs" / "cierre_pieza.log", nombres)
    est = {}
    if b:
        for l in b.texto.splitlines():
            m = TABLA_CIERRE.match(l)
            if m:
                est[m.group(2)] = m.group(3)
    return est


def candidatos(tdir, folder, nombres, stems):
    logs = tdir / "_logs"
    out = []
    if not logs.is_dir():
        return out
    for log in logs.glob("*.log"):
        if stems is not None and log.stem not in stems:
            continue
        if log.stem == "cierre_pieza":
            continue   # su detalle vive en <pieza>_cierre/ (abajo)
        b = bloques_de_log(log, nombres)
        if b:
            out.append(b)
    cdir = logs / f"{folder}_cierre"
    if cdir.is_dir() and (stems is None or "@cierre" in stems):
        est = tabla_cierre(tdir, nombres)
        for log in cdir.glob("*.log"):
            try:
                txt = log.read_text(encoding="utf-8", errors="replace")
            except Exception:  # noqa: BLE001
                continue
            label = log.stem
            for k, v in est.items():   # «capa_vs_persona(cartel)» → capa_vs_persona_cartel.log
                if k.replace("(", "_").replace(")", "") == label or (label.endswith("_vo") and k == label[:-3]):
                    label = k
                    b = Bloque(label, txt, log.stat().st_mtime, log, txt.split("\n", 1)[0][2:])
                    b.aceptado = v == "ACEPTADO"
                    if v == "OK":
                        b = None
                    break
            else:
                b = Bloque(label, txt, log.stat().st_mtime, log, txt.split("\n", 1)[0][2:])
            if b:
                out.append(b)
    # 11-10: la ETAPA más nueva (av o texto) — sólo sus controles en rojo (el log por control dice «!!»/ROJO)
    if stems is None or "@etapa" in stems:
        eds = [x for x in (logs / f"{folder}_etapa_av", logs / f"{folder}_etapa_texto") if x.is_dir()]
        if eds:
            ed = max(eds, key=lambda x: max((f.stat().st_mtime for f in x.glob("*.log")), default=0))
            try:
                est_e = json.loads((ed / "_estado.json").read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001
                est_e = {}
            for log in ed.glob("*.log"):
                if est_e and est_e.get(log.stem, est_e.get(log.stem[:-3] if log.stem.endswith("_vo") else "")) != "ROJO":
                    continue      # verde / declarado / no corrió en esta etapa
                try:
                    txt = log.read_text(encoding="utf-8", errors="replace")
                except Exception:  # noqa: BLE001
                    continue
                out.append(Bloque(log.stem, txt, log.stat().st_mtime, log, txt.split("\n", 1)[0][2:]))
    rojos = [b for b in out if b.es_rojo()]
    # mismo gate por dos vías (editar.py y cierre_pieza.py): queda el más nuevo
    por = {}
    for b in rojos:
        if b.label not in por or b.mtime > por[b.label].mtime:
            por[b.label] = b
    return sorted(por.values(), key=lambda b: (not b.aceptado, b.mtime), reverse=True)


def filas_imprevistos():
    # + las filas que `digerir_imprevistos.py --podar` pasó al ARCHIVO (ya resueltas en motor/gate, con su misma «## §N»):
    #   el ranking ve las MISMAS filas que antes de la poda (19-10); el resto del ARCHIVO sigue afuera, como siempre
    return _filas(IMPREV) + _filas(ARCHIVO, solo_poda=True)


def _filas(path, solo_poda=False):
    filas, sec, dentro = [], "", not solo_poda
    try:
        txt = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:  # noqa: BLE001
        return filas
    for i, l in enumerate(txt, 1):
        if solo_poda and l.startswith("## "):
            dentro = "digerir_imprevistos" in l
        m = re.match(r"^##\s*§\s*(\d+)", l)
        if m:
            sec = m.group(1)
            continue
        if not dentro:
            continue
        i = i if not solo_poda else f"ARCHIVO:{i}"
        s = l.strip()
        if s.startswith("|---") or re.match(r"^\|\s*s[íi]ntoma\s*\|", s, re.I):
            continue
        if (s.startswith("|") or s.startswith("- ")) and len(s) > 80:
            filas.append((i, sec, s))
    return filas


def rankear(bloque, falla, tanda, folder, filas):
    texto = " ".join(falla)
    kw = palabras(texto) | palabras(bloque.label)
    fuertes = {raiz(sin_tildes(bloque.label))} | {raiz(sin_tildes(e)) for e in EXCEPCION.findall(texto)}
    secs = set(CITA_SECCION.findall(bloque.texto))
    pieza_tag = sin_tildes(f"{Path(tanda).name}-{folder}")
    frases = {sin_tildes(f) for f in FRASE_MAYUS.findall(texto) if "ROJO" not in f}
    toks = [palabras(f[2]) for f in filas]
    n = len(filas) or 1
    df = {}
    for t in toks:
        for w in t & (kw | fuertes):
            df[w] = df.get(w, 0) + 1
    largo_medio = (sum(len(t) for t in toks) / len(toks)) if toks else 1
    res = []
    for (ln, sec, s), t in zip(filas, toks):
        low = sin_tildes(s)
        sc = 0.0
        for w in (kw | fuertes) & t:
            sc += math.log((n + 1) / (df.get(w, 0) + 1)) * (3 if w in fuertes else 1)
        sc /= 0.5 + 0.5 * len(t) / largo_medio   # una fila LARGA junta palabras por azar (BM25)
        n_frases = sum(1 for f in frases if f in low)
        if not (fuertes & t) and sec not in secs and not n_frases and pieza_tag not in low:
            sc *= 0.5   # una fila que no nombra el gate, la sección citada, la frase ni la pieza pesa la mitad
        if sec in secs:
            sc += 3
        if pieza_tag in low:
            sc += 2
        sc += 6 * n_frases
        if sc > 0:
            res.append((sc, ln, s))
    res.sort(key=lambda x: -x[0])
    return res[:3]


def comando_de(s):
    for c in CMD.findall(s):
        c = c.strip()
        # un COMANDO de verdad: un script .py con argumentos (no «ffmpeg astats» ni un nombre suelto)
        if re.search(r"\.py\s+\S", c) or c.startswith("python "):
            return c
    return None


def recortar(s, n=300):
    s = re.sub(r"\s+", " ", s)
    return s if len(s) <= n else s[:n - 1] + "…"


def main(argv):
    pos = [a for a in argv if not a.startswith("--")]
    paso = None
    if "--paso" in argv:
        i = argv.index("--paso")
        paso = argv[i + 1] if i + 1 < len(argv) else None
        pos = [a for a in pos if a != paso]
    if len(pos) < 2:
        print(__doc__)
        return 2
    tdir = tanda_dir(pos[0])
    if not tdir:
        print(f"!! no encuentro la tanda «{pos[0]}»")
        return 2
    folder = pos[1]
    pdir = tdir / folder
    if not pdir.is_dir():
        print(f"!! no encuentro la pieza «{folder}» en {tdir}")
        return 2
    paso = ALIAS.get(paso, paso)
    nombres = nombres_pieza(tdir, folder)

    stems = set(PASO_LOGS.get(paso, [])) if paso else None
    rojos = candidatos(tdir, folder, nombres, stems) if stems else []
    if not rojos:
        rojos = candidatos(tdir, folder, nombres, None)
    if not rojos:
        print(f"-- diagnostico_rojo {tdir.name}/{folder}: sin rojo en {tdir / '_logs'} para esta pieza")
        return 0

    b = rojos[0]
    falla = b.lineas_falla()
    filas = rankear(b, falla, tdir.name, folder, filas_imprevistos())
    out = [f"# ROJO · {tdir.name}/{folder} · {b.label}" + (" (ACEPTADO en el último cierre)" if b.aceptado else "")
           + (f" · paso {paso}" if paso else "")]
    out.append(f"log: {b.log}")
    out.append("qué dijo:")
    for l in falla[:4]:
        out.append(f"  {recortar(l, 220)}")
    if filas:
        out.append("IMPREVISTOS.md (línea · fila; «ARCHIVO:N» = IMPREVISTOS-ARCHIVO.md):")
        for sc, ln, s in filas:
            out.append(f"  L{ln} · {recortar(s)}")
        cmd = next(((ln, c) for _, ln, s in filas for c in [comando_de(s)] if c), None)
        if cmd:
            out.append(f"comando sugerido (L{cmd[0]}): `{cmd[1]}`")
    else:
        out.append("IMPREVISTOS.md: ninguna fila coincide — buscar en IMPREVISTOS-ARCHIVO.md; si no está, agregar la fila.")
    otros = [r.label + (" (aceptado)" if r.aceptado else "") for r in rojos[1:]]
    if otros:
        out.append("otros rojos de la pieza: " + ", ".join(otros[:8]))
    out = out[:MAX_LINEAS]

    edit = pdir / "edit"
    dest = (edit if edit.is_dir() else pdir) / "_ROJO.md"
    try:
        dest.write_text("\n".join(out) + "\n", encoding="utf-8")
        print("\n".join(out))
        print(f"(→ {dest})")
    except Exception as e:  # noqa: BLE001
        print("\n".join(out))
        print(f"⚠ no pude escribir {dest}: {e}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as e:  # noqa: BLE001  ⛔ un diagnóstico roto nunca frena la edición
        print(f"⚠ diagnostico_rojo falló: {type(e).__name__}: {e}")
        sys.exit(0)
