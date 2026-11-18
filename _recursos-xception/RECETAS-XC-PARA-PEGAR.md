# Bloque para `scripts/_RECETAS.md` — XC consolidación (cableado) · 17-11

> Pegar tal cual (formato de `_RECETAS.md`: `### script` · ruta · `- uso:`). Índice: sumar `anclas · chip_pildora · claves_xc ·
> collage_bordes · emoji_sticker · keywords_auto · marca_texto · zoom_palabra` (las demás ya están).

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
