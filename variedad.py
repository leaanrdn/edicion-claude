# -*- coding: utf-8 -*-
"""QA de VARIEDAD de una renovación — el gate que faltaba.

Lee la tabla "Matriz del día" de un .md de renovación y mide si los creativos están
realmente variados, en los ejes de TAXONOMIA-creativos.md: una BASE (vehículo) por
creativo + N CONDIMENTOS apilados.

    python variedad.py --md guiones/R31-DOMINGO/mentra-r31-domingo-11.md
    python variedad.py --md guiones/*.md --resumen

Por qué existe: `fonemas.py` mide el largo de los bloques, el chequeo de n-gramas mide
si se repiten oraciones y el `_ledger.py` mide si se repiten clips. Ninguno miraba la
FORMA. R31 pasó los tres gates con 9 de 11 piezas sobre la misma base (una persona
hablando a cámara en su casa) — variaba la escena, no el vehículo.

Sale con código 1 si la tanda no cumple, igual que fonemas.py, así frena la generación.
"""
import argparse, glob, json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# ---- ejes de TAXONOMIA-creativos.md -------------------------------------------------
BASES = {                       # UNA por creativo. Todo lo demás es condimento.
    # ⚠ EL ORDEN MANDA: `base_de` devuelve el PRIMERO que matchea, así que la base DECLARADA
    # tiene que ir antes que cualquier prop. `pizarr` estaba arriba y se comía a `talking-head`:
    # «**talking-head** · v18 pizarra blanca» daba FACELESS. Y no es un detalle de tabla — los
    # winners v18 y v13 son **pizarra CON CARA** (2026-08-12), así que «pizarrón = faceless» dejó
    # de ser cierto. Queda solo como fallback para cuando nadie declaró la base.
    "faceless":     "FACELESS",
    "dualcast":     "DUALCAST",          # incluye QA-DUALCAST
    "vox-pop":      "VOX-POP", "voxpop": "VOX-POP",
    "animado":      "ANIMADO", "3d":     "ANIMADO", "2d crema": "ANIMADO",
    "talking-head": "TALKING-HEAD",
    "pizarr":       "FACELESS",          # fallback: pizarra sin base declarada
}
# DINÁMICA: CÓMO avanza el discurso (TAXONOMIA §7). Una por creativo, y es el eje que
# distingue de verdad dos UGC que se ven igual. El orden importa: se toma la 1ª que matchea.
DINAMICAS = [
    # --- R39 sábado: las tres fórmulas de gancho viral que trajo Leandro en video (Lucía
    #     Germano). Son las tres que muestra con su alcance: 6,1 M · 1,2 M · 59,8 M.
    ("NUNCA HAGAS",       ["nunca hagas", "nunca tapes", "lo peor que podes hacer",
                           "lo peor que podés hacer", "nunca le pongas"]),
    ("EL EXPERIMENTO",    ["el experimento", "hice noventa dias", "hice noventa días",
                           "y esto fue lo que paso", "y esto fue lo que pasó",
                           "estos fueron mis resultados"]),
    ("LA ADVERTENCIA PREVIA", ["la advertencia previa", "primero mira esto", "primero mirá esto",
                               "primero mira este video", "si te vas a resignar",
                               "antes de resignarte"]),
    # --- R37 jueves: el costado laboral. Las dos nuevas nombran el dispositivo del día
    #     (el sonido del trabajo que para) desde el guión.
    ("EL REPETIME",       ["el repetime", "repetime", "la palabra que mas digo",
                           "que me repitan", "me lo repetis", "me lo repetís"]),
    ("LA PAUSA",          ["la pausa", "la maquina para", "la máquina para",
                           "cuando para la maquina", "cuando la maquina para"]),
    # --- R36 miércoles: cruce OLIPOP × winners talking-head. Cuatro de las cinco salen de material
    #     YA VALIDADO que la cuenta nunca escribió (AQM8, AQOB, el estático del Drive, el ángulo
    #     "taparlo lo alimenta"); EL SWAP sale de OLIPOP.
    ("EL SWAP",           ["el swap", "no dejes nada", "no saque nada", "no saqué nada",
                           "cambia una sola cosa", "cambiá una sola cosa", "poner adelante"]),
    ("EL TERCERO QUE NO VENDE", ["el tercero que no vende", "tercero que no vende",
                                 "el que no vende", "no vendo nada", "clinica no otorrino"]),
    ("EL CICLO",          ["el ciclo", "el circulo", "el círculo", "vuelve a empezar",
                           "se corta el circulo", "circulo que se repite"]),
    ("LISTICLE-INVERTIDO", ["listicle-invertido", "listicle invertido", "efectos secundarios",
                            "no te van a gustar", "cta al reves", "no lo compres"]),
    ("LA MULETA",         ["la muleta", "taparlo lo alimenta", "ruido de fondo", "ventilador",
                           "me acostumbre", "me acostumbré", "dependencia"]),
    # --- del corpus de 10 referencias del martes (R35). Van PRIMERO porque sus celdas de matriz
    #     también nombran la base ("DUALCAST · consultorio"), y si no, las traga QA o CONFESIONAL.
    ("PRUEBA-EN-CASA",    ["prueba-en-casa", "prueba en casa", "hacelo esta noche",
                           "probalo esta noche", "sacate el audifono esta noche"]),
    ("LA CUENTA",         ["la cuenta", "el gasto", "cuanto gastaste", "aguinaldo", "la factura",
                           "lo que gastaste"]),
    ("TRAICION-AL-GREMIO", ["traicion-al-gremio", "traición-al-gremio", "traicion al gremio",
                            "lo que no decimos", "soy del gremio", "mis colegas no dicen"]),
    ("DESCARTE",          ["descarte", "tachados", "tres tachados", "los 3 descartes", "tacho"]),
    ("LA ETIQUETA",       ["la etiqueta", "girar el frasco", "leer la etiqueta", "logistica",
                           "logística", "la etiqueta como documento"]),
    ("RECONOCIMIENTO",    ["reconocimiento", "se reconocen", "les pasa lo mismo", "merienda",
                           "charla", "juntada"]),
    ("SEGUNDA-OPINION",   ["segunda-opinion", "segunda opinión", "segunda opinion",
                           "la otra pregunta", "volvi y pregunte", "volví y pregunté"]),
    ("DESPIECE",     ["despiece"]),
    ("CRONOLOGICA",  ["cronologica", "cronologia", "4 semanas", "cuatro semanas", "30 dias",
                      "timeline", "dia 1", "semana a semana"]),
    # CHECKLIST y TIER LIST (altas 2026-08-14, R42-c2 y R42-c4, formatos que pidió Leandro).
    # Las dos ENUMERAN, así que sin entrada propia caían las dos en ENUMERATIVA y salían gemelas
    # entre sí — que es justo lo contrario de lo que son: una cuenta REQUISITOS del producto con
    # un prop que se llena, la otra ORDENA conductas de peor a mejor sobre un tablero. Van ANTES
    # de ENUMERATIVA porque «cinco cosas» las tragaba a las dos.
    # RETÓRICA y PERSONIFICACIÓN (altas 2026-08-15, R43/R44): la retórica existía en la taxonomía
    # §7 pero no acá — una fila «retórica» caía en CONFESIONAL por la keyword «unboxing» del
    # condimento. Y el animado de personificación (v01) no tenía dinámica propia.
    ("RETÓRICA",     ["retorica", "retórica", "hook-pregunta", "se responde solo"]),
    ("PERSONIFICACIÓN", ["personificacion", "personificación", "el activo habla",
                         "animado"]),
    ("CHECKLIST",    ["checklist", "check list", "requisitos", "tiene que tener", "cinco frascos",
                      "los 5 frascos", "jarrones"]),
    ("TIER LIST",    ["tier list", "tierlist", "tier-list", "ranking", "le puse nota", "puse nota"]),
    ("ENUMERATIVA",  ["enumerativa", "5 cosas", "cinco cosas", "5 senales", "cinco senales",
                      "listicle", "listacle", "razones", "guia-5", "guia 5"]),
    ("MONO-TEMA",    ["mono-activo", "monoactivo", "mono-tema", "mono tema", "solo ginkgo",
                      "full ginkgo"]),
    ("COMPARATIVA",  ["comparativa", " vs ", "versus", "tapan", "tapa el problema"]),
    ("CONVERGENCIA", ["convergencia", "vox-pop", "voxpop"]),
    # QA-DUALCAST es el nombre del CONCEPTO (2026-08-12): el de atrás de cámara pregunta, el de
    # encuadre responde. «dualcast» a secas es la segunda voz EN UN BLOQUE, no la dinámica.
    ("COMENTARIO",   ["comentario", "respuesta-a-comentario"]),
    ("QA",           ["qa-dualcast", "qa dualcast", "qa", "q&a", "dualcast", "pregunta"]),
    # EDUCACIONAL (alta 2026-08-14, R42-c6): la autoridad EXPLICA de corrido, a cámara, sin nadie
    # que pregunte — es lo que queda de un QA-DUALCAST cuando se le saca el paciente. Va ANTES de
    # CONFESIONAL: sin esta entrada caía en el default y quedaba de gemela del unboxing del c7.
    ("EDUCACIONAL",  ["educacional", "educativo", "explicativa", "clase", "te explico"]),
    ("DEMOSTRATIVA", ["demostrativa", "pizarra", "pizarron", "poster", "póster", "mapa conceptual"]),
    ("CONFESIONAL",  ["confesional", "testimonial", "primera persona", "unboxing"]),
    # --- del corpus de 10 referencias del 2026-08-03 (R34 lunes). Cuatro esqueletos más.
    ("LISTICLE-SEÑALES", ["listicle-senales", "listicle-señales", "senales de que", "señales de que",
                          "5 senales de que", "cinco senales de que"]),
    ("CONDICIONAL",  ["condicional", "si x necesitas", "si x, necesitas", "un activo por linea",
                      "si te pasa esto"]),
    ("NARRATIVA-ELIPSIS", ["narrativa-elipsis", "elipsis", "dos voces", "narrativa"]),
    ("OBJECION",     ["objecion", "objeción", "convenceme", "convénceme", "escéptico", "esceptico",
                      "destapar al competidor"]),
    # --- del corpus de competencia 2026-08-02 (Forte Max · LIPO · MenLab · Aqualo).
    #     Cinco esqueletos que la cuenta no tenía nombrados. Ver analisis/COMPETENCIA-DRIVE-*.md
    ("CUESTIONARIO", ["cuestionario", "4 preguntas", "cuatro preguntas", "test", "autodiagnostico",
                      "autodiagnóstico", "recuento"]),
    ("PROHIBICION",  ["prohibicion", "prohibición", "no uses", "no compres", "a menos que",
                      "advertencia"]),
    ("URGENCIA",     ["urgencia", "deadline", "24 horas", "ultima oportunidad", "última oportunidad",
                      "vuelve a su precio", "retargeting"]),
    ("SIMULACION",   ["simulacion", "simulación", "esto es lo que le pasaria", "tercera persona",
                      "le pasaría al cuerpo"]),
    ("PERSONIFICACION", ["personificacion", "personificación", "en primera persona el activo",
                         "soy el", "activo que habla", "personaje animado"]),
    # --- H74 c2 (12-11): text-stack mudo de nostalgia — header que abre el loop, lo que se perdió
    #     apilado, el deseo («quiero volver a escuchar nada»). Empatía, no explicación (formato-faceless B).
    ("NOSTALGIA",    ["nostalgia", "extrañar el silencio", "lo que se perdio", "lo que se perdió"]),
]
# condimentos: el enfoque del cuerpo y el prop NO cambian la base
ENFOQUES = ["testimonial", "autoridad", "unboxing", "5 cosas", "listicle", "sinceridad",
            "escasez", "stock", "convergencia", "negativo", "mito"]
