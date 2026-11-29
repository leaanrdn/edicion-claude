# -*- coding: utf-8 -*-
"""gate_prompts_flow.py — (01-11, HERRAMIENTA gate-prompts) gate DETERMINISTA del doc de prompts de Flow, ANTES del PDF.

0 tokens: sin Claude, sin Gemini/Gemma, sin red. Lee `Downloads/H<NN>-R<n>-PROMPTS-FLOW-HOOKS.md` (o cualquier .md con
bloques de prompt rotulados «Nanobanana …» = imagen / «Veo …» = video, el mismo rótulo que colorea `prompts_md_a_pdf.py`)
y frena (rc 1) lo que ya rompió 3 veces en docs entregados (30/31-10):

1. CÁMARA (reglas/PROMPTS-E-IMAGENES.md § «Push in.», NUNCA «Slow push-in»): ROJO si un prompt dice «Static camera»
   (cualquier mayúscula, también «static camera on tripod») o un «slow … push-in» («Slow push-in», «Very slow push-in»,
   «Slow camera push-in»). «Macro static shot.» está PERMITIDO. Apertura del Veo fuera de la lista («Push in.» ·
   «Handheld shot.» · «Handheld POV.» · «Tracking shot …» · «Macro static shot.»; 29-11, réplica = cámara medida de la
   ref: «Locked-off tripod shot.» · «Pan left/right.» · «Tilt up/down.» · «Pull back.») = AMARILLO.
2. IMAGEN = CUADRO 0 (misma regla § Imagen = CUADRO 0, 31-10): si el Veo hace una acción que CAMBIA UN ESTADO
   (cerrar/abrir, apagar/prender, ponerse/sacarse, sentarse/pararse/acostarse, llenar/vaciar, agarrar/apoyar, tender
   la cama, llevarse las manos a la cara, estirarse, despertarse, contraerse, vibrar…; léxico `CONCEPTOS`), la imagen
   Nanobanana del MISMO clip tiene que decir el estado INICIAL. ROJO si dice el FINAL («baúl cerrado») o ya HACE la
   acción («cierra el baúl»: Nanobanana dibuja el final y Veo la hace al revés — H66 R4). Si no dice ninguno → AMARILLO
   «DUDOSO» (no frena). Las dos cosas → AMARILLO. También ROJO si el que hace la acción no está en el cuadro 0
   (imagen «sin personas» y el Veo mueve pies/manos/una persona). Falso positivo → línea `CUADRO 0 DECLARADO: <motivo>`
   en la sección del clip.
3. ANALOGÍAS (FOUNDER «NADA DE ANALOGÍAS», PROMPTS-E-IMAGENES § CLIPS METÁFORA + scripts/sistema/2026-10-29-sin-
   analogias…json): ROJO si un prompt usa un objeto/lugar del léxico `ANALOGIAS` (campana, reloj, péndulo, bosque, nieve,
   panal, canilla, diana, tablero, ciudad, cable, olas, tormenta, tren, alarma…) y esa cosa NO está en la ORACIÓN del
   hook del clip (la línea `<p class="oracion">` que pone `oracion_por_clip.py`; si falta, se calcula de `_tomas.json`
   sin escribir nada; si no hay oración ni cita de la tabla → AMARILLO). Declarable por clip: `EXCEPCIÓN DECLARADA: <motivo>`.

Cómo se aparean imagen y video: cada `## <n.º> · adN · ESTILO · …` es un clip; dentro, el bloque ``` precedido por el
rótulo «Nanobanana Pro…» es la imagen y el precedido por «Veo 3.1 …» el video. Clip sin imagen propia («Nanobanana Pro:
NO hace falta, se usa la imagen del n.º 13», «(misma imagen del n.º 6)») → se usa la imagen de ese n.º.

Salida: una línea por hallazgo «NIVEL n.º clip · regla · texto que la rompe · arreglo». rc 0 = sin rojos (amarillos
listados) · rc 1 = ROJO · rc 2 = no se pudo leer.
Uso:  python scripts/verificar/gate_prompts_flow.py <doc.md> [<doc2.md> …] [--json] [--sin-amarillos] [--debug]
Lo corre solo `scripts/pdf/prompts_md_a_pdf.py` antes de renderizar (rojo = no hay PDF).
"""
import argparse
import html as _html
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
ROJO, AMARILLO = "ROJO", "AMARILLO"


# ───────────────────────────── normalización (minúsculas, sin tildes, MISMO largo → los índices sirven) ──────────
def norm(s):
    return "".join(unicodedata.normalize("NFD", c)[0].lower()[:1] or " " for c in s)


def _rx(p):
    return re.compile(p, re.I)


# ───────────────────────────── 1. cámara ─────────────────────────────
RX_STATIC = _rx(r"\bstatic\s+camera\b")
RX_SLOW_PUSH = _rx(r"\bslow(ly)?\b[^.\n]{0,30}?\bpush(es|ing)?[\s-]*in\b|\bpush(es|ing)?[\s-]*in\b[^.\n]{0,15}?\bslow(ly)?\b")
# lista de reglas/PROMPTS-E-IMAGENES.md (29/31-10). «Handheld selfie.» NO está en la lista → AMARILLO (no frena)
# 29-11 (Leandro): RÉPLICA = la apertura copia la cámara MEDIDA de la ref (scripts/analisis/camara_plano.py, `camara.veo`)
# → «Locked-off tripod shot.» (ref estática) · «Pan left/right.» · «Tilt up/down.» · «Pull back.» también valen
APERTURAS = _rx(r"^\s*(push in\.|handheld shot\.|handheld pov\.|macro static shot\.|tracking shot\b|locked-off tripod shot\.|"
                r"pan (left|right)\.|tilt (up|down)\.|pull back\.)")


