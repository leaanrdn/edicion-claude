# -*- coding: utf-8 -*-
"""test_recurso.py — un recurso pedido por NOMBRE o DESCRIPCIÓN = el del SISTEMA LOCAL (29-11, Leandro).

Copia la forma de test_ficha_cartel.py (chk + fallas + exit 1). Lo que rompía:
  editando con Opus medium, Leandro pidió «subs bold» y salió un estilo inventado; tuvo que aclarar «como el sistema
  local». Nada traducía un nombre/alias/descripción al catálogo (`Downloads/RECURSOS-EDICION.md`,
  `Downloads/CATALOGO-FORMATOS-IA.md`, `scripts/plan/catalogo_plan.json`) y la ficha de la pieza no traía los recursos
  visuales elegidos con su id local (reglas/SUBS-CARTELES-OVERLAYS.md § «Editor Opus medium: todo recurso visual = el
  del SISTEMA LOCAL», 29-11).
Ahora: `scripts/catalogo/recurso.py "<nombre>" [--json]` (función `resolver(texto)`) y la sección «RECURSOS VISUALES DE
ESTA PIEZA» de `ficha_pieza.py` (función `recursos_visuales(T, P, tdir, ecfg, ref, hook)`).

    python scripts/verificar/test_recurso.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
REC = EDIC / "scripts" / "catalogo" / "recurso.py"
FICHA = EDIC / "scripts" / "guion" / "ficha_pieza.py"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


# ---------------------------------------------------------------- 1 · el resolvedor (en memoria)
R = None
if REC.exists():
    sys.path.insert(0, str(REC.parent))
    try:
        import recurso as R  # noqa: E402
    except Exception as ex:  # noqa: BLE001
        print(f"  (recurso.py no carga: {type(ex).__name__}: {ex})")
chk("existe scripts/catalogo/recurso.py con resolver(texto)", R is not None and callable(getattr(R, "resolver", None)))


def res(q):
    try:
        return R.resolver(q)
    except Exception as ex:  # noqa: BLE001
        return {"estado": "EXCEPCION", "error": f"{type(ex).__name__}: {ex}"}


def ids(r):
    return " ".join(r.get("ids") or []) if r else ""


if R is not None:
    for q in ("subs bold", "bold", "kbold", "K-BOLD", "subtítulos k bold como el sistema local"):
        r = res(q)
        chk(f"«{q}» → K-BOLD", r.get("estado") == "OK" and r.get("nombre") == "K-BOLD", f"→ {r.get('estado')} {r.get('nombre')}")
    r = res("subs bold")
    txt = json.dumps(r, ensure_ascii=False)
    chk("«subs bold»: id local (estilo `4` · `5` · `karaoke_caja`)", all(x in ids(r) for x in ("4", "5", "karaoke_caja")), f"→ {ids(r)}")
    chk("«subs bold»: variantes de color del catálogo del plan (KBOLD-ROJO … KBOLD-VERDE)",
        "KBOLD-ROJO" in txt and "KBOLD-VERDE" in txt)
    chk("«subs bold»: CÓMO se aplica con el motor (editar.py --desde subs)", "editar.py" in (r.get("como") or "") and "subs" in (r.get("como") or ""),
        f"→ {(r.get('como') or '')[:120]}")
    chk("«subs bold»: restricciones (sólo 1 renglón · FOUNDER no)",
        re.search(r"1 rengl", " ".join(r.get("restricciones") or []), re.I) and re.search(r"founder", " ".join(r.get("restricciones") or []), re.I),
        f"→ {r.get('restricciones')}")
    r = res("karaoke")
    chk("«karaoke» → KARAOKE (estilo `1`/`2`)", r.get("nombre") == "KARAOKE" and "1" in ids(r), f"→ {r.get('nombre')} {ids(r)}")
    r = res("limón")
    chk("«limón» → KARAOKE variante KARAOKE-LIMON (renombre KARAOKE→LIMÓN)",
        r.get("nombre") == "KARAOKE" and r.get("variante") == "KARAOKE-LIMON", f"→ {r.get('nombre')} {r.get('variante')}")
    r = res("cartel negro")
    chk("«cartel negro» → cartel NEGRA, id `negra`", r.get("nombre") == "NEGRA" and "negra" in ids(r) and "cartel" in (r.get("clase") or "").lower(),
        f"→ {r.get('nombre')} {ids(r)} {r.get('clase')}")
    r = res("insert verde")
    chk("«insert verde» → CROMA (renombre insert VERDE→CROMA)", r.get("nombre") == "CROMA", f"→ {r.get('estado')} {r.get('nombre')}")
    r = res("zoom punch")
    chk("«zoom punch» → PUNCH (`tipo: seco`, zoom_tramos)", r.get("nombre") == "PUNCH" and "seco" in ids(r), f"→ {r.get('nombre')} {ids(r)}")
    r = res("verde")
    chk("«verde» → AMBIGUO con candidatos (cartel VERDE · K-BOLD verde · CROMA)",
        r.get("estado") == "AMBIGUO" and len(r.get("candidatos") or []) >= 2, f"→ {r.get('estado')} {[c.get('nombre') for c in r.get('candidatos') or []]}")
    r = res("glitch")
    chk("«glitch» → NO_EXISTE (RECURSOS-EDICION § K: «No existe todavía»)", r.get("estado") == "NO_EXISTE", f"→ {r.get('estado')}")
    r = res("holograma volador con chispas")
    chk("descripción sin recurso → NO_EXISTE (nunca inventa)", r.get("estado") == "NO_EXISTE" and not r.get("nombre"), f"→ {r.get('estado')} {r.get('nombre')}")
    r = res("3d pixar")
    chk("«3d pixar» → formato del CATALOGO-FORMATOS-IA", r.get("estado") == "OK" and "FORMATOS" in (r.get("fuente") or "").upper(),
        f"→ {r.get('estado')} {r.get('nombre')} {r.get('fuente')}")
    p = subprocess.run([sys.executable, str(REC), "subs bold", "--json"], capture_output=True, text=True, encoding="utf-8", cwd=str(EDIC))
    try:
        j = json.loads(p.stdout)
    except Exception:  # noqa: BLE001
        j = {}
    chk("CLI `recurso.py \"subs bold\" --json` → rc 0 y JSON con K-BOLD", p.returncode == 0 and j.get("nombre") == "K-BOLD", f"→ rc {p.returncode}")
    p = subprocess.run([sys.executable, str(REC), "glitch"], capture_output=True, text=True, encoding="utf-8", cwd=str(EDIC))
    chk("CLI no existe → rc 1 y lo dice", p.returncode == 1 and "NO EXISTE" in p.stdout.upper(), f"→ rc {p.returncode}")

# ---------------------------------------------------------------- 2 · la sección de la ficha
ns = {"__name__": "ficha_pieza_test", "__file__": str(FICHA)}
exec(compile(FICHA.read_text(encoding="utf-8"), str(FICHA), "exec"), ns)
rv = ns.get("recursos_visuales")
chk("existe ficha_pieza.recursos_visuales(T, P, tdir, ecfg, ref, hook)", callable(rv))
FIJA = 'python scripts/catalogo/recurso.py "<nombre>"'
if callable(rv):
    tmp = DL / "__no_existe_tanda_test__"
    ed = {"ad1": {"estilo": "5", "karaoke": True, "karaoke_caja": "verde",
                  "cartel": [{"texto": "¿Pitido en el oído?", "opts": "--estilo negra --desde 0 --hasta 3"}]},
          "ad2": {"estilo": "montserrat2"}}
    L = "\n".join(rv("HTEST", "ad1", tmp, ed, None, None))
    chk("sección «RECURSOS VISUALES DE ESTA PIEZA»", "RECURSOS VISUALES DE ESTA PIEZA" in L)
    chk("ad1: subtítulo K-BOLD verde con su id local", "K-BOLD" in L and "KBOLD-VERDE" in L, f"→ {L[:400]}")
    chk("ad1: cartel elegido = NEGRA `negra` con su comando", "NEGRA" in L and "--estilo negra" in L and "editar.py" in L)
    chk("línea fija «Todo recurso pedido por nombre → recurso.py; nunca un estilo inventado»", FIJA in L and "nunca un estilo inventado" in L)
    L2 = "\n".join(rv("HTEST", "ad2", tmp, ed, None, None))
    chk("ad2 sin cartel: cartel OPCIONAL (29-11), nada de «OBLIGATORIO»", re.search(r"opcional", L2, re.I) and "OBLIGATORIO" not in L2, f"→ {L2[:500]}")
    L3 = "\n".join(rv("HTEST", "ad2", tmp, ed, "jj7-ref.mp4", None))
    chk("con referencia de RÉPLICA: «como su referencia»", "como su referencia" in L3.lower() or "RÉPLICA" in L3, f"→ {L3[:300]}")
    H74 = DL / "H74"
    if (H74 / "_edicion.json").exists():
        out = subprocess.run([sys.executable, str(FICHA), "H74", "ad5", "--stdout"], capture_output=True, text=True,
                             encoding="utf-8", errors="replace", cwd=str(EDIC)).stdout
        sec = out.split("## RECURSOS VISUALES DE ESTA PIEZA", 1)[1].split("\n## ", 1)[0] if "## RECURSOS VISUALES DE ESTA PIEZA" in out else ""
        chk("ficha real H74 ad5 (estilo 5 + karaoke_caja verde): la sección dice K-BOLD verde", "KBOLD-VERDE" in sec, f"→ {sec[:300]}")
        chk("ficha real H74 ad5: trae la línea fija de recurso.py", FIJA in sec)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
