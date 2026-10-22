# BROLL

> **Leer cuando:** Elegir, colocar o describir B-ROLL: los estilos válidos, los gatillos, quién gana el lugar, la duración, las guardas al colocar por keyword.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.

- ⛔⛔ **Al TERMINAR una renovada COMPLETA, sus B-ROLL GENERADOS entran al BANCO de Mentra, con todo el proceso**
  (Leandro 04-10: «Los clips b-rolls que se van generando de las renovadas, al finalizarla completa, deben ser
  añadidas al banco de Mentra, con todo el proceso que incluye»). UN comando:
  `python scripts/banco/armar_publicar_banco.py <TANDA> --publicar` →
  1. arma `Downloads/<TANDA>/_publicar_banco.json` solo: todo .mp4 original que usan los armados de cada pieza
     (storyboard · job · split · compose · slideshow), MENOS lo que ya es del banco, el a-roll que habla (tiene
     transcripción), las placas/endcards (oferta escrita) y los derivados (`_pre/`, `_compose/`, `segs/`); carpeta
     por el nombre (render 3D → subcarpeta `3d`), nombre `<tanda>-<pieza>_<slug>.mp4`;
  2. `publicar.py`: COPIA al banco (no pisa) + ASIENTA en el ledger cada pieza con TODOS sus clips (también los del
     banco que usó) + INDEXA lo nuevo con **GEMMA sobre 4 cuadros chicos por clip** (Leandro 04-10: «usa gemma,
     obviamente no en cada cuadro. haz seguimiento de tokens, porque no es algo que quisiera que se gastase
     deliberadamente»): `indexar_gemini.py --gemma --tope-tokens N` (medido 04-10: ~2.400 tokens por clip; la
     corrida imprime los tokens de cada clip y el total, CORTA al pasar el tope —3.000 × clips nuevos— y todo queda
     en `~/.gemini_uso`, tarea «banco de b-roll», `uso_gemini.py`). Gemini con el video entero NO se usa para el
     banco: su cuota diaria (~13-18 pedidos por clave) es para el análisis de referencias. ⚠ Sin argumentos el
     indexador toma TODO lo pendiente del banco: pasarle siempre los clips nuevos;
  3. índice LOCAL de lo nuevo (`indexar_local.py --clips … --consolidar`) + `resumen_banco.py`.
  «Completa» = todas las piezas entregadas con cierre limpio (la cola en ✅). Lo de `otros/varios` se re-ubica con
  el índice. R64 se hizo a mano; R65-R67 nunca se publicaron (pendiente). R68: primera con el comando.
- ⛔⛔ **Ningún clip de B-ROLL dura más de 4 s (salvo el endcard); si el tramo pide más, se AGREGA otro clip del banco
  de Mentra** (Leandro 04-10: «si es un clip durante más de 4 segs, no. sino añadir otro clip del banco de Mentra»).
  **El A-ROLL (el que habla en cuadro) NO cuenta** («en a-rolls no cuenta»): un médico u otorrino que habla solo
  20-30 s como en su referencia está bien. En VO sobre b-roll sigue el tope del motor (`max_plano` 3 s de
  `build_av`); el de 4 s rige para inserts, splits y b-roll sobre a-roll, y para placas/slideshow sin voz. Nunca se
  estira ni se congela un clip para llenar: se suma otro (`banco_libre.py --tanda`, por contenido de la frase).

- ⛔ **IMAGEN INSERTADA DE LA REFERENCIA → la MISMA imagen, EXTRAÍDA del video** (Leandro, 2026-09-27,
  R66-c6: *«si se usa una imagen de insert, utilizar la misma imagen extrayéndola… misma imagen insert
  que en el video de referencia»*). No se regenera ni se busca una parecida en el banco: se recorta
  del cuadro de la referencia (sólo la foto/ilustración, sin subtítulos ni carteles quemados) y entra
  en nuestra pieza **sobre la frase equivalente del guión**. Se ubica sin mirar frames:
  `python scripts/verificar/inserts_referencia.py <ref.mp4>` (con `--broll` lista también los b-roll EN
  MOVIMIENTO y marca persona/competidor: lo que es VIDEO con persona se GENERA, 27-09; de a uno, tope 20/día)
  (Gemini, 1 llamada; ⚠ los tiempos pueden
  volver en mm:ss — «102,8» en un video de 1:53 es 1:02,8) + Whisper sobre ±5 s para la frase. Lo del
  COMPETIDOR (su envase, su parche, su testimonio con el producto, su placa final) NO se extrae: se
  cambia por nuestro PRODUCT. La colocación sigue las reglas de insert de la casa (arriba de la cabeza,
  centrado, sin cruzar subs ni cabeza/cuello; si no hay lugar, pantalla completa breve). Por réplica
  pedida puede ir en el HOOK (excepción declarada).

- **⛔ LOS CUATRO ESTILOS DE B-ROLL QUE FUNCIONAN CON A-ROLL** (Leandro, 2026-08-17 —
  **reemplaza la lista de tres del 10-08; la lista es CERRADA**):
  *«estilos de b-rolls que sí funcionan con a-rolls: 3d digital representation, 3d cinematic
  golden, product (real), misma persona usando gotero»*.

  | # | estilo | qué es | cuándo |
  |---|---|---|---|
  | 1 | **3D DIGITAL REPRESENTATION** | render 3D limpio, legible, tipo esquema | el mecanismo. **Se impone**: todo MECANISMO y toda pieza de AUTORIDAD |
  | 2 | **3D CINEMATIC GOLDEN** | el 3D de la casa: **penumbra + dorado**, profundidad, partículas | el mismo mecanismo cuando tiene que emocionar, no sólo explicar |
  | 3 | **PRODUCT (REAL)** | el frasco filmado de verdad | **close-up llenando el cuadro**; cierra toda pieza |
  | 4 | **SELFIE / MIRROR SELFIE** | el avatar **DE ESA PIEZA** filmándose ella: **handheld, mirando a cámara** | la toma del producto · **antes y después** · el testimonial que muestra cómo está hoy |
| 5 | **ACTING** | el avatar **DE ESA PIEZA** filmada **por otro**: cámara estable, **sin mirar a cámara** | el testimonial en el bloque que tiene **emoción y no dato** |

  ⛔ **SALEN de la lista: el SELFIE ORGÁNICO, el ACTING documental y toda ESCENA REAL de
  ambiente** — la mesada, el depósito, la calle por la ventana, el ventilador en el placard. Es
  lo que más se escribe por reflejo (el guión nombra un lugar y uno lo filma) y es justo lo que
  no funciona pegado a un a-roll.
  ⚠ **Los dos primeros son 3D: no hay ningún estilo de escena real filmada con lenguaje de cine.**
  Eso **confirma** el «no cinematográfico, crudo» del 13-08 en vez de derogarlo — lo
  cinematográfico que entra es **el 3D dorado**, no una escena de la vida real con luz de cine.
  **Cómo se combinan:** **PRODUCT** es transversal y cierra toda pieza; **1 vs. 2** se elige por
  lo que el bloque tiene que hacer (explicar vs. emocionar); **4** es el único que muestra gente.
  Sigue valiendo el «un estilo por pieza» para la acción: una pieza no mezcla 1 con 2.
  ⛔ **LOS DOS ESTILOS CON GENTE SON OPUESTOS Y NO SE MEZCLAN EN UNA PIEZA** (Leandro, 2026-08-24).
  Lo que los separa es **quién sostiene la cámara**: el **4 · SELFIE** va en la mano de ella
  —handheld, temblor mínimo, **mirando a cámara**—, es ella filmándose para ella, y **muestra**
  (el producto, cómo lo toma, cómo está hoy); el **5 · ACTING** va con la cámara **estable** y ella
  **nunca mira al lente**, la filma otro, y **vive** la escena que el bloque siente. Dos registros
  de cámara seguidos se leen como dos videos pegados. **En los dos, la persona NO HABLA** (el
  b-roll es mudo: boca en movimiento = a-roll sin sonido), y **los dos son el avatar de esa pieza**,
  nunca un actor genérico ni un par de manos sueltas.
  ⛔ **LOS DOS VAN EN OTRA HABITACIÓN Y CON OTRA ROPA** — *«no solo la habitación, sino también la
  ropa distinta (momento distinto)»*, y **el ACTING también** (Leandro, 2026-08-24). Las dos cosas
  juntas: con el cuarto solo no alcanza, porque la misma ropa lo devuelve al mismo rato. En el
  **antes y después** el cambio de momento ES el formato, y en el **acting** casi siempre se
  muestra el ANTES —el a-roll es el después—, así que compartir ropa y lugar con el plano que habla
  borra la distancia temporal que el bloque necesita.
  Con lugar, luz, encuadre y ropa iguales al a-roll, el insert
  se lee como **un plano más de la misma escena** y el que mira compara los dos cuadros: la cara no
  sale igual entre dos generaciones y el salto queda a la vista. Cambiadas las dos cosas dice
  **otro día**, que es lo que la pieza cuenta. Habla en la cocina con una remera → se lo toma en el
  baño con otra. ⚠ Y el **SELFIE es el único estilo donde la cara se ve de frente y no se puede
  esquivar** —mira a cámara por definición—: ese clip se compara contra el a-roll antes de darlo
  por bueno. En el acting la cara se esquiva con el encuadre.
  ⛔ **El ACTING transmite la EMOCIÓN del bloque, no ilustra sus palabras.** Si el bloque dice *«dejé
  de ir a las cenas»*, el clip no es una cena: es ella **quedándose**. **Test: tapar el audio** — si
  el clip mudo no transmite nada, es ambiente y se rehace. Registro **sobrio: el tono es del VIDEO,
  no de la persona**. Acá la continuidad de cara **sí** se esquiva con el encuadre (no mira a
  cámara). ⚠ Se confunde con la **escena real de ambiente**, que sigue prohibida: la diferencia es
  que en el acting **hay una persona con una emoción**; sin nadie en cuadro, sale. (La noche ya
  NO está prohibida desde 08-10: el bloque emocional puede ir de noche si el plano lo pide.)
  No hay gate para ninguna de las tres: van en la checklist del doc. Memorias
  `broll-toma-del-gotero-otra-habitacion` · `broll-estilo-acting`.
  ⚠ El estilo 4 arrastra la **toma correcta del gotero** entera (cabeza derecha, boca CERRADA
  (regla del 24-08), cero gotas cayendo) **y el líquido ROSA declarado en los dos prompts**, el de imagen y
  el de video — la pipeta sale del frasco. Se declara con el campo `estilo` en el spec de b-roll,
  y lo corta `qa_prompts_imagen.py`.
  Memorias `broll-cuatro-estilos-que-funcionan` · `broll-un-estilo-por-guion` (histórico).
  ⛔ **EL B-ROLL DE PRODUCTO EN USO DEL BANCO SE RECORTA POR DEBAJO DE LOS OJOS** (Leandro,
  2026-08-31: *«añadir clips b-roll del producto en uso»*). Los `ugc_*` que entrega el motor son el
  frasco **quieto**; el único material del banco donde alguien se lo toma muestra **la cara de una
  avatar que no es la de ninguna pieza**, y el estilo 4 es el avatar DE ESA PIEZA. **Lo que se
  cambia es el ENCUADRE, no el clip**: recortado sin los ojos —boca, manos, pipeta y frasco— deja
  de afirmar quién es y pasa a ser un **PRODUCT (REAL)** con el gesto adentro
  (`crop=472:840:94:440,scale=1080:1920,unsharp`; el upscale ablanda y es el precio).
  **Un clip fuente de 8 s da TRES planos** —la pipeta yendo a la boca · el gesto cerrado · la toma
  con el frasco abajo—, que es lo que evita que tres piezas compartan el mismo inserto; **el final
  no sirve** (ahí sostiene el frasco a dos manos mirando a cámara: eso es producto presentado).
  ⚠ **Se descarta el de líquido ÁMBAR**: la casa declara **ROSA** y los `ugc` de la misma tanda lo
  muestran rosa. Entra en el bloque **`LA VÍA`** (gatillo `demo`), 0,35 s antes de la palabra.
  Memoria `broll-producto-en-uso-recorte-sin-ojos`.
