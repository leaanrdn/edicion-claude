# Análisis de referencias DETERMINISTA — alcance (02-10, pendiente del OK de Leandro)

> Para arrancar en SESIÓN NUEVA sin releer la del 02-10. Origen: R68-ad1 salió con una edición distinta a `jj1`
> (`Downloads/R68/_HISTORIAL.md`, entradas 02-10) y la auditoría con Claude mostró qué herramienta falla en qué
> (`IMPREVISTOS.md` §1, fila «Las tres herramientas de planos…»).

> ⭐ **PLAN APROBADO por Leandro el 02-10: `C:/Users/user/.claude/plans/el-sistema-sin-claude-playful-treasure.md`** —
> manda sobre este archivo donde difieran (un comando `analizar_referencias.py`, ≤ 3 pasos de Claude y ≤ 1 M por
> renovada, Gemini estructurado + geometría + OCR, control R69). **Estado 02-10 02:45:** paso 0 (auditoría de control
> de las 6 de R69) y paso 1 (piloto Gemini estructurado sobre R68, `analisis/verdad-referencias/_piloto-gemini/`)
> EN CURSO. ✅ **02-10 03:10 — paso 0 HECHO:** las 6 de R69 auditadas a ciegas (`analisis/verdad-referencias/R69-f1..f6.json`
> + `.md`, videos en `referencias/verdad/`, y `Downloads/R69/_referencias/_auditoria/`). ⛔ Son el CONTROL: no se
> miran para ajustar el sistema. Traen lo que R68 casi no tenía: PIP durante toda la pieza (f3, f5, f6),
> disolvencias y desenfoques que el scene score no ve (f1, f3, f5, f6), barras de luz (f2), rótulos de edición
> (f2, f3), insert circular y splits verticales (f1), endcard que se arma sin cortes (f4). `y_centro` y cajas
> medidos A OJO (tolerancias del comparador).
> ✅ **02-10 03:40 — paso 1 (PILOTO) HECHO:** `scripts/comun/gemini.py` + `scripts/verificar/analizar_referencia.py`
> (1 llamada a Gemini por video, `response_schema` con enums aceptado, `gemini-3.8-flash`, sin errores de cuota).
> Puntaje sobre R68 (`_piloto-gemini/_puntaje.json`; v0 en `_piloto-gemini/v0/`), base entre paréntesis: cortes R
> 98 % (92) · composición 99 % (87) · quien 100 % · costura 100 % · caja 90 % · medio 94 % · bn 100 % · sub estilo
> 7/7 · estructura 7/7 · **transiciones R 43 % (14)** · **overlays 50 %** · **sub `y_centro` 50 %** (error medio
> 0,04) · sub fija 6/7. Reloj: 205 s las 7 con 3 en paralelo. ⚠ El prompt v1 se ajustó mirando R68: ese puntaje es
> del conjunto de AJUSTE. ⚠ Criterio del plan «transiciones < 50 % → parar y replantear»: quedó en 43 % → decide
> Leandro. Lo que falta es justo lo que el plan mide SIN modelo (paso 3): detector de cambio gradual para
> transiciones, OCR para `y_centro` y texto de overlays, `caja_sobre_aroll` para cajas; y decidir la convención
> overlay vs. subtítulo (jj7). Agente: 1,8 M+ reales (medir al cerrar). Por qué gasta tokens la etapa hoy: 98,5-99 % es caché leída, 256-340 k por paso → costo = pasos × contexto.

> ✅ **02-10 20:07 — `--sin-gemini` INTEGRADO** (`analizar_referencias.py --sin-gemini`, `scripts/analisis/sin_gemini.py`; TOOLING.md): 0 llamadas a Gemini (probado en el log y en `_corrida.json`). Corrida en frío sobre R68: 6 de 7 referencias completas (jj2-jj7; **jj1 pendiente**: cayó en la etapa A por memoria, Q y cortes en caché, retomar SIN `--rehacer`). Salidas y puntaje PROVISORIO («verdad v1») en `analisis/verdad-referencias/_sin-gemini/` (`_corrida_neta.json` = reloj neto sin esperas de candado ≈ 45 min para las 6; GPU ≈ 37 min). Resultado provisorio: quien 107/107 · composición 104/107 · medio 97/98 · bn 107/107 · tipo 92/107 (Gemini 110/128 en su conjunto) · sub_y 5/5 · sub_fija 6/6 · sub_estilo 5/6 · trans 4/5 · overlays R 2/3 pero P 2/18 · aperturas/salidas P 1/17. El puntaje final lo hace el agente que migra la verdad (puntúa `_sin-gemini/` y `_paso-ABC2/` juntos). Sin ganador local todavía: overlays de edición, flechas y círculos (salen DUDOSO). Cuello de botella real: el candado de GPU (otros agentes) y la RAM libre (~0,3 GB).

