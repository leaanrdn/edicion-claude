"""indice_claude.py — mantiene CLAUDE.md como ÍNDICE (≤ 20 KB) y garantiza que ninguna regla se pierda al podarlo.

CLAUDE.md se carga en CADA paso del coordinador y de cada agente (medido 09-10: el 1.er paso de un `editor`
arrancaba con 98 k de contexto, ~31 k eran CLAUDE.md de 100 KB). El detalle de cada regla vive en `reglas/<TAREA>.md`.

    python scripts/sistema/indice_claude.py                 # control: tamaño de CLAUDE.md (avisa > 20 KB)
    python scripts/sistema/indice_claude.py --migrar <viejo> [--aplicar]
        # cada viñeta de <viejo> (un CLAUDE.md largo) se busca en reglas/*.md; la que no está se AGREGA a su
        # archivo de tarea bajo «## Reglas traídas del índice (<fecha>)». Sin --aplicar sólo lista.
        # Además copia <viejo> entero a reglas/_archivo/CLAUDE-<fecha>-completo.md (red: nada se pierde).
"""
import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
REGLAS = RAIZ / "reglas"
TOPE = 20_000

SECCION_A_ARCHIVO = {
    "protocolo": "SISTEMA-Y-PROTOCOLO.md",
    "copy": "GUION-Y-COPY.md",
    "prompts": "PROMPTS-E-IMAGENES.md",
    "b-roll": "BROLL.md",
    "dónde vive": "SISTEMA-Y-PROTOCOLO.md",
    "skills": "SISTEMA-Y-PROTOCOLO.md",
    "marcas": "SISTEMA-Y-PROTOCOLO.md",
}
# EDICIÓN se reparte por tema (la primera que pega gana)
EDICION = [
    (r"founder|pantalla verde|gonza", "FOUNDER-GRABACION-REAL.md"),
    (r"subt[ií]tulo|\bsubs?\b|cartel|texto en pantalla|preset|tipograf|caption|card|placa|ugc-din|robles|caja", "SUBS-CARTELES-OVERLAYS.md"),
    (r"transici|m[uú]sica|sonido|sfx|zoom|nivel|loudnorm|luz", "TRANSICIONES-RITMO-SONIDO.md"),
]


def norm(s: str) -> str:
    s = re.sub(r"[*`⛔⭐⏱🔥💸~>]", "", s.lower())
    s = re.sub(r"\(leandro[^)]*\)", "", s)
    return re.sub(r"[^\wáéíóúñü%]+", " ", s).strip()


def vinetas(texto: str):
    """(seccion, viñeta) para cada viñeta de primer nivel."""
    sec, cur = "", None
    for ln in texto.splitlines():
        if ln.startswith("## "):
            if cur:
                yield sec, cur
            cur, sec = None, ln[3:].lower()
            continue
        if ln.startswith("- "):
            if cur:
                yield sec, cur
            cur = ln
        elif cur is not None and ln.strip() and not ln.startswith("#"):
            cur += "\n" + ln
        elif cur is not None and not ln.strip():
            yield sec, cur
            cur = None
    if cur:
        yield sec, cur


def destino(sec: str, v: str) -> str:
    if "edici" in sec:
        for pat, arch in EDICION:
            if re.search(pat, v, re.I):
                return arch
        return "EDICION-CORTES-Y-MOTOR.md"
    for k, arch in SECCION_A_ARCHIVO.items():
        if k in sec:
            return arch
    return "SISTEMA-Y-PROTOCOLO.md"


def sondas(v: str):
    """Frases que, si aparecen en reglas/, prueban que la viñeta ya vive allá."""
    out = []
    for b in re.findall(r"\*\*(.+?)\*\*", v)[:2]:
        n = norm(b)
        if len(n) >= 25:
            out.append(n[:35])
    if not out:
        out.append(norm(v)[:45])
    return out


def migrar(viejo: Path, aplicar: bool):
    corpus = {p.name: norm(p.read_text(encoding="utf-8", errors="replace")) for p in REGLAS.glob("*.md")}
    todo = " ".join(corpus.values())
    faltan = {}
    total = 0
    for sec, v in vinetas(viejo.read_text(encoding="utf-8")):
        if "reglas duras" not in sec and not any(k in sec for k in SECCION_A_ARCHIVO):
            continue
        total += 1
        if any(s in todo for s in sondas(v)):
            continue
        faltan.setdefault(destino(sec, v), []).append(v)
    n = sum(len(x) for x in faltan.values())
    print(f"viñetas revisadas: {total} · ya en reglas/: {total - n} · faltan: {n}")
    for arch, vs in faltan.items():
        print(f"  {arch}: {len(vs)}")
    if not aplicar:
        return
    hoy = dt.date.today().isoformat()
    arch_dir = REGLAS / "_archivo"
    arch_dir.mkdir(exist_ok=True)
    shutil.copy2(viejo, arch_dir / f"CLAUDE-{hoy}-completo.md")
    for arch, vs in faltan.items():
        p = REGLAS / arch
        cab = f"\n\n## Reglas traídas del índice ({hoy})\n> Estaban sólo en CLAUDE.md; el índice se podó a ≤ 20 KB (`indice_claude.py`).\n\n"
        with p.open("a", encoding="utf-8") as f:
            f.write(cab + "\n".join(vs) + "\n")
    print(f"copia completa: reglas/_archivo/CLAUDE-{hoy}-completo.md · agregadas: {n}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--migrar", type=Path)
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    if a.migrar:
        migrar(a.migrar, a.aplicar)
        return
    t = (RAIZ / "CLAUDE.md").stat().st_size
    estado = "OK" if t <= TOPE else "⚠ SE PASA: el detalle va a reglas/<TAREA>.md, acá una línea"
    print(f"CLAUDE.md {t:,} bytes (tope {TOPE:,}) — {estado}")
    sys.exit(0 if t <= TOPE else 1)


if __name__ == "__main__":
    main()
