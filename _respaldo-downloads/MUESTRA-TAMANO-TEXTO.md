# ¿Qué tan grande es un texto?

Cómo lo mide el sistema, qué está mal, en qué orden lo voy a medir y qué se puede hacer. 22-10. Gemelo de `MUESTRA-TAMANO-TEXTO.pdf`.

**Colores de las muestras:** ROJO = lo que mide el OCR (la caja) · VERDE = la letra real · AZUL = lo que dijo Claude a ojo · NARANJA = texto del envase que se cuela.

## 1 · Lo básico

![anatomía](MUESTRA-TAMANO-TEXTO_img/m0_anatomia.png)

Nuestro estándar mide desde la línea de apoyo hasta la punta de la «l» (ascendente): 49 px en un video de 1080 de ancho.

Cómo lo mide hoy el sistema, sin gastar tokens:

1. Saca cuadros del video (2 por segundo).
2. Un lector de texto (OCR) encuentra cada renglón y le dibuja una caja.
3. El tamaño del texto es el alto de esa caja dividido por el alto del cuadro.

**El problema:** la caja no está pegada a la letra. Deja un margen arriba y abajo, así que el texto parece más grande de lo que es.

## 2 · Los errores

### 1. La caja del OCR agranda la letra entre un 15 % y un 60 %

Subtítulos reales de H29, ampliados ×4:

![b23](MUESTRA-TAMANO-TEXTO_img/m1_real_b23.png)
![b37](MUESTRA-TAMANO-TEXTO_img/m1_real_b37.png)
![b41](MUESTRA-TAMANO-TEXTO_img/m1_real_b41.png)

| cuadro | caja del OCR | letra real | cuánto agranda |
|---|---|---|---|
| b23 | 16 px | 11 px | ×1,45 |
| b37 | 16 px | 12 px | ×1,33 |
| b41 | 18 px | 12 px | ×1,50 |

Prueba con texto de tamaño conocido: 320 renglones (4 tipografías, 5 tamaños, 2 estilos, 2 resoluciones). El OCR leyó 317.

![30](MUESTRA-TAMANO-TEXTO_img/m2_sint_30.png)
![49](MUESTRA-TAMANO-TEXTO_img/m2_sint_49.png)
![80](MUESTRA-TAMANO-TEXTO_img/m2_sint_80.png)
![gráfico](MUESTRA-TAMANO-TEXTO_img/m6_grafico.png)

Cuanto más chica es la letra, más exagera el OCR. La resolución no cambia nada: a 1080 y a 360 da lo mismo.

### 2. Al exagerar más en letra chica, la comparación con la referencia favorece al texto chico

Ejemplo: la referencia tiene letra de 80 px y la nuestra de 49 px. En la realidad la nuestra es el 61 % de la de ellos, pero el OCR cree que es el 66 % (infla la de ellos ×1,15 y la nuestra ×1,25). Nuestro texto chico parece ~8 % más grande de lo que es.

### 3. El borde negro cuenta como letra

![borde](MUESTRA-TAMANO-TEXTO_img/m3_borde.png)
![caja](MUESTRA-TAMANO-TEXTO_img/m3_caja.png)

Letra blanca con borde negro: la caja agranda ×1,37. Letra negra en caja blanca: ×1,17.

### 4. El texto del envase se cuela como texto de edición

![envase](MUESTRA-TAMANO-TEXTO_img/m4_envase_b24.png)

Verde = subtítulo. Naranja = palabras del envase («MENOPAUSIA», «ADELGAZANTES», «Quema Grasas») que el filtro deja pasar. Gris = descartado. En b23, b24 y b37 esto sube el «tamaño de la referencia» entre un 12 y un 17 %. El análisis de referencias ya sabe separar subtítulo, cartel y texto de la imagen (`clasificar_texto`), pero el control de tamaño no usa esa separación.

### 5. El piso de lectura está medido en «caja», no en letra

0,024 del alto equivale a 46 px de caja, que son ≈ 33-35 px de letra real.

### 6. Claude a ojo acierta el tamaño y erra la posición

![claude](MUESTRA-TAMANO-TEXTO_img/m5_claude_b23.png)

Verde = dónde están los renglones. Azul = dónde dijo Claude que estaban. Le pasé 6 cuadros sin decirle lo que había medido el OCR. El tamaño lo dio en 12-13 px contra 11-12 reales (±1 px). La posición la dio unos 15 px más abajo, y la separación entre renglones en 8 px cuando son 24. Costó ~70 mil tokens por 6 cuadros.

### Lo que sí está bien

- **Estándar de 49 px de los carteles:** ese control cuenta los píxeles de la letra. Cuando no puede, divide la caja por 1,15, que a 49 px da casi justo.
- **Generación:** nada de lo que se genera usa el número del OCR.
- **Resolución:** una referencia de 360 o de 1080 tiene el mismo error.
- **Letras con palito abajo (g, p, y):** el control ya las corrige.

## 3 · El orden de criterios

