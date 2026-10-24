# FICHA v01b · PALABRA REPETIDA EN HUECOS

## Recursos independientes (se usan solos o juntos)
- **TEXTO EVENTUAL EN CONJUNTO (palabra repetida en huecos)** · cada mención dicha = un golpe MAYÚS Inter 800 blanco (110 px de cap) en un hueco distinto junto a la cabeza (nunca sobre la cara), entra SECO en la palabra y los golpes se acumulan y salen juntos; un conjunto por encuadre · palabra o cifra que se repite hablando («15 … 15»). Sin caja.
- **SUB 1 PALABRA POR BLOQUE** · Inter 600 minúscula 60 px, seco, que salta la palabra repetida (para no duplicar la lectura) · tramo previo/posterior. Independiente del conjunto.
- **Qué es**: TEXTO EVENTUAL de una palabra repetida: cada mención dicha = un golpe visual en un hueco distinto del cuadro (junto a la cabeza, nunca sobre la cara); los golpes se acumulan y salen juntos.
- **Cuándo**: una palabra que se repite hablando. En D: «15 gotas a la mañana y 15 gotas a la noche» (8,58 y 10,04 del crudo). La ref: «muy, muy, muy buen contenido».
- **Dónde**: arriba-derecha (830, 250) y a la izquierda del pelo pegado (300, 545); el pelo de D arranca en y 460 y x 400-760, no se tapa nada de la cara. Sub previo y 1210 (mentón 940 + 270).
- **Tiempos**: entrada SECO, 0 cuadros, en el inicio de cada «15»; permanecen hasta 10,78 (2,2 s el 1.º, 0,7 s el 2.º).
- **Letra**: Inter 800, mayúscula 110 px (151 px de cuerpo), blanco, sombra (blur 8, 40 %). Sub: Inter 600 minúscula 60 px, 1 palabra por bloque, seco. Sin caja.
- **Cómo se hizo**: `eventual_lote1.py v01b` (PIL, cuadro a cuadro). Los bloques de sub salen de las palabras del transcript de D; el sub salta los «15».
- **Regla/gate que toca**: sin caja ✔, blanco ✔, sin acento ✔; «UNA lectura por tramo»: el sub no repite el «15» ✔; `cartel_contraste` y gates de cabeza sin correr (muestra, no pieza).
- **Costo**: 1,9 s de CPU (3,0 s de video); sin GPU.
- **Difiere de la ref**: 2 golpes en lugar de 3 (D sólo dice «15» 2 veces; no se inventa un 3.º); el 3.er hueco (abajo-der) queda libre; el ritmo es más lento (1,46 s entre golpes vs 0,47 s) y los dos salen juntos a los 2,2 s; el sub sigue corriendo (salvo el «15»), en la ref se apaga; sin la píldora índigo del final.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,00 s -> **3,28 s**; termina con «noche,» (coma + silencio 11,18-11,52). Script `_scripts/g10_x2.py` (copia del anterior, sin tocar el resto).

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Fin en ORACIÓN (Whisper medium sobre nuestro.mp4): termina en «...y 15 gotas a la noche debajo de la lengua» (12,88 de D). Antes en «a la noche». 3,28 -> 4,95 s; sub +«debajo / de la / lengua». Script `g12_x2.py`.

## G13 (23-10) · revisión del coordinador
- 1.er «15» movido a la derecha, de cx=830 a cx=895 (y=250 igual). Medido en el render: tinta de la cifra x821-970; bulbo de la lámpara hasta x≈671 (brillo > 235) y soporte hasta x≈735 → separación ≥ 86 px del soporte y ≈ 150 px del bulbo (antes 17 px); 110 px al borde derecho (≥ 30). El 2.º «15» y todo lo demás sin cambios. Script `g13_x2.py`.
