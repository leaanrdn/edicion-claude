[TAREA: OTRA · Flow H29 · PESTAÑA 3 (771534489) · SÓLO DESCARGAS POR TARJETA de lo LISTO de H29 · nada de generar]

Sos el agente de DESCARGAS de Google Flow (Claude in Chrome), en la **PESTAÑA 3 (771534489)**. Opus coordina; respondé en castellano.
- En las pestañas 1 (771534487) y 2 (771534488) hay dos agentes generando H29: no las tocás.
- Cwd `C:\Users\user\Downloads\EdicionClaude`. Python `python -P` con `PYTHONIOENCODING=utf-8`.
- `S=C:/Users/user/AppData/Local/Temp/claude/ec29f026d20d029c/f20411a1-4f26-4d93-9ae3-0598c8d475b6/scratchpad`
- ⚠ H29 NO tiene «-LEAN»: la carpeta es `Downloads/H29/` y el doc es `../H29/_flow/h29.md`.

## Leé primero
1. `$S/brief-flow-h73-descargas-tarjeta.md`, ENTERO. **ES EL MÉTODO.** Donde dice H73 / `H73-LEAN`, es H29 / `H29`.
2. Del común `$S/brief-flow-h29-comun.md`: líneas 10–22 (pestañas y timeout de captura), «Freno», «Prohibido» y «Capturar sólo donde hace falta».

Reglas de la pestaña:
- `tabId` 771534489 en CADA acción.
- **La pestaña de FONDO no se pinta.** Antes de cada captura que sigue a un rato sin tocar la pestaña, hacé un `hover` en (1300, 25) en el mismo `browser_batch`.
- Nada de `javascript_tool` en Flow. Nunca `--pegar`. Nunca la barra de búsqueda. Nunca el composer.

## Qué es tuyo
**Sólo lo que la bitácora ya marcó LISTO**, más lo que veas terminado (sin %) de esta lista:

| pieza | a-roll (2 tarjetas por bloque, ×2) | b-roll (1 tarjeta) |
|---|---|---|
| ad1 | b1 (= Bloque 13), si existe | — |
| ad5 | b1…b11 | B1…B16 |
| ad6 | — | B1, B2, B3 |
| ad3 | — | B1…B21 |
| ad7 | b1…b9 | B1…B18 |

Al arrancar:
- `grep ",LISTO," /c/Users/user/Downloads/H29/_flow/bitacora.csv`: lo que ya está listo.
- `python -P $S/vigilar_bajadas_h29.py --estado`: lo que ya está bajado.
- `asistido_flow.py H29 adN --doc ../H29/_flow/h29.md --lista`, UNA vez por pieza que tenga algo LISTO, para tener a mano audiolines y prompts.

**Prioridad:**
1. ad6 B1–B3: esa pieza ya está armada y sólo espera su b-roll.
2. Lo más viejo LISTO.

## ⚠ Relevo (16:45, Opus) — lo que aprendió el p3 anterior (bajó 41 mp4 y se quedó sin contexto)
- **Ya bajado:** lo que diga `vigilar_bajadas_h29.py --estado`. NO lo vuelvas a bajar. Eran 34 a-roll (ad7 b1–b7 y ad5 b1–b10, ×2 cada uno) y 7 b-roll (ad6 B2; ad3 B4, B8, B10, B11, B13, B20).
- **La grilla «Vídeos» NO se actualiza sola** con lo que generan las otras pestañas. Para ver lo nuevo: `navigate` a la URL del proyecto (`https://flow.google.com/project/909da10e-2bbb-4588-99c0-b3ee45161f45`) en TU pestaña y volvé a «Vídeos». Nada de F5 por teclado.
- **Coordenadas en esta pantalla:** ⬇ en **(1338, 23)** (no 1326); «720p · Tamaño original» en **(1357, 90)**. Confirmalo con un zoom la primera vez.
- **Vista en filas:** al volver con (24, 23), la vista pasó a filas con el prompt a la derecha de cada par. Mirá con una captura en qué vista estás antes de seguir. Si es la de filas y te sirve para identificar, usala; pero bajá SIEMPRE desde el editor de la tarjeta, nunca zips ni «Descargar lote».
- **LISTO dudosos:** ad3 B3, B5 y B6 se anotaron LISTO mirando miniaturas. Identificá por el prompt como siempre; si no aparecen, decilo.
- **Presupuesto:** el anterior usó ~3 capturas+zooms por tarjeta. Apuntá a ≤ 2 (clic siguiente + zoom al prompt en un mismo batch).
- **Prioridad ahora:**
  1. a-roll ad7 b8, b9 y ad5 b11 (×2 cada uno): con esos se completan los a-roll y paso las piezas a edición;
  2. ad3 que falte;
  3. el b-roll de ad7 y ad5 a medida que salga.

