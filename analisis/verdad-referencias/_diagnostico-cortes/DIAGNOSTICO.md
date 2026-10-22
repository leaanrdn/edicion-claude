# Diagnóstico de cortes de más / perdidos — `limites_plano.py` (R68-R71, 03-10)

[TAREA: ANALISIS · diagnostico-errores-cortes R68-R71] — pedido de Leandro: «preguntale por qué identificó de esta manera esta imagen, así podés parchearlo para FUTURO». Permiso expreso de mirar cuadros para esta tarea.

**Método.** `limites_plano.py --amplio` corrido HOY (código del 03-10, `T_INICIO` 0,25) sobre los 16 videos de `referencias/verdad/` → `_limites/<T>-<ref>.json` (cada candidato con fuentes, puntos y señales). Para R68 jj2/jj5/jj6 (sin casos) se usaron las salidas guardadas en `../_limites/`. Cuadros: 15 por caso entre t−0,5 y t+0,5 s con el tiempo quemado (`<T>-<ref>-<t>/f_NN.jpg` + `_hoja.jpg`). Tolerancia ±0,25 s contra la verdad (límites = `t0` de cada plano, > 0,25 s y dentro de `auditado_hasta_s`). Simulación de las reglas sobre **255 límites de la verdad de 16 referencias** (R68 ×7, R69 f2/f3/f6, R70 G1/G2/G4/G5/G6, R71 G7-G10).

**Línea de base (hoy):** 251 aciertos · **19 de más** · **4 perdidos**. Con las reglas R1+R2+R4 (simuladas sobre las señales guardadas): **254 aciertos · 3 de más · 1 perdido**, sin perder NINGÚN límite real. R3 y R5 cierran los 3 restantes (no simulables sin re-medir: R3 necesita reagrupar, R5 necesita OCR).

Abreviaturas de señales: `imp` impulso de diferencia / mediana de 3 s · `g3/6/10/16` ventana gemela · `ecr` cambio de bordes (k=6) · `par` fracción de bloques que cambian (`parfrac`) · `tn_s/tn_a` TransNetV2 corte / many-hot · `tv` transiciones_video.

## 1. Casos

### DE MÁS (19)

