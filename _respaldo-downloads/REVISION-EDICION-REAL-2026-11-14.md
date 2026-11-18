<!-- pdf -->
# Revisión REAL de la edición — H70 a H75

**14-11-2026 · reemplaza a REVISION-EDICION-flowhunt-2026-11-14 (que mezclaba sistemas que no corren)**

## Qué se hizo con tus decisiones (14-11, tarde)

### Números: arreglado de raíz

- **Eran más de 4.** Revisando todo lo entregado aparecieron **11 piezas** con el número en palabras: H70-LEAN ad1, ad2 y ad5 · H72-LEAN ad1 a ad7 · H73-LEAN ad5. Además, H73-LEAN ad4 tiene el precio partido: «77 990». Y uno que no estaba en la lista: en la misma pieza, «de 25 | 997 pesos» salía repartido en **dos subtítulos**; ahora sale «de 25.997 pesos».
- **Causa del precio partido:** Whisper separa los miles («77» «.990»).
- **Una sola regla:** `numeros_es.py`. Funde el número de varias palabras en cifra:
  - «treinta y cuatro» → 34;
  - «cinco mil» → 5.000;
  - «tres por dos» → 3x2;
  - «noventa por ciento» → 90 %;
  - «77» «.990» → 77.990.
- **Quién usa la regla:** `subs.py` (el que quema), `ugc_dinamico`, los presets y los tres controles. Antes había **6 tablas copiadas**.
- **Qué no se funde:**
  - «mil» solo;
  - «un/una» solos;
  - «dos por tres» (es modismo);
  - «0800» (es un código);
  - nada cruza una coma, un punto ni un cambio de toma.
- **Control nuevo:** `subs_vs_guion` da **ROJO «NÚMERO»** si un número quedó en palabras en el subtítulo quemado. Probado sobre los .ass entregados: los marca. Con el motor nuevo, las mismas 6 piezas salen en cifra y en verde.
- **Sin efectos de costado:**
  - pasar `subs.py` a la regla compartida no cambia nada por sí solo: donde no hay número compuesto, el .ass sale idéntico byte a byte;
  - las 34 piezas con presets resuelven el mismo tramo que antes.
- **El único efecto de costado, ya arreglado: una palabra suelta.** Al volverse «tres por dos» un solo «3x2», H73-LEAN ad5 quedó «el 3x2 es | solamente hasta | **hoy**». Era un subtítulo de una palabra que dura 0,34 s y se lee como un parpadeo.
  - **Causa:** la regla que junta esas palabras sueltas sólo miraba el subtítulo de al lado. Con «3 + 2 + 1» o «2 + 2 + 1» palabras no tenía salida.
  - **Arreglo:** si no puede juntar la palabra con el de al lado, ahora reparte con el de antes. Queda «el 3x2 | es solamente | hasta hoy».
  - **Probado en 6 piezas reales:** había 7 palabras sueltas y ahora hay 0. **Seis ya existían antes de los números**: «adentro», «madrugada», «acostumbrar» ×2, «muchísimo», «pitido?» y «argentina?». Las otras 3 piezas salen idénticas byte a byte.
  - **Test:** `test_huerfana_subs.py`, en verde.
- **Test:** `scripts/verificar/test_numeros.py`, en verde.
- **Re-render (Dec 2):** no. Las piezas entregadas quedan como están.
- **Regla asentada en:**
  - `reglas/SUBS-CARTELES-OVERLAYS.md`;
  - la skill;
  - el recordatorio;
  - IMPREVISTOS.

### Dec 1 — opción (b) aplicada: 20 px al cuello

- **Qué cambió:** un cartel, insert o placa que va **entero debajo** de cabeza+cuello necesita **20 px** al cuello.
- **Qué sigue igual:**
  - **30 px** arriba o al costado de la cabeza;
  - **30 px** contra la cara de un b-roll;
  - el subtítulo no cambia.
