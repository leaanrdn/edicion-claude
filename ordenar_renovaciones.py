# -*- coding: utf-8 -*-
"""Ordena el papeleo de cada renovación en SU carpeta y regenera el índice.

    python ordenar_renovaciones.py             # muestra el plan, no toca nada
    python ordenar_renovaciones.py --aplicar   # mueve y reescribe las rutas

Una tanda = una carpeta `guiones/H<NN>/` (desde 16-10) o `guiones/R<NN>-<DIA>/` (viejas) con todo su papeleo junto:
guión · bloques de avatar · producción · VO (+ los .txt de ElevenLabs) · b-roll ·
la config del PDF y el PDF ya armado.

**Lo que NO se mueve:** los clips y proyectos de edición (`Downloads/<PROYECTO> MENTRA/`)
y los videos finales (`Downloads/FINAL CLAUDE/`). Pesan GB y los `job.json` guardan rutas
absolutas — moverlos rompe los proyectos. En su lugar cada carpeta de proyecto recibe un
`_QUE-ES.md` que dice de qué tanda es, y el índice `guiones/_RENOVACIONES.md` los enlaza.

Al cerrar una tanda nueva: agregar su entrada en FICHA y volver a correrlo.
"""
import json, re, shutil, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

EC = Path(__file__).resolve().parent
G = EC / "guiones"
DL = EC.parent                       # C:\Users\user\Downloads
FINALES = DL / "FINAL CLAUDE"
DIAS = ("lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo")

