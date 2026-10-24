# Cartel inicial: ¿arriba o abajo de la cara? (22-10 noche)

Gemelo de `MUESTRA-LIMITE-CARTEL-INICIAL-ABAJO.pdf`. Complementa `MUESTRA-LIMITE-CARTEL-INICIAL.pdf`, que sólo probó ARRIBA. Las imágenes están en `Downloads/MUESTRA-LIMITE-CARTEL-INICIAL-ABAJO/`: cada una muestra ARRIBA a la izquierda y ABAJO a la derecha. Las medidas, en `_datos.json`.

Condiciones: mismo cuadro real (FOUNDER-H59, F1), mismos textos (ideas A y B, de 15 a 45 caracteres) y mismas tipografías (Poppins Bold y Anton). Renglón más largo al 75 % (810 px), máximo 15 caracteres por renglón y 3 renglones. Posición según la regla del 22-10 noche: arriba = centro entre y=0 y el pelo (y=195); abajo = centro entre la barbilla y y=1920 (y=1485). Sin zona segura.

## En 30 segundos

1. Espacio libre: **arriba 390 px** (techo → pelo) · **abajo 870 px** (barbilla → piso).
2. **Abajo entran los 28 casos**, incluso 45 caracteres en 3 renglones con Anton; el aire más chico es 115 px.
3. **Arriba se cortan 9 de 28** contra el borde: todos los de 3 renglones con Anton y uno con Poppins (B-30).
4. El límite total depende del lado. **Abajo** sólo manda el máximo por renglón: 3 × 15 ≈ 45 caracteres. **Arriba** sigue el ~30 en 2 renglones del otro PDF.

## Por decidir

**Con el cartel abajo, ¿dónde va el subtítulo mientras dura el cartel?** El sub va pegado a la cabeza del lado con más aire, que también es abajo; no puede saltar de altura ni superponerse con el cartel (22-10 noche, punto 5).

1. **Los dos abajo (recomendado):** sub pegado al cuello y el cartel debajo del sub. 870 px alcanzan para un sub de 2 renglones (~200 px) y un cartel de 3 (~540 px). Falta la muestra.
2. **Sub arriba en todo el video**, aunque ese lado tenga menos aire.
3. **Sin sub mientras está el cartel:** una sola lectura en ese tramo.

## Casos con problema (arriba). Abajo, los 28 quedan libres.

| idea | renglones | tipografía | car. | mayúsc. px | ARRIBA | aire ABAJO |
|---|---|---|---|---|---|---|
| A | NO COMPRES / UN APARATO / $200.000 | Anton | 30 | 147 | se corta | 158 px |
| A | NO PAGUES / $200.000 POR / UN AURICULAR | Anton | 35 | 131 | se corta | 195 px |
| A | ANTES DE PAGAR / $200.000 POR / UN AURICULAR | Anton | 40 | 115 | se corta | 224 px |
| A | … / AURICULAR, MIRÁ | Anton | 46 | 107 | se corta | 225 px |
| B | TU ANTES / Y DESPUÉS / EN 30 DÍAS | Poppins | 29 | 108 | se corta | 236 px |
| B | TU ANTES / Y DESPUÉS / EN 30 DÍAS | Anton | 29 | 174 | se corta | 115 px |
| B | ANTES Y / DESPUÉS EN 30 / DÍAS DE USO | Anton | 33 | 127 | se corta | 202 px |
| B | MIRÁ EL ANTES / Y DESPUÉS EN / 30 DÍAS DE USO | Anton | 41 | 123 | se corta | 178 px |
| B | MIRÁ EL ANTES Y / DESPUÉS DE ELLA / EN SOLO 30 DÍAS | Anton | 47 | 111 | se corta | 201 px |

Nota: el otro PDF centraba arriba en y=255 con 110 px de borde (regla anterior). Por eso allá algunos de estos casos dicen «tapa la cara» y acá «se corta en el borde».
