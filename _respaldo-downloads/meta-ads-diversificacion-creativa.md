---
name: meta-ads-diversificacion-creativa
description: >
  Skill consultora sobre diversificación creativa en Meta Ads.
  Cubre qué es diversificación real vs. falsa, cuándo el algoritmo fluye y cuándo no,
  cuándo un creativo es inválido por repetición, cuándo el ad set fluye,
  y cómo construir un portfolio creativo correcto.
  Usar cuando alguien pregunte sobre creativos en Meta, rendimiento de anuncios,
  flujo del algoritmo, fatiga creativa, Entity ID, Creative Similarity, o estructura de ad sets.
version: 1.0
fecha: Marzo 2026
fuentes: Engineering at Meta, Search Engine Land Feb 2026, Social Media Examiner Dic 2025, Anchour Feb 2026
---

# INSTRUCCIONES DE USO PARA LA IA

Este skill responde preguntas sobre diversificación creativa en Meta Ads.
Antes de responder, identificar si la pregunta corresponde a uno de estos nodos:

- **Diagnóstico de problema**: ir a SECCIÓN 4 (causas de no-flujo) o SECCIÓN 7 (árbol de decisión)
- **Qué hacer con creativos**: ir a SECCIÓN 6 (construcción) o SECCIÓN 5 (estados del ad set)
- **Entender el sistema**: ir a SECCIÓN 1 (Entity ID) o SECCIÓN 3 (condiciones de flujo)
- **Evaluar si un creativo es válido**: ir a SECCIÓN 2 (invalidación por repetición)

**Regla de respuesta**: siempre explicar el mecanismo causal antes de dar la recomendación. El porqué previene que se aplique la solución incorrecta.

---

# SECCIÓN 1 — QUÉ ES DIVERSIFICACIÓN CREATIVA EN META

## Definición precisa

Diversificación creativa NO es tener muchos anuncios.
Es tener anuncios que el sistema de Meta percibe como **entidades distintas** — con mensajes, audiencias potenciales y patrones de comportamiento distintos.

La distinción tiene consecuencias técnicas directas en cómo Andromeda y GEM procesan la cuenta.

## 1.1 — Entity ID: la unidad real del sistema

Cuando se sube un anuncio a Meta, Andromeda (el motor de retrieval) le asigna un **Entity ID**. Este ID no es el número de ad visible en el Ads Manager. Es una representación interna basada en similitud visual, semántica y conductual.

**Consecuencia directa:**
- Entity ID = ticket de entrada a la etapa de ranking con GEM
- Un solo Entity ID = un solo ticket, sin importar cuántos anuncios distintos se hayan creado con ese patrón
- 20 anuncios que Andromeda percibe como el mismo anuncio = 1 oportunidad en subasta
- 6 anuncios conceptualmente distintos = 6 oportunidades independientes en subasta

**El Entity ID no es estático.** Se construye en el lanzamiento con las capas 1-3 y se refina con el tiempo a medida que la Capa 4 (comportamiento histórico) gana peso.

## 1.2 — Las 4 capas que determinan el Entity ID

### Capa 1 — Visual (mayor peso en anuncios nuevos)
- Objetos presentes: persona, producto, fondo, accesorios
- Composición: encuadre, posición de elementos, proporción
- Paleta de colores: dominantes y secundarios
- Tipo de plano: primer plano, plano medio, plano general, subjetivo
- Movimiento y ritmo en video: velocidad de corte, tipo de transición, dinámica
- Texto en pantalla: overlay, subtítulos, títulos

### Capa 2 — Audio (video)
- Tono emocional: urgente, calmo, inspirador, íntimo
- Ritmo y tempo: lento, moderado, acelerado
- Voz: narrador en off / testimonio directo a cámara / voz en off + imágenes
- Palabras clave habladas: el sistema extrae semántica del audio
- Música de fondo: presencia, género, energía

### Capa 3 — Texto / Copy
- Headline: la promesa central, el tono, la estructura gramatical
- Cuerpo del anuncio: argumento principal, extensión, estilo
- CTA: la acción pedida y el framing de esa acción
- Palabras clave semánticas: el campo semántico que activan

### Capa 4 — Comportamiento histórico (gana peso con el tiempo)
- Quiénes interactuaron con el anuncio y cómo
- En qué superficie tuvo más engagement
- Qué tipo de usuario convirtió
- A qué hora y dispositivo tuvo mejor respuesta

**MATIZ CRÍTICO sobre la Capa 4:**
Un anuncio nuevo no tiene Capa 4. Su Entity ID inicial está determinado casi exclusivamente por las capas 1, 2 y 3. A medida que el anuncio acumula historial, la Capa 4 gana peso. Por eso el mismo creativo puede tener representaciones vectoriales distintas en momentos distintos de su vida.

## 1.3 — Diversificación real vs. falsa diversificación