- ⛔ **EL LUGAR DEL B-ROLL LO GANA EL QUE MÁS AGREGA, NO EL QUE LLEGA PRIMERO** (2026-08-23).
  Manda **antes** que los 8 gatillos: cuando dos se pisan, entra el que pone en pantalla más
  información que **no está en el audio**. Escala: **3** la voz NO lo dice (`identidad`, `prueba`) ·
  **2** lo dice y no lo puede mostrar (`mecanismo`, `demo`, `producto`) · **1** parcial
  (`dato`, `síntoma`) · **0 redundancia pura** (`objeto`: la voz nombra algo visible y mostramos
  eso — el canal visual subtitulando a la voz).
  **El motivo, con mecanismo:** 7 de los 8 gatillos disparan con lo que la voz **dice**, así que el
  b-roll caía donde era **fácil**, no donde hacía **falta**; en `suggest_broll.py` el reparto era
  literalmente por orden de tiempo (`if t0 < wins[-1].t1: continue`), y un `objeto` a los 5,0 s
  bloqueaba una `identidad` a los 5,8. Y acá el canal visual es **el único que puede cargar lo que
  el copy tiene prohibido decir** (sin cura, sin precio, sin anécdota con nombre y métrica).
  **Gatillo nuevo `prueba`**: la voz afirma un resultado que no puede probar → va el after-state.
  Pide **dos piezas** (verbo de resultado + síntoma a ≤6 palabras) porque con el verbo solo «bajo»
  es la vía sublingual.
  **Medido sobre 218 takes** (R46+R47+DOM9): cambian de plan 77 · el canal visual que no subtitula
  a la voz pasa de **41 % a 57 %** · la redundancia pura cae de 182 a 137 inserts.
  ⚠ **No validado contra resultado**: no hay curva de retención por segundo. Por eso el plan
  **imprime** ● hueco / ◐ no-mostrable / ○ ilustra en cada corrida, y `--sin-jerarquia` vuelve al
  reparto viejo. Memoria `broll-gana-el-que-mas-agrega`.
- ⛔ **LA DURACIÓN DE UN B-ROLL LA DECIDE LA VOZ, NO UN NÚMERO** (2026-09-03, brief de duración y
  ritmo). El audio del a-roll es continuo y el b-roll es una capa muda encima, así que **cada corte
  se calcula sobre el timestamp de las palabras**. Son **cuatro variables independientes** y hasta
  ahora se trataba una sola:
  · **LARGO** = el tiempo que la voz habla de la cosa que el clip muestra: entra en la idea-ancla y
    **muere donde la voz pasa a la idea siguiente** (fin de CLÁUSULA, no el próximo hueco de audio,
    que es una respiración). **Corto 0,8-1,5 s** = una palabra · **largo 2-4 s** = una cláusula.
    **Piso 0,8** (menos es un parpadeo) · **techo el fin de su idea** (si sobrevive, es slideshow).
  · ⛔ (06-10: **PISADO** por § Posición del b-roll en la frase — INICIO · DELAY · FINAL; el «medio» libre ya no va)
    **POSICIÓN** — **principio anticipa · medio apoya · final remata**: son tres funciones y **se
    reparten**. Todo al final se siente lento; todo al principio, ansioso.
  · **CANTIDAD** — ¿la voz **enumera**? un clip por ítem, **consecutivos**, y el ritmo de los cortes
    copia el de la lista (cortar rápido sube energía). ¿Idea única? uno solo. Nunca superpuestos.
    ⚠ No toca el guión: «el cuerpo no enumera los activos» sigue igual — el stack se usa cuando la
    lista **ya existe** (checklist, tier list, `LISTA DECLARADA`).
  · **DENSIDAD** — es un **ARCO**: rápido en el medio (el mecanismo, el problema apilándose) y
    **planos largos en el hook, el beat emocional y el reveal del producto**. Los 5-7/min son el
    promedio del arco; repartirlos parejo es el defecto, no el objetivo.
  ⛔ **Y LAS TRES SE ROMPEN JUNTAS POR EL MOTOR: el `snap` de `build.py`.** Empuja el cut-in al
  borde de oración más cercano **dentro de ±1,6 s**, y con eso el L-cut desaparece y no queda nada
  que elegir salvo la duración — que se elige constante. **Medido sobre 104 inserts entregados**
  (R51+R53+R54+R54b), reproduciendo la matemática del build: **26 de 38 piezas con TODOS sus
  inserts del mismo largo** (media 2,04 s) · **posición: principio 85 · medio 18 · final 1** ·
  **L-cut: 4 de 104** dentro de 0,30-0,50 s, con offset medio de **0,02 s**. La regla del L-cut
  estaba escrita hace meses y el motor la deshacía sin avisar — mismo modo de falla que el ancla.
  **Se apaga con el 4º elemento** (`[[t-0.4, dur, "KEY", true]]`): se snapea sólo si la keyword
  **abre** oración; si está en el medio o al final, va el offset exacto.
  ⚠ **Y una del brief queda EN SUSPENSO, es decisión de Leandro:** *«todo jump-cut se tapa con
  b-roll»* choca con la regla del 23-08 (la luz es LA transición en todos los cortes) — aplicada
  literal mete un insert en cada corte y rompe el 70/30.
  ⚠ **No hay gate**: se mira, y **sobre lo COLOCADO, no sobre lo pedido** — el `localStart` del job
  está en tiempo original del clip. Ficha completa en `/edicion-aroll` §3.6 · runbook PASO
  3.quinquies. Memoria `broll-duracion-la-decide-la-voz`.
- ⛔ **TRES GUARDAS AL COLOCAR UN INSERT POR KEYWORD** (2026-09-02, sobre los 27 de R54b). Las tres
  se rompen en silencio porque el script encuentra la palabra y coloca, sin mirar nada más:
  · **El insert NO va en el HOOK.** Varias keywords caían a **0,31 y 0,92 s** — un insert ahí tapa
    la cara justo cuando la pieza captura. Se elige una aparición del bloque 2 en adelante; si la
    única está en el hook, esa pieza va con un insert menos.
  · **El b-roll de SITUACIÓN respeta el género del avatar.** La c14 tiene avatar masculino y el
    banco ofrecía «la señora mirando televisión» para el mismo bloque: una escena con otra persona
    **contradice a quien habla** (no es un inserto de producto, es algo que el que mira le atribuye
    al avatar). ⚠ No aplica al PRODUCT recortado sin ojos, donde justamente se saca la identidad.
  · **Un clip con TEXTO QUEMADO se descarta**, aunque sea el ideal: `the_capsule_dissolve` encajaba
    perfecto en «la cápsula se frena en el estómago» y trae **«43 %»** quemado — un claim sin
    estudio que además no lo dice nadie, lo afirma el video.
  El orden queda: **keyword fuera del hook → mirar el frame (texto, género, qué muestra de verdad)
  → recién ahí colocar.** Memoria `insert-nunca-en-el-hook-ni-contra-el-avatar`.
- **B-roll:** entra cuando la voz nombra algo VISIBLE (8 gatillos, /edicion-aroll §3 +
  `broll-style-ref/PATRONES-BROLL.md`); corte 0.3-0.4s antes de la keyword; último b-roll = producto.
  **El gatillo 8 es el inverso** (2026-08-11): cuando una oración **da algo por obvio y no lo
  cuenta**, el b-roll lo pone. En *«me llegó este gotero…»* no se dice ni qué frasco es ni para qué
  sirve: va el **close-up del frasco Mentra** —la IDENTIDAD—, y el *para qué* queda en tensión para
  el resto del video. Es la excepción al «el hook se queda en cara». Memoria `broll-insertion-rules`.
  3 modos: a-roll spine+cutaways / full-b-roll VO / testimonial (a-roll largo).
- ⛔ **EL B-ROLL CUENTA LO QUE LA VOZ NOMBRA, SÚPER CLARO** (Leandro, 2026-09-25, sobre R65-c1: *«el clip
  b-roll de 0:06 no cuenta lo que nombra. es una buena oportunidad para meter un clip super claro
  comunicativamente, por ejemplo latidos/titileo de oído, que transmita la sensación del oído»*).
  Test por insert: **sin audio, ¿se entiende qué está nombrando la voz?** Si no, se cambia. El 3D
  abstracto (partículas doradas, moléculas, túneles) casi nunca lo pasa: rellena, no comunica. Cuando la
  voz nombra una SENSACIÓN, el clip la muestra (el oído latiendo / titilando), no un concepto.
  Memoria `broll-cuenta-lo-que-nombra`.
- ⛔ **ANTES DE DECIR «EL BANCO ESTÁ AGOTADO» SE BUSCA POR CONTENIDO EN LOS ~700** (Leandro, 25-09: *«no
  habías hecho un análisis de los clips del banco? qué raro, tienes 700 clips»*). La búsqueda va sobre
  las descripciones del índice local (`_INDICE_LOCAL.json`) en TODAS las carpetas, no por el nombre de
  la carpeta ni sólo sobre los libres del ledger. Si el clip claramente mejor ya se usó, se puede
  **repetir DECLARADO** (aceptado en R64-c4, 25-09).
