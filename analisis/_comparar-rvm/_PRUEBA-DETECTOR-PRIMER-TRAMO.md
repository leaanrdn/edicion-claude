# Prueba: detector barato del PRIMER tramo con producto (09-10, sesión 4, agente detector-primer-tramo) — INFORME PARCIAL

Prototipos en `analisis/_comparar-rvm/detector/` (no se tocó `matte_matanyone.py` ni `capa_objeto.py`). GPU libre al medir (14-18 %). Clips a 720x1280, 180 cuadros (H4N 135).

## Hallazgos que cambian la verdad
1. **El detector de hoy cuesta ~500 ms por cuadro MIRADO, y es el isnet**: `onnxruntime` sólo tiene `CPUExecutionProvider` (isnet-general-use, 1024x1024 en CPU = 500 ms). La pose (YOLO) son 11 ms. Los «85 ms/cuadro» son 510 ms / 6.
2. **La «verdad sin producto» estaba mal.** Gemini (caja del frasco, `gemini-flash-latest`, + recorte al frasco en SUSC 20 y 80) ve el frasco con gotero: **SUSC F3 en 9 de 9 cuadros (0-160)**, **GOTAS F1 desde el cuadro 60** (60/90/120/150), **H4-N en 0-75** (no en 90/105/120). Sin producto de verdad: sólo **F4 y LEJO F4** (6 de 6 cuadros «no»). El detector de hoy (cada 6) sólo dispara en H4-D (24-102) y en H4-N en UN cuadro (42); denso (cada cuadro): H4-D 22-103, H4-N 40-44, SUSC 79 (1 cuadro). Es decir: **hoy el tramo de H4-N (27-63) deja el frasco de los cuadros 0-26 y 63-75 sin SAM, y SUSC/GOTAS nunca llevan SAM aunque tienen frasco** (no verificado cuánto se nota en la alfa; sólo lo mediría con verdad de frasco en esos clips).
3. `leer_frames.py --local` NO funciona en `.venv-matanyone` (transformers 5.5 pide huggingface-hub<2, hay 2.0.0). Usé Gemini.

## Tabla (medido, GPU libre; ms = sólo el detector, sin decodificar ni RVM)
| | hoy (isnet+pose, cada 6) | A mosaico (15, 12 casillas, 1024 px) | B1 YOLO COCO v8s recorte-persona 640 | B1 v8m recorte 960 | B2 vocabulario abierto | B3 propio |
|---|---|---|---|---|---|---|
| ms por cuadro MIRADO | 510 | ~0,8-1,1 s por mosaico (12 cuadros) ≈ 70-90 | 11,5 (v8n 11,1; v8s full 1280: 9,7) | 14,7 | NO PROBADO | NO HECHO |
| ms por cuadro del clip (180 cuad.) | 85 (cada 6) | 4,7 (sin producto) a 32 (H4-D, con 8 llamadas de refinado de 0,5 s) | paso 3: 3,8 · paso 1: 11,5 | paso 3: 4,9 | – | – |
| H4-D entrada / salida (Gemini: visible 24..105; no en 12 ni 120; hoy denso 22-103) | 24 / 102 | 22 / 103 (idéntico al denso) | 27 / 111 (paso 3) · 27 / 113 (paso 1) | 24 / 111 | – | – |
| H4-N (Gemini: frasco 0..75, no en 90) | 42 (un cuadro) | NO ve (hoy no lo ve en 45) | 0 / 60 (paso 3), 0 / 77 (paso 1) | 0 / 69 | – | – |
| SUSC (Gemini: frasco 0..160) | no dispara | 1 falso en 30 (nativo) | 0 / 18 (paso 3), 0 / 164 (paso 1, min 3) | 0 / 18 | – | – |
| F4 y LEJO (sin producto de verdad) | 0 falsos | LEJO: 1 muestra falsa a 1024 px (se descarta confirmando con 1 llamada de hoy, +0,5 s); F4: 0 | 0 falsos | 0 falsos | – | – |
| GOTAS (Gemini: frasco desde 60) | no dispara | 1 muestra (90) a 1024 | 2 aciertos sueltos, sin tramo | tramo 36-51 (antes del frasco de Gemini) | – | – |
| Caja como arranque de SAM, H4-D (frasco medio / peor; hoy 93,8 / 83,7) | no medido con caja | NO MEDIDO (falló el cálculo de la caja) | **91,5 % / 83,1 %** (cuadro 24); SAM 108 ms/cuad con objeto | 31,7 % / 17,9 % (la caja del cuadro 24 arrancó SAM sobre otra cosa) | – | – |
| IoU de la caja con la de Gemini (aciertos) | – | – | 92 % (v8s), 96 % (v8m) | 96 % | – | – |
| Pesos | – | – | yolov8n 6,5 MB · v8s 22,6 MB · v8m 52,1 MB (AGPL-3.0, GitHub ultralytics/assets v8.3.0) | | yolov8s-worldv2 25,9 MB (AGPL-3.0): sólo corre con sus 80 clases COCO | |

Tiempo para 1:30 (2700 cuadros) — EXTRAPOLADO, no hay crudo largo medido: hoy ≈ 230 s (85 ms x 2700); mosaico ≈ 15 mosaicos x 1 s + refinado 4-8 s ≈ 20-25 s si no hay producto (≈ 9 ms/cuadro), se detiene al cerrar el 1.er tramo; YOLO COCO paso 3 ≈ 900 cuadros x 11,5 ms ≈ 10 s (3,8 ms/cuadro); paso 1 ≈ 31 s.

## Lectura
- **YOLO COCO (bottle) recorte-persona 640, cada 3 cuadros** es lo mejor: 11,5 ms por cuadro mirado (3,8 ms/cuadro del clip), encuentra el frasco donde el detector de hoy no (H4-N desde el 0, SUSC desde el 0), 0 falsos en los 2 clips sin producto, caja con IoU 92 % contra Gemini, y SAM arrancado desde su caja da 91,5 / 83,1 (hoy 93,8 / 83,7; peor cuadro = el 24 igual). Salida unos 8 cuadros tarde en H4-D (111 vs 103-105): SAM sigue dentro del tramo, no daña.
- **Mosaico** reproduce al detector de hoy (22/103 en H4-D) pero hereda sus ciegos (H4-N, SUSC) y cuesta 5-10x más que YOLO; sólo vale si se quiere conservar la regla de la placa.
- Frágil: arrancar SAM desde la caja del PRIMER cuadro de entrada (v8m, cuadro 24: 31,7 %) → usar la caja de un cuadro con confianza alta dentro del tramo (la regla `yolo_tramo.py` toma la mejor de los 3 primeros aciertos; falló con v8m, anduvo con v8s) y propagar hacia atrás.

## No hecho / abierto
- Vocabulario abierto: YOLO-World necesita el paquete `clip` (git); el instalador fue DENEGADO por el permiso (código de GitHub) y `transformers` está roto (hf-hub 2.0). Sólo corre con COCO. Requiere decisión de Leandro si se quiere.
- YOLO propio (3): NO entrenado; la condición («1 y 2 fallan en la entrada») no se dio: COCO encontró la entrada en H4-D, H4-N y SUSC.
- Caja de mosaico → SAM, 1:30 real, frasco con SAM en H4-N/SUSC/GOTAS (no hay verdad con máscara), afinar el disparo (paso 3 pierde ~3 cuadros de salida/entrada).
