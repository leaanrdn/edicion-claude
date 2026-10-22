# RETRO 02-10 — réplica que no se parecía a su referencia · auditoría con Claude · sistema sin Claude

> Sesión del 01-10 23:40 → 02-10. Arrancó con «siento que R68-ad1 no tiene la misma edición que la referencia» y
> terminó con el plan aprobado de un análisis de referencias sin Claude. Este archivo junta TODO lo que salió:
> correcciones de Leandro, errores (los míos primero), lo implementado, qué hacer / qué no, y cómo se haría más
> rápido. Las reglas viven en `reglas/` y `CLAUDE.md`; esto es el porqué y el índice.
> Continuación: `analisis/PREFLIGHT-DETERMINISTA-ALCANCE.md` + plan `~/.claude/plans/el-sistema-sin-claude-playful-treasure.md`.

## 1. Correcciones y definiciones de Leandro (textuales, en orden)
1. «siento que R68-ad1 no tiene la misma edición que la referencia» → y precisó: desde el inicio debería haber b-rolls en pantalla dividida + un insert; hay un momento con muchos b-rolls y después «sólo a-roll una gran parte del video».
2. «no puedo que se tarde más de 20 min en analizar los videos de referencia de 1 renovada. y la idea de crear sistemas es que no utilice tokens y sea fiable.»
3. «yo no quiero mirar ninguna hoja ni nada.»
4. «el análisis del video de referencia tiene como objetivo REPLICAR clips y la edición. carteles, inserts, b-rolls, pantallas divididas, etc. (si el guión de Mentra es distinto en algo (clips) del video de referencia, se adapta).»
5. «crear un sistema completo de análisis de videos que sea lo más independiente posible de TOKENS y a la mayor velocidad posible. SIEMPRE CON PRECISIÓN Y CALIDAD PRECISA.»
6. c2: «los prompts de c2 los verifiqué y sí estaban perfectos. corrige edición.» · subtítulo de la referencia: «sí, pero acuérdate que aún rige lo de no tapar cabeza ni cuello.»
7. «usas claude únicamente para ver la diferencia de analizar/replicar entre claude (tokens) y el sistema (sin tokens), con el fin de mejorar la calidad y precisión al máximo del sistema.» · «no siempre, sólo en esta sesión. es como una auditoría comparatoria.» · «me confundía con "SIN TOKENS", ya que puedes utilizar otros modelos (gemini, gemma…). lo que no puedes es usar CLAUDE.»
8. «sé exacto con el gasto de tokens.» · «el sistema sin claude lo propuse con el fin de GASTAR AÚN MENOS QUE CLAUDE.»

## 2. ERRORES (qué pasó → regla que queda)
| # | error | regla |
|---|---|---|
| E1 | **R68-ad1 se editó repartiendo los b-rolls por CONTENIDO** en todo el video; la referencia los concentra al principio (hook · credencial · solución 1) y después es la médica sola. Leandro generó 9 clips que no se usan. | Réplica = primero la ESTRUCTURA de la referencia (en qué tramos hay b-roll y en cuáles la persona sola), mostrada ANTES de generar clips. |
| E2 | 11 luces contra CERO de la referencia; b-rolls de 1-1,5 s contra 2-5 s. La regla «réplica copia las transiciones» (23-09) vivía SÓLO en memoria; la ficha del agente decía «luz en todos los cortes». | Asentada en `reglas/TRANSICIONES-RITMO-SONIDO.md`, `ficha_pieza.py`, `editor.md`, CLAUDE.md, recordatorio. Pendiente: barrido de memorias sin regla. |
| E3 | Se entregó a `FINAL CLAUDE/` una réplica con el hook «provisorio» (faltaban 4 planos). | Réplica con planos de la referencia sin material → `-PROVISORIO`, no va a `FINAL CLAUDE/` (pendiente en `editar.py`). |
| E4 | El análisis de las 7 referencias de R68 estaba mal en TODAS: ficha de jj7 = otro video · jj5 con el formato al revés · jj6 11 planos de 16 · nadie medía transiciones, subtítulo, overlays ni endcard. | La «ficha visual» por subagente sale del flujo; el análisis se mide contra `analisis/verdad-referencias/`. |
| E5 | **Comparé tokens en DOS UNIDADES** (los «851 k» que devuelve el arnés por agente contra los «17,2 M» reales de `costo_renovacion.py`) y dije «20 veces menos». Era 9,2 M contra 17,2 M. | Todo número de tokens sale de `costo_edicion.py` / `costo_renovacion.py` (reales = input + caché + output; eq aparte). El `subagent_tokens` del arnés NUNCA se compara con esos. |
| E6 | Llamé «cara» a la auditoría con Claude comparándola con un sistema que no existía, y recién después contra la base medida. | Una propuesta se compara primero contra la BASE MEDIDA de lo que existe. |
| E7 | Dejé escrito que, hasta tener sistema, se auditara con Claude en cada tanda; y propuse que Leandro mirara una hoja de cuadros. Las dos cosas iban contra lo que él pedía. | Antes de proponer: decir en una línea el OBJETIVO y la RESTRICCIÓN como los entendí, y la unidad. Claude no mira video fuera del 02-10; Leandro no verifica nada. |
| E8 | En la ficha de c2 puse el corte en 5,375 s (el `t` del storyboard); el corte real del timeline era 4,767 s. El agente lo detectó. | Los tiempos de corte de una ficha se leen de `edit/timeline.json`, no del storyboard ni de la referencia. |
| E9 | Dos agentes dejaron su generador en el scratchpad (`gen_verdad.py`, `gen_f2.py`) porque el hook bloquea heredocs y el brief no decía cómo escribir. | Todo brief a un agente que crea archivos dice: «archivos con Write/Edit; un hook bloquea heredocs». |
| E10 | La sesión llegó a 98 pasos de hilo y **26,4 M reales (3,9 M eq)**: más que todas las auditorías juntas (16,4 M). | Ver §5: un tema por sesión. |

