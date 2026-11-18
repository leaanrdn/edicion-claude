# Decisiones de Leandro sobre las MUESTRAS XC (17-11) — insumo de la consolidación

- P1 ENTRADAS: «me encantaron las 6» → las 6 aprobadas (pop, blur, blur_lento, sube_borde, asienta, desliza_blur); `cartel_entrada` se cablea y rota entre piezas (diversidad de textos 11-11).
- P-LB 1:1: «Las tres. Cada una es una variante» → negro / blanco / desenfocado, rotan; 1x1 default 2 renglones de titular (decisión coordinador).
- P6a: zooms alternados cada 0,7 s RECHAZADOS («spameaba») → zoom_palabra (anclas del guión). Regla TRANSICIONES § ZOOM = LO QUE SE DICE.
- P6b: «lo mismo que P6a» → seguir sin escalones por reloj; escalones en palabras (`saltos_en`).
- P2a: keywords 1 por bloque RECHAZADO («spameas») → sólo palabras CLAVE elegidas leyendo el guión. Regla SUBS § PALABRA DE COLOR.
- P4: «el tachado no va en seco, sino como el subrayado; y el segundo renglón también debe llevar apertura» → raya draw-on como subrayado + reemplazo con entrada P1.
- P8: «que el contador tenga animación en los números 30-60-90» → rodar con ease + asienta; cada valor cuando se DICE.
- Pendiente consolidación: tachado no debe tapar el producto/gotero (zonas no lo ve); zoom no debe acercar cabeza a cartel arriba.

## P5b v2 (17-11, Leandro: «Arregla el defecto y que el borroso dure un poquito mas») — HECHO
- `aperturas.json` enfoque: `cuadros` 8 → 12 (0,40 s; misma `forma`).
- fx_pass (viva + `_skill_copia`): `--base-sin-texto <av_nosubs.mp4>` → desenfoca sólo la base; el texto (render − base, máscara con erosión + 4 px) se pega nítido. Base que no coincide (máscara > 35 %) → aviso y desenfoca todo. Respaldos `_viejos/fx_pass.antes-p5b-texto-1711.py`.
- `editar.py` (paso fx): con «enfoque» pasa `--base-sin-texto edit/av_nosubs.mp4` solo.
- Tests: `test_enfoque_texto_nitido.py` (ROJO antes → VERDE) · `test_apertura_fx.py` lee los cuadros de la tabla; goldens 13/13 byte-iguales (falla vieja punch_v03 sigue, no es de esto).
- MUESTRA `Downloads/MUESTRA-XC-P5b-enfoque-v2.mp4`.

## Pendientes de consolidación que dejaron P12 · P7 · P2b (17-11)
- P2b: `editar.py` CLAVES_SUB_JOB sumar `colores_zonas`, `karaoke_escala` · `editar.reaplicar_mv_zonas` (~l.1562) desempaqueta 3 → zona de 4 [t0,t1,mv,x] pierde la x; x sin clamp a bordes · sincronizar `_skill_copia/edicion-aroll/subs.py` · `test_zonas` ya rojo antes (no es de esto).
- P7: `cartel_chat` no lo llama editar.py → clave nueva `cartel_chat:[{texto,tipo:"burbuja",desde,hasta,entrada?}]`; `--radio-pct` va dentro de `cartel[].opts`. Burbuja 2 renglones choca cabeza (y≤278 en H74-H76) → sólo 1 renglón; sin salida animada; desliza_blur 18 cuadros (redondeo P1).
- P12: D16 (tipeo sobre persona) pendiente de Leandro · remotion/render_ugc.py no dibuja tipeo/cursor · tracking +60 % Montserrat muy ancho · justificado con 2 palabras raro · cartel tipeado sale seco y caja crece.
- P9: D14 pendiente de Leandro (collage en BORDES vs regla «insert pegado a cuello/sub») · clave `collage:[{img,por,ancho?,rot?}]` + post_fx `overlay_card` · primer plano: achica hasta 10 % con aviso · sin fotos reales en recursos/ (emoji sobre fondo celeste) · empuje seco, sin solape ficha 37.
- P13: clave `dinamico_script:[{r2,por,r1?,fuente?}]` → `textos_renglones.py <T> <adN> --script --aplicar` (correr DESPUÉS de `textos`, que reescribe cartel/ocultar_sub) · r2 pisa el frasco (mismo hueco de zonas que P3/P4) · fallas viejas de textos: chequeo de ojos incluye cuadro de salida (rojo falso en cutaway), `tramos_de` no marca cutaways «full» de split.json, altura del sub del job ≠ master.ass (ad6 1130 vs 470).

## Respuestas de Leandro 17-11 (noche)
- D16 P12: «tambien sobre la persona» → el tipeo vale sobre b-roll Y sobre persona.
- P7: «si, me gusta. es un insert de mensaje» → la burbuja es un INSERT (de mensaje), no un cartel: se coloca con la regla de insert (cercanía § Insert PEGADO, intención 03-11), no con el 75 % de ancho del cartel. Radio de caja: sin respuesta → queda el de hoy.
- P9: «idealmente no en cualquier espacio, sino alrededor de algo… orden» → collage AGRUPADO en una zona alrededor de un elemento (como ref 37), nunca disperso en las 4 esquinas (ref 33). Asentado en reglas/BROLL.md § COLLAGE 17-11. MUESTRA de refs: Downloads/MUESTRA-XC-P9-referencias.mp4.

⛔⛔ (17-11, Leandro, precisión) «entre inserts imagen hacen un triangulo invertido entre sus puntas/lados y uno siempre superpuesto o siendo superpuesto apenas de otro» (ref 37, 9:16): el grupo forma un TRIÁNGULO INVERTIDO (dos arriba, izq y der; uno abajo al medio entre ellos) y cada insert se superpone APENAS al vecino (solape chico de esquina/lado), nunca separado con aire ni uno tapando a otro. No es un triángulo perfecto (Leandro 17-11: «la de la izquierda está un poco mas elevada que el de la derechaa»): el de arriba-izquierda va un poco MÁS ALTO que el de arriba-derecha (desnivel medido en la ref 37). El GRUPO va CENTRADO en X (Leandro 17-11: «si, pero el collage va centrado en X»): centro del triángulo en el centro horizontal del cuadro; si choca, se achica o baja, nunca se corre de costado.

⛔⛔ (17-11, Leandro, MUESTRA P9 v3 RECHAZADA por el espacio) FOCOS CERCA: cara, sub y collage/insert son los puntos donde el espectador reparte la atención → van CERCA entre sí, sin espacios grandes entre ellos ni en el encuadre. El collage va JUSTO DEBAJO DEL SUB aunque tape un momento el frasco: el gotero ya se ve en la mayor parte del video, no es algo nuevo (el producto ya visto NO empuja el insert lejos). Tamaño: ~17 % del ancho por imagen es el MÍNIMO; puede ser más grande, no es fijo. (Leandro 17-11: «no es apropiado en edición este uso del espacio. los circulos en rojo son las opciones focales en las que la persona diversifica la atención. preferible que estén cerca sin dejar espacios muy grandes entre sí y en el encuadre en general. lo más viable es ponerlos justo debajo del subtitulo aunque tape por un momento el frasco, total ese gotero Mentra ya se ve en la mayor parte del video… los inserts los hiciste bien en tamaño pero tambien se pueden hacer un poco más grandes, no es fijo pero ese si que es el mínimo.»)
