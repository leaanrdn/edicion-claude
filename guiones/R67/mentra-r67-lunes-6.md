# MENTRA LABS — R67 · guión de TRABAJO (RENOVADA 4 · lunes · UGC con IA)

> Texto **VERBATIM** de `Downloads/R67/_referencias/MENTRA_RENOVADA_REFERENCIAS_2__final_.docx.md`
> (Drive «RENOVADA 4», Lalanne + Joaco). Lo único que se decidió acá es **dónde se corta**: bloques
> de **8 s** (105-112 fonemas, techo 112; Leandro 26-09: *«como hacíamos antes. 8 segundos»*), en fin
> de oración, con `scripts/guion/partir_10s.py --clip 8`. Cierre actual (sin «Corte.»). Relleno
> donde hace falta: el motor estira la voz hasta llenar el clip (medido 26-09: 91 fonemas en 8 s =
> 11,9 fon/s, lento), así que todo audioline de menos de 105 fonemas va a ~110 con relleno
> (`scripts/guion/rellenos.py`); va en el spec y se corta en edición.
>
> ⚠ **El texto del cliente rompe reglas de la casa** (dosis, «riego», noche contada) y se entrega
> igual, con el mismo criterio que R65 (Leandro, 22-09).
> La **placa-slideshow sin voz** (video AQO…) va aparte: `mentra-r67-lunes-placas.md`.

# PARTE 1 — LOS GUIONES

EXCEPCIÓN DECLARADA: bases · dinámica · gemelos · largo — réplica de referencias pedida por el cliente: el texto es verbatim y el formato lo dan sus videos (Leandro, 26-09).
TEXTO DEL CLIENTE: guión escrito por el cliente (Lalanne + Joaco), verbatim; repite oferta, dosis y prueba social entre piezas y renovadas a propósito (Leandro, 26-09).

## Matriz del día

| # | formato (de la referencia, adaptado) | base | dinámica | ángulo | referencia |
|---|---|---|---|---|---|
| 1 | UGC SELFIE humor · mujer 45-55 en el living de día; la caja gigante de Mentra se abre y desparrama frascos; insert 3D de la cabeza | talking-head | demostrativa | un gotero chiquito | j1 |
| 2 | VSL · médica 45-55 pelo oscuro largo, bata blanca sobre top verde, oficina con libros y ventana, un solo plano fijo | talking-head | mono-tema | los sordos también lo tienen | j2 |
| 3 | AUTORIDAD mayor · hombre 70+ de tez morena y pelo canoso, camisa blanca, en una herboristería rústica **de DÍA** (luz de ventana, sin velas; Leandro 26-09) | talking-head | cronológica | ninguna pastilla lo calma | j3 |
| 4 | AUTORIDAD ANIMADA EN PIP · doctora 3D Pixar abajo-izquierda sobre acting del paciente 40-50 (trabajo, pastillas, manejando, cena, avión) + placas DÍA 0 / SEMANA 1 / DÍA 20 | animado | cronológica | la evolución de mi paciente | j4 |
| 5 | ESPECIALISTA a cámara, hombre ~60 con camisa celeste frente a pared blanca, como en la referencia (medido 27-09; con el frasco desde que nombra Mentra) + 3D de circulación | talking-head | mono-tema | nada lo calma más rápido | j5 |
| 6 | VO del ESPOSO (fuera de cuadro) sobre acting de la esposa 45-55 en casa de día + 3D oído/mandíbula | faceless | confesional | la mandíbula le desató el zumbido | j6 |

> Formatos confirmados con `analisis/composicion/R67-referencias.md`. **Manda el guión en quién habla y
> desde dónde; la referencia, en encuadre, ritmo y b-roll** (memoria `el-formato-lo-manda-el-guion`).
> **Las 7 referencias son de la competencia (parche Tinicalm):** caja, parche y gesto de pegarlo pasan al
> **frasco de gotero Mentra**. Fuera de la referencia: la CALLE de j5/j6 (pasa a interior), las VELAS de
> j3 (pasa a luz de día) y el inserto anatómico rojo crudo de j3.

## 1 · de j1 — UGC humor / unboxing (VO sobre b-roll · la mujer NO habla)

REFERENCIA: j1
**Base × dinámica:** FACELESS × B-ROLL SELFIE — VO corrida (una lectura) sobre 12 clips mudos; en j1 la mujer NO habla (Leandro 27-09: «no es a-roll, es b-roll»); los bloques marcan dónde se corta el b-roll.
LÉXICO DECLARADO: la dosis («15 gotas»), «más de 5.000 personas» y «riego» van por pedido del cliente.

TEXTO HOOK (cliente, verbatim): Un gotero chiquito para el zumbido en el oído.