# ───────────────────────────── 2. cuadro 0: léxico de cambios de estado ─────────────────────────────
# Cada concepto: `video` = el verbo en el prompt de Veo (inglés; algo de español) · `ini` = la imagen dice el estado
# ANTES · `fin` = la imagen dice el estado DESPUÉS · `acc` = la imagen ya HACE la acción. Todo SIN tildes (se compara
# contra `norm()`). Orden = prioridad: si dos conceptos agarran el mismo pedazo del Veo, gana el de más arriba.
_OBJ_LUZ = r"(light|lights|lamp|lamps|bedside lamp|tv|television|radio|screen|phone|bulb|bulbs|stove|fan|alarm|windows?)"
_PRENDAS = r"(anteojos|lentes|gafas|gorro|gorra|campera|saco|abrigo|bufanda|zapatos|zapatillas|pantuflas|auriculares|tapones|reloj)"
CONCEPTOS = [
    dict(id="cerrar_ojos", nombre="cerrar los ojos",
         video=r"\b(clos(e|es|ing)|shut(s|ting)?|squeez(e|es|ing))\s+(his|her|their|the|both)?\s*eyes\b|\beyes\s+(close|shut)\b",
         ini=r"ojos abiertos|eyes (wide )?open|con los ojos abiertos",
         fin=r"ojos cerrados|eyes (closed|shut)|con los ojos cerrados",
         acc=r"\bcierra (los|sus) ojos|\baprieta los ojos|\bcerrando los ojos|\bcloses (his|her) eyes",
         arreglo="«ojos abiertos» (y lo que mira) en la imagen"),
    dict(id="abrir_ojos", nombre="despertarse / abrir los ojos",
         video=r"\bopen(s|ing)?\s+(his|her|their|both)\s+eyes\b|\bwak(e|es|ing)\s+up\b|\bawakens?\b",
         ini=r"\bdormid[oa]s?\b|\bdurmiendo\b|\basleep\b|\bsleeping\b|ojos cerrados|eyes closed|\bdormita|\bduerme\b",
         fin=r"\bdespiert[oa]s?\b|\bawake\b|ojos abiertos|eyes open",
         acc=r"\bse despierta|\babre los ojos|\bdespertandose|\bse despereza|\bwakes up|\bopens (his|her) eyes",
         arreglo="«dormido, ojos cerrados» en la imagen"),
    dict(id="manos_a_la_cara", nombre="llevarse las manos a la cara/cabeza/sien",
         video=(r"\b(lift|lifts|raise|raises|bring|brings|put|puts|press|presses|cup|cups|place|places)\s+((both|his|her|their|a|one|two)\s+)*"
                r"(hands?|fingers?|palms?)\s+(up\s+)?(to|on|against)\s+(his|her|their)\s+(head|face|ears?|temples?|forehead|mouth)\b"
                r"|\brub(s|bing)?\s+(his|her|their)\s+(face|eyes|tired eyes|temples?|forehead|neck)\b"
                r"|\bpress(es|ing)?\s+(his|her|their)\s+(temples?|forehead)\b|\bmassag(e|es|ing)\s+(his|her)\s+(temples?|forehead|neck)\b"
                r"|\bcover(s|ing)?\s+(his|her|their)\s+(face|ears?|eyes)\b|\bholds?\s+(his|her)\s+head\b"),
         ini=(r"manos (apoyadas|quietas|abajo|al costado|sobre (las|sus) (rodillas|piernas)|en (las|sus) (rodillas|piernas|regazo))"
              r"|brazos (abajo|al costado|cruzados)|hands (on (his|her) (knees|lap)|at (his|her) sides|resting)"),
         fin=r"manos (en|sobre) (la|su) (cara|cabeza|frente|sien|oreja)|hands on (his|her) (face|head|ears?|temples?)|se tapa (la cara|los oidos|las orejas)",
         acc=(r"\bse (frota|toca|tapa|agarra|aprieta|masajea|refriega|sostiene) (la|las|los|el|su|sus) (\w+ ){0,2}?(cara|cabeza|sien|sienes|frente|oreja|orejas|oido|oidos|ojos|cuello)"
              r"|\bse lleva (las|sus|ambas|las dos|una|la) ?(\w+ )?manos?|\bse frota\b|\brubs (his|her) (face|eyes)"),
         arreglo="las manos ANTES de subir («manos apoyadas en las rodillas»)"),
    dict(id="estirarse", nombre="levantar los brazos / estirarse",
         video=(r"\bstretch(es|ing)?\s+((his|her|their|both)\s+)?arms\b|\bstretches\s+(up|out)\b(?!\s+on)"
                r"|\b(raise|raises|raising|lift|lifts|lifting)\s+(his|her|their|both|one)\s+(arms?|hands?)\b"),
         ini=r"brazos (abajo|al costado|a los costados|caidos)|mano(s)? (abajo|apoyadas?|sobre (la|su|el|sus))|arms (down|at (his|her) sides)",
         fin=r"brazos (arriba|en alto|estirados)|mano(s)? (en alto|levantadas?|arriba)|arms (raised|up)|hand raised",
         acc=(r"\blevanta (la|las|los|el|su|sus|ambos|los dos|una) (mano|manos|brazo|brazos)|\bse estira\b|\bestirandose|"
              r"\bestira los brazos|\bhace estiramientos|\bse despereza|\bstretches"),
         arreglo="«brazos abajo, a punto de estirarse» en la imagen"),
    dict(id="tender_cama", nombre="tender la cama",
         video=(r"\bmak(e|es|ing)\s+the\s+bed\b|\bsmooth(s|ing)?\s+(out\s+)?(the\s+)?(duvet|sheets?|blanket|bedspread|covers|comforter)\b"
                r"|\bstraighten(s|ing)?\s+the\s+(duvet|sheets?|blanket|covers)\b"),
         ini=r"\bdeshech[oa]\b|\brevuelt[oa]s?\b|\barrugad[oa]s?\b|\bunmade\b|\bmessy\b|\brumpled\b",
         fin=r"cama (hecha|tendida|prolija)|acolchado (liso|estirado)|made bed|neatly made",
         acc=r"\btiende la cama|\bhace la cama|\bestira el acolchado|\bestira las sabanas|\btendiendo la cama|\bmaking the bed",
         arreglo="«cama deshecha, acolchado arrugado» en la imagen"),
    dict(id="llave", nombre="cerrar con llave",
         video=r"\b(to\s+)?lock(s|ing)?\b(?!\s+of)|\bturn(s|ing)?\s+the\s+key\b",
         ini=r"llave puesta|llave en la cerradura|mano en la llave|key in the lock|\bunlocked\b",
         fin=r"cerrad[oa] con llave|\blocked\b|llave echada",
         acc=r"\bcierra con llave|\bechando la llave|\becha la llave|\bgira la llave|\blocks the",
         arreglo="«la llave puesta en la cerradura, todavía sin girar»"),
    dict(id="apagar", nombre="apagar (luz, velador, tele, radio…)",
         video=(r"\b(switch|turn|flick|flip|shut|click)(e?s|ing|ed)?\s+off\s+(the\s+|his\s+|her\s+)?(\w+\s+)?" + _OBJ_LUZ + r"\b"
                r"|\b(switch|turn|flick)(e?s|ing|ed)?\s+(the\s+|his\s+|her\s+)?(\w+\s+)?" + _OBJ_LUZ + r"\s+off\b"
                r"|\b(light|lights|lamp|glow|screen|windows?|bulb)\s+(\w+\s+)?(goes|go|went|switch\w*|turn\w*|flick\w*)\s+(out|off|dark)\b"
                r"|\bflips?\s+the\s+(light\s+)?switch\b|\bblows?\s+out\b"),
         ini=r"\bencendid[oa]s?\b|\bprendid[oa]s?\b|luz prendida|lights? on|switched on|turned on|\bglowing\b|\bbrilla(n|ndo)?\b",
         fin=r"\bapagad[oa]s?\b|\ba oscuras\b|en la oscuridad|switched off|turned off|lights? off",
         acc=r"\bapaga(n|ndo)?\b|\bbaja la (llave|perilla)|\bswitches off|\bturns off",
         arreglo="«la luz todavía prendida» (velador encendido) en la imagen"),
    dict(id="prender", nombre="prender (luz, velador, tele, vela…)",
         video=(r"\b(switch|turn|flick|flip|click)(e?s|ing|ed)?\s+on\s+(the\s+|his\s+|her\s+)?(\w+\s+)?" + _OBJ_LUZ + r"\b"
                r"|\b(switch|turn|flick)(e?s|ing|ed)?\s+(the\s+|his\s+|her\s+)?(\w+\s+)?" + _OBJ_LUZ + r"\s+on\b"
                r"|\b(light|lights|lamp|lamps|screen|windows?|bulbs?)\s+(\w+\s+){0,2}(turn|turns|come|comes|switch|switches|flick\w*)\s+on\b"
                r"|\blights?\s+up\b|\blight(s|ing)?\s+(a|the|his|her)\s+(candle|match|stove|fire|cigarette|burner)\b"),
         ini=(r"\bapagad[oa]s?\b|\ba oscuras\b|oscuridad|(living|cuarto|habitacion|dormitorio|sala|casa|cocina|pieza) (a oscuras|oscur[oa])"
              r"|lights? off|switched off|turned off|sin luz|\bpenumbra\b"),
         fin=r"\bencendid[oa]s?\b|\bprendid[oa]s?\b|lights? on|\blit up\b|\biluminad[oa]s?\b",
         acc=r"\bprende(n)?\b|\benciende(n)?\b|\bse encienden?\b|\bturns on|\bswitches on",
         arreglo="«apagado / a oscuras» en la imagen"),
    dict(id="ponerse", nombre="ponerse (anteojos, gorro, campera…)",
         video=r"\bput(s|ting)?\s+on\b|\bslips?\s+(\w+\s+){0,3}on\b(?!\s+the\s+(floor|ground))",
         ini=r"en la mano|sobre la mesa|\bsin (los |las |el |la |sus )?" + _PRENDAS + r"|\bholding\b|in (his|her) hand",
         fin=_PRENDAS + r" (\w+ ){0,3}?puest[oa]s?\b|\bcon (\w+ ){0,4}puest[oa]s?\b|\bwearing\b",
         acc=r"\bse (pone|coloca)\b|\bponiendose\b|\bponerse\b|\bponersel|\bputs on",
         arreglo="«con los anteojos en la mano, todavía sin ponérselos»"),
    dict(id="sacarse", nombre="sacarse (anteojos, pantuflas, gorro…)",
         video=(r"\btak(e|es|ing)\s+off\b|\bremov(e|es|ing)\s+(his|her|the)\s+(glasses|reading glasses|hat|cap|jacket|coat|shoes|slippers|headphones|scarf)"
                r"|\bslid(e|es|ing)\s+(\w+\s+){0,2}out\s+of\s+(the\s+|his\s+|her\s+)?(slippers|shoes|sandals)\b|\bkicks?\s+off\b"),
         ini=r"\bpuest[oa]s\b|\bcon (\w+ ){0,2}" + _PRENDAS + r"\b|pies con|\bwearing\b|\bcalzad[oa]s?\b",
         fin=r"\bdescalz[oa]s?\b|\bbarefoot\b|pantuflas (solas|vacias)|\bsin (los |las )?" + _PRENDAS,
         acc=r"\bse (saca|quita)\b|\bsacandose\b|\btakes off",
         arreglo="«con las pantuflas / los anteojos PUESTOS» en la imagen"),
    dict(id="sentarse", nombre="sentarse",
         video=r"\bsits?\s+(down|up)\b|\bsitting\s+(down|up)\b|\bsat\s+(down|up)\b|\btakes?\s+a\s+seat\b",
         ini=r"\bde pie\b|\bparad[oa]s?\b|\bstanding\b|\bcamina(ndo)?\b|\bwalking\b|\bacostad[oa]s?\b|\blying\b|boca arriba",
         fin=r"\bsentad[oa]s?\b|\bsitting\b|\bseated\b",
         acc=r"\bse sienta\b|\bsentandose\b|\bsits down",
         arreglo="«de pie / acostado» en la imagen (antes de sentarse)"),
    dict(id="pararse", nombre="pararse / levantarse",
         video=r"\bstands?\s+up\b|\bstanding\s+up\b|\bgets?\s+up\b|\bgetting\s+up\b|\brises?\s+(from|to\s+(his|her)\s+feet)\b|\bgets?\s+out\s+of\s+(bed|the\s+(chair|bed|armchair|sofa))\b",
         ini=r"\bsentad[oa]s?\b|\bacostad[oa]s?\b|\bsitting\b|\blying\b|\bseated\b",
         fin=r"\bde pie\b|\bparad[oa]s?\b|\bstanding\b",
         acc=r"\bse para\b|\bse levanta\b|\blevantandose\b|\bstands up|\bgets up",
         arreglo="«sentado / acostado» en la imagen (antes de pararse)"),
    dict(id="acostarse", nombre="acostarse / recostarse",
         video=(r"\bli(e|es)\s+(down|back)\b|\blying\s+(down|back)\b|\blays?\s+(down|back)\b|\blay(s|ing)?\s+(his|her)\s+head\s+(down|on)\b"
                r"|\bgets?\s+(into|in)\s+bed\b|\b(disappears?|slips?|slides?)\s+under\s+the\s+(blanket|covers|sheets?|duvet)\b"),
         ini=r"\bsentad[oa]s?\b|\bde pie\b|\bparad[oa]s?\b|\bsitting\b|\bstanding\b",
         fin=r"\bacostad[oa]s?\b|\brecostad[oa]s?\b|\btumbad[oa]s?\b|\blying\b|\bboca arriba\b|bajo la (colcha|manta|frazada|sabana)",
         acc=r"\bse acuesta\b|\bacostandose\b|\bse recuesta\b|\blies down",
         arreglo="«sentado en la cama» en la imagen (antes de acostarse)"),
    dict(id="agarrar", nombre="agarrar / levantar un objeto",
         video=(r"\bpick(s|ing)?\s+up\b|\bpicks?\s+(a|the|one)\b|\bgrab(s|bing)?\b|\breach(es|ing)?\s+for\s+(the|a|his|her)\s+\w+\s+and\b"
                r"|\blift(s|ing)?\s+(the|a|his|her)\s+(phone|cell ?phone|bottle|dropper|glass|cup|mug|remote|book|menu)\b"),
         ini=r"estira la mano (hacia|al|a la)|\breaching (for|toward)|\bsobre la (mesa|mesada|mesa de luz|cama)\b|\bon the (table|nightstand|counter)\b",
         fin=r"\ben (la|su|sus) manos?\b|\bsostiene\b|\bsosteniendo\b|\bholding\b|\bagarrad[oa]\b",
         acc=r"\bagarra(ndo)?\b|\btoma (el|la|un|una)\b|\belige (el|la|un|una) \w+ con la mano|\blevanta (el|la|un|una) (?!mano|brazo)\w+|\bpicks up|\bgrabs",
         arreglo="«estira la mano hacia …» (el objeto todavía apoyado)"),
    dict(id="apoyar", nombre="apoyar / dejar / bajar un objeto",
         video=(r"\bsets?\s+(\w+\s+){0,3}down\b|\bputs?\s+(\w+\s+){0,3}down\b|\bplaces?\s+(\w+\s+){0,4}(on|onto|next\s+to|beside)\b"
                r"|\blower(s|ing)?\s+(the|his|her)\s+(menu|book|phone|newspaper|glass|cup|bottle)\b"),
         ini=r"\bsostiene\b|\bsosteniendo\b|\bholding\b|\ben el aire\b|\ben la mano\b|in (his|her) hand|\ba unos centimetros\b|frente a (ella|el)\b",
         fin=r"\bapoyad[oa] (en|sobre) (la|su) mesa|\bsobre la mesa\b|\ben (la|su) mesa de luz\b|\bresting on\b|\bon the (table|nightstand)\b",
         acc=r"\bapoya (el|la|un|una|su)\b|\bdeja (el|la|un|una|su)\b|\bapoyando\b|\bbaja la (carta|revista|taza)\b|\bsets down|\bputs down",
         arreglo="«sostiene … en el aire» (todavía sin apoyarlo)"),
    dict(id="guardar", nombre="guardar",
         video=r"\bput(s|ting)?\s+(\w+\s+){0,3}away\b|\bput(s|ting)?\s+(it|the\s+\w+)\s+(back\s+)?(in|into)\s+(the|his|her)\s+(pocket|bag|drawer|purse|box)\b",
         ini=r"\ben la mano\b|\bsostiene\b|\bholding\b|in (his|her) hand",
         fin=r"\bguardad[oa]s?\b|\ben el bolsillo\b|\ben la cartera\b|\ben el cajon\b|in (his|her) pocket",
         acc=r"\bguarda\b|\bguardando\b|\bputs away",
         arreglo="«con … en la mano» en la imagen"),
    dict(id="sacar", nombre="sacar (de un bolsillo, cajón…)",
         video=r"\btak(e|es|ing)\s+(\w+\s+){0,3}out(\s+of)?\b|\bpull(s|ing)?\s+(\w+\s+){0,3}out\s+of\b",
         ini=r"\bguardad[oa]s?\b|\ben el bolsillo\b|\ben la cartera\b|\ben el cajon\b|in (his|her) (pocket|bag)",
         fin=r"\ben la mano\b|\bsostiene\b|\bholding\b|in (his|her) hand",
         acc=r"\bsaca\b|\bsacando\b|\btakes out",
         arreglo="«… todavía guardado» en la imagen"),
    dict(id="cerrar", nombre="cerrar (baúl, puerta, tapa…)",
         video=r"\b(clos(e|es|ing)|shut(s|ting)?|slam(s|ming)?)\b(?!\s+(his|her|their|the|both)?\s*eyes)(?!\s+up)",
         ini=r"\babiert[oa]s?\b|\bopen(ed)?\b|de par en par|mano en la tapa|hand on the lid",
         fin=r"\bcerrad[oa]s?\b(?! con llave)|\bclosed\b|\bshut\b",
         acc=r"\bcierra(n|ndo)?\b(?! con llave)(?! los ojos)|\bcerrando\b(?! los ojos)|\bcloses\b|\bshuts\b|\bslams\b",
         arreglo="«… bien ABIERTO, la mano en la tapa» (H66 R4: «trunk wide open, his hand on the lid»)"),
    dict(id="abrir", nombre="abrir (puerta, baúl, frasco, cortina…)",
         video=r"\bopen(s|ing)\b(?!\s+(his|her|their|both)\s+eyes)|\bopen\s+(the|a|his|her)\b(?!\s+eyes)|\bunlock(s|ing)?\b|\bunscrews?\b",
         ini=r"\bcerrad[oa]s?\b|\bclosed\b|\bshut\b|\btapad[oa]\b",
         fin=r"\babiert[oa]s?\b|\bopen(ed)?\b|\bdestapad[oa]\b",
         acc=r"\babre\b|\babriendo\b|\bdestapa\b|\bopens\b",
         arreglo="«… cerrado / todavía sin abrir» en la imagen (manos juntas, puerta cerrada, frasco tapado)"),
    dict(id="tapar", nombre="tapar / cubrir",
         video=r"\bcover(s|ing)\s+(the|a|it|his|her)\b(?!\s+(face|ears?|eyes))|\bpull(s|ing)?\s+(the\s+)?(blanket|sheet|duvet|covers)\s+(up\s+)?over\b",
         ini=r"\bdestapad[oa]s?\b|\buncovered\b|\bsin tapar\b|\bdescubiert[oa]\b",
         fin=r"\btapad[oa]s?\b|\bcubiert[oa]s?\b|\bcovered\b|\bbajo la (manta|colcha|frazada|sabana)\b",
         acc=r"\bse tapa\b|\btapa (la|el|su)\b|\bcubre\b|\bcovers\b",
         arreglo="«destapado» en la imagen"),
    dict(id="llenar", nombre="llenar / servir / cebar",
         video=r"\bfill(s|ing)?\b|\bpour(s|ing)?\s+(\w+\s+){0,4}into\b|\brefills?\b",
         ini=r"\bvaci[oa]s?\b|\bempty\b|\bsin (agua|liquido)\b|termo en la mano|a punto de cebar",
         fin=r"\bllen[oa]s?\b|\bfull\b|\bfilled\b|\brebalsa",
         acc=r"\bllena(n|ndo)?\b|\bfills\b|\bsirve\b|\bceba\b|\bcebando\b|\bpours\b",
         arreglo="el ANTES de llenarse en la imagen («vacío», «todavía no llega a…»; mate: «con el termo en la mano, a punto de cebar»)"),
    dict(id="vaciar", nombre="vaciar",
         video=r"\bempt(y|ies|ying)\s+(out|the|his|her)\b|\bempties\b|\bdrains?\b|\bdrinks?\s+(it\s+)?(all|up)\b|\bpours?\s+(\w+\s+){0,3}out\b",
         ini=r"\bllen[oa]s?\b|\bfull\b",
         fin=r"\bvaci[oa]s?\b|\bempty\b|\bsec[oa]s?\b",
         acc=r"\bse vacia(n)?\b|\bvaciando\b|\bvacia\b|\bempties\b|\bdrains\b",
         arreglo="«lleno» en la imagen (antes de vaciarse)"),
    dict(id="doblar", nombre="doblar / desplegar",
         video=r"\b(un)?fold(s|ing)?\b",
         ini=r"\bextendid[oa]s?\b|\bdoblad[oa]s?\b|\bunfolded\b|\bfolded\b",
         fin=r"\bdesdoblad|\bdesplegad|\bextendid",
         acc=r"\bdobla\b|\bdoblando\b|\bdespliega\b|\bdesdobla\b|\bfolds\b",
         arreglo="el estado ANTES (extendido / doblado) en la imagen"),
    dict(id="contraer", nombre="contraerse / tensarse",
         video=r"\bclench(es|ing)?\b|\bcontract(s|ing)?\b|\btighten(s|ing)?\b|\bspasms?\b|\btenses?\s+up\b",
         ini=r"\ben reposo\b|\brelajad[oa]s?\b|\brelaxed\b|\bat rest\b|\bsuelt[oa]s?\b|\bquiet[oa]s?\b",
         fin=r"\bcontraid[oa]s?\b|\btens[oa]s?\b|\bapretad[oa]s?\b|\bclenched\b|\bcontracted\b",
         acc=r"\bse contrae(n)?\b|\bse tensa(n)?\b|\baprieta (los|la|el)\b|\bclenches\b",
         arreglo="«en reposo / relajado» en la imagen"),
    dict(id="vibrar", nombre="empezar a vibrar / temblar",
         video=r"\bvibrat(e|es|ing)\b|\btrembl(e|es|ing)\b|\bquiver(s|ing)?\b|\bshak(e|es|ing)\b(?!\s+(his|her|their)\s+head)",
         ini=r"\ben reposo\b|\bquiet[oa]s?\b|\binmovil(es)?\b|\bat rest\b",
         fin=r"\bvibra(n|ndo)?\b|\btiembla(n|ndo)?\b|\btemblor\b|\bvibrating\b|\btrembling\b|\bshaking\b",
         acc=r"\bvibra(n|ndo)?\b|\btiembla(n|ndo)?\b|\b(empieza|empiezan|comienza|comienzan) a (temblar|vibrar)\b",
         arreglo="«en reposo, quietos» en la imagen"),
    dict(id="color", nombre="cambiar de color (pierde el color, se pone gris/pálido)",
         video=r"\bturn(s|ing)?\s+(gray|grey|pale|white|dull)\b|\bfad(e|es|ing)\s+to\s+(gray|grey)\b|\blos(e|es|ing)\s+(its|their)\s+colou?r\b|\b(go|goes|going)\s+pale\b",
         ini=r"\brojo?s?\b|\broja?s?\b|\bbrillantes?\b|\bvivos?\b|\bsaturad|\bdorad[oa]s?\b|\b(red|bright)\b",
         # «fondo gris carbón» / «luz gris» describen el fondo, no al que cambia (H68 R2 n.º 3)
         fin=r"(?<!fondo )(?<!luz )\bgris(es)?\b(?! carbon)|\bpalid[oa]s?\b|\bdescolorid|\bsin color\b|(?<!background )\bgr[ae]y\b|\bpale\b",
         acc=r"\bse (vuelve|pone|vuelven|ponen) (gris|palid)|\bpierde(n)? (el )?color\b|\bqueda(n)? gris",
         arreglo="el color ANTES («rojo intenso») en la imagen"),
]
for _c in CONCEPTOS:
    for _k in ("video", "ini", "fin", "acc"):
        _c[_k + "_rx"] = _rx(_c[_k])

