# -*- coding: utf-8 -*-
"""Asienta UNA corrección de Leandro en los cuatro lugares que se leen + IMPREVISTOS, en una llamada.

    python scripts/sistema/asentar_regla.py <regla.json> [--base DIR] [--skills-dir DIR] [--seco]

Por qué existe (04-10): «una corrección de Leandro se asienta en los CUATRO lugares, en el momento»
(CLAUDE.md, Protocolo). A mano costó ~40 M tokens en R68 (leer CLAUDE.md/IMPREVISTOS/reglas enteros,
grep, cinco Edit). Acá el modelo escribe un JSON chico y el script inserta cada texto en su lugar:

  1. recordatorio automático → `.claude/hooks/reglas_recientes.md` (viñeta con fecha; lo imprime
     `protocolo_renovacion.py` al final de su texto, bajo «CORRECCIONES RECIENTES»)
  2. skill(s)  → `<skills-dir>/<skill>/SKILL.md`, sección `## Correcciones recientes` (la más nueva arriba;
     si no existe se crea antes del primer `## ` después del título)
  3. CLAUDE.md → `- <linea_claude>` al FINAL de `claude_seccion` — ⛔ SÓLO con `"indice": true` (09-10: CLAUDE.md
     es un índice ≤ 20 KB que se carga en cada paso; la regla normal vive en reglas/)
  4. reglas/   → párrafo al final de `reglas_seccion` en `reglas_archivo` (si no existe, se crea al final)
  +  IMPREVISTOS.md → fila en la PRIMERA tabla (justo bajo `|---|`), «(fecha)» al inicio; tope 550 caracteres

JSON (claves opcionales entre []):
  {"fecha":"04-10","quien":"Leandro",["cita":"…",]"linea_claude":"…","claude_seccion":"## Reglas duras — EDICIÓN",
   "reglas_archivo":"reglas/EDICION-CORTES-Y-MOTOR.md","reglas_seccion":"## …","reglas_texto":"…",
   "skills":["renovacion"],"skill_texto":"…","recordatorio":"1-3 líneas",
   ["imprevisto":{"sintoma":"…","causa":"…","accion":"…"}]}
  Un destino cuya clave falta se saltea (y se dice).

Idempotente: si el texto ya está en el destino, no lo duplica («ya estaba»).
--seco: diff unificado, no escribe. --base: raíz alternativa (pruebas sobre copias). --skills-dir: ídem skills.
Al final: py_compile del recordatorio y resumen de `scripts/verificar/consistencia_reglas.py`.
"""
import argparse
import difflib
import json
import os
import py_compile
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
TOPE_FILA = 550
COMENTARIO_RECIENTES = ("<!-- Correcciones de Leandro asentadas con scripts/sistema/asentar_regla.py; "
                        "protocolo_renovacion.py las imprime al final (las líneas «<!--» no se imprimen). -->")


def leer(p):
    """(texto con \\n, eol original)."""
    with open(p, encoding="utf-8", newline="") as f:
        t = f.read()
    eol = "\r\n" if "\r\n" in t else "\n"
    return t.replace("\r\n", "\n"), eol


def nivel(ln):
    m = re.match(r"^(#{1,6})\s", ln)
    return len(m.group(1)) if m else 0


def una_linea(s):
    return re.sub(r"\s*\n\s*", " ", str(s)).strip()


def buscar_titulo(lineas, titulo):
    t = titulo.strip()
    for i, ln in enumerate(lineas):
        if ln.strip() == t:
            return i
    for i, ln in enumerate(lineas):   # tolerante: el título pedido es prefijo del real
        if nivel(ln) and ln.strip().startswith(t):
            return i
    return -1


def insertar_al_final_de_seccion(texto, titulo, bloque, crear=False):
    """Inserta `bloque` (lista de líneas) tras la última línea no vacía de la sección `titulo`.
    La sección termina en el siguiente título de nivel <= al suyo. None si no existe y not crear."""
    lineas = texto.split("\n")
    i = buscar_titulo(lineas, titulo)
    if i < 0:
        if not crear:
            return None
        cuerpo = texto.rstrip("\n")
        while bloque and not bloque[0].strip():
            bloque = bloque[1:]
        return cuerpo + "\n\n" + titulo.strip() + "\n\n" + "\n".join(bloque) + "\n"
    niv = nivel(lineas[i]) or 2
    fin = len(lineas)
    for j in range(i + 1, len(lineas)):
        n = nivel(lineas[j])
        if n and n <= niv:
            fin = j
            break
    k = fin - 1
    while k > i and not lineas[k].strip():
        k -= 1
    return "\n".join(lineas[:k + 1] + bloque + lineas[k + 1:])


