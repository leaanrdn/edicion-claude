# SEGUIMIENTO — sesión que edita FOUNDER-R1-GON (auditoría pedida por Leandro, 28-09)

> Leandro 28-09: «hacé seguimiento/auditoría de tiempos, tokens, procesos, errores, imprevistos de la otra sesión
> activa que edita FOUNDER-R1-GON» → «tomá notas para el framework y luego analizar».
> Sesión auditada: `ba91e868-81d7-4788-b89c-8f361373c718` (nombre local `edicionclaude-27`). Se lee su transcript
> en disco, SIN mandarle mensajes. Medición: `costo_agentes.analizar` (cuenta por `message.id`).
> Al terminar la sesión: medir lo posterior a la FOTO 1 y completar la sección «Análisis final».

## FOTO 1 — 28-09 21:25 (base)

**Pedidos del usuario en esa sesión (orden):**
16:00 renovada R68 y R69 → 17:30 renovada FOUNDER R1 GONZA (`Downloads/FOUNDER/GON/FOUNDER-R1-GON`) → 19:03 «¿son
videos largos? ¿no son sólo hooks para pegar en el cuerpo+CTA?» → 19:17 «pasame los guiones de cada video» → 21:12
«4 los edites como estilo ugc-dinámico, 5 con ugc-dinámico + pantalla dividida (mantenerlo al menos 8 s, hasta el
punto más próximo); todo texto/subtítulo con una paleta de 2/3 tintes…» → 21:14 «f7: revisá de nuevo la razón
uno» → 21:18 «ya consulté. mientras edita».

**Sesión principal:** 111 pasos · 29,4 M tokens (eq 4,39 M) · 16:00 → 21:25.
- Contexto: 86 k en el 1er paso → mediana 263 k → **424 k en el último** (cada paso de la edición que arranca a las
  21:12 relee 424 k).
- Por hora: 16 h 72 pasos/15,5 M (renovación R68/R69) · 17 h 10/3,2 M · 18 h 11/3,8 M · 19 h 3/1,1 M · 21 h 15/5,9 M.
- Por categoría: OTRO 58 pasos/12,1 M · CONFIG 41/2,9 M · MAPEO 13/3,4 M · TEXTO 12/3,5 M · LEER_DOC 13/1,8 M ·
  LEER_OTRO 10/1,8 M · DOC_OUT 7/1,8 M · PIPELINE 6/2,1 M.

**Agentes (3):**
| tipo | horario | pasos | tokens | etiqueta | tarea |
|---|---|---|---|---|---|
| general-purpose | 16:02→16:07 | 12 | 1,1 M | ✅ `ANALISIS · R69 referencias` | fichas visuales de referencias |
| general-purpose | 16:02→16:09 | 17 | 1,7 M | ✅ `ANALISIS · R68 referencias` | ídem |
| **fork** | 16:22→16:53 | 36 | **8,8 M** | ❌ sin etiqueta (el pedido de un fork es boilerplate) | — |

## Notas para el framework (observaciones en curso)
1. **Varias tareas en UNA sesión**: renovación R68+R69 → renovación FOUNDER → edición de 9 piezas. Rompe «una tarea por
   sesión» (protocolo: cada edición en sesión nueva con la cola). Consecuencia medida: la edición arranca con 424 k de
   contexto por paso (una sesión nueva arranca en ~86-130 k): cada paso cuesta ~3-5× lo que costaría fresca.
2. **El fork hereda TODO el contexto del padre**: 36 pasos → 8,8 M (244 k/paso) contra 1,1-1,7 M de los agentes
   `general-purpose` de ~15 pasos. Un fork para trabajo mecánico es caro; y no lleva la etiqueta `[TAREA: …]`, así que
   `costo_edicion.py` no lo clasifica. → Candidato a regla: forks sólo cuando el trabajo necesita el historial; si no,
   agente nuevo con brief y etiqueta.
3. **La edición (21:12) es ugc-dinámico**: primer uso real del estilo, con reglas cambiadas hoy mismo (partir/resumir,
   tamaño estándar, encuadre, 34 letras). Vigilar: si el editor corre el planificador y si los gates nuevos disparan.
4. **Pedido nuevo sin regla todavía**: «ugc-dinámico + pantalla dividida (≥8 s, hasta el punto más próximo)» y
   «paleta de 2/3 tintes para todo texto/subtítulo». Vigilar cómo lo resuelve (¿criterio de Opus o improvisación del
   agente?) y si queda asentado.

