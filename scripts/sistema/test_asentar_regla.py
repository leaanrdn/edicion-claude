# -*- coding: utf-8 -*-
"""Test de asentar_regla.py (24-11, auditoría de reglas): la regla vive en UN lugar.

    python scripts/sistema/test_asentar_regla.py      (sale 0 = verde)

Demuestra: (1) la skill y el recordatorio reciben un PUNTERO de 1 línea, no la regla copiada;
(2) lo viejo del historial se archiva solo (skills > 14 días, recordatorio > 25 días);
(3) «pisa» marca la regla vieja como PISADA en reglas/.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SCRIPT = RAIZ / "scripts" / "sistema" / "asentar_regla.py"
LARGO = "TEXTO LARGO DE LA SKILL que antes se copiaba entero en cada skill " * 3


def main():
    fallas = []
    with tempfile.TemporaryDirectory() as tmp:
        base, skills = Path(tmp) / "repo", Path(tmp) / "skills"
        (base / "reglas").mkdir(parents=True)
        (base / ".claude" / "hooks").mkdir(parents=True)
        (skills / "renovacion").mkdir(parents=True)
        (base / "reglas" / "BROLL.md").write_text(
            "# BROLL\n\n## Duración\n\nEl b-roll dura como máximo 3 s. (Leandro 01-10)\n", encoding="utf-8")
        (base / "IMPREVISTOS.md").write_text("| s | c | a |\n|---|---|---|\n", encoding="utf-8")
        (base / ".claude" / "hooks" / "reglas_recientes.md").write_text(
            "<!-- comentario -->\n- (01-09) recordatorio viejo de septiembre\n- (20-11) recordatorio nuevo\n",
            encoding="utf-8")
        (skills / "renovacion" / "SKILL.md").write_text(
            "---\nname: renovacion\n---\n# Renovación\n\n## Correcciones recientes\n\n"
            "- **20-11** (Leandro) — corrección reciente\n- **01-10** (Leandro) — corrección vieja de octubre\n"
            "\n## Otra sección\n\ntexto\n", encoding="utf-8")
        regla = {"fecha": "24-11", "quien": "Leandro", "cita": "4 segundos",
                 "reglas_archivo": "reglas/BROLL.md", "reglas_seccion": "## Duración",
                 "reglas_texto": "El clip de b-roll complemento se genera de 4 s con Veo Lite fotograma.",
                 "resumen": "b-roll complemento: clip de 4 s con Veo Lite fotograma",
                 "skills": ["renovacion"], "skill_texto": LARGO,
                 "recordatorio": "b-roll complemento = clip de 4 s",
                 "pisa": ["El b-roll dura como máximo 3 s."]}
        rj = Path(tmp) / "regla.json"
        rj.write_text(json.dumps(regla, ensure_ascii=False), encoding="utf-8")
        p = subprocess.run([sys.executable, str(SCRIPT), str(rj), "--base", str(base), "--skills-dir", str(skills),
                            "--hoy", "2026-11-24"], capture_output=True, text=True, encoding="utf-8")
        if p.returncode:
            fallas.append(f"asentar_regla salió {p.returncode}: {p.stderr[-300:]}")
        sk = (skills / "renovacion" / "SKILL.md").read_text(encoding="utf-8")
        rec = (base / ".claude" / "hooks" / "reglas_recientes.md").read_text(encoding="utf-8")
        br = (base / "reglas" / "BROLL.md").read_text(encoding="utf-8")
        if "TEXTO LARGO" in sk:
            fallas.append("la skill recibió la regla COPIADA (debe ser un puntero)")
        if "reglas/BROLL.md" not in sk:
            fallas.append("la skill no tiene el puntero a reglas/BROLL.md")
        if "corrección vieja de octubre" in sk:
            fallas.append("la corrección de >14 días sigue en la skill (debe archivarse)")
        if "corrección reciente" not in sk:
            fallas.append("se perdió la corrección reciente de la skill")
        if "recordatorio viejo de septiembre" in rec:
            fallas.append("el recordatorio de >25 días sigue en reglas_recientes.md")
        if "reglas/BROLL.md" not in rec:
            fallas.append("el recordatorio no apunta a reglas/BROLL.md")
        arch = list((base / "reglas" / "_archivo").rglob("*.md")) if (base / "reglas" / "_archivo").exists() else []
        if not any("corrección vieja de octubre" in a.read_text(encoding="utf-8") for a in arch):
            fallas.append("la corrección vieja no quedó en reglas/_archivo/")
        if "PISADO 24-11" not in br:
            fallas.append("la regla vieja de 3 s no quedó marcada PISADO 24-11")
    if fallas:
        print("ROJO:\n- " + "\n- ".join(fallas))
        sys.exit(1)
    print("VERDE: puntero en skill y recordatorio · historial viejo archivado · pisada marcada")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