# Ficha editorial de cada tanda: (creativos, público, ángulo, estado, proyecto de clips).
# Es lo único que se escribe a mano — las rutas y el conteo de videos salen del disco.
FICHA = {
    "R46-FRIO-INCONSCIENTE": (10, "100 % frío INCONSCIENTE · reparto dictado: qa-dualcast, "
                             "3 qa-comentario, comentario EGC, EGC pizarra, unboxing, animado y 2 pantalla dividida",
                             "Estrena el formato PANTALLA DIVIDIDA (split 50/50 en el hook, del reel de MenLab) y "
                             "la regla de los TRES canales: el problema va dicho, visto en la escena del a-roll, o "
                             "las dos — ninguna pieza necesita cartel de edición",
                             "Guiones cerrados — clips por generar", None),
    "R45-ANGULOS-FRIO": (10, "100 % frío INCONSCIENTE (un solo nivel de consciencia para toda la "
                         "tanda) · 4 AUTORIDAD · 4 EGC · 2 OTRO · avatares 38-62",
                         "Primera tanda del método por ÁNGULOS: Gonza tira el ángulo y qué busca, "
                         "el formato y el guión los elegimos nosotros (qa_calco no aplica). Cuerpo "
                         "EDUCACIONAL DIRECTO con el molde del reel de 247k, hooks del banco viral, "
                         "criterio ALTERNATIVO de fonemas (102-107) declarado",
                         "En edición — 6 de 10 entregadas", "R45"),
    "R44-JUEVES": (10, "Seis públicos en un día: M55-64, H55-64, M65+, M45-54, H65+, H45-54 · avatares 47-62",
                   "Quinto día de EXPLOTACIÓN — dispositivo: EL TIEMPO (dos cronológicas semana a "
                   "semana, los horarios del pitido, el nunca-es-tarde). Tres CALCO LIBRE (v16/v14/"
                   "v06 agotados), seis HOOK NUEVO (cuatro por Leandro en el checkpoint 15-08) y el "
                   "c10 estrena la base ANIMADO (la hoja de Ginkgo se presenta)",
                   "Guiones cerrados — clips por generar", None),
    "R43-MIERCOLES": (10, "Seis públicos en un día: M65+, M45-54, M55-64, H65+, H55-64, H45-54 · avatares 47-62",
                      "Cuarto día de EXPLOTACIÓN — el día de las cabinas y las autoridades: dos "
                      "dualcast de cabina (gemelos declarados c1~c3), la enfermera de la "
                      "convergencia (cortisol, no estrógeno), el otorrino laboral, pizarrón + "
                      "pizarra 7=1 con dibujos nuevos, checklist de formas de intentarlo y la "
                      "comparativa frasco-audífono",
                      "Guiones cerrados — clips por generar", None),
    "R42-MARTES": (10, "Seis públicos en un día: M65+, H55-64, H65+, M55-64, M45-54, H45-54 · avatares 38-58",
                   "Segundo día de EXPLOTACIÓN: pizarrón + 7 vasos + unboxing. Cuatro piezas CALCO "
                   "LIBRE declarado (v12/v14 agotados al 100 %, v17/v06 casi); el c1 calca textual "
                   "el v18 intacto y el c9 el v04",
                   "Guiones cerrados — clips por generar", None),
    "R41-LUNES": (10, "Cinco públicos en un día: M65+, M55-64, H65+, H55-64, M45-54 · avatares 45-58",
                  "Primera tanda del método de EXPLOTACIÓN: cada pieza calca un winner base que dicta "
                  "la guía semanal (v08-v18) y sólo cambia el hook, el público y la fórmula nueva",
                  "Editada y entregada — 10/10", "R41 LUN"),
    "R40-DOMINGO": (10, "Mujeres 55-64 · calco de los winners",
                    "Réplica pieza por pieza de diez winners de la cuenta",
                    "En edición — 2 de 10 entregadas", "DOM9"),
    "R39-SABADO": (10, "Mujeres 65+ (el que más compra) · avatares en pantalla 50-58",
                   "Resignarse no es un diagnóstico — hilo: LA FRASE QUE NO ERA UN DIAGNÓSTICO. Los tres ganchos virales del video de Lucía Germano",
                   "Guiones cerrados — clips por generar", None),
    "R38-VIERNES": (10, "Adultos 35-44 (exploración) · avatares en pantalla 35-42",
                    "No sos muy joven: empezó temprano, y eso juega a favor — hilo: LA EDAD, DICHA Y DESARMADA. Estructura conservadora, arco de winners",
                    "Entregada", "VIE7"),
    "R37-JUEVES": (10, "Hombres 45-54 · avatares en pantalla 38-45",
                   "Todavía estás trabajando y el zumbido ya te está molestando — dispositivo: EL SONIDO DEL TRABAJO QUE PARA (un sonido laboral se corta y el silencio es el pico)",
                   "Entregada", "JUE6"),
    "R36-MIERCOLES": (10, "Mujeres 45-54 · avatares en pantalla 38-45",
                      "No te pido que dejes nada — dispositivo: EL GESTO QUE PARTE LA PIEZA (un solo plano, el pico es el cuerpo y el sonido)",
                      "Entregada", "MIER5"),
    "R35-MARTES": (10, "Hombres 55-64 · avatares en pantalla 45-52",
                   "Te vendieron volumen para un ruido que no viene del volumen — dispositivo: EL APARATO EN CUADRO",
                   "Entregada", "MAR4"),
    "R34-LUNES": (10, "Hombres 65+ · avatares en pantalla 52-60",
                  "Lo tenés hace años, nunca lo consultaste, y no es una condena — dispositivo: LA CONSULTA QUE NO HIZO",
                  "Entregada", "LUN3"),
    "R33-DOMINGO": (10, "Mujeres 55-64 · avatares en pantalla 45-52",
                    "Réplicas del corpus de competencia: la coincidencia temporal es la puerta, el riego es el mecanismo",
                    "En edición", "DOM2 MENTRA"),
    "R32-SABADO": (10, "Mujeres 65+ · avatares 50-58",
                   "Que te digan que te resignes no es un diagnóstico — dispositivo: LA FRASE QUE TE DIJERON",
                   "Entregada", "SAB1 MENTRA"),
    "R31-DOMINGO": (11, "50-70 que dejaron de participar en reuniones",
                    "Recuperar la vida social — el villano es la silla vacía",
                    "Entregada · falta el faceless de Ginkgo", "RENO 29-7 MENTRA"),
    "R30-SABADO": (10, "30-50 con insomnio que no identificaron el zumbido como causa",
                   "No es que no podés dormir, es que hay algo sonando — informativo, sin venta directa",
                   "Entregada", "RENO 28-7 MENTRA"),
    "R29-VIERNES": (12, "Mujeres 35-55 con vida activa",
                    "Organizás todo menos esto — el día del unboxing",
                    "Entregada", "RENO 27-7 MENTRA"),
    "R28-JUEVES": (12, "Los que ya toman de todo y el pitido sigue",
                   "No es sumar otro frasco, es que ninguno apunta al oído",
                   "Escrita, sin editar", None),
    "R27-MIERCOLES": (12, "—",
                      "10 creativos con público + 2 pizarrones (los dos mejores ROAS de la semana: 4,01 y 4,61)",
                      "12/12 editados · videos no localizados en disco", None),
    "R26-MARTES": (10, "—", "—", "Histórica", None),
    "R26-LUNES": (10, "—", "—", "Histórica", None),
    "R19-SABADO": (10, "—", "—", "Histórica", None),
    "R19-VIERNES": (10, "—", "—", "Histórica", None),
    "R19-JUEVES": (10, "—", "—", "Histórica", None),
    "R19-MIERCOLES": (9, "—", "—", "Histórica", None),
    "R19-DOMINGO": (0, "—", "—", "Histórica · solo queda el PDF", None),
    "R18-DOMINGO": (9, "—", "—", "Histórica", None),
}

