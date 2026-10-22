# RVM con capas (opción C: SAM 2.1 tiny) — H4-D.mp4 8.5-14.5 s

Tramo 1080x1920 @ 30/1, 180 cuadros, procesado a 720x1280. **GPU COMPARTIDA** al medir (tiempos orientativos).
Objeto en el 1er cuadro: 0.00 % del cuadro (0 = entra después).

| recorte | objeto cubierto (medio / peor) | fondo colado (medio / máx., % cuadro) | huecos internos, todo el cuadro (medio / máx.) | ANILLO: huecos a ≤12 px del objeto de SAM |
|---|---|---|---|---|
| recorte ACTUAL (MatAnyone 2 + gate) | 97 % / 81 % (n=11) | 0.28 % / 2.65 % | 0.060 % / 0.389 % | 0.024 % / 0.306 % (n=156) |
| RVM solo | 0 % / 0 % (n=11) | 0.00 % / 0.00 % | 0.121 % / 2.177 % | 0.130 % / 1.926 % (n=156) |
| RVM ∪ SAM (sin relleno) | 95 % / 86 % (n=11) | 0.24 % / 2.43 % | 0.115 % / 0.661 % | 0.058 % / 0.281 % (n=156) |
| RVM ∪ SAM + fill_holes a secas | 97 % / 88 % (n=11) | 0.30 % / 2.91 % | 0.000 % / 0.000 % | 0.000 % / 0.000 % (n=156) |
| RVM ∪ SAM + relleno junto al objeto (`unir_capas`) | 97 % / 88 % (n=11) | 0.30 % / 2.91 % | 0.000 % / 0.015 % | 0.000 % / 0.000 % (n=156) |

- RVM solo vs actual: IoU 96.9 % medio / 92.9 % peor · sobra 0.20 % medio / 0.43 % máx. del cuadro

- fill_holes a secas vs actual: IoU 99.1 % medio / 97.1 % peor · sobra 0.28 % medio / 1.14 % máx. del cuadro

- unir_capas vs actual: IoU 99.1 % medio / 97.1 % peor · sobra 0.28 % medio / 1.14 % máx. del cuadro

| costo | actual | RVM ∪ SAM |
|---|---|---|
| tiempo total | 146.3 s (813 ms/cuadro) | 104.1 s proceso entero (578 ms/cuadro) |
| desglose capas | — | análisis(placa+control) 40.0 s · RVM 2.6 s · SAM (carga 0.6 s aparte) 54.4 s = 302 ms/cuadro |
| SAM por dentro | — | detectar (RVM+isnet cada 6) 20.3 s · propagar 20.0 s (246 cuadros propagados, 81 ms c/u) · 2 objeto(s) sumado(s) |
| VRAM pico (nvidia-smi) | 3000 MB | 3878 MB (torch SAM 902 MB) |
| RAM pico | 5146 MB | 5156 MB |
