# R76 — costo de la renovación (medido 2026-10-16 07:15) · actividad 2026-10-09T00:51 → 2026-10-16T07:12

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 1 |    0.2 M | 0 | 26 |    3.0 M | 9 | 68 % |    3.6 M · 2 min de hilo (n=11) |
| REFERENCIAS | 26 |    7.3 M | 4 | 31 |    3.6 M | 13 | 65 % |   19.8 M · 17 min de hilo (n=11) |
| GUION | 0 |    0.0 M | 0 | 8 |    1.4 M | 1 | 80 % |    2.0 M · 1 min de hilo (n=11) |
| BLOQUES | 0 |    0.0 M | 0 | 6 |    1.4 M | 1 | 64 % |   12.4 M · 6 min de hilo (n=11) |
| GATES | 0 |    0.0 M | 0 | 10 |    2.1 M | 1 | 76 % |   12.9 M · 7 min de hilo (n=11) |
| PDF | 0 |    0.0 M | 0 | 6 |    1.2 M | 1 | 73 % |    6.2 M · 2 min de hilo (n=11) |
| **TOTAL DOCS** | 26 |    7.5 M | 4 | 86 |   12.6 M | 25 | 68 % |   73.4 M · 35 min de hilo (n=11) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 9 |    2.0 M | 1 | 2 |    0.5 M | 0 | 52 % |   20.3 M · 16 min de hilo (n=11) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 2 |    0.8 M | 1 | 0 |    0.1 M | 0 | 63 % |   22.0 M · 21 min de hilo (n=11) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
