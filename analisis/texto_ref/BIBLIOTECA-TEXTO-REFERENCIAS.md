# Biblioteca de texto de las referencias

Corpus: **42 referencias**, **2037 eventos de texto** (1936 con entrada medible, 1883 con salida medible). Generado sin Claude (`analizar_texto_referencia.py` por referencia + `biblioteca_texto_referencias.py`). Curvas medidas a 30 cuadros/s sobre los píxeles de la letra; altura/tamaño en px sobre 1080×1920. Sólo datos: no cambia ninguna regla.

Referencias: b23 (con_persona), b24 (con_persona), b29 (con_persona), b36 (con_persona), b37 (sin_persona), b40 (con_persona), b41 (con_persona), f1 (sin_persona), f2 (sin_persona), f3 (con_persona), f4 (sin_persona), f5 (con_persona), f6 (con_persona), G10 (con_persona), G11 (sin_persona), G12 (sin_persona), G2 (con_persona), G3 (con_persona), G4 (sin_persona), G5 (con_persona), G6 (sin_persona), G7 (con_persona), G8 (con_persona), G9 (con_persona), h1 (con_persona), h2 (con_persona), h3 (con_persona), h4 (con_persona), h6 (con_persona), h8 (con_persona), jj1 (con_persona), jj2 (con_persona), jj3 (con_persona), jj4 (con_persona), jj5 (con_persona), jj6 (con_persona), jj7 (con_persona), rehook_1 (sin_persona), rehook_2 (con_persona), rehook_3 (sin_persona), rehook_4 (sin_persona), rehook_5 (con_persona)

## 1. Entrada del texto

Duración global (cuadros): 16.0 (p10 0.0 · p90 25.0) n=1936

### Por familia

| familia | n | % | cuadros (mediana · p10 · p90) |
|---|---|---|---|
| escala/pop | 1126 | 58.2 % | 19.0 (p10 9.0 · p90 25.0) n=1126 |
| fundido | 410 | 21.2 % | 14.0 (p10 5.0 · p90 22.1) n=410 |
| corte | 244 | 12.6 % | 0.0 (p10 0.0 · p90 0.0) n=244 |
| suma_palabras | 87 | 4.5 % | 15 (p10 7.0 · p90 24.4) n=87 |
| desliza | 69 | 3.6 % | 18 (p10 10.8 · p90 26.0) n=69 |

### Por tipo exacto (compuesto)

| tipo | n | % | cuadros |
|---|---|---|---|
| corte | 244 | 12.6 % | 0.0 (p10 0.0 · p90 0.0) n=244 |
| fundido | 221 | 11.4 % | 15 (p10 4.0 · p90 23.0) n=221 |
| fundido_corto | 189 | 9.8 % | 12 (p10 6.0 · p90 21.0) n=189 |
| fundido+sube+escala | 170 | 8.8 % | 18.0 (p10 8.0 · p90 24.0) n=170 |
| fundido+pop | 124 | 6.4 % | 21.0 (p10 12.3 · p90 26.0) n=124 |
| fundido+baja+escala | 119 | 6.1 % | 20 (p10 10.8 · p90 25.0) n=119 |
| fundido+baja+pop | 116 | 6.0 % | 19.0 (p10 9.0 · p90 26.0) n=116 |
| fundido+escala | 91 | 4.7 % | 19 (p10 9.0 · p90 26.0) n=91 |
| fundido+sube+pop | 87 | 4.5 % | 22 (p10 14.6 · p90 25.0) n=87 |
| pop | 74 | 3.8 % | 13.5 (p10 6.3 · p90 21.7) n=74 |
| sube+escala | 52 | 2.7 % | 15.5 (p10 8.1 · p90 23.0) n=52 |
| fundido+suma_palabras | 48 | 2.5 % | 14.0 (p10 5.1 · p90 23.3) n=48 |
| baja+escala | 39 | 2.0 % | 14 (p10 6.6 · p90 23.0) n=39 |
| fundido+entra_der+pop | 36 | 1.9 % | 21.5 (p10 16.5 · p90 25.5) n=36 |
| escala | 36 | 1.9 % | 16.0 (p10 7.5 · p90 24.5) n=36 |
| sube+pop | 35 | 1.8 % | 19 (p10 9.8 · p90 24.0) n=35 |
| baja+pop | 35 | 1.8 % | 15 (p10 9.4 · p90 24.0) n=35 |
| fundido+entra_izq+pop | 32 | 1.7 % | 20.0 (p10 12.2 · p90 26.0) n=32 |
| fundido+entra_der+escala | 30 | 1.5 % | 21.5 (p10 10.6 · p90 26.1) n=30 |
| fundido+entra_izq+escala | 27 | 1.4 % | 19 (p10 8.8 · p90 26.0) n=27 |

