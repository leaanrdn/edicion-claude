# H29 — costo de la renovación (medido 2026-10-16 17:23) · actividad 2026-10-14T22:30 → 2026-10-16T17:22

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 1 |    0.2 M | 0 | 26 |    3.0 M | 9 | 68 % |    3.6 M · 2 min de hilo (n=11) |
| REFERENCIAS | 29 |    8.1 M | 8 | 34 |    4.2 M | 13 | 65 % |   19.8 M · 17 min de hilo (n=11) |
| GUION | 5 |    0.6 M | 2 | 18 |    2.5 M | 3 | 53 % |    2.0 M · 1 min de hilo (n=11) |
| BLOQUES | 0 |    0.0 M | 0 | 6 |    1.4 M | 1 | 67 % |   12.4 M · 6 min de hilo (n=11) |
| GATES | 2 |    0.3 M | 0 | 15 |    2.7 M | 1 | 65 % |   12.9 M · 7 min de hilo (n=11) |
| PDF | 0 |    0.0 M | 0 | 8 |    1.5 M | 1 | 71 % |    6.2 M · 2 min de hilo (n=11) |
| **TOTAL DOCS** | 37 |    9.2 M | 11 | 107 |   15.2 M | 28 | 64 % |   73.4 M · 35 min de hilo (n=11) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 10 |    2.1 M | 2 | 3 |    0.3 M | 0 | 0 % |    7.2 M · 4 min de hilo (n=11) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 17 |    4.6 M | 3 | 41 |    5.9 M | 7 | 47 % |   20.3 M · 16 min de hilo (n=11) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 9 |    2.1 M | 2 | 6 |    0.9 M | 1 | 35 % |   22.0 M · 21 min de hilo (n=11) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
