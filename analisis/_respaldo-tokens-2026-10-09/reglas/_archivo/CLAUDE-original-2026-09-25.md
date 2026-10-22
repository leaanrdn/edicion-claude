# REGLAS-DETALLE — el texto COMPLETO de cada regla (ex CLAUDE.md, 2026-09-25)

> **Qué es:** hasta el 2026-09-25 todo esto vivía en `CLAUDE.md` (149 k caracteres) y se pagaba en
> CADA request de CADA sesión. Leandro pidió bajar el costo: `CLAUDE.md` quedó como **índice de una
> línea por regla** y el detalle —motivo, medición, ejemplos, excepciones, trampas— vive acá,
> **sin haber borrado ni reescrito nada**. Se abre cuando una regla toca la tarea: se BUSCA
> (`grep -n "<palabra>" REGLAS-DETALLE.md`), no se lee entero.
> ⛔ **Regla nueva o cambio de regla:** el detalle va ACÁ; en `CLAUDE.md` sólo su línea de índice.
> ⚠ Si una línea del índice y este texto discrepan, **manda este texto** y se corrige el índice.

---

# EdicionClaude — estudio de anuncios UGC/DR (Leandro)

## ⛔ PROTOCOLO — leer ANTES de escribir cualquier guión de Mentra

**Si el pedido es una renovación / tanda / "los 10 creativos del día" / llega un brief
`MENTRA_INFO_EDITOR_*`: invocá `/renovacion` y seguí ESE playbook. No improvises el orden.**

Y pase lo que pase, estas cinco no se negocian — se rompen en silencio y se ven recién en las métricas:

| # | Regla | Cómo se verifica |
|---|---|---|
| 1 | **La CANTIDAD DE GOTAS no va en el guión** (⚠ cambió el 2026-08-13 — era lo contrario) | `qa_tanda.py` gate LÉXICO |
| 1.bis | **El cuerpo NUNCA enumera los activos uno por uno** | `qa_tanda.py` gate 7/7 |
| 2 | **El PROBLEMA nombrado en los primeros 3 s del hook (35 fonemas)** (⚠ 2026-08-17) | `qa_tanda.py` gate CONTEXTO |
| 2.bis | **"El pitido" / "el zumbido en el oído"** en DOLOR y cuerpo — en el HOOK vale también "tinnitus" | `qa_tanda.py` gate LÉXICO |
| 3 | **Formato distinto por renovación**: BASE × DINÁMICA × ÁNGULO no se repite contra la tanda anterior | `qa_tanda.py` gate VARIEDAD |
| 4 | **Ritmo parejo dentro del creativo**: ≤20 % de dispersión de fonemas entre sus bloques · el CUERPO va por **CRITERIO** (estándar 105-112 · alternativo 102-107, declarado) | `qa_tanda.py` gate RITMO |
| 5 | **La toma del gotero**: cabeza derecha, **boca CERRADA** (⚠ cambió el 2026-08-24), cero gotas cayendo | a ojo, por frame |
| 6 | **El HOOK da el MÍNIMO DE CONTEXTO** (⚠ relajado el 2026-08-13: las 3 patas ya NO cortan) | `qa_tanda.py` gate CONTEXTO |
| 7 | **El CTA es el genérico de los winners** («tenés el link abajo»), no uno por pieza | a ojo, y exento en los n-gramas |

| 8 | **Lo que el guión DICE está en cuadro** — 8 ejes, revisados ANTES de promptear | `qa_coherencia.py --ficha` |

🔍 **VERIFICADORES: `scripts/verificar/`** (2026-09-23), parametrizados por `<tanda> <pieza>` —
`ver_freeze` · `aire_bloques` · `que_dice` · `tramos_broll` · `banco_libre` · `hoja_escasos` ·
`parchar_job` (parchea un job sin re-armarlo) · `salud_sistema`. ⛔ **Ninguno va al scratchpad**
(es temporal: así se perdió `asmr61.py`) **y ninguno con rutas adentro.**
📋 **El b-roll de las 14 referencias, plano por plano + el banco contra el ledger:
`analisis/R64-R65-BROLL-Y-ENCUADRE.md`.**

🔧 **SI ALGO SALIÓ RARO Y NO SABÉS POR QUÉ: `IMPREVISTOS.md`** (raíz, 2026-09-23). Índice de
**síntoma → causa → qué hacer** con todo lo que rompió **en silencio** alguna vez: el proceso
termina bien, los gates dan verde, y el defecto aparece en el entregable. No se lee entero — se
busca el síntoma. Cubre el instrumento que miente (`-ss` devolviendo el mismo cuadro, medir sobre
`av_nosubs` en vez del entregable), el motor (aire, fade, ancla, luces, LUFS), el mapeo de clips a
bloques (**score <0,35 = el clip no es de ese bloque**), la ruta, el banco de b-roll y el costo
por round-trip. **Todo imprevisto nuevo se agrega ahí**, y sólo deja UNA línea acá.

⛔ **CADA EDICIÓN VA EN SESIÓN NUEVA, guiada por `Downloads/<TANDA>/_SIGUIENTE-SESION.md`** (2026-09-23):
se hace la próxima tarea PENDIENTE y **antes de terminar se actualiza ese archivo** (✅ + Novedades).
Memoria `cola-de-trabajo-por-sesion`.

⚡ **PARA EDITAR UN CREATIVO NO SE IMPROVISA NADA: `RUNBOOK-EDITAR-ADN.md`** (raíz, 2026-08-15).
Es la tarea más repetida del estudio y ahí está la **secuencia literal** de los 8 pasos —
transcribir → la cuenta de guiones vs. bloques → adoptar → job → build → subs → fx → cerrar— con
cada trampa donde muerde (el fix dict que envenena, el ledger que frena el build, el `mv` que tapa
el prop, los parches de timeline que el diccionario no puede). Existe para **no re-derivar el
proceso cada vez** y para que un modelo menos potente lo ejecute sin reconstruirlo. Su apéndice
tiene la tabla de **qué declarar cuando un gate se pone rojo** según la pieza esté filmada o no.

**Un solo comando corre TODOS los controles (qa_tanda + qa_cruzado + sync_bloques +
qa_prompts_imagen + **pdf_config** + **qa_coherencia** + **qa_calco**), imprime solo lo rojo y
sale con código 1 si algo falla:**

```bash
python qa_reno.py guiones/R<NN>-<DIA>/         # y --fijar cuando la tanda queda cerrada
```

Y dos reglas de flujo que salen de comparar R35 con R36: **la matriz + los 10 hooks se muestran
a Leandro ANTES de escribir los bloques** (corrige sobre lo concreto, no sobre el plan), y **el
doc de bloques SE GENERA con `armar_bloques.py`**, nunca a mano.

**Y CUANDO LLEGAN LOS CLIPS, LA PRIMERA CUENTA ES `guiones DISTINTOS` (deduplicados por diálogo)
CONTRA `bloques`** (2026-08-14): si coinciden, la pieza está completa y **toda diferencia contra el
.md es una edición manual de Leandro al generar — se ADOPTA** (guión + `raw` del spec), no se
reporta; si son menos, falta material, pero **un bloque puede faltar a propósito: preguntar**. Lo
imprime `qa_clips_generados.py`. Contar archivos no sirve: un duplicado tapa un faltante.
Memoria `clips-distintos-vs-bloques`.

**TODO IMPREVISTO SE INCORPORA AL SISTEMA** (Leandro, 2026-08-14; **enrutado el 2026-09-23**).
Un modo de falla nuevo o una verificación que salió sobre la marcha se guarda **siempre**, hasta
el más mínimo — pero **dónde** importa, porque `CLAUDE.md` viaja en cada request y `IMPREVISTOS.md`
no. El orden es:

| va a… | cuándo | forma |
|---|---|---|
| **el GATE** | si se puede medir | que lo corte solo; es lo único que no depende de acordarse |
| **el DEFAULT del motor** | si el arreglo era un flag a mano | un flag que hay que recordar vuelve a fallar |
| **`IMPREVISTOS.md`** | **siempre** | fila **síntoma → causa → acción**. El síntoma es lo que se VE |
| el **paso del playbook** | si es orden de ejecución | `RUNBOOK-EDITAR-ADN.md` |
| **`CLAUDE.md`** | sólo si rompe **en silencio** | **UNA línea** + puntero a `IMPREVISTOS.md`. ⛔ Nunca el detalle |
| **memoria** | el porqué | para que no se re-derive el criterio |

⚠ **Lo que sólo vive en una memoria se pierde**, porque nadie la lee en el momento exacto; y lo
que se escribe entero en `CLAUDE.md` se paga 2.700 veces por sesión. Por eso el detalle va a
`IMPREVISTOS.md`, que se abre cuando hace falta.
⭐ **Y el objetivo es que un modelo MENOS POTENTE sea competente**: por eso las filas se escriben
desde el **síntoma observable**, no desde el diagnóstico — no hace falta *darse cuenta*, hace
falta *buscar*. Memoria `correcciones-centralizadas`.

⛔ **Y EL EJEMPLO DE LA REGLA SE AUDITA COMO LA REGLA** (2026-08-19). Cuando una regla trae un
ejemplo, **el ejemplo se convierte en plantilla y se copia literal**, así que un ejemplo malo se
propaga más rápido que una regla mal escrita. Medido: la regla «el cuerpo no enumera los activos»
daba como forma correcta *«los siete que tu oído dejó de recibir»* — con el defecto adentro —, y
salió idéntico en **tres bloques** de la misma tanda. No fue descuido: fue obediencia.
**Al escribir o editar una regla con ejemplo, el ejemplo pasa por el gate que esa regla usa.**
Memoria `el-numero-lleva-su-sustantivo`.

**Nada se entrega con un gate en rojo** — y desde el 2026-08-14 eso vuelve a ser cumplible después
de editar: cuando la tanda ya está filmada y el .md fue sincronizado con lo dicho en cámara, los
gates de **ritmo** y **n-gramas** pasan a medir el pasado y quedaban rojos para siempre. Se
declaran con **`YA GENERADO:`** (fonemas/qa_tanda) y **`FRASE EXENTA:`** (qa_cruzado) en la sección
de la pieza: pasan, **se imprimen en cada corrida**, y el defecto se corrige **regenerando el
clip, nunca reescribiendo el bloque**. Memoria `ya-generado-el-gate-mide-el-pasado`.

El detalle vivo está más abajo (§Reglas duras), en `FEEDBACK-GONZA.md` (auditorías) y en `MENTRA-METRICAS.md`.

---


Producción de creativos verticales (video-use + hyperframes) para 3 marcas. El grueso: guiones
`.md`, scripts Python de edición determinística, banco de b-roll, música y fonts. Cada tarea suele
combinar VARIAS skills (una da los hechos, otra el arco, otra el formato de prompts, otra edita).
El detalle vivo (proyectos, correcciones, decisiones) está en la **auto-memoria `MEMORY.md`** —
leerla siempre; esto es solo el mapa. El **mapa maestro exhaustivo** (todo el sistema ordenado:
pipeline, formatos, b-roll, subs, convenciones, tooling, renovaciones) está en **`SISTEMA.md`**.

⭐ **Y si lo que falta es el MODELO MENTAL —cómo encaja todo, no cuál es la regla— está en
`ARQUITECTURA.md`** (2026-09-22): las tres raíces (repo · motor en `~/.claude/skills` · datos en
`Downloads`), el ciclo de vida brief→entregable, la cadena de artefactos de `adN/edit/` y **cuál
manda** (el job; el timeline es derivado), qué mide cada control y cuándo corre, las invariantes,
y **lo que el sistema NO tiene** (ni git, ni tests de los gates, ni validación contra ROAS).
Se lee una vez. Los cinco docs se rutean en su tabla de arriba.

## Marcas
- **Mentra Labs** — gotero sublingual para el tinnitus (30+). Fuente de verdad: `/marcas`.
- **Zilvora** — auriculares traductores IA. Fuente de verdad: `/marcas` (`guiones/ZILVORA-PROYECTO.md`).
- **MimoPet** — saco-cama para gatos (ver memoria `mimopet-reno-broll`).

## Skills por función (reorganizadas 2026-07-24: 16 → 8, se combinan)
**Hechos / verdad de marca:** `/marcas` — fichas Mentra + Zilvora (+puntero MimoPet): activos,
dosis, packs, reglas de copy. NO inventar datos; salen de acá.
**Arco de guión:** `/estructura-guion-lalanne` — 6 bloques (HOOK MIEDO→DOLOR→SEMILLA→PRODUCTO→PRUEBA→OFERTA).
**Copy/ángulos:** `ugc-hook-generator` · `ugc-microsegmentacion`.
**Prompteo (genera prompts, NO edita):** `/prompteo` — los 4 formatos en una skill:
§1 AVATAR UGC (bloques 105-112 fonemas) · §2 DUALCAST (Q&A voz en off + avatar) ·
§3 3D ANIMADO (Nanobanana Pro + Veo 3.1, sin texto) · §4 2D CREMA (con texto en pantalla).
**Edición (pipelines determinísticos ffmpeg):**
- `/edicion-aroll` — TODO el pipeline a-roll: §1 LA RUTA (orden fijo one-shot) · §2 MOTOR
  build.py/subs.py (spine + subs u7) · §3 COREOGRAFÍA b-roll (gatillos + suggest_broll.py +
  ledger) · §4 TRANSICIONES (xfade suaves + light-leak 2.4x estándar).
- `/ugc-broll-ad` — el OTRO pipeline: VO sobre b-roll mudo.
- `/croma-pip` — §1 técnica croma→PIP esquina · §2 formato doctor animado (cronología 30 días).
- `/video-use` · `/hyperframes` (+ familia) — edición libre / motion graphics.
**Los dos ejes de toda decisión visual (se invocan juntos, no se reemplazan):**
- `/composicion` — **el ESPACIO**: dónde va cada elemento, de qué tamaño, con cuánto aire,
  con qué contraste medido sobre el material. Gate `qa_composicion.py`.
- `/ritmo` — **el TIEMPO**: cuándo entra, con qué nivel de estímulo y cuántos seguidos.
  ⛔ **El umbral son DOS ventanas: máx. 2 estímulos ALTOS en 0,5 s Y máx. 3 en 1 s**
  (la corta no ve el «2 y 2»), y después hace falta un MEDIO o
  **1,5 s de BAJO**. ALTO = sonido · transición · zoom SECO · gráfico que aparece;
  MEDIO = zoom lento distendido (sostiene la permanencia del encuadre). **Dos estímulos a
  menos de 0,12 s son UN golpe** — y un golpe con 3 canales no satura, desperdicia.
  ⛔ **Y EL SONIDO NUNCA VA SOLO**: todo SFX cae junto a una transición, un gráfico, un texto
  destacado o un zoom. Solo = golpe sin referente (el oído avisa y el ojo no encuentra qué).
  Es el otro borde de la misma regla: solo = falla · +1 visual = correcto · +2 = desperdicio.
  ⛔ **Y LO QUE SE ALINEA ES EL ATAQUE DEL SFX, NO LA MUESTRA 0 DEL ARCHIVO** (2026-09-22):
  `click.WAV` trae **47 ms de aire adelante**, así que pegarlo en el corte deja el golpe tarde.
  El onset se mide sobre el propio asset y se resta. `IMPREVISTOS.md` §1.
  Ventana de acompañamiento −0,28/+0,15 s (el sonido ANTECEDE al visual). Medido en el G6:
  **23 de 43 sonidos van solos**.
  **Y el zoom SECO** (reencuadre sin animación) sólo tiene dos formas: **efímero** (≤3
  palabras de un concepto) o **mantenido** (una oración) — el medio no existe.
  Gate `qa_ritmo.py`. Primera corrida sobre el G6: **62 golpes altos en 74,6 s, uno cada
  1,2 s** — y **los zooms eran el 12 %**; el 70 % son SFX. Memoria `skill-ritmo`.

⛔ **Y un recurso sólo existe mientras HACE algo** (19-08): el recorte persona/fondo va
  **sólo en los instantes con algo detrás** — y **«detrás» es una MEDICIÓN, no una capa**:
  se comprueba que la caja del elemento solape con el alfa de la persona. Los tres takeover
  del G6 daban **0,0 % de solape** (terminan en y=356-414, la cabeza empieza en y=517). El
  recorte pasó de **23,3 s → 11,1 → 6,0**. Si sacarlo no cambia un píxel, no está: está
  encendido, y lo encendido sin función sólo puede fallar. Memoria
  `recorte-solo-cuando-hay-algo-detras`.

**Subtítulos:** subs u7 en /edicion-aroll · `/subtitulos-lumina` (blancos jerarquía-por-tamaño).
**Docs de FORMATO, para enseñar el estilo afuera (2026-08-30):** `analisis/MENTRA-PIZARRA-FACELESS-como-se-hacen.md`
(las 8 reglas + 4 guiones completos con sus prompts de pizarra + las dos escuelas de dibujo:
esquema vs. comparación) y `analisis/MENTRA-ANIMADO-Y-PIP-como-se-hacen.md` (animado de elenco ·
3D cinematic · doctor PIP, con el croma) y **`analisis/MENTRA-3D-CINEMATIC-GOLDEN-como-se-promptea.md`**
(2026-08-31 — el PROMPTEO del estilo dorado: la cola fija, el par A/B, los 20 prompts de R40-c7 y
el contraste contra `3d digital representation`, que es el que se confunde). Son
**autosuficientes**: se le pegan a otro modelo sin el repo. ⚠ Los tres traen una sección de **qué
NO copiar** de las piezas viejas — los pizarrones de R27 son los dos mejores ROAS de la cuenta y
aun así tienen dosis, fórmula vieja y activos enumerados uno por uno.
⚠ **Y el doc del 3D corrige el corpus que documenta**: los 20 prompts de referencia miden **47
palabras de media** (cola 23 + cuerpo 24) contra el tope de 40 de la casa —son de antes de esa
regla, y sólo 1 de 20 entra—, así que el doc trae la **cola comprimida de 16 palabras** que deja
24 para el cuerpo. Al enseñar un corpus viejo hay que decir en qué dejó de cumplir.
**Análisis:** `/analizar-anuncio` (desglose para replicar; mide encuadre/movimiento con YOLO+optical
flow) · `meta-ad-analyzer` (métricas Meta).