def destino_claude(texto, r):
    linea = una_linea(r["linea_claude"])
    if linea in texto:
        return texto, "ya estaba"
    nuevo = insertar_al_final_de_seccion(texto, r["claude_seccion"], [f"- {linea}"])
    if nuevo is None:
        return texto, f"SIN sección «{r['claude_seccion']}» (no se escribió)"
    return nuevo, f"línea al final de «{r['claude_seccion']}»"


def firma(r, con_fecha=True):
    cita = r.get("cita")
    quien = r.get("quien", "Leandro") + (f" {r['fecha']}" if con_fecha else "")
    return quien + (f": «{una_linea(cita)}»" if cita else "")


def destino_reglas(texto, r):
    cuerpo = r["reglas_texto"].strip()
    if cuerpo in texto:
        return texto, "ya estaba"
    existia = buscar_titulo(texto.split("\n"), r["reglas_seccion"]) >= 0
    parrafo = ["", f"{cuerpo} ({firma(r)})"]
    nuevo = insertar_al_final_de_seccion(texto, r["reglas_seccion"], parrafo, crear=True)
    return nuevo, ("párrafo en «%s»" if existia else "sección NUEVA «%s» al final") % r["reglas_seccion"]


def destino_skill(texto, r):
    cuerpo = una_linea(r["skill_texto"])
    if cuerpo in texto:
        return texto, "ya estaba"
    vineta = f"- **{r['fecha']}** ({firma(r, con_fecha=False)}) — {cuerpo}"
    lineas = texto.split("\n")
    i = buscar_titulo(lineas, "## Correcciones recientes")
    if i >= 0:   # la más nueva arriba
        j = i + 1
        while j < len(lineas) and not lineas[j].strip():
            j += 1
        return "\n".join(lineas[:i + 1] + [""] + [vineta] + lineas[j:]), "viñeta en «## Correcciones recientes»"
    # crear: después del frontmatter y del primer título, antes del primer `## `
    k = 0
    if lineas and lineas[0].strip() == "---":
        for j in range(1, len(lineas)):
            if lineas[j].strip() == "---":
                k = j + 1
                break
    pos = len(lineas)
    for j in range(k, len(lineas)):
        if lineas[j].startswith("## "):
            pos = j
            break
    bloque = ["## Correcciones recientes", "", vineta, ""]
    return "\n".join(lineas[:pos] + bloque + lineas[pos:]), "sección NUEVA «## Correcciones recientes»"


def destino_recordatorio(texto, r):
    lineas = [ln.strip() for ln in str(r["recordatorio"]).strip().splitlines() if ln.strip()]
    if " ".join(lineas) in " ".join(texto.split()):
        return texto, "ya estaba"
    vineta = [f"- ({r['fecha']}) {lineas[0]}"] + [f"  {ln}" for ln in lineas[1:]]
    base = texto.rstrip("\n") if texto.strip() else COMENTARIO_RECIENTES
    return base + "\n" + "\n".join(vineta) + "\n", "viñeta"


def celda(s):
    return una_linea(s).replace("|", "\\|")


def destino_imprevisto(texto, r):
    imp = r["imprevisto"]
    sint = celda(imp["sintoma"])
    if sint in texto:
        return texto, "ya estaba"
    fila = f"| ({r['fecha']}) {sint} | {celda(imp['causa'])} | {celda(imp['accion'])} |"
    if len(fila) > TOPE_FILA:
        return texto, f"FILA DE {len(fila)} > {TOPE_FILA} caracteres: NO se escribió (acortar)"
    lineas = texto.split("\n")
    for j, ln in enumerate(lineas):
        if re.match(r"^\|\s*:?-{3,}", ln):
            return "\n".join(lineas[:j + 1] + [fila] + lineas[j + 1:]), "fila al inicio de la 1ª tabla"
    return texto, "SIN tabla (no se escribió)"


