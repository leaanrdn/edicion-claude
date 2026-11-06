> ⛔ VENCIDO (06-11): NO usar de plantilla. Brief vigente: `guiones/REPLICAS-LEAN/_BRIEF-AGENTES-PLANOS.md` (b-roll por FUNCIÓN 03-11, nunca «Static camera» 31-10, noche vale 08-10, sin canas 03-11, «ugc, iphone shot.» 03-11).

# Brief común — prompts plano a plano de R74 + R75 (réplicas, 07-10)

Sos un agente que escribe los PROMPTS DE B-ROLL de piezas de un doc de producción (Mentra Labs: gotero
sublingual para el pitido/zumbido en el oído). Cada pieza RÉPLICA un video de referencia de OTRA marca
(Forte Max, MenLab, LIPO, Tierra Fértil, Humedex — venden otra cosa: potencia, humedad, tierra…).
**Del video de referencia se copia la FORMA** (orden de planos, estilo: selfie / filmado por otro / POV /
manos / render 3d / 2D / pizarra / producto, encuadre, toma, si es foto o video, insert/pip/split/full,
duración). **El CONTENIDO lo dice NUESTRO guión** en ese punto (texto del cliente, verbatim — no se toca).

## Qué tenés
- `Downloads/<T>/_referencias/_analisis/<ref>_PLANOS.json`: por plano → `plano` (número DESDE 1), `t0`,
  `t1`, `dur`, `img` (cuadro del medio del plano en `_analisis/_planos/`), `quien` (aroll = habla en cuadro /
  broll), `composicion` (full / insert / pip / split), `tipo_imagen`, `medio`, `toma`, `persona` (Gemma:
  sexo, edad, postura, mirada, ánimo — puede errar: manda lo que VES), `dice` (lo que dice la VOZ de la
  referencia en ese tramo), `dudoso_resuelto` (si lo hay, manda). `overlays` = textos detectados.
- Mirá CADA cuadro con Read (uno por plano; NO extraigas más cuadros ni abras videos). ⛔ TODOS, sin
  excepción: deducir el plano por tiempos/texto NO vale (07-10, R74-c6: 52 clips escritos mirando 4 de 58
  cuadros → hubo que rehacer). En el informe decí «cuadros mirados: N de M».
- Nuestro guión de la pieza: `guiones/<T>/_raw/partir-md.md`, sección `## <K> ·` (bloques `[ETIQUETA]`).
  Pieza ↔ referencia: R74 c1=t1 · c2=t2 · c3=t3 · c4=t4 · c5=t5 · c6=t6 · c7=t7 ·
  R75 c1=t8 · c2=t9 · c3=t10 · c4=t11 · c5=t12 · c6=t13.
- Formato de ejemplo: `guiones/R72/_raw/broll-planos.json` (primeras 3 entradas). Leé sólo eso.

## Qué entregás (por pieza, en `guiones/<T>/_raw/`)
### Pieza A-ROLL (alguien HABLA a cámara): R74 c1, c2, c3, c5, c7 · R75 c1, c2 (y las VO, mismo formato)
1. `broll-c<K>.json` = lista JSON de entradas `{id, titulo, para, org, estilo, nanobanana, veo, nota}`:
   - `id` = `c<K>-P<NN>-<NOMBRE>` (NN = número de plano de la ref, 2 dígitos; un 2.º clip del mismo plano
     = `P<NN>b`). `para` = `c<K> [<ETIQUETA EXACTA de nuestro bloque>]` (ej. `c4 [PRODUCTO 3/11]`).
   - `org` = `madre`, o `derivada de <id>` (imagen IGUAL a otra salvo un objeto agregado → nanobanana =
     `Sobre «<id>»: <lo agregado y dónde>.` y nada más).
   - `estilo` ∈ `3D DIGITAL` · `3D GOLDEN` · `PRODUCT` · `SELFIE` · `ACTING` (2D/infografía/pizarra → `3D DIGITAL`).
   - `nota` = UN plano: `t5 plano 7 · 9,4-10,8 s · pantalla completa · VIDEO. …` (el gate lee «a-b s»).
     VARIOS planos en un clip (ráfaga del mismo sujeto): `t5 planos 7, 8, 9 (de 9,4 a 12,0) · …` SIN «a-b s».
     Decí la composición (pantalla completa / insert arriba / pip / pantalla dividida arriba-abajo) y
     cualquier edición encima que se vea en la ref (cartel, flecha, círculo, sticker de comentario).
   - Una entrada por cada plano de la ref que NO es nuestro a-roll (los `quien: broll`, los inserts/pip/
     split que van ENCIMA del que habla, y los planos de OTRA persona). Los planos donde habla nuestro
     avatar NO llevan entrada: van en el informe como PLANO FUERA.
2. `aroll-c<K>.md` (≤ 40 líneas): planos que son NUESTRO a-roll (para `PLANO FUERA: <ref> plano N, M — es
   nuestro a-roll`) · descripción de CADA persona que habla, mirando sus cuadros: sexo, edad aprox., pelo,
   barba/lentes, ropa, DÓNDE está (cuarto, 1-3 elementos del fondo), postura (sentado/de pie), frente a qué
   (escritorio, mesa…), toma (selfie con el brazo / selfie en espejo / filmado por otro), mirada, ánimo,
   luz, distancia (plano medio / cercano) · si cambia de lugar o de ropa entre planos, en cuáles · si tiene
   algo EN LA MANO y desde qué plano (el producto de la ref → frasco de gotero Mentra) · carteles/stickers/
   textos de edición de la ref (texto, estilo, posición y, tiempos) · transiciones (secas / disolvencia /
   luz) · endcard (plano, se RECICLA, no se genera).

