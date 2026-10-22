# REF videomm — plano a plano de la EDICIÓN (qué recurso, cuándo, por qué)

> Fuente: `Downloads/videomm.mp4` · 37,6 s · 720×1280 · 23,976 fps · 902 cuadros · voz femenina rioplatense.
> Anuncio del curso de IA **«Modo Máquina»** (no es Mentra): la presentadora (varios looks/lugares) + un
> desfile de clips generados con IA (UGC de producto, deporte, joyería) que funcionan como **prueba de lo
> que enseña el curso**.
> Medido el 28-09 sin mirar frames salvo UNA hoja de contacto (Gemini caído: ver §4). Todo número sale de
> numpy/OpenCV sobre cuadros crudos a fps completo; tiempos de palabra = Whisper `medium`.
> Convención de cajas: px sobre 720×1280 (x0-x1, y0-y1) y % del cuadro.

---

## 1. Guión con tiempos y rol

| t (s) | frase (Whisper, corregida) | rol |
|---|---|---|
| 0,00 | ¿Por qué tanta gente está haciendo este curso de inteligencia artificial? (*curso* 1,66 · *artificial* 2,68) | **HOOK** (pregunta, curiosidad) |
| 3,34 | Y yo no soy la única que lo dice. (*no* 3,74 · *única* 4,12 · *dice* 4,72) | prueba social (anticipo) |
| 4,98 | Cuando te fijás los comentarios de la gente que ya entró, todos repiten lo mismo. (*comentarios* 5,92 · *lo mismo* 8,06-8,28) | prueba social (comentarios) |
| 8,60 | Por fin, un curso de inteligencia artificial que te enseña cosas reales y fáciles de aplicar. (*fin* 8,80 · *curso* 9,28 · *reales* 12,24 · *fáciles* 12,98) | **PRODUCTO** (promesa) |
| 13,72 | Se llama Modo Máquina (*Modo* 14,12 · *Máquina* 14,52) | producto (nombre) |
| 14,90 | y te enseña a crear contenido con IA para tus redes, tus clientes o tu marca. (*contenido* 15,74 · *redes* ~17,2 · *clientes* 17,88 · *marca* 18,70) | mecanismo / beneficio (enumeración) |
| 19,12 | Y lo mejor es que cuida tu bolsillo, porque la mayoría de las herramientas son gratis. (*cuida* 20,06 · *bolsillo* 20,62 · *mayoría* 21,56 · *gratis* 23,10) | beneficio económico (objeción precio) |
| 23,60 | Olvidate de pagar créditos o suscripciones carísimas. (*créditos* 24,36 · *carísimas* 25,58) | objeción / dolor evitado |
| 26,06 | El curso es online y con acceso permanente. (*online* 26,98 · *permanente* 28,00) | características (oferta) |
| 28,72 | Se actualiza constantemente sin costo (*constantemente* 29,28 · *costo* 30,48) | característica |
| 30,82 | y ya somos más de 3.000 alumnos en Argentina, Latam y España. (*3.000* 31,88 · *alumnos* 32,14 · *Argentina* 32,66 · *Latam* 33,30 · *España* 33,80) | **PRUEBA SOCIAL** (número + alcance) |
| 34,20 | Si querés aprender a crear contenido con IA de verdad, dejo el link acá abajo. (*link* 37,06) | **CTA** |

Ritmo global: **36 planos en 37,6 s (1,04 s de media)**; b-roll de 0,29 a 1,4 s; a-roll de 1 a 3,5 s.
Los cortes caen **sobre la palabra, no sobre el beat**: el corte va en mediana **~40 ms antes del ataque de la
palabra** (35 cortes: −160…+320 ms); contra el beat estimado (117 BPM) el desfase es aleatorio (−257…+245 ms).

---

## 2. Fichas plano a plano

Leyenda de animación medida: «pop N cuadros» = de 1ª aparición a ≥90 % de píxeles; «sube N px» = desplazamiento
vertical de la caja durante la entrada; a 23,976 fps, 1 cuadro = 42 ms. **Ningún texto ni insert tiene
animación de SALIDA: todo sale con el corte de plano** (medido en cada salida: el cuadro siguiente al corte ya
no lo tiene), salvo donde se indica que persiste a través de un corte.

### P1 · 0,000–3,295 · HOOK · «¿Por qué tanta gente está haciendo este curso de IA?»
- Encuadre: presentadora en silla gamer, plano medio (rodillas a cabeza), fondo de cuarto claro.
- **B. Zoom: UNZOOM PROGRESIVO LINEAL 100 → 90,8 % en 3,25 s (−2,8 %/s)**, sin aceleración (avance
  25/50/75 % del tiempo = 0,28/0,52/0,77 del cambio), ancla en (388, 543) px = centro-arriba (cara/pecho).
  Arranca en el cuadro 0 y termina en el corte. (ORB enmascarando la franja del texto 640-900.)
- A. Inserts: ninguno.
- **C. Texto del hook — se CONSTRUYE renglón por renglón con la voz, apilado (no reemplaza):**

| renglón | caja final | entra (voz) | animación de entrada | estilo (hoja) |
|---|---|---|---|---|
| «¿Por qué tanta gente» | x96-573 · y655-724 (h69 · 51-57 %) | 0,250 s (voz arrancó 0,00; *tanta* 0,44) → +0,25 s | aparece a ~55 % de píxeles y sube **13 px** (668→655) en 5 cuadros (~170-210 ms), opacidad 239→251 en 2 cuadros; ease-out | sentence case, sans regular/medium, blanco, sombra oscura |
| «está haciendo» | x172-~520 · y725-780 (h55) | 1,251 s (*haciendo* 1,22) → +0,03 s | sube **8 px** (733→725) en 4 cuadros (~170 ms), opacidad en 3 cuadros | igual, más chico |
| «ESTE CURSO DE IA?» | x47-670 · y795-884 (h89 · 62-69 %, 87 % del ancho) | 1,627 s (*curso* 1,66) → −0,03 s | 1er cuadro 5 % px, 2º cuadro 100 %; sube **10 px** (805→795) en 4 cuadros | MAYÚSCULAS condensadas bold, blanco — el renglón más grande |

  Los tres quedan hasta el corte (3,295) y se van de golpe con él. Bloque de texto sobre el torso, debajo de la cara.
- Transición de entrada: ninguna (apertura del video, sin zoom de apertura: la escala por cuadro de 0→1 es 1,000).
- Sonido: picos agudos a 0,06-0,15 s y 1,02-1,11 s (+19/+23 dB sobre la mediana HF) — posible «tick/pop» al
  entrar texto, no confirmado (puede ser sibilancia).
- **POR QUÉ:** la pregunta es el anzuelo; el texto que se completa con la voz obliga a leer hasta el
  remate («ESTE CURSO DE IA?») que es el renglón más grande = la palabra que define el tema. El unzoom lento
  «abre» el cuadro mientras se abre la pregunta (curiosidad, no urgencia).

### P2–P5 · 3,295–4,922 · «Y yo no soy la única que lo dice» — CORO DE AVATARES
| plano | t | quién (hoja) | palabra que se oye |
|---|---|---|---|
| P2 | 3,295–3,587 (0,29 s) | mujer en sillón mostrando un frasco de producto | «Y yo» |
| P3 | 3,587–3,879 (0,29 s) | hombre de buzo en sillón amarillo con celular | «no soy» |
| P4 | 3,879–4,213 (0,33 s) | mujer sonriendo con un objeto en la mano | «la única» |
| P5 | 4,213–4,922 (0,71 s) | mujer de suéter verde en cocina | «que lo dice» |
- B. Zoom: ninguno (escala 100,0 % en los cuatro).
- A. Inserts: ninguno (los planos son b-roll a pantalla completa).
- **C. Texto: grupos de palabras en MAYÚSCULAS que se ACUMULAN en posiciones dispersas y SOBREVIVEN a los cortes**:

| texto | caja | % | entra | vs voz | animación |
|---|---|---|---|---|---|
| «Y YO» | x50-218 · y218-271 | arriba-izq, y 17-21 % | 3,420 | entre *y* 3,34 y *yo* 3,52 | pop 2 cuadros (1º a 57 % px), sin desplazamiento |
| «NO SOY» | x514-688 · y277-362 | arriba-der, y 22-28 % | 3,712 (pleno 3,754) | *no* 3,74 → −0,03 | pop 2 cuadros: 1º cuadro a **85 % del ancho** y opacidad 239 → 100 % (escala 85→100 % en 42 ms) |
| «LA ÚNICA» | x43-347 · y608-709 | medio-izq, y 48-55 % | 4,004 (pleno 4,046) | *la* 3,98 · *única* 4,12 | ídem (86 % → 100 %) |
| «QUE LO DICE» | x293-684 · y782-872 | medio-der, y 61-68 % | 4,338 (pleno 4,379) | *que* 4,36 → −0,02 | ídem (85 % → 100 %) |

  Orden de apertura: zig-zag arriba-izq → arriba-der → medio-izq → medio-der, cada ~0,3 s, **cada uno con su
  palabra aunque haya corte de plano en el medio**; los cuatro salen juntos con el corte 4,922.
  Estilo (hoja): MAYÚSCULAS condensadas bold blanco, alturas 53-101 px.
