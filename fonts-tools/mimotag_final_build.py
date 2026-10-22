# -*- coding: utf-8 -*-
"""MIMOTAG final: toma los bloques ya balanceados, aplica CORRECCIONES a mano (castellano rioplatense
sin modismos forzados; repara artefactos del auto-fit; reemplaza sketches G6/P6 por UGC recto),
VALIDA 105-112 sin mutar, y emite:
  - guiones/mimotag-replicas-9refes-bloques.md   (diálogos, 4-5 por guión)
  - guiones/mimotag-avatar-imagenes.md           (prompts de IMAGEN para generar los avatares/cortes)
"""
import sys, copy, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fonemas_rio import count
from mimotag_bloques_build import S as S0   # bloques balanceados (entrada)

S = copy.deepcopy(S0)
ACCENT = "Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído."

# --- correcciones de diálogo (idx 0-based) ---
def setb(gid, idx, dlg):
    g, a, t, bl = S[gid]; bl[idx] = (dlg, bl[idx][1])

setb("G1", 3, "Y lo mejor de todo es que aguanta el agua y el polvo. Así que puede pasarse el día entero arriba del techo y no le pasa absolutamente nada.")
setb("G2", 1, "La pila le dura hasta un año entero y encima es bien resistente al agua y al polvo, así que lo lleva puesto el día entero sin ningún problema.")
setb("G5", 2, "Los gatos se esconden en cualquier rincón, se cuelan por todos lados y encima no te avisan nada. Uno se queda con la duda el día entero.")
setb("G7", 1, "En un solo año se quedó encerrado en un galpón ajeno, se subió a un camión estacionado y desapareció dos días enteros de mi propia casa.")
setb("G7", 2, "Mi miedo nunca fue realmente que le pase algo. Mi verdadero miedo era que le pase algo y que yo no supiera bien para dónde salir a buscarlo.")
setb("P7", 2, "Mi miedo nunca fue realmente que le pase algo. Mi verdadero miedo era que le pase algo y que yo no supiera bien para dónde salir a buscarlo.")
setb("P1", 2, "Te avisa apenas se aleja de la casa, y si anda cerca escondido en algún lado, desde el teléfono lo hacés sonar y lo encontrás enseguida.")

# --- reemplazo sketches G6/P6 por UGC recto (sin acting) ---
S["G6"] = ("FEMALE", 27, "El que se va y no sabés dónde está (R6)", [
 ("Si tenés un gato ya sabés que un día se va de casa y no tenés ni la más mínima idea de dónde se metió. Es un comportamiento de lo más común.", "Tono confidente, reconociendo algo que toda dueña de gato vive."),
 ("Se cruzan a otro techo, siguen cualquier ruido y de golpe desaparecen. Y vos te quedás sin saber para qué lado salir a buscarlo, angustiada.", "Gesto de angustia contenida, describiendo el momento."),
 ("Por eso le puse el MimoTag enganchado en el collar. Abro la aplicación, lo veo en el mapa, y si no vuelve lo hago sonar y aparece enseguida.", "Actitud aliviada y práctica, mostrando la solución."),
 ("Dejé de salir a llamarlo por toda la cuadra como una desesperada. Ahora sé siempre dónde anda mi gato, esté donde esté metido el bandido.", "Expresión de alivio sincero, más distendida."),
 ("Anda con iPhone y con Android, la pila dura hasta un año entero y aguanta bien el agua. Llevalo con descuento por cantidad y con envío gratis.", "Cierre cordial, invitando a aprovechar."),
])
S["P6"] = ("FEMALE", 27, "El que se escapa apenas se abre la puerta (R6)", [
 ("Si tenés un perro ya sabés que apenas ve el portón abierto sale disparado como un misil. Es lo más común del mundo, y ahí arranca todo el drama.", "Tono cómplice, reconociendo algo que todo dueño de perro vive."),
 ("Una visita que entra, el portón que queda abierto, y en un segundo ya está en la otra cuadra corriendo detrás de cualquier cosa que se mueva.", "Gesto de resignación divertida, describiendo la corrida."),
 ("Por eso le puse el MimoTag enganchado en el collar. Me avisa apenas se aleja de casa y lo ubico en el mapa desde el teléfono al toque, tranquila.", "Actitud aliviada y práctica, mostrando la solución."),
 ("Dejé de perseguirlo por medio barrio con el corazón en la boca. Ahora sé siempre dónde anda mi perro, esté donde esté metido el bandido.", "Expresión de alivio sincero, más distendida."),
 ("Anda con iPhone y con Android, la pila dura hasta un año entero y aguanta bien el barro. Llevalo con descuento por cantidad y con envío gratis.", "Cierre cordial, invitando a aprovechar."),
])

