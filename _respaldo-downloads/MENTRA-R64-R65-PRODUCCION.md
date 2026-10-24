# MENTRA — R64 / R65 · doc de producción

Las **14 piezas** de las dos tandas, con su referencia del Drive: el frame del video original, el prompt del avatar adaptado a Mentra y **todos los bloques de producción**. Texto **verbatim** del `.docx` del cliente.

> Gemelo del PDF `MENTRA-R64-R65-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**De dónde salen estos bloques** — Generados con `armar_bloques.py` desde el guión —nunca a mano—, y parseados de ahí para este PDF, así que el doc y el `.md` no pueden divergir. **164 bloques** en total (R65·c5 y c7 llevan un bloque generado DOS veces, con dos encuadres: ver «EN EDICIÓN» en cada una).

**Cambio de generación (2026-09-23): clip de 10 s, sin relleno ni «Corte.»** — El texto no se tocó; lo que cambió es **dónde se corta**. Con el clip de 10 s cada bloque apunta a **120-132 fonemas** con techo físico **137** (antes 105-112, techo 112). Se corta en fin de oración y, cuando la oración siguiente no entra, en «:» o en coma — nunca en medio de una lista. Algunos quedan más cortos igual (un hook suelto, una oración de 80 que no entra con la siguiente). **No lleva relleno ni la palabra «Corte.»**: cada bloque cierra con `At "<2 últimas palabras>" se calla N segundos. mujer/hombre habla cadencia muy rapida.`, y los segundos salen del largo del bloque. **121 de 164** bloques van en el formato nuevo; los de R64·c1-c3 ya están filmados y quedan como se generaron.

**Tres reglas de la casa van declaradas** — La dosis («15 gotas»), los 7 activos enumerados y «más de 5.000 personas» quedan con `LISTA DECLARADA` y `LÉXICO DECLARADO`: el control las deja pasar **y las imprime en cada corrida**, en vez de quedar en rojo silencioso.

**Cómo se llama cada cosa** — **bloque Lalanne** = el tramo del arco, puede abarcar varios clips · **bloque de guión** = una línea del `.md`, sólo lo que se dice, y equivale a UN clip · **bloque de producción** (= _bloque Veo_ = _bloque Veo 3.1_) = el pegable completo con `[UGC…]`, `Audioline:`, `Expresiones:` y `ACCENT:` · **prompt de imagen** (= _Nanobanana_) = el opening frame · **prompt de Veo** = el movimiento del clip · **audioline** = sólo esa línea · **relleno** = lo que va después del «Corte.»

**Las 14 referencias están** — Las 7 de cada tanda salieron de las dos carpetas del Drive. ⚠ El **índice de búsqueda** de Drive devolvía sólo 3 por carpeta, sin aviso ni paginación: el listado real se sacó del HTML de la carpeta.

**16 avatares en 12 piezas** — Avatar es **quien habla**, mire o no a cámara — más una excepción: el **reactor de croma** de R64·c2, que no habla pero está en cuadro toda la pieza y hay que generarlo igual. **R64·c2 lleva TRES**, R64·c5 y R65·c6 llevan dos, y dos piezas no llevan ninguno: **R64·c4** y **R64·c7** son montajes con voz en off. El frame de cada card es **del avatar**, con las PIP de croma recortadas de su esquina.

## LAS 14 PIEZAS

| pieza | referencia | formato | bloques |
|---|---|---|---|
| R64 · c1 | tinn 1 | de tinn1 — Otorrino a cámara + demo de sonido + noche | 16 |
| R64 · c2 | tinn 4 | de tinn4 — VSL "esto es lo que pasaría" (mecanismo activo por activo) | 13 |
| R64 · c3 | tinn 5 | de tinn5 — Checklist "las señales definitivas" (placas numeradas) | 14 |
| R64 · c4 | tinn 6 | de tinn6 — Timeline "esto le pasa en 3 semanas" (mañana + placas Semana 1/2/3) | 8 |
| R64 · c5 | tinn 2 | de tinn2 — Testimonio 1ª persona + cuenta regresiva (avatar, ya en el resultado) | 11 |
| R64 · c6 | tinn 3 | de tinn3 — Testimonio de la pareja → producto + fórmula | 8 |
| R64 · c7 | tinn 7 | de tinn7 — Timeline "esto le pasa en 3 semanas" — eje "la pastilla no llega" | 8 |
| R65 · c1 | 1 vid | de VID 1 — Otorrino: "mirá lo que le pasa a tus oídos" + por qué falla todo + timeline | 15 |
| R65 · c2 | 2 vid | de VID 2 — Testimonio conversacional (chat/mensaje de voz entre dos personas) | 7 |
| R65 · c3 | 3 vid | de VID 3 — Otorrinolaringóloga: "no tiene cura = mentira" + la vía de administración | 12 |
| R65 · c4 | 4 vid | de VID 4 — Otorrino "5 factores de los que el zumbido te avisa" (listicle) | 14 |
| R65 · c5 | 5 vid | de VID 5 — Otorrinolaringóloga: "sí hay algo que hacer" + múltiples causas, mismo destino | 12 |
| R65 · c6 | 6 vid | de VID 6 — Otorrino "señales de advertencia antes de que se vuelva crónico" | 13 |
| R65 · c7 | vid 7 | de VID 7 — Otorrinolaringóloga: "te dieron información incompleta" (variante de VID 5 → usar como A/B, no juntos) | 13 |

**Qué es un bloque** — Un bloque = **un clip de Veo**. La etiqueta lo ubica en el arco Lalanne; el número de fonemas es lo que fija la velocidad de habla, no la duración.

**Qué sigue** — R65 ya trae el **b-roll que hay que GENERAR** (la misma avatar en c2, c3, c5 y c7, con sus prompts de Veo) y la **llamada** de c2 con la segunda voz. Falta el b-roll que sale del banco. La pieza R64·c7 además necesita el mapeo plano a plano contra el montaje de `tinn 7`.

---

## R64 · c1 · de tinn1 — Otorrino a cámara + demo de sonido + noche

Referencia **tinn 1** · 16 bloques de producción. **YA FILMADA** — bloques en el formato viejo (con «Corte.» y relleno), tal como se generaron. · **16 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c1-martin.jpg`_ — tinn 1 @ 6 s · el Dr. Martín con el celular en la mano. Plano medio, sentado, cámara a la altura del pecho.

### PROMPT DE IMAGEN (Nanobanana) — MARTIN

```
ugc, iphone shot. Otorrino latino 58 años, pelo canoso, guardapolvo blanco sobre camisa celeste, sentado en consultorio, sostiene un celular en la mano. Detrás, pizarra blanca near off-screen, discreta, con dibujo con marcador sobre anatomía del oído. Plano medio hasta la cintura, cámara a la altura del pecho. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL, sin reemplazar ninguna palabra por un sinónimo y sin comillas.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 16 clips

| # | lo dice | etiqueta | fon |
|---|---|---|---|
| 1 | Martin | HOOK 1/2 | 91+r |
| 2 | Martin | HOOK 2/2 | 90+r |
| 3 | Martin | DOLOR 1/2 | 107 |
| 4 | Martin | DOLOR 2/2 | 91+r |
| 5 | Martin | SEMILLA 1/3 | 27+r |
| 6 | Martin | SEMILLA 2/3 | 89+r |
| 7 | Martin | SEMILLA 3/3 | 68+r |
| 8 | Martin | PRODUCTO 1/5 | 41+r |
| 9 | Martin | PRODUCTO 2/5 | 106 |
| 10 | Martin | PRODUCTO 3/5 | 110 |
| 11 | Martin | PRODUCTO 4/5 | 57+r |
| 12 | Martin | PRODUCTO 5/5 | 90+r |
| 13 | Martin | PRUEBA SOCIAL 1/2 | 91+r |
| 14 | Martin | PRUEBA SOCIAL 2/2 | 36+r |
| 15 | Martin | OFERTA 1/2 | 92+r |
| 16 | Martin | OFERTA 2/2 | 76+r |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · ya filmados, formato viejo

**1 · [HOOK 1/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Soy el doctor Martín, médico otorrino laringólogo. Y antes de explicarte nada, quiero que escuches esto. ¿Molesto, no? Corte. Escuchalo bien, porque es exactamente eso lo que muchos oyen." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**2 · [HOOK 2/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Bueno, hay personas que escuchan algo parecido a esto todos los días, incluso cuando alrededor no hay ningún ruido. Corte. Todos los días, sin excepción." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**3 · [DOLOR 1/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Eso es un pitido en el oído. Como me dicen mis pacientes: 'doctor, tengo un zumbido que no para'. Durante el día lo disimula el ruido de todo. Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**4 · [DOLOR 2/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Pero llega la noche, apagás la tele, te acostás, queda todo en silencio, y ahí lo escuchás muchísimo más. Y no te deja dormir. Corte. Justo cuando querés dormir." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**5 · [SEMILLA 1/3]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y acá está lo que casi nadie te dice: Corte. Es algo que casi no se explica en la consulta y sin embargo cambia todo lo que viene después, porque marca el camino." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**6 · [SEMILLA 2/3]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "mientras no se trabaje lo que lo causa, el cerebro se va acostumbrando a ese ruido y tiende a subirle el volumen. Corte. Le sube el volumen solo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**7 · [SEMILLA 3/3]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Por eso el que lo deja pasar, meses después lo escucha peor y le cuesta mucho más bajarlo. Corte. Meses después cuesta bastante más que al principio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**8 · [PRODUCTO 1/5]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Ese pitido casi siempre arranca en la circulación: Corte. Ahí es donde arranca todo, en la sangre que llega y en la que deja de llegar a esa zona." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**9 · [PRODUCTO 2/5]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "cuando al oído interno le llega poca sangre, las células mandan una señal que el cerebro escucha como zumbido. Por eso existe Mentra: Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**10 · [PRODUCTO 3/5]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "un gotero sublingual con 7 activos —ginkgo, melisa, vitaminas B, D3 y selenio— que ayudan a mejorar el riego al oído para que ese zumbido afloje. Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**11 · [PRODUCTO 4/5]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Son 15 gotas debajo de la lengua a la mañana y 15 a la noche, directo a la sangre. Corte. Es un gesto de todos los días, a la mañana y a la noche, sin vueltas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**12 · [PRODUCTO 5/5]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Aclaro: esto no reemplaza un diagnóstico; si apareció de golpe o es de un solo lado, consultá con un profesional. Corte. Con tu profesional de confianza." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**13 · [PRUEBA SOCIAL 1/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Más de 5.000 personas que convivían con ese pitido hoy lo escuchan mucho menos y volvieron a dormir tranquilas con Mentra. Corte. Volvieron a descansar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**14 · [PRUEBA SOCIAL 2/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "No están 'probando': ya recuperaron sus noches. Corte. Ya no lo están intentando, ya lo consiguieron, y eso es lo que más me llama la atención de todo esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**15 · [OFERTA 1/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Hoy va 2x1 con envío gratis y 60 días de garantía: si no lo notás, te devolvemos hasta el último peso. Tocá el botón de abajo. Corte. El botón de abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**16 · [OFERTA 2/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y pensá esto: ese sonido que escuchaste cuatro segundos, hay personas que lo escuchan durante horas. Corte. Ahí abajo está el link, entrás y lo ves, nada más que eso." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "<lo que dice> Corte. <relleno>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.` El **relleno** (marcado `+r`) va DESPUÉS del ancla: el motor lo dice, el trim lo corta, y sirve para que el clip no salga arrastrado. La línea completa está en el `.md`, lista para copiar.

