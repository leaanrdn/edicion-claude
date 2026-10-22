# -*- coding: utf-8 -*-
"""COHERENCIA GUIÓN ↔ PRODUCCIÓN: ¿lo que se dice se corresponde con lo que se ve?

    python qa_coherencia.py guiones/R41-LUNES/            # los chequeos que cortan
    python qa_coherencia.py guiones/R41-LUNES/ --ficha    # + la ficha para revisar A OJO

**El defecto que tapa** es el más caro de todos, porque se descubre con los clips ya generados y
para entonces el guión está congelado. En R39 **seis de diez** piezas tenían la imagen peleada con
el guión: el bloque decía que estaba sola y la imagen tenía a otra persona; decía que la radio
estaba apagada y salía encendida; decía «de día» y el prompt era de noche; decía que el frasco ya
estaba empezado y aparecía sin abrir.

**Y la mitad de esto NO se automatiza, así que la herramienta hace dos cosas distintas:**

1. **CHEQUEOS QUE CORTAN** — los pocos que se pueden medir sin falsos positivos:
   - **deíctico sin referente**: el bloque dice «esta línea», «este frasco», y el sustantivo no
     aparece en ningún prompt de imagen de ese creativo. Un «esto» sin su cosa en cuadro no se
     entiende [[deictico-referente-en-cuadro]].
   - **repregunta sin antecedente**: la voz en off pregunta «¿Cómo que se puede?» y el bloque
     anterior nunca dijo que se pudiera. Aparece al cambiar un hook dictado sin mirar lo que venía
     después — pasó en R41-c3, calcando el v10.
   - **señalar sin nada que señalar**: el spec declara `senalar` y el prompt de esa imagen no tiene
     cartel, pizarra, lámina ni pantalla.
   - **edad en primera persona** que no coincide con la edad del avatar.

2. **LA FICHA (`--ficha`)** — pone lado a lado, por creativo, **lo que el guión afirma de la
   escena** y **lo que el prompt declara**, en los seis ejes donde históricamente se rompe. No
   juzga: muestra. La comparación la hace el ojo en treinta segundos en vez de leer dos documentos
   en paralelo. Es el mismo criterio de `estructura_winner.py`: tabular para decidir.

**CUÁNDO se corre: ANTES de promptear.** Después el guión está congelado y una corrección invalida
los clips [[no-cambiar-guion-despues-de-promptear]].

Sale 1 si algún chequeo del grupo 1 falla.
"""
import json, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EC = Path(__file__).resolve().parent

# Deícticos: sustantivos que NO son objetos en cuadro (no tienen por qué verse).
ABSTRACTOS = {
    "casos", "caso", "cosas", "cosa", "tipos", "formas", "manera", "momento", "punto", "gente",
    "rato", "tiempo", "edad", "mundo", "lado", "años", "año", "semana", "semanas", "mismo",
    "misma", "problema", "ruido", "zumbido", "pitido", "sonido", "gotas", "dosis", "video",
    "link", "frase", "noche", "cuadro", "siete", "tres", "cuatro", "cinco", "seis", "parte",
    "altura", "etapa", "combinación", "mezcla", "fórmula", "marca", "señal", "estudio",
    "meses", "mes", "horas", "veces", "vuelta", "gente", "plata", "consulta",
}
# Sinónimos de cuadro: si el guión dice «línea» y el prompt dice «curva», el referente ESTÁ.
SINONIMOS = [{"linea", "curva", "grafico", "pantalla", "monitor"},
             {"frasco", "gotero", "pipeta", "botella"},
             {"pizarra", "pizarron", "tablero"},
             {"vaso", "vasos"},
             {"aparato", "audifono", "audiofono"},
             {"caja", "cajita", "paquete"}]
STOP = {"se", "lo", "la", "el", "me", "te", "de", "que", "un", "una", "y", "no", "es", "en", "a",
        "al", "del", "eso", "esto", "por", "con", "para", "los", "las", "mi", "tu", "su"}