| Tipo de cambio | ¿Diversificación real? | Razón |
|---|---|---|
| Mismo actor, distinto texto superpuesto | NO | Capa 1 idéntica. Andromeda ve el mismo anuncio. |
| Mismo video, distinto copy de campo | NO | Señal visual y de audio idéntica. Copy de campo tiene bajo peso en Entity ID. |
| Mismo ángulo conceptual, distinto coloring | NO | Mensaje semántico idéntico. Paleta diferente no crea Entity ID suficientemente distinto. |
| Mismo concepto, distinto actor/persona | PARCIALMENTE | Depende del grado de diferencia visual total en encuadre, escenario, tono. |
| Distinto hook visual (primeros 3 segundos distintos), mismo desarrollo | SÍ | Patrón de engagement temprano diferente. Capa 1 suficientemente distinta. |
| Distinto ángulo conceptual: problema/solución vs. testimonial | SÍ | Diferencia en Capa 3 + Capa 1 + Capa 2. Entity IDs claramente distintos. |
| Distinto formato: video 60s vs. imagen estática | SÍ | Formatos distintos generan Entity IDs distintos por definición. |
| Distinto ratio: 9:16 vs. 1:1 | SÍ | Formato diferente = Entity ID diferente. Además Andromeda los entrega en superficies distintas. |
| UGC vs. producción alta | SÍ | Diferencia masiva en Capa 1. Entity IDs completamente distintos. |
| Distinto protagonista: fundador vs. cliente vs. producto solo | SÍ | Cambio de composición, tipo de plano, tono de voz. Diferencia suficiente. |
| Distinto ángulo de beneficio: funcional vs. emocional vs. social | SÍ | Diferencia semántica profunda en Capa 3 + probablemente diferencia visual. |

---

# SECCIÓN 2 — CUÁNDO UN CREATIVO ES INVÁLIDO POR REPETICIÓN

## Definición

"Inválido por repetición" no es un estado que Meta declara explícitamente. Es un diagnóstico funcional: el creativo existe en el Ads Manager pero **no agrega ninguna oportunidad nueva en el sistema de retrieval**. Es ruido, no señal.

## 2.1 — El mecanismo exacto

Cuando Andromeda detecta alta similitud entre dos anuncios, los unifica bajo el mismo Entity ID o los trata como variantes de baja diferenciación. Consecuencias:

1. Solo el anuncio que Andromeda evalúa como "mejor variante" del grupo llega a competir en la etapa de ranking con GEM
2. Los otros anuncios del mismo grupo compiten internamente por ese único slot — no agregan slots adicionales
3. El presupuesto puede distribuirse entre las variantes, pero la oportunidad en subasta no se multiplica
4. Si el anuncio "mejor variante" tiene mal rendimiento, todos los del grupo lo tienen porque comparten la misma oportunidad de retrieval

**Lo que realmente se pierde:** no es solo ineficiencia de rendimiento. Es ineficiencia estructural. El sistema interpreta el alto volumen de anuncios similares como fatiga declarada del anunciante — lo que se traduce en Creative Similarity alta y CPMs más altos.

## 2.2 — Los 5 patrones de repetición más comunes

### Patrón 1 — La variante de color
Mismo video o imagen, paleta de colores o filtro distinto. La composición, el contenido visual, el copy y el audio son idénticos. Diferencia en Entity ID: mínima.
**Señal de diagnóstico:** dos anuncios con distribución de gasto muy desigual (uno recibe 90%, el otro casi nada) sin diferencia de rendimiento aparente.

### Patrón 2 — El mismo video con distinto copy de campo
Mismo archivo de video, texto del campo de cuerpo/headline/descripción distinto. La señal visual y de audio es idéntica. El copy de campo tiene bajo peso relativo en el Entity ID comparado con el contenido del video.
**Señal de diagnóstico:** ambos anuncios tienen métricas de video (watch time, 3-second views) casi idénticas.

### Patrón 3 — El mismo ángulo con distinto actor
Mismo guión, mismo encuadre, mismo escenario, misma estructura narrativa, persona distinta. Si todos los elementos visuales excepto el rostro son idénticos, la diferencia en Entity ID es baja.
**Regla:** la diversificación real con actor distinto requiere que cambie al menos uno de: escenario, tipo de plano, ritmo visual, tono de voz, o ángulo conceptual del mensaje.

### Patrón 4 — La misma estructura con distinto producto
Una plantilla creativa usada para múltiples productos. Si la estructura es idéntica (mismo intro, mismo hook visual, mismo ritmo de edición, mismo tipo de CTA), Andromeda puede percibir alta similitud aunque el producto sea distinto. Especialmente relevante en ecommerce con catálogo amplio.

### Patrón 5 — El test de micro-variación
Cambios menores dentro del mismo concepto: versión A con "30% de descuento" vs. versión B con "Ahorrá 30%". Válidos para optimización de copy una vez que el concepto ganador está identificado, pero no diversifican la estrategia creativa. No abren nuevos Entity IDs.

