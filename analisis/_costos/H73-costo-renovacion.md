# H73 — costo de la renovación (medido 2026-11-06 13:56) · actividad 2026-11-06T11:12 → 2026-11-06T13:49

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| DESCARGA | 13 |    1.9 M | 2 | 11 |    1.2 M | 4 | 49 % |    1.7 M · 1 min de hilo (n=17) |
| REFERENCIAS | 34 |    5.0 M | 5 | 14 |    1.2 M | 4 | 43 % |   12.2 M · 9 min de hilo (n=17) |
| GUION | 1 |    0.2 M | 0 | 0 |    0.0 M | 0 | 20 % |    0.9 M · 1 min de hilo (n=17) |
| BLOQUES | 1 |    0.1 M | 0 | 0 |    0.0 M | 0 | 27 % |    2.9 M · 1 min de hilo (n=17) |
| GATES | 10 |    1.8 M | 2 | 6 |    0.9 M | 1 | 38 % |    5.3 M · 2 min de hilo (n=17) |
| PDF | 0 |    0.0 M | 0 | 2 |    0.4 M | 0 | 25 % |    3.6 M · 2 min de hilo (n=17) |
| **TOTAL DOCS** | 59 |    9.0 M | 10 | 34 |    3.6 M | 9 | 43 % |   36.1 M · 22 min de hilo (n=17) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 1 |    0.2 M | 0 | 0 |    0.0 M | 0 | 0 % |    2.7 M · 2 min de hilo (n=17) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 8 |    1.2 M | 2 | 1 |    0.2 M | 0 | 49 % |    7.9 M · 4 min de hilo (n=17) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 1 |    0.2 M | 0 | 0 |    0.0 M | 0 | 36 % |    8.0 M · 4 min de hilo (n=17) |

**Unidades (todas las etapas)** — hilo: CRUDO 10.5 M · EQ 1.7 M · EQ_MODELO 3.1 M · 69 pasos · agentes: CRUDO 3.8 M · EQ 1.1 M · EQ_MODELO 1.1 M · 34 pasos
por modelo: opus-5-5 69p 10.5 M (eq_modelo 3.1 M) · sonnet-5-5 34p 3.8 M (eq_modelo 1.1 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
