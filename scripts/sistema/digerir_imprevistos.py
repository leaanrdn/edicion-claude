# -*- coding: utf-8 -*-
"""digerir_imprevistos.py — convierte lo ANOTADO en una lista de qué arreglar primero (Leandro 19-10: «los imprevistos y
errores se anotan para mejorar el sistema al menor tiempo posible; las correcciones te MATAN»). Local, 0 tokens.

    python scripts/sistema/digerir_imprevistos.py                 # informe → Downloads/PENDIENTES-SISTEMA.md
    python scripts/sistema/digerir_imprevistos.py --dias 14       # ventana de «reciente» (default 14)
    python scripts/sistema/digerir_imprevistos.py --podar         # lista las filas YA resueltas en motor/gate (no toca nada)
    python scripts/sistema/digerir_imprevistos.py --podar --aplicar   # las mueve a IMPREVISTOS-ARCHIVO.md (copia previa)

Lee: `IMPREVISTOS.md` (síntoma → causa → qué hacer) · `Downloads/ERRORES-EDICION.md` (lo que vio Leandro, columna
«qué falta») · `PLAYGROUND/_pg/UPGRADES-PENDIENTES.md`. Agrupa por TEMA (regex sobre el síntoma, `TEMAS`, el primero que
calza), cuenta cuántas veces y en cuántos días pasó, cuántas lo vio Leandro y cuántas ya tienen arreglo automático
(`RESUELTO`). Puntaje de un tema = filas recientes + 3 × filas recientes que vio Leandro. Puntaje de un pendiente =
el de su tema (+10 si viene de ERRORES-EDICION: es una corrección que ya llegó a Leandro).

PODA (regla de mantenimiento de IMPREVISTOS.md: «cuando el arreglo se vuelve default del motor o gate, la fila pasa al
ARCHIVO»): sólo filas que DICEN que ya están resueltas (`RESUELTO`) y tienen ≥ 7 días (o no tienen fecha). Se copian tal
cual al ARCHIVO bajo su MISMA sección `## §N` (el ranking de `diagnostico_rojo.py` usa la sección), con copia previa en
`_backup-motor/<fecha>-imprevistos/` y verificación: cada fila movida está en el archivo y el total no cambia. Si
IMPREVISTOS.md cambió mientras se procesaba (otra sesión agregó una fila), NO escribe.
"""
import argparse
import datetime as dt
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

E = Path(__file__).resolve().parents[2]
DL = E.parent
IMPREV = E / "IMPREVISTOS.md"
ARCHIVO = E / "IMPREVISTOS-ARCHIVO.md"
ERRORES = DL / "ERRORES-EDICION.md"
UPGRADES = DL / "PLAYGROUND" / "_pg" / "UPGRADES-PENDIENTES.md"
SALIDA = DL / "PENDIENTES-SISTEMA.md"
HOY = dt.date.today()
ANIO = HOY.year

# el PRIMERO que calza gana: los específicos van arriba
TEMAS = {
    "Subtítulo o texto sobre la cara / cabeza": r"(sub|subt[ií]tulo|texto|cartel|caja)[^|]{0,160}(cara|cabeza|cuello|pelo|boca)"
                                                r"|texto_vs_cara|caption_face|sub_vs_cabeza|mv_zonas",
    "Tipografía / letra": r"\bletra\b|fuente|tipograf|poppins|montserrat|serif|kbold",
    "Subtítulos en general (altura, palabras, estilo)":r"subs_vs_guion|palabra|karaoke|rengl[oó]n|sub_un_renglon|subt[ií]tulo|\bsubs?\b",
    "Carteles, cards, inserts, presets": r"cartel|preset|insert|\bcards?\b|overlay|texto en pantalla|destacado|placa",
    "B-roll (elección, duración, bordes, repetidos)": r"b-?roll|cutaway|banco|bordes_broll|plan_broll|elegir_broll|sublingual|3d",
    "Contenido de clips (metáfora, manos, escenas)": r"met[aá]fora|manos?\b|escena|clip|generad|parecid|variedad",
    "Cortes y costuras (corte bug, cuadro intruso)": r"costura|cuadro intruso|corte bug|cuadro_intruso|micro_plano|ancla|\bcorte|\btoma",
    "Split / PIP / recorte de fondo": r"split|\bpip\b|recorte|matte|\brvm\b|\bsam\b|matanyone|croma|verde|rembg",
    "Audio (voz, música, ruido, respiración)": r"audio|\bvoz\b|m[uú]sica|ruido|respir|click|sfx|pitido|\btono\b|\baac\b|volumen|\bdb\b|mudo",
    "Transcripción (Whisper)": r"whisper|transcri",
    "Gemini / Gemma / lectura de frames": r"gemini|gemma|leer_frames|frames?\b|\bocr\b",
    "Máquina (RAM, GPU, disco, cuelgues)": r"\bram\b|memoria|\bgpu\b|cuda|disco|cuelg|colg|timeout|\boom\b|exited|event-loop",
    "Windows / rutas / Python": r"windows|\bruta|path|python|encoding|utf|cp1252|no module|consola|venv|ffmpeg|bash|shell",
    "Estado, cola, costo, sesión del coordinador": r"estado_reno|\bcola\b|costo|checkpoint|_siguiente|token|coordinador|sesi[oó]n|agente",
    "Guión, bloques, fonemas, prompts, PDF": r"gui[oó]n|bloque|fonema|\bpdf\b|qa_reno|qa_tanda|prompt|docx|\bdoc\b",
    "Entrega, Drive, artifact": r"drive|entreg|final claude|artifact|\bzip",
    "Render, luces, transiciones, zoom": r"render|\bfx\b|\bluz\b|luces|transici|whip|zoom|freeze",
    "Referencias / réplica": r"referencia|r[eé]plica",
}
TEMAS_RE = {k: re.compile(v, re.I) for k, v in TEMAS.items()}
OTROS = "Otros"

