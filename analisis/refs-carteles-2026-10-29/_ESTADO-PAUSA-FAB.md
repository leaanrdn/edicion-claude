# ESTADO DE PAUSA — muestras FABRICADAS de refs de carteles (agente a824a241567f62e61 · 29-10 20:06)

PAUSA de Leandro 19:57 («pausa y guarda lo que tiene el agente de muestras»: entran los editores de H66 R2, RAM 85 %). Se retoma con «seguí renders».
Ningún proceso propio vivo: todo corrió en primer plano (último render 18:58, última prueba en seco 19:53); verificado 20:06, ningún python/ffmpeg con `fab_` en la línea de comando. Nada commiteado.
Reloj del pedido: arranque 17:45:43; renders frenados desde 19:0x (RAM para H66 R3) y pausa total desde 19:57 → el informe final da minutos POR PROCESO.

## Hecho (en disco)

| qué | dónde |
|---|---|
| Motor: ffmpeg en streaming → numpy, sprites premultiplicados, sombra «nube»/fuerte (caché por `id(sprite)`), sub de la casa, marco de selección, vidrio, contraste WCAG medido (peor por margen) | `scripts/componer/fab_motor.py` (1113 l.) |
| CLI: `--lista` · `--todas` · `--parte P\|A\|B` · `--out-dir` · `--preview` · `--saltear-hechas` · `--probar` (en seco) · `--max-espera` 30 · `--sin-esperar` | `scripts/componer/fab_recursos.py` (100 l.) |
| Recetas parte P (P1-P6) + parte A (A1-A25 y choques C1-C5) = 36, todas probadas EN SECO | `scripts/componer/fab_recetas_a.py` (898 l.) |
| Recetas B1 = 9 → v21: PLACA-DUO · VENTANA-FONDO · SPLIT-BANDA · v22: NUMERO-DE-PASO · NOTIFICACION · CARRUSEL · CHIP-DE-PRECIO · LISTA-DE-VIDRIO · FUNDIDO-BORROSO; probadas EN SECO 19:53 | `scripts/componer/fab_recetas_b.py` (483 l., termina en `# ── FIN PARTE B1 ──`) |
| 5 muestras renderizadas 18:54-18:58: P1 (vieja, no se usa ni se borra) · P2 · P3 · P4 · P5 | originales + `_fab_resultados.json` en `C:\Users\user\AppData\Local\Temp\claude\c--Users-user-Downloads-EdicionClaude\3d35b551-cef7-4e63-a7a3-f8969249b31e\scratchpad\fab\out\` · copias con sonido en `C:\Users\user\Downloads\_PREVIEW\MUESTRA-FAB-*.mp4` |
| Índice para Leandro (P1-P6, A1-A25, C1-C5, PARTE B) | `C:\Users\user\Downloads\MUESTRAS-FAB-REFS-CARTELES.md` |
| Imprevistos | 4 filas «(29-10, AGENTE fabricar-muestras)» al final de `IMPREVISTOS.md` |

Contraste (ratio / umbral) y render medidos: P1 EVENTUAL-APILADO sub 4,76/3,0 · clave 7,94/4,5 · 9,7 s — P2 SUB-DOS-PESOS 4,35/3,0 · 8,6 s — P3 SUB-KEYWORD 5,68/4,5 · 8,1 s — P4 SUB-DESENFOQUE 4,76/3,0 · 8,0 s — P5 CAJA-SELECCION sub 5,10/3,0 · eventual 5,87/4,5 · 7,4 s. Render ≈ 1,2-1,4 s por s de clip.
En seco B1 (ms/cuadro): PLACA-DUO 18,2 · VENTANA-FONDO 25,0 · SPLIT-BANDA 8,6 · NUMERO-DE-PASO 7,7 · NOTIFICACION 9,5 · CARRUSEL 17,8 · CHIP-DE-PRECIO 71,3 · LISTA-DE-VIDRIO 11,4 · FUNDIDO-BORROSO 10,1.

## A medio hacer

- `fab_recetas_b.py`: B2 (v23) y B3 (imágenes + C6-C8) se agregan DEBAJO del centinela `# ── FIN PARTE B1 ──`. Sus diseños están SÓLO acá (abajo).
- `_poner_mov` (en `fab_recetas_b.py`) centra la CAJA del sprite: antes de usarlo con textos que escalan o giran, sumarle `tinta=True` (pivote en el centro de la tinta). Lo necesita TITULO-CINETICO-GLOW.
- Falta la constante `CORAL_CLARO = #FF8A80` (Pacifico coral sobre la persona) para SUBRAYADO-MANUSCRITA.
- El campo `tipo` de B1 dice 'nuevo' en las 9; el índice pone «parecido» en PLACA-DUO, SPLIT-BANDA, LISTA-DE-VIDRIO y FUNDIDO-BORROSO → igualar el código al índice.

