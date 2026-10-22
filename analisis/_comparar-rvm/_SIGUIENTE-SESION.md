# Recorte RVM + SAM — siguiente sesión (checkpoint 10-10, agente recorte-yolo, sesión 5)

Plan: `_PLAN-RVM-RAPIDO-Y-CAPAS.md` · alternativas: `_ALTERNATIVAS-OBJETO-EN-MANO.md` · detector: `_PRUEBA-DETECTOR-PRIMER-TRAMO.md`. Estándar = RVM + SAM; MatAnyone DORMIDO.
PRIORIDAD de Leandro: FRASCO entero y estable en TODOS los cuadros (mirar el PEOR); colado secundario; meta ≤25 ms/cuadro SÓLO recorte (RVM+detectar+seguir).

## Historial (una línea por sesión)
- S1 (09-10 tarde): default RVM+SAM probado de punta a punta (`comparar_rvm_matanyone.py --rapido --reusar --out <dir>`); IoU sin objeto 98,5-99,8; GOTAS: el colado era `fill_holes` del comparador, no SAM.
- S2: `ATRAS=12` (propagar atrás); verdad Gemini H4-D en `_verdad/` (frasco medio/peor: viejo 90,0/75,8 · SAM2+atrás 93,8/83,7); MobileSAM probado: peor y lento, de lado.
- S3: SAM SÓLO en el 1.er tramo con producto (opt-in `--sam-todos-los-tramos`); tramos 2+ con RVM solo (frasco ~31 %, decidido por Leandro). Tiempos con isnet: 96-338 ms/cuadro.
- S4: prototipos en `detector/`: el detector viejo costaba 510 ms/cuadro mirado (isnet CPU) y era ciego en H4-N/SUSC; YOLO COCO v8s sobre recorte de la persona gana.

## SESIÓN 5 (10-10, agente recorte-yolo) — HECHO
Default nuevo: `matte_matanyone.py --detector yolo` (viejo pose+isnet = `--detector isnet`): YOLO COCO v8s (`modelos/yolov8s.pt`) sobre el recorte de la persona, 640 px, cada 3 cuadros → tramo (huecos ≤1,0 s unidos, ≥2 aciertos, ±0,5 s) → SAM 2.1 arrancado con la CAJA de mayor confianza de los 4 primeros aciertos + propagación atrás hasta el inicio (`capa_objeto.seguir_objeto_caja`). Backups `_bak_*_sesion5.py`. Recetas en `scripts/_RECETAS.md`; imprevistos en `IMPREVISTOS.md` (10-10, AGENTE recorte-yolo).
Medido (GPU libre 2 GB/4 %; `_correr_sesion5.sh`, tabla con `tabla_sesion3.py`): ms/cuadro = (RVM+detector + objeto)/cuadros del clip.
| clip | prom. | con objeto | tramo YOLO | Gemini | falsos / IoU sin obj |
|---|---|---|---|---|---|
| F4 | 24 | – | ninguno | sin producto | 0 / 99,77 |
| LEJO-F4 | 17 | – | ninguno | sin producto | 0 / 99,65 (gate B rojo = falso conocido) |
| GOTAS-F1 | 17 | – | ninguno (2 aciertos sueltos) | frasco desde 60 | no lo ve / 99,69 |
| H4-D | 137 | 145 | 12-129 (aciertos 27-111) | 24-105 | frasco medio/peor 91,3/82,5, 3 de 6 <90 % (viejo 90,0/75,8; SAM2+máscara isnet 93,8/83,7) |
| H4-N | 86 | 118 | 0-78 | 0-75 | cubre 79,6/74,6 % de la caja YOLO (viejo 76,2/68,0) |
| SUSC-F3 | 136 | 124 | 0-174 (97 % del clip) | 0-160 | cubre 97,2/82,1 % de la caja (viejo 94,2/66,6) |
Crudo real `FOUNDER-R2-GON-CRUDOS/F6.mp4` (84 s, 2532 cuadros): recorte 43,5 s = **17,2 ms/cuadro** (RVM+YOLO 34,5 s; YOLO 8,6 ms por cuadro mirado; SAM 1.er tramo 54 cuadros = 9,0 s); 11 tramos con producto, SAM sólo en el 1.º. Todo `matte_matanyone`: 210 s (análisis 52 · empalme+x264 51,5 · gate 36 · control 9).
**Meta ≤25 ms: se cumple en clips sin objeto y en el crudo largo; NO en clips de 6 s con producto (SAM ~120-145 ms/cuadro con objeto, incluye jpg y carga). Igual es 2-4x más rápido que S3 (338→137, 224→86) y ve H4-N/SUSC, por eso queda de default.** MUESTRAS: `Downloads/MUESTRA-recorte-H4N-yolo.mp4`, `MUESTRA-recorte-SUSC-yolo.mp4` (ANTES MatAnyone | AHORA YOLO+SAM, zoom al frasco).

## 10-10 COORDINADOR — Leandro: «primer tramo de mentra en mano, yolo y sam. todo lo demás RVM»
Muestras fuera del torso hechas (`muestra_fuera_torso.py`). Leandro NO pidió seguir mejorando el frasco → queda el plan. Cambio: **YOLO se corta al cerrar el 1.er tramo** (`pasada_rvm`, `a.yolo_corte`). F6 84 s: 76 cuadros mirados (antes 844), mismo tramo 159-213 y arranque, recorte 38,7 s = 15,3 ms/cuadro (antes 17,2), todo 3 min 30 s, «OK: recorte estable». Salida `_crudo90b/`.

## ABIERTO (en espera; no relanzar sin que Leandro lo pida)
(a) Frasco H4-D bajó 93,8→91,3 medio (cuadros 36/50 en 85 %): arrancar con la CAJA es peor que con la máscara de isnet; más cajas-prompt no ayudan (`detector/sam_multi.py`). Probar caja+punto o máscara de la caja con MobileSAM como prompt. (b) SAM 120-145 ms/cuadro con objeto: stride 2 o menos cuadros extraídos (necesita OK de Leandro). (c) Tramos 2+ con RVM solo (frasco ~31 %): decisión de Leandro vigente; en el crudo hay 10 tramos así. (d) GOTAS: YOLO no ve el frasco (queda RVM solo). (e) Gate B LEJO F4: declarar o afinar. (f) YOLO-World/YOLO propio: no hizo falta.
