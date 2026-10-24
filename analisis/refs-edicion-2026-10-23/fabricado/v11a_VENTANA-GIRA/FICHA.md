# FICHA v11a · VENTANA en perspectiva que entra girando, detrás del pelo

## Recursos independientes (se usan solos o juntos)
- **VENTANA EN PERSPECTIVA DETRÁS DEL PELO** · ventana de app oscura 920 px en el hueco sobre la cabeza que entra chica y torcida (escala 0,45→1, giro 9°, 10 cuadros), el pelo tapa su borde inferior, sale 5 cuadros con blur · 0,1 s antes del sustantivo que ilustra, con persona full-screen y hueco libre arriba. Solo.
- **LÍNEA ROJA** · 6 px #FF2828, aparece 0,40 s después, dura 1,4 s · subrayar algo de la ventana. Se usa sola sobre cualquier insert.
- **TEXTO EVENTUAL EN CONJUNTO (serif itálica)** · Instrument Serif Italic amarillo #FFC428 que reemplaza al sub · palabra clave del tramo. ⚠ ≤1 acento; Instrument Serif sólo GRANDE.
- **SUB INTER 700 63 px** · blanco, tramo normal.
- **Qué es:** ventana de app (mock dibujado) en el hueco sobre la cabeza; el pelo tapa su borde inferior. Entra chica y torcida y se endereza.
- **Cuándo:** 0,1 s antes del sustantivo que ilustra (aquí «tele», 2,38 s → entra 2,28 s). Sólo con la persona full-screen y hueco libre arriba.
- **Dónde:** x 80-1000 (920 px), y 89-429; pelo y=291 (la ventana baja 138 px por detrás del pelo, como la ref: 138 px).
- **Tiempos:** entrada 10 cuadros ease-out-cubic (escala 0,45 → 1, perspectiva 30 %, giro 9°); línea roja 0,40 s después, 1,4 s; salida 5 cuadros (blur 1 → 13 px + fundido); total 1,85 s.
- **Letra/colores:** ventana oscura #161920, barra #262A34, Inter 600; línea roja #FF2828 6 px. Sub Inter 700 63 px blanco. Eventual Instrument Serif Italic #FFC428.
- **Cómo se hizo:** `_scripts/lote4.py v11a` (`ventana_tile` PIL + `persp` = `cv2.warpPerspective`; persona delante con el alfa de A).
- **Regla/gate que toca:** `bordes_broll` n/a (es un insert, no b-roll); una sola lectura por tramo (el eventual reemplaza al sub); sombra de la ventana 14 px/0,5.
- **Costo:** 14 s CPU, 0 GPU.
- **Diferencia con la ref:** la línea roja no sobresale de la ventana; sin los 3 chips (A no enumera); contenido de la ventana inventado como mock (no hay UI real de «tele»).

## G10 (23-10) · termina cuando termina de hablar
- Duración: 5,60 s -> **6,50 s**; termina con «oído» (voz termina 8,00). Script `_scripts/g10_v11a.py` (copia del anterior, sin tocar el resto).
- sub agrega «en el oído».
