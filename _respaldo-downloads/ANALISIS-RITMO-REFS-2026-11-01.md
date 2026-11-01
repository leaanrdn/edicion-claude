# Ritmo de edición de las 23 referencias (v01-v23)

Fecha 01-11. Pedido de Leandro: copiar el RITMO (qué recursos, con qué frecuencia, en qué momento del guión). Es sólo ritmo; los análisis anteriores fueron de carteles y tipografía. **Nada de esto se aplicó ni se asentó: son propuestas.**

## Resumen (lo que más se repite)

1. **Algo nuevo en pantalla cada 1-2 s.** El intervalo mediano entre «golpes» (zoom, insert, texto, cambio de formato, sonido) es 1,3 s en los selfie, 1,6 s en plano medio y 1,1 s en split/PIP. 16 de 23 videos están en 2 s o menos.
2. **Casi nadie deja un hueco largo.** En 20 de 23 el tramo más largo sin nada es de 9 s o menos; en 15 es de 6,7 s o menos. Los 3 que se cuelgan de eso (v02, v06, v14) son los de menos recursos y los de más peso en la persona.
3. **El arranque es lo más denso.** Mediana de 3 golpes en los primeros 3 s y el primero cae en el cuadro 0 (22 de 23). El hook tiene unos 59 golpes por minuto contra 31 del desarrollo y 29 del cierre.
4. **Zoom de golpe (seco) en 21 de 23 videos, y casi siempre se queda.** 107 en total: 86 mantenidos, 10 efímeros (11 sin dato). Tamaño mediano ×1,09 (la mitad entre ×1,07 y ×1,17). Aparte, el zoom lento continuo está en 19 de 23.
5. **Los recursos salen en pareja o trío y casi no dejan respiro.** 188 combos (146 de 2 recursos, 37 de 3, 5 de 4). Los más comunes: corte + insert, insert + sonido, sonido + texto. Después del combo pasa 1,2 s hasta lo siguiente (después de un recurso solo, 1,1 s): no hay «recuperación» larga.
6. **Los cortes caen donde termina una oración (58 %)**, no en medio ni al empezar (7 %). Los textos eventuales caen en la palabra clave (63 % «en el medio»); los carteles, al empezar la oración (62 %).
7. **Dos escuelas de sonido.** 13 de 23 llevan música de fondo y casi no usan efectos (0-5 por minuto); los otros 10 (los de edición «pesada») no tienen música y llevan entre 10 y 58 efectos por minuto. Los cortes NO se clavan en el beat (mediana 20 %; sólo v08 llega a 64 %).

> Límites honestos. El sonido lo midió una máquina sobre la pista sin voz; **no se escuchó**. En los videos sin música puede haber algo de resto de voz contado como efecto, así que tomá los números de SFX como orden de magnitud. Los carteles/inserts salen de las tablas escritas el 23-10 y el 29-10, completadas con lo que midió la máquina. Los momentos del guión están clasificados a mano.

## Cómo se midió (1 párrafo)

v17-v23: se reusó la medición del 29-10. v01-v16: sus videos siguen en `Downloads/ASK CLAUDE/`, se volvieron a medir con la cadena local (cortes, zoom del fondo, habla, textos en pantalla; 41 min, 0 tokens de Claude) en `analisis/ritmo-refs-2026-11-01/`. El audio se separó en voz y resto (Mel-RoFormer) y del resto se sacó la música, los efectos y el compás. **Los 23 con medición completa.** Datos crudos: `ritmo.json`, `ritmo_agregado.json`, `stats.json`, `sonido.json`. Una tabla por video: `vNN-ritmo.md` (en la misma carpeta).

Vocabulario: **zoom de golpe = zoom seco** (salto de un cuadro a otro, sin movimiento). **Golpe** = estímulo que obliga a mirar (zoom de golpe, zoom rápido, insert que aparece, texto que aparece, transición, cambio de formato, sonido). Dos a menos de 0,12 s cuentan como uno.

