# -*- coding: utf-8 -*-
"""liberar_tandas.py — `liberar_disco.py --aplicar tandas` (§32, Leandro 24-10): borra de una tanda CERRADA sólo los MEDIOS y deja el texto.

    python scripts/sistema/liberar_disco.py --aplicar tandas --seco [--tanda H50 | --todas]      # lista qué borraría y cuánto libera
    python scripts/sistema/liberar_disco.py --aplicar tandas --tanda H50 --ok-leandro            # borra (UNA tanda por corrida)

Qué es «medio» (extensiones), qué carpetas nunca se tocan y cómo se reconoce una tanda: DATOS en
`scripts/comun/decisiones/liberar_disco.json`. Sin `--ok-leandro` NO borra (muestra lo que haría). Sólo dentro de Downloads, nunca en
`FINAL CLAUDE`/`_PREVIEW`/banco. CONTROL (siempre): se calcula la «huella» de `broll_reuso_founder` (qué clip usó cada proyecto/pieza,
leído de ledgers/json de texto) ANTES, y de nuevo después de cada subcarpeta de la tanda; si cambia, FRENA (rc 3) y dice dónde.
Leandro marca qué tandas tienen feedback (tanda sin feedback no se borra: se lo pregunta el coordinador).
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
sys.path.insert(0, str(RAIZ / "scripts" / "banco"))
from comun import decisiones  # noqa: E402

DL = Path(os.environ.get("LIBERAR_DL") or r"C:\Users\user\Downloads")
GB = 1024 ** 3


def medios(carpeta):
    """-> [(ruta, bytes)] de los medios de la tanda (extensiones del json), sin entrar en carpetas_nunca."""
    ext = {e.lower() for e in decisiones.valor("liberar_disco", "extensiones_medios")}
    nunca = {n.lower() for n in decisiones.valor("liberar_disco", "carpetas_nunca")}
    out = []
    for r, dirs, fs in os.walk(carpeta):
        dirs[:] = [d for d in dirs if d.lower() not in nunca]
        for f in fs:
            if os.path.splitext(f)[1].lower() in ext:
                p = os.path.join(r, f)
                try:
                    out.append((p, os.path.getsize(p)))
                except OSError:
                    pass
    return out


def huella():
    """Huella de broll_reuso_founder: hash de (clip -> usos) + conteos. Si cambia, algo que el gate lee cambió."""
    import broll_reuso_founder as B
    uso = B.reunir()
    filas = sorted((st, tuple(sorted(map(str, v)))) for st, v in uso.items())
    return {"hash": hashlib.sha256(json.dumps(filas, ensure_ascii=False).encode()).hexdigest()[:16], "clips": len(uso),
            "usos": sum(len(v) for v in uso.values()), "exentos": len(B.exentos()), "reusos": len(B.REP)}


def tandas_cerradas():
    pat = re.compile(decisiones.valor("liberar_disco", "patron_tanda"), re.I)
    c = [d for d in DL.iterdir() if d.is_dir() and pat.match(d.name)]
    f = DL / "FOUNDER"
    if f.is_dir():
        c += [d for d in f.iterdir() if d.is_dir() and pat.match(d.name)]
    return sorted(c)


def resolver_tanda(x):
    p = Path(x)
    if p.is_absolute() and p.is_dir():
        c = p
    else:
        sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
        import tanda_nombre as TN
        c = TN.dl_dir(x)
    c = c.resolve()
    if not c.is_dir():
        sys.exit(f"!! no encuentro la tanda «{x}»")
    try:
        c.relative_to(DL.resolve())
    except ValueError:
        sys.exit(f"!! {c} no está dentro de {DL}: no se borra nada fuera de Downloads")
    if c == DL.resolve() or c.name.lower() in {n.lower() for n in decisiones.valor("liberar_disco", "carpetas_nunca")}:
        sys.exit(f"!! {c.name} no es una tanda")
    return c


def seco(carpetas):
    tot = 0
    for c in carpetas:
        m = medios(c)
        s = sum(x for _, x in m)
        tot += s
        print(f"  {c.name:42} {len(m):5} medios  {s / GB:7.2f} GB")
    print(f"TOTAL que liberaría: {tot / GB:.2f} GB en {len(carpetas)} tandas (no se borró nada)")
    return tot


def aplicar(a):
    if "--seco" in a:
        if "--todas" in a:
            seco(tandas_cerradas())
        elif "--tanda" in a:
            seco([resolver_tanda(a[a.index("--tanda") + 1])])
        else:
            sys.exit("!! --seco necesita --tanda <carpeta> o --todas")
        return 0
    if "--tanda" not in a:
        sys.exit("!! falta --tanda <carpeta> (una tanda por corrida)")
    c = resolver_tanda(a[a.index("--tanda") + 1])
    m = medios(c)
    print(f"tanda {c.name}: {len(m)} medios, {sum(s for _, s in m) / GB:.2f} GB")
    if "--ok-leandro" not in a:
        print("sin --ok-leandro: NO se borra (es el OK explícito de Leandro por tanda). Fue un ensayo.")
        return 0
    antes = huella()
    print("control broll_reuso_founder ANTES:", antes)
    por_sub = {}
    for p, s in m:
        rel = Path(p).relative_to(c).parts
        por_sub.setdefault(rel[0] if len(rel) > 1 else ".", []).append((p, s))
    lib = 0
    for sub, items in sorted(por_sub.items()):
        for p, s in items:
            try:
                os.remove(p)
                lib += s
            except OSError as e:
                print(f"   (no pude borrar {p}: {e})")
        ahora = huella()
        if ahora != antes:
            print(f"!! FRENO: tras borrar los medios de «{sub}» la huella de broll_reuso_founder cambió:\n   antes {antes}\n   ahora {ahora}")
            print(f"   liberado hasta acá {lib / GB:.2f} GB. Los medios ya borrados no vuelven (bajar del Drive).")
            return 3
    print("control broll_reuso_founder DESPUÉS: igual (mismos números)")
    print(f"liberado {lib / GB:.2f} GB de {c.name}; queda el texto")
    return 0