- ⛔ **EXCEPCIÓN AUTORIDAD: el b-roll puede mostrar a OTRA persona viviendo el síntoma** (Leandro,
  25-09: *«al ser un video AUTORIDAD, al mismo doctor/profesional no le pasa el problema sino a sus
  pacientes, esa es la excepción»*). En autoridad, el paciente en escena es correcto; la regla «el b-roll
  con gente es el avatar DE ESA pieza» vale para testimonial/talking-head en primera persona.
- ⛔ **ACHICAR A LA PERSONA ES CEDERLE EL FOCO AL FONDO** (Leandro, 2026-09-25, sobre FOUNDER): cuando el
  talking-head pasa a PIP chico, la atención visual se va a lo que pasa en el clip de fondo. Por eso el modo
  se decide por **quién tiene que cargar el mensaje en ese tramo**: si lo carga la IMAGEN (el mecanismo, el
  producto, la escena que la frase nombra) → **pip**, y ese clip tiene que ser el más claro y comunicativo;
  si lo carga la PERSONA (una confesión, una opinión, una promesa dicha a cámara) → **full**, y el fondo pasa a
  acompañar. Un pip sobre un fondo que no dice nada deja al espectador mirando un relleno. (Distinto de la
  regla de la «segunda cabeza», que sólo decide qué fondos NO pueden ir en full.)
- ⛔ **EL INSERT FLOTANTE (recuadro, no full-frame) NUNCA SE CRUZA CON LOS SUBTÍTULOS NI TAPA CABEZA Y
  CUELLO, Y VA CENTRADO** horizontalmente (Leandro, 25-09, sobre R65-c1). Se mide la banda libre
  (caja del subtítulo + cabeza/cuello) y el recuadro se escala para entrar ahí; se verifica por
  diferencia contra el render sin inserts. Mismo criterio que el cartel y la card de comentario.
  ⛔ **Y VA ARRIBA DE LA CABEZA** (Leandro, 25-09, elegido entre «arriba de la cabeza» y «subir los
  subs»): en un talking-head la banda cuello↔subs casi no existe (~60 px) y **debajo de los subs queda
  fuera del safe zone de IG** (y>1460, lo tapa la UI) — ahí lo había mandado la primera corrección de
  R65-c1. Arriba del pelo, centrado, piso y=150 (`PISO_ARRIBA`); si no entra ni así, se reporta, no se tapa.
- ⛔ **SI NO ENTRA NI ASÍ (selfie cerrado, pelo pegado al techo del safe zone): PANTALLA COMPLETA
  BREVE** (Leandro, 27-09, R66-c6: *«si se usa una imagen de insert, utilizar la misma imagen
  extrayéndola… misma imagen insert que en el video de referencia»*). Medido con `banda_cabeza()`:
  si el pelo ya está en o por encima del safe zone (230) en TODOS los tramos del insert, no hay
  banda libre posible — no se fuerza el recuadro. `scripts/componer/insert_pantalla_completa.py`
  hace el overlay sobre `av_nosubs.mp4` ANTES de subs, y acepta IMAGEN o VIDEO como fuente.
  ⛔ **Default `cover`** (27-09, 2ª vuelta, R66-c1: Leandro rechazó «pésimo» la placa gris con
  tarjeta blanca) — cover-crop centrado, SIN placa ni borde, para imagen y para video; el modo
  viejo (`placa`: contain + fondo desenfocado + tarjeta blanca, para fotos que no son 9:16) sólo
  si se pide explícito (`--modo placa` / `"modo":"placa"` por spec) y no está soportado para video
  (corta con error claro, no hace falta blurear fondo por-frame en un clip ya recortado a 9:16).
  ⛔ **Antes de elegir la fuente, medir si en la referencia el elemento es FOTO FIJA o VIDEO**:
  diff de píxeles frame-a-frame **acotado a la caja exacta del insert** (no al frame entero — el
  fondo detrás sigue moviéndose y engaña, `IMPREVISTOS.md` §11). Foto fija → diff ≈0 dentro de su
  ventana, saltos grandes sólo en los bordes de entrada/salida → esa foto a pantalla llena. Video
  real → diff sostenido sin esos saltos → el tramo de video (sin sus subtítulos/texto quemado); si
  ningún corte continuo de la referencia llega a la duración que pide el insert, un equivalente del
  BANCO, nunca estirar/loopear. ⛔ **El insert se carga con `-itsoffset {t0}`** (si no, el overlay
  se desincroniza del reloj global y desaparece antes de tiempo — `IMPREVISTOS.md` §4). Si coexiste
  en tiempo con el cartel del hook, el cartel CEDE (se acorta su `--hasta`), no al revés: un insert
  a pantalla completa reemplaza el cuadro entero, como un b-roll normal — no aplica «no tapa la
  cara» (esa regla es del recuadro flotante, que convive con la persona en cuadro).

## B-roll del BANCO en los docs de producción (Leandro 04-10)

Leandro 04-10: «modifica los docs de acuerdo a que b-rolls pueden tomarse del banco de Mentra. condiciones: no repetir (obviamente en el video, pero también cuenta entre videos y entre renovadas) b-roll NINGUN: 1. en los primeros 7 segundos. 2. más del 24% de la duración del video».
- Al armar (o revisar) un doc de producción: cada plano de b-roll se busca primero en el banco (índice local SigLIP + descripciones Gemma/Gemini) entre los clips LIBRES del ledger; si uno cubre el plano con su contenido y su ESTILO (réplica plano a plano: selfie/3D/producto… igual que la referencia), el plano va «DEL BANCO (no se genera): <ruta del banco>» y no se genera.
- ⛔ **Repetición (CORREGIDO por Leandro 04-10, pisa el «nunca repetido» de la primera versión):** «entre renovadas y videos SÍ, pero si repito el mismo clip de un video, no repetir otro clip más de ese mismo video PARA EL MISMO VIDEO QUE ESTOY EDITANDO». O sea: un clip del banco PUEDE volver a usarse en otro video/renovada; dentro del video que se edita (a) ningún clip dos veces y (b) como mucho UN clip de cada video de ORIGEN — origen = el/los video(s) del ledger que lo usaron y el que lo generó (prefijo `rNN-<pieza>_` del nombre). Al asignarlo se anota en el ledger a nombre de la pieza nueva. (Con la versión estricta quedaban 89 libres de ~850 y 0 planos cubiertos en R69-R71.)
- ⛔ **CASI IDÉNTICO al prompt** (Leandro 04-10: «deben ser de misma naturaleza de prompt (casi idénticos)»): el clip del banco reemplaza un plano sólo si coincide con lo que pide su prompt — mismo sujeto (sexo/edad aprox.), misma acción, mismo estilo (selfie/acting/3D/producto/manos), encuadre y lugar compatibles. Parecido temático NO alcanza: ante cualquier diferencia que el espectador note, se genera. Se compara el prompt contra la descripción del índice y, si existe, contra el prompt con que se generó el clip.
- **Primeros 9 s = b-roll ÚNICO, sí o sí** (Leandro 04-10: «los de los primeros 7 segundos deben ser b-rolls únicos sí o sí, el resto puede repetir» → «pone 9 por las dudas»): ningún b-roll del banco ahí, y el clip que en su video de origen entró antes de 9 s NUNCA se toma del banco para otro video. Del segundo 9 en adelante sí se puede repetir (con las condiciones de arriba). En el doc el arranque estimado del plano tiene que ser ≥ 9,5 s (margen de la estimación).
- **Tope 24 %**: la suma de lo que dura el banco en el video ≤ 24 % de su duración (estimada en el doc: VO estimada o bloques × 8 s; medida al editar). Vale también para lo que se agrega al editar (tramo > 4 s): si no entra en el 24 %, se genera y se avisa a Leandro.
- ⭐ **ALTERNATIVA (Leandro 04-10, «esto es muy importante»; se arma como doc aparte `…-ALT` para que Leandro elija):** primeros 9 s = b-roll ÚNICO generado (igual) · **después del segundo 9, TODO el resto del video puede salir del banco** (sin el tope del 24 %) · de un MISMO video de origen se pueden tomar VARIOS clips mientras sumen ≤ 25 % de (duración del video − 9 s) (Leandro: «puedes tomar de un mismo video clips b-roll hasta en un 25 % de la duración del video (sin contar los primeros 9 segundos)») · cada clip CASI IDÉNTICO a su prompt · ningún clip dos veces en el video. Ej.: video de 40 s → 31 s después del 9; hasta 7,75 s de un mismo origen; el resto del banco de otros orígenes. Modo `--alternativa` de `banco_para_doc.py`. ✅ **Leandro la eligió el 04-10 para los docs de R69 c3-c6 y R70-R71** («quisiera que modifiques a Alternativa…»): esos docs se arman con ella, no como `-ALT` aparte.
- Herramienta: `scripts/banco/banco_para_doc.py <T> [--aplicar]` (candidatos locales, sin Claude ni Gemini; el criterio de si el plano queda cubierto se lee en texto).

## Endcard reciclado (Leandro 04-10)

Si el endcard de una pieza no está en la carpeta (Leandro no lo generó), NO se espera ni se reemplaza por un plano de producto: se RECICLA una placa Mentra ya generada de otra pieza (Leandro 04-10, R69 c4: «Encard reciclar de otra cosa»). Candidatas al 04-10: `Downloads/R68/ad4/Placa_publicitaria_de_gotero_Mentra_20261003232528.mp4` (placa de diseño con textos de oferta: «con envío gratis. Tocá el botón de abajo.»; entra en 2,05 s para saltar un cuadro repetido 1,875-2,0 s del fuente) y `Downloads/R68/ad7/animar_endcard_20261004005542.mp4` (animada). Elegir la que coincide con la OFERTA del guión de la pieza; sin punch-in; declarar en `edit/diferencias_declaradas.json`. Antes de usar una del banco, comprobar que la oferta no contradiga lo que dice la VO. (Leandro 04-10: «Encard reciclar de otra cosa»)

**Exento de la regla de origen** (Leandro 04-10, R69 c5: «los endcard no pasa nada, ignora la regla»): el endcard (propio o reciclado) NO cuenta para «como mucho UN clip de cada video de origen por video»; puede compartir origen con un b-roll del banco de la misma pieza (c5: endcard R68/ad7 + P14b r68-ad7 = OK). (Leandro 04-10: «los endcard no pasa nada, ignora la regla»)

