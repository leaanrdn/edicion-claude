# H72 — costo de la renovación (medido 2026-11-06 13:56) · actividad 2026-11-06T11:12 → 2026-11-06T13:51

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 16 |    2.6 M | 3 | 24 |    2.9 M | 13 | 51 % |    1.4 M · 1 min de hilo (n=16) |
| REFERENCIAS | 21 |    3.4 M | 3 | 28 |    2.3 M | 6 | 52 % |   12.8 M · 10 min de hilo (n=16) |
| GUION | 1 |    0.2 M | 0 | 0 |    0.0 M | 0 | 20 % |    1.0 M · 1 min de hilo (n=16) |
| BLOQUES | 1 |    0.1 M | 0 | 2 |    0.3 M | 0 | 45 % |    3.0 M · 1 min de hilo (n=16) |
| GATES | 16 |    2.9 M | 2 | 24 |    3.7 M | 3 | 48 % |    5.5 M · 2 min de hilo (n=16) |
| PDF | 8 |    1.5 M | 1 | 4 |    0.7 M | 0 | 14 % |    3.6 M · 2 min de hilo (n=16) |
| **TOTAL DOCS** | 64 |   10.7 M | 9 | 81 |    9.8 M | 23 | 47 % |   37.2 M · 23 min de hilo (n=16) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 3 |    0.4 M | 0 | 0 |    0.0 M | 0 | 0 % |    3.6 M · 2 min de hilo (n=16) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 4 |    0.7 M | 1 | 10 |    1.4 M | 3 | 40 % |    8.4 M · 8 min de hilo (n=16) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 1 |    0.2 M | 0 | 0 |    0.0 M | 0 | 36 % |   12.6 M · 8 min de hilo (n=16) |

**Unidades (todas las etapas)** — hilo: CRUDO 11.9 M · EQ 1.8 M · EQ_MODELO 3.3 M · 72 pasos · agentes: CRUDO 11.2 M · EQ 3.0 M · EQ_MODELO 3.0 M · 92 pasos
por modelo: opus-5-5 72p 11.9 M (eq_modelo 3.3 M) · sonnet-5-5 92p 11.2 M (eq_modelo 3.0 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
