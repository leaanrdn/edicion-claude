# Verdad de prueba de las referencias

Auditoría a ojo (02-10, agentes Sonnet sobre cuadros) de las 7 referencias de R68, pasada a JSON para medir al
sistema automático. Fuente: `Downloads/R68/_referencias/_auditoria/jj1..jj7.md` (copiados acá como `R68-jjN.md`, que
mandan en caso de duda) + `_AUDITORIA-02-10.md` + `_musica.json`. Videos: `referencias/verdad/R68-jjN.mp4`.
Medir: `python scripts/verificar/sistema_vs_auditoria.py --carpetas <dir_sistema> analisis/verdad-referencias`.
Puntaje base del sistema al 02-10: `_base-02-10/` (JSON del sistema + `_puntaje.json`).

## Esquema (`R68-jjN.json`)
`ref`, `dur_s` (ffprobe), `auditado_hasta_s` (null = todo; jj1 sólo 68 s), `planos[]` contiguos:
`t0,t1` · `quien` aroll (persona principal que habla SOLA en cuadro) / broll / placa · `composicion` full / split_h
(costura horizontal) / split_v / insert (recuadro sobre el a-roll) / pip (persona recortada chica sobre imagen full) /
apilado · `costura` (fracción) · `caja` [x0,y0,x1,y1] · `medio` video/foto · `bn` · `tipo_imagen` · `desc`.
Más: `transiciones[]` (todo lo que NO es corte seco), `cortes_falsos_scene[]`, `overlays[]`, `subtitulo`, `musica`,
`estructura`, `no_determinado[]`. `null` = la auditoría no lo determina (no se adivinó).

## Convenciones que NO están en las auditorías (decisiones de conversión)
- `quien`: split, insert y pip cuentan como `broll` (aroll = la persona sola en cuadro). Planos sin voz con persona = broll.
- `tipo_imagen`: `3d` = cualquier render 3D (realista, médico, pixar); `2d` = ilustración animada; `medica` no se usó.
- Los elementos que la auditoría llama texto del propio subtítulo (jj2 «día 0/7/20») no son overlays. Los rótulos de jj7 se
  modelaron como `subtitulo` (hay=true, altura_fija=false), no como overlays.
- Lo que viene DENTRO de la imagen (cerebros rojos/verdes de jj3, textos de las placas) no es overlay.

## Convenciones de Leandro (02-10 tarde) — mandan sobre lo anterior; detalle en `reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia
✅ APLICADO (02-10, `scripts/verificar/migrar_verdad.py`): R68 y R69 (R69 sólo reglas mecánicas de texto, `[REVISAR]` lo no decidible) están en
el ESQUEMA v2 (`scripts/comun/esquema_referencia.py`: `tipo_imagen` habla_a_camara · persona · manos · producto · render_3d(+`estilo`) ·
ilustracion_2d · placa; `medio` foto/video/animada; orientación frente/perfil/no_mira_a_camara; `plano.apertura`/`salida`
seco/desenfoque/zoom/fundido/deslizamiento; `transiciones[]` sólo luz/barra_luz/disolvencia; `plano.texto_insert`; campo opcional `toma`
selfie/selfie_espejo/pov). Originales v1 en `_v1/`; cada cambio (ref, plano, campo, de → a, regla) en `_migracion.md`.
**Criterio (Leandro 02-10, tras ver los videos): si el efecto modifica los DOS planos es una transición; si sólo modifica el que entra
(o el que sale), es la apertura (o la salida) de ESE plano.** Confirmado: jj3 22,0 y 118,7 = disolvencia entre clips (quedan en
`transiciones`); jj2 0,67-0,97 = desenfoque del 2º b-roll = `apertura: desenfoque` del plano que entra, sin transición.
`pov` SÍ es un tipo (Leandro 02-10: «quedan como POV»): sólo pasan a `manos` los planos de SÓLO manos (sin cara, manos = objeto principal);
un POV que no es sólo manos (jj3 22,0 celular en la cama, 58,87, 60,97…) queda `pov`. Selfie/selfie_espejo → `persona` + `toma` (confirmado).
Lo que el texto no decide (R69: `otro`, tipos inválidos) lo resuelve `scripts/verificar/juez_verdad_local.py` (Qwen3-VL 8B local, validado antes
en R68; `_juez/`); cada valor así lleva `fuente: juez_local_qwen3vl` y `confianza`.
El comparador (`sistema_vs_auditoria.py`) normaliza con `esquema_referencia.normalizar` las salidas con vocabulario viejo; R69 no se puntúa
salvo `--incluir-control`.
1. Plano de sólo manos: `tipo_imagen` = `manos` y `desc` = «close-up manos de persona <acción>» (objeto principal + acción). Hoy
   esos planos están repartidos entre persona_muda / pov / producto: se unifican.
