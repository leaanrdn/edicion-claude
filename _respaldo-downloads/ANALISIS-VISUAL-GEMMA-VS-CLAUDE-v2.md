# Dos maneras de mirar
_Análisis visual con Gemma local y con Claude: qué capta cada uno, qué no, y cómo se reparten el trabajo_
EdicionClaude · 13-10-2026 · Gemelo de `ANALISIS-VISUAL-GEMMA-VS-CLAUDE-v2.pdf` (v2 = v1 + sección 4, prueba sobre 10 cuadros reales; los cuadros se ven sólo en el PDF).

> **Resumen.** Gemma local y Claude no son dos versiones del mismo ojo: son dos instrumentos distintos. Gemma es un modelo pequeño que corre gratis en la GPU de la casa y responde bien preguntas concretas sobre un cuadro —¿hay una persona?, ¿mira a cámara?, ¿es un render 3D?—, pero no relaciona: no ve el paso del tiempo, no mide posiciones y no sabe si lo que ve sirve. Claude es un modelo de frontera que entiende la imagen dentro de un propósito —el guión, la regla, la referencia— y puede explicar su juicio, pero cada imagen que mira se paga y se vuelve a pagar en cada paso siguiente de la sesión. La prueba sobre 10 cuadros reales de R69 (sección 4) lo confirma: los dos leen el texto sin errores, pero Gemma no reconoció la composición en ninguno de los 6 cuadros en capas y, cuando dos capas se tocan, inventa una relación. Consecuencia: lo que se puede medir se mide; la pregunta cerrada en volumen va a Gemma; lo dudoso va a Gemini; Claude construye la vara con la que se calibra todo lo anterior.

## 1. La esencia de cada uno
**1.1 Gemma local: un instrumento de medición.** Gemma 4 E4B (≈4 B parámetros efectivos), modelo abierto de Google, corre en la placa de la casa (8 GB VRAM, 15 GB RAM). Completo pesa 15 GB; el cargador propio lo deja en 5,7 GB (8 bits), o versión 4 bits con llama.cpp. Nada sale de la máquina, 0 cuota, 0 tokens de Claude. Mejor uso: clasificar. Cuadro + pregunta cerrada en letras → letra + probabilidad en una pasada (0,13–0,35 s), con un número para decidir firme o dudoso.

**1.2 Claude: un juez con contexto.** Mira con el guión, las reglas, la transcripción y los cuadros anteriores a la vista: dice qué significa lo que ve respecto de un objetivo y lo justifica. Ninguno ve video nativo: Claude lee tiras de cuadros con tiempo quemado. Precio estructural: ~1.440 tokens por imagen, releídos en cada paso; temprano en una sesión larga, ≈175.000 tokens equivalentes por imagen.

**La gran diferencia.** Gemma responde *qué hay en este cuadro*; Claude, *qué quiere decir y si sirve*. Gemma: estrecha, barata, repetible; cae cuando hay que relacionar cuadros, medir posiciones o interpretar intención. Claude: amplio y caro; su costo crece con cada mirada y con la sesión. No compiten: Claude escribe el examen y la clave; Gemma lo rinde miles de veces.

| | Gemma local | Claude |
|---|---|---|
| Qué es | Modelo abierto ~4 B, GPU de la casa | Modelo de frontera, servidores de Anthropic |
| Unidad de trabajo | Un cuadro (o mosaico de 4) + pregunta cerrada | Muchos cuadros + contexto + criterio |
| Salida | Letra con probabilidad, o JSON corto | Juicio razonado y explicable |
| Costo por mirada | Tiempo de GPU; 0 tokens, 0 cuota | ~1.440 tokens/imagen, releídos en cada paso |
| Velocidad | 0,13–0,35 s por pregunta cerrada | Segundos por paso; auditar un video, 12,6 min |
| Audio | Lo trae; hoy se descarta para entrar en la GPU | No procesa audio: usa la transcripción |
| Privacidad | Nada sale de la máquina | Viaja a la API |
| Rol | Volumen y repetición | Auditoría y verdad de prueba |

