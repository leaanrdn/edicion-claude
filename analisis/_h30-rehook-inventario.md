# H30 · REHOOK — inventario de b-roll 3D (prep 16-10, 0 renders; sólo propuesta, decide Leandro)

Fuentes: `R72/_REHOOK-PLAN.json` (v6 = lo entregado, luego renombrado R74-hN) y sus .v2/.v3/.v5 · `R72/_referencias/edit/transcripts/*.json` ·
`BANCO CLIPS MENTRA LABS/_INDICE_LOCAL.json` (persona y cara ≤ 0,05; carpetas `*/3d`, `oido/*`, `sublingual/3d`) · `_INDICE_GEMINI.json` · `_PROMPT_ORIGEN.json` ·
`R77-H30/_LLUVIA-DE-IDEAS-BROLL.md`. (`FINAL CLAUDE/_old-rehook-v6-3d/` y los `R74-hN-REHOOK.mp4` ya no están en disco; el plan v6 los describe.)

## 1. Ya usado (no repetir)
| winner | v6 / R74 | clip |
|---|---|---|
| h1 | 0-2,30 | `oido/circulacion/Células_encendidas_perdiendo_brillo_202608152011` |
| h2 | 0-1,10 · 1,10-3,16 | `alivio/3d/NEW32_cinematic_A_sound-w_1783830652567` · `oido/circulacion/Branches_dimming_on_trunk_202608300633` |
| h3 | 0-2,20 | `oido/cerebro-nervio/r68-ad3_red-sphere-on-nerve-pulses` (prompt origen R68 ad3) |
| h4 | 0-2,26 · 2,26-3,52 | `frasco/real/r67-c1_woman-smashes-giant-bottle` (impacto) · `oido/circulacion/Fibres_pull_tighter_vessel_narrows_202608300627` |
| h6 | 0-1,54 · 1,54-2,84 | `pitido/ugc/r69-c2_finger-touching-behind-ear` (UGC) · `oido/circulacion/People_firing_weapons_consecutively_202608272237` |
| h5 (R73) | 0-1,34 · 1,34-2,88 | `otros/varios/r69-ad1_hands-lower-bouquet-toward-mortar` (UGC) · `ingredientes/3d/r64-c7_esferas` |
| h8 (R73) | 0-1,16 | `oido/circulacion/r35-OID4_conductos-poca-sangre` |

Versiones anteriores (también salieron a Drive/pantalla, mejor no reciclarlas): v5 (UGC con personas, 13 clips), v3 (4 clips, MAL) y v2. De sus 3D: `pitido/3d/r68-ad1_man-touches-glowing-ear`,
`oido/circulacion/r68-ad1_red-cells-flow-through-vessel`, `r68-ad6_3d-medical-microscopic-cilia-com`, `r68-ad6_camera-moving-through-ear-canal`, `otros/varios/r67-c6_1`, `r67-c6_5asd`,
`r68-ad1_c1-hook-sonido`, `pitido/ugc/r68-ad6_sound-waves-pulse-from-ear`, `pitido/ugc/r68-ad1_orange-light-pulsing-in-ear`.

Prompt de origen (regla «ninguno mismo prompt»): sólo 5 de los 11 clips v6 tienen fila en `_PROMPT_ORIGEN.json` (r68-ad3 esfera roja, r67-c1 frasco, r69-c2 dedo, r69-ad1 manos, r64-c7 esferas). Los demás (Células, NEW32, Branches, Fibres, People_firing, r35-OID4) **no tienen prompt registrado**: no se puede medir; se evita por parentesco de nombre/tanda (mismas tandas de agosto `2026083…`/`20260815…`, ver nota en §3).

## 2. Primera frase de cada winner (R72 transcripts, Whisper)
| winner | primera frase | fin | largo | b-rolls |
|---|---|---|---|---|
| h1 | «¿El tinitus crónico se puede revertir?» | 2,30 | corta | 1 |
| h2 | «Doc, ¿el pitido se puede frenar o me tengo que resignar?» (partir tras «frenar» 1,96) | 3,16 | larga | 2 |
| h3 | «¿El tinnitus crónico se puede revertir?» (= frase de h1) | 2,20 | corta | 1 |
| h4 | «El suplemento más importante para el tinnitus después de los 45.» (partir tras «tinnitus» 2,26) | 3,52 | larga | 2 |
| h6 | «Si el pitido en los oídos no te da tregua nunca…» (partir tras «oídos» 1,54; sigue «…después de los 45,» hasta 4,18, se cubre sólo hasta «nunca» 2,84 como en v6) | 2,84 | larga | 2 |

