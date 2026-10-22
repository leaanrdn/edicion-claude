# TAXONOMÍA DE CREATIVOS — base + condimentos

> **Por qué existe este doc.** Veníamos llamando "formato" a cosas que en realidad son
> combinaciones (un creativo es **multi-formato**: "dualcast" + "podcast" + "complicidad" son 3
> capas distintas, no un formato monolítico). Un creativo NO es *un* formato: es **una base
> (vehículo) + N condimentos** que se apilan. Pensarlo así evita duplicar nombres, permite
> recombinar de verdad en las renovaciones y aísla variables (cambiás un condimento por vez).

---

## 1) BASE (vehículo) — cómo se entrega/filma. **Uno por creativo.**

| Base | Qué es | Skill / cómo se arma |
|------|--------|----------------------|
| **UGC talking-head** | 1 persona a cámara (iphone shot), habla de corrido | `/ugc-avatar-prompts` → `/ugc-aroll-ad` |
| **Dualcast** | Q&A: voz en off (no-lipsync) + avatar (perfect lipsync) | `/ugc-dualcast` |
| **Vox-pop** | entrevistador (VO) + **N entrevistados** que rotan, misma pregunta por ronda, convergen | bloques tipo AD3 · `/ugc-aroll-ad` (keep_internal) |
| **Animado** | clips IA con VO (3D/2D/Pixar) | `/3d-animated-prompts` · `/2d-cream-prompts` · `/animado-doctor-pip` |
| **Faceless** | sin voz (o casi); el mensaje lo llevan **texto + música** (antes/después) | [[faceless-antes-despues]] |

> **MOLDE (corrección 2026-08-01):** **una pregunta por ronda y responden las TRES** — 3 rondas ×
> 3 personas = **9 bloques**. La pregunta de apertura va **abierta** (que produzca tres respuestas
> distintas), nunca cerrada de sí/no. Y **el vox-pop NO lleva CTA**: cierra con la **recomendación
> de las tres**, escalando *el activo* (A) → *el formato* (B) → *la marca* (C). Lo verifica
> `qa_tanda.py`: si un vox-pop trae bloque `[OFERTA]`, sale en rojo.
>
> **"Vox-pop" = nombre corto oficial** del formato *entrevista casual con múltiples entrevistados*
> (roving interviewer con el **micrófono lavalier EN MANO del entrevistador off-camera** — NUNCA en el
> entrevistado —, misma pregunta por ronda, 3+ personas que convergen sin coordinarse = prueba social
> fuerte). Tag de archivo: `voxpop`. Descriptor largo: "entrevista casual multi-persona / convergencia".

---

## 2) CONDIMENTOS (modificadores que se apilan sobre la base)

Se combinan libremente. En una renovación, **recombinás condimentos** para sacar variantes sin
repetir el creativo entero.

**a) Escenario / ambiente** — dónde ocurre
`consultorio` · `casa / cocina` · `living` · `evento / charla` · `jornada de profesionales` ·
`calle` · `set de podcast`

**b) Prop / recurso físico** — objeto que estructura la toma
`póster de fondo` · **`pizarra (SIEMPRE detrás de la presentadora, nunca al lado)`** ·
`micrófono lavalier (en mano del entrevistador off-camera, NUNCA en el entrevistado)` · `micrófono de mano` · `unboxing (paquete que se abre)` · `gotero en mano`

**c) Enfoque de cuerpo** — el ángulo con que se argumenta el cuerpo del guión
`autoridad` · `testimonial 1ª persona` · `sinceridad / anti-humo` · `escasez / stock (retargeting)` ·
`listicle "5 cosas"` · `enfoque negativo` · `convergencia (prueba social múltiple)` · `unboxing (me llegó algo)`

