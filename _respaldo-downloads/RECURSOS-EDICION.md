# Recursos de edición VISUALES — catálogo (22-10-2026)

Para pedir: **CLASE + NOMBRE (+ dónde)**. Lo que no se aclara va con el ESTÁNDAR.
Versión anterior: `Downloads/_archivo/RECURSOS-EDICION-2026-10-21.md`. Las rutas: `subs.py` = `~/.claude/skills/edicion-aroll/subs.py` · `texto_pantalla.py` = `EdicionClaude/texto_pantalla.py`.

**Las 3 clases de texto (REFORMA 17-11, no se mezclan; detalle `reglas/SUBS-CARTELES-OVERLAYS.md` § REFORMA 17-11):**
- **SUBTÍTULO BÁSICO**: transcribe lo que se dice con UN estilo fijo todo el video (incluye karaoke/k-bold/REVELA/POP).
- **TEXTO BÁSICO** (= CARTEL = TEXTO EN PANTALLA): estático, sin animación. Con o sin caja.
- **TEXTO DINÁMICO** (= TEXTO EVENTUAL): sub o texto CON animación/apertura; transcribe todo, una parte o nada. PUNTUAL (reemplaza al sub un instante) o CORRIDO (puede usar 2.º renglón). JAMÁS con caja.

---

## A · SUBTÍTULO = LETRA × ANIMACIÓN × TAMAÑO

Se elige UNO de cada columna por video, y vale para todo el video.

### A1 · Animación (UNA por video, nunca dos a la vez) — ⛔⛔⛔ depende del MODO del sub (REGLA DURA, 22-10 noche)
| modo del sub | animaciones permitidas (lista CERRADA) |
|---|---|
| **2 RENGLONES** | REVELA · REVELA SECO — nada más |
| **1 RENGLÓN** | KARAOKE · K-BOLD · REVELA · REVELA SECO |
| **PALABRA POR ENCUADRE** (una a la vez) | POP (exclusivo de este modo) · SECO (sin animación) — nada más (25-10, Leandro: la APERTURA que SUBE salió) |

| nombre | qué hace | id (job) | modo | FOUNDER |
|---|---|---|---|---|
| REVELA | las palabras aparecen cuando se dicen, con opacidad progresiva | `"revela": true` (`revela_ms` 120) | 2 renglones · 1 renglón | sí |
| REVELA SECO | igual que REVELA pero cada palabra entra DURA, sin opacidad | `"revela_seco": true` | 2 renglones · 1 renglón | sí |
| KARAOKE | la frase entera; la palabra dicha se pinta de color | estilo `1` (LIMÓN) · `2` (MANDARINA) | SÓLO 1 renglón | **no** |
| K-BOLD | caja de color detrás de la palabra dicha | estilo `4` rojo · `5` naranja · `karaoke_caja` | SÓLO 1 renglón | **no** |
| SECO (PALABRA) | UNA palabra a la vez, exacta, sin animación (nunca se saltea una corta) | estilo `palabra` | palabra por encuadre | sí |
| POP | una palabra a la vez; (25-10, = la de la REFERENCIA) la palabra ENTERA (letra + nube juntas) aparece al 94 % UN cuadro y al siguiente al 100 %, desde su centro; sin fundido, sin traslado, sin rebote; salida SECA. En cuadros, no en ms (a 30 fps = 33 ms) | estilo `palabra` + `sub_entrada: {tipo: pop}` (el `ms` ya no cuenta) · en cartel/eventual: `texto_pantalla.py --estilo sombra --sombra nube --entrada pop` | SÓLO palabra por encuadre (sub) | sí |
| ~~APERTURA (sube)~~ | ⛔ NO SE USA (25-10, Leandro: «en PALABRA solo SECO o POP») | ~~`sub_entrada: {tipo: sube}`~~ | — | no |

- ⛔ La APERTURA sobre frases (1-2 renglones) y las aperturas baja/fundido/derecha/izquierda del sub quedan FUERA (22-10 noche).