| tanda | ref | t | ¿error de? | qué se ve (cuadros) | fuentes que dispararon (puntos) | categoría |
|---|---|---|---|---|---|---|
| R68 | jj1 | 62,67 | SISTEMA | composición apilada (pastilla arriba / nervio abajo) continua; **aparece el subtítulo blanco** «estás regando un jardín…» en 62,667 | gem6/10/16 + imp 11,4 + tn_s 0,21 (2,25); ecr 0,07 · par 0,12 | A · subtítulo entra/sale |
| R68 | jj3 | 4,6 | SISTEMA | ilustración del hombre tecleando continua; **el globo de historieta «¡EL TINNITUS NO TIENE CURA!» entra escalando** (4,47→4,60, ~30 % del cuadro) y el texto del fondo se borra | gem6-16 + imp 9,6 + tn_s 0,17 + tv (2,75); ecr 0,32 · par 0,34 | C · cartel/globo gráfico que entra (pop-in) |
| R68 | jj4 | 33,0 | SISTEMA | sobre 3D girando (continuo); **el subtítulo karaoke de 4 renglones pasa de contorno a CAJA ROJA llena** en 33,0 | gem6/10 + imp 8,8 + tn_s 0,44 (4,0); ecr 0,35 · par 0,42 | C · caja de subtítulo que aparece (grande) |
| R68 | jj7 | 26,6 | SISTEMA | endcard Tinicalm «Recupera tu silencio»: **entra el botón «Pídelo en Floravance.com» con barrido de texto** y el sobre + la lista suben ~20 px en 0,3 s; el bosque de fondo, quieto | gem16 3,3 + imp 29,8 + tv (2,5); g3/6/10 ≤ 2,5 · ecr 0,04 · par 0,38 · tn 0,01 | B · animación de placa sobre fondo quieto |
| R69 | f2 | 11,4 | SISTEMA | cabeza 3D + hombre durmiendo continuo; **sale el subtítulo blanco** «que por fin vuelvas…» | g3/6/10 + imp 12,1 (2,0); ecr 0,09 · par 0,13 · tn 0,03 | A · subtítulo |
| R69 | f6 | 19,7 | SISTEMA (discutible) | fondo 3D continuo; **sale el subtítulo** (19,73) y **el doctor del PIP salta de pose** (corte dentro del a-roll del PIP, misma escala) | g3-16 + imp 13,5 (2,0); ecr 0,06 · par 0,14 · tn 0,01 | A · subtítulo + salto del PIP |
| R69 | f6 | 52,3 | SISTEMA | hombre mayor 3D continuo; **entra el subtítulo** «ya no piensa en el pitido…» en 52,33 | g3/6/10 + imp 12,1 (2,0); ecr 0,05 · par 0,11 | A · subtítulo |
| R69 | f6 | 57,8 | SISTEMA (tiempo) | **disolvencia real 57,0→57,77** (la verdad 57,4; pico `tn_s` 0,67 en 57,43) y **en 57,80 sale el subtítulo**: el grupo une los dos eventos y elige el tiempo del impulso del subtítulo (`tv`), no el de la mezcla | gem3-16 + par + tn_s 0,67 + tv (3,5); imp 5,2 | D · tiempo de disolvencia corrido por un evento de capa |
| R69 | f6 | 68,83 | SISTEMA | placa final (corte real en 68,53, bien detectado); **entra el subtítulo** «pero probablemente…» en 68,87 | g3/6 + imp 15,2 (2,0); ecr 0,01 · par 0,10 | A · subtítulo |
| R69 | f6 | 70,33 | SISTEMA | placa final quieta; **sale el subtítulo** en 70,33 | g3/6/10 + imp 17,3 (2,0); ecr 0,01 · par 0,10 | A · subtítulo |
| R69 | f6 | 70,7 | SISTEMA (discutible) | placa final quieta; **el doctor del PIP sale de cuadro** (70,73) — la verdad lo anota como «doctor PIP visible hasta ~70,4» dentro del mismo plano | g3/6/10 + imp 13,3 (2,0); ecr 0,02 · par 0,09 | A · PIP que sale (capa) |
| R70 | G1 | 26,6 | SISTEMA | **la misma endcard que jj7** (mismos cuadros): botón con barrido + sobre/lista que suben | gem16 3,3 + imp 29,8 + tv (2,5) | B · animación de placa |
| R70 | G4 | 0,2 | SISTEMA — **ya corregido** | doctor + paciente; entra el subtítulo en 0,267. Con el código de hoy (`T_INICIO` 0,25) no sale ni en `--amplio` | — | A · subtítulo (+ borde de inicio) |
| R70 | G4 | 2,13 | SISTEMA | misma toma del consultorio; **sale el subtítulo** «usa estos parches…» en 2,133 | g3/6/10 + imp 12,6 (2,0); ecr 0,04 · par 0,10 | A · subtítulo |
| R70 | G4 | 15,03 | SISTEMA | endcard Tinicalm: botón que entra + sobre/lista que suben | gem16 3,3 + imp 28,9 + tv (2,5) | B · animación de placa |
| R70 | G6 | 0,17 | SISTEMA — **ya corregido** | misma escena; entra el subtítulo en 0,200. Hoy no sale (`T_INICIO`) | — | A · subtítulo (+ borde de inicio) |
| R70 | G6 | 13,33 | SISTEMA | endcard Tinicalm (idem) | gem16 3,3 + imp 29,7 + tv (2,5) | B · animación de placa |
| R71 | G7 | 27,33 | SISTEMA | endcard Tinicalm (idem) | gem16 3,3 + imp 29,4 + tv (2,5) | B · animación de placa |
| R71 | G8 | 21,47 | SISTEMA | endcard Tinicalm (idem) | gem16 3,3 + imp 29,7 + tv (2,5) | B · animación de placa |
| R71 | G9 | 27,33 | SISTEMA | endcard Tinicalm (idem) | gem16 3,3 + imp 29,4 + tv (2,5) | B · animación de placa |
| R71 | G10 | 21,6 | SISTEMA | endcard Tinicalm (idem) | gem16 3,3 + imp 29,7 + tv (2,5) | B · animación de placa |

(21 filas = 19 de hoy + los 2 ya corregidos por `T_INICIO`.)

### PERDIDOS (4)

