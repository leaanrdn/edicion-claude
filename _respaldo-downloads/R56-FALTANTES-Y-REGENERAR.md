# MENTRA — R56 · FALTANTES Y REGENERAR

Cuenta de clips recibidos vs bloques del doc (`gemini-code-1788833330011.md`).
El **número** es la posición del bloque DENTRO de su pieza. Cada bloque va listo para pegar en el generador.
Al llegar cada clip, se mete en su pieza y se re-renderiza SOLO esa (no hay que rehacer las demás).

---

## RESUMEN

| Pieza | Avatar | Estado | Bloques a generar / regenerar |
|---|---|---|---|
| **D1** | MALE 58 | entregada corta | **falta 6** (tapar) |
| **D2** | FEMALE 50 | ⛔ EN PAUSA | **falta 1 (HOOK)** |
| **D3** | FEMALE 40 (dualcast) | entregada corta | **falta 10** · **regenerar 1 (HOOK: saca "tinnitus")** |
| **D4** | FEMALE 50 | ⛔ EN PAUSA | **falta 1 (HOOK)** + **6** (tapar) |
| **D5** | MALE 42 | entregada corta | **falta 4** (cortisol/nervio) |
| **D6** | MALE 38 | ✅ completa | — |
| **D7** | FEMALE 55 | entregada corta | **falta 10** (primer frasco) + **11** (al tercero) |
| **N1** | FEMALE 52 | entregada corta | **falta 8** (vitaminas/vía) + **9** (siete activos) |
| **N2** | MALE 60 | entregada corta | **falta 8** (vitaminas/vía) |
| **N3** | FEMALE 40 (dualcast) | ✅ completa | — |
| **N4** | FEMALE 45 | entregada corta | **falta 5** (cortisol/nervio) + **6** (tapar) |
| **N5** | MALE 42 | entregada corta | **falta 9** (primer frasco) |
| **N6** | FEMALE 40 | ✅ completa | — |
| **N7** | MALE 58 | entregada corta | **falta 9** (siete activos) |

**Total a generar: 15 bloques nuevos + 1 a regenerar (D3 hook).** Completas: D6, N3, N6. D2 y D4 no se pueden entregar hasta que llegue su hook.

> Verificado por AUDIO: las 14 se transcribieron con Whisper `medium` y cada faltante se confirmó mapeando el diálogo transcripto contra los bloques 1‑a‑1 (cada clip a un solo bloque). El mejor score que cualquier clip alcanza para un bloque faltante es 0,30–0,44 (ninguno lo dice).

---

# REGENERAR

## D3 · Bloque 1 (HOOK) — el clip actual dice "Es tinnitus", hay que sacarlo
El clip generado agregó "Es tinnitus" (prohibido). Ya dice "en el oído", eso queda. Regenerar con:

`[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: hombre argentino de 55 años(no-lipsync) DICE: "Me levanto con un pitido en el oído todos los días y no sé qué hacer." mujer argentina de 40 años(perfect lipsync): "Te entiendo, es agotador. Pero eso se puede reducir, y con Mentra ya lo están logrando. Mirá. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 NO-TALKING.`

---

# FALTANTES — TANDA DÍA

## D2 · Bloque 1 (HOOK) — FALTA
`[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Soy fonoaudióloga: si te despertás cada mañana con un pitido en el oído, tené en cuenta que no es la edad ni mala suerte. Corte. Tiene una causa concreta."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## D1 · Bloque 6 — FALTA
`[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y lo único que te ofrecen es que te acostumbres y uses sonidos tranquilos de fondo. Tapar no toca ninguna de las tres. Eso no te soluciona nada. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## D3 · Bloque 10 — FALTA (dualcast)
`[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: hombre argentino de 55 años(no-lipsync) DICE: "¿Y la gente lo nota?" mujer argentina de 40 años(perfect lipsync): "Al tercer mes te preguntan qué hiciste distinto y qué te cambió tanto. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 NO-TALKING.`

## D4 · Bloque 1 (HOOK) — FALTA
`[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "El pitido en el oído a la mañana me tenía bastante cansada, arrancaba el día de muy mal humor y sin energía. Corte. Estaba harta."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## D4 · Bloque 6 — FALTA
`[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Y lo único que te ofrecen es que te acostumbres y uses sonidos tranquilos de fondo. Tapar no toca ninguna de las tres. Eso no te soluciona nada. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## D5 · Bloque 4 — FALTA
`[UGC, MALE, 42, ARGENTINIAN.] Audioline: "La segunda es el cortisol: cuando el estrés queda crónico, amplifica esa señal. Y la tercera es el nervio, que con los años la manda peor. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo.`

## D7 · Bloque 10 — FALTA
`[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Con el primer frasco, el pitido empieza a pasar a segundo plano. Al segundo mes, hay ratos enteros del día en que te olvidás de que estaba ahí. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## D7 · Bloque 11 — FALTA
`[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Y al tercero, casi sin que te des cuenta, la gente que tenés cerca te empieza a preguntar qué hiciste distinto, qué es lo que te cambió tanto. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

# FALTANTES — TANDA NOCHE

## N1 · Bloque 8 — FALTA
`[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Y para la tercera, dos vitaminas que cuidan el nervio. Y hay una forma de que las cuatro lleguen enteras: abajo de la lengua, directo a la sangre. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## N1 · Bloque 9 — FALTA
`[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Son siete activos en un solo gotero, uno para cada causa y tres que las acompañan. Cada uno con su función, ninguno de más. Se llaman Mentra. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## N2 · Bloque 8 — FALTA
`[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Y para la tercera, dos vitaminas que cuidan el nervio. Y hay una forma de que las cuatro lleguen enteras: abajo de la lengua, directo a la sangre. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## N4 · Bloque 5 — FALTA
`[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "La segunda es el cortisol: cuando el estrés queda crónico, amplifica esa señal. Y la tercera es el nervio, que con los años la manda peor. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## N4 · Bloque 6 — FALTA
`[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y lo único que te ofrecen es que te acostumbres y uses sonidos tranquilos de fondo. Tapar no toca ninguna de las tres. Eso no te soluciona nada. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

## N5 · Bloque 9 — FALTA
`[UGC, MALE, 42, ARGENTINIAN.] Audioline: "Con el primer frasco, el pitido empieza a pasar a segundo plano. Al segundo mes, hay ratos enteros del día en que te olvidás de que estaba ahí. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo.`

## N7 · Bloque 9 — FALTA
`[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Son siete activos en un solo gotero, uno para cada causa y tres que las acompañan. Cada uno con su función, ninguno de más. Se llaman Mentra. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
