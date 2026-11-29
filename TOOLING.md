# Tooling propio (scripts Python)

- 🔍 **`scripts/comun/zonas.py` § «CARA DEL QUE HABLA» + `scripts/verificar/test_texto_vs_cara_geometria.py`** (16-11, HERRAMIENTA E, gate `texto_vs_cara_final` 12,5 % rojo) — UNA geometría de cara para el que UBICA el sub/cartel y el que MIDE: `cajas_de_cara` (cara 0,85×alto +30 · cuello +5; las usa el gate), `cuello_con_cara` (el cuello MÁS BAJO entre los hombros de rembg y la caja YuNet; lo usa `espacio_insert.medir_persona`, de donde leen `mv_cara` y `texto_pantalla`; su caché `_cabeza_cuello.json` lleva `"v": 2`), `cabeza_es_de_persona` + `pieza_con_persona` (una componente de rembg SIN cara no es cabeza si hay otra cara en la muestra, ni si la pieza entera no tiene ninguna: vaso/mano de H77 ad2, pizarra faceless de H70-LEAN ad2), `ALTO_MIN_TEXTO` ≥ `PISO_LECTURA` (0,024: lo comparten `tamano_texto` y el gate). El gate cuenta como capa «texto» sólo lo NUESTRO (`tamano_texto.eventos_pieza` + ventanas de cartel/insert/pip; `--todo-ocr` = calibración). VELOCIDAD (16-11): el OCR del gate corre sólo en la BANDA del sub (caja ASS ± 1,8×fs, `BANDA_FS`) y no corre donde no hay nada nuestro; cuadro entero en ventanas de cartel/insert/pip o con eventos no-ASS; `lineas_de(..., banda)`; H77 ad4 45→27 s, cierre 44 s; veredicto idéntico en 70 entregas. Test: `python -P scripts/verificar/test_texto_vs_cara_geometria.py [--real]`. Respaldos `_viejos/*.antes-cara-1611.py`.
- `scripts/componer/musica_registro.py` (26-10, HERRAMIENTA H49): módulo `escribir/leer/norm/sincronizar_job`; `edit/_musica_mezclada.json` = música mezclada (lo escribe `editar.py` tras build y `musica_cambiar.py`; lo lee el gate `musica` del cierre). Ver `_RECETAS.md` § «cierre_pieza / editar: música y rojos aceptados».

> Extraído de `CLAUDE.md` el 2026-09-12 para mantenerlo bajo el límite de 150k chars.
> Es la continuación directa de CLAUDE.md; las reglas duras y el protocolo siguen allá.

- 🔍 **`scripts/analisis/camara_plano.py <video> [t0 t1] [--json]` · `… <Downloads/T> [refs]`** (29-11, HERRAMIENTA cámara en réplicas) — **MIDE el movimiento de cámara de un plano** (estatica · paneo · tilt · push_in · pull_back · handheld; tracking = paneo): cuadros seguidos ≤15 fps, puntos del fondo sin la persona (YOLOv8n-pose), afín RANSAC de `medir_zoom_apertura._par`, temblor de alta frecuencia + deriva. `veo` = apertura del Veo de la réplica. Lo usan `planos_a_cuadros.py` (`camara` en `_PLANOS.json`, caché `camara.json`) y `shot_analysis.camera_movement`. Test sintético `scripts/verificar/test_camara_plano.py`.
- 🔍 **`scripts/analisis/medir_nube_ref.py [--json]` · `calibrar_nube_ass.py "dil,blur,alfa;…"` · `muestra_nube_ref.py`** (25-10, HERRAMIENTA nube/pop de la ref) — miden la nube de `texto_pantalla.py` (píxel a píxel con el glifo de la ref + perfil) y la del ASS (libass) contra `analisis/sombreado-nube-2026-10-25/`; la 3.ª arma `MUESTRA-NUBE-REF.mp4`. Receta: `scripts/_RECETAS-MANUAL.md` (NUBE y POP de la REFERENCIA).
- 🔍 **`scripts/analisis/medir_zoom_apertura.py <video> [--segundos 4] [--json out] [--serie] [--sin-ocr]`** (24-10, HERRAMIENTA zoom) — **MIDE el zoom de arranque** de un video (referencia o propio): por cuadro, escala+traslación (flujo LK + `estimateAffinePartial2D`) acumuladas y reiniciadas en cada corte; eventos (cuadros, S de→a, tipo seco/rápido/progresivo, curva, VUELVE/SE QUEDA hasta el corte), PUNTO FIJO (mínimos cuadrados) y dónde cae contra la CABEZA del cuadro 0 (YOLOv8n-pose del repo, CPU), desenfoque (Laplaciano relativo + sigma equivalente), escala de la PERSONA (distingue zoom de edición de persona que se acerca), texto en el punto fijo (rapidocr) y golpe/whoosh de audio. Test sintético `scripts/verificar/test_medir_zoom.py` (error < 1 %). `scripts/analisis/zoom_a_aperturas.py <medicion.json> --nombre T --cuadros c0 c1 --queda|--vuelve [--out]` vuelca un zoom medido a `scripts/comun/decisiones/aperturas.json` (`zoom_kf` + tipo) y la COPIA de fx_pass (`_skill_copia/…/fx_pass.py --apertura zoom_kf --zoom-kf T`) lo reproduce centrado en la cabeza de la pieza (test `test_zoom_kf.py`). Informe de las 22 refs: `Downloads/AUDITORIA-SISTEMA-2026-10-24/datos/zoom-apertura/_INFORME-ZOOM.md`.
- 🎲 **`scripts/plan/variedad_tanda.py <T> [--aviso] [--despues [--dir D]] [--plan F] [--contra T0] [--json]`** (N1, 24-10) — **GATE DE VARIEDAD de una renovada**: lee `Downloads/<T>/_PLAN-EDICION[-Vn].md` (tabla, una fila por video) y exige piezas DIFERENTES en columna: formato de arranque UNA vez · apertura (§26: la misma en 3+ = ROJO; `sin` y los arranques con formato propio no cuentan) · acento (distinto; 'sin acento' vale; ≤2 si uno domina) · GRANDE y CHICO mezclados · letra · animación validada contra el MODO (2r → REVELA/REVELA SECO · 1r → +karaoke/k-bold salvo FOUNDER · palabra → POP/SECO/SUBE) · estilo del sub no idéntico · el «cómo» de los recursos especiales. Réplicas = «NO APLICA» (§29); contra la renovada anterior sólo si comparten `Cuerpo:` (§30). ROJO sale 1 (la 1.ª tanda con `--aviso`: imprime y sale 0). Lo que fija el guion se declara `VARIEDAD DECLARADA: <dim> — <motivo>`. `--despues` mide `_edicion.json` + `adN/edit/job.json` y los compara con el plan (tamaño/animación/letra que no llegaron al job, apertura real, eventual con caja, NUBE + entrada). DATOS: `scripts/plan/catalogo_plan.json` (animaciones por modo, formatos de arranque, recursos, acentos; una opción nueva = una entrada) y `scripts/comun/decisiones/variedad.json` (umbrales con fuente y fecha; lee `decisiones/aperturas.json` si existe). `ficha_pieza.py` imprime su veredicto arriba de DECISIONES. Tests: `scripts/verificar/test_variedad_tanda.py [--reales]`.
- ⚡ **`editar.py`** — **EL ORQUESTADOR de la edición a-roll** (2026-09-22). Corre la secuencia de
  `RUNBOOK-EDITAR-ADN.md` sobre una pieza o la tanda entera, resolviendo solo dónde vive cada
  herramienta (gates acá · motor en `~/.claude/skills/edicion-aroll` · QA finales en
  `scripts/watcher`) y poniendo `PYTHONUTF8`/`PYTHONIOENCODING` en cada llamada.
  **Existe por un modo de falla medido** ([[cortes-precisos-metodo-estandar]]): la causa de que
  una sesión entregue con «Corte» o una palabra mordida no es que falte el runbook — es que cada
  sesión se escribe su `edit_rNN.sh` y **ese script se saltea el gate**. Acá `qa_build` es un paso
  de la ruta, no algo que haya que acordarse de correr.
  **Las dos guardas que no se pueden desarmar por descuido:** (1) los **TRES** controles del build
  —`qa_cortes` + `qa_orden_bloques` + `qa_subs_guion`— con **bucle build→qa**; (2) **`job` no pisa
  un `job.json` existente** sin `--rehacer-job` ([[armar-job-pisa-el-job-entero]]).
  ⚠ **No es cerrado**: `--desde/--hasta/--solo/--saltear` para desviarse, `-n` para ver los
  comandos sin correrlos (salen pegables), `-o <paso>:<flags>` para pasar flags sueltos,
  `--estado` para saber dónde quedó cada pieza, `--plan` para ver la ruta. Config declarativa
  opcional por tanda en `<TANDA>/_edicion.json` — el reemplazo del `edit_rNN.sh` a mano.
  `python editar.py --help` tiene la ficha entera.
- 🗣 **`scripts/audio/transcribir_vo.py <carpeta_pieza> <VO.mp3>`** (01-10, R68 ad2) — transcribe un VO SUELTO (mp3/wav) a `<pieza>/edit/transcripts/<stem>.json` (formato de `build_av.py`); `transcribir.py` sólo toma `adN/*.mp4`. Reintenta 8×30 s ante OOM/CUBLAS de GPU compartida; imprime palabras con tiempos.
- ✂ **`scripts/audio/recortar_tramos_vo.py <pieza> <VO.mp3> <stem> a:b […]`** (01-10, R68 ad2) — recorta tramos (silencios con clic/inhalación) de un VO ANTES de `build_av.py` y corre el transcript; deja `<stem>.wav` + `edit/transcripts/<stem>.json`. Ver IMPREVISTOS «pausas largas LARGO».
- 🎙 **`scripts/audio/aislar_voz.py <video|audio> [--motor voz|voz-llena|ruido] [--resto]`** (API 03-10: `separador(motor)` +
  `aislar(entrada, destino, motor, sep)`, la usa la etapa T de `analizar_referencias.py` con `voz-llena`) — aísla la voz,
  open-source y local (Mel-Band RoFormer vía `audio-separator`, GPU, ~10 s por 20 s). **Corre con
  `.venv-voz/Scripts/python`**, no con el 3.12 (trae su onnxruntime). SÓLO los 3 motores que aprobó Leandro
  en la escucha del 30-09 (LEJO F1): `voz` (default) · `voz-llena` · `ruido`; los otros 6 probados se
  descartaron (lista en el docstring). `scripts/audio/medir_piso.py <carpeta>` compara el piso de ruido.
  ⛔ En FOUNDER va SIEMPRE `voz-llena` (FV4): hook+cuerpo → `pegar_hook_solovoz.py --spine edit/spine_fv4.wav`;
  pieza entera → **`scripts/audio/voz_fv4_en_base.py <proyecto> <adN>`** (voz FV4 + música con la cadena del build en
  `av_nosubs.mp4`, sync verificado, video intacto, backup `edit/_old/pre-fv4/`) → `editar.py --desde subs`.
- `scripts/audio/ruido_ventana.py <proy> <adN> [--desde 0 --hasta T --lufs -30 --db X]` (08-10, R4-ANG ad10) — RUIDO BLANCO rosa bajo la voz en una ventana de `final.mp4` (config `_edicion.json[adN].ruido_blanco {desde,hasta,lufs,fade_in,fade_out,musica_in}`): fade-in 0,2 / fade-out 0,05 que termina en `hasta`, y RESTA la música de la ventana (la reconstruye con la cadena de `voz_fv4_en_base`; rampa `musica_in` s al salir). Idempotente (`final.sin_ruido.mp4` + `_ruido_estado.json`); video copy; correr DESPUÉS de fx y de cada `--desde subs`.
- `analizar-anuncio/scripts/extract.py` — desglose offline (ffmpeg+Whisper) → `analisis/<stem>/`.
- `analizar-anuncio/scripts/shot_analysis.py` — encuadre/altura/movimiento/composición (YOLO+optical flow).
- `edicion-aroll/scripts/broll_map.py` — mide a-roll/b-roll de un ad editado.
- `edicion-aroll/scripts/suggest_broll.py` — PROPONE ventanas de b-roll desde el transcript.
- `~/.claude/skills/cerebro/cerebro.py --indice | --tablero | --revisar | --diario "texto" | --diario-sesion [--boveda R]` (21-11) — SEGUNDO CEREBRO (`"Documents/Baalda Vaults/lean"`, con espacio; skill `cerebro`, local, 0 tokens; reglas en su `AGENTS.md`): `INDICE.md` (cada nota con su resumen del YAML) · `09-TAREAS/TABLERO.md` (colas `_SIGUIENTE-SESION.md` + 🔥/⏸ de la memoria) · revisión (sale 1 con secretos o `[[enlaces]]` rotos) · diario del día; `--diario-sesion` = hook SessionEnd (JSON por stdin → renglón de la sesión en el diario; nunca levanta, errores a `cerebro.log`). Tests: `test_cerebro.py`. Respaldo: repo 4 de `respaldo_github.py`.
- `~/.claude/skills/cerebro/grafo.py --armar [boveda|memoria|edicion|codigo] [--forzar] | --estado | --fondo` (22-11) — GRAFO del segundo cerebro con **graphify** (CLI `graphify` 0.9.85 por uv, extras `[gemini,mcp]`; reemplaza a la app Baalda): 3 grafos (`~/.graphify/cerebro/{boveda,memoria}/graphify-out/` · `EdicionClaude/graphify-out/`, fuera de git) unidos en `~/.graphify/global-graph.json`, que sirve el MCP `graphify` (user scope). Docs por GEMINI `gemini-3.8-flash` (claves de `~/.gemini_keys`, rota en 402/429; el default de graphify `gemini-3-flash-preview` da 402) con `--token-budget 15000` (con 60000 omitió 11/65 notas); código por AST local. Sin `SSLKEYLOGFILE` (tira OpenSSL de uv). Repo: `.graphifyignore` deja afuera `_viejos`, guiones, analisis, respaldos. SessionEnd `--fondo` = bóveda + código (sin ventana); memoria y docs del repo a mano (IMPREVISTOS 1,6 MB). ⚠ 22-11: con 2 en paralelo las 5 claves gratis dieron 429 (memoria 41/623 notas) y la 5.ª da 403 → `--max-concurrency 1`; el código va aparte (`--code-only`, 14.912 nodos en 25 s). Hooks globales `graphify hook-guard search|read` (≈0,16 s, avisan, no bloquean). Copia previa: `_backup-motor/2026-11-22-graphify/`.
- `edicion-aroll/build.py` + `subs.py` + `qa.py` — el motor a-roll (spine, subs u7, QA espectrogramas). ⭐ **Estilo `palabra`** (07-10, Leandro): `"estilo": "palabra"` en `_edicion.json`/job = montserrat2 idéntico (fuente, tracking −12 %, silueta 0,23, `mv`, `mv_zonas`, `fix`, `proper`) pero UN cartel por palabra, en seco (sin revela/pop), o DOS si ambas tienen ≤3 letras sin puntuación («a vos», «de la»); nunca junta a través de punto/coma/rótulo/`cortes_forzados`; sin pasada de huérfanas; cada cartel dura hasta el inicio del siguiente y, si la pausa real es > `palabra_pausa` (0,35 s), sale al fin de su palabra. Alta en `subs.py` (ESTILOS + `PAL`, sobrevive al forzado a `presets`), `qa_contraste_render.py` (`SILUETA_DE`/`MINIMO_DE`), `prellenar_edicion.py` (`ESTILOS_CASA`), `muestra_subs.py` (`--estilos palabra`; ahora deja el `.ass` junto a la muestra y quita `presets`/`cortes_forzados`/`mv_zonas` del job de muestra). Remotion (`render_ugc.py`) no lo necesita: sólo quema ugc-dinámico/robles, que traen su propia segmentación.
- `scripts/presets/presets_texto.py` (+ `.json`) — ⭐ 12 PRESETS DE TEXTO de `videomm.mp4` (28-09): `"presets": [{"preset","desde","hasta","textos","acento"}]` en el job → `subs.py` reemplaza el subtítulo normal en ese tramo por el preset (mismo master.ass). `muestra_presets.py` = una muestra por preset en `Downloads/MUESTRA PRESETS/`; `verificar_presets.py` = lo mide en números. Doc: `analisis/PRESETS-VIDEOMM.md` (inserts: `PRESETS-VIDEOMM-INSERTS.md`). 28-09: `"fantasma_op"` por aplicación (muestra `palabra_fantasma_opacidades`) y **`"sfx": true`** (pop opcional) → subs deja `edit/presets_sfx.json` y **`scripts/presets/sfx_presets.py <edit> [--medir-video]`** lo mezcla sobre `final.mp4` (re-mux, pop = voz −10 dB por pico, ataque en el cuadro de la palabra); re-correr tras cada `--desde subs`.
- ⭐ **Modo CURADO** de `ugc_dinamico.py` (29-09 noche, FOUNDER): si existe `<p>/_PRESETS-CURADOS.json` (destacados elegidos por Opus leyendo el guión) sólo ubica/verifica ESOS y el resto es subtítulo `"revela": true` (subs.py: un renglón, cada palabra se revela por opacidad) con `"mv_zonas"` (subs.py: MarginV por tramo) + `cortes_forzados`. Otras herramientas nuevas del 29-09: **`scripts/verificar/huecos_broll.py <edit>`** (gate: ningún talking-head solo > 5 s; lee compose/split/`_broll_extra.json`/`_hablante.json`) · **`scripts/componer/zoom_tramos.py <edit> zooms.json --aplicar`** (06-10: `"tipo": "progresivo"` DEFAULT = rampa 1,00→f con ease-in-out vía `perspective eval=frame` cúbico, `"dir": "in"|"out"`, `"mantener"`+`t_fin`, f 1,03-1,20, tramos sin pisarse; `"tipo": "seco"` = el punch-in de antes; json viejo sin `tipo` y < 06-10 = seco con aviso; render ≈ 0,4 s por s de video; medir con `scripts/verificar/medir_zoom.py <sin> <con> t0 t1`: escala por cuadro, retrocesos, 2.ª diferencia) (zooms anclados en el cuello; rechaza zooms sobre split/PIP/fondo/cutaway; parte del respaldo sin zoom) · **`scripts/componer/delta_split.py <video_full> t0 t1`** (delta del split: cabeza centrada arriba, mentón sobre el texto de la costura).
- ⭐ **`ugc_dinamico`/`presets_texto` 07-10 (R4-MADRE):** `"texto_estandar": true` en la pieza de `_edicion.json` → spec con `est_f` 0,767 (ascendente 49 px), `ancho_max` 784, `x_izq` 148; `_PRESETS-CURADOS.json`: `dy_extra`, `dx`, `cfg`, `sub_base_min`; PIP chico también por ANCHO < 700; `_broll_extra` `esquina`/`fondo` aceptan `zona`; `--aplicar` une `cortes_forzados`. Default sin la clave: nada cambia.
- **`scripts/presets/ugc_dinamico.py <T> <p> --plan|--aplicar|--verificar`** (28-09) — estilo de subtítulo **ugc-dinámico** (sólo a pedido de Leandro, `"estilo": "ugc-dinamico"` en `_edicion.json`): parte la pieza en frases, asigna preset por momento del guión / multiuso rotando, baja bajo el cuello lo que toca cabeza (rembg, cache `edit/_cabeza_cuello.json`); `--plan` → `<p>/_PLAN-UGC-DINAMICO.md`, `--aplicar` parchea `"presets"` del job, `--verificar` = gate que `editar.py` corre antes de `subs.py`. Doc: `analisis/PRESETS-VIDEOMM.md` § ugc-dinámico. ⭐ 02-10: lee `"placas"` de la pieza (`render_ugc.ventanas`) y las cuenta como oportunidad.
- ⭐ **`scripts/remotion/render_ugc.py <T> <p> [--palabra gdr1|todos|ninguno] [--solo-props] [--desde-s A --hasta-s B]`** (02-10) — ugc-dinámico con **REMOTION** (proyecto `remotion/`, Node; `npm install` hecho, Chrome headless en `remotion/node_modules/.remotion`): `subs.py` con `PRESETS_META`+`SUBS_SIN_QUEMAR` → props (renglones de `presets_texto` + palabra por palabra + PLACAS) → gate de lectura de placas → render h264 sin audio → mux con el audio original (copia) → `final.mp4`. Lo corre `editar.py` en `subs` (ASS con `"motor": "ass"`). `REMOTION_CONCURRENCIA` (default 4). **`scripts/remotion/verificar_render.py <edit> [--ref <render ASS>] [--video tramo --offset s]`**: caja de cada renglón renderizado contra la del ASS (|Δ| ≤ 12 px) y la tarjeta de cada placa, en números. Doc: `analisis/UGC-DINAMICO-REMOTION.md`. (07-10 tarde, MADRE ad6) `estilar()`: el DORADO declarado (`"acento": "dorado"`, #E09C24) sobrevive al blanco del estilo robles y los ítems de `lista_apilada` ya no se bajan a minúsculas (la enumeración va en MAYÚSCULAS); `corta_en` en un preset del job lo corta antes de un cambio de modo (se pisa en cada `--aplicar`).
- **`scripts/audio/parche_fv4_ventana.py <T> <adN> <clip.mp4> <t0> <t1> --offset <s> --fijo [--xf 0.008] [--aplicar]`** (07-10, MADRE ad6) — el FV4 se comió una fricativa («nés» de «Tenés»): en [t0,t1] del entregable usa el audio CRUDO del clip (ganancia por energía, crossfade corto), reescribe `edit/spine.wav` y suma el delta al audio mezclado de `av_nosubs.mp4` (retardo de la voz en la mezcla medido solo; música/offset/video intactos); respaldo `edit/_old/pre-parche-fv4/`. Sin `--aplicar` sólo mide.
- **`scripts/verificar/tipografia_referencia.py <video> --ocr <crudo.json> --palabra t:texto … [--fuentes dir] [--limpio av --offset s]`** (02-10) — qué FUENTE (forma de la tinta contra cada variante de las fuentes candidatas: IoU + proporción + peso), color, anillo de sombra y CONTRASTE tiene el texto de una referencia, sobre un cuadro limpio del MISMO plano. Candidatas de Google Fonts en `fonts/_candidatas/`. **`scripts/remotion/fuentes_estilo.py`**: instancias estáticas con familia propia (Roboto SemiBold/ExtraBold/Black, Roboto Mono Medium) para que PIL, libass y Chrome usen la misma letra.
- **`scripts/verificar/estilo_texto_referencia.py <video> [--out json] [--fps 6]`** (02-10, `.venv-voz`) — Gemini describe el SISTEMA de texto animado de un video (tipografías, paleta, zonas, cada texto con entrada/salida/posición); los tiempos de lectura se miden aparte con OCR (`texto_en_video.py --fps 10`). **`--animacion --tramos a-b,c-d`**: corta tramos y pregunta a 24 fps por la MECÁNICA de cada animación (entrada, desenfoque, escala inicial, palabra activa, salida); las curvas exactas, OCR a 30 fps sobre los mismos tramos.
- `scripts/analisis/costo_edicion.py` — ⛔ la BASE de toda optimización (28-09): tokens/pasos/minutos/corridas de `editar.py` por pieza desde los transcripts (cuenta por `message.id`); `--corte "<fecha hora>"` = antes vs. después; `--piezas`. Usa `costo_agentes.py`. Método: `analisis/OPTIMIZAR-FRAMEWORK.md`.
- `scripts/analisis/costo_edicion_tanda.py <T> [--inicio|--cerrar] [--desde --hasta] [--piezas N]` — (04-10) tokens de Claude por EDITAR una tanda: agentes por `[TAREA]` + coordinador por los pedidos que nombran la tanda (un pedido sin tanda hereda la anterior), en qué (categorías) y por pieza. Registro en `analisis/_costos/registro-edicion.json`: lo abre `editar.py` (`registro_costo`) en la 1.ª corrida; `--cerrar` guarda `analisis/_costos/<T>-costo-edicion.md`. Base R68: 350-410 M. **28-10 (merge 62f0af9):** `FOUNDER-H<NN>-R<n>-*` suma su `FOUNDER-CUERPO-H<NN>-*` (`--sin-cuerpo` lo saca; el registro guarda `cuerpo.hasta` para no contarlo dos veces) · cuenta los agentes de workflow (saltea el relevo «user request») · ANALISIS = línea VERIFICACIÓN (suma) · HERRAMIENTA/OTRA/PDF/TRANSCRIBIR = «FUERA del total» (se informa, no suma) · `--seco-cierre` mide sin escribir · test `scripts/verificar/test_costo_workflows.py`.
- `scripts/analisis/costo_renovacion.py` — ⛔ qué se hace en una renovación y cuánto cuesta cada ETAPA (01-10): `--plan` = las 6 etapas de los docs con su costo medido (se lee y se le dice a Leandro ANTES de empezar); `R<NN>` = lo real de esa tanda por etapa contra la base (al CERRAR los docs) → `analisis/_costos/R<NN>-costo-renovacion.md` + base `analisis/_costos/renovaciones.json`. Atribución por mención de la tanda y del comando; filas OTRO/SISTEMA/EDICION fuera del total. Detalle `reglas/SISTEMA-Y-PROTOCOLO.md` § Costo de una renovación.
- `scripts/analisis/costo_clips_tropiezos.py <T…> [--guardar] [--detalle N] [--desde-paso "AAAA-MM-DD HH:MM"]` — (11-11) cuántos CLIPS llevó cada renovada (necesarios del doc · distintos · pegados · reenvíos · LISTO · DESCARGA · mp4) y cuánto costaron sus TROPIEZOS (aviso de actividad inusual, Veo sin audio, repegado, rojos de edición, relevos de agente…) → costo ÓPTIMO de cada renovada y de una «renovada tipo» de 7 piezas, en EQ y % semanal. 0 tokens, < 10 s (3 workers). Corta cada agente de Flow en ventanas PEGAR→PEGAR (bitácora `_flow/bitacora.csv` + los comandos de la transcripción); unidad óptima = mediana de las ventanas limpias (a-roll ×2 · b-roll ×1 · imagen ×2). Atribución tanda/etapa = `costo_total_renovada.atribuir` (FLOW/EDICION cierran con aquél). `--guardar` → `analisis/_costos/<T>-clips-tropiezos.md` + `clips-tropiezos.json`; `costo_total_renovada.py --guardar` le pega la sección «Clips y tropiezos» a `<T>-costo-total.md`. Sólo tandas con bitácora de Flow (desde 10-11 15:01). Recetas: `scripts/_RECETAS-MANUAL.md` § CLIPS Y TROPIEZOS.
- `scripts/analisis/calibrar_uso.py <captura.png> [--reset "AAAA-MM-DD HH:MM"] [--guardar] [--aplicar]` — (12-11) la barra de uso SEMANAL medida en píxeles (sin coordenadas fijas; filas centrales, bordes subpíxel) → % con 2 decimales + resolución %/px; lecturas en `analisis/_costos/uso-barra.json` (+ PNG en `uso-barra/`, informe `uso-barra.md`). Calibra el 1 % del plan en EQ_MODELO · EQ · CRUDO + Opus/Sonnet: (a) DEDUCIDO desde el reset, (b) MEDIDO entre dos capturas de la misma semana (± ½ px); acota con el historial de Claude Desktop. `--aplicar` escribe `plan_1pct_eq` en la vara SÓLO con (b) y Δ% ≥ 3 (backup en `_viejos/`). Todo «1 %» es PISO (el disco no ve claude.ai/Desktop/nube). Test `scripts/verificar/test_calibrar_uso.py`.
- `edicion-aroll/venc.py` — ⛔ EL codificador de video (28-09): `*venc(crf)` → NVENC (CQ=CRF+4, perfil high) si hay GPU, si no libx264. Lo usan build · subs · transitions · fx_pass · texto_pantalla · whip_espejo; `EDICION_NO_NVENC=1` fuerza CPU. (11-10) NVENC cae con cuadros de tamaño variable (`scale eval=frame`) si la cadena no cierra en `setsar=1`; `fx_pass` verifica el mp4 (`_mp4_sano`) y reintenta solo con libx264. (11-10) `venc.mp4_sano(p, D)` + `editar.py` (`verificar_mp4_paso`): tras build·subs·cartel·fx el mp4 del paso tiene que estar sano (>10 kB, video ≈ su entrada ±0,5 s) o se repite el paso con `EDICION_NO_NVENC=1`; si sigue roto → rojo «MP4 ROTO» (~0,17 s por paso, silencioso si sano). Otros scripts de `scripts/componer/` siguen con libx264 (lento, no incorrecto).
- **`escala_pass.py`** — el estilo **ENCUADRE-ACTIVO**. ⛔ **Va en SOLO 3 piezas por tanda**
  (2026-08-11), y se eligen midiendo: las tres de **cara más chica**, que son para las que el
  estilo existe. El resto va con **el encuadre sin tocar** (`build → subs → fx_pass` con su
  apertura, sin `--zoom 1.0`). Usarlo en las diez lo convierte en fondo y sólo deja el costo.
  Es: **encuadre + progresiones de escala, ENTRE build y subs** (nunca después
  de quemar los subs: se escalaría el cartel fuera del safe zone). Cierra el plano anclando **a la
  cara** (el talking-head del motor viene ancho: cara al **14,8 %** del alto contra **20-23 %** de
  los reels que funcionan) y mete los golpes de escala **sobre la palabra**, con la gramática de
  [[keyframe-sigue-la-palabra]]: escalón = dato nuevo, rampa = explicación, b-roll en 1,0×.
  `python escala_pass.py "<proyecto>" [--base 1.32] [--paso 0.02] [--aplicar]`
  Por clip: **1×punch + zoom-out** (Leandro, 2026-08-11; antes eran dos) · **3×punch** sólo si el guión nombra tres opciones seguidas ·
  o el **estándar** (deriva pura de **±4 pp cada 3 s**, alternando in/out por clip). La apertura
  va acá también (frame 0 al **160 %** del encuadre final), así que **`fx_pass.py` se corre con
  `--zoom 1.0`**. Geometría **sub-píxel con `perspective`** + **denoise temporal**: sin eso la
  deriva lenta **centellea**.
  El techo del zoom lo pone **el prop más bajo que tiene que quedar en cuadro** (en o1, el frasco:
  a 1,45× se corta). Memorias `estilo-encuadre-activo`, `encuadre-y-progresion-de-escala`,
  `apertura-zoom-whoosh`.
- **`apertura_agresiva.py`** — el zoom-out agresivo medido de x10.mp4 (2,85x→1x en 300 ms, blur
  radial keyframeado en 3 tramos), en sus 3 usos: **apertura** (default de `fx_pass` desde
  2026-08-07 — va en TODOS los videos; `--apertura estandar` para volver al 1,20x;
  **sólo apertura sin light-leaks** — hoy es el caso raro, un molde de jump-cuts secos, porque
  desde el 23-08 la luz es LA transición y el build ya no pone ninguna —:
  `fx_pass … --cuts-from-timeline … --every 0`) ·
  **transición** (`--en <t...>`: el material del corte nace con el efecto) · **imagen**
  (`--imagen foto.png --desde t --hasta t`: overlay que entra con el efecto y queda quieto).
  Memoria `apertura-zoomout-agresivo`.
- **`whip_espejo.py`** — la **transición WHIP ESPEJO**, una de las DOS de la casa, medida del 0:09
  de x10.mp4 (2026-08-20).
  **UNA capa** que se desplaza horizontal con **relleno de borde por ESPEJO** (reflect-101), y la
  **fuente cambia de A a B en el frame en que el desplazamiento vale un ancho de pantalla** — ahí
  el wrap devuelve el cuadro entero dado vuelta y el corte queda invisible. **El frame espejado no
  se agrega: es la consecuencia del relleno**, y es el primer frame del clip que ENTRA.
  Medido: recorrido **2 anchos** (los dos clips van hacia el mismo lado) · **24 frames = 0,400 s**
  · pico **315 px/frame = 17,5 anchos/s** · **motion blur direccional horizontal** ≈ 0,17× la
  velocidad · **sin zoom**. La curva viaja como **tabla medida**, no como fórmula (la potencia
  3,85 ajusta a 5,5 px RMS pero deja el pico en 307).
  ⚠ **Va ANTES de `subs.py`**: en el original el cartel no se espeja ni se blurea, va compositado
  encima. ⚠ **No trae whoosh** — en el original el whip va MUDO, cayendo en un hueco del VO; es un
  estímulo ALTO visual yendo solo, el borde inverso de la regla de `/ritmo`, y ponerle sonido es
  decisión aparte. Y es un **acento**: en los 2071 frames del original es la única así.
  `python whip_espejo.py in.mp4 out.mp4 --en 9.117` (t = primer frame del clip que entra, igual
  que `--cuts-from-timeline`) · `python whip_espejo.py --dos A.mp4 B.mp4 out.mp4`.
  Memoria `whip-espejo`.
- `trim_vad.py` — trim de silencios VAD (compartido por los builds lN).
- **`mfa_align.py`** — alineación forzada contra el guión (Montreal Forced Aligner):
  `preparar <proyecto> <tanda.md> <N>` arma el corpus wav+lab · `alinear` corre MFA ·
  `importar` deja los word/phone timestamps en `edit/transcripts_mfa/` (mismo formato que
  Whisper, más un campo `fuera_de_guion` que avisa si el motor dijo algo que no está en el guión).
- **`mfa_dict.py`** — el diccionario de pronunciación del estudio: `oov <md...>` lista lo que le
  falta al de MFA, `armar <md...>` lo genera con G2P. **Sin esto MFA no alinea «pitido», «ginkgo»,
  «gotero», «fonoaudióloga» ni el voseo** (45 de 513 palabras del c6).
- `variedad.py` — **QA de variedad de una tanda** (base + **dinámica** + condimentos por creativo
  desde la *Matriz del día*); sale 1 si la tanda está plana. Correrlo con `fonemas.py`.
  `--registro` chequea contra las tandas anteriores (**regla madre: formato distinto por
  renovación**); `--fijar` además asienta la tanda en `_registro-formatos.json`.
  *Estado del registro: R27→R31 usaron las MISMAS 3 dinámicas (confesional, demostrativa, QA) —
  la próxima tanda tiene que traer al menos una nueva.*
- **`armar_job.py`** — arma el `edit/job.json` de un a-roll **desde cero, mapeando por DIÁLOGO**
  (nunca por nombre de archivo: el motor numera mal y los nombres mienten). Deja el orden del
  spine, el fix dict de Whisper y los parámetros de subs; el b-roll se agrega después.
  `python armar_job.py "<proyecto>" guiones/<tanda>.md <N> [--karaoke] [--mv 470] [--music X.WAV]`
- **EL FIX DICT DE SUBS SALE DEL GUIÓN, NO DE LEER CARTELES** (2026-08-13): *«Whisper no es
  perfecto pero te da una guía para seguir el guión, puede interpretar palabras similares»*. El
  bloque dice lo que el clip TENÍA que decir, así que `armar_job.py` alinea transcript↔guión
  palabra por palabra y **cada diferencia que suena igual es un error de Whisper**: el reemplazo
  es la palabra del guión. Similitud fonética rioplatense (h muda · b=v · y=ll=i · s=z=c · sin
  tildes). Sobre R41 sacó **18 correcciones**, nueve más de las que yo había encontrado leyendo
  carteles. Lo que NO suena parecido queda afuera: eso es **drift**, y lo reporta
  `qa_clips_generados`. Siguen a mano los reemplazos de 1 palabra → 2 (`gasten → Gasté en`).
  **Y lo mismo para el RECORTE**: `build.py` busca las últimas TRES palabras del bloque en
  secuencia y corta ahí — el ancla «Corte.» sólo atrapa lo que viene después de decirla, así
  que un ad-lib ANTES del ancla se colaba. Si el transcript viene corto (Whisper se comió la
  cola) no toca nada y sigue mandando el VAD. Memoria `fix-dict-sale-del-guion`.
- **UN CLIP REGENERADO SE MARCA EN EL NOMBRE** (`NUEVO` / `v2` / `BIS` / `CORREGIDO`): dice el
  MISMO diálogo que el que reemplaza, así que el mapeo por score los empata o elige el viejo — en
  R41-c7 el regenerado (el único con el dibujo bien) perdió **0,928 contra 0,961** porque Whisper
  le oyó «no hay» donde al otro «no ahí». `armar_job.py` le da **prioridad absoluta** y avisa
  cuáles detectó. **Y hay que releer sus carteles**: no hereda el fix dict del que reemplaza.
  Memoria `clip-regenerado-gana-por-nombre`.
- ⛔ **AL RECIBIR, EL LISTADO VA RECURSIVO Y POR DURACIÓN** (2026-08-30): los clips **no están
  todos en `adN/`** — hay subcarpetas (`clips/`, `b-roll/`), archivos que no son `.mp4` (la card
  del comentario es `.jpeg`) y **b-roll suelto en la raíz de `adN`**. Un `ls adN/*.mp4` reporta
  como «no llegó» algo que sí está: en VIDS3 casi cuesta dos formatos (el split de la c1 y la card
  de la c2, los dos presentes). Y la separación a-roll/b-roll **empieza** por la duración —**8,00 s es
  a-roll · 4,00 s es b-roll**—, que `ffprobe` da sin transcribir; un b-roll colado en el spine mete
  **4 s de silencio en el medio** de la pieza. ⛔ **Pero la duración ordena la sospecha, NO decide:**
  en R53 un clip de **4,00 s en la raíz de `ad4` era el CIERRE modificado** («El link está acá
  abajo»), no un b-roll. **Todo clip de 4 s se transcribe antes de tocarlo**: con voz es un bloque
  corto, mudo es b-roll. Memoria `al-recibir-una-tanda-el-listado-va-recursivo`.
- ⚠ **EL BLOQUE ENTREGADO DURA ~6,0 s, no los 7,2 que predice el criterio de fonemas** (medido
  2026-08-30: 42,2 s ÷ 7 bloques en R52-c2). Es el número con el que se calcula la duración de una
  pieza al escribirla: **7 bloques ≈ 42 s · 9 ≈ 54 s · 10 ≈ 60 s**.
- **`qa_clips_generados.py`** — **el QA al RECIBIR los clips, antes de editar**: mapea por
  diálogo, mide **drift contra el guión de hoy** (en R33 destapó 7 clips con texto viejo), marca
  acento neutro y detecta clips donde el motor **habló después del ancla**.
  `python qa_clips_generados.py "<proyecto>" guiones/<tanda>.md`
  ⚠ **La carpeta `adN` puede NO ser el creativo N** — en R34 `ad4` tenía los clips del **c5**.
  Todo el pipeline resuelve por el nombre de la carpeta: mapear cada una a su creativo por diálogo
  y renombrar ANTES de armar nada. Memoria `qa-clips-antes-de-editar`.
- **`scripts/verificar/mapear_pieza.py <TANDA> <pieza> [--ver]`** — la versión de UN comando de lo
  de arriba, para UNA pieza sola (auditoría 27-09: 27 pasos/3,7 M tokens sueltos para decir «falta
  OFERTA»): mueve `<pieza>/a-roll/` a la raíz, transcribe SÓLO esa pieza (Whisper medium, saltea lo
  ya hecho), mapea por diálogo contra los bloques del guión (mismo motor greedy que
  `qa_clips_generados.py`, `UMBRAL 0.30`), separa el b-roll mudo/alucinación de la cuenta, agrupa
  tomas repetidas por **el mismo bloque mejor puntuado de cada clip** (no por similitud clip-clip:
  un take con relleno pegado al final baja esa similitud <0,90 y tapaba el retake — R67-c3, 27-09),
  marca `+relleno` contra el spec `_bloques-*.json` y detecta un clip que cubre DOS bloques juntos
  (no es una falta). Última línea `LISTO PARA EDITAR` (exit 0) o `FALTA: <bloque> «texto»` (exit 1)
  por cada bloque sin clip. `--ver` no mueve ni transcribe: sólo mira (piezas ya editadas).
- **Una vez entregados los prompts, el guión se CONGELA.** Cambiar una línea mientras el motor
  genera invalida los clips y hay que revertir (pasó en R34-c10, 8 clips).
  Memoria `no-cambiar-guion-despues-de-promptear`.
- **`guion_desde_doc_bloques.py`** — **traduce un doc de PRODUCCIÓN al guión que leen los scripts**
  (2026-08-19). Todo el pipeline lee un solo formato (`# PARTE 1` · `## N ·` · `` `[ETIQUETA]` ``);
  una tanda escrita como doc de bloques no la lee ninguno, y el síntoma engaña: `qa_clips_generados`
  corre igual contra el guión equivocado y marca **drift en todos los bloques**. Extrae el
  audioline **hasta el `Corte.`** (sin el relleno, que no queda en el video).
- `normalizar_ancla.py` — trunca el transcript en `Corte` cuando el motor siguió hablando detrás
  (si no, el ad-lib se cuela en el corte final).
- `partir_multitoma.py` — un clip con VARIAS tomas del mismo hablante → un take por tramo,
  cortando por sus anclas internas y re-transcribiendo.
- **`qa_prompts_imagen.py`** — verifica que todo prompt de imagen declare **POSE · MIRADA ·
  ENCUADRE · MANOS**; sale 1 si alguno incumple. **Los prompts 2D CREMA se auditan con OTRA vara**
  (2026-08-11): una escena animada no tiene pose ni manos, así que se le exigen las cuatro cosas
  que ese formato sí necesita —protagonista · título arriba/abajo · fondo crema · elemento
  escénico— más el cartel literal. Y entran al gate por una segunda puerta: **no cierran en
  `no text.`** porque por definición llevan texto, y sin eso quedaban invisibles justo en el
  formato donde el motor más inventa. **Mirá el DENOMINADOR**: si dice «0 de 0» no está
  en verde, está ciego (memoria `gates-ciegos-y-gates-que-mienten`). Saltea derivadas, blockquotes
  y tarjetas de overlay (`Captura de pantalla…`), que son gráficos y no tienen pose.
- **`pegar_comentario.py`** — pega la captura sin tapar la cara (la **detecta**). Acepta
  **`--desde=` / `--hasta=`** para la ventana visible: el default (fin de la 1ª oración) solo sirve
  para un hook con pregunta. `--lateral` cuando centrada pisa el producto.
  Circuito completo en la memoria `overlays-captura-pipeline`.
- **`transcribir.py`** — transcripción word-timestamps de un proyecto entero, SIEMPRE `medium`
  (`python transcribir.py "<proyecto>" [adN...]`, re-ejecutable). Antes era un `_transcribe_words.py`
  copiado a mano en cada carpeta. ⭐ 03-10: importable sin efectos (`cargar_modelo()`, `transcribir(f, model) -> (texto, words,
  aviso)`, CLI en `main()`); la etapa T de `analizar_referencias.py` la usa (Leandro: «lo mismo que al editar»), sobre la voz aislada.
- **`qa_coherencia.py`** — **¿lo que el guión DICE se corresponde con lo que la imagen MUESTRA?**
  Es el **PASO 2.6** de `/renovacion` y va **antes de promptear**, porque después el guión está
  congelado y el error se descubre con los clips generados (R39: 6 de 10 piezas rotas). **Corta**
  cuatro ejes medibles —VO en segunda persona · género del paciente vs la VO · repregunta sin
  antecedente · deíctico sin su cosa en cuadro— y **`--ficha` muestra** los otros cuatro (quién más
  hay · momento · estado del producto · props sin imagen) tabulando, por creativo, lo que el guión
  afirma al lado de lo que el prompt declara. **La mitad de esta coherencia es semántica y no se
  automatiza**: forzarla llenaba el gate de falsos. Memoria `coherencia-guion-produccion`.
- **`qa_calco.py`** — **¿cada creativo calca al winner que la guía le asignó?** El gate que faltaba
  (2026-08-12): `qa_tanda` mira la tanda hacia adentro y `qa_cruzado` hacia atrás — los dos empujan
  a **alejarse** del modelo y ninguno tiraba para el otro lado, así que una tanda «calco de winners»
  se despega sola. **Reescrito 2026-08-13 sobre la jerarquía FORMATO → HOOK → resto.** CORTA:
  **base del slot contra la guía semanal** (si está en Downloads) · **hook semilla vivo en el
  `[HOOK]`** (≥40 % de sus palabras de contenido; se expande, no se reemplaza — `CALCO LIBRE` NO
  lo exime) · **fidelidad textual sobre lo CALCABLE** = frases del winner − *forzadas* (activo
  viejo, dosis vieja, cura, bait) − ***quemadas*** (ya dichas en una tanda entregada: calcarlas
  pondría rojo a `qa_cruzado` — ahí chocan los dos gates, y acá el choque queda con número).
  **Duración y turnos de VO ya NO cortan: informan** (`~dur`/`~VO`) — son escalón 3.
  La fidelidad se exime por pieza con `CALCO LIBRE: <motivo>` en su sección.
  **`--corpus` es el uso preventivo y va en el PASO 1**: lista los 18 winners por cuánto los
  gastamos. Al 2026-08-12 **v05, v12 y v14 están al 100 %** y v16/v06 al 90 % — el MARTES pide v12
  y v14. Llamarle «calco» a lo que se hace sobre un winner agotado es ponerle un nombre que no lo
  describe. `python qa_calco.py guiones/R<NN>-<DIA>/ [--detalle]` · `... --corpus`
- ⛔ **`qa_orden_bloques.py`** — **¿cada take está en SU bloque, o hay dos dados vuelta?**
  (2026-08-26). Es el control que faltaba, y mide lo que **ninguno de los otros dos mide**:
  `qa_clips_generados` mira **la cuenta** (completa ≠ en orden) y `armar_job` imprime **el score**
  del bloque que eligió, que dice si el take se parece a ese bloque pero **no si se parece todavía
  más a otro**. Por cada take: bloque asignado, score y **margen contra el segundo mejor**.
  `python qa_orden_bloques.py "<proyecto>" <guion.md> [adN…]` · sale 1 si algo hay que mirar.
  **Va DESPUÉS del build y ANTES de subs** — reordenar takes obliga a rehacer el build, no los
  subtítulos.
  **Lo que se rompe sin esto:** la pieza 4 de R48 se había reescrito al generar (talking-head en
  1ª persona → QA-comentario en 3ª), los scores colapsaron a **0,32-0,37** y el cierre viejo
  terminó en el bloque del comentario — **seis bloques mal ordenados cuentan la historia al
  revés**, con los dos gates anteriores en verde. **Vara sana: margen ~+0,50**, medido sobre las
  10 piezas de R49 (mínimo +0,48); marca con `!!` cuando el mejor candidato no es el bloque
  asignado, o cuando el margen baja de **0,12**.
- ⛔⛔ **`qa_cortes.py`** — **¿está bien cortado cada take? LA ONDA + lo que quedó detrás**
  (Leandro, 2026-09-02: *«necesito que de ahora en adelante apliques ese protocolo de verificación
  final»*). **PASO OBLIGATORIO de toda pieza**, entre el build y los subs.
  `python qa_cortes.py "<proyecto>" [adN…]` · sale 1 si algo hay que mirar.
  Automatiza lo que Leandro hace a ojo en CapCut —mirar la **forma de onda** y cortar justo después
  de la última palabra— y responde cuatro cosas por take: **qué palabra queda · qué quedó AFUERA ·
  si la onda ya bajó al cortar · si hay un CHASQUIDO en el aire que quedó adentro.**
  ⛔ **Un PICO no es VOZ.** La primera versión tomaba el máximo de la ventana y marcó «voz pegada al
  corte» por un chasquido de boca de **5 ms**, con el corte perfecto. La voz **se sostiene**: para
  contar, la energía tiene que estar alta **3 frames seguidos (15 ms)**. Por eso separa los dos
  casos, que se arreglan distinto: **`!! MUERDE`** = el corte cae con la palabra sonando, hay que
  correrlo · **`!! CHASQUIDO`** = el corte está bien pero quedó un ruido en el aire, se acorta con
  **`"tail": 0.03`** en ese take del job · **`· seco`** = la onda todavía baja, es normal.
  ⚠ **El chasquido es real, no ruido del gate:** en R54b-c8 había un «tsk» de boca a **−11 dB**
  —casi el nivel de la voz— 55 ms después de «acá», **dentro** del entregable; con `tail 0.03` el
  corte pasó de 7,620 a 7,490 y quedó afuera. Es exactamente el caso que Leandro corrige a mano.
  ⛔ **Y el AIRE arranca en la última palabra, no 120 ms antes del corte.** Con la ventana fija, un
  take de **cola cero** se medía DENTRO de la palabra y su propio pico salía como chasquido.
  ⭐ **Midiendo el aire de verdad apareció lo que ningún control veía:** en R54b-c1, «noche»
  terminaba en 7,06 y había **energía sostenida hasta 7,55 con pico a −9 dB** —medio segundo de
  algo que **Whisper no transcribió**, una respiración o un ad-lib entre dientes— y el corte en
  7,88 se lo llevaba puesto.
  ⛔ **Dos palancas POR TAKE en el `job.json`, y se combinan:** **`"tail": 0.03`** acorta el aire
  (para el chasquido) · **`"fin_por_guion": true`** hace que el fin lo fije **la última palabra del
  guión** ignorando el VAD (para el ad-lib). `tail` solo no alcanza cuando el problema es la
  referencia: `end_ref = max(lw, sp_e)` con guarda de 0,8 s, así que el VAD toma el ad-lib por voz
  y estira el fin. El build imprime `fin por guión … VAD 7.72 -> última palabra 7.06`.
  ⚠ Se mide sobre el **CLIP FUENTE**, nunca sobre `av_nosubs.mp4` (ya tiene la música mezclada y la
  cola siempre da energía). Corrida completa sobre R54b: **116 takes · 0 muerden · 0 chasquidos ·
  1 seco · 115 limpios**, con tres takes corregidos (c1, c8, c9).
  Memoria `qa-cortes-la-onda-y-el-chasquido`.
- ⛔ **`scripts/verificar/subs_vs_guion.py <TANDA> <pieza…> [--guion <md>]`** (2026-09-27) — **EL GATE
  del subtítulo QUEMADO contra el texto de los BLOQUES**, par a par. Lee `edit/master.ass` (sin tags,
  capas de silueta/karaoke fundidas en orden de archivo) y el `.md` de la tanda (`## N ·`, una línea
  `[SECCIÓN]` por bloque, sin `A:`/`VO:`), en el orden de los takes (`seccion` de cada take; sin
  `seccion` → su `g`; sin takes, VO sobre b-roll → todos los bloques). Normaliza minúscula, tildes,
  puntuación y número (`sesenta`=`60`, `5.000`=`5000`). Tipos: PEGADA · PARTIDA · SUSTITUCIÓN · FALTA ·
  EXTRA · RELLENO (relleno del spec que se coló: es el corte) · **INVISIBLE** (cartel <0,08 s: el
  timeline colapsó palabras). **Sale 1** si queda algo sin declarar. Corre en `editar.py` paso
  `qa_subs` (después de `subs`, antes de `cartel`/`fx`). Error de Whisper → `fix` (token→texto,
  también PARTE: `"provémentra": "probé mentra"`) o **`fix_seq`** del job (secuencia→texto, UNE:
  `"me entra el": "mentra es"`, nuevo en `subs.py` 27-09); habla real distinta → `edit/subs_declarado.json`
  `{"declaradas":[{"sub","guion","motivo"}]}`. Imprime la entrada de `fix`/`fix_seq` sugerida.
  Nació porque R66-c5 salió con «Provémentra» y todo verde: `qa_subs_guion` lo veía pero sale 0.
- **`qa_subs_guion.py`** — **el diff palabra por palabra del GUIÓN contra lo que va a quedar en el
  CARTEL** (2026-08-26; ⚠ **informativo: sale SIEMPRE 0** — el que corta es `subs_vs_guion.py`; vivía suelto en un scratchpad y se reescribía cada tanda). Va **entre el
  build y `subs.py`** y es el último control antes de quemar. Aplica el `fix` del job sobre el
  `timeline.json` y muestra las diferencias; cada una se decide por lo que ES:
  **suena igual** → error de Whisper (un token al `fix`; si cambia la cantidad de palabras o la
  suelta es ambigua, **parche de timeline por SECUENCIA de texto, nunca por tiempo**) ·
  **suena distinto** → es lo que se dijo en cámara y **se ADOPTA en el doc**.
  `python qa_subs_guion.py "<proyecto>" <guion.md> [adN…]` (sin adN, todos los que tengan timeline).
  ⚠ La clave del fix se arma **exactamente como `subs.py`**: minúscula, sin puntuación y **CON
  TILDES**. Pelando la tilde antes de buscar, `garantías→garantía` no engancha nunca y el gate
  reporta un desajuste que en el video no existe.
  ⛔ **MIDE EL TIMELINE, QUE NO ES LO QUEMADO — y por eso normaliza el número** (26-08): `subs.py`
  convierte los números escritos a **cifra** al quemar («siete» → «7»), y Whisper ya trae en cifra
  los que él transcribe («60»). Midiendo crudo, el gate hacía las dos cosas mal: **reportaba** seis
  diferencias por corrida que el motor iba a producir igual —el ruido que entrena a ignorar el
  gate— y **no veía** las que subs.py introduce después. Ahora normaliza los dos lados con **la
  tabla `NUM` leída del propio `subs.py`** (se lee del archivo, no se importa: `subs.py` corre al
  importarse y el import fallaba en silencio cayendo a una tabla de respaldo).
  ⛔ **Pero el CIERRE se mira aparte**, porque igualar el número por su valor esconde el caso que
  de verdad rompe: `treinta: → 30.` — el punto **parte la oración en dos carteles** y separa la
  mitad que argumenta. Sale como `PUNTO DE MÁS`. Verificado quitando el fix de la c19 y viendo que
  lo detecta.
- ⛔ **LOS PARCHES POR SECUENCIA VAN EN EL JOB** (2026-08-30) — campo **`"parches"`**:
  `[[["pasa","la","sangre"], ["pasa","a","la","sangre"]], …]`. `build.py` los aplica al generar el
  timeline e **imprime cada uno**, o avisa si la secuencia ya no está. Antes vivían sólo en el
  `timeline.json` y **todo re-build los borraba en silencio** — me pasó **tres veces en una sola
  sesión** con la regla ya escrita, porque el re-build siempre viene motivado por otra cosa.
  Memoria `parches-viven-en-el-job`. El texto histórico de esa trampa:
  ⛔ **TODO RE-BUILD BORRABA LOS PARCHES DEL `timeline.json`** (2026-08-26). El `fix` del job
  sobrevive —vive en el job—; los **parches por secuencia, no**: `build.py` regenera el timeline
  desde los transcripts. Y no avisa nadie, el build termina bien y **el subtítulo sale con el
  error de vuelta**. Pasó al agregarle el insert de producto a la c18, que ya tenía parcheado
  `gota si → gotas y`. **Después de cualquier re-build, correr `qa_subs_guion.py` otra vez** —
  es lo único que lo destapa.
- ⛔ **VERIFICAR UNA PALABRA: NI `initial_prompt` NI EL NOMBRE — LA ENVOLVENTE** (2026-08-26).
  Cuando el diff da una diferencia que **no suena parecido**, la regla dice adoptar; pero si lo
  adoptado no significa nada en contexto, primero se comprueba — y **el método obvio está roto**:
  re-transcribir el clip pasándole el bloque como `initial_prompt` hace que Whisper trate el
  prompt como **contexto ya dicho** y **se coma la oración entera** (medido: devolvió el clip
  empezando por la segunda oración). El método que sí funciona es medir la **forma** de la
  palabra: duración + envolvente a 5 ms. En el c18, «así» vs «atrás» se resolvió viendo
  **vocal → 65 ms de silencio → burst → /ras/** en 0,460 s: la oclusiva de «atrás» está en el
  audio, así que se adoptó. Misma familia que «el nombre del archivo no es el contenido»:
  **se mide la señal, no lo que otra herramienta dice sobre ella.**
- ⛔ **EL FALLBACK DE FUENTE CAMBIA LA TIPOGRAFÍA SIN AVISAR** (2026-08-26, al re-tipear la card
  de la c16). `ImageFont.truetype` sobre una ruta inexistente lleva a un `except` que cae a Segoe
  UI y **la card sale con otra letra sin un solo error**. Es el mismo modo de falla que
  «Inter 28pt» en `subs.py`. Poppins vive en **`fonts/Poppins/Poppins-*.ttf`**, no en `fonts/`.
  Todo script que elija fuente **corta si no la encuentra**, nunca cae a otra.
- ⭐ **`scripts/verificar/contraste_zonas.py`** (28-10, Leandro: «estandarizar qué contraste es ideal en ese video, no revisar en todo momento») — tabla por pieza: tercio superior/medio/inferior (el del sub marcado) × color de la PALETA → lee con `--sombra nube` / `nube-suave` / NO. Se mide UNA vez → `<adN>/edit/contraste_zonas.json`; el editor la mira ANTES de poner un texto eventual y `cartel_contraste.py` la usa para la salida («→ salida:» sin `--sombra-ganancia` > 1 ni caja) y para el aviso «SOMBRA DE MÁS». `python scripts/verificar/contraste_zonas.py <proy> <adN>`.
- ⛔ **`qa_contraste_subs.py`** — **¿el subtítulo se va a leer sobre ESE fondo?** (2026-08-28,
  pedido de Leandro: *«quiero definir algo para que vos mismo verifiques el sombreado según la
  claridad del fondo justo donde iría el subtítulo»*). Nace de que **dos de los cuatro estilos
  —`inter` y `montserrat2`— van sin contorno y sin sombra**: sobre negro se ven perfectos y sobre
  fondo claro el blanco desaparece, y hasta ahora eso se decidía mirando un frame elegido a ojo.
  `python qa_contraste_subs.py "<proyecto>" [adN…] [--estilo montserrat2]`
  · Mide el **rectángulo donde cae el cartel** —alto de la línea, ancho del cartel de ese momento,
    centrado—, no la banda entera: el aire de los costados baja el promedio y esconde el caso que
    importa. Muestrea en cada palabra.
  · Devuelve **luma** (con lo que uno mira el frame) y **contraste contra el blanco** en escala
    WCAG, que es el que decide: **≥4,5 para un estilo sin nada** · **≥3,0 con contorno fino** ·
    la silueta de `u7` no se marca nunca.
  · Y la **TEXTURA** (desvío estándar) aparte: un fondo de luma media pero muy dibujado rompe la
    lectura aunque el contraste dé. **Umbral 70, calibrado** contra los dos casos que ya sabíamos
    mirando — la c5 de R50 (pizarrón liso, 52) donde `montserrat2` se ve perfecto, y la c8 (remera
    estampada, 77) donde el estampado se mete adentro de la letra. Con 55 saltaban 9 de 10, que es
    un gate que enseña a ignorarlo.
  ⭐ **Primera corrida, forzando `montserrat2` sobre las diez de R50: pasan 3** (c5, c6, c7) y
  **caen 7**. La c8 da 2,1:1 con 155 de 171 instantes por debajo — exactamente lo que se veía.
  ⚠ Los umbrales son **la escala de WCAG, no una medición nuestra**: son un punto de partida y hay
  que corregirlos con el primer caso que se vea mal pasando el gate, o al revés.
  ⚠ El rectángulo es una **estimación** de dónde cae el cartel. Para el chequeo exacto DESPUÉS de
  quemar, la forma correcta es **restar `final.mp4` contra `av_nosubs.mp4`** y quedarse con la
  máscara real del texto — la misma técnica que el cartel (verificar por diferencia, no por color).
- ⛔ **`qa_contraste_render.py`** — **cuánta silueta hace falta, medida sobre el RENDER** (2026-08-28).
  Hermano del de arriba, y **el que decide**: el de fondo sirve para elegir ANTES de quemar, éste
  mide el frame ya quemado, que es la única forma de juzgar una sombra —la sombra no cambia el
  fondo, cambia lo que rodea a la letra—. **Vale para el sub por defecto y para todo estilo**
  (Leandro, 28-08); sin `--estilo` usa el de cada pieza.
  `python qa_contraste_render.py "<proyecto>" [adN…] [--estilo montserrat2] [--instantes N]`
  · ⛔ **VARIOS INSTANTES (08-10)**: mide los `N` (default 5) más comprometidos por el fondo, ≥ 1,5 s entre sí, y pide lo MÁS ALTO
    que pidió alguno (antes UN solo: `palabra` con `silueta_fuerza` 0,3 daba verde). Palabra corta sin texto medible en el cuadro
    exacto → cuadros vecinos ±0,05/±0,10 s (`medir_cerca`) antes de «SIN MEDIR». `presets` y `caja` siguen con un solo paso.
  · ⛔ **EL UMBRAL DEPENDE DE LO QUE EL ESTILO YA TRAE** (2026-08-29): **4,5:1** para un estilo
    sin ninguna defensa · **3,0:1** para `montserrat`, que lleva contorno fino. Estaba fijo en 4,5
    para todos, así que le pedía silueta a un estilo **cuya definición es no tener sombra** — los
    tres valores ya estaban escritos en `qa_contraste_subs.DEFENSA` y este gate no los usaba. Al
    corregirlo, la c2 de R52 pasó de «pide silueta 60 %» a **ok tal cual** con 3,2:1. El
    encabezado imprime los dos umbrales, para que no se lea el número contra la vara equivocada.
  · Mide **por DIFERENCIA**: la máscara del texto sale de restar `final.mp4` contra
    `av_nosubs.mp4` (buscar «píxeles casi blancos» se come una remera crema). De ahí el **núcleo**
    del glifo y el **anillo de 6 px** alrededor, y compara esos dos.
  · **Escala la SILUETA, no el contorno**: el borde nítido le cambia el carácter a la letra, la
    silueta la deja igual y sólo le pone el halo detrás. `subs.py` acepta
    **`"silueta_fuerza": 0-1`**, que escala bord, blur y opacidad de las tres capas (1,0 = la de
    `u7`). Antes la silueta venía en un solo tamaño: o entera o nada.
  · ⛔ **Elige UN ESCALÓN MÁS que el mínimo** (Leandro: *«no lo hagas al mínimo mínimo, sino un
    poquito más oscuro»*): el primero que pasa queda al borde de un umbral que además es prestado
    (WCAG), no medido por nosotros. ⚠ **Pero sólo si hizo falta subir** (fix 2026-08-29): cuando
    «tal cual» ya pasa, la pieza no está al borde y no hay nada que compensar. Sin esa guarda el
    gate **no convergía** —aplicabas lo que pedía y la corrida siguiente pedía el peldaño de
    arriba, para siempre—, que es exactamente un rojo que enseña a ignorar los rojos.
  · ⛔ **LA ESCALERA ES `0,25 · 0,40 · 0,60 · 0,80 · 1,00`** (Leandro, 2026-08-29, en dos pasadas).
    Primero **subió 10 puntos por peldaño salvo el último** —era `0,15 · 0,25 · 0,35 · 0,50 · 0,70
    · 1,00`—, y después el **segundo peldaño quedó fijo en 0,40** mirando el frame: el caso que lo
    decidió es la **remera estampada de la c9 de R51**, donde a 0,35 el dibujo del fondo todavía se
    metía adentro de la letra. **Ese contraste va siempre en 40 %.** De paso se retiró el 0,45: a 5
    puntos del anterior no se distingue a ojo, así que era una corrida más del gate que no cambiaba
    ninguna decisión — los saltos útiles son de 15-20 puntos. La escalera vieja de 6 peldaños era
    `0,25 · 0,35 · 0,45 · 0,60 · 0,80 · 1,00`.
    El **1,00 no se toca**: es la silueta completa de `poppins` y es el techo físico. Medido
    re-renderizando R51 con la escala nueva: las diez piezas suben (ad9 5,7:1 → **7,5:1**, ad1
    8,1 → **10,0**) y ninguna cambia el carácter de la letra, porque la silueta sólo agrega halo
    detrás. **Una tanda entregada con la escala vieja queda más floja que la siguiente**: al
    re-renderizar se mapea peldaño a peldaño (0,25→0,35 · 0,50→0,60 · 0,70→0,80 · 1,00→1,00) y
    alcanza con rehacer **subs + fx**, sin tocar el build.
  ⭐ **`u7` pasa en las diez piezas de R50 con 10:1 a 19,8:1** — el estilo por defecto no necesita
  nada, y eso deja el gate como lo que es: la guarda para los estilos sin defensa.
  ⚠ **El primer peldaño de la escalera es LA PIEZA COMO ESTÁ.** Arrancarla en «sin nada» medía a
  las piezas `u7` sin su silueta y reportaba como «lo que tiene» un contraste ajeno. Y al forzar
  otro estilo hay que **sacar del job los campos sueltos**, o se mide una mezcla: la defensa del
  estilo sale de la tabla `SILUETA_DE`, que espeja los presets de `subs.py` — si allá se agrega un
  estilo, acá también.
  ⚠ **`qa_contraste_render.py` espera `<proj>/adN/edit/`** — en un proyecto con otra convención
  de carpeta (p. ej. `FOUNDER/ALEJO-EDIT/adhN/pip/`) el loop lo salta EN SILENCIO y termina
  imprimiendo «TODO EN ORDEN» sin haber medido nada (`IMPREVISTOS.md` §7). Se corre sobre un
  proyecto espejo con `adN/edit/{av_nosubs.mp4,timeline.json,job.json}` copiados.
- ⛔ **KARAOKE-BOLD ANIMADO — estilos `"4"`/`"5"` de `subs.py`** (Leandro, 2026-09-25: *«que 2 de
  los videos sean karaoke-bold... reformá karaoke-bold para que la casilla de color que acentúa
  tenga esta mini animación»*, sobre la referencia `I had such a good time with Leva...mp4`).
  Estos dos estilos pasan de *«existen, no se usan por default»* (`estilos-caja-existen-no-se-usan`)
  a USADOS — es el pedido explícito de esa fecha.
  **Lo medido en la referencia** (720x1280, 30fps — el fps del fuente es el límite de resolución
  temporal): la casilla de la palabra activa nace ya cerca de su ancho final dentro de UN frame
  (33 ms) y sigue creciendo 4-7 % más, SIMÉTRICA respecto de su propio centro (el borde izq. y el
  borde der. se mueven la misma cantidad hacia afuera — scale-in, no slide ni crecimiento
  izquierda→derecha), hasta asentarse en 2-4 frames más (67-130 ms totales), curva ease-out. Sin
  cambio de color, posición ni alto.
  **Cómo se llevó a `subs.py`**: la caja de esta casa no es un rectángulo vectorial sino el
  contorno grueso del propio glifo (`\bord{KCAJA_PAD}` — evita medir la posición de cada palabra a
  mano). El mismo patrón medido —crece simétrica desde el centro— es exactamente lo que hace
  animar **`\bord` de 0 a `KCAJA_PAD` con `\t(0,pop_ms,accel,\bord…)`** de ASS: el borde crece
  hacia afuera desde el glifo por igual en todas direcciones. `\t` es relativo al Start del propio
  evento, y el evento de la palabra activa ya arranca en `ws` — no hace falta ningún cálculo extra.
  Config por job (con default): `"kbold_anim": true` · `"kbold_pop_ms": 100` ·
  `"kbold_pop_accel": 0.45` (<1 = ease-out). ⛔ Color (27-09): `"karaoke_caja": "naranja|azul|amarillo|rosa|verde|rojo"` (rojo = #D0021B, agregado 03-10 para jj4 de R68; jj3 = naranja)
  (paleta estándar de Leandro, alternar en la tanda) o un &HBBGGRR libre. Medir una referencia nueva:
  `python scripts/analisis/medir_karaoke_ref.py "<video>"` (un comando, ROI automática). `"kbold_anim": false` vuelve a la caja estática de
  antes — compat total con jobs viejos que pedían `"4"`/`"5"` (salen MEJOR, no distinto).
  Verificado con `measure_box.py` (ad hoc, pixel-diff del bbox de color por frame) sobre el propio
  render de prueba: la caja pasa de ~1680 a ~3244 px de área activa en 4 frames tras el onset de
  cada palabra, y vuelve a caer y crecer en la palabra siguiente — el pop se repite por palabra.
  `karaokebold.py` (raíz del repo) es el camino RASTER (PIL + overlay `.mov`, sin ASS/libass) y
  queda como respaldo para jobs que ya lo pedían así; no lleva la animación — su docstring apunta
  acá. Aplicado 2026-09-25 en FOUNDER-ALEJO **lejo3** (estilo `4`, caja roja) y **lejo6** (estilo
  `5`, caja naranja). Memoria `subs-karaokebold-fondo`.
- **`qa_audio.py`** — **cuánto sobresale la voz por encima de la música, MEDIDO** (2026-08-24,
  pedido de Leandro: *«no puedes garantizar una diferencia óptima entre voz y música de fondo, para
  no tener que revisar siempre yo»*). Reconstruye **las dos ramas como las arma el builder** —la
  voz con su `loudnorm`, la música con el suyo— y resta los LUFS integrados. `python qa_audio.py
  "<proyecto>" [adN…]`.
  ⚠ **No se mide sobre el render.** El primer intento buscaba los huecos sin palabra para oír la
  música sola: en esta casa el trim deja **0,0-0,5 s** sin voz en piezas de 40 s y no alcanza para
  medir nada. Midiendo las ramas el número es igual de real y no depende de que la pieza tenga
  silencios.
  ⛔ **LA MÚSICA BAJÓ 8 dB el 2026-08-25** (Leandro: *«bajar 8db la musica»*): el par pasa a
  **voz -14 / música -45**, o sea **31 dB de diseño y ~29 medidos**. Se cambió el **default de
  `armar_job.py`**, no el mix de una pieza — si sólo se arregla en el job de la tanda en curso, la
  siguiente vuelve al nivel viejo y no se entera nadie hasta escucharla. La banda del gate se corrió
  con él (27-35). ⚠ **Las 17 piezas de R47 y VIDS2 quedaron al nivel viejo** (-37): si se re-entregan,
  hay que rehacerlas o la mezcla de las dos tandas se escucha despareja.
  **El par anterior era voz -14 / música -37 = 23 dB; lo MEDIDO eran 21** (`loudnorm` no aterriza
  clavado en el target: la voz sale a -15,0 y la música a -36,1). La banda va **19-27** centrada en
  lo medido, no en lo declarado — si no, todo sale «al borde» y el gate se vuelve ruido.
  ⭐ **Lo que más importa no es el valor sino la DISPERSIÓN**: una pieza 4 dB fuera del resto es la
  que obliga a escuchar las ocho. Topes: **3 dB** de separación y **2 dB** de LUFS entre piezas de
  la misma tanda. Con `"musica_declarada": "<motivo>"` en el job, una pieza queda fuera del
  cálculo y **se imprime en cada corrida** (misma familia que `EXCEPCIÓN DECLARADA`).
  ⛔ **El agujero que vino a tapar, y lo encontró en la primera corrida:** `build_av.py` —el
  pipeline de VO sobre b-roll— mezclaba la música con una **ganancia lineal** (`music_vol`), sin
  normalizar nada. La pieza 6 de VIDS2 daba **17,2 dB** de separación contra los 21 de las otras
  siete, y salía a **-20,0 LUFS** contra -15: 5 dB más callada en el feed. Arreglado declarando
  `voice_lufs`/`music_lufs` en el storyboard (`VIDS2/ad6/_build_av6.py`) → 21,8 dB y -14,2 LUFS.
  Las nueve de R47 ya estaban parejas (20,9-21,7, dispersión 0,8): el a-roll normaliza las dos
  ramas y por eso nunca se movió.
- **`qa_reno.py`** — **TODOS los controles de una tanda en un comando, imprimiendo solo lo rojo**:
  qa_tanda (8 gates) + qa_cruzado + sync_bloques + qa_prompts_imagen + **pdf_config** + **qa_calco**
  (este último solo si la tanda declara `BASE vNN`). Marca ROJO los verdes ciegos («0 de 0»,
  «coinciden: 0»). `python qa_reno.py guiones/R<NN>-<DIA>/ [--fijar]`
  **`pdf_config` (2026-08-09)** compara el hook y la base de cada pieza del `_pdf-*.json` contra la
  Matriz: ese config se escribe a mano y **ningún gate lo miraba**, así que el PDF de R39 se
  entregó con **cuatro hooks viejos** —los previos a «el síntoma va en la primera oración»— porque
  la corrección se aplicó al guión y el config quedó donde estaba. **El PDF es lo único que se lee
  entero: si miente, da igual que el guión esté bien.**
  Además imprime la **EXCEPCIÓN DECLARADA** de bases aunque el gate pase (ver abajo).
- **`armar_bloques.py`** — **el doc de avatar-bloques SE GENERA, nunca se escribe a mano**: lee el
  guión + el spec `_bloques-*.json` de la carpeta (imágenes, gestos, VO, pizarra) y emite el doc en
  el formato exacto de los gates.
  (07-10, R74-c1) Dualcast con las DOS personas EN CUADRO (Leandro: «son hombre y mujer en cuadro. dualcast»):
  `"vo": {"genero": …, "edad": …, "en_cuadro": true}` → la otra voz va `(perfect lipsync)` y `TALKING just desde…`,
  sin el cierre `NO-LIPSYNC` (que existe para que la de cuadro no mueva la boca por la de afuera). Sin `relleno_inicio`.
  ⛔ **CADA GUIÓN SE LEE SOLO** (Leandro, 2026-08-19): *«un guión debe contener prompt/s-avatar o
  prompts-imagen + (opcional: prompt comentario) + bloques»*. Se fue la **PARTE A de b-roll**: cada
  clip se reparte a su pieza por el campo `para` y se emite adentro de ella. Y una pieza de
  comentario declara `"comentario"` en el spec — la captura del hook es un entregable con prompt,
  no algo que se improvisa al editar.
  ⚠ **`notas` y `notas_final` son LISTAS.** Con un string, el `for` iteraba **carácter por
  carácter** y escribía una letra por línea: el doc de R45 salió con **1478 líneas de basura** y
  ningún gate lo vio (el .md se generó sin error). Ahora se normaliza. El audioline coincide por construcción; falla si el spec nombra
  un bloque que el guión no tiene. Spec plantilla: `guiones/R36-MIERCOLES/_bloques-r36-miercoles.json`.
- **`qa_cruzado.py`** — la repetición **contra las tandas YA ENTREGADAS** (lo que `qa_tanda.py` no
  ve: ese mira solo hacia adentro). N-gramas de 6 palabras contra todas las renovaciones previas,
  exceptuando la dosis textual. **La audiencia es la misma y ya vio lo anterior.**
  `python qa_cruzado.py guiones/<tanda>.md` · **`--frase "…"`** testea UNA línea candidata al
  instante — para las 3-4 riesgosas (mecanismo, cola de la dosis, CTA) MIENTRAS se escribe.
- **La guarda del LEDGER vive en `build.py`**: si un b-roll del job ya está registrado para otra
  renovación, el build no arranca (re-render de una pieza entregada: `"ledger_ok": true`).
- **`scripts/verificar/leer_entregable.py <final.mp4…> --out <proyecto>/_logs/lectura`** (30-09) — Whisper medium
  del ENTREGABLE a texto con tiempos, para la LECTURA DE COHERENCIA (la hace el modelo leyendo; el script no juzga).
  De a uno con la GPU libre.
- ⭐ **`scripts/verificar/etapa_pieza.py <TANDA> <pieza> av|texto`** (11-10) — los controles del CIERRE que ya se
  pueden medir, ANTES del render siguiente (= `cierre_pieza.py --etapa`). Lo corre `editar.py` solo: `av` antes de
  `subs` (sobre `av_nosubs.mp4`), `texto` antes de `fx` (sobre `final_txt`/`final`). Rojo = no renderiza. Huella en
  `edit/_etapas.json` (sin cambios → no se repite) · logs `_logs/<p>_etapa_<x>/` + `_estado.json` · apagar:
  `editar.py --sin-etapas` / `EDITAR_SIN_ETAPAS=1`. Con el Python312 (cv2), nunca el de `video-use/.venv`.
- ⛔ **`scripts/verificar/cierre_pieza.py <TANDA> <pieza>`** = `editar.py <TANDA> <pieza> --solo cierre`
  (2026-09-27) — **EL CIERRE en un comando**: qa_cortes · aire_bloques · orden · qa_subs_guion · contraste ·
  subs_vs_guion · freezedetect (−60 dB, d=1,0) · cuadro_intruso `--luz` · capa_vs_persona (cartel e inserts) ·
  sub_vs_cabeza_pip + minipausas (FOUNDER) · qa_caption_face · qa_final_video (`cortes_al_compas` SALIÓ del
  cierre el 02-11, OK Leandro: siempre ACEPTADO desde el 27-09; queda suelto). Cada corrida (cierre y etapas) agrega
  sus rojos a `analisis/_gates/rojos.jsonl` (02-11, ver `rojos_por_gate.py`). Muestra 1 línea por control y sólo lo rojo; un rojo se da por ACEPTADO si la cola/`_edicion.json`
  tiene una línea «ACEPTAD…» con la pieza y el control. Sin `cartel` ni `_cartel`/`sin_cartel` → ROJO (R67-c5
  salió sin cartel). Validado 27-09 contra R67 c2/c3/c4, R65-ad5, R66-c5 (logs en `<tanda>/_logs/<pieza>_cierre`).
  04-10: + **`tamano_texto`** (vs. SU referencia, `.venv-voz`; sólo con referencia — `cartel_auto.referencia`; texto de
  FONDO → `"tamano_ignorar": "regex"` en la pieza; declarable `_cierre_tamano`) y **`coherencia`** (si existe
  `scripts/verificar/coherencia.py`: rc 0 verde · 1 rojo «⚠ …» · 2 no aplica; si no existe, SIN DATOS con aviso).
- ⛔ **`scripts/verificar/diagnostico_rojo.py <TANDA> <pieza> [--paso X]`** (04-10) — **el último ROJO de la pieza
  explicado, sin tokens**: toma el último bloque de `_logs/<script>.log` que nombra la pieza (los logs son de la
  TANDA) y los de `_logs/<pieza>_cierre/` (estado de la tabla del último cierre), extrae lo que falla (ROJO,
  Traceback → excepción, `!!`, fila fuera de banda), rankea filas de `IMPREVISTOS.md` (idf + gate/excepción ×3 +
  §citada + frase en MAYÚSCULAS + pieza) y escribe `<pieza>/edit/_ROJO.md` (≤ 15 líneas: gate · qué dijo · 1-3 filas
  con n.º de línea · comando de la fila). `editar.py` lo llama SOLO cuando un paso de pieza sale rojo. Nació porque
  los `editor` gastaron ~22 M tokens en R68 leyendo logs + grep de IMPREVISTOS. Nunca frena (falla → aviso, rc 0).
- ⛔ **GATES NO DECLARABLES del cierre (07-10, Leandro «VIENES OLVIDANDO MUCHÍSIMO»)** — `cierre_pieza.py` los corre sobre el
  ENTREGABLE y un rojo NO se acepta con declaración: **`scripts/verificar/costura_degrade.py <PROY> adN`** (split en degradé:
  pico fila-a-fila en la costura ≥ 30 y ≥ 4× vecinos = corte RECTO; medido recto 50-85, degradé 4-19) · **`scripts/verificar/micro_plano.py <PROY> adN | --video X`** (10-10, gate del cierre NO declarable: ningún plano < 0,3 s; timeline + scene-detect) ·
  **`scripts/verificar/bordes_broll.py <PROY> adN`** (b-roll exacto al cuadro: entregable vs base sin b-roll en la zona de
  cada tramo; lee `split.json`, `compose.json`, `_broll_extra.json` y (07-10) los cutaways del JOB vía `cutaways_job()` =
  `ins` de cada toma en `timeline.json` (lo escribe `build.py`; build viejo → aproximado + aviso), que también usa `huecos_broll.py`; (08-10) ignora los inserts de `compose.json` con `"card": true` (card de comentario detrás de la cabeza: el fondo ES a-roll); excluye zooms y luces del fx; «A-ROLL ASOMA»,
  «B-ROLL AUSENTE», «b-roll de más») · **`scripts/verificar/texto_vs_cara_final.py <PROY> adN`** (07-10; v2: sólo caras del que HABLA según el modo del tramo de `bordes_broll.tramos`, cuello 10 px / cara 30 px, descarta rembg > 85 %×60 %; v3: CUELLO desde la cara YuNet (franja 0,7×ancho; la caja YuNet se recorta a 0,85×alto porque baja ~0,2 de más del mentón; `--cuello-alto` 0,0, margen 5 px), rembg sólo para la CABEZA (corta a 0,75×alto de cara; tope del pelo por ancho de fila), renglones contiguos (≤40 px, ±60 px en x) = una capa, full sin sub leído no marca contra la caja ASS estimada, + control de SPLIT: «SPLIT: cara del que habla cortada/ausente» (YuNet: cara entera arriba de la costura en ≥50 % de las muestras). «SPLIT DOBLE» existe pero APAGADO (`--doble`, experimental: no separa el doble real de MADRE ad5 del b-roll limpio de SUSC ad3 18-21 s); otros flags `--pelo-yunet/--sin-split/--verbose-split`; `--hoja <png>`, `--edit <dir>`; `.venv-voz`; también
  `<entregable.mp4> [--base av_nosubs.mp4] [--ass master.ass] [--paso 0.2] [--desde] [--hasta]`; ~1,5-3 min por 60 s). Cada
  0,2 s del ENTREGABLE: RapidOCR a 540×960 + YuNet (`modelos/face_detection_yunet_2023mar.onnx`, 232 KB, de opencv_zoo
  `face_detection_yunet_2023mar.onnx`; si falta, bajarlo de github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/)
  + cabeza/cuello con rembg. ROJO «TEXTO SOBRE CARA» (caja de texto a <30 px de cabeza+cuello grande, >8 % del ancho; no
  distingue quién habla: un b-roll con persona grande también marca, leer las cajas) y «TEXTO SOBRE TEXTO» (dos capas a <20 px
  o solapadas; con `master.ass` el subtítulo sale del ASS, porque el OCR FUNDE rótulo+subtítulo en una línea ilegible
  «LINDIA30.J0»; con `--base` se descarta el texto que ya está en la imagen). ≥2 muestras seguidas. Sin declaraciones, exit 1.
  `texto_pantalla.py` lee ahora `master.ass` (`subs_reales`) y `--tapar-cabeza` ya no saltea el choque con el subtítulo. Y **`scripts/verificar/verdes_tras_build.py <T> adN`** al final del paso `build` de `editar.py`: si la
  pieza tenía pantallas verdes compuestas aparte, FRENA con la receta para re-aplicarlas.
- 🔎 **`scripts/verificar/hoja_broll.py FOUNDER/<PROY> adN [adN…] [--out DIR]`** (07-10, Leandro «auditoría manual: descripción
  del sistema + vista visual manual») — hoja PNG con el cuadro del ENTREGABLE en el medio de cada tramo de b-roll (lee
  `compose.json` inserts + `split.json` planos) rotulado con tiempo, modo, la FRASE dicha (`timeline.json`) y el clip.
  Default `Downloads/HOJA-BROLL-<proy>-<adN>.png`. Se mira antes de reportar (regla `reglas/BROLL.md`). Desde 07-10 `usos()`
  también lee `edit/_broll_extra.json` (`tramos`: cutaway/fondo/esquina; sin duplicar tramos ya leídos).
- 🔎 **`scripts/verificar/auditoria_broll.py FOUNDER/<PROY> [FOUNDER/<PROY2>] --out analisis/auditoria-broll/R4`** (07-10, set para
  que Leandro marque en una página si cada b-roll PEGA con la voz; local, sin GPU ni Claude) — importa `hoja_broll.usos` y escribe
  `<out>.json` (por elección: id, tramo, modo, clip del banco, frase tapada, oración, `sistema` = descripción/estilo/persona del
  `_INDICE_GEMINI.json` + `_INDICE_LOCAL.json` o «SIN DESCRIPCIÓN», `corregido_0710`, `estado` vigente/reemplazado) + `<out>_frames/*.jpg`
  (360 px, cuadro del entregable en `FINAL CLAUDE`). Re-correrlo toma la descripción vigente (el índice se completa con Gemma).
- ⏱ **`scripts/estado/tiempos_founder.py FOUNDER/<PROY> [--marca "<paso>" [--fin] [--hora "DD-MM HH:MM"] [--nota …]]`** (06-10,
  Leandro «registrá los tiempos que te lleva cada paso») — pasos del proyecto por REGISTRO explícito (`<proy>/_tiempos.jsonl`;
  «espera…» no suma al trabajo) + piezas medidas solas por los archivos de las herramientas (job → av_nosubs_ORIGINAL →
  compuesto_sin_texto → final → FINAL CLAUDE) → `<proy>/_TIEMPOS.md`. ⛔ No medir por fecha de un archivo editado a mano.
- 🟢 **`scripts/estado/rojos_por_gate.py [--desde F] [--hasta F] [--tanda X]… [--control C] [--top N] [--json] [--incluir-pruebas]`**
  (02-11, F0 «controles bien de entrada», 0 tokens, ~1 s) — **cuántos ROJOS dio cada CONTROL**: rojos (episodios: corridas
  seguidas en rojo hasta un OK) · vueltas · piezas · tandas, y cómo terminó cada uno: arreglado (frenó y después dio OK) ·
  entrega (`rojos_entrega.json`) · declarado · abierto; los AVISOS aparte. Fuentes: el REGISTRO `analisis/_gates/rojos.jsonl`
  (lo escribe `cierre_pieza.py` desde el 02-11, también corridas directas) y, antes, el RETRO (`_logs/cierre_pieza.log`,
  `etapa_pieza.log`, logs de pasos qa_* con rc, `_gates.jsonl`) de `Downloads/*` y `Downloads/FOUNDER/*` (afuera `-CRUDOS`,
  `_old`, `_backup*`, `_SOMBRA*`, `_prueba*`, «_*», BENCH/MAQUETA). Dice cuán confiable es (corridas sin fecha antes del
  24-10, piezas editadas sin cierre escrito, rojos sólo declarados). Para medir una fase: `--desde <día del cambio>` vs `--hasta`.
- ⛔ **`scripts/estado/estado_reno.py <TANDA> [pieza] [--json]`** (04-10) — **«¿estado de ediciones?» en un comando,
  leído del DISCO** (la cola miente; R68 costó ~47 M tokens leerlo a mano). Por pieza: fase (sin material ·
  editando · entregada · con rojos aceptados · CON ROJO), entregable en `FINAL CLAUDE/` con fecha y duración
  (ffprobe sólo de los finales), último bloque de `cierre_pieza.log` re-evaluado (un rojo cuyo log de control ya
  da verde → OK; uno declarado HOY con la regla de `cierre_pieza.buscar_declarado` → aceptado), declaraciones
  `_cierre_*`/`_aceptado`/`music_pedido`/`sin_voz`/`_cartel*`, VO faltante en piezas `storyboard.json`,
  `<pieza>/_INFORME.json` del agente `editor` y el próximo comando; última línea = banco publicado
  (`_publicar_banco.json` contra «BANCO CLIPS MENTRA LABS»). ≤25 líneas, <1 s. No corre gates.
- ⛔ **`scripts/estado/cola_actualizar.py <TANDA> [--seco]`** (04-10) — **la fila de cada pieza en
  `_SIGUIENTE-SESION.md` reescrita desde el disco** (R68: ~20 M tokens escribiendo cola + `_HISTORIAL.md` a mano).
  Fila de pieza = la TAREA nombra `cN`/`adN` en sus 3 primeras palabras. Entregada → `| # | tarea corta | ✅ fecha
  entregable dur · cierre (aceptados) · coherencia/⏱/pendiente de `_INFORME.json` (auto) |`; no entregada → tarea
  entera + `⏳ fase · falta · próximo (auto)`. Lo reemplazado a mano va al FINAL de `_HISTORIAL.md` con fecha; avisa
  si la cola pasa 8.000 car. Idempotente. `--seco` = diff (líneas viejas a 140 car.).
- ⛔ **`scripts/verificar/coherencia.py <TANDA> <pieza> [--video X] [--json]`** (04-10) — **LECTURA DE COHERENCIA
  local** (antes la hacía Claude): Whisper medium (`transcribir.transcribir`, caché en %TEMP%/edicionclaude_coherencia)
  del entregable (o `--video`, acepta audio) contra el guión `.md` (orden de los takes; VO = todos los bloques) o el
  `GUION n` del doc madre, el que mejor coincide. Marca: falta la ÚLTIMA oración / el audio se corta · oración que no
  termina · palabra cortada o inexistente (parecido ortográfico + fonético rioplatense) · faltan/sobran > 2 · RELLENO
  audible. Toda duda se RE-TRANSCRIBE AISLADA antes de marcarse. rc 0 «coherencia OK n/n» · 1 «⚠ …» (≤10) · 2 sin voz.
  Whisper por `transcribir.cargar_modelo()` = TURNO del sistema (07-10: espera, ya no cae a CPU por candado tomado);
  cuDNN que falla → reintenta en CPU conservando el turno. ~40 s por pieza (R68: 7/7 bien).
- ⛔ **`scripts/estado/pieza_info.py <TANDA> <pieza> [config|timeline|texto|media|todo]`** (04-10) — **una pieza en
  ≤60 líneas sin abrir JSON a mano** (R68: 32 M tokens de agentes `editor` en `python -c`/sed/ffprobe sobre
  `_edicion.json`, `job.json`, `storyboard.json`, `compose.json`, timelines y transcripts). `config` = config RESUELTA
  como `editar.Cfg.get` (pieza > música de su referencia > `_default`, con `[default]`/`[ref]` marcado) + resumen de
  job/storyboard/split/compose/slideshow + entregable; `timeline` = t_in–t_out · clip · dur · zoom/foco (VO, a-roll,
  slideshow) + capas encima (split, inserts, pips, carteles, textos); `texto` = lo que se DICE por beat/toma + texto
  del `.ass`; `media` = ffprobe de VO, música, intermedios, entregable y clips 8 s/4 s/otros. Sólo lee, <1 s.
- ⭐ **`scripts/sistema/digerir_imprevistos.py [--dias 14] [--podar [--aplicar]]`** (19-10) — lo ANOTADO → qué
  arreglar primero: agrupa IMPREVISTOS + ERRORES-EDICION («qué falta») + UPGRADES-PENDIENTES por tema, puntaje = veces
  recientes + 3 × vistas por Leandro → `Downloads/PENDIENTES-SISTEMA.md`. `--podar --aplicar` pasa al ARCHIVO las filas
  «ARREGLADO/ya es default/gate» con ≥ 7 días (copia previa en `_backup-motor/`, frena si otra sesión escribió). 0,3 s.
- **`scripts/sistema/agente_transcript.py <id|ruta.jsonl> [--desde HH:MM] [--ultimas N] [--ancho 200] [--ramas]`**
  (28-10, COORDINADOR noche H67) — qué hizo un agente sin abrir su transcript: línea de tiempo USE/RES/TXT/USR en hora
  LOCAL (el id se resuelve solo bajo `~/.claude/projects/*/*/subagents/`, alcanza el prefijo). `--ramas` separa por
  parentUuid: dos ramas vivas = DOS instancias del mismo agente (SendMessage a un agente de Workflow, 3 veces el 28-10
  → IMPREVISTOS). Sólo lee, <1 s.
- **`scripts/sistema/fusionar_copias.py --base <foto> --destino <candidata> <copia1> [<copia2> …] [--sub scripts/flow]
  [--probar] [--excluir PAT]`** (28-10, COORDINADOR ESTRATEGIA) — junta arreglos hechos EN PARALELO, cada uno en su copia
  de la misma foto (Cola Flow `v2q-G1..G3`), en 3 vías contra la foto (`git merge-file`), cada copia sobre lo que dejó
  la anterior; sin `__pycache__`/`_suites*`. Conflicto → no toca el destino y deja `<archivo>.conflicto-<copia>`, sale 1.
  `--probar` fusiona en una copia temporal (ve también los choques ENTRE copias) sin escribir. Prueba en el scratchpad.
- ⛔ **`scripts/sistema/recetas.py [--escribir]`** (04-10) — genera **`scripts/_RECETAS.md`** (≤40 k car.): por cada
  script de edición (los que corren `editar.py`/`cierre_pieza.py` + los de TOOLING en carpetas de edición + lista
  fija) uso (docstring) · flags (su `--help` real, o `sys.argv`) · filas de IMPREVISTOS que lo nombran · intérprete
  (`.venv-voz` si una guía lo invoca así o a Python312 le falta un módulo). **Antes de leer el CÓDIGO de un script
  para saber sus flags: `grep -A5 '### <script>.py' scripts/_RECETAS.md`** (R68: 26 M tokens leyendo código).
  Regenerar al agregar/cambiar flags de un script (~20 s; achica recetas en escalones hasta entrar en el tope).
- **`scripts/sistema/receta.py <script|palabra> [--max 60]`** (18-11, HERRAMIENTA C) — imprime SÓLO la sección de
  `_RECETAS.md` de un script (o las que nombran una palabra), tope 60 renglones con aviso; nunca el archivo entero. Lo usa
  el agente `editor`. Test: `scripts/verificar/test_ficha_sola.py`.
- **`scripts/verificar/test_cortes.py`** (2026-09-23) — batería del CORTE: 10 casos sintéticos
  por el `build.py` real (limpio · caída larga · «Corte.» · «Corten.» · relleno repetido ·
  alucinación · pausa interna · chasquido · hueco de 40 ms · leak al inicio) + 5 cortes mal hechos
  a propósito contra `qa_cortes` + `--reales` (nivel EN el corte y ancla colada en todo timeline en
  disco). **Corre solo**: `editar.py` la ejecuta antes del 1er build si `build.py`/`qa_cortes.py`
  cambiaron (sello `.test_cortes_ok`; `--sin-test-cortes` la saltea). En su 1ª corrida encontró el
  bug de `ataque_ancla` (tomaba la caída de la palabra como ataque del ancla → cola cero).
  Desde el 27-09 suma los casos 13-14 (LA COSTURA: cola de «aparte» recortada al hueco con aire;
  cabeza justa ≤45 ms antes de un ataque suave sin morderlo).
- **`scripts/verificar/aire_bloques.py <TANDA> <pieza> [--segs]`** (REESCRITO 2026-09-27) — el gate
  de LA COSTURA: costura por costura sobre `spine.wav` (confirma contra el entregable/av_nosubs por
  correlación), clase aparte/seguido desde el guión (`seccion` del job), objetivo 185/80 ms ±30,
  cabeza justa ≥80 %, mordidas, ruido colgando, y «sin material» (lee `costura` del timeline).
  Corre dentro de `editar.py … qa_build`. `--segs` = la medición vieja (promedio, sólo informativa).
  Complementos: `parchar_job.py … --secciones <guion.md>` · `--costura <clip> aparte|seguido`.
  **`--vo`** (2026-09-27, R67-c1) — VO sobre b-roll (`build_av.py`): pausa por pausa de la voz
  (`edit/voice_trimmed.wav`), fin audible → ataque sobre la señal, clase por el guión (`## N ·`,
  `[SECCIÓN]`; lo lee del `guion` del timeline), objetivo 185/80 ±30; confirma contra el entregable
  por correlación; cada fila trae el hueco NATURAL (sobre la VO cruda). Rojo (sale 1) = LARGO o
  PEGADO; «CORTO natural» (la VO ya venía más corta) se reporta y no es rojo. `build_av` importa de
  acá `guion_vo`/`clasificar_vo`/`medir_pausa`/`pausas_vo`: motor y gate miden igual.
- **`~/.claude/skills/ugc-broll-ad/build_av.py <storyboard.json>`** (REFORMADO 2026-09-27) — VO sobre
  b-roll. Huecos POR CLASE por default (aparte 0,185 / seguido 0,080, sobre la señal, clase del
  `guion` del storyboard; los cortos naturales no se alargan) + re-medición sobre lo que suena con
  corrección (≤3 vueltas) · voz con ganancia LINEAL + limitador (el loudnorm dinámico acortaba los
  huecos) · FRENA (sale 3) si un tramo congelaría o pasa `max_plano` (3 s) · `freezedetect` final
  (sale 4) · junta «5» + «.000» de Whisper · `"huecos": "legacy"` = el EDGE 0,12 de antes.
  Test: `test_cortes.py --solo-vo` (capa 4). Ejemplo: `Downloads/R67/c1/storyboard.json`.
- **`scripts/verificar/lista_carteles.py <edit/> [--max 150] [--modos t1,t2] [--out log]`** (2026-10-02): lista t0·t1·texto·y de centro·capa de TODO el texto quemado (`master.ass` + `presets_detras.ass`) y el salto vertical entre carteles consecutivos; rojo si > 150 px dentro de un mismo modo (regla «una sola zona de lectura por tramo»).
- **`scripts/comun/gemini.py`** (2026-10-02) — módulo común para Gemini: `preguntar(partes, esquema, modelos, timeout)` con video (subido una vez por clave), imágenes y texto → JSON (`response_schema`; si el servidor lo rechaza, repite en JSON mode); rota MODELO × CLAVE y clasifica cuota diaria / clave inválida / modelo 404 / sobrecarga; devuelve `json`, `modelo`, `clave` (índice), `seg`, `crudo`. No imprime claves.
- **`scripts/verificar/analizar_referencia.py <video> --out <json> [--transcript <json>] [--cache <dir>] [--modelo M] [--rehacer]`** (2026-10-02, PILOTO) — analiza UNA referencia sin Claude: scene score (racimos ≥3 en 0,6 s = clip animado) + UNA llamada a Gemini con respuesta estructurada en el esquema de la verdad (`analisis/verdad-referencias/README.md`) + post-proceso (límites al corte ≤0,35 s, `medio` por movimiento, `estructura` calculada de los planos). Cache de la respuesta cruda por video+hash del prompt. Se puntúa con `sistema_vs_auditoria.py --carpetas`. Piloto: `analisis/verdad-referencias/_piloto-gemini/` (`v0/` = primera corrida).
- **`scripts/componer/extender_caja_cabeza.py <edit/> <t0> <t1> [--y1 1460]`** (2026-10-02): baja el borde de abajo de la caja cabeza+cuello de `_cabeza_cuello.json` en un tramo (demostración con acción abajo) para que `ugc_dinamico` ponga el texto ARRIBA; respaldo `_cabeza_cuello_medida.json`; ver IMPREVISTOS «FOUNDER con demostración».
- **`scripts/verificar/caja_sobre_aroll.py <video> --ref t1,t2,… [--hasta 68] [--fps 5]`** (2026-10-01,
  R68-c1) — ¿SPLIT, INSERT o PANTALLA COMPLETA sobre un a-roll de cámara fija? Compara cada cuadro
  contra los segundos `--ref` (el que habla, limpio) y lista por tramo la CAJA que cambia (% del ancho
  y del alto): todo el ancho abajo = split · con márgenes = insert · caja que crece = apertura ·
  `TODO-distinto` = otro plano entero. Texto, sin modelo ni frames.
- **`scripts/verificar/frase_por_plano.py <TANDA> <ref> [--hasta s] [--guion]`** (2026-10-01) — qué DICE la
  referencia en cada plano: cruza `_preflight/<ref>.planos.txt` con `edit/transcripts/<ref>.json`. Es la base
  del mapa frase→clip de una réplica (el guión del cliente no es el de la referencia). `--guion` imprime la
  transcripción entera.
- **`scripts/verificar/estructura_referencia.py <TANDA> <ref> [--pieza adN]`** (2026-10-03) — la ESTRUCTURA DE
  EDICIÓN de la referencia y su MAPA a NUESTRO guión (todos los eventos: plano con formato full/split+costura/
  insert+caja/pip, IMAGEN/VIDEO/animada, apertura · carteles literales · texto de insert · transiciones · endcard →
  «palabra» de nuestra oración, mismo orden; `por contenido`/`por frase`/`≈ posición`; `ADAPTAR:` competidor,
  noche/calle o sin frase y fuera de lugar; `✗` = `PLANO FUERA` declarado, cruzado por tiempo con el preflight).
  Fuente: verdad v2 > `_analisis/<ref>.json`. Mapeo sin modelo: DTW monótono de oraciones (palabras de contenido
  + posición, `LAMBDA_POS` 0,5). Lo usa `ficha_pieza.py` (sección «ESTRUCTURA DE LA REFERENCIA», ≤45 líneas, y
  `<pieza>/_MAPA-REFERENCIA.md` con el mapa entero) y expone `faltan_planos(T, pieza)` (→ `-PROVISORIO`).
- **`scripts/verificar/edicion_vs_referencia.py <entregable.mp4> <TANDA> <ref> [--pieza adN] [--json f] [--debug]`**
  (2026-10-03) — GATE: ¿la edición del entregable es la de SU referencia? Mide en el video (ffmpeg + numpy +
  RapidOCR en CPU; se re-lanza con `.venv-voz`): cortes y tipo (`limites_plano`, sin TransNet), LUCES, tramos
  persona sola / a-roll+capa / b-roll (histograma HSV contra las tomas de `job.json`, bandas 22-55 % y
  63-71+80-95 %), largo de b-roll, primer plano, carteles (OCR, filtra etiqueta del frasco y basura) y el del hook
  contra el TEXTO HOOK, altura y MAYÚSCULAS del sub, textos del endcard. La estructura se compara por CONTENIDO
  (mapa del guión), no por % del video. ⛔ TRAMO (03-10): si la ref termina en una toma larga sin cortes (jj1:
  66,2-333 s) o hay `<pieza>/edit/tramo_ref.json` {"t0","t1"}, todo se mide SÓLO en el tramo replicado con mapa
  lineal y el factor del descanso visual; imprime «tramo ref 0-66,2 s ↔ pieza 0-68,4 s». OK/AVISO/ROJO/DECLARADA (`<pieza>/edit/diferencias_declaradas.json`
  `{"clave": "motivo"}`); sale 1 si hay rojo. ~1-2 min por pieza. Validación 03-10: R68-ad1 del 01-10 → ROJO
  (11 luces contra 0, persona sola 59 % contra 85 %, 45 % fuera de estructura, b-roll 1,8 s contra 3,9 s, sub
  y 0,72 contra 0,59) · R68-ad2 → VERDE. Va en `--solo cierre` de las réplicas (parche `analisis/_PARCHE-editar-py-replica.md`).
- **`scripts/verificar/guion_vs_cliente.py <TANDA> [--pdf <md>]`** (2026-10-01) — ¿el guión de trabajo y el PDF
  dicen lo que escribió el cliente? Cada ORACIÓN se busca en `_referencias/*.docx.md`; lo cambiado a propósito
  va con `CAMBIO DECLARADO: «…»` en la sección de la pieza. Corre dentro de `qa_reno.py` (control 4.ter) cuando
  la tanda declara `TEXTO DEL CLIENTE:`. R68 y R69: verbatim (1 cambio declarado).
- **`scripts/comun/voz_pedacitos.py <video|audio> [--t0 --t1] [--solo-energia] [--guion f.md]`** (08-10, voz escondida) — la voz
  partida en PEDACITOS por energía (50 ms, umbral = p90 − 22 dB y piso+10, une huecos < 0,15 s, pedacito ≥ 0,25 s) y cada uno
  transcripto AISLADO (medium, `condition_on_previous_text=False`, caché en %TEMP%). API: `pedacitos`, `transcribir_pedacitos`,
  `marcar_ruido` (ruido/alucinación = lista de `coherencia.ALUCINA` + no_speech/logprob/compression + «no coincide con el
  guión» < 50 % de palabras en el guión; aviso, nunca rojo), `cadenas_de_intentos` (pedacito que repite el arranque del
  siguiente → `sacar` = fin del anterior + 0,03 … ataque del último − 0,06), `transcribir_crudo`, `reintentos_en_rango`.
  Reusa el Whisper del proceso (`transcribir._MODEL`) o `cargar_whisper` (turno del sistema).
- **`scripts/comun/voz_intentos.py <clip|audio> [--guion f.md] [--t0 --t1]`** (08-10, v2 «¿es preciso y sin fallas?») — NÚCLEO del
  detector de intentos repetidos; `detectar(segs, guion)` → intentos con `sacar` [a0,a1], `via`, `sim`. Mira SIEMPRE toda la voz
  (no sólo sospechas) con 5 vías: **cadena** (un pedacito repite el arranque del siguiente, también entre el final de una toma y el
  principio de la siguiente; H2: 1-2 palabras = prefijo difuso) · **texto** (n-grama repetido dentro del pedacito) · **partido** (H1,
  intento PEGADO: cada valle de energía de 10 ms de un pedacito ≥ 0,8 s se prueba como corte; manda el corte cuyo audio se
  parece más) · **conteo** (4-grama que está más veces en el audio que en el guión; sólo con guión) · **rescate acústico**
  (`sim_arranque`: DTW sobre MFCC entre un pedacito que Whisper descartó —sin palabras/alucinó— y el arranque del siguiente).
  Todo vínculo por TEXTO exige además audio parecido (sim ≤ 0,34): frases en paralelo del guión y homófonos («Sí.» / «Si tu
  mamá», «A la semana uno / dos») no son intentos. Veto del guión (`en_guion`, `repetido_en_guion`): lo que el guión ESCRIBE dos
  veces no cuenta. Umbrales calibrados (constantes arriba del archivo): `SIM_MAX` 0,30 (intentos reales 0,15-0,31; 78 pares de voz real
  que NO se repiten ≥ 0,335) · `PROF_PAUSA` 25 dB (pausa de sala 27-60 dB; cierre de consonante 10-16) · `MIN_PED` 0,17 s. Sin guión: el
  n-grama del vía texto exige ≥ 3 palabras y no hay conteo. LÍMITES NOMBRADOS (la batería los lleva como CONOCIDOS): intento de 1 palabra
  ≤ 0,17 s o PEGADO sin ninguna pausa; resto/cola de un intento recortado (el control los CUENTA en una línea «LÍMITE»); repetición a propósito del guión que Whisper escribe distinto.
- **`scripts/verificar/voz_escondida.py <PROYECTO> <adN> [--video X] [--timeline T] [--guion G.md --n N] [--visto T0-T1|todo "motivo"]`**
  (08-10, v2) — CONTROL FINAL sobre el ENTREGABLE (con o sin `timeline.json`; no depende de los clips): `voz_intentos.detectar` → rc 1
  con los intentos (s del entregable; con timeline también toma + s del CLIP + `quitar_tramo.py … --reemplazar` listo). **Nunca rc 2
  mudo**: sin audio medible/entregable inexistente/Whisper caído = rc 1 «NO VERIFICADO: motivo» (el coordinador oye y marca
  `--visto todo "motivo"`, firma = energía del entregable); pieza con `"sin_voz": true` en `_edicion.json` = rc 0 con la línea visible
  «OK — voz_escondida: no aplica — pieza sin voz». Corre en CUALQUIER pieza (founder, a-roll Veo, VO, rehooks): 0 falsas alarmas en 29
  entregables no founder con voz. Tiempo medido: 3-35 s por pieza (mediana ~10 s; Whisper medium sobre ~25-40 pedacitos + carga 12 s;
  repetido = 0,3 s por la caché en %TEMP%). Enganchado en `cierre_pieza.py` (`nuevos`, NO declarable). Batería: `scripts/verificar/test_voz_escondida.py`.
  (09-10) **Pieza PEGADA** (carpeta `<ad>/_pegado/`, hook + cuerpo ya editado): el guión = hook + guión del cuerpo (`info_pegado()`/`texto_guion()`;
  `_edicion.json` `"cuerpo"` + `"cuerpo_guion": {"md","n","sin":["HOOK"]}`, o `CUERPOS_CONOCIDOS` para `CUERPO-CTA-ALEJO-split`); la nota dice «guión sí (hook + cuerpo pegado)»;
  cuerpo sin guión → aviso con su ruta. Con `--guion` explícito no se suma nada. Fallback: cualquier error → guión del hook sólo (como antes).
- **`scripts/verificar/test_voz_escondida.py [--rapido] [--solo prefijo] [--sin-real|--sin-sintetico|--sin-neg|--sin-nofounder] [--barrido|--barrido-founder]`**
  (08-10) — BATERÍA permanente (estilo `test_cortes.py`, rc 0 sólo si todo pasa; CONOCIDOS = límites declarados): intentos sintéticos con
  ritmo/tono variados sobre tomas reales (1/2/4 palabras/frase entera/mitad de palabra × pausa 0-1 s, dos seguidos, al inicio, al final y en
  la costura, 7 voces/fuentes), negativos (ruidos, repetición a propósito del guión, voz baja, música alta), 6 positivos reales,
  negativos reales founder y no founder, y 4 contratos (nunca se salta en silencio). `--barrido`/`--barrido-founder` miden todos los
  entregables de FINAL CLAUDE. Los wav van a `scripts/verificar/_bateria_voz/` (nombre = hash del contenido).
- **`tomas_founder.py` (08-10)**: `--transcribir` ahora transcribe POR PEDACITOS (default; `--modo-largo` = pase largo de antes,
  y si el módulo falla vuelve solo al largo); el ruido va a `"ruido"` del transcript; los intentos fallidos (pedacitos que
  repiten el arranque del siguiente) se marcan «NO VAN» en el texto antes de elegir (va el último completo) y se imprime
  `⚠ INTENTO REPETIDO dentro de la toma: sacar a-b s del crudo`; `_tomas.json` suma `"sacar"` (s del CLIP) por tramo.
  `--transcripts-dir DIR` lee/escribe transcripts en otra carpeta (probar sin pisar); `--plan` ya no regenera el `.md`.
- **`intentos_repetidos.py` (08-10)**: caso D «intento repetido (pedacitos de voz)» = HALLAZGO rc 1 con el `removed` (antes C era
  sólo aviso); B/C usan el mismo Whisper medium del proceso; el guión de la pieza filtra el ruido.
- **`scripts/verificar/intentos_repetidos.py <PROYECTO> [adN …] [--sin-whisper]`** (2026-10-01, C1) — grabación
  real: frase REPETIDA dentro de una toma. Busca el repetido escrito (≥3 palabras, la 2ª tras una pausa ≥0,6 s) y la
  voz que Whisper no escribió (energía sin palabras; la transcribe aislada con Whisper small CPU), y propone el
  `"removed"` / `"start"` del take que deja el ÚLTIMO intento. Lo que el job ya saca no cuenta: sirve de gate
  (sale 1 con hallazgos abiertos) y corre en `editar.py … qa_build` cuando la pieza tiene `_tomas.json`. ~10 s por proyecto.
- **`scripts/verificar/planos_vs_prompts.py <TANDA> [--hasta 70]`** (2026-10-01) — ¿cada plano de la referencia
  que pide material tiene prompt? A-roll: los `mudo` y los que traen algo encima, cruzados por TIEMPO con el
  «a-b s» de la `nota` de cada b-roll; VO: cada plano contra el «ref a-b s» de los `### ▸ Clip`. Lo excluido
  a propósito: `PLANO FUERA: <ref> plano N — motivo` en la sección de la pieza. En `qa_reno` (4.quater):
  avisa hasta R69, corta desde R70.
- **`editar.py` — VO SOBRE B-ROLL y SPLIT en la ruta** (2026-10-01): con `<pieza>/storyboard.json` el mismo
  `python editar.py <T> <p>` saltea los pasos de tanda, crea el job mínimo, transcribe la VO si falta, corre
  `build_av.py`, `aire_bloques --vo`, subs (+ `"sub_zonas": [[desde, hasta, y]]`), `"rotulos"` + cartel, fx y
  cierre. Con `edit/split.json`, el paso `build` encadena `split_aroll.py --job`. Claves nuevas de
  `_edicion.json`: `sub_zonas` · `rotulos` · `silueta_fuerza` (VO).
- **`~/.claude/skills/ugc-broll-ad/build_av.py`** — desde 2026-10-01, por beat: `clip` IMAGEN (push-in lento por
  default) · `"zoom": [z0, z1]` + `"foco": [fx, fy]` · `"max_plano"` por beat · `"bn"`; `root` opcional;
  `music` relativo a la pieza o a `MUSIC/` y extendida sola si es más corta que la voz. Respaldo previo en
  `_backup-motor/2026-10-01/`.
- **`scripts/guion/ficha_pieza.py`** — desde 2026-10-01 suma: b-roll de `broll_files` con su `nota` · ruta del
  `_raw/cN-planos.md` · planos y transcripción de la referencia · **«Material en disco»** (archivos de `adN/` y
  `adN/b-roll/` contados contra el spec: «FALTAN N»; carpeta suelta `Downloads/adN`; `edit/` viejo) · «Comandos»
  de VO sobre b-roll (`build_av`) cuando la pieza lo es, y la línea de `split_aroll.py` en a-roll.
  **Desde 2026-10-04: `--decisiones-auto`** pre-llena «DECISIONES DEL COORDINADOR» con un bloque `<!-- AUTO -->`
  MEDIDO (cortes de la ref con su palabra nuestra y el `fx` · largo de cada b-roll de la ref · formato
  full/split/insert · subtítulo por regla · plan vs material vía `armar_storyboard` · música · cartel verbatim) y una
  línea «CRITERIO (Opus): …»; el texto del coordinador se conserva y el AUTO se regenera. `--out X` escribe ahí
  (y el mapa al lado) sin tocar `_FICHA.md`.
- **`scripts/guion/armar_storyboard.py <T> <p> [--seco] [--out X] [--forzar]`** (2026-10-04) — el `storyboard.json`
  de una pieza VO derivado en local: VO de la pieza, `guion`, `music`, un beat por clip de `_raw/c<n>-planos.md`
  (archivo por nombre de Flow, asignación óptima), `t` = frase del clip en la transcripción de la VO − 0,10 s (sin
  morder la palabra anterior); ráfagas reparten por «≈X s»/ref; avisa > 3 s / ⛔ > 4 s «agregar clip del banco»,
  endcard largo, `FALTA-BANCO-NN`. `--seco` = diff contra el existente. R68: ad4 10/10 clips en orden, 8/10 a ±0,3 s.
- **`prellenar_edicion.py` 05-10:** pieza SIN VOZ («(sin voz» + sin `[ETIQUETA]`) → patrón `sin_voz`/`_cierre_*`/`cartel_auto:false` de R70 ad1; música por `REFERENCIA: Gn` (`-sin-aroll.wav` si existe, si no `_musica.json` `referencias[Gn].archivo`); sin `_edicion.json` lo crea con `_default`.
- **`prellenar_edicion.es_sin_voz` 12-11 (H74 ad2):** también es SIN VOZ el título con «MUDO» (FACELESS · TEXT-STACK MUDO) cuyos bloques `[ETIQUETA]` son SÓLO carteles «…» (texto quemado, nadie habla) → `sin_voz`/`_formato`/`cartel_auto:false`, sin estilo ni karaoke. Una sola regla (la usa también `ficha_pieza.py`). Test `scripts/verificar/test_prellenar_sin_voz.py` (regresión sobre todos los guiones en disco: sólo cambia H74 ad2).
- **`ficha_pieza.py` 05-10:** pieza sin voz → «## Comandos» con la ruta del slideshow (plantilla, orden por sello de fecha, endcard `velocidad`, medir cabeza, `--solo cierre`).
- **`cola_actualizar.py` 05-10:** AGREGA una fila de una línea por pieza entregada sin fila (debajo de la última `<k>-adN`); `--cola <archivo>` (con `--seco`) para probar.
- **`scripts/guion/prellenar_edicion.py <T> [--seco] [--comparar] [--piezas …] [--sin-musica]`** (2026-10-04) —
  agrega a `_edicion.json` sólo lo que falta: `n`, `guion`, `music` (ref o `elegir_musica.py`), `estilo`/
  `karaoke`/`karaoke_caja` por regla y alternancia, `cartel` = TEXTO HOOK verbatim + `cartel_auto` (no si hay
  `cartel_opts` o `compose.json`); avisa lo escrito que contradice la regla. `--comparar` = pieza vacía vs real.
- **`scripts/guion/repartir_bloques.py <guión.md> <pieza> --clip 11 [--aplicar]`** (07-10) — re-parte UNA pieza ya
  escrita a otro largo de clip con relleno (8, 11…): oraciones enteras, corta sólo en punto, respeta `VO:`/`A:` del
  dualcast, reparto óptimo (menos bloques, menos relleno), etiquetas = beats del bloque numerados. Rango:
  `fonemas.rango_clip(s)` (8 s = 112-119/125; otro largo escala). Después: spec `clip_s`, `mapa`, `para` del b-roll,
  `rellenos.py --aplicar --rehacer --piezas N`.
- **`scripts/verificar/planos_a_cuadros.py <Downloads/RNN> [tN …]`** (07-10) — UN cuadro por plano de cada referencia
  (`_analisis/_planos/<ref>_pNN.jpg`, NN desde 1 = el número de `planos_vs_prompts`) + `<ref>_PLANOS.json` (tiempos, quién,
  composición, persona Gemma, lo que DICE la voz en ese tramo, `dudoso_resuelto`). Para que un agente describa el contenido
  sin Gemini, UNA vez por tanda (brief: `guiones/R74/_raw/_BRIEF-AGENTES-PLANOS.md`).
- **`scripts/verificar/dudosos_a_cuadros.py <Downloads/RNN> …`** (07-10) — DUDOSOS del análisis de referencias sin
  Gemini: un cuadro por dudoso (carteles `overlays[].dudoso`, foto/video A+B, mirada) + `_analisis/_dudosos/_MANIFIESTO.json`
  con la pregunta; un agente Sonnet responde en `_RESPUESTAS.json`. Los números de `_meta.dudosos` son SEGUNDOS.
- **`scripts/verificar/leer_frames.py`** — desde 2026-10-01 rota las claves de `~/.gemini_keys` ante un 429 antes
  de bajar a Gemma, y acepta `--help`. ⭐ 04-10 **`--local`**: mismo contrato (JSON, `--pregunta`, `_leer_frames.json`)
  respondido por Gemma-4-E4B-it en la GPU (`banco_c_gemma_modelo`, int8 5,69 GB, dentro de `gpu_lock`), sin API ni
  tokens; sin checkpoint / sin CUDA / < 6 GB libres → «!! --local: …» y rc 2, NUNCA cae a la API. Medido R68-ad1:
  carga 23-29 s · pregunta puntual 5 s · cuestionario completo 27 s por cuadro. La API se importa sólo sin `--local`.
- **`scripts/verificar/cuadro_intruso.py <video|carpeta> [--luz t1,t2]`** (2026-09-27) — CUADROS
  INTRUSOS: 1-2 cuadros sueltos que no se parecen ni al anterior ni al siguiente (persona que
  desaparece, fondo que entra un cuadro antes). Grilla 3×3 en gris, una pasada, sin mirar frames;
  sale 1 si hay. `--luz` ignora la ventana de la luz rápida (el asset parpadea solo).
  `hook_pip_founder.py` lo corre sobre su `av_nosubs` y corta. Nació de FOUNDER lejo1 4,300 s y
  lejo4 7,033 s, con todos los otros gates en verde (`IMPREVISTOS.md` §1).
- **`scripts/marca_agua/quitar_marca_gemini.py`** (2026-09-23) — saca la estrellita ✦ de
  Gemini/Veo de un clip (o de todos los .mp4 de una carpeta). Port del repo
  `dearabhin/gemini-watermark-remover`: reverse alpha blending con su `bg_96.png` (al lado del
  script), caja Veo default, gain 0.6. Sobre el FUENTE, antes de transcribir. `--reemplazar`
  (original a `_conmarca/`) · `--muestra` (recorte antes/después) · `--gain/--offx/--offy/--scale`.
  Rutas unicode: trabaja con temporales ASCII. RUNBOOK PASO 0.pre.
- **`qa_musica.py`** — detecta música con **voz o marca de agua** (un bed no puede hablar ni cantar:
  compite con el VO). Muestrea inicio/medio/final y usa `no_speech_prob` + coherencia del texto,
  porque **Whisper alucina sobre música instrumental**. `--descartar` los mueve a
  `MUSIC/_DESCARTADOS/`. Correrlo **antes de sumar un track al catálogo**.
- **`scripts/componer/insert_pantalla_completa.py`** — **pone una imagen o un VIDEO a pantalla
  completa** entre dos tiempos, sobre el entregable (2026-09-27, R66-c1/c5/c6). Se usa cuando
  arriba de la cabeza no hay banda libre para el recuadro. Default `cover` (cover-crop, sin placa
  ni borde, para imagen y video); el modo viejo `contain + tarjeta blanca` (`placa`) sólo con
  `--modo placa` explícito, y sólo para imágenes. El cartel del hook sigue arrancando en 0 y no
  tapa a la persona del insert (si coexisten, el cartel cede su `--hasta`).
- **`scripts/componer/insert_recuadro.py`** — **el insert flotante (recuadro) ARRIBA de la cabeza,
  centrado**, sin cruzar los subs ni el cuello (2026-09-27). Se probó midiendo píxeles, porque la
  1ª versión no mostraba el recuadro. Todavía no se usó en ninguna pieza.
- **`scripts/componer/flecha_circulo.py <entrada> <salida> --desde T --dur 2.8 --caja x0,y0,x1,y1 | --caja1000 …`**
  (04-10, R68-ad6/jj6) — FLECHA verde que se dibuja + CÍRCULO rojo DOBLE de marcador alrededor de una caja del
  cuadro (la cóclea de la lámina), animados (flecha 0,35 s → círculo a los 0,45 s → 2.º trazo → sale 0,15 s).
  La caja se MIDE sin mirar cuadros con `leer_frames.py --pregunta` (Gemini responde en 0-1000 → `--caja1000`).
  NO está en `editar.py`: se corre sobre `av_nosubs.mp4` DESPUÉS de `--solo build` y antes de `--desde subs`
  (un `--desde build` lo borra). Verificar: distancia capa↔silueta (IMPREVISTOS §1) + `leer_frames` del entregable.
- **`scripts/presets/presets_inserts.py <edit/> --fase antes_subs|despues_subs`** (2026-09-28) — presets de INSERTS de videomm (cascada_comentarios · captura_temario · pantallas_typewriter · texto_detras_sujeto), pedidos en `job.json` `"presets_inserts"`; parámetros medidos en `presets_inserts.json`, muestra+medición `muestra_inserts.py`; doc `analisis/PRESETS-VIDEOMM-INSERTS.md`. NO integrado en `editar.py`.
- **`texto_pantalla.py`** — **EL cartel de texto en pantalla, como herramienta** (2026-08-14; 05-10 `--fuente <ruta.ttf>` = otra tipografía, default Poppins Bold; 05-10 `--estilo contorno` = letra BLANCA con contorno negro (9 % del fs) y SIN caja — el cartel típico de las referencias, usarlo en réplica en vez de `blanca`; emoji a COLOR en todos los estilos, con `C:/Windows/Fonts/seguiemj.ttf`):
  renderiza la caja redondeada + Poppins Bold de la ficha `TEXTO-EN-PANTALLA.md` en sus tres
  rellenos — **`blanca`** (letra negra, fondo blanco — el default que pidió Leandro) ·
  `invertida` (el badge oscuro con borde blanco del c4) · `tintada` — con `--bajada` chica al
  55 %, wrap automático, y `--video --y --desde --hasta` para pegarlo estático (avisa si sale
  del safe zone y 230-1460). `--fs 140` = title card estándar; ~52 = badge de overlay.
  Nunca más un cartel prompteado ni codeado a mano en el script de una pieza.
- `pdf_auditoria.py` — PDF de una **auditoría de creativos** (hermano de `pdf_reno.py`);
  config en `feedback/_pdf-auditoria-<fecha>.json`. También renderiza el **doc de producción
  R64/R65** (`analisis/_pdf-r64-r65-produccion.json`).
- **`scripts/pdf/pdf_produccion_desde_bloques.py`** (2026-09-24) — reescribe en ese config las
  piezas pedidas **desde el doc de bloques** (prompts de imagen, índice, bloques, notas 🎬 «EN
  EDICIÓN», b-roll a generar); deja intactas REFERENCIA / ENVOLTURA / OJO. Desde 2026-09-26 pinta
  en **rojo** el relleno de cada bloque (`relleno` y `relleno_inicio` del spec) + una leyenda «RELLENO». Los totales del
  `resumen`/`cierre` van a mano. `… <config> <avatar-bloques.md> R65 2,3,5` (sin corchetes: `[1]` tira ValueError) → `pdf_auditoria.py`.
- **`scripts/pdf/bloques_pendientes.py`** (2026-09-24) — `<avatar-bloques.md> <salida.md>`: el
  `Downloads/R6N-bloques-pendientes.md` para el que genera (bloques + 🎬 + b-roll), conservando el
  encabezado que ya tenga. Desde 2026-09-26 también copia ENTEROS los clips mudos y el VO de las
  piezas FACELESS (antes salían vacías). El PDF de producción también los lee.
- **`scripts/drive/bajar_carpeta_drive.py`** (2026-09-26) — `<URL carpeta> --tanda RNN`: lista la
  carpeta pública de Drive por su HTML (la búsqueda de la API omite archivos), baja todo a
  `Downloads/RNN/_referencias/` y convierte cada `.docx` a `.docx.md` sin librerías. Salta lo ya bajado.
- **`scripts/verificar/linea_de_tiempo.py`** (2026-10-02) — `<Downloads/RNN> [--ref jjN]`: de cada `_analisis/<ref>.json` + transcript
  saca `eventos[]` (plano/insert/cartel/forma/transición/apertura/salida/subtítulo-altura/música/endcard), cada uno con la PALABRA
  que suena al entrar y al salir, su frase, `parte` (hook/cuerpo/cta, sin modelo), `t`, `orden` global; agrega la clave `eventos` al
  `.json` y la sección «LINEA DE TIEMPO» al `.md` sin pisar lo demás. Modo prueba: `--json <verdad> --transcript <t> --out <dir>`
  (salida en `analisis/verdad-referencias/_linea-de-tiempo/`). API `construir(ref_json, transcript_json)`. Enganche (cabecera del
  script): una línea tras la fusión en `analizar_referencias.py`; `ficha_pieza.py` lo lee de `_analisis/<ref>.json["eventos"]`.
- **`scripts/comun/ref_cache.py`** (2026-10-05) — caché GLOBAL del análisis de referencias por CONTENIDO (`analisis/_cache-referencias/`,
  SHA-256 + firma visual; reconoce el mismo video con otro nombre o re-exportado, avisa la VARIANTE de hook y no la reusa).
  Lo llaman solos `analizar_referencias.py` · `preflight_referencias.py` · `musica_referencias.py` (`restaurar_tanda` al arrancar,
  `guardar_tanda` al terminar; `--rehacer` lo saltea). CLI: `<Downloads/RNN>` restaura · `--lista` · `--sembrar`. Registro por tanda:
  `_analisis/_reusadas.json`. Detalle `reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia.
- **`scripts/comun/interprete.py`** (2026-10-06) — `asegurar("torch", …)` al inicio de un script: si al Python actual le falta un
  módulo, lo relanza con `.venv-voz` o Python312 (el que lo tenga). Lo usan `leer_frames.py`, `banco_para_doc.py`,
  `pdf_auditoria.py`; sumarlo a todo script nuevo que dependa de un módulo de otro intérprete.
- **`scripts/pdf/config_base.py`** (2026-10-06) — `RNN [--titulo "R72 / R73"] [--out …] [--forzar]`: esqueleto del config del
  PDF de producción (`analisis/_pdf-rnn-produccion.json`) desde el guión de trabajo (`## N ·` + `REFERENCIA:` + Matriz) y
  `_analisis/<ref>.json`: frame del a-roll → `analisis/_img-rnn/<ref>.jpg`, pie «(plano N, a-b s): es nuestro a-roll» (lo lee
  `frames_clave.py`), tablero con bloques/clips contados. No pisa un config existente (agrega piezas) salvo `--forzar`. Después:
  `pdf_produccion_desde_bloques.py` → `frames_clave.py` → `pdf_auditoria.py`. Flujo completo: `scripts/_RECETAS-MANUAL.md`.
- **`scripts/pdf/fabrica.py`** (2026-11-03) — FÁBRICA DE PDFs: vigilante local (arranca con Windows, sin ventana, 0 tokens) que
  arma cada PDF regular apenas se guarda su fuente: prompts de Flow (`*PROMPTS-FLOW*.md`), producción (config + doc de
  bloques → qa_reno → cadena entera → copia a PRODUCCIÓN con respaldo y sin pisar cambios propios), configs `_pdf-*.json`,
  informes `.md` con `<!-- pdf -->`, foco visual (`Downloads/FOCO VISUAL/`) y el foco de cada renovada (`FINAL CLAUDE/<T>/` →
  `FOCO VISUAL/<T>/FOCO-<T>.pdf`, en un hilo de GPU aparte). `--estado` · `--plan` · `--una` · `--archivo <f|carpeta>` ·
  `--instalar`/`--desinstalar`. Arrastrar: `Downloads/ARMAR-PDF.bat`. Detalle: `scripts/_RECETAS-MANUAL.md` § FÁBRICA DE PDFs.
- **`scripts/pdf/md_a_pdf.py`** (2026-11-03) — `<informe.md> [--out x.pdf]`: INFORME en Markdown → PDF de la casa (Edge headless
  + pie «título · n / N» con fitz). Portada = 1.er `#` + bajada; `> **Título.**` = recuadro; `![pie](img)` = figura;
  `<!-- salto -->`. Reemplaza el reportlab escrito a mano para cada informe. No es para prompts de Flow (`prompts_md_a_pdf.py`).
- **`scripts/guion/ficha_pieza.py`** (2026-09-27) — `<TANDA> <pieza> [--stdout]`: escribe `<TANDA>/<pieza>/_FICHA.md`
  (≈2,5k tokens) con TODO lo que el agente `editor` necesita: bloques del guión + texto hook del cliente, spec de la
  pieza (referencia, notas, decisiones `_…`, objeto en mano, rellenos, b-roll), lo que ya usaron las otras piezas
  (alternancias), líneas de la cola que la nombran, reglas con números y comandos. El hilo principal completa
  «DECISIONES DEL COORDINADOR» antes de lanzar. Reemplaza la lectura de cola+historial+reglas (25-45k tokens
  re-leídos en cada paso; auditoría 27-09, `scripts/analisis/costo_agentes.py`).
- **`scripts/analisis/costo_agentes.py`** (2026-09-27) — `<carpeta subagents de la sesión>`: auditoría de costo por
  agente sobre sus transcripciones (pasos, tokens por categoría, docs re-leídos). Agrupa por `message.id` (una
  respuesta se guarda en varias líneas con el mismo usage).
- **`scripts/guion/rellenos.py`** (2026-09-26) — `<guión>.md [--aplicar] [--rehacer]`: en piezas de
  clip de 8 s, relleno en todo audioline de <105 fonemas hasta ~110 (el motor estira la voz hasta
  llenar el clip), con frases neutras de un banco sin repetir en la pieza; en llamada/dualcast mide el
  audioline entero y el relleno lo dice quien cierra. `--aplicar` escribe `relleno` + `"clip_s": 8`.
- **`scripts/verificar/cadencia_clip.py`** (2026-09-26) — `<clip.mp4> [...] [--meta 14.6]`: Whisper
  medium → tramo hablado, fonemas, fon/s y cuántos fonemas llenan el clip a la cadencia meta. Se corre
  con los PRIMEROS clips de un motor nuevo antes de fijar rangos o umbrales de relleno.
- **`scripts/verificar/planos_gemma.py`** (2026-10-01) — `<ref.mp4> [...] [--umbral 0.25] [--out md]`: plano a
  plano por CUADROS (cortes ffmpeg `scene` + un cuadro por plano a Gemma 4 + IMAGEN/VIDEO medido por diferencia
  de cuadros). Último recurso cuando no hay cuota Gemini: Gemma no lee video ni audio, tarda ~70 s/cuadro y da 500 seguido.
- **`scripts/verificar/analizar_referencias.py`** (2026-10-02) — `<Downloads/RNN> [--rehacer] [--solo jj1,jj4] [--verbose]
  [--hilos 0] [--ocr-hilos 2] [--ocr-fps 2] [--sin-musica] [--media-res LOW] [--g-fps N]`: UN comando, sin Claude, que
  REEMPLAZA a `preflight_referencias.py`. Todas las referencias en vuelo desde t=0 (Whisper en UN hilo aparte, de a una;
  cada referencia espera sólo SU transcripción; lo pesado lo limitan semáforos: Gemini 4 · OCR 2 · B/C 1, de a una y en
  subproceso por la RAM compartida). OCR en GPU (`OCR_GPU=0` lo apaga; 10× más rápido, mismo texto). Gemini: SÓLO el
  modelo medido (`gemini.MEDIDO`), tope por intento y total, rota claves leyendo el `retryDelay`, y el log dice POR QUÉ
  tardó cada llamada (`gemini.preguntar` → `porque`; prueba sin red: `scripts/verificar/test_gemini_rotacion.py`;
  prueba CON red, clave por clave: `scripts/verificar/ping_gemini.py --modelos gemini-3.5-flash` → OK / RED-SSL / CUOTA 429 /
  SALDO 402 / MODELO 404, 07-10).
  `--media-res`/`--g-fps` son PRUEBAS de velocidad de la llamada con video (no son el default medido; adoptar sólo si
  ninguna métrica baja). Por referencia: Whisper `medium` → `_referencias/edit/transcripts/<ref>.json` si falta · Gemini
  estructurado (1 llamada con el video, `analizar_referencia.py`) · OCR + transiciones + medio/caja/costura a la vez
  (`texto_en_video` / `transiciones_video` / `analisis/paso_c`) · fusión (`fusionar_pasos`) · segunda lectura (1 llamada
  con imágenes, `segunda_lectura`); al final la música en serie (`musica_referencias`, GPU) si falta `_musica.json`.
  Caché por etapa (salida más nueva que su entrada; `--rehacer` lo rehace todo). Deja `_referencias/_analisis/<ref>.json`
  (esquema de `analisis/verdad-referencias/README.md`) + `<ref>.md` (≤40 líneas, con DUDOSOS) + `_ESTRUCTURA.md` (≤2 líneas
  por referencia: lo único que el hilo principal lee) + `_analisis/_corrida.json` (segundos por etapa, llamadas Gemini);
  log completo en `<RNN>/_logs/analizar_referencias.log`; stdout ≤15 líneas. Se re-ejecuta solo con `.venv-voz` si falta
  cv2/whisper. Puntuar: `sistema_vs_auditoria.py --carpetas <RNN>/_referencias/_analisis analisis/verdad-referencias`.
  ⭐ **`--sin-gemini [--sin-formas]` (02-10): CERO llamadas a Gemini** (no se importa `gemini`, `analizar_referencia.py` ni
  `segunda_lectura.py`; la línea TOTAL dice «Gemini 0 video + 0 imágenes», el log declara «módulos de Gemini cargados: ninguno»
  y `_corrida.json` trae `modulos_gemini_cargados`; `grep -c` de llamadas en el log = 0). Mismas salidas
  (`_analisis/<ref>.json` + `.md` + `_ESTRUCTURA.md`), cachés en `_analisis/_work_sin_gemini/` (no pisa las del modo Gemini; los
  `<ref>.json`/`.md` SÍ se pisan: guardar copia antes). Etapas: T Whisper (en `with gpu(...)`) · `cortes` (`limites_plano` desde 03-10, R68 121/121; `--cortes-viejo` = `transiciones_video`, 119/121) ·
  Q quien/composición/costura/caja/habla (YOLO+mediapipe, GPU) · A subtítulo y texto (`eventos_video` + OCR por muestras) · C medio/bn ·
  V Gemma-4-E4B local (GPU, UNA carga: tipo_imagen, persona, disolvencias, overlays, flechas/círculos; desde 03-10 las disolvencias
  SÓLO en los límites de `limites_plano` no secos o con confianza < 0,75, 3 cuadros — sin candidatos V no pregunta por transiciones;
  luz/barra de luz siguen deterministas de `transiciones_video`) · F fusión
  (`fusionar_eventos.fusionar`) · M música (`--sin-musica` reusa `_musica.json`). Un solo proceso de GPU a la vez (T, luego Q, al
  final V); `HF_HUB_OFFLINE=1` siempre. Overlays de edición, flechas y círculos NO tienen ganador local: salen con la mejor medición
  local, `dudoso: true` y listados como DUDOSOS en el `.md`; `--sin-formas` no corre la búsqueda de flechas/círculos (la parte más
  lenta de V). Medido y por qué cada herramienta: docstring de `scripts/analisis/sin_gemini.py` y `analisis/verdad-referencias/_sin-gemini/`.
- **`scripts/analisis/sin_gemini.py`** (2026-10-02) — adaptadores del modo `--sin-gemini` (importable; todo por ARGUMENTOS: video,
  duración, carpeta de trabajo; nada de la verdad de R68, de `REFS`, de topes en segundos ni de rutas de una tanda): `cortes()`
  (03-10: `limites_plano.rasgos+detectar`, trae `limites[]` con tipo/confianza; `viejo=True` = transiciones_video; `PARCIAL_PARTE`)
  · `candidatos_trans()` + `trans_gemma()` (V: disolvencias sólo en límites no secos o de confianza < `U_CONF_TRANS`) · `gemma(...,
  guardar=)` graba cada referencia al terminarla y `_latido_candado()` renueva el candado de GPU (> 30 min se lo roban: IMPREVISTOS §5)
  · `extraer_b()` (features + boca, GPU, `gpu_lock.exigir`) · `ocr_placas()` · `clasificar_b()` · `medio_y_bn()` · `texto_eventos()` ·
  `estilo_subtitulo()` · `overlays_candidatos()` · `gemma()` · `armar()` · `dudosos()` · `modulos_gemini_cargados()`. Reusa, ya
  parametrizadas (los `banco_*` conservan su modo R68): `banco_b_features.extraer`, `banco_b_boca.extraer`,
  `banco_b_habla.series_de`, `banco_b_quien_comp.medir_planos/clasificar/planos_de_cortes`, `banco_a_04_estilo.estilo_de_lineas`,
  `banco_c_aplicar.analizar_planos`, `paso_c.medio_sin_gemini`, `gpu_lock.exigir`. El comparador suma la fila `tipo` (tipo_imagen en
  8 clases visuales).
- **`scripts/analisis/banco_c_aplicar.py`** (02-10; ⭐ v2 03-10) — Gemma-4-E4B local sobre una referencia: `R68-jjN … [--solo tipo,persona]
  [--sin-bn] [--sondeo] [--out <dir>]` · `--evaluar <dir> [--fallos]` (R68: tipo y manos_desc con el comparador, mirada/orientación/postura
  del .md, sexo y edad contra la `desc`, estilo, toma, consistencia del ánimo a-roll, segundos) · `--redecidir <dir>` (rehace las decisiones
  desde `_sondeo`, SIN GPU) · `--prueba-lote <ref> <planos.json>` (uno por uno contra prefijo compartido: tiempos y letras). **v2:**
  `tipo_imagen` del esquema v2 (`habla_a_camara · persona · manos · pov · producto · render_3d · ilustracion_2d · placa`) + `toma`
  (selfie · selfie_espejo · sobre_el_hombro) + `estilo` del render (medico · ultrarrealista · pixar) + `medio` de la placa (animada si sus
  3 cuadros difieren ≥ `U_MOV_PLACA`) + `persona` {mirada, postura, orient, orientacion (frente/perfil/no_mira_a_camara), sexo, edad (rango),
  animo (1 palabra, con género), tono (luz como cualidad)} + `orientacion` + `desc` (manos: «close-up manos de persona <objeto+acción+lugar>»,
  pov, producto). Por plano: bloque de 3 cuadros (tipo + manos/pov + real/generada, prefijo compartido) y bloque del cuadro del medio
  (estilo + las preguntas que aplican AL TIPO: a un render no se le pide mirada ni ánimo; a manos/pov/placa, nada). Decisiones = funciones
  puras (`decidir_tipo`, `decidir_persona`, `suavizar_aroll`, `cerrar_persona`). Medido y trampas: IMPREVISTOS §5 «Banco C v2».
- **`scripts/verificar/preflight_referencias.py`** (2026-09-30; ⛔ reemplazado por `analizar_referencias.py` el 02-10) — `<Downloads/RNN> [--modelo M] [--rehacer] [--hilos 3]`:
  corre `planos_referencia` + `objeto_en_mano` + `inserts_referencia --broll` sobre TODOS los videos de
  `_referencias/` en paralelo, cachea en `_referencias/_preflight/` y escribe `_referencias/_PREFLIGHT.md`
  (tabla HABLA/VO arriba). Paso 1.bis del DESVÍO de `/renovacion`. Elige solo un Python con
  `truststore` + `google-genai` (en Git Bash `python` = venv de video-use, que no los tiene).
- 📌 **`scripts/sistema/asentar_regla.py <regla.json> [--seco] [--base DIR] [--skills-dir DIR]`** (2026-10-04) — asienta
  UNA corrección de Leandro en los cuatro lugares + IMPREVISTOS en una llamada (a mano costó ~40 M tokens en R68):
  recordatorio → `.claude/hooks/reglas_recientes.md` (lo imprime `protocolo_renovacion.py` al final, «CORRECCIONES
  RECIENTES») · skill(s) → `## Correcciones recientes` (la más nueva arriba) · CLAUDE.md → `- línea` al final de
  `claude_seccion` · `reglas_archivo` → párrafo al final de `reglas_seccion` (la crea si falta) · IMPREVISTOS → fila
  en la 1ª tabla (tope 550; si pasa, avisa y no escribe). Idempotente («ya estaba»); `--seco` = diff; `!!` = no se
  escribió (sección o skill inexistente). Formato del JSON en el docstring. Cierra con `py_compile` del recordatorio +
  resumen de `consistencia_reglas.py`.
- ⏱ **`.claude/hooks/control_contexto.py`** (2026-10-08) — recordatorio automático de CONTEXTO (UserPromptSubmit +
  PostToolUse + PreCompact + SessionStart «compact»; también corre dentro de los subagentes). Lee el transcript de
  forma incremental (`~/.claude/control_contexto/`), avisa/ordena el corte por contexto y pasos (umbrales en
  constantes arriba), escribe `_CHECKPOINT-AUTO-*.md` antes de compactar y pone el tope del `editor`. A mano:
  `--probar <transcript.jsonl> [--agente]` · `--estado <session_id>` · `--checkpoint <session_id>`. Detalle
  `reglas/SISTEMA-Y-PROTOCOLO.md` § Control de contexto automático.
- **`scripts/verificar/consistencia_reglas.py`** (2026-09-30) — sin args: busca frases de reglas VIEJAS
  (105-112, «mínimo de 105», «nunca tinnitus», «la cantidad de gotas no va» sin la salvedad del cliente) en
  lo que el modelo lee primero: hook `protocolo_renovacion.py` · skill `renovacion` · CLAUDE.md · `reglas/`.
  Sale 1 si encuentra. Corre dentro de `qa_reno.py` (aviso, no corta). Al corregir una regla, sumar el
  patrón viejo a `VIEJAS`.
- **`scripts/verificar/planos_referencia.py`** (2026-09-29) — `<ref.mp4> [--transcript whisper.json] [--modelo]`:
  PLANO A PLANO de una referencia (Gemini, 1 llamada, sin frames): desde-hasta · toma (selfie/espejo/filmado
  por otro/3D/producto) · quién · si HABLA · texto quemado + VEREDICTO a-roll vs VO sobre b-roll. Correrlo
  ANTES de escribir el guión de una réplica. Modelo que anda: `gemini-3.8-flash` (3.5-flash: 20/día; 2.5: 404).
  Desde 01-10 también por plano: orientación (diagonal → «persona no mira a cámara») · postura · frente a qué ·
  ánimo · tono de la imagen, y en qué difieren dos planos parecidos.
- **`scripts/verificar/diferencia_planos.py`** (2026-10-01) — `<ref.mp4> <desde-hasta> <desde-hasta> […] [--modelo]`:
  en qué se DIFERENCIAN dos o más planos parecidos de una referencia (Gemini, 1 llamada, sin frames) → por plano
  «→ AL PROMPT: …» + mirada/orientación/postura/frente a/ánimo/tono, y si son el MISMO plano. Se corre cuando
  `qa_prompts_imagen.py` corta por «PROMPTS CASI IDÉNTICOS» (Leandro 01-10).
- **Claves de Gemini (2026-10-01):** `objeto_en_mano._claves()` = GEMINI_API_KEY(S) del entorno · `~/.gemini_keys`
  (una por línea, la más rápida PRIMERA) · `~/.gemini_key`; `preguntar_video(video, pregunta, CADENA, modelo)`
  recorre MODELO × CLAVE (mejor modelo en todas las claves antes de bajar de modelo; sube el video una vez por
  clave). Lo usan `planos_referencia`, `diferencia_planos` y `endcard_referencia`. Respaldo del archivo anterior:
  `~/.gemini_keys.antes-01-10`.
- **`scripts/verificar/prompts_vs_planos.py`** (2026-10-01) — `RNN [--todos] [--solo cN]`: hoja de trabajo en texto:
  cada prompt con persona de `guiones/RNN/_raw/` al lado de SU plano de la referencia (ubicado por TIEMPO sobre
  `_preflight/<ref>.planos.txt`) y «FALTA: postura · mirada · ánimo · tono». No corrige; aviso, no gate.
- **`scripts/verificar/endcard_referencia.py`** (2026-10-01) — `<ref.mp4> [desde-hasta] [--modelo]`: la PLACA FINAL
  de una referencia (Gemini, 1 llamada): estilo (diseño gráfico / foto / render), fondo, producto, composición y
  cada TEXTO con posición, color y tamaño. Para escribir el endcard de la réplica (R68-c2, Leandro 01-10).
- **`scripts/verificar/sistema_vs_auditoria.py`** (2026-10-02) — `<sistema.json> <verdad.json>` o `--carpetas <dir_sis> <dir_verdad>`
  `[--json out]`: compara el JSON que arma el sistema con la VERDAD auditada a ojo
  (`analisis/verdad-referencias/R68-jjN.json`, esquema en su README): cortes P/R, composición, quién, costura, caja (IoU),
  medio, bn, transiciones, overlays, subtítulo, música, estructura; «nm» = no medido (cuenta como fallo). Sólo texto, exit 0.
  Puntaje BASE 02-10 en `analisis/verdad-referencias/_base-02-10/`.
  **Esquema v2 (02-10):** importa `scripts/comun/esquema_referencia.py` (listas de valores, `validar(doc)`, `normalizar(doc)` =
  mapeo de vocabularios viejos); 1ª métrica `cortes_R` (recall de límites); `ap_R/ap_P/ap_tipo` (aperturas del plano que entra)
  separadas de `trans_*`; `manos_desc` (objeto+acción por palabras clave); `formato` (fuera de lista ≠ fallo); imprime el
  denominador de cada métrica; R69 se omite salvo `--incluir-control`.
- **`scripts/verificar/juez_verdad_local.py [--casos] [--sin-r69]`** (02-10; `.venv-voz`, GPU con candado) — resuelve EN LOCAL lo que el texto
  no decide de la verdad (`otro`/tipos inválidos, tipo de overlay, tipo de transición): una pregunta cerrada por caso con la descripción de Claude
  (`_v1/`) + 1-3 cuadros (transiciones: tira de 5) a Qwen3-VL 8B (distinto de la Gemma E4B del sistema). Primero VALIDA en R68 escondiendo la
  etiqueta v2 (recall y precisión por clase; < 90 % o n < 3 = esa clase queda `revisar` en R69), después resuelve R69 con `fuente`
  `juez_local_qwen3vl` y `confianza`. Salidas `analisis/verdad-referencias/_juez/` (`_informe.md`, `juez_R69.json`). El comparador, con
  `--incluir-control`, imprime R69 sin y con los valores del juez.
- **`scripts/verificar/migrar_verdad.py [--dir D] [--dry]`** (02-10) — pasa la verdad al esquema v2: copia a `_v1/`, aplica reglas
  de texto R1-R7 + tabla `CORRECCIONES` (datos con motivo), escribe `_migracion.md`, valida. Idempotente (parte de `_v1/`).
  03-10: toma R68-R71 (`R\d\d-*.json`); R70+ sólo reciben **R8** (sin voz real por `clasificar_texto.voz_real` sobre
  `Downloads/<T>/_referencias/edit/transcripts/<ref>.json` ⇒ el subtítulo anotado pasa a overlays cartel). Correr con `.venv-voz` (cv2).
- **`scripts/analisis/medir_voz_aislada.py <TANDA> [--solo jj7] [--out d]`** (03-10) — A/B de la etapa T: mezcla vs voz aislada
  (`voz`, `voz-llena`) con `transcribir.transcribir`; palabras, alucinaciones, palabras sin energía, `quien` (boca contra la
  envolvente) y carteles/subtítulo sobre las MISMAS cachés. Salida `analisis/verdad-referencias/_final-03-10/_voz/medicion-<T>.json`.
- **`scripts/verificar/limites_plano.py <video> [--out json] [--amplio] [--sin-tn]`** (2026-10-02, límites de plano, recall primero; sin Claude ni API,
  CPU) — `detectar(video) -> [{t, tipo: seco|gradual|parcial, confianza, puntos, fuentes, senales}]`. Una decodificación; une `transiciones_video`
  (impulso) + ventana gemela (escalón entre mesetas) + ECR (bordes) + grilla de bloques (parcial) + TransNetV2 (pip `transnetv2-pytorch`,
  CPU) con puntos de evidencia (≥2 = confirmado, `--amplio` ≥1 = recall máximo). R68: 121/121 a ±0,25 s, 119/121 a ±0,1 s, 4 de más; ~200 s
  CPU las 7 referencias (72 % TransNetV2). `limites_cache.py <videos> <cache>` guarda las señales; `limites_eval.py <cache> <verdad> <salida>`
  puntúa cada candidato y la fusión (`_puntaje.json/.md`); `limites_eval.py --diag <cache> <verdad> <md>` da la tabla por límite. Sondas:
  `sondas_sinteticas.py --grupos limites` (30 casos + 4 controles). Trampas en `IMPREVISTOS.md` §5 («Límites de plano»).
  ⭐ Desde 03-10 es el detector de la etapa `cortes` de `analizar_referencias.py --sin-gemini` (vía `sin_gemini.cortes()`; los `parcial`
  SÍ abren plano: la verdad cuenta el insert/pip/split que entra como plano nuevo) y sus `tipo`/`confianza` deciden qué mira Gemma en V.
- **`scripts/verificar/clasificar_texto.py <TANDA_DIR> [--solo jj3] [--ocr-dir d] [--sistema d] [--out d] [--sin-estilo] [--sin-sondeo] [--todo]`**
  (2026-10-03, carteles = prioridad 2 de Leandro, recall 100 %) — clasifica TODO el texto quemado en subtítulo / cartel (`overlays`) /
  texto del insert (`planos[].texto_insert`) / de la placa (`texto_placa`) / de la imagen (`texto_imagen`, con `_motivo`). Subtítulo =
  TRANSCRIBE LA VOZ (>= 60 % de sus letras en `words[]` +-1,5 s, letras corridas con cifras en letras) y es de su letra; sin voz real
  (alucinaciones de `qa_final_video.RELLENO` + `qa_musica.RUIDO` fuera) todo es cartel; cartel >= 0,8 s (un texto visto en un solo cuadro
  se sondea a 8 fps), uno que cruza cortes es UNO, uno que cambia de texto son dos; imagen por geometría (reaparece en otro lugar/tamaño,
  se mueve, página, diminuta; las débiles no descartan texto legible: `dudoso`). Estilo de subtítulo y carteles con
  `banco_a_04_estilo.estilo_de_lineas` sobre FRANJAS recortadas (una pasada). API: `clasificar(textos_ocr, words, eventos, planos, dur,
  gemma_overlays, ocr_fn)` · `medir_estilos(video, res)` · `aplicar(doc, texto, formas)` · `ocr_denso(video, dur, cache, previas)`.
  Etapa **A-texto** de `analizar_referencias.py --sin-gemini` (`sin_gemini.texto_clasificado` → `_work_sin_gemini/<ref>/texto.json` +
  `ocr_denso.json`; reusa `_work/_paso-A/_ocr/<ref>.json` del modo Gemini); `--texto-viejo` = el camino anterior. OCR denso nuevo:
  ~0,33 s/cuadro en CPU (jj2 25 s → 17 s). Sondas: `sondas_sinteticas.py --grupos texto` (7 casos). Trampas: `IMPREVISTOS.md` §5.
  03-10: texto LITERAL separado (`separar_literal`, léxico = transcripción + `LEXICO_ES`, sólo espacios; original en `_texto_ocr`)
  y texto vertical/girado (`TORCIDO`, ancho por letra / alto < 0,30) = de un objeto filmado (la etiqueta «PHARMATON» de jj1).
  `limites_plano` (03-10): `T_INICIO` 0,25 · R1 `capa_sin_corte` · R2 jump cut (imp ≥ 12 + ecr 0,15-0,5) · R4 (tn_a ≥ 0,7);
  `sin_gemini.unir_placas` une placas seguidas (animación de endcard ≠ límite).
- **`scripts/verificar/eventos_video.py <video> [--out json] [--planos json] [--sin-ocr] [--cache-dir d]`** (2026-10-02, análisis de
  referencias por EVENTOS, sin Claude ni API) — una decodificación gris 180×320 y: cortes (reusa `transiciones_video.detectar`),
  composición en cada corte (insert / PIP / split por lo que NO cambia), subtítulo (`y_centro`, `altura_fija`) con OCR de ~1 cuadro
  por plano + 10-24 repartidos, elementos con t0/t1/caja/apertura/salida/textos (OCR de 1-2 cuadros c/u), y por plano
  `movimiento` fijo/zoom_paneo/video/indeterminado (margen proporcional, ECC afín), `actividad_tramos` ≤2 y `apertura`/`salida`.
  En código: `analizar_completo(video, planos=None, cache_dir=None)` → dict. **`fusionar_eventos.py <dir_base> <dir_videos> <dir_salida>
  [--solo R68-jj3] [--cache-dir d]`** pisa en el JSON base subtitulo(y_centro/altura_fija), planos[].movimiento/actividad_tramos/
  apertura/salida/medio y los t0/t1 de overlays (`fusionar(base, res)`), y deja `eventos` entero. **`eventos_vs_verdad.py <dir_E>
  <verdad> <_paso-A/_ocr>`** mide elementos (recall t0/t1, error s, falsos), textos perdidos, medio y reloj. Resultado R68 en
  `analisis/verdad-referencias/_paso-E/` (`_puntaje.json` = comparador, `_vs_ABC2.json`, `_checks.json`, `_tiempos.json`):
  18 métricas del comparador IGUALES a `_paso-ABC2` (ninguna baja). OCR en GPU sólo dentro de `gpu()`; si hay candado, CPU.
  **Aperturas 03-10 (`_paso-E3/`):** `apertura`/`salida` = efecto SÓLO del plano que entra/sale (corte DURO = salto que domina a 2-4
  cuadros de cada lado; después `_efecto_lado`: 0,15-1,2 s que se ASIENTA ≥0,3 s, relativo al nivel/variación propios del plano):
  desenfoque = nitidez normalizada ≤0,65 y a escala gruesa ≤0,5 · fundido = brillo a ≥14 niveles, contraste ≤0,5 y rampa (paso ≤60 %) ·
  zoom/deslizamiento = movimiento ≥3× el propio que FRENA y lo explica una transformación ECC (directa o encadenada) · insert en su
  caja: huella que crece (zoom) o se corre. Si el OTRO plano también cambia pegado al límite, o el cambio es gradual a través del límite
  → `tipo None` + `transicion` (luz/barra/disolvencia, de `transiciones_video`). R68: ap_R 3/3, ap_P 3/4 (era 3/20), ap_tipo 3/3; el
  resto de las métricas igual. **`eventos_vs_verdad.py --aperturas <base> <videos> <verdad> [--detalle] [--modulo viejo]`**: sólo
  aperturas, sin OCR (~1 min R68). Sondas: grupo `aperturas` (15 casos) y `cortes` con verdad nueva (fundido entre clips = transición).
  **Versión 02-10 noche (`_paso-E2/`):** bandas del subtítulo POR TRAMO (`bandas_subtitulo`), overlays por PLATEAU (fondo quieto o en
  movimiento; fundidos ≤2 s; t0/t1 = rampa), PIP por silueta, split por mitad + costura al píxel (`composiciones_parciales[].costura`) y
  sin a-roll (`costura_persistente`), insert dentro de un split, apertura/salida: seco = salto de 1 cuadro, `movimiento` relativo (ρ) con
  `indeterminado` bajo 3 muestras, OCR dirigido (`textos` con tiempo), `overlays` y `overlays_eventos`; texto dentro de un insert =
  `textos_del_insert`. `zoom_paneo` NO pisa `medio` (sólo `fijo`/`video`). **`sondas_sinteticas.py [--grupos …] [--perfil rapido|completo]
  [--gpu] [--sin-ocr] [--out j] [--comparar antes.json] [--modulo otra_version.py]`**: prueba PERMANENTE con clips sintéticos de verdad
  conocida (carteles, fotos, cortes, planos cortos, splits, PIP, insert, subtítulo, OCR, controles) en
  `analisis/verdad-referencias/_sondas-sinteticas/` (`antes.json` / `despues.json`); correrla antes y después de tocar un umbral.
  `eventos_vs_verdad.py` ahora empareja 1 a 1 con tipo, compara textos con tiempo y mide límites seco/gradual.
- **`scripts/verificar/preflight_a_json.py`** (2026-10-02) — `<_referencias_dir> <jjN> --out <sistema.json>`: pasa
  `_preflight/<jjN>.planos.txt` + racimos de scene score (1 ffmpeg) + `_musica.json` al esquema de la verdad, para medirlo con
  `sistema_vs_auditoria.py`. Lo que el sistema no mide (costura, caja, overlays, subtítulo, estructura) queda null.
- **`scripts/verificar/espacio_libre.py`** (2026-10-04, R68 ad1/ad3/ad5, carteles agrandados al tamaño de su
  referencia) — `<video_sin_cartel> --desde --hasta [--sin-capas <sin_subs>] [--x 54,1026] [--sin-caja x0,y0,x1,y1]`:
  bandas verticales LIBRES (y 230-1460) de cabeza+cuello de todas las personas (rembg, como `capa_vs_persona`) y de
  las capas ya quemadas (diferencia contra `--sin-capas`), por cuadro y para el TRAMO ENTERO. Da el hueco donde
  entra el cartel ANTES de renderizar (no render → gate → mover). En SPLIT pasar `--sin-caja` de la mitad de abajo:
  si no, la persona de arriba se funde con lo de abajo y el «cuello» baja ~230 px (falso).
- **`scripts/componer/cartel_auto.py <T> <p> [--aplicar] [--ref jjN|video] [--texto "…"] [--tolerancia 0.85]`**
  (2026-10-04) — el loop de los carteles de R68 hecho solo: texto de `_edicion.json` (`cartel`, str o lista) o de
  `edit/compose.json` (`carteles`, piezas con PIP) · ref por `_musica.json` `mapa` · objetivo = mediana OCR de la ref
  (misma medida/ventana/caché que `tamano_texto`, piso 46 px) · espacio con `espacio_libre` (Python312) + subtítulo
  por diferencia `final`−`av_nosubs` + inserts/PIP por geometría · el MENOR fs ≥ objetivo (calibrado por OCR del PNG
  de `texto_pantalla --out`, `.venv-voz`), más renglones antes que letra más chica, una posición, centrado en X,
  arriba de la cabeza si entra. Sale 2 si no entra (dice lo más grande que entra). `--aplicar` escribe
  `cartel_opts`/`opts` o `compose.json` con backup en `<T>/_backup/`. `editar.py` lo llama con `"cartel_auto": true`.
- **`scripts/entregar.py <T> <p> musica|vo|final|muestra [--seg N] [--desde S] [--sufijo X] [--src F]`** (2026-10-04)
  — copia/recorta a `Downloads/` con nombre fijo (`<T>-<p>-MUSICA.wav`, `-VO.mp3`, `<T>-<p>.mp4`,
  `MUESTRA-<T>-<p>-<sufijo>.mp4`); `--seg` agrega `-<N>s` y nunca pisa el completo; imprime ruta + duración
  (ffprobe). `c2` sin carpeta → usa la única `ad2`.
- **`scripts/componer/slideshow_sin_voz.py <Downloads/RNN/adN> [--solo texto|musica] [--hasta texto]`** (2026-10-04,
  R68-ad7) — pieza SIN VOZ: planos de video (full o split) + textos en pantalla (ASS, fuente de la ref) + música,
  cortes secos; opción por texto `"caja": true` (caja opaca; `caja_texto`/`caja_color` &HBBGGRR, `caja_pad`; default apagado, 05-10 R70-ad6); `"caja_por_palabra": true` en la config (con `"caja": true`) = una caja por PALABRA, `caja_hueco` px entre cajas (default 10; 05-10 R71-ad5); `"color": "00FFFF"` por texto (&HBBGGRR, amarillo; default blanco, 05-10 R71-ad4); `"contorno": N` por texto (0 = sin contorno ni sombra; default el de la config, 05-10 R71-ad6); el corte a un plano SPLIT ya no deja un cuadro oscuro (`trim=start_frame=1`, 05-10 R71-ad4; R68-ad7 quedó con ese cuadro); config `<pieza>/slideshow.json`, salidas `edit/sin_texto.mp4 · textos.ass · final.mp4 ·
  slideshow_timeline.json` + copia al entregable. `--solo texto` = corrección de textos sobre el `sin_texto.mp4`
  existente. Textos enganchados a los cuadros REALES de cada plano; renglón > `ancho_max` corta (más renglones,
  nunca letra más chica). `_edicion.json` de la pieza con `"sin_voz": true` + declaraciones de cierre.
- **`scripts/verificar/tamano_texto.py <entregable> <referencia> [--ignorar regex]`** (`.venv-voz`, 2026-10-04) —
  alto de cada línea de texto (OCR) contra la referencia: ROJO < 85 % de la mediana o bajo el piso 46 px.
- **`scripts/verificar/contraste_capa.py <con> <sin> --timeline edit/slideshow_timeline.json | --tiempos a,b`**
  (2026-10-04) — contraste WCAG del texto quemado (la `medir` de `qa_contraste_render`) para piezas sin
  `av_nosubs`/`master.ass` (slideshow, carteles sueltos); mínimo 4,5.
- **`scripts/verificar/caja_sub_y.py`** (2026-10-02, R68-c2) — `<con_sub.mp4> <sin_sub.mp4> t…`: mide la caja del
  subtítulo quemado por diferencia de píxeles entre la versión con y sin subtítulo, en los segundos pedidos. Sirve
  para fijar el `mv` que deja el centro de la caja a una altura dada (estilo `caja`: centro 1380 ⇒ `mv` 492). No
  sirve sobre una referencia ajena (necesita las dos versiones).
- **`scripts/verificar/objeto_en_mano.py`** (2026-09-27) — `<ref.mp4> [--transcript whisper.json]`: sube la
  referencia entera a Gemini en UNA llamada y devuelve los tramos `desde-hasta · objeto [marca]` que tiene
  en la mano el que habla (a-roll). 0 tokens de imagen. Va al prompt del avatar por bloque
  (reglas/PROMPTS-E-IMAGENES.md). Tope gratis: 20 pedidos/día por modelo (429 → mañana o `--modelo`).
- **`scripts/guion/partir_10s.py`** (2026-09-26) — `<cliente>.docx.md [--clip 8] [--md]` (⭐ `--clip 8` es el vigente; con espacio — `--clip8` pegado cae callado al modo 10 s): reparte el guión
  VERBATIM del cliente (`GUION N · de <ref>` + `[0-4s · HOOK] "…"`) en bloques de **10 s**
  (120-132 fonemas, techo 137), en fin de oración o en coma; hook aparte. Sin flag imprime fonemas y
  segundos por bloque; con `--md`, las secciones de la PARTE 1 (REFERENCIA · LÉXICO DECLARADO · TEXTO
  HOOK del cliente · bloques). Los cortes por cambio de imagen (diario) van a mano: IMPREVISTOS §11.
  (07-10, R74/R75) Lee también la forma «RENOVADA tN»: `## GUION t1 · de <marca> — …` + `Referencia: t1.mp4` +
  `### [0:00–0:10] HOOK CON MIEDO` con el texto en las líneas siguientes. Diálogo `DOCTOR: … / ENTREVISTADORA: …`
  → turnos `VO: … / A: …` (A = la voz que más habla; la línea sin etiqueta sigue al turno anterior). Marcadores:
  `[SOLO SI …: "x"]` entra como x, `[CONFIRMAR CON DATO REAL]` se quita y el «___» queda literal, `[cartel …]` /
  `[sticker …]` / `[comentario en pantalla …]` salen como `> EN PANTALLA (cliente): …` (Leandro 07-10: «tal cual el guión»).
  La pieza se numera por su orden en el doc (t8 → 1).
- `pdf_analisis.py` — PDF de un **análisis de competencia** (tablero + tabla de hooks + una card
  por anuncio con 4 miniaturas + patrones y qué robar); config en `analisis/_pdf-<corpus>.json`.
- **`pdf_informe.py`** — el hermano **GENÉRICO por secciones**: portada con KPIs e índice +
  párrafos/tablas/bullets/callouts + **fichas con renglones etiquetados** (sin miniaturas). Para
  cualquier análisis largo: escribir solo el JSON (`analisis/_pdf-winners-dimensiones.json` es la
  plantilla). Trae el guard de glifos de pdf_reno incorporado.
- **`fichas_winners.py`** — **EL doc de consulta de los winners**, generado del disco:
  `analisis/WINNERS-FICHAS.md`. Por pieza: la métrica · **el transcript completo** · qué hay que
  cambiarle (detecta fórmula y dosis viejas) · **qué tanda nuestra ya la calcó** (n-gramas de 6
  contra todas las entregadas) · y dónde entra la voz en off. Lo que no sale del disco —concepto,
  escenario, quién habla, el texto que hay EN el cuadro— se escribe una vez en
  `VIDEOS REFERENCIA/_fichas.json`, con un campo `verificado` que dice si se confirmó **mirando el
  frame** o si se dedujo del transcript. `python fichas_winners.py [--uno v11]`.
  ⚠ **16 de los 18 ya los calcamos**: sólo v04, v07 y v18 están sin usar.
- **`estructura_winner.py`** — **la estructura de un winner base, lista para calcar**. Lee lo que
  dejó `extract.py` y emite, por pieza: duración · cortes/min · plano medio · palabras · **pal/min**
  + la tabla de frases con fonemas, **✂** (cae un corte ahí) y **?** (es pregunta → en un dualcast
  esa columna sola dibuja el ida y vuelta). `python estructura_winner.py --dir "…/VIDEOS REFERENCIA"`.
  ⚠ **Las pausas no salen del transcript**: Whisper las comprime (0,36 s de hueco máximo en 63 s) y
  `silencedetect` no sirve porque hay cama musical. El bloque lo pone uno leyendo la tabla
  ([[bloque-es-el-clip-no-la-oracion]]).
- `fonemas.py` — contador de fonemas rioplatense + **QA de RITMO de un .md de renovación**.
  **Desde 2026-08-05 la dispersión cuenta solo las palabras del hablante que nombra la etiqueta**
  (`RONDA UNO · A`): antes, en un bloque de dos voces, le sumaba al avatar los fonemas del que
  pregunta — en un `[EL GIRO]` le contaba 104 al vecino, que ahí dice 12. Y en **VOX-POP la
  dispersión informa, no corta**: cada bloque es su propio clip, no hay un locutor al que el motor
  acelere. **Para que esto funcione, el guión de un vox-pop va etiquetado por hablante, nunca con
  los tres juntos en un bloque.**
  (`--md guiones/<tanda>.md`). Lo que **corta** es la **dispersión dentro de un mismo creativo**
  (`--disp`, default 20 %): el motor no alarga el clip, **acelera al locutor**, así que dos bloques
  muy distintos de la misma pieza se escuchan como dos personas. El rango 105-112 / 44-70 queda
  como **guía amarilla que no corta** — castigarlo en duro era lo que empujaba a estirar bloques
  con muletillas para llegar al mínimo. En vox-pop la dispersión se mide **por hablante**, y en
  los creativos **FACELESS no corta, solo informa**: ahí el bloque no es un clip generado sino un
  tramo de una lectura continua de ElevenLabs, así que no hay motor que acelere al locutor. Eso
  es lo que habilita la ráfaga de bloques dispares que pide un formato tipo A06.
  `--rango-duro` vuelve al comportamiento viejo. Correrlo SIEMPRE antes de generar.
- **`ordenar_renovaciones.py`** — deja cada tanda en `guiones/R<NN>-<DIA>/`, reapunta los configs de
  PDF y regenera el índice `guiones/_RENOVACIONES.md`. Corre en seco por defecto; `--aplicar` mueve.
  Al cerrar una tanda: agregar su entrada en `FICHA` y correrlo.
  ⚠ **Barría también las CARPETAS** (2026-08-18): el regex de `carpeta_de` —pensado para
  `R33-DOMINGO-guiones.pdf`— leía `R45-ANGULOS-FRIO` como `R45-ANGULOS` y se llevó la carpeta de la
  tanda **adentro de una carpeta nueva**, con el guión y el config adentro. Lo dispara **una tanda
  cuyo nombre tenga dos guiones**. Arreglado (`if p.is_dir(): continue`), pero la regla vale igual:
  **leer el plan en seco antes de `--aplicar`** — el script mueve archivos del repo.
- `pdf_reno.py` — PDF de presentación de una renovación (lee los bloques del .md, config JSON).
- **`armar_pdf_config.py`** — **el config del PDF se GENERA/SINCRONIZA desde la Matriz** (2026-08-15):
  hooks, formato, público y duración salen de la Matriz y del conteo real de bloques del guión —
  el config era lo único que se escribía a mano y así salió el PDF de R39 con cuatro hooks viejos.
  `python armar_pdf_config.py guiones/R<NN>-<DIA>/ [--aplicar]` — en seco muestra qué cambiaría;
  si el config no existe emite el esqueleto (`__SUB__`/`__INTRO__` a redactar); si existe,
  sincroniza SOLO los campos de la Matriz y respeta la redacción humana. Correrlo **después de
  todo cambio de hook** y antes de `pdf_reno.py`. Memoria `pdf-config-se-genera`.
- `fonts-tools/font_match.py` — identifica la fuente más parecida (offline) contra `fonts/`+`fonts-tools/gfonts/`.
- **`scripts/componer/pausa_sfx.py <edit/>`** (2026-09-23, R64-c1) — abre una **pausa entre dos palabras
  con un SFX adentro** (el pitido del hook): el video del hueco se **ralentiza interpolado** hasta
  aire+sfx+aire, la voz del hueco pasa a silencio + sfx (nivel fijado contra la voz), la música se
  re-mezcla con la cadena de `build.py::music_mux` y `timeline.json` corre todo lo posterior. Config en
  `<edit>/pausa_sfx.json` (`despues_de`, `antes_de`, `sfx`, `sfx_dur`, `aire`; `x0`/`x1` a mano si la
  envolvente falla). Capa entre build y subs → **un build nuevo la pisa: re-correrla** y seguir
  `editar.py … --desde subs --seguir`. Idempotente (parte de `_compose/*_prepausa.*`).
- **`scripts/componer/marco_pip.py <edit/>`** (2026-09-23, R64-c2) — compone el a-roll **enmarcado e
  inclinado sobre una textura** (madera procedural, o una imagen) + **PIPs de croma** (chromakey +
  despill, `loop: "boomerang"` para un clip corto que dura toda la pieza) + **carteles** PNG con emoji
  color (Poppins SemiBold + Segoe Emoji; caja blanca o texto con contorno) + **inserts a pantalla
  completa** + **voz_reemplazo** (otro clip dice un tramo; ganancia igualada por RMS). Todo lo de la
  pieza va en `<edit>/compose.json`, el script no lleva rutas. Lee `video_concat.mp4` + `spine.wav`
  y re-mezcla la música igual que `build.py::music_mux` → escribe `av_nosubs.mp4`; después va
  `editar.py <T> <pieza> --desde subs`. ⛔ **Re-correr el build pisa la composición**: tras un build,
  volver a correr este script. ~~Hoy el `marco` es obligatorio.~~ Desde R64-c3 el `marco` es
  OPCIONAL, hay PIP por **máscara** (`matte_pip.py`, rembg, persona sin croma) y `grilla()` alinea
  toda capa a los cuadros (el «cuadro intruso» entre clips) + gate `!! CUADRO INTRUSO`.
- **`scripts/componer/placas_color.py <edit/>`** (2026-10-04, R69 ad3) — PLACAS de color (caja redondeada rellena + texto, p. ej.
  «SEMANA 1» naranja/blanco) sobre el `av_nosubs.mp4` de una pieza con `marco_pip` (que sólo dibuja carteles blancos o con contorno).
  Config `<edit>/placas.json` (`texto, t0, t1, bg, fg, x, y, alto, fs`). Capa entre `marco_pip` y `subs`; idempotente (parte de
  `_compose/av_nosubs_marco.mp4`; un `marco_pip` nuevo pisa el av_nosubs → re-correrla).
- **`scripts/componer/matte_pip.py <edit/>`** (2026-09-23, R64-c3) — máscara rembg (`u2net_human_seg`,
  0,17 s/cuadro a media res) de la persona que habla → `_compose/matte.mp4`; `marco_pip` la aplica.
- **`scripts/verificar/comparar_rvm_matanyone.py <crudo> [--desde 10] [--dur 6] [--out DIR]`** (09-10, venv `.venv-matanyone`) — RVM SOLO contra `matte_matanyone.py` sobre el mismo tramo, en números (tiempo, VRAM, RAM, IoU, fondo de más / lo que RVM deja afuera, borde, temblor) → `analisis/_comparar-rvm/<crudo>/_COMPARACION.md`. Medido GON F4 10-16 s (720×1280, sin objeto que RVM perdiera): nuestro 101 s · 562 ms/cuadro · 3 GB VRAM · 3,1 GB RAM; RVM 2,5 s · 10 ms/cuadro · 0,3 GB; IoU 99,7 % (peor 99,3 %). El «temblor» incluye el movimiento real de la persona: sirve para comparar, no como valor absoluto.
- **`scripts/componer/matte_matanyone.py <video> [--mascara PNG] [--solo-persona] [--desde N] [--max 720] [--out DIR] [--rgba]`**
  (2026-09-30, Leandro: motor de recorte de video = MatAnyone 2) — quita el fondo dejando persona + lo que tiene
  EN LA MANO, con memoria entre cuadros (borde fino, sin temblor). Corre en `.venv-matanyone/env/Scripts/python`
  (repo en `.venv-matanyone/MatAnyone2`, modelo en `.venv-matanyone/modelos/`, torch del Python 3.12 del sistema).
  Máscara del 1er cuadro automática: persona (`u2net_human_seg`) + objetos de `isnet-general-use` pegados a ella
  y junto a una MUÑECA (`yolov8n-pose.pt`, radio 15 % del lado corto); si tocan el borde, además <3 % del cuadro
  y <25 % del lado (la mesa: grande y apoyada a lo largo); muñeca fuera del cuadro → vale para lo que toca el
  borde (frasco cortado por el cuadro). Calibrado 30-09 con R68 + 3 recortes del gotero + GON/LEJO F1-F8:
  9/9 decisiones validadas correctas. `--solo-mascara` imprime cada objeto con + / - y el porqué. Sale `<nombre>_alfa.mp4` (gris, mismos cuadros → sirve a `marco_pip` como `matte.mp4`).
  0,10 s/cuadro a 720 en la 4060 Ti (medido: 8 s de clip ≈ 1 min total; 114 s ≈ 8 min). **AUTÓNOMO** (Leandro
  30-09: sin respaldo de tokens): PLACA DE FONDO (mediana de 30 cuadros sin persona ni objeto en mano) → lo que se
  ve igual que la placa es fondo en TODO el clip (la mesa no entra ni sale); UNA pasada + gate `alfa_parpadeo.py` +
  `control_final` (objeto en mano entero, persona sin huecos, sin fondo colado); deja `<nombre>_verde.mp4`; última
  línea `OK: …` / `!!` + exit code. Lee la ROTACIÓN del crudo (celulares). Cámara que se mueve → sin placa.
- **`scripts/verificar/alfa_parpadeo.py <fuente> <alfa.mp4> [--desde N]`** (2026-09-30) — gate de recorte estable:
  la alfa cambia donde la imagen NO cambió → A ida y vuelta (histéresis) · B se mete/se va contra el cuadro 0.
  Zonas con bbox; ROJO = algo entra/sale. Sin frames.
- **`scripts/componer/tomas_founder.py <PROYECTO> F1 … [--plan] [--transcribir]`** (2026-09-28, FOUNDER R1 Gonza) —
  grabación REAL larga con cada párrafo repetido → un clip por tramo: alinea el guión aprobado
  (`guiones/<PROYECTO>/guion-*.md`, `**HOOK/CUERPO/CTA** — …`) con las palabras del crudo, elige la ÚLTIMA toma
  completa de cada oración, junta las seguidas (estricto: palabra contigua, nunca cruzando HOOK/CUERPO/CTA), corta
  `adN/NN.mp4` + `_tomas.json` y regenera `<proyecto>-bloques.md` (el `guion` de `_edicion.json`). Crudos en
  `<PROYECTO>-CRUDOS/`. `--transcribir` = Whisper sin arrastre de contexto (el default alucina repeticiones).
- **`scripts/componer/split_aroll.py <edit/> [--job]`** (2026-10-01, R68-ad1) — split (a-roll intacto arriba, b-roll
  `cover` en la franja de abajo desde `costura_y`=1152) y/o b-roll FULL (B&N, foto con push-in) y PLACAS PNG, por
  tramos, sobre `av_nosubs.mp4` (backup `av_nosubs_prebroll.mp4`); config `edit/split.json`; `--job` escribe
  `mv_zonas` (sub sobre la costura) y `cortes_forzados`. Verificar con `capa_vs_persona.py … --sin-caja`.
  **03-10 `"modo": "insert"`** (INSERT-IMAGEN de jj1): `caja` [x0,y0,x1,y1] en fracción, `foco_y`, `apertura` 0,2 s
  (nace ×`apertura_escala` 1,10 y desenfocada), `zoom_aroll` 1,35 desde `zoom_ancla` (default el borde de arriba de la
  caja: la cabeza crece hacia arriba), `mv` del sub en ese tramo (→ `mv_zonas`); deja `_split_aroll/pNN_fondo.mp4` para
  `capa_vs_persona.py pNN.mp4 pNN_fondo.mp4`. ⛔ Base: si el `av_nosubs_prebroll.mp4` se contaminó (corridas viejas),
  se rehace con `video_concat.mp4` (video) + el audio del build. **07-10 `--ventana F0 F1 --salida v.mp4`**: renderiza SÓLO esos
  cuadros (índices enteros; los bordes tienen que caer en el borde de un plano) y sale sin tocar `av_nosubs`, la base ni el job
  (lo usa `parche_ventana.py`).
- (08-10) `parche_ventana.codificador()` soporta entregables NVENC (sin SEI de x264): `venc.venc(18)` + `-g 30 -keyint_min 30`; sin GPU → `no_soportado`. El default del color_space ausente del ffprobe json = unknown (2).
- **`scripts/componer/parche_ventana.py <proy> adN --desde T0 --hasta T1 [--capas texto|video|todo] [--salida DIR]
  [--job-merge f] [--split-json f] [--edicion-merge f] [--aplicar] [--habla] [--prueba-negativa corrimiento|musica]`** (07-10,
  Leandro: «que una corrección re-renderice SÓLO lo corregido; lo que no puede pasar: desfase de corte/recorte ni de música»)
  — corrección POR VENTANA: extiende el pedido (cuadros enteros: corte/recorte del a-roll, renglón de subtítulo, luz del fx a
  ±0,3 s, planos de b-roll, cuadros clave IDR del entregable), re-renderiza SÓLO ahí con los mismos pasos/codificador (capa video
  = `split_aroll --ventana`; capa texto = Remotion `--solo-capa` + ASS «resto» con `setpts=(N+F0)/(30·TB)`; luces del fx con la
  MISMA lista que `fx_pass.plan_luces`; codificación leída del propio entregable), EMPALMA por paquetes (`comun/video_au.py`, el
  resto del entregable queda bit a bit), **re-mezcla el audio ENTERO** y corre `verificar/parche_integridad.py`. Sin `--aplicar`
  deja `DIR/final_parchado.mp4` y no toca el proyecto; con `--aplicar` (y gates verdes) respalda en `edit/_parche_*.mp4`,
  reemplaza el entregable y escribe `edit/_parche.json` (→ `cierre_pieza.py` corre `parche_integridad`). **NO soportado (sale
  con «usar la ruta completa»):** `--habla` (cambia lo que se dice), ventana que toca los primeros 0,4 s (apertura agresiva),
  cartel/rótulos declarados, zoom/pantalla verde/insert compuestos aparte con la capa video, presets con sfx, fx con sonido en
  las luces, `av_nosubs_detras` + cambio de video. Detalle y receta: `scripts/_RECETAS-MANUAL.md` § Corrección por ventana.
  **08-10: VIGENTE** (agente `editor` 9.ter): sin `--*-merge` toma la config ACTUAL de la pieza; el motivo de un rojo queda en
  `<salida>/_parche_gates.log` y `_parche.json["rojos"]`; `--solo-ventana` no escribe nada (con GOP irregular avisa que la
  ventana real sale más angosta); relanzamiento con `comun/interprete.asegurar("av", "cv2")`.
- **`scripts/verificar/parche_integridad.py --viejo --nuevo --ventana F0 F1 [--cambio C0 C1] [--edit …]`** (07-10) — GATES NO
  DECLARABLES del parche, por índice de cuadro: a1 mismo nº de cuadros · a2 fuera de la ventana cada AU idéntica byte a byte Y cada
  cuadro decodificado idéntico · a3 solape (3 cuadros a cada lado): PSNR ≥ 37 dB a 1/4 de resolución Y cada cuadro nuevo se parece
  MÁS a su cuadro viejo que a los vecinos k±1/±2 (un corrimiento de 1 cuadro da rojo) · a4 sin cuadro duplicado/perdido (diferencia
  consecutiva nuevo/viejo) · a5 `bordes_broll` sin nada NUEVO · b1 música: desfase por ventanas de 2 s (GCC-PHAT) CONSTANTE ±1 ms e
  igual al del anterior (offset grueso estimado, sirve con música que entra tarde) · b2 nivel ±1 LU vs el mismo estimador sobre el
  AV y degradé final · b3 voz vs `av_nosubs` constante ±1 ms y ≤ 1 cuadro · b4 audio nuevo vs anterior 0 ±1 ms · c largo audio =
  largo video. `parche_vs_completo.py` compara el parche contra la cadena REAL completa (split_aroll + render_ugc + fx_pass).
  (08-10: se relanza con Python312 si falta av/cv2; capa Remotion ProRes→VP8 elegida por parecido con el entregable, queda en
  `_parche.json["capa_formato"]`; `todo` también rechaza ventanas que cruzan zoom/verde/cutaway; `parche_vs_completo` usa ese
  formato y su criterio es mín ≥ 37 · media ≥ 40 dB. ⚠ ad4 (entregado antes de presets ×1,2) no admite parche de video con
  presets en el borde: IMPREVISTOS «(08-10, PARCHE)».)
- **`scripts/comun/video_au.py`** (07-10) — `leer_au` (AUs H.264 con AUD, IDR), `empalmar` (paquetes de PyAV: pts/dts viejos
  intactos, ventana desplazada F0 cuadros; exige el MISMO SPS/PPS), `info_codificacion` (crf/preset/keyint leídos del SEI de x264).
  ⚠ NO empalmar re-empaquetando un H.264 crudo (`-f h264`): pierde el orden de los cuadros B (967 de 969 cuadros).
- `fx_pass.py` (07-10): `plan_luces()` extraída de `fx()` (misma lógica) y el export sale con **GOP de 1 s** (`-g 30 -keyint_min 30`)
  → el parche empalma en cuadros clave cada ≤ 30 cuadros sin re-exportar. `render_ugc.py`: `--solo-capa` (con `--desde-s/--hasta-s`
  imprime `CAPA <ruta> <f0> <f1>`) y `--guardar-capa` / `"guardar_capa": true` (deja `_remotion/capa_guardada.<ext>`; pesa).
  **08-10: la capa se guarda POR DEFECTO** en todo render completo, en FFV1 sin pérdida (`capa_guardada.mkv` + `.json` con
  `formato_original`, `pix_fmt`, `props_sha`, `mb`; ProRes 60 MB → 77 MB y +5 s para 32 s; apagar: `--sin-guardar-capa` o
  `"guardar_capa": false`; tope `REMOTION_CAPA_MAX_MB` 400). `parche_ventana.py` la usa si el props de AHORA (`render_ugc
  --solo-props` sobre la copia) tiene el mismo sha256 → sin Remotion (`_parche.json["capa"]`: `guardada`|`renderizada`);
  `--sin-capa-guardada` fuerza el render (prueba A/B).
- **`scripts/comun/gpu_lock.py <quien> -- <comando …>`** (03-10) — corre un comando entero bajo el candado de GPU
  (editar.py, gates con rembg/Whisper que no lo importan); los hijos lo heredan (reentrante, 07-10). `--estado` = quién
  tiene el candado de GPU y el turno de Whisper. ⭐ **`cargar_whisper(nombre, quien, device=None)`** (07-10) — ÚNICA forma
  de cargar Whisper: turno de uno en la máquina (espera), GPU hasta 10 min (`WHISPER_ESPERA_GPU`) o CPU con el turno,
  carga directa en el dispositivo (6,9 GB comprometidos en vez de 11,7). Espera del turno con aviso cada 30 s («lo tiene pid · desde hace · comando») y tope `WHISPER_ESPERA_TURNO` (900 s) → ROJO con el dueño (08-10). `whisper_a_cpu()` tras un fallo de GPU ·
  `soltar_whisper()` (o atexit) · `dispositivo_whisper()`.
- **`scripts/comun/rembg_cache.py`** (04-11) — `mascara(img, ses, modelo, **op)` = `rembg.remove(…, only_mask=True)` con
  caché por cuadro IDÉNTICO byte a byte (clave: bytes + forma, modelo + sha1 del `.onnx`, proveedores ORT —CPU≠CUDA—, versiones,
  parámetros). `%TEMP%/edicionclaude_vision_cache/`, PNG sin pérdida, vence a 3 días; entrada rota → recalcula. La usan
  `texto_vs_cara_final` y `capa_vs_persona` (línea «caché de visión · rembg: N calculados, M de caché»): todos los controles
  corren enteros siempre. `VISION_SIN_CACHE=1` la apaga · `VISION_CACHE_DIR` cambia la carpeta. Test:
  `scripts/verificar/test_cache_vision.py [--rapido]`. Copia previa: `_backup-motor/2026-11-04-cache-vision/`.
  ⭐ 05-11: `sesion_en_fondo(modelo, lock=None)` arma `new_session` (import + sesión ≈ 1,4-2,3 s) en un hilo aparte; `mascara`
  acepta la sesión o ese objeto y lo resuelve ANTES de la clave (clave = sesión REAL). tvc la recoge al final de la fase 1 (OCR),
  cvp al terminar `leer_video`. Copia previa: `_backup-motor/2026-11-05-sesion-rembg/`.
- **`scripts/componer/split_founder.py <edit/>`** (2026-09-24, FOUNDER Alejo) — cuerpo en SPLIT: founder arriba
  subido `delta` px, pista de b-roll abajo con costura difuminada (receta de `split-cuerpo-merge-encuadre-subs`),
  planos re-temporizados a la voz desde `<edit>/split.json`; fuera de la ventana `split`, pantalla completa.
- **`scripts/componer/subs_zona.py <edit/> <desde> <hasta> <y>`** (2026-09-24) — mueve el `\pos` de los subs de
  una ventana de tiempo en el `master.ass` y re-quema (el CTA a pantalla completa de una toma continua).
- ⛔ **`hook_pip_founder.py` DERIVA el `mv` del MODO — no se elige a mano** (2026-09-25, regla dura
  de Leandro: el sub jamás sobre cabeza/cuello; persona sin achicar → ABAJO, persona achicada →
  CENTRADO). Al escribir `<pip>/job.json` también escribe `<pip>/zonas_sub.json` =
  `[[t0,t1,y], …]` con `y` por tramo (`Y_POR_MODO`: `"pip"` → **960** centrado en pantalla ·
  `"full"`/`"orig"` → **1400** abajo del cuello). Después de `subs.py <pip>/job.json`, correr
  **`scripts/componer/aplicar_zonas_pip.py <pip>`** (aplica TODAS las zonas en un pase y re-quema
  UNA vez — el equivalente en lote de llamar `subs_zona.py` una vez por tramo). Sin este paso el
  sub queda al `mv` global del `compose.json` (890, el default del cuerpo/split) que en los
  tramos `full`/`orig` cae sobre la cara. `IMPREVISTOS.md` §2.
- ⭐ **`scripts/componer/rearmar_hook_founder.py <adhN> [--salida <mp4>] [--entregar]`** (2026-09-27) —
  UN comando que rearma un hook de FOUNDER ALEJO COMPLETO (hook+cuerpo+música+fx) corriendo LA
  CADENA FIJA de una: `subs.py` (master.ass fresco) → `alinear_modos_a_subs.py` → `hook_pip_founder.py`
  → `subs.py` → `aplicar_zonas_pip.py` → (si hay `cards.json`) `aplicar_cards_reales.py` → concat con
  `CUERPO-CTA-ALEJO-split.mp4` (`setsar=1`, re-encode) → música (réplica de `build.py::music_mux`,
  con reintento automático de `-shortest` si la duración no matchea la vigente — se mide, se graba el
  que funciona en `compose.json["musica_shortest"]`, no se adivina) → `fx_pass.py --solo-apertura
  --apertura-sfx Ding.WAV`. Controles obligatorios antes de entregar: `sub_vs_cabeza_pip.py` verde,
  `cuadro_intruso.py --luz <cambios de modo>,<dur hook>` en 0, duración del STREAM DE VIDEO idéntica a
  la entrega vigente (si existe) y LUFS integrado ≈ −14,5. Backups automáticos: `pip/final.mp4` antes
  de regenerar y (sólo con `--entregar`) la entrega vigente a `FINAL CLAUDE/_BACKUP-PRE-REARMADO-<ts>/`
  antes de sobrescribir. Sin `--entregar` escribe en `--salida` y NO TOCA `FINAL CLAUDE`. Nació de la
  auditoría 27-09: rearmar 5 hooks a mano costó 229 pasos/61 M tokens y las cards de lejo1 se
  perdieron dos veces por olvidar `aplicar_cards_reales.py` después de re-quemar subs — acá es un
  paso fijo de la cadena, nunca opcional a la memoria. Los parámetros de música (`musica`,
  `musica_lufs`, `musica_shortest`) viven EXPLÍCITOS en `compose.json` de cada `adhN` (no en
  memoria/`_HISTORIAL.md`); si `musica` falta, el script corta y pide completarlo. Validado 27-09
  contra la entrega vigente de lejo1 (cards incluidas, 64,367 s) y lejo4 (64,500 s): duración, subs
  vs cabeza, cuadro intruso y LUFS, los cuatro idénticos. `IMPREVISTOS.md` (fila del `-shortest`
  que no truncaba parejo, y de las cards que se perdían).
- **`build.py` · `min_recorte`** (job o take, 2026-09-24) — descarta recortes internos más cortos que eso
  (toma continua: evita los saltos de cara de 50-120 ms). Default 0.
- **`scripts/componer/remap_compose.py <edit/>`** (2026-09-23) — tras re-correr el build, lleva los
  tiempos de `compose.json` al timeline nuevo (guardar antes `timeline.json` en `_compose/timeline_prev.json`).
- **`scripts/componer/quitar_tramo.py <PROYECTO> <adN> <toma> <t0> <t1> [--dry] [--reemplazar] [--desde PASO] [--contra EDIT]`**
  (2026-10-02, fila C2 del ledger) — «sacar un tramo de una toma» de una pieza FOUNDER YA compuesta en UN comando
  (t0/t1 = segundos del CLIP; el tramo lo propone `verificar/intentos_repetidos.py`): respaldo `edit/_old/pre-quitar-<ts>/` →
  `removed` en el job (sin `--rehacer-job`) → `build.py` directo + qa_build → si las palabras junto al corte no siguen el guión,
  re-transcribe la ventana del spine y parcha el transcript → corrimiento en cuadros (mapa clip↔salida de `timeline.json`) y
  re-ubica compose/split(+planos)/zooms/_broll_extra/`--cuts` (matte NO se rehace: PSNR de pip_src contra el video nuevo) →
  marco_pip → split_founder + empalme → zoom_tramos → FV4 → ugc_dinamico → `editar.py --desde subs`. `--dry` imprime el plan;
  avisa (no decide) lo que cae DENTRO del tramo. No cubre: split o PIP con matte que CRUZAN el tramo, dos tramos, VO/animado.
  ⭐ **08-10 (R4-MADRE ad2, extendido):** (1) `split.json` NUEVO (`planos` absolutos con `modo`, sin clave `split`): cada plano/placa se
  mueve/recorta por su t0/t1 (si arranca dentro del tramo, `in` avanza) + `split_modos.json` + `_hablante.json`. (2) Pantalla verde
  CENTRADA que CONTIENE el tramo y pieza SIN `compose.json` (plan manual `_compose/recomp_plan.json`): recorta de frente y alfa los
  MISMOS cuadros (`mat/<w>q_frente|alfa.mp4`, el matte NO se rehace), re-mapea fondos/t1/`ventana_cuadro0` de las demás verdes y
  re-compone SÓLO esa ventana (fondos cover + frente/alfa; verificado PSNR 38,5 dB contra el compuesto entregado); el resto sale del
  `av_nosubs_sin_zoom.mp4` ENTREGADO (1.er respaldo `pre-quitar-*`) corrido −N cuadros, audio del build nuevo. Esquina que contiene el
  tramo → `die`. (3) `--fondos <json>` = lista `[{clip,in,t0,t1,vel?}]` (tiempos de la salida NUEVA, ≤3 s c/u) que REEMPLAZA los fondos de
  esa verde y sincroniza `_broll_extra.json` (p. ej. regla «croma centrado = 3D/frasco»). `--base-cuadros A-B[,C-D]` = cuadros de la
  salida nueva que salen de la base sin b-roll (el snap pide a-roll donde el compuesto viejo tenía b-roll). Remapea también
  `job.cortes_forzados`/`mv_zonas` y saca `OMP_NUM_THREADS` del ENV antes del cierre (`nproc` → Remotion creía 1 núcleo).
  Orden en una pieza sin compose.json: dry → corrida (hasta `compuesto` falla si el snap pide cambios) → `snap_broll_cortes --aplicar`
  → `--desde compuesto [--base-cuadros …]` → restaurar `mv_zonas` afinados → `--desde cierre`.
- 🎵 **`scripts/musica/`** (2026-09-24, Leandro: la música se CLAVA según el guión):
  · **`analizar_musica.py`** — ficha por pista en `MUSIC/monton/_analisis/`: beats, compases (el 1),
    secciones, energía, tonalidad (⚠ floja, conf ~0,6) y rasgos del ánimo (pulso, percusión, brillo).
  · **`elegir_musica.py <TANDA> [--escribir]`** — (4) reparto ÓPTIMO 1:1 pista↔pieza cruzando el
    **tono** de la pieza (`"tono"` en `_edicion.json`, o inferido de la matriz) con el **ánimo** de la
    pista (`MUSIC/monton/_animo.json`, etiqueta de Leandro, MANDA; sin ella se estima). Tonos:
    emotiva · calida · seria · alegre · energica.
  · **`cortes_al_compas.py <TANDA> <pieza> [--ajustar]`** — (1) EL BEAT ES LA REFERENCIA (Leandro
    26-09, pisa «orden y sorpresa» del 24-09): todo corte sobre el beat (±40 ms), estructurales siempre;
    pocas JUGADAS a propósito (40-160 ms antes/después, ~1 de 5, nunca dos seguidas); «libre» = desenganche.
    ⛔ <60 % en beat · ⛔ >25 % jugadas. Corre solo en `editar.py … qa_final`. `--ajustar` sólo con compose.json.
    `--ajustar` corrige `compose.json` moviendo bordes ≤100 ms (y las luces con su corte).
  · **`musica_sin_aroll_ref.py <TANDA> <ref> [--db -45] [--fade 0.15] [--tramos a-b,…]`** (Python312, 05-10 R70-ad5) — la pista extraída de la ref con sus planos A-ROLL (auditoría, columna «quien») bajados −45 dB → `MUSIC/referencias/<T>-<ref>-sin-aroll.wav`. ⛔ Obligatoria en réplicas cuya ref tiene a-roll: la pista cruda trae la VOZ de la ref (R70-G5 0-4 s −13,8 LUFS) y además falsea su LUFS. `--tramos` cuando la auditoría no marca el a-roll (R70-G4 plano 1).
  · **`musica_referencias.py <Downloads/RNN> [--mapa adN=jjM,…] [--identificar]`** (en `.venv-voz`) — PASO
    FIJO de renovada réplica (Leandro 30-09): por cada `_referencias/*`, mide si tiene música (AST, clase
    «Music» ≥ 0,30 por tramo de 10 s sobre la pista sin voz — el VOLUMEN miente: jj1 −26 LUFS era ruido;
    < 50 % de tramos = «⚠ PARCIAL», preguntar), la aísla a `MUSIC/referencias/RNN-<ref>.wav` y escribe `_referencias/_musica.json` (pieza N ←
    ref N). `editar.py` lo lee (pieza sin `"music"` propio → ésa) y avisa `!! MÚSICA` si falta o no coincide.
  · **`identificar_musica.py <video|audio> [--json f] [--guardar-musica DIR]`** (en `.venv-voz`) — QUÉ
    CANCIÓN suena de fondo (anuncio de la competencia, referencia): saca la voz (Mel-RoFormer `voz`), parte
    la música en ventanas de 12 s cada 6 s, consulta cada una en Shazam (`shazamio`, gratis, sin clave) y
    VOTA (un SFX arruina una ventana, no el resultado); si no da, repite con la mezcla. Por default sólo
    los primeros 45 s y corta con 3 ventanas coincidentes (`--completo` = todo). Sin tramos «Music» (AST)
    = «SIN MÚSICA»; 1 sola ventana de Shazam = «DUDOSO». Verificado 30-09:
    FOUNDER-R2-GON-ad4 → «Sax groove — Ricky milez» 10/10 = `Lounge Sax Groove.WAV` del job. El aviso de
    CUDA 13/cublas al separar es ruido (separa igual, ~6 s por minuto).
- `scripts/banco/indexar_gemma_local.py [--motor hf|llama] [--limite N] [--perfil] [--rehacer-local] [--soft 280]` (07-10): describe
    los clips sin descripción con Gemma-4-E4B local. `--motor hf` (default hoy) = cargador casero int8; `--motor llama` = llama-server
    Vulkan (GGUF Q4_K_M + mmproj-F16 de `unsloth/gemma-4-E4B-it-GGUF`, puerto 8098, 1 servidor por corrida, log
    `analisis/auditoria-broll/_llama_server.log`). Falta bajar el GGUF (6 GB) y medir; ver IMPREVISTOS «indexar_gemma_local llama».
- `scripts/banco/armar_publicar_banco.py <TANDA> [--publicar]` (04-10, Leandro): al TERMINAR una renovada, arma
    `Downloads/<TANDA>/_publicar_banco.json` solo (b-roll GENERADOS que usan los armados de cada pieza → carpeta
    del banco por el nombre, render 3D → `3d`; fuera: a-roll que habla, placas/endcards, derivados, lo ya del
    banco) y con `--publicar` corre `publicar.py` (copia + ledger con TODOS los configs de la pieza + índice
    Gemini) + `indexar_local.py --clips … --consolidar` + `resumen_banco.py`. R68: 66 clips, 7 piezas al ledger.
- `scripts/banco/stock_video.py "<búsqueda en inglés>" <carpeta> [--fuente pexels|mixkit|ambas] [--n 6] [--sin-describir] [--pesados]` · `--adoptar <carpeta>/<archivo>.mp4 [--nombre X]` · `--describir <carpeta>` (07-10 noche, MADRE ad1: «flores»/«perfume»): b-roll de STOCK gratis (Pexels videos = firecrawl a `pexels.com/search/videos/<q>/?orientation=portrait` + `/download/video/<id>/` (UHD 60 fps, 15-40 MB); Mixkit = firecrawl a `mixkit.co/free-stock-video/discover/<q>/` + `assets.mixkit.co/videos/<id>/<id>-720.mp4`, casi todo horizontal). Deja `<fuente>_<id>.mp4` + `.json` (URL de origen, licencia, título de la página, formato) + `_candidatos.md`; la descripción es Gemma local (`leer_frames --local`, 1 cuadro central) y si la GPU no tiene ~6 GB queda vacía → se elige por el título de la página. `--adoptar` normaliza a 720x1280/24 fps/mudo y copia a `BANCO CLIPS MENTRA LABS/stock/` con su `.json`; origen de ledger «stock-pexels»/«stock-mixkit». Descarga con `curl` (urllib falla con «certificate has expired»).
- `scripts/banco/banco_para_doc.py <T> [--piezas 3,4] [--n 3] [--libres] [--aplicar]` (04-10, Leandro: banco en los
    docs, sin repetir, nunca <7 s, ≤24 %; `--alternativa` = regla ALTERNATIVA 04-10: >9 s todo banco, ≤25 % de (video−9 s) por
    origen, criterio en `_banco/decisiones-alternativa.json`, propuesta en `propuesta-alternativa.json`): por plano de b-roll, t0/dur estimados, candidatos LIBRES (SigLIP + descripción
    + estilo + filtros) y BANCO genéricos («BANCO (sin prompt)») con el clip ya usado; criterio en `_banco/decisiones.json`
    (ruta o {generar}); `--aplicar` re-valida, backup, spec + ledger. Luego armar_bloques + PDF. Corrección 04-10:
    pool = todo el banco indexado (repetir entre videos SÍ); en la pieza 1 clip por video de ORIGEN; tabla con prompt
    nuestro + descripción + prompt ORIGINAL del clip (CASI IDÉNTICO o se genera). `--solo-libres` = versión estricta.
- `scripts/banco/prompt_origen.py [R68 R69 …|--resumen]` (04-10): mapa clip del banco → PROMPT DE ORIGEN en
    `BANCO CLIPS MENTRA LABS/_PROMPT_ORIGEN.json` ({tanda, pieza, plano, prompt_imagen/video, ref_tramo, confianza
    alta/media/baja/ninguna}); liga archivo↔plano por id del nombre, `pNN_`, nº del nombre (R67-c6) o asignación óptima de
    `armar_storyboard`; R65-ad1 = clips reusados del banco (sin prompt). `banco_para_doc._prompt_original` lo lee primero y
    suma `lexp` (prompt nuestro vs origen) al puntaje. Enganche futuro: `publicar.py`/`armar_publicar_banco.py --publicar`
    llaman `prompt_origen.construir([T])` tras copiar (sin tocar publicar.py hoy: correr `python scripts/banco/prompt_origen.py <T>`).
- `scripts/banco/banco_tomas.py <T> --agregar [--sin-miniaturas] · --forma <polvo|gotero|gotero_agua|frasco> [--marca M]
    [--resumen] [--animado] [--json] · --resumen`
    (16-11, desde H77): BANCO DE TOMAS UGC en `Downloads/BANCO-TOMAS/` (`tomas.json` · `BANCO-TOMAS.md` agrupado por acción,
    miniatura ffmpeg a mitad del clip + cuadro de la ref · `miniaturas/`). Cada toma = un a-roll sobre SU madre con el prompt EXACTO
    enviado (madre + a-roll, de `_flow/extension/`), modelo/modo/dur/fonemas/adjuntos (cola), encuadre/sexo/edad (PLANOS), qué clip
    ENTRÓ (md5 de `ad*/` contra `_flow/bajadas`; viejo/ = reemplazada, viejo/no_usadas/ = alternativa), estado probada /
    con_cuidado / no_salio, CLAVES que la hicieron salir y PLANTILLA con {PRODUCTO} {ETIQUETA} {BEBIDA} {AVATAR} {LUGAR}
    {AUDIOLINE} + madre desde cero (adjunta 1 = avatar, 2 = producto). «sigue» = continuación de la toma; animado en sección aparte.
    Lo que el disco no dice (por qué falló, clips recortados a mano, marcadores) → `Downloads/BANCO-TOMAS/_notas/<T>.json`
    (copiar `_notas/H77.json`). FORMA: universal / adaptable (variante = PROPUESTA `no_probada`) / solo_su_forma / vaso en la
    acción = sólo marcas con `se_diluye` (vaso accesorio → ⚪ sin vaso); `clasificar()` = ofrecidas + excluidas con motivo; rellenos
    Mentra (etiqueta_mentra) y frasco genérico. Desde cero: `--forma gotero` → 🟢 → plantilla → armar_bloques/cola. Test:
    `scripts/verificar/test_banco_tomas.py`. Regla: PROMPTS-E-IMAGENES § BANCO DE TOMAS.
- `scripts/verificar/tamano_texto.py <entregable> <ref> [--ignorar regex]` (04-10): OCR del alto de cada línea de
    texto de edición contra la referencia; rojo < 85 % de la ref o < 46 px. Descarta la etiqueta del frasco.
- `scripts/componer/cartel_auto.py <T> <p> [--aplicar]` (04-10): elige fs/renglones/y del cartel solo (tamaño ≥ ref,
    espacio libre medido, sin tapar cabeza/subs). `scripts/entregar.py <T> <p> musica|vo|final|muestra [--seg N]`
    (04-10): archivo a Descargas con nombre fijo + duración medida.
- `scripts/verificar/voz_recortada.py <T> <p>` (04-10): ¿el motor de VO recortó VOZ? (bordes del recorte con voz
    > −46 dBFS y espectro de voz); corre en `qa_build` de las piezas con `storyboard.json`.
- `scripts/musica/alinear_cancion_ref.py <musica_ref> <cancion> --intro N --salida X` (04-10): velocidad (tempo y
    tónica) + punto de la canción completa que usa la ref, y arma ref[0:intro] + la canción a esa velocidad.
- `scripts/componer/cartel_chat.py <in.mp4> <out.mp4> <items.json> [--fs 56] [--png-dir D]` (04-10, R69-c2): carteles
    TIPO CHAT — caja blanca con ✅ verde dibujado (`texto_pantalla` no dibuja emoji) y «Sin …» en caja roja plana; items
    `{texto, tipo: check|sin, desde, hasta, y}`; imprime la caja de cada uno para medir contra `capa_vs_persona`.
    Va sobre `edit/final_txt.mp4` entre `editar --hasta cartel` y `--desde fx`.

- `scripts/componer/prefijo_sufijo.py <T> <p> [--musica|--aplicar]` (04-10, R69-ad4) — ANTEPONE un plano mudo con SFX (p. ej. doctor + pitido de tinnitus) y POSPONE una placa (endcard reciclado) a un a-roll ya subtitulado; corre `timeline.json`/`master.ass`; config `edit/prefijo_sufijo.json`. Orden en el docstring. Sin ejercitar de punta a punta (la pieza quedó frenada por un clip con audio cortado). **05-10 (R70 ad2/ad4/ad5): generalizado** — `pre` y `post` opcionales, `sfx` opcional, nivel propio de música por tramo mudo (`pre.musica_lufs` / `post.musica_lufs`), `post.musica: true` = la pista sigue donde la dejó el a-roll con degradé (`post.fade`); idempotencia por la CLAVE `prefijo_s` (con pre ausente vale 0). Un tramo de varios planos con carteles se arma antes con `slideshow_sin_voz.py` sin música y entra como un solo clip. Probado con clips sintéticos (3 casos, duración exacta, −21 LUFS medidos en los tramos mudos).

- **Flow automatizado (`scripts/flow/`, 04-10, etapa 1: sin sesión de Google todavía; plan `~/.claude/plans/glimmering-frolicking-locket.md`).** Perfil propio `~/.flow_perfil` (Chrome real) o `~/.flow_perfil_camoufox`; `_comun.py` los abre y detecta sesión por cookies. Python312 con `PYTHONUTF8=1`.
  - `scripts/flow/cupos_flow.py <T> ver|pausa <p>` · `cerrar <p> <adN> <bK> "<motivo>"` (11-11, al repo 12-11) — cupo de video POR PESTAÑA desde la bitácora (en curso = PEGAR sin LISTO; ×2 si ≤14, ×1 si ≤15, pausa a los 21); reparto en `<T>/_flow/_pestanas.json`, estado al lado. Reemplaza las copias por tanda del scratchpad (`_viejos/cupos_flow_h72|h73|h29.py`); test de paridad `scripts/verificar/test_cupos_flow.py`. Uso: `PROCEDIMIENTO-FLOW-CHROME.md` §3d.
  - `scripts/flow/portapapeles.py tomar|soltar <p>` · `frenar <p> "<aviso>"` (11-11, al repo 12-11) — turno del portapapeles entre pestañas (vence a los 75 s) y FRENO de todas (`scripts/flow/_FRENO-FLOW.txt`, lo levanta `seguir_flow.py`). Test `scripts/verificar/test_freno_flow.py`.
  - `scripts/flow/vigilar_bajadas.py <T> --doc <md> [--x1 ad1] [--estado]` (12-11) — lo que falta bajar de cada pieza, sacado del DOC con `asistido_flow.unidades` (a-roll `ad<N>-b<K>-1/-2`, b-roll `ad<N>-B<K>`, en cualquier `bajadas-*`); sin `--estado` TERMINA al completarse una pieza (dispara «editar a medida que baja»; avisadas en `<T>/_flow/_avisadas.txt`). Reemplaza las copias `vigilar_bajadas_h73/_h29` con tabla a mano (`_viejos/`). Test `scripts/verificar/test_vigilar_bajadas.py`.
  - `scripts/flow/desempacar_aroll.py <T> <N> [--doc <md>] [--aplicar]` (10-11 · 12-11 H74) — a-roll bajado de Flow → `adN/<id>__vK.mp4`: zips «Descargar lote» `zips/ad<N>-b<K>[-sufijo].zip` + sueltos `aroll/ad<N>-b<K>-<j>.mp4`; bK → bloque por el AUDIOLINE del doc contra «lo que dice» de `_CLIPS.md` (ids `flow_ids.ids_bloques`). 12-11: zip con sufijo (`-descarga (2)`) = mismo bK · zip y sueltos con los MISMOS bytes se extraen UNA vez (también en seco: sin `__v3/__v4`) · bloque de una palabra («Todo.») = palabra entera al arranque · dualcast (`Audioline: hombre … : "…"`) desde la 1.ª comilla. Los originales quedan en `bajadas-*`. Test `scripts/verificar/test_bajadas_a_pieza.py`. Uso: `PROCEDIMIENTO-FLOW-CHROME.md` §4.
  - `scripts/flow/ordenar_ads.py <T…> [--doc <md>] [--aplicar]` (07-11 · 12-11 H74) — carpeta por ad + `_CLIPS.md` (`_RECETAS.md`). 12-11: ⛔ COPIA (nunca mueve: `vigilar_bajadas` cuenta `bajadas-*`) el b-roll suelto `_flow/bajadas-*/broll/ad<N>-B<K>[-j].mp4` → `adN/<id>.mp4` (`-j` → `adN/_variantes/<id>__v<j>.mp4`), id = B-ROLL K del PDF, SÓLO si el doc de Flow (`--doc`, default `<T>/_flow/<t>.md`) numera el b-roll de esa pieza igual que el PDF (`numera_igual`; H29: doc 21 vs PDF 20 → a mano); idéntico ya en el ad/`_variantes`/`b-roll` → no copia; OTRO con ese nombre → avisa y no toca · cuenta los CLIPS MUDOS del text-stack (`c<N>-01…` = `id_faceless`, = Flow B1…) · `hoja` busca el a-roll con `ids_bloques` (= desempacar/mapear_pieza; etiqueta repetida ya no queda «FALTA»). Test `scripts/verificar/test_bajadas_a_pieza.py`.
  - `scripts/flow/BRIEF-FLOW-COMUN.md` (12-11) — reglas de TODA pestaña de Flow con Claude in Chrome (portapapeles, cupos, freno, ajustes, capturas, prohibido). Lo de la tanda va en `<T>/_flow/brief-<t>.md` y cada agente recibe un brief corto `brief-<t>-pN.md` que apunta a los dos. Nunca más un brief común copiado por tanda.
  - `scripts/flow/brief_tanda_flow.py <T> --doc <md> [--doc …] [--x1 ad1] [--out <brief.md> [--pisar]]` (12-11) — el `brief-<t>.md` de la tanda (madres/derivadas con qué adjuntar y cómo renombrar, Iniciar de cada bloque a-roll, adjuntos de cada b-roll y clip mudo) armado DESDE EL DOC con `asistido_flow.unidades(sec, con_ctx=True)`; la parte fija es `scripts/flow/BRIEF-TANDA-PLANTILLA.md`; sin `--out` imprime, con `--out` no pisa uno existente salvo `--pisar` (respaldo a `_viejos/`). Lo que lee: la línea `_adjuntá: … → renombrar «…»_` que pone `scripts/pdf/avatar_a_adjuntar.adjuntos_flow` desde el SPEC (`avatar`, `avatares`, `sin_frasco`, b-roll `adjuntar`; gate `revisar_spec`: grave desde H75). Pestañas, criterio y endcard los agrega el coordinador abajo. Reemplaza las tablas a mano de `brief-h74.md`. Tests `scripts/verificar/test_brief_tanda_flow.py` (paridad con brief-h74) y `test_doc_flow_adjuntos.py`.
  - `scripts/flow/cola.py <T> [--piezas c5,c6] [--faltantes] [--seco]` (04-10) — 0 Claude: deriva `Downloads/<T>/_flow/cola.json` del doc de la tanda (`_bloques-*.json` + `*-avatar-bloques.md` + `_raw/broll-planos.json` + `armar_storyboard.plan_de` para faceless): un ítem por imagen/a-roll/b-roll/imagen_fija con `{id, pieza, carpeta, tipo, prompt_imagen, derivada_de, prompt_video, audioline, relleno, depende_de, destino, fonemas, aviso}`; saltea BANCO («BANCO, no se genera» / `banco` del json → clave aparte `banco`, con aviso si no está en disco) y «= el mismo clip que el NN»; a-roll > 115 fonemas lleva `aviso` («no entra en 8 s»). `--faltantes` cruza con el disco: nombre = id → asignador de `armar_storyboard` (b-roll) → `mapear_pieza --ver` (a-roll: FALTA / FINAL CORTADO; sin transcript `aviso: "sin verificar en disco"`); las imágenes madre entran si un dependiente entra. Ids en `scripts/flow/flow_ids.py` (a-roll `c3-DOLOR-1-2` · faceless `c1-03` · b-roll del doc su `id` · imagen `c3-IMG-MedicaPip`). Carpeta de la pieza: `_edicion.json` (`n`) → `cN`/`adN` existente → `adN`.
  - **Nombre = id** (04-10): un archivo que se llama EXACTAMENTE `<id>` o `<id>__vK` se asigna directo a su plano/bloque, antes del heurístico — `armar_storyboard.asignar_archivos(clips, archivos, ids=…)` (b-roll faceless) y `mapear_pieza.py` (a-roll, imprime «~ NOMBRE = ID»). Los archivos viejos siguen por el heurístico (salida idéntica: R69 c2/ad1 `--seco` y ad3 `--ver`, mismo md5 antes y después).
  - `scripts/flow/login.py [--camoufox] [--verificar]` — abre Flow y espera hasta 15 min a que Leandro inicie sesión (una sola vez); cierra guardando el perfil. Sale 0 con sesión. `--camoufox` si Google dice «este navegador no es seguro» (puede pedir `python -m camoufox fetch` la 1.ª vez).
  - `scripts/flow/descubrir.py --pantalla <nombre> [--url U] [--click "texto"…] [--pausa-manual] [--camoufox]` — con sesión, vuelca EN TEXTO (aria_snapshot + inventario de botones/inputs con role/name/aria-label/data-*/css) a `scripts/flow/_descubrimiento/<fecha>-<pantalla>.txt` (≤300 líneas). Insumo para llenar `selectores.json`.
  - `scripts/flow/flow_runner.py <T|ruta> [--seco] [--max 2] [--piezas c5,c6] [--ids …] [--reintentar-fallos] [--camoufox] [--verbose]` — lee `Downloads/<T>/_flow/cola.json`, mantiene `_flow/estado.json` (pendiente→generando→bajado→elegido|fallo), respeta `depende_de`, reanuda sin duplicar, reintento ×2, variantes a `<carpeta>/_variantes/<id>__vK.ext`, log `_logs/flow.log`. `--seco` = plan por olas sin navegador ni escritura. Selectores y tiempos en `selectores.json` (24 de 25 «POR_DESCUBRIR»: el runner PARA con aviso si pisa uno).
  - `scripts/flow/elegir.py <T> [--id X] [--seco] [-v]` (04-10) — 0 Claude / 0 Gemini: procesa lo `bajado` de `_flow/estado.json`, elige la mejor variante y la copia a `destino` (estado `elegido` + `puntajes`) o la deja en `fallo` + `motivo` (+ `"regenerar": true` si `intentos` < 3). **a-roll:** Whisper medium (`transcribir.transcribir`, caché en `_variantes/_trans/`) + similitud ≥0,85 vs `audioline` (norm de `qa_clips_generados`) + FINAL CORTADO (control de `mapear_pieza`) + acento + cadencia como desempate. **b-roll:** `freezedetect` > 0,5 s + Gemma local en 3 cuadros (¿se ve el sujeto del prompt, ≤12 palabras? · texto superpuesto ≥2/3 descarta · pipeta/gotero en la boca ≥1 descarta). **imagen:** Gemma vs prompt (+ etiqueta si nombra Mentra). Whisper y Gemma se cargan 1 vez, dentro de `gpu_lock`, con reintento por OOM. Probado 04-10 con un caso falso (audio cortado → fallo; el clip que dice la OFERTA gana; b-roll e imagen que coinciden ganan): ~50 s para 4 ítems.
  - `scripts/flow/generar.py <T> [--piezas c5,c6] [--max N] [--seco] [--sin-elegir] [-v]` (04-10, punto 5) — EL comando: `cola --faltantes` → `login --verificar` (sin sesión corta con `python scripts/flow/login.py`, rc 4) → `flow_runner --max N` → `elegir` → los `fallo`+`regenerar:true` vuelven a `pendiente` (el runner los resetea al arrancar) y se repiten 3-4 hasta 2 vueltas MÁS → resumen de una pantalla por pieza (elegidos/fallos con motivo/banco/avisos) → `cola_actualizar.py` sólo si algún ítem cambió → SIN aviso de Windows (⛔ nunca globo de PowerShell ni `msg`: Leandro no quiere ventanas; el resumen queda en consola y en el log). Silencioso: todo a `Downloads/<T>/_logs/flow.log` (`-v` lo vuelca). Runner rc 3 / «POR_DESCUBRIR» → «PARADO: falta la etapa 2 (descubrimiento)» (rc 3). `--seco` = cola + `runner --seco` condensado a una línea por pieza y ola, sin navegador/login/elegir; ⚠ escribe `_flow/cola.json` (el runner lo necesita). Salidas: 0 todo elegido · 1 quedan fallos/pendientes · 2 un paso se cayó · 3 etapa 2 · 4 sin sesión.
- ⭐ **`scripts/banco/plan_broll.py <proy> <pieza> [--tramos | --libres <carpeta> | --plan <ruta> | --aplicar]`** (07/08-10, mejora 1) — PLAN DE B-ROLL del coordinador para cutaways full (FOUNDER): `--tramos` = habla partida en bordes (`tramos_minipausa.bordes`: minipausa · corte · oración) con marcas PITIDO/VÍA/TENSIÓN · `--libres` = clips no usados (ledger del proyecto + los de la cabecera de `_BROLL-USADOS.md`) y no endcard, SIN/CON persona · sin flag = valida `<pieza>/_PLAN-BROLL.json` (texto anclado → `t0/t1` dentro del borde; corte de toma cubierto ±2 cuadros; borde compartido = mismo instante): tope 3 s · borde en voz · solape · repetido · endcard · NO_EXISTE (no declarables) + USADO por clip · ≥70 % sin persona · sublingual · pitido 1.ª/2.ª (nombre o descripción) · último frasco real · >5 s de Gonza (declarables) + avisos (>2,5 s, <0,8 s, seguidos parecidos, tensión, persona vs índice, texto en cuadro, clip corto) · `--aplicar` = `edit/split.json` (backup) + ficha § PLAN DE B-ROLL + filas de `_BROLL-USADOS.md` + chequeo `snap_broll_cortes`. Probado en seco sobre R4-ANG ad6 (0 rojos, 11 clips, 73 % sin persona).
- `scripts/banco/elegir_broll.py "<frase>" [--oracion "…"] [--sexo M|F --edad N] [--sin-persona] [--excluir a,b] [--ledger <proyecto>] [-n 3] [--json] [--sin-rerank] [--siglip] [--forzar] [--api]` (07-10, «los b-rolls no pegan»; **rerank LOCAL desde 07-10**: usa el llama-server vivo en :8098 o arranca uno propio con `gpu_lock` y lo cierra sólo si lo arrancó él; ~10 s/frase con el indexado en marcha; `--api` = camino viejo; si lo local falla cae a la API y lo dice; caché con el modelo en la clave; para varias frases desde código, `rerank_lote(items)` arranca el servidor UNA vez) — ELIGE el clip del banco para una frase: tensión (retención → «SIN B-ROLL») → candidatos léxicos en español (descripción+acción+sirve_para+tags+nombre, sinónimos de la casa, IDF) → filtros duros (cuarentena · ENDCARD/oferta siempre (`banco_para_doc.es_oferta`) · texto visible/OCR · noche/exterior · ingrediente nombrado = sólo clips REALES que lo nombran · sexo/edad ±12 · sin persona · ya usado por `--ledger`/`--excluir`) → rerank Gemma `gemma-4-26b-a4b-it` por API (0 Claude; caché `analisis/auditoria-broll/_cache_rerank.json`; lento, 1-90 s; si la API falla cae al léxico y lo dice) → 3 clips o «SIN B-ROLL». Recarga los índices en cada corrida; sin GPU.
  - ⭐ (07-10, tarde) `elegir_broll.py` también: `--anterior <clip>` (clips SEGUIDOS cuentan algo distinto: baja a los parecidos y se lo dice a Gemma) · `INTENCIONES` = criterio de Leandro por TIPO de frase (sublingual → `sublingual/` sin ugc OBLIGATORIO · síntoma → persona viviéndolo · resultado → transformación · negación/característica → componente 3D, beneficio, natural o producto · beneficio de uso → frasco/sublingual · ingredientes → el de ese ingrediente; «sólo real» SÓLO plantas ginkgo/melisa) · `cuarentena_efectiva()` (levanta motivos desmentidos: 295 → 181) · la ETIQUETA del frasco no es «texto visible» (147 → 41) · nombre del archivo traducido EN→ES + prompt de Veo de origen como texto · ignora clips que ya no existen en disco (`_DESCARTADOS/`).
- `scripts/banco/supervisor_indexado.py [--motor hf|llama] [--max-vueltas 60]` (07-10) — corre `indexar_gemma_local.py` SIN PARAR en background hasta «NADA PENDIENTE»: respeta `analisis/auditoria-broll/_PAUSA`, se aparta solo si OTRA sesión usa la GPU (editar.py, matte, transcribir, remotion, cierre…) y vuelve tras 5 min sin ellos, relanza tras OOM a los 15 s, mata el `llama-server` huérfano. Reemplaza el bucle de bash a mano.
- `scripts/sistema/liberar_disco.py [--necesito GB] [--aplicar temp|pip|hf-sin-uso]` (07-10) — espacio en C:, pagefile (crece solo bajo presión de RAM/VRAM; lo achica reiniciar), Temp > 2 días, caché de pip y modelos de Hugging Face que ningún script nombra; `--necesito` dice si entra dejando 2 GB; borra SÓLO con `--aplicar` (con OK de Leandro).
- `editar.py` (07-10): **candado por pieza** `<pieza>/edit/_EN_USO.lock` — otro proceso vivo con la misma pieza = no corre (salida 4, dice quién y desde cuándo); candado de un proceso muerto se pisa; un editar.py lanzado por otro hereda (`EDITAR_CANDADO_PID`); `--forzar-candado` sólo a pedido.
- `scripts/estado/actividad_proyecto.py <proy>… [--min 15]` (07-10) — ¿otra sesión está trabajando AHORA en el proyecto? Escrituras por pieza en los últimos N min + procesos vivos que lo nombran → `LIBRE` (0) / `OCUPADO` (1). Correrlo antes de lanzar agentes de corrección sobre algo ya entregado.
- `scripts/banco/elegir_lote.py <auditoria.json> <id>… [--sexo F --edad 62] [--out …] [--api] [--sin-ledger]` (07-10) — corre `elegir_broll` sobre varias filas de una auditoría con UN servidor de Gemma local para el lote; arma solo `--oracion`, `--anterior` (fila previa de la misma pieza) y `--ledger` (proyecto). `--sin-ledger` = para EVALUAR (si no, los clips del video salen «ya usado»).
- `scripts/verificar/eval_elegir_broll.py <auditoria.json> <dir feedback> [--correr] [--api]` (07-10) — mide el elegidor contra el feedback MANUAL de Leandro (página de auditoría, colección `feedback` bajada con ArtifactData `list` + `out_dir`): MALO REPETIDO (objetivo 0) · ACIERTO (el aprobado en top 3) · MEJOR SERÍA en top 3 · SIN B-ROLL.
- `scripts/verificar/pagina_auditoria_broll.py <auditoria.json>` + plantilla `pagina_auditoria_broll.html` (07-10) — página de feedback (Artifact con `db`): tarjeta por b-roll con cuadro, frase, clip, descripción del sistema y botones PEGA / NO PEGA / DUDOSO · ¿descripción bien? · motivos · «mejor sería». Re-generar y republicar al MISMO archivo: las respuestas viven en la base. R4: https://claude.ai/artifact/KRb3MHqBZnchhQeAYxtM5P
- `scripts/comun/llama_local.py` (07-10) — Gemma LOCAL de TEXTO por llama-server (llama.cpp Vulkan, Gemma-4-E4B Q4_K_M, sin mmproj): `viva()` · `servidor()` (context manager: usa el vivo en :8098 sin tocarlo; si no hay, `gpu_lock` + arranca + cierra sólo el propio) · `consultar(prompt, json_obj=True)` → (texto, tok_prompt, tok_salida), temperature 0. Lo usa `elegir_broll.py`. `indexar_gemma_local.py` conserva su propio arranque (con mmproj/imagen), sin cambios.
- `scripts/banco/clip_info.py [--buscar] [--carpeta oido] [--solo-elegibles] [--max N] [--desc N] <trozo…|palabra…>` (04-10, R69-ad6) — ficha corta de clips del BANCO para elegir b-roll sin leer los JSON: duración · `t_origen` (nunca prestar lo que entró <9 s: «NO») · videos de origen · descripción Gemini + título/prompt de origen. `--buscar` filtra por TODAS las palabras (sin acentos) en nombre+descripción+prompt. 0 Claude / 0 Gemini.
- **REHOOK** (04/05-10; flujo en orden en `scripts/_RECETAS.md` § Flujo de un rehook):
  - `scripts/rehook/ubicar_proyecto.py <T>…` — ¿el proyecto de cada winner hN está en disco? Compara 4-gramas contra `Downloads/*/*/edit/transcripts` (glob a 2 niveles, nunca recursivo).
  - `scripts/rehook/palabras_inicio.py <T>… [--hasta 10] [--max 2.5]` — palabras del inicio de cada hN con sus tiempos, y tramos candidatos desde 0 s.
  - `scripts/rehook/validar_plan.py [plan] [--origenes r67 r68 r69]` — GATE del plan: 1-2 b-rolls desde 0 s, ≤ 2,5 s, seguidos, sin repetir clips entre piezas. Lo corre `rehook_broll.py` y corta en rojo.
  - `scripts/rehook/rehook_broll.py` — render sobre el hN del zip con el subtítulo repuesto. `--corte despues` (default 06-10) = el b-roll termina justo DESPUÉS del fin de voz de la palabra (+40 ms); `--corte antes` = 30 ms antes del ataque siguiente (lo de antes).
  - `scripts/rehook/resumen_rehook.py` — resumen de los reportes.
  - `scripts/rehook/prompts_rehook.py` — prompts de origen de los clips, en un .md para Leandro.
- `scripts/drive/servir_cors.py <carpeta> [--puerto 8765]` (05-10) — sirve una carpeta en 127.0.0.1 con CORS para subir videos > 10 MB a Drive desde Chrome (fetch por stream + UN drop; receta en `scripts/_RECETAS.md`).
- `scripts/cerebro/leer_guion.py <T> <p> [--rehacer] [--modelo M] [--local]` (06-10) — CEREBRO capa 1: parte las palabras de `edit/timeline.json` en oraciones y las etiqueta con UNA llamada de texto a Gemini (`scripts/comun/gemini.py`; respaldo Gemma local): bloque, TENSIÓN (tramos), remate_con_cara, visibles (gatillo 1-8 + peso), enumeración → `edit/_lectura.json`. Caché por contenido `analisis/_cache-cerebro/`, override `edit/_lectura_override.json`. Sin timeline.json (VO/slideshow) sale con código 2. Palabras vía `linea_tiempo.palabras` (resuelve `prefijo_s`); se relanza solo con el intérprete que tenga truststore/torch (`interprete.asegurar`). 0 tokens de Claude.
- `scripts/cerebro/linea_tiempo.py <T> <p>` (06-10) — línea de tiempo REAL de una pieza a-roll en tiempos de salida: `palabras()`, `modos()` (full/split/pip/broll/otro), `broll_entregado()` (split_modos/split.json · compose · job.inserts+segs). VO/slideshow = `NoAplica`. Base del cerebro (`analisis/CEREBRO-EDICION.md`).
- `scripts/verificar/broll_vs_reglas.py <T> [pieza…] [--json]` (06-10) — mide el b-roll ENTREGADO contra B1-B5 (posición INICIO/DELAY/FINAL/MEDIO, bordes a mitad de palabra, B6 cruza el fin de frase = rojo (17-11; B3 > 2,6 s ya no existe), < 0,5 s aviso, cobertura > 80 % / rachas > 3 aviso, HOOK; con `edit/_lectura.json` tensión y remate con cara). Exit 1 si hay rojo (gate).
- `scripts/componer/card_comentario_grande.py <out.png> "<mensaje>" [--nombre Lucía] [--fs 62] [--ancho 864]` (24-10, EDITOR H63-V2 ad1) — card de comentario RECORTADA (sin lienzo) de 864 px (80 %) con letra de 62 px legible en celular; para `cards.json` (`crop: null, ancho: 864`). Las reales de `Downloads/comments/` dan 25-45 px al 80 %. Mensaje corto: la card dura 0,9-1,2 s.
- `scripts/componer/card_comentario.py <out.png> "<mensaje>" [--nombre Lucía] [--caja x0 y0 x1 y1]` (06-10, R4-MADRE ad3) — card de comentario FOUNDER con caja y letra parametrizables (default 40,232-1040,396, letra 40 px si la caja < 200 px de alto): para cuando la cabeza empieza en y≈428 y `make_cards_founder` (caja 260-514, letra 50) la taparía. PNG 1080x1920 RGBA; overlay `overlay=0:0:enable='between(t,0.1,3.1)'` (en 0,0 s el matte mide la coronilla a y 350 por un cuadro).
- `scripts/componer/renombrar_comentarios.py [--nombres fix.json] [--aplicar]` (07-10) — nombra cada captura de `Downloads/comments/` con el TEXTO del comentario (RapidOCR 2×, sólo en `.venv-voz`; saca el encabezado «Respondiendo a…», «¿?:»); sin `--aplicar` sólo propone; registro viejo→nuevo en `comments/_RENOMBRADOS.md`. Receta en `_RECETAS-MANUAL.md`.
- ⛔ **`scripts/comun/texto_estandar.py` — ESTÁNDAR FIJO de TEXTO EN PANTALLA (07-10, Leandro; carteles, placas, rótulos, slideshow, destacados; NO subtítulos)** — fuente única: a 1080×1920 margen lateral 148 px (`ANCHO_MAX` 784), ascendente («l/h/k») 49 px (`ALTO_ASCENDENTE`), x 35, `INTERLINEA` 85; `fs_para(ttf, ancho_video)` = tamaño PIL que da esos 49 px con ESA fuente (Poppins Bold 66); `k_ass(ttf)` = factor libass (`Fontsize` ASS = em × (winAsc+winDesc)/upm: Poppins 1,762 → Fontsize 66 daba 27 px, no 48). No entra → más renglones, nunca letra más chica. **Reemplaza el ×1,20 de la referencia** (`FACTOR_REF` de `tamano_texto.py` queda sólo como dato). Adaptados (default = estándar; flag/campo explícito lo pisa sólo si Leandro lo pide): `texto_pantalla.py` (`--fs` sin valor = estándar, texto ≤ 784 + padding de la caja afuera, interlínea piso 85, la guarda de cabeza ya NO achica la letra; `--ancho-pct N` = LEGADO «llenar N %») · `cartel_auto.py` (fs = `fs_para`, sin OCR de subida ni objetivo×ref; escribe `--ancho-pct 0 --fs N`) · `slideshow_sin_voz.py` (`tam`/`ancho_max`/`factor_ref` del json ignorados; un Dialogue por renglón a paso 85; `"estandar": false` vuelve a lo anterior) · `rotulo_dia.py` (`--fs`/`--stroke` default None; wrap) · `cartel_chat.py` (`--fs` None; wrap) · `placas_color.py` (sin `fs` en la placa = estándar; avisa si pasa 784). NO tocados (otro agente): `render_ugc.py`, `scripts/presets/*`, ugc_dinámico. **Gate** `tamano_texto.py <entregable> <ref> [--ass master.ass] [--sin-estandar]`: además de lo de antes mide los carteles que NO son subtítulo (OCR + `master.ass` vía `texto_vs_cara_final.leer_ass`; tinta REAL por Otsu en la caja del OCR, no el alto de la caja) → ROJO si ascendente fuera de 49 ±10 % o margen < 133 px; sin master.ass lo OMITE con aviso. Medir a mano: **`scripts/verificar/medir_altura_letra.py <png|mp4> [--t s] [--tinta oscura|clara] [--roi x0,y0,x1,y1]`** (bbox de la tinta, alto y márgenes en px).
- **`scripts/verificar/texto_vs_cara_final.py` v4 (07-10)** — en `verde` la cara es «del que habla» sólo si entregable ≈ base a-roll puro en su caja (`--umbral-aroll` 14); `--cara-max` 0,50; en `split` las cajas de cara se recortan en costura−100. **`--visto T0-T1 "motivo" [--tipo …]`** (SÓLO el coordinador, tras mirar) escribe `<pieza>/edit/_texto_cara_vistos.json` {t0,t1,tipo,motivo,firma}; el gate saltea ese choque sólo si la firma de 3 cuadros del entregable coincide, e imprime «VISTO: …». Detalle en IMPREVISTOS.md.
- **`texto_vs_cara_final.py` v5 (07-10, falsos repetidos pasados a la herramienta)** — OCR en 2 fases (todo el OCR, filtros, y recién ahí cajas/caras/choques): (a) la línea cuya caja ≈ la base (`en_base`: p90 de |entregable−base| en gris < 25) o que coincide con una línea OCR de la base de ±2 muestras (mismo lugar ±20 px + texto ≥0,6, o iou>0,3) NO es capa nuestra (etiquetas del frasco: SUSC ad4 3,4-3,8 y 23,2-24,4); (b) `ventanas_cartel`/`sacar_cartel`: dentro de la ventana de `cartel_opts` (o `cartel` en lista) de `<proy>/_edicion.json`, las líneas desde `--y` y las encadenadas debajo (≤70 px, altura de letra 0,7-1,4×) = UNA capa «cartel», nunca «subtítulo» (MADRE ad4 0,6-1,8); (c) `basura_ocr`: línea de ≤4 letras que no es palabra del guión y no repite el mismo texto/lugar ≥3 muestras seguidas se ignora (MADRE ad1 12,8-13,2 «anb» = el sub revelándose). Flag nuevo `--sin-vistos` (calibrar: qué marca sin los VISTOS). **`scripts/verificar/vistos_pendientes.py <PROY> [adN…]`** (`.venv-voz`, sólo lee): recalcula la firma de cada VISTO contra el entregable actual, lista los que YA NO valen, genera `_auditoria/vistos_<proy>-<adN>.png` (1 cuadro por ventana + motivo viejo) e imprime el `--visto` listo para copiar; sale 1 si hay pendientes.
- **`scripts/comun/cortes_aroll.py`** (07-10): `cortes(edit_dir)` (saltos del a-roll en tiempo de salida desde `timeline.json`), `palabras`, `fps_de`, `evaluar(t, 'entrada'|'salida', cortes, words, fps)` (devuelve None si el borde no cae en un corte ±0,25 s **o si hay voz entre el borde y el corte**: posición elegida, no se toca) → ventana válida en cuadros exactos (salida ceil..+3 ≤ ataque siguiente; entrada floor..−3 ≥ fin anterior). **`scripts/componer/snap_broll_cortes.py <proy> adN… [--aplicar]`**: tabla «borde · corte · actual · propuesto · motivo» de split.json/compose.json/_broll_extra.json; sale 1 si algo está fuera de regla; `--aplicar` reescribe con `.bak` e imprime la receta de re-composición (no la corre). `bordes_broll.py` suma el control no declarable «CORTE DESFASADO» (json + entregable corte ±4 cuadros sin excluir luces). **Excepción b-roll↔b-roll (07-10)**: `cortes_aroll.toca_otro_broll(t, tipo, (t0,t1), tramos, fps)` — si en un corte la salida de un b-roll y la entrada de OTRO coinciden (±1 cuadro, misma zona/modo; `tramos` = `bordes_broll.tramos(e)[0]`) ahí nunca se ve a-roll → borde EXENTO: `bordes_broll` no lo marca y `snap_broll_cortes` imprime «(exento) …» y no lo propone ni lo aplica (ya no solapa planos contiguos). Verificado en lectura: MADRE ad4/ad5 = 0; SUSC ad2 de 6 a 3 bordes, ad3 de 2 a 0.
- **`scripts/componer/remap_cuadros.py <proy> <adN> "i0-i1:j0,…" [--aplicar] [--fin-nuevo S]`** (19-10) = `remap_tiempos` para el split.json MODERNO (`planos[]`) + `job.ocultar_sub` + `_edicion.json` (cortes, mv_zonas, `--desde/--hasta` de carteles); tramos sin corrimiento quedan exactos.
- **`scripts/componer/matte_remap.py <vc_viejo> <vc_nuevo> <dir> <capas…>`** + **`remap_tiempos.py <edit> "i0-i1:j0,…" [--aplicar]`** + **`scripts/verificar/energia_ventana.py <clip> <t0> <t1>`** (07-10, R4-MADRE ad3): corrección FOUNDER que SACA cuadros de la voz con split/verdes ya compuestos. matte_remap alinea por píxeles el matte viejo (frente/alfa/alfa_esquina) al video_concat nuevo y lo recompone sin rehacer MatAnyone (imprime el mapa de rangos); remap_tiempos aplica ese mapa a split/split_modos/compose/zooms/_broll_extra/job; energia_ventana da RMS cada 20 ms (fin audible, ruidos). Receta en IMPREVISTOS (R4-MADRE ad3 07-10). `matte_remap.py … --mapa "i0-i1:j0,…"` = mapa explícito (cuadros nuevos sin equivalente: repetir un rango de 4 cuadros, NO rangos de 1). `scripts/verificar/dif_tramo.py <entregable> <base> t0 t1 [full|split|verde|verde-esq]` imprime la mediana por cuadro que usa `bordes_broll` (umbral 14).
- **`scripts/verificar/pausas_palabras.py <CARPETA> [adN …] [--db 20] [--min-ms 50]`** (29-10, prep-h69-r2; 3.ª prep que lo armaba a mano): ANTES del 1.er build (sin timeline), por clip `adN/01.mp4`: palabras de Whisper (`adN/edit/transcripts/01.json`) + pausas reales (`pausas_audio.py`) en una línea `palabra@t ‖a-b(ms)`. Para poner en el `_PLAN-EDICION.md` los bordes de b-roll, tono y eventual sobre pausas reales (tiempos del CLIP). Después del build, `tramos_minipausa.py`.
- **`scripts/verificar/tramos_minipausa.py <proy> <pieza…> [--db 20 --min-ms 50 --tol 0.08 --tramos --json]`** (07-10, Leandro: «presets, b-rolls, zooms, croma pip rigen dentro de un tramo limitado por una mini-pausa»): lista los TRAMOS (habla entre minipausas reales de `edit/spine_fv4.wav`, cortes de toma o fin de oración) y verifica que presets GDR≥2 (`_remotion/presets_meta.json`), b-roll/planos de split/pantallas verdes (`broll_vs_reglas.broll_pantalla`) y zooms (`zooms.json`) entren y salgan en un borde (±0,08 s) y que una oración de ≥ 3 tramos tenga 2 que comparten tratamiento (preset / «sólo subtítulo» / encuadre / b-roll full). exit 1 con violaciones, 2 no aplica. `ugc_dinamico.py --plan/curado` lo corre por `avisos_tramos` (avisa presets en plena voz); `cierre_pieza.py` lo corre como AVISO (ACEPTADO) hasta probarlo. · **`scripts/comun/tope_broll.py`** (`TOPE_BROLL_S = 3.0`, `excede()`, endcard afuera) + **`broll_vs_reglas.py <T> adN --solo-duracion`** = GATE NO DECLARABLE «ningún b-roll > 3,0 s en pantalla» (cierre: `broll_3s`); lo respetan `armar_storyboard.py` (TOPE_DURO), `rehook_broll.py` (3 s duro), `snap_broll_cortes.py` (no alarga por encima de 3,0) y `elegir_broll.py --tramo-s N` (> 3 s → 2+ clips). · **`scripts/verificar/preset_abajo_mayus.py <proy> adN`** (GATE NO DECLARABLE `preset_abajo_mayus` en el cierre): el renglón de abajo de `todos_repiten/keyword_dos_niveles/palabra_fantasma/atributos` en MAYÚSCULAS; `presets_texto.abajo_mayus()` lo aplica por default (y `ugc_dinamico.spec_de`/curado); `--incluir cifra_cruza_cortes` mide también «MÁS DE 5000 / personas».
- **presets (07-10 tarde, ad2)**: `presets_texto.py` — `elemento(lect_s=)` + `_dos_niveles`: con `lectura`, el GRANDE se adelanta hasta que el par completo dura ≥ max(0,8 s, letras/17); `presets_texto.json` `keyword_dos_niveles.anim_chico` = animación del grande (antes 0 ms); `acento_ultimo` (acento sólo en el último grande). `ugc_dinamico.py` curado: pasan `extiende_s`, `acento_ultimo`, `detras`, `corta_en`. Backups `*.bak_0710tarde_ad2`.

- 🟢 **`scripts/componer/recomponer_verdes.py <TANDA> <adN>`** (08-10, Leandro): re-compone SOLO pantallas verdes (`marco_pip`) + split (`split_aroll --job`) tras un build. Lo corre `editar.py` en el paso `build` con `"verdes_auto": true` en la pieza de `_edicion.json` (default apagado). Orden: av_nosubs del build → `_compose/av_nosubs_ORIGINAL` → marco_pip → cp prebroll → split_aroll → (después) FV4. Chequea `crop`, tamaño de la alfa, `pips[].t1` = `t1` del último insert (iguala si ≤0,25 s), largo de la matte y alineación matte↔build; ROJO si se desfasaron (MatAnyone no se recalcula solo). Respaldos en `edit/_old/pre-verdes/`. Probado ad5 (centrado) y ad6 (esquina) de R4-JOACO.

- 🟢 **`scripts/verificar/autocorregir.py <TANDA> <adN>`** (08-10, Leandro aprobó): el paso `autocorregir` de `editar.py`, detrás de `"autocorregir": true` en `_edicion.json` (pieza o `_default`; APAGADO por default, `--sin-autocorregir`/`EDITAR_SIN_AUTOCORREGIR=1` lo apagan). Ante un ROJO de `qa_subs`/`qa_final`/`cierre` corre el cierre, aplica los arreglos deterministas (cada uno CODIFICA el porqué de la regla y, si la condición no se cumple, no arregla y deja el rojo), re-corre `editar.py --desde <paso mínimo> --hasta fx --seguir` y vuelve a cerrar (máx. 2 vueltas, 2 intentos por rojo; si la re-corrida no rehace el entregable revierte lo tocado). Escribe `<pieza>/edit/_AUTOCORRECCION.md` (regla, medida, qué cambió, resultado, lo que queda para criterio). Arreglos: (1) `texto_vs_cara_final` sub sobre cara → (a) alargar el cutaway vecino (plan_broll, clip ≤ 3,0 s, borde en minipausa/oración/corte, 0 rojos nuevos) o (b) `mv_zonas` en `_edicion.json` (mínimo + 25/60 px, zona = INICIO de los carteles del `master.ass`, ≤ 150 px de las vecinas, mv ≥ 300); (2) `qa_contraste_render` → `silueta_fuerza` 1,0 o «pide b-roll más oscuro»/frena, nunca declara; (3) `cuadro_intruso` → declara SÓLO si todas las marcas caen en luz del fx Y `final.mp4` (sin luces) da 0; (4) `tramos_minipausa` en plena voz → mover el borde a la minipausa más cercana donde ambos clips queden 0,8-3,0 s, o declarar con la medida si no hay ninguna; (5) palabra de 0 s (subs_vs_guion FALTA con coherencia en verde) → partir en el valle de energía (≥ 4 dB) de `transcripts/0N.json` + `timeline.json`; (6) `subs_vs_guion` SUSTITUCIÓN → distancia fonética (`sim_fonetica` ≥ 0,55) + SEGUNDO OÍDO whisper-large-v3-turbo (`gpu_lock`): casi-homófono → corrige la palabra del transcript (nunca `fix_seq`); habla real → «proponer corrección de guión», sin tocar; en `coherencia` el casi-homófono se declara con la medida; (7) toma sin su última palabra (`fin_de_toma`/coherencia «falta») → SÓLO mide y deja el comando ffmpeg para Leandro. Nunca solo: elegir/cambiar b-roll, `bordes_broll`, `costura_degrade`, `tamano_texto`, guión. Probado sobre copias de R4-ANG ad5/ad6 (`FOUNDER/_PRUEBA-AUTO`, borrada): mv_zonas (VERDE en 1 vuelta), casi-homófono en sub y en coherencia (VERDE), `bordes_broll` frena sin tocar nada; contraste, cuadro intruso, palabra de 0 s y toma sin última palabra con entradas sintéticas sobre la pieza real. Pruebas puras: `scripts/verificar/test_autocorregir.py`.

- 🟢 **`scripts/comun/tope_broll.py`** (07-10; 08-10 persona caminando): ÚNICO lugar del tope de un b-roll en pantalla — `TOPE_BROLL_S` 3,0 s, `TOPE_CAMINANDO_S` 2,0 s (Leandro 08-10, «monótono»), endcard afuera. `es_caminando(nombre, desc=None)` = nombre con «walk/camin/strol» o descripción del `_INDICE_GEMINI.json` del banco con «camin…» ANTES de «mientras» (14 clips del banco; `BN-G3` «…mientras dos personas caminan al fondo» no cuenta) · `tope_para(nombre)` · `excede(dur, nombre)`. Lo usan `plan_broll.py` (rojo `TOPE_CAMINANDO`), `slideshow_sin_voz.py` (corta antes de renderizar, salvo `--solo`), `armar_storyboard.py` (aviso ⛔), `broll_vs_reglas.py` (cierre, NO declarable) y `snap_broll_cortes.py`.

- 🟢 **`scripts/banco/first_pitido.py [--aplicar]`** (08-10): la carpeta `pitido/first pitido/` del banco = los clips de MÁS IMPACTO para el pitido (curada por Leandro; copias de clips de `oido/` y `pitido/`). `alias(G, L)` les copia la ficha del índice del clip del mismo nombre (`_alias_de`; «x - copia» = «x») y devuelve los originales SOMBREADOS (no se ofrecen: mismo clip). `elegir_broll.candidatos` lo llama solo (intención PITIDO peso 12, la carpeta exenta del filtro de noche); `--aplicar` lo graba en `_INDICE_GEMINI.json` + `_INDICE_LOCAL.json` (idempotente) para los demás lectores; lista los que no tienen original → `indexar_gemma_local.py --solo "<clave>"`. Frase con pitido/zumbido → `elegir_broll` ofrece SÓLO los de la carpeta mientras quede uno (los con texto también, ×0,85) y `plan_broll.py` marca rojo `PITIDO_FIRST` (declarable) el b-roll de afuera. `resolver(ruta)`: ruta vieja de un clip MOVIDO a la carpeta (3 de `pitido/ugc/`) → la nueva.

- 🟢 **`scripts/componer/sonido_broll.py <pieza> <entregable> [--tinnitus-db 12] [--ambiente-db 26] [--ventana 12 20] [--sin-tinnitus] [--sin-ambiente] [--dry]`** (08-10, Leandro): re-mezcla SÓLO el audio del entregable (video copiado): (1) `SONIDOS/tinnitus-4000hz.mp3` todo el 1.er b-roll que cubre una mención de pitido/zumbido/tinnitus (o el 1.º de `first pitido`), 12 dB bajo la voz; (2) el audio PROPIO de UN b-roll entre 0:12 y 0:20 (más solape, ≥ −50 dB, sin cara si se puede), 26 dB bajo la voz. Voz = RMS de los 50 ms más fuertes del tramo; mezcla con los canales del entregable (FOUNDER = mono; a estéreo bajaba 3 dB todo); si la suma pasa 0,95 baja sólo los agregados por bloques de 10 ms. Lo corre `editar.py` como 2.º comando del paso `fx` (`"sonido_broll": false` o dict de parámetros en `_edicion.json`). Idempotente: `edit/_sonido_broll_base.mp4` + `_sonido_broll.json`. B-roll desde `broll_vs_reglas.broll_pantalla`, ruta e `in` desde split.json/compose.json/_broll_extra/job.json, si no el banco por nombre. Alcance: a-roll (VO/slideshow → «fuera de alcance»). ⚠ Después de `parche_ventana --aplicar`, volver a correrlo.

- 🟢 **`scripts/analisis/piso_contexto.py [--registrar] [--veredicto] [--desde AAAA-MM-DD]`** (09-10, plan de tokens): mide el PISO de contexto (1.er paso = input + cache_creation + cache_read) por tipo de sesión (main · editor · general-purpose · Explore) leyendo `~/.claude/projects/…/*.jsonl` y `**/subagents/*.jsonl` (+ `.meta.json` `agentType`); también cuenta las skills de plugins (sales/finance/marketing/data/product-management/productivity/design/engineering) con el adjunto `skill_listing` de cada transcript. Estado incremental en `analisis/_costos/piso-contexto.json` (un registro por transcript; podar > 30 días). Sin flags = informe; `--registrar` = escanea lo nuevo (idempotente) y guarda día + avisos; `--veredicto` = sólo los avisos vigentes con su ACCIÓN (nada si todo OK). Avisos: plugins cargados · piso por tipo > 55 k · > 25 % de pasos > 150 k · agente no-Explore en Opus (3 días) · CLAUDE.md > 20 KB. Pide ≥ 3 sesiones del tipo para dar veredicto. Qué hacer con cada uno: `reglas/SISTEMA-Y-PROTOCOLO.md` § Registro automático de tokens.
- 🟢 **`.claude/hooks/registro_tokens.py`** (09-10; hook SessionStart `startup|resume` en `.claude/settings.json`): si hoy no se registró, lanza `piso_contexto.py --registrar` DESACOPLADO (log `analisis/_costos/_logs/piso_contexto-<fecha>.log`) y lee el estado; imprime ≤ 4 líneas sólo si hay un aviso vigente (silencioso si no; 0,08 s; no corre en «compact»). Limitaciones: registra una vez por día (1.ª sesión del día); `main()` sin try/except global (un `piso-contexto.json` válido pero no-dict lo rompería; improbable, lo escribe el script).
- 🟢 **`scripts/analisis/mediciones_a_mano.py [--desde F] [--hasta F] [--top N] [--registrar] [--no-md]`** (09-10): ranking de las MEDICIONES A MANO (ffprobe, `ffmpeg -i`, `python -c`, y cat/head/tail/Get-Content de json/log/ass/txt) del coordinador y los agentes, con «qué hacer» por patrón (`REGLAS`: informe/rojo/log/json/probe → subcomandos de `pieza_info.py`; ffprobe de duración → `pieza_info media`; log de editar → `_logs/` + `estado_reno.py`). Fuente: `~/.claude/control_contexto/mediciones.jsonl` (lo llena el hook) + transcripts. Escribe `analisis/_costos/mediciones-a-mano.md`; `--registrar` agrega al `.json` un registro por (fecha, rango) — REEMPLAZA el del mismo rango, no apila. Base 02-10..09-10: 3.587 mediciones, ~763 M (techo: es contexto releído por paso, no el costo del comando), 83 % de agentes. Tarda 1-2 min.
- 🟢 **`.claude/hooks/control_contexto.py` — registro de mediciones** (09-10): además de contar pasos/contexto, el PostToolUse anexa cada medición (`RE_MEDICION` o `RE_LEER`) a `~/.claude/control_contexto/mediciones.jsonl` (sin salida). A la 3.ª, 8.ª y 15.ª medición de una sesión (o agente: llega `agent_id`) avisa QUÉ HACER con ESE comando (`_que_hacer` reutiliza `REGLAS` de `mediciones_a_mano.py`) y apunta a `analisis/_costos/mediciones-a-mano.md`. Cortes nuevos 09-10: coordinador 120/150 k (60/80 pasos), agente 160/200 k (80/100).
- 🟢 **`scripts/estado/pieza_info.py <T> <p> <sub>` — subcomandos nuevos (09-10, sólo lectura)**: `informe` (`_INFORME.json` del editor, un campo por línea) · `rojo` (`edit/_ROJO.md`, ≤ 40 líneas) · `log [x]` (12 logs más recientes con hora/tamaño; del último o del que contenga «x» las líneas ROJO/FAIL/Traceback/!! + las últimas 8) · `json <archivo>` (vista compacta: claves, largo de listas, 3 primeros elementos; busca en la pieza, `edit/`, la tanda) · `probe <archivo> [lufs]` (duración, tamaño, fps, códecs, audio; con `lufs` también LUFS/LRA/pico; busca en pieza, `edit/`, tanda y FINAL CLAUDE). Reemplazan cat/head/tail/ffprobe/ffmpeg ebur128 a mano (las 3 familias que más pesaron). Pendiente: `estado_reno.py` no resume aún el `_INFORME.json` (veredicto_cierre, rojos_aceptados, pendiente_leandro).
- 🟢 **`scripts/analisis/piloto_tokens.py R<NN> [--seco]`** (09-10): compara una tanda editada contra la base (R70 16,2 M · R71 23,9 M por pieza; objetivo 9-13 M): costo total, agentes, coordinador, categoría «OTRO», calidad (rojas en `Downloads/R<NN>/*/_INFORME.json`) → veredicto adoptar / parcial / revertir con acción. «Piloto» = primera tanda de `registro-edicion.json` con inicio ≥ 2026-10-09. Sin `--seco` escribe `analisis/_costos/R<NN>-piloto-tokens.md` y una fila idempotente en `analisis/OPTIMIZACIONES-LEDGER.md`. Lo corre solo `costo_edicion_tanda.py R<NN> --cerrar` (subproceso en try/except; imprime ≤ 5 líneas). Parsea por regex el `.md` de costo: si cambia su formato da «sin costo». No mide el contexto del 1.er paso (eso es `piso_contexto.py`).
- 🟢 **`scripts/analisis/costo_edicion_tanda.py R<NN> --cerrar`** (09-10): al final llama a `piloto_tokens.py` (ver arriba).
- 🟢 **`scripts/componer/bajar_aroll_titular.py <T> <p> --desde t0 --hasta t1 [--escala auto] [--alto-titular 165] [--pelo Y] [--quitar]`** (10-10, H21 ad2): «Bajar a Gonza» — escala el a-roll (~0,93, pegado abajo) con fondo = mismo cuadro desenfocado, para que el titular entre arriba sin tocar la cabeza; escribe el plano `_titular_bajo.mp4` en `split.json`. Receta en `scripts/_RECETAS-MANUAL.md`.
- 🟢 **`scripts/componer/hook_mas_cuerpo.py <PROYECTO> [adN …] --cuerpo <mp4>`** (10-10, H21 completos): hook sin música + cuerpo+CTA de Gonza, costura 0,185 s, voz −14/música −32 LUFS única, whoosh de apertura; salida `FINAL CLAUDE/<proy>-adN-completo.mp4`.
- 🟢 **`scripts/banco/cabeza_en_fondo.py <clips> --banda-y1 N`** (11-10): y de la cabeza de la persona de un fondo de PIP (rembg + `cabeza_cuello`) vs la banda del titular; OK/ROJO/SIN PERSONA por clip.
- 🟢 **`scripts/componer/final_sinmusica.py <T> <p>`** (11-10): `edit/final_sinmusica.mp4` (video del entregable + `spine_fv4.wav`); lo corre `editar.py … cierre` en FOUNDER (única línea nueva en editar.py, paso `cierre`).
- 🔧 `sub_vs_cabeza_pip.py` (11-10): acepta compose.json con `pips[]` (sin `matte`).
- 🟢 **`scripts/banco/broll_reuso_founder.py <FOUNDER/proy> [adN] | --libres <carpeta>`** (11-10): gate NO declarable del cierre FOUNDER (`cierre_pieza.py`): ningún b-roll ya usado en otro proyecto/pieza FOUNDER (compose/split/job + todos los `_BROLL-USADOS.md` + ALEJO-EDIT; clave = nombre de archivo). `--libres` lista los no usados con descripción. Receta en `_RECETAS.md`. (21-10: pitido/ exento entre proyectos; stock por ID.)
- 🟢 **`scripts/verificar/karaoke_vs_kbold.py <T> <pieza>`** (21-10): gate NO declarable (cierre + etapa texto): karaoke y k-bold jamás juntos; FOUNDER H36/H45/H46/H49 ninguno. Receta en `_RECETAS.md`.
- 🟢 **`scripts/artifact/apertura_editor.py`** (11-10, editor de retoques V8b): lee/escribe los flags de apertura de `fx_pass` dentro del `fx` de `_edicion.json` (lo usan `exportar_editor.py` y `aplicar_editor.py`); sin `off` ni volumen 0. Receta: `scripts/_RECETAS-MANUAL.md` (V8b).
- 🟢 **`scripts/artifact/entradas_editor.py`** (11-10, editor de retoques V9c): entradas (corte/fundido/sube/pop/revela/luz/asienta) de sub, preset, cartel y b-roll entre `cambios` y job/`fx` (lo usan `exportar_editor.py`/`aplicar_editor.py`). Tocados el mismo día: `scripts/verificar/subs_vs_guion.py` (junta capas intercaladas) y `scripts/verificar/cierre_pieza.py` (`--luz` incluye los `--cuts` del fx). Receta: `_RECETAS-MANUAL.md` (V9c).

- 🟢 **`scripts/componer/musica_cambiar.py`**, **`scripts/componer/sfx_retoques.py`**, **`scripts/artifact/audio_editor.py`** (11-10, editor de retoques V19c): cambiar la música de una pieza ya construida (atajo de `music_mux`, 1,5 s), «+ Sonido» del banco `SONIDOS/` con ataque exacto, y bancos/vistas previas/contrato `cambios.sfx`/`cambios.musica` (usados por `exportar_editor.py`/`aplicar_editor.py`). Tocados: `fx_pass.py` (`--apertura-ataque`), `sonido_broll.py` (llama a `sfx_retoques`, mueve/borra/baja tinnitus y ambiente). Copia previa `_backup-motor/2026-10-11-editor-v19/`. Detalle: `analisis/EDITOR-RETOQUES-PROGRESO.md` § V19c.
- 🟢 **`scripts/componer/limpiar_comentarios.py`** (20-10, cards sin fondo): `Downloads/comments/*.png|jpg` → `comments/_sin_fondo/<nombre>.png` (RGBA recortado a la casilla, sin damero ni contorno negro; DUDOSAS no se escriben: hoy las 4 fotos `m (…)`). `--solo <parte> --forzar`; `ruta_limpia(p)` / `cargar_card(c)` los usan `pegar_comentario.py`, `aplicar_cards_reales.py`, `cards_escalonadas.py` (y `cards_presentes.py`). Copia previa: `_backup-motor/2026-10-20-comentarios-sin-fondo/`. Cards armadas (`card_comentario.py`) ya salen RGBA transparente.
- 🟢 **`scripts/componer/cards_escalonadas.py`** (12-10, H26 ad3): reseñas PNG reales como inserts con x/y/ancho/t0/t1 PROPIOS por card (esquinas redondeadas + sombra, corte seco); uso `python scripts/componer/cards_escalonadas.py <entregable.mp4> <cards.json>`; parte de `edit/_pre_cards.mp4` (copia previa), después `--solo cierre`. Ejemplo: `FOUNDER/FOUNDER-H26/ad3/cards/cards.json`.
- 🟢 **`scripts/componer/recortar_cabeza.py`** (12-10, motor-r74): `python scripts/componer/recortar_cabeza.py <T> <p> "<clip>" --ss S [--cola S] [--dry]` recorta cabeza/cola de un clip de a-roll SIN pisar nada: respaldo en `<T>/_backup-<p>-crudos/`, `<clip>-rc.mp4`, original a `<p>/_orig/`, el job apunta al `-rc` (copia `job.json.pre-rc`), borra el transcript (→ `--solo transcribir` y `--desde build`). Receta de «cabeza larga» (IMPREVISTOS 12-10). Si algo ya existe, corta antes de tocar.
- 🟢 **`scripts/componer/cards_detras.py <edit/> <cards.json>`** (13-10, H32 ad10): cards de chat REALES (png) sobre el a-roll de t0 a `t_fin` que desde `t_detras` pasan DETRÁS de la persona (frente+alfa del recorte encima). Se corre sobre `av_nosubs.mp4` ANTES de `zoom_tramos` y de los subs; copia previa `av_nosubs_precards.mp4`. json: `{"t_detras","t_fin","alfa","frente","cards":[{"fuente","ancho","x","y","t0","radio"}]}`. Ejemplo: `Downloads/FOUNDER/FOUNDER-H32/ad10/cards/cards.json`. Un rebuild lo pisa (re-correrlo).
- 🟢 **RECURSOS NUEVOS (23-10 noche, mismo patrón que cards_detras; sobre `av_nosubs.mp4` ANTES de zoom/subs/cartel, copia previa propia, orden: texto_detras → byn_tramo → desenfoque_tramo; ver `Downloads/RECURSOS-EDICION.md` §H2)**: `scripts/componer/texto_detras.py <edit/> <json>` (palabra/cifra DETRÁS o DELANTE de la cabeza, `capa`) · `scripts/componer/byn_tramo.py <edit/> --tramo T0 T1` · `scripts/componer/desenfoque_tramo.py <edit/> --tramo T0 T1`.
- 🟢 **DESENFOQUE ↔ gates (24-10, HERRAMIENTA)**: `desenfoque_tramo.py` anota `edit/_desenfoque.json` ({tramos,sigma,oscuro,rampa}); `texto_vs_cara_final` (sólo «texto sobre cara», no «sobre texto») y `capa_vs_persona` (`--edit` opcional) no cuentan las muestras dentro de un tramo [t0,t1) y imprimen «NO APLICA en t0-t1: desenfoque (cara ilegible)». Sólo si `av_nosubs.mp4` está de verdad borroso ahí frente a `av_nosubs_predesenfoque.mp4` (`scripts/verificar/desenfoque_ventanas.py <edit/>`); json vencido = ignorado. Backup: `_backup-motor/2026-10-24-desenfoque-gates/`.
- 🟢 **`scripts/verificar/orientacion_toma.py <video> [t…] [--paso 0.2]`** (13-10, R4-MADRE ad7): ¿toma/entregable AL DERECHO o ESPEJADO? OCR (RapidOCR) de cada cuadro tal cual y volteado sobre palabras de marca (MENTRA, LABS, 60 ml, BX…); sale `AL DERECHO | ESPEJADO | DUDOSO | SIN TEXTO`. Python312 de la casa. Reemplaza a preguntarle a Gemma (contradice entre cuadros de la misma toma). Sin texto: correlación del fondo contra una toma ya medida.
- 🟢 **Titular puede pisar el pelo (13-10)**: `capa_vs_persona.py --pisa-pelo` (la «cabeza» arranca en la caja de cara YuNet; lo pasa `cierre_pieza` sólo en `capa_vs_persona(cartel)`) y `texto_vs_cara_final.py` (el cartel ignora la caja «cabeza»/pelo y no deja colchón de 30 px contra la «cara»; subs/cards sin cambio). Copia previa: `_backup-motor/2026-10-13-titular-pisa-pelo/`.
- 🟢 **Banco único de modelos locales (14-10)**: `scripts/analisis/bench_local.py` (orquestador: etapas A, B1-B7, C; baja → mide → borra pesos; piso 20 GB) · `bench_verdad.py` (verdades sintéticas exactas con semilla) · `bench_adaptadores.py` (Molmo2, Florence-2, OWLv2, Grounding DINO, SAM 3/SAM 2, RAFT, Farneback, ORB, PySceneDetect, TransNetV2, PaddleOCR, RapidOCR, Whisper, Parakeet, VLMs GGUF) · `bench_comun.py` (formato, métricas, prompts). Venv propio `.venv-bench/`. Flag `--modelo` en `elegir_broll.py`/`elegir_lote.py`/`eval_elegir_broll.py` + `llama_local.MODELOS_ALT` (default sin cambio). Copia previa: `_backup-motor/2026-10-14-bench-local/`. Plantillas de chat propias para VLM GGUF (SmolVLM2/Moondream2): `scripts/analisis/plantillas_llama/` (las pone `banco_c3_llama.lanzar`). Recetas: `scripts/_RECETAS.md` § bench_local.py.

**`scripts/verificar/cards_presentes.py <T> adN`** (15-10, gate del cierre NO declarable): cada card de `<adN>/cards/cards.json` está en el entregable en su caja y ventana (correlación, 3 cuadros). Las cards las aplica el paso `fx` de `editar.py` (`cards_escalonadas.py --directo`). Copia previa: `_backup-motor/2026-10-15-cards-persisten/`.

- `scripts/componer/post_fx.py <T> <adN> --plan|--aplicar|--agregar <paso>|--quitar N|--limpiar` (24-10, § G): pasos DESPUÉS de fx declarados en `_edicion.json[adN].post_fx` (insert_recuadro · insert_oido · tinnitus), repetidos por `editar.py` en `fx` desde `edit/_pre_post.mp4`; registro de pasos/orden/umbrales en `scripts/comun/decisiones/post_fx.json`; escritura de `_edicion.json` atómica con candado en `scripts/comun/edicion_json.py`. Gate `scripts/verificar/presencia_capas.py <T> <adN>` (NO declarable en `cierre_pieza`). Tests: `scripts/verificar/test_post_fx.py`. `mv_cara.py` guarda `mv_zonas` en `_edicion.json`; `hook_mas_cuerpo.py` frena si `final_sinmusica.mp4` es más viejo que el entregable (`--ignorar-sinmusica-viejo`) y con `post_fx` declarado no re-pega `_insert_oido.json`.
- `scripts/componer/insert_oido.py <T> <adN> --video <base> --out <salida>` (19-10): insert del oído (zoom 1→1,08, sin borde) desde `adN/edit/_insert_oido.json`; lo llama `hook_mas_cuerpo.py` sobre el completo. `scripts/verificar/ocultar_sub_huerfano.py <T> <adN>` (19-10): gate del cierre, `ocultar_sub` sin cartel = ROJO. `scripts/verificar/coherencia_equivalencias.json`: lo que Whisper oye mal en la voz de Gonza. Copia previa: `_backup-motor/2026-10-19-imprevistos-locales/`.
- `scripts/componer/iconos_tachados.py` (17-10, H40 ad10): íconos sin texto que entran de a uno y se tachan con X roja (video→video, manual entre `--hasta subs` y `--desde fx`). Receta en `scripts/_RECETAS.md`. (24-10, H63 ad3) agrega íconos `laptop`/`charla`/`tele` y `--cruz-color` (retrocompatible). `qa_contraste_render.py` (24-10): con estilo propio ya no saca `font` del job (copia en `_backup-motor/2026-10-24-tracking-cero/`).
- `scripts/componer/tono_planos.py <in.mp4> <out.mp4> --tramo T0 T1 DB [--tramo …]` (20-10, H60 ad3): tinnitus 4000 Hz por TRAMO con nivel propio (DB bajo la voz: fuerte ≈4, suave ≈20; nunca dos a la vez). `sonido_broll.py` sólo pone UN tono en el 1.er clip con mención de «zumbido». Va después de `fx`/`insert_oido` (sólo audio; video copiado); con `"sonido_broll": false` en `_edicion.json`.
- `scripts/componer/congelar_hook.py <base> <av_nosubs> <cartel.png> <salida> --cartel-xy X Y --corte A_FIN B_INI DUR alta|baja [--cuadro-t IDX T]` (20-10, H60 ad4 v3): reemplaza [A_FIN,B_INI] de un hook ya hecho por un CONGELADO de DUR s (cuadro de av_nosubs + cartel + barra como `barra_muestra.py`: 10 seg 70x40, x940 Y0 760, apagados blanco@0.25, color por altura, entran de abajo a 0,025 s; `alta` = 9 encendidos, `baja` = 9→2 continuo). `--cuadro-t` = cuadro elegido (p. ej. boca cerrada). Audio mudo. Usar `PYTHONIOENCODING=utf-8` (el print final con «→» muere en cp1252).
- `scripts/componer/tono_seco.py <in.mp4> <out.mp4> --tramo T0 T1 DB [--tramo …]` (20-10, H60 ad4): tinnitus que ENTRA Y SALE EN SECO (sin fundido), DB bajo la voz de TODA la pieza (el congelado es mudo). Va después de `insert_oido`; en el completo, después de `hook_mas_cuerpo`.
- `.venv-voz/Scripts/python.exe scripts/verificar/boca_cuadros.py <video> <t0> <t1> [--crop X Y W H]` (20-10, H60 ad4 v3): jawOpen/apertura labial por cuadro (mediapipe) + caja de la boca y si cae DENTRO de un recorte → elegir cuadro de boca cerrada por número, sin que Gemma adivine.
- `python scripts/crudo/md5_vs_crudos.py <Downloads/FOUNDER/FOUNDER-HNN-…-CRUDOS>` (21-10, prep H49): ¿algún mp4 de la carpeta nueva está repetido en los `*-CRUDOS` anteriores? (prefiltro por tamaño + md5; rc 1 si hay). Reemplaza el md5 a mano de cada preparación FOUNDER (el hook de la casa bloquea redirecciones/heredoc).
- `scripts/verificar/texto_min_vs_sub.py <proy> <adN>` (21-10, Leandro: PISO = SUB) — gate NO declarable del cierre y de la etapa `texto`: ningún texto (estilos/`\fs` del master.ass, sidecar `final_txt*.json` del cartel, `presets_meta.json`) con tinta menor que la del subtítulo. Helpers en `scripts/comun/texto_estandar.py` (`asc_px`, `fs_para_asc`, `sub_tinta_px`). `texto_pantalla.py` sube solo la letra del cartel al piso del sub (`--fs-min-sub`). Copia previa: `_backup-motor/2026-10-21-cartel-piso-sub/`.
- `scripts/verificar/cartel_lado_aire.py <proy> <adN> [--ratio 1.3] [--min-px 80] [--json]` (22-10, .venv-voz, CPU, gate NO declarable en `cierre_pieza`) — el cartel va del lado de la cabeza con MÁS aire (arriba 0→pelo vs abajo mentón→1460). Default en `texto_pantalla.py --lado auto`. Copia previa: `_backup-motor/2026-10-22-cartel-lado-aire/`.
- `scripts/verificar/pelo_aroll.py <proy> <adN> --desde T0 --hasta T1` (21-10, .venv-voz, CPU) — tope del pelo medido sobre el A-ROLL (`av_nosubs_prebroll.mp4`), base del hueco del cartel (`texto_pantalla.py` y `cartel_centro_hueco.py`). `texto_pantalla.py` 21-10: cartel en FASES (`--fases/--reng-fase/--rojas/--sin-hueco/--pelo/--extender/--solo-plan`, ver `_RECETAS.md`); `insert_oido.py --fade` (default 0 = seco).
- `scripts/guion/palabras_rojas.py "<texto>" [--fs N]` (21-10) — palabras en rojo de un cartel largo según el CRITERIO de Leandro; imprime el JSON de `--palabras-estilo` sin espacios.
- `plan_broll.py`: `GONZA_MAX` 5,0 → 3,0 (21-10; código `GONZA_5S` conserva el nombre).
- `scripts/componer/tinnitus_en_clip.py <pieza> <entregable> T0 T1 [--db 12]` (22-10, CUERPO-FAMILIA ad1 B-v8): tono tinnitus 4000 Hz en UN b-roll elegido a mano (misma receta que sonido_broll; parte de `_sonido_broll_base.mp4`). Se descubrió después que `tono_planos.py` (línea de arriba) ya hace lo mismo por TRAMO: preferir ese; este queda como alternativa.
- `scripts/verificar/interlineado_cartel.py <T> <adN> | --png f.png` (22-10, CPU, gate NO declarable en `cierre_pieza` y etapa `texto`) — rojo si el hueco de tinta entre renglones del cartel (`edit/final_txt*.png`) > 1,1 × letra base o desparejo (>0,8 × base). Medido: carteles OK 0,33-0,85; con palabra agrandada ad3 1,28 · ad7 1,76 · ad9-v3 2,30. Motor: `texto_pantalla._render_pal` ya no usa la altura de la palabra con `escala` para el interlineado (sobresale hacia arriba; `ULTIMA_GEOM`). Copia previa `_backup-motor/2026-10-22-interlineado-palabra-escalada/`.

- **Decisiones como datos (24-10)** `scripts/comun/decisiones.py` + `scripts/comun/decisiones/*.json` — loader único de listas de tipos y umbrales de Leandro (aperturas, exenciones de reuso, ancho de cartel, sub chico, aroll_escala, protección del sistema, liberar disco), con la fuente al lado. `apertura_fx.py` (apertura por pieza → flags de fx_pass), `proteger_sistema.py` (hook §28), `autoria_sistema.py` (aviso de autoría), `liberar_tandas.py` (borra medios de una tanda con OK y control). Tests: `scripts/verificar/test_{reuso_sublingual,apertura_fx,aroll_escala,sub_chico_capa_densa,cartel_ancho,proteger_sistema,liberar_tandas}.py`.

## 24-10 · Corridas repetidas (rama `rf-corridas`, auditoría D) — recetas en `scripts/_RECETAS-MANUAL.md` § «Corridas repetidas»
- **N13 `scripts/verificar/golden_comparar.py`** (T0 idéntico · T1 cortes ±1 y `.ass` · T2 SSIM y dB por tramo; umbrales en `scripts/comun/decisiones/golden.json`). **X12** `cortes_al_compas` sin música = NO APLICA y su aviso rc 3 (`editar.correr_gate`, `AVISO_RC`). **X1** `voz_fv4_en_base` `-t` sin música (`decisiones/fv4_audio.json`; CAMBIA la salida, espera OK). **X10** `_ruta.entregable_proy` → `editar.entregable` (+ `costura_degrade` NO VERIFICADO). **X7** `gpu_lock` 540 s + rc 75 (`decisiones/gpu_lock.json`). **X2** diff de `subs.py` en `_skill_copia/subs.diff` (la skill no se tocó). Tests: `scripts/verificar/test_{golden_comparar,x12_qa_final,x1_fv4_largo,x2_subs_mvzonas,x10_entregable,x7_gpu_lock}.py`.
- `scripts/componer/leyenda_legal.py` (26-10, H49 ad7+ad1, UNIFICADO; ex `leyenda_legal_x.py` borrado): `<in> <out> --desde T0 --hasta T1 [--fs 34 --y 1725 --ancho 860 --x 540 --sombra]` quema la leyenda legal del cliente (ffmpeg drawtext, parte de `<in>`); `--x 810 --sombra` = columna al lado de un PIP. **Solo:** `_edicion.json[adN].leyenda_legal = {desde, hasta, texto?, x?, y?, fs?, ancho?, sombra?}` → `editar.py` corre `leyenda_legal_aplicar.py` antes de subs (idempotente: base `av_nosubs_preley.mp4` + marca `_leyenda_legal.json`). No va como cartel.
- `scripts/componer/checklist_placa.py` (26-10, H49 ad5): `--out V.mp4 --dur S --items "texto@t_aparece@t_tilde,..." [--w --h --fs --fuente --fps]` placa CHECKLIST como video (fondo #1A1A1A, filas ☐ que se tildan en verde #43A047), mitad de arriba de un split (`clip` en split.json).
- `split_aroll.py` (26-10): con `delta: auto` y sin `edit/_cabeza_cuello.json`, lo mide solo (`ugc_dinamico.cabezas` sobre `av_nosubs_prebroll.mp4`; verificado idéntico al de ad1 H49).
- `scripts/componer/placa_png.py` (26-10, H49 ad6): `--tipo T --datos JSON --caja x0,y0,x1,y1 [--t S --diseno w,h --tema X] [--estilo robles|videomm] --out placa.png` renderiza una placa de `Placas.tsx` como PNG RGBA (remotion still) para usar de placa en `split.json`; `--estilo videomm` evita el azul de robles (fuera de paleta).
- `scripts/componer/endcard_texto.py` (12-11, H74 endcard NUEVA): `--out capa.png [--fondo img --muestra M.jpg] [--titular "A|B" --tildes "x|y|z" --subir 120 --tildes-y 1490 --tildes-fs 54]` capa RGBA 1080×1920 de una endcard hecha por Claude (titular serif dorado · tildes verdes · barra «Tocá el botón de MÁS INFORMACIÓN») + MUESTRA; imprime el filtro ffmpeg que recorta el clip de Veo IGUAL que la MUESTRA. Tamaño = `texto_estandar.fs_cartel`, verde = `placa_png.TEMA["ok"]`; test `scripts/verificar/test_endcard_texto.py`.
- `scripts/componer/reaplicar_tras_build.py` + `scripts/componer/iconos_aplicar.py` (26-10, HERRAMIENTA H49): `editar.py` re-aplica solo cards_detras/zoom_tramos tras build (si hay cards.json/zooms.json) e iconos_tachados tras cartel (si hay `edit/iconos_tachados.json`). `cartel_centro_hueco` mide la cabeza del PIP. `ocultar_sub_huerfano` avisa el formato de `ocultar_sub_ok`. Receta en `_RECETAS.md`; copia previa `_backup-motor/2026-10-26-reaplicar-y-pip-cartel/`.
- `scripts/componer/iconos_blancos.py` + `iconos_tachados.py` (28-10, HERRAMIENTA H67 ad5; lo hizo SONNET dentro de un Workflow, firmado «Opus MAX» por error; auditado OK por Opus MAX real 28-10): íconos BLANCOS sin tarjeta (glifo blanco + nube negra #1A1A1A + UN tachón `\` blanco que se dibuja con hueco oscuro, pop de entrada y salida con fundido); hoy `cama`. `iconos_tachados.py` acepta el ítem `nombre@ENTRA[:TACHA_DESDE[:TACHA_HASTA]]` (`cama@3.16:3.46:3.90`) y despacha a `iconos_blancos.py` para los nombres de `BLANCOS`; los íconos de tarjeta salen BYTE A BYTE igual que antes (md5 del mp4 igual, probado). Entra por `edit/iconos_tachados.json` → `iconos_aplicar.py` (sin tocar el motor). Suelto: `iconos_blancos.py cama --size S --y Y --t0 T --tacha D H --hasta H --overlay x.mov` exporta el overlay con ALFA (ProRes 4444 + `.json` con x/y/`-itsoffset`; ±1 cuadro en el 1.º y el último). Copia previa `_backup-motor/2026-10-28-icono-cama-blanco/`.
- `scripts/componer/card_redonda.py` + `flecha_dorada.py` + `overlay_alfa.py` (28-10, HERRAMIENTA H67 cuerpo SI ad1 V1/V2; lo hizo SONNET dentro de un Workflow, firmado «Opus MAX» por error; auditado OK por Opus MAX real 28-10; scripts NUEVOS, no tocan el motor ni otro .py): (a) `card_redonda.py <captura> --out <prefijo>`: captura ENTERA → card nítida a `--ancho` (LANCZOS ×1,31 + UNSHARP 1,0/55/2) con esquinas redondeadas en el alfa (máscara a 4×, radio 28) → `-card.png` (sin sombra: es lo que pega `cards_escalonadas.py` vía `cards/cards.json`, que agrega la suya; probado en un clip real) · `-card-sombra.png` (sombra σ12/α0,35/dy10 en lienzo +48 px) · `-card-pop.mov` (pop 0,12 s ease_pop desde 0,86 + cuadros quietos, ProRes 4444 BT.709, último cuadro == -sombra.png) · `-card.json`; no pisa nada. (b) `flecha_dorada.py --out x.mov`: flecha de bloque redondeada DORADA #C8941E (sin contorno ni caja) sobre nube negra #1A1A1A, punta en y=`--base` 1800 / x=`--cx` 540, pop 0,15 s + 2 rebotes hacia abajo (50 y 36 px, ease-in/out con «toque» abajo) + reposo, salida seca; lienzo 1080×1920 transparente, ProRes 4444 BT.709 (con la matriz por defecto el dorado sale −2 niveles; con BT.709 medido 199,147,29 contra 200,148,30); `--dur` = ventana de la palabra, `--cola` margen, `--tira fondo.png` hoja de cuadros de revisión. (c) `overlay_alfa.py <mov|png> --video IN --out-video OUT --t0 T --hasta T1 [--x --y --mantener]`: pega un overlay con alfa EN SECO sobre un video (mismos cuadros que IN, audio copiado, nunca pisa). NO persiste tras `editar.py --desde fx` (paso manual): para que sí, sumar un paso `overlay_alfa` a `scripts/comun/decisiones/post_fx.json` (propuesta en `Downloads/FOUNDER/FOUNDER-CUERPO-H67-SI/ad1/_BROLL-PLAN.md`; no se tocó ese archivo).
- `scripts/estado/palabras_timeline.py <T> <p> [--desde S] [--hasta S] [--buscar REGEX] [--crudo]` (28-10, EDITOR FOUNDER-CUERPO-H67-SI ad1; script NUEVO, sólo lee): las PALABRAS de `edit/timeline.json` con su tiempo EN LA PIEZA (s, e y el aire hasta la siguiente) para pasar un plan hecho con tiempos del CRUDO a tiempos del ARMADO (las pausas se recortan) sin abrir el json; `--crudo` agrega el tiempo del crudo cuando el timeline lo permite.
- `scripts/estado/bordes_crudo_a_armado.py <T> <p> <take>:<t_crudo> …` (28-10, EDITOR FOUNDER-CUERPO-H68-DD ad1; script NUEVO, sólo lee; fila del COORDINADOR): pasa BORDES del plan (crudo de cada clip; take 0 = 01.mp4, 1 = 02.mp4) al ARMADO con `timeline.json` `removed`, a la grilla de 30 fps (floor/ceil/round), dice si cae en un corte y da la energía de la voz + el valle más cercano (±80 ms). Regla de `bordes_broll`: croma/PIP entra ≤ floor(corte), sale ≥ ceil. ⏳ sin auditar por una HERRAMIENTA.
- `scripts/componer/onda_placa.py` (28-10, HERRAMIENTA H67 R1 ad2; lo hizo SONNET dentro de un Workflow; auditado OK por Opus MAX real 28-10; fila agregada por el COORDINADOR): placa 1080×1920 #1A1A1A con una ONDA por estado (`ondula` blanca · `plana` dorada C8941E · `agitada` roja E53935), UN mp4 ≤ 2,2 s por estado (`-onda-oN`), `--zoom t@factor` seco, `--split-json` de ejemplo. Uso y flags: `scripts/_RECETAS.md` § onda_placa.py · test `scripts/verificar/test_onda_placa.py`.
- 🗄 RETIRADO 28-10 ~08:00 (COORDINADOR, tras la revisión adversarial wf_49b1cd47): `extender_bases_sufijo.py` está en `_backup-motor/2026-10-28-extender-bases-sufijo/`. Lo reemplaza `prefijo_sufijo.py --aplicar`, que desde el merge fc4b4a6 compone solo las fuentes y las bases a-roll puro (`--sin-fuentes` lo apaga; `--fuentes` sólo eso). Las dos herramientas juntas pisaban el mismo respaldo `_pre_prefijo/`. NO usar. Texto viejo: `scripts/componer/extender_bases_sufijo.py <T> <p>` (28-10, EDITOR FOUNDER-CUERPO-H67-SI ad1; script NUEVO; lo hizo SONNET (editor) 28-10; fila agregada a pedido del COORDINADOR, no la ejercité): alarga con el MISMO sufijo (endcard) las bases de a-roll puro que usan los gates (`edit/av_nosubs_prebroll.mp4`, `_compose/av_nosubs_ORIGINAL.mp4`), que `prefijo_sufijo.py --fuentes` NO alarga; sin ellas `texto_vs_cara_final.base_pura`/`bordes_broll` no tienen base del mismo largo que el entregable (±2 cuadros) y en tramos «verde» TODA cara (también la de un b-roll) cuenta como la del que habla: falsos «TEXTO SOBRE CARA». Uso: tras `prefijo_sufijo.py <T> <p> --aplicar` y `--fuentes`; idempotente (original en `edit/_pre_prefijo/`; lee `edit/prefijo_sufijo.json`, sólo `post`). Propuesta: que `prefijo_sufijo.py` las alargue por defecto (HERRAMIENTA Opus).
- 🟢 **`texto_vs_cara_final.py` v6** (28-10, HERRAMIENTA Opus afeb2, merge fc4b4a6). La caché de la «cabeza» (rembg cada 5) ya no cruza un BORDE DE COMPOSICIÓN: take, split, pip, insert, zoom, desenfoque, prefijo y sufijo. Además vence por modo, cara y luma, y la cabeza SIGUE a la cara YuNet. `--umbral-cache` / `--verbose-cache`; `--help` vuelve a andar. Con PREFIJO, los tramos de composición siguen en tiempo a-roll: es previo a v6 y latente → IMPREVISTOS. Hay ≈ ×1,2-1,5 rembg por pieza: se mide en la 1.ª pieza larga.
- 🟢 **`prefijo_sufijo.py --aplicar` compone también FUENTES y BASES a-roll puro** (28-10, HERRAMIENTA Opus afeb2, merge fc4b4a6). Las alarga con el mismo plano: `av_nosubs`, `video_concat`, `spine.wav`, `prebroll`, `prebroll_enc` y `_compose/av_nosubs_ORIGINAL`. Es idempotente por duración, el orden de mtime se mantiene y tarda ≈ 60 s (re-encode). `--sin-fuentes` / `--fuentes`. Reemplaza a `extender_bases_sufijo.py`.
- `scripts/componer/contador_placa.py` (28-10, HERRAMIENTA H67 R1 ad4; lo hizo SONNET dentro de un Workflow; auditado OK por Opus MAX real 28-10; fila agregada por el COORDINADOR): placa #1A1A1A con «$ N» blanco que sube (sin precio real) y queda «$ ¿?» dorado en `--pregunta`; UN mp4 ≤ 2,2 s por tramo (`-contador-kN`, punch-in por `--escalas`); corta si el contraste WCAG < 4,5. Uso y flags: `scripts/_RECETAS.md` § contador_placa.py · test `scripts/verificar/test_contador_placa.py`.
- `scripts/componer/hook_mas_cuerpo_sufijo.py` (28-10, EDITOR completos H67-R1; script NUEVO; lo hizo SONNET (editor) 28-10 — pendiente auditoría Opus): `hook_mas_cuerpo.py` CONSERVANDO el sufijo del cuerpo (la endcard muda de `prefijo_sufijo.py`). El original corta el cuerpo en «fin de voz + 0,25 s» → con el cuerpo H67-SI (CTA termina 39,44, endcard 39,47-45,47) el completo salía de 44,49 s sin endcard y con 0,21 s de ella (destello). El envoltorio le cambia en memoria `voz_limites` SÓLO para el archivo del cuerpo (b_fin = fin del archivo); NO edita `hook_mas_cuerpo.py`. Mismos argumentos que él (una pista `--musica` por llamada); la pista debe cubrir hook + cuerpo entero. Extra `--sin-whoosh`: no re-pone el whoosh de apertura (el original lo pone SIEMPRE, Fast Whoosh 10 @0,05 s) cuando el hook se renderizó con fx `--apertura off --sin-whoosh` (mirar `<T>/_logs/fx_pass.log`; H67 ad2/ad5). Propuesta (HERRAMIENTA Opus): que `hook_mas_cuerpo` lea `prefijo_sufijo.json` del cuerpo (o un flag `--con-sufijo`) y conserve el sufijo solo; test `scripts/verificar/test_hook_mas_cuerpo_sufijo.py`.
- `scripts/verificar/audio_agregado.py` (28-10, EDITOR H68-DD ad1 F3; script NUEVO; lo hizo SONNET (editor) 28-10 — pendiente auditoría Opus; NO está en el cierre): ¿el entregable lleva audio que no es la voz ni lo declarado (tono de tinnitus, pitido, audio propio de un b-roll)? `python scripts/verificar/audio_agregado.py <TANDA> <pieza> [--umbral-tono 15] [--db-residuo -30]`. Residuo del entregable contra `edit/_sonido_broll_base.mp4` (alineado por correlación, una ganancia) por ventana de 0,5 s: sólo se acepta dentro de las ventanas de `edit/_sonido_broll.json`; más bins espectrales estables ≥ 0,3 s (prominencia > 15 dB) que NO estén en `edit/spine.wav` (la voz sola); control positivo interno (seno 4 kHz a −26 dBFS) o «NO VERIFICADO». Probado 28-10: H68-DD ad1 verde; H67-SI ad1 ROJO con los 4000 Hz de los pasos `post_fx` tinnitus (8,6-10,0 y 13,2-14,7 s). Sale 1 si hay rojo. Propuesta: sumarlo al cierre de todo CUERPO FOUNDER.
- `scripts/componer/linea_tiempo_placa.py` (28-10, HERRAMIENTA H68 cuerpo DD; Opus MAX agente directo a7a6; script NUEVO, no toca el motor; fila agregada por el COORDINADOR): LÍNEA DE TIEMPO animada (hitos + etiquetas) como b-roll, UN mp4 por plano (`--encuadres general | cerrado:i | travelling:i-j | medio:i`); tiempos relativos al inicio del tramo, el mp4 k se pega en inicio + corte k-1. Frena si un plano pasa 2,24 s (`--tolerancia` hasta 2,6) o si las etiquetas no entran en una fila en el general. Letra: `--alto-l` (H68 = 47) y se mide con `medir_altura_letra --tinta clara` + `tamano_texto.py`. Uso: `scripts/_RECETAS-MANUAL.md` § Visuales con código H68.
- `scripts/componer/rebobinar_overlay.py` (28-10, HERRAMIENTA H68 ad1; Opus MAX a7a6; script NUEVO): overlay 1080×1920 con alfa de «REBOBINAR» (H68 ad1 B2, b-roll a 2×). Largo = `--dur` + 0,30 s de cola; deja vacía la banda y 900-1600 (sub). Se pega DESPUÉS de fx con `overlay_alfa.py … --x 0 --y 0`: todo `--desde`/`--hasta fx` posterior lo borra (re-pegar). Uso: `_RECETAS-MANUAL.md` § Visuales con código H68.
- `scripts/componer/lamina_oido.py` (28-10, HERRAMIENTA H68 ad6; Opus MAX a7a6; script NUEVO; corre con `.venv-voz`): LÁMINA del oído de 1,8 s con alfa, variantes de lado 400/360/320 px (`--variantes 360 320`); se pega con `overlay_alfa` entre el «zumbido» y la pausa, `--x 40 --y <1400-lado>`; si no entra, la de 360 y después la de 320, y se registra la que se pegó. ⛔ Anatomía chica NO: a 320-400 px un oído con detalle se lee como un insecto (IMPREVISTOS 28-10). Uso: `_RECETAS-MANUAL.md` § Visuales con código H68.
- `scripts/componer/dibujo_oido.py` (28-10, HERRAMIENTA H68 ad1, plan B de la maqueta; Opus MAX a7a6; script NUEVO; corre con `.venv-voz`): DIBUJO del oído con zigzag rojo (el zumbido), 1080², ProRes 4444 con alfa, 2,2 s; se pega con `insert_recuadro.py <mov> --video … --desde a --hasta b --ancho-pct 45 --pegado abajo` (respeta el alfa del `.mov`). `hasta − desde` ≤ 2,2 s o el clip se repite y el pop sale doble. El rojo sale apenas desaturado en el final: no afinar el trazo. Uso: `_RECETAS-MANUAL.md` § Visuales con código H68.
- `scripts/componer/dibujo_campana.py` (28-10, HERRAMIENTA H69 ad6; Opus MAX; script NUEVO, hermano de dibujo_oido, no toca el motor; corre con `.venv-voz`): CAMPANA en trazo blanco que se balancea sin parar con arcos rojos (el zumbido SIN oreja, para el hook hermano de uno que ya llevó oreja), cuadrado de `--lado` 400, ProRes 4444 bt709 con alfa, 2,2 s, ~13 s de render; se pega a tamaño NATIVO con `overlay_alfa.py … --t0 <«zumbido»> --hasta <pausa> --x --y`. Sidecar con `bbox_visible`, borde, choque y rojo/blanco (frena si algo se corta). ⛔ Los arcos van a los dos lados: medir con `capa_vs_persona --margen 30`; si da rojo, `--lado 340`. Uso: `_RECETAS-MANUAL.md` § Visuales con código H68.
- `scripts/componer/letterbox_sin_cita.py` (28-10, EDITOR H69-UM ad6; corre con `.venv-voz`): `letterbox.py` sin la `--cita` obligatoria (barras negras arriba/abajo vacías, para poner otro texto encima). IMPREVISTOS 28-10 «EDITOR H69-UM ad6».
- `scripts/comun/eventual_tipografia.py` (02-11, HERRAMIENTA texto dinámico): elige la letra A del TEXTO DINÁMICO por pieza (lista `scripts/comun/decisiones/eventual_tipografia_a.json`, sin repetir en la tanda; una A ya escrita no se toca; pieza con `edit/final.mp4` no recibe A) y aplica la regla A/B (B marcada `_…_`, sólo en 2+ renglones reales) + mayúsculas. CLI `<T> [--asignar] [--piezas] [--seco] [--incluir-editadas] [--h]`. 02-11 noche: «sin repetir» = en TODA la H (todas las carpetas de tanda de la misma H, FOUNDER y no FOUNDER, alias del registro incluidos; no cuentan `-CRUDOS`/`-10S`/`_old`/`_backup`/`_SOMBRA`/`-old`; tanda sin H = como antes); `--h` lista las A de la H entera y marca las REPETIDAS; `editar.py <T> [pieza]` (pasos job/build/subs/cartel/fx, no `--solo cierre`) asigna la A a la pieza sin `eventual_a` y sin `edit/final.mp4` antes de editar, en una línea. Lo llaman `editar.py`, `prellenar_edicion.py` y `ficha_pieza.py --decisiones-auto`; lo usan `texto_pantalla.py`, `eventual_barra.py`, `textos_renglones.py` y LUMINA.
- `scripts/componer/eventual_barra.py` (28-10, EDITOR H69-UM ad6): TEXTO EVENTUAL en Bebas dentro de la barra del letterbox, con TACHÓN rojo animado opcional («EN UNA SEMANA» tachado → «MES A MES»). Overlay `.mov` que dure MÁS que la ventana donde se pega; se pega con `overlay_alfa` DESPUÉS de fx (un `--desde fx` lo borra: re-pegar sobre `edit/_base_cierre.mp4`).
- `scripts/componer/sello_garantia.py` (28-10, HERRAMIENTA H68 cuerpo DD V2; Opus MAX a06b; script NUEVO, no toca el motor): SELLO «60 DÍAS / GARANTÍA» con alfa, ProRes 4444 bt709 etiquetado al codificar (`setparams`, sin re-etiquetar), 2,4 s; textos por flag (`--numero/--linea1/--linea2`), Red Hat Display 800, paleta Mentra. Si el número no llega a `--min-numero` × «l», agranda el radio solo. Mide la «l» y el oro en el `.mov` DECODIFICADO y deja un sidecar `.json` con el comando de pegado: `overlay_alfa.py <mov> --video <entregable> --out-video <nuevo> --t0 <ataque del número> --hasta <corte> --x (1080−ancho)/2 --y <cuello+30−arriba_visible>`, DESPUÉS de fx (cada `--hasta fx` lo borra). `--sobre/--tira/--cuadros` arman cuadros compuestos para `leer_frames`. Uso: `_RECETAS.md` § sello_garantia.py.
- `scripts/verificar/overlay_ventana.py` (28-10, EDITOR H68-DD ad1 F4; script NUEVO lo hizo SONNET (editor) — pendiente auditoría Opus; NO está en el cierre): ¿el overlay pegado con `overlay_alfa.py` (flecha, sello, card) está EXACTAMENTE en su ventana, sin mirar cuadros? `python scripts/verificar/overlay_ventana.py <video_CON> <video_SIN> --caja X,Y,W,H --t0 T0 --hasta T1 [--umbral 40] [--margen 0.5]`. Compara por NÚMERO de cuadro (select n; `ffmpeg -ss` cae medio cuadro corrido) el recorte `--caja` con `blend=difference` + `signalstats` YMAX; esperado = cuadros round(t0·fps) … round(hasta·fps)−1, ninguno fuera. rc 0 OK · 1 (cuadros que sobran/faltan; si el overlay corrió UN cuadro por t0/hasta redondeados hacia arriba, da la pista: pasar k/fps − 0,0001) · 2 error. Probado en H68-DD ad1: el sello 42,8667-44,5667 salió corrido un cuadro (sello en el 1.er cuadro de CTA-B), re-pegado con 42,8666/44,5666 → OK; la flecha 49,2333-49,9333 → OK.
- `scripts/componer/taco_calendario.py` (28-10, HERRAMIENTA H69 ad2; Opus MAX; script NUEVO, no toca el motor; Python312 con cv2/numpy/PIL, se relanza solo): TACO DE CALENDARIO al que se le ARRANCAN las hojas («DÍA» + número + «de 30», 1 → 30) como FONDO completo del PIP croma de un hook FOUNDER (C1 de H69 ad2): mp4 1080×1920 H.264 yuv420p BT.709, 30 fps, SIN alfa, 2,8 s, ~10 s de render. Es OTRO recurso que `calendario_placa.py` (regla FOUNDER: una placa re-renderizada = el mismo recurso): hoja crema con cabecera #1A1A1A, Bebas + Montserrat, barra con anillos, fondo oscuro cálido; no comparte código. Taco ARRIBA del pelo: default y 30-380 (hoja 440×281, número Bebas 239 px); se corre con `--y/--alto/--escala/--x` cuando se mida el pelo real. Ritmo que acelera (`--secuencia 1,2,3,5,8,12,17,23,30`, `--acelera 0.84`); la última hoja sale en `--t-final 1.77` → el 30 (dorado con borde #1A1A1A; `--final-negro` lo deja negro) queda quieto 0,40 s dentro de un tramo de 2,17 s. Frena (rc 1) si el contenido pasa `--y + --alto + 6`, si falla el probe/BT.709 o si una hoja no sale; nunca pisa sin `--forzar`. Sidecar `.mp4.json`: horario de cada hoja, y medido cuadro a cuadro, WCAG y paleta. `--muestra X.png --silueta-y 400` = tira para Leandro con la silueta del PIP; `--cuadros DIR` = PNG para `leer_frames`. Uso: docstring (entra a `_RECETAS.md` con `recetas.py --escribir`).


### 12-11 · HERRAMIENTA H74 — funciones compartidas (una regla, todos sus consumidores) + su test

- 🟢 `scripts/comun/ancla.py` (12-11, H74 ad3/ad1) — `es_ancla(words, i, guion=None)` / `indices_ancla`: ¿la palabra es el ancla «Corte.» o es guión? «corte» siempre; corta/corto/cortó/curte… sólo como oración suelta y no si el bloque la dice. CLI `python scripts/comun/ancla.py <transcript.json>`. La usan normalizar_ancla, qa_clips_generados, partir_multitoma, mfa_align, combo_layout, suggest_combos, `watcher/qa_final_video` (sin parches sueltos) y test_cortes. Test `scripts/verificar/test_ancla.py`.
- 🟢 `scripts/comun/ram_commit.py` (12-11) — tope ÚNICO de commit de RAM: `UMBRAL_COMMIT_PCT` ← `scripts/comun/decisiones/ram_commit.json` (90 desde el 10-11), `commit_pct()` · `memoria()` · `puede_lanzar()` · `linea()`. **CLI del coordinador antes de cada editor: `python scripts/comun/ram_commit.py`** → «commit 67 % · OK lanzar (< 90)» (rc 0) / «… · ESPERAR (≥ 90)» (rc 1). La usan noche.py, cierre_pieza (`_commit_pct`, CIERRE_RAM_MAX), quien_frena (→ fab_motor.esperar_ram) y muestreo_maquina. Test `test_ram_commit.py`.
- 🟢 `scripts/comun/tipo_pieza.py` + `sin_voz(ed, pieza)` y `es_founder(tanda)` (12-11, H74 ad2) — UNA condición «pieza SIN VOZ» (declarado en `_edicion.json` → si no, `prellenar_edicion.es_sin_voz` sobre el guión): editar (`Cfg.sin_voz`, no arma gates de voz/sub), ficha, coherencia, voz_escondida, estado_reno. «Tanda FOUNDER» (`Downloads/FOUNDER/` en la ruta): cierre_pieza (huecos_broll) y plan_broll (GONZA_5S/HUECO = aviso fuera de FOUNDER). Tests `test_sin_voz_cierre.py` · `test_plan_broll_founder.py`.
- 🟢 `scripts/comun/cartel_obligatorio.py` (12-11, H74 ad6) — `linea(ed, pieza, hook)` · `escrito` · `tipo` · `FALTA`: cartel/texto estático en TODOS los videos (§29-10 20:2x): hook del guión verbatim · si no, el de `_edicion.json` · si no «⛔ CARTEL OBLIGATORIO: falta texto → el coordinador lo completa en `_edicion.json`» + tipo de `_diversificacion.carteles[p]`; sin voz → el texto fijo de `slideshow.json`. La usan ficha_pieza (`linea_cartel`, Guión y DECISIONES) y prellenar_edicion (aviso). Test `test_ficha_cartel.py`.
- 🟢 `prefijo_sufijo.completar_musica(cfg, edit)` (12-11, H74 ad1/ad5) — el JSON mínimo `{"post": {…}}` alcanza: `musica` = job `music` (relativa a `MUSIC/`), `musica_lufs` = job `music_lufs`, `musica_post` = `edit/_musica_post.wav` (en memoria; lo escrito a mano manda); sin música en ningún tramo `ganancias` no pide pista. Test `test_prefijo_sufijo_musica.py`.
- 🟢 `mv_cara.ass_sonda(edit)` + paso `subs` de editar.py (12-11, H74 ad4/ad5) — sin `master.ass`, mv_cara arma `edit/_master_sonda.ass` con subs.py SIN quemar (`SUBS_SIN_QUEMAR`, `mv` provisorio: la altura no entra en la medida); texto angosto en k-bold («Y», «Sí») se saltea y una clave sin ninguno medible se sondea con «HgHgHgHg». `editar.falta_altura_sub` (ni `mv` ni `mv_zonas` en job ni `_edicion.json`, motor ASS, con voz) → el paso subs corre `mv_cara.py <T> <p>` ANTES de subs.py, re-lee `_edicion.json` y copia las zonas al job (como `cartel_auto`). Test `test_mv_cara_sonda.py`.
- `plan_broll.py` TOPE_3S (12-11, H74) — ~~el veredicto de un cutaway > 2,24 s sale de `tope_broll.evaluar_estirado`~~ 🔁 17-11 (Leandro «si, pasalo», RITMO MAGIC CLEAN): sin tope fijo — cada cutaway = `tope_broll.ventana_ancla` (habla de sus palabras ancla −0,04/+0,10 s; ACCIÓN piso 2,2 s con `"accion": true`; techo = fin de frase y entrada del siguiente) · `TB.cubrir_destellos` (cara < 0,45 s entre cutaways) · rojo `CRUZA_FRASE` (`TB.cruza_frase`) · avisos `SIN_CARA` (> 80 %) / `RACHA` (> 3) / acción recortada. `broll_vs_reglas --solo-duracion` y `tramos_minipausa --alarma` (borde que PARTE una palabra) miden lo mismo. Tests `comun/test_tope_broll_ancla.py`, `test_plan_broll_tope.py`, `test_inserts_tope.py`.
- 🟢 `scripts/comun/off_screen.py` (12-11, H74 c4) — lo que queda FUERA DE CUADRO, una sola fuente: `frase` · `dice_frase` (entera o por partes: el retoque a mano cuenta; la usan `con_frase_nb`, que ya no la duplica, y `revisar`) · `con_frase_nb` · `en_expresiones` · `de_imagen` · `declarados` · `revisar` · `CORTA_OJOS`/`FRASE_RE`. La usan armar_bloques (`_off_screen_spec` + `_cola_bloque`, corta si la madre nombra la mirada; `direccion_voz`), qa_prompts_imagen («ojos off-screen» resuelve POSE/MIRADA; la frase es guarda como «NO BLUR, 9:16.»), planos_vs_prompts (`control_off_screen`, corre sin referencia medida) y qa_reno (lo corre si el spec declara). Test `test_off_screen.py` + autotest.
- 🟢 `scripts/comun/expresiones.py` (12-11, H74 c4) — la LÍNEA FIJA de `Expresiones:` (19-08) y sus 2 excepciones por pieza, una sola fuente: `FIJA` · `es_replica` · `falla_direccion` · `registro` · `con_registro` · `permitidas` · `extraer` (renglón propio Y dentro del bloque `**[ET]**`, mismo regex) · `revisar` · `spec_de`. RÉPLICA = `winner` en el spec (la señal de armar_bloques QA-DUALCAST, planos_vs_prompts, marcar_mismo_espacio, ficha_pieza, estructura_referencia). La usan armar_bloques (`_cola_bloque` + fallas: `direccion_voz` sin `winner` o por imagen → CORTA) y qa_prompts_imagen (rojo «Expresiones fuera de la línea fija»). Test `test_expresiones.py` + autotest.
- Tests 12-11 (forma de `test_bajadas_a_pieza.py`: chk + fallas + exit 1; FALLAN con el backup de `_viejos/` y PASAN con el vigente): `test_ancla` · `test_ram_commit` · `test_sin_voz_cierre` · `test_ficha_material` (la ficha no cuenta las tomas `__vK` como b-roll: `flow_ids.ids_bloques`/`es_id`, H74 ad6) · `test_plan_broll_founder` · `test_cierre_colectar` (`cierre_pieza._StdoutTragado`: la pasada colectar arma los mismos comandos) · `test_ficha_cartel` · `test_plan_broll_tope` · `test_prefijo_sufijo_musica` · `test_mv_cara_sonda` · `test_expresiones` — todos en `scripts/verificar/`.

### 14-11 · HERRAMIENTA Ola 1 (revisión real 14-11) — un juez por hecho, falsos rojos fuera del control

- 🟢 `qa_cortes.juzgar` / `juzgar_take` / `resumen_cola_cero` (14-11, ítem 2) — COLA CERO la juzga el MISMO juez de `qa_build`: `build.py` la llama al cerrar; «!!» sólo si MUERDE o no se pudo medir, si no es dato. `editar.py` IMPORTA ya no levanta «COLA CERO». Test `test_cola_cero.py`.
- 🟢 `scripts/comun/qa_clips_tanda.py` (14-11, ítem 3) — `firma` · `leer`/`guardar` (`<T>/_logs/_qa_clips.json`) · `rojos_por_pieza` · `pendientes` · `escribir_lista` (`<T>/_CLIPS-A-DECIDIR.md`). El paso `qa_clips` de `editar.py` (`qa_clips_una_vez`) juzga una vez por set de clips y NO frena; `estado_reno.py` muestra «Clips a decidir». Cierre: `_cierre_clips` «aceptado <pieza>: …». Test `test_qa_clips_tanda.py`.
- 🟢 `texto_vs_cara_final.separar_sub` / `en_lugar_del_sub` (14-11, ítem 4a) — el sub propio = texto del evento ASS + su LUGAR (caja ± un renglón); `leer_ass` lee `\move` además de `\pos`. Test `test_texto_sub_propio.py` (.venv-voz).
- 🟢 `scripts/comun/quieto_declarado.py` (14-11, ítem 4b/4c) — `congelados(stderr, fin)` (incluye el quieto hasta el último cuadro, que ffmpeg no cierra) · `ventanas(tl, fin)` (beats endcard por `tope_broll.es_endcard` + sufijo de `prefijo_sufijo.py`) · `separar` · `fmt` · `linea_quietos`. Consumidores: `build_av.py` (freezedetect final) y `cierre_pieza.veredicto_freeze` (paso 5). Test `test_congelado_quieto.py` (build_av real sobre copia de H75 ad2 + H74 ad4).
- 🟢 `scripts/comun/musica_ref_pendiente.py` (14-11, ítem 5) — `sin_medir` · `afectadas` · `linea`: el aviso de referencias sin medir sale sólo en `prellenar_edicion.py` (al decidir la música) y en `editar.aviso_musica_referencias` si una pieza de la corrida no tiene "music". Test `test_musica_ref_pendiente.py`. **16-11 (HERRAMIENTA D, Leandro H77 «quitalo»):** + `pista_de_ref(r)` → pista | "" | None y `piezas_musica(mj)` → {pieza: pista | ""}: ref con música PARCIAL (< `decisiones/musica_ref.json` fraccion_min_cama = 0,5) → "" = SIN música de fondo; la usan `musica_referencias.py` · `editar.py` · `prellenar_edicion.py` · `ficha_pieza.py` · `armar_storyboard.py` · `pieza_info.py` · `entregar.py` (un `_musica.json` viejo sale bien: se deriva de `referencias`+`mapa`). Test `test_musica_ref_parcial.py`.
- Backup de todo lo tocado: `_backup-motor/2026-11-14-ola1/` (+ `LEEME.md`).

### 16-11 · HERRAMIENTA C (H77 ad2 / ad6) — MANOS y QUIÉN HABLA bien de entrada
- 🟢 `scripts/comun/manos.py` (16-11, H77 ad2 T4/T5) — QUÉ OBJETO EN CADA MANO, del primer al último cuadro: `linea` (ES/EN) · `con_manos` (antes de «Acción:»/«Audioline:»; Veo: tras la 1.ª oración; saca «gesticula … manos») · `frase_imagen`/`con_frase_imagen` (madre, cuadro 0) · `validar` · `pide_manos` · `revisar` (sin línea · 3.ª mano «revuelve con un X» · se suelta/flota · vierte sin decir QUÉ cae) · `revisar_spec` · `aplica` (H78+) · `FRASE_RE`. Spec `"manos": {"<imagen>": {"der": "…", "izq": null}}` (forma de `off_screen`; b-roll: en la entrada; derivada hereda vía `off_screen.de_imagen(clave="manos")`). La usan armar_bloques (`_manos_spec` + `_cola_bloque` + fallas H78+), cola.py (`alarma_manos`) y qa_prompts_imagen (guarda). Autotest.
- 🟢 `scripts/comun/quien_habla.py` (16-11, H77 ad6 J1) — el que HABLA domina la imagen de su clip: `hablante` · `dominante` (encuadre explícito › «en primer plano» › único nombrado; lo off-screen no cuenta) · `revisar` · `close_up` (imagen nueva que adjunta la madre, «PRIMER PLANO (close-up) de la X sola», demás off-screen; el clip re-cableado a ella, sin los otros, audioline intacto) · `arreglar`. La usa cola.py (`alarma_quien_habla`). Autotest.
- `scripts/flow/cola.py <T> --revisar [cola.json] [--arreglar otra.json]` (16-11) — alarmas MANOS / QUIÉN HABLA / producto sobre una cola YA armada (también la de un script de tanda, como H77); `--arreglar` escribe OTRA cola con los close-ups (nunca pisa la de entrada, sale 2); sale 1 con avisos. En `cola_desde_doc` las dos alarmas corren desde H78.
- `etiqueta_mentra.aplica(x, desde=None)` · `off_screen.de_imagen(…, clave=)` (16-11): el umbral de H y la clave heredada, parametrizados para `manos`.
- Test `test_manos_quien_habla.py` (fixtures `fixtures_manos_quien_habla/`: cola H77 original ref2+ref6 y v3 a mano; armar_bloques sobre copia de H74) — 6 FALLAS antes, OK después. Backups `*.antes-manos-1611.py` en `_viejos/` (raíz, `scripts/flow/`, `scripts/comun/`).

### 16-11 · HERRAMIENTA F (H77) — fonemas por clip bien de entrada + objetivo desde la ref
- 🟢 `scripts/comun/cadencia_fonemas.py` — `piso_techo` (= `rango_clip(max(8, clip_s))`: un clip más corto NO baja el piso de 112, uno más largo lo sube; regla de Leandro 27-09 intacta) · `pedido` (el Audioline que se pega) · `objetivo` (sil/s de la ref × fon/sil del texto o 2,24 × (clip − 0,5 s), entre piso y techo: una ref RÁPIDA sube, una PAUSADA no baja) · `revisar` (rojo bajo el piso, aviso bajo el objetivo) · `frase_pausas` · `cadencia_de(T)`. Autotest.
- `scripts/flow/cola.py <T> --revisar` suma `alarma_fonemas` (extiende el camino de HERRAMIENTA C, no hay otro): ⛔ CADENCIA con fonemas y sílabas, ⚠ bajo el objetivo, línea de pausa para refs PAUSADA; `cola_desde_doc` la corre desde H78. Una cola armada por un script de tanda se revisa igual.
- `cadencia_ref.py` suma `fon_s_es_objetivo` (sil/s × 2,24) y `cadencia_clip.py` las sílabas: informativo, la unidad sigue siendo fonemas.
- `scripts/analisis/cadencia_entregas_viejas.py` (solo lectura) — recall/falsos del gate sobre H70-H75 y H77. Test `test_cadencia_fonemas.py` (falla sin el módulo; pasa con él). `test_manos_quien_habla.py`: el «--revisar v3 sale 0» pasó a «sin avisos MANOS/QUIÉN/producto» (v3 es de H77: 92/106/62 fonemas). Backups `*.antes-cadencia-1611.*` en `_viejos/`.
- PAUSADA (ref 6, 22,5 pausas/min, frases 1,7 s) — HECHO 16-11 (HERRAMIENTA G, abajo; Leandro «1- si»): sólo en la RÉPLICA de una ref PAUSADA el punto y aparte dura la `pausa_mediana_s` de esa ref; la coma sigue 0,080 y lo que no es réplica PAUSADA sigue 0,185 (27-09).

### 16-11 · HERRAMIENTA G (H77 ad6) — pausas de ref PAUSADA en la costura
- 🟢 `scripts/comun/costura.py` — UN valor de costura por pieza para todos: `pausas_ref(edit_dir, job)` (job `pausas_ref` › `_edicion.json[pieza].pausas_ref` (`null` lo apaga) › derivado de `_referencias/_cadencia.json` + la ref de la pieza: `cartel_auto.referencia`, si no el mapa de `_musica.json`) · `objetivo` (seguido 0,080 · aparte 0,185 o la `pausa_mediana_s` de la ref PAUSADA, entre 0,185 y 1,0) · `aparte_s` · `bandas` · `linea` · `pausa_frase` (fin de oración DENTRO del take: achica el recorte de silencio hasta dejar ≈ el aparte; nunca agrega silencio; la toma que no la trae queda `corta` en el log). Autotest: `python -P costura.py`.
- Consumidores: `build.py` (COSTURA_HUECO/COSTURA_MIN por pieza + `pausa_frase` tras el recorte interno; log en `timeline.json` `pausas_ref` y `takes[].pausas_ref`) · `aire_bloques.objetivo_pieza` (main y main_vo) · `build_av` (vía `AB.objetivo_pieza`) · `cortar_entregable.desde_parche` (punto/coma) · `prellenar_edicion` (ESCRIBE `pausas_ref` por pieza, con motivo) · `ficha_pieza` («Costura de ESTA pieza») · `parche_ventana --tipo` (ayuda) · `hook_mas_cuerpo` (sólo la constante; no es réplica). Sin cambio: piso de fonemas 112, Flow, Cola Flow.
- Sin material no se inventa: costura sin cuadros → «SIN CUADROS» / «PEGADO sin material» (informado, no rojo, nunca freeze); room tone NO.
- Test `scripts/verificar/test_pausas_ref.py` (fixture sintético ad6 PAUSADA + ad1 NORMAL, build.py y aire_bloques reales) — 5 FALLAS con el código viejo, OK con el nuevo; `test_cortes.py` sigue OK. Dry H74-H77: 17 piezas = antes (0,185/0,080), sólo H77 ad6 → 0,48. Copia de H77 ad6: 3,6 → 9,4 pausas/min (ref 22,5); el resto es material (12 costuras SIN CUADROS, pausas de Veo ~0,3 s). Backups `*.antes-pausas-1611.*` en `_viejos/` (skills edicion-aroll y ugc-broll-ad, `scripts/verificar|guion|componer|comun/`, raíz, `reglas/`).

### 19-11 · Cola Flow «pestaña detrás» (H77 chat 8/9)
- `pwsh -NoProfile -File scripts/flow/subir_brave_sin_foco.ps1 [-Titulo Flow] [-Seco]` — sube la(s) ventana(s) de Brave sin robar el foco (EnumWindows sobre brave.exe → título con `-Titulo`, si ninguna: todas; SetWindowPos TOPMOST→NOTOPMOST + SWP_NOACTIVATE). Después `seguir` (MCP cola-flow). Sale 2 sin Brave/sin ventanas. Reemplaza la copia con hwnd fijo de `Downloads/H77/_MEDICION/`. Regla: `reglas/BLOQUES-Y-GENERACION.md` § Cola Flow: pestaña detrás. (20-11: con la ventana fija de abajo ya no hace falta.)

### 29-11 · Chiara: un armador + Cola Flow con proyecto por lista (HERRAMIENTA)
- `scripts/chiara/chiara.py <video.json> prompts|cola|palabras|base|audio|final|tira|x112|todo` — un JSON por video → prompts formato corto V1 + filtro «menores» (`scripts/chiara/filtro_menores.json`) + cola de Cola Flow (`proyecto` propio) + montaje (= armar_v6.py). Reemplaza copiar armar_vNfmt.py/armar_vN.py por video. Test `scripts/verificar/test_chiara.py`. Receta: `_RECETAS.md` § chiara.py.

### 20-11 · Cola Flow ventana PROPIA fija (0.7.2.23/24, Leandro)
- `scripts/flow/ventana_flow.py` (lo usa el puente, no se corre suelto) — fija la ventana PROPIA de Flow «siempre arriba» (WS_EX_TOPMOST real) a la derecha, ancho 1/3 + `VENTANA_EXTRA_PX` (100) del área de trabajo, alto entero (1920×1032 → 1180,0 740×1032), DPI-aware por monitor, sin activar ni robar foco; la devuelve si la minimizan/corren. Sólo toca la ventana que abrió Cola Flow con 1 pestaña (`ventana_corrida.propia` de la extensión); la de Leandro jamás. Ajuste `puente_flow.py ajustes --ventana-fija si|no` (default sí; `no` = NOTOPMOST y no la mueve) · `estado` línea «ventana:». Extensión: `abrir` crea su ventana (`chrome.windows.create`, registro `ventanasPropias`), Empezar/Seguir muda la pestaña a una propia sólo sin nada en vuelo (`ColaFlowControl.aPropia`). Tests: `scripts/verificar/test_ventana_fija_0723.py` + maqueta `v2l-ventana-ajena`. (20-11) **Franja reservada**: AppBar ABE_RIGHT con la columna de la ventana (1180–1920) → área de trabajo 0–1180, las maximizadas usan el resto; la registra el proceso `ventana_flow.py franja --guarda HWND --log puente.log` (pythonw, ventana OCULTA `ColaFlowFranja` + bucle de mensajes, candado `Local\ColaFlowFranja`, título = qué guarda y qué franja puso), atado a la ventana de Flow (se cierra → ABM_REMOVE); lo lanza/para el hilo del puente (`Franja`, `lanzar_franja` → `lanzar_fondo`); toda cuenta usa el área SIN la reserva propia (`sin_franja`/`libre`). A mano: `franja --estado` · `franja --soltar`. Test: `scripts/verificar/test_franja_derecha.py`.
- `scripts/verificar/test_ventana_solo_corrida.py` (20-11 tarde, Leandro «que sea SOLO cuando debas generar en google flow con colaflow») — ventana fija + franja SÓLO con corrida viva (`ventana_flow.corrida(foto)`). Prueba, sin tocar el escritorio: (1) la tabla viva/sin corrida con los textos COPIADOS de la extensión (MSG_PAUSA, SOLO_PANEL_PAUSA, FUERA_DE_FLOW); (2) el Fijador: sin corrida suelta (también la TOPMOST que dejó otro puente), con corrida fija, pausas automáticas / freno de cuenta no sueltan, terminar suelta, idempotente, `--ventana-fija no` = nunca; (3) las líneas de `estado`; (4) puente apagado (`Fijador.soltar_todo`, `vigilar(parar=)`, el proceso de la franja con `--puente PID` + `vigia_proceso` sobre un proceso hijo de verdad); (4b) pertenencia: la franja lleva el pid de su puente en el título y un puente de PRUEBA nunca la para (`Franja.ajena`, `proceso_vivo`); (5) la maqueta `v2l-corrida-ventana` (la extensión de verdad sin Chrome: empezar · pausa panel/puente · seguir · desafío → freno de cuenta · terminado · frenar) → fotos clasificadas y pasadas al Fijador. `python -P -X utf8 scripts/verificar/test_ventana_solo_corrida.py` (~90 s por la maqueta).
