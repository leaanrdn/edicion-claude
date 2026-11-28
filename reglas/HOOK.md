# HOOK

> **Leer cuando:** Escribir o evaluar un HOOK. ⛔ Casi todo lo de acá está DORMIDO desde el 2026-08-19 (el gate lo mide e imprime `(dormida)` pero no corta) — ver la primera regla.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.

- ⛔⛔ **LAS REGLAS DE HOOK ESTÁN DORMIDAS — hasta nuevo aviso** (Leandro, 2026-08-19: *«las
  reglas de hook dejalas dormidas hasta nuevo aviso»*). **Leer esto ANTES que cualquier regla de
  hook de más abajo: todas las que dicen ⛔ sobre el hook están apagadas.**
  **Qué duerme:** el problema nombrado en 35 fonemas · la primera oración en 39 · el deíctico
  vacío · el mínimo de contexto · el comentario en la 1ª oración · el cupo de grillos · el hook
  que presupone consciencia · y el **retención-bait y la frase de anuncio DENTRO del hook**
  (en el cuerpo siguen cortando igual).
  **Qué NO cambia:** todo lo del cuerpo, el CTA, el léxico de marca, la dosis, la variedad, el
  ritmo. Y **el hook sigue saliendo del banco viral** — dormir las reglas no es escribir de menos.
  ⚠ **No se borró nada.** `qa_tanda.py` las mide e imprime igual, con la etiqueta `(dormida)` y un
  cartel que dice que no cortan; se despiertan con **`--hooks-despiertas`** o poniendo
  `REGLAS_HOOK_DORMIDAS = False`. Se hizo así a propósito: un rojo que se sabe que se va a ignorar
  entrena a ignorar los rojos, y una regla borrada no vuelve.
  ⚠ **La que conviene despertar primero si algo se cae:** `presupone_consciencia`. No es una regla
  de forma del hook — decide **a quién le muestra Meta la pieza**, porque el creativo ES el
  targeting. Su costo no es editorial.
  **Y la regla de fondo, que sigue viva:** *«priorizar el hook» es MANTENERLO* — un hook que
  funciona no se poda para dar un número. Memorias `reglas-de-hook-dormidas` ·
  `priorizar-el-hook-es-mantenerlo`.
- **⛔ LA PRIMERA ORACIÓN DEL HOOK NO PASA DE 39 FONEMAS (~3 s)** (Leandro, 2026-08-17): es el
  **gemelo** de la regla de abajo y no la reemplaza — aquélla dice **QUÉ** tiene que estar en los
  primeros 3 s, ésta dice que **la oración entera** tiene que caber ahí. Sale de medir el banco
  viral: **los 20 hooks traducidos entran los 20** (12-39 fonemas, mediana 29) y de los 89 crudos
  entran 86. Los virales no son cortos por casualidad: una primera oración que dura más de 3 s
  **gastó la ventana de decisión antes de terminar de plantear**.
  ⚠ **Lo que la rompe es siempre lo mismo: la CLÁUSULA DE MATIZ del final** — *«…incluso lo que
  hablan bajito en la otra pieza»*, *«…sin que lo notes»*, *«…antes de las 7 AM»*. Se corta ahí y
  entra; lo que se saca casi nunca hace falta, y si hace falta va en la segunda oración.
  ⚠ Medido sobre lo entregado: **88 de 203 hooks (43 %) se pasan**, y **empeoró con las últimas
  tandas** (R43 7/10 · R44 7/10 · R45 8/10): la primera oración se fue estirando sola. Lo corta
  `qa_tanda.py` gate **4/7**. Memoria `primera-oracion-del-hook-39-fonemas`.