- Transición: cortes secos, uno por grupo de palabras (corte ~40-90 ms antes de la palabra).
- Sonido: agudos +23/+25 dB en los cortes 3,30 y 3,59 (probable swoosh/pop de texto).
- **POR QUÉ:** «no soy la única» se DEMUESTRA con caras distintas — cada palabra la «dice» otra persona
  (coro). El texto disperso que se acumula arma la frase como un collage de voces. Además, esas caras son
  ejemplos de lo que el curso enseña a generar (prueba implícita).

### P6 · 4,922–7,466 · «Cuando te fijás los comentarios de la gente que ya entró» — CASCADA DE COMENTARIOS
- Encuadre: presentadora en escritorio con laptop, plano medio, luz de ventana.
- **B. Zoom: ZOOM-IN lento lineal 100 → 104,9 % en 1,13 s (+4,3 %/s)** medido hasta 6,05 s (después las cards
  tapan el fondo); ancla (328, 576) = cara/pecho. Si sigue la misma rampa, ~111 % al corte (no confirmado).
- **A. Inserts — cards de comentarios** (tarjetas blancas redondeadas con texto gris de comentarios reales tipo
  «Excelente el curso IA video e imágenes…», emojis de corazón):

| # | entra (s) | pleno (s) | caja final | % del cuadro | palabra que se oye al entrar |
|---|---|---|---|---|---|
| 1 | 4,963 | 5,130 | x23-476 · y85-324 | 63 %×19 %, arriba-izq | *Cuando* (4,98) |
| 2 | 5,297 | 5,422 | x449-676 · y240-391 | derecha | *te fijás* (5,18-5,44) |
| 3 | 5,380 | 5,464 | x330-576 · y306-390 | centro | *fijás* |
| 4 | 5,631 | 5,797 | x58-705 · y327-714 | 90 %×30 %, centro | *los comentarios* (5,70-5,92) |
| 5-6 | 6,131 / 6,173 | 6,340 | x38-342 · y615-853 y x258-712 · y686-1201 | mitad inferior | *de la gente* (6,48-6,60) |
| 7 | 6,507 | 6,673 | x0-282 · y856-1012 | abajo-izq | *que ya* (6,80-7,00) |
| 8 | 6,882 | 7,090 | x0-572 · y1000-1255 | abajo | *entró* (7,18) |

  - **Orden:** de ARRIBA hacia ABAJO, alternando lados, **una card cada 0,33-0,50 s** (en 2 casos dos casi
    juntas, a 40-80 ms); se superponen y al final cubren el **66 % del cuadro** (luminancia media del cuadro
    205/255). Tapan la cara de la presentadora desde ~5,6 s (se prioriza la prueba sobre la persona).
  - **Animación de entrada: POP DESDE EL CENTRO DE LA CARD con REBOTE** — crece de ~20 % a ~106 % en 4-5
    cuadros (**~170-210 ms**, el centro de la caja no se mueve: card 1 centro (231,204)→(249,204)) y
    vuelve a 100 % en 3-4 cuadros (~125-170 ms; el área blanca baja 13 % tras el pico = overshoot ~6 % lineal).
    Curva: ease-out con overshoot (back-out).
  - **Salida:** todas juntas, de golpe, con el corte 7,466 (sin animación).
- C. Subtítulo chico: «los comentarios» x274-502 · y841-875 (66-68 %), entra 5,672 (*los* 5,70 → −0,03), de
  golpe. Queda visible debajo de las cards hasta que la card 5-6 lo tapa (6,2 s).
- Transición: corte seco.
- Sonido: sin pico claro por card (HF bajo en 4,92). No confirmado si hay «pop» por card.
- **POR QUÉ:** cuando la voz dice «los comentarios», se muestran —y en cantidad, apilándose hasta llenar
  la pantalla— = «todos repiten lo mismo» visualizado como avalancha. El zoom-in lento acompaña la
  acumulación (tensión creciente).

### P7 · 7,466–8,467 · «todos repiten lo mismo» + FLASH BLANCO
- Encuadre: la presentadora en la silla del hook (mismo set).
- **B. Zoom: ZOOM-IN 100 → 104,1 % en 0,92 s con EASE-OUT** (tramos de 1/3: +2,35 · +1,13 · +0,62 pp);
  ancla (450, 531) = cara. Contraste con el hook (allí unzoom).
- A. Inserts: ninguno.
- C. Texto en DOS NIVELES:

| texto | caja | entra | vs voz | animación |
|---|---|---|---|---|
| «Todos repiten» (chico) | x182-538 · y703-771 | ~7,75 | *repiten* 7,70 | aparece en 2-3 cuadros |
| «LO MISMO» (grande) | x147-568 · y773-882 (h109 · 60-69 %) | 8,050 | *lo* 8,06 → −0,01 | 1er cuadro 59 % px / opacidad 240, 2º pleno; **sube 8 px** (780→772) en 4 cuadros (~170 ms), ease-out |

  Estilo (hoja): chico = sentence case regular blanco; grande = MAYÚSCULAS condensadas bold blanco.
- **Transición de salida = FLASH BLANCO:** cuadros 201-202 se aclaran (lum 224→235), **203-204 blanco puro
  (253) = 83 ms**, y el 205 ya es el plano nuevo (corte directo desde el blanco, sin fundido de vuelta).
- Sonido: **pico agudo +31/+32 dB en 8,54 s** (en el flash) = SFX de flash/whoosh.
- **POR QUÉ:** remate de la prueba social en palabra grande («LO MISMO») y el flash separa el bloque
  «prueba» del bloque «producto» que abre con «Por fin».

### P8–P10 · 8,550–11,220 · «Por fin, un curso de inteligencia artificial» — TEXTO DETRÁS DEL SUJETO
| plano | t | qué se ve |
|---|---|---|
| P8 | 8,550–9,092 | mujer madura mostrando un pote de crema «Glowtica» (UGC de producto generado) |
| P9 | 9,092–10,177 | hombre corriendo/subiendo, contrapicado, cielo azul |
| P10 | 10,177–11,220 | serpiente blanca con joyas (render de producto) |
- B. Zoom: P8 ~0 %; P9 +9,7 % (acelera al final: 99,3/101,1/106,7 %); P10 −12 % (97,3/94,0/90,5 %, lineal).
  **Probablemente movimiento propio del clip generado** (no se puede separar de un zoom de edición: ver §4).
- A. Inserts: ninguno (b-roll a pantalla completa).
- C. Texto (dos niveles):
  - «Por fin» chico, blanco, **y209-261** (arriba, 16-20 %), entra ~8,80 (*fin* 8,80), sin animación medible.
  - **«UN CURSO DE IA» grande DORADO** (RGB ≈ 224,156,36 · #E09C24), x112-608 · y263-347 (h84 · 21-27 %, 69 %
    del ancho), **entra 9,384** (*un curso* 9,26-9,28 → +0,11 s): 1er cuadro 87 % px con nivel 144 → 182 al 2º
    (**fade 2 cuadros ≈ 83 ms**) y **sube 4 px** en 3 cuadros. **Persiste a través de DOS cortes** (9,092 no, entra
    después; 10,177 sí) y sale con el corte 11,220.
  - **Queda DETRÁS del sujeto:** en 9,5 s el dorado ocupa x132-204 «UN», x230-318 «CU», **hueco x318-442**,
    x442-512 «DE», x536-588 «IA» → la cabeza del hombre tapa «RSO»; en 10,6 s la serpiente tapa x316-442 con
    otro recorte. El hueco cambia cuadro a cuadro con el sujeto = texto compuesto ENTRE fondo y máscara de la
    persona/objeto.
- Transición de entrada: el flash blanco (ver P7).
- Sonido: sin pico en 9,09 ni 10,18.
- **POR QUÉ:** «Por fin» = alivio → el producto aparece como la respuesta; la palabra dorada es el concepto
  que se vende y el efecto «detrás del sujeto» le da profundidad de afiche/portada. Los tres planos distintos
  bajo el mismo texto muestran que «con IA» se hace cualquier rubro.

