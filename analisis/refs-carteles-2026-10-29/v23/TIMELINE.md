# v23 — Claude puede editar tus vídeos para redes sociales por ti. Te regalo todas las skills y un tutor.mp4
64.2 s · 720x1280 · 30.0 fps · idioma es
Coordenadas en LIENZO 1080x1920, PRIMERO respecto del ENCUADRE: techo y=0 · piso y=1920 · laterales x=0 y x=1080 (Leandro 23-10); la zona respecto de la cabeza/cuerpo también vale, de complemento. Mecánico: interpretar, no creer a ciegas.

## Habla (Whisper medium; tramos por pausa ≥0,35 s)
[0.00–3.46] Todo el mundo dice que edita con Cloud, pero nadie te explica cómo se hace.
[3.72–5.28] Así que vamos a ver el paso a paso.
[5.40–8.56] Te voy a compartir los prompts, las skins que necesitas y todos los recursos.
[8.88–11.54] Vamos a necesitar Cloud Cowork, que es la opción que tiene que estar en tu escritorio.
[11.60–12.74] No utilices el navegador.
[12.88–14.86] Ahora vas a crear una carpeta en tu ordenador.
[14.98–18.14] Le pones cualquier nombre y aquí dentro vamos a hacer tres carpetas más.
[18.26–23.54] Una donde vas a montar el material que te has grabado, otro donde vas a poner las referencias y el último para los resultados.
[23.82–27.12] Abrimos un chat con Cloud Cowork y le vamos a dar acceso a esta carpeta.
[27.12–30.56] Ahora Cloud necesita unas cuantas skills, que son estas que estás viendo en pantalla.
[30.74–32.24] Al final del vídeo te voy a regalar todas.
[32.44–37.66] Y sirve para poner subtítulos, hacer animaciones, poner audios y para ver y analizar vídeos de Instagram y TikTok.
[37.78–42.12] Y también te voy a dar un prompt para que lo instale la propia app y no tengas que buscar absolutamente nada.
[42.24–44.32] Ahora solo vamos a definir el estilo que queramos.
[44.40–48.66] Puedes coger el estilo de otros vídeos o si tú ya tienes tu esencia como yo, puedes cargar los tuyos.
[48.74–51.50] Lo mejor es que le des cinco vídeos ya editados, ni más ni menos.
[51.58–56.86] Cuando esto ya lo tienes hecho, subes los vídeos que tengas brutos y vas a poner este último prompt y los skills que ya tenías.
[56.86–60.42] Si comentas la palabra editar, te dejo todo esto listo, en un archivo listo para empezar.
[60.58–61.56] Todo este vídeo que has visto,
[61.94–63.54] está editado con esta herramienta.
[63.60–63.94] De nada.

## Cortes de plano (escena ffmpeg) — 9 seguros (≥0.35) · 14 dudosos 0,15-0,35 (zoom seco, flash, movimiento o corte suave)
(c<n> = n.º de cuadro del video a 30 fps, desde c0; el corte cae en el 1.er cuadro del plano nuevo)
seguros: 3.47 c104 · 5.10 c153 · 11.70 c351 · 12.83 c385 · 32.33 c970 · 42.20 c1266 · 57.03 c1711 · 60.47 c1814 · 63.17 c1895
dudosos: 0.03 c1(0.15) · 1.93 c58(0.27) · 5.17 c155(0.15) · 5.20 c156(0.24) · 5.23 c157(0.19) · 8.73 c262(0.17) · 18.23 c547(0.20) · 20.30 c609(0.21) · 23.67 c710(0.30) · 35.70 c1071(0.19) · 37.70 c1131(0.19) · 48.70 c1461(0.16) · 51.57 c1547(0.17) · 56.97 c1709(0.19)
duración de plano: mediana 3.45 s · min 1.06 · max 19.50 · 10 planos

## Por tramo entre cortes: persona (YOLO pose) + zoom (escala ORB acumulada)
persona: techo→pelo / ojos / mentón≈ / hombros = y en px desde el techo · mentón→piso px · lateral→cuerpo px (izq y der) · ancho caja persona % · n = personas · zoom: escala acumulada en el tramo (medida cada 1 cuadros (0.033 s)); salto = ≥4 % en un paso o en 2 pasos seguidos del mismo lado (≤ 0.07 s: zoom SECO; más lento = progresivo) · 25-10: ZOOM medido en el FONDO (persona y textos tapados) contra el 1.er cuadro del plano; salto = ≥6 % en ~0,1 s (SECO ≤ 0,2 s)
[0.00–3.47] techo→pelo 153 · ojos 377 · mentón≈557 (→piso 1363) · hombros 728 · lateral izq→cuerpo 300 · cuerpo→lateral der 13 · cara x≈630 · ancho 70 % · n=3 · zoom [fondo] neto ×1.11 (+3.1 %/s) · min ×0.92 máx ×1.11 · SALTOS 1.83→1.93 ×1.20 SECO · PROGRESIVO 0.30→1.90 ×0.92 (-5 %/s)
[3.47–5.10] techo→pelo 183 · ojos 363 · mentón≈517 (→piso 1403) · hombros 682 · lateral izq→cuerpo 9 · cuerpo→lateral der 10 · cara x≈636 · ancho 98 % · n=2 · zoom [fondo] neto ×1.00 (quieto)
[5.10–11.70] techo→pelo 332 · ojos 504 · mentón≈649 (→piso 1271) · hombros 832 · lateral izq→cuerpo 325 · cuerpo→lateral der 154 · cara x≈643 · ancho 55 % · n=1 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×1.00 (quieto) · min ×0.84 máx ×1.01 · PROGRESIVO 6.50→6.80 ×1.07 (+25 %/s) 6.80→7.77 ×0.92 (-8 %/s) 10.33→10.83 ×0.94 (-12 %/s) 10.83→11.17 ×1.07 (+22 %/s)
[11.70–12.83] techo→pelo 128 · ojos 401 · mentón≈605 (→piso 1315) · hombros 752 · lateral izq→cuerpo 216 · cuerpo→lateral der 92 · cara x≈621 · ancho 72 % · n=1 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×1.29 (+25.7 %/s) · min ×1.00 máx ×1.38 · SALTOS 11.87→12.07 ×1.23 SECO · PROGRESIVO 11.77→12.30 ×1.12 (+22 %/s) · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) 11.77 ×1.07
[12.83–32.33] techo→pelo 529 · ojos 730 · mentón≈891 (→piso 1029) · hombros 1020 · lateral izq→cuerpo 284 · cuerpo→lateral der 142 · cara x≈606 · ancho 61 % · n=1 · zoom [fondo] neto ×1.10 (+0.5 %/s) · min ×1.00 máx ×1.12 · SALTOS 20.20→20.33 ×1.07 SECO
[32.33–42.20] techo→pelo 496 · ojos 718 · mentón≈882 (→piso 1038) · hombros 1002 · lateral izq→cuerpo 6 · cuerpo→lateral der 132 · cara x≈620 · ancho 87 % · n=3 · zoom [fondo] neto ×1.00 (quieto) · min ×0.96 máx ×1.03
[42.20–57.03] techo→pelo 514 · ojos 702 · mentón≈849 (→piso 1071) · hombros 1004 · lateral izq→cuerpo 252 · cuerpo→lateral der 152 · cara x≈601 · ancho 60 % · n=5 · zoom [cabeza, respaldo: fondo con 0 puntos] neto ×0.97 (-0.2 %/s) · min ×0.91 máx ×1.08 · PROGRESIVO 43.33→43.93 ×1.07 (+11 %/s) 45.03→45.60 ×0.93 (-12 %/s) 46.40→47.17 ×1.09 (+11 %/s) 47.53→48.67 ×0.93 (-6 %/s) 53.40→54.17 ×0.91 (-11 %/s)
[57.03–60.47] techo→pelo 204 · ojos 392 · mentón≈548 (→piso 1372) · hombros 711 · lateral izq→cuerpo 218 · cuerpo→lateral der 192 · cara x≈598 · ancho 64 % · n=1 · zoom [fondo] neto ×0.99 (quieto)
[60.47–63.17] techo→pelo 121 · ojos 378 · mentón≈565 (→piso 1355) · hombros 810 · lateral izq→cuerpo 163 · cuerpo→lateral der 82 · cara x≈581 · ancho 77 % · n=1 · zoom [cabeza, respaldo: fondo con 39 puntos] neto ×1.12 (+4.6 %/s) · min ×0.98 máx ×1.30 · PROGRESIVO 60.53→61.20 ×1.18 (+26 %/s) 61.37→61.77 ×1.07 (+17 %/s) 62.20→62.70 ×0.91 (-18 %/s) · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) 60.67 ×1.07 60.77 ×1.06
[63.17–64.22] techo→pelo 213 · ojos 414 · mentón≈568 (→piso 1352) · hombros 704 · lateral izq→cuerpo 244 · cuerpo→lateral der 70 · cara x≈622 · ancho 71 % · n=1 · zoom [fondo] neto ×1.00 (quieto)