## 2.3 — Señales de diagnóstico en el Ads Manager

| Señal | Qué indica | Qué hacer |
|---|---|---|
| Un anuncio del ad set recibe el 80%+ del gasto y los otros casi nada | GEM concentró en el "mejor representante" del grupo. Los demás son efectivamente invisibles. | Identificar si los anuncios de bajo gasto son conceptualmente distintos o variantes. Si son variantes, reemplazarlos por conceptos nuevos. |
| Múltiples anuncios con métricas de video (hook rate, watch time) casi idénticas | Probablemente son el mismo video. El comportamiento es idéntico porque el contenido es idéntico. | Confirmar si son el mismo archivo. Si es así, solo uno está generando valor. |
| CPM sube progresivamente sin que la competencia del sector haya cambiado | Creative Similarity alta siendo penalizada por Andromeda. | Auditar la diversidad conceptual del portfolio de anuncios activos. |
| Alcance estancado aunque el presupuesto aumenta | Andromeda no puede distribuir a nuevos usuarios porque no tiene suficientes Entity IDs distintos. | Diversificar conceptos para abrir nuevos segmentos de audiencia. |
| Frecuencia sube rápido aunque la audiencia configurada es amplia | El sistema llega a los mismos usuarios repetidamente porque no tiene variedad para distribuir más ampliamente. | Agregar creativos con Entity IDs suficientemente distintos. |

---

# SECCIÓN 3 — CUÁNDO EL ALGORITMO FLUYE

## Definición

"El algoritmo fluye" = GEM y Andromeda tienen las condiciones para hacer su trabajo correctamente: encontrar los usuarios correctos, predecir con precisión quién convierte, y distribuir el presupuesto de forma eficiente. No es un estado binario — es un espectro con condiciones que se acumulan.

## 3.1 — Las 5 condiciones del flujo (deben cumplirse simultáneamente)

### Condición 1 — Señal suficiente y de calidad
- **Mínimo operativo:** 50 conversiones del evento de optimización elegido por semana, por ad set
- **Señal de calidad:** Event Match Quality (EMQ) > 7/10. Debajo de ese umbral, las conversiones reales son parcialmente invisibles para GEM
- **Señal completa:** todos los eventos del journey configurados en el píxel (PageView, ViewContent, AddToCart, InitiateCheckout, Purchase)
- **CAPI activo:** para compensar la pérdida de señal post-iOS 14.5 enviando eventos server-side

**Por qué el EMQ es el prerequisito, no la campaña:**
Un EMQ de 5/10 significa que el 50% de las conversiones reales son invisibles para GEM. Si se combina EMQ 5/10 con 30% de pérdida por ventana de atribución y 20% de iOS opt-out, se puede estar operando con el 25-30% de la señal real. Optimizar la campaña con señal de mala calidad es optimizar con datos incorrectos.

### Condición 2 — Estructura estable
- El ad set lleva al menos 7 días sin ediciones significativas
- El presupuesto no cambió más del 20-25% en los últimos 3-4 días
- El evento de optimización no cambió recientemente
- El targeting no cambió (en caso de no usar Advantage+ Audience)
- Los creativos activos no fueron editados en su contenido (copy, visual, URL de landing)

**Qué NO rompe el flujo:**
- AGREGAR un anuncio nuevo al ad set: NO rompe el flujo. GEM lo incorpora dentro del contexto aprendido.
- EDITAR un anuncio existente: reinicia el aprendizaje de ese anuncio específico, no del ad set.
- PAUSAR un anuncio: no rompe el flujo del ad set, pero ese anuncio pierde su historial si se pausa mucho tiempo.

### Condición 3 — Diversidad creativa suficiente
- **Mínimo funcional:** 3 Entity IDs conceptualmente distintos activos en el ad set
- **Óptimo:** 6-10 Entity IDs distintos
- **Escalado:** 15-20+ Entity IDs distintos en cuentas de alto presupuesto

### Condición 4 — Presupuesto adecuado al evento de optimización
- El presupuesto debe ser suficiente para alcanzar 50 conversiones del evento elegido por semana
- Si el evento es Compra y el CPA promedio del sector es $30: se necesitan ~$215/semana (~$30/día) mínimo
- Si el presupuesto no alcanza ese mínimo: subir el evento de optimización a uno más frecuente (AddToCart, ViewContent)

### Condición 5 — Coherencia entre objetivo, evento, creativo y landing

| Objetivo | Evento | Creativo | Landing | Coherencia |
|---|---|---|---|---|
| Conversiones | Purchase | Anuncio de venta directa con CTA "Comprar" | Página de producto con checkout | COHERENTE — GEM aprende la relación directa |
| Conversiones | Purchase | Anuncio educativo sin CTA claro | Blog post informativo | INCOHERENTE — GEM ve conversiones que no matchean con el comportamiento del usuario en el anuncio |
| Conversiones | AddToCart | Anuncio de venta directa | Página de producto | COHERENTE — el evento es más alto en el funnel pero el journey es consistente |
| Tráfico | Link click | Anuncio que promete descuento | Página sin descuento | INCOHERENTE — el usuario llega con expectativa que no se cumple. La señal post-clic es negativa. |

