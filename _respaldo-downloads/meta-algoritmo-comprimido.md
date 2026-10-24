# META ADS — CONOCIMIENTO COMPRIMIDO
**Todo lo referido al algoritmo: naturaleza, entendimiento, métodos, estrategias y aplicación**
*Síntesis del chat completo — Marzo 2026*

---

## BLOQUE 1 — NATURALEZA DEL SISTEMA

### El pipeline completo (orden causal)

```
Usuario abre app
→ ANDROMEDA: de millones de anuncios, selecciona ~1.000 candidatos relevantes (milisegundos)
→ GEM: calcula EAR (probabilidad de conversión) para cada par usuario-anuncio
→ LATTICE: ordena candidatos por Total Value
→ SUBASTA: ganador de la impresión
→ Señal de retorno (comportamiento post-impresión) → retroalimenta GEM y Andromeda
```

**Regla de diagnóstico de etapa:** si Andromeda no incluye el anuncio como candidato, GEM nunca lo evalúa. Falla en retrieval (Entity ID / representación vectorial pobre) ≠ falla en ranking (EAR bajo). Son diagnósticos distintos con soluciones distintas.

---

### ANDROMEDA — Motor de retrieval

**Función:** reducir millones de candidatos a ~1.000 en milisegundos. Opera antes de la subasta.

**Entity ID:** representación interna que Andromeda asigna a cada anuncio. No es el número de ad del Ads Manager. Si 30 anuncios son demasiado similares → mismo Entity ID → 1 solo ticket al ranking, no 30.

**Qué construye el Entity ID:**
- Capa 1 — Visual: objetos, composición, paleta, tipo de plano, ritmo de corte, texto en pantalla
- Capa 2 — Audio: tono emocional, ritmo, voz, palabras clave habladas, música
- Capa 3 — Copy: headline, cuerpo, CTA, campo semántico activado
- Capa 4 — Comportamiento histórico: quiénes interactuaron, cómo, cuándo, en qué superficie

**Capa 4 es la que más confunde:** un anuncio nuevo no la tiene. Su Entity ID inicial viene casi solo de las capas 1-3. A medida que acumula historial, la Capa 4 gana peso y el Entity ID se refina. Por eso el mismo creativo puede tener representaciones distintas en distintos momentos de su vida.

**Model Elasticity:** para usuarios de alto valor predicho, Andromeda despliega modelos más complejos. Para usuarios de bajo valor predicho, modelos más simples. Los embeddings son elásticos, no uniformes.

**Por qué los embeddings son precomputados offline:** Andromeda procesa 3 órdenes de magnitud más anuncios que las etapas posteriores. Calcularlos en tiempo real es físicamente imposible. Se calculan offline, se almacenan en hardware (NVIDIA Grace Hopper Superchip), y en tiempo de subasta solo se miden distancias vectoriales entre vectores ya calculados. Los embeddings del anuncio se actualizan asincrónamente cuando el anuncio acumula historial significativo.

**Creative Similarity alta → Andromeda penaliza con CPMs más altos.** Documentado. El sistema interpreta el alto volumen de anuncios similares como fatiga declarada.

---

### GEM — Generative Ads Recommendation Model

**Función:** calcular el EAR (Estimated Action Rate) — la probabilidad de que un usuario específico realice el evento de optimización si ve un anuncio específico. El EAR varía por par usuario-anuncio en cada subasta individual. No es fijo.

**Resultados documentados (Meta, Q2-Q3 2025):**
- +5% conversiones Instagram, +3% Facebook Feed
- 4× eficiencia vs. generación anterior de modelos
- Q3 2025: arquitectura que duplicó el beneficio por unidad de datos y cómputo

**Qué alimenta el EAR:**
- Sequence features: historial de eventos del usuario ordenado temporalmente, weighted por recencia
- Non-sequence features: atributos estáticos del anuncio y del usuario
- Contexto del momento: dispositivo, hora, superficie, comportamiento en la sesión actual
- Señal de la cuenta: qué tipos de usuario convirtieron históricamente en esta cuenta

**El resumen de la secuencia del usuario no es genérico.** Se calcula específicamente en relación al anuncio candidato que se está evaluando en ese momento. El mismo historial del usuario produce EARs distintos para distintos anuncios.

**Post-training knowledge transfer:** GEM transfiere conocimiento a cientos de modelos verticales (VMs) usando destilación directa y jerárquica. 2× más efectivo que la destilación estándar.

