# -*- coding: utf-8 -*-
"""Poda el HISTORIAL de correcciones: skills (> 14 días) y recordatorio (> 25 días) → reglas/_archivo/.

    python scripts/sistema/podar_historial.py            (seco: cuánto se archivaría)
    python scripts/sistema/podar_historial.py --aplicar  [--hoy AAAA-MM-DD] [--base DIR] [--skills-dir DIR]

Por qué (24-11, auditoría de reglas, Leandro «sí» a las preguntas 2 y 3): «## Correcciones recientes» pesaba
≈370 KB en las skills (132 de 196 KB en `renovacion`) y se cargaba entero en cada invocación; `reglas_recientes.md`
tenía 125 KB y el recordatorio sólo muestra 4 viñetas. La regla vive en `reglas/<TAREA>.md`; acá sólo queda lo
reciente como puntero. Lo archivado NO se pierde: `reglas/_archivo/correcciones-skills/<skill>.md` y
`reglas/_archivo/reglas-recientes.md` (la más nueva arriba dentro de cada tanda archivada).
Lo usa también `asentar_regla.py` cada vez que escribe (así el historial no vuelve a crecer).
"""
import argparse
import re
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DIAS_SKILL = 14
DIAS_RECORDATORIO = 25
TITULO = "## Correcciones recientes"
RE_SKILL = re.compile(r"^- .{0,12}?\*\*(\d{1,2})-(\d{1,2})")      # «- **21-10** …» / «- ⛔⛔ **08-10 — …»
RE_RECORD = re.compile(r"^- \((\d{1,2})-(\d{1,2})\)")              # «- (04-10) …»


def fecha_de(dd, mm, hoy):
    """dd-mm sin año → la fecha más reciente que no sea futura (11-2026: «05-12» = 05-12-2025)."""
    try:
        f = date(hoy.year, int(mm), int(dd))
    except ValueError:
        return None
    return f if f <= hoy + timedelta(days=1) else date(hoy.year - 1, int(mm), int(dd))


def _bloques(lineas):
    """Agrupa viñetas «- …» con sus renglones de continuación (sangría o vacíos intermedios)."""
    bloques, actual = [], None
    for ln in lineas:
        if ln.startswith("- "):
            actual = [ln]
            bloques.append(actual)
        elif actual is not None and ln.strip() and ln[:1] in " \t":
            actual.append(ln)
        else:
            bloques.append([ln])
            actual = None
    return bloques


def _podar_lineas(lineas, regex, limite, hoy):
    quedan, viejas = [], []
    for b in _bloques(lineas):
        m = regex.match(b[0]) if b[0].startswith("- ") else None
        f = fecha_de(m.group(1), m.group(2), hoy) if m else None
        (viejas if f and f < limite else quedan).extend(b)   # sin fecha legible → queda (seguro)
    return quedan, viejas


def podar_skill(texto, hoy, dias=DIAS_SKILL):
    """→ (texto nuevo, renglones archivados). Sólo toca la sección «## Correcciones recientes»."""
    lineas = texto.split("\n")
    i = next((k for k, ln in enumerate(lineas) if ln.strip() == TITULO), -1)
    if i < 0:
        return texto, []
    j = next((k for k in range(i + 1, len(lineas)) if lineas[k].startswith("## ")), len(lineas))
    quedan, viejas = _podar_lineas(lineas[i + 1:j], RE_SKILL, hoy - timedelta(days=dias), hoy)
    if not viejas:
        return texto, []
    nota = f"_(historial anterior a {dias} días → `reglas/_archivo/correcciones-skills/`; la regla vive en `reglas/`)_"
    cuerpo = [ln for ln in quedan if ln.strip() and not ln.startswith("_(historial anterior")]
    nuevo = lineas[:i + 1] + ["", nota, ""] + cuerpo + [""] + lineas[j:]
    return "\n".join(nuevo), viejas


def podar_recordatorio(texto, hoy, dias=DIAS_RECORDATORIO):
    lineas = texto.split("\n")
    quedan, viejas = _podar_lineas(lineas, RE_RECORD, hoy - timedelta(days=dias), hoy)
    return ("\n".join(quedan), viejas) if viejas else (texto, [])


def archivar(destino, renglones, encabezado):
    """Agrega una tanda archivada al FINAL del archivo (crea carpeta y archivo si faltan)."""
    if not renglones:
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    previo = destino.read_text(encoding="utf-8") if destino.exists() else \
        f"# Archivo — {encabezado}\n\nHistorial podado por `scripts/sistema/podar_historial.py`. NO es regla vigente: " \
        f"la vigente está en `reglas/<TAREA>.md`.\n"
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write(previo.rstrip("\n") + "\n\n" + "\n".join(renglones).rstrip("\n") + "\n")


def podar_skill_archivo(ruta, base, hoy, aplicar=True, dias=DIAS_SKILL):
    texto = ruta.read_text(encoding="utf-8")
    nuevo, viejas = podar_skill(texto, hoy, dias)
    if viejas and aplicar:
        archivar(base / "reglas" / "_archivo" / "correcciones-skills" / f"{ruta.parent.name}.md", viejas,
                 f"correcciones de la skill {ruta.parent.name}")
        with open(ruta, "w", encoding="utf-8", newline="") as f:
            f.write(nuevo)
    return len(texto.encode("utf-8")) - len(nuevo.encode("utf-8")), len(viejas)


def podar_recordatorio_archivo(ruta, base, hoy, aplicar=True, dias=DIAS_RECORDATORIO):
    if not ruta.exists():
        return 0, 0
    texto = ruta.read_text(encoding="utf-8")
    nuevo, viejas = podar_recordatorio(texto, hoy, dias)
    if viejas and aplicar:
        archivar(base / "reglas" / "_archivo" / "reglas-recientes.md", viejas, "recordatorio automático")
        with open(ruta, "w", encoding="utf-8", newline="") as f:
            f.write(nuevo)
    return len(texto.encode("utf-8")) - len(nuevo.encode("utf-8")), len(viejas)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--hoy", default=None)
    ap.add_argument("--base", default=str(RAIZ))
    ap.add_argument("--skills-dir", default=str(Path.home() / ".claude" / "skills"))
    a = ap.parse_args()
    hoy = date.fromisoformat(a.hoy) if a.hoy else date.today()
    base, skills = Path(a.base), Path(a.skills_dir)
    total = 0
    for sk in sorted(skills.glob("*/SKILL.md")):
        kb, n = podar_skill_archivo(sk, base, hoy, a.aplicar)
        if n:
            total += kb
            print(f"{'+' if a.aplicar else '~'} {sk.parent.name}: {n} renglones · {kb / 1024:.1f} KB")
    kb, n = podar_recordatorio_archivo(base / ".claude" / "hooks" / "reglas_recientes.md", base, hoy, a.aplicar)
    total += kb
    if n:
        print(f"{'+' if a.aplicar else '~'} reglas_recientes.md: {n} renglones · {kb / 1024:.1f} KB")
    print(f"{'archivado' if a.aplicar else 'SECO, se archivaría'}: {total / 1024:.1f} KB")


if __name__ == "__main__":
    main()