**c.bis) TIPO DE COMUNICACIÓN — es la MITAD DEL ÁNGULO** (Leandro, 2026-08-13: *«tipo de
comunicación es lo mismo que ángulo»*). El ángulo son **dos mitades**: el **argumento** (*qué se
afirma*) y el **tipo de comunicación** (*quién lo dice y desde dónde*). La misma frase en boca de
un otorrino o de un vecino son **dos ángulos distintos**, y **es la mitad que Meta lee**.
`autoridad médica` · `par que ya lo probó` · `respuesta a comentario` · `divulgador sin bata` ·
`voz sin cuerpo (faceless)` · `marca que se protege` · `personaje / mecanismo hablando` ·
`simulación en 3ª persona` · `urgencia sin argumento`
→ La columna **Ángulo** de la Matriz se escribe **`<tipo de comunicación> · <argumento>`**, y el
reparto se mira como el de bases: **si un tipo se lleva más de la mitad de la tanda, está plano**.
Medido en R41: **6 de 10 son «autoridad médica»** con diez argumentos distintos. Catálogo y el
caso completo en `guiones/banco-angulos.md`.

**d) Hook (arquetipo de gancho)** — ver [[hooks-meta-ads-10]] (10 arquetipos)
`alusión directa` · `confirma en vivo` · `convergencia` · `inversión equivocada` · `escasez` ·
`advertencia` · `sincericidio` · `conversacional / complicidad` · `no creía (escéptica)` · `¿sabías que?`

---

## 3) R26 LUNES descompuesto (para ver la realidad multi-formato)

| # | Base | Condimentos |
|---|------|-------------|
| 1 | Dualcast | consultorio · póster detrás · autoridad · hook: alusión directa |
| 2 | Dualcast | evento · mic de mano · público-responde-al-host · hook: confirma en vivo |
| 3 | **Vox-pop** | jornada de profesionales · lavalier en mano del entrevistador · convergencia (3 voces) · hook: convergencia |
| 4 | UGC talking-head | casa · unboxing · hook: inversión equivocada ("me llegó algo") |
| 5 | UGC talking-head | cocina · escasez/stock · retargeting · hook: escasez |
| 6 | UGC talking-head | consultorio · listicle "5 cosas" · enfoque negativo · hook: advertencia |
| 7 | UGC talking-head | living · testimonial 1ª persona · hook: sincericidio |
| 8 | Dualcast | set de podcast · conversacional/complicidad · hook: complicidad |
| 9 | UGC talking-head | living · sinceridad/anti-humo · hook: no creía |
| 10 | UGC talking-head | pizarra (detrás) · autoridad · hook: ¿sabías que? |

**Se ve claro:** `Dualcast` = base de 3 creativos (1, 2, 8) con condimentos distintos; `UGC
talking-head` = base de 6 (4,5,6,7,9,10). Lo que antes llamábamos "10 formatos" son en realidad
**2 bases principales + una matriz de condimentos**.

---

## 4) Naming de archivos (sin cambios, pero re-entendido)

`mentra_<base-condimento>_r26-cN_<publico>.mp4` — el slot de "formato" = **base + condimento
principal** (`dualcast-podcast`, `ugc-stock`, `voxpop`, `pizarra`, `unboxing`, `testimonial`,
`5cosas`, `ugc-sinceridad`). Sigue igual; ahora se lee como base+condimento, no como "un formato".

## 5) Cómo usar esto en una renovación
1. Elegí **públicos + hooks** del día.
2. Para cada creativo, elegí **1 base** y **apilá condimentos** (escenario + prop + enfoque + hook).
3. Regla de diversificación ([[diversificacion-matriz-formula]]): los del **mismo base** no comparten
   condimentos; el reuso de HOOK/CUERPO va **cross-base** (aísla variables).

---

## 6) NORMA DE VARIEDAD — obligatoria, y se mide

> **Por qué está acá.** Este doc existía y aun así las cinco tandas de la semana salieron con
> **7-8 talking-head de 10-12 piezas**, sin un solo vox-pop ni animado. La taxonomía describía los
> ejes pero nada obligaba a recorrerlos: el brief da públicos, y elegir el formato "según la persona"
> siempre devuelve *alguien hablando a cámara en su casa*. La variedad no se deduce del público —
> **se decide antes y se verifica**.

