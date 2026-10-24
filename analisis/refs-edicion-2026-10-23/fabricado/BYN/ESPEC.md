# ESPEC BYN — ref v07 11,95-15,94 (revisión a fondo G5, 23-10). Scripts `_scripts/g5_byn.py`, `g5_cam.py`, `g5_tira.py`
Material cambiado: clip E (FOUNDER-H46-TRES-RAZONES/ad2/01.mp4, 7,03 s) porque trae PAUSA de coma como la ref (4,04-4,48) y permite la vuelta a color. Antes (clip A) el B/N cerraba el video y no volvía.

## § Cuadro a cuadro (ref, 30 fps)
- 11,95 corte SECO color -> toma B/N DISTINTA y MÁS ABIERTA (cara ×0,80; ya no «más cerrada» como decía la ESPEC vieja). Sin rampa de saturación.
- 11,98 sub «“escríbeme» (comilla de apertura). Sub serif regular minúscula blanca, SECO (un cuadro cambia por otro), 1-3 palabras, y=960 fijo, entra ~3 cuadros ANTES de la voz. Mismo estilo en color y en B/N.
- 12,41 «un viral» · 13,05 «sobre un tema del» · 13,78 «que quiero hablar”» (comilla de cierre) · cámara quieta (ORB escala 1,000).
- 14,55 corte SECO B/N -> color, cara ×1,20 (toma cerrada); «Más vale» (14,53). Color: «que no te» 14,98 · «va a funcionar» 15,25 · «Primero vas a usar» 15,98. ORB en color: escala 1,000 (la «cara que crece» del detector es la persona moviéndose).
- ROL: el B/N es una CITA (lo malo: «escríbeme un viral…») y el color la refuta («más vale que no te va a funcionar»).

## § Cuadro a cuadro (nuestro, `g5_byn.py`)
- 0,00 color ×1,20 «si te despertás» · 1,20 (cuadro 36) corte SECO a B/N ×1,0 (contraste ×1,06) «“y lo primero» · 1,68 «que escuchás» · 2,32 «es ese pitido» · 3,20 «en el oído”» · 4,40 (cuadro 132) corte SECO a color ×1,2 «estas son» · 4,66 «tres razones» · 5,32 «para probar» · 5,96 «algo distinto.» · fin 7,03 en silencio.

## Tabla evento por evento
| evento ref | nuestro | dif | ✔/✘ |
|---|---|---|---|
| corte color->B/N seco, toma más abierta ×0,80 | cuadro 36, B/N ×1,0 contra color ×1,2 (misma toma: el a-roll no baja de 1,0, por eso el color va a ×1,2) | relación 0,83 vs 0,80 | ✔ (adaptado) |
| sin rampa de saturación | sin rampa | 0 | ✔ |
| sub serif regular minúscula blanca seco, 1-3 palabras | Instrument Serif Regular 68 px («un viral» = 180 px como la ref), seco, 1-3 palabras | familia ≈ (Instrument Serif más angosta) | ✔ |
| sub 3 cuadros antes de la voz | −3 cuadros | 0 | ✔ |
| comilla de apertura y de cierre | “ en «y lo primero», ” en «en el oído» | 0 | ✔ |
| y=960 | y=1010 (la cabeza se inclina sobre 960) | +50 px | ✔ (adaptado) |
| corte B/N->color seco ×1,2 con refutación | cuadro 132 (4,40), «estas son tres razones…» | 0 | ✔ |
| cita = lo malo | «lo primero que escuchás es ese pitido en el oído» (dicho en el clip) | otra frase | ✔ |
| toma distinta de verdad (otro ángulo) | misma toma; sólo cambia la escala | **no hay segunda toma** | ✘ declarado |
| música/SFX | ninguno en el tramo ref ni en el nuestro | 0 | ✔ |
Fin: la muestra termina en silencio (voz acaba 6,88; clip 7,03) con imagen en movimiento, sin cuadro congelado.
