# v18 — 🎬✨ ¿Querés hacer títulos llamativos para tus videos sin pasar horas editandoTe traemos una fórm.mp4
30.4 s · 720x1280 · 30.0 fps · idioma es
Coordenadas en LIENZO 1080x1920, PRIMERO respecto del ENCUADRE: techo y=0 · piso y=1920 · laterales x=0 y x=1080 (Leandro 23-10); la zona respecto de la cabeza/cuerpo también vale, de complemento. Mecánico: interpretar, no creer a ciegas.

## Habla (Whisper medium; tramos por pausa ≥0,35 s)
[0.00–6.08] Si querés aprender a hacer este tipo de títulos pero no tenés mucho tiempo para estar editando, hoy te traigo una fórmula sencilla para
[6.08–7.34] que apliques en todos tus vídeos.
[7.44–13.58] Es tan fácil como colocar una palabra grande junto con una frase pequeña y a esto añadirle stickers, obteniendo
[13.58–15.10] resultados como estos.
[15.96–21.72] Como tip extra podemos jugar con las combinaciones de fuente para lograr algo mucho más variado, como por ejemplo esto,
[21.98–22.84] esto o esto.
[23.00–28.76] Y para que no pierdas tiempo buscando, comenta la palabra fuente y te enviamos un listado con más de 10 combinaciones listas para usar.
[28.76–30.14] Y seguinos para más consejos.

## Cortes de plano (escena ffmpeg) — 3 seguros (≥0.35) · 8 dudosos 0,15-0,35 (zoom seco, flash, movimiento o corte suave)
(c<n> = n.º de cuadro del video a 30 fps, desde c0; el corte cae en el 1.er cuadro del plano nuevo)
seguros: 7.30 c219 · 15.90 c477 · 22.87 c686
dudosos: 2.07 c62(0.27) · 4.20 c126(0.25) · 5.33 c160(0.21) · 12.97 c389(0.19) · 18.63 c559(0.22) · 20.43 c613(0.25) · 24.50 c735(0.17) · 25.80 c774(0.20)
duración de plano: mediana 7.41 s · min 6.97 · max 8.60 · 4 planos

## Por tramo entre cortes: persona (YOLO pose) + zoom (escala ORB acumulada)
persona: techo→pelo / ojos / mentón≈ / hombros = y en px desde el techo · mentón→piso px · lateral→cuerpo px (izq y der) · ancho caja persona % · n = personas · zoom: escala acumulada en el tramo (medida cada 1 cuadros (0.033 s)); salto = ≥4 % en un paso o en 2 pasos seguidos del mismo lado (≤ 0.07 s: zoom SECO; más lento = progresivo) · 25-10: ZOOM medido en el FONDO (persona y textos tapados) contra el 1.er cuadro del plano; salto = ≥6 % en ~0,1 s (SECO ≤ 0,2 s)
[0.00–7.30] techo→pelo 584 · ojos 786 · mentón≈959 (→piso 961) · hombros 1187 · lateral izq→cuerpo 58 · cuerpo→lateral der 6 · cara x≈573 · ancho 93 % · n=1 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×0.99 (quieto) · min ×0.79 máx ×1.04 · SALTOS 1.97→2.07 ×1.21 SECO 3.37→4.20 ×0.80 rápido 5.23→5.33 ×1.21 SECO
[7.30–15.90] techo→pelo 674 · ojos 872 · mentón≈1032 (→piso 888) · hombros 1202 · lateral izq→cuerpo 38 · cuerpo→lateral der 94 · cara x≈459 · ancho 87 % · n=1 · zoom [cabeza, respaldo: fondo con 37 puntos] neto ×0.95 (-0.6 %/s) · min ×0.92 máx ×1.03 · PROGRESIVO 12.83→13.63 ×1.07 (+9 %/s) 13.63→14.70 ×0.93 (-6 %/s)
[15.90–22.87] techo→pelo 574 · ojos 790 · mentón≈988 (→piso 932) · hombros 1126 · lateral izq→cuerpo 69 · cuerpo→lateral der 62 · cara x≈579 · ancho 88 % · n=1 · zoom [cabeza, respaldo: fondo con 36 puntos] neto ×0.99 (quieto) · min ×0.95 máx ×1.27 · SALTOS 18.53→18.63 ×1.23 SECO 20.33→20.43 ×0.78 SECO · PROGRESIVO 18.10→18.43 ×0.83 (-53 %/s) 19.07→19.77 ×0.92 (-11 %/s) 19.77→20.40 ×1.06 (+10 %/s)
[22.87–30.39] techo→pelo 639 · ojos 871 · mentón≈1056 (→piso 864) · hombros 1220 · lateral izq→cuerpo 80 · cuerpo→lateral der 10 · cara x≈546 · ancho 91 % · n=2 · zoom [cabeza, respaldo: fondo con 40 puntos] neto ×0.69 (-4.2 %/s) · min ×0.59 máx ×1.15 · SALTOS 25.70→25.80 ×0.93 SECO 28.20→28.30 ×0.93 SECO · PROGRESIVO 22.97→23.47 ×1.09 (+17 %/s) 24.60→25.63 ×0.93 (-7 %/s) 25.97→26.70 ×1.08 (+11 %/s) 27.90→28.97 ×0.65 (-33 %/s) 28.97→29.40 ×1.13 (+30 %/s) · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) 28.67 ×0.79 28.80 ×0.91 29.07 ×1.09