### P11–P13 · 11,220–13,680 · «que te enseña cosas reales y fáciles de aplicar»
| plano | t | qué se ve | texto |
|---|---|---|---|
| P11 | 11,220–11,762 | tenista en cancha de polvo | «Que te enseña» chico arriba |
| P12 | 11,762–12,721 | top deportivo blanco, primer plano | «Que te enseña» + **«COSAS REALES»** dorado arriba |
| P13 | 12,721–13,680 | mujer sentada en jean, estudio | «de aplicar» chico + **«Y FÁCILES»** dorado arriba-der |
- B. Zoom: P11 +0,8 %; P12 −2,5 % concentrado en los primeros 0,25 s (97,6 % a 12,05 y quieto) = posible
  unzoom de entrada corto; P13 +3,3 % lineal (ancla 417,638). Movimiento del clip vs edición: no separable.
- C. «Y FÁCILES» dorado x312-640 · y185-285 (h100 · 14-22 %), entra **13,013** (*fáciles* 12,98 → +0,03):
  1er cuadro 86 % px, **fade 2-3 cuadros** (nivel 149→178), **sube 6 px** (191→185). Sale con el corte.
  «COSAS REALES»: el fondo naranja del plano confunde la máscara dorada — no medido (se ve en la hoja).
- Sonido: agudo +18/+17 dB en los cortes 11,76 y 12,72 (probable pop con la palabra dorada; o sibilancia de *cosas*).
- **POR QUÉ:** cada beneficio («reales», «fáciles») tiene su palabra dorada = los atributos del producto se
  subrayan igual que el nombre.

### P14 · 13,680–14,806 · «Se llama Modo Máquina» — NOMBRE DEL PRODUCTO
- Encuadre: presentadora (suéter azul, cuarto blanco), plano medio.
- **B. Zoom: ZOOM-OUT DE ENTRADA: el plano entra a ~125 % y cae a 100 % en 2 cuadros (83 ms)** — escala por
  cuadro 0,856 y 0,936, después 1,00 (ease-out muy fuerte). Luego estático.
- C. **«MODO MÁQUINA» dorado** x46-688 · y177-358 (89 % del ancho, h181 contando acento y tildes):
  «MODO» entra **14,181** (*Modo* 14,12 → +0,06), «MÁQUINA» completa a **14,306** (3 cuadros después,
  **antes** de que se diga: *Máquina* 14,52 → −0,21) → palabra por palabra; fade de nivel 128→184 en 6 cuadros
  (~250 ms). Queda detrás de la cabeza (en la hoja la cabeza tapa la «Á»; con la máscara dorada el hueco es chico).
- Transición: corte seco + el zoom-out de entrada (hace de transición).
- Sonido: agudo +10,6 dB en el corte (moderado).
- **POR QUÉ:** el nombre del producto es el punto más alto del hook-producto: entra con «golpe» de cámara
  (zoom-out de 2 cuadros) y en dorado a todo el ancho.

### P15 · 14,806–15,766 · «y te enseña a crear contenido» — CAPTURA DEL TEMARIO
- Qué se ve: grabación de pantalla del temario (lista blanca: «3.1 Crear Voces Argentinas y Mejorar un
  Audio», «3.3 Crear Videos de tu Producto con Sora 2», «3.6 Generar Videos de tu Producto con Veo 2»…).
- **B. Movimiento: SCROLL vertical ~890 px/s** (−857 px en 0,96 s; la lista sube ~0,7 cuadro por segundo).
- C. Sin subtítulo propio visible (el texto de la lista ocupa todo).
- **POR QUÉ:** «te enseña a crear» → prueba concreta: el temario real pasando rápido (cantidad + específico).

### P16–P19 · 15,766–18,977 · «contenido con IA para tus redes, tus clientes o tu marca» — ENUMERACIÓN
| plano | t | qué se ve | texto (caja) | entra |
|---|---|---|---|---|
| P16 | 15,766–16,850 (1,08 s) | piernas atando una zapatilla sobre auto | «contenido con IA» chico, **abajo** y≈1000-1080 (78-84 %) | con el corte |
| P17 | 16,850–17,684 (0,83 s) | hombre en sillón con laptop | **«PARA TUS REDES»** dorado x137-581 · y609-682 (48-53 %) | **17,017** (+0,17 s del corte; con *tus* ~17,1) |
| P18 | 17,684–18,352 (0,67 s) | hombro con exfoliante rosa «vayu» | **«TUS CLIENTES»** dorado, ~y600-680 | ~17,80 (SFX); *clientes* 17,88 |
| P19 | 18,352–18,977 (0,63 s) | manos con botellas en bolsa de red | **«TU MARCA»** dorado, ~y600-680 | ~18,46 (SFX); *marca* 18,70 |
- B. Zoom: P16 0 %; P17 +2,9 % lineal; P18 +1,6 % irregular; P19 0 %.
- C. «PARA TUS REDES»: 1er cuadro 14 % px → 86 % → pleno; **opacidad en 3 cuadros (~125 ms), sube 12 px**
  (621→609) en 3-4 cuadros; ease-out. P18/P19: el fondo rosa/ámbar confunde la máscara (entrada no medida).
- Sonido: **picos agudos +25,7 / +24,7 / +17,1 dB a +0,12 s de cada corte (16,97 · 17,81 · 18,47)** = SFX de
  «pop/whoosh» con cada palabra dorada.
- **POR QUÉ:** enumeración de 3 destinos → **un plano + una palabra dorada + un SFX por ítem**, planos cada vez
  más cortos (0,83 → 0,67 → 0,63 s): la lista acelera.

### P20–P21 · 18,977–20,896 · «Y lo mejor es que cuida tu bolsillo» — JUMP-ZOOM
- Encuadre P20: presentadora de pie junto a puerta oscura, plano medio-largo (rodillas).
- B. P20: deriva −7,8 % no monótona (salto de 2 % en un cuadro a 19,27) = cámara en mano del clip, no edición.
  **Corte 20,020 = PUNCH-IN de la MISMA toma a 121 % (escala 1,210 entre cuadros 479→480)**, de golpe, sobre
  *cuida* (20,06 → corte 40 ms antes). P21 después estático (−0,6 %).
- C. P20: «Y lo mejor» chico, x255-465 · y836-890 (65-70 %), de golpe. P21: **«CUIDA / TU BOLSILLO»** dorado en
  2 renglones, x195-522 · y473-750 (37-59 %, sobre el pecho): «CUIDA» entra **20,145** (*cuida* 20,06 → +0,09),
  1er cuadro 10 % px → 91 % → pleno; **opacidad 4 cuadros (~170 ms), sube 22 px** (495→473) en 6 cuadros
  (~250 ms); «TU BOLSILLO» se suma debajo (~20,4-20,6, con *tu bolsillo*).
- Sonido: sin pico agudo en 20,02.
- **POR QUÉ:** «lo mejor» anuncia el beneficio → el punch-in de 21 % es el «golpe» visual del beneficio
  económico (cercanía, énfasis), y la palabra dorada en 2 renglones es la más grande del tramo.

### P22–P25 · 20,896–23,482 · «porque la mayoría de las herramientas son gratis» — PANTALLAS
| plano | t | qué se ve | texto |
|---|---|---|---|
| P22 | 20,896–21,855 | laptop con una herramienta (interfaz oscura) | «la mayoría» chico y844-882 |
| P23 | 21,855–22,314 | laptop, otra herramienta | «de las herramientas» x184-535 · y843-872 |
| P24 | 22,314–22,814 | laptop, editor de imagen | «de las herramientas» (sigue) |
| P25 | 22,814–23,482 | **barra de búsqueda tipeando «son gratis»** con sugerencias debajo (fondo blanco) | — |
- B. Pantallas estáticas (100 %).
- **A. P25 = TYPEWRITER:** el plano entra en blanco (2 cuadros, lum 250) y a 22,898 ya está «son gr»;
  **un carácter cada ~4 cuadros (~167 ms ≈ 6 car/s)**: x310 → 325 (22,98) → 335 (23,15) → 358 (23,32); cursor
  que parpadea (23,44). Texto en y355-408 (28-32 %), desde x68. Coincide con *son gratis* (22,76-23,10).
- Sonido: +8 dB en 22,81 (leve).
- **POR QUÉ:** «herramientas» → se MUESTRAN tres herramientas (un plano por mención, 0,5-1 s) y «gratis» se
  escribe en un buscador = gesto cotidiano que valida la afirmación (cualquiera puede buscarlo).

### P26–P27 · 23,482–26,068 · «Olvidate de pagar créditos o suscripciones carísimas» — PALABRA FANTASMA
- Encuadre: presentadora de pie (puerta oscura), plano medio-largo, gesticula (mano a la frente).
- B. P26 −2,9 % / P27 −1 %, no monótonos = cámara en mano del clip.
- C. Dos niveles: chico «Olvidate de pagar» / «o suscripciones» (y≈820-882) + grande **«CRÉDITOS» / «CARÍSIMAS»
  semitransparente (gris claro, «fantasma»)** en y≈880-1000 (69-78 %). Medido por luminancia de su región:
  **la palabra DESTELLA al decirse** — CRÉDITOS: lum 45 → 58,7 entre 24,19 y 24,36 (*créditos* 24,36) y vuelve
  a 46,5 en 24,6 (subida ~170 ms, bajada ~250 ms); CARÍSIMAS: 51 → 59,7 (25,44-25,57, *carísimas* 25,58) → 44,9
  (25,78). Opacidad exacta y si la fantasma existe antes de la palabra: no confirmados.