1. **Qué texto se mide:** sólo subtítulo, cartel y texto eventual. Afuera quedan el envase, las etiquetas, el fondo, las placas y la endcard. En la referencia se usa `clasificar_texto`; en nuestro video, el archivo de subtítulos y los carteles de la edición.
2. **Cada clase con su clase:** subtítulo contra subtítulo, cartel contra cartel. Nunca un promedio mezclado.
3. **Cómo se mide, de lo más confiable a lo menos:**
   - a) píxeles de la letra;
   - b) caja del OCR corregida según el tamaño (tabla) y según los palitos abajo;
   - c) Claude a ojo, sólo esos cuadros y sólo para el tamaño, nunca para la posición.
4. **Una sola unidad:** px de letra real a 1080 de ancho (punta de la «l»).
5. **Umbrales, en este orden:**
   - 1.º ningún texto más chico que el subtítulo del video (vigente, 21-10);
   - 2.º cada clase ≥ 85 % de la misma clase en la referencia (vigente);
   - 3.º piso de lectura dicho en letra real (≈ 33-35 px hoy).

| caja del OCR (a 1080) | dividir por | letra real aprox. |
|---|---|---|
| ≈ 48 px | 1,6 | 30 px |
| ≈ 53 px | 1,32 | 40 px |
| ≈ 61 px | 1,25 | 49 px (estándar) |
| ≈ 71 px | 1,19 | 60 px |
| ≈ 92 px | 1,15 | 80 px |

## 4 · Lo viable

Todo se prueba primero en el PLAYGROUND. Al vigente pasa sólo con «pasalo».

| # | Qué | Arregla | Costo | ¿Vale? |
|---|---|---|---|---|
| A | Control de tamaño separado por clase (usa la separación que ya existe) | errores 4 y parte del 2 | ~1 h · ~100 mil tokens una vez | SÍ, 1.º |
| B | Contar píxeles de la letra también en la referencia y en los subtítulos | errores 1, 2 y 3 | ~1 h · ~100 mil tokens · unos segundos más por video | SÍ, 2.º |
| C | Tabla de corrección por tamaño cuando no se pueden contar los píxeles | error 1 en fondos difíciles | ~30 min · ~50 mil tokens | SÍ, junto con B |
| D | Escribir el piso en letra real (mismo umbral) | error 5 | ~15 min · ~20 mil tokens | SÍ, después de B |
| E | Análisis de referencia con el tamaño en px de letra real | claridad | ~20 mil tokens | sale con B |
| — | Claude para medir tamaños de rutina | — | ~70 mil tokens cada 6 cuadros | NO |
| — | Cambiar el piso o el 85 % ahora | — | — | NO todavía |

Los costos son estimados. Todo junto: ~3 h y ~300 mil tokens una sola vez; después corre solo, sin gastar tokens.

**Recomendación:** A + B + C juntos en el PLAYGROUND y probarlo con una tanda ya entregada, sin re-renderizar. El riesgo real hoy es chico (~8 % a favor del texto chico), así que puede quedar como UPGRADE PENDIENTE si hay una tanda en curso.

## 5 · Qué puede pasar si se cambia sin probar

Todo esto lo vi en la prueba o en el código; no hay nada supuesto. El plan completo está en `PLAYGROUND/_pg/pruebas/k_ocr/PLAN-TAMANO-TEXTO.md`.

1. **Se frenan entregas sin motivo.** El control de tamaño es el paso 11 del cierre: si da rojo, la pieza no se entrega.
2. **Los números están calibrados en «caja».** Si se mide la letra real con los mismos números, el piso pide 46 px en vez de ~35 y muchos subtítulos que hoy pasan darían rojo.
3. **Contar píxeles falla en fondos difíciles.** En esta prueba dio 1-5 px en el frasco de b29, nada en la caja de b24 y un número dudoso en «misma pregunta».
4. **Letra clara u oscura.** Puede medir el borde o la caja en vez de la letra.
5. **El OCR a veces junta dos renglones** en una sola caja (casos de hasta ×3,9).
6. **Otros scripts usan el mismo número** (`clasificar_texto` y `eventos_video`, para reconocer el subtítulo). Si se cambia, se puede romper la separación entre subtítulo y cartel.
7. **Hay números viejos guardados** en unidad de caja (cachés y análisis ya hechos).
8. **La separación por clase necesita otros datos:** sin voz o sin esos archivos, no hay separación.
9. **La copia del PLAYGROUND está atrasada:** al pasar al vigente se pisarían cambios.
10. **Las reglas escritas quedan contradiciendo al sistema** («0,024 = 46 px»).
11. **El cierre puede tardar más:** hay que medirlo.

**Lo que tiene que tener la prueba:**

1. Comparar el control viejo con el nuevo sobre piezas ya entregadas y listar cuáles cambian de verde a rojo o al revés, con el motivo.
2. Incluir los dos estilos de subtítulo.
3. Incluir una referencia sin voz y una con el envase en cuadro.
4. Medir el tiempo del cierre antes y después.
5. Cambiar los umbrales recién después, y decidirlo con vos.

**Qué tenés que decidir:**

1. ¿A + B + C ahora en el PLAYGROUND, o lo anoto como UPGRADE PENDIENTE?
2. ¿El piso de lectura en letra real queda en ≈ 35 px o se sube? Recomiendo dejarlo hasta medir con A + B.
