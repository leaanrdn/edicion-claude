# H77 (sistema) vs MAGIC CLEAN (a mano) — de la generación a la entrega
Medido 2026-11-18, sólo lectura. Tipos: M = MEDIDO · D = DERIVADO · E = ESTIMADO. 1 % semanal = 11,7 M eq (Magic) / ≈12 M EQ_MODELO (H77, `costo_total_renovada.py`); criterio cache_read×0,1 · cache_creation×1,25 · output×5.

## Alcance y exclusiones
- **H77** = Velia, 6 réplicas de refs (ad1–ad6), 316,0 s en total (5,27 min). Sin b-roll (job.json broll/inserts vacíos; `_CLIPS.md` «b-roll 0/0»). Costo del script `costo_total_renovada.py H77` (corrida 18-11, 13-11 18:47 → 18-11 00:08). «SISTEMA» (7,08 %) = trabajo de mejorar herramientas que menciona H77, NO producción de las piezas: se muestra aparte. Foto vieja del 16-11 01:21: 5,1 % total (SISTEMA 1,27 %).
- **MAGIC** = 1 pieza de 50,23 s (0,837 min). Costo medido sobre `3e71df52` (principal, dedup por message.id) + 6 de sus 7 subagents, **desde 14-11 22:02 hasta 15-11 01:35** (entrega de la versión Ingredientes). **Excluido**: agente `cf-maqueta-ing` (maqueta Cola Flow, 2,05 M = 0,18 %), todo después de 01:35 (pregunta de costo, avatar, limpieza; 0,3 M+). La sesión 61fce5df (ZENLY, 14-11 17:31–21:44) NO es Magic. Dentro del coordinador hay ≈1,5 M (0,12 %) que por palabra clave es «arreglar Cola Flow / reglas» (E): queda incluido en el total.
- El chat dijo a las 02:02 «2,07 % hasta v3» y 02:28 «0,56 % el rehacer»: usaba otro cálculo del coordinador (14,6 M vs 8,8 M mío). Aquí vale el cálculo con el criterio de costo_agentes.py.

## Tabla comparativa
| métrica | H77 total (6 piezas) | H77 por pieza (÷6) | MAGIC CLEAN (1 pieza) |
|---|---|---|---|
| Duración final | 316,0 s (M) | 52,7 s (rango 49,2–59,6) | 50,2 s (M) |
| COSTO GENERACIÓN (REFS+DOCS+FLOW) | 2,04 % (M; REFS 0,51 · DOCS 0,11 · FLOW 1,42) | 0,34 % | 1,85 % (M/D: 16,2 M agentes Flow + ≈5,4 M coordinador) |
| COSTO EDICIÓN | 2,85 % (M) | 0,48 % | 0,28 % (D: ≈3,3 M, v1→v6) |
| COSTO ENTREGA | 0,04 % (M) | 0,01 % | 0,01 % (D) |
| **TOTAL producción** | **4,93 %** (M) | **0,82 %** | **2,14 %** (M; 2,02 % sin lo de «sistema») |
| + SISTEMA (mejoras mientras tanto) | +7,08 % → 12,0 % | +1,18 % | n/a (incluido ≈0,12 %) |
| Costo por minuto de video final | 0,94 %/min (2,28 con SISTEMA) (D) | — | 2,56 %/min (D) |
| · generación por min | 0,39 %/min | | 2,21 %/min |
| · edición por min | 0,54 %/min | | 0,34 %/min |
| Tiempo reloj total | 15-11 17:43 (refs) → 16-11 01:17 última entrega ≈ 7,6 h (M mtimes) + REFS del 13-11 (sin hora) | ad3 23 min de pasos … ad6 3,5 h (M pasos) | 14-11 22:03 → 15-11 01:35 = 3 h 32 min (M) |
| · planificación / docs | refs 17:43–18:25, queue 19:38 (M) | | 22:03–22:44 = 41 min (D) |
| · Flow generación | bajadas 15-11 19:23 → 16-11 01:12 ≈ 5,8 h, desatendido por Cola Flow (M mtimes) | | v1: 22:44→00:02 = 78 min (M bitácora + bajadas); redo Ingredientes 01:00→01:22 = 22 min |
| · edición | pasos 20:48→01:18 = 4,5 h de reloj; suma comandos 213 min; cierre 109 min; sin atribuir 120 min (44 %) (M `_TIEMPOS`) | 23 min (ad3) … 3,5 h (ad6) | v1–v3: 00:02→00:15 = 13 min; v4–v6: 01:22→01:35 = 13 min (D transcripción) |
| · entrega | copia a FINAL CLAUDE, ~0 | | ~0 |
| Clips VIDEO generados | a-roll: cola original 51 (62 gens: 40 omni×1 + 11 lp×2) + ≈17 ítems de reintento en 7 colas (E, pueden solaparse); 0 b-roll; 30 imágenes | | 77 video (36 a-roll = 18×2 Fotogramas + 18×2 Ingredientes · 41 b-roll) + 44 imágenes (3 madres + 41) (M) |
| Videos bajados / usados | 110 mp4 bajados → 57–66 usados (ad4 reutiliza clips ref1; 66 takes) | | 77 → 33 usados (9 a-roll + 24 b-roll) |
| Desperdicio de clips | 40–48 % (44–53 de 110) (D) | | 57 % (44 de 77); 18 a-roll (23 %) perdidos por la regla Fotograma→Ingredientes |
| Avisos «actividad inusual» | cola registra avisos [] ; no hay bitácora H77 con avisos → NO MEDIDO | | 0 (bitácora «sin aviso») |
| Regeneraciones / fallos Flow | ref6 (jueza) 66 bajadas, ref2×2 v2, ref6v2 ×6, v3–v5 (M colas) | | B30 rehecha 1×; B37/B39 «no se pudo generar el audio» (3 fallos); B38 sin imagen; 18 a-roll rehechos |
| Rondas / versiones | 6 piezas · cierres rojos 6 (ad1×2, ad4×2, ad5, ad6) · 3 de 6 verdes al 1.er cierre · ≈5 correcciones post-entrega 16-11 (logs: ad1 sin-música, ad2 manos, ad2 polvo, ad5 corte27 ×2, ad6 jueza-cerca) (M/E) | ≈1 correccion/pieza | 6 versiones (PRUEBA, v2, v3 Fotograma; v4 Ingredientes; v5, v6 arreglo de fugas/cortes) (M mtimes); 1 corrección de Leandro («a-roll SIEMPRE Ingredientes») = rehacer |
| Comandos fallidos | 67 comandos · 94 min (M): qa_build 21/43 min, etapa_texto 17/23 min, cierre 6/18 min | 11 c./16 min | no medido (sin hook); 3 errores Flow |
| Planos (shots) | 66 takes (M timeline) | 9 / 11 / 11 / 9 / 9 / 17 | 37 (M scene 0,2 = memoria) |
| Plano cada X s | 4,79 s | ad6 3,09 … ad5 5,72 | 1,36 s |
| Mediana de plano | 5,03 s | ad6 2,60 … ad5 5,93 | 1,23 s |
| Máximo de plano | 8,43 s | | 3,30 s |
| Planos > 4 s | 49/66 (74 %) | | 0/37 |
| % b-roll (tiempo en pantalla) | 0 % (M) | | 70,6 % (35,4 s de 50,2; 24 overlays) (M) |

