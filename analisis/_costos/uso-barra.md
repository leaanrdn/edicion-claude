# Barra de uso semanal → calibración de `plan_1pct_eq`

Medido 2026-11-13 18:25 con `scripts/analisis/calibrar_uso.py` · la vara dice hoy 1 % = 14.0 M EQ_MODELO (ESTIMADO) · disco: 2070 transcripciones de 8 carpetas de proyecto, 129045 mensajes; 1338 copias del mismo mensaje en otro archivo (51.8 M EQ_MODELO) se cuentan UNA vez.

## Lecturas de la barra (MEDIDO, píxeles)

| # | hora | ventana (desde → reset) | **% barra** | relleno px | riel px | resolución | filas centrales | captura |
|---|---|---|---|---|---|---|---|---|
| 1 | 12-11 18:24 | 07-11 16:00 → 14-11 16:00 | **35.98 %** | 143.86 | 399.86 | 0.250 %/px (± ½ px = ± 0.125 %) | [56, 57] | `uso-barra/2026-11-12-1824.png` |
| 2 | 13-11 18:25 | 07-11 16:00 → 14-11 16:00 | **42.98 %** | 171.86 | 399.86 | 0.250 %/px (± ½ px = ± 0.125 %) | [53, 54] | `uso-barra/2026-11-13-1825.png` |

## (a) Desde el reset hasta cada lectura — DEDUCIDO (supone 0 % justo en el reset; ventana = 7 d)

| # | % barra | EQ_MODELO | **1 % = EQ_MODELO** | banda (± ½ px) | 1 % = EQ | 1 % = CRUDO | pasos | mezcla (EQ_MODELO) |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.98 % | 528.8 M | **14.7 M** | 14.6 M–14.7 M | 10.9 M | 75.3 M | 17913 | Opus 58 % · Sonnet 42 % |
| 2 | 42.98 % | 610.7 M | **14.2 M** | 14.2 M–14.3 M | 10.3 M | 70.0 M | 19954 | Opus 63 % · Sonnet 37 % |

## (b) Entre dos lecturas de la misma ventana — MEDIDO

| tramo | Δ % barra | EQ_MODELO | **1 % = EQ_MODELO** | banda (± ½ px) | 1 % = EQ | 1 % = CRUDO | pasos | mezcla (EQ_MODELO) |
|---|---|---|---|---|---|---|---|---|
| #1 → #2 | 7.00 ± 0.25 % | 81.9 M | **11.7 M** | 11.3 M–12.1 M | 7.1 M | 42.8 M | 2041 | Opus 91 % · Sonnet 9 % |

## Qué unidad sigue mejor a la barra

Hace falta ≥ 3 lecturas (hay 2); por ahora, con el historial de Desktop (abajo, DEDUCIDO).
⚠ la mezcla cambió entre tramos (Opus 58–91 % del EQ_MODELO) y mueve el resultado: dispersión con EQ (sin precio por modelo) 21 % vs con EQ_MODELO 11 % → EQ_MODELO la compensa (el precio por modelo explica la diferencia).
Historial de Desktop (DEDUCIDO, 28 trozos de ≥ 5 %): EQ_MODELO 22 % · EQ 28 % · CRUDO 34 % → EQ_MODELO.
⚠ Desktop: la mezcla cambió entre tramos (Opus 43–100 % del EQ_MODELO) y mueve el resultado: dispersión con EQ (sin precio por modelo) 28 % vs con EQ_MODELO 22 % → EQ_MODELO la compensa (el precio por modelo explica la diferencia).

## Lo que el disco no ve → «1 %» sale MÁS BAJO que el real

