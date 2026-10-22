# MENTRA — MÉTRICAS Y ADS VALIDADOS

> **Por qué existe.** Instrucción permanente de Gonza (2026-08-01):
> *"Todos los ads que te voy pasando así, de validados: andá identificando los guiones, los
> patrones de por qué carajo son ganadores, y tratá de iterarlos, replicarlos, así cada vez salen
> más fácil, como agua."*
>
> Acá vive el **tablero de benchmarks** y la **ficha de cada ad validado con su patrón**. Toda
> renovación arranca **iterando lo que está acá**, no de cero. Cada auditoría nueva agrega filas.

---

## 1. BENCHMARKS (los números contra los que se mide)

| Métrica | Umbral | Fuente |
|---|---|---|
| **Porcentaje de retención** | **≥ 20 %** para "aceptable / muy bueno" | Gonza, 2026-08-01 |
| Tasa de captura inicial | 36-66 % es el rango real medido. **Sola no dice nada** — lo que se mira es la **captura calificada** (§1.bis) | medido 2026-08-01, releído 2026-08-13 |
| ROAS | **> 1,4 no alcanza.** Los ganadores están en **4,0-4,6** | medido 2026-08-01 |
| CPA | los ganadores: **$9,77 – $11,45** | medido 2026-08-01 |
| Tiempo promedio de reproducción | 0:08-0:16 sobre piezas de 0:40-1:07 | medido 2026-08-01 |

### Las tres lecturas que cambian cómo se trabaja
1. **Captura y retención no correlacionan.** ⚠ **La conclusión de 2026-08-01 era _«el hook ya está
   resuelto; el cuerpo no»_ y quedó CORREGIDA el 2026-08-13:** que el de 66 % de captura retuviera
   7,48 % no prueba que el hook esté resuelto — prueba que **capturó al que no era**. El hook no es
   una compuerta que deja pasar más o menos gente: es el **selector** que decide *quiénes* llegan
   al cuerpo, así que el cuerpo siempre se mide **dentro** de la población que el hook eligió. Su
   trabajo es capturar **y descartar**. Ver §1.bis.
2. **Retención tampoco garantiza ROAS.** 15,32 % de retención con ROAS 1,4; 10,76 % con ROAS 4,61.
   La retención se optimiza **junto con** el ángulo y el CTA, no sola.
3. **El dinamismo es variable de CONVERSIÓN, no sólo de retención.** El ginkgo de R29 tenía 42 %
   de captura y 15,33 % de retención — y perdió plata. *"El ad viene muy bien, no tiene picos."*

---

## 1.bis · LAS DOS SEÑALES (2026-08-13) — qué se mira para iterar

Sale de averiguar **cómo Meta define el público de un video**: no lo recibe configurado, lo deduce
del creativo y de la respuesta temprana (memoria `meta-el-creativo-es-el-targeting`). La consigna
es **entender las señales que SÍ funcionan y armar las renovaciones a partir de ellas, sin fatigar
a Meta** — y para eso hacen falta dos señales con relojes distintos, no una.

### Loop RÁPIDO — CAPTURA CALIFICADA (dirección, todos los días)
**`reproducciones al 25 % ÷ reproducciones de 3 s`.** El denominador es la captura; el numerador,
«llegó al cuerpo». Existe por anuncio, todos los días, sin volumen mínimo. **Sirve para saber para
dónde ir**: qué familia de hook, qué ángulo y qué formato retienen al que sí puede comprar.

⚠ **Arruga a corregir:** el 25 % es **un segundo distinto en cada pieza** (9,3 s en una de 0:37;
16,3 s en una de 1:05). Con tandas de 0:40 a 1:05 eso no es ruido: es un sesgo sistemático contra
las piezas largas, y como el largo lo hereda el winner calcado, **el error entra correlacionado
con el formato** — justo la variable que se quiere medir. Se arregla normalizando a un segundo
fijo (8 s), y para eso hay que archivar la curva.

