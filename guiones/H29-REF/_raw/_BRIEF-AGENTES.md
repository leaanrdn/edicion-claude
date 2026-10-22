# Brief H29 (H29, «RENOVADA 8») — prompts de B-ROLL plano a plano (16-10)

[TAREA: OTRA · H29 b-roll] Sos un agente Sonnet. Escribís los PROMPTS DE B-ROLL de piezas del doc de producción de H29 (Mentra Labs: gotero sublingual para el pitido/zumbido en el oído). Las 7 piezas RÉPLICAN videos de **Meno** (cápsulas para la menopausia: panza, hinchazón, sofocos) pasados a Mentra por el cliente: el texto de cada pieza es suyo, VERBATIM (no se toca ni se critica).

## Primero leé (en este orden)
1. `guiones/R74/_raw/_BRIEF-AGENTES-PLANOS.md` — FORMATO de `broll-cK.json` y TODAS las reglas del gate (imagen ≤ 40 palabras, «argentina», no text, Veo abre con la cámara, pipeta no entra a la boca, mecanismo → render 3d, producto ≠ Mentra → «pote», etc.). Valen tal cual, con las DIFERENCIAS de abajo.
2. `guiones/H29-REF/_raw/partir-md.md` — SOLO la(s) sección(es) `## K ·` de tus piezas: las etiquetas `[…]` son las de nuestros bloques (el `para` de cada b-roll = `cK [<ETIQUETA EXACTA>]`).
3. `reglas/PROMPTS-E-IMAGENES.md` líneas 401-533 («Análisis de la referencia → lo que llega a CADA prompt», «CÓMO SE NOMBRA») y 606-646 (b-roll sin texto en pantalla; el LUGAR y el ENFOQUE salen de la referencia; límite: no se copia el mundo del producto ajeno, gana la comunicación de Mentra).

## Fuentes (NO se miran frames: Claude no analiza video — Leandro 03-10)
- `C:\Users\user\Downloads\H29-REF\_referencias\_analisis\<ref>.json` → `planos[]` (t0, t1, quien, composicion, tipo_imagen, desc, frase), `overlays`, `transiciones`. Tabla corta: `<ref>.md`. Transcript con palabras: `…\_referencias\edit\transcripts\<ref>.json`. Lo que dice la ref en cada plano está en `frase` del .md; nuestro texto es «frase por frase» el mismo adaptado: ubicá cada plano en la frase NUESTRA equivalente.
- El número de plano = su orden 1-based en `planos[]` (el gate lee «<ref> plano N: de a a b»).
- Algo DUDOSO que cambia el prompt (lista «DUDOSOS» del .md) → un cuadro: `ffmpeg -v error -y -ss <t> -i <ref>.mp4 -frames:v 1 -vf scale=540:-1 <scratchpad>\x.jpg` y `python scripts/verificar/leer_frames.py x.jpg --pregunta "…"` (UN cuadro por llamada; si Gemini falla `--modelo gemma-4-26b-a4b-it`). Nunca abrir el cuadro con Read.
- NO uses GPU (hay otro proceso con Whisper).

## Pieza ↔ referencia
c1=b23 · c2=b37 · c3=b24 · c4=b29 · c5=b41 · c6=b36 · c7=b40. TODAS: mujer argentina (la ref es mujer); el avatar que HABLA es nuestro a-roll (sus planos = PLANO FUERA, sin entrada).

## Avatares (medidos en un cuadro de la ref; úsalos para «MISMA MUJER DEL A-ROLL» y para describir a la hablante en `aroll-cK.md`)
- c1 b23: ~48, pelo castaño con canas a los hombros, suéter beige, sentada a la mesa de madera de un comedor/cocina (heladera con imanes, planta, ventana), mira a cámara; sostiene DOS envases (genérico blanco + el producto) desde el plano 1. Tripode/frontal.
- c2 b37: ~45, pelo castaño claro lacio, suéter gris claro/beige, comedor con heladera plateada y planta, apoyada en la mesa, mano sobre una caja de cartón; selfie plano medio corto.
- c3 b24: ~47, castaño oscuro con canas sutiles, remera verde oscura, de pie frente a pared lisa gris-beige, manos vacías (en el plano 24 y 27 sostiene el frasco). Hablante sólo 22 % del tiempo: el resto es VO sobre b-roll.
- c4 b29: ~45, castaño medio, camisa celeste, de pie en un patio/balcón (pared de ladrillo blanca, piso terracota, macetas), sostiene el frasco desde el plano 1.
- c5 b41: ~45, rubia lisa bob, top deportivo negro, de pie en un dormitorio (cama, cuadro, lámpara de mimbre), manos vacías; con el frasco desde el plano 10 (21,8 s). Hablante 33 %.
- c6 b36: ~45, castaño oscuro a los hombros, sweater beige y jeans, de pie en una cocina (ventana a la izquierda, mesada con mate y termo, repisa con fotos), con el frasco desde el plano 1.
- c7 b40: ~46, castaño con mechas claras, suéter beige, sentada a una mesa de madera en cocina-comedor (lámparas colgantes negras, ventanal, heladera gris), una caja de cartón sobre la mesa; el frasco desde el plano 6 (12,6 s).

