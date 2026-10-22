# CORPUS COMPETENCIA — Drive 2026-08-13 (8 anuncios · 4 marcas)

> Material: carpeta de Drive de Leandro (`14ecKJocgoT6yr0x9vfV4GJnngK-NPYEf`), 8 MP4 bajados de la
> biblioteca de anuncios de Meta. Copias locales + evidencia en `Downloads/ANALISIS DRIVE 1308/`,
> un `INFORME.md` por pieza en `analisis/adN/`.
> Método: `extract.py` (Whisper **medium**) + `shot_analysis.py` (YOLO + optical flow) + lectura de
> frames. Hermano del corpus `COMPETENCIA-DRIVE-2026-08-02.md` — **Forte Max y LIPO ya estaban ahí:
> esta es una tanda NUEVA de los mismos anunciantes.**

---

## 1. TABLERO

| | marca | categoría | dur | escenas | **cortes/min** | shot prom | % b-roll | quién habla | escuela |
|---|---|---|---|---|---|---|---|---|---|
| **ad1** | Menos | menopausia | 35,7 s | 32 | **53,8** | 1,12 s | ~100 % | VO fem. única | full b-roll |
| **ad7** | Menos | menopausia | 49,9 s | 30 | **36,1** | 1,66 s | ~60 % | VO fem. + médico mudo | autoridad/pizarra |
| **ad6** | Menos | menopausia | 30,2 s | 17 | **33,8** | 1,78 s | ~55 % | VO fem. única | presentadora + cutaways |
| **ad3** | Semillas 4 Est. | jardinería | 37,4 s | 17 | **27,3** | 2,2 s | **100 %** | VO masc. de marca | faceless puro |
| **ad2** | Forte Max | magnesio | 75,0 s | 15 | **12,0** | 5,0 s | ~27 % | 2 personajes + VO | vox-pop entrevista |
| **ad4** | LIPO | adelgazante | 47,0 s | 9 | **11,5** | 5,2 s | ~32 % | presentadora | talking-head |
| **ad5** | LIPO | adelgazante | 48,4 s | 9 | **11,2** | 5,4 s | ~28 % | pareja (él mudo) | testimonial |
| **ad8** | Forte Max | magnesio | 48,2 s | 5 | **6,2** | 9,6 s | **0 %** | uno, selfie | unboxing |

**Las dos escuelas se reconfirman, y con un hueco limpio en el medio:** 27,3 → 12,0 cortes/min, sin
nada entre medio. **Arriba de 27** = sin cara sincronizada, la VO manda, el b-roll es el relato.
**Abajo de 12,1** = hay diálogo o testimonio con lipsync, y el corte estorba. Es el mismo umbral que
midió el corpus del 02-08 (>27 / <9) — con la novedad de que **acá el piso bajó a 6,2**.

