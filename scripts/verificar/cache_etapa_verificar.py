# -*- coding: utf-8 -*-
"""cache_etapa_verificar.py — VERIFICA qué LEE cada control que la etapa av reusa (`cierre_pieza.CACHE_CONTROLES`) y FIJA el
sha1 de su código en `scripts/verificar/_cache_etapa_verificado.json` (31-10, HERRAMIENTA).

    python scripts/verificar/cache_etapa_verificar.py <TANDA> <pieza>              (sólo mira: OK / FALLA por control)
    python scripts/verificar/cache_etapa_verificar.py <TANDA> <pieza> --guardar    (además fija los OK y quita los FALLA)
    python scripts/verificar/cache_etapa_verificar.py <TANDA> <pieza> --solo micro_plano,voz_escondida [--guardar]

Cada control corre UNA vez sobre `<pieza>/edit/av_nosubs.mp4` (la misma invocación que la etapa av) bajo un audit hook
(open / listdir / scandir / glob / Popen) y al final se listan los módulos del repo que cargó. FALLA si:
  · abrió un archivo de datos que no está declarado (argv, `archivos`, `_edicion.json` si tiene `claves`, el .md de `guion`,
    `LECTURAS_SIN_EFECTO`). Las temporales (cachés por contenido: Whisper, pedacitos), el intérprete y sus paquetes no cuentan;
  · listó una carpeta que no es temporal ni del intérprete (depende de qué hay adentro: no se puede declarar);
  · cargó un módulo del repo que no está en su `modulos`;
  · lanzó un proceso que no es ffmpeg/ffprobe (lo que lee un hijo python no se ve);
  · (si tiene `claves`) su código nombra una clave que existe en el `_edicion.json` de la tanda y no está en `claves`.
Lo que da FALLA se QUITA del json (= ese control no se reusa hasta arreglar su declaración en `CACHE_CONTROLES`). Sin
`--guardar` no escribe nada. Usa GPU si el audio no está en el caché de Whisper: una tarea con GPU a la vez.
Cuándo: al cambiar alguno de los scripts fijados (la etapa avisa «… cambió desde su verificación → corre fresco»).
Lo que el rastreo NO ve (stat/exists de un archivo que no existía en esta pieza) se declaró leyendo el código: correrlo sobre
una pieza con split + inserts + timeline para cubrir más ramas.
"""
import ast
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def _trazar(out, script, args):
    """Modo hijo: corre `script args` con un audit hook y vuelca lo que tocó + los módulos cargados."""
    import runpy
    ev = {"open": [], "listdir": [], "glob": [], "popen": []}

    import sysconfig
    lib_importlib = os.path.normcase(os.path.join(sysconfig.get_paths()["stdlib"], "importlib")) + os.sep

    def _de_import():
        """El listado lo pide la maquinaria de import (FileFinder lista cada carpeta de sys.path) o `importlib.metadata`
        (numba busca sus complementos al compilar el DTW de Whisper, 31-10): no es un dato."""
        f = sys._getframe(2)
        for _ in range(20):
            if f is None:
                return False
            fn = f.f_code.co_filename
            if fn.startswith("<frozen importlib") or os.path.normcase(fn).startswith(lib_importlib):
                return True
            f = f.f_back
        return False

    def hook(name, a):
        try:
            if name == "open" and a and isinstance(a[0], (str, bytes, os.PathLike)):
                ev["open"].append([os.fsdecode(a[0]), str(a[1]) if len(a) > 1 else ""])
            elif name in ("os.listdir", "os.scandir") and a and not _de_import():
                ev["listdir"].append(os.fsdecode(a[0]) if a[0] is not None else ".")
            elif name in ("glob.glob", "glob.glob/2") and a:
                ev["glob"].append([str(x) for x in a[:2]])
            elif name == "subprocess.Popen" and a:
                ev["popen"].append([str(x) for x in (a[1] if isinstance(a[1], (list, tuple)) else [a[1]])])
        except Exception:  # noqa: BLE001
            pass

    sys.argv = [script] + list(args)
    sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
    sys.addaudithook(hook)
    rc = 0
    try:
        runpy.run_path(script, run_name="__main__")
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    finally:
        mods = sorted({os.path.abspath(m.__file__) for m in list(sys.modules.values())
                       if isinstance(getattr(m, "__file__", None), str)})
        with open(out, "w", encoding="utf-8") as f:
            json.dump({"rc": rc, "modulos": mods, **ev}, f, ensure_ascii=False)
    sys.exit(rc)