**Alias (nombres viejos → dónde vive ahora):** mentra-labs-brand, zilvora-brand → `/marcas` ·
ugc-avatar-prompts, ugc-dualcast, 3d-animated-prompts, 2d-cream-prompts → `/prompteo` ·
ruta-edicion-aroll, ugc-aroll-ad, mentra-broll-choreo, transiciones → `/edicion-aroll`
(scripts: `edicion-aroll/build.py`, `subs.py`, `qa.py`, `scripts/suggest_broll.py`,
`scripts/broll_map.py`, `assets/lightleak-calido.mp4`) · animado-doctor-pip → `/croma-pip` §2.
Si una memoria o doc viejo nombra una skill vieja, resolvé con esta tabla.

## Reglas duras (aplican siempre)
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
- ⚠ **EL MÉTODO POR ÁNGULOS NO DEROGA EL BANCO VIRAL** (2026-08-17, verificado sobre R45): son
  **ejes distintos y se cruzan**. El ángulo de Gonza dice **de qué habla** la pieza; el banco dice
  **cómo se plantea**. R45 se escribió sólo desde el ángulo y salió con **cero construcciones
  declaradas** —lo destapó comparar su Matriz contra R43/R44, que sí traen `constr. NN` pieza por
  pieza—. Al cambiar el insumo (winner → ángulo) es fácil dar por reemplazada una regla que sigue
  viva: **si el insumo nuevo no menciona la regla, la regla sigue**. La Matriz lleva columna
  `constr.` y cada sección su línea `HOOK VIRAL:`.
- **EL HOOK SALE DEL BANCO VIRAL — SIEMPRE** (Leandro, 2026-08-15: *«quiero que rehagas los
  guiones a partir de los hooks virales. al hacer guiones a futuro; los hooks virales/hooks que
  funcionan debes usar»*). Todo hook de toda tanda se construye desde
  **`guiones/banco-hooks-virales.md`** (los 20 traducidos de §4 primero; los ~60 usables de §5
  como cantera) + `banco-hooks-validados.md`. **La semilla de la guía semanal aporta el ÁNGULO,
  no el texto**: se cruza semilla × construcción viral. Los hooks que Leandro dicta textuales no
  se tocan. La construcción no se repite dentro de la tanda, la cola lleva EL DATO (no anuncio),
  y cada candidato pasa por `qa_cruzado --frase` al escribirse. En la Matriz del checkpoint va
  una columna **«constr. viral»** con el número del banco. Memoria `hooks-salen-del-banco-viral`.
- **LALANNE EN 2/3 DE LA RENOVACIÓN** (Leandro, 2026-08-15): **~7 de 10 piezas por tanda llevan
  el arco completo** (HOOK MIEDO→DOLOR→SEMILLA→PRODUCTO→PRUEBA→OFERTA); el tercio restante puede
  romperlo (enumerativos, checklist, cronológicas puras). Reemplaza el «la estructura es el piso,
  no el molde» como default: romper el arco pasa de libre a **cupo**. Se declara en la Matriz
  qué piezas son las no-Lalanne. Memoria `lalanne-dos-tercios`.
- **LALANNE SIEMPRE, HISTORIAS DISTINTAS — y el texto NO se guía por los winners** (2026-08-13):
  el arco es Lalanne pero cada pieza de la tanda cuenta **otra historia** (no diez veces la
  circulación); de los guiones winners se toma **sólo la lista de errores a evitar** — la
  estructura sí, el texto no (`qa_calco` ya no exige fidelidad textual: `~ texto propio`).
  **Claro siempre**; **«riego» NO se dice** (va «sangre» — gate LÉXICO) ni se dibuja como
  rótulo. Y **el CTA de una autoridad es DIRECTO y corto** («Empezá hoy. Tenés el link abajo…»),
  sin retórica de vendedor — `fonemas.py` ya no mide el CTA contra el cuerpo (fix CIERRES).
  Memoria `winners-estructura-si-texto-no`.
- **⛔ LA MITAD DE LOS TALKING-HEAD LLEVA 9 O 10 BLOQUES** (Leandro, 2026-08-30, sobre R53:
  *«los talking-head parecen todos de 7 bloques; quiero que la mitad sean guiones con 9 o 10»*).
  ⚠ **Lo medido es más ancho que los talking-head: la tanda entera sale con un largo uniforme.**
  R52 fue **7 bloques en 9 de 10 piezas**, VIDS3 7 en las 4, R48 6 en las 5 — el número cambia
  ENTRE tandas y no DENTRO de una, así que las diez duran casi lo mismo y se parecen entre sí. La
  única con reparto real fue **R49 (5·6·7·7·8·9·9·9·9)**. En talking-head puntualmente: de las 6
  últimas, **4 de 7 bloques y 2 de 9** — o sea 33 %, y el pedido es 50 %.
  **Qué cambia en la práctica:** un talking-head de 7 bloques dura ~45 s; de 9-10, **~60-70 s**.
  Y esa diferencia es la que hace que dos piezas no se lean como la misma en el feed.
  ⛔ **El riesgo al alargar ya está medido y es el ALARGUE** (regla del 20-08): el cuerpo malo no
  se escribe malo, se **alarga** sumando bloques alrededor de la única idea que la pieza ya tenía
  —cinco de nueve bloques diciendo lo mismo en la tanda FRÍO—. **Los dos o tres bloques que se
  suman son del OTRO tipo** (testimonio ↔ educacional directo), nunca otra vuelta sobre la misma
  idea. Test: resumir cada bloque en una palabra; si dos se resumen igual, sobra uno.
  ⭐ **Y LOS WINNERS LO RESPALDAN** (verificado 30-08 sobre `VIDEOS REFERENCIA/`): sus 8
  talking-head duran **35,8 · 38,3 · 38,7 · 48,2 · 51,4 · 51,8 · 66,9 · 82,6 s** — mediana 50 s y
  **la mitad exacta pasa de 51**. La equivalencia con nuestro bloque (~23 palabras): 7 bloques ≈
  160 palabras ≈ 45 s (el tercio CORTO de los winners) · **9 ≈ 205 ≈ 57 s** · **10 ≈ 228 ≈ 63 s**
  (v17) · 12 ≈ 270 ≈ 75 s (v18). ⚠ **La cadencia ya está bien** —ellos 170-247 pal/min, nosotros
  ~217—: lo que falta es TOTAL. Su mediana son 174 palabras y llegan a 248; la nuestra ~161 con
  tope 205.
  ⚠ **Segunda uniformidad, más escondida: los CORTES.** Toda pieza nuestra tiene un corte por
  bloque (7-10). Los winners van de **0 a 15**: el v13 son 48,2 s de plano continuo sin un solo
  corte y el v10 tiene uno. Esa forma nunca se probó.
  ⭐ **Y AL ALARGAR, EL MATERIAL SALE DEL WINNER QUE CORRESPONDE** (Leandro, 30-08: *«si hay
  guiones similares, puedes alargarlo con el que corresponda»*). El mapa está en
  **`analisis/WINNERS-COMO-ALARGAR.md`**: **v17** (66,9 s, **10 bloques de 87-110 fonemas** — el
  molde exacto del nuestro) para el enumerativo y el demostrativo con prop · **v08** (51,8 s) para
  el unboxing · **v15** (51,4 s) para la convergencia · **v11/v10** para el dualcast.
  ⛔ **v18 NO**: alarga enumerando los siete activos uno por uno, que es lo que la regla del 12-08
  prohíbe — v17 los agrupa **de a dos** y ésa es la forma que sí se calca.
  **Los tres bloques que los winners tienen y nosotros salteamos siempre:** (1) el que **presenta
  el dispositivo** antes de usarlo · (2) la **objeción al camino alternativo** («por separado es
  imposible de sostener») · (3) **la vía y el plazo como bloques SEPARADOS**, no metidos adentro
  del de producto. Ahí están casi todos los segundos que faltan.
  Lo corta `variedad.py` (gate **LARGO TH**), que cuenta los bloques por pieza del propio guión.
  Memoria `mitad-de-los-talking-head-9-o-10-bloques`.
- **⛔ EL CUERPO ALTERNA TESTIMONIO Y EDUCACIONAL DIRECTO — UNO Y UNO** (Leandro, 2026-08-20:
  *«debe ser muy educacional. debes switchear entre el testimonio/situación personal y cosas
  educacionales directas»*). El cuerpo va **T E T E**, no agrupado: cada bloque educacional enseña
  **algo distinto** —si dos enseñan lo mismo, uno sobra— y cada bloque personal es **una escena
  concreta**, no un adjetivo. Sin alternancia la pieza se cae para un lado: todo testimonio
  describe el síntoma y no explica nada; todo educacional es una clase sin nadie adentro.
  ⚠ **El modo de falla es el ALARGUE**: el cuerpo malo no se escribe malo, se **alarga** sumando
  bloques alrededor de la única idea que la pieza ya tenía. Medido en la pieza 3 de la tanda FRÍO:
  **cinco de nueve bloques decían lo mismo** («en silencio se escucha más») y el mecanismo no
  aparecía en ninguno. **Al alargar se agrega contenido del OTRO tipo**, nunca otra vuelta sobre lo
  mismo. Test: resumir cada bloque del cuerpo en una palabra — si dos se resumen igual, sobra uno.
  No hay gate: se mira. Memoria `cuerpo-alterna-testimonio-y-educacional`.
- **⛔ EL GUIÓN VA EDUCACIONAL DIRECTO — SIN RODEOS NI METÁFORAS EXTENSAS** (Leandro, 2026-08-17).
  Es la regla que ordena a las otras cuatro cuando chocan: **el mecanismo se dice como es**, no
  comparado con otra cosa. *«Las venitas que llegan al oído son más finas que un pelo; si pasa
  menos sangre, esa zona avisa»* — eso ya está explicado, no hace falta una manguera.
  Lo que se degradó el 17-08 por ir en contra:
  · **`banco-analogias.md`** — era «una analogía portante por guión»; ahora **cero es lo correcto**
    y el banco queda como recurso puntual (máx. una, de UNA oración).
  · **El banco MECANISMO de `/estructura-guion-lalanne`** — 6 de sus 10 dispositivos son
    analogías. **El default pasa a ser la sección D, REENCUADRE LÓGICO sin analogía**; A/B/C
    quedan como recurso.
  · **El bloque que normaliza** afirma **el HECHO**, no una comparación (ver más abajo).
  · **El DISPOSITIVO DEL DÍA** dejó de ser obligatorio: un hilo conceptual repetido diez veces es
    el rodeo que hay que sacar. Lo que separa las piezas es el ÁNGULO.
  · **La PIZARRA dibuja lo que ES** —el oído, las venitas, el frasco—, no la planta ni los caños.
  ⚠ **EFECTO DE REBOTE, medido al aplicarlo en R45:** sin la analogía, el mecanismo dicho derecho
  **converge en el mismo fraseo** — *«le llega menos sangre de la que necesita»* apareció en
  cuatro tandas distintas y disparó `qa_cruzado`. Igual que la vía sublingual, **la formulación
  literal del mecanismo se varía pieza por pieza** (se queda corto de circulación · mal irrigada ·
  pasa menos de lo que tiene que pasar). Es el precio de sacar la metáfora: la analogía daba
  variedad gratis.
  ⛔ **EL ARCO LALANNE NO ENTRA EN ESTA LIMPIEZA — DECISIÓN DE LEANDRO (2026-08-17):** *«me gusta
  que quede eso en ese momento del guión, mantenelo así»*. El **DOLOR** y la **SEMILLA DE
  CONSECUENCIA** se quedan donde están y `lalanne-dos-tercios` sigue en ~7 de 10 piezas. **No es
  una contradicción sin resolver: es el límite de la regla.** «Sin rodeos» aplica a **cómo se
  explica** —el mecanismo dicho derecho, sin analogía que sostener— y **no** a la arquitectura del
  arco: esos dos bloques no son un rodeo decorativo, son el lugar donde la pieza conecta antes de
  explicar. Cuando una tanda va 100 % educacional directa **se declara** que el molde es el reel
  de 247k y no Lalanne (R45 lo hace). Memoria `guion-educacional-directo`.
- **EL BLOQUE NO ANUNCIA LO QUE VA A DECIR: LO DICE** (2026-08-15): *«"Vení que te lo muestro en
  esta pantalla" es pésimo, no da nada de valor, es una pérdida de tiempo para el espectador»*.
  Fuera **«te muestro» · «te explico» · «te dibujo» · «te cuento» · «vení que te…» · «te voy a
  contar»** — y con ellos las declaraciones de credibilidad vacías («lo digo por experiencia, no
  por folleto») y las concesiones de relleno («y está bien que no lo sea»). **La cola del hook
  lleva EL DATO, no la promesa del dato**: no *«…aunque nadie te los haya juntado. Te muestro
  dónde se cruzan»* sino *«…aunque te los atiendan tres médicos distintos y ninguno hable con el
  otro»*. Aparece por reflejo cuando la pieza tiene un **prop que explica** (pizarra, pantalla,
  vasos): el prop ya está en cuadro y se usa solo, no hay que presentarlo. **No** es anuncio el
  deíctico con referente («Mirá esta curva», «dá vuelta este frasco»). Es el primo del
  retención-bait y se cuela porque suena servicial. Lo corta `qa_tanda.py` gate LÉXICO
  («FRASE DE ANUNCIO»); al darlo de alta marcó **11 de los 20 hooks de R43+R44** y cuatro piezas
  ya entregadas (R42-c1, R42-c5, R40-c7, R40-c10). Memoria `bloque-no-anuncia-informa`.
- **OFERTA VISIBLE: EL 2º BLOQUE EXPLICA EL PROBLEMA EN CRIOLLO** (2026-08-15, R43-c10): cuando
  la pieza abre **mostrando la promo** (los frascos del 3×2, la caja, el cartel), el que mira
  queda con una pregunta que el guión todavía no contestó — **«¿y esto para qué me sirve?»**.
  Pasar directo a defender el producto responde algo que nadie preguntó. El bloque 2 dice **qué es
  el objeto y qué le pasa a la persona que lo necesita**, sin una palabra técnica y sin mecanismo:
  *«esto es un gotero para ese pitido en el oído que no para nunca, el que escuchás solo vos y de
  noche se hace enorme»* — se **describe el síntoma como se vive**, no se lo nombra. Vale para
  todo formato donde la oferta entra antes que el argumento (BOF, promo, unboxing que abre con la
  caja). ⚠ **Y la promo se nombra en el HOOK y en el CTA — en el medio, NO**: un bloque que
  explica la mecánica comercial («el tres por dos resuelve la parte difícil», «te llevás tres
  pagando dos») convierte al avatar en vendedor a mitad del testimonio. El mismo dato va dicho
  **desde su problema** («el oído responde de a semanas: por eso van tres frascos»).
  Memoria `oferta-visible-explicar-el-problema`.
- **EXCEPCIÓN `LÉXICO DECLARADO:` (2026-08-15, R43-c10)** — una pieza puede usar una palabra que
  el gate prohíbe si lo declara con esa línea en su sección y da el motivo: `qa_tanda` la deja
  pasar y **la imprime en cada corrida**. Nació porque Leandro pidió **«tinnitus» en el HOOK de
  esa sola pieza** (un **BOF de oferta visible**: le habla al que ya nos vio y a esta altura
  aprendió la palabra y la busca). El resto del guión la traduce a «pitido». Mismo criterio que
  `LISTA DECLARADA` — sin el mecanismo quedaba un rojo que se sabía que se iba a ignorar.
- **DONDE TENDÉS A «BAJAR LA ESPUMA», VA UN PROXY DE RESULTADO** (2026-08-15, R43-c10): el
  reflejo de prudencia escribe *«el oído responde de a semanas, no de a días»* — suena
  responsable, pero **enfría justo donde la pieza tiene que empujar la idea que resuelve** (primo
  del DISCLAIMER). En su lugar va una **prueba indirecta cercana**: *«a mi mamá se le calmó, y
  desde chica tengo el recuerdo de ese pitido molestándola día y noche»*. Los dos ingredientes:
  **resultado AFIRMADO** + **tiempo largo** (el tiempo da verosimilitud sin números). **Sin nombre
  propio inventado ni métrica** — eso sería anécdota fabricada. Y sirve para justificar la
  cantidad **por adhesión**, no por mecánica comercial. Memoria `proxy-de-resultado`.
- **⛔ EL MECANISMO SE DICE POR DÓNDE SÍ PASA, NUNCA POR DÓNDE NO** (Leandro, 2026-08-18 —
  *«todo lo que es tipo "no viene de afuera, es adentro" o "el ruido no nace en el tímpano" NO ME
  GUSTA… si es de derribar mitos es pésimo»*). Es la variante del mecanismo de la regla de abajo,
  y falla por dos motivos distintos:
  · **Presupone una creencia que el que mira no tiene.** «No nace en el tímpano» le contesta a
    alguien que pensaba que nacía ahí — **nadie lo pensaba**. En frío inconsciente eso suena a
    derribar un mito que nunca existió, y encima le enseña la objeción de regalo.
  · **Gasta la oración en el lugar equivocado**: dice dónde NO está el problema cuando el bloque
    existe para decir dónde ESTÁ.
  ✗ *«El ruido no nace en el tímpano ni en el conducto»* · *«no viene de afuera, es adentro»* ·
  *«no entra por la oreja»* · *«no es una falla de audición»*.
  ✓ *«Lo que revisan es el tímpano y el conducto, y el ruido se genera bastante más atrás»* ·
  *«esos grillos los fabrica tu oído»* · *«lo fabrica un sector del oído interno mal alimentado»*.
  ⚠ **La comparación SÍ vale cuando explica por qué algo no sirve** — *«el audífono amplifica los
  sonidos del ambiente, y esta señal se genera del otro lado»*: ahí el contraste es el argumento,
  no un mito derribado. Al darlo de alta marcó **6 bloques de R45**.
  Memoria `mecanismo-por-donde-si-pasa`.
