# Qué aprendimos de HyperFrames y cómo lo vamos a sumar

**Estudio de anuncios UGC/DR — 14-10-2026**
Explicación completa, paso a paso. Estado: **aprobado por Leandro, todavía sin implementar.**

---

## 1. Resumen en 30 segundos

- **HyperFrames** es una herramienta para hacer videos animados con código (páginas web que se convierten en video). La trae instalada Claude como «skill».
- **No la vamos a usar para editar.** Nuestro motor (ffmpeg + Remotion) sigue igual. Lo que hicimos fue **leer toda su documentación** (unos 2 MB) y quedarnos con las ideas buenas.
- Salieron **4 paquetes de mejoras**: (1) audio, (2) carteles, zoom y transiciones, (3) controles, (4) planificación.
- Aprobaste los 4, en este orden: **2 → 1 → 3 → 4**. Pediste **no hacerlo ahora**.
- Ya está guardada una **copia completa del sistema actual** para poder volver atrás si algo sale mal.

---

## 2. ¿HyperFrames tiene criterios para decidir cuándo hacer algo en la edición?

**Sí, pero pocos y de otro tipo.** Están pensados para *motion graphics* (promos, placas, títulos animados en horizontal), no para anuncios UGC con una persona que habla.

**Lo que sí tiene:**

1. **Qué transición usar según el momento.**
   - Corte seco: listas rápidas, cortes al ritmo de la música, humor.
   - Transición vistosa: el momento cumbre (revelar el producto, el logo).
   - Fundido suave: los tramos que sólo conectan una parte con otra.
2. **Planificar el ritmo antes de armar.** Piden escribir el patrón (por ejemplo «rápido – rápido – LENTO – rápido – pausa») y ubicar el **pico** donde la voz pone más énfasis.
3. **Números dentro de cada animación.** Por ejemplo: un golpe de texto cada 1,2–1,8 s (menos de 0,8 s se ve frenético; más de 2,5 s se pierde el pulso).
4. **Controles técnicos** (`check`, `lint`): revisan texto fuera de cuadro, elementos encimados, contraste. **No juzgan** si una decisión de edición es buena.

**Lo que NO tiene (y nosotros sí):** cuándo entra un b-roll y cuánto dura, costuras medidas entre clips, recorte de silencios, quedarse con el último intento, dónde va el subtítulo según la cabeza, cortes bug, y controles que **frenan la entrega** si algo da rojo.

---

## 3. ¿Qué renderiza mejor o más rápido: ffmpeg, Remotion o HyperFrames?

| | Velocidad | Para qué sirve | Calidad final |
|---|---|---|---|
| **ffmpeg** | **La más rápida, por mucho** (código nativo + placa de video) | Cortes, b-roll, subtítulos, mezcla de audio | Igual en los tres: el video final siempre lo codifica ffmpeg |
| **Remotion** | Lenta: abre un Chrome invisible y saca una foto de cada cuadro | Texto y gráficos animados (ugc-dinámico, placas) | Igual |
| **HyperFrames** | Lenta, parecida a Remotion (mismo método) | Lo mismo que Remotion | Igual |

**Conclusión:** seguimos como estamos. Todo lo que es video va por **ffmpeg** (`editar.py`); lo animado va por **Remotion**, sólo en el tramo que lo necesita, como una capa que después se pega encima. Cambiar Remotion por HyperFrames **no daría más velocidad** y costaría tiempo de migración.

*(Esto es estimado por cómo funciona cada motor; no lo medimos acá. Si querés el número exacto, se puede renderizar la misma capa de 5 s en los dos — ~20–30 min.)*

---

## 4. Cómo se estudió

1. Se midió el tamaño de la documentación: **~2 MB** repartidos en 11 carpetas (animación, criterio creativo, audio, medios, controles…).
2. Se lanzaron **3 agentes Sonnet en paralelo**, uno por área:
   - **Animación y zoom** (tardó 1,5 min).
   - **Criterio creativo y ritmo** (1,2 min).
   - **Audio, subtítulos y controles** (1,6 min).
3. Cada agente leyó lo importante y **comparó con nuestras reglas** (`reglas/TRANSICIONES-RITMO-SONIDO.md`, `reglas/SUBS-CARTELES-OVERLAYS.md`, etc.). A cada idea le puso una etiqueta:
   - **NUEVO** — no lo tenemos.
   - **MEJORA** — lo tenemos, pero sin números o sin control.
   - **YA LO TENEMOS** — no suma.
   - **CHOCA** — va contra una regla de la casa → se descarta.
4. Se juntó todo en una sola lista ordenada por valor.

**Importante:** los números de HyperFrames están pensados para videos **en inglés y horizontales**. Por eso **ninguno se copia tal cual**: cada uno se calibra primero con nuestros winners.

