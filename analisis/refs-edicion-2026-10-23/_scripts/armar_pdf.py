"""PDF «recursos nuevos para implementar» (refs 23-10): notas del coordinador + hoja de la muestra + FICHA del agente.

Uso: python armar_pdf.py   → Downloads/RECURSOS-NUEVOS-PARA-IMPLEMENTAR-23-10.md + .pdf (gemelos)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parent
FAB = BASE / "fabricado"
DOWN = Path("C:/Users/user/Downloads")
MD = DOWN / "RECURSOS-NUEVOS-PARA-IMPLEMENTAR-23-10.md"
REL_FAB = "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado"   # relativo a Downloads/

# (carpeta, título, grupo, nota del coordinador)
RECURSOS = [
    ("ESCALA", "ESCALA EN EL SUB", 1,
     "**Ref:** v04 («atención» y «sígueme» más grandes dentro del sub). **Para Mentra:** la cifra o la palabra clave "
     "DENTRO del sub («15 GOTAS», «60 DÍAS») sin cambiar de lectura. **Motor:** etiquetas de escala del sub en `subs.py` "
     "(una palabra marcada en el guión/ficha). **Choque:** ninguno."),
    ("STICKER_MARCA", "STICKER DE MARCA (el producto al nombrarlo)", 1,
     "**Ref:** v16 (logo de cada página bajo su nombre), v07 (logo de Claude). **Para Mentra:** el frasco/gotero al decir "
     "«Mentra» o «gotero». **Motor:** un FLOTANTE con apertura POP anclado a la palabra (`insert_recuadro.py` / `pips[]`). "
     "**Choque:** ninguno."),
    ("PLACA_LLENA", "PLACA QUE SE LLENA", 1,
     "**Ref:** v04 (tabla 4x4 que se completa sobre la laptop). **Para Mentra:** la línea de tiempo «2 semanas → 1 mes → "
     "3 meses» que ya dicen varios FOUNDER, o «4 señales». **Motor:** placa animada (familia CHECKLIST / `placas_color.py`) "
     "con un paso por palabra. **Choque:** ninguno."),
    ("CHIPS", "CHIPS CONTADOR", 1,
     "**Ref:** v11 (3 íconos que cuentan «tres» antes del 1.º). **Para Mentra:** «tres razones», «tres causas». Es el CHIP "
     "que figura en «no existe todavía» del catálogo. **Motor:** elemento nuevo en `scripts/componer/`. **Choque:** ninguno."),
    ("CTA_ACTUADO", "CTA ACTUADO (card de comentario que se tipea)", 1,
     "**Ref:** v15 (card que tipea «script» con la voz), v13, v08. **Para Mentra:** «te lo dicen estos comentarios» → la "
     "card REAL de `comments/` se escribe mientras se dice. **Motor:** extender `card_comentario.py` / `pegar_comentario.py` "
     "con la animación de tipeo. **Choque:** ninguno."),
    ("BYN", "B/N COMO CÓDIGO", 1,
     "**Ref:** v07 (B/N = «lo que no hay que hacer»), v10 (pausa REC). **Para Mentra:** el «antes» o el dolor (la noche sin "
     "dormir) en B/N y la solución en color. **Motor:** filtro por tramo en el paso de fx. **Choque:** ninguno."),
    ("DESENFOQUE", "FONDO DESENFOCADO AL ENTRAR UN RECURSO", 1,
     "**Ref:** v13 (el fondo se desenfoca y oscurece cuando entra una ventana o placa). **Para Mentra:** al entrar el "
     "producto, una reseña o un comentario grande: sube el contraste sin tapar a la persona. **Motor:** usa el recorte que "
     "el motor ya hace (`matte_matanyone.py`) durante el tramo del recurso. **Choque:** ninguno."),
    ("DETRAS", "DETRÁS DE LA CABEZA", 2,
     "**Ref:** 6 de 16 (v08, v10, v11, v12, v13, v15). **Para Mentra:** 1-3 palabras que se DICEN en ese momento («PITIDO») "
     "en el hueco de arriba, detrás del pelo, con la cara libre. **Motor:** capa de texto entre el fondo y la persona "
     "recortada. **Choque 1:** el gate `texto_vs_cara_final` (no declarable) lo frena → hay que decidir si se habilita como "
     "recurso declarado que mide cuánto texto queda visible (≥ 60 %)."),
    ("CIFRA", "CIFRA GIGANTE (sándwich detrás/delante)", 2,
     "**Ref:** v10 («+50» de 700 px detrás de la cabeza, «al mes» delante), v08 (1·2·3). **Para Mentra:** sólo cifras que "
     "se dicen: «+5000», «7 activos», «60 días». **Motor:** igual que DETRÁS + una 2.ª capa delante. **Choque 1** (mismo gate)."),
    ("MAQUINA", "MÁQUINA DE ESCRIBIR (sólo en el arranque)", 2,
     "**Ref:** v04 (2 renglones que se tipean con cursor en 0-3 s; después seco). **Para Mentra:** una opción más del POOL "
     "del arranque 0-3 s. **Motor:** animación nueva de sub/texto eventual. **Choque 6:** «2 renglones → sólo REVELA / "
     "REVELA SECO» → propuesta: permitirla sólo en el arranque."),
    ("TARJETA", "SUB EN TARJETA BLANCA", 2,
     "**Ref:** v06 (frase entera en caja blanca, texto negro, cambio seco; 0 recursos más). **Para Mentra:** FOUNDER sin "
     "material extra, o una variación de sub. **Motor:** estilo de sub con caja opaca en `subs.py`. **A decidir:** hoy "
     "ningún sub de la casa lleva caja salvo K-BOLD (caja detrás de la palabra dicha)."),
    ("LETTERBOX", "LETTERBOX", 3,
     "**Ref:** v14 (ventana entre barras negras; cartel fijo en la barra de arriba). **Para Mentra:** réplicas de una "
     "referencia con ese formato. **Motor:** formato nuevo de cuadro (recorte, nunca achicar la persona)."),
    ("POPOUT", "POP-OUT (la cabeza rompe el marco)", 3,
     "**Ref:** v12 «marco recortado». **Para Mentra:** presentar a la autoridad (founder/doctor) con un marco. **Motor:** "
     "extiende MARCO (`marco_pip.py`) con el recorte por encima del borde."),
    ("CONSTELACION", "CONSTELACIÓN (cards que se acumulan alrededor de la cara)", 3,
     "**Ref:** v02 (7 cards, una por ítem de una lista, nadie sale hasta el final). **Para Mentra:** los 7 activos, los "
     "síntomas, «todo lo que probaste». **Motor:** extender `cards_escalonadas.py` con posiciones alrededor de la cabeza "
     "medida (YOLO). Densa: mejor en tramos de lista."),
    ("CAPITULO", "CAPÍTULO (placa entre bloques)", 3,
     "**Ref:** v11 (fundido a blanco → placa «1. Frame» → split), v10 (hoja de cuaderno #1 #2 #3). **Para Mentra:** "
     "guiones de «3 razones» separados en bloques. **Motor:** placa a pantalla completa (`placas_color.py`) + fundido."),
    # 2.ª tanda (23-10 noche): más muestras por video — textos eventuales y detrás de la cabeza
    ("v13d_CIFRA-CORAL", "EVENTUAL · CIFRA GIGANTE EN COLOR (3 tamaños)", 1,
     "**Ref:** v13 («DEJA MÍNIMO / 24HRS / ENTRE VÍDEOS» y después «1 DÍA»: la cifra en coral ×2 del renglón chico, corte "
     "seco). **Para Mentra:** cada valor que se dice («15 GOTAS», «NOCHE», «60 DÍAS»). **Va con:** corte + reencuadre "
     "(punch-in) al volver el sub, y el sub siguiente REVELA palabra por palabra. **Motor:** texto eventual de 3 renglones "
     "con 1 acento. **Choque:** ninguno."),
    ("v09d_EVENTUAL-2-TAMANOS", "EVENTUAL · 2 TAMAÑOS (serif chica + MAYÚSCULA grande)", 1,
     "**Ref:** v09 («en oferta / EXPONENCIAL», en el único tramo a pantalla completa de un video en pantalla dividida). "
     "**Para Mentra:** «gotero / SUBLINGUAL», «sin / RECETA». **Apertura:** POP seco de 1 cuadro, 4 cuadros ANTES de que "
     "se oiga. **Choque:** sub y eventual conviven (la casa: una sola lectura por tramo)."),
    ("v11c_CTA-AMARILLO", "EVENTUAL · CTA QUE SUBE CON DESENFOQUE", 1,
     "**Ref:** v11 («COMENTARIOS» amarillo que sube ≈170 px con desenfoque y opacidad, ≈15 cuadros, con 3 chips que se "
     "desvanecen detrás). **Para Mentra:** «comentá», «2x1», «ENVÍO GRATIS». **Choque:** sub y eventual conviven."),
    ("v10c_PALABRAS-ENORMES", "EVENTUAL · UNA PALABRA ENORME POR ÍTEM (cada una con otra apertura)", 1,
     "**Ref:** v10 (Pillar · Theme · Topic · Format: marco de 1 cuadro, fundido con desenfoque, pop con rebote, letras "
     "desfasadas). **Va con:** corte + reencuadre en CADA palabra, alternando plano abierto/cerrado. **Para Mentra:** los "
     "activos, las 3 razones. **Motor:** eventual por palabra + punch-in 1,0↔1,3 (nunca < 1,0)."),
    ("v01b_REPETIDA-X3", "EVENTUAL · PALABRA REPETIDA (un golpe por repetición)", 1,
     "**Ref:** v01 («MUY» ×3 en 3 huecos). **Criterio de Leandro:** sólo con ×3-×4 repeticiones (nunca ×2) y el tamaño lo "
     "da el ancho (2 caracteres → ≈×3). **Para Mentra:** «no descansar, no dormir, no disfrutar, no escuchar» (H39 ad10). "
     "**Choque:** ninguno."),
    ("v08a_CARTEL-DETRAS", "DETRÁS · CARTEL GIGANTE CON LETRAS TAPADAS", 2,
     "**Ref:** v08 (cartel que ocupa el ancho y la cabeza tapa 2 letras). **Criterio:** lo tapado NUNCA es la palabra "
     "clave. **Choque 1** (gate `texto_vs_cara_final`)."),
    ("v08b_CIFRAS-123", "DETRÁS · CIFRAS 1·2·3", 2,
     "**Ref:** v08 (números que anticipan una enumeración, el del medio detrás de la cabeza). **Para Mentra:** «tres "
     "razones», «dos formas». **Choque 1**."),
    ("v11a_VENTANA-GIRA", "DETRÁS · VENTANA EN PERSPECTIVA QUE ENTRA GIRANDO", 2,
     "**Ref:** v11 (ventana de app torcida que se endereza en 10 cuadros, detrás del pelo). **Para Mentra:** la página "
     "de Mentra, una reseña, un estudio. **Choque 1**."),
    ("v01d_PLACA-MANOS", "DETRÁS · PLACA DETRÁS DE LAS MANOS", 2,
     "**Ref:** v01 (placas que quedan detrás de las manos que gesticulan). **Límite:** sin GPU sólo pasa la piel; la "
     "manga queda detrás. **Choque 1**."),
    ("v13a_HOOK-DETRAS", "DETRÁS · CARTEL DEL HOOK DETRÁS DE LA CABEZA", 2,
     "**Ref:** v13 (el cartel del arranque detrás de la cabeza, con la palabra clave en coral siempre legible). **Para "
     "Mentra:** una opción más del POOL del arranque. **Choque 1** + `cartel_hook_una_altura`."),
]
GRUPO = {1: "Grupo 1 · sin choque, se pueden implementar ya",
         2: "Grupo 2 · necesitan tu respuesta a un choque",
         3: "Grupo 3 · para réplicas o formatos especiales"}

INTRO = """# Recursos nuevos para implementar — de las 16 referencias del 23-10

