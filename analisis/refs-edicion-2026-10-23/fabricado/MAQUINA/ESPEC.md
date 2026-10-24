# ESPEC MAQUINA — v04 0,0-3,5 s (G1 23-10, revisión a fondo: 15 fps todo el tramo + 30 fps en cada entrada/salida; medido en coords 1080)
Script: `_scripts/g1_maquina.py` (+ `g1_lib.py`). Log de nuestro: `g1_log.json` (bbox por cuadro de salida). Antes de G1: `nuestro_antes-g1.mp4`.
Correcciones respecto a la ESPEC anterior: la letra es **Poppins Bold 55** (no Montserrat SemiBold); el celeste es **(212,246,244)** (no #A8E6F0); hay **3 capas que faltaban** (bloque que cae, bloque que sube, jump cut); el tipeo es **~30 letras/s con pasos irregulares**, no 14-16; el bloque tipeado es **centrado** (no a la izquierda); el cursor mide 4x69, es blanco también sobre la línea celeste y NO parpadea.

## § Cuadro a cuadro — REFERENCIA v04 (tiempos del clip; «px» = 1080)
| t | evento | tipo / UNIDAD / cuadros / dirección-px / opacidad-escala-blur-curva / SALIDA |
|---|---|---|
| 0,000 | bloque A «Si haces estas» (celeste, 1 renglón, 3 palabras) ya en pantalla, a mitad de caída | tipo: **CAÍDA de bloque** (no está en RECURSOS-EDICION; es APERTURA «baja»). UNIDAD: bloque. Top 330→345→361→376→382 (0,000→0,267): ~-7,5 px/cuadro 6 cuadros y luego 3 px/cuadro hasta top 390 en 0,467; dx -20 (centro 559→539). Opacidad 100 % desde el cuadro 1, escala 1,0, sin blur, curva ease-out (rápida y frena). |
| 0,533 | A sale y entra B «4 cosas,» celeste, 1 renglón | SECO en el mismo cuadro (0 cuadros). B aparece 40 px más ABAJO que A (top 423) y **SUBE lineal** 3,2 px/cuadro hasta top 378 (1,0): 45 px en 15 cuadros; dx +30 (centro 516→546). Opacidad 100 %, escala 1,0, sin blur. |
| 1,033-1,067 | B sale; 1 cuadro (1,067) sin texto | salida SECA, 0 cuadros. |
| 1,100-1,867 | bloque C, renglón 1 «es imposible que tu vídeo» (blanco 255,255,249) tipeado | tipo: **TIPEO con cursor** (máquina de escribir). UNIDAD: letra (1-4 letras por paso; pasos cada 1-3 cuadros, irregulares). x_fin con cursor por cuadro: 1,100=211 · 1,133=243 · 1,167=259 · 1,267=274 · 1,300=367 · 1,333=402 · 1,433=451 · 1,467=505 · 1,500=585 · 1,533=622 · 1,567=675 · 1,700=727 · 1,733=777 · 1,833=829 · 1,867=900. Layout del texto completo (no se corre al tipear): x0 fijo 174, ancho final 717 (174→891). Opacidad 100 %, sin movimiento. Cursor: barra blanca 4x69 px, a 7,5 px de la última letra, de baseline-57 a baseline+12, sin parpadeo. |
| 1,900-2,333 | renglón 2 «no se haga viral» (celeste 212,246,244) tipeado | misma mecánica; 1,900=391 · 1,933=409 · 1,967=435 · 2,000=469 · 2,100=486 · 2,133=553 · 2,167=591 · 2,267=646 · 2,300=696 · 2,333=772. Renglón 2 CENTRADO bajo el 1 (x0 318, ancho 441). El cursor salta al renglón 2 en el cuadro 1,900. |
| 2,333-2,467 | texto completo; cursor 4 cuadros más | cursor desaparece en 2,500 (SECO). |
| 2,867 / 2,900 | jump cut (plano FIJO: escala 1,001, tx -3; cambia sólo la pose) y el bloque C sale | SECO; 2 cuadros sin texto (2,900-2,967). Diferencia de cuadros en el corte = 12,6. |
| 3,000-3,533 | bloque D «si al hablar» blanco, minúscula, 1 renglón | SECO, 0 cuadros, estático (378-702 x, 382-426 y). |
| 3,600 | D → E «dices» blanco | SECO. |
| 3,867 | E → F «"te cuento"» celeste con comillas | SECO. |
| letra | Poppins Bold 55 px (renglón 1 = 717 px; interlínea 53 px), sombra suave oscura (r≈7, desplazada abajo) | |
| posición | A: baseline a 63 px del pelo (pelo 495); B: de 34 a 79 px; C (2 renglones): baseline 2 a 46 px del pelo, baseline 1 a 99; D/E/F: 76 px. | |
| a-roll | plano fijo, 0 escala; cabeza se mueve a mano ±10 px; UN jump cut en 2,87 (capas_tramo no lo detecta). Sin zoom real (los «ZOOM ×0,94» de capas_tramo son ruido del detector de cara). | |

## § Cuadro a cuadro — NUESTRO (`g1_log.json`, 30 fps, salida 199 cuadros = 6,63 s)
| t salida | evento |
|---|---|
| 0,000 | A «Si te despertás» celeste ya en pantalla, top 178: **CAÍDA** 60 px en 15 cuadros (curva A_Y medida en la ref: 178→201→224→230→235→238), dx +20→0; opacidad 100 %. |
| 1,180 | A sale → B «y lo primero» celeste, SECO; sube 45 px lineal en 18 cuadros (top 263→220), dx -24→+6. |
| 1,850-1,880 | B sale SECO; 1 cuadro sin texto. |
| 1,880-2,650 | renglón 1 «que escuchás es ese pitido» blanco, TIPEO con la misma curva de pasos de la ref (n de letras por cuadro sacado de la tabla de la ref, reescalado a 0,77 s); cursor blanco 4x69 sin parpadeo. |
| 2,680-3,110 | renglón 2 «en el oído,» celeste centrado, mismo tipeo (0,43 s); cursor pasa al renglón 2. |
| 3,280 | cursor sale SECO. |
| 4,133 | JUMP CUT real en la pausa «oído,»→«estas» (se sacaron 9 cuadros = 0,30 s de video y de audio, micro-fundido 8 ms); el bloque tipeado sale en ese cuadro; 2 cuadros sin texto. |
| 4,150-6,63 | «estas son tres razones» blanco / «para probar» blanco / «algo distinto» celeste, 1 renglón SECO, baseline a 76 px del pelo. |

## § Tabla evento ↔ evento
| evento ref | nuestro | dif | ✔/✘ |
|---|---|---|---|
| A cae 60 px, 8 cuadros rápidos + lento, dx -20 | cae 60 px, misma curva (muestras de la ref), dx +20→0 | amplitud igual; dura 15 cuadros porque A dura 1,18 s | ✔ |
| B 45 px sube lineal, dx +30, 15 cuadros | 45 px lineal, dx +30, 18 cuadros | +3 cuadros (B dura 0,67 s) | ✔ |
| cambio A→B, B→tipeo, tipeo→D…: SECO | SECO | 0 | ✔ |
| 1 cuadro en blanco entre B y el tipeo | 1 cuadro | 0 | ✔ |
| tipeo ~30 letras/s con pasos irregulares | misma curva normalizada de la ref | ±1 letra | ✔ |
| 2 renglones centrados, 1.º blanco / 2.º celeste | idem | 1.º 26 car. vs 25 | ✔ |
| cursor 4x69 blanco, sin parpadeo, 4 cuadros tras el fin | idem (5 cuadros) | +1 | ✔ |
| Poppins Bold 55, interlínea 53, celeste (212,246,244), sombra suave | idem | 0 | ✔ |
| posición vs pelo 63/46/76 px | idem, con envolvente del pelo (la cabeza nuestra se mueve más) | ±8 px | ✔ |
| jump cut en plano fijo, 2 cuadros de texto en blanco | jump cut real, 2 cuadros sin texto | corte más visible (dif 22,8 vs 12,6: nuestra cabeza se mueve más) | ✔ |
| 3 bloques seco blancos finales («si al hablar»…) | 3 bloques seco, el último celeste | frase nuestra | ✔ |
| comillas en «"te cuento"» | no hay comillas (nuestro texto no cita) | | ✘ declarado (no hay cita en el clip) |
| a-roll: cabeza a mano ±10 px | clip E con su movimiento propio | | ✔ (material) |
| duración del bloque tipeado quieto (0,57 s tras terminar) | 1,02 s (la voz tarda más en decir «oído») | +0,45 s | ✘ declarado (sincronía con la voz) |
