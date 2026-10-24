# FICHA v09d · EVENTUAL EN 2 TAMAÑOS

## Recursos independientes (se usan solos o juntos)
- **TEXTO EVENTUAL EN CONJUNTO (2 tamaños)** · el sub serif chico («gotero») queda y debajo entra UNA palabra grande MAYÚS de la misma familia («SUBLINGUAL», 44-50 % del ancho), pop seco de 1 cuadro 4 cuadros antes de la palabra, 0,8 s; un solo conjunto por encuadre · nombre/atributo que define el producto. ⚠ choca con: «UNA lectura por tramo» (sub y eventual conviven 0,8 s).
- **SUB INSTRUMENT SERIF CHICO** · sub serif Regular 90 px minúscula blanco con sombra, seco, y = mentón+183 · tramo normal; solo es un estilo de sub (Instrument Serif sólo GRANDE en la casa → ⚠ choca con: «Instrument Serif sólo GRANDE»).
- **Qué es**: TEXTO EVENTUAL que rompe el tamaño del sub: el sub serif chico queda y debajo aparece UNA palabra grande de la misma familia (nombre/atributo del producto).
- **Cuándo**: la palabra que define el producto: «gotero SUBLINGUAL» (19,92 del crudo C). La ref lo hace con el nombre del programa.
- **Dónde**: pecho. Sub chico y = mentón + 183 (1083); grande y = mentón + 255 (1155); centrado en x 540; mentón de C ≈ 900: no toca la cara.
- **Tiempos**: entrada SECO de 1 cuadro, 4 cuadros antes de la palabra oída (igual que la ref); 0,8 s; salida seca.
- **Letra**: Instrument Serif Regular. Sub 90 px minúscula; grande 105 px MAYÚS (540 px de ancho para 11 letras en la ref; «SUBLINGUAL» da 477 px, 44 %), trazo 1 px, blanco, sombra (blur 8, 55 %). Sin caja.
- **Cómo se hizo**: `eventual_lote1.py v09d` (PIL, cuadro a cuadro). Tamaños calculados con `fit_size` contra los px de la ref.
- **Regla/gate que toca**: TEXTO EVENTUAL ✔ (ligado a la palabra, sin caja); «UNA lectura por tramo»: aquí el sub chico queda (la ref lo hace) → choque leve declarado: el sub y el eventual conviven 0,8 s. Sin acento de color.
- **Costo**: 1,8 s de CPU (3,0 s de video); sin GPU.
- **Difiere de la ref**: palabra distinta («SUBLINGUAL» en vez de «EXPONENCIAL», porque C no dice «Mentra»); el grande es algo menos pesado (Instrument Serif sólo tiene Regular); agregamos la vuelta del sub (la ref corta al split).

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Terminaba en «...siete activos:» (colon, la lista seguía). Ahora hasta «selenio» (26,74 de C): 3,00 -> 7,70 s, sub con cada activo. Script `g12_v09d.py`.

## G13 (23-10 noche) · revisión del coordinador
- Vitaminas en mayúscula en el sub: «B6», «B9», «B12», «vitamina C» (salían «b6», «vitamina c»). Mismo script `g12_v09d.py v09d` (editado). Backup `nuestro_antes-g13.mp4`.