**Multi-domain learning:** GEM aprende de interacciones entre superficies (Instagram, Facebook, Messenger) mientras mantiene predicciones adaptadas a las características únicas de cada superficie.

---

### SEQUENCE LEARNING — El paradigma central

**El sistema anterior (DLRMs)** usaba aggregaciones estadísticas del comportamiento — perdía el orden temporal. Sabía "este usuario compró zapatillas" pero no "este usuario está en el punto del journey donde históricamente personas similares compraron en los próximos 3 días".

**Event-Based Features (EBFs):** cada evento es un objeto completo con todos sus atributos preservados — incluyendo timestamp para capturar recencia y orden. El event model convierte cada EBF en un embedding (análogo a cómo los LLMs convierten palabras en vectores, pero con vocabulario órdenes de magnitud más grande).

**El modelo de secuencia:** el event sequence model sintetiza los embeddings de eventos en representaciones "keyed by the ad to be ranked" — el resumen del historial del usuario se calcula en relación al anuncio específico que se evalúa.

**Consecuencia para el píxel:** cada evento faltante en la secuencia (EMQ bajo, CAPI ausente) es un capítulo faltante en la historia que GEM intenta aprender. La secuencia incompleta produce predicciones estructuralmente peores, no solo cuantitativamente peores.

---

### LATTICE — Ranking final

Ordena los candidatos evaluados por GEM por valor total esperado. Según materiales Q3 2025 de Meta, su rollout a app ads generó casi 3% de ganancia en conversiones para ese objetivo.

---

## BLOQUE 2 — LA SUBASTA Y LA FÓRMULA

### Total Value

```
Total Value = (Advertiser Bid × EAR × Ad Quality) + User Value
```

El anuncio con mayor Total Value gana la impresión. Meta opera con **second-price auction**: el ganador paga apenas lo suficiente para superar al segundo competidor — la puja declarada es el techo, no el precio pagado.

**La multiplicación es la clave:** la puja multiplica el EAR. Si el EAR es bajo, una puja más alta magnifica un número pequeño. La palanca real es el EAR, no la puja.

### User Value — el componente que más se ignora

Un anuncio puede tener EAR bajo para el evento de conversión pero User Value alto (muy engaging, genera comentarios, tiempo de atención alto). Meta puede continuar entregándolo porque el User Value compensa parcialmente en la fórmula. Anuncios de awareness con alto engagement tienen valor en el sistema incluso sin conversión directa.

### Cómo la puja afecta el APRENDIZAJE (no solo el rendimiento)

- **Velocidad:** más presupuesto = más impresiones/conversiones por unidad de tiempo = llegar al umbral de señal más rápido
- **Acceso a segmentos premium:** presupuesto bajo excluye sistemáticamente a usuarios con mayor propensión a compra. GEM aprende solo sobre los usuarios alcanzables, no sobre los óptimos → sesgo sistemático, no solo lentitud
- **Exploración:** presupuesto bajo = menos margen para explorar audiencias nuevas. GEM explota hipótesis iniciales. El aprendizaje es más rápido pero más estrecho

**Conclusión:** con presupuesto bajo no se aprende lo mismo más lento. Se aprende algo diferente y potencialmente subóptimo.

### Modalidades de puja

| Modalidad | Cuándo | Riesgo |
|---|---|---|
| Lowest Cost (sin restricción) | Cuando GEM tiene señal suficiente y se quiere maximizar volumen | Puede pagar CPAs altos si el EAR no está calibrado aún |
| Cost Cap | Cuando se conoce el CPA máximo sostenible | Si el techo es demasiado bajo para el mercado real, GEM no gana subastas valiosas y la entrega se estanca |
| Bid Cap | Control máximo, mucha data propia | Alto riesgo de sub-pujar |
| Minimum ROAS | ROAS mínimo no negociable | Puede estancar entrega si el umbral no es alcanzable en el volumen disponible |
| Meta Value Rules (2026) | Ajustar agresividad por segmento | Solo para anunciantes avanzados con data que justifique la diferenciación |

**Cost Cap que estanca entrega:** si el precio de mercado real para usuarios con alta probabilidad de convertir está por encima del Cost Cap, GEM no puede ganar esas subastas. El sistema muestra poca entrega y poco gasto — lo que se confunde con problema de creativos o audiencia. Solución: pasar temporalmente a Lowest Cost, medir el CPA real, luego configurar el Cost Cap con ese dato, no con el CPA deseado.

