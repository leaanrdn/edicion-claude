# R66 — costo de la renovación (medido 2026-10-01 20:00) · actividad 2026-09-20T18:00 → 2026-09-30T22:02

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 1 |    0.3 M | 0 | 0 |    0.0 M | 0 | 83 % |    3.6 M · 3 min de hilo (n=2) |
| REFERENCIAS | 36 |   12.4 M | 18 | 29 |    4.0 M | 16 | 58 % |   24.3 M · 16 min de hilo (n=2) |
| GUION | 31 |    9.8 M | 6 | 6 |    1.6 M | 2 | 68 % |   24.9 M · 15 min de hilo (n=2) |
| BLOQUES | 47 |   18.9 M | 8 | 12 |    3.3 M | 2 | 84 % |   57.9 M · 26 min de hilo (n=2) |
| GATES | 42 |   15.4 M | 8 | 6 |    1.4 M | 1 | 83 % |   27.9 M · 19 min de hilo (n=2) |
| PDF | 23 |    8.3 M | 4 | 16 |    3.4 M | 5 | 72 % |   29.2 M · 11 min de hilo (n=2) |
| **TOTAL DOCS** | 181 |   64.9 M | 45 | 69 |   13.7 M | 26 | 73 % |  167.8 M · 90 min de hilo (n=2) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 24 |    7.2 M | 3 | 0 |    0.0 M | 0 | 0 % |   52.2 M · 33 min de hilo (n=2) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 161 |   57.5 M | 34 | 159 |   51.1 M | 72 | 59 % |  422.9 M · 255 min de hilo (n=2) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 121 |   28.8 M | 22 | 1986 |  453.5 M | 639 | 93 % |  653.1 M · 274 min de hilo (n=2) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