- KARAOKE y K-BOLD: sólo para subtítulos, y con ellos NO hay textos eventuales ni presets.
- KARAOKE y K-BOLD nunca van de a una palabra.
- K-BOLD va siempre con la letra del sub ESTÁNDAR.

### A2 · Letra (varía por video; todas en `EdicionClaude/fonts/`)
| nombre | carpeta | carácter |
|---|---|---|
| MONTSERRAT | `Montserrat/` | sans redonda; la de siempre |
| APRETADA | `MontserratApretada/` | Montserrat ExtraBold −5 % de interletrado |
| POPPINS | `Poppins/` | sans geométrica |
| INTER | `Inter/` | sans limpia |
| ROBOTO | `Roboto/` | sans neutra |
| REDHAT | `RedHatDisplay/` | sans de marca Mentra |
| GOTHAM | `Gotham/` | sans geométrica fuerte |
| HELVETICA | `helvetica-255/` | sans clásica |
| ANTON | `Anton/` | condensada alta (sólo MAYÚS) · ⛔ NO como SUBTÍTULO hasta el fix con Leandro (24-10); cartel/eventual sí |
| BEBAS | `BebasNeue/` | condensada (sólo MAYÚS) |
| FJALLA | `Fjalla_One/` | condensada |
| PASSION | `PassionOne/` | display redonda |
| SERIF | `InstrumentSerif/` | serif cursiva (2.º renglón, acento) · ⛔ NUNCA en un texto eventual de 1 renglón, ni una palabra (Leandro 31-10) |
| CRIMSON | `CrimsonPro/` | serif de libro |
| MONO | `RobotoMono/` · `IBMPlexMono/` | monoespaciada |

Retoques del sub (se suman a cualquier estilo): DORADO `palabras_estilo` · SOMBRA `silueta_fuerza` · ALTURA `mv` / `mv_zonas` · MAYÚS `mayus` · INTERLETRADO `tracking_pct` (0 = normal).

### A3 · Tamaño del subtítulo (2 estándares, medidos en ALTURA DE LETRA)
| nombre | altura de letra (lienzo 1920) | Montserrat | cuándo |
|---|---|---|---|
| **SUB GRANDE** | ≈ 85 px | fs 134 (ASS) | default; el de todo lo entregado hasta hoy |
| **SUB CHICO** | ≈ 63 px | fs 100 (ASS) | lo elige la receta del video · ⛔ NUNCA con Instrument Serif cursiva (sólo GRANDE, Leandro 22-10 noche) · ⛔ NUNCA en palabra por encuadre (PALABRA/POP/SECO/sube = sólo GRANDE, Leandro 22-10 noche) · Anton sube a 64 (mínimo compensado) |

- Lo decide la RECETA: columna «tamaño de sub» en `_PLAN-EDICION.md`. Es UNO para todo el video.
- Con otra tipografía, el fs cambia para mantener la misma altura de letra (`scripts/comun/texto_estandar.py`).

---

## B · CARTEL / TEXTO EN PANTALLA

### B1 · Tamaño = caracteres del RENGLÓN MÁS LARGO (⛔ estándar, 22-10)
**Regla:** el renglón más largo ocupa el **75 % del ancho del cuadro (810 px)**. Ese renglón fija el tamaño de todo el cartel.

| caracteres del renglón más largo | altura de mayúscula aprox. (lienzo 1920) |
|---|---|
| 1-5 | 200 px (tope) |
| 6-7 | ≈ 160 px |
| 8-9 | ≈ 130 px |
| 10-11 | ≈ 105 px |
| 12-13 | ≈ 90 px |
| 14-15 | ≈ 78 px |