## FOTO 2 — 28-09 21:33 (se detuvo para informar; NO terminó)
- Principal: 122 pasos · 34,2 M (desde 21:25: 13 pasos · 5,6 M) · contexto **441 k** por paso.
- Estado que reportó: 9 piezas hasta el build (F1 en verde; F2-F9 en segundo plano). Herramienta nueva
  `scripts/componer/tomas_founder.py` (última toma completa de cada oración → clip). Re-transcribió con otra
  configuración de Whisper porque inventaba repeticiones en grabaciones largas (120/120 oraciones, match 0,83-1,00);
  `transcribir.py` NO se modificó (el cambio fue en su llamada). Crudos movidos a `FOUNDER-R1-GON-CRUDOS/`
  (el motor recorre recursivo). Composición (split/PIP) va con agentes; texto ugc-dinámico «en pausa hasta que
  termine el agente que ajusta ese estilo» — ⚠ ese agente (de la otra sesión, la del coordinador) YA terminó a las
  ~21:17: la sesión auditada no se enteró sola.
- Tocó herramientas del sistema durante la renovación: `armar_bloques.py` (16:25) y `qa_coherencia.py` (16:26) —
  revisar en el análisis final qué cambió y si quedó asentado.
- Asentó en `IMPREVISTOS.md` (21:32) y `TOOLING.md` (21:33).

**Notas nuevas para el framework:**
5. **Hasta acá la edición la hace el HILO PRINCIPAL** (tomas, transcripción, build de F1) con 424-441 k de contexto por
   paso, cuando la regla es «editar = SIEMPRE con agentes». La herramienta nueva también se construyó en el principal.
6. **Coordinación entre sesiones paralelas**: una sesión esperaba un trabajo de la otra que ya había terminado. No hay
   aviso automático entre sesiones sobre el estado de una herramienta compartida.
7. (Propio) Un agente de la sesión del coordinador dejó una copia de prueba `ct_ad6/` en la RAÍZ del repo (debía ir
   al temporal) — borrada 21:35.

## FOTO 3 — 28-09 23:19 (se detuvo esperando a ad2/ad4/ad6; NO terminó)
- Principal: 165 pasos · **55,5 M** (desde 21:33: 46 pasos · 22,6 M) · contexto **535 k** por paso. Desde 21:33: 22
  Edit (fichas), 11 Read, 7 Agent, 14 PowerShell. 22:21 Leandro preguntó «¿conviene desplegar agentes para cada ad?»
  → recién ahí pasó a agentes.
- **7 agentes `editor`, uno por pieza, todos con etiqueta `[TAREA: EDICION · FOUNDER-R1-GON adN]`** ✅:

| pieza | horario | min | pasos | tokens | editar.py | errores (tool) |
|---|---|---|---|---|---|---|
| ad3 | 22:04→22:37 | 32 | 85 | 14,6 M | 1 | 2 |
| ad1 | 22:04→22:46 | 42 | 87 | 14,8 M | 0 | 2 |
| ad8 | 22:37→22:58 | 20 | 85 | 12,9 M | 1 | 0 |
| ad2 | 22:46→23:17 | 30 | 88 | 15,5 M | 0 | 12 |
| ad6 | 22:46→23:17 | 30 | 96 | 16,8 M | 0 | 15 |
| ad9 | 22:46→23:18 | 31 | 144 | **26,8 M** | 3 | 8 |
| ad4 | 22:46→23:19 | 32 | 91 | 17,6 M | 0 | 21 |

  Mediana por pieza ≈ 15,5 M · 31 min — igual a la base EDICION (16,6 M · 29 min). `editar.py` casi no se usa
  (FOUNDER va por scripts de composición: `split_founder.py`, matte, `cuadro_intruso.py`), así que `--seguir` no
  llegó a medirse acá (las menciones son del brief, no uso).
- **Errores en los agentes (por tipo):** 16× el hook «ningún archivo se edita desde el shell» (intentaron heredoc /
  `python -c` que escribe: vuelta perdida cada vez) · **4× MemoryError/ArrayMemoryError** (4 agentes corriendo matte
  a la vez → la RAM no alcanzó) · 5× FileNotFoundError · 4× comillas rotas en bash · 2× OSError.