- **Transición de salida P27 = FLASH BLANCO** 26,068-26,109 (2 cuadros, 253), rampa previa 2 cuadros; **SFX
  agudo +31,7 dB en 26,15**.
- **POR QUÉ:** lo que hay que «olvidar» (créditos, suscripciones caras) va en letra **apagada**, a diferencia
  del dorado de los beneficios: jerarquía por color = positivo brilla, negativo se desvanece. El flash cierra
  el bloque de objeciones y abre el de características.

### P28–P30 · 26,151–28,654 · «El curso es online y con acceso permanente»
| plano | t | qué se ve | texto |
|---|---|---|---|
| P28 | 26,151–26,818 | rostro femenino con máscara facial (beauty generado) | «El curso es» chico |
| P29 | 26,818–27,444 | mujer en cocina con termo | «El curso es» x224-499 · y705-758 + **«ONLINE»** blanco grande x199-518 · y773-881 |
| P30 | 27,444–28,654 | rubia con pote «vayu», fondo rosa | «con acceso» + **«PERMANENTE»** fantasma |
- B. P28 +10 % lineal (clip); P29 0 %; P30 +2,4 %.
- C. «ONLINE»: entra **27,027** (*online* 26,98 → +0,05): 1er cuadro 64 % px / opacidad 246, 2º pleno; **sube 6 px**
  (779→773) en ~7 cuadros. «PERMANENTE»: destello de claros 2 → 6,9 % entre 28,07 y 28,15 (*permanente* 28,00)
  y vuelve a 2,1 % en 28,28.
- **POR QUÉ:** características dichas rápido, una por plano; la palabra grande es el dato (ONLINE, PERMANENTE).

### P31 · 28,654–30,864 · «Se actualiza constantemente sin costo»
- Encuadre: presentadora de pie; B. deriva +6 % no monótona (cámara en mano).
- C. «constantemente» chico x136-~400 · y≈820-882, de golpe.
- **POR QUÉ:** plano más largo de la parte media (2,2 s) = respiro antes del número.

### P32–P34 · 30,864–32,449 · «y ya somos más de 3.000 alumnos» — NÚMERO QUE CRUZA CORTES
| plano | t | qué se ve |
|---|---|---|
| P32 | 30,864–31,323 | mujer con auriculares, fondo blanco |
| P33 | 31,323–31,865 | hombre de buzo gris |
| P34 | 31,865–32,449 | mujer con anteojos de sol y campera de jean, pared de ladrillo |
- B. P32 0 %; P33 +1,3 % ease-out (clip); P34 0 %.
- C. **«+3000»** blanco grande x208-506 · y685-794 (41 %×8,5 %, centrado, sobre el pecho): entra **31,448**
  (*más de* 31,30-31,54; *3.000* 31,88 → **0,43 s ANTES del número**): 1er cuadro 17 % px → 94 % → pleno,
  opacidad 240→252 en 2 cuadros, **sube 9 px** (694→685) en 5 cuadros (~210 ms). **Cruza el corte 31,865**
  (hombre → mujer) sin moverse. «alumnos» chico se SUMA debajo (x236-485 · y797-850) a **31,907-31,99**
  (*alumnos* 32,14 → −0,23), sube 7 px en 3 cuadros.
- **POR QUÉ:** el número es la prueba social cuantitativa: se adelanta a la voz para que el ojo lo lea
  cuando el oído llega, y queda fijo mientras cambian las caras = «somos muchos, de todo tipo».

### P35 · 32,449–34,117 · «en Argentina, Latam y España» — LISTA APILADA
- Encuadre: presentadora de pie, fondo blanco. B. 0 %.
- C. **Lista apilada, alineada a la IZQUIERDA, pegada al borde, arriba**: «ARGENTINA» x0-~538 · y146-270 (h124)
  entra **con el corte 32,449** (*Argentina* 32,66 → −0,21) · «LATAM» x4-268 · y287-385 entra **33,075**
  (*Latam* 33,30 → −0,23) · «ESPAÑA» x4-263 · y382-500 entra **33,492** (*España* 33,80 → −0,31). **Entradas
  de golpe (1 cuadro, sin desplazamiento).** Salen juntas con el corte 34,117. Blanco, MAYÚSCULAS condensadas.
- **POR QUÉ:** enumeración geográfica = lista que crece renglón a renglón arriba de la cabeza; se adelanta
  ~0,2-0,3 s a cada palabra.

### P36 · 34,117–37,62 · CTA «Si querés aprender a crear contenido con IA de verdad, dejo el link acá abajo»
- Encuadre: presentadora en selfie más cerca (plano medio corto), cámara en mano.
- B. Movimiento de selfie (+16 % en los primeros 0,75 s y luego oscila 111-118 %), no monótono → no es zoom de edición.
- C. Subtítulo chico por fragmentos, y≈782-890 (61-70 %), centrado, **entra de golpe 0-270 ms ANTES de la voz**:
  34,117 (*Si* 34,20) · 35,035 (*crear contenido* 35,10) · 35,536 (*con IA* 35,72) · 35,994 (*de verdad* 36,26) ·
  36,578 (*dejo el link* 36,78) · 37,204 (*acá abajo* 37,22). 2-3 palabras por cartel.
- **POR QUÉ:** el CTA vuelve a la persona, sin gráficos: cercanía y claridad; sólo subtítulo.

### Sonido (global)
- Voz −18 dBFS RMS media. En los huecos entre palabras hay −22 a −29 dBFS y un pulso regular de ~117 BPM →
  **probable cama musical ~10 dB debajo de la voz** (no confirmado: podría ser ambiente).
- SFX agudos (+17…+32 dB sobre la mediana >4 kHz) en: 3,30 · 3,59 (texto del coro) · **8,54 y 26,15 (flashes)** ·
  11,76 · 12,72 (palabras doradas) · **16,97 · 17,81 · 18,47 (enumeración dorada, +0,12 s del corte)**.
- Graves: ningún golpe (<150 Hz) — no hay «boom» en los cortes.

---

## 3. Catálogo de recursos reutilizables