`[HOOK 1/2]` Me llegó una caja gigante de Mentra y ¡pum!, se me desparramó toda la mesa.
`[HOOK 2/2]` Pero esperá, porque este frasquito chiquito es lo que ayuda con el zumbido en el oído.
`[DOLOR]` Porque el que tiene ese pitido que no para sabe lo que jode: de día, de noche, esa molestia en el oído que no te suelta.
`[SEMILLA DE CONSECUENCIA]` Y taparlo con ruido no sirve: si no vas a la causa, siempre vuelve.
`[PRODUCTO]` Mentra es un gotero sublingual con 7 activos —ginkgo, melisa y vitaminas— que ayudan con el zumbido y la molestia en el oído, sin nada invasivo.
`[PRODUCTO + PRUEBA SOCIAL]` Unas gotas debajo de la lengua y ya está. Más de 5.000 personas ya lo usan para bajarlo.
`[OFERTA]` 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.

## 2 · de j2 — VSL educativo "los sordos también lo tienen" (nervio auditivo)

REFERENCIA: j2
LISTA DECLARADA: el cliente aprobó el texto con los 7 activos enumerados uno por uno.
LÉXICO DECLARADO: la dosis («15 gotas»), «más de 5.000 personas» y «riego» van por pedido del cliente.
YA GENERADO: los 10 clips de c2 están filmados (27-09, ~10:41-11:07) y dicen el guión de abajo completo, cada uno + su RELLENO del spec (se corta en edición con `fin_por_guion`); PRODUCTO 2/2 tiene 2 tomas idénticas en texto y cadencia (~14,46 fon/s), se usa `…_20260927110238` y queda `…_20260927110435` sin usar. Drift menor de Whisper (Gingo/Jingo por «ginkgo», formato de «5.000») no es edición manual, es ASR.

`[HOOK]` El zumbido en el oído no es un problema de audición. La prueba: hay personas sordas que también lo tienen.
`[DOLOR 1/2]` ¿De dónde sale, entonces? De un nervio que va del oído al cerebro.
`[DOLOR 2/2]` Cuando ese nervio se irrita, manda señales de estática que el cerebro escucha como un pitido o zumbido constante.
`[SEMILLA DE CONSECUENCIA 1/2]` ¿Y por qué se irrita? Muchas veces por falta de nutrientes que cuidan ese nervio, como las vitaminas B.
`[SEMILLA DE CONSECUENCIA 2/2]` Y las pastillas comunes no llegan: se disuelven en el estómago y pierden potencia antes de llegar al oído.
`[PRODUCTO 1/2]` Por eso Mentra es un gotero sublingual: las gotas entran directo a la sangre, sin pasar por el estómago, con 7 activos
`[PRODUCTO 2/2]` —ginkgo, melisa, B6, B9, B12, D3 y selenio— que ayudan a mejorar el riego al oído y a cuidar ese nervio para que el zumbido afloje.
`[PRUEBA SOCIAL]` Más de 5.000 personas ya lo usan; muchos cuentan que con el tiempo el zumbido les pesa cada vez menos.
`[OFERTA]` 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.

## 3 · de j3 — Especialista · timeline de circulación (avatar médico)

REFERENCIA: j3
LÉXICO DECLARADO: la dosis («15 gotas»), «más de 5.000 personas» y «riego» van por pedido del cliente.

TEXTO HOOK (cliente, verbatim): Por qué el zumbido en el oído no lo calma ninguna pastilla.

`[HOOK]` Estudié la circulación del cuerpo durante décadas, y hay algo para el zumbido en el oído que ninguna pastilla, ningún masaje ni ningún aparato alcanzan.
`[DOLOR 1/2]` Porque ese pitido casi siempre viene de una zona del oído que quedó con poca circulación:
`[DOLOR 2/2]` años de inflamación, tensión atrapada, un nervio irritado que el ruido blanco y las terapias de sonido no tocan.
`[SEMILLA DE CONSECUENCIA]` Y mientras esa zona siga sin buen riego, el nervio sigue disparado y el zumbido no afloja.
`[PRODUCTO 1/3]` Mentra combina activos que ayudan a reactivar esa circulación, en un gotero sublingual que entra directo a la sangre.
`[PRODUCTO 2/3]` Para el día 10, muchos notan que esa presión en el oído empieza a bajar.
`[PRODUCTO 3/3]` Y a las tres semanas, las noches vuelven a ser noches, no una pelea contra el pitido hasta quedarte dormido.
`[PRUEBA SOCIAL]` Se acaban las tardes agotado y esa niebla mental. Más de 5.000 personas ya lo usan.
`[OFERTA]` 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.

## 4 · de j4 — Médico + caso de paciente (día 0 / semana / día 20)

REFERENCIA: j4
LÉXICO DECLARADO: la dosis («15 gotas»), «más de 5.000 personas» y «riego» van por pedido del cliente.

