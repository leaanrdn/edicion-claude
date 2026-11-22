# -*- coding: utf-8 -*-
"""respaldo_github.py — respaldo del sistema en GitHub (22-10, Leandro: «empezar a usar github para respaldos»).

    python scripts/sistema/respaldo_github.py ["mensaje"]      (commit + push de los 4 repos, espera)
    python scripts/sistema/respaldo_github.py --fondo [...]    (lo mismo en segundo plano, sin ventana; lo usa el hook)

Repos (PRIVADOS, cuenta leaanrdn):
  1. leaanrdn/edicion-claude        = Downloads/EdicionClaude (código, reglas, guiones, análisis en texto; ver .gitignore)
  2. leaanrdn/claude-skills-memoria = ~/.claude (sólo las 12 skills del estudio + memoria; whitelist en
     ~/.claude-respaldo.git/info/exclude; repo «bare» afuera para no meter un .git dentro de ~/.claude)
  3. leaanrdn/edicion-claude-recursos = las carpetas de RECURSOS (abajo) ENTERAS, videos e imágenes incluidos
     (24-10, Leandro eligió «a»: el repo 1 los ignora por *.mp4/*.jpg). Repo bare ~/.edicion-recursos.git sobre
     Downloads/EdicionClaude; info/exclude = «/*» y se agrega con `add -f` sólo RECURSOS. Recurso nuevo con media →
     su carpeta va a RECURSOS (ningún archivo > 100 MB: GitHub lo rechaza).
  4. leaanrdn/segundo-cerebro = «Documents/Baalda Vaults/lean» (21-11: el segundo cerebro de Leandro, notas markdown
     que muestra Baalda; skill `cerebro`; la ruta tiene un espacio: va como un solo argumento de la lista). Repo bare ~/.segundo-cerebro.git afuera para que no haya un .git adentro que
     Baalda indexe; info/exclude saca `.context/` (índice de Baalda), `*.sqlite*` y `cerebro.log`.
Cuándo: al cerrar cada sesión (hook SessionEnd `.claude/hooks/respaldo_github.py`) y ANTES de cada cambio al motor
(reemplaza las copias a mano de `_backup-motor/`). Si otra sesión está commiteando (index.lock), se saltea sin error.
Los .md sueltos de `Downloads/` (RECURSOS-EDICION, ANALISIS-REFS-*, ARRANQUES-*…) viven fuera del repo: antes de cada
respaldo se copian a `_respaldo-downloads/` (24-10, Leandro: «recursos nuevos de edición también?»). Es una COPIA: el
original sigue en `Downloads/`; `.ignore` la saca del grep para que nadie la edite por error.
"""
import shutil
import subprocess
import sys
import time
from pathlib import Path

HOME = Path.home()
EDIC = Path(__file__).resolve().parents[2]
CEREBRO = HOME / "Documents" / "Baalda Vaults" / "lean"
RECURSOS = ["analisis/refs-edicion-2026-10-23"]
REPOS = [  # (nombre, git, add, lock)
    ("edicion-claude", ["git", "-C", str(EDIC)], ["add", "-A"], EDIC / ".git" / "index.lock"),
    ("claude-skills-memoria", ["git", f"--git-dir={HOME / '.claude-respaldo.git'}", f"--work-tree={HOME / '.claude'}"],
     ["add", "-A"], HOME / ".claude-respaldo.git" / "index.lock"),
    ("edicion-claude-recursos", ["git", f"--git-dir={HOME / '.edicion-recursos.git'}", f"--work-tree={EDIC}"],
     ["add", "-f", "-A", "--", *RECURSOS, ":(exclude)**/__pycache__/**"], HOME / ".edicion-recursos.git" / "index.lock"),
    ("segundo-cerebro", ["git", f"--git-dir={HOME / '.segundo-cerebro.git'}", f"--work-tree={CEREBRO}"],
     ["add", "-A"], HOME / ".segundo-cerebro.git" / "index.lock"),
]
AUTOR = ["-c", "user.name=Leaanrdn", "-c", "user.email=leaaroldan@gmail.com"]
SIN_VENTANA = 0x08000000


def correr(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          creationflags=SIN_VENTANA)


def espejar_downloads():
    """Copia Downloads/*.md (sólo la raíz) a _respaldo-downloads/; borra la copia si el original ya no está."""
    dest = EDIC / "_respaldo-downloads"
    dest.mkdir(exist_ok=True)
    origen = {p.name: p for p in EDIC.parent.glob("*.md")}
    for nombre, p in origen.items():
        q = dest / nombre
        if not q.exists() or q.stat().st_size != p.stat().st_size or q.stat().st_mtime < p.stat().st_mtime:
            shutil.copy2(p, q)
    for q in dest.glob("*.md"):
        if q.name not in origen:
            q.unlink()
    return len(origen)


def respaldar(msg):
    out = [f"Downloads/*.md copiados: {espejar_downloads()}"]
    for nombre, g, add, lock in REPOS:
        if lock.exists():
            out.append(f"salteado (otra sesión commiteando): {lock}")
            continue
        correr(g + add)
        if correr(g + ["diff", "--cached", "--quiet"]).returncode == 0:
            out.append(f"sin cambios: {nombre}")
        else:
            r = correr(g + AUTOR + ["commit", "-q", "-m", msg])
            out.append(f"commit {'ok' if r.returncode == 0 else 'FALLÓ: ' + r.stderr[-200:]}: {nombre}")
        r = correr(g + ["push", "-q", "origin", "HEAD"])
        out.append(f"push {'ok' if r.returncode == 0 else 'FALLÓ: ' + r.stderr[-200:]}: {nombre}")
    return out


def main():
    args = [a for a in sys.argv[1:] if a != "--fondo"]
    msg = args[0] if args else f"Respaldo automático {time.strftime('%Y-%m-%d %H:%M')}"
    if "--fondo" in sys.argv:
        subprocess.Popen([sys.executable, __file__, msg], creationflags=SIN_VENTANA | 0x00000200,
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return
    for linea in respaldar(msg):
        print(linea)


if __name__ == "__main__":
    main()
