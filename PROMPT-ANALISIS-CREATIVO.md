# PROMPT — Análisis fundamental de un creativo (DR/UGC vertical)

Analizá el/los video(s) adjunto(s) como analista de creativos de respuesta directa. **Medí, no adivines**: cortes por detección de escena, encuadre y movimiento de cámara con detección de objetos + optical flow, guión con transcripción con timestamps por palabra, música por LUFS/espectrograma. Donde la herramienta no llegue, **mirá frames reales**. No afirmes nada que no hayas verificado en un frame o timestamp concreto.

## 1 · LO MÁS IMPORTANTE: la narración visual, plano a plano

Antes que transiciones y estilo, lo central es **cómo se cuenta visualmente el guión**. Entregá una tabla con TODAS las escenas:

`# · t0-t1 · plano + movimiento de cámara · QUÉ SE VE (del frame real) · guión en ese tramo (palabras exactas) · QUÉ CUENTA ese encuadre`

- Identificá **cada cambio de encuadre**: a-roll→b-roll, b-roll→b-roll, a-roll→a-roll (jump cut).
- Para cada b-roll: **en qué palabra exacta entra** (¿el sustantivo técnico? ¿cuántos ms antes?) y en qué palabra vuelve la cara.
- Marcá el patrón: ¿el b-roll ilustra el dato y la cara carga la emoción/identidad? ¿Qué frase se dice SIEMPRE a cámara?

## 2 · Ficha técnica (números)

Duración · resolución/fps · cortes totales y **cortes/min** · shot promedio, mediana, mín y máx · **cantidad de b-rolls y duración promedio de cada uno** · proporción a-roll vs b-roll (en # y %) · % de planos con movimiento y tipos dominantes (paneo/tilt/push-in/pull-back/handheld).

## 3 · Guión

- Transcripción con timestamps. Delimitar **HOOK / CUERPO / CTA** (dónde termina el hook, dónde arranca el pitch).
- **Forma de comunicar** (arquetipo): anécdota 1ª persona · recomendación de par · autoridad (rol+set) · explicación de mecanismo · mecanismo de villano · demostración · listicle · Q&A-entrevista · reacción/stitch · empatía pura. Decir cuál domina cada tramo.
- **Estructura**: Lalanne · timeline de resultados · listicle en cuenta regresiva · síntoma→agitación→mecanismo→prueba→CTA · comparación vs enemigo · stack de dolor. Señalar **loops abiertos** y dónde se cierran.
- **Emociones**: por tramo, con la **frase textual** que las dispara (sin frase no hay claim).
- Ángulo del dolor: nombrarlo (no "habla del problema": DESDE DÓNDE lo cuenta).

## 4 · Subtítulos

Tipografía (o aproximación por rasgos y peso) · tamaño y posición relativa · **color base y palabras en color/keyword** · caja/borde/sombra · animación (karaoke, pop, estático) · palabras por caption. Si no se distingue, decirlo — no inventar.

## 5 · Overlays y carteles quemados

QUÉ aparece, CUÁNDO y sobre QUÉ frase: **headers de contexto** (mayúsculas/dorados sobre b-roll) · carteles de sección ("3 RAZONES", "RAZÓN 2") · cards de oferta/garantía/cuotas · sellos (ANMAT, "90 días") · reseñas/ratings · **banners fijos de urgencia** · flechas CTA.

## 6 · Imágenes fijas de evidencia

Capturas de estudio/paper, screenshots de autoridades, grids de clientes, infografías, sellos: **cómo entran** (recuadro-PIP sobre el presentador, full-frame, con Ken Burns) y qué frase respaldan. Son un recurso DISTINTO del b-roll de video — inventariarlas aparte.

## 7 · Formatos de composición (donde el detector MIENTE — verificar frame a frame)

Revisar SIEMPRE a ojo los primeros ~20s y los cutaways, porque la detección automática falla:
- **PIP/inset de reacción (stitch)**: un video ajeno en un recuadro en la esquina mientras el protagonista escucha mudo y después responde. El detector marca "1 toma" porque el frame grande no cambia.
- **Presentador compuesto sobre 3D/b-roll** (overlay-PIP): la persona chiquita hace que TODO cuente como a-roll → el % de b-roll queda subestimado. Corregir a ojo y dar el **% real**.
- **Pantalla dividida (50/50)**: persona hablando en una mitad, b-roll corriendo en la otra, sin cortar.
- **B-roll lifestyle CON personas** (el viejo en el asado, el tipo al espejo): es b-roll narrativo aunque haya una persona — clasificarlo por función, no por si hay gente.
- ¿De quién es el AUDIO en cada tramo? (en reacción/stitch, el audio inicial es del clip embebido).

## 8 · Transiciones, ritmo y SFX

Tipo de transición (corte seco, disolvencia, light-leak, zoom punch, flash) y dónde · si casi no hay cortes: ¿el **push-in es el montaje**? (VSL) · SFX puntuales (whoosh, pop, ding) leyendo los picos del waveform en los cortes · el "antes" ¿va degradado/B&N y el "después" en color?

## 9 · Música

¿Hay cama bajo la voz? nivel relativo (LUFS del gap vs voz) · tono/energía (BPM, densidad del espectro) · cambios por bloque (tensión→resolución) · o **ausencia deliberada** (nota de voz cruda). Marcar qué es medición y qué es inferencia.

## 10 · Entregable

Por video: informe con las secciones 1-9 + **"QUÉ ROBAR"**: 3-5 mecánicas concretas y transplantables (QUÉ hace, DÓNDE exactamente y POR QUÉ funciona — no "es dinámico").
Si son varios videos: **tabla comparativa** (formato · duración · cortes/min · shot promedio · % b-roll real · quién habla · escuela/estilo) + patrones comunes entre los que funcionan.

## Reglas de honestidad

- Afirmación + evidencia (timestamp, frame o frase textual). Sin evidencia, marcarlo como inferencia.
- Si el análisis automático contradice lo que se ve en el frame, **manda el frame**.
- "No se distingue" vale más que inventar.