# --- BLOQUE 1 = hook punchy TAL CUAL (primera oración) + cuerpo, todo en 105-112 fonemas ---
HOOK = {
 "G1": "En la veterinaria no lo creían. Les conté que a mi gata la sigo en el mapa desde el teléfono, aunque se escape hasta el techo del vecino de al lado.",
 "G2": "Ya ningún gato se pierde. O al menos en mi casa ya no pasa más, desde que le colgué al collar una chapita chiquita y bien liviana que se llama MimoTag.",
 "G3": "Funciona o es puro verso. Eso mismo pensaba yo, así que lo probé un mes entero con mi gata que se escapa por todos lados del barrio sin parar.",
 "G4": "Mi gata sale sola sin miedo. Y yo me quedo re tranquila en casa, porque lleva enganchada al collar una chapita que me dice dónde está en cada momento.",
 "G5": "Y eso que no se escapa. Igual le puse el rastreador al collar, porque cualquier gato un buen día se va sin avisar y te quedás sin saber dónde está.",
 "G6": "Se me va y lo encuentro. Mi gato desaparece seguido, se cruza a otro techo o sigue un ruido, pero abro la aplicación y lo veo enseguida en el mapa.",
 "G7": "En la clínica lo veo siempre. Llegan gatos perdidos que aparecieron a cuadras de casa, y sus dueños sin saber por dónde salir a buscarlos.",
 "G8": "Perdí a mi gata una vez. Se escapó por la ventana y estuvo dos días enteros afuera, fue la peor angustia que pasé en toda mi vida entera.",
 "G9": "Tengo seis gatos. No pierdo ninguno. En casa entran y salen todo el día, y antes vivía contando cuántos me faltaban a cada rato del día.",
 "P1": "En la plaza todos preguntan. Me dicen cómo hago para saber dónde está mi perro cuando lo suelto, y les muestro la chapita que lleva en el collar.",
 "P2": "Adiós a buscar al perro. Dejé de salir a correrlo por todo el barrio entero desde que le colgué al collar una chapita chiquita que se llama MimoTag.",
 "P3": "Lo probé. No es magia. Es una chapita que se engancha al collar y desde el teléfono te dice dónde está tu perro en cualquier momento del día.",
 "P4": "Mi perro explora, yo tranquilo. En cada salida al río o al campo lleva enganchada al collar una chapita rastreadora que me dice dónde anda metido.",
 "P5": "No sirve solo para escapistas. Se lo puse al mío que casi no se manda, pero cualquier descuido y sale corriendo detrás de algo por toda la calle.",
 "P6": "Abrís la puerta y desaparece. Mi perro apenas ve el portón abierto sale disparado, pero me avisa al teléfono apenas se aleja de casa.",
 "P7": "En la veterinaria lo vemos siempre. Llegan familias que perdieron al perro porque se escapó, y no saben ni por dónde arrancar a buscarlo.",
 "P8": "Mi perro se escapaba cada semana. Apenas se abría el portón salía disparado y yo terminaba corriéndolo por medio barrio, bien agotado.",
 "P9": "Tengo cinco perros. No pierdo ninguno. En casa son un despelote, y con el portón abierto cualquiera se manda a la calle en un solo segundo.",
}
for gid, dlg in HOOK.items():
    setb(gid, 0, dlg)

