# -*- coding: utf-8 -*-
"""preparar_sombra.py — arma una SOMBRA para medir/re-editar sin tocar nada real (auditoría 24-10, F3). 0 tokens.

MODO H61 (default, el de la auditoría):
    python scripts/analisis/preparar_sombra.py --corrida <nombre> [--piezas ad1,ad4] [--entradas <dir>] [--golden <dir>]
- Copia las entradas CONGELADAS (`golden/_entradas_v1/`: adN/01.mp4, _tomas.json, edit/*.json, transcripts, _edicion.json)
  a `Downloads/FOUNDER/_SOMBRA-AUDITORIA-2410/` (bajo FOUNDER → se encienden FV4 y verdes_auto; con «_» → los ledgers de
  b-roll la podan; sin H/R → `tanda_nombre` no la resuelve como H61 ni registra costo).
- Reescribe en TODOS los .json de la sombra cada ruta a la carpeta real de H61 → la sombra, y `entrega` de
  `_edicion.json` → `golden/<corrida>/` (lo que `editar.py` entrega va ahí; `FINAL_CLAUDE` lo exporta `sombra_tanda.py`).
- ABORTA (rc 3) si después de reescribir queda algún string con «FINAL CLAUDE» o con la carpeta real de H61.

MODO TANDA CUALQUIERA (24-10, prueba de réplica R75-H19 ad1):
    python scripts/analisis/preparar_sombra.py --origen <carpeta de tanda> --piezas ad1 --destino <carpeta sombra>
        --entrega <carpeta> [--refs t8] [--alias R75] [--musica-desde <MUSIC del vivo>] [--corrida <nombre>]
- Copia de la tanda REAL (sólo se LEE) las piezas pedidas SIN sus intermedios renderizados (edit/*.mp4|wav|png, segs/,
  _split_aroll/, _INFORME.json, _ROJO.md, _etapas.json): quedan los clips, la ficha/plan/mapa y los json de edición. También
  `_edicion.json` reducido a `_default` + esas piezas, el b-roll de la tanda y, por cada `--refs`, su video, su análisis,
  su transcripción y la caché de análisis local (para re-analizar en la sombra).
- Reescribe en todos los .json (y en la ficha/mapa de texto) cada ruta absoluta a la tanda — con su nombre actual y con su
  `--alias` (R75-H19 se llamaba R75: `Downloads\\R75\\…` y `Downloads\\R75-H19\\…`) — hacia la sombra, y cada
  `…\\FINAL CLAUDE\\<archivo>` hacia `--entrega/<archivo>`.
- `--musica-desde`: copia a `<repo>/MUSIC/` (ignorado por git) las músicas `referencias/*.wav` que cita `_edicion.json`
  (`editar.py` las busca en `<repo>/MUSIC`).
- ABORTA (rc 3) si queda cualquier ruta absoluta a `FINAL CLAUDE` o a la tanda real. El nombre del destino no puede
  resolverse como tanda (`tanda_nombre.es_tanda`): sin token R<NN>/H<NN>, para no ensuciar costos ni ledgers.
"""
import argparse
import json
import re
import shutil
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
AUD = DL / "AUDITORIA-SISTEMA-2026-10-24"
SOMBRA = DL / "FOUNDER" / "_SOMBRA-AUDITORIA-2410"
ORIG = DL / "FOUNDER" / "FOUNDER-H61-RENOVADA-5"
PIEZAS = [f"ad{i}" for i in range(1, 7)]
_DL_RX = r"[A-Za-z]:[\\/]+Users[\\/]+user[\\/]+Downloads[\\/]+"
_DL_RX_POSIX = r"/c/Users/user/Downloads/"
RX_FINAL_GEN = re.compile(_DL_RX + r"FINAL CLAUDE[\\/]+", re.I)
EXT_TEXTO = (".md", ".txt")
INTERMEDIOS_EDIT = (".mp4", ".wav", ".png", ".bak")     # lo que rehace `editar.py` (modo --origen)


def rx_dir(nombres):
    """Regex de una carpeta de Downloads que se llama como cualquiera de `nombres` (ruta absoluta, con \\ o /, o la POSIX de
    Git Bash); termina donde sigue una barra, comilla o el fin: `R75` NO matchea `R75-H19` ni `R750`."""
    alt = "|".join(re.escape(n) for n in sorted(set(nombres), key=len, reverse=True))
    fin = r"(?=[\\/\"'\s,;)\]]|$)"
    return re.compile(f"(?:{_DL_RX}|{_DL_RX_POSIX})(?:FOUNDER[\\\\/]+)?(?:{alt}){fin}", re.I)   # FOUNDER/ = la subcarpeta de tandas FOUNDER


