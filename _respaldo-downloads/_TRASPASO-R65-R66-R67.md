# TRASPASO — cerrar R65 y R66 (y estado de R67) · escrito 2026-09-27

> Prompt para la sesión nueva: `Leé Downloads/_TRASPASO-R65-R66-R67.md y cerrá R65 y R66.`

## 🎯 OBJETIVO (Leandro, textual)
«necesito que corrijas los videos pero one-shot. con lo que te di ya es suficiente. estas renovadas las
tenías que haber hecho bien desde ayer. R65 Y R66.» · «el video tiene que ser mirable sin errores. YO TE DIJE
DE CORREGIR SUBTITULOS».
→ Los 13 entregables de R65 (c1-c7) y R66 (c1-c6) en `Downloads/FINAL CLAUDE/` tienen que quedar SIN ERRORES y
con TODAS las reglas del 27-09. **No preguntarle nada más a Leandro sobre R65/R66**: todo está decidido (abajo).

## ⚠ ANTES DE TOCAR NADA
Al hacer /clear quedaron **agentes corriendo** que pueden seguir escribiendo: R65 c4 (`ad4`), c5 (`ad5`),
c6 (`ad6`), c7 (`ad7`) y R66 c5. Por cada pieza, mirá la hora de `edit/` y de `FINAL CLAUDE/<pieza>.mp4`: si hay
algo de hace minutos, esperá a que se quede quieto (memoria `otra-sesion-en-la-misma-pieza`). Después, verificá
con los gates. No asumas que terminaron bien.

## 📋 ESTADO DE CADA VIDEO (al cierre de esta sesión)
| pieza | estado | qué falta |
|---|---|---|
| R65-c1 (ad1) | ✅ 124,97 s · 14/14 costuras · subs verde | nada (verificar en la auditoría final) |
| R65-c2 (ad2) | ✅ 50,50 s · subs 189/189 | **1 costura** `b05a_producto→b05b_producto` en 135 ms (obj. 80): el detector de ataque de `build.py` y el de `aire_bloques` no coinciden en ataques suaves («que», «Y») → rebuild cuando esté unificado (ver R66-c5) |
| R65-c3 (ad3) | ✅ 87,33 s · 12/12 costuras · subs verde | nada |
| R65-c4 (ad4) | 🔄 agente corriendo | el entregable en FINAL puede ser el VIEJO. Tiene que quedar: «mientras» (no «Mentra»); la frase de presión alta está declarada como habla real (OK) |
| R65-c5 (ad5) | 🔄 agente corriendo | **subs**: «se calma» (NO «seca»), «pierda» (NO «pierde») — casi-homófonos, gana el GUIÓN; más «otorrinolaringóloga», «tinnitus», «atendí a», «el trabajo», «Mentra» |
| R65-c6 (ad6) | 🔄 agente corriendo | **subs**: palabra INVISIBLE a 20,12 s «—una comida» (0,05 s + raya) → darle tiempo real y sacar la «—» |
| R65-c7 (ad7) | 🔄 agente corriendo | reglas del 27-09 completas |
| R66-c1 | ✅ 59,63 s · b-roll otorrino (R65-c5) mudo 0-2,08 s · cartel fijo | nada. La lista de 7 activos y la devolución NO están en el audio → declaradas, queda así (decidido) |
| R66-c2 | ✅ 40,60 s | nada |
| R66-c3 | ✅ 48,13 s · VO 29/29 huecos · 0 freeze | nada |
| R66-c4 | ✅ 52,00 s | nada |
| R66-c5 | 🔄 agente corriendo | (a) los arreglos de subs se hicieron en `timeline.json` → pasarlos al JOB (`fix`/`fix_seq`) para que sobrevivan un rebuild; (b) la «Y» de «Y cuando todos» la MUERDE el head-trim → arreglar el corte (NO declarar); (c) unificar el detector de ataque de `build.py` con el de `aire_bloques` (como ya se hizo en `build_av.py`) + caso en `test_cortes.py`. b-roll pastillas 14,48-16,72 s ya OK. «no había solución» declarada (el clip no la dice: 3 Whisper) |
| R66-c6 | ✅ 53,40 s · subs corregidos («es cuando más se escucha») | nada |
| R66-c7 / R65 (placas) | faltan imágenes | no es de esta tarea |

