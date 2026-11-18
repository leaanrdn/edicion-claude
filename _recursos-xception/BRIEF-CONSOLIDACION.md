# Brief — CONSOLIDACIÓN XCEPTION (cableado en editar.py / prellenar) · 17-11

Los paquetes P1–P13 dejaron herramientas opt-in probadas, pero NINGUNA se llama sola desde `python editar.py <T> [pieza]`.
Tu tarea: cablear cada clave de `_edicion.json[adN]` a su herramienta, en el paso correcto del pipeline
(build → subs → cartel → fx; ver `RUNBOOK-EDITAR-ADN.md` y cómo entran hoy `palabras_estilo`, `cartel`, `mv_zonas`,
`apertura`/`fx`, `post_fx`/`overlay_card`). Copiá la forma de lo que ya existe; nunca un runner propio.

## Reglas duras (además de `_recursos-xception/BRIEF-HERRAMIENTA-COMUN.md`)
- Sin la clave → la pieza sale BYTE-IGUAL (test golden: `scripts/verificar/test_apertura_fx.py` goldens 13/13 + 1 pieza
  entregada re-armada `--desde subs --hasta fx` en %TEMP%, sin claves nuevas → ass y mp4 iguales).
- Test que falla ANTES, por clave (un solo `scripts/verificar/test_cableado_xc.py` está bien). Ya hecho y verde:
  `test_editar_claves_xc.py` (colores_zonas, karaoke_escala en CLAVES_SUB_JOB + mv_zonas de 4) — no lo rompas.
- Backup `scripts/_viejos/editar.antes-xc-consol-1711.py` YA EXISTE (es el de antes de mi cambio de P2b); el tuyo:
  `scripts/_viejos/editar.antes-xc-cableado-1711.py`. editar.py es LF.
- Énfasis = lo que se DICE (17-11): ninguna clave trae densidad/cadencia; todo con anclas `por` textuales.
- Pieza ENTREGADA = sólo lectura (copiá a %TEMP%). Sin commits. Python `-P`.

## Claves a cablear (qué herramienta, de qué informe; los docstrings de cada script tienen el detalle)
| clave `_edicion.json[adN]` | herramienta | paso | nota |
|---|---|---|---|
| `letterbox` (1:1, variante negro/blanco/desenfocado) | `scripts/componer/letterbox.py --difuminado 0` | composición | 3 variantes ROTAN entre piezas |
| `cartel_entrada` (pop/blur/blur_lento/sube_borde/asienta/desliza_blur) | `texto_pantalla.py --entrada` | cartel | rota entre piezas (diversidad 11-11) |
| `tachado` / `subrayado` | `scripts/componer/marca_texto.py` (`--entrada-reemplazo`, raya draw-on) | post cartel | no tapar producto (ver abajo) |
| `zooms` con `por` / tipo `seguir` (`saltos_en`) | `scripts/componer/zoom_palabra.py` / `zoom_tramos.py` | fx/zoom | ver fixes |
| `keywords` (palabras CLAVE) | `scripts/plan/keywords_auto.py` → `palabras_estilo` | después de sync, ANTES de subs.py | nunca automático por % |
| `contador` {valores,en_palabras,animar,entrada_numero,insignia,anillo,alfa} | `scripts/componer/contador_placa.py` | overlay | sólo cifras de /marcas |
| `kenburns` | `scripts/componer/kenburns_insert.py` | inserts | |
| `stickers` / `chips` | `emoji_sticker.py` / `chip_pildora.py` → `edit/stickers.json` + post_fx `overlay_card` | overlay | |
| `collage:[{img,por,ancho?,rot?}]` | `scripts/componer/collage_bordes.py --aplicar` (post_fx `overlay_card`) | overlay | comparte stickers.json (fusiona por `_por`) |
| `dinamico_script:[{r2,por,r1?,fuente?}]` | `textos_renglones.py <T> <adN> --script --aplicar` | antes de subs | correr DESPUÉS de `textos` (textos reescribe cartel/ocultar_sub) |
| `cartel_chat:[{texto,tipo:"burbuja",desde,hasta,entrada?}]` | `scripts/componer/cartel_chat.py --estilo burbuja` | overlay | 1 renglón (cabeza alta) |
| `presets[].entrada:{tipo:"tipeo"}`, `palabras_tracking`, `justificar`, `linea_activa`, `espaciado_palabras` | `presets_texto.py` (P12) | ya entra por presets → confirmar que pasa | |
| `apertura:"enfoque"` | YA cableado (fx_pass `--base-sin-texto`) | — | no tocar |
| `colores_zonas`, `karaoke_escala` | YA cableado (CLAVES_SUB_JOB) | — | no tocar |