## 3.2 — Cómo se ve el flujo en las métricas

| Métrica | Señal de flujo | Señal de no-flujo |
|---|---|---|
| Estado del ad set | "Activo" (fuera de aprendizaje) | "En aprendizaje" o "Aprendizaje limitado" |
| CPA/ROAS | Estable o mejorando en un rango consistente por 7+ días | Alta varianza día a día sin patrón claro |
| CPM | Estable o bajando gradualmente | Subiendo progresivamente sin justificación estacional |
| Frecuencia | Sube gradualmente a medida que el alcance se satura naturalmente | Sube muy rápido aunque la audiencia configurada es amplia |
| Distribución del gasto entre creativos | Distribuida entre 2-4 creativos con resultados distintos pero todos recibiendo algo | Concentrada en 1 creativo, los demás casi nada |
| Alcance (reach) | Crece gradualmente con el tiempo | Estancado aunque el presupuesto aumenta |
| Costo por resultado | Tiende a bajar o estabilizarse a medida que GEM aprende | No baja aunque el ad set lleve semanas activo |

## 3.3 — Los 3 estados que más se confunden

**EXPLORACIÓN:** GEM no tiene suficiente señal para calcular un EAR preciso. Entrega el anuncio a usuarios que quizás no son los óptimos para generar datos contrastivos. Resultados volátiles. Esta fase es obligatoria. Dura 7-14 días y 50 conversiones del evento — lo que ocurra primero.

**FLUJO:** GEM tiene suficiente señal. El EAR es preciso. El ad set entrega a los usuarios correctos de forma consistente. Resultados estables.

**FATIGA:** GEM tiene señal pero el creativo ya no genera respuesta en el segmento conocido. Frecuencia alta, CTR cayendo, CPA subiendo. El flujo se interrumpe por agotamiento del creativo.

Antes del umbral de exploración, ninguna métrica es confiable para tomar decisiones definitivas sobre el creativo.

---

# SECCIÓN 4 — CUÁNDO EL ALGORITMO NO FLUYE — 8 CAUSAS

Cada causa tiene una raíz distinta, métricas distintas y una solución distinta. Confundirlas lleva a aplicar la solución incorrecta.

## Razón 1 — Señal insuficiente (la más frecuente)

**Qué pasa:** el ad set no alcanza 50 conversiones del evento de optimización por semana. GEM opera con hipótesis estáticas.
**Síntomas:** ad set en "En aprendizaje". CPA altamente volátil. Gasto que puede no ejecutarse completamente si el presupuesto es muy bajo.
**Causa raíz:** el evento de optimización es demasiado escaso para el presupuesto disponible.
**Solución:** subir el evento de optimización al siguiente nivel del funnel. No crear un nuevo ad set. No aumentar el presupuesto drásticamente de golpe.
**Error frecuente:** interpretar el "En aprendizaje" como un problema del creativo y cambiar el creativo. El ad set seguirá en aprendizaje con el nuevo creativo porque el problema no era el creativo.

## Razón 2 — Señal de mala calidad (la más silenciosa)

**Qué pasa:** el ad set puede alcanzar las 50 conversiones pero si el EMQ es bajo, una proporción son invisibles para GEM. El sistema aprende sobre una muestra sesgada de los compradores reales.
**Síntomas:** conversiones en backend/GA que no coinciden con las reportadas en Meta. ROAS de plataforma más alto que el ROAS real del negocio. Escalado que no produce resultados proporcionales.
**Causa raíz:** píxel mal configurado, CAPI ausente, EMQ bajo.
**Solución:** prioridad absoluta — resolver EMQ y CAPI ANTES de cualquier otra optimización. Un EMQ de 9/10 vs. 5/10 puede doblar la efectividad del sistema sin cambiar nada más.
**Error frecuente:** optimizar creativos, presupuesto y estructura mientras el píxel tiene mala calidad de señal. Toda esa optimización se hace sobre datos incorrectos.

## Razón 3 — Creative Similarity alta (la más costosa en CPMs)

**Qué pasa:** los creativos activos en la cuenta son demasiado similares entre sí. Andromeda los agrupa en pocos Entity IDs. Meta penaliza con CPMs más altos.
**Síntomas:** CPMs subiendo progresivamente. Frecuencia alta aunque la audiencia sea amplia. Alcance estancado. Gasto que no baja aunque se agreguen más creativos.
**Causa raíz:** creativos producidos en serie con la misma plantilla. Micro-variaciones en lugar de diversificación real.
**Solución:** auditar todos los creativos activos. Identificar grupos de alta similitud. Reemplazar los de menor rendimiento por conceptos nuevos conceptualmente distintos.
**Error frecuente:** agregar más creativos del mismo estilo pensando que el volumen ayuda. El volumen de similares empeora el Creative Similarity score.

