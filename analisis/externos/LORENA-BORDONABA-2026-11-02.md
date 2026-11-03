# Aprendizaje — Lorena Bordonaba, «REA + Ingeniería inversa = Clona videos con Claude»

- Fuente: https://www.youtube.com/watch?v=7Z8BTSx8TNs · canal «Lorena Bordonaba - Vibe Marketing OS» · 30-10-2026 · 13:18 · **patrocinado por Fish Audio**.
- Transcripción entera (subtítulos de YouTube, con errores de ASR: «Cloud» = Claude, «contact» = contact sheet, «hiperframes» = HyperFrames, «media use» = la skill de SFX de HyperFrames): [LORENA-BORDONABA-7Z8BTSx8TNs-transcripcion.txt](LORENA-BORDONABA-7Z8BTSx8TNs-transcripcion.txt).
- Leído 02-11 a pedido de Leandro («quiero que aprendas de este video»). **Nada de esto es regla vigente**: son ideas a evaluar.

## Sus 7 pasos
1. Elegir un estilo: tablero de Pinterest (búsqueda «reel motion graphics»), un tablero por estilo.
2. Claude Code en una carpeta nueva, modelo barato → `gallery-dl` baja **3 videos del MISMO estilo** → «descomponé los 3 en partes y armá un contact sheet» (ffmpeg). «La clave no es copiar este video, es entender qué lo hace viral».
3. Herramientas: HyperFrames + sus skills (montaje), imágenes por carpeta propia o por MCP (Higgsfield → Nano Banana).
4. Recrear: contact sheet + guión + herramientas → HyperFrames arma el video; su interfaz web deja tocar capas; render.
5. Voz: Fish Audio «Drama 3» por API, con etiquetas de emoción; 10 US$/millón de caracteres hasta el 12-11 (antes 50); ≈0,01 US$ por reel de 40 s.
6. Empaquetar todo en una skill con el skill-creator de Anthropic; instalarla a nivel usuario; después «/skill + guión» = video nuevo con el mismo estilo.
7. Recursos para volumen: SFX con la skill de HyperFrames, un tablero público de Pinterest con íconos/imágenes bajado entero con `gallery-dl` a una carpeta del proyecto (se reutiliza, no se regenera), música por la API de Pixabay.

## Contra el sistema
| su paso | nosotros |
|---|---|
| descomponer la referencia | ya: `/analizar-anuncio` plano a plano + preflight determinista + `ref_cache.py` (más profundo que un contact sheet) |
| contact sheet que mira Claude | chocaba con «Frames NO se miran»; Leandro 02-11: «puedes hacer uso de capturas de pantalla con Claude» → ALCANCE A CONFIRMAR (ver abajo) |
| HyperFrames | ya: instalado desde 07-2026, 4 paquetes probados 13/14-10, CERRADO 24-10 (sólo audio y controles al backlog) |
| empaquetar en skill | ya: más de 15 skills propias |
| imágenes por MCP (Higgsfield) | ya: Flow + extensión «Cola Flow»; Higgsfield = suscripción paga |
| música | ya: banco propio + `elegir_musica.py` por tono del guión |
| voz | ya: ElevenLabs para VO; Fish Audio = alternativa más barata, sin probar con voz argentina |
| **bajar referencias en lote** | **NO existe** (no hay descargador de Instagram/Pinterest/TikTok) |
| **estilo = lo común a 3 referencias** | **NO existe**: la réplica copia UNA referencia plano a plano |

## Lo que vale (por orden)
1. **Estilo triangulado de 3 referencias → pool de estilos.** Lo que se repite en 3 videos virales del mismo estilo es el mecanismo; lo que aparece en uno solo es accidente. Encaja con la prioridad n.º 1 (piezas DIFERENTES) y con los pools que el sistema ya tiene (subtítulo que varía por video, arranque 0-3 s que varía): cada video de una tanda saca un estilo distinto del pool, con base probada. Modo nuevo junto a la réplica, no en su lugar → necesita el OK de Leandro.
2. **`gallery-dl`** (gratis, local): una orden baja un tablero público de Pinterest, un perfil o una lista de reels. Sirve para juntar referencias y recursos (íconos, imágenes) sin bajarlos uno por uno. Requiere `--no-check-certificates` o arreglar los certificados (yt-dlp falló con SSL `CERTIFICATE_VERIFY_FAILED` el 02-11; con esa opción anduvo).
3. **Fish Audio**: sólo una prueba de 1 muestra con voz argentina contra ElevenLabs, si las piezas con VO son frecuentes. Su opinión está patrocinada: no es una fuente independiente.

## Lo que mostraron las capturas (02-11, con permiso de Leandro para usar capturas)
Se bajó el video (720p, sin audio) y se miraron 2 grillas de 15 cuadros + 2 cuadros grandes (≈6 k tokens).
- **Su contact sheet** = 1 cuadro por segundo de cada video, con la marca de tiempo debajo, una fila por video («44 s muestreados a 1 fps»). Además corta cada video en tramos de 5 s (`parts/`: 8, 9 y 6 tramos). Lo arma con Pillow porque su ffmpeg no tiene `drawtext` (al nuestro le pasa lo mismo: `drawtext` sin fontconfig da segfault en Windows).
- **Lo que Claude devuelve**: «Estilo que se observa, en mis palabras», 2 renglones por video (fondo, tipografía, cómo entra el texto, cámara, cierre) y **un párrafo de lo COMÚN a los 3** («en los tres predominan el texto grande y animado, los movimientos de cámara ágiles y un ritmo de cortes…»). Ese párrafo común es el «estilo»; lo particular de cada video queda como variante.
- **Por qué es barato**: un video de 45 s a 1 fps entra en UNA imagen (≈1,2-1,6 k tokens), en vez de 45 cuadros sueltos.
- **El plan que arma el agente**: cargar skills de HyperFrames → guión y storyboard en español → imágenes con Nano Banana (Higgsfield) → montaje en HyperFrames → SFX con media-use → render y revisión. Para bajar los videos usa un modelo chico (Haiku).
- **Sus referencias**: motion graphics de texto grande (negro/rojo, objetos 3D en vitrina, papel, cortes de 1-2 s), no UGC con avatar.
- **Tablero de recursos**: íconos 3D tipo emoji (bomba, reloj, candado, parlante, tacho) bajados enteros con gallery-dl para reutilizar en todos los reels.

## Capturas con Claude: alcance RESUELTO (02-11)
Leandro 02-11: «puedes hacer uso de capturas de pantalla con Claude» → «2- solo para videos con objetivo de copiar estilos de edición (no renovadas con referencias)». Asentado con `asentar_regla.py` (reglas/SISTEMA-Y-PROTOCOLO.md § Reglas traídas del índice · skill analizar-anuncio · recordatorio) + la línea «Frames» del índice CLAUDE.md. Renovadas con referencias, réplicas y revisión de piezas editadas: sin cambio.