Ojo: h1 y h3 dicen LO MISMO → deben comunicar cosas distintas y ser clips distintos.

## 3. Banco: 3D sin personas NO usados
**Total: 98 clips** (105 en el filtro − 7 de v6 que caen en el filtro). De ellos sólo **17 tienen `pasa_algo` = sí/mucho** (Gemini); 81 son «poco/no» = quietos o decorativos (la regla 16-10 los descarta).
Por carpeta: oido/circulacion 57 · ingredientes/3d 13 · oido/cerebro-nervio 12 · pitido/3d 7 · frasco/3d 4 · insomnio/3d 2 · niebla-fatiga/3d 2 · sublingual/3d 1.
Conflicto de prompt: 0 detectados con los 5 prompts conocidos; los 6 usados sin prompt registrado no se pueden cruzar (cautela con hermanos de la misma tanda: `Fibres_pull`/`Camera_push…`/`Structure_dims…2026083…`, `Células…`/`Camera_pushing_toward_jar_20260815…`, `Branches_dimming`/`Camera_push-in_dims_lighting_202608310002`).

**Los 17 con acción (candidatos reales), agrupados por lo que comunican**
| comunica | clip | qué pasa (Gemini) | dur |
|---|---|---|---|
| PITIDO | `pitido/3d/Las_ondas_violentas__1783549672812` | ondas de energía vibrantes irradian (mucho) | 6 |
| CAUSA (adentro) | `oido/circulacion/NEW04_3d_digital_represent_1783829846903` | células ciliadas conectadas por impulsos azules | 6 |
|  | `oido/circulacion/r65-ad1_celula-ciliada` (prompt R65) | célula sensorial activa receptores con destellos | 4 |
|  | `oido/circulacion/reel1-OID1_push-in-coclea` | cóclea con impulsos dorados que se propagan | 4 |
|  | `oido/cerebro-nervio/Camera_zooms_in_slowly_202608101910` | impulsos eléctricos azules por el oído | 4 |
|  | `oido/cerebro-nervio/Neurons_with_golden_particles_fi…_202606152135 (2)` | viaje por neuronas con destellos dorados | 8 |
|  | `oido/cerebro-nervio/Stylized_brain_calming_down_202607142037` | cerebro azul y oído procesan ondas | 4 |
| RESULTADO | `oido/circulacion/r35-OID6_oido-a-oscuras` | onda de luz recorre el canal auditivo | 4 |
|  | `oido/circulacion/r71-ad3_tissue-turns-green` | el oído cambia de color a verde (transformación) | 6 |
|  | `oido/circulacion/r71-ad4_golden-particles-entering-cochlea` | partículas doradas entran a la cóclea | 6 |
|  | `oido/circulacion/Vasos_pálidos_llenándose_lentamente_202608081556` | el flujo rojo asciende y ramifica | 4 |
|  | `oido/circulacion/Plano_macro_o_animac_1783411193992` | glóbulos rojos fluyen por capilar | 6 |
|  | `oido/circulacion/Capillary_dilation_and_particle_…_202608181906` | tubos dorados liberan partículas | 4 |
| PRODUCTO (no impacto) | `sublingual/3d/Capsule_dissolving_and_dust_disp…_202608110744_2` | cápsula se disuelve y suelta nube (no es Mentra) | 4 |
|  | `frasco/3d/Slow_orbit_around_the_bottle._202607131825` | órbita sobre el frasco Mentra (casi quieto) | 6 |
| INGREDIENTE | `ingredientes/3d/the_ginkgo_leaf_slow_1783638365987` | ginkgo en laboratorio con íconos (2,5 s sin cambio) | 6 |
| IMPACTO | `oido/circulacion/Crystals_drift_slowly_202608302152` | cristales dorados caen e impactan (0,75 s sin cambio) | 4 |

Impacto de marca (frasco Mentra que crece/se rompe/se multiplica, gota rosa): **ninguno sin usar** en el banco (los 4 `frasco/3d` son quietos; el frasco que se rompe es el de r67-c1, ya usado en h4). Lo de impacto hay que generarlo.