**05-10 — SIEMPRE, no sólo cuando falta** (Leandro: «las endcard siempre recíclalas, rara vez las voy a generar»): la endcard no se cuenta como clip faltante en «Material en disco» ni se le pregunta a Leandro; el coordinador la asigna en la ficha. Preferida para réplicas con la placa de bosque (G1/G4/G6/jj7): `R68/ad7/animar_endcard_20261004005542.mp4` (animada, trae la oferta 60 días · 2x1 · envío gratis; `velocidad 0.78` para 7,67 s). Si un día llega una endcard generada en la carpeta, se usa ésa. (Leandro 05-10: «las endcard siempre recíclalas, rara vez las voy a generar»)

## Rehook (Leandro 04-10)

**Qué es un rehook** (Leandro 04-10, tras llamada con Gonza): un video WINNER al que se le renuevan los primeros 7-10 s. NO es cambiar todo ese tramo: con 1 o 2 b-rolls nuevos metidos en los primeros 7-10 s ya cuenta como rehookeado y aprobado; el resto del winner queda intacto (mismo audio, mismos cortes). Vocabulario: en los zips «RENOVADA 5/6» (R72/R73) los `hN.mp4` son los winners a rehookear; los `rehook N.mp4` NO son rehooks (son ads de ejemplo, en inglés). Los b-roll de ese tramo caen dentro de los primeros 9 s → regla del banco: b-roll ÚNICO (no del banco), se genera. Cada b-roll cuenta lo que la voz dice en ese momento (test sin audio) y no tapa la cabeza/cuello del que habla si va como insert. (Leandro 04-10: «rehook es un video que es winner y queremos renovar esos primeros 7-10 segundos… no es cambiar todo ese tramo. si metemos uno o dos b-rolls ya está aprobado y rehookeado»)

**Cuántos y cuáles** (Leandro 04-10): UNA versión por winner (R72 = 5, R73 = 2). En los primeros 7-10 s van **3-4 b-rolls NUEVOS distintos** (se generan: primeros 9 s = únicos), y **uno SÍ O SÍ con EFECTO IMPACTO**: un plano de escala o transformación que sorprende. Ejemplos de Leandro: (1) el nuestro de R67 c1-02 «¡pum!, el frasco gigante» — mujer de 50 en su living levanta un palo de escoba sobre un frasco Mentra gigante, lo rompe y se esparcen mini frascos (banco `frasco/real/r67-c1_woman-smashes-giant-bottle.mp4`; prompt de imagen y video en `BANCO CLIPS MENTRA LABS/_PROMPT_ORIGEN.json`, se usa de MODELO, el clip no se repite); (2) uno ajeno: un jardinero que saca una planta de la tierra y termina siendo algo grande / en cantidad. El impacto se adapta a lo que dice la voz del winner en ese momento (no un plano suelto). Lo hablado del .docx de rehooks y su «Texto visual» quedan a decisión de Leandro (pregunta abierta 04-10). (Leandro 04-10: «1 por winner · generar 3 a 4 distintos. uno que debe haber sí o sí es con efecto impacto (mujer con palo de escoba rompe botella agigantada y se esparcen mini botellas; jardinero que saca una planta de la tierra y termina siendo algo grande/en cantidad)»)

**R72/R73 (decisión 04-10, ÚNICO caso):** se deja de lado el .docx (ni frases dichas ni placa «Texto visual»): el rehook es SÓLO b-roll. **El winner se rehookea desde SU PROYECTO, no desde el .mp4 que vino en el zip** (Leandro: «identificar la carpeta del proyecto de cada video… el real, no el que vino mal; el video es uno que editamos aquí»): ubicar la tanda/pieza original por lo que DICE (transcript del hN contra los transcripts de `Downloads/**/edit/transcripts/` y los guiones `guiones/**`), y meter los b-roll en su `job`/storyboard para re-renderizar por capas (`editar.py <T> <p> --desde build`), así subs, música y transiciones quedan como estaban. Si la carpeta ya no está en disco (tandas cerradas borradas), bajarla del Drive. (Leandro 04-10: «en este único caso vamos a dejar de lado esa indicación y en el rehook vamos a implementar el b-roll únicamente. debes identificar la carpeta del proyecto de cada video rehook (el real, no el que vino mal) (el video rehook es uno que editamos aquí, es nuestro)»)

**R72/R73 — 2.ª versión (Leandro 04-10, PISA «3-4 b-rolls generados + uno de impacto» y «primeros 9 s = únicos» para este caso):** cada winner lleva **1 o 2 b-rolls**; si son 2, van **seguidos** (sin a-roll entre ellos) **al inicio**; el primero entra **justo antes del ataque de una palabra** y el último sale **justo antes del ataque de la siguiente o justo después del fin de una palabra** (se afina contra el audio, no sólo Whisper). Los clips salen del **banco de Mentra con ORIGEN R67, R68 o R69** (no se generan); en el video, ningún clip dos veces y uno por video de origen; el clip de impacto r67-c1 «woman-smashes-giant-bottle» es MODELO y no se repite. **Base:** los proyectos de los 7 winners son de tandas viejas borradas (h1/h3 fonoaudióloga «se puede revertir» pre-R39 · h2 dualcast «Doc, ¿el pitido se puede frenar?» · h4 R13-P10 pizarra · h6 R41 «7 vasos» · h5 R27 Ginkgo · h8 R32 cabina), así que el b-roll va **sobre el `hN.mp4` del zip** a pantalla completa, mudo, el audio intacto, y **se REPONE encima el subtítulo quemado que el b-roll tapa** (mismo texto y estilo, tamaño ≥ el original). Ubicar el proyecto: `scripts/rehook/ubicar_proyecto.py <T>` (4-gramas contra `Downloads/*/*/edit/transcripts`; con < ~20 coincidencias de ~200 no está en disco → buscar la frase del hook en `guiones/`). Plan: `Downloads/R72/_REHOOK-PLAN.json` → `scripts/rehook/rehook_broll.py`. (Leandro 04-10: «editalos con clip 1 o 2 (si son dos que sean consecutivos al inicio justo antes de una palabra y finaliza justo antes/despues de alguna palabra) · los clips b-rolls que elijas que sean de origen de la r67 o r68 o r69 · pon los clips sobre el vídeo descargando, encargate de reponer el subtitulo correspondiente»)

**05-10 (pisa «1-2 b-rolls» de la 2.ª versión):** cada winner lleva **4 b-rolls** seguidos desde 0 s (≈ los primeros 7-10 s), entrando/saliendo justo antes de una palabra. **Todos DISTINTOS**: ninguno se repite dentro del video NI entre los videos de la tanda (R72+R73 = 7 winners × 3 = 21 clips distintos), **salvo el de IMPACTO**, que es el mismo en todos (`frasco/real/r67-c1_woman-smashes-giant-bottle.mp4`, la mujer rompe con un palo de escoba el frasco gigante y se esparcen mini frascos). Siguen: banco con origen R67/R68/R69, cada clip cuenta lo que dice la voz en su tramo, máx. 1 clip por video de origen dentro del video (el de impacto ya ocupa R67 c1), subtítulo quemado repuesto encima. Plan `Downloads/R72/_REHOOK-PLAN.json` → `scripts/rehook/rehook_broll.py` → doc `scripts/rehook/prompts_rehook.py`. (Leandro 05-10: «1. da 4 b-rolls por video. 2. que sean DISTINTOS TODOS (excepto el que te dije del de impacto)»)

**«Ninguno mismo prompt» (Leandro 05-10):** «distintos» se mide por el PROMPT DE ORIGEN, no por el archivo: dos clips del banco generados con el mismo prompt (otra toma/variante del mismo plano, o el mismo `plano` en `_PROMPT_ORIGEN.json`) cuentan como el MISMO b-roll y no pueden ir dos veces en toda la tanda de rehooks (salvo el de impacto). Comparar `prompt_imagen` + `prompt_video` normalizados; prompts casi idénticos (mismo sujeto y acción) también cuentan como repetidos. (Leandro 05-10: «ninguno mismo prompt»)

**IMPACTO, 05-10 (pisa «el mismo de impacto en los 7»):** un b-roll de impacto POR VIDEO, DISTINTO en cada video y RELACIONADO A LA MARCA: el efecto (escala gigante, romperse, multiplicarse, transformarse, encogerse) pasa con un elemento de Mentra (frasco de gotero Mentra, la gota ROSA, ginkgo/melisa) y cuenta lo que dice la voz en ese tramo (p. ej. «¿se puede reducir?» → algo enorme que se ENCOGE con una gota). Se generan (Veo, cámara estática, puertas adentro; Mentra en cuadro SIN «no text»); el frasco roto con escoba (banco R67 c1) se usa en UN solo video. Prompts de R72/R73 en `Downloads/R72-R73-REHOOK-IMPACTO-PROMPTS.md`. (Leandro 05-10: «1 por video, que sean distintos y relacionados a la marca»)

**VIGENTE — 4.ª versión (Leandro 05-10, PISA todas las anteriores):** desde 0 s, **1 o 2 b-rolls SEGUIDOS de ≤ 2,5 s CADA UNO**; el resto de los primeros 9 s y del video queda el winner. **Nunca b-roll cubriendo todo el tramo**: la 3.ª versión (4 clips de 0 a ~9,5 s) estaba MAL. Uno es el de **IMPACTO**: escala o transformación, **distinto en cada video y relacionado a la marca**, que se GENERA (prompts en `Downloads/R72-R73-REHOOK-IMPACTO-PROMPTS.md`); el clip en pantalla es su PICO de acción. El otro, si va, sale del **banco con origen R67/R68/R69** y **bien elegido**: cuenta lo que dice la voz en ese tramo, se elige por la descripción de `_INDICE_GEMINI.json` y no por el nombre, y se descarta el que muestra otra cosa («woman-covers-ear» era «se toca el pelo»). Cortes justo antes del ataque de una palabra; el último justo antes o después de una palabra; si la oración pasa de 2,5 s se corta antes de una palabra intermedia o el clip termina antes. Plan `Downloads/R72/_REHOOK-PLAN.json` (`generar` = clip de impacto esperado en `R72/_impacto/`). (Leandro 05-10: «los primeros 9 segundos debes añadir 1 o 2 clips b-roll (no más de 2.5 segundos cada uno). no se debe que en ese tramo de tiempo se reemplace o superponga clips b-rolls durante todo el tramo · que los clips b-rolls sean bien elegidos · y desde el inicio de cada video deben aparecer»)

