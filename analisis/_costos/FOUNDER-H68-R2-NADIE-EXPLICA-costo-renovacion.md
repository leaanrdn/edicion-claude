# FOUNDER-H68-R2-NADIE-EXPLICA — costo de la renovación (medido 2026-10-30 22:35) · actividad 2026-10-28T23:24 → 2026-10-30T22:34

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| REFERENCIAS | 2 |    0.3 M | 0 | 19 |    2.5 M | 6 | 26 % |   17.1 M · 17 min de hilo (n=12) |
| GATES | 4 |    0.6 M | 0 | 0 |    0.0 M | 0 | 100 % |    9.3 M · 5 min de hilo (n=12) |
| PDF | 4 |    0.6 M | 2 | 10 |    1.5 M | 4 | 21 % |    5.5 M · 2 min de hilo (n=12) |
| **TOTAL DOCS** | 10 |    1.5 M | 2 | 30 |    4.0 M | 10 | 32 % |   57.7 M · 29 min de hilo (n=12) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 5 |    0.8 M | 1 | 0 |    0.0 M | 0 | 0 % |    6.1 M · 4 min de hilo (n=12) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 8 |    1.0 M | 2 | 40 |    6.1 M | 11 | 36 % |   17.6 M · 16 min de hilo (n=12) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 52 |    6.6 M | 10 | 370 |   36.5 M | 106 | 71 % |   15.0 M · 13 min de hilo (n=12) |

**Unidades (todas las etapas)** — hilo: CRUDO 10.0 M · EQ 1.7 M · EQ_MODELO 3.1 M · 76 pasos · agentes: CRUDO 46.7 M · EQ 8.0 M · EQ_MODELO 11.2 M · 440 pasos
por modelo: opus-5-5 273p 37.5 M (eq_modelo 11.1 M) · sonnet-5-5 242p 19.1 M (eq_modelo 3.1 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