### Loop LENTO — COMPRAS ÷ CAPTURA (decidir qué se escala)
Baja frecuencia, tarda, casi nunca junta volumen en una pieza sola. **No es para descubrir, es
para diferenciar:** cuál de las variantes del ganador —y de su formato y su ángulo— se maximiza.

### Las DOS FATIGAS, y la que no se ve
- **Post-impresión** (la conocida): ya lo vieron, sube la frecuencia, cae el CTR. Se ve venir.
- **Pre-impresión** (Andromeda): si las variantes del ganador se parecen en lo que el modelo
  **lee** —escenario, paleta, base, ritmo de corte, voz, formato—, entran al retrieval **como una
  sola** y compiten entre ellas *antes de que nadie las vea*. En el reporte no figura como fatiga:
  figura como una pieza que no entregó, **indistinguible de una pieza mala**. Cuanto mejor se
  explota un ganador, más se parecen las variantes y más temprano colapsan.
  → De ahí la partición del calco: **se calca el eje de CONVERSIÓN, se varía el eje de FEATURES**
  (`CLAUDE.md` §Reglas duras, memoria `calco-eje-conversion-no-features`).

### Lo que hay que EMPEZAR a guardar (hoy no se guarda)
1. **La familia de hook, en la fila del tablero.** Las familias ya están etiquetadas
   (`banco-hooks-validados.md` §A y §B) y la matriz del día las declara, pero el tablero mide por
   anuncio y nunca las cruza. **Diez piezas diarias contra un mismo público ya son un diseño
   experimental**: sin esa columna, el experimento se corre todos los días y no se lee nunca.
2. **La curva de retención por segundo.** Vive en Ads Manager y se pierde cuando pasa la tanda;
   lo que queda archivado son dos escalares. Es la evidencia que hace barato arreglar el cuerpo
   —**el cuerpo falla con derivada** (te da un segundo dónde apuntar), **el hook falla sin
   derivada** (te da un número y nada más)— y es la que permite normalizar el loop rápido.

---

## 2. TABLERO — auditoría 2026-08-01 (Loom de Gonza)

| Anuncio | Dur | Repros | T.prom | Captura | Retención | Compras | CPA | ROAS | Veredicto |
|---|---|---|---|---|---|---|---|---|---|
| `timeline_r19d8_enfermera404` | 0:53 | 45.733 | 0:09 | 46 % | 10,96 % | — | — | — | **COVID validado** |
| `mentra_pizarron_r27-c5_replica-ref` | ~0:52 | 12.740 | 0:08 | 39 % | 11,73 % | **14** | **$11,45** | **4,01** | **GANADOR** |
| `mentra_pizarra_r26-c10_enfermera49` | 0:51 | 27.233 | 0:08 | 36 % | 12,14 % | — | — | — | rentable |
| `mentra_pizarron_r27-c4_tinnitus` | 0:46 | 9.913 | 0:08 | 39 % | 10,76 % | **9** | **$9,77** | **4,61** | **GANADOR** |
| `mentra_listicle5_r26m-c4_tele50` | 1:07 | 12.794 | 0:11 | 42 % | **14,74 %** | — | — | — | **GANADOR** |
| `mentra_5cosas_r26-c6_nutricionista45` | ~1:00 | 14.287 | 0:16 | 46 % | **15,32 %** | 6 | $29,92 | 1,4 | no rentable |
| `mentra_pizarra_r26m-c9_seguridad52` | 0:40 | 12.129 | 0:09 | **66 %** | **7,48 %** | — | — | — | no rentable |
| `mentra_pizarron_r29-c5_ginkgo` | 0:42 | 9.225 | 0:08 | 42 % | 15,33 % | — | — | — | perdió plata |

Detalle anotado: `feedback/2026-08-01-auditoria-semanal-gonza.md` · PDF
`Downloads/AUDITORIA-MENTRA-2026-08-01.pdf` · capturas en `feedback/_img-2026-08-01/`.

---

## 3. ADS VALIDADOS — patrón a iterar