- Máximo **15 caracteres por renglón en MAYÚSCULA · 22 en ORACIÓN** (una sola mayúscula; 22-10 noche). Si se pasa, se parte en 2 renglones parejos, y el 2.º renglón tiene que decir algo («EN EL OÍDO», nunca «EN EL»).
- **Altura (22-10 noche):** arriba = centro entre el techo del cuadro (y=0) y el pelo · abajo = centro entre la barbilla y el piso (y=1920) · con 2 renglones, el centro del interlineado va en ese centro. Sin zona segura.
- Máximo **3 renglones**. Si no entra, se REESCRIBE más corto con la misma idea. Nunca se achica la letra.
- Siempre centrado (x=540); para esquivar algo sólo se mueve en altura.
- Con caja, el 75 % es de la CAJA entera (22-10 noche; antes era del texto).
- Con caja hay **2 variantes, ninguna fija** (se elige por el espacio): **CAJA al 75 %** o **COMPACTA** (letra ≈56 % del ancho, como H59 ad5 «Tapa el zumbido, pero NO lo BAJA»; `--ancho-pct-renglon 56`). La palabra roja, siempre en MAYÚSCULA.
- Hoy se aplica con `texto_pantalla.py --ancho-pct 75`, cortando los renglones a mano. El cálculo automático (`--tamano-por-renglon`) está en prueba en el PLAYGROUND.
- Las alturas de la tabla son aproximadas: el fs exacto por tipografía sale de la calibración del PLAYGROUND.
- Medido en referencias: 9 caracteres → 116 px al 69 % · 15-20 caracteres → 60-70 px al 70-76 %.

### B2 · Tipos de cartel (`texto_pantalla.py --estilo`)
**Con caja** (para textos largos, o cuando no hay contraste):
| nombre | caja | letra | id |
|---|---|---|---|
| NEGRA | negra | blanca, palabras clave en rojo (≤1 por renglón, ≤3 por cartel, nunca 2 seguidas) | `negra` |
| BLANCA | blanca | negra | `blanca` |
| AMARILLA | amarilla | negra | `amarilla` |
| ALERTA | amarilla | roja | `amarillo` |
| ROJA | roja | blanca | `roja` |
| VERDE | verde | blanca | `verde` |
| LAVANDA | lila claro | negra | `tintada` |
| INVERTIDA | negra con borde blanco | blanca | `invertida` |

**Sin caja** (el más común en las referencias):
| nombre | look | id |
|---|---|---|
| SOMBRA | blanca con sombra negra difusa — ⛔ SÓLO CARTEL (en eventual pasa a NUBE) | `sombra` |
| NUBE (C) | (25-10, = la de la REFERENCIA) halo negro puro, 1 gauss de la letra dilatada, corrido abajo-derecha: dilat. 0,145 · σ 0,105 · +0,047/+0,046 (× alto de letra), 2 capas → pico 0,84-0,86 y alcance 0,35 del alto; sin contorno. Vale en cartel, texto eventual y subtítulo (`shadow_style: "nube"`; el ESTÁNDAR del sub sigue siendo `silueta`) | `sombra --sombra nube` |
| NUBE SUAVE (D) | la misma nube al 72 % de negro | `sombra --sombra nube-suave` |
| CONTORNO | blanca con contorno negro — ⛔ SÓLO CARTEL (borde) | `contorno` |
| MAYÚSCULA | MAYÚS blanca, APRETADA, borde fino y sombra — ⛔ SÓLO CARTEL (borde) | `mayuscula` |

⛔⛔ **TEXTO EVENTUAL = SIN BORDE, con sombreado detrás (23-10, regla dura):** sólo NUBE (C) o NUBE SUAVE (D), mezclables en el mismo video; `texto_pantalla.py` da ROJO si un eventual (`--desde` > 0 o `--eventual`) usa CONTORNO, MAYÚSCULA o caja.
| RENGLÓN | un renglón por vez, entra con pop/sube | `renglon` (`textos_renglones.py`) |

