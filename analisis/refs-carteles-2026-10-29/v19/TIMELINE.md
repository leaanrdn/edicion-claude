# v19 — 3 Efectos de Sonido que utilizo en todos mis videos.1) Riser- Sirve para generar tensión justo a.mp4
47.2 s · 720x1280 · 30.0 fps · idioma es
Coordenadas en LIENZO 1080x1920, PRIMERO respecto del ENCUADRE: techo y=0 · piso y=1920 · laterales x=0 y x=1080 (Leandro 23-10); la zona respecto de la cabeza/cuerpo también vale, de complemento. Mecánico: interpretar, no creer a ciegas.

## Habla (Whisper medium; tramos por pausa ≥0,35 s)
[0.00–3.02] Tres efectos de sonido que no pueden faltar en tus videos.
[3.32–3.80] Riser.
[3.98–7.08] Sirve para generar tensión justo antes de destacar algo.
[7.22–8.76] Pero ojo, no hay que abusar.
[8.86–11.36] Con usarlo una o dos veces por video, alcanza.
[11.46–16.74] Lo que yo hago es combinar un riser largo con uno corto y justo en el pico sumo un whoosh.
[18.18–20.30] Lo que me lleva al segundo sonido.
[20.46–20.94] Whooshes.
[20.98–23.26] Pero no el típico que ya escuchaste mil veces.
[24.36–26.62] Sirven para acompañar el movimiento de una acción.
[26.86–28.16] Estos son los que más uso.
[30.76–31.68] Por último,
[32.06–32.30] clics.
[32.50–34.08] Por favor, no uses más este.
[35.12–36.72] Mejor usa estilo iPhone
[37.34–39.68] o estos que tienen más personalidad.
[42.48–47.08] Y si querés una carpeta con efecto de sonido, comentá la palabra sonido y te lo mando por privado.

## Cortes de plano (escena ffmpeg) — 12 seguros (≥0.35) · 24 dudosos 0,15-0,35 (zoom seco, flash, movimiento o corte suave)
(c<n> = n.º de cuadro del video a 30 fps, desde c0; el corte cae en el 1.er cuadro del plano nuevo)
seguros: 2.97 c89 · 3.17 c95 · 3.87 c116 · 18.27 c548 · 18.47 c554 · 20.23 c607 · 20.90 c627 · 30.90 c927 · 31.10 c933 · 32.30 c969 · 42.23 c1267 · 42.43 c1273
dudosos: 3.00 c90(0.28) · 3.03 c91(0.33) · 3.07 c92(0.16) · 3.10 c93(0.15) · 7.10 c213(0.30) · 8.83 c265(0.20) · 11.37 c341(0.20) · 18.30 c549(0.28) · 18.33 c550(0.28) · 18.37 c551(0.20) · 18.40 c552(0.18) · 23.23 c697(0.20) · 24.23 c727(0.15) · 26.67 c800(0.20) · 28.23 c847(0.24) · 30.93 c928(0.28) · 30.97 c929(0.32) · 31.00 c930(0.18) · 34.03 c1021(0.19) · 39.53 c1186(0.25) · 42.27 c1268(0.27) · 42.30 c1269(0.34) · 42.33 c1270(0.20) · 42.37 c1271(0.23)
duración de plano: mediana 1.20 s · min 0.20 · max 14.40 · 13 planos

## Por tramo entre cortes: persona (YOLO pose) + zoom (escala ORB acumulada)
persona: techo→pelo / ojos / mentón≈ / hombros = y en px desde el techo · mentón→piso px · lateral→cuerpo px (izq y der) · ancho caja persona % · n = personas · zoom: escala acumulada en el tramo (medida cada 1 cuadros (0.033 s)); salto = ≥4 % en un paso o en 2 pasos seguidos del mismo lado (≤ 0.07 s: zoom SECO; más lento = progresivo) · 25-10: ZOOM medido en el FONDO (persona y textos tapados) contra el 1.er cuadro del plano; salto = ≥6 % en ~0,1 s (SECO ≤ 0,2 s)
[0.00–2.97] techo→pelo 374 · ojos 560 · mentón≈702 (→piso 1218) · hombros 984 · lateral izq→cuerpo 25 · cuerpo→lateral der 50 · cara x≈535 · ancho 94 % · n=1 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×0.77 (-7.9 %/s) · min ×0.75 máx ×1.00 · SALTOS 0.27→0.37 ×0.94 SECO · PROGRESIVO 0.07→0.70 ×0.85 (-24 %/s)
[2.97–3.17] SIN PERSONA en 100 % de los cuadros (b-roll / placa / pantalla / mano?) · zoom ? (sin fondo ni cabeza medibles: 20 puntos)
[3.17–3.87] SIN PERSONA en 100 % de los cuadros (b-roll / placa / pantalla / mano?) · zoom [fondo] neto ×1.00 (quieto)
[3.87–18.27] techo→pelo 368 · ojos 580 · mentón≈758 (→piso 1162) · hombros 1001 · lateral izq→cuerpo 14 · cuerpo→lateral der 42 · cara x≈536 · ancho 95 % · n=2 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×0.94 (-0.4 %/s) · min ×0.88 máx ×1.25 · SALTOS 7.00→7.13 ×0.79 SECO 8.73→8.83 ×1.09 SECO 11.27→11.37 ×0.83 SECO · PROGRESIVO 3.93→4.40 ×1.13 (+27 %/s) 4.73→5.27 ×1.08 (+15 %/s) 10.13→10.40 ×1.07 (+25 %/s) 14.87→15.20 ×0.93 (-20 %/s) 15.43→16.03 ×1.09 (+16 %/s) 16.60→17.80 ×0.91 (-7 %/s) · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) 4.00 ×1.06 16.60 ×0.92
[18.27–18.47] techo→pelo 360 · ojos 565 · mentón≈702 (→piso 1218) · hombros 985 · lateral izq→cuerpo 33 · cuerpo→lateral der 30 · cara x≈516 · ancho 94 % · n=1 · zoom ? (sin fondo ni cabeza medibles: 0 puntos)
[18.47–20.23] techo→pelo 364 · ojos 557 · mentón≈704 (→piso 1216) · hombros 976 · lateral izq→cuerpo 14 · cuerpo→lateral der 52 · cara x≈512 · ancho 94 % · n=1 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×0.96 (-2.2 %/s) · min ×0.91 máx ×1.01 · PROGRESIVO 19.07→19.50 ×0.94 (-14 %/s)
[20.23–20.90] SIN PERSONA en 100 % de los cuadros (b-roll / placa / pantalla / mano?) · zoom [fondo] neto ×1.00 (quieto)
[20.90–30.90] techo→pelo 365 · ojos 568 · mentón≈730 (→piso 1190) · hombros 988 · lateral izq→cuerpo 11 · cuerpo→lateral der 28 · cara x≈546 · ancho 95 % · n=3 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×0.95 (-0.5 %/s) · min ×0.88 máx ×1.29 · SALTOS 21.03→21.17 ×1.09 SECO 23.13→23.23 ×0.84 SECO 28.13→28.23 ×0.76 SECO · PROGRESIVO 20.97→21.90 ×1.17 (+18 %/s) 21.90→22.50 ×0.91 (-14 %/s) 24.07→24.43 ×1.07 (+19 %/s) 24.67→24.93 ×0.93 (-25 %/s) 26.10→26.57 ×0.94 (-13 %/s) 28.63→30.87 ×1.08 (+3 %/s) · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) 26.57 ×1.12 28.57 ×1.07
[30.90–31.10] SIN PERSONA en 100 % de los cuadros (b-roll / placa / pantalla / mano?) · zoom ? (sin fondo ni cabeza medibles: 13 puntos)
[31.10–32.30] SIN PERSONA en 100 % de los cuadros (b-roll / placa / pantalla / mano?) · zoom [fondo] neto ×1.00 (quieto)
[32.30–42.23] techo→pelo 364 · ojos 577 · mentón≈741 (→piso 1179) · hombros 998 · lateral izq→cuerpo 30 · cuerpo→lateral der 46 · cara x≈508 · ancho 92 % · n=2 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×0.93 (-0.7 %/s) · min ×0.89 máx ×1.10 · SALTOS 39.53→39.90 ×1.06 rápido · PROGRESIVO 33.80→34.60 ×0.88 (-16 %/s) 34.60→34.93 ×1.07 (+22 %/s) 35.17→35.73 ×1.07 (+12 %/s) 37.80→38.90 ×1.11 (+10 %/s) 39.37→39.70 ×0.83 (-52 %/s) · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) 34.60 ×1.06 39.43 ×0.83
[42.23–42.43] SIN PERSONA en 100 % de los cuadros (b-roll / placa / pantalla / mano?) · zoom ? (sin fondo ni cabeza medibles: 0 puntos)
[42.43–47.23] techo→pelo 362 · ojos 580 · mentón≈740 (→piso 1180) · hombros 1044 · lateral izq→cuerpo 13 · cuerpo→lateral der 8 · cara x≈539 · ancho 97 % · n=1 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×1.02 (quieto) · min ×0.98 máx ×1.20 · PROGRESIVO 43.47→44.20 ×1.08 (+11 %/s) 44.47→45.13 ×1.06 (+10 %/s) 45.13→45.63 ×0.89 (-22 %/s)