## Textos en pantalla (OCR cada 1 cuadros (0.033 s); 82 eventos) — t0–t1 | texto | px de la caja al techo · piso · lateral izq · lateral der | centro y % del alto | alto renglón (caja OCR) | ancho % | zona vs cabeza | ¿lo dice la voz?
(alto caja OCR ≈ 1,3-1,4 × altura de MAYÚSCULA; texto de pantallas/UI/afiches también aparece acá)
(29-10: cada renglón arranca con c<1.er cuadro leído>–c<último cuadro leído>; el OCR lee un texto cuando ya es LEGIBLE: un fundido o una escala pueden empezar 1-4 cuadros antes → `aperturas.json` / sección Aperturas)
c2–c61 0.07–2.07 | titulos | techo 422 · piso 1273 · izq 51 · der 62 | y 28 % | 225 | 90 % | ARRIBA del pelo | DICHO | entra armándose (letra por letra / por partes) en 0.27 s (entero desde 0.33) · lecturas a medio armar: t · ti · titl · titul
c4–c61 0.13–2.07 | como hacer | techo 381 · piso 1476 · izq 68 · der 594 | y 21 % | 63 | 39 % | ARRIBA del pelo | parcial
c4–c61 0.13–2.07 | llamativos | techo 628 · piso 1222 · izq 634 · der 98 | y 35 % | 69 | 32 % | pelo/frente | no
c62–c74 2.07–2.50 | pero no | techo 386 · piso 1472 · izq 249 · der 608 | y 22 % | 63 | 21 % | ARRIBA del pelo | DICHO
c65–c65 2.17–2.20 | B | techo 788 · piso 1114 · izq 630 · der 429 | y 41 % | 18 | 2 % | CARA | —
c75–c95 2.50–3.20 | pero no tenes mucho | techo 380 · piso 1473 · izq 246 · der 225 | y 22 % | 68 | 56 % | ARRIBA del pelo | DICHO
c85–c95 2.83–3.20 | tiempo | techo 387 · piso 1276 · izq 56 · der 182 | y 27 % | 256 | 78 % | ARRIBA del pelo | DICHO
c96–c106 3.20–3.57 | para estar | techo 507 · piso 1340 · izq 377 · der 373 | y 28 % | 74 | 31 % | pelo/frente | DICHO
c107–c125 3.57–4.20 | editando | techo 510 · piso 1347 · izq 394 · der 393 | y 28 % | 63 | 27 % | ARRIBA del pelo | DICHO
c126–c142 4.20–4.77 | hoy te traigo | techo 506 · piso 1335 · izq 334 · der 335 | y 28 % | 80 | 38 % | ARRIBA del pelo | DICHO
c143–c175 4.77–5.87 | una formula | techo 428 · piso 1438 · izq 192 · der 504 | y 24 % | 54 | 36 % | ARRIBA del pelo | DICHO
c160–c175 5.33–5.87 | sencilla | techo 436 · piso 1272 · izq 131 · der 139 | y 28 % | 212 | 75 % | ARRIBA del pelo | DICHO
c176–c181 5.87–6.07 | para que | techo 513 · piso 1336 · izq 394 · der 392 | y 29 % | 70 | 27 % | pelo/frente | DICHO
c182–c197 6.07–6.60 | apliques | techo 507 · piso 1340 · izq 402 · der 398 | y 28 % | 74 | 26 % | pelo/frente | DICHO
c198–c218 6.60–7.30 | en | techo 471 · piso 1378 · izq 292 · der 669 | y 26 % | 70 | 11 % | ARRIBA del pelo | DICHO
c203–c218 6.77–7.30 | todos | techo 604 · piso 1240 · izq 696 · der 141 | y 33 % | 76 | 22 % | pelo/frente | DICHO
c207–c218 6.90–7.30 | tus | techo 808 · piso 1030 · izq 281 · der 647 | y 44 % | 81 | 14 % | al lado de la cara | DICHO
c209–c218 6.97–7.30 | videos | techo 970 · piso 861 · izq 670 · der 130 | y 53 % | 88 | 26 % | mentón→hombros (cuello) | DICHO
c219–c229 7.30–7.67 | es tan | techo 570 · piso 1290 · izq 374 · der 506 | y 31 % | 60 | 19 % | ARRIBA del pelo | DICHO
c222–c222 7.40–7.43 | 业 | techo 1072 · piso 584 · izq 618 · der 231 | y 63 % | 264 | 21 % | mentón→hombros (cuello) | —
c230–c239 7.67–8.00 | facil | techo 558 · piso 1288 · izq 398 · der 531 | y 31 % | 74 | 14 % | ARRIBA del pelo | DICHO
c240–c247 8.00–8.27 | como | techo 573 · piso 1290 · izq 387 · der 502 | y 31 % | 57 | 18 % | ARRIBA del pelo | DICHO
c248–c259 8.27–8.67 | colocar | techo 558 · piso 1284 · izq 358 · der 471 | y 31 % | 78 | 23 % | ARRIBA del pelo | DICHO
c250–c250 8.33–8.37 | 面 | techo 852 · piso 1058 · izq 402 · der 658 | y 45 % | 10 | 2 % | CARA | —
c275–c388 9.17–12.97 | grande | techo 402 · piso 1236 · izq 80 · der 85 | y 28 % | 282 | 85 % | ARRIBA del pelo | DICHO
c293–c293 9.77–9.80 | 9 | techo 843 · piso 1053 · izq 396 · der 645 | y 45 % | 24 | 4 % | CARA | —
c297–c297 9.90–9.93 | 日 | techo 838 · piso 1064 · izq 416 · der 640 | y 44 % | 18 | 2 % | CARA | —
c308–c388 10.27–12.97 | frase pequena | techo 621 · piso 1236 · izq 596 · der 88 | y 34 % | 63 | 37 % | ARRIBA del pelo | DICHO
c383–c409 12.77–13.67 | 日 | techo 878 · piso 1019 · izq 392 · der 645 | y 46 % | 22 | 4 % | CARA | —
c390–c390 13.00–13.03 | 业 | techo 1167 · piso 416 · izq 550 · der 234 | y 70 % | 338 | 27 % | debajo de hombros (torso) | —
c392–c410 13.07–13.70 | obteniendo | techo 510 · piso 1348 · izq 354 · der 352 | y 28 % | 62 | 35 % | ARRIBA del pelo | DICHO
c411–c427 13.70–14.27 | resultados | techo 512 · piso 1350 · izq 372 · der 370 | y 28 % | 58 | 31 % | ARRIBA del pelo | DICHO
c428–c438 14.27–14.63 | como estos: | techo 516 · piso 1350 · izq 350 · der 345 | y 28 % | 54 | 36 % | ARRIBA del pelo | DICHO
c439–c451 14.63–15.07 | outfits | techo 398 · piso 1269 · izq 118 · der 130 | y 27 % | 254 | 77 % | ARRIBA del pelo | no
c439–c451 14.63–15.07 | para este verano | techo 621 · piso 1238 · izq 314 · der 314 | y 34 % | 62 | 42 % | ARRIBA del pelo | no
c452–c464 15.07–15.50 | errores | techo 450 · piso 1312 · izq 100 · der 117 | y 28 % | 158 | 80 % | ARRIBA del pelo | no
c452–c464 15.07–15.50 | que danan tu pelo | techo 604 · piso 1248 · izq 494 · der 96 | y 33 % | 68 | 45 % | ARRIBA del pelo | no
c465–c476 15.50–15.90 | como | techo 378 · piso 1466 · izq 108 · der 746 | y 22 % | 76 | 21 % | ARRIBA del pelo | DICHO
c465–c476 15.50–15.90 | vend | techo 420 · piso 1286 · izq 138 · der 303 | y 27 % | 214 | 59 % | ARRIBA del pelo | no
c465–c476 15.50–15.90 | mas con historias | techo 622 · piso 1245 · izq 539 · der 103 | y 34 % | 52 | 41 % | ARRIBA del pelo | no
c477–c502 15.90–16.77 | como tip extra | techo 508 · piso 1342 · izq 306 · der 303 | y 28 % | 69 | 44 % | ARRIBA del pelo | DICHO
c503–c517 16.77–17.27 | podemos jugar | techo 510 · piso 1342 · izq 298 · der 294 | y 28 % | 68 | 45 % | ARRIBA del pelo | DICHO
c518–c524 17.27–17.50 | con las | techo 510 · piso 1346 · izq 426 · der 422 | y 28 % | 64 | 22 % | ARRIBA del pelo | DICHO
c521–c521 17.37–17.40 | S | techo 1120 · piso 636 · izq 148 · der 758 | y 63 % | 164 | 16 % | debajo de hombros (torso) | —
c525–c583 17.50–19.47 | combinaciones de | techo 416 · piso 1443 · izq 271 · der 217 | y 23 % | 62 | 55 % | ARRIBA del pelo | DICHO
c542–c562 18.07–18.77 | fuentes | techo 398 · piso 1293 · izq 126 · der 120 | y 27 % | 230 | 77 % | ARRIBA del pelo | DICHO
c556–c562 18.53–18.77 | combinaciones de | techo 351 · piso 1506 · izq 245 · der 238 | y 20 % | 63 | 55 % | ARRIBA del pelo | DICHO
c563–c569 18.77–19.00 | puertos | techo 403 · piso 1273 · izq 182 · der 190 | y 27 % | 244 | 66 % | pelo/frente | no
c570–c583 19.00–19.47 | fuer | techo 421 · piso 1238 · izq 132 · der 413 | y 29 % | 261 | 50 % | pelo/frente | no
c570–c576 19.00–19.23 | eS | techo 486 · piso 1298 · izq 694 · der 138 | y 29 % | 136 | 23 % | pelo/frente | no
c584–c599 19.47–20.00 | mucho mas | techo 320 · piso 1526 · izq 357 · der 358 | y 19 % | 75 | 34 % | ARRIBA del pelo | DICHO
c584–c612 19.47–20.43 | VARIADO | techo 375 · piso 1330 · izq 210 · der 207 | y 25 % | 214 | 61 % | ARRIBA del pelo | DICHO
c600–c612 20.00–20.43 | muchemis | techo 320 · piso 1526 · izq 360 · der 358 | y 19 % | 75 | 33 % | ARRIBA del pelo | no
c614–c635 20.47–21.20 | como por ejemplo | techo 508 · piso 1340 · izq 246 · der 246 | y 28 % | 72 | 54 % | ARRIBA del pelo | DICHO
c636–c651 21.20–21.73 | esto puede | techo 381 · piso 1444 · izq 62 · der 644 | y 22 % | 94 | 35 % | ARRIBA del pelo | parcial
c636–c651 21.20–21.73 | 的 | techo 417 · piso 1458 · izq 512 · der 524 | y 23 % | 45 | 4 % | ARRIBA del pelo | —
c636–c651 21.20–21.73 | ahorrarte | techo 441 · piso 1292 · izq 81 · der 80 | y 28 % | 188 | 85 % | ARRIBA del pelo | no
c636–c651 21.20–21.73 | dinero | techo 580 · piso 1244 · izq 812 · der 81 | y 33 % | 96 | 17 % | pelo/frente | no
c652–c669 21.73–22.33 | creeen | techo 352 · piso 1514 · izq 754 · der 88 | y 20 % | 54 | 22 % | ARRIBA del pelo | no
c652–c669 21.73–22.33 | INSTRAGRAM | techo 394 · piso 1305 · izq 120 · der 86 | y 26 % | 220 | 81 % | ARRIBA del pelo | no
c670–c685 22.33–22.87 | como conseguir | techo 321 · piso 1530 · izq 266 · der 261 | y 19 % | 69 | 51 % | ARRIBA del pelo | no
c670–c685 22.33–22.87 | CLIENTES | techo 380 · piso 1353 · izq 74 · der 68 | y 25 % | 188 | 87 % | ARRIBA del pelo | no
c670–c685 22.33–22.87 | con historias | techo 530 · piso 1306 · izq 392 · der 348 | y 30 % | 84 | 31 % | ARRIBA del pelo | no
c686–c687 22.87–22.93 | 山 | techo 823 · piso 880 · izq 739 · der 105 | y 49 % | 218 | 22 % | al lado de la cara | —
c688–c698 22.93–23.30 | y para que | techo 512 · piso 1336 · izq 363 · der 366 | y 29 % | 72 | 32 % | ARRIBA del pelo | DICHO
c699–c712 23.30–23.77 | no pierdas | techo 510 · piso 1342 · izq 369 · der 368 | y 28 % | 68 | 32 % | ARRIBA del pelo | DICHO
c713–c735 23.77–24.53 | tiempo buscando | techo 506 · piso 1342 · izq 254 · der 255 | y 28 % | 72 | 53 % | ARRIBA del pelo | DICHO
c736–c747 24.53–24.93 | comenta la | techo 510 · piso 1347 · izq 358 · der 360 | y 28 % | 63 | 33 % | ARRIBA del pelo | DICHO
c748–c759 24.93–25.33 | palabra | techo 503 · piso 1337 · izq 406 · der 420 | y 28 % | 80 | 23 % | ARRIBA del pelo | DICHO
c762–c805 25.40–26.87 | "fuente" | techo 412 · piso 1313 · izq 132 · der 134 | y 27 % | 195 | 75 % | ARRIBA del pelo | DICHO | entra armándose (letra por letra / por partes) en 0.10 s (entero desde 25.50) · lecturas a medio armar: "ful · "fuen
c774–c789 25.80–26.33 | y te enviamos | techo 586 · piso 1262 · izq 308 · der 308 | y 32 % | 72 | 43 % | ARRIBA del pelo | DICHO
c790–c805 26.33–26.87 | un listado | techo 588 · piso 1269 · izq 380 · der 376 | y 32 % | 63 | 30 % | ARRIBA del pelo | DICHO
c806–c818 26.87–27.30 | con mas de | techo 508 · piso 1347 · izq 348 · der 362 | y 28 % | 64 | 34 % | ARRIBA del pelo | DICHO
c819–c841 27.30–28.07 | 10 | techo 358 · piso 1358 · izq 410 · der 416 | y 24 % | 204 | 24 % | ARRIBA del pelo | DICHO
c825–c825 27.50–27.53 | V | techo 1082 · piso 744 · izq 861 · der 114 | y 59 % | 94 | 10 % | mentón→hombros (cuello) | —
c827–c841 27.57–28.07 | combinaciones | techo 560 · piso 1281 · izq 208 · der 200 | y 31 % | 80 | 62 % | ARRIBA del pelo | DICHO
c842–c861 28.07–28.73 | listas | techo 413 · piso 1265 · izq 266 · der 230 | y 28 % | 242 | 54 % | ARRIBA del pelo | DICHO
c850–c853 28.33–28.47 | para usar | techo 618 · piso 1234 · izq 398 · der 388 | y 34 % | 68 | 27 % | ARRIBA del pelo | DICHO
c863–c865 28.77–28.87 | seguinos | techo 530 · piso 1306 · izq 24 · der 752 | y 30 % | 84 | 28 % | ARRIBA del pelo | DICHO
c866–c879 28.87–29.33 | y seguinos | techo 674 · piso 1164 · izq 242 · der 482 | y 37 % | 82 | 33 % | ARRIBA del pelo | DICHO
c880–c887 29.33–29.60 | para mas | techo 702 · piso 1143 · izq 317 · der 455 | y 39 % | 75 | 28 % | pelo/frente | DICHO
c888–c906 29.60–30.23 | consejos | techo 698 · piso 1143 · izq 322 · der 462 | y 38 % | 80 | 27 % | pelo/frente | DICHO