**Variantes** (se suman al tipo):
- DOS LETRAS: sans en MAYÚS + 2.º renglón en SERIF cursiva, como en las referencias de CapCut y abmedia.
- PALABRA EN COLOR: el único color de acento del video.
- BAJADA: un renglón chico debajo (`--bajada`).
- FLECHA: «DÍA 1 → DÍA 30», todo en un mismo renglón.

**Reglas que valen para todos:**
- Un solo color de acento por video, cartel incluido; lo demás en blanco.
- La tipografía del cartel también VARÍA por video.

---

## C · TEXTO EVENTUAL (preset de énfasis; no es cartel)
Siempre en MAYÚS (salvo la MEZCLA A+B, «como el video», 02-11: renglón A en oración, palabra A dentro de un renglón B en MAYÚS, B en oración), con apertura y sin caja. Reemplaza al sub en ese instante. Se usa sólo si la animación del sub NO es KARAOKE ni K-BOLD.
`scripts/presets/presets_texto.py` (job `"presets"`): PREGUNTA `hook_pregunta_apilada` · REPITEN `todos_repiten` · KEYWORD `keyword_dos_niveles` · ATRIBUTO `atributos` · FANTASMA `palabra_fantasma` · CIFRA `cifra_cruza_cortes` · ESCALONADO `dos_carteles_escalonados` · ITEMS `enumeracion_items` · ESCALERA `nombre_producto` · CORO `coro_acumulado` · APILADA `lista_apilada` · DETRÁS `texto_detras_sujeto` · LUMINA (skill `/subtitulos-lumina`) · HOOKPOP (máx. 2 tramos).

---

⛔⛔ **(02-11) TEXTO DINÁMICO = TEXTO EVENTUAL. Tipografía:** **A** = lista cerrada de 54 en `EdicionClaude/fonts/EventualA/` (`decisiones/eventual_tipografia_a.json`), **UNA A por video** (todos sus textos dinámicos), varía en la tanda · **B** = Instrument Serif Italic · texto de una sola letra → SIEMPRE la A, nunca la B · mezcla A+B sólo en 2+ renglones (por renglón, o una palabra en la otra letra); en 1 renglón nada de B (31-10) · nunca DM Serif (01-11). Detalle: `reglas/SUBS-CARTELES-OVERLAYS.md` § TEXTO DINÁMICO. (Leandro 02-11)

## D · ESPACIOS — dónde va cada cosa
El cuadro se divide según la cabeza MEDIDA en cada pieza:

```
 0 ┌──────────────┐
   │   ARRIBA     │  ← cartel: CENTRO DEL HUECO (aire igual arriba y abajo; puede pisar el pelo, nunca la frente)
   ├── pelo ──────┤
   │   CABEZA     │  ← nada encima de cara, ojos ni frente
   ├── cuello ────┤
   │   ABAJO      │  ← sub PEGADO (30-35 px) · insert PEGADO al sub o al cuello (≈35 px)
1920└──────────────┘
```

| nombre para pedir | qué significa |
|---|---|
| ARRIBA | en el hueco entre el borde superior y el pelo, centrado en ese hueco |
| ABAJO PEGADO | debajo del cuello (o del sub), a ≈35 px; nunca al fondo del cuadro |
| LADO CON AIRE | el sub va del lado (arriba o abajo de la cabeza) donde hay más espacio; el otro queda libre para inserts y textos |
| CENTRO DEL HUECO | el cartel queda centrado entre el borde y el pelo |

**Regla de cercanía (22-10):** todo lo que se lee o se mira se APILA pegado a la cabeza: cartel → cabeza → sub → insert. Nunca queda un hueco grande en el medio (el caso de H46 ad9: insert al fondo, a ~400 px del mentón).
- Una sola zona de lectura por tramo (sub y destacados ≤150 px de centro a centro).
- PIP: el sub va centrado (x=540) y apoyado 30-35 px encima de la cabeza del PIP.
- Split: cada cabeza centrada en su mitad.
- Gráfico de 2 o más cajas y card de comentario: 4/5 del ancho (≈864 px).
- Medir el espacio: `scripts/verificar/espacio_libre.py` (bandas libres de cabeza+cuello).
- Insert pegado automático (`insert_recuadro.py --pegado`) y gate `insert_cerca`: en prueba en el PLAYGROUND.