## 2. Cómo funciona cada uno
**2.1 Gemma**
- **Generar texto:** 0,1–0,25 s por token (des-cuantiza cada capa en cada paso). JSON de 5 campos 1,5–5 s; descripción de un clip ~30 s. Sirve para describir, no para decidir.
- **Elegir una letra:** una pasada sobre las probabilidades; 5–8× más rápido, igual o mejor, y umbral único → lo que no lo supera es *dudoso* y escala.
- **Prefijo compartido:** imágenes una vez, cada pregunta sólo su texto → 3 preguntas a 0,43× del tiempo. El lote no ahorra: el costo va por tokens, no por pasadas.
- **Resolución:** 70–1.120 tokens visuales por imagen; la casa usa 280. 4 cuadros a 280 desbordaban la VRAM (30 → 273 s/clip) → mosaico 2×2 en una imagen.
- **Dos motores:** CUDA propio estable (26–30 s/clip); llama.cpp Vulkan 5–10 s recién reiniciada la PC, 52–58 s horas después (memoria compartida); el modo automático mide y elige.
- **Una sola GPU:** con Whisper, rembg, RVM, SAM; con 3–4 editores, errores de memoria y carga de 13 s → 116 s o ~11 min. Candado de GPU.
- **Dónde trabaja:** `leer_frames.py --local` · `indexar_gemma_local.py` (760/909 clips descritos) · análisis de referencias sin Gemini · `elegir.py`.

**2.2 Claude**
- **Entrada:** imágenes, hojas de contacto, tiras con tiempo quemado; lo temporal se reconstruye comparando.
- **Razonamiento:** cruza con guión, transcripción, reglas y referencia; cambia de pregunta si encuentra algo no buscado.
- **Costo medido:** 3 hojas de contacto = 2,9 M eq (32 % de una tarea de b-roll); auditoría R68 jj1 = 133 k tokens, 12,6 min. Una imagen vale ~10× más mirada al principio de la sesión que al final.
- **Regla vigente:** Claude no mira cuadros en el flujo normal; lo visual se mide en texto; lo que ningún control mide va a un modelo no-Claude; Claude sólo si fallan todas las APIs o en auditoría pedida.

## 3. Qué capta y qué no
Gemma: aciertos medidos contra la verdad de R68. Claude: observado en la auditoría del 02-10 y en el uso (sin banco: fue él quien escribió la verdad). ● confiable · ◐ parcial · ○ no sirve.

| Dimensión | Gemma local | Claude |
|---|---|---|
| Persona, qué hace, boca, de espaldas | ● hechos simples validados | ● |
| Sexo y edad | ● sexo 72/76 · ◐ edad ±3 años 31/41 | ● referencia de la medición |
| Mirada, orientación, postura | ● 25/25 · 10/10 · 5/6 (con opciones bien elegidas; «tres cuartos» daba 3/10) | ● |
| Tipo de plano | ● 120/128 con recorte (Gemini 108/128) · ○ sin recorte clasifica al a-roll del split | ● escribió la verdad de 128 planos |
| Acción de las manos | ◐ 4/10 (sinónimos; lee la pantalla en vez de la acción) | ● objeto + acción |
| Render 3D / noche | ○ 3D oscuro = noche; 3D con personajes = «persona» | ● por contexto (sin banco) |
| ¿Hay texto? | ◐ «sí» ante la etiqueta del frasco | ● distingue etiqueta, lámina, subtítulo |
| Cartel de edición vs texto propio | ○ 1/6 carteles (Gemini 5/6); 21/26 sólo con recorte + letras | ● por función |
| Leer un cartel | ◐ cuadro entero → lee el texto más grande; recortado, sí | ● a buena resolución |
| Emojis | ○ 👇 por 🤙 | ◐ se verifica por código |
| Posición y tamaño | ○ no mide | ◐ estima, no mide píxeles |
| Ocupación | ○ 0 % a una mujer que llena la cama | ◐ la confundió con punto focal |
| Disolvencias | ○ ninguna suelta; 2/2 relacional con 2–3 falsas | ● comparando la tira |
| Flechas y círculos | ○ 16/18 falsas | ● |
| Coherencia con guión/referencia | ○ | ● su fuerte |
| Causa de una falla | ○ | ● |