## Zonas donde aparece texto DICHO (candidato a subtítulo / eventual), por franja de 80 px
y≈560 px desde el techo (29 %; 1360 px al piso): 26 eventos · alto mediano 72 px · palabras/evento mediana 2 (max 3) · dura mediana 0.50 s · zonas ARRIBA del pelo 23, pelo/frente 3
y≈480 px desde el techo (25 %; 1440 px al piso): 8 eventos · alto mediano 200 px · palabras/evento mediana 1 (max 2) · dura mediana 0.87 s · zonas ARRIBA del pelo 8
y≈640 px desde el techo (33 %; 1280 px al piso): 7 eventos · alto mediano 63 px · palabras/evento mediana 2 (max 3) · dura mediana 0.53 s · zonas ARRIBA del pelo 6, pelo/frente 1
y≈400 px desde el techo (21 %; 1520 px al piso): 4 eventos · alto mediano 65 px · palabras/evento mediana 2 (max 4) · dura mediana 0.42 s · zonas ARRIBA del pelo 4
y≈720 px desde el techo (38 %; 1200 px al piso): 3 eventos · alto mediano 80 px · palabras/evento mediana 2 (max 2) · dura mediana 0.47 s · zonas pelo/frente 2, ARRIBA del pelo 1
y≈880 px desde el techo (46 %; 1040 px al piso): 1 eventos · alto mediano 81 px · palabras/evento mediana 1 (max 1) · dura mediana 0.40 s · zonas al lado de la cara 1

