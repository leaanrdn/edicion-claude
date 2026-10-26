# MENTRA — H29 · doc de producción v3

Las **7 piezas** de H29 (Drive H29): réplicas fieles de 7 winners de Meno, planos y estilo de cada referencia, con el **texto del cliente verbatim**.

> Gemelo del PDF `MENTRA-H29-PRODUCCION-v4.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (comparación de dos envases, vlog selfie, antes vs ahora, patio, cocina con mate, unboxing), encuadre y ritmo. El CONTENIDO de cada plano es lo que dice nuestro guión; su producto pasa a **frasco de gotero Mentra**.

**Voz** — Las 7 mujeres de 45-48 años HABLAN a cámara. **c3** es casi todo voz sobre b-roll. Son **67 bloques** y **91 b-rolls** (10 reusados o del banco, **81 a generar**). Ningún prompt de b-roll pide texto en pantalla: carteles y subtítulos se ponen en edición.

**Para decidir** — Preguntas abiertas en la cola: b37 y b40 con cuerpo propio, cápsula pasada a desayuno o vaso de agua, edades de avatar.

**Endcard** — Siempre RECICLADA (placa Mentra ya hecha): no se genera.

## LAS 7 PIEZAS

| pieza | referencia | formato | a generar | b-rolls: N · cupo 1/3 · reusados · a generar |
|---|---|---|---|---|
| H29 · c1 | b23 | testimonio de mujer a cámara que compara dos envases (genérico de farmacia vs Mentra) sentada en el comedor; b-rolls de producto y 3D; 25 planos; endcard de cierre reciclada | 13 bloques + 9 clips | **10** · máx 3 · **1** · **9** |
| H29 · c2 | b37 | vlog selfie en el comedor: responde a sus seguidores y abre el paquete; b-rolls de producto, POV de manos y ráfaga de activos; 30 planos | 11 bloques + 15 clips | **19** · máx 6 · **4** · **15** |
| H29 · c3 | b24 | testimonio ANTES (lo que pensaba) vs AHORA (lo que sé): casi todo VO sobre b-roll (POV, persona, 3D), ella aparece 22 %; rótulos «LO QUE PENSABA / LO QUE SÉ» al arrancar; 27 planos | 8 bloques + 19 clips | **20** · máx 6 · **1** · **19** |
| H29 · c4 | b29 | testimonio «lo que nadie te dice» de pie en un patio con el frasco en la mano; cortes a espejo, persona muda y producto; 12 planos | 8 bloques + 4 clips | **5** · máx 1 · **1** · **4** |
| H29 · c5 | b41 | testimonio con antes y después en escenas cotidianas: casi todo VO sobre escenas (el «antes» y el «después»), ella de pie en el dormitorio 33 %; 18 planos | 11 bloques + 13 clips | **13** · máx 4 · **0** · **13** |
| H29 · c6 | b36 | testimonio de pie en su cocina con el mate a la vista, frasco en mano; edición rítmica con 3D del cuerpo; 9 planos | 7 bloques + 3 clips | **4** · máx 1 · **1** · **3** |
| H29 · c7 | b40 | unboxing selfie sentada a la mesa: «me lo recomendaron todos»; hook con placa/PC de Facebook, ráfaga de activos, 3D; 30 planos | 9 bloques + 18 clips | **20** · máx 6 · **2** · **18** |
| **TOTAL** |  |  |  | **91** · máx 27 · **10** · **81** |

v3 (18-10, Leandro, sólo H29): se pueden reusar hasta 1/3 de los b-rolls que pide cada video (piso de N÷3) con clips que ya existen, de otros videos de H29 o del banco. Reusar = un clip ya usado en OTRO video; dentro de un mismo video ningún clip va dos veces y sale como mucho uno de cada video de origen. El plano reusado dice «REUSA: …» en vez del prompt. Lo que no tenía un clip que sirviera (mismo contenido, estilo y persona) se sigue generando: el cupo es un máximo, no una meta. N no cuenta la endcard reciclada. Cambios contra la v2: c1 lleva otro 3D sublingual (cada video, uno distinto) y c3 vuelve a generar su 3D de cortisol (la voz dice que llega MENOS sangre al oído; el clip de c2 muestra sangre fluyendo).

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H29 · c1 · 1 · "Me llegó Mentra y lo quiero comparar con lo que tenía en casa" · NIVEL PRODUCTO (avatar mujer 45-55, mesa de cocina, dos frascos adelante)

Referencia **b23** · HABLA (65 % en cuadro). · **13 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b23.jpg`_ — b23 @ 3,7 s · Mujer habla a cámara sosteniendo frasco violeta de Meno y frasco genérico blanco (plano 1, 0,0-7,4 s): es nuestro a-roll.

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b23-endcard.jpg`_ — **B-ROLL 10** · endcard reciclada · b23 @ 82,6 s (82,1-82,7 s)

### PROMPT DE IMAGEN (Nanobanana) — COMEDORDOSENVASES

```
ugc, iphone shot. Mujer argentina 48 años, pelo castaño con canas, suéter beige, sentada a una mesa; frasco de gotero Mentra y pote blanco de farmacia en las manos; mira a cámara, sonriente. Luz de día. Plano medio.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 13 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | ComedorDosEnvases | HOOK + DOLOR | **≈8,6 s** habla · 115 fonemas |
| 2 | ComedorDosEnvases | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | ComedorDosEnvases | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,5 s** habla · 113 fonemas |
| 4 | ComedorDosEnvases | PRODUCTO 1/5 | **≈8,7 s** habla · 116 fonemas |
| 5 | ComedorDosEnvases | PRODUCTO 2/5 | **≈8,8 s** habla · 117 fonemas |
| 6 | ComedorDosEnvases | PRODUCTO 3/5 | **≈8,4 s** habla · 112 fonemas |
| 7 | ComedorDosEnvases | PRODUCTO 4/5 | **≈8,7 s** habla · 116 fonemas |
| 8 | ComedorDosEnvases | PRODUCTO 5/5 | **≈8,7 s** habla · 116 fonemas |
| 9 | ComedorDosEnvases | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 10 | ComedorDosEnvases | PRUEBA SOCIAL + OFERTA | **≈8,6 s** habla · 114 fonemas |
| 11 | ComedorDosEnvases | OFERTA 1/3 | **≈8,6 s** habla · 115 fonemas |
| 12 | ComedorDosEnvases | OFERTA 2/3 | **≈8,4 s** habla · 112 fonemas |
| 13 | ComedorDosEnvases | OFERTA 3/3 | **≈8,6 s** habla · 115 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK + DOLOR**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Me llegó Mentra y lo quiero comparar con lo que tenía en casa porque creo que esto lo cambia todo. Vamos a verlo. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Acá tengo dos suplementos. Este es el genérico de farmacia que venía tomando, y este es Mentra que me llegó hoy. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,5 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Y mientras tanto el pitido se instalaba, y cada mes costaba más bajarlo. Primero el paquete: Mentra llegó bien sellado, sin golpes, se ve cuidado." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,7 s · PRODUCTO 1/5**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "El frasco es premium, se siente diferente en la mano. Trae sesenta mililitros que te duran un mes completo. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,8 s · PRODUCTO 2/5**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "El de farmacia trae 30 cápsulas y dura un mes. Con el dos por uno te llegan dos frascos en una caja: el doble de duración. Ahora los ingredientes." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 3/5**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "El genérico tiene vitaminas básicas. Mentra tiene melisa, ginkgo, vitamina B6, B9, B12, vitamina C y selenio. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,7 s · PRODUCTO 4/5**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Todo formulado específicamente para el pitido en el oído. No es un multivitamínico genérico. Está pensado para este problema puntual. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,7 s · PRODUCTO 5/5**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "En la etiqueta dice oídos, equilibrio y descanso. El de farmacia no dice nada de eso porque no está formulado para eso. Sin cafeína ni estimulantes." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Son quince gotas debajo de la lengua a la mañana y quince a la noche. Más simple, imposible. Lo pedí en la página oficial. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,6 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Tardó unos días en llegarme, me pasaron el seguimiento y todo. Si seguís esperando que se vaya solo, esta noche te acostás con el mismo pitido. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,6 s · OFERTA 1/3**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Está bueno porque si no notás que baja, tenés 60 días para pedir que te devuelvan todo el dinero. **Y te lo digo con conocimiento de causa. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈8,4 s · OFERTA 2/3**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Y lo pedí con el dos por uno y envío gratis. El genérico de farmacia no te da ninguna de esas garantías. Ahora a probarlo. **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈8,6 s · OFERTA 3/3**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "En unas semanas les cuento cómo me fue. Les dejo el link donde yo lo conseguí en la página oficial acá abajo. **Eso es lo que quiero que entiendas. Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 9 (+ endcard reciclada)

