# -*- coding: utf-8 -*-
"""Prompts de avatar (image→video lip-sync) para las 18 réplicas MimoTag, contexto CIUDAD.
1 toma = testimonial (resto VO sobre b-roll) · 2 tomas = demostración a-roll (poco b-roll).
Reusa los bloques ya validados (105-112 fonemas) de mimotag_bloques_build.S y agrega la escena.
Sketches G6/P6 reemplazados por ángulos UGC rectos (sin acting)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fonemas_rio import count
from mimotag_bloques_build import S  # dict validado {gid: (G, A, tit, [(dlg,expr)...])}

ACCENT = "Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído."

# --- hooks nuevos para G6/P6 (reemplazan el sketch; deben caer 105-112) ---
NEWHOOK = {
 "G6": ("El que se va y no sabés dónde está (R6)",
        "Si tenés un gato ya sabés que un día se va de casa y no tenés ni la más mínima idea de dónde se metió. Es un comportamiento de lo más común."),
 "P6": ("El que se escapa apenas se abre la puerta (R6)",
        "Si tenés un perro ya sabés que apenas ve el portón abierto sale disparado como un misil. Es lo más común del mundo, y ahí arranca todo el drama."),
}

# refes que son DEMOSTRACIÓN (2 tomas); el resto testimonial (1 toma)
DEMO = {"1", "2", "3", "8"}
# qué bloques de S usar como tomas on-camera (índice 0-based) por número de refe
TOMA_IDX = {"1": [0, 1], "2": [0, 2], "3": [0, 1], "8": [0, 2]}

# personas (breve look para el image prompt); género/edad ya vienen en el header del bloque
def persona(g, a):
    base = "una mujer argentina" if g == "FEMALE" else "un hombre argentino"
    return f"{base} de {a} años, look casual de calle, pelo natural, cara real sin maquillaje de estudio"

# escenas por guión (1 o 2 según demo). Cada una es la línea de imagen del image→video.
SC = {
 "G1": ["en el balcón de su departamento con edificios de la ciudad de fondo, se hace un selfie con el celular en la mano y habla a cámara, su gato al lado sobre la baranda",
        "en el mismo balcón, sostiene el celular hacia cámara con la pantalla apagada y con la otra mano acaricia al gato que lleva su collar puesto, edificios de fondo"],
 "G2": ["parada en la vereda de un barrio con edificios y árboles detrás, selfie con el celular hablando a cámara, su gato tranquilo en brazos",
        "en la misma vereda, muestra el celular en la mano con la pantalla apagada y señala hacia él, el gato al lado sobre un banco con su collar puesto"],
 "G3": ["en el palier o la puerta de su edificio en la ciudad, selfie con el celular hablando a cámara, el gato asomando en brazos",
        "en la misma entrada, sostiene el celular hacia cámara con la pantalla apagada y con la otra mano toca el collar del gato mostrándolo"],
 "G4": ["en la terraza de su edificio con la ciudad de fondo, selfie relajada hablando a cámara mientras el gato toma sol al lado sobre la baranda"],
 "G5": ["en el patio interno de un PH de ciudad, selfie tranquila hablando a cámara, el gato caminando despacio por una pared baja detrás"],
 "G6": ["parada en la vereda de su cuadra mirando hacia la esquina con cara de otra vez se fue, selfie hablando a cámara, edificios de fondo y ningún gato a la vista"],
 "G7": ["sentado en el escalón de la entrada de su edificio, selfie hablando a cámara contando una anécdota, el gato sentado tranquilo al lado",
        None],
 "G8": ["parada en la vereda de la ciudad, selfie con el celular en una mano hablando a cámara, el gato en brazos con su collar puesto",
        "en la misma vereda, muestra bien de cerca el collar del gato con el pequeño rastreador enganchado y lo señala mientras habla a cámara"],
 "G9": ["en un día soleado en la terraza con la ciudad de fondo, selfie alegre hablando a cámara mientras el gato toma sol sobre la baranda"],
 "P1": ["parada en la vereda de un barrio con edificios detrás, selfie con el celular hablando a cámara, su perro con correa sentado al lado",
        "en la misma vereda, sostiene el celular hacia cámara con la pantalla apagada y señala, el perro al lado con su collar y correa puestos"],
 "P2": ["en una plaza del barrio con árboles y edificios de fondo, selfie hablando a cámara, el perro tranquilo al lado con correa",
        "en la misma plaza, muestra el celular en la mano con la pantalla apagada y señala hacia él, el perro sentado al lado con su collar puesto"],
 "P3": ["en la esquina de una calle de ciudad, selfie hablando a cámara, el perro sentado con correa al lado",
        "en la misma esquina, se agacha un poco y toca el collar del perro mostrándolo a cámara mientras habla"],
 "P4": ["caminando por una calle de la ciudad con el perro con correa, selfie en movimiento hablando a cámara, veredas y edificios alrededor"],
 "P5": ["en la puerta de su edificio en la ciudad, selfie tranquila hablando a cámara, el perro al lado con correa esperando"],
 "P6": ["parada justo en el portón abierto de su edificio mirando a la calle con cara de otra vez, selfie hablando a cámara, el perro con correa al lado a punto de salir disparado"],
 "P7": ["sentada en un banco de una plaza de ciudad, selfie hablando a cámara contando una anécdota, el perro echado tranquilo al lado"],
 "P8": ["parada en la vereda de la ciudad, selfie con el celular en una mano hablando a cámara, el perro con correa sentado al lado",
        "en la misma vereda, muestra bien de cerca el collar del perro con el pequeño rastreador enganchado y lo señala mientras habla a cámara"],
 "P9": ["caminando por el parque o la costanera de la ciudad en un día lindo, selfie alegre en movimiento hablando a cámara, el perro con correa al lado"],
}

# --- validar hooks nuevos ---
for gid, (tit, dlg) in NEWHOOK.items():
    n = count(dlg)
    assert 105 <= n <= 112, f"{gid} hook {n} fuera de rango: {dlg}"

import re
def agree(scene, g):
    """Concordancia de género en participios de apertura (parada/parado, sentada/sentado)."""
    if g == "MALE":
        scene = re.sub(r"\bparada\b", "parado", scene)
        scene = re.sub(r"\bsentada\b", "sentado", scene)
    else:
        scene = re.sub(r"\bparado\b", "parada", scene)
        scene = re.sub(r"\bsentado\b", "sentada", scene)
    return scene

def dlg_for(gid, idx):
    if gid in NEWHOOK and idx == 0:
        return NEWHOOK[gid][1]
    return S[gid][3][idx][0]

def title_for(gid):
    return NEWHOOK[gid][0] if gid in NEWHOOK else S[gid][2]

out = ["# MIMOTAG — prompts de AVATAR (image→video lip-sync) · contexto CIUDAD\n",
       "UGC selfie de teléfono, persona hablando a cámara **siempre sobre su mascota**, en la ciudad. "
       "Sin acting ni personajes. **1 toma = testimonial** (la persona abre en cámara y el resto del "
       "guión va como VO de la misma voz sobre b-roll). **2 tomas = demostración a-roll** (las dos "
       "tomas sostienen el aviso, poco b-roll). El plano de la app en pantalla y el primerísimo plano "
       "de la chapita van como **b-roll aparte** (por eso las tomas llevan `no ui.` y el celular con "
       "pantalla apagada). Diálogos ya validados en 105-112 fonemas.\n",
       "- **G1-G9 → GATOS · P1-P9 → PERROS.** Header sin comillas; números en palabras; `no text. no ui.`\n",
       "\n---\n\n# GATOS\n"]

def emit(keys):
    L = []
    for gid in keys:
        g, a, _, _ = S[gid]
        num = gid[1:]
        demo = num in DEMO
        idxs = TOMA_IDX[num] if demo else [0]
        modo = "DEMOSTRACIÓN a-roll · 2 tomas" if demo else "Testimonial · 1 toma"
        L.append(f"## {gid} — {title_for(gid)}  ·  {modo}\n")
        for t, idx in enumerate(idxs, 1):
            scene = agree(SC[gid][t-1], g)
            L.append(f"**Toma {t} — imagen:** ugc, iphone shot. {persona(g,a)}, {scene}. "
                     f"luz natural de día, estética real de video de teléfono, leve movimiento de cámara en mano. no text. no ui.")
            L.append(f"[UGC, {g}, {a}, ARGENTINIAN.]")
            L.append(f'Diálogo: "{dlg_for(gid, idx)}".')
            expr = "Habla natural a cámara, cercana y creíble, como recomendando a un amigo."
            L.append(f"Expresiones: {expr}")
            L.append(f"ACCENT: {ACCENT}\n")
        if not demo:
            L.append(f"_Resto del guión = VO de la misma persona sobre b-roll (calle, mascota, la app, la chapita). Guión {gid} en `mimotag-replicas-9refes.md`._\n")
        else:
            L.append("_A-roll: las 2 tomas sostienen el aviso; sumar solo 1-2 b-roll de apoyo (la app y la chapita)._\n")
        L.append("---\n")
    return L

out += emit([k for k in SC if k.startswith("G")])
out.append("\n# PERROS\n")
out += emit([k for k in SC if k.startswith("P")])

dest = Path(r"C:/Users/user/Downloads/EdicionClaude/guiones/mimotag-avatar-prompts.md")
dest.write_text("\n".join(out), encoding="utf-8")
ntomas = sum(2 if k[1:] in DEMO else 1 for k in SC)
print(f"OK -> {dest}  | guiones: {len(SC)} | tomas totales: {ntomas}")