## Por pieza H77 (planos y edición)
| pieza | dur s | planos | cada s | mediana s | máx s | cierres rojos | editores | pasos (suma cmds) |
|---|---|---|---|---|---|---|---|---|
| ad1 | 49,2 | 9 | 5,47 | 4,97 | 8,10 | 2 | 1 | 47 min |
| ad2 | 59,6 | 11 | 5,42 | 5,57 | 7,37 | 0 | 1 | 31 min |
| ad3 | 53,8 | 11 | 4,89 | 5,00 | 8,10 | 0 | 1 | 19 min |
| ad4 | 49,3 | 9 | 5,48 | 4,97 | 8,20 | 2 | 1 | 45 min |
| ad5 | 51,5 | 9 | 5,72 | 5,93 | 8,43 | 1 | 1 | 35 min |
| ad6 | 52,6 | 17 | 3,09 | 2,60 | 5,83 | 1 | 2 | 36 min |
(planos = takes del timeline; scene-detect subcuenta en animación 3D: 6–19.)

## Magic: etapas de costo
- Agentes Flow v1 (p1 5,09 · p2 5,17 · bajadas 3,23) = 13,49 M (1,15 %). Redo Ingredientes (p1 0,93 · p2 0,73 · bajadas 1,08) = 2,74 M (0,23 %). Coordinador 22:03–01:35 = 8,82 M (0,75 %). Total 25,05 M = 2,14 %.

## Conclusiones
1. Por pieza el sistema es ~2,6× más barato (0,82 % vs 2,14 %), pero por minuto de video sólo ~2,7× más caro el manual (2,56 vs 0,94) porque Magic es 1 pieza de 50 s con 77 videos; si SISTEMA entra (2,28 %/min) casi empatan.
2. Magic gasta su costo en GENERAR (86 %: 41 b-roll + 36 a-roll, 57 % sin usar); el sistema gasta en EDICIÓN (58 %) y en SISTEMA. La edición manual de Magic fue la más barata: 0,28 % (13 min por tanda de versiones), vs 0,48 %/pieza del sistema con 67 fallos/94 min y 109 min de controles de cierre.
3. El ritmo que Leandro elogió es de material, no de edición: 71 % b-roll, plano cada 1,36 s vs H77 4,79 s, 74 % de planos > 4 s y 0 % b-roll (H77 es réplica de refs animadas, no hay b-roll que cortar).
4. Tiempo: Magic 3,5 h de reloj de cero a v6 con 13 min de edición real por ronda; H77 ≈ 7,6 h + REFS, con 44 % del reloj de edición sin atribuir y 94 min en comandos que fallaron.
5. Llevar al sistema: banco de b-roll anclado a palabras (`_ORDEN.txt`) y la regla ritmo-por-ancla (ya en `tope_broll.py`); edición corta en iteración con sólo la muestra y waveform; regla Ingredientes desde el inicio (evitó 18 clips y 0,23 %+).
6. No llevar: generar 41 b-roll por pieza sin filtrar (57 % de descarte), y la edición a mano sin hook de tiempos/fallos (no hay datos de reintentos ni de fallos).
7. Sin datos: avisos de Flow de H77 (no hay bitácora), tiempos de REFS del 13-11, motivo exacto de v5/v6 de Magic (el chat que los creó no los comenta; deducido de logs: fugas/cortes).
