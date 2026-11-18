# MENTRA — H70 · c2 · pizarra faceless en bloques de 10 s

H70 c2 (réplica de **P03**) rehecho como **PIZARRA FACELESS = a-roll** (Leandro 06-11): 6 bloques de Veo de **10 s** con la voz de un hombre de 50, nadie en cuadro salvo la mano que señala. Texto del cliente verbatim.

> Gemelo del PDF `MENTRA-H70-C2-PIZARRA-10S-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué cambia** — Antes era voz en off sobre **19 clips de b-roll** (en MENTRA-H70-H73-PRODUCCION-FALTA). Esos 19 quedan **sin uso**: la pieza ahora son 6 bloques de a-roll y 7 imágenes.

**Imágenes** — **Madre = la pizarra EN BLANCO** (con la mano). Cada derivada trae el dibujo ya hecho: sobre la anterior cuando el dibujo sigue (efectos 1-3 → 4-5), sobre la madre cuando cambia entero (el círculo, las tildes, la flecha).

**La mano** — Sólo SEÑALA, nunca dibuja. Cada bloque dice qué señala, en orden («el óvalo 4 y después el 5»), y cierra con «no man on screen, just hand.»

**10 s** — Bloques de 10 s **sólo para este doc** (Leandro 06-11); el resto de H70 sigue en 8 s.

## LA PIEZA

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H70 · c2 | P03 | Pizarra faceless (sólo la mano) · voz hombre 50 | 7 imágenes + 6 bloques de 10 s |

**Qué es un bloque** — Un bloque = **un clip de Veo de 10 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es una derivada** — Se genera en Nanobanana SUBIENDO la imagen que dice «Sobre «…»»; el dibujo de antes queda igual y se suma sólo lo nuevo.

---

## H70 · c2 · 2 · de P03 — Cinco efectos dibujados en pizarra · NIVEL PROBLEMA (PIZARRA FACELESS: sólo la mano que señala + voz en off masculina)

Referencia **P03** · Problema. · **6 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/P03.jpg`_ — P03 @ 0,5 s · close-up manos de persona sosteniendo un círculo con bolígrafo blanco sobre superficie blanca, fondo blanco (plano 1 de 31).

### PROMPT DE IMAGEN (Nanobanana) — PIZARRA EN BLANCO

```
Plano frontal cerrado de una pizarra blanca de pared, ocupando todo el cuadro, COMPLETAMENTE EN BLANCO: sin ningún dibujo, letra, número ni marca. Desde abajo a la derecha entra SOLO una mano de hombre de unos 50 años con el dedo índice señalando, sin marcador ni nada en la mano; nadie en cuadro salvo la mano. Plano cerrado, frontal y perpendicular de la pizarra llenando el cuadro, luz pareja. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MUÑECO Y 5 · derivada

```
Sobre «Pizarra en blanco»: misma pizarra, encuadre, luz y mano. Se suma SOLO un dibujo: muñeco de palo al centro, rayitas en zigzag en MARCADOR ROJO saliendo de su oreja y un 5 grande arriba. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — EFECTOS 1-3 · derivada

```
Sobre «Muñeco y 5»: misma pizarra, encuadre, luz y mano. NADA SE REDIBUJA. Se suman SOLO tres óvalos alrededor del muñeco, numerados 1, 2 y 3: cama con luna, carita enojada, mesa con tres personitas. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — EFECTOS 4-5 · derivada

```
Sobre «Efectos 1-3»: misma pizarra, encuadre, luz y mano. NADA SE REDIBUJA. Se suman SOLO dos óvalos que cierran la ronda: el 4, una tele prendida; el 5, una carita resignada con ACOSTUMBRATE debajo. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — CÍRCULO · derivada