PROPS    = ["póster", "poster", "pizarra", "lavalier", "micrófono", "unboxing", "gotero",
            "álbum", "botiquín", "etiqueta",
            # el eje PROP solo separa dos piezas si reconoce lo que de verdad hay en el cuadro:
            # sin esto, dos talking-head en el mismo dormitorio salían "casi gemelos" aunque una
            # tuviera tres frascos en la mesa de luz y la otra un ventilador (R36 c1~c8).
            "frascos", "ventilador", "velador", "notebook", "mostrador", "caja", "lámina",
            # R37: los props del costado laboral
            "auricular", "celular", "orejeras", "auriculares", "radio", "vaso",
            # R42: el eje PROP no sabía nombrar la pantalla del audiómetro, así que dos dualcast
            # en salas distintas salían con prop "—" los dos y quedaban gemelos por defecto.
            "pantalla", "monitor",
            # R42 (14-08): los props de los dos formatos nuevos. Sin ellos el tier list leía
            # prop "—" y el eje no separaba nada.
            "tablero", "tarjeta", "estudios",
            # R43 (15-08): el eje PROP no conocía «audífono» (sí «auricular») y la comparativa
            # frasco-vs-audífono quedaba gemela de la pizarra por ejes vacíos.
            "audífono", "audifono", "curva",
            # R45 (17-08): el AUDIÓMETRO es el aparato que más aparece en las piezas de autoridad
            # y no estaba — leía prop «—» y dos consultorios quedaban gemelos por ejes vacíos.
            # La MAQUETA del oído entra por lo mismo.
            "audiómetro", "audiometro", "maqueta", "camilla", "libreta"]
