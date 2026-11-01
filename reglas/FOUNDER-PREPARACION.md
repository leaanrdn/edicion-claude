# Preparación estándar de una renovada FOUNDER (VIGENTE 28-10)

✅ Aprobada por Leandro 28-10 16:3x («4 reco sí, pero tener ojo con los cambios a b-rolls cuando un tercio tiene poco sombreado»): los pasos, las dudas capeadas y los choques A-E van como la recomendación (§5). Fuentes: `Downloads/AUDITORIA-TOKENS-2026-10-28/1-preparacion-H60-H64.md` y `2-preparacion-H65-H68.md` (medidos con `procesos.jsonl` y `uso_ventana.py`). Lo no medido dice ESTIMADO. El paso 6 (gate de plan) y la línea «prep» del contador los construye un agente HERRAMIENTA (28-10); hasta que existan, el coordinador los cruza a mano con la lista del paso 6.

## En una frase
Preparar H61, H63, H64, H65 y H66 costó 1 a 10 M de tokens y 0,5 a 2 h. Preparar H68 costó ≈ 50 M (medido en ≈ 30 agentes) y 5 h 40. No se agregó ningún paso nuevo a la ruta: se sumaron un criterio de Opus de 2 h 25 (19 M), lentes, refutadores y 6 fichas por agente (9,4 M). Los errores de preparación (#60, #61, #62, #63, #88, #93) eran reglas ya escritas que ningún gate local miraba: los revisores no los evitaron, un gate sí.

## 1. Pasos fijos y mínimos, en orden

| # | paso | quién | tiempo y tokens de referencia |
|---|---|---|---|
| 1 | Estado de la cuenta: `registro_renovadas.py --comparar` y nombre de carpeta con `tanda_nombre.py` (la carpeta RENOVADA-4 es H59; rechazar nombres ambiguos) | SCRIPT (0) | segundos |
| 2 | Crudos: extraer del zip sólo cuerpo + R1 de cada H, copiar a `…-CRUDOS/F1-F6.mp4`, md5 contra lo ya usado | SCRIPT (0) | ≈ 10 min (H66: 17:33 → 17:57 incluye el paso 3) |
| 3 | Transcribir por pedacitos + re-oído large-v3, `tomas_founder`, gates de toma (`inicio_de_toma`, `fin_de_toma`, `intentos_repetidos`), `adN/01.mp4`, `mapear_pieza` ×6, `prellenar_edicion.py` | SCRIPT (0 de Claude) | `_TIEMPOS-PROCESOS`: Preparar = 6 min (H65), 12 s (H66) |
| 4 | Leer `DEFAULTS-FOUNDER` (sección 2) y mirar si algo la pisa. Si no pisa nada, no se pregunta nada | CRITERIO (coordinador) | 5 min, < 0,5 M |
| 5 | PROPUESTA DE DIVERSIFICACIÓN (exigida por `FOUNDER-GRABACION-REAL.md`, 27-10) + `_PLAN-EDICION.md`: UNA pasada, UN agente, formato por video elegido desde `catalogo_plan.json`, no de memoria | CRITERIO (1 agente, Opus directo, nunca dentro de Workflow) | referencia H65/H66: 1,0-1,8 M y ≈ 20 min |
| 6 | GATE DE PLAN (por hacer, 0 tokens): lee `_PLAN-EDICION.md` y verifica formato (no nombre) distinto por video, croma escala 1 sólo con fondo 3D, eventual de 2 renglones, tope 2,2 s, música no repetida, ganancia de sombra > 1 sin declaración, ventana «últimas 6» de b-roll, tono único y presente | SCRIPT (nuevo) | segundos; habría cazado #60, #88 y #93 |
| 7 | Mostrar el plan a Leandro UNA vez (pegado entero, con la lista de CHOQUES si hay) y esperar su OK | CRITERIO de Leandro | la espera no cuenta como costo |
| 8 | Plan de b-roll: `plan_broll.py` + `broll_reuso_founder.py` (ya es script) | SCRIPT (0) | minutos |
| 9 | Fichas: `ficha_pieza.py <T> <p> --decisiones-auto` ×6 (local). El coordinador completa sólo los NÚMEROS de criterio de cada DECISIONES | SCRIPT + criterio corto | ≈ 5 min; los hooks arrancan apenas su ficha esté lista |
| 10 | Primer editor Sonnet, 1 por pieza, máx. 2 a la vez (31-10) | agente | desde acá corre la vara de edición (hook ≈ 25 min, completo ≈ 1 h) |

Regla de orden vigente que ya lo respalda: «La preparación es CORTA y va antes de editar» (`SISTEMA-Y-PROTOCOLO.md` § Orden dentro de una renovada). En H65 el plan se terminó con los editores ya corriendo: es válido si el gate del paso 6 pasó para esas piezas.

## 2. Dudas que se repiten, capeadas (default → sólo se pregunta si…)

| duda | en cuáles | default propuesto | se pregunta a Leandro sólo si |
|---|---|---|---|
| B-roll de hooks: Flow, banco o stock | H60, H61, H63, H64, H65, H66, H67, H68 (cambió 3 veces en H65-H68) | La regla del 28-10 ya lo cierra: Flow nuevo si se puede; si no, banco NUNCA usado; si no, stock nuevo. Cuerpos sin cambio. Leandro no tiene acceso a Flow | no queda ni banco nuevo ni stock para cubrir un hook |
| Mismo cuerpo y `--sin-luz` | H60, H61, H63, H64 | Mismo cuerpo `FOUNDER-CUERPO-RENOVADAS-sinmusica.mp4`, `--sin-luz`; sólo varían hooks. Contestado «sí» siempre | llegó un cuerpo nuevo (H66-H68 lo fueron) |
| Cartel sí o no por video | H60, H61, H63, H64 | POOL variable (regla 23-10): algunos sin cartel, otros con texto eventual, nunca igual en toda la tanda. El plan lo decide | un cartel del doc madre quedaría largo y no se puede reescribir |
| Colores de texto | H61, H64 | LIBRES (29-10, pisa la paleta Mentra): armonía del video (1 base + ≤2 acentos, uno domina) y contraste medido | — (si no llega al contraste: sombreado, o caja sólo en cartel) |
| B-roll no repetido | H60, H64 | `broll_reuso_founder.py` más ventana «últimas 6» para `pitido/` y `sublingual/` (gate pendiente, ver 5 abajo) | el gate da rojo y no hay reemplazo |
| Música de los completos | H61, H63, H64, H65, H66, H67, H68 | Una pista de la pool por completo, no repetida con la tanda anterior, ≤ 3 s más corta con fade OK (25-10), `--musica` con extensión | la pool no alcanza (#85: 7 pistas, H66 usó 6) → avisar ANTES de planear |
| Frasco del banco | H66, H67, H68 | Frasco 0 salvo que el guión lo nombre | el guión lo exige |
| Sombra del texto eventual | H65, H66, H67, H68 | Valor propio de ESA pieza en su ficha. En el plan global: igual a la del sub (ganancia 1). Ver CHOQUE B abajo | el contraste medido da menos de 4,5:1 |
| Tono de tinnitus / insert del oído | H63, H64, H65, H67, H68 | Tono sólo con disparador «pitido» o «zumbido» en el guión; UNA sola capa; el gate del cierre verifica «presente y único» | el guión menciona el sonido sin disparador claro |
| Rojos: frenar y preguntar | H66, H67, H68 | Ya respondido 28-10: ROJO → MUESTRA a Leandro apenas aparece; sólo con OK sobre la muestra se entrega | — (no cambia) |
| Transcripciones dudosas («consumido», etc.) | H65, H66 | Se decide por regla, no se pregunta (como se hizo en H66-H68) | afecta una cifra o dato del cliente |

## 3. Lo que NO se hace

- Criterio creativo de Opus de 2 h 25 y 398 pasos (19 M). Un solo agente, una sola pasada, con tope (sección 4).
- Lentes de revisión (5,4 M) + refutadores (3,7 M) + revisores (4,1 M) + verificador adversario (1,6 M) sobre el plan. Lo cubre el gate del paso 6.
- Dos redacciones del mismo plan (Sonnet v2 y después Opus v3: 2,6 + 4,1 + 2,4 M).
- Seis fichas por seis agentes (9,4 M, 51 min, hooks frenados). Las fichas son `--decisiones-auto`.
- Propuestas de H66, H67, H68 y H69 todas por adelantado el mismo día: una renovada a la vez (`SISTEMA-Y-PROTOCOLO.md` § Una renovada a la vez).
- Copiar a todo el plan un valor sacado de UN caso (la sombra 3,5 de H66 → #93).
- «Opus MAX» dentro de un Workflow: corre en Sonnet (#78, ≈ 13 M tirados). Si se necesita Opus, `Agent` directo.
- Preguntarle a Leandro dos veces lo mismo, o lo que ya contesta la tabla de la sección 2.

## 4. Vara de tiempo y tokens por paso

| paso | medido (qué renovada) | vara propuesta | si la pasa |
|---|---|---|---|
| Crudos + transcribir + prellenar | 6 min (H65), 12 s (H66) en `_TIEMPOS-PROCESOS`; agente `prep-h6x` 15-25 min y 26-41 pasos (H60-H64) | ≤ 30 min, ≤ 1,5 M | mirar IMPREVISTOS por síntoma |
| Propuesta + plan | H66: 1,0-1,8 M y ≈ 20 min; H68: 2,6 M (propuesta) + 19 M (Opus criterio) | ≤ 2 M y ≤ 30 min por renovada | cortar y mostrar lo que hay |
| Todo el bloque «preparar» por renovada | H61: 26 min y 1,3 M medidos (ESTIMADO 2-4 M con coordinador); H63: 32 min; H64: 59 min y 9,6 M (incluye 1,3 M de otro chat); H65: 1 h 02 y ≈ 5,7 M; H66: 2 h 10 y ≈ 5,6 M | ≈ 1 h 40 y ≈ 5,6 M (mediana H65/H66); tope duro ≤ 2 h y ≤ 10 M | aviso a 3 veces la mediana (≈ 17 M) y parar |
| H68 (el atípico) | 5 h 40 y ≈ 49,6 M en agentes + 5-8 M de coordinador (ESTIMADO) | no es vara, es el caso a evitar | — |
| Ficha | H68: 51 min y 9,4 M con agentes | ≤ 10 min, ≈ 0 M (script) | — |
| Edición (referencia, ya vigente) | hook ≈ 25 min, completo ≈ 1 h, UGC IA ≈ 45 min | se pasa > 30 % → explicar causa medida | — |

Falta medir: no hay línea «prep: de-a, N agentes, M tokens» en `costo_edicion_tanda.py`; los tokens de la preparación de H67 y del coordinador de H68 son ESTIMADOS. Propuesta: sumar esa línea con aviso a 3 veces la mediana de las últimas 3.

## 5. Choques RESUELTOS (Leandro 28-10: «reco sí»)

- **A · Tope:** al pasar ≤ 2 h o ≤ 10 M (o 3× la mediana), la preparación FRENA y AVISA a Leandro con lo que hay; decide él si sigue. Nunca se edita a ciegas con un plan flojo (NO FALLAR > velocidad > tokens).
- **B · Sombra / contraste:** se mide UNA vez por video y por zona de texto (tercio superior / inferior, donde viva el sub, el eventual o el cartel) sobre el a-roll → sombra base del video en esa zona. ⚠ Leandro: «ojo con los b-rolls cuando un tercio tiene poco sombreado» → cada b-roll que cae debajo de texto se mide UNA vez; si con la sombra base no llega, SÓLO ese b-roll lleva sombra más fuerte o el texto se mueve. Nunca se sube la sombra de todo el video por un caso (#93). El gate verifica esos valores, no texto por texto.
- **C · Música:** la elige el coordinador de la pool (no repetida con la tanda anterior); a Leandro se le pregunta sólo si faltan pistas, ANTES de planear.
- **D · Propuesta:** el mismo contenido que la de H65 (formatos, 2.ª línea, sub, acento, apertura, ARRANQUE ≥ 3 s…), escrita por UN agente en UNA pasada y verificada por el gate del paso 6.
- **E · Una renovada a la vez:** se prepara y entrega de a una; la siguiente se anota «⏭ después».
- Pendiente de no inventar: el gate de «ventana últimas 6» para `pitido/` y `sublingual/` entra en el gate del paso 6; mientras no exista, se cruza a mano.

## 6. Qué se construye (HERRAMIENTA 28-10)

1. Gate de plan (paso 6), 0 tokens.
2. Archivo `DECISIONES-COMUNES-FOUNDER.md` con la tabla de la sección 2.
3. Línea «prep» en `costo_edicion_tanda.py`.
4. Arreglar `hook_mas_cuerpo` (tres rehaceres en H64: firma de `_sonido_broll`, `--musica` sin extensión, música corta).
5. Hook que impida Opus dentro de Workflow.