```
Sobre «Pizarra en blanco»: misma pizarra, encuadre, luz y mano. Pizarra borrada, con un DIBUJO nuevo a marcador negro: en fila, una cama con luna, una carita enojada, una mesa con personitas, una tele y una carita resignada, unidas por flechas curvas, y una flecha en MARCADOR ROJO que vuelve de la última a la primera. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — CINCO TILDES · derivada

```
Sobre «Pizarra en blanco»: misma pizarra, encuadre, luz y mano. Pizarra borrada, con un DIBUJO nuevo a marcador negro: cinco muñequitos de palo en columna, cada uno con una tilde en MARCADOR VERDE, el rótulo +5.000 arriba y, chiquito al costado, un frasco gotero dibujado sin ninguna letra. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — FLECHA ABAJO · derivada

```
Sobre «Pizarra en blanco»: misma pizarra, encuadre, luz y mano. Pizarra borrada, con un DIBUJO nuevo a marcador negro: el rótulo ACOSTUMBRATE tachado con una cruz en MARCADOR ROJO, debajo una flecha grande hacia abajo y, chiquito al costado, un frasco gotero dibujado sin ninguna letra. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 6 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Pizarra en blanco | HOOK | **≈10,9 s** habla · 145 fonemas |
| 2 | Pizarra en blanco | DOLOR 1/2 | **≈10,6 s** habla · 141 fonemas |
| 3 | Pizarra en blanco | DOLOR 2/2 | **≈10,5 s** habla · 140 fonemas |
| 4 | Pizarra en blanco | SEMILLA DE CONSECUENCIA | **≈10,5 s** habla · 140 fonemas |
| 5 | Pizarra en blanco | PRUEBA SOCIAL + OFERTA | **≈10,8 s** habla · 143 fonemas |
| 6 | Pizarra en blanco | OFERTA | **≈10,6 s** habla · 141 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈10,9 s · HOOK**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El zumbido en el oído te hace cinco cosas sin que lo sepas, dormir mal, saltar por cualquier cosa, perder el hilo de las charlas, todo tiene que ver con esto. Te cuento qué está pasando adentro." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el muñeco con las rayitas rojas y después el 5. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈10,6 s · DOLOR 1/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El primero es que te despierta de madrugada. El segundo es que saltás por cualquier cosa. El tercero es que en la mesa perdés el hilo de la charla. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el óvalo 1, después el 2 y después el 3. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈10,5 s · DOLOR 2/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El cuarto es que no podés estar sin la tele prendida. Y el quinto, que es el peor, es que te dijeron tantas veces que te acostumbres que casi te resignaste. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el óvalo 4 y después el 5 con ACOSTUMBRATE. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈10,5 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y ojo, que una cosa trae la otra. Dormís mal, al otro día estás más nervioso, y así lo escuchás todavía más fuerte. Pero la buena noticia es que el zumbido en el oído se puede revertir." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la cama, después la carita enojada y después la flecha roja que vuelve al principio. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈10,8 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y ya hay más de cinco mil personas en Argentina que usan Mentra para bajarlo. Si no hacés nada, esta noche va a ser una más con ese pitido en el oído. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala las tildes verdes, de arriba abajo, y después el +5.000. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈10,6 s · OFERTA**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Pero no te tenés que acostumbrar. Así que tocá el link de acá abajo y fijate cómo lo hicieron. **Y te lo digo con conocimiento de causa. Es algo que casi nadie te explica. Es así, de verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala ACOSTUMBRATE tachado y después la flecha que baja. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

---

## ESTADO DE LOS CONTROLES

### qa_reno (06-11): OK — los controles en verde

- **H70-10S** — qa_tanda 8/8 (los 6 bloques entran en 10 s: 140-145 fonemas con relleno) · qa_cruzado sin repetidas · sync_bloques 6/6 · qa_prompts_imagen 7/7 · guion_vs_cliente verbatim · planos_vs_prompts · qa_coherencia 1/1.
- Rótulos a vigilar al generar: 5 · ACOSTUMBRATE · +5.000 (Nanobanana a veces usa sinónimos).