Escrito para: Leandro y la sesión que los implemente.

**Qué es esto.** De las 16 referencias salieron {n} recursos útiles para Mentra. Cada uno está **fabricado por Claude sobre
material nuestro** (founder de Mentra, frases reales) y puesto **al lado de la referencia**.
- **Cómo se replicó:** el tramo ENTERO de la referencia, capa por capa, con su estilo: el subtítulo (renglones, peso de la
  letra, posición, apertura o seco), el cartel y su papel en la historia, los textos eventuales y el inserto. Cada recurso
  trae su ESPEC (el análisis de la referencia y la tabla «referencia → nuestro»).
- **Estado:** son prototipos. NO están en el motor ni en el catálogo; para eso falta tu «sí» (y en el grupo 2, tu
  respuesta al choque).

**Cómo ver cada muestra** (carpeta `Downloads/MUESTRAS-RECURSOS/`, archivos `MUESTRA-<NOMBRE>.mp4`):
- La referencia va a la izquierda y lo nuestro a la derecha.
- El video se ve **2 veces seguidas**: primero con el **audio de la referencia**, después con el **nuestro**. El rótulo
  amarillo «SUENA» dice cuál se escucha.

**Costo de fabricarlas:** {costo}

**Análisis completo** (16 videos, criterios, choques): `Downloads/ANALISIS-REFS-EDICION-2026-10-23.md`.