- **EL BLOQUE QUE NORMALIZA AFIRMA QUÉ ES, NO ENUMERA QUÉ NO ES** (2026-08-17, R45-c1 —
  *«es malísimo, cambia»*): *«Y lo primero que digo siempre: en la enorme mayoría de los casos no
  significa que haya algo grave. Nadie se está quedando sordo por esto»* tiene las tres fallas
  juntas. **(1) Preámbulo de autoridad** —presenta al que habla en vez de decir lo que sabe; es
  la variante de la FRASE DE ANUNCIO y ya está en el gate LÉXICO—. **(2) Normaliza NEGANDO**: las
  dos oraciones sacan cosas de la mesa y ninguna aporta un dato; suena responsable y por eso se
  escribe solo. **(3) Nombra el miedo que quiere calmar** — decir «sordo» se lo instala a alguien
  que no lo había pensado. La forma correcta dice **qué ES**: *«Eso que escuchás no es un daño,
  es un aviso. El cuerpo avisa con dolor cuando algo le falta en otra parte; en el oído, avisa
  con ruido»* — el contraste **«no es X, es Y» vale porque afirma en el acto**.
  ⚠ **Lo que AFIRMA tiene que ser el HECHO, no una comparación** (corregido el 17-08): el guión va
  educacional DIRECTO. *«El cuerpo avisa con dolor…»* es una analogía y funcionó ahí, pero **no es
  el modelo**: lo normal es decir el mecanismo como es — *«esa zona dejó de recibir sangre y avisa
  con ruido»*. La analogía es recurso puntual, no la forma por default de normalizar.
  **La etiqueta se nombra por lo que el bloque AFIRMA** (`[ES UN AVISO]`, no
  `[NO ES GRAVE]`): es lo que evita que vuelva a caer en la negación.
  ⚠ **No hay gate**: marcar «todas las oraciones niegan» da 48 bloques en lo entregado y la
  mayoría son buenos. Memoria `normalizar-afirmando-no-negando`.
- **⛔ Y LA VARIANTE DUBITATIVA CUENTA IGUAL** (Leandro, 2026-08-20: *«estás transmitiendo
  inseguridad; NO LO HAGAS»*). Fuera *«todavía no sé si a mí me va a resolver»* · *«tampoco
  promete arreglarlo en una semana»* · *«no puedo asegurar»* · *«habrá que ver»*. Es la misma
  regla de abajo en versión modesta, y se cuela porque **suena honesta**: el gate atrapaba la
  negación explícita («no prometo», «no fue mágico») y dejaba pasar la duda, que le dice al que
  está por comprar **quizá no funcione** justo en el bloque donde la pieza tiene que empujar.
  Ya está en `qa_tanda.py` gate LÉXICO. ⚠ **La tilde de «sé» es parte del patrón**: sin ella
  marcaba «un público que todavía no SE reconoce enfermo» —reflexivo y correcto—, y un gate que
  grita seguido enseña a ignorarlo. Memoria `no-asegurar-la-solucion-es-peor`.
- **NO ASEGURAR LA SOLUCIÓN ES PEOR QUE NO DECIR NADA** (2026-08-09): no prometer cura **no
  es negar el resultado**. Fuera *«no prometo que desaparezca»*, *«no sería honesto»*, *«no
  fue mágico»*, *«no te lo voy a negar»*, *«no se fue»* — el que está por comprar escucha
  *quizá no funcione*. El resultado se **AFIRMA**: baja · se achicó · pasa a segundo plano ·
  queda atrás · vuelve a dormir. Solo se salva *«esto **solo** no se va a ir»* (urgencia).
  Lo corta `qa_tanda.py` gate LÉXICO. Memoria `no-asegurar-la-solucion-es-peor`.
- **Copy Mentra:** sin promesa de cura (acompaña/ayuda a reducir), sin inglés (salvo podcast/link/pack),
  sin precios en el VO, dolor por imposibilidades (no vergüenza), prueba por mecanismo/colectivo (nunca
  anécdota falsa con nombre+métrica). Detalle en memorias `copy-*`.
- **Se dice "el pitido" / "el zumbido en el oído", NO "el tinnitus"** en HOOK y DOLOR (la gente no
  entiende la palabra). "Tinnitus" recién en mecanismo/autoridad. El **verbo** *zumbar* sigue
  prohibido; el **sustantivo** *zumbido* está OK. Memoria `copy-decir-pitido-no-tinnitus`.
- **LOS DOS CRITERIOS DE FONEMAS DEL CUERPO, Y EL RANGO CORTO DE HOOK Y CTA** (Leandro,
  2026-08-17): *«hooks y CTA's tienen permitido 44-70, pero si con estos fonemas el clip dura 8 s,
  debes ajustar la cadencia en edición (acelerar x1.09 máximo). luego el estándar quiero que sea
  el de 105-112 y el criterio alternativo (solo cuando te lo pida) 102-107»*.
  · **CUERPO — ESTÁNDAR 105-112** (el default) · **ALTERNATIVO 102-107**, que se usa **sólo
    cuando Leandro lo pide**: ventana más angosta y más abajo, deja aire contra el techo de los
    8 s y empareja el ritmo entre bloques. **Se DECLARA en el .md** con una línea
    `CRITERIO ALTERNATIVO` y `qa_tanda`/`fonemas` lo leen solos — no depende de acordarse de un
    flag (`--alt` lo fuerza a mano). El criterio se imprime en cada corrida.
  · **HOOK y CTA: el mínimo baja a 44.** Un hook de 50 fonemas es legítimo y ya no sale en
    amarillo por «corto». ⚠ **El techo del hook es FÍSICO (112), no el del criterio** — el
    alternativo aprieta el cuerpo para emparejar bloques entre sí, y el hook es un clip suelto
    que no compite con nadie; medirlo contra 107 marca en rojo hooks perfectamente generables.
  · ⚠ **Si con esos fonemas el clip igual sale de 8 s, NO se reescribe: se acelera en edición**,
    tope **1,09×** (`setpts=PTS/1.09` + `atempo=1.09`, que conserva el tono), marcando el archivo
    y re-transcribiendo. Sólo hook y CTA. Memoria `criterio-fonemas-estandar-y-alternativo`.
  ⚠ Al apretar el cuerpo aparece un efecto de rebote medido en R45: para subir 5-10 fonemas se
  agregan modificadores a **la vía sublingual**, que NO está exenta del gate de n-gramas, y
  «gotas puestas debajo de la lengua» terminó en cuatro piezas. **La vía se varía pieza por pieza.**
