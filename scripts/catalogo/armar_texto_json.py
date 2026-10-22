"""armar_texto_json.py — catálogo de recursos (13-10): arma _CATALOGO-RECURSOS/texto.json (secciones 1-5) en el orden del
RECURSOS-EDICION.md. Las respuestas «verificado» son las de Gemma local (leer_frames --local) copiadas a mano."""
import json
from pathlib import Path

R = Path(r"C:\Users\user\Downloads\_CATALOGO-RECURSOS")
T = "R70/ad2 tramo 23.3-26.3 s (De noche, ese zumbido…)"
S1, S2, S3, S4, S5 = "1 · Subtítulos", "2 · Retoques del subtítulo", "3 · Letra", "4 · Cartel", "5 · Destacado"
out = []


def add(sec, nombre, texto, img, tipo, fuente, ver):
    if img and not (R / img).exists():
        img = None
    out.append({"seccion": sec, "nombre": nombre, "texto": texto, "img": img, "tipo": tipo, "fuente": fuente, "verificado": ver})


# ---- 1 ----
add(S1, "ESTÁNDAR", "Letra blanca con contorno negro suave, sin caja, dos o tres palabras por vez.", "img/subtitulos/ESTANDAR.jpg", "frame", T + " · estilo montserrat2", "sí — blanco, sin mayúsculas, sin caja")
add(S1, "PALABRA", "Una sola palabra por vez, en seco. Tres momentos seguidos.", "img/subtitulos/PALABRA.jpg", "tira", T + " · estilo palabra", "sí — una palabra por cuadro")
add(S1, "REVELA", "La frase aparece palabra por palabra y las anteriores se quedan.", "img/subtitulos/REVELA.jpg", "tira", T + " · revela:true", "sí — «se», «se hacía», «se hacía más»")
add(S1, "KARAOKE", "Blanco con la palabra que se dice pintada de amarillo, en mayúsculas.", "img/subtitulos/KARAOKE.jpg", "frame", T + " · estilo 1", "sí — «zumbido» en otro color")
add(S1, "MANDARINA", "Igual que karaoke pero la palabra activa va en naranja.", "img/subtitulos/MANDARINA.jpg", "frame", T + " · estilo 2", "sí — «zumbido» en otro color")
add(S1, "GRITO", "Mayúsculas en Montserrat con la palabra activa sobre caja amarilla.", "img/subtitulos/GRITO.jpg", "frame", T + " · estilo 3", "sí — mayúsculas, caja amarilla tras ZUMBIDO")
for c, e in (("rojo", "4"), ("naranja", "5"), ("rosa", "karaoke_caja rosa"), ("azul", "karaoke_caja azul"), ("amarillo", "karaoke_caja amarillo"), ("verde", "karaoke_caja verde")):
    ver = {"rojo": "sí — caja roja", "naranja": "sí — caja naranja", "rosa": "sí — caja detectada como «morado» (el color es rosa #FF80FF)",
           "azul": "sí — caja azul", "amarillo": "sí — caja amarilla", "verde": "sí — caja verde"}[c]
    add(S1, f"KBOLD-{c}", f"Mayúsculas blancas; la palabra activa va sobre una caja {c}.", f"img/subtitulos/KBOLD-{c}.jpg", "frame", T + f" · estilo {e}", ver)
