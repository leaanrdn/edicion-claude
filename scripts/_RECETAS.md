# RECETAS de los scripts de edición (generado — NO editar a mano; lo escrito a mano va en `scripts/_RECETAS-MANUAL.md`, que se pega al final: flujos de rehook y de DOC DE PRODUCCIÓN, gates de prompts, shell)

> `python scripts/sistema/recetas.py --escribir` lo regenera. Antes de leer el CÓDIGO de un script para saber sus flags, buscar acá (`grep -A6 '### nombre.py' scripts/_RECETAS.md`). Ruta `SK/` = `~/.claude/skills/`. Intérprete: `"/c/Program Files/Python312/python.exe"` salvo **.venv-voz** (`.venv-voz/Scripts/python.exe`); siempre con `PYTHONUTF8=1`. [ruta] = lo corre `editar.py` o `cierre_pieza.py` (no hace falta llamarlo a mano). «⚠» = fila de IMPREVISTOS.md que lo nombra (síntoma → acción). En flags, `V` = un valor, `V…` = varios; `(…)` = comienzo de su `--help`. Config/timeline/texto de una pieza: `scripts/estado/pieza_info.py <T> <p>`.

**Índice (247):** _ruta · actividad_proyecto · aire_bloques · aislar_voz · alfa_parpadeo · alinear_modos_a_subs · analizar_musica · anclar_bloques · anclas · aplicar_cards_reales · aplicar_zonas_pip · armar_job · aroll_escala · audio_agregado · auditoria_broll · autocorregir · bajar_aroll_titular · boca_cuadros · bordes_broll · bordes_crudo_a_armado · broll_map · broll_reuso_founder · broll_vs_reglas · build · build_av · byn_tramo · cache_etapa_verificar · cadencia_clip · caja_seleccion · caja_sobre_aroll · caja_sub_y · calendario_placa · capa_vs_persona · card_comentario · card_comentario_grande · card_redonda · cards_detras · cards_escalonadas · cards_presentes · cartel_auto · cartel_caracteres · cartel_centro_hueco · cartel_chat · cartel_contraste · cartel_hook_una_altura · cartel_lado_aire · checklist_placa · chip_pildora · cierre_pieza · claves_xc · coherencia · cola_actualizar · collage_bordes · comparar_rvm_matanyone · concurrencia_piezas · congelar_hook · contador_placa · contraste_capa · contraste_zonas · cortes_al_compas · cortes_aroll · costo_edicion_tanda · costura_degrade · cuadro_intruso · delta_split · desenfoque_tramo · desenfoque_ventanas · detras_visible · diagnostico_rojo · dibujo_campana · dibujo_oido · dif_tramo · dudosos_a_cuadros · edicion_vs_referencia · editar · elegir_musica · emoji_sticker · endcard_texto · energia_ventana · entregar · espacio_libre · estado_reno · estado_tanda · estilo_texto_referencia · estructura_referencia · etapa_pieza · eval_elegir_broll · eventual_barra · eventual_serif_un_renglon · eventual_tipografia · extender_caja_cabeza · ficha_pieza · fin_de_toma · final_sinmusica · flecha_circulo · flecha_dorada · fonemas · frase_por_plano · fuentes_estilo · fx_default · fx_pass · golden_comparar · gpu_lock · hoja_broll · hook_mas_cuerpo · hook_mas_cuerpo_sufijo · hook_pip_founder · huecos_broll · iconos_aplicar · iconos_blancos · iconos_tachados · identificar_musica · inicio_de_toma · insert_cerca · insert_oido · insert_pantalla_completa · insert_recuadro · inserts_detras · intentos_repetidos · interlineado_cartel · karaoke_vs_kbold · keywords_auto · lamina_oido · leer_entregable · leer_frames · letterbox · letterbox_sin_cita · leyenda_legal · leyenda_legal_aplicar · liberar_disco · limpiar_comentarios · linea_de_tiempo · linea_tiempo_placa · lista_carteles · mapear_pieza · marca_texto · marco_pip · matte_matanyone · matte_pip · matte_remap · medir_altura_letra · medir_piso · medir_zoom · micro_plano · musica_cambiar · musica_referencias · musica_registro · musica_sin_aroll_ref · mv_cara · ocultar_sub_huerfano · onda_placa · orientacion_toma · overlay_alfa · overlay_ventana · pagina_auditoria_broll · palabras_timeline · parchar_job · parche_fv4_ventana · parche_integridad · parche_ventana · parche_vs_completo · pausa_sfx · pausas_audio · pausas_palabras · pegar_comentario · pegar_hook_solovoz · pelo_aroll · pieza_info · ping_gemini · placa_png · placas_color · planos_a_cuadros · post_fx · prefijo_sufijo · prellenar_edicion · presencia_capas · preset_abajo_mayus · qa_caption_face · qa_clips_generados · qa_contraste_render · qa_cortes · qa_final_video · qa_orden_bloques · qa_subs_guion · quitar_tramo · reaplicar_tras_build · rearmar_hook_founder · rebobinar_overlay · recomponer_verdes · recortar_cabeza · recortar_tramos_vo · remap_compose · remap_cuadros · remap_tiempos · render_ugc · renombrar_comentarios · renombrar_tanda · rojos_por_gate · rotulo_dia · ruido_ventana · sello_garantia · sfx_retoques · slideshow_sin_voz · snap_broll_cortes · sonido_broll · split_aroll · split_founder · sub_encima_cartel · sub_un_renglon · sub_vs_cabeza_pip · sub_vs_texto · subs · subs_vs_guion · subs_zona · suggest_broll · taco_calendario · tamano_texto · tanda_nombre · test_cortes · texto_detras · texto_min_vs_sub · texto_pantalla · texto_vs_cara_final · textos_renglones · tiempos_founder · tinnitus_en_clip · tipo_pieza · tipografia_referencia · tomas_founder · tono_planos · tono_seco · tramos_minipausa · transcribir · transcribir_vo · ugc_dinamico · ver_freeze · verdes_tras_build · verificar_render · vistos_pendientes · voz_escondida · voz_fv4_en_base · voz_intentos · voz_pedacitos · voz_recortada · zonas · zoom_palabra · zoom_tramos

### _ruta.py
`scripts/verificar/_ruta.py` · [ruta]
- uso: Resolución de rutas compartida por los verificadores. ⛔ POR QUÉ EXISTE ESTA CARPETA. Durante meses los verificadores se escribieron en el scratchpad …
- flags: (sin flags detectables)
- ⚠ (11-10, COORDINADOR) Medición de tiempos en copia `BENCH-R70` con `FINAL_CLAUDE=<scratch>`: fx entrega al scratch pero el cierre da 4 ROJO …

### actividad_proyecto.py
`scripts/estado/actividad_proyecto.py` · [ruta]
- uso: actividad_proyecto.py — ¿otra sesión está trabajando AHORA en este proyecto? Correrlo ANTES de lanzar agentes `editor` de corrección sobre un proyect…
- flags: --min
- ⚠ (24-10, REFORMAS chat 3) Fila de arriba con un TEST: `test_post_fx.py` (1.ª versión, `mp.Pool`) colgado 14:05-15:53, relanzando hijos y 1.6…

### aire_bloques.py
`scripts/verificar/aire_bloques.py` · [ruta]
- uso: LA COSTURA ENTRE CLIPS, costura por costura, sobre el audio que SUENA. python scripts/verificar/aire_bloques.py R66 c1 # gate: sale 1 si algo cae afu…
- flags: argv[1..2] posicionales · --audio --guion --n --segs --vo
- ⚠ `aire_bloques` marca «ruido del clip colgando NNN ms · LARGO» en una costura SEGUIDO, aunque `build.log` diga que esa misma costura se reco…