### Componentes (un evento puede tener varios: fundido+sube+escala…)

| componente | n | % de eventos |
|---|---|---|
| fundido | 1176 | 60.7 % |
| escala | 578 | 29.9 % |
| pop | 548 | 28.3 % |
| sube | 364 | 18.8 % |
| baja | 327 | 16.9 % |
| corte | 244 | 12.6 % |
| fundido_corto | 189 | 9.8 % |
| entra_izq | 105 | 5.4 % |
| entra_der | 104 | 5.4 % |
| suma_palabras | 87 | 4.5 % |

## 2. Salida del texto

Duración global (cuadros): 14 (p10 0.0 · p90 22.0) n=1883

| familia | n | % | cuadros |
|---|---|---|---|
| escala/pop | 1077 | 57.2 % | 17 (p10 7.0 · p90 23.0) n=1077 |
| fundido | 426 | 22.6 % | 13.0 (p10 4.0 · p90 21.0) n=426 |
| corte | 270 | 14.3 % | 0.0 (p10 0.0 · p90 1.0) n=270 |
| desliza | 102 | 5.4 % | 15.0 (p10 6.0 · p90 23.0) n=102 |
| pierde_palabras | 8 | 0.4 % | 10.0 (p10 3.5 · p90 14.8) n=8 |

### Por tipo exacto

| tipo | n | % | cuadros |
|---|---|---|---|
| corte | 270 | 14.3 % | 0.0 (p10 0.0 · p90 1.0) n=270 |
| fundido | 245 | 13.0 % | 14 (p10 4.0 · p90 22.0) n=245 |
| fundido_corto | 143 | 7.6 % | 12 (p10 5.0 · p90 19.0) n=143 |
| fundido+pop | 129 | 6.9 % | 18 (p10 7.0 · p90 23.2) n=129 |
| fundido+sale_abajo+escala | 119 | 6.3 % | 19 (p10 10.0 · p90 23.0) n=119 |
| fundido+sale_arriba+escala | 110 | 5.8 % | 18.0 (p10 8.0 · p90 23.0) n=110 |
| fundido+sale_arriba+pop | 100 | 5.3 % | 15.5 (p10 6.0 · p90 23.0) n=100 |
| fundido+sale_abajo+pop | 94 | 5.0 % | 18.0 (p10 9.0 · p90 23.0) n=94 |
| fundido+escala | 84 | 4.5 % | 18.0 (p10 6.3 · p90 23.0) n=84 |
| pop | 63 | 3.3 % | 16 (p10 8.0 · p90 22.0) n=63 |
| sale_abajo+escala | 57 | 3.0 % | 16 (p10 6.8 · p90 22.0) n=57 |
| sale_arriba+pop | 50 | 2.7 % | 15.0 (p10 5.6 · p90 19.1) n=50 |
| sale_arriba+escala | 50 | 2.7 % | 14.5 (p10 3.0 · p90 21.1) n=50 |
| sale_abajo+pop | 47 | 2.5 % | 17 (p10 9.6 · p90 21.4) n=47 |
| fundido+sale_der+pop | 38 | 2.0 % | 19.5 (p10 12.7 · p90 23.0) n=38 |
| fundido+pierde_palabras | 38 | 2.0 % | 17.0 (p10 6.1 · p90 22.0) n=38 |
| escala | 36 | 1.9 % | 13.0 (p10 7.5 · p90 21.0) n=36 |
| fundido+sale_izq+pop | 30 | 1.6 % | 18.5 (p10 12.0 · p90 23.0) n=30 |
| fundido+sale_izq+escala | 26 | 1.4 % | 18.5 (p10 13.5 · p90 22.0) n=26 |
| fundido+sale_der+escala | 25 | 1.3 % | 18 (p10 13.4 · p90 23.0) n=25 |