## Falta (en este orden)

1. ✅ (29-10 20:5x, otro agente HERRAMIENTA) P6 `SUB-2DO-RENGLON` REHECHA (A = v17 entera · B = nuestro sub) y renderizada, más la muestra de choque `H66-R3-AD6-LETTERBOX` (base en `Downloads/MUESTRAS-FAB/_bases/h66r3-ad6/`); out-dir `Downloads/MUESTRAS-FAB`.
2. Render A1-A25 + C1-C5 (30 clips; estimado ≈ 5-6 min de render puro).
3. Render B1 (9 clips).
4. Escribir B2 (16) + B3 (5 + C6-C8) → `--probar` → render. TARJETA-ANCLADA con tope de 30 min.
5. Índice: cada ⏳ → ✅ con su contraste (de `_fab_resultados.json`) + «costo por recurso» (ms/cuadro y s de render); filas de B2/B3.
6. Docs que pide el brief: `scripts/_RECETAS-MANUAL.md` y `TOOLING.md` → los `fab_*` y sus flags (`--probar`), `largo` de los SFX, `txt=` de `sub_casa`, los helpers de B (`_capa` · `_poner_mov` · `_icono` · `_cursor` · `_tenir_fondo` · `_fondo_radial` · `_fase_fb`), las fuentes `fonts/DMSerifDisplay` · `fonts/Pacifico` · `fonts/Fraunces`, `recursos/emoji3d/`, y lo que falte de herramienta (p. ej. tracker para TARJETA ANCLADA).
7. Informe final a `main` ≤ 8 renglones, con minutos por proceso.

## Comandos para retomar (Git Bash, desde `C:\Users\user\Downloads\EdicionClaude`)

```bash
OUT="C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/3d35b551-cef7-4e63-a7a3-f8969249b31e/scratchpad/fab/out"
# si el scratchpad se borró: OUT="C:/Users/user/Downloads/MUESTRAS-FAB" (las copias de _PREVIEW/ siguen; el contraste de P1-P5 está arriba)
python scripts/estado/quien_frena.py && ./.venv-voz/Scripts/python.exe scripts/componer/fab_recursos.py SUB-2DO-RENGLON --preview --out-dir "$OUT"
python scripts/estado/quien_frena.py && ./.venv-voz/Scripts/python.exe scripts/componer/fab_recursos.py --todas --parte A --preview --saltear-hechas --out-dir "$OUT"
python scripts/estado/quien_frena.py && ./.venv-voz/Scripts/python.exe scripts/componer/fab_recursos.py --todas --parte B --preview --saltear-hechas --out-dir "$OUT"
./.venv-voz/Scripts/python.exe scripts/componer/fab_recursos.py --probar --todas --parte B    # en seco, tras escribir B2/B3
```

`quien_frena.py` sale 1 con commit de RAM ≥ 85 % → no se renderiza. `fab_recursos.py` además espera la RAM hasta `--max-espera` (30 min) y sale 3 si no baja (deja «sin render: RAM alta» en el json). P6 es parte P; los choques C1-C5 son parte A.

## Imprevistos sin asentar

Ninguno (los 4 de hoy ya están en `IMPREVISTOS.md`).

## Datos para escribir B2/B3 (para no re-medir)

