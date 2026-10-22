# MENTRA — R26 · MARTES · AD6 · FACELESS antes/después → producto hero (template ml5ref)

**Formato:** faceless [[faceless-antes-despues]] — **sin voz**, solo **música + texto en pantalla**. Estructura del primer faceless (`ml5ref.mp4`): **3 escenas · ~16s vertical**. Arco **antes→después→producto hero**. Público: Hombre 65 jubilado; el dolor es no poder seguir la charla y haberse corrido de los asados.
**Regla dura (prompteo):** el faceless **NO tiene diálogo**, así que **cada escena es un CLIP generado = Nanobanana Pro (frame) + Veo 3.1 (movimiento de cámara + micro-acción, en silencio)** — nada de foto fija con Ken Burns. [[broll-siempre-camara]] [[broll-un-estilo-por-guion]]
**Regla dura (texto):** los frames se generan **SIN texto** (`no text. no ui.`); **TODO el texto va en overlay** en edición (píldoras, titulares, header/footer). Copy: sin cura, **sin inglés (usar "Zumbido", nunca "Tinnitus")**, sin precios, villano = mecanismo.
**Estilo único del guión:** cinematic photoreal (mismo look en las 3 escenas). **Tipografía única: Poppins** (todos los overlays: píldoras y titulares). Sin header/footer. **Música:** `MUSIC/facelesssong.mp3` (el giro musical marca el pase de escena 1 → 2).

---

## ESCENA 1 · BEFORE (B&N) — el dolor
**Nanobanana Pro:** `Black and white cinematic photorealistic vertical frame, a 65-year-old Argentinian man sitting alone in a backyard next to a cold, unlit grill, an empty family table behind him, melancholic mood, soft overcast daylight, shallow depth of field, film grain. no text. no ui.`
**Veo 3.1:** `Slow dolly-in on the lonely man by the cold grill; he lets out a quiet sigh and looks down at his hands, faint background wind. Desaturated black and white, melancholic, cinematic. Silent b-roll, no dialogue.`
**Overlays (SIN header/footer):** píldoras de síntoma que **entran desde el segundo 1 y acumulan**, en el **tercio inferior**, centradas-escalonadas (cajas blancas redondeadas, texto negro) — **una en ROJO = el villano/mecanismo**:
- 🔴 **`Menos sangre al oído`** (villano)
- ⬜ `Zumbido hace años`
- ⬜ `No sigue la charla`
- ⬜ `Dejó los asados`

## ESCENA 2 · AFTER (color) — la transformación
**Nanobanana Pro:** `Warm color cinematic photorealistic vertical frame, the same 65-year-old Argentinian man back at a full Sunday asado table surrounded by family, laughing and leaning in to follow the conversation, golden afternoon light, shallow depth of field. no text. no ui.`
**Veo 3.1:** `Gentle handheld push-in as the man laughs and turns toward a relative who is speaking, following the conversation; family movement around the table. Warm, saturated, hopeful color, cinematic. Silent b-roll, no dialogue.`
**Overlays (Poppins, sin header/footer):**
- **Titular** en **caja blanca redondeada, texto negro** (mayúsculas): `ASÍ VOLVIÓ MI VIEJO / A LA MESA DE LOS DOMINGOS`
- **Píldoras de beneficio** (blancas, mismo estilo y posición que la escena 1 — mismo bottom, tercio inferior, escalonadas), acumulando:
  - ⬜ `Vuelve a seguir la charla`
  - ⬜ `Duerme mejor`
  - ⬜ `Volvió a los asados`

## ESCENA 3 · PRODUCTO (cielo) — hero
**Nanobanana Pro:** `Warm color cinematic photorealistic vertical frame, a hand holding a Mentra Labs sublingual dropper bottle up against a clear blue sky, warm sunlight, hopeful, shallow depth of field. no text. no ui.` *(gotero MentraLabs de la imagen de referencia.)*
**Veo 3.1:** `Slow tilt-up following the hand as it raises the Mentra Labs dropper bottle against the blue sky, subtle rack focus landing sharp on the bottle, warm sun flare. Cinematic, hopeful. Silent b-roll, no dialogue.`
**Overlays (Poppins, sin header/footer):**
- **Titular** grande **blanco con borde negro grueso** (mayúsculas): `TODO POR / ESTAS GOTAS SUBLINGUALES / CON GINKGO`

---

## Overlays / motion (edición)
- **Clips:** las 3 escenas son **video generado** (Nanobanana Pro → Veo 3.1), con **movimiento de cámara real** — no foto + Ken Burns. **~5-6s por escena → ~16s** total. Sin VO.
- **Tipografía:** **Poppins** en TODOS los overlays (píldoras y titulares), sin excepción. **Texto GRANDE** (píldoras ~110, titulares ~126-142) con **padding mínimo** en las cajas (caja pegada al texto).
- **SIN animación:** los textos aparecen **estáticos** (cero fades/scale). [[overlays-sin-animacion-sin-tapar-caras]]
- **NUNCA tapar caras + SAFE ZONE de Instagram (verificar SIEMPRE):** overlays dentro de y 230-1460, texto bajo x≤980 (rail de botones), margen 35; y en bandas libres de caras medidas por clip. Frame por escena post-render antes de entregar.
- **Píldoras:** cajas blancas redondeadas, texto negro; la del villano en **rojo** (solo escena 1). Como caras+safe zone dejan solo la banda y1232-1460, van **SECUENCIALES: un par por clip que muere en el corte** (2 filas compactas), no las 4 acumuladas. **BEFORE: lado derecho, ancladas al rail (x≤980) con arco ')'** (fila 1 más adentro). **AFTER: centradas** (titular línea 1 en clip 3, línea 2 se suma en clip 44; píldora final solo fila baja).
- **Titulares:** escena 2 = **caja blanca redondeada, texto negro**; escena 3 (producto) = **blanco con borde negro grueso**.
- **Sin header/footer:** las 3 escenas van limpias (solo píldoras/titular). Queda menos "publicitario".
- **Grading / giro:** escena 1 en **B&N**; el **color entra en la escena 2** (el giro visual + el giro de `facelesssong.mp3` marcan el antes→después).
- Frames generados **sin texto** (`no text. no ui.`); todo el texto es overlay.

## Fuentes
Template: [[faceless-antes-despues]] (ml5ref) · [[faceless-textstack-tipografia]] (variante alternativa, NO esta). Reemplaza la versión text-stack previa de este AD6. Prompteo por par Nanobanana Pro + Veo 3.1 según [[broll-un-estilo-por-guion]] y cámara siempre presente [[broll-siempre-camara]].