Nota: «corte» en la salida incluye el texto que es REEMPLAZADO por el siguiente en el mismo lugar (cambio de frase), que no es una animación de salida propia.

## 3. Easings (curva de movimiento/escala/opacidad)

Entrada: in_cubic 406 (24.2 %), back_out 312 (18.6 %), lineal 260 (15.5 %), out_quad 211 (12.6 %), out_cubic 203 (12.1 %), in_out_cubic 146 (8.7 %), in_quad 143 (8.5 %)

Salida: in_cubic 397 (25.1 %), back_out 307 (19.4 %), lineal 250 (15.8 %), out_cubic 180 (11.4 %), out_quad 171 (10.8 %), in_quad 153 (9.7 %), in_out_cubic 124 (7.8 %)

## 4. Sincronía con la palabra (ms; negativo = el texto entra ANTES de que se diga)

| medida | mediana · p10 · p90 | % antes | % justo ±30 | % después |
|---|---|---|---|---|
| entrada − inicio de la palabra | -87 ms (p10 -536.0 ms · p90 153.0 ms) n=977 | 60.3 | 16.0 | 23.7 |
| salida − inicio de la palabra | 53 ms (p10 -180.0 ms · p90 589.0 ms) n=977 | 31.0 | 14.5 | 54.5 |

Sólo eventos con alineación texto↔palabras ≥ 0,5. Tiempo en pantalla de cada texto (s): 1.09 s (p10 0.46 s · p90 3.67 s) n=2037

## 5. Posición respecto de la cabeza

| relación | n | % | holgura (px) |
|---|---|---|---|
| sin_cara | 870 | 42.7 % | — |
| bajo_el_cuello | 791 | 38.8 % | 243 px (p10 58.0 px · p90 626.0 px) n=791 |
| arriba_de_la_cabeza | 115 | 5.6 % | 127 px (p10 19.0 px · p90 400.0 px) n=115 |
| sobre_el_cuello | 110 | 5.4 % | 0.0 px (p10 0.0 px · p90 0.0 px) n=110 |
| SOBRE_LA_CARA | 101 | 5.0 % | -49 px (p10 -111.0 px · p90 -18.0 px) n=101 |
| al_costado_de_la_cara | 50 | 2.5 % | 113.0 px (p10 54.0 px · p90 396.0 px) n=50 |

## 6. Altura (y del centro, % del cuadro) por tipo de video

- **con_persona (cara en cuadro)** (31 refs, 1528 eventos): y 66.0 % (p10 36.8 % · p90 78.1 %) n=1528 · bandas: abajo (>66 %) 49.7 %, medio (33-66 %) 42.2 %, arriba (<33 %) 8.1 %
- **sin_persona (b-roll/placas)** (11 refs, 509 eventos): y 59.5 % (p10 35.8 % · p90 83.2 %) n=509 · bandas: medio (33-66 %) 51.1 %, abajo (>66 %) 41.1 %, arriba (<33 %) 7.9 %
- **TODOS** (42 refs, 2037 eventos): y 65.6 % (p10 36.6 % · p90 78.2 %) n=2037 · bandas: abajo (>66 %) 47.5 %, medio (33-66 %) 44.4 %, arriba (<33 %) 8.1 %