# SÓLO las formas que CITAN algo dicho antes. «¿Y por qué molesta más trabajando?» o «¿Cómo se
# toma?» son preguntas NUEVAS: no exigen antecedente y meterlas daba cinco rojos falsos.
REPREGUNTA = (r"^¿(?:Cómo que|A qué te referís con|Y eso de|Qué querés decir con|Cómo es eso de)\s+([a-záéíóúñ ]{4,28})\??")
CARTEL = r"(cartel|p[oó]ster|poster|l[aá]mina|pizarr|pantalla|monitor|afiche|gr[aá]fico)"


def norm(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def secciones(t):
    d = {}
    for s in re.split(r"\n## (?=\d+ [·\-])", t)[1:]:
        m = re.match(r"(\d+)", s)
        if m:
            d[m.group(1)] = d.get(m.group(1), "") + s
    return d


def bloques(sec):
    return [(m.group(1), m.group(2))
            for m in re.finditer(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M)]


def prompts_de(sec):
    """SÓLO los prompts de imagen, y por LÍNEA.

    ⚠ Dos formas de quedar ciego acá, y me comí las dos:
    · Tomar todos los backticks largos mete los **audiolines**, con lo cual el guión se compara
      contra sí mismo y cualquier deíctico matchea → cero hallazgos en las quince tandas.
    · Buscar ``Nanobanana[^`]*`(...)` `` falla porque la etiqueta va en su propio code span
      (`` `Nanobanana Pro:` `ugc, iphone shot…` ``): entre la palabra y el prompt hay un backtick,
      así que el patrón no llega nunca → «0 creativos con imagen declarada».
    Por eso el contador de creativos se imprime SIEMPRE [[gates-ciegos-y-gates-que-mienten]].
    """
    out = []
    for linea in sec.splitlines():
        if not re.search(r"Nanobanana", linea, re.I):
            continue
        out += [x for x in re.findall(r"`([^`]{40,})`", linea) if "Nanobanana" not in x]
    return " ".join(out).lower()


def referente_visible(sust, pr):
    s = norm(sust).rstrip("s")
    if s in pr:
        return True
    # diminutivo → base (27-09, R67-c1: «este frasquito» con «frasco de gotero Mentra» en cuadro
    # daba rojo): frasquito→frasco · cajita→caja · botellita→botella
    for suf, base in (("quito", "co"), ("quita", "ca"), ("guito", "go"), ("ito", "o"), ("ita", "a")):
        if s.endswith(suf) and len(s) > len(suf) + 2 and (s[:-len(suf)] + base) in pr:
            return True
    for grupo in SINONIMOS:
        if s in {norm(x).rstrip("s") for x in grupo}:
            return any(norm(x).rstrip("s") in pr for x in grupo)
    return False


# ---- los seis ejes de la FICHA -------------------------------------------------------------
EJES = [
    # ⚠ sólo PERSONAS: «una sola fórmula» y «con el pitido» no son compañía. Sin el ancla verbal,
    # el eje marcaba «sola» en un creativo de avatar masculino.
    ("quién más hay", r"\b((estoy|vivo|me qued[éo]|se qued[óo]|estaba|est[áa]bamos) (sol[oa]|solit[oa])"
                      r"|los dos|las dos|mi (mujer|marido|hija|hijo|nieto|nieta|vecina|vecino)"
                      r"|nadie más|conmigo|acompañad[oa])\b"),
    ("momento",       r"\b(de d[ií]a|de noche|de mañana|de tarde|a la madrugada|al mediodía|"
                      r"tres de la (mañana|madrugada)|reci[eé]n me levant|antes de dormir)\b"),
    ("producto",      r"\b(sin abrir|reci[eé]n (me )?lleg|empezad[oa]|primer frasco|segundo frasco|"
                      r"todav[ií]a en la caja|lo abr[ií]|hace (un mes|dos meses|tres semanas))\b"),
    ("lugar",         r"\b(ac[áa] adentro|en esta (cabina|cocina|consultorio|mesa|pieza)|"
                      r"en el (consultorio|living|taller|garage|patio)|en casa)\b"),
    ("estado",        r"\b(antes|ahora|desde que|ya no|volv[ií]|dej[eé] de|hace (un mes|seis semanas))\b"),
    ("props dichos",  r"\b(gotero|frasco|aud[ií]fono|ventilador|radio|pizarr\w+|pantalla|"
                      r"vasos|caja|cuaderno|taza|reloj|auriculares|audi[oó]metro)\b"),
]


def main(arg, ficha=False):
    p = Path(arg)
    carpeta = p if p.is_dir() else p.parent
    g = [f for f in carpeta.glob("mentra-[rh]*-*.md")
         if not re.search(r"(avatar-bloques|PRODUCCION|-VO|brolls?)\b", f.name)]
    b = next(iter(carpeta.glob("*avatar-bloques.md")), None)
    if not g:
        sys.exit(f"no encuentro el guión en {carpeta}")
    if b is None:
        print("ROJO — no existe el doc de bloques: generalo con armar_bloques.py antes de esto")
        return 1
    tg = g[0].read_text(encoding="utf-8")
    tb = b.read_text(encoding="utf-8")
    # ⚠ 2026-08-19: el corte era `tg.index("# PARTE 1"):tg.index("# PARTE 2")` y **explotaba en
    # las tandas sin PARTE 2** — que desde el 19-08 son todas, porque el b-roll dejó de vivir en
    # una sección aparte y pasó a emitirse dentro de cada pieza
    # [[doc-produccion-cada-guion-se-lee-solo]]. El gate no cortaba: devolvía «0 creativos», que
    # `qa_reno` marca como verde ciego. Ahora corta en el primer título de nivel 1 posterior.
    if "# PARTE 1" in tg:
        ini = tg.index("# PARTE 1")
        m = re.search(r"^# \S", tg[ini + 10:], re.M)
        cuerpo = tg[ini:ini + 10 + m.start()] if m else tg[ini:]
    else:
        cuerpo = tg
    G, B = secciones(cuerpo), secciones(tb)
    spec = next(iter(carpeta.glob("_bloques-*.json")), None)
    S = json.loads(spec.read_text(encoding="utf-8")).get("creativos", {}) if spec else {}

    # EL B-ROLL TAMBIÉN PONE EL REFERENTE EN CUADRO. Los inserts se declaran arriba del doc, fuera
    # de la sección del creativo («### ▸ Imagen **MIE1 · la mielina…** (madre) — b-roll del c5, c9»),
    # así que sin mapearlos un «este nervio» ilustrado por un 3D salía marcado igual.
    broll = {}
    for m in re.finditer(r"^###[^\n]*b-roll del ([^\n]+)\n(.*?)(?=\n###|\Z)", tb, re.M | re.S):
        pr = prompts_de(m.group(2))
        for c in re.findall(r"c(\d+)", m.group(1)):
            broll[c] = broll.get(c, "") + " " + pr

    rojos, vistos = [], 0
    for k in sorted(G, key=int):
        pr = prompts_de(B.get(k, "")) + " " + broll.get(k, "")
        bl = bloques(G[k])
        if len(pr) < 80 or not bl:
            continue
        vistos += 1
        # 1 · deíctico sin referente
        # `CONTEXTO VISUAL:` declara que el referente entra en EDICIÓN (placa, conteo, cartel) y no en
        # ninguna imagen: pasa e imprime, como en qa_tanda (R68-c5 «estas señales» = placas 1-5, 28-09)
        ctx = " ".join(re.findall(r"^CONTEXTO VISUAL:.*$", G[k], re.M)).lower()
        for et, tx in bl:
            for d in re.finditer(r"\b(est[ae]|estos|estas)\s+([a-záéíóúñ]{5,14})\b", tx, re.I):
                s = d.group(2).lower()
                if s in ABSTRACTOS or referente_visible(s, pr):
                    continue
                if s in ctx:
                    print(f"      (!) c{k} [{et}]: «{d.group(0)}» con CONTEXTO VISUAL declarado")
                    continue
                rojos.append(f"c{k} [{et}]: «{d.group(0)}» y no hay {s} en ninguna imagen del "
                             f"creativo — un deíctico sin su cosa en cuadro no se entiende")
        # 2 · repregunta sin antecedente
        for i, (et, tx) in enumerate(bl):
            if " / A: " not in tx or not i:
                continue
            vo = tx.split(" / A: ")[0].replace("VO:", "").strip()
            m = re.match(REPREGUNTA, vo, re.I)
            if not m:
                continue
            claves = [w for w in re.findall(r"[a-záéíóúñ]+", norm(m.group(1)))
                      if w not in STOP and len(w) > 3]
            # el antecedente puede estar en CUALQUIER bloque anterior, no sólo en el de al lado:
            # en R41-c2 el «ninguno me lo explicó» remite a los cuatro otorrinos del HOOK, dos
            # bloques atrás. Mirar sólo el previo daba un rojo falso.
            prev = norm(" ".join(t for _, t in bl[:i]))
            if claves and not any(c in prev for c in claves):
                rojos.append(f"c{k} [{et}]: la voz en off repregunta «{vo[:40]}» y el bloque "
                             f"anterior nunca lo dijo — al cambiar el hook quedó sin antecedente")
        # 3 · señalar sin nada que señalar
        if (S.get(k) or {}).get("senalar") and not re.search(CARTEL, pr, re.I):
            rojos.append(f"c{k}: el spec declara `senalar` y el prompt no tiene cartel, pizarra "
                         f"ni pantalla — no hay adónde señalar")
        # 4 · edad en primera persona vs la del avatar
        edad = (S.get(k) or {}).get("edad")
        NUM = {"cuarenta": 40, "cincuenta": 50, "sesenta": 60, "setenta": 70}
        for et, tx in bl:
            m = re.search(r"\b(tengo|cumpl[ií]|a mis)\s+(\w+)", tx, re.I)
            if not m or not edad:
                continue
            n = NUM.get(m.group(2).lower()) or (int(m.group(2)) if m.group(2).isdigit() else None)
            if n and abs(n - int(edad)) > 9:
                rojos.append(f"c{k} [{et}]: dice «{m.group(0)}» y el avatar tiene {edad}")

    print(f"{g[0].name} — {vistos} creativos con imagen declarada")
    if rojos:
        print(f"\nNO CUMPLE — {len(rojos)} incoherencia(s) guión ↔ producción:")
        for r in rojos:
            print("   " + r)
    else:
        print("COHERENCIA OK — deícticos, repreguntas, señalar y edades cierran")

    if ficha:
        print("\n" + "=" * 78)
        print("FICHA PARA REVISAR A OJO — lo que el guión AFIRMA de la escena, por creativo.")
        print("Se lee contra el prompt de al lado. Lo que no coincida se arregla ACÁ, antes de")
        print("promptear: después el guión está congelado.")
        print("=" * 78)
        for k in sorted(G, key=int):
            bl = bloques(G[k])
            if not bl:
                continue
            texto = " ".join(t for _, t in bl)
            filas = []
            for nombre, rx in EJES:
                hits = sorted({m.group(0).lower() for m in re.finditer(rx, texto, re.I)})
                if hits:
                    filas.append((nombre, ", ".join(hits[:6])))
            tit = re.match(r"\d+ [·\-] (.+)", G[k].splitlines()[0])
            print(f"\n── c{k} · {(tit.group(1) if tit else '')[:62]}")
            for n, v in filas:
                print(f"     {n:14} {v[:92]}")
            pr = prompts_de(B.get(k, ""))
            print(f"     {'PROMPT':14} {pr[:92]}…" if pr else f"     {'PROMPT':14} —")
    return 1 if rojos else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); sys.exit(2)
    sys.exit(main(args[0], "--ficha" in sys.argv))
