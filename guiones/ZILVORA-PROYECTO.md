# ZILVORA — Mapa del proyecto (partes y elementos)

Objetivo: cada video está dividido en **capas re-renderizables por separado** → cambiar un
elemento NO obliga a rehacer todo. Regla de oro: **conservar** config + transcripts + `master.ass`/subs + `av_nosubs` (prebase). Borrar solo `segs/` (pesado, regenerable).

---

## Elementos COMPARTIDOS de la marca (una sola fuente para toda la tanda)

| Elemento | Ubicación |
|---|---|
| Guiones | `EdicionClaude/guiones/zilvora-8-guiones.md` |
| Prompts b-roll | `EdicionClaude/guiones/zilvora-broll-tanda-prompts.md` (60 pares) |
| Ficha de marca | skill `zilvora-brand` (verdad de producto) |
| Banco b-roll | `Downloads/ZILVORA B-ROLL` (84 clips en 7 carpetas por tema, resuelto por nombre recursivo) |
| Música | `EdicionClaude/MUSIC` |
| SFX | `EdicionClaude/SONIDOS` (whoosh, click, ding, bell) |
| Fuentes | `EdicionClaude/fonts` (Poppins en cada `edit/fonts/`) |

Banco organizado (2026-07-11) — los b-roll sueltos de z5 y z9 se mudaron acá; las carpetas zN quedan solo con avatares/VO. Estructura:
`producto-hero` (15: estuche/LED/macros/hero) · `unboxing-manos` (12: manos abren/colocan) · `app-lenta-villano` (14: spinner/scroll/cables viejos/auricular viejo) · `viaje-interacciones` (20: aeropuerto/POV/mercado/tren/taxi/farmacia/gate/tour) · `social-familia` (11: asado/amigos/pareja/videollamada/regalo/negocios) · `reacciones` (6: goosebumps/gasps/emoción) · `uso-manos-libres` (6: double-tap/cocina/caminando) · `negocios-g2` (15: fábrica/apretones/boardroom/warehouse/cena brindis) · `citas-romance-g4` (7: tren dorado/galería/librería/mercado nocturno/pasaporte).

**G2 y G4 EDITADOS (2026-07-11)**: VO en `EdicionClaude/VO G2.mp3` y `VO G4.mp3`; builders en `Downloads/g2/edit/build_g2.py` (autoridad: fades rápidos TD 0.15, whoosh por fase, Corporate VP) y `Downloads/g4/edit/build_g4.py` (cinemático: SOLO fade TD 0.30, sin whooshes de fase, Guy Manor - Longing). Ambos: cada clip UNA vez, subs u7 karaoke turquesa MV 180, bell al remate del hook, −14 LUFS. Entregados como `zilvora-g2.mp4` y `zilvora-g4.mp4`. Pendiente G2/G4 RESUELTO.
Ojo: 3 clips quedaron DUPLICADOS en `z5/` (archivos bloqueados por otro proceso al mover): `a_hand_enters_frame__…`, `he_double-taps_the_e_…1783760200891`, `slow_rotating_hero_s_…1783756950187` — borrar de z5 cuando se liberen.

## Capas POR VIDEO (en `zN/edit/`)

```
zN/                         ← clips fuente (avatar o b-roll) + VO .mp3   [ELEMENTO: material crudo]
zN/edit/
  ├─ storyboard.json / job.json   ← CONFIG (fuente de verdad, editable)  [ELEMENTO: receta]
  ├─ transcripts/                 ← VO transcrita (para subs/timing)      [conservar]
  ├─ av_nosubs.mp4                ← PREBASE = video(clips+grade+b-roll) + audio(VO+música+SFX+transiciones)  [conservar]
  ├─ timeline.json                ← tiempos de palabras/beats             [conservar]
  ├─ master.ass / *.ass           ← CAPA SUBTÍTULOS                       [conservar]
  ├─ fonts/Poppins-Bold.ttf       ← fuente subs
  └─ final.mp4                    ← COMPOSITE = prebase + subs quemados   [entregable → FINAL CLAUDE]
  (segs/  = intermedios pesados → BORRABLES, se regeneran)
```

## Qué re-renderizar según QUÉ cambio (sin rehacer el resto)

| Cambio | Comando | Rehace |
|---|---|---|
| **Subtítulos** (texto, tamaño, fixes, hook estático/animado) | `build_subs.py` (broll) / `subs.py` (aroll) | solo re-quema sobre `av_nosubs` → **segundos** |
| **Música / nivel / VO** | editar config → `build_av.py` (re-muxea audio) → subs | audio + subs |
| **Transiciones / SFX** | `fx.py` sobre `av_nosubs` → subs | fx + subs |
| **B-roll (clip, posición, grade) / orden clips** | `build_av.py` (+ inserts) → fx → subs | video completo |
| **Nada del video, solo entregar** | copiar `final.mp4` a `FINAL CLAUDE` | nada |

> Clave: mientras exista `av_nosubs` (prebase), **los subtítulos se re-queman al instante**. Por eso NO se borra.

---

## Estado por video (tanda actual)

| Video | Guion | Pipeline | Config | VO | Música | B-roll | Trans/SFX |
|---|---|---|---|---|---|---|---|
| z5 | G5 unboxing | ugc-broll-ad | `storyboard.json` | ElevenLabs Lionel | Corporate VP (vol .731) | 10 clips (es todo b-roll) | crossfade+whoosh · **hook ESTÁTICO** |
| z3 | G3 suegra | ugc-aroll-ad (animated) | `job.json` | avatar (lipsync) | Cofee & Vinyl | 4 inserts | flash+whoosh |
| z6 | G6 confesional | ugc-aroll-ad | `job.json` | avatar | Background Inspiration | 1 insert | flash+whoosh |
| z7 | G7 vs app | ugc-aroll-ad | `job.json` | avatar | Corporate VP | 3 inserts | flash+whoosh |
| z8 | G8 inmigrantes | ugc-aroll-ad | `job.json` | avatar | Summit Regrace | 2 inserts | flash+whoosh |
| z9 | G9 POV | custom `build_pov.py` | `build_pov.py` (BEATS+FIX inline) | ElevenLabs Franco | Corporate VP | 4 clips POV | flash+whoosh |

## Reglas de estilo vigentes (subtítulos)
- **Hook distinguido = SIN animación** (estático, sin scale-pop). Flag `hook_anim:true` en storyboard solo si se quisiera revertir.
- Cuerpo/CTA: estático, Poppins blanco + sombra, sentence-case, números en dígitos.
- Fix marca: Whisper oye "Zilvora" como *silbora/sálvora/Pof* → siempre corregir en `fixes`/`FIX`.

## Pendientes
- **G2, G4**: sin carpeta de video (faltan avatares/clips de cuerpo). B-roll ya listo en el banco (5 de G2, 1 de G4).
- Densidad b-roll baja en z6 (1) y z8 (2): subir renderizando más prompts.
- z9: 28 s (footage corto). Sumar 2-3 clips POV para llegar a +40 s.