## 3. Bugs del sistema encontrados (no arreglados; entran en el comando nuevo)
- `preflight_referencias.py:58` busca la transcripción al lado del video; están en `_referencias/edit/transcripts/` → en R68 el preflight nunca cruzó imagen con voz.
- `objeto_en_mano.py:137` lee `w["word"]`; las transcripciones traen `words[].text` → dos formatos incompatibles.
- `frase_por_plano.py:40` manda a correr `transcribir.py` sobre `_referencias/`, que exige subcarpetas `ad*` y sale con error. No hay comando documentado para transcribir una referencia (jj6 y jj7 de R68 no la tienen).
- Tres rotadores de claves de Gemini distintos y tres scripts que no rotan; ninguno pide JSON estructurado salvo `scripts/banco/indexar_gemini.py`.
- `caja_sobre_aroll.py`: `--hasta` vale 68 por defecto (quedó de jj1); necesita los segundos limpios a mano; midió mal la caja del insert (y 52-70 % por 51-82 %) y un split como «abajo a la derecha».
- Scene score (umbral 0,12): ráfagas falsas en clips animados; no ve disolvencias, barras de luz, desenfoques ni nada que entre SIN corte.
- `costo_renovacion.py` atribuye por mención: la fila REFERENCIAS de R68 quedó inflada con esta sesión (39,1 M de hilo).
- `drawtext %{pts}` DESPUÉS de `fps` marca ~0,25 s adelantado; va ANTES (`-copyts` + `fps=N:start_time=0`).

## 4. Lo implementado
- **Reglas:** réplica copia cortes, largo de b-roll y aire de a-roll (`reglas/TRANSICIONES-RITMO-SONIDO.md`) · réplica lleva el subtítulo de su referencia sin tapar cabeza ni cuello (`reglas/SUBS-CARTELES-OVERLAYS.md`) · Claude no analiza video; «sin tokens» = sin Claude (`CLAUDE.md`).
- **Herramientas:** `scripts/verificar/sistema_vs_auditoria.py` (comparador sistema↔verdad) · `preflight_a_json.py` (adaptador para el puntaje base) · `caja_sub_y.py` (caja del subtítulo por diferencia de píxeles) · en curso: `scripts/comun/gemini.py` + `scripts/verificar/analizar_referencia.py` (piloto).
- **Verdad de prueba:** `analisis/verdad-referencias/` — R68 jj1-jj7 (ajuste) y R69 f1-f6 (CONTROL, no se mira para ajustar) en JSON + md; videos en `referencias/verdad/`. Puntaje base del sistema viejo en `_base-02-10/`.
- **Piezas:** c2 corregida (1 destello, subtítulo `caja` mv 492, «Día» como subtítulo; 8 min · 4,4 M) · c1 con la corrección escrita en `Downloads/R68/ad1/_FICHA.md`, espera los 4 `c1-HOOK-*`.
- **R68:** `_referencias/_AUDITORIA-02-10.md` + `_auditoria/jjN.md` mandan sobre el preflight; c3-c7 no se generan ni editan con los planes viejos.