- Pelo (tope): ad6 496 · ad5 498 · ad3 480 · ad1 470 (`PELO` en `fab_recetas_a.py`; ad1 sin matte). Cuello: ad6 1212 · ad5 1202 · ad3 1192 · ad1 1208. `sub_top` = cuello + 32.
- Tiempos (s; «-x» = termina en x):
  - ad1: clientes 0,68-1,16 · Tinnitus -1,80 · nos -2,06 · mandó -2,28 · un -2,44 · audio -2,62 · de -3,02 · 10 -3,24 · segundos -3,76 · No 3,98 · escuchaba -4,98 · nada -5,44 · Era 5,606 · su -5,966 · pieza -6,206 · la -6,406 · noche -6,646 · y -6,946 · nos -7,166 · dijo -7,306 · que -7,526 · por -7,906 · primera -8,146 · vez -8,426 · en -8,846 · años -9,326 · no -9,606 · escuchaba -9,906 · el -10,086 · pitido -10,486 · en -10,706 · el -10,826 · oído -11,106
  - ad3: Si 0 · para 0,36 · vos 0,60 · el 0,82 · silencio 1,08-1,50 · es -1,62 · lo -1,76 · peor -2,00 · del -2,18 · día -2,54 · porque 2,86 · ahí 3,00 · es 3,18 · cuando 3,36 · más 3,60 · suena 3,88 · el 4,10 · pitido 4,28-4,54 · en -4,64 · el -4,76 · oído -5,17 · escucha 5,30 · esto 5,66-5,84
  - ad5: Si 0 · sos 0,26 · mayor 0,44-0,76 · de -1,08 · 55 -1,68 · y -2,12 · ya -2,60 · ni -2,78 · te -2,98 · acordás -3,32 · cómo -3,54 · suena -3,80 · el -3,96 · silencio -4,42 · sin -4,62 · ese -4,86 · pitido -5,24 · en -5,36 · el -5,48 · oído -5,91 · quédate 6,14-6,44
  - ad6: Hay 0 · más 0,34 · de 0,54 · 5000 0,90 · personas 1,32 · en 1,84 · Argentina 1,96 · con 2,44 · tinnitus 2,72 · que 3,12 · están 3,34 · volviendo 3,50 · a 4,08 · escuchar 4,30 · el 4,62 · silencio 4,76-5,27 · y -5,60 · muchas -5,96
- Colores: los de `fab_recetas_b.py`. Coral #ED6964 sobre crema ≈ 2,5:1 → en crema va `CORAL_OSC` #C93A34. Cuadros a 30 fps («c» = cuadro).

## Diseños de B2 (v23) — a escribir

