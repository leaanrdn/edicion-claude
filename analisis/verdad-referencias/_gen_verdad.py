import json, subprocess, sys, os
R = "C:/Users/user/Downloads/R68/_referencias"
OUT = "C:/Users/user/Downloads/EdicionClaude/analisis/verdad-referencias"
mus = json.load(open(R + "/_musica.json", encoding="utf8"))["referencias"]

def dur(n):
    o = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{R}/jj{n}.mp4"])
    return round(float(o.decode().strip()), 2)

def pl(t0, t1, quien, comp, tipo, medio, desc, costura=None, caja=None, bn=False):
    return {"t0": t0, "t1": t1, "quien": quien, "composicion": comp, "costura": costura, "caja": caja,
            "medio": medio, "bn": bn, "tipo_imagen": tipo, "desc": desc}

def lista(ts, filas, quien="broll", comp="full"):
    # filas: (tipo, medio, desc[, bn]) ; ts: lista de limites (len = filas+1)
    out = []
    for i, f in enumerate(filas):
        bn = f[3] if len(f) > 3 else False
        out.append(pl(ts[i], ts[i + 1], quien, comp, f[0], f[1], f[2], bn=bn))
    return out

def fin(ref, d, planos, trans, falsos, overl, sub, musica, broll_hasta, nd, hasta=None):
    aro = sum(p["t1"] - p["t0"] for p in planos if p["quien"] == "aroll")
    return {"ref": ref, "dur_s": d, "auditado_hasta_s": hasta, "planos": planos, "transiciones": trans,
            "cortes_falsos_scene": falsos, "overlays": overl, "subtitulo": sub, "musica": musica,
            "estructura": {"broll_hasta_s": broll_hasta, "pct_persona_sola": round(aro / d, 2)},
            "no_determinado": nd}

def sub(estilo, color, may, kar, y, fija, nota, hay=True):
    return {"hay": hay, "estilo": estilo, "color_caja": color, "mayusculas": may, "karaoke": kar,
            "y_centro": y, "altura_fija": fija, "nota": nota}

R_ = {}
# ---------------- jj1
d = dur(1)
S = 0.58
p = []
p.append(pl(0.0, 1.63, "broll", "split_h", "producto", None, "mano con frasco de ginkgo frente a una taza (parece foto con zoom lento)", S))
p.append(pl(1.63, 2.87, "broll", "split_h", "persona_muda", "video", "hombre con auriculares frente a laptop con ondas, penumbra", S))
p.append(pl(2.87, 3.87, "broll", "split_h", "persona_muda", "video", "primer plano de hombre calvo colocandose un audifono", S))
p.append(pl(3.87, 5.40, "broll", "insert", "producto", None, "blister y caja de betahistina en manos; medica detras ampliada ~1,35x", caja=[0.16, 0.51, 0.84, 0.82]))
p.append(pl(5.40, 10.47, "aroll", "full", "habla_a_camara", "video", "medica sola, lapicera en mano"))
p.append(pl(10.47, 14.70, "broll", "full", "persona_muda", "video", "medica al microscopio, de perfil, anota"))
p.append(pl(14.70, 19.07, "broll", "split_h", "persona_muda", "video", "hombre con vaso y pastillas, cocina rustica sepia", S))
p.append(pl(19.07, 24.10, "broll", "split_h", "persona_muda", "video", "la medica atendiendo a un paciente de espaldas", S))
p.append(pl(24.10, 26.90, "aroll", "full", "habla_a_camara", "video", "medica sola"))
p.append(pl(26.90, 29.40, "broll", "split_h", "producto", "video", "manos volcando pastillas de ginkgo", S))
p.append(pl(29.40, 31.33, "broll", "full", "persona_muda", "video", "medico mayor con estetoscopio, manos entrelazadas", bn=True))
p.append(pl(31.33, 33.43, "broll", "full", "persona_muda", "video", "manos tecleando, cenital", bn=True))
p.append(pl(33.43, 37.70, "aroll", "full", "habla_a_camara", "video", "medica sola"))
p.append(pl(37.70, 40.93, "broll", "split_h", "persona_muda", "video", "hombre de saco oscuro toma una pastilla; casi B/N; linea negra fina en la costura", S, bn=None))
p.append(pl(40.93, 44.80, "broll", "split_h", "3d", None, "3D hombre con mano en la oreja, oido iluminado, fondo celeste", S))
p.append(pl(44.80, 49.20, "broll", "split_h", "3d", None, "3D globulos rojos con particulas doradas", S))
p.append(pl(49.20, 53.13, "broll", "full", "3d", None, "3D celula ciliada con descargas electricas"))
p.append(pl(53.13, 56.07, "aroll", "full", "habla_a_camara", "video", "medica sola"))
p.append(pl(56.07, 61.13, "broll", "split_h", "3d", None, "3D estomago e higado, particula luminosa que viaja", S))
p.append(pl(61.13, 66.20, "broll", "apilado", "3d", None, "dos b-rolls apilados: pastilla en jugo gastrico / fibras nerviosas rojas; la medica no se ve", None))
p.append(pl(66.20, d, "aroll", "full", "habla_a_camara", "video", "medica sola hasta el final (una toma, sin cortes)"))
R_[1] = fin("R68-jj1", d, p,
    [{"t": 3.87, "tipo": "apertura"}], [[3.88, 3.95]], [],
    sub("caja_blanca_texto_negro", "blanco", False, False, 0.59, True, "caja blanca esquinas redondeadas, texto negro minuscula, 1-2 lineas, ancho <=85 %, y 58-60 % siempre igual (cae sobre la costura en los split)"),
    False, 66.2,
    ["plano 1 (frasco/taza) y blister del plano 4: foto o video de movimiento minimo", "reinicio o corte del clip de arriba a ~62,6 s", "costura exacta del plano 20 (dos b-rolls apilados, se dijo 50/50)",
     "medio (foto/video) de los 3D de los planos 15,16,17,19,20: la auditoria no lo dice", "plano 14: 'casi B/N' -> bn null", "t0 del insert (plano 4): la auditoria dice ~4,0 (apertura 3,87-4,0); aqui 3,87 y la apertura va en transiciones",
     "solo auditado 0-68 s; despues medica sola en una toma"], hasta=68.0)