---

## 5. Paquete 2 — Carteles, placas, zoom y transiciones (va primero)

### B1. Cuánto tarda en entrar un cartel o placa
- **Qué es:** la animación de entrada dura entre **0,35 y 0,7 s**, y el texto ya se lee a los **0,5 s**. Suave al final (frena al llegar), con una subida corta (no más de 32 px en horizontal; en vertical se escala).
- **Por qué sirve:** hoy medimos *cuándo* entra (0,40 s antes de su palabra) y *cuánto queda* para leerse, pero no *cuánto tarda la animación*. Una entrada lenta se come el tiempo de lectura.
- **Cómo:** control sobre las placas de ugc-dinámico (Remotion).

### B2. Solape entre una placa que sale y la que entra
- **Qué es:** entre **0,05 y 0,3 s**. Más de 0,3 s → se ven las dos juntas. Menos de 0,05 s → queda un hueco vacío.
- **Por qué sirve:** hoy no lo controlamos.

### B3. El cartel no se anima saliendo justo en una transición
- **Qué es:** la transición (luz o whip) **ya es** la salida. Si el cartel se va desvaneciendo y además hay transición, se ve un «corte con bajón».
- **Cómo:** control en el cierre: ningún cartel arranca su salida dentro de la ventana de una luz o un whip.

### B4. Enumeraciones y cronología «DÍA X»
- **Qué es:** cuando entran varios elementos uno tras otro, **todo el grupo entra en 0,5 s o menos** (cantidad × separación ≤ 0,5 s; separación 0,04–0,08 s). Así se lee como un solo golpe.
- **Dónde:** croma-pip (cronología), listas en ugc-dinámico.

### B5. Zoom progresivo
- **Qué es:** la rampa del zoom dura **al menos 0,8 s** (menos «teletransporta»; más de 2,5 s se arrastra), **sin rebote**, y después queda **al menos 1 s quieto** antes del siguiente cambio.
- **Nuestro ×1,2 está dentro de lo que ellos llaman «modesto»**, así que no choca.

### B6. Whip: el corte cae en el momento más rápido
- **Qué es:** el plano que sale **acelera** y el que entra **frena**; el corte cae justo en el pico de velocidad, así se siente una sola cámara moviéndose.
- **Ya lo hacemos** (el whip espejo). Lo nuevo es **controlarlo con números**, leyendo los parámetros del script (sin mirar cuadros).

### B7. Qué transición según el lugar del anuncio
- **Qué es:** el **whip** sólo en un **cambio de tema o clímax**. La **última transición (la del CTA)** siempre la más simple: **la luz**.
- **Por qué sirve:** hoy el CTA no tiene regla.

### B8. Mapa de choques entre capas
- **Qué es:** un script que junta placas, subtítulos, zoom y b-roll en una línea de tiempo y avisa si:
  - dos elementos se animan a la vez tapándose más del **30 %**;
  - una animación dura menos de **0,2 s** (frenética) o más de **2 s** (lenta);
  - hay **1 s o más sin nada** moviéndose → sólo **aviso**, porque en un anuncio hablado puede ser un descanso a propósito.

### B9 y B10. Opcionales (no se activan solos)
- **B9 — Resaltar la palabra clave** en ugc-dinámico: brillo que sube en 0,1–0,25 s y baja en 0,2–0,5 s.
- **B10 — Ráfaga de reseñas o comentarios:** el primero queda ~1 s, los siguientes cada vez más rápido (hasta 0,2 s) y un freno final largo. Choca con la regla de lectura de placas, así que **sólo como excepción declarada**.

### B11. Zoom fuera del centro
- **Qué es:** no mezclar agrandar y mover en un mismo paso, y el recorte **nunca** puede salirse del cuadro.

---

## 6. Paquete 1 — Audio (va segundo)

### A1 y A2. La música baja y vuelve suave cuando habla la persona
- **Qué es:** cuando entra la voz, la música baja (≈ −12 dB) en **0,15 s**; cuando termina, vuelve en **0,4 s** (de a poco: si vuelve de golpe «suena a máquina»). Las pausas de menos de **0,6 s** se juntan, para que la música no «respire» entre palabras.
- **De dónde salen los tramos:** de las palabras que ya transcribe Whisper, no de medir volumen.
- **Hoy:** la regla dice «música prácticamente apagada cuando habla», sin números.

### A3. «Tallar» la música donde vive la voz
- **Qué es:** en vez de sólo bajar toda la música, se le recortan **las frecuencias de la voz** (de 250 Hz a 2,5 kHz, unos −7 dB; −15 dB en 1,6 kHz). La voz queda más clara sin que la música desaparezca.
- **Riesgo:** si se exagera, la música suena «hueca». Se prueba primero suave en 2–3 piezas.