1. **TITULO-CINETICO-GLOW** (ad6 0-3,4; sin sub hasta 3,12 + 3 c). Pila 1: «HAY MÁS DE» anton 76 blanco palabra por palabra (0 · 0,34 · 0,54; fundido 3 c) / «5000» coral ×2,2 en 0,90 (entra ×2 → 1, op ,35 → 1, blur 10 → 0 en 6 c, halo coral) / «PERSONAS» 1,32. Pila 2: «EN ARGENTINA CON» (1,84 · 1,96 · 2,44) / «TINNITUS» coral 2,72. Renglones con gap 14, tope en `sub_top`, sombra fuerte. WHIP-OUT a la izquierda en 3 c en 1,84 y en 3,12 (dx 120/420/900 · blur_x 20/40/60 · op 1/,8/,4) + Fast Whoosh 10 suave. Necesita `_poner_mov(tinta=True)`.
2. **APILADO-CON-PANEL** (ad6 1,6-5,6, alfa). Panel crema #EFE6DE en y 0-690 DETRÁS de la persona (`_capa(..., detras=True)`) con una mancha coral que se mueve; SIN bajar el a-roll. Texto arriba de la cabeza (y 60-460): negro anton + clave `CORAL_OSC` con halo BLANCO. Bloque 1: «EN ARGENTINA» / «CON TINNITUS» (2,44 / 2,72). Bloque 2 desde 3,12: «QUE ESTÁN VOLVIENDO» / «A ESCUCHAR» (4,08) / «EL SILENCIO» clave (4,62). Palabras por máscara desde abajo en 5 c (`poner_texto_banda`); la clave escala 1,3 → 1, sube 30 px, fundido 5 c. Entra por corte en 1,84; sale hacia arriba en 6 c en 5,27. Sin sub mientras está.
3. **PASO-LATERAL** (ad1 2,0-7,0; variantes A = como la ref, x 20-303, y ≈ 750 · B = centrado en `arriba(c)`). Rótulo anton 66 blanco, sombra fuerte: «EL AUDIO» (2,44) y, tras un zoom seco ×1,12 en 5,606, «SU PIEZA» (+3 c). Entrada: sube 700 px (A) / 120 px (B) con desenfoque 14 → 0 y fundido, ease-out 11 c; queda fijo; sale con el corte. El sub sigue.
4. **VENTANA-APP-ACTUADA** (ad1 1,8-5,6). Chat crema #F4ECE4 880×380 (x 100-980, y 44-424), barra de 56 px con 3 puntos + «Chat · Cliente». Burbuja con pop en 2,44: avatar «C», play coral, ONDA PLANA de barritas, «0:10». Puntero negro con borde blanco (`sombra_de` dil 3, blanco): entra 2,62, llega al play 3,02, clic 3,10 (Computer Mouse Click; escala ,85 por 2 c) → el play pasa a pausa; el progreso coral avanza hasta 5,44; contador 0:00 → 0:02. Entra con fundido de 6 c en 2,06; sale hacia arriba con fundido en 5,44. Letra de UI chica (se lee el gesto). Distinta de A7.
5. **TARJETA-ANCLADA** simple (ad5 4,5-6,4, alfa). Tarjeta `CORAL_OSC` 250×300, r 30, con miniatura del b-roll oreja-porcelana (`poner_tarjeta_video` 210×160) + emoji oreja, a la DERECHA de la cabeza. Caja de la cabeza tomada del matte (filas top..top+320, cada 4 px), suavizada con EMA α ,35 en `c.estado`. Pop en 4,86; fundido de 4 c en 5,91; sin texto. Tope 30 min; si no sale: «falta herramienta: tracker de objetos (CSRT/SAM2) + puntos de anclaje».
6. **TARJETAS-ABANICO** (ad3 2,86-4,8). 3 b-rolls (sala-apaga · sala-blanca · hilo-rojo) de 230×340 con borde blanco 4, pegados bajo el sub (cy ≈ 1490). Una card chica ×,6 → abanico en 9 c (±250 px, ±14°, sobrepaso). Corte en 4,54.
7. **ICONOS-EN-LA-MESA** (ad5 3,4-6,4; va en lugar de la MASCOTA de la ref). Emoji silencio · campana · oreja de 200 px + números 1·2·3 (mont-black 56) bajo el sub (y ≈ 1320-1520). Nacen en (540, 1900) a ×0,1 y viajan con sobrepaso en 8 c, uno cada 7 c desde 3,96. Fundido de 4 c en 5,91.
8. **CHIP-CONECTOR** (ad1 0,3-2,6). Chip blanco r 40 (x 80-480, y 124-400) con el LOGO MENTRA; entra por máscara desde abajo (6 c) con giro 15° → 5° → 0. En 0,68 una línea coral bezier del chip hasta arriba de la cabeza, con un punto al final, dibujada en 12 c. Corte en 2,44.
9. **TELEFONO-LISTA-ACTIVA** (ad3 0,6-5,4, alfa). Teléfono negro 268×560, r 44, pantalla = b-roll sala-blanca + isla, en x 152-420, y 92-652, DETRÁS de la cabeza. Píldoras en x 450-950, y 110-444 (4 × 70 px, inter-bold 34): EL SILENCIO 1,08 · LO PEOR DEL DÍA 1,62 · EL PITIDO 4,10 · EN EL OÍDO 4,64 (+2 c). La activa: `CORAL_OSC` con texto blanco; el resto, blancas con texto oscuro. El teléfono baja en 8 c; fundido de 4 c en 5,30. El sub sigue.
10. **MUESTRAS-DE-COLOR** (ad5 3,4-6,4, alfa). 5 muestras tipo Pantone de 150×240 (color arriba + hex en inter-semi 24); los colores salen del propio video (k-means, medido). x 125-955, y 272-512, detrás de la cabeza. Caen girando 25° → 0 con sobrepaso, una cada 4 c desde 3,96. Fundido en 5,91.
11. **CARPETA-QUE-TRAGA** (ad6 3,1-6,2, alfa). Emoji carpeta de 240 px que sube desde detrás de la cabeza (x 380-700, y 384-624) en 3,12. 3 tarjetas con emoji (oreja · parlante_mudo · silencio) vuelan girando en 3,50 / 4,08 / 4,62 y entran (se dibujan antes que la carpeta). La carpeta baja en 5,27.
12. **PILA-ICONO-TEXTO** (ad1 5,4-9,6; sin sub). Emoji a la izquierda (x 140-440: luna → durmiendo) y texto a la derecha (x 470-1000, alineado a la izquierda, bajo el mentón). Pila 1: «ERA SU PIEZA» mont-xb 46 por máscara / «A LA NOCHE» anton 120 con rebote / «Y NOS DIJO» en píldora delineada (choque: caja). Pila 2 (7,526): «POR PRIMERA VEZ» / «EN AÑOS» grande. Un renglón cada ≈ 10 c, en su palabra. Sale deslizando a la derecha con fundido de 5 c. Sombra fuerte.
13. **CAJA-CTA** (ad3 4,2-6,0). En 4,64 asoma una barra (90 px → caja en 9 c); la caja sube a x 120-952, y 1300-1536: marco coral de 6 px + campo blanco + halo blanco. En 5,30 «ESCUCHA ESTO» (mont-black 64, `TINTA`) se tipea con cursor I; el sub se va en 5,30. Sale hacia abajo con fundido en 5,90. Parecido a CTA_ACTUADO.
14. **SUBRAYADO-MANUSCRITA** (ad5 3,6-6,2). «silencio» en Pacifico `CORAL_CLARO` en el lugar del sub; se revela de izquierda a derecha en 6 c desde 3,73 (7 c antes de la palabra), recortando el sprite Y su sombra; el contraste se mide recién completo. Raya coral de +5 a +11 c; también bajo «EN EL OÍDO» (5,24).
15. **TILES-ACTIVOS** (ad5 3,6-6,2). 3 tiles de 240×240, r 36, blancos con borde coral de 5 px, en x 150-930, y 180-420: 01 SILENCIO · 02 PITIDO · 03 OÍDO (inter-bold 26). Ícono de línea (`_icono`: onda · campana · oreja) dibujado en 12 c desde 3,80. El activo pasa a `CORAL_OSC` con halo en 3,96 / 4,86 / 5,48. Fundido de 6 c en 5,91 (sin la luz de la ref).
16. **ARBOL-DE-CARPETAS** (ad3 0,6-3,2). Ventana crema «Carpetas» en x 100-980, y 44-440. Carpeta raíz + línea coral y 3 ramas que se dibujan; carpetas con pop y sobrepaso: 01 EL SILENCIO 0,82 · 02 LO PEOR 1,62 · 03 DEL DÍA 2,00 (inter-bold 34, `TINTA`). Insignia «3» en 2,30; corte en 2,86.

