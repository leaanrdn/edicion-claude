# -*- coding: utf-8 -*-
"""expresiones.py — la LÍNEA FIJA de `Expresiones:` (BLOQUES-Y-GENERACION 19-08) y sus DOS excepciones por pieza
(12-11): una sola fuente para quien la ESCRIBE (armar_bloques) y quien la REVISA (qa_prompts_imagen).

    línea fija   «tono tranquilo, gesticula activamente con manos.» · «tono tranquilo.» sin «gesticula» = como la
                 emite armar_bloques en el selfie y en la pizarra que sólo señala (`_gest`, `bloque_simple`)
    excepción 1  RÉPLICA cuya referencia habla en otro registro → `direccion_voz` («susurra») en lugar de «tono»
                 (§ Expresiones en RÉPLICA, 12-11). Una por pieza, nunca por bloque ni por imagen.
                 RÉPLICA = la pieza declara `winner` (= la referencia) en el spec: la MISMA señal con que armar_bloques
                 calca la VO del video base (QA-DUALCAST), planos_vs_prompts mide los planos de la ref y
                 marcar_mismo_espacio / ficha_pieza / estructura_referencia.winner_de la buscan. No hay otra.
    excepción 2  `off_screen` (off_screen.py) → «tono tranquilo, <frase>.»; si corta las manos, sin «gesticula».
Antes el gate miraba sólo el renglón propio «Expresiones: …» y con que ARRANCARA en «tono tranquilo»: el bloque de
armar_bloques (`**[ET]** `… Expresiones: … ACCENT …``) no se leía nunca (H74 c4: 7 «susurra…» sin declarar, verde).

API:
    es_replica(c) · falla_direccion(c) -> str|None · con_registro(bloque, c) · permitidas(c, img) -> set
    extraer(texto) -> [(pieza, imagen, expresiones)]   renglón propio Y dentro del bloque, con el MISMO regex
    revisar(texto, spec=None) -> (malas [(pieza, imagen, expresiones, motivo)], total)
    spec_de(md) -> dict|None                           el `_bloques-*.json` junto al doc (donde lo deja armar_bloques)
Lo usan: armar_bloques.py (`_cola_bloque` y las fallas del spec) y qa_prompts_imagen.py (chequeo de Expresiones).
Prueba: `python -P scripts/comun/expresiones.py` (autotest) · scripts/verificar/test_expresiones.py.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import off_screen as _OS  # noqa: E402

FIJA = "tono tranquilo, gesticula activamente con manos."
_GEST = ", gesticula activamente con manos"
_DIR = re.compile(r"[a-záéíóúñ]+( [a-záéíóúñ]+)?")
EXPR = re.compile(r"(?<![`\w])Expresiones:\s*([^.`\n]*\.?)")      # «`Expresiones:`» (prosa, glosario) no cuenta
_PIEZA = re.compile(r"^## (?:\S+ · c)?(\d+)\b")
_IMG = re.compile(r"^▸ \*\*a-roll: ([^*]+)\*\*")


def es_replica(c) -> bool:
    return bool((c or {}).get("winner"))


def falla_direccion(c):
    v = (c or {}).get("direccion_voz")
    if v is None:
        return None
    if not isinstance(v, str) or not _DIR.fullmatch(v):
        return f"`direccion_voz` {v!r}: una por PIEZA y simple, una o dos palabras («susurra»); nunca por bloque ni imagen"
    if not es_replica(c):
        return (f"`direccion_voz` «{v}» en una pieza que no es RÉPLICA (el spec no declara `winner` = la referencia): "
                "sólo una réplica cuya ref habla en ese registro lo lleva; si no, «tono tranquilo» "
                "(BLOQUES-Y-GENERACION § Expresiones en RÉPLICA, 12-11)")
    return None


def registro(c) -> str:
    return c["direccion_voz"] if (c or {}).get("direccion_voz") and not falla_direccion(c) else "tono"


def con_registro(bloque, c):
    r = registro(c)
    return bloque if r == "tono" else bloque.replace("Expresiones: tono tranquilo", f"Expresiones: {r} tranquilo", 1)


def permitidas(c, img=None) -> set:
    r, oc = registro(c), _OS.de_imagen(c or {}, img) if img else None
    if oc and not _OS.validar(oc):
        base = f"{r} tranquilo, {_OS.frase(oc)}"
        return {f"{base}."} | (set() if _OS.corta_manos(oc) else {f"{base}{_GEST}."})
    return {f"{r} tranquilo.", f"{r} tranquilo{_GEST}."}


def extraer(texto):
    out, pz, img = [], None, None
    for ln in (texto or "").splitlines():
        m = _PIEZA.match(ln)
        if m:
            pz, img = m.group(1), None
        m = _IMG.match(ln)
        if m:
            img = m.group(1).strip()
        out += [(pz, img, e.group(1).strip()) for e in EXPR.finditer(ln) if e.group(1).strip()]
    return out


def _motivo(c, e):
    r = registro(c)
    if falla_direccion(c):
        return falla_direccion(c)
    if not e.startswith(f"{r} tranquilo") and re.match(r"[a-záéíóúñ]+ tranquilo\b", e):
        return (f"«{e.split()[0]}» en vez de «{r}»: el registro es UNO por pieza, `direccion_voz` en una RÉPLICA "
                "(spec `winner`), y va en todos sus bloques")
    if "off-screen" in e or "sin manos en cuadro" in e:
        return "lo que queda fuera de cuadro sale del `off_screen` del spec (y «sin manos en cuadro» sólo si corta manos)"
    return f"no es la línea fija «{FIJA}»"


def revisar(texto, spec=None):
    C = (spec or {}).get("creativos") or {}
    ex = extraer(texto)
    malas = [(pz, img, e, _motivo(C.get(str(pz)) or {}, e)) for pz, img, e in ex
             if e not in permitidas(C.get(str(pz)) or {}, img)]
    return malas, len(ex)


def spec_de(md):
    sp = next(iter(sorted(Path(md).resolve().parent.glob("_bloques-*.json"))), None)
    try:
        return json.loads(sp.read_text(encoding="utf-8")) if sp else None
    except ValueError:
        return None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    rep = {"winner": "keWQ", "direccion_voz": "susurra", "off_screen": {"B": {"ve": "la boca", "corta": ["ojos", "manos"]}}}
    assert falla_direccion(rep) is None and falla_direccion({}) is None
    assert "RÉPLICA" in falla_direccion({"direccion_voz": "susurra"})
    assert falla_direccion({"winner": "x", "direccion_voz": {"B": "susurra"}}) and \
        falla_direccion({"winner": "x", "direccion_voz": "susurra muy bajito"})
    bl = f'**[HOOK]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Hola." Expresiones: {FIJA} ACCENT: rioplatense.`'
    assert con_registro(bl, {}) == bl and con_registro(bl, {"direccion_voz": "susurra"}) == bl   # sin réplica, nada
    assert "Expresiones: susurra tranquilo, gesticula" in con_registro(bl, rep)
    s = _OS.en_expresiones(bl, rep["off_screen"]["B"])
    assert con_registro(s, rep).split("Expresiones: ")[1].split(" ACCENT")[0] in permitidas(rep, "B")
    assert permitidas({}, "A") == {"tono tranquilo.", FIJA}
    doc = (f"## 4 · Bocas\n\n▸ **a-roll: B**\n{con_registro(s, rep)}\n\n▸ **a-roll: B**\n{bl}\n\n## 5 · Otra\n\n"
           "Expresiones: tono tranquilo y honesto.\n| `Expresiones:` glosario |\n")
    assert [x[:2] for x in extraer(doc)] == [("4", "B"), ("4", "B"), ("5", None)]
    malas, n = revisar(doc, {"creativos": {"4": rep}})
    assert n == 3 and [(m[0], m[2][:14]) for m in malas] == [("4", FIJA[:14]), ("5", "tono tranquilo")], malas
    malas, _ = revisar(doc)
    assert malas[0][3].startswith("«susurra» en vez de «tono»") and len(malas) == 2, malas
    print("expresiones: autotest OK ·", sorted(permitidas(rep, "B")))