- **Una sola regla:** `zonas.margen_capa`. La usan el control (`capa_vs_persona`) y la herramienta (`texto_pantalla`).
- **Probado en el caso real H74 ad4:**
  - el control, sobre lo entregado, pasa de ROJO a verde;
  - la herramienta sola ubica el cartel a 20 px en **una corrida**. Antes llevó 30 corridas a mano.
- **Corrección (Leandro, 14-11):** H74 ad4 es un **macro de boca**, así que la referencia del control **no es el cuello sino el labio**. El cartel queda sobre el mentón.
  - Es normal, porque no hay espacio, y **está bien**: el plano es para enfocar la boca.
  - Ahí no hace falta buscar más aire. Con (b) el control ya lo acepta.
- **Alcance, recontado sin ese caso:** en los logs del historial había 71 cuadros rojos con el cartel debajo de la persona.
  - (b) salva 18. De esos, 6 son de H74 ad4, que es labio y no cuello.
  - En cuello de verdad, (b) salva **12 de 65 (~18 %)**. Antes dije ~30 % porque contaba H74 ad4.
  - El resto quedaba a 2–18 px y ahí (b) no alcanza.
- **Tests en verde:** `test_zonas.py` y los dos tests del control.

![Las 4 opciones sobre el cuadro real de H74 ad4 (macro de boca: la línea roja es el labio, no el cuello). a, b y c casi no se distinguen (6 a 10 px).](MUESTRA-H74-ad4-cartel-cuello.png)

- **Lectura de la muestra:** en H74 ad4 faltaban sólo 6 px, así que a, b y c se ven iguales. Además, la referencia es el labio y pegado al labio está bien.
- **Corrección (14-11, noche):** acá decía que la decisión importaba en «el ~80 % de cuello de verdad que (b) no salva». **Estaba mal.** Recontados uno por uno, esos casos son:
  - código viejo, de antes del 03-11;
  - cabezas de un b-roll;
  - inserts.
- Con el sistema de hoy, el aviso de cuello de `texto_pantalla` saltó **una sola vez**: H74 ad4, que es el labio. Ver abajo qué pasó con (a).
- **(c)** deja el cartel descentrado: el control del centro da ROJO.
- **(d)** cambia el texto cada vez.

## Después de la Ola 1 (14-11, noche)

### Ola 1 — verificada, todo en verde

Las 5 piezas del plan quedaron hechas, cada una con su test sobre el caso real (primero rojo, después verde):

1. **Números compuestos:** una sola función (`numeros_es.py`) para `subs.py` y `subs_vs_guion`.
2. **COLA CERO:** un solo juez (`qa_cortes`) — `test_cola_cero.py`.
3. **`qa_clips` fuera del camino de la pieza:** corre una vez por tanda (`qa_clips_tanda.py`) — `test_qa_clips_tanda.py`.
4. **Falsos rojos conocidos** (OCR del sub propio, congelado de placas y endcard) — `test_texto_sub_propio.py`, `test_congelado_quieto.py`.
5. **Aviso de MÚSICA:** ya no sale en cada corrida. Sale al decidir la música (`prellenar_edicion.py`) o si a una pieza le falta la suya — `test_musica_ref_pendiente.py`.

### (a) achicar la letra / reescribir — no se construyó

- **Por qué:** desde el 03-11 tiene **0 casos reales**. El único (H74 ad4) era el labio, y ya pasa con (b).
- Sin un caso real no hay test que falle primero. Construirla sería un sistema que no aplica, justo lo que pediste que no hiciera.
- **La alarma ya existe:** si un cartel no entra, `texto_pantalla` avisa («!!») y `capa_vs_persona` frena la etapa texto **antes** de renderizar. Ese día se arregla en esa pieza y, si se repite, se hace la herramienta con ese caso como test.
- **Si la querés igual, preventiva:** 1 agente HERRAMIENTA (Opus), estimado ~1,5–2,5 M tokens (≈ 0,15–0,2 % semanal) y ~40 min. Decímelo y la lanzo.