## Índice
{indice}
"""

PLAN = """
## Cómo se implementa cada uno (el mismo camino para todos)
1. **Rama git** nueva (`recurso-<nombre>`) y **copia previa** en `_backup-motor/<fecha>-<recurso>/` antes de tocar el motor.
2. **Pasar el prototipo a `scripts/componer/`** (o a `subs.py` si es del sub), con un **campo en `_edicion.json`** para
   pedirlo por pieza: qué palabra lo dispara, dónde va y cuánto dura. El prototipo y su ficha están en
   `analisis/refs-edicion-2026-10-23/fabricado/<NOMBRE>/` (`FICHA.md` + `_scripts/`).
3. **Medirlo en el cierre**: entra contra su palabra (cuadros), no tapa la cara, una lectura por tramo, contraste.
   Si toca un gate no declarable, primero se decide el choque.
4. **Muestra fija** en `Downloads/MUESTRAS-RECURSOS/` + una entrada en `Downloads/RECURSOS-EDICION.md` con su nombre corto.
5. **Piloto en UNA pieza real**, después de entregar la tanda en curso (nunca durante), y se compara con la misma pieza
   sin el recurso.
6. Se asienta en `reglas/SUBS-CARTELES-OVERLAYS.md` o `reglas/BROLL.md` con `asentar_regla.py`.

