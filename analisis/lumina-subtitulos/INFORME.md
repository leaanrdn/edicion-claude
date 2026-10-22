# Análisis de subtítulos — @lumen.caba (barra LED Lumina)

Archivo: `ssstik.io_@lumen.caba_1783813337119.mp4` · 576×1024 · 30 fps · **38.6 s** · vertical 9:16.
Análisis hecho midiendo los frames reales (10 fps + 30 fps en arranques) y muestreando el hex de los glifos.

---

## 1. Veredicto en una línea

El video **NO usa color en el texto**: **todo es blanco puro (#FFFFFF)**. La jerarquía y el "ritmo"
se logran con **tamaño**, una **fuente manuscrita** para palabras suaves, **garabatos dibujados a mano**
y **corte seco palabra por palabra** — no con colores ni con animaciones de easing por palabra.
(La planimetría que pasaste describe otra cosa; ver §6.)

---

## 2. Configuración global (MEDIDA del video)

| Parámetro | Valor real medido |
|---|---|
| **Tipografía base** | Palo seco muy pesado, todo MAYÚSCULAS. Compatible con **The Bold Font** o **Montserrat ExtraBold**. |
| **Tipografía de acento** | **Manuscrita/cursiva** (marker) para palabras suaves: *sola, real, algo en*. |
| **Color** | **#FFFFFF blanco** en el 100% de las palabras. Cero excepciones. |
| **Tamaño base (palabra suelta)** | Cap-height ≈ 46 px en 576w → **≈ 86 px** escalado a 1080w → em **≈ 120–130 px**. |
| **Tamaño keyword/marca** | LUMINA y los remates ≈ **1.4–1.8× la base** (≈ 160–200 px em). |
| **Sombra** | Drop-shadow/contorno negro suave para despegar del fondo (legible sobre claro y oscuro). |
| **Posición palabra suelta** | **Centrada horizontal (50%)**, vertical **≈ 57% de alto** (y ≈ 1100 en 1920). Es decir, apenas por debajo del centro, no en el centro exacto. |
| **Posición bloques de remate** | Suelen ir **alineados a la izquierda** y más arriba (tercio superior/medio). |
| **Animación por palabra** | **Corte seco.** Bounding-box pixel-idéntico mientras la palabra está en pantalla y cambia a la siguiente en 1 frame (~33 ms). Sin fade, sin scale-in, sin slide, sin spring, sin "scale continuo". |
| **Animaciones especiales** | Solo en remates: **type-on letra por letra** (ALUMINIO, LUMINA) y **build por líneas** (bloque de cierre). |
| **Ritmo** | Sincronizado a la voz, 1 palabra cada **~0.2–0.5 s**. |

---

## 3. Los 4 recursos que le dan el estilo (esto es lo que hay que robar)

1. **Jerarquía por TAMAÑO, no por color.** En los remates, la palabra clave va grande y los
   conectores chicos, apilados: `BARRA LED` grande / `DE ALUMINIO` chico · `SE` chico / `ENCIENDE` grande.
2. **Fuente manuscrita para la palabra suave.** El cierre emocional de la frase (*sola, real, algo en*)
   va en cursiva manuscrita, en minúscula, pegada abajo a la derecha de la palabra grande.
3. **Garabatos dibujados a mano** (subrayados/rulos/brocha blanca) sobre palabras puntuales
   (ENCHUFE, SE, LUMINA, real). Refuerzan sin agregar color.
4. **Type-on + build en los remates de marca.** El nombre se "escribe" letra por letra
   (ALUMI→ALUMINIO, LUMIN→LUMINA) y el bloque final se arma línea por línea.

---

## 4. Desglose plano por plano (palabras REALES en pantalla)

Palabra suelta = blanca, centrada, corte seco. **Negrita** = keyword grande. *cursiva* = fuente manuscrita.

### Shot 1 — El problema · armario a oscuras (0.0–3.4 s)
`EL · ROPERO · A · OSCURAS · EL · RINCÓN · DEL · BAÑO · DONDE · NO · LLEGA · NINGÚN · REFLEJO`
— una por una, centradas. Fondo: placard oscuro, viñeta natural.

### Shot 2 — Se agrava · alacena (3.4–5.7 s)
`LA · ALACENA · DONDE · NO · ENCONTRÁS · NADA` — una por una.
~5.6 s ya entra chico "TODOS ESOS" anticipando el remate.

### Shot 3 — El patrón común · enchufe (5.7–10 s)  ← primer bloque de remate
- **Bloque:** **TIENEN** / *algo en* / **COMÚN** (jerarquía de tamaño + manuscrita).
- **Bloque:** NO HAY UN / **ENCHUFE** con **garabato de brocha blanca**.
- Luego sueltas: `Y · HASTA · AHORA · NO · HABÍA · UNA · SOLUCIÓN`.

### Shot 4 — La solución · producto (10.8–13.4 s)
- **Bloque:** **BARRA LED** / *de aluminio*.
- **LUMINA** grande, **blanca** (no cyan), centrada arriba.
- `TIENE` suelta.
- **Bloque:** DE SENSOR / **PROXIMIDAD**.

### Shot 5 — Demostración funcional (13.4–26 s)
- **Bloque:** SE / **ENCIENDE** / *sola* (+ garabato). Luego **SE APAGA** / `CUANDO · TE · ALEJÁS`.
- Sueltas de datos: `ESO · HACE · … · BATERÍA · DURE · … · SEMANA · … · NORMAL`.
- `CUANDO · NECESITA · CARGA · NO · DESINSTALÁS · NADA`.
- `CARGÁS · POR · USB · EN · CUALQUIER · ENCHUFE · DE · LA · CASA`.
- `LA · BARRA · SE · QUEDA · EXACTAMENTE · DONDE · LA · PUSISTE`.

### Shot 6 — Características + cierre (26–38.6 s)
- `ADEMÁS · PODÉS ELEGIR · ENTRE · TIPOS · DE LUZ`.
- **CÁLIDA · NEUTRA · FRÍA** — grandes, **las tres BLANCAS** (no naranja/blanco/azul). El color lo pone
  el METRAJE (la luz cambia de cálida a fría), el texto queda blanco.
- **ALUMINIO** con **type-on letra por letra** + *real* manuscrita. `NO · PLÁSTICO · … · 2 MESES`.
- `Y VOS · QUE ESPERÉS · MEJORAR · TU · DÍA A DÍA`.
- **Build de cierre:** **LUMINA** (type-on) → agrega *LA FORMA MÁS* → agrega **SIMPLE DE MEJORAR**
  (bloque apilado, izquierda) → `LOS ESPACIOS` → `TODOS LOS DÍAS`.

---

## 5. Colores muestreados (prueba de que es todo blanco)

| Palabra | Resultado del muestreo de glifo |
|---|---|
| LUMINA (11.2 s) | 28.041 px **blancos**, 0 saturados. |
| LUMINA cierre (35.7 s) | 40.150 px **blancos**. |
| CÁLIDA / NEUTRA | **blancos** (el naranja detectado es la luz LED del fondo, no la letra). |
| FRÍA | **blanca** (el azul que aparecía en el scan era el puño del buzo azul del actor). |
| Keywords varios | blancos; todo tono cálido/azul provenía del metraje, nunca del texto. |

---

## 6. Diferencias con la planimetría que pasaste

Tu planimetría es un **guion de diseño ideal**, pero **no coincide con este video**. Lo real:

| Aspecto | Planimetría (lo que pasaste) | Video REAL |
|---|---|---|
| Colores | luz #FFD700, LUMINA #00FFFF, no #FF3333, sensor #00FF00, cálida/neutra/fría naranja/blanco/azul… | **Todo #FFFFFF.** Cero destacados de color. |
| Animación por palabra | Fade in, scale 80→100%, slide up, spring, scale continuo… | **Corte seco, palabra estática.** Sin easing por palabra. |
| Posición | (540, 960) centro exacto | **(≈540, ≈1100)** — 57% de alto, apenas bajo el centro. |
| Guion | "A oscuras, ese rincón donde no llega luz…" | El guion hablado real es otro (ver §4). |
| Jerarquía | por color | **por tamaño + fuente manuscrita + garabatos**. |

Coincide: tipografía (**The Bold Font / Montserrat ExtraBold**), tamaño base **~130 px**, sombra negra,
mayúsculas, ritmo palabra-por-palabra.

---

## 7. Cómo replicarlo (receta)

1. **Todo blanco**, Montserrat ExtraBold / The Bold Font, MAYÚSCULAS, sombra negra suave.
2. Base ~130 px em, **centrado horizontal**, **y ≈ 57%**.
3. **Corte seco** palabra por palabra, sincronizado a la voz (~0.2–0.5 s c/u). Nada de easing por palabra.
4. En los **remates de frase**: bloque apilado con keyword grande + conectores chicos, alineado a la
   izquierda, con la palabra suave en **cursiva manuscrita** y un **garabato blanco** encima.
5. En **marca/aluminio**: **type-on** letra por letra; en el **cierre**, armar el bloque **línea por línea**.
6. El "color" lo aporta el **metraje** (temperatura de luz), no el texto.