---

## E · Movimiento del texto
**Entra / sale** (sub: `sub_entrada` / `sub_salida` · cartel: `--entrada/--salida` · presets: `entrada{tipo,ms}`):
- CORTE · FUNDIDO `fundido` · SUBE `sube` · BAJA `baja` · POP `pop` · DERECHA / IZQUIERDA
- CORTINA `revela` de presets · DESENFOQUE `Aparece`
- REBOTE `SPRING` · GIRO `HWSET` · RESPIRA `BREATH`
- TIPEO `typeon` (es una placa) · MARCADOR `captura_resaltada.py --barrido`

Cartel de apertura: entra con animación de salida, o con un respiro de 0,2-0,4 s antes de que entre el sub.

## F · Placas animadas (`remotion/src/Placas.tsx`, `"placas"`)
CONTADOR `contador` · COMPARA `comparacion` · OFERTA `lista` · TIEMPO `linea_tiempo` · TÍTULO `titulo` · PRODUCTO `producto` · BARRAS `barras` · CONTEO `conteo` · look AZUL = tema `robles` · DESENFOCADO = tema `videomm`.

## G · Insert (`edit/split.json` salvo aclaración)
- **Modos:** FULL `modo: full` · SPLIT `modo: split` · VENTANA `modo: insert` (`caja`) · FLOTANTE `insert_recuadro.py` / `insert_oido.py` · PIP `compose.json pips[]` · CROMA `pips[]` + `mask` · ROTATIVO `hook_pip_founder.py` · MARCO `marco_pip.py` · REDONDO `titulos_marca.py insert[]`
- **Listas, búsquedas y piezas fijas:** CASCADA `cascada_comentarios` · TEMARIO `captura_temario` · BUSCADOR `pantallas_typewriter` · SUBLINGUAL `sublingual/3d/` · PREFIJO / ENDCARD `prefijo_sufijo.json` · REHOOK `rehook_broll.py`
- **Cómo entra:** CORTE (default; los inserts van EN SECO) · LUZ / WHIP · ASIENTA `"apertura": 0.2` · CORTINA · POP · GOLPE `apertura_agresiva.py --imagen`

## H · Elementos (`scripts/componer/`)
COMENTARIO `pegar_comentario.py` / `card_comentario.py` · CARDS `cards_escalonadas.py` · RESEÑA `captura_resaltada.py` · STICKER `sticker_pregunta_ig.py` · CHAT `cartel_chat.py` · DÍA `rotulo_dia.py` · SEMANA `placas_color.py` · FLECHA `flecha_circulo.py` · LOGO / TÍTULOS `titulos_marca.py`.