## Textos en pantalla (OCR cada 1 cuadros (0.033 s); 646 eventos) — t0–t1 | texto | px de la caja al techo · piso · lateral izq · lateral der | centro y % del alto | alto renglón (caja OCR) | ancho % | zona vs cabeza | ¿lo dice la voz?
(alto caja OCR ≈ 1,3-1,4 × altura de MAYÚSCULA; texto de pantallas/UI/afiches también aparece acá)
(29-10: cada renglón arranca con c<1.er cuadro leído>–c<último cuadro leído>; el OCR lee un texto cuando ya es LEGIBLE: un fundido o una escala pueden empezar 1-4 cuadros antes → `aperturas.json` / sección Aperturas)
c8–c12 0.27–0.43 | TODO | techo 926 · piso 899 · izq 220 · der 693 | y 51 % | 94 | 15 % | debajo de hombros (torso) | DICHO
c10–c63 0.33–2.13 | 1Mes de Reels con | techo 1378 · piso 495 · izq 672 · der 248 | y 73 % | 46 | 15 % | debajo de hombros (torso) | no
c10–c63 0.33–2.13 | 5 Skills deClaude | techo 1399 · piso 473 · izq 676 · der 247 | y 74 % | 48 | 15 % | debajo de hombros (torso) | no
c13–c22 0.43–0.77 | TODO EL MUNDO | techo 927 · piso 902 · izq 233 · der 366 | y 51 % | 91 | 45 % | debajo de hombros (torso) | DICHO
c13–c63 0.43–2.13 | ES CONSEGUIRTE | techo 1472 · piso 423 · izq 474 · der 470 | y 77 % | 26 | 13 % | debajo de hombros (torso) | parcial
c17–c63 0.57–2.13 | 米 | techo 1471 · piso 364 · izq 297 · der 710 | y 79 % | 86 | 7 % | debajo de hombros (torso) | —
c22–c22 0.73–0.77 | DDIGE | techo 944 · piso 876 · izq 669 · der 220 | y 52 % | 100 | 18 % | debajo de hombros (torso) | no
c23–c63 0.77–2.13 | TODO EL MUNDO DICE | techo 919 · piso 907 · izq 225 · der 220 | y 50 % | 94 | 59 % | debajo de hombros (torso) | DICHO
c35–c35 1.17–1.20 | TA | techo 1065 · piso 730 · izq 712 · der 184 | y 59 % | 124 | 17 % | debajo de hombros (torso) | no
c35–c35 1.17–1.20 | ED | techo 1056 · piso 708 · izq 506 · der 360 | y 59 % | 156 | 20 % | debajo de hombros (torso) | no
c36–c64 1.20–2.17 | QUE EDITA | techo 1009 · piso 691 · izq 130 · der 139 | y 58 % | 220 | 75 % | debajo de hombros (torso) | DICHO
c45–c45 1.50–1.53 | AUDE | techo 1251 · piso 591 · izq 512 · der 321 | y 67 % | 78 | 23 % | debajo de hombros (torso) | no
c46–c64 1.53–2.17 | CON CLAUDE | techo 1228 · piso 568 · izq 233 · der 251 | y 67 % | 123 | 55 % | debajo de hombros (torso) | parcial
c52–c62 1.73–2.10 | This | techo 1598 · piso 310 · izq 327 · der 730 | y 84 % | 12 | 2 % | debajo de hombros (torso) | no
c64–c64 2.13–2.17 | TODO EL MACRDO DICE | techo 924 · piso 909 · izq 231 · der 226 | y 50 % | 87 | 58 % | debajo de hombros (torso) | no
c64–c65 2.13–2.20 | 1Mes de Reels con | techo 1378 · piso 495 · izq 213 · der 708 | y 73 % | 46 | 15 % | debajo de hombros (torso) | no
c64–c65 2.13–2.20 | 5SkilsdeClaude | techo 1398 · piso 474 · izq 216 · der 706 | y 74 % | 48 | 15 % | debajo de hombros (torso) | no
c64–c64 2.13–2.17 | SCONSEGUII | techo 1472 · piso 423 · izq 309 · der 675 | y 77 % | 26 | 9 % | debajo de hombros (torso) | no
c64–c64 2.13–2.17 | 米 | techo 1470 · piso 352 · izq 168 · der 836 | y 79 % | 98 | 7 % | debajo de hombros (torso) | —
c66–c66 2.20–2.23 | de Reelscon | techo 1386 · piso 495 · izq 42 · der 936 | y 73 % | 39 | 9 % | debajo de hombros (torso) | no
c66–c66 2.20–2.23 | deClaude | techo 1406 · piso 476 · izq 44 · der 936 | y 74 % | 39 | 9 % | debajo de hombros (torso) | no
c80–c80 2.67–2.70 | AYI | techo 1172 · piso 726 · izq 12 · der 1030 | y 62 % | 22 | 3 % | debajo de hombros (torso) | no
c85–c85 2.83–2.87 | CCOMO | techo 826 · piso 562 · izq 0 · der 9 | y 57 % | 531 | 99 % | debajo de hombros (torso) | no
c86–c103 2.87–3.47 | ECOMO | techo 979 · piso 685 · izq 230 · der 248 | y 58 % | 256 | 56 % | debajo de hombros (torso) | no
c92–c94 3.07–3.17 | HACE? | techo 1234 · piso 517 · izq 422 · der 274 | y 69 % | 170 | 36 % | debajo de hombros (torso) | DICHO
c95–c103 3.17–3.47 | SE HACE? | techo 1227 · piso 543 · izq 263 · der 265 | y 68 % | 150 | 51 % | debajo de hombros (torso) | DICHO
c105–c105 3.50–3.53 | M | techo 54 · piso 1746 · izq 716 · der 276 | y 6 % | 120 | 8 % | ARRIBA del pelo | —
c116–c156 3.87–5.23 | 2 | techo 1179 · piso 640 · izq 325 · der 676 | y 64 % | 100 | 7 % | debajo de hombros (torso) | —
c116–c120 3.87–4.03 | M | techo 1456 · piso 198 · izq 28 · der 799 | y 83 % | 266 | 23 % | debajo de hombros (torso) | —
c123–c156 4.10–5.23 | 3 | techo 1158 · piso 665 · izq 602 · der 400 | y 63 % | 97 | 7 % | debajo de hombros (torso) | —
c124–c124 4.13–4.17 | DASDEEPUEIES | techo 1294 · piso 610 · izq 576 · der 430 | y 68 % | 15 | 7 % | debajo de hombros (torso) | no
c125–c152 4.17–5.10 | COSAS QUE PUEDES | techo 1286 · piso 601 · izq 573 · der 358 | y 68 % | 33 | 14 % | debajo de hombros (torso) | parcial
c125–c152 4.17–5.10 | HACER EN CAPCUT | techo 1309 · piso 577 · izq 555 · der 342 | y 69 % | 34 | 17 % | debajo de hombros (torso) | parcial
c136–c138 4.53–4.63 | EL | techo 821 · piso 991 · izq 393 · der 596 | y 46 % | 108 | 8 % | debajo de hombros (torso) | DICHO
c139–c157 4.63–5.27 | EL PASO | techo 821 · piso 991 · izq 397 · der 385 | y 46 % | 108 | 28 % | debajo de hombros (torso) | DICHO
c142–c155 4.73–5.20 | PASO | techo 934 · piso 772 · izq 383 · der 268 | y 54 % | 213 | 40 % | debajo de hombros (torso) | DICHO
c153–c154 5.10–5.17 | COSASUIRE PUUIES | techo 1290 · piso 604 · izq 579 · der 363 | y 68 % | 26 | 13 % | debajo de hombros (torso) | no
c155–c155 5.17–5.20 | COSAS MUEPUEIES | techo 1290 · piso 604 · izq 579 · der 364 | y 68 % | 26 | 13 % | sin persona | no
c157–c157 5.23–5.27 | 23 | techo 1138 · piso 622 · izq 304 · der 380 | y 63 % | 159 | 37 % | sin persona | no
c163–c164 5.43–5.50 | TE | techo 174 · piso 1625 · izq 157 · der 811 | y 12 % | 121 | 10 % | sin persona | DICHO
c165–c182 5.50–6.10 | TE VOY A COMPARTIR | techo 181 · piso 1642 · izq 164 · der 163 | y 12 % | 98 | 70 % | ARRIBA del pelo | DICHO | entra armándose (letra por letra / por partes) en 0.20 s (entero desde 5.70) · lecturas a medio armar: TE VOY · TE VOY A
c183–c258 6.10–8.63 | 01 | techo 200 · piso 1696 · izq 150 · der 904 | y 11 % | 24 | 2 % | ARRIBA del pelo | no
c186–c186 6.20–6.23 | DDNMDTC | techo 342 · piso 1533 · izq 147 · der 729 | y 19 % | 45 | 19 % | pelo/frente | no
c187–c260 6.23–8.70 | PROMPTS | techo 329 · piso 1537 · izq 156 · der 734 | y 19 % | 54 | 18 % | pelo/frente | DICHO
c201–c259 6.70–8.67 | 02 | techo 199 · piso 1696 · izq 440 · der 614 | y 11 % | 26 | 2 % | ARRIBA del pelo | no
c205–c259 6.83–8.67 | SKILLS | techo 326 · piso 1537 · izq 466 · der 468 | y 18 % | 57 | 13 % | pelo/frente | no
c217–c259 7.23–8.67 | 03 | techo 200 · piso 1696 · izq 728 · der 322 | y 11 % | 24 | 3 % | ARRIBA del pelo | no
c219–c219 7.30–7.33 | CPIIDCnG | techo 345 · piso 1536 · izq 744 · der 144 | y 19 % | 39 | 18 % | pelo/frente | no
c220–c220 7.33–7.37 | RECIIRSOS | techo 332 · piso 1530 · izq 718 · der 140 | y 19 % | 58 | 21 % | pelo/frente | no
c221–c260 7.37–8.70 | RECURSOS | techo 329 · piso 1537 · izq 723 · der 150 | y 19 % | 54 | 19 % | pelo/frente | DICHO
c259–c259 8.63–8.67 | LD | techo 202 · piso 1700 · izq 153 · der 906 | y 11 % | 18 | 2 % | ARRIBA del pelo | no
c273–c350 9.10–11.70 | CLAUDE | techo 158 · piso 1701 · izq 243 · der 664 | y 10 % | 62 | 16 % | ARRIBA del pelo | no
c274–c275 9.13–9.20 | PASO | techo 753 · piso 1070 · izq 90 · der 801 | y 42 % | 97 | 17 % | mentón→hombros (cuello) | no
c276–c350 9.20–11.70 | PASO1 | techo 692 · piso 1138 · izq 102 · der 777 | y 38 % | 90 | 19 % | mentón→hombros (cuello) | no
c277–c350 9.23–11.70 | COWORK | techo 217 · piso 1642 · izq 243 · der 651 | y 13 % | 62 | 17 % | ARRIBA del pelo | DICHO
c280–c302 9.33–10.10 | 米 | techo 188 · piso 1658 · izq 136 · der 872 | y 12 % | 75 | 7 % | ARRIBA del pelo | —
c323–c350 10.77–11.70 | 'DECOWORK | techo 422 · piso 1430 · izq 747 · der 42 | y 24 % | 69 | 27 % | pelo/frente | no
c325–c325 10.83–10.87 | IDE | techo 424 · piso 1428 · izq 740 · der 256 | y 24 % | 68 | 8 % | pelo/frente | no
c328–c337 10.93–11.27 | UDE COWORK | techo 420 · piso 1426 · izq 708 · der 44 | y 24 % | 74 | 30 % | pelo/frente | parcial
c330–c330 11.00–11.03 | ?SCY | techo 506 · piso 1354 · izq 734 · der 244 | y 28 % | 60 | 9 % | al lado de la cara | no
c331–c331 11.03–11.07 | 2scrit | techo 490 · piso 1352 · izq 730 · der 192 | y 28 % | 78 | 15 % | al lado de la cara | no
c332–c346 11.07–11.57 | escritorio | techo 486 · piso 1354 · izq 724 · der 100 | y 27 % | 80 | 24 % | pelo/frente | DICHO | entra armándose (letra por letra / por partes) en 0.10 s (entero desde 11.17) · lecturas a medio armar: escritoi · escritori · escritoric
c338–c346 11.27–11.57 | AUDECOWORK | techo 420 · piso 1431 · izq 696 · der 40 | y 24 % | 69 | 32 % | pelo/frente | no
c347–c350 11.57–11.70 | scritorio | techo 489 · piso 1359 · izq 759 · der 102 | y 27 % | 72 | 20 % | al lado de la cara | no
c366–c366 12.20–12.23 | 际 | techo 1086 · piso 640 · izq 14 · der 792 | y 62 % | 194 | 25 % | debajo de hombros (torso) | —
c393–c709 13.10–23.67 | MIE 29 0CT | techo 6 · piso 1888 · izq 998 · der 3 | y 1 % | 26 | 7 % | ARRIBA del pelo | no
c393–c483 13.10–16.13 | ESCRITORIO | techo 126 · piso 1766 · izq 330 · der 644 | y 7 % | 28 | 10 % | ARRIBA del pelo | no
c393–c393 13.10–13.13 | B1038 | techo 212 · piso 1689 · izq 159 · der 850 | y 12 % | 20 | 7 % | ARRIBA del pelo | no
c394–c531 13.13–17.73 | FINDER ARCHIVO EDICION VISUALIZACION IRVENTANAAYUDA | techo 34 · piso 1860 · izq 21 · der 596 | y 2 % | 26 | 43 % | ARRIBA del pelo | no
c394–c394 13.13–13.17 | IE 290CT | techo 33 · piso 1857 · izq 974 · der 26 | y 2 % | 30 | 8 % | ARRIBA del pelo | no
c394–c709 13.13–23.67 | FAVORITOS | techo 146 · piso 1750 · izq 58 · der 949 | y 8 % | 24 | 7 % | ARRIBA del pelo | no
c394–c709 13.13–23.67 | RECIENTES | techo 182 · piso 1709 · izq 73 · der 907 | y 10 % | 28 | 9 % | ARRIBA del pelo | no
c394–c709 13.13–23.67 | ESCRITORIO | techo 226 · piso 1664 · izq 90 · der 897 | y 13 % | 30 | 9 % | ARRIBA del pelo | no
c394–c709 13.13–23.67 | DOCUMENTOS | techo 272 · piso 1618 · izq 73 · der 889 | y 15 % | 30 | 11 % | ARRIBA del pelo | no
c394–c709 13.13–23.67 | DESCARGAS | techo 320 · piso 1576 · izq 69 · der 898 | y 17 % | 24 | 10 % | ARRIBA del pelo | no
c394–c709 13.13–23.67 | VIDEOS | techo 363 · piso 1530 · izq 69 · der 928 | y 20 % | 27 | 8 % | ARRIBA del pelo | no
c394–c709 13.13–23.67 | TUMADRE. | techo 596 · piso 1294 · izq 66 · der 896 | y 32 % | 30 | 11 % | pelo/frente | no
c395–c531 13.17–17.73 | 10 | techo 38 · piso 1863 · izq 1058 · der 2 | y 2 % | 20 | 2 % | ARRIBA del pelo | no
c396–c403 13.20–13.47 | CESCRITORIO | techo 249 · piso 1647 · izq 120 · der 858 | y 14 % | 24 | 10 % | ARRIBA del pelo | no
c398–c398 13.27–13.30 | PASO | techo 828 · piso 1020 · izq 78 · der 885 | y 45 % | 72 | 11 % | al lado de la cara | no
c399–c409 13.30–13.67 | NUFVACARPETA | techo 369 · piso 1527 · izq 644 · der 326 | y 20 % | 24 | 10 % | ARRIBA del pelo | no
c399–c414 13.30–13.83 | OBTENERINFORMACION | techo 400 · piso 1494 · izq 646 · der 280 | y 22 % | 26 | 14 % | ARRIBA del pelo | no
c399–c414 13.30–13.83 | CAMBIAR FONDO DE ESCRITORIO... | techo 434 · piso 1463 · izq 645 · der 224 | y 23 % | 22 | 20 % | ARRIBA del pelo | no
c399–c414 13.30–13.83 | USAR GRUPOS | techo 465 · piso 1430 · izq 645 · der 340 | y 25 % | 26 | 9 % | ARRIBA del pelo | no
c399–c709 13.30–23.67 | PASO.1 | techo 726 · piso 1110 · izq 71 · der 829 | y 40 % | 84 | 17 % | al lado de la cara | no
c400–c405 13.33–13.53 | OORENARPOR | techo 492 · piso 1398 · izq 644 · der 338 | y 26 % | 30 | 9 % | pelo/frente | no
c401–c402 13.37–13.43 | 三 | techo 141 · piso 1760 · izq 864 · der 159 | y 8 % | 20 | 5 % | ARRIBA del pelo | —
c401–c403 13.37–13.47 | ORDENARPOR | techo 494 · piso 1398 · izq 642 · der 339 | y 26 % | 28 | 9 % | pelo/frente | no
c402–c409 13.40–13.67 | ESCAITORIO | techo 249 · piso 1647 · izq 118 · der 858 | y 14 % | 24 | 10 % | ARRIBA del pelo | no
c403–c411 13.43–13.73 | 8三 | techo 139 · piso 1757 · izq 862 · der 158 | y 8 % | 24 | 6 % | ARRIBA del pelo | no
c404–c410 13.47–13.70 | Q | techo 144 · piso 1764 · izq 940 · der 126 | y 8 % | 12 | 1 % | ARRIBA del pelo | —
c406–c407 13.53–13.60 | AR-POR | techo 500 · piso 1401 · izq 689 · der 338 | y 27 % | 20 | 5 % | pelo/frente | no
c408–c408 13.60–13.63 | PPOR | techo 501 · piso 1404 · izq 699 · der 342 | y 26 % | 15 | 4 % | pelo/frente | no
c409–c410 13.63–13.70 | DOR | techo 501 · piso 1406 · izq 703 · der 342 | y 26 % | 14 | 3 % | pelo/frente | no
c410–c411 13.67–13.73 | NU-VA CARPETA | techo 363 · piso 1514 · izq 640 · der 322 | y 20 % | 44 | 11 % | ARRIBA del pelo | parcial
c414–c419 13.80–14.00 | 口 | techo 333 · piso 1569 · izq 118 · der 939 | y 18 % | 18 | 2 % | ARRIBA del pelo | —
c414–c414 13.80–13.83 | CARPETA | techo 369 · piso 1527 · izq 692 · der 326 | y 20 % | 24 | 6 % | ARRIBA del pelo | DICHO
c418–c420 13.93–14.03 | NUEVACARPETAI | techo 456 · piso 1424 · izq 524 · der 345 | y 25 % | 40 | 20 % | ARRIBA del pelo | no
c419–c434 13.97–14.50 | NUEVA CARPETA | techo 447 · piso 1438 · izq 532 · der 354 | y 24 % | 34 | 18 % | ARRIBA del pelo | parcial
c420–c420 14.00–14.03 | 口 | techo 213 · piso 1690 · izq 118 · der 939 | y 12 % | 16 | 2 % | ARRIBA del pelo | —
c430–c448 14.33–14.97 | 三 | techo 140 · piso 1766 · izq 870 · der 160 | y 8 % | 15 | 5 % | ARRIBA del pelo | —
c435–c435 14.50–14.53 | NUEVACARPETI | techo 447 · piso 1438 · izq 540 · der 360 | y 24 % | 34 | 17 % | ARRIBA del pelo | no
c436–c436 14.53–14.57 | NUEVA CARPEI | techo 444 · piso 1437 · izq 546 · der 364 | y 24 % | 39 | 16 % | ARRIBA del pelo | no
c437–c437 14.57–14.60 | NUEVACARPI | techo 444 · piso 1437 · izq 552 · der 374 | y 24 % | 39 | 14 % | ARRIBA del pelo | no
c438–c439 14.60–14.67 | NUEVACAI | techo 444 · piso 1436 · izq 567 · der 387 | y 24 % | 40 | 12 % | ARRIBA del pelo | no
c439–c443 14.63–14.80 | 8三 | techo 138 · piso 1762 · izq 868 · der 158 | y 8 % | 20 | 5 % | ARRIBA del pelo | no
c440–c440 14.67–14.70 | NUEVACI | techo 444 · piso 1436 · izq 573 · der 392 | y 24 % | 40 | 11 % | ARRIBA del pelo | no
c441–c441 14.70–14.73 | NUEVAI | techo 444 · piso 1436 · izq 585 · der 405 | y 24 % | 40 | 8 % | ARRIBA del pelo | no
c442–c442 14.73–14.77 | NUEVI | techo 444 · piso 1434 · izq 592 · der 411 | y 24 % | 42 | 7 % | ARRIBA del pelo | no
c443–c443 14.77–14.80 | NUEI | techo 446 · piso 1436 · izq 600 · der 418 | y 24 % | 39 | 6 % | ARRIBA del pelo | no
c444–c480 14.80–16.03 | 口 | techo 292 · piso 1614 · izq 108 · der 954 | y 16 % | 14 | 2 % | ARRIBA del pelo | —
c448–c486 14.93–16.23 | 口 | techo 209 · piso 1697 · izq 110 · der 952 | y 11 % | 14 | 2 % | ARRIBA del pelo | —
c449–c452 14.97–15.10 | 口 | techo 332 · piso 1569 · izq 112 · der 946 | y 18 % | 20 | 2 % | ARRIBA del pelo | —
c452–c452 15.07–15.10 | /ID | techo 452 · piso 1443 · izq 615 · der 434 | y 24 % | 26 | 3 % | ARRIBA del pelo | no
c453–c461 15.10–15.40 | VIDEOSPARI | techo 440 · piso 1436 · izq 555 · der 375 | y 24 % | 45 | 14 % | ARRIBA del pelo | no | entra armándose (letra por letra / por partes) en 0.27 s (entero desde 15.37) · lecturas a medio armar: VIDEI · VIDEOI · VIDEOSI · VIDEOSPI · VIDEOSPAI
c456–c459 15.20–15.33 | D | techo 212 · piso 1696 · izq 114 · der 948 | y 11 % | 12 | 2 % | ARRIBA del pelo | —
c462–c470 15.40–15.70 | VIDEOS PARA EDITI | techo 439 · piso 1433 · izq 512 · der 331 | y 24 % | 48 | 22 % | ARRIBA del pelo | no | entra armándose (letra por letra / por partes) en 0.23 s (entero desde 15.63) · lecturas a medio armar: VIDEOS PARAI · VIDEOS PARA E| · VIDEOS PARA EDI · VIDEOSPARAEDII
c471–c474 15.70–15.83 | VIDEOSPARA EDITARI | techo 442 · piso 1434 · izq 502 · der 320 | y 24 % | 44 | 24 % | ARRIBA del pelo | no
c474–c485 15.80–16.20 | 8三 | techo 133 · piso 1765 · izq 878 · der 143 | y 8 % | 22 | 5 % | ARRIBA del pelo | no
c475–c709 15.83–23.67 | VIDEOS PARA EDITAR | techo 314 · piso 1570 · izq 544 · der 348 | y 17 % | 36 | 17 % | ARRIBA del pelo | parcial
c484–c484 16.13–16.17 | ESCRIIURIO | techo 124 · piso 1770 · izq 330 · der 644 | y 7 % | 26 | 10 % | ARRIBA del pelo | no
c485–c485 16.17–16.20 | LuunTono | techo 123 · piso 1776 · izq 330 · der 644 | y 7 % | 21 | 10 % | ARRIBA del pelo | no
c485–c485 16.17–16.20 | CennITOnIO inCOC nAnA CnITAn | techo 144 · piso 1754 · izq 328 · der 452 | y 8 % | 22 | 28 % | ARRIBA del pelo | no
c486–c709 16.20–23.67 | ESCRITORIO·VIDEOSPARA EDITAR | techo 105 · piso 1785 · izq 312 · der 448 | y 6 % | 30 | 30 % | ARRIBA del pelo | no
c490–c492 16.33–16.43 | 田三Q | techo 129 · piso 1767 · izq 868 · der 110 | y 7 % | 24 | 9 % | ARRIBA del pelo | no
c493–c531 16.43–17.73 | 田=Q | techo 124 · piso 1761 · izq 872 · der 102 | y 7 % | 34 | 10 % | ARRIBA del pelo | no
c497–c709 16.57–23.67 | MATERIAL | techo 529 · piso 1351 · izq 323 · der 637 | y 29 % | 40 | 11 % | pelo/frente | DICHO
c498–c498 16.60–16.63 | CDADAnN | techo 579 · piso 1320 · izq 344 · der 634 | y 31 % | 21 | 9 % | pelo/frente | no
c499–c709 16.63–23.67 | GRABADO | techo 568 · piso 1317 · izq 327 · der 640 | y 31 % | 34 | 10 % | pelo/frente | DICHO
c501–c511 16.70–17.07 | 田三a | techo 126 · piso 1762 · izq 870 · der 105 | y 7 % | 32 | 10 % | ARRIBA del pelo | no
c507–c507 16.90–16.93 | DCCCDE | techo 546 · piso 1353 · izq 560 · der 440 | y 29 % | 21 | 8 % | ARRIBA del pelo | no
c508–c530 16.93–17.70 | REFERENCIAS | techo 524 · piso 1360 · izq 559 · der 371 | y 28 % | 36 | 14 % | pelo/frente | no
c513–c709 17.10–23.67 | 口 | techo 236 · piso 1668 · izq 72 · der 981 | y 13 % | 16 | 2 % | ARRIBA del pelo | —
c516–c516 17.20–17.23 | 2 | techo 459 · piso 1448 · izq 590 · der 477 | y 24 % | 14 | 1 % | ARRIBA del pelo | —
c517–c517 17.23–17.27 | DECIIITAnNC | techo 544 · piso 1350 · izq 801 · der 142 | y 29 % | 26 | 13 % | pelo/frente | no
c518–c709 17.27–23.67 | 03 | techo 451 · piso 1451 · izq 842 · der 220 | y 24 % | 18 | 2 % | ARRIBA del pelo | no
c518–c709 17.27–23.67 | 02 | techo 448 · piso 1449 · izq 581 · der 470 | y 24 % | 22 | 3 % | ARRIBA del pelo | no
c518–c709 17.27–23.67 | RESULTADOS | techo 532 · piso 1354 · izq 819 · der 114 | y 29 % | 34 | 14 % | pelo/frente | DICHO
c521–c540 17.37–18.03 | 12 | techo 452 · piso 1456 · izq 588 · der 477 | y 24 % | 12 | 1 % | ARRIBA del pelo | no
c529–c709 17.63–23.67 | 01 | techo 450 · piso 1450 · izq 330 · der 728 | y 24 % | 20 | 2 % | ARRIBA del pelo | no
c532–c709 17.73–23.67 | INDERARCHIVOEDICIONVISUALIZACIONIRVENTANAAYUDA | techo 8 · piso 1888 · izq 0 · der 600 | y 1 % | 24 | 44 % | ARRIBA del pelo | no
c532–c599 17.73–20.00 | 口 | techo 279 · piso 1623 · izq 72 · der 987 | y 15 % | 18 | 2 % | ARRIBA del pelo | —
c532–c533 17.73–17.80 | REFEREN | techo 528 · piso 1352 · izq 554 · der 417 | y 29 % | 40 | 10 % | pelo/frente | no
c534–c535 17.80–17.87 | REFERE | techo 528 · piso 1352 · izq 555 · der 432 | y 29 % | 40 | 9 % | pelo/frente | no
c536–c536 17.87–17.90 | REFED | techo 530 · piso 1353 · izq 558 · der 441 | y 29 % | 38 | 8 % | pelo/frente | no
c537–c537 17.90–17.93 | REFr | techo 531 · piso 1354 · izq 560 · der 459 | y 29 % | 34 | 6 % | pelo/frente | no
c538–c538 17.93–17.97 | REF | techo 531 · piso 1354 · izq 560 · der 474 | y 29 % | 34 | 4 % | pelo/frente | no
c542–c542 18.07–18.10 | 北 | techo 452 · piso 1455 · izq 590 · der 478 | y 24 % | 14 | 1 % | ARRIBA del pelo | —
c547–c551 18.23–18.40 | 田三Q | techo 100 · piso 1785 · izq 896 · der 75 | y 6 % | 34 | 10 % | ARRIBA del pelo | no
c547–c709 18.23–23.67 | MATERIAL | techo 1613 · piso 256 · izq 577 · der 340 | y 85 % | 51 | 15 % | debajo de hombros (torso) | DICHO
c547–c709 18.23–23.67 | GRABADO | techo 1660 · piso 205 · izq 578 · der 340 | y 88 % | 56 | 15 % | debajo de hombros (torso) | DICHO
c583–c585 19.43–19.53 | 田三Q | techo 100 · piso 1785 · izq 894 · der 75 | y 6 % | 34 | 10 % | ARRIBA del pelo | no
c609–c610 20.30–20.37 | ERENCIAS | techo 1200 · piso 663 · izq 3 · der 919 | y 64 % | 58 | 15 % | debajo de hombros (torso) | no
c611–c611 20.37–20.40 | FERENCIAS | techo 1156 · piso 705 · izq 0 · der 903 | y 62 % | 58 | 16 % | debajo de hombros (torso) | no
c612–c612 20.40–20.43 | EFERENCIAS | techo 1112 · piso 750 · izq 0 · der 890 | y 59 % | 58 | 18 % | debajo de hombros (torso) | no
c613–c613 20.43–20.47 | EFERENCIAS | techo 1071 · piso 800 · izq 6 · der 879 | y 57 % | 50 | 18 % | debajo de hombros (torso) | no
c614–c626 20.47–20.90 | REFERENCIAS | techo 1042 · piso 824 · izq 223 · der 639 | y 56 % | 54 | 20 % | debajo de hombros (torso) | DICHO
c616–c619 20.53–20.67 | REFERENCIAS | techo 928 · piso 936 · izq 84 · der 775 | y 50 % | 56 | 20 % | mentón→hombros (cuello) | DICHO
c620–c620 20.67–20.70 | 卡 | techo 992 · piso 620 · izq 36 · der 742 | y 60 % | 309 | 28 % | debajo de hombros (torso) | —
c624–c624 20.80–20.83 | REEERENCIAS | techo 1010 · piso 861 · izq 196 · der 664 | y 54 % | 50 | 20 % | debajo de hombros (torso) | no
c627–c627 20.90–20.93 | REFERENCIAS | techo 1094 · piso 777 · izq 234 · der 627 | y 58 % | 50 | 20 % | debajo de hombros (torso) | DICHO
c628–c628 20.93–20.97 | REFERENCIAS | techo 1154 · piso 717 · izq 246 · der 614 | y 61 % | 50 | 20 % | debajo de hombros (torso) | DICHO
c629–c709 20.97–23.67 | REFERENCIAS | techo 1388 · piso 482 · izq 297 · der 564 | y 74 % | 50 | 20 % | debajo de hombros (torso) | DICHO
c653–c656 21.77–21.90 | 830 | techo 1742 · piso 166 · izq 416 · der 648 | y 91 % | 12 | 2 % | debajo de hombros (torso) | no
c666–c674 22.20–22.50 | IAS | techo 531 · piso 1354 · izq 666 · der 363 | y 29 % | 34 | 5 % | pelo/frente | no
c671–c704 22.37–23.50 | AS | techo 532 · piso 1356 · izq 674 · der 366 | y 29 % | 32 | 4 % | pelo/frente | no
c675–c687 22.50–22.93 | RIAS | techo 533 · piso 1354 · izq 667 · der 364 | y 29 % | 33 | 5 % | pelo/frente | no
c676–c681 22.53–22.73 | CIAS | techo 532 · piso 1354 · izq 659 · der 362 | y 29 % | 34 | 5 % | pelo/frente | no
c680–c680 22.67–22.70 | OS | techo 1338 · piso 528 · izq 0 · der 1034 | y 71 % | 54 | 4 % | debajo de hombros (torso) | no
c681–c681 22.70–22.73 | DOS | techo 1360 · piso 504 · izq 0 · der 1012 | y 72 % | 56 | 6 % | debajo de hombros (torso) | no
c682–c705 22.73–23.53 | SIAS | techo 531 · piso 1353 · izq 662 · der 363 | y 29 % | 37 | 5 % | pelo/frente | no
c682–c682 22.73–22.77 | ADOS | techo 1383 · piso 477 · izq 0 · der 988 | y 74 % | 60 | 8 % | debajo de hombros (torso) | no
c683–c683 22.77–22.80 | TADOS | techo 1410 · piso 456 · izq 0 · der 972 | y 75 % | 54 | 10 % | debajo de hombros (torso) | no
c684–c684 22.80–22.83 | LTADOS | techo 1438 · piso 436 · izq 8 · der 956 | y 76 % | 45 | 11 % | debajo de hombros (torso) | no
c686–c687 22.87–22.93 | ESULTADOS | techo 1507 · piso 363 · izq 9 · der 897 | y 80 % | 50 | 16 % | debajo de hombros (torso) | no
c688–c709 22.93–23.67 | RESULTADOS | techo 1578 · piso 288 · izq 48 · der 828 | y 84 % | 54 | 19 % | debajo de hombros (torso) | DICHO
c690–c709 23.00–23.67 | Q | techo 108 · piso 1791 · izq 978 · der 80 | y 6 % | 21 | 2 % | ARRIBA del pelo | —
c706–c709 23.53–23.67 | CIAS | techo 529 · piso 1351 · izq 653 · der 362 | y 29 % | 40 | 6 % | pelo/frente | no
c711–c711 23.70–23.73 | TURODE COWT | techo 144 · piso 1748 · izq 472 · der 502 | y 8 % | 28 | 10 % | ARRIBA del pelo | no
c712–c817 23.73–27.27 | CLAUDE COWORK | techo 84 · piso 1808 · izq 434 · der 507 | y 5 % | 28 | 13 % | ARRIBA del pelo | parcial
c712–c723 23.73–24.13 | ESCRIBE A CLAUDE.... | techo 483 · piso 1408 · izq 264 · der 657 | y 26 % | 28 | 15 % | ARRIBA del pelo | no
c716–c716 23.87–23.90 | oUe Hacemos Hoy? | techo 291 · piso 1572 · izq 356 · der 354 | y 17 % | 57 | 34 % | ARRIBA del pelo | no
c717–c753 23.90–25.13 | &QUE HACEMOS HOY? | techo 245 · piso 1619 · izq 356 · der 352 | y 14 % | 56 | 34 % | ARRIBA del pelo | no
c723–c723 24.10–24.13 | PAS02 | techo 800 · piso 1026 · izq 40 · der 846 | y 44 % | 94 | 18 % | al lado de la cara | no
c724–c1265 24.13–42.20 | PASO 2 | techo 708 · piso 1128 · izq 46 · der 845 | y 39 % | 84 | 18 % | al lado de la cara | no
c725–c733 24.17–24.47 | TE DOY ACCE| | techo 486 · piso 1404 · izq 264 · der 706 | y 26 % | 30 | 10 % | ARRIBA del pelo | no
c734–c742 24.47–24.77 | TE DOY ACCESO A MICA | techo 488 · piso 1404 · izq 262 · der 624 | y 26 % | 28 | 18 % | ARRIBA del pelo | no
c743–c751 24.77–25.07 | TE DOY ACCESO A MI CARPETAI | techo 488 · piso 1404 · izq 262 · der 574 | y 26 % | 28 | 22 % | ARRIBA del pelo | no
c752–c817 25.07–27.27 | ESCRIBE A CLAUDE.... | techo 488 · piso 1404 · izq 219 · der 696 | y 26 % | 28 | 15 % | ARRIBA del pelo | no
c755–c755 25.17–25.20 | TE OOY ARREGOA MICARPETA | techo 306 · piso 1590 · izq 660 · der 200 | y 17 % | 24 | 20 % | ARRIBA del pelo | no
c756–c756 25.20–25.23 | TEDOY ACCESOAMICARPETA | techo 240 · piso 1647 · izq 642 · der 198 | y 13 % | 33 | 22 % | ARRIBA del pelo | parcial
c757–c774 25.23–25.83 | TE DOY ACCESO A MICARPETA | techo 158 · piso 1732 · izq 625 · der 199 | y 9 % | 30 | 24 % | ARRIBA del pelo | no
c773–c800 25.77–26.70 | ELIGE UNA CARPETA | techo 178 · piso 1712 · izq 360 · der 537 | y 10 % | 30 | 17 % | ARRIBA del pelo | parcial
c773–c773 25.77–25.80 | DESCARBAS | techo 261 · piso 1630 · izq 411 · der 578 | y 14 % | 28 | 8 % | ARRIBA del pelo | no
c773–c800 25.77–26.70 | DOCUMENTOS | techo 280 · piso 1610 · izq 400 · der 568 | y 15 % | 30 | 10 % | ARRIBA del pelo | no
c773–c773 25.77–25.80 | VIOEOS PARA EDITAR | techo 351 · piso 1539 · izq 416 · der 519 | y 19 % | 30 | 13 % | ARRIBA del pelo | no
c774–c800 25.80–26.70 | DESCARGAS | techo 231 · piso 1659 · izq 370 · der 579 | y 13 % | 30 | 12 % | ARRIBA del pelo | no
c774–c818 25.80–27.30 | VIDEOS PARA EDITAR | techo 274 · piso 1614 · izq 421 · der 463 | y 15 % | 32 | 18 % | ARRIBA del pelo | no
c775–c775 25.83–25.87 | ESOAMICARPETA | techo 159 · piso 1731 · izq 724 · der 195 | y 9 % | 30 | 15 % | ARRIBA del pelo | no
c775–c799 25.83–26.67 | 口 | techo 279 · piso 1618 · izq 369 · der 680 | y 15 % | 22 | 3 % | ARRIBA del pelo | —
c775–c775 25.83–25.87 | 口 | techo 340 · piso 1560 · izq 380 · der 676 | y 18 % | 20 | 2 % | ARRIBA del pelo | —
c775–c780 25.83–26.03 | CONECTAN | techo 379 · piso 1520 · izq 616 · der 386 | y 20 % | 21 | 7 % | ARRIBA del pelo | no
c776–c799 25.87–26.67 | SOAMI CARPETA | techo 152 · piso 1729 · izq 734 · der 191 | y 9 % | 39 | 14 % | ARRIBA del pelo | parcial
c779–c800 25.97–26.70 | CONECTAR. | techo 388 · piso 1508 · izq 611 · der 386 | y 21 % | 24 | 8 % | ARRIBA del pelo | no
c800–c817 26.67–27.27 | TE DOY ACCESO A MI CARPETA | techo 159 · piso 1724 · izq 582 · der 232 | y 9 % | 38 | 25 % | ARRIBA del pelo | parcial
c800–c800 26.67–26.70 | CVIDEOS PARA EDTAR | techo 332 · piso 1563 · izq 372 · der 522 | y 18 % | 26 | 17 % | ARRIBA del pelo | no
c808–c808 26.93–26.97 | PADDETA COMEOTAnA | techo 333 · piso 1563 · izq 483 · der 405 | y 18 % | 24 | 18 % | ARRIBA del pelo | no
c809–c817 26.97–27.27 | CARPETA CONECTADA | techo 319 · piso 1570 · izq 422 · der 444 | y 17 % | 31 | 20 % | ARRIBA del pelo | parcial
c816–c970 27.20–32.37 | CLAUDE ARCHIVO EDICIONVER VENTANA AYUDA | techo 20 · piso 1878 · izq -1 · der 725 | y 2 % | 22 | 33 % | ARRIBA del pelo | no
c817–c970 27.23–32.37 | JUE 29 0CT | techo 22 · piso 1878 · izq 958 · der 50 | y 2 % | 20 | 7 % | ARRIBA del pelo | no
c817–c970 27.23–32.37 | 10:30 | techo 22 · piso 1878 · izq 1040 · der 2 | y 2 % | 20 | 4 % | ARRIBA del pelo | no
c822–c970 27.40–32.37 | CLAUDE NECESITA | techo 200 · piso 1658 · izq 59 · der 566 | y 12 % | 63 | 42 % | ARRIBA del pelo | parcial | entra armándose (letra por letra / por partes) en 0.17 s (entero desde 27.57) · lecturas a medio armar: cIAlnE · CLAUDE
c826–c826 27.53–27.57 | AICREQITA | techo 246 · piso 1640 · izq 280 · der 566 | y 14 % | 34 | 22 % | ARRIBA del pelo | no
c830–c840 27.67–28.03 | 業 | techo 122 · piso 1746 · izq 76 · der 955 | y 8 % | 52 | 5 % | ARRIBA del pelo | —
c845–c902 28.17–30.10 | 米 | techo 118 · piso 1749 · izq 64 · der 964 | y 8 % | 52 | 5 % | ARRIBA del pelo | —
c845–c845 28.17–28.20 | HINIAG | techo 326 · piso 1556 · izq 64 · der 873 | y 18 % | 39 | 13 % | ARRIBA del pelo | no
c846–c850 28.20–28.37 | UNAS | techo 274 · piso 1570 · izq 66 · der 867 | y 16 % | 75 | 14 % | ARRIBA del pelo | DICHO
c849–c850 28.30–28.37 | CUIANTAS | techo 290 · piso 1554 · izq 210 · der 627 | y 17 % | 76 | 22 % | ARRIBA del pelo | no
c851–c970 28.37–32.37 | UNAS CUANTAS | techo 279 · piso 1574 · izq 56 · der 634 | y 16 % | 68 | 36 % | ARRIBA del pelo | DICHO
c862–c970 28.73–32.37 | SKILLS | techo 363 · piso 1419 · izq 57 · der 639 | y 22 % | 138 | 36 % | ARRIBA del pelo | DICHO
c869–c970 28.97–32.37 | 01 | techo 144 · piso 1752 · izq 574 · der 478 | y 8 % | 24 | 3 % | ARRIBA del pelo | no
c869–c970 28.97–32.37 | ITREELSMAKER | techo 139 · piso 1747 · izq 626 · der 260 | y 8 % | 34 | 18 % | ARRIBA del pelo | no
c873–c873 29.10–29.13 | 10 | techo 150 · piso 1752 · izq 554 · der 504 | y 8 % | 18 | 2 % | ARRIBA del pelo | no
c874–c970 29.13–32.37 | LINK | techo 143 · piso 1751 · izq 952 · der 44 | y 8 % | 26 | 8 % | ARRIBA del pelo | no
c875–c970 29.17–32.37 | 02 | techo 232 · piso 1663 · izq 573 · der 477 | y 13 % | 26 | 3 % | ARRIBA del pelo | no
c875–c875 29.17–29.20 | CMDCNNEDCADTIONC | techo 249 · piso 1648 · izq 645 · der 183 | y 14 % | 22 | 23 % | ARRIBA del pelo | no
c876–c970 29.20–32.37 | EMBEDDED CAPTIONS | techo 226 · piso 1659 · izq 627 · der 194 | y 13 % | 34 | 24 % | ARRIBA del pelo | no
c880–c969 29.33–32.33 | LINKx | techo 230 · piso 1659 · izq 951 · der 40 | y 13 % | 32 | 8 % | ARRIBA del pelo | no
c881–c970 29.37–32.37 | 03 | techo 321 · piso 1575 · izq 573 · der 476 | y 17 % | 24 | 3 % | ARRIBA del pelo | no
c881–c881 29.37–29.40 | DCMATINN | techo 336 · piso 1558 · izq 645 · der 309 | y 18 % | 26 | 12 % | ARRIBA del pelo | no
c882–c970 29.40–32.37 | REMOTION | techo 314 · piso 1568 · izq 622 · der 322 | y 17 % | 39 | 12 % | ARRIBA del pelo | no
c885–c885 29.50–29.53 | PLINK | techo 324 · piso 1576 · izq 950 · der 80 | y 17 % | 20 | 5 % | ARRIBA del pelo | no
c886–c970 29.53–32.37 | LINKx | techo 316 · piso 1570 · izq 950 · der 39 | y 17 % | 34 | 8 % | ARRIBA del pelo | no
c887–c969 29.57–32.33 | 04 | techo 409 · piso 1487 · izq 570 · der 480 | y 22 % | 24 | 3 % | ARRIBA del pelo | no
c887–c887 29.57–29.60 | UVDCDCDAMCC | techo 423 · piso 1472 · izq 645 · der 258 | y 23 % | 26 | 16 % | ARRIBA del pelo | no
c888–c970 29.60–32.37 | HYPERFRAMES | techo 400 · piso 1484 · izq 624 · der 272 | y 22 % | 36 | 17 % | ARRIBA del pelo | no
c888–c888 29.60–29.63 | PANTALLA | techo 534 · piso 1347 · izq 63 · der 890 | y 29 % | 39 | 12 % | pelo/frente | DICHO
c889–c889 29.63–29.67 | VES EN PANTALLA | techo 537 · piso 1350 · izq 66 · der 800 | y 29 % | 33 | 20 % | pelo/frente | DICHO
c890–c890 29.67–29.70 | QUEVESENPANTALLA | techo 537 · piso 1350 · izq 66 · der 747 | y 29 % | 33 | 25 % | pelo/frente | DICHO
c891–c970 29.70–32.37 | LINK> | techo 406 · piso 1483 · izq 952 · der 38 | y 22 % | 32 | 8 % | ARRIBA del pelo | no
c891–c891 29.70–29.73 | ASQUEVESENPANTALLA | techo 537 · piso 1350 · izq 57 · der 718 | y 29 % | 33 | 28 % | pelo/frente | no
c892–c970 29.73–32.37 | LAS QUEVES EN PANTALLA> | techo 536 · piso 1347 · izq 51 · der 652 | y 29 % | 38 | 35 % | ARRIBA del pelo | DICHO
c893–c969 29.77–32.33 | 05 | techo 498 · piso 1398 · izq 570 · der 482 | y 27 % | 24 | 3 % | ARRIBA del pelo | no
c893–c893 29.77–29.80 | ACDIAICE | techo 512 · piso 1383 · izq 645 · der 303 | y 27 % | 26 | 12 % | ARRIBA del pelo | no
c894–c970 29.80–32.37 | MEDIA USE | techo 493 · piso 1393 · izq 622 · der 318 | y 27 % | 34 | 13 % | ARRIBA del pelo | no
c898–c970 29.93–32.37 | LINK | techo 494 · piso 1392 · izq 952 · der 38 | y 27 % | 34 | 8 % | ARRIBA del pelo | no
c919–c921 30.63–30.73 | 不 | techo 150 · piso 1756 · izq 1018 · der 50 | y 8 % | 14 | 1 % | ARRIBA del pelo | —
c970–c970 32.33–32.37 | LINK | techo 230 · piso 1659 · izq 952 · der 42 | y 13 % | 32 | 8 % | ARRIBA del pelo | no
c974–c974 32.47–32.50 | 0:31 | techo 360 · piso 1548 · izq 162 · der 896 | y 19 % | 12 | 2 % | ARRIBA del pelo | no
c975–c975 32.50–32.53 | 10:30 | techo 278 · piso 1620 · izq 165 · der 880 | y 15 % | 22 | 3 % | ARRIBA del pelo | no
c976–c976 32.53–32.57 | 10:30 | techo 210 · piso 1688 · izq 171 · der 870 | y 12 % | 22 | 4 % | ARRIBA del pelo | no
c977–c1265 32.57–42.20 | 10:30 | techo 82 · piso 1816 · izq 189 · der 852 | y 5 % | 21 | 4 % | ARRIBA del pelo | no
c980–c987 32.67–32.93 | EDITA TUS ViDEOS CON | techo 287 · piso 1586 · izq 497 · der 340 | y 16 % | 46 | 22 % | ARRIBA del pelo | no | entra armándose (letra por letra / por partes) en 0.17 s (entero desde 32.83) · lecturas a medio armar: EnITA TUC VinEnC · EDITA TUSVIDEOS
c983–c1001 32.77–33.40 | CLAUDE ESTA EDITANDO | techo 130 · piso 1766 · izq 215 · der 706 | y 7 % | 24 | 15 % | ARRIBA del pelo | no
c987–c987 32.90–32.93 | CIAJInE | techo 308 · piso 1578 · izq 734 · der 260 | y 17 % | 34 | 8 % | ARRIBA del pelo | no
c988–c1265 32.93–42.20 | EDITA TUS ViDEOS CON CLAUDE | techo 105 · piso 1778 · izq 500 · der 259 | y 6 % | 38 | 30 % | ARRIBA del pelo | no
c1003–c1003 33.43–33.47 | CDTiTINne | techo 358 · piso 1532 · izq 585 · der 356 | y 19 % | 30 | 13 % | ARRIBA del pelo | no
c1004–c1005 33.47–33.53 | SUNTITULOS | techo 340 · piso 1536 · izq 549 · der 378 | y 19 % | 44 | 14 % | ARRIBA del pelo | no
c1004–c1031 33.47–34.40 | PONLE | techo 388 · piso 1490 · izq 236 · der 749 | y 21 % | 42 | 9 % | ARRIBA del pelo | no
c1006–c1265 33.53–42.20 | SUBTITULOS | techo 156 · piso 1728 · izq 568 · der 373 | y 9 % | 36 | 13 % | ARRIBA del pelo | DICHO
c1008–c1008 33.60–33.63 | SUBTITEILOS | techo 430 · piso 1443 · izq 236 · der 734 | y 24 % | 46 | 10 % | ARRIBA del pelo | no
c1009–c1032 33.63–34.43 | SUBTITULOS | techo 440 · piso 1432 · izq 209 · der 707 | y 24 % | 48 | 15 % | ARRIBA del pelo | DICHO
c1010–c1018 33.67–33.97 | ITBEELSMAKEREMBETOED CAPTIONS | techo 380 · piso 1515 · izq 573 · der 273 | y 20 % | 26 | 22 % | ARRIBA del pelo | no
c1012–c1030 33.73–34.37 | QUE | techo 476 · piso 1402 · izq 178 · der 833 | y 26 % | 42 | 6 % | ARRIBA del pelo | no
c1013–c1013 33.77–33.80 | anD | techo 486 · piso 1406 · izq 272 · der 770 | y 26 % | 28 | 4 % | ARRIBA del pelo | no
c1016–c1030 33.87–34.37 | ENGANCHAN | techo 478 · piso 1400 · izq 244 · der 676 | y 26 % | 42 | 15 % | ARRIBA del pelo | no
c1019–c1030 33.97–34.37 | ITBEELSMAKEREMBEBBED CAPTIONS | techo 378 · piso 1518 · izq 575 · der 282 | y 20 % | 23 | 21 % | ARRIBA del pelo | no
c1029–c1050 34.30–35.03 | KEYFRAMES | techo 490 · piso 1406 · izq 183 · der 825 | y 26 % | 24 | 7 % | pelo/frente | no
c1030–c1030 34.33–34.37 | SUBTLULOS | techo 342 · piso 1542 · izq 573 · der 363 | y 19 % | 36 | 13 % | ARRIBA del pelo | no
c1031–c1031 34.37–34.40 | OUE ENGANCHAN | techo 474 · piso 1395 · izq 168 · der 674 | y 26 % | 51 | 22 % | ARRIBA del pelo | no
c1032–c1043 34.40–34.80 | ITREELSMAXEREMBEDDEB CAPTIONS | techo 340 · piso 1556 · izq 570 · der 300 | y 18 % | 24 | 19 % | ARRIBA del pelo | no
c1032–c1032 34.40–34.43 | PONL | techo 398 · piso 1484 · izq 238 · der 765 | y 22 % | 39 | 7 % | ARRIBA del pelo | no
c1032–c1032 34.40–34.43 | nE | techo 490 · piso 1410 · izq 180 · der 855 | y 26 % | 20 | 4 % | ARRIBA del pelo | no
c1033–c1036 34.43–34.57 | IZAS! | techo 302 · piso 1572 · izq 305 · der 708 | y 17 % | 46 | 6 % | ARRIBA del pelo | no
c1034–c1034 34.47–34.50 | AHMACIDNES | techo 399 · piso 1486 · izq 567 · der 358 | y 22 % | 34 | 14 % | ARRIBA del pelo | no
c1035–c1265 34.50–42.20 | ANIMACIONES | techo 232 · piso 1653 · izq 569 · der 356 | y 13 % | 34 | 14 % | ARRIBA del pelo | DICHO
c1037–c1047 34.57–34.93 | iZAS! | techo 366 · piso 1521 · izq 273 · der 746 | y 20 % | 33 | 6 % | ARRIBA del pelo | no
c1039–c1039 34.63–34.67 | ISVZ! | techo 408 · piso 1479 · izq 200 · der 825 | y 22 % | 33 | 5 % | ARRIBA del pelo | no
c1041–c1265 34.70–42.20 | REMOTION | techo 267 · piso 1629 · izq 572 · der 444 | y 15 % | 24 | 6 % | ARRIBA del pelo | no
c1042–c1044 34.73–34.83 | HEMOIION | techo 414 · piso 1480 · izq 579 · der 430 | y 22 % | 26 | 7 % | ARRIBA del pelo | no
c1044–c1051 34.80–35.07 | ITREELSMAKEREMBEDDEE CAPTIONS | techo 305 · piso 1590 · izq 570 · der 302 | y 17 % | 25 | 19 % | ARRIBA del pelo | no
c1046–c1046 34.87–34.90 | 75% | techo 324 · piso 1552 · izq 258 · der 764 | y 18 % | 44 | 5 % | ARRIBA del pelo | no
c1046–c1046 34.87–34.90 | EMOTION | techo 402 · piso 1492 · izq 574 · der 438 | y 22 % | 26 | 6 % | ARRIBA del pelo | no
c1047–c1047 34.90–34.93 | 88 | techo 303 · piso 1562 · izq 244 · der 772 | y 17 % | 56 | 6 % | ARRIBA del pelo | no
c1047–c1047 34.90–34.93 | EMBEDDED CAPTIONS | techo 322 · piso 1578 · izq 663 · der 302 | y 17 % | 20 | 11 % | ARRIBA del pelo | no
c1047–c1047 34.90–34.93 | REMOTTON | techo 396 · piso 1498 · izq 573 · der 444 | y 21 % | 26 | 6 % | ARRIBA del pelo | no
c1047–c1055 34.90–35.20 | QUE SE MUEVA TODO | techo 447 · piso 1443 · izq 200 · der 697 | y 24 % | 30 | 17 % | ARRIBA del pelo | no
c1048–c1199 34.93–40.00 | ITREELSMAKEREMBEDDED CAPTIONS | techo 190 · piso 1705 · izq 571 · der 301 | y 11 % | 26 | 19 % | ARRIBA del pelo | no
c1048–c1049 34.93–35.00 | 97%6 | techo 270 · piso 1560 · izq 226 · der 711 | y 16 % | 90 | 13 % | ARRIBA del pelo | no
c1048–c1050 34.93–35.03 | -IZASI' | techo 363 · piso 1523 · izq 267 · der 743 | y 20 % | 34 | 6 % | ARRIBA del pelo | no
c1048–c1048 34.93–34.97 | REMOTIN | techo 390 · piso 1506 · izq 573 · der 447 | y 21 % | 24 | 6 % | ARRIBA del pelo | no
c1048–c1049 34.93–35.00 | MOTION BRAPHICS | techo 428 · piso 1460 · izq 556 · der 306 | y 23 % | 33 | 20 % | ARRIBA del pelo | no
c1049–c1058 34.97–35.30 | REMDTION | techo 377 · piso 1521 · izq 572 · der 446 | y 20 % | 22 | 6 % | ARRIBA del pelo | no
c1050–c1050 35.00–35.03 | 99% | techo 264 · piso 1560 · izq 222 · der 711 | y 16 % | 96 | 14 % | ARRIBA del pelo | no
c1050–c1265 35.00–42.20 | MOTION GRAPHICS | techo 306 · piso 1580 · izq 568 · der 306 | y 17 % | 34 | 19 % | ARRIBA del pelo | no
c1051–c1060 35.03–35.37 | 100% | techo 284 · piso 1566 · izq 238 · der 705 | y 17 % | 70 | 13 % | ARRIBA del pelo | no
c1052–c1063 35.07–35.47 | ITREELSMAKEREMBEDDE CAPTIONS | techo 272 · piso 1623 · izq 572 · der 301 | y 15 % | 26 | 19 % | ARRIBA del pelo | no
c1053–c1053 35.10–35.13 | ITREESMAKEREMBEDECAPTIONS | techo 297 · piso 1590 · izq 567 · der 298 | y 16 % | 33 | 20 % | ARRIBA del pelo | no
c1054–c1054 35.13–35.17 | 吸 | techo 440 · piso 1458 · izq 522 · der 528 | y 23 % | 22 | 3 % | ARRIBA del pelo | —
c1054–c1056 35.13–35.23 | RYPERFRAMES | techo 454 · piso 1440 · izq 579 · der 401 | y 24 % | 26 | 9 % | ARRIBA del pelo | no
c1056–c1056 35.20–35.23 | DUE SE MUEVA TOOD | techo 444 · piso 1443 · izq 212 · der 710 | y 24 % | 33 | 15 % | ARRIBA del pelo | no
c1057–c1080 35.23–36.03 | SUBEELVOLUMEN, | techo 406 · piso 1484 · izq 231 · der 696 | y 22 % | 30 | 14 % | ARRIBA del pelo | no
c1057–c1057 35.23–35.27 | HYPERFRANES | techo 454 · piso 1440 · izq 580 · der 400 | y 24 % | 26 | 9 % | ARRIBA del pelo | no
c1058–c1265 35.27–42.20 | HYPERFRAMES | techo 342 · piso 1552 · izq 574 · der 423 | y 18 % | 26 | 8 % | ARRIBA del pelo | no
c1058–c1058 35.27–35.30 | MOTION GAAPHIGS | techo 412 · piso 1468 · izq 573 · der 292 | y 22 % | 39 | 20 % | ARRIBA del pelo | no
c1060–c1060 35.33–35.37 | ITREELSMAKEREMSEDEDCAPTIONS | techo 286 · piso 1606 · izq 568 · der 300 | y 16 % | 27 | 20 % | ARRIBA del pelo | no
c1060–c1060 35.33–35.37 | YPEFRAMES | techo 441 · piso 1455 · izq 574 · der 417 | y 24 % | 24 | 8 % | ARRIBA del pelo | no
c1062–c1062 35.40–35.43 | AID | techo 476 · piso 1413 · izq 567 · der 441 | y 26 % | 32 | 7 % | pelo/frente | no
c1063–c1265 35.43–42.20 | AUDIO | techo 382 · piso 1502 · izq 568 · der 435 | y 21 % | 36 | 7 % | ARRIBA del pelo | DICHO
c1063–c1063 35.43–35.47 | NYPERFRAMES | techo 423 · piso 1472 · izq 573 · der 429 | y 23 % | 26 | 7 % | ARRIBA del pelo | no
c1064–c1064 35.47–35.50 | HYERFRAMES | techo 420 · piso 1474 · izq 572 · der 429 | y 23 % | 26 | 7 % | ARRIBA del pelo | no
c1064–c1064 35.47–35.50 | 物 | techo 482 · piso 1419 · izq 507 · der 548 | y 26 % | 20 | 2 % | pelo/frente | —
c1067–c1068 35.57–35.63 | 中 | techo 402 · piso 1500 · izq 200 · der 857 | y 21 % | 19 | 2 % | ARRIBA del pelo | —
c1067–c1067 35.57–35.60 | RMEBSI | techo 496 · piso 1408 · izq 573 · der 458 | y 26 % | 15 | 5 % | pelo/frente | no
c1068–c1074 35.60–35.83 | MEDIA ISE | techo 494 · piso 1401 · izq 578 · der 432 | y 26 % | 26 | 7 % | pelo/frente | no
c1071–c1077 35.70–35.93 | NEDIAISE | techo 494 · piso 1401 · izq 574 · der 436 | y 26 % | 26 | 6 % | pelo/frente | no
c1073–c1093 35.77–36.47 | ITREELSMAKEREMBEDDEBCAPTIONS | techo 228 · piso 1666 · izq 572 · der 300 | y 13 % | 26 | 19 % | ARRIBA del pelo | no
c1078–c1080 35.93–36.03 | MEBIAUISE | techo 477 · piso 1416 · izq 573 · der 438 | y 26 % | 27 | 6 % | ARRIBA del pelo | no
c1079–c1140 35.97–38.03 | REELS | techo 133 · piso 1762 · izq 170 · der 861 | y 8 % | 26 | 5 % | ARRIBA del pelo | no
c1079–c1079 35.97–36.00 | 会 | techo 405 · piso 1492 · izq 198 · der 850 | y 22 % | 22 | 3 % | ARRIBA del pelo | —
c1081–c1082 36.03–36.10 | MEBIA'ISE | techo 464 · piso 1430 · izq 572 · der 442 | y 25 % | 27 | 6 % | ARRIBA del pelo | no
c1081–c1083 36.03–36.13 | INGTAGRAM | techo 504 · piso 1382 · izq 554 · der 386 | y 27 % | 34 | 13 % | ARRIBA del pelo | no
c1083–c1087 36.10–36.27 | 29K | techo 254 · piso 1642 · izq 386 · der 666 | y 14 % | 24 | 3 % | ARRIBA del pelo | no
c1083–c1158 36.10–38.63 | MEBIA USE | techo 446 · piso 1448 · izq 571 · der 442 | y 24 % | 26 | 6 % | ARRIBA del pelo | no
c1084–c1265 36.13–42.20 | INSTAGRAM | techo 458 · piso 1426 · izq 571 · der 374 | y 25 % | 36 | 12 % | pelo/frente | DICHO
c1084–c1084 36.13–36.17 | ANALIZANGO | techo 603 · piso 1296 · izq 326 · der 680 | y 32 % | 21 | 7 % | pelo/frente | no
c1084–c1084 36.13–36.17 | LPORQUE FUNOIONA | techo 602 · piso 1293 · izq 186 · der 768 | y 32 % | 26 | 12 % | pelo/frente | no
c1085–c1086 36.17–36.23 | RETENCION | techo 559 · piso 1336 · izq 246 · der 756 | y 30 % | 25 | 7 % | pelo/frente | no
c1085–c1085 36.17–36.20 | PORQUEFUNCIONA？AMALIZANBO | techo 572 · piso 1323 · izq 186 · der 676 | y 30 % | 26 | 20 % | pelo/frente | no
c1085–c1085 36.17–36.20 | VISTAS | techo 598 · piso 1300 · izq 186 · der 843 | y 32 % | 21 | 5 % | pelo/frente | no
c1086–c1086 36.20–36.23 | PORQUE FUNCIONA？AMALIZANOO | techo 534 · piso 1360 · izq 183 · der 676 | y 28 % | 26 | 20 % | pelo/frente | no
c1086–c1087 36.20–36.27 | 0,0M 0% | techo 543 · piso 1336 · izq 183 · der 777 | y 29 % | 40 | 11 % | pelo/frente | no
c1086–c1086 36.20–36.23 | WISTAS | techo 562 · piso 1338 · izq 188 · der 848 | y 30 % | 20 | 4 % | pelo/frente | no
c1087–c1092 36.23–36.43 | REMDTION | techo 302 · piso 1588 · izq 568 · der 444 | y 16 % | 30 | 6 % | ARRIBA del pelo | no
c1087–c1134 36.23–37.83 | RETENCION | techo 447 · piso 1452 · izq 251 · der 764 | y 24 % | 22 | 6 % | ARRIBA del pelo | no
c1087–c1087 36.23–36.27 | AMALIZANDO | techo 496 · piso 1396 · izq 315 · der 676 | y 27 % | 27 | 8 % | ARRIBA del pelo | no
c1087–c1087 36.23–36.27 | LPORQUEFUNCIONA? | techo 498 · piso 1395 · izq 184 · der 760 | y 27 % | 27 | 12 % | ARRIBA del pelo | no
c1087–c1130 36.23–37.70 | D | techo 516 · piso 1384 · izq 530 · der 530 | y 27 % | 20 | 2 % | ARRIBA del pelo | —
c1087–c1087 36.23–36.27 | VISTAS | techo 525 · piso 1372 · izq 186 · der 843 | y 28 % | 22 | 5 % | pelo/frente | no
c1088–c1089 36.27–36.33 | 32K | techo 252 · piso 1642 · izq 387 · der 666 | y 14 % | 26 | 2 % | ARRIBA del pelo | no
c1088–c1088 36.27–36.30 | 760 | techo 306 · piso 1594 · izq 390 · der 668 | y 16 % | 20 | 2 % | ARRIBA del pelo | no
c1088–c1088 36.27–36.30 | LPORQUEFUNCIONA？ANALUZANDO | techo 466 · piso 1426 · izq 183 · der 675 | y 25 % | 27 | 21 % | ARRIBA del pelo | no
c1088–c1088 36.27–36.30 | WISTAS | techo 495 · piso 1406 · izq 186 · der 840 | y 26 % | 20 | 5 % | ARRIBA del pelo | no
c1088–c1088 36.27–36.30 | 0,2M0% | techo 510 · piso 1368 · izq 183 · der 777 | y 28 % | 42 | 11 % | ARRIBA del pelo | no
c1088–c1115 36.27–37.20 | INSTAGRAN | techo 530 · piso 1361 · izq 578 · der 428 | y 28 % | 28 | 7 % | pelo/frente | no
c1089–c1090 36.30–36.37 | ITREELSMAKER | techo 228 · piso 1671 · izq 573 · der 408 | y 12 % | 21 | 9 % | ARRIBA del pelo | no
c1089–c1090 36.30–36.37 | EMBEDDED CAPTIONS | techo 228 · piso 1669 · izq 662 · der 302 | y 12 % | 23 | 11 % | ARRIBA del pelo | no
c1089–c1092 36.30–36.43 | 3.9K | techo 358 · piso 1538 · izq 384 · der 662 | y 19 % | 24 | 3 % | ARRIBA del pelo | no
c1089–c1130 36.30–37.70 | EPOR QUE FUNCIONA? | techo 421 · piso 1474 · izq 183 · der 760 | y 23 % | 26 | 13 % | ARRIBA del pelo | no
c1089–c1089 36.30–36.33 | AMALZANBO | techo 441 · piso 1450 · izq 308 · der 676 | y 24 % | 28 | 9 % | ARRIBA del pelo | no
c1089–c1139 36.30–38.00 | VISTAS | techo 448 · piso 1453 · izq 184 · der 850 | y 24 % | 20 | 4 % | ARRIBA del pelo | no
c1089–c1093 36.30–36.47 | 0,9M42% | techo 442 · piso 1431 · izq 182 · der 762 | y 24 % | 46 | 13 % | ARRIBA del pelo | no | entra armándose (letra por letra / por partes) en 0.13 s (entero desde 36.43) · lecturas a medio armar: 0,4M 0% · 0,6M0% · 0,7M0% · 0,8M24%
c1091–c1103 36.37–36.80 | AMALIZANDO | techo 412 · piso 1479 · izq 310 · der 679 | y 22 % | 28 | 8 % | ARRIBA del pelo | no
c1091–c1091 36.37–36.40 | ESTARNNI | techo 534 · piso 1368 · izq 588 · der 430 | y 28 % | 18 | 6 % | pelo/frente | no
c1093–c1097 36.43–36.60 | 4,9K | techo 357 · piso 1539 · izq 386 · der 663 | y 19 % | 24 | 3 % | ARRIBA del pelo | no
c1093–c1094 36.43–36.50 | LPOR QUEFUNCIONA？AMALIZANDO | techo 400 · piso 1491 · izq 182 · der 676 | y 22 % | 28 | 21 % | ARRIBA del pelo | no
c1094–c1094 36.47–36.50 | 154% | techo 447 · piso 1436 · izq 236 · der 764 | y 24 % | 38 | 8 % | ARRIBA del pelo | no
c1094–c1102 36.47–36.77 | 1,2M77% | techo 458 · piso 1420 · izq 183 · der 764 | y 25 % | 42 | 12 % | ARRIBA del pelo | no | entra armándose (letra por letra / por partes) en 0.23 s (entero desde 36.70) · lecturas a medio armar: 1,0M · 1,1M · 1,1M70% · 1,1M 73% · 1,1M75% · 1,1M76%
c1095–c1096 36.50–36.57 | 67% | techo 452 · piso 1434 · izq 255 · der 768 | y 24 % | 34 | 5 % | ARRIBA del pelo | no
c1098–c1098 36.60–36.63 | 47K | techo 250 · piso 1640 · izq 388 · der 666 | y 14 % | 30 | 2 % | ARRIBA del pelo | no
c1099–c1103 36.63–36.80 | 5,8K | techo 357 · piso 1539 · izq 386 · der 663 | y 19 % | 24 | 3 % | ARRIBA del pelo | no
c1099–c1134 36.63–37.83 | ANALIZANDO | techo 422 · piso 1478 · izq 321 · der 678 | y 22 % | 21 | 8 % | ARRIBA del pelo | no
c1103–c1140 36.77–38.03 | 1,2M78% | techo 462 · piso 1416 · izq 182 · der 766 | y 25 % | 42 | 12 % | ARRIBA del pelo | no
c1104–c1107 36.80–36.93 | 6,8K | techo 358 · piso 1538 · izq 386 · der 663 | y 19 % | 24 | 3 % | ARRIBA del pelo | no
c1104–c1130 36.80–37.70 | INSTAGRAM | techo 531 · piso 1362 · izq 575 · der 431 | y 28 % | 26 | 7 % | ARRIBA del pelo | DICHO
c1105–c1106 36.83–36.90 | A | techo 327 · piso 1551 · izq 378 · der 660 | y 18 % | 41 | 4 % | ARRIBA del pelo | —
c1108–c1108 36.93–36.97 | ITREELSMAKEREMBEDDEDCAPTINS | techo 226 · piso 1668 · izq 572 · der 300 | y 12 % | 26 | 19 % | ARRIBA del pelo | no
c1108–c1112 36.93–37.10 | 7,6K | techo 360 · piso 1536 · izq 386 · der 663 | y 19 % | 24 | 3 % | ARRIBA del pelo | no
c1109–c1110 36.97–37.03 | 7,4K | techo 360 · piso 1538 · izq 386 · der 663 | y 19 % | 22 | 3 % | ARRIBA del pelo | no
c1110–c1110 37.00–37.03 | Q | techo 248 · piso 1584 · izq 384 · der 660 | y 15 % | 88 | 3 % | ARRIBA del pelo | —
c1111–c1111 37.03–37.07 | S3K | techo 252 · piso 1641 · izq 387 · der 666 | y 14 % | 27 | 2 % | ARRIBA del pelo | no
c1112–c1117 37.07–37.27 | 76K | techo 256 · piso 1646 · izq 390 · der 668 | y 14 % | 18 | 2 % | ARRIBA del pelo | no
c1113–c1118 37.10–37.30 | 8,0K | techo 362 · piso 1534 · izq 386 · der 663 | y 19 % | 24 | 3 % | ARRIBA del pelo | no
c1114–c1119 37.13–37.33 | 8,2K | techo 362 · piso 1535 · izq 386 · der 663 | y 19 % | 23 | 3 % | ARRIBA del pelo | no
c1115–c1123 37.17–37.47 | 8,4K | techo 362 · piso 1534 · izq 386 · der 663 | y 19 % | 24 | 3 % | ARRIBA del pelo | no
c1116–c1116 37.20–37.23 | 77K | techo 256 · piso 1646 · izq 390 · der 668 | y 14 % | 18 | 2 % | ARRIBA del pelo | no
c1118–c1121 37.27–37.40 | 84K | techo 255 · piso 1640 · izq 387 · der 668 | y 14 % | 25 | 2 % | ARRIBA del pelo | no
c1119–c1140 37.30–38.03 | SVISIA | techo 447 · piso 1453 · izq 184 · der 850 | y 24 % | 20 | 4 % | ARRIBA del pelo | no
c1124–c1140 37.47–38.03 | 9.4K | techo 363 · piso 1533 · izq 385 · der 664 | y 20 % | 24 | 3 % | ARRIBA del pelo | no
c1128–c1128 37.60–37.63 | A | techo 330 · piso 1550 · izq 378 · der 662 | y 18 % | 40 | 4 % | ARRIBA del pelo | —
c1131–c1132 37.70–37.77 | LPOR QUE FUNCIONA? | techo 418 · piso 1473 · izq 182 · der 762 | y 23 % | 28 | 13 % | ARRIBA del pelo | no
c1131–c1135 37.70–37.87 | UGTAGRAM | techo 489 · piso 1389 · izq 570 · der 368 | y 27 % | 42 | 13 % | ARRIBA del pelo | no
c1135–c1140 37.83–38.03 | ALALIZANDO | techo 422 · piso 1478 · izq 334 · der 680 | y 22 % | 21 | 6 % | ARRIBA del pelo | no
c1136–c1136 37.87–37.90 | NICTAGRAM | techo 489 · piso 1389 · izq 572 · der 368 | y 27 % | 42 | 13 % | ARRIBA del pelo | no
c1137–c1137 37.90–37.93 | NSTAGRAM | techo 489 · piso 1389 · izq 568 · der 368 | y 27 % | 42 | 13 % | ARRIBA del pelo | no
c1138–c1265 37.93–42.20 | TU PROMPT | techo 219 · piso 1671 · izq 214 · der 781 | y 12 % | 30 | 8 % | ARRIBA del pelo | parcial
c1138–c1138 37.93–37.97 | WSTAGRAM | techo 489 · piso 1389 · izq 567 · der 368 | y 27 % | 42 | 13 % | ARRIBA del pelo | no
c1139–c1139 37.97–38.00 | POR QUE FUNCIONA? | techo 418 · piso 1473 · izq 180 · der 762 | y 23 % | 28 | 13 % | ARRIBA del pelo | parcial
c1140–c1140 38.00–38.03 | CPORQUEFUNCIONA? | techo 418 · piso 1473 · izq 178 · der 764 | y 23 % | 28 | 13 % | ARRIBA del pelo | no
c1141–c1141 38.03–38.07 | USTAGRAM | techo 489 · piso 1389 · izq 568 · der 368 | y 27 % | 42 | 13 % | ARRIBA del pelo | no
c1142–c1150 38.07–38.37 | INSTALAMISSI | techo 270 · piso 1620 · izq 192 · der 768 | y 15 % | 30 | 11 % | ARRIBA del pelo | no
c1142–c1142 38.07–38.10 | STAGRAM | techo 489 · piso 1388 · izq 578 · der 368 | y 27 % | 44 | 12 % | ARRIBA del pelo | no
c1143–c1156 38.10–38.57 | TAGRAM | techo 495 · piso 1390 · izq 619 · der 370 | y 27 % | 34 | 8 % | pelo/frente | no
c1151–c1265 38.37–42.20 | INSTALA MIS SKILLS | techo 258 · piso 1629 · izq 192 · der 729 | y 14 % | 33 | 15 % | ARRIBA del pelo | no
c1157–c1265 38.57–42.20 | MEDIA USE | techo 417 · piso 1476 · izq 574 · der 439 | y 22 % | 27 | 6 % | ARRIBA del pelo | no
c1159–c1159 38.63–38.67 | ITREELSMAKEREMBEDDEDCAPTINS | techo 212 · piso 1683 · izq 572 · der 302 | y 12 % | 26 | 19 % | ARRIBA del pelo | no
c1159–c1265 38.63–42.20 | DEVIDEOI | techo 284 · piso 1604 · izq 190 · der 807 | y 16 % | 33 | 8 % | ARRIBA del pelo | no
c1165–c1210 38.83–40.37 | 品 | techo 329 · piso 1573 · izq 524 · der 530 | y 18 % | 18 | 2 % | ARRIBA del pelo | —
c1166–c1172 38.87–39.10 | 8 | techo 326 · piso 1571 · izq 523 · der 529 | y 18 % | 22 | 3 % | ARRIBA del pelo | —
c1167–c1185 38.90–39.53 | INSTASRAM | techo 490 · piso 1400 · izq 556 · der 424 | y 26 % | 30 | 9 % | pelo/frente | no
c1171–c1171 39.03–39.07 | V | techo 255 · piso 1653 · izq 531 · der 537 | y 14 % | 12 | 1 % | ARRIBA del pelo | —
c1172–c1198 39.07–39.97 | INSTALANDO | techo 328 · piso 1568 · izq 184 · der 818 | y 18 % | 24 | 7 % | ARRIBA del pelo | no
c1172–c1265 39.07–42.20 | IT REELSMAKER | techo 364 · piso 1526 · izq 184 · der 768 | y 20 % | 30 | 12 % | ARRIBA del pelo | no
c1173–c1173 39.10–39.13 | FMBEDOED CAPTIONS | techo 398 · piso 1497 · izq 202 · der 736 | y 21 % | 26 | 13 % | ARRIBA del pelo | no
c1174–c1174 39.13–39.17 | 3% | techo 333 · piso 1569 · izq 376 · der 682 | y 18 % | 18 | 2 % | ARRIBA del pelo | —
c1174–c1265 39.13–42.20 | EMBEDDED CAPTIONS | techo 390 · piso 1497 · izq 183 · der 736 | y 21 % | 33 | 15 % | ARRIBA del pelo | no
c1174–c1265 39.13–42.20 | REMOTION | techo 423 · piso 1472 · izq 184 · der 802 | y 23 % | 26 | 9 % | ARRIBA del pelo | no
c1175–c1176 39.17–39.23 | 9% | techo 333 · piso 1568 · izq 375 · der 683 | y 18 % | 19 | 2 % | ARRIBA del pelo | —
c1175–c1265 39.17–42.20 | HYPERFRAMES | techo 448 · piso 1443 · izq 182 · der 777 | y 24 % | 28 | 11 % | ARRIBA del pelo | no
c1175–c1175 39.17–39.20 | 口 | techo 477 · piso 1424 · izq 526 · der 530 | y 25 % | 20 | 2 % | pelo/frente | —
c1177–c1177 39.23–39.27 | 14% | techo 330 · piso 1566 · izq 370 · der 681 | y 18 % | 24 | 3 % | ARRIBA del pelo | no
c1177–c1265 39.23–42.20 | MEDIA USE | techo 472 · piso 1418 · izq 182 · der 801 | y 25 % | 30 | 9 % | ARRIBA del pelo | no
c1178–c1179 39.27–39.33 | 21% | techo 332 · piso 1564 · izq 369 · der 681 | y 18 % | 24 | 3 % | ARRIBA del pelo | no
c1180–c1180 39.33–39.37 | 39% | techo 332 · piso 1564 · izq 369 · der 681 | y 18 % | 24 | 3 % | ARRIBA del pelo | no
c1181–c1181 39.37–39.40 | 43% | techo 332 · piso 1564 · izq 370 · der 681 | y 18 % | 24 | 3 % | ARRIBA del pelo | no
c1182–c1183 39.40–39.47 | 55% | techo 332 · piso 1564 · izq 369 · der 681 | y 18 % | 24 | 3 % | ARRIBA del pelo | no
c1184–c1184 39.47–39.50 | 65% | techo 332 · piso 1564 · izq 369 · der 681 | y 18 % | 24 | 3 % | ARRIBA del pelo | no
c1185–c1187 39.50–39.60 | S | techo 264 · piso 1628 · izq 192 · der 729 | y 14 % | 28 | 15 % | ARRIBA del pelo | —
c1185–c1186 39.50–39.57 | 76% | techo 330 · piso 1568 · izq 369 · der 680 | y 18 % | 22 | 3 % | ARRIBA del pelo | no
c1186–c1211 39.53–40.40 | INSTAGRAM | techo 494 · piso 1402 · izq 574 · der 435 | y 26 % | 24 | 7 % | ARRIBA del pelo | no
c1186–c1195 39.53–39.87 | 米 | techo 550 · piso 1342 · izq 526 · der 526 | y 29 % | 27 | 3 % | pelo/frente | —
c1187–c1195 39.57–39.87 | 98% | techo 331 · piso 1567 · izq 369 · der 681 | y 18 % | 22 | 3 % | ARRIBA del pelo | no
c1188–c1189 39.60–39.67 | 85% | techo 330 · piso 1568 · izq 369 · der 681 | y 18 % | 22 | 3 % | ARRIBA del pelo | no
c1191–c1191 39.70–39.73 | PD | techo 537 · piso 1366 · izq 576 · der 477 | y 28 % | 16 | 2 % | pelo/frente | no
c1194–c1196 39.80–39.90 | 99% | techo 330 · piso 1566 · izq 369 · der 681 | y 18 % | 24 | 3 % | ARRIBA del pelo | no
c1197–c1265 39.90–42.20 | 100% | techo 330 · piso 1568 · izq 363 · der 681 | y 18 % | 22 | 3 % | ARRIBA del pelo | no
c1199–c1265 39.97–42.20 | iLISTO! | techo 327 · piso 1568 · izq 182 · der 844 | y 18 % | 26 | 5 % | ARRIBA del pelo | no
c1200–c1265 40.00–42.20 | EMBEDDED CAPTIONS | techo 189 · piso 1707 · izq 663 · der 298 | y 10 % | 24 | 11 % | ARRIBA del pelo | no
c1200–c1265 40.00–42.20 | ITREELSMAKER | techo 188 · piso 1704 · izq 568 · der 416 | y 11 % | 28 | 9 % | ARRIBA del pelo | no
c1204–c1204 40.13–40.17 | DOYTVLSHI | techo 152 · piso 1728 · izq 249 · der 734 | y 9 % | 40 | 9 % | ARRIBA del pelo | no
c1204–c1265 40.13–42.20 | 崇 | techo 225 · piso 1677 · izq 194 · der 864 | y 12 % | 18 | 2 % | ARRIBA del pelo | —
c1205–c1205 40.17–40.20 | JNSTALADO | techo 152 · piso 1730 · izq 232 · der 722 | y 9 % | 39 | 12 % | ARRIBA del pelo | no
c1206–c1265 40.20–42.20 | INSTALADO | techo 152 · piso 1731 · izq 244 · der 710 | y 9 % | 38 | 12 % | ARRIBA del pelo | no
c1212–c1212 40.40–40.43 | INSTASDAM | techo 495 · piso 1406 · izq 578 · der 438 | y 26 % | 20 | 6 % | ARRIBA del pelo | no
c1267–c1267 42.23–42.27 | 7 | techo 675 · piso 1180 · izq 946 · der 46 | y 37 % | 64 | 8 % | al lado de la cara | —
c1272–c1272 42.40–42.43 | #FF7268 | techo 294 · piso 1551 · izq 66 · der 922 | y 17 % | 75 | 8 % | ARRIBA del pelo | no
c1273–c1273 42.43–42.47 | #FFE3DF | techo 68 · piso 1782 · izq 346 · der 644 | y 5 % | 70 | 8 % | ARRIBA del pelo | no
c1273–c1334 42.43–44.50 | #FF7268 | techo 418 · piso 1454 · izq 193 · der 805 | y 23 % | 48 | 8 % | ARRIBA del pelo | no
c1274–c1274 42.47–42.50 | #FFE3DF | techo 176 · piso 1683 · izq 352 · der 642 | y 11 % | 62 | 8 % | ARRIBA del pelo | no
c1275–c1275 42.50–42.53 | #1B15 | techo 117 · piso 1749 · izq 1018 · der 2 | y 8 % | 54 | 6 % | ARRIBA del pelo | no
c1275–c1275 42.50–42.53 | #FFE3DF | techo 276 · piso 1588 · izq 357 · der 638 | y 16 % | 56 | 8 % | ARRIBA del pelo | no
c1276–c1276 42.53–42.57 | #1B1517 | techo 166 · piso 1696 · izq 933 · der 60 | y 10 % | 57 | 8 % | ARRIBA del pelo | no
c1276–c1276 42.53–42.57 | #FFE3DF | techo 363 · piso 1506 · izq 363 · der 633 | y 20 % | 51 | 8 % | ARRIBA del pelo | no
c1277–c1277 42.57–42.60 | #1B1517 | techo 232 · piso 1632 · izq 832 · der 160 | y 14 % | 56 | 8 % | ARRIBA del pelo | no
c1277–c1335 42.57–44.53 | #FFE3DF | techo 432 · piso 1448 · izq 339 · der 663 | y 24 % | 40 | 7 % | ARRIBA del pelo | no
c1278–c1278 42.60–42.63 | #1B1517 | techo 300 · piso 1574 · izq 734 · der 262 | y 17 % | 46 | 8 % | ARRIBA del pelo | no
c1279–c1337 42.63–44.60 | #1B1517 | techo 422 · piso 1459 · izq 484 · der 514 | y 23 % | 39 | 8 % | ARRIBA del pelo | no
c1279–c1280 42.63–42.70 | PAS03 | techo 768 · piso 1062 · izq 44 · der 846 | y 42 % | 90 | 18 % | al lado de la cara | no
c1281–c1707 42.70–56.93 | PASO3 | techo 706 · piso 1130 · izq 20 · der 872 | y 39 % | 84 | 18 % | al lado de la cara | no
c1282–c1282 42.73–42.77 | #1B15 | techo 447 · piso 1432 · izq 510 · der 490 | y 24 % | 40 | 7 % | ARRIBA del pelo | no
c1284–c1284 42.80–42.83 | #E8574D | techo 591 · piso 1264 · izq 978 · der 14 | y 32 % | 64 | 8 % | pelo/frente | no
c1285–c1339 42.83–44.67 | #FFA49C | techo 413 · piso 1474 · izq 631 · der 371 | y 22 % | 33 | 7 % | ARRIBA del pelo | no
c1285–c1285 42.83–42.87 | #E8574D | techo 534 · piso 1332 · izq 891 · der 104 | y 29 % | 54 | 8 % | pelo/frente | no
c1286–c1286 42.87–42.90 | #E85740 | techo 489 · piso 1384 · izq 825 · der 171 | y 27 % | 46 | 8 % | pelo/frente | no
c1287–c1340 42.90–44.70 | #E8574D | techo 421 · piso 1457 · izq 771 · der 225 | y 23 % | 42 | 8 % | ARRIBA del pelo | no
c1292–c1292 43.07–43.10 | ncrIuIc TH | techo 182 · piso 1701 · izq 288 · der 502 | y 10 % | 38 | 27 % | ARRIBA del pelo | no
c1293–c1331 43.10–44.40 | DEFINE TU ESTILO | techo 98 · piso 1749 · izq 290 · der 285 | y 7 % | 74 | 47 % | ARRIBA del pelo | parcial
c1293–c1293 43.10–43.13 | #FEA40O | techo 494 · piso 1394 · izq 612 · der 399 | y 27 % | 33 | 6 % | ARRIBA del pelo | no
c1297–c1297 43.23–43.27 | HEE | techo 506 · piso 1400 · izq 614 · der 436 | y 27 % | 15 | 3 % | pelo/frente | no
c1298–c1298 43.27–43.30 | ESTILO | techo 141 · piso 1696 · izq 596 · der 282 | y 9 % | 82 | 19 % | ARRIBA del pelo | DICHO
c1305–c1306 43.50–43.57 | #EFA40C | techo 496 · piso 1389 · izq 606 · der 399 | y 27 % | 34 | 7 % | pelo/frente | no
c1307–c1308 43.57–43.63 | #FEAAOS | techo 496 · piso 1388 · izq 606 · der 398 | y 27 % | 36 | 7 % | pelo/frente | no
c1309–c1309 43.63–43.67 | #EFA49C | techo 495 · piso 1386 · izq 604 · der 394 | y 27 % | 39 | 8 % | pelo/frente | no
c1311–c1311 43.70–43.73 | #FEA49C | techo 495 · piso 1382 · izq 603 · der 393 | y 27 % | 44 | 8 % | pelo/frente | no
c1312–c1312 43.73–43.77 | #FA49C | techo 495 · piso 1382 · izq 603 · der 393 | y 27 % | 44 | 8 % | pelo/frente | no
c1332–c1332 44.40–44.43 | DEFINETU | techo 92 · piso 1754 · izq 285 · der 490 | y 7 % | 75 | 28 % | ARRIBA del pelo | no
c1335–c1384 44.50–46.17 | VIDEOS QUE TE INSPIRAN | techo 63 · piso 1768 · izq 227 · der 223 | y 6 % | 88 | 58 % | ARRIBA del pelo | parcial | entra armándose (letra por letra / por partes) en 0.23 s (entero desde 44.73) · lecturas a medio armar: VinEnS nuE TE · VIDEOS OUE TE · VIDEOS QUE TE
c1335–c1335 44.50–44.53 | FF7288 | techo 400 · piso 1494 · izq 207 · der 814 | y 22 % | 26 | 5 % | ARRIBA del pelo | no
c1336–c1336 44.53–44.57 | #FFE30F | techo 417 · piso 1478 · izq 350 · der 670 | y 22 % | 26 | 6 % | ARRIBA del pelo | no
c1338–c1338 44.60–44.63 | 81517 | techo 404 · piso 1496 · izq 500 · der 525 | y 22 % | 21 | 5 % | ARRIBA del pelo | no
c1341–c1341 44.70–44.73 | INSPIRAN | techo 116 · piso 1738 · izq 614 · der 225 | y 8 % | 66 | 22 % | ARRIBA del pelo | no
c1341–c1341 44.70–44.73 | #E85740 | techo 404 · piso 1496 · izq 786 · der 236 | y 22 % | 21 | 5 % | ARRIBA del pelo | no
c1382–c1383 46.07–46.13 | HACERENCAPCUT | techo 556 · piso 1310 · izq 68 · der 866 | y 30 % | 54 | 14 % | pelo/frente | no
c1382–c1387 46.07–46.27 | EN INSTAGRAM? | techo 562 · piso 1312 · izq 272 · der 668 | y 30 % | 45 | 13 % | pelo/frente | no
c1382–c1382 46.07–46.10 | COSASOUEPUEDES | techo 567 · piso 1300 · izq 75 · der 878 | y 31 % | 52 | 12 % | pelo/frente | no
c1382–c1392 46.07–46.43 | AATE SOLO | techo 577 · piso 1303 · izq 721 · der 268 | y 31 % | 40 | 8 % | pelo/frente | no
c1382–c1395 46.07–46.53 | ESTE332026 | techo 577 · piso 1294 · izq 899 · der 71 | y 31 % | 50 | 10 % | pelo/frente | no
c1383–c1383 46.10–46.13 | COSAS QUEPUEDES | techo 537 · piso 1330 · izq 75 · der 874 | y 29 % | 52 | 12 % | pelo/frente | no
c1383–c1395 46.10–46.53 | ARTE SOLO | techo 544 · piso 1335 · izq 719 · der 269 | y 29 % | 40 | 8 % | pelo/frente | no
c1384–c1384 46.13–46.17 | COSASQUEPUEDES | techo 472 · piso 1400 · izq 78 · der 872 | y 26 % | 48 | 12 % | ARRIBA del pelo | no
c1384–c1384 46.13–46.17 | HACER ENCAPCUT | techo 492 · piso 1378 · izq 69 · der 860 | y 27 % | 50 | 14 % | ARRIBA del pelo | no
c1384–c1384 46.13–46.17 | AGRAM? | techo 602 · piso 1298 · izq 339 · der 675 | y 32 % | 21 | 6 % | pelo/frente | no
c1385–c1385 46.17–46.20 | COSAS QUEPUEDES | techo 398 · piso 1482 · izq 84 · der 870 | y 22 % | 40 | 12 % | ARRIBA del pelo | no
c1385–c1385 46.17–46.20 | HACER EN.CAPCUT | techo 417 · piso 1460 · izq 74 · der 861 | y 23 % | 44 | 13 % | ARRIBA del pelo | no
c1386–c1386 46.20–46.23 | COSASQUEPUEDES | techo 326 · piso 1557 · izq 87 · der 866 | y 18 % | 38 | 12 % | ARRIBA del pelo | no
c1386–c1386 46.20–46.23 | HACER EN.CAPCUT | techo 344 · piso 1534 · izq 75 · der 856 | y 19 % | 42 | 14 % | ARRIBA del pelo | no
c1387–c1387 46.23–46.27 | COSAS QUE PUEDES | techo 267 · piso 1623 · izq 92 · der 864 | y 15 % | 30 | 12 % | ARRIBA del pelo | no
c1387–c1387 46.23–46.27 | HACER EN CAPCUT | techo 285 · piso 1599 · izq 80 · der 850 | y 16 % | 36 | 14 % | ARRIBA del pelo | no
c1388–c1442 46.27–48.10 | COSAS QUE PUEDES | techo 134 · piso 1760 · izq 151 · der 808 | y 8 % | 26 | 11 % | ARRIBA del pelo | parcial
c1388–c1441 46.27–48.07 | HACER EN.CAPCUT | techo 146 · piso 1745 · izq 111 · der 820 | y 8 % | 28 | 14 % | ARRIBA del pelo | no
c1388–c1388 46.27–46.30 | ENINSTAGRAM? | techo 496 · piso 1380 · izq 273 · der 668 | y 27 % | 44 | 13 % | pelo/frente | no
c1389–c1389 46.30–46.33 | EN INSTAGRAM? | techo 424 · piso 1461 · izq 276 · der 669 | y 23 % | 34 | 12 % | ARRIBA del pelo | no
c1389–c1391 46.30–46.40 | ATE SOLO | techo 582 · piso 1306 · izq 731 · der 271 | y 31 % | 32 | 7 % | pelo/frente | no
c1390–c1390 46.33–46.37 | AGRAM? | techo 356 · piso 1544 · izq 346 · der 670 | y 19 % | 21 | 6 % | ARRIBA del pelo | no
c1391–c1391 46.37–46.40 | COSASQOUEPUEDES | techo 160 · piso 1730 · izq 98 · der 856 | y 9 % | 30 | 12 % | ARRIBA del pelo | no
c1391–c1391 46.37–46.40 | EN INSTAGRAM? | techo 286 · piso 1599 · izq 278 · der 664 | y 16 % | 34 | 13 % | ARRIBA del pelo | no
c1392–c1446 46.40–48.23 | EN INSTAGRAM? | techo 174 · piso 1718 · izq 321 · der 621 | y 10 % | 28 | 13 % | ARRIBA del pelo | no
c1393–c1393 46.43–46.47 | TAATE SOLO | techo 578 · piso 1304 · izq 717 · der 268 | y 31 % | 39 | 9 % | pelo/frente | no
c1394–c1403 46.47–46.80 | EN INSTAGRAM? | techo 198 · piso 1694 · izq 280 · der 662 | y 11 % | 28 | 13 % | ARRIBA del pelo | no
c1394–c1394 46.47–46.50 | SABIAS | techo 450 · piso 1450 · izq 496 · der 534 | y 24 % | 20 | 5 % | ARRIBA del pelo | no
c1394–c1394 46.47–46.50 | IATE SOLO | techo 579 · piso 1305 · izq 724 · der 270 | y 31 % | 36 | 8 % | pelo/frente | no
c1396–c1446 46.53–48.23 | SABIAS | techo 248 · piso 1652 · izq 494 · der 536 | y 13 % | 21 | 5 % | ARRIBA del pelo | no
c1396–c1396 46.53–46.57 | GRABARTE SOLO | techo 478 · piso 1402 · izq 676 · der 273 | y 26 % | 39 | 12 % | ARRIBA del pelo | no
c1398–c1406 46.60–46.90 | TU PROPIA | techo 80 · piso 1780 · izq 343 · der 521 | y 6 % | 60 | 20 % | ARRIBA del pelo | parcial | entra animado en 0.07 s (entero desde 46.67) · lecturas a medio armar: TURDODIA · TU PRNPIA
c1398–c1398 46.60–46.63 | BARTESOLO | techo 336 · piso 1558 · izq 700 · der 278 | y 18 % | 26 | 9 % | ARRIBA del pelo | no
c1399–c1399 46.63–46.67 | GRABARTE SOLO | techo 267 · piso 1620 · izq 670 · der 278 | y 15 % | 33 | 12 % | ARRIBA del pelo | no
c1400–c1448 46.67–48.30 | GRABARTE SOLO | techo 133 · piso 1757 · izq 665 · der 280 | y 8 % | 30 | 12 % | ARRIBA del pelo | no
c1402–c1410 46.73–47.03 | GRABARTE SOLO | techo 177 · piso 1712 · izq 664 · der 279 | y 10 % | 32 | 13 % | ARRIBA del pelo | no
c1402–c1402 46.73–46.77 | STE032020 | techo 333 · piso 1551 · izq 900 · der 84 | y 18 % | 36 | 9 % | ARRIBA del pelo | no
c1404–c1404 46.80–46.83 | SABIA | techo 288 · piso 1611 · izq 498 · der 546 | y 16 % | 21 | 3 % | ARRIBA del pelo | no
c1405–c1405 46.83–46.87 | FSENCIA | techo 99 · piso 1766 · izq 568 · der 338 | y 7 % | 56 | 16 % | ARRIBA del pelo | no
c1406–c1406 46.87–46.90 | ESENCIA | techo 87 · piso 1768 · izq 558 · der 339 | y 6 % | 64 | 17 % | ARRIBA del pelo | DICHO
c1407–c1435 46.90–47.87 | TU PROPIA ESENCIA | techo 66 · piso 1796 · izq 341 · der 340 | y 5 % | 58 | 37 % | ARRIBA del pelo | DICHO
c1412–c1412 47.07–47.10 | ABIA | techo 300 · piso 1604 · izq 501 · der 543 | y 16 % | 16 | 3 % | ARRIBA del pelo | no
c1413–c1423 47.10–47.47 | TESOLO | techo 184 · piso 1710 · izq 732 · der 284 | y 10 % | 26 | 6 % | ARRIBA del pelo | no
c1424–c1429 47.47–47.67 | ELSOLD | techo 190 · piso 1713 · izq 742 · der 286 | y 10 % | 16 | 5 % | ARRIBA del pelo | no
c1427–c1428 47.57–47.63 | ARTE SOLO | techo 184 · piso 1707 · izq 708 · der 282 | y 10 % | 28 | 8 % | ARRIBA del pelo | no
c1434–c1434 47.80–47.83 | TU PROPIA | techo 76 · piso 1794 · izq 342 · der 518 | y 5 % | 50 | 20 % | ARRIBA del pelo | parcial
c1434–c1434 47.80–47.83 | ESENCIA | techo 76 · piso 1792 · izq 560 · der 342 | y 5 % | 51 | 17 % | ARRIBA del pelo | DICHO
c1436–c1456 47.87–48.57 | MI | techo 513 · piso 1359 · izq 441 · der 585 | y 28 % | 49 | 5 % | pelo/frente | no
c1439–c1445 47.97–48.20 | MIES | techo 495 · piso 1367 · izq 441 · der 519 | y 27 % | 58 | 11 % | pelo/frente | no
c1441–c1706 48.03–56.90 | MI ESTILO | techo 410 · piso 1478 · izq 177 · der 822 | y 22 % | 32 | 8 % | ARRIBA del pelo | no
c1442–c1442 48.07–48.10 | HACER ENCAPC | techo 148 · piso 1743 · izq 148 · der 818 | y 8 % | 28 | 11 % | ARRIBA del pelo | no
c1443–c1443 48.10–48.13 | COSASDME | techo 156 · piso 1749 · izq 208 · der 818 | y 9 % | 15 | 5 % | ARRIBA del pelo | no
c1449–c1451 48.30–48.40 | RABARTE SOLO | techo 146 · piso 1746 · izq 653 · der 313 | y 8 % | 28 | 11 % | ARRIBA del pelo | no
c1455–c1455 48.50–48.53 | M | techo 522 · piso 1371 · izq 450 · der 602 | y 28 % | 27 | 3 % | pelo/frente | —
c1460–c1460 48.67–48.70 | MIESTULG | techo 500 · piso 1353 · izq 430 · der 447 | y 28 % | 68 | 19 % | pelo/frente | no
c1466–c1553 48.87–51.80 | CON SOLO | techo 160 · piso 1707 · izq 612 · der 284 | y 10 % | 52 | 17 % | ARRIBA del pelo | no
c1495–c1495 49.83–49.87 | C IMACENES | techo 274 · piso 1576 · izq 576 · der 82 | y 16 % | 69 | 39 % | ARRIBA del pelo | no
c1496–c1552 49.87–51.77 | 5IMAGENES | techo 225 · piso 1602 · izq 595 · der 55 | y 14 % | 93 | 40 % | ARRIBA del pelo | no
c1497–c1555 49.90–51.87 | 5 | techo 272 · piso 1598 · izq 344 · der 702 | y 15 % | 51 | 3 % | ARRIBA del pelo | —
c1507–c1551 50.23–51.73 | DE REFERENCIA | techo 338 · piso 1531 · izq 581 · der 211 | y 19 % | 51 | 27 % | ARRIBA del pelo | no
c1517–c1550 50.57–51.70 | TIENES DE SOBRA | techo 400 · piso 1470 · izq 577 · der 182 | y 22 % | 50 | 30 % | ARRIBA del pelo | parcial | entra animado en 0.07 s (entero desde 50.63) · lecturas a medio armar: TIENEONECNDDA · TIENES DE SORRA
c1532–c1532 51.07–51.10 | SS | techo 494 · piso 1402 · izq 574 · der 360 | y 26 % | 24 | 13 % | ARRIBA del pelo | no
c1533–c1550 51.10–51.70 | NI MAS NI MENOS O | techo 485 · piso 1400 · izq 585 · der 267 | y 26 % | 34 | 21 % | ARRIBA del pelo | DICHO
c1550–c1550 51.67–51.70 | iQU | techo 598 · piso 1269 · izq 356 · der 615 | y 33 % | 52 | 10 % | pelo/frente | no
c1551–c1551 51.70–51.73 | TIFNES DE SORRA | techo 400 · piso 1480 · izq 579 · der 174 | y 22 % | 39 | 30 % | ARRIBA del pelo | no
c1551–c1551 51.70–51.73 | NUEVO CHAT | techo 441 · piso 1455 · izq 502 · der 504 | y 24 % | 24 | 7 % | ARRIBA del pelo | no
c1551–c1551 51.70–51.73 | GuuE EnItaMoS HOy? | techo 507 · piso 1346 · izq 386 · der 342 | y 28 % | 68 | 33 % | pelo/frente | no
c1552–c1552 51.73–51.77 | DE DErEDENOIA | techo 339 · piso 1556 · izq 592 · der 201 | y 18 % | 26 | 27 % | ARRIBA del pelo | no
c1552–c1552 51.73–51.77 | NUEVO CHAT | techo 368 · piso 1528 · izq 504 · der 502 | y 20 % | 24 | 7 % | ARRIBA del pelo | no
c1552–c1552 51.73–51.77 | EDITAMOSHOY? | techo 447 · piso 1430 · izq 484 · der 346 | y 24 % | 44 | 23 % | ARRIBA del pelo | no
c1553–c1553 51.77–51.80 | 5IMAGFNES | techo 219 · piso 1602 · izq 610 · der 38 | y 14 % | 99 | 40 % | ARRIBA del pelo | no
c1553–c1553 51.77–51.80 | NUEVO CHAT | techo 306 · piso 1590 · izq 502 · der 502 | y 17 % | 24 | 7 % | ARRIBA del pelo | no
c1553–c1553 51.77–51.80 | JE EDITAMOS HOY? | techo 375 · piso 1484 · izq 441 · der 344 | y 21 % | 62 | 27 % | ARRIBA del pelo | no
c1553–c1553 51.77–51.80 | ESCRIBE TU PROMP.. | techo 612 · piso 1274 · izq 165 · der 688 | y 33 % | 34 | 21 % | pelo/frente | no
c1554–c1705 51.80–56.87 | NUEVO CHAT | techo 149 · piso 1744 · izq 503 · der 502 | y 8 % | 27 | 7 % | ARRIBA del pelo | no
c1554–c1554 51.80–51.83 | EQUE EDITAMOS HOY? | techo 332 · piso 1538 · izq 400 · der 346 | y 19 % | 51 | 31 % | ARRIBA del pelo | no
c1554–c1554 51.80–51.83 | ESCRIBE TU PROMP.. | techo 562 · piso 1323 · izq 165 · der 687 | y 30 % | 34 | 21 % | pelo/frente | no
c1555–c1706 51.83–56.90 | &QUE EDITAMOS HOY? | techo 226 · piso 1641 · izq 386 · der 344 | y 13 % | 52 | 32 % | ARRIBA del pelo | parcial
c1555–c1626 51.83–54.23 | ESCRIBE TU PROMPT... | techo 470 · piso 1416 · izq 165 · der 687 | y 25 % | 34 | 21 % | ARRIBA del pelo | no
c1558–c1558 51.93–51.97 | ND | techo 338 · piso 1557 · izq 188 · der 802 | y 18 % | 26 | 8 % | ARRIBA del pelo | no
c1558–c1559 51.93–52.00 | MILESTILO | techo 388 · piso 1506 · izq 202 · der 808 | y 21 % | 26 | 6 % | ARRIBA del pelo | no
c1560–c1560 52.00–52.03 | MIESTLI | techo 394 · piso 1498 · izq 204 · der 814 | y 21 % | 27 | 6 % | ARRIBA del pelo | no
c1581–c1581 52.70–52.73 | CHDE TC VinEnG | techo 112 · piso 1766 · izq 237 · der 465 | y 7 % | 42 | 35 % | ARRIBA del pelo | no
c1582–c1626 52.73–54.23 | SUBE TUS ViDEOS EN BRUTO | techo 52 · piso 1801 · izq 238 · der 236 | y 4 % | 68 | 56 % | ARRIBA del pelo | DICHO
c1582–c1590 52.73–53.03 | SUELTA AQUI TUS VIDEOS EN BRUTO | techo 399 · piso 1491 · izq 474 · der 330 | y 22 % | 30 | 26 % | ARRIBA del pelo | parcial
c1584–c1584 52.80–52.83 | BRUTO_01.MPA4 | techo 573 · piso 1299 · izq 820 · der 154 | y 31 % | 48 | 10 % | pelo/frente | no
c1585–c1585 52.83–52.87 | BBUTOL_01.MP4 | techo 500 · piso 1383 · izq 633 · der 354 | y 27 % | 38 | 9 % | pelo/frente | no
c1586–c1586 52.87–52.90 | BBUTDL01.APA | techo 459 · piso 1428 · izq 504 · der 486 | y 25 % | 33 | 8 % | ARRIBA del pelo | no
c1587–c1587 52.90–52.93 | CA DnUTO | techo 120 · piso 1767 · izq 627 · der 237 | y 7 % | 33 | 20 % | ARRIBA del pelo | no
c1588–c1588 52.93–52.97 | EN BRUTO | techo 88 · piso 1762 · izq 622 · der 236 | y 6 % | 69 | 21 % | ARRIBA del pelo | parcial
c1588–c1603 52.93–53.47 | BRUTO_01.MP4 | techo 414 · piso 1480 · izq 320 · der 674 | y 22 % | 26 | 8 % | ARRIBA del pelo | no
c1588–c1588 52.93–52.97 | BRUTD.02.MP4 | techo 554 · piso 1312 · izq 884 · der 90 | y 30 % | 54 | 10 % | pelo/frente | no
c1589–c1589 52.97–53.00 | BRUTO_02.MP4 | techo 486 · piso 1390 · izq 714 · der 266 | y 26 % | 44 | 9 % | pelo/frente | no
c1590–c1590 53.00–53.03 | BRUTDL.02.MPA | techo 453 · piso 1434 · izq 600 · der 386 | y 24 % | 33 | 9 % | ARRIBA del pelo | no
c1591–c1592 53.03–53.10 | SUELTIAQUI | techo 392 · piso 1490 · izq 471 · der 502 | y 21 % | 39 | 10 % | ARRIBA del pelo | no
c1591–c1591 53.03–53.07 | TUSVINEOSENBRUTO | techo 399 · piso 1491 · izq 573 · der 328 | y 22 % | 30 | 17 % | ARRIBA del pelo | no
c1592–c1593 53.07–53.13 | UTUSVIDEOSENBRUTO | techo 394 · piso 1491 · izq 560 · der 330 | y 21 % | 34 | 18 % | ARRIBA del pelo | no
c1592–c1592 53.07–53.10 | BRUTBLO2.MPA | techo 428 · piso 1468 · izq 490 · der 507 | y 23 % | 24 | 8 % | ARRIBA del pelo | no
c1592–c1592 53.07–53.10 | BRUTD_03.MP4 | techo 536 · piso 1323 · izq 950 · der 22 | y 29 % | 62 | 10 % | pelo/frente | no
c1593–c1593 53.10–53.13 | SUPATAAO | techo 398 · piso 1492 · izq 470 · der 520 | y 21 % | 30 | 8 % | ARRIBA del pelo | no
c1593–c1593 53.10–53.13 | BRUTD.O3.MP4 | techo 476 · piso 1401 · izq 804 · der 180 | y 26 % | 44 | 9 % | ARRIBA del pelo | no
c1594–c1594 53.13–53.17 | MELTA | techo 398 · piso 1498 · izq 476 · der 549 | y 21 % | 24 | 5 % | ARRIBA del pelo | no
c1594–c1594 53.13–53.17 | QUI TUSVIDEOSEN | techo 398 · piso 1492 · izq 544 · der 384 | y 21 % | 30 | 14 % | ARRIBA del pelo | no
c1594–c1594 53.13–53.17 | BBUTO_03.MP4 | techo 448 · piso 1438 · izq 706 · der 285 | y 24 % | 33 | 8 % | ARRIBA del pelo | no
c1595–c1595 53.17–53.20 | AOUI TUSVI | techo 398 · piso 1491 · izq 537 · der 454 | y 22 % | 32 | 8 % | ARRIBA del pelo | no
c1600–c1608 53.33–53.63 | BRUTO_03.MP4 | techo 414 · piso 1480 · izq 560 · der 438 | y 22 % | 26 | 8 % | ARRIBA del pelo | no
c1607–c1645 53.57–54.87 | BBITO 01MPA | techo 412 · piso 1483 · izq 320 · der 676 | y 22 % | 26 | 8 % | ARRIBA del pelo | no
c1627–c1627 54.23–54.27 | nnOMnT | techo 120 · piso 1766 · izq 465 · der 432 | y 7 % | 34 | 17 % | ARRIBA del pelo | no
c1627–c1627 54.23–54.27 | ESCRIBE TU PROMP.. | techo 470 · piso 1416 · izq 165 · der 687 | y 25 % | 34 | 21 % | pelo/frente | no
c1628–c1679 54.27–56.00 | PROMPT | techo 74 · piso 1780 · izq 338 · der 551 | y 6 % | 66 | 18 % | ARRIBA del pelo | DICHO
c1629–c1637 54.30–54.60 | EDITAESTOSVIDEO | techo 468 · piso 1416 · izq 165 · der 716 | y 25 % | 36 | 18 % | pelo/frente | no
c1634–c1634 54.47–54.50 | RTO02MPA | techo 414 · piso 1485 · izq 441 · der 560 | y 22 % | 21 | 7 % | ARRIBA del pelo | no
c1638–c1646 54.60–54.90 | EDITA ESTOSVIDEOSPASOAPASOU | techo 470 · piso 1416 · izq 164 · der 552 | y 25 % | 34 | 34 % | ARRIBA del pelo | no
c1639–c1669 54.63–55.67 | BRITO.01MPA | techo 412 · piso 1486 · izq 322 · der 680 | y 22 % | 21 | 7 % | ARRIBA del pelo | no
c1647–c1656 54.90–55.23 | EDITAESTOSVIDEOSPASOAPASOUSANDOMIESTILOC | techo 468 · piso 1418 · izq 160 · der 354 | y 25 % | 34 | 52 % | ARRIBA del pelo | no
c1650–c1650 55.00–55.03 | OT03MPA | techo 416 · piso 1485 · izq 570 · der 440 | y 22 % | 20 | 7 % | ARRIBA del pelo | no
c1651–c1653 55.03–55.13 | O03NPA | techo 416 · piso 1485 · izq 570 · der 440 | y 22 % | 20 | 7 % | ARRIBA del pelo | no
c1654–c1654 55.13–55.17 | RRI02MP4 | techo 416 · piso 1485 · izq 446 · der 558 | y 22 % | 20 | 7 % | ARRIBA del pelo | no
c1657–c1706 55.23–56.90 | EDITA ESTOSVIDEOSPASOAPASO USANDO MI ESTILO COMO | techo 464 · piso 1419 · izq 148 · der 310 | y 25 % | 38 | 57 % | ARRIBA del pelo | no
c1662–c1670 55.40–55.70 | REFERENCIAYESTASS | techo 507 · piso 1380 · izq 154 · der 681 | y 27 % | 33 | 23 % | ARRIBA del pelo | no
c1663–c1705 55.43–56.87 | IT REELSMAKER | techo 561 · piso 1330 · izq 160 · der 789 | y 30 % | 28 | 12 % | pelo/frente | no
c1665–c1705 55.50–56.87 | EMBEDDED CAPTIONS | techo 559 · piso 1330 · izq 309 · der 602 | y 30 % | 32 | 16 % | pelo/frente | no
c1669–c1688 55.63–56.30 | RFRAMES | techo 564 · piso 1332 · izq 669 · der 340 | y 30 % | 24 | 7 % | pelo/frente | no
c1670–c1696 55.67–56.57 | BRITO03.MP4 | techo 412 · piso 1486 · izq 571 · der 433 | y 22 % | 21 | 7 % | ARRIBA del pelo | no
c1671–c1706 55.70–56.90 | REFERENCIAYESTASSKILLS: | techo 508 · piso 1378 · izq 147 · der 626 | y 27 % | 33 | 28 % | pelo/frente | no
c1671–c1704 55.70–56.83 | MEDIA USE | techo 562 · piso 1332 · izq 758 · der 224 | y 30 % | 26 | 9 % | pelo/frente | no
c1679–c1679 55.97–56.00 | TIICCVIIIC | techo 120 · piso 1767 · izq 574 · der 256 | y 7 % | 33 | 23 % | ARRIBA del pelo | no
c1680–c1706 56.00–56.90 | PROMPT + TUS SKILLS | techo 76 · piso 1783 · izq 295 · der 302 | y 6 % | 62 | 45 % | ARRIBA del pelo | DICHO
c1689–c1689 56.30–56.33 | PFRAMES | techo 564 · piso 1332 · izq 674 · der 342 | y 30 % | 24 | 6 % | pelo/frente | no
c1690–c1690 56.33–56.37 | RERAMES | techo 564 · piso 1332 · izq 674 · der 342 | y 30 % | 24 | 6 % | pelo/frente | no
c1693–c1696 56.43–56.57 | AMES | techo 566 · piso 1335 · izq 699 · der 340 | y 30 % | 20 | 4 % | pelo/frente | no
c1697–c1697 56.57–56.60 | RRITO.03MP4 | techo 412 · piso 1486 · izq 570 · der 432 | y 22 % | 21 | 7 % | ARRIBA del pelo | no
c1698–c1703 56.60–56.80 | BIO.02MP4 | techo 412 · piso 1486 · izq 444 · der 558 | y 22 % | 21 | 7 % | ARRIBA del pelo | no
c1698–c1704 56.60–56.83 | PRITO.03MPA | techo 412 · piso 1486 · izq 570 · der 432 | y 22 % | 21 | 7 % | ARRIBA del pelo | no
c1698–c1698 56.60–56.63 | IES | techo 567 · piso 1336 · izq 711 · der 344 | y 30 % | 16 | 2 % | pelo/frente | no
c1699–c1702 56.63–56.77 | MES | techo 565 · piso 1334 · izq 705 · der 343 | y 30 % | 21 | 3 % | pelo/frente | no
c1705–c1705 56.83–56.87 | MEDIAUISE | techo 561 · piso 1330 · izq 760 · der 226 | y 30 % | 28 | 9 % | pelo/frente | no
c1706–c1706 56.87–56.90 | NUEWO CHAI | techo 150 · piso 1743 · izq 498 · der 504 | y 9 % | 27 | 7 % | sin persona | no
c1706–c1706 56.87–56.90 | EMREEOCAPTIORIS | techo 560 · piso 1329 · izq 306 · der 604 | y 30 % | 32 | 16 % | sin persona | no
c1706–c1706 56.87–56.90 | ITREELSAKER | techo 564 · piso 1332 · izq 159 · der 794 | y 30 % | 24 | 12 % | sin persona | no
c1706–c1706 56.87–56.90 | MEMLSE | techo 564 · piso 1332 · izq 759 · der 232 | y 30 % | 24 | 8 % | sin persona | no
c1707–c1707 56.90–56.93 | PROVPT +TIS SDIIS | techo 74 · piso 1780 · izq 273 · der 322 | y 6 % | 66 | 45 % | sin persona | no
c1721–c1721 57.37–57.40 | GOMINIA | techo 1446 · piso 418 · izq 178 · der 758 | y 77 % | 56 | 13 % | debajo de hombros (torso) | no
c1722–c1722 57.40–57.43 | COMENIA | techo 1404 · piso 459 · izq 174 · der 750 | y 75 % | 57 | 14 % | debajo de hombros (torso) | no
c1723–c1795 57.43–59.87 | COMENTA: | techo 1316 · piso 554 · izq 170 · der 748 | y 70 % | 51 | 15 % | debajo de hombros (torso) | DICHO
c1724–c1792 57.47–59.77 | EDITAR | techo 1386 · piso 462 · izq 453 · der 453 | y 74 % | 72 | 16 % | debajo de hombros (torso) | DICHO | entra armándose (letra por letra / por partes) en 0.17 s (entero desde 57.63) · lecturas a medio armar: EDI · EDIT · EDITA
c1746–c1758 58.20–58.63 | TE DEJO TODO | techo 920 · piso 896 · izq 260 · der 410 | y 51 % | 105 | 38 % | debajo de hombros (torso) | DICHO | entra armándose (letra por letra / por partes) en 0.20 s (entero desde 58.40) · lecturas a medio armar: TEEJO · TE DEJO
c1751–c1751 58.37–58.40 | m | techo 976 · piso 898 · izq 572 · der 435 | y 52 % | 45 | 7 % | debajo de hombros (torso) | —
c1758–c1758 58.60–58.63 | DESTO | techo 940 · piso 872 · izq 628 · der 260 | y 52 % | 108 | 18 % | debajo de hombros (torso) | no
c1759–c1784 58.63–59.50 | TE DEJO TODO ESTO | techo 928 · piso 910 · izq 252 · der 257 | y 50 % | 81 | 53 % | debajo de hombros (torso) | DICHO
c1766–c1768 58.87–58.97 | ISTO | techo 1022 · piso 655 · izq 364 · der 285 | y 60 % | 243 | 40 % | debajo de hombros (torso) | no
c1769–c1784 58.97–59.50 | LISTO | techo 1007 · piso 661 · izq 271 · der 266 | y 59 % | 252 | 50 % | debajo de hombros (torso) | DICHO
c1786–c1797 59.53–59.93 | LISTO | techo 928 · piso 902 · izq 374 · der 528 | y 51 % | 90 | 17 % | debajo de hombros (torso) | DICHO
c1793–c1795 59.77–59.87 | EDITA | techo 1388 · piso 462 · izq 448 · der 488 | y 74 % | 70 | 13 % | debajo de hombros (torso) | no
c1797–c1797 59.90–59.93 | OPAR | techo 942 · piso 882 · izq 507 · der 404 | y 52 % | 96 | 16 % | debajo de hombros (torso) | no
c1798–c1827 59.93–60.93 | LISTO PARA | techo 932 · piso 907 · izq 373 · der 370 | y 51 % | 81 | 31 % | debajo de hombros (torso) | DICHO
c1804–c1806 60.13–60.23 | EIMPEZAR | techo 1014 · piso 666 · izq 123 · der 124 | y 59 % | 240 | 77 % | debajo de hombros (torso) | no | entra armándose (letra por letra / por partes) en 0.07 s (entero desde 60.20) · lecturas a medio armar: E#PELAR · EI#PEZAR
c1807–c1819 60.23–60.67 | EMPEZAR | techo 1016 · piso 680 · izq 162 · der 152 | y 59 % | 225 | 71 % | debajo de hombros (torso) | DICHO
c1820–c1821 60.67–60.73 | EMPEZAB | techo 1018 · piso 686 · izq 171 · der 159 | y 59 % | 216 | 69 % | debajo de hombros (torso) | no
c1822–c1824 60.73–60.83 | MPEZAL | techo 1017 · piso 678 · izq 302 · der 172 | y 59 % | 225 | 56 % | debajo de hombros (torso) | no
c1825–c1825 60.83–60.87 | WPEZAL | techo 1016 · piso 675 · izq 310 · der 212 | y 59 % | 230 | 52 % | debajo de hombros (torso) | no
c1828–c1828 60.93–60.97 | STO | techo 930 · piso 910 · izq 412 · der 510 | y 51 % | 80 | 15 % | debajo de hombros (torso) | no
c1854–c1863 61.80–62.13 | ESTA EDITADO | techo 916 · piso 901 · izq 190 · der 481 | y 50 % | 104 | 38 % | debajo de hombros (torso) | DICHO | entra armándose (letra por letra / por partes) en 0.13 s (entero desde 61.93) · lecturas a medio armar: EDITA · ESTA EDITAD · ESTA EDITAL · ESTA EDITAI
c1854–c1854 61.80–61.83 | ESTA | techo 930 · piso 896 · izq 186 · der 735 | y 51 % | 94 | 15 % | debajo de hombros (torso) | DICHO
c1857–c1857 61.90–61.93 | 10 | techo 944 · piso 912 · izq 546 · der 441 | y 51 % | 64 | 9 % | debajo de hombros (torso) | no
c1863–c1863 62.10–62.13 | ON | techo 964 · piso 876 · izq 656 · der 345 | y 52 % | 80 | 7 % | debajo de hombros (torso) | no
c1864–c1899 62.13–63.33 | ESTA EDITADO CON ESTA | techo 928 · piso 907 · izq 189 · der 190 | y 51 % | 86 | 65 % | debajo de hombros (torso) | DICHO | entra armándose (letra por letra / por partes) en 0.23 s (entero desde 62.37) · lecturas a medio armar: ESTA EDITADOON · ESTA EDITADO CON · ESTA EDITADO CON ES
c1882–c1882 62.73–62.77 | RRAMIE | techo 1050 · piso 777 · izq 309 · der 339 | y 57 % | 93 | 40 % | debajo de hombros (torso) | no
c1883–c1883 62.77–62.80 | ERRAMIENOA | techo 1040 · piso 772 · izq 189 · der 168 | y 57 % | 108 | 67 % | debajo de hombros (torso) | no
c1884–c1899 62.80–63.33 | HERRAMIENTA | techo 1021 · piso 767 · izq 152 · der 155 | y 57 % | 132 | 72 % | debajo de hombros (torso) | DICHO
c1900–c1900 63.33–63.37 | ESTA EDITADO CON E | techo 927 · piso 906 · izq 180 · der 294 | y 51 % | 87 | 56 % | debajo de hombros (torso) | DICHO
c1900–c1900 63.33–63.37 | HRAMIEN | techo 1014 · piso 762 · izq 144 · der 300 | y 57 % | 144 | 59 % | debajo de hombros (torso) | no
c1901–c1901 63.37–63.40 | ESTO | techo 939 · piso 915 · izq 192 · der 656 | y 51 % | 66 | 22 % | debajo de hombros (torso) | no
c1901–c1901 63.37–63.40 | DITADO CON | techo 930 · piso 906 · izq 384 · der 330 | y 51 % | 84 | 34 % | debajo de hombros (torso) | parcial