Subtítulo corrido de cada referencia (`texto_en_video`): y centro 66.8 % (p10 27.7 % · p90 78.1 %) n=42; altura fija en 12/42 refs con subtítulo.

## 7. Tamaño de letra

- **con_persona (cara en cuadro)**: alto de letra 66.0 px (p10 34.0 px · p90 100.0 px) n=1528 · ancho del bloque 39.6 % (p10 9.8 % · p90 74.0 %) n=1528 · renglones: 1 → 77.2 %, 2 → 18.3 %, 3 → 2.4 %, 4 → 1.1 %, 5 → 0.7 %, 7 → 0.2 %, 8 → 0.1 %
- **sin_persona (b-roll/placas)**: alto de letra 66 px (p10 30.0 px · p90 123.0 px) n=509 · ancho del bloque 28.7 % (p10 7.1 % · p90 72.7 %) n=509 · renglones: 1 → 70.5 %, 2 → 21.0 %, 3 → 2.8 %, 4 → 2.2 %, 7 → 0.8 %, 9 → 0.6 %, 6 → 0.4 %, 5 → 0.4 %, 10 → 0.4 %, 11 → 0.4 %, 8 → 0.4 %, 12 → 0.2 %
- **TODOS**: alto de letra 66 px (p10 33.0 px · p90 104.0 px) n=2037 · ancho del bloque 36.7 % (p10 9.1 % · p90 73.9 %) n=2037 · renglones: 1 → 75.6 %, 2 → 18.9 %, 3 → 2.5 %, 4 → 1.4 %, 5 → 0.6 %, 7 → 0.3 %, 8 → 0.1 %, 9 → 0.1 %, 6 → 0.1 %, 10 → 0.1 %, 11 → 0.1 %, 12 → 0.0 %

Subtítulo corrido (alto de letra por ref, aprox. px sobre 1920): 72.0 px (p10 52.0 px · p90 89.0 px) n=42

## 8. Mayúsculas, caja, tipografía, color, contorno

Sobre 249 eventos con recorte tipográfico: MAYÚSCULAS 28.5 % · caja de fondo 18.9 %. Subtítulo corrido en mayúsculas: 14/42 refs.

- estilo de letra: oscura 54.6 %, clara 45.4 %
- color de letra: blanco 49.6 %, negro 21.4 %, amarillo 10.3 %, naranja 5.6 %, gris 3.4 %, rojo 3.0 %, azul 3.0 %, rosa 1.7 %, violeta 1.3 %, verde 0.9 %
- familia (1.ª opción del modelo, SUGERENCIA, varía entre corridas): KarlaTamilInclined-Bold ×14, Redacted-Regular ×13, ZillaSlabHighlight-Bold ×12, Codystar-Light ×12, MontserratSubrayada-Bold ×10, RubikPixels-Regular ×9, Codystar-Regular ×8, Phetsarath-Regular ×5
- contorno oscuro: 0.0 px (p10 0.0 px · p90 8.0 px) n=234

## 9. Karaoke y destacados

- Eventos que van sumando palabras (`suma_palabras`): 87. Referencias con karaoke/suma: G10, G11, G2, G5, G7, G9, b23, b24, b29, b36, b37, b40, b41, f1, f2, f3, f5, h1, h2, h3, h4, h6, h8, jj1, jj2, jj3, jj6, jj7, rehook_1, rehook_2, rehook_3, rehook_4, rehook_5.
- Destacados de color dentro del texto: 182 eventos (8.9 %) en 33 refs; colores: amarillo 47.3 %, naranja 26.9 %, azul 11.5 %, violeta 8.2 %, rojo 6.0 %

## 10. Los 5 «estilos» más repetidos

