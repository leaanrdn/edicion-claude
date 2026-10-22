# RVM con capas (opción C: SAM 2.1 tiny) — tramo.mp4 0-6 s

Tramo 720x1280 @ 30/1, 180 cuadros, procesado a 720x1280. **GPU COMPARTIDA** al medir (tiempos orientativos).
Objeto en el 1er cuadro: 0.00 % del cuadro (0 = entra después).

| recorte | objeto cubierto (medio / peor) | fondo colado (medio / máx., % cuadro) | huecos internos (medio / máx., % cuadro) |
|---|---|---|---|
| recorte ACTUAL (MatAnyone 2 + gate) | s/d | 0.00 % / 0.01 % | 0.046 % / 0.495 % |
| RVM solo | s/d | 0.00 % / 0.00 % | 0.027 % / 0.401 % |
| RVM ∪ SAM (sin relleno) | s/d | 0.00 % / 0.00 % | 0.027 % / 0.401 % |
| RVM ∪ SAM + fill_holes | s/d | 0.02 % / 0.30 % | 0.000 % / 0.000 % |

- RVM solo vs actual: IoU 99.6 % medio / 99.0 % peor · sobra 0.14 % medio / 0.29 % máx. del cuadro

- RVM ∪ SAM + fill_holes vs actual: IoU 99.6 % medio / 98.6 % peor · sobra 0.16 % medio / 0.57 % máx. del cuadro

| costo | actual | RVM ∪ SAM |
|---|---|---|
| tiempo total | 104.3 s (579 ms/cuadro) | 82.9 s proceso entero (461 ms/cuadro) |
| desglose capas | — | análisis(placa+control) 37.9 s · RVM 3.4 s · SAM (carga 0.5 s aparte) 32.2 s = 179 ms/cuadro |
| SAM por dentro | — | detectar (RVM+isnet cada 6) 21.7 s · propagar 0.0 s (0 cuadros propagados, 0 ms c/u) · 0 objeto(s) sumado(s) |
| VRAM pico (nvidia-smi) | 2582 MB | 3592 MB (torch SAM 609 MB) |
| RAM pico | 4884 MB | 4922 MB |
