# v15 — My Video vs. My Script. Want to see how I scripted these viral videos Comment “SCRIPT” and I wil.mp4
11.9 s · 720x1280 · 30.0 fps · idioma en
Coordenadas en LIENZO 1080x1920, PRIMERO respecto del ENCUADRE: techo y=0 · piso y=1920 · laterales x=0 y x=1080 (Leandro 23-10); la zona respecto de la cabeza/cuerpo también vale, de complemento. Mecánico: interpretar, no creer a ciegas.

## Habla (Whisper medium; tramos por pausa ≥0,35 s)
[0.00–2.04] This is my video and this is my script.
[2.26–4.12] This is my video and this is my script.
[4.34–6.10] This is my video and this is my script.
[6.26–8.06] This is my video and this is my script.
[8.18–11.74] If you wanna see how I scripted these viral videos, just comment script and I will go ahead and send the scripts over.

## Cortes de plano (escena ffmpeg) — 0 seguros (≥0.35) · 3 dudosos 0,15-0,35 (zoom seco, flash, movimiento o corte suave)
seguros: 
dudosos: 2.10(0.17) · 4.17(0.20) · 6.17(0.20)

## Por tramo entre cortes: persona (YOLO pose) + zoom (escala ORB acumulada)
persona: techo→pelo / ojos / mentón≈ / hombros = y en px desde el techo · mentón→piso px · lateral→cuerpo px (izq y der) · ancho caja persona % · n = personas · zoom: escala acumulada en el tramo (medida cada 2 cuadros (0.067 s)); salto = ≥4 % en un paso o en 2 pasos seguidos del mismo lado (≤ 0.13 s: zoom SECO; más lento = progresivo) · 25-10: ZOOM medido en el FONDO (persona y textos tapados) contra el 1.er cuadro del plano; salto = ≥6 % en ~0,1 s (SECO ≤ 0,2 s)
[0.00–11.89] techo→pelo 784 · ojos 907 · mentón≈1008 (→piso 912) · hombros 1144 · lateral izq→cuerpo 213 · cuerpo→lateral der 122 · cara x≈554 · ancho 69 % · n=2 · zoom [fondo] neto ×1.08 (+0.7 %/s) · min ×1.00 máx ×1.08 · PROGRESIVO 8.13→11.73 ×1.08 (+2 %/s)

