# MEDIDAS de las imágenes i1-i5 (medir_imagenes.py, local, 29-10)
Medido por script (OCR RapidOCR + píxeles), sin interpretar. asc = base→topes altos (mayúscula/ascendente) · x = base→mediana de topes. rel = / renglón mayor. interl = base a base / alto asc (sólo renglones apilados) · hueco = tinta a tinta / alto (negativo = descendentes y ascendentes se cruzan). halo = anillo afuera de la letra con el contraste opuesto (contorno = duro y centrado; sombra = corrida o suave; →(dx,dy) px). Detalle: `iN.json`; recorte por renglón: `recortes/iN_rK.png`. Tipografía = modelo local (parecido, no identificación; ZillaSlabHighlight ≈1 = no concluyente): la decide quien mira el recorte.

## i1 · 600x183 · no está en v17-v23 (mejor: v18 0.25, v22 0.25, v23 0.25) → px del recorte · OCR partido por franjas
| renglón | asc · x px | rel asc | ancho px (rel) | interl · hueco | letra · por palabra | halo · contorno int. | tipografía (modelo) |
|---|---|---|---|---|---|---|---|
| «TE ENSENO» | 58 · 57 | 1.00 | 458 (0.97) | — | #FFFFFF · #FFFFFF | — · — | Honk[MORF |
| «EdICIOn De COLOr,» | 37 · 37 | 0.64 | 474 (1.00) | 0.75 · +0.03 | #FFFFFF · #FFFFFF | — · — | ZillaSlabHighlight-Regular 0.51 |
| «en capcul» | 23 · 23 | 0.40 | 140 (0.30) | 0.84 · +0.19 | #F4E3BF · #F5E3BF #F4E3BF | — · — | LibreCaslonText-Italic[wght] 0.68 |
cajas: ninguna medible (texto sobre imagen movida o el fondo liso llega a 2 bordes del recorte)
alineación: «TE ENSENO…» derecha

## i2 · 455x155 · no está en v17-v23 (mejor: v23 0.11) → px del recorte
| renglón | asc · x px | rel asc | ancho px (rel) | interl · hueco | letra · por palabra | halo · contorno int. | tipografía (modelo) |
|---|---|---|---|---|---|---|---|
| «1.6M» | 14 · 14 | 0.52 | 37 (0.10) | — | #EFF0E8 · #EFF0E8 | — · — | Redacted-Regular 0.88 |
| «2.6M» | 13 · 13 | 0.49 | 39 (0.10) | — | #F0F0F3 · #F0EEF4 #F1F0F4 | — · — | Redacted-Regular 0.71 |
| «1.5M» | 11 · 8 | 0.40 | 36 (0.09) | — | #BFC0B4 · #A5C0E2 #C8BAA6 #96ACB8 | — · — | Redacted-Regular 0.90 |
| «4 Meta Ads that convert» | 26 · 22 | 0.97 | 384 (1.00) | 2.35 · +1.35 | #FFFFFF · #FFFFFF #FEFEFE | sombra desplazada 5 px →(+0,+4) #020203 suave · — | NewsCycle-Bold 0.21 |
| «(steal t these)» | 27 · 19 | 1.00 | 195 (0.51) | 1.64 · +0.63 | #FFFFFE · #FFFFFE #FFFEFF | — · — | ZillaSlabHighlight-Regular 0.26 |
cajas: «1.6M» #344127 (sd 3.5) padding/alto izq 3.0 der 1.93 arr 0.64 aba 0.71 · radio≈1.7 px · «2.6M» #828189 (sd 10.0) padding/alto izq 3.15 der 1.46 arr 0.77 aba 0.85 · radio≈13.7 px
alineación: «1.6M…» libre