# ---------------- jj2
d = dur(2)
p = []
p.append(pl(0.0, 0.80, "broll", "full", "3d", "video", "cerebro 3D desde arriba, izq. rojo-naranja inflamado, der. verde; linea negra fina al 50 % (una imagen o dos clips: no claro)"))
p.append(pl(0.80, 5.10, "broll", "full", "selfie_espejo", "video", "hombre ~40, buzo azul con capucha, gimnasio, celular en la mano"))
p.append(pl(5.10, 7.97, "broll", "full", "pov", "video", "mano abierta con sobre azul-celeste, mesa de madera"))
p.append(pl(7.97, 12.77, "broll", "full", "3d", "video", "3D realista cabeza transparente de obrero con casco, cerebro naranja, anillos en el oido"))
p.append(pl(12.77, 15.73, "broll", "full", "selfie", "video", "hombre ~40 en cabina de camion, sostiene parche corcho"))
p.append(pl(15.73, 18.27, "broll", "full", "3d", "video", "3D medico hombre ~30 de perfil, ojos cerrados, mano en la frente, fondo turquesa"))
p.append(pl(18.27, 20.73, "broll", "full", "3d", "video", "3D pixar hombre ~40, dedo detras de la oreja, caja en la otra mano, fondo azul vivo"))
p.append(pl(20.73, 22.97, "broll", "full", "selfie", "video", "hombre ~40 sonrie, remera beige, living, sobre abajo-izquierda"))
p.append(pl(22.97, d, "placa", "full", "endcard", None, "placa de diseno grafico sobre bosque; titulo, sobre, boton, lista, pildora; casi fija (anima icono de mano)"))
R_[2] = fin("R68-jj2", d, p, [{"t": 5.10, "tipo": "luz"}], [], [],
    sub("caja_blanca_texto_negro", "blanco", False, False, 0.72, True, "caja blanca redondeada, texto negro minuscula sin signos, 1-2 lineas, ancho 55-90 %, frase por frase; 'dia 0/7/20' son lineas del propio subtitulo"),
    True, d,
    ["plano 1: dos clips compuestos o una sola imagen con linea negra (no se ve claro)", "plano 9 (endcard): foto o video (casi fija, anima el icono de la mano) -> medio null", "si los selfies hablan (todo apunta a VO)",
     "tipografia exacta del subtitulo", "zooms leves de edicion (push-in del gimnasio)", "la costura del plano 1 no se carga (no es split de edicion)",
     "d_s: la auditoria dice 25,6; musica.json 25,5; se usa ffprobe"])

