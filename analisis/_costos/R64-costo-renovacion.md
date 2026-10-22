# R64 — costo de la renovación (medido 2026-10-01 20:00) · actividad 2026-09-19T22:16 → 2026-09-30T23:24

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 10 |    3.5 M | 3 | 1 |    0.2 M | 0 | 54 % | sin base |
| REFERENCIAS | 61 |   17.6 M | 25 | 64 |    9.4 M | 16 | 37 % | sin base |
| GUION | 122 |   37.4 M | 25 | 6 |    1.2 M | 1 | 28 % | sin base |
| BLOQUES | 126 |   58.9 M | 24 | 0 |    0.0 M | 0 | 75 % | sin base |
| GATES | 65 |   27.7 M | 19 | 0 |    0.0 M | 0 | 71 % | sin base |
| PDF | 62 |   27.5 M | 10 | 1 |    0.1 M | 0 | 45 % | sin base |
| **TOTAL DOCS** | 447 |  172.5 M | 105 | 72 |   10.9 M | 17 | 50 % | sin base |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 168 |   59.1 M | 35 | 0 |    0.0 M | 0 | 0 % | sin base |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 1151 |  561.5 M | 340 | 20 |    2.8 M | 4 | 48 % | sin base |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 1048 |  379.5 M | 462 | 399 |  123.3 M | 118 | 59 % | sin base |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