## Fixes pendientes (decisiones/hallazgos de los agentes; arreglar en la función compartida)
1. Zonas no ven el PRODUCTO/gotero: tachado (P4), auto-ubicación de stickers (P3) y r2 de P13 lo pisan. P3 detectó la botella con YOLO bottle conf 0.35 → llevarlo a la medición compartida de zonas (`_cabeza_cuello.json` o la que corresponda) y que los consumidores lo eviten.
2. Zoom vs cartel ARRIBA: el zoom no debe acercar la cabeza al cartel superior.
3. zoom_palabra (de P6b): `#n` en `saltos_en`; rechazar deriva/saltos por reloj; `F_SEGUIR` vs techo 1.3.
4. `ocultar_sub_huerfano` debe contar `overlay_card`.
5. `variedad_tanda.real_de_pieza` debe leer `apertura`.
6. `parche_ventana.py`: fallback de enfoque.
7. Resolución de anclas (texto → timeline, `#n`, ERROR con parecidas, aviso de pegadas) duplicada en emoji_sticker / zoom_palabra / textos_renglones / collage → mover a `scripts/comun/anclas.py` y que todos la importen (golden de cada test existente igual).
8. `subs.py` mv_zonas de 4: la x no se limita a los bordes → clamp para que el renglón entre en 0–1080.
9. `textos_renglones`: (a) chequeo de ojos incluye el cuadro de salida → rojo falso cuando el tramo termina en cutaway; (b) `tramos_de` no marca cutaways «full» de split.json; (c) altura del sub del job ≠ master.ass (H74 ad6: 1130 vs 470) → usar la del master.ass como hizo P13.

## Tests que deben quedar verdes al final
Todos los `scripts/verificar/test_*.py` que tocaste o que tocan lo mismo, en especial: test_entradas_texto, test_texto_layout,
test_cartel_variantes, test_subs_opt_in, test_stickers_chips, test_collage_bordes, test_dinamico_script, test_marca_texto,
test_zoom_seguir, test_contador_rodar, test_contador_generico, test_enfoque_texto_nitido, test_apertura_fx, test_editar_claves_xc.
Fallas viejas conocidas (no son tuyas, dejalas como están y nombralas): test_zonas (3, «no hay video base sin insert»),
test_apertura_fx «fx_pass punch_v03 sale».

## Prueba integral
Copia de una pieza H77 entregada en %TEMP% con TODAS las claves prendidas (2-3 anclas leyendo lo que dice, no más) →
`editar.py` completo → `cierre_pieza.py` verde en texto_vs_cara_final, cartel_contraste, aroll_escala, sub_vs_cabeza_pip,
costura_degrade. Esa salida = `Downloads/MUESTRA-XC-INTEGRAL.mp4` codificada para celular (h264 main 4.0, yuv420p,
720×1280, +faststart, aac). Mirá cuadros vos.

## Informe (≤ 30 líneas)
Por clave: dónde entra, test antes/después. Fixes hechos/no hechos. Golden. Prueba integral y gates. Lo que roza una regla.
Además, el bloque de texto listo para `scripts/_RECETAS.md` (flags de cada herramienta nueva) en un archivo aparte
`_recursos-xception/RECETAS-XC-PARA-PEGAR.md` (no edites _RECETAS.md: lo pego yo).