TEXTO HOOK (cliente, verbatim): 6 años con un zumbido en el oído: la evolución de mi paciente.

`[HOOK]` Este es el caso de uno de mis pacientes. Llevaba 6 años con un zumbido en el oído constante que no lo dejaba descansar ni de día ni de noche.
`[DOLOR 1/2]` Había probado absolutamente de todo, sin resultados.
`[DOLOR 2/2]` Día cero: llegó a mi consulta frustrado y escéptico, manejando todo el día con ese ruido retumbándole en la cabeza.
`[SEMILLA DE CONSECUENCIA]` Ya pensaba que no había nada que hacer con su caso, como tantos que se resignan.
`[PRODUCTO 1/2]` Empezó con Mentra, un gotero sublingual que va directo a la sangre para trabajar el riego del oído.
`[PRODUCTO 2/2]` A la semana, la estática se había calmado lo suficiente como para volver a manejar tranquilo.
`[PRODUCTO + PRUEBA SOCIAL]` Día 20: el zumbido le bajó a un nivel casi imperceptible. Recuperó el descanso que llevaba años buscando. Por eso hoy lo recomiendo.
`[PRUEBA SOCIAL + OFERTA]` Más de 5.000 personas ya lo usan. 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.

## 5 · de j5 — Especialista "nada lo calma más rápido" (circulación + urgencia)

REFERENCIA: j5
LÉXICO DECLARADO: la dosis («15 gotas»), «más de 5.000 personas» y «riego» van por pedido del cliente.

`[HOOK]` Nada calma el zumbido en el oído más rápido que un buen trabajo sobre la circulación, y te explico por qué.
`[DOLOR 1/2]` Porque ese pitido nace en una zona del oído que quedó cerrada, con poca oxigenación, un nervio sobreexcitado que lleva años disparado.
`[DOLOR 2/2]` Y ni las cápsulas ni las terapias de sonido llegan ahí.
`[SEMILLA DE CONSECUENCIA]` La mayoría de los suplementos para el oído vienen en cápsulas que pasan horas en el estómago y pierden la mitad de su potencia por el camino.
`[SEMILLA DE CONSECUENCIA + PRODUCTO]` Así no se mueve. Mentra se salta todo eso: es sublingual, entra por la mucosa directo a la sangre.
`[PRODUCTO 1/2]` Con 7 activos —ginkgo, que ayuda a reabrir la circulación de la zona; melisa, que ayuda a relajar el nervio sobreexcitado;
`[PRODUCTO 2/2]` y vitaminas— en las proporciones justas. Unas gotas a la mañana y a la noche.
`[PRUEBA SOCIAL]` Lo que veo en la gente que entiende que la clave es la circulación real del oído es que en unas semanas el zumbido les pesa cada vez menos.
`[PRUEBA SOCIAL + OFERTA]` Más de 5.000 personas ya lo usan. 15 gotas a la mañana y 15 a la noche.
`[OFERTA]` Hoy 2x1 con envío gratis y 60 días de garantía. La oferta se agota rápido: link abajo.

## 6 · de j6 — Testimonio del esposo · bruxismo / mandíbula

REFERENCIA: j6
**Base × dinámica:** FACELESS × CONFESIONAL — VO corrida del ESPOSO (una lectura, no se ve) sobre acting de la esposa + 3D; los bloques marcan dónde se corta el b-roll.
LÉXICO DECLARADO: la dosis («15 gotas»), «más de 5.000 personas» y «riego» van por pedido del cliente.

TEXTO HOOK (cliente, verbatim): El bruxismo le desató un zumbido en el oído a mi esposa.

`[HOOK]` El estrés le pegó a mi esposa en el lugar menos pensado: la mandíbula. Apretaba los dientes sin darse cuenta, y eso le terminó desatando un zumbido en el oído.
`[DOLOR]` Ese pitido constante la estaba volviendo loca. No podía concentrarse, se aislaba de las charlas, se le cayó la energía. Verla así, de un día para el otro, fue desesperante.
`[SEMILLA DE CONSECUENCIA]` Y cuanta más tensión acumulaba, peor: la mandíbula apretada mantenía esa zona del oído tensa y el ruido no aflojaba.
`[PRODUCTO]` Todo cambió cuando empezó con Mentra, un gotero sublingual con 7 activos que ayudan a relajar esa tensión y a mejorar el riego al oído. Unas gotas a la mañana y a la noche, directo a la sangre.
`[PRUEBA SOCIAL]` Con las semanas, ese pitido le fue bajando bastante, y recuperó la concentración, el buen humor y la tranquilidad. Volvió a ser la de antes.
`[PRUEBA SOCIAL + OFERTA]` Y como ella, más de 5.000 personas. 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Tocá el link abajo.