## Inserts / pip / carteles (eventos_video: lee TODOS los cuadros en chico; 3 elementos) — tipo | t0–t1 | dura | caja px (izq, techo, der, piso) | cómo entra | cómo sale
overlay | c64–c85 2.13–2.83 | 0.70 s | 60, 361, 1020, 599 | seco | seco
overlay | c80–c96 2.67–3.20 | 0.53 s | 60, 361, 1020, 660 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | seco
insert | c389–c477 12.97–15.90 | 2.93 s | 180, 720, 720, 1200 | seco | seco

## Aperturas cuadro a cuadro (aperturas.py; 71 textos con caja OCR ≥ 40 px)
c<1.er leído>–c<último leído> | «texto» | centro y · alto caja OCR | ENTRA tipo · cuadros (c→c) · alfa y opac por cuadro · 1.er cuadro visible vs la caja estable (alto ×, ancho ×, dy/dx en altos/anchos) | SALE ídem
(alfa = COBERTURA de los píxeles del texto entero · opac = INTENSIDAD; 1 = entero. Aprox.: «fondo se mueve» ≥ 0,25 o «reemplaza» = ensuciado. Cada cuadro con su caja OCR y su caja de tinta: vNN/aperturas.json)
c850–c853 | «para usar» | y 34 % · 68 px · letra #8B8B8B | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 3 cuadros (c843→c845) · alfa 0.43·0.66·0.85 · opac 1.00·0.98·0.97 · 1.er visible alto ×0.98 ancho ×1.06 dy -0.02 dx +0.02 [piso 0.16 sin el texto; fondo se mueve 0.33] | SALE CORTE [fondo se mueve 0.38]
c863–c865 | «seguinos» | y 30 % · 84 px · letra #FFFAF4 | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 2 cuadros (c864→c865) · alfa 0.39·1.00 · opac 0.99·0.99 · 1.er visible alto ×0.98 ancho ×0.94 dy -0.23 dx +0.03 [fondo se mueve 0.34; reemplaza a «listas»] | SALE GRADUAL (opaco, sin escala ni desplazamiento medibles) · 2 cuadros (c863→c864) · alfa 1.00·0.45 · opac 0.99·0.99 · 1.er visible alto ×1.02 ancho ×1.04 dy +0.25 dx +0.08
c866–c879 | «y seguinos» | y 37 % · 82 px · letra #0D0D0C | ENTRA CORTE [fondo se mueve 0.54] | SALE SE VA ABAJO · 4 cuadros (c876→c879) · alfa 0.95·0.30·0.28·0.02 · opac 0.99·0.99·0.99·0.99 · 1.er visible alto ×1.04 ancho ×1.01 dy +0.30 dx +0.06 [lo reemplaza «consejos»]
c880–c887 | «para mas» | y 39 % · 75 px · letra #90908E | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 3 cuadros (c873→c875) · alfa 0.18·0.70·0.89 · opac 0.79·0.86·0.90 · 1.er visible alto ×1.44 ancho ×1.09 dy -0.25 dx -0.06 [piso 0.09 sin el texto; fondo se mueve 0.48; reemplaza a «y seguinos»] | SALE GRADUAL (opaco, sin escala ni desplazamiento medibles) · 3 cuadros (c884→c886) · alfa 0.97·0.29·0.02 · opac 0.98·0.98·0.98 · 1.er visible alto ×1.02 ancho ×0.95 dy +0.01 dx +0.01 [lo reemplaza «consejos»]
Entran y salen en ≤ 1 cuadro (67): c2–c61 «titulos» (desde el inicio / CORTE) · c4–c61 «llamativos» (CORTE / CORTE) · c4–c61 «como hacer» (CORTE / CORTE) · c62–c74 «pero no» (CORTE / sin medida (el texto no se separa del fondo)) · c75–c95 «pero no tenes mucho» (CORTE / CORTE) · c85–c95 «tiempo» (CORTE / CORTE) · c96–c106 «para estar» (CORTE / CORTE) · c107–c125 «editando» (CORTE / CORTE) · c126–c142 «hoy te traigo» (CORTE / CORTE) · c143–c175 «una formula» (CORTE / CORTE) · c160–c175 «sencilla» (CORTE / CORTE) · c176–c181 «para que» (CORTE / CORTE) · c182–c197 «apliques» (CORTE / CORTE) · c198–c218 «en» (CORTE / CON EL CORTE (c219)) · c203–c218 «todos» (CORTE / CON EL CORTE (c219)) · c207–c218 «tus» (CORTE / CON EL CORTE (c219)) · c209–c218 «videos» (CORTE / CON EL CORTE (c219)) · c219–c229 «es tan» (CON EL CORTE (c219) / CORTE) · c230–c239 «facil» (CORTE / CORTE) · c240–c247 «como» (CORTE / CORTE) · c248–c259 «colocar» (CORTE / CORTE) · c275–c388 «grande» (CORTE / CORTE) · c308–c388 «frase pequena» (CORTE / CORTE) · c392–c410 «obteniendo» (CORTE / CORTE) · c411–c427 «resultados» (CORTE / CORTE) · c428–c438 «como estos:» (CORTE / CORTE) · c439–c451 «outfits» (CORTE / CORTE) · c439–c451 «para este verano» (CORTE / CORTE) · c452–c464 «errores» (CORTE / CORTE) · c452–c464 «que danan tu pelo» (CORTE / CORTE) · c465–c476 «vend» (CORTE / CON EL CORTE (c477)) · c465–c476 «como» (CORTE / CON EL CORTE (c477)) · c465–c476 «mas con historias» (CORTE / CON EL CORTE (c477)) · c477–c502 «como tip extra» (CON EL CORTE (c477) / CORTE) · c503–c517 «podemos jugar» (CORTE / CORTE) · c518–c524 «con las» (CORTE / CORTE) · c525–c583 «combinaciones de» (CORTE / CORTE) · c542–c562 «fuentes» (CORTE / CORTE) · c556–c562 «combinaciones de» (CORTE / CORTE) · c563–c569 «puertos» (CORTE / CORTE) · c570–c583 «fuer» (CORTE / CORTE) · c570–c576 «eS» (CORTE / CORTE) · c584–c612 «VARIADO» (CORTE / CORTE) · c584–c612 «mucho mas» (CORTE / CORTE) · c614–c635 «como por ejemplo» (CORTE / CORTE) · c636–c651 «ahorrarte» (CORTE / CORTE) · c636–c651 «dinero» (CORTE / CORTE) · c636–c651 «esto puede» (CORTE / CORTE) · c636–c651 «的» (CORTE / CORTE) · c652–c669 «INSTRAGRAM» (CORTE / CORTE) · c652–c669 «creeen» (CORTE / CORTE) · c670–c685 «CLIENTES» (CORTE / CON EL CORTE (c686)) · c670–c685 «con historias» (CORTE / CON EL CORTE (c686)) · c670–c685 «como conseguir» (CORTE / CON EL CORTE (c686)) · c688–c698 «y para que» (CON EL CORTE (c686) / CORTE) · c699–c712 «no pierdas» (CORTE / CORTE) · c713–c735 «tiempo buscando» (CORTE / CORTE) · c736–c747 «comenta la» (CORTE / CORTE) · c748–c759 «palabra» (CORTE / CORTE) · c762–c805 «"fuente"» (CORTE / CORTE) · c774–c789 «y te enviamos» (CORTE / CORTE) · c790–c805 «un listado» (CORTE / CORTE) · c806–c818 «con mas de» (CORTE / CORTE) · c819–c841 «10» (CORTE / CORTE) · c827–c841 «combinaciones» (CORTE / CORTE) · c842–c861 «listas» (CORTE / CORTE) · c888–c906 «consejos» (CORTE / hasta el final)