## H2 · Recursos nuevos del MOTOR (23-10 noche; muestras `Downloads/MUESTRAS-RECURSOS/MUESTRA-MOTOR-*.mp4`)
Los tres: de vez en cuando; **nunca dos veces de la misma manera en la tanda**. Van sobre `edit/av_nosubs.mp4`, DESPUÉS de build/cards y ANTES de `zoom_tramos --aplicar`, subs y cartel (cada uno hace copia previa `av_nosubs_pre<…>.mp4`; un rebuild pisa av_nosubs -> re-correr los tres, en ese orden; con zoom ya aplicado se frenan: restaurar `av_nosubs_sin_zoom.mp4`). Ventana sobre A-ROLL, no sobre b-roll full.
- **DETRÁS** `texto_detras.py <edit/> <json>` — palabra o cifra gigante (≤8 car. por renglón, máx. 2 renglones) que entra cuando se DICE (t0 = onset −2 cuadros), sin fundido (sube 45 px recortada por su base en 4 cuadros), sale seco, sin borde. `"capa"`: **detras** (entre fondo y persona; la cabeza tapa como máximo el tercio de abajo de las letras) o **delante** (encima, en el hueco de arriba, centrada, sin tapar la cara, sombreado detrás). Contraste ≥ 4,5 medido (si no llega: otro tono o fondo oscurecido).
- **BYN** `byn_tramo.py <edit/> --tramo T0 T1` — el tramo exacto en blanco y negro (saturación 0 al cuadro, sin rampas, contraste ×1,06); el color vuelve SECO. Dos maneras (la herramienta no asume ninguna): **(a) CITA de lo malo** («te dijeron que no tiene arreglo») en B/N y el color vuelve con la refutación · **(b) ACLARACIÓN rápida** («pero antes tenés que saber algo»), con o sin texto eventual. No abusar.
- **DESENFOQUE** `desenfoque_tramo.py <edit/> --tramo T0 T1 [--sigma 7 --oscuro 0.66 --rampa 4]` — el a-roll se desenfoca y oscurece en 4 cuadros y se suelta seco; encima textos eventuales (cartel sin fondo `--desde/--hasta`; el sub se oculta solo en esa ventana, una sola lectura).

- **VENTANA QUE GIRA** (25-10, H65 ad5) `scripts/componer/ventana_gira.py` — FONDO del croma: tarjeta oscura que sale girando de detrás de la cabeza con dato en dorado + línea dorada; muestra `MUESTRAS-RECURSOS/MUESTRA-H65-VENTANA-GIRA.mp4`. Una vez por tanda.
- **CASCADA DE FOTOS** (25-10, H65 ad6) `scripts/componer/cascada_fotos.py` — 4 fotos-card caen escalonadas en el panel de arriba del split; muestra `MUESTRAS-RECURSOS/MUESTRA-H65-CASCADA-FOTOS.mp4`. Distinta de la cascada de comentarios.

