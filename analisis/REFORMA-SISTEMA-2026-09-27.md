# REFORMA DEL SISTEMA — diagnóstico de TODAS las correcciones y propuesta (2026-09-27)

> Pedido de Leandro (27-09): *«estos errores que estamos viendo y te estoy corrigiendo, ¿a qué se deben?
> estaría bueno fixear los sistemas/gates, no parche, sino reforma apropiada y estructurada»* ·
> *«TODOS los errores/correcciones, no sólo los de ahora»*. Este doc es el DIAGNÓSTICO y la PROPUESTA;
> todavía no se implementó nada.

## RESUMEN EJECUTIVO (15 líneas)

1. Base contada: las **176 filas de `IMPREVISTOS.md`**, **303 memorias feedback**, 81 reglas duras de `CLAUDE.md`, 4 `_HISTORIAL.md` (R64-R66, FOUNDER) y los 9 casos de hoy.
2. **El 28 % de los imprevistos (49/176) es un INSTRUMENTO que mintió**: midió un proxy (Whisper, un promedio, un umbral fijo, audio con música, `av_nosubs`) y dio verde o un rojo falso. Es la causa n.º 1 y la de hoy (`aire_bloques`).
3. **El 25 % (44/176) son parámetros o estado que no se propagan**: un default viejo que sigue en una herramienta (23) o capas/config que un paso no ve o pisa (21). Ejemplo: el piso de fonemas cambió 3 veces en 40 días y el valor viejo (105-112) sigue vivo en 2 reglas, 7 archivos de skills y 17 memorias.
4. **El 31 % de los imprevistos (54/176) se «arregló» con una instrucción manual** («mirar», «a mano», «antes de…») y sólo el 23 % (40) con código o default. De las 81 reglas duras, ~28 tienen un gate o un script que las emite (35 %). En b-roll hay 2 de 12. De las memorias de b-roll, 7 de 30 mencionan un gate; de las de subs/carteles, 8 de 27.
5. **No existe un modelo de capas.** 15 de 15 scripts de `scripts/componer/` están fuera de `editar.py`. Hay 7 detectores de cabeza/cara independientes y ningún gate mira la relación entre dos capas. Por eso hoy el cartel tapaba al médico del insert y el cartel de 2 ventanas se pierde al reconstruir.
6. **La cadena Leandro → coordinador → brief → agente deforma**: 8 filas y 3 casos de hoy («no tapar» se leyó «ni el cuerpo», «sobra silencio» salió al revés, el cartel en 2 posiciones contra «UNA sola posición»).
7. Las reglas de proceso (no editar desde el shell, tope de 2 vueltas) son prosa sin enforcement: el `.claude/settings.json` no tiene ningún hook `PreToolUse`.
8. Costo medido: una vuelta ≈ 7,8 M eq. R64-c1 se construyó **32 veces**. La saga del freeze fueron 4 vueltas, **19 % de una sesión**, y 3 de esas 4 vueltas terminaron en verde falso.
9. **REFORMA en 5 fases**, ordenadas por impacto sobre costo:
   - **F1** `casa.py`, un solo archivo de parámetros, más un lint de valores derogados.
   - Un hook `PreToolUse` y el brief verbatim.
   - **F2** `edit/capas.json` + `qa_capas.py` + un paso `capas` en `editar.py`, que re-aplica las capas en cada build.
   - **F3** Un contrato para cada gate: denominador, auto-validación contra el entregable y fixture malo/bueno. Además, `entregar` sin saltos.
   - **F4** `qa_visual.py`: 1 llamada a Gemini por pieza, con hoja numerada.
   - **F5** Un catálogo regla→gate con la cobertura en `salud_sistema`.
10. **No se toca:** `editar.py` como ruta única, `test_cortes` (es el modelo de lo que falta), `fonemas.ESTANDAR` (es el modelo de F1), las declaraciones `EXCEPCIÓN/YA GENERADO`, `qa_reno`, las capas re-renderizables, el agente Sonnet `editor` y los frames al final.

---

## 1 · INVENTARIO CONTABLE — por CAUSA RAÍZ

### 1.a Cómo se contó
- **`IMPREVISTOS.md`**: se extrajeron las 176 filas (§1-§11) y se asignó **una causa raíz por fila**: la que, si no hubiera existido, evitaba el defecto. La asignación fila por fila está en el Anexo A.
- **Memorias feedback**: 303 archivos con `type: feedback`. Se clasificaron por área (nombre) y se contó cuáles mencionan un gate o un `qa_*.py`.
- **Historiales**: R64 (45 k), R65 (100 k), R66 (82 k) y FOUNDER (58 k) se leyeron por rechazos, re-entregas y parches perdidos.
- **Casos de hoy (27-09)**: los 9 del pedido.

### 1.b La tabla — causas raíz × cuántas veces × dónde se «arregló»

