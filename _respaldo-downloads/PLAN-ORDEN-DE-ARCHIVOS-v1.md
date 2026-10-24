# PLAN · Orden de archivos (viejo → nuevo) y b-roll que cuenta la frase — v1 (19-10)

> Pedido de Leandro (19-10): «necesito que haya un orden de ARCHIVOS (docs, videos, imágenes, etc.) viejos a nuevos.
> Armá un plan para que no vuelva a pasar ese grave error ni uno parecido.»
> Estado: **PROPUESTA**. No se aplica nada hasta que Leandro conteste las preguntas del final (§ 6).

---

## 1. El error

En el cuerpo LOTAPA (va en los 10 videos de H40), con «Cura no hay» se ve **un frasco de vidrio verde**. Con «el ruido blanco lo tapa» se ve **sal**.
Ya está en arreglo: los dos clips se cambian por clips del banco (cuerpo v3 + completos v3).

## 2. Por qué pasó: 5 causas, de la raíz a la superficie

1. **Dos versiones con el MISMO nombre.** El doc de b-roll tuvo dos versiones: la del 16-10, con objetos reales, y la del 17-10, en 3D. Las dos llamaban «C01» al clip de «cura no hay».
   Los clips generados con el doc viejo entraron como `C01.mp4`, igual que si fueran del nuevo, y en el archivo nada decía de qué versión eran.
2. **El doc viejo seguía «vivo».** El PDF viejo quedó en PRODUCCIÓN como `…-antes-1710.pdf`, pero adentro no decía «VIEJO, NO USAR». Con ese doc se generaron 12 de los 17 clips.
3. **El control miró el clip contra su PROMPT, no contra la FRASE.** Gemma dijo «es el frasco que pide el prompt» → OK.
   Nadie preguntó qué entiende el que mira ese recorte del split, en 2 segundos, sin audio.
4. **La auditoría era manual y se salteó.** `hoja_broll.py` es regla desde el 07-10 («los b-rolls no pegan») pero nadie la corre sola: en LOTAPA no se corrió nunca.
5. **«NO REGENERAR NADA» se leyó como «usalos igual».** Era un choque («no regenerar» contra «el b-roll cuenta la frase») y no se aclaró con Leandro.

## 3. Errores de la misma familia que ya pasaron

| caso | qué se usó | de qué familia |
|---|---|---|
| H40 LOTAPA (19-10) | clips del doc VIEJO como si fueran del nuevo | versión vieja con el mismo nombre |
| H35 completos (18-10) | cuerpo EVALUACION v3, ANTERIOR a las correcciones de textos (faltaba la v4) | se compuso con una versión vieja |
| H39 ad10/ad4 (18-10) | la franja del split mostraba sólo cielo o techo | nadie mira el RECORTE que se ve |
| Downloads hoy | **24 grupos de archivos con 2+ versiones juntas en la misma carpeta**: `MENTRA-H29-PRODUCCION` + `-v2` + `-v3` en la raíz · `R75-ad3` + `-v2` + `-v3` en FINAL CLAUDE · `MUESTRA-mentra-mercadolibre-p1` ×6 … | no se sabe cuál es la vigente |
| memoria «la cola miente, mirar el disco» | el estado escrito no coincide con lo que hay | no hay un registro único de versiones |

## 4. El plan

### A. ORDEN DE ARCHIVOS: de viejo a nuevo, una sola vigente a la vista

**A1. Todo archivo de trabajo lleva versión en el nombre.** Vale para docs, prompts, clips generados, imágenes, cuerpos, completos y muestras: `-v1`, `-v2`… El nombre sin número no existe.

**A2. En cada carpeta, arriba queda SÓLO la versión vigente.** Las anteriores pasan solas a `_anterior/` de esa misma carpeta (nada se borra ni se pisa). En el Drive es igual: la vigente arriba y la subcarpeta `anterior-vN`, como ya se hace.

**A3. Registro `_VERSIONES.md` por tanda**, ordenado de viejo a nuevo y escrito por un script, nunca a mano:

| archivo | versión | fecha | sale de | estado | por qué cambió |
|---|---|---|---|---|---|
| MENTRA-H40-FOUNDER-BROLL.pdf | v1 | 16-10 | — | REEMPLAZADO por v2 | Leandro: «cuerpo en 3D» |
| C01.mp4 | v1 | 17-10 | doc **v1** | VIGENTE ⚠ versión vieja | se usó así: «no regenerar» |

Con una mirada se sabe qué es lo último y de qué doc salió cada clip.

**A4. El doc viejo se marca por dentro.** Cuando sale una versión nueva de un doc, el PDF viejo lleva en TODAS las páginas el sello «VERSIÓN VIEJA · NO USAR · la vigente es <nombre>» y pasa a `_anterior/`. Así no se puede generar con él sin darse cuenta.

