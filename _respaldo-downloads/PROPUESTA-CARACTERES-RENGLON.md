# Caracteres por renglón en carteles — propuesta (22-10)

Gemelo de `PROPUESTA-CARACTERES-RENGLON.pdf`. Muestras en `Downloads/MUESTRA-CARACTERES-RENGLON/`.

## En 30 segundos

- Hoy el tamaño del cartel lo fija el renglón más largo, al 75 % del ancho (22-10). Cuantos más caracteres tiene ese renglón, más chica queda la letra.
- En el sistema hay 4 anchos distintos, y la regla del 22-10 todavía no está en el código.
- Con el máximo de hoy (15 caracteres), un cartel en MAYÚSCULA queda con letra de 58 px: más chica que el subtítulo (63/85).
- Propuesta: mínimo 5 · ideal 7 a 11 · máximo 13 en mayúscula / 15 en minúscula. Un solo ancho (810 px) para todo texto que no es subtítulo.

## Lo que hay hoy

| Qué | Valor | Desde | ¿En el código? |
|---|---|---|---|
| Tamaño del cartel | renglón más largo al 75 % (810 px) | 22-10 | No, se hace a mano |
| Máximo por renglón | 15 caracteres; 16 o más → 2 renglones parejos | 22-10 | No, y ningún control lo mide |
| Máximo de renglones | 3 | 21-10 | Sí (control) |
| Si no entra | se reescribe más corto, un solo encuadre | 22-10 | No: el código parte en fases |
| 2.º renglón | dice algo | 20-10 | No |
| Tope | 200 px de mayúscula | 22-10 | A medias |
| Mínimo por tipografía | Inter Bold 40/45 compensado | 22-10 | Sólo en el PLAYGROUND |
| Renglones juntos | interlineado del texto base | 22-10 | Sí (control) |

### Tus indicaciones del 20 al 22-10

| Día | Qué dijiste | ¿Sigue? |
|---|---|---|
| 20-10 | «cartel muy chico» · «fs 70 fijo» | pisado el 22-10 |
| 20-10 | «ts 85/95 según el renglón con más caracteres» | origen de la regla del 22-10 |
| 20-10 | «DÍA 1 → DÍA 30 en un renglón» · gráficos y comentarios a 4/5 del ancho | sigue; el 4/5 está sin resolver |
| 21-10 | «ningún cartel de 4 renglones» · «jamás textos menores que el sub» | 3 renglones sigue · «≥ sub» pisado para el cartel |
| 21-10 | «como ayer, SOLO para cartel» · texto largo → cartel con fondo y palabras rojas | pisado o parcial el 22-10 |
| 22-10 | «desde NO ES TU FAMILIA, bajar línea» · «JAMÁS cartel con fondo en consecutivo» | vigente |
| 22-10 | «demasiado largo → uno más corto» · «renglones siempre juntos» | vigente |
| 22-10 | «renglón más largo al 75 %» · «piso Inter Bold 40, estándar 45» | vigente |

### Fricciones

1. **Cuatro anchos:** 810 (regla) · 784 (estándar 07-10 y código por defecto) · 864 (armador de carteles) · 969 (presets).
2. **La regla del 22-10 se hace a mano** con `--ancho-pct 75`. Una regla del 18-10 lo prohíbe, y además ese flag apaga el piso del subtítulo.
3. **La tabla del 22-10 no dice si cuenta en mayúscula o en minúscula.** «15 car. ≈ 78 px» vale en minúscula. En MAYÚSCULA da 58 (Poppins) o 65 (Inter): más chico que el subtítulo.
4. **Fases contra «un solo encuadre»:** el código parte en fases por su cuenta.
5. **«16 caracteres → 2 renglones»** choca con los presets (hasta 34 letras) y con «DÍA 1 → DÍA 30» (15).
6. **El tope de 200 tiene tres definiciones.**
7. **Ningún control mide los caracteres ni el 75 %.** El control de tamaño sigue con 49 px ±10 %.
8. **H59/H60 `_DECISIONES`** todavía dicen «fs 70 FIJO».
9. **Gráficos y comentarios: 4/5 del ancho contra todo el ancho**, sin resolver.