**5.ª versión (Leandro 05-10, se SUMA a la 4.ª):** los clips añadidos **no se repiten entre los videos** del rehook (13 clips distintos en los 7), además de la regla de uno por video de origen dentro de cada video. Si el clip de IMPACTO todavía no está generado, se renderiza igual con 1-2 clips del banco (R67-R69) y el IMPACTO reemplaza a uno de los dos cuando llegue: entra en `"clip"` con su ruta ABSOLUTA. Antes del render, `scripts/rehook/validar_plan.py`, que lo corre `rehook_broll.py` y corta en rojo. El flujo completo en orden (ubicar → palabras → describir → plan → validar → render → prompts → Drive) está en `scripts/_RECETAS.md` § Flujo de un rehook. Entrega: Drive MENTRALABS › `R<NN>` › `rehooks` (carpetas creadas el 05-10: R72 `1GAC9LhtS_-TmpSJihjOH7WE7GcvfLhMQ`, R73 `1zLu2Oj06E4dp0bBaPvgIKxRwQXwhqkeO`). (Leandro 05-10: «los clips que se añaden no se deben repetir. rehaz el video y pon 1 o 2 b-rolls, no más»)

**(05-10, Leandro) Los `rehook N.mp4` de un zip de REHOOKS NO son material de rehook: son anuncios de OTRA MARCA que se replican como renovada réplica** (análisis `analizar_referencias.py --solo`, guión calcado de la ref cambiando lo nuestro, bloques, `qa_reno`, banco, PDF). Una pieza por referencia (si dos zips traen los mismos archivos, se hacen una vez). El hook es el de la REFERENCIA, no las «variantes de hook» del docx (que eran para los hN). Los `hN` ya rehookeados no se tocan. Precedente: R72 (rehook 1, 3 y 4 = el mismo anuncio con tres hooks → el cuerpo se genera una vez). (Leandro 05-10: «recuerda que los que se llaman 'rehook N' son los videos de referencia de otra marca, los que si hay que generar en el doc pdf. y los 'h N' son los que habia que hacerles rehook y ya se los hicimos, es decir no tocar · nada de las variantes de hook, nada de 'hN'»)

**06-10 (Leandro: «los b-rolls deben ser de 3d digital representation, 3d render. NO PERSONAS»):** los 1-2 b-rolls del rehook son 3D DIGITAL REPRESENTATION, sin ninguna persona (ni manos ni orejas). Pisa el origen R67/R68/R69 del 05-10: con 3D sin personas ese origen da sólo 9 clips. Cómo se buscan: en `BANCO CLIPS MENTRA LABS/_INDICE_LOCAL.json`, `pose.frac_con_persona` ≤ 0,05 y `cara.frac_con_cara` ≤ 0,05, en `*/3d`, `oido/*` o `sublingual/3d` (≈ 109 clips); se elige por la descripción Gemini (`scripts/banco/clip_info.py <nombres>`), descartando los `NO` (entraron antes de 9 s en su origen). `validar_plan.py` sin `--origenes`. Lo demás sigue: desde 0 s, 1-2 seguidos de ≤ 2,5 s, ninguno repetido entre videos, uno por video de origen dentro de cada video, subtítulo quemado repuesto. Plan modelo: `Downloads/R72/_REHOOK-PLAN.json` (v6). (Leandro 06-10: «los b-rolls deben ser de 3d digital representation, 3d render. NO PERSONAS»)

**06-10 (Leandro: «añade 2 b-roll consecutivos. NO DEBEN SER IGUALES. solo en caso que la primera frase sea larga» · «el b-roll debe terminar justo despues de una palabra»):** los b-rolls cubren la PRIMERA frase del hook. Frase corta (≈ ≤ 2,3 s, p. ej. «¿El tinnitus crónico se puede revertir?») → UN b-roll; frase larga → DOS seguidos, clips distintos y que se vean distintos, partidos entre palabras. Cada b-roll termina JUSTO DESPUÉS del fin de voz de su última palabra (+ 40 ms), no justo antes del ataque de la siguiente: `rehook_broll.py` lo hace por defecto (`--corte despues`; `--corte antes` = lo de antes). En el plan, `hasta` = fin de la palabra según `palabras_inicio.py`; el script lo afina contra la energía (suele adelantarlo 60-190 ms, porque Whisper estira el fin de palabra). Leandro no quiere que se analicen los videos: alcanza con la transcripción del hook y las descripciones del banco. (Leandro 06-10: «añade 2 b-roll consecutivos. NO DEBEN SER IGUALES. solo en caso que la primera frase sea larga · el b-roll debe terminar justo despues de una palabra»)

## B-roll acelerado hasta 1,07× (Leandro 05-10)

**Cuándo:** el tramo de un b-roll está fijo (tope de 4 s, o el largo del plano en la referencia) y la ACCIÓN que el plano cuenta no entra (R70-ad1 P01: el médico acerca el frasco hasta llenar el cuadro, pero a los 3 s del clip el frasco todavía se ve chico y el tramo es de 4,0 s). **Qué:** se acelera el clip hasta **1,07×** (tope; es imperceptible) y se elige el `ss` para que la acción TERMINE adentro del tramo: fuente necesaria = tramo × velocidad (4,0 s × 1,07 = 4,28 s; en un clip de 8 s, `ss` ≤ 3,72). Si ni a 1,07× entra, se elige el tramo que mejor cuenta la acción y se avisa (no se pasa de 1,07×). **Cómo:** `slideshow_sin_voz.py` → `"velocidad": 1.07` en el plano; insert/b-roll en el job → fuente acelerada `_x107.mp4` (`setpts=PTS/1.07`, mudo). El a-roll que habla sigue con su propio tope (1,09×, sólo hook/CTA). (Leandro 05-10: «A los 3 s del clip todavía se ve chico → entonces puedes acelerar hasta x1.07 el video. anota para futuro»)

## Posición del b-roll en la frase (Leandro 06-10)

Cita: «el b-roll puede arrancar en el principio de la frase (no más de 2.5s aprox, termina justo antes o después de una palabra, es decir, no en el medio) o que termine en el final de la frase (arranca justo antes o después de una palabra) o en el principio delay (justo después de la primera o segunda palabra). si el b-roll termina en el final de la frase, solo cuando no hay importancia que el final de la frase se vea a la persona diciéndolo.»

Vale para b-roll a pantalla completa sobre un a-roll que habla (en VO sobre b-roll no hay persona que mostrar). Es la 1.ª fila de la tabla de reglas del «cerebro de edición» (guión → plan de decisiones). Pisa la POSICIÓN «principio anticipa · medio apoya · final remata» de más arriba: el «medio» ya no existe como posición libre.

| posición | entra | sale | condición |
|---|---|---|---|
| **INICIO** | con la 1.ª palabra de la frase (el corte justo antes de su ataque) | entre dos palabras, ≤ ~2,5 s después de entrar | — |
| **INICIO CON DELAY** | justo después de la 1.ª o 2.ª palabra (la cara dice el arranque) | entre dos palabras, ≤ ~2,5 s después de entrar | — |
| **FINAL** | entre dos palabras, ≤ ~2,5 s antes del fin | con el fin de la frase | SÓLO si no importa ver a la persona diciendo el final |

- ⛔ **Ningún CLIP dura más de ~2,5 s, en las TRES posiciones** (Leandro 06-10: «se puede añadir un segundo clip. un clip no puede durar más de lo que dije»). Si el tramo pide más, se AGREGA un 2.º clip consecutivo, con el corte entre ellos también ENTRE dos palabras. Sobre a-roll esto pisa el tope de 4 s.

- **Borde = ENTRE dos palabras**: «justo antes» = el cuadro anterior al ataque de la palabra; «justo después» = apenas termina lo audible de la palabra. Nunca a mitad de palabra. Se mide sobre los tiempos por palabra de la transcripción (mismo afinado que `rehook_broll.py --dry`: energía 10 ms, cuadro anterior al ataque; pausa larga → justo tras el fin de la palabra anterior).
- **FINAL sólo si el final no necesita la cara**: si la frase remata con algo que vale por quién lo dice (resultado en 1.ª persona, la emoción, el reclamo, el CTA), el final queda en la persona y el b-roll va en INICIO o DELAY. Esa marca por frase la da la lectura del guión (capa 1 del cerebro).
- Sigue valiendo: piso 0,8 s, nunca en el HOOK al colocar por keyword, gana el lugar el que más agrega.
- Medido antes de la regla (104 inserts R51-R54, por el `snap` de `build.py`): principio 85 · medio 18 · final 1. Los 18 del medio son los que esta regla saca.
- CERRADO 06-10: el techo de ~2,5 s es por CLIP y vale para las tres posiciones; más tramo = 2.º clip. (Leandro 06-10: «el b-roll puede arrancar en el principio de la frase (no más de 2.5s aprox, termina justo antes o después de una palabra, es decir, no en el medio) o que termine en el final de la frase (arranca justo antes o después de una palabra) o en el principio delay (justo después de la primera o segunda palabra). si el b-roll termina en el final de la frase, solo cuando no hay importancia que el final de la frase se vea a la persona diciéndolo.»)

**2.ª fila del cerebro: tramos SIN b-roll (Leandro 06-10).** Cita: «Pueden haber tramos que no necesiten b-roll, esos que se pueden identificar más a la retención o tensión, sin decir nada aún.»

- **Unidad:** puede ser un TRAMO dentro de una oración, una FRASE o una o varias ORACIONES enteras (Leandro 06-10: «tramos/frases/oraciones»); se marca por tiempos de palabra, no por puntuación.
- **Qué es:** el tramo que genera intriga o tensión ANTES de entregar el contenido. Ejemplos de forma (no de copy): bucle abierto («y lo que encontré después me cambió todo»), anticipo («pero hay una parte que nadie te cuenta»), pregunta que se responde en la frase siguiente, pausa dramática antes del dato, «esperá». No nombra nada visible: no hay gatillo de b-roll.
- **Qué se hace:** por default ese tramo queda en la PERSONA (la cara carga la tensión). El b-roll entra en la frase siguiente, la que entrega el contenido, en INICIO o DELAY.
- **Quién lo marca:** la lectura del guión (capa 1 del cerebro) etiqueta cada frase; `TENSION` = sin b-roll. Señales: verbo en futuro o condicional sobre algo no dicho, «algo / esto / lo que» sin referente todavía, pregunta, frase sin sustantivo concreto.
- Es un permiso de NO poner b-roll, no una obligación de poner en el resto: el resto sigue las reglas de gatillo y de cantidad. (Leandro 06-10: «Pueden haber tramos que no necesiten b-roll, esos que se pueden identificar más a la retención o tensión, sin decir nada aún.»)

