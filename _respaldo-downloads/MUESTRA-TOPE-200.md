# Muestras: el tope de 200 (22-10)

Tres definiciones distintas: (1) 15-10, H35 ad6 muestra A: «75 % / tope 200» y `RG_TOPE = 200` en texto_pantalla.py:816 = **fs 200** (≈142 px de mayúscula en Poppins ExtraBold); (2) 17-10, cuerpo H40 LOTAPA (SUBS línea 605): «TOPE de letra fs 200 (≈141 px de alto)»; (3) 22-10, tabla del cartel (SUBS línea 720): «1-5 car. 200 px (tope)» = **200 px de mayúscula** (fs≈284).

| palabra | versión | mayúscula px | ancho px (%) | caja % pantalla | cara / pelo |
|---|---|---|---|---|---|
| NO | Sin tope (75 % del ancho) | 390 | 810 (75.0) | 15.6 | no toca la cara, ROZA el pelo |
| NO | Tope fs 200 (lo que hace hoy el código) | 142 | 293 (27.1) | 2.0 | no toca la cara ni el pelo |
| NO | Tope 200 px de mayúscula (lo que dice la regla) | 200 | 417 (38.6) | 4.1 | no toca la cara ni el pelo |
| 30 | Sin tope (75 % del ancho) | 480 | 810 (75.0) | 20.0 | TAPA la cara (5 % de la cara) |
| 30 | Tope fs 200 (lo que hace hoy el código) | 142 | 238 (22.0) | 1.7 | no toca la cara ni el pelo |
| 30 | Tope 200 px de mayúscula (lo que dice la regla) | 200 | 338 (31.3) | 3.5 | no toca la cara ni el pelo |
| DÍA 1 | Sin tope (75 % del ancho) | 252 | 808 (74.8) | 13.8 | no toca la cara ni el pelo |
| DÍA 1 | Tope fs 200 (lo que hace hoy el código) | 142 | 450 (41.7) | 4.3 | no toca la cara ni el pelo |
| DÍA 1 | Tope 200 px de mayúscula (lo que dice la regla) | 200 | 641 (59.4) | 8.7 | no toca la cara ni el pelo |
| OÍDO | Sin tope (75 % del ancho) | 223 | 809 (74.9) | 12.3 | no toca la cara ni el pelo |
| OÍDO | Tope fs 200 (lo que hace hoy el código) | 142 | 509 (47.1) | 4.9 | no toca la cara ni el pelo |
| OÍDO | Tope 200 px de mayúscula (lo que dice la regla) | 200 | 727 (67.3) | 9.9 | no toca la cara ni el pelo |
| STOP | Sin tope (75 % del ancho) | 221 | 809 (74.9) | 8.9 | no toca la cara ni el pelo |
| STOP | Tope fs 200 (lo que hace hoy el código) | 142 | 516 (47.8) | 3.6 | no toca la cara ni el pelo |
| STOP | Tope 200 px de mayúscula (lo que dice la regla) | 200 | 737 (68.2) | 7.3 | no toca la cara ni el pelo |
| BASTA | Sin tope (75 % del ancho) | 171 | 807 (74.7) | 6.8 | no toca la cara ni el pelo |
| BASTA | Tope fs 200 (lo que hace hoy el código) | 142 | 667 (61.8) | 4.7 | no toca la cara ni el pelo |
| BASTA | Tope 200 px de mayúscula (lo que dice la regla) | 171 | 807 (74.7) | 6.8 | no toca la cara ni el pelo |

**Recomendación:** una sola definición = alto de mayúscula en px, número 140 (lo entregado y aprobado en H35/H40).
**Pregunta:** ¿UN tope de 140 px (hoy) o 200 px (regla)?

Imágenes: Downloads/MUESTRA-TOPE-200/