if len(sys.argv) > 1 and sys.argv[1] == "--trazar":
    _trazar(sys.argv[2], sys.argv[3], sys.argv[4:])

sys.path.insert(0, str(AQUI))
import cierre_pieza as CP  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
EDIC = CP.EDIC
TEMP = Path(os.path.normcase(str(Path(tempfile.gettempdir()).resolve())))
HOME_CACHE = Path(os.path.normcase(str((Path.home() / ".cache").resolve())))
PERMITIDOS = {"ffmpeg", "ffmpeg.exe", "ffprobe", "ffprobe.exe"}


def _res(p):
    """Ruta absoluta y en minúsculas en Windows (la misma carpeta llega como «c--Users» y «C--Users»)."""
    try:
        q = Path(p).resolve()
    except (OSError, ValueError):
        q = Path(p)
    return Path(os.path.normcase(str(q)))


def _bajo(p, base):
    try:
        p.relative_to(base)
        return True
    except ValueError:
        return False


def _ruido(p, prefijos, pieza=None):
    """No es un dato del control: temporales (cachés por contenido), el intérprete y sus paquetes, Windows, dispositivos.
    Lo que está dentro de la TANDA nunca es ruido (la copia de prueba puede vivir bajo %TEMP%)."""
    if pieza is not None and _bajo(p, pieza):
        return False
    s = str(p).lower()
    if s in ("nul", "con") or s.endswith(("\\nul", "/nul")):
        return True
    if p.suffix.lower() in (".py", ".pyc", ".pyd", ".dll", ".so", ".pth"):
        return True
    if "site-packages" in s or "\\windows\\" in s:
        return True
    return any(_bajo(p, b) for b in [TEMP, HOME_CACHE] + prefijos)


def _ejecutable(pa):
    """Nombre del programa lanzado. En Windows el evento `subprocess.Popen` trae los args YA unidos en un string."""
    if not pa:
        return ""
    s = str(pa[0]).strip()
    if len(pa) == 1:
        if s.startswith('"'):
            s = s[1:].split('"', 1)[0]
        else:
            s = s.split(" ", 1)[0]
    return Path(s).name.lower()


def invocaciones(tanda, folder, ent):
    """Las MISMAS invocaciones que arma la etapa av de `cierre_pieza._main` para estos controles."""
    V, W = EDIC / "scripts" / "verificar", EDIC / "scripts" / "watcher"
    py = sys.executable
    ci = [py, str(V / "cuadro_intruso.py"), str(ent)]
    try:
        luz = CP.luces_reales(CP.editar.Cfg(tanda), folder, tanda / folder / "edit" / "timeline.json")
    except Exception:  # noqa: BLE001
        luz = []
    if luz:
        ci += ["--luz", ",".join(f"{t:.3f}" for t in luz)]
    return {
        "qa_final_video": CP.editar.py(W / "qa_final_video.py", str(ent)),
        "cuadro_intruso": ci,
        "micro_plano": [py, str(V / "micro_plano.py"), str(tanda), folder, "--video", str(ent)],
        "costura_degrade": [py, str(V / "costura_degrade.py"), str(tanda), folder, "--video", str(ent)],
        "voz_escondida": [py, str(V / "voz_escondida.py"), str(tanda), folder, "--video", str(ent)],
    }


def claves_nombradas(rutas):
    """Strings usados como clave en el código (`x.get("k")`, `x["k"]`, `"k" in x`)."""
    out = set()
    for r in rutas:
        try:
            arbol = ast.parse(Path(r).read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            continue
        for n in ast.walk(arbol):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("get", "pop", "setdefault") \
                    and n.args and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str):
                out.add(n.args[0].value)
            elif isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
                out.add(n.slice.value)
            elif isinstance(n, ast.Compare) and isinstance(n.left, ast.Constant) and isinstance(n.left.value, str) \
                    and any(isinstance(o, (ast.In, ast.NotIn)) for o in n.ops):
                out.add(n.left.value)
    return out