Formatos: **selfie/talking cerrado** (v03, v06, v15, v16, v18, v19, v20, v22) · **plano medio con capas** (v01, v02, v04, v07, v08, v13, v17, v21) · **split / PIP / apilado** (v05, v09, v10, v11, v12, v14, v23). **No hay ninguna referencia faceless/VO pura**, así que para ese formato no hay datos.

## 1. Cuánto y con qué frecuencia

| recurso | cantidad | videos que lo usan (de 23) | por minuto (mediana, entre los que lo usan) | intervalo mediano entre dos iguales |
|---|---|---|---|---|
| corte duro | 152 | 19 | 9,6 | 2,0 s |
| corte suave / jump cut | 103 | 20 | 6,0 | 4,8 s |
| zoom de golpe (seco) | 111 | 21 | 3,7 | 2,6 s |
| zoom progresivo rápido (punch, ≥0,25/s) | 28 | 12 | 2,1 | 6,6 s |
| zoom progresivo medio | 188 | 19 | 10,7 | 1,7 s |
| zoom progresivo lento (deriva, ≤0,10/s) | 88 | 18 | 5,8 | 4,9 s |
| insert / placa / ventana / card | 201 | 20 | 11,1 | 3,0 s |
| texto eventual / título | 54 | 15 | 3,6 | 5,1 s |
| cartel (fijo) | 16 | 11 | 1,5 | 13 s |
| cambio de estilo del sub | 28 | 10 | 1,9 | 3,5 s |
| b-roll a pantalla completa | 12 | 5 | 2,2 | 8 s |
| transición (luz, whip, desenfoque) | 13 | 5 | 3,8 | 15 s |
| cambio de formato | 18 | 5 | 3,5 | 7 s |
| efecto de sonido (estimado) | 205 | 18 | 12,7 | 1,4 s |

Lectura fácil: el recurso que más hay es el **insert** (placas, ventanas, cards). El **b-roll full** casi no existe en estas referencias (5 de 23); son videos de educación/tutorial, no de producto. Los **carteles fijos** son raros y largos; los **textos eventuales** son más frecuentes y cortos.

Zoom progresivo «medio» (entre 0,10 y 0,25 de escala por segundo) es la zona ambigua de la skill /ritmo: no es ni deriva ni punch. Es el más común.

### Por formato (mediana entre videos)

| formato | golpes altos por min | intervalo mediano | hueco máximo |
|---|---|---|---|
| selfie / cerrado (8) | 36 | 1,3 s | 6,1 s |
| plano medio con capas (8) | 28 | 1,6 s | 7,4 s |
| split / PIP / apilado (7) | 28 | 1,1 s | 4,0 s |

Los más densos: v12 (87 por min), v13 (61), v23 (61), v18 (65), v20 (56), v10 (54), v15 (56). Los más ralos: v06 (7), v02 (10), v17 (10), v14 (15), v09 (17).

## 2. En qué momento del guión

Golpes altos por minuto, todos los videos juntos (segundos medidos entre paréntesis):

| momento | golpes/min | s medidos | selfie | plano medio | split/PIP |
|---|---|---|---|---|---|
| hook 0-3 s | **59** | 69 | 63 | 58 | 57 |
| gancho extendido (promesa, 3-8 s) | 51 | 36 | 82 | 37 | 45 |
| prueba (caso, demo, ejemplo, dato) | 42 | 154 | 41 | 34 | 64 |
| mecanismo / explicación / pasos | 31 | 519 | 25 | 29 | 39 |
| producto / solución / oferta | 25 | 121 | 32 | 16 | 26 |
| CTA / cierre | 29 | 136 | 30 | 29 | 27 |
| problema / dolor / intriga | 18 | 65 | 80* | 6* | 0* |

\* El «problema» tiene muy pocos segundos medidos (65 s en total) y varía mucho entre formatos; no saques conclusiones de la columna por formato. Lo que sí se ve: **donde hay dolor o intriga se baja la densidad** (se deja a la persona hablar), salvo en los selfie rápidos (v20).