ESCENAS  = ["sala de espera",   # antes de "consultorio": es OTRA escena, la del paciente esperando
            "consultorio", "cocina", "living", "comedor", "dormitorio", "escritorio",
            "garaje", "recibidor",
            "auto", "calle", "vereda", "plaza", "podcast", "evento", "jardín", "patio",
            "quincho", "taller", "galpón", "aula", "bosque", "oficina", "campo",
            # R42: la cabina de audiometría es de las escenas más usadas de la cuenta y no
            # estaba en el vocabulario — leía "—" y no separaba de un consultorio.
            "cabina",
            # R43 (15-08): al sacar a las autoridades de la cabina aparecieron la camilla y el
            # estudio como marcadores de escena — sin esto, el otorrino de pie leía "—".
            "camilla", "estudio",
            # R45 (17-08): el formato **EGC** trae sus propias escenas y ninguna estaba —
            # los cuatro EGC leían «—» y salían gemelos entre sí. Son los lugares donde
            # trabaja la gente de la marca, que es lo único que hace creíble al formato.
            "depósito", "deposito", "mesada", "planta", "fábrica", "fabrica", "mostrador"]

# ---- la norma ----------------------------------------------------------------------
MIN_BASES      = 3      # bases distintas en la tanda
MIN_DINAMICAS  = 3      # dinámicas distintas en la tanda (TAXONOMIA §7)
MAX_POR_BASE   = None   # se calcula: ceil(N/3), tope duro para que ninguna domine
MIN_NO_TH      = None   # se calcula: al menos 1 pieza no-talking-head cada 4
EJES_DISTINTOS = 2      # cada creativo difiere de CADA otro en >= 2 ejes de 5