# --- modo H61 (conservado tal cual) ----------------------------------------------------------------------------------
RX_ORIG = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+user[\\/]+Downloads[\\/]+FOUNDER[\\/]+FOUNDER-H61-RENOVADA-5", re.I)
RX_ORIG_POSIX = re.compile(r"/c/Users/user/Downloads/FOUNDER/FOUNDER-H61-RENOVADA-5", re.I)
RX_FINAL = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+user[\\/]+Downloads[\\/]+FINAL CLAUDE[\\/]+FOUNDER-H61-RENOVADA-5[^\"\\/]*", re.I)
# prohibido = una ruta ABSOLUTA a FINAL CLAUDE o a la carpeta real (un NOMBRE de archivo con «H61» o `guiones/…` relativo
# al repo —sólo se lee— no cuenta)
PROHIBIDO = re.compile(r"Downloads[\\/]+FINAL CLAUDE|" + RX_ORIG.pattern + "|" + RX_ORIG_POSIX.pattern, re.I)


def reescribir(v, entrega, destino=None, rx_orig=None, rx_final=None):
    """Recorre el json y cambia cada string que apunta a la tanda real (carpeta o entrega) por la sombra / entrega.
    Sin `rx_orig` = modo H61 (SOMBRA global, `FINAL CLAUDE\\FOUNDER-H61-RENOVADA-5…` → la carpeta `entrega`)."""
    if isinstance(v, dict):
        return {k: reescribir(x, entrega, destino, rx_orig, rx_final) for k, x in v.items()}
    if isinstance(v, list):
        return [reescribir(x, entrega, destino, rx_orig, rx_final) for x in v]
    if isinstance(v, str):
        return reescribir_texto(v, entrega, destino, rx_orig, rx_final)
    return v


def reescribir_texto(s, entrega, destino=None, rx_orig=None, rx_final=None):
    if rx_orig is None:
        s = RX_FINAL.sub(entrega.as_posix(), s)
        s = RX_ORIG.sub(SOMBRA.as_posix(), s)
        return RX_ORIG_POSIX.sub(SOMBRA.as_posix(), s)
    s = (rx_final or RX_FINAL_GEN).sub(lambda m: Path(entrega).as_posix() + "/", s)
    return rx_orig.sub(lambda m: Path(destino).as_posix(), s)


def prohibidos(v, donde, out, rx=None):
    rx = rx or PROHIBIDO
    if isinstance(v, dict):
        for k, x in v.items():
            prohibidos(x, f"{donde}.{k}", out, rx)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            prohibidos(x, f"{donde}[{i}]", out, rx)
    elif isinstance(v, str) and rx.search(v):
        out.append((donde, v[:160]))


def alias_de(nombre):
    """`R75-H19` → `R75` (la carpeta se llamaba así antes de renombrarse por su H). Sin guion+H<NN> → None."""
    m = re.match(r"^(.+?)-H\d+.*$", nombre)
    return m.group(1) if m else None


def ignorar_intermedios(directorio, nombres):
    """`shutil.copytree(ignore=…)` del modo --origen: sin los render intermedios de `edit/`, sin segmentos ni backups."""
    d = Path(directorio)
    out = []
    for n in nombres:
        p = d / n
        if n in ("edit_v1", "segs", "_split_aroll", "_INFORME.json", "_ROJO.md", "_etapas.json") or n.startswith("_old") or ".bak" in n:
            out.append(n)
        elif d.name == "edit" and p.is_file() and p.suffix.lower() in INTERMEDIOS_EDIT:
            out.append(n)
    return out