## La cuenta (alto de la mayúscula al 75 %)

| Car. | Poppins MAYÚS. | Poppins minúsc. | Inter MAYÚS. | Anton |
|---|---|---|---|---|
| 5 | 156 | 200 (tope) | 196 | 200 (tope) |
| 7 | 120 | 151 | 140 | 200 (tope) |
| 9 | 92 | 118 | 109 | 158 |
| 11 | ≈88 | 96 | 89 | ≈150 |
| 13 | 73 | 81 | 75 | 127 |
| 15 | **58** | 71 | **65** | 104 |
| 18 | **≈54** | 59 | **54** | 92 |
| 21 | **47** | ≈50 | **≈46** | 78 |

Subtítulo: CHICO 63 · GRANDE 85. En negrita, lo que queda más chico que el subtítulo CHICO.

## Propuesta

| | Caracteres del renglón más largo | Letra (Poppins MAYÚS.) | Para qué |
|---|---|---|---|
| **MÍNIMO** | 5 (menos, sólo palabra o número suelto, al tope de 200) | 156 px | ningún renglón «pedazo»; cartel partido parejo |
| **IDEAL** | 7 a 11 | 88-120 px | más grande que el sub GRANDE (85) |
| **MÁXIMO** | 13 en MAYÚSCULA · 15 en minúscula | ≈71-73 px | nunca más chico que el sub CHICO (63) |

Lo que acompaña a la escala:

- **a.** Un solo ancho de 810 px para todo texto que no es subtítulo.
- **b.** Se cuentan caracteres con espacios y signos; la tilde no suma.
- **c.** Tope: 200 px de mayúscula.
- **d.** Máximo 3 renglones; si no entra, se reescribe.
- **e.** El mínimo por tipografía queda siempre por debajo.
- **f.** Las tipografías angostas usan el mismo máximo (el 75 % ya las agranda).

Muestras: [3a mínimo 5](MUESTRA-CARACTERES-RENGLON/3a-minimo-5.png) · [3b ideal 10](MUESTRA-CARACTERES-RENGLON/3b-ideal-10.png) · [3e máximo 13](MUESTRA-CARACTERES-RENGLON/3e-maximo-13.png) · [3c máximo de hoy 15](MUESTRA-CARACTERES-RENGLON/3c-maximo-15.png) · [3d tres renglones](MUESTRA-CARACTERES-RENGLON/3d-tres-renglones.png) · escaleras [Poppins](MUESTRA-CARACTERES-RENGLON/1-escalera-poppins.png) y [Anton](MUESTRA-CARACTERES-RENGLON/2-escalera-anton.png).

## Cómo se aplicaría

1. Una sola función que reparte el texto en renglones y calcula el tamaño. Otra sesión está armando `--tamano-por-renglon` en el PLAYGROUND: hay que sumarse a ese trabajo, no hacer otro.
2. Un control nuevo en el cierre: caracteres, ≤3 renglones, ancho 75 % ±2 % y mínimo por tipografía.
3. Llevar los 4 anchos a 810, sacar las fases automáticas y actualizar el control de tamaño.
4. Probar sobre piezas entregadas, sin re-renderizar.

Estimado: ~2 h y ~200 mil tokens una sola vez, en el PLAYGROUND.

## Qué tenés que decidir

1. ¿Un solo ancho de 810 px para todo lo que no es subtítulo? Recomiendo sí.
2. ¿Máximo 15 para todo, o 13 en MAYÚSCULA / 15 en minúscula? Recomiendo 13/15. Si querés el cartel siempre más grande que el sub GRANDE, el máximo baja a 10-11.
3. ¿Mínimo de 5 por renglón, salvo palabra o número suelto? Recomiendo sí.
4. ¿Ideal de 7 a 11 como objetivo al escribir? Recomiendo sí.
5. ¿La misma escala para texto eventual, presets, rótulos y placas? Recomiendo sí.
6. Gráficos y comentarios: ¿4/5 del ancho o todo el ancho?