# marcas genéricas de «la imagen describe el ANTES» (las usan los docs corregidos: «todavía sin anillos», «a punto de»)
RX_INI_GENERICO = _rx(r"\btodavia\b|\baun\b|\ba punto de\b|\besta por\b|\bnot yet\b|\babout to\b")
# negación / anticipación delante de una palabra de FIN o ACCIÓN → no cuenta («no se toca la oreja», «sin ponérselos»)
RX_NEGADO = _rx(r"(\bno|\bsin|\bni|\bnunca|\btodavia sin|\baun sin|\ba punto de|\bantes de|\besta por|\bnot|\bwithout|\babout to|\bbefore)\s+((?:\w+\s+){0,2})$")
# estado PARCIAL delante de una palabra de FIN («algunas encendidas» y el video «light up one after another»: H67 R2
# n.º 11) → es el arranque de un cambio gradual, cuenta como estado inicial
RX_PARCIAL = _rx(r"(\balgun[oa]s|\bunas pocas|\bunos pocos|\bpocas|\bpocos|\bla mitad|\bsome|\ba few|\bonly a few)\s+((?:\w+\s+){0,2})$")
# acción CONTINUA (ya venía pasando): «keep flickering», «continues to vibrate» → no es cambio de estado
RX_CONTINUO = _rx(r"(\bkeeps?|\bkeep on|\bcontinues? to|\bcontinue|\bstill|\bstays?)\s+((?:\w+\s+){0,1})$")
# el que hace la acción no está en el cuadro 0
RX_SIN_PERSONAS = _rx(r"\bsin (personas|gente|nadie)\b|\bno people\b|\bnobody\b|\bempty of people\b|\bvaci[oa] de gente\b")
RX_SUJETO_VIDEO = _rx(r"\b(man|woman|person|people|hand|hands|feet|foot|fingers?|couple|family|boy|girl|kid|child|doctor|he|she)\b")
RX_DECL_CUADRO0 = _rx(r"^\s*\**\s*cuadro 0 declarado\s*:")