def nombre_sin_token(destino):
    """El destino NO puede resolverse como tanda (costos y ledgers lo registrarían). -> lista de canon hallados (debe ser [])."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    import tanda_nombre as TN
    return TN.nombre_en_texto(Path(destino).name)


def main_origen(a):
    origen, destino, entrega = Path(a.origen).resolve(), Path(a.destino).resolve(), Path(a.entrega).resolve()
    piezas = [p.strip() for p in a.piezas.split(",") if p.strip()]
    if not origen.is_dir() or any(not (origen / p).is_dir() for p in piezas):
        sys.exit(f"!! falta la tanda o alguna pieza en {origen}")
    if (hall := nombre_sin_token(destino)):
        sys.exit(f"!! el nombre del destino se resuelve como tanda {hall}: usá uno sin R<NN>/H<NN> ({destino.name})")
    if destino == origen or origen in destino.parents:
        sys.exit("!! el destino no puede estar dentro de la tanda real")
    nombres = [origen.name] + ([a.alias] if a.alias else ([alias_de(origen.name)] if alias_de(origen.name) else []))
    rx_orig = rx_dir(nombres)
    prohib = re.compile(RX_FINAL_GEN.pattern + "|" + rx_orig.pattern, re.I)
    destino.mkdir(parents=True, exist_ok=True)
    entrega.mkdir(parents=True, exist_ok=True)
    for p in piezas:
        if (destino / p).exists():
            shutil.rmtree(destino / p)
        shutil.copytree(origen / p, destino / p, ignore=ignorar_intermedios)
    if (origen / "b-roll").is_dir():
        shutil.copytree(origen / "b-roll", destino / "b-roll", dirs_exist_ok=True)
    ed = json.loads((origen / "_edicion.json").read_text(encoding="utf-8"))
    ed = {k: v for k, v in ed.items() if k == "_default" or k in piezas}
    (destino / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    ref_in = origen / "_referencias"
    for r in [x.strip() for x in a.refs.split(",") if x.strip()]:
        ref_out = destino / "_referencias"
        (ref_out / "_analisis").mkdir(parents=True, exist_ok=True)
        (ref_out / "edit" / "transcripts").mkdir(parents=True, exist_ok=True)
        for f in [ref_in / f"{r}.mp4", *(ref_in / "_analisis").glob(f"{r}.*"), *(ref_in / "_analisis").glob(f"{r}_PLANOS.json"),
                  ref_in / "edit" / "transcripts" / f"{r}.json"]:
            if f.exists():
                dst = ref_out / f.relative_to(ref_in)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dst)
        w = ref_in / "_analisis" / "_work_sin_gemini" / r
        if w.is_dir():
            shutil.copytree(w, ref_out / "_analisis" / "_work_sin_gemini" / r, dirs_exist_ok=True)
    for f in ("_musica.json", "_ESTRUCTURA.md"):
        if (ref_in / f).exists():
            (destino / "_referencias").mkdir(exist_ok=True)
            shutil.copy2(ref_in / f, destino / "_referencias" / f)
    if a.musica_desde:
        mus = {x for v in ed.values() if isinstance(v, dict) for x in [v.get("music")] if x}
        for m in sorted(mus):
            src, dst = Path(a.musica_desde) / m, Path(__file__).resolve().parents[2] / "MUSIC" / m
            if src.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                print(f"música copiada a {dst}")
            else:
                print(f"  (sin música {src})")
    malos, n = [], 0
    for j in destino.rglob("*"):
        if not j.is_file():
            continue
        if j.suffix.lower() == ".json":
            try:
                d = json.loads(j.read_text(encoding="utf-8"))
            except (ValueError, UnicodeDecodeError):
                continue
            d2 = reescribir(d, entrega, destino, rx_orig)
            if j.name == "_edicion.json":
                for k, v in d2.items():
                    if isinstance(v, dict) and (k.startswith("ad") or k == "_default"):
                        v["entrega"] = entrega.as_posix()
            prohibidos(d2, j.relative_to(destino).as_posix(), malos, prohib)
            if d2 != d:      # un json sin rutas reales no se reescribe (conserva bytes y mtime: las cachés de análisis siguen frescas)
                j.write_text(json.dumps(d2, ensure_ascii=False, indent=1), encoding="utf-8")
                n += 1
        elif j.suffix.lower() in EXT_TEXTO:
            try:
                t = j.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            t2 = reescribir_texto(t, entrega, destino, rx_orig)
            if t2 != t:
                j.write_text(t2, encoding="utf-8")
            n += 1
    (destino / "_SOMBRA.json").write_text(json.dumps({
        "corrida": a.corrida, "preparado": time.strftime("%Y-%m-%d %H:%M:%S"), "origen_real": origen.as_posix(),
        "entrega": entrega.as_posix(), "piezas": piezas, "refs": a.refs, "alias": nombres[1:]}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    if malos:
        for donde, v in malos[:20]:
            print(f"  !! {donde}: {v}")
        print(f"ABORTA: {len(malos)} rutas siguen apuntando a FINAL CLAUDE o a {origen.name} real")
        sys.exit(3)
    print(f"sombra lista: {len(piezas)} piezas · {n} archivos reescritos · entrega → {entrega} · {destino}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corrida", default=None, help="(modo H61: obligatorio) nombre de la corrida = carpeta de entrega en golden/")
    ap.add_argument("--piezas", default=",".join(PIEZAS))
    ap.add_argument("--entradas", default=str(AUD / "golden" / "_entradas_v1"))
    ap.add_argument("--golden", default=str(AUD / "golden"))
    ap.add_argument("--desde-real", action="store_true",
                    help="copia la pieza REAL entera (con intermedios y su entregable de `entrega`) a `<sombra>-V2`: para "
                         "medir el CIERRE (codo de paralelismo) sobre lo ya entregado, sin tocar lo real")
    ap.add_argument("--origen", help="MODO TANDA CUALQUIERA: carpeta de la tanda real (sólo se lee)")
    ap.add_argument("--destino", help="con --origen: carpeta de la sombra (nombre SIN token R<NN>/H<NN>)")
    ap.add_argument("--entrega", help="con --origen: carpeta donde entregará `editar.py` (nunca FINAL CLAUDE)")
    ap.add_argument("--refs", default="", help="con --origen: referencias a copiar (p. ej. t8)")
    ap.add_argument("--alias", help="con --origen: nombre anterior de la tanda (default: lo que va antes de «-H<NN>»)")
    ap.add_argument("--musica-desde", help="con --origen: carpeta MUSIC del vivo de donde copiar la música de la pieza")
    a = ap.parse_args()
    if a.origen:
        if not (a.destino and a.entrega):
            sys.exit("--origen pide --destino y --entrega")
        return main_origen(a)
    if not a.corrida:
        sys.exit("--corrida es obligatorio (modo H61)")
    global SOMBRA
    piezas = [p.strip() for p in a.piezas.split(",") if p.strip()]
    entrega = Path(a.golden) / a.corrida
    if a.desde_real:
        SOMBRA = SOMBRA.with_name(SOMBRA.name + "-V2")
        ent = ORIG
        ed_real = json.loads((ORIG / "_edicion.json").read_text(encoding="utf-8"))
    else:
        ent = Path(a.entradas)
    if not ent.is_dir() or any(not (ent / p / "01.mp4").exists() for p in piezas):
        sys.exit(f"!! faltan entradas en {ent}")
    entrega.mkdir(parents=True, exist_ok=True)
    SOMBRA.mkdir(parents=True, exist_ok=True)
    for p in piezas:
        if (SOMBRA / p).exists():
            shutil.rmtree(SOMBRA / p)
        shutil.copytree(ent / p, SOMBRA / p, ignore=shutil.ignore_patterns("edit_v1", "_old*", "*.bak*"))
        for viejo in ("_INFORME.json", "edit/_ROJO.md", "edit/_etapas.json"):   # estado anterior: lo rehace el cierre
            (SOMBRA / p / viejo).unlink(missing_ok=True)
        if a.desde_real:                                   # el entregable REAL, con el nombre que buscará el cierre
            e_dir = Path((ed_real.get(p) or {}).get("entrega") or "")
            src = e_dir / f"{ORIG.name}-{p}.mp4"
            if not src.exists():
                sys.exit(f"!! no encuentro el entregable de {p}: {src}")
            shutil.copy2(src, entrega / f"{SOMBRA.name}-{p}.mp4")
    if (SOMBRA / "_logs").exists():
        shutil.rmtree(SOMBRA / "_logs")
    for f in ("_edicion.json", "_DECISIONES.md", "_DECISIONES-COORDINADOR.md"):
        if (ent / f).exists():
            shutil.copy2(ent / f, SOMBRA / f)
    # `fin_de_toma` lee las transcripciones de los CRUDOS en `<tanda>-CRUDOS/transcripts/` (sólo lectura; copia)
    cr_real, cr_sombra = ORIG.with_name(ORIG.name + "-CRUDOS") / "transcripts", SOMBRA.with_name(SOMBRA.name + "-CRUDOS") / "transcripts"
    if cr_real.is_dir():
        shutil.copytree(cr_real, cr_sombra, dirs_exist_ok=True)
    malos, n = [], 0
    for j in [SOMBRA / "_edicion.json", *[q for p in piezas for q in (SOMBRA / p).rglob("*.json")]]:
        try:
            d = json.loads(j.read_text(encoding="utf-8"))
        except (ValueError, UnicodeDecodeError):
            continue
        d = reescribir(d, entrega)
        if j.name == "_edicion.json":
            for k, v in d.items():
                if isinstance(v, dict) and (k.startswith("ad") or k == "_default"):
                    v["entrega"] = entrega.as_posix()
        prohibidos(d, j.relative_to(SOMBRA).as_posix(), malos)
        j.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        n += 1
    (SOMBRA / "_SOMBRA.json").write_text(json.dumps({
        "corrida": a.corrida, "preparado": time.strftime("%Y-%m-%d %H:%M:%S"), "entradas": ent.as_posix(),
        "entrega": entrega.as_posix(), "piezas": piezas, "origen_real": ORIG.as_posix()}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    if malos:
        for donde, v in malos[:20]:
            print(f"  !! {donde}: {v}")
        print(f"ABORTA: {len(malos)} rutas siguen apuntando a FINAL CLAUDE o a H61 real")
        sys.exit(3)
    print(f"sombra lista: {len(piezas)} piezas · {n} json reescritos · entrega → {entrega} · {SOMBRA}")


if __name__ == "__main__":
    main()