### V1 · `mentra_pizarron_r27-c4_tinnitus` — **ROAS 4,61 · el mejor**
- **Base × dinámica × ángulo:** FACELESS × DEMOSTRATIVA (pizarrón) × *el pitido tiene una razón concreta*.
- **Qué lo hace ganar:** una **razón concreta** para el pitido de la noche, dibujada mientras se
  explica. El Ginkgo "va derecho al oído". Hook bueno.
- **Qué iterar:** el dispositivo de tachar promesas falsas en la pizarra; la línea-ancla
  *"ese pitido tiene una razón concreta"*.
- **Qué corregir al replicarlo:** la fila decía *"dormir de un tirón"* → va **"dormir enseguida"**.
  Y le faltan **picos** (10,76 % de retención): más clips de pizarra, más cortos.

### V2 · `mentra_pizarron_r27-c5_replica-ref` — **ROAS 4,01**
- **Base × dinámica × ángulo:** FACELESS × DEMOSTRATIVA × *superlativo de categoría del ingrediente*.
- **Qué lo hace ganar:** abrir con **"el más comprado y el más estudiado del mundo"** aplicado al
  **Ginkgo**, y rematar con **"está todo junto en un solo gotero"** (eso es lo que la gente compró).
  El **CTA del link** — *"me encantó"*.
- **Qué corregir al replicarlo:** **NO seguir con los otros ingredientes.** Si abre con Ginkgo,
  es Ginkgo hasta el final → formato **MONO-ACTIVO** (`/estructura-guion-lalanne` §4).

### V3 · `mentra_listicle5_r26m-c4_tele50` — **la mejor retención relativa (14,74 %)**
- **Base × dinámica × ángulo:** TALKING-HEAD × ENUMERATIVA × *5 señales*.
- **Qué lo hace ganar:** la lista. *"Es terrible cómo sirven las cinco señales."* Retiene con 1:07
  de duración — **el largo no es el problema**.
- **Qué iterar — la fábrica más barata que tenemos:** **DESPIECE**. Cada una de las 5 señales es
  un creativo propio con su hook y su público. *"Analizá bien estas 5 razones y le tirás por
  separado a cada una."* Señales confirmadas: perder el hilo de las conversaciones · el sueño ·
  estar con gente · **subir el volumen de la tele**.

### V4 · `timeline_r19d8_enfermera404` — **ángulo COVID validado**
- **Base × dinámica × ángulo:** TALKING-HEAD × CRONOLÓGICA × *quedé con el pitido después del COVID*.
- **Qué iterar:** la cronología, pero **del problema, no del producto**: qué le pasa **semana a
  semana** al que quedó con pitido post-COVID (4 semanas).
- **Qué corregir:** el hook tiene que decir **causa + síntoma**: *"Me agarró COVID y me quedó el pitido."*

### V5 · `mentra_pizarra_r26m-c9_seguridad52` — **el avatar, no el ad**
- **66 % de captura inicial: la más alta medida.** El ad no fue rentable, **el avatar sí sirve**.
- **Qué iterar:** la familia **turno noche** (seguridad · patovica · estacionamiento 24 h ·
  gastronomía nocturna · guardia), siempre **+45** (mínimo +30), con **otro ángulo**.
- El hook **"¿vos sabías que…?"** se re-repite con cualquier ángulo.

---

## 3.bis CORPUS WINNERS DEL DRIVE (2026-08-01) — dispositivos validados

Análisis completo: `analisis/WINNERS-DRIVE-2026-08-01.md` (+ un `INFORME.md` por pieza en
`Downloads/WINNERS DRIVE/analisis/`). 6 videos + 1 estático.

| Pieza | BASE × DINÁMICA | c/min | % b-roll | Dispositivo a robar |
|---|---|---|---|---|
| **NUEVO** | FACELESS × **CRONOLÓGICA** | 12,3 | 100 % | **hook de número seco** ("14 días.") + **3 descartes con cartel** en 6 s |
| **AQM8** | TALKING-HEAD × **ENUMERATIVA** | 19,0 | ≈35 % | **listicle invertido** ("5 efectos secundarios") + **CTA al revés** |
| **AQOB** | TALKING-HEAD × CONFESIONAL | 29,4 | ≈45 % | **el tercero que no vende** (un cardiólogo) + ping-pong 1:1 anclado al sustantivo |
| **R3-C1** | TALKING-HEAD × DEMOSTRATIVA | 9,7 | ≈35 % | **traición al gremio** + **música rápida sobre montaje lento** |
| **P8** | TALKING-HEAD × CONFESIONAL | 11,0 | ≈20 % | **bloque de logística** (seguimiento, 5 días, "sin drama") |
| **AQP5** | TALKING-HEAD × CONFESIONAL | 6,9 | 0 % | **la etiqueta como documento** + loop de continuidad |
| *(estático 1:1)* | — | — | — | **el CICLO de 4 estaciones** que Mentra corta |