Cómo se leen los momentos: el hook es lo más cargado; la **prueba** (mostrar el caso, la captura, la demo) se carga casi tanto como el hook; la explicación y el cierre se calman a la mitad.

**Qué recurso va en cada momento** (cuenta de eventos en las 23 piezas):
- Cortes duros: sobre todo en el desarrollo (79 de 152), pocos en el hook (6).
- Zoom de golpe: 40 en el desarrollo, 25 en la prueba, 16 en el CTA, 14 en el hook.
- El detalle de cada pieza (con la palabra exacta y la oración) está en `vNN-ritmo.md`.

## 3. Qué dispara cada recurso

| recurso | al final de una oración | al empezar una oración | en una palabra del medio | en un número |
|---|---|---|---|---|
| corte duro | **58 %** | 7 % | 30 % | 1 % |
| corte suave | 56 % | 5 % | 32 % | 3 % |
| zoom de golpe | 32 % | 9 % | **51 %** | 4 % |
| zoom progresivo rápido | 29 % | 4 % | 64 % | 0 % |
| insert | 32 % | 6 % | 53 % | 4 % |
| texto eventual | 24 % | 7 % | **63 %** | 4 % |
| cartel | 31 % | **62 %** | 6 % | 0 % |
| cambio de estilo del sub | 21 % | 25 % | 50 % | 4 % |
| transición | 54 % | 15 % | 31 % | 0 % |
| cambio de formato | **61 %** | 11 % | 28 % | 0 % |

Cómo leerlo: **los cambios grandes (corte, transición, cambio de formato) esperan a que termine la idea**; **los que subrayan (zoom de golpe, texto eventual, insert) caen sobre la palabra que importa**. Los números son poco disparadores (4 %): casi ninguna referencia hace una animación especial «porque se dijo un número». Un matiz: los insert de las tablas se anclan a la primera palabra de lo que ilustran, por lo que «palabra del medio» incluye «el objeto nombrado».

## 4. Combos y recuperación

Cuando dos o más recursos caen a menos de 0,35 s:

| combo | veces |
|---|---|
| corte + insert | 26 |
| insert + sonido | 25 |
| texto eventual + sonido | 11 |
| corte + sonido | 11 |
| insert + zoom de golpe | 8 |
| sonido + zoom de golpe | 8 |
| corte + insert + sonido | 8 |
| cambio de formato + corte | 8 |
| b-roll + corte | 7 |
| insert + sonido + zoom de golpe | 6 |
| texto eventual + zoom de golpe | 6 |
| zoom rápido + zoom de golpe | 4 |

Tiempo hasta el siguiente estímulo después de: un recurso solo, 1,06 s · un combo de 2, 1,18 s · de 3, 1,33 s · de 4, 1,47 s. **Entre más grande el combo, un poco más de respiro, pero siempre cerca de 1 s a 1,5 s.** (La skill /ritmo pide 1,5 s de calma después de una racha de 2 golpes altos.)

Sonido (estimado, ver límites): de 205 efectos, 130 no tienen un golpe visual detectado a menos de −0,15/+0,28 s, 59 tienen uno y 16 tienen dos o más. Los que sí acompañan: insert (34), corte (28), texto eventual (12), zoom de golpe (10). Tipos: impacto grave 67, golpe medio 56, click/pop 54, whoosh corto 27, riser largo 1. La diferencia mediana entre el sonido y su visual es 0 s.

## 5. Patrones: cuáles se repiten

**En 3 o más videos (n de 23):**