def _afirmados(rx, txt):
    """matches de `rx` en `txt` (normalizado) que NO están negados/anticipados."""
    out = []
    for m in rx.finditer(txt):
        if RX_NEGADO.search(txt[max(0, m.start() - 40):m.start()]):
            continue
        out.append(m)
    return out


def disparos_video(vn):
    """[(pos, concepto, match)] de los cambios de estado del prompt de video (normalizado), sin solapes, en orden."""
    cand = []
    for prio, c in enumerate(CONCEPTOS):
        for m in c["video_rx"].finditer(vn):
            if RX_CONTINUO.search(vn[max(0, m.start() - 25):m.start()]):
                continue
            cand.append((m.start(), m.end(), prio, c, m))
            break
    cand.sort(key=lambda t: (t[2], t[0]))   # prioridad primero: el específico se queda con su pedazo
    tomados, out = [], []
    for a, b, _p, c, m in cand:
        if any(a < y and x < b for x, y in tomados):
            continue
        tomados.append((a, b))
        out.append((a, c, m))
    out.sort(key=lambda t: t[0])
    return out


# ───────────────────────────── 3. analogías ─────────────────────────────
# Cada entrada = UN objeto/lugar con sus sinónimos ES/EN (sin tildes). Si CUALQUIER forma está en la oración del hook,
# el objeto se nombra → literal → no frena. Fuentes: Leandro 18-10 (sobres, vela, hilo de metal, arena, terciopelo,
# diana, canilla, planta con flechas, banquito, tablero del auto), 29-10 (campana, panal, alarma, cable con pulso,
# ciudad que se apaga, semáforo, pava, diapasón, vidrio empañado, caño con humedad) y H67 R2 ad5 (reloj de péndulo,
# bosque nevado) + criterio (tormenta, olas, tren, volcán, engranajes, batería…).
ANALOGIAS = [
    ("campana", r"\bcampanas?\b|\bcampanadas?\b|\bbells?\b"),
    ("reloj / péndulo", r"\breloj(es)?\b|\bpendulos?\b|\bpendulum\b|(?<!o')\bclocks?\b|\bclockwork\b|\btic.?tac\b"),
    ("reloj de arena", r"reloj de arena|\bhourglass\b|\barena\b|\bsand\b"),
    ("bosque / árboles", r"\bbosques?\b|\bforests?\b|\bpinos?\b|\bpine trees?\b|\bwoods\b|\bselva\b|\bjungle\b"),
    ("nieve", r"\bnieve\b|\bnevad[oa]s?\b|\bnevando\b|\bsnow\w*\b|\bcopos?\b"),
    ("panal / abejas", r"\bpanal(es)?\b|\babejas?\b|\bbees?\b|\bbeehive\b|\bhoneycomb\b|\bhive\b|\benjambre\b|\bswarm\b"),
    ("canilla / goteo", r"\bcanillas?\b|\bgrifos?\b|\bfaucets?\b|\bdrip(ping)? tap\b|\bcano(s)? con humedad\b|\bcanos?\b|\bcaneria\b|\bpipes?\b"),
    ("diana / blanco", r"\bdianas?\b|\bdartboard\b|\bbullseye\b|\btargets?\b"),
    ("banquito", r"\bbanquito\b|three.legged stool"),
    ("tablero", r"\btablero\b|\bdashboard\b|\bcontrol panel\b"),
    ("planta con flechas", r"planta[^.]{0,40}flechas?|plant[^.]{0,40}arrows?"),
    # las OLAS como imagen (onda de sonido = ola); «frente al mar» / «seafront» = lugar donde camina una persona → no
    # (H68 R2 n.º 10, pareja en la rambla)
    ("olas", r"\bolas?\b|\boleaje\b|\bocean waves?\b|\bwaves? crash\w*|\bcrashing waves?\b|\bsea waves?\b|\bmarea\b|\btides?\b"),
    ("tormenta / rayo", r"\btormentas?\b|\bstorms?\b|\bthunder\w*\b|\btruenos?\b|\blightning\b|\brelampag\w*\b"),
    ("tren", r"\btren(es)?\b|\btrains?\b|\blocomotora\b|\brailway\b"),
    ("alarma", r"\balarmas?\b|\balarms?\b|\bsirenas?\b|\bsirens?\b"),
    ("semáforo", r"\bsemaforos?\b|\btraffic lights?\b"),
    ("pava / tetera", r"\bpava\b|\bteteras?\b|\bkettles?\b"),
    ("diapasón", r"\bdiapason\b|\btuning fork\b"),
    ("vidrio empañado", r"vidrio empanado|ventana empanada|\bempanad[oa]\b|fogged|foggy (glass|window)"),
    ("cable / pulso de luz", r"\bcables?\b|\bpulso de luz\b|\bglowing pulse\b"),
    ("lamparita", r"\blamparitas?\b|\bbombitas?\b|\blight ?bulbs?\b|\bbulbs?\b"),
    ("ciudad", r"\bciudad(es)?\b|\bcity\b|\bcities\b|\bskyline\b|\brascacielos\b"),
    # «sobres» de Leandro = la PILA de sobres como imagen; un sobre con hojas que se abre es literal (H68 R3 n.º 11)
    ("sobres", r"\bsobres\b|\benvelopes\b"),
    # la vela como METÁFORA = «la vela que se apaga»; la vela de escenografía («luz de vela», «junto a la vela», torta de
    # cumpleaños) es literal (H68 R2 n.º 8, H68 R3 n.º 3-6)
    ("vela que se apaga", r"\bvelas? que se (apaga|apagan|consume|consumen|extingue)|\bse (apaga|apagan|consume) (la|las|una) velas?"
                          r"|\bcandles? (flame )?(goes|go|going|went|burns|burning|dies|dying|flickers) (out|down)\b"
                          r"|\bcandle (flame )?(dies|fades)\b"),
    ("hilo de metal", r"hilo de metal|metal wire|alambre"),
    ("estática / interferencia", r"\bestatica\b|\btv static\b|\bstatic noise\b|\binterferencia\b"),
    ("terciopelo", r"\bterciopelo\b|\bvelvet\b"),
    ("volcán / terremoto", r"\bvolcan(es)?\b|\bvolcano\w*\b|\bterremoto\b|\bearthquake\b|\blava\b"),
    ("engranajes / máquina", r"\bengranajes?\b|\bgears?\b|\bcogs?\b|\bmaquinaria\b"),
    ("batería", r"\bbaterias?\b|\bbattery\b|\bbatteries\b"),   # «pila» NO: «una pila de cajitas» (H68 R3 n.º 14)
    ("globo", r"\bglobos?\b(?! ocular)|\bballoons?\b"),
    ("montaña rusa", r"montana rusa|roller ?coaster"),
    ("laberinto", r"\blaberinto\b|\bmaze\b|\blabyrinth\b"),
    ("candado", r"\bcandados?\b|\bpadlocks?\b"),
    ("muro / pared de ladrillos", r"\bmuro\b|pared de ladrillos?|brick wall"),
    ("faro", r"\bfaro\b|\blighthouse\b"),
    ("títere / marioneta", r"\btiteres?\b|\bmarionetas?\b|\bpuppets?\b"),
]
ANALOGIAS_RX = [(n, _rx(p)) for n, p in ANALOGIAS]
RX_DECL_ANALOGIA = _rx(r"^\s*\**\s*excepcion declarada\s*:")


