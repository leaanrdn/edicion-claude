# Aprendizajes de HyperFrames (13-10) — APROBADOS los 4 paquetes, SIN IMPLEMENTAR

> **Estado 13-10:** Leandro aprobó los 4 paquetes (orden: 2 → 1 → 3 → 4) y pidió NO hacerlo ahora.
> **Copia del sistema SIN las implementaciones:** `_backup-motor/2026-10-13-hyperframes-sin-implementar/`
> (`repo/` = *.py/*.md raíz + scripts/ + reglas/ + remotion/src + .claude/agents + .claude/hooks · `skills/` = edicion-aroll,
> ritmo, composicion, croma-pip, subtitulos-lumina). Volver atrás = copiar de ahí encima. Plan de trabajo: § PLAN al final.

Fuente: 3 agentes Sonnet leyeron `~/.claude/skills/hyperframes*`, `media-use`, `general-video`, `motion-graphics` y compararon con `reglas/` por grep.
Rutas abreviadas: `HA` = hyperframes-animation · `HC` = hyperframes-creative/references · `HF` = hyperframes/references · `AU` = hyperframes-audio · `MU` = media-use.
Números = los de la doc de ellos (inglés, 16:9). **Se calibran con nuestros winners antes de volverse regla.** Estado lo decide Leandro.

## Paquete 1 — Audio (mezcla música/voz)
| # | idea | número de ellos | fuente | vs. nuestro |
|---|---|---|---|---|
| A1 | Ducking con ataque/release y pausas fusionadas (spans desde palabras de Whisper, no energía) | ×0,25 (≈−12 dB) · ataque 0,15 s · release 0,4 s · fusiona pausas <0,6 s | `MU/scripts/lib/duck.mjs` | MEJORA TRS L184 («prácticamente apagada», sin números) |
| A2 | La música no vuelve de golpe al terminar una palabra (release lento) | — | `AU/SKILL.md` Level matching | NUEVO (va con A1) |
| A3 | Carve espectral: recortar a la música las bandas de la voz, dinámico | 6 bandas 250 Hz–2,5 kHz ≈−7 dB, −15 dB en 1,6 kHz (strength 0,8) | `AU/SKILL.md` Voiceover carve · `carve.mjs` | NUEVO · riesgo «música hueca» → piloto |
| A4 | Gate true peak del entregable | rojo > −1 dBTP; limitador al final (−1 dB, 5 ms / 50 ms) | `AU/references/presets.md`, `fx-registry.md` | NUEVO (primero sólo medir) |
| A5 | Gate de la diferencia real voz/música en el mp4 final | `ebur128` tramos solo-voz vs solo-música ≈ 18 LU | `AU/references/diagnosis.md` | MEJORA (hoy se fija, no se verifica) |
| A6 | Toma despareja: dispersión entre ventanas | 4–6 dB normal · ≥12 dB defecto | `AU/references/diagnosis.md` | NUEVO |

## Paquete 2 — Carteles, placas, zoom y transiciones (Remotion / ugc-dinámico / fx)
| # | idea | número de ellos | fuente | vs. nuestro |
|---|---|---|---|---|
| B1 | Entrada de placa/texto | 0,35–0,7 s, legible ≤0,5 s, `power3.out`, subida ≤32 px (escalar a 9:16) | `HA/rules/spring-pop-entrance.md`, `kinetic-beat-slam.md` | MEJORA SCO §placas |
| B2 | Solape entre placa que sale y la que entra | 0,05–0,3 s (>0,3 se ven las dos; <0,05 hueco) | `HA/rules/scale-swap-transition.md` | NUEVO |
| B3 | Sin animación de SALIDA de cartel dentro de una transición (la transición ES la salida) | — | `HA/transitions/overview.md` | MEJORA SCO |
| B4 | Enumeraciones / DÍA X: el grupo se lee como un golpe | stagger 0,04–0,08 s, `items × stagger ≤ 0,5 s` | `HA/rules-index.md` | NUEVO |
| B5 | Zoom progresivo | rampa ≥0,8 s (<0,8 «teletransporta», >2,5 arrastra), sin rebote, ≥1,0 s quieto después | `HA/rules/viewport-change.md`, `multi-phase-camera.md` | MEJORA TRS §Zoom (×1,2 queda dentro) |
| B6 | Whip: el corte cae en el pico de velocidad; salida `.in`, entrada `.out` | tolerancia ~5 % | `HA/techniques.md` §10 · `HC/beat-direction.md` | YA (espejo) → volverlo medible |
| B7 | Transición por posición: whip sólo en cambio de tema o clímax; la ÚLTIMA (CTA) = la más simple (luz) | principal 60–70 % de los cambios | `HA/transitions/overview.md` | NUEVO para el CTA |
| B8 | Mapa de animación: cruza placas/subs/zoom/b-roll | choque >30 % del área · tween <0,2 s / >2,0 s · zona muerta ≥1,0 s (sólo aviso) | `HA/scripts/animation-map.mjs` | NUEVO (script Python propio) |
| B9 | Énfasis de palabra clave (si se usa en ugc-dinámico) | ataque 0,1–0,25 s < palabra más corta · release 0,2–0,5 s · +3–10 % escala | `HA/rules/asr-keyword-glow.md` | NUEVO, opcional |
| B10 | Ráfaga acelerada (reseñas/comentarios) | 1.º ~1 s, decae ×0,75–0,88, piso 0,2 s, freno final ≥4× piso | `HA/rules/dynamic-content-sequencing.md` | NUEVO; choca con lectura de placas → sólo como excepción declarada |
| B11 | Zoom fuera del centro: escala y traslado no se mezclan en un paso; recorte nunca fuera del cuadro | objetivo ≤ ~88 % del cuadro | `hyperframes-keyframes/SKILL.md` | NUEVO como gate |

## Paquete 3 — Controles (gates más finos)
| # | idea | fuente | vs. nuestro |
|---|---|---|---|
| C1 | Severidad por persistencia: falla en 1 muestra (entrada/salida) = aviso; ≥2 seguidas = rojo. **Excepto costuras de tomas** (regla 07-10 sigue) | `hyperframes-cli/references/lint-validate-inspect.md` | MEJORA contraste/fuera de cuadro |
| C2 | Salida garantizada del subtítulo: a `end + 0,01 s` no queda el grupo anterior | `hyperframes-media/references/captions/authoring.md` | NUEVO |
| C3 | Transcripción basura: >20 % entradas `♪`/basura = rojo; palabras <0,05 s = alineación no fiable | `hyperframes-media/references/captions/transcript-handling.md` | MEJORA filtro Whisper |
| C4 | Aserciones de orden: «PRECIO antes que CTA», «cartel visible antes de X s» | lint-validate-inspect.md § Motion verification | NUEVO, sólo carteles con orden forzado |
| C5 | Remotion determinista: grep de `Math.random`/`Date.now` en plantillas | `hyperframes-core/references/determinism-rules.md` | recordatorio |

## Paquete 4 — Planificación (antes de armar)
| # | idea | fuente | vs. nuestro |
|---|---|---|---|
| D1 | Declarar patrón de ritmo y la palabra del PICO antes de armar; gate: el máximo de estímulos cae ±1 s del pico | `HC/beat-direction.md` Rhythm Planning | MEJORA `/ritmo` (hoy mide después) |
| D2 | Cartel entra en la palabra que lo dispara (no todo al principio); cartel = palabra/cifra de énfasis, no la frase del sub | `HF/frame-worker-core.md` | YA en parte → medir desfase (calibrar ±X ms con winners) |
| D3 | Columna «por qué (al mensaje)» por plano en el doc de producción; plano sin por qué se corta | `HF/review-loop.md`, `HC/story-spine.md` | NUEVO |
| D4 | Congelar la receta aprobada (parámetros, no tiempos ni textos) y reusar con diff = 0 | `HF/review-loop.md` §4 | YA en espíritu (`_RECETAS.md`) → script |
| D5 | Cruce del brief: restricciones que juntas se contradicen (ej. cartel largo sin hueco) | `HF/intent-interview.md` paso 8 | MEJORA brief |
| D6 | Densidad de palabras/s por pieza (calibrar con winners; su 2,5 pal/s es de inglés) | `HC/narration.md` | informativo |

## NO copiar
- Catálogo de 30+ transiciones / shaders y «toda escena usa transición» → choca con sólo luz y whip.
- Verificación mirando frames (`snapshot`, `compare`, contact sheets, wireframes) → choca con «frames no se miran».
- Estilos/tamaños de captions de catálogo, SFX a volumen fijo con librería cerrada → choca con estándar de la casa y SFX por pieza.
- Entrevista de intención / pitch de 5 conceptos → caro en tokens; nuestras tandas llegan con brief.
- «6–10 roles visuales por escena», «errá hacia más movimiento» → pensado para sizzle de marca, no UGC DR.

---

## PLAN (aprobado 13-10, pendiente — sesión propia, un paquete por sesión)

**Antes de tocar nada en cada sesión**
1. La copia de arriba es la base «sin implementar». Si pasaron días, hacer OTRA copia de lo que se va a tocar (`_backup-motor/<fecha>-hf-<paquete>/` + `LEEME.txt`), porque el sistema sigue cambiando.
2. Ubicar los scripts reales con `codebase-memory` / `scripts/_RECETAS.md` (los nombres de abajo los dieron los agentes: **confirmar que existen** antes de editar).
3. Calibrar cada número con nuestros winners / piezas entregadas (medido por script, nunca a ojo). Los números de HyperFrames son el punto de partida, no la regla.
4. Piloto en una pieza YA ENTREGADA (`--out-dir` nuevo, lo entregado no se pisa): mismo veredicto o mejor en los gates + medir tiempo/tokens.
5. Al cerrar: regla con `scripts/sistema/asentar_regla.py` → `reglas/<TAREA>.md` + skill; imprevistos a `IMPREVISTOS.md`; actualizar este archivo (✅ por ítem).

### Sesión 1 — Paquete 2: carteles, placas, zoom, transiciones
| paso | qué | dónde (a confirmar) | cómo se verifica |
|---|---|---|---|
| 2.1 | Gate de placas: entrada 0,35–0,7 s · completa antes de su palabra · solape 0,05–0,3 s (B1, B2) | props Remotion `render_ugc.py` / `remotion/src` + gate nuevo sobre el json de placas | correr sobre 3 ugc-dinámico entregados; ver cuántos fallan hoy |
| 2.2 | Sin salida animada de cartel dentro de la ventana de una luz/whip (B3) | gate en el cierre (`cierre_pieza.py`) | idem |
| 2.3 | Enumeraciones/DÍA X: `items × stagger ≤ 0,5 s` (B4) | default del script de enumeración + gate | croma-pip cronología |
| 2.4 | Zoom: rampa ≥0,8 s, sin rebote, ≥1,0 s quieto después; recorte nunca fuera del cuadro (B5, B11) | `zoom_tramos.py` + gate | medir zooms de piezas entregadas |
| 2.5 | Whip: corte en el pico de velocidad, salida `.in` / entrada `.out` (B6) | `whip_espejo.py` (parámetros, sin mirar frames) | gate numérico |
| 2.6 | Transición por posición: whip sólo en cambio de tema/clímax; la del CTA = luz (B7) | regla en `reglas/TRANSICIONES-RITMO-SONIDO.md` + gate en `fx_pass.py` | contar en entregadas |
| 2.7 | Mapa de animación (B8): choques >30 % área, tween <0,2 / >2,0 s; zona muerta ≥1 s = sólo aviso | script Python nuevo que lee placas/subs/zoom/b-roll | falsos positivos en 3 piezas |
| 2.8 | Énfasis de palabra (B9) y ráfaga de reseñas (B10) | sólo como OPCIONES declaradas, no default | — |

### Sesión 2 — Paquete 1: audio
| paso | qué | dónde (a confirmar) | cómo se verifica |
|---|---|---|---|
| 1.1 | Gate true peak ≤ −1 dBTP sobre el entregable (A4) — sólo medir | cierre, ffmpeg `ebur128=peak=true` | correr sobre entregadas: ¿cuántas pasan? |
| 1.2 | Gate voz/música real ≈ 18 LU en el mp4 final (A5) | cierre, `ebur128` en tramos solo-voz vs solo-música | idem |
| 1.3 | Ducking: ataque 0,15 s · release 0,4 s · fusionar pausas <0,6 s · spans desde palabras de Whisper (A1, A2) | paso de música de `editar.py` / `musica_cambiar.py` | piloto A/B en 2–3 piezas; el gate mide la profundidad; Leandro escucha sólo el final |
| 1.4 | Carve espectral de la música (A3), strength bajo primero | cadena ffmpeg `equalizer` / `sidechaincompress` | piloto; criterio de fallo: suena «hueca» |
| 1.5 | Limitador final −1 dB (sólo si 1.1 muestra picos) | final de la mezcla | 1.1 en verde |
| 1.6 | Toma despareja: dispersión entre ventanas ≥12 dB = aviso (A6) | gate FOUNDER | tomas reales |

### Sesión 3 — Paquete 3: controles
| paso | qué | dónde (a confirmar) |
|---|---|---|
| 3.1 | Persistencia: falla en 1 muestra de entrada/salida = aviso; ≥2 seguidas = rojo — **NUNCA en costuras de tomas** (C1) | `qa_contraste_render.py`, gates de fuera de cuadro |
| 3.2 | Subtítulo colgado: a `end + 0,01 s` no queda el grupo anterior (C2) | gate sobre la lista de eventos de subs |
| 3.3 | Transcripción basura >20 % = rojo; palabras <0,05 s = no fiables (C3) | `transcribir_vo.py` / `transcribir.py` |
| 3.4 | Aserciones de orden de carteles («PRECIO antes que CTA») (C4) | campo opcional en el job + gate con `lista_carteles.py` |
| 3.5 | Remotion determinista: grep `Math.random` / `Date.now` (C5) | gate sobre `remotion/src` |

### Sesión 4 — Paquete 4: planificación
| paso | qué | dónde (a confirmar) |
|---|---|---|
| 4.1 | `patron_ritmo` + `pico` (palabra) declarados antes de armar; gate: máximo de estímulos ±1 s del pico (D1) | `_edicion.json` + `/ritmo` |
| 4.2 | Cartel en la palabra que lo dispara: medir desfase, calibrar ±X ms con winners (D2) | gate nuevo `cue_vs_voz` |
| 4.3 | Columna «por qué (al mensaje)» por plano en el doc de producción; plano sin por qué = aviso (D3) | doc de producción / `qa_reno.py` |
| 4.4 | Congelar receta aprobada (parámetros, no tiempos ni textos) y reusar con diff = 0 (D4) | script nuevo `congelar_receta.py` |
| 4.5 | Cruce del brief (restricciones que se contradicen) (D5) | script sobre el brief de la tanda |
| 4.6 | Palabras/s por pieza, informativo, calibrado con winners (D6) | sobre la transcripción |

**Costo estimado (no medido):** S1 ~2–3 h · S2 ~1,5–2 h · S3 ~1 h · S4 ~1,5–2 h. Tokens: medir con `costo_*.py` al cerrar cada sesión.