# la fila DICE que su arreglo ya es automático (motor, default o gate)
#   «ARREGLADO»/«RESUELTO» sólo en MAYÚSCULAS (la marca de la casa): «resuelto como…» en minúscula NO es un arreglo
RESUELTO = re.compile(r"(?-i:ARREGLADO|RESUELTO)|ya es (el )?default|ya es (un )?gate|(gate|control) nuevo"
                      r"|nuevo (gate|control)|✅[^|]{0,40}(gate|default|motor)"
                      r"|(arreglado|resuelto) en el (motor|gate|script)|ya lo (corta|frena|mide|hace) (el|solo)", re.I)
FECHA = re.compile(r"\((\d{1,2})-(\d{1,2})")
VISTO_LEANDRO = re.compile(r"leandro", re.I)


def fecha_de(texto):
    m = FECHA.search(texto[:80])
    if not m:
        return None
    try:
        return dt.date(ANIO, int(m.group(2)), int(m.group(1)))
    except ValueError:
        return None


def tema_de(texto):
    for k, rx in TEMAS_RE.items():
        if rx.search(texto):
            return k
    return OTROS


def es_entrada(l):
    s = l.strip()
    if s.startswith("|---") or re.match(r"^\|\s*s[íi]ntoma\s*\|", s, re.I):
        return False
    return s.startswith("|") or bool(re.match(r"^- \(\d", s))


def leer_imprevistos():
    """[(n.º de línea, sección '§N · …', línea, síntoma)] — tabla y viñetas fechadas."""
    out, sec = [], ""
    for i, l in enumerate(IMPREV.read_text(encoding="utf-8").splitlines(), 1):
        if l.startswith("## "):
            sec = l[3:].strip()
            continue
        if not es_entrada(l):
            continue
        s = l.strip()
        sintoma = [x.strip() for x in s.strip("|").split("|")][0] if s.startswith("|") else s[2:400]
        out.append((i, sec, l, sintoma))
    return out


def leer_errores():
    """[(fecha, sección, n.º, pieza, qué pasó, qué falta)] de ERRORES-EDICION.md."""
    out, sec, fsec = [], "", None
    if not ERRORES.exists():
        return out
    for l in ERRORES.read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            sec = l[3:].strip()
            m = re.match(r"(\d{1,2})-(\d{1,2})", sec)
            fsec = dt.date(ANIO, int(m.group(2)), int(m.group(1))) if m else None
            continue
        if re.match(r"^\|\s*\d+\s*\|", l):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) >= 6:
                out.append((fsec, sec, c[0], c[1], c[2], c[-1]))
    return out


def falta_es_sistema(f):
    low = f.lower()
    if re.fullmatch(r"(—|-|nada.*|ninguno|)", low) or f.startswith("✅"):
        return None
    if re.search(r"leandro|que (lo |la |los )?(escuches|mires|decidas|elijas|confirmes)|confirme|que decidas", low):
        return "leandro"
    return "sistema"