La barra cuenta TODO el uso de la cuenta; acá sólo se suman las transcripciones de Claude Code de esta PC. No se ven: chats de claude.ai (web, Claude Desktop, celular) · sesiones de Claude Code en la nube · Claude Code en otras máquinas · lo que se borró del disco. Ese uso sube la barra sin sumar tokens → cada «1 % =» de arriba es un PISO (lo real es ≥). Con muchos tramos, el más alto es el que menos uso invisible tuvo.
- Piso con las capturas (ΔEQ_MODELO ÷ (Δ% + banda)): **≥ 14.6 M** (captura reset → #1).
- Piso con el historial de Desktop (DEDUCIDO, enteros ± 1 %): ≥ 14.6 M (08-11 13:53 → 11-11 01:53, 6 → 13 %). 8 de 28 trozos dan < 70 % del más alto: ahí faltó ≥ 30 % del uso en el disco (uso invisible) o la muestra de Desktop era vieja.

## Historial de Claude Desktop (`plan-usage-history.json`) — DEDUCIDO: enteros ± ½ %, sin píxeles

| semana (reset) | muestras | última | % | EQ_MODELO | **1 % = EQ_MODELO** | 1 % = EQ | 1 % = CRUDO | mezcla |
|---|---|---|---|---|---|---|---|---|
| 17-10 16:00 | 4 | 17-10 10:29 | 46 % | 528.3 M | **11.5 M** | 8.7 M | 58.5 M | Opus 54 % · Sonnet 46 % |
| 24-10 16:00 | 12 | 24-10 03:02 | 55 % | 746.8 M | **13.6 M** | 10.2 M | 67.8 M | Opus 56 % · Sonnet 44 % |
| 31-10 16:00 | 8 | 30-10 17:39 | 81 % | 1103.6 M | **13.6 M** | 9.6 M | 54.9 M | Opus 69 % · Sonnet 31 % |
| 07-11 16:00 | 15 | 07-11 13:30 | 74 % | 839.5 M | **11.3 M** | 6.8 M | 41.0 M | Opus 94 % · Sonnet 6 % |
| 14-11 16:00 | 12 | 13-11 14:15 | 42 % | 584.8 M | **13.9 M** | 10.2 M | 69.3 M | Opus 61 % · Sonnet 39 % |

| trozo (Δ ≥ 5 %) | Δ % | EQ_MODELO | **1 % = EQ_MODELO** | banda (± ½ px) | 1 % = EQ | 1 % = CRUDO | pasos | mezcla (EQ_MODELO) |
|---|---|---|---|---|---|---|---|---|
| 10-10 16:00 → 15-10 13:43 | 0 → 32 % | 426.3 M | **13.3 M** | 12.9 M–13.8 M | 10.3 M | 69.6 M | 17793 | Opus 50 % · Sonnet 50 % |
| 15-10 13:43 → 16-10 12:24 | 32 → 37 % | 71.5 M | **14.3 M** | 11.9 M–17.9 M | 10.0 M | 67.2 M | 2714 | Opus 67 % · Sonnet 33 % |
| 16-10 12:24 → 17-10 10:29 | 37 → 46 % | 30.5 M | **3.4 M** | 3.1 M–3.8 M | 2.2 M | 14.4 M | 889 | Opus 73 % · Sonnet 27 % |
| 17-10 16:00 → 19-10 03:10 | 0 → 9 % | 119.5 M | **13.3 M** | 11.9 M–14.9 M | 8.9 M | 56.4 M | 4150 | Opus 73 % · Sonnet 27 % |
| 19-10 03:10 → 20-10 12:14 | 9 → 22 % | 161.2 M | **12.4 M** | 11.5 M–13.4 M | 9.5 M | 61.2 M | 5783 | Opus 52 % · Sonnet 48 % |
| 20-10 12:14 → 21-10 11:26 | 22 → 29 % | 95.2 M | **13.6 M** | 11.9 M–15.9 M | 9.6 M | 66.9 M | 3299 | Opus 66 % · Sonnet 34 % |
| 21-10 11:26 → 22-10 14:41 | 29 → 40 % | 147.2 M | **13.4 M** | 12.3 M–14.7 M | 10.9 M | 75.7 M | 6606 | Sonnet 57 % · Opus 43 % |
| 22-10 14:41 → 22-10 23:18 | 40 → 45 % | 74.7 M | **14.9 M** | 12.4 M–18.7 M | 10.2 M | 70.9 M | 2370 | Opus 71 % · Sonnet 29 % |
| 22-10 23:18 → 24-10 03:02 | 45 → 55 % | 149.1 M | **14.9 M** | 13.6 M–16.6 M | 12.0 M | 76.9 M | 5105 | Sonnet 56 % · Opus 44 % |
| 24-10 16:00 → 25-10 15:07 | 0 → 5 % | 85.2 M | **17.0 M** | 14.2 M–21.3 M | 11.1 M | 76.5 M | 2184 | Opus 79 % · Sonnet 21 % |
| 25-10 15:07 → 26-10 00:34 | 5 → 10 % | 68.9 M | **13.8 M** | 11.5 M–17.2 M | 9.9 M | 62.6 M | 2040 | Opus 63 % · Sonnet 37 % |
| 26-10 00:34 → 26-10 17:33 | 10 → 20 % | 146.3 M | **14.6 M** | 13.3 M–16.3 M | 10.1 M | 59.1 M | 3763 | Opus 72 % · Sonnet 28 % |
| 26-10 17:33 → 27-10 20:45 | 20 → 31 % | 150.8 M | **13.7 M** | 12.6 M–15.1 M | 10.2 M | 54.7 M | 3546 | Opus 62 % · Sonnet 38 % |
| 27-10 20:45 → 29-10 12:13 | 31 → 71 % | 531.3 M | **13.3 M** | 13.0 M–13.6 M | 9.6 M | 53.9 M | 15159 | Opus 65 % · Sonnet 35 % |
| 29-10 12:13 → 29-10 23:25 | 71 → 80 % | 105.7 M | **11.7 M** | 10.6 M–13.2 M | 7.2 M | 36.0 M | 2460 | Opus 92 % · Sonnet 8 % |
| 31-10 16:00 → 01-11 02:11 | 0 → 6 % | 77.1 M | **12.9 M** | 11.0 M–15.4 M | 8.2 M | 51.4 M | 2539 | Opus 87 % · Sonnet 13 % |
| 01-11 02:11 → 02-11 00:31 | 6 → 15 % | 112.0 M | **12.4 M** | 11.2 M–14.0 M | 8.1 M | 52.0 M | 3596 | Opus 84 % · Sonnet 16 % |
| 02-11 00:31 → 03-11 18:12 | 15 → 29 % | 134.8 M | **9.6 M** | 9.0 M–10.4 M | 5.6 M | 30.8 M | 3256 | Opus 95 % · Sonnet 5 % |
| 03-11 18:12 → 04-11 15:18 | 29 → 36 % | 74.0 M | **10.6 M** | 9.2 M–12.3 M | 6.1 M | 35.1 M | 1763 | Opus 100 % |
| 04-11 15:18 → 05-11 04:13 | 36 → 45 % | 124.9 M | **13.9 M** | 12.5 M–15.6 M | 8.0 M | 47.5 M | 3034 | Opus 100 % |
| 05-11 04:13 → 05-11 17:25 | 45 → 55 % | 113.4 M | **11.3 M** | 10.3 M–12.6 M | 6.7 M | 42.2 M | 3098 | Opus 100 % |
| 05-11 17:25 → 06-11 00:33 | 55 → 63 % | 71.0 M | **8.9 M** | 7.9 M–10.1 M | 5.3 M | 31.9 M | 1919 | Opus 100 % |
| 06-11 00:33 → 07-11 13:30 | 63 → 74 % | 132.3 M | **12.0 M** | 11.0 M–13.2 M | 7.4 M | 43.5 M | 3386 | Opus 86 % · Sonnet 14 % |
| 07-11 16:00 → 08-11 13:53 | 0 → 6 % | 63.3 M | **10.6 M** | 9.0 M–12.7 M | 6.2 M | 34.2 M | 1442 | Opus 97 % · Sonnet 3 % |
| 08-11 13:53 → 11-11 01:53 | 6 → 13 % | 116.8 M | **16.7 M** | 14.6 M–19.5 M | 12.8 M | 93.3 M | 4114 | Opus 51 % · Sonnet 49 % |
| 11-11 01:53 → 12-11 12:55 | 13 → 28 % | 220.9 M | **14.7 M** | 13.8 M–15.8 M | 11.6 M | 81.8 M | 8337 | Sonnet 53 % · Opus 47 % |
| 12-11 12:55 → 12-11 20:07 | 28 → 37 % | 141.8 M | **15.8 M** | 14.2 M–17.7 M | 11.4 M | 77.4 M | 4487 | Opus 64 % · Sonnet 36 % |
| 12-11 20:07 → 13-11 14:15 | 37 → 42 % | 41.9 M | **8.4 M** | 7.0 M–10.5 M | 4.8 M | 26.1 M | 910 | Opus 100 % |

## Vara (`plan_1pct_eq`)

Con `--aplicar` escribiría `plan_1pct_eq` = 11700000 y la nota «MEDIDO 2026-11-13 · lecturas #1 (12-11 18:24, 35.98 %) → #2 (13-11 18:25, 42.98 %): Δ 7.00 % · ΔEQ_MODELO 81.9 M → 1 % = 11.7 M (banda 11.3–12.1 M por ± ½ px). PISO: el disco no ve claude.ai/Desktop/celular, nube ni otras máquinas. scripts/analisis/calibrar_uso.py» (+ backup en `_viejos/`).