## Zonas donde aparece texto DICHO (candidato a subtítulo / eventual), por franja de 80 px
y≈960 px desde el techo (50 %; 960 px al piso): 12 eventos · alto mediano 90 px · palabras/evento mediana 2 (max 4) · dura mediana 0.37 s · zonas debajo de hombros (torso) 11, mentón→hombros (cuello) 1
y≈560 px desde el techo (29 %; 1360 px al piso): 9 eventos · alto mediano 34 px · palabras/evento mediana 1 (max 4) · dura mediana 0.90 s · zonas pelo/frente 7, ARRIBA del pelo 2
y≈80 px desde el techo (4 %; 1840 px al piso): 6 eventos · alto mediano 63 px · palabras/evento mediana 2 (max 5) · dura mediana 0.93 s · zonas ARRIBA del pelo 6
y≈1120 px desde el techo (58 %; 800 px al piso): 5 eventos · alto mediano 220 px · palabras/evento mediana 1 (max 2) · dura mediana 0.53 s · zonas debajo de hombros (torso) 5
y≈240 px desde el techo (12 %; 1680 px al piso): 4 eventos · alto mediano 80 px · palabras/evento mediana 1 (max 4) · dura mediana 1.53 s · zonas ARRIBA del pelo 3, sin persona 1
y≈320 px desde el techo (17 %; 1600 px al piso): 4 eventos · alto mediano 61 px · palabras/evento mediana 1 (max 2) · dura mediana 1.90 s · zonas pelo/frente 2, ARRIBA del pelo 2