| patrón | n | videos |
|---|---|---|
| Arranque con 2 o más golpes en 0-3 s | 19 | todos menos v09, v10, v16, v17 |
| Primer estímulo en menos de 0,4 s | 22 | todos menos v17 (2,9 s) |
| Zoom de golpe | 21 | todos menos v09 y v15 |
| Zoom progresivo medio/lento continuo | 19 | v01, v02, v04, v05, v06, v08, v10-v14, v16-v23 |
| Insert / placa / ventana | 20 | todos menos v06, v16, v17 |
| Corte duro en final de oración | 19 | v01, v03, v05, v07-v14, v16-v23 |
| Sonido de efectos | 18 | menos v05, v06, v09, v16, v17 |
| Mediana del intervalo ≤ 2 s | 16 | v01-v04, v07, v08, v10, v12-v15, v18, v20-v23 |
| Texto eventual / título | 15 | v01, v06, v07, v08, v10, v11, v13, v15-v20, v22, v23 |
| Cartel fijo | 11 | v02, v05, v07-v10, v13-v15, v20, v23 |
| Sin música (puro efectos) | 10 | v01, v03, v04, v07, v10, v12, v13, v18, v20, v23 |
| Cambio de estilo del sub | 10 | v03, v04, v06, v08, v13, v15, v16, v18, v21, v22 |
| Zoom rápido (punch) | 12 | v04, v06, v10, v13, v14, v16, v18-v23 |
| Con transición (luz, whip, desenfoque) | 5 | v08, v13, v16, v19, v23 |
| Con cambio de formato en medio | 5 | v10, v11, v18, v21, v22 |
| Con b-roll a pantalla completa | 5 | v08, v10, v13, v17, v20 |

**De un solo video (o casi):**
- v12: 87 golpes por minuto, 25 cortes por minuto (catálogo de efectos; un efecto por palabra).
- v05: collages que cambian cada ≈2 s, 18 cortes duros en 40 s.
- v17: casi sin nada en el cierre (CTA con 0 golpes) y b-roll full cada 6-10 s.
- v08: una ráfaga de 8 cortes en 1,6 s (planos de 0,23 s).
- v06: puro jump cut con cambio de escala, sin otro recurso, cada ≈4,6 s.
- v14: un solo plano de 60 s sin cortes; sólo el sub lleva el ritmo.
- v02: dos huecos de 17 y 22 s con sólo la persona y el sub.

## 6. Qué copiar (recetas medibles para nuestros videos)

Cada receta lleva los videos que la respaldan. Son propuestas; ninguna está aplicada.

**A. FOUNDER a cámara — hook (0-6/10 s)**
1. **2 a 4 golpes en los primeros 3 s, el primero en el cuadro 0-0,4 s.** Respaldan: 19 de 23 (v01-v08, v11-v15, v18-v23). Mezclar tipos: texto o insert + zoom de golpe + sonido.
2. **Zoom de golpe MANTENIDO ×1,07-1,17 al empezar la idea o en la palabra que importa**, uno cada ≈2,5 s en el hook y el desarrollo; queda hasta el próximo salto. Respaldan: v03 (17 en 75 s), v08 (18), v18 (6 en 30 s), v20 (10), v22 (10).
3. **Entre el segundo 3 y el 8, mantener la carga** (51 golpes/min, apenas por debajo del hook): es la promesa. Respaldan: v18, v22, v23.
4. **El hook va con texto en pantalla en el cuadro 0** (título o frase, no hay que esperar a la voz). Respaldan: v01, v02, v05, v06, v07, v08, v10, v13-v15, v18-v21, v23.

**B. FOUNDER a cámara — cuerpo (~45 s)**
5. **Un golpe cada 1,5-2,5 s en promedio** (30 por minuto) y **ningún hueco de más de 6-7 s** (la regla propia es 3 s; ver choque 1). Respaldan: 15 de 23 con hueco ≤ 6,7 s.
6. **Los cortes y cambios de formato esperan a que termine la oración** (58-61 % de los casos). El texto eventual y el zoom de golpe caen EN la palabra clave. Respaldan: 19 de 23 (cortes), v10, v13, v18, v23 (eventual).
7. **Zoom progresivo lento de fondo (deriva ≤0,10/s) en los tramos de explicación** y un punch (≥0,25/s) como puntuación una vez cada ≈6 s en las ideas importantes. Respaldan: v04 (33 progresivos por min), v06, v16, v20, v22.
8. **Prueba = más carga que explicación**: cuando se muestra el caso, la cifra o la captura subir a ≈40 golpes por minuto, y en la explicación bajar a ≈25-30. Respaldan: v01, v07, v08, v12, v14, v15 y el promedio de las 23.
9. **Un cambio de formato (split, pip, full ↔ apilado) cada ≈12-20 s**, siempre al cerrar una oración. Respaldan: v10, v11, v18, v21, v22, v23.
10. **El dolor/problema, más tranquilo** (≈18 golpes/min): dejar hablar a la persona unos 5-8 s. Respaldan: v17, v21 (n bajo, poco confiable).

