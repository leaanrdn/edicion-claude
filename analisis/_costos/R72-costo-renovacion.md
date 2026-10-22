# R72 — costo de la renovación (medido 2026-10-05 23:50) · actividad 2026-10-04T22:24 → 2026-10-05T23:49

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 21 |    5.7 M | 7 | 0 |    0.0 M | 0 | 43 % |    1.2 M · 2 min de hilo (n=8) |
| REFERENCIAS | 27 |    5.2 M | 10 | 0 |    0.0 M | 0 | 80 % |   22.2 M · 18 min de hilo (n=8) |
| GUION | 2 |    0.4 M | 0 | 0 |    0.0 M | 0 | 100 % |    4.5 M · 3 min de hilo (n=8) |
| BLOQUES | 8 |    2.3 M | 1 | 0 |    0.0 M | 0 | 100 % |   14.7 M · 7 min de hilo (n=8) |
| GATES | 18 |    5.6 M | 3 | 0 |    0.0 M | 0 | 95 % |   14.7 M · 8 min de hilo (n=8) |
| PDF | 13 |    4.8 M | 2 | 0 |    0.0 M | 0 | 38 % |    9.4 M · 4 min de hilo (n=8) |
| **TOTAL DOCS** | 88 |   24.0 M | 23 | 0 |    0.0 M | 0 | 70 % |   79.1 M · 48 min de hilo (n=8) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 14 |    5.0 M | 4 | 0 |    0.0 M | 0 | 0 % |    7.9 M · 4 min de hilo (n=8) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 28 |    9.0 M | 16 | 0 |    0.0 M | 0 | 31 % |   76.9 M · 38 min de hilo (n=8) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 39 |   11.5 M | 21 | 53 |   10.5 M | 34 | 68 % |  103.1 M · 25 min de hilo (n=8) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