TIPO = [  # (regex sobre el nombre, etiqueta para el índice)
    (r"-avatar-bloques\.md$", "Bloques de avatar"),
    (r"-PRODUCCION\.md$", "Producción"),
    (r"-VO-elevenlabs$", "VO suelto (.txt para ElevenLabs)"),
    (r"-VO\.md$", "VO"),
    (r"-brolls?\.md$", "B-roll"),
    (r"-editados\.json$|-editados\.py$", "Config del PDF de editados"),
    (r"^_pdf-.*\.json$|^_pdf-.*\.py$", "Config del PDF de guiones"),
    (r"\.md$", "Guión"),
]


def carpeta_de(nombre, stem):
    """A qué tanda pertenece un archivo, por su nombre."""
    m = re.match(r"^mentra-r(\d+)-([a-z]+)", stem)          # mentra-r33-domingo-10.md
    if m and m.group(2) in DIAS:
        return f"R{m.group(1)}-{m.group(2).upper()}"
    m = re.match(r"^_pdf-r(\d+)-([a-z]+)", stem)            # _pdf-r33-domingo.json
    if m:
        if m.group(2) in DIAS:
            return f"R{m.group(1)}-{m.group(2).upper()}"
        # _pdf-r33-editados.json → el día no está en el nombre; lo resuelve el número,
        # siempre que esa R tenga una sola tanda.
        cand = [k for k in FICHA if k.startswith(f"R{m.group(1)}-")]
        return cand[0] if len(cand) == 1 else None
    m = re.match(r"^R(\d+)-([A-Z]+)-", nombre)              # R33-DOMINGO-guiones.pdf
    if m:
        return f"R{m.group(1)}-{m.group(2)}"
    return None


def etiqueta(nombre):
    for rx, et in TIPO:
        if re.search(rx, nombre):
            return et
    return "Otro"