**Los dos límites que la tabla no muestra.** Claude es tan bueno como la resolución que recibe: en R64-c4 Gemma y Gemini vieron la noche por una lámpara encendida que Claude no vio en la miniatura. Y su verdad se equivoca: en jj2 dio por «seco» un plano de 0,8 s con desenfoque real. Mejor vara disponible, no infalible.

## 4. La prueba: diez cuadros reales, las dos lecturas
**Método.** 10 cuadros de R69 (grupo de control: las preguntas de Gemma nunca se ajustaron ahí), elegidos donde se esperaba diferencia: render 3D, manos, persona, split, cartel, PIP, a-roll, placa, foto, producto. Misma pregunta de `leer_frames.py` (qué se ve · noche · interior/exterior · texto · personas · punto focal), mismo archivo de 540 px. Claude escribió sus respuestas antes de abrir las de Gemma. Tercera columna = verdad de prueba auditada.

| # | Cuadro | Gemma local | Claude | Verdad y veredicto |
|---|---|---|---|---|
| 1 | f1 1,5 s | «Ingredientes, frasco de ungüento y una mano con un mortero con un efecto visual superpuesto»; 3 textos exactos; «hombre» por una mano; foco claro | Imagen IA; inserto circular con cabeza 3D; separa cartel, subtítulo y etiqueta; foco difuso | Render 3D + cartel + inserto · **Matiz**: texto empata; Gemma no ve que es IA ni qué es el «efecto» |
| 2 | f1 5,5 s | Mano con ginkgo, exterior; subtítulo exacto; «hombre, 35» | Igual; mano de hombre mayor (55–65) | Manos · **Empate** (edad por una mano: frágil en los dos) |
| 3 | f1 15,0 s | Hombre ~50 «mirando a cámara» + «hombre de espaldas» | Hombre 50–55, sonríe, mira fuera de cámara a otra persona (sólo su mano) | Hombre ~50, mujer ríe a un lado · **Falla**: Gemma inventa sexo y postura de la 2.ª persona; mirada en discusión |
| 4 | f1 31,0 s | «Superficie orgánica con pelos en entorno oscuro»; noche **sí** | Split 3D antes/después: células dañadas y sanas; no es noche | Split · render 3D · **Falla**: render oscuro = noche y no ve split ni antes/después |
| 5 | f2 9,5 s | «Ilustración de cerebro y hombre durmiendo»; noche sí «por el texto»; ~40 | Render 3D, nervio auditivo, hombre animado con parche en el cuello; ~60 | Render nocturno · **Matiz**: noche por razón débil; no ve el parche (el producto) |
| 6 | f3 7,5 s | «Mujer sonriente sostiene un producto, cerebro gráfico de fondo»; textos exactos | PIP: médica recortada abajo a la derecha; el b-roll es el render 3D | PIP sobre render · **Falla**: responde por lo dominante; no ve el PIP |
| 7 | f4 8,0 s | Mujer de pelo gris, exterior, «hablando a la cámara», ~60 | Mujer 65–70, ojos entrecerrados, mirada abajo; algo azul en el borde | A-roll · **Matiz**: Gemma acierta para el plano; Claude describe el instante y ve el producto |
| 8 | f4 20,0 s | «Producto de audio en un bosque»; 6 textos exactos | Placa final: título, sobre + parche, 3 beneficios, botón vacío | Placa · **Matiz**: OCR impecable; «producto de audio» por un parche; no la reconoce como placa |
| 9 | f6 12,6 s | Mano con ginkgo y «un pequeño muñeco», contado como persona de 30 «de pie» | La MISMA foto del cuadro 2, reutilizada, con médico animado en PIP | PIP sobre foto · **Falla**: sólo Claude relaciona cuadros |
| 10 | f5 55,5 s | «Un hombre de uniforme médico sostiene un paquete»; un error de lectura («Dv») | Sobre flotando con sello «30 DÍAS»; médico animado habla, no lo toca | Producto 3D + PIP · **Falla**: inventa una acción uniendo capas |

