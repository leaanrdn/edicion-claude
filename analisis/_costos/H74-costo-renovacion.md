# H74 — costo de la renovación (medido 2026-11-12 18:19) · actividad 2026-11-07T19:47 → 2026-11-12T18:18

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 4 |    0.7 M | 1 | 26 |    3.4 M | 6 | 38 % |    2.2 M · 1 min de hilo (n=18) |
| REFERENCIAS | 58 |    9.5 M | 18 | 11 |    1.5 M | 2 | 27 % |   12.1 M · 9 min de hilo (n=18) |
| GUION | 2 |    0.4 M | 1 | 5 |    0.5 M | 1 | 47 % |    0.9 M · 1 min de hilo (n=18) |
| BLOQUES | 18 |    2.5 M | 3 | 96 |   13.3 M | 20 | 61 % |    2.6 M · 1 min de hilo (n=18) |
| GATES | 57 |    8.8 M | 14 | 105 |   15.9 M | 23 | 57 % |    4.7 M · 2 min de hilo (n=18) |
| PDF | 24 |    4.2 M | 5 | 117 |   17.0 M | 20 | 54 % |    3.5 M · 2 min de hilo (n=18) |
| **TOTAL DOCS** | 163 |   26.0 M | 41 | 360 |   51.6 M | 71 | 52 % |   34.3 M · 19 min de hilo (n=18) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 64 |    9.2 M | 21 | 849 |  161.8 M | 134 | 0 % |    2.4 M · 1 min de hilo (n=18) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 161 |   25.5 M | 40 | 314 |   56.4 M | 71 | 20 % |    7.7 M · 4 min de hilo (n=18) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 291 |   45.3 M | 64 | 605 |   73.4 M | 144 | 56 % |    6.4 M · 3 min de hilo (n=18) |

**Unidades (todas las etapas)** — hilo: CRUDO 106.0 M · EQ 17.0 M · EQ_MODELO 31.5 M · 678 pasos · agentes: CRUDO 343.2 M · EQ 47.7 M · EQ_MODELO 59.4 M · 2128 pasos
por modelo: sonnet-5-5 1355p 235.3 M (eq_modelo 30.1 M) · opus-5-5 1451p 213.9 M (eq_modelo 60.8 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