def plan():
    """[(origen, destino)] de todo lo que hay que mover."""
    mov = []
    for p in sorted(G.iterdir()):                            # docs sueltos en guiones/
        if p.name.startswith("_RENOVACIONES"):
            continue
        # ⛔ 2026-08-18: SÓLO ARCHIVOS. El barrido existe para acomodar docs sueltos, pero
        # `iterdir()` trae también las carpetas de tanda, y el regex `^R(\d+)-([A-Z]+)-` —pensado
        # para `R33-DOMINGO-guiones.pdf`— matcheaba `R45-ANGULOS-FRIO` y devolvía `R45-ANGULOS`:
        # el script se llevó la carpeta de la tanda ADENTRO de una carpeta nueva, con el guión,
        # los bloques y el config adentro. Una tanda cuyo nombre tiene dos guiones lo dispara.
        if p.is_dir():
            continue
        c = carpeta_de(p.name, p.stem)
        if c and p.parent.name != c:
            mov.append((p, G / c / p.name))
    # ⛔ EL PDF DE PRESENTACIÓN SE QUEDA EN DESCARGAS (Leandro, 2026-08-13). Este bloque hacía lo
    # contrario —barría `Downloads/R*.pdf` y los metía en la carpeta de su tanda— y era lo que
    # deshacía el orden en cada corrida. Es el único archivo de la tanda que se abre y se manda
    # por fuera del repo, así que vive donde se lo busca [[presentacion-pdf-guiones]].
    # El .pdf tampoco se mueve DESDE `guiones/`: si aparece uno ahí, se avisa y se lo deja.
    mov = [(a, b) for a, b in mov if a.suffix.lower() != ".pdf"]
    sueltos = [p for p in G.rglob("*.pdf")]
    if sueltos:
        print(f"(!) {len(sueltos)} PDF en guiones/ — el lugar es Descargas: " +
              ", ".join(p.name for p in sueltos[:4]))
    return mov


def reescribir_configs():
    """Los configs de PDF apuntan al .md (en su carpeta) y al .pdf.

    ⛔ El `out` va SIEMPRE a Descargas (regla 2026-08-13): el PDF de presentación es el único
    archivo de la tanda que vive fuera del repo. `pdf_reno.py` ya lo fuerza al escribir, pero
    este reapunte lo devolvía a la carpeta de la tanda y el config quedaba mintiendo — la misma
    desincronización que el gate pdf_config existe para cazar."""
    tocados = []
    for cfg in sorted(G.rglob("_pdf-r*.json")):
        j = json.loads(cfg.read_text(encoding="utf-8"))
        antes = (j.get("md"), j.get("out"))
        car = cfg.parent.name
        if "md" in j:
            j["md"] = f"guiones/{car}/{Path(j['md']).name}"
        if "out" in j:
            j["out"] = (DL / Path(j["out"].replace("\\", "/")).name).as_posix()
        if (j.get("md"), j.get("out")) != antes:
            cfg.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding="utf-8")
            tocados.append(cfg.name)
    return tocados


def videos_de(tanda):
    """Qué creativos de esa tanda ya están renderizados, leído de FINAL CLAUDE."""
    n = tanda.split("-")[0].lower()
    if not FINALES.exists():
        return []
    # el nombre puede empezar por la tanda (`r35-c1_…`) o traerla en el medio
    # (`mentra_ugc_r28-c1_…`): sin el `(?:^|_)` el contador daba 0 para R34 y R35 y el
    # índice las publicaba como «sin videos» estando entregadas.
    return sorted({int(m.group(1)) for f in FINALES.glob("*.mp4")
                   if (m := re.search(rf"(?:^|_){n}-c(\d+)_", f.name))})