**C. Talking / UGC y selfie cerrado**
11. **Selfie cerrado: jump cut + cambio de escala en cada pausa** (cada 2-5 s) más sub como único recurso. Respaldan: v03, v06 (v06 sólo con eso); es el recurso más barato.
12. **Texto eventual denso (2-5 por minuto), muy denso (15-18) sólo en 1-2 videos por tanda.** Respaldan: v18 (18), v15 (15), v23 (12), v10 (9), v13 (9); el resto 1-4.

**D. CTA**
13. **CTA limpio con una sola cosa que se ve** (la card de comentario o la palabra clave) y densidad igual a la del desarrollo (≈29 golpes/min). Respaldan: v10, v12, v13, v15. Contra-ejemplo: v17 deja el CTA sin nada.

**E. Sonido**
14. **Dos modelos para elegir por video:** (a) música cama a ≈ −14 dB bajo la voz (mediana de las 13 que la llevan; rango −8 a −23) y 0-5 efectos por minuto, o (b) sin música y 15-30 efectos por minuto con impacto grave / pop / whoosh corto sobre insert, corte y texto. No mezclar los dos. Respaldan (a): v02, v05, v06, v08, v09, v11, v14-v17, v19, v21, v22. Respaldan (b): v01, v03, v04, v07, v10, v12, v13, v18, v20, v23.
15. **Clavar el efecto con el visual** (diferencia mediana 0 s; el sonido puede adelantarse hasta 0,15 s).
16. **Cortes sin atarlos al compás de la música**: sólo v08 (64 %) los alinea.

## 7. Choques contra lo vigente (sólo se proponen)

Fuentes: `reglas/TRANSICIONES-RITMO-SONIDO.md` (/ritmo, sonido, música), `reglas/FOUNDER-GRABACION-REAL.md` (cada 3 s, arranque), `reglas/BROLL.md`, `reglas/SUBS-CARTELES-OVERLAYS.md`, skill `/ritmo`.