### A4. Control de saturación
- **Qué es:** el mp4 final no puede tener picos por encima de **−1 dBTP** (por encima de eso, en algunos celulares distorsiona).
- **Primero sólo se mide** en piezas ya entregadas. Si aparecen picos, recién ahí se agrega un limitador al final de la mezcla.

### A5. Control del nivel real voz contra música
- **Qué es:** la regla dice que la música va **18 LU por debajo de la voz**. Hoy eso se *configura*, pero nadie lo *verifica* en el video terminado. El control lo mide en el mp4 final.
- **Dato:** el nivel que usa HyperFrames (−18 dB) coincide con el nuestro.

### A6. Toma despareja (FOUNDER)
- **Qué es:** si el volumen de una toma varía **12 dB o más** entre tramos, es un defecto (4–6 dB es habla normal). Sale como **aviso**.

---

## 7. Paquete 3 — Controles más finos (va tercero)

### C1. Menos rojos falsos
- **Qué es:** si un problema (contraste, texto fuera de cuadro) aparece en **un solo cuadro** de una entrada o salida, es **aviso**. Si aparece en **dos o más seguidos**, es **rojo**.
- **Excepción que NO cambia:** en una **costura de tomas** cualquier cuadro raro sigue siendo rojo (es el «corte bug»).

### C2. Subtítulo colgado
- **Qué es:** justo después de que termina un grupo de subtítulo (0,01 s), no puede quedar en pantalla.

### C3. Transcripción basura
- **Qué es:** si más del **20 %** de lo que devuelve Whisper es basura (notas musicales, palabras inventadas), la transcripción falló → **rojo** y se reintenta. Palabras que duran menos de **0,05 s** se toman como poco confiables.

### C4. Orden de carteles
- **Qué es:** poder declarar «el PRECIO aparece antes que el CTA» o «este cartel tiene que verse antes del segundo X», y que un control lo verifique.

### C5. Remotion siempre igual
- **Qué es:** revisar que las plantillas de Remotion no usen azar ni la hora del reloj, para que dos renders den exactamente lo mismo.

---

## 8. Paquete 4 — Planificación (va cuarto)

### D1. Ritmo y pico declarados antes de armar
- **Qué es:** antes de editar se anota el patrón de ritmo y **la palabra donde va el pico**. Después un control verifica que la mayor cantidad de estímulos caiga a ±1 s de esa palabra.
- **Hoy:** `/ritmo` mide *después* de armar; no hay un plan previo.

### D2. El cartel entra en la palabra que lo dispara
- **Qué es:** cada cartel entra cuando la voz llega a esa palabra, no todos al principio. Y un cartel es **una palabra o cifra de énfasis**, no la frase entera (para eso está el subtítulo).
- **Cómo:** medir el desfase y calibrar la tolerancia con nuestros winners.

### D3. El «por qué» de cada plano
- **Qué es:** en el doc de producción, cada plano lleva una columna «por qué (al mensaje)». Un plano sin un porqué que se conecte con el mensaje **se corta, no se decora**.

### D4. Congelar la receta de una edición aprobada
- **Qué es:** cuando aprobás una edición, se guardan sus parámetros (estilo de subtítulo, tipo de transiciones, perillas — **no** tiempos ni textos). La próxima del mismo tipo arranca de ahí y un control verifica que no se haya movido nada sin querer.

### D5. Cruce del brief
- **Qué es:** detectar restricciones que juntas se contradicen. Ejemplo: un cartel largo en un tramo donde no hay lugar libre.

### D6. Palabras por segundo
- **Qué es:** medir cuántas palabras por segundo tiene cada pieza, sólo como información. Se calibra con nuestros winners (el 2,5 palabras/s de ellos es de inglés).

---

## 9. Lo que NO se copia, y por qué

| Lo de HyperFrames | Por qué no |
|---|---|
| Catálogo de 30+ transiciones y efectos de shader; «toda escena lleva transición» | La casa usa **sólo luz y whip** |
| Verificar mirando cuadros (capturas, hojas de contactos, bocetos) | Regla de la casa: **los cuadros no se miran**, todo se mide con scripts |
| Estilos y tamaños de subtítulo de catálogo (TikTok, neón…) | Usamos el **subtítulo estándar de la casa** |
| SFX a volumen fijo con una librería cerrada | Nuestros SFX son sutiles, alineados por el ataque y elegidos por pieza |
| Entrevista larga y 5 conceptos para elegir antes de producir | Gasta muchos tokens; nuestras tandas llegan con brief |
| «6–10 elementos visuales por escena», «mejor más movimiento» | Pensado para promos de marca, no para UGC de respuesta directa |