### Bottom-of-funnel bias

Si se corre una sola campaña de conversiones sin separar prospecting de retargeting, Meta concentra el presupuesto en retargeting automáticamente. El EAR de audiencias calientes es estructuralmente más alto. Meta hace exactamente lo que le pediste (maximizar conversiones). El error es estructural: no pedirle lo que realmente se necesita.

---

## BLOQUE 3 — ENTIDADES Y DATA ALMACENADA

### Jerarquía

```
Perfil Personal → Business Portfolio → Ad Account → Campaña → Ad Set → Anuncio
```

**El aprendizaje de GEM vive en la Ad Account, no en el Portfolio.** Si la Ad Account es baneada o eliminada, todo el aprendizaje se pierde aunque el Portfolio siga intacto. Nueva Ad Account = cero aprendizaje para GEM.

### Data por entidad

| Entidad | Qué acumula | Retención | Lo que la destruye |
|---|---|---|---|
| Ad Account | Historial longitudinal de rendimiento. Score de confiabilidad (afecta CPMs). Historial de audiencias (base para hipótesis iniciales de GEM). Custom Audiences. | Reporte: 37 meses. Aprendizaje del sistema: indefinido mientras activa. | Baneo de la cuenta. |
| Píxel | Eventos on-site con timestamps. Modelo de propensión calibrado. Señal de valor (parámetro 'value'). | Configurable 28-180 días en UI. Meta usa data más antigua aunque no la muestre. Ventanas actuales: 1-day click, 7-day click, 28-day click, 1-day view, 1-day engaged view. | EMQ bajo hace que conversiones sean invisibles aunque ocurran. |
| Ad Set | Modelo de audiencia aprendido. Calibración de puja. Historial de entrega por superficie. Distribución temporal. Punto de saturación de frecuencia. | Activo mientras corre. Se degrada con pausa >7-14 días (inferencia de industria). | Ediciones significativas. Eliminación del ad set. |
| Anuncio | Representación vectorial en Andromeda. | Data de reporte: 90 días post-inactividad. Vector en Andromeda: hasta próximo reentrenamiento global. | Archivar o eliminar detiene la actualización del vector. |

### Triggers de reinicio de aprendizaje del ad set

| Acción | Impacto |
|---|---|
| Agregar creativo nuevo al ad set | NO reinicia. GEM lo incorpora dentro del contexto aprendido. |
| Editar texto/copy de un anuncio existente | Reinicia el aprendizaje de ese anuncio específico. El ad set continúa. |
| Cambio de presupuesto ≤20% | Perturbación menor. Máximo cada 3-4 días. |
| Cambio de presupuesto >20% | Reinicia el aprendizaje del ad set. |
| Cambio de evento de optimización | Reinicio completo. |
| Cambio de estrategia de puja | Reinicio completo. |
| Cambio de targeting (sin Advantage+) | Reinicio completo. |
| Pausar y reactivar | Modelo se degrada durante la pausa. >7-14 días = reaprendizaje casi desde cero. |
| Eliminar y recrear el ad set | Pérdida total del modelo de audiencia aprendido. |

**Distinción crítica — Agregar vs. Editar:** agregar un creativo nuevo al ad set no reinicia el aprendizaje. Editar el copy/visual de un creativo existente reinicia el aprendizaje de ese anuncio específico. Siempre preferir crear uno nuevo y pausar el viejo.

---

## BLOQUE 4 — SEÑAL: CONSTRUCCIÓN Y DESTRUCCIÓN

### Qué es señal

Historial acumulado de comportamiento real que GEM usa para calcular el EAR. Sin señal, GEM opera solo con non-sequence features (hipótesis estáticas). Con señal, refina esas hipótesis contra evidencia empírica.

### Las 50 conversiones — aclaración crítica

Las 50 conversiones son del **evento de optimización elegido**, no necesariamente compras.
- Si la campaña optimiza para AddToCart → 50 agrega-al-carrito/semana
- Si optimiza para Compra → 50 compras/semana

El evento de optimización es la palanca más poderosa para controlar la velocidad de aprendizaje. Elegir el evento más cercano a la compra que genere 50+ eventos semanales.

### Compounding de señal perdida

Las tres fuentes de pérdida operan simultáneamente y se multiplican:

| Fuente | Causa | Efecto |
|---|---|---|
| EMQ bajo | Píxel mal configurado, CAPI ausente | Conversiones reales no matchean con perfiles de Meta. GEM no las ve. |
| Ventana de atribución corta | iOS 14.5+, privacidad del navegador | Conversiones fuera de la ventana son invisibles aunque el píxel las registre. |
| iOS signal loss | Opt-out de tracking | Segmento de usuarios cuyas acciones no pueden observarse directamente. |

Si EMQ es 5/10 + ventana recupera el 60% de conversiones + 30% de audiencia es iOS opt-out: el sistema puede estar operando con el 25-35% de la señal real. Cada punto de mejora en EMQ tiene rendimiento compuesto.

**Prioridad de infraestructura (en orden):**
1. EMQ > 7/10 (prerequisito no negociable)
2. CAPI configurado (compensa iOS signal loss)
3. Todos los eventos del journey configurados: PageView, ViewContent, AddToCart, InitiateCheckout, Purchase
4. Parámetro 'value' en Purchase (habilita Value Optimization)

### Bootstrapping para cuenta nueva

El EAR en cuenta nueva es estructuralmente bajo independientemente de la calidad del creativo. El objetivo no es escalar — es construir señal lo más rápido posible.

1. Verificar EMQ >7/10 ANTES de gastar. Un píxel mal configurado hace que todo el gasto de bootstrapping sea señal perdida.
2. Elegir el evento de optimización más cercano a la compra que genere 50+ eventos/semana. Para la mayoría de ecommerces nuevos: AddToCart o ViewContent, no Compra.
3. Presupuesto concentrado en 1 solo ad set. La señal no se distribuye entre ad sets — cada conversión va al mismo contenedor.
4. Warm up de píxel: la semana previa, correr una campaña de tráfico para que el píxel empiece a registrar visitantes.
5. Usar Advantage+ Audience amplio. Targeting manual en cuenta nueva restringe el universo de exploración antes de que GEM tenga hipótesis propias.
6. No tocar nada durante las primeras 2-3 semanas.
7. Condición de salida: 50+ conversiones del evento de optimización por semana, consistente por 2 semanas seguidas.

### Cuándo Advantage+ Audience puede perjudicar

Si la cuenta tiene años de historial de conversiones en un nicho muy acotado y se cambia a Advantage+ Audience amplio, GEM puede explorar demasiado lejos del segmento rentable durante la fase de exploración. El costo de exploración puede ser alto. Para cuentas nuevas o con historial genérico: siempre Advantage+.

---

## BLOQUE 5 — CREATIVOS: ENTITY ID, DIVERSIDAD Y TESTING

### Diversificación real vs. falsa

| Tipo de cambio | ¿Diversificación real? |
|---|---|
| Mismo actor, distinto texto superpuesto | NO — Capa 1 idéntica |
| Mismo video, distinto copy de campo | NO — señal visual y de audio idéntica |
| Mismo ángulo conceptual, distinto coloring | NO — mensaje semántico idéntico |
| Mismo concepto, distinto actor/persona | PARCIALMENTE — depende de diferencias en escenario, plano, tono |
| Distinto hook visual (primeros 3 segundos distintos) | SÍ — patrón de engagement temprano diferente |
| Distinto ángulo conceptual (testimonial vs. demostración) | SÍ — diferencia semántica profunda |
| Distinto formato (video vs. imagen estática) | SÍ — formatos distintos = Entity IDs distintos por definición |
| Distinto ratio (9:16 vs. 1:1) | SÍ — además Andromeda los entrega en superficies distintas |
| UGC vs. producción alta | SÍ — diferencia masiva en Capa 1 |
| Distinto protagonista | SÍ — cambio de composición, plano, tono de voz |
| Distinto ángulo de beneficio (funcional vs. emocional) | SÍ — diferencia semántica profunda en Capa 3 |

### El copy como input de GEM (no solo comunicación al usuario)

El copy es procesado semánticamente por GEM para construir la representación vectorial inicial. Moldea la anchura de exploración antes de que exista historial de comportamiento.

