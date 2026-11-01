# v04 — Muchas veces un vídeo no despega por detalles tan pequeños que ni te das cuenta de que los estás.mp4
34.3 s · 720x1280 · 30.0 fps · idioma es
Coordenadas en LIENZO 1080x1920, PRIMERO respecto del ENCUADRE: techo y=0 · piso y=1920 · laterales x=0 y x=1080 (Leandro 23-10); la zona respecto de la cabeza/cuerpo también vale, de complemento. Mecánico: interpretar, no creer a ciegas.

## Habla (Whisper medium; tramos por pausa ≥0,35 s)
[0.00–2.86] Si haces estas cuatro cosas es imposible que tu vídeo no se haga viral.
[2.96–6.94] Si al hablar dices te cuento en vez de os cuento, la gente conecta contigo.
[7.06–9.40] Básicamente porque le estás hablando a ellos, no a un público general.
[9.52–13.56] Si en tu guión dices haz esto en lugar de podrías hacer esto, transmites confianza.
[13.64–15.18] Si tú no te lo crees, nadie se lo cree.
[15.30–20.48] Si tu vídeo va de un solo tema en lugar de cinco temas random, el algoritmo va a enseñar ese vídeo a tu audiencia.
[20.66–24.18] Que ya sé que quieres meterlo todo en un solo vídeo, pero no, eso no funciona.
[24.28–30.40] Y mi favorita, si te grabas mientras haces un café o mientras te maquillas, la gente va a escucharte y vas a conseguir toda su atención.
[30.60–34.12] Si quieres aprender a hacer vídeos virales, sígueme que te voy a enseñar exactamente cómo hacerlo.

## Cortes de plano (escena ffmpeg) — 0 seguros (≥0.35) · 2 dudosos 0,15-0,35 (zoom seco, flash, movimiento o corte suave)
seguros: 
dudosos: 13.57(0.17) · 30.50(0.24)

## Por tramo entre cortes: persona (YOLO pose) + zoom (escala ORB acumulada)
persona: techo→pelo / ojos / mentón≈ / hombros = y en px desde el techo · mentón→piso px · lateral→cuerpo px (izq y der) · ancho caja persona % · n = personas · zoom: escala acumulada en el tramo (medida cada 2 cuadros (0.067 s)); salto = ≥4 % en un paso o en 2 pasos seguidos del mismo lado (≤ 0.13 s: zoom SECO; más lento = progresivo) · 25-10: ZOOM medido en el FONDO (persona y textos tapados) contra el 1.er cuadro del plano; salto = ≥6 % en ~0,1 s (SECO ≤ 0,2 s)
[0.00–34.32] techo→pelo 494 · ojos 705 · mentón≈898 (→piso 1022) · hombros 1100 · lateral izq→cuerpo 8 · cuerpo→lateral der 23 · cara x≈530 · ancho 97 % · n=3 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×1.03 (+0.1 %/s) · min ×0.82 máx ×1.18 · SALTOS 9.27→9.40 ×0.93 SECO 13.47→13.60 ×1.11 SECO 15.20→15.33 ×0.93 SECO 20.60→20.73 ×1.06 SECO 22.87→23.00 ×0.94 SECO 25.00→25.13 ×1.06 SECO · PROGRESIVO 0.53→1.00 ×0.92 (-18 %/s) 1.00→1.87 ×1.09 (+10 %/s) 2.33→4.00 ×0.89 (-6 %/s) 4.20→4.80 ×1.06 (+11 %/s) 4.80→5.60 ×0.93 (-9 %/s) 5.60→6.53 ×1.07 (+7 %/s) 7.47→8.40 ×0.89 (-12 %/s) 8.87→9.27 ×1.10 (+26 %/s) 9.93→10.80 ×0.91 (-11 %/s) 16.80→17.20 ×0.93 (-16 %/s) 17.20→17.60 ×1.11 (+28 %/s) 17.73→18.20 ×1.08 (+16 %/s) 18.20→19.13 ×0.87 (-14 %/s) 19.13→19.73 ×1.07 (+12 %/s) 19.73→20.60 ×0.89 (-13 %/s) 20.60→21.27 ×1.07 (+11 %/s) 21.67→22.47 ×1.09 (+12 %/s) 22.47→23.67 ×0.81 (-16 %/s) 23.67→24.33 ×1.19 (+29 %/s) 24.33→24.93 ×0.91 (-15 %/s) 24.93→26.67 ×1.08 (+5 %/s) 26.67→27.93 ×0.91 (-7 %/s) 29.20→29.73 ×1.11 (+20 %/s) 30.13→30.47 ×0.93 (-21 %/s) 31.67→32.20 ×1.14 (+26 %/s) 32.20→32.80 ×0.90 (-16 %/s) · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) 7.67 ×0.91 8.40 ×1.08 8.93 ×1.09 17.20 ×1.11 18.27 ×0.93 23.87 ×1.08 31.60 ×1.10