- **LA CANTIDAD DE GOTAS NO VA EN EL GUIÓN** (2026-08-13, **invierte la regla anterior**):
  *«siempre en los guiones, eliminar la cantidad de gotas»*. Fuera «treinta gotas por día»,
  «quince a la mañana y quince a la noche», «dos gotas» y «una vez al día` — **la posología vive
  en la etiqueta y en la landing**, no en la boca del avatar (mismo criterio que los precios).
  ✅ **La VÍA sigue, y tiene FORMA TEXTUAL** (2026-08-13): **«gotitas abajo de la lengua, y el
  cuerpo lo absorbe yendo por la sangre sin pasar por el estómago»** — 77 fonemas, 5,3 s. Es
  mecanismo, no dosis, así que **se dice igual en toda pieza que lo explique** y está exenta en los
  dos gates de n-gramas (ocupa el lugar que dejó la dosis). Ojo con el efecto de rebote:
  la dosis ocupaba ~55 fonemas por bloque y estaba EXENTA de los dos gates de n-gramas; al sacarla
  hay que **rellenar con contenido y variar el fraseo de la vía pieza por pieza**, porque eso sí
  se mide. Lo corta `qa_tanda.py` gate LÉXICO. Memoria `dosis-no-va-en-el-guion`.
- **La toma del gotero:** cabeza derecha, el gotero **entra** y descarga bajo la lengua, **cero
  gotas cayendo**, gesto rápido. Nunca lengua afuera ni cabeza atrás.
  ⛔ **Y LA BOCA VA CERRADA, NO ABIERTA** (Leandro, 2026-08-24: *«los clips de toma de gotero me
  gusta más cuando es con la boca cerrada, antes que boca abierta»*). **Cambia el orden de
  preferencia**: lo que se busca es el instante en que **ya se la puso y cierra la boca**, no el de
  la pipeta adentro con la boca abierta. El motivo es lo que cada uno muestra: la boca abierta
  enseña el interior y se lee como **tomar un remedio**; la boca cerrada se lee como **un gesto de
  todos los días**, que es lo que la pieza tiene que vender. Y de paso saca de la mesa el defecto
  que el motor repite —lengua afuera, cabeza atrás—, porque los dos necesitan la boca abierta para
  existir.
  ⚠ **Al elegir por frame, el criterio pasa a ser: primero boca cerrada; boca apenas entreabierta
  sólo si no hay ninguna cerrada.** Al prompear, se pide el gesto **terminado**.
  Memoria `gotero-toma-correcta`.
- **Gotero AFUERA del frasco = líquido ROSA** (frutos rojos, 2026-08-10): adentro del ámbar no se
  ve, pero apenas la pipeta sale el color queda a la vista y el motor lo inventa. Se declara en
  todo plano con el gotero afuera: *«el líquido que se ve adentro de la pipeta es de COLOR ROSA»*.
  Con el frasco cerrado no aplica. Lo corta `qa_prompts_imagen.py`. Memoria `gotero-fuera-liquido-rosa`.
- **RETENCIÓN meta = 20 %** y se sube con **PICOS** (norma de picos en /edicion-aroll), no con el
  hook. El hook ya captura bien. Memoria `retencion-20-y-picos`.
- **FORMATO × PÚBLICO en el registro** (cambió el 2026-08-12): con el método de explotación
  **repetir el formato es la orden** —la guía semanal no trae una tripleta nueva de viernes a
  domingo y el v11 sale ocho veces—, así que el registro dejó de medir «¿repite el de ayer?» y
  ahora marca **el mismo formato contra el MISMO PÚBLICO**, contra todas las tandas previas. El
  v11 en M65+ y en M45-54 no compiten; el v11 dos veces en M45-54, sí. Simulado sobre el martes:
  marca 2 de 10 en vez de 10. **Los gates hacia adentro de la tanda no cambian** (bases, dinámica
  repetida, gemelos). Y cuando la guía dicta el choque (R42: dualcast-QA en M45-54 y H55-64 dos
  días seguidos), **se exime con EXCEPCIÓN DECLARADA nombrando «registro»** — los choques se
  imprimen igual en cada corrida, porque son el primer sospechoso si cae el CTR.
  `variedad.py --registro` · memoria `formato-distinto-por-renovacion`.
- **EL CREATIVO SE ORDENA POR JERARQUÍA: 1 FORMATO · 2 HOOK · 3 el resto** (Leandro, 2026-08-13
  — la regla que decide cuando dos criterios chocan). Meta deduce el público **leyendo el
  creativo**, así que variantes de un winner que comparten superficie entran al retrieval **como
  una sola** (la fatiga que el reporte no muestra: figura como pieza que no entregó). Por eso al
  calcar: **se calca lo que convierte** (formato · hook dictado · ángulo · arco) y **se varía «el
  resto»** (escenario · luz · props · paleta · ritmo · duración · turnos de VO). ⚠ Variar el
  escenario **desvía la REGLA FIJA #5 de la guía** («mismo escenario, ritmo, encuadre»): la
  jerarquía lo habilita porque el formato queda intacto, pero **si se entrega, se dice**.
  Lo verifica `qa_calco.py` (reescrito 2026-08-13, ver §Tooling). Memorias
  `orden-de-importancia-formato-hook` · `calco-eje-conversion-no-features` ·
  `meta-el-creativo-es-el-targeting`.
- **EL CUERPO NO CUENTA LOS INGREDIENTES UNO POR UNO — JAMÁS** (2026-08-12): un guión que recita
  síntoma→activo siete veces es un prospecto leído en voz alta. La fórmula se nombra **como
  conjunto** («los siete **nutrientes** que al oído le vienen faltando») o se elige **UNO** y se
  desarrolla. Dos todavía es argumento; la lista empieza en tres.
  ⛔ **Y EL CONJUNTO LLEVA SUSTANTIVO: «los siete NUTRIENTES», nunca «los siete» a secas**
  (Leandro, 2026-08-19: *«pésimo, no se entiende. sé claro»*). **Un número sin sustantivo es una
  elipsis que el que escucha no puede completar**: nunca se dijo siete de qué, y no hay forma de
  deducirlo. ⚠ El ejemplo que esta misma regla daba como correcto —*«los siete que tu oído dejó de
  recibir»*— tenía el defecto, y lo arrastró a tres bloques (c1, c6, c7 de la tanda FRÍO).
  **Cuando la regla trae su propio ejemplo, el ejemplo también se audita.**
  Memoria `el-numero-lleva-su-sustantivo`. ⚠ **Choca con cuatro winners** —v13, v16, v17,
  v18 son justamente eso, y la guía los reparte como base—: se calca **la estructura**, no la
  enumeración, y gana esta regla por encima de `qa_calco`. Lo corta `qa_tanda.py` gate 7/7.
  **EXCEPCIÓN `LISTA DECLARADA:` (2026-08-14, R42-c2):** una pieza puede enumerar si lo declara
  con esa línea en su sección y da el motivo — el gate la deja pasar y **la imprime en cada
  corrida**, igual que `EXCEPCIÓN DECLARADA` y `CALCO LIBRE`. Nació porque Leandro pidió
  *«melisa, ginkgo y otro más, hook tipo "3…"»* sobre el formato de los frascos: **tres activos
  en tres bloques es el mínimo exacto con el que corta el gate**, y es la forma más suave de lo
  que la regla prohíbe (tres, no siete, cada uno con su verbo distinto, y el conjunto nombrado
  igual). Sin la excepción el rojo se ignoraba a mano, y un rojo que se sabe que se va a ignorar
  entrena a ignorar los rojos. Memoria `cuerpo-no-enumera-los-activos`.
- **MONO-ACTIVO:** si una pieza abre nombrando un activo, **ese es el único activo de toda la pieza**
  (salvo el remate "junto con los otros activos"). Memoria `mono-activo-un-video-por-activo`.
- **VARIEDAD por creativo (se mide, no se estima):** **la repetición de base NO importa**
  (2026-08-05: *«no pasa nada la repetición de talking-head, lo que sí importa es que sean
  distintos en guión, estructura y demás»*) — el tope de ⌈N/3⌉ quedó **informativo**. Lo que
  **corta** es: **una dinámica por creativo, ninguna repetida** · **mínimo 3 bases distintas** ·
  **≥1 pieza no-talking-head cada 4** · y **cada creativo difiere de cada otro en ≥2 de 5 ejes**
  (base · **dinámica** · escenario · prop · enfoque). Correr **`variedad.py --md <tanda>`** ANTES de escribir los bloques,
  junto con `fonemas.py`. Ojo: *testimonial, unboxing y autoridad NO son bases* — son condimentos
  sobre talking-head. Las bases olvidadas son **vox-pop** y **animado**. Norma completa en
  `TAXONOMIA-creativos.md` §6, memoria `variedad-por-creativo`.
  **EXCEPCIÓN DECLARADA de bases (2026-08-09):** una tanda puede quedarse en **2 bases** si el .md
  lo dice con una línea **`EXCEPCIÓN DECLARADA`** que nombre las bases y dé el motivo — `variedad.py`
  la lee, deja pasar el gate y la **imprime en cada corrida**. Nació porque R38 y R39 se entregaron
  igual con el gate en rojo (el c10 rehecho como réplica de un winner; el c4 que dejó de ser
  vox-pop): **un rojo que ya se sabe que se va a ignorar entrena a ignorar los rojos**. No exime de
  nada más — dinámica repetida, no-talking-head y pares gemelos siguen cortando. Y ojo con el
  origen del problema: **sacar una pieza sin cara es lo que cuesta la tercera base**, porque las
  otras dos siempre son talking-head y dualcast.
- **Trim de silencios: SIEMPRE VAD** (`trim_vad.py`, replica `speech_bounds` de /edicion-aroll).
  NUNCA `silencedetect` crudo. **Y el FINAL también sale del VAD, no de Whisper** (fix 2026-08-02):
  el transcript y el final audible real discrepan **240 ms de media, 640 el peor caso**, y solo 18
  de 66 takes caían dentro de ±100 ms — el PAD fijo de 160 ms no puede absorber eso. Dos guardas
  obligatorias: VAD limitado a la ventana previa al ancla `Corte`, y **último tramo ≥200 ms** (los
  clips de Veo dejan pulsos de 40-60 ms que arrastran el corte). Memoria `corte-fin-por-vad-no-whisper`.
  ⛔⛔ **Y EL ANCLA SE UBICA POR LA SEÑAL, NO POR WHISPER** (2026-08-30, después de que Leandro
  escuchara el «Cor» en el hook de VIDS3-c3). `corte_s` salía del `start` de Whisper y **Whisper
  llega tarde: +100 ms de mediana** sobre los 55 takes con ancla de R52+VIDS3. Como el techo se
  calcula desde ahí (`corte_s − GUARD_ANCLA`), el guard de 60 ms protegía un punto ya pasado el
  ataque real, y en **6 takes** (hasta −246 ms) el ancla quedó DENTRO del entregable. El VAD
  tampoco salvaba: para él la /k/ de «Corte» **es voz**, así que `end_ref` la incluía y el
  `max(end_ref, techo)` la dejaba entrar igual — los dos mecanismos fallaban por la misma causa.
  Arreglado con **`build.py::ataque_ancla`**: busca el primer salto de ~20 dB en
  `[fin de la última palabra, corte_s+0,15]`, sólo mueve el ancla **hacia atrás**, y si cae antes
  del fin de voz del VAD recorta también ese fin de voz. **`build.py` imprime `ancla reubicada …`**
  por cada take corregido (en R52 fueron 6 de 7 por pieza). ⚠ **Ningún gate lo veía** —el clip sale
  bien, el transcript está normalizado, `qa_subs_guion` da verde—: sólo se escucha.
  Memoria `ancla-se-ubica-por-la-senal`.
  ⛔ **Y EL CORTE SE MIDE DESDE LA PALABRA ANTERIOR AL ANCLA, NO DESDE EL ANCLA** (Leandro,
  2026-08-23: *«no debes cortar el clip antes de que diga "Corte", sino que debes cortar justo
  después de la palabra ANTERIOR a "Corte"»*). El punto de corte es **`fin de voz + handle`**
  siempre; **«Corte» es un TECHO** que no se toca (`GUARD_ANCLA = 60 ms`), nunca una referencia
  desde la cual medir hacia atrás. Medido sobre los 104 takes de R46+R47 con la fórmula vieja
  —`min(fin+160 ms, ancla−30 ms)`—: en **17 (16 %)** mandaba el ancla y el corte quedaba **a 30 ms**
  de ella, con la cola apretada a 30-100 ms en 7 takes — o sea, **dos takes idénticos terminaban
  distinto según cuándo el motor decidiera decir el ancla**. Y su piso `max(fin+0,02, …)` podía
  dejar el corte **PASADO** el ancla cuando Whisper le da un start pegado a la palabra anterior: el
  ataque de «Corte» quedaba en el entregable. Cuando el hueco no da para el handle completo se
  corta lo más tarde posible sin entrar al ancla y **el build lo imprime** (`cola corta …`), que es
  la diferencia entre una limitación física y un defecto silencioso.
  Memoria `corte-ancla-recorte`.
  ⛔ **Y SI EL MOTOR SE COME EL ANCLA NO PASA NADA — pero la ALUCINACIÓN de Whisper sí rompe**
  (2026-09-01). El corte sale de **la última palabra del BLOQUE del guión** + el fin de voz; el
  ancla es sólo techo, así que los takes sin «Corte.» cortan bien (6 de 39 en R54b). Lo que sí
  rompe es la muletilla que **Whisper inventa sobre el silencio final** —«¡Suscríbete!», «Gracias
  por ver el video», «Amara.org»—: queda como primera palabra sobrante, fija `corte_s` ahí y
  `ataque_ancla` la reubica hasta **pegarla al fin de la voz**, dejando **cola cero**. Medido en
  R54b: 8 de 39 takes cortados por ese techo y el peor con **voz a −8 dB a 150 ms del corte**
  (mordía «sangre»). `build.py` ahora la descarta **dos veces** —al calcular el corte y al armar el
  timeline—, porque al recuperar el handle el fantasma quedaba dentro de la ventana y se quemaba
  como subtítulo. ⚠ Y el aviso `cola corta` pasó a **`!! COLA CERO` + resumen al cerrar**: existía,
  pero se perdía entre 40 líneas de log y por eso no lo vi. Memoria
  `alucinacion-de-whisper-pega-el-corte`.
  ⛔ **Y HAY QUE SACAR EL SONIDO COLADO AL INICIO, ANTES DE LA 1ª PALABRA DEL BLOQUE** (Leandro,
  2026-09-19: *«cuando recortas un clip a-roll, debes chequear (y quitar) si también existe un
  sonido colado AL INICIO del clip previo a la primera palabra del bloque. normalmente existe este
  problema en los dualcast»*). Es el **espejo de `ataque_ancla`, pero al comienzo**: todas las
  reglas de arriba cuidan la cola; ésta el arranque. El HEAD fijo (`1ª palabra − 0,10`) no alcanza
  —la cola de la OTRA voz del dualcast, una respiración o una sílaba suelta o cae dentro de esos
  100 ms o Whisper la toma como la 1ª "palabra" y queda adentro—. Se saca por **envolvente RMS
  20 ms** en `[w0−0,8 , w0+0,15]`: piso de sala = percentil 20, voz = piso + 8 dB; se ubica el
  onset REAL de la palabra (run de voz más tardío que empieza ≤ marca +0,15) y si hay una ráfaga
  ANTES separada por **≥100 ms de silencio**, el head se pone en el onset y la deja afuera. De paso
  arregla el atraso de Whisper al arrancar. Hecho en **`asmr61.py::head_sin_leak`** (imprime
  `!! LEAK INICIO removido …`). ⚠ La envolvente saca el leak ACÚSTICO; si Whisper lo transcribe
  como palabra real se caza en el **subtítulo quemado** (la 1ª palabra del sub = la 1ª del bloque).
  ⭐ **REIMPLEMENTADO EN EL MOTOR el 2026-09-23**: `build.py::head_sin_leak`, que corre por default
  en todo take (`"head_leak": false` lo apaga; en `keep_internal`/dualcast-beat no corre). Con leak,
  el head **NO va `head_pad` antes del onset —eso lo dejaría adentro— sino pegado al onset**, con
  40 ms de guarda para no morder el ataque. Imprime `!! LEAK INICIO removido …`.
  ⚠ **Se perdió una vez**: vivía en `asmr61.py`, un scratchpad, y la regla quedó meses documentada
  **sin implementación**. Es el modo de falla de `IMPREVISTOS.md` §7 — lo que queda en el
  scratchpad desaparece y el doc apunta al vacío. Por eso ahora está en el motor.
  ⚠ **Probado** con `scripts/verificar/test_head_leak.py`: 3 casos sintéticos de control (leak ·
  sin leak · ráfaga pegada, que NO es leak) y 38 takes reales de R64 → **0 falsos positivos**.
  ⛔ **Todavía sin ejercitar sobre un leak REAL**: R64 no tiene dualcast filmado, y en talking-head
  el motor arranca a hablar en el frame 0 (Whisper da 0,00 en los 38), así que no hay lugar para
  una ráfaga previa. **La primera pieza de dualcast que llegue hay que mirarla.**
  Pendiente el chequeo en `qa_cortes.py`. Memoria `leak-al-inicio-del-clip`.
  En el pipeline **VO sobre b-roll** (`build_av.py`) el silencedetect es
  del builder y con el default `d=0.25` **se come la respiración** de un VO de ElevenLabs: pasarle
  `silence_d` alto (1.2) en el storyboard. Copia parametrizada de referencia: `SAB1 MENTRA/_build_av9.py`
  (también agrega `in` por beat, para que un clip que vuelve entre por OTRO tramo).
- ⛔⛔ **EL AIRE ENTRE BLOQUES SE INSERTA — NO SALE DEL CLIP** (2026-09-22): el clip trae **59 ms**
  contra los ~150 de la casa, y `tail` no lo arregla. `build.py` agrega `"aire"` (0,12 s) al final
  de cada take. **Y el fade del final de take no entra a la palabra.** Detalle y verificación en
  **`IMPREVISTOS.md` §2**.
- ⛔ **EL FINAL DEL TAKE ES UN CORTE, NO UN CONGELADO** (2026-09-24): Veo cambia de toma pegado al fin de la voz y el aire era un cuadro clonado → «el final de cada clip se buguea». Arreglado en `build.py` (`cambio_de_plano`); **re-construir lo armado antes**. `IMPREVISTOS.md` §2.
- ⛔ **EL AVATAR «TIEMBLA» AL TERMINAR UN TAKE = el silencio final recortado como pausa interna** (Whisper estira la
  última palabra); y el **«Corte» que Whisper no transcribe** no tenía techo. Arreglados en `build.py` (2026-09-23,
  casos 11-12 de `test_cortes.py`): **toda pieza armada antes se re-construye**. `IMPREVISTOS.md` §2.
- ⛔ **Un guión que dice «corto/corta» cortaba el take ahí** (`anclar` lo tomaba por el ancla «Corte»); arreglado 2026-09-23. `IMPREVISTOS.md` §2.
- ⛔ **NIVEL: voz `loudnorm=I=-14` fijo · música `music_lufs` −32** (18 LU bajo la voz, relativo a
  la voz y **no** absoluto por canción; venía en −45 = inaudible). Una canción de `MUSIC/monton/`
  **por video, sin repetir en la tanda**. `IMPREVISTOS.md` §2.
  🎵 **Y QUÉ canción va con QUÉ pieza sale del TONO del guión** (`scripts/musica/elegir_musica.py`), y los
  cortes juegan con el compás con **ORDEN y SORPRESA** —nunca todo al beat— (`cortes_al_compas.py`,
  corre en `qa_final`). Leandro 2026-09-24 · `TOOLING.md` §scripts/musica.
- ⛔ **RECORTAR DENTRO DEL TAKE ES EL ESTÁNDAR** (Leandro, 2026-09-06: *«que cortar dentro de los
  takes sea el estándar»*). `build.py` saca las **pausas internas** (dead air) de TODO take por
  default: **`internal_pauses_env`** mide la **envolvente RMS de 20 ms** entre la 1ª y la última
  palabra (umbral `max(-38 dBFS, voz−24 dB)`, run **>0,24 s = `GAP_INT`**, handle 0,09 s a cada
  lado) y lo une a `removed`. **NO depende de Whisper ni de `silencedetect`** — que erraban (Whisper
  desfasa el borde de palabra, silencedetect no ve el ruido de sala a −25/−37 dB): ése era el modo
  de falla que obligaba a cortar a mano. **Única excepción: `keep_internal`** (dualcast, conserva el
  beat pregunta→respuesta) apaga TODO recorte interno. El recorte **manual** por `removed`/`start`/
  `tail` en el job sigue para sacar una cláusula o ad-lib puntual. Es aditivo y conservador (en R45,
  2→3 cortes sin sobre-cortar). Memoria `recorte-interno-de-take`.
- ⛔⛔ **UN RUNNER PROPIO DE TANDA NO EXIME DE LOS CORTES: `anclar_bloques` + `qa_cortes` A 0/0 VAN
  SÍ O SÍ** (2026-09-16, verificado supervisando fork2/fork3). La causa REAL de que **otras
  sesiones** entreguen con «Corte»/palabra cortada NO es que falte el runbook —PASO 4.ANTES lo
  tiene— sino que cada sesión escribe su `edit_rNN.sh`/`build_dNN.sh` y **ese script se saltea el
  gate**: fork2 y fork3 anotaron *«noche no se corrió qa_cortes»* y los forks viejos *«no corrí
  qa_cortes, si querés lo paso»*. **Todo runner —día Y noche, a-roll Y b-roll— incluye**: (1)
  `anclar_bloques.py` tras `armar_job` (PASO FIJO; el runner de b-roll que lo saltea deja «Corte.»
  literal en el video), (2) `fin_por_guion:true` + `tail 0.05` en TODOS los takes como default del
  split, (3) `qa_cortes.py` en **bucle build→qa hasta 0 muerde · 0 chasquido**, stragglers por
  envolvente del clip fuente. ⛔ **NO re-correr `armar_job` para arreglar un corte: pisa el job y
  BORRA los tails** — se parchea el job existente y se rehace sólo build→(split)→subs. Método
  literal: memoria `cortes-precisos-metodo-estandar` (+ `broll-normal-tambien-necesita-anclar`).
  ⚡ **Y DESDE EL 2026-09-22 NO HACE FALTA ESCRIBIR EL RUNNER: `python editar.py <TANDA>`.**
  Ataca la causa, no el síntoma — mientras el runner sea a mano, la guarda depende de que el que
  lo escribe se acuerde, y lo medido es que no se acuerda. `editar.py` trae los **tres** controles
  del build (`qa_cortes` + `qa_orden_bloques` + `qa_subs_guion`) **como paso de la ruta**, con el
  bucle build→qa, y **se niega a pisar un `job.json` existente** sin `--rehacer-job`. Resuelve solo
  dónde vive cada herramienta y pone `PYTHONUTF8` en cada llamada.
  ⚠ **No es una jaula**: `--desde/--hasta/--solo/--saltear`, `-o <paso>:<flags>` para pasar flags
  sueltos, `-n` para ver los comandos sin correrlos, `--estado` para saber dónde quedó cada pieza.
  Lo que cada tanda tenía en su `edit_rNN.sh` va declarado en `<TANDA>/_edicion.json`.
  Ficha en `TOOLING.md`; `python editar.py --help`. Memoria `editar-py-orquestador`.
- ⛔ **CUATRO TRAMPAS QUE ROMPEN EN SILENCIO AL EDITAR EN WINDOWS** (2026-09-16, medidas armando
  R60): (1) **filename con `…` (U+2026) / `(1)` / unicode** hace fallar `mv` y ffmpeg con «Invalid
  argument» → la aceleración y todo paso ffmpeg se hace en **Python con temporales ASCII**
  (`_in.mp4`/`_out.mp4`, `os.replace`), ffmpeg nunca ve la ruta unicode; (2) **`transcribir.py`
  SALTA los `.json` que ya existen** → re-transcribir da «0 clips»: hay que **borrar el transcript
  viejo primero** (p.ej. tras acelerar un hook o recortar el fuente); (3) **los backups
  `.SLOWBAK`/`.CTBAK` dentro de `adN` se transcriben** y meten clips duplicados que confunden el
  mapeo → van **fuera de adN** (`_slowbak/`, `_ct/`); (4) **`armar_job` no encuentra piezas sin el
  header `# PARTE 1 — LOS GUIONES`** en el `.md` de guiones (crea 0 job.json, sin error claro). Y
  el filtro de mezcla de música es **`loudnorm`**, no `aloudnorm`. Memoria
  `imprevistos-edicion-windows-ffmpeg`.
  ⛔ **Y DOS MÁS (2026-09-22), que se ven recién en el ENTREGABLE:** (5) `concat -c copy` entre
  tramos de **distinto fps** deja timestamps no monótonos y el siguiente re-encode los resuelve
  **estirando** los cuadros: un freeze de 1,0 s llegó durando 1,87 s. (6) **`-ss` puede devolver
  el mismo cuadro para tiempos distintos.** Las dos, con el método de verificación, en
  **`IMPREVISTOS.md` §1 y §2**.
- **⛔ NINGUNA ESCENA SE AMBIENTA EN LA CALLE** (Leandro, 2026-08-24 — *«nunca en la calle»*).
  Hermana de la de abajo y con el mismo alcance —a-roll y todo b-roll de escena real—: fuera la
  vereda, la plaza, el parque, la parada del colectivo, el auto en movimiento, «caminando por».
  **Todo pasa PUERTAS ADENTRO**: la casa, el consultorio, el trabajo. Tres motivos: **(1)** el
  exterior es un fondo que no se controla — el motor lo llena de transeúntes, autos y **carteles**,
  y los carteles vienen con **texto inventado y en inglés**, justo donde el cuadro tenía que tener
  una cosa sola; **(2)** deja de parecer casero —la vereda se lee como rodaje, la casa se lee como
  que lo grabó ella—; **(3)** es donde el problema NO se vive: el pitido se escucha en el silencio
  de adentro, así que la calle contradice lo que el guión dice. Si el guión habla de la calle, **se
  cuenta, no se filma**. ⚠ Se cuela justo cuando el selfie y el acting piden **otra habitación**:
  la calle es la salida fácil apenas se acaban los ambientes — **otra habitación es otro INTERIOR**.
  ⚠ **No hay gate**: `qa_prompts_imagen.py` corta la noche, no el exterior. Memoria
  `prohibido-escenas-en-la-calle`.
- **⛔ NINGUNA ESCENA SE AMBIENTA DE NOCHE** (Leandro, 2026-08-18 — *«prohibido guiones en la
  noche»*). Vale para el a-roll y para todo b-roll de escena real: fuera el dormitorio de noche,
  la cocina de madrugada, la mesa de luz con velador, «a oscuras». **Lo nocturno se CUENTA, no se
  filma** — el avatar habla desde el DESPUÉS y describe lo que le pasaba de noche; el guión no
  cambia una palabra, cambia la luz. Una escena oscura da imagen sucia, ruidosa y con la cara mal
  iluminada, que es lo contrario del UGC que funciona, y encima obliga a fabricar un momento que
  ninguna pieza necesita.
  ⚠ **El 3D queda EXENTO**: *«penumbra y dorado»* es el estilo **3D CINEMATIC GOLDEN** (un render
  sobre fondo oscuro), no una escena nocturna — marcarlo rompería uno de los cuatro estilos de
  b-roll. La distinción es **escena vs. render**, no «oscuro vs. claro».
  Lo corta `qa_prompts_imagen.py`; al darlo de alta marcó 1-2 prompts por tanda en R40, R42, R43,
  R44 y el c8 de R45 (dormitorio de noche → **de día**). ⚠ El **c9 de R45 ya está filmado** con el
  escritorio de noche: si la regla aplica hacia atrás hay que regenerarlo entero.
  Memoria `prohibido-escenas-de-noche`.
