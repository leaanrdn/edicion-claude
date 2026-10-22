# -*- coding: utf-8 -*-
"""Arma y VALIDA los bloques de avatar (105-112 fonemas) de las 18 réplicas MimoTag.
Corre el contador rioplatense sobre cada bloque; imprime los fuera de rango; si todo OK,
escribe guiones/mimotag-replicas-9refes-bloques.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fonemas_rio import count

ACCENT = "Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído."

# id -> (GENDER, AGE, titulo, [ (dialogo, expresiones), ... ])
S = {
 "G1": ("FEMALE", 34, "Razones (R1)", [
  ("Te cuento las razones principales por las que el MimoTag es lo mejor que le puse a mi gato. Es un rastreador chiquito que se engancha al collar.", "Tono cercano y entusiasta de recomendación sincera."),
  ("Desde la aplicación lo ubicás fácil en el mapa aunque se haya ido ya bien lejos de casa. Usa la red de celulares Android y iPhone para saberlo.", "Actitud práctica, explicando con seguridad tranquila."),
  ("Si no aparece por ningún lado, desde el teléfono lo hacés sonar y en un ratito nomás lo encontrás durmiendo atrás del placard, bien tranquilo.", "Sonrisa leve y cómplice de dueña de gato."),
  ("Y lo mejor de todo es que aguanta el agua y el polvo. Así que puede vivir arriba del techo todo el santo día y no le pasa absolutamente nada.", "Expresión relajada y confiada, sin preocupación."),
  ("La pila dura hasta un año entero. Llevalo ahora mismo con hasta cuarenta y tres por ciento de descuento y con el envío gratis bien directo a tu casa.", "Cierre resolutivo y cordial, invitando a aprovechar."),
 ]),
 "G2": ("MALE", 30, "Lanzamiento (R2)", [
  ("Che, viste el nuevo MimoTag. Es un rastreador chiquito para el collar del gato que anda perfecto con iPhone y también con cualquier celular Android.", "Tono de novedad y energía, presentando algo que vale la pena."),
  ("La pila le dura hasta un año entero y encima es bien resistente al agua y al polvo, así que lo lleva puesto todo el santo día bien tranquilo.", "Actitud franca y directa, con respaldo de producto."),
  ("Desde la aplicación lo ubicás cómodo en el mapa, lo hacés sonar cuando se esconde, o activás el modo perdido si algún día no vuelve a casa.", "Expresión clara y práctica, mostrando lo fácil que es."),
  ("Para esos gatos escurridizos que se mandan a los techos del barrio es una verdadera salvación. Vas a saber siempre dónde anda metido tu michi.", "Gesto tranquilizador, con complicidad de dueño de gato."),
  ("Llevando dos o tres unidades te llevás hasta cuarenta y tres por ciento de descuento, y encima con el envío gratis bien directo hasta la sucursal.", "Cierre entusiasta, presentando la oferta como oportunidad."),
 ]),
 "G3": ("FEMALE", 40, "Q&A un minuto (R3)", [
  ("Sirve el MimoTag para tu gato. Te lo cuento rapidito en menos de un minuto, así salís de la duda y decidís tranquila si te conviene o no.", "Tono resuelto y amistoso, como quien va al grano."),
  ("Le molesta puesto. Para nada, va bien enganchado al collar o al arnés y no pesa casi nada. Aguanta tranquilo la lluvia y la tierra sin ningún drama.", "Actitud práctica, respondiendo con seguridad."),
  ("Anda con tu teléfono. Sí, funciona perfecto con iPhone y con Android, elegís la aplicación y lo configurás en menos de dos minutos, sin vueltas.", "Expresión clara y directa, transmitiendo simpleza."),
  ("Y la pila cuánto dura. Hasta un año enterito, y la cambiás vos misma en segundos. Si se pierde, lo ubicás rápido en el mapa o lo hacés sonar.", "Gesto de confianza, resolviendo la última objeción."),
  ("No importa qué gato tengas ni cuánto se escape de tu casa. Con el MimoTag puesto en el collar siempre vas a saber muy bien dónde está metido.", "Cierre cálido y seguro, cerrando la idea con convicción."),
 ]),
 "G4": ("FEMALE", 29, "Lifestyle (R4)", [
  ("A mi gata la dejo vivir su vida bien tranquila: el patio, los techos, hasta el jardín de la vecina de al lado. Y yo me quedo re tranquila igual.", "Tono cálido y relajado, con orgullo de dueña."),
  ("Si la dejo tan suelta por todos lados es porque lleva el MimoTag enganchado en el arnés. Desde la aplicación veo en el mapa exactamente dónde está.", "Expresión de seguridad afectuosa hacia la gata."),
  ("Y si algún día no vuelve a la hora de siempre, sé perfecto dónde salir a buscarla. Con tocar un botón la hago sonar y aparece enseguida, tranquila.", "Actitud tranquila y práctica, sin dramatismo."),
  ("Como aguanta tranquilo el agua y el polvo, lo tiene puesto siempre, llueva o truene. Es chiquito, no le molesta nada, y la pila le dura casi un año.", "Gesto de comodidad y confianza en el producto."),
  ("Desde que lo tiene puesto, ella se pasea por todo el barrio y yo duermo bien tranquila de noche. Buscalo en el link, que viene con el envío gratis.", "Cierre sereno y satisfecho, invitando con calma."),
 ]),
 "G5": ("FEMALE", 45, "Reframe (R5)", [
  ("La mayoría se piensa que esto es solamente para los gatos que se escapan de la casa todo el tiempo. Yo también lo pensaba exactamente así, la verdad.", "Tono reflexivo, como quien va a revelar algo."),
  ("Pero el verdadero motivo por el que mi gato usa siempre el MimoTag es otro bien distinto: es no vivir nunca más con el corazón en la boca, en serio.", "Expresión sincera y algo íntima, bajando el ritmo."),
  ("Los gatos se esconden en cualquier rincón, se cuelan por todos lados y encima no te avisan nada. Uno se queda con la duda todo el santo día.", "Gesto empático, describiendo una angustia conocida."),
  ("Con el Tag en el collar abro tranquila la aplicación y sé dónde está. Lo hago sonar si no aparece, y activo el modo perdido si se me va de casa.", "Actitud aliviada y resuelta, mostrando la solución."),
  ("La red de celulares Android y Apple me lo ubica igual, aunque esté lejos. Eso te cambia el día a día. Llevalo con descuento y con el envío gratis.", "Cierre tranquilizador y honesto, invitando sin presión."),
 ]),
 "G6": ("FEMALE", 27, "Sketch (R6)", [
  ("Chicas, mi novio me dejó. Y todo por una verdadera tontería. Resulta que sin querer le había puesto un MimoTag adentro de la mochila del trabajo.", "Tono dramático de comedia, exagerando el chiste."),
  ("Y el flaco me mira y me dice, pero che, qué es esto. No sabés lo que es el MimoTag. Es un rastreador que le enganchás directo al collar a tu gato.", "Gesto cómplice y divertido, mirando a cámara."),
  ("Desde la aplicación ves cómodo en el mapa dónde está el gato, lo hacés sonar si se esconde, y encima te avisa si el bicho se aleja de tu casa.", "Actitud liviana y canchera, explicando entre risas."),
  ("Y el novio me dice, ah, mirá, para el gato está buenísimo eso. Y sí, mi amor, le contesté yo tranquila. Para el gato es una verdadera maravilla.", "Expresión pícara, disfrutando el remate."),
  ("Para el novio, en cambio, no funciona tan bien que digamos. Ya lo comprobé en carne propia. Igual, cero arrepentida. Conseguite el tuyo, con envío gratis.", "Cierre humorístico y desfachatado, cerrando el sketch."),
 ]),
 "G7": ("MALE", 38, "Storytime (R7)", [
  ("Mi gato tiene la mala suerte más increíble de todo el mundo, no sé ni cómo explicártelo bien. Es el rey absoluto de meterse en líos y problemas.", "Tono de anécdota, con humor resignado."),
  ("En un solo año se quedó encerrado en un galpón ajeno, se subió arriba de un camión estacionado y desapareció dos días enteros de mi propia casa.", "Expresión entre divertida y preocupada, recordando."),
  ("Mi miedo nunca fue realmente que le pase algo. Mi verdadero miedo era que le pase algo y que yo no tuviera ni idea de dónde estaba metido el pobre.", "Gesto sincero y algo tenso, mostrando el temor real."),
  ("Hace varios meses que usa un MimoTag en el collar y te juro que nos cambió la vida entera. Abro la aplicación y ahí lo veo, esté donde esté metido.", "Actitud aliviada y agradecida, más distendido."),
  ("Lo más gracioso de todo es que sigue siendo el gato más tranquilo de todo el planeta entero. Capaz por eso mismo le pasan todas estas cosas raras.", "Cierre cálido y con humor, cerrando el relato."),
 ]),
 "G8": ("FEMALE", 33, "3 razones vs AirTag (R8)", [
  ("Tres razones claras por las que a mi gato le terminé poniendo un MimoTag y no un AirTag como tenía pensado al principio. Prestá bien atención.", "Tono seguro de quien ya comparó y decidió."),
  ("Razón número uno. El AirTag anda solamente con iPhone. El MimoTag en cambio es dual, lo usás cómodo con iPhone o con Android, sin ningún problema.", "Actitud clara y didáctica, enumerando con firmeza."),
  ("Razón número dos. Está pensado especialmente para mascotas: se engancha al collar o al arnés sin molestarle y aguanta el agua y el polvo. No es un llavero.", "Expresión práctica, marcando la diferencia."),
  ("Razón número tres. Te avisa si el gato se aleja de la casa, lo hacés sonar para encontrarlo enseguida y encima tiene un modo perdido que es muy útil.", "Gesto convencido, rematando el argumento."),
  ("Al final es bien simple: esto está hecho para tu gato y se nota muchísimo en todo. Llevalo con descuento por cantidad y con el envío totalmente gratis.", "Cierre resolutivo, invitando con seguridad total."),
 ]),
 "G9": ("FEMALE", 36, "Estacional (R9)", [
  ("Llegan los días lindos de calor y tu gato lo sabe muchísimo antes que vos. De golpe quiere estar afuera todo el día, tomando sol en cualquier rincón.", "Tono cálido y observador, disfrutando la escena."),
  ("Nosotros lo dejamos bien tranquilo justamente porque lleva el MimoTag puesto en el collar. Es una chapita chiquita que nos dice al toque dónde está.", "Expresión relajada y afectuosa hacia el gato."),
  ("Desde la aplicación lo ubico rápido en el mapa cuando quiero. Y si de golpe se larga a llover, no pasa nada, porque aguanta tranquilo el agua y el polvo.", "Actitud despreocupada, mostrando la comodidad."),
  ("Y si algún día no vuelve justo a la hora de la comida, agarro el teléfono, lo hago sonar y el muy vago aparece enseguida por el fondo del jardín.", "Gesto divertido y cariñoso, con complicidad."),
  ("Disfrutá tranquilo el buen tiempo sin perderle nunca el rastro a tu gato querido. Conseguite el MimoTag con descuento y con el envío gratis a tu casa.", "Cierre sereno y alegre, invitando con calma."),
 ]),
 "P1": ("MALE", 35, "Razones (R1)", [
  ("Te cuento las razones principales por las que el MimoTag es lo mejor que le puse a mi perro. Es un rastreador chiquito que se engancha al collar.", "Tono cercano y entusiasta de recomendación sincera."),
  ("Desde la aplicación lo ubicás fácil en el mapa aunque se haya escapado ya bien lejos. Usa la red de celulares Android y iPhone para saberlo al toque.", "Actitud práctica, explicando con seguridad tranquila."),
  ("Te avisa apenas se aleja de la casa, y si anda cerca escondido en algún lado, desde el teléfono lo hacés sonar y lo encontrás enseguida, tranquilo.", "Expresión resuelta, mostrando lo útil que es."),
  ("Y lo mejor de todo es que aguanta el agua y el barro sin ningún problema. Así que se va con vos a todos lados, llueva o truene, sin ningún drama.", "Gesto confiado y relajado, sin preocupación."),
  ("La pila dura hasta un año entero. Llevalo ahora mismo con hasta cuarenta y tres por ciento de descuento y con el envío gratis bien directo a tu casa.", "Cierre resolutivo y cordial, invitando a aprovechar."),
 ]),
 "P2": ("MALE", 28, "Lanzamiento (R2)", [
  ("Che, viste el nuevo MimoTag. Es un rastreador chiquito para el collar del perro que anda perfecto con iPhone y también con cualquier celular Android.", "Tono de novedad y energía, presentando algo bueno."),
  ("La pila le dura hasta un año entero y encima aguanta el agua y el barro sin ningún drama, así que lo lleva puesto en cada paseo bien tranquilo.", "Actitud franca y directa, con respaldo de producto."),
  ("Desde la aplicación lo ubicás cómodo en el mapa, lo hacés sonar cuando se esconde, o activás el modo perdido si algún día se te escapó de la casa.", "Expresión clara y práctica, mostrando lo fácil."),
  ("Para esos perros aventureros que salen corriendo detrás de cualquier cosa es una verdadera salvación. Vas a saber siempre dónde anda metido tu perro.", "Gesto tranquilizador, con complicidad de dueño."),
  ("Llevando dos o tres unidades te llevás hasta cuarenta y tres por ciento de descuento, y encima con el envío gratis bien directo hasta la sucursal.", "Cierre entusiasta, presentando la oferta como oportunidad."),
 ]),
 "P3": ("FEMALE", 38, "Q&A un minuto (R3)", [
  ("Sirve el MimoTag para tu perro. Te lo cuento rapidito en menos de un minuto, así salís de la duda y decidís tranquilo si te conviene o no.", "Tono resuelto y amistoso, como quien va al grano."),
  ("Le molesta puesto. Para nada, va bien enganchado al collar o al arnés y no le suma nada de peso. Aguanta tranquilo la lluvia y el barro sin ningún drama.", "Actitud práctica, respondiendo con seguridad."),
  ("Anda con tu teléfono. Sí, funciona perfecto con iPhone y con Android, elegís la aplicación y lo configurás en menos de dos minutos, sin ninguna vuelta.", "Expresión clara y directa, transmitiendo simpleza."),
  ("Y la pila cuánto dura. Hasta un año enterito, y la cambiás vos mismo en segundos. Si se aleja de la casa te avisa al toque directo al teléfono.", "Gesto de confianza, resolviendo la última objeción."),
  ("No importa qué perro tengas ni cuánto se escape de tu casa. Con el MimoTag puesto en el collar siempre vas a saber muy bien dónde está metido.", "Cierre cálido y seguro, cerrando la idea con convicción."),
 ]),
 "P4": ("MALE", 32, "Lifestyle (R4)", [
  ("A nuestro perro lo llevamos a todas partes: el río, las sierras, el camping de fin de semana. Y vivimos cada salida bien tranquilos, la verdad.", "Tono cálido y aventurero, con orgullo de dueño."),
  ("Si vivimos todo eso tan relajados es porque siempre lleva su MimoTag enganchado en el collar. Desde la aplicación veo cómodo en el mapa dónde está.", "Expresión de seguridad afectuosa hacia el perro."),
  ("Y si se manda a explorar solo detrás de algún olor, sé perfecto dónde salir a buscarlo. Con tocar un solo botón lo hago sonar y aparece enseguida.", "Actitud tranquila y práctica, sin dramatismo."),
  ("Como aguanta el agua y el barro, se mete tranquilo al río con la chapita puesta y no pasa nada. Es liviano, no le molesta, y la pila dura un año.", "Gesto de comodidad y confianza en el producto."),
  ("Con el MimoTag puesto, las aventuras nunca se nos hacen largas ni tampoco preocupantes. Buscalo tranquilo en el link, que viene con el envío gratis.", "Cierre sereno y satisfecho, invitando con calma."),
 ]),
 "P5": ("FEMALE", 42, "Reframe (R5)", [
  ("La mayoría se piensa que esto es solamente para los perros que se escapan de la casa todo el tiempo. Yo también lo pensaba exactamente así, la verdad.", "Tono reflexivo, como quien va a revelar algo."),
  ("Pero el verdadero motivo por el que mi perro usa siempre el MimoTag es otro bien distinto: es tener la cabeza tranquila en absolutamente todo momento.", "Expresión sincera y algo íntima, bajando el ritmo."),
  ("Los perros aprovechan cualquier descuido: un portón abierto, una visita que entra, un ruido fuerte de golpe. Y salen disparados sin pensarlo mucho.", "Gesto empático, describiendo una situación conocida."),
  ("Con el Tag en el collar abro tranquila la aplicación y sé dónde está. Me avisa si se aleja de la casa, y activo el modo perdido si llega a pasar lo peor.", "Actitud aliviada y resuelta, mostrando la solución."),
  ("La red de celulares Android y Apple me lo ubica igual, aunque esté lejos. Eso te cambia el día a día. Llevalo con descuento y con el envío gratis.", "Cierre tranquilizador y honesto, invitando sin presión."),
 ]),
 "P6": ("FEMALE", 27, "Sketch (R6)", [
  ("Chicas, mi novio me dejó. Y todo por una verdadera tontería. Resulta que sin querer le había puesto un MimoTag adentro de la mochila del trabajo.", "Tono dramático de comedia, exagerando el chiste."),
  ("Y el flaco me mira y me dice, pero che, qué es esto. No sabés lo que es el MimoTag. Es un rastreador que le enganchás directo al collar a tu perro.", "Gesto cómplice y divertido, mirando a cámara."),
  ("Desde la aplicación ves cómodo en el mapa dónde está el perro, lo hacés sonar si se esconde, y encima te avisa si el bicho se aleja de tu casa.", "Actitud liviana y canchera, explicando entre risas."),
  ("Y el novio me dice, ah, mirá, para el perro está buenísimo eso. Y sí, mi amor, le contesté yo tranquila. Para el perro es una verdadera maravilla.", "Expresión pícara, disfrutando el remate."),
  ("Para el novio, en cambio, no funciona tan bien que digamos. Ya lo comprobé en carne propia. Igual, cero arrepentida. Conseguite el tuyo, con envío gratis.", "Cierre humorístico y desfachatado, cerrando el sketch."),
 ]),
 "P7": ("FEMALE", 30, "Storytime (R7)", [
  ("Mi perro tiene la mala suerte más increíble de todo el mundo, no sé ni cómo explicártelo bien. Es el rey absoluto de meterse en líos y problemas.", "Tono de anécdota, con humor resignado."),
  ("En un solo año comió algo que no debía, se enredó feo en un alambrado y una tarde de tormenta se escapó por el portón abierto de mi propia casa.", "Expresión entre divertida y preocupada, recordando."),
  ("Mi miedo nunca fue realmente que le pase algo. Mi verdadero miedo era que le pase algo y que yo no tuviera ni idea de dónde estaba metido el pobre.", "Gesto sincero y algo tenso, mostrando el temor real."),
  ("Hace bastante tiempo que usa un collar con MimoTag y te juro que nos cambió la vida entera. Abro la aplicación y ahí lo veo, esté donde esté metido.", "Actitud aliviada y agradecida, más distendido."),
  ("Lo más gracioso de todo es que sigue siendo el perro más tranquilo que conozco en toda mi vida. Capaz por eso mismo le pasan todas estas cosas raras.", "Cierre cálido y con humor, cerrando el relato."),
 ]),
 "P8": ("MALE", 40, "3 razones vs AirTag (R8)", [
  ("Tres razones claras por las que a mi perro le terminé poniendo un MimoTag y no un AirTag como tenía pensado al principio. Prestá bien atención.", "Tono seguro de quien ya comparó y decidió."),
  ("Razón número uno. El AirTag anda solo con iPhone. El MimoTag en cambio es dual, lo usás con iPhone o con Android, con la aplicación que ya tengas.", "Actitud clara y didáctica, enumerando con firmeza."),
  ("Razón número dos. Está pensado especialmente para mascotas: se engancha al collar o al arnés sin sumarle peso y aguanta el agua y el barro. No es un llavero.", "Expresión práctica, marcando la diferencia."),
  ("Razón número tres. Te avisa si el perro se aleja de la casa, lo hacés sonar para encontrarlo rápido y encima tiene un modo perdido que es muy útil.", "Gesto convencido, rematando el argumento."),
  ("Al final es bien simple: esto está hecho para tu perro y se nota muchísimo en todo. Llevalo con descuento por cantidad y con el envío totalmente gratis.", "Cierre resolutivo, invitando con seguridad total."),
 ]),
 "P9": ("MALE", 34, "Estacional (R9)", [
  ("Llegan los días lindos de calor y con mi perro nos la pasamos afuera: la plaza, el río, las caminatas largas de la tarde por todo el barrio.", "Tono cálido y activo, disfrutando la escena."),
  ("Vamos siempre bien tranquilos justamente porque lleva el MimoTag puesto en el collar. Es una chapita chiquita que me dice al toque dónde está en el mapa.", "Expresión relajada y afectuosa hacia el perro."),
  ("Se mete al agua con la chapita puesta y no pasa absolutamente nada de nada, porque el MimoTag aguanta bien tranquilo el agua, el barro y el polvo.", "Actitud despreocupada, mostrando la resistencia."),
  ("Y si en medio del picnic desaparece de golpe detrás de algún olor, agarro tranquilo el teléfono, lo ubico en el mapa y lo hago sonar al toque nomás.", "Gesto divertido, con complicidad de dueño."),
  ("Disfrutá tranquilo el buen tiempo sin perderle nunca el rastro a tu perro querido. Conseguite el MimoTag con descuento y con el envío gratis a tu casa.", "Cierre sereno y alegre, invitando con calma."),
 ]),
}

# --- ajuste fino automático a 105-112 (target 106-111) ---
import re
# muletillas removibles, ordenadas de menor a mayor pérdida de sentido (se sacan de a una)
TRIMS = [" totalmente", " exactamente", " muchísimo", " justamente", " realmente",
         " especialmente", " absolutamente", " perfecto", " cómodo", " rápido", " fácil",
         " nomás", " bien", " ya", " igual", " querido", " entero", " propia", " de todo",
         " que digamos", " tranquilo", " tranquila", " siempre", " un solo", " de golpe",
         " el pobre", " en serio", " la verdad", " directo", " de calor", " chiquito",
         " metido", " del jardín", " del barrio", " de mi vida", " principales", " enseguida"]
# inserciones para bloques cortos (anchor -> texto con anchor+relleno)
PADS = [("collar.", "collar del gato."), (" a mi ", " justo a mi "), (" es un rastreador", " es un buen rastreador"),
        (" que le ", " que vos le "), (" tu gato", " tu propio gato"), (" tu perro", " tu propio perro")]

def fit(dlg):
    d = dlg
    # trim si largo
    for _ in range(12):
        n = count(d)
        if n <= 112: break
        cut = False
        for t in TRIMS:
            if t in d:
                d2 = d.replace(t, "", 1)
                d2 = re.sub(r"\s+([.,])", r"\1", d2).replace("  ", " ").replace(" ,", ",")
                if count(d2) < n:
                    d = d2; cut = True; break
        if not cut: break
    # pad si corto
    for _ in range(6):
        n = count(d)
        if n >= 105: break
        pad = False
        for a, b in PADS:
            if a in d and b not in d:
                d = d.replace(a, b, 1); pad = True; break
        if not pad: break
    return d.strip()

for sid in S:
    g, a, tit, blocks = S[sid]
    S[sid] = (g, a, tit, [(fit(dlg), expr) for dlg, expr in blocks])

# --- validar ---
bad, total = [], 0
for sid, (g, a, tit, blocks) in S.items():
    for i, (dlg, expr) in enumerate(blocks, 1):
        n = count(dlg); total += 1
        if not (105 <= n <= 112):
            bad.append((sid, i, n, dlg))
print(f"bloques totales: {total}")
if bad:
    print(f"FUERA DE RANGO: {len(bad)}")
    for sid, i, n, dlg in bad:
        d = "CORTO" if n < 105 else "LARGO"
        print(f"  {sid} b{i}: {n} {d} | {dlg}")
    sys.exit(1)

# --- escribir markdown ---
GATOS = [k for k in S if k.startswith("G")]
PERROS = [k for k in S if k.startswith("P")]
out = ["# MIMOTAG — réplicas 9 refes · BLOQUES de avatar (imagen→video lip-sync)\n",
       "Bloques listos para copiar y pegar en el motor de avatar. Cada bloque = una toma, "
       "**105-112 fonemas** (verificado con `fonts-tools/fonemas_rio.py`). Números en palabras, "
       "sin signos prohibidos. El producto MimoTag lo agrega Leandro en la imagen/edición.\n",
       "- **G1-G9 → GATOS** · **P1-P9 → PERROS** (mismo molde por número, escenario adaptado)\n",
       "\n---\n\n# GATOS\n"]
def emit(keys):
    lines = []
    for sid in keys:
        g, a, tit, blocks = S[sid]
        lines.append(f"## {sid} — {tit}\n")
        for dlg, expr in blocks:
            lines.append(f"[UGC, {g}, {a}, ARGENTINIAN.]")
            lines.append(f'Diálogo: "{dlg}".')
            lines.append(f"Expresiones: {expr}")
            lines.append(f"ACCENT: {ACCENT}\n")
        lines.append("---\n")
    return lines
out += emit(GATOS)
out.append("\n# PERROS\n")
out += emit(PERROS)
dest = Path(r"C:/Users/user/Downloads/EdicionClaude/guiones/mimotag-replicas-9refes-bloques.md")
dest.write_text("\n".join(out), encoding="utf-8")
print("OK ->", dest)
