# Limpieza de info cruzada sobre GENERACIÓN DE CLIPS (Claude in Chrome + COLA FLOW) — 29-11, para sesión nueva

Pedido de Leandro (29-11 ~01:45): «revisa que no haya información cruzada sobre GENERACIÓN DE CLIPS que haga fricción
o cause problemas · quiero que lo mismo aplique para COLA FLOW · esto y lo anterior que aplique para Cola Flow».
VIGENTE (manda): `scripts/flow/FLOW-RAPIDO.md` §1 y §5 + `reglas/BLOQUES-Y-GENERACION.md` § Ritmo de Flow por minuto (29-11).
Todo lo de abajo vale IGUAL para Cola Flow (config `ritmo_minuto` ya en 4/3/8, v0.7.2.43) y para `flow_rapido`.

## A · Viejo que CHOCA con lo vigente → marcar PISADO / corregir (sin preguntar: lo nuevo pisa)
1. **Bajada 1080p** (vigente: 720p «Tamaño original», 26-11; nunca 4K sigue):
   - `reglas/BLOQUES-Y-GENERACION.md:239` título «22-11: Bajada de Flow = 1080p SIEMPRE» y `:243` (la parte 1080p).
   - `.claude/hooks/reglas_recientes.md:104` y `:123`.
   - `scripts/flow/FICHA-COLA-FLOW.md:25` `resolucion: 1080p`.
   - `scripts/flow/PROCEDIMIENTO-FLOW-CHROME.md:216-231` (§4 entera: 1080p + clic por coordenadas en el editor).
   - `scripts/flow/FLOW-MAPA.md:153-168` = registro de la UI (dejar, agregar «bajada vigente: 720p»).
   - memoria `flow-sin-conexion-automatica.md` renglón «Ritmo/Bajada = 1080p».
2. **«actividad inusual» = FRENO** (vigente 28-11: en una tarjeta = reintentar y seguir; freno sólo desafío/captcha/costo≠0):
   - `PROCEDIMIENTO-FLOW-CHROME.md:21` y `:94` · `BRIEF-FLOW-COMUN.md:67` · `FLOW-MAPA.md:137,272` · `reglas_recientes.md:15,40`
   - `_SIGUIENTE-SESION-COLA-FLOW.md:258` · memoria `flow-sin-conexion-automatica.md` «Frenos: 1.er actividad inusual → freno»
   - Instrucciones del MCP cola-flow (las que ve Claude al arrancar: «al 1.er actividad inusual se frena»): buscar en
     `scripts/flow/mcp/server.mjs` el texto de `instructions` y alinearlo (el agente ya corrigió las descripciones 106-113).
3. **Tanda 3 / «≤3 videos y ≤4 imágenes a la vez»** (vigente: 4 videos DISTINTOS por minuto + 3 imágenes, tope 8):
   - `CLAUDE.md:47` («≤3 videos y ≤4 imágenes a la vez») → el índice debe decir lo vigente (asentar con `"indice": true`).
   - `reglas/BLOQUES-Y-GENERACION.md:273` («TANDAS DE 3 PROMPTS») y `:277` («≤3 prompts de VIDEO y ≤4 de IMAGEN»).
   - memoria `flow-generar-mientras-baja-siempre.md` y `flow-sin-conexion-automatica.md` («≤3/≤4»); MEMORY.md línea de Flow VIGENTE.
4. **b-roll 8 s / ×3** (vigente: 4 s · Lite LP · ×1): `PROCEDIMIENTO-FLOW-CHROME.md:27` («8 s») · `FLOW-MAPA.md:262` («4 s ×3»).
5. **«Lo usa el agente Sonnet que maneja Flow»** `PROCEDIMIENTO-FLOW-CHROME.md:10` (hoy genera el coordinador; un solo generador por proyecto).
6. **Pizarra faceless = Omni 10 s ×1 «excepción FIJA»** `BLOQUES-Y-GENERACION.md:190` vs 24-11/25-11 «Veo Lite para TODO, pizarra incluida;
   ningún script fija Omni por formato» (`:277,:279`) → marcar :190 PISADO.
7. `reglas_recientes.md:40` «COLA FLOW NUNCA» (levantado 12-11) → marcar.

## B · CHOQUES que decide Leandro (preguntados 29-11 ~01:50; anotar la respuesta acá)
1. ¿Quién genera el A-ROLL? memoria `a-roll-lo-genera-leandro.md` (25-11, H80: «el A-ROLL LO GENERO YO») vs 28-11 ARA/MAYLEN
   («generalas tu. doy el OK», «NON-STOP») y CLAUDE.md «Claude GENERA». Recomendación: Claude genera todo salvo que Leandro diga
   «el a-roll lo hago yo» para ese proyecto.
2. ¿Copias del A-ROLL ×1 o ×2? 10-11 «a-roll ×2 · b-roll ×1» (PROCEDIMIENTO:27,146 · BRIEF-FLOW-COMUN:61,77 · BRIEF-TANDA-PLANTILLA:29 ·
   FICHA-COLA-FLOW:28 · reglas_recientes:40) vs 26-11 «LOS PROMPTS LOS GENERAS x1, NO x2» (VIDAL). Recomendación: ×1 todo
   (más rápido; si sale mal se regenera).