**La norma, para una tanda de N piezas:**

| # | Regla | Con N=10-12 |
|---|-------|-------------|
| 1 | **Ninguna base más de ⌈N/3⌉ piezas** | máximo **4** talking-head |
| 2 | **Mínimo 3 bases distintas** | de las 5 del catálogo |
| 3 | **Al menos 1 pieza no-talking-head cada 4** | mínimo **3** |
| 4 | **Cada creativo difiere de CADA otro en ≥2 de 4 ejes** (base · escenario · prop · enfoque) | cero pares gemelos |
| 5 | **Sin dos consecutivos** con la misma base **y** el mismo escenario | — |

**Se verifica con `variedad.py`** (raíz de EdicionClaude), que lee la tabla *Matriz del día* del `.md`
y sale con código 1 si no cumple — igual que `fonemas.py`:

```
python variedad.py --md guiones/<tanda>.md
```

**Correrlo ANTES de escribir los bloques**, junto con `fonemas.py`. Si la matriz no pasa, se cambia la
matriz — no se sigue de largo. Las bases desaprovechadas (**vox-pop** y **animado**) son las primeras
candidatas cuando el contador de talking-head llega al tope.

Relacionado: [[formatos-catalogo]] · [[hooks-meta-ads-10]] · [[diversificacion-matriz-formula]] ·
[[faceless-antes-despues]] · SISTEMA.md.

---

## 7) EL EJE QUE FALTABA: **DINÁMICA** — y la regla madre de renovación

> **Pedido directo de Leandro (2026-08-01):** *"Es obligatorio que cada renovación tenga un
> FORMATO distinto (hook + ángulo). Entiendo que formato también abarca lo visual, pero muchos de
> los ads son UGC, entonces deben ser distintos en **dinámica / ángulo**: no es lo mismo un
> profesional haciendo un '5 razones…' que un profesional haciendo un QA dualcast con póster atrás."*

**El problema que resuelve.** Base + condimentos no alcanzaba: dos piezas podían tener la misma
base (talking-head), el mismo enfoque (autoridad) y el mismo prop (póster) y contar como
"distintas" por cambiar de escenario. Lo que las hace distintas de verdad es **cómo avanza el
discurso**. Eso es la DINÁMICA, y va **explícita en la Matriz del día**.

### ⚠ VOCABULARIO (Leandro, 2026-08-12) — «conceptos», no «formatos»

A **dualcast · vox-pop · unboxing · animado-personaje** ya no se les dice «formatos»: son
**conceptos** (o **dinámicas**). Y hay dos palabras que veníamos usando como si fueran una:

| | qué es |
|---|---|
| **dualcast** | la participación de una **segunda persona EN UN BLOQUE**. Es una propiedad del **bloque**, no del creativo. |
| **QA-DUALCAST** | el **concepto**: la persona **detrás de cámara** (voz en off) **pregunta**, y la que está **en encuadre** responde. |

**La voz en off NO está en todos los bloques**, y **no hay porcentaje**: se probó con 35-40 % y no
existe por ninguna medida (medido sobre los cuatro QA-DUALCAST de los 18 videos de referencia —
v04, v09, v10, v11: por turnos da 80-100 %, por palabras 9 %, por bloques de 3/8 a 6/9).

**Lo que se replica al calcar es la UBICACIÓN**: la voz en off entra en los mismos bloques del arco
en que entra en el video base.

| winner | participaciones | dónde |
|---|---|---|
| **v11** | 5 | HOOK · audífonos · empeorar · caro · recomendás |
| **v10** | 6 | HOOK · qué · cómo · audífonos · caro · recomendás |
| **v09** | 3 | HOOK · por qué lo genera · no me resigno |
| **v04** | 5 | |

Dos invariantes que valen en los cuatro, y que `armar_bloques.py` corta:

- ✅ **El PRIMER bloque lleva voz en off.** El concepto se establece en el hook: si la pieza abre
  con el avatar solo, la segunda voz entra después como un error de montaje.