def claves_de_edicion(tanda):
    try:
        ed = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return set()
    ks = set()
    for k, v in ed.items():
        if isinstance(v, dict) and (k == "_default" or not k.startswith("_")):
            ks |= set(v)
    return ks


def verificar(label, argv, tanda, folder, spec):
    """→ (ok, lineas, lecturas_rel)."""
    pz = tanda / folder
    out = Path(tempfile.gettempdir()) / f"cache_etapa_rastro_{os.getpid()}_{label}.json"
    cmd = [str(argv[0]), str(Path(__file__).resolve()), "--trazar", str(out), str(argv[1])] + [str(a) for a in argv[2:]]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=CP.ENV, cwd=str(EDIC),
                       stdin=subprocess.DEVNULL)
    try:
        d = json.loads(out.read_text(encoding="utf-8"))
    except Exception as ex:  # noqa: BLE001
        return False, [f"no pude rastrearlo ({type(ex).__name__}: {ex}); salida: {(r.stdout + r.stderr)[-300:]}"], []
    finally:
        try:
            out.unlink()
        except OSError:
            pass
    interp = _res(argv[0])
    prefijos = [_res(sys.prefix), _res(sys.base_prefix), interp.parent.parent if interp.parent.name.lower() == "scripts"
                else interp.parent]
    # La carpeta de cada paquete de terceros que se cargó (Whisper vive fuera de site-packages y abre sus assets).
    redic = _res(EDIC)
    for m in d["modulos"]:
        pm = _res(m)
        if pm.name.lower().startswith("__init__.") and not _bajo(pm, redic) and not _bajo(pm, _res(tanda)):
            prefijos.append(pm.parent)
    declarados = {_res(a) for a in argv if (os.sep in str(a) or "/" in str(a))}
    declarados |= {_res(pz / x) for x in spec["archivos"]}
    declarados |= {_res(EDIC / x) for x in CP.LECTURAS_SIN_EFECTO}
    if spec["claves"] or spec.get("guion"):
        declarados.add(_res(tanda / "_edicion.json"))
    if spec.get("guion"):
        try:
            ed = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8"))
            vista = dict(ed.get("_default") or {})
            vista.update(ed.get(folder) or {})
            g = vista.get("guion")
            if g:
                declarados.add(_res(Path(g) if Path(g).is_absolute() else EDIC / g))
        except Exception:  # noqa: BLE001
            pass
    malas, lect = [], set()
    rpz = _res(tanda)
    for ruta, modo in d["open"]:
        p = _res(ruta)
        if p == _res(out) or _ruido(p, prefijos, rpz):
            continue
        lect.add(p)
        if p not in declarados:
            malas.append(f"abre SIN DECLARAR: {p}  [{modo}]")
    for ruta in d["listdir"]:
        p = _res(ruta)
        if not _ruido(p, prefijos, rpz) and p not in declarados:
            malas.append(f"lista una carpeta (no se puede declarar): {p}")
    for g in d["glob"]:
        if g and not _ruido(_res(g[0]), prefijos, rpz):
            malas.append(f"glob (no se puede declarar): {' '.join(g)}")
    for pa in d["popen"]:
        exe = _ejecutable(pa)
        if exe not in PERMITIDOS:
            malas.append(f"lanza un proceso que no se rastrea: {exe} · {' '.join(pa)[:160]}")
    mods_repo = set()
    redic = _res(EDIC)
    for m in d["modulos"]:
        p = _res(m)
        # (torch.classes/torch.ops traen `__file__` falso, «_classes.py»: lo que no es un archivo no es código del repo)
        if p.is_file() and _bajo(p, redic) and p != _res(Path(__file__)):
            mods_repo.add(p.relative_to(redic).as_posix())
    sobran = sorted(mods_repo - set(spec["modulos"]))
    for m in sobran:
        malas.append(f"carga un módulo del repo que no está en `modulos`: {m}")
    faltan = [m for m in spec["modulos"] if not (EDIC / m).is_file()]
    for m in faltan:
        malas.append(f"`modulos` nombra un archivo que no existe: {m}")
    if spec["claves"]:
        ks = (claves_nombradas([EDIC / m for m in spec["modulos"]]) & claves_de_edicion(tanda)) - set(spec["claves"])
        ks -= set(spec.get("claves_no_edicion", ()))
        for k in sorted(ks):
            malas.append(f"el código nombra «{k}», que es una clave de _edicion.json, y no está en `claves` "
                         f"(declararla, o en `claves_no_edicion` si es otra cosa)")
    rel = []
    for p in sorted(lect):
        try:
            rel.append(p.relative_to(_res(pz)).as_posix())
        except ValueError:
            try:
                rel.append("EDIC:" + p.relative_to(_res(EDIC)).as_posix())
            except ValueError:
                rel.append(str(p))
    info = [f"rc {d['rc']} · {time.time() - t0:.1f} s · lee: {', '.join(rel) or '(sólo el video)'} · "
            f"módulos del repo: {len(mods_repo)} · procesos: {len(d['popen'])}"]
    return not malas, info + [f"!! {x}" for x in malas], rel


