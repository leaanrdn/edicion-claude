# REVISIÓN 30-09 — FOUNDER R2-GON + R2-LEJO: qué se hizo, cómo, cuánto costó, qué falló y cómo hacerlo mejor

> Pedido de Leandro (30-09): guardar correcciones, mejoras, errores y cosas a tener en cuenta, revisar todo lo hecho y
> proponer maneras más rápidas y efectivas. Lo asentado vive en `reglas/FOUNDER-GRABACION-REAL.md` §3, §5, §6, §8, §9,
> `IMPREVISTOS.md` (filas del 30-09), memorias `lectura-de-coherencia-del-entregable`, `cola-miente-mirar-el-disco`,
> `broll-cruzar-todos-los-founders`. Este archivo es la lectura de conjunto + las propuestas (framework `OPTIMIZAR-FRAMEWORK.md`).

## 1 · Lo que se hizo (09:00 → ~14:00)
| trabajo | quién | resultado | costo |
|---|---|---|---|
| Estado R2-GON (cola vs disco) | hilo principal | cola atrasada en 4 filas (ad4, ad5, ad6, «EN CURSO») | — |
| ad5 GON corrección («5000 personas», CTA cutaway) | agente | ✅ 58,23 s | 33 min |
| ad4 GON «CTA cutaway» | agente | ya estaba hecho → sólo verificó | 4 min (evitable) |
| **ad7 GON edición completa = PILOTO hilo principal** | hilo principal | ✅ 53,67 s · 1 bug de instrumento hallado y arreglado | 14,3 M · 41 min · 5 corridas |
| ad6 GON: 2 rojos de cierre escondidos (subs «de/en», silueta) | agente | ✅ | 5 min |
| ad4 GON: `compose.json` como fuente única | hilo principal | ✅ | ~5 min |
| LEJO: música doble (medida), ledger/historiales, re-verificación de texto | hilo principal | 8/8 una sola música; ad7 sin asentar | — |
| LEJO ad5 texto (falso positivo 3D) | agente | declarado | 14 min |
| LEJO ad7: 5 fondos repetidos con Gonza + «resignada» (calle con cara) | agente (2 vueltas) | ✅ | 39 min |
| GON ad2 «sublinguales» (lo vio Leandro) | agente | ✅ 59,53 s | 14 min |
| GON ad3 «recompra» · ad6 «noche» (hallados con la regla nueva) | 2 agentes | en curso al escribir | — |
| Día completo (medido `costo_edicion.py --desde 2026-09-30`) | 16 agentes | correcciones mediana 3,6 M · 21 min | 112,4 M · 531 min-agente |
| | hilo principal | 221 pasos | **63,8 M · 277 min** |

## 2 · Errores del día (qué pasó → por qué → qué quedó para que no vuelva)
1. **3 tomas mochas entregadas con todo verde** (GON ad2/ad3/ad6: «…con gotas.», «la re—», «esta no—»). Whisper oyó mal la
   última palabra, `tomas_founder` la toleró y cortó antes; el anclaje la reinsertó y el sub (que sale del guión) la
   mostró entera. → motor arreglado (`tomas_founder.py`), gate `scripts/verificar/fin_de_toma.py` (sobre el CRUDO; probado
   positivo en ad2 y verde en las 71 tomas sanas), LECTURA DE COHERENCIA del entregable como paso fijo (CLAUDE.md, reglas §6,
   `editor` 9.bis). **Nadie leyó lo que se OYE — tampoco el coordinador.** + el mismo bug al INICIO de la toma (hallado
   ~14:00): ad3 sin «Mentra» (Whisper «Mientras»), ad1 CTA sin «Tenés» (Whisper «tienes») → gate y motor ampliados.
   Total del día: 5 palabras cortadas en 4 piezas de R2-GON (ad1, ad2, ad3 ×2, ad6); R2-LEJO y R1-GON limpias.
2. **Instrumento de cabezas corrido medio paso** (`leer_video` con `fps=` sin `round`: la muestra «38,5» era el cuadro
   38,733). → `round=up` en `sub_vs_cabeza_pip.py`. Re-verificados los 15 hooks/piezas: 3 rojos nuevos, los 3 falsos
   positivos de rembg sobre 3D (declarados).
3. **B-roll repetido entre founders** (5 en LEJO ad7) y un clip SIN descripción elegido (calle de NY con cara). → memoria
   + reglas §9 + IMPREVISTOS: cruzar todos los ledgers FOUNDER, claves `src` y `clip`; sin descripción no se elige.
4. **La cola mentía** (ad6 «esperando RAM» ya entregado con 2 rojos; ad4 «pendiente» hecho; ledger ad7 «a asentar» nunca
   asentado). → memoria `cola-miente-mirar-el-disco`, reglas §8.
5. **Fase A «toda verde» con 4 de 6 takes** (transcripts faltantes; `--desde job` saltea `transcribir`). → IMPREVISTOS;
   gate propuesto P3.
