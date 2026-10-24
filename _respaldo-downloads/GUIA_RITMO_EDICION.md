# GUÍA DE RITMO — brief para Claude Code (edición de a-roll + b-roll)

> Brief autónomo. No asume otra sesión. Sirve para cualquier pieza de respuesta directa con voz continua (talking-head / UGC / pantalla dividida). Se ejecuta en HyperFrames/Remotion.
> **Principio rector:** el reloj maestro es la **cadencia del guión hablado**. Los cortes, el b-roll, los subtítulos, el movimiento y el sonido no tienen reloj propio: se enganchan a los picos del habla. Todo lo de abajo es cómo detectar esos picos y qué hacer con ellos.

---

## 0 · BASE TÉCNICA — alineación forzada (por qué se puede cortar "en la palabra")

**La pregunta clave: ¿qué tan preciso es identificar las palabras del a-roll cuando tenés el guión?** Muy preciso, y por una razón concreta: con el guión en mano **no se transcribe, se alinea**. La transcripción libre (ASR) adivina qué se dijo y se equivoca; la **alineación forzada** ya sabe qué se dijo y solo tiene que ubicar *dónde* — eso da timestamps por palabra de **±20–50 ms**, de sobra para cortar sobre una sílaba.

**Detección**
- Entrada: audio del a-roll + texto del guión del bloque (el audioline, hasta «Corte.» inclusive si se dice).
- Herramienta: **WhisperX en modo alineación** pasándole el transcript conocido (o Montreal Forced Aligner / aeneas / gentle). Salida: `words.json` con `{word, start, end}` por palabra.
- Con el mismo pase, extraer **prosodia**: F0 (tono) y energía RMS por frame con `librosa` o `parselmouth` (Praat). Se usa en §1.
- Detectar **pausas**: VAD (`webrtcvad`) o umbral de RMS → todo silencio entre palabras ≥ 250 ms es un candidato a respiración/pausa. Se usa en §2 y §4.

**Regla:** nunca cortar "a ojo" ni por segundos. Todo cut-in/cut-out se expresa como *timestamp de una palabra* de `words.json`.

---

## 1 · LOS PICOS — el acento nuclear es el punto de corte

**Idea.** Cada frase sube hacia una palabra que carga el sentido (la tónica nuclear) y baja. Ahí es donde el ojo espera un cambio. Un corte sobre esa palabra se siente motivado; el mismo corte 400 ms después se siente tarde.

**Detección**
- Partir cada bloque en **cláusulas** usando la puntuación del guión (`,` `.` `:` `;`) y las pausas de §0.
- En cada cláusula, el pico = la palabra con **máximo de F0 × energía** dentro de su ventana. Guardar `peak=true` en esa palabra.
- Además, **marcar por guión** (forzado, aunque la prosodia no lo pique) las palabras estructurales: pivotes (`pero`, `en cambio`, `el problema real es`, `por eso`), ordinales (`primero`, `la segunda`, `la tercera`), **números** y el **nombre del producto**. Guardar `mark=true`.

**Acción**
- La lista de **puntos candidatos** de corte/insert/zoom es `words[peak or mark]`.
- Un evento visual (corte, b-roll, punch-in, caption enfatizado) cae **sobre el inicio de la palabra pico**, con el offset del §6.
- Cuando el pico es una palabra-reveal (número, producto), el evento es el de mayor jerarquía disponible (b-roll de producto o punch-in), no un jump-cut cualquiera.

---

## 2 · LA RESPIRACIÓN — el jump-cut es sacar el aire

**Idea.** Hablamos en grupos de aire de 2–4 s. El UGC "rápido" no es que hablen rápido: es que les borraron los huecos entre grupos. Sacar la respiración comprime tiempo y sube energía.

**Detección**
- Pausas de §0 dentro de un bloque, clasificadas:
  - `breath`: pausa 250–700 ms entre cláusulas **sin** marcador de remate después → **se recorta**.
  - `hold`: pausa justo antes de una palabra `mark` de reveal (número, producto, remate) → **NO se recorta** (ver §4).
  - `end`: pausa final del bloque (antes de «Corte.») → se recorta al mínimo.

