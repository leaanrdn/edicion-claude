# Diagnostico de limites de plano (R68), generado por limites_eval.py --diag

Senales: maximo en +-0,25 s del limite de la verdad.

## Por que se perdia cada limite (solo `transiciones_video`, 119/121) y que lo recupera
- jj3 22,0 y jj3 118,7: DISOLVENCIAS entre renders oscuros (Leandro lo confirmo con video). No hay impulso (imp 7,7 y 1,45), la ventana gemela
  da 2,3-2,6 (el fondo llega a 2,8), la media de gris casi no cambia. Los ve TransNetV2 (tn_s 0,47 a 22,07 y 0,83 a 118,87; tn_a=1,0 durante
  mas de 1 s en 118,7) y el ECR a 22,0 (0,70). Causa: gradual + oscuro.
- jj1 3,87 (entrada de un insert con apertura): impulso 32 (lo ve tv) pero gem3 2,6 porque la apertura (zoom/desenfoque) mantiene el cuadro
  cambiando 0,5 s; parcial (par 0,52). Clasificado «parcial» por la grilla. jj1 5,4 (insert->full): imp 7,2, gem3 4,7, par 0,34: evidencia
  floja (1,5 pts) hasta bajar el piso de la grilla a 0,3. Causa: parcial.
- jj3 7,1 (barra de luz): imp 9,2, gem3 2,8, ecr6 0,74, par 0,90; el limite es el INICIO de la luz (7,1; los cortes de tv caen en 7,2-7,3).
- jj7 18,0 vs 18,37: el impulso (56 niveles, TransNet 0,9) esta en 18,37 (cuadro 551); en ~18,03 no hay limite (solo un candidato par 0,47).
- jj2 0,8: corte exacto (impulso 74); sigue una APERTURA del plano que entra (d 5,4 -> 2,5 durante 0,5 s), no una transicion (criterio de
  Leandro: si el efecto modifica solo el plano que entra, es su apertura).
- jj5 hook (planos de 0,4-0,5 s con PIP): los cuenta toda la fusion (5/5 en jj5; 6 limites).
- jj6 0,47 (full->insert, imp 40 pero gem3 4,0) y jj6 9,03/11,57: parciales con gem3 4-6; los ve tv e imp.
- Limites de MAS (detector propio, 4 confirmados): jj1 62,67 · jj3 4,6 · jj4 33,0 · jj7 26,6 (saltos moderados, imp 9-30; jj7 26,6 es un
  destello sin cambio de escena: gem3 2,3, tn 0,01). Todos dudosos, ninguno verificado.
- Sin TransNetV2 la fusion confirmada pierde jj3 22,0, jj3 118,7 y jj1 3,87 (118/121); con la union amplia solo jj3 118,7 (120/121).

