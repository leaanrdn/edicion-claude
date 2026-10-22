# Brief — Omni POR BLOQUE DE 10 s con escenas (Leandro 10-10 «fue efectivo» · 11-10)

**Regla de Leandro:** en Omni, imagen + video van en el MISMO prompt, uno por bloque de voz de 10 s. Si la referencia
tiene más de un plano en el tramo que replica ese bloque, cada plano es una ESCENA del mismo prompt
(`… 10-second clip with N shots and hard cuts. … SHOT 1 (0-3 s): … HARD CUT. SHOT 2 (3-6 s): …`), y la voz del bloque va
VERBATIM entre comillas (es texto del cliente: no se toca ni una coma; el relleno del final queda, se corta en edición).

**Modelo a copiar (forma, largo, tono):** `guiones/R74-10S/_omni/c4-bloques.json` — los bloques 1 y 2 ya los probó Leandro.

## Entradas (todo texto; ⛔ NO mirar frames ni videos)
- Voz e imagen de cada bloque: `python -c "import sys;sys.path[:0]=['.','scripts/pdf'];import pdf_produccion_desde_bloques as P;from pathlib import Path;[print(i,etq,img,'|',bp) for i,(img,etq,bp) in enumerate(P.piezas_del_doc(next(Path('guiones/R74-10S').glob('*-avatar-bloques.md')))[N]['bloques'],1)]"` (N = número de pieza).
- Planos de la referencia: `C:/Users/user/Downloads/R74/_referencias/_analisis/tN_PLANOS.json` (`t0`, `t1`, `quien`, `hablando`, `composicion`, `tipo_imagen`, `dice`).
- B-roll a generar de la pieza: `guiones/R74-10S/_raw/broll-cN.json` (`para` = bloque, `nota` = plano de la ref y segundos) + su prompt de un plano en `guiones/R74-10S/_omni/cN.json` → `broll` (reusar ese contenido) · imágenes de la persona/pizarra en `imagenes_en`.
- Guión y spec: `guiones/R74-10S/` (`*-avatar-bloques.md`, `_bloques-*.json`).

## Salida: `guiones/R74-10S/_omni/cN-bloques.json`
```json
{"_nota": "…", "planos": {"1": ["AROLL:Cuarto", "c7-P01-…", "AROLL:Cuarto"], …}, "bloques": {"1": "<prompt>", …}}
```
- `planos[i]` = las escenas del bloque i EN ORDEN, una por SHOT: id del b-roll (de `broll-cN.json`) o `AROLL:<imagen>` (la
  persona hablando a cámara) o `PIZARRA:<imagen>` (la pizarra). Cada b-roll a generar (sin `banco`, sin ENDCARD) aparece UNA vez en toda la pieza.
- Orden y reparto: el de la referencia, ajustado a lo que DICE la voz del bloque (cada escena suena bajo su frase). Si un
  b-roll quedó en un bloque cuya voz no lo dice, se pasa al bloque que sí (ver `_nota` de c4).
- Escenas: 2 a 5 por bloque. Planos seguidos iguales de la ref (misma persona hablando, misma pizarra) = UNA escena. Planos
  de la ref < 1 s se juntan con el vecino. Los segundos de cada SHOT suman 10.

## Forma del prompt (inglés; la voz en castellano, verbatim)
- Empieza con UNO de: `3d digital representation, vertical 9:16, 10-second clip` · `ugc, iphone shot, vertical 9:16, 10-second clip` ·
  `ugc, iphone selfie shot, vertical 9:16, 10-second clip` · `Whiteboard, vertical 9:16, 10-second clip` → `with N shots and hard cuts.`
  (N = cantidad de escenas; con 1 escena, sin SHOT ni HARD CUT). Una escena de otro estilo lo dice: `SHOT 2 (3-6 s), 3d digital representation: …`.
- Personaje fijado igual en todos los bloques (`Same character in every shot: …`, tomado de `imagenes_en`; «Argentinian», jamás «Latin»).
- Cada SHOT: qué se ve (sujeto primero, ambiente corto, luz) · ánimo · mirada («does not look at the camera» salvo que hable a cámara) · cámara (UGC: estática/handheld; movimiento sólo en 3D) · qué pasa.
- Voz:
  - **c7 (persona a cámara):** `Voice: the same man, Argentinian Spanish (Rioplatense), voseo, natural porteño accent, <tono>; he speaks to the camera with perfect lip-sync in his shots and the voice keeps running off-screen over the other shots; keep these words exactly: "<voz>" Audio without microphone, voice not isolated.`
  - **c6 (pizarra, nadie habla en cuadro):** `Off-screen male voice-over, … nobody on camera speaks, only the hand points; keep these words exactly: "<voz>" Audio without microphone, voice not isolated.`
- Cierre: con el frasco Mentra en el prompt → `No ui, no subtitles.` (+ `Attach the photo of the Mentra bottle: it must look exactly like it.` al principio; el frasco = «the closed Mentra dropper bottle from the reference image») · sin frasco → `No text, no ui, no subtitles.`
- Prohibido fuera de la voz: tinnitus, cure, riego, latin/hispanic. Mecanismo (inner ear, cochlea, nerve) sólo en escena 3D.
- El DOLOR del tinnitus tiene que verse a más tardar en el bloque 2 (p. ej. ondas rojas que lo hacen sufrir). Si no está, agregarlo en una escena.

## Control (obligatorio, hasta que tu pieza no tenga ROJO)
`python scripts/pdf/omni_desde_bloques.py guiones/R74-10S --sin-pdf` — controla voz verbatim, N shots = escenas, HARD CUT,
cierre, prohibidas y que todo b-roll a generar esté una vez. ⛔ No tocar el script, ni los archivos de otras piezas, ni el PDF.

## Informe (≤ 15 líneas)
Una línea por bloque (`i · N escenas · ids`), qué b-roll se movió de bloque y por qué, el control en verde, dudas.