### OJO

El **celular** es el prop del hook: con eso hace escuchar el pitido.

---

## R64 · c2 · de tinn4 — VSL "esto es lo que pasaría" (mecanismo activo por activo)

Referencia **tinn 4** · 13 bloques de producción. **YA FILMADA** — bloques en el formato viejo (con «Corte.» y relleno), tal como se generaron. · **13 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c2c-pipbordo.jpg`_ — tinn 4 @ 2,4 s · la **PIP de ambo bordó** recortada de su esquina — en el cuadro entero mide 100 px y no se ve quién es.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c2b-pipcroma.jpg`_ — el otro avatar de la misma referencia

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c2a-blazer.jpg`_ — el otro avatar de la misma referencia

### PROMPT DE IMAGEN (Nanobanana) — PIPBORDO

```
ugc, iphone shot. Mujer latina 30 años, gorro quirúrgico bordó y ambo bordó, pelo oscuro recogido, de pie sobre fondo verde liso. Primer plano hasta el pecho, cámara a la altura de los ojos. Mira a cámara. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — PIPREACCION

```
ugc, iphone shot. Hombre 35 años, barba corta, gorro quirúrgico azul y ambo azul, sobre fondo verde liso, de pie, asombrado, mira hacia abajo, manos cruzadas. Primer plano, cámara a la altura de los ojos. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — CHARLA

```
ugc, iphone shot. Mujer latina 48 años, anteojos, blazer rojo, de pie, sostiene un micrófono de mano, sobre fondo oscuro. Plano medio hasta la cintura, cámara a la altura del pecho. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 13 clips

| # | lo dice | etiqueta | fon |
|---|---|---|---|
| 1 | PipBordo | HOOK | 84+r |
| 2 | Charla | DOLOR 1/2 | 89+r |
| 3 | Charla | DOLOR 2/2 | 48+r |
| 4 | Charla | SEMILLA 1/2 | 80+r |
| 5 | Charla | SEMILLA 2/2 | 58+r |
| 6 | Charla | PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 1/4 | 91+r |
| 7 | Charla | PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 2/4 | 98 |
| 8 | Charla | PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 3/4 | 71+r |
| 9 | Charla | PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 4/4 | 70+r |
| 10 | Charla | PRUEBA SOCIAL 1/2 | 69+r |
| 11 | Charla | PRUEBA SOCIAL 2/2 | 91+r |
| 12 | Charla | OFERTA 1/2 | 104 |
| 13 | Charla | OFERTA 2/2 | 45+r |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · ya filmados, formato viejo

**1 · [HOOK]**
```
[UGC, FEMALE, 30, ARGENTINIAN.] Audioline: "Si una persona con un pitido en el oído usara Mentra dos veces al día, esto es exactamente lo que pasaría. Corte. Te lo cuento paso por paso, que es como se entiende mejor." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**2 · [DOLOR 1/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Porque hay gente que convive años con ese zumbido: lo tapa con ruido, con audífonos, con pastillas que no mueven nada. Corte. Y ninguna le movió nada." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**3 · [DOLOR 2/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Y el ruido sigue ahí igual, a la mañana y a la noche, todos los días. Corte. A la mañana está, a la noche está, y al otro día vuelve a estar igual que siempre." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**4 · [SEMILLA 1/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Y mientras no toques la causa, esas células del oído siguen sin oxígeno mandando la señal de alarma. Corte. Siguen mandando esa alarma sin parar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**5 · [SEMILLA 2/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Cuanto más tiempo pasa, más se instala ese zumbido y más cuesta bajarlo. Corte. Cada mes que pasa lo vuelve un poco más difícil de correr." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**6 · [PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 1/4]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "En los primeros días, el ginkgo empieza a llevar más sangre a los vasos finos del oído, que estaban recibiendo poca. Corte. Que venían recibiendo poca." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**7 · [PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 2/4]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "La melisa actúa como un botón de silencio, ayudando a calmar la sobreexcitación para que el estrés no le suba el volumen. Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**8 · [PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 3/4]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Las vitaminas B6 y B12 ayudan a cuidar el nervio, y la B9, la D3 y el selenio protegen las células. Corte. Cada una cumple su papel adentro de la fórmula." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**9 · [PRODUCTO COMO TRANSFORMACION ACTIVO POR ACTIVO 4/4]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Todo en un gotero sublingual que entra directo a la sangre, sin perderse en el estómago. Corte. Sin perder nada en el camino hacia donde tiene que llegar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**10 · [PRUEBA SOCIAL 1/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "En las primeras dos semanas ya se nota; al mes afloja; al tercer mes pesa cada vez menos. Corte. Semana a semana se nota un poco más que la anterior." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**11 · [PRUEBA SOCIAL 2/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Por eso más de 5.000 personas ya lo usan y hoy viven con el volumen del zumbido mucho más bajo. Ya no lo pelean: ya lo bajaron. Corte. Ya lo bajaron, listo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**12 · [OFERTA 1/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Dejá de vivir con esa molestia constante en el oído. Hoy va 2x1 con envío gratis y 60 días de garantía: si no lo notás, te devolvemos todo. Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**13 · [OFERTA 2/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Tocá el botón y empezá a recuperar el silencio hoy mismo. Corte. Está justo ahí abajo, el mismo link de siempre, entrás y ya lo tenés, sin ninguna vuelta ni complicación." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "<lo que dice> Corte. <relleno>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.` El **relleno** (marcado `+r`) va DESPUÉS del ancla: el motor lo dice, el trim lo corta, y sirve para que el clip no salga arrastrado. La línea completa está en el `.md`, lista para copiar.

### OJO

**TRES avatares.** El **HOOK lo dice la mujer de ambo bordó** (la PIP de croma que sólo aparece al inicio). Los otros 12 bloques los dice la del blazer rojo: es la VSL, y **no mira a cámara** —está dando una charla— lo cual no la saca de avatar. Los otros dos son **overlays de croma**, no bloques del guión. ⛔ El hombre de gorro azul es la **EXCEPCIÓN**: no habla, **reacciona** toda la pieza — su clip de Veo va **SIN LIPSYNC**.

---

## R64 · c3 · de tinn5 — Checklist "las señales definitivas" (placas numeradas)

Referencia **tinn 5** · 14 bloques de producción. **YA FILMADA** — bloques en el formato viejo (con «Corte.» y relleno), tal como se generaron. · **14 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c3-doctora3d.jpg`_ — tinn 5 @ 1,5 s · plano medio hasta la cintura, cámara a la altura del pecho.

### PROMPT DE IMAGEN (Nanobanana) — DOCTORA3D

```
3d pixar render. Doctora latina joven, pelo oscuro, anteojos, guardapolvo blanco, estetoscopio al cuello, de pie en farmacia con estantes de suplementos sin texto. Plano medio hasta la cintura, cámara a la altura del pecho. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 14 clips

| # | lo dice | etiqueta | fon |
|---|---|---|---|
| 1 | Doctora3D | HOOK 1/2 | 104+r |
| 2 | Doctora3D | HOOK 2/2 | 31+r |
| 3 | Doctora3D | DOLOR PLACAS NUMERADAS 1/3 | 100 |
| 4 | Doctora3D | DOLOR PLACAS NUMERADAS 2/3 | 65+r |
| 5 | Doctora3D | DOLOR PLACAS NUMERADAS 3/3 | 54+r |
| 6 | Doctora3D | SEMILLA 1/2 | 68+r |
| 7 | Doctora3D | SEMILLA 2/2 | 82+r |
| 8 | Doctora3D | PRODUCTO 1/3 | 99 |
| 9 | Doctora3D | PRODUCTO 2/3 | 65+r |
| 10 | Doctora3D | PRODUCTO 3/3 | 87+r |
| 11 | Doctora3D | PRUEBA SOCIAL 1/2 | 102 |
| 12 | Doctora3D | PRUEBA SOCIAL 2/2 | 33+r |
| 13 | Doctora3D | OFERTA 1/2 | 109 |
| 14 | Doctora3D | OFERTA 2/2 | 16+r |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · ya filmados, formato viejo

