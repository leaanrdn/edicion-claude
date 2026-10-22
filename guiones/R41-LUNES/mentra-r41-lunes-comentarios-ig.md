# R41 · LUNES — comentarios de Instagram en pantalla (los 10)

**El formato es el «comentario respondido»** — el más robable del corpus de competencia (4 de 11
lo usan: captura de IG pegada 3-4 s) y nuestro winner del 22/7 es exactamente eso. **En los cuatro
dualcast la pregunta de la voz en off YA ES el comentario**: la tarjeta muestra escrita la misma
pregunta que la VO hace, y el profesional le responde a cámara. En los talking-head, el comentario
es la objeción que el hook responde.

**Reglas:** todos son PREGUNTAS u objeciones — ninguno testimonia resultado (la prueba social
falsa con nombre está prohibida). Usuarios inventados, genéricos. Texto corto (≤15 palabras),
legible en pantalla de teléfono.

## El circuito (memoria `overlays-captura-pipeline`)

```
prompt de tarjeta → imagen → LEER LA CAPTURA ENTERA (el motor escribe mal: «contc:testo», «2h ago»)
   → recorte al bbox de lo no-blanco + esquinas redondeadas
   → python pegar_comentario.py <final.mp4> <card.png> <salida> [job.json] [--lateral] [--desde= --hasta=]
```

- La cara se detecta sola; la tarjeta va a la banda libre entre cara y subs.
- **Dualcast (c1-c4, c8):** ventana default (fin de la 1ª oración = la pregunta de la VO). 
- **Talking-head (c5, c6, c7, c9, c10):** `--hasta=4` (3-4 s de hook, como la competencia).
- `--lateral` si la tarjeta pisa el frasco/prop (pasó en R34-c5).
- Si un renglón sale mal escrito: **se parchea con Helvetica** (`fonts/helvetica-255/Helvetica.ttf`,
  size 43 calibrado), no se regenera.

---

## Los 10 prompts (molde validado en R34 — cambia usuario, foto y texto)

### c1 · la edad (M65+)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de una mujer mayor de pelo canoso a la izquierda, el nombre de usuario en gris «marta.beatriz1953», la marca de tiempo «3 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «¿esto se puede reducir a mi edad? tengo 71 y el pitido no me deja en paz». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c2 · los cuatro otorrinos (M55-64)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de una mujer de unos 60 años a la izquierda, el nombre de usuario en gris «silvia.noemi.g», la marca de tiempo «5 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «fui a cuatro otorrinos y todos me dijeron que conviva con el pitido. hace once años». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c3 · nunca lo consulté (H65+)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de un hombre mayor a la izquierda, el nombre de usuario en gris «osvaldo.rey48», la marca de tiempo «1 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «tengo el pitido hace años y nunca lo consulté con nadie… ¿ya es tarde?». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c4 · los audífonos (H55-64)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de un hombre de unos 60 años con anteojos a la izquierda, el nombre de usuario en gris «rodolfo.paez62», la marca de tiempo «2 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «gasté una fortuna en audífonos y el pitido lo escucho igual que antes». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c5 · dos de los síntomas (M55-64)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de una mujer de unos 58 años a la izquierda, el nombre de usuario en gris «gracielapereyra.ok», la marca de tiempo «4 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «el zumbido no me para nunca y encima me despierto a las tres de la mañana». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c6 · ¿el Ginkgo sirve? (H55-64)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de un hombre de unos 58 años a la izquierda, el nombre de usuario en gris «carlos.h.molina», la marca de tiempo «6 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «¿el ginkgo sirve de verdad para el pitido o es otro cuento más?». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c7 · ya tomo dos cosas (M45-54)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de una mujer de unos 48 años a la izquierda, el nombre de usuario en gris «vale.arias.fit», la marca de tiempo «2 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «tomo algo para dormir y algo para los nervios y el zumbido sigue igual 😔». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c8 · ¿me resigno? (M45-54)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de una mujer de unos 50 años a la izquierda, el nombre de usuario en gris «anamaria.lopez.9», la marca de tiempo «1 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «¿el zumbido se puede reducir o me resigno como me dijeron en la consulta?». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c9 · sin tregua (H65+)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de un hombre mayor de pelo blanco a la izquierda, el nombre de usuario en gris «hector.duarte51», la marca de tiempo «7 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «el pitido no me da tregua ni de día ni de noche, ¿qué es lo que me falta?». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### c10 · ¿sigue la promo? (M45-54, BOF)
`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de una mujer de unos 47 años a la izquierda, el nombre de usuario en gris «pau.gimenez.ba», la marca de tiempo «45 min», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «¿sigue la promo del tres por dos? lo quiero pedir antes de que termine». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

---

**Al aplicar:** los finales están en `FINAL CLAUDE/r41-cN_*` — la tarjeta se pega SOBRE el final
(una pasada, no hay que re-editar). Salida sugerida: mismo nombre + `_comentario`. Verificar el
frame post-render SIEMPRE (regla de overlays).
