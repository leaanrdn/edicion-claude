# R74 — costo de la renovación (medido 2026-10-09 20:32) · actividad 2026-10-06T21:04 → 2026-10-09T20:29

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 17 |    5.7 M | 2 | 23 |    3.5 M | 13 | 83 % |    2.6 M · 2 min de hilo (n=10) |
| REFERENCIAS | 73 |   18.6 M | 17 | 27 |    3.4 M | 7 | 75 % |   19.7 M · 18 min de hilo (n=10) |
| GUION | 12 |    4.2 M | 1 | 0 |    0.0 M | 0 | 80 % |    1.5 M · 1 min de hilo (n=10) |
| BLOQUES | 54 |   12.3 M | 6 | 0 |    0.0 M | 0 | 79 % |    9.2 M · 4 min de hilo (n=10) |
| GATES | 55 |   15.4 M | 7 | 0 |    0.1 M | 0 | 73 % |    9.2 M · 6 min de hilo (n=10) |
| PDF | 21 |    3.5 M | 2 | 0 |    0.0 M | 0 | 48 % |    7.3 M · 3 min de hilo (n=10) |
| **TOTAL DOCS** | 232 |   59.7 M | 35 | 50 |    7.0 M | 20 | 75 % |   59.5 M · 34 min de hilo (n=10) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 20 |    2.7 M | 4 | 0 |    0.0 M | 0 | 0 % |    7.4 M · 4 min de hilo (n=10) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 80 |   17.5 M | 16 | 1 |    0.1 M | 0 | 60 % |   42.3 M · 25 min de hilo (n=10) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 17 |    2.7 M | 4 | 16 |    2.3 M | 3 | 65 % |   37.3 M · 22 min de hilo (n=10) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
