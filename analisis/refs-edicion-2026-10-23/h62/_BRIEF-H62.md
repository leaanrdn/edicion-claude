# Brief — análisis A FONDO de los 6 hooks H62 (23-10-2026, noche)

Pedido de Leandro: «también analizar a fondo estos» (H62-HOOK1…6, ≈53 s c/u, 1080x1920 60 fps, en
`C:/Users/user/Downloads/H62-HOOKn/H62-HOOKn.mp4`).
Base: `analisis/refs-edicion-2026-10-23/_BRIEF.md`. Leelo entero: el vocabulario, los 5 ejes y el formato de archivo valen.
**Lo de ABAJO lo PISA.** Son las correcciones de Leandro de hoy; cada una nació de algo que se escapó.

## Material
- `R = C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs`.
  Por video `R/hN/`: `TIMELINE.md`, `FUENTES.md`, `sheets/`, `words.json`, `cuts.json`, `ocr.json`, `pose.json`, `zoom.json` y `R/hN.mp4`.
- Tira: `"C:/Program Files/Python312/python.exe" analisis/refs-edicion-2026-10-23/_scripts/tira.py hN t0 t1 --fps 30`
  (también `--recorte`, `--cuadro`).
- Capas medidas de un tramo: `python analisis/refs-edicion-2026-10-23/_scripts/capas_tramo.py hN t0 t1`.
  - Su «ZOOM» es ruido del detector de cara. La cámara se mide con ORB sobre el FONDO (ejemplos: `fabricado/_scripts/g6_*.py`, `g5_cam.py`).
  - No ve los jump cuts en plano fijo: se miden con diferencia entre cuadros (`fabricado/_scripts/g1_diff.py`, `g3_tools.py`).
  - OCR no lee texto estilizado: manda la tira.

## ⛔⛔ Lo que PISA al brief viejo (Leandro, 23-10)
1. **SIN TOPE de cuadros ni de tiras** («usá Claude para analizarlo bien a fondo cada cosa. Estás fallando»).
   - Mirá con tus ojos todo lo que haga falta.
   - Alrededor de CADA entrada o salida de texto, placa, insert, corte o zoom: tira a 30 fps de ±0,3 s.
2. **APERTURA de CADA texto y CADA subtítulo, SIEMPRE.**
   - Qué se mide: tipo (nombre corto de `C:/Users/user/Downloads/RECURSOS-EDICION.md`: REVELA, REVELA SECO, POP, SECO, karaoke, k-bold…), UNIDAD (letra / palabra / renglón / bloque, p. ej. «2 renglones, cada palabra a su tiempo»), cuadros, dirección y px, opacidad, escala, desenfoque, curva, y SALIDA.
   - Nunca «aparece» a secas.
3. **Todas las capas de cada tramo**: zoom/reencuadre de cámara (ORB), jump cuts en plano fijo, 2.º texto eventual, sub palabra por palabra, chips/íconos/casillas, círculos o subrayados dibujados, grading (B/N, desenfoque, viñeta), luz/flash, sonido (música, SFX, silencios).
4. **RECURSOS INDEPENDIENTES.** Cada tramo se desarma en recursos que se pueden usar solos. Ej.: LETTERBOX = (a) TEXTO EVENTUAL EN CONJUNTO, uno por encuadre + (b) FORMATO LETTERBOX (bordes negros difuminados + cita a refutar arriba).
   - El TEXTO EVENTUAL se describe como CONJUNTO: qué textos lo forman, en qué encuadre vive, cuándo se vacía.
   - Cada recurso lleva nombre corto, qué es, cuándo usarlo solo, y si choca con una regla de la casa («⚠ choca con: …»).
5. **Reglas nuevas de hoy, para comparar contra lo que veas:**
   - **DETRÁS de la cabeza:** ≤ 8 caracteres por renglón, ideal 1 renglón, máx. 2.
   - **LETTERBOX en FOUNDER:** de punta a punta del video, y sólo si cumple guión que refuta UNA frase, tono de refutación y contexto reconocible.
   - **Muestras:** terminan en el fin de la frase, nunca freeze.
6. **ARRANQUE 0-3 s** de cada hook con `analisis/refs-edicion-2026-10-23/arranques/_CHECKLIST-ARRANQUE.md` (todo lo que el sistema tiene en cuenta), a 30 fps.
7. **Si un tramo es IGUAL en varios hooks** (p. ej. el mismo cuerpo después del hook), se analiza UNA vez y en los demás se dice «= hN 12,4-53,1 s» con lo medido que lo prueba. Lo que importa es en qué se DIFERENCIAN los hooks.

## Qué escribir
- Por video: `analisis/refs-edicion-2026-10-23/h62/hN.md`, con el formato del `_BRIEF.md` viejo más:
  - § «Arranque 0-3 s» (checklist).
  - § «Recursos independientes» (punto 4).
  - Por cada texto, su APERTURA.
- Al terminar tus videos: `h62/par-<tus ids>.md` (≤ 30 renglones): EN QUÉ SE DIFERENCIAN tus hooks, recurso por recurso, y cuál funciona mejor y por qué (sentido común de redes: ¿lo frena alguien scrolleando?).

## Costo y cierre
- Sonnet. Si llegás a ~300 k de contexto, dejá escrito lo que tengas y cerrá.
- Imágenes en tandas paralelas; nunca releer una hoja.
- [medido] / [visto] en cada dato.
- Respuesta final: 1 renglón por video + «hojas N · tiras M» + lo más NUEVO (≤ 5 viñetas) + «Imprevistos asentados: …».