---

## 10. El plan: cómo se va a hacer (cuando lo pidas)

**Una sesión por paquete**, en este orden: **Sesión 1 → paquete 2 · Sesión 2 → paquete 1 · Sesión 3 → paquete 3 · Sesión 4 → paquete 4.**

**En cada sesión, siempre los mismos 5 pasos:**

1. **Copia previa** de lo que se va a tocar (si pasaron días desde la copia general, se hace otra nueva, porque el sistema sigue cambiando).
2. **Confirmar que los scripts existen** y dónde está cada cosa (los nombres los propusieron los agentes; se revisan antes de editar).
3. **Calibrar cada número con nuestros winners** y piezas entregadas, medido por script. Los números de HyperFrames son sólo el punto de partida.
4. **Probar en una pieza ya entregada**, en una carpeta nueva (lo entregado no se pisa). Tiene que dar **el mismo resultado o mejor** en todos los controles, y se mide si ahorra tiempo o tokens.
5. **Asentar:** la regla nueva va a `reglas/` y a la skill; cualquier imprevisto a `IMPREVISTOS.md`; y se marca ✅ cada ítem en el plan.

**Tiempo estimado (no medido):**

| Sesión | Paquete | Tiempo |
|---|---|---|
| 1 | Carteles, zoom, transiciones | ~2–3 h |
| 2 | Audio | ~1,5–2 h |
| 3 | Controles | ~1 h |
| 4 | Planificación | ~1,5–2 h |
| | **Total** | **~6–8 h** |

Los tokens se miden con `costo_*.py` al cerrar cada sesión.

**Para arrancar:** decime «hacé lo de HyperFrames» y empiezo por la Sesión 1.

---

## 11. Copia de seguridad: cómo volver atrás

- **Dónde:** `EdicionClaude/_backup-motor/2026-10-13-hyperframes-sin-implementar/` (23 MB).
- **Qué tiene:**
  - `repo/` → todos los scripts (369), las reglas (15), las plantillas de Remotion, el agente `editor` y los recordatorios automáticos.
  - `skills/` → edicion-aroll, ritmo, composicion, croma-pip, subtitulos-lumina.
- **Verificado:** la cantidad de archivos de la copia coincide con la del original.
- **Para volver atrás:** se copia el archivo de ahí encima del actual. Está explicado en el `LEEME.txt` de la carpeta.

---

## 12. Anexo — ¿Sirve pagar Google Colab para tener más máquina?

- **Qué es:** Colab Pro (USD 9,99/mes) o Pro+ (USD 49,99/mes) te prestan una computadora con placa de video potente en la nube. Desde el 22-09-2026 también viene en los planes Google AI (Ultra con placas «Premium»).
- **Para la edición, hoy no conviene:**
  1. Lo caro del sistema son los **tokens de Claude**, no la máquina; Colab no baja tokens.
  2. El render es sólo el **19 %** del tiempo de máquina (medido el 11-10).
  3. Todo corre en tu PC: con Colab habría que subir y bajar videos en cada pieza, y la sesión se corta sola → más puntos de falla.
- **Dónde sí podría servir:** trabajos pesados por tanda que no son edición (indexar el banco de b-roll, transcribir o aislar voz de muchas referencias). Si eso se vuelve un cuello de botella: probar **un mes de Colab Pro (USD 10)** sólo para eso y medir.

---

## 13. Glosario rápido

| Palabra | Qué quiere decir |
|---|---|
| **Gate / control** | Script que mide algo del video y da verde o rojo. Rojo = no se entrega. |
| **Placa** | Cartel animado de ugc-dinámico (hecho en Remotion). |
| **Solape** | Tiempo en que dos elementos están en pantalla a la vez. |
| **Rampa de zoom** | Lo que tarda el zoom en pasar de un tamaño al otro. |
| **Whip** | Transición de barrido rápido (una de las dos de la casa; la otra es la luz). |
| **Ducking** | Bajar la música automáticamente cuando habla la voz. |
| **dB / LU / LUFS** | Medidas de volumen. «18 LU por debajo» = la música bastante más baja que la voz. |
| **dBTP (true peak)** | El pico real de volumen; por encima de −1 puede distorsionar en celulares. |
| **Calibrar con winners** | Medir cómo están nuestros anuncios ganadores y usar eso como número, en vez del de HyperFrames. |
| **Copia previa** | Guardar los archivos antes de tocarlos, para poder volver atrás. |

---

*Archivo técnico completo (para la sesión que lo implemente): `EdicionClaude/analisis/APRENDIZAJES-HYPERFRAMES-2026-10-13.md`.*