| ref | t verdad | tipo verdad | de>a | detectado (offset s) | tipo det. | puntos | fuentes | imp | gem3 | gem10 | ecr6 | par | tn_s | tn_a |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| jj1 | 1.63 | parcial | split_h>split_h | 1.63 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 40.69 | 16.13 | 12.92 | 0.10 | 0.42 | 0.34 | 0.27 |
| jj1 | 2.87 | parcial | split_h>split_h | 2.87 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 36.54 | 11.00 | 10.33 | 0.10 | 0.45 | 0.38 | 0.29 |
| jj1 | 3.87 | parcial | split_h>insert | 3.87 (+0.00) | parcial | 3.0 | imp+par+tn_s+tv | 32.66 | 2.64 | 2.22 | 0.49 | 0.52 | 0.45 | 0.37 |
| jj1 | 5.4 | parcial | insert>full | 5.33 (-0.07) | gradual | 2.0 | gem3+gem6+imp+tv | 7.19 | 4.71 | 2.50 | 0.11 | 0.34 | 0.07 | 0.08 |
| jj1 | 10.47 | seco | full>full | 10.47 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 30.93 | 13.00 | 10.22 | 0.23 | 0.86 | 0.96 | 0.91 |
| jj1 | 14.7 | parcial | full>split_h | 14.7 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 70.85 | 30.40 | 14.94 | 0.24 | 0.91 | 0.97 | 0.86 |
| jj1 | 19.07 | parcial | split_h>split_h | 19.07 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 30.44 | 19.10 | 7.98 | 0.15 | 0.42 | 0.45 | 0.45 |
| jj1 | 24.1 | parcial | split_h>full | 24.1 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 16.22 | 13.55 | 6.01 | 0.14 | 0.48 | 0.51 | 0.44 |
| jj1 | 26.9 | parcial | full>split_h | 26.9 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 21.92 | 10.75 | 8.16 | 0.14 | 0.49 | 0.54 | 0.36 |
| jj1 | 29.4 | parcial | split_h>full | 29.4 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 63.96 | 32.65 | 13.97 | 0.29 | 0.93 | 0.99 | 0.95 |
| jj1 | 31.33 | seco | full>full | 31.33 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 66.71 | 31.76 | 7.62 | 0.64 | 0.95 | 0.97 | 0.94 |
| jj1 | 33.43 | seco | full>full | 33.43 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 33.02 | 16.84 | 8.77 | 0.67 | 0.91 | 0.97 | 0.88 |
| jj1 | 37.7 | parcial | full>split_h | 37.7 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 15.02 | 10.05 | 6.75 | 0.12 | 0.35 | 0.36 | 0.25 |
| jj1 | 40.93 | parcial | split_h>split_h | 40.93 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 39.66 | 10.70 | 5.83 | 0.31 | 0.41 | 0.45 | 0.43 |
| jj1 | 44.8 | parcial | split_h>split_h | 44.8 (+0.00) | parcial | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 21.28 | 10.50 | 3.75 | 0.25 | 0.48 | 0.64 | 0.58 |
| jj1 | 49.2 | parcial | split_h>full | 49.2 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 82.73 | 27.38 | 18.05 | 0.24 | 0.94 | 0.99 | 0.99 |
| jj1 | 53.13 | seco | full>full | 53.13 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 93.13 | 29.39 | 15.74 | 0.31 | 0.94 | 0.99 | 0.97 |
| jj1 | 56.07 | parcial | full>split_h | 56.07 (+0.00) | parcial | 4.5 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 28.52 | 18.16 | 6.73 | 0.12 | 0.44 | 0.64 | 0.54 |
| jj1 | 61.13 | parcial | split_h>apilado | 61.13 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 115.94 | 36.41 | 15.44 | 0.29 | 0.93 | 0.99 | 0.97 |
| jj1 | 66.2 | parcial | apilado>full | 66.2 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 87.26 | 33.93 | 28.25 | 0.26 | 0.89 | 0.96 | 0.90 |
| jj2 | 0.8 | seco | full>full | 0.8 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 58.69 | 18.93 | 9.93 | 0.84 | 0.92 | 0.91 | 0.97 |
| jj2 | 5.1 | gradual | full>full | 5.1 (+0.00) | seco | 4.5 | ecr6+imp+par+tn_s+trans+tv | 37.49 | 3.24 | 1.60 | 0.96 | 0.93 | 0.55 | 0.51 |
| jj2 | 7.97 | seco | full>full | 7.97 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 32.93 | 10.53 | 5.40 | 0.48 | 0.92 | 0.99 | 0.97 |
| jj2 | 12.77 | seco | full>full | 12.77 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 44.48 | 13.74 | 10.85 | 0.25 | 0.95 | 0.96 | 0.89 |
| jj2 | 15.73 | seco | full>full | 15.73 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 52.02 | 35.52 | 19.63 | 0.44 | 0.92 | 0.99 | 0.95 |
| jj2 | 18.27 | seco | full>full | 18.27 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 47.90 | 25.82 | 9.33 | 0.48 | 0.72 | 0.95 | 0.83 |
| jj2 | 20.73 | seco | full>full | 20.73 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 30.81 | 29.26 | 13.19 | 0.51 | 0.91 | 0.98 | 0.96 |
| jj2 | 22.97 | seco | full>full | 22.97 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 55.02 | 35.61 | 24.98 | 0.24 | 0.97 | 0.99 | 0.96 |
| jj3 | 1.63 | seco | full>full | 1.63 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 16.93 | 23.93 | 14.01 | 0.49 | 0.87 | 0.96 | 0.86 |
| jj3 | 3.4 | seco | full>full | 3.4 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 17.64 | 22.59 | 15.19 | 0.48 | 0.82 | 0.98 | 0.91 |
| jj3 | 5.6 | seco | full>full | 5.6 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 25.39 | 30.96 | 17.70 | 0.68 | 0.85 | 0.99 | 0.94 |
| jj3 | 6.6 | seco | full>full | 6.6 (+0.00) | seco | 4.5 | ecr6+gem10+gem3+gem6+imp+par+tn_s+tv | 11.72 | 14.26 | 6.71 | 0.78 | 0.72 | 0.74 | 0.42 |
| jj3 | 7.1 | gradual | full>full | 7.2 (+0.10) | seco | 3.0 | ecr6+gem16+imp+par+trans+tv | 9.22 | 2.78 | 2.62 | 0.74 | 0.90 | 0.09 | 0.12 |
| jj3 | 9.1 | seco | full>full | 9.1 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 65.82 | 19.44 | 15.23 | 0.53 | 0.92 | 0.99 | 0.97 |
| jj3 | 10.2 | seco | full>full | 10.2 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 54.26 | 38.20 | 15.66 | 0.37 | 0.94 | 0.98 | 0.95 |
| jj3 | 12.07 | seco | full>full | 12.07 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 66.36 | 31.55 | 18.09 | 0.43 | 0.92 | 0.99 | 0.98 |
| jj3 | 13.9 | seco | full>full | 13.9 (+0.00) | parcial | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 55.98 | 12.23 | 10.87 | 0.48 | 0.54 | 0.92 | 0.73 |
| jj3 | 15.8 | seco | full>full | 15.8 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 111.93 | 34.42 | 25.61 | 0.50 | 0.77 | 1.00 | 0.97 |
| jj3 | 18.1 | seco | full>full | 18.1 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 68.89 | 26.82 | 21.60 | 0.35 | 0.75 | 0.98 | 0.93 |
| jj3 | 22.0 | gradual | full>full | 22.067 (+0.07) | gradual | 3.5 | ecr6+imp+tn_s | 7.70 | 2.57 | 2.01 | 0.70 | 0.00 | 0.47 | 0.60 |
| jj3 | 25.17 | seco | full>full | 25.17 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 35.18 | 15.24 | 8.85 | 0.44 | 0.74 | 0.93 | 0.85 |
| jj3 | 29.23 | seco | full>full | 29.23 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 37.58 | 25.86 | 13.61 | 0.54 | 0.92 | 1.00 | 0.99 |
| jj3 | 33.6 | seco | full>full | 33.6 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 38.26 | 32.52 | 22.90 | 0.53 | 0.87 | 0.98 | 0.95 |
| jj3 | 34.97 | seco | full>full | 34.97 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 51.93 | 17.53 | 10.03 | 0.61 | 0.90 | 0.99 | 0.95 |
| jj3 | 36.33 | seco | full>full | 36.33 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 57.45 | 21.66 | 9.99 | 0.50 | 0.84 | 0.98 | 0.93 |
| jj3 | 37.7 | seco | full>full | 37.7 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 44.98 | 25.53 | 25.28 | 0.58 | 0.93 | 0.99 | 0.96 |
| jj3 | 41.77 | seco | full>full | 41.77 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 80.89 | 49.84 | 35.79 | 0.42 | 0.91 | 0.99 | 0.96 |
| jj3 | 45.43 | seco | full>full | 45.43 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 59.65 | 35.39 | 23.15 | 0.57 | 0.91 | 1.00 | 0.97 |
| jj3 | 48.5 | seco | full>full | 48.5 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 67.24 | 27.35 | 26.46 | 0.82 | 0.97 | 0.99 | 0.97 |
| jj3 | 51.7 | seco | full>full | 51.7 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 87.35 | 33.56 | 21.01 | 0.64 | 0.83 | 0.99 | 0.95 |
| jj3 | 55.53 | seco | full>full | 55.53 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 80.45 | 38.83 | 25.82 | 0.27 | 0.91 | 0.99 | 0.97 |
| jj3 | 58.87 | seco | full>full | 58.87 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 56.55 | 26.88 | 17.18 | 0.41 | 0.92 | 0.98 | 0.91 |
| jj3 | 60.97 | seco | full>full | 60.97 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 80.79 | 20.10 | 18.26 | 0.39 | 0.90 | 0.99 | 0.94 |
| jj3 | 63.83 | seco | full>full | 63.83 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 58.97 | 30.30 | 16.51 | 0.33 | 0.92 | 0.99 | 0.97 |
| jj3 | 65.63 | seco | full>full | 65.63 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 49.66 | 33.97 | 21.45 | 0.28 | 0.92 | 1.00 | 0.98 |
| jj3 | 67.27 | seco | full>full | 67.27 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 94.47 | 48.00 | 32.38 | 0.26 | 0.91 | 0.99 | 0.97 |
| jj3 | 70.63 | seco | full>full | 70.63 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 29.18 | 34.61 | 18.21 | 0.36 | 0.95 | 0.99 | 0.98 |
| jj3 | 73.57 | seco | full>full | 73.57 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 17.76 | 14.61 | 6.50 | 0.21 | 0.79 | 0.96 | 0.88 |
| jj3 | 76.3 | seco | full>full | 76.3 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 43.57 | 32.24 | 15.45 | 0.55 | 0.93 | 1.00 | 0.98 |
| jj3 | 79.2 | seco | full>full | 79.2 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 82.63 | 42.46 | 25.16 | 0.42 | 0.90 | 0.99 | 0.97 |
| jj3 | 83.27 | seco | full>full | 83.27 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 32.33 | 23.10 | 14.70 | 0.63 | 0.90 | 0.98 | 0.87 |
| jj3 | 87.33 | seco | full>full | 87.33 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 154.60 | 62.83 | 35.11 | 0.52 | 0.97 | 1.00 | 0.99 |
| jj3 | 89.33 | seco | full>full | 89.33 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 53.73 | 22.20 | 11.64 | 0.54 | 0.87 | 0.98 | 0.94 |
| jj3 | 91.43 | seco | full>full | 91.43 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 38.87 | 27.66 | 12.75 | 0.45 | 0.89 | 0.98 | 0.93 |
| jj3 | 95.03 | seco | full>full | 95.03 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 36.00 | 17.06 | 16.65 | 0.29 | 0.85 | 0.94 | 0.76 |
| jj3 | 97.53 | seco | full>full | 97.53 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 29.87 | 25.17 | 20.45 | 0.23 | 0.81 | 0.97 | 0.94 |
| jj3 | 103.57 | seco | full>full | 103.57 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 23.24 | 10.95 | 5.69 | 0.60 | 0.73 | 0.93 | 0.87 |
| jj3 | 105.63 | parcial | full>split_v | 105.63 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 43.23 | 16.03 | 12.15 | 0.25 | 0.76 | 0.90 | 0.83 |
| jj3 | 110.07 | parcial | split_v>full | 110.07 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 85.99 | 34.98 | 21.85 | 0.36 | 0.88 | 0.99 | 0.98 |
| jj3 | 112.07 | seco | full>full | 112.07 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 48.40 | 29.46 | 15.36 | 0.58 | 0.83 | 0.99 | 0.95 |
| jj3 | 115.97 | seco | full>full | 115.97 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 35.90 | 40.73 | 31.56 | 0.49 | 0.96 | 1.00 | 0.99 |
| jj3 | 118.7 | gradual | full>full | 118.633 (-0.07) | parcial | 1.0 | par | 1.45 | 2.33 | 2.75 | 0.37 | 0.50 | 0.83 | 0.99 |
| jj3 | 122.27 | seco | full>full | 122.27 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 29.39 | 19.60 | 14.19 | 0.32 | 0.92 | 0.99 | 0.95 |
| jj3 | 124.73 | seco | full>full | 124.73 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 22.93 | 27.65 | 12.04 | 0.53 | 0.92 | 0.99 | 0.95 |
| jj3 | 127.1 | seco | full>full | 127.1 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 19.81 | 21.41 | 7.39 | 0.52 | 0.89 | 0.98 | 0.92 |
| jj3 | 129.77 | seco | full>full | 129.77 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 23.04 | 20.47 | 14.45 | 0.26 | 0.83 | 0.98 | 0.92 |
| jj3 | 131.63 | seco | full>full | 131.63 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 41.50 | 23.92 | 11.55 | 0.37 | 0.88 | 0.98 | 0.92 |
| jj3 | 133.77 | seco | full>full | 133.77 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 74.15 | 38.30 | 28.98 | 0.37 | 0.89 | 0.99 | 0.97 |
| jj3 | 136.83 | seco | full>full | 136.83 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 78.50 | 27.09 | 23.13 | 0.35 | 0.88 | 0.98 | 0.91 |
| jj3 | 138.63 | seco | full>full | 138.63 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 88.81 | 30.52 | 22.69 | 0.37 | 0.91 | 0.98 | 0.90 |
| jj3 | 139.8 | seco | full>full | 139.8 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 88.14 | 38.26 | 25.58 | 0.44 | 0.91 | 0.98 | 0.92 |
| jj3 | 143.87 | seco | full>full | 143.87 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 26.74 | 59.35 | 24.78 | 0.44 | 0.94 | 1.00 | 0.99 |
| jj4 | 1.9 | seco | full>full | 1.9 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 111.36 | 60.25 | 44.06 | 0.32 | 0.98 | 1.00 | 0.98 |
| jj4 | 3.9 | seco | full>full | 3.93 (+0.03) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 42.99 | 21.13 | 9.60 | 0.39 | 0.90 | 0.96 | 0.90 |
| jj4 | 5.6 | seco | full>full | 5.57 (-0.03) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 27.05 | 25.83 | 13.23 | 0.49 | 0.92 | 0.96 | 0.88 |
| jj4 | 8.1 | seco | full>full | 8.13 (+0.03) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 52.89 | 36.99 | 20.07 | 0.41 | 0.89 | 1.00 | 0.98 |
| jj4 | 12.2 | seco | full>full | 12.2 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 80.18 | 30.32 | 19.26 | 0.52 | 0.86 | 0.99 | 0.97 |
| jj4 | 14.6 | seco | full>full | 14.6 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 92.38 | 28.66 | 19.49 | 0.47 | 0.86 | 1.00 | 0.99 |
| jj4 | 17.8 | seco | full>full | 17.77 (-0.03) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 72.42 | 20.49 | 15.35 | 0.23 | 0.85 | 0.97 | 0.92 |
| jj4 | 21.7 | seco | full>full | 21.7 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 89.19 | 24.09 | 23.58 | 0.51 | 0.94 | 0.99 | 0.96 |
| jj4 | 23.8 | seco | full>full | 23.77 (-0.03) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 47.85 | 27.19 | 20.59 | 0.39 | 0.90 | 0.99 | 0.94 |
| jj4 | 26.2 | seco | full>full | 26.17 (-0.03) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 26.14 | 21.06 | 15.02 | 0.20 | 0.87 | 0.96 | 0.82 |
| jj4 | 28.8 | seco | full>full | 28.8 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 92.08 | 39.41 | 23.81 | 0.65 | 0.94 | 0.98 | 0.94 |
| jj4 | 31.4 | seco | full>full | 31.4 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 51.55 | 20.51 | 15.67 | 0.35 | 0.79 | 0.95 | 0.90 |
| jj4 | 34.9 | seco | full>full | 34.93 (+0.03) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 205.12 | 31.36 | 20.18 | 0.58 | 0.98 | 0.99 | 0.98 |
| jj5 | 0.43 | parcial | pip>pip | 0.43 (+0.00) | seco | 4.5 | gem10+gem3+gem6+imp+par+tn_s+tv | 119.33 | 45.39 | 39.91 | 0.23 | 0.82 | 0.98 | 0.85 |
| jj5 | 0.97 | parcial | pip>pip | 0.97 (+0.00) | seco | 4.0 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 109.98 | 32.85 | 31.58 | 0.25 | 0.79 | 0.80 | 0.41 |
| jj5 | 1.43 | parcial | pip>pip | 1.43 (+0.00) | seco | 4.0 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 139.84 | 40.22 | 40.20 | 0.23 | 0.76 | 0.68 | 0.28 |
| jj5 | 1.97 | parcial | pip>pip | 1.97 (+0.00) | seco | 4.0 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 181.06 | 55.39 | 53.35 | 0.43 | 0.73 | 0.87 | 0.43 |
| jj5 | 2.5 | parcial | pip>full | 2.5 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 213.69 | 39.12 | 24.62 | 0.53 | 0.94 | 0.97 | 0.89 |
| jj6 | 0.47 | parcial | full>insert | 0.47 (+0.00) | parcial | 2.75 | gem3+imp+tn_s+tv | 39.91 | 4.02 | 1.85 | 0.43 | 0.31 | 0.18 | 0.25 |
| jj6 | 2.43 | parcial | insert>full | 2.43 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 44.46 | 33.25 | 15.07 | 0.26 | 0.94 | 0.99 | 0.97 |
| jj6 | 4.57 | seco | full>full | 4.57 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 36.63 | 20.95 | 19.01 | 0.26 | 0.97 | 0.98 | 0.89 |
| jj6 | 5.13 | seco | full>full | 5.13 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 50.01 | 53.19 | 36.25 | 0.44 | 0.89 | 0.99 | 0.95 |
| jj6 | 6.47 | seco | full>full | 6.47 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 190.72 | 52.26 | 41.27 | 0.33 | 0.90 | 0.99 | 0.96 |
| jj6 | 7.13 | parcial | full>insert | 7.13 (+0.00) | parcial | 2.0 | gem10+gem16+gem3+gem6+imp+tv | 41.02 | 10.75 | 9.73 | 0.05 | 0.23 | 0.09 | 0.06 |
| jj6 | 9.03 | parcial | insert>insert | 9.03 (+0.00) | parcial | 2.75 | gem10+gem3+gem6+imp+tn_s+tv | 29.96 | 6.01 | 3.04 | 0.17 | 0.23 | 0.26 | 0.28 |
| jj6 | 11.57 | parcial | insert>full | 11.57 (+0.00) | parcial | 3.5 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 38.45 | 10.72 | 5.00 | 0.11 | 0.27 | 0.45 | 0.31 |
| jj6 | 14.1 | gradual | full>full | 14.1 (+0.00) | seco | 5.5 | ecr6+gem16+imp+par+tn_s+trans+tv | 25.74 | 2.84 | 2.97 | 0.79 | 0.89 | 0.70 | 0.72 |
| jj6 | 15.53 | seco | full>full | 15.53 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 78.93 | 50.56 | 35.13 | 0.39 | 0.92 | 1.00 | 0.97 |
| jj6 | 16.97 | seco | full>full | 16.97 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 144.24 | 51.67 | 30.04 | 0.43 | 0.96 | 1.00 | 0.98 |
| jj6 | 23.4 | parcial | full>insert | 23.4 (+0.00) | parcial | 5.5 | ecr6+gem10+gem3+gem6+imp+par+tn_s+tv | 126.34 | 8.01 | 3.01 | 0.50 | 0.52 | 0.87 | 0.71 |
| jj6 | 25.67 | parcial | insert>full | 25.67 (+0.00) | parcial | 4.0 | gem10+gem16+gem3+gem6+imp+tn_s+tv | 51.82 | 16.08 | 10.62 | 0.06 | 0.34 | 0.57 | 0.44 |
| jj6 | 35.93 | seco | full>full | 35.93 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 112.31 | 32.79 | 27.90 | 0.47 | 0.80 | 0.97 | 0.92 |
| jj6 | 38.57 | seco | full>full | 38.57 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 98.36 | 27.15 | 18.37 | 0.55 | 0.85 | 0.97 | 0.93 |
| jj7 | 4.8 | parcial | full>split_h | 4.8 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 25.60 | 29.11 | 17.18 | 0.27 | 0.96 | 0.99 | 0.97 |
| jj7 | 7.97 | parcial | split_h>full | 7.97 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 48.55 | 15.68 | 11.07 | 0.33 | 0.89 | 0.98 | 0.95 |
| jj7 | 11.13 | seco | full>full | 11.13 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 165.64 | 43.96 | 32.82 | 0.62 | 0.94 | 1.00 | 0.99 |
| jj7 | 14.3 | seco | full>full | 14.3 (+0.00) | seco | 5.5 | ecr6+gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 135.72 | 27.51 | 12.25 | 0.63 | 0.86 | 0.99 | 0.96 |
| jj7 | 18.37 | seco | full>full | 18.37 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 15.32 | 10.32 | 5.97 | 0.45 | 0.84 | 0.94 | 0.80 |
| jj7 | 22.43 | seco | full>full | 22.43 (+0.00) | seco | 4.5 | gem10+gem16+gem3+gem6+imp+par+tn_s+tv | 38.43 | 30.19 | 23.00 | 0.40 | 0.94 | 0.98 | 0.92 |

## Limites de MAS (candidatos con puntos >= 2 que no estan en la verdad a +-0,25 s)

| ref | t | tipo | puntos | fuentes | imp | gem3 | gem10 | ecr6 | par | tn_s |
|---|---|---|---|---|---|---|---|---|---|---|
| jj1 | 62.667 | parcial | 2.25 | gem10+gem16+gem6+imp+tn_s | 11.36 | 3.79 | 3.76 | 0.07 | 0.12 | 0.21 |
| jj3 | 4.6 | parcial | 2.75 | gem10+gem16+gem6+imp+tn_s+tv | 9.63 | 2.69 | 4.15 | 0.32 | 0.34 | 0.17 |
| jj4 | 33.0 | parcial | 4.0 | gem10+gem6+imp+tn_s | 8.84 | 3.71 | 3.21 | 0.35 | 0.42 | 0.44 |
| jj7 | 26.6 | parcial | 2.5 | gem16+imp+tv | 29.75 | 2.33 | 2.48 | 0.04 | 0.38 | 0.01 |