**A5. Los clips generados llevan la versión del doc en el código** (`C01-v2.mp4`). Cuando llegan, el script de ingreso:
- compara cada clip con el prompt de CADA versión del doc (Gemma) y le pone la versión con la que coincide de verdad;
- si coincide con la vieja, avisa ahí mismo en el chat: «C01 llegó del doc viejo: muestra X».

**A6. Los scripts que componen o entregan sólo aceptan la versión VIGENTE.** Son `hook_mas_cuerpo.py`, `entregar.py` y la subida al Drive. Si se les pasa algo que `_VERSIONES.md` marca como reemplazado, dan **ROJO**. Ése es el caso de H35: los completos se habrían frenado.

**A7. Primera pasada de orden** sobre los 24 grupos de hoy: el script PROPONE qué va a `_anterior/` y Leandro dice «sí». No se borra nada.

### B. Que cada b-roll cuente su frase (control automático, NO declarable)

**B1. Nuevo control: `broll_vs_frase.py`.** Por cada b-roll del ENTREGABLE (lo que se ve de verdad, con el recorte del split), saca un cuadro, le junta la frase que se dice en ese momento y pregunta:
- «¿qué entiende alguien que lo ve 2 segundos sin audio?»
- «¿cuenta la frase? sí / no / dudoso»

Si la respuesta es NO, el control da **ROJO** y no se entrega.

**B2. Quién contesta, lo más rápido primero** (Leandro 19-10: «claude o gemma o lo que sea más rápido»):
1. Gemma local.
2. Si Gemma duda, Claude mira SÓLO ese cuadro.
3. Gemini, con 60 s de tope: hoy se colgó 10 minutos sin contestar.

**B3. Corre solo dentro del cierre**, antes de armar los completos, como los demás controles no declarables. `hoja_broll.py` queda como la foto de respaldo.

**B4. Prueba en el PLAYGROUND (tiene que acertar en casos reales):**
- LOTAPA v2: C01 y C03 en **ROJO**, los otros 15 en verde.
- H39 ad10/ad4 viejos (cielo / techo): **ROJO**.
- LOTAPA v3: todo verde.

### C. Qué se hace con material viejo o que no cuenta (regla nueva, a confirmar)

**C1.** «No regenerar» = no se le pide a Leandro que regenere. **No** quiere decir «usarlo aunque no cuente la frase».
Si un clip da rojo en B1, se reemplaza en este orden: banco (libre en FOUNDER) → 3D → la persona. Leandro se entera con una línea: «cambié C01 por X».

**C2.** Si llega material de una versión vieja, antes de usarlo se le pasa a Leandro una lista numerada (qué clip, qué muestra y la recomendación). Es la regla de choques del 16-10.

## 5. Orden de trabajo · tiempo · tokens (todo ESTIMADO; se mide al cerrar con `costo_*.py`)

Se arma en el **PLAYGROUND** (sistema vigente cerrado) y pasa al vigente sólo con «pasalo».

| paso | qué | tiempo | tokens |
|---|---|---|---|
| 0 | ✅ en curso: LOTAPA v3 + 10 completos v3 con clips del banco | ~40-60 min | ~1,5-2,5 M |
| 1 | B: `broll_vs_frase.py` + prueba con los 3 casos de B4 | ~1 h | ~1-2 M |
| 2 | A: nombres con versión, `_anterior/`, `_VERSIONES.md`, sello del PDF viejo, ingreso de clips y ROJO por versión vieja (A1-A6) | ~1,5 h | ~2-3 M |
| 3 | A7: primera pasada de orden (propuesta → «sí» de Leandro → mover) | ~15 min | ~0,2 M |
| 4 | «pasalo» → copia previa en `_backup-motor/` → al vigente, y regla asentada en `reglas/` | ~20 min | ~0,5 M |

Después, el control B corre solo en cada entrega: unos 30-60 s de máquina por pieza y casi sin tokens.

## 6. Choques con lo vigente: hay que aclararlos antes de aplicar (cada uno con mi recomendación)

1. **Nombres fijos de `entregar.py`.** Hoy las MUESTRA- se pisan con el mismo nombre; con el plan llevan `-vN`.
   → Recomiendo **versión en todo**, también en las muestras, y la vigente arriba.
2. **«Lo entregado no se pisa / el espejo de `estado_reno` no se mueve».** Pasar las versiones viejas a `_anterior/` no pisa nada, pero cambia rutas que la cola nombra.
   → Recomiendo que el script **actualice las rutas de la cola** y que el espejo de `estado_reno` quede en su lugar.