## Textos en pantalla (OCR cada 1 cuadros (0.033 s); 228 eventos) — t0–t1 | texto | px de la caja al techo · piso · lateral izq · lateral der | centro y % del alto | alto renglón (caja OCR) | ancho % | zona vs cabeza | ¿lo dice la voz?
(alto caja OCR ≈ 1,3-1,4 × altura de MAYÚSCULA; texto de pantallas/UI/afiches también aparece acá)
(29-10: cada renglón arranca con c<1.er cuadro leído>–c<último cuadro leído>; el OCR lee un texto cuando ya es LEGIBLE: un fundido o una escala pueden empezar 1-4 cuadros antes → `aperturas.json` / sección Aperturas)
c0–c31 0.00–1.07 | 3efectag | techo 844 · piso 755 · izq 96 · der 231 | y 52 % | 321 | 70 % | mentón→hombros (cuello) | no
c1–c2 0.03–0.10 | de sonido | techo 1079 · piso 719 · izq 207 · der 244 | y 59 % | 122 | 58 % | debajo de hombros (torso) | DICHO
c10–c16 0.33–0.57 | de sonido | techo 1010 · piso 814 · izq 269 · der 290 | y 55 % | 96 | 48 % | debajo de hombros (torso) | DICHO
c32–c38 1.07–1.30 | 3efectog | techo 904 · piso 692 · izq 106 · der 238 | y 56 % | 324 | 68 % | debajo de hombros (torso) | no | entra armándose (letra por letra / por partes) en 0.20 s (entero desde 1.27) · lecturas a medio armar: 3Efecog · 3efecnag
c37–c37 1.23–1.27 | de sonido | techo 1058 · piso 771 · izq 288 · der 302 | y 57 % | 92 | 45 % | debajo de hombros (torso) | DICHO
c41–c41 1.37–1.40 | queno州 | techo 880 · piso 962 · izq 242 · der 552 | y 48 % | 78 | 27 % | mentón→hombros (cuello) | DICHO
c41–c54 1.37–1.83 | puedenfaltar | techo 968 · piso 857 · izq 238 · der 242 | y 53 % | 95 | 56 % | debajo de hombros (torso) | DICHO
c42–c91 1.40–3.07 | gue no | techo 934 · piso 931 · izq 238 · der 623 | y 50 % | 56 | 20 % | mentón→hombros (cuello) | parcial
c42–c91 1.40–3.07 | en tus videos | techo 1045 · piso 820 · izq 446 · der 236 | y 56 % | 56 | 37 % | debajo de hombros (torso) | DICHO
c55–c85 1.83–2.87 | puedentaitar | techo 974 · piso 864 · izq 238 · der 244 | y 53 % | 82 | 55 % | debajo de hombros (torso) | DICHO
c58–c59 1.93–2.00 | puede | techo 969 · piso 868 · izq 240 · der 582 | y 53 % | 82 | 24 % | debajo de hombros (torso) | DICHO
c58–c60 1.93–2.03 | lenraltar | techo 976 · piso 867 · izq 453 · der 244 | y 53 % | 76 | 35 % | debajo de hombros (torso) | no
c60–c89 2.00–3.00 | pued | techo 966 · piso 866 · izq 228 · der 604 | y 53 % | 88 | 23 % | debajo de hombros (torso) | DICHO
c64–c65 2.13–2.20 | leriTaitar | techo 975 · piso 864 · izq 453 · der 248 | y 53 % | 81 | 35 % | debajo de hombros (torso) | no
c66–c66 2.20–2.23 | bue | techo 968 · piso 862 · izq 238 · der 651 | y 53 % | 90 | 18 % | debajo de hombros (torso) | no
c66–c68 2.20–2.30 | lenTaltar | techo 975 · piso 866 · izq 453 · der 248 | y 53 % | 80 | 35 % | debajo de hombros (torso) | no
c72–c72 2.40–2.43 | enlalitar | techo 975 · piso 862 · izq 447 · der 246 | y 53 % | 82 | 36 % | debajo de hombros (torso) | no
c76–c76 2.53–2.57 | aenraitar | techo 978 · piso 866 · izq 435 · der 248 | y 53 % | 76 | 37 % | debajo de hombros (torso) | no
c82–c82 2.73–2.77 | deriralitar | techo 978 · piso 866 · izq 447 · der 246 | y 53 % | 76 | 36 % | debajo de hombros (torso) | no
c84–c84 2.80–2.83 | lenraitar | techo 975 · piso 864 · izq 453 · der 248 | y 53 % | 81 | 35 % | debajo de hombros (torso) | no
c86–c86 2.87–2.90 | dentaitar | techo 976 · piso 866 · izq 447 · der 248 | y 53 % | 78 | 36 % | sin persona | no
c87–c88 2.90–2.97 | leriTaitar | techo 976 · piso 862 · izq 453 · der 248 | y 53 % | 81 | 35 % | sin persona | no
c88–c88 2.93–2.97 | ouer | techo 966 · piso 866 · izq 242 · der 630 | y 53 % | 88 | 19 % | sin persona | no
c89–c89 2.97–3.00 | aeriraitar | techo 976 · piso 860 · izq 420 · der 246 | y 53 % | 84 | 38 % | sin persona | no
c92–c112 3.07–3.77 | SELF-HEALINGMAT | techo 1882 · piso 14 · izq 875 · der 11 | y 99 % | 24 | 18 % | sin persona | no
c93–c112 3.10–3.77 | 1011121314151516 | techo 80 · piso 1812 · izq 623 · der 50 | y 5 % | 28 | 38 % | sin persona | no
c93–c93 3.10–3.13 | 56 | techo 1798 · piso 87 · izq 507 · der 387 | y 95 % | 34 | 17 % | sin persona | no
c93–c93 3.10–3.13 | 8 | techo 1803 · piso 90 · izq 843 · der 213 | y 95 % | 27 | 2 % | sin persona | —
c93–c93 3.10–3.13 | 9 | techo 1803 · piso 88 · izq 946 · der 108 | y 95 % | 28 | 2 % | sin persona | —
c94–c94 3.13–3.17 | 66 | techo 82 · piso 1818 · izq 372 · der 621 | y 5 % | 20 | 8 % | sin persona | no
c94–c94 3.13–3.17 | 7891011 | techo 78 · piso 1814 · izq 454 · der 369 | y 5 % | 28 | 24 % | sin persona | no
c94–c94 3.13–3.17 | 1516 | techo 75 · piso 1809 · izq 932 · der 44 | y 5 % | 36 | 10 % | sin persona | no
c94–c94 3.13–3.17 | 25 | techo 134 · piso 1754 · izq 992 · der 42 | y 8 % | 33 | 4 % | sin persona | no
c94–c94 3.13–3.17 | LINGMAT | techo 1880 · piso 12 · izq 974 · der 9 | y 99 % | 28 | 9 % | sin persona | no
c94–c94 3.13–3.17 | SELF-H | techo 1882 · piso 12 · izq 873 · der 134 | y 99 % | 26 | 7 % | sin persona | no
c95–c111 3.17–3.73 | inch | techo 84 · piso 1816 · izq 32 · der 1004 | y 5 % | 20 | 4 % | sin persona | no
c95–c113 3.17–3.80 | Riser | techo 670 · piso 1036 · izq 106 · der 487 | y 40 % | 213 | 45 % | sin persona | DICHO
c97–c111 3.23–3.73 | 25  23 2222017 16413 1202022834 25 | techo 123 · piso 120 · izq 978 · der 33 | y 50 % | 1677 | 6 % | sin persona | no | entra armándose (letra por letra / por partes) en 0.17 s (entero desde 3.40) · lecturas a medio armar: 2523 22201716413 · 2523 224220716413
c97–c98 3.23–3.30 | 12020223425 | techo 1029 · piso 128 · izq 982 · der 44 | y 73 % | 764 | 5 % | sin persona | no
c112–c112 3.73–3.77 | 112020223425 | techo 1094 · piso 124 · izq 980 · der 42 | y 75 % | 702 | 5 % | sin persona | no
c120–c124 4.00–4.17 | sirve | techo 922 · piso 926 · izq 460 · der 458 | y 50 % | 72 | 15 % | mentón→hombros (cuello) | DICHO
c125–c146 4.17–4.90 | para generar | techo 934 · piso 927 · izq 349 · der 357 | y 50 % | 58 | 35 % | mentón→hombros (cuello) | DICHO
c147–c162 4.90–5.43 | tension | techo 920 · piso 926 · izq 424 · der 422 | y 50 % | 75 | 22 % | mentón→hombros (cuello) | DICHO
c168–c212 5.60–7.10 | justo | techo 930 · piso 930 · izq 325 · der 610 | y 50 % | 60 | 13 % | mentón→hombros (cuello) | DICHO
c176–c212 5.87–7.10 | antes | techo 962 · piso 816 · izq 317 · der 316 | y 54 % | 142 | 41 % | mentón→hombros (cuello) | DICHO
c183–c196 6.10–6.57 | de destacai | techo 1095 · piso 771 · izq 322 · der 418 | y 58 % | 54 | 31 % | debajo de hombros (torso) | parcial
c197–c201 6.57–6.73 | de destaca | techo 1092 · piso 771 · izq 320 · der 427 | y 58 % | 57 | 31 % | debajo de hombros (torso) | DICHO
c202–c212 6.73–7.10 | algo | techo 1076 · piso 766 · izq 324 · der 620 | y 58 % | 78 | 13 % | debajo de hombros (torso) | DICHO
c213–c232 7.10–7.77 | PEROOJO | techo 902 · piso 921 · izq 261 · der 266 | y 49 % | 98 | 51 % | mentón→hombros (cuello) | DICHO
c239–c264 7.97–8.83 | no hay | techo 928 · piso 928 · izq 436 · der 454 | y 50 % | 64 | 18 % | mentón→hombros (cuello) | DICHO
c240–c240 8.00–8.03 | hahay | techo 951 · piso 920 · izq 438 · der 446 | y 51 % | 50 | 18 % | mentón→hombros (cuello) | no
c241–c241 8.03–8.07 | eyou | techo 934 · piso 921 · izq 434 · der 456 | y 50 % | 64 | 18 % | mentón→hombros (cuello) | no
c242–c242 8.07–8.10 | 9 | techo 568 · piso 1329 · izq 585 · der 458 | y 30 % | 22 | 3 % | CARA | —
c248–c263 8.27–8.80 | que abusar | techo 984 · piso 868 · izq 301 · der 305 | y 53 % | 68 | 44 % | mentón→hombros (cuello) | DICHO
c250–c250 8.33–8.37 | esngeane | techo 987 · piso 866 · izq 306 · der 303 | y 53 % | 68 | 44 % | mentón→hombros (cuello) | no
c265–c279 8.83–9.33 | con usarlo | techo 928 · piso 926 · izq 382 · der 388 | y 50 % | 66 | 29 % | mentón→hombros (cuello) | DICHO
c280–c306 9.33–10.23 | una o dos veces | techo 932 · piso 933 · izq 300 · der 298 | y 50 % | 56 | 45 % | mentón→hombros (cuello) | DICHO
c307–c324 10.23–10.83 | por video | techo 924 · piso 924 · izq 398 · der 396 | y 50 % | 72 | 27 % | mentón→hombros (cuello) | DICHO
c325–c340 10.83–11.37 | alcanza | techo 922 · piso 926 · izq 423 · der 418 | y 50 % | 72 | 22 % | mentón→hombros (cuello) | DICHO
c341–c348 11.37–11.63 | o gue | techo 932 · piso 931 · izq 458 · der 448 | y 50 % | 57 | 16 % | mentón→hombros (cuello) | no
c350–c350 11.67–11.70 | lo gue | techo 930 · piso 928 · izq 456 · der 447 | y 50 % | 62 | 16 % | mentón→hombros (cuello) | parcial
c351–c363 11.70–12.13 | yo hago | techo 924 · piso 920 · izq 416 · der 414 | y 50 % | 76 | 23 % | mentón→hombros (cuello) | DICHO
c364–c385 12.13–12.87 | es combinar | techo 926 · piso 931 · izq 356 · der 364 | y 50 % | 63 | 33 % | mentón→hombros (cuello) | DICHO
c386–c416 12.87–13.90 | unriser largo | techo 926 · piso 925 · izq 349 · der 350 | y 50 % | 69 | 35 % | mentón→hombros (cuello) | parcial
c386–c548 12.87–18.30 | Mis elementos predefinidos45 | techo 1147 · piso 745 · izq 198 · der 519 | y 60 % | 28 | 34 % | debajo de hombros (torso) | no
c417–c442 13.90–14.77 | conuno corto | techo 936 · piso 934 · izq 335 · der 337 | y 50 % | 50 | 38 % | mentón→hombros (cuello) | DICHO
c417–c548 13.90–18.30 | Mis elementos | techo 1010 · piso 876 · izq 376 · der 524 | y 53 % | 34 | 17 % | debajo de hombros (torso) | no
c443–c454 14.77–15.17 | yjusto | techo 922 · piso 920 · izq 430 · der 443 | y 50 % | 78 | 19 % | mentón→hombros (cuello) | no
c450–c450 15.00–15.03 | o1snl | techo 933 · piso 930 · izq 494 · der 441 | y 50 % | 57 | 13 % | mentón→hombros (cuello) | no
c455–c474 15.17–15.83 | en elpico | techo 930 · piso 930 · izq 402 · der 400 | y 50 % | 60 | 26 % | mentón→hombros (cuello) | parcial
c475–c484 15.83–16.17 | sumo | techo 932 · piso 928 · izq 454 · der 455 | y 50 % | 60 | 16 % | mentón→hombros (cuello) | DICHO
c475–c548 15.83–18.30 | Mis elementos predefinidos6 | techo 1278 · piso 608 · izq 416 · der 322 | y 67 % | 34 | 32 % | debajo de hombros (torso) | no
c485–c500 16.17–16.70 | unwoosh | techo 935 · piso 934 · izq 396 · der 394 | y 50 % | 51 | 27 % | mentón→hombros (cuello) | no
c515–c515 17.17–17.20 | redefinidos45 | techo 1148 · piso 744 · izq 388 · der 519 | y 61 % | 28 | 16 % | debajo de hombros (torso) | no
c516–c516 17.20–17.23 | edefinidos45 | techo 1148 · piso 744 · izq 400 · der 519 | y 61 % | 28 | 15 % | debajo de hombros (torso) | no
c518–c518 17.27–17.30 | efinidos45 | techo 1148 · piso 744 · izq 424 · der 519 | y 61 % | 28 | 13 % | debajo de hombros (torso) | no
c519–c519 17.30–17.33 | inidos45 | techo 1148 · piso 744 · izq 442 · der 519 | y 61 % | 28 | 11 % | debajo de hombros (torso) | no
c520–c520 17.33–17.37 | mentos | techo 1014 · piso 876 · izq 454 · der 524 | y 54 % | 30 | 9 % | debajo de hombros (torso) | no
c520–c520 17.33–17.37 | nidos45 | techo 1148 · piso 744 · izq 456 · der 518 | y 61 % | 28 | 10 % | debajo de hombros (torso) | no
c521–c521 17.37–17.40 | nentos | techo 1011 · piso 874 · izq 470 · der 522 | y 54 % | 34 | 8 % | debajo de hombros (torso) | no
c521–c521 17.37–17.40 | idos45 | techo 1148 · piso 742 · izq 476 · der 518 | y 61 % | 30 | 8 % | debajo de hombros (torso) | no
c522–c522 17.40–17.43 | dos45 | techo 1144 · piso 741 · izq 476 · der 516 | y 61 % | 34 | 8 % | debajo de hombros (torso) | no
c523–c523 17.43–17.47 | htos | techo 1012 · piso 876 · izq 501 · der 524 | y 54 % | 32 | 5 % | debajo de hombros (torso) | no
c523–c523 17.43–17.47 | DS45 | techo 1146 · piso 742 · izq 500 · der 518 | y 61 % | 32 | 6 % | debajo de hombros (torso) | no
c524–c524 17.47–17.50 | 645 | techo 1148 · piso 746 · izq 519 · der 520 | y 60 % | 27 | 4 % | debajo de hombros (torso) | no
c530–c530 17.67–17.70 | redefinidos6 | techo 1280 · piso 608 · izq 602 · der 321 | y 68 % | 33 | 15 % | debajo de hombros (torso) | no
c531–c531 17.70–17.73 | edefinidos6 | techo 1278 · piso 609 · izq 616 · der 322 | y 67 % | 33 | 13 % | debajo de hombros (torso) | no
c533–c533 17.77–17.80 | efinidos6 | techo 1281 · piso 609 · izq 644 · der 322 | y 68 % | 30 | 11 % | debajo de hombros (torso) | no
c535–c535 17.83–17.87 | nidos6 | techo 1276 · piso 608 · izq 664 · der 321 | y 67 % | 36 | 9 % | debajo de hombros (torso) | no
c536–c536 17.87–17.90 | dos6 | techo 1281 · piso 609 · izq 684 · der 321 | y 68 % | 30 | 7 % | debajo de hombros (torso) | no
c537–c537 17.90–17.93 | 9S0 | techo 1284 · piso 609 · izq 708 · der 322 | y 68 % | 27 | 5 % | debajo de hombros (torso) | no
c538–c538 17.93–17.97 | 056 | techo 1286 · piso 612 · izq 720 · der 326 | y 68 % | 22 | 3 % | debajo de hombros (torso) | no
c550–c603 18.33–20.13 | lo gue me lleva | techo 930 · piso 932 · izq 329 · der 320 | y 50 % | 58 | 40 % | mentón→hombros (cuello) | DICHO
c553–c553 18.43–18.47 | loque | techo 926 · piso 921 · izq 296 · der 566 | y 50 % | 74 | 20 % | mentón→hombros (cuello) | no
c583–c604 19.43–20.17 | al segundo | techo 968 · piso 837 · izq 223 · der 226 | y 53 % | 116 | 58 % | debajo de hombros (torso) | DICHO
c595–c603 19.83–20.13 | sonido | techo 1065 · piso 802 · izq 645 · der 230 | y 57 % | 52 | 19 % | debajo de hombros (torso) | DICHO
c605–c605 20.17–20.20 | asegundo | techo 934 · piso 810 · izq 225 · der 222 | y 53 % | 176 | 59 % | sin persona | no
c610–c623 20.33–20.80 | Wooshes | techo 677 · piso 1126 · izq 130 · der 404 | y 38 % | 117 | 51 % | sin persona | no
c611–c623 20.37–20.80 | 25 | techo 134 · piso 1735 · izq 990 · der 48 | y 8 % | 51 | 4 % | sin persona | no
c611–c623 20.37–20.80 | 17 | techo 626 · piso 1146 · izq 990 · der 51 | y 36 % | 148 | 4 % | sin persona | no
c611–c623 20.37–20.80 | 20202234 | techo 1223 · piso 176 · izq 980 · der 43 | y 77 % | 521 | 5 % | sin persona | no
c611–c623 20.37–20.80 | 25 | techo 1736 · piso 132 · izq 988 · der 48 | y 92 % | 52 | 4 % | sin persona | no
c611–c623 20.37–20.80 | SELF-HEALING MAT | techo 1882 · piso 14 · izq 873 · der 14 | y 99 % | 24 | 18 % | sin persona | no
c612–c621 20.40–20.73 | ncl | techo 86 · piso 1820 · izq 33 · der 1006 | y 5 % | 15 | 4 % | sin persona | no
c612–c614 20.40–20.50 | 1011121314151516 | techo 80 · piso 1812 · izq 626 · der 46 | y 5 % | 28 | 38 % | sin persona | no
c615–c622 20.50–20.77 | 10111213141515 | techo 81 · piso 1815 · izq 627 · der 81 | y 5 % | 24 | 34 % | sin persona | no
c615–c622 20.50–20.77 | 16 | techo 81 · piso 1814 · izq 988 · der 48 | y 5 % | 26 | 4 % | sin persona | no
c622–c622 20.73–20.77 | nc | techo 86 · piso 1820 · izq 33 · der 1006 | y 5 % | 15 | 4 % | sin persona | no
c622–c622 20.73–20.77 | 25  23222201716413  12020223425 | techo 122 · piso 120 · izq 978 · der 33 | y 50 % | 1678 | 6 % | sin persona | no
c623–c623 20.77–20.80 | 2322120 | techo 160 · piso 1304 · izq 980 · der 42 | y 20 % | 456 | 5 % | sin persona | no
c623–c623 20.77–20.80 | 6 | techo 789 · piso 1106 · izq 1004 · der 52 | y 42 % | 26 | 2 % | sin persona | —
c624–c624 20.80–20.83 | Wooshe | techo 663 · piso 1112 · izq 117 · der 501 | y 38 % | 146 | 43 % | sin persona | no
c630–c641 21.00–21.40 | pero no | techo 931 · piso 925 · izq 421 · der 421 | y 50 % | 64 | 22 % | mentón→hombros (cuello) | DICHO
c630–c630 21.00–21.03 | SU | techo 1095 · piso 260 · izq 159 · der 398 | y 72 % | 566 | 48 % | debajo de hombros (torso) | no
c642–c696 21.40–23.23 | el tipico | techo 920 · piso 928 · izq 186 · der 662 | y 50 % | 72 | 22 % | mentón→hombros (cuello) | DICHO
c663–c663 22.10–22.13 | Jue ya escuchaste | techo 984 · piso 849 · izq 214 · der 183 | y 54 % | 87 | 63 % | mentón→hombros (cuello) | DICHO
c664–c696 22.13–23.23 | que ya escuchaste | techo 972 · piso 862 · izq 182 · der 181 | y 53 % | 86 | 66 % | mentón→hombros (cuello) | DICHO
c678–c696 22.60–23.23 | 1000veces | techo 1040 · piso 818 · izq 566 · der 181 | y 56 % | 63 | 31 % | mentón→hombros (cuello) | no
c681–c681 22.70–22.73 | S | techo 1036 · piso 818 · izq 566 · der 180 | y 56 % | 66 | 31 % | mentón→hombros (cuello) | —
c697–c726 23.23–24.23 | Woosh | techo 968 · piso 916 · izq 474 · der 507 | y 51 % | 36 | 9 % | mentón→hombros (cuello) | no
c710–c710 23.67–23.70 | 9 | techo 417 · piso 1180 · izq 412 · der 356 | y 30 % | 322 | 29 % | CARA | —
c727–c737 24.23–24.60 | sirven | techo 932 · piso 930 · izq 441 · der 446 | y 50 % | 58 | 18 % | mentón→hombros (cuello) | DICHO
c741–c757 24.70–25.27 | paraacompanai | techo 932 · piso 929 · izq 296 · der 311 | y 50 % | 58 | 44 % | mentón→hombros (cuello) | DICHO
c760–c779 25.33–26.00 | elmovimiento | techo 934 · piso 931 · izq 334 · der 332 | y 50 % | 56 | 38 % | mentón→hombros (cuello) | no
c780–c799 26.00–26.67 | de una accion | techo 930 · piso 930 · izq 335 · der 335 | y 50 % | 59 | 38 % | mentón→hombros (cuello) | DICHO
c800–c846 26.67–28.23 | estos | techo 906 · piso 849 · izq 288 · der 280 | y 51 % | 165 | 47 % | mentón→hombros (cuello) | DICHO
c823–c846 27.43–28.23 | son lns gue | techo 1054 · piso 802 · izq 298 · der 434 | y 57 % | 63 | 32 % | mentón→hombros (cuello) | parcial
c830–c846 27.67–28.23 | mas uso | techo 1112 · piso 718 · izq 302 · der 303 | y 60 % | 90 | 44 % | debajo de hombros (torso) | DICHO
c839–c839 27.97–28.00 | osn se | techo 1113 · piso 718 · izq 300 · der 304 | y 60 % | 88 | 44 % | debajo de hombros (torso) | no
c843–c843 28.10–28.13 | osn seu | techo 1112 · piso 718 · izq 303 · der 304 | y 60 % | 90 | 44 % | debajo de hombros (torso) | no
c847–c929 28.23–31.00 | Mis elemen | techo 951 · piso 930 · izq 111 · der 830 | y 51 % | 39 | 13 % | mentón→hombros (cuello) | no
c847–c927 28.23–30.93 | Mis elementos predefinidos6 | techo 952 · piso 932 · izq 535 · der 221 | y 51 % | 36 | 30 % | mentón→hombros (cuello) | no
c859–c859 28.63–28.67 | emen | techo 957 · piso 932 · izq 178 · der 830 | y 51 % | 32 | 7 % | mentón→hombros (cuello) | no
c860–c860 28.67–28.70 | men | techo 958 · piso 933 · izq 194 · der 831 | y 51 % | 28 | 5 % | mentón→hombros (cuello) | no
c861–c861 28.70–28.73 | aen | techo 958 · piso 934 · izq 204 · der 832 | y 51 % | 27 | 4 % | mentón→hombros (cuello) | no
c862–c862 28.73–28.77 | en | techo 963 · piso 938 · izq 224 · der 836 | y 51 % | 20 | 2 % | mentón→hombros (cuello) | no
c871–c872 29.03–29.10 | elementospred | techo 953 · piso 930 · izq 330 · der 579 | y 51 % | 37 | 16 % | ARRIBA del pelo | no
c873–c873 29.10–29.13 | ementospred | techo 954 · piso 932 · izq 345 · der 580 | y 51 % | 34 | 14 % | ARRIBA del pelo | no
c874–c874 29.13–29.17 | mentospred | techo 956 · piso 932 · izq 357 · der 580 | y 51 % | 33 | 13 % | ARRIBA del pelo | no
c875–c875 29.17–29.20 | nentospred | techo 954 · piso 930 · izq 362 · der 580 | y 51 % | 36 | 13 % | mentón→hombros (cuello) | no
c876–c876 29.20–29.23 | entospred | techo 957 · piso 932 · izq 380 · der 580 | y 51 % | 32 | 11 % | mentón→hombros (cuello) | no
c877–c877 29.23–29.27 | ntospred | techo 957 · piso 932 · izq 388 · der 580 | y 51 % | 32 | 10 % | mentón→hombros (cuello) | no
c878–c878 29.27–29.30 | tospred | techo 957 · piso 932 · izq 402 · der 580 | y 51 % | 32 | 9 % | mentón→hombros (cuello) | no
c880–c880 29.33–29.37 | spreo | techo 960 · piso 933 · izq 428 · der 580 | y 51 % | 27 | 7 % | mentón→hombros (cuello) | no
c881–c881 29.37–29.40 | pred | techo 957 · piso 932 · izq 438 · der 579 | y 51 % | 32 | 6 % | mentón→hombros (cuello) | no
c882–c882 29.40–29.43 | ored | techo 958 · piso 933 · izq 452 · der 580 | y 51 % | 28 | 4 % | mentón→hombros (cuello) | no
c883–c883 29.43–29.47 | eo | techo 963 · piso 939 · izq 470 · der 586 | y 51 % | 18 | 2 % | mentón→hombros (cuello) | no
c903–c903 30.10–30.13 | predefinidos6 | techo 952 · piso 930 · izq 696 · der 220 | y 51 % | 38 | 15 % | mentón→hombros (cuello) | no
c904–c904 30.13–30.17 | oredefinidos6 | techo 954 · piso 932 · izq 705 · der 219 | y 51 % | 34 | 14 % | mentón→hombros (cuello) | no
c905–c905 30.17–30.20 | redefinidos6 | techo 952 · piso 933 · izq 717 · der 220 | y 51 % | 34 | 13 % | mentón→hombros (cuello) | no
c906–c906 30.20–30.23 | edefinidos6 | techo 952 · piso 933 · izq 716 · der 220 | y 51 % | 34 | 13 % | mentón→hombros (cuello) | no
c908–c908 30.27–30.30 | efinidos6 | techo 952 · piso 933 · izq 752 · der 220 | y 51 % | 34 | 10 % | mentón→hombros (cuello) | no
c909–c909 30.30–30.33 | finidos6 | techo 956 · piso 933 · izq 759 · der 220 | y 51 % | 32 | 9 % | mentón→hombros (cuello) | no
c910–c910 30.33–30.37 | nidos6 | techo 956 · piso 933 · izq 777 · der 219 | y 51 % | 32 | 8 % | mentón→hombros (cuello) | no
c911–c911 30.37–30.40 | idos6 | techo 956 · piso 933 · izq 784 · der 219 | y 51 % | 32 | 7 % | mentón→hombros (cuello) | no
c913–c913 30.43–30.47 | 0s6 | techo 958 · piso 934 · izq 810 · der 222 | y 51 % | 27 | 4 % | mentón→hombros (cuello) | no
c914–c914 30.47–30.50 | S6 | techo 960 · piso 936 · izq 825 · der 224 | y 51 % | 24 | 3 % | mentón→hombros (cuello) | no
c929–c929 30.97–31.00 | Mis elementospregefini | techo 952 · piso 930 · izq 536 · der 261 | y 51 % | 38 | 26 % | sin persona | no
c930–c965 31.00–32.20 | SELF-HEALING MAT | techo 1882 · piso 14 · izq 874 · der 13 | y 99 % | 24 | 18 % | sin persona | no
c931–c932 31.03–31.10 | 1516 | techo 76 · piso 1809 · izq 930 · der 44 | y 5 % | 34 | 10 % | sin persona | no
c931–c931 31.03–31.07 | 567 | techo 1800 · piso 87 · izq 501 · der 309 | y 95 % | 33 | 25 % | sin persona | no
c931–c931 31.03–31.07 | 8 | techo 1804 · piso 90 · izq 844 · der 216 | y 95 % | 26 | 2 % | sin persona | —
c931–c931 31.03–31.07 | 9 | techo 1802 · piso 86 · izq 944 · der 106 | y 95 % | 33 | 3 % | sin persona | —
c932–c932 31.07–31.10 | 8 | techo 82 · piso 1816 · izq 526 · der 502 | y 5 % | 21 | 5 % | sin persona | —
c932–c932 31.07–31.10 | 016 | techo 81 · piso 1815 · izq 568 · der 412 | y 5 % | 24 | 9 % | sin persona | no
c932–c932 31.07–31.10 | 25 | techo 132 · piso 1754 · izq 990 · der 40 | y 8 % | 34 | 5 % | sin persona | no
c932–c932 31.07–31.10 | SELF-H | techo 1882 · piso 14 · izq 873 · der 134 | y 99 % | 24 | 7 % | sin persona | no
c932–c932 31.07–31.10 | LINGMAT | techo 1881 · piso 10 · izq 974 · der 10 | y 99 % | 28 | 9 % | sin persona | no
c933–c966 31.10–32.23 | Clicks | techo 671 · piso 1070 · izq 100 · der 472 | y 40 % | 178 | 47 % | sin persona | no
c935–c964 31.17–32.17 | nC | techo 86 · piso 1820 · izq 34 · der 1007 | y 5 % | 15 | 4 % | sin persona | no
c935–c936 31.17–31.23 | 011121314151516 | techo 80 · piso 1812 · izq 654 · der 46 | y 5 % | 28 | 35 % | sin persona | no
c935–c964 31.17–32.17 | 25  2322201716413120420228425 | techo 126 · piso 122 · izq 981 · der 34 | y 50 % | 1672 | 6 % | sin persona | no
c939–c942 31.30–31.43 | 1011121314151516 | techo 80 · piso 1812 · izq 627 · der 46 | y 5 % | 28 | 38 % | sin persona | no
c941–c964 31.37–32.17 | 10111213141515 | techo 81 · piso 1815 · izq 630 · der 81 | y 5 % | 24 | 34 % | sin persona | no
c941–c957 31.37–31.93 | 16 | techo 81 · piso 1814 · izq 988 · der 48 | y 5 % | 26 | 4 % | sin persona | no
c965–c965 32.17–32.20 | 2020223425 | techo 1200 · piso 123 · izq 980 · der 42 | y 78 % | 597 | 5 % | debajo de hombros (torso) | no
c972–c1020 32.40–34.03 | por favor | techo 928 · piso 932 · izq 258 · der 544 | y 50 % | 60 | 26 % | mentón→hombros (cuello) | DICHO
c995–c1020 33.17–34.03 | no usesmas | techo 984 · piso 868 · izq 263 · der 256 | y 53 % | 68 | 52 % | mentón→hombros (cuello) | DICHO
c1008–c1020 33.60–34.03 | este | techo 1050 · piso 812 · izq 678 · der 255 | y 56 % | 58 | 14 % | mentón→hombros (cuello) | DICHO
c1021–c1050 34.03–35.03 | Click_Mouse_Click | techo 968 · piso 914 · izq 416 · der 397 | y 51 % | 39 | 25 % | mentón→hombros (cuello) | no
c1033–c1034 34.43–34.50 | Click. | techo 966 · piso 914 · izq 419 · der 567 | y 51 % | 40 | 9 % | mentón→hombros (cuello) | no
c1040–c1040 34.67–34.70 | Click | techo 966 · piso 914 · izq 597 · der 394 | y 51 % | 40 | 8 % | mentón→hombros (cuello) | no
c1043–c1043 34.77–34.80 | ick | techo 970 · piso 916 · izq 626 · der 398 | y 51 % | 33 | 5 % | mentón→hombros (cuello) | no
c1051–c1069 35.03–35.67 | mejor usa | techo 931 · piso 931 · izq 396 · der 393 | y 50 % | 58 | 27 % | mentón→hombros (cuello) | DICHO
c1056–c1074 35.20–35.83 | 9 | techo 504 · piso 1230 · izq 415 · der 493 | y 31 % | 186 | 16 % | CARA | —
c1076–c1096 35.87–36.57 | estilo | techo 925 · piso 923 · izq 465 · der 446 | y 50 % | 72 | 16 % | mentón→hombros (cuello) | DICHO
c1083–c1087 36.10–36.27 | phone | techo 980 · piso 835 · izq 346 · der 340 | y 54 % | 105 | 36 % | mentón→hombros (cuello) | no
c1085–c1096 36.17–36.57 | iphone | techo 972 · piso 826 · izq 339 · der 333 | y 54 % | 122 | 38 % | debajo de hombros (torso) | DICHO
c1097–c1126 36.57–37.57 | recording-9-5-20 | techo 964 · piso 909 · izq 412 · der 401 | y 51 % | 46 | 25 % | mentón→hombros (cuello) | no
c1104–c1104 36.80–36.83 | 9 | techo 411 · piso 1149 · izq 418 · der 318 | y 31 % | 360 | 32 % | CARA | —
c1115–c1115 37.17–37.20 | -5-20 | techo 966 · piso 912 · izq 586 · der 400 | y 51 % | 42 | 9 % | mentón→hombros (cuello) | no
c1120–c1120 37.33–37.37 | 0 | techo 975 · piso 924 · izq 652 · der 410 | y 51 % | 21 | 2 % | mentón→hombros (cuello) | —
c1127–c1146 37.57–38.23 | o estos | techo 925 · piso 925 · izq 430 · der 422 | y 50 % | 70 | 21 % | mentón→hombros (cuello) | DICHO
c1153–c1153 38.43–38.47 | gue tenerm | techo 948 · piso 908 · izq 314 · der 406 | y 51 % | 64 | 33 % | mentón→hombros (cuello) | no
c1154–c1185 38.47–39.53 | que tienen mas. | techo 929 · piso 925 · izq 315 · der 242 | y 50 % | 66 | 48 % | mentón→hombros (cuello) | DICHO
c1163–c1183 38.77–39.47 | personalidad | techo 978 · piso 860 · izq 212 · der 208 | y 53 % | 82 | 61 % | mentón→hombros (cuello) | DICHO
c1184–c1185 39.47–39.53 | personalidao | techo 981 · piso 862 · izq 215 · der 210 | y 53 % | 76 | 61 % | mentón→hombros (cuello) | no
c1186–c1267 39.53–42.27 | Click Digi | techo 958 · piso 910 · izq 730 · der 196 | y 51 % | 51 | 14 % | mentón→hombros (cuello) | no
c1203–c1203 40.10–40.13 | ck Digital Oe | techo 964 · piso 912 · izq 238 · der 663 | y 51 % | 44 | 17 % | debajo de hombros (torso) | no
c1214–c1214 40.47–40.50 | 0 | techo 974 · piso 922 · izq 381 · der 669 | y 51 % | 24 | 3 % | debajo de hombros (torso) | —
c1216–c1216 40.53–40.57 | D | techo 976 · piso 926 · izq 390 · der 670 | y 51 % | 18 | 2 % | mentón→hombros (cuello) | —
c1223–c1223 40.77–40.80 | lickDigital 03.M | techo 966 · piso 920 · izq 470 · der 374 | y 51 % | 34 | 22 % | mentón→hombros (cuello) | no
c1224–c1224 40.80–40.83 | ickDigital 03.M | techo 966 · piso 920 · izq 484 · der 374 | y 51 % | 34 | 21 % | mentón→hombros (cuello) | no
c1225–c1225 40.83–40.87 | CIck Digital 03.M | techo 964 · piso 918 · izq 447 · der 372 | y 51 % | 38 | 24 % | mentón→hombros (cuello) | no
c1227–c1228 40.90–40.97 | Digital 03.w | techo 964 · piso 916 · izq 524 · der 370 | y 51 % | 39 | 17 % | mentón→hombros (cuello) | no
c1230–c1230 41.00–41.03 | igital 03.w | techo 960 · piso 914 · izq 546 · der 372 | y 51 % | 46 | 15 % | mentón→hombros (cuello) | no
c1231–c1231 41.03–41.07 | Click Dgital 03.w | techo 960 · piso 914 · izq 444 · der 370 | y 51 % | 46 | 25 % | mentón→hombros (cuello) | no
c1234–c1234 41.13–41.17 | Click Digtal 03.w | techo 962 · piso 915 · izq 446 · der 372 | y 51 % | 44 | 24 % | mentón→hombros (cuello) | no
c1236–c1236 41.20–41.23 | 103.W | techo 963 · piso 916 · izq 616 · der 370 | y 51 % | 40 | 9 % | mentón→hombros (cuello) | no
c1237–c1237 41.23–41.27 | 03.W | techo 963 · piso 916 · izq 622 · der 370 | y 51 % | 40 | 8 % | mentón→hombros (cuello) | no
c1239–c1239 41.30–41.33 | 3.M | techo 966 · piso 920 · izq 654 · der 372 | y 51 % | 34 | 5 % | mentón→hombros (cuello) | no
c1241–c1241 41.37–41.40 | .V | techo 978 · piso 924 · izq 682 · der 376 | y 51 % | 18 | 2 % | mentón→hombros (cuello) | —
c1249–c1250 41.63–41.70 | Clip | techo 968 · piso 921 · izq 736 · der 291 | y 51 % | 32 | 5 % | mentón→hombros (cuello) | no
c1256–c1256 41.87–41.90 | 9 | techo 968 · piso 914 · izq 843 · der 198 | y 51 % | 39 | 4 % | mentón→hombros (cuello) | —
c1267–c1269 42.23–42.33 | ClickDigital 03 | techo 963 · piso 918 · izq 448 · der 375 | y 51 % | 39 | 24 % | sin persona | no
c1269–c1269 42.30–42.33 | Cick | techo 962 · piso 916 · izq 732 · der 258 | y 51 % | 42 | 8 % | sin persona | no
c1270–c1286 42.33–42.90 | y si queres | techo 920 · piso 921 · izq 375 · der 375 | y 50 % | 80 | 31 % | mentón→hombros (cuello) | DICHO
c1272–c1272 42.40–42.43 | ysic | techo 932 · piso 920 · izq 370 · der 560 | y 50 % | 69 | 14 % | sin persona | no
c1287–c1305 42.90–43.53 | una carpeta | techo 931 · piso 926 · izq 362 · der 365 | y 50 % | 63 | 33 % | mentón→hombros (cuello) | DICHO
c1306–c1321 43.53–44.07 | con efectos | techo 926 · piso 927 · izq 363 · der 362 | y 50 % | 67 | 33 % | mentón→hombros (cuello) | DICHO
c1322–c1337 44.07–44.60 | de sonido | techo 922 · piso 928 · izq 392 · der 394 | y 50 % | 70 | 27 % | mentón→hombros (cuello) | DICHO
c1343–c1378 44.77–45.97 | comenta | techo 923 · piso 925 · izq 403 · der 404 | y 50 % | 72 | 25 % | mentón→hombros (cuello) | DICHO
c1348–c1378 44.93–45.97 | la palabra | techo 980 · piso 860 · izq 336 · der 338 | y 53 % | 81 | 38 % | mentón→hombros (cuello) | DICHO
c1363–c1363 45.43–45.47 | ONIDO | techo 210 · piso 1575 · izq 366 · der 258 | y 14 % | 135 | 42 % | ARRIBA del pelo | no
c1364–c1412 45.47–47.10 | SONIDO | techo 207 · piso 1569 · izq 254 · der 254 | y 15 % | 144 | 53 % | ARRIBA del pelo | DICHO
c1386–c1412 46.20–47.10 | y te lo mando | techo 927 · piso 928 · izq 346 · der 338 | y 50 % | 64 | 37 % | mentón→hombros (cuello) | DICHO
c1399–c1403 46.63–46.80 | por privado | techo 978 · piso 848 · izq 266 · der 266 | y 53 % | 94 | 51 % | debajo de hombros (torso) | DICHO
c1404–c1404 46.80–46.83 | o | techo 978 · piso 846 · izq 264 · der 262 | y 53 % | 96 | 51 % | debajo de hombros (torso) | —