**B-ROLL 1 · mano con el pote genérico de farmacia · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Close-up de la mano de una mujer sosteniendo un pote blanco de cápsulas con etiqueta lisa, sobre una mesa de madera; no mira a cámara, sólo la mano en cuadro. Luz de día. no text.
```
Veo:
```
Static camera. The hand tilts the white bottle slightly toward the lens, then holds still. No dialogue.
```

**B-ROLL 2 · manos mostrando la caja sellada de Mentra · va en el BLOQUE 3 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada a la mesa de madera sosteniendo la caja de cartón del frasco de gotero Mentra, sellada, de frente; no mira a cámara, sólo las manos en cuadro. Luz de día.
```
Veo:
```
Static camera. The hands turn the sealed box slightly to show its front, then hold still. No dialogue.
```

**B-ROLL 3 · manos abren la caja y sacan el frasco · va en el BLOQUE 4 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada sacando de una caja de cartón abierta el frasco de gotero Mentra; no mira a cámara, sólo las manos en cuadro, el frasco llena medio cuadro. Mesa de madera, luz de día.
```
Veo:
```
Static camera. The hands lift the dropper bottle out of the open box and hold it up. No dialogue.
```

**B-ROLL 4 · render 3d del frasco Mentra con gota rosa · va en el BLOQUE 4 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Render 3d de un frasco de gotero Mentra flotando sobre fondo oscuro liso, el gotero afuera con una gota rosa en la punta, reflejos dorados suaves, iluminación de estudio, de frente.
```
Veo:
```
Slow push-in. The bottle rotates slowly while a pink drop swells at the dropper tip. No dialogue.
```

**B-ROLL 5 · dos frascos Mentra junto a la ventana con sol · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de dos frascos de gotero Mentra apoyados uno al lado del otro sobre el alféizar de una ventana, luz solar de día entrando de costado, de frente; los frascos llenan medio cuadro.
```
Veo:
```
Static camera. Sunlight shifts slowly across the two bottles; dust motes drift in the beam. No dialogue.
```

**B-ROLL 6 · otra mujer sonríe y muestra el frasco a cámara · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Selfie: mujer argentina 42 años de pelo castaño oscuro y camisa a cuadros, de pie en un pasillo claro, sonríe y muestra a cámara el frasco de gotero Mentra; mira a cámara.
```
Veo:
```
Handheld POV. She smiles and raises the bottle toward the lens, then tilts it slightly. No dialogue.
```

**B-ROLL 7 · frasco Mentra sobre un pedestal de yeso · va en el BLOQUE 8 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up del frasco de gotero Mentra apoyado sobre un pedestal redondo de yeso crema, fondo liso beige suave, luz de estudio cálida, de frente; el frasco llena medio cuadro.
```
Veo:
```
Macro static shot. Soft light glides over the bottle's surface; nothing else moves. No dialogue.
```

**B-ROLL 8 · pasillo de depósito con pallets de cajas Mentra · va en el BLOQUE 11 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de pallets de cajas de cartón del frasco de gotero Mentra apiladas en un pasillo de depósito con estantes metálicos, las cajas llenan el cuadro, luz de tubos blanca, nadie en cuadro.
```
Veo:
```
Static camera. Dust drifts in the fluorescent light; the stacked boxes stay still. No dialogue.
```

