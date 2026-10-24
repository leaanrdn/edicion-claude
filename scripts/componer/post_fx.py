# -*- coding: utf-8 -*-
"""post_fx.py — los pasos que se hacían A MANO después de `fx` (insert_recuadro, insert_oido, tono de tinnitus) pasan a ser una
DECLARACIÓN en `_edicion.json[adN].post_fx` que `editar.py` repite solo dentro del paso `fx` (24-10, § G del MAPA-PASOS-FUERA-DE-RUTA).

    python scripts/componer/post_fx.py <T> <adN> --plan                      qué correría (nada se ejecuta)
    python scripts/componer/post_fx.py <T> <adN> --aplicar [--out <mp4>]     lo corre (lo llama editar.py en `fx`, tras sonido_broll)
    python scripts/componer/post_fx.py <T> <adN> --agregar insert_recuadro --imagen X --desde 0 --hasta 1.4 [--ancho-pct 38] [--y auto|N|arriba|abajo] [--fade S] [--in S] [--con-borde]
    python scripts/componer/post_fx.py <T> <adN> --agregar insert_oido [--imagen X --desde a --hasta b ...]   (sin parámetros = lee edit/_insert_oido.json)
    python scripts/componer/post_fx.py <T> <adN> --agregar tinnitus --t0 2.36 --t1 3.2 [--db 18]
    python scripts/componer/post_fx.py <T> <adN> --agregar <paso> --set clave=valor [--set …]   (cualquier paso del registro)
    python scripts/componer/post_fx.py <T> <adN> --quitar N | --limpiar      (N = número del --plan)

QUÉ HACE `--aplicar`: toma el entregable que acaba de dejar `fx`, lo copia a UNA base de nombre fijo (`<pieza>/edit/_pre_post.mp4`),
encadena los pasos por TEMPORALES llamando a los scripts de siempre (no se reescribió ninguno) y reemplaza el entregable de un solo
movimiento (`os.replace`). Si un paso falla el entregable NO se toca.
NEUTRO: sin la clave `post_fx` (o vacía) no hace nada y no escribe nada. IDEMPOTENTE: `edit/_post_fx.json` guarda el sello
[tamaño, mtime_ns] del entregable que dejó; si el de hoy lo lleva ya es base+pasos → se parte de `_pre_post.mp4` (correrlo 2 veces
da lo mismo, nunca bases apiladas); si no lo lleva (lo rehizo `fx`) es una base nueva y se copia.

⛔ LAS DECISIONES NO ESTÁN ACÁ (Leandro 24-10): la lista de pasos válidos, su ORDEN FIJO (recuadros → oído → tono: el tono último
porque su sello `salida` depende del mp4 final), cómo se llama el script de cada uno y qué parámetros lleva viven en
`scripts/comun/decisiones/post_fx.json` (con su fuente). SUMAR UN PASO = una entrada nueva ahí (modo `cmd`, `json_pisado` o `inplace`
+ lista de `args`); este archivo y el gate `presencia_capas` no se tocan. Modos:
  cmd          script con flags: `args` = lista (posicional | {"flag","param","tipo":num|bool|imagen|y,"default","requerido","opcional"} | {"flag","valor":"@src"})
  json_pisado  script que lee un json de la pieza; el paso pisa algunas claves en un json TEMPORAL (nunca se escribe sobre el actual)
  inplace      script que modifica el mp4 en el sitio (se le pasa una copia); `sello_sonido` = json con el sello del mp4 final
Fichas de los pasos (parámetros en el dict del paso): ver `pasos` del json. Ej.:
  {"paso":"insert_recuadro","imagen":"ruta","desde":0,"hasta":1.4,"ancho_pct":38,"y":"auto"}  ·  {"paso":"insert_oido"}  ·  {"paso":"tinnitus","t0":2.36,"t1":3.2,"db":18}

DISEÑO HACIA `post_build` (R1, NO implementado): una FASE es un bloque del json (`clave_edicion_json`, `base`, `sidecar`, `orden`, `pasos`)
y `aplicar(..., destino=<mp4 a pisar>)`; byn / zoom_tramos / desenfoque_tramo / texto_detras entrarían como una fase `post_build` con
`base: _pre_build.mp4` y destino `edit/av_nosubs.mp4` (ver el informe). Cada corrida parte SIEMPRE de la base limpia: no hay «fantasma».
Exit: 0 ok/neutro · 2 declaración inválida o falta algo · 1 un paso falló (entregable intacto).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
try:
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # noqa: BLE001
    def kwargs_sin_ventana(detach=False):
        return {}
import edicion_json as EJ  # noqa: E402

PY = "C:/Program Files/Python312/python.exe"       # el del PATH no siempre tiene PIL/cv2/numpy (IMPREVISTOS 19-10)
PY = PY if Path(PY).exists() else sys.executable
DECISIONES = EDIC / "scripts" / "comun" / "decisiones" / "post_fx.json"


def decisiones():
    return json.loads(DECISIONES.read_text(encoding="utf-8"))


def fase(nombre="post_fx"):
    d = decisiones()
    if nombre not in d:
        raise KeyError(f"fase «{nombre}» no está en {DECISIONES.name}")
    return d[nombre]


# ─────────────────────────────────────────────────────────────────── utilidades
def _tanda_dir(t):
    p = Path(t)
    if p.is_dir():
        return p.resolve()
    for c in (DL / t, DL / "FOUNDER" / t):
        if c.is_dir():
            return c
    import tanda_nombre as TN
    return TN.dl_o(t, True)


def _imagen(s):
    p = Path(str(s))
    for c in ([p] if p.is_absolute() else [DL / s, EDIC / s, EDIC / str(s).replace("EdicionClaude/", "", 1)]):
        if c.exists():
            return c
    return None


def _sello(p):
    st = Path(p).stat()
    return [st.st_size, st.st_mtime_ns]


def _num(x, nombre):
    try:
        return float(x)
    except (TypeError, ValueError):
        raise ValueError(f"«{nombre}» tiene que ser un número (vino {x!r})")


def _spec(F, p):
    if not isinstance(p, dict) or p.get("paso") not in F["pasos"]:
        raise ValueError(f"«paso» tiene que ser uno de {', '.join(F['orden'])} (vino {p!r})")
    return F["pasos"][p["paso"]]


# ─────────────────────────────────────────────────────────────────── ventana / identidad / validar
def ventana_de(p, spec, edit):
    """(t0, t1) del paso según el registro; si no la trae, la del json de la pieza (`ventana_fallback_json`)."""
    ks = spec.get("ventana") or []
    if len(ks) == 2 and all(k in p for k in ks):
        return float(p[ks[0]]), float(p[ks[1]])
    fb = spec.get("ventana_fallback_json")
    if fb:
        j = Path(edit).parent / fb
        if j.exists():
            c = json.loads(j.read_text(encoding="utf-8"))
            if all(k in c for k in ks):
                return float(c[ks[0]]), float(c[ks[1]])
    return None


def _clave_paso(p, F):
    return (p["paso"], *[float(p[k]) for k in F["pasos"][p["paso"]].get("identidad", []) if k in p])


def _items_param(spec):
    return [a for a in spec.get("args", []) if isinstance(a, dict) and a.get("param")]


def validar(F, pasos, cx=None):
    if not isinstance(pasos, list):
        raise ValueError(f"«{F['clave_edicion_json']}» tiene que ser una lista")
    for i, p in enumerate(pasos, 1):
        try:
            spec = _spec(F, p)
            for a in _items_param(spec):
                k = a["param"]
                if a.get("requerido") and k not in p:
                    raise ValueError(f"falta «{k}»")
                if k in p and a.get("tipo") == "num":
                    _num(p[k], k)
                if k in p and a.get("tipo") == "imagen" and _imagen(p[k]) is None:
                    raise ValueError(f"no encuentro la imagen/clip {p[k]}")
                if k in p and a.get("tipo") == "y" and not (isinstance(p[k], (int, float)) or p[k] in ("auto", "arriba", "abajo")):
                    raise ValueError(f"«{k}» = auto|arriba|abajo o un número (vino {p[k]!r})")
            if spec["modo"] == "json_pisado" and cx is not None:
                pisa = [k for k in spec.get("requiere_json_o", []) if k in p]
                if len(pisa) < len(spec.get("requiere_json_o", [])) and not (Path(cx["tanda"]) / cx["folder"] / spec["json_base"]).exists():
                    raise ValueError(f"sin {spec['json_base']} hacen falta {', '.join(spec['requiere_json_o'])}")
            v = spec.get("ventana")
            if v and all(k in p for k in v) and float(p[v[1]]) <= float(p[v[0]]):
                raise ValueError(f"{v[1]} tiene que ser > {v[0]}")
        except ValueError as e:
            raise ValueError(f"paso {i} ({p.get('paso') if isinstance(p, dict) else p!r}): {e}")


def _ordenar(F, pasos):
    return [p for _i, p in sorted(enumerate(pasos), key=lambda t: (F["orden"].index(t[1]["paso"]), t[0]))]


def _desc(F, p, edit=None):
    spec = F["pasos"][p["paso"]]
    w = ventana_de(p, spec, edit) if edit is not None else None
    extra = ", ".join(f"{k}={Path(str(p[k])).name if k == 'imagen' else p[k]}" for k in p if k not in ("paso", *(spec.get("ventana") or [])))
    return f"{p['paso']}" + (f" {w[0]:g}-{w[1]:g} s" if w else "") + (f" · {extra}" if extra else "")


# ─────────────────────────────────────────────────────────────────── adaptadores (registro → comando)
def _tok(v, cx, src, dst, jpath=None):
    r = (str(v).replace("@src", str(src)).replace("@dst", str(dst)).replace("@tanda", str(cx["tanda"]))
         .replace("@folder", cx["folder"]).replace("@pieza_dir", str(Path(cx["tanda"]) / cx["folder"]))
         .replace("@edit", str(cx["edit"])).replace("{k}", str(cx["k"])))
    return r.replace("@json", str(jpath)) if jpath else r


def armar_args(spec, p, cx, src, dst, jpath=None):
    out = []
    for a in spec["args"]:
        if isinstance(a, str):
            out.append(_tok(a, cx, src, dst, jpath))
            continue
        if "valor" in a:
            out += [a["flag"], _tok(a["valor"], cx, src, dst, jpath)]
            continue
        k, t = a["param"], a.get("tipo", "texto")
        v = p.get(k, a.get("default"))
        if v is None or (a.get("opcional") and not p.get(k)):
            continue
        if t == "bool":
            if v:
                out.append(a["flag"])
            continue
        if t == "y":
            out += [a["si_numero"], str(int(v))] if isinstance(v, (int, float)) else [a["si_texto"], str(v)]
            continue
        val = str(_imagen(v)) if t == "imagen" else (f"{float(v)}" if t == "num" else str(v))
        out += ([a["flag"], val] if a.get("flag") else [val])
    return out


def _json_pisado(spec, p, cx):
    base = Path(cx["tanda"]) / cx["folder"] / spec["json_base"]
    pisa = {k: v for k, v in p.items() if k in spec["pisa"]}
    if not pisa:
        return base
    cfg = json.loads(base.read_text(encoding="utf-8")) if base.exists() else {}
    cfg.update(pisa)
    tmp = cx["edit"] / "_post_fx_json.json"
    tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    return tmp


# ─────────────────────────────────────────────────────────────────── aplicar
def _correr(argv, que):
    r = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", **kwargs_sin_ventana())
    if r.returncode:
        print(f"   !! post_fx: «{que}» falló (rc {r.returncode}); el entregable NO se tocó")
        print("      " + "\n      ".join((r.stdout + r.stderr).strip().splitlines()[-12:]))
    return r.returncode


def _entregable(tanda, folder):
    sys.path.insert(0, str(EDIC))
    import editar
    return editar.entregable(tanda, folder, editar.Cfg(tanda))[0]


def _leer_pasos(tanda, folder, F):
    ed = Path(tanda) / "_edicion.json"
    if not ed.exists():
        return []
    try:
        E = json.loads(ed.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        raise ValueError(f"_edicion.json no se pudo leer ({e})")
    ent = E.get(folder)
    return (ent.get(F["clave_edicion_json"]) if isinstance(ent, dict) else None) or []


def aplicar(tanda, folder, nombre_fase="post_fx", destino=None, plan=False):
    F = fase(nombre_fase)
    tanda = Path(tanda)
    edit = tanda / folder / "edit"
    pasos = _leer_pasos(tanda, folder, F)
    if not pasos:
        return 0                                          # NEUTRO: sin declaración no pasa nada
    cx = {"tanda": tanda, "folder": folder, "edit": edit, "k": 0}
    try:
        validar(F, pasos, cx)
    except ValueError as e:
        print(f"   !! {folder}: {F['clave_edicion_json']} inválido: {e}")
        return 2
    pasos = _ordenar(F, pasos)
    ent = Path(destino) if destino else _entregable(tanda, folder)
    base, side = edit / F["base"], edit / F["sidecar"]
    ya = False
    if ent.exists() and side.exists() and base.exists():
        try:
            ya = json.loads(side.read_text(encoding="utf-8")).get("salida") == _sello(ent)
        except Exception:  # noqa: BLE001
            ya = False
    print(f"   {F['clave_edicion_json']} ({folder}): {len(pasos)} paso(s) sobre {ent.name} · base {'EXISTENTE (ya tenía los pasos)' if ya else 'NUEVA (copia del entregable)'}")
    for i, p in enumerate(pasos, 1):
        print(f"      {i}. {_desc(F, p, edit)}")
    if plan:
        return 0
    if not ent.exists():
        print(f"   !! {folder}: no existe el entregable {ent} — corré `fx` antes")
        return 2
    sello_antes = _sello(ent)
    sello_json = None
    for p in pasos:                                       # json con el sello del mp4 final (lo busca hook_mas_cuerpo.sfx_propios)
        sello_json = sello_json or F["pasos"][p["paso"]].get("sello_sonido")
    previos = []
    if ya:
        previos = json.loads(side.read_text(encoding="utf-8")).get("sonidos_previos", [])
    elif sello_json and (tanda / folder / sello_json).exists():
        try:
            j0 = json.loads((tanda / folder / sello_json).read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            j0 = {}
        previos = j0.get("sonidos", []) if j0.get("salida") == sello_antes else []
    if not ya:
        tmpb = base.with_name(base.name + ".tmp")
        shutil.copyfile(ent, tmpb)
        os.replace(tmpb, base)
    cur, tmps, sonidos = base, [], []
    try:
        for k, p in enumerate(pasos, 1):
            spec = F["pasos"][p["paso"]]
            dst = edit / f"_post_fx_tmp{k}.mp4"
            tmps.append(dst)
            cx["k"] = k
            que = _desc(F, p, edit)
            script = str(EDIC / spec["script"])
            if spec["modo"] == "cmd":
                rc = _correr([PY, script, *armar_args(spec, p, cx, cur, dst)], que)
            elif spec["modo"] == "json_pisado":
                rc = _correr([PY, script, *armar_args(spec, p, cx, cur, dst, _json_pisado(spec, p, cx))], que)
            elif spec["modo"] == "inplace":
                shutil.copyfile(cur, dst)                 # copyfile (mtime nuevo): el script no confunde este mp4 con una salida suya
                info = tanda / folder / spec["sello_sonido"] if spec.get("sello_sonido") else None
                if info and info.exists():
                    info.unlink()                         # el sello de un paso anterior no vale para este temporal
                rc = _correr([PY, script, *armar_args(spec, p, cx, cur, dst)], que)
                if rc == 0 and info and info.exists():
                    sonidos += json.loads(info.read_text(encoding="utf-8")).get("sonidos", [])
            else:
                print(f"   !! modo «{spec['modo']}» desconocido en {DECISIONES.name}")
                return 2
            if rc:
                return 1
            cur = dst
        try:
            os.replace(cur, ent)                          # atómico, conserva sello (mismo disco)
        except OSError:
            tmpe = ent.with_name(ent.name + ".post_fx.tmp")
            shutil.copy2(cur, tmpe)
            os.replace(tmpe, ent)
        sello = _sello(ent)
        if sonidos and sello_json:
            (tanda / folder / sello_json).write_text(json.dumps({"salida": sello, "sonidos": previos + sonidos, "agregados_x": 1.0},
                                                                ensure_ascii=False, indent=1), encoding="utf-8")
        side.write_text(json.dumps({"salida": sello, "pasos": [_desc(F, p, edit) for p in pasos], "entregable": str(ent),
                                    "sonidos_previos": previos, "fecha": time.strftime("%F %T")}, ensure_ascii=False, indent=1),
                        encoding="utf-8")
        print(f"   OK {F['clave_edicion_json']}: {ent.name} con {len(pasos)} paso(s) · base {base.name}")
        return 0
    finally:
        for t in tmps:
            t.unlink(missing_ok=True)
        (edit / "_post_fx_json.json").unlink(missing_ok=True)


# ─────────────────────────────────────────────────────────────────── declarar
def agregar(tanda, folder, paso, nombre_fase="post_fx"):
    """Suma (o reemplaza el del mismo paso+identidad) UN paso a `[folder].post_fx`. Toca SÓLO esa clave, atómico y con candado."""
    F = fase(nombre_fase)
    cx = {"tanda": Path(tanda), "folder": folder, "edit": Path(tanda) / folder / "edit", "k": 0}
    validar(F, [paso], cx)
    clave = _clave_paso(paso, F)

    def fn(viejo):
        return [p for p in (viejo or []) if _clave_paso(p, F) != clave] + [paso]
    nuevo = EJ.actualizar(tanda, folder, F["clave_edicion_json"], fn)
    print(f"   {folder}.{F['clave_edicion_json']}: {len(nuevo)} paso(s) declarado(s) (se aplican en `fx`; probalo con --plan)")
    return 0


def quitar(tanda, folder, idx, nombre_fase="post_fx"):
    F = fase(nombre_fase)
    ord_ = _ordenar(F, _leer_pasos(Path(tanda), folder, F))
    if not 1 <= idx <= len(ord_):
        print(f"!! {folder}: no hay paso {idx} (hay {len(ord_)})")
        return 2
    kill = _clave_paso(ord_[idx - 1], F)
    EJ.actualizar(tanda, folder, F["clave_edicion_json"], lambda v: ([p for p in (v or []) if _clave_paso(p, F) != kill] or None))
    print(f"   {folder}.{F['clave_edicion_json']}: quitado el paso {idx} ({_desc(F, ord_[idx - 1])})")
    return 0


def _val_cli(v):
    for f in (int, float):
        try:
            return f(v)
        except ValueError:
            pass
    return {"true": True, "false": False}.get(str(v).lower(), v)


def main(argv=None):
    ap = argparse.ArgumentParser(description="pasos post-fx declarados (ver docstring)")
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--fase", default="post_fx")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--plan", action="store_true")
    g.add_argument("--aplicar", action="store_true")
    g.add_argument("--agregar", metavar="PASO")
    g.add_argument("--quitar", type=int)
    g.add_argument("--limpiar", action="store_true")
    ap.add_argument("--out", help="entregable (default: el de editar.entregable)")
    ap.add_argument("--imagen"); ap.add_argument("--desde", type=float); ap.add_argument("--hasta", type=float)
    ap.add_argument("--ancho-pct", type=float); ap.add_argument("--y"); ap.add_argument("--fade", type=float)
    ap.add_argument("--in", dest="in_", type=float); ap.add_argument("--con-borde", action="store_true")
    ap.add_argument("--t0", type=float); ap.add_argument("--t1", type=float); ap.add_argument("--db", type=float)
    ap.add_argument("--set", action="append", default=[], metavar="clave=valor", help="cualquier parámetro de un paso del registro")
    a = ap.parse_args(argv)
    tanda = _tanda_dir(a.tanda)
    try:
        F = fase(a.fase)
        if a.agregar:
            if a.agregar not in F["pasos"]:
                print(f"!! paso «{a.agregar}» no está en el registro ({', '.join(F['orden'])})")
                return 2
            p = {"paso": a.agregar}
            for k, v in (("imagen", a.imagen), ("desde", a.desde), ("hasta", a.hasta), ("ancho_pct", a.ancho_pct),
                         ("fade", a.fade), ("in", a.in_), ("t0", a.t0), ("t1", a.t1), ("db", a.db)):
                if v is not None:
                    p[k] = v
            if a.y is not None:
                p["y"] = int(a.y) if a.y.lstrip("-").isdigit() else a.y
            if a.con_borde:
                p["borde"] = True
            for kv in a.set:
                k, _, v = kv.partition("=")
                p[k.strip()] = _val_cli(v)
            return agregar(tanda, a.pieza, p, a.fase)
        if a.quitar is not None:
            return quitar(tanda, a.pieza, a.quitar, a.fase)
        if a.limpiar:
            EJ.actualizar(tanda, a.pieza, F["clave_edicion_json"], lambda v: None)
            print(f"   {a.pieza}.{F['clave_edicion_json']}: borrado")
            return 0
        if not (a.plan or a.aplicar):
            ap.error("pedí --plan, --aplicar, --agregar, --quitar o --limpiar")
        return aplicar(tanda, a.pieza, a.fase, a.out, plan=a.plan)
    except ValueError as e:
        print(f"!! {a.pieza}: {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