Combinación = tipo EXACTO de entrada → familia de salida | banda de altura | destacado de color; caja, mayúsculas y color de letra son la moda de los eventos con recorte tipográfico medido (≤6 por referencia). Ordenados por cantidad de referencias distintas y luego de eventos.

### Estilo 1: entrada fundido → salida escala/pop | medio (33-66 %) | sin destacado | sin caja (2/2 medidos) | minúsculas (1/2 medidos) | letra naranja

44 eventos en 23 referencias · entrada 17.5 cuadros (p10 7.3 cuadros · p90 23.7 cuadros) n=44

- rehook_4 @ 22.54 s «HearRelief pa» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/rehook_4/recortes/ev78_23.40.png`
- rehook_5 @ 5.01 s «SOMETHING» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/rehook_5/recortes/ev09_5.90.png`
- G4 @ 15.97 s «Haz clic en el boton de MAS INFORMACION» · (sin recorte png)

### Estilo 2: entrada corte → salida escala/pop | abajo (>66 %) | sin destacado | sin caja (4/6 medidos) | minúsculas (5/6 medidos) | letra amarillo

58 eventos en 22 referencias · entrada 0.0 cuadros (p10 0.0 cuadros · p90 1.0 cuadros) n=58

- G4 @ 10.87 s «Efectivo ySeguro» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G4/recortes/ev10_11.40.png`
- G7 @ 23.17 s «Perdida Auditiva» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G7/recortes/ev16_23.90.png`
- G9 @ 23.17 s «Perdida Auditiva» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G9/recortes/ev17_23.90.png`

### Estilo 3: entrada fundido+sube+escala → salida escala/pop | medio (33-66 %) | sin destacado | sin caja (5/5 medidos) | minúsculas (5/6 medidos) | letra amarillo

35 eventos en 22 referencias · entrada 19 cuadros (p10 9.0 cuadros · p90 23.6 cuadros) n=35

- G4 @ 14.77 s «FortAa» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G4/recortes/ev20_15.40.png`
- G6 @ 9.77 s «Recupera silencio» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G6/recortes/ev08_10.40.png`
- f4 @ 14.61 s «Recupera tu silencio» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/f4/recortes/ev20_15.40.png`

### Estilo 4: entrada corte → salida escala/pop | medio (33-66 %) | sin destacado | sin caja (4/4 medidos) | minúsculas (4/4 medidos) | letra blanco

34 eventos en 22 referencias · entrada 0.0 cuadros (p10 0.0 cuadros · p90 0.0 cuadros) n=34