## DIFERENCIAS con el brief R74
- Las refs NO son de otra categoría rara: el mundo es el mismo (mujer en casa, producto en la mano). Lo que cambia es el CONTENIDO: Meno (menopausia, panza, hinchazón, jeans que no cierran, sofocos, balanza, grasa, hormonas, cápsulas) → Mentra (pitido/zumbido en el oído, dormir, charlas que no se siguen, mal humor, café, ruido blanco, despertarse de madrugada, circulación al oído). El docx de cada pieza (`…\_referencias\MENTRA – RENOVADA 8 · winners de Meno pasados a Mentra (réplica fiel).docx.md`, sección `## GUION bNN`, párrafo «🧾 Qué comunica / edición») cuenta qué b-roll quería el cliente: usalo para ENTENDER qué escena pasa a qué, pero **la estructura visual (orden, estilo, duración, encuadre, cantidad de planos) la manda la referencia**.
- El docx dice «Sin B-roll IA / B-roll real»: Leandro (10-10) dijo «eso no le des bola». NO restringe: todo plano lleva prompt (Nanobanana + Veo).
- Un plano de la ref que muestra cápsulas / pote de Meno / caja de Meno → frasco de gotero Mentra (si es la caja: «caja de cartón del frasco de gotero Mentra» sin describir diseño, con Mentra en cuadro = SIN «no text.»). Cápsulas de farmacia / competencia → «pote»/«cápsulas en blíster», sin marca.
- Planos de panza / jeans / balanza / sofocos / abdomen: NO se copian literal; se adapta a la ESCENA equivalente del pitido (misma persona-tipo, mismo encuadre y estilo: de perfil, plano medio, de frente, espejo…) mostrando el dolor del texto nuestro en ese punto (ej.: «mujer de perfil en la cama, despierta, se toca el oído, no mira a cámara, cansada»; «mesa de comida donde una mujer se pierde en la charla, mal humor»; «parlante de ruido blanco en la mesita de luz»). Antes/después de b41: el «antes» = pitido (cansada, ruido blanco, se pierde la charla); el «después» = tranquila leyendo en un living silencioso, durmiendo bien. Siempre puertas adentro; la noche vale si el plano la pide (con luz en la cara); nada de calle.
- Montaje de alimentos/ingredientes de la ref (leche, maníes, banana, almendras, maca, reishi, palta; b37 planos 12-17, 21 y b40 planos 14-19) → ráfaga de nuestros activos en el orden del texto «melisa, ginkgo, vitamina B6, B9, B12, vitamina C y selenio»: hojas reales de melisa y de ginkgo; B6/B9/B12/C/selenio como alimento real (banana/palta, legumbres, huevo, naranja, nueces de Brasil) — una entrada por plano de la ref, cada una ≤ 1 s en la ref (nota «ráfaga»); nunca el 3D dorado para hojas reales.
- Render 3d de la ref (torrente sanguíneo, órganos, anatomía muscular, grasa, escaneo del cuerpo) → render 3d del OÍDO con la circulación que le llega / poca sangre / ondas rojas del zumbido, según lo que diga NUESTRA frase (palabras de mecanismo ⇒ «render 3d» en el prompt).
- Pantalla de computadora con Facebook (b40 plano 2) → «Close-up de pantalla de celular con un grupo de Facebook, mensajes de mujeres recomendando» SIN texto legible pedido (no pedir texto); en la nota: «el texto de la pantalla se pone en edición».
- Planos de góndola/estantería de farmacia, depósito, pedestal lila, podio, lavanda: son producto de la ref → frasco de gotero Mentra en el mismo tipo de escena (estantería, mesa iluminada, podio) — el lugar y el estilo de la ref manda. Cada uno diferente de los otros de la pieza (lugar/encuadre/acción).
- Endcard: sólo b23 (c1) tiene placa final (plano 25, 82,1-82,7 s, pantalla negra): entrada con `"nanobanana": "ENDCARD RECICLADA (no se genera)"`, `"veo": ""`. Las demás refs no tienen.
- Planos de la ref donde habla la hablante = nuestro a-roll (sin entrada). Los b-roll que cubren la voz de la hablante (quien=broll) → entrada cada uno. Si dos planos consecutivos del mismo sujeto son <1,5 s, pueden ser UN clip («planos 7, 8, 9 (de a a b)», sin «a-b s»).
- Si la ref tiene el mismo gesto de manos que el a-roll (no es un plano aparte) no va.
- Producto Mentra en un b-roll con persona: «Close-up …, el frasco llena medio cuadro».
- Nombre de ids: `cK-PNN-NOMBRE`. Cuidá que dos prompts de la pieza no queden casi idénticos (lugar, encuadre y acción distintos).

## Qué entregás por pieza (en `guiones/H29-REF/_raw/`)
1. `broll-cK.json` (lista JSON, UTF-8; escribilo con Write, nunca por shell).
2. `aroll-cK.md` (≤ 30 líneas): lista de planos que son nuestro a-roll («PLANO FUERA: bNN plano N, M — es nuestro a-roll»), cambios de lugar/ropa de la hablante, carteles/stickers/textos de edición de la ref (texto, posición, t), transiciones (secas / luz / zoom / disolvencia con sus t), endcard, DUDOSOS y cómo los resolviste.
3. Informe final ≤ 12 líneas: cantidad de entradas por pieza, imprevistos, dudas. No hables de reglas que no rompiste.

## Antes de terminar: validá cada JSON
`python -c "import json;d=json.load(open(r'guiones/H29-REF/_raw/broll-cK.json',encoding='utf8'));print(len(d))"` y revisá a mano: cada Nanobanana ≤ 40 palabras de descripción y cierra `no text.` (salvo Mentra en cuadro); cada Veo abre con la cámara y cierra `No dialogue.`; ninguna palabra «latina»; ningún texto en pantalla pedido; `nota` empieza `bNN plano N · a-b s · …`. No toques ningún otro archivo.