- ✅ **El ÚLTIMO bloque va SIN voz en off.** El CTA lo cierra el avatar solo; la última pregunta
  cae 7-10 s antes del final y sirve para *preparar* el cierre.

Y la pregunta es **cortísima**: 1-7 palabras, media 4, ~9 % del texto de la pieza. El de atrás de
cámara **pregunta**, no afirma. Detalle en [[dualcast-no-todo-vo]].

### ⚠ «Q&A» NO ES UNA COSA: son CUATRO DUEÑOS DE LA PREGUNTA (medido 2026-08-13)

Veníamos usando «Q&A» para todo lo que tuviera un signo de pregunta. Medido sobre los **18
winners** (`estructura_winner.py`) y los **11 de competencia** (`ANALISIS DRIVE 0208`), lo que
separa un formato de otro **no es cuántas preguntas hay, es DE QUIÉN es la pregunta**:

| # | Dueño de la pregunta | Quién responde | Cuántas | Piezas |
|---|---|---|---|---|
| 1 | **la 2ª voz fuera de cuadro** → **QA-DUALCAST** | el de encuadre | **a lo largo (3-6)** | v04 · v09 · v10 · v11 |
| 2 | **el mismo que habla** → **RETÓRICA** | se responde solo | **una** | v15 · v06 |
| 3 | **el espectador**, invitado a contestar → **CUESTIONARIO** | nadie: se autodiagnostica | **ráfaga (5)** | A01 |
| 4 | **un tercero en los comentarios** → **COMENTARIO** | el de cuadro, y el video ENTERO es la respuesta | **una (o cero)** | A04 · A05 · A07 |

**Por qué importa la distinción y no es semántica:**

- **Una pregunta en el hook NO hace un dualcast.** v15 y v06 preguntan una vez y nadie contesta
  desde fuera de cuadro: son talking-head con hook interrogativo. Cuestan **1 imagen y una voz**;
  un dualcast cuesta la voz en off + la coreografía de turnos.
- **En el COMENTARIO la pregunta encuadra la pieza entera**, no la abre. Por eso A05 funciona: la
  objeción del comentario (*«¿da nervios, insomnio, efecto rebote?»*) **se convierte en la
  estructura de la lista**. En la retórica la pregunta se gasta en el primer segundo.
- **El comentario no obliga a que haya pregunta:** A07 tiene la card y **cero** signos de
  interrogación — el comentario va en **estilo indirecto** (*«acá me preguntan **si** todavía hay
  stock»*), que gramaticalmente es una afirmación.
- **Los tres arrancan igual: «me preguntan…»**. Ese es el marcador del formato.

**Dónde caen las preguntas en los QA-DUALCAST** (% del video):

| pieza | n | posiciones |
|---|---|---|
| v10 | 6 | 0 · 7 · 8 · 23 · **71 · 87** |
| v04 | 5 | 0 · 13 · 25 · **74 · 87** |
| v11 | 4 | 21 · 33 · **72 · 88** |
| v09 | 3 | 0 · 30 · **77** |

Un **racimo en el primer tercio + un PAR entre 71 % y 88 %**, y ese par es casi el mismo texto en
los tres de cabina: *«¿Y caro?»* + *«¿Vos lo recomendás?»*. **Ninguna pregunta cae en el último
12 %** — confirma por medición la invariante de arriba: el CTA lo cierra el avatar solo.

### EL COMENTARIO DE IG/TIKTOK ES UNA **CAPA**, NO UN FORMATO

Se apila encima de cualquiera de los cuatro, y **A01 lleva dos capas a la vez** (card de
comentario **+** cuestionario). En los 18 winners **hay uno solo: v04** — verificado **por frame**
a 0,2 · 1,5 · 2,0 s, porque **11 de 18 fichas están verificadas solo por transcript** y un overlay
es puramente visual: el transcript no puede verlo.

**La ficha de producción, medida sobre v04:**

- Card blanca redondeada **abajo-izquierda, sobre el torso** — no tapa la cara.
- Texto: *«¿Doc, se puede parar el pitido o tengo que aceptarlo nomás?»* + **«Respondiendo a
  @Dr.SaludOnline»**.
