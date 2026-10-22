# Brief — prompts para GOOGLE OMNI (R74-10S / R75-10S) · 10-10

Leandro quiere, «por las dudas», los clips de estas piezas prompteados para **Google Omni**: UN prompt único por
plano que junta imagen + video (no el par Nanobanana + Veo). Vos escribís SÓLO dos cosas por pieza; el a-roll
(los bloques de 10 s con la voz) lo arma un script con lo tuyo, así el texto del cliente queda verbatim.

## Qué leer (nada más)
- Spec de la pieza: `guiones/<T>-10S/_bloques-<t>.json` → `creativos["N"]`: `imagen`+`prompt` o `imagenes` (lista
  `[nombre, org, prompt]`; una derivada dice «Sobre «X»: …»), `genero`, `edad`, `selfie`.
- B-roll: `guiones/<T>-10S/_raw/broll-cN.json` (lista de `{id, titulo, para, org, estilo, nanobanana, veo, nota}`).
  **Saltear las entradas que tienen el campo `banco`** (salen del banco, no se generan) y las ENDCARD (se reciclan).
  Una derivada de b-roll (`org: "derivada de <id>"`, «Sobre «<id>»: …») se escribe ENTERA (describe lo de la madre + el cambio).
- No abras PDFs, frames, videos ni el guión. No corras gates.

## Qué escribir: `guiones/<T>-10S/_omni/cN.json` (una por pieza)
```json
{"imagenes_en": {"<nombre exacto de la imagen>": "<descripción completa en inglés>"},
 "broll": {"<id exacto>": "<prompt Omni completo>"}}
```

### `imagenes_en` — la imagen del a-roll, en inglés, AUTOCONTENIDA
- Sólo QUÉ SE VE: persona (sexo, edad, rasgos, ropa), pose, mirada, lugar, encuadre, luz, objeto en mano. Sin
  prefijo de estilo (lo pone el script), sin diálogo, sin «no text». ≤ 60 palabras (pizarra: lo que haga falta).
- Derivada → la madre ENTERA + el cambio («… now holding the Mentra dropper bottle from the reference image in his
  right hand at chest height»). Nunca «same as»: Omni no ve la otra imagen.
- Nacionalidad: **Argentinian** (nunca Latina/Latino/Hispanic). Producto Mentra: **«the Mentra dropper bottle from the
  reference image»** (se adjunta el frasco).
- Pizarra (R74-c6): los rótulos van EN ESPAÑOL y EXACTOS: «the board labels read exactly: LA EDAD, TU CABEZA» (mayúsculas,
  sin comillas en la pizarra; nunca sinónimos). Sólo una mano de hombre entra y señala; nadie más en cuadro.

### `broll` — un prompt único por plano, en inglés
Orden fijo: **estilo + `vertical 9:16.`** → **qué se ve** (sujeto primero, lugar en 1-3 palabras, luz corta) →
**qué pasa** (UNA acción, visible desde el 1.er segundo: en edición el clip dura ≤ 2,2 s) → **cámara sólo si es 3D**
→ **cierre**.
- Estilo: UGC/SELFIE/ACTING/PRODUCT → `ugc, iphone shot, vertical 9:16.` · 3D DIGITAL → `3d digital representation,
  vertical 9:16.` · 3D GOLDEN → `3d golden render, vertical 9:16.`
- UGC: sin movimiento de cámara (no «push-in», no «tracking»). 3D: abre la acción con su cámara («Slow push-in …»).
- Cierre: `Silent b-roll, no dialogue, no text, no ui.` — **pero si el frasco Mentra está en cuadro: `Silent b-roll,
  no dialogue, no ui.`** (sin «no text»: la etiqueta del frasco tiene que verse).
- Persona: pose (sitting/standing/lying) + mirada («does not look at the camera» salvo que el plano diga lo contrario)
  + ánimo (tired, relieved, worried…). Boca cerrada (b-roll mudo). Sólo manos: «close-up of a man's hands …, only the
  hands in frame».
- Producto: frasco Mentra = «the Mentra dropper bottle from the reference image»; otro producto = «a plain unlabeled
  pill jar». Pipeta nunca entra a la boca.
- Texto en la imagen sólo si el plano lo pide: «on-screen words exactly in Spanish: …».
- No inventes: lo que se ve y lo que pasa salen del `nanobanana` + `veo` de esa entrada (la `nota` sólo aclara). ≤ 75 palabras.
- Nunca escribir: tinnitus, cure, curar, riego, revertir. Palabras de mecanismo (inner ear, auditory nerve, cochlea,
  capillaries) sólo en prompts 3D.

## Al terminar
Una línea por pieza: `cN · imágenes X · b-roll Y (salteados banco Z, endcard W)`. Nada más.