REGISTRO = Path(__file__).with_name("_registro-formatos.json")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def base_de(txt):
    t = norm(txt)
    for k, v in BASES.items():
        if norm(k) in t:
            return v
    return "TALKING-HEAD"       # el default real del estudio


def dinamica_de(txt):
    t = norm(txt)
    for nombre, claves in DINAMICAS:
        if any(norm(k) in t for k in claves):
            return nombre
    return "CONFESIONAL"        # el default real: alguien contando de corrido


def ejes_de(txt, din_txt=None):
    """din_txt = celda de la columna 'Dinámica' si la tabla la declara. Cuando existe MANDA
    sobre la inferencia: si no, palabras como 'dualcast' o 'pizarra' que viven en la celda de
    base secuestran el eje (la heurística escanea por prioridad de clave, no por orden del texto)."""
    t = norm(txt)
    # palabra COMPLETA, no subcadena: "autoridad" contenía "auto" y los tres dualcast de
    # autoridad de R39 leían escena=auto (un eje inventado, que después tapa un par gemelo).
    # Es el modo de gate que miente: reporta un valor donde no midió nada.
    def hay(v):                       # la 's' final es del plural, no otra palabra ("lámina/s")
        return re.search(r"(?<![a-z0-9])" + re.escape(norm(v)) + r"s?(?![a-z0-9])", t) is not None
    return {
        "base":     base_de(txt),
        "dinamica": dinamica_de(din_txt) if din_txt else dinamica_de(txt),
        "escena":   next((e for e in ESCENAS if hay(e)), "—"),
        "prop":     next((p for p in PROPS if hay(p)), "—"),
        "enfoque":  next((f for f in ENFOQUES if hay(f)), "—"),
    }


def registro_leer():
    if REGISTRO.exists():
        return json.loads(REGISTRO.read_text(encoding="utf-8"))
    return {"_desc": "Tripletas BASE×DINÁMICA×ÁNGULO ya usadas, por tanda. Lo escribe variedad.py "
                     "--registro. Regla madre: ninguna renovación repite el formato de la anterior "
                     "(TAXONOMIA-creativos.md §7).", "tandas": {}}


def registro_guardar(reg):
    REGISTRO.write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")


