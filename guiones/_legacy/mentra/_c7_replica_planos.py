# -*- coding: utf-8 -*-
"""c7 · RÉPLICA FIEL de A09, plano a plano.

A09 tiene **49 planos en 74,8 s**: media 1,53 s, mediana 1,30 s, y **28 de los 49 duran menos de
1,5 s**. Yo había pedido clips de 2,4-2,8 s y ~14 planos — un tercio del ritmo. Esto lo reemplaza.

Tres dispositivos del original que faltaban:
  · **el activo entra como COMIDA con rótulo en pantalla** (ostra «ZINC», espinaca «MAGNESIO»,
    almendras «L-ARGININA»), no como abstracción;
  · **el cartel muestra el DÍA del calendario** («14», «17»), no el número de semana;
  · **el cierre son CAPTURAS DE LA TIENDA**: ficha de producto, reseñas con estrellas y los packs
    con precio. Cuatro planos.

Un clip de 6-8 s del banco rinde 3-4 planos de 1,5 s, así que 46 planos no son 46 clips.
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
P = Path(__file__).parent / "mentra-r33-domingo-PRODUCCION.md"

# (bloque, [(seg, qué se ve, fuente)])   fuente: BANCO/<carpeta> · GENERAR · DERIVADA
PLAN = [
 ("HOOK", [
   (1.4, "ella se ceba un mate en la cocina, de noche, con el ambo puesto", "GENERAR · A"),
   (1.2, "cerrado de la mano cebando — mismo clip, otro tramo", "A (2º tramo)"),
   (1.6, "el gotero saliendo de la caja", "BANCO/4_PRODUCTO/UNBOXING"),
   (1.3, "la mano tacha un día en el calendario", "GENERAR · B"),
   (1.2, "tacha el siguiente — mismo clip", "B (2º tramo)"),
   (1.1, "tacha el tercero — mismo clip", "B (3er tramo)")]),
 ("EL ECO", [
   (1.5, "pasillo de hospital de noche, vacío", "GENERAR · C"),
   (1.4, "el oído por dentro, la zona del capilar encendida", "BANCO/2_MECANISMO/OIDO_MICROCIRCULACION")]),
 ("LA PRIMERA", [
   (1.8, "la toma del gotero bajo la lengua", "BANCO/4_PRODUCTO (⚠ la toma correcta)"),
   (1.3, "capilar del oído en corte", "BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE"),
   (1.2, "glóbulos avanzando lento", "BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE")]),
 ("LOS ACTIVOS UNO", [
   (1.6, "hoja de ginkgo real sobre madera + rótulo «GINKGO · abre el riego del oído»", "GENERAR · D"),
   (1.6, "naranja cortada + rótulo «HESPERIDINA · cuida la pared de los vasos»", "GENERAR · E"),
   (1.3, "el vaso que se abre y el flujo retoma", "BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE"),
   (1.2, "hoja de ginkgo disolviéndose en la sangre", "BANCO/3_INGREDIENTES")]),
 ("SEMANA UNO", [
   (1.2, "cartel de día: «7»", "GENERAR · F"),
   (1.7, "ella en la cama, se da vuelta y sigue durmiendo", "GENERAR · G"),
   (1.3, "el despertador que no la despierta", "BANCO/1_PROBLEMA/INSOMNIO_NOCHE")]),
 ("POR QUÉ", [
   (1.4, "la sangre que vuelve a fluir", "BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE"),
   (1.3, "el nervio auditivo, la señal que sube", "BANCO/2_MECANISMO/NEURONAS_NERVIO_VIAJAN"),
   (1.5, "la cóclea en espiral", "BANCO/2_MECANISMO/OIDO_MICROCIRCULACION"),
   (1.2, "el cerebro recibiendo la señal limpia", "BANCO/2_MECANISMO/CEREBRO")]),
 ("SEMANA DOS", [
   (1.2, "cartel de día: «14»", "DERIVADA de F"),
   (1.8, "ella saliendo de la guardia al amanecer, de espaldas", "GENERAR · H"),
   (1.4, "ella sentada en el sillón, tranquila", "BANCO/5_BIENESTAR/BIENESTAR_ALIVIO")]),
 ("LOS ACTIVOS DOS", [
   (1.6, "frutos rojos y carne magra + rótulo «VITAMINA B12 · sostiene el nervio»", "GENERAR · I"),
   (1.6, "hojas de té verde + rótulo «L-TEANINA · baja la alerta de la noche»", "GENERAR · J"),
   (1.3, "el nervio recuperando la vaina", "BANCO/2_MECANISMO/NEURONAS_NERVIO_VIAJAN"),
   (1.2, "las neuronas conectando", "BANCO/2_MECANISMO/NEURONAS_NERVIO_VIAJAN"),
   (1.5, "ella durmiendo de día con la persiana baja", "GENERAR · K")]),
 ("SEMANA TRES", [
   (1.2, "cartel de día: «21»", "DERIVADA de F"),
   (1.4, "ella en el living, de mañana", "BANCO/5_BIENESTAR/BIENESTAR_ALIVIO")]),
 ("EL DETALLE", [
   (1.5, "ella en una mesa larga, escuchando y riéndose", "BANCO/1_PROBLEMA/AISLAMIENTO_SOCIAL"),
   (1.3, "la mesa desde su lugar, sigue la charla", "BANCO/1_PROBLEMA/AISLAMIENTO_SOCIAL"),
   (1.4, "la mano que NO prende la radio al acostarse", "BANCO/5_BIENESTAR/BIENESTAR_ALIVIO"),
   (1.2, "el ventilador apagado", "BANCO/1_PROBLEMA/INSOMNIO_NOCHE")]),
 ("EL REMATE", [
   (1.3, "la sangre corriendo bien", "BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE"),
   (1.4, "la cóclea en calma", "BANCO/2_MECANISMO/OIDO_MICROCIRCULACION"),
   (1.6, "ella durmiendo de corrido", "BANCO/5_BIENESTAR o _EXCLUSIVOS/r14-"),
   (1.3, "ella despertándose descansada", "BANCO/5_BIENESTAR/BIENESTAR_ALIVIO")]),
 ("OFERTA", [
   (1.5, "el gotero en la mano, girándolo", "BANCO/4_PRODUCTO/PRODUCTO_FRASCO"),
   (1.4, "las gotas bajo la lengua", "BANCO/4_PRODUCTO/PRODUCTO_FRASCO"),
   (1.6, "captura: la ficha del producto en la tienda", "GENERAR · L (imagen fija)"),
   (1.5, "captura: las reseñas con estrellas", "GENERAR · M (imagen fija)"),
   (1.6, "captura: los packs con precio y envío", "GENERAR · N (imagen fija)"),
   (1.4, "el frasco apoyado, plano final", "BANCO/4_PRODUCTO/PRODUCTO_FRASCO")]),
]

FIJO = ("Plano cerrado, cámara fija. texto solo en español, nunca traducir al inglés. no ui.")
GEN = [
 ("A", "ella con el mate",
  "`ugc, iphone shot. Mujer argentina de 48 años con ambo de enfermera SENTADA en la mesa de su cocina de noche, cebándose un mate y MIRANDO EL MATE (no a cámara), bolso apoyado en la silla de al lado, luz cálida de la lámpara. Plano cerrado, de la cintura para arriba. no text. no ui.`",
  "`Veo 3.1:` `She pours water into the mate, takes one sip and sets it down. Two clean beats with a pause between them, so the clip can be cut in two. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`"),
 ("B", "el calendario tachado",
  "`ugc, iphone shot. Calendario de pared de papel COLGADO de frente, con los días del mes, y una mano de mujer entrando desde la derecha con un plumón rojo. Plano macro cerrado sobre la cuadrícula, sin cara en cuadro. no text. no ui.`",
  "`Veo 3.1:` `The hand draws a red cross over one day, pauses, crosses the next, pauses, crosses a third. Three clean marks with a beat between them. Macro push-in. Silent b-roll, no dialogue. no text. no ui.`"),
 ("C", "el pasillo de hospital",
  "`ugc, iphone shot. Pasillo de hospital de noche con luz fluorescente fría, camillas vacías contra la pared y una puerta doble al fondo. Plano general centrado, cámara a la altura del pecho, nadie en cuadro. no text. no ui.`",
  "`Veo 3.1:` `Slow forward travelling toward the double door. Silent b-roll, no dialogue. no text. no ui.`"),
 ("D", "GINKGO como planta, con rótulo",
  "`ugc, iphone shot. Hojas de ginkgo verdes frescas APOYADAS sobre una tabla de madera clara, luz natural de ventana, fondo de cocina desenfocado. Sobre la imagen, un rótulo sobrio en letras blancas que dice «GINKGO» y debajo, más chico, «abre el riego del oído». Plano macro cerrado y cenital, nadie en cuadro. " + FIJO + "`",
  "`Veo 3.1:` `A slow drift across the leaves; one leaf turns slightly. The text stays perfectly still. Silent b-roll, no dialogue. no ui.`"),
 ("E", "HESPERIDINA como cítrico, con rótulo",
  "`ugc, iphone shot. Naranja recién cortada al medio APOYADA sobre una tabla de madera, gotas de jugo alrededor, luz natural de ventana. Sobre la imagen, un rótulo sobrio en letras blancas que dice «HESPERIDINA» y debajo, más chico, «cuida la pared de los vasos». Plano macro cerrado y cenital, sin manos ni caras en cuadro. " + FIJO + "`",
  "`Veo 3.1:` `A drop of juice runs down the board. The text stays perfectly still. Silent b-roll, no dialogue. no ui.`"),
 ("F", "cartel del día (rinde tres)",
  "`3d render, minimal. Reloj de números tipo flip-clock APOYADO de frente sobre fondo negro, mostrando un único número grande en blanco, el número 7, luz cálida lateral y reflejo suave en la base. Plano cerrado y centrado sobre el cartel, cámara fija, nadie en cuadro. " + FIJO + "`",
  "`Veo 3.1:` `The flap turns over once and settles on the number. Static camera. Silent b-roll, no dialogue. no ui.`\n  → **DERIVADAS:** el mismo prompt con **«el número 14»** y con **«el número 21»**."),
 ("G", "ella se da vuelta y sigue durmiendo",
  "`ugc, iphone shot. Mujer argentina de 48 años ACOSTADA de costado en su cama a oscuras, dormida, sábanas revueltas, una franja de luz de la ventana sobre la cama. Plano cerrado desde el costado, de la cintura para arriba. no text. no ui.`",
  "`Veo 3.1:` `She turns over once and settles back to sleep without waking. Very slow push-in. Silent b-roll, no dialogue. no text. no ui.`"),
 ("H", "la salida de guardia",
  "`ugc, iphone shot. La MISMA mujer argentina de 48 años de la imagen de referencia —misma cara, mismo pelo, mismo ambo de enfermera—, DE ESPALDAS saliendo por la puerta de un hospital con un bolso al hombro, cielo celeste del amanecer al fondo. Plano cerrado, de la cintura para arriba, sin mostrar los pies. no text. no ui.`",
  "`Veo 3.1:` `She walks away from camera and tilts her head back toward the sky for a beat. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`"),
 ("I", "B12 como alimento, con rótulo",
  "`ugc, iphone shot. Frutos rojos y un trozo de carne magra APOYADOS sobre una tabla de madera, luz natural de ventana. Sobre la imagen, un rótulo sobrio en letras blancas que dice «VITAMINA B12» y debajo, más chico, «sostiene el nervio del oído». Plano macro cerrado y cenital, nadie en cuadro. " + FIJO + "`",
  "`Veo 3.1:` `A slow lateral drift across the board. The text stays perfectly still. Silent b-roll, no dialogue. no ui.`"),
 ("J", "L-TEANINA como té, con rótulo",
  "`ugc, iphone shot. Hojas de té verde sueltas APOYADAS sobre una tabla de madera junto a una taza humeante, luz cálida de fin de tarde. Sobre la imagen, un rótulo sobrio en letras blancas que dice «L-TEANINA» y debajo, más chico, «baja la alerta de la noche». Plano macro cerrado y cenital, nadie en cuadro. " + FIJO + "`",
  "`Veo 3.1:` `The steam rises slowly across the frame. The text stays perfectly still. Silent b-roll, no dialogue. no ui.`"),
 ("K", "dormir de día",
  "`ugc, iphone shot. La MISMA mujer argentina de 48 años de la imagen de referencia —misma cara, mismo pelo—, ACOSTADA y dormida en su cama a media mañana, con la persiana baja y una franja de luz cruzando la sábana, sin el ambo. Plano cerrado desde el costado, de la cintura para arriba. no text. no ui.`",
  "`Veo 3.1:` `The strip of light widens slowly across the sheet. Static camera. Silent b-roll, no dialogue. no text. no ui.`"),
]

CAPTURAS = """### Las tres capturas del cierre (L · M · N) — **imagen fija, no clip**

