# ARQUITECTURA — de qué va el sistema, completo

> **Qué es este doc y qué NO es.** Los otros cuatro dicen **qué hacer**; éste dice **cómo está
> armado y por qué**. Se lee una vez y se vuelve cuando algo no encaja.
>
> | doc | responde |
> |---|---|
> | **ARQUITECTURA.md** (éste) | ¿cómo se conecta todo? ¿dónde vive cada cosa? ¿qué manda sobre qué? |
> | `CLAUDE.md` | ¿cuál es la **regla**? (144k, por acumulación cronológica — se busca, no se lee) |
> | `SISTEMA.md` | ¿qué **existe**? (catálogo por tema: marcas, formatos, hooks, b-roll) |
> | `RUNBOOK-EDITAR-ADN.md` | ¿qué **tecleo** para editar, en qué orden, y qué trampa hay en cada paso? |
> | `TOOLING.md` | ¿qué hace **este script**? |
>
> Escrito el 2026-09-22 después de correr el pipeline de punta a punta y medir el resultado.
> Los números de la §6 son de esa corrida, no estimaciones.

---

## 1. El sistema en un párrafo

Es una **fábrica de anuncios verticales**. Entra un ángulo (qué decir y a quién) y sale un `.mp4`
entregable. En el medio hay dos mitades que se tocan en un solo punto: la mitad de **escritura**
produce guiones y prompts; un motor generativo externo (Nanobanana Pro + Veo 3.1) convierte esos
prompts en clips de 8 s; la mitad de **edición** convierte esos clips en la pieza final. Ninguna
de las dos mitades ve a la otra: se comunican por **archivos en disco**.

Lo que hace que el sistema funcione no es ninguna de las dos mitades — es que **cada regla que se
rompe en silencio tiene un control que la mide**. Ese es el diseño central y explica casi todo lo
demás.

---

## 2. Las tres raíces — dónde vive qué

Esto es lo primero que hay que tener en la cabeza, porque **nada está todo junto** y es la fuente
número uno de tiempo perdido.

| raíz | qué tiene | característica |
|---|---|---|
| `Downloads/EdicionClaude/` | **el repo**: los ~53 gates y utilidades `.py`, los docs, `guiones/`, y los bancos (`MENTRALABS B-ROLL/`, `MUSIC/`, `SONIDOS/`, `fonts/`) | se corre **desde acá**; todos los docs invocan `python <script>.py` sin ruta |
| `~/.claude/skills/` | **las skills** y el **motor de edición**: `edicion-aroll/build.py`, `subs.py`, `scripts/fx_pass.py`, `anclar_bloques.py`… | el motor NO está en el repo; el runbook lo nombra sin ruta y hay que saberlo |
| `Downloads/` | **los datos**: `R<NN>/` (proyectos con clips), `FINAL CLAUDE/` (entregables), los briefs `MENTRA_*` | pesado (GB); los `job.json` guardan **rutas absolutas** |

⚠ **Las tres se cruzan en cada comando**, y por eso existe `editar.py`: resuelve las tres solo.
Ese era el impuesto que cada sesión pagaba de nuevo.

⚠ **De una tanda cerrada sobrevive poco.** Los proyectos con clips se borran al cerrar (12,6 GB
liberados el 26-08). Quedan: el entregable en `FINAL CLAUDE/`, el guión en `guiones/R<NN>-<DIA>/`
y el b-roll publicado en el banco. Re-editar una pieza vieja **no es correr `build.py` de nuevo**:
hay que bajar los clips del Drive primero.

---

## 3. El ciclo de vida de un creativo

```
  ÁNGULO / BRIEF                    (Gonza, o el banco de ángulos)
        |
   [ESCRITURA]  /renovacion
        |  guión .md  ->  doc de bloques (armar_bloques.py)  ->  prompts de imagen
        |
        +---- GATE MAESTRO 1:  python qa_reno.py guiones/R<NN>-<DIA>/
        |     corre qa_tanda + qa_cruzado + sync_bloques + qa_prompts_imagen
        |     + pdf_config + qa_coherencia + qa_calco. Sale 1 si algo está rojo.
        |
   [MOTOR EXTERNO]  Nanobanana Pro (imagen madre) -> Veo 3.1 (clip de 8 s)
        |  la imagen ES el opening frame del clip; Veo nunca escribe ni dibuja
        |
        v
  Downloads/R<NN>/adN/*.mp4          <- 8,00 s = a-roll (un bloque) · 4,00 s = b-roll
        |
   [EDICIÓN]  python editar.py R<NN>
        |
        +---- GATE MAESTRO 2:  los TRES del build + el QA del entregable
        |
        v
  Downloads/FINAL CLAUDE/R<NN>-<PIEZA>.mp4
```

