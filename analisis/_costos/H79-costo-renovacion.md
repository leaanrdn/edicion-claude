# H79 — costo de la renovación (medido 2026-11-24 04:13) · actividad 2026-08-20T17:04 → 2026-11-24T04:11

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 50 |    7.9 M | 9 | 58 |    8.1 M | 20 | 59 % |    2.6 M · 1 min de hilo (n=19) |
| REFERENCIAS | 14 |    2.4 M | 4 | 66 |    6.3 M | 10 | 73 % |   12.1 M · 9 min de hilo (n=19) |
| BLOQUES | 23 |    3.5 M | 2 | 0 |    0.0 M | 0 | 65 % |    2.8 M · 1 min de hilo (n=19) |
| GATES | 74 |   10.4 M | 10 | 0 |    0.0 M | 0 | 58 % |    6.1 M · 2 min de hilo (n=19) |
| PDF | 6 |    1.0 M | 1 | 0 |    0.0 M | 0 | 50 % |    3.6 M · 2 min de hilo (n=19) |
| **TOTAL DOCS** | 167 |   25.2 M | 24 | 124 |   14.3 M | 31 | 63 % |   36.1 M · 22 min de hilo (n=19) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 9 |    4.0 M | 5 | 0 |    0.0 M | 0 | 0 % |    2.7 M · 2 min de hilo (n=19) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 1 |    0.1 M | 0 | 3 |    0.4 M | 0 | 35 % |    7.9 M · 4 min de hilo (n=19) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 16 |   10.1 M | 13 | 0 |    0.0 M | 0 | 13 % |    8.0 M · 4 min de hilo (n=19) |

**Unidades (todas las etapas)** — hilo: CRUDO 39.5 M · EQ 5.7 M · EQ_MODELO 10.4 M · 193 pasos · agentes: CRUDO 14.7 M · EQ 4.0 M · EQ_MODELO 4.0 M · 127 pasos
por modelo: opus-5-5 173p 26.3 M (eq_modelo 7.6 M) · sonnet-5-5 127p 14.7 M (eq_modelo 4.0 M) · opus-5 20p 13.2 M (eq_modelo 2.8 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
