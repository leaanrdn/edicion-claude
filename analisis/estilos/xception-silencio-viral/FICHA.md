# FICHA DE ESTILO — «Nadie empieza un video sin hablar» (xception › edicion)
**Nombre corto: REMATE SERIF** · guardado 26-11 · catálogo: `analisis/estilos/CATALOGO.md`

## CONDICIONES DE USO (si falla una ⛔, este estilo NO va)
- ⛔ **Persona hablando a cámara** (founder/creador real o avatar). VO sobre b-roll → NO.
- **Encuadres: con UNO alcanza** (corregido 26-11, Leandro «¿qué te bloquea?»: nada). La ref cambia de lugar en cada
  bloque del guión, pero dentro de cada lugar ya alterna medio ↔ cerrado con jump-cut; con una toma, el cambio de
  bloque = salto de zoom digital fuerte (100 → 115-120 %) + light leak + cambio de tono. 2-4 lugares = mejor, no
  obligatorio. ⛔ (corregido 28-11, Leandro): TODAS las tomas son ESTÁTICAS (trípode); el «temblor» medido era el zoom digital, no cámara en mano.
- ⛔ **Guión con REMATES:** ≥ 1 frase cada ~10 s que termine en una palabra-golpe (la que va en serif). Guión plano,
  enumerativo sin remates → NO (el serif quedaría puesto al azar).
- ⛔ **Bloques NOMBRADOS** (un método, pasos, una técnica con nombre): son los títulos T3/T4. Si el guión no nombra
  nada, se pierde la mitad del sistema → usar sólo si hay ≥ 1 nombre.
- ⛔ **Luces (16 light leaks) y B/N** chocan con NUNCA LUZ → el estilo va SÓLO con el OK explícito de Leandro para ese
  video; sin OK, no se aplica (no se aplica «a medias» sin luces: pierde la firma).
- Habla **rápida (≥ 3 palabras/s)** y tono **enérgico / creator / lúdico**: marca personal, infoproducto, ecom joven.
  NO para tono médico/grave ni público 30+ con tinnitus (Mentra) salvo pedido.
- Hay **UI para mostrar** (comentarios, posts, capturas, follow) o se generan con `ugc-generadores`.
- Arranque: 1-2 s **sin hablar** con un gesto + zoom doble; si el material arranca hablando, se usa el gesto de otra toma.
- Duración **30-75 s**.
- **Se adapta (libre):** qué palabras van en serif (siempre el remate emocional, nunca dos seguidas), las piezas de UI,
  la canción (hip-hop/trap suave), qué tramos van en B/N (siempre lo negativo/objeción).

Ref: https://www.instagram.com/p/DGRMqZayI8b/ · archivo `analisis/estilos/xception-silencio-viral/ref/ref.mp4` · 69,5 s ·
1080×1920 · 23,98 fps. Mediciones en `med/` (OCR 15 fps `ocr_crudo.json`, `palabras.json`, Gemini `texto.json`,
`musica.json`, recortes `med/crops/`). Px = nativos 1080×1920.

## Qué es, en una línea
Talking head de UNA creadora, cámara FIJA (trípode), en 4 locaciones de la casa; montaje rápido con **light leaks** en cada
cambio de tema, **blanco y negro** en las objeciones, sub chiquito blanco en el centro y el **remate de cada frase en
serif cursiva gigante** debajo.

---

## 0) TIPOGRAFÍA MILIMÉTRICA
Inventario: **5 tipografías** (sub · remate serif · título-método · título-sección · sticker CTA).
IoU del script < 0,6 en todas → **todas «parecidas»** (se dice cuál gana y por qué).