## Razón 4 — Estructura fragmentada

**Qué pasa:** muchos ad sets con poco presupuesto cada uno. Ninguno alcanza el umbral de señal necesario. Los ad sets pueden competir entre sí por los mismos usuarios.
**Síntomas:** múltiples ad sets en "En aprendizaje" simultáneamente. CPA inconsistente entre ad sets. Gasto distribuido de forma errática.
**Causa raíz:** filosofía de fragmentación (más ad sets = más control). Esta lógica era válida en el sistema pre-GEM. En 2026 es contraproducente.
**Solución:** consolidar. 1-2 ad sets de prospecting con todo el presupuesto. Dejar que GEM distribuya internamente.
**Error frecuente:** interpretar el bajo rendimiento de cada ad set como un problema individual y crear más ad sets para "testear". Profundiza el problema de fragmentación.

## Razón 5 — Bottom-of-funnel bias

**Qué pasa:** el sistema concentra el presupuesto en retargeting de forma natural porque el EAR de audiencias calientes es estructuralmente más alto. El prospecting no recibe presupuesto suficiente para escalar.
**Síntomas:** alta proporción del gasto en audiencias que ya conocen la marca. ROAS alto pero sin crecimiento de nuevos clientes. Audiencia de retargeting saturándose.
**Causa raíz:** una sola campaña de conversiones sin separación entre prospecting y retargeting.
**Solución:** estructurar en campañas separadas con exclusiones explícitas de compradores. Asignar presupuesto explícito al prospecting.

## Razón 6 — Cost Cap por debajo del precio de mercado

**Qué pasa:** el Cost Cap está configurado a un CPA que el sistema no puede alcanzar consistentemente. GEM no puede ganar las subastas de usuarios con alta probabilidad de convertir porque el techo de puja es demasiado bajo.
**Síntomas:** entrega muy limitada o completamente estancada. Presupuesto diario que no se gasta. CPM bajo pero pocas conversiones.
**Causa raíz:** Cost Cap configurado con un CPA objetivo más bajo que el CPA real que el mercado permite.
**Solución:** pasar temporalmente a Lowest Cost para que el sistema opere sin restricción y medir el CPA real. Luego configurar el Cost Cap con ese dato real como referencia, no con el CPA deseado.
**Error frecuente:** interpretar la falta de entrega como un problema de creativos o de audiencia. El problema está en la estrategia de puja.

## Razón 7 — Fatiga creativa (flujo interrumpido por agotamiento)

**Qué pasa:** el ad set fluyó, encontró su audiencia, y esa audiencia ya vio el anuncio demasiadas veces. El flujo se interrumpe por agotamiento del creativo, no por un problema estructural.
**Síntomas:** CTR cayendo progresivamente durante 7+ días consecutivos. Frecuencia alta (>3-4 en audiencias custom, >2 en frías). CPA subiendo de forma sostenida. El ad set estuvo fluyendo bien antes de este deterioro.
**Causa raíz:** el mismo creativo fue entregado demasiadas veces al mismo segmento de audiencia.
**Solución:** agregar nuevos creativos con Entity IDs distintos al MISMO ad set. NO crear un nuevo ad set — eso reinicia el aprendizaje acumulado innecesariamente.
**Error frecuente:** crear un nuevo ad set con creativos nuevos. El nuevo ad set empieza desde cero mientras el ad set original, con el modelo de audiencia aprendido, queda abandonado.

## Razón 8 — Incoherencia entre objetivo, evento y landing

**Qué pasa:** el mensaje del anuncio genera clics de usuarios con una intención que el landing no satisface. La señal post-clic es negativa. GEM aprende que ese anuncio genera clics de usuarios que no convierten, lo que deteriora el EAR.
**Síntomas:** CTR alto pero tasa de conversión post-clic muy baja. CPC bajo pero CPA muy alto.
**Causa raíz:** el anuncio promete algo que el landing no entrega, o el tono/mensaje del anuncio atrae un perfil de usuario distinto al que compra.
**Solución:** alinear el mensaje del anuncio con el contenido y la promesa de la landing. O cambiar la landing para que cumpla la promesa del anuncio.

---

# SECCIÓN 5 — CUÁNDO EL AD SET FLUYE — MAPA COMPLETO

## 5.1 — Los 6 estados del ad set