## Objetivo (Leandro 02-10, textual)
«crear un sistema completo de análisis de videos que sea lo más independiente posible de TOKENS y a la mayor
velocidad posible. SIEMPRE CON PRECISIÓN Y CALIDAD PRECISA». Y para qué sirve el análisis: **REPLICAR los clips y
la EDICIÓN** de la referencia — carteles, inserts, b-rolls, pantallas divididas, subtítulos, transiciones, etc.;
donde el guión de Mentra difiere de la referencia en algún clip, **se adapta**.
Orden de prioridad: PRECISIÓN > independencia de tokens > velocidad. Una medición determinista que no es precisa
no cuenta como sistema: por eso la verdad de prueba son las 7 referencias de R68 auditadas con Claude el 02-10
(`Downloads/R68/_referencias/_AUDITORIA-02-10.md`), no sólo `jj1`.

⛔ **Rol de Claude (Leandro 02-10, textual):** «usas claude únicamente para ver la diferencia de analizar/replicar
entre claude (tokens) y el sistema (sin tokens), con el fin de mejorar la calidad y precisión al máximo del sistema».
Y precisó: «no siempre, sólo en esta sesión. Es como una auditoría comparatoria, donde tienes el único permiso de
usar CLAUDE para análisis de videos. El punto de esta auditoría es la mejora del sistema (NO CLAUDE) e
independencia de Claude».
→ ⛔ **El permiso de mirar cuadros con Claude fue SÓLO de la sesión del 02-10.** Fuera de esa sesión, Claude NO
analiza videos: ni como paso del flujo ni para una auditoría nueva — salvo que Leandro la vuelva a pedir. El
sistema tiene que resolver TODO solo.
→ ⛔⛔ **Cambio 03-10 (Leandro): «UNICAMENTE en los planos dudosos puedes verificar con Gemini, si no hay ninguna api
disponible hazlo recien ahí con Claude».** Los planos de la lista «DUDOSOS» del análisis se verifican aparte con
Gemini (`leer_frames.py <cuadro> --pregunta "…"`: un cuadro por plano, sólo la pregunta en duda, todas las claves,
respaldo Gemma; respuesta anotada en texto). Claude mira ese cuadro SÓLO si no hay ninguna API disponible, y se
dice. Cada dudoso sigue siendo un defecto del sistema a mejorar contra la verdad de prueba.
→ ⛔ **«SIN TOKENS» = SIN TOKENS DE CLAUDE** (Leandro 02-10: «me confundía con "SIN TOKENS", ya que puedes utilizar
otros modelos (gemini, gemma, no sé). Lo que no puedes es usar CLAUDE»). El sistema SÍ puede usar modelos de visión
que no sean Claude (Gemini con las claves de `~/.gemini_keys`, modelos locales tipo Gemma) además de
ffmpeg/geometría. Consecuencia de diseño: el MÉTODO que le dio precisión a la auditoría (tiras con el tiempo
quemado + un cuadro por plano + lectura a ciegas + preguntas cerradas por plano: formato, caja, foto/video,
subtítulo, overlays, transiciones) se le puede dar a Gemini; lo que hoy fallaba era CÓMO se le preguntaba
(video entero, una llamada, respuesta libre). Un plano DUDOSO se resuelve con una segunda pregunta cerrada a
Gemini sobre sus cuadros, no con Claude.
→ Lo que queda de esa sesión es la VERDAD DE PRUEBA en TEXTO (`analisis/verdad-referencias/`): el sistema se mejora
comparando su salida contra esas tablas con `scripts/verificar/sistema_vs_auditoria.py` — una comparación de
texto, sin modelo. Ciclo: correr el sistema → puntaje contra la verdad → cada diferencia es un arreglo → repetir.

## Condiciones de Leandro (02-10)
- El análisis de TODAS las referencias de una renovada tarda **≤ 20 min**. ⛔ **Relajado 02-10 ~13:00 (Leandro): «no importa si se hace en 30-40 min pero con menos tokens igual. pero la idea es lo menor posible»** → 30-40 min aceptable; precisión > tokens de Claude > reloj; no se baja precisión para ganar minutos.
- Un sistema **no gasta tokens y es fiable**: el análisis es UN comando, sin Claude adentro.
- ⛔ **Leandro NO mira nada** («yo no quiero mirar ninguna hoja ni nada», 02-10): ninguna hoja de cuadros, ninguna
  verificación manual. ⛔ **Y Claude tampoco mira cuadros** (ver «Rol de Claude» arriba): un plano que el sistema
  no resuelve sale marcado `DUDOSO`, se re-pregunta a un modelo que NO sea Claude (Gemini u otro) con preguntas
  cerradas sobre sus cuadros, y si sigue sin cerrar queda anotado como falla del sistema a arreglar.