# ---------------- jj3
d = dur(3)
T = [0.0, 1.63, 3.40, 5.60, 6.60, 7.10, 9.10, 10.20, 12.07, 13.90, 15.80, 18.10, 22.00, 25.17, 29.23, 33.60, 34.97, 36.33, 37.70, 41.77, 45.43, 48.50, 51.70, 55.53, 58.87, 60.97, 63.83, 65.63, 67.27, 70.63, 73.57, 76.30, 79.20, 83.27, 87.33, 89.33, 91.43, 95.03, 97.53, 103.57, 105.63, 110.07, 112.07, 115.97, 118.70, 122.27, 124.73, 127.10, 129.77, 131.63, 133.77, 136.83, 138.63, 139.80, 143.87, d]
F = [
 ("3d","video","oreja gigante goteando sobre queso, 2 ratones cientificos (pixar)"),
 ("3d","video","3D medico translucido, cabeza de perfil naranja, anillos del oido"),
 ("otro","video","ilustracion/3D pictorico oscuro, hombre en bata tecleando, post-its; globo de historieta"),
 ("persona_muda","video","nuca/oreja con parche verde oliva, mano tocandolo"),
 ("persona_muda","video","hombre ~45 barba gris, primerisimo primer plano, sonrie, parche oliva"),
 ("2d","video","cigarras verdes gritando en canal auditivo rosado (animado)"),
 ("persona_muda",None,"hombre ~50 camisa azul, manos en las sienes, cerebro rojo con ondas"),
 ("3d","video","3D medico hombre ~28 sin remera, perfil, mano en la frente, turquesa"),
 ("persona_muda","video","hombre ~55 acostado de noche con celular, reloj 3:00",True),
 ("persona_muda",None,"mujer ~55 sweater en sillon, mano en la frente, laptop",True),
 ("persona_muda","video","hombre ~45 borde de la cama, se tapa los oidos, cerebro rojo + ondas"),
 ("3d","video","3D realista oscuro: busto calvo en remolino de burbujas de comentario"),
 ("pov","video","celular vertical en la cama con hilo de comentarios de foro"),
 ("3d","video","3D realista: hombre con campera y gorra enterrado bajo burbujas de comentario, tormenta"),
 ("persona_muda","video","hombre ~50 en mesa de cocina, pastillas en la palma, vaso, frascos"),
 ("persona_muda","video","hombre ~60 calvo sin remera, dedos en la oreja, espejo de bano"),
 ("persona_muda","video","desde atras del hombro: mano con gotero sobre la oreja, espejo de fondo"),
 ("pov","video","manos mostrando diadema tipo auricular con LED rojos"),
 ("3d","video","3D medico: canal auditivo con celulas ciliadas y grietas de lava, camara avanza"),
 ("persona_muda","video","medico ~50 explicando con las manos a un paciente (de perfil, recortado)"),
 ("persona_muda","video","manos juntando pila de frascos de remedios en una mesada"),
 ("persona_muda","video","cenital oscuro: manos tipeando en laptop"),
 ("persona_muda",None,"hombre ~60 anteojos, mano en el menton mirando laptop, ventana"),
 ("otro","video","foto real de mano con frasco ginkgo fusionada con estomago 3D por un tubo luminoso, sin costura"),
 ("pov","video","celular en el aire con app de sonido, dedo toca, living desenfocado"),
 ("pov","video","dedos sostienen audifono beige retroauricular"),
 ("3d","video","3D vaso sanguineo con globulos rojos y particulas doradas"),
 ("persona_muda","video","hombre ~40 camisa azul en oficina, se pellizca el puente de la nariz, cerebro rojo"),
 ("3d","video","3D medico translucido cabeza/cuello de perfil, nervio naranja que estalla"),
 ("3d","video","3D medula/nervio con descargas doradas hacia el cerebro"),
 ("3d","video","3D microcapilar con globulos rojos y particulas de colores"),
 ("3d","video","3D oido interno azul con nervio rojo inflamado"),
 ("3d","video","3D hombre ~28 de pie de perfil, fondo celeste, acercamiento a la oreja"),
 ("persona_muda","video","primer plano muy oscuro de ojos rojos de hombre ~55 iluminado por celular"),
 ("selfie","video","mujer ~45 en living, sobre en la mano, sube un parche a la oreja"),
 ("persona_muda","video","macro oreja/cuello hombre moreno, mano aprieta parche beige"),
 ("3d","video","3D cabeza de 3/4 por atras, oido interno brillante y parche beige"),
 ("pov","video","dos manos con hojas de ginkgo, espinaca y una flor"),
 ("3d","video","3D corte de piel con parche, esferas bajan por un capilar al oido interno"),
 ("3d","video","3D oido en corte con flujos de particulas y ondas rojas"),
 ("3d","video","3D pantalla dividida vertical: izq. pastilla en liquido gastrico, der. oreja/cuello con aureola dorada"),
 ("persona_muda","video","mujer ~35 coleta tipea en laptop, cerebro holografico verde + nervio"),
 ("3d","video","3D hombre ~28 sin remera, mano en la mandibula, mueca a sonrisa, naranja a verde"),
 ("3d","video","3D arteria roja con placa que se abre y deja pasar globulos"),
 ("3d","video","3D cerebro con columna neuronal, rayo cian a ondas calmas"),
 ("pov","video","mano con sobre Tinicalm en parque soleado"),
 ("persona_muda","video","mujer ~50 camisa blanca en la playa, cerebro verde holografico, sube la mano a la frente"),
 ("persona_muda","video","hombre ~65 tocando la guitarra, cerebro verde + nervio"),
 ("persona_muda","video","abuela ~65 en sofa habla con gestos a dos chicos"),
 ("persona_muda","video","hombre ~45 manejando de perfil, parche detras de la oreja"),
 ("persona_muda","video","hombre ~45 camisa azul, oficina, sonrie a camara con el sobre, lo sube hasta tapar media cara"),
 ("persona_muda","video","hombre ~35 en reunion, de perfil, escribe, parche en la oreja"),
 ("persona_muda","video","mujer ~40 en clase de yoga, ojos cerrados, parche"),
 ("producto","video","3D el sobre gira sobre su eje, degrade durazno-celeste; sello 30 DIAS translucido"),
 ("endcard","foto","placa de diseno grafico sobre bosque, quieta: titulo, sobre, lista, boton"),
]
p = lista(T, F)
assert len(p) == 55
p[40]["composicion"] = "split_v"; p[40]["costura"] = 0.5
p[54]["quien"] = "placa"
R_[3] = fin("R68-jj3", d, p,
    [{"t": 7.10, "tipo": "barra_luz"}, {"t": 22.00, "tipo": "disolvencia"}, {"t": 118.70, "tipo": "disolvencia"}],
    [[7.97, 8.57], [99.27, 101.93], [126.10, 126.40]],
    [{"t0": 4.23, "t1": 5.60, "tipo": "globo", "texto": "¡EL TINNITUS NO TIENE CURA!", "caja": [0.22, 0.05, 1.0, 0.40]},
     {"t0": 139.80, "t1": 143.87, "tipo": "sello", "texto": "30 DIAS", "caja": [0.88, 0.78, 0.97, 0.86]}],
    sub("mayus_caja_color_por_palabra", "naranja", True, True, 0.69, True, "mayuscula blanca extrabold con borde negro; caja naranja redondeada que salta de palabra en palabra; 2-4 palabras en 1-3 renglones, cambia cada 0,8-1,5 s; fijo y 68-70 % incluso sobre el split y la placa"),
    True, d,
    ["globo plano 3: edicion o dentro del clip, y si tiene animacion de entrada (t0 4,23 es el inicio de la ventana 4,23-4,73)", "planos 7, 10 y 23: foto con micro-zoom o video casi quieto -> medio null",
     "plano 39: clip de 6 s o dos clips unidos hacia 99,9", "punch-ins suaves de edicion (solo se vio camara 3D)", "si la mujer del 35 y el hombre del 51 mueven la boca",
     "aparato en la oreja del plano 16", "cerebros rojos/verdes: parte de la imagen o capa de edicion (se tratan como parte de la imagen, no overlays)", "tipografia del subtitulo; sonido/SFX",
     "B/N de los planos 9-10: del clip o filtro de edicion (bn=true igual)", "transiciones: t aproximado, T1 ~7,05-7,35 (t=7,10 segun tabla), T2 ~21,8-22,1, T3 ~118,5-118,9",
     "tipo_imagen de los planos 3, 24 = 'otro' (ilustracion pictorica / foto+3D fusionados)", "planos 4-5: el 5 tiene t0 6,60 y t1 ~7,10; plano 6 empieza ~7,2 en la tabla, aqui 7,10 (contiguo)"])