3. **Control nuevo NO declarable (B1).** Puede frenar una entrega cuando Gemma duda.
   → Recomiendo **no declarable**: con «dudoso» mira Claude sólo ese cuadro, que es poco costo.
4. **Tandas cerradas se borran.** Las `_anterior/` se borran junto con su tanda.
   → Recomiendo **sí, igual**.
5. **Qué carpetas entran en la primera pasada (A7).**
   → Recomiendo Downloads raíz + PRODUCCIÓN + FINAL CLAUDE; los proyectos (`FOUNDER/…/edit/`) quedan como están, porque ahí ya hay `_old/`.

**Preguntas a Leandro:** ¿va el plan así? ¿y los choques 1-5 con mi recomendación? Con eso arranco el paso 1 en el PLAYGROUND.

## 7. ⛔ PEDIDO de Leandro 19-10 ~05:35 — orden de `FINAL CLAUDE` (✅ asentado · ✅ 1.ª pasada HECHA 19-10 ~13:40)
**1.ª pasada:** lista `Downloads/PROPUESTA-ORDEN-FINAL-CLAUDE-v1.md` → Leandro «1. si 2. si» → 193 movidos, 18 copias idénticas borradas (616 MB) + temporal; conteo antes/después cuadra (416 → 392 archivos). Colas con línea 📁 al tope. ⏭ **H39 y H40 se ordenan al CERRARSE** (`hook_mas_cuerpo` busca el tono en la carpeta con el nombre viejo): `H39 FOUNDER - FIN DE AÑO`, `H40 FOUNDER - TAPA VS BAJA`.
Literal: «carpeta FINAL CLAUDE SE DEBE ORGANIZAR ASÍ: videos completos entregados en la carpeta correspondiente a su número y tipo de renovada (por ejemplo: 'H40 FOUNDER'), y en FINAL CLAUDE de manera suelta vas a poner los hooks editados para chequear, lo mismo con los cuerpos a chequear (estos dos sólo con las renovadas que llevan un único cuerpo y múltiples hooks). En cada carpeta de renovada, debe verse carpetas de las distintas opciones (sólo en caso de tener guardado videos de versiones anteriores) y de manera suelta los videos de la más reciente versión, la última de la corrección.»
Choques preguntados (con recomendación): (1) nombre de carpeta «H40 FOUNDER» vs `FOUNDER-H40-TAPA-VS-BAJA` → rec. «H40 FOUNDER - TAPA VS BAJA» · (2) espejo raíz `<T>-adN.mp4` que escribe `editar.py` y lee `estado_reno` (en las R es el video ENTERO) → rec. cambio de scripts en PLAYGROUND, en FOUNDER el espejo = el hook a chequear · (3) carpetas viejas `v1/ v2/…` (no `_anterior/`/`_old/`) y suelto = lo último DE CADA pieza (mezcla v3+v4) · (4) hooks/cuerpo sueltos ya chequeados → al entregar los completos pasan a `<renovada>/hooks y cuerpo/` · (5) primera pasada sobre lo que hay hoy: script que PROPONE la lista de movimientos → «sí» de Leandro → mover (nada se borra) + rutas de las colas actualizadas · (6) este pedido = la parte A2 del plan para FINAL CLAUDE.
**RESPUESTAS Leandro 19-10 ~05:40:** 1 ✅ «H40 FOUNDER - TAPA VS BAJA» · 2 ❌ «no» (05:45) = NO se cambia dónde guarda el programa la copia suelta · propuesto en su lugar (esperando sí/no): en las R el completo suelto se pasa a su carpeta al ENTREGAR (paso de cierre, después de `estado_reno` «entregada»), sin tocar el programa → ✅ «sí» (05:47) · **✅ ASENTADA** (`scripts/sistema/2026-10-19-orden-final-claude.json` → reglas/SISTEMA-Y-PROTOCOLO.md § Entregas · recordatorio · skill renovacion) · ⏭ PRÓXIMA SESIÓN: primera pasada (lista de movimientos → «sí» → mover + rutas de las colas) · 3 ✅ carpetas `v1/ v2/…` + suelto lo último de cada pieza · 4 ❌ «mejor como te dije» = los hooks y cuerpos a chequear quedan SUELTOS en la raíz de FINAL CLAUDE (sólo renovadas de un cuerpo + varios hooks); NO se mudan a la carpeta de la renovada (supuesto: suelto sólo el último hook/cuerpo; sus versiones viejas → `vN/` de la renovada) · 5 ✅ primera pasada con lista de movimientos para su «sí». Tras la respuesta a 2: ASENTAR con `asentar_regla.py` (reglas/SISTEMA-Y-PROTOCOLO.md § entregas + `entregar.py`).