| Qué se mide | Gemma local | Claude |
|---|---|---|
| Transcribir texto | 10/10 (una letra mal en uno) | 10/10 + qué es cartel, subtítulo, etiqueta |
| Noche | 9/10 (falló el render oscuro) | 10/10 |
| Interior/exterior | 10/10 | 10/10 |
| Composición (inserto, split, PIP, foto, placa) | 0 de 6 | 6 de 6 |
| Render/IA frente a imagen real | lo insinúa en 2 de 6 | 6 de 6 |
| Personas o acciones inventadas | 3 | ninguna; 2 miradas en discusión con la verdad |
| Punto focal | «claro» 10/10: no discrimina | marca el 1 (recargado) y el 9 (compite) |
| Relacionar cuadros | no puede (un cuadro por llamada) | ve que el 9 reutiliza la foto del 2 |
| Tiempo | 5 min 17 s medidos (42 s carga + 17–37 s/cuadro) | un par de minutos (estimado) |
| Costo | 0 tokens | ≈7 k tokens de imagen (≈690/cuadro de 540×960), releídos en cada paso: ≈70 k eq hasta cerrar (estimado) |

**Lectura.** Gemma *lee* muy bien (texto, luz, interior/exterior) pero no *entiende cómo está armado* el cuadro: no separó capas en ninguno de los 6 compuestos y, cuando dos capas se tocan, inventa una relación. En el estudio casi todo plano es montaje (subtítulo, cartel, PIP, inserto): a Gemma hay que darle la capa ya recortada. Claude acertó lo que Gemma falló, pero en dos miradas su lectura del instante difiere de la verdad, que juzga el plano entero.
**Alcance.** 10 cuadros elegidos donde se esperaba diferencia: muestran el tipo de error, no su frecuencia (las tasas siguen en la sección 3). Claude no conocía las respuestas de Gemma, sí la categoría de cada plano (usada para elegirlos).

## 5. Fuertes y débiles
**Gemma — fuertes:** costo nulo y sin cuota (909 clips las veces que haga falta) · repetible (≤ 0,002 entre corridas) · confianza explícita → escalar sólo lo dudoso · rápida y privada · ajustable (tipo 106 → 120/128).
**Gemma — débiles:** no relaciona · no separa capas (0 de 6 compuestos en la prueba; une capas que sólo se superponen) · no mide · se sugestiona (inventa el gotero si la pregunta lo nombra: 2/5 en llama.cpp) · confunde lo parecido · responde por lo dominante del cuadro · frágil con 8 GB compartidos · la 26B no mejora (tipo 12/25 vs 10/25), es 15–150× más lenta y satura su probabilidad en 1,0.
**Claude — fuertes:** entiende el propósito · relaciona · encuentra lo no buscado (02-10: tres herramientas de la casa se contradecían: splits como «recuadro», tiempos corridos 0,3–0,8 s, video tomado por foto) · explica · diseña las preguntas que ejecuta un modelo barato.
**Claude — débiles:** caro y acumulativo (3 hojas = 32 % de una tarea) · inviable a escala (12,6 min y 133 k por video) · depende de la resolución · se equivoca con seguridad · sin tasa de acierto medida.

