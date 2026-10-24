# FICHA v01b X3 · NO ×4 con profundidad, sub escondido y píldora (G8 23-10)

## Recursos independientes (se usan solos o juntos)
- **TEXTO EVENTUAL EN CONJUNTO (NO ×4 con profundidad)** · cada «no» dicho = un golpe blanco enorme (260 px) alrededor de la cabeza, SECO 1 cuadro antes de la palabra; 3 de los 4 DETRÁS de la persona (≥66 % visibles), se acumulan y salen juntos; REEMPLAZA al sub mientras dura · 3-4 repeticiones de una palabra. Sin caja. Requiere recorte de persona.
- **PÍLDORA DE CONCLUSIÓN** · cápsula índigo 715×122 con ícono ✕ y «NO podés escuchar» Inter 500 blanco, entra SECA tras la pila (0,57 s) · cierra con la conclusión de la serie. ⚠ choca con: «eventual JAMÁS con caja» (es un recurso aparte; declarado). Se usa sola.
- **SUB OCULTO MIENTRAS DURA EL EVENTUAL** · el sub se apaga con el 1.er «NO» y vuelve 1 cuadro después de la píldora · cualquier eventual que reemplaza al sub.
- **Qué es**: TEXTO EVENTUAL de palabra repetida: cada «no» dicho = un golpe blanco enorme alrededor de la cabeza; se acumulan, 3 de ellos DETRÁS de la persona; salen juntos y los reemplaza una PÍLDORA con la conclusión. Mientras dura todo eso NO hay sub (lo reemplaza el eventual).
- **Cuándo**: «no descansar, no te dormir, no disfrutar, no escuchar…» (H39 ad10/01, «no» a 4,60 · 5,54 · 6,56 · 7,78); píldora «NO podés escuchar» a 8,00.
- **Dónde** (1080×1920, pelo y 449, cara x 333-759): #1 arriba-der. DELANTE x 558-1074 y 170-438 · #2 izq. a altura de frente x 6-522 y 386-654 DETRÁS del pelo (≥ 78 % visible) · #3 der. a altura del mentón x 558-1074 y 814-1082 DETRÁS de la cara (≥ 66 %) · #4 arriba-izq. x 6-522 y 20-288 (100 %). Píldora centrada, y 1366.
- **Tiempos**: «NO» entra PLENO SECO (0 cuadros, escala 1, sin blur) 0,8-1,4 cuadros ANTES de su palabra; los 4 salen juntos SECO 1 cuadro tras la palabra siguiente (cuadro 131); píldora SECA 1 cuadro después (132-148, 0,57 s); el sub se apaga con el 1.er «NO» (29) y vuelve con «una» (149).
- **Letra**: «NO» Inter 800 blanco, mayúscula 260 px (ref 127), sombra suave. Píldora: cápsula 715×122 #2C29AA, icono círculo+✕ lavanda Ø45, texto Inter 500 58 px blanco (ref idéntica salvo el texto). Sub Inter 600 60 px SECO.
- **Cómo se hizo**: `_scripts/g8_search.py` (mayor cap con ≥ 60 % visible y 4 huecos sin choque, usa la alfa real) → `g8_x3.py` (capas: base → «NO» detrás → persona recortada → «NO» delante → píldora/sub). Recorte `matte_matanyone.py` (venv-matanyone) SÓLO del tramo 4,4-8,2. `g8_log.py` mide el LOG en píxeles.
- **Regla/gate**: sin caja en el eventual (la píldora es un recurso aparte, con caja: choque declarado), sin acento; sólo con 3-4 repeticiones; el eventual REEMPLAZA al sub.
- **Costo**: análisis del matte 73 s + RVM 3 s + render 10 s (CPU/GPU libre, commit RAM 52 %).
- **Difiere**: cap ×2,05 de la ref (×3 = 790 px de ancho no entra con ≥ 60 % visible); 4 posiciones en vez de 3; pila de 3,4 s (habla lenta) y 4 s sin sub (la ref 2,6 s); los «descansar/dormir/disfrutar/escuchar» no se subtitulan; píldora con ✕ en vez de ✓ (frase negativa) y sale seca (la ref sale con salto de plano); las 2 píldoras de oferta de la ref (32,2-34,2) quedan fuera del tramo.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 5,30 s -> **7,32 s**; termina con «nada.» (silencio 10,82-10,98). Script `_scripts/g10_x3.py` (copia del anterior, sin tocar el resto).
- sub: «no podés / hacer / nada»; no hizo falta recorte nuevo (los «NO» y la píldora salen antes de 8,2).

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Termina en «...no podés hacer nada» (fin de oración, verificado). «NO» a >= 30 px de los bordes (antes 6 px: el derecho quedaba cortado): POS x = 1048 - ancho / 32, #3 y=830. Visibilidad del #3 detrás de la persona 0,59 (piso bajado de 0,60 a 0,55 por el margen). Script `g12_x3.py`.