### Pieza VO (voz en off, nadie habla a cámara): R74 c4, c6 · R75 c3, c4, c5, c6
⛔ (Leandro 07-10: «hazlo como lo hacías últimamente» = R72) MISMO formato que las a-roll: SÓLO
`broll-c<K>.json` (nada de `c<K>-planos.md` ni sección «EL VO»: la voz la genera un avatar en bloques de
8 s, lo arma el coordinador). Una entrada por plano de la ref + las que hagan falta para cubrir el guión
más largo (≈ una por cada 3 s de VO que sobra, en el orden del guión, cada clip ≤ 4 s, nota con el plano
cuyo estilo copian + «clip extra: el guión es más largo»). Endcard → entrada con
`"nanobanana": "ENDCARD RECICLADA (no se genera)"`, `"veo": ""`. Las notas de edición (carteles, placas,
stickers, transiciones) van en las `nota` de cada entrada y resumidas en `aroll-c<K>.md` (sin a-roll: sólo
la parte de edición).

## Reglas (el gate `qa_reno` las corta — escribirlas bien a la primera)
- **Imagen ≤ 40 palabras** de descripción. `ugc, iphone shot.` al inicio en lo filmado; persona =
  «Hombre/Mujer **argentino/argentina** NN años» (NUNCA «latino/latina»), + POSE (sentado/de pie/acostado)
  + MIRADA («mira a cámara» / «no mira a cámara»; nunca «diagonal»; de perfil = «de perfil, no mira a
  cámara») + ÁNIMO si no mira (cansad/resignad/molest/angustiad/agobiad/aliviad/content/tranquil/relajad/
  seren/sonriente/calm). Sólo manos: `Close-up manos de mujer de pie <acción con objeto>; no mira a cámara, sólo las manos en cuadro.`
- Termina en `no text.` SALVO si hay frasco Mentra en cuadro (nunca «no text» con Mentra) o texto en la
  imagen (entonces `TEXTO SIEMPRE EN ESPAÑOL` y, si va un rótulo «…», `el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir.`).
- El producto de la ref → **frasco de gotero Mentra** (se NOMBRA así, no se describe; gotero afuera =
  líquido ROSA). Otro producto (cápsulas de farmacia, audífonos, la competencia) → «pote» / «cápsulas en
  blíster», nunca «frasco», sin marca. Producto con persona → `Close-up …, el frasco llena medio cuadro`.
- **La pipeta NUNCA entra a la boca**: ahí va el 3D sublingual (`estilo 3D DIGITAL`, nota «o DEL BANCO
  sublingual/»). Toma del gotero: boca CERRADA, cabeza derecha, cero gotas cayendo.
- **Nada de noche ni de calle**: todo puertas adentro y de día (la noche se cuenta). El render 3d queda exento.
- Palabras de mecanismo (oído interno, nervio, cóclea, capilares, circulación, sangre, vasos) fuera de un
  rótulo exigen `render 3d` en el prompt.
- **Veo**: inglés, abre con la cámara: `Static camera.` · `Slow push-in.` (SÓLO render 3d) · `Handheld POV.` ·
  `Macro static shot.` — el b-roll UGC NO mueve la cámara; termina `No dialogue.` · TODO plano lleva Veo
  (aunque en la ref sea casi quieto: `Static camera. <acción mínima>. No dialogue.`); foto con zoom en la ref
  → igual VIDEO (`Static camera, subtle motion …`) y en la nota «en la ref es foto con zoom: zoom en edición».
- Persona de b-roll que es la MISMA del a-roll → decilo en la nota («= MISMO HOMBRE DEL A-ROLL») y describila
  igual (misma ropa salvo que la ref la cambie). Selfie EN ESPEJO → `selfie mirror shot`.
- Dos prompts casi iguales → diferenciá lugar, encuadre y acción en CADA uno.
- Insert (recuadro sobre el que habla) de la ref = clip propio (va en edición encima); si en la ref el insert
  es VIDEO de una persona, el clip es VIDEO.
- Sticker/captura de comentario o reseña de la ref → NO se genera imagen: va en edición como card (decilo en la
  nota y en el informe). Placas con texto (SEMANA 1, MES 3, 2x1) → cartel de EDICIÓN, no se generan, salvo que
  la placa sea un fondo con producto: entonces el fondo se genera sin texto y el texto va en edición.
- Pizarra (t6): la ref son MANOS que DIBUJAN con marcador en una pizarra blanca → se replica así (mano con
  marcador), lo dibujado = lo que dice NUESTRA frase, rótulos ≤ 5 de 1-3 palabras en español.

## Informe final (≤ 20 líneas, sin pegar prompts)
Por pieza: archivos escritos · clips (VIDEO a generar / endcard / con persona del a-roll) · PLANO FUERA
propuesto · lo que NO pudiste resolver. Y una línea `Imprevistos:` (cuadro negro, plano que no se entiende,
regla que choca con la ref…). NO corras `armar_bloques.py` ni `qa_reno.py`; no toques otros archivos.