## H3 · Recursos XCEPTION (17-11) — se piden con una CLAVE en `_edicion.json[adN]`; sin la clave la pieza sale igual
Todos opt-in; los entra `python editar.py <T> <pieza>` solo (traductor `scripts/comun/claves_xc.py`; flags en `scripts/_RECETAS.md` § CLAVES XC). **Énfasis = lo que se DICE:** cada uno se ancla a palabras textuales (`por`, «texto#n» si se repite); nunca por cadencia ni cuota. Muestra conjunta: `Downloads/MUESTRA-XC-INTEGRAL.mp4`.
- **ZOOM POR PALABRA** `zoom_palabra` — seco / progresivo / SEGUIR (sigue la cara, techo 1,3) en la palabra que lo justifica.
- **LETTERBOX LISO** `letterbox` — ventana 1:1 con cita arriba; fondo negro / blanco / desenfocado (rota entre piezas), barras SIN degradé; tramo por palabras `{por, hasta}`.
- **ENTRADA DEL CARTEL** `cartel_entrada` — pop · blur · blur_lento · sube_borde · asienta · desliza_blur (rota entre piezas).
- **TACHADO / SUBRAYADO** `tachado` / `subrayado` — mito→verdad: raya roja draw-on + reemplazo ×1,6; reemplaza al sub en su ventana.
- **KEYWORDS** `keywords` — color sólo en las palabras CLAVE que elige quien lee el guión (dolor, producto, cifra, remate).
- **CONTADOR** `contador` — cifra animada (rueda) con insignia/anillo; sólo cifras de /marcas.
- **STICKER / CHIP** `stickers` / `chips` — emoji en la palabra · píldora (promo, ubicación, marca, lower third).
- **COLLAGE** `collage` — 2-3 imágenes en TRIÁNGULO INVERTIDO, superpuestas apenas, la izquierda más alta, centrado en X, PEGADO bajo el sub (puede tapar el frasco un momento); ancho 22 % (mín 17, máx 35) → `reglas/BROLL.md` § COLLAGE.
- **BURBUJA DE CHAT** `cartel_chat` (tipo burbuja) — mensaje estilo iMessage = INSERT pegado a cabeza/cuello, 1 renglón.
- **SCRIPT EN 2.º RENGLÓN** `dinamico_script` — texto dinámico corrido: renglón 1 transcribe, renglón 2 en script ×2,2 con blur-in, sólo donde se pide.
- **APERTURA ENFOQUE** `apertura: "enfoque"` — focus-pull de 12 cuadros, texto nítido desde el cuadro 0.
- **TEXTO: tipeo, justificado, tracking, línea activa** — en `presets[]` (`entrada: {tipo: "tipeo"}`, `justificar`, `palabras_tracking`, `linea_activa`); tipeo vale también sobre la persona.
- **SUBS opt-in** `colores_zonas` (color por tramo) · `karaoke_escala` (palabra activa ×1,45).
- **KENBURNS** — insert de imagen 100→108 %: NO es clave de pieza, va en el spec de `insert_pantalla_completa.py` (`"kenburns": 1.08`).
- **FUENTES nuevas** (banco `fonts/` + `ratios_fuente.json`): Pinyon Script, Allura, Syncopate, Barlow Condensed, Fredoka, Nunito, Montserrat/Poppins Italic.

## I · Cuadro: apertura, transición, zoom
- **Apertura** (`fx_pass.py --apertura`): AGRESIVA (default) · SUAVE `estandar` · SIN `off`.
- **Transición:** CORTE (default) · WHIP `whip_espejo.py` · GOLPE `apertura_agresiva.py --en t`. La LUZ (`--every 1`) NO se usa salvo excepción (`reglas/TRANSICIONES-RITMO-SONIDO.md`).
- **Zoom** (`zoom_tramos.py`, `edit/zooms.json`): PROGRESIVO · UNZOOM `dir: out` · PUNCH `tipo: seco` · MANTENER · REENCUADRE `encuadres.json` · ESCALONES `escala_pass.py` · PUSH.

## J · Formatos
TALKING · DUALCAST · COMENTARIO · AUTORIDAD · DOCTOR (`/croma-pip`) · ANIMADO · CREMA · UNBOXING · DIVIDIDA · PIZARRA · FACELESS · MUDO · CHECKLIST · TIERLIST · VOXPOP · EGC · VO (`storyboard.json`) · FOUNDER · DINÁMICO · ROBLES · MARCO · ENUMERATIVO. Recetas del primer fragmento A-E: `reglas/FILOSOFIA-EDICION-RENOVADAS.md` §2.

## (no visual) Sonido
WHOOSH · DING · CLICK (`sfx_presets.py`) · AMBIENTE (`sonido_broll`) · PAUSA `pausa_sfx.py` · CAMA `sfx_cama.py` · MÚSICA `MUSIC/_CATALOGO.md`.

- **LETTERBOX** (25-10, H65 ad1) `letterbox.py <edit/> --ventana-y 430 --ventana-alto 1100 --cita "TEXTO" --fuente <ttf> [--zoom ...]` — ventana 1080x1100 con difuminado, barras negras, CITA fija en la barra de arriba, zoom sólo dentro de la ventana. Muestra: FOUNDER-H65-RENOVADA-10 ad1. Receta en _RECETAS.
- **SUB APILADO (LETTERBOX)** (25-10 noche) `sub_apilado.py <video_in> <video_out> --json spec.json` — 3-4 renglones por rol (A conector blanco · B verbo dorado · C matiz serif itálica blanca · D remate MAYÚS dorado), secos, nube, al costado, se vacía en cada corte de plano; reemplaza al sub y a los eventuales dentro del letterbox. Receta en _RECETAS.

## K · No existe todavía
GLITCH · SLIDE (b-roll) · RISER. Se pide como «armar X». (KENBURNS y CHIP ya existen: § H3, 17-11.)