# --- G7-G9 / P7-P9 = formatos DISTINTOS (veterinaria / dueño / mujer 50 con muchas mascotas) ---
NEWPERSONA = {
 "G7": ("FEMALE", 42, "Veterinaria (autoridad)"), "P7": ("FEMALE", 42, "Veterinaria (autoridad)"),
 "G8": ("FEMALE", 34, "Dueña (susto de perderla)"), "P8": ("MALE", 35, "Dueño (susto de perderlo)"),
 "G9": ("FEMALE", 50, "Mujer 50 con muchos gatos"), "P9": ("FEMALE", 50, "Mujer 50 con muchos perros"),
}
for gid, (g, a, t) in NEWPERSONA.items():
    _, _, _, bl = S[gid]; S[gid] = (g, a, t, bl)
NEWBODY = {
 "G7": ["Por eso a todos les recomiendo lo mismo: una chapita MimoTag enganchada al collar. Desde el teléfono ves en el mapa dónde está el gato.",
        "Anda con iPhone y con Android, y si el gato se aleja de casa te llega el aviso directo al teléfono. Podés hacerlo sonar o poner el modo perdido.",
        "Es livianita, no le molesta para nada, resiste bien el agua y el polvo, y la pila le dura casi un año entero. La enganchás al collar o al arnés.",
        "Hoy lo conseguís con descuento por cantidad y con el envío gratis a tu casa. Es lo más simple que hay para no vivir con el susto de perderlo."],
 "G8": ["Cuando volvió le puse una chapita MimoTag en el collar y no la saqué nunca más. Desde la app la veo tranquila en el mapa en cualquier momento.",
        "Si se aleja de casa me llega el aviso directo al teléfono, y si no la encuentro la hago sonar y aparece al toque. Anda con iPhone y con Android.",
        "Es chiquita, no le molesta para nada, aguanta bien el agua y el polvo, y la pila le dura casi un año entero. Se engancha al collar en un segundo.",
        "No pienso volver a pasar por lo de antes nunca más. Llevala con descuento y con envío gratis, y sacate por fin esa preocupación de encima."],
 "G9": ["A cada uno le puse una chapita MimoTag en el collar. Desde el teléfono los ubico a todos en el mapa, uno por uno, sin moverme del sillón de casa.",
        "Si alguno se aleja de casa me avisa, y si se me esconde en algún lado lo hago sonar y aparece. Andan con iPhone y con Android sin problema.",
        "Son livianitas, no les molestan para nada, aguantan bien el agua y el polvo, y la pila les dura casi un año. Se enganchan al collar enseguida.",
        "Con tantos gatos en casa es la única forma de estar siempre tranquila. Llevalas con descuento por cantidad y con el envío gratis a tu casa."],
 "P7": ["Por eso les recomiendo a todos lo mismo: una chapita MimoTag enganchada al collar. Desde el teléfono ves en el mapa dónde está tu perro.",
        "Anda con iPhone y con Android, y si se aleja de casa te avisa directo al teléfono. Lo hacés sonar o activás el modo perdido para encontrarlo.",
        "Es liviana, no le molesta para nada, aguanta bien el agua y el barro, y la pila le dura casi un año entero. Se engancha al collar o al arnés y listo.",
        "Hoy lo conseguís con descuento por cantidad y con el envío gratis a tu casa. Es lo más simple que hay para que no se te pierda nunca en la vida."],
 "P8": ["Le puse una chapita MimoTag en el collar y se terminó el drama. Desde la app lo veo bien tranquilo en el mapa apenas se aleja un poco de casa.",
        "Me llega el aviso al teléfono cuando se va, y lo hago sonar para encontrarlo enseguida al toque. Anda con iPhone y con Android sin problema.",
        "Es liviana, no le molesta para nada, aguanta bien el agua y el barro, y la pila le dura casi un año entero. Se engancha al collar enseguida y listo.",
        "Dejé de vivir con el corazón en la boca todo el tiempo. Llevala con descuento y con envío gratis, y andá bien tranquilo por toda la calle."],
 "P9": ["A cada uno le puse una chapita MimoTag en el collar. Desde el teléfono los ubico a todos en el mapa cuando quiero, bien tranquila desde casa.",
        "Si alguno se aleja de casa me avisa, y si se me escapa lo hago sonar y aparece al toque. Andan con iPhone y con Android sin ningún problema.",
        "Son livianas, no les molestan para nada, aguantan bien el agua y el barro, y la pila les dura casi un año. Se enganchan al collar enseguida.",
        "Con esta manada en casa es la única forma de dormir siempre tranquila. Llevalas con descuento por cantidad y con el envío gratis a tu casa."],
}
for gid, body in NEWBODY.items():
    for i, d in enumerate(body, 1):
        setb(gid, i, d)

