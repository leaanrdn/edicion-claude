# -*- coding: utf-8 -*-
"""voz_escondida.py — CONTROL FINAL (v2, 08-10): ¿hay un INTENTO REPETIDO en la voz del ENTREGABLE?

    python scripts/verificar/voz_escondida.py <PROYECTO> <adN> [--video X] [--timeline T.json] [--guion G.md --n N] [--json]
    python scripts/verificar/voz_escondida.py <PROYECTO> <adN> --visto 37.3-39.9 "motivo"     # SÓLO el coordinador

⛔ POR QUÉ (08-10, R4-MADRE ad2): 3 intentos de «y a los 3 meses te preguntan…» entregados con todo en verde; Whisper
escribió uno y estiró «preguntan»/«qué» sobre los otros dos. coherencia.py compara TEXTO de Whisper contra el guión: no lo ve.

v2 (pedido de Leandro «¿es preciso y sin fallas?»): la v1 sólo miraba lo que el timeline marcaba como sospecha y daba «no
aplica» (rc 2, mudo) sin timeline. v2 mira SIEMPRE TODA la voz del ENTREGABLE (lo que oye el público: cruza costuras de
tomas, no depende del timeline ni de los clips): la voz partida en pedacitos por energía, cada uno transcripto AISLADO
(`comun/voz_pedacitos.py`), y 4 detectores (`comun/voz_intentos.py`: cadena de arranques, n-grama repetido dentro del
pedacito, pedacito PEGADO partido en valles, conteo contra el guión) con veto del guión (lo que el guión repite a propósito
no cuenta) y filtro de ruido/alucinación (respiración, golpes: aviso, nunca rojo).
SALIDA: rc 0 «voz_escondida OK …» · rc 1 «⚠ VOZ ESCONDIDA …» con los intentos (s del entregable y del CLIP) y el comando
`quitar_tramo.py … --reemplazar` · rc 1 «NO VERIFICADO: <motivo>» si no se pudo medir (el coordinador lo marca `--visto`
tras oír la pieza) — **nunca rc 2 mudo**. Pieza con `"sin_voz": true` en `_edicion.json` → rc 0 «no aplica — pieza sin voz».
Con `timeline.json` cada intento se traduce a toma + tiempo del clip. El guión sale de `_edicion.json` (`guion`, `n`) o de
`--guion/--n`; sin guión se avisa y se mide igual (Whisper + repeticiones).
`--visto T0-T1 "motivo"` (SÓLO el coordinador, después de oír el tramo): `<pieza>/edit/_voz_escondida_vistos.json`;
la firma es la energía del entregable en esa ventana: si el audio cambia, vuelve a marcar.
"""
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
for _p in (str(AQUI), str(EDIC), str(EDIC / "scripts" / "comun")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

DL = Path.home() / "Downloads"


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def resolver(a):
    p = Path(a)
    if p.exists():
        return p.resolve()
    return next((q for q in (DL / a, DL / "FOUNDER" / a, _dlx(a)) if q.exists()), None)


def a_clip(take, o):
    """tiempo de SALIDA → tiempo del CLIP crudo (suma los `removed` anteriores)."""
    t = o - take["out0"]
    for a, b in sorted(take.get("removed", [])):
        if t >= a:
            t += b - a
    return t


def energia_entregable(video):
    import voz_pedacitos as VP
    a = VP.audio(video)
    db = VP.energia_db(a)
    return db, VP.umbral(db), VP.VENT


def firma(db, t0, t1, vent):
    seg = db[int(t0 / vent):int(t1 / vent) + 1]
    return hashlib.md5(np.round(seg / 6).astype(np.int8).tobytes()).hexdigest()[:10]


def _cfg(proy, ad):
    try:
        cfg = json.loads((proy / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}
    d = dict(cfg.get("_default", {}))
    d.update(cfg.get(ad, {}))
    return d


def _sin_voz(proy, ad):
    """12-11: UNA condición = scripts/comun/tipo_pieza.sin_voz (la misma de editar.py y el cierre)."""
    try:
        from scripts.comun.tipo_pieza import sin_voz
        return sin_voz(json.loads((proy / "_edicion.json").read_text(encoding="utf-8")), ad)
    except Exception:  # noqa: BLE001
        return bool(_cfg(proy, ad).get("sin_voz"))


# (09-10) Pieza PEGADA = hook propio + CUERPO ya editado (FOUNDER R2-LEJO: `<ad>/_pegado/`, lo arma `pegar_hook_solovoz.py`).
# El guión de la pieza (`_edicion.json` guion/n) cubre SÓLO el hook; el del cuerpo vive aparte. Registro del cuerpo:
#   `_edicion.json` → "cuerpo": ruta del mp4 pegado (default de pegar_hook_solovoz: <proy>/../ALEJO-EDIT/CUERPO-CTA-ALEJO-split.mp4)
#                     "cuerpo_guion": {"md": "guiones/…md", "n": 1, "sin": ["HOOK"]}  (etiquetas a omitir, p. ej. el hook de ese md)
CUERPOS_CONOCIDOS = {
    "CUERPO-CTA-ALEJO-split": {"md": "guiones/FOUNDER-ALEJO/founder-alejo-7.md", "n": 1, "sin": ["HOOK"]},
}


def _bloques(md_rel, n, sin=()):
    import subs_vs_guion as SVG
    gp = Path(md_rel) if Path(md_rel).is_absolute() else EDIC / md_rel
    bl, _ = SVG.bloques_md(gp.read_text(encoding="utf-8"), int(n))
    omitir = {x.upper() for x in sin}
    return [v for k, v in (bl or {}).items() if k.upper() not in omitir]


def info_pegado(proy, ad):
    """None si la pieza NO es pegada; si lo es: {"cuerpo": Path, "textos": [..] | None, "motivo": str}."""
    try:
        if not (proy / ad / "_pegado").is_dir():
            return None
        c = _cfg(proy, ad)
        cp = Path(c["cuerpo"]) if c.get("cuerpo") else proy.parent / "ALEJO-EDIT" / "CUERPO-CTA-ALEJO-split.mp4"
        spec = c.get("cuerpo_guion") or CUERPOS_CONOCIDOS.get(cp.stem)
        if not spec:
            return {"cuerpo": cp, "textos": None, "motivo": "cuerpo no registrado: falta `cuerpo_guion` en _edicion.json"}
        t = _bloques(spec["md"], spec["n"], spec.get("sin", ()))
        if not t:
            return {"cuerpo": cp, "textos": None, "motivo": f"sin bloques en {spec['md']} n={spec['n']}"}
        return {"cuerpo": cp, "textos": t, "motivo": ""}
    except Exception as ex:  # noqa: BLE001  (fallback: se comporta como antes)
        return {"cuerpo": Path("?"), "textos": None, "motivo": type(ex).__name__}


def texto_guion(proy, ad, guion=None, n=None):
    """lista de textos de los bloques del guión de la pieza (para el veto y el vocabulario), o None.
    Pieza PEGADA (hook + cuerpo): se le suma el guión del cuerpo pegado, si se encuentra."""
    try:
        import subs_vs_guion as SVG
        c = _cfg(proy, ad)
        g = guion or c.get("guion")
        if not g:
            return None
        gp = Path(g) if Path(g).is_absolute() else EDIC / g
        n = n or c.get("n") or int(re.search(r"\d+", ad).group())
        bl, _ = SVG.bloques_md(gp.read_text(encoding="utf-8"), int(n))
        out = list(bl.values()) if bl else None
        if out and guion is None:
            ip = info_pegado(proy, ad)
            if ip and ip["textos"]:
                out = out + ip["textos"]
        return out
    except Exception:  # noqa: BLE001
        return None


def vocab_guion(proy, ad):
    t = texto_guion(proy, ad)
    if not t:
        return None
    import voz_pedacitos as VP
    return VP.vocabulario(t)


def _take_de(tl, t):
    for k in tl["takes"]:
        if k["out0"] - 0.02 <= t <= k["out1"] + 0.02:
            return k
    return None


def _traduccion(tl, a0, a1):
    """líneas con toma y tiempos del CLIP para sacar [a0,a1] (s del entregable)."""
    if not tl:
        return []
    ka, kb = _take_de(tl, a0), _take_de(tl, a1)
    if ka is None or kb is None:
        return []
    if ka["i"] == kb["i"]:
        return [(ka, round(a_clip(ka, a0), 2), round(a_clip(ka, a1), 2))]
    return [(ka, round(a_clip(ka, a0), 2), round(a_clip(ka, ka["out1"] - 0.02), 2)),
            (kb, round(a_clip(kb, kb["out0"] + 0.02), 2), round(a_clip(kb, a1), 2))]


def revisar(proy, ad, video=None, timeline=None, vistos=True, m=None, guion=None, n=None):
    """→ (rc, líneas, info)."""
    t_ini = time.time()
    e = proy / ad / "edit"
    if _sin_voz(proy, ad):
        return 0, ["OK — voz_escondida: no aplica — pieza sin voz (`sin_voz` en _edicion.json o guión «MUDO»/«(sin voz»)"], {"sin_voz": True}
    if video is None:
        sys.path.insert(0, str(AQUI))
        from _ruta import entregable_proy
        video = entregable_proy(proy, ad)
    video = Path(video)
    if not video.exists() or video.stat().st_size < 2000:
        return 1, [f"voz_escondida ROJO — NO VERIFICADO: no existe el entregable {video} (o es un stub de < 2 kB): entregar primero la pieza"], {}
    tlp = Path(timeline) if timeline else None
    if tlp is None and (video.parent / "timeline.json").exists():
        tlp = video.parent / "timeline.json"
    if tlp is None:
        tlp = e / "timeline.json"
    tl = None
    if tlp.exists():
        try:
            tl = json.loads(tlp.read_text(encoding="utf-8"))
            if not tl.get("takes") or not all("file" in t and "out0" in t for t in tl["takes"]):
                tl = None
        except Exception:  # noqa: BLE001
            tl = None
    import voz_intentos as VI
    import voz_pedacitos as VP
    textos = texto_guion(proy, ad, guion, n)
    vj = e / "_voz_escondida_vistos.json"
    vis = json.loads(vj.read_text(encoding="utf-8")) if (vistos and vj.exists()) else []
    try:
        db, umb, vent = energia_entregable(video)
        if not len(db) or float(db.max()) < -55:
            vt = next((y for y in vis if y.get("todo") and y.get("firma") == firma(db, 0, len(db) * vent, vent)), None)
            if vt:
                return 0, [f"OK — voz_escondida: VISTO por el coordinador (pieza entera, sin audio medible) — {vt['motivo']} (firma ok)"], {"visto_total": True}
            return 1, [f"voz_escondida ROJO — NO VERIFICADO: el entregable {video.name} no trae audio medible (sin voz: `sin_voz: true` en "
                       f"_edicion.json; con voz: oírla y `--visto todo \"motivo\"`)"], {}
        r = VI.detectar([{"src": video}], textos, m=m)
    except Exception as ex:  # noqa: BLE001
        return 1, [f"voz_escondida ROJO — NO VERIFICADO: no se pudo medir la voz ({type(ex).__name__}: {str(ex)[:120]}): "
                   f"oír la pieza y marcar `--visto todo \"motivo\"` (o reintentar)"], {}
    lineas, hall, vistos_n = [], [], 0
    for x in r["intentos"]:
        a0, a1 = x["sacar"]
        v = next((y for y in vis if y["t0"] <= a1 and a0 <= y["t1"] and y.get("firma") == firma(db, y["t0"], y["t1"], vent)), None)
        if v:
            vistos_n += 1
            lineas.append(f"VISTO: {a0:.2f}-{a1:.2f} s ({x['via']}) — {v['motivo']} (firma ok)")
            continue
        hall.append(x)
    for x in hall:
        a0, a1 = x["sacar"]
        lineas.append(f"!! ⚠ VOZ ESCONDIDA — INTENTO REPETIDO [{x['via']}]: sacar {a0:.2f}-{a1:.2f} s del entregable")
        for a, b, txt in x["intentos"]:
            lineas.append(f"   intento fallido {a:6.2f}-{b:6.2f} s: «{txt}»")
        if x.get("queda"):
            q = x["queda"]
            lineas.append(f"   QUEDA (el último) {q[0]:6.2f}-{q[1]:6.2f} s: «{q[2]}»")
        tr = _traduccion(tl, a0, a1)
        if tr:
            for take, c0, c1 in tr:
                if c1 > c0:
                    lineas.append(f"   toma {take['m']} ({take['file']}) = {c0:.2f}-{c1:.2f} s del CLIP · corregir: python scripts/componer/quitar_tramo.py "
                                  f"{proy.name} {ad} {take['m']} {c0:.2f} {c1:.2f} --reemplazar")
        else:
            lineas.append("   (sin timeline: ubicar la toma por el tiempo del entregable y usar quitar_tramo.py)")
        if x.get("aprox"):
            lineas.append("   (ventana APROXIMADA por conteo: oír el tramo antes de cortar)")
    seg = time.time() - t_ini
    _ip = info_pegado(proy, ad) if guion is None else None
    _pg = " (hook + cuerpo pegado)" if textos and _ip and _ip["textos"] else ""
    nota = (f"guión {'sí' + _pg if textos else 'NO (medido sólo con Whisper + repeticiones)'} · cadencia "
            f"{(str(round(r['cad'], 1)) + ' fon/s') if r['cad'] else 'n/d'} · {r['n_vivos']} pedacitos de voz"
            + (f" · {r['n_ruido']} de ruido/alucinación ignorados (aviso)" if r["n_ruido"] else "")
            + (f" · {len(r['avisos'])} aviso(s)" if r["avisos"] else "") + (f" · {vistos_n} visto(s)" if vistos_n else "")
            + (f" · límite: {len(r['cortos'])} palabrita(s) suelta(s) sin juzgar (`--detalle`)" if r.get("cortos") else "") + f" · {seg:.1f} s")
    ip = info_pegado(proy, ad) if guion is None else None
    avs = list(r["avisos"])
    if ip and not ip["textos"]:
        # pieza pegada cuyo cuerpo no tiene guión: aviso con NOMBRE, no el «¿guión equivocado?» genérico
        avs = [x for x in avs if not x.startswith("el guión no coincide con el audio")]
        avs.insert(0, f"cuerpo pegado {ip['cuerpo']} sin guión ({ip['motivo']}): medido sólo con Whisper (el guión cubre el hook)")
    for av in avs[:2]:
        lineas.append(f"   aviso: {av}")
    if r.get("cortos") and "--detalle" in sys.argv:
        lineas.append("   LÍMITE (no se puede juzgar sin falsas alarmas): palabritas sueltas de 0,2-0,9 s antes de una frase que no suena como su arranque "
                      "(resto de intento recortado, o una palabra legítima): " + " · ".join(f"{t:.1f}s «{x}»" for _, t, x in r["cortos"][:12]))
    if r["n_vivos"] == 0:
        vt = next((y for y in vis if y.get("todo") and y.get("firma") == firma(db, 0, len(db) * vent, vent)), None)
        if vt:
            lineas.append(f"OK — voz_escondida: VISTO por el coordinador (pieza entera) — {vt['motivo']} (firma ok)")
            return 0, lineas, {"visto_total": True}
        lineas.append(f"voz_escondida ROJO — NO VERIFICADO: no se detectó voz en {video.name} — {nota}  (si la pieza no lleva voz: `sin_voz: true` en "
                      f"_edicion.json; si la lleva: oírla y `--visto todo \"motivo\"`)")
        return 1, lineas, {"seg": seg}
    if hall:
        lineas.append(f"voz_escondida ROJO: {len(hall)} intento(s) repetido(s) escondido(s) — {nota}")
        return 1, lineas, {"hallazgos": len(hall), "seg": seg}
    lineas.append(f"OK — voz_escondida: 0 intentos repetidos — {nota}")
    return 0, lineas, {"intentos": 0, "seg": seg, "n_vivos": r["n_vivos"], "n_ruido": r["n_ruido"], "avisos": len(r["avisos"])}


def main(a):
    if len(a) < 2 or a[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    proy = resolver(a[0])
    if proy is None:
        print(f"voz_escondida ROJO — NO VERIFICADO: no encontré el proyecto `{a[0]}`")
        return 1
    ad = a[1]

    def val(f):
        return a[a.index(f) + 1] if f in a else None
    video, tl = val("--video"), val("--timeline")
    if "--visto" in a:
        i = a.index("--visto")
        todo = a[i + 1] == "todo"          # pieza entera (caso «NO VERIFICADO»)
        vid = Path(video) if video else __import__("_ruta").entregable_proy(proy, ad)
        db, _, vent = energia_entregable(vid)
        t0, t1 = (0.0, len(db) * vent) if todo else [float(x) for x in a[i + 1].split("-")]
        vj = proy / ad / "edit" / "_voz_escondida_vistos.json"
        vj.parent.mkdir(parents=True, exist_ok=True)       # piezas no founder (R74 h1-REHOOK) no tienen carpeta edit/
        lst = json.loads(vj.read_text(encoding="utf-8")) if vj.exists() else []
        lst.append({"t0": t0, "t1": t1, "motivo": a[i + 2], "firma": firma(db, t0, t1, vent), **({"todo": True} if todo else {})})
        vj.write_text(json.dumps(lst, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"VISTO anotado en {vj}: {t0}-{t1} · {a[i + 2]} · firma {lst[-1]['firma']}")
        return 0
    try:
        rc, lineas, info = revisar(proy, ad, video, tl, guion=val("--guion"), n=val("--n"))
    finally:
        try:
            from scripts.comun import gpu_lock
            gpu_lock.soltar_whisper()
        except Exception:  # noqa: BLE001
            pass
    for l in lineas:
        print(l)
    if "--json" in a:
        print(json.dumps({"rc": rc, **info}, ensure_ascii=False))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