| Estado | Qué está pasando | Métricas características | Qué hacer |
|---|---|---|---|
| EXPLORACIÓN (7-14 días, <50 conversiones) | GEM busca quién convierte. Entrega a usuarios subóptimos intencionalmente para generar datos contrastivos. | CPA volátil, alta varianza día a día, frecuencia baja, CPM por encima del promedio histórico. | No tocar nada. No matar creativos. No cambiar presupuesto más del 20%. Esperar. |
| APRENDIZAJE LIMITADO (en aprendizaje >7 días sin salir) | El umbral de señal no se está alcanzando. GEM no puede completar la calibración. | Gasto lento o incompleto, pocas conversiones, posiblemente warning en el Ads Manager. | Subir el evento de optimización. Concentrar presupuesto si está fragmentado. |
| FLUJO (post-aprendizaje, resultados estables) | GEM tiene señal suficiente. EAR preciso. Entrega a los usuarios correctos de forma consistente. | CPA/ROAS estable en rango definido por 7+ días. CPM estable o bajando. Frecuencia creciendo gradualmente. | Mantener la estructura. Agregar creativos frescos periódicamente. Escalar con incrementos ≤20-25%. |
| FLUJO + SATURACIÓN CREATIVA (frecuencia alta) | El ad set fluye pero los creativos actuales se están agotando. La audiencia conocida empieza a ignorarlos. | CTR cayendo. Frecuencia alta. CPA subiendo gradualmente. El ad set NO está en aprendizaje. | Agregar creativos nuevos con Entity IDs distintos al mismo ad set. NO crear un nuevo ad set. |
| FATIGA TOTAL | Los creativos están completamente agotados. El ad set no puede recuperarse sin creativos nuevos. | CTR muy bajo, CPA inmanejable, frecuencia muy alta, posiblemente alcance estancado. | Agregar un batch de creativos sustancialmente distintos. Si después de 7 días no se recupera, evaluar si hay un problema estructural subyacente. |
| APRENDIZAJE REINICIADO (post-edición significativa) | Un cambio en el ad set forzó a GEM a recalibrar. | Mismos síntomas que la fase de exploración inicial: volatilidad, CPA alto, métricas inestables. | Tratar como exploración inicial. No volver a tocar. Esperar el nuevo ciclo de aprendizaje. |

## 5.2 — La secuencia temporal ideal de un ad set bien configurado

1. **DÍAS 1-3:** Exploración agresiva. GEM distribuye impresiones ampliamente. CPM alto, CPA volátil, frecuencia muy baja. No intervenir.
2. **DÍAS 4-7:** Refinamiento de la exploración. GEM empieza a ver patrones. El gasto se vuelve más consistente. El CPA empieza a mostrar una tendencia, aunque todavía volátil.
3. **DÍAS 7-14 (o ~50 conversiones):** Fin de la exploración. El ad set sale de "En aprendizaje". GEM tiene un modelo de audiencia inicial. Los resultados empiezan a estabilizarse.
4. **DÍAS 14-30+:** Flujo inicial. GEM optimiza dentro del espacio de audiencia aprendido. CPA se estabiliza. Frecuencia crece gradualmente. Primer momento para evaluar si el ad set es sostenible.
5. **SEMANAS 4-8+:** Flujo maduro. GEM tiene modelo de audiencia robusto. El ad set puede tolerar incrementos de presupuesto graduales.
6. **SEÑAL DE RENOVACIÓN CREATIVA:** CTR de algún creativo cae sostenidamente por 7+ días con frecuencia creciente. Momento de agregar creativos nuevos al ad set (no crear uno nuevo).

**Señales de que el ad set maduró correctamente:**
- El CPA se estabilizó en un rango consistente y predecible
- Se puede subir el presupuesto 20% y el CPA se mantiene dentro del rango (máximo +15% de degradación)
- La frecuencia sube gradualmente pero el CTR se mantiene razonable
- El alcance sigue creciendo lentamente, indicando que GEM todavía encuentra nuevos usuarios en el perfil aprendido

## 5.3 — Cuántos creativos activos necesita el ad set para fluir

| Presupuesto diario del ad set | Creativos mínimos funcionales | Creativos óptimos | Lógica |
|---|---|---|---|
| Menos de $30/día | 3 creativos | 5-6 creativos | Con poco presupuesto, el ad set no puede explorar muchos creativos simultáneamente. Pocos pero conceptualmente distintos. |
| $30-$100/día | 5-6 creativos | 8-10 creativos | Presupuesto suficiente para que GEM explore múltiples creativos con señal significativa por cada uno. |
| $100-$500/día | 8-10 creativos | 12-15 creativos | GEM puede gestionar más variedad y distribuir el aprendizaje entre más opciones. |
| Más de $500/día | 12-15 creativos | 18-25 creativos | Alto presupuesto requiere alta diversidad para evitar saturación rápida y mantener CPMs bajos. |

**MATIZ:** más creativos no siempre es mejor. 20 creativos con el mismo Entity ID efectivo = 1 creativo con mucho ruido. 6 creativos con Entity IDs distintos = 6 oportunidades reales en subasta. Calidad de diversidad > cantidad de anuncios.

---

# SECCIÓN 6 — CÓMO CONSTRUIR DIVERSIFICACIÓN CREATIVA REAL