| # | recurso | momento del guión donde aplica | parámetros medidos | en NUESTRO motor |
|---|---|---|---|---|
| 1 | **Unzoom progresivo lineal en el hook** | hook con pregunta al espectador | 100→90,8 % en 3,25 s (−2,8 %/s), lineal, ancla cara/pecho, del cuadro 0 al corte | **Existe parcial**: `escala_pass.py` (progresiones de escala, deriva ±4 pp/3 s, rampas por palabra). Falta el caso «rampa única de −9 % todo el hook». `fx_pass --apertura` es otra cosa (zoom-out de 4 cuadros) |
| 2 | **Texto del hook que se arma renglón por renglón** (apilado, jerarquía: 2 renglones chicos + remate en MAYÚSCULAS grande) | hook de pregunta larga; la palabra-tema al final | renglón entra ±0,03 s del ataque de su 1ª palabra clave (el 1º a +0,25 s); fade 2-3 cuadros + **sube 8-13 px en ~170 ms**, ease-out; no sale hasta el corte; bloque y 51-69 %, 87 % del ancho | **NO existe** (`subs.py` reemplaza carteles; `texto_pantalla.py` es caja estática; `rotulo_dia.py` es blanco desnudo estático) |
| 3 | **Coro de caras** (una palabra por persona) + **texto disperso que se acumula** y sobrevive a los cortes | «no soy la única», «todos dicen», cualquier frase de prueba social colectiva | 4 planos de 0,29-0,71 s, corte 40-90 ms antes de la palabra; grupos de 1-3 palabras en zig-zag (arriba-izq → arriba-der → medio-izq → medio-der), **pop 2 cuadros escala 85→100 % + fade**, sin salida | **NO existe** el texto acumulativo disperso. Planos: b-roll del banco/generado + `build.py` inserts |
| 4 | **Cascada de cards de comentarios** | «los comentarios», «lo que dice la gente», testimonios | ~8 cards en 2,5 s (una cada 0,33-0,5 s), de arriba hacia abajo alternando lados, **pop desde el centro 20→106→100 % (~170-210 ms + ~125-170 ms de rebote)**, se superponen hasta tapar el 66 % (y la cara), todas salen con el corte; a-roll con zoom-in lento +4,3 %/s | **Parcial**: `pegar_comentario.py` (una captura, sin tapar la cara), `scripts/componer/aplicar_cards_reales.py` / `make_cards_founder.py` (cards sobre el hook). Falta: cascada temporizada por palabra con pop+rebote, y permiso explícito de tapar la cara en este momento (choca con la regla de la casa «la card nunca tapa cara») |
| 5 | **Palabra clave gigante en dos niveles** (lead-in chico sentence-case + keyword MAYÚSCULA condensada) | cada beneficio/atributo/nombre: «un curso de IA», «cosas reales», «y fáciles», «cuida tu bolsillo», «online» | keyword entra **0 a +0,1 s** del ataque (a veces antes, palabra por palabra en 2 palabras); **fade 2-4 cuadros (83-170 ms) + sube 4-22 px (ease-out)**; alto 73-134 px (6-10 % del cuadro); dorado #E09C24 = beneficio, blanco = dato, fantasma = lo negativo; queda hasta el corte o cruza cortes mientras dura la idea | **NO existe** (lo más cercano: `subs.py` `concepts` capitaliza; `karaoke`/`kbold` acentúan la palabra activa en la misma línea) |
| 6 | **Texto DETRÁS del sujeto** | nombre del producto / concepto central sobre b-roll con una figura | el texto se compone entre fondo y máscara; el hueco sigue al sujeto cuadro a cuadro (medido en «UN CURSO DE IA») | **Parcial**: `scripts/componer/matte_pip.py` (máscara rembg de la persona) + regla «recorte persona/fondo sólo donde la caja solapa el alfa». Falta el paso «texto debajo del matte» |
| 7 | **Flash blanco** de 2 cuadros + SFX | cambio de BLOQUE del arco (prueba→producto «Por fin…»; objeciones→características «El curso es…») | 2 cuadros de rampa + **2 cuadros blanco puro (83 ms)** + corte directo; SFX agudo +31 dB en el flash | **NO** tal cual. Análogo: la luz de `fx_pass.py` (leak cálido en cada corte). Un flash blanco puro, sólo en cambios de bloque, sería un tercer tipo (hoy la casa admite SÓLO dos transiciones: decisión de Leandro) |
| 8 | **Punch-in de corte sobre la misma toma** (jump-zoom) | «y lo mejor es que…» → el beneficio | escala 1,00 → **1,21 de golpe** entre dos cuadros, corte 40 ms antes de la palabra | **Existe**: `escala_pass.py` (punch por clip / «escalón = dato nuevo») |
| 9 | **Zoom-out de entrada de plano** (el plano nace ampliado) | al decir el NOMBRE del producto | ~125 % → 100 % en **2 cuadros (83 ms)**, ease-out muy fuerte (0,856 · 0,936) | **Existe**: `apertura_agresiva.py --en <t>` (modo transición; hoy 2,85×→1× en 300 ms: bajar a ~1,25× / 2 cuadros) |
| 10 | **Enumeración: un plano + una palabra dorada + un SFX por ítem**, planos que se acortan | listas de 3 («tus redes, tus clientes, tu marca») | planos 0,83 → 0,67 → 0,63 s; palabra a +0,12-0,17 s del corte; SFX agudo a +0,12 s del corte | **Parcial**: la regla de b-roll «un clip por ítem si enumera» existe; la palabra por ítem y el SFX por ítem no (SFX: `pausa_sfx.py`/`sfx_cama.py` son otro uso) |
| 11 | **Número grande que cruza cortes** + sustantivo que se suma debajo | «somos más de 3.000 alumnos», cualquier cifra de prueba social | entra **0,43 s antes** de la cifra; pop 2 cuadros + sube 9 px (~210 ms); queda fijo sobre 2 caras distintas; «alumnos» chico entra −0,23 s | **Parcial**: `texto_pantalla.py` (con caja) / `rotulo_dia.py` (blanco desnudo, estático). Falta la entrada animada y el segundo nivel |
| 12 | **Lista apilada a la izquierda que crece** | enumeración geográfica o de ítems cortos dicha de corrido | renglones de h98-124, x≈0-540, y146-500; cada uno **de golpe, 0,2-0,3 s antes de su palabra**; salen juntos con el corte | **NO existe** |
| 13 | **Typewriter en buscador** (captura a pantalla completa) | cuando la voz afirma algo verificable («son gratis», «buscalo») | ~6 caracteres/s (1 cada ~4 cuadros), cursor que parpadea, barra en y28-32 %; plano de 0,67 s | **NO existe** como herramienta (se haría con `/hyperframes`/`motion-graphics` y se pega con `scripts/componer/insert_pantalla_completa.py`) |
| 14 | **Grabación de pantalla con scroll rápido** | «te enseña a…», «incluye…» (mostrar el contenido real) | scroll ~890 px/s, plano de ~1 s | **Existe** el pegado: `insert_pantalla_completa.py` (video, cover). El material hay que producirlo |
| 15 | **Palabra «fantasma» que destella al decirse** | lo negativo que se descarta («créditos», «suscripciones carísimas») | grande semitransparente, sube a brillo pleno en ~170 ms con la palabra y vuelve a apagarse en ~250 ms | **NO existe** |
| 16 | **Subtítulo chico por fragmentos** | todo el cuerpo y CTA | 1-3 palabras, de golpe (sin animación), 0-270 ms antes de la voz, y 61-70 % sobre el pecho (en b-roll: arriba y16-20 % o abajo y78-84 % según dónde esté la figura) | **Existe**: `subs.py` (`montserrat2`/`poppins`, `mv` por tramo) |
| 17 | **Corte en la palabra, no en el beat** | todo el video | corte ~40 ms antes del ataque (mediana) | Nuestro motor corta por VAD/palabra (sí); **choca** con la regla `cortes_al_compas.py` (cortes sobre el beat): esta referencia no la sigue |

---

## 4. Lo no confirmado y qué se usó

**No confirmado (y cómo se confirmaría):**
- **Contenido textual exacto de cada subtítulo chico y tipografías**: sólo se vio 1 cuadro por plano en la
  hoja; estimación visual: keyword = sans condensada bold tipo Anton/Bebas/Oswald; lead-in = sans geométrica
  regular/medium tipo Montserrat/Poppins, blanco con sombra. → `leer_frames.py` (Gemini) sobre 1 cuadro por
  plano cuando vuelva la cuota.
- **Entradas de «COSAS REALES», «TUS CLIENTES», «TU MARCA», «CRÉDITOS/CARÍSIMAS/PERMANENTE»**: el fondo
  naranja/rosa/ámbar contamina la máscara de color; tiempos inferidos por el SFX. → máscara por diferencia
  contra el plano limpio (mismo clip sin texto no disponible) o Gemini por ventana.
- **Opacidad de la palabra fantasma** y si existe antes de decirse. → medir el contraste texto/fondo por
  cuadro con la caja exacta (necesita la caja: Gemini o una hoja de 2 cuadros).
- **Si las 4 caras del coro (P2-P5) hacen lipsync** de su palabra (la voz suena continua). → `que_dice`/lipsync o Gemini.
- **Zooms de los b-roll generados** (P9 +9,7 %, P10 −12 %, P28 +10 %): no se puede separar movimiento del clip
  de un zoom de edición sin el material crudo. Los a-roll de pie (P20, P26, P27, P31, P36) son cámara en mano
  (curvas no monótonas) → no son zooms de edición.
- **Zoom del P6 después de 6,05 s** (las cards tapan el fondo): extrapolado ~111 %.
- **Cama musical** (pulso ~117 BPM, −22…−29 dBFS en los huecos): podría ser ambiente. → separar con demucs.
- **SFX por card** en P6 y en el hook: no hay picos claros; si existen son suaves.

**Qué se usó:** Whisper `medium` (1 corrida) · OpenCV ORB + `estimateAffinePartial2D` a fps completo con
franjas de texto enmascaradas · numpy cuadro a cuadro (máscaras blanco/blanco-con-contorno/dorado,
componentes, cuadros nuevos blancos, luminancia de región, texto oscuro) · librosa (niveles, beats, picos
agudos/graves). **Gemini: 0 respuestas útiles** — `inserts_referencia.py` 1 intento (429 cuota diaria
`gemini-3.8-flash`), consulta de video propia 14 intentos en 10 modelos (503 alta demanda / 429 / 404),
ping 9 → todo caído. **Imágenes miradas: 1** (hoja de contacto 1200×1335, 37 celdas, un cuadro por plano),
necesaria para identificar el contenido de los planos sin Gemini.

**Imprevistos para asentar (los registra el hilo principal):**
- `medir_karaoke_ref.py` en un video de cortes rápidos + texto grande: la ROI automática da el cuadro entero
  (x0-719 · y0-1280) y todo el informe sale inútil → pasar `--roi` a mano. Además deja un caché
  `Downloads/videomm.words.json` al lado del video.