- ⛔ **≥ 70 % DE LOS CLIPS DE B-ROLL SIN PERSONA (Leandro 07-10: «usar 70% clips sin persona»)** — vale desde FOUNDER R4 Ángulos (las piezas ya entregadas de MADRE y SUSC quedan como están). Cuenta por CLIP dentro de cada video: cutaways a pantalla completa + planos del split + fondos de pantalla verde (con 10 clips, ≥ 7 sin persona). «Sin persona» = producto, objeto, 3D/render, lugar vacío, o MANOS sin cara; con cara o cuerpo reconocible = «con persona». El 30 % con persona se guarda para lo que sólo una persona cuenta (la emoción del síntoma, el «antes», la escena de la mamá). ⚠ Medido 07-10: en el índice casi ningún clip sin persona tiene descripción → verificar con `scripts/verificar/leer_frames.py` (Gemini, texto) antes de elegirlo, nunca a ciegas. Informe del agente: «sin persona: N/M = X %». (Leandro 07-10: «usar 70% clips sin persona.»)

- ⛔⛔ **ENDCARD JAMÁS COMO B-ROLL (Leandro 07-10: «ENDCARD JAMÁS USAR»)**: los clips de endcard / placa con texto de oferta («60 días de garantía · Hoy 2x1 · Envío gratis · Conseguí el tuyo») no van como cutaway, plano de split ni fondo de pantalla verde. Medido: R4-MADRE ad4 los usó en el split «con dos frascos» (`frasco/real/r69-c2_frascos-sobre-musgo-en-bosque.mp4`, texto quemado). Es la regla «clip con texto quemado se descarta» que el agente no aplicó: la descripción del índice no siempre menciona el texto → mirar el cuadro.
- ⛔ **GINKGO BILOBA NOMBRADO → CLIP REAL (Leandro 07-10: «cuando se nombra ginkgo biloba colocar clip b-roll real, o de stock preferible si hay»)**: planta u hoja real (`ingredientes/real/r20-ginkgo_hoja_rocio.mp4`, `r20-ginkgo_arbol.mp4`, `BN-G8_brote-en-la-grieta.mp4`, hojas secas), nunca el render 3D dorado/cinemático. Vale para cualquier activo nombrado si el banco tiene el real (melisa: `otros/varios/r69-ad1_hand-shows-lemon-balm-sprig.mp4`).
- ⛔⛔ **AUDITORÍA DE B-ROLL ANTES DE REPORTAR (Leandro 07-10: «LOS B-ROLLS NO PEGAN (auditoría manual. descripción del sistema + vista visual manual)»)**: `python scripts/verificar/hoja_broll.py FOUNDER/<PROY> adN --out <dir>` arma una hoja con el cuadro del ENTREGABLE en el medio de cada tramo de b-roll + la frase que se dice + el clip; el coordinador la MIRA junto con la descripción del índice y cambia lo que no cuente la frase (test sin audio). Medido 07-10 en R4-MADRE: 9 de 63 b-rolls no pegaban (almacén festejando en «5000 personas» ×2, camionero en «armé Mentra», médico con luz roja, ejecutiva en «se nota el cambio», endcard, caja con guantes en «flores, perfume», taza en «dejó de contarlo», ginkgo 3D en «vitamina C»). El banco tiene POCO de flores/perfume, «dos frascos», vitaminas reales y mujer mayor tranquila: si no hay, la frase queda en la persona (zoom progresivo), no se fuerza un clip que no cuenta. (Leandro 07-10: «ad4 REEMPLAZAR B-ROLL DE ENDCARD. ENDCARD JAMÁS USAR. · CUANDO SE NOMBRA GINKGO BILOBA COLOCAR CLIP B-ROLL REAL, O DE STOCK PREFEREIBLE SI HAY. · LOS B-ROLLS NO PEGAN (auditoria manual. descripción del sistema + vista visual manual)»)

- ⛔⛔ **CORTE DEL B-ROLL EXACTO AL CUADRO (Leandro 07-10: «cuando pones o quitas un clip b-roll, este no coincide con el corte b-roll. Debe ser exacto o que no muestre el clip a-roll que no se debería de ver. Muchos bug vi así», ej. R71-ad2 ~0:17)**. Gate: `python scripts/verificar/bordes_broll.py <PROY> adN [--video …] [--base …]` — compara el ENTREGABLE con la base sin b-roll (`_compose/av_nosubs_ORIGINAL.mp4` o `av_nosubs_prebroll.mp4`) a 54×96 en la ZONA de cada b-roll (full: todo · split: abajo de la costura · verde: costados): dentro del tramo tiene que diferir, fuera coincidir. «A-ROLL ASOMA» (cuadros del a-roll en el borde de un b-roll) y «B-ROLL AUSENTE» (tramo sin su b-roll) = ROJO. «B-ROLL de más fuera de su tramo» junto a una luz del fx o un zoom = falso (el gate no conoce luces ni zooms todavía): mirar. Medido 07-10: la corrección de R4-MADRE ad6 con `editar.py --desde build` re-armó el split pero borró las 3 pantallas verdes (compuestas aparte con `marco_pip` desde `compose.json`) → 0-9 % de cobertura; nadie lo vio porque los gates del cierre no miran b-roll. Toda corrección que re-arme desde build RE-APLICA la composición de `compose.json` antes del texto. (Leandro 07-10: «CUANDO PONES O QUITAR UN CLIP B-ROLL, ESTE NO COINCIDE CON EL CORTE B-ROLL. DEBE SER EXACTO O QUE NO MUESTRE EL CLIP A-ROLL QUE NO SE DEBERÍA DE VER. muchos bug vi así»)

- ⛔⛔ **B-ROLL EN UN CORTE DEL A-ROLL = CUBRE EL CORTE, sesgado hacia el lado del clip que se debe ver (Leandro 07-10: «si existe un desfase de cuadros, se puede hacer que el b-roll, si termina con un corte, para asegurarte lo pones más encima/próximo del a-roll del clip que se debería de ver. pero eso porque no puedes hacerlo exacto. el b-roll no debe seguir si hay audio/guion del nuevo clip a-roll al que se debería mostrar. debes asegurarte que no hay un corte desfasado del final del b-roll. ESTO ES CUANDO EL B-ROLL DEBE TERMINAR EN EL FINAL DE UN TRAMO/RECORTE. misma lógica con el b-roll cuando empieza el tramo.»)**. Corte = fin de una toma o recorte interno (`removed` del timeline) — el a-roll SALTA ahí. Si el b-roll termina en ese corte: salida = cuadro del corte o hasta 3 cuadros DESPUÉS (ya del lado del clip nuevo), NUNCA antes (asomarían cuadros del clip viejo y después el salto = «corte desfasado»), y ≤ ataque de la 1.ª palabra del clip nuevo (el b-roll no sigue con su voz sonando). Si el b-roll empieza en un corte: entrada = cuadro del corte o hasta 3 cuadros ANTES, NUNCA después, y ≥ fin de la última palabra del clip anterior. Redondeo segundos→cuadro: salida hacia ARRIBA (ceil), entrada hacia ABAJO (floor). Si el espacio sin voz entre el corte y la palabra es 0, el corte manda (cuadro exacto). Bordes que NO caen en un corte siguen la regla de las TRES posiciones (entre palabras). Herramienta `scripts/componer/snap_broll_cortes.py` (ajusta split.json / compose.json / _broll_extra.json) + control en `scripts/verificar/bordes_broll.py` (no declarable). (Leandro 07-10: «si existe un desfase de cuadros, se puede hacer que el b-roll, si termina con un corte, para asegurarte lo pones más encima/próximo del a-roll del clip que se debería de ver. pero eso porque no puedes hacerlo exacto. el b-roll no debe seguir si hay audio/guion del nuevo clip a-roll al que se debería mostrar. debes asegurarte que no hay un corte desfasado del final del b-roll. ESTO ES CUANDO EL B-ROLL DEBE TERMINAR EN EL FINAL DE UN TRAMO/RECORTE. misma lógica con el b-roll cuando empieza el tramo.»)

(08-10, Leandro: «si es un video con a-roll, no poner más de 3 b-Rolls consecutivos») En todo video con a-roll (talking-head, FOUNDER), una racha de b-rolls a pantalla completa/cutaways sin la persona en el medio tiene como MÁXIMO 3 clips; el 4.º no va: vuelve la persona (a-roll solo o pantalla dividida con la persona) al menos un tramo (una minipausa a otra). Si el texto pide más ilustración, el tramo siguiente va en SPLIT (la persona abajo) en vez de otro full. Medido: R4-JOACO ad7 cerraba con 6 seguidos (pitido, paquetes, garantía, billetes, 2x1, frasco). Gate: `plan_broll.py` (rojo «RACHA > 3»). (Leandro 08-10: «si es un video con a-roll, no poner más de 3 b-Rolls consecutivos»)

(08-10, Leandro, R4-JOACO) (1) «0:17 hasta 0:22 clip a-roll que no debe estar»: un tramo de a-roll SIN VOZ (la persona muestra el producto, pausa larga, demostración muda) se RECORTA (`removed` del job) — vale «silencios se recortan SIEMPRE»; nunca se cubre con la excusa de que «lo visible es el contenido» ni se declara `GONZA_5S`. ⛔ Error del coordinador: la ficha de ad7 ordenaba «los huecos mudos donde Gonza muestra el frasco quedan con Gonza»; el agente obedeció y declaró. (2) «clip b-roll de la mitad de abajo 0:23 no termina en el final del tramo/mini-pausa, debes cambiar de b-roll en ese momento»: cada clip (cutaway o plano de split) cubre UN tramo entre minipausas (o varios sólo si es la MISMA idea sin minipausa intermedia); donde la voz hace minipausa y sigue con otra idea, el clip CAMBIA ahí. Falla de sistema: `tramos_minipausa`/`plan_broll` miraban sólo que los BORDES no cayeran en plena voz, no que un clip CRUZARA una minipausa, y los planos `fijo` del split no se validaban. Gate: `plan_broll.py` rojo «CLIP CRUZA MINIPAUSA» (también en planos fijos) y rojo «A-ROLL MUDO > 1 s». (Leandro 08-10: «JOACO ad7: 0:17 hasta 0:22 clip a-roll que no debe estar · JOACO-ad6: clip b-roll de la mitad de abajo 0:23, no termina en el final del tramo/mini-pausa, debes cambiar de b-roll en ese momento»)

