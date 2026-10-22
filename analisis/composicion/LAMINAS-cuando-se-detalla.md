# Lámina / pizarra detrás del avatar — ¿se DETALLA su contenido o va mínima? (2026-09-24)

Pedido de Leandro sobre R65·c1: *«al tener más protagonismo la pizarra y su contenido, debes detallar
su contenido»* + *«analizar y recolectar info»* para reconocer el caso en referencias futuras.

**Método.** Un frame por referencia (`analisis/_img-r64-r65/`). Avatar medido con segmentación
(rembg `u2net_human_seg`: % del cuadro que ocupa la persona, bbox y centro horizontal). Lámina
estimada sobre grilla del 10 % (bbox visible, sin lo que tapa el avatar). Los % son del cuadro 9:16.

## Los casos

| ref → pieza | avatar: área · centro x · encuadre | lámina: dónde · área visible | orientación · legible | ratio lám/avatar | resolución |
|---|---|---|---|---|---|
| **vid1 → R65·c1** | **22 %** · **x 25 %** (tercio izq) · plano medio LARGO, sentado, cabeza→rodillas | pizarra **x 33-100 %, y 0-62 %** · **~41 %** | **frontal**, título + subtítulo + ~10 rótulos, se leen en el teléfono | **≈1,9** | ⭐ **SE DETALLA** (Leandro 24-09) |
| tinn1 → R64·c1 | 48 % · x 47 % (centro) · plano medio, sentado | pizarra arriba-der **x 45-100 %, y 0-45 %** · ~25 % | frontal, título «Anatomía del oído» + 5 rótulos legibles | ≈0,5 | **mínima** (`near off-screen, discreta`) tras 2 A/B — con detalle se comía el cuadro |
| vid7 → R65·c7 | 34 % · x 63 % · plano medio hasta el muslo, de pie | póster pared der **x 55-100 %, y 0-45 %** · ~15 % | **en perspectiva** (pared lateral), título en inglés legible | ≈0,45 | mínima + `TEXTO SIEMPRE EN ESPAÑOL` |
| vid5 → R65·c5 | 44 % · x 32 % · plano medio, de pie | póster arriba-izq **x 0-38 %, y 0-35 %** · ~13 % | frontal, dibujo grande, rótulos chicos | ≈0,3 | fuera del prompt (manda la maqueta) |
| tinn2 → R64·c5 | 47 % · x 47 % · plano medio | «EAR ANATOMY» izq **x 0-35 %, y 20-55 %** · ~12 % | frontal pero tapado por el avatar | ≈0,25 | mínima |
| vid3 → R65·c3 | 49 % · x 44 % · plano medio hasta cintura | lámina arriba-der **x 60-90 %, y 8-30 %** · ~6 % | chica, tapada por el cartel del hook | ≈0,12 | mínima |
| vid4 → R65·c4 | 62 % · x 51 % · plano medio corto | láminas sepia borde izq **x 0-30 %, y 0-40 %** · ~8 % | cortadas por el borde, sin letras | ≈0,13 | SIN RÓTULOS |

## Lo que distingue al caso «se detalla» (vid1) de los demás

1. **La lámina ocupa MÁS cuadro que el avatar** (ratio ≈1,9; el resto ≤0,5). Es la señal más limpia.
2. **El avatar está CORRIDO a un costado** (centro x 25 %) y **chico** (22 % del cuadro, plano medio
   LARGO hasta las rodillas): el encuadre le deja la otra mitad a la pizarra a propósito. En todos los
   demás el avatar está centrado (x 44-51 %) o la lámina queda en una esquina.
3. **La lámina está de FRENTE y SIN TAPAR**: el avatar no se le superpone (va al lado, no delante).
   En vid7 el póster está en perspectiva sobre una pared lateral; en tinn2 y vid3 la persona o el
   cartel la tapan.
4. **El texto se LEE en el teléfono**: título y rótulos grandes. Si se lee, el motor lo va a escribir
   igual — y sin declararlo lo escribe en inglés o con el producto de otro (vid1 traía Tinicalm).
5. **Es la escena ENTERA**: vid1 son 263 s de un solo plano; la pizarra está en cuadro todo el video.

## El criterio (para la próxima referencia)

- **≥3 de estas 5 → se DETALLA el contenido Y SE CALCA EL DIBUJO de la referencia** (Leandro,
  2026-09-24: *«que c1 tenga el mismo dibujo de la referencia»*): título + subtítulo + la
  disposición del esquema (qué va arriba, qué va en fila, hacia dónde van las flechas y qué color
  marca lo importante) + los rótulos, todo en español. **El producto de la referencia se reemplaza
  por «el frasco de gotero Mentra»** (*«el producto solución es el gotero Mentra Labs en lugar del
  parche»*). Fuera sólo lo que es texto corrido (listas de causas) y lo ajeno (libros en inglés).
  Va **en UNA oración** con la palabra «pizarra»: así el gate de 40 palabras la descuenta como
  dictado de la referencia. Un bloque la **señala** (`senalar`).
  ⚠ Esto contradice el «sin técnica de dibujo» del A/B de tinn1 — allá la pizarra NO era
  protagonista y describirla la hacía comerse el cuadro; acá comerse el cuadro es lo que se busca.
- **ratio ≤0,5 con avatar centrado → va MÍNIMA** (`near off-screen, discreta, con dibujo sobre
  anatomía del oído` + guarda de idioma). Ojo: tinn1 tiene texto legible y frontal y **igual** va
  mínima — lo que la define es que el avatar manda (48 % y centrado).
- **Sin letras o cortada por el borde → `SIN NINGÚN RÓTULO`.**
- Zona gris (ratio 0,5-1, o avatar corrido pero lámina chica): **preguntar a Leandro** mostrando el frame.

⚠ Medido sobre UN frame por referencia. Si el encuadre cambia durante el video, medir el plano que más dura.
