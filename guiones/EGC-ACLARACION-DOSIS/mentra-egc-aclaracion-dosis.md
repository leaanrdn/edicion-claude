# EGC · ACLARACIÓN DE DOSIS — pedido de Gonza, 2026-08-16 (urgente, para el 17-08)

⚠ **NO ES EL c10 DE R45** (aclarado el 2026-08-19). Durante unos días la Matriz de R45 tenía
una fila 10 que apuntaba acá, y eso confundía dos cosas distintas: R45 va **100 % frío
inconsciente** y esto es un **comunicado de corrección de etiqueta** para el que ya compró.
El c10 de R45 pasó a ser una pieza propia («te acostumbraste»); esta sigue viviendo sola.

**Pieza suelta, no es una renovación.** Gonza la pidió por WhatsApp: *«amigo y urgente necesito
que para mañana tires este ad… porque nos equivocamos en las dosis y tenemos que salir a
aclarar… que sea con un avatar de doctor o avatar de un fabricante… con la fábrica atrás»*.

**Formato: EGC** (Employee/Owner Generated Content) — el dueño o alguien de la fábrica hablando
a cámara. **Es un formato NUEVO para la cuenta**, dado de alta hoy: el que habla no es un avatar
de paciente ni una autoridad médica prestada, es **la marca poniendo la cara**.

---

## ⚠ DOS COSAS QUE HAY QUE DECIDIR ANTES DE GENERAR

**1. La dosis va en el guión, y eso rompe la regla del 13-08.** *«La cantidad de gotas no va en
el guión»* — la posología vive en la etiqueta y en la landing. **Acá es al revés: la pieza EXISTE
para corregir la posología.** Es la excepción legítima, no un olvido. Se declara con
`LÉXICO DECLARADO:` y el gate la deja pasar imprimiéndola en cada corrida.
⚠ **Y no vuelve como norma:** la próxima renovación sigue sin decir gotas. Esta pieza es un
comunicado, no un creativo de venta.

**2. La fábrica de fondo la marcó la auditoría del 09-08 como «fabricar evidencia».** Textual:
*«mostrar un galpón ajeno es fabricar evidencia»*. Se rechazó cuando era **un galpón cualquiera
puesto para dar sensación de escala**.
→ **Si el fondo es la planta real donde se fracciona el producto, pasa** y además es lo que hace
creíble al formato EGC. → **Si es un galpón genérico de stock, no pasa**: se cambia por un
**depósito/oficina de la marca con cajas del producto**, que dice lo mismo sin inventar una
fábrica que no es nuestra. **Confirmar con Gonza cuál de las dos es.** El prompt de abajo está
escrito en la versión segura (depósito con cajas); si la planta es real, se cambia una línea.

---

## Ficha

| | |
|---|---|
| **Formato** | EGC · fabricante a cámara |
| **Público** | compradores recientes + los que vieron la etiqueta (retargeting) y frío que lo verá como prueba de transparencia |
| **Ángulo** | el error propio, dicho de frente — la honestidad como diferencial |
| **Duración** | ~39 s · 6 bloques |
| **Subs** | karaoke amarillo puro |
| **Base × dinámica** | EGC · aclaración |

LÉXICO DECLARADO: la pieza dice **«treinta gotas por día: quince a la mañana y quince a la noche»**, contra la regla del 13-08 (la posología no va en el guión). El motivo es el formato: es un **comunicado de corrección de etiqueta**, el dato ES el contenido del ad. No sienta precedente para las renovaciones.

> **Por qué funciona como ad y no solo como comunicado:** el que mira aprende tres cosas —que
> existe una dosis efectiva, que la marca corrige sus errores a cara descubierta, y que hay 60
> días de garantía. Es prueba social sin testimonio: **la honestidad como diferencial**
> (ángulo 15 del doc de Gonza, «si te prometen curar el tinnitus, corré»).

---

## EL GUIÓN

`[HOOK]` Si compraste el gotero para el zumbido y viste una dosis distinta en el frasco y en la página, pará: te lo aclaro yo, que fabrico esto.

`[EL ERROR]` Hubo un error nuestro al cargar la información del producto: la posología salió mal impresa en la etiqueta de ese lote y también en la web.

`[LA CORRECTA]` La dosis correcta es treinta gotas por día: quince a la mañana y quince a la noche, abajo de la lengua. Eso es lo que hay que tomar.

`[POR QUÉ ESA]` Con menos no llegás a la cantidad de activos que hace falta para que el zumbido empiece a bajar en las primeras semanas. Por eso insisto.

`[LA CONFIANZA]` Ya lo estamos corrigiendo en todos lados. Si tomás alguna medicación, consultá con tu médico antes de arrancar.

`[CIERRE · OFERTA]` Y quedate tranquilo: tenés sesenta días de garantía. Si el zumbido no baja, te devolvemos cada peso.

---

## TEXTO EN PANTALLA (edición)

Cartel con `texto_pantalla.py --estilo blanca`, arriba, sin tapar la cara:

| entra en | dice | dura |
|---|---|---|
| `[LA CORRECTA]` | `30 GOTAS POR DÍA` | 2,5 s |
| `[LA CORRECTA]`, después del anterior | `15 MAÑANA · 15 NOCHE` | 2,5 s |

**Es la única pieza donde el cartel repite el dato hablado**: en un comunicado de corrección, la
redundancia es la función — el que lo vea sin audio tiene que quedarse con el número.

---

## PROMPTS DE IMAGEN

**Una sola imagen** (talking-head EGC, cámara fija). Bloques todos sobre la misma.

### ▸ Imagen **Fabricante en el depósito** (madre)

`ugc, iphone shot. Hombre argentino de 45 años, pelo corto oscuro, camisa de trabajo azul
arremangada, de pie en el depósito de la empresa junto a estanterías con cajas de cartón
apiladas, de frente a cámara y mirando a cámara. luz de galpón pareja y fría. no text. no ui.
no blur.`

⚠ **Si Gonza confirma que la planta es real**, reemplazar «el depósito de la empresa junto a
estanterías con cajas de cartón apiladas» por «la planta de fraccionamiento, con las mesadas de
acero detrás». Nada más cambia.

⚠ **Sin frasco en la mano en el HOOK**: el que habla es el fabricante, no un vendedor. El frasco
entra recién en `[LA CORRECTA]`, cuando señala la etiqueta — ahí sí, **frasco de gotero Mentra**
en la mano.

---

## Estado

| | |
|---|---|
| guión | cerrado 16-08 · falta confirmar fábrica real vs. depósito |
| clips | por generar (1 imagen madre, 6 bloques) |
| pendiente | que Gonza confirme el punto 2 |