- Gemini gratis: `gemini-flash-latest` = `gemini-3.8-flash` (cuota 20/día); `gemini-2.5-*` dan 404 para esta
  clave; en picos todos dan 503 a la vez → sin Gemini, la hoja de contacto es el único camino para el contenido.
- ORB sobre el cuadro entero para medir zoom miente cuando hay texto estático grande (el texto «ancla» la
  escala a 1,0): enmascarar las franjas de texto; y en clips con cámara en mano la curva no es monótona (criterio
  para descartar «zoom de edición»).
- El hook del Bash bloquea `>` a archivos aun en el scratchpad: los scripts de medición tienen que escribir su
  propia salida.

## Posición por palabra (medida)

> Agregado 28-09 · 48 renglones/carteles · 98 palabras · todo en números (numpy sobre cuadros crudos, sin mirar
> imágenes ni usar Gemini). Cajas en px sobre 720×1280; «aparece» = primer cuadro con ≥50 % de los píxeles de
> la palabra (medido en su propia caja, cuadro a cuadro); «dicha» = inicio de la palabra de Whisper
> (`videomm.words.json`); delta = aparece − dicha (negativo = el texto se adelanta a la voz).
> Cuatro carteles que el informe de arriba no tenía salieron al medir: «es que» (P20), «porque» (P22),
> «Se actualiza» y «SIN COSTO» (P31). Algunas cajas corrigen las de arriba: ONLINE x218-498, TU BOLSILLO un
> solo renglón a lo ancho (TU x50-170 · BOLSILLO x209-663, y624-744, debajo de CUIDA), «Olvidate de pagar» /
> «o suscripciones» en y≈710-766 (no en 820-882) y CRÉDITOS / CARÍSIMAS / PERMANENTE en y≈770-877.

**Patrón:**
- **El renglón entra ENTERO**, todas sus palabras en el mismo cuadro (±1-2 cuadros = el fade), en 46 de 48.
  Sólo hay **dos palabra por palabra**: «MODO» → «MÁQUINA» (+4 cuadros, 167 ms) y «El» → «curso es» (+6
  cuadros, 250 ms). Además «CUIDA» → «TU BOLSILLO» son dos renglones que entran por separado (+8 cuadros).
  La lista geográfica (ARGENTINA/LATAM/ESPAÑA) y «+3000» → «alumnos» crecen renglón por renglón.
- **El ancla es la PRIMERA palabra**: delta de la 1ª palabra de cada renglón, mediana **+0,02 s** (entre −0,47
  y +0,37). Por eso, dentro del renglón, cada palabra que sigue se ve ANTES de que se diga: la mediana de todas
  las palabras es **−0,09 s** y la última de un renglón largo llega a −0,4/−0,55 s (IA?, pagar, link).
- Excepciones que se adelantan a propósito: «+3000» (−0,47 s), la lista (−0,21/−0,22/−0,31) y la mayoría de
  los carteles del CTA (−0,1/−0,3 s de la 1ª palabra). Las palabras grandes que «se encienden» (CRÉDITOS,
  CARÍSIMAS, PERMANENTE) van **después** de la voz: +0,08/+0,11/+0,20 s.
- Los carteles chicos que entran con el corte («Y lo mejor», «porque», «de las herramientas», «Se actualiza»,
  «ARGENTINA») quedan de −0,05 a −0,21 s antes de su 1ª palabra: el corte manda y la voz llega después.

**P1 · «¿Por qué tanta gente» (chico)** — máscara: white · dif. vs 0,000 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| ¿Por | x116-215 · y666-711 | 23,0 · 53,8 | 0,209 | 0,00 · *¿Por* | +0,21 |
| qué | x226-318 · y662-717 | 37,8 · 53,9 | 0,209 | 0,28 · *qué* | −0,07 |
| tanta | x328-454 · y667-704 | 54,3 · 53,6 | 0,209 | 0,44 · *tanta* | −0,23 |
| gente | x466-590 · y667-718 | 73,3 · 54,1 | 0,209 | 0,72 · *gente* | −0,51 |

**P1 · «está haciendo» (chico)** — máscara: white · dif. vs 1,200 — entra: **entero (±1 cuadro de fade)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| está | x192-292 · y732-773 | 33,6 · 58,8 | 1,251 | 1,00 · *está* | +0,25 |
| haciendo | x306-528 · y732-773 | 57,9 · 58,8 | 1,293 | 1,22 · *haciendo* | +0,07 |

**P1 · «ESTE CURSO DE IA?» (grande)** — máscara: white · dif. vs 1,550 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| ESTE | x67-214 · y800-875 | 19,5 · 65,4 | 1,627 | 1,40 · *este* | +0,23 |
| CURSO | x237-436 · y800-875 | 46,7 · 65,4 | 1,627 | 1,66 · *curso* | −0,03 |
| DE | x461-535 · y801-874 | 69,2 · 65,4 | 1,627 | 2,00 · *de* | −0,37 |
| IA? | x559-650 · y800-874 | 84,0 · 65,4 | 1,627 | 2,18 · *inteligencia* | −0,55 |

**P2 · «Y YO» (coro)** — máscara: white · dif. vs 3,295 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Y | x70-104 · y225-285 | 12,1 · 19,9 | 3,420 | 3,34 · *Y* | +0,08 |
| YO | x128-198 · y224-285 | 22,6 · 19,9 | 3,420 | 3,52 · *yo* | −0,10 |

**P3 · «NO SOY» (coro)** — máscara: white · dif. vs 3,587 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| NO | x502-535 · y283-355 | 72,0 · 24,9 | 3,712 | 3,74 · *no* | −0,03 |
| SOY | x556-668 · y283-355 | 85,0 · 24,9 | 3,712 | 3,88 · *soy* | −0,17 |

**P4 · «LA ÚNICA» (coro)** — máscara: white · dif. vs 3,879 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| LA | x63-132 · y631-701 | 13,5 · 52,0 | 4,004 | 3,98 · *la* | +0,02 |
| ÚNICA | x153-328 · y615-702 | 33,4 · 51,4 | 4,004 | 4,12 · *única* | −0,12 |

**P5 · «QUE LO DICE» (coro)** — máscara: white · dif. vs 4,213 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| QUE | x313-423 · y788-865 | 51,1 · 64,6 | 4,338 | 4,36 · *que* | −0,02 |
| LO | x446-512 · y788-860 | 66,5 · 64,4 | 4,338 | 4,50 · *lo* | −0,16 |
| DICE | x536-664 · y788-860 | 83,3 · 64,4 | 4,338 | 4,72 · *dice* | −0,38 |

**P7 · «Todos repiten» (chico)** — máscara: white · dif. vs 7,500 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Todos | x202-344 · y711-751 | 37,9 · 57,1 | 7,716 | 7,60 · *todos* | +0,12 |
| repiten | x358-518 · y710-764 | 60,8 · 57,6 | 7,716 | 7,70 · *repiten* | +0,02 |

**P7 · «LO MISMO» (grande)** — máscara: white · dif. vs 7,500 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| LO | x167-255 · y779-875 | 29,3 · 64,6 | 8,008 | 8,06 · *lo* | −0,05 |
| MISMO | x287-549 · y779-875 | 58,1 · 64,6 | 8,008 | 8,28 · *mismo* | −0,27 |

**P8 · «Por fin» (chico)** — máscara: white · dif. vs 8,620 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Por | x292-365 · y209-246 | 45,6 · 17,8 | 8,759 | 8,60 · *Por* | +0,16 |
| fin | x375-428 · y206-246 | 55,8 · 17,7 | 8,759 | 8,80 · *fin* | −0,04 |

**P9–P10 · «UN CURSO DE IA» (dorado, detrás del sujeto)** — máscara: gold HSV · unión de 5 cuadros 9,45-10,15 — entra: **entero (±1 cuadro de fade)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| UN | x130-206 · y270-340 | 23,3 · 23,8 | 9,384 | 9,26 · *un* | +0,12 |
| CURSO | x230-418 · y268-340 | 45,0 · 23,8 | 9,384 | 9,28 · *curso* | +0,10 |
| DE | x442-512 · y270-340 | 66,2 · 23,8 | 9,426 | 9,64 · *de* | −0,21 |
| IA | x534-588 · y270-340 | 77,9 · 23,8 | 9,384 | 9,76 · *inteligencia* | −0,38 |

**P11 · «Que te enseña» (chico, arriba)** — máscara: white sin dif. — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Que | x190-288 · y209-253 | 33,2 · 18,0 | 11,470 | 11,10 · *que* | +0,37 |
| te | x297-320 · y210-246 | 42,8 · 17,8 | 11,470 | 11,32 · *te* | +0,15 |
| enseña | x?-529 (sólo se ve x455-529) · y208-246 | — | 11,470 | 11,62 · *enseña* | −0,15 |

