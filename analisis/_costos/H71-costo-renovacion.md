# H71 — costo de la renovación (medido 2026-11-06 13:56) · actividad 2026-11-06T11:12 → 2026-11-06T13:50

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 5 |    0.9 M | 1 | 46 |    5.7 M | 20 | 51 % |    1.7 M · 1 min de hilo (n=15) |
| REFERENCIAS | 48 |    7.5 M | 7 | 66 |    5.3 M | 19 | 52 % |   13.2 M · 10 min de hilo (n=15) |
| GUION | 5 |    0.9 M | 0 | 0 |    0.0 M | 0 | 84 % |    1.0 M · 1 min de hilo (n=15) |
| BLOQUES | 1 |    0.1 M | 0 | 5 |    0.6 M | 1 | 58 % |    3.0 M · 1 min de hilo (n=15) |
| GATES | 9 |    1.5 M | 2 | 39 |    6.1 M | 6 | 67 % |    5.6 M · 2 min de hilo (n=15) |
| PDF | 2 |    0.3 M | 0 | 8 |    1.6 M | 1 | 29 % |    3.7 M · 2 min de hilo (n=15) |
| **TOTAL DOCS** | 69 |   11.2 M | 11 | 164 |   19.2 M | 46 | 54 % |   37.8 M · 23 min de hilo (n=15) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 10 |    1.6 M | 1 | 19 |    3.0 M | 6 | 35 % |    8.9 M · 13 min de hilo (n=15) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 1 |    0.2 M | 0 | 0 |    0.0 M | 0 | 36 % |   17.1 M · 10 min de hilo (n=15) |

**Unidades (todas las etapas)** — hilo: CRUDO 12.9 M · EQ 1.9 M · EQ_MODELO 3.6 M · 81 pasos · agentes: CRUDO 22.2 M · EQ 5.9 M · EQ_MODELO 5.9 M · 183 pasos
por modelo: sonnet-5-5 183p 22.2 M (eq_modelo 5.9 M) · opus-5-5 81p 12.9 M (eq_modelo 3.6 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