# ───────────────────────────── lectura del doc ─────────────────────────────
RX_TITULO = re.compile(r"^##\s+(.*)$")
RX_ID = re.compile(r"^([\w.]+)\s*·")
RX_ORACION = re.compile(r'^<p class="oracion">(.*)</p>\s*$')
RX_REF_IMG = re.compile(r"(?:imagen|MISMA)\s+del\s+(?:n\.?\s*º?|BLOQUE|bloque)\s*(\w+)", re.I)
RX_FILA = re.compile(r"^\|\s*(\w+)\s*\|\s*(ad\d)\s*\|.*?«(.+?)»")


def _sin_tags(s):
    return _html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def leer(md_text):
    """[{id, titulo, estilo, linea, texto:[líneas fuera de código], oracion, imagen:{texto,linea}, video:{texto,linea}}]"""
    secciones, cur = [], {"id": "(intro)", "titulo": "", "estilo": "", "linea": 1, "texto": [], "oracion": None,
                          "imagenes": [], "videos": []}
    secciones.append(cur)
    en_codigo, buf, rotulo, ini = False, [], "", 0
    for i, ln in enumerate(md_text.split("\n"), 1):
        if ln.lstrip().startswith("```"):
            if not en_codigo:
                en_codigo, buf, ini = True, [], i + 1
            else:
                en_codigo = False
                r = rotulo.lower()
                p = {"texto": " ".join(x.strip() for x in buf).strip(), "linea": ini, "rotulo": rotulo}
                if "nano" in r:
                    cur["imagenes"].append(p)
                elif "veo" in r:
                    cur["videos"].append(p)
            continue
        if en_codigo:
            buf.append(ln)
            continue
        m = RX_TITULO.match(ln)
        if m:
            t = m.group(1).strip()
            mi = RX_ID.match(t)
            partes = [x.strip() for x in t.split("·")]
            cur = {"id": mi.group(1) if mi else t[:40], "titulo": t, "estilo": partes[2] if len(partes) > 2 else "",
                   "linea": i, "texto": [ln], "oracion": None, "imagenes": [], "videos": []}
            secciones.append(cur)
            rotulo = ""
            continue
        if ln.strip():
            rotulo = ln.strip()
            cur["texto"].append(ln)
            mo = RX_ORACION.match(ln.strip())
            if mo and cur["oracion"] is None:
                cur["oracion"] = re.sub(r"^Oraci[oó]n[^:]*:\s*", "", _sin_tags(mo.group(1)))
    return [s for s in secciones if s["imagenes"] or s["videos"]]