| Tipo de copy | Qué hace GEM | Trade-off |
|---|---|---|
| Específico ("¿Sos mamá y querés más energía?") | Hipótesis inicial estrecha → exploración rápida y acotada | Converge rápido. Puede perder audiencias inesperadas. |
| Amplio ("Transformá tu energía") | Hipótesis inicial amplia → exploración extensa y costosa | Puede descubrir segmentos no anticipados. Fase de exploración más larga. |
| Coherente con visual | Señal semántica clara → menos ambigüedad para GEM | Acelera la convergencia. Default recomendado. |
| Incoherente con visual | GEM debe resolver tensión → exploración más larga | Solo si es intencional y hay presupuesto para la exploración extra. |

### Exploración vs. Fatiga creativa — el diagnóstico más crítico

Son los dos estados que más se confunden porque tienen síntomas similares. La solución es diametralmente opuesta.

| Señal | Exploración (ESPERAR) | Fatiga (ACTUAR) |
|---|---|---|
| Varianza en CPA | Alta varianza desde el inicio | CPA estable por semanas, luego sube sostenidamente |
| CTR | Inestable, sin patrón claro | Cae progresivamente con frecuencia creciente |
| Frecuencia | Baja (<1.5 custom, <1.2 frío) | Alta (>3-4 custom, >2 frío) |
| Tiempo desde lanzamiento | Primeros 7-14 días | Semanas o meses después de un período estable |
| Estado en Ads Manager | "En aprendizaje" | "Activo", fuera de aprendizaje |
| Acción correcta | No tocar nada. Esperar. | Agregar nuevos creativos al mismo ad set. No crear uno nuevo. |

**Intervenir durante la exploración como si fuera fatiga reinicia el aprendizaje y prolonga el problema. Esperar durante la fatiga como si fuera exploración quema presupuesto.**

### Criterio de ganador real (las 3 condiciones simultáneas)

1. CPA/ROAS estable por 14+ días consecutivos post-aprendizaje
2. CTR resistente a frecuencia creciente (no colapsó)
3. Toleró incremento de presupuesto 20-30% sin degradación >15% en CPA

### Secuencia de variables a testear por impacto real

1. **Concepto / ángulo** (mayor impacto): el problema que resuelve, la promesa central, el mecanismo de persuasión
2. **Formato**: video vs. imagen vs. carrusel; UGC vs. producción alta; ratio
3. **Hook** (primeros 3 segundos): determina el stop rate — señal más temprana y barata de medir
4. **Copy de cuerpo, CTA, colores**: bajo impacto aislado. Testear recién cuando concepto + formato + hook estén validados.

### Framework de los 4 ejes para diversificación real

| Eje | Variantes con Entity ID distinto |
|---|---|
| **CONCEPTO** (mayor impacto) | Testimonial / Demostración / Antes-después / Fundador / Comparación con alternativa / Educativo sobre el problema / UGC / Aspiracional / Problema-agitación-solución |
| **FORMATO** | Video 15s / 30-60s / 90s+ / Imagen estática / Carrusel educativo / Carrusel de testimonios / UGC raw vs. editado / Motion graphics |
| **AUDIENCIA DEL CREATIVO** | Usuario sin conocimiento del problema / conoce el problema no la solución / evalúa entre opciones / escéptico / segmento por estilo de vida |
| **MOMENTO DEL JOURNEY** | Top: el problema existe y no lo sabías / Middle: esta solución es la mejor / Bottom: esta solución específica es para vos, ahora |

Un portfolio correctamente diversificado cubre al menos 3 de los 4 ejes simultáneamente.

### Cuántos creativos necesita el ad set

| Presupuesto diario | Mínimo funcional | Óptimo |
|---|---|---|
| <$30/día | 3 creativos | 5-6 |
| $30-$100/día | 5-6 creativos | 8-10 |
| $100-$500/día | 8-10 creativos | 12-15 |
| >$500/día | 12-15 creativos | 18-25 |

**20 creativos con el mismo Entity ID efectivo = 1 creativo con mucho ruido. 6 creativos con Entity IDs distintos = 6 oportunidades reales en subasta. Calidad de diversidad > cantidad de anuncios.**

### Cadencia de renovación creativa (Marzo 2026)

- Cuentas pequeñas (<$30/día): revisión mensual, 2-3 creativos rotados por mes
- Cuentas medianas ($30-$200/día): revisión quincenal, 4-6 creativos rotados por mes
- Cuentas grandes (>$200/día): revisión semanal, batch nuevo cada semana

**La renovación se hace dentro del ad set, no creando uno nuevo.** El ad set acumula el modelo de audiencia aprendido. Crear un nuevo ad set destruye ese modelo.

---

