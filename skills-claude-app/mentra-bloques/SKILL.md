---
name: mentra-bloques
description: Convertir un guión de Mentra en bloques de avatar listos para generar video con Veo 3.1 — el formato exacto del bloque, el ancla «Corte», la línea ACCENT, el dualcast con voz en off, el señalado del cartel de atrás, y las reglas del prompt de imagen que abre cada clip. Usar cuando el guión ya está cerrado y hay que producir los prompts.
---

# De guión a bloques de avatar

Cada bloque del guión se convierte en **un clip generado**. El bloque es autocontenido: el motor no
sabe nada de lo anterior.

## El formato exacto

```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "<el diálogo, 1-2 oraciones, empieza y termina en punto. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.
```

- **Header** `[UGC, GENDER, AGE, ARGENTINIAN.]` — GENDER `MALE`/`FEMALE`, AGE número, **sin comillas
  en los valores**, punto adentro antes del corchete de cierre.
- **`Audioline:` siempre entre comillas**, para que el motor diga las oraciones tal cual.
- **`Corte.` como última palabra dicha, adentro de las comillas.** Es el ancla para recortar en la
  edición entre la última palabra real y «Corte», y matar la respiración o el pop del final. **No
  cuenta para el largo del bloque.**
- **`Expresiones: tono tranquilo.` es el DEFAULT, en TODOS los bloques.** No es una sugerencia de
  tono: es lo que se escribe salvo que haya un motivo. El motor, librado a una expresión descriptiva
  («incómodo», «se endereza»), **sobreactúa** — y un UGC sobreactuado deja de parecer una persona
  contando algo. Si hace falta más, se agrega **después**: `tono tranquilo, y en la última frase se
  sonríe`.
- **La línea ACCENT va idéntica en todos los bloques.**

## Lo que el bloque NUNCA lleva

**Ninguna línea `Acción:`** diciéndole al motor qué hacer con las manos, el prop o el sonido. Lo que
pasa DURANTE el clip lo resuelve el motor; la imagen de apertura fija el estado inicial y nada más.

**Única excepción:** el señalado del cartel (ver abajo).

## Dualcast — voz en off + avatar

```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 50 años(no-lipsync) DICE: "<la pregunta>" mujer argentina de 47 años(perfect lipsync): "<la respuesta> Corte." Expresiones: tono tranquilo. ACCENT: … FEMALE 47 NO-TALKING.
```

- **`DICE:` sólo la primera vez** que suena la voz en off; después va sin él.
- **`NO-TALKING`** existe para que el avatar no mueva la boca mientras habla el otro.
- **El dualcast es ÚNICAMENTE mixto**: si el avatar es mujer, la voz en off es hombre. El motor da
  timbres casi idénticos dentro del mismo género y las dos voces se leen como una sola persona.
- **La voz en off NO está en todos los bloques.** Un bloque sin pregunta es una **tirada del avatar
  solo**: habla él, encadenando lo anterior, en `perfect lipsync` y **sin** `NO-TALKING`. Todo-Q&A
  suena mecánico — la cadencia real es ~6 preguntas en 7 bloques, no una por bloque.

## El cartel de atrás, y cómo se señala

Si el avatar tiene un cartel, lámina o póster detrás:

1. **Se detalla qué dice, dentro del prompt de imagen.** Nunca `in front of a wall poster` a secas:
   el motor lo inventa y encima lo cambia de toma en toma.
2. **O el texto va escrito entero y en español, o se declara SIN NINGÚN TEXTO NI RÓTULO.** No existe
   la tercera opción: «rótulos demasiado chicos para leerse» **no funciona** — el motor los escribe
   igual, legibles y en inglés.
3. **Si la escena es un consultorio o clínica, el cartel va ANATÓMICO** (corte del oído, cóclea,
   capilares, nervio auditivo), aunque el guión hable de otra cosa. Ahí es escenografía de
   credibilidad, no una ayuda para explicar.