## 6. Qué más podrían hacer si se lo pido
**Gemma:** escalar sólo lo dudoso por umbral (la pieza existe; falta aplicarla en todas las entradas) · preguntas relacionales («¿el cuadro 3 mezcla al 1 y al 2?») para continuidad o «¿mismo avatar?» · varias preguntas por cuadro con prefijo compartido · terminar el índice del banco (330 en pasada de clase) y llevar el elegidor de b-roll a local · controles de rutina por entrega (b-roll vs prompt, texto en inglés, producto) con recorte · oído (sin probar) · ajuste fino con el feedback de Leandro (teórico; faltan herramientas y memoria).
**Claude:** verdad de prueba por formato nuevo (como R68 jj1–jj7) · diseñar el examen de Gemma · causa raíz de un error visual que ningún control ve, en subagente · lectura de coherencia del entregable · criterio estético asentado una vez como regla.

## 7. Costo y tiempo, medidos
| Concepto | Gemma local | Claude |
|---|---|---|
| Tokens de Claude | 0 | ~1.440/imagen; ≈175 k eq temprano en sesión larga |
| Cuota externa | Ninguna | Consume el plan |
| Arranque | 10–13 s; 116 s a ~11 min con GPU ocupada | Inmediato |
| Pregunta cerrada | 0,13–0,35 s | Un paso |
| Describir un clip | ~30 s CUDA · 5–10 s llama.cpp recién reiniciada | Sin medir |
| Un video entero | 133 s de referencia: 63 min con búsqueda de formas (apagada por defecto) | 12,6 min y 133 k tokens |
| Recursos | 5,7 GB VRAM, compite con Whisper/rembg/RVM | Ninguno |

**El peldaño del medio, Gemini:** más fino que Gemma (no confunde 3D oscuro con noche; 5/6 carteles sin falsos), sin tokens de Claude, pero externo: ~8 s/cuadro (hasta 45 con cola), 20 pedidos diarios por modelo gratis, a veces se cuelga → se sigue con Gemma; nunca se entrega sin verificar.

## 8. Cómo se reparten el trabajo
1. **Medir** (ffmpeg, OCR, geometría, YOLO, mediapipe): posición, tamaño, cortes, congelados, texto quemado.
2. **Gemma local:** preguntas cerradas de contenido, en volumen, recortadas y con umbral.
3. **Gemini:** lo que queda bajo el umbral y las confusiones conocidas (noche/3D, cartel/etiqueta, lectura fina).
4. **Claude:** sólo sin API, o para auditar y escribir la vara; se mira una vez y queda escrito.

**Tres reglas para preguntarle a Gemma:** preguntar *qué hay*, nunca *dónde exactamente* ni *si sirve* · recortar antes de preguntar · no nombrar en la pregunta lo que se quiere verificar.

## 9. Conclusión
Gemma local convierte una mirada en un dato barato, repetible y con su grado de confianza, si la pregunta es cerrada y el cuadro está recortado a lo que importa. Claude convierte una mirada en un juicio, con contexto y explicación, a un precio que crece con cada imagen y cada paso. El sistema gana cuando cada uno hace lo que el otro no puede: Claude define qué mirar y cuál es la respuesta correcta, Gemma lo mira todas las veces que haga falta, y lo que ninguno necesita mirar, se mide.

---
**Fuentes y alcance.** Bancos C y C2 (02/03-10), indexado con Gemma (07-10), validación de `leer_frames.py` (24-09), auditoría Claude R68 (02-10), costos de sesiones 22/23-09 — `IMPREVISTOS.md`, `analisis/PREFLIGHT-DETERMINISTA-ALCANCE.md`, `analisis/RETRO-02-10-REPLICA-Y-ANALISIS.md`. ⚠ Los aciertos de Gemma se midieron sobre R68, donde también se ajustaron sus preguntas: son optimistas; el puntaje limpio sale del control R69. «Gemma» = la E4B local; la 26B/31B por API es otro servicio.