**P12 · «COSAS REALES» (dorado) ✅ confirmada en el reintento** — máscara: gold HSV (h 28-48°, s>0,55, v>0,6) · dif. vs 11,770 — entra: **entero (±1 cuadro de fade)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| COSAS | x146-332 · y268-340 | 33,2 · 23,8 | 11,970 | 11,82 · *cosas* | +0,15 |
| REALES | x354-574 · y266-341 | 64,4 · 23,7 | 12,012 | 12,24 · *reales* | −0,23 |

**P13 · «Y FÁCILES» (dorado)** — máscara: gold · dif. vs 12,730 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Y | x332-368 · y208-278 | 48,6 · 19,0 | 13,013 | 12,80 · *y* | +0,21 |
| FÁCILES | x390-620 · y192-278 | 70,1 · 18,4 | 13,013 | 12,98 · *fáciles* | +0,03 |

**P14 · «MODO MÁQUINA» (dorado)** — máscara: gold · dif. vs 13,800 — entra: **PALABRA POR PALABRA (14,139 / 14,306)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| MODO | x66-288 · y184-280 | 24,6 · 18,1 | 14,139 | 14,12 · *Modo* | +0,02 |
| MÁQUINA | x308-668 · y234-352 | 67,8 · 22,9 | 14,306 | 14,52 · *Máquina* | −0,21 |

(MÁQUINA está 50 px más abajo que MODO: composición escalonada, no un solo renglón.)

**P17 · «PARA TUS REDES» (dorado)** — máscara: gold · dif. vs 16,870 — entra: **entero (±1 cuadro de fade)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| PARA | x156-280 · y610-670 | 30,3 · 50,0 | 17,059 | 16,82 · *para* | +0,24 |
| TUS | x297-389 · y610-670 | 47,6 · 50,0 | 17,017 | 17,12 · *que* (Whisper oyó mal) | −0,10 |
| REDES | x408-562 · y610-670 | 67,4 · 50,0 | 17,017 | 17,28 · *revés* (Whisper oyó mal) | −0,26 |

**P18 · «TUS CLIENTES» (dorado) ✅ confirmada en el reintento** — máscara: gold HSV · dif. vs 17,700 — entra: **entero (±2 cuadros de fade)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| TUS | x190-280 · y610-670 | 32,6 · 50,0 | 17,893 | 17,72 · *tus* | +0,17 |
| CLIENTES | x298-528 · y610-670 | 57,4 · 50,0 | 17,976 | 17,88 · *clientes* | +0,10 |

**P19 · «TU MARCA» (dorado) ✅ confirmada en el reintento** — máscara: gold HSV · dif. vs 18,370 — entra: **entero (±1 cuadro de fade)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| TU | x232-292 · y610-670 | 36,4 · 50,0 | 18,518 | 18,60 · *tu* | −0,08 |
| MARCA | x312-484 · y610-670 | 55,3 · 50,0 | 18,477 | 18,70 · *marca* | −0,22 |

**P20 · «Y lo mejor» (chico, cartel 1)** — máscara: white sin dif. — entra: **entero, con el corte**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Y | x275-296 · y846-873 | 39,7 · 67,1 | 18,977 | 19,12 · *Y* | −0,14 |
| lo | x305-334 · y844-873 | 44,4 · 67,1 | 18,977 | 19,22 · *lo* | −0,24 |
| mejor | x343-446 · y843-883 | 54,8 · 67,4 | 18,977 | 19,34 · *mejor* | −0,36 |

**P20 · «es que» (chico, cartel 2) — NUEVO** — máscara: white · dif. vs 18,980 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| es | x302-341 · y851-873 | 44,7 · 67,3 | 19,603 | 19,68 · *es* | −0,08 |
| que | x350-414 · y851-884 | 53,1 · 67,8 | 19,603 | 19,84 · *que* | −0,24 |

**P21 · «CUIDA» (dorado, renglón 1)** — máscara: gold · dif. vs 20,030 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| CUIDA | x214-503 · y480-600 | 49,8 · 42,2 | 20,145 | 20,06 · *cuida* | +0,09 |

**P21 · «TU BOLSILLO» (dorado, renglón 2)** — máscara: gold · dif. vs 20,030 — entra: **entero, 8 cuadros después de CUIDA**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| TU | x50-170 · y624-743 | 15,3 · 53,4 | 20,479 | 20,38 · *tu* | +0,10 |
| BOLSILLO | x209-663 · y624-744 | 60,6 · 53,4 | 20,479 | 20,62 · *bolsillo* | −0,14 |

**P22 · «porque» (chico, cartel 1) — NUEVO** — máscara: white sin dif. — entra: **palabra sola, con el corte**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| porque | x277-424 · y851-902 | 48,7 · 68,5 | 20,896 | 21,08 · *porque* | −0,18 |

**P22 · «la mayoría» (chico, cartel 2)** — máscara: white · dif. vs 21,100 — entra: **entero** (renglón x266-454 · y843-907)

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| la | no separable (ver pie) | — | 21,313 | 21,30 · *la* | +0,01 |
| mayoría | no separable (ver pie) | — | 21,313 | 21,56 · *mayoría* | −0,25 |

**P23–P24 · «de las herramientas» (chico)** — máscara: white sin dif. — entra: **entero, con el corte**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| de | x184-229 · y844-873 | 28,7 · 67,1 | 21,855 | 21,90 · *de* | −0,04 |
| las | x239-287 · y844-873 | 36,5 · 67,1 | 21,855 | 22,06 · *las* | −0,20 |
| herramientas | x297-536 · y843-873 | 57,8 · 67,0 | 21,855 | 22,20 · *herramientas* | −0,34 |

**P26 · «Olvidate de pagar» (chico)** — máscara: white · dif. vs 23,500 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Olvidate | x149-344 · y710-752 | 34,2 · 57,1 | 23,732 | 23,60 · *Olvídate* | +0,13 |
| de | x355-416 · y711-751 | 53,5 · 57,1 | 23,732 | 23,92 · *de* | −0,19 |
| pagar | x429-573 · y721-765 | 69,6 · 58,0 | 23,732 | 24,14 · *pagar* | −0,41 |

**P26 · «CRÉDITOS» (grande, pasa a blanco pleno)** — máscara: white · dif. vs 24,200 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| CRÉDITOS | x170-546 · y770-875 | 49,7 · 64,3 | 24,441 | 24,36 · *créditos* | +0,08 |

**P27 · «o suscripciones» (chico)** — máscara: white · dif. vs 24,200 — entra: **entero** (corte 24,900; de 24,900 a 25,108 no hay texto)

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| o | x182-210 · y723-753 | 27,2 · 57,7 | 25,150 | 24,88 · *o* | +0,27 |
| suscripciones | x221-541 · y712-766 | 52,9 · 57,7 | 25,150 | 25,10 · *suscripciones* | +0,05 |

**P27 · «CARÍSIMAS» (grande, pasa a blanco pleno)** — máscara: white · dif. vs 25,450 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| CARÍSIMAS | x145-571 · y770-877 | 49,7 · 64,3 | 25,692 | 25,58 · *carísimas* | +0,11 |

**P28–P29 · «El curso es» (chico)** — máscara: white sin dif. (caja medida en P29, 26,90) — entra: **PALABRA POR PALABRA (26,151 / 26,401)**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| El | x243-273 · y711-751 | 35,8 · 57,1 | 26,151 | 26,06 · *El* | +0,09 |
| curso | x286-416 · y721-751 | 48,8 · 57,5 | 26,401 | 26,36 · *curso* | +0,04 |
| es | x427-480 · y721-751 | 63,0 · 57,5 | 26,401 | 26,66 · *es* | −0,26 |

**P29 · «ONLINE» (grande)** — máscara: white · dif. vs 26,830 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| ONLINE | x218-498 · y779-875 | 49,7 · 64,6 | 26,985 | 26,98 · *online* | +0,00 |

**P30 · «con acceso» (chico)** — máscara: white · dif. vs 27,450 — entra: **entero**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| con | x225-312 · y721-751 | 37,3 · 57,5 | 27,694 | 27,58 · *con* | +0,11 |
| acceso | x324-496 · y721-751 | 56,9 · 57,5 | 27,694 | 27,72 · *acceso* | −0,03 |

**P30 · «PERMANENTE» (grande, pasa a blanco pleno)** — máscara: white · dif. vs 28,000 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| PERMANENTE | x94-623 · y781-874 | 49,8 · 64,6 | 28,195 | 28,00 · *permanente* | +0,20 |