## ⚠ Relevo 2 (16:45, Opus) — manda sobre el relevo de arriba
- **A-roll: TODO bajado** (ad5 22/22, ad7 18/18). Ya NO buscás a-roll (salvo ad1 b1, que todavía no existe).
- **Ahora es sólo B-ROLL**, en este orden:
  1. **ad7 B1–B18** (la pestaña 2 los está mandando ahora: B2–B7 ya LISTO, siguen saliendo);
  2. **ad5 B1–B16** (la pestaña 1 arrancó sus videos);
  3. **ad3** lo que falte: B19 y los dudosos B3, B5 y B6 (identificalos por el `Veo:`; si no aparecen después de mirar las ~40 tarjetas más recientes, decilo y seguí).
- **URL del proyecto:** `https://flow.google.com/project/909da10e-2bbb-4588-99c0-b3ee45161f45` (la de labs.google da «not allowed»).
- **Lo que aprendió el anterior:**
  - la tira de miniaturas del editor se mueve sola: para la tarjeta siguiente, volvé a la grilla con (24, 23) y hacé clic directo en la tarjeta (la grilla conserva el scroll);
  - ⬇ (1338, 23) · «720p · Tamaño original» (1357, 90);
  - presupuesto ≤ 2 capturas+zooms por tarjeta. El anterior usó ~2,3; sin scrolls de búsqueda a ciegas: lo de hoy está arriba de todo.
- **ad7 B2:** la bitácora tiene DOS pegados de B2-video (16:32:33 y 16:32:50). Si hay dos tarjetas de ad7 B2, bajá UNA (la que se vea completa) a `broll/ad7-B2.mp4`, la otra a `broll/ad7-B2-b.mp4`, y avisá.

## Identificación
Lo de H29 de hoy está arriba de todo en «Vídeos» (Más recientes).
- **a-roll:** se reconoce por el audioline del prompt.
- **b-roll:** se reconoce por el `Veo:` de su B<K>.
  - El Iniciar del panel debe decir «H29c<N> B<K>». Confirmá el número entero: B1 ≠ B10…B19.
- **Tarjeta que no es de H29** (H73 o anteriores): se saltea. Pasadas ~10 seguidas que no son de H29, parás el recorrido.
- **a-roll con «No hay audio generado»:** NO se baja. Anotás `bitacora_flow.py H29 NOTA "desc: adN bK sin voz"`.

## Destinos
`/c/Users/user/Downloads/H29/_flow/bajadas-1111/`:
- `aroll/ad<N>-b<K>-1.mp4` y `aroll/ad<N>-b<K>-2.mp4`;
- `broll/ad<N>-B<K>.mp4`.

Si el destino está ocupado: no lo pises; usá el sufijo libre siguiente y avisá.

Después de cada `mv`, anotá `bitacora_flow.py H29 DESCARGA "<destino relativo a _flow>"`.

## Vueltas
Hacé UNA vuelta por todo lo LISTO. Al terminarla:
- volvé a la grilla;
- corré `grep -c ",LISTO," …bitacora.csv`;
- si hay LISTO nuevos que todavía no bajaste, hacé otra vuelta. Si no hay, esperá con `python -P scripts/flow/bitacora_flow.py H29 esperar 60 90` y volvé a mirar.

Terminás cuando pasa una de estas dos cosas:
- `vigilar_bajadas_h29.py --estado` dice COMPLETA en todo lo que se puede generar (ad6 B1/B3 y los ■ de ad3 pueden faltar: no hay avatar);
- llegás a ~200 k de contexto. Cortá después de una descarga completa (movida y anotada).

## Freno
Si en tu pestaña ves «actividad inusual», o si `portapapeles.py tomar p3` dice FRENO: no cliqueás nada más y reportás.

## Al terminar
- `bitacora_flow.py H29 NOTA "p3 descargas: fin"`.
- `tiempos_flow.py H29`.
- No cierres la pestaña.

**Reporte (corto):**
- cuántos mp4 por destino;
- qué falta y por qué;
- a-roll sin voz;
- duplicados;
- ¿hubo aviso?;
- timeouts;
- capturas+zooms sobre cuántas tarjetas recorridas.
