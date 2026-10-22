# -*- coding: utf-8 -*-
"""armar_pdf_config.py — el config del PDF SE GENERA/SINCRONIZA desde la Matriz, no se escribe a mano.

Por qué existe (2026-08-15): el `_pdf-*.json` era lo único que se escribía a mano y el PDF de R39
salió con cuatro hooks viejos porque la corrección se aplicó al guión y el config quedó donde
estaba. `pdf_config` (en qa_reno) lo detecta; este script lo EVITA: hooks, formato, público y
duración salen de la Matriz y del conteo real de bloques/fonemas del guión.

Uso:
  python armar_pdf_config.py guiones/R<NN>-<DIA>/            # en seco: muestra qué cambiaría
  python armar_pdf_config.py guiones/R<NN>-<DIA>/ --aplicar  # escribe

- Si el config NO existe: emite el esqueleto completo (con __SUB__/__INTRO__ a redactar y los
  nombres de archivo auto-generados — revisarlos a mano).
- Si el config YA existe: sincroniza SOLO hook · formato · publico · dur de cada creativo
  (respeta titulo, subtitulo, intro, notas, subs y archivo, que son redacción/decisión humana).
- El "out" siempre apunta a Downloads/ (pdf_reno lo fuerza igual, pero el config no miente).
"""
import io, json, re, sys, unicodedata
from pathlib import Path

EC = Path(__file__).resolve().parent
sys.path.insert(0, str(EC))
import importlib.util
_s = importlib.util.spec_from_file_location("fon", EC / "fonemas.py")
F = importlib.util.module_from_spec(_s); _s.loader.exec_module(F)

PUB = {"M65+": "Mujeres 65+", "M55-64": "Mujeres 55-64", "M45-54": "Mujeres 45-54",
       "H65+": "Hombres 65+", "H55-64": "Hombres 55-64", "H45-54": "Hombres 45-54",
       "M35-44": "Mujeres 35-44", "H35-44": "Hombres 35-44"}
PUBF = {"M65+": "mujeres65", "M55-64": "mujeres55", "M45-54": "mujeres45",
        "H65+": "hombres65", "H55-64": "hombres55", "H45-54": "hombres45",
        "M35-44": "mujeres35", "H35-44": "hombres35"}
FON_POR_SEG = 14.5   # medido sobre los clips del motor


