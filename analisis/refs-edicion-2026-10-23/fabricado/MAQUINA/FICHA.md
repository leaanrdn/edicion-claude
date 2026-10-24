# MAQUINA — sub de arranque tipeado con cursor (réplica fiel de v04 0-3,5 s)

## Recursos independientes (se usan solos o juntos)
- **TIPEO CON CURSOR** · bloque de 2 renglones centrado que se escribe letra a letra (~30 letras/s, pasos irregulares, cursor blanco 4×69 sin parpadeo) siguiendo la voz · arranque (0-3 s) con hook de frase larga. ⚠ choca con: catálogo de animaciones del sub (tipeo no existe).
- **CAÍDA DE BLOQUE** · bloque celeste de 1 renglón que cae 60 px en 15 cuadros (ease-out) · apertura «baja» de las primeras palabras. Solo.
- **SUBE LINEAL** · bloque que sube 45 px lineal en 15-18 cuadros tras un reemplazo SECO · 2.ª palabra del arranque. Solo.
- **TEXTO EVENTUAL EN CONJUNTO (arranque)** · A «Si te despertás» (celeste) → B → C tipeado (blanco + renglón celeste) como secuencia de bloques que se reemplazan SECOS; uno por encuadre, arriba del pelo (baseline a 57-76 px) · primeros 3 s. ⚠ choca con: «1 sola lectura» y sub de la casa.
- **JUMP CUT EN PAUSA** · salto real en la pausa entre frases (9 cuadros fuera, micro-fundido 8 ms), el bloque sale en ese cuadro · cortar silencios. Solo.
- **Qué es**: hook en 2 renglones tipeado letra a letra con cursor; después el sub sigue SECO en 1 renglón arriba del pelo.
- **Cuándo**: sólo el arranque (0-2,6 s), al ritmo de la voz.
- **Dónde**: ARRIBA del pelo, baseline del último renglón a 57 px del pelo medido por cuadro (pelo 331-408, `_scripts/pelo_frames.py`); bloque centrado, renglones alineados a la izquierda, cursor pegado a la última letra.
- **Tiempos**: cada letra dentro del tiempo de su palabra; tipeo 0-2,42 s; cursor titila 8 cuadros mientras tipea y 0,5 s después; seco desde 2,58 s.
- **Letra**: Montserrat SemiBold 55 px (la de la ref: «es imposible q» = 412 px; ya no 84), blanco, 2.º renglón celeste #A8E6F0, sombra gaussiana r=6; interlineado 69.
- **Cómo se hizo**: `_scripts/replica.py m` (PIL + ffmpeg pipe), ESPEC con tabla de capas en `ESPEC.md`.
- **Regla/gate**: choca con «sub SIN estándar: animación según el modo» (tipeo no está en el catálogo); 1 sola lectura; sin zona segura.
- **Costo**: 21 s CPU de render + ~110 s CPU del pelo por cuadro (yolov8n-pose).
- **Diferencia con la ref**: la ref tipea a velocidad fija y marca acento por palabra; nosotros seguimos la voz y el 2.º renglón entero en celeste; frase más larga (28+12 car.).
