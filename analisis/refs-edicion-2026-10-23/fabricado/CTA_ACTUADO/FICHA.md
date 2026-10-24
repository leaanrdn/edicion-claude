# CTA_ACTUADO — card de comentario que se tipea (réplica de v15 9,5-11,8 s)

## Recursos independientes (se usan solos o juntos)
- **CARD DE COMENTARIO QUE SE TIPEA** · card blanca 940×340 con comentario REAL (avatar, «Replying to»), entra desde abajo (5 cuadros, blur 18→0, sube 120 px) y se tipea ~0,047 s/letra con cursor negro · CTA a comentarios («te lo dicen estos comentarios»). Solo, con cualquier sub.
- **SUB FINO CON UNA PALABRA BOLD** · Poppins Regular 40 px blanco, «comentarios» Poppins Bold, SECO, salta de y=1010 a y=1068 al aparecer la card · tramo del CTA. ⚠ choca con: una sola lectura (sub y card simultáneos).
- **Qué es**: card blanca con comentario REAL (`comments/Mi mamá durmió del tirón, gracias.png`: avatar real, «Replying to carlos.consultor») que entra desde abajo con blur y se tipea; sub fino con una palabra bold.
- **Cuándo**: «te lo dicen estos comentarios» (17,12-19,46 s del clip F03).
- **Dónde**: card 940x340 centro y=1300 (sobre torso/manos); sub centrado y=975, bajo el mentón (≈870). Cara libre.
- **Tiempos**: entrada 17,45 s (5 cuadros, ease-out cúbico, blur 18→0, sube 120 px, alfa 0→1); tipeo 17,85-19,40 s ≈ 0,047 s/letra (el clip termina a 19,5; un poco menos que el 0,05 pedido); cursor negro.
- **Letra**: sub **Poppins Regular 40 px** (ref «and I will go ahead» = 390 px) blanco con sombra, «comentarios» en **Poppins Bold**; card: Poppins Regular 52 negro. CARD SIN CAMBIOS (aprobada). **G2: sub SECO; las 2 1.as frases en y=1010 y «estos comentarios» salta a y=1068, pegada al borde sup. de la card (la ref sube «just comment» ~85 px al aparecer la card).** Faltan, declarados: panel-documento scrolleando, botón ↑ y 3.ª línea bajo la card.
- **Cómo se hizo**: `_scripts/cta_letterbox.py c`; capas en `ESPEC.md`.
- **Regla/gate**: `cards_presentes`; sub y card = 2 lecturas simultáneas.
- **Costo**: ~15 s CPU.
- **Diferencia con la ref**: la ref parte el sub arriba y abajo de la card y tipea 1 palabra a 0,11 s/letra; nosotros 1 renglón arriba y 33 letras a 0,047 s. F03 es 720x1280 escalado (algo blando).

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,20 s -> **3,32 s**; termina con «comentarios» (voz termina 19,42). Script `_scripts/g10_cta.py c` (copia del anterior, sin tocar el resto).
- solo +0,12 s de silencio final.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Sub «y no te lo digo yo» sin coma. Script `g12_cta.py c`.