def matriz(md_path):
    """[(n, texto de 'Base + condimentos' (+ dinámica si hay columna propia), hook)].

    Se acota a la sección 'Matriz del día': el .md tiene otras tablas con la misma forma
    (b-roll, resumen) y contarlas todas infla el total de piezas.

    Si la tabla trae una columna cuyo encabezado contiene 'dinámica', su celda se concatena
    al texto de base+condimentos — así la dinámica se declara explícita en vez de adivinarse
    por palabras sueltas (TAXONOMIA §7). Si no la trae, se infiere como antes."""
    md = Path(md_path).read_text(encoding="utf-8")
    m = re.search(r"^##\s*Matriz del día", md, re.M)
    if not m:
        return []
    tramo = md[m.end():]
    fin = re.search(r"^#\s", tramo, re.M)          # hasta el próximo título de nivel 1
    tramo = tramo[:fin.start()] if fin else tramo

    # Columnas por ENCABEZADO, no por posición: una tanda puede traer columnas extra (R33 agregó
    # "Réplica") y tomar `celdas[2]` a ciegas leía la columna equivocada — todas las piezas salían
    # TALKING-HEAD y el gate de variedad daba un falso rojo.
    col_din = col_base = col_pub = col_hook = None
    cab = re.search(r"^\|\s*#\s*\|.*$", tramo, re.M)
    if cab:
        celdas = [c.strip() for c in cab.group().strip("|").split("|")]
        for i, c in enumerate(celdas):
            if "dinamic" in norm(c):
                col_din = i
            elif col_base is None and "base" in norm(c):
                col_base = i
            elif "publico" in norm(c) or "target" in norm(c):
                col_pub = i
            elif col_hook is None and "hook" in norm(c):
                col_hook = i

    filas, vistos = [], set()
    for linea in tramo.splitlines():
        if not linea.lstrip().startswith("|"):
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) < 4 or not celdas[0].isdigit():
            continue
        n = int(celdas[0])
        if n in vistos:
            continue
        vistos.add(n)
        # ⚠ 2026-08-17: `fmt` deja de ser UNA celda y pasa a ser **toda la fila descriptiva**
        # (todo menos el «#» y el hook). El método por ÁNGULOS renombró la columna «Base ×
        # dinámica» a «FORMATO» y mudó el escenario a «quién habla»: con el parser viejo, `fmt`
        # caía en `celdas[2]` y los ejes escena/prop/enfoque salían «—» en las diez piezas →
        # **16 pares gemelos falsos**. Leer la fila entera lo vuelve inmune al orden y al nombre
        # de las columnas, que es justo lo que cambia cuando cambia el método.
        desc = [c for i, c in enumerate(celdas)
                if i != 0 and i != col_hook and not (col_hook is None and i == 3)]
        fmt = " · ".join(desc)
        if col_base is not None and col_base < len(celdas):
            fmt = celdas[col_base] + " · " + fmt      # la celda de base primero: manda para base_de
        din = celdas[col_din] if col_din is not None and col_din < len(celdas) else None
        hook = (celdas[col_hook] if col_hook is not None and col_hook < len(celdas)
                else celdas[col_din + 1] if col_din is not None and col_din + 1 < len(celdas)
                else celdas[3])
        pub = celdas[col_pub] if col_pub is not None and col_pub < len(celdas) else ""
        filas.append((n, fmt, hook.strip('"'), din, pub.strip()))
    return filas


# Qué puede eximir una EXCEPCIÓN DECLARADA, y con qué palabra hay que nombrarlo. La palabra es
# obligatoria: una excepción que dice «variedad» en general no exime nada — hay que escribir QUÉ
# se está rompiendo, para que se lea en el .md y en cada corrida del gate.
EXIMIBLE = {"bases":    r"\bbases?\b",
            "dinamica": r"\bdin[áa]micas?\b",
            "gemelos":  r"\bgemel|\bpares?\b",
            # El choque FORMATO×PÚBLICO contra tandas previas también puede venir dictado: la guía
            # semanal repite el combo en los públicos ganadores a propósito (R42: dualcast-QA en
            # M45-54 y H55-64 dos días seguidos). Se exime NOMBRANDO «registro» — y los choques se
            # imprimen igual en cada corrida, porque son el primer sospechoso si cae el CTR.
            "registro": r"\bregistro\b|\bformato\s*[×x]\s*p[úu]blico\b",
            # LARGO TH (la mitad de los talking-head con 9-10 bloques): exime una RÉPLICA, cuyo
            # largo lo fija el texto del cliente (R66/R67, 2026-09-26).
            "largo":    r"\blargo\b|\bLARGO TH\b"}


def excepcion_declarada(md_path, que="bases"):
    """Devuelve el motivo si el .md declara la excepción para `que`, o None.

    Tiene que estar escrito, no supuesto: una línea con **EXCEPCIÓN DECLARADA** que **nombre lo
    que se está eximiendo** (bases · dinámica · gemelos). Se imprime entera en cada corrida, así
    que un motivo flojo se ve.

    ⚠ **Modo EXPLOTACIÓN (desde la guía semanal del 2026-08-12).** El método cambió: ya no se
    escribe una tanda distinta por día, se **iteran los winners cambiando mínimo el hook**. El
    lunes eso significa cinco piezas de cabina Q&A y dos pares que son el mismo winner con otro
    público — o sea **dinámica repetida y pares gemelos por construcción**, no por descuido.
    Este gate se escribió para el método viejo («formato distinto por renovación»), y si se lo
    deja cortar todos los días de la semana, en tres días nadie lee más un rojo de variedad.
    Por eso la excepción ahora puede cubrir también `dinamica` y `gemelos` — pero **nombrándolos**,
    uno por uno. Lo que no se declara sigue cortando.
    """
    pat = EXIMIBLE.get(que)
    if not pat:
        return None
    txt = Path(md_path).read_text(encoding="utf-8", errors="ignore")
    for linea in txt.splitlines():
        if "EXCEPCIÓN DECLARADA" in linea and re.search(pat, linea, re.I):
            motivo = re.sub(r"^[>\s*⚠]+", "", linea).strip()
            return motivo[:200]
    return None