## 5. Cómo se hizo y cómo se haría más rápido
| lo que se hizo | costo medido | forma mejor |
|---|---|---|
| Diagnóstico de ad1: leer cola, ficha, preflight, split.json, y recién después el scene score de referencia y entregable | ~12 pasos de hilo | **El scene score de los dos videos es el PRIMER comando** (una línea de ffmpeg): racimos = transiciones, distancia entre cortes = ritmo. Queda como gate `edicion_vs_referencia.py` (plan, paso 6). |
| Auditoría de R68 en dos tandas (jj1 sola, después 4 agentes) + un agente aparte para pasarla a JSON | 9,3 M + 2,4 M · 73 + 17 pasos | **Como R69:** todos los agentes de una, a ciegas, escribiendo `.md` Y `.json` directo: 7,1 M por 6 videos (≈1,2 M por video), 3-5 min cada uno. |
| Preguntas de ida y vuelta sobre costo con números en unidades distintas | 4-5 turnos de más | Medir con `costo_edicion.py` ANTES de afirmar; una sola tabla, una sola unidad. |
| Toda la sesión en un hilo (diagnóstico + corrección + auditoría + plan + asentar) | **26,4 M reales · 98 pasos** (≈270 k por paso) | **Un tema por sesión**, con archivo de traspaso: (1) diagnóstico y corrección de la pieza · (2) auditoría · (3) plan del sistema. El mismo paso cuesta 3-5 veces menos con contexto chico. |
| Mensajes de estado después de cada agente que terminaba | 1 paso cada uno | Esperar a que termine el lote y reportar una vez (salvo que Leandro pregunte). |
| Exploraciones de plan con 2 agentes Explore | 1,0 M · 8 min | Bien: devolvieron los datos que cambiaron el plan (98,5 % caché leída; bug de la transcripción). |

**La lección de fondo sobre tokens:** en este proyecto el 98,5-99 % de lo que gasta el hilo es CACHÉ LEÍDA: el contexto releído en cada paso (256-340 k). Costo = pasos × contexto. Se baja con menos pasos (un comando en vez de diez), con salidas cortas (lo que entra al contexto se relee hasta el final de la sesión) y con sesiones nuevas; no cambiando de modelo.

## 6. Qué hacer / qué NO hacer
**Hacer**
- Réplica: estructura, cortes, largo de b-roll, subtítulo y música = los de SU referencia; lo que nuestro guión no tiene, se adapta y se declara.
- Mostrar a Leandro el plan de edición de la réplica (tramos con b-roll, formato de cada plano) ANTES de generar clips.
- Medir antes de afirmar; decir el nivel (medido / derivado / estimado) y la unidad.
- En un brief: tarea, rutas, qué entregar, «Write/Edit, no heredoc», y qué NO leer si es una lectura a ciegas.
- Lanzar los agentes de un lote juntos (≤ 4) y pedirles el formato final directo.

**No hacer**
- Usar Claude para mirar video (permiso sólo del 02-10) ni pedirle a Leandro que verifique algo a mano.
- Tomar la «ficha visual» o el preflight viejo como verdad donde exista `_auditoria/`.
- Poner luz en todos los cortes de una réplica, ni `montserrat2` por default.
- Entregar a `FINAL CLAUDE/` una réplica con planos faltantes.
- Comparar el contador del arnés con los millones de `costo_*.py`.
- Casos especiales por nombre de archivo o por tiempo al ajustar el sistema contra la verdad.
- Seguir una sesión larga cuando cambia el tema.

## 7. Costos medidos de la sesión (`costo_edicion.py --desde 2026-10-01T23:30`, tokens reales)
| trabajo | agentes | reloj |
|---|---|---|
| auditoría R68 (7 videos) | 9,3 M · 73 pasos | ~28 min en dos tandas |
| auditoría R69 (6 videos, control) | 7,1 M · 58 pasos | ~6 min (4 agentes en paralelo) |
| corrección de c2 | 4,4 M · 36 pasos | 8 min |
| verdad en JSON + comparador + puntaje base | 2,4 M · 17 pasos | 5 min |
| exploraciones y consulta de doc | 1,5 M | — |
| piloto Gemini (en curso al escribir esto) | 1,8 M parcial | — |
| **hilo principal de la sesión** | **26,4 M · 98 pasos** (parcial) | ~160 min activos |

## 8. Pendiente
1. Piloto Gemini estructurado sobre R68 → decide si se construye el resto (plan, pasos 1-7).
2. c1: esperar los 4 `c1-HOOK-*` y lanzar la corrección (`ad1/_FICHA.md`). Decisión abierta: subtítulo fijo a la altura de la costura y estilo `caja` (por la regla nueva de réplica correspondería; confirmarlo al lanzar).
3. c3-c7: corregir planes y prompts contra la sección 5 de su `_auditoria/jjN.md`, regenerar doc y PDF.
4. `-PROVISORIO` en `editar.py` · barrido de memorias sin regla · fila en `OPTIMIZACIONES-LEDGER.md` al medir el sistema nuevo.
5. Falta la transcripción de `jj6` (R68).