## i3 · 423x112 · no está en v17-v23 (mejor: v19 0.17, v20 0.17) → px del recorte
| renglón | asc · x px | rel asc | ancho px (rel) | interl · hueco | letra · por palabra | halo · contorno int. | tipografía (modelo) |
|---|---|---|---|---|---|---|---|
| «NO TEMUESTRESSOLO» | 19 · 18 | 1.00 | 306 (0.86) | — | #FDFCFB · #FEFCF9 #FDFDFC #FDFCFB #FCFCFC | — · — | MontserratSubrayada-Bold 0.61 |
| «EI cafecito, el cuaderno. la» | 17 · 12 | 0.89 | 356 (1.00) | 1.37 · +0.47 | #F9F7EF · #F7F2E9 #FAF6EC #F9F8F5 #F9F9F7 #FAF6ED #F6F8F9 | — · — | ZillaSlabHighlight-Regular 1.00 |
| «computadora, selfie, el auto,» | 17 · 12 | 0.87 | 356 (1.00) | 1.41 · +0.24 | #F9F6EF · #FAF7F1 #F6F3ED #FAF3EB #FAF5ED | — · — | ZillaSlabHighlight-Regular 1.00 |
cajas: ninguna medible (texto sobre imagen movida o el fondo liso llega a 2 bordes del recorte)
alineación: «NO TEMUESTRESSOL…» centrada

## i4 · 457x146 · no está en v17-v23 (mejor: v17 0.40, v22 0.20) → px del recorte
| renglón | asc · x px | rel asc | ancho px (rel) | interl · hueco | letra · por palabra | halo · contorno int. | tipografía (modelo) |
|---|---|---|---|---|---|---|---|
| «iLa comida rapida es» | 36 · 27 | 1.00 | 391 (1.00) | — | #FDFBFD · #FDFBFD | — · — | ZillaSlabHighlight-Regular 0.99 |
| «comida chatara?» | 36 · 27 | 1.00 | 324 (0.83) | 1.19 · -0.03 | #FCE60E · #FCE60E | — · — | K2D-Medium 0.44 |
cajas: «iLa comida rapid / comida chatara?» #110E11 (sd 4.9) padding/alto izq 0.39 der 0.31 arr 0.47 aba 0.36 · radio≈20.5 px
alineación: «iLa comida rapid…» centrada

## i5 · 464x466 · no está en v17-v23 (mejor: v23 0.33, v19 0.17, v22 0.17) → px del recorte
| renglón | asc · x px | rel asc | ancho px (rel) | interl · hueco | letra · por palabra | halo · contorno int. | tipografía (modelo) |
|---|---|---|---|---|---|---|---|
| «Retencion» | 11 · 11 | 0.39 | 75 (0.26) | — | #F9F3ED · #F9F2EA #FBF7F3 | — · — | ZillaSlabHighlight-Regular 0.34 |
| «SEGUN EL HOOK» | 28 · 27 | 1.00 | 290 (1.00) | 1.18 · -0.11 | #FFFEFD · #FEFEFD #FFFFFD #FFFEFD | — · — | ZillaSlabHighlight-Bold 0.65 |
| «75%» | 20 · 20 | 0.71 | 66 (0.23) | 1.89 · +1.18 | #4FAFEF · #4FAFEF | — · — | Redacted-Regular 0.30 |
| «Exclusividad+identificacion» | 12 · 9 | 0.43 | 226 (0.78) | 1.75 · +1.29 | #FDF9F4 · #FDFAF2 #FDF8F0 #FDF9F5 #FEF8F4 #FDF9F6 #FEF9F4 #FDF8F5 | — · — | ZillaSlabHighlight-Regular 0.74 |
| «0:00» | 7 · 7 | 0.25 | 19 (0.07) | — | #8A8878 · #918E7E #898676 | — · — | Redacted-Regular 0.73 |
| «Retencion» | 12 · 12 | 0.43 | 43 (0.15) | — | #483825 · #483825 | — · — | Redacted-Regular 0.79 |
cajas: «75% / Exclusividad+ide» #2D2317 (sd 5.4) padding/alto izq 0.75 der 0.05 arr 0.95 aba 3.4 · radio≈41.0 px · «0:00» #2C2B15 (sd 9.1) padding/alto izq 2.0 der 13.71 arr 7.71 aba 1.14 · radio≈39.3 px
alineación: «Retencion…» libre