| # | uso (clase) | tiempo | familia | peso | caja | alto (caja OCR) | ancho | color | caja/fondo | borde/sombra | posición | animación |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | **subtítulo** (sub básico) | todo | geométrica redondeada tipo **Outfit / Urbanist** (Outfit w300-400 gana en «GUARDALOOO», misma familia a ojo; Gemini: Montserrat/Poppins 500) | 400-500 | Oración / minúscula | **≈ 64 px** (x-height ≈ 26 px) | renglón ≈ 25 % del ancho (13-47 %) | #FCFBFA | **sin caja** | sombra negra difusa 20-30 % (Gemini; no medida) | centro **y ≈ 965 px (50 %)**, centro x 0,50 = **pecho/cuello**, fijo | **seco** entra y sale (cada 2 cuadros, sin escala ni fade) |
| T2 | **remate** (texto dinámico PUNTUAL): «views igual» · «una oportunidad» · «atención» · «scrolleas» · «inesperado» · «el scroll» | 8,7-9,3 · 31,9-32,7 · 36,2-36,6 · 41,6-42,3 · 51,1-51,8 · 56,2-56,4 | **serif caligráfica cursiva gruesa** (tipo Playfair Display Black Italic con remates de pincel) — **no está en la biblioteca** (Pacifico sale 1.º con puntaje negativo) → gratis más cercana a elegir: Playfair Display 900 Italic | 800-900 | minúscula | **136-158 px** (≈ 2,3× el sub) | 40-71 % del ancho | #FCFBFA | sin caja | sombra suave | **pegado DEBAJO del sub** (y 980-1135), centrado | seco; dura **0,4-0,8 s** |
| T3 | «T-R-I-C-S» (título del método) | 12,3 · 21 · 64-67 | grotesca de ancho normal tipo **Bricolage Grotesque w500** (0,886, el mejor) | 500-600 | MAYÚSCULA con guiones, tracking **muy abierto** (≈ +15 %) | **102 px** | 585 px = **55 %** | #FDFCFD | sin caja | sombra corrida | debajo del sub (y 1004-1106) | seco |
| T4 | «Interrupción de patrón» (título de sección) | 22,0-22,9 | geométrica **light** tipo **League Spartan w300 / Nunito 300**, con la **«I» capitular ≈ 2× más alta y bold** | 300 (I = 700) | Oración | 104 px (I ≈ 200 px) | **88 %** del ancho | #FDFAFA | sin caja | sombra suave | y 1020-1123, alineado a la izq. x ≈ 80 | seco |
| T5 | «GUARDALOOO» + ícono de guardado (sticker CTA) | 18,3-18,6 | **Outfit w300** (0,883) | 300 | MAYÚSCULA | 94 px | 70 % | #FAF8FB | sin caja | sin sombra | **abajo izq.** y 1404-1498 | entra y **sale DESLIZANDO a la izquierda** (≈ 6 cuadros) |
| T6 | «lo mismo / de siempre» | 45,9-46,6 | serif negra (tipo T2 sin cursiva) | 700 | minúscula | 134-142 px | 43-49 % | negro | sobre los mockups blancos | — | **arriba** y 92-348 | seco |

Contraste: T3 4,74:1 · T5 7,09:1 · T1/T2 sobre piel/jean 1,4-2,4:1 (medido por el script, fondo variable).
**No medible:** sombra exacta, la serif de T2 (no está en el disco), interlineado sub↔remate (≈ 0-10 px, pegados).

## A) LO MEDIDO

### 1. Texto y subtítulos
- **Sub básico** corrido (T1), 1-3 palabras, mediana **2 palabras**, dura mediana **0,40 s** (0,23-1,19). Una lectura.
- **Remate serif** (T2) = la PALABRA CLAVE del final de la frase, ×2,3, debajo del sub (el sub muestra el arranque:
  «pero esto es» + «*una oportunidad*»). 6 veces en 69 s ≈ **1 cada 10 s**, siempre en el remate emocional.
- **Títulos** del método/sección (T3, T4) cuando se NOMBRA el método o la técnica. Sticker «GUARDALOOO» (T5) en la promesa.
- Al final (57-64 s) el sub baja a y ≈ 0,535 (más abajo, por el encuadre sentada).

### 2. Cortes y ritmo
- **≈ 30 cortes reales** + ráfagas de 2-4 cuadros = las transiciones (63 cambios de escena detectados; 4-14 cada 10 s).
- **4 locaciones**: A 0-11 (parada, plano medio) · B 12-21 (living, cuerpo entero → punch-in) · C 22-46 (sentada en
  banco) · D 47-69 (mesa con tablet). Cambio de locación = cambio de BLOQUE del guión (gancho · método · técnica · CTA).
- Dentro de cada locación: saltos de plano medio ↔ más cerrado (jump-cut con zoom).
- **Arranque 0-3 s:** silencio + gesto, y **doble zoom de apertura** (medido): −12 % en 0,25 s ease-out (cuadros 6-10)
  y enseguida **+20 % progresivo en 1,75 s**. Cámara FIJA en todas las tomas (corregido 28-11, Leandro; el 1,5 px medido era el zoom, no temblor de mano).
- Silencios: recortados (habla continua; 249 palabras en 69 s ≈ 3,6 palabras/s).