- **⛔ EL PROBLEMA SE COMUNICA EXPLÍCITAMENTE: DICHO, VISTO, O LAS DOS** (Leandro, 2026-08-19 —
  *«si no se dice explícitamente el problema/ángulo, es FUNDAMENTAL transmitirlo VISUALMENTE»*).
  Son **TRES canales** y el problema tiene que estar en al menos uno: **dicho** (la palabra del
  vocabulario cerrado en los primeros 3 s) · **la ESCENA del a-roll** (el escenario, la ropa y el
  prop que ya están en el opening frame) · **lo AGREGADO en edición** (cartel · card del
  comentario · insert de b-roll · el gráfico de la pizarra · el 3D).
  ⭐ **El del medio es el que se olvida, y es el más barato** (19-08, sobre el reel de 247k): la
  fonoaudióloga sentada frente al **audiómetro con los auriculares de audiometría en la mesa**,
  guardapolvo y lámina anatómica detrás, dice *oído · consulta · autoridad* sin audio y sin un solo
  cartel — y **no se va a los 3 s: está los 26**. Sale del prompt del avatar, no cuesta un paso de
  edición. ⚠ Y sus inserts entran como **recuadros chicos flotando sobre la imagen**, sin tapar la
  cara ni sacar al avatar de cuadro: otro patrón que el insert full-screen de 2,2 s.
  ⛔ **Lo que no cuenta en ninguno es el DEÍCTICO**: *«siete señales de que **ese ruido** no es del
  ambiente»* no le dice nada a quien todavía no sabe de qué se habla, y el frío inconsciente es
  justo ése. El deíctico necesita un referente ya puesto, y en el hook nunca lo está.
  Si la pieza lo resuelve por el cuadro, **se declara** con `CONTEXTO VISUAL: <qué se ve>` en su
  sección: el gate la deja pasar y la imprime en cada corrida. Lo corta `qa_tanda.py` gate 4/7;
  al darlo de alta marcó **1 de 203 hooks entregados** (R45-c4, que lo resuelve con la maqueta del
  oído en la mano). Es más fuerte que «hook sin contexto → cartel»: el criterio es **explícito o
  no existe**, y el cartel es una forma de resolverlo, no la única.
  Memoria `problema-explicito-dicho-o-visto`.
- **⛔ EL HOOK NO PRESUPONE MÁS CONSCIENCIA DE LA QUE DECLARA LA TANDA** (Leandro, 2026-08-19 —
  *«RECUERDA QUE DEBEN SER HOOKS Y GUIONES CONSCIENCIA FRÍO INCONSCIENTE»*). El frío inconsciente
  **no fue al médico, no probó nada y no sabe que eso tiene nombre**, así que el hook no puede
  abrir con ninguna de las tres: *«te dijeron que estabas bien»* · *«me revisaron el oído y no
  encontraron nada»* · *«ya probaste el Ginkgo»* · *«ya te resignaste»* · *«dejaste de preguntar»*.
  No es un detalle de copy: **Meta arma la audiencia leyendo el creativo**, así que la pieza sale a
  buscar justo al público que la tanda quería evitar.
  ⚠ **El ángulo de Gonza puede venir del nivel equivocado y hay que TRADUCIRLO** — el ángulo 4 sale
  del comentario de Haydeé, que fue al otorrino; la versión fría es el mismo tiempo **sin la
  consulta** (nunca supo que eso tenía nombre). Su etiqueta «FRÍO» **no distingue** inconsciente de
  consciente del problema.
  Lo corta `qa_tanda.py` gate 4/7 (`presupone_consciencia`) y **sólo si la tanda declara su
  nivel**; la negación desactiva la marca («casi ninguna lo consulta nunca» es el inconsciente, no
  una consulta). Se rompió **tres veces en R45** —c2, c9 y el c10— y las dos primeras se
  descubrieron con la pieza ya entregada. Memoria `hook-no-presupone-mas-consciencia`.
- **⛔ EL PROBLEMA SE NOMBRA EN LOS PRIMEROS 3 SEGUNDOS = 35 FONEMAS** (Leandro, 2026-08-17):
  *«obligatorio nombrar en el hook (primeros 3 segundos = 35 fonemas) "tinnitus", "zumbido",
  "tinnitus crónico", "pitido", "grillo", etc.»*. Es la conclusión de la llamada del 16-08 puesta
  en duro, y **la ventana no es gramatical sino de TIEMPO**: no «la primera oración» sino lo que
  el dedo tarda en decidir (~3 s × 14,6 fonemas/s).
  ⛔ **EL VOCABULARIO ES CERRADO** (misma conversación): **tinnitus · tinnitus crónico · zumbido ·
  pitido · silbido · ruido** sin restricción, y **grillos con CUPO DE 3 PIEZAS** por tanda —
  *«no me gusta "mar". grillos únicamente en 3, ponlo»*. **Quedaron FUERA el mar, la caracola, la
  chicharra, la cigarra y la campanita**: la lista de palabras que abren un ad no es la lista de
  sinónimos correctos, es la lista corta de las que la gente reconoce sin pensar. Grillos va
  aparte porque **es un ángulo, no la palabra por default**: si lo abren cinco piezas, Meta las
  lee como una sola. El genérico «ruido/sonido» pasa igual (orden del 17-08) pero **sale en
  amarillo si no tiene el oído cerca** — un ruido también puede ser el del vecino.
  ⚠ **Relaja, SOLO en el hook, la regla de decir «el pitido» y nunca «tinnitus»** (los dos
  ganadores lo dicen en la palabra 2 y es la palabra que el que lo tiene busca); en el **DOLOR y
  en el cuerpo la regla vieja sigue intacta**. Lo corta `qa_tanda.py` gate **4/7**, que además
  aprendió la familia de sonidos —sin eso marcaba en rojo falso los hooks de grillos y el del
  mar, que son el ángulo ⭐. **Medido sobre lo entregado: 124 de 203 hooks (61 %) no la
  cumplían**, y el histórico dice por qué — R38 y R39 fallaban 2 y 1 de 10 con la regla del
  síntoma en la primera oración vigente; al relajarla el 13-08, R43 y R44 volvieron a 6 de 10.
  Memoria `problema-nombrado-en-3-segundos`.