def _slug(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def _norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").strip(" *|")


def leer_matriz(t):
    """Lee la Matriz del día MAPEANDO POR ENCABEZADO, nunca por posición.

    ⚠ 2026-08-18: el parser viejo asumía 6 columnas fijas (`| n | fmt | dinámica | público |
    ángulo | «hook» |`) con `(.+?)` — que además matchea el `|`. La Matriz del método por ÁNGULOS
    tiene 7 (`| # | ÁNGULO | FORMATO | Dinámica | constr. | quién habla | Hook |`) y los grupos se
    corrieron: el config de R45 quedó con «MONO-TEMA · — en cámara | fonoaudióloga 45» de público.
    **No cortó: escribió mal en silencio**, que es peor. Misma familia que
    [[parser-de-gate-muere-cuando-cambia-el-metodo]] — al cambiar el método, muere el parser.
    """
    filas, hdr = [], None
    for ln in t.split("\n"):
        if not ln.lstrip().startswith("|"):
            hdr = None          # se cortó la tabla: la próxima busca su propio encabezado
            continue
        cel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if hdr is None:
            if any(_norm(c) == "hook" for c in cel):
                hdr = [_norm(c) for c in cel]
            continue
        if len(cel) != len(hdr) or not cel[0].strip("*").isdigit():
            continue
        filas.append(dict(zip(hdr, cel)))
    return filas


def leer_guion(md):
    t = io.open(md, encoding="utf-8").read()
    # solo PARTE 1: la PARTE 2 cita etiquetas en tablas de b-roll y ensucia el conteo
    t = re.split(r"^# PARTE 2", t, flags=re.M)[0]
    filas = leer_matriz(t)
    info = {}
    secs = re.split(r"^## (\d+) ·", t, flags=re.M)
    for i in range(1, len(secs), 2):
        n = int(secs[i]); body = secs[i + 1]
        # sólo las etiquetas que ABREN línea son bloques; una nota que cita `[EL GOTERO]` en el
        # medio de un párrafo no lo es (el c1 contaba 8 bloques por eso).
        et = re.findall(r"^`\[([^\]]+)\]`", body, re.M)
        fons = [F.fonemas(x) for x in re.findall(r"^`\[[^\]]+\]` (.+)", body, re.M)]
        info[n] = (len(et), sum(fons))
    return filas, info


def main():
    carpeta = Path(sys.argv[1])
    aplicar = "--aplicar" in sys.argv
    md = next(carpeta.glob("mentra-[rh]*-10.md"), None) or next(carpeta.glob("mentra-[rh]*.md"))   # (16-10) r<NN> viejo / h<NN> nuevo
    tag = re.search(r"mentra-([rh]\d+)-([a-z]+)", md.name)
    rnn, dia = tag.group(1), tag.group(2)
    cfg_path = carpeta / f"_pdf-{rnn}-{dia}.json"
    filas, info = leer_guion(md)
    if not filas:
        sys.exit("!! no encontré la Matriz del día (filas «| n | … | «hook» |») — sin eso no hay config")

    existe = cfg_path.exists()
    cfg = json.load(io.open(cfg_path, encoding="utf-8")) if existe else {
        "md": str(md).replace("\\", "/"),
        "out": f"C:/Users/user/Downloads/{rnn.upper()}-{dia.upper()}-guiones.pdf",
        "titulo": f"MENTRA LABS — {rnn.upper()} · {dia.upper()}",
        "subtitulo": "__SUB__", "intro_titulo": "Qué se calcó, y qué se declaró",
        "intro": "__INTRO__", "notas": [], "creativos": []}
    porn = {c["n"]: c for c in cfg.get("creativos", [])}
    cambios = []
    consc = re.search(r"^\*\*Consciencia:\*\*\s*(.+)$", io.open(md, encoding="utf-8").read(), re.M)
    for fila in filas:
        def col(*claves, d=""):
            for k in claves:
                if fila.get(k): return re.sub(r"\*+", "", fila[k]).strip()
            return d
        n = int(col("#", "n").strip("*"))
        nb, fo = info.get(n, (7, 700))
        crudo = col("hook")
        if not crudo.startswith("«"):
            continue      # la fila remite a otra carpeta (el EGC de dosis): no es una pieza de la tanda
        hook = crudo.strip("«»")
        fmt, dine = col("formato"), col("dinamica")
        ang = col("angulo", "winner base", "winner")
        # público: la Matriz vieja trae la columna; la del método por ÁNGULOS no — ahí el eje es
        # el nivel de consciencia (declarado una vez para toda la tanda) y quién habla.
        pub = col("publico")
        quien = col("quien habla", "avatar")
        base = fmt.split("·")[0].strip().upper()
        resto = fmt.split("·", 1)
        formato = f"{base} · {dine}" + (f" · {resto[1].strip()}" if len(resto) > 1 else "")
        cst = col("constr.")
        if cst and cst[0] not in "—-": formato += f" · constr. {cst}"
        if pub:
            publico = f"{PUB.get(pub, pub)} · {ang}"
        else:
            nivel = re.sub(r"[✓*]", "", consc.group(1)).strip() if consc else "frío"
            nivel = re.sub(r"^(las|los)\s+\d+\s+a\s+", "", nivel).strip().lower()
            publico = " · ".join(x for x in (nivel, quien) if x)
        dur = f"~{round(fo / FON_POR_SEG)} s · {nb} bloques"
        c = porn.get(n)
        if c is None:
            c = {"n": n, "publico": publico, "formato": formato, "dur": dur,
                 "subs": "karaoke amarillo" if ("DUALCAST" in base or nb >= 9) else "estáticos",
                 "hook": hook,
                 "archivo": f"{rnn}-c{n}_{_slug(base)}_{_slug(ang)[:28].strip('-')}_{PUBF.get(pub, _slug(pub))}"}
            cfg["creativos"].append(c); cambios.append(f"c{n}: NUEVO")
        else:
            for k, v in (("hook", hook), ("formato", formato), ("publico", publico), ("dur", dur)):
                if c.get(k) != v:
                    cambios.append(f"c{n}.{k}: «{str(c.get(k))[:40]}…» → «{v[:40]}…»")
                    c[k] = v
    cfg["creativos"].sort(key=lambda c: c["n"])
    if not cambios:
        print(f"ok — {cfg_path.name} ya está sincronizado con la Matriz"); return
    for c in cambios:
        print(("  " if aplicar else "  (seco) ") + c)
    if aplicar:
        json.dump(cfg, io.open(cfg_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"OK -> {cfg_path}" + ("  ·  ⚠ redactar __SUB__/__INTRO__ y revisar archivos" if not existe else ""))
    else:
        print(f"({len(cambios)} cambio(s) — correr con --aplicar para escribir)")


if __name__ == "__main__":
    main()