# --- Expresiones: TODO en tono tranquilo/natural, sin irse arriba (neutral de género) ---
CALM = [
 "Tono tranquilo y natural, suelta la frase a cámara sin sobreactuar.",
 "Habla pausada, como contando algo cotidiano, sin apuro.",
 "Tono calmo y cercano, sin entusiasmo forzado.",
 "Tono sereno y bajo, de charla real, sin levantar la energía.",
 "Cierre en tono tranquilo, sin sonar a venta, relajado.",
]
for gid, (g, a, t, bl) in S.items():
    for i in range(len(bl)):
        bl[i] = (bl[i][0], CALM[i % len(CALM)])

# --- VALIDAR (sin mutar) ---
bad = []
for gid, (g, a, t, bl) in S.items():
    for i, (d, e) in enumerate(bl, 1):
        n = count(d)
        if not (105 <= n <= 112): bad.append((gid, i, n, d))
        if re.search(r",\s*\.|\bdíass\b|que vos le pase|  ", d): bad.append((gid, i, "ARTEF", d))
if bad:
    print("PROBLEMAS:")
    for x in bad: print("  ", x)
    sys.exit(1)
print("validacion OK: 90 bloques 105-112 (bloque 1 = hook + cuerpo), sin artefactos")

# --- emitir BLOQUES ---
def emit_blocks(keys):
    L = []
    for gid in keys:
        g, a, t, bl = S[gid]
        L.append(f"## {gid} — {t}\n")
        for d, e in bl:
            L += [f"[UGC, {g}, {a}, ARGENTINIAN.]", f'Diálogo: "{d}".', f"Expresiones: {e}", f"ACCENT: {ACCENT}\n"]
        L.append("---\n")
    return L
GAT = [k for k in S if k.startswith("G")]; PER = [k for k in S if k.startswith("P")]
blk = ["# MIMOTAG — réplicas 9 refes · BLOQUES de avatar (imagen→video lip-sync)\n",
       "Diálogos UGC en castellano rioplatense natural (sin modismos forzados), **105-112 fonemas** "
       "(verificado con `fonts-tools/fonemas_rio.py`). Números en palabras, sin signos prohibidos. "
       "Producto MimoTag lo agrega Leandro. G6/P6 son UGC recto (sin acting).\n",
       "- **G1-G9 → GATOS · P1-P9 → PERROS**\n\n---\n\n# GATOS\n"] + emit_blocks(GAT) + ["\n# PERROS\n"] + emit_blocks(PER)
Path(r"C:/Users/user/Downloads/EdicionClaude/guiones/mimotag-replicas-9refes-bloques.md").write_text("\n".join(blk), encoding="utf-8")

# --- PROMPTS DE IMAGEN (para generar los avatares / cortes del video) ---
DEMO = {"1", "2", "3"}
def persona(g, a):
    base = "una mujer argentina" if g == "FEMALE" else "un hombre argentino"
    return f"{base} de {a} años, look casual de calle, pelo natural, cara real sin filtros"
def agree(s, g):
    if g == "MALE": s = re.sub(r"\bparada\b","parado",s); s = re.sub(r"\bsentada\b","sentado",s)
    else: s = re.sub(r"\bparado\b","parada",s); s = re.sub(r"\bsentado\b","sentada",s)
    return s