def leer_upgrades():
    out = []
    if not UPGRADES.exists():
        return out
    for l in UPGRADES.read_text(encoding="utf-8").splitlines():
        if l.startswith("|") and not l.startswith("|---") and not l.startswith("| fecha"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) >= 3:
                out.append((c[0], c[1], c[2]))
    return out


def corto(s, n=150):
    s = re.sub(r"\s+", " ", s).replace("|", "/")
    return s if len(s) <= n else s[:n - 1] + "…"


def informe(dias):
    desde = HOY - dt.timedelta(days=dias)
    filas = leer_imprevistos()
    errores = leer_errores()
    st = defaultdict(lambda: Counter())
    ultimo = {}
    for _, _, l, sint in filas:
        t = tema_de(sint)
        f = fecha_de(sint) or fecha_de(l)
        c = st[t]
        c["total"] += 1
        if RESUELTO.search(l):
            c["resuelto"] += 1
        if f and f >= desde:
            c["recientes"] += 1
            c["dias:" + f.isoformat()] += 1
            if VISTO_LEANDRO.search(sint):
                c["leandro_rec"] += 1
            if t not in ultimo or f >= ultimo[t][0]:
                ultimo[t] = (f, sint)
    for f, _, _, _, paso, _ in errores:
        t = tema_de(paso)
        st[t]["errores"] += 1
        if f and f >= desde:
            st[t]["leandro_rec"] += 1
    puntaje = {t: c["recientes"] + 3 * c["leandro_rec"] for t, c in st.items()}

    pend, espera = [], []
    for f, sec, n, pieza, paso, falta in errores:
        k = falta_es_sistema(falta)
        if k == "sistema":
            t = tema_de(paso + " " + falta)
            pend.append((puntaje.get(t, 0) + 10, t, f"ERRORES #{n} ({pieza})", falta, paso))
        elif k == "leandro":
            espera.append((n, pieza, paso, falta))
    for fe, up, resuelve in leer_upgrades():
        t = tema_de(up + " " + resuelve)
        pend.append((puntaje.get(t, 0), t, f"UPGRADE pendiente ({fe})", up, resuelve))
    pend.sort(key=lambda x: -x[0])

    orden = sorted(st, key=lambda t: -puntaje[t])
    L = [f"# Pendientes del sistema — {HOY:%d-%m}",
         "",
         f"Sale de `scripts/sistema/digerir_imprevistos.py` (local, 0 tokens). «Reciente» = últimos {dias} días.",
         "Puntaje = veces que pasó hace poco + 3 × veces que lo viste vos (una corrección tuya pesa triple).",
         "",
         f"Leídas: {len(filas)} filas de IMPREVISTOS · {len(errores)} errores de ERRORES-EDICION · "
         f"{len(leer_upgrades())} upgrades pendientes.",
         "",
         "## 1 · Qué se repite (temas)",
         "",
         "| # | tema | puntaje | veces recientes | días distintos | lo viste vos | total histórico | ya automático | último síntoma |",
         "|---|---|---|---|---|---|---|---|---|"]
    for i, t in enumerate(orden, 1):
        c = st[t]
        ndias = sum(1 for k in c if k.startswith("dias:"))
        u = ultimo.get(t)
        L.append(f"| {i} | {t} | {puntaje[t]} | {c['recientes']} | {ndias} | {c['leandro_rec']} | {c['total']} | "
                 f"{c['resuelto']} | {corto(u[1]) + ' (' + u[0].strftime('%d-%m') + ')' if u else '—'} |")
    L += ["",
          "## 2 · Lista única de mejoras pendientes (de más a menos urgente)",
          "",
          "Las mejoras que quedaron prometidas en «qué falta» de ERRORES-EDICION + los UPGRADES PENDIENTES del "
          "PLAYGROUND, ordenadas por el puntaje de su tema. Se hacen en el PLAYGROUND y pasan al sistema con tu «pasalo».",
          "",
          "| # | puntaje | tema | de dónde | qué falta | qué pasó |",
          "|---|---|---|---|---|---|"]
    for i, (p, t, ori, falta, paso) in enumerate(pend, 1):
        L.append(f"| {i} | {p} | {t} | {ori} | {corto(falta, 200)} | {corto(paso, 160)} |")
    L += ["",
          "## 3 · Esperan una respuesta tuya",
          "",
          "| ERRORES # | pieza | qué pasó | qué falta |",
          "|---|---|---|---|"]
    for n, pieza, paso, falta in espera:
        L.append(f"| {n} | {pieza} | {corto(paso, 160)} | {corto(falta, 160)} |")
    SALIDA.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"informe → {SALIDA}")
    print(f"temas: {len(orden)} · pendientes de sistema: {len(pend)} · esperan a Leandro: {len(espera)}")
    for i, t in enumerate(orden[:5], 1):
        print(f"  {i}. {t}: puntaje {puntaje[t]} ({st[t]['recientes']} recientes, {st[t]['leandro_rec']} vistos por Leandro)")