(08-10, Leandro, R4-JOACO ad3) (1) «entre 0:12 y 0:18 es demasiado tiempo en b-roll (monótono), quita el ultimo b-roll»: una racha de b-rolls a pantalla completa sin ver a la persona dura como máximo ~5 s (y ≤3 clips, regla del mismo día); pasado eso se quita el último o vuelve la persona (sola o en split). Gate: `plan_broll.py` rojo «RACHA > 5 s». (2) «tomaste como un único tramo 'Escuchá acá está todo lo que tendrías que tomar', cuando debería ser 'Escuchá' | 'acá está todo…'»: un apelativo o palabra suelta seguida de minipausa («Escuchá», «Mirá», «Ojo», «Pensalo») es un TRAMO propio; el b-roll/fondo del tramo siguiente cambia ahí (o el apelativo queda con la persona). Medir la minipausa con `pausas_audio.py` aunque sea corta (≥50 ms): si el detector no la ve, bajar el umbral en ese punto antes de unir los tramos. (Leandro 08-10: «JOACO-ad3: entre 0:12 y 0:18 es demasiado tiempo en b-roll (monótono), quita el ultimo b-roll · creo que tomaste como un único tramo 'Escuchá acá está todo lo que tendrías que tomar', cuando debería ser 'Escuchá' 'acá está todo lo que tendrías que tomar'»)

(08-10, Leandro, R4-ANG ad2: «un tramo finaliza o empieza en un punto o mini-pausa, ¿entendemos eso?» · «"y lo aceptaste. El problema es" debe dividirse también») (1) Borde de tramo = PUNTO o MINIPAUSA real que separa ideas (≥ ~80 ms tras coma/punto); un bache de 50-60 ms entre palabras pegadas («costo, el | pitido», «Por eso | te damos») NO es borde. (2) En el PUNTO cambia algo SIEMPRE: la oración siguiente no puede seguir con el mismo recurso y el mismo plano (Gonza solo → split/full; full → otro clip o Gonza; split → otro clip o Gonza). Ejemplo corregido: «que te acostumbres, que convivas con eso y lo aceptaste.» = split (hombre resignado, cubre hasta el punto) · «El problema es que resignarte también tiene un costo,» = Gonza. Dentro de UNA oración con varias minipausas sigue la regla del 07-10 (≥2 de sus tramos comparten algo). Gate pendiente: `plan_broll.py` rojo «ORACIÓN SIN CAMBIO». (Leandro 08-10: «un tramo finaliza o empieza en un punto o mini-pausa · "y lo aceptaste. El problema es" debe dividirse también»)

## Criterio por tipo de frase (07-10)

Leandro marcó en la auditoría de R4-MADRE (página de feedback, `analisis/auditoria-broll/`) qué clip pide cada TIPO de frase. Herramienta: `python scripts/banco/elegir_broll.py "<frase>" [--oracion …] [--sexo M --edad 60] [--sin-persona] [--ledger <proy>]` → 3 clips o «SIN B-ROLL»; la tabla `INTENCIONES` del script suma puntaje por carpeta/palabras y le pasa el CRITERIO a Gemma en el rerank.
- **«debajo/abajo de la lengua», «sublingual»** → SÓLO `sublingual/3d/` (gotas que se absorben; la pipeta en la boca nunca en UGC). «Es la única y mejor oportunidad para poner un clip sublingual» (ad3 8,83: se había puesto un 3D de cerebro).
- **SÍNTOMA** («no escucha lo que le dicen», «no oye») → una persona VIVIÉNDOLO (se toca el oído, se esfuerza por oír). La cena familiar sola no cuenta el síntoma (ad1 10,23).
- **RESULTADO / PROGRESO** («baja la intensidad», «dormís mejor», «con las semanas») → clip de TRANSFORMACIÓN en el MISMO plano: empieza con el síntoma (p. ej. ondas rojas alrededor de la cabeza) y termina aliviado. Una pareja ya dormida desde el primer cuadro no lo cuenta (ad2 22,47). Si el banco no lo tiene, es candidato a GENERAR.
- **NEGACIÓN** («sin cafeína, sin azúcar») → el componente en 3D (la molécula) o el BENEFICIO en el organismo; nunca el objeto negado (la taza de café de ad3 10,23 «está bien, pero sería mejor…»).
- **INGREDIENTES** («b12, vitamina c y selenio») → el clip de ESE ingrediente; frascos genéricos de suplementos no (ad2 20,02 «prefiero que sea otro»). PLANTAS (ginkgo, melisa) → sólo clip REAL; VITAMINAS y minerales → vale el 3D del compuesto («poner un b-roll 3d sobre un compuesto químico», ad3 10,03). Con un subtítulo grande de la lista, la atención se la lleva el texto y el b-roll importa menos (ad3 25,52).
- **Prueba social con número** («más de 5000 personas») → la carga el subtítulo y la persona; el fondo no comunica y no importa mucho (ad1 26,37). Nunca un lugar ajeno.
- **Frase LARGA** → un 2.º clip consecutivo (ad3 32,47 «si la frase es muy larga, añadir otro clip»; ya vale el tope ~2,5 s por clip sobre a-roll). (Leandro 07-10: «auditoría R4-MADRE: «prefiero un clip sublingual, es la única y mejor oportunidad» · «persona que no escucha/se toca el oído» · «persona con zumbido fuerte y luego se mejora, todo en el mismo clip» · «el componente químico de la cafeína o algo que transmita impacto de bienestar» · «si la frase es muy larga, añadir otro clip»»)

Segunda tanda de la auditoría R4 (07-10, 105 marcadas: 90 pegan, 7 no):
- **Clips SEGUIDOS cuentan cosas distintas** (ad3 31,74: dos «persona sentada en el living con bienestar» seguidas; ad6 26,90: «demasiados clips de persona con Mentra en mano consecutivos»). `elegir_broll.py --anterior <clip>` baja a los parecidos (misma carpeta, mismas palabras) y se lo dice a Gemma.
- **Lo que la ORACIÓN cuenta, no la palabra suelta** (ad5 6,83 «probablemente te diga bien»: la madre NO está bien y se lo oculta al hijo → una mujer con el pitido sin resolver; salió una mujer paseando tranquila). Pasar `--oracion` siempre.
- **«Le dijeron que se acostumbre, y se acostumbró a no decirlo»** (ad5 10,63): una mujer quieta en el patio «no comunica de manera clara» → clip que lo cuente claro o sin b-roll.
- **Característica del producto** («sin gluten y sin estimulantes», ad3 12,10) → componente 3D, beneficio, algo natural o el PRODUCTO mismo. **Beneficio de uso** («sin que tengas que acordarte», SUSC ad4 18,63) → frasco o sublingual; un celular es «poco atractivo».
- **Lista de ingredientes con subtítulo grande** (ad3 25,52): la atención se la lleva el subtítulo; el b-roll importa menos.
- **Clip feo** → fuera del banco: `r69-ad1_woman-laughs-and-man-nods` movido a `_DESCARTADOS/otros/varios/` (ad3 33,62). `elegir_broll` ignora lo que ya no existe en disco.
- Si el b-roll de fondo no se ve detrás del founder (ad3 21,57; ad5 4,00) → founder en PIP esquina achicado DESDE EL INICIO del b-roll (regla FOUNDER del mismo día). (Leandro 07-10: «auditoría R4: «van 2 clips seguidos parecidos… al poner clips consecutivos deben intentar comunicar algo un poco distinto» · «demasiados clips b-roll de persona con mentra en mano consecutivos» · «la oración cuenta otra cosa: la madre no está bien pero se lo oculta al hijo» · «poco atractivo. poner clip de frasco, o sublingual» · «este clip está feo visualmente, quitalo del banco»»)

Misma comunicación = iguales (Leandro 07-10, SUSC ad3): «pusiste 3 b-rolls de persona con frasco en mano, y no debe haber 2 iguales consecutivos (los últimos 2 de esos 3 son hablando a cámara, por lo tanto iguales en su comunicación son lo mismo)». Dos clips seguidos se comparan por lo que COMUNICAN (sujeto + acción + mirada), no por el archivo: persona con frasco mirando a cámara + otra persona con frasco mirando a cámara = el mismo clip. Ante una racha de un mismo tipo, cortarla con un clip que cuente otra parte de la frase. Vocabulario: «corte bug» = falla de IMAGEN en un corte (salto, cuadro repetido o corrido, parpadeo, a-roll/b-roll que asoma), no de audio (Leandro 07-10: «hasta ahora los cortes bug que nombro son sólo imagen»). (Leandro 07-10: «pusiste 3 b-rolls de persona con frasco en mano, y no debe haber 2 iguales consecutivos (los últimos 2 de esos 3 son hablando a cámara, por lo tanto iguales en su comunicación son lo mismo) · hasta ahora los cortes bug que nombro son solo imagen»)

Mención del pitido (Leandro 07-10): «primera o segunda vez que nombre 'pitido/zumbido' en el oído y tienes planeado poner un b-roll, poner clip de pitido 3d render o persona sufriendo el pitido. dije solo si tienes planeado porque muchas veces no pones un b-roll instantáneamente la primer mención de pitido/zumbido y eso está perfecto». En la 1.ª o la 2.ª frase que nombra el pitido/zumbido/tinnitus/silbido, SI esa frase ya lleva b-roll, el clip es uno de dos: (a) 3D render del oído con el pitido (ondas, oído interno irritado; banco `oido/*`), o (b) una persona sufriéndolo (se toca o se tapa el oído, gesto de molestia; respeta el género del avatar si es UGC). No obliga a agregar un b-roll donde no lo había. A partir de la 3.ª mención rige el criterio general. Cuenta como «síntoma → la persona viviéndolo» del mismo día. (Leandro 07-10: «primera o segunda vez que nombre 'pitido/zumbido' en el oído y tienes planeado poner un b-roll, poner clip de pitido 3d render o persona sufriendo el pitido. dije solo si tienes planeado porque muchas veces no pones un b-roll instantáneamente la primer mención de pitido/zumbido y eso está perfecto.»)

(08-10, Leandro: «añadir 3d zumbido al menos una vez por video») Cada video con b-roll lleva como mínimo UN clip 3D DIGITAL REPRESENTATION del zumbido en el oído (carpetas `pitido/`, `oido/*`, `*/3d` con descripción de oído/ondas/pitido/vibración; sin persona), sobre una frase que nombra el zumbido/pitido/tinnitus — de preferencia la 1.ª o 2.ª mención (regla del 07-10: si ahí va b-roll, es el pitido). Una persona sufriéndolo NO reemplaza al 3D: puede ir además. Gate: `plan_broll.py` (rojo «SIN 3D ZUMBIDO»). (Leandro 08-10: «añadir 3d zumbido al menos una vez por video»)

