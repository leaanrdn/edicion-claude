# FICHA v11c · CTA AMARILLO

## Recursos independientes (se usan solos o juntos)
- **TEXTO EVENTUAL CTA AMARILLO** · palabra clave entre comillas Inter 900 MAYÚS 105 px amarillo (255,212,0) que SUBE 170 px con desenfoque 14→0 (0,5 s) justo debajo del sub y se queda; sin caja · la palabra que el espectador debe leer/escribir («COMENTARIOS»). Se usa solo. ⚠ choca con: una sola lectura (convive con el sub); ≤1 acento (amarillo); `cartel_contraste` sobre camisa clara.
- **SUB INTER 700 74 px** · minúscula, tracking −3 %, y = mentón+178, pegado sobre el eventual · tramo del CTA.
- **Qué es**: TEXTO EVENTUAL de CTA: la palabra clave entre comillas, ultra-bold MAYÚS, amarillo, que SUBE desde abajo con desenfoque justo debajo del sub y se queda.
- **Cuándo**: la palabra que el espectador tiene que leer/escribir: «te lo dicen estos COMENTARIOS» (crudo F ad6/03, 18,58). La ref: «comentá PÁGINAS».
- **Dónde**: debajo del sub, pegado: sub y = mentón + 178 (1038); eventual y = sub + 109 (1147); centrado x 540; mentón de F ≈ 860, no toca la cara.
- **Tiempos**: arranca 2 cuadros antes del cambio de sub; sube 170 px → 0 en 0,50 s ease-out cúbica (sin rebote: en la ref no se ve); blur 14 → 0 en 9 cuadros; opacidad 35 → 100 % en 5 cuadros; queda 1,0 s hasta el final del clip (la ref 1,8 s).
- **Letra**: sub Inter 700 minúscula 74 px, tracking −3 %; eventual Inter 900 MAYÚS 105 px, tracking −4 %, comillas rectas, amarillo (255,212,0), sombra (blur 8, 50 %); sin caja.
- **Cómo se hizo**: `eventual_lote1.py v11c` (PIL: capa RGBA, `place()` con blur premultiplicado + opacidad + dy por cuadro).
- **Regla/gate que toca**: ≤1 acento ✔ (amarillo, sub blanco); sin caja ✔; «UNA lectura por tramo» ✘ (sub y eventual conviven: la ref lo hace; choque declarado); «cartel_contraste»: amarillo sobre camisa beige claro, la sombra lo sostiene pero con menos contraste que en la ref (camisa oscura): revisar en el gate real.
- **Costo**: 2,7 s de CPU (3,0 s de video); sin GPU.
- **Difiere de la ref**: palabra más larga (COMENTARIOS 13 car. con comillas vs PÁGINAS 9): cuerpo 105 px en lugar de ≈126 y 81 % del ancho; sin los 3 chips; sin el zoom lento del a-roll; 1,0 s en pantalla en vez de 1,8 s (el clip termina).

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,00 s -> **3,12 s**; termina con «comentarios» (voz termina 19,42). Script `_scripts/g10_v11c.py v11c` (copia del anterior, sin tocar el resto).
- solo +0,12 s de silencio final.
