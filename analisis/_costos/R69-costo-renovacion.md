# R69 — costo de la renovación (medido 2026-10-01 20:00) · actividad 2026-09-28T16:00 → 2026-10-01T00:57

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 0 |    0.0 M | 0 | 7 |    1.2 M | 4 | 100 % |    1.2 M · 0 min de hilo (n=5) |
| REFERENCIAS | 20 |    5.6 M | 6 | 17 |    1.7 M | 6 | 76 % |   21.1 M · 24 min de hilo (n=5) |
| GUION | 5 |    0.8 M | 1 | 0 |    0.0 M | 0 | 50 % |   10.9 M · 6 min de hilo (n=5) |
| BLOQUES | 4 |    0.7 M | 0 | 2 |    0.4 M | 0 | 67 % |   21.8 M · 8 min de hilo (n=5) |
| GATES | 6 |    1.5 M | 1 | 6 |    1.1 M | 1 | 79 % |   24.5 M · 12 min de hilo (n=5) |
| PDF | 20 |    6.1 M | 2 | 1 |    0.1 M | 0 | 56 % |   10.6 M · 4 min de hilo (n=5) |
| **TOTAL DOCS** | 55 |   14.7 M | 11 | 33 |    4.6 M | 11 | 71 % |   78.7 M · 74 min de hilo (n=5) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 4 |    0.6 M | 0 | 0 |    0.0 M | 0 | 0 % |    8.1 M · 4 min de hilo (n=5) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 14 |    4.9 M | 2 | 15 |    1.7 M | 4 | 47 % |   89.8 M · 100 min de hilo (n=5) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 1 |    0.3 M | 0 | 0 |    0.0 M | 0 | 42 % |  475.1 M · 27 min de hilo (n=5) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