- **B-roll de PRODUCTO: CLOSE-UP siempre** (2026-08-09) — el frasco **llena el cuadro** y es
  lo único en foco. Nunca «plano medio corto»: el inserto existe para que se VEA el producto.
  Ojo con el orden del prompt: si arranca describiendo la mesa, el `close-up` de la cola no
  alcanza. Lo corta `qa_prompts_imagen.py`. Memoria `broll-producto-close-up`.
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
  que en el acting **hay una persona con una emoción**; sin nadie en cuadro, sale. ⚠ Y el bloque
  emocional **tira a la noche por reflejo** — va con luz de mañana.
  No hay gate para ninguna de las tres: van en la checklist del doc. Memorias
  `broll-toma-del-gotero-otra-habitacion` · `broll-estilo-acting`.
  ⚠ El estilo 4 arrastra la **toma correcta del gotero** entera (cabeza derecha, boca apenas
  abierta, cero gotas cayendo) **y el líquido ROSA declarado en los dos prompts**, el de imagen y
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
  · **POSICIÓN** — **principio anticipa · medio apoya · final remata**: son tres funciones y **se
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
- ⛔ **SÓLO SE USAN DOS TRANSICIONES — LA LUZ RÁPIDA Y EL WHIP ESPEJO** (Leandro, 2026-08-23:
  *«que únicamente se utilicen en edición: transición rápida de luz, y whip espejo»*). Estandarizado
  en todo el pipeline, no sólo en R47:
  | # | transición | dónde | cómo |
  |---|---|---|---|
  | 1 | **rápida de LUZ** (light-leak cálido 1,8× screen-RGB) | **en TODOS los cortes** — es el default | `fx_pass.py --every 1`, después de subs |
  | 2 | **WHIP ESPEJO** | **acento**, en los giros narrativos | `whip_espejo.py`, ANTES de subs |
  **El corte del build va SECO:** `"transitions": false` en el `job.json` — `armar_job.py` ya lo
  emite así y **`build.py` corta** si el job trae otra cosa (mensaje «transitions RETIRADO»), con
  excepción declarada `"transiciones_legacy": true` para **re-renderizar una pieza ya entregada**
  sin cambiarle la duración ni correr los subtítulos.
  ⛔ **Retiradas:** todo `xfade` (slideleft · slideright · dissolve · smoothleft/right · smoothdown/
  up · horzopen · circleopen/close), el fade a blanco y el flash, que ya estaba prohibido.
  ⛔ **Y HAY FORMATOS DONDE EL WHIP NO ENTRA: EL ANIMADO Y EL FACELESS DE PIZARRA/PIZARRÓN VAN
  SÓLO CON LUZ** (Leandro, 2026-08-23: *«los animados y faceless pizarra/pizarrón SI O SI
  TRANSICIONES SOLO DE LUZ»*). No es preferencia de un día: en esos dos el corte **no cambia de
  plano**, cambia el DIBUJO o entra un personaje sobre la misma escena — el whip existe para
  esconder un cambio de encuadre y ahí no hay ninguno que esconder, así que barre lateralmente un
  cuadro que se quedó quieto y **el cambio que sí importa queda tapado por el barrido**. La luz
  hace lo contrario: marca el corte sin mover el cuadro, que es justo lo que esos formatos
  necesitan para que se lea qué se agregó. En la práctica: `transitions: null` + `fx_pass
  --every 1` y **nunca `whip_espejo.py`** en una pieza animada o de pizarrón.
  ⛔⛔ **EL SONIDO DE APERTURA JAMÁS SE QUITA** (Leandro, 2026-08-25, después de que yo lo sacara
  por leer de más un «no los quiero»). **No es una preferencia: es lo único de audio que nunca se
  toca.** El whoosh del frame 0 acompaña el zoom-out y es lo que hace leer la apertura como una
  entrada; sin él la pieza arranca muda y el zoom parece un error de encoding.
  ⚠ **La trampa está en el lenguaje, no en el comando.** Cuando la orden es «sacá los sonidos», el
  de apertura **no está incluido nunca** — hay que preguntarlo o dejarlo. `fx_pass --no-audio`
  existe para MimoPet y para casos declarados; en Mentra el flag es **`--solo-apertura`**.
  ⛔ **Y LAS TRANSICIONES VAN MUDAS — sólo suena la APERTURA** (Leandro, 2026-08-24: *«eliminar
  sonidos de transiciones, sin contar apertura»*). Queda el **whoosh del frame 0**, que acompaña
  el zoom-out y por eso tiene referente visual; se van el whoosh de cada luz y el **Bell** del
  remate del hook. El motivo está medido en `/ritmo`: **la luz YA es un estímulo ALTO**, y sumarle
  un sonido en el mismo instante no aporta, satura — en una pieza con un corte cada 1,8 s son 20
  golpes de audio compitiendo con la voz sin decir nada. `fx_pass.py --solo-apertura`, que es el
  **default de la casa** desde esta fecha (el whip ya iba mudo por diseño).
  ⚠ **Las dos NO se apilan en el mismo corte**: el whip esconde el corte en su propio pico de
  velocidad y una luz encima le tapa el mecanismo. El corte con whip sale de la luz con
  **`fx_pass --salvo <t…>`**, que además lo deja **mudo** — el whip va sin whoosh por diseño.
  ⛔ **Y NUNCA DOS LUCES A MENOS DE 2 s** (Leandro, 2026-09-22, sobre R64·c1: *«no poner 2
  transiciones cada 2segs; remover transición de luz 0:26-0:27»*). Cuando dos takes cortos se
  tocan, las dos luces se leen como **un parpadeo** y el segundo corte se pierde dentro del
  destello del primero — o sea que la luz deja de hacer lo único que vino a hacer. Es la regla de
  `/ritmo` («máx. 3 estímulos ALTOS en 1 s») en el único caso donde **el motor los genera solo**.
  **Gana la PRIMERA** (la que abre el bloque nuevo) y la de atrás va seca. Ya es el **default de
  `fx_pass.py`** (`MIN_SEP = 2.0`, se apaga con `--min-sep 0`) y lo imprime en cada corrida.
  ⚠ **No va con `--salvo` a mano**: eso depende de que alguien mire la lista de luces pieza por
  pieza, y lo medido es que nadie la mira — el defecto llegó al entregable.
  ⚠ **Cambia el default del PASO 6 del runbook**: era `--every 0` («el build ya puso la transición»)
  y ahora es **`--every 1`**; con `--every 0` la pieza sale con **todos los cortes pelados**. Y el
  «1 luz cada 2 cortes» de 2026-08-09 queda derogado — era la mitad que el slide no cubría.
  ⭐ **Lo que se arregla de paso:** sin xfade desaparecen el **truncado silencioso**
  (`xfade-un-frame-trunca`), el choque **inserts + transitions** (`build-inserts-sin-transiciones`)
  y el **corrimiento de subtítulos** — los tiempos del `timeline.json` pasan a ser los del video, sin
  la resta de `trans_dur` que pedía `transicion-invisible-mismo-plano`.
  Memoria `transiciones-las-dos-unicas`.
- **ELIPSIS: dos escenas en momentos distintos no encadenan preguntas.** Si las líneas del que
  pregunta arrancan todas con «¿Y…», los bloques se sueldan en una sola charla y el cambio de lugar
  se lee como *la misma conversación se mudó de cuarto*. Después del salto: abrir sin encadenar,
  **nombrar el tiempo que pasó** y cambiar el registro (de interrogar a afirmar). Test: leer los
  bloques de corrido tapando los escenarios — si se lee como charla continua, la elipsis no existe.
  Memoria `elipsis-no-es-la-misma-charla`.
- **⛔ TODO TALKING-HEAD SIN COMENTARIO Y SIN SPLIT LLEVA TEXTO EN PANTALLA** (Leandro,
  2026-08-31: *«los videos talking-head que no tengan comentario, no sean pantalla dividida, debes
  poner texto en pantalla (idealmente arriba)»*). **Generaliza la regla de abajo**: ya no se
  decide leyendo las primeras 8 palabras del hook — se decide **por formato**, y la pregunta es
  una sola: *¿la pieza tiene ALGÚN otro canal visual que comunique el problema?*
  | la pieza tiene… | ¿cartel? | por qué |
  |---|---|---|
  | **card de comentario** | NO | la captura ES el canal visual, y dura lo mismo que el cartel |
  | **split** | NO | la mitad de arriba lo dice durante todo el hook |
  | **pizarra / pizarrón** | NO | el dibujo está en cuadro los 40 s |
  | **animado** | NO | la escena y los personajes son el canal |
  | **talking-head pelado, autoridad, EGC, checklist, QA sin card** | **SÍ** | no hay nada más que la cara |
  Es la versión operativa de `problema-explicito-dicho-o-visto`: si no está el canal 2 (la escena)
  ni un dispositivo visual, entra el canal 3. **Va ARRIBA de la cabeza y al 80 % del ancho**
  (`texto_pantalla.py --banda arriba`), ≤5 palabras, con el ÁNGULO de SU pieza y repartiendo la
  palabra del vocabulario. Medido en R53: de 10 piezas, **6 llevan cartel** (2 · 4 · 5 · 7 · 8 · 9)
  y 4 no. Memoria `talking-head-sin-canal-visual-lleva-cartel`.
- **HOOK SIN CONTEXTO EN LAS PRIMERAS ~8 PALABRAS → CARTEL EN EDICIÓN** (Leandro, 2026-08-15):
  *«siempre que no hay contexto directo o literal del problema/ángulo en el hook (hasta primeras
  8 palabras), debes añadir texto en pantalla»*. Es **decisión de EDICIÓN, no de guión** — el
  hook viral se conserva tal cual y el cartel pone lo que falta. Se decide **leyendo las primeras
  8 palabras** (test: tapá el resto, ¿se entiende de qué habla?), va **entre subs y fx**, dura
  2-3 s y **sale**, con `texto_pantalla.py --estilo blanca` — el texto es el síntoma o el ángulo,
  corto y literal, sin tapar cara ni prop. Lo piden por construcción los hooks de
  frase-que-me-dijeron, pregunta suelta, escena, número seco y BOF. `RUNBOOK-EDITAR-ADN.md`
  PASO 5.bis · memoria `hook-sin-contexto-lleva-cartel`.
- **EL HOOK Y EL CTA PUEDEN IR MÁS RÁPIDOS QUE EL CUERPO** (2026-08-15, declarado en R43-c9): el
  motor entrega todos los clips al mismo ritmo tranquilo, y ahí el hook pierde captura y el CTA
  suena a que la pieza ya terminó. **`build.py` no tiene parámetro de velocidad**: se acelera el
  **clip fuente antes del job** (`setpts=PTS/1.08` + **`atempo=1.08`**, que conserva el tono),
  **tope 1,09×**, marcando el archivo (`_x108.mp4`) y **re-transcribiendo** después. Sólo hook y
  CTA. `RUNBOOK-EDITAR-ADN.md` PASO 3.bis · memoria `cadencia-hook-y-cta-mas-rapidos`.
- **Overlays/texto en pantalla:** estático (sin animación), NUNCA tapar caras, dentro del SAFE
  ZONE de IG (y 230-1460, texto bajo x≤980, margen 35); PIPs de esquina exentos. Verificar frames
  post-render SIEMPRE. Memoria `overlays-sin-animacion-sin-tapar-caras`.
- ⛔⛔ **LOS CAPTIONS/SUBTÍTULOS JAMÁS SOBRE LA CARA** (Leandro, 2026-09-19, «regla dura durísima»).
  La banda del subtítulo va **SIEMPRE debajo del mentón** (en el pecho). El `mv` del sub **no se
  asume**: el mismo valor queda bien en un avatar encuadrado alto y **cae en la cara en uno bajo**
  —el cuerpo compuesto de A7doctora tenía el sub en la boca casi todo el video porque el smartboard
  la empuja abajo—. Se decide por pieza; si cae en la cara, se re-quema desde el `av_nosubs` con
  `mv` más bajo (A7doctora `965→600`) y se copia al banco. Gate `qa_caption_face.py <con_subs>
  <av_nosubs>`: detecta el caption por **DIFERENCIA** (no por brillo —confunde smartboard/ventana—
  ni por el `mv` —subs.py lo transforma—), lo compara con el mentón, e ignora el tercio superior y
  exige persistencia ≥30 % de frames; requiere el par ALINEADO (recién re-quemado). Árbitro final:
  mirar el frame. Memoria `captions-jamas-sobre-la-cara`.
- **⛔ EL CARTEL DE TEXTO EN PANTALLA — LA FICHA ENTERA** (Leandro, 20 y 21-08). Cuatro reglas
  duras y una de contenido; el detalle operativo está en `RUNBOOK-EDITAR-ADN.md` PASO 5.bis.
  · **≤ 5 PALABRAS** — vive 2-3 s y compite con la cara, la voz y los subtítulos: en tres segundos
    nadie lee seis palabras **y** mira a la persona. Al darlo de alta, **4 de 5 carteles ya
    entregados se pasaban**.
  · ⛔ **VA ARRIBA DE LA CABEZA Y AL 80 % DEL ANCHO** (Leandro, 2026-08-30: *«el texto que vaya
    por encima de la cabeza y más grande — 80 % de width 9:16»*). **Cambia el default**: la banda
    mentón↔subs deja de ser el lugar por defecto del talking-head y el cartel se sienta sobre la
    cabeza. Y **el ancho es el objetivo, el cuerpo se calcula para llegar a él** (`--ancho-pct`,
    default 80 = 864 px): antes se fijaba `--fs` a ojo y el ancho salía de cuántas palabras
    tuviera el texto, así que dos carteles con la misma letra quedaban de anchos muy distintos y
    ninguno llenaba el cuadro.
    ⛔ **Y EL ALTO TIENE TOPE: 240 px** (`--alto-max`, 2026-08-31). El ancho objetivo hace crecer
    la letra hasta llenarlo, y con un texto corto eso da una letra enorme: «MAREO, ESTUDIOS
    NORMALES» llegaba a **fs 126 y 427 px de alto**, y en la banda del mentón **tapaba la maqueta
    del oído** — el prop que argumentaba la pieza. **El ancho es el objetivo; el alto es el
    límite.** Con el tope quedó fs 84 y 210 px, sobre el guardapolvo y sin tocar el prop.
    ⚠ **Un cartel de 3 líneas es la señal de que el texto es largo**, no de que la letra sea
    grande: se acorta el TEXTO antes que la letra.
    ⚠ **El ancho pedido manda sobre el safe zone superior**: sobre una cabeza que arranca en
    y≈400 el safe zone (230) deja **149 px** de alto y un cartel de 864 px no entra — achicarlo
    hasta que entre devuelve un cartel del 70 %, que es justo lo que se pidió cambiar. Se permite
    subir hasta **y=150** (`PISO_ARRIBA`), lejos del borde y del header de Reels. **Lo que no se
    negocia sigue siendo no tapar la cabeza**: si ni así entra, ahí sí se achica la letra.
  · *(histórico, hasta el 30-08)* **CUERPO 66** · **CENTRADO** en la banda mentón↔subtítulos
    (`--banda menton`): pegado al mentón deja todo el aire de un lado y se lee como si colgara de
    la barbilla.
  · **NO TAPA LA CABEZA.** El `--y 300` fijo era una suposición, no una posición: apoyaba sobre el
    pelo en los planos cerrados. El tool mide dónde arranca el pelo, achica la letra de a 4 puntos
    y si no entra arriba baja a la banda. ⚠ Si la cabeza arranca **por encima de y=230** no hay
    lugar físico arriba: va a la banda sí o sí.
  · ⛔ **EL TEXTO LLEVA EL ÁNGULO, NO SÓLO EL SÍNTOMA** (21-08). Cinco carteles decían «EL ZUMBIDO
    EN EL OÍDO» dos veces y «EL PITIDO EN EL OÍDO» una tercera: no agregaban nada que el hook no
    tuviera **y las tres piezas se veían iguales en el primer segundo**. Meta arma la audiencia
    leyendo el creativo — misma superficie = **una sola pieza en el retrieval**, y esa fatiga no
    aparece en el reporte. Cada cartel nombra el síntoma **desde el ángulo de SU pieza**, y se
    reparte la palabra del vocabulario (pitido · zumbido · ruido · silbido) para que diez carteles
    no se agrupen.
  · ⛔ **NUNCA TAPAR CARAS NI PERSONAJES — y en el ANIMADO el cartel va ARRIBA** (Leandro,
    2026-08-22). La banda mentón↔subs es el default porque **en un talking-head es pecho y ropa**;
    en un animado **ese mismo lugar es la cara del personaje**: en el c5 de R46 el cartel se sentó
    en y 866-1035, que era exactamente la cara del glóbulo rojo. Va con **`--banda arriba`**, sobre
    el fondo (ahí quedó en y 264-433, despejado del glóbulo y de la persona que duerme).
    Y lo mismo en **PIZARRA/PIZARRÓN**: ahí la banda cae sobre el dibujo — en la c5 de
    R44-CONCIENTIZACIÓN cortaba el cuarto casillero con la guarda en verde. **`--banda
    menton` es el default de un TALKING-HEAD y nada más**: si la mitad de abajo del cuadro
    tiene algo que argumenta, el cartel va arriba y la banda se elige mirando el frame.
    ⚠ **«No tapa la cabeza» NO es «no tapa a nadie».** La guarda mide con un detector de caras
    haar, que **no ve un personaje 3D ni una persona de espaldas**: en el c5 pasó en verde tapando
    una cara. En toda pieza que no sea un talking-head frontal, el lugar del cartel **se mira en el
    frame** antes de quemarlo. Al re-entregar, el `fx_pass` va al **mismo nombre**.
  ⚠ **Se VERIFICA por diferencia, no por color:** la caja se aísla restando el video con cartel
  contra el de antes. Buscar «filas casi blancas» se come un pulóver crema y una mesada de mármol
  —150 px de error— y **reportó que las cinco tapaban la cabeza cuando ninguna lo hacía**.
  ⚠ **Y el detector de cabeza toma objetos como caras:** en una pieza tomó el frasco y la notebook
  del escritorio, concluyó que no había banda y tiró el cartel **encima de los subtítulos**. El
  filtro de fantasmas por frecuencia no lo atrapa porque **el objeto está quieto y aparece en
  todos los frames**; ya se descartan las caras del tercio inferior.
  Memorias `cartel-no-tapa-la-cabeza` · `gate-que-no-ve-el-caso-que-importa`.
- ⛔⛔ **LA CARD DE COMENTARIO NUNCA TAPA NI LA CARA NI EL SUBTÍTULO** (Leandro, 2026-09-17:
  *«los comentarios nunca deben tapar ni cara ni caption»*). En toda pieza QA-comentario la captura
  del comentario se ancla en una **BANDA LIBRE** —arriba de la cabeza (`SAFE_Y[0]`→pelo) o abajo del
  mentón—, y esa banda **termina ANTES del piso de los subtítulos**: el caption es un TOPE igual que
  la cara, no se pisa ninguno de los dos. Es la medición de `cartel-no-tapa-la-cabeza` aplicada a la
  card. Si ninguna banda la aloja sin invadir cara o caption, se **recorta al bbox → se escala → se
  REDIBUJA** a la proporción de la banda (nunca se resuelve tapando), en ese orden, y **se verifica
  por frame**. Salió de revisar R60 noche, donde un fork la puso sobre la cara/los subs. Memoria
  `card-alta-se-recorta-y-escala`.
- ⛔ **LOS TRES ESTILOS DE KARAOKE, NUMERADOS** (Leandro, 2026-08-30): para alternar dentro de una
  tanda se piden **por número** (`"estilo": "1"`) y **los tres llevan karaoke** — lo que cambia es
  la fuente y el color de la palabra activa:
  | # | fuente | karaoke |
  |---|---|---|
  | **1** | Poppins + silueta | **amarillo** puro `&H00FFFF` |
  | **2** | Poppins + silueta | **naranja** `&H007AFF` |
  | **3** | Montserrat MAYÚSCULAS, contorno fino | **amarillo** puro |
  ⚠ **El color va en BGR** (formato ASS), no en RGB: el naranja #FF7A00 se escribe `&H007AFF`.
  ⛔ **Dar de alta un estilo obliga a tocar TRES lugares**: el preset de `subs.py`, y las tablas
  **`SILUETA_DE`** y **`MINIMO_DE`** de `qa_contraste_render.py`. Si se olvidan las dos últimas el
  gate mide el estilo nuevo contra la vara de uno sin defensa — al estrenar el `3` le pidió silueta
  60 % a un estilo **cuya definición es no tener sombra**, y pasaba con 3,4:1 contra su umbral real
  de 3,0. Es el mismo agujero que ya había costado la corrida del 29-08.