# ---------------- jj4
d = dur(4)
T = [0.0, 1.9, 3.9, 5.6, 8.1, 12.2, 14.6, 17.8, 21.7, 23.8, 26.2, 28.8, 31.4, 34.9, d]
F = [
 ("3d","video","render fantasia: anciano con capucha burdeos vierte liquido dorado en el oido de un joven"),
 ("persona_muda","video","medico ~50 con parche junto a la cara y caja Tinicalm en la otra mano, sonrie a camara"),
 ("persona_muda","video","primer plano de paciente acostado de perfil; medico con guantes azules, parche pegado bajo la oreja"),
 ("persona_muda","video","mujer ~42 coleta, remera roja, cocina, de perfil, se toca detras de la oreja"),
 ("3d","video","3D cabeza translucida de perfil, parche en el cuello, chorro arcoiris al oido"),
 ("3d","video","3D macro de capas de piel con el disco, lucecitas hacia capilares"),
 ("3d","video","3D corte del oido externo/medio/interno, coclea, particulas"),
 ("3d","video","3D microvasos rosa-rojos sobre bruma dorada"),
 ("pov",None,"POV de pasajero: bandeja de avion con sobre Tinicalm acostado, rodillas con jean"),
 ("selfie","video","mujer ~58 blusa floreada en parque, sube la caja hasta el menton"),
 ("selfie","video","mujer ~38 musculosa verde oliva en jardin, caja grande a la izquierda, mira a camara"),
 ("3d","video","silueta translucida de cabeza/cuello con orbe en el oido; caja y disco se acercan"),
 ("producto","video","3D caja que gira sobre su eje sobre durazno; sello '30' tenue"),
 ("endcard",None,"placa de diseno: titular, producto, boton MAS INFORMACION con mano que hace clic, lista, pildora al pie"),
]
p = lista(T, F); p[13]["quien"] = "placa"
R_[4] = fin("R68-jj4", d, p, [], [], [],
    sub("mayus_caja_color_por_palabra", "rojo", True, True, 0.75, False, "condensada bold mayuscula blanca con contorno negro, 2-3 lineas de 3-6 palabras; caja roja que sigue palabra por palabra con la voz; y 49 % (plano 1), 61 % (2), 78 % (3), 73-77 % (4-12), 67-71 % (13)"),
    False, d,
    ["objeto amarillo/negro junto al oido en el plano 1", "plano 9 (avion): video o foto quieta -> medio null", "plano 14 (endcard con animacion): medio null", "si en el plano 10 la mujer habla o solo rie",
     "si en el plano 13 aparece de verdad un sello '30' muy tenue (no se cargo como overlay)", "tipografia y color exacto de la caja roja", "zooms de edicion muy suaves",
     "y_centro 0,75 = valor dominante (planos 4-12); altura_fija false"])