## Textos en pantalla (OCR cada 2 cuadros (0.067 s); 107 eventos) — t0–t1 | texto | px de la caja al techo · piso · lateral izq · lateral der | centro y % del alto | alto renglón (caja OCR) | ancho % | zona vs cabeza | ¿lo dice la voz?
(alto caja OCR ≈ 1,3-1,4 × altura de MAYÚSCULA; texto de pantallas/UI/afiches también aparece acá)
0.00–0.53 | Si haces estas | techo 382 · piso 1474 · izq 327 · der 324 | y 22 % | 64 | 40 % | ARRIBA del pelo | DICHO
0.53–1.07 | 4cosas, | techo 367 · piso 1486 · izq 424 · der 406 | y 21 % | 68 | 23 % | ARRIBA del pelo | no
0.80–0.87 | MacBookA | techo 1752 · piso 158 · izq 558 · der 466 | y 92 % | 10 | 5 % | debajo de hombros (torso) | no
0.87–0.93 | 3 | techo 1830 · piso 69 · izq 381 · der 660 | y 96 % | 21 | 4 % | debajo de hombros (torso) | —
1.07–1.13 | ha | techo 1318 · piso 585 · izq 669 · der 372 | y 69 % | 16 | 4 % | debajo de hombros (torso) | no
1.07–1.13 | MacBookAr | techo 1764 · piso 138 · izq 560 · der 454 | y 92 % | 18 | 6 % | debajo de hombros (torso) | no
1.07–1.13 | 1 | techo 1834 · piso 68 · izq 291 · der 760 | y 96 % | 18 | 3 % | debajo de hombros (torso) | —
1.07–1.13 | W | techo 1876 · piso 28 · izq 360 · der 696 | y 98 % | 15 | 2 % | debajo de hombros (torso) | —
1.13–1.27 | es | techo 352 · piso 1502 · izq 168 · der 829 | y 20 % | 66 | 8 % | ARRIBA del pelo | DICHO
1.27–1.60 | es imposible qul | techo 345 · piso 1491 · izq 166 · der 446 | y 20 % | 84 | 43 % | ARRIBA del pelo | DICHO | entra armándose (letra por letra / por partes) en 0.27 s (entero desde 1.53) · lecturas a medio armar: es il · es impol · es imposibl|
1.60–1.93 | es imposible que tu videol | techo 354 · piso 1500 · izq 170 · der 178 | y 20 % | 66 | 68 % | ARRIBA del pelo | DICHO | entra armándose (letra por letra / por partes) en 0.27 s (entero desde 1.87) · lecturas a medio armar: es imposible que · es imposible que tu vl
1.93–2.93 | es imposible que tu video | techo 357 · piso 1506 · izq 171 · der 184 | y 20 % | 57 | 67 % | ARRIBA del pelo | DICHO
1.93–2.00 | no | techo 422 · piso 1450 · izq 309 · der 686 | y 23 % | 48 | 8 % | ARRIBA del pelo | DICHO
2.00–2.33 | no se haga | techo 414 · piso 1442 · izq 304 · der 442 | y 23 % | 64 | 31 % | ARRIBA del pelo | DICHO | entra armándose (letra por letra / por partes) en 0.27 s (entero desde 2.27) · lecturas a medio armar: no se · no seha · no sehagl
2.33–2.93 | no se haga viral | techo 414 · piso 1443 · izq 306 · der 312 | y 23 % | 63 | 43 % | ARRIBA del pelo | DICHO
2.93–13.67 | hablar | techo 1378 · piso 515 · izq 325 · der 695 | y 72 % | 27 | 6 % | debajo de hombros (torso) | DICHO
3.00–3.60 | si al hablar | techo 374 · piso 1481 · izq 370 · der 370 | y 21 % | 64 | 31 % | ARRIBA del pelo | DICHO
3.60–3.87 | dices | techo 369 · piso 1477 · izq 452 · der 451 | y 21 % | 74 | 16 % | ARRIBA del pelo | DICHO
3.87–4.40 | "te cuento" | techo 370 · piso 1479 · izq 370 · der 382 | y 21 % | 70 | 30 % | ARRIBA del pelo | DICHO
3.93–30.53 | tecuento | techo 1383 · piso 512 · izq 476 · der 521 | y 73 % | 26 | 8 % | debajo de hombros (torso) | no
4.40–5.07 | en vez de | techo 379 · piso 1483 · izq 398 · der 399 | y 21 % | 58 | 26 % | ARRIBA del pelo | DICHO
5.07–5.67 | "os cuento' | techo 375 · piso 1482 · izq 374 · der 380 | y 21 % | 63 | 30 % | ARRIBA del pelo | DICHO
5.67–6.13 | la gente | techo 375 · piso 1472 · izq 412 · der 412 | y 21 % | 74 | 24 % | ARRIBA del pelo | DICHO
6.13–6.93 | conecta contigo | techo 380 · piso 1473 · izq 294 · der 296 | y 22 % | 68 | 45 % | ARRIBA del pelo | DICHO
6.20–30.53 | conecta | techo 1390 · piso 506 · izq 802 · der 210 | y 73 % | 24 | 6 % | debajo de hombros (torso) | DICHO
7.07–7.53 | basicamente | techo 375 · piso 1484 · izq 340 · der 338 | y 21 % | 62 | 37 % | ARRIBA del pelo | DICHO
7.53–7.87 | porque le estas | techo 373 · piso 1474 · izq 310 · der 308 | y 21 % | 74 | 43 % | ARRIBA del pelo | DICHO
7.87–8.47 | hablando a ellos | techo 378 · piso 1485 · izq 295 · der 292 | y 21 % | 57 | 46 % | ARRIBA del pelo | DICHO
8.47–9.07 | no a un publico | techo 376 · piso 1480 · izq 310 · der 311 | y 21 % | 63 | 42 % | ARRIBA del pelo | DICHO
9.07–9.40 | general | techo 375 · piso 1473 · izq 420 · der 417 | y 21 % | 72 | 22 % | ARRIBA del pelo | DICHO
9.53–10.07 | si en tu guion | techo 375 · piso 1476 · izq 339 · der 338 | y 21 % | 69 | 37 % | ARRIBA del pelo | DICHO
9.53–13.73 | guion | techo 1465 · piso 430 · izq 327 · der 700 | y 77 % | 26 | 5 % | debajo de hombros (torso) | DICHO
10.07–10.40 | dices | techo 372 · piso 1479 · izq 453 · der 452 | y 21 % | 69 | 16 % | ARRIBA del pelo | DICHO
10.40–11.07 | "haz esto" | techo 372 · piso 1480 · izq 387 · der 393 | y 21 % | 68 | 28 % | ARRIBA del pelo | DICHO
10.47–30.53 | haz esto | techo 1466 · piso 430 · izq 478 · der 530 | y 77 % | 24 | 7 % | debajo de hombros (torso) | DICHO
11.07–11.67 | en lugar de | techo 380 · piso 1478 · izq 372 · der 369 | y 21 % | 63 | 31 % | ARRIBA del pelo | DICHO
11.67–12.47 | podrias hacer esto | techo 372 · piso 1478 · izq 254 · der 243 | y 21 % | 70 | 54 % | ARRIBA del pelo | DICHO
11.73–30.53 | podrias | techo 1472 · piso 428 · izq 644 · der 371 | y 77 % | 21 | 6 % | debajo de hombros (torso) | DICHO
12.47–13.00 | transmites | techo 381 · piso 1485 · izq 374 · der 372 | y 21 % | 54 | 31 % | ARRIBA del pelo | DICHO
13.00–13.60 | confianza | techo 378 · piso 1484 · izq 392 · der 390 | y 21 % | 58 | 28 % | ARRIBA del pelo | DICHO
13.20–30.53 | confianza | techo 1473 · piso 422 · izq 794 · der 204 | y 77 % | 26 | 8 % | debajo de hombros (torso) | DICHO
13.60–14.00 | si tu no | techo 370 · piso 1479 · izq 428 · der 428 | y 21 % | 70 | 21 % | ARRIBA del pelo | DICHO
13.67–13.73 | ento | techo 1383 · piso 510 · izq 513 · der 520 | y 73 % | 27 | 4 % | debajo de hombros (torso) | no
13.93–14.00 | sto | techo 1470 · piso 429 · izq 516 · der 531 | y 77 % | 21 | 3 % | debajo de hombros (torso) | no
14.00–14.53 | te lo crees | techo 376 · piso 1482 · izq 382 · der 382 | y 21 % | 62 | 29 % | ARRIBA del pelo | DICHO
14.40–30.53 | hablar | techo 1378 · piso 516 · izq 327 · der 694 | y 72 % | 26 | 5 % | debajo de hombros (torso) | no
14.53–15.27 | nadie se lo cree | techo 380 · piso 1484 · izq 309 · der 306 | y 21 % | 57 | 43 % | ARRIBA del pelo | DICHO
14.67–14.73 | uion | techo 1468 · piso 432 · izq 338 · der 704 | y 77 % | 20 | 4 % | debajo de hombros (torso) | no
14.73–30.53 | guion | techo 1464 · piso 430 · izq 327 · der 700 | y 77 % | 26 | 5 % | debajo de hombros (torso) | no
15.33–16.27 | si tu video va de | techo 380 · piso 1486 · izq 303 · der 300 | y 21 % | 54 | 44 % | ARRIBA del pelo | DICHO
15.33–30.53 | video | techo 1544 · piso 350 · izq 324 · der 704 | y 81 % | 27 | 5 % | debajo de hombros (torso) | DICHO
16.27–17.00 | un solo tema | techo 382 · piso 1485 · izq 346 · der 346 | y 21 % | 52 | 36 % | ARRIBA del pelo | DICHO
16.27–30.53 | 1tema | techo 1545 · piso 345 · izq 480 · der 536 | y 81 % | 30 | 6 % | debajo de hombros (torso) | no
17.00–17.80 | en lugar de 5 | techo 376 · piso 1474 · izq 346 · der 345 | y 21 % | 69 | 36 % | ARRIBA del pelo | DICHO
17.80–18.53 | temas random | techo 382 · piso 1485 · izq 316 · der 316 | y 21 % | 52 | 41 % | ARRIBA del pelo | DICHO
17.80–30.53 | temasrandom | techo 1549 · piso 343 · izq 620 · der 340 | y 81 % | 28 | 11 % | debajo de hombros (torso) | DICHO
18.53–19.13 | el algoritmo va | techo 380 · piso 1478 · izq 314 · der 312 | y 21 % | 63 | 42 % | ARRIBA del pelo | DICHO
19.13–19.40 | a ensenar | techo 380 · piso 1484 · izq 388 · der 387 | y 21 % | 57 | 28 % | ARRIBA del pelo | DICHO
19.40–19.93 | ese video | techo 375 · piso 1484 · izq 396 · der 396 | y 21 % | 61 | 27 % | ARRIBA del pelo | DICHO
19.93–20.47 | a tu audiencia | techo 380 · piso 1486 · izq 328 · der 327 | y 21 % | 54 | 39 % | ARRIBA del pelo | DICHO
20.33–30.53 | tu audiencia ideal | techo 1552 · piso 339 · izq 771 · der 168 | y 82 % | 28 | 13 % | debajo de hombros (torso) | DICHO
20.47–20.67 | ideal | techo 370 · piso 1479 · izq 456 · der 456 | y 21 % | 70 | 16 % | ARRIBA del pelo | no
20.67–21.13 | que ya | techo 384 · piso 1470 · izq 438 · der 432 | y 22 % | 66 | 19 % | ARRIBA del pelo | DICHO
20.67–20.73 | anto | techo 1386 · piso 512 · izq 514 · der 524 | y 73 % | 22 | 4 % | debajo de hombros (torso) | no
20.73–20.80 | oscue | techo 1389 · piso 510 · izq 638 · der 387 | y 73 % | 21 | 5 % | debajo de hombros (torso) | no
21.13–21.40 | se que | techo 369 · piso 1469 · izq 434 · der 434 | y 21 % | 82 | 20 % | ARRIBA del pelo | DICHO
21.40–22.00 | quieres meterlo | techo 374 · piso 1476 · izq 303 · der 300 | y 21 % | 70 | 44 % | ARRIBA del pelo | DICHO
22.00–22.27 | todo en | techo 376 · piso 1480 · izq 423 · der 422 | y 21 % | 63 | 22 % | ARRIBA del pelo | DICHO
22.27–22.33 | un solo | techo 376 · piso 1480 · izq 428 · der 428 | y 21 % | 63 | 21 % | ARRIBA del pelo | DICHO
22.33–22.53 | ojos un | techo 381 · piso 1484 · izq 432 · der 430 | y 21 % | 56 | 20 % | ARRIBA del pelo | parcial
22.53–22.87 | video | techo 372 · piso 1479 · izq 447 · der 448 | y 21 % | 69 | 17 % | ARRIBA del pelo | DICHO
22.87–23.47 | pero no | techo 378 · piso 1474 · izq 424 · der 420 | y 21 % | 68 | 22 % | ARRIBA del pelo | DICHO
23.47–24.27 | eso no funciona | techo 381 · piso 1485 · izq 304 · der 304 | y 21 % | 54 | 44 % | ARRIBA del pelo | DICHO
23.67–23.73 | 9 | techo 712 · piso 1180 · izq 568 · der 464 | y 38 % | 27 | 4 % | CARA | —
24.27–25.13 | y mi favorita | techo 368 · piso 1473 · izq 344 · der 346 | y 21 % | 80 | 36 % | ARRIBA del pelo | DICHO
25.13–25.67 | si te grabas | techo 375 · piso 1467 · izq 335 · der 337 | y 22 % | 78 | 38 % | ARRIBA del pelo | DICHO
25.20–30.60 | grabas | techo 1657 · piso 239 · izq 315 · der 702 | y 87 % | 24 | 6 % | debajo de hombros (torso) | DICHO
25.67–25.87 | mientras | techo 375 · piso 1480 · izq 400 · der 399 | y 21 % | 64 | 26 % | ARRIBA del pelo | DICHO
25.87–26.13 | te haces | techo 375 · piso 1479 · izq 408 · der 408 | y 21 % | 66 | 24 % | ARRIBA del pelo | DICHO
26.07–30.60 | cafe | techo 1664 · piso 235 · izq 500 · der 542 | y 87 % | 21 | 4 % | debajo de hombros (torso) | DICHO
26.13–26.80 | un cafe | techo 369 · piso 1476 · izq 422 · der 423 | y 21 % | 75 | 22 % | ARRIBA del pelo | DICHO
26.80–27.20 | o mientras | techo 376 · piso 1482 · izq 376 · der 374 | y 21 % | 62 | 31 % | ARRIBA del pelo | DICHO
27.00–30.53 | maquillas | techo 1634 · piso 262 · izq 632 · der 367 | y 86 % | 24 | 8 % | debajo de hombros (torso) | DICHO
27.20–27.87 | te maquillas | techo 381 · piso 1480 · izq 352 · der 352 | y 21 % | 58 | 35 % | ARRIBA del pelo | DICHO
27.87–28.20 | la gente | techo 375 · piso 1472 · izq 411 · der 412 | y 21 % | 74 | 24 % | ARRIBA del pelo | DICHO
28.20–28.87 | va a escucharte | techo 382 · piso 1485 · izq 300 · der 300 | y 21 % | 52 | 44 % | ARRIBA del pelo | DICHO
28.87–29.07 | yvas | techo 378 · piso 1473 · izq 456 · der 454 | y 21 % | 69 | 16 % | ARRIBA del pelo | no
29.07–29.87 | a conseguir toda | techo 381 · piso 1480 · izq 290 · der 288 | y 21 % | 58 | 47 % | ARRIBA del pelo | DICHO
29.60–30.60 | atencion | techo 1676 · piso 220 · izq 820 · der 184 | y 88 % | 24 | 7 % | debajo de hombros (torso) | DICHO
29.87–30.53 | su atencion | techo 372 · piso 1479 · izq 330 · der 332 | y 21 % | 69 | 39 % | ARRIBA del pelo | DICHO
30.53–30.87 | si quieres | techo 370 · piso 1470 · izq 392 · der 390 | y 21 % | 80 | 28 % | ARRIBA del pelo | DICHO
30.53–30.60 | hoitar | techo 1434 · piso 460 · izq 312 · der 706 | y 75 % | 26 | 6 % | debajo de hombros (torso) | no
30.53–30.60 | conffaus | techo 1534 · piso 364 · izq 831 · der 166 | y 80 % | 21 | 8 % | debajo de hombros (torso) | no
30.53–30.60 | vllou | techo 1588 · piso 312 · izq 322 · der 710 | y 83 % | 20 | 4 % | debajo de hombros (torso) | no
30.53–30.60 | 1ma | techo 1594 · piso 304 · izq 492 · der 528 | y 84 % | 21 | 6 % | debajo de hombros (torso) | no
30.53–30.60 | tu autiencia Jue | techo 1602 · piso 286 · izq 798 · der 150 | y 84 % | 32 | 12 % | debajo de hombros (torso) | no
30.53–30.60 | maguilim | techo 1672 · piso 228 · izq 645 · der 356 | y 88 % | 20 | 7 % | debajo de hombros (torso) | no
30.87–31.13 | aprender | techo 375 · piso 1473 · izq 399 · der 396 | y 21 % | 72 | 26 % | ARRIBA del pelo | DICHO
31.13–31.33 | a hacer | techo 376 · piso 1479 · izq 426 · der 422 | y 21 % | 64 | 22 % | ARRIBA del pelo | DICHO
31.33–32.07 | videos virales | techo 374 · piso 1482 · izq 331 · der 329 | y 21 % | 64 | 39 % | ARRIBA del pelo | DICHO
31.87–34.20 | claucolomer.content | techo 1322 · piso 556 · izq 354 · der 378 | y 70 % | 42 | 32 % | debajo de hombros (torso) | no
31.87–34.20 | Clau Colomer| Estrategia Digital | techo 1365 · piso 516 · izq 353 · der 250 | y 72 % | 39 | 44 % | debajo de hombros (torso) | no
32.07–32.40 | sigueme | techo 366 · piso 1458 · izq 374 · der 369 | y 22 % | 96 | 31 % | ARRIBA del pelo | DICHO
32.40–32.60 | que te voy | techo 378 · piso 1468 · izq 382 · der 381 | y 22 % | 74 | 29 % | ARRIBA del pelo | DICHO
32.60–33.13 | a ensenar | techo 380 · piso 1482 · izq 388 · der 386 | y 21 % | 58 | 28 % | ARRIBA del pelo | DICHO
33.13–33.67 | exactamente | techo 382 · piso 1485 · izq 339 · der 336 | y 21 % | 52 | 38 % | ARRIBA del pelo | DICHO
33.67–34.20 | como hacerlo | techo 378 · piso 1484 · izq 336 · der 333 | y 21 % | 58 | 38 % | ARRIBA del pelo | DICHO