6. **«ACEPTADO» falso en el cierre** (cuadro_intruso encontró la palabra en una fila de OTRA pieza). → IMPREVISTOS; gate P3.
7. **Brief con un número copiado** (silueta 1,0 «como ad4/5/7» → ad6 pedía 0,40). → reglas §9 «No hacer».
8. Cuadros intrusos de 1 cuadro: parpadeo de matte en fondos (→ `matte_tm` siempre) y fin de cutaway junto a un salto
   interno del a-roll (→ correr el `t1` 1 cuadro). En reglas §9.

## 3 · Qué funcionó (mantener)
- **Brief de corrección = bloque en la ficha con los NÚMEROS y el comando exacto** (fin 42,95, `ffmpeg … -t 31.895`,
  delta por toma): correcciones de 5-14 min y 3-4 M tokens. El método de ad2 se reusó tal cual en ad3/ad6.
- **Re-armar sólo la capa que cambió** (ad2: matte parcial de 18 cuadros, split reusado → 14 min en vez de ~40).
- **Medir en texto sin mirar frames**: luminancia por celda, envolvente de audio, cajas de `_cabeza_cuello.json`, PSNR —
  los 10 diagnósticos del día se resolvieron sin una sola imagen.
- **Escanear TODAS las piezas cuando aparece un error** (duración 0 → 1 caso; regla nueva sobre el crudo → 2 casos más).

## 4 · Propuestas (predicho con nivel · guarda de calidad · requieren OK de Leandro antes del piloto salvo P3)
| # | propuesta | ahorro predicho (nivel) | guarda |
|---|---|---|---|
| P1 | **Coordinador en sesión nueva por bloque de trabajo** (al cerrar una tanda o cada ~2 h) y las investigaciones largas (escaneos, verificaciones en lote) en UN agente o script en background | el hilo principal gastó 63,8 M en 221 pasos ≈ 290 k/paso por arrastrar contexto; con contexto a la mitad ≈ −40 % del gasto del coordinador (~−25 M/día) — DERIVADO | la sesión nueva arranca por la cola + `cola-miente-mirar-el-disco` (el disco es la verdad) |
| P2 | **Prevenir en vez de corregir**: `fin_de_toma.py` tras cortar + lectura de coherencia + `--solo cierre` + ledger cruzado ANTES de entregar | hoy 8 correcciones evitables (ad2, ad3, ad6×2, ad4, LEJO ad7×2, GON ad5) ≈ 150 min-agente + ~25 M tokens + ~15 pasos del coordinador — MEDIDO lo gastado, DERIVADO que se evita | mismos gates + 1 lectura (~60 s/pieza) |
| P3 | ✅ **HECHO 30-09 ~14:00**: `fin_de_toma.py` corre solo en `qa_build` si hay `_tomas.json` (probado en GON ad7); `cierre_pieza` ya no acepta con la mención de otra pieza (regresión 4 piezas); hook del shell ya no bloquea lecturas (9 casos). **Gates automáticos en `editar.py`/cierre**: (a) N takes = N clips `0N.mp4`; (b) `fin_de_toma.py` en `qa_build` si hay `_tomas.json`; (c) un ACEPTADO del cierre sólo vale si la declaración nombra la pieza | evita las vueltas de los errores 1, 5 y 6 — DERIVADO | los gates existentes no cambian |
| P4 | **`ugc_dinamico` mide cabezas con el MATTE de la persona** cuando existe (no rembg sobre el compuesto con 3D) | 3 falsos positivos hoy (LEJO ad5, GON ad2/ad4) ≈ 14 min-agente + 1 vuelta de diagnóstico cada uno — MEDIDO | regresión: `--verificar` en las 15 piezas R2 debe dar igual o mejor |
| P5 | **Completar el índice Gemini del banco** (299 de 686 clips con descripción) | elegir b-roll por descripción sin frames y sin errores como «resignada»; ~390 llamadas Gemini, tiempo DESCONOCIDO (depende de cuota; hoy dio 500/429) — ESTIMADO | sin descripción no se elige (regla nueva) |
| P6 | **Un comando de revisión por tanda FOUNDER** (`revisar_tanda_founder.py`): estado disco vs cola + `fin_de_toma` + `--solo cierre` de todas + transcripción de entregables para la lectura | la revisión de hoy (estado + escaneos) llevó ~25 pasos del coordinador ≈ 7 M — DERIVADO; con el script, 1-2 pasos | sólo lee, no edita |

## 5 · Cambios de guión del día
- R2-GON ad5: vuelve «Hoy muchos de esos escépticos están entre las 5000 personas que ya lo usan en Argentina.»
  (`guiones/FOUNDER-R2-GON/founder-r2-gon-bloques.md` l.61) — «Más de 10.000 personas» era alucinación de Whisper sobre
  3,2 s de silencio; regla: nada se regraba, la frase que falta vuelve a lo que el founder SÍ dijo.
- Ninguno más: ad2/ad3/ad6 no cambiaron guión (el guión estaba bien; el corte no).