# ---------------- jj5
d = dur(5)
pip = [0.03, 0.57, 0.52, 1.0]
T = [0.0, 0.43, 0.97, 1.43, 1.97, 2.5]
F = [("persona_muda","foto","mujer ~48 camisa azul en oficina, mano en la mejilla, oreja con brillo (duotono azul)"),
     ("persona_muda","foto","hombre ~55 junto a puerta de auto, columna y oido con luz naranja (atardecer)"),
     ("persona_muda","foto","hombre ~50 al borde de la cama de noche, cerebro y columna en rojo"),
     ("persona_muda","foto","hombre ~45 en cabina de avion, ojos apretados, mano en la mejilla/oreja"),
     ("3d","foto","render 3D de coclea con brasas rojas sobre fondo azul-negro")]
p = lista(T, F, comp="pip")
for q in p: q["caja"] = pip
p.append(pl(2.5, d, "aroll", "full", "habla_a_camara", "video", "medico ~35 sentado, un solo plano fijo hasta el final"))
R_[5] = fin("R68-jj5", d, p, [], [], [],
    sub("blanco_sin_caja", None, False, False, 0.665, True, "sans geometrica peso medio, blanca, minuscula, sombra suave, sin caja ni karaoke, 1-2 lineas de 2-4 palabras; y 65-68 % fijo; 'uno..cinco' son subtitulos normales"),
    False, 2.5,
    ["micro-movimiento (zoom/paneo) de las 5 imagenes en sus 0,5 s", "si el PIP es el mismo take a escala ~0,55x o un encuadre mas abierto de otra toma", "punch-ins finos en el plano de 85 s",
     "color/tipografia exacta del subtitulo", "voz de 2,5-87 s no verificada contra el audio", "caja del PIP: x 3-52 %, y 57-100 % (el PIP es persona recortada sin fondo)"])