| # | Causa raíz | Filas IMPREV. | Casos de hoy | Ejemplos con fecha | Dónde se «arregló» |
|---|---|---|---|---|---|
| **C1** | **El instrumento mide un PROXY, no la propiedad sobre el entregable** (Whisper, promedio, umbral fijo, capa intermedia, audio con música, gate ciego o falso rojo) | **49** (28 %) | 3, 4 | #1 Whisper completa la sílaba mordida (R64-c6, 24-09) · #4 freeze medido sobre `av_nosubs` · #21 `aire_bloques` −35 dBFS fijo + promedio: «cabezas justas 86 %», reales 130-175 ms (R66, 27-09) · #72 `fonemas()` borraba dígitos: medía 113, eran 139, 4 gates verdes (R66-c1, 26-09) · #164 `qa_prompts_imagen` ciego a prompts sin `no text.` (27-09) · memoria `gates-ciegos…`: «0 de 0 prompts incumplen» (R34, 04-08) | 21 filas con código («ya arreglado»), el resto con «medir sobre X / mirar el frame» en prosa. Además 5 memorias meta (`medir-mal…`, `gate-que-no-converge`, `el-verificador-antes…`, `gates-ciegos…`, `gate-que-no-ve…`) que dicen lo mismo con 5 fechas distintas (04-08 → 27-09). |
| **C2** | **Default o parámetro que codifica una decisión VIEJA**, o varias fuentes de verdad del mismo valor | **23** (13 %) | 2 | #48 música en −45 por una tabla vieja · #20 fade de 140 ms escrito para otro corte · #12/#13/#64 la generación «silencio» (23-09) rompió el parser, los rangos y `listar` · #175 `insert_pantalla_completa` sólo tenía CONTAIN+placa (R66-c6, 27-09) · #125 el divisor cortaba en coma · #34 `mv` global en el hook PIP · #163 guarda de pizarra aplicada a un talking-head | Parche en la herramienta de turno + una línea «⛔ desde DD-MM» en `CLAUDE.md`. El valor viejo **queda vivo** en otros lugares (ver C6). |
| **C3** | **Capas y estado entre pasos sin modelo**: un paso no sabe lo que hizo otro, una capa hecha a mano se pierde en el rebuild, nadie chequea la relación entre capas, `_edicion.json` ≠ `job.json` | **21** (12 %) | 1, 9 | #40 el rebuild borra el pitido del hook (R64-c1) · #22 insert con `av_nosubs_preinsert` viejo (R66-c5, 27-09) · #33/#80/#155 el `_edicion.json` no llega al job (3 veces con 3 claves: `mv`, `estilo`, `estilo`) · #67 dos carteles uno encima del otro (R64-c7) · #110 PIP full con caras de fondo · FOUNDER: «se perdió el parche» al regenerar `pip/job.json` · R65-c1: recuadros mal colocados 2 entregas seguidas (tapaban subs / quedaban bajo los subs) | Instrucciones «antes de un build, buscar capas en `<edit>/`…» (#40) y «borrar X antes de re-aplicar» (#22). Ningún gate de relaciones. |
| **C4** | **Pérdida de fidelidad en la cadena** (Leandro/cliente → coordinador → brief → agente → resumen) | **8** (5 %) | 5, 6 | #69 el cartel ≤5 palabras pisó el texto del cliente (R65, 26-09) · #74 la cola decía «lleva cartel» y `_edicion.json` no · #90/#172 «mira a cámara» leído como «habla» (R67-c1) · R65-c2 roles del dualcast al revés (24-09) · memoria `relajar-una-regla…`: se revirtieron 10 hooks por UNA causa, había tres (R42, 13-08) · R66-c1: la propuesta de cartel en DOS posiciones contra «en UNA sola posición» (27-09) | Filas en IMPREVISTOS + memoria. **Nada estructural**: el brief sigue siendo prosa libre del coordinador. |
| **C5** | **Bug de implementación o material no modelado**, sin batería de regresión (ffmpeg/PTS, Windows, Veo, Whisper, Gemini) | **33** (19 %) | 7 | #24 Veo cambia de toma antes del «Corte» (R64-c5) · #39 concat con distinto fps estira el freeze · #77/#78 PTS de imagen con `-loop 1` (R66, 27-09) · #79 asterisco a la vista (`strip('*')`, 27-09) · #46 carpeta tmp compartida · #15 opencv sin haar | Código. **Sólo los cortes tienen regresión** (`test_cortes.py`); el resto se arregla una vez y no queda un caso de prueba. |
| **C6** | **Reglas que se contradicen o se pisan** (vigencia, «desde», valores que cambian) | **4** directas + ver 1.c | — | #127/#128/#130 8 s ↔ 10 s ↔ 8 s (23-09 → 26-09) · #146 los gates suponen que el texto es nuestro (texto del cliente) | `EXCEPCIÓN DECLARADA`, `TEXTO DEL CLIENTE:` y líneas «antes X». `_CAMBIOS-2026-09-25` encontró **4 contradicciones** al partir `CLAUDE.md`. |
| **C0** | **Regla que vive sólo como prosa**, sin gate ni enforcement (medible y no medida) | **7** | 7, 8 | #36 Whisper quemado en el sub: nadie compara `g` contra el timeline (FOUNDER, 25-09) · #49/#75 la música se repite entre piezas (R66-c4) · #71 b-roll de autoridad con el género equivocado (R65-c3) · #133 un bloque junta dos escenarios · #153 edición de `.md` con `-replace` · hoy: heredoc desde el shell + tope de 2 vueltas pasado | Prosa: regla en `reglas/`, línea en el agente `editor.md` («No editás archivos desde el shell») y una memoria. `.claude/settings.json` **no tiene `PreToolUse`**. |
| **C7** | **Defecto semántico o visual** que ninguna medición ve (sólo el ojo) | **1** + ~10 memorias | 2 | #95 `no text.` le borra la etiqueta al frasco (27-09) · memorias `gotero-toma-correcta` («la corrección más fuerte de toda la auditoría», Gonza 01-08) · `qa-parece-real…` (Gonza 03-08) · `broll-que-no-comunica` · `prohibido-escenas-de-noche` · hoy: placa gris + borde = parece freeze | Revisión a ojo al final (hoja de contacto) + reglas de prompt. `leer_frames.py` existe (validado el 24-09) y **no está en ninguna ruta**. |
| **C8** | Criterio nuevo legítimo, límite físico o guía de uso (**no es falla del sistema**) | **17** (10 %) | — | #17 banda fija imposible en un diario multi-día · #108 el banco no tiene 3D de oído · #124 partir el guión del cliente | Correcto que sea prosa. |
| **C9** | Ergonomía del tooling (flags, nombres, rutas, costos) | **13** (7 %) | — | #58 `--solo c1` · #94 `--clip8` pegado cae callado a modo 10 s · #62 `"pieza"` es sólo el sufijo | Mensajes y docstrings. |
| | **TOTAL** | **176** | 9 | | **Código/default: 40 (23 %) · instrucción manual: 54 (31 %)** · el resto, informativo |