**El punto de contacto es el clip**, y ahí está la regla que más cuesta: al recibir, la primera
cuenta es **guiones DISTINTOS (deduplicados por diálogo) contra bloques**. Si coinciden, la pieza
está completa y **toda diferencia contra el `.md` es una edición manual que se ADOPTA** — el
guión se corrige para que diga lo que la cámara dijo, no al revés. Contar archivos no sirve: un
duplicado tapa un faltante.

---

## 3.bis CÓMO SE LLAMA CADA COSA

⛔ **«Bloque» significaba cuatro cosas distintas** (Leandro, 2026-09-22: *«etiquetá los bloques…
así cuando te lo pida no me des cualquier cosa»*). Pedir «el bloque» devolvía cualquiera de las
cuatro. Esta tabla es el vocabulario, y va impresa **en todo doc de bloques generado** y en la
portada del PDF de producción — no sólo acá.

| nombre | qué es | se pide así |
|---|---|---|
| **bloque Lalanne** | el tramo del arco (HOOK MIEDO · DOLOR · SEMILLA · PRODUCTO · PRUEBA · OFERTA). Puede abarcar **varios** clips. | «el bloque Lalanne de DOLOR» |
| **bloque de guión** | una línea `` `[ETIQUETA]` texto `` del `.md` del guión: **sólo lo que se dice**. Un bloque de guión = **un clip**. | «el bloque de guión de HOOK 1/2» |
| **bloque de producción** · *bloque Veo* · *bloque Veo 3.1* | el pegable completo: `[UGC, …]` + `Audioline:` + `Expresiones:` + `ACCENT:` (+ `At '…'` si lleva acción). **Los tres nombres son lo mismo.** | «el bloque de producción de c5» |
| **prompt de imagen** · *prompt Nanobanana* | el `ugc, iphone shot. …` que genera el **opening frame** del clip. | «el prompt de imagen de la c2» |
| **prompt de Veo** | el **movimiento** del clip, aparte del bloque de producción. | «el prompt de Veo del hook» |
| **audioline** | sólo la línea `Audioline: "…"` de adentro del bloque de producción. | «el audioline del CTA» |
| **relleno** | lo que va **después del `Corte.`** dentro del audioline: el motor lo dice y el trim lo corta. | «el relleno de PRUEBA SOCIAL» |

⚠ **El eje que los ordena es la CADENA**: bloque Lalanne → se parte en **bloques de guión** →
cada uno se envuelve en un **bloque de producción** → que se pega en Veo junto al **prompt de
imagen** de su avatar. Un bloque de guión y su bloque de producción son **el mismo clip** visto
en dos momentos: antes y después de la envoltura.

---

## 4. La cadena de artefactos de `adN/edit/` — y cuál manda

Editar es una **cadena de capas re-renderizables**. Cada paso lee lo anterior y escribe algo
nuevo; ninguno modifica lo que ya existe.

| # | archivo | lo produce | contiene |
|---|---|---|---|
| 0 | **`job.json`** | `armar_job.py` | ⭐ **LA FUENTE DE VERDAD** — takes, textos, tails, fix dict, inserts, estilo, música |
| 1 | `transcripts/*.json` | `transcribir.py` (Whisper medium) | palabra a palabra, por clip |
| 2 | `spine.wav` · `video_concat.mp4` | `build.py` | el audio y el video concatenados |
| 3 | **`av_nosubs.mp4`** + **`timeline.json`** | `build.py` | la pieza armada, sin subtítulos · y **dónde quedó cada palabra** |
| 4 | `master.ass` · **`final.mp4`** | `subs.py` | subtítulos quemados |
| 5 | `final_txt.mp4` | `texto_pantalla.py` | + el cartel, si la pieza lo lleva |
| 6 | `FINAL CLAUDE/<TANDA>-<PIEZA>.mp4` | `fx_pass.py` | + la luz en cada corte y la apertura |

⛔ **El orden no es libre en un punto que no es obvio: `anclar_bloques.py` va ENTRE el job y el
build**, y toma el directorio de la **pieza**, no el de la tanda. Necesita el `g` de cada take
—el texto del bloque, que sólo existe una vez armado el job— para corregir el transcript de
Whisper contra el guión. Puesto antes, muere con `FileNotFoundError` sobre `job.json`.

⛔ **La regla que ordena todo esto: los parches viven en el JOB, no en el timeline.** El
`timeline.json` es **derivado** — el próximo `build` lo pisa entero. Un arreglo escrito ahí
desaparece sin avisar.