## Inserts / pip / carteles (eventos_video: lee TODOS los cuadros en chico; 25 elementos) — tipo | t0–t1 | dura | caja px (izq, techo, der, piso) | cómo entra | cómo sale
overlay | c35–c58 1.17–1.93 | 0.76 s | 0, 0, 600, 1200 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | seco
overlay | c169–c195 5.63–6.50 | 0.87 s | 120, 180, 960, 420 | el cambio empieza fuera de la ventana | el otro plano tambien cambia (zoom 0.9 s): transicion, no apertura
overlay | c206–c255 6.87–8.50 | 1.63 s | 120, 180, 360, 420 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c214–c253 7.13–8.43 | 1.30 s | 720, 180, 960, 480 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
pip | c387–c547 12.90–18.23 | 5.33 s | 60, 180, 1020, 1860 | desenfoque | seco
insert | c609–c666 20.30–22.20 | 1.90 s | 0, 480, 960, 1920 | seco | seco
pip | c710–c926 23.67–30.87 | 7.20 s | 60, 300, 780, 1860 | seco | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c723–c759 24.10–25.30 | 1.20 s | 0, 720, 240, 780 | seco | sin cambio medible
overlay | c826–c852 27.53–28.40 | 0.87 s | 60, 240, 480, 361 | se mueven los dos planos: transicion | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c849–c866 28.30–28.87 | 0.57 s | 60, 300, 480, 361 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el cambio empieza fuera de la ventana
overlay | c981–c1010 32.70–33.67 | 0.97 s | 480, 300, 960, 420 | seco | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
pip | c1051–c1164 35.03–38.80 | 3.77 s | 60, 300, 780, 1500 | seco | seco
insert | c1051–c1164 35.03–38.80 | 3.77 s | 300, 599, 720, 1559 | seco | seco
overlay | c1166–c1210 38.87–40.33 | 1.46 s | 180, 119, 360, 240 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c1203–c1264 40.10–42.13 | 2.03 s | 180, 119, 360, 240 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | seco
pip | c1266–c1711 42.20–57.03 | 14.83 s | 60, 540, 480, 1380 | seco | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c1279–c1329 42.63–44.30 | 1.67 s | 0, 720, 240, 780 | seco | sin cambio medible
overlay | c1382–c1410 46.07–47.00 | 0.93 s | 180, 60, 900, 180 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | se mueven los dos planos: transicion
overlay | c1430–c1459 47.67–48.63 | 0.96 s | 60, 60, 1020, 660 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c1469–c1521 48.97–50.70 | 1.73 s | 420, 240, 1020, 540 | el cambio empieza fuera de la ventana | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c1507–c1545 50.23–51.50 | 1.27 s | 420, 240, 1020, 540 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | se mueven los dos planos: transicion
overlay | c1507–c1545 50.23–51.50 | 1.27 s | 480, 300, 900, 780 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c1556–c1604 51.87–53.47 | 1.60 s | 300, 361, 660, 540 | se mueven los dos planos: transicion | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c1558–c1590 51.93–53.00 | 1.07 s | 240, 60, 780, 180 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura
overlay | c1581–c1621 52.70–54.03 | 1.33 s | 240, 60, 780, 180 | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura | el plano anterior ya cambia (mezcla de los dos): transicion, no apertura