Estimado por recurso: **300-600 k tokens y 1-2 h** (sin medición previa). El grupo 1 completo: ≈ 7 recursos.
"""

CRITERIOS = """
## Criterios para usarlos bien (salen de las 16 referencias)
- **Cuándo entra:** 1-3 cuadros ANTES de su palabra. Lo que PRESENTA a alguien, hasta 0,5 s antes. El logo, 1-3 cuadros
  DESPUÉS de que la palabra se lee.
- **Uno por idea, no por palabra.** Lo más importante del guión se dice SIN recurso encima.
- **El lado del sub lo decide dónde viven los recursos de todo el video** (recursos abajo → sub arriba del pelo, y al revés).
  Se elige una vez.
- **Una sola lectura por tramo:** si el recurso trae texto, el sub se apaga o el recurso lo reemplaza.
- **Un solo color de acento** (13 de 16 lo cumplen).
- **La animación se gasta en el arranque y en el CTA;** en el medio, todo seco.
- **Lo que se tapa es lo pasivo** (torso, brazo, pared); la cara, nunca.
- **Detrás de la cabeza:** sólo en el hueco de arriba, 1-3 palabras o una cifra que se dice en ese momento, con ≥ 60 % visible.
- **Plano cerrado → menos recursos; plano abierto → más capa gráfica.**
"""

CHOQUES = """
## Choques que frenan parte de esto (decidís vos; nada asentado)
1. **Detrás de la cabeza** contra el gate `texto_vs_cara_final`. Recomiendo habilitarlo como recurso declarado que mide
   cuánto texto queda visible (≥ 60 %). Frena: DETRÁS y CIFRA.
2. **Palabra por encuadre CHICA** (4 referencias) contra «sólo GRANDE» (22-10). Recomiendo mantener GRANDE en las renovadas.
3. **Marca consistente** contra el sub que varía por video. Recomiendo variar en las pruebas y congelar el estilo del ganador.
4. **Máquina de escribir en 2 renglones** contra «2 renglones → REVELA». Recomiendo permitirla sólo en el arranque 0-3 s.
   Frena: MÁQUINA.
