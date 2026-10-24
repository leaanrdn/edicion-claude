# Análisis de 16 referencias de edición — 23-10

> Para Leandro. Arriba va lo que hice; después, los 16 videos en una tabla; después, los criterios recurso por recurso (siempre con «¿en qué se diferencian?»); al final, los **CHOQUES con nuestras reglas** (§8), que esperan tu respuesta: **nada se asentó todavía**.
> El detalle de cada video (los 5 ejes medidos: aperturas · tiempos · espacio · tipografía · contexto con el guión) está en su informe: [carpeta de informes](EdicionClaude/analisis/refs-edicion-2026-10-23/).

---

## 1. Qué hice, paso a paso

1. **Medí lo mecánico en local, sin tokens de Claude** (≈23 min de máquina): cortes de escena, texto en pantalla cada 1/3 s (OCR), cabeza/ojos/mentón/hombros de la persona (YOLO), zoom de cada plano y transcripción palabra por palabra (Whisper; v08 y v15 en inglés).
2. **Armé una línea de tiempo por video**: qué se DICE · qué se LEE · dónde está, medido contra la cabeza.
3. **8 agentes (Sonnet), 2 videos cada uno**, emparejados por parecido para que cada uno se pregunte «¿en qué se diferencian?» (v01-v09 · v02-v06 · v03-v14 · v10-v13 · v11-v16 · v08-v12 · v07-v15 · v05-v04).
4. **Miré con mis ojos sólo lo que lo mecánico no puede**: los casos de «detrás de la cabeza» (6 confirmados, §5) y una afirmación de un agente que resultó **FALSA** (v01: «las placas van por detrás de las manos». En 45,3 s la placa TAPA las palmas, así que queda como «no confirmado»).
5. **Esta síntesis.**

**Costo:** los agentes, ≈1,39 M tokens (contador de agentes; no es comparable con `costo_edicion.py`), más el coordinador. **Tiempo:** ≈23 min de medición local, 2 tandas de 4 agentes en paralelo, y la verificación y la síntesis.
**Asentado como imprevisto** (2 filas en `IMPREVISTOS.md` §1): la afirmación falsa de profundidad de un agente, y `fuente_texto.py`, que falla con texto de color.

---

## 2. Los 16 de un vistazo

