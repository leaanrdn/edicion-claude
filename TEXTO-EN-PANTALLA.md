# TEXTO EN PANTALLA — los carteles de headline (ficha de edición)

Referencia incorporada el **2026-08-13** (collage que trajo Leandro: 7 carteles + lista de 5 fuentes).
Manda sobre el **cartel de headline** — el que abre la pieza. No toca los subtítulos (u7,
[[subs-u7-tamano-posicion-estandar]]) ni el grafismo que ES decorado (pizarra, póster, cartel de
fondo), que sigue yendo en la imagen.

> ⛔ **DOS MODIFICADORES BAJADOS POR ORDEN DE LEANDRO (2026-08-15):** el cartel **no lleva
> BAJADA entre paréntesis** (nada de segunda línea aclaratoria) **ni los signos « »** — el texto
> va pelado, aunque sea una cita u objeción. Y la regla de siempre, dicha de nuevo para los
> carteles: **no tapar la cara ni los objetos importantes del encuadre** — la posición se decide
> mirando el frame, no por default.
>
> ⭐ **DESDE EL 2026-08-14 ESTA FICHA TIENE HERRAMIENTA: `texto_pantalla.py`** (raíz de
> EdicionClaude). Renderiza el cartel en los tres rellenos (`blanca` default · `invertida` ·
> `tintada`), con `--bajada` al 55 %, wrap automático y overlay estático sobre video con guarda
> de safe zone. El cartel no se escribe a mano en el script de una pieza ni se promptea: se
> llama al tool. Nació del badge del tier list de R42-c4.
>
> ⚠ **Lo que se incorpora es la FORMA, no el texto.** Los ejemplos de la referencia son de nicho
> anglo (*Cardiomaxxing*, *Yapping*, *brain rot*) y en Mentra rige **sin inglés**. Y las medidas
> exactas **no se pueden leer de un collage a baja resolución**: los números de abajo son los
> nuestros, ya medidos y calibrados ([[title-card-size-140]]), no una medición de la referencia.

---

## 1) EL CARTEL SE DESCOMPONE COMO UN CREATIVO: **relleno × modificadores**

Los 7 ejemplos no son 7 formatos: son **3 rellenos** combinados con **4 modificadores**. Mismo
modelo que `TAXONOMIA-creativos.md` — se recombina, no se reinventa.

### a) RELLENO (uno por cartel)

| Relleno | Caja | Letra | Estado |
|---|---|---|---|
| **BLANCA** | blanco pleno | negra bold | ✅ **es lo que hacemos hoy** (default de `subs.py`) |
| **INVERTIDA** | casi negra | blanca bold | 🆕 nueva — ver el reparo de luminancia en §4 |
| **TINTADA** | color pálido (la referencia usa un lavanda/celeste) | negra bold | 🆕 nueva |

Los tres con **bordes redondeados** (hoy `r=28`) y el mismo padding.

### b) MODIFICADORES (se apilan sobre cualquier relleno)

| Modificador | Qué es | Ejemplo de la referencia | Estado |
|---|---|---|---|
| **COMILLAS** | el headline es una cita / voz interna | *«what if people make fun of me?»* | ✅ ya lo usamos |
| **BAJADA ENTRE PARÉNTESIS** | 2ª línea **más chica**, declara el nicho | *(niche edition)* | 🆕 — hoy el wrap es del mismo tamaño |
| **TAG DE ESQUINA** | píldora chica pegada al vértice superior derecho, pisando el borde | *[for brain rot]* | 🆕 |
| **PALABRA ACENTUADA** | una palabra en caja/peso distinto dentro de la frase | *Create **THIS** type of…* | 🆕 |

---

## 1.bis) ¿ESTA PIEZA LLEVA CARTEL? — el checklist (2026-08-15, del barrido de R42)

Se decidió pieza por pieza sobre las 10 de R42 (4 sí, 6 no); éstas son las reglas que salieron:

| ¿Lleva? | Cuándo |
|---|---|
| ✅ **SÍ, obligatorio** | la pieza es **ENUMERATIVA** (regla del 2026-08-01: «siempre títulos») |
| ✅ Sí | dualcast/testimonial con espacio limpio → **objeción** (sin comillas) · autoridad/mecanismo → **TEMA 101** · pieza BOF → **la oferta en cartel** |
| ⛔ No | el título ya está **quemado en la imagen** (pizarra, pizarrón, badge permanente) — no se duplica |
| ⛔ No | el **molde calcado es cero-overlays** (p.ej. el unboxing Forte Max del corpus 13-08) |
| ⛔ No | la pieza ya carga **otro texto en pantalla en el hook** (card de comentario) — dos carteles en 3 s compiten |
| ⛔ No | pieza **íntima/nocturna** donde el cartel rompe el registro |

**El flujo:** se MAQUETA sobre un frame real del hook (`texto_pantalla.py` + compose en PIL), se
**muestra a Leandro antes de aplicar**, y la posición se elige mirando ESE frame — el default
centrado-arriba pisó la pera en c2 y el pelo en c6. El cartel vive **sólo el hook (~0–3,5 s)**,
estático. **Retrofit sobre una pieza ya entregada:** se compone directo sobre el final (post-fx)
con `overlay enable='between(t,0,3.5)'` — no hace falta rearmar nada, pero la posición no puede
pisar los subs ya quemados.

## 2) LOS ARQUETIPOS DE HEADLINE (qué dice el cartel)

Esta es la capa que sí se puede robar tal cual, traducida. Marcados por si sirven a **Mentra DR**
o al **calendario editorial** orgánico.

| Arquetipo | Molde | ¿Mentra? |
|---|---|---|
| **LA OBJECIÓN EN COMILLAS** | «\<el miedo del espectador, en su voz\>» | ⭐ **el mejor de los seis** |
| **A vs B** | *Tu \<X\> con A **vs.** con B* | ⭐ sí |
| **N REGLAS (edición nicho)** | *N reglas de \<tema\>* + *(para los que \<nicho\>)* | ⭐ sí |
| **\<TEMA\> 101** | tema + «101» = te lo explico de cero | sí, en mecanismo/autoridad |
| **¿SIGUE SIENDO…?** | *¿\<X\> sigue siendo \<Y\>?* | sí, como polémica suave |
| **CREATE THIS TYPE OF X** | instrucción de creador a creador | ❌ no — solo calendario |

**Por qué los tres primeros son los que valen:**

- **LA OBJECIÓN EN COMILLAS** pone en el cartel lo que la persona está pensando, no lo que le
  queremos vender. Es el hook de objeción con envase, y ya tenemos las comillas implementadas.
  Encaja directo con el ángulo de la edad de R38 y con [[copy-hook-sin-vender-ancla-externa]].
- **A vs B** es la dinámica **COMPARATIVA** — catalogada en §7 de la taxonomía y **nunca usada** —
  con el cartel que la anuncia. También le da envase al ángulo *lo tapan vs. no lo tapamos*.
- **N REGLAS (edición nicho)** — el paréntesis **es la microsegmentación puesta en pantalla**.
  *(para los que trabajan de noche)* apunta a la familia **turno noche**, que mide **66 % de
  captura**. Y convive con la escalera de edad dicha en el hook ([[copy-hook-punchy-6palabras]]).
  ⚠ Ojo con la regla dura: si son «N reglas», **no pueden ser los siete activos**
  ([[cuerpo-no-enumera-los-activos]]).

---

## 3) LAS 5 FUENTES — cuáles se pueden usar de verdad

La referencia lista Montserrat · SF Pro · Inter · Calibri · Poppins. Verificado contra el banco:

| Fuente | Dónde está | Veredicto |
|---|---|---|
| **Poppins** | `fonts/Poppins/` (familia completa, Bold y Black) | ✅ **la de la casa** — es la de los subs u7 y **la única con `assk` calibrado** |
| **Montserrat** | `fonts/Montserrat/static/` (Bold · SemiBold · ExtraBold) | ✅ alternativa real; hay que calibrarle el `assk` |
| **Inter** | `fonts/Inter/` (18pt y 24pt ópticos, hasta Black) | ✅ alternativa real + **es el reemplazo de SF Pro** |
| **SF Pro** | ❌ no está, ni en el banco ni en Windows | ❌ **no se usa**: es de Apple y su licencia es para plataformas Apple. Inter se diseñó justamente como equivalente abierto |
| **Calibri** | `C:\Windows\Fonts\calibri.ttf` (+ `calibrib` bold) | ⚠ está, pero es fuente de oficina: humanista, blanda, lee a «documento de Word». **La más débil de las cinco para un cartel** |