def _citas_tabla(md_text):
    return {m.group(1): (m.group(2), m.group(3)) for m in (RX_FILA.match(l) for l in md_text.split("\n")) if m}


def _oraciones_calculadas(md_text, md_path):
    """oración de cada clip SIN escribir el doc (para docs viejos sin la línea dorada): reusa oracion_por_clip."""
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "pdf"))
        import oracion_por_clip as opc  # noqa: E402
    except Exception:
        return {}
    m = re.search(r"Downloads/FOUNDER/([^/`]+)/adN/", md_text)
    if not m:
        return {}
    proy = opc.DOWNLOADS / "FOUNDER" / m.group(1)
    out = {}
    for ln in md_text.split("\n"):
        f = opc.FILA.match(ln)
        if not f:
            continue
        n, ad, t0, _t1, cita = f.groups()
        if not n:
            continue
        try:
            txt, dur = opc._hook(proy, ad)
            o = opc.oracion(txt, dur, cita, float(t0.replace(",", "."))) if txt else None
        except Exception:
            o = None
        if o:
            out[n] = _sin_tags(o)
    return out


# ───────────────────────────── chequeos ─────────────────────────────
def _frag(orig, a, b, ancho=30):
    a0, b0 = max(0, a - ancho), min(len(orig), b + ancho)
    return ("…" if a0 > 0 else "") + orig[a0:b0].strip() + ("…" if b0 < len(orig) else "")