### Punto 1 — candado «PIEZA EN USO»: no hacía falta arreglo

- En el informe dije que el candado quedaba de un proceso muerto. **No era así:** en los 5 casos, el dueño del candado **seguía vivo**: otra corrida de `editar.py` sobre la misma pieza.
- `editar.py` ya revisa si el dueño vive y libera los candados huérfanos. El aviso **evitó dos corridas pisándose**: funcionó bien.

### Punto 2 — crash `cp1252`: arreglado de raíz

- **Eran ~130 crashes, no 6.** El 6 contaba sólo los de `editar.py`; el resto eran comandos `python -c` sueltos de los agentes.
- **Causa:** en Windows, con la salida a la tool (pipe), Python escribe en cp1252 salvo que esté el modo UTF-8. Un «→», «✓» o una tilde lo tumbaba.
- **Arreglo:** `PYTHONUTF8=1` en el bloque `env` de la configuración de Claude Code. Lo heredan todas las sesiones, agentes y workflows, sin depender de que cada comando lleve `-X utf8`.
- **Demostrado:** `scripts/verificar/test_python_utf8.py`.
  - Con la configuración vieja: **ROJO 1/3**, con el mismo `UnicodeEncodeError` de los logs.
  - Con el arreglo: **verde 3/3**.
- Asentado en `SISTEMA-Y-PROTOCOLO`, `IMPREVISTOS` y el recordatorio automático.

### Queda

- **Próxima tanda:** confirmar que el aviso `falta_altura_sub` (12-11) cortó la vuelta de más por la altura del subtítulo (punto B.6).

## Cómo se midió

No se leyó código buscando bugs posibles: se leyeron los **transcripts de todas las sesiones de edición del 07-11 al 13-11** (164 archivos) y se sacó cada corrida real de `editar.py`, qué rojo devolvió y qué hizo el editor después.

| Dato | Valor |
|---|---|
| Corridas de `editar.py` | **548** en 38 piezas (H70-LEAN a H75) |
| Corridas por pieza | mediana **13** · lo razonable sería 1–3 |
| Peores | H70-LEAN ad4, H72-LEAN ad5 y H74 ad4: **30 corridas, ~2 h cada una** |
| Re-hacer sólo el cartel | **123 corridas (22 %)** fueron `--desde cartel` |

Una «vuelta» = una corrida que terminó en rojo y vino otra después. Abajo, sólo lo que **pasó de verdad**, ordenado por daño.

## A. Lo que llegó a piezas entregadas

### 1 · Números en palabras en el subtítulo — 4 piezas entregadas (al revisar todo fueron 11; ver arriba)

| Pieza | El sub dice | Render |
|---|---|---|
| H70-LEAN ad5 | «los treinta y cuatro» | 10-11 20:51 |
| H72-LEAN ad1 | «cinco mil personas», «tres por dos» | 11-11 07:23 |
| H72-LEAN ad3 | «cinco mil», «tres por dos» | 11-11 07:59 |
| H72-LEAN ad5 | «tres por dos» | 11-11 05:17 |

- Las 4 salieron **antes** de que pidieras «800, no ochocientos» (11-11 11:10). No se desobedeció la regla; el problema es que **el arreglo de ese día quedó corto**.
- **Causa:** `subs.py` y el control `subs_vs_guion` convierten números **palabra por palabra**. «ochocientos» → 800 anda (se agregó el 11-11), pero un número de varias palabras no: «treinta y cuatro», «cinco mil», «tres por dos».
- **Qué hacía el editor:** Whisper escribe «34», el control lo compara con «treinta y cuatro» del guión y da **ROJO**. Para sacar el rojo, el editor agregaba al `job.json` un reemplazo que volvía el número a palabras.
- **Probado hoy con el código actual** (`repro_numeros.py`): «34», «5000» y «3x2» siguen dando ROJO; «800» y «60» dan OK. La próxima pieza con un número compuesto repite el problema.
- **Arreglo de raíz:** una sola función de números compuestos, usada por los dos (`subs.py` y `subs_vs_guion`), con un test de los 5 casos de arriba.

