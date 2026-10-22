# -*- coding: utf-8 -*-
"""¿Los textos que un modelo LEE PRIMERO dicen lo mismo que la regla vigente?

    python scripts/verificar/consistencia_reglas.py          (sale 1 si encuentra algo viejo)

Leandro, 2026-09-30: «están bien los guiones, corrige las reglas». La regla «el texto del cliente
manda» se había dicho el 23-09 y quedó sólo en su sesión; el hook `protocolo_renovacion.py` (que se
inyecta en cada mensaje con R##/guión) y la skill `renovacion` siguieron diciendo «la cantidad de
gotas no va», «nunca tinnitus en el hook» y «105-112», y el modelo marcó como error la dosis de un
texto del cliente. Este verificador busca esas frases VIEJAS en los cuatro lugares que se leen
(hook · skill · CLAUDE.md · reglas/). Una línea que las cita como historia («antes», «hasta el
27-09», «salvo TEXTO DEL CLIENTE») no cuenta.

Para sumar una regla corregida: agregar (patrón viejo, qué dice ahora) a VIEJAS.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from fonemas import ESTANDAR  # noqa: E402

LUGARES = [RAIZ / ".claude/hooks/protocolo_renovacion.py",
           Path.home() / ".claude/skills/renovacion/SKILL.md",
           RAIZ / "CLAUDE.md", *sorted((RAIZ / "reglas").glob("*.md"))]

PISO = ESTANDAR[0]
VIEJAS = [
    (r"\b105\s*[-–]\s*112\b", f"el estándar de cuerpo es {ESTANDAR[0]}-{ESTANDAR[1]} (fonemas.ESTANDAR)"),
    (r"m[ií]nimo de 105\b", f"el piso del relleno es {PISO}"),
    (r"nunca\s+«?tinnitus»?\s+ah[ií]", "en el HOOK vale «tinnitus» (reglas de hook dormidas)"),
    (r"LAS 5 REGLAS QUE SE ROMPEN", "el hook ya no repite reglas de copy: apunta a CLAUDE.md"),
    (r"CANTIDAD DE GOTAS no va", "vale para lo que escribimos nosotros; el TEXTO DEL CLIENTE no se toca"),
    (r"RELLENO est[áa]n EN SUSPENSO", "vigente desde el 26-09: relleno sólo hasta el piso (8 s)"),
]
# una línea que cita lo viejo como historia o con su excepción no es drift
HISTORIA = re.compile(r"antes|hasta el|HASTA el|viej|desde el 27-09|salvo TEXTO DEL CLIENTE|"
                      r"texto del cliente|TEXTO DEL CLIENTE|se desactualizaban|decía|R68-c2", re.I)


def main():
    hallazgos = 0
    for f in LUGARES:
        if not f.exists():
            print(f"?? no existe: {f}")
            continue
        for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for pat, ahora in VIEJAS:
                if re.search(pat, ln, re.I) and not HISTORIA.search(ln):
                    hallazgos += 1
                    print(f"VIEJO  {f.name}:{i}  «{ln.strip()[:110]}»\n       → hoy: {ahora}")
    print(f"\n{hallazgos} frase(s) vieja(s) en {len(LUGARES)} archivos que se leen primero.")
    return 1 if hallazgos else 0


if __name__ == "__main__":
    sys.exit(main())