⛔ **Y `armar_job.py` no se re-corre para arreglar algo**: reescribe el job entero y **borra** los
tails, el fix dict, `keep_internal` y el b-roll. Se parchea el job que ya existe. `editar.py` se
niega a pisarlo sin `--rehacer-job` justamente por esto.

⚠ **Sólo el HABLA obliga a rebuildear.** Cambiar música son 2 s (re-mux), la luz 20 s, los
subtítulos 40 s. Rehacer el build entero porque cambió el color de un subtítulo es el error caro.

---

## 5. Los controles — qué mide cada uno, y cuándo

La lógica es siempre la misma: **si se rompe en silencio, se mide**. Un defecto que se ve a ojo no
necesita gate; uno que sólo aparece en las métricas dos semanas después, sí.

### En la escritura — `qa_reno.py` los corre a todos
| control | qué caza |
|---|---|
| `qa_tanda` | léxico (dosis, «tinnitus» en el hook, inseguridad), fonemas, contexto, 7/7, variedad |
| `qa_cruzado` | frases repetidas **contra las tandas ya entregadas** (n-gramas) |
| `sync_bloques` | que el doc de bloques diga lo mismo que el guión |
| `qa_prompts_imagen` | pose/mirada/encuadre/manos, noche, texto en láminas, close-up de producto |
| `qa_coherencia` | que lo que el guión DICE esté en cuadro (8 ejes) |
| `qa_calco` · `variedad` | que no se repita formato × público contra el registro |

### En la edición
| cuándo | control | qué caza |
|---|---|---|
| al recibir | `qa_clips_generados` | guiones distintos vs. bloques |
| después del **build** | **`qa_cortes`** | el corte que **muerde** la última palabra · el chasquido de boca que quedó adentro |
| después del build | **`qa_orden_bloques`** | takes fuera del orden del guión |
| después del build | **`qa_subs_guion`** | que lo que se va a quemar sea lo que dice el guión |
| después de **subs** | `qa_contraste_render` | el subtítulo que se pierde sobre un fondo claro (mín. 4,5:1) |
| sobre el **entregable** | `qa_final_video` | «Corte» audible, relleno colado, una oración duplicada |
| sobre el entregable | `qa_caption_face` | el subtítulo encima de la cara (por **diferencia**, no por brillo) |

⛔ **Los tres del build no se saltean nunca**, y el motivo es económico: los tres se arreglan con
un re-build, y descubrirlos después de entregar obliga a rehacer subs, cartel y fx.

⚠ **Hay defectos sin gate, que se miran**: la alternancia testimonio/educacional, el acting que no
transmite nada con el audio tapado, el cartel sobre un personaje que el detector de caras no ve.
Y el **PASO 7 es obligatorio**: contact sheet antes de dar nada por bueno. Ningún control
reemplaza mirar los frames.

---

## 6. Lo que se verificó el 2026-09-22 (corrida real, no estimación)

Se reconstruyó `R59/ad2D` completa en un sandbox (clips por hardlink, el proyecto original
intacto) y se comparó contra el `final.mp4` que había quedado del día de la edición.

- **El pipeline es determinístico.** De 11 frames repartidos, **10 dieron diferencia 0.000** —
  idénticos bit a bit. El único que difería (t=14 s) correspondía **exactamente** al único cambio
  de contenido introducido a propósito: la ventana de diferencia fue 11,1→14,1 s, que es
  precisamente el insert reapuntado. Fuera de esa ventana, nada se movió.
- **Todos los controles pasaron**: `qa_cortes` 0 muerde · 0 chasquido sobre 10 takes;
  contraste 10,5:1 contra un mínimo de 4,5; `qa_final_video` limpio; ningún caption sobre la cara.
- **El build salió en 69,33 s con 9/9 inserts**; densidad 7,8/min, que el propio motor marca como
  arriba del objetivo de 5-7.

**Tres cosas que sólo aparecieron por correrlo de verdad:**

1. ⚠ **`build.py` sale con código 1 pero produce un `av_nosubs.mp4` completo y válido.** El exit
   code acá significa *«hay un aviso que tenés que leer»*, no *«el build falló»*. Un runner que
   encadena con `&&` se para con la pieza ya construida; uno que ignora el código sigue con un
   defecto adentro. **Hay que leer el aviso, no el número.**
2. ⚠ **Una clave de `inserts` que no corresponde a ningún take se cae en silencio.** En este job
   `k2_0` apuntaba a `...problem_20260914230311` cuando el take que entró al spine era
   `...problem_20260914230410` — dos clips de nombre casi idéntico. El build lo avisa y sigue.