## Zonas donde aparece texto DICHO (candidato a subtítulo / eventual), por franja de 80 px
y≈400 px desde el techo (21 %; 1520 px al piso): 63 eventos · alto mediano 64 px · palabras/evento mediana 2 (max 5) · dura mediana 0.53 s · zonas ARRIBA del pelo 63
y≈480 px desde el techo (25 %; 1440 px al piso): 3 eventos · alto mediano 63 px · palabras/evento mediana 3 (max 4) · dura mediana 0.33 s · zonas ARRIBA del pelo 3
y≈1520 px desde el techo (79 %; 400 px al piso): 2 eventos · alto mediano 26 px · palabras/evento mediana 1 (max 1) · dura mediana 16.27 s · zonas debajo de hombros (torso) 2
y≈1600 px desde el techo (83 %; 320 px al piso): 2 eventos · alto mediano 28 px · palabras/evento mediana 2 (max 3) · dura mediana 11.47 s · zonas debajo de hombros (torso) 2
y≈1360 px desde el techo (71 %; 560 px al piso): 1 eventos · alto mediano 27 px · palabras/evento mediana 1 (max 1) · dura mediana 10.73 s · zonas debajo de hombros (torso) 1
y≈1440 px desde el techo (75 %; 480 px al piso): 1 eventos · alto mediano 26 px · palabras/evento mediana 1 (max 1) · dura mediana 4.20 s · zonas debajo de hombros (torso) 1

## Inserts / pip / carteles (eventos_video: lee TODOS los cuadros en chico; 5 elementos) — tipo | t0–t1 | dura | caja px (izq, techo, der, piso) | cómo entra | cómo sale
insert | 2.90–9.40 | 6.50 s | 30, 540, 840, 1352 | seco | seco
insert | 9.40–13.57 | 4.17 s | 30, 540, 840, 1352 | seco | seco
insert | 13.57–20.67 | 7.10 s | 30, 540, 840, 1352 | seco | seco
insert | 20.67–24.27 | 3.60 s | 30, 540, 840, 1352 | seco | seco
insert | 24.27–29.73 | 5.46 s | 30, 540, 840, 1352 | seco | el cambio empieza fuera de la ventana
