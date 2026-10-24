# MENTRA — los formatos ANIMADO y PIP, cómo se escriben

> **Para qué es este doc.** Enseñar a escribir **tres formatos parientes** —el animado de elenco,
> el 3D cinematográfico y el doctor en PIP— con sus guiones completos, sus prompts y las reglas
> que los sostienen. Autosuficiente: no hace falta el repo.
>
> **Son tres cosas distintas y se confunden todo el tiempo:**
>
> | formato | qué se ve | quién habla |
> |---|---|---|
> | **ANIMADO · ELENCO** | personajes 3D pixar en un lugar real | **ellos**, en lipsync |
> | **3D CINEMATIC** | render oscuro + dorado, sin personajes | voz en off |
> | **DOCTOR PIP** | un doctor animado chiquito en la esquina sobre fondos 3D | el doctor, en lipsync |

---

# PARTE 1 · ANIMADO · ELENCO

## 1.1 · Las reglas

### ⛔ Es 3D PIXAR **CON PERSONAJE**, no un esquema

Si el formato dice ANIMADO, la imagen lleva **el personaje declarado**: personificado,
**con ojos y boca expresivos**, estilo pixar. Un `3D digital representation` de un órgano es el
OTRO formato (mecanismo) y se cuela porque el tema es el mismo.

### ⛔ El personaje ES LA COSA REAL

La venita, el nervio, la hoja de ginkgo, la pipeta. **No una mascota al lado.** Así mostrarlo **es**
explicar el mecanismo y no queda nada que traducir después. Es **personificación, no analogía**.

### ⛔ Es un ELENCO QUE HABLA: un personaje y una imagen POR BLOQUE

Nada de voz en off: la madre y las derivadas van en **`perfect lipsync`**. Y nada de una imagen
para toda la pieza — con once bloques van **once imágenes**.

**La forma que funciona: un escenario continuo donde los personajes se SUMAN.** Cada derivada es
un cambio MÍNIMO —entra alguien, o cambia el estado de uno— y la escena nunca se rehace. Así el
motor mantiene el elenco parejo de punta a punta.

**Los que están en cuadro y no hablan van `no-talking`, uno por uno.**

### ⛔ Cada bloque va en la VOZ del que lo dice

Es el arrastre que nadie ve venir. Si el cerebro dice «el cerebro no recibe menos» suena a que
habla de otro: **es la huella de que el guión se escribió para una voz en off**. Al pasar una pieza
a animado, ése es el primer barrido.

⚠ Y **cada personaje lleva SU voz** (`[UGC, MALE, 50, …]` distinto por personaje): un elenco de
seis hablando todos con la misma voz de mujer de 46 deshace el elenco en el primer corte.

### ⛔ El FONDO es un LUGAR, no un vacío

Nada de «fondo neutro oscuro»: el elenco tiene **un espacio común donde vive**. La almohada de una
cama con luz de mañana y la oreja de alguien que duerme al lado. La mesada de la cocina de día con
la ventana.

⚠ **EL ESPACIO SE ELIGE POR DÓNDE SE VIVE EL PROBLEMA, NO POR DÓNDE MEJOR SE EXPLICA.** Costó tres
intentos y ése es el aprendizaje: el **interior del oído** era el que más explicaba y quedó
descartado; la **mesada** era la más reconocible y también; ganó **la almohada**, que es donde el
que mira efectivamente escucha el pitido. En frío el espacio tiene que hacer que se **reconozca**,
no que entienda: entender viene después.
**Corolario: si el lugar hay que explicarlo, es el lugar equivocado.**

⚠ Dar lugar cambia dos cosas más: el **encuadre** deja de ser cerrado (si el fondo argumenta, tiene
que verse), y el **elenco** se revisa contra el lugar — un personaje llamado «el oído interno»
parado ADENTRO del oído es recursivo; el residente correcto era **la cóclea**, que ya estaba en el
escenario y sólo tuvo que abrir los ojos.

### ⚠ Detalles que se rompen solos

- **El rosa va acotado a LA PIPETA.** Sin acotarlo el motor tiñe el frasco y le saca la etiqueta.
- **Escena de DÍA.** Ninguna pieza se ambienta de noche.
- **Sin insertos** cuando los personajes son los activos: ellos SON el b-roll.
- **Sólo transiciones de LUZ, nunca whip**: el corte no cambia de plano, cambia el dibujo — el
  barrido taparía justo lo que se agregó.

---

## 1.2 · EJEMPLO A · «Soy una de las venitas» (R46-c7) — MONO-PERSONAJE

**La venita del oído, en 3D** · personaje que habla a cámara, en `perfect lipsync`