## Diseño por EVENTOS (Leandro 02-10 tarde, textual en lo esencial)
«la idea es leer de manera barata sin perder nada»: (1) pasada barata que encuentra los cambios de PLANO (a-roll→b-roll,
b-roll→b-roll) y la ENTRADA/SALIDA de cartel de texto, insert-imagen o insert-video («insert = no ocupa todo el
encuadre»), con su principio y fin; (2) sólo ahí se va minucioso: apertura/salida del insert/cartel (¿se anima?) y
si el insert se mueve (video o foto). En cada PLANO se compara el principio con el fin (sin contar apertura/salida):
si no coinciden hubo movimiento → video (o foto con zoom/paneo), no imagen fija. Si es video, se dice QUÉ actividad
sucede: «por clip suele suceder una única cosa… como mucho 2 cosas distintas en el mismo clip/plano».
Del subtítulo no se lee el texto (lo da Whisper): sólo estilo, altura y si se mueve.
⛔⛔ **«Es muy importante que se detecte CADA plano» (Leandro 02-10 noche):** la métrica nº 1 del sistema es el RECALL de
límites de plano = 100 % (un plano perdido = un clip que no se genera ni se edita). Hoy R68: 118/121 con Gemini,
119/121 con cortes detectados; graduales 5/7. Se mide aparte y antes que todo lo demás (`limites_plano.py`).
⛔⛔⛔ **Leandro 03-10, textual: «por lo menos todo lo que es PLANOS y TEXTOS EN PANTALLA/CARTELES son ABSOLUTAMENTE
fundamentales».** Son las dos métricas que deciden si el sistema sirve: recall 100 % de límites de plano y recall 100 % de
textos en pantalla (carteles), con su texto literal, tiempo de entrada/salida, posición y estilo. Ningún recorte de
tiempo ni de modelo las toca; cualquier cambio que baje una de las dos se revierte sin discutir.
⛔⛔ **Voz/transcripción de las referencias = LA MISMA que al editar** (Leandro 03-10: «para la etapa de la voz/
transcripción debés usar lo mismo que usás para la transcripción al editar»): la etapa T de `analizar_referencias.py`
llama a la función de `transcribir.py` (Whisper `medium` + guarda de cola por VAD), no a una copia; con la voz AISLADA
antes (`scripts/audio/aislar_voz.py`, el mismo motor Mel-RoFormer de edición; las referencias traen música) y los
mismos refinamientos de edición donde apliquen (ataque por la señal, MFA para afinar tiempos de palabra). Una mejora
en la transcripción de edición llega sola al análisis.
⛔⛔ **Verificación final sobre las CUATRO tandas (Leandro 03-10: «para que los sistemas estén bien, debe haber
verificación de R68, R69, R70, R71»):** el sistema se da por bueno sólo con la corrida completa `--sin-gemini --rehacer`
puntuada contra la verdad de las 4 (R68 ajuste · R69, R70, R71 control; 25 videos), tabla por tanda, planos y carteles
primero. R69 deja de ser reserva. Lo que falle en un control se arregla con regla general y se vuelve a medir en las 4.
⛔⛔ **«Los carteles SON FUNDAMENTALES» (Leandro 02-10 noche):** mismo rango que los planos → métrica nº 2 = RECALL de
carteles de TEXTO = 100 % (un cartel perdido = un texto que no se replica). Los falsos se bajan CLASIFICANDO mejor (¿es
de edición o parte de la imagen/insert/endcard/subtítulo?), NUNCA subiendo umbrales que hagan perder carteles reales.
Ningún recorte de tiempo toca la detección de carteles de texto. Hoy R68 sin Gemini: recall 2/3 (uno perdido) → a arreglar.
⛔⛔ **«Persona y estilo de imagen también. Es fundamental» (Leandro 02-10 noche):** `tipo_imagen`/`desc` (estilo) y la
PERSONA (mirada, orientación, postura, sexo, ánimo, tono) son FUNDAMENTALES = van al prompt de cada clip. Ningún recorte
de tiempo los toca; se mejoran (tipo hoy 92/107 = 86 % sin Gemini → meta ≥ Gemini) y lo que no tiene verdad (ánimo,
tono) se MIDE contra la auditoría de R70, que sí lo anota.
⛔⛔ **Búsqueda de flechas y círculos QUITADA** (Leandro 02-10 noche: «quitá la búsqueda de flechas y círculos»): apagada por
default en `analizar_referencias.py --sin-gemini` (`--con-formas` la prende). Medido en R70: Gemma 63 min para 133 s de video.
⛔ **Flechas y círculos de edición «no son tan necesarios»** (Leandro 02-10 noche): sólo los MÁS OBVIOS, con umbral alto.
Motivo medido: la búsqueda de formas con Gemma local a 1 cuadro/s era la etapa más lenta (jj3 586 s) y la que más
carteles falsos metía (overlays P 2/18 en R68 sin Gemini).
⛔ «Barata» = en TIEMPO (Leandro 02-10): con herramientas locales los tokens (de Gemini o Claude) no son el problema;
lo que se ahorra con la pasada por eventos es RELOJ, sin perder precisión.

