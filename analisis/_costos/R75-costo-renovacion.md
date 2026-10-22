# R75 — costo de la renovación (medido 2026-10-07 16:27) · actividad 2026-10-07T13:33 → 2026-10-07T16:24

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 13 |    3.8 M | 1 | 8 |    1.1 M | 4 | 89 % |    2.6 M · 2 min de hilo (n=10) |
| REFERENCIAS | 43 |   11.0 M | 18 | 13 |    1.6 M | 3 | 62 % |   20.3 M · 17 min de hilo (n=10) |
| GUION | 4 |    1.0 M | 0 | 0 |    0.0 M | 0 | 57 % |    2.2 M · 1 min de hilo (n=10) |
| BLOQUES | 12 |    3.9 M | 1 | 0 |    0.0 M | 0 | 100 % |    9.8 M · 4 min de hilo (n=10) |
| GATES | 16 |    5.3 M | 2 | 0 |    0.0 M | 0 | 94 % |    9.4 M · 6 min de hilo (n=10) |
| PDF | 8 |    3.0 M | 1 | 0 |    0.0 M | 0 | 100 % |    7.3 M · 3 min de hilo (n=10) |
| **TOTAL DOCS** | 96 |   28.0 M | 24 | 22 |    2.7 M | 7 | 78 % |   63.4 M · 34 min de hilo (n=10) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 1 |    0.3 M | 0 | 0 |    0.0 M | 0 | 0 % |    7.4 M · 4 min de hilo (n=10) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 15 |    3.2 M | 3 | 1 |    0.1 M | 0 | 59 % |   42.3 M · 25 min de hilo (n=10) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 0 |    0.0 M | 0 | 40 |    5.4 M | 8 | 100 % |   37.3 M · 22 min de hilo (n=10) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