| tanda | ref | t | ¿error de? | qué se ve (cuadros) | fuentes que dispararon (puntos) | categoría |
|---|---|---|---|---|---|---|
| R69 | f3 | 21,2 | SISTEMA | **disolvencia 20,87→21,53** entre dos 3D rojos (arteria → vaso con glóbulos); la doctora del PIP (abajo-der., ~25 %) y el subtítulo naranja quedan QUIETOS encima: diluyen la ventana gemela | par 0,57 + tn_s 0,29 (pico 21,30) + tn_a 0,74 → 1,75 (falta 0,25); g3-16 ≤ 2,7 · imp 1,3 | E · disolvencia bajo capas quietas |
| R69 | f6 | 57,4 | SISTEMA (tiempo) | la disolvencia de arriba: el detector la dio en 57,8 (0,4 s tarde) | ver 57,8 | D · tiempo de disolvencia |
| R70 | G2 | 1,31 | SISTEMA | **cámara de seguridad fija**: hombre acostado → sentado tomando el celular (salto de tiempo en el mismo encuadre); pared, TV, mesa y cartel idénticos | imp 16,5 (1,0); g ≤ 2,8 · **ecr 0,25** · par 0,09 · tn 0,00 | F · corte con encuadre casi idéntico (jump cut) |
| R70 | G5 | 4,07 | SISTEMA | **jump cut en selfie**: hombre con el celular en la oreja → de frente mostrando el parche, mismo fondo turquesa | imp 23,5 + par 0,44 + tv (1,5); g ≤ 3,0 · **ecr 0,19** · tn 0,07 | F · jump cut |

## 2. ¿La verdad se equivocó en alguno?

**No.** Los 4 perdidos son cortes reales (se ven en los cuadros, con el tiempo exacto: G2 1,333; G5 4,067; f3 20,87-21,53; f6 57,0-57,77) y los 19 de más ocurren DENTRO de un plano según el propio criterio de la verdad (subtítulo/cartel = overlay; endcard con cosas que entran = UN plano animado). Dos son **discutibles de criterio**, no de lectura: f6 19,7 (hay un corte real, pero dentro del a-roll del PIP — no abre un clip nuevo a generar; sí sirve para editar el a-roll) y f6 70,7 (el PIP sale: cambia la composición pip → full dentro de la placa; la verdad lo dejó en `no_determinado`). Si Leandro quiere que un salto/salida del PIP abra plano, se reclasifican esos dos y R1 debe excluir el caso «la región que cambia es la caja del PIP» (ver riesgos).

Además se cierra el punto abierto de IMPREVISTOS §5 (límites, (7)): los 4 de más de R68 no eran «insert chico o salto del a-roll» sino subtítulo (jj1), globo (jj3), caja roja del karaoke (jj4) y botón de endcard (jj7).

## 3. Por qué se equivoca (la causa común)

1. **`imp` es relativo a la mediana de 3 s del propio video** (`base = max(mediana(d), 0,5)`). Sobre un render 3D lento o una placa casi quieta la mediana cae al piso, y cualquier cambio de capa (un subtítulo blanco, un botón) da `imp` 12-30 = 1 punto. La ventana gemela da el 2.º punto porque el subtítulo ES un escalón entre dos mesetas. Con 2 puntos se confirma — y ninguna de las dos señales sabe QUÉ parte del cuadro cambió.
2. **TransNetV2 y el ECR sí lo saben** (los 16 falsos de capa tienen `tn_s` ≤ 0,21 y `ecr` ≤ 0,09): un subtítulo o un botón agrega pocos bordes contra todos los del cuadro, y TransNet no lo toma por corte. Hoy la regla de puntos no usa la AUSENCIA de esas señales.
3. **En el jump cut pasa al revés**: el color medio casi no cambia (encuadre fijo, mismo fondo) → gemela ≤ 3; TransNet tampoco (`tn_s` ≤ 0,07, está entrenado con cortes de escena); pero los bordes de la persona se reemplazan (`ecr` 0,19-0,25) en UN cuadro (`imp` ≥ 16). El ECR entre 0,15 y 0,5 hoy no da puntos.
4. **En la disolvencia bajo capas quietas** el PIP y el subtítulo inmóviles (~30 % del cuadro) bajan la gemela por debajo de 3 y TransNet queda en el borde (0,29 contra el umbral 0,30), aunque `tn_a` (cuadros dentro de una transición) está alto en ~20 cuadros seguidos.