**Recomendación:** quedarse en **Poppins** salvo que se busque contraste deliberado con los subs
(que también son Poppins) — y ahí, **Montserrat Bold**, que es más geométrica y ancha.

---

## 4) LO QUE `subs.py` YA HACE Y LO QUE HAY QUE AGREGAR

El motor ya tiene el cartel resuelto — `~/.claude/skills/edicion-aroll/subs.py`, se activa con
`job.json → "title": {...}`. **Soporta hoy:**

`text` · `clip` (0) · `fs` (135) · `padx`/`pady` (35) · `r` (28) · `margin` (14) · `usable` ·
`assk` (0.564) · `gap` (22) · `y` (240 de fallback) · **wrap multilínea** · **colocación
face-aware** (la caja se apoya arriba de la cabeza, medida sobre `av_nosubs.mp4`).

**Falta, para cubrir la referencia:**

| Clave nueva | Para qué | Dificultad |
|---|---|---|
| `fill` / `color` | relleno **INVERTIDO** y **TINTADO** | baja |
| `sub` + `sub_fs` | la **bajada entre paréntesis** (2ª línea más chica) | media — hoy el wrap es de tamaño único |
| `tag` | la **píldora de esquina** | media |
| `accent` | la **palabra acentuada** | alta — parte la línea en tramos con estilos distintos |

### ⚠ Cuatro reparos concretos antes de tocar nada

1. **`assk=0.564` está calibrado SOLO para Poppins.** Es el factor que hace que libass y PIL
   coincidan; con otra fuente la caja **deja de abrazar el texto** y el padding de 35 px deja de
   ser 35. Cambiar de fuente **obliga a recalibrar** — no es cosmético.
2. **El relleno INVERTIDO puede desaparecer.** La caja blanca funciona sobre cualquier fondo; la
   oscura se pierde sobre fondo oscuro, que es justo el escenario del ángulo de **madrugada /
   turno noche**. Necesita un chequeo de luminancia detrás de la caja que **hoy no existe**.
3. **«SIEMPRE una sola línea» vs. la referencia:** 4 de los 7 ejemplos van a 2 líneas. No es
   contradicción — [[title-card-size-140]] ya admite *«replicando winners puede ser MULTILÍNEA
   (2 renglones, con comillas)»* y el motor ya envuelve. Lo que **no** existe es la 2ª línea de
   **otro tamaño**, que es lo que pide la bajada entre paréntesis.
4. **Se mantiene todo lo demás:** ≤7 palabras (la bajada cuenta aparte) · **estático, sin
   animación** · **nunca sobre la cara** · dentro del safe zone (y 230-1460, texto bajo x≤980,
   margen 35) · y **verificar frames post-render siempre**
   ([[overlays-sin-animacion-sin-tapar-caras]]).

---

## 5) LOS 7 CARTELES DE LA REFERENCIA, DESCOMPUESTOS

Para tenerlos como banco. Traducción = molde en español, no calco del texto.

| # | Referencia | Relleno | Modificadores | Molde en español |
|---|---|---|---|---|
| 1 | *Is a manicure still a status symbol?* | INVERTIDA | — | *¿El audífono sigue siendo la respuesta?* |
| 2 | *Cardiomaxxing 101* | BLANCA | tag de esquina | *El pitido, 101* + tag |
| 3 | *10/10 male rules (niche edition)* | BLANCA | bajada entre paréntesis | *5 reglas del pitido (para los que trabajan de noche)* |
| 4 | *"what if people make fun of me?"* | TINTADA | comillas | *«¿y si a mi edad ya está?»* |
| 5 | *Create THIS type of Yapping video* | BLANCA | palabra acentuada | — (no transfiere a Mentra) |
| 6 | *Your brain on Coffee vs. Match* | BLANCA | 2 líneas | *Tu oído con ruido blanco vs. sin nada* |
| 7 | *10/10 signs of low intelligence (niche edition)* | sin caja, chico, arriba | bajada entre paréntesis | variante **discreta** del #3 |

El **#7** es el único sin caja: texto chico arriba del cuadro. Es una variante útil para cuando el
cartel grande taparía algo — pero **sin caja necesita sombra suave sobre fondo claro**, igual que
la ficha del rótulo de activo en A09.
