# R68 — costo de la renovación (medido 2026-10-02 02:07) · actividad 2026-09-28T16:00 → 2026-10-02T01:42

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 15 |    5.4 M | 4 | 16 |    3.0 M | 6 | 100 % |    0.5 M · 0 min de hilo (n=5) |
| REFERENCIAS | 153 |   39.1 M | 93 | 104 |   12.5 M | 51 | 67 % |   17.9 M · 18 min de hilo (n=5) |
| GUION | 12 |    2.0 M | 1 | 0 |    0.0 M | 0 | 53 % |   10.9 M · 6 min de hilo (n=5) |
| BLOQUES | 58 |   13.9 M | 7 | 20 |    3.0 M | 9 | 75 % |   19.5 M · 8 min de hilo (n=5) |
| GATES | 40 |   12.9 M | 8 | 20 |    4.3 M | 2 | 85 % |   24.2 M · 12 min de hilo (n=5) |
| PDF | 36 |   11.8 M | 6 | 5 |    0.6 M | 0 | 66 % |   10.4 M · 4 min de hilo (n=5) |
| **TOTAL DOCS** | 314 |   85.0 M | 119 | 166 |   23.4 M | 68 | 72 % |   78.7 M · 51 min de hilo (n=5) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 30 |    7.6 M | 5 | 0 |    0.0 M | 0 | 0 % |    8.1 M · 4 min de hilo (n=5) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 316 |   90.0 M | 122 | 21 |    2.8 M | 8 | 55 % |   86.7 M · 42 min de hilo (n=5) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 134 |   30.2 M | 60 | 176 |   23.9 M | 83 | 87 % |  475.1 M · 27 min de hilo (n=5) |

tokens = reales (input + caché + output) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