## Aperturas cuadro a cuadro (aperturas.py; 85 textos con caja OCR ≥ 40 px)
c<1.er leído>–c<último leído> | «texto» | centro y · alto caja OCR | ENTRA tipo · cuadros (c→c) · alfa y opac por cuadro · 1.er cuadro visible vs la caja estable (alto ×, ancho ×, dy/dx en altos/anchos) | SALE ídem
(alfa = COBERTURA de los píxeles del texto entero · opac = INTENSIDAD; 1 = entero. Aprox.: «fondo se mueve» ≥ 0,25 o «reemplaza» = ensuciado. Cada cuadro con su caja OCR y su caja de tinta: vNN/aperturas.json)
c8–c12 | «TODO» | y 51 % · 94 px · letra #EFF0F3 | ENTRA FUNDIDO · 4 cuadros (c8→c11) · alfa 0.26·0.55·0.81·1.00 · opac 0.67·0.67·0.74·0.76 · 1.er visible alto ×1.16 ancho ×1.00 dy +0.05 dx +0.02 [piso 0.14 sin el texto; fondo se mueve 0.86] | SALE FUNDIDO · 10 cuadros (c9→c18) · alfa 0.94·0.60·0.31·0.10·0.05·0.04·0.02·0.02·0.01·0.00 · opac 0.70·0.62·0.62·0.60·0.55·0.49·0.48·0.46·0.44·0.39 · 1.er visible alto ×1.00 ancho ×1.00 dy +0.01 dx +0.00 [fondo se mueve 0.68]
c10–c63 | «5 Skills deClaude» | y 74 % · 48 px · letra #FCFBFC | ENTRA FUNDIDO · 4 cuadros (c9→c12) · alfa 0.42·0.56·0.71·0.85 · opac 0.44·0.57·0.71·0.85 · 1.er visible alto ×0.89 ancho ×0.95 dy +0.06 dx +0.02 [fondo se mueve 0.80] | SALE CORTE [fondo se mueve 0.83]
c10–c63 | «1Mes de Reels con» | y 73 % · 46 px · letra #FBF9FA | ENTRA FUNDIDO · 4 cuadros (c9→c12) · alfa 0.40·0.56·0.72·0.86 · opac 0.45·0.58·0.72·0.85 · 1.er visible alto ×0.84 ancho ×0.96 dy +0.08 dx +0.01 [fondo se mueve 0.61] | SALE CORTE [fondo se mueve 0.61]
c13–c64 | «TODO EL MUNDO DICE» | y 50 % · 94 px · letra #D6D2D3 | ENTRA FUNDIDO · 10 cuadros (c8→c17) · alfa 0.09·0.12·0.14·0.16·0.19·0.21·0.25·0.50·0.76·0.86 · opac 0.55·0.61·0.59·0.54·0.51·0.60·0.58·0.44·0.59·0.78 · 1.er visible alto ×1.00 ancho ×2.15 dy -0.01 dx +0.13 [fondo se mueve 0.61] | SALE ESCALA ×1.54→1 (achica) + FUNDIDO · 8 cuadros (c63→c70) · alfa 0.98·0.80·0.56·0.01·-0.00·-0.01·-0.00·-0.00 · opac 0.95·0.68·0.58·0.41·0.72·0.75·0.71·0.60 · 1.er visible alto ×1.54 ancho ×1.27 dy +0.17 dx -0.13 [fondo se mueve 0.47]
c17–c63 | «米» | y 79 % · 86 px · letra #D46C4F | ENTRA ESCALA ×1.92→1 (achica) + FUNDIDO · 2 cuadros (c14→c15) · alfa 0.58·1.28 · opac 0.30·0.32 · 1.er visible alto ×1.92 ancho ×1.38 dy -0.17 dx +0.03 [piso 0.05 sin el texto; fondo se mueve 0.95] | SALE CORTE [fondo se mueve 0.97; lo reemplaza «SCONSEGUII»]
c36–c64 | «QUE EDITA» | y 58 % · 220 px · letra #ED6964 | ENTRA ESCALA ×0.65→1 + FUNDIDO · 10 cuadros (c30→c39) · alfa 0.00·0.15·0.29·0.40·0.50·0.59·0.68·0.76·0.82·0.89 · opac 0.31·0.32·0.33·0.38·0.46·0.54·0.61·0.65·0.71·0.76 · 1.er visible alto ×0.79 ancho ×0.65 dy +0.09 dx +0.11 [reemplaza a «ED TA»] | SALE FUNDIDO · 3 cuadros (c64→c66) · alfa 0.98·0.75·0.36 · opac 0.74·0.73·0.65 · 1.er visible alto ×1.23 ancho ×1.13 dy +0.11 dx -0.13 [fondo se mueve 0.47]
c46–c64 | «CON CLAUDE» | y 67 % · 123 px · letra #D5CDCB | ENTRA ESCALA ×1.55→1 (achica) + FUNDIDO · 5 cuadros (c45→c49) · alfa 0.10·0.29·0.22·0.84·0.99 · opac 0.28·0.45·0.69·0.86·0.95 · 1.er visible alto ×1.55 ancho ×1.36 dy -0.28 dx +0.13 | SALE ESCALA ×1.46→1 (achica) + FUNDIDO · 4 cuadros (c64→c67) · alfa 0.87·0.55·0.02·-0.01 · opac 0.77·0.61·0.55·0.58 · 1.er visible alto ×1.34 ancho ×1.46 dy -0.20 dx -0.01 [fondo se mueve 0.66]
c92–c103 | «SE HACE?» | y 68 % · 151 px · letra #9A8E8E | ENTRA ESCALA ×1.24→1 (achica) · 5 cuadros (c90→c94) · alfa 0.06·0.06·0.41·0.67·0.88 · opac 1.42·1.41·0.46·0.70·0.90 · 1.er visible alto ×1.24 ancho ×1.18 dy +0.10 dx +0.09 [piso 0.28 sin el texto; fondo se mueve 0.51] | SALE CON EL CORTE (c104)
c116–c120 | «M» | y 83 % · 266 px · letra #D97B5D | ENTRA CORTE | SALE SE VA ARRIBA + DESLIZA → · 6 cuadros (c121→c126) · alfa 0.91·0.53·0.24·0.02·0.00·0.00 · opac 0.98·0.99·0.98·1.05·0.78·0.90 · 1.er visible alto ×1.62 ancho ×1.00 dy -0.62 dx +0.22 [fondo se mueve 0.29]
c116–c157 | «2» | y 64 % · 100 px · letra #FFFBF8 | ENTRA CORTE [fondo se mueve 0.85] | SALE FUNDIDO · 3 cuadros (c155→c157) · alfa 1.00·0.77·0.16 · opac 0.76·0.80·0.00 [fondo se mueve 0.83]
c123–c156 | «3» | y 63 % · 97 px · letra #FFFBF9 | ENTRA CORTE [fondo se mueve 0.31] | SALE FUNDIDO · 2 cuadros (c163→c164) · alfa 1.00·0.26 · opac 0.93·0.28 · 1.er visible alto ×1.16 ancho ×0.91 dy -0.05 dx +0.04 [piso 0.22 sin el texto; fondo se mueve 0.77]
c136–c138 | «EL» | y 46 % · 108 px · letra #FFFBFC | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + FUNDIDO · 4 cuadros (c134→c137) · alfa -0.01·0.05·0.49·0.95 · opac 0.26·0.51·0.62·0.94 · 1.er visible alto ×1.76 ancho ×0.77 dy -0.09 dx +0.12 | SALE CORTE [fondo se mueve 0.36]
c139–c157 | «EL PASO» | y 46 % · 110 px · letra #FFFBFB | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + DESLIZA → + FUNDIDO · 8 cuadros (c135→c142) · alfa 0.00·0.00·0.01·0.01·0.23·0.54·0.79·1.00 · opac 0.52·0.60·0.95·0.99·0.29·0.53·0.77·0.99 · 1.er visible alto ×1.02 ancho ×0.25 dy +0.16 dx -0.35 | SALE FUNDIDO · 6 cuadros (c160→c165) · alfa 0.87·0.71·0.42·0.18·0.03·0.03 · opac 0.89·0.74·0.44·0.24·0.25·0.23 · 1.er visible alto ×2.43 ancho ×1.14 dy -0.05 dx +0.15 [fondo se mueve 0.91]
c165–c182 | «TE VOY A COMPARTIR» | y 12 % · 98 px · letra #DDD5D2 | ENTRA CORTE [piso 1.28 sin el texto; fondo se mueve 0.90] | SALE FUNDIDO · 3 cuadros (c180→c182) · alfa 1.00·0.43·0.11 · opac 1.00·0.44·0.00 [lo reemplaza «01»]
c187–c260 | «PROMPTS» | y 19 % · 54 px · letra #E97870 | ENTRA CORTE [fondo se mueve 0.84; reemplaza a «DDNMDTC»] | SALE FUNDIDO · 5 cuadros (c256→c260) · alfa 1.00·0.80·0.55·0.38·0.20 · opac 0.94·0.75·0.50·0.36·0.20 · 1.er visible alto ×1.03 ancho ×0.96 dy +0.01 dx +0.02
c205–c259 | «SKILLS» | y 18 % · 57 px · letra #E97972 | ENTRA CORTE [fondo se mueve 0.94] | SALE ESCALA ×1.38→1 (achica) + FUNDIDO · 5 cuadros (c255→c259) · alfa 1.01·0.75·0.57·-0.02·-0.50 · opac 0.84·0.68·0.51·0.53·0.41 · 1.er visible alto ×1.38 ancho ×1.26 dy -0.25 dx -0.12 [fondo se mueve 0.35]
c220–c260 | «RECURSOS» | y 19 % · 54 px · letra #E87970 | ENTRA CORTE [fondo se mueve 0.77; reemplaza a «CPIIDCnG»] | SALE FUNDIDO · 3 cuadros (c258→c260) · alfa 0.92·0.74·0.28 · opac 0.91·0.74·0.29 · 1.er visible alto ×1.00 ancho ×0.97 dy +0.00 dx +0.02 [fondo se mueve 0.72]
c277–c350 | «COWORK» | y 13 % · 62 px · letra #F14639 | ENTRA ESCALA ×1.49→1 (achica) · 4 cuadros (c275→c278) · alfa -0.09·-0.07·0.48·0.94 · opac 0.76·0.77·0.88·0.91 · 1.er visible alto ×1.49 ancho ×1.21 dy +0.22 dx +0.10 [fondo se mueve 0.31] | SALE CON EL CORTE (c351)
c323–c350 | «'DECOWORK» | y 24 % · 69 px · letra #FA4436 | ENTRA ESCALA ×2.12→1 (achica) + BAJA + DESLIZA → + FUNDIDO · 3 cuadros (c324→c326) · alfa 0.00·0.72·0.97 · opac 0.67·0.93·0.94 · 1.er visible alto ×2.12 ancho ×1.95 dy -0.38 dx -0.49 [fondo se mueve 0.35] | SALE CON EL CORTE (c351)
c331–c350 | «escritorio» | y 27 % · 80 px · letra #F4EDE8 | ENTRA DESLIZA → · 5 cuadros (c324→c328) · alfa 0.01·0.03·0.04·0.47·0.94 · opac 0.99·0.99·1.00·1.00·1.00 · 1.er visible alto ×0.99 ancho ×1.50 dy +0.00 dx -0.23 [fondo se mueve 0.45; reemplaza a «?SCY»] | SALE CON EL CORTE (c351)
c399–c709 | «PASO.1» | y 40 % · 84 px · letra #F9FCFE | ENTRA ESCALA ×2.72→1 (achica) + FUNDIDO · 2 cuadros (c400→c401) · alfa 0.42·0.93 · opac 0.43·0.43 · 1.er visible alto ×2.72 ancho ×1.58 dy -0.11 dx +0.03 [piso 0.08 sin el texto; fondo se mueve 0.42] | SALE CORTE
c418–c420 | «NUEVACARPETAI» | y 25 % · 40 px · letra #040202 | ENTRA CORTE [reemplaza a «USARGRUPOS»] | SALE FUNDIDO · 4 cuadros (c425→c428) · alfa 0.91·0.83·0.57·0.12 · opac 0.88·0.74·0.47·0.00 · 1.er visible alto ×0.82 ancho ×1.00 dy +0.09 dx +0.00
c438–c442 | «NUEVACAI» | y 24 % · 40 px · letra #FFFBF9 | ENTRA REBOTE ×1.24 · 5 cuadros (c438→c442) · alfa 0.22·0.20·0.28·0.76·0.98 · opac 0.96·0.84·0.92·0.90·0.92 · 1.er visible alto ×0.72 ancho ×0.99 dy -0.12 dx +0.01 [fondo se mueve 0.26] | SALE CORTE [lo reemplaza «/ID»]
c453–c474 | «VIDEOSPARI» | y 24 % · 46 px · letra #070100 | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + FUNDIDO · 7 cuadros (c458→c464) · alfa 0.01·0.01·0.04·-0.00·0.31·0.79·0.97 · opac 0.41·0.42·0.33·0.43·0.50·0.51·0.62 · 1.er visible alto ×1.68 ancho ×0.70 dy +0.18 dx +0.03 [reemplaza a «NUEI»] | SALE CORTE
c497–c709 | «MATERIAL» | y 29 % · 40 px · letra #070000 | ENTRA SUBE + FUNDIDO · 4 cuadros (c497→c500) · alfa 0.00·0.00·0.69·0.96 · opac 0.68·0.60·0.62·0.64 · 1.er visible alto ×0.39 ancho ×1.03 dy +0.30 dx -0.02 | SALE CORTE [fondo se mueve 0.46]
c532–c535 | «REFEREN» | y 29 % · 40 px · letra #FFF7F3 | ENTRA CORTE [fondo se mueve 0.28] | SALE FUNDIDO · 6 cuadros (c536→c541) · alfa 0.97·0.79·-0.01·0.02·-0.00·-0.00 · opac 0.99·0.96·0.74·0.38·0.53·0.37 · 1.er visible alto ×1.03 ancho ×0.83 dy -0.01 dx -0.11 [fondo se mueve 0.55]
c614–c626 | «REFERENCIAS» | y 56 % · 54 px · letra #DBD5D0 | ENTRA ESCALA ×1.53→1 (achica) + DESLIZA ← + REBOTE ×1.36 · 5 cuadros (c609→c613) · alfa -0.00·0.00·0.16·0.62·0.93 · opac 0.83·0.87·0.91·0.96·0.98 · 1.er visible alto ×1.35 ancho ×1.53 dy +0.19 dx +0.87 [fondo se mueve 0.63] | SALE CORTE [piso 0.10 sin el texto; fondo se mueve 0.86]
c629–c709 | «REFERENCIAS» | y 74 % · 50 px · letra #EAECEE | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 2 cuadros (c631→c632) · alfa 0.39·0.99 · opac 0.95·0.96 · 1.er visible alto ×0.70 ancho ×1.16 dy -0.15 dx +0.07 [fondo se mueve 0.72] | SALE CORTE [fondo se mueve 0.81]
c680–c682 | «OS» | y 71 % · 56 px · letra #C2544E | ENTRA CORTE [fondo se mueve 0.96] | SALE SE VA ABAJO · 4 cuadros (c680→c683) · alfa 0.99·0.46·0.46·0.46 · opac 0.80·0.90·0.97·1.00 · 1.er visible alto ×0.08 ancho ×1.06 dy +1.38 dx +0.03 [fondo se mueve 0.80]
c688–c709 | «RESULTADOS» | y 84 % · 54 px · letra #FFFCFA | ENTRA BAJA + DESLIZA → + FUNDIDO · 5 cuadros (c686→c690) · alfa -0.01·0.11·0.12·0.20·0.99 · opac 0.25·0.46·0.53·0.53·0.55 · 1.er visible alto ×1.46 ancho ×0.99 dy -0.62 dx -0.29 [fondo se mueve 0.52] | SALE CORTE [fondo se mueve 0.46]
c706–c709 | «CIAS» | y 29 % · 40 px · letra #FEF6F3 | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + DESLIZA ← · 4 cuadros (c701→c704) · alfa 0.01·0.05·0.45·0.94 · opac 0.94·0.97·0.99·0.99 · 1.er visible alto ×0.97 ancho ×0.60 dy +0.01 dx +0.22 [fondo se mueve 0.43] | SALE FUNDIDO · 4 cuadros (c707→c710) · alfa 0.88·0.84·0.83·0.13 · opac 0.82·0.82·0.81·0.64 · 1.er visible alto ×0.55 ancho ×1.06 dy +0.22 dx +0.14 [fondo se mueve 0.53]
c717–c753 | «&QUE HACEMOS HOY?» | y 14 % · 56 px · letra #FEF7F4 | ENTRA CORTE | SALE SE VA ARRIBA + FUNDIDO · 3 cuadros (c750→c752) · alfa 0.97·0.44·0.05 · opac 0.92·0.44·0.22 · 1.er visible alto ×0.93 ancho ×1.01 dy -0.54 dx -0.00 [lo reemplaza «TEDOY ACCESOAMICARPETA»]
c822–c970 | «CLAUDE NECESITA» | y 12 % · 63 px · letra #140A06 | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + SUBE + DESLIZA → · 5 cuadros (c823→c827) · alfa 0.06·0.07·0.09·0.71·0.94 · opac 0.95·0.95·0.95·0.95·0.95 · 1.er visible alto ×0.89 ancho ×0.42 dy +0.35 dx -0.29 | SALE CORTE [fondo se mueve 0.42; lo reemplaza «10:30»]
c830–c840 | «業» | y 8 % · 52 px · letra #E27D54 | ENTRA CORTE [piso 0.99 sin el texto] | SALE FUNDIDO · 8 cuadros (c840→c847) · alfa 0.85·0.78·0.71·0.61·0.52·0.43·0.34·0.27 · opac 0.05·0.03·0.02·0.03·0.17·0.13·0.09·0.00 [piso 0.11 sin el texto; lo reemplaza «米»]
c862–c970 | «SKILLS» | y 22 % · 138 px · letra #FD7C69 | ENTRA ESCALA ×0.57→1 + SUBE + DESLIZA → + FUNDIDO · 5 cuadros (c861→c865) · alfa 0.00·0.02·0.19·0.38·1.00 · opac 0.28·0.59·0.61·0.70·0.78 · 1.er visible alto ×0.57 ancho ×0.61 dy +0.55 dx -0.20 | SALE FUNDIDO · 6 cuadros (c972→c977) · alfa 1.06·0.76·0.41·0.35·0.15·0.02 · opac 1.06·0.97·0.58·0.51·0.52·0.54 · 1.er visible alto ×1.00 ancho ×1.30 dy -0.00 dx +0.15 [fondo se mueve 0.39; lo reemplaza «0:31»]
c980–c987 | «EDITA TUS ViDEOS CON» | y 16 % · 46 px · letra #F4ECE6 | ENTRA CORTE [piso 1.15 sin el texto; reemplaza a «03 REMOTION»] | SALE FUNDIDO · 5 cuadros (c985→c989) · alfa 1.00·0.70·0.02·0.00·0.00 · opac 0.99·0.99·0.96·0.75·0.16 · 1.er visible alto ×0.93 ancho ×0.98 dy -0.03 dx +0.01
c1004–c1031 | «PONLE» | y 21 % · 42 px · letra #FDFBF8 | ENTRA SUBE + DESLIZA → · 4 cuadros (c1003→c1006) · alfa 0.56·0.63·0.74·0.95 · opac 0.78·0.89·0.89·0.85 · 1.er visible alto ×1.17 ancho ×1.04 dy +0.43 dx -0.51 | SALE CORTE [piso 0.84 sin el texto; fondo se mueve 0.46; lo reemplaza «iZAS!»]
c1008–c1032 | «SUBTITULOS» | y 24 % · 48 px · letra #FFFDFA | ENTRA ESCALA ×0.56→1 · 5 cuadros (c1007→c1011) · alfa 0.00·0.45·0.60·0.69·0.98 · opac 0.76·0.70·0.82·0.86·0.81 · 1.er visible alto ×0.73 ancho ×0.56 dy -0.13 dx +0.00 | SALE SE ARMA (crece a lo ancho: letra/palabra) + FUNDIDO · 4 cuadros (c1030→c1033) · alfa 0.96·0.66·0.19·0.00 · opac 0.85·0.70·0.40·0.29 · 1.er visible alto ×1.00 ancho ×0.58 dy +0.00 dx -0.05 [fondo se mueve 0.42]
c1016–c1031 | «ENGANCHAN» | y 26 % · 43 px · letra #F87B73 | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + FUNDIDO · 3 cuadros (c1018→c1020) · alfa 0.02·0.61·0.98 · opac 0.56·0.78·0.90 · 1.er visible alto ×0.86 ancho ×0.66 dy -0.01 dx -0.01 [reemplaza a «QUE»] | SALE FUNDIDO · 3 cuadros (c1030→c1032) · alfa 0.95·0.58·0.13 · opac 0.93·0.84·0.49 · 1.er visible alto ×0.84 ancho ×1.22 dy +0.15 dx -0.12 [fondo se mueve 0.51; lo reemplaza «KEYFRAMES»]
c1051–c1060 | «100%» | y 17 % · 70 px · letra #FFFCFC | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 2 cuadros (c1050→c1051) · alfa 0.56·0.91 · opac 0.97·0.96 · 1.er visible alto ×1.09 ancho ×1.01 dy -0.05 dx -0.00 [fondo se mueve 0.54; reemplaza a «97%6»] | SALE ESCALA ×0.04→1 + SE VA ABAJO + FUNDIDO · 4 cuadros (c1058→c1061) · alfa 0.97·0.77·0.51·0.00 · opac 0.90·0.72·0.45·0.48 · 1.er visible alto ×0.04 ancho ×0.75 dy +0.50 dx -0.02 [fondo se mueve 0.43]
c1086–c1088 | «0,0M 0%» | y 29 % · 40 px · letra #362921 | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 3 cuadros (c1084→c1086) · alfa 0.00·0.43·0.98 · opac 1.06·1.01·0.99 · 1.er visible alto ×0.97 ancho ×1.08 dy +0.01 dx -0.04 [fondo se mueve 0.77] | SALE FUNDIDO · 3 cuadros (c1090→c1092) · alfa 1.03·0.44·0.01 · opac 1.00·0.31·0.29 · 1.er visible alto ×1.11 ancho ×1.12 dy -0.06 dx -0.06 [fondo se mueve 0.52]
c1089–c1093 | «0,9M42%» | y 24 % · 46 px · letra #362A23 | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 2 cuadros (c1087→c1088) · alfa 0.56·0.94 · opac 0.96·0.99 · 1.er visible alto ×1.02 ancho ×1.01 dy -0.01 dx -0.01 [piso 0.27 sin el texto; fondo se mueve 0.47; reemplaza a «LPORQUEFUNCIONA？ANALUZAN»] | SALE FUNDIDO · 4 cuadros (c1097→c1100) · alfa 0.86·0.56·0.18·0.10 · opac 0.83·0.81·0.58·0.37 · 1.er visible alto ×1.00 ancho ×1.00 dy +0.01 dx +0.00 [fondo se mueve 0.26; lo reemplaza «VISTAS 1,1M BETENCION 67»]
c1094–c1140 | «1,2M78%» | y 25 % · 42 px · letra #362B26 | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 2 cuadros (c1087→c1088) · alfa 0.34·1.00 · opac 0.99·1.01 · 1.er visible alto ×0.41 ancho ×1.00 dy +0.30 dx +0.00 [fondo se mueve 0.57; reemplaza a «LPORQUEFUNCIONA？ANALUZAN»] | SALE FUNDIDO · 3 cuadros (c1138→c1140) · alfa 0.94·0.63·0.34 · opac 0.83·0.54·0.30 · 1.er visible alto ×1.01 ancho ×1.01 dy -0.01 dx +0.01 [fondo se mueve 0.46]
c1131–c1142 | «UGTAGRAM» | y 27 % · 42 px · letra #372D2A | ENTRA CORTE [fondo se mueve 0.30] | SALE FUNDIDO · 8 cuadros (c1142→c1149) · alfa 0.97·0.77·0.55·0.35·0.18·0.12·0.08·0.05 · opac 0.84·0.49·0.43·0.44·0.38·0.38·0.38·0.35 · 1.er visible alto ×0.75 ancho ×0.85 dy +0.12 dx +0.08
c1273–c1334 | «#FF7268» | y 23 % · 48 px · letra #FE7C66 | ENTRA BAJA + DESLIZA → · 3 cuadros (c1274→c1276) · alfa 0.03·0.84·1.00 · opac 0.95·1.00·1.00 · 1.er visible alto ×0.23 ancho ×1.33 dy -0.38 dx -1.56 | SALE CORTE [fondo se mueve 0.73]
c1287–c1340 | «#E8574D» | y 23 % · 42 px · letra #FFFFFF | ENTRA ESCALA ×1.96→1 (achica) + DESLIZA ← + FUNDIDO · 2 cuadros (c1289→c1290) · alfa 0.50·0.90 · opac 0.67·0.68 · 1.er visible alto ×1.96 ancho ×1.45 dy +0.16 dx +0.23 [fondo se mueve 0.29] | SALE FUNDIDO · 3 cuadros (c1338→c1340) · alfa 0.92·0.70·0.06 · opac 0.92·0.70·0.39 · 1.er visible alto ×0.42 ancho ×0.93 dy -0.29 dx +0.03 [fondo se mueve 0.81]
c1335–c1384 | «VIDEOS QUE TE INSPIRAN» | y 6 % · 88 px · letra #160C0B | ENTRA CORTE [reemplaza a «DEFINE TU ESTILO»] | SALE SE VA ARRIBA + FUNDIDO · 3 cuadros (c1382→c1384) · alfa 0.85·0.62·0.22 · opac 0.85·0.63·0.40 · 1.er visible alto ×1.02 ancho ×1.00 dy -0.32 dx +0.00
c1382–c1395 | «ESTE332026» | y 31 % · 50 px · letra #545149 | ENTRA CORTE [fondo se mueve 0.68] | SALE ESCALA ×0.28→1 + SE VA ARRIBA · 5 cuadros (c1398→c1402) · alfa 0.98·0.81·0.81·0.77·0.00 · opac 0.93·0.98·0.95·0.81·0.83 · 1.er visible alto ×0.28 ancho ×0.81 dy -0.39 dx -0.09 [fondo se mueve 0.68]
c1398–c1435 | «TU PROPIA ESENCIA» | y 5 % · 58 px · letra #0F0702 | ENTRA CORTE | SALE ESCALA ×1.97→1 (achica) + FUNDIDO · 4 cuadros (c1432→c1435) · alfa 0.96·0.80·0.64·0.31 · opac 0.91·0.77·0.62·0.37 · 1.er visible alto ×1.65 ancho ×1.97 dy -0.02 dx +0.08 [fondo se mueve 0.27]
c1466–c1553 | «CON SOLO» | y 10 % · 52 px · letra #F3E9E5 | ENTRA CORTE [piso 1.00 sin el texto; fondo se mueve 0.29] | SALE DESLIZA → + FUNDIDO · 5 cuadros (c1549→c1553) · alfa 0.96·0.66·0.43·0.33·0.16 · opac 0.92·0.89·0.76·0.63·0.37 · 1.er visible alto ×1.05 ancho ×1.00 dy +0.02 dx +0.22
c1495–c1553 | «5IMAGENES» | y 14 % · 93 px · letra #FD7C6A | ENTRA SUBE + REBOTE ×1.06 · 3 cuadros (c1495→c1497) · alfa 0.00·0.40·0.97 · opac 0.97·0.98·0.97 · 1.er visible alto ×0.65 ancho ×1.00 dy +0.44 dx -0.00 | SALE ESCALA ×1.64→1 (achica) + SE VA ABAJO · 2 cuadros (c1550→c1551) · alfa 0.97·0.31 · opac 0.94·0.81 · 1.er visible alto ×1.64 ancho ×1.17 dy +0.31 dx -0.06 [fondo se mueve 0.33; lo reemplaza «&QUE EDITAMOS HOY?»]
c1507–c1551 | «DE REFERENCIA» | y 19 % · 51 px · letra #110502 | ENTRA REBOTE ×1.26 · 3 cuadros (c1507→c1509) · alfa 0.00·0.57·0.89 · opac 0.90·0.92·0.92 · 1.er visible alto ×1.26 ancho ×0.99 dy +0.08 dx -0.00 | SALE FUNDIDO · 3 cuadros (c1551→c1553) · alfa 0.97·0.18·0.18 · opac 0.82·0.70·0.21 · 1.er visible alto ×0.98 ancho ×0.85 dy +0.01 dx -0.07 [fondo se mueve 0.50; lo reemplaza «NUEVO CHAT DE DErEDENOIA»]
c1517–c1550 | «TIENES DE SOBRA» | y 22 % · 50 px · letra #130503 | ENTRA REBOTE ×1.18 · 3 cuadros (c1517→c1519) · alfa 0.00·0.31·0.87 · opac 0.89·0.90·0.91 · 1.er visible alto ×1.18 ancho ×1.01 dy +0.09 dx -0.01 | SALE CORTE [fondo se mueve 0.59; lo reemplaza «JE EDITAMOS HOY?»]
c1555–c1706 | «&QUE EDITAMOS HOY?» | y 13 % · 52 px · letra #FEF7F4 | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 4 cuadros (c1551→c1554) · alfa 0.17·0.27·0.57·0.85 · opac 0.77·0.55·0.76·0.98 · 1.er visible alto ×1.00 ancho ×0.99 dy +0.00 dx +0.00 [fondo se mueve 0.57; reemplaza a «NUEVO CHAT»] | SALE CORTE [piso 0.07 sin el texto; fondo se mueve 1.00]
c1582–c1626 | «SUBE TUS ViDEOS EN BRUTO» | y 4 % · 68 px · letra #120805 | ENTRA CORTE | SALE ESCALA ×0.42→1 + SE VA ABAJO + DESLIZA → · 5 cuadros (c1623→c1627) · alfa 0.94·0.83·0.55·0.11·0.00 · opac 0.91·0.82·0.61·0.39·0.93 · 1.er visible alto ×0.42 ancho ×0.48 dy +0.67 dx +0.36 [lo reemplaza «PROMPT»]
c1628–c1679 | «PROMPT» | y 6 % · 66 px · letra #F3E9E5 | ENTRA REBOTE ×1.16 · 3 cuadros (c1624→c1626) · alfa 0.14·0.43·0.91 · opac 0.97·0.36·0.63 · 1.er visible alto ×1.16 ancho ×1.01 dy -0.04 dx +0.01 [reemplaza a «SUBE TUS ViDEOS EN BRUTO»] | SALE GRADUAL (opaco, sin escala ni desplazamiento medibles) · 3 cuadros (c1678→c1680) · alfa 0.98·0.25·0.37 · opac 1.00·1.00·1.00 · 1.er visible alto ×1.00 ancho ×1.00 dy +0.00 dx +0.00
c1723–c1795 | «COMENTA:» | y 70 % · 51 px · letra #FC7875 | ENTRA SE ARMA (crece a lo ancho: letra/palabra) + DESLIZA → + FUNDIDO · 5 cuadros (c1722→c1726) · alfa 0.22·0.40·0.52·0.81·0.98 · opac 0.50·0.94·0.96·0.99·0.99 · 1.er visible alto ×0.99 ancho ×0.65 dy +0.03 dx -0.25 [fondo se mueve 0.93] | SALE FUNDIDO · 2 cuadros (c1798→c1799) · alfa 0.99·0.51 · opac 0.99·0.60 · 1.er visible alto ×0.98 ancho ×0.90 dy +0.01 dx -0.13 [fondo se mueve 0.93]
c1724–c1795 | «EDITAR» | y 74 % · 72 px · letra #FDFCFC | ENTRA REBOTE ×1.77 + FUNDIDO · 6 cuadros (c1721→c1726) · alfa -0.05·-0.27·-0.25·-0.15·0.64·0.99 · opac 0.41·0.65·1.01·1.01·1.01·1.01 · 1.er visible alto ×0.38 ancho ×0.96 dy -0.06 dx -0.02 [fondo se mueve 1.00] | SALE SE VA ABAJO + FUNDIDO · 4 cuadros (c1797→c1800) · alfa 1.01·0.54·0.03·0.02 · opac 1.01·0.58·0.27·0.26 · 1.er visible alto ×1.10 ancho ×0.84 dy +0.31 dx +0.08 [fondo se mueve 0.98]
c1746–c1784 | «TE DEJO TODO ESTO» | y 50 % · 82 px · letra #332C2E | ENTRA GRADUAL (opaco, sin escala ni desplazamiento medibles) · 2 cuadros (c1739→c1740) · alfa 0.57·0.96 · opac 0.99·1.02 · 1.er visible alto ×1.03 ancho ×0.94 dy -0.03 dx +0.02 [piso 0.07 sin el texto; fondo se mueve 0.48] | SALE CORTE [fondo se mueve 0.35; lo reemplaza «LISTO»]
c1766–c1827 | «LISTO» | y 59 % · 90 px · letra #B7514D | ENTRA CORTE [piso 0.25 sin el texto; fondo se mueve 0.91] | SALE FUNDIDO · 6 cuadros (c1824→c1829) · alfa 0.87·0.70·0.53·0.37·0.17·0.04 · opac 0.81·0.66·0.51·0.36·0.29·0.25 · 1.er visible alto ×1.05 ancho ×0.81 dy +0.02 dx -0.09 [fondo se mueve 0.95]
c1804–c1825 | «EMPEZAR» | y 59 % · 225 px · letra #DA615B | ENTRA ESCALA ×2.44→1 (achica) + FUNDIDO · 7 cuadros (c1801→c1807) · alfa 0.19·0.41·0.52·0.65·0.71·0.79·0.88 · opac 0.25·0.37·0.46·0.51·0.58·0.61·0.61 · 1.er visible alto ×2.44 ancho ×1.51 dy -0.02 dx +0.00 [fondo se mueve 0.46] | SALE ESCALA ×2.13→1 (achica) + FUNDIDO · 8 cuadros (c1822→c1829) · alfa 0.90·0.80·0.69·0.57·0.45·0.30·0.19·0.08 · opac 0.50·0.50·0.51·0.49·0.40·0.30·0.27·0.28 · 1.er visible alto ×2.13 ancho ×1.23 dy -0.10 dx +0.04 [fondo se mueve 0.25]
c1854–c1901 | «ESTA EDITADO CON ESTA» | y 51 % · 87 px · letra #FDF8F8 | ENTRA ESCALA ×2.38→1 (achica) + DESLIZA ← + FUNDIDO · 7 cuadros (c1853→c1859) · alfa 0.03·0.14·0.36·0.57·0.69·0.80·0.88 · opac 0.50·0.44·0.37·0.48·0.52·0.55·0.59 · 1.er visible alto ×2.38 ancho ×1.73 dy -0.05 dx +0.36 [fondo se mueve 0.26] | SALE SE ARMA (crece a lo ancho: letra/palabra) + FUNDIDO · 7 cuadros (c1898→c1904) · alfa 0.95·0.80·0.62·0.32·0.00·0.00·0.00 · opac 0.92·0.78·0.60·0.33·0.57·0.56·0.59 · 1.er visible alto ×1.99 ancho ×0.80 dy +0.07 dx +0.07 [fondo se mueve 0.46]
c1882–c1900 | «HERRAMIENTA» | y 57 % · 132 px · letra #DA615D | ENTRA FUNDIDO · 7 cuadros (c1877→c1883) · alfa 0.26·0.41·0.53·0.64·0.72·0.79·0.87 · opac 0.30·0.37·0.44·0.46·0.49·0.53·0.58 · 1.er visible alto ×1.50 ancho ×1.02 dy +0.23 dx +0.00 [piso 0.05 sin el texto] | SALE FUNDIDO · 4 cuadros (c1898→c1901) · alfa 0.95·0.77·0.57·0.30 · opac 0.80·0.60·0.47·0.30 · 1.er visible alto ×1.02 ancho ×1.00 dy +0.01 dx +0.00 [fondo se mueve 0.49]
Entran y salen en ≤ 1 cuadro (22): c85–c103 «ECOMO» (CORTE / CON EL CORTE (c104)) · c273–c350 «CLAUDE» (CORTE / CON EL CORTE (c351)) · c274–c350 «PASO1» (CORTE / CON EL CORTE (c351)) · c280–c302 «米» (CORTE / sin medida (el texto no se separa del fondo)) · c547–c709 «GRABADO» (CORTE / CORTE) · c547–c709 «MATERIAL» (CORTE / CORTE) · c609–c611 «ERENCIAS» (CORTE / CORTE) · c616–c619 «REFERENCIAS» (CORTE / CORTE) · c724–c1265 «PASO 2» (CORTE / CON EL CORTE (c1266)) · c845–c902 «米» (sin medida (el texto no se separa del fondo) / sin medida (el texto no se separa del fondo)) · c846–c850 «UNAS» (CORTE / CORTE) · c849–c970 «UNAS CUANTAS» (CORTE / CORTE) · c1012–c1030 «QUE» (sin medida (el texto no se separa del fondo) / CORTE) · c1033–c1036 «IZAS!» (CORTE / CORTE) · c1277–c1335 «#FFE3DF» (CORTE / CORTE) · c1279–c1707 «PASO3» (CORTE / CORTE) · c1293–c1332 «DEFINE TU ESTILO» (CORTE / CORTE) · c1382–c1387 «EN INSTAGRAM?» (CORTE / CORTE) · c1383–c1395 «ARTE SOLO» (CORTE / CORTE) · c1436–c1456 «MI» (CORTE / CORTE) · c1497–c1555 «5» (CORTE / CORTE) · c1680–c1707 «PROMPT + TUS SKILLS» (CORTE / CORTE)