## Base medida (hoy)
- Etapa REFERENCIAS (`costo_renovacion.py --plan`, mediana n=6): hilo 10,8 M · 21 min · 32 pasos + agentes 6,4 M · 16 min.
- Auditoría completa a ciegas de `jj1` (21 planos): 133 k tokens · 12,6 min (Sonnet). ≈ 6,4 k por plano.

## Qué se construye
1. **Un comando** (extiende `scripts/verificar/preflight_referencias.py`) que escribe `_referencias/_ESTRUCTURA.md`,
   una hoja CORTA por tanda. Por referencia: cortes y transiciones (scene score; + fin de insert, que no es corte) ·
   formato de cada plano A-ROLL/SPLIT/INSERT/FULL con costura o caja (geometría contra el cuadro limpio del a-roll;
   la caja del insert medida ya asentada; split sobre 3D oscuro) · altura y estilo del subtítulo por plano ·
   resumen de ESTRUCTURA (en qué tramos hay b-roll y en cuáles la persona sola, largo de cada b-roll) · música sí/no ·
   contenido y HABLA/VO (Gemini, 1 llamada por video; ya NO se usa para formato ni tiempos).
2. **DUDOSO:** plano donde dos señales no coinciden → marcado en la hoja con las dos lecturas y la que se tomó.
   Sin Claude y sin Leandro: es un defecto del sistema que se arregla contra la verdad de prueba.
3. **Prueba fija:** la tabla auditada de `jj1` (21 planos) = verdad; el comando la tiene que reproducir. Cada
   referencia que Leandro corrija se suma.
4. **Gate de edición** `scripts/verificar/edicion_vs_referencia.py` (ffmpeg, sin modelo): entregable contra la hoja —
   cantidad de transiciones, largo y ubicación de los b-rolls, formato del primer plano, subtítulo que salta.
   Diferencia no declarada = rojo. Dentro de `editar.py --solo cierre`.
5. **`ficha_pieza.py`** copia la ESTRUCTURA de la referencia a la ficha del agente.
6. Réplica con planos de la referencia sin material → el entregable sale `-PROVISORIO` y no va a `FINAL CLAUDE/`.

## Lo que la auditoría de las 7 referencias agregó al alcance (02-10)
Las 8 clases de error están en `Downloads/R68/_referencias/_AUDITORIA-02-10.md`. El comando tiene que cubrir, además
de lo de arriba: composiciones que NO son «franja de abajo» (split vertical, insert superior animado, PIP recortado
sobre imagen, dos b-rolls apilados) · transiciones que el scene score no ve (disolvencia, barra de luz) y ráfagas
falsas en clips animados · cambios SIN corte (overlay dibujado, cartel o sello que entra, fin de un insert) ·
subtítulo: estilo, karaoke sí/no, altura por plano, y distinguirlo de un cartel/rótulo · endcard: duración, orden
vertical de sus bloques, botón, animación · foto vs video. La «ficha visual» por subagente se ELIMINA del flujo
(describió otro video en jj7). Costo de la verdad de prueba: 9,2 M tokens reales · 2,0 M eq en agentes
(`costo_edicion.py --tarea ANALISIS`; los «851 k» que devuelve el arnés son otra unidad y NO se comparan con los
millones de `costo_renovacion.py`).

## Aceptación (medir sobre R68, 7 videos)
- Reloj total del comando ≤ 20 min (lo primero: medir cuánto tardan HOY geometría, Gemini y música en los 7).
- `jj1`: 21/21 planos con formato correcto, insert 4,0-5,4 s con caja x 16-84 %, y 51-82 % (±3 puntos).
- Tokens de Claude de la etapa ≤ 2 M (derivado: 3-5 pasos de hilo × ~0,34 M por paso medido + auditoría ≤ 0,1 M).

## Fuera de alcance
- Cómo se COMPRIME una referencia más larga que nuestro guión: es criterio; la hoja lo hace visible antes de producir.
- Auditoría completa a ciegas con Claude: sólo cuando algo no cierra, a pedido.