3. ⚠ **`fx_pass.py` no crea el directorio de salida**: ffmpeg muere con «No such file or
   directory» y el traceback tapa la causa. No se veía porque `FINAL CLAUDE/` siempre existe.
4. ⚠ **`fx_pass.py` sin `--cuts-from-timeline` no pone NINGUNA luz** y sale en rojo. Como la luz
   es *la* transición de corte y el build ya no pone ninguna, olvidarlo entrega la pieza con
   todos los cortes pelados.
5. ⚠ **El motor entrega 8,00 s o 4,00 s, y lo que no mide ninguna de las dos hay que mirarlo.**
   Un umbral binario (`>6 s = a-roll`) clasifica un clip de 6 s como si fuera normal y lo
   esconde; puede ser un b-roll de banco, un clip ya recortado o un a-roll que el motor cortó.

**Y una que ya estaba documentada y se confirmó en vivo:** re-correr `transcribir.py` imprime
**«0 clips transcriptos»** porque salta los `.json` que ya existen. Parece un fallo y es lo
esperado; si hace falta re-transcribir de verdad, hay que borrar el transcript viejo primero.

---

## 7. Las invariantes — lo que no cambia aunque cambie todo lo demás

1. **La fuente de verdad es el archivo, no la memoria.** Si un dato no está en `guiones/`, en el
   `job.json` o en un banco, no existe.
2. **El job manda; el timeline es derivado.** Todo parche va al job.
3. **Nada se entrega con un control en rojo** — y cuando el rojo mide el pasado (una pieza ya
   filmada), se **declara** (`YA GENERADO:`, `FRASE EXENTA:`, `LÉXICO DECLARADO:`,
   `LISTA DECLARADA:`, `EXCEPCIÓN DECLARADA`) y se imprime en cada corrida. **Un rojo que se sabe
   que se va a ignorar entrena a ignorar los rojos**: por eso existe el mecanismo de declarar en
   vez de apagar.
4. **Una regla que se rompe en silencio necesita las cuatro patas**: el gate si se puede medir,
   el paso del playbook si es orden, `CLAUDE.md` si hay que saberlo antes, y la memoria para el
   porqué. Sólo en memoria se pierde, porque nadie la lee en el momento exacto.
5. **El ejemplo de una regla se audita como la regla.** Un ejemplo malo se copia literal y se
   propaga más rápido que una regla mal escrita.
6. **Verificar por frame, no por log.**

---

## 8. Lo que el sistema NO tiene (para no suponerlo)

- **No hay control de versiones.** No es un repo git: no hay historial ni forma de revertir. Los
  backups son manuales (`_backups/`, los `job.json.orig`).
- **No hay tests.** Los `qa_*` miden *contenido*, no el código que los mide. Un gate que se rompe
  y pasa todo en verde no lo detecta nada — es la familia de fallas *«gates ciegos»* (por eso
  `qa_reno` marca en rojo un «0 de 0»).
- **No hay validación de resultado.** Ningún control sabe si una pieza vendió. La conexión entre
  lo que el sistema exige y lo que la métrica dice pasa por `MENTRA-METRICAS.md` y las auditorías,
  a mano. Varias reglas están medidas contra el corpus pero **no validadas contra ROAS** — el caso
  explícito es la jerarquía de b-roll, que imprime su criterio en cada corrida justamente porque
  no está validada.
- **El motor generativo no es nuestro.** Veo y Nanobanana cambian sin avisar, y buena parte de las
  reglas de prompteo son parches contra su comportamiento de un momento dado.

---

## 9. Por dónde entrar, según lo que haya que hacer

| la tarea | se entra por |
|---|---|
| armar una tanda nueva | `/renovacion` → gate `python qa_reno.py guiones/R<NN>-<DIA>/` |
| editar clips que llegaron | **`python editar.py <TANDA>`** (antes: `--estado`) → `RUNBOOK-EDITAR-ADN.md` para el porqué |
| un gate se puso rojo | apéndice del `RUNBOOK` — tiene la tabla de qué declarar según la pieza esté filmada o no |
| «¿cuál era la regla de X?» | buscar en `CLAUDE.md`; el detalle vivo en las memorias |
| «¿qué hace este script?» | `TOOLING.md` |
| «¿qué formatos existen?» | `SISTEMA.md` §4 + `TAXONOMIA-creativos.md` |
| enseñarle el estilo a otro modelo | los docs de `analisis/*-como-se-hacen.md` (son autosuficientes) |