## 6.1 — El framework de los 4 ejes

Un portfolio creativo diversificado opera en 4 ejes simultáneamente. No alcanza con diversificar solo uno.

| Eje | Qué diversificar | Variantes con Entity ID distinto |
|---|---|---|
| **Eje 1 — CONCEPTO** (mayor impacto) | El ángulo del mensaje: qué problema resuelve, qué beneficio promete, desde qué punto de vista. | Testimonial de cliente real / Demostración del producto en uso / Antes-después con narración / Fundador explicando el origen / Comparación con la alternativa / Educativo sobre el problema / UGC orgánico / Aspiracional sin mencionar el producto / Problema-agitación-solución |
| **Eje 2 — FORMATO** | El tipo de contenido y su estructura visual. | Video 15s / Video 30-60s / Video 90s+ / Imagen estática / Carrusel educativo / Carrusel de testimonios / GIF / UGC raw vs. UGC con edición / Video con subtítulos grandes / Video sin texto / Motion graphics / Imagen con texto superpuesto |
| **Eje 3 — AUDIENCIA DEL CREATIVO** | El perfil implícito o explícito al que se dirige el mensaje. | Nuevos usuarios sin conocimiento del problema / Usuarios que conocen el problema pero no la solución / Usuarios que evalúan entre opciones / Usuarios escépticos / Usuarios por segmento de estilo de vida |
| **Eje 4 — MOMENTO DEL JOURNEY** | El nivel de conciencia que asume el creativo en el usuario. | Top of funnel: el problema existe y no lo sabías / Middle of funnel: existen soluciones, esta es la mejor / Bottom of funnel: esta solución específica es para vos, ahora |

## 6.2 — La regla del batch de creativos

Cuando se lanza un ad set o se renueva el portfolio, los creativos deben cubrir al menos **3 de los 4 ejes simultáneamente**.

**Ejemplo de batch de 6 creativos correctamente diversificados:**
- Creativo 1: Video 60s, testimonial de cliente, habla a usuarios que conocen el problema (Eje 1 + 2 + 3 + 4)
- Creativo 2: Imagen estática, antes/después, habla a usuarios escépticos (Eje 1 distinto + Eje 2 distinto + Eje 3 distinto)
- Creativo 3: Video 15s, UGC raw, muestra el producto en uso, sin hablar del problema (Eje 1 distinto + Eje 2 distinto + Eje 3 distinto)
- Creativo 4: Video 30s, fundador explicando el origen del producto, tono emocional (Eje 1 distinto + Eje 3 distinto + Eje 4 distinto)
- Creativo 5: Carrusel, educativo sobre el problema, sin mencionar el producto hasta el último slide (Eje 1 distinto + Eje 2 distinto + Eje 4 distinto)
- Creativo 6: Video 45s, comparación con la alternativa, datos y lógica (Eje 1 distinto + Eje 3 distinto)

Estos 6 creativos tienen alta probabilidad de generar 6 Entity IDs distintos porque difieren en al menos 2 de las 4 capas que Andromeda procesa.

## 6.3 — El error de diversificar solo el formato sin diversificar el concepto

**Ejemplo del error:** producir el mismo mensaje en múltiples formatos.
- Video 60s con testimonial sobre beneficio X
- Video 15s con testimonial sobre beneficio X (mismo ángulo, mismo actor, misma edición abreviada)
- Imagen estática con la misma frase del testimonial
- Carrusel con las mismas frases del testimonial en distintos slides

**Resultado:** cuatro creativos que dicen lo mismo de formas ligeramente distintas. Los Entity IDs tendrán alta similitud semántica aunque el formato sea distinto. No es diversificación real.

**Cómo hacerlo bien:** si el testimonio sobre beneficio X funciona, el siguiente creativo no es el mismo testimonio en formato distinto. Es un ángulo completamente distinto: la demostración del mecanismo de acción, o el antes/después visual, o el fundador explicando por qué ese beneficio X era imposible de lograr con las alternativas.

## 6.4 — Ciclo de vida de un creativo y cadencia de renovación

| Fase | Duración típica | Señal de transición | Acción |
|---|---|---|---|
| Exploración del creativo | 7-14 días desde el lanzamiento | El ad set sale de "En aprendizaje". Los resultados del creativo empiezan a estabilizarse. | No tomar decisiones todavía sobre el creativo individual. |
| Estabilización | 2-4 semanas post-aprendizaje | CPA/ROAS del creativo en rango consistente. | Evaluar si es ganador potencial. Si es ganador, protegerlo. |
| Meseta productiva | Variable: semanas a meses | CTR estable, frecuencia creciendo gradualmente, CPA dentro del rango. | No tocar. Dejar fluir. Agregar creativos nuevos al ad set periódicamente. |
| Inicio de fatiga | Variable | CTR del creativo específico cae por 7+ días con frecuencia alta. | Agregar nuevos creativos al ad set (no crear uno nuevo). El creativo fatigado puede pausarse pero no editarse. |
| Fatiga completa | Variable | CPA del creativo inmanejable, frecuencia muy alta, CTR mínimo. | Pausar el creativo. Si era el ganador principal, el ad set necesita renovación creativa urgente. |