(08-10, Leandro: «dentro de la carpeta pitido del banco de Mentra, puse una carpeta llamada firstpitido que son las que más impacto tienen a la hora de referir/transmitir el pitido») La carpeta `BANCO CLIPS MENTRA LABS/pitido/first pitido/` (con espacio; 28 clips el 08-10, incl. `ugc/`) es la selección de Leandro de los clips que MEJOR transmiten el pitido: renders 3D del oído/cabeza/cerebro con ondas o resplandor y personas que lo sufren. Cuando una frase nombra pitido/zumbido/tinnitus y lleva b-roll, el clip sale SIEMPRE de ahí (uno no usado en el video ni entre seguidos); recién si se agotaron, del resto del banco — 2.ª corrección del mismo día: «firstpitido, son los primeros que deben elegirse al referirse al pitido/zumbido»: `elegir_broll.py` ofrece SÓLO los de la carpeta (el rerank de Gemma elige entre ellos) y `plan_broll.py` marca rojo `PITIDO_FIRST` (declarable) todo b-roll de esas frases que venga de afuera mientras quede uno libre. Los 3 con texto en la imagen (`3am-insomnio` reloj «3:00», `NEW21_…` «flush», `r68-ad6_…` rótulos c4-c7) también valen: curados por Leandro, van después de los limpios (×0,85). 3 clips se MOVIERON (no copiaron) desde `pitido/ugc/` (`r68-ad1_orange-light-pulsing-in-ear`, `r68-ad6_sound-waves-pulse-from-ear`, `adulto__r64-c7_hombre-overlay`): un plan viejo con esa ruta se resuelve con `first_pitido.resolver()` (lo hace `plan_broll`). Vale para la 1.ª/2.ª mención del pitido y para el clip 3D del zumbido obligatorio de todo video con b-roll. Los archivos son COPIAS de clips de `oido/…` y `pitido/…` (23 idénticos, 4 re-exportados con el mismo nombre, `3am-insomnio` nuevo): `scripts/banco/first_pitido.py` les copia la ficha del índice del original (`_alias_de`) y el original deja de ofrecerse (el mismo clip no aparece dos veces; el ledger los cuenta como el mismo por nombre). Lo que Leandro agregue a la carpeta se toma solo en `elegir_broll.py`; para los demás lectores del índice (banco_para_doc, clip_info) correr `python scripts/banco/first_pitido.py --aplicar`, y un clip sin original del mismo nombre se indexa con `indexar_gemma_local.py --solo`. `elegir_broll.py`: intención PITIDO (peso 12, la carpeta exenta del filtro de «noche», el 3D oscuro no es noche). `plan_broll.py`: rojo `PITIDO_FIRST` (ver arriba). (Leandro 08-10: «dentro de la carpeta pitido del banco de Mentra, puse una carpeta llamada firstpitido que son las que más impacto tienen a la hora de referir/transmitir el pitido»)

## Tope de 3 s por clip (Leandro 07-10, regla fundamental)

Leandro 07-10: «UN CLIP B-ROLL NO DEBE DURAR MÁS DE 3 SEGS EN PANTALLA. REGLA FUNDAMENTAL SIEMPRE.» Pisa el «ningún clip de b-roll > 4 s» del 04-10 (donde este archivo o un script diga 4 s de tope de b-roll, vale 3,0). Cuenta: b-roll a pantalla completa, cutaway, cada plano de una pantalla dividida, fondo de pantalla verde/croma PIP, VO sobre b-roll y slideshow. No cuenta: la ENDCARD. Si el tramo pide más de 3 s → se agrega otro clip (del banco o generado) con el cambio en una minipausa o en un fin de oración —nunca entre dos palabras dichas de corrido (Leandro 08-10: el cambio b-roll→b-roll comparte la regla de bordes)—; nunca se estira. Los topes más estrictos siguen: ~2,5 s por clip sobre a-roll (06-10) y 2,5 s en rehook. Gate NO declarable en `cierre_pieza.py`. (Leandro 07-10: «UN CLIP B-ROLL NO DEBE DURAR MÁS DE 3SEGS EN PANTALLA. REGLA FUNDAMENTAL SIEMPRE.»)

(08-10, Leandro: «el clip b-roll de persona caminando hacia adelante como el de R70-ad1 segundo 0:15 no debe de durar más de 2 segundos, esto ya que es muy monótono, no pasa mucho. esto para siempre con este tipo de clips b-roll») Un clip de b-roll cuyo contenido es una PERSONA CAMINANDO (hacia cámara, alejándose, por un parque/pasillo/sendero) dura como MÁXIMO 2,0 s en pantalla — es más estricto que el tope general de 3 s porque en el clip no pasa nada nuevo. Si el tramo pide más, el resto lo cubre otro clip que cuente otra cosa. Detección (`scripts/comun/tope_broll.py::es_caminando`): el nombre del clip contiene «walk»/«camin»/«strol», o la descripción del índice Gemini del banco dice «camina…» en su sujeto principal (lo que va antes de «mientras»; «…árbol… mientras dos personas caminan al fondo» NO cuenta). En el banco hoy son 14 clips (p. ej. `alivio/ugc/r70-ad1_man-walking-toward-camera-smiling`, `r71-ad1/ad3_man-walking-toward-camera`, `Woman_feeling_good_*`, `adulto__Man_walking_in_park_*`). Gates: `plan_broll.py` (rojo `TOPE_CAMINANDO`), `slideshow_sin_voz.py` (corta antes de renderizar, salvo `--solo`), `armar_storyboard.py` (aviso ⛔ por beat), `broll_vs_reglas.py` en el cierre (NO declarable). Medido: R70-ad1 P05 4,00 s. (Leandro 08-10: «el clip b-roll de persona caminando hacia adelante como el de R70-ad1 segundo 0:15 no debe de durar más de 2 segundos, esto ya que es muy monótono, no pasa mucho. esto para siempre con este tipo de clips b-roll»)

## Plan de b-roll del COORDINADOR (FOUNDER con cutaways; Leandro 07-10, mejora 1 aprobada)

Medido 07-10 (R4-ÁNGULOS «single»): ~90 min por pieza cuando el agente `editor` elegía los b-rolls (buscar, leer descripciones, re-chequear reglas, rehacer); los bordes salieron en plena voz (A1 9 · A3 10 · A4 7, `tramos_minipausa`). Desde ahora **el plan lo arma Opus ANTES de lanzar al agente** y el agente no elige clips: aplica, arma y verifica; si un gate rechaza un clip, cambia ESE y lo dice en su informe.

1. Build hecho (FASE A: `edit/timeline.json`). `python scripts/banco/plan_broll.py <proy> <pieza> --tramos` → el habla partida en sus BORDES (minipausa ≥ 50 ms · corte de toma · fin de oración) con marcas PITIDO 1.ª/2.ª · VÍA · TENSIÓN.
2. Candidatos: `plan_broll.py <proy> <pieza> --libres <carpeta>` (no usados en el proyecto ni en los proyectos que nombra la cabecera de su `_BROLL-USADOS.md`; SIN/CON persona; avisa nombres no-ASCII) + `elegir_broll.py` / `clip_info.py --buscar` (⚠ estos NO miran el ledger). Descripción dudosa («fondo neutro», «fondo de madera») → `leer_frames.py <cuadro.jpg> --pregunta` (Gemini) antes de elegir.
3. `<pieza>/_PLAN-BROLL.json`: cada cutaway con `texto` (las palabras EXACTAS del transcript que cubre, como las escribió Whisper), `clip`, `in`, `persona`, `pos`, `por_que`; `declarado` sólo para códigos declarables (USADO por clip, SIN_PERSONA, SIN_SUBLINGUAL, PITIDO, ULTIMO_NO_FRASCO, GONZA_5S). Tope 3 s, borde en plena voz, endcard, solape, repetido: NO declarables.
4. `plan_broll.py <proy> <pieza>` valida (0 rojos) → `--aplicar` escribe `edit/split.json` (planos `full`, backup), la ficha § PLAN DE B-ROLL y las filas de `_BROLL-USADOS.md` de la pieza → el agente corre `editar.py <proy> <pieza> --desde build` + cierre. Si el build cambia, `--aplicar` otra vez (ancla al TEXTO, no a segundos).

Criterios que el validador no puede juzgar y quedan en Opus: dos seguidos que cuentan lo mismo (los avisa), tensión (la avisa por regex), lo que cuenta la ORACIÓN. Banco al 08-10: **0 sublinguales 3D libres** → se repite uno declarado (entre videos se permite, uno por origen, 04-10).

## Sublingual obligatorio (Leandro 07-10)

Leandro 07-10: «regla dura de edición/suggest b-roll: videos Mentra con 4 o más b-rolls, 1 clip sublingual». Cuenta como b-roll todo clip a pantalla completa, cutaway, plano de un split o fondo de pantalla verde (la endcard no). Con 4 o más, uno es un clip SUBLINGUAL del banco (`sublingual/`, p. ej. `sublingual/3d`, `the_drops_absorb_und_*`): las gotas bajo la lengua / absorción a la sangre en 3D. Dónde: la frase de la vía o la absorción («debajo de la lengua» ya lo exigía, 07-10); si el guión no la dice, la del producto o el mecanismo. Uno solo (no se repite en el video); ≤ 3,0 s como todo b-roll; cuenta dentro del ≥ 70 % sin persona. Se suma a «la pipeta nunca entra a la boca: corte al 3D sublingual» (27-09). (Leandro 07-10: «regla dura de edición/suggest b-roll: videos Mentra con 4 o más b-rolls, 1 clip sublingual.»)

(08-10, Leandro: «pon otro clip sublingual disponible, no ugc») En una tanda, cada video lleva un sublingual DISTINTO, 3D DIGITAL REPRESENTATION, sin persona (nunca UGC ni el `r67-c1_woman-lowering-sublingual-dropper`). Candidatos verificados 08-10: `sublingual/3d/r64-c7_gota-sublingual`, `Droplet_dissolving_under_tongue_202608132131_2_2` y `_3`, `Pink_drop_sinking_into_vessels_202608260010_2`, `r64-c4_gota-bajo-la-lengua-sube-al-oido`, `r64-c4_viaje-lengua-vaso-coclea`, `r70-ad5_pink-drops-soaking-under-tongue`, `sublingual/the_drops_absorb_und_1783638239184` y `…557778`; `NEW34`/`NEW38` sin descripción (verificar con `leer_frames --local`). `plan_broll.py --libres` dice «0 libres» porque cuenta el ledger de TODOS los founders: entre videos SÍ se puede repetir (1 por video de origen), así que «libre» ≠ «disponible»: elegir el menos usado DENTRO de la tanda. No se generan sublinguales nuevos por esto. (Leandro 08-10: «pon otro clip sublingual disponible, no ugc»)