**El ADN común de los 6:** un solo villano (microcirculación) y un solo héroe (Ginkgo) · los otros activos
**solo en la ficha final**, nunca explicados en el cuerpo · el síntoma nombrado **llano** ("el pitido") ·
la competencia muerta **por nombre y en imagen** · el producto en cuadro temprano pero sin "presentarse" ·
CTA de una frase · cierre por identidad · **LUFS −17,1 a −17,4 en las seis** (estándar de la cuenta).

**Dos sistemas de subtítulo, y no es gusto:** amarillo+blanco = piezas de **venta** (AQP5, AQM8, NUEVO, P8) ·
blanco puro con sombra = piezas de **autoridad/testimonio** (AQOB, R3-C1).

### ⚠️ Lo que estos winners tienen MAL (ganan a pesar de esto)
"2 o 3 gotas una vez al día" (4 de 6) → **«30 gotas, 15 a la mañana y 15 a la noche»** ·
la toma del gotero con lengua afuera (P8, 37,4 s) · **activos inventados** en NUEVO (alfa GPC, Bacopa,
"ocho activos más" cuando son 7) · **promesa de cura** en NUEVO ("dejan de escuchar el pitido por completo").

### B-roll que usan y el banco NO tiene (8 clips, baratos y de alto retorno)
lámina anatómica rotulada · audífono desintegrándose · los 3 descartes con cartel (audífonos / parlante de
terapia / blísteres) · personaje-frasco animado · packshot con sellos · bodegón de 3 frascos.

---

## 4. LO QUE FALLA — patrones a NO repetir

| Patrón | Evidencia | Antídoto |
|---|---|---|
| **Cara hablando de corrido** | `5cosas_r26-c6`: ROAS 1,4 · *"muestra mucho a la chica"* | 1 pico por ítem (norma de picos, `/edicion-aroll`) |
| **Pizarrón sin cortes internos** | `r29-c5_ginkgo`: buenas métricas, perdió plata · *"no tiene picos"* | 1 pico cada 5 s dentro de la pizarra |
| **Arrancar con un activo y seguir con todos** | `r27-c5` | regla MONO-ACTIVO |
| **Hook sin contexto** | `r19d8`: 46 % de captura y *"no sabe con qué"* | causa + síntoma dichos |
| **Decir "tinnitus" en el hook** | *"la gente no entiende nada"* | "el pitido" / "el zumbido en el oído" |
| **Corte con salto de voz** | `r29-c5`: *"corte re abrupto… cambió mucho la voz"* | QA de continuidad (`/edicion-aroll` paso 1.5) |
| **Toma del gotero con lengua afuera** | *"que no parezca porno… nunca más"* | molde en `/prompteo` |
| **Ángulo estrógeno** | *"no le interesó a la gente"* | muerto |
| **Clip en español neutro** | *"no respeta el acento"* | descartar y regenerar |

---

## 5. HISTORIAL DE AUDITORÍAS

| Fecha | Fuente | Doc |
|---|---|---|
| 2026-07-22 | Loom "Resumen semanal de creativos y mejoras" | `feedback/2026-07-22-resumen-semanal-gonza.md` |
| 2026-07-23 | Auditoría interna de fricciones R26 | `feedback/2026-07-23-auditoria-fricciones-R26.md` |
| **2026-08-01** | **Loom de auditoría, 8 ads con métricas** | `feedback/2026-08-01-auditoria-semanal-gonza.md` + PDF |