## B. Lo que cuesta vueltas (sigue pasando en H74/H75)

### 2 · El cartel contra el cuello y la cara — la vuelta más cara

| Rojo | Vueltas | En H74/H75 |
|---|---|---|
| Holgura cartel–cara (`texto_vs_cara`) | 32 | 6 |
| `texto_vs_cara_final` | 14 | 2 |
| `capa_vs_persona` (cartel) | 13 | 4 |
| `cartel_contraste` | 9 | 1 |
| `cartel_lado_aire` + `cartel_centro_hueco` | 6 | 0 |
| `cartel_caracteres` (ancho 75 %) | 28 | **0**: ya no pasa desde H73 |

- **Qué sigue vivo:** en huecos chicos no se puede cumplir a la vez «cartel centrado (±12 px)» y «≥30 px del cuello».
- `texto_pantalla.py` (líneas 2591–2639) **detecta el choque, avisa «capa_vs_persona va a avisar» y renderiza igual**.
- Después el editor prueba a mano, re-renderizando desde cartel (~1 min por corrida).
- **Cómo termina:** ~21 rojos de cartel terminaron **aceptados**. Ejemplo: H74 ad4, 30 corridas, aceptó «holgura 25 px en vez de 30». Ese caso era un macro de boca: los 25 px eran al labio y estaban bien.
- Lo marcaste el 11-11: *«¿rearmando el video? ¿no debés rearmar sólo donde debe ir el cartel?»*
- **Arreglo de raíz:** que `texto_pantalla` resuelva el choque **antes de renderizar**, con una prioridad fija. Hay que decidir qué regla cede (ver la decisión al final).

### 3 · «COLA CERO» — un aviso que pide escuchar, y el agente no puede escuchar

- **33 vueltas en 14 piezas.** Fue el **único rojo** de la corrida en 31 de esas 33, y siguió en H74 (4) y H75 (4).
- `build.py` imprime **«!! COLA CERO … puede morder la última sílaba. ESCUCHAR»** (líneas 1008 y 1776). Como el agente no puede escuchar, re-corre `build` o `anclar` probando otro take.
- **Caso real:** en H71-LEAN ad7 la corrida terminó «OK — todos los pasos en verde» y el editor igual volvió a correr desde `anclar`, dos veces.
- El juez que **mide** si un corte muerde ya existe: `qa_cortes`, dentro de `qa_build`. COLA CERO es una segunda alarma sobre lo mismo, sin medición.
- **Arreglo de raíz (restar):** si `qa_cortes` midió 0 mordidas en ese corte, COLA CERO deja de ser «!!» y queda como dato. Queda un solo juez.

### 4 · Falsos rojos ya conocidos que se anotan pero no se arreglan

| Falso rojo | Vueltas | Conocido desde | Sigue en |
|---|---|---|---|
| El OCR lee el propio subtítulo como «TEXTO SOBRE TEXTO» | 22 en 14 piezas | 12-10 (18 filas en IMPREVISTOS) | H74, H75 |
| ENDCARD «CONGELADO» (placa de Veo con cuadros repetidos) | H75 ad2: ~6 min y 7+ corridas | R68 (IMPREVISTOS L747) | H75 |
| `freezedetect` sobre placas quietas a propósito del sufijo | 1 (H74 ad4, aceptado) | — | H74 |

- En H75 ad2 el agente persiguió cuadros quietos de 0,1 s durante varias corridas y terminó **aceptando el del endcard**, que ya estaba documentado como falso.
- **Arreglo de raíz:** cada falso rojo ya demostrado en IMPREVISTOS se excluye **en el control**, con un test del caso real. Concretamente: el OCR descuenta el subtítulo propio, y el control de congelado no mira la ventana del endcard ni de las placas declaradas.