## Zonas donde aparece texto DICHO (candidato a subtítulo / eventual), por franja de 80 px
y≈960 px desde el techo (50 %; 960 px al piso): 32 eventos · alto mediano 65 px · palabras/evento mediana 2 (max 4) · dura mediana 0.67 s · zonas mentón→hombros (cuello) 32
y≈1040 px desde el techo (54 %; 880 px al piso): 17 eventos · alto mediano 86 px · palabras/evento mediana 2 (max 3) · dura mediana 0.70 s · zonas debajo de hombros (torso) 9, mentón→hombros (cuello) 8
y≈1120 px desde el techo (58 %; 800 px al piso): 6 eventos · alto mediano 84 px · palabras/evento mediana 2 (max 2) · dura mediana 0.23 s · zonas debajo de hombros (torso) 6
y≈880 px desde el techo (46 %; 1040 px al piso): 1 eventos · alto mediano 78 px · palabras/evento mediana 1 (max 1) · dura mediana 0.03 s · zonas mentón→hombros (cuello) 1
y≈800 px desde el techo (42 %; 1120 px al piso): 1 eventos · alto mediano 213 px · palabras/evento mediana 1 (max 1) · dura mediana 0.63 s · zonas sin persona 1
y≈240 px desde el techo (12 %; 1680 px al piso): 1 eventos · alto mediano 144 px · palabras/evento mediana 1 (max 1) · dura mediana 1.63 s · zonas ARRIBA del pelo 1