## BLOQUE 6 — ESTADOS DEL AD SET

| Estado | Qué está pasando | Métricas | Acción |
|---|---|---|---|
| EXPLORACIÓN (7-14 días, <50 conversiones) | GEM busca quién convierte. Entrega a usuarios subóptimos intencionalmente. | CPA volátil, frecuencia baja, CPM alto. | No tocar nada. No matar creativos. Esperar. |
| APRENDIZAJE LIMITADO (en aprendizaje >7 días sin salir) | El umbral de señal no se alcanza. GEM no puede completar la calibración. | Gasto lento, pocas conversiones, warning en Ads Manager. | Subir el evento de optimización. Concentrar presupuesto. |
| FLUJO (post-aprendizaje, resultados estables) | GEM tiene señal suficiente. EAR preciso. Entrega consistente. | CPA/ROAS estable 7+ días. CPM estable o bajando. Frecuencia creciendo gradualmente. | Mantener estructura. Agregar creativos frescos periódicamente. Escalar ≤20-25%. |
| FLUJO + SATURACIÓN CREATIVA | El ad set fluye pero los creativos se están agotando. | CTR cayendo. Frecuencia alta. CPA subiendo. Ad set NO está en aprendizaje. | Agregar creativos nuevos con Entity IDs distintos al mismo ad set. NO crear uno nuevo. |
| FATIGA TOTAL | Creativos completamente agotados. | CTR muy bajo, CPA inmanejable, frecuencia muy alta. | Agregar batch de creativos sustancialmente distintos. |
| APRENDIZAJE REINICIADO (post-edición significativa) | Un cambio forzó a GEM a recalibrar. | Mismos síntomas que exploración inicial. | Tratar como exploración inicial. No volver a tocar. |

### Secuencia temporal ideal

1. **Días 1-3:** Exploración agresiva. CPM alto, CPA volátil, frecuencia muy baja. No intervenir.
2. **Días 4-7:** Refinamiento. El gasto se vuelve más consistente. CPA empieza a mostrar tendencia, todavía volátil.
3. **Días 7-14 (o ~50 conversiones):** Fin de exploración. Ad set sale de "En aprendizaje". GEM tiene modelo de audiencia inicial.
4. **Días 14-30+:** Flujo inicial. CPA se estabiliza. Primer momento para evaluar sostenibilidad.
5. **Semanas 4-8+:** Flujo maduro. Puede tolerar incrementos graduales de presupuesto.
6. **Señal de renovación:** CTR de algún creativo cae sostenidamente por 7+ días con frecuencia creciente → agregar creativos nuevos al mismo ad set.

---

## BLOQUE 7 — ARQUITECTURA DE CAMPAÑA

### Estructura base

```
CBO
├── Ad set 1 — Prospecting frío
│   Advantage+ Audience amplio
│   6-20 creativos con Entity IDs distintos
│   EXCLUIR: compradores últimos 30-60 días
│
├── Ad set 2 — Retargeting educación
│   Visitantes 7 días que NO agregaron al carrito
│   Mensaje: prueba social, confianza, garantía
│   ABO (control de frecuencia)
│   EXCLUIR: compradores
│
├── Ad set 3 — Retargeting decisión
│   AddToCart 14 días sin compra
│   Mensaje: testimonios de resultado + costo vs. alternativas
│   ABO
│   EXCLUIR: compradores
│
└── Ad set 4 — Remate
    InitiateCheckout 7 días sin compra
    Estáticos: oferta directa, urgencia, antes/después, reviews
    ABO
    EXCLUIR: compradores
```

**El retargeting NO es para contenido informativo sobre cómo funciona el producto.** Ese usuario ya lo sabe. El retargeting es para resolver la objeción final y crear urgencia. El contenido informativo pertenece al prospecting (dentro del video, no en el ad set de retargeting).

### Por etapa del negocio

| Etapa | Señal del píxel | Estructura | Evento de optimización | Error a evitar |
|---|---|---|---|---|
| Lanzamiento | 0-50 compras acumuladas | C1 (Tráfico/ViewContent) + C2 (AddToCart). Sin retargeting todavía. | ViewContent → AddToCart | Optimizar para Compra con volumen insuficiente → fase de aprendizaje interminable |
| Crecimiento | 50-200 compras/mes | 1 CBO prospecting + retargeting ABO. 70% en prospecting, 30% en retargeting. | Compra (si alcanza 50/semana) | Gastar más en retargeting que en prospecting: cosechás sin sembrar |
| Escala | 200+ compras/mes | Estructura base + ASC como experimento paralelo controlado. | Compra + Value Optimization cuando el volumen lo permita | Comparar ASC vs. estructura manual sin test controlado = datos sucios |