No se fabrican de v23: MASCOTA (personaje de otra marca) · DESENFOQUE full ↔ apilado (ya lo hace `desenfoque_tramo.py`). El WHIP-OUT va dentro de la 1.

## Diseños de B3 (imágenes + choques) — a escribir

- **CURVA-DETRAS** (i5; ad6 0,4-3,4, alfa). Vidrio 810×480, r 86, en y 104-584, detrás de la persona. Curva azul #4FAFEF con un punto + punteada clara + ejes grises, SIN cifras. Título: serif-it chico + sans 60 con palabras del audio.
- **PARRAFO-JUSTIFICADO** (i3; ad1 5,4-9,4). Título MAYÚS bold 43 (palabras del audio) + párrafo Regular 39 justificado a 810 px, #F9F7EF, arriba de la cabeza. Párrafo verbatim: «Era su pieza a la noche y nos dijo que por primera vez en años no escuchaba el pitido en el oído». Sin sub mientras está.
- **PILA-IGUALADA** (i1; ad5 0,3-4,45). Cartel arriba, alineado a la derecha (borde ≈ 945): «MAYOR DE 55» (mayúscula de 98 px, ancho 783) / «NI TE ACORDÁS CÓMO SUENA» (63 px, ancho 810) / «el silencio» serif-it #F4E3BF, colgado. Base a base 73 / 53. El sub sigue.
- **CHIPS-VISTAS** (i2; ad6 ≈ 0,6-3,4). 3 chips de 224×70 con palabras del audio (5000 personas · Argentina · tinnitus; NADA de cifras de vistas inventadas), 53 px arriba de un cartel blanco de 55 px con sombra (0, +8).
- **NEGRA-AMARILLA** (i4; ad3 0-2,6, corta). Caja #110E11 de 810×212, r 40, arriba de la cabeza; mayúscula de 70 px: renglón 1 blanco / renglón 2 #FCE60E «es lo peor del día». OJO ≤22 car. por renglón en oración: «Si para vos el silencio» tiene 24 → «Para vos el silencio» (20).
- **C6 TEXTO-LEJOS-DEL-MENTON** (ad5 0-3,4). A = el sub con su tope en mentón + 380 · B = pegado al cuello.
- **C7 TEXTO-QUE-CRUZA-UN-CORTE** (ad1 5,4-7,8). A = el texto eventual «A LA NOCHE» sigue a través del corte al b-roll oreja-almohada (6,206-7,526) · B = sale con el corte.
- **C8 MAS-DE-5S-SIN-LA-PERSONA** (ad1 3,6-9,8, con el sub). A = graba-audio 3,98-4,98 · oreja-almohada -6,21 · agarra-celular -7,53 · `BANCO_INSOMNIO` -8,43 · oreja-porcelana (de ad5) -9,33 (5,35 s y 5 b-rolls seguidos) · B = graba + almohada (3,98-6,21) → persona → celular + porcelana (7,53-9,33) → persona.