⚠ **Existen además `caja`, `4` y `5` (subtítulo en caja / karaoke de caja roja-naranja, 2026-09-23)
  «por si acaso»: NO se usan al editar salvo pedido explícito.** Memoria `estilos-caja-existen-no-se-usan`.
⛔ **LOS CUATRO ESTILOS DE SUBTÍTULO — la lista es CERRADA y se piden por NOMBRE** (Leandro,
  2026-08-23; `montserrat2` el 2026-08-28). En el job va **`"estilo"`** y el preset fija fuente,
  contorno, sombra, karaoke y **tracking** de una; antes eran **cinco campos sueltos** (`font`,
  `sub_bord`, `sub_shadow`, `shadow_style`, `karaoke`) y cualquier mezcla era posible, así que
  «el estilo» no existía como objeto: existía como costumbre. `armar_job.py --estilo <x>` ·
  `subs.py` **imprime el que quemó**.

  | estilo | fuente | caja | contorno | sombra/contraste | karaoke |
  |---|---|---|---|---|---|
  | **`montserrat2`** — ⭐ **EL ESTÁNDAR**, default | Montserrat Bold | sentence-case | **ninguno** | **silueta base 0,23**, que el gate sube por pieza | **no** — y **tracking −12 %** |
  | **`poppins`** — el ex `u7` | **Poppins Bold** | sentence-case | **ninguno** (`\bord0`) | **SILUETA** completa: 3 capas negras difusas que abrazan cada letra (bord 8/14/16 · blur 20/40/60 · a08/a08/a45) | a criterio de la pieza (~1/3 del lote) |
  | **`montserrat`** | Montserrat Bold | **MAYÚSCULAS** | **fino (2)** | **ninguna** | **sí**, amarillo puro `&H00FFFF` |
  | **`inter`** | Inter Bold *display* | sentence-case | **ninguno** | **ninguna** | **no** |

  ⭐ **`montserrat2` PASA A SER EL ESTÁNDAR y `u7` PASA A LLAMARSE `poppins`** (Leandro,
  2026-08-28). El default de `subs.py` y de `armar_job.py` es `montserrat2`.
  ⚠ **`u7` sigue funcionando como ALIAS de `poppins`** — hay decenas de `job.json` entregados que
  lo piden por ese nombre y sin el alias `subs.py` moriría en cada re-render viejo. Verificado:
  un job con `"estilo": "u7"` imprime `estilo: poppins`.
  ⚠ **El estándar lleva una silueta BASE de 0,23**, no cero: sin ese piso, 7 de cada 10 piezas de
  R50 no pasaban el contraste. El gate (`qa_contraste_render.py`) la **sube** por pieza cuando el
  fondo lo pide — en R50 pidió 33 % en dos, 43 % en cuatro y 70 % en una.

  ⛔ **`montserrat2` es el estilo de BLOQUE** (Leandro, 2026-08-28): blanco pelado y el espaciado
  entre letras apretado a **−12 % del cuerpo** (`\fsp −16,1` a fs 134). A ese valor las letras se
  tocan en casi todos los pares y la palabra se lee como una sola mancha — **está elegido así**.
  ⚠ **Si Leandro pide «un poco más separado», el valor es −8 %**: `"tracking_pct": -8` en el job,
  que es el más bajo donde cada letra conserva su forma (medido por componentes conectadas: a
  −6 % ya se pegan «sc» y «pe»; a −7 % se suma «nd»).
  ⚠ **El tracking entra en la MEDICIÓN, no sólo en el quemado.** Es el espejo de la trampa de las
  mayúsculas: allá el texto quemado es más ancho que el medido y los carteles se pasan; acá es más
  angosto, así que sin corregir el chunker `fit_fs` baja el cuerpo sin necesidad — justo lo
  contrario de para qué se aprieta la letra.
  ⛔ **Y el tracking NO se le aplica al espacio entre palabras.** `\fsp` encoge todos los avances,
  el de la barra espaciadora incluido: en el primer quemado real «Te muestro» salió **«Temuestro»**
  y el renglón entero se leyó como una sola palabra. El espacio se devuelve a su ancho natural
  apagando el fsp sólo en ese glifo. Se ve en el ASS: `Te{\fsp0} {\fsp-16.1}dijeron`.
  ⛔ **`Fontsize` DE ASS NO ES EL `size` DE PIL, Y EL `\fsp` VA EN PÍXELES DE PANTALLA** (28-08).
  Medido: `Fontsize 134` en libass dibuja la letra del tamaño que PIL dibuja a **86** — 1,56× más
  chica. Todo lo que `subs.py` mide está en **espacio PIL** y es consistente entre sí; el `\fsp` lo
  consume libass en **píxeles de pantalla**. Sin convertir, el mismo «−12 %» salía **1,56× más
  apretado en el video que en la muestra**. Constante `PIL_A_PANTALLA = 0,642`, con `_fsp()` para
  medir y `_fsp_ass()` para emitir.
  ⛔ **Y UNA MUESTRA DE SUBTÍTULO NO SE HACE RE-IMPLEMENTANDO EL RENDER.** Las hojas de PIL son una
  segunda implementación del motor y derivan sin que nada falle — acá derivaron 1,56×. La muestra
  va con **`muestra_subs.py`**, que quema con el mismo `subs.py` y el mismo libass que el
  entregable; **`--negro`** (28-08) lo hace sobre fondo negro para juzgar la tipografía sola.
  ⚠ Y esa hoja tiene su propia trampa: **sobre negro los cuatro estilos se ven bien**, y lo que los
  separa es cómo aguantan un fondo claro. Para decidir hacen falta las dos.
  ⚠ Hereda el problema de `inter`: **sin contorno ni sombra**, el blanco se pierde sobre fondo
  claro. Va en fondo oscuro o parejo y **se mira por frame** antes de entregar.

  ⚠ **La MAYÚSCULA del `montserrat` se aplica ANTES de medir** — es más ancha, y aplicarla después
  dejaría al chunker y al tamaño uniforme midiendo un texto distinto del que se quema. Costo medido
  sobre 24 piezas: **4 bajan de fs 134 a 127** (−5 %), siempre por **MICROCIRCULACIÓN** (1468 px
  contra los 1400 de presupuesto); las otras 20 quedan en 134. `subs.py` imprime el fs real.

  ⚠ **`inter` es el único sin ninguna defensa de legibilidad**: va en fondo oscuro o parejo y **se
  mira por frame**. Medido sobre la banda del subtítulo, el material va de **luma 76** (R47-c3, la
  remera oscura centrada) a **137** (R46-ad8, camisa celeste) — en el extremo pálido el blanco
  pelado es el que se pierde primero.
  ⚠ **La trampa de Inter, que se rompe en silencio:** el banco no trae `Inter-Bold.ttf` sino
  `Inter_18pt/24pt/28pt-Bold.ttf`, y la familia interna se llama **«Inter 28pt»**. Con
  `Fontname: Inter` libass **no la encuentra, cae a otra fuente y no falla** — el video sale con
  otra tipografía y nada avisa. `subs.py` toma el óptico más grande (display) y **lee el `Fontname`
  del propio TTF**, así que vale para cualquier familia futura.
  **Muestra:** `python muestra_subs.py "<proyecto>/adN"` quema los tres con el motor real (mismo
  libass que el entregable) y devuelve la comparativa + la banda a tamaño real, en **el frame más
  claro del tramo** — el peor caso, elegido midiendo la luma, porque buscar el frame lindo esconde
  justo el defecto que la muestra tiene que mostrar. Memoria `subs-los-tres-estilos`.
- **EL ESTILO DE SUBTÍTULO SE DECLARA POR PIEZA EN EL GUIÓN** (2026-08-15): la tanda trae una
  tabla **ESTILO DE SUBTÍTULO POR PIEZA** y el campo `subs` del `_pdf-*.json` — al editar **se
  lee, no se elige**. **R43 va ENTERA en karaoke de coloreo** (16-08: *«no quiero ningún video
  karaoke-bold, hazlos karaoke como los otros»*), alternando amarillo y naranja para que no
  queden dos consecutivas iguales. ⚠ **El amarillo es PURO `&H00FFFF`, nunca el crema
  `&HA0E9FF`** que traía el motor de default: el pastel se lava contra la piel y la ropa clara
  y deja de marcar la palabra (corregido en `subs.py`, vale para toda tanda). ⚠ **La caja NO va
  sobre piezas con gráfico o rótulo en cuadro** —pizarra, pizarrón, frascos/vasos rotulados,
  carteles de edición—: compite con el dibujo y tapa lo que argumenta; ahí va el coloreo. ⚠
  **`karaokebold.py` se perdió** (vivía en un scratchpad): se reconstruye desde la memoria
  `subs-karaokebold-fondo` y se guarda en `edicion-aroll/scripts/`. `RUNBOOK-EDITAR-ADN.md` PASO 5.
- **Subs — en `concepts` van NOMBRES, no la palabra del síntoma** (2026-08-18): un `concept` se
  capitaliza **siempre**, también a mitad de oración, así que sólo entran patología, activo o
  término técnico (**tinnitus**, **microcirculación**). Con «pitido» y «zumbido» adentro salía
  *«Escuchás un Zumbido y no se lo contás»* — se lee como error de tipeo, y el destaque ya lo hace
  el karaoke. Corregido en `armar_job.py` y en el default de `subs.py`; salió en R45-c5 y c9.
- **Subs — fix dict antes del build:** Whisper falla en ingredientes/marca → corregir "Ginkgo,
  Melisa, Selenio, Vitamina B6, Vitamina B12, Vitamina D3, Mentra" en el timeline antes de renderizar.
  ⚠ **La fórmula cambió el 2026-08-12**: salieron L-Teanina, Hesperidina, Fosfatidilserina y Zinc.
  El dict conserva los viejos porque el material YA GENERADO los dice.
  ⚠ `"mientras"→"mentra"` **solo en las piezas que nombran la marca**: en el c7 de R34 convirtió
  *«mientras tapás un ruido»* en *«Mentra tapás»*. Lo ambiguo (*«yo ni se»*→sé,
  *«no esperé vos»*→esperes) no se resuelve por diccionario: se parchea en el `timeline.json`
  entre el build y los subs.
- **Subs — UN CARTEL NUNCA CRUZA EL PUNTO:** si la oración cierra, el cartel termina ahí y la
  siguiente arranca aparte (nada de `ventilador anda` = fin de una oración + arranque de otra).
  Va en `subs.py`, junto con el pase que evita los carteles de **una sola palabra**. Memoria
  `subs-un-cartel-una-oracion`.
- **`xfade` de UN FRAME = video truncado, en silencio.** ffmpeg sale con rc=0 y sin warning. Las
  uniones sin transición **se concatenan**, no se xfadean; `build.py` agrupa en bloques y corta con
  error si la salida no da el largo esperado. Memoria `xfade-un-frame-trunca`.
- **Si la pieza testimonia un cambio, el a-roll es el DESPUÉS** (2026-08-09): cara descansada y
  los props de lo que ya no usa **apoyados sin usar**. El ANTES no se pierde: entra por **b-roll
  en `ugc, iphone selfie shot`** en los bloques que hablan del pasado — filmado por él con el
  teléfono, que es lo que lo hace orgánico. Memoria `avatar-estado-sigue-el-arco`.
- **Lámina / póster / pizarra / gráfico: o el texto va escrito ENTERO y en español, o se
  declara SIN NINGÚN TEXTO NI RÓTULO** (2026-08-09). «Rótulos demasiado chicos para leerse»
  no funciona: el motor los escribe igual y **en inglés** — R38-c6 «Sleep Stage», R36 «THE
  INNER'L EAR», winner l1 «INTERNAL HATRED». Lo corta `qa_prompts_imagen.py`.
  Memoria `image-prompt-texto-espanol`.
- ⛔ **LA POSICIÓN DE CÁMARA SÍ SE DECLARA — deroga en parte la regla de abajo** (Leandro,
  2026-09-22, sobre R64/R65): *«replica la posición de la cámara: distancia con respecto al
  avatar, hasta qué parte del cuerpo se ve, altura de los ojos o pecho o cuello o barbilla»*.
  **Son dos cosas distintas y estaban en la misma bolsa**: la POSICIÓN DE CÁMARA (distancia ·
  recorte del cuerpo · altura del lente) **se declara siempre**; lo que sigue prohibido es la
  **COMPOSICIÓN** —tercios, bordes del cuadro, `subject a la izquierda`—, que es lo que el motor
  no obedece. Al replicar una referencia, el encuadre es lo primero que se copia: es lo que hace
  que la pieza se parezca al original.
  ⚠ **Y el FONDO se nombra SIN DETALLAR cuando no es protagonista**: *«en consultorio»*, no
  «consultorio con lámina del oído y escritorio» — *«si detallas mucho, Nanobanana le da mucha
  importancia a eso en la imagen»*. Es la misma regla de «los elementos compiten», aplicada al
  lugar. Si el fondo SÍ argumenta (los estantes de la farmacia), ahí se describe.
  ⛔ **LA LÁMINA/PIZARRA SE TRANSCRIBE: QUÉ DICE, NO CÓMO ESTÁ DIBUJADA** (Leandro, 2026-09-22).
  Es el **límite de la regla de arriba, y me la comí**: en R64·c1 reduje la pizarra «Anatomía del
  oído» a *«en consultorio»* **citando esta misma regla**, con `no text.` — le pedí al motor que
  no escribiera lo único que el cuadro debía decir. El criterio no es fondo-vs-sujeto: es **si el
  elemento pesa en el encuadre**; una lámina detrás de una autoridad pesa siempre. **Sin
  declararla el motor la llena EN INGLÉS** —tinn2 trae «EAR ANATOMY», vid7 su póster entero—, así
  que **se ADAPTA al español y al ángulo**, y todo prompt con texto cierra con **`TEXTO SIEMPRE
  EN ESPAÑOL`** + el veto de sinónimo. Dos ramas: **rótulos enteros en español, o NINGÚN RÓTULO**.
  ⛔⛔ **Pero va el TÍTULO y los RÓTULOS, nada más** (*«recortá considerablemente lo que
  corresponde al dibujo»*). **Verificado con el A/B**: describiendo el dibujo —técnica, colores,
  «subrayado en rojo», «rótulos con flecha»— **la pizarra se come el cuadro**, el médico queda
  chico y el dibujo sale **garabateado**: 18 palabras que compran un defecto. Es «los elementos
  compiten» dentro del elemento. Forma: *«Detrás, una pizarra con un dibujo del oído, el título
  «Anatomía del oído» y los rótulos «Oído externo»…»* (43→25 palabras).
  ⭐ **Y ACLARA QUÉ MIDE EL TOPE DE 40: la DESCRIPCIÓN, no el largo** — *«es para que no te
  explayes en temas que deben ser mencionados y no detallados; mucho enfoque en algo lo hace el
  protagonista»*. Cumplir una rompía la otra, así que **no cuenta lo que no elijo yo**: la
  cláusula del cartel y la guarda de idioma. El resto sigue contra 40 y sigue cortando (explayarse
  en el ambiente da 81 → rojo). `qa_prompts_imagen.py::_descripcion` imprime los dos números.
  Memoria `lamina-de-fondo-se-transcribe`.
  `qa_prompts_imagen.py` ya no corta por altura de cámara ni por recorte corporal (sí por
  composición). Memoria `posicion-de-camara-se-declara`.
- **EL PROMPT DE AVATAR NOMBRA ELEMENTOS, NO EXPLICA POSICIONES** (2026-08-12; ⚠ **la parte de
  cámara quedó derogada arriba el 2026-09-22**): lleva **la
  persona · EL elemento que la pieza necesita que se vea · la luz**, y el orden ES la prioridad —
  *«persona sentada junto a audiómetro»*. **Fuera** «de la cintura para arriba» y todo encuadre
  por parte del cuerpo, los tercios, los bordes del cuadro, `subject a la izquierda`,
  `camera at eye level`, «a la altura de la cabeza». Nanobanana **no compone por instrucción**.
  **Y los ELEMENTOS FÍSICOS compiten:** *«cuando nombrás "agarrado de otra silla" o "gran
  ventana", Nanobanana le da un lugar importante y el audiómetro se ve muy pequeño»* — nombrar un
  objeto ES pedirlo, así que el ambiente lo trae el lugar («en una cabina de audiometría») y lo
  secundario que importe de verdad va como **b-roll**. ⚠ **La luz NO compite**: describirla es
  válido mientras sea mínima (`luz de cabina pareja y fría`, `luz de mañana cálida`); lo único
  prohibido es nombrar su **fuente** como objeto («entrando por un ventanal»). Es objeto vs.
  cualidad, no cantidad de texto. Sigue declarándose pose y mirada. Lo corta `qa_prompts_imagen.py`; **los prompts sin persona mirando a cámara (b-roll,
  producto, 3D) no cambian**, incluido el close-up obligatorio del producto.
  Memoria `prompt-avatar-elementos-no-posiciones`.
- **EL TORSO DEL QUE HABLA VA HACIA CÁMARA** (2026-08-12): *«siempre torso hacia cámara, no gira
  la cabeza por sobre el hombro»*. **Veo sostiene el opening frame**, así que un cuello torcido
  queda torcido los ocho segundos. Aparecía por querer dirigir la puesta —girar a la persona hacia
  el prop—, que es justo lo que la regla de arriba elimina: el prop **se nombra al lado**
  (`sentada junto al audiómetro`), y si es chico va **en la mano**. Lo corta
  `qa_prompts_imagen.py`: rojo con *por encima del hombro* / *girando la cabeza*, y con *tres
  cuartos / perfil / costado / espaldas* **+ mira a cámara**. Un b-roll de espaldas que NO mira a
  cámara sigue siendo válido. Memoria `avatar-torso-hacia-camara`.