### Escalado de presupuesto

| Método | Cuándo | Riesgo |
|---|---|---|
| Vertical conservador (≤20-25% cada 3-4 días) | Ad set con aprendizaje estable | Proceso lento |
| Duplicación del ad set (original mantiene presupuesto, duplicado recibe el adicional) | Querer escalar sin perturbar el original | Dos ad sets con misma audiencia pueden competir entre sí en subasta |
| CBO con mínimos por ad set + subir budget total | Múltiples ad sets con aprendizaje sólido | GEM puede concentrar en un solo ad set si los demás tienen EAR inferior |

---

## BLOQUE 8 — DIAGNÓSTICO: LAS 8 CAUSAS DE NO-FLUJO

| # | Causa | Síntoma clave | Error frecuente | Solución |
|---|---|---|---|---|
| 1 | Señal insuficiente | Ad set en "En aprendizaje". CPA muy volátil. | Cambiar el creativo (el problema no era el creativo). | Subir el evento de optimización al siguiente nivel del funnel. |
| 2 | Señal de mala calidad | Conversiones en GA no coinciden con Meta. ROAS de plataforma mayor al real. | Optimizar creativos y estructura con datos incorrectos. | Resolver EMQ y CAPI antes que todo lo demás. |
| 3 | Creative Similarity alta | CPMs subiendo progresivamente. Alcance estancado. | Agregar más creativos del mismo estilo. | Auditar y reemplazar grupos de alta similitud con conceptos genuinamente distintos. |
| 4 | Estructura fragmentada | Múltiples ad sets en aprendizaje simultáneamente. | Crear más ad sets para "testear". | Consolidar en 1-2 ad sets con todo el presupuesto. |
| 5 | Bottom-of-funnel bias | ROAS alto pero sin crecimiento de nuevos clientes. | Creer que el sistema está funcionando bien. | Separar prospecting de retargeting con exclusiones explícitas de compradores. |
| 6 | Cost Cap por debajo del precio de mercado | Entrega muy limitada. Presupuesto que no se gasta. | Interpretar como problema de creativos o audiencia. | Pasar a Lowest Cost, medir CPA real, reconfigurar Cost Cap con dato real. |
| 7 | Fatiga creativa | CTR cayendo 7+ días con frecuencia alta. Ad set estuvo fluyendo bien antes. | Crear un nuevo ad set con creativos nuevos. | Agregar creativos con Entity IDs distintos al MISMO ad set. |
| 8 | Incoherencia objetivo-evento-landing | CTR alto, conversión post-clic muy baja. | Seguir cambiando el anuncio sin revisar el landing. | Alinear el mensaje del anuncio con la promesa del landing. |

---

## BLOQUE 9 — COMPORTAMIENTO ACTUAL MARZO 2026

### Los 5 cambios estructurales consolidados

1. **Andromeda completó rollout global octubre 2025.** GEM operativo en todas las cuentas desde mid-2025. Opera independientemente de si el anunciante adapta su enfoque o no.

2. **Targeting manual perdió efectividad.** Broad targeting supera históricamente los mejores interest stacks. Default: Advantage+ Audience amplio.

3. **Creative Similarity alta penaliza CPMs** (documentado). Diversidad de Entity IDs es supervivencia, no preferencia.

4. **90% del inventario Meta en 2026 es vertical (9:16).** Anuncios no diseñados para 9:16 dejan eficiencia de CPM sobre la mesa. Flexible Ad Format supera placements estándar.

5. **Estructuras simplificadas ganan sistemáticamente.** 1-2 ad sets de prospecting con presupuesto concentrado > 5 ad sets con presupuesto distribuido. Advertisers que reportan 20-35% mayor ROAS son los que adoptaron estructuras simplificadas y creatividad diversa.

### El cambio de paradigma permanente

Meta no es una plataforma de media buying. Es un motor de descubrimiento creativo.