def podar(aplicar):
    limite = HOY - dt.timedelta(days=7)
    mtime0 = IMPREV.stat().st_mtime_ns
    texto = IMPREV.read_text(encoding="utf-8")
    lineas = texto.splitlines()
    mover = []   # (índice 0-based, sección, línea)
    sec = ""
    for i, l in enumerate(lineas):
        if l.startswith("## "):
            sec = l[3:].strip()
            continue
        if not sec or not es_entrada(l) or not RESUELTO.search(l):
            continue   # sin sección «§N» no se mueve (el ranking de diagnostico_rojo.py la usa)
        sig = lineas[i + 1] if i + 1 < len(lineas) else ""
        if not l.startswith("|") and sig.startswith((" ", "\t")) and sig.strip():
            continue   # viñeta con renglones de continuación: no se parte
        f = fecha_de(l.strip("|- "))
        if f and f > limite:
            continue
        mover.append((i, sec, l))
    total0 = sum(1 for l in lineas if es_entrada(l))
    peso = sum(len(l.encode("utf-8")) + 1 for _, _, l in mover)
    print(f"filas resueltas en motor/gate con ≥ 7 días: {len(mover)} de {total0} ({peso / 1024:.0f} KB de "
          f"{len(texto.encode('utf-8')) / 1024:.0f} KB)")
    for _, s, l in mover[:8]:
        print(f"  · [{s[:20]}] {corto(l.strip('|- '), 120)}")
    if not aplicar or not mover:
        if mover:
            print("(no se tocó nada: agregar --aplicar para moverlas)")
        return
    # copia previa
    bk = E / "_backup-motor" / f"{HOY:%Y-%m-%d}-imprevistos"
    bk.mkdir(parents=True, exist_ok=True)
    shutil.copy2(IMPREV, bk / IMPREV.name)
    shutil.copy2(ARCHIVO, bk / ARCHIVO.name)
    # archivo: un bloque por sección de origen, con su MISMO «## §N» (lo usa el ranking de diagnostico_rojo.py)
    por_sec = defaultdict(list)
    for _, s, l in mover:
        por_sec[s].append(l)
    agregado = [""]
    for s, ls in por_sec.items():
        agregado += [f"## {s} — poda {HOY:%d-%m} (digerir_imprevistos.py: ya resueltas en motor/gate)", ""]
        tabla = [l for l in ls if l.lstrip().startswith("|")]
        vinetas = [l for l in ls if not l.lstrip().startswith("|")]
        if tabla:
            agregado += ["| síntoma | causa | qué hacer |", "|---|---|---|"] + tabla + [""]
        if vinetas:
            agregado += vinetas + [""]
    quitar = {i for i, _, _ in mover}
    nuevo = [l for i, l in enumerate(lineas) if i not in quitar]
    arch_txt = ARCHIVO.read_text(encoding="utf-8").rstrip("\n") + "\n" + "\n".join(agregado)
    # verificación ANTES de escribir
    total1 = sum(1 for l in nuevo if es_entrada(l))
    assert total1 + len(mover) == total0, f"cuenta no cierra: {total1} + {len(mover)} ≠ {total0}"
    assert all(l in arch_txt for _, _, l in mover), "una fila movida no está en el archivo"
    if IMPREV.stat().st_mtime_ns != mtime0:
        sys.exit("IMPREVISTOS.md cambió mientras se procesaba (otra sesión): no se escribió nada. Volver a correr.")
    ARCHIVO.write_text(arch_txt, encoding="utf-8")
    IMPREV.write_text("\n".join(nuevo) + ("\n" if texto.endswith("\n") else ""), encoding="utf-8")
    print(f"movidas {len(mover)} filas → {ARCHIVO.name} · copia previa en {bk}")
    print(f"IMPREVISTOS.md: {len(texto.encode('utf-8')) / 1024:.0f} KB → {IMPREV.stat().st_size / 1024:.0f} KB")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dias", type=int, default=14)
    ap.add_argument("--podar", action="store_true")
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    if a.podar:
        podar(a.aplicar)
    else:
        informe(a.dias)


if __name__ == "__main__":
    main()
