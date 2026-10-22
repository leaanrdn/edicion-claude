# R71 — costo de la renovación (medido 2026-10-03 18:34) · actividad 2026-10-02T13:43 → 2026-10-03T18:31

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 3 |    0.7 M | 1 | 0 |    0.0 M | 0 | 100 % |    1.8 M · 3 min de hilo (n=7) |
| REFERENCIAS | 40 |   14.4 M | 17 | 88 |   14.0 M | 108 | 59 % |   19.5 M · 18 min de hilo (n=7) |
| BLOQUES | 10 |    2.6 M | 2 | 0 |    0.1 M | 0 | 58 % |   15.2 M · 7 min de hilo (n=7) |
| GATES | 10 |    3.3 M | 2 | 0 |    0.0 M | 0 | 84 % |   16.5 M · 8 min de hilo (n=7) |
| PDF | 4 |    1.5 M | 0 | 0 |    0.0 M | 0 | 86 % |   10.4 M · 4 min de hilo (n=7) |
| **TOTAL DOCS** | 66 |   22.4 M | 22 | 88 |   14.1 M | 108 | 62 % |   80.8 M · 51 min de hilo (n=7) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 6 |    4.5 M | 1 | 0 |    0.0 M | 0 | 0 % |    8.1 M · 4 min de hilo (n=7) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 10 |    4.6 M | 13 | 68 |   15.4 M | 43 | 46 % |   80.9 M · 42 min de hilo (n=7) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 2 |    1.4 M | 1 | 12 |    2.4 M | 6 | 71 % |  153.5 M · 27 min de hilo (n=7) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