**B-ROLL 9 · palma abierta con el frasco Mentra, cenital · va en el BLOQUE 13 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up cenital: la palma abierta de una mujer con el frasco de gotero Mentra apoyado, sobre un mantel de lino claro; no mira a cámara, sólo la mano en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Static camera. The fingers curl slowly around the bottle. No dialogue.
```

**B-ROLL 10 · endcard reciclada · va en el BLOQUE 13 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

### B-ROLL REUSADO (no se genera) · 1

| plano | reuso |
|---|---|
| **B-ROLL 11** · render 3d de las gotas bajo la lengua · va en el BLOQUE 9 | **REUSA:** `sublingual/3d/r70-ad5_pink-drops-soaking-under-tongue.mp4` (de banco, origen r70-ad5; distinto del sublingual de H29 · c2) · Gotas rosas que se absorben bajo la lengua, 3D. |

---

## H29 · c2 · 2 · "Ustedes me preguntaron mil veces qué estoy tomando para el pitido en el oído" · NIVEL PRODUCTO (avatar mujer 45-55, casual, selfie en el living)

Referencia **b37** · HABLA (45 % en cuadro, resto su voz sobre b-roll). · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b37.jpg`_ — b37 @ 2,0 s · Mujer hablando a cámara sosteniendo la caja de cartón de Meno (plano 1, 0,0-4,1 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — COMEDORCAJA

```
ugc, iphone selfie shot. Mujer argentina 45 años, pelo castaño claro, suéter gris, sentada a la mesa de un comedor, mano apoyada sobre una caja de cartón de Mentra; mira a cámara, sonriente. Luz de día. Plano medio corto.
```

### PROMPT DE IMAGEN (Nanobanana) — COMEDORFRASCO · derivada

```
Sobre «ComedorCaja»: frasco de gotero Mentra en la mano derecha, a la altura del pecho; la caja queda sobre la mesa.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | ComedorCaja | HOOK + DOLOR | **≈8,5 s** habla · 113 fonemas |
| 2 | ComedorCaja | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 3 | ComedorCaja | PRODUCTO 1/4 | **≈8,4 s** habla · 112 fonemas |
| 4 | ComedorCaja | PRODUCTO 2/4 | **≈8,8 s** habla · 117 fonemas |
| 5 | ComedorCaja | PRODUCTO 3/4 | **≈8,6 s** habla · 115 fonemas |
| 6 | ComedorCaja | PRODUCTO 4/4 | **≈8,4 s** habla · 112 fonemas |
| 7 | ComedorCaja | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 8 | ComedorCaja | OFERTA 1/4 | **≈8,4 s** habla · 112 fonemas |
| 9 | ComedorCaja | OFERTA 2/4 | **≈8,4 s** habla · 112 fonemas |
| 10 | ComedorCaja | OFERTA 3/4 | **≈8,4 s** habla · 112 fonemas |
| 11 | ComedorCaja | OFERTA 4/4 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK + DOLOR**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Ustedes me preguntaron mil veces qué estoy tomando para el pitido en el oído. Esto es lo que llegó esta semana. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Porque mientras uno espera, el pitido se instala, y cada mes cuesta más bajarlo. Bueno, acá está el paquete, llegó bien, sin golpes y sellado. **Así es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · PRODUCTO 1/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Adentro viene el frasco, muy lindo, se ve premium. Trae sesenta mililitros que te duran un mes completo, bastante bien. **No lo tomes a la ligera.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**4 · ≈8,8 s · PRODUCTO 2/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "En la etiqueta te muestra todo: oídos, equilibrio, descanso. Acompaña el riego del oído y te ayuda a descansar. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · PRODUCTO 3/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, B12, vitamina C y selenio. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 4/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Sin cafeína ni estimulantes. Son quince gotas debajo de la lengua a la mañana y quince a la noche y listo, así de simple. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRUEBA SOCIAL · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Lo pedí en la página oficial. Tardó unos días en llegarme, me pasaron el seguimiento y todo. **Y te lo digo con conocimiento de causa. Ojo con esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana volvés del trabajo y te recibe el mismo pitido. **Eso es lo que quiero que entiendas. Te lo digo en serio.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 2/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Está bueno porque si no notás que baja, tenés 60 días para pedir que te devuelvan todo el dinero. **Y esto le pasa a muchísima gente. De verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · OFERTA 3/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Y lo pedí con el dos por uno y envío gratis, ahora a probarlo. En unas semanas les cuento cómo me fue. **Lo digo con total tranquilidad. Sin vueltas.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**11 · ≈8,4 s · OFERTA 4/4 · imagen: ComedorFrasco**
```
[UGC SELFIE SHOT, FEMALE, 45, ARGENTINIAN.] Audioline: "Les dejo el link donde yo lo conseguí en la página oficial acá abajo. **Lo repito porque importa mucho. Y nadie te lo dice así de claro. Así de simple.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 15

**B-ROLL 1 · POV manos abren la caja del frasco · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer argentina 45 años sentada abriendo la caja de cartón del frasco de gotero Mentra sobre la mesa; no mira a cámara, sólo las manos. Comedor, luz de día.
```
Veo:
```
Handheld POV. Her hands lift the flaps of the cardboard box and open it slowly. No dialogue.
```

**B-ROLL 2 · el frasco sobre la mesa del comedor · va en el BLOQUE 3 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Close-up del frasco de gotero Mentra de pie sobre la mesa de un comedor, luz de día, fondo desenfocado con heladera plateada; el frasco llena medio cuadro.
```
Veo:
```
Static camera. Soft daylight shifts slowly across the glass of the bottle. No dialogue.
```

**B-ROLL 3 · frasco recostado con el gotero afuera · va en el BLOQUE 3 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Close-up del frasco de gotero Mentra recostado sobre una mesa de madera clara, el gotero afuera con líquido rosa en la punta; el frasco llena medio cuadro, luz de día.
```
Veo:
```
Static camera. The pink liquid glistens at the dropper tip while the bottle stays still. No dialogue.
```

**B-ROLL 4 · fila de cajas del frasco en una estantería · va en el BLOQUE 4 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Primer plano frontal de una estantería iluminada de una tienda con una fila de cajas de cartón del frasco de gotero Mentra apiladas, fondo desenfocado; las cajas llenan el cuadro.
```
Veo:
```
Static camera. Soft shop light flickers slightly along the row of boxes. No dialogue.
```

**B-ROLL 5 · render 3d del oído con la circulación · va en el BLOQUE 4**

Nanobanana:
```
Render 3d ultrarrealista del oído interno en corte: sangre con glóbulos rojos fluyendo por los capilares hacia la cóclea, luz cálida, fondo oscuro. no text.
```
Veo:
```
Slow push-in. Red blood cells flow steadily through the capillaries toward the cochlea. No dialogue.
```

**B-ROLL 6 · render 3d del oído: las ondas rojas se apagan · va en el BLOQUE 4**

Nanobanana:
```
Render 3d ultrarrealista del oído con ondas rojas del zumbido que se apagan y la cóclea pasando a un tono azul calmo, fondo oscuro. no text.
```
Veo:
```
Slow push-in. The red waves around the ear fade away and the cochlea glows a calm blue. No dialogue.
```

**B-ROLL 7 · ráfaga: hojas de ginkgo en un cuenco · va en el BLOQUE 5**

Nanobanana:
```
Hojas reales de ginkgo amarillo-verdosas cayendo dentro de un cuenco de cerámica blanca sobre una mesa, plano cenital, luz natural. no text.
```
Veo:
```
Static camera. Ginkgo leaves fall into the ceramic bowl one by one. No dialogue.
```

**B-ROLL 8 · ráfaga: manos pelan una banana (B6) · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, POV: close-up manos de mujer argentina 45 años de pie pelando una banana madura; no mira a cámara, sólo las manos. Cocina, luz de día. no text.
```
Veo:
```
Handheld POV. Her hands peel back the banana skin slowly. No dialogue.
```

**B-ROLL 9 · ráfaga: legumbres (B9) · va en el BLOQUE 5**

Nanobanana:
```
Lentejas y garbanzos crudos en montoncitos sobre una mesa de madera rústica, luz natural, plano cenital. no text.
```
Veo:
```
Static camera. A few lentils roll gently across the rustic wooden table. No dialogue.
```

**B-ROLL 10 · ráfaga: huevos (B12) · va en el BLOQUE 5**

Nanobanana:
```
Primer plano de dos huevos marrones enteros sobre una tabla de madera rústica, luz natural lateral, fondo de cocina desenfocado. no text.
```
Veo:
```
Static camera. One egg rolls slightly and settles against the other. No dialogue.
```

**B-ROLL 11 · ráfaga: naranja y nueces de Brasil (C y selenio) · va en el BLOQUE 5**

Nanobanana:
```
Una naranja cortada por la mitad y nueces de Brasil sobre una tabla de madera, luz natural, plano cenital. no text.
```
Veo:
```
Static camera, subtle motion. A drop of juice slides down the orange half. No dialogue.
```

**B-ROLL 12 · manos desenroscan el frasco · va en el BLOQUE 6 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie desenroscando la tapa del frasco de gotero Mentra en una cocina; no mira a cámara, sólo las manos en cuadro; el frasco llena medio cuadro.
```
Veo:
```
Static camera. Her hands twist off the cap of the bottle and lift the dropper slightly. No dialogue.
```

**B-ROLL 13 · POV manos con el frasco en el desayuno · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer argentina 45 años sentada sosteniendo el frasco de gotero Mentra junto a una taza de té y una tostada; no mira a cámara, sólo las manos. Mesa del desayuno, luz de mañana.
```
Veo:
```
Handheld POV. Her hands set the bottle down beside the cup and tostada. No dialogue.
```

**B-ROLL 14 · caja y frasco junto a lavanda con destellos · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Primer plano de la caja de cartón y el frasco de gotero Mentra sobre una mesa blanca junto a ramitas de lavanda, destellos de luz suaves, fondo claro desenfocado.
```
Veo:
```
Static camera. Soft sparkles of light drift over the box, the bottle and the lavender. No dialogue.
```

**B-ROLL 15 · frasco recostado sobre el paquete de envío · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Close-up del frasco de gotero Mentra recostado sobre un paquete de envío de cartón, el gotero al lado con líquido rosa; el frasco llena medio cuadro, luz de día.
```
Veo:
```
Static camera. The bottle stays still while the pink liquid glistens at the dropper tip. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 16** · 3D: gotas rosas bajo la lengua · va en el BLOQUE 6 | **DEL BANCO** (no se genera) — Una superficie rosada y húmeda muestra vasos sanguíneos visibles. |

### B-ROLL REUSADO (no se genera) · 3

| plano | reuso |
|---|---|
| **B-ROLL 17** · ráfaga: hojas de melisa · va en el BLOQUE 5 | **REUSA:** `c7-P14-MELISA` — B-ROLL 6 de H29 · c7 (de H29 · c7) · Se genera una sola vez, en H29 · c7. Mismas hojas de melisa sobre madera, luz de día. |
| **B-ROLL 18** · detalle de dos frascos en un estante · va en el BLOQUE 10 · **■ PRODUCTO MENTRA** | **REUSA:** `c1-P08-DOS-FRASCOS-VENTANA` — B-ROLL 5 de H29 · c1 (de H29 · c1) · Se genera una sola vez, en H29 · c1. Dos frascos lado a lado, de frente. Cambia la superficie (alféizar con sol en vez de estante). |
| **B-ROLL 19** · primer plano del frasco sobre la mesa · va en el BLOQUE 11 · **■ PRODUCTO MENTRA** | **REUSA:** `c4-P07-FRASCO-FLORERO` — B-ROLL 3 de H29 · c4 (de H29 · c4) · Se genera una sola vez, en H29 · c4. Frasco sobre mesa de madera junto a una ventana. Suma un florero al costado. |

---

## H29 · c3 · 3 · "Durante años me levanté con el pitido en el oído y me dije lo mismo" · NIVEL PROBLEMA (avatar mujer 45-55, pelo castaño, blusa de color, primer plano en su casa)

Referencia **b24** · HABLA (22 % en cuadro, resto su voz sobre b-roll). · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24.jpg`_ — b24 @ 6,1 s · Mujer de blusa verde hablando directamente a cámara (plano 4, 5,5-6,7 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 5,5 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P01-ACOSTADA-DESPIERTA.jpg`_ — **B-ROLL 1** · mujer acostada despierta, mano al oído · b24 @ 1,35 s (0-2,7 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P02-DESPERTADOR.jpg`_ — **B-ROLL 2** · manos apagando el despertador · b24 @ 3,4 s (2,7-4,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P03-POV-TECHO.jpg`_ — **B-ROLL 3** · POV desde la cama mirando el techo · b24 @ 4,8 s (4,1-5,5 s)

### PROMPT DE IMAGEN (Nanobanana) — PAREDLISA

```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas, remera verde oscura, de pie frente a una pared lisa gris beige; manos vacías; mira a cámara, expresiva. Luz de día. Plano medio corto.
```

### PROMPT DE IMAGEN (Nanobanana) — PAREDFRASCO · derivada

```
Sobre «ParedLisa»: frasco de gotero Mentra en la mano izquierda, a la altura del pecho, sonriente.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | ParedLisa | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 2 | ParedLisa | DOLOR 1/4 | **≈8,5 s** habla · 113 fonemas |
| 3 | ParedLisa | DOLOR 2/4 | **≈8,6 s** habla · 114 fonemas |
| 4 | ParedLisa | DOLOR 3/4 | **≈8,4 s** habla · 112 fonemas |
| 5 | ParedLisa | DOLOR 4/4 | **≈8,9 s** habla · 119 fonemas |
| 6 | ParedLisa | DOLOR + SEMILLA DE CONSECUENCIA | **≈8,9 s** habla · 119 fonemas |
| 7 | ParedLisa | PRODUCTO | **≈8,7 s** habla · 116 fonemas |
| 8 | ParedLisa | PRUEBA SOCIAL + OFERTA | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK + DOLOR**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Durante años me levanté con el pitido en el oído y me dije lo mismo. Habré dormido mal. Ayer dormí poco, por eso me zumba. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,5 s · DOLOR 1/4**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Hoy me voy a acostar más temprano. Dormir poco no tiene que ser necesariamente la causa. **Esto lo tendría que saber todo el mundo. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,6 s · DOLOR 2/4**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "De madrugada sube el cortisol y le llega menos sangre al oído. Por eso aparece el pitido al despertarte. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 3/4**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Voy a tomar menos café antes de dormir. Tampoco es solo el café. La causa puede estar relacionada con lo que pasa por adentro. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,9 s · DOLOR 4/4**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Tener el cortisol alto de noche puede hacer que le llegue menos sangre al oído, independientemente de lo que tomes. Supongo que es la edad y hay que aceptarlo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,9 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "No. La poca sangre que le llega al oído puede influir en el zumbido y en el descanso. Y mientras tanto el pitido se instala, y cada mes cuesta más bajarlo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,7 s · PRODUCTO · imagen: ParedFrasco**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Me levanto diferente. El pitido al despertarme pesa cada vez menos. Quince gotas a la mañana y quince a la noche. Sin cafeína ni estimulantes. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRUEBA SOCIAL + OFERTA · imagen: ParedFrasco**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Garantía de 60 días. Link acá abajo. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 19

**B-ROLL 1 · mujer acostada despierta, mano al oído · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada de costado en la cama, mano junto al oído, no mira a cámara, cansada. Dormitorio, luz suave de mañana. no text.
```
Veo:
```
Static camera. She shifts on the pillow and touches her ear, eyes tired. No dialogue.
```

**B-ROLL 2 · manos apagando el despertador · va en el BLOQUE 1**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada apagando un despertador sobre la mesita de luz, junto a un vaso de agua; no mira a cámara, sólo las manos en cuadro. Luz de mañana. no text.
```
Veo:
```
Static camera. A hand reaches in, switches off the alarm clock and rests on the nightstand. No dialogue.
```

**B-ROLL 3 · POV desde la cama mirando el techo · va en el BLOQUE 1**

Nanobanana:
```
ugc, POV desde la cama, plano abierto: se ve el techo del dormitorio y la persiana entreabierta, una mano sobre la sábana arrugada. Luz gris de mañana, almohada hundida. no text.
```
Veo:
```
Handheld POV. The view drifts slightly toward the blinds while the hand tightens on the sheet. No dialogue.
```

**B-ROLL 4 · manos acomodando la almohada · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie acomodando la almohada y alisando el acolchado de una cama, dormitorio ordenado; no mira a cámara, sólo las manos en cuadro. Luz cálida de tarde. no text.
```
Veo:
```
Static camera. The hands plump the pillow and smooth the quilt. No dialogue.
```

**B-ROLL 5 · POV sentada en el borde de la cama · va en el BLOQUE 2**

Nanobanana:
```
ugc, POV, plano abierto, de una mujer sentada en el borde de la cama: manos sobre los muslos, pies descalzos en la alfombra, mirando hacia abajo. Dormitorio, luz de día. no text.
```
Veo:
```
Handheld POV. The hands press on the knees, a tired sigh makes the frame sink slightly. No dialogue.
```

**B-ROLL 6 · render 3d del oído con poca sangre llegando · va en el BLOQUE 3**

Nanobanana:
```
Render 3d ultrarrealista: corte del oído humano de perfil con el oído interno, vasos finos casi vacíos de sangre y un resplandor rojo tenue del zumbido; fondo oscuro. no text.
```
Veo:
```
Slow push-in. Render 3d: a few red blood cells trickle through the thin vessels toward the inner ear while a faint red glow pulses. No dialogue.
```

**B-ROLL 7 · mujer en bata frente al espejo del baño · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, en bata de baño, de pie en el baño frente al espejo, mano junto al oído, no mira a cámara, preocupada. Luz de mañana. no text.
```
Veo:
```
Static camera. She studies herself in the mirror and presses her fingers near the ear. No dialogue.
```

**B-ROLL 8 · cafetera goteando café · va en el BLOQUE 4**

Nanobanana:
```
ugc, iphone shot. Close-up de una cafetera de filtro goteando café en la jarra, sobre la mesada de una cocina, sin personas en cuadro. Luz de tarde, tono cálido. no text.
```
Veo:
```
Static camera. Coffee drips steadily into the glass pot as steam rises. No dialogue.
```

**B-ROLL 9 · mujer durmiendo con la lámpara encendida · va en el BLOQUE 4 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada en la cama durmiendo, ojos cerrados, no mira a cámara, cansada. Lámpara de mesita encendida, luz cálida en la cara. no text.
```
Veo:
```
Static camera, subtle motion. Her chest rises slowly while the lamp glows. No dialogue.
```

**B-ROLL 10 · manos tomando una taza junto a un vaso de agua · va en el BLOQUE 4**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer agarrando una taza de café junto a un vaso de agua sobre la mesa del comedor; no mira a cámara, sólo las manos en cuadro. Luz de día. no text.
```
Veo:
```
Static camera. The hand slides the cup away from the glass of water. No dialogue.
```

**B-ROLL 11 · render 3d de glóbulos rojos hacia el oído · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: pocos glóbulos rojos circulan lentamente por un capilar fino hacia el oído interno, con partículas doradas de cortisol alrededor; fondo oscuro azulado. no text.
```
Veo:
```
Slow push-in. Render 3d: red blood cells drift slowly through the capillary while golden particles swirl around them. No dialogue.
```

**B-ROLL 12 · mujer de pie en la cocina con una taza · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, de pie en la cocina sosteniendo una taza con ambas manos, no mira a cámara, resignada. Luz de día. no text.
```
Veo:
```
Static camera. She lifts the cup, hesitates and lowers it again. No dialogue.
```

**B-ROLL 13 · manos sirviendo té de una tetera · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sirviendo té de una tetera de vidrio en una taza sobre la mesa de la cocina; no mira a cámara, sólo las manos en cuadro. Luz de día. no text.
```
Veo:
```
Static camera. Tea pours into the cup and steam curls upward. No dialogue.
```

**B-ROLL 14 · mujer resignada en el sillón · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, recostada en el sillón del living, se incorpora con esfuerzo, no mira a cámara, resignada. Luz de tarde. no text.
```
Veo:
```
Static camera. She pushes herself up from the couch with a heavy sigh. No dialogue.
```

**B-ROLL 15 · render 3d de arteria con poco flujo hacia el oído · va en el BLOQUE 6**

Nanobanana:
```
Render 3d: interior de una arteria fina que lleva al oído, pocos glóbulos rojos pasando despacio, paredes rosadas, luz suave desde el fondo. no text.
```
Veo:
```
Slow push-in. Render 3d: the camera glides inside the vessel as only a few red cells pass by. No dialogue.
```

**B-ROLL 16 · mujer en el borde de la cama tapándose el oído · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, sentada en el borde de la cama, se tapa el oído con la mano, no mira a cámara, angustiada. Luz de día. no text.
```
Veo:
```
Static camera. She presses her hand over her ear and lowers her head. No dialogue.
```

**B-ROLL 17 · mujer despertando tranquila y estirándose · va en el BLOQUE 7 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada en la cama estirándose al despertar, sonriente, no mira a cámara, tranquila. Luz de ventana, dormitorio. no text.
```
Veo:
```
Static camera. She stretches her arms, smiles and relaxes into the pillow. No dialogue.
```

**B-ROLL 18 · frasco Mentra en toma de estudio · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up del frasco de gotero Mentra apoyado sobre fondo oscuro con luz lateral suave, de frente, el frasco llena medio cuadro.
```
Veo:
```
Macro static shot. Soft light slides across the bottle while it stays still. No dialogue.
```

**B-ROLL 19 · manos mostrando la caja del frasco · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sosteniendo la caja de cartón del frasco de gotero Mentra, girándola de frente; no mira a cámara, sólo las manos en cuadro. Mesa de madera.
```
Veo:
```
Handheld POV. The hands tilt the box toward the camera and turn it slowly. No dialogue.
```

### B-ROLL REUSADO (no se genera) · 1

| plano | reuso |
|---|---|
| **B-ROLL 20** · render 3d del oído con ondas rojas del zumbido · va en el BLOQUE 6 | **REUSA:** `otros/varios/r66-c3_red-wave-thickens-slowly.mp4` (de banco, origen r66-c3 (entró a 14,6 s)) · Cóclea con la onda roja que se engrosa. |

---

## H29 · c4 · 4 · "Hoy vamos a hablar de lo que nadie te dice, lo que todos te ocultan" · NIVEL PROBLEMA (avatar mujer 45-55, plano medio en un patio o balcón)

Referencia **b29** · HABLA (57 % en cuadro). · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b29.jpg`_ — b29 @ 2,8 s · Mujer en patio hablando a cámara sosteniendo el frasco del producto (plano 1, 0,0-5,5 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — PATIOFRASCO

```
ugc, iphone shot. Mujer argentina 45 años, pelo castaño, camisa celeste, de pie en un patio con pared de ladrillo blanca y macetas; frasco de gotero Mentra en la mano izquierda; mira a cámara. Luz de día. Plano medio.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | PatioFrasco | HOOK | **≈8,6 s** habla · 115 fonemas |
| 2 | PatioFrasco | DOLOR 1/2 | **≈8,7 s** habla · 116 fonemas |
| 3 | PatioFrasco | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | PatioFrasco | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | PatioFrasco | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,5 s** habla · 113 fonemas |
| 6 | PatioFrasco | PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 7 | PatioFrasco | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 8 | PatioFrasco | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Hoy vamos a hablar de lo que nadie te dice, lo que todos te ocultan. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,7 s · DOLOR 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Si llevás meses con el pitido en el oído que no baja, el mal humor de todos los días y las noches sin dormir que no ceden y seguís sin hacer nada al respecto," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "el problema no es la información. La tenés. **Y te lo digo con conocimiento de causa. Es algo que casi nadie te explica. Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "El problema es que seguís esperando el momento perfecto mientras al oído le sigue llegando menos sangre de la que necesita. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y mientras tanto el pitido se instala, y cada mes cuesta más bajarlo. Mentra trabaja sobre esa causa, no sobre el síntoma. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Los cambios son graduales pero se sostienen porque acompañan el riego del oído, sin cafeína ni estimulantes. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. Si seguís esperando que se vaya solo, esta noche te acostás con el mismo pitido. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y hoy tenemos el dos por uno con envío gratis. El único paso que falta es animarte. Tocá clic. **Eso es lo que quiero que entiendas. Fijate bien en esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 4

**B-ROLL 1 · selfie en el espejo, se toca el oído cansada · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot, selfie mirror shot. Mujer argentina 45 años, pelo oscuro, remera gris, de pie frente al espejo con un celular, se toca el oído; no mira a cámara, cansada. no text.
```
Veo:
```
Static camera. She presses two fingers against her ear and sighs, eyes on her own reflection. No dialogue.
```

**B-ROLL 2 · mujer en bata se toca la cara frente al espejo del baño · va en el BLOQUE 4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 60 años de pelo castaño oscuro hacia atrás, en bata blanca de toalla, de pie en un baño de azulejos frente al espejo, se toca la cara; no mira a cámara, angustiada. no text.
```
Veo:
```
Static camera. She touches her cheek and then her ear, studying her reflection with a worried look. No dialogue.
```

**B-ROLL 3 · frasco Mentra sobre la mesa junto a un florero · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up del frasco de gotero Mentra sobre una mesa de madera junto a un florero de vidrio con flores blancas, de frente, luz de ventana de día; el frasco llena medio cuadro.
```
Veo:
```
Macro static shot. Window light softly shifts across the bottle and the flowers. No dialogue.
```

**B-ROLL 4 · mujer tranquila frente al espejo de cuerpo entero · va en el BLOQUE 6**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 48 años, pelo castaño con canas, remera blanca, de pie frente al espejo de un dormitorio, se acomoda el pelo tras la oreja; no mira a cámara, serena. no text.
```
Veo:
```
Static camera. She tucks her hair behind her ear and breathes out with a calm smile. No dialogue.
```

### B-ROLL REUSADO (no se genera) · 1

| plano | reuso |
|---|---|
| **B-ROLL 5** · dos frascos Mentra sobre mármol · va en el BLOQUE 8 · **■ PRODUCTO MENTRA** | **REUSA:** `c1-P08-DOS-FRASCOS-VENTANA` — B-ROLL 5 de H29 · c1 (de H29 · c1) · Se genera una sola vez, en H29 · c1. Dos frascos lado a lado, de frente. Cambia la superficie (alféizar con sol en vez de mármol). |

---

## H29 · c5 · 5 · "Logré bajar el pitido en el oído en solo dos meses" · NIVEL PROBLEMA (avatar mujer rubia 45-55, a cámara en su casa)

Referencia **b41** · HABLA (33 % en cuadro, resto su voz sobre b-roll). · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41.jpg`_ — b41 @ 9,2 s · Mujer rubia en top negro hablando a cámara en su habitación (plano 4, 8,6-9,7 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 8,6 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P01-PERFIL-VENTANA.jpg`_ — **B-ROLL 1** · mujer rubia de perfil con la mano en el oído · b41 @ 1,4 s (0-2,8 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P02-BORDE-CAMA-SONRIENTE.jpg`_ — **B-ROLL 2** · mujer rubia sentada en la cama, descansada · b41 @ 3,9 s (2,8-5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P03-FRENTE-OIDOS-TAPADOS.jpg`_ — **B-ROLL 3** · mujer rubia de frente tapándose los oídos · b41 @ 6,8 s (5-8,6 s)

### PROMPT DE IMAGEN (Nanobanana) — DORMITORIORUBIA

```
ugc, iphone shot. Mujer argentina 45 años, rubia de pelo corto tipo bob, top deportivo negro, de pie en un dormitorio con cama y lámpara de mimbre; manos vacías; mira a cámara. Luz de día. Plano medio.
```

### PROMPT DE IMAGEN (Nanobanana) — DORMITORIOFRASCO · derivada

```
Sobre «DormitorioRubia»: frasco de gotero Mentra en la mano derecha, a la altura del pecho, sonriente.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DormitorioRubia | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | DormitorioRubia | DOLOR 1/3 | **≈8,4 s** habla · 112 fonemas |
| 3 | DormitorioRubia | DOLOR 2/3 | **≈8,4 s** habla · 112 fonemas |
| 4 | DormitorioRubia | DOLOR 3/3 | **≈8,5 s** habla · 113 fonemas |
| 5 | DormitorioRubia | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 6 | DormitorioRubia | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | DormitorioRubia | PRODUCTO 2/2 | **≈8,6 s** habla · 115 fonemas |
| 8 | DormitorioRubia | PRUEBA SOCIAL 1/2 | **≈8,5 s** habla · 113 fonemas |
| 9 | DormitorioRubia | PRUEBA SOCIAL 2/2 | **≈8,4 s** habla · 112 fonemas |
| 10 | DormitorioRubia | PRUEBA SOCIAL + OFERTA | **≈8,7 s** habla · 116 fonemas |
| 11 | DormitorioRubia | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Logré bajar el pitido en el oído en solo dos meses y por fin vuelvo a dormir de corrido. **Esto lo tendría que saber todo el mundo. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/3**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "A partir de los 40 empecé a escuchar el zumbido muchísimo más fuerte, sobre todo de noche. **Es una de esas cosas que conviene saber. Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/3**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Dormía con ruido blanco y hasta tomaba ginkgo de farmacia, pero este pitido en el oído no se me iba con nada. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,5 s · DOLOR 3/3**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Ya no seguía las charlas y me sentía de mal humor todo el tiempo. Mi cuerpo simplemente dejó de responder. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y mientras tanto el pitido se instala, y cada mes cuesta más bajarlo. **Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Hasta que una amiga me dijo que no era culpa mía sino de la poca sangre que le llega al oído. **Lo digo con total tranquilidad. Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,6 s · PRODUCTO 2/2 · imagen: DormitorioFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Me recomendó estas gotas de Mentra y a las dos semanas ya noté la diferencia. **Lo repito porque importa mucho. Y nadie te lo dice así de claro. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRUEBA SOCIAL 1/2 · imagen: DormitorioFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Dormía muchísimo mejor, tenía menos ansiedad y bastante más calma mental. **Esto conviene tenerlo claro. Es algo que se repite muchísimo. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · PRUEBA SOCIAL 2/2 · imagen: DormitorioFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "A las pocas semanas ya lo empecé a notar en el silencio, el pitido estaba más bajo y la molestia por fin empezaba a aflojar. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,7 s · PRUEBA SOCIAL + OFERTA · imagen: DormitorioFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Hoy, a los 2 meses, pesa cada vez menos, y todo esto sin cambiar nada más. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,4 s · OFERTA · imagen: DormitorioFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Así que si vos también querés bajar el pitido en el oído tenés que probar estas gotas sí o sí. **Mirá lo que te estoy diciendo. No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 13

**B-ROLL 1 · mujer rubia de perfil con la mano en el oído · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de perfil junto a la ventana del dormitorio, mano en el oído, no mira a cámara, cansada. no text.
```
Veo:
```
Static camera. She stands in profile and presses her fingers against her ear, tired. No dialogue.
```

**B-ROLL 2 · mujer rubia sentada en la cama, descansada · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, sentada en el borde de la cama, estira los brazos, sonriente, no mira a cámara, tranquila. Dormitorio, luz de mañana. no text.
```
Veo:
```
Static camera. She stretches her arms, smiles and exhales, rested. No dialogue.
```

**B-ROLL 3 · mujer rubia de frente tapándose los oídos · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de frente en el dormitorio, se tapa ambos oídos con las manos, no mira a cámara, agobiada. no text.
```
Veo:
```
Static camera. She presses both hands over her ears and squeezes her eyes shut. No dialogue.
```

**B-ROLL 4 · POV mesita de luz con ruido blanco y un pote · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Close-up POV: parlante redondo de ruido blanco apoyado sobre una mesita de luz, una mano lo enciende, junto a un pote de cápsulas sin marca y una lámpara de mimbre. Luz tenue. no text.
```
Veo:
```
Handheld POV. The hand sets the speaker down beside the tub of capsules. No dialogue.
```

**B-ROLL 5 · selfie en espejo de cuerpo entero, mano en el oído · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot, selfie mirror shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie frente a un espejo de cuerpo entero, mano en el oído, no mira a cámara, cansada. no text.
```
Veo:
```
Static camera. She studies her reflection and touches her ear, defeated. No dialogue.
```

**B-ROLL 6 · mujer rubia de perfil frotándose las sienes · va en el BLOQUE 4 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de perfil frente al ropero, se frota las sienes, no mira a cámara, molesta. Dormitorio de día. no text.
```
Veo:
```
Static camera. She rubs her temples and shakes her head, irritated. No dialogue.
```

**B-ROLL 7 · mujer rubia con la mano en el pecho, aliviada · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Plano medio: mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie en el dormitorio, mano en el pecho, no mira a cámara, aliviada. Luz de día. no text.
```
Veo:
```
Static camera. She lets out a long breath, hand on her chest, relieved. No dialogue.
```

**B-ROLL 8 · mujer rubia durmiendo serena de costado · va en el BLOQUE 8 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, acostada de costado en la cama durmiendo, ojos cerrados, no mira a cámara, serena. Dormitorio con lámpara de mimbre apagada. no text.
```
Veo:
```
Static camera, subtle motion. Her breathing is slow and steady as the morning light grows. No dialogue.
```

**B-ROLL 9 · mujer rubia de perfil escuchando el silencio · va en el BLOQUE 9 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie y de perfil en el living, ojos cerrados, no mira a cámara, serena. Luz de día. no text.
```
Veo:
```
Static camera. She closes her eyes and breathes in, a calm smile forming. No dialogue.
```

**B-ROLL 10 · mujer rubia sonriendo a cámara en el living · va en el BLOQUE 9 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie junto a la ventana del living, sonriente, mira a cámara, tranquila. Luz de día. no text.
```
Veo:
```
Static camera, subtle motion. She smiles softly to the camera and nods slightly. No dialogue.
```

**B-ROLL 11 · mujer rubia leyendo en el sillón, living silencioso · va en el BLOQUE 9 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, sentada en el sillón de un living leyendo un libro, no mira a cámara, relajada. Luz suave de tarde. no text.
```
Veo:
```
Static camera. She turns a page and looks up with a calm smile. No dialogue.
```

**B-ROLL 12 · mujer rubia con una taza mirando por la ventana · va en el BLOQUE 10 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie en la cocina con una taza de té, mirando por la ventana, no mira a cámara, tranquila. Luz de día. no text.
```
Veo:
```
Static camera. She sips from the cup and gazes out the window, at ease. No dialogue.
```

**B-ROLL 13 · manos abriendo las cortinas del dormitorio · va en el BLOQUE 10**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie abriendo las cortinas de un dormitorio por la mañana, luz entrando; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Static camera. The hands draw the curtains open and sunlight floods in. No dialogue.
```

---

## H29 · c6 · 6 · "Hace unos meses me hacía la misma pregunta todos los días" · NIVEL PRODUCTO (avatar mujer 45-55, casual, en la cocina con el mate a la vista)

Referencia **b36** · HABLA (60 % en cuadro). · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b36.jpg`_ — b36 @ 2,2 s · Mujer en la cocina hablando a cámara y sosteniendo el frasco del producto (plano 1, 0,0-4,5 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — COCINAFRASCO

```
ugc, iphone shot. Mujer argentina 45 años, pelo castaño oscuro, sweater beige y jeans, de pie en una cocina con mate sobre la mesada; frasco de gotero Mentra en la mano izquierda; mira a cámara. Luz de día. Plano medio.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | CocinaFrasco | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | CocinaFrasco | HOOK + DOLOR | **≈8,5 s** habla · 113 fonemas |
| 3 | CocinaFrasco | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | CocinaFrasco | PRODUCTO 2/2 | **≈8,6 s** habla · 115 fonemas |
| 5 | CocinaFrasco | PRUEBA SOCIAL 1/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | CocinaFrasco | PRUEBA SOCIAL 2/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | CocinaFrasco | BAJADA + OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Hace unos meses me hacía la misma pregunta todos los días. ¿Realmente estas gotas me van a ayudar con el pitido en el oído? **Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,5 s · HOOK + DOLOR**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Hoy tengo la respuesta. Y mientras dudaba, el pitido se instalaba, y cada mes costaba más bajarlo. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Mentra no es un suplemento genérico. Está formulado específicamente para el zumbido en el oído y trabaja sobre el riego del oído. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,6 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Ayuda a bajar la ansiedad y acompaña a los nervios de fondo. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRUEBA SOCIAL 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "En las primeras semanas, el pitido empieza a bajar, la molestia empieza a aflojarse, el zumbido empieza a ceder de a poco. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRUEBA SOCIAL 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "No de golpe, de forma gradual y sostenida. Quince gotas a la mañana y quince a la noche. Sin cafeína ni estimulantes. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · BAJADA + OFERTA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Garantía de 60 días. Hacé clic. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 3

**B-ROLL 1 · mujer a la mesa de la cocina, mano junto al oído · va en el BLOQUE 1**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años de pelo canoso recogido y blusa beige, sentada a la mesa de madera de una cocina, mano junto al oído; no mira a cámara, resignada. no text.
```
Veo:
```
Static camera. She rubs the area near her ear, then lowers her hand with a tired sigh. No dialogue.
```

**B-ROLL 2 · mujer en el sillón se tapa el oído por el zumbido · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 55 años, pelo canoso, blusa blanca, sentada en un sillón, ojos cerrados, se tapa el oído con la mano; no mira a cámara, molesta. no text.
```
Veo:
```
Static camera. She covers her ear with her palm and winces, eyes closed. No dialogue.
```

**B-ROLL 3 · render 3d del oído con los nervios que se calman · va en el BLOQUE 4**

Nanobanana:
```
Render 3d del oído interno en corte, con los nervios resaltados en celeste suave y ondas rojas del zumbido que se apagan; fondo oscuro liso, vista de frente. no text.
```
Veo:
```
Slow push-in. The red sound waves fade as the nerves glow a calm blue. No dialogue.
```

### B-ROLL REUSADO (no se genera) · 1

| plano | reuso |
|---|---|
| **B-ROLL 4** · mujer aliviada se acomoda el pelo tras la oreja · va en el BLOQUE 5 | **REUSA:** `c4-P09-ESPEJO-DORMITORIO` — B-ROLL 4 de H29 · c4 (de H29 · c4) · Se genera una sola vez, en H29 · c4. Mujer serena que se acomoda el pelo tras la oreja, dormitorio. Remera blanca y 48 años en vez de musculosa y 50. |

---

## H29 · c7 · 7 · "Me lo recomendó mi amiga, mi cuñada, hasta una desconocida en Facebook" (unboxing) · NIVEL PRODUCTO (avatar mujer 45-55, selfie en su casa con la caja en la mano)

Referencia **b40** · HABLA (42 % en cuadro, resto su voz sobre b-roll). · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b40.jpg`_ — b40 @ 1,7 s · Mujer hablando a cámara en su cocina señalando la caja de Meno (plano 1, 0,0-3,4 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — COCINACAJA

```
ugc, iphone selfie shot. Mujer argentina 46 años, pelo castaño con mechas, suéter beige, sentada a una mesa en una cocina; caja de cartón de Mentra cerrada sobre la mesa; mira a cámara, sonriente. Luz de día. Plano medio corto.
```

### PROMPT DE IMAGEN (Nanobanana) — MESAFRASCO · derivada

```
Sobre «CocinaCaja»: frasco de gotero Mentra en la mano derecha, a la altura del pecho; la caja queda abierta sobre la mesa.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | CocinaCaja | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 2 | CocinaCaja | DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 3 | CocinaCaja | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 4 | CocinaCaja | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 5 | CocinaCaja | PRODUCTO 3/3 | **≈8,5 s** habla · 113 fonemas |
| 6 | CocinaCaja | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 7 | CocinaCaja | PRUEBA SOCIAL + OFERTA | **≈8,5 s** habla · 113 fonemas |
| 8 | CocinaCaja | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 9 | CocinaCaja | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK + DOLOR**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Me lo recomendó mi amiga, me lo recomendó mi cuñada, me lo recomendó hasta una desconocida en un grupo de Facebook. Así que lo pedí. **Ojo con esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Vamos a abrirlo. Porque mientras uno espera, el pitido se instala, y cada mes cuesta más bajarlo. Bueno, acá está el paquete. **Pensalo un segundo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · PRODUCTO 1/3 · imagen: MesaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Llegó bien, sin golpes y sellado. Adentro viene el frasco. Muy lindo, se ve premium. Trae sesenta mililitros, que te duran un mes completo. **Te juro.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO 2/3 · imagen: MesaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Bastante bien. En la etiqueta te muestra todo: oídos, equilibrio, descanso. Acompaña el riego del oído y te ayuda a descansar. **Es un punto clave.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO 3/3 · imagen: MesaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, B12, vitamina C y selenio. Sin cafeína ni estimulantes. **Así es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL · imagen: MesaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Son quince gotas debajo de la lengua a la mañana y quince a la noche y listo, así de simple. Lo pedí en la página oficial. **Es importante que lo sepas.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · PRUEBA SOCIAL + OFERTA · imagen: MesaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Tardó unos días en llegarme. Me pasaron el seguimiento y todo. Si seguís esperando que se vaya solo, llegás a las fiestas con el mismo pitido. **Posta.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/2 · imagen: MesaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Está bueno porque si no notás que baja, tenés 60 días para pedir que te devuelvan todo el dinero. Y lo pedí con el dos por uno y envío gratis." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 2/2 · imagen: MesaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] Audioline: "Ahora a probarlo, en unas semanas les cuento cómo me fue. Les dejo el link donde yo lo conseguí en la página oficial acá abajo. **Te lo digo en serio.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 18

**B-ROLL 1 · celular con un grupo de Facebook de mujeres que recomiendan · va en el BLOQUE 1**

Nanobanana:
```
ugc, iphone shot. Close-up de pantalla de celular con un grupo de Facebook, mensajes de mujeres recomendando, sostenido por una mano en una cocina; sin cara en cuadro. Luz de día. no text.
```
Veo:
```
Static camera. A thumb scrolls slowly through the group feed on the phone. No dialogue.
```

**B-ROLL 2 · POV manos abriendo la caja del frasco · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer argentina 46 años sentada abriendo la caja de cartón del frasco de gotero Mentra; no mira a cámara, sólo las manos. Mesa de madera de cocina-comedor, luz de día.
```
Veo:
```
Handheld POV. Her hands lift the lid of the cardboard box and open it to reveal the bottle inside. No dialogue.
```

**B-ROLL 3 · POV manos girando el frasco para mostrar el tamaño · va en el BLOQUE 3 · ■ DERIVADA de B-ROLL 2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «B-ROLL 2»: la caja ya está abierta y las manos sostienen el frasco de gotero Mentra sacado de la caja, a la altura del pecho.
```
Veo:
```
Handheld POV. Her hands slowly turn the bottle to show its size, then set it on the wooden table. No dialogue.
```

**B-ROLL 4 · plano detalle publicitario del frasco · va en el BLOQUE 4 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Primer plano publicitario del frasco de gotero Mentra de frente sobre una mesa blanca iluminada, fondo suave desenfocado de cocina; el frasco llena medio cuadro. Luz de estudio cálida.
```
Veo:
```
Macro static shot. The bottle stays still while a soft light slides across its label. No dialogue.
```

**B-ROLL 5 · render 3d de una silueta de mujer con el oído en calma · va en el BLOQUE 4**

Nanobanana:
```
Render 3d de una silueta de mujer de frente, semitransparente, con la zona de los oídos iluminada en azul tranquilo y los hombros relajados, fondo oscuro. no text.
```
Veo:
```
Slow push-in. The ear areas glow softly and the silhouette's shoulders relax slightly. No dialogue.
```

**B-ROLL 6 · ráfaga: hojas de melisa · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up de hojas frescas de melisa sobre una tabla de madera, de frente, luz de día de cocina. no text.
```
Veo:
```
Static camera. The leaves tremble slightly in the light. No dialogue.
```

**B-ROLL 7 · ráfaga: hojas de ginkgo · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up de hojas verdes de ginkgo en forma de abanico sobre una mesa rústica, luz de día suave, de arriba. no text.
```
Veo:
```
Static camera. A fan-shaped leaf quivers slightly. No dialogue.
```

**B-ROLL 8 · ráfaga: bananas (vitamina B6) · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up de dos bananas maduras sobre una mesada de cocina, de frente, luz de día. no text.
```
Veo:
```
Static camera. The bananas stay still while the light shifts slightly. No dialogue.
```

**B-ROLL 9 · ráfaga: lentejas en cuenco (vitamina B9) · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up de un cuenco de cerámica lleno de lentejas crudas sobre una mesa de madera clara, de arriba, luz de día. no text.
```
Veo:
```
Static camera. A hand drags a spoon through the lentils. No dialogue.
```

**B-ROLL 10 · ráfaga: huevos en un cuenco (vitamina B12) · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up de huevos marrones dentro de un cuenco de cerámica sobre una mesa de cocina, de frente, luz de día. no text.
```
Veo:
```
Static camera. A hand sets one more egg gently into the bowl. No dialogue.
```

**B-ROLL 11 · ráfaga: naranja y nueces de Brasil (vitamina C y selenio) · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up de una naranja partida al medio junto a nueces de Brasil sobre una tabla de cocina, de frente, luz de día. no text.
```
Veo:
```
Static camera. The cut orange glistens while the light shifts slightly. No dialogue.
```

**B-ROLL 12 · render 3d del frasco girando · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Render 3d publicitario del frasco de gotero Mentra girando sobre una superficie reflectante, fondo degradé oscuro con luz suave; el frasco llena medio cuadro.
```
Veo:
```
Slow push-in. The bottle rotates slowly, light gliding over its glass. No dialogue.
```

**B-ROLL 13 · mujer desayunando con el frasco junto a la taza · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 46 años sentada a la mesa de la cocina, desayuna con una taza de café, frasco de gotero Mentra junto a la taza, no mira a cámara, tranquila. Luz de día.
```
Veo:
```
Static camera. She sips her coffee calmly and sets the cup down beside the bottle. No dialogue.
```

**B-ROLL 14 · frasco con el gotero afuera sobre la mesa, de arriba · va en el BLOQUE 6 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Plano cenital del frasco de gotero Mentra sobre una mesa de madera con el gotero afuera, apoyado en un plato blanco, líquido rosa; el frasco llena medio cuadro. Luz de día.
```
Veo:
```
Static camera. The bottle stays still while soft daylight shifts across the table. No dialogue.
```

**B-ROLL 15 · caja y frasco sobre la mesa iluminada del comedor · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de la caja de cartón del frasco de gotero Mentra y el frasco al lado, sobre la mesa de madera de un comedor con ventanal; el frasco llena medio cuadro. Luz de día.
```
Veo:
```
Static camera. Daylight shifts slowly across the box and the bottle, which stay still. No dialogue.
```

**B-ROLL 16 · dos frascos y caja sobre un podio (2x1) · va en el BLOQUE 8 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Close-up, render publicitario de dos frascos de gotero Mentra y su caja de cartón sobre un podio de piedra clara, fondo liso suave, luz de estudio; los frascos llenan medio cuadro.
```
Veo:
```
Static camera. A soft light sweeps slowly across the two bottles on the pedestal. No dialogue.
```

**B-ROLL 17 · mujer tranquila con un vaso de agua y el frasco en la mesa · va en el BLOQUE 9 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada a la mesa sosteniendo un vaso de agua, frasco de gotero Mentra sobre la mesa, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Luz de día.
```
Veo:
```
Static camera. She lifts the glass of water slowly, glancing at the bottle on the table. No dialogue.
```

**B-ROLL 18 · POV manos enroscando el gotero del frasco · va en el BLOQUE 9 · ■ DERIVADA de B-ROLL 2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «B-ROLL 2»: las manos sostienen el frasco de gotero Mentra y enroscan el gotero, a la altura del pecho, sin la caja.
```
Veo:
```
Handheld POV. Her hands screw the dropper back onto the bottle and hold it toward the camera. No dialogue.
```

### B-ROLL REUSADO (no se genera) · 2

| plano | reuso |
|---|---|
| **B-ROLL 19** · render 3d de la circulación que llega al oído · va en el BLOQUE 4 | **REUSA:** `c2-P09-OIDO-CIRCULACION` — B-ROLL 5 de H29 · c2 (de H29 · c2) · Se genera una sola vez, en H29 · c2. Glóbulos rojos fluyendo hacia el oído interno, 3D. |
| **B-ROLL 20** · render 3d de la cóclea con ondas rojas que se calman · va en el BLOQUE 4 | **REUSA:** `c6-P06-RENDER-OIDO-NERVIOS` — B-ROLL 3 de H29 · c6 (de H29 · c6) · Se genera una sola vez, en H29 · c6. 3D del oído interno con las ondas rojas que se apagan. Suma los nervios en celeste. |

---

## ESTADO DE LOS CONTROLES

### qa_reno (16-10): TANDA OK — los 5 controles en verde

- **H29** — qa_tanda 8/8 · qa_cruzado sin repetidas · sync_bloques 67/67 · qa_prompts_imagen 101/101 · qa_coherencia 7/7 · planos_vs_prompts OK.
- Declarado (texto del cliente): léxico (dosis, «riego del oído», lista de activos, «dos por uno», «60 días») · excepción de variedad: réplica fiel de 7 winners, el formato lo dan sus videos.

