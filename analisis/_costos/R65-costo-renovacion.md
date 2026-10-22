# R65 — costo de la renovación (medido 2026-10-01 20:00) · actividad 2026-09-19T22:16 → 2026-09-30T23:24

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 12 |    3.4 M | 3 | 1 |    0.2 M | 0 | 53 % |    3.7 M · 3 min de hilo (n=1) |
| REFERENCIAS | 28 |    8.2 M | 6 | 84 |   13.4 M | 20 | 37 % |   26.9 M · 25 min de hilo (n=1) |
| GUION | 34 |    9.6 M | 6 | 9 |    1.7 M | 2 | 58 % |   38.6 M · 25 min de hilo (n=1) |
| BLOQUES | 167 |   56.3 M | 27 | 4 |    0.6 M | 0 | 77 % |   58.9 M · 24 min de hilo (n=1) |
| GATES | 83 |   28.1 M | 19 | 0 |    0.0 M | 0 | 69 % |   27.7 M · 19 min de hilo (n=1) |
| PDF | 74 |   30.7 M | 12 | 1 |    0.1 M | 0 | 48 % |   27.6 M · 10 min de hilo (n=1) |
| **TOTAL DOCS** | 399 |  136.2 M | 74 | 98 |   15.9 M | 22 | 60 % |  183.4 M · 105 min de hilo (n=1) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 166 |   45.3 M | 31 | 0 |    0.0 M | 0 | 0 % |   59.1 M · 35 min de hilo (n=1) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 619 |  255.5 M | 170 | 116 |   25.9 M | 40 | 50 % |  564.3 M · 340 min de hilo (n=1) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 287 |   80.6 M | 85 | 3285 |  722.7 M | 900 | 92 % |  502.9 M · 462 min de hilo (n=1) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