**1 · [HOOK 1/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Estas son las señales definitivas para saber si padecés un pitido en el oído, o si estás a punto de sufrirlo de forma permanente. Corte. Son pocas y las vas a reconocer enseguida, por eso conviene escucharlas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**2 · [HOOK 2/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Si tenés dos de estas, prestá atención. Corte. Son señales chiquitas, fáciles de pasar por alto, y justamente por eso conviene escucharlas con atención desde el principio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**3 · [DOLOR PLACAS NUMERADAS 1/3]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Pitidos cortos en ambientes silenciosos que aparecen cada vez más seguido. El oído tapado o con presión, como si hubiera agua. Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**4 · [DOLOR PLACAS NUMERADAS 2/3]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Intolerancia a ruidos cotidianos, que los cubiertos o la tele te molesten de más. Corte. Cosas de todos los días que antes no te molestaban nada." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**5 · [DOLOR PLACAS NUMERADAS 3/3]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Y que en el silencio de la noche un siseo de fondo no te deje descansar. Corte. Ese siseo de fondo que aparece justo cuando se apaga todo lo demás." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**6 · [SEMILLA 1/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Todas esas señales son la misma causa avisando: al oído le está llegando poca sangre. Corte. Es siempre la misma causa avisando de distintas maneras." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**7 · [SEMILLA 2/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Y si lo dejás pasar, el cerebro se acostumbra al ruido, se vuelve permanente y bajarlo cuesta mucho más. Corte. Y después cuesta bastante más." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**8 · [PRODUCTO 1/3]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Para ayudar a reducir ese zumbido existe Mentra: un gotero sublingual con 7 activos —ginkgo, melisa, vitaminas, D3 y selenio— Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**9 · [PRODUCTO 2/3]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "que ayudan a mejorar el riego al oído y a devolverle oxígeno al nervio auditivo, Corte. Para que esa zona vuelva a recibir lo que necesita." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**10 · [PRODUCTO 3/3]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "para que las molestias aflojen y el volumen baje cada vez más. 15 gotas a la mañana y 15 a la noche, debajo de la lengua. Corte. Abajo de la lengua." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**11 · [PRUEBA SOCIAL 1/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Más de 5.000 personas que tenían varias de esas señales hoy la pasan distinto con Mentra: duermen mejor y el ruido les pesa mucho menos. Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**12 · [PRUEBA SOCIAL 2/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Ya no están pendientes de eso todo el día. Corte. Dejaron de estar pendientes de eso a cada rato, y esa es la diferencia más grande que cuentan todas ellas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**13 · [OFERTA 1/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Hoy Mentra va 2x1 con envío gratis hasta tu casa, y con 60 días de garantía: si no recuperás el descanso, se te devuelve cada peso, sin preguntas. Corte." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

**14 · [OFERTA 2/2]**
```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Tocá el link de abajo. Corte. Ahí abajo lo tenés, entrás y lo ves, es el mismo de siempre, no tiene ninguna vuelta ni hace falta buscar nada más." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "<lo que dice> Corte. <relleno>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.` El **relleno** (marcado `+r`) va DESPUÉS del ancla: el motor lo dice, el trim lo corta, y sirve para que el clip no salga arrastrado. La línea completa está en el `.md`, lista para copiar.

### OJO

Personaje **3D pixar**, no avatar filmado. Después va en PIP sobre b-roll.

---

## R64 · c4 · de tinn6 — Timeline "esto le pasa en 3 semanas" (mañana + placas Semana 1/2/3)

Referencia **tinn 6** · 8 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c4-broll.jpg`_ — tinn 6 @ 3 s · el plano que define la pieza. **No es un avatar**: nadie habla a cámara.

### PROMPT DE IMAGEN

— sin avatar: esta pieza no lleva prompt de Nanobanana.

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | fon · silencio · habla si es corto |
|---|---|---|---|
| 1 | SinAvatar | HOOK | 97 · calla 3 s · ≈7,3 s habla |
| 2 | SinAvatar | DOLOR MANANA | 122 · calla 1 s |
| 3 | SinAvatar | SEMILLA 1/2 | 106 · calla 2 s · ≈8,0 s habla |
| 4 | SinAvatar | SEMILLA 2/2 | 109 · calla 2 s · ≈8,2 s habla |
| 5 | SinAvatar | PRODUCTO PLACAS SEMANALES 1/2 | 133 · calla 1 s |
| 6 | SinAvatar | PRODUCTO PLACAS SEMANALES 2/2 | 131 · calla 1 s |
| 7 | SinAvatar | PRUEBA SOCIAL | 109 · calla 2 s · ≈8,2 s habla |
| 8 | SinAvatar | OFERTA | 107 · calla 2 s · ≈8,0 s habla |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [HOOK]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Esto es lo que le ocurre al pitido en el oído de una persona cuando empieza a usar Mentra cada mañana durante tres semanas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "tres semanas." se calla 3 segundos. mujer habla cadencia muy rapida.
```

**2 · [DOLOR MANANA]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Porque hay gente que se despierta y antes que el despertador ya está el zumbido. Arranca el día con ese ruido metido en la cabeza, y no hay mate ni ducha que lo saque." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "lo saque." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**3 · [SEMILLA 1/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Ese pitido viene de la microcirculación: al oído le llega poca sangre, las células se quedan sin oxígeno y el nervio entra en alarma." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "en alarma." se calla 2 segundos. mujer habla cadencia muy rapida.
```

**4 · [SEMILLA 2/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Y mientras no se trabaje eso, se instala, y cada mañana cuesta más arrancar. Las pastillas comunes no llegan, porque el estómago las degrada." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "las degrada." se calla 2 segundos. mujer habla cadencia muy rapida.
```

**5 · [PRODUCTO PLACAS SEMANALES 1/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Mentra es sublingual: entra directo a la sangre. Semana 1: su fórmula de ginkgo, melisa, vitaminas B, D3 y selenio empieza a trabajar y alivia la fatiga del nervio. Semana 2:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "Semana 2:" se calla 1 segundo. mujer habla cadencia muy rapida.
```

**6 · [PRODUCTO PLACAS SEMANALES 2/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "ayuda a mejorar el riego de esos vasos finos. Semana 3: con más oxígeno, las células dejan de asfixiarse, la alarma afloja y el volumen del pitido baja cada vez más." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "vez más." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**7 · [PRUEBA SOCIAL]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Más de 5.000 personas que arrancaban el día con ese ruido de fondo hoy se despiertan sin tenerlo encima. Ya no lo pelean a la mañana: ya lo bajaron." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "lo bajaron." se calla 2 segundos. mujer habla cadencia muy rapida.
```

**8 · [OFERTA]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Hoy va 2x1 con envío gratis y 60 días de garantía: si no lo notás, te devolvemos todo. Tocá el botón de abajo y empezá a recuperar tus mañanas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "tus mañanas." se calla 2 segundos. mujer habla cadencia muy rapida.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO ⚠

⛔ **B-ROLL con voz en off.** No lleva prompt de avatar. Los bloques son el texto de la VO y hay que mapearlos plano a plano. Pipeline `/ugc-broll-ad`.

---

## R64 · c5 · de tinn2 — Testimonio 1ª persona + cuenta regresiva (avatar, ya en el resultado)

Referencia **tinn 2** · 11 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c5a-otorrino.jpg`_ — tinn 2 @ 1,6 s · el otorrino con la bandeja tapada.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c5b-cocina.jpg`_ — el otro avatar de la misma referencia

### PROMPT DE IMAGEN (Nanobanana) — OTORRINO

```
ugc, iphone shot. Otorrino latino 58 años, canoso, anteojos, guardapolvo blanco, corbata azul, de pie en consultorio, sostiene bandeja metálica tapada con paño celeste. Detrás, lámina near off-screen, discreta, con dibujo sobre anatomía del oído. Plano medio hasta el muslo, cámara a la altura del pecho. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL, sin reemplazar ninguna palabra por un sinónimo y sin comillas.
```

### PROMPT DE IMAGEN (Nanobanana) — COCINA

```
ugc, iphone shot. Mujer latina 50 años, pelo recogido, remera roja, de pie en una cocina, sostiene junto a su cara un frasco de gotero Mentra. Plano corto, cámara a la altura de los ojos. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips

| # | lo dice | etiqueta | fon · silencio · habla si es corto |
|---|---|---|---|
| 1 | Otorrino | HOOK 1/2 | 10 · calla 6 s · ≈0,8 s habla |
| 2 | Cocina | HOOK 2/2 | 74 · calla 4 s · ≈5,6 s habla |
| 3 | Cocina | DOLOR 1/2 | 72 · calla 5 s · ≈5,4 s habla |
| 4 | Cocina | DOLOR 2/2 | 45 · calla 6 s · ≈3,4 s habla |
| 5 | Cocina | SEMILLA 1/2 | 93 · calla 3 s · ≈7,0 s habla |
| 6 | Cocina | SEMILLA 2/2 | 34 · calla 6 s · ≈2,6 s habla |
| 7 | Cocina | PRODUCTO 1/3 | 71 · calla 5 s · ≈5,3 s habla |
| 8 | Cocina | PRODUCTO 2/3 | 86 · calla 4 s · ≈6,5 s habla |
| 9 | Cocina | PRODUCTO 3/3 | 44 · calla 6 s · ≈3,3 s habla |
| 10 | Cocina | PRUEBA SOCIAL | 98 · calla 3 s · ≈7,4 s habla |
| 11 | Cocina | OFERTA | 92 · calla 3 s · ≈6,9 s habla |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [HOOK 1/2]**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Tres, dos, uno." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. At 'uno' quita la tela de la bandeja y descubre el frasco de gotero Mentra. encuadre fijo. misma imagen exacta. At "dos, uno." se calla 6 segundos. hombre habla cadencia muy rapida.
```

**2 · [HOOK 2/2]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Perdí la esperanza cuando el doctor me dijo que aprendiera a vivir con ese pitido en el oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "el oído." se calla 4 segundos. mujer habla cadencia muy rapida.
```

**3 · [DOLOR 1/2]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Años sin dormir. Me acostaba, quedaba todo en silencio, y ahí estaba ese zumbido que no paraba." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "no paraba." se calla 5 segundos. mujer habla cadencia muy rapida.
```

**4 · [DOLOR 2/2]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Llegué a creer que ya nada iba a cambiar, que era para siempre." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "para siempre." se calla 6 segundos. mujer habla cadencia muy rapida.
```

**5 · [SEMILLA 1/2]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Y cuanto más me resignaba, peor lo llevaba: cada vez lo escuchaba más fuerte, dormía menos y andaba agotada todo el día." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "el día." se calla 3 segundos. mujer habla cadencia muy rapida.
```

**6 · [SEMILLA 2/2]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "La resignación fue lo que más caro me salió." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "me salió." se calla 6 segundos. mujer habla cadencia muy rapida.
```

**7 · [PRODUCTO 1/3]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Hasta que empecé con Mentra: 15 gotas debajo de la lengua 2 veces en el día, a la mañana y a la noche." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "la noche." se calla 5 segundos. mujer habla cadencia muy rapida.
```

**8 · [PRODUCTO 2/3]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Adentro tiene ginkgo, melisa y vitaminas que ayudan a mejorar el riego al oído, que es de donde venía el ruido." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "el ruido." se calla 4 segundos. mujer habla cadencia muy rapida.
```

**9 · [PRODUCTO 3/3]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Y de a poco ese zumbido me empezó a pesar cada vez menos." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "vez menos." se calla 6 segundos. mujer habla cadencia muy rapida.
```

**10 · [PRUEBA SOCIAL]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Hoy vuelvo a dormir toda la noche tranquila. Y no soy solo yo: más de 5.000 personas que estaban igual hoy la pasan distinto con Mentra." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "con Mentra." se calla 3 segundos. mujer habla cadencia muy rapida.
```

**11 · [OFERTA]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Si estás como estaba yo, no te resignes: hoy va 2x1 con envío gratis y 60 días de garantía. Probalo, no tenés nada que perder." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. At "que perder." se calla 3 segundos. mujer habla cadencia muy rapida.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. hombre habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

⚠ **Resuelto**: medido sobre la referencia, el otorrino **sí habla** los primeros 4 s. Pero el hook de este guión está en primera persona femenina, así que **los 10 bloques los dice la mujer** y el otorrino queda como **inserto visual mudo** al arranque — su clip de Veo va **SIN LIPSYNC**.

---

## R64 · c6 · de tinn3 — Testimonio de la pareja → producto + fórmula

Referencia **tinn 3** · 8 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c6-living.jpg`_ — tinn 3 @ 0,9 s · recortada la mitad de arriba, que es donde está su cara.

### PROMPT DE IMAGEN (Nanobanana) — LIVING

```
ugc, iphone shot. Mujer latina 42 años, pelo largo oscuro suelto, blusa floreada, de pie en el living de su casa. Primer plano hasta los hombros, cámara a la altura de los ojos. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | fon · silencio · habla si es corto |
|---|---|---|---|
| 1 | Living | HOOK | 122 · calla 1 s |
| 2 | Living | DOLOR | 129 · calla 1 s |
| 3 | Living | SEMILLA | 120 · calla 1 s |
| 4 | Living | SEMILLA + PRODUCTO COMO TRANSFORMACION FORMULA | 126 · calla 1 s |
| 5 | Living | PRODUCTO COMO TRANSFORMACION FORMULA | 129 · calla 1 s |
| 6 | Living | PRODUCTO COMO TRANSFORMACION FORMULA + PRUEBA SOCIAL | 112 · calla 2 s · ≈8,4 s habla |
| 7 | Living | PRUEBA SOCIAL + OFERTA | 128 · calla 1 s |
| 8 | Living | OFERTA | 118 · calla 1 s · ≈8,9 s habla |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [HOOK]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Vos probablemente te quedás corto con el silencio. O mejor dicho, con ese ruido insoportable en el oído que no te deja dormir. A mi marido le pasaba lo mismo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "lo mismo." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**2 · [DOLOR]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Se acostaba, quedaba todo en silencio, y ese zumbido lo tenía despierto la noche entera. Probó pastillas, probó audífonos, y nada: solo le tapaban el síntoma un rato." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "un rato." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**3 · [SEMILLA]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Y así, la cosa iba a peor: dormía cada vez menos, andaba de mal humor, y ya se había resignado a que era para toda la vida. Porque mientras no se trabaja la causa," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "la causa," se calla 1 segundo. mujer habla cadencia muy rapida.
```

**4 · [SEMILLA + PRODUCTO COMO TRANSFORMACION FORMULA]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "eso no afloja solo. Hasta que empezó con Mentra, un gotero sublingual que ayuda a mejorar la circulación del oído. A diferencia de las pastillas o los audífonos," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "los audífonos," se calla 1 segundo. mujer habla cadencia muy rapida.
```

**5 · [PRODUCTO COMO TRANSFORMACION FORMULA]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "que solo tapan el síntoma, Mentra apunta a la causa: el riego. Y es la fórmula completa: ginkgo para la microcirculación, melisa para calmar la sobreexcitación," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "la sobreexcitación," se calla 1 segundo. mujer habla cadencia muy rapida.
```

**6 · [PRODUCTO COMO TRANSFORMACION FORMULA + PRUEBA SOCIAL]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "vitaminas B6, B9 y B12 para el nervio, y D3 con selenio para las células. Todo en un solo gotero, directo a la sangre. Ahora duerme toda la noche en calma," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "en calma," se calla 2 segundos. mujer habla cadencia muy rapida.
```

**7 · [PRUEBA SOCIAL + OFERTA]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "sin despertarse por ese ruido. Pasó de escuchar estática todo el día a disfrutar de mucho más silencio. Y como él, más de 5.000 personas. Ahora mismo está la mejor oferta:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "mejor oferta:" se calla 1 segundo. mujer habla cadencia muy rapida.
```

**8 · [OFERTA]**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "2x1 con envío gratis y 60 días de garantía. Y cuando un lote se acaba, tarda semanas en volver. Si querés recuperar el descanso, tocá el link mientras dure." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "mientras dure." se calla 1 segundo. mujer habla cadencia muy rapida.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

Va en **PANTALLA DIVIDIDA**: su cara arriba, el b-roll abajo. El split es edición, después de los subtítulos.

---

## R64 · c7 · de tinn7 — Timeline "esto le pasa en 3 semanas" — eje "la pastilla no llega"

Referencia **tinn 7** · 8 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r64c7-broll.jpg`_ — tinn 7 @ 1 s · el plano de apertura. **No es un avatar**: nadie habla a cámara.

### PROMPT DE IMAGEN

— sin avatar: esta pieza no lleva prompt de Nanobanana.

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | fon · silencio · habla si es corto |
|---|---|---|---|
| 1 | SinAvatar | HOOK | 97 · calla 3 s · ≈7,3 s habla |
| 2 | SinAvatar | DOLOR ENEMIGO LA PASTILLA | 99 · calla 3 s · ≈7,4 s habla |
| 3 | SinAvatar | DOLOR ENEMIGO LA PASTILLA + SEMILLA DE CONSECUENCIA MECANISMO | 129 · calla 1 s |
| 4 | SinAvatar | SEMILLA DE CONSECUENCIA MECANISMO + PRODUCTO PLACAS SEMANALES | 125 · calla 1 s |
| 5 | SinAvatar | PRODUCTO PLACAS SEMANALES 1/2 | 102 · calla 2 s · ≈7,7 s habla |
| 6 | SinAvatar | PRODUCTO PLACAS SEMANALES 2/2 | 123 · calla 1 s |
| 7 | SinAvatar | PRUEBA SOCIAL | 100 · calla 2 s · ≈7,5 s habla |
| 8 | SinAvatar | OFERTA | 114 · calla 1 s · ≈8,6 s habla |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [HOOK]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Esto es lo que le ocurre al pitido en el oído de una persona cuando empieza a usar Mentra cada mañana durante tres semanas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "tres semanas." se calla 3 segundos. mujer habla cadencia muy rapida.
```

**2 · [DOLOR ENEMIGO LA PASTILLA]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Porque la mayoría arranca el día con ese zumbido e intenta con pastillas comunes. Pero la pastilla se disuelve en el estómago," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "el estómago," se calla 3 segundos. mujer habla cadencia muy rapida.
```

**3 · [DOLOR ENEMIGO LA PASTILLA + SEMILLA DE CONSECUENCIA MECANISMO]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "y buena parte del activo se pierde antes de llegar al oído. Por eso probaste y no pasó nada. El oído es de los primeros en avisar cuando la circulación fina no anda," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "no anda," se calla 1 segundo. mujer habla cadencia muy rapida.
```

**4 · [SEMILLA DE CONSECUENCIA MECANISMO + PRODUCTO PLACAS SEMANALES]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "y lo hace disparando pitidos. Y si el activo no llega, no lo movés: el zumbido se instala y cada vez cuesta más bajarlo. Mentra actúa donde se genera el problema," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "el problema," se calla 1 segundo. mujer habla cadencia muy rapida.
```

**5 · [PRODUCTO PLACAS SEMANALES 1/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "porque es sublingual: entra directo a la sangre, sin pasar por el estómago. Semana 1: la fórmula llega al nervio auditivo fatigado." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "auditivo fatigado." se calla 2 segundos. mujer habla cadencia muy rapida.
```

**6 · [PRODUCTO PLACAS SEMANALES 2/2]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Semana 2: ayuda a trabajar la microcirculación local. Semana 3: al mejorar el riego y el oxígeno, la alarma afloja y el volumen del pitido baja cada vez más." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "vez más." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**7 · [PRUEBA SOCIAL]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Más de 5.000 personas que arrancaban el día con ese ruido de fondo hoy se despiertan sin tenerlo encima. Ya no lo pelean: ya lo bajaron." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "lo bajaron." se calla 2 segundos. mujer habla cadencia muy rapida.
```

**8 · [OFERTA]**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Hoy va 2x1 con envío gratis y 60 días de garantía: si no lo notás, te devolvemos todo. Tocá el botón de abajo y empezá a recuperar el silencio hoy mismo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "hoy mismo." se calla 1 segundo. mujer habla cadencia muy rapida.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO ⚠

⛔ **B-ROLL con voz en off.** No lleva prompt de avatar. Pipeline `/ugc-broll-ad`.

---

## R65 · c1 · de VID 1 — Otorrino: "mirá lo que le pasa a tus oídos" + por qué falla todo + timeline

Referencia **1 vid** · 15 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **15 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c1-laboratorio.jpg`_ — 1 vid @ 5 s · plano medio, sentado, cámara a la altura del pecho.

### PROMPT DE IMAGEN (Nanobanana) — LABORATORIO

```
ugc, iphone shot. Otorrino latino 68 años, pelo blanco, anteojos, guardapolvo blanco sobre ambo azul, sentado junto a audiómetro y una maqueta del oído, en un laboratorio. Detrás, una pizarra blanca grande titulada «Inflamación del nervio auditivo», debajo «Causas · Mecanismos · Soluciones»; arriba, un corte del oído a color con el nervio auditivo en rojo y rótulos «Oído externo», «Oído medio», «Oído interno», «Nervio auditivo» e «Inflamación»; debajo, en fila con flechas, la cóclea, células inflamadas y una molécula, rótulos «Cóclea» y «Estrés oxidativo»; a la derecha, una flecha verde hacia «Solución» y la foto del frasco de gotero Mentra. Plano medio largo, cámara a la altura del pecho. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL, sin reemplazar ninguna palabra por un sinónimo y sin comillas.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 15 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Laboratorio | HOOK 1/2 | **≈8,8 s** habla + 1 s silencio · 117 fonemas |
| 2 | Laboratorio | HOOK 2/2 | **≈8,3 s** habla + 2 s silencio · 110 fonemas |
| 3 | Laboratorio | DOLOR | **≈8,4 s** habla + 2 s silencio · 112 fonemas |
| 4 | Laboratorio | DOLOR + SEMILLA DE CONSECUENCIA POR QUE FALLA TODO | **≈8,3 s** habla + 2 s silencio · 111 fonemas |
| 5 | Laboratorio | SEMILLA DE CONSECUENCIA POR QUE FALLA TODO 1/3 | **≈9,9 s** habla + 1 s silencio · 132 fonemas |
| 6 | Laboratorio | SEMILLA DE CONSECUENCIA POR QUE FALLA TODO 2/3 | **≈8,0 s** habla + 2 s silencio · 107 fonemas |
| 7 | Laboratorio | SEMILLA DE CONSECUENCIA POR QUE FALLA TODO 3/3 | **≈9,2 s** habla + 1 s silencio · 123 fonemas |
| 8 | Laboratorio | PRODUCTO 1/2 | **≈9,2 s** habla + 1 s silencio · 123 fonemas |
| 9 | Laboratorio | PRODUCTO 2/2 | **≈8,0 s** habla + 2 s silencio · 107 fonemas |
| 10 | Laboratorio | PRODUCTO + TIMELINE | **≈10,1 s** habla + 1 s silencio · 134 fonemas |
| 11 | Laboratorio | TIMELINE | **≈9,8 s** habla + 1 s silencio · 130 fonemas |
| 12 | Laboratorio | TIMELINE + PRUEBA SOCIAL | **≈8,2 s** habla + 2 s silencio · 109 fonemas |
| 13 | Laboratorio | PRUEBA SOCIAL | **≈10,3 s** habla + 1 s silencio · 137 fonemas |
| 14 | Laboratorio | PRUEBA SOCIAL + OFERTA | **≈7,6 s** habla + 2 s silencio · 101 fonemas |
| 15 | Laboratorio | OFERTA | **≈6,5 s** habla + 3 s silencio · 87 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [**≈8,8 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Mirá atentamente lo que le pasa a tus oídos. Si escuchás pitidos o zumbidos, murmullos, o incluso si sentís latidos dentro del oído, esto te interesa." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "te interesa." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**2 · [**≈8,3 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Soy otorrinolaringólogo, cuarenta años tratando el tinnitus. Y aunque no lo creas, el problema no es la edad ni que tengas los oídos sucios." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "oídos sucios." se calla 2 segundos. hombre habla cadencia muy rapida.
```

**3 · [**≈8,4 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Seguro escuchaste a alguien decir que su médico le dijo 'aprendé a vivir con ese zumbido'. Yo lo escuché cientos de veces, y cada vez sé lo que viene:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "que viene:" se calla 2 segundos. hombre habla cadencia muy rapida.
```

**4 · [**≈8,3 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "esa persona va a pasar años probando cosas que nunca llegan al origen. Porque el problema casi nunca está en el oído: está detrás, en el nervio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. At 'nervio' señalar cartel de atrás. encuadre fijo. misma imagen exacta. At "el nervio." se calla 2 segundos. hombre habla cadencia muy rapida.
```

**5 · [**≈9,9 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Cuando le llega poca sangre, empieza a mandar señales alteradas que el cerebro escucha como pitido. Y ese nervio está protegido por una barrera difícil de atravesar:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "de atravesar:" se calla 1 segundo. hombre habla cadencia muy rapida.
```

**6 · [**≈8,0 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "por eso fracasa casi todo lo que probaste. El ginkgo en pastilla se degrada en el estómago antes de llegar; el magnesio en cápsula, igual;" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "cápsula, igual;" se calla 2 segundos. hombre habla cadencia muy rapida.
```

**7 · [**≈9,2 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "las vitaminas que venden por internet, lo mismo. No es que los compuestos no sirvan: es que la vía es la equivocada. Es como regar un jardín con una manguera rota." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "manguera rota." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**8 · [**≈9,2 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Por eso dejé de recomendar solo pastillas. Lo que ayuda de verdad es llevar los compuestos correctos por la vía correcta. Eso es Mentra: un gotero sublingual." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "gotero sublingual." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**9 · [**≈8,0 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "15 gotas a la mañana y 15 gotas a la noche debajo de la lengua que entran directo a la sangre, sin pasar por el estómago. Adentro tiene 7 activos:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "7 activos:" se calla 2 segundos. hombre habla cadencia muy rapida.
```

**10 · [**≈10,1 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "ginkgo para la microcirculación, melisa para calmar la sobreexcitación, vitaminas B6, B9 y B12 para el nervio, y D3 con selenio para proteger las células. Esto es lo que veo:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "que veo:" se calla 1 segundo. hombre habla cadencia muy rapida.
```

**11 · [**≈9,8 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "entre la semana 2 y la 3, el zumbido empieza a bajar de intensidad. En la semana 4 se levanta la niebla mental y aguantás la concentración más allá de las dos de la tarde." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "la tarde." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**12 · [**≈8,2 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Semana 6 a 8, muchos vuelven diciendo que el pitido les pesa cada vez menos. No te voy a prometer que el ruido desaparezca de un día para el otro:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "el otro:" se calla 2 segundos. hombre habla cadencia muy rapida.
```

**13 · [**≈10,3 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "cualquiera que te diga eso, te está mintiendo. Lo que muchos reportan es que con el tiempo el pitido se vuelve más bajo, más manejable, y que vuelven a dormir sin la tele encendida." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "tele encendida." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**14 · [**≈7,6 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan. Esto es lo que le recomendaría a alguien de mi familia: hoy va 2x1 —que es un mes, justo donde veo las mejoras—," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "las mejoras—," se calla 2 segundos. hombre habla cadencia muy rapida.
```

**15 · [**≈6,5 s**]**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "con envío gratis y 60 días de garantía. Si no notás cambios, te devuelven cada peso, sin discusión. Enlace abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "Enlace abajo." se calla 3 segundos. hombre habla cadencia muy rapida.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, MALE, 68, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. hombre habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

El **audiómetro** y la **maqueta del oído** hacen leer «laboratorio de audiología» sin una palabra.

---

## R65 · c2 · de VID 2 — Testimonio conversacional (chat/mensaje de voz entre dos personas)

Referencia **2 vid** · 7 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c2-deposito.jpg`_ — 2 vid @ 1,5 s · cámara a la altura de la mesa: por eso el producto domina el primer plano.

### PROMPT DE IMAGEN (Nanobanana) — DEPOSITO

```
ugc, iphone shot. Mujer 45 años, camisa beige, sentada, teléfono al oído y una mano en la notebook, sobre mesa blanca. Delante, frascos de gotero Mentra. Cámara a la altura de la mesa. No mira a cámara. Depósito. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Deposito | HOOK | **≈8,9 s** habla + 1 s silencio · 119 fonemas |
| 2 | Deposito | DOLOR 1/2 | **≈9,9 s** habla + 1 s silencio · 132 fonemas |
| 3 | Deposito | DOLOR 2/2 | **≈8,3 s** habla + 2 s silencio · 111 fonemas |
| 4 | Deposito | SEMILLA + PRODUCTO RESULTADO | **≈10,0 s** habla + 1 s silencio · 133 fonemas |
| 5 | Deposito | PRODUCTO RESULTADO | **≈9,9 s** habla + 1 s silencio · 132 fonemas |
| 6 | Deposito | PRUEBA SOCIAL | **≈6,2 s** habla + 4 s silencio · 82 fonemas |
| 7 | Deposito | OFERTA | **≈6,3 s** habla + 4 s silencio · 84 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [**≈8,9 s**]**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: mujer argentina de 45 años(perfect lipsync) DICE: "Hola, vi que compraste un montón de Mentra." hombre argentino de 30 años por teléfono(no-lipsync): "Sí, pedí como diez. Y te soy honesto: al principio no me la creía. ¿Unas gotitas para el pitido en el oído? Ajá, claro…" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 45 TALKING just desde 'Hola, vi' hasta 'Mentra.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Sí, pedí' hasta 'claro…'. encuadre fijo. misma imagen exacta. At "Ajá, claro…" se calla 1 segundo. mujer y hombre hablan cadencia muy rapida. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**2 · [**≈9,9 s**]**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: mujer argentina de 45 años(perfect lipsync): "Ajá, contame." hombre argentino de 30 años por teléfono(no-lipsync): "Pero es que yo llevaba siete años con ese zumbido. Y lo peor es que en internet solo encontraba gente diciendo que no había solución, que te tenías que resignar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 45 TALKING just desde 'Ajá, contame.' hasta 'contame.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Pero es' hasta 'resignar.'. encuadre fijo. misma imagen exacta. At "que resignar." se calla 1 segundo. mujer y hombre hablan cadencia muy rapida. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**3 · [**≈8,3 s**]**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: mujer argentina de 45 años(perfect lipsync): "Mirá vos." hombre argentino de 30 años por teléfono(no-lipsync): "Fui al médico y me condenó: 'aguantate, aprendé a vivir así'. Había probado de todo: pastillas, gotas, cosas carísimas de internet. Nada." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 45 TALKING just desde 'Mirá vos.' hasta 'vos.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Fui al' hasta 'Nada.'. encuadre fijo. misma imagen exacta. At "internet. Nada." se calla 2 segundos. mujer y hombre hablan cadencia muy rapida. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**4 · [**≈10,0 s**]**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: mujer argentina de 45 años(perfect lipsync): "¿En serio?" hombre argentino de 30 años por teléfono(no-lipsync): "Y cada año que pasaba lo escuchaba más fuerte y dormía peor. Ya me había resignado a que era para siempre. Así que probé Mentra sin nada de fe. Los primeros días, nada." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 45 TALKING just desde '¿En serio?' hasta 'serio?'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Y cada' hasta 'nada.'. encuadre fijo. misma imagen exacta. At "días, nada." se calla 1 segundo. mujer y hombre hablan cadencia muy rapida. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**5 · [**≈9,9 s**]**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: mujer argentina de 45 años(perfect lipsync): "¿Y después?" hombre argentino de 30 años por teléfono(no-lipsync): "Pero como a la semana me di cuenta de que ya no necesitaba prender la tele para taparlo. Que estaba en silencio y no me molestaba. Se me salieron las lágrimas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 45 TALKING just desde '¿Y después?' hasta 'después?'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Pero como' hasta 'lágrimas.'. encuadre fijo. misma imagen exacta. At "las lágrimas." se calla 1 segundo. mujer y hombre hablan cadencia muy rapida. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**6 · [**≈6,2 s**]**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: mujer argentina de 45 años(perfect lipsync): "Qué bueno." hombre argentino de 30 años por teléfono(no-lipsync): "Tuve que pedir más para mi mujer y mi hermana, que también sufren de zumbido en el oído. Para todos." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 45 TALKING just desde 'Qué bueno.' hasta 'bueno.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Tuve que' hasta 'todos.'. encuadre fijo. misma imagen exacta. At "Para todos." se calla 4 segundos. mujer y hombre hablan cadencia muy rapida. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**7 · [**≈6,3 s**]**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: mujer argentina de 45 años(perfect lipsync): "Te escucho." hombre argentino de 30 años por teléfono(no-lipsync): "Si estás igual que estaba yo, no te resignes: hoy va 2x1 con envío gratis y 60 días de garantía. Probalo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 45 TALKING just desde 'Te escucho.' hasta 'escucho.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Si estás' hasta 'Probalo.'. encuadre fijo. misma imagen exacta. At "garantía. Probalo." se calla 4 segundos. mujer y hombre hablan cadencia muy rapida. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

### EN EDICIÓN

- **[HOOK]** Formato **LLAMADA** (vid2): **ella (la de la imagen) saluda** —«Hola, vi que compraste…»— y **la otra punta del teléfono contesta**; desde ahí ella escucha con la boca quieta y toda la pieza es la voz del cliente (roles corregidos por Leandro, 24-09). **La persona de la llamada es HOMBRE, 30.** El **filtro de teléfono** (banda 300-3400 Hz) va igual sobre TODA la voz del cliente: es lo que la hace leer como llamada.

### B-ROLL A GENERAR · 2

| plano | prompts |
|---|---|
| **c2-SEL1** · él con el frasco, sin fe · SELFIE · entra en [SEMILLA + PRODUCTO RESULTADO] | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino de 30 años, remera verde, de pie en el baño de su casa de día, sostiene un frasco de gotero Mentra cerrado junto a la cara, gesto escéptico. Mira a cámara. no text. · **Veo:** Cámara en la mano de él, sin otro movimiento. Acerca el frasco cerrado a la cámara y lo mira con desconfianza, levanta apenas una ceja. No habla. Sin voz. · _Reemplaza la selfie del PARQUE con la caja de la competencia (vid2 36,5-38,25): **interior y frasco Mentra**. Entra en «probé Mentra sin nada de fe». Otra habitación y otra ropa que el a-roll (camisa beige, depósito). Frasco CERRADO: no aplica el líquido rosa._ |
| **c2-SEL2** · los primeros días, nada · SELFIE · entra en [SEMILLA + PRODUCTO RESULTADO] | **Nanobanana:** ugc, iphone selfie shot. El mismo hombre de c2-SEL1, remera verde, en la cocina de su casa de día, una mano apoyada sobre la oreja, gesto cansado. Mira a cámara. no text. · **Veo:** Cámara en la mano de él, sin otro movimiento. Se aprieta suavemente la oreja con la mano y suelta el aire, cansado. No habla. Sin voz. · _Es la mujer en la cocina tocándose la oreja de vid2 (38,25-39,75), sobre «Los primeros días, nada». Va pegado a c2-SEL1: los dos son selfie, **un solo estilo con gente en la pieza**._ |

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

**No mira a cámara** porque habla por teléfono — y sigue siendo avatar.

---

## R65 · c3 · de VID 3 — Otorrinolaringóloga: "no tiene cura = mentira" + la vía de administración

Referencia **3 vid** · 12 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **12 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c3-consultorio.jpg`_ — 3 vid @ 6 s · plano medio, sentada, cámara a la altura del pecho.

### PROMPT DE IMAGEN (Nanobanana) — CONSULTORIO

```
ugc, iphone shot. Otorrinolaringóloga latina 58 años, rodete canoso, anteojos, guardapolvo blanco sobre ambo celeste, sentada en consultorio. Detrás, lámina near off-screen, discreta, con dibujo sobre anatomía del oído; al costado, una maqueta del oído. Plano medio hasta la cintura, cámara a la altura del pecho. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL, sin reemplazar ninguna palabra por un sinónimo y sin comillas.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 12 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Consultorio | HOOK 1/2 | **≈6,7 s** habla + 3 s silencio · 89 fonemas |
| 2 | Consultorio | HOOK 2/2 | **≈8,0 s** habla + 2 s silencio · 106 fonemas |
| 3 | Consultorio | DOLOR MECANISMO 1/2 | **≈6,1 s** habla + 4 s silencio · 81 fonemas |
| 4 | Consultorio | DOLOR MECANISMO 2/2 | **≈9,7 s** habla + 1 s silencio · 129 fonemas |
| 5 | Consultorio | DOLOR MECANISMO + SEMILLA DE CONSECUENCIA POR QUE FALLA | **≈9,4 s** habla + 1 s silencio · 125 fonemas |
| 6 | Consultorio | SEMILLA DE CONSECUENCIA POR QUE FALLA 1/2 | **≈8,4 s** habla + 2 s silencio · 112 fonemas |
| 7 | Consultorio | SEMILLA DE CONSECUENCIA POR QUE FALLA 2/2 | **≈9,7 s** habla + 1 s silencio · 129 fonemas |
| 8 | Consultorio | PRODUCTO 1/2 | **≈6,8 s** habla + 3 s silencio · 90 fonemas |
| 9 | Consultorio | PRODUCTO 2/2 | **≈9,5 s** habla + 1 s silencio · 126 fonemas |
| 10 | Consultorio | PRODUCTO + PRUEBA SOCIAL | **≈9,7 s** habla + 1 s silencio · 129 fonemas |
| 11 | Consultorio | PRUEBA SOCIAL + OFERTA | **≈6,2 s** habla + 4 s silencio · 83 fonemas |
| 12 | Consultorio | OFERTA | **≈6,9 s** habla + 3 s silencio · 92 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [**≈6,7 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "'No tiene cura, aprenda a vivir con ello.' Si un médico te dijo eso sobre el zumbido en tu oído, necesito que veas esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "veas esto." se calla 3 segundos. mujer habla cadencia muy rapida.
```

**2 · [**≈8,0 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Soy otorrinolaringóloga, 40 años tratando el oído, y esa frase le robó años de vida a miles de pacientes que no tenían por qué resignarse." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "qué resignarse." se calla 2 segundos. mujer habla cadencia muy rapida.
```

**3 · [**≈6,1 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "El problema casi nunca está en el oído: está detrás, en el nervio auditivo. Cuando le llega poca sangre," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "poca sangre," se calla 4 segundos. mujer habla cadencia muy rapida.
```

**4 · [**≈9,7 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "la señal llega distorsionada y el cerebro la interpreta como un silbido, un zumbido, ese ruido que te acompaña a todas partes y que nadie más escucha. ¿Cuándo es peor?" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "es peor?" se calla 1 segundo. mujer habla cadencia muy rapida.
```

**5 · [**≈9,4 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "De noche, en el silencio, cuando no hay nada que lo tape. Por eso llevás años durmiendo con la tele de fondo. Y te explico por qué nada de lo que compraste cambió esto:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "cambió esto:" se calla 1 segundo. mujer habla cadencia muy rapida.
```

**6 · [**≈8,4 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "todo lo que tomás por la boca —el ginkgo, el magnesio, cualquier suplemento— tiene que sobrevivir al ácido del estómago y al filtrado del hígado." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "del hígado." se calla 2 segundos. mujer habla cadencia muy rapida.
```

**7 · [**≈9,7 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Al nervio le llega una fracción mínima. Estás pagando por compuestos que se pierden por el camino. Y los audífonos trabajan sobre lo que escuchás, no sobre la causa." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "la causa." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**8 · [**≈6,8 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "En algún momento entendí que la pregunta no era qué darle al paciente: era por dónde. Por eso Mentra es sublingual:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "es sublingual:" se calla 3 segundos. mujer habla cadencia muy rapida.
```

**9 · [**≈9,5 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "las gotas entran al torrente sanguíneo sin pasar por el estómago, directo a donde se necesita. Con 7 activos elegidos por su papel en la circulación y la calma:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "la calma:" se calla 1 segundo. mujer habla cadencia muy rapida.
```

**10 · [**≈9,7 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "ginkgo, melisa, vitaminas B6, B9 y B12, D3 y selenio. Los pacientes que lo trabajaron así cuentan que el zumbido les pesa cada vez menos y que volvieron a dormir en silencio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "en silencio." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**11 · [**≈6,2 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Más de 5.000 personas. Con 60 días de garantía: si no notás la diferencia, te devolvemos tu dinero, sin discusión." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "sin discusión." se calla 4 segundos. mujer habla cadencia muy rapida.
```

**12 · [**≈6,9 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "No tenías por qué resignarte a ese ruido, pero hay que llegar al origen. Hoy va 2x1 con envío gratis. Tocá el enlace de abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "de abajo." se calla 3 segundos. mujer habla cadencia muy rapida.
```

### B-ROLL A GENERAR · 2

| plano | prompts |
|---|---|
| **c3-ACT1** · la doctora en el microscopio · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. La misma otorrinolaringóloga de «Consultorio», sentada en un laboratorio de día, mirando por un microscopio, de perfil. Plano medio, cámara a la altura del hombro. No mira a cámara. no text. · **Veo:** Cámara fija. Ella gira la perilla del microscopio y sigue mirando por el ocular, concentrada. No habla. Sin voz. · _vid3 8,0-10,1: entra **con la luz** en «otorrinolaringóloga» (gatillo `identidad`). HOOK 2/2 cae a ~8 s: la captura del HOOK 1/2 sigue en cara. Otra habitación (laboratorio); el guardapolvo se queda porque ES la identidad._ |
| **c3-ACT2** · la doctora atiende a un paciente · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. La misma otorrinolaringóloga de «Consultorio», de pie, revisa con otoscopio el oído de un paciente sentado de espaldas, consultorio de día. Plano medio desde atrás del hombro del paciente. No mira a cámara. no text. · **Veo:** Cámara fija. Ella acerca el otoscopio al oído del paciente y mira con atención; el paciente queda quieto. Nadie habla. Sin voz. · _vid3 10,1-12,5, sobre «40 años tratando el oído». Vuelve al a-roll con corte seco (en vid3 la vuelta va seca)._ |

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

⚠ **Misma actriz que c5 y c7**: tres piezas comparten cara. Las separa el encuadre, el lugar y el prop.

---

## R65 · c4 · de VID 4 — Otorrino "5 factores de los que el zumbido te avisa" (listicle)

Referencia **4 vid** · 14 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **14 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c4-amboazul.jpg`_ — 4 vid @ 123 s · plano medio corto, de pie, cámara a la altura del pecho.

### PROMPT DE IMAGEN (Nanobanana) — AMBOAZUL

```
ugc, iphone shot. Otorrino latino 65 años, pelo canoso, ambo azul sin guardapolvo, de pie en consultorio, las dos manos a la vista. Detrás, láminas antiguas del oído enmarcadas near off-screen, discretas, y un microscopio de bronce. Plano medio corto, cámara a la altura del pecho. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 14 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | AmboAzul | HOOK 1/2 | **≈9,6 s** habla + 1 s silencio · 128 fonemas |
| 2 | AmboAzul | HOOK 2/2 | **≈8,9 s** habla + 1 s silencio · 119 fonemas |
| 3 | AmboAzul | DOLOR LISTICLE 1/4 | **≈5,9 s** habla + 4 s silencio · 79 fonemas |
| 4 | AmboAzul | DOLOR LISTICLE 2/4 | **≈7,3 s** habla + 3 s silencio · 97 fonemas |
| 5 | AmboAzul | DOLOR LISTICLE 3/4 | **≈9,1 s** habla + 1 s silencio · 121 fonemas |
| 6 | AmboAzul | DOLOR LISTICLE 4/4 | **≈7,7 s** habla + 2 s silencio · 102 fonemas |
| 7 | AmboAzul | DOLOR LISTICLE + SEMILLA | **≈9,1 s** habla + 1 s silencio · 121 fonemas |
| 8 | AmboAzul | SEMILLA 1/2 | **≈8,4 s** habla + 2 s silencio · 112 fonemas |
| 9 | AmboAzul | SEMILLA 2/2 | **≈5,6 s** habla + 4 s silencio · 75 fonemas |
| 10 | AmboAzul | PRODUCTO 1/3 | **≈8,1 s** habla + 2 s silencio · 108 fonemas |
| 11 | AmboAzul | PRODUCTO 2/3 | **≈7,3 s** habla + 3 s silencio · 97 fonemas |
| 12 | AmboAzul | PRODUCTO 3/3 | **≈9,9 s** habla + 1 s silencio · 132 fonemas |
| 13 | AmboAzul | PRUEBA SOCIAL + OFERTA | **≈9,5 s** habla + 1 s silencio · 126 fonemas |
| 14 | AmboAzul | OFERTA | **≈8,4 s** habla + 2 s silencio · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [**≈9,6 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "El zumbido en el oído es escuchar un pitido o zumbido aunque no haya ningún sonido afuera. Si es constante, tu cuerpo puede estar avisándote de algo más profundo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "más profundo." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**2 · [**≈8,9 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Soy otorrinolaringólogo, y acá tenés cinco factores que se asocian al zumbido crónico. Mirá hasta el final: puede que necesites esto más de lo que crees." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "que crees." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**3 · [**≈5,9 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Uno: la presión alta, que daña los vasos más finos del cuerpo, y los del oído están entre los más finos." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "más finos." se calla 4 segundos. hombre habla cadencia muy rapida.
```

**4 · [**≈7,3 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Dos: el azúcar alta, que deteriora la microcirculación y le baja el riego al nervio auditivo. Tres: los cambios hormonales," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "cambios hormonales," se calla 3 segundos. hombre habla cadencia muy rapida.
```

**5 · [**≈9,1 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "como en la menopausia, cuando cae el estrógeno y baja la circulación del oído —por eso a muchas mujeres les empieza entre los 45 y los 60 y les dicen 'es la edad'." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "la edad'." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**6 · [**≈7,7 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Cuatro: los problemas de mandíbula, apretar los dientes de noche, que tensiona los nervios cercanos al oído. Y cinco, el más común:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "más común:" se calla 2 segundos. hombre habla cadencia muy rapida.
```

**7 · [**≈9,1 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "el estrés crónico, que reduce la microcirculación y mantiene al nervio en alerta. ¿Y el detalle que casi nadie te explica? Los cinco tienen algo en común:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "en común:" se calla 1 segundo. hombre habla cadencia muy rapida.
```

**8 · [**≈8,4 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "todos afectan la circulación y el nervio auditivo. La mala circulación al oído y el estrés están detrás de la enorme mayoría de los casos." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "los casos." se calla 2 segundos. hombre habla cadencia muy rapida.
```

**9 · [**≈5,6 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Por eso las pastillas no te funcionaron: se destruyen en el estómago antes de llegar al nervio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "al nervio." se calla 4 segundos. hombre habla cadencia muy rapida.
```

**10 · [**≈8,1 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Acá es donde entra Mentra: un gotero sublingual que entra directo a la sangre, sin pasar por el estómago, con 7 activos naturales —ginkgo," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "naturales —ginkgo," se calla 2 segundos. hombre habla cadencia muy rapida.
```

**11 · [**≈7,3 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "melisa, vitaminas B6, B9 y B12, D3 y selenio— conocidos por su papel en la microcirculación, el sistema nervioso y la relajación." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "la relajación." se calla 3 segundos. hombre habla cadencia muy rapida.
```

**12 · [**≈9,9 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Ayuda a mejorar el riego en la zona del oído y a calmar esa hiperactividad que genera el ruido. No genera dependencia y lo tomás mientras trabajás, dormís o estudiás." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "o estudiás." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**13 · [**≈9,5 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Más de 5.000 personas que arrastraban ese zumbido hoy lo escuchan mucho menos. Hoy llevás 2x1 con envío gratis y 60 días de garantía: si no te convence, te devuelven tu dinero." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "tu dinero." se calla 1 segundo. hombre habla cadencia muy rapida.
```

**14 · [**≈8,4 s**]**
```
[UGC, MALE, 65, ARGENTINIAN.] Audioline: "Tocá el botón de más información acá abajo. (Y si tenés presión alta, azúcar o alguno de esos factores, seguí siempre el control con tu médico.)" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "tu médico.)" se calla 2 segundos. hombre habla cadencia muy rapida.
```

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, MALE, 65, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. hombre habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

**Sin guardapolvo**, sólo el ambo: es lo que lo separa de los otros médicos de la tanda.

---

## R65 · c5 · de VID 5 — Otorrinolaringóloga: "sí hay algo que hacer" + múltiples causas, mismo destino

Referencia **5 vid** · 12 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **12 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c5-maqueta.jpg`_ — 5 vid @ 5 s · plano medio, de pie apoyada en la mesada.

### PROMPT DE IMAGEN (Nanobanana) — MAQUETA

```
ugc, iphone shot. Otorrinolaringóloga latina 58 años, rodete canoso, anteojos, guardapolvo blanco sobre ambo celeste, de pie apoyada en mesada, junto a una maqueta grande del oído. Plano medio, cámara a la altura del pecho. Mira a cámara. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MAQUETACERCA · derivada

```
Sobre «Maqueta»: plano cerrado de pecho y cara, la misma mujer, mismo guardapolvo y anteojos, misma luz, gesto serio. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 12 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Maqueta | HOOK 1/2 | **≈9,5 s** habla + 1 s silencio · 126 fonemas |
| 2 | MaquetaCerca | HOOK 1/2 | **≈9,5 s** habla + 1 s silencio · 126 fonemas |
| 3 | Maqueta | HOOK 2/2 | **≈3,2 s** habla + 6 s silencio · 43 fonemas |
| 4 | Maqueta | DOLOR | **≈9,2 s** habla + 1 s silencio · 123 fonemas |
| 5 | Maqueta | SEMILLA DE CONSECUENCIA MECANISMO 1/3 | **≈9,8 s** habla + 1 s silencio · 131 fonemas |
| 6 | Maqueta | SEMILLA DE CONSECUENCIA MECANISMO 2/3 | **≈8,9 s** habla + 1 s silencio · 119 fonemas |
| 7 | Maqueta | SEMILLA DE CONSECUENCIA MECANISMO 3/3 | **≈8,9 s** habla + 1 s silencio · 119 fonemas |
| 8 | Maqueta | SEMILLA DE CONSECUENCIA MECANISMO + PRODUCTO | **≈9,9 s** habla + 1 s silencio · 132 fonemas |
| 9 | Maqueta | PRODUCTO 1/2 | **≈9,6 s** habla + 1 s silencio · 128 fonemas |
| 10 | Maqueta | PRODUCTO 2/2 | **≈10,3 s** habla + 1 s silencio · 137 fonemas |
| 11 | Maqueta | PRUEBA SOCIAL | **≈9,4 s** habla + 1 s silencio · 125 fonemas |
| 12 | Maqueta | PRUEBA SOCIAL + OFERTA | **≈8,0 s** habla + 2 s silencio · 107 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [**≈9,5 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Si tenés tinnitus y creés que no hay nada que puedas hacer, eso no es cierto. Existe una forma diferente de abordar el zumbido en tus oídos que casi nadie te contó." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "te contó." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**2 · [**≈9,5 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Si tenés tinnitus y creés que no hay nada que puedas hacer, eso no es cierto. Existe una forma diferente de abordar el zumbido en tus oídos que casi nadie te contó." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "te contó." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**3 · [**≈3,2 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Soy otorrinolaringóloga, 40 años tratando el tinnitus." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "el tinnitus." se calla 6 segundos. mujer habla cadencia muy rapida.
```

**4 · [**≈9,2 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "El mes pasado atendí a un paciente de 63 años. No podía dormir por el zumbido, no podía concentrarse, estaba agotado. Y esto es lo que nadie le había explicado." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "había explicado." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**5 · [**≈9,8 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "En la gran mayoría de los casos, el zumbido no nace en el oído: nace detrás, en el nervio auditivo. Y ese nervio se resiente por muchos caminos: años de ruido —el trabajo," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "—el trabajo," se calla 1 segundo. mujer habla cadencia muy rapida.
```

**6 · [**≈8,9 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "el tráfico, los auriculares a todo volumen—, la pérdida auditiva de la edad, el estrés sostenido que le baja el riego, o simplemente el paso del tiempo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "del tiempo." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**7 · [**≈8,9 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Caminos distintos, mismo destino: un nervio con poca circulación que deja de mandar señales limpias, y el cerebro crea ese zumbido para compensar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "para compensar." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**8 · [**≈9,9 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Si fuiste a un especialista y te dijo que no hay nada que hacer, esa no es la respuesta que merecías. ¿Y si trabajás sobre esa causa, sin audífonos, sin máquina de ruido blanco," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "ruido blanco," se calla 1 segundo. mujer habla cadencia muy rapida.
```

**9 · [**≈9,6 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "sin otra pastilla que se pierde en el estómago? Mentra es un gotero sublingual: las gotas entran directo a la sangre, apuntando a la zona del problema. Con 7 activos:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "7 activos:" se calla 1 segundo. mujer habla cadencia muy rapida.
```

**10 · [**≈10,3 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "ginkgo, melisa, vitaminas B6, B9 y B12, D3 y selenio. Cuando el riego mejora y la zona se calma, el cerebro deja de amplificar el ruido y el zumbido puede ir bajando de forma natural." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "forma natural." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**11 · [**≈9,4 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Algunos notan cambios en cuestión de semanas; otros cuentan que el volumen baja de a poco hasta recuperar algo que hacía años no tenían: dormirse en silencio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "en silencio." se calla 1 segundo. mujer habla cadencia muy rapida.
```

**12 · [**≈8,0 s**]**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Más de 5.000 personas. Hoy va 2x1 con envío gratis y 60 días de garantía: si no notás la diferencia, te devuelven tu dinero. Tocá el enlace de abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "de abajo." se calla 2 segundos. mujer habla cadencia muy rapida.
```

### EN EDICIÓN

- **[HOOK 1/2]** **Este bloque se genera DOS veces**, con «Maqueta» y con «MaquetaCerca». En edición (vid5, 3,0-4,25 s): **«eso no es cierto» sale de la toma cerrada y DESATURADA (B/N)**; antes y después, la toma normal. Se corta por la palabra, no por el segundo.

### B-ROLL A GENERAR · 3

| plano | prompts |
|---|---|
| **c5-ACT1** · manos en el microscopio · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. La misma otorrinolaringóloga de «Maqueta», sentada en un laboratorio de día, manos en las perillas de un microscopio, cara inclinada sobre el ocular. Plano cerrado. No mira a cámara. no text. · **Veo:** Cámara fija. Sus dedos giran despacio la perilla del microscopio mientras mira por el ocular. No habla. Sin voz. · _vid5 10,5-12,25, sobre «Soy otorrinolaringóloga». **Plano CERRADO de manos**, distinto del de c3 (misma actriz: que no se lea como el mismo insert)._ |
| **c5-ACT2** · otoscopio con una paciente · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. La misma otorrinolaringóloga de «Maqueta», de pie, revisa con otoscopio el oído de una paciente de 65 años sentada en una camilla, consultorio de día, de costado. Plano medio. Ninguna mira a cámara. no text. · **Veo:** Cámara fija. Ella le inclina apenas la cabeza a la paciente y mira el oído por el otoscopio. Nadie habla. Sin voz. · _vid5 13,5-14,75, sobre «40 años tratando el tinnitus». ⛔ La **foto sepia de ella joven** (vid5 12,25-13,5) NO se genera: es historia fabricada._ |
| **c5-ACT3** · el paciente de 63 años · ACTING · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. La misma otorrinolaringóloga de «Maqueta», sentada frente a un paciente de 63 años de espaldas, le muestra una maqueta del oído sobre el escritorio, consultorio de día. Plano medio desde atrás del hombro del paciente. no text. · **Veo:** Cámara fija. Ella señala una parte de la maqueta del oído mientras el paciente asiente despacio. Nadie habla. Sin voz. · _vid5 16,25-19,75, sobre «El mes pasado atendí a un paciente de 63 años». Paciente HOMBRE de 63: el guión lo dice._ |

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

⚠ El brief avisa que **5 vid y vid 7 son casi el mismo guión**: usarlos como A/B, no correrlos juntos.

---

## R65 · c6 · de VID 6 — Otorrino "señales de advertencia antes de que se vuelva crónico"

Referencia **6 vid** · 13 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **13 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c6b-pipcroma.jpg`_ — 6 vid @ 1,5 s · el **PIP de croma** recortado de la esquina.

### PROMPT DE IMAGEN (Nanobanana) — PIPCROMA

```
ugc, iphone shot. Mujer latina 40 años, pelo enrulado oscuro, camisa gris, índice levantado, de pie sobre fondo verde liso. Primer plano hasta el pecho, cámara a la altura de los ojos. Mira a cámara. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — SELFIE

```
ugc, iphone shot. Otorrinolaringólogo latino 60 años, bigote canoso, guardapolvo blanco, de pie en consultorio. Primer plano hasta el pecho, cámara a la altura de los ojos a un brazo. Mira a cámara, gesto serio. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 13 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | PipCroma | HOOK PIP | **≈2,6 s** habla · 34 fonemas |
| 2 | Selfie | HOOK 1/2 | **≈9,8 s** habla · 131 fonemas |
| 3 | Selfie | HOOK 2/2 | **≈9,3 s** habla · 124 fonemas |
| 4 | Selfie | DOLOR SENALES 1/4 | **≈4,3 s** habla · 57 fonemas |
| 5 | Selfie | DOLOR SENALES 2/4 | **≈9,0 s** habla · 120 fonemas |
| 6 | Selfie | DOLOR SENALES 3/4 | **≈9,4 s** habla · 125 fonemas |
| 7 | Selfie | DOLOR SENALES 4/4 | **≈7,7 s** habla · 102 fonemas |
| 8 | Selfie | SEMILLA | **≈9,2 s** habla · 122 fonemas |
| 9 | Selfie | SEMILLA + PRODUCTO | **≈9,4 s** habla · 125 fonemas |
| 10 | Selfie | PRODUCTO 1/2 | **≈9,5 s** habla · 127 fonemas |
| 11 | Selfie | PRODUCTO 2/2 | **≈8,2 s** habla · 109 fonemas |
| 12 | Selfie | PRUEBA SOCIAL | **≈9,3 s** habla · 124 fonemas |
| 13 | Selfie | OFERTA | **≈10,1 s** habla · 134 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [**≈2,6 s**]**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: "Escuchá esto antes de que se vuelva crónico." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · [**≈9,8 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Meses antes de que el zumbido en el oído se instale del todo, el cuerpo suele empezar a mandarte señales. Prestarles atención a tiempo puede ayudarte a reducirlo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · [**≈9,3 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Soy otorrinolaringólogo, y vi de primera mano el daño que el zumbido crónico le hace a las personas y a sus familias: el insomnio, la ansiedad, el aislamiento." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · [**≈4,3 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Señal uno: pitidos ocasionales después del ruido —una comida ruidosa," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · [**≈9,0 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "un recital, un día intenso— que pensás que son normales porque se van a las horas, pero indican que el nervio ya está teniendo dificultad para recuperarse." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · [**≈9,4 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Señal dos: necesitar ruido de fondo para dormir, porque en el silencio el zumbido aparece. Señal tres: presión o sensación de oído tapado sin estar resfriado." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · [**≈7,7 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Señal cuatro: perder concentración, niebla mental, releer la misma frase, porque el cerebro gasta recursos filtrando el oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · [**≈9,2 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Si no se atiende a tiempo, ese zumbido ocasional evoluciona a uno constante que no da tregua ni de día ni de noche. Todas esas señales tienen la misma raíz:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · [**≈9,4 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "la microcirculación del oído empezando a fallar. Para apoyar la salud del nervio auditivo suelo recomendar los compuestos naturales bien absorbidos." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · [**≈9,5 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Mentra los combina en un gotero sublingual: ginkgo, melisa, vitaminas B6, B9 y B12, D3 y selenio, clave para la microcirculación del oído y para proteger las células." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · [**≈8,2 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "A diferencia de las pastillas, lo sublingual no se pierde en la digestión: entra directo a la sangre, con apoyo constante durante el día." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · [**≈9,3 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Muchos cuentan que, tras un tiempo de uso, el pitido baja de intensidad, vuelven a dormirse sin ruido de fondo y recuperan la concentración. Más de 5.000 personas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · [**≈10,1 s**]**
```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Hoy va 2x1 con envío gratis; el stock se agota rápido cada vez que se muestra. Con 60 días de garantía: si no notás la diferencia, te devuelven tu dinero. Tocá el enlace de abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c6a-gorra.jpg`_ — el otro avatar de la misma referencia

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

**DOS avatares.** La PIP de croma dice **sólo el primer bloque del hook** —está en cuadro unos 4 s, o sea un clip— y el resto lo lleva el hombre en primer plano de selfie. Los dos hablan, medido.

---

## R65 · c7 · de VID 7 — Otorrinolaringóloga: "te dieron información incompleta" (variante de VID 5 → usar como A/B, no juntos)

Referencia **vid 7** · 13 bloques de producción. **Formato nuevo**: clip de 10 s, sin relleno ni «Corte.». · **13 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r64-r65/r65c7-microfono.jpg`_ — vid 7 @ 0,8 s · plano medio hasta el muslo, cámara a la altura del pecho.

### PROMPT DE IMAGEN (Nanobanana) — MICROFONO

```
ugc, iphone shot. Otorrinolaringóloga 50 años, pelo ondulado, guardapolvo blanco, de pie en clínica, sostiene micrófono con paravientos peludo, junto a maqueta del oído. Detrás, póster near off-screen, discreto, con dibujo sobre anatomía del oído. Plano medio hasta el muslo, cámara a la altura del pecho. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL, sin reemplazar ninguna palabra por un sinónimo y sin comillas.
```

### PROMPT DE IMAGEN (Nanobanana) — MICROFONOCERCA · derivada

```
Sobre «Microfono»: plano cerrado de pecho y cara delante del mismo póster, la misma mujer con el mismo micrófono, misma luz. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL, sin reemplazar ninguna palabra por un sinónimo.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 13 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Microfono | HOOK 1/3 | **≈6,3 s** habla · 84 fonemas |
| 2 | MicrofonoCerca | HOOK 2/3 | **≈5,9 s** habla · 78 fonemas |
| 3 | Microfono | HOOK 2/3 | **≈5,9 s** habla · 78 fonemas |
| 4 | Microfono | HOOK 3/3 | **≈5,0 s** habla · 66 fonemas |
| 5 | Microfono | DOLOR + SEMILLA DE CONSECUENCIA MECANISMO | **≈10,2 s** habla · 135 fonemas |
| 6 | Microfono | SEMILLA DE CONSECUENCIA MECANISMO 1/2 | **≈10,3 s** habla · 137 fonemas |
| 7 | Microfono | SEMILLA DE CONSECUENCIA MECANISMO 2/2 | **≈9,5 s** habla · 127 fonemas |
| 8 | Microfono | SEMILLA DE CONSECUENCIA MECANISMO + PRODUCTO | **≈9,2 s** habla · 122 fonemas |
| 9 | Microfono | PRODUCTO 1/2 | **≈9,0 s** habla · 120 fonemas |
| 10 | Microfono | PRODUCTO 2/2 | **≈7,8 s** habla · 104 fonemas |
| 11 | Microfono | PRUEBA SOCIAL | **≈9,8 s** habla · 130 fonemas |
| 12 | Microfono | PRUEBA SOCIAL + OFERTA | **≈7,8 s** habla · 104 fonemas |
| 13 | Microfono | OFERTA | **≈8,6 s** habla · 114 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · clip de 10 s · listos para copiar

**1 · [**≈6,3 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Si tenés tinnitus y creés que no hay nada que hacer, permitime decirte que te dieron información incompleta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · [**≈5,9 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Hay un camino muy distinto para el silbido constante en tus oídos del que casi ningún médico habla." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · [**≈5,9 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Hay un camino muy distinto para el silbido constante en tus oídos del que casi ningún médico habla." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · [**≈5,0 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Llevo más de 40 años como otorrinolaringóloga, tratando a miles de personas con esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · [**≈10,2 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Hace poco recibí a un hombre de 63 años. Estaba al límite: no lograba dormir, le resultaba imposible trabajar y el agotamiento mental lo tenía abatido. Lo primero que le aclaré:" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · [**≈10,3 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "en la inmensa mayoría, el origen no está dentro del oído, sino detrás, en el nervio auditivo. Ese nervio se resiente por el ruido prolongado, la pérdida auditiva de la edad," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · [**≈9,5 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "el estrés que le corta el riego, o el simple paso del tiempo. Detonantes distintos, mismo desenlace: un nervio falto de riego que emite señales distorsionadas," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · [**≈9,2 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "y el cerebro sube el volumen para compensar, creando ese pitido permanente. ¿Y si vamos a la causa, sin audífonos caros, sin generadores de ruido blanco," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · [**≈9,0 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "sin fármacos que terminan destruidos en el estómago? Mentra es sublingual: las gotas entran directo a la sangre, sin perder potencia en la digestión," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · [**≈7,8 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "con ginkgo, melisa, vitaminas B6, B9 y B12, D3 y selenio, en proporciones pensadas para eso. No busca tapar el ruido: va al foco del problema." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · [**≈9,8 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Muchos notan diferencia en cuestión de semanas: el volumen del zumbido cede de a poco, hasta devolverles algo invaluable —acostarse y quedarse dormidos en calma." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · [**≈7,8 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Y lo que antes solo se intentaba en clínicas carísimas, hoy lo hacés desde casa. Más de 5.000 personas. Hoy va 2x1 con envío gratis hasta tu casa," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · [**≈8,6 s**]**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "y con 60 días de garantía para que lo pruebes sin arriesgar tu dinero. Tocá el botón de abajo y darle a tu mente el descanso en silencio que necesita." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### EN EDICIÓN

- **[HOOK 2/3]** **Este bloque se genera DOS veces**, con «MicrofonoCerca» y con «Microfono». En edición (vid7, 4,0-7,5 s): **el arranque sale de la toma cerrada y DESATURADA (B/N)** —«Hay un camino muy distinto para el silbido constante»— y a mitad de la oración se vuelve a la toma normal, por palabra. Es un cambio de plano de a-roll, no un b-roll: ella habla en los dos.

### B-ROLL A GENERAR · 1

| plano | prompts |
|---|---|
| **c7-ACT1** · la doctora con otoscopio (sepia) · ACTING · entra en [HOOK 3/3] | **Nanobanana:** ugc, iphone shot. La misma otorrinolaringóloga de «Microfono», sin micrófono, de pie, revisa con otoscopio el oído de un paciente de 40 años sentado en una camilla, consultorio de día, de costado. Plano medio. Ninguno mira a cámara. no text. · **Veo:** Cámara fija. Ella sostiene la oreja del paciente y mira por el otoscopio con calma; él queda quieto. Nadie habla. Sin voz. · _vid7 13,5-16,75, sobre «más de 40 años como otorrinolaringóloga». **En edición va en SEPIA** como el flashback de vid7, pero con ella a su edad de hoy: rejuvenecerla sería historia fabricada. El obrero del hook (1,25-4,0) NO se genera: es hombre y cae en el hook → 3D del banco._ |

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "<lo que dice>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. At "<2 últimas palabras>" se calla N segundos. mujer habla cadencia muy rapida.` **Sin relleno y sin «Corte.»**: el clip dura 10 s y los segundos de silencio salen del largo del bloque (más corto → más silencio, de 1 a 6 s). La línea completa está en el `.md`, lista para copiar.

### OJO

El **micrófono de mano** y la **maqueta del oído** se conservan.

---

## ESTADO DE LOS CONTROLES

### En verde

- `sync_bloques` — 78/78 y 86/86: cada bloque coincide con su guión.
- `qa_prompts_imagen` — R65 **14/14 prompts madre** (avatar + b-roll): pose, mirada, encuadre, torso, frasco, luz y el **idioma del texto en cuadro**; los 8 de Veo abren con la cámara.
- **40 palabras** — 0 prompts se pasan. El tope mide la **descripción**: lo que transcribe la lámina de la referencia y la guarda de idioma no gastan presupuesto, porque no son descripción elegida.
- `qa_coherencia` — guión y producción cierran.
- `Expresiones` — 164/164 con la línea fija.

### En rojo, y por qué ⚠

- **RITMO / fonemas** — `qa_tanda` ya mide cada pieza contra SU clip: las de 10 s contra 120-132 (techo 137), las filmadas a 8 s contra 105-112. En rojo quedan sólo R64·c1-c3, ya filmadas: se corrigen regenerando, no reescribiendo.
- **RITMO / fonemas** — `qa_tanda` ya mide cada pieza contra SU clip: las de 10 s contra 110-122 (techo 128), las filmadas a 8 s contra 105-112. En rojo quedan sólo R64·c1-c3, ya filmadas: se corrigen regenerando, no reescribiendo.
- **RITMO** — la dispersión va de 16 a 111 fonemas dentro de una misma pieza. Es consecuencia del texto verbatim: las oraciones del cliente no se reparten parejo.
- **VARIEDAD** — con 3 piezas por tanda no hay bases distintas suficientes. Se resuelve solo cuando lleguen las 4 referencias que faltan de cada una.
- **REPETICIÓN** — el cierre del cliente se repite entre piezas, y **R64 y R65 comparten 10 frases entre sí**: si salen juntas, Meta las lee parecidas.

