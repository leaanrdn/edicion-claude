# FICHA DE ESTILO — «3 clones / cuál es la DIFERENCIA» (xception › edicion)
**Nombre corto: CLONES** · guardado 26-11 · catálogo: `analisis/estilos/CATALOGO.md`

## CONDICIONES DE USO (si falla una ⛔, este estilo NO va)
- ⛔ **Guión de 2-4 categorías PARALELAS nombradas** («3 tipos de…», «cuál es la diferencia entre A, B y C», «X vs Y»),
  cada una con su tramo propio de **≥ 8 s**. Un guión lineal (una idea, testimonio, dolor → solución) no sirve: el
  clonado no tendría qué representar.
- ⛔ **Material GRABADO A PROPÓSITO:** trípode fijo, misma luz, cuerpo entero, **una toma por categoría** (+ intro y CTA
  en el clon que corresponda), la persona siempre en SU tercio (izq · centro · der) sin cruzar al de otro, fondo
  quieto (sin gente pasando ni sombras que cambien). Material ya grabado en un solo plano o cámara en mano → NO.
- ⛔ **Una sola persona real.** Avatar IA sólo si salen N tomas con el MISMO fondo exacto (en Flow casi nunca) → no.
- ⛔ **Aire arriba:** las cabezas por debajo del ~40 % del alto (titular + etiquetas viven ahí).
- Tono **didáctico / comparativo / explicativo**; consciencia de solución o de producto. No para hook de miedo/dolor
  (Lalanne de Mentra) ni para tono médico grave.
- Duración **45-90 s** (menos de 45 s no da tiempo a que el sub viaje por los 3).
- Producto que tiene que verse grande → NO (no hay b-roll full; sólo capturas chicas sobre el torso).
- **Se adapta (libre):** el texto del titular = la PREGUNTA del guión (≤ 2 renglones); las etiquetas = los nombres de
  las categorías (≤ 18 car.); el rojo #FB3813 se cambia por UN color saturado de la marca si mantiene ≥ 3:1 contra
  blanco; la canción por otra lo-fi/R&B tranquila.

Ref: https://www.instagram.com/p/DfVkX5jtNV8/ («Tu contenido puede tener vistas y aun así no generar clientes.») ·
archivo `analisis/estilos/xception-vistas-clientes/ref/ref.mp4` · 89,6 s · 720×1280 · 29,97 fps.
Medidas en px **sobre 1080×1920** (×1,5 del original). Mediciones: `med/` (OCR 15 fps `ocr_crudo.json`, palabras
`palabras.json`, Gemini `texto.json`, música `musica.json`, recortes `med/crops/`).

## Qué es, en una línea
UNA toma fija de 89 s con la MISMA persona clonada 3 veces de cuerpo entero (izq · centro · der), cada clon = una
categoría del guión con su etiqueta roja encima; habla el clon del tema y el subtítulo en cápsula salta a su pecho.

---

## 0) TIPOGRAFÍA MILIMÉTRICA

Inventario: **4 usos, 2 familias** (geométrica black para el titular · grotesca bold para etiquetas y subs).