def _es_3d(clip):
    return "3D" in clip["estilo"].upper() or clip["imagen_txt"].lower().startswith("render 3d")


def revisar(md_path, debug=False):
    """→ (hallazgos, n_clips). hallazgo = dict(nivel, clip, regla, texto, arreglo)."""
    md_path = Path(md_path)
    md_text = md_path.read_text(encoding="utf-8")
    cl = leer(md_text)
    por_id = {c["id"]: c for c in cl}
    calc = None
    citas = _citas_tabla(md_text)
    H = []

    def add(nivel, c, regla, texto, arreglo):
        H.append(dict(nivel=nivel, clip=c["id"], regla=regla, texto=texto, arreglo=arreglo))

    for c in cl:
        sec = "\n".join(c["texto"])
        # imagen del cuadro 0: la propia o la del n.º que se reusa
        img = c["imagenes"][0] if c["imagenes"] else None
        visto = {c["id"]}
        if img is None:
            m = RX_REF_IMG.search(sec)
            ref = por_id.get(m.group(1)) if m else None
            while ref is not None and not ref["imagenes"] and ref["id"] not in visto:
                visto.add(ref["id"])
                m2 = RX_REF_IMG.search("\n".join(ref["texto"]))
                ref = por_id.get(m2.group(1)) if m2 else None
            if ref is not None and ref["imagenes"]:
                img = dict(ref["imagenes"][0], prestada=ref["id"])
        c["imagen_txt"] = img["texto"] if img else ""

        # 1) cámara
        for p in c["videos"] + c["imagenes"]:
            t = p["texto"]
            for rx, regla in ((RX_STATIC, "cámara «Static camera» (31-10: nunca)"),
                              (RX_SLOW_PUSH, "cámara «slow … push-in» (29-10: sólo «Push in.»)")):
                m = rx.search(t)
                if m:
                    arr = "«Push in.»" if (_es_3d(c) or regla.startswith("cámara «slow")) else "«Handheld shot.»"
                    add(ROJO, c, regla, f"«{_frag(t, m.start(), m.end(), 12)}»", f"abrir con {arr}")
        for p in c["videos"]:
            if p["texto"] and not APERTURAS.search(p["texto"]) and not RX_STATIC.search(p["texto"]) \
                    and not RX_SLOW_PUSH.search(p["texto"]):
                add(AMARILLO, c, "apertura del Veo fuera de la lista", f"«{p['texto'][:40]}…»",
                    "«Push in.» (3D) · «Handheld shot.» (persona/producto en mano) · «Handheld POV.» · «Tracking shot …» · «Macro static shot.»"
                    " · réplica: `camara.veo` del _PLANOS.json («Locked-off tripod shot.» · «Pan left/right.» · «Tilt up/down.» · «Pull back.»)")

        # 2) cuadro 0
        decl0 = any(RX_DECL_CUADRO0.match(norm(l)) for l in c["texto"])
        if c["videos"] and img is not None:
            vo = c["videos"][0]["texto"]
            vn, io = norm(vo), img["texto"]
            inn = norm(io)
            prest = f" (imagen del n.º {img['prestada']})" if img.get("prestada") else ""
            disp = disparos_video(vn)
            gen = bool(RX_INI_GENERICO.search(inn))
            if debug:
                print(f"   [debug] n.º {c['id']}: video→{[d[1]['id'] for d in disp]} · genérico={gen}")
            for k, (pos, con, mv) in enumerate(disp):
                ini = _afirmados(con["ini_rx"], inn) or gen
                fin = _afirmados(con["fin_rx"], inn)
                parcial = [m for m in fin if RX_PARCIAL.search(inn[max(0, m.start() - 40):m.start()])]
                if parcial:                       # «algunas encendidas» = arranque de un cambio gradual
                    fin = [m for m in fin if m not in parcial]
                    ini = ini or parcial
                acc = _afirmados(con["acc_rx"], inn)
                verbo = vo[mv.start():mv.end()]
                malo = (acc or fin)
                if malo:
                    mm = malo[0]
                    que = "ya HACE la acción" if acc else "muestra el estado FINAL"
                    txt = f"video «{verbo}» · imagen{prest} «{_frag(io, mm.start(), mm.end(), 18)}» = {que}"
                    if decl0:
                        continue
                    if ini:
                        add(AMARILLO, c, f"cuadro 0 ({con['nombre']}): la imagen dice los DOS estados", txt,
                            f"dejar sólo el ANTES: {con['arreglo']}")
                    else:
                        add(ROJO, c, f"cuadro 0 ({con['nombre']})", txt, f"la imagen = el ANTES: {con['arreglo']}")
                elif not ini and k == 0 and not decl0:
                    add(AMARILLO, c, f"cuadro 0 DUDOSO ({con['nombre']})",
                        f"video «{verbo}» · la imagen{prest} no dice el estado inicial", f"agregar {con['arreglo']}")
            ms = RX_SIN_PERSONAS.search(inn)
            if ms and RX_SUJETO_VIDEO.search(vn) and not decl0:
                mv = RX_SUJETO_VIDEO.search(vn)
                add(ROJO, c, "cuadro 0: el que hace la acción no está en la imagen",
                    f"imagen{prest} «{_frag(io, ms.start(), ms.end(), 15)}» · video «{_frag(vo, mv.start(), mv.end(), 15)}»",
                    "la imagen con el sujeto en su estado inicial (p. ej. «pies con pantuflas puestas»)")

        # 3) analogías
        decl_a = any(RX_DECL_ANALOGIA.match(norm(l)) for l in c["texto"])
        oracion = c["oracion"]
        if oracion is None:
            if calc is None:
                calc = _oraciones_calculadas(md_text, md_path)
            oracion = calc.get(c["id"])
        fuente = "oración"
        if oracion is None and c["id"] in citas:
            oracion, fuente = citas[c["id"]][1], "cita de la tabla"
        on = norm(oracion) if oracion else ""
        ya = set()
        for p in c["imagenes"] + c["videos"]:
            pn = norm(p["texto"])
            for nombre, rx in ANALOGIAS_RX:
                m = rx.search(pn)
                if not m or nombre in ya:
                    continue
                ya.add(nombre)
                if on and rx.search(on):
                    continue          # el hook lo nombra: es literal
                txt = f"«{_frag(p['texto'], m.start(), m.end(), 15)}» ({nombre}) no está en la {fuente}"
                if decl_a:
                    continue
                if not on:
                    add(AMARILLO, c, "analogía sin oración para comparar", txt,
                        "poner la oración del hook (la pone `prompts_md_a_pdf.py`) o declarar")
                else:
                    add(ROJO, c, "analogía (NADA DE ANALOGÍAS)", txt,
                        "mostrar LO QUE SE DICE (la persona o el mecanismo real en 3D); si va igual: «EXCEPCIÓN DECLARADA: <motivo>»")
    return H, len(cl)


