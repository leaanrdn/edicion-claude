# ESPEC v13a — ref v13 0,0-4,0 (+ hasta el fin de la frase) · revisión a fondo G5, 23-10. Scripts `_scripts/g5_v13a.py`, `g5_cam.py`, `g5_ramp.py`
## § Cuadro a cuadro (ref)
- 0,00-0,55 persona DESENFOCADA (nitidez 5->310: casi quieta hasta 0,3 s, cae rápido 0,4-0,53) y cámara ×1,115->×1,0 (ORB: 1,08@0,33 · 1,047@0,5 · 1,013@0,7). Cartel de 3 renglones presente desde el cuadro 0, SIN apertura.
- 2,62-2,88 LUZ A: velo rosa->naranja desde la izquierda-abajo, lavado, 1 cuadro blanco (luz 121->255). 2,90 CORTE a toma más cerrada (×1,26) con velo ½; 2,93 limpio. 2,97-3,08 LUZ B cálida de 3 cuadros. 3,12-3,6 empuje de cámara ×1,0->×1,12 (ORB, 1+0,12(1−e^(−t/0,17))). El cartel sale dentro de la luz (sin crossfade propio).
- 2,93 «SI QUIERES» blanco funde 5 cuadros (y≈1220). 3,20-3,33 «CRECER» CORAL grande, desenfoque que se asienta en 3 cuadros, resplandor rojo; «SI QUIERES» gana glow. 3,55 ambos cortan.
- 3,60 «TIENES», 3,80 «QUE», 3,87 «PUBLICAR»: palabra por palabra (REVELA por palabra), cada una se funde en su lugar .25/.5/.8/1, 1-2 cuadros antes de su voz, y≈1232. Sin sub corriente.
## Tabla (nuestro `nuestro.mp4`, 8,1 s = clip A completo)
| evento ref | nuestro | ✔/✘ |
|---|---|---|
| llega desenfocada, curva lenta->rápida | σ 12/10/8/5/2/0 en 0/.2/.33/.4/.47/.53 s; cámara ×1,115->1,0 | ✔ |
| cartel 3 renglones desde cuadro 0, sin apertura | «¿Dejás la tele prendida» (script) / «POR EL PITIDO EN EL» (coral+blanco, libre sobre el pelo) / «OÍDO?» detrás de la frente | ✔ |
| **REGLA 23-10: texto detrás de la cabeza ≤ 8 car. por renglón** | «OÍDO?» = 5 car., 1 renglón, 80 % de ancho (antes «EN EL OÍDO?» 11 car.: ✘ corregido); visible 50-55 % (mín. 0,50 ≥ 0,44); coral 100 % | ✔ |
| luz A 8 cuadros hasta blanco + corte con velo ½ | cuadros 85-93 luz (naranja desde izq-abajo, lavado, blanco en 93), corte en 94 (3,13) con velo ½ | ✔ (luz: choque declarado, es hook->cuerpo) |
| luz B 3 cuadros cálida | cuadros 97-100 | ✔ |
| toma ×1,26 + empuje ×1,12 | ×1,26 tras el corte (misma toma, escala; no baja de 1,0), empuje 1+0,12(1−e^(−t/0,17)) desde +0,22 s | ✔ |
| eventual 1 blanco funde 5 cuadros | «PORQUE LA ESTÁS» 5 cuadros, y=1232 | ✔ |
| clave coral con blur 3 cuadros + glow | «MIRANDO» coral 80 % ancho, 4 cuadros .3/.6/.85/1 y blur 8/5/2/0, glow σ16; «PORQUE LA ESTÁS» gana glow | ✔ |
| 2.º eventual palabra por palabra | 4 bloques «Y DEJARLA PRENDIDA / PORQUE NO PARÁS DE / ESCUCHAR EL PITIDO (PITIDO coral) / EN EL OÍDO», palabras .25/.5/.8/1, −2 cuadros de la voz | ✔ |
| SFX/whoosh de la luz | no se replica | ✘ declarado |
| segunda toma real | misma toma (escala) | ✘ declarado |
Fin: 8,1 s = silencio tras «oído» (8,06), sin cuadro congelado.

## g11 (23-10): 2 correcciones (script `_scripts/g11_v13a.py`, copia de g5_v13a.py)
- ✘→✔ Eventuales del cuerpo ocupaban 100 % del ancho y tocaban los bordes. Tope 81 % (ref «TIENES QUE PUBLICAR» ≈81 %, dato del coordinador, no re-medido): la letra del renglón se achica si no entra (Y DEJARLA PRENDIDA 114 px, PORQUE NO PARÁS DE 113, ESCUCHAR EL PITIDO 119, PORQUE LA ESTÁS 81 %); nunca se corta una palabra.
- ✘→✔ «EN EL» colgaba al final del renglón 2. Ahora renglón 2 «POR EL PITIDO» (62 % del ancho, 134 px) y el renglón 3 es «EN EL» chico (DELANTE de la cabeza, 13 % del ancho) + «OÍDO?» gigante DETRÁS (5 car., 74 % del ancho, 367 px); bloque 90 %. Legibilidad detrás: mín 0,44 (límite), medio 0,51. Titular 1 sube a top 38 px (sin tocar el borde).
- Sin freeze (freezedetect 0 tramos); termina en el silencio (8,1 s). Par con `muestra_par.py` + `revisar_muestra.py`: tira revisada, sin cortes contra bordes.