> **PERSONIFICACIÓN, no analogía.** El personaje es **la cosa real** —la venita del oído—, así que
> explicar lo que le pasa a ella ES explicar el mecanismo.
> ⚠ **Siete imágenes, una por bloque**, sobre el mismo oído en corte.
> ⚠ **Mono-tema:** la pieza no enumera activos. Nombra el conjunto una vez, al final.

`[HOOK]` Un pitido en el oído empieza acá. Yo soy una de las venitas que alimentan esa zona.

`[QUÉ HAGO]` Mi trabajo es llevarle sangre a una parte del oído interno del tamaño de una arveja. Esa parte es la que convierte el sonido en señal.

`[QUÉ ME PASA]` Con los años me voy poniendo más angosta y le entrego bastante menos de lo que él pide. Yo sigo trabajando igual, pero le llego con muy poco.

`[QUÉ HACE ÉL]` Y él, cuando queda corto, hace lo único que sabe hacer: manda la señal igual, aunque le falte. Eso que suena es su aviso, y sos el único que puede oírlo.

`[QUÉ ME AYUDA]` A mí me ayuda que vuelva a pasar caudal por adentro, y a él que le llegue la materia prima para repararse. Las dos cosas van juntas, no una sola.

`[DE DÓNDE SALEN]` Eso es lo que trae el gotero: los siete nutrientes que me hacen falta, en gotas que se disuelven apenas tocan la lengua y llegan hasta acá.

`[CIERRE · OFERTA]` Si me das lo que me falta, dejo de avisar. El link está acá abajo, con sesenta días de garantía.

**Por qué funciona:** la venita habla en primera persona de **su propio trabajo**. No hay metáfora
que sostener — ella *es* el mecanismo. Y el remate («si me das lo que me falta, dejo de avisar»)
cierra el arco desde adentro del personaje, no desde un vendedor.

---

## 1.3 · EJEMPLO B · ELENCO QUE SE SUMA (R52-c10) — la forma completa

**Elenco 3D · la Pipeta, el Ginkgo y la Melisa · la mesada de la cocina de día**

> CONTEXTO VISUAL: la mesada con la ventana al lado y el frasco apoyado.
> ⛔ El elenco son **objetos reales** y el fondo un **lugar real**.
> ⛔ El **rosa** va acotado a LA PIPETA.
> ⛔ Los que están en cuadro y no hablan van **`no-talking`**, uno por uno.
> ⛔ **Sin insertos:** los activos **son** los personajes.

**Las 4 imágenes, cada una un cambio MÍNIMO sobre la anterior:**

| # | qué es | prompt |
|---|---|---|
| 1 | madre | `render 3d pixar. la mesada de una cocina de día, con la ventana al lado y el frasco de gotero Mentra apoyado. UNA PIPETA personificada, con ojos y boca, el líquido adentro de LA PIPETA es COLOR ROSA.` |
| 2 | derivada | `Sumá al lado UNA HOJA DE GINKGO personificada, con ojos y boca, parada sobre la mesada. Habla ella. pipeta no-talking. Se mantienen la pipeta, el frasco, la mesada y el encuadre.` |
| 3 | derivada | `Sumá … LA MELISA …` (mismo patrón: entra uno, los otros a `no-talking`) |
| 4 | derivada | el estado final del elenco |

**El patrón a copiar:** el escenario **nunca se rehace**. Cada prompt dice qué se **suma** y
recuerda qué **se mantiene**. Y en cada uno se declara **quién habla** y quiénes van `no-talking`.

---

# PARTE 2 · 3D CINEMATIC (oscuridad + dorado)

Es el otro 3D: **render sobre fondo oscuro con dorado**, con profundidad y partículas. **Sin
personajes** y con voz en off.

**Cuándo va:** el mismo mecanismo que explicaría un 3D digital limpio, pero cuando tiene que
**emocionar**, no sólo explicar.

⚠ **Está EXENTO de la prohibición de escenas nocturnas**: «penumbra y dorado» es un **render**, no
una escena de noche. La distinción es escena vs. render, no oscuro vs. claro.

Ejemplo en el repo: `R40-DOMINGO §7` — el número seco, 10 bloques.

---

# PARTE 3 · DOCTOR PIP / PIP AUTORIDAD

Un **presentador animado chiquito en la esquina** (croma quitado) hablando sobre **fondos que
cambian por escena**. Renovación de un winner de la cuenta.

## 3.1 · La forma del guión

El guión se escribe **por escena**, y cada bloque dice **qué se ve detrás** mientras el presentador
habla en la esquina:

`[HOOK]` (presentador esquina / b-roll noche) — Ese pitido que aparece justo cuando apagás la luz no está "en tu cabeza": es tu oído pidiendo sangre.

`[DOLOR]` (b-roll microcirculación) — Cuando la microcirculación coclear baja, el oído interno queda con poco oxígeno y sostiene ese ruido constante que te desvela.