- **Prompt de B-ROLL / producto / 3D: POSE · MIRADA · ENCUADRE · MANOS** (2026-08-03, acotado el
  2026-08-12 a lo que NO es avatar): *sentado/parado/apoyado* · *mirando a cámara o adónde* (si no
  hay nadie, **«nadie en cuadro»**) · el encuadre · qué hay en las manos. La escala es general ·
  medio · **cerrado (cintura para arriba)** · cercano (cabeza y hombros llenan el cuadro) · macro.
  ⚠ **Esto ya NO rige para el prompt del que habla** — ése va por la regla de arriba, sin encuadre
  ni manos. Se verifica: `python qa_prompts_imagen.py <bloques>.md <PRODUCCION>.md`.
  Memoria `prompt-imagen-pose-mirada-encuadre`.
- **COMPARATIVA: enfrente va LO QUE LA GENTE YA COMPRÓ, con nombre** (2026-08-15, R43-c8):
  cuando la pieza enfrenta **tres productos de terceros contra el gotero Mentra**, esos tres son
  **el más conocido para cada caso** —`MELATONINA` para dormir · `MAGNESIO` para los nervios ·
  `GINKGO` suelto para la circulación—, **nunca frascos genéricos blancos con una etiqueta de
  función**: el que mira tiene esos tres en su mesita y los reconoce al instante. Y los **envases
  van distintos entre sí** (frasco de farmacia ámbar · pote alto con tapa negra · caja verde de
  herbolario), porque tres blancos iguales se leen como uno solo y la comparación desaparece.
  ⚠ **El giro va en el que SÍ apunta bien**: al ginkgo no se lo descarta («no sirve») sino que se
  le reconoce el acierto y se muestra el límite —*«solo, sin los que lo sostienen, no alcanza»*—,
  que es exactamente lo que el gotero resuelve; a los otros dos también se les reconoce lo que sí
  hacen. El estado se lee sin audio: el descartado queda **acostado** sobre la mesa.
  Los de terceros **se describen** (si no, el motor los dibuja iguales al nuestro) — el gotero
  Mentra sigue nombrándose y nada más. `qa_prompts_imagen` exime la descripción cuando el prompt
  nombra al gotero Mentra junto a un envase de tercero (genérico · de farmacia · herbolario ·
  melatonina · magnesio · ginkgo).
- **⛔ ANIMADO = RENDER 3D ESTILO PIXAR **CON PERSONAJE**, NO UN ESQUEMA** (Leandro, 2026-08-20:
  *«cuando es animado, es 3d pixar render + personaje»*). Si la Matriz dice ANIMADO, la imagen
  madre lleva **el personaje declarado**: personificado / antropomorfo, **con ojos y boca
  expresivos**, estilo pixar. Un `3D digital representation` de un órgano es el OTRO formato —
  mecanismo—, y se cuela porque el tema es el mismo.
  **Y el personaje ES LA COSA REAL** —la venita, el nervio, la hoja de ginkgo—, no una mascota
  al lado: así mostrarlo **es** explicar el mecanismo y no queda nada que traducir después
  (`personificación`, no analogía → [[guion-educacional-directo]]).
  ⛔ **Y ES UN ELENCO QUE HABLA: UN PERSONAJE Y UNA IMAGEN POR BLOQUE** (Leandro, mismo día:
  *«el animado es el personaje/personajes hablando, no voz en off»* + *«debe ser múltiples
  personajes, cada personaje entra por bloque y habla; debes crear múltiples imágenes»*). Nada de
  voz en off: la madre y las derivadas van en **`perfect lipsync`**. Y nada de una imagen para toda
  la pieza — con once bloques van **once imágenes**.
  **La forma que funciona: un escenario continuo donde los personajes se SUMAN.** Cada derivada es
  un cambio MÍNIMO —entra alguien, o cambia el estado de uno— y la escena nunca se rehace; así el
  motor mantiene el elenco parejo de punta a punta.
  ⚠ **Y cada bloque va en la VOZ del que lo dice.** Es el arrastre que nadie ve venir: la pieza 5
  de la tanda FRÍO tenía cuatro bloques en tercera persona —el cerebro decía «el cerebro no recibe
  menos», las vitaminas decían «me sostienen», que era la línea del nervio—. Puesto en boca de su
  propio personaje, eso suena a que habla de otro: **es la huella de que el guión se escribió para
  una voz en off**. Al pasar una pieza a animado, ese es el primer barrido.
  ⛔ **Y EL FONDO ES UN LUGAR, NO UN VACÍO** (Leandro, 2026-08-20: *«que el fondo sea algo, no un
  vacío; que tenga que ver con un común espacio del personaje»*). Nada de «fondo neutro oscuro»:
  el elenco tiene **un espacio común donde vive**, y ése es el escenario. En la pieza 5 de la tanda
  FRÍO es **la almohada de una cama con luz de mañana y, al lado, la oreja de alguien que duerme**
  (Leandro, 20-08): el glóbulo rojo apoyado ahí, la cóclea asomándose del conducto, el nervio
  detrás de la oreja, el cerebro por encima. **Escena de DÍA** — la cama con luz de mañana no
  choca con la prohibición de guiones de noche, y no hace falta la penumbra para que se entienda.
  ⚠ **EL ESPACIO SE ELIGE POR DÓNDE SE VIVE EL PROBLEMA, NO POR DÓNDE MEJOR SE EXPLICA.** Costó
  tres intentos y ése es el aprendizaje: el **interior del oído** era el que más explicaba (el
  fondo ERA el mecanismo) y quedó descartado; la **mesada de la cocina** era la más reconocible y
  también; ganó **la almohada**, que es donde el que mira efectivamente escucha el pitido. En frío
  inconsciente el espacio tiene que hacer que se reconozca, no que entienda: entender viene
  después. Corolario: **si el lugar hay que explicarlo, es el lugar equivocado.**
  ⚠ **Dar lugar cambia dos cosas más:** el **encuadre** deja de ser cerrado (si el fondo argumenta,
  tiene que verse: personaje adelante, lugar detrás con profundidad), y el **elenco** se revisa
  contra el lugar — un personaje llamado «el oído interno» parado ADENTRO del oído es recursivo;
  el residente correcto era **la cóclea**, que además ya estaba en el escenario y sólo tuvo que
  abrir los ojos.
  ⚠ **Y cada personaje lleva SU voz** (`[UGC, MALE, 50, …]` distinto por personaje): un elenco de
  seis hablando todos con la misma voz de mujer de 46 deshace el elenco en el primer corte.
  Lo corta `qa_prompts_imagen.py`; al darlo de alta marcó la pieza 5 de la tanda FRÍO (decía
  ANIMADO y estaba prompteada como diagrama). Memoria `animado-es-pixar-con-personaje`.
- **⛔ TODO PROMPT DE IMAGEN VA EN 40 PALABRAS COMO MÁXIMO** (Leandro, 2026-08-20). Se cuenta
  **lo que se pega en el motor**: en la madre, lo de adentro de los backticks (la etiqueta
  `Nanobanana Pro:` es contabilidad nuestra); en una derivada, el texto entero **con su
  «Sobre «X»:»**, que sí es instrucción.
  ⚠ **Lo que empuja un prompt arriba del tope casi nunca es lo que se ve.** Son (a) **las
  GUARDAS** —«rótulos que dicen exactamente X, sin reemplazar ninguna palabra por un sinónimo y
  sin comillas» son 17 palabras— que se **comprimen, nunca se eliminan**, porque son lo que impide
  que el motor escriba otra cosa; y (b) **la CONTABILIDAD** —un nombre de imagen de siete palabras
  se paga en CADA derivada que cuelgue de él—. Con nombres de imagen de **una palabra** el
  presupuesto vuelve solo al contenido: ése es el arreglo estructural, recortar adjetivos no
  alcanza.
  **El orden al escribir:** estilo · lugar · personaje · quién habla · acento de color · los
  cierres `no text. no ui. no blur.` — y recién ahí el ambiente, que es lo primero que se cae.
  Lo corta `qa_prompts_imagen.py` (`TOPE_PALABRAS = 40`).
  ⚠ **El corpus es anterior a la regla**: R44 pasa 27 de 28 prompts, R45 52 de 55, R46-FRIO 44 de
  47 — y R45 ya está filmada, así que ahí el prompt mide el pasado. Aplicarla hacia atrás es una
  decisión, no un arreglo automático. Memoria `prompt-imagen-40-palabras`.
- **El frasco se NOMBRA, no se describe** (2026-08-09): en cualquier prompt va **«frasco de
  gotero Mentra»** y nada más — sin *ámbar*, sin *etiqueta clara*, sin *texto demasiado chico
  para leerse*. Describir la etiqueta es lo que le da al motor material para inventarla, y
  además cada tanda salía con un frasco distinto. Lo que sí se declara es el **estado**
  (empezado, cerrado, todavía en la caja). Lo corta `qa_prompts_imagen.py`. Memoria
  `frasco-se-nombra-no-se-describe`.
- **Prompt de avatar (imagen):** `ugc, iphone shot.` + características + `Gotero MentraLabs en mano`
  (si aplica) + `no text.`

## Tooling propio (scripts Python)
⛔ **El detalle de cada script propio (qué hace, flags, cuándo corre en el pipeline) se movió a
`TOOLING.md`** para bajar CLAUDE.md del límite. **Leer `TOOLING.md` antes de usar un script que no
recordás de memoria.** El gate único sigue siendo `python qa_reno.py guiones/R<NN>-<DIA>/`.
## Dónde vive cada renovación
**Una tanda = una carpeta: `guiones/R<NN>-<DIA>/`** con TODO su papeleo junto (guión · bloques de
avatar · producción · VO · b-roll · config del PDF). Los nombres de archivo no cambiaron —siguen
siendo `mentra-rNN-<dia>-*`—, solo viven adentro de su carpeta.
⛔ **EXCEPCIÓN: el PDF de presentación va SIEMPRE a `Downloads/`** (2026-08-13) — es el único
archivo de la tanda que se abre y se manda por fuera del repo, así que vive donde se lo busca.
Lo **fuerza `pdf_reno.py`** ignorando el `"out"` del config (hay 15 configs viejos apuntando a la
carpeta de su tanda y no hay que tocarlos), y **`ordenar_renovaciones.py` ya no lo mueve** — era
el que lo metía adentro, así que sin eso el orden se deshacía en la corrida siguiente.
Memoria `presentacion-pdf-guiones`.
El índice de todas las tandas, con estado y qué videos faltan, es **`guiones/_RENOVACIONES.md`**.

⛔ **LOS PROYECTOS DE CLIPS SE BORRAN AL CERRAR, Y ESO CAMBIA QUÉ SE PUEDE REHACER** (2026-08-26,
Leandro: *«elimina del dispositivo las 6 renovaciones más antiguas»* · *«ya están en un drive»*).
Se borraron del disco **R35, R40, R41, R42, R46 y R47** (12,6 GB) — y R29-R34 y R36-R39 ya no
estaban. **De una tanda cerrada sobreviven en el disco tres cosas y ninguna es un clip:** el
entregable en `FINAL CLAUDE/`, el guión en `guiones/R<NN>-<DIA>/` y el **b-roll publicado** en
`_EXCLUSIVOS/` — que es exactamente para lo que existe el paso de copiar el b-roll al banco al
cerrar. Todo lo demás vive en el Drive del cliente.
⚠ **Consecuencia operativa:** re-editar una pieza vieja **ya no es correr `build.py` de nuevo** —
hay que bajar sus clips del Drive primero. Un `job.json` viejo apunta a rutas que no existen.
Antes de prometer un retoque sobre una tanda cerrada, mirar si su carpeta sigue en `Downloads/`.

**Lo que NO se movió:** los clips y proyectos de edición (`Downloads/<PROYECTO> MENTRA/adN/`) y los
videos finales (`Downloads/FINAL CLAUDE/`) — pesan GB y los `job.json` guardan rutas absolutas.
Cada carpeta de proyecto tiene un **`_QUE-ES.md`** que dice de qué tanda es (los nombres no lo
dicen: `DOM2 MENTRA` es R33, `SAB1 MENTRA` es R32, `RENO 27-7 MENTRA` es **R29**).

## Trabajo en curso (renovaciones)
⛔ **El estado vivo de cada tanda (R26 → R58: qué está entregado, qué falta, y las trampas de
cada una) se movió a `RENOVACIONES-ESTADO.md`** para bajar CLAUDE.md del límite de 150k chars.
**Leerlo al tocar cualquier tanda.** El índice maestro con estado sigue en `guiones/_RENOVACIONES.md`.
## Feedback de Gonza (llamada 16-08 · auditorías 09-08 y 01-08)
⛔ **Movido a `FEEDBACK-GONZA.md`** (2026-09-23, límite de 150k chars): método por ÁNGULO, tanda
100 % frío, reel de 247k, EGC, estáticos como cantera de ángulos, retención/picos, corpus de
winners y de competencia. **Leerlo al armar una tanda.**

## Reglas nuevas de esta semana (2026-07-25/26)
- **Transcribir SIEMPRE con Whisper `medium`**, nunca `base`: el transcript define el trim y `base`
  pierde el ancla `Corte` y trunca la cola de la toma. Memoria `whisper-medium-no-base`.
- **MFA (alineación forzada) instalado 2026-08-02** — `mfa_align.py` + `mfa_dict.py`, env conda
  `aligner`. Cuando el guión es conocido y el clip lo dice fiel, **no se transcribe: se alinea**.
  Whisper desvía **83 ms de media en el inicio de cada palabra** (solo 35 % dentro de ±50 ms) y
  confunde *jingo/ginkgo*; MFA no puede errar la palabra. Sirve para **subs, karaoke y gatillos de
  b-roll**; para el corte de cola no cambia nada (coincide con el VAD ±40 ms). Diccionario propio
  `mentra_es` con las 234 palabras del estudio que le faltan al de MFA. Memoria
  `mfa-alineacion-forzada`.
- **La imagen (Nanobanana/avatar) es el OPENING FRAME del clip de Veo**, y **Veo nunca escribe ni
  dibuja**: el grafismo ya viene resuelto en la imagen. Memoria `imagen-es-opening-frame`.
- **IMÁGENES DE UNA TANDA — el test primero:** *¿hay LIPSYNC/modulación de boca?* Sí →
  **a-roll**, lleva imagen declarada. No → **b-roll**, insert mudo, **lista aparte** (no es sobre el
  audio: una voz en off sobre alguien que no modula es b-roll, y un personaje animado que habla en
  cuadro va en `perfect lipsync`) (en A10 el frasco genérico
  va solo en cuadro: es b-roll). Por formato: talking-head **1** · animado **una por entrada de
  personaje o cambio de cuadro** · faceless **cero**. Una imagen por **cambio real de cuadro**
  —personaje nuevo, otro fondo, otro ángulo, otro encuadre—, ni de más ni de menos; lo que pasa
  DURANTE el clip lo hace Veo, no es imagen nueva. La derivada se escribe como **modificación
  anclada** (*«Sobre «X»: … Mismo encuadre, mismo fondo, misma luz»*) porque Nanobanana re-genera
  en vez de editar, y siempre describiendo un **estado**, nunca un proceso. Nombres **por
  característica** («Gotero con la B12»), nunca códigos; lo ya creado va sin prompt. El doc se
  ordena **por clip**, encabezado empezando por el bloque, con tabla índice y el b-roll al final.
  Memoria `variedad-imagenes`.
- **RÉPLICA = CALCO del guión** (2026-08-03): se trabaja sobre el **transcript completo** del
  original y se cambia **solo lo nuestro** — avatar, dolor nombrado, producto, solucionador,
  activos. El resto queda literal, muletillas y remates incluidos. Antes de traducir un personaje,
  **ver qué rol cumple**: el óxido nítrico de A11 es **el que resuelve**, no el culpable. El
  equivalente sale de `/marcas`: algo **del cuerpo** que decae y que **un activo nombrado repone**.
  Memoria `replicar-desde-el-hook`.
- **Un clip puede llevar VARIAS tomas cortas del mismo hablante** (2026-08-03): si un personaje
  tiene 2-3 intervenciones breves con **la misma imagen**, se generan en **un solo clip** —mientras
  la suma entre en el rango de fonemas— y se parten en la edición, con una **pausa larga** entre
  tramos. **Eso ES el bloque, no una nota al pie:** la entrada del doc va consolidada y la
  etiqueta declara los tramos (`[HOOK · 1/2 + LA EDAD · 2/2 + POR SEPARADO · 2/3]`);
  `sync_bloques.py` reparte cada tramo a su bloque del guión. Memoria `clip-agrupa-tomas-cortas`.
- **⛔ EL BLOQUE DE CTA NO ES OBLIGATORIO: si el penúltimo ya trae la oferta, la pieza cierra
  ahí** (Leandro, 2026-08-18 — *«los CTA son malos, y con los penúltimos bloques sirve»*, dicho
  sobre R45-c5 y c6, entregadas con 6 bloques y **sin regenerar nada**). El c5 termina en
  `[LA GARANTÍA]` y **no dice el link en ninguna parte**. Un bloque escrito **sólo** para decir el
  link no tiene contenido propio, se llena con una frase de identidad tibia y suena a que la pieza
  ya terminó: la garantía y la devolución **son** la oferta, y dichas desde el argumento pesan
  más. **Al escribir**, mirar el penúltimo antes de agregar el CTA; **al recibir los clips**, un
  `CIERRE · OFERTA` que no llegó es candidato a cerrar ahí, no un faltante automático.
  Memoria `cta-sutil-corto-variado`.
- ⛔ **`Expresiones:` ES UNA LÍNEA FIJA** (Leandro, 2026-08-19): **siempre**
  `Expresiones: tono tranquilo, gesticula activamente con manos.` — en todos los bloques, sin
  excepción, sin variar por bloque ni por avatar ni por lo que diga el texto. **No es un default
  del que se pueda salir: es la línea.** Dirigir el tono bloque por bloque es coreografía y el
  motor la interpreta distinto cada vez: la misma persona cambia de energía entre clips y la
  continuidad se rompe. Y **`gesticula activamente con manos` no es decorativo** — el a-roll del
  motor tiende a entregar manos quietas, y una persona hablando sin manos en un UGC vertical se lee
  como leída. Ya emitido por `armar_bloques.py`. Memoria `expresiones-linea-fija`.