**Acción**
- Recortar cada `breath` a **80–150 ms** (no a cero: cero suena a glitch).
- Todo recorte de audio genera un salto en la cara → **taparlo obligatoriamente** con b-roll, punch-in (zoom 8–12 %) o cambio de encuadre. El jump-cut sin tapar es aceptable solo si el punch-in lo acompaña.
- El recorte se hace sobre el audio y el video **a la vez** (la voz nunca se desincroniza).

---

## 3 · LA DENSIDAD — el arco acelera y respira

**Idea.** La densidad de cambios visuales sube hacia la tensión (mecanismo, problema apilándose) y afloja en lo importante (beat emocional, reveal del producto). Cortes parejos cada 2 s = robot. Acelerar-y-frenar = ritmo.

**Detección**
- Etiquetar cada bloque con su **tramo** (hook / dolor / mecanismo / villano / producto / prueba / oferta) — viene del guión.

**Acción — techo de "aire muerto" por tramo** (máximo lapso sin ningún evento visual):

| Tramo | máx. sin evento | carácter |
|---|---|---|
| Hook | 2,5 s | cara a cámara, 1–2 eventos |
| Dolor / semilla | 2,0 s | medio |
| **Mecanismo / causas** | **1,5 s** | **el más denso**: b-roll + captions |
| **Villano** | **1,5–2,0 s** | denso, cortes secos |
| Producto / reveal | **3–4 s (hold)** | plano sostenido: "esto importa" |
| Prueba / escalera | 2,0–2,5 s | b-roll de persona, más calmo |
| Oferta / CTA | 2,5 s + hold final | producto cierra y se sostiene |

- Algoritmo: recorrer el bloque; si desde el último evento pasaron más del techo del tramo, insertar el **próximo candidato de §1** (pico o marca). Si no hay pico a mano, usar un caption enfatizado o un punch-in leve (son eventos "baratos").
- Los **holds** del producto y del beat emocional son deliberados: ahí el techo se ignora a propósito.

---

## 4 · LA MICRO-PAUSA ANTES DEL REMATE — retener el beat

**Idea.** Un silencio corto antes de la palabra clave es tensión. El corte o el b-roll cae **después** del remate, no antes. Es la herramienta más fuerte y la menos usada.

**Detección**
- En el guión: una `,` o `…` inmediatamente antes de una palabra `mark` de reveal, o la palabra previa al número / nombre de producto.
- En el audio: la pausa `hold` de §2 (la que precede a esa palabra).

**Acción**
- **No recortar** esa pausa. Dejarla íntegra (200–500 ms).
- Sostener el plano durante la pausa; opcional: **push-in lento de 2–3 %** durante el hold para que no se lea como que el video se colgó.
- El evento visual (b-roll de reveal, punch-in fuerte) entra **sobre la sílaba tónica de la palabra-remate**, no antes.

---

## 5 · LA SÍNCOPA — no cortar todos los picos

**Idea.** Si cortás en cada pico, ninguno pega. Sostener a través de algunos picos hace que el siguiente corte golpee por contraste.

**Acción**
- Máximo **2 cortes seguidos** sobre picos consecutivos; el tercero se salta (se sostiene) salvo que sea una lista rápida (§7 del brief de b-roll: un ítem = un clip).
- **Antes de un reveal grande**, saltar el pico inmediatamente anterior: llegar al remate desde un plano sostenido.
- Nunca dos eventos "fuertes" (b-roll + punch-in) sobre la misma palabra: uno solo, el de mayor jerarquía.

---

## 6 · L-CUT — el visual anticipa, no reacciona

**Idea.** La imagen que nombra algo entra un pelito **antes** de que la voz lo diga. Así el b-roll "ilustra" en vez de "reaccionar tarde".

**Acción**
- `cut_in = start(palabra ancla) − 0,3 a 0,5 s`.
- `cut_out = start(primera palabra de la idea siguiente)` (límite de cláusula), nunca por reloj.
- Piso de duración de un insert: **0,8 s** (menos es parpadeo). Techo: el largo de la frase-ancla.

---

## 7 · SUBTÍTULOS — el beat para el que mira sin sonido

**Idea.** Muchos miran sin audio: para ellos el ritmo del caption *es* el ritmo. Y con audio, el caption refuerza el pico por el ojo.

