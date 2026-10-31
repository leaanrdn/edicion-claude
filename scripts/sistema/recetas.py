"""Recetas de los scripts de EDICIÓN en UN archivo: `scripts/_RECETAS.md` (uso · flags · imprevistos · intérprete).

    python scripts/sistema/recetas.py              resumen (cuántos, tamaño, fallas) sin escribir
    python scripts/sistema/recetas.py --escribir   regenera scripts/_RECETAS.md (≤ 40 k caracteres)

Existe por un costo MEDIDO (R68, 04-10): los agentes `editor` gastaron 26 M tokens leyendo el CÓDIGO de
los scripts (sed/grep sobre texto_pantalla.py, fx_pass.py…) sólo para saber sus flags. Acá se lee una vez,
en local: docstring + `--help` real (timeout 20 s, cwd temporal) + las filas de IMPREVISTOS.md que lo nombran.
Qué scripts: los que invocan `editar.py` y `scripts/verificar/cierre_pieza.py`, los de TOOLING.md que viven en
carpetas de edición (verificar · componer · musica · audio · watcher · estado · skills edicion-aroll y
ugc-broll-ad) y una lista fija (OBLIGATORIOS). `--help` sólo se corre si el script usa argparse (si no, flags
de `sys.argv` y docstring). Intérprete: `.venv-voz` si el script lo nombra o si con Python312 falta un módulo.
"""
import argparse
import ast
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

E = Path(__file__).resolve().parents[2]
SK = Path.home() / ".claude" / "skills"
OUT = E / "scripts" / "_RECETAS.md"
PY312 = r"C:\Program Files\Python312\python.exe"
VOZ = E / ".venv-voz" / "Scripts" / "python.exe"
# 24-10: matte_matanyone (recorte RVM+SAM) corre en `.venv-matanyone/env` (lo dice su docstring); antes salía «.venv-voz ·
# falta módulo con Python312» y en la recuperación del 24-10 parecía que faltaba reinstalar algo
MAT = E / ".venv-matanyone" / "env" / "Scripts" / "python.exe"
TOPE = 40_000
LOCALES = set()   # nombres de módulos propios (cualquier .py del proyecto o de las skills)

OBLIGATORIOS = ["texto_pantalla.py", "fx_pass.py", "capa_vs_persona.py", "espacio_libre.py", "tamano_texto.py",
                "aire_bloques.py", "cartel_auto.py", "marco_pip.py", "split_aroll.py", "build_av.py",
                "subs_vs_guion.py", "qa_contraste_render.py", "entregar.py", "estado_reno.py", "renombrar_tanda.py", "editar.py",
                "cierre_pieza.py", "build.py", "subs.py", "concurrencia_piezas.py"]
# carpetas «de edición» para los nombres que vienen de TOOLING.md
CARPETAS = ("scripts/verificar", "scripts/componer", "scripts/musica", "scripts/audio", "scripts/watcher",
            "scripts/estado", "scripts/remotion", "SK/edicion-aroll", "SK/ugc-broll-ad")
# en esas carpetas pero son de ANÁLISIS de referencias / guión / prompts, no de editar (si editar.py o
# cierre_pieza.py los llaman, entran igual)
NO_EDICION = re.compile(r"^(analizar_referencias?|clasificar_texto|consistencia_reglas|diferencia_planos|"
                        r"endcard_referencia|eventos_\w+|fusionar_eventos|guion_vs_cliente|juez_\w+|limites_\w+|"
                        r"migrar_\w+|objeto_en_mano|planos_gemma|planos_referencia|planos_vs_prompts|preflight_\w+|"
                        r"prompts_vs_planos|segunda_lectura|sistema_vs_\w+|sondas_\w+|test_\w+|texto_en_video|"
                        r"venc|qa|alinear_cancion_ref|voz_fv4_en_base)$")
EXCLUIR = ("__pycache__", "node_modules", ".venv", "site-packages", "_backup", "backups", "_old", "\\old\\")
# orden de preferencia cuando un nombre existe en varios lugares
PREF = ("SK/edicion-aroll/scripts", "SK/edicion-aroll", "SK/ugc-broll-ad", "scripts/", ".")


def rel(p):
    s = str(p)
    if s.startswith(str(E)):
        return str(p.relative_to(E)).replace("\\", "/") or "."
    if s.startswith(str(SK)):
        return "SK/" + str(p.relative_to(SK)).replace("\\", "/")
    return s


