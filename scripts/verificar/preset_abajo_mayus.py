# -*- coding: utf-8 -*-
"""preset_abajo_mayus.py — GATE: el renglón de ABAJO de un preset de dos renglones va SIEMPRE en MAYÚSCULAS.

    python scripts/verificar/preset_abajo_mayus.py <proy> <pieza> [<pieza> …]      (<proy> relativo a Downloads o absoluto)
    exit 1 si algún preset de DOS_RENGLONES (todos_repiten · keyword_dos_niveles · palabra_fantasma · atributos) tiene su renglón
    de abajo con minúsculas · 2 = la pieza no usa presets.

Leandro 07-10: «Todos los meses / ENVÍO GRATIS» — el de abajo SIEMPRE en mayúsculas (tildes y cifras conservadas; `str.upper()`).
Se mide sobre lo QUEMADO: `edit/_remotion/presets_meta.json` (el elemento más bajo de cada preset; es lo que sale en pantalla) y,
sin él, los `textos` de `job.json["presets"]`. `cifra_cruza_cortes` («MÁS DE 5000 / personas») NO entra: el segundo renglón es un
sustantivo de apoyo, no una keyword (ambigüedad anotada a Leandro 07-10; `--incluir cifra_cruza_cortes` lo mide igual).
Por default `presets_texto.py` y `ugc_dinamico.py` ya lo pasan a mayúsculas; este gate atrapa jobs/metas viejos.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
DOS = ("todos_repiten", "keyword_dos_niveles", "palabra_fantasma", "atributos")


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _j(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def tiene_minuscula(t):
    return any(c.islower() for c in str(t))


_RE_ENVIO = re.compile(r"\benv[ií]o\s+gratis\b", re.I)


def _envio(meta, e):
    """«ENVÍO GRATIS» siempre en MAYÚSCULAS con tilde, en cualquier preset y renglón (Leandro 07-10)."""
    out = []
    for tr in meta or []:
        for x in tr.get("elementos", []):
            for m in _RE_ENVIO.finditer(str(x.get("texto", ""))):
                if m.group(0) != "ENVÍO GRATIS":
                    t0 = tr["palabras"][0][1] if tr.get("palabras") else x.get("t0", 0)
                    out.append((t0, tr.get("preset", "?"), x["texto"], m.group(0)))
    return out


def _props(e, dos):
    """Lo QUEMADO: `_remotion/props.json` renglones (preset · rol · tramo · base). Falso negativo 07-10 (SUSC ad4): presets_meta.json
    tenía otro texto que lo que Remotion quemó («en 6 meses», «envío gratis» en minúsculas). → (n, bad)."""
    pr = _j(e / "_remotion" / "props.json")
    if not pr:
        return 0, [], False
    por = {}
    for r in pr.get("renglones", []):
        if r.get("preset") in dos:
            por.setdefault(r.get("tramo"), []).append(r)
    n, bad = 0, []
    for k, rs in por.items():
        if len(rs) < 2:
            continue
        n += 1
        mal = [r for r in rs if r.get("rol") == "grande" and tiene_minuscula(r["texto"])]
        ab = max(rs, key=lambda r: (r.get("base", 0), r.get("t0", 0)))
        if tiene_minuscula(ab["texto"]) and ab not in mal:
            mal.append(ab)
        if mal:
            bad.append((rs[0]["t0"], rs[0]["preset"], " / ".join(r["texto"] for r in rs), mal[0]["texto"]))
    # ENVÍO GRATIS en cualquier renglón de cualquier preset
    for r in pr.get("renglones", []):
        for m in _RE_ENVIO.finditer(str(r.get("texto", ""))):
            if m.group(0) != "ENVÍO GRATIS":
                bad.append((r["t0"], r.get("preset", "?"), r["texto"], m.group(0)))
    return n, bad, True


def revisar(raiz, extra=()):
    e = Path(raiz) / "edit"
    dos = set(DOS) | set(extra)
    n0, bad0, hay = _props(e, dos)
    if hay:
        return n0, bad0
    bad, n = [], 0
    meta = _j(e / "_remotion" / "presets_meta.json") or _j(e / "presets_meta.json")
    if meta:
        for tr in meta:
            if tr.get("preset") not in dos or tr.get("detras"):
                continue
            els = [x for x in tr.get("elementos", []) if x.get("rol") != "cartel"]
            if len(els) < 2:
                continue
            n += 1
            ab = max(els, key=lambda x: (x.get("base", 0), x.get("t0", 0)))
            t0 = tr["palabras"][0][1] if tr.get("palabras") else ab.get("t0", 0)
            mal = [x for x in els if x.get("rol") == "grande" and tiene_minuscula(x["texto"])]
            if tiene_minuscula(ab["texto"]):
                mal.append(ab)
            if mal:
                bad.append((t0, tr["preset"], " / ".join(x["texto"] for x in els), mal[0]["texto"]))
        # además: el último de `textos` declarado en el job (un par «chico / abajo» que Remotion parte en varios renglones)
        for s in (_j(e / "job.json") or {}).get("presets") or []:
            if s.get("preset") in dos and len(s.get("textos") or []) >= 2 and tiene_minuscula(s["textos"][-1]) \
                    and not any(b[2] == " / ".join(s["textos"]) for b in bad):
                bad.append((0.0, s["preset"], " / ".join(s["textos"]), s["textos"][-1]))
        bad += _envio(meta, e)
        return n, bad
    job = _j(e / "job.json") or {}
    for s in job.get("presets") or []:
        if s.get("preset") in dos and len(s.get("textos") or []) >= 2:
            n += 1
            if tiene_minuscula(s["textos"][-1]):
                bad.append((0.0, s["preset"], " / ".join(s["textos"]), s["textos"][-1]))
    return n, bad


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    extra = ()
    if "--incluir" in sys.argv:
        k = sys.argv.index("--incluir")
        extra = tuple(sys.argv[k + 1].split(","))
        a = [x for x in a if x != sys.argv[k + 1]]
    if len(a) < 2:
        print(__doc__)
        return 2
    proy = Path(a[0]) if Path(a[0]).is_absolute() else _dlx(a[0], True)
    rc, tot = 0, 0
    for p in a[1:]:
        n, bad = revisar(proy / p, extra)
        tot += n
        if not (proy / p / "edit" / "job.json").exists():
            print(f"preset_abajo_mayus {p}: sin job.json")
            rc = max(rc, 2) if rc != 1 else 1
            continue
        print(f"preset_abajo_mayus {proy.name}/{p}: {n} preset(s) de dos renglones · {len(bad)} con el de abajo en minúsculas")
        for t0, pr, txt, ab in bad:
            print(f"   !! {t0:6.2f} s {pr}: «{txt}» → «{ab}» debe ir «{ab.upper()}»")
        if bad:
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
