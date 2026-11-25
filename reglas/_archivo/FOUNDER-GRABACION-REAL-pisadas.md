# FOUNDER-GRABACION-REAL — reglas PISADAS (archivo)

Sacadas por `scripts/sistema/archivar_pisadas.py`. NO son vigentes: la vigente está en `reglas/FOUNDER-GRABACION-REAL.md`.

### Reglas traídas del índice (2026-10-09) — era la línea 284

- (PISADO 20-10 → sub PEGADO a cabeza+cuello, SUBS § uso del espacio) ⛔⛔ **SUBTÍTULO AL MEDIO (Gonza vía Leandro 05-10, pisa «persona centrada → sub ABAJO»): el subtítulo va SIEMPRE en la banda del MEDIO del cuadro (vertical), salvo que ahí haya CABEZA o CUELLO del que habla; en ese caso, al espacio libre más cercano al medio (abajo del cuello).** Ejemplos de Gonza: médico de plano medio → el sub sobre el pecho, a media altura; 3D arriba + PIP abajo → el sub en el centro. Vale para toda edición nueva; los rehooks R72/R73 ya entregados quedan como están. Detalle `reglas/SUBS-CARTELES-OVERLAYS.md` § Uso del espacio.

### Arranque rotativo entre videos de una renovada (10-10) — era la línea 325

⚠ (PISADO 20-10: ahora como mucho TRES estilos por hook → § Arranque con B-ROLL, párrafo 20-10 «PISA dos topes»; la parte de la canción única sigue) Por HOOK, como mucho DOS estilos visuales distintos (a-roll + b-roll fullframe/cutaway · pantalla dividida · pip croma · card de comentario …): p. ej. pip croma + cutaways, o split + cutaways, nunca pip + split + cutaway en el mismo hook. Y un hook pegado a un cuerpo+CTA lleva UNA ÚNICA canción de punta a punta (la música propia del cuerpo se saca: voz FV4 del cuerpo + una sola pista sobre todo). (Leandro 10-10) (Leandro 10-10: «recuerda que sea una unica canción. y por hook, no más de 2 distintos estilos visuales(a-roll+b-rollfullframe, pantalla dividida, pip croma, etc )»)

### Arranque rotativo entre videos de una renovada (10-10) — era la línea 327

⚠ (PISADO 20-10: vale SÓLO para REHOOKS; FOUNDER/réplica/UGC IA llevan los b-rolls que pida cada formato → § Arranque con B-ROLL, párrafo 20-10 «PISA dos topes») Por HOOK, como mucho DOS b-rolls a pantalla completa (cutaway full). El fondo de un pip croma, las cards y Gonza bajado NO cuentan. Si el arranque es b-roll, ese clip ya es uno de los dos: en una enumeración ("con el ventilador, con la tele y con ruido") se eligen 2 y el resto queda en Gonza. (Leandro 10-10, H22) (Leandro 10-10: «no poner mas de 2 b-rolls fullscreen en los hooks»)

### Formato LETTERBOX (cita a refutar) en FOUNDER (23-10) — era la línea 464

⚠ (PISADO 25-10 noche por el párrafo «SUB APILADO»: en letterbox no hay sub de una línea ni eventuales sueltos; sigue valiendo: ningún texto en el «piso» de la barra y nada se solapa) ⛔⛔ (25-10, Leandro, H65 ad1) LETTERBOX: (1) el SUBTÍTULO va ARRIBA de la barra negra inferior (pegado a su borde de arriba, dentro de la ventana y por encima del difuminado; sin tapar boca/mentón ≥30 px), NUNCA «en el piso» (centro de la barra de abajo, el y≈1725 que `letterbox.py` escribe en `_letterbox.json`). (2) Los TEXTOS EVENTUALES a destempo (renglón 1 desde la izquierda, renglón 2 desde la derecha) NUNCA se tapan entre ellos: cajas separadas ≥30 px en todo cuadro, medidas con script. (Leandro 25-10: «el texto eventual está mal organizado (posicionalmente), ya que se tapan entre ellos. los subtitulos prefiero que no estén en el piso, sino en arriba de la barra negra inferior.») (Leandro 25-10: «además el texto eventual está mal organizado (posicionalmente, claro), ya que se tapan entre ellos. los subtitulos prefiero que no estén en el piso, sino en arriba de la barra negra inferior.»)