1. **Densidad.** La referencia hace un golpe cada 1,1-1,6 s de mediana (combos con 1,2 s de recuperación). · La skill /ritmo pide máx. 2 altos en 0,5 s y 3 en 1 s, y 1,5 s de calma después de una racha de 2; el gate marcó 62 golpes en 74,6 s (1,2 s) del G6 como saturación. · **Recomiendo:** no cambiar el gate todavía; medir los 23 con `qa_ritmo.py` para ver si las referencias lo pasan. Si no pasan, el gate es más duro que lo que funciona.
2. **Hueco máximo.** Referencia: hueco mediano ≈6 s, 20 de 23 ≤9 s. · FOUNDER: «cada 3 s algo distinto» (rojo). · **Recomiendo:** mantener 3 s (es más exigente y es de Leandro); sólo considerar un tope de 4 s para el CUERPO, si Leandro lo pide.
3. **Zoom de golpe.** Referencia: 21 de 23, casi siempre mantenido, ×1,07-1,17. · Regla: «nuestro pipeline hoy no usa zoom seco» y Leandro 06-10 «cuando digo zoom es el progresivo»; el seco va sólo si lo nombra. · **Recomiendo:** sumar el zoom de golpe mantenido como una de las opciones de «lo que pasa cada 3 s» (ya está en la lista), probarlo en 1 pieza.
4. **Sonido solo.** Referencia (estimado): 130 de 205 efectos sin visual detectado. · Regla: el sonido nunca va solo. · **Recomiendo:** no cambiar; la medición de lo visual (subs, cortes suaves) no es completa, hace falta escuchar un par de casos.
5. **Música.** Referencia: 13 de 23 con música a ≈ −14 dB bajo la voz; 10 sin música. · Regla: voz −14 LUFS, música −32 LUFS (18 LU abajo); «sin tinnitus en REF». · **Recomiendo:** probar −14 a −15 dB en una pieza (4 dB más fuerte); las medidas no son comparables con LUFS exactas.
6. **Cortes al compás.** Referencia: mediana 20 % sobre beat. · Nuestro `cortes_al_compas.py` existe. · **Recomiendo:** no es prioridad; no hay evidencia de que mejore.
7. **Texto eventual.** Referencia: 15 de 23, mediana 3,6/min, 63 % en palabra clave. · 29-10: «receta densa» (1 cada 3 s) en 1-2 videos por tanda. · **Sin choque:** coincide. Hay que mantenerla en 1-2 videos por tanda.
8. **B-roll.** Referencia: 5 de 23 con b-roll full (12 en total); el recurso dominante es el insert. · Regla: b-roll promedio 1,9 s con tope 2,2 s, ≤3 seguidos. · **Sin choque medido** (no se midió la duración de los b-roll de las referencias); sólo avisa que, en el género tutorial, el insert pesa más que el b-roll.
9. **Transición de luz.** Referencia: 5 de 23 usan alguna (luz, whip, desenfoque), 13 en total. · Regla: nunca luz salvo 3 casos. · **Recomiendo:** mantener; el whip y el desenfoque entre formatos sí se pueden tomar de v13/v23.
10. **Hook.** Referencia: mediana 3 golpes en 0-3 s. · Regla: «algo distinto antes de 3 s» (mínimo 1). · **Recomiendo:** pedir 2 como mínimo en hooks nuevos (mezcla de texto + zoom/insert/sonido), siempre que Leandro lo apruebe.
11. **Problema más quieto.** Referencia (n bajo): el tramo de dolor tiene ≈18 golpes por minuto. · Regla: «cada 3 s» sin distinguir momento. · **Recomiendo:** no tocar; sólo dato para mirar cuando haya más videos.

## 8. Datos de cada video

Tabla maestra (por minuto salvo aclaración; «golpes altos» agrupa zoom de golpe, punch, b-roll, insert, texto eventual, cartel, transición, cambio de formato, cambio de estilo del sub y sonido):