def indice():
    # 16-10: las renovadas nuevas se llaman por su H<NN> (`guiones/H29/`); las viejas `R<NN>-<DIA>` siguen. H primero.
    tandas = sorted([d for d in G.iterdir() if d.is_dir() and (re.match(r"^R\d+-", d.name) or re.match(r"^H\d+(-|$)", d.name))],
                    key=lambda d: (d.name[0] != "H", -int(re.match(r"[RH](\d+)", d.name).group(1)), d.name))
    L = ["# RENOVACIONES MENTRA — índice",
         "",
         "> Generado por `ordenar_renovaciones.py`. **Una tanda = una carpeta** `guiones/R<NN>-<DIA>/`",
         "> con todo su papeleo: guión, bloques, producción, VO, config del PDF y el PDF armado.",
         "> Los clips y los videos NO viven acá (pesan GB y los proyectos guardan rutas absolutas):",
         "> cada carpeta de proyecto tiene un `_QUE-ES.md` que dice de qué tanda es.",
         "", "## De un vistazo", "",
         "| Tanda | Estado | Videos | Público | Clips y proyectos |",
         "|---|---|---|---|---|"]
    for d in tandas:
        n, pub, _ang, est, proy = FICHA.get(d.name, (0, "—", "—", "—", None))
        v = videos_de(d.name)
        vs = f"{len(v)}/{n}" + ("" if not n or len(v) == n else
                                f" — faltan {', '.join('c%d' % x for x in range(1, n + 1) if x not in v)}")
        L.append(f"| **[{d.name}]({d.name}/)** | {est} | {vs if v else '—'} | {pub} | "
                 f"{'`Downloads/' + proy + '/`' if proy else '—'} |")

    L += ["", "## Qué hay en cada carpeta", ""]
    for d in tandas:
        n, pub, ang, est, proy = FICHA.get(d.name, (0, "—", "—", "—", None))
        L += [f"### {d.name} · {n} creativos — {est}", ""]
        if pub != "—":
            L.append(f"**Público:** {pub}  ")
        if ang != "—":
            L.append(f"**Ángulo:** {ang}")
        L += ["", "| Doc | Archivo |", "|---|---|"]
        for p in sorted(d.iterdir(), key=lambda x: (etiqueta(x.name), x.name)):
            L.append(f"| {etiqueta(p.name)} | [{p.name}]({d.name}/{p.name}) |")
        if proy:
            L.append(f"| Clips y proyectos | `Downloads/{proy}/adN/` |")
        v = videos_de(d.name)
        if v:
            L.append(f"| Videos finales | `Downloads/FINAL CLAUDE/*_{d.name.split('-')[0].lower()}-c*` "
                     f"({len(v)}: {', '.join('c%d' % x for x in v)}) |")
        L.append("")
    L += ["---", "",
          "**Transversal, fuera de toda tanda:** `Downloads/MENTRA-comparativa-4-renovaciones.pdf` · "
          "auditorías en `feedback/` · análisis de corpus en `analisis/` · tablero en `MENTRA-METRICAS.md`.", ""]
    (G / "_RENOVACIONES.md").write_text("\n".join(L), encoding="utf-8")
    return len(tandas)


def que_es():
    """Un cartel dentro de cada carpeta de proyecto: esas SÍ se quedan donde están."""
    hechos = []
    for tanda, (n, pub, ang, est, proy) in FICHA.items():
        if not proy or not (DL / proy).exists():
            continue
        (DL / proy / "_QUE-ES.md").write_text(
            f"# {proy} → **{tanda}**\n\n"
            f"Clips y proyectos de edición de la tanda **{tanda}** ({n} creativos — {est}).\n\n"
            f"**Público:** {pub}  \n**Ángulo:** {ang}\n\n"
            f"- Guiones y demás papeleo: `EdicionClaude/guiones/{tanda}/`\n"
            f"- Índice de todas las tandas: `EdicionClaude/guiones/_RENOVACIONES.md`\n"
            f"- Videos finales: `Downloads/FINAL CLAUDE/*_{tanda.split('-')[0].lower()}-c*`\n\n"
            f"> **No renombrar esta carpeta ni los `adN`:** los `job.json` de cada proyecto guardan\n"
            f"> rutas absolutas. Los clips del banco sí se pueden mover (el resolver de `build.py`\n"
            f"> es por basename recursivo), pero **nunca renombrar**.\n", encoding="utf-8")
        hechos.append(proy)
    return hechos


if __name__ == "__main__":
    aplicar = "--aplicar" in sys.argv
    mov = plan()
    if not mov:
        print("no hay nada que mover — ya está ordenado")
    for o, d in mov:
        print(f"  {'mover ' if aplicar else 'movería'}  {o.name:<44} -> guiones/{d.parent.name}/")
        if aplicar:
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(o), str(d))
    if not aplicar:
        print(f"\n{len(mov)} archivo(s). Nada tocado — repetí con --aplicar.")
        sys.exit(0)
    print("\nconfigs de PDF reapuntados:", ", ".join(reescribir_configs()) or "ninguno")
    print("carteles _QUE-ES.md:", ", ".join(que_es()) or "ninguno")
    print(f"índice guiones/_RENOVACIONES.md — {indice()} tandas")