def main(a):
    if len(a) < 2 or a[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    tanda = Path(a[0])
    if not tanda.is_absolute():
        for base in (Path.cwd(), EDIC, Path.home() / "Downloads"):
            if (base / a[0]).is_dir():
                tanda = (base / a[0]).resolve()
                break
    folder = a[1]
    ent = tanda / folder / "edit" / "av_nosubs.mp4"
    if not ent.exists():
        print(f"!! no existe {ent}: hace falta una pieza con la etapa av medible")
        return 2
    solo = set(a[a.index("--solo") + 1].split(",")) if "--solo" in a else None
    guardar = "--guardar" in a
    inv = invocaciones(tanda, folder, ent)
    res = {}
    print(f"== verificación del reuso por control · {tanda.name}/{folder}")
    for label, spec in CP.CACHE_CONTROLES.items():
        if solo and label not in solo:
            continue
        if not spec["modulos"]:
            print(f"\n-- {label}: ffmpeg puro sobre el video (nada que rastrear) — OK")
            continue
        if label not in inv:
            print(f"\n-- {label}: !! sin invocación conocida en este verificador — FALLA")
            res[label] = None
            continue
        ok, lineas, rel = verificar(label, inv[label], tanda, folder, spec)
        print(f"\n-- {label}: {'OK' if ok else 'FALLA'}")
        for l in lineas:
            print(f"   {l}")
        res[label] = ({m: CP._huella_archivo(EDIC / m) for m in spec["modulos"]}, rel) if ok else None
    malos = [k for k, v in res.items() if v is None]
    if not guardar:
        print(f"\n{'OK' if not malos else '!! FALLA: ' + ', '.join(malos)} — sin --guardar no se escribe nada")
        return 1 if malos else 0
    try:
        doc = json.loads(CP.VERIFICADO.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        doc = {}
    doc["_que"] = ("sha1 del código de cada control que la etapa av REUSA (cierre_pieza.CACHE_CONTROLES), verificado con "
                   "cache_etapa_verificar.py. Si el sha1 actual no coincide, ese control corre fresco.")
    ctr, ras = doc.setdefault("controles", {}), doc.setdefault("_rastreo", {})
    for k, v in res.items():
        if v is None:
            ctr.pop(k, None)
            ras.pop(k, None)
        else:
            ctr[k] = v[0]
            ras[k] = {"pieza": f"{tanda.name}/{folder}", "cuando": time.strftime("%Y-%m-%d %H:%M:%S"), "lee": v[1]}
    CP.VERIFICADO.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"\nescrito {CP.VERIFICADO} · fijados: {', '.join(k for k, v in res.items() if v) or 'ninguno'}"
          + (f" · QUITADOS (no se reusan): {', '.join(malos)}" if malos else ""))
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