add(S1, "KBOLD-pop", "La caja de la palabra activa crece de golpe (pop). Tres cuadros del instante.", "img/subtitulos/KBOLD-pop.jpg", "tira", T + " · estilo 4 · cuadros a 0.90/0.93/1.00 s", "sí — caja roja tras ZUMBIDO en los tres cuadros")
add(S1, "KBOLD-fija", "Como KBOLD pero la caja no crece: aparece fija.", "img/subtitulos/KBOLD-fija.jpg", "frame", T + " · estilo 4 · kbold_anim:false", "sí — caja roja tras ZUMBIDO")
add(S1, "CAJA", "Letra más chica sobre una caja que cubre toda la frase.", "img/subtitulos/CAJA.jpg", "frame", T + " · estilo caja", "sí — caja oscura detrás de todo el texto")
add(S1, "POPPINS", "Poppins en negrita, blanca con contorno, el viejo «u7».", "img/subtitulos/POPPINS.jpg", "frame", T + " · estilo poppins", "sí — blanco, sin caja")
add(S1, "LIMPIO", "Inter simple, blanca, sin adornos.", "img/subtitulos/LIMPIO.jpg", "frame", T + " · estilo inter", "sí — blanco, sin caja")
add(S1, "DINÁMICO", "Carteles de Remotion con palabras grandes que cambian de lugar; no es el motor de subs.", "img/subtitulos/DINAMICO.jpg", "frame", "FOUNDER/FOUNDER-R3-GOTAS ad1 final.mp4 a 0.8 s (otro video, no el tramo común)", "sí — Gemma leyó «Hago este video» en blanco")
add(S1, "ROBLES", "Estilo ROBLES: palabra clave muy grande en el cartel de Remotion.", "img/subtitulos/ROBLES.jpg", "frame", "FOUNDER/FOUNDER-R3-GOTAS ad1 final.mp4 a 2.0 s (ese final mezcla dinámico y robles; no se renderizó aparte)", "no — Gemma leyó «pidieron» pero no confirma que sea el estilo ROBLES")
add(S1, "MARCA", "Subtítulo de las piezas de marca (vo_editor / titulos_marca).", None, "frame", "sin muestra", "no — necesita un proyecto MAQUETA con config de marca; no se armó para no pisar nada")
add(S1, "LUMINA", "Bloques de letra gruesa blanca: palabra chica arriba y la clave enorme abajo.", "img/subtitulos/LUMINA.jpg", "frame", T + " · skill subtitulos-lumina, modo seco", "sí — «ESE» y «ZUMBIDO» blancos, sin caja")
add(S1, "HOOKPOP", "Palabras del hook que aparecen creciendo (pop), en mayúsculas.", "img/subtitulos/HOOKPOP.jpg", "tira", T + " · ugc-broll-ad build_subs hook_anim", "sí — ZUMBIDO en mayúsculas, sólo sombra")
# ---- 2 ----
add(S2, "DORADO", "Una palabra del subtítulo pintada en dorado.", "img/retoques/DORADO.jpg", "frame", T + " · colores: dorado", "sí — «zumbido» en dorado")
add(S2, "SOMBRA", "Sombra negra baja a la izquierda, alta a la derecha.", "img/retoques/SOMBRA.jpg", "tira", T + " · silueta_fuerza 0.05 vs 1.0", "sí — la alta es la de la derecha")
add(S2, "ALTURA", "El subtítulo arriba, en el medio y abajo.", "img/retoques/ALTURA.jpg", "tira", T + " · mv 1350 / 900 / 250", "sí — arriba, medio, abajo")
add(S2, "TAMAÑO", "Subtítulo chico, estándar y grande.", "img/retoques/TAMANO.jpg", "tira", T + " · sub 100 / 134 / 180", "sí — más chico a la izquierda, más grande a la derecha")
add(S2, "MAYÚS", "El subtítulo todo en mayúsculas.", "img/retoques/MAYUS.jpg", "frame", T + " · mayus:true", "sí — «ESE ZUMBIDO»")
add(S2, "RENGLÓN", "Un renglón extra debajo del subtítulo («Sólo de noche»).", "img/retoques/RENGLON.jpg", "frame", T + " · sub_renglones", "sí — se leen los dos renglones")
# ---- 3 ----
for ident, nombre, txt, ver in (
    ("MONTSERRAT", "MONTSERRAT", "Montserrat ExtraBold, la letra base del estándar.", "sí — «Montserrat»"),
    ("APRETADA", "APRETADA", "Montserrat con las letras más juntas.", "sí — «Montserrat Apretada»"),
    ("POPPINS", "POPPINS", "Poppins Bold, redondeada.", "sí — «Poppins»"),
    ("ANTON", "ANTON", "Anton, alta y condensada para titulares.", "sí — «Anton»"),
    ("BEBAS", "BEBAS", "Bebas Neue, mayúsculas condensadas.", "sí — «BEBAS NEUE»"),
    ("ROBOTO", "ROBOTO", "Roboto Black, neutra y pesada.", "sí — «Roboto»"),
    ("MONO", "MONO", "Roboto Mono, ancho fijo tipo máquina.", "sí — «Roboto Mono»"),
    ("SERIF", "SERIF", "Instrument Serif cursiva, la de las marcas.", "sí — «Instrument Serif»"),
    ("REDHAT", "REDHAT", "Red Hat Display, peso 800.", "sí — «Red Hat Display»"),
    ("INTER", "INTER", "Inter Bold, limpia.", "sí — «Inter»"),
    ("EMOJI", "EMOJI", "Segoe UI Emoji: tres emojis de color.", "sí — 😴 🎧 💤"),
    ("FJALLA", "FJALLA (descartada)", "Fjalla One, descartada.", "sí — «Fjalla One»"),
    ("PASSION", "PASSION ONE (descartada)", "Passion One, descartada.", "sí — «Passion One»"),
    ("CRIMSON", "CRIMSON (dormida)", "Crimson Pro, dormida.", "sí — «Crimson Pro»"),
):
    add(S3, nombre, txt, f"img/tipografias/{ident}.jpg", "tarjeta", "fonts/ · tarjeta PIL 1080x360", ver)