- El creativo es el nuevo targeting — Andromeda lo usa como señal primaria
- La estructura de cuenta es el nuevo targeting de presupuesto — GEM aprende de contenedores estables
- La señal de datos (píxel + CAPI) es el nuevo bidding — sin señal limpia, el EAR es bajo sin importar cuánto se puje
- La paciencia es ventaja competitiva — la volatilidad temprana es exploración, no fracaso

### Medición en 2026

- ROAS de plataforma ya no es métrica confiable como indicador primario
- MER (Marketing Efficiency Ratio) y métricas blended: ingresos totales / gasto total
- Experimentos de holdout para medir incrementalidad real
- GEM puede llenar gaps de señal comparando performance actual contra historial cuando restricciones de privacidad bloquean señal directa

---

## BLOQUE 10 — REGLAS OPERATIVAS FUNDAMENTALES

1. **La señal es más valiosa que la estructura.** Siempre tomar la decisión que maximiza la acumulación de señal por unidad de presupuesto. Eso significa consolidar, no fragmentar.

2. **La estabilidad es el prerequisito del aprendizaje.** Cada cambio significativo paga el costo de reiniciar la exploración. Ese costo tiene que tener un retorno claro.

3. **El creativo es la única palanca de alta frecuencia.** La estructura se toca poco y con cuidado. El creativo se renueva regularmente con diversidad real de Entity IDs.

4. **El copy es un input de GEM, no solo comunicación al usuario.** La especificidad del copy define la anchura de la exploración de GEM. Ser consciente de ese trade-off.

5. **El píxel limpio es más valioso que cualquier optimización de campaña.** EMQ bajo hace que toda la señal sea parcialmente invisible para GEM.

6. **El evento de optimización define la velocidad de aprendizaje.** Elegir el evento más cercano a la compra que genere 50+ conversiones semanales.

7. **Andromeda decide si el anuncio compite. GEM decide si gana.** Son fallas distintas. El diagnóstico correcto requiere entender en cuál de las dos etapas está el problema.

8. **La paciencia es ventaja competitiva en 2026.** La volatilidad temprana es exploración, no fracaso. Interrumpirla solo la prolonga y la encarece.

9. **La diversidad creativa es supervivencia en 2026.** Creative Similarity alta = CPMs más altos. No es opcional.

10. **No confundir el cheat del sistema con performance real.** Sin separar prospecting de retargeting, Meta va a concentrar el presupuesto donde el EAR es más fácil de predecir — que es siempre el bottom of funnel.

---

## TABLA DE CONFIABILIDAD EPISTEMOLÓGICA

| Afirmación | Nivel | Fuente |
|---|---|---|
| +5% conversiones Instagram / +3% Facebook Feed con GEM (Q2 2025) | DOCUMENTADO | Meta oficial |
| 4× eficiencia arquitectural de GEM vs. generación anterior | DOCUMENTADO | Engineering at Meta Nov 2025 |
| Umbral de 50 conversiones semanales para salir de aprendizaje | DOCUMENTADO | Meta Help Center |
| Andromeda penaliza Creative Similarity con CPMs altos | DOCUMENTADO | Social Media Examiner Dic 2025 + múltiples fuentes |
| 90% del inventario Meta es vertical en 2026 | DOCUMENTADO | Anchour Feb 2026 |
| Ventana mínima sin tocar: 50-75 conversiones o 1 semana | DOCUMENTADO | Search Engine Land Feb 2026 |
| GEM calcula EAR específicamente por par usuario-anuncio | INFERENCIA de arquitectura | Consistente con "keyed by the ad to be ranked" en Sequence Learning paper |
| Ad set pausado 7-14 días pierde aprendizaje notablemente | INFERENCIA de industria | Comportamiento observado. No documentado con número exacto por Meta. |
| "2 semanas de 50+ conversiones antes de subir el evento" | INFERENCIA | Síntesis de práctica de industria (Foxwell, Perpetual Traffic). No documentado por Meta. |
| Cost Cap estanca cuando está por debajo del precio de mercado real | INFERENCIA lógica | Deducción directa de la mecánica de second-price auction. |
| 30 anuncios similares = 1 ticket en Andromeda | INFERENCIA de arquitectura | Consistente con documentación de embedding y retrieval. No explicitado con ese término por Meta. |

---

*Compresión del chat completo — Meta Ads: naturaleza, entendimiento y aplicación | Marzo 2026*
*Fuentes primarias: Engineering at Meta (engineering.fb.com) | Search Engine Land | Social Media Examiner | Anchour | Foxwell Digital | Perpetual Traffic*
