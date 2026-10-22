# RVM con capas (opción C: SAM 2.1 tiny) — H4-N.mp4 8.5-14.5 s

Tramo 1080x1920 @ 30/1, 135 cuadros, procesado a 720x1280. **GPU COMPARTIDA** al medir (tiempos orientativos).
Objeto en el 1er cuadro: 0.00 % del cuadro (0 = entra después).

| recorte | objeto cubierto (medio / peor) | fondo colado (medio / máx., % cuadro) | huecos internos, todo el cuadro (medio / máx.) | ANILLO: huecos a ≤12 px del objeto de SAM |
|---|---|---|---|---|
| recorte ACTUAL (MatAnyone 2 + gate) | 100 % / 100 % (n=1) | 0.02 % / 0.30 % | 0.107 % / 0.608 % | 0.023 % / 0.497 % (n=46) |
| RVM solo | 0 % / 0 % (n=1) | 0.00 % / 0.00 % | 0.121 % / 0.976 % | 0.118 % / 0.975 % (n=46) |
| RVM ∪ SAM (sin relleno) | 78 % / 78 % (n=1) | 0.01 % / 0.30 % | 0.085 % / 0.714 % | 0.012 % / 0.112 % (n=46) |
| RVM ∪ SAM + fill_holes a secas | 100 % / 100 % (n=1) | 0.05 % / 0.32 % | 0.000 % / 0.000 % | 0.000 % / 0.000 % (n=46) |
| RVM ∪ SAM + relleno junto al objeto (`unir_capas`) | 100 % / 100 % (n=1) | 0.01 % / 0.30 % | 0.078 % / 0.711 % | 0.000 % / 0.000 % (n=46) |

- RVM solo vs actual: IoU 99.3 % medio / 97.2 % peor · sobra 0.20 % medio / 0.44 % máx. del cuadro

- fill_holes a secas vs actual: IoU 99.3 % medio / 97.9 % peor · sobra 0.26 % medio / 0.85 % máx. del cuadro

- unir_capas vs actual: IoU 99.3 % medio / 97.4 % peor · sobra 0.20 % medio / 0.61 % máx. del cuadro

| costo | actual | RVM ∪ SAM |
|---|---|---|
| tiempo total | 81.1 s (601 ms/cuadro) | 78.9 s proceso entero (585 ms/cuadro) |
| desglose capas | — | análisis(placa+control) 42.1 s · RVM 2.9 s · SAM (carga 0.6 s aparte) 28.8 s = 213 ms/cuadro |
| SAM por dentro | — | detectar (RVM+isnet cada 6) 17.5 s · propagar 5.6 s (93 cuadros propagados, 60 ms c/u) · 1 objeto(s) sumado(s) |
| VRAM pico (nvidia-smi) | 4 MB | 1441 MB (torch SAM 777 MB) |
| RAM pico | 5303 MB | 4516 MB |