| # | uso (clase) | tiempo | familia (medida) | peso | caja | alto tinta | ancho | color | caja/fondo | borde/sombra | posición | animación |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | «cuál es la» (cartel estático, renglón 1) | 0-89,6 | Archivo w900 / Montserrat Black (IoU del renglón 2; **parecida**) | 900 | minúscula, tracking apretado (≈ −3 %) | 50 px (x-height+asc.) | 236 px (x 158-394) | #FDFDFF | no | sombra suave corrida ≈ (−4, +6) px, no medible fino | y 312-360, alineado a la IZQ con T2 | ninguna (está desde el cuadro 0) |
| T2 | «DIFERENCIA» (cartel estático, renglón 2) | 0-89,6 | **Archivo w900** 1,103 · Montserrat-Black 1,051 (`tipografia_referencia`) | 900, condensado leve | MAYÚSCULA | **108 px de mayúscula** | 765 px = **71 % del ancho** (x 162-927) | **#FB3813** | no | sombra suave (mismo offset) | y 369-476; interlineado con T1 ≈ 9 px (pegados) | ninguna |
| T3 | etiquetas «Autoridad» · «Conexión personal» (2 renglones) · «Viralidad» (cartel estático con caja) | 0-89,6 | grotesca bold redondeada tipo **Montserrat ExtraBold / Poppins Bold** (**parecida**: el script no separó el texto del brillo) | 700-800 | Oración | ≈ 30 px de x-height · 1 renglón; 2 renglones con interlineado ≈ 0,9 | caja **238 × 98 px** las tres iguales (ancho FIJO, no se adapta al texto) | texto #FDFAF5 | **#FB3813 sólido, radio ≈ 15 px**, padding x ≈ 26 px | sombra exterior suave oscura (no medible fino) | y 678-776 (centro y≈727); x centrada sobre la cabeza de cada clon (x 99-336 · 417-656 · 726-962) | ninguna |
| T4 | **subtítulo** (sub básico en cápsula) | 0-89 | grotesca bold apretada tipo **Archivo ExtraBold / Inter Black** (**parecida**, sin IoU: rojo sobre blanco no lo separa el script) | 800 | minúscula (respeta la mayúscula inicial de oración) | ≈ 30 px x-height · renglón OCR 38-50 px | renglón ≤ 16 car.; **1-2 palabras por cápsula** | **#E8422C** (rojo un toque más apagado que el titular) | **píldora blanca #FFFCFB por renglón** (cada renglón su propia píldora; 2 renglones = 2 píldoras apiladas con 3-4 px de luz), alto ≈ 58 px, padding x ≈ 30 px, radio ≈ 18 px | brillo/sombra roja-gris difusa alrededor (no medible fino) | centro y ≈ **1070 px (55,7 % del alto) = PECHO del clon que habla**; x = centro del clon (0,24 · 0,49 · 0,78 del ancho) | **ENTRADA y SALIDA EN SECO** (medido cada 2 cuadros: de un cuadro al otro, sin escala ni fundido) |
| T4b | énfasis «"ACV"» (texto dinámico PUNTUAL, CTA) | 78,8-79,6 | misma familia que T4 | 900 | MAYÚSCULA con comillas | **≈ 150 px** (×5 el sub) | 381 px | #FA3914 | píldora blanca 412 × 146 px | igual T4 | debajo de «Comenta», centro y ≈ 1150 | entra en seco, dura 0,8 s |
| T4c | «Comenta» (sub SIN píldora, sólo en el CTA) | 78,2-79,6 | misma T4 | 800 | Oración | 28 px de tinta | 156 px | #FB3813 | **sin caja** | no | y 1046-1072, sobre el clon del centro | seco |

Contraste medido (WCAG, HEX contra HEX): T3 blanco sobre #FB3813 = 3,55:1 · T4 #E8422C sobre blanco = 3,92:1 ·
T4b = 3,71:1 · T2 rojo sobre el pasillo: **no medido** (fondo variable). **No medible:** tracking exacto, radio exacto de esquinas (± 3 px), parámetros de la
sombra. Fuentes gratis: Archivo, Montserrat, Inter → Google Fonts (están en el disco).

---

## A) LO MEDIDO

### 1. Texto y subtítulos
- **3 clases:** CARTEL estático (titular T1+T2 y 3 etiquetas T3, fijos los 89 s) · SUB BÁSICO en cápsula (T4) · 1 TEXTO DINÁMICO
  puntual en el CTA (T4b «"ACV"» grande).
- **Sub:** 142 cápsulas en 89 s · duración mediana **0,60 s** (mín 0,20 · máx 1,34) · 1-2 palabras (2 renglones sólo
  cuando el par no entra: «necesitas / contenido», «conexión / personal»). Una sola lectura por momento.
- **Dónde va el sub = QUIÉN HABLA** (la firma): salta de clon en clon con el tema:
  - 0,0-1,7 izq («Si creas contenido pero no vendes») · 2,0-5,1 centro («estos son los tres tipos…») ·
    5,6-8,0 der (la LISTA «Autoridad, conexión personal y viralidad»)
  - 8,1-24,9 **izq = Autoridad** · 25,1-40,0 **centro = Conexión personal** · 40,0-78,0 **der = Viralidad** (y el
    cierre «el error de la mayoría…»)
  - 78,2-85,1 centro = CTA («Comenta "ACV"…») · 85,3-89 der (última frase).
- Resaltado: ninguno por color dentro del sub; el único énfasis es T4b (la palabra clave del CTA, ×5).