- **⛔ EL GUIÓN DE COMENTARIO NOMBRA EL COMENTARIO EN LA PRIMERA ORACIÓN** (Leandro, 2026-08-17):
  *«los guiones con COMENTARIO, se debe nombrar el comentario (o hacer referencia al comentario,
  por ej "me habló este cliente con tinnitus") desde la primera oración»*. Vale nombrarlo
  (*«este comentario dice…»*) o **referirlo** (*«me escribió una clienta…»*, *«me escriben todas
  las semanas…»*). Es **el gemelo de la regla de los 3 s**: una dice QUÉ problema, ésta dice
  **DE QUIÉN es la pregunta**. El formato existe porque la pieza **no arranca vendiendo: arranca
  contestándole a alguien** —es el hook más robado del rubro, 4 de 11 en el corpus de competencia
  y el winner 22/7 de la cuenta—, y eso sólo pasa si el que mira sabe desde la primera oración
  que hay un tercero preguntando. Si la referencia llega en el bloque 2, los primeros segundos
  son un talking-head más y el formato se pierde donde se decide. Lo corta `qa_tanda.py` gate
  **4/7**, que detecta las piezas de comentario por **el encabezado, la línea del avatar y las
  notas** —nunca por los bloques: el cuerpo de cualquier pieza puede decir «nos escriben» sin que
  el formato sea ése—. Al darlo de alta marcó **las 2 piezas de comentario de R45** (c7, con el
  comentario real de Luisa declarado, y c9): las dos lo decían recién en el bloque 2.
  Memoria `comentario-en-la-primera-oracion`.
- **EL HOOK SOLO NECESITA EL MÍNIMO DE CONTEXTO** (2026-08-13, **relaja la regla del 08-08**):
  *«si hay condiciones que te había dado previamente para hooks, y van en contra de muchos de
  estos hooks, quiero que remuevas/modifiques las condiciones porque estos hooks sí son virales
  (eso sí, hay que dar un mínimo de contexto en el primer bloque)»*. **Lo único que corta es que
  el primer bloque deje claro DE QUÉ HABLA** — en cualquier oración, no necesariamente la
  primera. Pasaron a **guía que no corta**: las **≤7 palabras** (un hook viral de 10-12 sirve
  igual), las **tres patas** SÍNTOMA+SITUACIÓN+SALIDA, y **el síntoma en la primera oración**
  (hay familias virales que **demoran el tema a propósito** y ese retardo ES el gancho). El
  motivo está medido: con las patas en duro caían 37 de los 39 hooks de R34-R37, y **las 19
  piezas de R41+R42 tienen al menos una pata floja** — una regla que ninguna pieza cumple no es
  una regla. Siguen firmes: **sin bait** (*«no sigas scrolleando»* — el propio corpus viral lo
  desmiente con su comentario más votado), **sin autoridad fabricada** y **sin sonar vendido**.
  Banco de construcciones: `guiones/banco-hooks-virales.md`. `qa_tanda.py` gate **4/7 CONTEXTO**.
  Memoria `copy-hook-punchy-6palabras`.

## Variar un hook del banco viral: 6 familias de arranque (28-11)

**28-11 (Leandro, aceptó la recomendación).** El hook SIGUE saliendo del banco viral (las reglas de hook siguen dormidas); estas 6 familias sirven SÓLO para VARIAR un hook ya elegido del banco (mismo cuerpo, otro arranque), nunca para reemplazar el banco: 1) promesa directa («Ejercicios para…») · 2) condición de identificación («Si escuchás un pitido…») · 3) duración del problema («Hace más de un año que…», apunta al que ya probó) · 4) creencia rota («Te dijeron que es para siempre… no es cierto») · 5) prevención («Si querés que no empeore…») · 6) caso/testimonio («Mi paciente de 70…» + testimonio). Por qué: da variedad de hooks en una tanda sin tocar el cuerpo ni salir del banco. Fuente: reel plantandofloress (Df7sDBEggGr), colección IG «ask claude»; detalle en el segundo cerebro, nota «Anuncios - Hooks formatos y acabado». (Leandro 28-11: «2- reco aceptada»)
