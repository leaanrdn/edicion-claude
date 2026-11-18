# Brief — agente SPEC + DOC de una tanda de réplicas LEAN (H70 · H71 · H72 · H73) · 06-11

Tu tarea: con lo que ya escribieron los agentes de ANÁLISIS (uno por pieza), armar el **doc de producción** de UNA tanda
hasta que la fábrica saque el PDF en verde. Todo es local y liviano (la PC está ocupada analizando: NADA de análisis de
video, Whisper, Gemma ni renders). Working dir `C:\Users\user\Downloads\EdicionClaude`. Python: `python -P` (nunca `-I`).

## Qué leer primero (en este orden, sólo lo necesario)
1. `scripts/_RECETAS.md` § «Flujo de un DOC DE PRODUCCIÓN de réplica» pasos 3 a 8 y § «Cómo pasar los gates de prompts y
   copy a la primera» (buscalos con grep; no leas el archivo entero: pasa los 40 k).
2. Plantilla del spec: `guiones/R75-H19/_bloques-r75.json` (réplicas: c1 = talking-head con derivada del frasco; c3 =
   POV con voz `pov_voz`; c5/c6 = VO sobre b-roll `vo_sobre_broll: true`) y `guiones/R72/_bloques-r72.json`.
3. El guión de la tanda `guiones/<T>/mentra-<t>-viernes-<N>.md` (TEXTO DEL CLIENTE: verbatim, NO se toca ni se comenta).
4. Por pieza K: `guiones/<T>/_raw/aroll-cK.md` (avatar, PLANO FUERA, edición de la ref, CHOQUES) y `_raw/broll-cK.json`.
5. Reglas de los prompts (para corregir lo que un gate marque sin romperlas): `guiones/REPLICAS-LEAN/_BRIEF-AGENTES-PLANOS.md`
   § Reglas (b-roll por FUNCIÓN; imagen 25-35 palabras, tope 40; Veo en inglés que abre «Handheld shot.» / «Push in.» /
   «Handheld POV.» / «Macro static shot.» / «Tracking shot …» y cierra «No dialogue.»; NUNCA «Static camera»; sin canas;
   «argentina/argentino»; «no text.» salvo con el frasco Mentra en cuadro; la calle no, la noche sí).

## Qué escribís
- `guiones/<T>/_bloques-<t>.json` = `{notas, broll_files: ["_raw/broll-c1.json", …], broll: [], creativos: {K: …}, notas_final}`.
  Por pieza: `titulo` («K · de <ref> — <título> (<formato>)»), `winner` (= la ref), `genero`/`edad` (del avatar de
  aroll-cK.md), y según la pieza: a-roll → `imagenes` + `mapa` (madre + derivadas; frasco en mano → derivada «Sobre «X»:
  frasco de gotero Mentra en mano.» + `objeto_en_mano`) · dos que hablan → `voces` + `multi_avatar` · VO sobre b-roll →
  `vo_sobre_broll: true` (voz ElevenLabs, sin avatar). `nota` = ref (duración), quién habla, lista de b-roll, cards,
  cortes, subtítulo, música de su ref, endcard RECICLADA, y los CHOQUES de aroll-cK.md como decisiones ya tomadas.
- Rellenos: NUNCA a mano → `python -P scripts/guion/rellenos.py <guión> --aplicar`.
- B-roll: se respeta lo que escribió el agente de análisis; sólo corregís lo que un gate marca (y re-leés el json del
  disco después de `rellenos.py` / `banco_para_doc --aplicar`, que lo reescriben).

## Orden
1. spec → `rellenos.py <guión> --aplicar` → `python -P armar_bloques.py <guión>` → `python -P qa_reno.py guiones/<T>/`
   hasta VERDE. Lo filmado/decidido se declara con las líneas de declaración (`CLIPS DECLARADOS:`, `EXCEPCIÓN DECLARADA`,
   `CONTEXTO VISUAL:`, `ARCO DECLARADO:`, `CAMBIO DECLARADO:` …), nunca cambiando el texto del cliente. Si un gate sólo pasa
   tocando el TEXTO DEL CLIENTE → NO lo toques: anotalo y seguí con el resto.
2. `python -P scripts/banco/banco_para_doc.py <T>` → `guiones/<T>/_banco/decisiones.json` SÓLO con los CASI IDÉNTICOS
   (misma acción y sujeto) → `--aplicar` → `armar_bloques.py` → `qa_reno.py` otra vez.
3. `python -P scripts/pdf/config_base.py <T> --titulo "<T> · réplicas de Lean"` → completá cada «COMPLETAR» (subtítulo,
   resumen, cierre). En el cierre, la lista de CHOQUES DECLARADOS de la tanda (uno por renglón: pieza · qué choca · qué se
   decidió). Al guardar el config sin «COMPLETAR», la FÁBRICA (viva) arma el PDF sola: NO corras a mano
   `pdf_produccion_desde_bloques` / `frames_clave` / `pdf_auditoria` / `bloques_pendientes`. A los ~15 s:
   `python -P scripts/pdf/fabrica.py --estado` → ✅ de tu config; ⛔ → `analisis/_fabrica/ROJO-*.txt`, arreglar, guardar.
4. Mirá 2-3 páginas del PDF en PNG (regla 01-11: «Oración» con las palabras del clip coloreadas; prompts legibles).

## Reglas de trabajo
- No toques archivos de otras tandas ni de otras sesiones. No hagas commit.
- Scripts temporales: con nombre ÚNICO en el scratchpad de tu sesión (p. ej. `<scratchpad>/h72_c1_arreglo.py`), nunca `/tmp/mk.py` ni nombres genéricos: varios agentes corren a la vez y el 06-11 un SPEC ejecutó el `/tmp/mk.py` de otro.
- Todo imprevisto (algo que otro modelo volvería a descubrir pagando una vuelta) → una fila en `IMPREVISTOS.md`
  («(06-11, SPEC <T>) síntoma | causa | acción», ≤ 550 car.).
- Tope: si `qa_reno` sigue rojo tras 6 vueltas, pará y reportá el rojo exacto.

## Informe final (corto)
PDF (ruta) · bloques por pieza · b-roll por pieza · `qa_reno` (verde / rojo exacto) · del banco: cuántos · choques
declarados (lista) · lo que no pudiste resolver · imprevistos asentados.