### aislar_voz.py
`scripts/audio/aislar_voz.py` · **.venv-voz**
- uso: Aislar la voz de un video/audio — SÓLO los 3 motores aprobados por Leandro (30-09, muestr…
- flags: entrada · --motor {voz,voz-llena,ruido} · --out V · --resto
- ⚠ (24-10, COORDINADOR) Recuva «recupera» 159 archivos con nombre y tamaño bien pero contenido TODO en ceros (158/159) → no esperar a Recuva: …

### alfa_parpadeo.py
`scripts/verificar/alfa_parpadeo.py`
- uso: alfa_parpadeo.py — gate: ¿algún elemento ENTRA o SALE del recorte? (Leandro 30-09: «lo qu…
- flags: --desde
- ⚠ `matte_matanyone.py` con máscara `isnet-general-use` sola: la MESA y el papel de abajo quedan sin recortar (R68 gotero, lo vio Gemini) → La…

### alinear_modos_a_subs.py
`scripts/componer/alinear_modos_a_subs.py`
- uso: alinear_modos_a_subs.py — mueve cada CAMBIO DE MODO del PIP (pip ↔ full/orig) al inicio d…
- flags: adh · --max V · --ver
- ⚠ El límite de modo (`compose.json fondos[i].t1`) que alinea el cambio de PIP↔full al inicio de un subtítulo tiene que caer en un CUADRO exac…

### analizar_musica.py
`scripts/musica/analizar_musica.py`
- uso: analizar_musica.py — la ficha de cada canción del pool: compás, secciones y ÁNIMO medido.…
- flags: --rehacer
- ⚠ (28-10, OTRA, música) Sumar una pista a `MUSIC/monton/`: `preview_con_sonido.py` sólo acepta .mp4 (con WAV dice «no existe o no es .mp4»); …

### anclar_bloques.py
`SK/edicion-aroll/scripts/anclar_bloques.py` · [ruta]
- uso: FASE 3 (Leandro, 2026-09-12) — corrige la transcripción con el doc de producción y deja ANCLAS. Reemplaza a `normalizar_ancla.py`: en vez de sólo tru…
- flags: argv[1..1] posicionales
- ⚠ Los subtítulos traen «Corte. …» quemado → Verificar que exista `edit/anclas.json`. Si no está: `editar.py <TANDA> <piezas> --solo anclar`

### aplicar_cards_reales.py
`scripts/componer/aplicar_cards_reales.py`
- uso: aplicar_cards_reales.py — superpone cards de comentarios REALES (capturas ya guardadas en…
- flags: pip_dir · --cards V · --in INP · --out V
- ⚠ (08-10, JOACO ad6 CORRECCION · cards sobre pieza ya parcheada) Cards de comentario aplicadas al entregable DESPUÉS de `parche_ventana --apl…

### aplicar_zonas_pip.py
`scripts/componer/aplicar_zonas_pip.py`
- uso: aplicar_zonas_pip.py — aplica TODAS las zonas de `zonas_sub.json` al `master.ass` en UN p…
- flags: argv[1..1] posicionales
- ⚠ ⛔⛔ El subtítulo sobre la cabeza/cuello 0,1-0,5 s justo en el CAMBIO de modo (pip↔full/orig) con `qa_caption_face` en verde (FOUNDER lejo4 «…

### armar_job.py
`armar_job.py` · [ruta]
- uso: Arma el `edit/job.json` de un a-roll desde cero, mapeando los clips POR DIÁLOGO. python armar_job.py <carpeta del CREATIVO: …/VIE7/ad3> <guion.md> <N…
- flags: --estilo --karaoke --music --mv --sin-transiciones --sub-tamano
- ⚠ (24-10) H63 ad5: sub «escuchás» con guión neutro «escuchas» (TEXTO DEL CLIENTE); subs_vs_guion verde → armar_job._fix_base: el de tilde cae…

### aroll_escala.py
`scripts/verificar/aroll_escala.py` · [ruta]
- uso: aroll_escala.py — GATE del cierre NO DECLARABLE (21-10, Leandro, H36 ad1: «ERROR DE ENCUADRE, NO DEBE IR JAMAS»). python scripts/verificar/aroll_esca…
- flags: tanda · pieza · --split V
- ⚠ (21-10, COORDINADOR+HERRAMIENTA) Founder ACHICADO (0,88) con borde blureado/espejado alrededor: H36 ad1, ad7, H45 ad8 (`split.json` `"titul…

### audio_agregado.py
`scripts/verificar/audio_agregado.py`
- uso: audio_agregado.py — ¿el entregable lleva audio que NO es la voz ni lo declarado (un tono,…
- flags: --db-residuo --umbral-tono
- ⚠ (01-11, HERRAMIENTA pend0111, de HERRAMIENTA sonido) `audio_agregado` ROJO con el tinnitus DECLARADO (grillo) → ✅ en main (5c4c36e)

### auditoria_broll.py
`scripts/verificar/auditoria_broll.py`
- uso: auditoria_broll.py — arma el SET DE AUDITORÍA de los b-roll de una o más tandas FOUNDER (…
- flags: --out
- ⚠ (07-10) Auditoría de b-roll: el cuadro mostraba un clip y la descripción era de otro (R4-MADRE ad2 22,47) → `hoja_broll._partir_src` parte …

### autocorregir.py
`scripts/verificar/autocorregir.py` · [ruta]
- uso: autocorregir.py — el paso `autocorregir` de `editar.py` (Leandro 08-10): cuando el cierre da ROJO prueba los arreglos DETERMINISTAS conocidos (hasta …
- flags: tanda · pieza · --vueltas V · --solo-diagnostico · --cierre-previo V
- ⚠ (08-10, COORDINADOR) `qa_contraste_render` VERDE en estilo `palabra`/`single` con `"silueta_fuerza": 0.3` (sombra casi invisible) (R4-ANG, …

### bajar_aroll_titular.py
`scripts/componer/bajar_aroll_titular.py`
- uso: bajar_aroll_titular.py — «BAJAR A GONZA» para que el TITULAR entre ARRIBA sin tocar la ca…
- flags: tanda · pieza · --desde V · --hasta V · --escala V · --alto-titular V · --pelo V · --quitar
- ⚠ (12-10, COORDINADOR por H26 ad8) el sub no sube con `mv_zonas` «más chico» → pensar `mv` como distancia al borde inferior; `bajar_aroll_tit…

### boca_cuadros.py
`scripts/verificar/boca_cuadros.py` · **.venv-voz**
- uso: boca_cuadros.py — apertura de boca por cuadro con mediapipe (sin Gemma, sin mirar frames)…
- flags: video · t0 · t1 · --crop CROP CROP CROP CROP
- ⚠ (20-10, EDITOR H60 ad4 v3, cuadro de «boca cerrada») `leer_frames --local` dijo «cerrada» en los 16 cuadros: el recorte (y100, 700×700) cor…

### bordes_broll.py
`scripts/verificar/bordes_broll.py` · [ruta]
- uso: bordes_broll.py — GATE: ¿cada b-roll entra y sale EXACTO en su corte, sin que se cuele el a-roll (ni el b-roll) un cuadro? python scripts/verificar/b…
- flags: --apertura --base --cuts --every --min-sep --salvo --video
- ⚠ (28-10, HERRAMIENTA) `bordes_broll` ROJO en split «con zoom» (H66 #71): casi todos los b-rolls del split salen AUSENTE → `split_aroll` mide…

### bordes_crudo_a_armado.py
`scripts/estado/bordes_crudo_a_armado.py`
- uso: bordes_crudo_a_armado.py — pasa tiempos del plan (CRUDO de cada clip) al ARMADO de la pie…
- flags: argv[1..2] posicionales
- ⚠ (28-10, EDITOR H68 ad5, split+eventual+insert) Cabeza muda del hook: la ficha/plan asumía que el motor sacaba 0,34 s y sacaba 0,10 s («El» …

### broll_map.py
`SK/edicion-aroll/scripts/broll_map.py`
- uso: broll_map.py — detecta tramos B-ROLL en un ad UGC a-roll ya editado y los cruza con el gu…
- flags: video · --out V

### broll_reuso_founder.py
`scripts/banco/broll_reuso_founder.py` · [ruta]
- uso: Gate: ningun b-roll ya usado en OTRO proyecto FOUNDER (ni en otra pieza de la misma renovada). NO declarable (11-10). Uso: python scripts/banco/broll…
- flags: --donde --help --libres --n
- ⚠ (28-10) (28-10, COORDINADOR) la regla de b-roll de hooks estaba «SÓLO H66-H69» y sólo FOUNDER; Leandro la hizo PERMANENTE y para UGC IA → o…

### broll_vs_reglas.py
`scripts/verificar/broll_vs_reglas.py` · [ruta]
- uso: broll_vs_reglas.py — mide el b-roll ENTREGADO de piezas a-roll contra las reglas B1-B5 del cerebro. python scripts/verificar/broll_vs_reglas.py <TAND…
- flags: --json --solo-duracion
- ⚠ (07-10, HERRAMIENTA) Gate de 3,0 s contaba 5-6 s en piezas con pantallas verdes → `broll_vs_reglas.broll_pantalla` descarta el tramo extra …

### build.py
`SK/edicion-aroll/build.py` · [ruta]
- uso: ugc-aroll-ad build — reads <edit>/job.json, emits av_nosubs.mp4 + timeline.json. type "aroll": talking-head spine (hybrid silence + breath-trim) + mu…
- flags: argv[1..1] posicionales
- ⚠ (07-11) «ningún clip repetido en el video»: broll_reuso_founder REP nunca miró el `broll` del job.json, y las réplicas no FOUNDER no tienen…

### build_av.py
`SK/ugc-broll-ad/build_av.py` · [ruta]
- uso: Config-driven A/V builder for the UGC B-roll ad house style. Usage: python build_av.py <storyboard.json> Reads storyboard.json (see SKILL.md), measur…
- flags: argv[1..1] posicionales
- ⚠ (07-11) «ningún clip repetido en el video»: broll_reuso_founder REP nunca miró el `broll` del job.json, y las réplicas no FOUNDER no tienen…

### byn_tramo.py
`scripts/componer/byn_tramo.py`
- uso: byn_tramo.py — BLANCO Y NEGRO por tramo (23-10, de fabricado/BYN): la toma pasa a B/N y e…
- flags: edit · --tramo T0 T1 · --contraste V
- ⚠ (24-10, EDITOR H63-V2 ad5, 3 inserts de imágenes + B/N + Roboto ExtraBold) 1) `palabras_estilo` con color NO pinta con `revela`/`revela_sec…

### cache_etapa_verificar.py
`scripts/verificar/cache_etapa_verificar.py` · [ruta]
- uso: cache_etapa_verificar.py — VERIFICA qué LEE cada control que la etapa av reusa (`cierre_pieza.CACHE_CONTROLES`) y FIJA el sha1 de su código en `scrip…
- flags: argv[1..3] posicionales · --guardar --help --luz --solo --trazar --video
- ⚠ (31-10, COORDINADOR) `cache_etapa_verificar.py` da FALLA en `voz_escondida`/`qa_final_video` («abre SIN DECLARAR …whisper\assets\…», «lista…

### cadencia_clip.py
`scripts/verificar/cadencia_clip.py`
- uso: cadencia_clip.py — ¿a qué velocidad habla el avatar en un clip generado? (fonemas por seg…
- flags: --meta
- ⚠ (07-10, COORDINADOR) 3 agentes llegan al cierre a la vez → 3 Whisper (`qa_final_video`) → 94 % de memoria comprometida, todo se arrastra → …

### caja_seleccion.py
`scripts/verificar/caja_seleccion.py` · [ruta]
- uso: caja_seleccion.py — GATE NO declarable (01-11, OK de Leandro 01-11 19:0x al choque 4 de FOUNDER-H67-R3) de la CAJA DE SELECCIÓN que pone `texto_panta…
- flags: tanda · pieza · --json · --video V · --base V · --minimo V
- ⚠ (01-11, HERRAMIENTA caja-seleccion) `--caja-seleccion` en Instrument Serif Italic: el marco pisaba «te» (247 px) · el cian #1FB5FF da 1,3:1…

### caja_sobre_aroll.py
`scripts/verificar/caja_sobre_aroll.py`
- uso: ¿SPLIT, INSERT (recuadro) o PANTALLA COMPLETA? — por GEOMETRÍA, sin modelo que opine. pyt…
- flags: --fps --hasta --planos --ref --umbral
- ⚠ Las tres herramientas de planos de una referencia se contradicen (R68 jj1, auditado con un agente Claude mirando cuadros, 02-10: 133 k toke…

### caja_sub_y.py
`scripts/verificar/caja_sub_y.py`
- uso: caja_sub_y.py — mide (por diferencia de píxeles, sin mirar cuadros) la caja del subtítulo…
- flags: (sin flags detectables)
- ⚠ (22-10 noche, HERRAMIENTA mv_cara) Poner el sub «a 32 px del cuello» con el `mv` calculado a ojo/por tinta daba 12-72 px reales; y el gate …

### calendario_placa.py
`scripts/componer/calendario_placa.py`
- uso: calendario_placa.py — CALENDARIO de días (90 por default) que se llena en DORADO por ETAP…
- flags: --out V · --etapa V · --rango V · --todas · --out-dir V · --nombre V · --split-de V · --etapas V · --total V · --cols V · --dur V · --fps V · --t-marca V · --fin-marca V · --pop-celda V · --pop-cuadros V · --orden {auto,lectura,ola} · --ancho V · --zona V · --ancho-split V · --sin-cabecera · --fuen…
- ⚠ (28-10, HERRAMIENTA H69 calendario) `leer_frames --local` (Gemma-4-E4B) no CUENTA casilleros: dijo «90 dorados, 1-90» en cuadros con 7/14/3…

### capa_vs_persona.py
`scripts/verificar/capa_vs_persona.py` · [ruta]
- uso: capa_vs_persona.py — GATE: una CAPA de edición (cartel, insert, placa, card) contra la CABEZA+CUELLO de TODAS las personas en cuadro (a-roll, PIP, b-…
- flags: con · sin · --desde V · --hasta V · --paso V · --margen V · --min-area V · --sin-caja V · --cortar-caja V · --pisa-pelo · --por-franja PX · --edit V · --fondo V · --sin-fondo
- ⚠ (15-10, H35 ad7-9 textos v2, editor) 1) `--estilo sombra` se pasa en UN cartel `"conector\nCLAVE"` + `--palabras-estilo [{i:0,escala:0.45}……

### card_comentario.py
`scripts/componer/card_comentario.py`
- uso: card_comentario.py — card de comentario FOUNDER con caja y tipografía PARAMETRIZABLES (06…
- flags: out · msg · --nombre V · --caja CAJA CAJA CAJA CAJA · --pedido-por-leandro
- ⚠ (07-10 R4-SUSC ad5, atajo) Pieza de 16 s con verde + 2 cutaways + zoom + card sin `marco_pip`/`split_aroll` → Matte sólo de la ventana (97 …

### card_comentario_grande.py
`scripts/componer/card_comentario_grande.py`
- uso: card_comentario_grande.py — card de comentario FOUNDER LEGIBLE en celular (H63-V2, 24-10)…
- flags: out · msg · --nombre V · --fs V · --ancho V · --pedido-por-leandro
- ⚠ (24-10) Leandro: «los comentarios NO QUIERO QUE LOS CREES TU» (H63-V2 ad1 y ad4 salieron con cards inventadas: «Ya duermo de corrido» Marta…

### card_redonda.py
`scripts/componer/card_redonda.py`
- uso: card_redonda.py — una CAPTURA (PNG/JPG) -> CARD con esquinas redondeadas, nítida a un anc…
- flags: captura · --out V · --ancho V · --radio V · --unsharp V · --sombra-sigma V · --sombra-alfa V · --sombra-dy V · --pad V · --pop V · --pop-desde V · --fps V · --mantener V · --sin-pop · --forzar · --entra V · --sale V · --nota V
- ⚠ (28-10, HERRAMIENTA H67 cuerpo ad1 V1) card de captura con esquinas redondeadas: `insert_recuadro.py` hace `.convert("RGB")` y las esquinas…

### cards_detras.py
`scripts/componer/cards_detras.py`
- uso: cards_detras.py — cards de chat REALES sobre el a-roll que, en `t_detras`, pasan DETRÁS d…
- flags: argv[1..2] posicionales
- ⚠ (27-10, EDITOR H66-CUERPO ad1) 1) b-roll del plan verificado sólo por nombre: `stock/audifonos-cuarto-vinilos` traía una mano y un libro → …

### cards_escalonadas.py
`scripts/componer/cards_escalonadas.py` · [ruta]
- uso: cards_escalonadas.py — pega capturas REALES de reseñas como inserts, CADA UNA con su posición (x,y), ancho y tiempo (entran escalonadas, quedan hasta…
- flags: --directo --out
- ⚠ (20-10, HERRAMIENTA comentarios sin fondo) causa raíz de los «contornos negros» y del damero en cards de comments/ → `cargar_card()` (alfa …

### cards_presentes.py
`scripts/verificar/cards_presentes.py` · [ruta]
- uso: cards_presentes.py — GATE del cierre, NO declarable (15-10, H35 ad2: el re-render por fx borró la card del comentario REAL que la persona lee en voz …
- flags: --umbral --video
- ⚠ (15-10) H35 ad2 v3 entregado SIN la card del comentario que la persona lee (Leandro lo vio) → cards persistentes en el motor + gate `cards_…

### cartel_auto.py
`scripts/componer/cartel_auto.py` · [ruta]
- uso: cartel_auto.py — el CARTEL del hook al TAMAÑO de su referencia, en el ESPACIO libre, sin iterar flags a mano. python scripts/componer/cartel_auto.py …
- flags: tanda · pieza · --aplicar · --ref V · --texto V · --base V · --paso V · --margen V · --ref-hasta V · --fps V · --tolerancia V
- ⚠ (16-10) Cartel del hook partido en 2 alturas (R75-H19 ad5) y `cartel_auto` «chocaba consigo mismo» (ad6) → gate `cartel_hook_una_altura` (N…

### cartel_caracteres.py
`scripts/verificar/cartel_caracteres.py` · [ruta]
- uso: cartel_caracteres.py — GATE (PLAYGROUND, 22-10 noche): TODO texto que NO es subtítulo (cartel / texto en pantalla) cumple el estándar de caracteres, …
- flags: tanda · pieza · --json · --sin-video · --cuadros V
- ⚠ (06-11) H70-LEAN ad1 (réplica Lean P01) frenó con `cartel_caracteres` ROJO: Titular de Gonza en 4 renglones (18/21/14/10 car.), «el máximo …

### cartel_centro_hueco.py
`scripts/verificar/cartel_centro_hueco.py` · **.venv-voz** · [ruta]
- uso: cartel_centro_hueco.py — GATE del cierre NO DECLARABLE (21-10, Leandro: «POSICIÓN DEL CARTEL = CENTRO-CENTRO del HUECO»). .venv-voz/Scripts/python.ex…
- flags: tanda · pieza · --tol V · --paso V · --verbose
- ⚠ (26-10, EDITOR H49 ad10) `cartel_centro_hueco` ROJO NO declarable «cartel PISA el pelo (hueco -51)» con cartel en tramo PIP esquina → ✅ arr…

### cartel_chat.py
`scripts/componer/cartel_chat.py`
- uso: cartel_chat.py — carteles TIPO CHAT de una réplica (R69-c2, 04-10): caja blanca redondead…
- flags: entrada · salida · items · --fs V · --png-dir V

### cartel_contraste.py
`scripts/verificar/cartel_contraste.py` · [ruta]
- uso: cartel_contraste.py — GATE (22-10 noche, Leandro: «los textos iniciales o los hiciste demasiados chicos o con poco contraste con el fondo»): el CARTE…
- flags: tanda · pieza · --minimo V · --json · --video V · --no-guardar
- ⚠ (28-10, HERRAMIENTA merge) tests corridos en una WORKTREE (`.claude/worktrees/…`) dan «TODO PASA» sin haber medido lo real: `test_cartel_co…

### cartel_hook_una_altura.py
`scripts/verificar/cartel_hook_una_altura.py` · [ruta]
- uso: cartel_hook_una_altura.py — GATE del cierre (16-10, R75-H19 ad5/ad6): el cartel del HOOK queda en UNA sola altura. python scripts/verificar/cartel_ho…
- flags: tanda · pieza · --sin-video · --cfg-json V · --tol-y V · --tol-x V
- ⚠ (16-10) Cartel del hook partido en 2 alturas (R75-H19 ad5) y `cartel_auto` «chocaba consigo mismo» (ad6) → gate `cartel_hook_una_altura` (N…

### cartel_lado_aire.py
`scripts/verificar/cartel_lado_aire.py` · **.venv-voz** · [ruta]
- uso: cartel_lado_aire.py — GATE del cierre NO DECLARABLE (22-10, Leandro «ESTA ES CLAVE»): el CARTEL / texto en pantalla va del LADO DE LA CABEZA CON MÁS …
- flags: tanda · pieza · --ratio V · --min-px V · --paso V · --json
- ⚠ (22-10) cartel_lado_aire en rojo en 15 de 19 carteles de H36/H46 por ir arriba → al rehacer: el cartel queda de su lado salvo que no entre;…

### checklist_placa.py
`scripts/componer/checklist_placa.py`
- uso: checklist_placa.py — PLACA CHECKLIST como VIDEO (la mitad de arriba de un SPLIT; H49 ad5,…
- flags: --out V · --dur V · --items V · --w V · --h V · --fs V · --fps V · --fuente V · --color V · --color-caja V · --cx V · --base V · --desde V · --hasta V
- ⚠ (27-10, EDITOR H66-R1 ad6, croma escala 1 + checklist) 1) `checklist_placa` centra el casillero en x=540: queda DETRÁS del cuerpo (persona …

### cierre_pieza.py
`scripts/verificar/cierre_pieza.py` · [ruta] · ⚠ --help salió 2
- uso: cierre_pieza.py — UN comando, TODOS los controles de cierre de una pieza ya editada. python scripts/verificar/cierre_pieza.py <TANDA> <pieza> python …
- flags: --alarma --ass --base --caja-seleccion --cambio --cortar-caja --cuts --desde --edit --en --etapa --every --hasta --ignorar --legacy --luz --max --min-sep --modo --musica-offset --native --nuevo --pid --pisa-pelo --por-franja --salvo --sin-caja --sin-estandar --solo-apertura --solo-duracion --ventana --video --viejo --vo
- ⚠ (22-10) Leandro: los carteles iniciales salen chicos o con poco contraste con el fondo → tamaño por `cartel_caracteres` (75 %); contraste c…

### coherencia.py
`scripts/verificar/coherencia.py` · [ruta]
- uso: coherencia.py — LECTURA DE COHERENCIA del entregable, LOCAL (Whisper medium, sin tokens de Claude ni de Gemini). python scripts/verificar/coherencia.…
- flags: --help --json --video
- ⚠ (08-10) Pedacito corto transcripto aislado → Whisper inventa palabras (respiración/golpe/falso arranque: «¡Suscríbete al canal!» al final d…

### cola_actualizar.py
`scripts/estado/cola_actualizar.py`
- uso: cola_actualizar.py — la fila de cada pieza en `<T>/_SIGUIENTE-SESION.md`, reescrita desde…
- flags: --cola --help --json --seco
- ⚠ (15-10, COORDINADOR) `estado_reno.py FOUNDER/FOUNDER-H35` marca «editando» piezas YA entregadas (ad3/5/6/7/9 en `FINAL CLAUDE/FOUNDER-H35/F…

### comparar_rvm_matanyone.py
`scripts/verificar/comparar_rvm_matanyone.py` · **.venv-matanyone/env**
- uso: comparar_rvm_matanyone.py — mide RVM SOLO contra nuestro recorte (`matte_matanyone.py`) s…
- flags: crudo · --desde V · --dur V · --out V · --rapido · --motor-objeto {sam,matanyone} · --reusar

### concurrencia_piezas.py
`scripts/analisis/concurrencia_piezas.py`
- uso: concurrencia_piezas.py — ¿conviene editar 2 piezas a la vez o 3? Con lo YA registrado: cuánto tarda cada paso de editar.py según cuántas piezas corrí…
- flags: --desde V · --hasta V · --tanda V · --md · --por {paso,edicion} · --pausa V · --cuelgue V · --incluir-pruebas · --arreglo-ram V

### congelar_hook.py
`scripts/componer/congelar_hook.py`
- uso: congelar_hook.py — CONGELADOS con barra de volumen dentro de un hook ya hecho (H60 ad4 v2…
- flags: base · nosubs · cartel · salida · --cartel-xy CARTEL_XY CARTEL_XY · --corte A_FIN B_INI DUR MODO · --cuadro-t IDX T · --solo-cartel-hasta V
- ⚠ (20-10, EDITOR H60 ad4 v2, congelados 1,5 s con barra + tono EN SECO) `tono_planos.py` tiene fades fijos (0,06/0,25 s) y mide la voz DENTRO…

### contador_placa.py
`scripts/componer/contador_placa.py`
- uso: contador_placa.py — FONDO CONTADOR de $ (video mudo, pantalla completa 1080×1920): una ci…
- flags: --out V · --tramos V · --pregunta V · --hasta-cifra V · --curva V · --escalas V · --y V · --ancho V · --fuente V · --color V · --color-pregunta V · --fondo V · --cola V · --transcript V · --nota V · --tira V · --tira-t V · --cuadros V
- ⚠ (27-10, HERRAMIENTA) `numpy MemoryError` pidiendo 12,5 MiB con la RAM al 74 % dejó un mp4 a medias (13/18 cuadros) SIN sidecar → ✅

### contraste_capa.py
`scripts/verificar/contraste_capa.py`
- uso: contraste_capa.py — contraste WCAG del TEXTO quemado, con la misma medida de `qa_contrast…
- flags: con · sin · --tiempos V · --timeline V · --minimo V
- ⚠ (22-10) Leandro: los carteles iniciales salen chicos o con poco contraste con el fondo → tamaño por `cartel_caracteres` (75 %); contraste c…

### contraste_zonas.py
`scripts/verificar/contraste_zonas.py`
- uso: contraste_zonas.py — CONTRASTE ESTÁNDAR del texto eventual por VIDEO y por TERCIO (28-10,…
- flags: tanda · pieza · --forzar · --no-guardar · --json
- ⚠ (28-10, HERRAMIENTA) eventual con `--sombra-ganancia 3.5` (H66 ad3, copiado a H67/H68) = nube CAJA y ningún gate lo vio; la salida de `cart…

### cortes_al_compas.py
`scripts/musica/cortes_al_compas.py` · [ruta]
- uso: cortes_al_compas.py — los cortes van SOBRE EL BEAT; pocas veces, a propósito, se juega con él. Leandro, 2026-09-26 (pisa el criterio del 24-09, que c…
- flags: --ajustar
- ⚠ (04-10 R69-ad5) AUTORIDAD ANIMADA (doctor Pixar sobre verde, PIP sólo en ALGUNOS tramos) no tiene ruta en `editar.py` → `editar.py … --hast…

### cortes_aroll.py
`scripts/comun/cortes_aroll.py` · [ruta]
- uso: cortes_aroll.py — dónde SALTA el a-roll de una pieza (fin de toma / recorte interno) y qué borde de b-roll es válido ahí. Regla (Leandro 07-10, regla…
- flags: (sin flags detectables)
- ⚠ (08-10, R4-ANG ad5, corrección de b-roll con S + F) 1) `editar.py --desde build` NO frena cuando `split_aroll --job` falla por solape («pla…

### costo_edicion_tanda.py
`scripts/analisis/costo_edicion_tanda.py` · [ruta]
- uso: costo_edicion_tanda.py — cuántos tokens de CLAUDE gasta EDITAR una tanda (agentes + coordinador), y en qué. python scripts/analisis/costo_edicion_tan…
- flags: tanda · --inicio · --cerrar · --desde V · --hasta V · --piezas V · --con TANDA · --seco-cierre · --sin-cuerpo
- ⚠ (11-11) pedir el % semanal de una renovada: ningún medidor contaba la generación en Flow con Claude in Chrome (10-11) ni la entrega; docs y…

### costura_degrade.py
`scripts/verificar/costura_degrade.py` · [ruta]
- uso: costura_degrade.py — GATE: la unión de una PANTALLA DIVIDIDA, ¿es un DEGRADÉ (merge) o un corte recto? python scripts/verificar/costura_degrade.py FO…
- flags: --video
- ⚠ Reglas escritas que «se olvidan»: split con corte RECTO, texto encima de cara o de otro texto, b-roll que falta o asoma el a-roll — con el …

### cuadro_intruso.py
`scripts/verificar/cuadro_intruso.py` · [ruta]
- uso: Busca CUADROS INTRUSOS en un entregable: 1-2 cuadros sueltos que no se parecen ni al anterior ni al siguiente (la persona que desaparece, el b-roll q…
- flags: --luz
- ⚠ (07-10) Leandro marca «corte bug» en un tiempo (SUSC ad3 0:04, ad4 0:16) y no se sabe si es audio o imagen → buscar en la imagen alrededor …

### delta_split.py
`scripts/componer/delta_split.py`
- uso: delta_split.py — cuánto SUBIR al founder en un tramo de pantalla dividida (el `delta` de …
- flags: video · t0 · t1 · --costura V · --alto-texto V · --margen V · --paso V
- ⚠ FOUNDER GON ad4 29-09 (ugc_dinamico `--plan` con ⚠ «tapa OJOS Y BOCA» tras cutaways/zoom) | (a) un cutaway que empieza <0,5 s DESPUÉS de un…

### desenfoque_tramo.py
`scripts/componer/desenfoque_tramo.py`
- uso: desenfoque_tramo.py — DESENFOQUE + OSCURECIDO del a-roll en una ventana (23-10, de fabric…
- flags: edit · --tramo T0 T1 · --sigma V · --oscuro V · --rampa V · --salida V
- ⚠ (24-10, EDITOR H63 ad4, eventuales al centro) 1) Eventual centro-centro (y 774/913, bloque apilado en 822-1098) sobre el DESENFOQUE 3,42-5,…

### desenfoque_ventanas.py
`scripts/verificar/desenfoque_ventanas.py`
- uso: desenfoque_ventanas.py — qué tramos de una pieza están REALMENTE bajo `desenfoque_tramo.p…
- flags: argv[1..1] posicionales
- ⚠ (24-10, HERRAMIENTA) `texto_vs_cara_final` y `capa_vs_persona(cartel)` ROJO con el eventual al centro sobre un DESENFOQUE (H63 ad4 3,42-5,0…

### detras_visible.py
`scripts/verificar/detras_visible.py` · [ruta]
- uso: detras_visible.py — GATE de los inserts declarados DETRÁS de la persona (`edit/inserts_detras.json`, 30-10, Leandro: «se debe tapar apenas para perci…
- flags: edit · --modo {visible,texto,todo}
- ⚠ (30-10, HERRAMIENTA · detras_visible) El gate tardaba 17 s en un tramo de 2 s → ✅

### diagnostico_rojo.py
`scripts/verificar/diagnostico_rojo.py` · [ruta]
- uso: diagnostico_rojo.py — el ÚLTIMO rojo de una pieza + las filas de IMPREVISTOS.md que lo explican, sin tokens. python scripts/verificar/diagnostico_roj…
- flags: --paso
- ⚠ (28-10, EDITOR H68 ad5) `qa_contraste_render` ROJO «piden más sombra … silueta_fuerza SIN MEDIR» frenaba qa_subs con 3 instantes ≥ 9,2:1 y …

### dibujo_campana.py
`scripts/componer/dibujo_campana.py` · **.venv-voz**
- uso: dibujo_campana.py — DIBUJO de una CAMPANA en trazo BLANCO que se balancea sin parar y sue…
- flags: --out V · --lado V · --dur V · --fps V · --escala-pantalla V · --sin-pop · --tira V · --cuadros V · --forzar
- ⚠ (28-10, HERRAMIENTA H69 ad6) campana animada: 1) el badajo salía en 2-3 COPIAS sueltas en mitad del vaivén 2) el arco rojo que se apaga que…

### dibujo_oido.py
`scripts/componer/dibujo_oido.py`
- uso: dibujo_oido.py — DIBUJO de una OREJA ENTERA en trazo BLANCO con un ZIGZAG ROJO (el zumbid…
- flags: --out V · --lado V · --dur V · --fps V · --escala-pantalla V · --sin-pop · --tira V · --cuadros V · --forzar
- ⚠ (28-10, HERRAMIENTA Opus H68 visuales) 1) pop con sobrepaso (escala > 1) sobre una placa OPACA reventaba el cuadro 2) un error de ffmpeg ap…

### dif_tramo.py
`scripts/verificar/dif_tramo.py`
- uso: dif_tramo.py — mediana de |entregable − base| (misma métrica que bordes_broll) por cuadro…
- flags: argv[1..5] posicionales
- ⚠ ✅ INCORPORADO 19-10: alargue = `insert_recuadro` recorta solo; verificación del insert = receta en `_RECETAS-MANUAL.md` (19-10, EDITOR H39 …

### dudosos_a_cuadros.py
`scripts/verificar/dudosos_a_cuadros.py`
- uso: Saca UN cuadro por cada DUDOSO del análisis local de referencias y arma el manifiesto de …
- flags: (sin flags detectables)
- ⚠ (07-10, COORDINADOR) `_meta.dudosos` «en N planos (60, 64)» = SEGUNDOS, no índices de plano → Mapear segundo → plano con `t0−0,5 ≤ s < t1` …

### edicion_vs_referencia.py
`scripts/verificar/edicion_vs_referencia.py` · [ruta]
- uso: edicion_vs_referencia.py — GATE: ¿la EDICIÓN del entregable es la de SU referencia? (03-10, RETRO 02-10 E1-E3) python scripts/verificar/edicion_vs_re…
- flags: --debug --json --pieza
- ⚠ (05-10 R70 ad4) Verificar con `leer_frames.py --local` que un cartel se lea: Gemma transcribe OTRO texto del cuadro (el afiche/lámina del f…

### editar.py
`editar.py` · [ruta] · ⚠ --help salió 0
- uso: editar.py — ORQUESTADOR de la ruta de edición a-roll. Corre la secuencia de `RUNBOOK-EDITAR-ADN.md` sobre una pieza o una tanda entera, resolviendo s…
- flags: --ambiente-db --aplicar --cerro --cuts-from-timeline --desde --directo --dry --estado --estilo --forzar-candado --fs --guardar-mv --guion --hasta --help --init --job --karaoke --music --mv --opts --out --out-video --paso --pieza --plan --rehacer-job --robles --saltear --saltos-luz --seguir --sin-ambiente --sin-autocorregir --sin-etapas --sin-test-cortes --sin-tinnitus --solo --tinnitus-db --ventana --verbose --verificar --video --vo --vueltas --y
- ⚠ (24-10, § G) Los pasos post-fx (recuadros, oído, tono) se corrían a mano y un `--desde subs\ → ✅ se declaran con `post_fx.py --agregar`; `e…

### elegir_musica.py
`scripts/musica/elegir_musica.py`
- uso: elegir_musica.py — (4) la canción de cada pieza sale de cruzar el TONO del guión con el Á…
- flags: argv[1..1] posicionales · --escribir --todas
- ⚠ (26-10) Tanda de 10: 4 piezas con la misma canción (H49 HappyUpbeat) y un editor con `elegir_musica.py --escribir` re-escribe la música de …

### endcard_texto.py
`scripts/componer/endcard_texto.py`
- uso: endcard_texto.py — el TEXTO de una endcard NUEVA (H74: Leandro 12-11 «crea tu la endcard,…
- flags: --out V · --fondo V · --muestra V · --titular V · --tildes V · --subir V · --tildes-y V · --tildes-fs V

### energia_ventana.py
`scripts/verificar/energia_ventana.py`
- uso: energia_ventana.py — RMS (dB) cada 10 ms de una ventana de un clip crudo, para ubicar fin…
- flags: argv[1..3] posicionales · --umbral
- ⚠ (07-10 SUSC ad4) Fin de toma muerde la última sílaba («acord…») con `qa_cortes` 0 muerden y `fin_de_toma` verde → `anclas.json` y `tail` en…

### entregar.py
`scripts/entregar.py` · [ruta]
- uso: entregar.py — deja un archivo de una pieza en Descargas para Leandro, con NOMBRE FIJO y duración medida. python scripts/entregar.py <TANDA> <pieza> m…
- flags: tanda · pieza · --seg V · --desde V · --sufijo V · --src V · --con-rojo MOTIVO
- ⚠ (18-10, COORDINADOR) CUERPO LOTAPA (H40, va en los 10 completos): «cura no hay» muestra un frasco de vidrio (C01) y «el ruido blanco lo tap…

### espacio_libre.py
`scripts/verificar/espacio_libre.py`
- uso: espacio_libre.py — ¿DÓNDE entra un cartel en un tramo? Bandas verticales libres de cabeza+cuello (de TODAS las personas en cuadro) y de las capas ya …
- flags: video · --sin-capas V · --desde V · --hasta V · --paso V · --x V · --margen V · --min-area V · --sin-caja V
- ⚠ (22-10) insert flotante al fondo del cuadro, lejos de la cabeza (H46 ad9: ~400 px de hueco) → y por espacio_libre.py (cuello+sub+35); autom…

### estado_reno.py
`scripts/estado/estado_reno.py`
- uso: estado_reno.py — «¿estado de ediciones?» en UN comando, leído del DISCO (sin tokens de lectura a mano). python scripts/estado/estado_reno.py R68 tabl…
- flags: --help --json --produccion
- ⚠ (01-11 20:3x, COORDINADOR H67 R3) Coordinador dijo «renovada terminada» con los 6 hooks entregados y Leandro preguntó «¿están los completos…

### estado_tanda.py
`scripts/watcher/estado_tanda.py` · [ruta]
- uso: Estado de edición GENÉRICO por tanda de reuso. Reemplaza estado_r61.py (que era R61-only). uso: python estado_tanda.py R61 (o R62, R63…) -> regenera …
- flags: (sin flags detectables)
- ⚠ (01-11, HERRAMIENTA pend0111) Al final de cada `editar.py` de FOUNDER: «!! no existe Downloads/<T>» y `_ESTADO.md` no se escribía → ✅ rama …

### estilo_texto_referencia.py
`scripts/verificar/estilo_texto_referencia.py` · **.venv-voz**
- uso: estilo_texto_referencia.py — Gemini describe el SISTEMA de texto animado de un video (mot…
- flags: video · --out V · --fps V · --animacion · --tramos V · --inventario
- ⚠ (02-10) Se replicó el estilo de texto de una referencia y Leandro preguntó «los textos y subtítulos también tienen sus animaciones, ¿las vi…

### estructura_referencia.py
`scripts/verificar/estructura_referencia.py`
- uso: estructura_referencia.py — la ESTRUCTURA DE EDICIÓN de una referencia y su MAPEO a NUESTR…
- flags: --pieza
- ⚠ RÉPLICA entregada con TODOS los gates en verde pero con OTRA edición que su referencia: b-rolls repartidos en todo el video (la ref los con…

### etapa_pieza.py
`scripts/verificar/etapa_pieza.py` · [ruta]
- uso: etapa_pieza.py — los controles del CIERRE que ya se pueden medir, ANTES del render siguiente. python scripts/verificar/etapa_pieza.py <TANDA> <pieza>…
- flags: --etapa
- ⚠ (11-10) (11-10, COORDINADOR) Leandro: «me dices que terminaste un video pero saltan rojos»; 86/93 piezas con rojo en el 1.er cierre, ~10 ci…

### eval_elegir_broll.py
`scripts/verificar/eval_elegir_broll.py`
- uso: eval_elegir_broll.py — mide `elegir_broll.py` contra el feedback MANUAL de Leandro de una…
- flags: --api --correr --modelo --out --propuestas --sin-ledger

### eventual_barra.py
`scripts/componer/eventual_barra.py` · **.venv-voz**
- uso: eventual_barra.py — TEXTO EVENTUAL en la barra blanca de ARRIBA del LETTERBOX, como overl…
- flags: --out V · --texto V · --dur V · --tachar · --fuente V · --eventual-a V · --pct V · --barra-alto V · --centro-y V · --fps V · --tacha-delay V · --tacha-dur V · --color V · --forzar

### eventual_serif_un_renglon.py
`scripts/verificar/eventual_serif_un_renglon.py` · [ruta]
- uso: Gate NO declarable (31-10, Leandro: «texto eventual de un unico renglón NUNCA CON TIPOGRAFÍA B (cursiva)»). Uso: python scripts/verificar/eventual_se…
- flags: --eventual
- ⚠ (31-10) (31-10, COORDINADOR) Leandro: eventual de 1 renglón en Instrument Serif cursiva (H61 ad4, H66-R2 ad1, H66-R3 ad5, H69-R2 ad5) → reg…

### eventual_tipografia.py
`scripts/comun/eventual_tipografia.py` · [ruta]
- uso: eventual_tipografia.py — TEXTO DINÁMICO (= texto eventual) BIEN DE ENTRADA: letra A / letra B (Leandro 02-11). Regla (reglas/SUBS-CARTELES-OVERLAYS.m…
- flags: tanda · --asignar · --piezas V · --seco · --incluir-editadas · --h
- ⚠ (02-11 noche, HERRAMIENTA, letra A por H) La letra A se repetía entre renovadas de la misma H (H66: 24 videos, 23 A) → ✅

### extender_caja_cabeza.py
`scripts/componer/extender_caja_cabeza.py`
- uso: extender_caja_cabeza.py — baja el borde de abajo de la caja cabeza+cuello (`edit/_cabeza_…
- flags: argv[1..3] posicionales · --y1

### ficha_pieza.py
`scripts/guion/ficha_pieza.py` · [ruta]
- uso: ficha_pieza.py — la FICHA DE PIEZA: todo lo que un agente `editor` necesita para editar UNA pieza, en una página, para que NO lea cola + historial + …
- flags: tanda · pieza · --stdout · --decisiones-auto · --out V
- ⚠ (04-10) `mapear_pieza` «sin _edicion.json no sé qué guión leer» · la ficha dice «Mapa a nuestro guión: falta la transcripción» → orden fijo…

### fin_de_toma.py
`scripts/verificar/fin_de_toma.py` · [ruta]
- uso: fin_de_toma.py — ¿alguna toma de una grabación REAL (FOUNDER) se cortó en la ÚLTIMA palabra? (30-09) ⛔ POR QUÉ: R2-GON ad2 salió «…7 activos con gota…
- flags: argv[1..1] posicionales
- ⚠ (16-10, agente corrección LOTAPA) FOUNDER: una toma ARRANCA tarde («…s, afloja el zumbido», LOTAPA ad1 03; H40 ad3 «Con el zumbido» sin «Co…

### final_sinmusica.py
`scripts/componer/final_sinmusica.py` · [ruta]
- uso: final_sinmusica.py — genera `<pieza>/edit/final_sinmusica.mp4` (entregable con la VOZ FV4 sola, sin música). python scripts/componer/final_sinmusica.…
- flags: tanda · pieza · --out V · --seco · --forzar
- ⚠ (24-10, REFORMAS G2) 1.er `cierre` tras `fx`/post_fx: ROJO `presencia_capas` «final_sinmusica MÁS VIEJO» y la cadena se para → ✅ de45ab9: p…

### flecha_circulo.py
`scripts/componer/flecha_circulo.py`
- uso: flecha_circulo.py — FLECHA que se dibuja + CÍRCULO DOBLE de marcador alrededor de una CAJ…
- flags: entrada · salida · --desde V · --dur V · --caja V · --caja1000 V · --desde-flecha V · --verde V · --rojo V · --grosor V
- ⚠ (04-10) `leer_frames.py --pregunta "…caja en PÍXELES 1080x1920…"` devuelve cajas que no cuadran → ×1,08 en x, ×1,92 en y (`flecha_circulo.p…

### flecha_dorada.py
`scripts/componer/flecha_dorada.py`
- uso: flecha_dorada.py — FLECHA DORADA hacia abajo, SUELTA y animada: pop de entrada + rebotes …
- flags: --out V · --cx V · --base V · --ancho V · --alto V · --dur V · --cola V · --pop V · --rebotes V · --amp V · --decae V · --reposo V · --baja V · --color V · --sin-nube · --fps V · --png V · --sobre V · --t V · --sobre-out V · --tira V · --tira-out V · --tira-t V · --entra V · --sale V · --nota V · -…
- ⚠ (28-10, HERRAMIENTA H67 cuerpo ad1 V2) overlay con alfa ProRes 4444 sobre piezas bt709: el dorado #C8941E sale 2 niveles corrido (198,147,2…

### fonemas.py
`fonemas.py` · [ruta]
- uso: Contador de fonemas rioplatense + QA de RITMO sobre un .md de renovación. QUÉ MIDE EL RANGO, EN REALIDAD (medido en R32-c7, 2026-08-02): el motor **n…
- flags: texto · --md V · --min V · --max V · --alt · --min-cta V · --max-cta V · --disp V · --rango-duro
- ⚠ ⛔⛔ Un bloque «de 112-114 fonemas» (MAL CONTADO: tenía DÍGITOS) en un clip de 8 s (`"clip_s": 8`) puede llegar con el AUDIO CORTADO a los 8,…

### frase_por_plano.py
`scripts/verificar/frase_por_plano.py`
- uso: Qué DICE la referencia en cada plano — para mapear sus planos a NUESTRO guión por conteni…
- flags: --guion --hasta
- ⚠ Leandro pregunta por el guión de la referencia y se le contesta «no la transcribí» → mirar el disco antes; `frase_por_plano.py <T> <ref> --…

### fuentes_estilo.py
`scripts/remotion/fuentes_estilo.py`
- uso: fuentes_estilo.py — instancias ESTÁTICAS (un peso por archivo, familia con nombre propio)…
- flags: (sin flags detectables)

### fx_default.py
`scripts/comun/fx_default.py` · [ruta]
- uso: Default del `fx` de una pieza SIN `fx` explícito en su `_edicion.json` (20-10, Leandro: «NUNCA LUZ en los videos»). Regla: `reglas/TRANSICIONES-RITMO…
- flags: (sin flags detectables)

### fx_pass.py
`SK/edicion-aroll/scripts/fx_pass.py` · [ruta]
- uso: FX PASS estándar del estudio — la última capa de todo creativo a-roll. Aplica, en una sola pasada de ffmpeg y sobre el render ya subtitulado: 1. aper…
- flags: src · out · --cuts V… · --cuts-from-timeline V · --every V · --salvo V… · --min-sep V · --saltos-luz · --no-audio · --solo-apertura · --sfx-vol V · --crf V · --zoom V · --zoom-frames V · --apertura {agresiva,estandar,off,whip,zoom_in_borroso} · --zoom-in V · --zoom-in-frames V · --sin-whoosh · --leak-speed V · --apertura-sfx V · --apertura-ataque V · --luz-ms [T=MS…]
- ⚠ (28-10, HERRAMIENTA merge) `test_apertura_fx.py` cae con UnicodeEncodeError (cp1252, «≈») y con `PYTHONIOENCODING=utf-8` da 1 FALLA «fx_pas…

### golden_comparar.py
`scripts/verificar/golden_comparar.py`
- uso: golden_comparar.py A.mp4 B.mp4 — ¿la salida es «la misma calidad»? (auditoría 24-10, N13)…
- flags: a · b · --ass-a V · --ass-b V · --nivel {T0,T1,T2} · --json · --reencodar-a [CRF]

### gpu_lock.py
`scripts/comun/gpu_lock.py` · [ruta]
- uso: gpu_lock.py - un solo trabajo de GPU a la vez entre procesos (RTX 4060 Ti, 8 GB; hubo MemoryError), y UN solo Whisper cargado en toda la máquina (07-…
- flags: --estado
- ⚠ (24-10, COORDINADOR) Un test con GPU (`test_voz_escondida`, Whisper) corrido durante el cierre de otra pieza hizo fallar `espacio_libre` (c…

### hoja_broll.py
`scripts/verificar/hoja_broll.py`
- uso: hoja_broll.py — AUDITORÍA MANUAL de los b-roll de una pieza ya entregada: una hoja con un…
- flags: --out
- ⚠ (18-10, COORDINADOR) CUERPO LOTAPA (H40, va en los 10 completos): «cura no hay» muestra un frasco de vidrio (C01) y «el ruido blanco lo tap…

### hook_mas_cuerpo.py
`scripts/componer/hook_mas_cuerpo.py` · [ruta]
- uso: Hook (final_sinmusica) + CUERPO sin música, con UNA sola pista de música de punta a punta (H21, 10-10). Uso: python scripts/componer/hook_mas_cuerpo.…
- flags: proyecto · ads · --cuerpo V · --out-dir V · --luz · --sin-luz · --relleno-crudo · --musica-cuerpo V · --ignorar-sinmusica-viejo · --sin-insert · --musica V · --cuerpo-pieza V · --hook V · --sufijo V
- ⚠ (07-11) «ningún clip repetido en el video»: broll_reuso_founder REP nunca miró el `broll` del job.json, y las réplicas no FOUNDER no tienen…

### hook_mas_cuerpo_sufijo.py
`scripts/componer/hook_mas_cuerpo_sufijo.py`
- uso: hook_mas_cuerpo_sufijo.py -- hook_mas_cuerpo.py CONSERVANDO el SUFIJO del cuerpo (la endc…
- flags: --cuerpo --sin-whoosh
- ⚠ (12-10, COORDINADOR, R75) `identificar_musica.py --completo` y `elegir_broll.py --help` llamados a mano revientan `UnicodeEncodeError cp125…

### hook_pip_founder.py
`scripts/componer/hook_pip_founder.py`
- uso: hook_pip_founder.py — el HOOK del FOUNDER con la persona CHICA en una esquina sobre un fo…
- flags: argv[1..1] posicionales
- ⚠ `hook_pip_founder` da 2 CUADRO INTRUSO a mitad de un fondo (no en un t1) que NO se van cambiando de clip/`in`; el `av_nosubs` original da 0…

### huecos_broll.py
`scripts/verificar/huecos_broll.py` · [ruta]
- uso: huecos_broll.py — ¿dónde corre el talking-head SOLO más de N s? (Leandro 29-09, FOUNDER GON: «no pasar más de 5 segundos sin b-roll… cuando deja de s…
- flags: edit · pieza · --max V · --video V · --legacy
- ⚠ (07-10 R4-SUSC ad5, atajo) Pieza de 16 s con verde + 2 cutaways + zoom + card sin `marco_pip`/`split_aroll` → Matte sólo de la ventana (97 …

### iconos_aplicar.py
`scripts/componer/iconos_aplicar.py` · [ruta]
- uso: iconos_aplicar.py — aplica `<adN>/edit/iconos_tachados.json` sobre final_txt.mp4 (26-10, H49 ad4). IDEMPOTENTE. python scripts/componer/iconos_aplica…
- flags: --dry --items --out-video --video
- ⚠ (26-10, EDITOR H49 ad1/ad3/ad4, cambio de música) 1) `editar.py --desde subs` YA deja el mp4 nuevo en FINAL CLAUDE (pisa el viejo): el back…

### iconos_blancos.py
`scripts/componer/iconos_blancos.py`
- uso: iconos_blancos.py — ÍCONOS BLANCOS (glifo blanco + nube negra, SIN tarjeta) con un TACHÓN…
- flags: --size V · --x0 V · --y V · --p V · --png V · --fondo V · --t0 V · --tacha DESDE HASTA · --hasta V · --pop V · --salida V · --fps V · --cruz-color V · --overlay V
- ⚠ (28-10, HERRAMIENTA H67-R1 ad5, ícono de cama tachado) `iconos_tachados.py` no traía cama ni estilo blanco (tarjeta blanca + navy/azul/nara…

### iconos_tachados.py
`scripts/componer/iconos_tachados.py`
- uso: iconos_tachados.py — ÍCONOS planos (sin texto) que entran de a uno (pop) y a los ~0,3 s s…
- flags: --video V · --out-video V · --items V · --y V · --size V · --gap V · --x0 V · --cruz-delay V · --pop V · --cruz-color V · --hasta V
- ⚠ (17-10, editor, H40 ad10) Pedido de íconos (audífono/parlante/pastillas) que entran y se TACHAN sobre el a-roll: ningún paso de `editar.py`…

### identificar_musica.py
`scripts/musica/identificar_musica.py` · **.venv-voz**
- uso: Identificar la canción de fondo de un video/audio — aguanta voz encima y SFX sueltos. Cor…
- flags: entrada · --ventana V · --paso V · --max V · --basta V · --completo · --sin-separar · --json V · --guardar-musica V
- ⚠ `matte_matanyone` muere con `_ArrayMemoryError` / `Cannot allocate memory` / segfault aunque haya GB de RAM libres (30-09: 4 de 6 corridas …

### inicio_de_toma.py
`scripts/verificar/inicio_de_toma.py` · [ruta]
- uso: inicio_de_toma.py — ¿alguna toma de una grabación REAL (FOUNDER) quedó cortada en la PRIMERA palabra? (16-10) ⛔ POR QUÉ (gemelo de `fin_de_toma.py`, …
- flags: --sin-whisper --todo
- ⚠ (16-10, agente corrección LOTAPA) FOUNDER: una toma ARRANCA tarde («…s, afloja el zumbido», LOTAPA ad1 03; H40 ad3 «Con el zumbido» sin «Co…

### insert_cerca.py
`scripts/verificar/insert_cerca.py` · [ruta]
- uso: insert_cerca.py — control del cierre (HF, piloto 22-10, Leandro): el insert flotante va APILADO pegado a lo que se lee/mira. python scripts/verificar…
- flags: proyecto · pieza · --aviso-px V · --base V
- ⚠ (22-10) insert flotante al fondo del cuadro, lejos de la cabeza (H46 ad9: ~400 px de hueco) → y por espacio_libre.py (cuello+sub+35); autom…

### insert_oido.py
`scripts/componer/insert_oido.py` · [ruta]
- uso: insert_oido.py — pega el INSERT DEL OÍDO (imagen con zoom lento, recuadro SIN borde) sobre un video, desde `adN/edit/_insert_oido.json`. python scrip…
- flags: proyecto · pieza · --video V · --out V · --json V · --seco · --fade V
- ⚠ (25-10) pieza que necesita el insert del oído (u otro insert de imagen) y la imagen no está (`insert/` vacía desde el borrado del 24-10) → …

### insert_pantalla_completa.py
`scripts/componer/insert_pantalla_completa.py`
- uso: insert_pantalla_completa.py — pega una IMAGEN o un VIDEO extraído de una referencia a pan…
- flags: --aplicar --modo
- ⚠ `insert_recuadro.py` dice «NO ENTRA arriba de la cabeza» en el CTA de un FOUNDER aunque el resto de la pieza sí tenía banda libre (ad8: pel…

### insert_recuadro.py
`scripts/componer/insert_recuadro.py`
- uso: insert_recuadro.py — pega una IMAGEN FIJA o un CLIP DE VIDEO (extraído de una referencia …
- flags: imagen · --video V · --out-video V · --desde V · --hasta V · --ancho-pct V · --y V · --in IN_ · --out-png V · --con-borde · --alargar · --fade V · --pegado {abajo,arriba,auto} · --info-json V
- ⚠ Un `insert_recuadro.py` con un VIDEO (no imagen) deja el stream de VIDEO estirado hasta `desde+hasta+0,5 s` (en un caso: 116 s en vez de 62…

### inserts_detras.py
`scripts/componer/inserts_detras.py` · [ruta]
- uso: inserts_detras.py — N inserts de VIDEO (o imagen) DETRÁS de la persona, sobre el A-ROLL FULL (30-10, Leandro: «que 1 video de la próx renovada use en…
- flags: edit · spec · --dry · --sugerir · --t0 V · --t1 V · --fuentes V… · --in [INS…] · --aspecto V · --solape V · --lados V · --escribir
- ⚠ (30-10, HERRAMIENTA · inserts detrás, copia de H68-R2 ad4) `inserts_detras.py --sugerir` ponía los recuadros en el pecho: la «altura de ore…

### intentos_repetidos.py
`scripts/verificar/intentos_repetidos.py` · [ruta]
- uso: Frase REPETIDA dentro de una toma (grabación real) → qué intento queda y qué `removed` lo deja. python scripts/verificar/intentos_repetidos.py <PROYE…
- flags: --sin-whisper
- ⚠ (08-10) Frase dicha 3 veces entregada con los 3 intentos y todo en verde (R4-MADRE ad2 03: «y a los 3 meses te preguntan…») → transcribir p…

### interlineado_cartel.py
`scripts/verificar/interlineado_cartel.py` · [ruta]
- uso: interlineado_cartel.py (22-10, Leandro: «los renglones siempre deben estar juntos») — gate del cartel RENDERIZADO. Mide en el PNG del cartel (`edit/f…
- flags: --png
- ⚠ (22-10, EDITOR H46 ad9 v4) Cartel con «3» a escala 2,5 (`--palabras-estilo`): renglones SEPARADOS (hueco de tinta 106 px vs 38 normal; Lean…

### karaoke_vs_kbold.py
`scripts/verificar/karaoke_vs_kbold.py` · [ruta]
- uso: Gate NO declarable (21-10): karaoke y k-bold JAMAS juntos; en FOUNDER H36/H45/H46/H49 ninguno de los dos. Uso: python scripts/verificar/karaoke_vs_kb…
- flags: (sin flags detectables)
- ⚠ (21-10, EDITOR) H36 ad10 rojo `broll_reuso_founder` por un pitido (3D_ear_with_blood_flow) ya usado en otro FOUNDER; k-bold+karaoke heredad…

### lamina_oido.py
`scripts/componer/lamina_oido.py`
- uso: lamina_oido.py — LÁMINA ANATÓMICA del oído (póster de consultorio) con ondas ROJAS que sa…
- flags: --out V · --lado V · --variantes V… · --dur V · --fps V · --sin-pop · --tira V · --cuadros V · --forzar
- ⚠ (28-10, HERRAMIENTA Opus H68 visuales) 1) pop con sobrepaso (escala > 1) sobre una placa OPACA reventaba el cuadro 2) un error de ffmpeg ap…

### leer_entregable.py
`scripts/verificar/leer_entregable.py`
- uso: LECTURA DE COHERENCIA (reglas/FOUNDER-GRABACION-REAL.md §6): transcribe el ENTREGABLE con…
- flags: --out
- ⚠ Founder: entre dos oraciones de la MISMA toma quedan 2-3 s de ruido sin voz (deja el vaso, golpes) que el VAD no recorta (02-10, R3-GOTAS t…

### leer_frames.py
`scripts/verificar/leer_frames.py`
- uso: Interpretación VISUAL delegada: un modelo de Google (API Gemini) lee cuadros y devuelve J…
- flags: --help --local --modelo --pregunta --tanda
- ⚠ (24-10) Ref con PIP al CENTRO + 4 imágenes de b-roll de arranque (H62-HOOK5, Leandro 24-10) analizada como «n=4 personas, ancho 49 %» y el …

### letterbox.py
`scripts/componer/letterbox.py`
- uso: letterbox.py — formato LETTERBOX por tramo (25-10, de analisis/refs-edicion-2026-10-23/fa…
- flags: edit · --tramo T0 T1 · --ventana-y V · --ventana-alto V · --crop-y V · --difuminado V · --cita V · --fuente V · --cita-renglones V · --cita-pct V · --zoom T0 T1 F [seco|mantener] [T0 T1 F [seco|mantener]…] · --ancla-y V · --barras {blancas,negras}
- ⚠ (25-10) (25-10, COORDINADOR H65 ad1) El letterbox se entregó con sub de una línea + eventuales sueltos; Leandro: «usaste el formato letterb…

### letterbox_sin_cita.py
`scripts/componer/letterbox_sin_cita.py`
- uso: letterbox.py — formato LETTERBOX por tramo (25-10, de analisis/refs-edicion-2026-10-23/fa…
- flags: edit · --tramo T0 T1 · --ventana-y V · --ventana-alto V · --crop-y V · --difuminado V · --cita V · --fuente V · --cita-renglones V · --cita-pct V · --zoom T0 T1 F [seco|mantener] [T0 T1 F [seco|mantener]…] · --ancla-y V · --barras {blancas,negras}

### leyenda_legal.py
`scripts/componer/leyenda_legal.py`
- uso: leyenda_legal.py — quema la LEYENDA LEGAL (texto del cliente, docx) ANTES de subs (26-10,…
- flags: video_in · video_out · --desde V · --hasta V · --fs V · --y V · --ancho V · --x V · --sombra · --fuente V · --texto V · --color {auto,blanco,negro}
- ⚠ (26-10, EDITOR H49 ad7) Leyenda legal (115 car., 34 px, docx) como cartel: `cartel_caracteres` (≤22 car./renglón, letra ≥40 px) e `interlin…

### leyenda_legal_aplicar.py
`scripts/componer/leyenda_legal_aplicar.py` · [ruta]
- uso: leyenda_legal_aplicar.py — quema la leyenda legal declarada en `_edicion.json[adN].leyenda_legal` sobre `edit/av_nosubs.mp4`, IDEMPOTENTE (26-10). Lo…
- flags: --ancho --desde --dry --fs --hasta --sombra --texto --x --y
- ⚠ (26-10, HERRAMIENTA H49) Dos scripts casi iguales de leyenda legal (`leyenda_legal.py` ad7 y `_x` ad1) y quemarla era a mano sobre av_nosub…

### liberar_disco.py
`scripts/sistema/liberar_disco.py` · [ruta]
- uso: liberar_disco.py — cuánto espacio hay en C:, QUÉ lo ocupa y qué se puede liberar sin riesgo. Borra SÓLO con --aplicar y sólo las categorías que se le…
- flags: --aplicar --intermedios --necesito --solo
- ⚠ (07-10, PARCHE) Disco C: con 226 MB libres al empezar → Las pruebas trabajan SIN copias grandes: los mp4 del proyecto se leen en sitio y se…

### limpiar_comentarios.py
`scripts/componer/limpiar_comentarios.py`
- uso: limpiar_comentarios.py — cards de comentario SIN FONDO (Leandro 20-10). Para cada imagen …
- flags: --solo V · --forzar · --dir V
- ⚠ (20-10, HERRAMIENTA comentarios sin fondo) causa raíz de los «contornos negros» y del damero en cards de comments/ → `cargar_card()` (alfa …

### linea_de_tiempo.py
`scripts/verificar/linea_de_tiempo.py`
- uso: LINEA DE TIEMPO de una referencia: en que PALABRA / frase / parte del guion entra y sale …
- flags: carpeta · --ref V · --json V · --transcript V · --out V

### linea_tiempo_placa.py
`scripts/componer/linea_tiempo_placa.py`
- uso: linea_tiempo_placa.py — LÍNEA DE TIEMPO animada con código, partida en PLANOS (mitad de A…
- flags: --out-dir V · --nombre V · --cortes V… · --dur V · --hitos HITOS [HITOS…] · --etiquetas ETIQUETAS [ETIQUETAS…] · --encuadres ENCUADRES [ENCUADRES…] · --cola V · --espera V · --zona ZONA ZONA · --ventana VENTANA VENTANA · --cerrado-ancho V · --medio V · --travelling V · --sin-latido · --alto-l V · -…
- ⚠ (28-10, HERRAMIENTA Opus H68 visuales) Red Hat Display 800 «no está» (no hay ExtraBold.ttf) → ✅

### lista_carteles.py
`scripts/verificar/lista_carteles.py`
- uso: lista_carteles.py — lista ordenada de TODO el texto quemado de una pieza (subtítulo + des…
- flags: argv[1..1] posicionales · --max --modos --out

### mapear_pieza.py
`scripts/verificar/mapear_pieza.py`
- uso: mapear_pieza.py — UN comando: clip -> bloque resuelto, apenas llegan los clips de una pie…
- flags: --help --ver
- ⚠ (23-10, EDITOR prep-h60) Preparar un FOUNDER nuevo con el NOMBRE pelado: `prellenar_edicion.py FOUNDER-H60-RENOVADA-7` no escribió nada (re…

### marco_pip.py
`scripts/componer/marco_pip.py`
- uso: marco_pip.py — compone un a-roll ENMARCADO sobre un fondo (madera) + PIPs de croma + carteles + inserts a pantalla completa, y re-mezcla la voz con l…
- flags: argv[1..1] posicionales
- ⚠ (04-10) muestra de un cartel de hook compuesto (`marco_pip`) para comparar → copia de `edit/` (recortar `video_concat`/`spine` a 6,5 s es o…

### matte_matanyone.py
`scripts/componer/matte_matanyone.py` · **.venv-matanyone/env**
- uso: matte_matanyone.py — quitar el fondo de un video dejando la PERSONA y lo que tenga EN LA …
- flags: video · --mascara V · --solo-persona · --desde V · --max V · --out V · --rgba · --sin-placa · --sin-verde · --sin-rvm · --sin-descontaminar · --sin-gate · --solo-mascara · --rapido · --sistema-viejo · --motor-objeto {sam,matanyone} · --detector {yolo,isnet} · --sam-todos-los-tramos
- ⚠ Dos corridas de `matte_matanyone` a la vez → `_ArrayMemoryError` (3 MiB) (30-09) → De a UNA por vez — ⭐ desde 06-10 lo hace el MOTOR: `matt…

### matte_pip.py
`scripts/componer/matte_pip.py`
- uso: matte_pip.py — máscara de la PERSONA (rembg) para un PIP de alguien que NO está en croma.…
- flags: argv[1..1] posicionales · --rehacer
- ⚠ `matte_pip.py` con `modelo: isnet-general-use` sobre un video ENTERO (70+ s) falla con `bad allocation` / `LLVM ERROR` / `MemoryError` a mi…

### matte_remap.py
`scripts/componer/matte_remap.py`
- uso: matte_remap.py — re-ubica un MATTE ya hecho (MatAnyone) sobre un video_concat NUEVO más c…
- flags: argv[1..3] posicionales · --mapa
- ⚠ (13-10 H32 ad10 CORRECCION, editor) 1) Corte que se come la 1.ª palabra: el clip empezaba en `ini` 0,05 y el «Si» está en 0,00-0,08 del cru…

### medir_altura_letra.py
`scripts/verificar/medir_altura_letra.py`
- uso: medir_altura_letra.py — mide en PÍXELES la tinta de un texto renderizado (imagen o cuadro…
- flags: src · --t V · --tinta {oscura,clara} · --umbral V · --roi V
- ⚠ (17-10) Cuerpo FOUNDER FINDEANO: «+5.000», «más», «60 días de» al 45 % y una placa final con texto diminuto; Leandro: «el primer renglón es…

### medir_piso.py
`scripts/audio/medir_piso.py`
- uso: Piso de ruido de cada .wav de una carpeta: cuánto queda en las pausas vs. la voz. python …
- flags: argv[1..1] posicionales

### medir_zoom.py
`scripts/verificar/medir_zoom.py`
- uso: medir_zoom.py — mide SIN mirar frames la escala por cuadro de un zoom progresivo (zoom_tr…
- flags: argv[1..4] posicionales · --ancla --cy

### micro_plano.py
`scripts/verificar/micro_plano.py` · [ruta]
- uso: micro_plano.py — GATE del cierre (10-10, H22 ad6 «corte bug»): ningún PLANO del entregable dura < 0,3 s. python scripts/verificar/micro_plano.py <pro…
- flags: --sin-scene --video
- ⚠ (11-10 H21 ad2, editor) `micro_plano` ROJO 7.267-7.400 (4 cuadros de a-roll al final): el último cutaway terminaba en el fin de la voz y el…

### musica_cambiar.py
`scripts/componer/musica_cambiar.py` · [ruta]
- uso: musica_cambiar.py — cambia la MÚSICA de una pieza a-roll YA construida, sin rehacer el build (V19c, editor de retoques). python scripts/componer/musi…
- flags: tanda · pieza · --archivo V · --vol-db V · --seco · --solo-job
- ⚠ (24-10) parche_ventana --aplicar da NO SOPORTADO en cartel, sub, b-roll, quitar y pausa (F3b: todas las pruebas) → ruta por tipo: cartel → …

### musica_referencias.py
`scripts/musica/musica_referencias.py` · **.venv-voz** · [ruta]
- uso: Música de las REFERENCIAS de una renovada réplica: verificar cuál tiene música y aislarla (sin voz). Regla (Leandro 30-09, R68): cada pieza que repli…
- flags: tanda · --tanda NOMBRE · --mapa V · --identificar · --rehacer
- ⚠ (05-10) En la música de una réplica se oye (o se intuye) la voz de la persona de la referencia, sobre todo en los tramos mudos → (1) mientr…

### musica_registro.py
`scripts/componer/musica_registro.py`
- uso: musica_registro.py — qué música tiene MEZCLADA el entregable de una pieza (26-10, FOUNDER…
- flags: (sin flags detectables)
- ⚠ (29-10, AGENTE prep-h69-r2) Para PERMUTAR la pool de música de una R (regla 29-10) hay que juntar las pistas de los completos de las otras …

### musica_sin_aroll_ref.py
`scripts/musica/musica_sin_aroll_ref.py`
- uso: musica_sin_aroll_ref.py — la música EXTRAÍDA de una referencia, con su A-ROLL (la persona…
- flags: --db --fade --tramos
- ⚠ (16-10, HERRAMIENTA) Tras renombrar la carpeta de una tanda con el TIPO (`H29` → `H29-REF`, `FOUNDER-H39` → `FOUNDER-H39-FIN-DE-ANIO`) `est…

### mv_cara.py
`scripts/componer/mv_cara.py`
- uso: mv_cara.py — altura del SUBTÍTULO pegada a cabeza+cuello, MEDIDA, como `mv_zonas` (22-10 …
- flags: proy · pieza · --edit V · --paso V · --gap V · --lado {auto,abajo,arriba} · --ass V · --sin-escribir · --sin-afinar
- ⚠ (22-10 noche, HERRAMIENTA mv_cara) Poner el sub «a 32 px del cuello» con el `mv` calculado a ojo/por tinta daba 12-72 px reales; y el gate …

### ocultar_sub_huerfano.py
`scripts/verificar/ocultar_sub_huerfano.py` · [ruta]
- uso: ocultar_sub_huerfano.py — GATE del cierre (19-10, FINDEANO v4): todo intervalo de `job.ocultar_sub` debe coincidir con un texto en pantalla. python s…
- flags: (sin flags detectables)
- ⚠ (26-10, EDITOR H49 ad6) 1) `ocultar_sub_ok` como TEXTO en `_edicion.json` hace reventar `ocultar_sub_huerfano.py` (`ValueError … 'a'`, líne…

### onda_placa.py
`scripts/componer/onda_placa.py`
- uso: onda_placa.py — PLACA DE ONDA (video mudo, SIN texto): un TRAZO DE AUDIO sobre fondo oscu…
- flags: --out V · --estados V · --zoom V · --cola V · --costura V · --fundido V · --franja-y V · --fondo V · --grosor V · --seed V · --transcript V · --split-json V · --pisar · --delta V · --nota V · --tira V · --tira-t V · --cuadros V
- ⚠ (27-10, HERRAMIENTA) `numpy MemoryError` pidiendo 12,5 MiB con la RAM al 74 % dejó un mp4 a medias (13/18 cuadros) SIN sidecar → ✅

### orientacion_toma.py
`scripts/verificar/orientacion_toma.py`
- uso: orientacion_toma.py — ¿la toma / el entregable está AL DERECHO o ESPEJADO? Se MIDE con OC…
- flags: --paso
- ⚠ (13-10 R4-MADRE ad7 CORRECCION, editor) «Uno repetido + a-roll espejado» denunciado sobre el cuerpo: MEDIDO el cuerpo entregado está AL DER…

### overlay_alfa.py
`scripts/componer/overlay_alfa.py`
- uso: overlay_alfa.py — pega un overlay CON ALFA (video ProRes 4444 .mov/.webm, o PNG RGBA) sob…
- flags: overlay · --video V · --out-video V · --t0 V · --hasta V · --x V · --y V · --mantener · --crf V · --forzar
- ⚠ (28-10, HERRAMIENTA H67 cuerpo ad1 V1) card de captura con esquinas redondeadas: `insert_recuadro.py` hace `.convert("RGB")` y las esquinas…

### overlay_ventana.py
`scripts/verificar/overlay_ventana.py`
- uso: overlay_ventana.py - ¿el overlay pegado con overlay_alfa.py está EXACTAMENTE en su ventan…
- flags: con · sin · --caja V · --t0 V · --hasta V · --umbral V · --margen V
- ⚠ (28-10, EDITOR H68-DD ad1 F4) Sello pegado con `overlay_alfa.py --t0 42.8667 --hasta 44.5667` (tiempos del armado redondeados a 4 decimales…

### pagina_auditoria_broll.py
`scripts/verificar/pagina_auditoria_broll.py`
- uso: pagina_auditoria_broll.py — arma la PÁGINA de feedback (Artifact con base de datos) desde…
- flags: argv[1..1] posicionales

### palabras_timeline.py
`scripts/estado/palabras_timeline.py`
- uso: palabras_timeline.py - las PALABRAS de edit/timeline.json con su tiempo EN LA PIEZA (s/e)…
- flags: tanda · pieza · --desde V · --hasta V · --buscar V · --crudo
- ⚠ (28-10, EDITOR FOUNDER-CUERPO-H67-SI ad1, split+croma+pip+card+2 eventuales, plan hecho sobre el CRUDO) 1) `bordes_broll` ROJO (entradas DE…

### parchar_job.py
`scripts/verificar/parchar_job.py`
- uso: Parchea un `job.json` YA ARMADO, sin re-correr `armar_job`. # el default de la casa para …
- flags: --aire-lento --cortes --costura --musica --sacar --secciones --tail
- ⚠ Un take suena con chasquido al final → `tail` más corto en ese take, no en toda la pieza: `parchar_job.py <tanda> <pieza> --tail <clip> 0.0…

### parche_fv4_ventana.py
`scripts/audio/parche_fv4_ventana.py`
- uso: parche_fv4_ventana.py - el FV4 (voz aislada) se come una FRICATIVA ("nés" de "Tenés" en M…
- flags: --aplicar --fijo --offset --xf

### parche_integridad.py
`scripts/verificar/parche_integridad.py` · [ruta]
- uso: parche_integridad.py — GATES NO DECLARABLES del parche por ventana (Leandro 07-10: «lo que no debe de ninguna manera pasar y debes asegurarte es: des…
- flags: --viejo V · --nuevo V · --ventana VENTANA VENTANA · --cambio CAMBIO CAMBIO · --delta V · --edit V · --musica V · --musica-offset V · --av V · --lufs V · --bordes BORDES BORDES · --base V · --psnr-solape V · --sin-audio · --audio-copiado · --sin-musica
- ⚠ (16-10) R75-H19: `parche_ventana` falló en las 2 correcciones: ad5 (VO sobre b-roll) KeyError 'takes'; ad3 (a-roll) `parche_integridad` ROJ…

### parche_ventana.py
`scripts/componer/parche_ventana.py` · [ruta]
- uso: parche_ventana.py — CORRECCIÓN POR VENTANA: re-renderiza SÓLO lo corregido y empalma sin tocar el resto (Leandro 07-10). python scripts/componer/parc…
- flags: video · texto · fx · audio · proy · ad · --desde V · --hasta V · --auto-subs · --entregar-como V · --quitar T0 T1 · --ruido-declarado · --pausa V · --tipo {punto,coma} · --capas {texto,video,todo} · --salida V · --aplicar · --job-merge V · --split-json V · --edicion-merge V · --final-anterior V · --sin-capa-guardada · --audio-remix · --habla · --prueba-negativa {corrimiento,musica} · --psnr-solape V · --solo-ventana
- ⚠ (16-10) R75-H19: `parche_ventana` falló en las 2 correcciones: ad5 (VO sobre b-roll) KeyError 'takes'; ad3 (a-roll) `parche_integridad` ROJ…

### parche_vs_completo.py
`scripts/verificar/parche_vs_completo.py`
- uso: parche_vs_completo.py — PRUEBA del parche por ventana contra un render de REFERENCIA con …
- flags: proy · ad · --parche V · --split-json V · --job-merge V · --edicion-merge V · --cuadros-fx-desde V · --referencia V
- ⚠ (07-10, PARCHE) `render_ugc.py --desde-s/--hasta-s` como referencia da subtítulos corridos → Para tramos con ASS: `setpts=(N+F0)/(30*TB)` a…

### pausa_sfx.py
`scripts/componer/pausa_sfx.py`
- uso: pausa_sfx.py — abre una PAUSA entre dos palabras y pone un SFX adentro (p. ej. el pitido …
- flags: argv[1..1] posicionales
- ⚠ Después de re-correr el build desapareció algo que la pieza YA tenía (el pitido del hook de R64-c1, una composición, un PIP) → Antes de un …

### pausas_audio.py
`scripts/verificar/pausas_audio.py` · [ruta]
- uso: pausas_audio.py — las MINIPAUSAS reales de la voz (medidas en la onda, no en Whisper) y si un instante dado cae en una. python scripts/verificar/paus…
- flags: media · --min-ms V · --db V · --en V…
- ⚠ (06-10) `broll_vs_reglas.py` marca «a mitad de palabra» en cortes que Leandro dio por buenos (R68-ad5 hook 0,333/0,633, 67 ms). → Un rojo B…

### pausas_palabras.py
`scripts/verificar/pausas_palabras.py`
- uso: pausas_palabras.py — PALABRAS (Whisper, `adN/edit/transcripts/01.json`) + MINIPAUSAS real…
- flags: carpeta · piezas · --db V · --min-ms V
- ⚠ (29-10, AGENTE prep-h66-r2) 2.ª vez que una prep FOUNDER arma a mano «palabras + pausas» antes del build (H67: `contar.py`; H66 R2: script …

### pegar_comentario.py
`SK/edicion-aroll/scripts/pegar_comentario.py`
- uso: Reconstrucción de pegar_comentario.py (card overlay QA-comentario, face-aware, arriba de …
- flags: --fit-bottom --w --y
- ⚠ (20-10) (COORDINADOR) Leandro vio el DAMERO de «sin fondo» detrás de la card de comentario (H53 ad1) y contornos negros en otras → `limpiar…

### pegar_hook_solovoz.py
`scripts/componer/pegar_hook_solovoz.py`
- uso: FOUNDER R2-LEJO: pega hook + cuerpo con el audio del hook SOLO VOZ (arregla «Música DUPLI…
- flags: proyecto · pieza · --pad V · --cuts V · --musica V · --cuerpo V · --antes V · --spine V
- ⚠ (09-10, COORDINADOR) `voz_escondida` de una pieza PEGADA (R2-LEJO ad1-8: hook + `ALEJO-EDIT/CUERPO-CTA-ALEJO-split.mp4`) avisa «el guión no…

### pelo_aroll.py
`scripts/verificar/pelo_aroll.py` · **.venv-voz**
- uso: pelo_aroll.py — TOPE DEL PELO de quien habla, medido sobre el A-ROLL (sin b-roll, split n…
- flags: tanda · pieza · --desde V · --hasta V · --paso V
- ⚠ (21-10, HERRAMIENTA cartel en fases) `cartel_centro_hueco` daba «hueco 256 px» en H36 ad1 (real 429) y 545 en ad3 (real 363) → ✅

### pieza_info.py
`scripts/estado/pieza_info.py`
- uso: pieza_info.py — TODO lo que hay que saber de una pieza en ≤ 60 líneas, sin abrir JSON a m…
- flags: argv[1..4] posicionales · --help
- ⚠ (24-10, COORDINADOR) herramienta colgada 30 min (MCP sin respuesta) → buscar con `find FOUNDER guiones -maxdepth 5 -name …` o `broll_reuso_…

### ping_gemini.py
`scripts/verificar/ping_gemini.py` · **.venv-voz**
- uso: ping_gemini.py — ¿ANDA la API de Gemini desde esta PC? Un pedido mínimo por clave (y por …
- flags: --modelos MODELOS [MODELOS…]
- ⚠ (01-11, COORDINADOR prep H69 R3) `leer_frames.py` (Gemini por default) colgado: 9 cuadros pasaron los 280 s (exit 143) y antes cayó a gemma…

### placa_png.py
`scripts/componer/placa_png.py`
- uso: placa_png.py — una PLACA de `remotion/src/Placas.tsx` (comparacion · lista · titulo…) com…
- flags: --tipo V · --datos V · --caja V · --t V · --diseno V · --tema V · --estilo {robles,videomm} · --out V

### placas_color.py
`scripts/componer/placas_color.py`
- uso: placas_color.py — PLACAS de color (caja redondeada rellena + texto) sobre el `av_nosubs.m…
- flags: argv[1..1] posicionales
- ⚠ (04-10 R69-ad3) PIP de croma VERDE sobre b-roll (pieza entera): ¿qué `sim`? → medir en 8-10 cuadros (agujeros = persona con alfa<128; halo …

### planos_a_cuadros.py
`scripts/verificar/planos_a_cuadros.py`
- uso: Un cuadro por PLANO de cada referencia + manifiesto con todo lo que el sistema ya sabe de…
- flags: --cache-espacios --out
- ⚠ (07-11) planos_a_cuadros sobre REPLICAS-LEAN escribió «repetidos: []» en las 26 refs (S05 tiene 23 grupos) → planos_a_cuadros recalcula si …

### post_fx.py
`scripts/componer/post_fx.py` · [ruta]
- uso: post_fx.py — los pasos que se hacían A MANO después de `fx` (insert_recuadro, insert_oido, tono de tinnitus) pasan a ser una DECLARACIÓN en `_edicion…
- flags: tanda · pieza · --fase V · --plan · --aplicar · --agregar PASO · --quitar V · --limpiar · --out V · --imagen V · --desde V · --hasta V · --ancho-pct V · --y V · --fade V · --in IN_ · --con-borde · --t0 V · --t1 V · --db V · --sonido V · --desde-tramo-que-dice PALABRA · --tramo-min V · --ocurrencia V · --set clave=valor
- ⚠ (28-10, HERRAMIENTA) `cuadro_intruso` ROJO justo antes de un cartel o eventual: 2-3 cuadros sin sub ni texto (H66, cuadros 776-777) → `post…

### prefijo_sufijo.py
`scripts/componer/prefijo_sufijo.py`
- uso: prefijo_sufijo.py -- ANTEPONE un plano mudo (b-roll con SFX) y POSPONE una placa (endcard…
- flags: --fuentes --musica --sin-fuentes
- ⚠ (05-10) Réplica con la música sonando bajo un a-roll que en la referencia habla SIN música (R70-ad4) → medir dónde entra la música en la re…

### prellenar_edicion.py
`scripts/guion/prellenar_edicion.py` · [ruta]
- uso: prellenar_edicion.py — completa en `<TANDA>/_edicion.json` lo DERIVABLE de cada pieza, sin pisar nada. python scripts/guion/prellenar_edicion.py <TAN…
- flags: tanda · --seco · --piezas V · --sin-musica · --comparar
- ⚠ (23-10, EDITOR prep-h60) Preparar un FOUNDER nuevo con el NOMBRE pelado: `prellenar_edicion.py FOUNDER-H60-RENOVADA-7` no escribió nada (re…

### presencia_capas.py
`scripts/verificar/presencia_capas.py` · [ruta]
- uso: presencia_capas.py — GATE del cierre, NO declarable (24-10, § G / B2 del MAPA-PASOS-FUERA-DE-RUTA): mide que lo que se DECLARÓ esté de verdad en el m…
- flags: tanda · pieza · --video V · --base V · --solo {a,b,c} · -v
- ⚠ (24-10, § G) Los pasos post-fx (recuadros, oído, tono) se corrían a mano y un `--desde subs\ → ✅ se declaran con `post_fx.py --agregar`; `e…

### preset_abajo_mayus.py
`scripts/verificar/preset_abajo_mayus.py` · [ruta]
- uso: preset_abajo_mayus.py — GATE: el renglón de ABAJO de un preset de dos renglones va SIEMPRE en MAYÚSCULAS. python scripts/verificar/preset_abajo_mayus…
- flags: --incluir
- ⚠ (07-10, HERRAMIENTA) Renglón de abajo de un preset en minúsculas («MÁS DE 5000 / personas») → `presets_texto.abajo_mayus` + `preset_abajo_m…

### qa_caption_face.py
`scripts/watcher/qa_caption_face.py` · [ruta]
- uso: REGLA DURA (Leandro 2026-09-19): los CAPTIONS/subtítulos JAMÁS sobre la cara. Método CONFIABLE = por DIFERENCIA (no por brillo ni por mv): se compara…
- flags: (sin flags detectables)
- ⚠ `capa_vs_persona.py` sobre los SUBTÍTULOS da ROJO contra una persona de B-ROLL de fondo (R67-c4: sub centrado sobre el mentón/cuello del pa…

### qa_clips_generados.py
`qa_clips_generados.py` · [ruta]
- uso: QA de una tanda de clips recién generados, ANTES de editar. python qa_clips_generados.py "<carpeta del proyecto>" guiones/<tanda>.md Corre los cuatro…
- flags: (sin flags detectables)
- ⚠ `qa_clips_generados.py` dice «no encuentro carpetas adN ni cN en …\R67\c2» → Pasar la RAÍZ: `python qa_clips_generados.py "C:/Users/user/Do…

### qa_contraste_render.py
`qa_contraste_render.py` · [ruta]
- uso: ¿CUÁNTA SOMBRA HACE FALTA? — se mide sobre el RENDER y se escala hasta que pasa (2026-08-28). python qa_contraste_render.py "<proyecto>" [adN ...] --…
- flags: --estilo --instantes --tmp
- ⚠ Whisper oyó «formuló Mentra» como «fórmula o me entra» y `ugc_dinamico` dice «no pude ubicar la frase» tras un `fix_seq` de 4→2 palabras (a…

### qa_cortes.py
`qa_cortes.py` · [ruta]
- uso: ¿Está bien cortado cada take? — la ONDA + lo que Whisper dice que quedó detrás. Es la versión automatizada de lo que uno hace a ojo en CapCut: mirar …
- flags: argv[1..1] posicionales
- ⚠ `editar.py --desde job` da TODO VERDE con MENOS takes que clips (R2-GON ad7 30-09: 4 takes/34 s de 6 clips/54 s) → tras la Fase A, comparar…

### qa_final_video.py
`scripts/watcher/qa_final_video.py` · [ruta]
- uso: REGLA DURA (Leandro 2026-09-19): al terminar la edición de TODO video, correr esta verificación sobre el ENTREGABLE final. Transcribe con Whisper med…
- flags: (sin flags detectables)
- ⚠ `qa_final_video.py` muere con `Segmentation fault` (`rc=3221225477`/139) y CERO output, en un archivo que decodifica bien (`ffprobe`/`ffmpe…

### qa_orden_bloques.py
`qa_orden_bloques.py` · [ruta]
- uso: ¿Cada take está en SU bloque, o hay dos que se pueden haber dado vuelta? Es el control que faltaba entre `qa_clips_generados` y `build.py`, y mide al…
- flags: argv[1..2] posicionales
- ⚠ `qa_orden_bloques` rojo con todos los takes en score 1.00 contra el bloque siguiente → Confirmar cuál falta y pedir el clip. No reordenar n…

### qa_subs_guion.py
`qa_subs_guion.py` · [ruta]
- uso: Diff palabra por palabra del GUIÓN contra lo que va a quedar en el CARTEL. Corre entre el build y `subs.py`, y es el último control antes de quemar l…
- flags: argv[1..2] posicionales
- ⚠ En una pieza dualcast cuyo guión trae el formato `ROL: texto` (`A: … / VO: …`), `qa_subs_guion.py` marca diffs contra el guión que no son d…

### quitar_tramo.py
`scripts/componer/quitar_tramo.py`
- uso: quitar_tramo.py — «sacar un tramo de una toma» de una pieza FOUNDER YA COMPUESTA, en UN c…
- flags: argv[1..3] posicionales · --aplicar --base-cuadros --cabeza --contra --desde --dry --fondos --reemplazar --seguir --sin-cierre --sin-compuesto --solo --whisper
- ⚠ `quitar_tramo.py` (02-10): Whisper cargado en el MISMO proceso → el FV4 / ffmpeg / build siguientes mueren con «CUDA out of memory», «not e…

### reaplicar_tras_build.py
`scripts/componer/reaplicar_tras_build.py` · [ruta]
- uso: reaplicar_tras_build.py — re-aplica SOLO lo declarado que un build pisa en `edit/av_nosubs.mp4` (26-10, H49 ad1/ad8/ad10). python scripts/componer/re…
- flags: --aplicar --dry
- ⚠ (26-10, EDITOR H49 ad8) 1) `job.json` quedó con la música del build de prep (≠ `_edicion.music`): `parchar_job.py --musica FeelIt.WAV`. 2) …

### rearmar_hook_founder.py
`scripts/componer/rearmar_hook_founder.py`
- uso: rearmar_hook_founder.py — UN comando que rearma un hook de FOUNDER ALEJO COMPLETO (hook +…
- flags: adh · --salida V · --entregar
- ⚠ ⛔ La fila de arriba («NO poner `-shortest`») no es pareja entre piezas — al armar `rearmar_hook_founder.py` (27-09) se midió que lejo1 y le…

### rebobinar_overlay.py
`scripts/componer/rebobinar_overlay.py`
- uso: rebobinar_overlay.py — overlay «REBOBINAR» con alfa (ProRes 4444): ⏪ blanco + barra dorad…
- flags: --out V · --dur V · --cola V · --x V · --y V · --ancho-icono V · --barra-fin V · --p-desde V · --p-hasta V · --lineas V · --alfa-lineas V · --sub-banda SUB_BANDA SUB_BANDA · --semilla V · --fps V · --sobre V · --sobre-vel V · --tira V · --cuadros V · --forzar
- ⚠ (28-10, HERRAMIENTA Opus H68 visuales) 1) un «Sí» de `leer_frames` a «¿parece un animal?» sin el porqué (era la cóclea = «caracol») 2) este…

### recomponer_verdes.py
`scripts/componer/recomponer_verdes.py` · [ruta]
- uso: recomponer_verdes.py — tras un (re)build, vuelve a componer SOLO las PANTALLAS VERDES (Gonza recortado con MatAnyone sobre un fondo de b-roll: `edit/…
- flags: --job --sin-split
- ⚠ (08-10, COORDINADOR · verdes_auto) Cada `--desde build` / «rebuild 1/2» borraba las pantallas verdes y el agente repetía a mano marco_pip →…

### recortar_cabeza.py
`scripts/componer/recortar_cabeza.py`
- uso: recortar_cabeza.py — recorta la CABEZA (y opcionalmente la cola) de un clip de a-roll SIN…
- flags: --cola --dry --help --ss
- ⚠ (12-10, EDITOR R75-ad2) `aire_bloques` «cabeza larga» +35-75 ms en clips Veo 8 s; `recortar_cabeza --ss` = el EXCESO medido, y NO re-recort…

### recortar_tramos_vo.py
`scripts/audio/recortar_tramos_vo.py`
- uso: Recorta tramos de un VO (silencios) AGUAS ARRIBA de build_av.py y desplaza el transcript.…
- flags: argv[1..3] posicionales
- ⚠ ⛔ VO sobre b-roll con TODO verde y el entregable dice «foros de Si pasaste» / «origen. Cada uno» (R68-ad3 03-10: se comió «-tus» de Tinnitu…

### remap_compose.py
`scripts/componer/remap_compose.py`
- uso: remap_compose.py — re-ubica los tiempos de compose.json cuando el BUILD cambió el largo d…
- flags: argv[1..1] posicionales
- ⚠ FOUNDER corrección de una pieza ya compuesta con pantallas verdes a mano (R4-MADRE ad4 07-10): `editar.py --desde build` BORRA las pantalla…

### remap_cuadros.py
`scripts/componer/remap_cuadros.py`
- uso: remap_cuadros.py — lleva los tiempos de TODAS las capas de una pieza FOUNDER al timeline …
- flags: --aplicar --desde --fin-nuevo --hasta

### remap_tiempos.py
`scripts/componer/remap_tiempos.py`
- uso: remap_tiempos.py — lleva los tiempos de TODAS las capas de una pieza FOUNDER al timeline …
- flags: argv[1..2] posicionales · --aplicar
- ⚠ (22-10, EDITOR CUERPO-FAMILIA ad1 B-v7, recorte de pausa + splits alternados) 1) `split_aroll` con `orden:clip_arriba` revienta `ValueError…

### render_ugc.py
`scripts/remotion/render_ugc.py` · [ruta]
- uso: render_ugc.py — ugc-dinámico con REMOTION (Leandro 02-10: «quisiera que ugc-dinámico sea con REMOTION… lo único para criticarle [al ejemplo] es que l…
- flags: tanda · pieza · --palabra {gdr1,todos,ninguno} · --anim {ejemplo,medida} · --estilo {robles,videomm} · --solo-props · --robles · --desde-s V · --hasta-s V · --solo-capa · --guardar-capa · --sin-guardar-capa
- ⚠ Parsear `master.ass` a mano da texto con «1354)\fsp…» o IndexError (03-10) → quitar `{…}` ANTES de `split(",", 8)` y deduplicar por (t0, t1…

### renombrar_comentarios.py
`scripts/componer/renombrar_comentarios.py` · **.venv-voz**
- uso: renombrar_comentarios.py — nombra cada captura de comentario con el TEXTO que muestra (OC…
- flags: --carpeta V · --aplicar · --nombres V · --solo V

### renombrar_tanda.py
`scripts/sistema/renombrar_tanda.py`
- uso: renombrar_tanda.py — renombra la carpeta de trabajo de una tanda (le agrega el TIPO de renovada, 16-10, Leandro) y reescribe las RUTAS escritas dentr…
- flags: --aplicar

### rojos_por_gate.py
`scripts/estado/rojos_por_gate.py` · [ruta]
- uso: rojos_por_gate.py — cuántos ROJOS dio cada CONTROL (gate), en cuántas piezas y tandas, y cómo terminó cada uno. 0 tokens. python scripts/estado/rojos…
- flags: --desde V · --hasta V · --tanda V · --control V · --top V · --json · --incluir-pruebas

### rotulo_dia.py
`scripts/componer/rotulo_dia.py` · [ruta]
- uso: rotulo_dia.py — el RÓTULO GRANDE BLANCO «DÍA N», sin caja (R66-c2, 2026-09-27). `texto_pantalla.py` es el cartel de la casa pero SIEMPRE dibuja una c…
- flags: texto · --fs V · --stroke V · --out V · --video V · --out-video V · --y V · --desde V · --hasta V · --entrada {corte,sube} · --entrada-ms V · --fuente V · --color V
- ⚠ (22-10) Los renglones del cartel quedan separados cuando un número o palabra va agrandado → interlineado del texto base; lo agrandado sobre…

### ruido_ventana.py
`scripts/audio/ruido_ventana.py`
- uso: ruido_ventana.py — RUIDO BLANCO ROSA bajo la voz en una ventana del entregable, SIN músic…
- flags: proy · pieza · --desde V · --hasta V · --db V · --lufs V · --entrada V

### sello_garantia.py
`scripts/componer/sello_garantia.py`
- uso: sello_garantia.py — SELLO DE GARANTÍA animado («60 / DÍAS / GARANTÍA») como overlay ProRe…
- flags: --out V · --numero V · --linea1 V · --linea2 V · --dur V · --fps V · --radio V · --alto-l V · --min-numero V · --fuente V · --peso V · --track V · --festones V · --vel-feston V · --pop-cuadros V · --giro V · --brillo-t V · --brillo-dur V · --brillo-fuerza V · --sin-brillo · --sin-estrellas · --sin-…
- ⚠ (28-10, HERRAMIENTA Opus H68) re-etiquetar con `-c copy -bsf:v prores_metadata=…` (fila 2597) arregla el CUADRO y el STREAM sigue «unknown»…

### sfx_retoques.py
`scripts/componer/sfx_retoques.py`
- uso: sfx_retoques.py — sonidos sueltos del EDITOR DE RETOQUES (V19c): «+ Sonido» del banco de …
- flags: pieza · entregable · --dry
- ⚠ (26-10, EDITOR H49 ad1) SFX del click de una card sin forma obvia de declarar: se escribe `<pieza>/edit/sfx_retoques.json` = {"agregar":[{"…

### slideshow_sin_voz.py
`scripts/componer/slideshow_sin_voz.py`
- uso: slideshow_sin_voz.py — pieza SIN VOZ: planos de video a pantalla completa (o cuadro parti…
- flags: --hasta --solo
- ⚠ (08-10) B-roll de persona caminando sostenido 4 s, monótono (R70-ad1 0:15 Man_walking_toward_camera_smiling) → tope 2,0 s para clips de per…

### snap_broll_cortes.py
`scripts/componer/snap_broll_cortes.py`
- uso: snap_broll_cortes.py — bordes de b-roll que caen en un CORTE del a-roll: cubrir el corte,…
- flags: --aplicar
- ⚠ (07-10 R4-SUSC ad2+ad3+ad5, snap_broll_cortes) Dos b-rolls contiguos (plano N t1 = plano N+1 t0 en un corte, p. ej. 11,300/11,338) salían f…

### sonido_broll.py
`scripts/componer/sonido_broll.py` · [ruta]
- uso: sonido_broll.py — dos sonidos sobre el b-roll del ENTREGABLE (Leandro 08-10). Sólo re-mezcla el AUDIO: el video va copiado. 1. TINNITUS en el 1.er cl…
- flags: pieza · entregable · --tinnitus-db V · --ambiente-db V · --ventana VENTANA VENTANA · --sin-tinnitus · --sin-ambiente · --ruido-blanco-db V · --sin-ruido-blanco · --sin-vision · --dry · --pasa · --plano
- ⚠ (25-10, COORDINADOR H64) 1) Hook con DOS capas de tono sumadas (ad3: `post_fx` tinnitus −6 + `sonido_broll` −12) 2) sub CHICO salió 51 px (…

### split_aroll.py
`scripts/componer/split_aroll.py` · [ruta]
- uso: split_aroll.py — b-roll en PANTALLA DIVIDIDA (a-roll arriba, b-roll abajo) o a PANTALLA COMPLETA, más PLACAS, sobre el `av_nosubs.mp4` de un a-roll G…
- flags: argv[1..1] posicionales · --job --salida --ventana
- ⚠ (07-11) «ningún clip repetido en el video»: broll_reuso_founder REP nunca miró el `broll` del job.json, y las réplicas no FOUNDER no tienen…

### split_founder.py
`scripts/componer/split_founder.py` · [ruta]
- uso: split_founder.py — el cuerpo del FOUNDER en PANTALLA DIVIDIDA: el founder arriba (re-encuadrado), una pista de b-roll abajo con la costura DIFUMINADA…
- flags: argv[1..1] posicionales
- ⚠ Se eligió un b-roll del banco, se armó el `broll_t1.mp4` concatenado y se RENDERIZÓ el split ANTES de re-leer `_BROLL-USADOS.md` — resultó …

### sub_encima_cartel.py
`scripts/componer/sub_encima_cartel.py` · [ruta]
- uso: sub_encima_cartel.py — ORDEN DE CAPAS: primero el CARTEL, después el SUB (01-11 15:1x, Leandro: «primero cartel, luego subs»; nació el 01-11 sobre H6…
- flags: --dry --forzar
- ⚠ (01-11, EDITOR H66-R4 ad2) Leandro: «el fondo del cartel tapa el sub, poné el sub adelante» → ✅

### sub_un_renglon.py
`scripts/verificar/sub_un_renglon.py` · [ruta]
- uso: sub_un_renglon.py — GATE del cierre (11-10, V11b; Leandro: «los subtítulos NO deben tener 2 renglones; en ese caso se organizan UNO A LA VEZ»): ningú…
- flags: --ass
- ⚠ (11-10) Sub en 2 renglones en el video con el cuerpo al 150 % (ad2 «cómodo durmiendo»), gates en verde → `_parte_un_renglon` + gate `sub_un…

### sub_vs_cabeza_pip.py
`scripts/verificar/sub_vs_cabeza_pip.py` · [ruta]
- uso: sub_vs_cabeza_pip.py — GATE: el subtítulo QUEMADO contra la CABEZA+CUELLO de la persona, tramo por tramo, en piezas que ALTERNAN persona chica (pip) …
- flags: pip · --paso V · --margen V
- ⚠ `capa_vs_persona.py` sobre los SUBTÍTULOS da ROJO contra una persona de B-ROLL de fondo (R67-c4: sub centrado sobre el mentón/cuello del pa…

### sub_vs_texto.py
`scripts/verificar/sub_vs_texto.py` · [ruta]
- uso: sub_vs_texto.py — GATE del cierre, NO declarable (Leandro 15-10, H35, 2.ª vez: «cuando aparecen los textos, no deben haber los subtítulos»): CERO cua…
- flags: --contraste --entrada-cuadros
- ⚠ (28-10, HERRAMIENTA) `cuadro_intruso` ROJO justo antes de un cartel o eventual: 2-3 cuadros sin sub ni texto (H66, cuadros 776-777) → `post…

### subs.py
`SK/edicion-aroll/subs.py` · [ruta]
- uso: ugc-aroll-ad subs — burns u7-style subtitles onto av_nosubs.mp4 -> final.mp4. Reads <edit>/job.json (sub/mv/maxw/subcap/proper/concepts/fix) and <edi…
- flags: argv[1..1] posicionales
- ⚠ (22-10) Muestras F6 (Anton, apertura sube) y N6 (Fjalla, POP) de palabra por encuadre salieron en tamaño CHICO → palabra por encuadre = SÓL…

### subs_vs_guion.py
`scripts/verificar/subs_vs_guion.py` · [ruta]
- uso: subs_vs_guion.py — GATE: lo que QUEDÓ QUEMADO en los subtítulos contra el texto de los BLOQUES. python scripts/verificar/subs_vs_guion.py R66 c5 pyth…
- flags: --guion
- ⚠ (24-10) H63 ad5: sub «escuchás» con guión neutro «escuchas» (TEXTO DEL CLIENTE); subs_vs_guion verde → armar_job._fix_base: el de tilde cae…

### subs_zona.py
`scripts/componer/subs_zona.py` · [ruta]
- uso: subs_zona.py — mueve la posición del subtítulo en una VENTANA de tiempo y re-quema. Para las piezas donde una parte va en split (sub sobre la costura…
- flags: argv[1..4] posicionales
- ⚠ VO sobre b-roll: orden de pasos con rótulos DÍA N + sub arriba en el endcard (R68-ad2) → `editar.py --desde subs --hasta qa_subs` → `subs_z…

### suggest_broll.py
`SK/edicion-aroll/scripts/suggest_broll.py`
- uso: suggest_broll.py — propone DONDE va cada b-roll y de que tipo, desde un transcript por pa…
- flags: transcript · --style {aroll,broll} · --product V · --lex V · --target V · --sin-jerarquia
- ⚠ (07-10 R4-MADRE, «los b-rolls no pegan») Una ENDCARD con «2x1 / 60 días de garantía» (`r69-c2_frascos-sobre-musgo-en-bosque`) entró como b-…

### taco_calendario.py
`scripts/componer/taco_calendario.py`
- uso: taco_calendario.py — TACO DE CALENDARIO al que se le ARRANCAN las hojas («DÍA 1 → 30»), h…
- flags: --out V · --secuencia V · --dur V · --t-primera V · --t-final V · --acelera V · --k-dur V · --dmin V · --dmax V · --peel V · --lado {der,izq,alterna} · --semilla V · --y V · --alto V · --escala V · --ancho V · --x V · --proporcion V · --anillos V · --sin-de · --final-negro · --hoja V · --cabecera V…
- ⚠ (28-10, HERRAMIENTA H69 ad2) taco que arranca hojas: las últimas hojas (≈150 px por cuadro) salían en 3-5 COPIAS nítidas en vez de una este…

### tamano_texto.py
`scripts/verificar/tamano_texto.py` · **.venv-voz** · [ruta]
- uso: ¿El TEXTO en pantalla del entregable es tan grande (y legible) como el de su REFERENCIA? .venv-voz/Scripts/python.exe scripts/verificar/tamano_texto.…
- flags: entregable · referencia · --ref-hasta V · --fps V · --piso V · --cache-dir V · --ass V · --sin-estandar · --ignorar V
- ⚠ (04-10 R68-ad7) rembg en `.venv-voz` muere con `cudnn64_9.dll … error 2` → `capa_vs_persona`/rembg con `"/c/Program Files/Python312/python.…

### tanda_nombre.py
`scripts/comun/tanda_nombre.py` · [ruta]
- uso: tanda_nombre.py — UN solo lugar que resuelve el NOMBRE de una renovada (Leandro 16-10). Desde 16-10 las renovadas se nombran por su H<NN> (el número …
- flags: (sin flags detectables)
- ⚠ (06-11) las 26 réplicas de Lean se abrieron como R78-R81 y Leandro corrigió «continua titulandolos con H, no R» → tanda nueva sin H = próxi…

### test_cortes.py
`scripts/verificar/test_cortes.py` · [ruta]
- uso: Batería de tests del CORTE — el motor (`build.py`) y el instrumento (`qa_cortes.py`). python scripts/verificar/test_cortes.py # sintéticos: motor + i…
- flags: --reales --solo-vo --verbose --vo
- ⚠ `editar.py <T> <pieza> --desde build` corre `test_cortes.py` (la batería compartida, dispara sola si `build.py`/`qa_cortes.py` cambiaron) y…

### texto_detras.py
`scripts/componer/texto_detras.py`
- uso: texto_detras.py — PALABRA o CIFRA gigante DETRÁS (o DELANTE) de la cabeza (23-10, de fabr…
- flags: argv[1..2] posicionales · --out
- ⚠ (24-10, EDITOR H61 V2 ad2) 1) `texto_detras.py` REUSA `av_nosubs_predetras.mp4`: tras un rebuild con `split.json` (b-roll full) restauró la…

### texto_min_vs_sub.py
`scripts/verificar/texto_min_vs_sub.py` · [ruta]
- uso: texto_min_vs_sub.py — GATE del cierre NO DECLARABLE (21-10, Leandro: «jamás deben haber textos de lo que sea, menores al tamaño del subtítulo»). PISO…
- flags: tanda · pieza
- ⚠ (25-10, COORDINADOR H64) 1) Hook con DOS capas de tono sumadas (ad3: `post_fx` tinnitus −6 + `sonido_broll` −12) 2) sub CHICO salió 51 px (…

### texto_pantalla.py
`texto_pantalla.py` · [ruta]
- uso: TEXTO EN PANTALLA — el cartel de la casa, como herramienta (2026-08-14). Renderiza el cartel de headline según la ficha de `TEXTO-EN-PANTALLA.md`: ca…
- flags: texto · --estilo {blanca,invertida,tintada,amarillo,roja,verde,negra,amarilla,contorno,mayuscula,sombra,renglon} · --fs V · --bajada V · --out V · --video V · --out-video V · --y V · --y-manual V · --x-manual V · --desde V · --hasta V · --banda {auto,arriba,menton} · --tapar-cabeza · --ancho-pct V · --alto-max V · --fuente V · --eventual-a V · --palabras-estilo V · --fs-min-sub V · --fases {auto,si,no} · --reng-fase V · --rojas {auto,no} · --sin-hueco · --lado {auto,arriba,abajo} · --pelo V · --fases-texto V · --extender · --solo-plan · --fs-px V · --fs-ref V · --sombra {normal,fuerte,nube,nube-suave} · --sombra-ganancia V · --eventual · --cartel · --base-y V · --entrada-cuadros V · --entra…
- ⚠ (17-10) H30 rehook: tapar el cartel QUEMADO de un winner (rehook_broll.py no lo hace); cajas del brief por OCR no coinciden con el píxel (h…

### texto_vs_cara_final.py
`scripts/verificar/texto_vs_cara_final.py` · **.venv-voz** · [ruta]
- uso: texto_vs_cara_final.py — GATE sobre el ENTREGABLE: ¿algún texto en pantalla TAPA una cara (cabeza+cuello) o se SUPERPONE a otro texto (cartel/rótulo …
- flags: args · --base V · --ass V · --paso V · --desde V · --hasta V · --margen-cara V · --margen-texto V · --seguidas V · --cara-min V · --alto-min V · --rembg-cada V · --umbral-cache V · --verbose-cache · --margen-cuello V · --sin-split · --doble-corr V · --cuello-alto V · --pelo-yunet · --doble · --doble-std V · --verbose-split · --hoja V · --edit V · --cara-max V · --visto T0-T1 MOTIVO · --sin-vistos · --tipo V · --umbral-aroll V
- ⚠ (16-10) R75-H19 ad3: «los subtítulos ponen guiones» (no hay «-» en el .ass) y ad5 cartel único con falsas cabezas → `fix_seq` {"hace ___ añ…

### textos_renglones.py
`scripts/componer/textos_renglones.py`
- uso: textos_renglones.py — texto en pantalla de 2 renglones = DOS elementos independientes, un…
- flags: --aplicar --sombra
- ⚠ (15-10, COORDINADOR) Le pregunté a Leandro si las palabras del T2 de H35 ad6 normal (pip esquina, CY 745, sobre el hombre del b-roll) queda…

### tiempos_founder.py
`scripts/estado/tiempos_founder.py`
- uso: tiempos_founder.py — cuánto TARDÓ cada paso de un proyecto FOUNDER (0 tokens). Leandro 06…
- flags: argv[1..1] posicionales · --fin --hora --marca --nota --sin-escribir
- ⚠ (20-10) No hay tiempos por paso de una tanda (`_tiempos.jsonl` vacío, logs de `_logs/` pisados y sin hora) → registro automático (`registro…

### tinnitus_en_clip.py
`scripts/componer/tinnitus_en_clip.py`
- uso: tinnitus_en_clip.py — pone un sonido de TINNITUS (default: el tono de 4 kHz de siempre) s…
- flags: pieza · entregable · t0 · t1 · --db V · --sonido V · --desde-tramo-que-dice PALABRA · --tramo-min V · --ocurrencia V · --dry
- ⚠ (24-10) Leandro: «el sonido de tinnitus NO debe durar menos de 1.2segs» (H63-V2: ad2 2,30-3,00 · ad4 1,00-1,72 · ad5 2,36-3,20 = 0,70-0,84 …

### tipo_pieza.py
`scripts/comun/tipo_pieza.py` · [ruta]
- uso: tipo_pieza.py — ¿el proyecto FOUNDER es un CUERPO suelto, un HOOK suelto o una pieza entera? (28-10, H66 errores A1) sys.path.insert(0, "<EdicionClau…
- flags: (sin flags detectables)
- ⚠ (28-10, HERRAMIENTA) H66 #64/#71/#75/#73/#66: job con «Corporate Inspirational»; karaoke/font/maxw a mano; completos sin SFX del cuerpo; di…

### tipografia_referencia.py
`scripts/verificar/tipografia_referencia.py`
- uso: tipografia_referencia.py — qué FUENTE, color, contorno y sombra tiene el texto de una ref…
- flags: video · --ocr V · --palabra V · --fuentes V · --out V · --limpio V · --offset V
- ⚠ `tipografia_referencia.py` da «no se separa del fondo», texto NEGRO donde es blanco, o fuentes con IoU < 0,6 sobre los carteles de una refe…

### tomas_founder.py
`scripts/componer/tomas_founder.py`
- uso: tomas_founder.py — de una GRABACIÓN LARGA con varias tomas por párrafo (founder real) a u…
- flags: --modo-largo --plan --transcribir --transcripts-dir
- ⚠ (23-10, EDITOR prep-h60) Preparar un FOUNDER nuevo con el NOMBRE pelado: `prellenar_edicion.py FOUNDER-H60-RENOVADA-7` no escribió nada (re…

### tono_planos.py
`scripts/componer/tono_planos.py`
- uso: tono_planos.py — tinnitus (4000 Hz) por TRAMO con nivel propio (FUERTE / SUAVE), sobre el…
- flags: entrada · salida · --tramo T0 T1 DB · --dry
- ⚠ (20-10, EDITOR H60 ad4, hook a-roll + PIP esquina + pausas) 1) Pausa interna: `build` la recorta sola; para respetar pausa 1 y acortar la 2…

### tono_seco.py
`scripts/componer/tono_seco.py`
- uso: tono_seco.py — tinnitus 4000 Hz por TRAMO que ENTRA Y SALE EN SECO (sin fundido) y con ni…
- flags: entrada · salida · --tramo T0 T1 DB
- ⚠ (20-10, EDITOR H60 ad4 v2, congelados 1,5 s con barra + tono EN SECO) `tono_planos.py` tiene fades fijos (0,06/0,25 s) y mide la voz DENTRO…

### tramos_minipausa.py
`scripts/verificar/tramos_minipausa.py` · [ruta]
- uso: tramos_minipausa.py — TRAMOS POR MINIPAUSA: presets, b-roll, zooms, splits y pantallas verdes rigen DENTRO de un tramo. python scripts/verificar/tram…
- flags: proy · pieza · --db V · --min-ms V · --tol V · --tramos · --json · --alarma
- ⚠ (08-10, COORDINADOR) FOUNDER «single»: 3 piezas entregadas con 7-10 bordes de cutaway EN PLENA VOZ (R4-ANG A1/A3/A4) → brief: cada borde en…

### transcribir.py
`transcribir.py` · [ruta]
- uso: Transcripts con word-timestamps para un proyecto entero, en el formato que espera build.py. python transcribir.py "C:\Users\user\Downloads\MIER5" # t…
- flags: argv[1..1] posicionales
- ⚠ (19-10, COORDINADOR, H50 chat 2) CUERPO grabado POR PARTES (crudos F1-F4) → `tomas_founder` arma 4 PIEZAS (ad1-ad4: FN → adN), no un cuerpo…

### transcribir_vo.py
`scripts/audio/transcribir_vo.py` · [ruta]
- uso: Transcribe un VO suelto (mp3/wav) a <pieza>/edit/transcripts/<stem>.json (formato de build_av.py). Uso: PYTHONUTF8=1 python scripts/transcribir_vo.py…
- flags: argv[1..2] posicionales
- ⚠ (04-10) `mapear_pieza`/Whisper del COORDINADOR corta con `torch.OutOfMemoryError: CUDA out of memory` (GPU 8 GB) → con agentes en marcha, e…

### ugc_dinamico.py
`scripts/presets/ugc_dinamico.py` · [ruta]
- uso: ugc_dinamico.py — estilo de subtítulo UGC-DINÁMICO: TODA la pieza con presets de texto, cada frase con el suyo (como la referencia `Downloads/videomm…
- flags: tanda · pieza · --plan · --aplicar · --verificar · --cabeza · --sin-cabeza · --varias-caras · --enum-preset {keyword_dos_niveles,atributos,palabra_fantasma}
- ⚠ (07-10, COORDINADOR) Preset ugc-dinámico cruza un recorte interno (SUSC ad3: «AL LINK» sobre el corte 6,37, «LISTO» sobre 11,30); regla 07-…

### ver_freeze.py
`scripts/verificar/ver_freeze.py` · [ruta]
- uso: Cuánto dura DE VERDAD un freeze en el ENTREGABLE, y qué palabras caen adentro. python scripts/verificar/ver_freeze.py R64 c1 ⛔ SE MIDE SOBRE EL ENTRE…
- flags: argv[1..3] posicionales
- ⚠ (07-10) Leandro marca «corte bug» en un tiempo (SUSC ad3 0:04, ad4 0:16) y no se sabe si es audio o imagen → buscar en la imagen alrededor …

### verdes_tras_build.py
`scripts/verificar/verdes_tras_build.py` · [ruta]
- uso: verdes_tras_build.py — FRENO después de un (re)build: si la pieza tenía PANTALLAS VERDES / fondos / esquina compuestos APARTE (`edit/compose.json` in…
- flags: argv[1..2] posicionales
- ⚠ Reglas escritas que «se olvidan»: split con corte RECTO, texto encima de cara o de otro texto, b-roll que falta o asoma el a-roll — con el …

### verificar_render.py
`scripts/remotion/verificar_render.py`
- uso: verificar_render.py — el render de Remotion (ugc-dinámico) contra lo que pidió Python, EN…
- flags: edit · --video V · --offset V · --n V · --ref V · --capa V
- ⚠ (02-10) Alfa de un WebM VP8: «libvpx: Failed to decode frame: Bitstream not supported by this decoder» al pedir un cuadro con -ss → el alfa…

### vistos_pendientes.py
`scripts/verificar/vistos_pendientes.py` · **.venv-voz**
- uso: vistos_pendientes.py — tras un RE-RENDER, ¿qué VISTOS de `texto_vs_cara_final` ya no vale…
- flags: --help
- ⚠ (07-10, COORDINADOR) Pieza con `"pieza": "adN-single"`: el cierre da «falta el entregable» en `coherencia` y `texto_vs_cara_final` → Correg…

### voz_escondida.py
`scripts/verificar/voz_escondida.py` · [ruta]
- uso: voz_escondida.py — CONTROL FINAL (v2, 08-10): ¿hay un INTENTO REPETIDO en la voz del ENTREGABLE? python scripts/verificar/voz_escondida.py <PROYECTO>…
- flags: --detalle --guion --help --json --n --timeline --video --visto
- ⚠ (08-10) El control salía «rc 2 no aplica» MUDO sin `timeline.json` (SUSC ad1) o sin guión; nada avisaba que esa pieza no se miró → v2 corre…

### voz_fv4_en_base.py
`scripts/audio/voz_fv4_en_base.py` · [ruta]
- uso: FOUNDER: cambia la VOZ de `edit/av_nosubs.mp4` por la voz aislada con FV4, sin tocar el video (30-09, Leandro: «la tool se usa siempre en los FOUNDER…
- flags: argv[1..2] posicionales · --motor --out
- ⚠ Sacar una frase repetida de un take con `removed` (FOUNDER R2-GON ad6, 01-10): queda el sub «insomnio» solo y `ugc_dinamico` dice «no encue…

### voz_intentos.py
`scripts/comun/voz_intentos.py` · [ruta]
- uso: voz_intentos.py — NÚCLEO del detector de INTENTOS REPETIDOS sobre la voz (08-10, v2). python scripts/comun/voz_intentos.py <clip|audio> [--guion guio…
- flags: --guion --t0 --t1

### voz_pedacitos.py
`scripts/comun/voz_pedacitos.py` · [ruta]
- uso: voz_pedacitos.py — la voz partida en PEDACITOS (por energía) y cada pedacito transcripto AISLADO. python scripts/comun/voz_pedacitos.py <video|audio>…
- flags: --guion --sin-prompt --solo-energia --t0 --t1
- ⚠ (08-10) `CUDA error: out of memory` a mitad de la batería (otra sesión usa la GPU FUERA del candado) → `voz_pedacitos._transcribir` vacía l…

### voz_recortada.py
`scripts/verificar/voz_recortada.py` · [ruta]
- uso: ¿El motor de VO sobre b-roll RECORTÓ VOZ? (sílabas finales o palabras sueltas bajas tomadas por silencio) python scripts/verificar/voz_recortada.py <…
- flags: --min-ms --umbral
- ⚠ VO sobre b-roll con TODOS los gates verdes y el entregable dice «foros de Si pasaste» / colas de palabra cortadas (R68-ad2/ad3/ad4, 04-10) …

### zonas.py
`scripts/comun/zonas.py` · [ruta]
- uso: zonas.py — LAS ZONAS PERMITIDAS del cuadro, UNA sola geometría para herramientas y controles (F1 «controles bien de entrada», 03-11; regla Leandro 02…
- flags: argv[1..5] posicionales · --cuellos
- ⚠ (03-11, HERRAMIENTA F1) H69-R3 ad4 rearmado con zonas: capa_vs_persona(cartel) ROJO 1 cuadro (holgura 26 < 30) → ✅

### zoom_tramos.py
`scripts/componer/zoom_tramos.py`
- uso: zoom_tramos.py — zooms PROGRESIVOS (default) y SECOS sobre `edit/av_nosubs.mp4`, ANTES de…
- flags: argv[1..2] posicionales · --aplicar
- ⚠ (24-10) Corrección por --desde build sale distinta de lo entregado (arranque 0,2-1,17 s, audio -18 dB) o pierde zoom/desenfoque/detrás/ícon…

## RECETAS ESCRITAS A MANO (flujos y scripts fuera del índice)

> Este archivo SÍ se edita a mano. `scripts/sistema/recetas.py --escribir` lo pega al final de `scripts/_RECETAS.md`
> (antes del 05-10 estas secciones vivían pegadas dentro del generado y se perdían al regenerarlo).

### ETAPAS: el cierre ANTES de cada render (11-10; `scripts/verificar/etapa_pieza.py`, lo corre `editar.py`)
- Solas: `editar.py` corre `etapa av` antes de `subs` y `etapa texto` antes de `fx`. Rojo → `<pieza>/edit/_ROJO.md`
  (paso «etapa») → arreglar → `python editar.py <T> <p> --desde <subs|fx>`. Nada más que hacer a mano.
- A mano (diagnóstico): `"/c/Program Files/Python312/python.exe" scripts/verificar/etapa_pieza.py <T> <p> av|texto`
  (⚠ con el python de `video-use/.venv` cae por `cv2` y da falsos rojos).
- «✓ nada cambió desde la última corrida VERDE» = huella igual en `edit/_etapas.json` (borrar la clave para forzar).
- Emergencia: `--sin-etapas` o `EDITAR_SIN_ETAPAS=1` (el `--solo cierre` final sigue midiendo todo).
- `scripts/entregar.py <T> <p> final` se niega con el cierre ROJO o sin cierre; `--con-rojo "<motivo>"` sólo si Leandro lo pide.

### Flujo de un DOC DE PRODUCCIÓN de réplica (05-10, R72) — en este orden, todo local salvo el criterio
0. ¿Las referencias ya están en otra tanda? `scripts/comun/ref_cache.py Downloads/RNN`; dos zips con los MISMOS archivos (`cmp -s a b`) = UNA sola tanda de piezas (R72 = R73: 5 piezas, no 10). Costo: `scripts/analisis/costo_renovacion.py --plan` y decírselo a Leandro.
1. `python scripts/verificar/analizar_referencias.py Downloads/RNN [--solo "rehook 1,rehook 2"]` (background; ~12 min para 5 refs; nombres con espacio entre comillas, separados por coma). Sale `_referencias/_analisis/_ESTRUCTURA.md` (⚠ dentro de `_analisis/`, no en `_referencias/` como dice su docstring) + `_analisis/<ref>.md` (≤ 40 líneas) + `<ref>.json` (`planos[]`: t0, t1, quien, composicion, tipo_imagen, desc · `overlays[]` · `subtitulo`). Tabla compacta de todos los planos: `ctx_execute` sobre los `.json`, no leerlos enteros.
   - Transcript: `_referencias/edit/transcripts/<ref>.json` = `{language, text, words[]}` (no hay `segments`). ⚠ Referencia en INGLÉS: Whisper la devuelve TRADUCIDA y mal («tissue», «empate» = patch, «ojo» = ear): reconstruir el original antes de calcar.
   - ⭐ (07-10, R74/R75) Sin cuota de Gemini (`--sin-gemini`): `python scripts/verificar/dudosos_a_cuadros.py Downloads/RNN` (sólo los DUDOSOS) y `python scripts/verificar/planos_a_cuadros.py Downloads/RNN` (un cuadro por plano + `<ref>_PLANOS.json`) (muchas refs → `analizar_por_tandas.py <carpeta> "r1,r2;r3,r4,r5;…"`: tandas chicas `--solo` + cuadros, avisa en `_logs/por_tandas.log` y cada agente se lanza apenas su ref está LISTA; refs de ≥40 planos salen con hojas de contacto `_planos/<ref>_HOJA-NN.jpg` (`hoja_contacto_planos.py`) para que el agente vea TODOS los planos; 06-11, Leandro «apenas termine uno lanzar el agente») → agentes Sonnet con el brief VIGENTE `guiones/REPLICAS-LEAN/_BRIEF-AGENTES-PLANOS.md` (06-11; el de R74 está VENCIDO: traduce objeto → objeto, «Static camera», noche prohibida) escriben `_raw/broll-cN.json` + `aroll-cN.md` (≤ 4 a la vez; exigir «cuadros mirados N de M»); el coordinador escribe guión (`cp` del `partir-md.md`) + spec con `broll_files` = los `broll-cN.json`. Después, gates de prompts → un agente de CORRECCIÓN con lo aprendido (fila 07-10 de IMPREVISTOS). UNA vez: no se re-analiza (Leandro 07-10).
   - (07-11, Leandro) **HABLA A CÁMARA + MISMO ESPACIO** salen solos del paso 1 (etapa E, GPU 0-18 s por ref — medido 07-11: las 26 de REPLICAS-LEAN en 1,7 min; caché `_work_sin_gemini/<ref>/espacios_pares.npz`): `<ref>.md` suma «HABLA A CÁMARA x %» y «ESPACIOS: E1 ≈ … (planos …)»; `planos_a_cuadros.py` los pasa a `_PLANOS.json` (`habla_camara`, `espacio`) y `hoja_contacto_planos.py <Downloads/RNN>` hace `_planos/<ref>_ESPACIOS-NN.jpg`. Análisis viejo sin eso → `planos_a_cuadros.py` los calcula desde la caché. Agentes: PLANO FUERA «es nuestro a-roll» = HC; mismo espacio → mismo `"lugar"` (mismas palabras) en sus prompts (brief `guiones/REPLICAS-LEAN/_BRIEF-AGENTES-PLANOS.md`); el gate es `planos_vs_prompts.py` (en qa_reno) y la marca cian «■ MISMO ESPACIO» la pone `pdf_produccion_desde_bloques.py` (suelto: `scripts/pdf/marcar_mismo_espacio.py <config> <T> [--seco]`). → reglas/PROMPTS-E-IMAGENES.md § HABLA A CÁMARA + MISMO ESPACIO.
     VER A OJO si el análisis acierta (0 tokens): `scripts/verificar/muestra_cortes_color.py <Downloads/X> <ref>` → `Downloads/MUESTRA-<ref>-cortes-color.mp4` (placa de color que cambia en cada plano + «P<n> · E<k> · HC»: corte sin cambio de color = corte perdido) · `scripts/verificar/hoja_espacios_todos.py <Downloads/X> <ref>` → `Downloads/MUESTRA-<ref>_ESPACIOS-TODOS-NN.jpg` (TODOS los planos en orden, mismo color = mismo lugar); con `--por-espacio` → `Downloads/MUESTRA-POR-ESPACIO/<ref>/E01_<lugar>_<n>pl.jpg` = UNA imagen por espacio con sus planos uno al lado del otro (Leandro 07-11: la forma preferida de revisar). Espacios v3 (07-11, SigLIP + DINOv2 + ORB): refs filmadas F1 0,94 (precisión 0,98); ANIMADAS/3D (S05, PR05, S03, S21) F1 0,57 — junta consultorios parecidos con los mismos personajes → ahí el agente confirma cada espacio mirando la hoja. Calibrar: `espacios.py --eval` (verdad en `analisis/verdad-espacios/`). Re-analizar las 26 refs de REPLICAS-LEAN: 1,9 min de GPU, 0 tokens.
   - (07-11 noche, Leandro «como la referencia») **CLIP REUSADO / ESPEJADO / MOSAICO** (espacios v4): `_PLANOS.json` trae `mismo_clip {de, espejo}` y `mosaico_de` por plano (+ `repetidos`, `mosaicos` con `cuadrantes`). La réplica copia la ref: el plano repetido NO lleva prompt propio (reusa el clip de la entrada de P<de>, hflip si espeja; mosaico en edición) = excepción declarada a «ningún clip repetido» SÓLO ahí. `planos_vs_prompts.py` lo da por cubierto («reusa como la ref») y `ficha_pieza.py` lo lista («Reuso de la ref»: sólo planos en nuestra edición, < 70 s de la ref, sin entrada ni PLANO FUERA). Análisis anterior a v4 (sin `repetidos`) → `planos_a_cuadros.py <Downloads/X> [--cache-espacios analisis/_banco/espacios/cache]` lo recalcula (GPU, 26 refs ≈ 2 min) + `copiar_analisis_tanda.py`. Edición: se declara con `reuso_ref` y el motor hace espejo (`espejo: true`) y mosaico 2×2 (`mosaico` 4 ix TL, TR, BL, BR + `espejo` ×4) — job.json `broll_fx[ix]` (build.py) · plano de `split.json` (split_aroll) · beat del storyboard (build_av); contrato `~/.claude/skills/edicion-aroll/broll_fx.py`, prueba `scripts/verificar/test_broll_fx.py` → reglas/PROMPTS-E-IMAGENES.md § clip REUSADO.
   - El `.md` NO trae sexo ni edad: frame del MEDIO de un plano a-roll (`ffmpeg -v error -y -ss <t> -i <ref> -frames:v 1 -vf scale=540:-1 <scratchpad>/x.jpg`) → `python scripts/verificar/leer_frames.py x.jpg --pregunta "sexo, edad aproximada, lentes, ropa, dónde está, postura, si mira a cámara"`. UN frame por llamada y la pregunta sólo sobre ESE frame (si nombra otras imágenes, Gemini mezcla las respuestas).
2. Guión `guiones/RNN/mentra-rNN-<dia>-N.md` (cabecera + Matriz + secciones: plantilla `guiones/R72/mentra-r72-lunes-5.md`). Fonemas de varias frases candidatas de una vez (cwd = raíz): `python -c "from fonemas import fonemas; [print(fonemas(l), l) for l in ['frase 1', 'frase 2']]"`. Bloque ≤ 115, termina en punto.
   - Piezas que son el MISMO anuncio con otro hook (rehook 1/3/4): el cuerpo se escribe y genera UNA vez (c1); c2/c3 sólo `[HOOK]` + `[OFERTA]` + `ARCO DECLARADO: …` + `PLANO FUERA: <ref> plano 3, 4, … — el cuerpo es el de c1`.
   - Deíctico del hook resuelto por un insert de edición («esta señora» = la del recuadro) → línea `CONTEXTO VISUAL: …` (si no, `qa_coherencia` rojo).
3. Spec `_bloques-rNN.json` (plantilla `guiones/R72/_bloques-r72.json`): una imagen → `imagen` + `prompt`; varias → `imagenes` + `mapa`; dos personas que hablan → `voces: {"Img": ["FEMALE", 40]}` + `"multi_avatar": true`; objeto en mano → derivada `Sobre «X»: frasco de gotero Mentra en mano.` + `"objeto_en_mano": true`. B-roll en `_raw/broll-planos.json` (`broll_files`): lista de `{id, titulo, para: "cN [ETQ]", org, estilo, nanobanana, veo, nota}`; la `nota` lleva «<ref> plano N: de a a b» (lo lee `planos_vs_prompts`). `estilo` ∈ 3D DIGITAL · 3D GOLDEN · PRODUCT · SELFIE · ACTING (2D/infografía → 3D DIGITAL). Derivada de b-roll: `"org": "derivada de <id>"` + `Sobre «<id>»: …`.
4. `python scripts/guion/rellenos.py <guión> --aplicar` → `python armar_bloques.py <guión>` → `python qa_reno.py guiones/RNN/`. Si cambia un texto: re-correr las tres; `rellenos.py` re-elige SOLO el relleno que quedó fuera de rango (no borrar rellenos a mano en el spec). ⚠ Después de `rellenos.py` / `banco_para_doc --aplicar` el spec y el json de b-roll CAMBIAN en disco: volver a leerlos antes de editarlos.
5. Para que `qa_reno` pase a la primera (en R72 hicieron falta 5 vueltas): sección «Cómo pasar los gates de prompts y copy» abajo.
6. `python scripts/banco/banco_para_doc.py RNN` (propone; `propuesta.json` = `{pieza: {planos: [{id, auto, candidatos…}]}}` → leer con `ctx_execute`) → `guiones/RNN/_banco/decisiones.json` = `{"_que_es": "criterio", "<id>": "<ruta relativa al banco>"}` SÓLO con los CASI IDÉNTICOS (en R72 quedaron 3 de 10 automáticos: el resto cambiaba acción o sujeto) → `… --aplicar` → `armar_bloques.py` otra vez. ⚠ `--piezas N` REESCRIBE `propuesta.json` sólo con esa pieza.
7. `python scripts/pdf/config_base.py RNN [--titulo "R72 / R73"]` (config + frame del avatar `analisis/_img-rnn/<ref>.jpg` + pie que lee frames_clave) → completar los «COMPLETAR» (subtítulo, resumen, cierre) y, si hay un 2.º avatar, una sección `REFERENCIA · <quién>` con su frame → `python scripts/pdf/pdf_produccion_desde_bloques.py analisis/_pdf-rnn-produccion.json guiones/RNN/<…>-avatar-bloques.md RNN` → `python scripts/pdf/frames_clave.py <config> ../RNN` → `python pdf_auditoria.py <config>` (PDF + `.md` gemelo en Downloads). Revisión en texto: `grep -n "^#\|DEL BANCO\|■" Downloads/<pdf>.md`. (13-10) `pdf_auditoria` dibuja la versión PARA LEER (`scripts/pdf/legible.py`): BLOQUE n / B-ROLL n en vez de ids, «va en el BLOQUE k», marcas ■ DERIVADA / MISMA PERSONA / PRODUCTO MENTRA, sin estilo ni nota de la ref; los prompts tal cual. El config en disco conserva ids y notas (los lee `frames_clave.py`): para ver una nota, leer el config, no el PDF.
8. `python scripts/pdf/bloques_pendientes.py guiones/RNN/<…>-avatar-bloques.md ../RNN/_PENDIENTES-<…>.md` · cola `Downloads/RNN/_SIGUIENTE-SESION.md` · `python scripts/analisis/costo_renovacion.py RNN` (⚠ si la R ya se usó para otra cosa —R72: rehooks—, sus filas DESCARGA y EDICION mezclan esa sesión: decirlo al reportar).
10. (10-10) **Otro largo de clip** para piezas sin generar: `python scripts/guion/reclip.py RNN 1,4,6 --clip 10` → `guiones/RNN-10S/` (guión + spec + b-roll de esas piezas; corta si el guión no es el docx) → `rellenos.py --aplicar` → `armar_bloques.py` → `qa_reno.py guiones/RNN-10S/` → config `analisis/_pdf-rnn-10s-produccion.json` (copia filtrada del de RNN) → `pdf_produccion_desde_bloques.py … RNN` → `frames_clave.py` → `pdf_auditoria.py`. Imagen que queda sin bloque (pizarra con derivadas en cadena): `reclip` la avisa; reasignar a mano en `mapa`.
11. (10-10) **Google Omni** (un prompt único imagen + video por plano): agentes Sonnet con `guiones/R74-10S/_raw/_BRIEF-OMNI.md` escriben `<carpeta>/_omni/cN.json` (`imagenes_en` + `broll`) → `python scripts/pdf/omni_desde_bloques.py guiones/RNN-10S` (a-roll = imagen en inglés + el bloque de voz TAL CUAL; gate de estilo/cierre; sale `Downloads/MENTRA-RNN-10S-OMNI.pdf` + `-OMNI-COPIAR.md`).
   - (03-11) **Avatar a adjuntar en Flow** — `python scripts/pdf/avatar_a_adjuntar.py <config> [--seco]`: b-roll «■ MISMA PERSONA» con el a-roll ya generado + bloque a-roll faltante cuya imagen ya existe → sección «AVATAR A ADJUNTAR EN FLOW» con el frame + «■ ADJUNTAR <archivo>» en cada fila + copia en `Downloads/<T>-AVATAR-<pieza>-<imagen>.png`. Fuente: original de Nanobanana en `<T>/_flow/subir/` y si no, el CUADRO 0 del clip a-roll (Leandro 03-11: «el frame inicial suele ser el ideal»; no se re-elige). Lo corre solo `pdf_produccion_desde_bloques.py`; en un doc de LO QUE FALTA (config armado aparte) se corre a mano ANTES de guardar el config en `analisis/` (la fábrica lo arma). Idempotente. Doc de LO QUE FALTA (03-11, H29 v11): sobre la copia del config, en este orden `prefijo_ugc.py` → `marcar_mismo_avatar.py` (ya lee el formato de 3 columnas y, sin avatar en la pieza, conserva la ■ MISMA PERSONA previa) → `avatar_a_adjuntar.py` → recién ahí a `analisis/`.
   - (03-11) **Clips bajados de Flow → adN por ID** — `python -P scripts/flow/identificar_flow.py "<carpeta>" --tanda H<NN> --seco --desde "AAAA-MM-DD HH:MM"` (la carpeta de bajadas acumula; sólo lo nuevo) → lo que sale DUDOSO o con id dudoso lo mira Claude (cuadro 0 + 1 del medio, una tira) → `--aplicar … --forzar <parte-del-nombre>=<id>… [--principal] --salida _IDENTIFICACION-<fecha>-<hora>` (nunca pisar `_IDENTIFICACION.json`). B-roll va a `adN/<id>.mp4` o `adN/_variantes/<id>__vK.mp4`; `--principal` = regeneración corregida (prompt nuevo / avatar adjunto): el nuevo pisa al principal y el viejo pasa a `_variantes`. Deshacer: el .json (destino→origen, desplaza.a→desplaza.de). El .md marca FALTA de a-roll puesto con nombre de Flow aunque esté: lo que falta de verdad = ids del doc de LO QUE FALTA contra `adN/`.
   - (07-11) **Nada suelto en Descargas: carpeta por ad** — `python -P scripts/flow/ordenar_ads.py H70 H71 … [--aplicar]` (sin `--aplicar` = seco): crea `<T>/ad1…adN` de TODAS las piezas del doc de producción y MUEVE (nunca copia) lo suelto en la raíz de Descargas que nombra un `<T>/_ORDEN-*.json` (`[{origen, destino, nota}]`: Fábrica, imágenes madre, `_SIN-IDENTIFICAR/`) o la identificación de a-roll (`_IDENTIFICACION*.json` → raíz del ad). Destino con copia idéntica → el original a `<T>/_flow/originales-flow/adN/` (no se borra); distinto → avisa y no lo toca. Escribe `adN/_CLIPS.md` (estado, guión, PDF, ref, bloque→clip, B-ROLL n→clip o FALTA). Deshacer: `--deshacer <T>/_flow/_MOVIDOS-<fecha>.json`. NUNCA `identificar_flow --aplicar` sobre toda Descargas (manda lo ajeno al BANCO).
   - (12-11) **Flow → pieza** — `python -P scripts/flow/desempacar_aroll.py <T> <N> --doc <md> [--aplicar]` (a-roll `bajadas-*/zips` + `aroll/` → `adN/<id>__vK.mp4`) y `python -P scripts/flow/ordenar_ads.py <T> --doc <md> [--aplicar]`: COPIA (no mueve) el b-roll `bajadas-*/broll/ad<N>-B<K>[-j].mp4` → `adN/<id>.mp4` / `adN/_variantes/<id>__v<j>.mp4` sólo si el doc numera el b-roll de esa pieza igual que el PDF (si no, avisa: a mano) y cuenta los CLIPS MUDOS. Sin `--doc` usa `<T>/_flow/<t>.md`; sin doc no copia b-roll.
   - (03-11) **Prefijo «ugc, iphone shot.» del b-roll realista** — `python scripts/pdf/prefijo_ugc.py <config> [--seco]` (seco: rc 1 si falta alguno): antepone «ugc, iphone shot. » al prompt Nanobanana de todo b-roll que no sea 3D / render / ilustración / derivada «Sobre «X»». Lo corre solo `pdf_produccion_desde_bloques.py`; un doc de LO QUE FALTA se corre a mano junto con `avatar_a_adjuntar.py` antes de guardarlo en `analisis/`.
   - (03-11) **Con la FÁBRICA viva** (`python scripts/pdf/fabrica.py --estado`), los pasos 7 (desde `pdf_produccion_desde_bloques`) y 8 (`bloques_pendientes`) + la copia a PRODUCCIÓN los hace SOLA apenas se guarda el config completo (sin «COMPLETAR») o el doc de bloques: NO correrlos a mano a la vez (pisan el mismo config). Ver § FÁBRICA DE PDFs.
9. Corrección de Leandro → `scripts/sistema/asentar_regla.py <json>` (la fila de IMPREVISTOS ≤ 550 car. sumando síntoma + causa + acción; si se pasa NO la escribe y avisa; re-correr es idempotente).

### FÁBRICA DE PDFs (03-11; `scripts/pdf/fabrica.py` + `scripts/pdf/md_a_pdf.py`) — los PDF regulares se arman SOLOS, 0 tokens
Vigilante local (arranca con Windows, `pythonw`, sin ventana; cada vuelta ~145 ms cada 4 s, 100 fuentes). Quien escribe sólo GUARDA la fuente; ~12 s después está el PDF y un aviso de Windows (✅ listo / ⛔ frenado — el rojo avisa UNA vez hasta que vuelve a verde).
- **Recetas:** `Downloads/*PROMPTS-FLOW*.md` → `prompts_md_a_pdf.py` (su gate adentro) · `analisis/_pdf-<t>-produccion.json` + su `guiones/<T>/*-avatar-bloques.md` (cualquiera de los dos que cambie) → `qa_reno` (rojo = sin PDF) → `pdf_produccion_desde_bloques` → `frames_clave` → `pdf_auditoria` → `bloques_pendientes` → copia a `PRODUCCIÓN/<carpeta de la T>` · otros `_pdf-*.json` → `pdf_auditoria`/`pdf_informe`/`pdf_reno`/`pdf_analisis` según sus claves · `Downloads/*.md` con `<!-- pdf -->` en los 3 primeros renglones → `md_a_pdf.py` · `Downloads/FOCO VISUAL/<video>` → `vinet_saliency.py` (con candado de GPU) · **foco de la renovada:** `FINAL CLAUDE/<T>/` (los finales de `editar.py`) o una carpeta soltada en `FOCO VISUAL/` → foco de cada video nuevo o cambiado → `FOCO VISUAL/<T>/FOCO-<T>.pdf`.
- **Foco de la renovada (03-11, Leandro: «el análisis de foco visual de un video / videos de una renovada»):** espera a que la carpeta quede quieta 120 s y a que no corra ningún `editar.py`; toma la GPU de a UN video (un Whisper de un `editor` espera como mucho un video, no la renovada). Medido: ~20× el largo del video (H62-HOOK1 53 s → 1054 s); 6 videos de 40 s ≈ 80 min. Corre en un hilo aparte, uno a la vez: el resto de los PDF no espera. El PDF = portada (tabla video · duración · elementos nuevos · página + cómo leerlo) + el `_foco.pdf` de cada video, con índice. Re-arma sólo los videos nuevos o cambiados (el resto «ya estaba») y vuelve a juntar. Salida fuera de FINAL CLAUDE porque esa carpeta va al Drive y cada foco pesa ~120 MB de mapas. Las ~30 carpetas que ya había al sumar la receta quedaron como vistas: una vieja → arrastrarla a `ARMAR-PDF.bat` (o `--archivo "FINAL CLAUDE/<T>"`).
- **Informe = sólo el .md** (`md_a_pdf.py`, Edge headless + pie «título · n / N»): 1.er `#` = portada y el párrafo siguiente = bajada · `> **Título.** texto` = recuadro · `![pie](ruta relativa)` = figura con pie · `<!-- salto -->` = salto de página. Nunca más código reportlab a mano para un informe.
- **Copia a PRODUCCIÓN (regla 11-10, mecánica):** pisa SÓLO si la copia de allá es idéntica a la última que dejó la fábrica o a la de Downloads de antes de regenerar (respaldo en `<carpeta>/_backup/`). Si tiene algo propio → NO la toca y deja `analisis/_fabrica/DIFF-<pdf>.txt` (diff del `.md`) para pasarlo a mano. Copia sólo si hay UNA carpeta que empieza con la T (`R74-H16`, `H29 REF`); config de tanda doble (`r68-r69`) o `-10s` → sólo PDF, sin copia.
- **No es fuente todavía:** config con «COMPLETAR» (borrador de `config_base.py`) · `.md` sin la marca · archivos que empiezan con `.` o `~$`.
- **Comandos:** `--estado` (viva + últimas 15 + rojos abiertos) · `--plan [--dias 7]` (fuente más nueva que su PDF) · `--una` (las arma y sale) · `--archivo <f>…` (ya; lo usa `Downloads/ARMAR-PDF.bat` al arrastrar) · `--instalar`/`--desinstalar`. Registro `analisis/_fabrica/fabrica.log`, rojos `ROJO-<fuente>.txt`. Pruebas sin tocar lo real: `FABRICA_DIR=<scratch>` + `AVISO_SONIDO=0`.
- ⚠ La 1.ª vez —y cada vez que se suma una receta a `RECETAS`— toma lo que ya existe de esa receta como visto (no re-arma lo viejo). `--una` mira sólo 7 días: sin eso re-armaría los configs de R27-R46 (medios borrados). El CONTENIDO de los prompts sigue necesitando un modelo: la fábrica arma el PDF, no lo escribe.

### Cómo pasar los gates de prompts y copy a la primera (R72, 05-10)
- **Imagen ≤ 40 palabras** de descripción (las guardas de rótulo/idioma no cuentan). Persona: POSE (sentada / de pie / acostada) + MIRADA («mira a cámara» / «no mira a cámara») + ÁNIMO si no mira a cámara (raíces: cansad · resignad · molest · angustiad · agobiad · aliviad · content · tranquil · relajad · seren · segur · sonriente · calm · entusiasmad · emocionad). Sólo manos: «Close-up manos de mujer de pie …; no mira a cámara, sólo las manos en cuadro» (pose + mirada; el ánimo no se exige desde 05-10).
- **Producto que NO es Mentra** → «pote» (con «frasco» el gate lo toma por el Mentra y pide no describirlo). Texto en la imagen → «TEXTO SIEMPRE EN ESPAÑOL»; rótulo entre «» → «el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir».
- **Palabras de mecanismo** (oído interno, nervio auditivo, cóclea, capilares, microcirculación) fuera de un rótulo «…» exigen «render 3d»: en un 2D de la referencia, decir «el oído» o ponerlas dentro del rótulo.
- **Producto en b-roll con persona** → «Close-up …, el frasco llena medio cuadro» (plano medio = rojo). Mentra en cuadro → sin «no text».
- **Veo abre con la cámara**: (⛔ NUNCA «Static camera», 31-10 Leandro → persona «Handheld shot.», 3D «Push in.») · «Push in.» · «Tracking shot …» · «Handheld POV.» · «Macro static shot.» (NO: «Slow push-in» —ya no funciona en Flow, 29-10—, «Slow camera push-in», «POV, …», «The camera follows…»).
- **GATE DE PROMPTS DE FLOW (01-11)**: `python scripts/verificar/gate_prompts_flow.py <doc.md> [--sin-amarillos] [--json] [--debug]` (0 tokens; rc 1 = rojo). Lo corre SOLO `prompts_md_a_pdf.py` antes de renderizar: con rojo NO hay PDF. Frena: «Static camera» / «slow … push-in» · imagen ≠ CUADRO 0 (el Veo cambia un estado —cierra, apaga, se pone, se sienta, llena, se estira…— y la Nanobanana ya HACE la acción o dice el FINAL; escribir el ANTES: «el baúl bien abierto, la mano en la tapa», «la luz todavía prendida», «con los anteojos en la mano, todavía sin ponérselos») · analogía (campana, reloj, bosque, nieve, panal, canilla, tablero, ciudad, cable…) que la oración del hook no nombra. Falso positivo → en la sección del clip `CUADRO 0 DECLARADO: <motivo>` / `EXCEPCIÓN DECLARADA: <motivo>` (la cámara no se declara). AMARILLO (DUDOSO, apertura fuera de lista) no frena: leerlo. Escenografía literal (luz de vela, frente al mar, un sobre) no es analogía; la metáfora sí («la vela que se apaga»). Test: `scripts/verificar/test_gate_prompts_flow.py`.
- **Dos prompts casi idénticos** (dos POV con el frasco) → diferenciar lugar, encuadre y acción en CADA uno.
- **Frasco Mentra en cuadro, H74+ (07-11)** → la línea EXACTA de la etiqueta la pega `armar_bloques` sola (`scripts/comun/etiqueta_mentra.py`, autotest `python -P scripts/comun/etiqueta_mentra.py`); no se escribe ni se retoca. Doc escrito a mano → copiar `LINEA_NB` / `LINEA_VEO` de ese archivo. `qa_prompts_imagen` corta falta y deriva; los otros gates no la cuentan. Foto a adjuntar: `Downloads/AVATARS/productoMentra.png`.
- **Plano CORTADO: la ref no muestra ojos/cara/manos (12-11, H74 c4)** → se DECLARA en el spec, no se escribe: `"off_screen": {"<Img>": {"ve": "la boca", "corta": ["ojos", "manos"]}}` (por imagen, como `voces`; la derivada «Sobre «X»» hereda; en una entrada de b-roll, el dict suelto) + opcional `"direccion_voz": "susurra"` SÓLO en una RÉPLICA (la pieza declara `"winner"` = la ref; sin él `armar_bloques` CORTA; una por pieza, nunca dict por imagen → «Expresiones: susurra tranquilo, …» en TODOS sus bloques). `armar_bloques` pone «Super close-up en la boca, ojos off-screen, sin manos en cuadro.» en la madre (después de «MISMO … foto adjunta») y en Expresiones, saca «gesticula … manos» y CORTA si la madre nombra mirada/ojos/párpados (se borran del prompt: nombrarlos los dibuja). Con `raw_file` no aplica (pasa verbatim): migrar la pieza a `imagenes`. La frase no cuenta en las 40 palabras. Gate: `planos_vs_prompts.py <T>` (qa_reno lo corre si el spec declara `off_screen`). Autotest `python -P scripts/comun/off_screen.py` · test `scripts/verificar/test_off_screen.py`.
- **Expresiones fuera de la línea fija (12-11)** → `qa_prompts_imagen.py <doc>` lee TODAS las «Expresiones:» (renglón propio y dentro de los bloques `**[ET]**`) y las compara con lo permitido por pieza según el `_bloques-*.json` de al lado: «tono tranquilo, gesticula activamente con manos.» (o «tono tranquilo.» de selfie/pizarra) · «<direccion_voz> tranquilo…» sólo si la pieza tiene `winner` + `direccion_voz` · con `off_screen`, «tono tranquilo, <frase>.» (sin «gesticula» si corta manos). Otra cosa = rojo con el motivo. No se corrige el doc: se declara en el spec y se re-arma. Fuente `scripts/comun/expresiones.py` (autotest `python -P scripts/comun/expresiones.py`) · test `scripts/verificar/test_expresiones.py`.
- **Doc de producción en .html (07-11)** → `pdf_auditoria.py` saca además `MENTRA-<T>-PRODUCCION.html` al lado del PDF (`scripts/pdf/html_produccion.py`, 0 tokens): botón Copiar por prompt (naranja Nanobanana/imagen · morado Veo/bloque · gris ruta del banco), cuadros de la ref y guión. A mano: `python -P scripts/pdf/html_produccion.py <config> [--out X] [--cache DIR]`; `"html": false` lo apaga; test `scripts/verificar/test_html_produccion.py`; visor = `scripts/pdf/plantilla_html_produccion/index.html` publicado como Artifact (se suelta el .html). Tras tocar `fabrica.py`, reiniciar la fábrica.
- **qa_tanda**: «mirá esto» = RETENCIÓN-BAIT · «te quiero contar» = FRASE DE ANUNCIO · 5 palabras iguales entre dos piezas = rojo (variar la vía: «abajo de la lengua la piel es finita» / «la piel de abajo de la lengua es muy fina» / «se toma en gotas, debajo de la lengua»).
- **qa_cruzado** (contra tandas entregadas): ya usadas y chocan → «les llega poca sangre y el nervio» · «pasan directo a la sangre sin» · «entran directo al torrente sin pasar» · «un pitido en los oídos que» · «el tuyo antes de que se» · «la lengua y el cuerpo lo». Reformular de entrada.

### Shell y Python en esta máquina (05-10)
- El recordatorio automático BLOQUEA en Bash el heredoc (`<<`) y la redirección `>` a archivos de texto, aunque sea para un script temporal: escribir con Write y correr `python archivo.py`, o `python -c "…"`; para copiar un tramo de un archivo a otro, Read + Write.
- `python` de Git Bash = el venv de video-use: no tiene `docx`, `torch`, `truststore` ni `reportlab`. `.docx` → `unzip -p <f>.docx word/document.xml | sed -e 's/<\/w:p>/\n/g' -e 's/<[^>]*>//g'`. Desde 05-10 `leer_frames.py`, `banco_para_doc.py` y `pdf_auditoria.py` se relanzan solos con el Python que tiene sus módulos (`scripts/comun/interprete.py`, `asegurar("modulo")`): sumarlo a todo script que dependa de un módulo de otro intérprete.
- JSON con acentos en consola → `PYTHONIOENCODING=utf8` (si no, `UnicodeEncodeError: 'charmap'`).
- `cd` dentro de un comando Bash no persiste entre llamadas: rutas desde la raíz o `cd …;` en la misma línea.
- `curl`/`wget` los bloquea el plugin context-mode → `ctx_execute` (javascript `fetch`) imprimiendo sólo lo derivado. `sleep` largo en Bash también está bloqueado → esperar con un proceso en background o un Monitor.
- Memoria de GPU por proceso: `nvidia-smi` dice `[N/A]` en Windows → ⛔ NO lanzar `powershell` suelto desde Bash/PowerShell (abre ventana): hacerlo desde Python con el helper sin ventana: `python -c "import sys,subprocess; sys.path.insert(0,'scripts/sistema'); from sin_ventana import kwargs_sin_ventana as k; print(subprocess.run(['powershell','-NoProfile','-WindowStyle','Hidden','-Command',r\"(Get-Counter '\GPU Process Memory(*)\Dedicated Usage').CounterSamples | % {$_.Path+' '+$_.CookedValue}\"],capture_output=True,text=True,**k()).stdout)"` (idem `Shared Usage`). Disco: `df -h /c`; si cae de golpe sin archivos nuevos, es `C:\pagefile.sys` (mismo patrón con `Get-CimInstance Win32_PageFileUsage`, siempre con `**kwargs_sin_ventana()`).
- ⛔ ¿Lanzo otro editor/agente/control pesado? `python scripts/comun/ram_commit.py` (12-11, sin argumentos, UNA línea): «commit 67 % · OK lanzar (< 90)» (rc 0) o «commit 91 % · ESPERAR (≥ 90)» (rc 1). El tope es UNO: `scripts/comun/ram_commit.py` `UMBRAL_COMMIT_PCT` ← `scripts/comun/decisiones/ram_commit.json` (90 desde el 10-11, Leandro; antes 85). Nunca medir el commit a mano ni copiar el número en otro script (`from comun.ram_commit import puede_lanzar, commit_pct`).
- ¿Máquina lenta? `"/c/Program Files/Python312/python.exe" scripts/estado/quien_frena.py` (12-10, sin argumentos, ≤15 líneas): % de commit de RAM, los 6 procesos con más memoria privada (pid, GB, comando), quién tiene el turno de GPU y de Whisper, y marca «OTRA SESIÓN → preguntar a Leandro antes de frenarlo» si el proceso trae el scratchpad de otra sesión. Sale 1 si el commit ≥ el tope de `comun/ram_commit.py` (90 % desde el 10-11). No mata nada.
- `leer_frames.py --local` con el `python` del PATH (sin torch) se relanza solo con Python312 (12-10); un posicional que no es archivo ni carpeta sale con «¿la pregunta? va con --pregunta "…"» (rc 2). `pdf_auditoria.py`: `cierre` acepta lista, dict o string (se normaliza a `[{t, secciones}]`, 12-10).
- Matar un python que corre un servidor llama.cpp NO mata `llama-server.exe` (queda ocupando la VRAM): `python -c "import psutil; [p.kill() for p in psutil.process_iter(['name']) if (p.info['name'] or '').lower()=='llama-server.exe']"` (psutil no abre ventana; no usar `Stop-Process`/`taskkill` sueltos).

### rehook_broll.py  (04-10, Leandro: rehook sobre el hN.mp4 del zip)
`scripts/rehook/rehook_broll.py <plan.json> [--solo h1 h2] [--dry] [--sin-verificar]` · intérprete: `python` (se relanza solo con `C:/Program Files/Python312/python.exe`, donde están cv2 + rapidocr; `PYTHONUTF8=1`)
- uso: pega 1-2 b-rolls del banco a pantalla completa al INICIO de un winner (audio del hN copiado, mudos) y REPONE el subtítulo quemado que tapan. Plan = `Downloads/R72/_REHOOK-PLAN.json` (`piezas[{T,h,video,broll:[{desde,hasta,dice,clip}]}]`, opcional `"subs_fix": {"jingo":"Ginkgo"}`). Salida `FINAL CLAUDE/<T>-<h>-REHOOK.mp4` + `<T>/_rehook_work/<h>/reporte.json` (cortes con ms al ataque, cartelas repuestas con colores por palabra, estilo medido, verificación). Una pieza ≈ 1-2 min.
- `--dry` imprime SÓLO los cortes afinados contra el audio (energía 10 ms, ±0,12 s, cuadro anterior al ataque; pausa larga → justo tras el fin de la palabra anterior).
- piezas auxiliares: `subs_quemados.py <video> <transcript.json> <tmax>` (lista cartelas + estilo medido del sub quemado, sin Claude ni Gemini) · `ajustar_fuente.py` · `color_palabras.py` · `perfil_sub.py` (diagnósticos).
- ⚠ el subtítulo repuesto SIEMPRE queda en la posición del original aunque la persona del b-roll quede detrás (el reporte lista `sub_tapa_cabeza_cuello_en`); la duración se compara en CUADROS (el audio copiado pierde ~0,1 s de relleno en el contenedor, PCM idéntico).
- ⛔ (05-10) **corre `validar_plan.py` primero y CORTA si el plan está en rojo**; `--sin-gate` sólo si Leandro cambió la regla. Un clip de IMPACTO ya generado entra con su ruta ABSOLUTA en `"clip"` (`os.path.join(banco, abs)` devuelve la absoluta).
- ⚠ `reporte.json` de cada pieza: los b-rolls están en `broll[]` (`dur`, `aviso`), no en `cortes`; el resumen de todas → `resumen_rehook.py <plan>` (reescribe `R72/_REHOOK-INFORME.json`, que NO se actualiza solo al re-renderizar).
- ⚠ `sub_tapa_cabeza_cuello_en` (Haar) sobre la persona del B-ROLL **no es un problema**: la regla de captions es sólo para el que HABLA (CLAUDE.md, Leandro 27-09). No perseguirlo.

### Flujo de un rehook (05-10) — en este orden, todo local
1. `scripts/rehook/ubicar_proyecto.py R72 R73` → ¿el proyecto del winner está en disco? (< ~20 coincidencias de ~200 = no está; grep de la frase del hook en `guiones/`; tandas viejas borradas → se trabaja sobre el `hN.mp4` del zip).
2. `scripts/rehook/palabras_inicio.py R72 R73 [--hasta 10] [--max 2.5]` → palabras del inicio con tiempos y tramos candidatos desde 0 s.
3. `scripts/banco/clip_info.py r67- r68- r69-` (o `--buscar oreja dolor --carpeta pitido`) → qué MUESTRA cada clip (descripción Gemini, origen, t en su origen); elegir por eso, no por el nombre. `texto` en el índice suele ser sólo la etiqueta «MENTRA» (`_INDICE_LOCAL.json` → `ocr.textos`).
4. Escribir `Downloads/R72/_REHOOK-PLAN.json` (versión anterior → `.vN.json`) → `scripts/rehook/validar_plan.py --origenes r67 r68 r69`.
5. `scripts/rehook/rehook_broll.py <plan>` (≈ 1,5 min por pieza, en background) → `resumen_rehook.py <plan>`.
6. Prompts de los clips para Leandro → `scripts/rehook/prompts_rehook.py` (prompt de origen de cada clip del banco).
7. Subir a Drive → `scripts/drive/servir_cors.py` + Chrome (receta abajo).
- ⚠ (05-10) En un zip de REHOOKS los `rehook N.mp4` NO son material del rehook: son referencias de otra marca que se REPLICAN (flujo del doc de producción, arriba).

### palabras_inicio.py · validar_plan.py  (05-10, rehook)
`scripts/rehook/palabras_inicio.py <T>… [--hasta 10] [--max 2.5]` · `scripts/rehook/validar_plan.py [plan] [--origenes r67 r68 r69]` (sale 1 en rojo: >2 b-rolls, no arranca en 0, hueco entre b-rolls, b-roll > 2,5 s, clip inexistente u origen fuera de lista, dos del mismo origen en una pieza, clip repetido entre piezas; `"clip": "IMPACTO"` sin generar = aviso).

### Extensión «Cola Flow v2» + puente_flow.py (26-10; `scripts/flow/extension-v2/README.md`)
B-ROLL / UGC IA pegados o la cola de una tanda, hasta 3 a la vez, con Lite [Lower Priority]. Antes de cargarla hay que APAGAR la v1. Claude: `python -I scripts/flow/puente_flow.py prender` → `… broll bloques.txt` / `… ugc bloques.txt --subir foto.png` / `… cola H29 --pieza c6 --estado` → `… empezar` → `… estado` (quién espera ❤ → `… elegir <id> <n>`; «NECESITA LA MANO» → avisarle a Leandro) → `… tiempos <T|carpeta>` (minutos por clip). Lista pegada → `<carpeta|COLA-FLOW/<fecha>>/<bf|ugc>-NN-<slug>__vK.ext` + `_cola-flow-<fecha>.json` (prompt COMPLETO por archivo); cola de tanda → igual que la v1 (sigue con `registrar_bajadas.py`). Lo SIN PROBAR está en `FLOW-MAPA.md` § Extensión v2.
- (17-11, 0.7.2.22) `… abrir [url] [--ventana] [--cerrar-huerfanas] [--seco]`: sin url = «Mentra Labs»; `--ventana` = ventana nueva (sola si el perfil no tiene ninguna); `--cerrar-huerfanas` = cierra las pestañas de Flow que no contestan SÓLO con nada en vuelo; con el puente apagado lo prende (espera ≤ 35 s la 1.ª consulta); con la extensión sin consultar (Brave cerrado) lanza el navegador fijado A MANO en `scripts/flow/navegador_flow.json` (Leandro 17-11, opción A; nunca lee ni lista perfiles; sin config → ✗) y espera ≤ 90 s; `--seco` = dice qué haría (el comando exacto), no prende ni lanza; con FRENO DE CUENTA o «actividad inusual» no abre ni lanza nada. MCP: `pestanas` accion «abrir» (+ `seco`).

### Extensión «Cola Flow» + registrar_bajadas.py (26-10; `scripts/flow/extension/README.md`)
Flow corre en la pestaña de Leandro con la extensión → baja `<T>/<carpeta>/_variantes/<id>__vK.*` + `<T>/_flow/extension/<id>.json` → `python -I scripts/flow/registrar_bajadas.py <T> [--seco] [--elegir-favoritos]` (→ `estado.json`: video `bajado` + ❤ en `favorito_leandro`; imagen `elegido` + copia a `destino` si está libre; nunca toca un `elegido`) → `elegir.py` con Python312. Selectores: `scripts/flow/selectores.json` § `ext` (copia en `extension/`).

### servir_cors.py — subir videos > 10 MB a Drive  (05-10)
⛔⛔⛔ **ANTES DE TODO (19-10, 3.ª vez):** la carpeta se abre SIEMPRE como `https://drive.google.com/drive/u/0/folders/<id>` (cuenta `/u/0/` = **leannnroldan@gmail.com**, tres «n», la de Leandro, con espacio). NUNCA `drive/folders/<id>` sin `/u/0/`: Chrome abre `/u/1/` = leaaroldan@gmail.com (30/30 GB LLENA). Leer el email activo (`aria-label` «Cuenta de Google») antes del drop. «Tu almacenamiento está lleno» = CUENTA EQUIVOCADA → pasar a `/u/0/`; JAMÁS pedirle espacio a Leandro. El conector Drive (MCP) es leaaroldan: crea carpetas, pero no mueve ni borra lo de leannnroldan → para reemplazar, drop con «Reemplazar elementos existentes».
`python scripts/drive/servir_cors.py "<carpeta>" --puerto 8765` (en background; sólo 127.0.0.1; matarlo al terminar: `python -c "import psutil; [psutil.Process(c.pid).kill() for c in psutil.net_connections('tcp') if c.laddr and c.laddr.port==8765 and c.status=='LISTEN' and c.pid]"`, sin PowerShell).
- Chrome («claude», `switch_browser` si hay 2 conectados) en la carpeta de Drive. La 1.ª vez Chrome pide el permiso de RED LOCAL: hasta que Leandro lo da, la pestaña se congela (CDP timeout).
- ⚠ (17-10) Abrir la carpeta en `drive.google.com/drive/u/0/folders/<id>` (leannnroldan): `u/1` = leaaroldan está LLENA (30/30 GB) y la subida cuenta al que sube. Permiso de red: `navigator.permissions.query({name:'local-network-access'})` = «prompt» → el fetch queda en 0 bytes sin error hasta que Leandro toca «Permitir». Carpeta de la tanda = «H<NN> <TIPO>» (la crea el conector con `create_file` mimeType folder), archivos sueltos adentro.
- En `javascript_tool`, bajar cada archivo con `(await fetch(url)).body.getReader()` → chunks → `new File(parts, nombre, {type:'video/mp4'})` y guardarlo en `window` (lanzarlo sin `await` y consultar después). ⚠ `fetch().blob()` falla en 27 ms («Failed to fetch»).
- **UN solo** `dragenter/dragover/drop` sintético con el `DataTransfer` sobre `document.elementFromPoint(centro)`. ⚠ Un 2.º drop SUBE TODO OTRA VEZ aunque se cancele el diálogo «Opciones de carga».
- Verificar con el conector Drive (`search_files parentId=…`, `fileSize` = disco; el listado viene paginado). Las copias se mandan a la papelera DESDE CHROME (ctrl+click en cada card, ubicada por `data-id` con `elementFromPoint`, y luego el ícono papelera): el conector no puede, porque es otra cuenta.
- Mientras sube, la pestaña no responde a screenshots: verificar por el conector.

### Elegir el b-roll de una frase (07-10)
- `PYTHONUTF8=1 "C:/Program Files/Python312/python.exe" scripts/banco/elegir_broll.py "<frase>" --oracion "<oración entera>" [--anterior <clip que va justo antes>] [--sexo M --edad 60] [--sin-persona] [--ledger FOUNDER/<proyecto>] [-n 3]` → 3 clips del banco o `SIN B-ROLL: …` (tensión / nada pega: queda la persona). Usarlo ANTES de elegir a mano con `buscar_broll`/`clip_info --buscar`. La elección final la hace Gemma LOCAL (llama.cpp; usa el servidor vivo en :8098 o arranca uno): 10-90 s por frase; `--api` = Gemma por API; `--sin-rerank` = sólo palabras (flojo, sirve para ver la línea `descartes:`). Un `SIN B-ROLL` es válido: no se rellena con «lo más parecido».
- Criterio por tipo de frase ya incorporado (`INTENCIONES`): sublingual → `sublingual/` sin ugc obligatorio · síntoma → persona viviéndolo · resultado → transformación · negación/característica → componente 3D, beneficio, natural o producto · beneficio de uso → frasco/sublingual · ingredientes → el de ese ingrediente; «sólo REAL» sólo para plantas (ginkgo, melisa); vitaminas/minerales aceptan el 3D del compuesto.
- Frase con SUBTEXTO («probablemente te diga bien» = oculta el problema): la búsqueda por palabras no encuentra candidatos → pasar como frase lo que la oración CUENTA («mujer mayor con el pitido sin resolver, se toca la oreja») y la frase real como `--oracion`.
- VARIAS frases: `scripts/banco/elegir_lote.py analisis/auditoria-broll/R4.json <id>… [--sexo F --edad 62]` (un servidor para todo el lote; arma `--anterior` y `--ledger` solo).

### Auditoría de b-roll con feedback de Leandro (07-10) — en este orden
1. `scripts/verificar/auditoria_broll.py FOUNDER/<P1> [FOUNDER/<P2>] --out analisis/auditoria-broll/<NOMBRE>` → `<NOMBRE>.json` + `_frames/` (tramos de split/compose/_broll_extra, frase tapada, oración, lo que el sistema sabía, reemplazos del 07-10). ⚠ Antes: `scripts/estado/actividad_proyecto.py` (si otra sesión re-edita, los t0 corren).
2. `scripts/verificar/pagina_auditoria_broll.py analisis/auditoria-broll/<NOMBRE>.json` → `<NOMBRE>-pagina.html` → Artifact con `capabilities {"db": {}}` (1.ª vez); republicar al MISMO archivo conserva las respuestas.
3. Leer las respuestas: `ArtifactData list` de la colección `feedback` con `out_dir analisis/auditoria-broll/_feedback_db` (doc = id con «.» → «_»; 1 JSON por tarjeta). Nunca a mano en el chat.
4. Notas de Leandro → criterio: `INTENCIONES` de `elegir_broll.py` + `asentar_regla.py` (CLAUDE.md + `reglas/BROLL.md` § Criterio por tipo de frase + skill + recordatorio).
5. Correcciones de los videos → lista con clip elegido por tramo (`Downloads/FOUNDER/_CORRECCIONES-BROLL-AUDITORIA-07-10.md` es el modelo) → agentes `editor` o la sesión que edita ese proyecto.
6. Medir: `scripts/verificar/eval_elegir_broll.py <NOMBRE>.json analisis/auditoria-broll/_feedback_db/feedback --correr` (usa `--sin-ledger`; con la GPU libre).

### Indexar el banco con Gemma LOCAL (07-10)
- Lanzar SIEMPRE en background: `"C:/Program Files/Python312/python.exe" scripts/banco/supervisor_indexado.py [--motor llama]` (retoma lo hecho; log `analisis/auditoria-broll/_gemma_local.log`; pausar: crear `analisis/auditoria-broll/_PAUSA`). Lo pendiente: `analisis/auditoria-broll/_INDEXADO-PENDIENTE.json`.
- Motor `auto` (default): arranca llama.cpp, mide su memoria dedicada y, si quedó en compartida, sigue solo con hf. No hay que decidir nada. `python scripts/banco/indexar_gemma_local.py` sin `--limite` ya se relanza solo como supervisor independiente de la sesión. Antes de bajar un modelo: `scripts/sistema/liberar_disco.py --necesito <GB>`.
- Re-hacer clips puntuales: `scripts/banco/indexar_gemma_local.py --solo clave1,clave2` (claves del banco con «/»).
- Leandro agrega clips a `pitido/first pitido/` (copias, 08-10): `python scripts/banco/first_pitido.py --aplicar` (les pasa la ficha del original del mismo nombre, sin re-indexar) y, para los que lista «sin original», `indexar_gemma_local.py --solo "<clave>"` con `"C:/Program Files/Python312/python.exe"`.

## CORRECCIÓN POR VENTANA (07-10; `scripts/componer/parche_ventana.py`) — re-renderizar SÓLO lo corregido
Cuándo: la corrección NO cambia lo que se DICE (cambiar un b-roll de un tramo split/full, un subtítulo/preset, una placa) y la pieza ya está entregada. Si cambia el habla, o toca los primeros 0,4 s / el cartel del hook / zoom o pantalla verde compuestos aparte → ruta completa (`editar.py … --desde <paso>`).
0. ⭐ **Uso normal en una corrección (08-10, VIGENTE; agente `editor` paso 9.ter):** cambiar la config de la pieza en su lugar (`job.json`, `edit/split.json`, `_edicion.json`) y correr `parche_ventana.py <proy> adN --desde T0 --hasta T1 --capas <capa> --aplicar` SIN `--*-merge` (sin merge = toma la config ACTUAL) → `editar.py <T> adN --solo cierre`. Capa: subtítulo / preset / placa → `texto` · b-roll de split o full → `video` · los dos → `todo`. «NO SOPORTADO» o «gates en ROJO» → ruta completa (`editar.py … --desde <paso> --hasta fx`), sin re-intentar ni aflojar. El motivo del rojo queda en `_parche_gates.log` y `_parche.json["rojos"]` (no re-correr para saberlo). Rojo a3 en un BORDE de la ventana = el código de render cambió desde la entrega (08-10 ad4: presets ×1,2) → ruta completa, es lo esperado.
   ⭐ NVENC (08-10): el entregable SIN SEI de x264 (casi todos los de FOUNDER) también se parchea: `codificador()` repite `venc(18)` (cq 22) + GOP 30; SPS/PPS idéntico. MADRE ad2: texto 31 s y video 72 s VERDES; ad6 capa video muere en rembg/cuDNN si tiene presets «detrás» (otra pieza).
   Probado 08-10 en R4-MADRE: texto ad5 VERDE (79 s) · texto ad4 VERDE (66 s) · video ad4 ROJO a3 (entregable anterior a presets ×1,2) · negativas ROJO (correcto) · `parche_vs_completo` VERDE.
1. Ver la ventana sin renderizar: `python scripts/componer/parche_ventana.py FOUNDER/FOUNDER-R4-MADRE ad4 --desde 14.83 --hasta 17.17 --capas todo --solo-ventana` (imprime región y ventana en CUADROS; `--desde/--hasta` se pasan a cuadros UNA vez, `round(t·30)`; no escribe nada; con GOP irregular la ventana real sale más angosta que la que muestra, y lo avisa).
2. Probar sin tocar nada: `… --capas video --split-json <split nuevo.json> --salida Downloads/FOUNDER/_prueba_parche/ad4` (b-roll) · `… --capas texto --job-merge <{"fix": {…}}.json> --salida …` (subtítulo) · `--edicion-merge` (campos de la pieza en `_edicion.json`). Deja `final_parchado.mp4` + `_work/` + `_parche.json`; los gates se imprimen al final (rojo = sale con error).
3. Aplicar: lo mismo SIN `--salida` y con `--aplicar` → respalda en `edit/_parche_original.mp4` / `_parche_prev.mp4`, reemplaza `FINAL CLAUDE/<proy>-adN.mp4` (y `av_nosubs.mp4`, `split.json`/`job.json` si hubo cambio) y escribe `edit/_parche.json`. Después `python scripts/verificar/cierre_pieza.py <T> adN` corre `parche_integridad` sobre el entregable.
4. Medir contra el render completo con las herramientas reales: `python scripts/verificar/parche_vs_completo.py <proy> adN --parche <DIR> [--split-json …]` (~5 min).
5. Prueba de que los gates atrapan: `--prueba-negativa corrimiento|musica` (rompe a propósito 1 cuadro / 200 ms de música; debe decir «ROJO (correcto)»).
- La 1.ª vez el entregable (GOP irregular, hasta 250 cuadros entre IDR) se re-exporta UNA vez con GOP de 30 (`DIR/final_gop30.mp4` = base de comparación); desde que `fx_pass` exporta `-g 30` ya no hace falta.
- Mide: Remotion pesa ~40-60 s fijos aun para 2 s de ventana (vp8). **Capa guardada (08-10, HECHO):** todo render completo de `render_ugc.py` deja `_remotion/capa_guardada.mkv` (FFV1 sin pérdida, ~77 MB/32 s); el parche la usa sola cuando el props actual tiene el mismo sha (típico: corrección de b-roll con `--capas video`) y se salta Remotion (ad4: 40 s vs 56 s con ventana de 9,5 s; salida bit a bit igual). Texto cambiado o piezas renderizadas antes del 08-10 → renderiza como siempre. Para forzar: `--sin-capa-guardada`. Sirve sólo si el último render completo es el del entregable (tras un parche de TEXTO aplicado la guardada ya no coincide y se renderiza).
- ⭐ (01-11, HERRAMIENTA pend0111, H66 R4 ad2; DEFAULT desde 01-11 15:1x: la ventana CONSERVA el orden con que se entregó la pieza — marca → nuevo, `final_txt.mp4` sin marca → viejo — y lo dice; `true`/`false` explícito lo cambia) **Cartel/sub en el orden NUEVO → por VENTANA** (`--capas texto`): el cartel parte de la base SIN subs (recorte sin pérdida) y la ventana re-quema `master.ass` encima (`etapa_sub_encima`, `setpts=(N+F0)/(30*TB)`, mismo filtro y crf que `subs.py`). También: cartel que mide pelo/mentón en modo ABSOLUTO (tpad + recorte, F0 > 0) · cartel sin `--tapar-cabeza` ya no es NO SOPORTADO · apertura whip por pieza (y `--sin-whoosh`) · ventana que arranca a < 6 cuadros con whip → desde 0 · FOUNDER con `--aplicar` rehace `final_sinmusica` y dice el comando del completo (`hook_mas_cuerpo.py`). Si el cartel ocupa todo el hook (6 s), la ventana es el video ENTERO: a3 mide la alineación por vecinos (el cuadro propio le gana a k±1/k±2). Medido en COPIA de ad2: parche 9 s ×2 VERDE, 99,0 dB contra la V2 de la ruta completa (36/33 s + cierre); negativa ROJA. Contra un entregable ya hecho por la ruta completa: `parche_vs_completo.py <proy> adN --parche <DIR> --referencia <V2.mp4>` (ANTES/DESPUÉS en la ventana, bit a bit fuera).
- ⚠ Prueba de ruta completa sobre una COPIA: exportar `FINAL_CLAUDE=<scratch>` (desde 01-11 `editar.dir_entrega` re-enraíza ahí una «entrega» absoluta del `_edicion.json`; antes escribía el FINAL CLAUDE REAL).

## HOOK DE PANTALLA NEGRA + RUIDO BLANCO (08-10; R4-ANG ad10 «single»; `scripts/audio/ruido_ventana.py`)
1. Clip mudo `edit/_negro_ondas.mp4` (1080×1920, 30 fps, ≥ ventana: ffmpeg `aevalsrc` → `showwaves mode=cline` gris `0xC8C8C8` → `pad` negro → `gblur`). 2. En `edit/split.json` un plano `{"t0":0,"t1":<fin del take 1 de timeline.json>,"modo":"full","in":0,"clip":<ruta absoluta>}` ANTES de los cutaways. ⚠ `plan_broll.py --aplicar` REESCRIBE `split.json`: volver a agregar este plano después de cada `--aplicar`. 3. `_edicion.json[adN]["ruido_blanco"] = {"desde":0,"hasta":<mismo t1>,"lufs":-30,"fade_in":0.2,"fade_out":0.05,"musica_in":0.25}`. 4. DESPUÉS de fx (y de cada `--desde subs`): `python scripts/audio/ruido_ventana.py FOUNDER/<proy> adN` (imprime LUFS del ruido, de la mezcla y de la música dentro/fuera). Sin música antes del corte: la resta de música es de la ventana entera con rampa de `musica_in` s al salir.

## ESTÁNDAR DE TEXTO EN PANTALLA (07-10; `scripts/comun/texto_estandar.py`)
- Carteles/placas/rótulos/slideshow = ascendente 49 px, texto ≤ 784 px (margen 148), interlínea 85, a 1080×1920; no entra → más renglones. Es el DEFAULT: `texto_pantalla.py "…"` sin `--fs`; `--fs N` o `--ancho-pct N` (legado) sólo si Leandro lo pide. `slideshow.json`: `tam`/`ancho_max`/`factor_ref` ignorados (`"estandar": false` los devuelve). `rotulo_dia.py`/`cartel_chat.py`: sin `--fs`. `placas_color` : sin `fs` en la placa.
- Gate: `.venv-voz/Scripts/python.exe scripts/verificar/tamano_texto.py <entregable> <ref> [--ass edit/master.ass] [--sin-estandar]` (rojo si un cartel no-subtítulo se sale de 49 px ±10 % o margen < 133). Medir un PNG/cuadro: `python scripts/verificar/medir_altura_letra.py <archivo> [--t s] --tinta clara|oscura [--roi x0,y0,x1,y1]`.
- **B-roll que empieza/termina en un corte del a-roll (07-10):** `python scripts/componer/snap_broll_cortes.py FOUNDER/FOUNDER-R4-MADRE adN` (sólo tabla; exit 1 si hay bordes fuera de regla) → `--aplicar` (backup `.bak`) → re-componer: split.json con `split_aroll.py … --job` o `editar.py <T> adN --desde build`; pantallas verdes de `compose.json` con `marco_pip` (un `--desde build` las pierde) → `editar.py … --desde qa_build` → `python scripts/verificar/bordes_broll.py <proy> adN` (0 «CORTE DESFASADO») + `costura_degrade.py`.

## RE-ANOTAR VISTOS tras un re-render (07-10; `texto_vs_cara_final --visto` + `vistos_pendientes.py`)
Un re-render (crf, cartel, subs) cambia la firma de cuadros y el VISTO vuelve a rojo. Sólo el coordinador, de a UNA pieza:
1. `.venv-voz/Scripts/python.exe scripts/verificar/vistos_pendientes.py <PROY> [adN]` → lista los que YA NO valen, crea `_auditoria/vistos_<proy>-<adN>.png` e imprime un `--visto` por ventana.
2. MIRAR el png (un cuadro por ventana, motivo viejo rotulado). Sigue siendo falso → copiar el comando impreso (`texto_vs_cara_final.py <PROY> adN --visto T0-T1 "motivo" --tipo "…"`); si es real, se corrige la pieza.
3. `python editar.py <TANDA> adN --solo cierre`. Antes de anotar, `texto_vs_cara_final.py … --sin-vistos` dice qué marca el gate crudo (filtra solo etiquetas del b-roll, el cartel del hook y basura de OCR: ya no hace falta anotarlos).

## NOMBRAR CAPTURAS DE COMENTARIOS con su texto (07-10; `scripts/componer/renombrar_comentarios.py`)
Leandro: «nombrar cada imagen con el comentario que almacena `Downloads/comments`» (2 veces el 07-10). 0 tokens, sin mirar imágenes.
1. `.venv-voz/Scripts/python.exe scripts/componer/renombrar_comentarios.py` → propuesta (sólo `postfully-*`/`ad*.png` no listados en `comments/_RENOMBRADOS.md`). RapidOCR está SÓLO en `.venv-voz` (el python del sistema no lo tiene).
2. El OCR pierde acentos y en las burbujas de TikTok parte el texto en trozos desordenados con basura de emojis («Se r termino el me frasco O…»): escribir un json `{archivo: "texto corregido"}` en el scratchpad (si las capturas son comentarios que escribimos nosotros, el texto está en la conversación) → `--nombres fix.json --aplicar` (renombra y agrega las filas a `_RENOMBRADOS.md`).

## Voz escondida: pedacitos + control final (08-10; `comun/voz_pedacitos.py`, `verificar/voz_escondida.py`)
1. Crudo nuevo: `python scripts/componer/tomas_founder.py <PROY> F1 --transcribir --plan` (por pedacitos; ~8-9 s por minuto de crudo con GPU, 1,4-2× el pase largo, y es el que no esconde intentos). Lee: «N palabras de intentos fallidos marcadas NO VAN», `⚠ INTENTO REPETIDO … sacar a-b` (crudo) y los `~ ruido` descartados. Probar sin pisar: `--transcripts-dir <carpeta>`.
2. Al cortar, `_tomas.json` trae `"sacar": [[t0,t1]]` por clip (s del clip) = `removed` del job / `quitar_tramo.py <PROY> adN <toma> t0 t1 --reemplazar`.
3. Una toma ya hecha: `python scripts/verificar/intentos_repetidos.py <PROY> adN` (caso D = hallazgo con el `removed`). Entregable: `python scripts/verificar/voz_escondida.py <PROY> adN` (rc 1 = imprime intentos y el comando listo; `--video` + `--timeline` para un entregable viejo; `--guion G.md --n N` para una pieza que no está en `_edicion.json`). v2 (08-10): corre SIEMPRE, sobre el entregable, en cualquier pieza (founder, a-roll Veo, VO, rehook); 3-35 s por pieza.
   · **Falso positivo**: SÓLO el coordinador, después de OÍR el tramo: `--visto T0-T1 "motivo"` (firma = energía de esa ventana).
   · **`voz_escondida ROJO — NO VERIFICADO: …`** (sin audio medible / entregable inexistente / Whisper caído): nunca es «no aplica». Pieza sin voz de verdad → `"sin_voz": true` en `_edicion.json` (rc 0 con su línea); pieza con voz que no se pudo medir → oírla y `--visto todo "motivo"`.
   · **Línea «LÍMITE … palabrita(s) suelta(s)»**: el control no puede juzgar sin falsas alarmas un resto de intento recortado; mirar los tiempos que lista si la pieza tuvo `removed` a mano.
4. Suelto: `python scripts/comun/voz_pedacitos.py <video> --t0 12 --t1 27 [--guion f.md]` imprime pedacito · tiempos · texto (`[RUIDO: …]`) y `INTENTO REPETIDO`; el detector completo: `python scripts/comun/voz_intentos.py <clip> --guion f.md` (vía, `sim` acústica, ventana `sacar`).
5. Trampa: el ruido se decide contra el GUIÓN; sin guión sólo valen las señales de Whisper y el criterio es más estricto (n-grama ≥ 3 palabras, sin conteo). El texto NO alcanza para llamar «intento» a algo: frases en paralelo del guión («A la semana uno / dos») y homófonos («Sí.» / «Si tu mamá») repiten texto y suenan distinto; el audio (DTW/MFCC `sim_arranque`) manda.
6. **BATERÍA** (tocar `voz_pedacitos.py`/`voz_intentos.py`/`voz_escondida.py` o un umbral → correrla): `python scripts/verificar/test_voz_escondida.py` (~1-8 min; `--rapido` = 20 casos; rc 0 sólo si todo pasa). Un límite nuevo que no se puede cubrir sin romper otro caso se agrega a `CONOCIDOS` con su número, nunca se borra el caso. Umbrales con su calibración: comentario sobre `SIM_MAX` en `voz_intentos.py`. `--barrido` / `--barrido-founder` miden todos los entregables de FINAL CLAUDE (hallazgos reales y falsas alarmas).

7. **Pieza PEGADA (09-10; R2-LEJO: hook + `ALEJO-EDIT/CUERPO-CTA-ALEJO-split.mp4`)**: se detecta por la carpeta `<ad>/_pegado/`; el guión que se mide es hook + cuerpo (`founder-alejo-7.md` § 1 sin `[HOOK]`). Cuerpo distinto → en `_edicion.json` `"cuerpo": "<ruta.mp4>"` y `"cuerpo_guion": {"md": "guiones/…md", "n": 1, "sin": ["HOOK"]}`. Sin eso el aviso dice «cuerpo pegado <ruta> sin guión». Si el entregable no está en FINAL CLAUDE: `--video <ad>/_pegado/final_fx.mp4`. Esperable: ≥ 90 % de pedacitos coinciden (R2-LEJO ad1: 95 %); un «no coincide con el audio» en una pegada = revisar el registro del cuerpo, no el guión del hook.

## AUTOCORREGIR un cierre en rojo (08-10; `scripts/verificar/autocorregir.py`, paso de `editar.py`)
Leandro aprobó: ante un ROJO se prueban los arreglos deterministas conocidos y se frena sólo en lo que pide criterio. Cada arreglo codifica el PORQUÉ de la regla; si la condición no se cumple NO arregla.
1. Prender: `"autocorregir": true` en la pieza (o `_default`) de `_edicion.json`. Apagado por default. A mano: `python scripts/verificar/autocorregir.py <TANDA> adN [--solo-diagnostico]` (diagnóstico = no cambia nada). `--sin-autocorregir` / `EDITAR_SIN_AUTOCORREGIR=1` lo apagan.
2. Dispara en `qa_subs`/`qa_final`/`cierre` en rojo; máx. 2 vueltas (arreglar → `editar.py --desde <paso mínimo> --hasta fx --seguir` → cierre); 2 intentos por rojo (sólo gasta intento un arreglo APLICADO; estado en `edit/_autocorreccion_estado.json`, se borra en verde). Si la re-corrida no rehace el entregable, revierte lo tocado.
3. Resultado en `<pieza>/edit/_AUTOCORRECCION.md`: regla, medida, qué cambió, resultado y «Queda para criterio» (con el comando ffmpeg para Leandro en «toma sin su última palabra»).
4. Condiciones (resumen; el detalle está en el docstring): sub sobre cara → cutaway vecino ≤ 3,0 s o `mv_zonas` mínimo (zona = inicio de los carteles del `master.ass`, ≤ 150 px de las vecinas, mv ≥ 300) · contraste → `silueta_fuerza` 1,0, si no «pide b-roll más oscuro»/frena · cuadro intruso → declara sólo con luz del fx Y 0 en `final.mp4` · plena voz → mover a la minipausa o declarar con la medida · palabra de 0 s → valle de energía ≥ 4 dB · sustitución → fonética ≥ 0,55 + segundo oído turbo; habla real = «proponer corrección de guión» · toma sin última palabra → sólo mide.
5. Trampas: `texto_vs_cara_final`, `coherencia` y `bordes_broll` buscan el entregable SIEMPRE en `FINAL CLAUDE/<proy>-<pieza>.mp4` (ignoran `entrega`): una prueba con otro nombre de proyecto deja entregables ahí y hay que borrarlos. `mv_zonas` se aplica por el INICIO de cada cartel (`a ≤ t < b`).

## Registro automático de tokens: qué se registra, dónde y qué hacer con cada aviso (09-10)
Todo con `PYTHONUTF8=1`. Se registra SOLO; esto es para leerlo y actuar. Tabla completa: `reglas/SISTEMA-Y-PROTOCOLO.md` § Registro automático de tokens.
1. Piso de contexto: al abrir sesión, `registro_tokens.py` imprime ≤ 4 líneas SÓLO si hay aviso. A mano: `python scripts/analisis/piso_contexto.py` (informe) · `--veredicto` (avisos con acción) · `--registrar` (escanear lo nuevo) · `--desde AAAA-MM-DD`. «Plugins cargados» = lo apaga LEANDRO en claude.ai › Settings › Plugins (o `/plugin`).
2. Mediciones a mano: el hook avisa a la 3.ª/8.ª/15.ª con la alternativa. Ranking: `python scripts/analisis/mediciones_a_mano.py --desde <AAAA-MM-DD> --registrar` (1-2 min; reemplaza el registro del mismo rango). Alternativas: `python scripts/estado/pieza_info.py <T> <p> informe|rojo|log|json <archivo>|probe <archivo> [lufs]|media`.
3. Costo de tanda: `python scripts/analisis/costo_edicion_tanda.py R<NN> --cerrar` ya corre `piloto_tokens.py` (`piloto_tokens.py R<NN> --seco` = ver sin escribir). Si dice «sin costo»: el formato del `.md` de costo cambió.

## Titular ARRIBA con la cabeza alta: «Bajar a Gonza» (10-10, `bajar_aroll_titular.py`)
Cuando arriba del pelo quedan < ~230 px (espacio_libre: «y 230-3xx») y el titular debe ir arriba. 1) `editar.py <T> <p> --hasta build`; plan de b-roll (`plan_broll --aplicar`). 2) `python scripts/componer/bajar_aroll_titular.py <T> <p> --desde 0 --hasta <fin del 1.er tramo = borde del 1.er cutaway/minipausa>` (mide el pelo, escala auto ≈0,93; imprime el `--y` del cartel). 3) `_edicion.json[pieza].cartel_opts`: `--banda arriba --y 240 --desde 0 --hasta <mismo t1> --tapar-cabeza`. 4) `editar.py <T> <p> --desde build --seguir` → `--solo cierre`. Entrada/salida secas; `--quitar` deshace. Si el plano `_titular_bajo` tocara otro b-roll, SOLAPA: t1 = t0 del cutaway.

### broll_reuso_founder.py — notas a mano (11-10, gate del cierre FOUNDER, NO declarable)
`scripts/banco/broll_reuso_founder.py <FOUNDER/FOUNDER-H22> [adN]` · rc 1 = hay clips ya usados en OTRO proyecto FOUNDER u otra pieza de la misma renovada (imprime clip → proyecto pieza). Cruza `ad*/edit/{compose,split,job}.json` (src/clip) + TODOS los `_BROLL-USADOS.md` (FOUNDER/*, GON/*) + ALEJO-EDIT; clave = nombre de archivo.
- `--libres <carpeta del banco> [--n 40]` (p. ej. `pitido/3d`, `oido/circulacion`): clips que NINGÚN proyecto FOUNDER usó y con descripción en `_INDICE_GEMINI.json`, para elegir el reemplazo. Se suma solo al `cierre` de FOUNDER (`cierre_pieza.py`).
- (01-11, inserts fuera del tope) **`plan_broll.py <proy> <pieza> --ventana-insert "texto" [--tramos-mas 0|1|2]`** (sólo lectura, pieza ARMADA): ventana de un INSERT = su tramo + 1 por default (máx. + 2, sin pisar otro b-roll/insert/plano) + los comandos `post_fx --agregar insert_recuadro` / `inserts_detras --sugerir`; última línea `VENTANA_INSERT t0= t1= tramos=`. El gate `broll_vs_reglas --solo-duracion` (cierre `broll_3s`) saca del tope los inserts (plano `insert` de split · recuadro de compose `w` < 1000 sin card ni panel · post_fx `insert_*` · `inserts_detras`) y da `!!` si uno abarca > 3 tramos (`tramos_sentido`); fondo de pip/croma, franja, split y full siguen con tope.
- (11-10) **`plan_broll.py <proy> <pieza> --libres <carpeta>` y `elegir_broll.py "<frase>" --ledger <proy> [--pieza adN]`** con un proyecto FOUNDER (o `GON/*`) YA excluyen lo que frena `broll_reuso_founder.py` (misma función: `usados_por_otros()`, todos los ledgers `FOUNDER/*` + `GON/*` + compose/split/job de otros proyectos y piezas). Con `--ledger` FOUNDER pasar `--pieza adN` para que los clips de la propia pieza no cuenten como reuso. Ya no hace falta cruzar a mano.

### micro_plano.py — notas a mano (10-10, gate del cierre, NO declarable)
- `python scripts/verificar/micro_plano.py <proy> <adN> [--video X] [--sin-scene]` → rc 1 si algún plano del ENTREGABLE dura < 0,3 s (a-roll o b-roll entre dos cortes, contando inicio y fin; sin excepción por enumeración). Fuente: timeline real (`bordes_broll.tramos` + cortes de toma no cubiertos por un cutaway full + largo del mp4); scene-detect (`select='gt(scene,0.25)',showinfo`, ráfagas ≤0,12 s = UNA luz) sólo avisa (⚠).
- ROJO ACEPTADO EN LA ENTREGA (11-10): `<pieza>/edit/rojos_entrega.json` = `{"micro_plano"|"broll_3s": {"aceptado","nota","lineas":["!! MICRO-PLANO 17.692-17.700 = …"]}}` (copiar las líneas `!!` del `_ROJO.md`). Sólo las ETAPAS (`etapa_pieza.py av`, o sea `editar.py --desde subs` sin `--sin-etapas`) lo leen: si TODAS las líneas `!!` actuales están en el registro (mismo texto, números ±0,034 s) → `OK — rojo aceptado en la entrega (igual): micro_plano ×3` y sigue; una línea nueva/distinta → ROJO como siempre. El cierre completo NO lo usa (sigue rojo). Hoy: R74 ad2 (micro_plano ×3) y ad3 (micro_plano ×1, broll_3s ×1). Piezas nuevas: no se registra nada (gates NO declarables).
- `python scripts/verificar/micro_plano.py --video X.mp4` → sólo scene-detect (completos / reportes, sin timeline). Registrado en `cierre_pieza.py` (`--solo cierre`) y, desde 11-10, en la etapa `av` (antes de subs, sobre `av_nosubs.mp4`).
- Rojo → `plan_broll.py` estira solo el último cutaway al fin del video; si no puede, `COLA_AROLL_MICRO` con las 3 salidas (correr el inicio a otra minipausa · recortar la cola de silencio · terminar en a-roll ≥ 0,3 s). `hook_mas_cuerpo.py` imprime `!! MICRO-PLANO` si la costura (hook_fin ±1,5 s) tiene dos cortes a < 0,3 s.

### titulos_marca.py (10-10 MAQUETA-1009; fuera del índice generado por tope de tamaño)
`scripts/presets/titulos_marca.py <video> <config.json> <salida.mp4>` (correr con `.venv-voz/Scripts/python.exe`: pide `fitz`)
- (10-10 MAQUETA-1009) Títulos ×1,2 por DEFAULT (`TIT_ESCALA`; `"escala_titulos"` lo pisa) · `"logo":[{"beats":[0,1],"png":…,"ancho":620,"cy":470,"t_ent":0.9,"salida":0.3,"nube":true}]` (recorta a su alfa; entra desde arriba expo + opacidad con curva SIEMPRE) · `"insert":[{"clip":…,"desde_palabra":"zumbidos","hasta_palabra":"oídos","lado":560,"radio":32,"cy":470,"in":0,"fade":0.2}]` (1:1 centrado, esquinas redondas, sin audio; o `t0`/`t1`) · `"subs":{"colores_palabra":{"ginkgo":"#7FB82A",…},"mayus":true,"nube":false}` (clave sin mayúsculas/puntuación, palabra entera; nube default true).
- (v6) el `insert` abre por DEFAULT con wipe arriba→abajo (`"apertura":"arriba_abajo"`, `"t_ent":0.25`, expo ease-out, máscara geq; `null` = sin wipe); a +0,10 s ya está ~94 % abierto. Salida → copiar a `edit/final_marca.mp4` (+ `.palabras.json`) antes de `--solo cierre`.

### Cabeza del fondo de un PIP antes de elegirlo (11-10)
`python scripts/banco/cabeza_en_fondo.py <banco/carpeta/clip> [clip2 …] --banda-y0 84 --banda-y1 445 [--lista f.txt --cuadros 5 --paso 0.5 --t0 0]` → una línea por clip `OK|ROJO|SIN PERSONA y_mín y_máx clip`; ROJO = la cabeza empieza por encima de `banda-y1` (queda bajo el titular/card). Rutas relativas al banco OK. ~3 s por clip.

### sub_vs_cabeza_pip con compose.json de `pips[]` (11-10)
`python scripts/verificar/sub_vs_cabeza_pip.py Downloads/FOUNDER/FOUNDER-H22/adN/edit` (FOUNDER: la carpeta `edit`; acepta compose viejo `matte` y nuevo `pips`). Desde 11-10 lo corre solo `editar.py … --solo cierre` si hay `pips[]`/`pip` (ROJO no declarable; salida = mover el sub con `mv_zonas`).

### hook_mas_cuerpo: medición de la costura · silencio pedido tras el hook (18-10, H39)
- «fin voz» y el aire salen de RMS 10 ms > −40 dB (antes silencedetect: con ffmpeg 8.1 daba fin = largo del hook y «costura 0,000 s»). Si el cuerpo trae < 0,0925 s de aire, el hook pone su cola real hasta 0,185 s.
- Hook con silencio pedido por el docx tras la frase: `"aire_final_hook": 1.0` en `_edicion.json[adN]` (el `final_sinmusica.mp4` tiene que DURAR eso: si `-shortest` lo cortó, video del entregado + `apad`). Imprime `aire_final_hook X s … (EXCEPCIÓN DECLARADA)`.
- `!! MICRO-PLANO en la costura` con la luz de la costura: los destellos cuentan como cortes → verificar con `leer_frames.py` sobre una tira de cuadros (hook_fin −0,15 … +0,5 s); mismo plano = falso.
  Tira: `ffmpeg -ss <hook_fin−0,15> -i X -t 0.667 -vf "fps=30,scale=162:288,tile=10x2" -frames:v 1 tira.png`, una por completo, todas en UNA carpeta → `"C:/Program Files/Python312/python.exe" -u scripts/verificar/leer_frames.py <carpeta> --local --pregunta "…¿plano distinto de 1-8 cuadros o sólo el destello?…"` DIRECTO (~12 s/tira; la API Flash/gemma-26b se colgó 16-10 y 18-10). H35 v3 18-10: 8/8 falso; el mismo cuerpo con ad2 da OK = el cuerpo no abre con un micro-plano.

### hook_mas_cuerpo: presencia del pip en la cola · plan_broll avisos (11-10)
`hook_mas_cuerpo.py` con hook en pip croma imprime `presencia del pip #N en la cola: alfa media hook → cola · OK|!! PIP AUSENTE`. Verificación visual: `leer_frames.py --local` (Python312) sobre hook_fin+0,03/0,1/0,17 con «¿hay un hombre en primer plano?» (no «describí el fondo»). `plan_broll.py`: los avisos «ESTIRADO/pegado» sólo valen si NO hay `!! NADA SE ESCRIBIÓ` ni `!! split.json NO quedó…`; sin `--aplicar` no escribe nada.

### final_sinmusica.mp4 AUTOMÁTICO (11-10)
Ya no se hace a mano: `editar.py <T> <p> --solo cierre` corre `scripts/componer/final_sinmusica.py` (sólo si hay `edit/spine_fv4.wav`; remux, idempotente; `--seco`/`--forzar`). Manual: `python scripts/componer/final_sinmusica.py FOUNDER/FOUNDER-H22 adN`.

### Render SIN MÚSICA de un hook (10-10, H21 ad6) — receta manual, reemplazada por lo de arriba
`ffmpeg -y -i "FINAL CLAUDE/<T>-adN.mp4" -i adN/edit/spine_fv4.wav -map 0:v -map 1:a -c:v copy -af "volume=4.6dB,alimiter=limit=0.95" -c:a aac -b:a 192k -ar 48000 -shortest adN/edit/final_sinmusica.mp4` (voz FV4 sola ≈−13,5 LUFS; sin SFX de apertura). Después del cierre.

### Hook + CUERPO+CTA de Gonza, una sola música (10-10, H21 «completos»)
`PYTHONUTF8=1 python scripts/componer/hook_mas_cuerpo.py FOUNDER/FOUNDER-H21 ad1 ad2 … --cuerpo "Downloads/FOUNDER/CUERPO+CTANOCHE-SUBTITULOS/CUERPO+CTANOCHE-SUBTITULOS-1(4).mp4"` (sin adN = todos los que tengan `edit/final_sinmusica.mp4`; ese se genera con la receta de arriba). Costura 0,185 s, voz −14 / música −32 LUFS de punta a punta, whoosh de apertura re-puesto; salida `FINAL CLAUDE/<proy>-adN-completo.mp4`. Antes: medir que el cuerpo no trae música (`aislar_voz.py --motor voz --resto`, LUFS del resto). H22: mismo comando.

### hook_mas_cuerpo: completo de una corrección -V2 · `--hook <mp4>` (01-11, H67-R3 ad5/ad6)
`python scripts/componer/hook_mas_cuerpo.py <T> adN --cuerpo <mp4> --musica "monton/<pista>.WAV" --out-dir "FINAL CLAUDE/<T>" --hook "FINAL CLAUDE/<T>-adN-V2.mp4" [--sufijo V2]` (igual con `hook_mas_cuerpo_sufijo.py` si el cuerpo trae endcard de sufijo, p. ej. H67-SI).
- El hook = el video de ESE mp4 + `adN/edit/spine_fv4.wav` (remux temporal; `edit/final_sinmusica.mp4` NO se toca). FRENA si la voz del mp4 no correlaciona ≥ 0,6 con `spine_fv4` (el edit/ es de otro render → re-renderizar esa pieza).
- Salida `<T>-adN-<SUF>-completo.mp4`; SUF = `--sufijo` o lo que sigue a `-adN-` en el nombre del hook. FRENA si ya existe, si el hook no trae sufijo (es la V1) o si se piden 2+ adN. `_musica.json` SUMA `adN-<SUF>` (la fila `adN` queda).
- SFX propios (tinnitus/ambiente de `_sonido_broll.json`): del mp4 dado; si su [tamaño, mtime] no es la «salida» del informe, vale igual si su audio = `_sonido_broll_base` + los SFX (residuo < 0,1); si no, `!! … SIN esos sonidos`.
- Cuerpo y música: los del completo V1 → `FINAL CLAUDE/<T>/_musica.json` (o el `_PLAN-EDICION.md` / `_INFORME-completos.json`).

### EDITOR DE RETOQUES (Artifact por tanda, 11-10) — Leandro retoca él mismo b-roll, textos, colores, zooms y tramos
Plan: `~/.claude/plans/no-se-si-un-goofy-goblet.md` · progreso: `analisis/EDITOR-RETOQUES-PROGRESO.md`.
0. (V6, 11-10) **Texto en pantalla = preset O cartel** (el cartel es un estilo): en `cambios.presets[]` un elemento con clave `cartel:"<variante>"` es un cartel → `_edicion.json` (`cartel`/`cartel_opts`, varios = lista `[{texto,opts}]`); sin ella es un preset → `job.presets` (+`palabras_color`). Flags nuevos: `texto_pantalla.py --palabras-estilo '[{"i":2,"color":"#E09C24","escala":1.4,"font":"Anton-Regular.ttf"}]'` (JSON SIN espacios). `cortes_video` (Ctrl+X en VIDEO) no tiene efecto: el aplicador avisa.
1. Banco (una vez; se reusa): `python scripts/artifact/banco_medios.py` → `BANCO/_EDITOR_MEDIOS/` (rollos 1,5 s/clip + hojas de miniaturas; clips nuevos = grupo nuevo). `--solo-sprites` rehace las hojas.
2. Exportar: `python scripts/artifact/exportar_editor.py <T> [adN…]` → `Downloads/<T>/_editor/` (proxies limpio/broll/entregado, `<p>.json`, sugeridos rerank Gemma local + léxico; `--rapido` sólo léxico, `--sin-proxies`, `--forzar`). ~25 s + ~6 s por tramo nuevo (caché). **Página = PLANTILLA** `scripts/artifact/plantilla_editor/index.html` (se copia si falta `_editor/index.html`; si difiere NO se pisa: `--actualizar-pagina` la reemplaza con respaldo `index.html.bak-<stamp>`). Mejoras hechas sobre la página de una tanda → `exportar_editor.py --guardar-plantilla <T>`. ⏭ Al terminar V11: `--guardar-plantilla R74`.
3. Publicar: ⚠ el Artifact sólo acepta archivos bajo el proyecto o el scratchpad → copiar `_editor/` (sin `_cache_*`) al scratchpad y publicar desde ahí: `file_path=<copia>/index.html`, `root=<copia>`, `files` = todo, `capabilities {db:{}, user:{}}`. R74: https://claude.ai/artifact/HXy1Zz6bfK3LLetKNteP17. La página guarda en db `cambios/<pieza>` (version 1, `estado: listo`).
4. Aplicar («aplicá R74 ad2»): `ArtifactData get cambios/ad2` → guardar el cuerpo en `_editor/cambios_ad2.json` → `python scripts/artifact/aplicar_editor.py <T> ad2 _editor/cambios_ad2.json` (`--seco` = diff + comandos). Elige la ruta: b-roll → `editar.py --desde build` (con zooms: hasta qa_build + `zoom_tramos --aplicar` + `--desde subs`) · zoom → zoom + subs · texto/color/cartel → `--desde subs` · sólo tramos → nada. Respaldo en `edit/_backup-editor/<stamp>/`. Después `estado_reno.py <T>`.
Tramos de sentido solos: `python scripts/comun/tramos_sentido.py <T> adN` (| silencio · ~ plena voz · ¶ oración). Color por palabra en el job: `"colores": [{"s": <inicio en timeline>, "color": "amarillo|dorado"}]` (subs.py).
V5 (11-10): página en UNA pantalla (divisor arrastrable) + edición directa en el monitor. `cambios`: `subs_pos[].escala` (bloque) · preset `dx`/`dy`/`escala` (`presets_texto` spec `escala` 0,5-2) · cartel `x`/`y`/`fs` (`texto_pantalla.py --x-manual/--y-manual/--fs`) · insert `caja` (split.json; split e inserts horneados NO se mueven). Probar la página: servidor con Range (`scratchpad/v5/server.mjs`) + Chrome headless por CDP (`drive.mjs`, `?debug` expone `window.__ret`). Copia previa: `_backup-motor/2026-10-11-editor-retoques-v5/`.
V7 ENCUADRE (11-10): `cambios.encuadres:[{t0,t1,escala,x,y}]` (escala 0,5-2; x,y = centro del video en px 1080×1920, default 540/960; <1 = borde negro) → `edit/encuadres.json` (tiempos de video = página − offset) → `zoom_tramos.py <edit> <zooms.json> --aplicar` lo aplica ANTES del zoom, sólo sobre a-roll (resta split/PIP/b-roll/cutaway) y deja `av_nosubs_prebroll_enc.mp4` (base de `bordes_broll`/`texto_vs_cara_final`) → `editar.py --desde subs`. Un `zooms.json` vacío `[]` basta. Zoom + encuadre = el zoom se multiplica sobre el encuadre (`aplicar_editor` avisa). Copia previa `_backup-motor/2026-10-11-editor-encuadre/`. Probar: copia `R74P` (job.root → R74P; `editar.py … --desde subs --sin-etapas --seguir` por el `micro_plano` heredado) y BORRARLA con `FINAL CLAUDE/R74P-ad2.mp4`.
V8b APERTURA (11-10): `cambios.apertura={tipo:agresiva|estandar, zoom 1,05-1,5, frames 2-12, leak_speed 1-5, sfx (Fast Whoosh 10|Whoosh Large|Ding .WAV), sfx_vol 0,2-1}` → flags de fx_pass dentro de `_edicion.json[<p>].fx` (`--apertura --zoom --zoom-frames --leak-speed --apertura-sfx --sfx-vol`; sólo los que difieren del default) → `editar.py --desde fx`. `scripts/artifact/apertura_editor.py` lee/escribe el `fx`. Página: chip «✦ apertura» en pistas ZOOM/VIDEO o clic en el bloque whoosh de SONIDOS. ⛔ Sin «sin apertura» ni vol 0 (el sonido de apertura jamás se quita). Agresiva ignora zoom/frames; luz sólo se nota con luces entre cortes. ✅ Estándar + NVENC ANDA desde 11-10 (`fx_pass` cierra la cadena con `setsar=1`; si el encode igual cae, reintenta solo con libx264 y, si tampoco sale, rc≠0 sin dejar mp4 roto): ya no hace falta `EDICION_NO_NVENC=1` (el aplicador no lo pone). Copia previa `_backup-motor/2026-10-11-nvenc-apertura/`. `--apertura-sfx` va SIN espacios (`SONIDOS/apertura/`). Copia previa `_backup-motor/2026-10-11-editor-apertura/`.
V9a OCULTA EL SUBTÍTULO (11-10): por texto en pantalla `oculta_sub` (bool) en `cambios.presets[]`. PRESET: default `true` (reemplaza al sub, como siempre) → `false` escribe `job.presets[].oculta_sub:false` y `subs.py` saca esas palabras de `_PID` (el sub se dibuja debajo; deja de exigirse que el texto diga todas las palabras). CARTEL: default `false` → `true` escribe `job.ocultar_sub:[[t0,t1],…]` y `subs.py` recorta/parte los Dialogue de los chunks del sub en ese rango (título y presets no se tocan). Ruta `editar.py --desde subs`. Exportador: `presets[].oculta_sub` y `carteles[].oculta_sub` (cartel = intervalo ±0,06 s en `job.ocultar_sub`). Página: inspector del texto «Subtítulo mientras está el texto» (Sí/No, `filaOcultaSub`), la vista previa oculta el sub igual que el motor; cambiar el estilo preset↔cartel vuelve al default del tipo nuevo. Sin las claves master.ass md5 idéntico (437b42d2… R74-ad2). Copia previa `_backup-motor/2026-10-11-editor-oculta-sub/`. Límite: un evento recortado por el principio con tags `\t` relativos (REVELA) corre su animación.
V9c APERTURAS (11-10): entrada por elemento en `cambios` — sub (`sub_estilo.entrada` pieza / `sub_entradas[{t0,t1,entrada}]` frase): corte|fundido|sube|pop · preset: + «como el estilo» y revela · cartel: corte|fundido|sube · b-roll `entrada`: corte|luz (|asienta en insert); `{tipo,ms}`. Lo hace `scripts/artifact/entradas_editor.py` (usado por `aplicar_editor`/`exportar_editor`). Las LUCES se congelan como `--cuts` en el `fx` de `_edicion.json` (`cierre_pieza` los suma al `--luz` de cuadro_intruso). WHIP NO se ofrece en b-roll (bordes_broll rojo, no declarable). Un `--desde build` ajeno borra un whip viejo y el exportador lo ve como corte. Luz a < 2 s de otra = seca (aviso en la página). Pieza que gana un preset → `silueta_fuerza` 0.4.
V9d INSPECTOR (11-10): reorganizado SOLO en presentación (`R74/_editor/index.html`; copia previa `_backup-motor/2026-10-11-editor-inspector-ux/`; `cambios` idéntico). ⛔ REGLA DE LA PÁGINA «menos texto»: etiqueta de 1-3 palabras, cero párrafos permanentes, la explicación a un ⓘ de UNA línea (`campo(G, etiqueta, ctl, {info:[id,línea], motivo})`), avisos ≤ ~8 palabras + qué hacer, sin nombres de scripts/gates. Estructura: `cabecera` · `grid` (2 col con `@container`) · `plegable` (lo «de toda la pieza», cerrado) · `pie` sticky (↺ Restablecer · ⚠ N · 🗑 Quitar). Etiqueta y control son hermanos (`label` + control): los tests encuentran el control por la etiqueta. Prueba: driver `scratchpad/v9d/` (`drive.mjs medir` con `OUT`/`W`/`H`/`ACC=1`; compara alto, caracteres y el JSON de `S`). Detalle: `analisis/EDITOR-RETOQUES-PROGRESO.md` § V9d.
V19b SPLIT (11-10): `cambios.broll[].modo` split|insert|full → `edit/split.json`; en piezas con b-roll horneado (ad3, `job.inserts`) un split/insert pasa TODO el b-roll a split.json (`aplicar_editor.broll_hibrido`). `split_aroll` ahora con `-fps_mode passthrough` (anda con `EDICION_NO_NVENC=1`) y `mv_zonas` −1/60 s. Geometría y pruebas: `analisis/EDITOR-RETOQUES-PROGRESO.md` § V19b.
V10a SALIDA (11-10): espejo de V9c, en `cambios` junto a cada `entrada`: sub (`sub_estilo.salida` pieza / `sub_salidas[{t0,t1,salida}]` frase): corte|fundido|baja · texto preset y cartel (`salida`): corte|fundido|baja · b-roll `salida`: corte|luz (luz en su t1, al volver al a-roll; sin whip). `{tipo,ms}`. Motor: `subs.py` job `sub_salida`/`sub_salida_zonas` (`_sal_chunk`: `\fad(…,ms)` / `\move` 56 px; con entrada «sube» parte la frase en dos eventos) · `presets_texto.py` spec `salida` (`_SAL`, último tramo del renglón con `\t` de alfa, baja +30·K px) · `texto_pantalla.py --salida fundido|baja --salida-ms N` (fade out de alfa + y) · b-roll: luz = `--cuts` en el fx (`aplicar_editor`, con `hay_sal` también se descartan las luces que hoy caen en el fin de un b-roll). Sin la clave todo idéntico (master.ass md5 437b42d2…, preset md5 igual, comando del cartel igual). Backup `_backup-motor/2026-10-11-editor-salidas/`. ✅ 11-10 `qa_contraste_render` ya NO mide cuadros dentro de un fundido/sube/pop/baja (entrada o salida): lee \fad/\move/\t del master.ass del recorte y corre el instante al estable más cercano de la misma frase; sin instante estable imprime «SALTEADO» (no lo oculta). Sin transiciones, resultado idéntico.
V10b (11-10): APERTURA = bloque de 0 a su duración real (agresiva 0,300 s = round(0,30·fps) cuadros; estándar frames/fps) en pistas ZOOM y VIDEO; whoosh de SONIDOS = delay de fx_pass + largo audible (Fast Whoosh 10: 0,05→0,304). Zoom visible: «+ Acercar/+ Alejar» en el tramo, «+» en la pista Zoom, bloques en rampa (↗ acerca / ↘ aleja). Probar: `window.__ret` (`?debug`) trae `pxs/edges/setPxs/X/aperturaDur/zoomEn0`. Copia previa: `_backup-motor/2026-10-11-editor-apertura-zoom/`.
V10c (11-10): íconos en TODOS los botones de `index.html`: `ICO` (SVG) + `ICO_REGLAS` (regex del texto → ícono; label null = se queda, "" = sólo ícono) + `iconizar()`; un botón nuevo con texto ya mapeado se decora solo, uno nuevo = agregar regla. Acciones delicadas (Quitar, Borrar, Restablecer, Volver al original, Listo para aplicar) conservan texto. Copia previa `_backup-motor/2026-10-11-editor-iconos/`.
V11a (11-10): LADOS: entrada/salida `derecha`|`izquierda` en sub (pieza/frase), texto preset y cartel (NO b-roll: debe tapar el cuadro exacto). Entra deslizándose 160 px desde ese lado + fundido / sale hacia ese lado (default 250 ms). Motor: `subs.py` (`_con_ent` \move lateral; `_sal_chunk` con dx; si la frase es corta cada mitad dura ≥120 ms y la 1.ª se solapa 1 cs para que `subs_vs_guion` la lea como UN cartel) · `presets_texto.py` (`anim.lado`, `_SAL` con dx, `SALIDAS`) · `texto_pantalla.py --entrada|--salida derecha|izquierda` (x animado en el overlay). Pop = 90 ms por defecto (`ENT_MS` de la página). Horizontal/Vertical van al FINAL de cada panel (sub, cartel, preset, encuadre). Copia previa `_backup-motor/2026-10-11-editor-v11-lados/`. Para probar una copia con `micro_plano` preexistente: `EDITAR_SIN_ETAPAS=1` + `--sin-etapas --seguir`.
V11b (11-10): SUBTÍTULO DE UN RENGLÓN, siempre: `subs.py` parte todo cartel que no entra al ancho útil (899 px de 1080) en carteles de un renglón que salen uno a la vez (cada uno desde su 1.ª palabra; sin clave nueva: si nada pasaba, master.ass idéntico). Gate NO declarable `python scripts/verificar/sub_un_renglon.py <proy> <adN>` (o `--ass X/master.ass`): libass WrapStyle 0 vs 2 por evento, rc 1 = algún sub en 2 renglones. Prueba rápida: `SUBS_SIN_QUEMAR=1 python subs.py job.json` con `"sub": 201` (150 %) y `--ass edit/master.ass`. Página: `tokensUnRenglon` (misma partición, canvas) + `white-space:nowrap`.
V20 MODO VO + página global (11-10): `python scripts/artifact/exportar_editor.py --global MAQUETA-1009/p1 [otro/pieza …] [archivo.mp4 = gris «sin datos de edición»] [--rapido] [--forzar] [--actualizar-pagina] [--salida DIR]` → `Downloads/_EDITOR/` (UNA página, id `PROY-PIEZA`, db `cambios/<id>`, `editor.json.global:true` + `piezas_tanda[{id,proyecto,titulo,editada,estado,dur,mini}]`, suma a lo que ya había; el menú agrupa por proyecto si hay >1). Pieza VO = `storyboard.json`+`titulos_marca.json`: 16 beats = b-roll `full` contiguos; insert y logo = bloques `capa:true` (`modo insert`+`caja`, se dibujan en `#br-ov`); cada LÍNEA de título = un cartel `estilo:"marca"`; sub = 1 palabra por chunk (`<vN>.mp4.palabras.json`, color/MAYÚSCULAS de `titulos_marca.json`); limpio = negro con el audio de `av_nosubs`. Contrato de claves (`origen`, `beat`, `in`, `origen.titulo/linea/insert/logo`): docstring de `scripts/artifact/vo_editor.py`. Sugeridos con Gemma ≈8 min (`--rapido` = léxico, 14 s). a-roll en `--global`: pendiente (sale gris). Copia previa `_backup-motor/2026-10-11-editor-modo-vo/` (+`-b/`).
V20b APLICADOR VO (11-10): `python scripts/artifact/aplicar_editor.py MAQUETA-1009 p1 <cambios.json> [--seco] [--sin-render] [--sin-entregar] [--sin-reexportar] [--exportado <T-p.json>]` (detecta VO por `cambios.vo` o `Downloads/_EDITOR/<T>-<p>.json` con `vo:true` y delega en `scripts/artifact/aplicar_vo.py`; a-roll sin cambios). Cambios → origen: beat clip/`in`/bordes → `storyboard.json` (`t` = voz original: se deshace la poda con `timeline.removed`) · insert/logo caja·tiempos·clip → `titulos_marca.json` `insert[k]`/`logo[k]` (claves nuevas `cx` y `t0`/`t1`) · línea de título texto/color hex/fuente/fs/x/y/tiempos/entrada → `titulos[k].lineas[r]` (`partes` con hex «#RRGGBB», `escala`, `dx`, `dy`, `ret`, `dir`; `titulos[k].t0/t1/t_ent/salida`) · color de una palabra del sub → `subs.colores_palabra` (TODAS sus apariciones) · altura/tamaño → `subs.base_y`/`size` · música → `music`/`music_lufs`. Lo que no vuelve se avisa «!! no soportado» (zoom, encuadre, sfx, luces, entradas de b-roll, fuentes ajenas, escala por palabra, sub por tramo, capas nuevas). Ruta: sólo marca → `titulos_marca.py` (.venv-voz) sobre `edit/av_nosubs.mp4`; beats/música → `editar.py --desde build --hasta qa_build` + marca; salida `edit/v<N+1>.mp4` (nunca pisa), `cierre` sobre `FINAL CLAUDE/<T>-<p>.mp4` (se repone si queda rojo o con `--sin-entregar`), entrega `MUESTRA-…-v<N>.mp4` + FINAL CLAUDE, respaldo en `edit/_backup-editor/<stamp>/`, re-exporta con `exportar_editor.py --global T/p --rapido`. Después hay que dejar la página en limpio (borrar/«Volver al original» el doc `cambios/<T>-<p>`). Probar en copia: reescribir `MAQUETA-1009/` → `MAQUETA-1009-PRUEBA-EDITOR/` en los .json de la copia y `--exportado Downloads/_EDITOR/MAQUETA-1009-p1.json`; borrar la copia. Medido (prueba 11-10): build 19 s + marca 24 s + cierre 95 s ≈ 2 min 18 s. Copia previa `_backup-motor/2026-10-11-editor-modo-vo-c/`.
V21 página (11-10): puntito del medio del borde de arriba/abajo de la caja elegida (sub, preset, cartel, título; crece con «+» al pasar el mouse) = renglón nuevo → `cambios.sub_renglones [{id,t0,t1,lado,texto,n}]` (a-roll: la frase; VO: la oración) · `presets[].renglones [{lado,texto,n}]` · cartel: un `\n` más (arriba remapea `pal[].k`) · título `marca`: cartel nuevo con `origen {nuevo,titulo,ref,lado}`; etiqueta del tipo de caja 1 s y se desvanece (vuelve al tocar/arrastrar) · Entrada/Salida «Sube» y «Baja» en todo · estilos de sub y de cartel = muestras «Aa» (nombre sólo en `title`; los presets animados siguen en lista `#texto-preset`). Sin tocar nada, `cambios` idéntico al de la copia previa. Prueba: `scratchpad/v21/prueba.mjs` + `drv.mjs` (56 chequeos × 2 piezas × claro/oscuro × 1440×900/1280×720). Copia previa `_backup-motor/2026-10-11-editor-v21/`.
V21 motor (11-10): `cambios` nuevos — a-roll: `sub_renglones[{id,t0,t1,lado:arriba|abajo,texto,n?}]` → job `sub_renglones[[t0,t1,lado,texto,n]]` → `subs.py` Dialogue Name `renglon_extra` (paso 1,18×fs; con caja 1,4×fs+2×CAJA_PAD); `presets[].renglones[{lado,texto,n?}]` → `presets_texto._renglones_extra` (paso 1,55×cap_px; Name `renglon_extra`); cartel con `\n` = renglón más. VO: cartel `origen:{nuevo:true,titulo,ref,lado}` (+x,y,fs) → línea nueva al final de `titulos[k].lineas`; `sub_renglones` → `titulos_marca.json` `subs.renglones`; entrada «baja» = `dir` arriba, «sube» = abajo; salida `lineas[r].dir_sal` (sube = arriba). Entrada «baja» y salida «sube» en sub/preset/cartel. Gates: `subs_vs_guion` y `qa_subs_chunk_pos` saltan `renglon_extra`, `sub_un_renglon` los mide aparte. Probado en copia (R74 ad2 + MAQUETA p1): cierre verde salvo `micro_plano` 3×0,008 s que ya traía R74-ad2. Un preset nuevo pide `silueta_fuerza` en el job. ⚠ `fx` ENTREGA a `FINAL CLAUDE/<T>-<p>.mp4` aun con `--sin-entregar` (borrarlo). `titulos_marca.py` NO es determinista: comparar `fc.txt`, no el mp4.
V19a (11-10): página del editor — menú de videos (`editor.json.piezas_tanda` + `<p>_mini.jpg`, los pone `exportar_editor.py`), ranges finos, caja de frase con +45 % de padding (`subs.py` `CAJA_PAD` = sub_bord×1,45; página `CAJA_K`), dividida en la vista previa = persona ARRIBA / b-roll ABAJO desde y=1056 con degradé 130 px (`.br.split`, `recorteProxy`). Copia previa `_backup-motor/2026-10-11-editor-v19/`.
V4 (11-10): job `"palabras_estilo": [{"s","color"?,"font"?,"escala"?}]` (font = carpeta de `fonts/` + peso opcional: «Anton», «Montserrat SemiBold»; escala 0,3-3) · `"sub_x"` (centro X, 540) · `mv_zonas` `[t0,t1,mv,x]`. En cambios.json: `sub_estilo {estilo,fs,x}` → job `estilo`/`sub`/`sub_x` (si cambia el estilo y fs es null se QUITAN `sub` y `font` del job; lo viejo queda en `_sub_estilo_base`), `subs_pos[].x`, `palabras [{i,color,font,escala}]`. Todo → `editar.py --desde subs`. Un job con presets fuerza el estilo `presets` (subs.py), así que el `estilo` pedido no se ve en esa pieza. Prueba: `SUBS_SIN_QUEMAR=1 python subs.py <edit>/job.json` deja sólo master.ass.
V19e (11-10): PÁGINA con luz en ms (b-roll Entrada/Salida «Luz» + barras en la pista Video para luces de corte; preview = `leak-a/b.mp4` screen), «+ Sonido» (banco de 11, al cabezal; arrastrar/volumen/quitar) y «Cambiar música» (47 temas + volumen). `cambios`: `sfx` (lista completa, sólo si se toca), `musica {archivo, vol_db}`, `luces_ms`, `entrada/salida {tipo:"luz",ms}` (contratos V19c/V19d). Prueba: `scratchpad/esc_v19e.mjs` + `esc_v19e2.mjs` con `drive.mjs` (server con mime mp3) y `aplicar_editor.py R74 ad2 <cambios.json> --seco`. Detalle: `analisis/EDITOR-RETOQUES-PROGRESO.md` § V19e.
V19d (11-10): DURACIÓN POR LUZ — `fx_pass.py --luz-ms T=MS …` (150-900 ms; sin él 417 ms la A / 353 la B) · `cambios`: b-roll `entrada`/`salida` `{"tipo":"luz","ms":N}` o `luces_ms:[{"t","ms"}]` (0 = la de siempre) → `fx` de `_edicion.json` → `editar.py --desde fx` · `exportar_editor` trae `luces_ms[]`, `leak{}` y `_editor/leak-a|b.mp4` (screen). Medir una luz en un mp4: curva de |con − sin luz| por cuadro (detalle y script de prueba: `analisis/EDITOR-RETOQUES-PROGRESO.md` § V19d). Copia previa `_backup-motor/2026-10-11-editor-v19/`.

### captura_resaltada.py · sticker_pregunta_ig.py  (12-10, FOUNDER H25/H26)
- `python scripts/componer/captura_resaltada.py --png <captura.png> --dur S --out fondo.mp4 --resaltar "x,y,w,h@t0-t1" [--resaltar …] [--caja-json f.json] [--margen-arriba 140] [--y-off N] [--alfa 0.8] [--zoom 0.06] [--geom-json g.json]` → fondo 1080x1920 30 fps sin audio: captura SIN deformar a todo el ancho, centrada (+margen/2 abajo para el titular), resto con el color de borde de la captura; marcador #FFE14D en MULTIPLY (el texto queda encima), barrido izq→der 0,35 s. Cajas en px de la PNG ORIGINAL (la tabla de `_DECISIONES.md` H25 trae «caja en 1080 dentro de la captura» → multiplicar por ancho_png/1080). Imprime escala, offset y cada caja en 1080x1920 (para `mv_zonas`/pip/sub). CPU (libx264); 4 s ≈ 2 s.
- `python scripts/componer/sticker_pregunta_ig.py --texto "…" --ancho 900 --out sticker.png [--cabecera Preguntas] [--fs N]` → PNG RGBA (ancho+80): caja blanca redondeada, sombra, franja degradé violeta→rosa→naranja con rótulo, pregunta en negro Montserrat Bold (wrap; la caja crece en alto). Overlay: `overlay=x:y:enable='between(t,a,b)'`. Verificar con `leer_frames.py --local` sobre la PNG pegada a un fondo gris (la transparencia se lee mal).

### calendario_placa.py  (28-10, HERRAMIENTA H69 cuerpo ad1; fuera del índice generado hasta que `TOOLING.md` lo nombre)
- `python scripts/componer/calendario_placa.py --todas --out-dir <proy>/adN/broll --nombre <id> [--etapas 7,14,30,90] [--cuadros DIR] [--registrar <PROY> adN]` → `<id>-e1..eN.mov` (ProRes 4444 con alfa, bt709, 2 s, 30 fps: placa blanca + grilla 10×9 crema; los días de la etapa se pintan DORADO #C8941E en ≤ 0,8 s con las anteriores ya doradas; número #1A1A1A, WCAG 6,4 sobre dorado) + `<id>-eN-split.mp4` (1080×1920 sin alfa, placa en y 500-1260 = plano de ARRIBA de `split_aroll`, `orden: clip_arriba`, sin `franja_y`) + sidecar `.json` por clip (WCAG medido, dorados contados, cómo pegar). Un clip: `--out X.mov|X.mp4 --etapa N` o `--rango A-B`. Tamaño: `--ancho` (placa, default 600) · `--cols` (15 = 6 filas, apaisado) · `--sin-cabecera`. Nunca pisa (`--forzar`). Sale 1 si un control falla. ~3 s por clip, CPU.
- Pegar: `overlay_alfa.py <x>.mov --video … --t0 … --hasta … --x <x_centrado> --y <borde buscado − arriba_visible>` (los dos números en el sidecar, clave `pegar`). Contar dorados = sidecar (`dorados_*`), NO Gemma (IMPREVISTOS 28-10).

## Motor R74 (12-10, `_backup-motor/2026-10-12-motor-r74/`)
- `python scripts/componer/recortar_cabeza.py <T> <p> "<clip>" --ss S [--cola S] [--dry]` → `<clip>-rc.mp4` + respaldo `<T>/_backup-<p>-crudos/` + original a `<p>/_orig/` + job apuntado + transcript borrado; luego `editar.py <T> <p> --solo transcribir` y `--desde build`. Nunca pisa.
- `python editar.py <T> <p> --guardar-mv` copia las `mv_zonas` del job a `_edicion.json[<p>].mv_zonas`; `editar.py` las re-aplica tras cada build y en subs. `"bloques_omitidos": [5]` en la entrada de la pieza = bloque que no lleva (lo respeta `qa_orden_bloques`); `_cierre_orden`/`_cierre_clips` aceptados saltean ese paso en `qa_build`/`qa_clips`.
- `estado_reno.py`: fases nuevas `FINAL EN ROJO` y `SIN CIERRE` (cierre ausente/anterior al mp4); «entregada» sólo con cierre verde o aceptado y posterior.
- `cierre_pieza.buscar_declarado`: los gates NO declarables (`NO_DECLARABLES`) nunca se aceptan; los demás exigen su NOMBRE junto al «aceptado». `sub_vs_cabeza_pip.py` corre en streaming; `quien_frena.py` muestra el padre de cada pid.

## Imprevistos del 19-10 al sistema local (`_backup-motor/2026-10-19-imprevistos-locales/`)
- `python scripts/componer/insert_oido.py <T> <adN> --video <base.mp4> --out <salida.mp4> [--json J] [--seco]` — el INSERT DEL OÍDO en 1 comando desde `adN/edit/_insert_oido.json` (imagen · desde · hasta · ancho_pct 38 · y 1480 · borde false): recorte cuadrado → zoompan 1,00→1,08 (820 px, 30 fps; guarda `edit/_insert_oido.mp4`) → `insert_recuadro` sin borde → mismos cuadros que la base. `--out` ≠ `--video`.
- `hook_mas_cuerpo.py` re-pega solo ese insert sobre el completo si existe el json (`--sin-insert` lo apaga). `insert_recuadro.py` ya NO alarga la salida (`--alargar` = lo viejo).
- Gate `ocultar_sub_huerfano.py <T> <adN>` (cierre, etapa texto): cada intervalo de `job.ocultar_sub` necesita cartel/rótulo/preset/card/insert; salida: quitarlo del job o `_edicion.json[adN].ocultar_sub_ok = [[t0,t1]]`.
- `coherencia.py`: reintenta si no hay RAM para Whisper; equivalencias de lo que Whisper oye mal (zumbido→video, tenés→tienes…) en `scripts/verificar/coherencia_equivalencias.json` (se edita a mano).
- `texto_vs_cara_final.py --visto` reemplaza un visto VENCIDO solapado; `cierre_pieza` corta un control colgado a los 1500 s (`CIERRE_TIMEOUT_S`) → ROJO «COLGADO»; `cola_actualizar.py H40|FOUNDER-…` ya encuentra la cola en `Downloads/FOUNDER/`; `micro_plano.py` sin pieza imprime el uso.
- Verificar que un insert está pegado: diferencia MEDIA de píxeles por cuadro en la zona del recuadro (no `dif_tramo`, que mide la zona de bordes_broll).
- Tras `editar.py --desde build/fx` el espejo suelto `FINAL CLAUDE/<T>-adN.mp4` (sin música ni insert) se repinta: respaldarlo antes; el tono se rehace con `sonido_broll.py <pieza> "<espejo>.mp4" --tinnitus-db 12 --sin-ambiente`; el insert con `insert_oido.py`.

## Corridas repetidas / comparador golden (24-10, rama `rf-corridas`)
- **`scripts/verificar/golden_comparar.py A.mp4 B.mp4 [--ass-a X.ass --ass-b Y.ass] [--nivel T0|T1|T2] [--json]`** (Python312, CPU): ¿misma calidad? T0 = cuadros H.264 (hash por AU) y PCM idénticos · T1 = mismos cortes ±1 cuadro y `master.ass` igual · T2 = SSIM por tramo y diferencia de audio en dB (peor tramo informado). rc 0 pasa el nivel pedido (default T2) · 1 no · 2 error. Umbrales = DATOS en `scripts/comun/decisiones/golden.json` (fuente y fecha; calibrados 24-10: SSIM 0,98, corte 20). **`--reencodar-a [CRF]`** (Leandro 24-10): cuando B pasó UNA codificación más que A (el COMPLETO contra su entregable), A se re-codifica una vez con `venc(CRF)` del motor y se compara eso: no se afloja el umbral. Tests: `test_golden_comparar.py`, `test_golden_reencodar.py`.
- **X12** `cortes_al_compas.py`: sin `music` = «NO APLICA» rc 0; su «rojo» (fuera de beat / jugada de más) sale con **rc 3 = AVISO** y `editar.correr_gate` lo trata como 0 (decisión 27-09); rc 1 (crash) y cualquier otro gate en rojo siguen tumbando `qa_final`. `diagnostico_rojo` ya no culpa a esos logs. Test: `test_x12_qa_final.py`.
- **X1** `voz_fv4_en_base.py`: la rama sin música lleva `-t <largo del spine>` si `decisiones/fv4_audio.json` → `recortar_audio_al_spine_sin_musica: true` (env `FV4_AUDIO_AL_SPINE=0|1` la pisa). CAMBIA la salida (quita 33-67 ms de silencio final); también controla `a:0` vs `v:0` ≤ ½ cuadro. Test: `test_x1_fv4_largo.py`.
- **X10** el entregable de un gate sale de UN solo lugar: `scripts/verificar/_ruta.entregable_proy(tanda, adN)` → `editar.entregable` (sabe de `entrega` y del PROVISORIO de réplica). `costura_degrade.py` con split y sin entregable = rc 1 «NO VERIFICADO». Test: `test_x10_entregable.py`.
- **X7** `gpu_lock.py`: espera del turno de Whisper 540 s (`decisiones/gpu_lock.json`, env `WHISPER_ESPERA_TURNO`) y, pasado, **rc 75** + «turno ocupado: reintentar» (no es un fallo del video: re-correr el MISMO comando). ⛔ **Pasos largos (build, subs, fx, cierre, transcribir, `editar.py … --desde X`) → Bash con `run_in_background: true`** y esperar el aviso de fin: el tope de 600 s del Bash MATA el comando (H61-V1: 3 comandos a los 601-603 s). Test: `test_x7_gpu_lock.py`.
- **X2** `subs.py` (skill, EN EL VIVO desde 24-10 18:1x): el último sub después del fin de `mv_zonas` hereda la última altura y AVISA; un hueco entre zonas sigue en rojo. Test: `EDICION_AROLL=$HOME/.claude/skills/edicion-aroll PYTHONIOENCODING=utf-8 … test_x2_subs_mvzonas.py`.
- **Sombra con el código de una RAMA:** `python scripts/analisis/sombra_tanda.py --corrida <X> --piezas adK [--completos] --repo <worktree>` (sin `--repo` = VIVO = control). Guarda `av_nosubs.mp4` por pieza en `golden/<X>/<adK>/`. El worktree necesita `guiones/<tanda>` copiado (no versionado).
- **Codificador del entregable (E, 24-10):** `"/c/Program Files/Python312/python.exe" scripts/analisis/bench_codificador.py <tanda> <adN> [--solo x264_actual,nvenc_actual,nvenc_capcut_p7,nvenc_capcut_p5,solo_filtros] [--sin-vmaf] [--salida DIR]` (máquina TRANQUILA; calidad contra `x264_actual`). `venc.py` (skill) reintenta NVENC 3 veces y avisa «⚠ NVENC no disponible → libx264». El codificador de un mp4: `pieza_info.py <T> <p> probe <f>`. Test: `test_venc_reintento.py`.
- ⚠ Tests desde el Bash con salida a archivo: `PYTHONIOENCODING=utf-8` (si no, `UnicodeEncodeError` por «≈»/«⚠» y el test da rc 1 sin estar roto).

## Pasos fuera de ruta → declarados (24-10, § G)
- Declarar (el editor, sin tocar el json a mano): `python scripts/componer/post_fx.py <T> <adN> --agregar insert_recuadro --imagen <ruta> --desde 0 --hasta 1.4 [--ancho-pct 38] [--y auto|N|arriba|abajo] [--fade 0] [--in S] [--con-borde]` · `--agregar insert_oido [--imagen … --desde … --hasta …]` (sin parámetros lee `edit/_insert_oido.json`) · `--agregar tinnitus --t0 2.36 --t1 3.2 [--db 18]` · `--agregar <paso> --set clave=valor`. Mismo paso+ventana REEMPLAZA. `--plan` (orden fijo, nada se ejecuta) · `--quitar N` · `--limpiar`. Se repiten en cada `editar.py <T> <adN> --hasta fx`.
- Correr suelto sobre un entregable ya hecho: `post_fx.py <T> <adN> --aplicar [--out <mp4>]` (idempotente: parte de `edit/_pre_post.mp4`). Pasos nuevos = una entrada en `scripts/comun/decisiones/post_fx.json` (modo cmd | json_pisado | inplace), sin tocar el código.
- `presencia_capas.py <T> <adN> [--video mp4] [--base mp4] [--solo a|b|c] [-v]`: (a) post_fx en el mp4 (diferencial contra la base), (b) `zooms.json` aplicado en `av_nosubs.mp4`, (c) `final_sinmusica.mp4` al día. Rojo = no se entrega. Sin `post_fx`/`_pre_post.mp4` (piezas viejas) = «no aplica».
- `mv_cara.py` guarda solo `mv_zonas` en `_edicion.json` (no con `--sin-escribir` ni FRENAR). `ocultar_sub` de un cartel = `[desde − 0,07, hasta + 0,05]` (margen en `decisiones/post_fx.json`).

## Decisiones como DATOS + choques de Leandro 24-10
- `scripts/comun/decisiones/<tema>.json` + loader `scripts/comun/decisiones.py` (`leer(tema)` · `valor(tema, clave…)` · `pisar`): aperturas, exenciones_reuso (pitido/, sublingual/), cartel_ancho (75 % / 94 % con 1 renglón), sub_chico (capas densas ≥2), aroll_escala, proteccion_sistema, liberar_disco, post_fx, variedad, golden, gpu_lock, fv4_audio. Lo cambia sólo el coordinador con OK de Leandro. Tipo nuevo = una entrada.
- §26 apertura por pieza: `_edicion.json[adN].apertura = zoom_in_borroso|zoom_out|corte_seco|whip|sin` (+ `arranque_formato = split|texto_detras|inserts|broll_full` fuerza «sin»); sin clave = como hoy. whip y `--sin-whoosh` ya están en el `fx_pass.py` de la skill viva (24-10 18:1x). Test `scripts/verificar/test_apertura_fx.py`.
- §35-C: `_edicion.json[adN].aroll_ventana = [{t0,t1,formato:"ventana"|"pip",motivo}]` → `aroll_escala` acepta escala uniforme del a-roll entero en ese tramo; titular_bajo sigue rojo. Test `test_aroll_escala.py`.
- §15b: `_edicion.json[adN].sub_chico_capa_densa = {capas:[cartel|card|placa|inserts ≥2], motivo}` → permite sub CHICO en palabra por encuadre (auditar_reglas_tanda). Test `test_sub_chico_capa_densa.py`. §15c: `cartel_caracteres` 1 renglón hasta 94 %. Test `test_cartel_ancho.py`.
- §28 hook `.claude/hooks/proteger_sistema.py` (PreToolUse Edit|Write|MultiEdit|NotebookEdit|Bash|PowerShell), REGISTRADO en `.claude/settings.json` el 24-10 18:2x y probado con un agente `[TAREA: EDICION]`: el Edit a un gate existente sale BLOQUEADO; un archivo nuevo pasa. Escape: `PERMISO-SCRIPT: <archivo>` en el brief. Autoría: `python scripts/sistema/autoria_sistema.py [--desde "AAAA-MM-DD HH:MM"]` (también al `--cerrar`). Test `test_proteger_sistema.py`.
- §32: `python scripts/sistema/liberar_disco.py --aplicar tandas --seco [--tanda H50|--todas]` (ensayo) · `… --aplicar tandas --tanda H50 --ok-leandro` (borra medios de UNA tanda; frena si cambia la huella de broll_reuso_founder). Test `test_liberar_tandas.py`.

## Zoom de apertura copiado EXACTO de una referencia (24-10, HERRAMIENTA zoom)
- Medir: `python scripts/analisis/medir_zoom_apertura.py "<video>" --segundos 4 --json <out>.json` (resumen en pantalla; `--serie` = S por cuadro). Sin zoom → «zoom: NO». Mirar `escala persona` (si difiere de S, la persona se mueve: no es zoom de edición) y `punto fijo … -> sobre la cabeza / cerca / al costado`.
- Volcar a datos: `python scripts/analisis/zoom_a_aperturas.py <out>.json --nombre zoom_in_vXX --cuadros <c0> <c1> --queda|--vuelve [--out] [--whoosh] [--evento N]` (c0 = cuadro anterior al salto, c1 = fin del tramo; `--out` si arranca cerrado y asienta). Escribe `zoom_kf[<nombre>]` + `tipos[<nombre>]` en `scripts/comun/decisiones/aperturas.json`; se usa con `apertura: "<nombre>"` en `_edicion.json` (flags `--apertura zoom_kf --zoom-kf <nombre>`; requiere la copia de fx_pass, NO la skill viva hasta que Leandro apruebe).
- Muestra: copiar `…/scratchpad/muestras/hacer_muestras.py` al estilo de `editar.cmds_pieza("fx", …, dry=True)`, quitar `--apertura X`, sumar los flags del tipo y correr `_skill_copia/edicion-aroll/scripts/fx_pass.py`; medir el resultado con la misma herramienta y comparar (S máx ±0,01, cuadros ±1, punto fijo sobre la cabeza).
- ⛔ ffmpeg: tras `scale eval=frame` NUNCA `crop … x='(in_w-1080)/2'` (in_w queda en el valor de la configuración → ancla en la ESQUINA SUPERIOR IZQUIERDA), y el `n` de scale va 1 cuadro adelantado al de crop (en scale usar `max(n-1,0)`). Test `scripts/verificar/test_zoom_kf.py`.
- `texto_pantalla.py` + `--sombra nube` + `--entrada sube|baja|derecha|izquierda` (25-10): mueve el PNG ENTERO (letra+nube, sin recorte) 160 px, ease-out, `--entrada-ms` (default 250). `--entrada-opacidad` (opt-in, sólo orden explícita de Leandro; el estándar T4 es «sin fundido") suma alfa 0→1 en la entrada. Antes la nube descartaba la entrada en silencio («queda seco»): ahora anima o sale ROJO.
- ⭐ **NUBE y POP de la REFERENCIA (25-10, Leandro; análisis `Downloads/ANALISIS-SOMBREADO-NUBE-2026-10-25.md`; copia previa `_backup-motor/2026-10-25-nube-ref/`).** NUBE = 1 halo negro: máscara de la letra DILATADA (disco euclídeo 0,15·fs) → corrida +0,047·fs x / +0,046·fs y (abajo-derecha) → gauss σ 0,105·fs → ×0,74, + capa angosta (0,027 · σ 0,04 · ×0,45) con `1-(1-a)(1-b)`; lienzo 0,65·fs. Sustituye las 4 capas viejas de `texto_pantalla._nube` (`NUBE_REF`/`NUBE_DX`/`NUBE_DY`/`NUBE_MARGEN_FS`); `--sombra nube-suave` sigue = ×0,72. En el SUB (ASS, `subs.py`, `shadow_style: "nube"`; el estándar sigue siendo `silueta`): 2 capas negras bord 0,145 H · blur 0,105 H · alfa .72 y bord 0,030 H · blur 0,040 H · alfa .42, texto sin contorno, capas de sombra corridas con `\pos` (`SH_DX/SH_DY` = 0,047/0,046 H, `_shp()`), H = alto d..g de la letra en pantalla (`bbox("dg")·ratio_fuente·fs`). POP = la palabra ENTERA (letra + sombra, mismas tags) al 94 % un cuadro y al siguiente 100 %, centrada, sin fundido ni rebote, salida seca: sub ASS `\fscx94\fscy94\t(32,33,…100)` + `\move` que compensa el ancla `\an2` (aplica a TODO `sub_entrada: pop`; el `ms` ya no cuenta); cartel/eventual `texto_pantalla.py --estilo sombra --sombra nube --entrada pop` (2 cuadros a 30 fps). El `pop` de `--estilo renglon` (muestra H35) NO se tocó. Medir: `python scripts/analisis/medir_nube_ref.py [--json]` (texto_pantalla contra el mapa alfa de la ref, píxel a píxel con el glifo de la ref + perfil Poppins) · `python scripts/analisis/calibrar_nube_ass.py "dil,blur,alfa;dil,blur,alfa"` (ASS/libass, fracciones de H) · `python scripts/analisis/muestra_nube_ref.py` (→ `Downloads/MUESTRAS-RECURSOS/MUESTRA-NUBE-REF.mp4`). Resultados: `analisis/sombreado-nube-2026-10-25/medicion_nube_*.json`.

## Visuales con código H68 (28-10, HERRAMIENTA Opus MAX a7a6) — todo desde `C:\Users\user\Downloads\EdicionClaude`
- ⛔ Un visual con código lo hace un agente Opus directo (`herramienta-max`, `model: "opus"`), nunca dentro de un Workflow. Registro de lo pegado: `FOUNDER/<tanda>/_VISUALES-<H>.json` (estado `ok` = listo para pegar).
- **`linea_tiempo_placa.py`** (b-roll del cuerpo): `python scripts/componer/linea_tiempo_placa.py --out-dir <proy>/adN/broll --nombre <id> --dur <s> --cortes … --hitos … --etiquetas … --encuadres general cerrado:i travelling:i-j medio:i … --alto-l 47 [--tira x.jpg --cuadros dir] --forzar`. Tiempos relativos al inicio del tramo; sale un mp4 por plano y el k se pega en inicio + corte k-1. Plano > 2,24 s = error (`--tolerancia` hasta 2,6); etiquetas que no entran en una fila en el general = frena. Verificar con `medir_altura_letra --tinta clara` + `tamano_texto.py`. Re-render exacto de H68: `python scripts/componer/linea_tiempo_placa.py --out-dir "C:/Users/user/Downloads/FOUNDER/FOUNDER-CUERPO-H68-DD/ad1/broll" --nombre h68-cuerpo-linea-tiempo --cortes 1.0667 2.3 3.3 5.1667 5.9667 7.3333 --dur 9.1333 --hitos 0.556 3.376 5.316 --etiquetas "2 SEMANAS" "1 MES" "3 MESES" --encuadres general cerrado:1 travelling:1-2 medio:2 medio:3 general cerrado:3 --alto-l 47 --forzar`.
- **`rebobinar_overlay.py`**: `--out <proy>/adN/broll/<id>.mov --dur <largo del b-roll> --forzar [--sobre <b-roll> --sobre-vel 2 --tira --cuadros]` → 1080×1920 con alfa, largo = `--dur` + 0,30 s de cola; la banda y 900-1600 queda vacía (sub). Se pega DESPUÉS de fx: `overlay_alfa.py … --x 0 --y 0`; todo `--desde`/`--hasta fx` posterior lo borra → re-pegar.
- **`lamina_oido.py`** (`.venv-voz/Scripts/python.exe`): `--out … --variantes 360 320 --forzar` (1,8 s; lado 400 + variantes). Pegar: `overlay_alfa … --t0 <«zumbido»> --hasta <pausa> --x 40 --y <1400 − lado>`; si no entra, la de 360, después la de 320; se registra la que se pegó. ⛔ Nada de anatomía chica: a 320-400 px se lee como un insecto.
- **`dibujo_oido.py`** (`.venv-voz`): `--out … --forzar [--dur 2.2 --escala-pantalla 0.45 --tira --cuadros]` (`--escala-pantalla` = `--ancho-pct`/100). Pegar: `insert_recuadro.py <mov> --video <in> --out-video <out> --desde <a> --hasta <b> --ancho-pct 45 --pegado abajo` (respeta el alfa). `hasta − desde` ≤ 2,2 s o el clip se repite y el pop sale doble. El rojo sale apenas desaturado: no afinar el trazo.
- **`dibujo_campana.py`** (`.venv-voz`, H69 ad6): campana que se balancea con arcos rojos = el zumbido SIN oreja (hook de formato hermano de uno que ya llevó oreja). `--out <proy>/adN/broll/<id>.mov --forzar [--lado 400 --dur 2.2 --tira x.jpg --cuadros dir]` (~13 s). Pegar a TAMAÑO NATIVO: `overlay_alfa.py <mov> --video <in> --out-video <out> --t0 <«zumbido»> --hasta <pausa> --x <x> --y <y>` (lado = tamaño en pantalla; sin `--hasta` el overlay se va al terminar el .mov → `--dur` ≥ ventana). Lo visible está en `bbox_visible` del sidecar (con 400: x 24→375 · y 56→351). ⛔ Los arcos van a los DOS lados: el de adentro roza la barba en el lugar de H68 ad6 → `capa_vs_persona.py --margen 30`; si da rojo, bajarla, correrla al borde o `--lado 340`.
- **Color de los `.mov` ProRes**: si ffprobe dice color «unknown», etiquetar bt709 (`setparams` / `prores_metadata`) o el dorado/rojo se corre unos niveles sobre piezas bt709 (IMPREVISTOS 28-10). `flecha_dorada.py` y `contador_placa.py` todavía no etiquetan → pendiente HERRAMIENTA.
- **`scripts/verificar/audio_agregado.py`** (Sonnet editor F3, ⏳ sin auditar por Opus, NO está en el cierre): `python scripts/verificar/audio_agregado.py <TANDA> <pieza> [--umbral-tono 15] [--db-residuo -30]` → rc 1 si el entregable lleva audio que no es la voz ni lo declarado en `edit/_sonido_broll.json` (tono de tinnitus, pitido, audio de un b-roll). Base: `edit/_sonido_broll_base.mp4`; voz sola: `edit/spine.wav`. Sirve para confirmar «cuerpo SIN tono» antes de entregar un CUERPO FOUNDER.
- **`scripts/verificar/overlay_ventana.py`** (Sonnet editor H68-DD ad1 F4, ⏳ sin auditar por Opus, NO está en el cierre): `python scripts/verificar/overlay_ventana.py <video_CON_overlay> <video_SIN_overlay> --caja X,Y,W,H --t0 T0 --hasta T1 [--umbral 40] [--margen 0.5]` → rc 0 si el overlay de `overlay_alfa.py` (flecha, sello, card) está en TODOS los cuadros round(T0·fps)…round(T1·fps)−1 y en ninguno fuera. `--caja` = x,y de overlay_alfa + ancho/alto del lienzo (sello 668×530 en 206,1213; flecha 1080×1920 en 0,0 o su `region_con_nube` 264×382 en 408,1469). `<video_SIN>` = el que no lo tiene (con flecha + sello: pasá el que sólo tiene la flecha para medir el sello). ⛔ Pegar con `--t0/--hasta` UN POCO MENOS que k/fps (42,8666 / 44,5666), no redondeados hacia arriba (42,8667 corre el overlay un cuadro y lo deja en el 1.er cuadro del corte siguiente).

## CONTROL DE GASTO: candados · medidor en vivo · chat inactivo · corte alineado · relevo NON-STOP (28-10, HERRAMIENTA; copia previa `_backup-motor/2026-10-28-control-gasto/`)
- **Candados** (`.claude/hooks/candados.py`, PreToolUse `Agent|Workflow|SendMessage`): niega Workflow con `model: 'opus'`/`agentType: 'herramienta-max'` (adentro corre en Sonnet), SendMessage a un agente de WORKFLOW, workflows de revisión/refutación/verificación con NON-STOP prendido, y Agent/Workflow/SendMessage desde un chat RELEVADO. Probar un script: `python .claude/hooks/candados.py --probar <archivo.js>`. Rechazos: `~/.claude/control_contexto/candados.jsonl`. Apagar: `CANDADOS_OFF=1` o sacar la entrada de `settings.json`.
- **NON-STOP** (bandera): `python scripts/sistema/nonstop.py on [--horas 14] [--relevo off|probar|on]` (relevo `off` por defecto) · `off` · `estado`. Vive en `~/.claude/control_contexto/nonstop.json` (vence sola; lee también el viejo `analisis/_tiempos/nonstop.on`).
- **Medidor en vivo** (`scripts/comun/medidor_uso.py`; unidad EQ_MODELO; 1 % del plan ≈ 14 M ESTIMADO en `analisis/_costos/vara-procesos.json` → `plan_1pct_eq`): statusLine `.claude/hooks/medidor_status.py` (hoy · este chat · proceso contra su vara; 0 tokens) y 1 línea de aviso desde `control_contexto.py` sólo al cruzar un umbral (proceso a 2× su vara; día al 8 % y al 12 %). A mano: `python scripts/comun/medidor_uso.py [--sesion <sid>] [--json]`. Apagar: `MEDIDOR_OFF=1` o sacar `statusLine` de `settings.json`.
- **Vara por proceso:** `python scripts/analisis/vara_actualizar.py` (muestra) · `--escribir` · `--sumar-base H69` (renovada sana a la base). Lo de `_fijo` no se toca (25 min del hook).
- **Chat inactivo** (`.claude/hooks/chat_inactivo.py`, UserPromptSubmit): > 90 min sin actividad (último paso del modelo o de un subagente, NO el mtime) → checkpoint + pestaña nueva con el prompt precargado (`vscode://anthropic.claude-code/open?prompt=…`, `os.startfile`, sin consola) + bloquea. Escribir igual: empezar el mensaje con `#seguir`. Apagar: `CHAT_INACTIVO_OFF=1` (o `CHAT_INACTIVO_MIN=<min>`) o sacar la entrada.
- **Corte alineado con la compactación** (`control_contexto.py`): ventana = `autoCompactWindow` del modelo en los settings (si no, la global); aviso = ventana−65 k, corte = ventana−45 k (hoy 175/195 k). Ver: `python .claude/hooks/control_contexto.py --estado <sid>` (umbrales, agentes en curso, 2.º plano, punto seguro). Log de compactaciones: `~/.claude/control_contexto/compactaciones.jsonl`.
- **Relevo NON-STOP** (`scripts/sistema/relevo_chat.py`; APAGADO por defecto): con `nonstop.py on --relevo probar|on`, al corte y en PUNTO SEGURO (sin agentes vivos, workflows ni `editar.py`/render/`--aplicar` en 2.º plano) → checkpoint + «▶ continúa en sesión <id>, chat <N>» en la cola + `claude -p … --output-format json --session-id <uuid> -n "<H> · chat <N>"` sin ventana. Tope 6 por noche. `--probar <sid>` (qué lanzaría) · `--lanzar <sid>` (REAL: piloto con Leandro mirando) · `--log`. Log: `~/.claude/control_contexto/relevos.jsonl`.
- Tests: `python scripts/verificar/test_control_gasto.py` (todo en tmp; no lanza ni abre nada).

## Menú de TIPOS de cartel: flags opt-in de `texto_pantalla.py` (29-10, HERRAMIENTA muestras carteles; defaults intactos; copia previa `_backup-motor/2026-10-29-cartel-tipos/`)
- Muestras (texto «ESE PITIDO / TIENE NOMBRE», a-j arriba y abajo): `Downloads/MUESTRA-CARTELES-TIPOS-ARRIBA.png` · `-ABAJO.png` · `MUESTRA-CARTEL-DESTEMPO.mp4` · `MUESTRA-CARTELES-TIPOS.mp4`.
- **Colores de la PALETA** (los estilos con caja salen FUERA de paleta por default): `--caja-color` · `--letra-color` · `--acento-color` = `negro` (#1A1A1A) · `blanco` · `rojo` (#E53935) · `dorado` · `verde` o `#RRGGBB` (avisa si sale de la paleta; `--caja-color` en un estilo sin caja = error; `--acento-color` habilita las `*marcadas*` también en `blanca`/`roja`). Sidecar: `colores`.
  - (b) `"ESE *PITIDO*\nTIENE NOMBRE" --estilo negra --caja-color negro --acento-color rojo --rojas no` · (c) `--estilo blanca --caja-color blanco --letra-color negro --acento-color rojo --rojas no` · (d) `--estilo negra --caja-color negro --rojas no` · (e) `--estilo blanca --caja-color blanco --letra-color negro` · (f) `--estilo roja --caja-color rojo`. Rojo #E53935 sobre negro 4,1 / sobre blanco 4,2 / blanco sobre rojo 4,2 → SÓLO cartel GRANDE (mayúscula ≥ 50 px).
- ⛔ `--rojas no` vale ahora también en UNA fase. Con `*marca*` en un solo renglón, el OTRO renglón suma su roja automática (el 20 % se decide por renglón) → sumar `--rojas no` para que queden sólo las marcadas.
- **Apertura a destiempo con nube** (h): `--estilo sombra --sombra nube --aperturas sube,derecha --desfase-ms 400 --entrada-ms 300` (renglón i entra con Di a i × desfase; sube|baja|derecha|izquierda; después fijo). `--clave` también vale con nube. La nube se recalcula cuadro a cuadro (cuadro quieto = el PNG). Sidecar: `aperturas`.
- **Otra tipografía en un renglón o en la palabra clave** (i, j): base `--fuente fonts/Montserrat/static/Montserrat-ExtraBold.ttf` + `--fuente-renglon 2:InstrumentSerif-Italic.ttf[:ESCALA]` (1 = arriba; un texto de 1 renglón se parte con `texto_estandar.partir_renglones`) o `--fuente-palabra PITIDO:InstrumentSerif-Italic.ttf:1.1` (la palabra tiene que estar en el texto). El fs se busca con el render REAL (renglón más largo al 75 %, tope `--cap-max`), interlínea 0,22·fs como el cartel normal. `--palabras-estilo` explícito manda sobre lo que define. Sidecar: `fuentes_mixtas`.
- Otra letra entera (g): `--estilo sombra --sombra nube --fuente fonts/Fjalla_One/FjallaOne-Regular.ttf`.
- ⛔ `cartel_contraste` mide mal los carteles CON CAJA (caja vs fondo; la palabra roja se promedia con la blanca; IMPREVISTOS 29-10): hasta el arreglo, medir letra y acento contra la caja con WCAG sobre el cuadro.

## Medir referencias nuevas (videos + imágenes) FRAME POR FRAME, 0 tokens (29-10, HERRAMIENTA refs-carteles)
Cadena del 23-10 (`analisis/refs-edicion-2026-10-23/_scripts/`, `S=` esa carpeta) con `--refs` / `--base`; sin el flag, todo como el 23-10. Desde `C:\Users\user\Downloads\EdicionClaude`, `PY=.venv-voz/Scripts/python.exe`, `PYTHONUTF8=1`, lo largo con `run_in_background` (sin ventana). Ejemplo y tiempos: `analisis/refs-carteles-2026-10-29/_MEDICION.md` (7 videos ≈ 28 min).
1. `<OUT>/refs.json` = `[{"id":"v17","archivo":"<ruta ABSOLUTA>","lang":"es"}, …]`. Nombres con emojis/comillas → resolver la ruta con `glob.glob` en Python, nunca tipearla. `lang` es → Whisper detecta en 30 s y usa otro si p ≥ 0,7.
2. `nvidia-smi` antes (otro proceso > 2 GB → adelantar lo sin GPU; UNA tarea con GPU a la vez). `$PY $S/prep_refs.py <OUT> "" copy,cuts,frames --paso 1 --ocr-gpu --refs <OUT>/refs.json` (< 720 de ancho se copia ESCALADO a 720: K = 1,5 igual para todos; `index.json` guarda `escalado_de`).
3. `$PY $S/prep_refs.py <OUT> "" eventos --paso 1 --refs …` → `… "" whisper --refs …` → `… "" zoomfondo --paso 1 --refs …`.
4. `$PY $S/fuentes_refs.py <OUT> --refs …` · `$PY $S/aperturas.py <OUT> --refs …` (entrada/salida cuadro a cuadro: ocr · tinta · alfa · opac) · `$PY $S/build_timeline.py <OUT> --refs …` (con `--refs` = camino RAPIDO; sin él, un video con > 10 k renglones OCR se cuelga).
5. Tira: `$PY $S/tira.py v17 0.92 1.24 --base <OUT> --fps 0` (cada cuadro, ≤ 12, etiqueta «c23 0.92s») · capas: `$PY $S/capas_tramo.py v17 3.0 6.0 --base <OUT>`.
6. Imágenes: `$PY $S/medir_imagenes.py <OUT>/imagenes --base <OUT> --refs <OUT>/refs.json` → `MEDIDAS.md` (≤ 60 renglones) + `iN.json` + `recortes/`. Busca el texto en el OCR de los videos (si está, mide en el cuadro del lienzo); si no, px del recorte y relativas. Límites conocidos (sombra difusa sin detectar, letra chica sobre pastilla, cajas translúcidas): `_MEDICION.md` § Fallas.

## INSERTS DE VIDEO DETRÁS DE LA CABEZA (30-10, HERRAMIENTA; `componer/inserts_detras.py` + `verificar/detras_visible.py`; copia previa `_backup-motor/2026-10-30-inserts-detras/`)
Pedido de Leandro 30-10: 2 inserts de video A LA VEZ, uno a cada lado de la cabeza, sobre a-roll FULL; la persona (el mismo recorte RVM+SAM de `cards_detras`) va ENCIMA y pisa ~12 % del borde interno de cada recuadro: se percibe «detrás» sin tapar lo que muestra. EN SECO, mudos, sin borde ni sombra (19-10), radio 22; el SFX de entrada, si la ficha lo pide, va por `sfx_retoques.json agregar[]` con t = t0.
1. Sugerir: `python scripts/componer/inserts_detras.py <T>/<adN>/edit --sugerir --t0 A --t1 B --fuentes "<IZQ.mp4>" "<DER.mp4>" [--in 0 0] [--solape 0.12] [--aspecto 4:5] --escribir` → `edit/inserts_detras.json` (el anterior → `inserts_detras.prev.json`). Tramo de a-roll PURO (sin b-roll, split ni card); el recuadro queda sobre los hombros, fuera del sub (`master.ass`) y de los carteles del tramo. Sin lugar → ERROR con qué probar (`--solape 0.09`, `--aspecto 1:1`, otro tramo, un lado).
2. Componer: `python scripts/componer/inserts_detras.py <T>/<adN>/edit` (`--dry` = valida sin escribir). La 1.ª vez, si falta el recorte, corre `matte_matanyone.py` (~1,5 min por 6 s, GPU); después ~4 s. Copia previa `edit/av_nosubs_preinsdetras.mp4`: re-correr no apila.
3. `python editar.py <T> <adN> --desde subs`. Un rebuild lo re-aplica solo (`reaplicar_tras_build.py`: cards_detras → inserts_detras → `zoom_tramos --aplicar`).
- Gates del cierre (declarables): `detras_visible` (etapa av) ROJO si la persona tapa > 20 % de un recuadro 3 cuadros seguidos, si la mediana < 2 % (no se percibe detrás) o si el recuadro no está (un build lo pisó); `detras_vs_texto` (etapa texto) ROJO si sub/cartel/eventual cae dentro de un recuadro. Medido en la copia de H68-R2 ad4: mediana 7,2-7,5 %, máximo 9,8-12 %.
- Verificar con Gemma: a cuadro ENTERO no ve el solape; mandarle el recorte del BORDE interno (IMPREVISTOS 30-10).
- ⚠ Hasta el parche: `broll_reuso_founder.py` y `huecos_broll` no ven estos clips (FOUNDER → elegir con `broll_reuso_founder.py --libres`/`--donde`) y `zoom_tramos` puede hacer zoom sobre el tramo.

## SUB ENCIMA DEL CARTEL · TINNITUS ELEGIBLE · final_sinmusica (01-11, HERRAMIENTA pend0111; rama `pendientes-0111`)
- **Sub encima del cartel = DEFAULT (01-11 15:1x, Leandro: «primero cartel, luego subs»; rama `sub-encima-default`):** con cartel o rótulos, `editar.py` dibuja rótulos + cartel sobre `av_nosubs[_detras].mp4` y cierra el paso `cartel` con `scripts/componer/sub_encima_cartel.py` (quema `master.ass` encima, una vez; `final.mp4` sigue sólo con subs). Decide `sub_encima_cartel.decidir` (única fuente: editar.py, parche_ventana, `texto_vs_cara_final`) y el paso lo DICE en el log («orden de capas NUEVO…» / «orden viejo…: <motivo>»). Orden VIEJO sin la clave: `"sub_encima_cartel": false` · subtítulo de Remotion (robles; ugc-dinámico sin `"motor": "ass"`) · pieza ENTREGADA en el orden viejo (`edit/final_txt.mp4` SIN `edit/_sub_encima_marca.json`: toda corrección —`editar.py --desde subs|cartel`, `parche_ventana`— conserva su orden) · falta `av_nosubs`/`master.ass` · `final.mp4` con otro audio que la base (prefijo/pops a mano). `true` explícito pasa una entregada al nuevo (parche con `--aplicar` lo deja en la marca); `true` imposible (Remotion…) = ROJO. Íconos SOLOS (sin cartel/rótulos): nunca re-quema el sub. Costo: misma cantidad de generaciones; el paso `cartel` suma 1 pasada (H68 R3 ad3, 6,8 s: 2,6-3,5 → 4,0-4,2 s). Corregir después = `parche_ventana … --capas texto` (sección CORRECCIÓN POR VENTANA).
- **Tinnitus elegible:** `python scripts/componer/post_fx.py <T> <adN> --agregar tinnitus --sonido grillo|4000|<ruta> --desde-tramo-que-dice <PALABRA> [--ocurrencia N] [--tramo-min 1.0]` → `--aplicar`. Registro `scripts/comun/decisiones/sonidos_tinnitus.json` (`sonido_tinnitus.py`: grillo = loop con crossfade). Ventana: tramo de sub donde se dice; < 1,0 s → el anterior; t1 = fin del tramo de la última palabra de la oración (tope +0,25 s); mínimo 1,2 s. Sin `--sonido` = el 4000 de siempre. El editor de retoques (`exportar_editor.py`) lo nombra «Tinnitus grillo» y lo dibuja con su onda real.
- **FOUNDER `--hasta fx`:** el paso fx corre `final_sinmusica.py --out <entregable>` al final (hay `edit/spine_fv4.wav`); `hook_mas_cuerpo.py` regenera `final_sinmusica` si falta o está viejo (0,3 s) y frena sólo si sigue viejo.
- Tests: `scripts/verificar/test_sub_encima_cartel.py` (54) · `test_tinnitus_elegible.py` (25) · `test_parche_ventana_0111.py` (11). En un worktree: `test_hook_mas_cuerpo_costura` necesita `MUSIC/` (junction).

### broll_fx — ESPEJO, MOSAICO 2×2 y REUSO «como la ref» (07-11, HERRAMIENTA; `SK/edicion-aroll/broll_fx.py`)
(copia a mano de la nota que va junto a build.py en `_RECETAS.md`: el generado la pierde al regenerarse)
- ⭐ (07-11, HERRAMIENTA) `broll_fx` en job.json — ESPEJO, MOSAICO 2×2 y REUSO «como la ref» (réplicas: donde la ref reusa, espeja o arma un mosaico con un clip, la edición hace lo mismo). Opcional, `broll` sigue {ix: archivo}: `"broll_fx": {"9": {"reuso_ref": "S05 P26 = P7"}, "7": {"espejo": true, "reuso_ref": "S05 P51 = P8 espejado"}, "12": {"mosaico": ["3","7","3","7"], "espejo": [false,false,true,true], "reuso_ref": "S05 P125"}}`. `mosaico` = 4 ix TL, TR, BL, BR (cuadrantes W/2×H/2 pegados; `broll[ix del mosaico]` = el archivo del 1.er cuadrante); el espejo de un cuadrante sale SÓLO de esa lista. Valida al arrancar (exit 1: ix fuera de `broll`, clave desconocida, cuadrante null/inexistente, mosaico ≠ 4); espejo/mosaico dan cuadros EXACTOS o sys.exit. Sin `reuso_ref` el clip repetido se avisa (`!! mismo clip repetido en el video SIN reuso_ref`); con él imprime `reuso como la ref: …`. Las mismas claves van en el plano de `split.json` (split_aroll; `mosaico` = 4 clips, sólo modo full; `mosaico_in`) y en el beat del storyboard (build_av). Controles que aceptan `reuso_ref`: plan_broll REPETIDO, broll_reuso_founder REP, hook_mas_cuerpo B-ROLL REPETIDO. Helper: `SK/edicion-aroll/broll_fx.py` · test: `scripts/verificar/test_broll_fx.py` (`--solo-motor` · `--dir <carpeta>` deja los videos).

## CLIPS Y TROPIEZOS de una renovada → costo ÓPTIMO (11-11, HERRAMIENTA; `scripts/analisis/costo_clips_tropiezos.py`)
- uso: `python -P scripts/analisis/costo_clips_tropiezos.py H29 H70 H71 H72 H73` — tabla por renovada (clips necesarios/distintos/pegados, desperdicio, REAL · ÓPTIMO · tropiezos · variación, FLOW y EDICION real→óptimo, SISTEMA) + costo óptimo por unidad (con su n) + renovada tipo (7 piezas) + un informe por tanda con los tropiezos ordenados por costo y su tipo de dato.
- uso: `… H73 --detalle 10` — además: por pieza (necesarios/pegados/distintas, LISTO, DESCARGA, mp4, a-roll usado), agentes de Flow con su rol (base · encargo nuevo · relevo · causa · descargas · ajeno) y las 10 ventanas con más extra.
- uso: `… --guardar` → `analisis/_costos/<T>-clips-tropiezos.md` + `analisis/_costos/clips-tropiezos.json` (`_unidades`, `_renovada_tipo`). `costo_total_renovada.py <T> --guardar` (y por él `costo_edicion_tanda.py --cerrar`) pega la sección «Clips y tropiezos» al final de `<T>-costo-total.md`.
- flags: tandas… · --guardar · --detalle N · --desde-paso "2026-11-10 13:22" (default) · --workers V (máx. 3)
- Lectura: CERTERO = conteos · MEDIDO = tokens de pasos identificados por comando · DEDUCIDO = % semanal (1 % ≈ 14 M EQ, ESTIMADO) y la causa (palabra clave de la bitácora o herencia). Unidades y renovada tipo salen de TODAS las tandas con bitácora: no cambian según qué tandas se pidan. Tropiezo de UN paso (error/timeout de Chrome, error de script, SIN TURNO) = 2 × ese paso; Veo/aviso/error del agente = desde el paso que lo vio hasta el próximo PEGAR; reenvío = la ventana entera; lo que sobra queda en PROD (variación).
- Control que imprime: «máx. diferencia partes vs total» por agente (tiene que dar 0.000 %) y «PEGAR hallados / filas agente de la bitácora» por tanda.
- Límites: sólo desde la bitácora de Flow (antes = PRE-BITÁCORA, tal cual en real y óptimo); «mp4 en bajadas» cuenta sólo lo que sigue en `_flow/bajadas-*`; PEGAR = proxy del envío; b-roll usado no se mide.

## BARRA DE USO SEMANAL → calibrar `plan_1pct_eq` (12-11, HERRAMIENTA; `scripts/analisis/calibrar_uso.py`)
- uso (1.ª captura): `PYTHONIOENCODING=utf-8 python scripts/analisis/calibrar_uso.py "<captura.png>" --reset "2026-11-14 16:00" --guardar` — % de la barra «Weekly (7 day)» medido en píxeles (2 decimales + resolución %/px) → `analisis/_costos/uso-barra.json` + copia del PNG en `analisis/_costos/uso-barra/` + informe `analisis/_costos/uso-barra.md`. Sin `--guardar` sólo muestra.
- uso (2.ª captura, MISMA semana, ≥ 3 % más arriba): `… "<captura2.png>" --guardar` (el reset se hereda de la anterior) → aparece (b) MEDIDO.
- uso: `… --aplicar` → escribe `plan_1pct_eq` + nota «MEDIDO <fecha> · lecturas #i→#j» en `analisis/_costos/vara-procesos.json` SÓLO con (b) y Δ% ≥ 3, con backup antes en `_viejos/`. Sin el flag muestra qué escribiría; nunca escribe solo.
- flags: captura · --hora "AAAA-MM-DD HH:MM" (default: mtime del PNG) · --reset (default: heredado, corrido ± 7 d) · --barra N (si la captura trae varias barras) · --guardar · --aplicar · --workers 4 · --sin-historial
- Lectura: % barra = MEDIDO (filas centrales, bordes subpíxel, ± ½ px). (a) reset → lectura = DEDUCIDO (supone 0 % en el reset). (b) entre lecturas = MEDIDO con banda ± ½ px. Cada «1 % =» sale en EQ_MODELO · EQ · CRUDO + reparto Opus/Sonnet. Todo es PISO: el disco no ve claude.ai/Desktop/celular, sesiones en la nube ni otras PC. El historial de Claude Desktop (`plan-usage-history.json`, enteros) = DEDUCIDO: acota el piso y elige la unidad (hoy EQ_MODELO, la que menos se dispersa).
- Límites: la captura necesita margen de fondo arriba/abajo de la barra y los extremos redondeados (sin barra clara, para con el motivo); (b) sólo dentro de la misma ventana; Δ% < 3 no se aplica.

### sin_subs_cuadro.py — cuadro de referencia SIN subtítulo antes de subirlo a Flow (15-11, Leandro H77; `scripts/flow/`)
- uso: `python -P scripts/flow/sin_subs_cuadro.py <cuadro.jpg …> [--sufijo LIMPIO] [--ver] [--hoja <salida.jpg>]` → «… LIMPIO.jpg» al lado
  (cambia «CUADRO» del nombre por el sufijo). `--ver` = sólo lista lo que lee el OCR, con SUB marcado y su estilo (oscuro/claro).
  `--hoja` = antes|después de todos en una imagen (mirarla una vez). «!! QUEDA TEXTO» = el OCR del limpio volvió a leer sub.
- La cola adjunta los LIMPIO, nunca los CUADRO (regla 15-11 en `reglas/PROMPTS-E-IMAGENES.md`).


## CLAVES XC EN `editar.py` (17-11) — una clave de `_edicion.json[adN]` = su herramienta, en su paso; sin la clave, byte-igual
Traductor único: `scripts/comun/claves_xc.py` (clave → comandos; nunca dibuja ni mide). Test: `scripts/verificar/test_cableado_xc.py`
(golden sin claves + cada clave + fixes). Énfasis = lo que se DICE: todo tiempo sale de un ancla `por` TEXTUAL
(`comun/anclas.py`: «texto#n» = n-ésima vez; repetido sin `n` o parecido → ERROR con candidatas). Nada por densidad/cadencia/reloj.

| clave | forma | herramienta (comando que arma) | paso |
|---|---|---|---|
| `zoom_palabra` | `[{por, tipo?: seco\|progresivo\|seguir, f?, dura?: efimero\|frase, n?, saltos_en?: [{por, f}]}]` | `componer/zoom_palabra.py <edit>` → `zooms.json` (lo aplica `reaplicar_tras_build` → zoom_tramos) | build, antes de reaplicar |
| `letterbox` | `"TITULAR"` o `{cita, fondo?: negro\|blanco\|desenfocado, renglones?, fuente?, tramo?: {por, hasta?} (lo que se dice: de que arranca `por` a que termina `hasta`) o [t0,t1]}` | `componer/letterbox.py <edit> --formato 1x1 --difuminado 0 --fondo F --cita … --fuente … --cita-renglones 2 [--tramo t0 t1]` | build, después de reaplicar |
| `dinamico_script` | `[{r2, por, r1?, fuente?}]` | `componer/textos_renglones.py <T> <p> --script --aplicar` (sin master.ass → subs.py 1 vez antes) | subs, antes de subs.py |
| `keywords` | `{palabras: [str \| {por, en}]}` o lista | `plan/keywords_auto.py <T> <p> --segun-edicion --escribir` (sacada la clave: `--quitar`) | subs, antes de subs.py |
| `tachado` | `[{texto (VERBATIM), reemplazo, por, dur? (4), entrada?, glitch?}]` | ocultar_sub (ventana de `ocultar_sub_carteles`) + `componer/marca_texto.py tachado --out edit/xc/tachado-N.mov --texto … --reemplazo … --desde T --video <src> --edit <edit>` | subs + fx (overlay_card) |
| `subrayado` | `[{texto, subrayar, por, dur? (2)}]` | igual, `marca_texto.py subrayado … --subrayar …` | subs + fx |
| `cartel_entrada` | `true`/`"auto"` (rota entre piezas) o el tipo | `texto_pantalla.py … --entrada <tipo>` (si el cartel no trae una); rota entre las que ESE cartel puede hacer: `pop` sólo con `--estilo renglon` o `sombra --sombra nube` (`claves_xc.entrada_vale`) | cartel |
| `cartel_chat` | `[{texto, tipo: "burbuja", por\|desde, dura\|hasta, entrada?, y?, fs?}]` | `componer/cartel_chat.py <final_txt> <final_txt> items.json --estilo burbuja` (EN SITIO, último eslabón del cartel; `--colocar insert` default) | cartel |
| `stickers` | `[{emoji, por, n?, ancho?, pos?, entrada?, dura?, retraso?}]` | `componer/emoji_sticker.py <edit> --video <src>` → `edit/stickers.json` | fx (overlay_card) |
| `chips` | `[{tipo: promo\|ubicacion\|marca\|lower_third\|follow…, texto, por, …}]` | `componer/chip_pildora.py <edit> --video <src>` → `stickers.json` | fx |
| `collage` | `[{img (emoji o ruta), por, ancho?, rot?, cerca?}]` | `componer/collage_bordes.py <edit> --video <src>` → `stickers.json` (fusiona por `_por`) | fx |
| `contador` | `{valores, en_palabras, sufijo?, prefijo?, animar?, entrada_numero?, insignia?, anillo?, y?, x?, sostener?, tramos?}` | `componer/contador_placa.py --alfa --out edit/xc/contador.mov --tramos … --valores … --en-palabras … --edit <edit>` | fx |
| `apertura: "enfoque"` | — | ya cableada (fx_pass `--base-sin-texto`) | fx |

- Los overlays van a `post_fx` como `overlay_card` con `"_origen": "xc_overlays"`; `post_fx.py <T> <p> --sincronizar-overlays`
  los reemplaza en cada corrida (los declarados a mano no se tocan). Rotan entre piezas: `cartel_entrada` true/"auto" y el
  `fondo` del letterbox sin fondo → opción (n−1) mod k (ad3 = la 3.ª). Un valor explícito manda.
- Contador: cifras SÓLO las que trae la clave (de /marcas); tramos ≤ `tope_broll` desde que se DICE el 1.er valor.
- Contador = TEXTO DINÁMICO → REEMPLAZA al sub (una lectura): `claves_xc.ventana_contador` (1.er t0 → último t0 + `contador_placa.cuadros_pieza`)
  → `ocultar_sub` en el paso subs (`ocultar_sub_huerfano` lo toma como dueño). La `cita` del `letterbox` es texto BÁSICO: convive con el sub.
- ⚠ `letterbox` SIN `tramo` + `zoom_palabra` → zoom_palabra NO corre (el zoom de toda la pieza letterbox va con `letterbox.py
  --zoom`). Con `tramo` corren los dos (zoom_tramos primero); un zoom que cae DENTRO del tramo → `letterbox.py` da ERROR
  (`choque_zoom`: se agrandaría 2 veces) → anclalo fuera o pasalo a `--zoom`.
- ⚠ Sacar una clave NO borra lo que dejó: `edit/zooms.json` (tramos `_por: zoom_palabra`) y el `ocultar_sub` de tachado/subrayado
  quedan → borrarlos a mano o re-correr la herramienta sin anclas.
- `kenburns` NO es clave de pieza: va en cada spec de `insert_pantalla_completa.py` (`"kenburns": 1.08`/true), herramienta manual.
- `editar.py` con `python -P` necesita `PYTHONPATH=<repo>` (viejo: `from scripts.comun.gpu_lock import …`).

### anclas.py
`scripts/comun/anclas.py` · [compartida]
- uso: resolución ÚNICA de anclas textuales `por` contra `timeline.json` words (XC fix 7): `resolver(words, por, n)` / `tiempo(words,
  por, n)`; normaliza (minúscula, sin tildes ni puntuación), «texto#n», repetido sin n o no encontrado → ERROR con candidatas.
  La importan zoom_palabra, emoji_sticker, chip_pildora, collage_bordes, textos_renglones (--script) y claves_xc. Nunca elige por reloj.

### zoom_palabra.py
`scripts/componer/zoom_palabra.py`
- uso: `python -P scripts/componer/zoom_palabra.py <edit/>` (anclas de `_edicion.json[adN].zoom_palabra`) · `--ancla "texto[#n]"`
  (repetible) `--tipo seco|progresivo|seguir --f 1.12 --dura efimero|frase` · `--sugerir` / `--probar` (no escriben) · `--out`.
  Escribe/fusiona `<edit>/zooms.json`; lo aplica `zoom_tramos.py`. seguir: f 1,0–techo 1,3 (`saltos_en` con `por`, «#n» dentro del
  tramo); `deriva`/`saltos` (escala por reloj) → ERROR (fix 3). Exit 2 = ancla mala (no escribe) o letterbox de TODA la pieza
  (`letterbox_toda_la_pieza`; uno por tramo NO frena: re-correr `--desde build` ya no da rojo).

### emoji_sticker.py · chip_pildora.py · collage_bordes.py
`scripts/componer/emoji_sticker.py` · `scripts/componer/chip_pildora.py` · `scripts/componer/collage_bordes.py`
- uso: los tres leen su clave de `_edicion.json[adN]` (stickers / chips / collage), MIDEN cara/producto/texto sobre `--video`
  (default `<edit>/final.mp4`) y escriben `<edit>/stickers.json` (fusionan por `_por`). `--probar` imprime · `--aplicar --out-video X`
  pega todo stickers.json (overlay_alfa) · `--sin-medir` = AVISO. A mano: emoji `--sticker EMOJI POR --ancho 14 --pos auto
  --entrada pop --dura efimero|frase|fin|s`; chip `--chip TIPO TEXTO POR` o `--tipo lower_third --texto … --texto2 … --fuente …`;
  collage `--img IMG POR --ancho … --cerca … --dura frase|corte|s`.

### marca_texto.py
`scripts/componer/marca_texto.py`
- uso: `python -P scripts/componer/marca_texto.py tachado|subrayado --out X.mov --texto "<VERBATIM>" [--reemplazo …] [--subrayar …]
  --desde T [--dur s] --video <base> --edit <edit/> [--lado auto|arriba|abajo] [--entrada-reemplazo …] [--glitch px]` → ProRes 4444
  + sidecar `X.mov.json` (su `aplicar.post_fx` = el overlay_card). Reemplaza al sub (ocultar_sub). Texto dinámico: sin caja.

### keywords_auto.py
`scripts/plan/keywords_auto.py`
- uso: `python -P scripts/plan/keywords_auto.py <T> <p> --segun-edicion --escribir` (palabras de `_edicion.json[adN].keywords`
  → `palabras_estilo` del job con `_origen: keywords_auto`) · `--palabra X[@fragmento]` · `--sugerir` · `--quitar` (sólo las
  propias) · `--muestra [mp4] --tramo S E`. Nunca automático por %.

### textos_renglones.py — modo `--script` (dinamico_script)
- uso: `python -P scripts/componer/textos_renglones.py <T> <p> --script [--aplicar] [--sombra …]`: `dinamico_script:[{r2, por,
  r1?}]` → el 2.º renglón dinámico anclado a lo que se dice. Altura del sub = la del `master.ass` (fix 9c); el chequeo de ojos
  no cuenta el cuadro de salida (9a); los cutaways «full» de split.json cortan el tramo (9b).
- `--aplicar` (modo textos y --script) encuentra la pieza en `_edicion.json` con CUALQUIER indentación (`_pieza_en`, 17-11): antes
  exigía 2 espacios y H73–H77 (indent 1) daban «adN no está en _edicion.json».

### post_fx.py — `--sincronizar-overlays`
- uso: `python -P scripts/componer/post_fx.py <T> <p> --sincronizar-overlays [--fase post_fx]`: reemplaza en `post_fx` los
  `overlay_card` con `_origen: xc_overlays` por los de las claves presentes (sin claves → los saca). Lo corre editar.py en fx.

### cartel_chat.py — burbuja = INSERT de mensaje (P7, 17-11)
- uso: `cartel_chat.py <entrada> <salida> items.json --estilo burbuja [--colocar insert|cartel] [--entrada <curva>] [--tapar-cabeza]`.
  `--colocar insert` (default): regla de INSERT pegado a cabeza/cuello; `cartel` = hueco de arriba (lo de antes). entrada == salida
  → en sitio (temporal + replace). El tipeo sobre la persona también vale (D16).
- 17-11 (prueba integral): el sub PEGADO a la cabeza (tope sobre la mitad, p. ej. banda 803-951) ahora cuenta como obstáculo:
  `espacio_insert.sub_en_tramo` llama `texto_pantalla.subs_reales(..., mitad_abajo=False)` → la burbuja/insert se pega DEBAJO del sub
  (fondo + 35). Antes daba «sub None» y la burbuja quedaba debajo del sub (H77 ad1 30,3 s). `subs_reales` por defecto no cambió.

### letterbox.py — base con zoom + `--tramo` (XC 17-11)
- `choque_zoom(edit, tramo, hay_pre)`: base que ya trae zoom_tramos (`av_nosubs_sin_zoom.mp4`) → letterbox de toda la pieza =
  ERROR como siempre; por `--tramo` sigue salvo que un zoom de `edit/zooms.json` caiga dentro (o no tenga t0/t1) → ERROR.
- `mv_sub(info)` = MarginV del SUB mientras dura el letterbox: ancla pegada ARRIBA del borde de abajo de la ventana (−difuminado,
  `AIRE_SUB` 10 px), nunca en el piso de la barra (FOUNDER § LETTERBOX 25-10). Con la clave `letterbox`, `editar.py` (paso subs)
  lo suma como mv_zona del tramo (`claves_xc.mv_letterbox`) y en SU tramo manda sobre todo, también sobre las `mv_zonas` de
  `_edicion.json` (mv_cara las guarda medidas en cuadro completo y cubren la pieza entera). Test: test_cableado_xc N.
- ⚠ Tramo a ojo en segundos parte un evento de sub (subs.py toma la altura del ARRANQUE del evento): usá `tramo: {por, hasta}`.

### parche_ventana.py — apertura `enfoque` (XC fix 6)
- uso: como siempre. Con `apertura: "enfoque"`: ventana que arranca en F0 ≥ 12 cuadros (`aperturas.json` tipos.enfoque.cuadros)
  → sólo la pasada de codificación del pre-paso (como whip; medido cuadro a cuadro en test_cableado_xc K). F0 < 12 → NO SOPORTADO
  → ruta completa (`editar.py --desde <paso> --hasta fx`).

### subs.py — `mv_zonas` de 4 (XC fix 8)
- la x de cada zona se limita para que el renglón entre en 0–1080 (`x = clamp(x, ancho/2+pad, 1080−ancho/2−pad)`; más ancho que el
  cuadro → 540). Test: test_cableado_xc H + test_subs_opt_in.

### ocultar_sub_huerfano.py · variedad_tanda.py (XC fix 4 / 5)
- `ocultar_sub_huerfano`: los `overlay_card` de post_fx (claves XC) cuentan como texto que reemplaza al sub (no da huérfano); y en la
  etapa texto (antes de fx, sin overlay_card todavía) las claves `tachado`/`subrayado` mismas son dueñas (`claves_xc.ventanas_marca`).
- `variedad_tanda.real_de_pieza`: la `apertura`/`arranque_formato` de la pieza (o `_default`) MANDA sobre lo que infería.

### receta.py — la receta de UN script, no el archivo entero (18-11, HERRAMIENTA C)
`scripts/sistema/receta.py`
- uso: imprime SÓLO la sección de `_RECETAS.md` que nombra un script o una palabra (título `##`–`####` hasta el próximo de igual
  nivel o más alto; `### x.py` exacto primero). Ningún título la nombra → los renglones que la nombran, con su título (≤ 15).
  Tope 60 renglones con aviso «… N renglones más» (seguí con `--max` o Read con offset en el `L` de la cabecera). Nada → rc 1.
- ej.: `python -P scripts/sistema/receta.py prefijo_sufijo` · `python -P scripts/sistema/receta.py "flujo rehook" --max 120`
- flags: termino · --max N (default 60) · --archivo V (otro _RECETAS; prueba)
- Lo usa el agente `editor` (nunca `_RECETAS.md` entero). Test: `scripts/verificar/test_ficha_sola.py`.
- `ficha_pieza.py` (mismo día): la ficha trae «Cortes de ESTA pieza» (réplica o no; números de SU ref), «Subtítulo de ESTA
  pieza» y «Endcard de ESTA pieza» (largo por ffprobe); el editor no lee `reglas/` ni el RUNBOOK.

### Sesión corta — una tanda por sesión (18-11, HERRAMIENTA A)
`.claude/hooks/candados.py` (punto 5) · `scripts/comun/tema_sesion.py` · `scripts/estado/cola_actualizar.py --crear`
- solo: lanzar `[TAREA: EDICION|CORRECCION · …]` desde una sesión SUCIA (+60 k sobre el piso, compactada, o ≥ 3 pasos de otra tanda /
  Flow / Cola Flow / HERRAMIENTA / XC) → arma la cola, abre pestaña nueva con su 1.ª línea (Leandro da Enter) y rechaza; sin pestaña →
  deny «sesión nueva: <ruta> — una tanda por sesión (18-11)». Apagar: SESION_CORTA_OFF=1. Test: `scripts/verificar/test_sesion_corta.py`.
- cola a mano: `python -P scripts/estado/cola_actualizar.py H77 --crear [--seco]` (sin carpeta → rc 2); `prellenar_edicion.py` la crea sola.
- costo: TANDA/OTRA_COSA/temas viven en `tema_sesion.py` (los importan costo_total_renovada y costo_renovacion); HERRAMIENTA/XC/Cola Flow → «sin tanda».

### Sin rojo — herramientas de edición bien de entrada (18-11, HERRAMIENTA B)
`scripts/analisis/tasa_rojos_gates.py` · `editar.py` · `qa_contraste_render.py` · `scripts/verificar/cierre_pieza.py` · `analisis/_controles/arreglos_gates.json`
- medir: `python -P scripts/analisis/tasa_rojos_gates.py H77 [--desde "2026-11-18 02:00"] [--json]` → 2.ª tabla PASOS (de
  `<T>/_logs/_tiempos_pasos.jsonl` + logs): comandos fallidos por paso y gate · 1.ª pasada / sigue rojo / vuelta idéntica · ESTADO por control.
- arreglo nuevo → 1 renglón en `analisis/_controles/arreglos_gates.json` {gate, patron (regex sobre el texto del rojo), fecha, que, test,
  tipo arreglo|real|entorno|sin repro}. NO en `scripts/comun/decisiones/` (firma_etapa la hashea: invalida cachés de etapa).
- vueltas idénticas: tras un qa_build rojo NO se rehace el build si las entradas = las del último build verde (`edit/_build_firma.json`);
  una etapa con la misma huella que su último ROJO (`edit/_etapas_rojo.json`) imprime ese rojo y rc 1 sin re-medir → cambiar lo que lee
  el control; forzar: `python scripts/verificar/etapa_pieza.py <T> <p> av|texto --forzar`.
- contraste del sub: el paso subs corre `qa_contraste_render.py <T> <p> --estilo E --aplicar` justo antes del subs.py final (no
  ugc-dinámico/robles): la sombra que pide la escalera va a `_edicion.json` + job; verde → `edit/_contraste_verde.json` y el qa_subs no
  re-mide (`--forzar` mide igual). No alcanza / SIN MEDIR → rc 0 + ⚠ y el rojo lo da qa_subs.
- cartel: `--desde/--hasta <SECCIÓN>_INI|_FIN` (HOOK_FIN…) se resuelven contra timeline.json (`scripts/comun/marcadores_tiempo.py`, =
  cartel_auto); lo que no se puede FRENA el paso cartel con el marcador, antes de texto_pantalla.
- subs: palabra de duración 0 («Mmm,») se funde con su vecina (`presets_texto.fundir_ceros`: subs.py + ugc_dinamico.cargar).
- costura: build.py corta cabeza/cola con la medida del gate (`aire_bloques.costura`, umbrales_voz, ataque_desde_corte, arranque_sobre_sala).
- tamaño: `"_cierre_tamano"` sola en la pieza ya declara (`cierre_pieza.ALIAS_CIERRE`; etapa y cierre leen `buscar_declarado`). Las
  otras claves cortas (`_cierre_clips`/`_orden`/`_subs`) siguen necesitando «adN <gate>» en el texto.
- Test: `python -P scripts/verificar/test_sin_rojo_1811.py [costura|vueltas|placeholder|subs|contraste|tamano]`.