**P31 · «Se actualiza» (chico, cartel 1) — NUEVO** — máscara: white · dif. vs 29,400 (cuadro posterior) — entra: **entero, con el corte**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| Se | x255-297 · y845-873 | 38,3 · 67,1 | 28,654 | 28,72 · *Se* | −0,07 |
| actualiza | x305-464 · y843-873 | 53,4 · 67,0 | 28,654 | 28,82 · *actualiza* | −0,17 |

**P31 · «constantemente» (chico, cartel 2)** — máscara: white · dif. vs 28,900 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| constantemente | x212-508 · y846-873 | 50,0 · 67,1 | 29,154 | 29,28 · *constantemente* | −0,13 |

**P31 · «SIN COSTO» (grande) — NUEVO** — máscara: white · dif. vs 29,600 — entra: **entero** (sale ~30,78)

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| SIN | x156-279 · y779-875 | 30,2 · 64,6 | 30,280 | 30,16 · *sin* | +0,12 |
| COSTO | x311-557 · y779-875 | 60,3 · 64,6 | 30,280 | 30,48 · *costo* | −0,20 |

**P32–P34 · «+3000» (grande)** — máscara: white · dif. vs 31,000 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| +3000 | x228-486 · y691-787 | 49,6 · 57,7 | 31,406 | 31,88 · *3.000* | −0,47 |

**P34 · «alumnos» (chico)** — máscara: white · dif. vs 31,870 — entra: **palabra sola**

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| alumnos | x256-466 · y795-840 | 50,1 · 63,9 | 31,949 | 32,14 · *alumnos* | −0,19 |

**P35 · lista «ARGENTINA / LATAM / ESPAÑA»** — una palabra por renglón; ARGENTINA white sin dif. (entra con el corte), LATAM dif. vs 33,000, ESPAÑA dif. vs 33,400

| palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|
| ARGENTINA | x20-434 · y153-263 | 31,5 · 16,2 | 32,449 | 32,66 · *Argentina* | −0,21 |
| LATAM | x23-248 · y294-378 | 18,8 · 26,2 | 33,075 | 33,30 · *Latam* | −0,22 |
| ESPAÑA | x23-243 · y389-493 | 18,5 · 34,5 | 33,492 | 33,80 · *España* | −0,31 |

**P36 · CTA, 7 carteles** (no 6: hay uno de «aprender» solo) — máscara: white (min>215), cada cartel diferenciado contra el anterior — cada cartel entra **entero**

| cartel | palabra | caja x0-x1 · y0-y1 | centro % (x, y) | aparece (s) | dicha (s) · Whisper | delta (s) |
|---|---|---|---|---|---|---|
| 1 | Si | x?-308 (mezclada) | — | 34,117 | 34,20 · *Si* | −0,08 |
| 1 | querés | x318-439 · y842-883 | 52,6 · 67,4 | 34,117 | 34,32 · *querés* | −0,20 |
| 2 | aprender | x278-443 · y844-884 | 50,1 · 67,5 | 34,493 | 34,60 · *aprender* | −0,11 |
| 3 | a | x205-227 · y851-873 | 30,0 · 67,3 | 35,035 | 34,92 · *a* | +0,11 |
| 3 | crear | x237-322 · y843-873 | 38,8 · 67,0 | 35,035 | 35,10 · *crear* | −0,07 |
| 3 | contenido | x337-515 · y843-873 | 59,2 · 67,0 | 35,035 | 35,26 · *contenido* | −0,23 |
| 4 | con | x307-372 · y851-873 | 47,2 · 67,3 | 35,535 | 35,72 · *con* | −0,19 |
| 4 | IA | x383-413 · y846-873 | 55,3 · 67,1 | 35,535 | 35,92 · *IA* | −0,39 |
| 5 | de | x?-315 (mezclada) | — | 35,994 | 36,26 · *de* | −0,27 |
| 5 | verdad | x323-449 · y844-873 | 53,6 · 67,1 | 35,994 | 36,26 · *verdad* | −0,27 |
| 6 | dejo | x?-367 (mezclada) | — | 36,578 | 36,78 · *dejo* | −0,20 |
| 6 | el | x382-407 · y844-873 | 54,8 · 67,1 | 36,578 | 36,96 · *el* | −0,38 |
| 6 | link | x418-475 · y843-873 | 62,0 · 67,0 | 36,578 | 37,06 · *link* | −0,48 |
| 7 | acá | x?-299 (mezclada) | — | 37,204 | 37,22 · *acá* | −0,02 |
| 7 | abajo | x317-449 · y842-883 | 53,2 · 67,4 | 37,204 | 37,44 · *abajo* | −0,24 |

### Método, umbrales y lo no confirmado
- **Cuadros:** una sola pasada de `ffmpeg -f rawvideo -pix_fmt rgb24` sobre el video; cuadro n = n/23,976 s.
- **Máscaras:** blanco = min(RGB)>200 y (max−min)<45 (CTA: >215 y <30); dorado = HSV tono 28-48°, saturación
  >0,55, valor >0,6 (en COSAS REALES se probó también sólo tono 33-44°, s>0,7, sin diferencia: mismas cajas ±2 px,
  aparición ±2 cuadros). Diferencia contra un cuadro de la MISMA toma sin ese texto: max|ΔRGB|>40 (antes de que
  entre o, si entra con el corte, un cuadro posterior en que ya cambió de cartel; «de aplicar» con >25).
- **Palabras:** proyección vertical de la máscara (columna con ≥2 px) → tramos de tinta → huecos. Hueco de
  palabra > 0,2 × alto del renglón; con la cantidad de palabras del texto como control, cuando no coincidía el
  umbral se puso entre el hueco n−1 y el n (de mayor a menor). Se tuvo que ajustar en: «¿Por qué tanta gente»
  (huecos 12/11/10 px contra 0,2×56 = 11,2), «MODO MÁQUINA» (20 contra 33,6), «El curso es», «Se actualiza» y
  los carteles del CTA (letra chica: huecos de palabra 8-15 px contra 2-5 entre letras). «TU BOLSILLO»: los
  huecos no separan (TU-B 39 px en un tramo con letras separadas 7-13); se separó por conteo de glifos (T, U |
  B-O-L-S-I-L-L-O).
- **Aparición:** fracción de los píxeles de máscara en la caja de la palabra (ensanchada 5 px arriba y 30 abajo,
  por la subida de 8-22 px de la animación) respecto del cuadro pleno; primer cuadro ≥50 %.
- **No confirmado:**
  - **«de aplicar» (P13)**: fondo blanco de estudio; la diferencia deja sólo ~340 px sueltos en x235-482 ·
    y768-806, sin palabras separables. Caja y tiempo: no confirmados.
  - **«contenido con IA» (P16)**: entra con el corte y dura toda la toma, así que no hay cuadro de referencia;
    el blanco estático (intersección de 6 cuadros) da manchas en x28-254 y x555-627 (el auto/la zapatilla),
    no 3 palabras. No confirmado.
  - **«Que te enseña» (P11)**: entre x321 y x454 no hay píxeles de texto en ningún cuadro de la toma. Lo más
    probable es que la tenista tape «ense-» (el mismo efecto «detrás del sujeto» que en UN CURSO DE IA), pero
    no está verificado. De «enseña» sólo se ve x455-529.
  - **«CURSO» (P9–P10)**: la caja x230-418 es la de la palabra entera, pero x320-370 queda tapado en los 5
    cuadros de la unión.
  - **«la mayoría» (P22)**: el renglón mide x266-454 · y843-907, pero el hueco la/mayoría no aparece (≤2 px):
    la interfaz de la laptop que está detrás mete blancos. Palabras no separables.
  - **CTA**: en cada cartel hay una mancha blanca de ~55×45 px en x≈230-315 · y≈795-843, más alta que las
    mayúsculas del subtítulo, que en C2 y C4 forma una fila aparte, encima. Casi seguro son los dientes o la
    cara de la presentadora en la selfie cercana, no texto. Por eso la 1ª palabra de los carteles 1, 5, 6 y 7
    («Si», «de», «dejo», «acá») queda mezclada: se da sólo su borde derecho. Los textos de los carteles salen
    de la cantidad de palabras medida más la voz, no de leerlos.
  - **Palabras «fantasma» (CRÉDITOS/CARÍSIMAS/PERMANENTE)**: lo que se midió es el paso a BLANCO PLENO
    (máscara blanca estricta), que ocurre +0,08/+0,11/+0,20 s después de la voz y sigue hasta el corte o
    hasta el cartel siguiente. Si antes hay una versión semitransparente en y≈880-1000, como dice §P26,
    no se pudo aislar: la diferencia de luminancia contra el inicio de la toma se contamina con la
    gesticulación.
  - Las 3 doradas del reintento (**COSAS REALES, TUS CLIENTES, TU MARCA**) salieron por tono HSV + diferencia,
    con cajas del ancho esperado y en la misma franja y610-670 de PARA TUS REDES (las dos del P18-P19).