def indice():
    idx = {}
    for base in (E, SK):
        for p in base.rglob("*.py"):
            if any(x in str(p) for x in EXCLUIR):
                continue
            idx.setdefault(p.name, []).append(p)
    for n, ps in idx.items():
        def rango(p):
            r = rel(p)
            for i, pre in enumerate(PREF):
                if pre == "." and "/" not in r:
                    return i
                if r.startswith(pre):
                    return i
            return len(PREF)
        ps.sort(key=lambda p: (rango(p), len(str(p))))
    return idx


def nombres(texto):
    return set(re.findall(r"\b([A-Za-z0-9_]+\.py)\b", texto))


def candidatos(idx):
    llamados = set()
    for f in (E / "editar.py", E / "scripts" / "verificar" / "cierre_pieza.py"):
        if f.exists():
            llamados |= nombres(f.read_text(encoding="utf-8", errors="replace"))
    tooling = nombres((E / "TOOLING.md").read_text(encoding="utf-8", errors="replace"))
    sel = {}
    for n in sorted(set(OBLIGATORIOS) | llamados | tooling):
        ps = idx.get(n)
        if not ps:
            continue
        p = ps[0]
        r = rel(p)
        de_edicion = any(r.startswith(c) for c in CARPETAS) and not NO_EDICION.match(n[:-3])
        tier = "A" if (n in OBLIGATORIOS or n in llamados) else ("B" if de_edicion else None)
        if tier:
            sel[n] = {"path": p, "rel": r, "tier": tier, "llamado": n in llamados}
    return sel


def docstring(src):
    try:
        d = ast.get_docstring(ast.parse(src)) or ""
    except Exception:  # noqa: BLE001
        d = ""
    if not d:
        com = []
        for ln in src.splitlines()[:30]:
            if ln.startswith("#!") or "coding" in ln[:20]:
                continue
            if ln.startswith("#"):
                com.append(ln.lstrip("# ").rstrip())
            elif ln.strip():
                break
        d = "\n".join(com)
    return d


def uso(doc, tope=260):
    lineas = [ln.strip() for ln in doc.splitlines() if ln.strip()]
    out = " ".join(lineas[:3])
    out = re.sub(r"\s+", " ", out)
    return (out[:tope - 1] + "…") if len(out) > tope else out


def modulos_ausentes(src, carpeta):
    """Imports de primer nivel que Python312 no encuentra (y no son un .py vecino ni de scripts/)."""
    import importlib.util
    try:
        arbol = ast.parse(src)
    except Exception:  # noqa: BLE001
        return []
    mods = set()
    for nodo in arbol.body:
        nodos = [nodo]
        if isinstance(nodo, ast.Try):   # `try: import torch` también cuenta
            nodos = nodo.body
        for x in nodos:
            if isinstance(x, ast.Import):
                mods |= {a.name.split(".")[0] for a in x.names}
            elif isinstance(x, ast.ImportFrom) and x.module and not x.level:
                mods.add(x.module.split(".")[0])
    faltan = []
    for m in sorted(mods):
        if (carpeta / f"{m}.py").exists() or (carpeta / m).is_dir() or m in LOCALES:
            continue
        try:
            if importlib.util.find_spec(m) is None:
                faltan.append(m)
        except Exception:  # noqa: BLE001
            faltan.append(m)
    return faltan


def interprete(info, textos_guia):
    """venv-voz si una guía lo INVOCA con ese intérprete o si a Python312 le falta un módulo que importa."""
    n = re.escape(info["path"].name)
    if re.search(r"\.venv-matanyone[/\\]env[/\\]Scripts[/\\]python(?:\.exe)?`?\s+[^\s`]*" + n, info["src"]):
        return "venv-matanyone", ""
    pat = re.compile(r"\.venv-voz[/\\]Scripts[/\\]python(?:\.exe)?`?\s+[^\s`]*" + n)
    if any(pat.search(t) for t in [info["src"]] + textos_guia):
        return "venv-voz", ""
    faltan = modulos_ausentes(info["src"], info["path"].parent)
    return ("venv-voz", "sin " + ",".join(faltan[:3]) + " en Python312") if faltan else ("py312", "")