**Notas nuevas para el framework:**
8. **Paralelo con procesos pesados rompe por memoria**: 4 agentes con matte/rembg a la vez → MemoryError. El factor
   ×1,5 medido el 27-09 era con 2 procesos; con 4 pesados no sólo se estira, FALLA. → Tope de agentes pesados
   simultáneos (≤2-3) o el matte en serie.
9. **La regla «no editar desde el shell» se sigue violando** (16 bloqueos): el hook la frena, pero cada intento es
   una llamada perdida. → Que el brief del `editor` lo diga en la primera línea operativa (hoy está en «Qué NO hacés»,
   al final).
10. **El hilo principal espera a los agentes con 535 k de contexto**: cada vez que reacciona a un informe paga 535 k.
    Una sesión nueva para esta tarea hubiera arrancado en ~130 k.

## FOTO 4 — 28-09 23:52 · CIERRE DE LA ETAPA «COMPOSICIÓN SIN TEXTO» (nada corriendo)
- Estado: 7 composiciones sin texto listas (ad1-4, ad6, ad8, ad9). Pendiente: texto ugc-dinámico, música,
  transiciones y cierre de 8 piezas; F7 en pausa. ⚠ Sigue esperando «que termine el ajuste del estilo», que terminó
  ~21:17 (dos avisos perdidos: 21:33 y 23:52).
- Leandro 23:26 «¿cuánto te falta?» · 23:31 pidió asentar TODOS los imprevistos → la sesión creó
  `reglas/FOUNDER-GRABACION-REAL.md` (línea nueva en la tabla de CLAUDE.md), memoria `founder-r1-gonza-en-curso` y
  tocó `.claude/agents/editor.md` e `imprevistos-md-el-indice-de-sintomas`.
- **Principal: 200 pasos · 75,4 M · contexto 590 k** (desde 23:19: 36 pasos · 20,5 M).
- **Agentes `editor` al cierre de la etapa** (muchos se retomaron tras su primer informe: el rango incluye vueltas):

| pieza | rango | pasos | tokens | editar.py |
|---|---|---|---|---|
| ad1 | 22:04→23:45 | 92 | 16,0 M | 0 |
| ad3 | 22:04→23:45 | 90 | 15,9 M | 1 |
| ad8 | 22:37→23:52 | 114 | 19,8 M | 1 |
| ad2 | 22:46→23:45 | 130 | 27,0 M | 0 |
| ad4 | 22:46→23:45 | 127 | 27,8 M | 0 |
| ad9 | 22:46→23:45 | 149 | 28,2 M | 3 |
| ad6 | 22:46→23:40 | 137 | 28,8 M | 0 |

  Total agentes editor: **163,5 M**; mediana **27,0 M por pieza** — 1,6× la base EDICION (16,6 M), y todavía SIN
  texto, música ni cierre. Los 4 lanzados juntos a las 22:46 (ad2/4/6/9) son los caros (27-29 M): coinciden con los
  MemoryError del matte en paralelo (reintentos).
- **Costo de la sesión hasta acá: ≈ 250 M** (principal 75,4 + editores 163,5 + análisis/fork 11,6), para 8 piezas a
  medio editar (sin texto).

**Notas nuevas para el framework:**
11. **Aviso de estado entre sesiones**: la sesión auditada quedó bloqueada DOS veces esperando algo que ya estaba
    hecho en otra sesión. → Cuando una sesión termina una herramienta que otra usa, anotarlo en el traspaso/cola (hoy
    el traspaso sí lo dice, pero la sesión auditada no lo relee).
12. **Retomar agentes tras su informe** alarga su transcript: cada vuelta relee todo lo anterior de ESE agente (los
    de 27-29 M hicieron 127-149 pasos). Una corrección chica a un agente con 130 pasos cuesta más que un agente nuevo
    con brief corto.

## Qué medir al terminar
- Por pieza editada: pasos, tokens, minutos, corridas de `editar.py` (base de EDICION: 89 pasos · 16,6 M · 29 min · 7).
- Si los agentes `editor` usan `--seguir` tras un rojo y cuántas corridas hicieron (1ª medición del cambio del 28-09).
- Errores (Tracebacks, rc≠0, rojos), esperas (`sleep`/Monitor), imágenes leídas, lecturas de docs enteros.
- Imprevistos: ¿se asentaron en `IMPREVISTOS.md`? ¿los informes de los agentes traen la línea «Imprevistos asentados»?
- Etiquetas `[TAREA: …]` en cada pedido a agente.

## Análisis final
(pendiente — cuando la sesión termine)