# ---------------- jj6
d = dur(6)
p = []
p.append(pl(0.0, 0.47, "aroll", "full", "habla_a_camara", "video", "doctor sentado, manos en rodillas, habla"))
p.append(pl(0.47, 2.43, "broll", "insert", "otro", None, "imagen IA: oreja gigante derretida goteando miel sobre queso, ratoncitos cientificos", caja=[0.18, 0.53, 0.82, 0.98]))
p.append(pl(2.43, 4.57, "broll", "full", "3d", "video", "3D cabeza translucida de 3/4 por atras, haz de nervio, disco beige, estela arcoiris"))
p.append(pl(4.57, 5.13, "aroll", "full", "habla_a_camara", "video", "doctor habla, plano algo mas abierto"))
p.append(pl(5.13, 6.47, "broll", "full", "3d", "video", "3D cabeza translucida de perfil con anillos rojo-naranja saliendo del oido"))
p.append(pl(6.47, 7.13, "aroll", "full", "habla_a_camara", "video", "doctor gesticula"))
p.append(pl(7.13, 9.03, "broll", "insert", "persona_muda", None, "foto: hombre ~55-60 en dormitorio, manos en la cabeza, grafico de cerebro rojo sobre la cabeza", caja=[0.14, 0.57, 0.85, 0.90]))
p.append(pl(9.03, 11.57, "broll", "insert", "3d", "video", "3D viaje al interior: oreja externa, conducto rojo, coclea", caja=[0.15, 0.55, 0.85, 0.92]))
p.append(pl(11.57, 14.10, "aroll", "full", "habla_a_camara", "video", "doctor, encuadre mas abierto"))
p.append(pl(14.10, 15.53, "broll", "full", "persona_muda", None, "retro color calido sepia: doctor joven con otoscopio revisando el oido de un paciente"))
p.append(pl(15.53, 16.97, "broll", "full", "persona_muda", "video", "retro color calido: doctor joven en atril con microfono, pantalla, cortinas"))
p.append(pl(16.97, 23.40, "aroll", "full", "habla_a_camara", "video", "doctor habla"))
p.append(pl(23.40, 25.67, "broll", "insert", "3d", "video", "3D estereocilios en dos mitades 50/50 (danadas / reparadas), entrada con zoom", caja=[0.09, 0.18, 0.91, 0.52]))
p.append(pl(25.67, 35.93, "aroll", "full", "habla_a_camara", "video", "doctor habla"))
p.append(pl(35.93, 38.57, "broll", "full", "persona_muda", "video", "consultorio: medico explica con las manos a paciente de brazos cruzados", bn=True))
p.append(pl(38.57, d, "aroll", "full", "habla_a_camara", "video", "doctor solo hasta el final, sin b-roll ni inserts"))
R_[6] = fin("R68-jj6", d, p,
    [{"t": 14.10, "tipo": "luz"}, {"t": 23.40, "tipo": "zoom"}], [[14.25, 14.35]],
    [{"t0": 54.90, "t1": 57.70, "tipo": "flecha", "texto": None, "caja": [0.46, 0.26, 0.64, 0.40]},
     {"t0": 54.90, "t1": 57.70, "tipo": "circulo", "texto": None, "caja": [0.53, 0.04, 0.91, 0.28]},
     {"t0": 23.70, "t1": 25.67, "tipo": "rotulo", "texto": "Células Dañadas", "caja": None},
     {"t0": 23.70, "t1": 25.67, "tipo": "rotulo", "texto": "Células Reparadas", "caja": None}],
    sub("caja_blanca_texto_negro", "blanco", False, False, 0.57, False, "caja blanca redondeada, texto negro sans regular chico, 1-2 lineas, frase por frase, ancho 55-80 %; y~50 % en 0-5 s, 56-59 % de 5 a 301 s; con insert inferior queda pegado arriba del insert"),
    True, 38.57,
    ["voz exacta (no hay transcripcion; solo subtitulos con errores de ASR)", "medio de planos 2, 7, 10 y 13-split: foto con zoom o video corto -> null en 2, 7, 10", "bigote del doctor", "caja gris de 1 cuadro en 0,5 (fade-in del insert o artefacto)",
     "asentamiento de zoom 38,6-39,2", "SFX", "si el doctor senala la lamina en algun momento sin overlay",
     "overlay flecha/circulo: ventana comun 54,9-57,7 (flecha aparece como trazo corto desde 54,4; circulo visible 56,4-57,2); cajas aproximadas", "pastillas 'Celulas Danadas/Reparadas' sin caja (y 80-88 % DEL INSERT)",
     "plano 13: es un insert con divisor 50/50 interno; la entrada zoom (23,40) va en transiciones; composicion = insert", "d_s: auditoria 301 s; musica.json 301,3; se usa ffprobe"])