def correr_help(info):
    src = info["src"]
    if "argparse" not in src and "ArgumentParser" not in src:
        info["help"] = None
        return info
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    cwd = tempfile.gettempdir()
    order = [VOZ, PY312] if info["interp"] == "venv-voz" and VOZ.exists() else [PY312, VOZ]
    if info["interp"] == "venv-matanyone":
        order = [MAT]
    for exe in order:
        if not Path(exe).exists():
            continue
        try:
            r = subprocess.run([str(exe), str(info["path"]), "--help"], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=20, cwd=cwd, env=env)
        except subprocess.TimeoutExpired:
            info["help"], info["err"] = None, "timeout 20 s"
            return info
        txt = (r.stdout or "") + (r.stderr or "")
        if "ModuleNotFoundError" in txt or "No module named" in txt:
            info["err"] = "falta módulo con " + ("venv-voz" if exe == VOZ else "venv-matanyone" if exe == MAT else "Python312")
            continue
        if r.returncode == 0 and ("usage" in txt.lower() or "options" in txt.lower()):
            info["help"] = r.stdout or txt
            info["interp"] = "venv-voz" if exe == VOZ else "venv-matanyone" if exe == MAT else "py312"
            info.pop("err", None)
            return info
        info["err"] = f"--help salió {r.returncode}"
    info["help"] = None
    return info


def flags_de_help(h, desc):
    """`usage:` + opciones → «pos1 pos2 · --a N (desc) · --b …»."""
    pos, opts = [], []
    usage = re.search(r"usage:(.*?)(?:\n\s*\n|$)", h, re.S)
    sec = None
    cur = None
    for ln in h.splitlines():
        if re.match(r"^\S.*:\s*$", ln):
            low = ln.lower()
            sec = "pos" if "positional" in low else ("opt" if ("option" in low or "argument" in low) else "otra")
            cur = None
            continue
        m = re.match(r"^\s{1,4}(-[^\s].*?|[a-zA-Z_][\w{},<>-]*)(?:\s{2,}(.*))?$", ln)
        if m and sec in ("pos", "opt", "otra"):
            nom, d = m.group(1).strip(), (m.group(2) or "").strip()
            if nom.startswith("-h") or nom.startswith("--help"):
                cur = None
                continue
            if nom.startswith("-"):
                # «-o OUT, --out OUT» → la forma larga
                partes = [x.strip() for x in re.split(r",\s+(?=-)", nom)]   # no parte {a,b,c}
                nom = next((x for x in partes if x.startswith("--")), partes[0])
                # «--out-video OUT_VIDEO» → «--out-video» (el metavar default no dice nada); «[X ...]» → «…»
                mm = re.match(r"^(-[\w-]+)\s+(.*)$", nom)
                if mm:
                    meta = mm.group(2).replace(" ...]", "…]")
                    if meta.strip("[]…. ").upper() == mm.group(1).lstrip("-").replace("-", "_").upper():
                        meta = "V…" if "…" in meta else "V"
                    nom = f"{mm.group(1)} {meta}"
                cur = [nom, d]
                opts.append(cur)
            else:
                cur = [nom, d]
                pos.append(cur)
        elif cur is not None and ln.strip() and ln.startswith(" " * 6) and len(cur[1]) < 200:
            cur[1] = (cur[1] + " " + ln.strip()).strip()
    def fmt(par):
        n, d = par
        d = re.sub(r"\s+", " ", d)
        if desc and d:
            return f"{n} ({d[:desc] + ('…' if len(d) > desc else '')})"
        return n
    if not pos and not opts and usage:
        return re.sub(r"\s+", " ", usage.group(1)).strip()
    return " · ".join([fmt(p) for p in pos] + [fmt(o) for o in opts])


def flags_de_argv(src):
    fl = sorted(set(re.findall(r"""["'](--[a-z0-9][a-z0-9_-]*)["']""", src)))
    n = max([int(x) for x in re.findall(r"sys\.argv\[(\d+)\]", src)] or [0])
    s = (f"argv[1..{n}] posicionales" if n else "") + (" · " if n and fl else "") + " ".join(fl)
    return s or "(sin flags detectables)"


def imprevistos(texto):
    filas = []
    sec = ""
    for ln in texto.splitlines():
        if ln.startswith("#"):
            sec = ln
            continue
        if ln.startswith("|") and not ln.startswith("|---") and "síntoma" not in ln[:20]:
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            if len(c) >= 3:
                filas.append(("t", c[0], c[-1], ln))
        elif ln.lstrip().startswith("- "):
            filas.append(("b", ln.strip()[2:], "", ln))
    return filas


