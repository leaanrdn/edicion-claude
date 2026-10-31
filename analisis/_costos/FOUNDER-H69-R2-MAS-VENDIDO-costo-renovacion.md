# FOUNDER-H69-R2-MAS-VENDIDO — costo de la renovación (medido 2026-10-31 00:24) · actividad 2026-10-28T23:24 → 2026-10-31T00:22

| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |
|---|---|---|---|---|---|---|---|---|
| REFERENCIAS | 2 |    0.3 M | 0 | 9 |    1.0 M | 3 | 19 % |   14.3 M · 17 min de hilo (n=13) |
| GATES | 2 |    0.3 M | 0 | 0 |    0.0 M | 0 | 100 % |    5.6 M · 3 min de hilo (n=13) |
| PDF | 8 |    1.1 M | 3 | 18 |    2.5 M | 5 | 29 % |    4.9 M · 2 min de hilo (n=13) |
| **TOTAL DOCS** | 12 |    1.7 M | 3 | 26 |    3.5 M | 8 | 30 % |   41.7 M · 24 min de hilo (n=13) |
| OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones) | 8 |    1.0 M | 1 | 0 |    0.0 M | 0 | 0 % |    5.0 M · 4 min de hilo (n=13) |
| SISTEMA (herramientas y reglas escritas durante la tanda) | 6 |    0.8 M | 2 | 20 |    2.4 M | 4 | 26 % |   14.9 M · 16 min de hilo (n=13) |
| EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py) | 78 |    9.7 M | 11 | 246 |   25.4 M | 117 | 76 % |   17.1 M · 10 min de hilo (n=13) |

**Unidades (todas las etapas)** — hilo: CRUDO 13.1 M · EQ 2.1 M · EQ_MODELO 3.8 M · 104 pasos · agentes: CRUDO 31.4 M · EQ 5.0 M · EQ_MODELO 6.0 M · 292 pasos
por modelo: sonnet-5-5 232p 23.5 M (eq_modelo 3.6 M) · opus-5-5 165p 21.0 M (eq_modelo 6.2 M)

tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).
Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto.