- ⛔⛔ **EN SUSPENSO DESDE EL 2026-09-23, HASTA NUEVO AVISO: los bloques a generar van SIN relleno
  ni «Corte.»** y cierran con `At "<2 últimas palabras>" se calla 4 segundos. mujer habla cadencia
  muy rapida.` (clips de 10 s, con marca de agua → `scripts/marca_agua/`). Spec:
  `"generacion": "silencio"`. Memoria `generacion-silencio-sin-relleno`. Las dos reglas de relleno
  de abajo quedan para cuando se levante.
- ⛔ **EL RELLENO VA EN TODO BLOQUE QUE NO LLEGA AL MÍNIMO — no sólo en hook y CTA** (Leandro,
  2026-09-22: *«si los guiones de cada bloque no llega al mínimo de sílabas, debes añadir RELLENO
  luego de "Corte."»*). **Generaliza la regla de abajo**, que sólo nombraba hook y CTA porque son
  los que suelen quedar cortos. El motivo es el mismo y no depende de qué bloque sea: el motor
  **no ajusta la duración del clip al texto**, así que **cualquier** bloque corto sale arrastrado.
  ⚠ **Cuánto cambia en la práctica, medido en R64/R65:** con la regla vieja llevaban relleno **28
  bloques de 214**; con ésta, **153** — casi tres cuartos. Pasa cuando el texto no se escribe en
  casa: un guión del cliente partido en clips de ≤112 fonemas da bloques de 16 a 112, y la mitad
  no llega sola. **Se mide, no se estima**: audioline completo contra ~105.
  Sigue valiendo todo lo de abajo — el relleno parafrasea SU bloque, no aporta información nueva,
  y no dice nada que rompa una regla si el ancla fallara. Memoria `relleno-en-todo-bloque-corto`.
- ⛔ **EL HOOK Y EL CTA LLEVAN TEXTO DE RELLENO EN EL AUDIOLINE** (Leandro, 2026-08-19; ⚠ **ampliado
  el 2026-09-22 a todo bloque corto, ver arriba**): (*«en el
  hook y CTA, al ser cortos, debes añadir texto relleno en los audioline que complete los fonemas
  restantes»*). **No es una regla de copy: es de generación.** El motor **no ajusta la duración del
  clip al texto** —134 fonemas dieron 7,33 s y 86 dieron 6,20: el texto creció 56 % y el clip
  18 %—, así que un hook de 41 fonemas se entrega a **menos de la mitad de la cadencia natural**.
  No sale corto: **sale arrastrado**, y es el mismo defecto que hasta ahora se corregía acelerando
  el clip en edición (1,09×, memoria `cadencia-hook-y-cta-mas-rapidos`) — esto lo ataca en el
  origen.
  **La mecánica:** `Audioline: "<el guión real> Corte. <relleno>"`. El relleno va **DESPUÉS del
  ancla**, el motor lo dice —y por eso entrega el guión real a cadencia normal— y **el trim lo
  corta**. Se apoya en algo que ya existe: `normalizar_ancla.py` trunca el transcript en `Corte`
  cuando el motor sigue hablando detrás.
  **Cuánto:** hasta que el audioline completo quede **al nivel del cuerpo de esa pieza** (~105), no
  a un número fijo. **Qué sirve:** parafrasear lo ya dicho o una coda neutra — **nunca información
  nueva** (si aporta, va ANTES del ancla) y **nada que rompa una regla si se colara** (sin dosis,
  cura, precios ni inglés: el ancla puede fallar).
  ⚠ **Se miden DOS números:** los fonemas del guión (hasta el `Corte.`, que es lo que queda en el
  video y lo que miden los gates) y los del audioline completo (que es **lo que fija la cadencia**).
  La medición del bloque no cambia. Detalle en `MENTRA-GUIONADO-Y-BLOQUES.md` §3.5.
  ⛔ **Y AL EDITAR, `normalizar_ancla.py` PASA A SER PASO FIJO** (verificado 19-08 sobre la pieza
  1 de la tanda FRÍO): `build.py` recorta buscando **las últimas tres palabras del bloque**, y
  alcanza que Whisper oiga mal **una** para que no enganche, el VAD analice el clip entero y **el
  relleno quede audible en el entregable**. Ahí Whisper escribió *«no hay nada aprendido,
  quédate»* donde el guión decía *«prendido, quedate»*: el take salió de **8,00 s** con cinco
  segundos de relleno adentro, y `qa_clips_generados` lo daba por bueno —mide QUÉ se dijo, no
  DÓNDE se cortó—. Con el ancla normalizada, **2,97 s**. Se detecta en el log del build: un take
  que dura los 8,00 s completos del clip fuente **no recortó**. `RUNBOOK-EDITAR-ADN.md` PASO
  0.bis · memoria `relleno-obliga-a-normalizar-el-ancla`.
  Memoria `hook-y-cta-con-relleno-en-el-audioline`.
- **CTA con la FÓRMULA GENÉRICA DE LOS WINNERS** (2026-08-08): *«tenés el link abajo (del video)»*
  / *«te dejo el link acá abajo»* + **a lo sumo UN dato de oferta** (sesenta días de garantía ·
  envío gratis). No se inventa un cierre por pieza: lo que varía es la **frase de identidad** que
  lo antecede. Sigue prohibido enumerar plan+envío+garantía+link. El CTA repetido está **exento**
  en los dos gates de n-gramas (`FIJAS` en qa_tanda, `OBLIGADO` en qa_cruzado), igual que la
  dosis. Memoria `cta-sutil-corto-variado`.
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
- **Formato PIZARRÓN:** 7 clips (4 pizarras + la 1ª repetida + 2 de producto), cámara **estática**,
  al editar **sin b-roll** y con **subs a mv 470**. Memoria `pizarra-estructura-y-dispositivo`.
- **Cartel atrás = se detalla qué dice, y en consultorio va ANATÓMICO** (2026-07-28): el contenido del cartel
  va **dentro del prompt del avatar** (es el opening frame; si no, el motor lo inventa) **y** como línea legible
  en el doc (`> Cartel de atrás: «TÍTULO» — dibujo + rótulos`). **El disparador de "anatómico" es el LUGAR:**
  consultorio / clínica / entorno médico → corte del oído, cóclea, capilares, nervio auditivo; nunca conceptual
  ni de texto, aunque el guión hable de otra cosa. Gráfico como la pizarra y único por creativo y por tanda.
  **Y SE SEÑALA, SOBRE UNA PALABRA** (2026-08-11): en el bloque que menciona lo que el cartel dibuja
  —y solo si vale la pena— va al **final del bloque**, literal: `At '<palabra>' señalar cartel de
  atrás.` **Uno por creativo**, después del ACCENT (y del `NO-TALKING` si es dualcast), con la
  palabra **dicha en ese bloque**; sin ancla el motor señala en cualquier momento. Vale también en
  dualcast, siempre en la línea del avatar. Se declara en el spec (`"senalar": {"ETIQUETA":
  "palabra"}`) y lo emite `armar_bloques.py`, que corta si la palabra no está en el audioline.
  Memoria `formato-autoridad-poster`.
- **IMÁGENES: cambio MÍNIMO o TOTAL, nunca intermedio** (2026-08-13): entre estados, o se
  agrega SOLO un elemento puntual con el dibujo congelado («si hay casillas, el cambio mínimo
  son las tildes — no un oído distinto») o el CONTENIDO cambia entero (**la pizarra es LA
  MISMA** — mismo marco, encuadre y luz —, se borra todo y se pasa a graficar/enumerar/mapa
  conceptual). Nada de redibujar más grande, remarcar ni borrar a medias: Nanobanana re-genera,
  y el cambio intermedio le da permiso de tocar las constantes.
  **El HOOK NO COMPARTE imagen —siempre la suya— y del segundo bloque en adelante cada estado
  vive ≥2 bloques** (misma imagen exacta o con cambio mínimo). **Y en FACELESS de pizarra/pizarrón
  el CTA tampoco comparte** (2026-08-14): imagen única, **cambio TOTAL**, con **un solo dibujo de
  conclusión educacional** —el resumen de la clase— y **el gotero DIBUJADO e indirecto**: el frasco
  de gotero Mentra dibujado con el mismo útil y trazo que el resto, chiquito y a un costado, **sin
  ninguna letra en la etiqueta** y sin que nada lo señale (un frasco real en un cuadro de tiza
  rompe el registro y trae la etiqueta que el motor inventa). Los
  dos extremos van solos y el medio de a ≥2: queda `1 · 2 · … · 2 · 1`. En la derivada
  se declara «EL DIBUJO EXISTENTE NO SE REDIBUJA NI SE MUEVE» / «LA PIZARRA ES LA MISMA pero
  EL CONTENIDO CAMBIÓ ENTERO».
  Refina el «una imagen por bloque». Memoria `imagenes-cambio-minimo-o-total`.
- ⛔ **LAS MANOS DE LA PIZARRA: SÓLO SEÑALA — SIN ÚTIL** (Leandro, 2026-08-24: *«solo señala»* —
  **deroga el «útil cerrado en la palma» del 13-08**). En todo prompt con pizarra/pizarrón/hoja, en
  los **dos** formatos —con cara y faceless—, va **la mano señalando el dibujo ya hecho**: nada de
  marcador ni tiza en la mano, **ni suelto ni cerrado en la palma**. Sin nada con qué escribir, el
  motor no puede escribir; con el útil en la mano el opening frame es el de alguien **por escribir**
  y Veo escribe (e inventa texto) los ocho segundos. Si la otra mano sostiene algo (frasco), esa
  pizarra va sin señalado. Y al reescribir la mano, NO borrar su pose — `qa_prompts_imagen` corta.
  Memoria `pizarra-manos-marcador-en-palma`.
- **UNA IMAGEN NO SE QUEDA QUIETA 3 BLOQUES, Y `LA VÍA` NO CAE SOBRE EL CTA** (2026-08-15):
  *«estos con imagen propia (no imagen 4). imagen no de gotero»*. Dos fallas que venían juntas —
  la pizarra congelada 3-4 bloques **deja de explicar** (el dibujo dice una cosa mientras la voz
  ya está en otra), y al amontonar los últimos bloques en el estado final **`LA VÍA` y `EL PLAZO`
  caían sobre la imagen del CTA, la única con el gotero dibujado**: el producto aparecía tres
  bloques antes de que la pieza lo nombre. Tope: **2 bloques por imagen**, y **el CTA no comparte
  con nadie**. Estaba en **6 de las 23 series** de R43+R44 y ningún gate lo veía —`sync_bloques` y
  `qa_prompts_imagen` miran cada prompt por separado, y un prompt correcto repetido cuatro veces
  los pasa a los dos—. Lo corta `armar_bloques.py`, que es el único que ve el `mapa`.
  ⛔ **Y por eso una tanda escrita como DOC DE PRODUCCIÓN no tiene esta guarda**: ese doc
  no pasa por `armar_bloques`, así que nadie mira el reparto. Medido el 20-08 en la
  pieza 7 de la tanda FRÍO — **una sola pizarra cubría CINCO bloques** y los seis
  controles daban verde. Al escribir sin `/renovacion`, el reparto de imágenes se cuenta
  **a mano, pieza por pieza**, igual que el total de la §E.
- ⛔ **EL COLOR DE LA PIZARRA REMARCA UN ELEMENTO — NO SIGNIFICA UN ESTADO** (Leandro, 2026-08-24 —
  **deroga el código semántico del 15-08**: *«el color es para remarcar algo como hojas naturales,
  cruz, camino, puntos en el dibujo… nada de oreja verde por ejemplo, no tiene sentido»*).
  Paleta: **rojo · amarillo · naranja · verde · violeta**, en tiza o marcador; el resto del dibujo
  en **neutro**. **El color NO se le pone al objeto que se explica** —una oreja verde no dice nada:
  el que mira no tiene cómo saber que el verde significa «resuelto», y sólo ve una oreja del color
  equivocado—. **Lo anatómico va en neutro, siempre.** Entra en dos lugares y nada más: **lo que
  tiene ese color** (las hojas del ginkgo en verde, la sangre en rojo) y **la marca sobre el
  dibujo** (una cruz, un camino o flecha, unos puntos, un círculo, una tilde). O sea: el color es
  **un elemento más del dibujo**, no una capa de pintura sobre uno que ya estaba. **Tope 2 acentos
  por estado** y se declara explícito («las hojas en TIZA VERDE») o el motor dibuja monocromo.
  ⚠ Se fue con el código el **arco rojo→verde**. ⚠ **`qa_prompts_imagen.py` quedó midiendo lo
  viejo** —pide «ROJO en lo que falla y VERDE en lo resuelto» y no conoce el violeta—: hasta que se
  actualice, su mensaje es incorrecto. Memoria `pizarra-color-estrategico`.
- **La pizarra es GRÁFICA, no un texto** (2026-07-28, **con gate desde 2026-08-12**): dibujo grande
  tipo **mapa conceptual** que explica visualmente + **rótulos sueltos de 1-3 palabras (máx. 5 por
  pizarra)**; nunca renglones ni listas de frases.
  ⚠ **POR DEFAULT DIBUJA LO QUE ES — PERO LA COMPARACIÓN SE PERMITE: UNA POR PIEZA, DECLARADA**
  (Leandro, 2026-08-24, **afloja la regla del 17-08**). El default sigue siendo el oído de perfil,
  las venitas, la cóclea, el frasco: el mismo dibujo hace de esquema anatómico y no obliga a
  explicar nada antes del problema. **Pero cuando el dibujo metafórico —los caños al tanque, los
  vasos que se llenan— se lee mejor SIN AUDIO que el esquema, se usa**, declarándolo con
  `DIBUJO COMPARADO: <cuál> — <por qué>` en la sección de la pieza. **Lo que sigue cortando** es la
  metáfora que **hay que sostener con la voz**: si el guión tiene que explicar la comparación antes
  de explicar el problema, sobra —y con el guión educacional directo ese texto no existe—. Test:
  el dibujo sin audio ante alguien que no vio la pieza; si pregunta «¿qué es eso?», va el esquema.
  ⚠ Es una regla de **DIBUJO**, no de guionado: el texto sigue yendo sin rodeos ni metáforas
  extensas. La densidad la da el dibujo, y conviene un
  **dibujo-constante** que se modifica pizarra a pizarra. En una serie, **los dibujitos se acumulan
  y los rótulos NO**: sólo lleva palabra el que se está explicando, los anteriores quedan como
  dibujo pelado — así nunca se pasa de 5. Lo corta `qa_prompts_imagen.py` (sin dibujo declarado, o
  más de 5 rótulos).
  ⚠ **El winner v18 hace lo contrario** —escribe «SÍNTOMA 2 / L-TEANINA» y nada más, cero dibujo— y
  por calcarlo el c5 de R41 salió con cinco listas. Se calca la **estructura**, no el defecto: es
  la excepción consciente a `qa_calco`. Un rótulo **con flecha** («→ GINKGO») cuenta como dibujo,
  no como texto: así acumula el v13.
- **Y la pizarra que ENUMERA CAMBIA con la enumeración — UN ESTADO POR ORACIÓN** (2026-08-12): el
  v13 acumula las flechas sobre un corte del oído y **las borra al final** para dejar «UN SOLO
  GOTERO»; el v18 escribe síntoma por síntoma. **Una imagen por BLOQUE**, no por grupo: si el
  pizarrón muestra cuatro activos mientras la voz nombra el primero, va adelantado y deja de
  explicar. Y **la imagen del hook dibuja lo que el HOOK dice** — el c7 de R41 mostraba «GINKGO»
  en grande mientras la voz hablaba de pastillas para dormir. El c6 salió con **una imagen para
  diez bloques** y ningún gate lo vio, porque `sync_bloques` y `qa_prompts_imagen` miran cada
  prompt **por separado** y un prompt correcto repetido diez veces los pasa a los dos. Lo corta
  `armar_bloques.py`, que además emite en todo bloque de pizarra **`Cámara estática. No escribe,
  solo señala.`** Memoria `pizarra-estructura-y-dispositivo`.

## Skill `prompt-master` (instalada 2026-08-15)

`~/.claude/skills/prompt-master` — prompts para **herramientas de IA externas** (otro LLM, Cursor,
un agente): el trabajo meta, no una tanda.

⛔ **NO manda sobre los prompts de una tanda.** Los de Nanobanana/Veo tienen reglas propias, con
gate (`/prompteo` + `qa_prompts_imagen.py`); donde el consejo genérico choque, **gana la casa**.
Lo que sí sirve de ahí, para cualquier prompt: **cada palabra tiene que cambiar el output** (si
no, se borra), **una tarea por prompt**, **criterio de terminado explícito**. Detalle en la skill.

## MCP: codebase-memory (grafo de código)
Instalado y registrado (`~/.claude/.mcp.json`). Indexa el código en un grafo (tree-sitter) para
responder "quién llama a qué" con pocos tokens. Proyecto ya indexado: `C-Users-user-Downloads-EdicionClaude`.
- **Preferí sus tools a Grep/Read** para preguntas estructurales sobre los scripts (`search_code`,
  `search_graph`, `query_graph`, `trace_path`, `get_architecture`, `get_code_snippet`). Un hook ya
  aumenta Grep/Glob con el grafo.
- Reindexar tras cambios grandes: `index_repository { repo_path, mode:"full" }`.
- **UI grafo 3D** en puerto **9749** (`--ui=true`); al reiniciar Claude Code se sirve sola.
- Nota: sirve para los `.py`; los guiones `.md`, videos y assets no son código.

## Convención de proyectos de edición
Editar por capas re-renderizables (config → prebase av_nosubs → subs → final). NO borrar el prebase
para cambiar subs. Ledger de b-roll para no repetir. Ver memorias `zilvora-proyecto-capas`,
`mentra-broll-ledger`.
