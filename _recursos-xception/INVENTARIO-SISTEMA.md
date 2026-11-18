# INVENTARIO — qué recursos visuales de texto y overlay ya sabe hacer el sistema local (17-11-2026)

Fuente: lectura de `reglas/SUBS-CARTELES-OVERLAYS.md`, `reglas/TRANSICIONES-RITMO-SONIDO.md`, `TEXTO-EN-PANTALLA.md`, `Downloads/RECURSOS-EDICION.md` (catálogo 22-10, el más completo), `CLAUDE.md`, docstrings de `scripts/componer|presets|rehook|remotion|catalogo`, `subs.py` y `scripts/comun/decisiones/*.json`. Nada ejecutado ni modificado. Rutas relativas a `C:\Users\user\Downloads\EdicionClaude` salvo `subs.py`/`build.py` (= `~\.claude\skills\edicion-aroll\`).
Estado: **activo** = en uso vigente · **prohibido** = regla dura lo veda · **experimental** = muestra/PLAYGROUND/solo a pedido · **retirado**.

Vocabulario de la casa (RAÍZ 21-10/02-11): SUBTÍTULO = lo que se dice, FIJO, un estilo todo el video · CARTEL = texto en pantalla estático, no sigue la voz · TEXTO EVENTUAL = TEXTO DINÁMICO = énfasis con elaboración activa, rompe el estilo del sub, JAMÁS con caja. Mercado de elección: la combinación se decide en `_edicion.json` de la tanda (antes de lanzar editores) y se lee en `subs.py` vía `job.json`.

---

## 1. SUBTÍTULOS (`subs.py`, 1407 líneas; estilos en dict `ESTILOS`, l.70-146)

### 1a. Estilos (clave `"estilo"` del job)
| recurso | dónde vive | parámetros | estado |
|---|---|---|---|
| `montserrat2` (ESTÁNDAR) | `subs.py` ESTILOS; Montserrat Bold minúscula, blanco, sin borde, silueta 0,23 (sube por pieza con `qa_contraste_render.py`), tracking −12 % | `tracking_pct`, `silueta_fuerza`, `mv`/`mv_zonas`, `mayus` | activo (default) |
| `poppins` (alias `u7`) | ESTILOS; Poppins Bold + silueta (3 capas de sombra), sin contorno | idem | activo |
| `montserrat` / `3` | Montserrat MAYÚS, borde fino 2, karaoke amarillo | `karaoke_color` | activo |
| `inter` | blanco pelado, sin sombra ni karaoke (sólo fondos oscuros/parejos) | — | activo con reparo |
| `1` KARAOKE limón / `2` KARAOKE mandarina | Poppins + silueta, la palabra dicha se pinta (`&H00FFFF` / `&H007AFF`, BGR) | `karaoke_color` | activo (1 renglón; no FOUNDER) |
| `4` K-BOLD rojo (#FF0000) / `5` K-BOLD naranja | MAYÚS Montserrat, caja de color detrás de la palabra ACTIVA (esquinas redondas, pop `kbold_anim`) | `karaoke_caja` = nombre de `KCAJA_PALETA` (naranja, azul, amarillo, rosa, verde, rojo, blanco, negro…) o `&HBBGGRR`; `karaoke_caja_pad` 30 | activo (permitido 11-11); con él NO hay eventuales ni presets |
| `palabra` (alias `single`/`1palabra`) | una palabra a la vez, seca, sin perder palabras cortas; `maxw:1` | `sub_entrada:{tipo:pop}` para POP | activo (sólo tamaño GRANDE) |
| `presets` | Montserrat SemiBold + halo `preset`; se aplica solo a jobs con `"presets"` | — | activo (interno) |
| `caja` (frase en caja blanca) | ESTILOS l.118 | `caja`, `caja_color` | **PROHIBIDO desde 11-11**: `subs.py` lo fuerza a `montserrat2` y descarta `caja`/`caja_color` (escape `fondo_ok_pre1111` solo para re-render de lo viejo); `plan_edicion.py` da rojo |
| `kbold` fijo (`karaokebold.py`, caja PIL por overlay) | `karaokebold.py` | `--color`, `--cy`, `--fs` | retirado (19-10) |
| `ugc-dinamico` (toda la pieza con presets, sin sub normal) | `scripts/presets/ugc_dinamico.py` + `scripts/remotion/render_ugc.py` (Remotion `UgcDinamico`) | `--plan` / `--aplicar` | experimental, sólo si Leandro lo pide |
| `robles` (Remotion, chico/GRANDE/chico sin presets) | `render_ugc.py --robles`; `"estilo":"robles"` | `"grandes"` / `_ROBLES-GRANDES.txt` | experimental, a pedido |
| Subs de marca / LUMINA como builder | skill `/subtitulos-lumina` → `subs_lumina.py`; `scripts/presets/titulos_marca.py` | modos SECO / ANIMADO | activo como TEXTO DINÁMICO (§3), no como sub |

### 1b. Animaciones de entrada (UNA por video; lista cerrada según MODO, REGLA DURA 22-10)
| modo | permitido | clave job | estado |
|---|---|---|---|
| 2 renglones | REVELA · REVELA SECO | `revela:true` (`revela_ms` 120) · `revela_seco:true` (`\t` 1 ms) | activo |
| 1 renglón | KARAOKE · K-BOLD · REVELA · REVELA SECO | estilos `1/2/4/5`, idem | activo |
| palabra por encuadre | SECO · POP (palabra entera al 94 % un cuadro, luego 100 %, sin fundido) | `estilo:"palabra"` + `sub_entrada:{tipo:"pop"}` | activo |
| `sub_entrada`: `fundido` · `sube` · `baja` · `derecha` · `izquierda` y `sub_entrada_zonas`/`sub_salida` | `subs.py` l.1035-1094 (`_ent`, `_sal`) | `tipo`, `ms` 30-600 | soportado en código; **sube/baja/fundido/lateral FUERA** (22-10/25-10); fundido corto sólo en réplica |
| anti-2 renglones | `_parte_un_renglon`: el sub NUNCA va en 2 renglones; se parte en carteles de 1 renglón secuenciales | `_BUD`=899 px | activo (11-10); gate `sub_un_renglon.py` |
| huérfanas / números en cifra | reglas 1-4 de huérfanas; `numeros_es.py` («34», «5.000», «3x2», «90%») | — | activo |

### 1c. Tipografía, color, tamaño, posición
| recurso | dónde vive | parámetros | estado |
|---|---|---|---|
| Banco de letras del sub | `fonts/`: Montserrat, MontserratApretada (−5 %), Poppins, Inter, Roboto, RedHatDisplay, Gotham, Helvetica(-255), BebasNeue, Fjalla_One, PassionOne, InstrumentSerif, CrimsonPro, RobotoMono/IBMPlexMono, Anton | `font` del estilo; el `fs` se recalibra por ancho (`scripts/comun/texto_estandar.py`, `ratios_fuente.json`) | activo; **Anton NO como sub** (24-10); Instrument Serif nunca con SUB CHICO |
| Tamaños | SUB GRANDE ≈85 px de asc. (Montserrat fs 134) · SUB CHICO ≈63 px (fs 100) | `sub` / `scripts/comun/decisiones/sub_chico.json` | activo; CHICO nunca en palabra por encuadre |
| Color/acento | blanco base + hasta 2 acentos si uno domina (24-10); dorado `#E09C24`, amarillo `&H00FFFF`; k-bold alterna la paleta | `colores`, `palabras_estilo[{s,color,font,escala}]` (resaltado de UNA palabra), `acento` | activo; k-bold sin acento en eventuales |
| Sombra | `silueta` (estándar), `preset`, `nube` (C), `nube-suave` (D), `off` | `shadow_style`, `silueta_fuerza` | activo |
| Posición | por uso del espacio: pegado a cabeza+cuello (30-35 px), jamás sobre cabeza/cuello; `mv`, `mv_zonas [[t0,t1,mv]]` medido con `scripts/componer/mv_cara.py`; split: en la costura; PIP: x=540 sobre la cabeza | `mv`, `mv_zonas`, `subs_zona.py` (ventana), `aplicar_zonas_pip.py` | activo; sin `mv` explícito `subs.py` da ROJO |
| Reglas de convivencia | texto/preset en pantalla ⇒ sub oculto (`ocultar_sub`); sub nunca cruza cambio de plano (`cortes_forzados`); orden de capas CARTEL luego SUB (`sub_encima_cartel.py`) | — | activo |
| Gates | `qa_subs_guion.py`, `subs_vs_guion`, `sub_vs_cabeza_pip.py`, `sub_vs_texto.py`, `qa_contraste_render.py`, `tamano_texto.py` | — | activo |

### 1d. Cómo se elige un estilo por pieza
- `guiones/H<NN>/_edicion.json` (por `adN`): `estilo`, `revela`/`revela_seco`, `karaoke_caja`, `sub` (GRANDE/CHICO), `eventual_a` (tipografía A), `cartel`/`cartel_auto`, `music`, `mv_zonas`… → pasa al `edit/job.json`; `_PLAN-EDICION.md` fila «paleta» y «tamaño de sub».
- Regla 11-11 (DIVERSIFICACIÓN, también en réplica de REF): cada pieza = COMBINACIÓN ÚNICA de tipografía × animación (revela · revela seco · karaoke · k-bold · pop) × color de acento × tamaño; el sub de la ref va como mucho en 1 pieza; se decide al llenar `_edicion.json`. Gate `scripts/plan/variedad_tanda.py` (umbrales `scripts/comun/decisiones/variedad.json`: `estilo_sub` rojo desde 2 iguales, `animacion`, `letra`, `acento`, `tamano`).
- Reglas por defecto: ≥5 b-rolls → `montserrat2` · ≤4 b-rolls → k-bold o karaoke · sin b-roll → karaoke 1/2. RÉPLICA: el sub va con el estándar de la casa, NO con el de la ref (03-10, reconfirmado 24-10).
- `muestra_subs.py <adN> --estilos …` y `scripts/catalogo/render_subs_muestra.py` / `tira_variantes.py` sacan muestras reales.

---

## 2. CARTELES / textos fijos de headline

| recurso | dónde vive | parámetros | estado |
|---|---|---|---|
| Herramienta del cartel | `texto_pantalla.py` (+ `scripts/componer/cartel_auto.py` calcula UNA altura y tamaño al de la ref) | `--estilo`, `--fs`, `--ancho-pct`, `--bajada`, `--banda`, `--entrada`/`--salida`, `--sombra`, `--fuente`, `--palabras-estilo`, `--caja-color/--letra-color/--acento-color`, `--caja-seleccion*`, `--aperturas D1,D2`, `--clave` | activo |
| Rellenos CON caja | `negra` (blanco + ≤1 roja/renglón, ≤3/cartel) · `blanca` · `amarilla` · `amarillo` (ALERTA: caja amarilla letra roja) · `roja` · `verde` · `tintada` (lavanda) · `invertida` (negra con borde blanco) | `--estilo`; esquinas redondas r=28 | activo; rojo #E53935 sólo cartel GRANDE (3:1) |
| Rellenos SIN caja | `sombra` · `contorno` · `mayuscula` (Montserrat ExtraBold apretada, borde 3,5 %) · `renglon` | `--sombra {normal,fuerte,nube,nube-suave}` | activo; `contorno`/`mayuscula` sólo CARTEL (arrancan en 0 s) |
| Menú de variedad (29-10) | a sin fondo · b negro+roja · c blanco+roja · d negro · e blanco · f rojo+blanco · g sin fondo otra tipografía · h 2 renglones a destiempo · i 2 tipografías (A arriba, B abajo) · j una palabra clave en otra letra | `_edicion.json[adN].cartel` {texto, tipo, posición} | activo; tipo y posición varían por video |
| Modificadores | COMILLAS (ya) · BAJADA `--bajada` (55 %; pero 15-08 «sin bajada entre paréntesis» y sin « » — ver nota) · DOS LETRAS (sans MAYÚS + serif cursiva) · PALABRA EN COLOR · FLECHA «DÍA 1 → DÍA 30» · TAG de esquina y PALABRA ACENTUADA (en ficha 13-08 como «a agregar»; `--palabras-estilo`/`--fuente-palabra` cubren la acentuada) | — | mixto: bajada **prohibida** como paréntesis (15-08); tag de esquina no existe |
| Tamaño | renglón MÁS LARGO al 75 % del ancho (810 px): 1-5 car. → 200 px … 14-15 → 78 px; ≤15 car. MAYÚS / ≤22 oración / ≤3 renglones; si no entra se REESCRIBE | `cartel_ancho.json`, `--tamano-por-renglon` (en prueba), `--ancho-pct-renglon 56` (COMPACTA) | activo; gates `cartel_caracteres`, `cartel_max_renglones`, `cartel_contraste` (4,5:1; GRANDE 3:1) |
| Posición | centro del hueco arriba (y_texto = y_cabeza/2) o abajo (centro barbilla↔1920); UNA sola altura todo el hook; 20 px bajo el cuello (`zonas.MARGEN_CAPA_CUELLO`); desenfoque ⇒ centro-centro (540,960) | `--banda`, `--y-manual`, `bajar_aroll_titular.py` | activo; gates `cartel_hook_una_altura`, `cartel_centro_hueco`, `cartel_lado_aire`, `texto_vs_cara_final` |
| Cuándo lleva | doc madre/cliente trae texto ⇒ SIEMPRE, verbatim; sin doc ⇒ lo escribe el coordinador (29-10 «cartel en todos los videos»); **RÉPLICA: copia la ref (si la ref no tiene cartel, no se pone, 15-11) y el ESTILO rota igual (11-11)**; Videos de Lean: «Titular» verbatim en caja blanca | `_edicion.json` `cartel`, `cartel_auto`, `_nota_cartel`, `diferencias_declaradas.json` | activo |
| Tipos de cartel/chat especiales | `cartel_chat.py` (caja blanca + ✅ verde) · `rotulo_dia.py` (DÍA N) · `placas_color.py` (SEMANA) · `endcard_texto.py` (endcard nueva) · `leyenda_legal.py` (texto legal) | — | activo |
| Rotación entre piezas | variedad por estilo (el de la ref, ≤1 pieza), `variedad.json` dim. `cartel` aviso desde 3 iguales; alternancia `negra`/`amarilla` sólo sin ref (10-10) | — | activo |

Notas vigentes: cartel ESTÁTICO (sin animación; sólo entra/sale con corte, o `--entrada` pop/sube si lo pide la ref/receta); tipografía del cartel también varía por video; nunca tapa cara/objeto; dura el hook (~0-3,5 s) salvo cartel del doc.

---

## 3. TEXTOS DINÁMICOS / EVENTUALES (keyword que salta, listas, contadores)

| recurso | dónde vive | parámetros | estado |
|---|---|---|---|
| Presets de texto (job `"presets"`) | `scripts/presets/presets_texto.py` + `presets_texto.json`; GDR 1/2/3: `hook_pregunta_apilada`, `todos_repiten` (GDR1), `keyword_dos_niveles`, `atributos`, `palabra_fantasma`, `cifra_cruza_cortes`, `dos_carteles_escalonados`, `enumeracion_items`, `nombre_producto` (GDR2), `coro_acumulado` (GDR3), `lista_apilada`; `cta_carteles` retirado | `entrada{tipo,ms}`, `acento` (`palabra_fantasma` siempre dorado), `permisos` (detrás_cabeza), `sfx:true` | activo (con sub no karaoke/k-bold); ≤34 letras, ≤2 distintos/8 s |
| Dos renglones a destiempo | `scripts/componer/textos_renglones.py` («RENGLÓN») + `--entrada izquierda` / `derecha` | renglón 1 conector, renglón 2 CLAVE MAYÚS; sube 40 px / pop 0,80→1,06→1,00 | activo; nunca comparten tempo ni apertura (25-10) |
| Texto eventual suelto | `texto_pantalla.py --eventual` / `--desde/--hasta` | `--sombra nube\|nube-suave`, `--entrada`, `--fuente` | activo; SIN borde/caja, sombreado detrás; A/B de tipografía |
| Tipografía A/B del eventual | A = lista cerrada de 54 `fonts/EventualA/NN-*.ttf` (`decisiones/eventual_tipografia_a.json`), UNA por video y no repite en toda la H; B = Instrument Serif Italic (nunca en 1 renglón; nunca todo-B; nunca DM Serif) | `eventual_a` (asignada sola por `editar.py`) | activo; gate `eventual_serif_un_renglon.py` |
| LUMINA (palabra jerarquía por tamaño, acento manuscrito, garabatos, type-on) | skill `/subtitulos-lumina` (`subs_lumina.py`, `adapt_lumen.py`) | modos SECO/ANIMADO | activo como texto dinámico |
| HOOKPOP | skill `ugc-broll-ad` (`build_subs.py`) | máx. 2 tramos | activo (VO sobre b-roll) |
| COMBO (subtítulo-imagen con varios elementos pop/tipeo/slide) | `combo.py` + `00-CATALOGO.md` | `--cabeza <frac>`; `tipeo` sólo sin persona | experimental |
| Palabra/cifra GIGANTE DETRÁS de la cabeza (≤8 car./renglón, ≤2 renglones) | `scripts/componer/texto_detras.py`; preset `texto_detras_sujeto` (`detras_cabeza.py`, rembg/MatAnyone) | `"capa": detras\|delante`, contraste ≥4,5 | activo; sube 45 px en 4 cuadros, sale seco |
| Texto dinámico corrido + partículas | `particulas_detras.py` | — | muestra 02-11 (no vigente) |
| SUB APILADO (letterbox, 4 roles A/B/C/D) | `scripts/componer/sub_apilado.py`, `eventual_barra.py` | spec.json | activo en letterbox |
| NÚMEROS / cifras que suben | `calendario_placa.py` (90 días en dorado) · `taco_calendario.py` · `contador_placa.py` («$ N» sube) · `linea_tiempo_placa.py` · `checklist_placa.py` · `onda_placa.py` · `pizarra_placa.py` · Remotion `Placas.tsx` | tipos `conteo, contador, comparacion, lista, linea_tiempo, producto, titulo, barras, karaoke`; temas `robles` (azul), `videomm` (desenfocado); `placa_png.py` las saca RGBA | activo (fondos/placas mudos) |
| Placas de un doc | «Placas: A, B, C» ⇒ texto simple de a UNO, entra desde abajo (`--entrada sub`), nunca lista acumulada | — | activo |
| Tipeo / buscador | `buscador_tipeado.py` (6 car/s), `pantallas_typewriter`, `typeon` | — | activo |
| Capa borrosa + texto | `desenfoque_tramo.py` (σ 7, oscuro 0,66, rampa 4 cuadros) | — | activo (una lectura) |
| Reglas de uso | texto eventual en MAYÚS (excepción mezcla A+B); enumeración en MAYÚS; renglón de abajo en MAYÚS; «ENVÍO GRATIS» en dorado; ningún preset cruza un corte ni tapa cabeza; 20 % más grandes que el estándar (59 px asc.) | `pausas_audio.py`, `tramos_minipausa.py` | activo |

---

## 4. ARRANQUES (0–3 s)

| recurso | dónde vive | parámetros | estado |
|---|---|---|---|
| Aperturas de cuadro 0 | `scripts/comun/decisiones/aperturas.json` + `fx_pass.py --apertura`: `zoom_out` (1,20→1 en 4 cuadros) · `zoom_out_borroso` / AGRESIVA (`apertura_agresiva.py`: 2,85×→1× en 300 ms, blur radial en 3 tramos, curva 1+1,85(1−p)^2,5) · `corte_seco` (con whoosh) · `whip` · `sin` | `--s0 --dur --k --muestras --blur-*` | activo, VARÍA por video (misma en 3+ piezas = rojo); `zoom_in_borroso` bloqueado |
| Golpe en otros puntos | `apertura_agresiva.py --en t1 t2…` (transición), `--imagen foto.png --desde --hasta` (overlay con el efecto) | `--ancho --cx --cy --s0-img --dur-img` | activo |
| POOL de arranque (23-10) | algo distinto antes de los 3 s: insert, zoom, b-roll full, cambio de formato, cartel, texto eventual, TEXTO DETRÁS | decide el coordinador en la ficha/`_PLAN-EDICION.md` | activo; réplica copia el arranque de su ref |
| Formato de arranque propio | split (`split_aroll.py`, `split_pantalla.py`), PIP/croma (`hook_pip_founder.py`, `marco_pip.py`), letterbox (`letterbox.py`), inserts detrás (`inserts_detras.py`), cascada de comentarios, ventana que gira | ver §5 | activo, UNA vez por renovada (`variedad.json: formato_arranque`) |
| REHOOK | `scripts/rehook/rehook_broll.py` (+ `validar_plan.py`, `prompts_rehook.py`, `resumen_rehook.py`): 1-2 b-rolls pegados al inicio de un winner, cortes afinados a pausa de voz, ≤2,5 s | `_REHOOK-PLAN.json` | activo; cartel del winner se tapa y ROTA de estilo |
| Congelado con barra de volumen | `congelar_hook.py --corte A B DUR MODO` | barra `rojo` / `rojo-amarillo-verde` | activo (H60) |
| Hook + cuerpo | `hook_mas_cuerpo.py`, `hook_mas_cuerpo_sufijo.py`, `pegar_hook_solovoz.py`, `prefijo_sufijo.py` (b-roll mudo antes + endcard) | — | activo |
| Hook POP / cifra al arranque | `cifra_cruza_cortes`, `hook_pregunta_apilada`, HOOKPOP | — | activo |
| Reglas | FOUNDER: algo distinto antes de 3 s y cada 3 s de a-roll full; música sólo en el completo | — | activo |

---

## 5. OVERLAYS (todo lo que se pega: `scripts/componer/`)

| recurso | dónde vive | parámetros | estado |
|---|---|---|---|
| Comentarios TikTok / IG, chats WhatsApp (MCP `ugc-generadores`) | MCP: `comentario_tiktok`, `comentario_instagram`, `chat_whatsapp`, `generar_usuario`, `listar_avatares` (avatares tag h/m × joven/+45) → PNG; se insertan con `pegar_comentario.py`, `card_comentario.py`/`card_comentario_grande.py`, `aplicar_cards_reales.py`, `cards_escalonadas.py`, `cards_detras.py`, `fondo_captura.py`, `limpiar_comentarios.py`, `renombrar_comentarios.py` | card: ancho a ancho (≈864 px o 1080), recorte completo (foto+usuario+texto+♡+Responder), sin pisar sub, en el espacio libre, termina EN el corte (<0,3 s) | activo; sólo cuando la voz MENCIONA comentario; siempre imágenes reales |
| Sticker de preguntas IG | `sticker_pregunta_ig.py` | `--texto --ancho --cabecera --fs` | activo |
| CASCADA de comentarios (pop+rebote, tapa cara/sub como excepción) | `presets_inserts.py` `cascada_comentarios`; `cascada_fotos.py` (4 fotos-card en el panel del split) | — | activo, una vez por tanda |
| Recorte de captura/reseña con marcador | `captura_resaltada.py` (`--barrido` = marcador amarillo animado), `captura_temario` (scroll 0,695 altos/s) | — | activo |
| Card redonda con pop/sombra | `card_redonda.py` (-card-pop.mov / -card-sombra.png) + `overlay_alfa.py` (ProRes 4444/PNG RGBA, en seco, `--mantener`) | `--t0 --hasta --x --y` | activo |
| Flechas y marcadores | `flecha_circulo.py` (flecha que se dibuja + círculo doble, `--caja x0,y0,x1,y1`), `flecha_dorada.py` (pop + rebotes, .mov) | `--desde --dur --hacia` | activo |
| Íconos animados | `iconos_tachados.py` (audifono·parlante·pastillas, pop + X roja que se dibuja), `iconos_blancos.py` (glifo blanco + nube + tachón), `iconos_aplicar.py` (lee `iconos_tachados.json`), `rebobinar_overlay.py` (⏪ + barra dorada + tracking) | `--items nombre@t`, `--y --size --gap` | activo |
| Emojis | `recursos/emoji3d/` (13 Fluent Emoji 3D MIT: oreja, campana, silencio, parlante, durmiendo, luna, carpeta, micrófono, celular…) vía `fab_recursos.py` | `emoji` en receta | **experimental**: sólo muestras, sin herramienta de producción |
| Sello / barras / contadores | `sello_garantia.py` («60 DÍAS GARANTÍA», gira, brillo), Placas `barras`/`conteo`, barra de volumen de `congelar_hook.py`, `contador_placa.py` | — | activo |
| Marcos, PIP, croma | `marco_pip.py` (compose.json: marco inclinado sobre madera, PIPs, carteles, inserts), `hook_pip_founder.py`, `matte_matanyone.py` / `matte_pip.py` / `matte_remap.py`, `recomponer_verdes.py`, skill `/croma-pip` | `compose.json pips[]`+`mask` | activo |
| Ventana que gira / lámina anatómica / dibujos | `ventana_gira.py`, `lamina_oido.py`, `dibujo_oido.py`, `dibujo_campana.py`, `pizarra_placa.py`, `cielo_timelapse.py` | — | activo (una por tanda) |
| Insert flotante / full / ventana | `insert_recuadro.py` (`--ancho-pct 46`), `insert_oido.py`, `insert_pantalla_completa.py`, `inserts_detras.py`, `insert` `modo: full\|split\|insert` en `split.json`, `espacio_insert.py` (apilado pegado) | caja pegada al cuello ≈35 px (20 bajo cuello) | activo |
| Letterbox con cita + zoom adentro | `letterbox.py` / `letterbox_sin_cita.py` | `--ventana-y --ventana-alto --cita --fuente` | activo |
| Split 50/50 con degradé | `split_aroll.py`, `split_founder.py`, `split_pantalla.py`, `delta_split.py` | `"fundido":130` px | activo (degradé obligatorio) |
| Efectos de tramo | `byn_tramo.py` (B/N seco), `desenfoque_tramo.py`, `tinnitus_en_clip.py`/`tono_*.py` (sonido) | `--tramo T0 T1` | activo, de vez en cuando |
| Banco de b-roll / sublingual 3D | `sublingual/3d/`, `rehook_broll.py`, banco `scripts/banco/` | — | activo |
| Cambio de layout con resorte (tarjeta arriba + panel) | `layout_tarjeta.py` | — | **experimental** (choca con `aroll_escala`; muestra 02-11) |
| Sub encima de cartel / leyenda legal | `sub_encima_cartel.py`, `leyenda_legal_aplicar.py` | — | activo |

---

## 6. ZOOMS, REENCUADRES, TRANSICIONES, SFX LIGADOS A TEXTO

| recurso | dónde vive | parámetros | estado |
|---|---|---|---|
| Zoom PROGRESIVO (= «zoom» de Leandro) | `zoom_tramos.py <edit/> zooms.json --aplicar`; `edit/zooms.json` | `{t0,t1,f 1.07-1.17,dir:"out"}` (UNZOOM), `mantener:true,t_fin` | activo; sólo a-roll full |
| Zoom SECO / PUNCH-IN | `zoom_tramos.py` `"tipo":"seco"`; «de golpe MANTENIDO» (×1,07-1,17 hasta el próximo corte) en PRUEBA 1 pieza (01-11) | `{t0,t1,f,tipo:"seco"}` | experimental / a pedido |
| Reencuadre y escalones | `edit/encuadres.json` (`{t0,t1,escala 0,5-2,x,y}`), `escala_pass.py` (`--base 1.32 --paso 0.02 --max 3 --apertura 1.60 --deriva 0.04`) | — | activo (jamás achicar el a-roll salvo cambio de formato: gate `aroll_escala`) |
| Altura del sub según cara | `mv_cara.py`, `mv_zonas`, `extender_caja_cabeza.py`, caja cabeza+cuello `_cabeza_cuello.json`; medición Haar/YOLO (`espacio_libre.py`, `yolov8n-pose.pt`) | — | activo (medición estática por tramo; NO seguimiento dinámico) |
| Transiciones | sólo corte (default), WHIP espejo `whip_espejo.py` (mudo, antes de subs, en cambio de formato), DESENFOQUE `desenfoque_tramo.py`, GOLPE `apertura_agresiva.py --en t`, ASIENTA `"apertura":0.2` | — | activo |
| LUZ (light-leak cálido 2.4×) | `fx_pass.py --every 1` | — | **prohibido salvo 3 casos** (salto no recortable, hook→cuerpo compartido, réplica donde la ref la tiene); nunca dos luces a <2 s |
| Cómo entra un insert | corte seco (default), luz/whip, `apertura 0.2`, cortina, pop, golpe | — | activo |
| SFX ligados a texto | `scripts/presets/sfx_presets.py` (pop sintetizado 1100→380 Hz, 55 ms, roles `item, grande, palabra, grupo, renglon1/2, cifra`, `sfx:true`, −10 dB bajo la voz); WHOOSH · DING · CLICK; `pausa_sfx.py` (pausa + SFX); `sfx_cama.py`; `sfx_retoques.py` (+ Sonido del editor); `sonido_broll.py` (tinnitus 4000 Hz −12 dB sobre 1.er b-roll de pitido, ambiente −26 dB, ruido blanco −18 dB); `generar_ruidos_blancos.py` | `SONIDOS/` (BELL DING, Ding, Fast Whoosh 10, Whoosh Large, click, pop!, camera shutter, typing1…) | activo; apertura sin whoosh = sin apertura |
| Música | `MUSIC/_CATALOGO.md`, `musica_cambiar.py`; −32 dB, una por video, sólo en el completo | — | activo |
| Ritmo | skill `/ritmo` (`qa_ritmo.py`), `tope_broll.py` (b-roll dura el habla de sus palabras ancla, acción ≥2,2 s), regla «algo distinto cada 3 s» | — | activo |

---

## 7. HUECOS EVIDENTES (cosas que NO existen o sólo existen como muestra)

El catálogo `RECURSOS-EDICION.md § K` declara «no existe todavía»: **GLITCH · KENBURNS · SLIDE (b-roll) · RISER · CHIP**. Además, por lo leído:

1. **Seguimiento dinámico de cara/sujeto**: sólo hay zoom/reencuadre por tramos escritos a mano (`zooms.json`, `encuadres.json`) y alturas de sub medidas por tramo; no hay auto-framing continuo ni zoom que siga a la persona.
2. **Emojis / stickers como recurso de producción**: hay 13 emoji 3D y sólo se usan en muestras (`fab_recursos.py`); no hay herramienta de «reacción emoji» sincronizada a la voz, ni stickers estilo GIF/CapCut más allá de la pregunta IG y los íconos tachados.
3. **TAG de esquina (píldora pisando el borde del cartel)**: pedido en la ficha 13-08, nunca implementado; PALABRA ACENTUADA sólo vía `--palabras-estilo`.
4. **Barra de progreso/tiempo del video** (tipo story) y barra de carga genérica: sólo barras de volumen (`congelar_hook`), rebobinar y Placas `barras`; no hay barra de progreso de la pieza.
5. **Subtítulo por LETRA / typewriter en el sub**: el tipeo existe sólo en placas/buscador y COMBO; el sub entra por frase, palabra (pop/seco) o revela.
6. **Entradas del sub con movimiento rico** (rebote/resorte, giro, escala elástica, slide lateral): `SPRING`, `HWSET`, `BREATH`, `sube/baja/derecha/izquierda` existen en código o vocabulario pero están **vedados** para el sub (22-10/25-10); no hay curvas de entrada configurables por keyword.
7. **Keyword que salta dentro del sub corrido** (resalte de UNA palabra con pop/escala/color dentro del mismo renglón): hay `palabras_estilo` (color/fuente/escala fijos, sin animación propia) y presets que REEMPLAZAN al sub, pero no un «resaltado animado in situ».
8. **Subrayado / tachado / marca de texto animado sobre una palabra del sub** (marker highlighter, underline que se dibuja): sólo `captura_resaltada --barrido` sobre capturas y `caja-seleccion` del cartel.
9. **Lower-third / nombre-y-cargo, call-out con línea que apunta, mapas, gráficos de datos** (más allá de Placas `barras/comparacion/lista`): sin herramienta general.
10. **Transiciones creativas** (glitch, flash/strobe, push/slide, spin, zoom-through, cortina de forma): sólo whip espejo, desenfoque y golpe; luz prohibida.
11. **Contadores genéricos** (número que sube a un valor dicho, porcentaje animado): `contador_placa` ($), `calendario_placa` (días), Placas `contador/conteo`; no hay uno que se conecte a la cifra dicha de forma automática salvo `cifra_cruza_cortes`.
12. **Ken Burns sobre imágenes fijas** y **b-roll con slide/parallax**: ausentes (los inserts de imagen van estáticos, zoom lento sólo en `insert_oido`).
13. **Máscaras/recortes de formas** (círculo, corazón), **marcos tipo celular/ventana de app**, **screen-record con cursor**: sin herramienta, salvo `card_redonda` y `buscador_tipeado`.
14. **Riser/impact SFX por texto** y música sidechain: no hay riser; los SFX son pop/whoosh/ding/click opcionales.
15. **Texto con animación por letra/kinetic typography completa en el sistema local**: existe sólo vía Remotion (`UgcDinamico.tsx`, `Renglon.tsx`) en `ugc-dinamico`/`robles`, ambos a pedido.

Prohibiciones que condicionan cualquier recurso nuevo a integrar: subtítulo SIN fondo de frase (11-11) · eventual SIN caja/borde y con nube · sub y texto nunca a la vez · una zona de lectura por tramo · nada cruza un corte · textos: tamaños de la casa (no los de la ref) y ≥ piso de lectura · una A de `fonts/EventualA` por video · réplica: sub con estándar, cartel/arranque copian la ref · NUNCA luz (3 excepciones) · gate «texto vs cara» · lo nuevo pasa por MUESTRA a Leandro antes de aplicarse a una tanda.