## Inserts / pip / carteles (eventos_video: lee TODOS los cuadros en chico; 2 elementos) — tipo | t0–t1 | dura | caja px (izq, techo, der, piso) | cómo entra | cómo sale
overlay | c473–c543 15.77–18.10 | 2.33 s | 420, 1200, 960, 1559 | seco | seco
overlay | c818–c844 27.27–28.13 | 0.86 s | 300, 1079, 780, 1200 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | seco

## Aperturas cuadro a cuadro (aperturas.py; 76 textos con caja OCR ≥ 40 px)
c<1.er leído>–c<último leído> | «texto» | centro y · alto caja OCR | ENTRA tipo · cuadros (c→c) · alfa y opac por cuadro · 1.er cuadro visible vs la caja estable (alto ×, ancho ×, dy/dx en altos/anchos) | SALE ídem
(alfa = COBERTURA de los píxeles del texto entero · opac = INTENSIDAD; 1 = entero. Aprox.: «fondo se mueve» ≥ 0,25 o «reemplaza» = ensuciado. Cada cuadro con su caja OCR y su caja de tinta: vNN/aperturas.json)
c0–c38 | «3efectag» | y 52 % · 322 px · letra #FFFFFD | ENTRA desde el inicio | SALE ESCALA ×3.08→1 (achica) + FUNDIDO · 4 cuadros (c35→c38) · alfa 0.99·0.60·0.38·0.26 · opac 0.51·0.49·0.48·0.49 · 1.er visible alto ×3.08 ancho ×1.31 dy +0.12 dx +0.14 [fondo se mueve 0.29; lo reemplaza «puedenfaltar queno en tu»]
c10–c16 | «de sonido» | y 55 % · 96 px · letra #FFFFFD | ENTRA CORTE [piso 0.36 sin el texto; fondo se mueve 0.79; reemplaza a «3afectas»] | SALE FUNDIDO · 11 cuadros (c14→c24) · alfa 0.91·0.65·0.31·0.19·0.11·0.08·0.06·0.05·0.03·0.02·0.01 · opac 0.77·0.68·0.60·0.52·0.45·0.39·0.33·0.31·0.31·0.30·0.26 · 1.er visible alto ×1.25 ancho ×0.99 dy +0.19 dx +0.02 [fondo se mueve 0.71]
c41–c88 | «puedentaitar» | y 53 % · 87 px · letra #FCFBF8 | ENTRA FUNDIDO · 5 cuadros (c39→c43) · alfa 0.35·0.39·0.49·0.68·0.92 · opac 0.52·0.53·0.57·0.62·0.68 · 1.er visible alto ×1.06 ancho ×1.17 dy -0.01 dx -0.06 [piso 0.13 sin el texto; fondo se mueve 0.58; reemplaza a «3efecnag»] | SALE CON EL CORTE (c89)
c41–c91 | «gue no» | y 50 % · 56 px · letra #FCFAF8 | ENTRA ESCALA ×1.32→1 (achica) + FUNDIDO · 4 cuadros (c40→c43) · alfa 0.29·0.47·0.67·0.91 · opac 0.38·0.49·0.67·0.88 · 1.er visible alto ×1.31 ancho ×1.32 dy -0.15 dx -0.13 [piso 0.14 sin el texto; fondo se mueve 0.75] | SALE CORTE [fondo se mueve 0.83]
c58–c89 | «pued» | y 53 % · 87 px · letra #73706D | ENTRA FUNDIDO · 6 cuadros (c51→c56) · alfa 0.51·0.57·0.70·0.78·0.82·0.87 · opac 0.40·0.44·0.45·0.42·0.42·0.41 · 1.er visible alto ×1.00 ancho ×1.02 dy +0.00 dx -0.01 [piso 0.48 sin el texto; fondo se mueve 0.43] | SALE CORTE [fondo se mueve 0.88]
c58–c60 | «lenraltar» | y 53 % · 76 px · letra #B3B1AC | ENTRA CORTE [piso 0.76 sin el texto; fondo se mueve 0.42; reemplaza a «puedemtaltar»] | SALE FUNDIDO · 2 cuadros (c62→c63) · alfa 0.91·0.36 · opac 0.30·0.13 · 1.er visible alto ×1.00 ancho ×1.03 dy +0.00 dx -0.01 [fondo se mueve 0.36; lo reemplaza «pued leriTaitar»]
c95–c113 | «Riser» | y 40 % · 213 px · letra #13482F | ENTRA CON EL CORTE (c95) | SALE FUNDIDO · 2 cuadros (c112→c113) · alfa 0.92·0.52 · opac 0.56·0.46 · 1.er visible alto ×1.11 ancho ×1.02 dy -0.07 dx +0.00 [piso 0.14 sin el texto]
c120–c124 | «sirve» | y 50 % · 72 px · letra #FFFDF8 | ENTRA FUNDIDO · 2 cuadros (c119→c120) · alfa 0.29·0.93 · opac 0.32·0.40 · 1.er visible alto ×0.83 ancho ×1.18 dy +0.15 dx +0.10 [piso 0.11 sin el texto; fondo se mueve 0.61] | SALE CORTE [fondo se mueve 0.63; lo reemplaza «para generai»]
c168–c212 | «justo» | y 50 % · 60 px · letra #F4F1F0 | ENTRA ESCALA ×1.50→1 (achica) + FUNDIDO · 9 cuadros (c163→c171) · alfa 0.00·0.00·0.00·-0.01·0.06·0.18·0.56·0.78·1.00 · opac 0.16·0.19·0.21·0.34·0.45·0.57·0.61·0.65·0.69 · 1.er visible alto ×1.39 ancho ×1.50 dy +0.14 dx +0.02 [fondo se mueve 0.36; reemplaza a «tension»] | SALE SE VA ARRIBA + FUNDIDO · 6 cuadros (c212→c217) · alfa 1.00·0.26·0.23·0.24·0.22·0.11 · opac 1.00·0.31·0.28·0.32·0.30·0.26 · 1.er visible alto ×1.62 ancho ×1.06 dy -0.31 dx -0.03 [fondo se mueve 0.91; lo reemplaza «PEROOJO»]
c176–c212 | «antes» | y 54 % · 142 px · letra #FCFAF8 | ENTRA ESCALA ×1.73→1 (achica) + FUNDIDO · 6 cuadros (c173→c178) · alfa 0.02·0.06·0.28·0.67·0.77·0.96 · opac 0.43·0.48·0.56·0.61·0.66·0.69 · 1.er visible alto ×1.73 ancho ×1.53 dy +0.14 dx +0.01 [fondo se mueve 0.40; reemplaza a «justo»] | SALE CORTE [fondo se mueve 0.65]
c248–c263 | «que abusar» | y 53 % · 68 px · letra #FFFBFA | ENTRA ESCALA ×1.22→1 (achica) + FUNDIDO · 7 cuadros (c244→c250) · alfa 0.10·0.10·0.24·0.48·0.71·0.82·0.95 · opac 0.35·0.48·0.60·0.65·0.67·0.66·0.65 · 1.er visible alto ×1.17 ancho ×1.22 dy +0.08 dx -0.05 [piso 0.09 sin el texto; fondo se mueve 0.51; reemplaza a «nohay»] | SALE CORTE [fondo se mueve 0.63]
c550–c603 | «lo gue me lleva» | y 50 % · 58 px · letra #FEFDF8 | ENTRA CON EL CORTE (c548) | SALE FUNDIDO · 2 cuadros (c603→c604) · alfa 0.85·0.32 · opac 0.87·0.44 · 1.er visible alto ×1.40 ancho ×1.00 dy -0.20 dx -0.00 [piso 0.09 sin el texto; fondo se mueve 0.51]
c583–c605 | «al segundo» | y 53 % · 118 px · letra #FEFCF8 | ENTRA FUNDIDO · 5 cuadros (c582→c586) · alfa 0.29·0.49·0.72·0.84·0.96 · opac 0.55·0.56·0.59·0.57·0.57 · 1.er visible alto ×1.68 ancho ×1.13 dy -0.07 dx +0.02 [fondo se mueve 0.35] | SALE CON EL CORTE (c607)
c595–c603 | «sonido» | y 57 % · 52 px · letra #FEFCF8 | ENTRA CORTE [piso 0.23 sin el texto; fondo se mueve 0.54] | SALE FUNDIDO · 2 cuadros (c603→c604) · alfa 0.85·0.29 · opac 0.66·0.38 · 1.er visible alto ×1.00 ancho ×1.00 dy +0.00 dx -0.00 [piso 0.08 sin el texto; fondo se mueve 0.58]
c611–c623 | «20202234» | y 77 % · 521 px · letra #6B9986 | ENTRA FUNDIDO · 3 cuadros (c610→c612) · alfa 0.13·0.59·1.01 · opac 0.24·0.28·0.40 · 1.er visible alto ×1.00 ancho ×0.90 dy +0.00 dx -0.05 [piso 0.07 sin el texto] | SALE FUNDIDO · 3 cuadros (c622→c624) · alfa 1.01·0.59·0.12 · opac 0.41·0.30·0.23 · 1.er visible alto ×0.97 ancho ×0.97 dy -0.06 dx -0.02 [piso 0.06 sin el texto]
c611–c623 | «17» | y 36 % · 148 px · letra #AED1B4 | ENTRA ESCALA ×0.74→1 + FUNDIDO · 3 cuadros (c610→c612) · alfa 0.14·0.60·1.00 · opac 0.20·0.26·0.29 · 1.er visible alto ×0.74 ancho ×0.74 dy +0.14 dx -0.13 [piso 0.07 sin el texto] | SALE ESCALA ×0.72→1 + FUNDIDO · 3 cuadros (c622→c624) · alfa 0.99·0.60·0.16 · opac 0.30·0.25·0.21 · 1.er visible alto ×0.74 ancho ×0.72 dy +0.14 dx -0.14 [piso 0.09 sin el texto]
c630–c641 | «pero no» | y 50 % · 64 px · letra #FFFCF8 | ENTRA ESCALA ×1.64→1 (achica) + FUNDIDO · 2 cuadros (c630→c631) · alfa 0.32·0.85 · opac 0.30·0.38 · 1.er visible alto ×1.64 ancho ×1.28 dy +0.23 dx +0.14 [piso 0.06 sin el texto; fondo se mueve 0.56] | SALE CORTE [fondo se mueve 0.39; lo reemplaza «el tipico»]
c663–c696 | «que ya escuchaste» | y 53 % · 86 px · letra #FFFDFA | ENTRA ESCALA ×2.01→1 (achica) + FUNDIDO · 5 cuadros (c661→c665) · alfa 0.16·0.46·0.69·0.79·0.93 · opac 0.59·0.63·0.65·0.63·0.58 · 1.er visible alto ×2.01 ancho ×1.17 dy +0.02 dx +0.08 | SALE CORTE [fondo se mueve 0.40; lo reemplaza «Woosh»]
c823–c846 | «son lns gue» | y 57 % · 63 px · letra #FEFBF9 | ENTRA ESCALA ×2.42→1 (achica) + FUNDIDO · 5 cuadros (c822→c826) · alfa 0.22·0.39·0.58·0.75·0.93 · opac 0.47·0.48·0.47·0.47·0.46 · 1.er visible alto ×2.42 ancho ×1.54 dy +0.00 dx +0.01 [fondo se mueve 0.38] | SALE CORTE [fondo se mueve 0.76]
c935–c964 | «25  2322201716413120420228425» | y 50 % · 1672 px · letra #588773 | ENTRA CON EL CORTE (c933) | SALE FUNDIDO · 3 cuadros (c964→c966) · alfa 1.17·0.66·0.12 · opac 0.32·0.29·0.25 · 1.er visible alto ×1.00 ancho ×1.00 dy +0.00 dx +0.00 [piso 0.06 sin el texto; lo reemplaza «2020223425»]
c972–c1020 | «por favor» | y 50 % · 60 px · letra #FFFDFA | ENTRA FUNDIDO · 2 cuadros (c972→c973) · alfa 0.36·0.86 · opac 0.37·0.74 · 1.er visible alto ×1.00 ancho ×1.00 dy +0.00 dx +0.00 [piso 0.09 sin el texto; fondo se mueve 0.29] | SALE CORTE [fondo se mueve 0.67; lo reemplaza «Click_Mouse_Click»]
c995–c1020 | «no usesmas» | y 53 % · 68 px · letra #FFFEFA | ENTRA ESCALA ×2.13→1 (achica) + FUNDIDO · 8 cuadros (c990→c997) · alfa -0.06·-0.04·-0.01·0.20·0.45·0.60·0.78·0.93 · opac 0.34·0.38·0.45·0.52·0.60·0.65·0.68·0.68 · 1.er visible alto ×2.13 ancho ×1.34 dy -0.06 dx -0.01 [fondo se mueve 0.46] | SALE CORTE [fondo se mueve 0.56; lo reemplaza «Click_Mouse_Click»]
c1008–c1020 | «este» | y 56 % · 58 px · letra #FFFEFA | ENTRA ESCALA ×2.15→1 (achica) + FUNDIDO · 2 cuadros (c1007→c1008) · alfa 0.22·0.98 · opac 0.34·0.55 · 1.er visible alto ×2.15 ancho ×1.33 dy +0.05 dx -0.08 [piso 0.07 sin el texto; fondo se mueve 0.45] | SALE CORTE [fondo se mueve 0.68]
c1056–c1074 | «9» | y 31 % · 186 px · letra #6F534C | ENTRA CORTE [fondo se mueve 0.34] | SALE FUNDIDO · 4 cuadros (c1079→c1082) · alfa 1.07·0.78·0.60·0.34 · opac 0.71·0.66·0.62·0.54 · 1.er visible alto ×1.00 ancho ×0.99 dy -0.00 dx +0.00 [piso 0.07 sin el texto; fondo se mueve 0.46]
c1076–c1096 | «estilo» | y 50 % · 72 px · letra #FDFBF7 | ENTRA ESCALA ×2.34→1 (achica) + FUNDIDO · 6 cuadros (c1074→c1079) · alfa 0.20·0.33·0.50·0.58·0.81·0.94 · opac 0.41·0.43·0.45·0.42·0.41·0.39 · 1.er visible alto ×2.34 ancho ×1.27 dy -0.05 dx -0.11 [fondo se mueve 0.51; reemplaza a «mejorusa»] | SALE CORTE [fondo se mueve 0.63; lo reemplaza «recording-9-5-20»]
c1153–c1185 | «que tienen mas.» | y 50 % · 66 px · letra #F9F4F1 | ENTRA ESCALA ×1.49→1 (achica) + FUNDIDO · 6 cuadros (c1150→c1155) · alfa 0.13·0.18·0.37·0.61·0.73·0.92 · opac 0.36·0.45·0.53·0.54·0.51·0.46 · 1.er visible alto ×1.49 ancho ×1.35 dy -0.17 dx -0.04 [fondo se mueve 0.33; reemplaza a «oestos»] | SALE CORTE [fondo se mueve 0.69; lo reemplaza «Click Digital Oe ClickDi»]
c1186–c1267 | «Click Digi» | y 51 % · 51 px · letra #284469 | ENTRA CORTE [fondo se mueve 0.56; reemplaza a «que tienenmas»] | SALE FUNDIDO · 2 cuadros (c1266→c1267) · alfa 1.00·0.52 · opac 0.97·0.54 · 1.er visible alto ×1.05 ancho ×1.03 dy -0.03 dx +0.02 [piso 0.06 sin el texto; fondo se mueve 1.00; lo reemplaza «Cick»]
c1343–c1378 | «comenta» | y 50 % · 72 px · letra #FAEFEB | ENTRA ESCALA ×2.84→1 (achica) + FUNDIDO · 7 cuadros (c1339→c1345) · alfa 0.08·0.07·0.08·0.14·0.27·0.55·0.88 · opac 0.29·0.32·0.38·0.49·0.50·0.47·0.43 · 1.er visible alto ×2.84 ancho ×1.56 dy -0.06 dx -0.00 [fondo se mueve 0.41; reemplaza a «de sonido»] | SALE CORTE [piso 0.08 sin el texto; fondo se mueve 0.69; lo reemplaza «y te lo mando»]
c1363–c1412 | «SONIDO» | y 15 % · 144 px · letra #5585B9 | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + DESLIZA → + REBOTE ×1.21 · 3 cuadros (c1363→c1365) · alfa 0.02·0.44·0.98 · opac 1.03·1.01·1.00 · 1.er visible alto ×1.16 ancho ×0.34 dy +0.03 dx -0.35 | SALE hasta el final
c1386–c1412 | «y te lo mando» | y 50 % · 64 px · letra #FFFBF8 | ENTRA ESCALA ×1.49→1 (achica) + FUNDIDO · 10 cuadros (c1379→c1388) · alfa 0.17·0.19·0.21·0.21·0.26·0.34·0.48·0.63·0.80·0.92 · opac 0.30·0.29·0.30·0.33·0.36·0.40·0.40·0.40·0.38·0.36 · 1.er visible alto ×1.29 ancho ×1.49 dy +0.17 dx +0.01 [fondo se mueve 0.56; reemplaza a «comenta»] | SALE hasta el final
Entran y salen en ≤ 1 cuadro (46): c42–c91 «en tus videos» (CORTE / CORTE) · c97–c111 «25  23 2222017 16413 1» (CON EL CORTE (c95) / CORTE) · c125–c146 «para generar» (CORTE / CORTE) · c147–c162 «tension» (CORTE / CORTE) · c183–c201 «de destacai» (CORTE / CORTE) · c202–c212 «algo» (CORTE / CORTE) · c213–c232 «PEROOJO» (CORTE / CORTE) · c239–c264 «no hay» (CORTE / CORTE) · c265–c279 «con usarlo» (CORTE / CORTE) · c280–c306 «una o dos veces» (CORTE / CORTE) · c307–c324 «por video» (CORTE / CORTE) · c325–c340 «alcanza» (CORTE / CORTE) · c341–c350 «o gue» (CORTE / CORTE) · c351–c363 «yo hago» (CORTE / CORTE) · c364–c385 «es combinar» (CORTE / CORTE) · c386–c416 «unriser largo» (CORTE / CORTE) · c417–c442 «conuno corto» (CORTE / CORTE) · c443–c454 «yjusto» (CORTE / CORTE) · c455–c474 «en elpico» (CORTE / CORTE) · c475–c484 «sumo» (CORTE / CORTE) · c485–c500 «unwoosh» (CORTE / CORTE) · c610–c624 «Wooshes» (CORTE / CORTE) · c611–c623 «25» (sin medida (el texto no se separa del fondo) / sin medida (el texto no se separa del fondo)) · c611–c623 «25» (sin medida (el texto no se separa del fondo) / sin medida (el texto no se separa del fondo)) · c642–c696 «el tipico» (CORTE / CORTE) · c678–c696 «1000veces» (CORTE / CORTE) · c727–c737 «sirven» (CORTE / CORTE) · c741–c757 «paraacompanai» (CORTE / CORTE) · c760–c779 «elmovimiento» (CORTE / CORTE) · c780–c799 «de una accion» (CORTE / CORTE) · c800–c846 «estos» (CORTE / CORTE) · c830–c846 «mas uso» (CORTE / CORTE) · c839–c843 «osn se» (CORTE / CORTE) · c933–c966 «Clicks» (CON EL CORTE (c933) / CORTE) · c1051–c1069 «mejor usa» (CORTE / CORTE) · c1083–c1096 «iphone» (CORTE / CORTE) · c1097–c1126 «recording-9-5-20» (CORTE / CORTE) · c1127–c1146 «o estos» (CORTE / CORTE) · c1163–c1185 «personalidad» (CORTE / CORTE) · c1230–c1234 «igital 03.w» (CORTE / CORTE) · c1270–c1286 «y si queres» (CORTE / CORTE) · c1287–c1305 «una carpeta» (CORTE / CORTE) · c1306–c1321 «con efectos» (CORTE / CORTE) · c1322–c1337 «de sonido» (CORTE / CORTE) · c1348–c1378 «la palabra» (CORTE / CORTE) · c1399–c1403 «por privado» (CORTE / hasta el final)

