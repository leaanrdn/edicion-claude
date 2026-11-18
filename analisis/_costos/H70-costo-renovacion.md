# H70 — costo de la renovación (medido 2026-11-06 13:56) · actividad 2026-10-21T12:21 → 2026-11-06T13:50

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 10 |    1.5 M | 1 | 49 |    6.2 M | 13 | 62 % |    1.2 M · 1 min de hilo (n=14) |
| REFERENCIAS | 38 |    5.7 M | 6 | 45 |    3.8 M | 10 | 54 % |   13.8 M · 13 min de hilo (n=14) |
| GUION | 7 |    1.2 M | 1 | 0 |    0.0 M | 0 | 17 % |    0.9 M · 1 min de hilo (n=14) |
| BLOQUES | 3 |    0.4 M | 0 | 12 |    1.9 M | 1 | 68 % |    3.5 M · 1 min de hilo (n=14) |
| GATES | 11 |    1.7 M | 2 | 86 |   14.1 M | 11 | 63 % |    5.6 M · 3 min de hilo (n=14) |
| PDF | 16 |    2.9 M | 2 | 13 |    2.9 M | 2 | 28 % |    4.3 M · 2 min de hilo (n=14) |
| **TOTAL DOCS** | 84 |   13.5 M | 13 | 205 |   28.8 M | 37 | 56 % |   38.3 M · 23 min de hilo (n=14) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 14 |    2.1 M | 4 | 20 |    3.0 M | 6 | 47 % |   11.8 M · 14 min de hilo (n=14) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 2 |    0.4 M | 0 | 0 |    0.0 M | 0 | 18 % |   25.4 M · 11 min de hilo (n=14) |

**Unidades (todas las etapas)** — hilo: CRUDO 16.1 M · EQ 2.3 M · EQ_MODELO 4.2 M · 101 pasos · agentes: CRUDO 31.9 M · EQ 6.1 M · EQ_MODELO 6.1 M · 226 pasos
por modelo: sonnet-5-5 226p 31.9 M (eq_modelo 6.1 M) · opus-5-5 101p 16.1 M (eq_modelo 4.2 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