Es el dispositivo con el que cierra A09: **la tienda en pantalla**. No se generan con Veo — son
capturas reales del sitio, o mockups armados con los datos de `/marcas`. Van como inserts fijos de
~1,5 s cada una, con un push-in muy leve en la edición.

| | Qué se ve |
|---|---|
| **L** | la ficha del producto: el frasco, el nombre y los bullets de beneficios |
| **M** | las reseñas con estrellas y el total de opiniones |
| **N** | los packs con precio y **envío gratis** — el 3x2 destacado |

> **Ojo con la regla de copy:** los precios **no se dicen en el VO**, pero en pantalla sí pueden
> ir — es lo que hace el original. La línea hablada sigue siendo *«te dejo el link acá abajo»*.
"""


def tabla():
    L = ["## c7 · RÉPLICA PLANO A PLANO DE A09", "",
         "> **A09: 49 planos en 74,8 s** — media **1,53 s**, mediana **1,30 s**, y **28 de los 49**",
         "> duran menos de 1,5 s. **39 cortes/min.** El ritmo ES el formato: con planos de 2,5 s la",
         "> pieza se cae aunque el guión sea el mismo.",
         "> **Un clip de 6-8 s del banco rinde 3-4 planos**, así que estos 46 planos no son 46 clips.",
         "", "| Bloque | # | seg | Qué se ve | De dónde sale |", "|---|---|---|---|---|"]
    n = 0
    for bloque, planos in PLAN:
        for i, (seg, que, fuente) in enumerate(planos):
            n += 1
            L.append(f"| {bloque if i == 0 else ''} | {n} | {seg:.1f} | {que} | {fuente} |")
    total = sum(seg for _, ps in PLAN for seg, _, _ in ps)
    gen = sum(1 for _, ps in PLAN for _, _, f in ps if f.startswith("GENERAR"))
    banco = sum(1 for _, ps in PLAN for _, _, f in ps if f.startswith("BANCO"))
    L += ["", f"**{n} planos · {total:.0f} s · {n/(total/60):.0f} cortes/min.** "
              f"Del banco: **{banco}**. A generar: **{gen}** clips "
              f"(varios rinden 2-3 planos al cortarlos) + 3 capturas.", ""]
    L += ["### Los clips a generar", ""]
    for cod, nombre, img, veo in GEN:
        L += [f"**{cod} · {nombre}**", f"`Nanobanana Pro:` {img}", f"{veo}", ""]
    L += [CAPTURAS]
    return "\n".join(L)


t = P.read_text(encoding="utf-8")
marca = "\n---\n\n# 4 · LOS CUATRO OVERLAYS DE COMENTARIO"
if "## c7 · RÉPLICA PLANO A PLANO" in t:
    import re
    t = re.sub(r"## c7 · RÉPLICA PLANO A PLANO DE A09.*?(?=\n---\n\n# 4 ·)", "", t, flags=re.S)
t = t.replace(marca, "\n---\n\n" + tabla() + marca, 1)
P.write_text(t, encoding="utf-8")
print(tabla().split("\n\n")[3][:200])
print("\n-> sección agregada a mentra-r33-domingo-PRODUCCION.md")
