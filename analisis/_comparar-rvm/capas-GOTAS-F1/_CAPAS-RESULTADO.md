# RVM con capas (opción C: SAM 2.1 tiny) — F1.mp4 90-96 s

Tramo 1080x1920 @ 30/1, 180 cuadros, procesado a 720x1280. **GPU COMPARTIDA** al medir (tiempos orientativos).
Objeto en el 1er cuadro: 0.00 % del cuadro (0 = entra después).

| recorte | objeto cubierto (medio / peor) | fondo colado (medio / máx., % cuadro) | huecos internos (medio / máx., % cuadro) |
|---|---|---|---|
| recorte ACTUAL (MatAnyone 2 + gate) | s/d | 0.00 % / 0.06 % | 0.072 % / 0.253 % |
| RVM solo | s/d | 0.00 % / 0.00 % | 1.501 % / 5.820 % |
| RVM ∪ SAM (sin relleno) | s/d | 0.00 % / 0.00 % | 1.501 % / 5.820 % |
| RVM ∪ SAM + fill_holes | s/d | 1.37 % / 5.17 % | 0.000 % / 0.000 % |

- RVM solo vs actual: IoU 98.3 % medio / 96.0 % peor · sobra 0.82 % medio / 2.02 % máx. del cuadro

- RVM ∪ SAM + fill_holes vs actual: IoU 95.7 % medio / 87.9 % peor · sobra 2.32 % medio / 6.79 % máx. del cuadro

| costo | actual | RVM ∪ SAM |
|---|---|---|
| tiempo total | 136.2 s (757 ms/cuadro) | 81.0 s proceso entero (450 ms/cuadro) |
| desglose capas | — | análisis(placa+control) 40.7 s · RVM 2.6 s · SAM (carga 0.4 s aparte) 30.4 s = 169 ms/cuadro |
| SAM por dentro | — | detectar (RVM+isnet cada 6) 20.8 s · propagar 0.0 s (0 cuadros propagados, 0 ms c/u) · 0 objeto(s) sumado(s) |
| VRAM pico (nvidia-smi) | 2622 MB | 3802 MB (torch SAM 609 MB) |
| RAM pico | 5247 MB | 5052 MB |