**Acción**
- Captions **palabra por palabra o en grupos de 2–3**, con tiempos de `words.json` (no estimados).
- Los grupos se cortan en **límites de cláusula**; nunca separar un pivote de su cláusula ni partir el nombre del producto.
- La palabra **`peak`/`mark` lleva énfasis** (escala +10–15 %, color de acento o peso). Una sola por grupo.
- Si un bloque no tiene b-roll ni card, el caption enfatizado es el evento visual por defecto para cumplir §3.

---

## 8 · MOVIMIENTO DENTRO DEL PLANO — el ritmo cuando no hay corte

**Idea.** Un plano quieto largo se lee como que se colgó. El movimiento sostiene la atención cuando el corte no toca.

**Acción**
- Todo plano de a-roll sostenido **≥ 2,5 s** lleva **push-in lento 2–4 %** a lo largo del hold (ease-in-out, sin acelerones).
- Todo b-roll ya viene con movimiento de cámara desde el prompt (arranca con "Slow push-in / orbit / pan…"): no agregar un segundo movimiento encima.
- Nunca un frame congelado como insert.

---

## 9 · SONIDO — marcar los mismos picos por el oído

**Acción**
- Whoosh/tick corto (**−12 a −15 dB**) opcional sobre los cortes duros que caen en pico; no sobre todos.
- **Riser de 1–1,5 s** entrando al bloque de oferta/CTA.
- Música siempre **ducked** bajo la voz (sidechain o −8 dB cuando hay habla).
- El b-roll es **mudo**; la voz es del a-roll y nunca se corta.

---

## 10 · PIPELINE — orden de operaciones

1. **Alinear**: WhisperX (modo alineación con transcript) → `words.json` por bloque.
2. **Prosodia**: F0 + RMS → marcar `peak` por cláusula; marcar `mark` desde el guión (pivotes, ordinales, números, producto).
3. **Pausas**: VAD → clasificar `breath` (recortar a 80–150 ms) / `hold` (conservar) / `end`.
4. **Recortar** respiraciones en audio+video; anotar cada salto para taparlo.
5. **Etiquetar tramo** por bloque y cargar los techos de §3.
6. **Construir la lista de eventos**: recorrer bloques; en cada pico/marca decidir el evento (b-roll > punch-in > caption enfatizado) respetando §3 (densidad), §4 (holds), §5 (síncopa), §6 (L-cut). Tapar todo salto de §4 aunque no toque pico.
7. **Captions** desde `words.json` con énfasis en `peak`/`mark` (§7).
8. **Movimiento**: push-in en holds ≥ 2,5 s (§8). **Sonido** (§9).
9. **QA** (§11). Render.

---

## 11 · QA — qué revisar antes de renderizar

- Ningún lapso supera el techo de su tramo sin evento visual, **salvo los holds deliberados** (producto, beat emocional, micro-pausa pre-remate).
- Toda palabra-reveal (número, producto) tiene un beat retenido antes y un evento sobre su tónica.
- Todo recorte de respiración quedó tapado (b-roll o punch-in).
- Los inserts tienen L-cut aplicado y ninguno dura < 0,8 s.
- No hay 3 cortes seguidos sobre picos consecutivos fuera de una lista.
- Captions sincronizados a `words.json`, énfasis una palabra por grupo, pivotes enteros.
- La curva general **acelera hacia el mecanismo/villano y respira en producto/prueba**. Si se siente pareja, es que el §3 no se aplicó.

---

## 12 · CÓMO AYUDA EL GUIÓN (para el que escribe, no para Claude Code)

El guión es lo que *permite* el ritmo: si tiene picos claros, el editor tiene dónde cortar. Cuatro hábitos que dejan el terreno listo: poner la palabra importante **al final** de la cláusula (peso final, el corte cae ahí); **cláusulas cortas con comas** en los tramos que apilan y **frases largas** en el beat calmo; **pivotes explícitos** («pero», «en cambio») que son punto de corte y giro a la vez; y **variar el largo** — una frase larga seguida de una cortísima genera una caída rítmica. El GIRO del hook (punto y aparte, cambio de movimiento) es exactamente un cambio de beat. Cada bloque de ~105–111 fonemas ≈ 8 s ya es una unidad rítmica; «Corte.» es un límite de beat.