## Tipografía por ESTILO de texto — RECORTES CERRADOS para mirar (Read de cada .png: son chicos)
estilo = alto de renglón OCR ±12 px (lienzo 1920) + franja y ±150 px · n = renglones OCR de ese estilo en el video
modelo local `fuente_texto.py` (Storia): se informa SÓLO si su lectura «tal cual» y «tinta» coinciden; con texto de color o
sobre fondo movido falla (v15: todo «ZillaSlabHighlight 0,97») → la familia la decide quien MIRA el recorte.
- alto≈63 px · y≈958 · n=316 · «veces» (9.33 s) · modelo: ZillaSlabHighlight-Bold 0.98 · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e5_6_9.33.png`
- alto≈63 px · y≈958 · n=316 · «lleva» (18.33 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e5_6_18.33.png`
- alto≈69 px · y≈957 · n=304 · «lleva» (18.40 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e6_6_18.40.png`
- alto≈72 px · y≈960 · n=304 · «tienen» (38.57 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e6_6_38.57.png`
- alto≈36 px · y≈970 · n=238 · «predefinidos6» (28.23 s) · modelo: ZillaSlabHighlight-Regular 1.00 · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e3_6_28.23.png`
- alto≈36 px · y≈970 · n=238 · «predefinidos6» (30.60 s) · modelo: ZillaSlabHighlight-Regular 0.99 · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e3_6_30.60.png`
- alto≈38 px · y≈983 · n=208 · «Digital» (40.07 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e3_7_40.07.png`
- alto≈39 px · y≈982 · n=208 · «Digital» (42.23 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e3_7_42.23.png`
- alto≈258 px · y≈777 · n=1 · «Riser» (3.77 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e22_5_3.77.png`
- alto≈210 px · y≈780 · n=17 · «Riser» (3.17 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v19\fuentes\e18_5_3.17.png`