# ---------------- jj7
d = dur(7)
T = [0.0, 4.80, 7.97, 11.13, 14.30, 18.37, 22.43, d]
F = [("persona_muda","video","medico ~50 con bata y estetoscopio, tira una banda LED roja y acerca el sobre a camara"),
     ("otro","video","arriba mano apoya parche corcho detras de la oreja; abajo corte anatomico del oido naranja a verde (union difuminada)"),
     ("3d","video","3D cabeza translucida de perfil, disco corcho en el cuello, estela arcoiris, fondo violeta"),
     ("persona_muda","video","hombre ~50 dormido de costado, noche, acting"),
     ("persona_muda","video","hombre ~50 polo azul oscuro en sendero de jardin, sonrie, camina a camara"),
     ("persona_muda","video","mismo hombre en sala, sostiene el sobre y el parche"),
     ("endcard","video","placa endcard animada 7,7 s: titulo, lista, pildora, boton con mano")]
p = lista(T, F)
p[1]["composicion"] = "split_h"; p[1]["costura"] = 0.50
p[6]["quien"] = "placa"
R_[7] = fin("R68-jj7", d, p, [], [[2.07, 2.40], [14.60, 14.80], [16.03, 16.20]], [],
    sub("blanco_contorno_sin_caja", None, False, False, None, False, "NO hay voz: son rotulos en pantalla (Montserrat/Poppins bold blanco con contorno, minuscula con inicial mayuscula; solo el plano 5 en MAYUSCULA), 2-3 lineas, uno por plano, quietos; altura cambia por el espacio: abajo 58-69 % (1), medio 40 % (2), arriba 14-24 % (3,4,5), abajo 64-76 % (6)"),
    True, d,
    ["plano 2: dos clips con mascara difuminada o una sola generacion; costura ~47-53 % -> 0,50", "si los hombres de los planos 1, 5 y 6 mueven la boca (no hay voz)", "tipografia exacta de los rotulos", "animacion de entrada de los textos 1-6",
     "los rotulos se modelan como subtitulo (hay=true, altura_fija=false, y_centro null) y NO como overlays, para no contarlos dos veces", "estructura: no hay a-roll; broll_hasta_s = dur, pct_persona_sola 0"])

os.makedirs(OUT, exist_ok=True)
for n, v in R_.items():
    v["musica"] = mus[f"jj{n}"]["musica"]
    json.dump(v, open(f"{OUT}/R68-jj{n}.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    # contiguidad
    ps = v["planos"]
    for a, b in zip(ps, ps[1:]):
        assert abs(a["t1"] - b["t0"]) < 0.005, (n, a, b)
    print(n, len(ps), v["dur_s"], v["estructura"], v["musica"])