- **Dura 2,7 s** (a 2,6 s está, a 2,8 s ya no) contra **3,1 s de la pregunta hablada**: la card
  **vive mientras se pregunta y se va justo antes de que arranque la respuesta** (3,4 s). No es un
  tiempo decorativo, está pegada al turno de habla.
- **El texto de la card NO es el hablado.** Card: *«se puede parar … o tengo que aceptarlo»*; voz:
  *«el pitido se puede frenar o me tengo que resignar»*. Misma pregunta, palabras distintas — los
  dos canales dicen lo mismo sin repetirse literal (ver `TEXTO-EN-PANTALLA.md` y el eje
  **dicho vs. cartel** de `guiones/banco-hooks-virales.md` §1.bis).

⚠ **MENTRA SÍ LA USÓ: el v04 es una pieza de la cuenta.** Corregido el 2026-08-13 — antes acá
decía «Mentra nunca usó esto», que es una frase copiada del análisis de competencia del **02-08**,
escrito **antes** de que existiera el corpus de los 18 winners (llegó el ~12-08). Era cierta
entonces y quedó vieja, y se repitió teniendo la medición que la desmiente delante.

**Lo que sí es cierto es la SUBUTILIZACIÓN, y sigue siendo grande:**

| | con capa comentario |
|---|---|
| **Mentra** (18 winners) | **1 — v04** (5 %) |
| **competencia** (11 piezas) | **4 — A01 A04 A05 A07** (36 %) |

Barrido completo: además de los primeros 2 s, se muestrearon **30 %, 55 % y 80 %** de las 18 y no
hay ninguna otra card — **la del v04 vive solo en los primeros 2,7 s**, que es coherente con que
sea un dispositivo de apertura. Herramienta: `pegar_comentario.py` (detecta la cara para no
taparla; `--desde` / `--hasta` para la ventana).

⚠ **Lo que sigue sin usarse de verdad es el CUESTIONARIO (tipo 3)**: ninguno de los 18 le hace una
ráfaga de preguntas al espectador.

### Catálogo de DINÁMICAS (una por creativo)

| Dinámica | Cómo avanza el discurso | Marcador en la matriz |
|---|---|---|
| **ENUMERATIVA** | lista numerada, con cartel de título | `enumerativa` · `5 cosas` · `N razones` |
| **CRONOLÓGICA** | línea de tiempo (semana 1→4, día 1→30) | `cronologica` · `4 semanas` · `30 dias` |
| **Q&A** (= **QA-DUALCAST** cuando el que pregunta está fuera de cuadro) | la voz en off pregunta, el de encuadre responde. ⚠ **«Q&A» son CUATRO cosas según de quién sea la pregunta — ver el bloque de arriba antes de etiquetar** | `qa` · `qa-dualcast` · `dualcast` |
| **RETÓRICA** | el que habla pregunta y se responde solo; una vez, como gancho | `retorica` · `hook-pregunta` |
| **CUESTIONARIO** | le pregunta al ESPECTADOR, que se autodiagnostica en vivo (nunca usada) | `cuestionario` · `autodiagnostico` |
| **COMENTARIO** | la pregunta es de un tercero y el video entero es la respuesta (nunca usada) | `comentario` · `respuesta-a-comentario` |
| **DEMOSTRATIVA** | se dibuja/se muestra mientras se explica | `demostrativa` · `pizarra` · `pizarron` |
| **MONO-TEMA** | un solo objeto de estudio de punta a punta | `mono-activo` · `mono-tema` |
| **COMPARATIVA** | esto vs. aquello | `comparativa` · `vs` |
| **CONFESIONAL** | primera persona, de corrido | `confesional` · `testimonial` |
| **DESPIECE** | un ítem de un listicle ganador, solo | `despiece` |
| **CONVERGENCIA** | varias personas coinciden sin coordinarse | `convergencia` · `vox-pop` |
| **CHECKLIST** (alta 2026-08-14, R42-c2 ENTREGADO) | N ítems con un **prop que se va llenando** — un frasco rotulado por ítem y una pelotita que cae adentro cuando lo nombra; hook con loop sobre UN ítem; cámara fija, cero b-roll. Estructura propia bloque a bloque en memoria `formatos-checklist-y-tierlist` | `checklist` · `requisitos` · `tiene que tener` · `cinco frascos` · `jarrones` |
| **TIER LIST** (alta 2026-08-14, R42-c4) | ranking **S·A·B·C** en overlay que acumula; en la casa es **QA-DUALCAST**: la VO tira el ítem, el avatar juzga. Abre EN FRÍO, orden MEZCLADO con la mejor al final, veredicto primero + aforismo, remate jugado. Estructura propia ídem | `tier list` · `ranking` · `le puse nota` |