## 4. Reglas propuestas (ordenadas por casos que arreglan)

Todas generales: ninguna por nombre de video ni por tiempo. «Simulado» = aplicado a las señales ya guardadas de los 16 videos (255 límites reales).

### R1 · CAPA SIN CORTE — no confirmar lo que ni TransNet ni los bordes ven (16 casos + 2 ya corregidos; simulado: 0 límites reales perdidos)
**Regla:** un candidato con `tn_s < 0,30` **y** `ecr6 < 0,15` se descarta, salvo que sea un escalón CORTO de área grande: `max(gem3, gem6) ≥ 3` **y** `parfrac ≥ 0,20`.
- Rama A (subtítulo / PIP que entra o sale): `parfrac` 0,09-0,14 → cae por área. Arregla jj1 62,67 · f2 11,4 · f6 19,7 / 52,3 / 68,83 / 70,33 / 70,7 · G4 2,13 (y G4 0,2 · G6 0,17, que hoy ya filtra `T_INICIO`).
- Rama B (animación de placa sobre fondo quieto): `gem3/6 ≤ 2,4` (no hay escalón corto; el cambio es un deslizamiento de 0,3 s) → cae por la ventana corta. Arregla jj7 · G1 · G4 15,03 · G6 13,33 · G7 · G8 · G9 · G10.
- **Por qué no rompe lo que anda:** de 251 límites reales detectados, sólo 4 tienen `tn_s < 0,30` y `ecr < 0,15`, y los 4 quedan por la excepción: inserts que entran/salen (jj6 7,13: g3 10,8 · par 0,23; jj1 5,33: g3 4,7 · par 0,34; jj6 9,03; G7 3,10: g3 9,3 · par 0,39). Los subtítulos nunca pasan de `parfrac` 0,14.
- **Riesgo:** (1) margen chico en el área: el insert real más chico mide `parfrac` 0,23 contra 0,14 del subtítulo más grande → un insert pequeño (< 20 % de la grilla) que entra sin TransNet ni bordes se perdería; mitigación: bajar el corte a 0,18 o exigir además que la región sea una BANDA horizontal (alto ≤ 15 % del cuadro, ancho ≥ 40 %) para la rama A. (2) Una disolvencia muy suave entre dos renders casi iguales con `tn_s` < 0,3 y ecr bajo: ninguna en la verdad, pero las sondas sintéticas de fundidos oscuros (22/30) deben re-correrse. (3) Si Leandro decide que salto/salida de PIP abre plano, la rama A los borra: agregar «salvo que la región que cambia coincida con la caja de un PIP detectado (`eventos_video`, ≥2 cortes con la misma región quieta)».
- Medida secundaria (no simulada, recomendable): piso ABSOLUTO del impulso (`d` medio ≥ ~3 niveles de gris) además del relativo, para que una placa quieta no infle `imp` a 30.

### R2 · SALTO EN SECO CON ENCUADRE IGUAL — el ECR medio vale (2 casos; simulado: 0 falsos nuevos)
**Regla:** `imp ≥ 12` **y** `0,15 ≤ ecr6 < 0,5` en el mismo candidato suman **+1 punto** (hoy el ECR sólo puntúa desde 0,5).
- Arregla G2 1,31 (1,0 → 2,0) y G5 4,07 (1,5 → 2,5).
- **Por qué no rompe:** entre TODOS los candidatos por debajo de 2 puntos de los 16 videos (`--amplio`), ninguno falso cumple las dos condiciones juntas; los falsos de capa tienen ecr ≤ 0,09.
- **Riesgo:** un destello de luz de edición o un parpadeo de compresión (impulso de un cuadro + bordes que cambian por la luz) — la luz ya la marca `tv` como transición, así que suma igual; vigilar un a-roll con flash de cámara. n chico (2 positivos).