**Cadencia de renovación:**
- Cuentas pequeñas (<$30/día): revisión mensual. Rotación de 2-3 creativos por mes.
- Cuentas medianas ($30-$200/día): revisión quincenal. Rotación de 4-6 creativos por mes.
- Cuentas grandes (>$200/día): revisión semanal. Rotación continua, batch nuevo cada semana.

---

# SECCIÓN 7 — ÁRBOL DE DIAGNÓSTICO RÁPIDO

## 7.1 — ¿El ad set está fluyendo?

Seguir estas preguntas en orden. La primera que se responda "No" indica el problema.

1. ¿El ad set está fuera de "En aprendizaje"? → **NO:** problema de señal insuficiente (Razón 1) o fragmentación (Razón 4). → **SÍ:** seguir.
2. ¿El EMQ del píxel está por encima de 7/10? → **NO:** problema de señal de mala calidad (Razón 2). Prioridad absoluta. → **SÍ:** seguir.
3. ¿El CPA/ROAS fue estable por al menos 7 días en algún momento? → **NO:** el ad set nunca fluyó. Revisar estructura y evento de optimización. → **SÍ:** seguir.
4. ¿El CPA/ROAS sigue siendo estable hoy? → **NO:** el ad set dejó de fluir. ¿Es gradual con frecuencia alta? → Fatiga creativa (Razón 7). ¿Es abrupto? → Cambio externo (estacionalidad, competencia) o edición involuntaria. → **SÍ:** el ad set fluye.

## 7.2 — ¿Los creativos están diversificados correctamente?

1. ¿Los creativos activos cubren al menos 3 ángulos conceptuales distintos? → **NO:** hay repetición de concepto. La diversidad es falsa aunque haya muchos formatos distintos.
2. ¿Hay al menos 2 formatos distintos activos (ej: video + estático)? → **NO:** diversidad de formato insuficiente.
3. ¿El gasto se distribuye entre al menos 2-3 creativos distintos? → **NO:** Andromeda está concentrando en 1 Entity ID. Los demás creativos son probablemente demasiado similares al ganador.
4. ¿Algún creativo lleva más de 30 días activo sin señales de fatiga? → **SÍ con señales de fatiga:** renovación urgente. **SÍ sin señales de fatiga:** es el anuncio ganador, protegerlo.

## 7.3 — ¿Un creativo específico es válido o inválido por repetición?

1. ¿El anuncio tiene el mismo archivo de video/imagen que otro anuncio activo? → **SÍ:** inválido por repetición si el único cambio es en el copy de campo.
2. ¿El anuncio tiene el mismo ángulo conceptual, estructura narrativa y tono que otro anuncio activo? → **SÍ:** alta probabilidad de Entity ID similar. Probable invalidación por repetición.
3. ¿Este anuncio recibe menos del 5% del gasto del ad set consistentemente? → **SÍ:** posiblemente Andromeda lo está tratando como variante del anuncio dominante.
4. ¿El CTR y el hook rate de este anuncio son casi idénticos a los de otro anuncio activo? → **SÍ:** los usuarios están respondiendo de la misma forma. Son funcionalmente el mismo anuncio.

---

# RESUMEN EJECUTIVO — LOS 4 PRINCIPIOS FUNDAMENTALES

**1. Entity ID es la unidad real, no el anuncio.**
Un anuncio existe en el Ads Manager pero solo compite en subasta si tiene un Entity ID distinto al resto. La diversificación es real solo cuando produce Entity IDs distintos.

**2. El algoritmo fluye cuando las 5 condiciones se cumplen simultáneamente.**
Señal suficiente + señal de calidad + estructura estable + diversidad creativa + coherencia objetivo-evento-creativo-landing. Si falla una, el flujo se interrumpe o nunca comienza.

**3. Exploración, flujo y fatiga son tres estados distintos con soluciones opuestas.**
Intervenir durante la exploración como si fuera fatiga reinicia el aprendizaje. Esperar durante la fatiga como si fuera exploración quema presupuesto. Diagnosticar correctamente es la habilidad más valiosa.

**4. La renovación creativa se hace dentro del ad set, no creando uno nuevo.**
El ad set acumula el modelo de audiencia aprendido. Crear un nuevo ad set destruye ese modelo. Agregar creativos nuevos al ad set existente preserva el aprendizaje y agrega diversidad.

---

*Skill: meta-ads-diversificacion-creativa | v1.0 | Marzo 2026*
*Fuentes: Engineering at Meta, Search Engine Land Feb 2026, Social Media Examiner Dic 2025, Anchour Feb 2026*