### 5 · Composición (split / PIP), SIN texto — era la línea 129

- (PISADO 21-10 → algo distinto cada 3 s) ~~**NUNCA más de 5 s de talking-head SOLO**~~ DEROGADA 21-10 por la de arriba (Leandro 29-09: todos los videos FOUNDER, sólo FOUNDER): split, PIP sobre b-roll, cutaway a pantalla
  completa o **b-roll de fondo** (Gonza recortada sobre b-roll, «a veces, donde lo veas mejor»; SÓLO sobre a-roll
  fullframe) cuentan como b-roll. **Variar entre recursos** (cutaway · fondo · zoom), nunca siempre el mismo.
  Luces: NO en cada b-roll — en total **una cada 10-15 s** contando las de los cortes entre tomas; se suman en
  entradas de b-roll con `--cuts` (reemplaza la lista del timeline) en el `"fx"` de `_edicion.json`.
  Gate: `scripts/verificar/huecos_broll.py <edit>`; lo agregado se asienta en `edit/_broll_extra.json` (lo lee también
  `ugc_dinamico`). Lo que quede de talking-head lleva **zooms/unzooms secos a criterio, SÓLO sobre a-roll solo** (nunca en split, PIP,
  fondo ni cutaway: el script lo corta)
  (`scripts/componer/zoom_tramos.py`, reemplaza el punch-in manual). Texto: ~~a veces AMARILLO en la palabra clave
  de la base~~ — ⛔ **03-10 Leandro: «no les pongas amarillo. el estándar es sin el amarillo»**: blanco; el amarillo
  1 de cada 3 sólo con `"amarillo": true` en la pieza (lo entregado en R1/R2 queda como está).

### Arranque rotativo entre videos de una renovada (10-10) — era la línea 321

(PISADO 12-10/21-10 → JAMÁS se baja ni achica el a-roll) ~~DEROGADA (12-10/13-10; re-marcada 21-10 tras H36 ad1 «ERROR DE ENCUADRE, NO DEBE IR JAMÁS»): NUNCA se baja/achica el a-roll; el titular PISA EL PELO (SUBS-CARTELES-OVERLAYS 13-10)~~ TITULAR ARRIBA sin lugar sobre la cabeza (FOUNDER H21 ad2: pelo hasta y≈470, 76 px libres): NO se baja el titular al cuello ni se tapa el pelo — se BAJA/ACHICA el a-roll de Gonza mientras está el titular (≈3 s, entra y sale en minipausa o corte) para que el titular entre arriba sin tocar la cabeza; el hueco de arriba se rellena con el mismo cuadro desenfocado. (Leandro 10-10: «Bajar a Gonza») (Leandro 10-10: «(titular del doc arriba, Gonza a cuadro completo sin lugar arriba de la cabeza) → «Bajar a Gonza»»)

### Interactivos (cards, sticker, chat, íconos) — era la línea 426

(PISADO 24-10) (⛔ PISADA 24-10: Claude ya NO arma cards; si no hay real, el texto verbatim + el nombre van a Leandro → párrafo del 24-10 de esta sección) (19-10, Leandro: «la card hazla tu si no hay nada ya generado») CARD DE COMENTARIO: primero se busca una imagen REAL en `Downloads/comments/` que diga lo que el hook necesita; si NINGUNA encaja, la card la ARMA Claude (`card_comentario.py`, mismo look que las reales, texto corto en voz de seguidor) — ya no se le pide a Leandro que la genere. Pisa el «si falta, texto para que Leandro lo genere» del 13-10. Se anota en el informe qué card es armada. (Leandro 19-10: «la card hazla tu si no hay nada ya generado»)
