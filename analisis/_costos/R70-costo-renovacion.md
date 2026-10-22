# R70 — costo de la renovación (medido 2026-10-03 18:32) · actividad 2026-10-01T20:01 → 2026-10-03T18:31

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 6 |    1.6 M | 4 | 0 |    0.0 M | 0 | 100 % |    2.1 M · 2 min de hilo (n=6) |
| REFERENCIAS | 26 |   10.2 M | 9 | 120 |   17.4 M | 148 | 62 % |   19.8 M · 21 min de hilo (n=6) |
| BLOQUES | 8 |    2.8 M | 1 | 0 |    0.1 M | 0 | 84 % |   18.5 M · 8 min de hilo (n=6) |
| GATES | 17 |    5.6 M | 2 | 0 |    0.0 M | 0 | 96 % |   20.5 M · 10 min de hilo (n=6) |
| PDF | 4 |    1.5 M | 0 | 0 |    0.0 M | 0 | 86 % |   11.4 M · 5 min de hilo (n=6) |
| **TOTAL DOCS** | 60 |   21.7 M | 17 | 121 |   17.5 M | 149 | 68 % |   89.8 M · 63 min de hilo (n=6) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 16 |    9.1 M | 4 | 0 |    0.0 M | 0 | 0 % |    7.9 M · 5 min de hilo (n=6) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 17 |    5.8 M | 4 | 68 |   15.4 M | 43 | 46 % |   89.7 M · 82 min de hilo (n=6) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 2 |    1.5 M | 2 | 14 |    2.6 M | 6 | 75 % |  314.3 M · 44 min de hilo (n=6) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