3. ¿Modelo de IMAGEN estándar? «Nano Banana 2.1 ×2» (PROCEDIMIENTO:30,119 · BRIEF-FLOW-COMUN:77 · extension-v2/README:67) vs
   `flow_rapido.js` default «Nano Banana Pro» (MAYLEN 28-11) y tanda de imagen = 3 por minuto. Recomendación: Nano Banana Pro
   (mejor referencias, 0 créditos), ×1 por prompt (las 3 distintas de la tanda hacen de candidatas) — o ×2 si quiere elegir.

### RESPUESTAS de Leandro (29-11 ~01:55) — aplicar
1. «hay decisiones u órdenes que debes entender si son para siempre o son momentáneas; ¿qué crees tú?» → criterio de Claude:
   el «el A-ROLL LO GENERO YO» del 25-11 (H80, Omni que cobraba) fue MOMENTÁNEO. ESTÁNDAR: Claude genera todo (a-roll y b-roll);
   Leandro genera sólo cuando lo dice para ese proyecto. Reescribir `a-roll-lo-genera-leandro.md` como momentánea + regla general:
   «una orden atada a un proyecto/momento (este video, esta vez, H80) = momentánea; sólo «siempre/estándar/de ahora en adelante» = regla».
2. Copias: «con OMNI o otro que cueste créditos importa x1 o x2: el x2 cobra el doble; con OMNI x1 casi no falla. Con Lite x2, pero
   ESTÁNDAR ×3» → modelo que cobra = ×1 · Veo 3.1 Lite LP (0 créditos) = ×3 estándar (×2 aceptable). ⚠ Esto PISA el «b-roll ×1»
   que se escribió hoy en FLOW-RAPIDO §5 y en la regla «estándares» (y el 26-11 «x1, no x2» de VIDAL = momentáneo). Confirmar con
   Leandro en UNA línea si el ×3 de Lite vale también para b-roll (lectura de Claude: sí, todo Lite).
   Ojo ritmo: tanda de 4 prompts ×3 = 12 videos generándose por minuto → medir si Flow lo aguanta antes de fijarlo en la cola.
3. Imagen: variable, ESTÁNDAR = **Nano Banana 2.1, «medium»** (ver en Flow qué es «medium»: calidad/resolución del menú) → cambiar
   default de `flow_rapido.js` (hoy Nano Banana Pro) y de Cola Flow (selectores, las dos copias).

### RESPUESTAS 2 de Leandro (29-11 ~02:00) — MANDAN sobre las de arriba
- Dos vías distintas para generar: «Claude in Chrome» (flow_rapido) y «Cola Flow». Claude genera TODO de entrada; si Leandro ve que
  agiliza, PROPONE «yo hago el a-roll y vos seguís con los b-rolls/el resto» (momentáneo, por proyecto).
- **b-roll ×2** (Lite LP). Modelo que cobra (Omni…) = ×1. (Pisa el «b-roll ×1» y el «Lite ×3» de arriba para b-roll.)
- ⛔ **Hasta que no termina de BAJARSE la tanda, NO se lanza la siguiente** (pisa el «tope 2 tandas superpuestas / 8 en vuelo» y el
  «la tanda N+1 sale mientras baja la N»): en `flow_rapido.js` (`puedeEnviar`: no sale si hay ítems de la tanda anterior sin bajar)
  y en Cola Flow (`CF.ritmoMinuto`: tanda nueva sólo con la anterior bajada); tests + FLOW-RAPIDO §1/§5 + regla.
- Nano Banana 2.1 medium = ESTÁNDAR (cambia si Leandro lo dice).

## C · Cómo aplicarlo (sesión nueva, Opus medium, sin agentes salvo que sea código)
- Reglas: UN `asentar_regla.py` con `"pisa": [...]` de los fragmentos EXACTOS de A (reglas/*.md) + `"indice": true` para CLAUDE.md:47.
- Docs de Flow (PROCEDIMIENTO, BRIEF-*, FICHA, FLOW-MAPA, README, _SIGUIENTE-SESION-COLA-FLOW): Edit puntual o nota ⛔ arriba que remita a FLOW-RAPIDO.
- reglas_recientes.md y memoria: Edit (agregar «(PISADO 29-11 → FLOW-RAPIDO)»), MEMORY.md una línea.
- Código Cola Flow: defaults de copias/modelo de imagen según B2/B3 en las DOS copias de `selectores.json` + `cola.py`/`unir_colas.py`
  si fijan ×2; tests `scripts/verificar/test_*flow*.py`; subir versión 0.7.2.44 y `puente_flow.py recargar` (si traba por dudosos: IMPREVISTOS 29-11).
- Al final: `python -I -X utf8 scripts/verificar/consistencia_reglas.py` y un grep de «1080p|actividad inusual.*fren|≤ ?3 videos|×2» sin «PISADO».
- Pendientes chicos: `test_cola_desde_doc.py` espera b-roll 8 s (actualizar a 4 s) · `flow_rapido.py mover` que siga 15 s tras el último y aparte copias idénticas (IMPREVISTOS 29-11) · `flow_rapido` acepta sólo Lite (falta Omni para rehechos).