4. **Y SE SEÑALA, SOBRE UNA PALABRA.** En **el** bloque que menciona lo que el cartel dibuja —y sólo
   si vale la pena—, al final del bloque:

   ```
   … ACCENT: … At 'cóclea' señalar cartel de atrás.
   ```

   **Uno por creativo**, después del ACCENT (y del `NO-TALKING` si es dualcast). La palabra tiene
   que estar **dicha en ese bloque** y ser única ahí: sin ancla el motor señala en cualquier momento.
   El disparador es la **mención**, no el formato — vale también en dualcast, siempre en la línea
   del avatar.

## El prompt de imagen que abre el clip

**La imagen es el opening frame del clip, y el motor de video nunca escribe ni dibuja.** Todo el
grafismo ya viene resuelto en la imagen.

**El prompt DEL QUE HABLA nombra elementos, no explica posiciones** (2026-08-12). Lleva **la
persona · EL elemento que la pieza necesita que se vea · la luz**, en ese orden — el orden ES la
prioridad — y cierra en `no ui. no blur.`

```
ugc, iphone shot. Mujer argentina de 52 años, pelo gris a los hombros suelto, guardapolvo
blanco cerrado, sentada junto al audiómetro encendido en una cabina de audiometría, de frente
a cámara y mirando a cámara. luz pareja y fría. no ui. no blur.
```

Fuera: «de la cintura para arriba», tercios, bordes del cuadro, `subject a la izquierda`,
`camera at eye level`. Nanobanana no compone por instrucción. Y **nombrar algo ES pedirlo**: cada
elemento de más le come cuadro al que importa, así que el ambiente lo trae el lugar y la luz no
nombra su fuente (nada de «entrando por un ventanal»).

**Los prompts SIN persona mirando a cámara** —b-roll, producto, 3D— declaran, sin excepción:

- **POSE** — sentado / parado / apoyado
- **MIRADA** — mirando a cámara, o adónde. Si no hay nadie: **«nadie en cuadro»**
- **ENCUADRE** — la escala del estudio es: general · medio · **cerrado (de la cintura para arriba)**
  · cercano (cabeza y hombros llenan el cuadro) · macro. **«De la cintura para arriba» es CERRADO**,
  no medio.
- **MANOS** — qué sostiene, qué hace con ellas, o que están libres/apoyadas

Y cierran en **`no text. no ui.`**

**El frasco se NOMBRA, no se describe:** va **«frasco de gotero Mentra»** y nada más — sin *ámbar*,
sin *etiqueta clara*, sin *texto demasiado chico para leerse*. Describir la etiqueta es lo que le da
al motor material para inventarla. Lo que sí se declara es el **estado**: empezado, cerrado, todavía
en la caja.

**Con el gotero AFUERA del frasco, el líquido es ROSA** (frutos rojos) y hay que declararlo: adentro
del ámbar no se ve, pero apenas la pipeta sale, el color queda a la vista y el motor lo inventa.

**El avatar no lleva el gotero en la mano** salvo que el producto sea la escena. Ojo: el motor lo
agrega solo cuando la audioline nombra los activos, y le inventa la etiqueta — hay que mirarlo por
frame en los bloques que nombran la marca y en todos los que siguen.

## Cuántas imágenes

Una por **cambio real de cuadro** —personaje nuevo, otro fondo, otro ángulo, otro encuadre—, ni de
más ni de menos. Un talking-head suele resolverse con **una sola imagen** para toda la pieza.

Las variantes se escriben como **modificación anclada**: *«Sobre «X»: … Mismo encuadre, mismo fondo,
misma luz»*. Nunca como prompt nuevo desde cero — eso reinventa personaje, fondo y luz, y el elenco
deja de ser el mismo de un bloque a otro.

## La toma del gotero

Cabeza **derecha**, boca **apenas entreabierta**, la punta del gotero **entra** y descarga **debajo
de la lengua**, **cero gotas cayendo**, gesto rápido y cotidiano. Nunca lengua afuera ni cabeza atrás.