def poda_del_archivo():
    """Las secciones que `digerir_imprevistos.py --podar` pasó al ARCHIVO (filas ya resueltas en motor/gate, 19-10):
    siguen contando para las recetas como antes de la poda; el resto del ARCHIVO no."""
    p = E / "IMPREVISTOS-ARCHIVO.md"
    if not p.exists():
        return ""
    out, dentro = [], False
    for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.startswith("## "):
            dentro = "digerir_imprevistos" in ln
        if dentro:
            out.append(ln)
    return "\n".join(out)


def recetas_de(nombre, filas, maximo, largo):
    stem = nombre[:-3]
    if "_" in stem or len(stem) >= 8:
        pat = re.compile(r"(?<![\w/])" + re.escape(stem) + r"(?:\.py)?(?!\w)")
    else:
        pat = re.compile(r"(?<![\w/])" + re.escape(nombre) + r"(?!\w)")
    en_accion, resto = [], []
    for tipo, a, b, ln in filas:
        if not pat.search(ln):
            continue
        txt = (f"{a} → {b}" if tipo == "t" else a).replace("**", "")
        txt = re.sub(r"\s+", " ", txt).strip()
        if len(txt) > largo:
            txt = txt[:largo - 1] + "…"
        (en_accion if (tipo == "t" and pat.search(b)) else resto).append(txt)
    vistos, out = set(), []
    for t in en_accion + resto:
        k = t[:60]
        if k in vistos:
            continue
        vistos.add(k)
        out.append(t)
        if len(out) >= maximo:
            break
    return out