def formatear(h):
    return f"{h['nivel']:<8} n.º {h['clip']} · {h['regla']} · {h['texto']} · → {h['arreglo']}"


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="gate determinista del doc de prompts de Flow (cámara · cuadro 0 · analogías)")
    ap.add_argument("docs", nargs="+")
    ap.add_argument("--json", action="store_true", help="salida JSON")
    ap.add_argument("--sin-amarillos", action="store_true", help="lista sólo los rojos")
    ap.add_argument("--debug", action="store_true", help="muestra qué cambios de estado ve en cada video")
    a = ap.parse_args(argv)
    rc, todo = 0, {}
    for d in a.docs:
        p = Path(d)
        if not p.is_file():
            print(f"NO EXISTE {d}")
            rc = max(rc, 2)
            continue
        try:
            H, n = revisar(p, debug=a.debug)
        except Exception as e:  # noqa: BLE001
            print(f"NO SE PUDO LEER {d}: {e}")
            rc = max(rc, 2)
            continue
        rojos = sum(h["nivel"] == ROJO for h in H)
        amar = len(H) - rojos
        todo[str(p)] = {"clips": n, "rojos": rojos, "amarillos": amar, "hallazgos": H}
        if a.json:
            continue
        print(f"{p.name}: {n} clips · {'ROJO ×' + str(rojos) if rojos else 'VERDE'}" + (f" · amarillos ×{amar}" if amar else ""))
        for h in H:
            if h["nivel"] == ROJO or not a.sin_amarillos:
                print("  " + formatear(h))
        if rojos:
            rc = max(rc, 1)
    if a.json:
        print(json.dumps(todo, ensure_ascii=False, indent=1))
    return rc


if __name__ == "__main__":
    sys.exit(main())