### 5 · `qa_clips` frena la pieza por cosas que la edición no puede arreglar

- Frenó **16 piezas, una vez cada una** (H75: 3). Las 16 veces siguió una corrida completa con `--saltear qa_clips` o `--seguir`.
- **Qué marca:**
  - «ACENTO … haces / puedes» (c4-OFERTA y otros);
  - «EDICIÓN MANUAL — adoptar al .md»;
  - «DRIFT» del texto contra el guión;
  - «BLOQUES SIN CLIP».

  Todo eso es del **clip** o del **doc**, no de la edición.
- **Arreglo:** `qa_clips` corre **una vez, cuando bajan los clips** de la tanda. Sus rojos van a la lista de regeneración o decisión, y `editar.py` deja de frenar la pieza por eso.

### 6 · Falta la altura del subtítulo en la primera pasada

- **12 piezas, +1 vuelta cada una** (H74: 2, H75: 1).
- El 12-11 se agregó el aviso `falta_altura_sub`. **Falta confirmar en la próxima tanda** que lo cortó.

### 7 · Ruido y entorno (barato, pero se repite)

- **«!! MÚSICA: N referencias sin medir»** salió **en cada corrida de H74** (hay una referencia sin `_musica.json`). Nadie actuó nunca: es ruido.
- **Candado «PIEZA EN USO»:** 5 vueltas en 3 piezas. *(Corregido 14-11 noche: el dueño seguía vivo; el candado funcionó bien. Ver «Después de la Ola 1».)*
- **Crash `cp1252`** cuando un agente corre Python sin `-X utf8`. *(Corregido 14-11 noche: eran ~130, no 6. Arreglado de raíz con `PYTHONUTF8=1`.)*
- **Crash `editar.py:1492`:** sólo en H70-LEAN, no volvió a aparecer.

## C. Lo que saqué del primer informe por no ser real

No tuvieron ni un caso en H70–H75, o no costaron nada medible:

- aperturas (C1);
- la regresión de `split_aroll` (G1);
- la música de `entregar.py`;
- los alias de la ruta;
- el watcher;
- archivos muertos;
- la caja del subtítulo (F2): preferís sin caja;
- la diferencia entre los dos cálculos de costo;
- el salto del candado en `cartel_auto` (A2): está en el camino real, pero no hubo pérdida medida.

## D. Plan propuesto (no se toca nada hasta que digas)

**Ola 1 — no necesita decisión tuya.** Cada arreglo va con su test sobre el caso real, primero en rojo y después en verde. **→ Hecha y verificada el 14-11 (ver «Después de la Ola 1»).**

1. Números compuestos: una función compartida entre `subs.py` y `subs_vs_guion`.
2. COLA CERO: un solo juez (`qa_cortes`).
3. `qa_clips` sale del camino de la pieza.
4. Falsos rojos conocidos (OCR del sub propio, endcard y placas) se excluyen en el control.
5. Aviso de MÚSICA: medir esa referencia una vez, o sacar el aviso.

**Ola 2 — con tu decisión:** la prioridad del cartel.

**Decisión — cuando el cartel no entra centrado y a 30 px del cuello, ¿qué cede?**

- (a) Achicar la letra hasta que entre, con un piso de legibilidad. Si toca el piso, reescribir el texto más corto. **→ No se construyó: 0 casos reales desde el 03-11; la alarma ya existe (ver «Después de la Ola 1»).**
- (b) Bajar el margen al cuello de 30 a ~20 px. **→ Aplicada el 14-11 (ver arriba).**
- (c) Correr el cartel fuera del centro del hueco.
- (d) No renderizar: parar y reescribir siempre.

**Aparte:** ¿re-renderizo las 4 piezas entregadas (H70-LEAN ad5, H72-LEAN ad1, ad3 y ad5) con los números en cifras? **→ No (Leandro 14-11).**