| video | formato | seg | cortes (duros + suaves) | zoom golpe | zoom prog (punch+medio) | insert | texto+cartel | sonido (estimado) | golpes altos | intervalo mediano (s) | hueco máx (s) | golpes 0-3 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v01 | plano medio | 60 | 9,9 | 1,0 | 4,0 | 13,9 | 2,0 | 18,8 | 27,8 | 1,91 | 8,2 | 3 |
| v02 | plano medio | 73 | 5,7 | 0,8 | 4,1 | 7,4 | 0,8 | 2,5 | 9,8 | 1,71 | 24,1 | 3 |
| v03 | selfie | 76 | 4,8 | 13,5 | 0,0 | 14,3 | 0,0 | 15,1 | 38,9 | 0,98 | 6,7 | 4 |
| v04 | plano medio | 34 | 1,7 | 10,5 | 33,2 | 10,5 | 0,0 | 10,5 | 47,2 | 0,84 | 4,7 | 3 |
| v05 | split/PIP | 40 | 26,9 | 1,5 | 1,5 | 26,9 | 1,5 | 0,0 | 28,4 | 2,06 | 4,0 | 2 |
| v06 | selfie | 55 | 12,0 | 3,3 | 20,8 | 0,0 | 1,1 | 0,0 | 6,6 | 5,22 | 19,3 | 2 |
| v07 | plano medio | 40 | 11,9 | 1,5 | 0,0 | 7,4 | 3,0 | 14,8 | 23,7 | 1,51 | 8,6 | 4 |
| v08 | plano medio | 56 | 14,9 | 19,1 | 16,0 | 16,0 | 7,4 | 2,1 | 43,6 | 1,04 | 6,7 | 4 |
| v09 | split/PIP | 52 | 17,2 | 0,0 | 0,0 | 16,1 | 1,1 | 0,0 | 17,2 | 3,33 | 8,4 | 1 |
| v10 | split/PIP | 59 | 26,6 | 8,2 | 6,1 | 13,3 | 9,2 | 30,7 | 54,2 | 0,90 | 3,6 | 1 |
| v11 | split/PIP | 34 | 15,9 | 3,5 | 8,8 | 8,8 | 1,8 | 1,8 | 19,4 | 2,58 | 7,6 | 3 |
| v12 | split/PIP | 19 | 35,5 | 12,9 | 6,5 | 16,1 | 0,0 | 58,1 | 87,1 | 0,58 | 1,5 | 5 |
| v13 | plano medio | 34 | 19,6 | 3,6 | 12,5 | 10,7 | 8,9 | 30,3 | 60,5 | 0,54 | 3,1 | 2 |
| v14 | split/PIP | 83 | 5,1 | 1,5 | 15,3 | 8,7 | 0,7 | 4,4 | 15,3 | 1,12 | 35,3 | 3 |
| v15 | selfie | 12 | 15,1 | 0,0 | 0,0 | 40,3 | 15,1 | 5,0 | 55,5 | 0,98 | 2,1 | 4 |
| v16 | selfie | 25 | 9,6 | 2,4 | 50,4 | 0,0 | 9,6 | 0,0 | 19,2 | 3,16 | 6,3 | 1 |
| v17 | plano medio | 42 | 15,6 | 1,4 | 11,3 | 0,0 | 1,4 | 0,0 | 9,9 | 5,16 | 9,0 | 1 |
| v18 | selfie | 30 | 11,8 | 11,8 | 9,9 | 5,9 | 17,8 | 29,6 | 65,1 | 0,63 | 3,2 | 5 |
| v19 | selfie | 47 | 20,3 | 8,9 | 15,3 | 3,8 | 1,3 | 2,5 | 21,6 | 2,62 | 6,2 | 3 |
| v20 | selfie | 56 | 19,4 | 11,8 | 25,9 | 8,6 | 4,3 | 24,8 | 56,0 | 0,63 | 5,9 | 4 |
| v21 | plano medio | 47 | 20,3 | 6,3 | 10,1 | 8,9 | 0,0 | 3,8 | 27,8 | 1,60 | 5,8 | 3 |
| v22 | selfie | 62 | 9,7 | 9,7 | 24,2 | 11,6 | 3,9 | 1,9 | 33,8 | 1,55 | 4,4 | 2 |
| v23 | split/PIP | 64 | 15,9 | 3,7 | 8,4 | 18,7 | 12,1 | 26,2 | 60,7 | 0,83 | 3,3 | 5 |

Música (medida sobre el resto sin voz): con música v02, v05, v06, v08, v09, v11, v14, v15, v16, v17, v19, v21, v22. Sin música: v01, v03, v04, v07, v10, v12, v13, v18, v20, v23.

La línea de tiempo completa (cada recurso con tiempo, palabra, cómo cae y momento del guión) está en `analisis/ritmo-refs-2026-11-01/vNN-ritmo.md`.

## 9. Lo que NO está medido (para no creerlo de más)

- Los cortes suaves (jump cuts de poca diferencia) están contados como «cortes suaves»; en v02, v04, v06, v15 son los únicos cortes. El plano mediano real de esos videos es más corto de lo que dice la tabla de cortes duros.
- El zoom progresivo sale de un detector de escala que se confunde cuando la persona se mueve: puede sobrar algo (v04, v06, v14, v16).
- El b-roll y los inserts de las tablas no tienen duración sistemática; no se midió cuánto dura cada uno.
- Nada del sonido se escuchó (ver arriba).
- Gesto o prop a cámara: no estaba medido en las tablas; no se incluyó.
