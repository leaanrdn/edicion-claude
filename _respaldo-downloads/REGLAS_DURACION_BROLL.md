# REGLAS DE DURACIÓN Y RITMO DE B-ROLL · brief para Claude Code

> Brief autónomo, derivado del oficio de edición. No asume marca, guión ni convención previa.
> Sirve para cualquier video de respuesta directa con voz continua (talking-head / UGC).
> Todas las reglas están atadas a la VOZ del a-roll, no a números fijos: el corte sale del
> audio real de cada pieza. Entrada: a-roll con voz continua + banco de b-roll mudo +
> timestamps de palabra (WhisperX o similar).

---

## PRINCIPIO RECTOR

**La duración de un clip b-roll no la decide el clip: la decide la voz que corre por debajo.**
El audio del a-roll es continuo y no se corta nunca; el b-roll es una capa muda encima que
reemplaza solo la imagen. Por lo tanto, cada decisión de corte se calcula sobre el timestamp
de las palabras, no sobre un cronómetro.

Cuatro variables independientes gobiernan cada inserto: **LARGO**, **POSICIÓN**, **CANTIDAD**,
**DENSIDAD**. Se deciden por separado y después se combinan.

---

## 1 · LARGO — cuánto dura el clip

**Regla:** `duración del clip = tiempo que la voz habla de la cosa que el clip muestra.`
El clip entra cuando la voz nombra la idea-ancla y muere cuando la voz pasa a la idea siguiente.

- **Corto** (~0,8–1,5 s): ilustra **una palabra o un beat** ("Ginkgo biloba", "el estómago").
- **Largo** (~2–4 s): ilustra **una cláusula o idea continua** ("al oído le llega menos sangre
  de la que necesita, y los canales son muy finitos").

**Límites físicos:**
- **Piso: ~0,8 s.** Menos que eso el ojo no lo lee — es un parpadeo.
- **Techo: el largo de la frase-ancla.** Si el clip sobrevive a la idea, se lee como slideshow.

Procedimiento: buscar la palabra-ancla en los timestamps → el cut-out es el timestamp donde
empieza la idea siguiente → esa resta es la duración.

---

## 2 · POSICIÓN — dónde cae dentro de la oración

Tres posiciones, tres funciones. Se elige por dónde está el peso de la frase.

| Posición | Función | Cuándo se usa |
|---|---|---|
| **Principio** | anticipa · marca el giro · establece | frase que arranca con pivote ("En cambio…", "Pero…"); entrada con gancho (imagen lidera, voz sigue); tapar el empalme entre dos tomas del a-roll |
| **Medio (sobre la cara)** | ilustra sin soltar el hilo humano | la palabra clave está en el medio; el clip entra y **vuelve a la cara** al terminar |
| **Final** | remata · aterriza · sostiene al silencio | el peso está en la última palabra; el clip land sobre ella y se sostiene hacia la pausa |

Lógica: **principio = tensión hacia adelante (lo que viene) · final = resolución (lo que se
dijo) · medio = apoyo (mientras se dice).** Repartir las tres a propósito. Todo al final se
siente lento; todo al principio, ansioso.

---

## 3 · CANTIDAD — un clip o varios en la misma oración

**Regla:** `¿la voz enumera? → un clip por ítem, consecutivos. ¿idea única? → un solo clip.`

- **Consecutivos (stack):** la voz lista rápido ("pastillas, cápsulas, vitaminas" / "la primera…
  la segunda… la tercera") → cada ítem lleva su clip cortito, uno atrás de otro. **El ritmo de
  los cortes copia el ritmo de la lista.** Cortar rápido y seguido **sube energía**.
- **Único:** la frase es una sola idea continua que una imagen sola carga, o se busca **bajar el
  ritmo** para dar gravedad. Menos cortes = más lento y más serio.

⛔ No encimar dos clips sobre la misma frase: si caen dos, van seguidos, no superpuestos.

---

## 4 · DENSIDAD — el arco de todo el video

**Regla:** `la densidad de cortes sube hacia la tensión y afloja en lo importante.`

- **Cortá rápido y seguido** en el medio del video: el mecanismo, el problema apilándose.
- **Sostené planos largos** en el hook, en el beat emocional y en el reveal del producto.

Un video con cortes parejos cada 2 s se siente mecánico. El buen montaje **acelera y respira.**

---

## 5 · EL PUNTO DE CORTE FINO — L-cut

**El corte casi nunca cae exacto sobre la palabra: cae un pelito antes.** La imagen se adelanta
~0,3–0,5 s al audio que la nombra (L-cut). Así el b-roll "ilustra" en vez de "reaccionar tarde".
Aplicar el offset negativo al cut-in respecto del timestamp de la palabra-ancla.

---

## 6 · REGLAS TRANSVERSALES (siempre)

1. **Audio del a-roll continuo, nunca se corta.** El b-roll reemplaza solo imagen.
2. **B-roll mudo, siempre.** La voz es el a-roll.
3. **Todo inserto lleva movimiento.** Un frame quieto se lee como que el video se colgó.
4. **Todo jump-cut del a-roll se tapa** con b-roll, lo pida o no este brief (función automática).
5. **Volver a la cara** en líneas emocionales, preguntas directas al viewer, y para re-anclar
   después de un tramo largo de b-roll (si no, el que mira se olvida de quién habla).
6. **El producto cierra la pieza** — el último inserto es el producto, sostenido al final.
7. **No mezclar dos registros de cámara** de gente en la misma pieza (handheld a cámara vs.
   plano estable observando).

---

## 7 · ÁRBOL DE DECISIÓN (por cada momento del guión)

1. ¿Cuánto habla la voz de esta cosa? → **fija el largo máximo** (§1).
2. ¿Es lista/enumeración? → **cortes consecutivos**, uno por ítem (§3).
3. ¿La palabra clave está al principio, en el medio o al final? → **elige posición** (§2).
4. ¿Es línea emocional o pregunta directa? → **quedate en la cara**, poco o nada de b-roll (§6.5).
5. ¿Hay jump-cut del a-roll acá? → **tapalo sí o sí** (§6.4).
6. ¿Ya venís de mucho b-roll seguido? → **volvé a la cara** (§6.5).
7. ¿Es el remate de la frase? → **posición final, sostené al silencio** (§2).
8. Aplicar el **L-cut** (imagen ~0,3–0,5 s antes de la palabra) (§5).

---

Este brief es la **lógica de duración y ritmo**. El corte fino (timecodes reales, elección de
clip del banco, poda por formato, render) lo resuelve Claude Code con el material generado y los
timestamps del a-roll.