## Tipografía por ESTILO de texto — RECORTES CERRADOS para mirar (Read de cada .png: son chicos)
estilo = alto de renglón OCR ±12 px (lienzo 1920) + franja y ±150 px · n = renglones OCR de ese estilo en el video
modelo local `fuente_texto.py` (Storia): se informa SÓLO si su lectura «tal cual» y «tinta» coinciden; con texto de color o
sobre fondo movido falla (v15: todo «ZillaSlabHighlight 0,97») → la familia la decide quien MIRA el recorte.
- alto≈68 px · y≈638 · n=251 · «danan» (15.07 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e6_4_15.07.png`
- alto≈72 px · y≈544 · n=251 · «ejemplo» (20.47 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e6_4_20.47.png`
- alto≈62 px · y≈652 · n=217 · «verano» (14.63 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e5_4_14.63.png`
- alto≈63 px · y≈652 · n=217 · «pequena» (10.27 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e5_4_10.27.png`
- alto≈58 px · y≈455 · n=111 · «combinaciones» (17.50 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e5_3_17.50.png`
- alto≈63 px · y≈456 · n=111 · «formula» (4.77 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e5_3_4.77.png`
- alto≈285 px · y≈546 · n=99 · «grande» (9.17 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e24_4_9.17.png`
- alto≈282 px · y≈546 · n=99 · «grande» (11.20 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e24_4_11.20.png`
- alto≈322 px · y≈544 · n=2 · «grnde» (12.50 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e27_4_12.50.png`
- alto≈314 px · y≈548 · n=8 · «grnde» (12.27 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v18\fuentes\e26_4_12.27.png`