| # | de qué habla | formato | subtítulo | lo que lo distingue | detrás de la cabeza | informe |
|---|---|---|---|---|---|---|
| [v01](<La estructura de una marca que factura 142 millones a un Roas de 40.mp4>) | agencia de ads: caso 142 M a ROAS 40 | talking head único + placas sobre el torso | palabra por encuadre, seco, chico (≈43 px), 270 px bajo el mentón | placas UI con DATOS reales (tabla de Meta con círculo rojo, «10 > 50») 1-3 cuadros antes de la palabra; «MUY»×3 en 3 huecos | no (lo de las manos: no confirmado) | [v01.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v01.md) |
| [v02](<y que bonito es poder vivir con este don🫰🏼 ¿alguién más dentro de este 20% te leeeo🌸🤍 #sensi.mp4>) | personas altamente sensibles | talking head + fotos flotantes + ventana | REVELA 1→2 renglones, **sobre la frente** | constelación de 7 cards que se acumula con la lista; ventana ×3 (una foto por sustantivo) | no | [v02.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v02.md) |
| [v03](<El tema no es el problema, es cómo lo haces tuyo. 👀“Acompáñame un día en mi vida” es aburrido.“.mp4>) | el tema no importa, importa cómo lo hacés tuyo | talking head + jump cuts de escala | palabra por encuadre, seco, **arriba del pelo** | 14 memes-ventana en el pecho, uno por idea, que reaccionan a la EMOCIÓN | no | [v03.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v03.md) |
| [v04](<Muchas veces un vídeo no despega por detalles tan pequeños que ni te das cuenta de que los estás.mp4>) | 4 reglas para que un video se viralice | 1 plano sin cortes, con la laptop delante | 1 renglón arriba del pelo; **máquina de escribir 0-3 s** y después seco; acento celeste | tabla 4×4 SOBRE la pantalla de la laptop que se va llenando (checklist de progreso); CTA con card de perfil | no (la mano pasa delante de la placa) | [v04.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v04.md) |
| [v05](<Asi te vas a convertir en un editor 10-10Seguime para mas contenido como este.mp4>) | 3 claves para ser editor | **PIP rectangular** (45 %) que salta sobre 19 fondos-póster | 1 renglón seco que sigue al PIP | un fondo por idea, corte cada ≈2 s; el plano MÁS largo va en lo más importante | no | [v05.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v05.md) |
| [v06](<Cómo cambiar tu identidad rápido.mp4>) | autoimagen (Psycho-Cybernetics) | selfie, **0 recursos** | frase entera en **tarjeta blanca**, centro fijo y≈1220 | todo el ritmo = jump cut + cambio de bloque en cada pausa (12 veces) | no | [v06.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v06.md) |
| [v07](<Si le pedís a Claude “escribime un Reel viral sobre este tema”, probablemente termines con un gu.mp4>) | guiones virales con Claude | talking head + ventanas abajo | serif chico pegado al cuello, **nunca se mueve** | B/N = «lo que no hay que hacer»; logo de Claude al nombrarlo; card de perfil con botón | no | [v07.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v07.md) |
| [v08](<Drop “EDIT” below and I’ll send you the link!Here’s a new edit showing off how INSANE this is 🤯.mp4>) | «Claude editó todo esto» | talking head + placas UI animadas ARRIBA | 1 renglón en caja verde + karaoke, banda fija y≈1360 | marca única (serif + verde/crema), un objeto UI por concepto, CTA actuado, ráfaga de 8 capturas | **SÍ, es su firma** | [v08.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v08.md) |
| [v09](<Hay claves del éxito que no son un secreto 🙌🏼 Comenta “EXPONENCIAL” y recibe el acceso 🚀✨ Con.mp4>) | posicionamiento de oferta | **SPLIT 50/50**: papel crema arriba + persona abajo | 1 renglón serif; **se apaga** cuando el panel trae texto | cada regla = collage de 2 avisos famosos con flecha A→B | no | [v09.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v09.md) |
| [v10](<comenta “PILARES” y te mando una guía explicándote cómo nuncaaa quedarte sin ideas de contenido.mp4>) | pilares de contenido | cuerpo entero + 5-6 formatos | palabra por encuadre, chico, arriba del pelo | «+50» de 700 px DETRÁS de la cabeza y «al mes» DELANTE; hoja de cuaderno #1 #2 #3; objetos 3D literales; B/N REC como pausa | **SÍ** | [v10.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v10.md) |
| [v11](<Comenta “Páginas” y te llegan al privado !.mp4>) | 3 páginas para editores | mixto: full / placa blanca / split pantalla-persona | 1 renglón; **cambia de altura con el formato** | misma gramática por ítem (fundido a blanco → placa con nombre → split con captura); 3 chips de íconos = «tres» | **SÍ** (ventana de CapCut) | [v11.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v11.md) |
| [v12](<Comenta “EDITAR” para obtener esta herramienta 👩🏻_💻🤝🤖.mp4>) | 12 efectos «editados por Claude» | persona SIEMPRE recortada sobre fondos creados | palabra por encuadre, torso fijo | un rótulo por efecto, dicho en el mismo cuadro: es un catálogo de plantillas | **SÍ** | [v12.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v12.md) |
| [v13](<¿Cuántas veces debes publicar en Instagram para crecer Uno de los errores que más veo en mis cli.mp4>) | cuántas veces publicar | 9 formatos en 33 s | **sin sub corriente**: sólo frases clave grandes en el torso | la cifra va ×2 y en coral; el fondo se desenfoca cuando entra una placa; card de comentario que se tipea | **SÍ** (el cartel del hook) | [v13.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v13.md) |
| [v14](<La importancia del Branding Visual se Resume a esto.mp4>) | branding visual de artistas | **LETTERBOX** (ventana entre barras negras) | **apilado con 4 estilos** (uno por rol) | cartel-cita fijo 80 s en la barra negra; antes/después con fotos | no | [v14.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v14.md) |
| [v15](<My Video vs. My Script. Want to see how I scripted these viral videos Comment “SCRIPT” and I wil.mp4>) | mi video vs mi guion | persona baja, el tercio de arriba libre | sans chico; se parte en 2 zonas cuando entra la card | el mismo ciclo de 2,1 s repetido ×4; card de comentario tipeada con la voz | **SÍ** (el papel del guion) | [v15.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v15.md) |
| [v16](<Estás 3 páginas te van a ayudar con los recursos de tus ediciones 🙌Vos las usas#capcut #edicion.mp4>) | 3 páginas de recursos | 1 toma, zoom en escalones | 2 renglones, el 2.º en amarillo, entra con desenfoque | nombre = eventual amarillo + su LOGO 1-3 cuadros después; luz al cerrar cada bloque | no | [v16.md](EdicionClaude/analisis/refs-edicion-2026-10-23/v16.md) |

Comparaciones de a pares: [v01-v09](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v01-v09.md) · [v02-v06](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v02-v06.md) · [v03-v14](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v03-v14.md) · [v10-v13](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v10-v13.md) · [v11-v16](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v11-v16.md) · [v08-v12](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v08-v12.md) · [v07-v15](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v07-v15.md) · [v05-v04](EdicionClaude/analisis/refs-edicion-2026-10-23/par-v05-v04.md)

> Ojo con el contexto: son 16 videos de **contenido orgánico de creadores** (enseñan, venden un curso o piden un comentario), no anuncios de respuesta directa para un público de 30+ con tinnitus. Por eso, en cada recurso nuevo (§7) digo si le sirve a Mentra o no.

---

## 3. Lo que hacen todos (o casi): confirma reglas que ya tenemos

- **Un solo color de acento**: 13 de 16. Las excepciones son v08 (una paleta de marca de 2-3 tonos), v11 (dorado y amarillo) y v16 (naranja, azul y amarillo en el cartel).
- **Un solo estilo de subtítulo por video**: 15 de 16. La excepción es v14.
- **Una sola lectura por tramo**: cuando el recurso trae texto, el sub se APAGA (v02 en la ventana, v09 con el panel, v10 con la placa que se escribe; v13 directamente no tiene sub corriente).
- **El recurso entra antes de la palabra o justo en ella**: 1-3 cuadros antes (v01, v09), ±2 cuadros (v02), 2 a 10 cuadros antes (v14). Cuando el recurso PRESENTA a alguien se adelanta más (v02: el retrato entra 0,5 s antes de «psicóloga»).
  - Excepción con criterio: el logo entra 1-3 cuadros DESPUÉS del nombre escrito (v16). Primero se lee y después se reconoce.
- **Casi nadie usa luz**: 14 de 16 (sí la usan v13 y v16).
- **Nadie respeta una «zona segura»**: el texto llega a y≈100 y a y≈1740. Coincide con lo que decidimos el 22-10.
- **CTA por comentario con una palabra clave**: 9 de 16. Además, cada vez más el CTA **se actúa**: la card se tipea con la voz (v08, v13, v15), el botón cambia de color (v07), aparece una card de perfil (v04).
- **Hook 0-3 s distinto del resto**: un cartel grande (v02, v05, v07, v08, v10, v13, v16), la máquina de escribir (v04) o una sola palabra en mayúsculas (v06).
- **El cartel ocupa ≈75 % del ancho**: v05 74 %, v07 69 %, v14 72 %, v15 80 %. Confirma nuestra regla del 75 %.
- **Lo que se tapa es lo pasivo** (brazo, pared, torso), **nunca la cara**.

---

## 4. Criterios recurso por recurso

### 4.1 Subtítulo

**Dónde va y por qué**

| zona | videos | por qué esa zona |
|---|---|---|
| **arriba del pelo** | v03 (y≈510), v04 (a ≈57 px del pelo), v10 (y≈850) | abajo vive el recurso: los memes en el pecho (v03), la laptop con la tabla (v04), los objetos y las placas (v10) |
| **sobre la frente** | v02 (y≈778) | abajo y a los costados van las cards. Tapa parte de la cara: es la variante más pobre |
| **pegado bajo el mentón** | v07, v09 (136 px bajo el mentón) | el recurso va debajo del sub (las ventanas de v07) o en la otra mitad (v09) |
| **banda fija en el torso, lejos de la cara** | v01 (270 px bajo el mentón), v08 (y 1360), v12 (y 1346), v16 (≈200 px bajo el mentón), v06 (tarjeta en y 1220) | arriba viven los recursos (v08, v12): dos zonas fijas que nunca se juntan |
| **sigue a otra cosa** | v05 (sigue al PIP), v11 (en el split pasa de 1180 a 782, la costura) | la «cabeza» cambia de lugar |

**Criterio más importante:** el lado del sub lo decide **dónde viven los recursos de TODO el video**. El sub va del lado contrario al de la capa gráfica y se queda ahí; sólo se muda si cambia el formato.
- Coincide con nuestra regla («pegado a cabeza+cuello del lado con más aire; el lado libre es para los inserts»).
- La diferencia: ellos eligen el lado UNA vez, pensando en el video entero, no plano por plano.

**Tamaño:** todos usan sub **chico** (43-65 px de letra en 1080×1920). Ninguno usa como sub corriente un tamaño como nuestro GRANDE (85 px): lo grande es siempre el texto eventual. Ver el choque 2.

**Modos**
- Palabra por encuadre: v01, v03, v10, v12. En los 4 el video tiene una capa gráfica densa, y la palabra sola deja lugar.
- 1 renglón: v04, v05, v07, v08, v09, v11.
- 2 renglones: v02 (revela), v06 (tarjeta), v16 (el 2.º en amarillo).
- Apilado: v14.
- Sin sub corriente: v13 (sólo frases clave).

**Aperturas**
- Seco: la mayoría.
- Revela, que se adelanta 3-9 cuadros a la voz: v02.
- Desenfoque de entrada de 4-5 cuadros: v16.
- Máquina de escribir sólo en 0-3 s: v04.
- Karaoke con lo no dicho apagado: v08.

**Cómo marcan el acento** (siempre UNO por video)
- La palabra que ES la regla: v04, celeste.
- La frase-bisagra entera: v02.
- El 2.º renglón: v16.
- Un estilo por rol: v14.
- Una sola palabra en mayúsculas en todo el video: v06.
- La palabra 40 % más grande dentro del sub: v04.

**¿En qué se diferencian?**
- **v02 vs v06** (los dos de 2 renglones): v02 suma palabra por palabra y se anticipa a la voz. v06 cambia la frase entera con el corte y resuelve el contraste con una caja blanca. Son dos formas opuestas de leer: v02 acompaña, v06 marca.
- **v03 vs v12** (los dos palabra por encuadre): v03 lo pone arriba porque los memes van abajo; v12 lo pone abajo porque el rótulo va arriba. Es el mismo modo con la zona invertida, por la misma razón.
- **v05 vs v07**: v05 mueve el sub con el PIP; v07 **nunca** lo mueve y acomoda los recursos alrededor. Nosotros lo movemos con `mv_zonas`: v07 muestra que también funciona dejarlo quieto y mover lo demás.

### 4.2 Textos eventuales

**Cuándo aparecen**
- Una cifra: «+50» en v10; «24HRS» y «1 DÍA» en v13.
- El nombre de una herramienta: v11 (script dorado), v16 (amarillo + logo).
- La palabra del CTA: «Prompt» en v07, «PÁGINAS» en v11, «MY SCRIPT» en v15.
- Una repetición hablada, que pasa a repetición escrita: v01 dice «muy, muy, muy» y pone «MUY» en 3 huecos distintos.

**Cómo rompen el sub**
- Tamaño de ×2 a ×6 (en v10 el eventual mide 6 veces el sub).
- El color de acento.
- Otra familia de letra (serif o script contra sans).
- Otra zona: el hueco de arriba (v10) o el torso (v13, v15).

**Criterio:** el eventual va en lo que querés que se RECUERDE (un número, un nombre, la palabra a comentar), no en «lo importante» en general.

**¿En qué se diferencian?**
- **v11 vs v16** (los dos marcan el nombre de una herramienta):
  - v11 rompe la FAMILIA (script dorado) y sólo en la herramienta que DESCARTA (CapCut): el eventual también sirve para lo que no se recomienda.
  - v16 rompe color y peso, no la familia, y suma el logo.
- **v10 vs v13** (los dos marcan cifras):
  - En v10 la cifra es monumental, va detrás de la cabeza y ES el gancho del hook.
  - En v13 la cifra mide el doble del renglón, vive en el torso y brilla en coral.
- **v15** repite el MISMO eventual 4 veces: la repetición es el formato (se aprende en una vuelta). Nosotros pedimos variedad entre videos, no dentro de uno, así que no choca.

**Caja:** sólo v01 la usa (el hook con «RESULTADOS» en caja lavanda). Es 1 de 16; ver el choque 5.

### 4.3 Carteles

**Hook fijo de 0-3 s**
- v02: arriba, repite la voz.
- v05: 3 renglones, 0-5,2 s, sobre la cabeza.
- v16: pegado a la lámina de la pared desde el cuadro 0; se va con el primer corte.
- v07: 3 renglones con dos letras, que entran escalonados.
- v08 y v13: detrás de la cabeza.

**Rótulo de tramo** (cambia con el corte)
- v12: el nombre de cada efecto.
- v15: «MY VIDEO vs MY SCRIPT», 8,3 s.

**Cita fija durante todo el video**
- v14: 131 caracteres en la barra negra del letterbox, durante 80 s. Es la objeción que el video rebate, así que funciona como una card de comentario permanente, no como un cartel de copy.

**¿En qué se diferencian v16 y v02?** El cartel de v16 está sobre un **objeto de la escena** (la lámina de la pared), así que se lee como parte del lugar. El de v02 flota en el hueco. Es la misma idea que el «detrás de la cabeza» de v11: que el texto parezca de la escena.

### 4.4 Placas

| familia | videos | qué hace |
|---|---|---|
| **UI literal** (el objeto que se nombra) | v08 (un menú desplegable para «modelo», una perilla para «esfuerzo», un tachado para «sin experiencia»), v01 (la tabla de Meta con círculo rojo), v12 | se entiende sin leer |
| **collage editorial** | v09 (2 avisos famosos + flecha A→B sobre papel) | autoridad prestada |
| **capítulo** | v10 (hoja de cuaderno #1 #2 #3 con la persona en PIP), v11 (placa blanca a pantalla completa con el nombre) | da estructura |
| **placa que se LLENA** | v04 (tabla 4×4 sobre la laptop) | no se lee: funciona como barra de progreso |
| **lista resumen antes del CTA** | v13 (sobre el a-roll desenfocado y oscurecido), v12 (panel resumen) | junta todo en una imagen |

- **¿En qué se diferencian v01 y v09** (las dos son consultoras)?
  - v01 pone la evidencia SOBRE el cuerpo: un dato propio, es decir, «mirá mis números».
  - v09 la pone en otra mitad: un ejemplo ajeno, es decir, «mirá a las marcas grandes».
  - Una placa es prueba; la otra, autoridad.
- **Criterio:** una placa es un objeto que se reconoce sin leer.
  - Si hay que leerla, tiene que ser corta.
  - Si es densa, o no pretende que se lea (v04) o va en una ventana del lado con aire, entrando con un zoom-out (v10).
- **Entrada:** v13 desenfoca y oscurece el fondo (≈50 %) cuando entra una placa grande. Así sube el contraste sin tapar a la persona.

### 4.5 Inserts y b-roll

**El hallazgo grande: NINGUNO usa b-roll de video de stock.** Lo que cumple esa función es:
- **foto fija estética**, una por sustantivo, que en las enumeraciones dura 0,65 s (v02);
- **meme de reacción**, uno por idea, que reacciona a la EMOCIÓN: «aburrido» muestra una cara de hastío (v03);
- **captura REAL con la cifra legible**, que funciona como prueba: 1.698.138 views (v07), 5,6 M… (v15), el perfil real del cliente (v13);
- **el logo de la herramienta al nombrarla** (Claude en v07; CleanPNG, Pixabay y Flaticon en v16);
- **un objeto 3D literal**: celulares para «3 cuentas», una cámara (v10);
- **una pantalla filmada donde la mano escribe lo que dice el cartel** (iPad en v13);
- **un fondo por idea** detrás del PIP (v05);
- **una ráfaga de 8 capturas en 1,6 s** que muestra una «prueba masiva» sin pedir que se lea (v08).

**Cuándo entra cada uno**
- Lo que presenta, se adelanta.
- Lo que enumera, cae en la palabra.
- El logo, después del texto.

**¿En qué se diferencian v02 y v03** (los dos usan ventanas)? v02 ilustra el **sustantivo** («colores» → una foto de colores) con un tono calmo. v03 ilustra la **emoción** («aburrido» → una cara de hastío) con humor.

**Pausas:** v02 deja 17-22 s sin recursos entre ráfagas (trabaja por oleadas) y v03 saca los memes en la tesis. **Criterio:** lo más importante se dice SIN un recurso encima.

**Para Mentra:** el b-roll de video y el 3D sublingual ya los tenemos. Lo que se puede llevar es:
- la **captura real con la cifra** (reseñas, cantidad de compradores; sólo datos verdaderos de `/marcas`);
- el **objeto literal al nombrarlo** (el gotero, el oído).

### 4.6 Zooms, cortes y ritmo

- **Sin zoom**: v01, v04, v05, v09, v14. El ritmo lo dan las placas, los fondos o el sub.
- **Jump cut con re-escala de ±8-17 % por frase**: v03. **En cada pausa**: v06, 12 veces, sin partir nunca una palabra.
- **Escalones de 6-14 %** cada 0,3-1 s: v16.
- **Zoom-out de 0,82** cuando entra una ventana: v10.
- **La persona se acerca a la cámara** en el hook: v13.
- **Ritmo:** algo nuevo cada 0,7 s (v12, v15) hasta cada 4,6 s (v06). v02 trabaja por oleadas; v06, por goteo.
- **Criterio 1:** cuanto más cerrado el plano, menos recursos hacen falta (v06 es una selfie y funciona sin nada). Cuanto más abierto, más capa gráfica (v10 es de cuerpo entero y tiene mucha).
- **Criterio 2:** lo importante recibe MÁS tiempo (v05: 3-4 s en lo más importante contra 0,5-0,7 s en lo que enumera).

### 4.7 Formatos visuales

- Talking head a pantalla completa (la mayoría).
- **Split 50/50 con papel** (v09).
- **Split pantalla/persona** (v11), con la persona abajo y el sub en la costura.
- **PIP rectangular que se muda** de lugar para no tapar lo importante del fondo (v05). Nuestro PIP es silueta; el suyo, un rectángulo con bordes duros.
- **Letterbox** (v14): una ventana de 1080×1100 entre barras negras con degradé.
- **Persona recortada sobre fondos creados** (v12).
- **Hoja de cuaderno con PIP** (v10).
- **B/N como código**: «lo que no funciona» en v07, o pausa con marco REC en v10.
- **Cambio de formato justo en el nombre del producto** (v09, a los 40,57 s pasa a pantalla completa sólo para «Exponencial»). Rompe el patrón para destacar.

### 4.8 Aperturas y animaciones

- **Máquina de escribir con cursor sólo en 0-3 s**, después seco (v04).
- **Revela** palabra a palabra con fundido de 0,2-0,3 s (v02).
- **Desenfoque de entrada** de 4-5 cuadros (v16).
- **Escalonados**: título de 3 renglones (v07), cascada de 4 flotantes (v02), 3 chips a 0,3 s uno del otro (v11).
- **Tipeo del CTA sincronizado con la voz** (v08, v13, v15).
- **Fundido a blanco** entre bloques (v11).
- **Letras que vuelan** y se parten detrás de la cabeza (v08).

**Criterio:** la animación cuesta atención. Los buenos la gastan en el **arranque** y en el **CTA**; en el medio, todo seco.

### 4.9 Espacios: cuatro maneras de repartir el cuadro

- **A. Arriba los recursos, abajo el sub**: v08, v12, v15.
- **B. Arriba el sub, abajo los recursos**: v03, v04, v10.
- **C. Dos mitades con roles fijos**: v09 y v11 (split); v14 (letterbox: barra = cartel, ventana = imagen, tercio inferior = sub).
- **D. Todo alrededor de la cara, nunca encima**: v02 (constelación).

En todos, **la cara es intocable**. Las únicas excepciones son la ventana grande de v02, que reemplaza el cuadro entero un momento, y la card que tapa el sub en v02 (un error, choque 10).

---

## 5. Detrás de la cabeza

| video | qué va detrás | para qué | qué cuesta | verificado |
|---|---|---|---|---|
| [v10](<comenta “PILARES” y te mando una guía explicándote cómo nuncaaa quedarte sin ideas de contenido.mp4>) | «+50» de 700 px (36 % del alto); «al mes» va DELANTE | una cifra monumental de gancho sin tapar la cara. El sándwich (texto detrás + persona + texto delante) da 3 capas de profundidad | el «5» se ve cortado; se entiende porque se dice | ✅ lo miré |
| [v08](<Drop “EDIT” below and I’ll send you the link!Here’s a new edit showing off how INSANE this is 🤯.mp4>) | «CLAUDE EDITED», los números 1·2·3 (22 % del alto), «BETTER RESULT.», «EDIT» volando | la firma visual del video: el índice de las 3 razones, sin tapar la cara | la gorra tapa parte del «2» | ✅ lo miré |
| [v12](<Comenta “EDITAR” para obtener esta herramienta 👩🏻_💻🤝🤖.mp4>) | «TÍTULOS DETRÁS DE LA SILUETA», cover de revista | DEMOSTRAR el efecto, que es lo que vende | se tapan letras; se entiende porque se oye | ✅ lo miré |
| [v13](<¿Cuántas veces debes publicar en Instagram para crecer Uno de los errores que más veo en mis cli.mp4>) | el cartel del hook «PARA CRECER EN INSTAGRAM?» | movimiento en el hook: la persona avanza hacia la cámara y «rompe» el cartel | ≈0,7 s **ilegible**, justo en el hook | ✅ lo miré |
| [v11](<Comenta “Páginas” y te llegan al privado !.mp4>) | una ventana de CapCut en perspectiva, sobre la pared | que el insert «viva en la escena» y no compita con la cara ni con el sub | casi nada (sólo se tapa el borde) | ✅ lo miré |
| [v15](<My Video vs. My Script. Want to see how I scripted these viral videos Comment “SCRIPT” and I wil.mp4>) | el papel del guion (grande) | la evidencia queda DETRÁS: la persona sigue mandando | nada | ✅ lo miré |
| [v01](<La estructura de una marca que factura 142 millones a un Roas de 40.mp4>) | «placas detrás de las manos» | — | — | ❌ **no confirmado**: a 45,3 s la placa TAPA las palmas |

**¿En qué se diferencian? Hay 3 usos distintos:**
1. **Que algo GRANDE no tape la cara** (v10, v08, v15). El texto es corto, ya se dijo o se dice en ese momento, y se entiende aunque falten 1-2 letras.
2. **Que algo parezca parte de la ESCENA** (la ventana sobre la pared en v11, el cover de v12).
3. **Movimiento en el hook** (v13). Es el más riesgoso: se pierde la lectura justo en los primeros 0,7 s.

**Lo que se repite en los 6:**
- El recorte es limpio, sin halo.
- Lo que se tapa es corto (1-3 palabras o una cifra) o se oye al mismo tiempo.
- La cara queda siempre libre.
- Siempre está en el hueco de **arriba**: detrás del pelo o la gorra, nunca detrás de la cara.

**Cuándo NO:**
- con un texto largo que se lee por primera vez y no se oye;
- con una persona que se mueve mucho (v13);
- con un recorte que deja halo.

**Cómo lo haríamos:** ya tenemos el recorte estándar (RVM + SAM) y la cabeza medida (YOLO). Alcanza con poner la capa de texto entre el fondo y la persona. **Choca con 2 reglas**: ver el choque 1.

---

## 6. Los videos sobre editar con Claude (v07, v08, v12, v15), leídos como lo haría yo

**v07 (guiones):** «No le pidas a Claude "un reel viral": dale un ganador transcripto y que escriba sobre ese molde».
- Es exactamente nuestro flujo de réplica: referencia → transcripción → guion con la misma estructura.
- Lo que suma: el **B/N como señal de «esto no»**.

**v08 (edición):** enseña 3 pasos. Cómo los veo yo:
1. **El modelo más grande, con el esfuerzo al máximo.** Nosotros hicimos lo contrario a propósito: los editores son Sonnet y el criterio lo pone el coordinador, por costo. Funciona porque el criterio vive en `reglas/`.
2. **Una guía de marca** (letras, colores, reglas) que Claude respeta en todo. La nuestra es `reglas/` + [RECURSOS-EDICION.md](RECURSOS-EDICION.md).
3. **Un tablero plano a plano** que la persona revisa ANTES de renderizar. **Esto es lo que nos falta.**
   - Hoy ves el render final.
   - Un tablero con un cuadro por plano (qué se dice, qué se lee, qué recurso entra) para comentar antes del render ahorraría correcciones.
   - Se puede montar sobre el editor de retoques (el artifact por tanda) con `storyboard.json`.
   - *Es una propuesta, no la lancé.*

**v12 (catálogo):** 12 efectos que son 12 plantillas: persona recortada + capas.
- **Ya los tenemos (5):** zoom, checklist, contador, pantalla verde/croma y split.
- **No los tenemos (7):** órbita, pared de capturas, interfaz, marco con la cabeza que sale del borde, cover de revista, seguimiento de rostro y títulos detrás de la silueta.
- Todos se arman con HyperFrames/Remotion y el recorte que ya usamos. El seguimiento de rostro sale casi gratis de la caja de la cara que ya medimos.

**v15 (guion):** no enseña, **muestra**: «mi video + mi guion» lado a lado, 4 veces, es la prueba. Lo que se puede llevar:
- el **ciclo repetido** (4 vueltas iguales de 2,1 s);
- el **CTA tipeado**.

**¿Hacen lo que predican?**
- v05 predica combinar letras en el sub y usa UNA sola; predica consistencia de marca y la cumple.
- v04 predica «grabate haciendo algo» y no lo hace.
- v08 sí: su video ES la prueba.

---

## 7. Recursos nuevos para el catálogo (nombres cortos propuestos)

| nombre | qué es | visto en | ¿le sirve a Mentra (ads, 30+)? |
|---|---|---|---|
| **DETRÁS** | texto o cifra entre el fondo y la persona | v08 v10 v12 v13 v15 | sí, para UNA cifra o el hook (choque 1) |
| **CIFRA GIGANTE** | un número de 20-36 % del alto | v08 v10 | sí, con datos de `/marcas` |
| **STICKER DE MARCA** | el logo real al nombrar algo, 0,6-1 s, entra después del texto | v07 v16 | sí: el gotero o el logo de Mentra al nombrarlo |
| **CTA ACTUADO** | la card de comentario se tipea con la voz | v08 v13 v15 | sí (ya tenemos la card; falta el tipeo) |
| **CARD PERFIL** | la pastilla de la cuenta con el botón Seguir | v04 v07 | no: un anuncio no pide seguir |
| **SUB TARJETA** | la frase entera en caja blanca, texto negro, cambio seco | v06 | quizás, para FOUNDER sin material |
| **MÁQUINA DE ESCRIBIR** | apertura con cursor, sólo 0-3 s | v04 (y v10 dentro de una placa) | sí, para el pool del arranque (choque 6) |
| **ESCALA EN EL SUB** | una palabra 40 % más grande dentro del sub | v04 | quizás |
| **CONSTELACIÓN** | cards que se suman alrededor de la cara durante una lista | v02 | sí, para listas de síntomas |
| **MEME-VENTANA** | un meme de reacción conocido, uno por idea | v03 | no (derechos y tono) |
| **PLACA UI** | un objeto de interfaz literal (menú, perilla, tachado) | v08 v01 | poco: Mentra no es software |
| **PLACA QUE SE LLENA** | checklist o tabla que avanza con cada ítem | v04 | sí («4 señales de…») |
| **CAPÍTULO** | una placa con número o nombre entre bloques | v10 v11 | sí, para «3 causas» |
| **CHIPS CONTADOR** | N íconos que cuentan «tres» antes de decir el primero | v11 | sí (ya figura como CHIP en «no existe todavía» del catálogo) |
| **FONDO DESENFOCADO** | el fondo se desenfoca y oscurece cuando entra una placa grande | v13 | sí |
| **LETTERBOX** | ventana entre barras negras, con degradé | v14 | quizás, en réplicas |
| **PIP MÓVIL** | PIP rectangular que se muda por plano sobre fondos por idea | v05 | no para ads |
| **B/N CÓDIGO** | blanco y negro = «lo que no funciona» | v07 v10 | sí, para el «antes» del dolor |
| **POP-OUT** | la cabeza rompe el borde de un marco | v12 | quizás |
| **SEGUIMIENTO DE ROSTRO** | 4 corchetes que siguen la cara | v12 | poco |
| **ÓRBITA · PARED · COVER** | plantillas de fondo | v12 | no para ads (son de orgánico) |
| **RÁFAGA** | 6-8 capturas de 0,2 s | v08 | choque 7 |

---

## 8. CHOQUES con lo vigente: decidís vos, nada asentado

1. **Detrás de la cabeza vs nuestros gates.**
   - **El problema:** 6 de 16 ponen texto detrás de la cabeza. Nuestro gate `texto_vs_cara_final` (no declarable) lo marcaría en rojo, y la regla «cartel arriba = centro del hueco entre y=0 y el pelo» no contempla ese caso.
   - **Recomiendo:** habilitarlo como recurso DECLARADO «DETRÁS», sólo para una cifra o 1-3 palabras que se dicen en ese momento, con la cara siempre libre.
     - El gate pasaría a medir cuánto texto queda visible (≥ 60 %) en vez de si la caja toca la cabeza.
     - Probarlo primero en una rama, fuera de una tanda real.
2. **Palabra por encuadre: GRANDE obligatorio (regla dura del 22-10) vs 4 referencias que la usan CHICA** (v01 43 px, v03 63, v10 45, v12 50).
   - **Recomiendo:** mantener GRANDE en las renovadas: ahí el sub es la lectura principal y el público tiene 30+.
   - CHICA sólo si el video tiene una capa gráfica densa (un recurso cada ≤ 2 s), que hoy no es nuestro caso.
3. **Sub apilado de 4 estilos (v14) vs un estilo de sub por video.**
   - **Recomiendo:** no adoptarlo como sub; sólo en la réplica de una referencia que lo tenga.
4. **Marca consistente (v05 lo predica, v08 lo hace) vs sub que VARÍA por video (20-10).**
   - **Recomiendo:** seguir variando entre videos de prueba. Cuando un ángulo gana y se escala, se congela su estilo: consistencia dentro de la serie ganadora.
5. **Eventual con caja (el hook de v01, caja lavanda) vs «el eventual JAMÁS lleva caja».**
   - **Recomiendo:** mantener el «jamás». 1 de 16 no alcanza.
6. **Máquina de escribir en 2 renglones (v04) vs «2 renglones → sólo REVELA / REVELA SECO».**
   - **Recomiendo:** sumarla SÓLO al pool del ARRANQUE 0-3 s; después vuelve la animación del modo, como hace v04.
7. **Ráfaga de capturas de 0,2 s (v08) vs el gate `micro_plano` (< 0,3 s, no declarable) y el b-roll de ≥ 1,5 s salvo en enumeraciones.**
   - **Recomiendo:** no por ahora. Si algún día, como recurso único «RÁFAGA» (prueba masiva) con una excepción declarada del gate.
8. **Luz como cierre de bloque (v16 dos veces, v13) vs NUNCA LUZ.**
   - **Recomiendo:** mantener. 14 de 16 no la usan.
9. **Sub lejos de la cara (banda fija en el torso: v01, v08, v12, v16) o sobre la frente (v02) vs PEGADO a cabeza+cuello.**
   - **Recomiendo:** mantener «pegado». «Arriba del pelo» (v04, a 57 px) ya entra en nuestra regla como el lado con aire. No adoptar ni el torso fijo ni la frente.
10. **Card que tapa el sub (v02) vs una sola lectura por tramo.**
    - **Recomiendo:** mantener. En v02 es un error.
11. **Persona baja con el tercio de arriba libre (v15, v10) vs `aroll_escala` (jamás achicar ni bajar el a-roll).**
    - **Recomiendo:** si queremos ese formato, el aire tiene que venir del PLANO: se pide en el prompt de imagen (la persona en el tercio inferior, aire arriba), nunca achicando en la edición. Así no choca.
12. **v06 sin ningún recurso (un jump cut cada 4,6 s) vs FOUNDER «algo distinto cada 3 s».**
    - **Recomiendo:** mantener los 3 s. v06 funciona porque es una selfie muy cerrada con sub en tarjeta; no es nuestro material.

---

## 9. Qué probaría primero para Mentra (cuando no haya una tanda en curso)

Ninguno toca una tanda real hasta entregarla. Cada uno sería un agente HERRAMIENTA: **estimado de 300-600 k tokens y 1-2 h por recurso, sin medición previa**.

1. **STICKER DE MARCA + CIFRA GIGANTE** (sin choque; se arma con lo que ya hay).
2. **CTA ACTUADO**: el tipeo de la card de comentario que ya usamos.
3. **FONDO DESENFOCADO** al entrar una placa.
4. **CHIPS CONTADOR / PLACA QUE SE LLENA**, para guiones de «3 causas» o «4 señales».
5. **DETRÁS** para una cifra en el hook (depende del choque 1).

---

## 10. Dónde quedó todo

- Informes por video y comparaciones de a pares: [EdicionClaude/analisis/refs-edicion-2026-10-23/](EdicionClaude/analisis/refs-edicion-2026-10-23/).
- Pedido a los agentes: [_BRIEF.md](EdicionClaude/analisis/refs-edicion-2026-10-23/_BRIEF.md).
- Scripts de medición (para repetir esto con otras referencias): [_scripts/](EdicionClaude/analisis/refs-edicion-2026-10-23/_scripts/), que son `prep_refs.py`, `build_timeline.py`, `tira.py` y `fuentes_refs.py`.
- Imprevistos asentados: 2 filas en [IMPREVISTOS.md](EdicionClaude/IMPREVISTOS.md) §1.