def excepcion_bases(md_path):
    """Compatibilidad: el nombre viejo, que solo miraba las bases."""
    return excepcion_declarada(md_path, "bases")


# ⛔ LA MITAD DE LOS TALKING-HEAD LLEVA 9 O 10 BLOQUES (Leandro, 2026-08-30, sobre R53: *«los
# talking-head parecen todos de 7 bloques; quiero que la mitad sean guiones con 9 o 10»*).
# El problema medido es más ancho que los talking-head: **la tanda entera sale con un largo
# uniforme**. R52 fue 7 bloques en 9 de 10 piezas, VIDS3 7 en las 4, R48 6 en las 5 — el número
# cambia ENTRE tandas y no DENTRO de una, así que las diez piezas duran casi lo mismo. La única
# con reparto real fue R49 (5·6·7·7·8·9·9·9·9). Un talking-head de 7 bloques dura ~45 s; de 9-10,
# ~60-70 — y esa diferencia es la que hace que dos piezas no se lean como la misma.
TH_LARGO_MIN = 9        # «9 o 10 bloques»
TH_FRACCION  = 0.5      # al menos la mitad de los talking-head


def bloques_por_pieza(md_path):
    """{n: cantidad de bloques} leyendo PARTE 1 del .md."""
    md = Path(md_path).read_text(encoding="utf-8")
    # ⚠ se corta en el próximo título de NIVEL 1: si no, la última pieza se traga el ESTADO DE
    # EDICIÓN y cuenta como bloques las etiquetas citadas en la prosa
    # ([[etiqueta-en-prosa-se-vuelve-bloque]]).
    m1 = re.search(r"^#\s+PARTE 1", md, re.M)
    cuerpo = md[m1.start():] if m1 else md
    f = re.search(r"^#\s+(?!PARTE 1)", cuerpo[10:], re.M)
    if f:
        cuerpo = cuerpo[:10 + f.start()]
    heads = [(int(m.group(1)), m.start()) for m in re.finditer(r"^##\s*(\d+)\s*·", cuerpo, re.M)]
    out = {}
    for i, (n, pos) in enumerate(heads):
        fin = heads[i + 1][1] if i + 1 < len(heads) else len(cuerpo)
        out[n] = len(re.findall(r"`\[[^\]]+\]`", cuerpo[pos:fin]))
    return out


