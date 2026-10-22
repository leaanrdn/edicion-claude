# RVM solo vs. nuestro sistema — F4.mp4 10-16 s

Tramo 720x1280 @ 30/1, 180 cuadros, procesado a 720x1280 los dos.

| medida | nuestro sistema (MatAnyone 2 + RVM + isnet + pose + gate) | RVM solo |
|---|---|---|
| Tiempo total (6 s de video) | 101.2 s | 2.5 s (+ 2.0 s de carga) |
| Por cuadro | 562 ms (todo el proceso) | 9.7 ms de modelo · 14 ms con leer/escribir |
| VRAM pico | 2952 MB | 337 MB (torch 139 MB) |
| RAM pico del proceso | 3096 MB | (dentro de este proceso) |
| Resultado del gate | OK: recorte estable, persona y objeto en mano enteros | sin gate |
| Coincidencia (IoU medio / peor) | referencia | 99.7 % / 99.3 % (cuadro 116) |
| RVM deja FONDO de más (medio / máx.) | — | 0.14 % / 0.36 % del cuadro |
| RVM deja AFUERA lo que nosotros conservamos | — | 0.02 % / 0.21 % del cuadro |
| Borde semitransparente (pelo/dedos) | 1.35 % del cuadro | 1.24 % del cuadro |
| Temblor del borde (cambio medio entre cuadros, 0-255) | 38.38 | 35.32 |
