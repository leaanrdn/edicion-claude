# STICKER_MARCA (réplica fiel v16) — detalle capa por capa en ESPEC.md

## Recursos independientes (se usan solos o juntos)
- **STICKER DE MARCA** · pastilla blanca redondeada (548×150, 51 % del ancho) con logo/frasco + nombre, DEBAJO del sub, +3 cuadros tras la palabra, fantasma→sólida 6 cuadros y sale con fundido · marca, ingrediente u objeto que se presenta/nombra. Solo funciona sobre cualquier sub.
- **TEXTO EVENTUAL EN CONJUNTO (2 renglones)** · «estas son tres» blanco SemiBold + «razones/Mentra.» amarillo #FFD21A ExtraBold, entran con desenfoque 5 cuadros; el 2.º renglón se reemplaza SECO al cambiar la frase · cuando una frase tiene una palabra clave (la marca) que remata el renglón. ⚠ choca con: sub de la casa (animación según modo; REVELA sí, desenfoque no está en el catálogo) y 1 sola lectura (réplica).
- **ZOOM RESPIRANDO** · empuje 1,00→1,185 hasta el cambio de frase, vuelve a 1,00 y 2.º empuje →1,16, ease-in-out, origen (540,800), nunca <1,0 · tramos de frase larga sin cortes para dar vida al plano fijo. Se usa solo.
- **Qué es**: sub de 2 renglones (1.º blanco, 2.º AMARILLO ExtraBold, entran con desenfoque) + pastilla blanca redondeada con el logo DEBAJO, que entra 3 cuadros después del 2.º renglón y vive < 1 s.
- **Cuándo**: marca, ingrediente u objeto que se presenta/nombra (Leandro 23-10: «puede ser para un ingrediente también o algún objeto que se presenta/nombra»). En la muestra: «para probar Mentra.» Clip: H46 ad8/01 (no el C de la lista: en C «Mentra» abre la frase y no hay renglón previo que la preceda; acá «Mentra» cae en el 2.º renglón como en la ref). SIN cuadros congelados (g11): el clip real termina 0,5 s después de la pastilla, así que la pastilla vive acotada (ver Tiempos).
- **Dónde** (lienzo 1080): sub 1.º renglón mentón+205 px, 2.º +82 px; pastilla 548×150 centrada, 190 px bajo el 2.º renglón (≈ y 1480); solape con cabeza 0 px².
- **Tiempos**: pastilla +3 cuadros tras «Mentra.» (5,82 s del clip); fantasma→sólida 6 cuadros (esc. 0,93→1); sólida 0,1 s; salida 5 cuadros (vida total 0,47 s, ref 0,87 s + 7 cuadros de salida: no cabe en el material real, declarado). Termina en el silencio final del clip (voz acaba 6,14; clip 6,43 → 3,13 s de muestra).
- **Letra**: Montserrat SemiBold blanca (px ajustado a 462 px de ancho) · ExtraBold #FFD21A (435 px) · sombra suave; pastilla: Montserrat ExtraBold 78 px #18181C.
- **Cómo se hizo**: `_scripts/replica_placas.py STICKER_MARCA` (+ `placas_lib.py`).
- **Regla/gate**: sub fuera de la casa a propósito (réplica); 1 solo acento (amarillo). Producto en cuadro: el frasco va en la pastilla (real, `AVATARS/productoMentra.png`).
- **Zoom (G2)**: el a-roll respira como en la ref (fondo medido con ORB a 30 fps): empuje 1,00→1,185 hasta el cambio de frase, vuelve a 1,00 en 0,65 s, 2.º empuje →1,16 sobre «Mentra.»; origen (540,800); nunca <1,0. Declarado: sin luz/reencuadre previo, 2 frases en vez de 5.
- **Costo**: 10,5 s CPU.
- **Diferencia con la ref**: sólo el contenido (nuestra marca/frase). Se copia posición, tamaño, estilo, tiempos.