SC = {
 "G1": ["en el balcón de su departamento con edificios de la ciudad de fondo, se hace un selfie con el celular y habla a cámara, su gato al lado sobre la baranda",
        "en el mismo balcón, sostiene el celular hacia cámara con la pantalla apagada y con la otra mano acaricia al gato que lleva su collar puesto"],
 "G2": ["sentada en el sofá del living de su casa con un cuadro grande detrás, selfie con el celular hablando a cámara, su gato tranquilo en brazos",
        "en el mismo living, muestra el celular en la mano con la pantalla apagada y señala hacia él, el gato al lado sobre el sofá con su collar puesto"],
 "G3": ["en la cocina de su casa apoyada en la mesada, selfie con el celular hablando a cámara, el gato asomando en brazos",
        "en la misma cocina, sostiene el celular hacia cámara con la pantalla apagada y con la otra mano toca el collar del gato mostrándolo"],
 "G4": ["en la terraza de su edificio con la ciudad de fondo, selfie relajada hablando a cámara mientras el gato toma sol al lado sobre la baranda"],
 "G5": ["en el patio interno de un PH de ciudad, selfie tranquila hablando a cámara, el gato caminando despacio por una pared baja detrás"],
 "G6": ["de pie junto a la ventana del living mirando hacia afuera con cara de otra vez se fue, selfie hablando a cámara, ambiente hogareño y ningún gato a la vista"],
 "G7": ["veterinaria de unos 42 años con ambo celeste de trabajo en la sala de una clínica veterinaria de ciudad, se hace un selfie hablando a cámara, un gato tranquilo sobre la camilla al lado"],
 "G8": ["en el balcón de su departamento con edificios de la ciudad de fondo, selfie hablando a cámara con gesto de alivio, su gata en brazos con el collar puesto"],
 "G9": ["una mujer de unos 50 años en el living de su casa rodeada de varios gatos que se pasean por los muebles y el sofá, selfie hablando a cámara con calidez"],
 "P1": ["sentado en el sillón del living de su casa, selfie con el celular hablando a cámara, su perro echado al lado",
        "en el mismo living, sostiene el celular hacia cámara con la pantalla apagada y señala, el perro al lado con su collar puesto"],
 "P2": ["en el comedor de su casa junto a la mesa, selfie hablando a cámara, el perro tranquilo echado al lado",
        "en el mismo comedor, muestra el celular en la mano con la pantalla apagada y señala hacia él, el perro al lado con su collar puesto"],
 "P3": ["sentada en el sofá del living de su casa, ambiente hogareño, selfie hablando a cámara, el perro sentado al lado",
        "en el mismo living, se inclina un poco y toca el collar del perro mostrándolo a cámara mientras habla"],
 "P4": ["relajado en el sillón del living de su casa, selfie hablando a cámara, el perro echado tranquilo al lado"],
 "P5": ["en el living de su casa, selfie tranquila hablando a cámara, el perro echado al lado esperando"],
 "P6": ["parada del lado de adentro de la puerta de su casa mirando hacia afuera con cara de otra vez, selfie hablando a cámara, el perro al lado a punto de salir disparado"],
 "P7": ["veterinaria de unos 42 años con ambo celeste de trabajo en la sala de una clínica veterinaria de ciudad, se hace un selfie hablando a cámara, un perro tranquilo sentado sobre la camilla al lado"],
 "P8": ["sentado en el sofá del living de su casa con gesto de alivio, selfie hablando a cámara, su perro echado al lado con el collar puesto"],
 "P9": ["una mujer de unos 50 años en el patio de su casa rodeada de varios perros que se mueven alrededor, selfie hablando a cámara con calidez"],
}
def img_line(g, a, scene):
    return (f"ugc, iphone shot. plano medio vertical nueve dieciséis, encuadre selfie de brazo con cara y torso "
            f"a la vista. {persona(g,a)}, {agree(scene, g)}. luz natural de día, estética real de video de "
            f"teléfono, leve grano. no text. no ui.")