`[SEMILLA]` (b-roll persona apagándose) — Y no se queda en el oído: el cansancio se acumula, la cabeza se nubla y las ganas de juntarte con otros se van apagando.

`[PRODUCTO]` (b-roll gotero) — …

`[PRUEBA]` (b-roll ondas) — No lo silencia a la fuerza: le quita las tres razones por las que suena.

`[OFERTA]` — …

**Lo que hay que copiar de esta forma:** cada bloque **declara su fondo entre paréntesis**. El
presentador es continuo; lo que cambia es lo de atrás. Escribir el guión sin decir qué se ve deja
la mitad del formato sin definir.

## 3.2 · La variante CRONOLOGÍA (día 1 → 30)

Animación médica limpia + VO sereno + carteles **«DÍA X»** dorados. El hook es un cartel:
*«¿QUÉ LE PASA A TU OÍDO SI TOMÁS MENTRA 30 DÍAS?»*, y después **Día 1 → 7 → 14 → 21 → 30**, un
bloque por hito, cerrando con un bloque de «por qué sí» y la oferta.

⛔ **El guión viejo de esta variante NO se copia tal cual** — ver §4.

## 3.3 · Lo técnico que hace o rompe el formato

- **`colorkey=<verde>:<sim>:0.00` — blend SIEMPRE 0.** Cualquier blend > 0 vuelve
  semitransparentes los píxeles con tinte verdoso: el personaje queda **fantasma** y se ve el
  fondo a través del cuerpo.
- **Similaridad baja: empezar en 0.14.** Con 0.22+ se comen zonas blancas/grises (agujeros negros
  en barbilla, manos, ropa). Rango útil 0.10-0.30.
- **Nunca probar el key sobre el spine concatenado con `-ss`**: da frames negros y parece que el
  key «borra todo». Extraer primero el frame como PNG y probar sobre ése.
- **Verificar en 6-9 frames repartidos por todos los clips** (cada toma tiene su luz), con un crop
  de la zona del PIP. Buscar: transparencias, agujeros, halo verde, cabeza cortada.
- **Posición de referencia** (origen 720×1280 → lienzo 1080×1920): `crop=540:1060:90:210`,
  `scale=560:-1`, `overlay=24:H-h-20+250` — esquina inferior izquierda, grande y bajo.
- **El personaje NO debe tapar los subtítulos** (el `mv` del sub se ajusta entre 400 y 760 según la
  altura del PIP).

---

# 4 · LO QUE NO SE COPIA DE LOS GUIONES VIEJOS

Los guiones de PIP y cronología son de julio y **tienen reglas ya derogadas**. Sirven por su
ESTRUCTURA; el texto hay que rehacerlo:

| en el guión viejo | por qué ya no |
|---|---|
| «Ponés **dos gotas** bajo la lengua» | la **cantidad de gotas no va en el guión** — vive en la etiqueta. La **vía** sí va |
| «con más **riego**» · «Ginkgo reabre el **riego**» | **«riego» no se dice**: va sangre o circulación |
| «L-Teanina», «Hesperidina», «Fosfatidilserina», «Zinc» | **fórmula vieja**. Hoy es Melisa · Ginkgo biloba · B6 · B12 · B9 · Selenio · D3 |
| «dormir **de un tirón**» | va **«dormir enseguida»** |
| «Ginkgo hace X, l-teanina hace Y, fosfatidilserina hace Z» | el cuerpo **no enumera los activos uno por uno**: se nombran como **conjunto** o se elige **uno** |
| «el pitido queda apenas en momentos puntuales» | promesa de resultado demasiado concreta; el resultado se **afirma** pero sin cuantificar |

---

# 5 · LOS ARCHIVOS ORIGINALES

En `EdicionClaude/guiones/`:

| pieza | archivo | bloques |
|---|---|---|
| ⭐ animado mono-personaje (la venita) | `R46-FRIO-INCONSCIENTE/mentra-r46-frio-10.md` §7 | 7 |
| ⭐ animado ELENCO (pipeta/ginkgo/melisa) | doc de producción `Downloads/R52.md` §10 | 7 |
| animado elenco (la almohada, 4 personajes) | doc de producción de R47 §4 | 7 |
| 3D CINEMATIC · el número seco | `R40-DOMINGO/mentra-r40-domingo-10.md` §7 | 10 |
| ⚠ PIP autoridad (croma en esquina) | `mentra-renovacion-9-guiones.md` §3 | 6 |
| ⚠ cronología día 1→30 | `mentra-reno-9-mix-formatos.md` §6 | 8 |
| animado 3D pixar (personaje «tinnitus») | `mentra-renovacion-9-guiones.md` §4 | 6 |

Y el pipeline técnico completo del PIP (croma, composite, verificación) está en la skill
`croma-pip` — `~/.claude/skills/croma-pip/SKILL.md`.