def armar(sel, filas, cap):
    """cap = dict de topes por tier: uso, desc de flag, largo flags, n recetas, largo receta."""
    bloques = []
    for n in sorted(sel, key=str.lower):
        i = sel[n]
        c = cap[i["tier"]]
        u = uso(i["doc"], c["uso"]) or "(sin docstring)"
        if i.get("help"):
            fl = flags_de_help(i["help"], c["desc"])
        else:
            fl = flags_de_argv(i["src"])
        if len(fl) > c["flags"]:
            fl = fl[:c["flags"] - 1] + "…"
        cab = f"### {n}\n`{i['rel']}`" + (" · **.venv-voz**" if i["interp"] == "venv-voz" else
                                            " · **.venv-matanyone/env**" if i["interp"] == "venv-matanyone" else "") \
            + (" · [ruta]" if i["llamado"] else "")
        if i.get("err"):
            cab += f" · ⚠ {i['err']}"
        txt = [cab, f"- uso: {u}", f"- flags: {fl}"]
        rs = recetas_de(n, filas, c["rec"], c["rlargo"])
        for r in rs:
            txt.append(f"- ⚠ {r}")
        bloques.append((n, "\n".join(txt)))
    idx = " · ".join(n[:-3] for n, _ in bloques)
    cabeza = ("# RECETAS de los scripts de edición (generado — NO editar a mano; lo escrito a mano va en "
              "`scripts/_RECETAS-MANUAL.md`, que se pega al final: flujos de rehook y de DOC DE PRODUCCIÓN, gates de "
              "prompts, shell)\n\n"
              "> `python scripts/sistema/recetas.py --escribir` lo regenera. Antes de leer el CÓDIGO de un script "
              "para saber sus flags, buscar acá (`grep -A6 '### nombre.py' scripts/_RECETAS.md`). Ruta `SK/` = "
              "`~/.claude/skills/`. Intérprete: `\"/c/Program Files/Python312/python.exe\"` salvo **.venv-voz** "
              "(`.venv-voz/Scripts/python.exe`); siempre con `PYTHONUTF8=1`. [ruta] = lo corre `editar.py` o "
              "`cierre_pieza.py` (no hace falta llamarlo a mano). «⚠» = fila de IMPREVISTOS.md que lo nombra "
              "(síntoma → acción). En flags, `V` = un valor, `V…` = varios; `(…)` = comienzo de su `--help`. "
              "Config/timeline/texto de una pieza: `scripts/estado/pieza_info.py <T> <p>`.\n\n"
              f"**Índice ({len(bloques)}):** {idx}\n")
    return cabeza + "\n" + "\n\n".join(b for _, b in bloques) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--escribir", action="store_true", help="escribe scripts/_RECETAS.md")
    ap.add_argument("--salida", help="otra ruta de salida (prueba); implica --escribir")
    ap.add_argument("--tope", type=int, default=TOPE, help=f"tope de caracteres (default {TOPE})")
    a = ap.parse_args()
    global OUT
    if a.salida:
        OUT, a.escribir = Path(a.salida), True
    idx = indice()
    sel = candidatos(idx)
    guias = [(E / f).read_text(encoding="utf-8", errors="replace") for f in ("TOOLING.md", "CLAUDE.md")
             if (E / f).exists()]
    LOCALES.update(n[:-3] for n in idx)
    LOCALES.update(d.name for base in (E / "scripts", E) for d in base.iterdir() if d.is_dir())
    for n, i in sel.items():
        i["src"] = i["path"].read_text(encoding="utf-8", errors="replace")
        i["doc"] = docstring(i["src"])
        i["interp"], i["por_que"] = interprete(i, guias)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(correr_help, sel.values()))
    filas = imprevistos((E / "IMPREVISTOS.md").read_text(encoding="utf-8", errors="replace")
                        + "\n" + poda_del_archivo())
    # topes: se achican en escalones hasta entrar en TOPE
    # los NOMBRES de los flags no se recortan (flags=900/500): lo primero que se achica son las recetas
    escalones = [
        {"A": dict(uso=260, desc=45, flags=900, rec=4, rlargo=200), "B": dict(uso=200, desc=30, flags=500, rec=2, rlargo=200)},
        {"A": dict(uso=220, desc=35, flags=900, rec=3, rlargo=200), "B": dict(uso=150, desc=20, flags=500, rec=1, rlargo=160)},
        {"A": dict(uso=200, desc=30, flags=900, rec=2, rlargo=180), "B": dict(uso=130, desc=0, flags=500, rec=1, rlargo=140)},
        {"A": dict(uso=180, desc=25, flags=900, rec=2, rlargo=160), "B": dict(uso=110, desc=0, flags=500, rec=0, rlargo=140)},
        {"A": dict(uso=160, desc=20, flags=900, rec=1, rlargo=160), "B": dict(uso=100, desc=0, flags=500, rec=0, rlargo=140)},
        {"A": dict(uso=150, desc=0, flags=700, rec=1, rlargo=140), "B": dict(uso=90, desc=0, flags=300, rec=0, rlargo=140)},
    ]
    tam = []
    for k, cap in enumerate(escalones):
        md = armar(sel, filas, cap)
        tam.append(len(md))
        if len(md) <= a.tope:
            break
    nA = sum(1 for i in sel.values() if i["tier"] == "A")
    sin_help = [n for n, i in sel.items() if i.get("err")]
    print(f"{len(sel)} scripts ({nA} llamados/obligatorios · {len(sel) - nA} de TOOLING) · "
          f"{len(md):,} car. (escalón {k}; probados {', '.join(f'{x:,}' for x in tam)}) · venv-voz: "
          + ", ".join(n + (f" ({i['por_que']})" if i.get("por_que") else "")
                      for n, i in sel.items() if i["interp"] == "venv-voz"))
    falt = [n for n in OBLIGATORIOS if n not in sel]
    if falt:
        print("⚠ obligatorios no encontrados:", ", ".join(falt))
    if sin_help:
        print("⚠ sin --help usable:", ", ".join(f"{n} ({sel[n]['err']})" for n in sorted(sin_help)))
    if len(md) > TOPE:
        print(f"⚠ pasa el tope {TOPE:,} aun en el último escalón")
    # 05-10: las secciones escritas a mano (flujos, scripts fuera del índice) viven en `_RECETAS-MANUAL.md` y se
    # pegan al final; antes se agregaban dentro del generado y cada `--escribir` las borraba.
    manual = E / "scripts" / "_RECETAS-MANUAL.md"
    if manual.exists():
        md = md.rstrip() + "\n\n" + manual.read_text(encoding="utf-8").strip() + "\n"
    if a.escribir:
        OUT.write_text(md, encoding="utf-8")
        print(f"escrito {rel(OUT)}")
    else:
        print("de TOOLING:", " ".join(n[:-3] for n, i in sorted(sel.items()) if i["tier"] == "B"))
        print("(sin --escribir: no se tocó nada)")


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    main()