5. **Ráfaga de 0,2 s** contra `micro_plano`. Recomiendo que no, por ahora.
6. **Persona baja con aire arriba** contra `aroll_escala`. Recomiendo que el aire venga del prompt de la imagen, nunca de achicar.

Los otros 6 del análisis (luz, caja en el texto eventual, sub en la frente o en el torso, card que tapa el sub, sub apilado,
video sin recursos) recomiendo dejarlos como están.

## Lo que NO conviene implementar para Mentra (y por qué)
- **CARD DE PERFIL** (v04, v07): un anuncio no pide «seguir».
- **MEME-VENTANA** (v03): derechos y tono.
- **PIP MÓVIL** sobre pósters (v05), **ÓRBITA / PARED / COVER** (v12): son de contenido orgánico de creadores.
- **PLACA UI** literal (v08): Mentra no es software.
- **SEGUIMIENTO DE ROSTRO** (v12): no suma a la venta.
- **RÁFAGA** (v08), **sub apilado de 4 estilos** (v14), **luz** (v13, v16): chocan con reglas que conviene mantener.
"""


def leer(f):
    crudo = f.read_bytes()
    try:
        return crudo.decode("utf-8")
    except UnicodeDecodeError:          # algún agente lo guarda en cp1252 (Windows)
        return crudo.decode("cp1252")


def ficha(car, nombre="FICHA.md"):
    f = car / nombre
    if not f.exists():
        return f"_Sin {nombre}: el agente no lo dejó._"
    lineas = leer(f).splitlines()
    if lineas and lineas[0].startswith("#"):
        lineas = lineas[1:]
    # los títulos internos bajan a negrita para no romper el índice del PDF
    return "\n".join(re.sub(r"^#{1,6} (.*)$", r"**\1**", l).rstrip() for l in lineas).strip()


def main():
    costo = sys.argv[1] if len(sys.argv) > 1 else "ver el mensaje de entrega."
    hechos = [r for r in RECURSOS if (FAB / r[0] / "nuestro.mp4").exists()]
    indice = []
    cuerpo = []
    for g in (1, 2, 3):
        rs = [r for r in hechos if r[2] == g]
        if not rs:
            continue
        cuerpo.append(f"\n## {GRUPO[g]}\n")
        for carpeta, titulo, _, nota in rs:
            car = FAB / carpeta
            muestra = f"MUESTRA-{carpeta.replace('_', '-')}.mp4"
            par = json.loads(leer(car / "par.json"))
            indice.append(f"- {titulo} — grupo {g} — [{muestra}](MUESTRAS-RECURSOS/{muestra})")
            cuerpo.append(f"### {titulo}\n")
            tramo = f"{par['t0']:.1f}-{par['t1']:.1f}".replace(".", ",")
            cuerpo.append(f"Muestra: [{muestra}](MUESTRAS-RECURSOS/{muestra}) · referencia {par['ref']} {tramo} s\n")
            cuerpo.append(nota + "\n")
            if (car / "hoja.jpg").exists():
                cuerpo.append(f'<img src="{REL_FAB}/{carpeta}/hoja.jpg" style="width:100%;max-width:720px">\n')
            cuerpo.append("**Análisis de la referencia, capa por capa, y réplica (ESPEC):**\n\n" + ficha(car, "ESPEC.md") + "\n")
            if (car / "APERTURAS.md").exists():     # Leandro 23-10: la apertura de cada texto/sub, SIEMPRE
                cuerpo.append("**Apertura de cada texto y subtítulo:**\n\n" + ficha(car, "APERTURAS.md") + "\n")
            cuerpo.append("**Ficha técnica (cómo se fabricó):**\n\n" + ficha(car) + "\n")
    faltan = [r[1] for r in RECURSOS if r not in hechos]
    texto = INTRO.format(n=len(hechos), costo=costo, indice="\n".join(indice))
    if faltan:
        texto += "\n**No llegaron a fabricarse:** " + " · ".join(faltan) + "\n"
    texto += PLAN + CRITERIOS + "\n".join(cuerpo) + CHOQUES
    MD.write_text(texto, encoding="utf-8")
    r = subprocess.run([sys.executable, str(Path("C:/Users/user/Downloads/EdicionClaude/scripts/pdf/prompts_md_a_pdf.py")),
                        str(MD)], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr[-500:])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
