# R64 · c4 — prompts OMNI para los planos a reemplazar (2026-09-24)

> Pedido de Leandro sobre `FINAL CLAUDE/R64-c4.mp4`: reemplazar las posiciones **1, 4 y 6** y el plano de **0:23/24**.
> **Criterio (Leandro):** el plano se va si tiene **mucho espacio sin un protagonista** (sin punto focal atractivo) **y poco
> movimiento** (sin acción). Por eso cada prompt pide: **el sujeto llenando el cuadro** (primer plano / plano medio corto) +
> **una acción visible desde el primer segundo**, que en el montaje sólo se usan **≤3 s** del clip.
> Un prompt único por plano (imagen + video, formato Omni). UGC sin movimiento de cámara; el 3D abre con el movimiento de cámara.
> Reglas de la casa aplicadas: interior y de día · boca cerrada (b-roll mudo) · sin mirar a cámara (ACTING) · sin texto.
> **c4-R5 se suma a los cuatro pedidos:** su reemplazo provisorio del banco (hombre apoyado en la silla) también falla el criterio.

| id | tramo en c4 | la voz dice | hoy (provisorio del banco) |
|---|---|---|---|
| c4-R1 | 0,00–2,60 | «Esto es lo que le pasa al pitido en el oído de una persona» | hombre en el escritorio, mano al oído |
| c4-R2 | 6,13–8,10 | «Porque hay gente que se despierta» | mujer revolviendo cajones |
| c4-R3 | 10,87–13,33 | «Arranca el día con ese ruido metido en la cabeza» | hombre abriendo un cajón en la cocina |
| c4-R4 | 23,40–25,00 | «Y mientras no se trabaje eso,» | cabeza dorada con anillos (3D) |
| c4-R5 | 25,00–27,43 | «se instala y cada mañana cuesta más arrancar» | hombre apoyado en la silla |

---

### c4-R1 · 0,00–2,60 · UGC (acting)
```
ugc, iphone shot, vertical 9:16. Close-up of a 45-year-old man's face and shoulder filling the frame, living room at daytime, soft morning light. He suddenly flinches, squeezes his eyes shut and presses his palm hard against his ear, shaking his head slightly, mouth closed, not looking at the camera. Static camera. Silent b-roll, no dialogue, no text, no ui.
```

### c4-R2 · 6,13–8,10 · UGC (acting)
```
ugc, iphone shot, vertical 9:16. Close-up of a 50-year-old woman lying in bed, her face and the pillow filling the frame, bedroom in bright morning daylight. Her eyes snap open, she frowns and lifts her head off the pillow, one hand going to her ear, mouth closed, not looking at the camera. Static camera. Silent b-roll, no dialogue, no text, no ui.
```

### c4-R3 · 10,87–13,33 · UGC (acting)
```
ugc, iphone shot, vertical 9:16. Medium close-up of a 55-year-old man at the kitchen counter in the morning, filling the frame, pouring hot water from a kettle into a mate gourd. Mid-pour he stops, sets the kettle down and presses two fingers to his temple, eyes closed, mouth closed, not looking at the camera. Static camera. Silent b-roll, no dialogue, no text, no ui.
```

### c4-R4 · 23,40–25,00 · 3D (estilo 1, mismo look que el nervio rojo de 15,6 s)
```
3d digital representation, vertical 9:16. Side profile of a translucent human head filling the frame, light background, the inner ear glowing red. Fast push-in toward the ear as red pulses spread from the ear along the nerve into the brain and the red glow grows wider with each pulse. Silent b-roll, no dialogue, no text, no ui.
```

### c4-R5 · 25,00–27,43 · UGC (acting)
```
ugc, iphone shot, vertical 9:16. Medium close-up of a 60-year-old woman sitting on the edge of her bed, filling the frame, bedroom in morning daylight. She rubs her face with both hands, sighs and pushes herself up to stand with visible effort, mouth closed, not looking at the camera. Static camera. Silent b-roll, no dialogue, no text, no ui.
```

**Al recibirlos:** quitar la marca de agua (`scripts/marca_agua/quitar_marca_gemini.py`) → `R64/c4/src/r1…r5_*.mp4` → cambiar el `clip`
de ese beat en `c4/edit/storyboard.json` (el `t` no se toca) → `build_av.py` → **re-aplicar los 3 parches de `timeline.json`** →
`editar.py R64 c4 --desde subs --seguir`.