- G12 @ 17.94 s «Tinicalm» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G12/recortes/ev10_18.40.png`
- b37 @ 10.34 s «MENOPAUSIA Capsulas de vitaminas» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/b37/recortes/ev19_10.90.png`
- jj1 @ 32.41 s «webcualquierforodetinnitustoma Gingko» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/jj1/recortes/ev28_32.90.png`

### Estilo 5: entrada fundido+sube+escala → salida escala/pop | abajo (>66 %) | sin destacado | sin caja (1/1 medidos) | minúsculas (1/1 medidos) | letra amarillo

40 eventos en 21 referencias · entrada 18.0 cuadros (p10 9.0 cuadros · p90 23.1 cuadros) n=40

- G8 @ 17.64 s «ySeguro» · recorte: `C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G8/recortes/ev18_18.40.png`
- G12 @ 21.84 s «Penbads» · (sin recorte png)
- G2 @ 24.07 s «pitidos se hacian mas fuertes y no medejabandormir» · (sin recorte png)

## 11. Cómo se compara con nuestro estándar

Fuente del estándar: `reglas/SUBS-CARTELES-OVERLAYS.md`. Sólo datos, sin cambiar reglas.

| aspecto | estándar de la casa | referencias (medido) |
|---|---|---|
| Subtítulo: estilo | montserrat2 (Montserrat Bold, sentence-case, sin contorno, silueta oscura, sin karaoke); kbold/karaoke de caja o color (naranja/amarillo/azul) si hay ≤4 b-rolls o ninguno | mayúsculas en 14/42 refs con sub; altura fija en 12/42; karaoke/suma en 33 refs |
| Subtítulo: altura | AL MEDIO del cuadro (≈50 %), movido sólo para no tapar cabeza/cuello del que habla | y centro mediana 66.8 % (p10 27.7 % · p90 78.1 %) n=42 |
| Texto en pantalla: altura | arriba de la cabeza (hook) / banda del subtítulo; nunca sobre cabeza o cuello | y mediana 65.6 % (p10 36.6 % · p90 78.2 %) n=2037; sobre cara/cuello 10.4 % de los eventos con relación medida, sin persona 42.7 % |
| Texto en pantalla: tamaño | ascendente 49 px · presets 60 / 144 px | alto de letra 66 px (p10 33.0 px · p90 104.0 px) n=2037 |
| Entrada | chica: sube ~10 % con fundido; GRANDE: desenfocada→nítida con pop 106 % y subida; salida animada sólo si hay hueco | corte seco 12.6 % · escala/pop 58.2 % · desliza 3.6 % · fundido solo 21.2 %; duración 16.0 cuadros (p10 0.0 cuadros · p90 25.0 cuadros) n=1936 |
| Sincronía con la voz | el cartel entra con su frase (anclado a la palabra); lectura mínima letras/20, piso 0,5 s | entrada vs palabra -87 ms (p10 -536.0 ms · p90 153.0 ms) n=977 |
| Color / caja | blanco; sin amarillo salvo pedido; cajas de esquinas redondeadas | letra blanco 49.6%, negro 21.4%, amarillo 10.3%; caja 18.9 %; mayúsculas 28.5 %; destacado de color 8.9 % de los eventos |
| Cabeza | jamás sobre cabeza ni cuello del que habla (el hook verbatim puede pisar el pelo) | 10.4 % de los textos con persona caen sobre cara/cuello |

### Lectura (parecidos y diferencias, sólo datos)

- Entrada: lo más usado en las referencias es escala/pop (58.2 %); el estándar de presets es fundido+subida (chica) / pop 106 % (GRANDE): escala/pop aparece en 58.2 % y desliza en 3.6 %.
- Sincronía: el texto entra a una mediana de -87 ms de la palabra (antes); 60.3 % entra antes de que se diga.
- Altura: el subtítulo de las referencias está a y≈66.8 % (estándar: al medio, ≈50 %); el texto en pantalla a y≈65.6 %.
- Cabeza: 10.4 % de los textos con persona en cuadro caen sobre cara/cuello en las referencias; en la casa es regla dura no tapar cabeza ni cuello (diferencia a tener en cuenta al replicar).
- Estilo: caja de fondo 18.9 %, mayúsculas 28.5 %, destacado de color 8.9 % de los textos; el estándar es blanco, sin amarillo salvo pedido, cajas redondeadas y sentence-case en el subtítulo.

## Límites

- Los subtítulos que cambian de frase cuentan como eventos: en esos, el «escala/pop» puede ser el renglón nuevo y no una animación propia; el porcentaje de escala/pop sobreestima la animación deliberada.
- El OCR ubica el evento a 2 fps; la entrada se busca 1 muestra antes. `rmse` alto = fondo que se mueve; una «escala» puede ser un renglón que aparece (ver `advertencia` en cada texto_ref.json).
- «Tipo de video» = con persona si ≥30 % de los textos tienen una cara en cuadro (YuNet); no distingue quién habla.
- La familia tipográfica es una sugerencia del modelo ONNX local. Los colores de destacado son aproximados por proporción de caracteres.
- Tipografía (mayúsculas, caja, color) sólo está medida en los ≤6 recortes por referencia.