def main():
    # 10-10: sin PYTHONUTF8 el print final («→») reventaba en cp1252 DESPUÉS de escribir (parecía que falló)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("regla")
    ap.add_argument("--base", default=str(RAIZ))
    ap.add_argument("--skills-dir", default=str(Path.home() / ".claude" / "skills"))
    ap.add_argument("--seco", action="store_true")
    a = ap.parse_args()
    r = json.loads(Path(a.regla).read_text(encoding="utf-8"))
    if not r.get("fecha"):
        sys.exit("falta «fecha» en el JSON")
    base, skills = Path(a.base), Path(a.skills_dir)
    hook = base / ".claude" / "hooks" / "protocolo_renovacion.py"

    tareas = []   # (etiqueta, ruta, función, claves necesarias)
    tareas.append(("recordatorio", base / ".claude/hooks/reglas_recientes.md", destino_recordatorio, ["recordatorio"]))
    for s in r.get("skills") or []:
        tareas.append((f"skill {s}", skills / s / "SKILL.md", destino_skill, ["skill_texto"]))
    # 09-10 (plan de tokens): CLAUDE.md es un índice ≤ 20 KB que se carga en cada paso → la línea va SÓLO con
    # "indice": true (tarea nueva o algo que rompe en silencio en todas las tareas). Si no, el destino es reglas/.
    if r.get("indice"):
        tareas.append(("CLAUDE.md", base / "CLAUDE.md", destino_claude, ["linea_claude", "claude_seccion"]))
    salida_previa = None if r.get("indice") else \
        "-  CLAUDE.md: salteado (índice; sólo con \"indice\": true — la regla va a reglas/)"
    tareas.append(("reglas", base / r.get("reglas_archivo", "reglas/?.md"), destino_reglas,
                   ["reglas_archivo", "reglas_seccion", "reglas_texto"]))
    tareas.append(("IMPREVISTOS", base / "IMPREVISTOS.md", destino_imprevisto, ["imprevisto"]))

    salida, cambios = ([salida_previa] if salida_previa else []), 0
    for etiqueta, ruta, fn, claves in tareas:
        if any(not r.get(c) for c in claves):
            salida.append(f"-  {etiqueta}: salteado (falta {'/'.join(c for c in claves if not r.get(c))})")
            continue
        if ruta.exists():
            viejo, eol = leer(ruta)
        elif etiqueta == "recordatorio":
            viejo, eol = "", "\n"
        else:
            salida.append(f"!! {etiqueta}: no existe {ruta}")
            continue
        nuevo, msg = fn(viejo, r)
        if nuevo == viejo:
            salida.append(f"{'=' if msg == 'ya estaba' else '!!'}  {etiqueta}: {msg} ({ruta.name})")
            continue
        cambios += 1
        if a.seco:
            sys.stdout.writelines(difflib.unified_diff(
                viejo.splitlines(True), nuevo.splitlines(True), str(ruta), str(ruta) + " (nuevo)", n=1))
            print()
        else:
            with open(ruta, "w", encoding="utf-8", newline="") as f:
                f.write(nuevo.replace("\n", eol))
        corta = ruta.relative_to(base) if base in ruta.parents else ruta.relative_to(skills) if skills in ruta.parents else ruta
        salida.append(f"{'~' if a.seco else '+'}  {etiqueta}: {msg} → {corta}")

    if hook.exists():
        try:
            import tempfile
            py_compile.compile(str(hook), doraise=True,
                               cfile=str(Path(tempfile.gettempdir()) / "asentar_regla_hook.pyc"))
            salida.append("ok recordatorio compila")
        except py_compile.PyCompileError as e:
            salida.append(f"!! recordatorio NO compila: {e.msg[:120]}")
    cons = RAIZ / "scripts" / "verificar" / "consistencia_reglas.py"
    if cons.exists():
        env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
        p = subprocess.run([sys.executable, str(cons)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env)
        ult = [ln for ln in (p.stdout or p.stderr).splitlines() if ln.strip()]
        salida.append(f"consistencia_reglas: {ult[-1] if ult else '(sin salida)'}")
    salida.append(f"{'SECO, nada escrito' if a.seco else 'escritos'}: {cambios} destino(s)")
    print("\n".join(salida))


if __name__ == "__main__":
    main()