### 3. B-roll, inserts y overlays
- **0 b-roll filmado**: todo es **pantalla/UI**.
- Recuadro de reel propio (3-5 s, 47-48 s): 36-50 % del ancho, sobre el torso, entra semitransparente→opaco y vuelve
  **subiendo desde abajo**.
- Comentarios de Instagram apilados (6-7 s, «algunos lo amaron, otros lo odiaron»): 76-85 % del ancho, abajo, entran
  **en escala de a uno**.
- Pantalla completa blanca con 3 mockups de celular (44-46 s, «intros iguales, lo mismo de siempre»), con corazones.
- Doodle de bombita que se dibuja sobre la cabeza (58,7 s, «no se te cae una idea»).
- Chip «@usuario · Follow» con cursor que hace click (67,5 s, «seguime»).

### 4. Sonido, transiciones y color
- **Música:** «Million Dollar Baby» (Tommy Richman, versión papi drumz), hip-hop; nivel/ducking **no medidos**.
- **Transiciones:** **light leak / flash analógico ≈ 300 ms** en ≈ 16 cambios (2,8 · 6 · 8,2 · 11,2 · 16 · 20 ·
  21,8 · 28,2 · 32,8 · 40,2 · 43,5 · 46,8 · 50,2 · 53,2 · 57,5 · 64,2); whip con motion blur en 6 y 41.
- **SFX (Gemini, confianza media):** whoosh con cada light leak · pop en comentarios y sticker · **alarma** real cuando
  dice «una alarma» (37 s) · click de mouse en el Follow.
- **Color:** cálido y saturado de base; **B/N de alto contraste** en las objeciones/lo negativo (17,5-19 «no hay
  manera» · 25-27 «se aburre de la monotonía» · 36,8-38 «alarma» · 49 «silencio total»).

## B) EL AIRE
- **Adjetivos:** enérgico · cálido · casero-cuidado · lúdico · «creator» de Instagram.
- **FIRMA:** sub chiquito + **remate en serif cursiva gigante** debajo; light leaks en cada cambio de tema.
- **Nunca:** sub con caja, sub en mayúsculas, b-roll de stock, dos remates seguidos, texto tapando la cara.
- **Libertad:** qué palabras van en serif (siempre el remate emocional), las locaciones, los elementos UI.

## Choques con `reglas/` (gana la referencia)
1. **Light leak ≈ 16 veces** — regla: NUNCA LUZ salvo 3 casos (y nunca dos a < 2 s: acá 20,0 y 21,8) → aplico las luces.
2. **Sub chico, centrado al 50 % sobre el pecho** — regla: pegado a cabeza+cuello del lado con más aire → aplico el centro.
3. **Sub + remate a la vez** (dos lecturas en el mismo tramo) — regla: el texto eventual REEMPLAZA al sub → aplico los dos.
4. **Instrument Serif/serif sólo GRANDE** — compatible (el serif va grande).
5. **Contraste** del sub sobre piel/jean 1,4-2,4 — regla ≥ 4,5 → aplico sombra suave como la ref (riesgo de lectura).
6. **Títulos en 88 % del ancho** (T4) — regla de cartel: renglón al 75 % → aplico 88 %.
7. **Zoom de apertura doble** (−12 % y +20 %) — regla: apertura varía por video → compatible.

---

# COMPARATIVA de las 2 fichas de la colección «edicion»

| | **3 clones** (`xception-vistas-clientes`) | **Silencio viral** (`xception-silencio-viral`) |
|---|---|---|
| Ritmo | 0 cortes, 1 toma fija de 89 s | ≈ 30 cortes + 16 light leaks en 69 s |
| Formato | misma persona ×3, una por categoría | 1 persona, 4 locaciones (una por bloque) |
| Sub | rojo en píldora blanca, sobre el pecho del clon que habla | blanco sin caja, chico, al centro |
| Énfasis | 1 (CTA «"ACV"» ×5) | remate serif cursivo ×2,3 cada ≈ 10 s |
| Inserts | capturas chicas (11 %) sobre el torso | UI grande: comentarios, mockups, follow, doodle |
| Color | natural frío, sólo el rojo satura | cálido saturado + B/N en objeciones |
| Música | «Dark Red» (lo-fi tranquilo) | «Million Dollar Baby» (hip-hop) |
| Material | 3 tomas con trípode (grabar a propósito) | **cualquier talking head** (mejor con 2-4 lugares) |
| Choques | 7 (caja, pecho, contraste…) | 7 (luces, doble lectura, contraste…) |