## Textos en pantalla (OCR cada 2 cuadros (0.067 s); 86 eventos) — t0–t1 | texto | px de la caja al techo · piso · lateral izq · lateral der | centro y % del alto | alto renglón (caja OCR) | ancho % | zona vs cabeza | ¿lo dice la voz?
(alto caja OCR ≈ 1,3-1,4 × altura de MAYÚSCULA; texto de pantallas/UI/afiches también aparece acá)
0.00–8.27 | MY SCRIPT | techo 250 · piso 1619 · izq 647 · der 139 | y 14 % | 51 | 27 % | ARRIBA del pelo | DICHO
0.00–8.13 | VS | techo 260 · piso 1628 · izq 501 · der 505 | y 14 % | 32 | 7 % | ARRIBA del pelo | no
0.00–8.20 | MY VIDEO | techo 250 · piso 1616 · izq 147 · der 666 | y 14 % | 54 | 25 % | ARRIBA del pelo | DICHO
0.00–2.13 | LOVE STORY. | techo 568 · piso 1312 · izq 195 · der 712 | y 31 % | 39 | 16 % | ARRIBA del pelo | no
0.00–2.13 | 5.6M | techo 752 · piso 1132 · izq 258 · der 732 | y 40 % | 36 | 8 % | ARRIBA del pelo | no
0.00–0.93 | This is | techo 1139 · piso 742 · izq 169 · der 778 | y 60 % | 39 | 12 % | mentón→hombros (cuello) | DICHO
0.33–0.93 | MYVIDE | techo 1184 · piso 614 · izq 178 · der 256 | y 65 % | 122 | 60 % | debajo de hombros (torso) | no
0.93–1.33 | and | techo 1217 · piso 644 · izq 481 · der 484 | y 65 % | 59 | 11 % | debajo de hombros (torso) | DICHO
1.33–2.13 | MY SCRIPT | techo 1185 · piso 615 · izq 149 · der 146 | y 65 % | 121 | 73 % | debajo de hombros (torso) | DICHO
2.13–3.80 | 3THINGS TO DO | techo 350 · piso 1550 · izq 208 · der 732 | y 19 % | 21 | 13 % | ARRIBA del pelo | no
2.13–2.20 | boys | techo 582 · piso 1328 · izq 320 · der 736 | y 31 % | 10 | 2 % | ARRIBA del pelo | no
2.13–4.20 | 3.9M | techo 753 · piso 1136 · izq 260 · der 736 | y 40 % | 32 | 8 % | ARRIBA del pelo | no
2.13–3.07 | Thisis | techo 1135 · piso 740 · izq 168 · der 776 | y 60 % | 45 | 13 % | mentón→hombros (cuello) | DICHO
2.20–3.80 | WHENYOU TURN18 | techo 366 · piso 1530 · izq 195 · der 717 | y 20 % | 24 | 16 % | ARRIBA del pelo | no
2.20–3.80 | TO GETAHEAD | techo 387 · piso 1514 · izq 216 · der 734 | y 21 % | 20 | 12 % | ARRIBA del pelo | no
2.20–3.53 | DUMB PERSON: | techo 422 · piso 1474 · izq 282 · der 698 | y 23 % | 24 | 9 % | ARRIBA del pelo | no
2.47–2.67 | boy | techo 588 · piso 1322 · izq 320 · der 736 | y 31 % | 10 | 2 % | ARRIBA del pelo | no
2.47–3.07 | MYVIDEO | techo 1184 · piso 613 · izq 172 · der 170 | y 65 % | 123 | 68 % | debajo de hombros (torso) | no
2.73–3.20 | rned 18 today,boys. | techo 584 · piso 1318 · izq 243 · der 730 | y 31 % | 18 | 10 % | ARRIBA del pelo | no
3.07–3.40 | and | techo 1216 · piso 644 · izq 480 · der 483 | y 65 % | 60 | 11 % | debajo de hombros (torso) | DICHO
3.40–4.20 | MY SCRIPT | techo 1186 · piso 616 · izq 151 · der 148 | y 65 % | 117 | 72 % | debajo de hombros (torso) | DICHO
3.53–3.60 | OUMB PERSON: | techo 426 · piso 1479 · izq 288 · der 699 | y 23 % | 15 | 9 % | ARRIBA del pelo | no
3.60–3.80 | UMB PERSON: | techo 426 · piso 1479 · izq 294 · der 700 | y 23 % | 15 | 8 % | ARRIBA del pelo | no
3.80–4.20 | SMARTPERSONI | techo 400 · piso 1498 · izq 194 · der 780 | y 21 % | 21 | 10 % | ARRIBA del pelo | no
4.20–6.20 | 2019: | techo 364 · piso 1534 · izq 258 · der 776 | y 20 % | 21 | 4 % | ARRIBA del pelo | no
4.20–4.27 | rnet. m | techo 394 · piso 1515 · izq 219 · der 830 | y 21 % | 10 | 3 % | ARRIBA del pelo | no
4.20–6.20 | CENTRAL | techo 574 · piso 1305 · izq 242 · der 747 | y 31 % | 40 | 8 % | ARRIBA del pelo | no
4.20–6.20 | MARRIED | techo 609 · piso 1268 · izq 183 · der 705 | y 33 % | 44 | 18 % | ARRIBA del pelo | no
4.20–6.20 | 1.1M | techo 753 · piso 1130 · izq 268 · der 732 | y 40 % | 38 | 7 % | ARRIBA del pelo | no
4.20–5.00 | Thisis | techo 1137 · piso 742 · izq 166 · der 777 | y 60 % | 40 | 13 % | mentón→hombros (cuello) | DICHO
4.33–6.20 | at age 14 | techo 381 · piso 1524 · izq 302 · der 730 | y 20 % | 15 | 4 % | ARRIBA del pelo | no
4.47–5.00 | Itho | techo 406 · piso 1503 · izq 200 · der 858 | y 21 % | 10 | 2 % | ARRIBA del pelo | no
4.53–4.60 | MYVIDEO | techo 1185 · piso 614 · izq 168 · der 174 | y 65 % | 122 | 68 % | debajo de hombros (torso) | no
4.60–5.07 | MYVIDE | techo 1186 · piso 615 · izq 166 · der 257 | y 65 % | 118 | 61 % | debajo de hombros (torso) | no
5.00–6.20 | I met my | techo 381 · piso 1524 · izq 207 · der 825 | y 20 % | 15 | 4 % | ARRIBA del pelo | parcial
5.00–6.20 | In the math hall | techo 388 · piso 1514 · izq 228 · der 770 | y 21 % | 18 | 8 % | ARRIBA del pelo | no
5.00–6.20 | (l thou | techo 405 · piso 1500 · izq 196 · der 852 | y 21 % | 15 | 3 % | ARRIBA del pelo | no
5.00–5.07 | This isT | techo 1137 · piso 742 · izq 166 · der 762 | y 60 % | 40 | 14 % | mentón→hombros (cuello) | parcial
5.07–5.40 | and | techo 1216 · piso 644 · izq 480 · der 483 | y 65 % | 60 | 11 % | debajo de hombros (torso) | DICHO
5.20–5.27 | ht he was: | techo 406 · piso 1503 · izq 234 · der 794 | y 21 % | 10 | 5 % | ARRIBA del pelo | no
5.40–6.20 | MY SCRIPT | techo 1188 · piso 615 · izq 152 · der 148 | y 65 % | 117 | 72 % | debajo de hombros (torso) | DICHO
6.20–8.33 | RICH COUPLE VS | techo 363 · piso 1536 · izq 214 · der 729 | y 19 % | 21 | 13 % | ARRIBA del pelo | no
6.20–8.33 | POOR COUPLE | techo 382 · piso 1519 · izq 218 · der 735 | y 20 % | 20 | 12 % | ARRIBA del pelo | no
6.20–8.33 | 2.3M | techo 750 · piso 1134 · izq 263 · der 728 | y 40 % | 36 | 8 % | ARRIBA del pelo | no
6.53–7.07 | This is | techo 1135 · piso 738 · izq 160 · der 772 | y 60 % | 47 | 14 % | mentón→hombros (cuello) | DICHO
6.53–7.07 | MYVIDE | techo 1184 · piso 614 · izq 175 · der 255 | y 65 % | 123 | 60 % | debajo de hombros (torso) | no
7.07–7.40 | and | techo 1216 · piso 644 · izq 480 · der 483 | y 65 % | 60 | 11 % | debajo de hombros (torso) | DICHO
7.40–8.13 | MY SCRIPT | techo 1186 · piso 612 · izq 150 · der 144 | y 65 % | 122 | 73 % | debajo de hombros (torso) | DICHO
8.13–8.40 | if you want | techo 1217 · piso 640 · izq 384 · der 381 | y 65 % | 63 | 29 % | debajo de hombros (torso) | DICHO
8.33–8.40 | ICHCOUP | techo 357 · piso 1534 · izq 219 · der 778 | y 19 % | 28 | 8 % | ARRIBA del pelo | no
8.33–8.40 | POORCOl | techo 381 · piso 1520 · izq 222 · der 774 | y 20 % | 20 | 8 % | ARRIBA del pelo | no
8.40–8.73 | to see how | techo 1221 · piso 650 · izq 392 · der 392 | y 65 % | 50 | 28 % | debajo de hombros (torso) | DICHO
8.73–8.80 | Tca1D | techo 687 · piso 1224 · izq 404 · der 612 | y 36 % | 9 | 6 % | pelo/frente | no
8.73–9.13 | I scripted these | techo 1221 · piso 646 · izq 330 · der 330 | y 65 % | 52 | 39 % | debajo de hombros (torso) | DICHO
8.87–8.93 | HERE | techo 342 · piso 1568 · izq 417 · der 633 | y 18 % | 10 | 3 % | ARRIBA del pelo | no
9.13–9.20 | HERE | techo 267 · piso 1640 · izq 412 · der 632 | y 14 % | 14 | 3 % | ARRIBA del pelo | no
9.13–9.67 | viral videos | techo 1216 · piso 646 · izq 388 · der 382 | y 65 % | 57 | 29 % | debajo de hombros (torso) | DICHO
9.20–9.47 | -EXAMPLE | techo 242 · piso 1664 · izq 667 · der 365 | y 13 % | 15 | 4 % | ARRIBA del pelo | no
9.40–9.47 | ersFus | techo 586 · piso 1323 · izq 513 · der 531 | y 31 % | 10 | 3 % | ARRIBA del pelo | no
9.67–11.80 | just comment | techo 1140 · piso 738 · izq 386 · der 388 | y 60 % | 42 | 28 % | debajo de hombros (torso) | DICHO
9.80–9.87 | B-ROLLWhoniy Bishe a tuoch | techo 255 · piso 1647 · izq 406 · der 516 | y 14 % | 18 | 15 % | ARRIBA del pelo | no
9.80–9.87 | ceoer:1 can7eaking wat 0 se what we doogeher | techo 292 · piso 1612 · izq 386 · der 465 | y 16 % | 15 | 21 % | ARRIBA del pelo | no
9.87–11.80 | personalbrandlaunch | techo 1230 · piso 658 · izq 288 · der 572 | y 65 % | 32 | 20 % | debajo de hombros (torso) | no
9.93–10.00 | ERE HEREHERE | techo 243 · piso 1662 · izq 624 · der 376 | y 13 % | 15 | 7 % | ARRIBA del pelo | no
10.00–10.07 | n #t: Cool1guess | techo 562 · piso 1344 · izq 400 · der 603 | y 30 % | 14 | 7 % | ARRIBA del pelo | no
10.00–10.07 | PersonB2:H | techo 612 · piso 1298 · izq 378 · der 642 | y 32 % | 10 | 6 % | ARRIBA del pelo | no
10.00–10.40 | SCR | techo 1262 · piso 627 · izq 286 · der 730 | y 67 % | 32 | 6 % | debajo de hombros (torso) | DICHO
10.07–10.13 | F1: On hey brtx | techo 542 · piso 1368 · izq 402 · der 603 | y 28 % | 10 | 7 % | ARRIBA del pelo | no
10.27–10.33 | whne | techo 412 · piso 1497 · izq 458 · der 594 | y 22 % | 10 | 3 % | ARRIBA del pelo | no
10.33–10.40 | My Videe: ISERE | techo 216 · piso 1689 · izq 348 · der 660 | y 12 % | 15 | 7 % | ARRIBA del pelo | no
10.33–10.40 | 018100 | techo 326 · piso 1586 · izq 468 · der 578 | y 17 % | 9 | 3 % | ARRIBA del pelo | no
10.33–10.40 | 18.1 | techo 348 · piso 1562 · izq 482 · der 578 | y 18 % | 10 | 2 % | ARRIBA del pelo | no
10.33–10.40 | oolI gues | techo 434 · piso 1476 · izq 430 · der 608 | y 23 % | 10 | 4 % | ARRIBA del pelo | no
10.33–10.93 | and I will goahead | techo 1344 · piso 532 · izq 342 · der 344 | y 71 % | 44 | 37 % | debajo de hombros (torso) | DICHO
10.40–10.47 | auanoh | techo 622 · piso 1288 · izq 519 · der 520 | y 33 % | 9 | 4 % | ARRIBA del pelo | no
10.40–10.73 | SCRIP | techo 1263 · piso 627 · izq 286 · der 708 | y 67 % | 30 | 8 % | debajo de hombros (torso) | DICHO
10.47–10.53 | 1am 18, 1 got a cnedit card | techo 315 · piso 1590 · izq 459 · der 507 | y 17 % | 15 | 11 % | ARRIBA del pelo | no
10.73–11.80 | SCRIPT | techo 1264 · piso 628 · izq 288 · der 694 | y 67 % | 28 | 9 % | debajo de hombros (torso) | DICHO
10.93–11.80 | and send the scripts over! | techo 1342 · piso 532 · izq 268 · der 272 | y 71 % | 45 | 50 % | debajo de hombros (torso) | DICHO
11.13–11.20 | workat lunch | techo 268 · piso 1636 · izq 504 · der 518 | y 14 % | 15 | 5 % | ARRIBA del pelo | no
11.13–11.20 | at a food | techo 438 · piso 1472 · izq 584 · der 462 | y 23 % | 10 | 3 % | ARRIBA del pelo | no
11.13–11.20 | e, but how | techo 614 · piso 1292 · izq 594 · der 441 | y 32 % | 15 | 4 % | ARRIBA del pelo | no
11.33–11.40 | am hoe to do ha? | techo 630 · piso 1272 · izq 490 · der 507 | y 33 % | 18 | 8 % | ARRIBA del pelo | no
11.40–11.47 | use, but how? | techo 502 · piso 1404 · izq 585 · der 436 | y 27 % | 14 | 5 % | ARRIBA del pelo | no
11.40–11.47 | to doDhs？ | techo 550 · piso 1354 · izq 519 · der 512 | y 29 % | 15 | 5 % | ARRIBA del pelo | no
11.60–11.67 | MySeript | techo 766 · piso 1137 · izq 348 · der 688 | y 40 % | 16 | 4 % | pelo/frente | no

## Zonas donde aparece texto DICHO (candidato a subtítulo / eventual), por franja de 80 px
y≈1280 px desde el techo (67 %; 640 px al piso): 15 eventos · alto mediano 60 px · palabras/evento mediana 2 (max 3) · dura mediana 0.40 s · zonas debajo de hombros (torso) 15
y≈1120 px desde el techo (58 %; 800 px al piso): 4 eventos · alto mediano 43 px · palabras/evento mediana 2 (max 2) · dura mediana 0.87 s · zonas mentón→hombros (cuello) 4
y≈240 px desde el techo (12 %; 1680 px al piso): 2 eventos · alto mediano 52 px · palabras/evento mediana 2 (max 2) · dura mediana 8.23 s · zonas ARRIBA del pelo 2
y≈1360 px desde el techo (71 %; 560 px al piso): 2 eventos · alto mediano 44 px · palabras/evento mediana 4 (max 5) · dura mediana 0.73 s · zonas debajo de hombros (torso) 2
y≈1200 px desde el techo (62 %; 720 px al piso): 1 eventos · alto mediano 42 px · palabras/evento mediana 2 (max 2) · dura mediana 2.13 s · zonas debajo de hombros (torso) 1

## Inserts / pip / carteles (eventos_video: lee TODOS los cuadros en chico; 10 elementos) — tipo | t0–t1 | dura | caja px (izq, techo, der, piso) | cómo entra | cómo sale
overlay | 0.07–1.33 | 1.26 s | 600, 300, 960, 780 | sin cambio medible | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | 0.97–2.03 | 1.06 s | 600, 300, 960, 780 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | seco
insert | 2.10–4.17 | 2.07 s | 240, 780, 900, 1680 | seco | seco
insert | 4.17–6.17 | 2.00 s | 240, 780, 900, 1680 | seco | seco
overlay | 4.23–5.47 | 1.24 s | 600, 300, 1020, 841 | seco | seco
overlay | 5.13–6.10 | 0.97 s | 600, 300, 1020, 841 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | seco
insert | 6.17–8.10 | 1.93 s | 240, 780, 900, 1680 | seco | seco
overlay | 6.23–7.47 | 1.24 s | 600, 300, 960, 780 | seco | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | 7.13–8.03 | 0.90 s | 600, 300, 960, 780 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | 9.33–11.70 | 2.37 s | 180, 1140, 900, 1380 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | fin del video