**Lectura:** C1 + C2 + C3 + C0 = **100 de 176 (57 %)**, más 7 de los 9 casos de hoy. Son todas causas **del sistema**, no del material ni del criterio. C5 (19 %) es la única que el código ya viene curando bien, porque cada bug se arregla donde vive. Aun así, le falta la regresión que sí tienen los cortes.

### 1.c Parámetros que cambiaron y dónde quedó el valor viejo (evidencia de C2 + C6)

| Parámetro | Historia | Fuente de verdad hoy | Dónde sigue el valor VIEJO (medido 27-09) |
|---|---|---|---|
| Fonemas del cuerpo | 105-112 (17-08) → piso 109 → **112-119** (27-09, el mismo día) | `fonemas.ESTANDAR = (112, 119)` ✅ | `reglas/SISTEMA-Y-PROTOCOLO.md` l.20 y l.141 (sin marcar como viejo) · `~/.claude/skills/prompteo/SKILL.md` (10 menciones: «Ajustá cada bloque a 105-112») · `renovacion/SKILL.md` l.148/155 · `croma-pip`, `estructura-guion-lalanne`, 2 references de prompteo, `mentra-doc-de-produccion` · **17 memorias** · `MEMORY.md` («relleno hasta ~110 en todo bloque <105») · docstring de `rellenos.py` («109 = ≈8,2 s», «Meta ~110 (105-114)») · `qa_tanda.py` l.800/961 · `CLAUDE.md` «≤115 fonemas por bloque» contra el piso 112 |
| Largo de clip | 8 s → 10 s «silencio» (23-09) → **8 s** (26-09) | spec `clip_s` | `qa_tanda` sigue diciendo «el clip da 10 s» en piezas de 8 s (#171) |
| Relleno | «relleno en TODO bloque corto» → «silencio SIN relleno» (23-09) → relleno sólo hasta el mínimo (26-09) | `rellenos.py` | `CLAUDE.md` EDICIÓN: «Con RELLENO en el audioline (**hoy en suspenso**), `normalizar_ancla` paso FIJO», que contradice lo vigente |
| Hueco entre clips | 100-180 ms (11-09) → SEGUIDO 80 / APARTE 185 ms (27-09) | `aire_bloques.py` + `build.py::tipo_costura` (**reimplementada en los dos, a propósito**) | memoria `hueco-entre-bloques…` (~150-175) |
| Marca de agua | no → sí (23-26/09) → **no** (27-09) | prosa | — |
| Posición del cartel | cuerpo 66 centrado (→30-08) → arriba de la cabeza al 80 % → «arranca en 0 s, UNA posición, no tapa nada» (27-09) | `texto_pantalla.py` (una ventana) | `editar.py` sólo acepta `--desde/--hasta` en `cartel_opts`; el insert necesitó 2 llamadas a mano |
| Luz rápida | 1,8× → 2,4× (03-09) | `fx_pass` | se corrigió en `reglas/` recién el 25-09 (22 días) |
| Umbral de voz | −35 dBFS «de la casa» | ninguna | literal en `qa_cortes.py`, `test_cortes.py` y `aire_bloques` (hasta hoy); el tono de sala de Veo (−34…−45) cae adentro |
| Safe zone | y 230-1460, x≤980, margen 35 | prosa | `1460` literal en `texto_pantalla.py`, `insert_recuadro.py`, `hook_pip_founder.py` |
| Detección de cabeza/cara | — | ninguna | **7 implementaciones** con haar/landmarks: `texto_pantalla`, `qa_caption_face`, `insert_recuadro`, `rotulo_dia`, `pegar_comentario`, `escala_pass`, `combo` |

---

## 2 · CAUSAS RAÍZ SISTÉMICAS (6)

Se verificaron las 7 candidatas del pedido contra los datos. Cinco se confirman y dos se fusionan: «defaults viejos» y «reglas que se pisan» son la misma raíz vista desde el código y desde el doc. Se agrega una que no estaba en la lista: **los gates no tienen contrato**.

### R-A · Los gates no tienen CONTRATO: miden un proxy, no declaran su denominador y no se prueban contra un caso malo conocido — confirmada (C1: 49 filas + hoy 3 y 4)
- **Evidencia:** `aire_bloques` pasó de «86 % justas» a 130-175 ms reales (hoy). La primera medida de los huecos de la referencia se tomó sobre el final CON música y dio el triple. `qa_prompts_imagen` leía 12 de 29 prompts (R34) y hoy volvió a quedar ciego con los prompts sin `no text.` (#164). El `fonemas()` con dígitos (#72) dejó el audio cortado con 4 gates en verde. En la saga del freeze, 3 de 4 vueltas cerraron en verde porque se medía `av_nosubs`. `qa_contraste_render` no convergía (29-08).
- **Por qué los parches no curaron:** cada arreglo corrigió EL instrumento (21 filas «ya arreglado»), pero la lección quedó como memoria: `medir-mal…` (30-08), `el-verificador-antes…` (23-09), `gates-ciegos…` (04-08), `gate-que-no-ve…` (21-08). Ninguna regla obliga a que un gate nuevo pruebe que ve el caso malo. `test_cortes.py` es la **única** batería de regresión, y justamente los cortes son la zona que más se estabilizó.
- **Costo:** la unidad es la vuelta (≈7,8 M eq). Freeze: 4 vueltas, 352 requests, ~31 M eq, 19 % de la sesión. Medir mal (30-08): 10 min de 30. Hoy la costura necesitó reescribir el instrumento antes de poder arreglar nada.

### R-B · No hay una fuente única de parámetros ni un registro de lo derogado: cada regla nueva es un parche en N lugares — confirmada (C2 23 + C6 4 + tabla 1.c)
- **Evidencia:** la tabla 1.c. `fonemas.ESTANDAR` es la **única** constante de la casa centralizada: la importan 20 scripts, y aun así el valor viejo sobrevive en 30+ archivos de texto, porque skills y memorias no importan Python. `partir_10s.py` l.44: *«antes `LO == 105`: al mover el piso (27-09) se apagaba callado»*. El mismo bug apareció en un segundo lugar el mismo día.
- **Por qué los parches no curaron:** el protocolo de incorporación («gate → default → IMPREVISTOS → runbook → CLAUDE.md → memoria») **agrega** una fila y nunca **retira** la vieja. Nadie busca las copias del valor anterior. `_CAMBIOS-2026-09-25` encontró 4 contradicciones sólo porque alguien partió el archivo a mano.
- **Costo:** un modelo que carga `/prompteo` escribe bloques de 105-112 y `armar_bloques` los rechaza: una vuelta por tanda. Otro caso es el de hoy: `insert_pantalla_completa` aplicó por default la placa que Leandro rechazó («pésimo»), y costó 3 pasadas del insert de c1.

### R-C · No existe un modelo de CAPAS: cada elemento se verifica solo, nadie verifica las relaciones y lo hecho a mano no sobrevive al rebuild — confirmada (C3 21 + hoy 1 y 9)
- **Evidencia:** 15 de 15 scripts de `scripts/componer/` (insert, recuadro, rótulo, PIP, cards, zonas, SFX) están fuera de `editar.py`. `editar.py` conoce `subs`, `cartel` (una sola ventana) y `fx`. `qa_caption_face` mira **subtítulo contra cara** y nada más. Leandro hoy: *«entre elementos de edición (carteles, inserts) no se deben tapar entre sí»*. Eso son 6 tipos de capa (cartel, insert, subtítulo, card, rótulo, PIP), o sea 15 pares posibles, y hoy se mide **1**. El #83 lo confiesa: `banda_cabeza()` «mide sobre el video con la placa: ve la foto, no al avatar». El #40 pide a quien reconstruye que busque a mano 4 tipos de archivo de capa.
- **Por qué los parches no curaron:** cada capa nueva trajo su propio script con su propia detección de cabeza (7 implementaciones) y su propio `mv`/`y`. La regla de captions «por tramo» (25-09) se arregló en `hook_pip_founder.py` y en `subs_zona.py` **por separado** (#34, #35).
- **Costo:** R65-c1: 2 entregas con los recuadros mal. R66-c1: cartel sobre el médico, y después una propuesta de 2 posiciones que vuelve a violar la regla. R64-c1: el pitido del hook se perdió en un rebuild. FOUNDER: un parche perdido.

### R-D · La cadena Leandro → coordinador → brief → agente → resumen es de PARAFRASEO, sin cita ni vuelta — confirmada (C4 8 + hoy 5, 6 y el cartel de 2 posiciones)
- **Evidencia:**
  - «no debe tapar» se leyó como «ni el cuerpo», y eso bloqueó a un agente.
  - Después llegó «el otoscopio no importa».
  - «Sobra un silencio en c2» se informó cuando faltaba una pausa.
  - El brief de c1 pedía «una posición por tramo» cuando la cita era «siempre en el mismo lugar».
  - R65-c2: los roles del dualcast quedaron al revés.
  - R42: se revirtió un hook con una decisión documentada 300 líneas más abajo.
  - #74: la decisión estaba en la cola y no en `_edicion.json`, así que `editar.py` siguió «sin cartel».
- **Por qué los parches no curaron:** la regla «Editar = SIEMPRE con agentes» (26-09) **agregó un salto** a la cadena sin darle forma al brief. El agente `editor.md` dice «si aparece una decisión de criterio, pará y reportala», pero no tiene de dónde leer la cita original. El resumen hacia Leandro sale de un reporte en prosa, no de números.
- **Costo:** cada inversión es una vuelta completa **de Leandro**, lo más caro: la detecta él mirando.

### R-E · Las reglas de proceso no tienen enforcement, sólo prosa — confirmada (C0 7 + hoy 7 y 8)
- **Evidencia:** 54 de 176 acciones de IMPREVISTOS son «mirar / a mano / antes de…». De las 81 reglas duras de `CLAUDE.md`, ~28 tienen un gate o un script que las emite:

  | Tipo de regla | Con gate o script |
  |---|---|
  | Copy | 10 de 30 |
  | Prompts | 5 de 17 |
  | B-roll | 2 de 12 |
  | Edición | 11 de 22 |

  «No editar desde el shell» está en `editor.md`, en una memoria y en IMPREVISTOS #153, y hoy igual se rompió. El tope de «2 vueltas fallidas ⇒ cambiar el instrumento» no lo cuenta nadie. `editar.py` es «NO CERRADO» por diseño: `--saltear`, `--seguir`, `--solo` y `--sin-test-cortes` permiten entregar sin un gate.
- **Por qué los parches no curaron:** el sistema asume a un lector competente. Leandro fijó el objetivo contrario (26-09): *«que un modelo menos potente sea competente sin percibir lo que uno percibió»*. Cada regla en prosa es una apuesta a que se lea en el momento justo.
- **Costo:** el shell edit de hoy más el tope pasado, y todas las filas C0.

### R-F · La revisión SEMÁNTICA visual existe sólo como ojo al final — confirmada, con peso menor en filas y mayor en daño (C7)
- **Evidencia:** el insert en placa gris con borde que «parece freeze» pasó todos los gates. La toma del gotero fue «la corrección más fuerte» de una auditoría. `no text.` borraba la etiqueta. «B-roll que no comunica». `leer_frames.py` está validado (24-09: noche, texto quemado, boca, género, punto focal) y **no corre en ninguna ruta**.
- **Por qué los parches no curaron:** la regla de costo («los frames se miran UNA vez, al final») es correcta, pero deja fuera los hechos binarios, que una API externa contesta sin tokens de Claude.
- **Costo:** estos defectos los encuentra Leandro, o sea, el peor lugar posible.

**Descartada como causa separada:** «reglas que se contradicen». Es un efecto de R-B: las 4 contradicciones de `_CAMBIOS` y la tabla 1.c son todas valores cambiados sin derogar las copias.

---

## 3 · LA REFORMA — piezas concretas

Principio: **un defecto se cura donde nace**. Eso quiere decir un parámetro en un solo lugar, una capa declarada por quien la dibuja, un gate que prueba que ve el caso malo y una regla que tiene un medidor o un motivo escrito de por qué no lo tiene.

### P1 · `casa.py`, una sola fuente de parámetros, y `_DEROGADOS.tsv` (cura R-B)
- **Se crea `casa.py` en la raíz, sólo constantes con fecha y cita**, siguiendo el modelo de `fonemas.ESTANDAR`, que sigue viviendo en `fonemas.py` y se re-exporta. Constantes:
  - `FONEMAS_CUERPO=(112,119)`, `FONEMAS_HOOK_MIN=44`, `CLIP_S=8`.
  - `HUECO_SEGUIDO_MS=80`, `HUECO_APARTE_MS=185`, `HUECO_TOL_MS=30`, `CABEZA_JUSTA_MS=40`, `AIRE_S=0.12`.
  - `SAFE_Y=(230,1460)`, `SAFE_X_MAX=980`, `MARGEN=35`.
  - `CARTEL_ANCHO=0.80`, `CARTEL_ALTO_MAX=240`, `CARTEL_T=(0,3)`.
  - `LUFS_VOZ=-14`, `LUFS_MUSICA=-32`, `LUZ_MIN_SEP_S=2.0`, `LUZ_X=2.4`, `ACEL_TOPE=1.09`, `PLANO_MAX_S=3.0`.
  - `UMBRAL_VOZ` como **función relativa** (la de `aire_bloques::costura`), nunca un −35 fijo.
- **Se reemplaza:** los literales de la tabla 1.c en `qa_cortes`, `test_cortes`, `texto_pantalla`, `insert_recuadro`, `hook_pip_founder`, `rellenos`, `partir_10s`, `qa_tanda` y `tipo_costura`, que hoy está duplicada en `build.py` y `aire_bloques`. `aire_bloques` puede seguir sin importar el motor, pero ambos importan `casa`.
- **Se crea `reglas/_DEROGADOS.tsv`:** `patrón viejo · reemplazo · fecha · archivos donde se permite (histórico)`. Filas iniciales: `105-112`, `~110`, `<105`, `clip de 10 s`, `−35 dBFS`, `100-180 ms`, `1,8×`, `cuerpo 66`, `placa` como default, `relleno en suspenso`.
- **`salud_sistema.py --parametros`** (el verificador ya existe) sale en ROJO si:
  1. un `.py` del repo tiene un literal de `casa.py` fuera de `casa.py`;
  2. un patrón de `_DEROGADOS.tsv` aparece en `reglas/`, `CLAUDE.md`, `RUNBOOK*`, `~/.claude/skills/**` o `memory/*.md` sin la marca `(antes …)`/`(histórico)`.
- **Encaje:** `editar.py` y `qa_reno.py` llaman `salud_sistema --parametros` al arrancar. Un rojo informa y no frena, porque no es de la pieza.
- **Verificación:** hoy daría rojo en ≥30 archivos (tabla 1.c). La fase termina cuando da 0.

### P2 · `edit/capas.json` + `qa_capas.py` + paso `capas` en `editar.py` (cura R-C; casos de hoy 1 y 9)
- **Se crea el manifiesto por pieza.** Lo **escribe cada script que dibuja**, no una persona. Cada capa es `{id, tipo, t0, t1, caja|caja_por_t, z, script, args, fuente, es_video, protege}`.
  - Tipos: `aroll · broll_full · insert_full · recuadro · pip · subs · cartel · card · rotulo · luz · whip · sfx`.
  - `build.py` escribe a-roll y b-roll (ya tiene los datos en `timeline.json`).
  - `subs.py` escribe una caja por chunk desde el `.ass`.
  - `texto_pantalla.py` escribe la caja del cartel (ya la calcula).
  - `insert_pantalla_completa`, `insert_recuadro`, `marco_pip`, `hook_pip_founder`, `rotulo_dia`, `pegar_comentario` y `sfx_cama` escriben lo suyo.
  - La tabla de capas que hoy se busca a mano (#40: `compose.json`, `pausa_sfx.json`…) pasa a ser esta.
- **Se crea `regiones.py`**, UN detector de regiones protegidas: cara, cabeza+cuello y **persona entera** del contenido de cada capa (a-roll e insert), más la etiqueta del frasco y el dibujo. Usa el `face_landmarker.task` que ya está en `scripts/banco/` más una máscara de persona. Mide sobre el cuadro **de la capa**, no sobre el compuesto: eso resuelve #83 («ve la foto, no al avatar»).
- **Se retiran** las 7 detecciones propias. `texto_pantalla.banda_cabeza` y `qa_caption_face` pasan a llamar a `regiones.py`.
- **Se crea `qa_capas.py`** con una **matriz de quién puede tapar a quién**, en `casa.py`:
  - `cartel × {cara, cabeza, cuello, persona_de_insert, subs, card, rotulo, etiqueta} = 0 px`;
  - `recuadro × {subs, cabeza, cuello} = 0`, siempre arriba de la cabeza y centrado;
  - `subs × {cara, cuello}` = 0 (lo que hoy hace `qa_caption_face`, que queda como caso particular);
  - `card × {cara, subs}` = 0;
  - toda caja de texto dentro de la safe zone.

  Además chequea propiedades de una sola capa: el cartel del hook arranca en `t0=0` y tiene **una sola caja** en todo el hook; `insert_full.modo == cover`; `insert_full.es_video == ref.es_video`, dato que ya produce `inserts_referencia.py` / `tramos_broll.py`.

  Recorre cada par que se solapa en el tiempo, con una muestra cada 0,25 s, e imprime el denominador («0 choques en 38 pares × 212 muestras»).
- **Paso `capas` en `editar.py`**, entre `build` y `subs`: **re-aplica** en orden todo lo declarado en `capas.json` que no sea del motor. Así un rebuild ya no pierde el pitido, el insert ni el cartel doble (#22, #40, FOUNDER, caso 9). `cartel` acepta N ventanas desde `capas.json`, lo que resuelve el caso 9 sin llamadas a mano.
- **Gate `qa_capas`** dentro de `qa_final`, sobre el **entregable**: para las cajas de texto, las confirma por diferencia contra la capa de abajo, como ya hace `qa_caption_face`.
- **Verificación:** fixtures que tienen que dar ROJO:
  1. R66-c1 1ª versión (cartel sobre el médico);
  2. R65-c1 1ª y 2ª entrega (recuadro cruza o queda bajo los subs);
  3. R64 frasco tomado por cabeza (#107);
  4. R66-c1 placa + foto con referencia en video.

  Las versiones corregidas tienen que dar VERDE.

### P3 · Contrato de GATE, fixtures y entrega sin atajos (cura R-A y R-E del lado de las herramientas)
- **Contrato**, en `scripts/verificar/_gate.py`, una clase base mínima. Todo gate:
  1. **imprime el denominador** («n de N»), y un N=0 o menor al esperado es ROJO («ciego»);
  2. **declara sobre qué mide** (`entregable` / `spine` / `capa X`) y, si no es el entregable, **se auto-valida** contra él, como hace hoy `aire_bloques` con la correlación spine↔entregable (sale 2 si no representa lo que suena). Ese patrón se generaliza;
  3. trae **un fixture malo y uno bueno** en `tests/gates/<gate>/` y un `--probar` que confirma rojo en el malo y verde en el bueno;
  4. un gate que **recomienda** un valor se corre dos veces (convergencia, memoria del 29-08).
- **Se extiende `test_cortes.py` a `test_gates.py`**, que corre todos los `--probar`. `editar.py` ya corre `test_cortes` «si cambió el motor»; pasa a correr `test_gates` si cambió **cualquier** `qa_*.py`, `casa.py` o `regiones.py`.
- **Fixtures iniciales**, que salen de las filas C1:
  - `aire_bloques`: R66-c1 viejo, con 240 ms cuando el objetivo era 185.
  - `fonemas`: un bloque con dígitos (#72, #158).
  - `qa_prompts_imagen`: un prompt sin `no text.` (#164) y R34 con encabezado (0 de 0).
  - `qa_caption_face`: el PIP abajo (#9, falso rojo).
  - `qa_contraste_render`: la convergencia.
  - `ver_freeze`: R64-c1.
  - `qa_final`: la sílaba mordida (#1). Whisper no la ve, así que el gate de colas pasa a ser por señal.
  - `texto_pantalla`: una marca `*` pegada a la puntuación (caso 7), con OCR o comparando el texto renderizado contra el declarado.
- **Estampa de frescura:** cada gate escribe `edit/_gates.json` con `{gate, resultado, hash_del_archivo_medido}`. Esto cura `paso-no-verifica-la-fecha-de-su-insumo`.
- **Paso nuevo `entregar`**, el único que copia a `FINAL CLAUDE/`. **No se puede saltear** y exige que todos los gates de la pieza estén en verde **para el hash actual** del entregable, o declarados con `EXCEPCIÓN` (se imprime, como en `qa_reno`). `--saltear`, `--seguir` y `--solo` siguen existiendo para trabajar, no para entregar.
- **Contador de vueltas:** `editar.py` cuenta los builds por pieza y gate en `_logs/`. A la 3.ª corrida con el **mismo gate rojo**, corta con `!! 2 vueltas fallidas: cambiar el INSTRUMENTO, no el fix`, salvo con `--instrumento-validado`, que exige que `test_gates <gate>` pase. Así el tope de 2 vueltas deja de ser memoria.

### P4 · Enforcement de proceso y briefs verbatim (cura R-D y R-E del lado de las personas y los agentes)
- **Hook `PreToolUse` en `.claude/settings.json`**, sobre Bash y PowerShell: bloquea un comando que **escriba** en `*.md|*.py|*.json` del repo o de `Downloads/R*/` con heredoc (`<<`), `python -c … open(…,'w')`, `Set-Content`, `Out-File`, `-replace … |` o `sed -i`. El mensaje es: «Write/Edit (regla casa, memoria editar-archivos-nunca-desde-el-shell)». Verificación: un heredoc de prueba tiene que quedar bloqueado. Para los agentes, que heredan los hooks del proyecto, cura el caso 8.
- **Plantilla `analisis/_BRIEF-editor.md`**, obligatoria para el agente `editor`, con 4 secciones fijas:
  1. **PEDIDO (verbatim)**: las citas de Leandro con fecha, copiadas sin tocar.
  2. **RESTRICCIONES**: cada una con el id de la cita de la que sale y, si viene de una regla, el id del catálogo P5. Una restricción sin cita no va.
  3. **MI LECTURA (a confirmar)**: la interpretación del coordinador, separada. El agente la puede discutir. Si choca con (1), manda (1) y lo reporta.
  4. **CONFIG**: las claves exactas de `_edicion.json`/`capas.json` que el brief cambia. Esto cura #74: la decisión no queda en la prosa de la cola.
- **Reporte del agente con un bloque máquina al final:** `GATE valor objetivo estado` (p. ej. `aire_bloques c2 costura4 hueco=240 obj=185 ROJO(+55)`). El coordinador **copia ese bloque** hacia Leandro y no lo resume. Esto cura el caso 6: «sobra 55 ms» no se puede invertir.
- **Se actualiza `editor.md`:** «si el brief no tiene PEDIDO verbatim, pedilo antes de empezar».

### P5 · Catálogo regla→gate y cobertura (cura R-E como sistema; vuelve visible lo que no se mide)
- **Se crea `reglas/_CATALOGO.tsv`**, una fila por regla dura, con estas columnas:
  - `id`
  - `una línea`
  - `archivo reglas + fecha + cita`
  - `vigente | derogada(fecha, por id)`
  - `parámetro (nombre en casa.py)`
  - `gate (script::función)` | `visual (pregunta de qa_visual)` | `sin gate: motivo` (p. ej. «criterio de copy, Opus»)
  - `fixture`
- **`salud_sistema.py --reglas`** lista las reglas duras con `gate` vacío y **sin motivo**. Eso es ROJO. Un «sin gate» con motivo pasa; un casillero vacío no.
- **Primera pasada**, sobre las 81 líneas de `CLAUDE.md`: se esperan ~28 con gate, ~15 que pasan a `qa_capas`/`qa_visual` y ~38 de criterio con motivo (copy, ángulo, formato).
- **Prioridad de las medibles sin gate hoy:**
  - cartel `t0=0` y una sola posición (P2);
  - recuadro arriba de la cabeza (P2);
  - música no repetida en la tanda (#75, dentro de `armar_job`);
  - género del b-roll contra el avatar (#71, `leer_frames`);
  - ningún plano mayor a 3 s en b-roll puro (`timeline`/`storyboard`);
  - texto del hook = el del cliente verbatim (#69, comparación con el `.docx.md`);
  - subtítulo contra guión (#36, generalizar `qa_subs_vs_guion_founder`);
  - b-roll sin repetir dentro de la tanda en curso (`banco_libre --tanda`, al elegir).
- **El protocolo de incorporación cambia de orden:** una fila nueva de IMPREVISTOS cuya acción sea «mirar / a mano» **obliga** a abrir una fila en el catálogo con `gate` o con motivo. Hoy hay 54 filas así sin dueño.

### P6 · `qa_visual.py`: chequeo semántico barato con Gemini (cura R-F)
- **Qué hace:**
  - Arma **UNA hoja numerada por pieza** (12-16 celdas): el hook en 0, 1 y 2 s, cada insert en su mitad más un **par** de cuadros separado 0,5 s (para ver el freeze), cada cartel, cada corte ±0,3 s y el CTA.
  - Manda **una sola llamada** a `leer_frames.py` con un cuestionario fijo por celda, sólo de HECHOS de los validados el 24-09 más los nuevos: ¿placa, marco o borde? ¿el par es idéntico? ¿un texto tapa una cara o una persona? ¿símbolos raros en el texto (`*`, cuadrados)? ¿noche o calle? ¿el frasco tiene etiqueta? ¿boca abierta o lengua afuera en la toma del gotero? ¿género de la persona del insert?
- **Presupuesto:** el tope gratis es de 20 pedidos por día por modelo (#91). 1 por pieza da 10 por tanda; Gemma queda de segundo cupo. Nunca en bucle.
- **Encaje:** dentro de `qa_final`, advisorio (amarillo) hasta que su fixture pase (R66-c1 placa → «placa: sí»); después, rojo para los hechos validados. La hoja de contacto que Claude mira una vez al final **sigue**; `qa_visual` sólo decide si hace falta mirarla antes.

### Qué se RETIRA

| Qué | Por qué |
|---|---|
| El modo `--segs` de `aire_bloques` (la medición vieja) | Es el instrumento que mintió; queda en el historial |
| `insert_pantalla_completa --modo placa` como algo que se ofrece | Leandro lo cuestionó también para fotos; queda sólo con `--modo placa` explícito y un aviso |
| Las 7 detecciones de cabeza/cara propias | Reemplazadas por `regiones.py` |
| Los literales de la tabla 1.c | Van a `casa.py` |
| La línea de `CLAUDE.md` «⚠ `qa_prompts_imagen` todavía pide el código de color VIEJO» | Se arregla el mensaje del gate: una regla que avisa que su gate miente es C1 declarada |
| La línea de `CLAUDE.md` «Con RELLENO en el audioline (hoy en suspenso)…» | Contradice lo vigente (tabla 1.c) |
| Las memorias superadas (`relleno-en-todo-bloque-corto`, `hueco-entre-bloques…` en su rango, `hook-sin-contexto-lleva-cartel`) | Se marcan `(superada por …)` según `_DEROGADOS.tsv`, no se borran |
| Las 5 memorias meta de instrumentos | Se funden en UNA: `contrato-de-gate`, que apunta a `_gate.py`; las otras quedan como casos |

### Orden de implementación — por impacto sobre costo, cada fase verificable

| Fase | Qué | Costo estimado | Cubre (filas + hoy) | Verificación de «terminada» |
|---|---|---|---|---|
| **F1** | P1 `casa.py` + `_DEROGADOS.tsv` + `salud_sistema --parametros` · P4 hook `PreToolUse` + plantilla de brief + bloque máquina | 1 sesión (sin tocar el motor: sólo mover constantes e importar) | C2 23 + C6 4 + C4 8 + C0 shell · hoy 5, 6, 8 | `salud_sistema --parametros` = 0 rojos; un heredoc de prueba queda bloqueado; el próximo brief tiene PEDIDO verbatim |
| **F2** | P2 `capas.json` + `regiones.py` + `qa_capas` + paso `capas` + cartel de N ventanas | 2 sesiones | C3 21 · hoy 1, 9 (+ R65-c1 y R64-c1 históricos) | Los 4 fixtures rojos en rojo y sus versiones corregidas en verde; un rebuild de R66-c1 conserva el insert y los 2 carteles sin pasos a mano |
| **F3** | P3 contrato + `test_gates` + fixtures + `_gates.json` + paso `entregar` + contador de vueltas | 2 sesiones | C1 49 · C5 con regresión · hoy 3, 4, 7 | `test_gates` en verde con ≥8 fixtures; no se puede copiar a `FINAL CLAUDE` con un gate viejo o rojo |
| **F4** | P6 `qa_visual` | 1 sesión | C7 + hoy 2 | Fixture R66-c1 placa detectada; ≤1 pedido por pieza |
| **F5** | P5 catálogo + `salud_sistema --reglas` + las medibles priorizadas | Continuo (1 sesión para el catálogo, después una por gate) | C0 y la cola de 54 «a mano» | 0 reglas duras con casillero vacío; la cobertura se imprime en cada `qa_reno` |

F1 va primero porque es la más barata y frena la reaparición de valores viejos **esta semana**. F2 va antes que F3 porque los defectos de capas los ve **Leandro**, y los de instrumento, en su mayoría, los vemos nosotros.

---

## 4 · Qué NO cambiar (ya funciona)

- **`editar.py` como ruta única**, con paradas en rojo, log silencioso y `--estado`. Se le suman pasos (`capas`, `entregar`); no se reemplaza.
- **`test_cortes.py`**: es la prueba de que el modelo funciona. Los cortes eran la zona con más filas en §2 y hoy tienen regresión. P3 copia ese patrón a los demás gates.
- **`fonemas.ESTANDAR`**: la única constante centralizada, importada por 20 scripts. Es el molde de `casa.py`.
- **`aire_bloques` versión 27-09**: la auto-validación contra el entregable (correlación y «sale 2 si no representa lo que suena») es el patrón que P3 generaliza.
- **Las declaraciones `EXCEPCIÓN DECLARADA` / `YA GENERADO` / `TEXTO DEL CLIENTE`**: resolvieron los rojos permanentes (R42) sin apagar los gates. Se imprimen en cada corrida, y así debe quedar.
- **`qa_reno.py`** como gate único de tanda, y **`armar_bloques.py`** generando el doc: en los guiones casi no hay filas C3 ni C4 desde que el doc se genera.
- **Las capas re-renderizables** (config → av_nosubs → subs → final): P2 las extiende, no las cambia.
- **`IMPREVISTOS.md` como índice síntoma → causa → acción**: sigue. Lo que cambia es que una fila «a mano» abre una fila en el catálogo.
- **El agente `editor` Sonnet**, una pieza por agente, y **los frames una vez, al final, en hoja**: se mantienen. P4 y P6 atacan lo que les faltaba (la cita y los hechos binarios), no el esquema.
- **El criterio de copy, hook y ángulo en Opus** y las auditorías de Gonza: son C8, criterio legítimo. No se «gatean» más allá del LÉXICO que ya existe.

---

## Anexo A — asignación de las 176 filas de `IMPREVISTOS.md` (numeradas en el orden del archivo)

- **C1 instrumento (49):** 1-9, 16, 18, 19, 21, 28, 30, 32, 51, 53, 54, 56, 72, 83-85, 87, 96-102, 105, 107, 129, 140-143, 145, 156, 158-160, 164, 167, 168, 171, 173
- **C2 default viejo / varias fuentes (23):** 12, 13, 20, 23, 34, 41, 45, 48, 64, 65, 68, 93, 111, 114, 125, 131, 134, 137, 149-151, 163, 175
- **C3 capas / estado (21):** 22, 29, 33, 40, 43, 44, 50, 59, 67, 73, 80, 86, 104, 106, 109, 110, 136, 148, 155, 162, 169
- **C4 fidelidad (8):** 69, 70, 74, 90, 122, 123, 135, 172
- **C5 bug / material (33):** 10, 11, 14, 15, 24-27, 31, 35, 37-39, 42, 46, 47, 63, 76-79, 82, 88, 91, 92, 115, 118, 119, 121, 154, 161, 166, 176
- **C6 contradicción / vigencia (4):** 127, 128, 130, 146
- **C0 prosa sin gate (7):** 36, 49, 66, 71, 75, 133, 153
- **C7 semántico visual (1):** 95
- **C8 criterio / límite / guía (17):** 17, 52, 55, 57, 89, 108, 113, 116, 117, 124, 126, 132, 138, 139, 144, 157, 174
- **C9 ergonomía (13):** 58, 60-62, 81, 94, 103, 112, 120, 147, 152, 165, 170

La asignación es de una sola causa por fila; varias filas tienen una segunda causa. Ejemplos: #9 es C1+C3; #72 es C1+C2; #83 es C1+C3. Contando las segundas causas, C3 y C0 suben, no bajan.

## Anexo B — memorias feedback por área (303)

| Área | Memorias | Mencionan un gate o `qa_*.py` |
|---|---|---|
| copy / guión / hook | 89 | 37 (42 %) |
| motor / edición / audio | 37 | 16 (43 %) |
| bloques / fonemas / generación | 35 | 14 (40 %) |
| prompts / imagen | 35 | 21 (60 %) |
| b-roll | 30 | **7 (23 %)** |
| meta (instrumento / proceso) | 28 | 17 (61 %) |
| subs / carteles / overlays | 27 | **8 (30 %)** |
| otros | 22 | 9 |
| **Total** | **303** | **129 (43 %)** |

Las dos áreas con menos gate (b-roll y subs/carteles/overlays) son justo donde cayeron los casos de hoy 1, 2 y 9 y los históricos de R65-c1 y R64-c7: es la zona de CAPAS.