## 🔧 CÓMO SE HACE (una pieza por agente `editor`, máx. 3 en paralelo — con 5 se cae Whisper por RAM)
Ruta oficial SIEMPRE: `python editar.py <TANDA> <adN|cN>` (a-roll) · `build_av` + `aire_bloques --vo` (VO sobre
b-roll). **Nunca** runner propio, nunca `build.py`/`subs.py` sueltos para saltear `editar.py` (si crashea por
memoria: esperar y reintentar). Parches en el JOB (`parchar_job.py`), nunca `armar_job`, nunca `timeline.json` a
mano. Capas hechas a mano (cards, rótulos, compose/`--cuts`) se re-aplican tras un rebuild (`remap_compose.py`).
Nada de editar archivos desde el shell (hay hook que lo bloquea). **NO mirar frames** (Leandro 27-09): todo se
verifica en TEXTO; un hecho visual sin gate → `leer_frames.py`.

### Las reglas del 27-09 (todas en `CLAUDE.md` y `reglas/`)
1. **Costura:** cabeza JUSTO antes de la 1ª palabra, cola JUSTO después de la última, jamás pisarlas. Hueco
   (fin audible → ataque): **aparte 0,185 s ± 0,03 · seguido/coma 0,080 s ± 0,03** (clase por el guión). Sin
   material → cuadros del crudo tras el cambio de plano + la luz tapando el salto; plan B cámara lenta leve
   (`--aire-lento`). Nunca freeze. Silencios SIEMPRE recortados (pausas del guión no se insertan).
2. **Subtítulos PAR A PAR contra los bloques** (`scripts/verificar/subs_vs_guion.py`, corre en `editar.py`).
   Error de Whisper → `fix`/`fix_seq` del job. **Casi-homófonos → gana el GUIÓN.** Sólo se declara «habla real»
   (`edit/subs_declarado.json`, con motivo) si el audio dice palabras claramente distintas o no dice la frase.
   Frase comida por un recorte → se arregla el corte, no se declara.
3. **Cartel del hook:** texto del cliente verbatim, **desde 0 s, UNA posición, centrado en X**, sin tapar
   cabeza/cuello/subs; estilos `negra`/`amarilla` alternados por pieza.
4. **Nada tapa a nada** (cartel, insert, b-roll, card, subs, rótulos).
5. **Vocabulario:** «insert» = superpuesto sin llenar el cuadro; pantalla completa = **b-roll** → `cover`, sin
   placa gris ni borde; si en la referencia es VIDEO, va video mudo (a-roll sigue sonando).
6. **Pocos b-rolls → más ruedo** (hasta el fin de la idea). b-roll puro ≤3 s.
7. **Pipeta nunca entra a la boca en UGC** → justo antes, 3D sublingual del banco.
8. Captions jamás sobre cabeza ni cuello.
9. `cortes_al_compas` en rojo se **ACEPTA** (decidido 27-09: el corte lo manda la voz). No forzar.

### Auditoría final (cuando no quede ningún agente corriendo) — el cierre
Sobre los 13 entregables, en texto, e imprimir SOLO lo rojo:
`aire_bloques <T> <p>` (o `--vo` en R66-c3) · `qa_cortes` (0 muerde/0 chasquido) · `subs_vs_guion <T> <p>`
(verde; revisar que ninguna declaración sea un casi-homófono) · `freezedetect` sobre el entregable (0) ·
`qa_final_video` · `qa_caption_face` · `qa_contraste_render`. Todo rojo → arreglar por la ruta oficial →
re-auditar. Recién con TODO verde: `qa_reno.py guiones/R65/` y `guiones/R66/` y avisar a Leandro con la lista.

## 🧩 R67 (NO es parte del cierre de R65/R66)
- c1 ✅ `FINAL CLAUDE/R67-c1.mp4` 39,27 s (build_av reformado, 0 freeze, subs 137/137) · falta el clip 03
  «este frasquito chiquito» (lo cubre la cola del 02) — reinsertar cuando llegue.
- c2-c6: prompts corregidos (argentina, reubicación de fondo, b-roll de referencia en video, c3 sin hierbas —
  las del pecho son INSERT a poner en edición); `qa_reno R67` verde; PDF `Downloads/MENTRA-R66-R67-PRODUCCION.pdf`.
  Esperan clips de Leandro. Cola: `Downloads/R67/_SIGUIENTE-SESION.md`.
- Decisiones abiertas de Leandro (sólo R67): c4 paciente del gimnasio SELFIE EN ESPEJO vs ACTING · c5 cambio de
  avatar al especialista de camisa celeste de j5 + ¿b-roll de laboratorio sobre «sin receta»? · marcar en el PDF
  las notas de producción como «NOTA — no pegar».

## 🛠 Reforma del sistema (después del cierre, no antes)
Diagnóstico: `analisis/REFORMA-SISTEMA-2026-09-27.md`. F1 (valores de la casa en un solo archivo + chequeo de
valores derogados; el hook anti-edición-desde-shell YA está) · F2 (manifiesto de capas + gate «nada tapa a nada»).
