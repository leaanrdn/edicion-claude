# MENTRA — Formatos y Comunicadores

> Dos ejes que se combinan. **El comunicador es QUIÉN habla; el formato es CÓMO está armada la pieza.**
> Una pieza siempre es **comunicador × formato** (ej.: *UGC × unboxing*, *autoridad × educacional*).

---

## A · COMUNICADORES — quién habla

| comunicador | quién es | qué puede decir que otro no | qué NO puede decir |
|---|---|---|---|
| **UGC** | una persona común, un usuario | «me pasaba a mí», su experiencia, su rutina, su casa | explicar como experto, hablar «desde la marca» |
| **EGC** | el dueño o alguien que trabaja en la marca | el detrás de escena, por qué lo hacen sublingual, la corrección, «nosotros lo hacemos así» | «me despertaba a las tres» (no es el paciente) |
| **Autoridad** | un profesional — otorrino, **fonoaudióloga/o**, neuróloga, enfermera | el mecanismo, «lo que indico», el estudio, la lámina clínica | contar su testimonio personal del síntoma |

⛔ **El comunicador condiciona el guión.** Un cuerpo testimonial en primera persona («me pasaba a
mí») **sólo lo puede decir un UGC**: ni EGC ni autoridad, porque no vivieron el síntoma. Un cuerpo de
mecanismo lo puede decir cualquiera, pero **educacional / autoridad+póster / QA-autoridad exigen
autoridad**, y el registro «desde la marca» exige EGC.

⚠ **El brief de avatares da el avatar (A1–A12), no el comunicador.** El comunicador **lo elige quien
arma el doc**, variándolo dentro de la renovada — salvo A7 (doctora/fonoaudióloga) y A8
(fonoaudiólogo), que el pool reserva a **autoridad**.

---

## B · FORMATOS — cómo está armada la pieza

Todos son **talking-head en sentido amplio** (una persona a cámara) salvo los faceless. La familia
grande es **STORYTELLING**; adentro viven varios.

### Con cara a cámara

| formato | qué es | comunicador que admite | skill |
|---|---|---|---|
| **storytelling** *(antes «talking-head»)* | una voz a cámara de punta a punta, con b-roll de apoyo. La base del catálogo | cualquiera | `formato-talking-head` |
| **testimonial** | storytelling en primera persona: «mi caso» | **sólo UGC** | `formato-talking-head` |
| **educacional** | un profesional **explicando** un mecanismo, con recurso de apoyo | **sólo autoridad** | — |
| **qa-comentario single** | abre con un comentario/consulta real; el avatar lo lee y contesta, una sola voz | cualquiera | `formato-qa-comentario` |
| **qa-comentario dualcast** | el comentario lo dice una voz de afuera, textual; el avatar contesta; repregunta 1-2 veces más | cualquiera | `formato-qa-comentario` |
| **qa-dualcast** | voz de afuera pregunta (3-6 turnos), el de cuadro contesta | cualquiera | `formato-qa-dualcast` |
| **qa-autoridad** | el profesional se hace la pregunta y se la contesta él mismo (sin voz de afuera) | **sólo autoridad** | `formato-autoridad` |
| **unboxing** | «me llegó / lo que uso», la caja o el frasco en cuadro desde el frame cero | cualquiera | `formato-unboxing` |
| **autoridad + póster** | profesional a cámara con una lámina clínica detrás que argumenta sola | **sólo autoridad** | `formato-autoridad` |
| **avatar + pizarra** | la persona en cuadro y la pizarra a un costado, señalando | cualquiera (autoridad pega fuerte) | `formato-pizarra` |
| **EGC** | el dueño/empleado hablando como tal — la corrección, el detrás de escena | **sólo EGC** | `formato-egc` |
| **vox-pop** | tres personas distintas contestando a alguien fuera de cuadro | UGC | `formato-vox-pop` |
| **3 props** | tres objetos/frascos sobre la mesa como dispositivo (ej. checklist) | cualquiera | `formato-checklist` |
| **tier list** | tablero de filas S-A-B-C, cada ítem recibe su veredicto | cualquiera | `formato-tier-list` |

### Sin cara (faceless)

| formato | qué es | skill |
|---|---|---|
| **pizarra / pizarrón faceless** | una mano que señala y una voz que explica sobre pizarra | `formato-faceless` · `formato-pizarra` |
| **text-stack mudo** | texto que se acumula sin voz, con música | `formato-faceless` |

### Compuestos y de render

| formato | qué es | skill |
|---|---|---|
| **doctor-PIP** | presentador animado chiquito en la esquina + fondos que cambian por bloque (3D digital representation o **3D golden cinematic**) | `formato-doctor-pip` |
| **animado / 3D pixar** | render con personajes que hablan, no un esquema | `formato-animado` |
| **pantalla dividida (split)** | los primeros ~7 s partidos, después full — se compone en edición | `formato-pantalla-dividida` |

---

## C · LO QUE NO ES FORMATO (se confunde, y no lo es)

| no es formato | qué es | quién lo pone |
|---|---|---|
| **texto en pantalla** | recurso visual de **edición**, para cuando la pieza no tiene comentario ni split | **el editor (Claude Code)**, no el doc |
| **selfie / mirror selfie** | **posición de cámara** — cambia el prompt del avatar, no el formato | el prompt del avatar |
| **card de comentario** | overlay que acompaña a un formato de comentario | edición, sobre el bloque 1 |

---

## D · REPARTO DE B-ROLL POR FORMATO (referencia rápida)

- **3D digital** — ANATÓMICO (órgano desde afuera) e INMERSIVO (cámara adentro), 2+1 por pieza
- **3D cinematic golden** — penumbra, dorado sobre un solo elemento clave, cola fija idéntica en toda la pieza
- **PRODUCT** — sobre la foto real del frasco, sin `no text.`
- **OPERACIÓN UGC** — manos empaquetando, tiene que ser la operación real (EGC)
- **ACTING UGC** — el avatar haciendo algo, sin hablar

---

*Ejes: **comunicador × formato**. El hook define ángulo y formato; el comunicador se vería después,
variándolo dentro de la renovada. Detalle de cada formato, en su skill `formato-*`.*