2. Imagen rara / de IA: `3d` («render 3d»). `otro` deja de usarse.
3. Render 3D con personajes: `3d` («render 3d ultrarrealista»); un analista que dice «persona» falla.
4. Orientación: `perfil` o `no mira a cámara`. `diagonal` no existe (un analista que mide «diagonal» = «no mira a cámara»).
5. Endcard/placa a pantalla completa con cosas que entran: `medio` = `animada` (fondo quieto; se mueven textos + producto).
   Caso: jj3 143,87-144,59 (estaba `foto`; los medidores decían `video`).
6. Texto dentro de un insert que entra y sale con él (±0,3 s) = texto DEL insert (`texto_insert` en el plano), no `overlays[]`.
   Caso: jj6 23,7-25,67 «Células Dañadas / Reparadas» → salen de `overlays`.
7. jj3 139,8-143,87: NO hay sello «30 DIAS» (Leandro lo miró: «b-roll video producto, fondo blanco, gira sobre su eje») → sale de
   `overlays`. Regla: no se anota un cartel que no se ve a simple vista.
Resueltos (Leandro vio los videos): caso 07 = disolvencia en jj3 22,0 (y 118,7); caso 09 = desenfoque del 2º b-roll en jj2 (apertura, no transición).
Método: `scripts/verificar/discrepancias_verdad.py` → `_discrepancias/R68.md` + cuadros en `Downloads/MUESTRA-disputas-R68/`.

## Fusión y segunda lectura (02-10)
`scripts/verificar/fusionar_pasos.py` -> `_paso-ABC/` (piloto + A subtitulo/overlays + B transiciones + C planos/musica, con
`_puntaje.json`). `scripts/verificar/segunda_lectura.py` (python de `.venv-voz`) -> `_paso-ABC2/`: UNA llamada con imágenes por
referencia (Gemini 3.8 flash, temperatura 0, caché en `_cache/`) que clasifica candidatos a transición (tira de cuadros con el
tiempo quemado) y overlays del OCR (cuadro con caja roja). `_paso-ABC2-gemma/` = misma corrida con Gemma 4 (peor).
El comparador suma `overlays_P` (precisión de overlays, 1 a 1; sólo los que empiezan antes de `auditado_hasta_s`).

## Paso B — transiciones deterministas (02-10)
`scripts/verificar/transiciones_video.py <video> --planos _piloto-gemini/R68-jjN.json --out _paso-B/R68-jjN.json` pisa
`transiciones` y `cortes_falsos_scene` del piloto (ffmpeg+numpy, 34 s los 7 videos). Umbrales afinados SOBRE R68 (R69 sin tocar).
Resultado: trans P 5/5, R 5/7, tipo 5/7, cortes 98 % sin cambio. Lo que no ve: las 2 DISOLVENCIAS de jj3 (22,0 y 118,7),
entre renders 3D oscuros: la mezcla lineal A→B y la rampa de diferencia no se separan del movimiento suave (todo umbral que
las ve mete falsos positivos en jj1/jj2/jj6). Un luz-en-cuadro con salto de exposición (jj6 4,6 s) NO es luz: se exige pico por encima de antes Y después.