### Reparto por marca — la fábrica está a la vista
- **Menos: 3 piezas, una sola VO femenina, clips compartidos entre las tres.** La mujer de anteojos
  y buzo verde abre ad1 (1,125 s) y reaparece en ad6 (15,2-17,4 s). La rubia de musculosa azul está
  en ad7 (#8) y en ad6 (#15). Los renders 3D de sangre son los mismos en las tres.
  **Mismo banco de material, tres estructuras distintas.**
- **Forte Max: 2 piezas opuestas en todo** (75 s de entrevista IA vs. 48 s de unboxing real), con
  **presets de subtítulo distintos**. No hay identidad tipográfica de marca.
- **LIPO: 2 piezas**, misma paleta y mismo frasco, dispositivos opuestos (presentadora sola vs. pareja).

---

## 2. LOS CINCO ESQUELETOS

| esqueleto | piezas | forma |
|---|---|---|
| **Timeline de resultados** | ad7, ad4 | etapas fechadas (semana 1-2 → 3-4 → mes 2 → mes 3 / semana 1 → día 60) |
| **Prueba social masiva** | ad1, ad3 | cifra o nombres primero, dolor después |
| **Stack de dolor** | ad6 | letanía de 4 dolores encadenados, 40 % de la pieza |
| **Entrevista con objeción** | ad2 | cronista + escéptico + protagonista |
| **Confianza logística** | ad8 | una sola objeción de compra, sin producto argumentado |

**El timeline aparece en dos marcas distintas y en dos categorías distintas.** Es el esqueleto más
portátil del corpus.

> ⛔ **PERO NO PARA MENTRA, TAL CUAL** (verificado el 2026-08-13 contra la guía semanal). Las NOTAS
> OPERATIVAS de `Downloads/MENTRA_RENOVADA_SEMANAL_winners.md` dicen: *«Lo que NO va: el formato
> "cuánto tarda / enfermera semana a semana paso a paso" (retención 10 %)»*. **El cliente ya lo
> corrió y midió que no retiene.** Lo que sí sigue habilitado es **la cronología PREMIUM (v03)**.
> Que a Menos y a LIPO les funcione no invalida el dato propio: la categoría es otra y la
> audiencia es otra. Si el timeline vuelve, vuelve **dentro del molde v03**, no como el paso a paso.

---

## 3. LO QUE NINGUNO HACE (y es lo más informativo del corpus)

| | |
|---|---|
| **Overlays y motion graphics** | **CERO en 7 de 8.** Ni cards de oferta, ni sellos, ni banners de urgencia, ni ratings, ni flechas, ni antes/después en split. Las únicas excepciones: los carteles de nombre de ad3 y la caja amarilla de subtítulo de ad8 |
| **Carteles de sección en enumerativos** | **CERO.** ad4 tiene seis etapas y ad7 cuatro, y ninguno escribe «SEMANA 1» en pantalla. La estructura se sostiene solo con voz y subtítulos |
| **Precio** | **CERO en 8 de 8.** Pero la oferta se dice siempre: garantía 30 días (7/8), envío gratis (5/8), cuotas (2/8), 2x1 / 2x4 / 50 % off (3/8) |
| **Imágenes fijas de evidencia** | **CERO.** Ni un estudio, ni un paper, ni una captura de reseña, ni un grid de clientes. Toda la prueba es footage o nombres |
| **Transiciones** | **CERO.** Corte seco en las ocho piezas, 134 cortes en total. Ni un xfade, ni un zoom punch, ni un flash |
| **Música con drop** | **CERO.** Cama plana o casi nula; nunca marca un bloque |

**Conclusión de producción:** este corpus entero se edita con corte seco, subtítulos quemados y nada
más. **Todo el grafismo que existe está DENTRO de la escena** (el pizarrón de ad7, los frascos de la
mesada en ad6, la góndola de farmacia, el paquete de courier). Es la decisión más consistente de las
ocho piezas y la que más se aleja de lo que solemos hacer.

---

## 4. DÓNDE LA COMPETENCIA HACE LO CONTRARIO QUE NOSOTROS

No para copiarlos: para saber que la regla nuestra es una **elección**, y que hay plata corriendo del otro lado.

| nuestra regla | qué hacen ellos | dónde |
|---|---|---|
| **El cuerpo NO enumera los activos uno por uno** | ad2 hace **síntoma→activo cuatro veces seguidas** (erección→óxido, ganas→malato, aguante→glicinato, sueño→hidróxido): 20 de sus 75 s | ad2 32,4-51,9 s |
| **La pizarra es GRÁFICA, no un texto** | el pizarrón de ad7 es **cuatro renglones manuscritos y flechas, cero dibujo** | ad7 |
| **La pizarra que enumera CAMBIA — un estado por oración** | pizarrón **fijo y completo desde el frame 0**; la progresión la da **el dedo que señala**, 11 veces | ad7 |
| **Cartel de título obligatorio en los enumerativos** | seis etapas sin un solo cartel | ad4 |
| **Dolor por imposibilidades, nunca por vergüenza** | «los sofocos que dan **vergüenza en público**» | ad6 0,0-12,2 s |
| **Retención se sube con PICOS** | planos de **13,3 s · 15,9 s · 14,7 s · 15,2 s** sin cortar, sostenidos con push-in | ad2, ad5, ad8 |
| **Un número de resultado va en boca del que lo vivió, con su escala** | «50.000 mujeres», «3.000 argentinos», «10.000 argentinos» dichos por la VO de marca, sin escala | ad1, ad2, ad8 |

**Las dos que más vale discutir** son la pizarra fija (§6, punto 2) y los planos largos: los tres
planos de más de 13 segundos caen todos en **bloques de diálogo o de demostración física**, nunca en
explicación. No es que no usen picos — es que **cuando hay conflicto entre dos personas o un objeto
en la mano, el corte compite con lo que está pasando**.

---

## 5. PRODUCCIÓN: qué está generado con IA

- **ad2 — CONFIRMADO IA.** Frame a 16 s ampliado: el logo de la remera está deformado y el «FUERZA»
  pintado en la pared tiene las letras inconsistentes. El fondo del gimnasio se deshace en profundidad.
- **ad8 — parece REAL.** Auto, sol duro, handheld con micro-temblor, sin artefactos detectables.
- **ad3 — REAL, y es material de clientes** (calidad de teléfono, encuadres imperfectos, un perro).
- **ad1, ad4, ad5, ad6, ad7 — NO VERIFICADO.** A 360×640 no alcanza. ad1 mezcla lo que parece UGC
  real (las cinco mujeres del hook, casas y luces distintas) con 3D de stock.

⚠ **Lo anterior es lo que la evidencia soporta. No afirmo que las cinco restantes sean IA.**

---

## 6. QUÉ ROBAR — ordenado por lo que más nos falta

### 1. EL CARTEL DE ATRIBUCIÓN — resuelve nuestro agujero de la tercera base
`NOMBRE:` en blanco grande + **caja de color con el resultado en una línea** (`RESULTADO EN 20 DÍAS.`),
en el tercio superior, sostenido los ~4 s del testimonio. **Convierte b-roll anónimo en testimonio
nombrado sin cara, sin actor y sin lipsync.**
Nos importa más que a nadie: cada vez que se cae un formato sin cara quedamos en dos bases y hay que
declarar excepción. **Con este cartel, un faceless ES un testimonial.** Y esquiva la anécdota falsa
porque da plazo y condición, no porcentajes. Bonus: **la provincia como prueba** («Lorena *de
Neuquén*… le aguantó las heladas») cuesta dos palabras y responde una objeción. → ad3

### 2. EL AVATAR DE AUTORIDAD QUE NO HABLA + EL PIZARRÓN FIJO
El médico de ad7 **gesticula y señala, pero la voz es una VO femenina**. Elimina de un saque el
lipsync, el acento neutro y la regeneración por audio mal dicho — tres de nuestros costos recurrentes.
Y el pizarrón es **una sola imagen para 11 apariciones**: lo que progresa es el dedo, sincronizado
con la palabra.
**Vale como prueba A/B contra nuestro pizarrón acumulativo.** Ojo con la ironía: el c6 de R41 salió
con una imagen para diez bloques *por error* y ningún gate lo vio; acá lo mismo es una decisión de
diseño que corre con plata. → ad7

### 3. LA RÁFAGA DE CARAS COMO PRUEBA SOCIAL
Una cifra grande no va en un cartel: va en **cinco caras distintas de 0,375 s, todas con el producto
en la mano**, en el primer segundo y medio. Cuesta cinco imágenes, da el pico de apertura más barato
que existe, **y se repite en el cierre sobre la misma frase**, cerrando el loop. → ad1

### 4. DECLARAR QUE LA SEMANA 1 NO SE VE NADA — ⚠ sólo la FRASE, no el formato
«No se ve nada todavía, pero la fórmula ya está trabajando.» Vender la etapa invisible como prueba de
honestidad ataca **la recompra**, que es donde se cae el LTV. Traducción directa: *«las primeras dos
semanas no vas a notar nada y está bien»*. → ad7

> ⛔ **Corregido el 2026-08-13.** Esto se había propuesto junto con el hook de ad4 —**«¿cuánto tarda
> en hacer efecto?»**— y con el timeline semana a semana. **Los dos están explícitamente muertos en
> la guía semanal**: *«Lo que NO va: el formato "cuánto tarda / enfermera semana a semana paso a
> paso" (retención 10 %)»*. Lo que se salva es **la frase suelta de la semana invisible**, que se
> puede meter en cualquier bloque de plazo de cualquier formato vivo (los dualcast de cabina ya
> tienen el beat «¿en cuánto tiempo se nota?»). **El esqueleto no; la frase sí.**

### 5. EL TESTIGO MUDO
Un segundo personaje en cuadro que **nunca habla**: sonríe, asiente, mira. Cero fonemas, cero riesgo
de lipsync, cero segunda voz — y duplica la credibilidad porque hay alguien que podría desmentir y no
lo hace. **Es el dualcast a mitad de precio.** Y con una frase («entendió que no era cosa de
mujeres») amplía el público sin cambiar de protagonista ni de escenario. → ad5

### 6. UN CREATIVO ENTERO PARA UNA OBJECIÓN DE COMPRA
ad8 no vende el producto: vende que **el paquete llega y es lo que decía**. 48 s, 5 jump cuts, cero
b-roll, cero música. Tres mecánicas dentro:
- **«Nadie sabe qué hay adentro»** — el paquete opaco como argumento de discreción, transplantable
  casi literal a un producto para un problema que la gente no cuenta.
- **Desactivar la queja futura**: «el frasco te puede venir ámbar o negro, es el mismo producto».
  Tenemos el equivalente exacto con **la etiqueta que a veces sale distinta**.
- **«Yo ya voy por el tercero»**: prueba de **recompra**, no de resultado. Más creíble que un
  testimonio de mejora y sin prometer nada. → ad8

### 7. LA OFERTA JUSTIFICADA POR EL MECANISMO
«Comprás dos frascos y recibís cuatro **para que el cuerpo tenga el tiempo suficiente para responder
de verdad**.» Convierte un 2x4 en una indicación posológica. Resuelve cómo hablar de packs sin decir
precio. Complemento visual: **la góndola de farmacia llena del producto**, 0,5 s, que dice *existe y
se distribuye* — el equivalente legítimo de la fábrica que Gonza quería mostrar. → ad6

### 8. MOSTRAR EL ESFUERZO QUE FALLÓ, ANTES DE VENDER
ad1 pone a la mujer **entrenando** y **desayunando sano** mientras dice «no cedía con ninguna dieta».
Le da la razón al que ya probó todo, con imagen y sin gastar una palabra. Y el villano es **una
explicación, no un producto**: «nunca había sido calórico sino hormonal». Para Mentra: el enemigo no
es el audífono, es *«es el oído gastado»*. → ad1

### 9. LA VALIDACIÓN EXTERNA COMO PICO EMOCIONAL
«En el trabajo te preguntan si estás haciendo algo.» El momento más alto de ad4 no es sobre el
cuerpo: es sobre **que otros lo noten**. Nunca lo usamos. Para tinnitus: *«mi mujer se dio cuenta de
que dejé de pedirle que baje el volumen»*. → ad4

### 10. EL PERRO
0,6 segundos de un golden corriendo por el césped, sobre «es más fácil de lo que pensás». No prueba
ni explica: **vende el para qué**. Las siete piezas de salud del corpus se quedan todas en el cuerpo y
**ninguna muestra la vida que se recupera**. Nosotros tampoco. Es el hueco más grande que deja ver
este corpus. → ad3

---

## 7. NOTA PARA EL MÉTODO DE EXPLOTACIÓN

Menos corre **tres piezas con el mismo banco de clips y tres estructuras distintas**; Forte Max corre
**dos piezas sin nada en común salvo el frasco**. Ninguna de las dos marcas repite estructura.

Es un dato a favor de lo que quedó asentado en `calco-eje-conversion-no-features`, pero **con una
diferencia que conviene mirar**: ellos **reutilizan el material visual** (las mismas mujeres, los
mismos 3D) y **varían el esqueleto**. Nosotros hoy hacemos lo inverso — calcamos estructura, escenario
y ritmo, y reescribimos el texto. Las dos cosas no pueden ser correctas a la vez, y este corpus no
alcanza para decidirlo: **no sabemos qué les rindió**. Queda como hipótesis a probar, no como norma.