def emit_imgs(keys):
    L = []
    for gid in keys:
        g, a, t, bl = S[gid]; num = gid[1:]; demo = num in DEMO
        modo = "DEMOSTRACIÓN a-roll · 2 imágenes" if demo else "Testimonial · 1 imagen"
        L.append(f"## {gid} — {t}  ·  {modo}\n")
        if demo:
            L.append(f"**Imagen 1** — genera los bloques 1-2:")
            L.append(img_line(g, a, SC[gid][0]) + "\n")
            L.append(f"**Imagen 2** — genera los bloques 3-5:")
            L.append(img_line(g, a, SC[gid][1]) + "\n")
        else:
            L.append(f"**Imagen 1** — genera los 5 bloques (talking-head; el resto va en b-roll):")
            L.append(img_line(g, a, SC[gid][0]) + "\n")
        L.append("---\n")
    return L
img = ["# MIMOTAG — prompts de IMAGEN para generar los avatares (cortes del video)\n",
       "Una imagen por punto de corte del video: se genera la imagen y luego se anima con lip-sync de "
       "su(s) bloque(s) de diálogo (ver `mimotag-replicas-9refes-bloques.md`). **1 imagen = testimonial** "
       "(se reusa para todos los bloques; el resto se cubre con b-roll). **2 imágenes = demostración "
       "a-roll** (una para el hook, otra mostrando el collar/rastreador). UGC selfie, contexto CIUDAD, "
       "siempre hablando de la mascota, sin acting. El plano de la app y el primer plano de la chapita "
       "van como b-roll aparte (por eso `no ui.` y celular con pantalla apagada).\n",
       "- **G1-G9 → GATOS · P1-P9 → PERROS**\n\n---\n\n# GATOS\n"] + emit_imgs(GAT) + ["\n# PERROS\n"] + emit_imgs(PER)
Path(r"C:/Users/user/Downloads/EdicionClaude/guiones/mimotag-avatar-imagenes.md").write_text("\n".join(img), encoding="utf-8")

# --- PROMPTS DE AVATAR por guión (imagen del avatar + los bloques que dice, listo p/ image→video) ---
def emit_avatar(keys):
    L = []
    for gid in keys:
        g, a, t, bl = S[gid]; num = gid[1:]; demo = num in DEMO
        modo = "DEMOSTRACIÓN a-roll · 2 avatares" if demo else "Testimonial · 1 avatar"
        L.append(f"## {gid} — {t}  ·  {modo}\n")
        # partición de bloques por avatar
        grupos = [(0, 2), (2, 5)] if demo else [(0, 5)]
        for ai, (lo, hi) in enumerate(grupos, 1):
            scene = agree(SC[gid][ai-1], g)
            L.append(f"**Avatar {ai} — imagen a generar:**")
            L.append(img_line(g, a, scene) + "\n")
            L.append(f"**Avatar {ai} — tomas que dice (bloques {lo+1}-{hi}):**")
            for d, e in bl[lo:hi]:
                L += [f"[UGC, {g}, {a}, ARGENTINIAN.]", f'Diálogo: "{d}".', f"Expresiones: {e}", f"ACCENT: {ACCENT}\n"]
        L.append("---\n")
    return L
av = ["# MIMOTAG — AVATAR PROMPT por guión (imagen del avatar + tomas)\n",
      "Todo lo que necesitás para generar el avatar de cada guión en un motor image→video con lip-sync: "
      "la **imagen del avatar** (UGC selfie, contexto ciudad) y las **tomas** que dice ese avatar en "
      "formato `[UGC, ...]` (105-112 fonemas c/u; el bloque 1 abre con el hook punchy). **1 avatar = "
      "testimonial** (dice los 5 bloques, reusás la misma imagen) · **2 avatares = demostración** "
      "(avatar 1 dice bloques 1-2, avatar 2 muestra el collar y dice 3-5). La app en pantalla y el "
      "primer plano de la chapita van como b-roll aparte.\n",
      "- **G1-G9 → GATOS · P1-P9 → PERROS**\n\n---\n\n# GATOS\n"] + emit_avatar(GAT) + ["\n# PERROS\n"] + emit_avatar(PER)
Path(r"C:/Users/user/Downloads/EdicionClaude/guiones/mimotag-avatar-prompts.md").write_text("\n".join(av), encoding="utf-8")

nimg = sum(2 if k[1:] in DEMO else 1 for k in SC)
print(f"OK -> bloques (90) + imagenes ({nimg}) + avatar-prompts (18 guiones) escritos")
