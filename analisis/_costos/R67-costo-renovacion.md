# R67 — costo de la renovación (medido 2026-10-01 20:00) · actividad 2026-09-26T14:57 → 2026-09-30T23:23

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 2 |    0.4 M | 0 | 0 |    0.0 M | 0 | 91 % |    3.6 M · 3 min de hilo (n=3) |
| REFERENCIAS | 27 |    9.2 M | 24 | 58 |    8.8 M | 26 | 58 % |   21.7 M · 18 min de hilo (n=3) |
| GUION | 19 |    5.7 M | 4 | 7 |    1.3 M | 2 | 72 % |   11.4 M · 6 min de hilo (n=3) |
| BLOQUES | 37 |   14.6 M | 6 | 34 |    5.9 M | 6 | 82 % |   56.9 M · 24 min de hilo (n=3) |
| GATES | 51 |   23.1 M | 12 | 19 |    4.2 M | 4 | 86 % |   27.7 M · 19 min de hilo (n=3) |
| PDF | 29 |   10.3 M | 4 | 30 |    6.3 M | 6 | 69 % |   27.6 M · 10 min de hilo (n=3) |
| **TOTAL DOCS** | 166 |   63.2 M | 51 | 148 |   26.5 M | 45 | 73 % |  150.0 M · 74 min de hilo (n=3) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 21 |    8.1 M | 4 | 0 |    0.0 M | 0 | 0 % |   45.3 M · 31 min de hilo (n=3) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 174 |   65.5 M | 42 | 94 |   21.2 M | 36 | 56 % |  281.4 M · 170 min de hilo (n=3) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 144 |   38.8 M | 27 | 1804 |  436.3 M | 571 | 94 % |  534.1 M · 85 min de hilo (n=3) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