def qa_largo_th(md_path, ejes, verbose=True):
    """¿La mitad de los talking-head llega a 9-10 bloques? Devuelve lista de fallas."""
    nb = bloques_por_pieza(md_path)
    th = [(n, nb.get(n, 0)) for n, e in ejes.items() if e["base"] == "TALKING-HEAD" and nb.get(n)]
    if not th:
        return []
    largos = [n for n, b in th if b >= TH_LARGO_MIN]
    hacen_falta = -(-len(th) * 1 // 2)               # ceil(mitad)
    if verbose:
        det = " · ".join(f"c{n}:{b}" for n, b in sorted(th))
        print(f"  LARGO TH   {len(largos)}/{len(th)} talking-head con {TH_LARGO_MIN}+ bloques "
              f"(hacen falta {hacen_falta})   {det}")
    if len(largos) < hacen_falta:
        return [f"LARGO TH: sólo {len(largos)} de {len(th)} talking-head llegan a "
                f"{TH_LARGO_MIN} bloques; hacen falta {hacen_falta}. "
                f"⚠ al alargar se agrega contenido del OTRO tipo (testimonio↔educacional), "
                f"nunca otra vuelta sobre la misma idea."]
    return []


def qa(md_path, verbose=True, usar_registro=False, escribir_registro=False):
    filas = matriz(md_path)
    if not filas:
        print(f"{Path(md_path).name}: sin tabla 'Matriz del día' — no puedo medir")
        return 1
    N = len(filas)
    tope = max(2, -(-N // 3))                 # ceil(N/3)
    min_no_th = max(1, N // 4)
    ejes = {n: ejes_de(f, d) for n, f, _, d, _p in filas}
    pub = {n: p_ for n, _f, _h, _d, p_ in filas}
    cnt = Counter(e["base"] for e in ejes.values())
    cnt_din = Counter(e["dinamica"] for e in ejes.values())
    no_th = sum(v for k, v in cnt.items() if k != "TALKING-HEAD")

    fallas = []
    # LARGO TH también se exime nombrándolo («largo»): una RÉPLICA no se alarga — el texto es del
    # cliente y la regla de réplicas prohíbe manipular el original (Leandro 26-09, R66/R67).
    _largo = qa_largo_th(md_path, ejes, verbose)
    exc_largo = excepcion_declarada(md_path, "largo") if _largo else None
    if exc_largo:
        if verbose: print(f"   (!) EXCEPCIÓN DECLARADA — largo de talking-head: {exc_largo}")
    else:
        fallas += _largo
    if len(cnt) < MIN_BASES:
        # EXCEPCIÓN DECLARADA: la tanda puede quedarse en 2 bases si el .md lo dice con todas
        # las letras y da el motivo. Nació en R38 (el c10 se rehizo como réplica de un winner
        # talking-head) y se repitió en R39 (Leandro bajó el vox-pop). Las dos veces la tanda se
        # entregó igual con el gate en rojo: un rojo que ya se sabe que se va a ignorar entrena
        # a ignorar los rojos. Declararlo lo deja escrito, auditable y a la vista en cada corrida.
        # NO exime de nada más: dinámica repetida, no-talking-head y pares gemelos siguen cortando.
        exc = excepcion_declarada(md_path, "bases")
        if exc:
            if verbose:
                print(f"   (!) EXCEPCIÓN DECLARADA en el .md — {len(cnt)} bases "
                      f"(mínimo {MIN_BASES}): {exc}")
        else:
            fallas.append(f"solo {len(cnt)} bases distintas (mínimo {MIN_BASES})")
    # El TOPE POR BASE ya no corta (Leandro, 2026-08-05): *«no pasa nada la repetición de
    # talking-head, lo que sí importa es que sean distintos en guión, estructura y demás»*.
    # Cuatro talking-head que cuentan cosas distintas, con dinámicas distintas y en escenarios
    # distintos, no son cuatro veces el mismo anuncio. Lo que sigue cortando es la DINÁMICA
    # repetida y los pares casi gemelos — que es donde se mide de verdad la diferencia.
    avisos = [f"la base {b} se repite {k} veces (antes cortaba a {tope}; ahora solo se informa)"
              for b, k in cnt.items() if k > tope]
    if verbose:
        for x in avisos:
            print(f"   (i) {x}")
    if no_th < min_no_th:
        # la cuota de no-talking-head es parte del reparto de BASES: la misma excepción la cubre
        exc_noth = excepcion_declarada(md_path, "bases")
        if exc_noth:
            if verbose: print(f"   (!) EXCEPCIÓN DECLARADA — {no_th} piezas fuera de talking-head: {exc_noth}")
        else:
            fallas.append(f"solo {no_th} piezas fuera de talking-head (mínimo {min_no_th})")
    # --- eje DINÁMICA (TAXONOMIA §7) ---
    # 06-11 (H70-10S): un doc de UNA pieza rehecha no puede tener 3 dinámicas — el mínimo es el de las piezas que hay
    if len(cnt_din) < min(MIN_DINAMICAS, N):
        fallas.append(f"solo {len(cnt_din)} dinámicas distintas (mínimo {MIN_DINAMICAS}): "
                      f"{dict(cnt_din)}")
    exc_din = excepcion_declarada(md_path, "dinamica")
    for d, k in cnt_din.items():
        if k > tope:
            msg = f"la dinámica {d} se repite {k} veces (tope {tope} para {N} piezas)"
            if exc_din:
                if verbose:
                    print(f"   (!) EXCEPCIÓN DECLARADA — {msg}: {exc_din}")
            else:
                fallas.append(msg)

    # cada creativo contra cada otro: >= EJES_DISTINTOS ejes diferentes
    gemelos = []
    ns = [n for n, *_ in filas]
    for i, a in enumerate(ns):
        for b in ns[i+1:]:
            dif = sum(1 for k in ("base", "dinamica", "escena", "prop", "enfoque")
                      if ejes[a][k] != ejes[b][k])
            if dif < EJES_DISTINTOS:
                gemelos.append((a, b, dif))
    if gemelos:
        msg = (f"{len(gemelos)} pares casi gemelos (menos de {EJES_DISTINTOS} ejes de "
               f"diferencia): " + ", ".join(f"c{a}~c{b}" for a, b, _ in gemelos[:8]))
        exc_gem = excepcion_declarada(md_path, "gemelos")
        if exc_gem:
            if verbose:
                print(f"   (!) EXCEPCIÓN DECLARADA — {msg}: {exc_gem}")
        else:
            fallas.append(msg)
    # consecutivos con misma base + misma escena
    seguidos = [(ns[i], ns[i+1]) for i in range(len(ns)-1)
                if ejes[ns[i]]["base"] == ejes[ns[i+1]]["base"]
                and ejes[ns[i]]["escena"] == ejes[ns[i+1]]["escena"] != "—"]
    if seguidos:
        fallas.append("consecutivos con misma base y escena: " +
                      ", ".join(f"c{a}-c{b}" for a, b in seguidos))

    # --- REGLA MADRE: ninguna renovación repite el formato de la anterior ---
    tanda = Path(md_path).stem
    trip_por_pieza = {n: f"{ejes[n]['base']}×{ejes[n]['dinamica']}×{ejes[n]['enfoque']}"
                      for n, *_ in filas}
    tripletas = sorted(set(trip_por_pieza.values()))
    # ⛔ QUÉ COMPARA EL REGISTRO, Y POR QUÉ CAMBIÓ (2026-08-12)
    # Medía «¿esta tanda repite el formato de la anterior?». Nació cuando cada tanda inventaba
    # sus formatos y el riesgo era que dos días seguidos salieran iguales sin que nadie lo viera.
    # Con el MÉTODO DE EXPLOTACIÓN esa pregunta dejó de tener respuesta útil: la guía semanal
    # manda repetir —del viernes al domingo no trae UNA tripleta nueva, y el v11 sale ocho veces
    # en la semana—, así que el gate quedaba en rojo todos los días y se tapaba con una excepción
    # declarada. Un rojo que siempre se ignora entrena a ignorar los rojos.
    #
    # Ahora mide lo que SIGUE canibalizando bajo esa premisa: **el mismo formato contra el mismo
    # PÚBLICO**. El método cambia el hook y el público, así que el v11 en M65+ y el v11 en M45-54
    # no compiten entre sí; el v11 dos veces en M55-64, sí.
    if usar_registro:
        reg = registro_leer()
        mios = {f"{t_}@{pub[n]}" for n, t_ in trip_por_pieza.items() if pub.get(n)}
        choques = {}
        for k, v in reg["tandas"].items():
            if k == tanda:
                continue
            for x in set(v.get("formato_publico", [])) & mios:
                choques.setdefault(x, []).append(k)
        if choques:
            msg = (f"{len(choques)} formato(s) ya usados CON EL MISMO PÚBLICO: " +
                   " · ".join(f"{x} (en {', '.join(v[:2])})"
                              for x, v in list(choques.items())[:4]))
            exc_reg = excepcion_declarada(md_path, "registro")
            if exc_reg:
                if verbose:
                    print(f"   (!) EXCEPCIÓN DECLARADA — {msg}: {exc_reg}")
            else:
                fallas.append(msg)
        if escribir_registro:
            reg["tandas"][tanda] = {"piezas": N, "bases": sorted(cnt),
                                    "dinamicas": sorted(cnt_din), "tripletas": tripletas,
                                    "formato_publico": sorted(mios)}
            registro_guardar(reg)

    if verbose:
        print(f"\n{Path(md_path).name} · {N} creativos")
        print(f"{'#':>3}  {'BASE':<13}{'DINÁMICA':<14}{'escena':<13}{'prop':<11}{'enfoque':<13}")
        for n, f, _, _d, _p in filas:
            e = ejes[n]
            print(f"{n:>3}  {e['base']:<13}{e['dinamica']:<14}{e['escena']:<13}"
                  f"{e['prop']:<11}{e['enfoque']:<13}")
        print(f"\nMIX de bases:     {dict(cnt)}  ·  tope por base: {tope}  ·  fuera de "
              f"talking-head: {no_th}/{N} (mínimo {min_no_th})")
        print(f"MIX de dinámicas: {dict(cnt_din)}  ·  mínimo {MIN_DINAMICAS} distintas")
        print("VARIEDAD:", "OK" if not fallas else "NO CUMPLE")
        for f in fallas:
            print("   !!", f)
    return len(fallas)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", nargs="+", required=True)
    ap.add_argument("--resumen", action="store_true")
    ap.add_argument("--registro", action="store_true",
                    help="chequear contra las tandas anteriores (regla madre, TAXONOMIA §7)")
    ap.add_argument("--fijar", action="store_true",
                    help="además, dejar esta tanda asentada en _registro-formatos.json")
    a = ap.parse_args()
    paths = [p for pat in a.md for p in sorted(glob.glob(pat))]
    malas = 0
    for p in paths:
        malas += 1 if qa(p, verbose=not a.resumen or len(paths) == 1,
                         usar_registro=a.registro or a.fijar,
                         escribir_registro=a.fijar) else 0
        if a.resumen and len(paths) > 1:
            filas = matriz(p)
            cnt = Counter(base_de(f) for _, f, *_ in filas)
            print(f"{Path(p).name:<42} {len(filas):>3} piezas · {dict(cnt)}")
    sys.exit(1 if malas else 0)