## Tipografía por ESTILO de texto — RECORTES CERRADOS para mirar (Read de cada .png: son chicos)
estilo = alto de renglón OCR ±12 px (lienzo 1920) + franja y ±150 px · n = renglones OCR de ese estilo en el video
modelo local `fuente_texto.py` (Storia): se informa SÓLO si su lectura «tal cual» y «tinta» coinciden; con texto de color o
sobre fondo movido falla (v15: todo «ZillaSlabHighlight 0,97») → la familia la decide quien MIRA el recorte.
- alto≈88 px · y≈749 · n=1059 · «PASO» (32.33 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e7_5_32.33.png`
- alto≈80 px · y≈749 · n=1059 · «PASO» (40.67 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e7_5_40.67.png`
- alto≈39 px · y≈310 · n=1035 · «VIDEOS» (33.03 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e3_2_33.03.png`
- alto≈39 px · y≈234 · n=1035 · «ViDEOS» (35.07 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e3_2_35.07.png`
- alto≈33 px · y≈525 · n=850 · «REFERENCIAYESTASSKILLS:» (55.93 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e3_4_55.93.png`
- alto≈38 px · y≈554 · n=850 · «PANTALLA→» (30.63 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e3_4_30.63.png`
- alto≈38 px · y≈481 · n=837 · «ESTOSVIDEOSPASOAPASO» (55.43 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e3_3_55.43.png`
- alto≈36 px · y≈412 · n=837 · «SUELTAAQUTUSVIDEOSENBRUTO» (52.93 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e3_3_52.93.png`
- alto≈351 px · y≈1101 · n=1 · «COMO» (2.87 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e29_7_2.87.png`
- alto≈291 px · y≈1136 · n=1 · «EMPEZAR» (60.60 s) · modelo: no concluyente · recorte `analisis/refs-carteles-2026-10-29\v23\fuentes\e24_8_60.60.png`