## 4. Lluvia de ideas vs banco
Equivalente en el banco (SIN usar): **2 sí + 6 parcial = 8 de 22**; 14 habría que generarlas.
| # | idea | ¿en el banco sin usar? |
|---|---|---|
| 1 | onda roja raja el vidrio | parcial: `pitido/3d/Las_ondas_violentas__1783549672812` (ondas, sin vidrio) |
| 2 | cóclea con luces rojas de alarma | parcial: `oido/circulacion/r35-OID5_pulso-la-queja` (cóclea dorada que late; Gemini «poco») |
| 3 | almohada que vibra | no, generar |
| 4 | tic del reloj → línea roja | no (el reloj `insomnio/3d/NEW28` está quieto), generar |
| 5 | pelitos aplastados por viento rojo | parcial: `oido/circulacion/RX-O3_pelitos-aplastados` (nombre exacto, Gemini «poco»: verificar el movimiento) |
| 6 | nervio chispea / cortocircuito | sí: `oido/cerebro-nervio/r68-ad1_electric-discharges-along-nerve` (prompt R68-ad1; ojo origen) · `Camera_zooms_in_slowly_202608101910` |
| 7 | cerebro con zona roja baliza | parcial: `Stylized_brain_calming_down_202607142037` (cerebro azul, calma) |
| 8 | parlante tapa ondas | no |
| 9 | curita gigante | no |
| 10 | frasco brota del piso | no (generar) |
| 11 | frasco se multiplica en lluvia | no (generar) |
| 12 | gota rosa sobre ondas rojas | no (generar) |
| 13 | ginkgo se despliega y se llena de luz | parcial: `ingredientes/3d/the_ginkgo_leaf_slow_1783638365987` / `NEW30_cinematic_A_ginkgo` (hoja casi quieta) |
| 14 | ginkgo escudo | no |
| 15 | ecualizador baja | no |
| 16 | perilla de volumen | no |
| 17 | oído gris se enciende capa por capa | sí: `r35-OID6_oido-a-oscuras`, `r71-ad3_tissue-turns-green`, `Vasos_pálidos_llenándose_lentamente_202608081556` |
| 18 | línea roja filosa → onda suave | parcial: `pitido/3d/the_white-noise_wave_1783638389187` (quieta) |
| 19 | oído de cristal estalla y se rearma | no (generar) |
| 20-22 | calendario · fuegos artificiales · copas | no (generar; H39 FOUNDER) |

## 5. Propuesta (decide Leandro) — cada clip ≤ 2,2-2,5 s, cortes tras palabra
| winner | primera frase | b-roll 1 | b-roll 2 | comunica / impacto |
|---|---|---|---|---|
| h1 | ¿El tinitus crónico se puede revertir? (0-2,30) | GENERAR #12 gota rosa que calma las ondas rojas | — | resultado · IMPACTO (gota Mentra) |
| h3 | ¿El tinnitus crónico se puede revertir? (0-2,20) | GENERAR #19 oído de cristal estalla y se rearma (banco B: `r71-ad3_tissue-turns-green`) | — | reparación · IMPACTO |
| h2 | Doc, ¿el pitido… (0-1,96) / …o me tengo que resignar? (1,96-3,16) | BANCO `Las_ondas_violentas__1783549672812` (ondas del pitido; o #1) | GENERAR #11 frascos Mentra que llueven (muchos lo usan) | pitido · IMPACTO |
| h4 | El suplemento más importante para el tinnitus (0-2,26) / después de los 45 (2,26-3,52) | GENERAR #13 ginkgo que se despliega (banco B: `the_ginkgo_leaf_slow_1783638365987`, flojo) | GENERAR #10 frasco Mentra brota del piso | ingrediente · IMPACTO |
| h6 | Si el pitido en los oídos (0-1,54) / no te da tregua nunca (1,54-2,84) | BANCO `r35-OID5_pulso-la-queja` o GENERAR #2 cóclea en alarma | GENERAR #4 tic de reloj → línea roja continua | causa/dolor · tiempo (sin frasco: falta un 5.º impacto de marca, p. ej. variante de #12/#10) |

Resumen de lo que hay que generar: #12, #19, #11, #13, #10, #4 (+ #2 opcional) = 6-7 clips; del banco sólo salen 2 aceptables (Las_ondas_violentas, r35-OID5) y los sustitutos B de h3/h4. Se evitó repetir «qué comunica» entre los 5 (calma, reparación, pitido+multiplicación, ginkgo+fuerza, alarma+tiempo).
Pendiente de verificar antes de elegir un clip del banco: mirar su descripción con `scripts/banco/clip_info.py` (tramo útil de 2,2 s con acción) — no se hizo acá.