> ⚠ **CHECKLIST y TIER LIST enumeran las dos, y por eso hay que separarlas a mano.** Sin entrada
> propia caían las dos en ENUMERATIVA («cinco cosas» las traga) y salían gemelas entre sí, que es
> justo lo contrario de lo que son: una cuenta **requisitos del producto**, la otra ordena
> **conductas del que mira**. Y las dos comparten un riesgo: **enumeran, así que el prop tiene que
> cambiar con la enumeración** — una imagen por ítem, o el cuadro queda quieto y la lista sólo se
> oye (mismo motivo que la pizarra del v13, [[imagenes-cambio-minimo-o-total]]).
>
> ⛔ **El formato empuja a enumerar activos** —cinco frascos piden cinco nombres— y ahí choca de
> frente con la **regla 7/7**. Dos salidas: que los ítems sean **otra cosa** (R42-c4 rankea
> conductas), o **declararlo** con `LISTA DECLARADA: <motivo>` en la sección, que `qa_tanda` lee,
> deja pasar e imprime en cada corrida (R42-c2: Ginkgo · Melisa · Selenio, a pedido de Leandro).
> La fórmula se nombra como conjunto igual, una vez ([[cuerpo-no-enumera-los-activos]]).
>
> **El tier list se audita con OTRA vara que la pizarra:** es texto por definición (cuatro letras
> de fila + una tarjeta por ítem), así que el «va un dibujo, tope 5 rótulos» no le aplica. Lo que
> sí necesita, y lo que `qa_prompts_imagen.py` le exige: **las cuatro filas declaradas por su
> letra** · el **título que acota qué se rankea** (sin «PARA EL PITIDO», el cartel afirma algo que
> la marca no puede afirmar) · **«Ninguna otra palabra»** · el veto de sinónimos.

### La regla madre

Un creativo se identifica por la tripleta **BASE × DINÁMICA × ÁNGULO**.

1. **Dentro de la tanda:** ninguna tripleta se repite. Dos piezas con la misma base y la misma
   dinámica tienen que traer **ángulos distintos**, y aun así cuenta como repetición si además
   comparten prop.
2. **Contra las tandas anteriores:** **ninguna renovación repite la tripleta de la anterior.**
   Se registra en `_registro-formatos.json` (raíz de EdicionClaude), que `variedad.py` escribe y
   consulta solo. La renovación nueva tiene que traer **al menos una dinámica que la tanda previa
   no usó**.
3. **Mínimo 3 dinámicas distintas por tanda** (igual que las 3 bases).

Lo mide `variedad.py`, que ahora sale con código 1 también por dinámica:

```
python variedad.py --md guiones/<tanda>.md --registro
```

### Dinámicas desaprovechadas (candidatas obligadas)
**DESPIECE** (nunca usada — es la fábrica más barata: cada ítem de un listicle ganador es un
creativo) · **CRONOLÓGICA** (pedida explícitamente por Gonza: *"cuatro semanas, tres razones, todo
eso: al fallo con todo"*) · **MONO-TEMA** (el formato MONO-ACTIVO nuevo) · **COMPARATIVA**
(el ángulo "lo tapan vs. no lo tapamos") · **CONVERGENCIA** (vox-pop, sigue sin usarse).