# ---- 4 ----
C = "texto_pantalla.py sobre " + T
add(S4, "NEGRA", "Caja negra, letra blanca y la palabra «noche» en rojo.", "img/carteles/NEGRA.jpg", "frame", C + " · negra", "sí — caja negra, texto blanco, palabra roja")
add(S4, "AMARILLA", "Caja amarilla, letra negra.", "img/carteles/AMARILLA.jpg", "frame", C + " · amarilla", "sí — caja amarilla, texto negro")
add(S4, "BLANCA", "Caja blanca, letra negra.", "img/carteles/BLANCA.jpg", "frame", C + " · blanca", "sí — caja blanca, texto negro")
add(S4, "INVERTIDA", "Caja casi negra con borde blanco fino, letra blanca.", "img/carteles/INVERTIDA.jpg", "frame", C + " · invertida", "sí — caja negra, texto blanco")
add(S4, "LAVANDA", "Caja lavanda pálida, letra oscura.", "img/carteles/LAVANDA.jpg", "frame", C + " · tintada", "sí — caja lila, texto morado oscuro")
add(S4, "ALERTA", "Caja amarilla de alerta, letra negra.", "img/carteles/ALERTA.jpg", "frame", C + " · amarillo", "sí — caja amarilla, texto negro")
add(S4, "ROJA", "Caja roja, letra blanca.", "img/carteles/ROJA.jpg", "frame", C + " · roja", "sí — caja roja, texto blanco")
add(S4, "VERDE", "Caja verde, letra blanca.", "img/carteles/VERDE.jpg", "frame", C + " · verde", "sí — caja verde, texto blanco")
add(S4, "CONTORNO", "Sin caja: letra con contorno.", "img/carteles/CONTORNO.jpg", "frame", C + " · contorno", "no — Gemma sólo leyó el texto; no confirma el contorno")
add(S4, "MAYÚSCULA", "Sin caja, todo en mayúsculas.", "img/carteles/MAYUSCULA.jpg", "frame", C + " · mayuscula", "sí — «ESTO ME CAMBIÓ LA NOCHE» en mayúsculas")
add(S4, "BAJADA", "Cartel con una segunda línea chica debajo («(edición 55+)»).", "img/carteles/BAJADA.jpg", "frame", C + " · negra --bajada", "sí — «Esto me cambió la noche (edición 55+)»")
# ---- 5 ----
P = "presets_texto sobre " + T
for n, txt, ver, id_ in (
    ("PREGUNTA", "Pregunta que se apila renglón sobre renglón.", "sí — «Ese zumbido en»", "hook_pregunta_apilada"),
    ("REPITEN", "La frase se repite grande, todos a la vez.", "sí — «Ese zumbido EN EL»", "todos_repiten"),
    ("KEYWORD", "Dos niveles: una palabra chica y la clave enorme.", "sí — «ese ZUMBIDO»", "keyword_dos_niveles"),
    ("ATRIBUTO", "Frase chica con el atributo en mayúsculas dorado.", "sí — «Ese zumbido EN EL»", "atributos"),
    ("FANTASMA", "La palabra final entra como un fantasma, tenue y luego firme.", "sí — «Ese zumbido en EL»", "palabra_fantasma"),
    ("CIFRA", "Una cifra grande con su sustantivo debajo.", "sí — «+30 DÍAS»", "cifra_cruza_cortes"),
    ("ESCALONADO", "Dos carteles que entran uno después del otro, escalonados.", "sí — se lee «en el» (el primero ya salió)", "dos_carteles_escalonados"),
    ("ITEMS", "Enumeración: un ítem por vez en mayúsculas.", "sí — «OIDO» (el segundo ítem)", "enumeracion_items"),
    ("ESCALERA", "Nombre en escalera, palabra bajo palabra.", "sí — «ESE ZUMBIDO»", "nombre_producto"),
    ("CORO", "Las palabras se van acumulando en mayúsculas.", "sí — «ESE ZUMBIDO EN EL»", "coro_acumulado"),
    ("APILADA", "Lista apilada de dos palabras en mayúsculas.", "sí — «ZUMBIDO OÍDO»", "lista_apilada"),
    ("DETRÁS", "Palabra gigante detrás de la persona.", "sí — «ZUMBIDO»", "texto_detras_sujeto"),
):
    ident = n.replace("Á", "A")
    add(S5, n, txt, f"img/destacados/{ident}.jpg", "frame", P + f" · {id_}", ver)
add(S5, "CURADO", "No es un efecto: es el modo de usar ~2 destacados cada 10-12 s.", None, "frame", "—", "no aplica — es un modo, sin imagen")

json.dump(out, open(R / "texto.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "entradas;", sum(1 for x in out if x["img"]), "con imagen;", sum(1 for x in out if x["verificado"].startswith("sí")), "verificadas sí")