### 2. Cortes y ritmo
- **0 cortes de plano** (scene > 0,12: ninguno) · **0 zoom** (`medir_zoom_apertura`: sin cambio ≥ 2 %) · cámara fija.
- El ritmo lo dan: el **salto del sub** de clon a clon (14 cambios de hablante, en el PUNTO donde cambia el tema), la
  cápsula que cambia cada 0,6 s y los inserts.
- Habla continua (voz arranca a 0,44 s, sin respiraciones largas visibles); cómo se recortaron silencios: **no medible**
  (el clonado oculta los cortes de audio de cada clon).
- Arranque 0-3 s: titular + etiquetas + los 3 clones YA en cuadro desde el cuadro 0; sin golpe, sin whoosh (medido).

### 3. B-roll, inserts y overlays
- **0 % sin la persona**: no hay b-roll full ni split.
- **Inserts (capturas verticales de redes: perfiles, notificaciones, posts)** en ≈ 11-14 · 17-27 · 30-33 · 40-41 · 45-47 ·
  56-60 · 63-68 s: **≈ 11-12 % del ancho (≈ 120 px) × 12-16 % del alto**, pegados **debajo del sub, sobre torso/piernas
  del clon que habla**, esquinas casi rectas, sombra suave. Disparo: «Por ejemplo…», «responder las preguntas»,
  «mostrar tu metodología», «tu historia», «opiniones fuertes»… = ilustran el EJEMPLO que se nombra. Duran 1-3 s.
- Overlays fijos: titular + 3 etiquetas (la estructura del guión puesta en pantalla desde el segundo 0).

### 4. Sonido, transiciones y color
- **Música:** «Dark Red» — Steve Lacy (Shazam, 3/7 ventanas) desde 0:00 de la canción, sigue de fondo; nivel vs voz y
  ducking **no medidos** (bajo, la voz manda).
- **SFX:** Gemini marca pop/swoosh al entrar inserts (≈ 9 · 16,5 · 21 · 31 · 40 · 56,5 s) — **confianza baja**, no medido
  con onda.
- **Transiciones:** ninguna (toma única).
- **Color:** natural, piel cálida-neutra, fondo frío gris/verde (vidrio y pared), contraste medio, saturación baja → el
  ROJO #FB3813 es lo único saturado del cuadro. Sin grano ni viñeta visibles.

## B) EL AIRE
- **Adjetivos:** limpio · didáctico · ordenado · editorial · tranquilo.
- **FIRMA:** la persona clonada ×3 = las 3 categorías del guión, con la etiqueta encima; el sub (y el insert) viaja al
  clon que tiene la palabra. La estructura del guión se VE en el espacio.
- **Nunca:** cortes de plano, zoom, luces, b-roll full, texto en mayúscula en el sub, colores fuera de rojo+blanco.
- **Libertad:** qué capturas van como insert, la pose/gesto de cada clon, la canción (otra lo-fi/R&B tranquila), el
  número de clones (2-4) según cuántas categorías tenga el guión.

## Choques con `reglas/` (gana la referencia)
1. **Sub con caja** (píldora blanca) — regla: sub/eventual JAMÁS con caja → aplico la píldora.
2. **Sub sobre el PECHO** del clon (y ≈ 1070) — regla: sub pegado a cabeza+cuello del lado con más aire → aplico el pecho.
3. **Contraste < 4,5** (sub 3,92 · etiquetas 3,55 · «ACV» 3,71) — regla: ≥ 4,5 (GRANDE ≥ 3:1) → aplico los colores de la ref.
4. **Titular ARRIBA no centrado en el hueco** y=0↔pelo (está en y 312-476 con el pelo en ≈ 860) → aplico su altura.
5. **Toma fija 89 s sin cambio de formato/zoom** — regla FOUNDER «algo distinto cada 3 s de a-roll» → lo distinto es el
   salto del sub + inserts, como en la ref.
6. **Sub en 2 renglones con corte seco** — compatible con «REVELA SECO»; el «sin karaoke en FOUNDER» no choca.
7. **Inserts sobre el torso** de la persona (≈ 11 % del ancho) — compatible con «ningún texto tapa la cara»: nunca suben
   del pecho.

## Para aplicarlo hace falta (material)
Grabar **N tomas con trípode fijo y la misma luz**, una por categoría (y la intro/CTA en el clon que corresponda), con la
persona parada en su tercio. El clonado = 3 tomas enmascaradas sobre el mismo fondo (`matte`/RVM del sistema). Sin eso
el estilo NO se puede aplicar a material ya grabado (sólo su tipografía y sus cápsulas).