### R3 · TIEMPO DE UNA DISOLVENCIA = el centro de la mezcla, no el impulso vecino (1 caso = 2 errores: f6 57,4 perdido + 57,8 de más)
**Regla:** en un grupo con `imp < 8` y una racha de `tn_a ≥ 0,5` de ≥ 10 cuadros, el tiempo es el pico de `tn_s` dentro de la racha (o su centro si `tn_s` < 0,3); un impulso (`tv`/`imp`) a > 0,25 s de ese centro se separa como candidato propio (y R1 lo juzga: aquí es la salida del subtítulo, `tn` 0,04 → se descarta).
- Medido cuadro a cuadro: racha `tn_a ≥ 0,5` 57,00-57,77; pico `tn_s` 0,67 en 57,43 (verdad 57,4); el `tv` estaba en 57,80.
- **Riesgo:** la entrada de IMPREVISTOS §5 (límites (2)) dice que en una disolvencia LARGA (jj3 118,7, > 1 s) el pico `tn_s` cae al final: para rachas > 0,8 s usar el CENTRO de la racha. Hoy la preferencia de `candidatos()` (`tv` antes que `tn_s`) es la causa; cambiarla sólo para grupos graduales no toca los secos.

### R4 · DISOLVENCIA BAJO CAPAS QUIETAS — TransNet al borde + `tn_a` sostenido (1 caso; simulado: 0 falsos nuevos)
**Regla:** si `tn_a ≥ 0,7` (cuadros dentro de una transición), `tn_s` desde 0,25 cuenta como 1,5 (hoy 0,75 hasta 0,30).
- Arregla f3 21,2 (1,75 → 2,5; pico `tn_s` 0,29 en 21,30, racha `tn_a ≥ 0,5` 21,27-21,63).
- **Por qué no rompe:** ningún candidato falso de los 16 videos por debajo de 2 puntos tiene `tn_a ≥ 0,7`.
- **Riesgo:** un zoom/whip largo también levanta `tn_a`; si aparece un falso, exigir además que la racha de `tn_a ≥ 0,5` dure ≥ 8 cuadros. Alternativa más general (no medida): calcular la ventana gemela ENMASCARANDO las regiones quietas de todo el tramo (PIP/subtítulo detectados por `eventos_video`).

### R5 · CARTEL / CAJA DE TEXTO QUE ENTRA — confirmar con OCR (2 casos; requiere OCR, no simulado)
**Regla:** a los candidatos que sobreviven con `tipo` parcial o gradual y `parfrac < 0,6`, correr `eventos_video.ocr_cuadros` en el cuadro i−2 y el i+2; si el ≥ 70 % de los bloques que cambian cae dentro de las cajas de texto que aparecen/desaparecen/cambian entre esos dos cuadros (cajas dilatadas un renglón, para cubrir el globo o la caja de color que las rodea), es un overlay de texto → no es plano (va a `overlays`).
- Arregla jj3 4,6 (globo con texto) y jj4 33,0 (caja roja del karaoke); además es la red de seguridad de R1 para subtítulos grandes.
- **Riesgo:** un insert que ES texto (captura de comentario, cartel de diseño a pantalla completa) debe seguir siendo plano: se protege porque ahí cambia casi todo el cuadro (`parfrac ≥ 0,6`) o porque el texto ocupa < 70 % de la región. Costo: 2 OCR por candidato dudoso (~0,3 s c/u en CPU); respetar `OCR_GPU=0` si hay candado de GPU.

### Resumen

| regla | arregla | límites reales perdidos (simulado) | riesgo principal |
|---|---|---|---|
| R1 capa sin corte | 16 (+2 ya hechos) | 0 / 251 | insert < 20 % sin TransNet ni bordes |
| R2 salto con encuadre igual | 2 | 0 falsos nuevos | flash de cámara; n = 2 |
| R3 tiempo de disolvencia | 2 errores (1 corte) | — | disolvencia larga: usar el centro |
| R4 disolvencia bajo capas | 1 | 0 falsos nuevos | zoom/whip largo levanta `tn_a` |
| R5 texto por OCR | 2 | — (no simulado) | insert de texto: proteger por área |

Con R1+R2+R4: 251 → **254** aciertos, 19 → **3** de más, 4 → **1** perdido. Con R3 y R5: 255/255 y 0 de más en estos 16 videos. ⚠ 8 de los 19 de más son LA MISMA endcard (Tinicalm, repetida en jj7/G1/G4/G6/G7-G10): una causa, no ocho; la regla igual se midió contra los 251 límites reales.

**Validación que debe correr quien aplique los arreglos:** `limites_eval.py` sobre R68 (no bajar de 121/121), los 16 JSON de este diagnóstico y las sondas `sondas_sinteticas.py --grupos limites,cortes` (hoy 22/30 + 4/4 controles y 28/28).
