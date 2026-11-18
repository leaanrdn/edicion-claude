# -*- coding: utf-8 -*-
"""off_screen.py — UNA sola fuente de LO QUE QUEDA FUERA DE CUADRO: se declara en el spec y se dice IGUAL en la madre,
en el bloque y en el gate (Leandro 12-11, H74 c4).

POR QUÉ: la ref keWQ es un vox-pop de 7 bocas en macro, sin ojos. La madre decía «Macro de su boca centrada…, mirada
baja, sin manos» y salieron ojos en 13 de 14 tomas; el bloque traía «gesticula activamente con manos» y salieron manos
en 10 de 14. Nombrar la mirada se la DIBUJA. Leandro: «puedes ponerle 'super close-up en la boca, ojos off-screen'».
La «mirada baja» la ponía el gate: qa_prompts_imagen exigía MIRADA a todo prompt con persona (causa raíz, arreglada
allá: «ojos off-screen» ahora la resuelve).

Spec (forma de `voces`/`avatares`: por imagen del creativo; en una entrada de b-roll, el dict suelto como `lugar`):
    "off_screen": {"BocaRadio": {"ve": "la boca", "corta": ["ojos", "manos"]}}     (`plano` opcional: «super close-up»)
Una derivada «Sobre «X»: …» hereda el de su madre (en cadena), como la toma del selfie.

API:
    frase(oc) -> str              «super close-up en la boca, ojos off-screen, sin manos en cuadro»
    con_frase_nb(prompt, oc)      la frase como oración propia, después de «ugc, … shot.» y «MISMO … foto adjunta …»
                                  (donde va el encuadre); idempotente, también si ya la dice por partes
    dice_frase(texto, oc) -> bool  la frase entera o por partes (el retoque a mano de H74 cuenta)
    en_expresiones(bloque, oc)    «Expresiones: tono tranquilo, <frase>.» y sin «gesticula … manos» si corta las manos
    de_imagen(c, nom)             el off_screen de la imagen o el de su madre «Sobre «X»»
    declarados(spec, gdir=None)   ¿el spec (o sus broll_files) declara alguno?
    validar(oc) -> str|None       None = bien formado
    revisar(texto, oc, exigir_frase=True) -> [problemas]   nombra la mirada/ojos con ojos o cara fuera · «gesticula …
                                  manos» con las manos fuera · falta la frase. El audioline no cuenta (es lo que dice).
    CORTA_OJOS (regex)            «ojos/cara/rostro … off-screen» en un prompt: resuelve POSE y MIRADA en qa_prompts_imagen
    FRASE_RE (regex)              la oración generada: es guarda, no descripción (no entra en las 40 palabras)
Lo usan: armar_bloques.py (inyecta y corta), qa_prompts_imagen.py, scripts/verificar/planos_vs_prompts.py
(control_off_screen) y qa_reno.py (corre ese gate si el spec declara off_screen).

Prueba: `python -P scripts/comun/off_screen.py` (autotest).
"""
import json
import re
import sys
from pathlib import Path

PLANO = "super close-up"
_OJOS = ("ojos", "cara", "rostro", "cabeza")          # cortadas → la mirada no se nombra
CORTA_OJOS = re.compile(r"\b(ojos|cara|rostro|cabeza)\b[^.;:]{0,30}\boff-screen\b", re.I)
FRASE_RE = re.compile(r"[^.;:`]*\boff-screen(?:, sin manos en cuadro)?\.", re.I)
_MIRADA = re.compile(r"\b(mirada|mira|miran|mirando|mirándo\w*|ojos|ojeras|p[áa]rpados?|cejas?|pesta[ñn]as?|de reojo)\b",
                     re.I)
_GESTO = re.compile(r"gesticul\w*[^.]{0,40}\bmanos\b", re.I)
_PRE = re.compile(r"\s*(?:Sobre «[^»]+»:\s*)?(?:ugc,[^.]*\.\s*)?(?:[^.]*foto adjunta[^.]*\.\s*)?", re.I)
_EXPR = re.compile(r"Expresiones: tono tranquilo(, gesticula activamente con manos)?\.")


def validar(oc):
    if not isinstance(oc, dict) or not str(oc.get("ve") or "").strip():
        return "falta `ve` (lo que se ve: «la boca»)"
    if not isinstance(oc.get("corta"), list) or not oc["corta"] or not all(isinstance(x, str) and x for x in oc["corta"]):
        return "`corta` tiene que ser una lista no vacía («ojos», «manos»…)"
    return None


def corta_ojos(oc) -> bool:
    return any(x in _OJOS for x in (oc or {}).get("corta", []))


def corta_manos(oc) -> bool:
    return "manos" in (oc or {}).get("corta", [])


def frase(oc) -> str:
    otras = [x for x in oc["corta"] if x != "manos"]
    s = f"{oc.get('plano') or PLANO} en {oc['ve']}"
    if otras:
        s += ", " + (" y ".join([", ".join(otras[:-1]), otras[-1]]) if len(otras) > 1 else otras[0]) + " off-screen"
    return s + (", sin manos en cuadro" if corta_manos(oc) else "")


def dice_frase(texto, oc) -> bool:
    """¿Dice la frase, entera o por PARTES (plano en lo que se ve · lo cortado off-screen · sin manos)? Un retoque a
    mano equivalente («Super close-up en la boca, ojos off-screen: el cuadro corta…», H74 12-11) también la dice."""
    t, otras = (texto or "").lower(), [x for x in oc["corta"] if x != "manos"]
    partes = [f"{oc.get('plano') or PLANO} en {oc['ve']}".lower()] + (otras + ["off-screen"] if otras else []) \
        + (["sin manos en cuadro"] if corta_manos(oc) else [])
    return all(x in t for x in partes)


def con_frase_nb(prompt, oc):
    if not prompt or not oc or validar(oc):          # mal declarado: lo corta armar_bloques
        return prompt
    if dice_frase(prompt, oc):       # entera o por partes (retoque a mano H74): no se duplica
        return prompt
    f = frase(oc)
    i = _PRE.match(prompt).end()
    pre = prompt[:i] if not i or prompt[:i].endswith(" ") else prompt[:i] + " "
    return f"{pre}{f[0].upper()}{f[1:]}. {prompt[i:].lstrip()}".rstrip()


def en_expresiones(bloque, oc):
    if not oc or validar(oc):
        return bloque
    return _EXPR.sub(lambda m: f"Expresiones: tono tranquilo, {frase(oc)}"
                               f"{'' if corta_manos(oc) else (m.group(1) or '')}.", bloque, count=1)


def de_imagen(c, nom, _vistos=(), clave="off_screen"):
    """La declaración `clave` (por imagen) de `nom` o la de su madre «Sobre «X»» (en cadena). `clave="manos"` la usa
    `manos.py` (16-11): la derivada hereda las manos de su madre igual que lo cortado."""
    dec = (c.get(clave) or {})
    if nom in dec:
        return dec[nom]
    pr = c.get("prompt", "") if c.get("imagen") == nom else \
        next((p for n, _, p in (c.get("imagenes") or []) if n == nom), "")
    m = re.match(r"\s*Sobre «([^»]+)»", pr or "")
    return de_imagen(c, m.group(1), _vistos + (nom,), clave) if m and m.group(1) not in _vistos else None


def declarados(spec, gdir=None) -> bool:
    if any(c.get("off_screen") for c in (spec.get("creativos") or {}).values()):
        return True
    broll = list(spec.get("broll") or [])
    for f in (spec.get("broll_files") or []) if gdir else []:
        p = Path(gdir) / f
        if p.exists():
            broll += json.loads(p.read_text(encoding="utf-8"))
    return any(b.get("off_screen") for b in broll)


def _visual(texto):
    """Lo que se VE: sin el audioline (lo que se dice: «Mirá…» no es una mirada) y sin la propia frase off-screen."""
    t = re.sub(r"Audioline:.*?(?=Expresiones:|ACCENT:|$)", " ", texto or "", flags=re.S)
    return re.sub(r"[^,.;:]*\boff-screen\b", " ", t)


def revisar(texto, oc, exigir_frase=True):
    out, v = [], _visual(texto)
    if corta_ojos(oc):
        m = _MIRADA.search(v)
        if m:
            out.append(f"nombra «{m.group(0)}» con {'/'.join(x for x in oc['corta'] if x in _OJOS)} off-screen "
                       "(nombrarla la dibuja)")
    if corta_manos(oc) and _GESTO.search(v):
        out.append("«gesticula … manos» con las manos off-screen")
    if exigir_frase and not dice_frase(texto, oc):
        out.append(f"falta «{frase(oc)}» (la pone armar_bloques; no se escribe a mano)")
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    oc = {"ve": "la boca", "corta": ["ojos", "manos"]}
    assert frase(oc) == "super close-up en la boca, ojos off-screen, sin manos en cuadro", frase(oc)
    assert frase({"ve": "el pecho", "corta": ["cara", "ojos", "manos"], "plano": "plano detalle"}) == \
        "plano detalle en el pecho, cara y ojos off-screen, sin manos en cuadro"
    assert validar(oc) is None and validar({"ve": "la boca"}) and validar({"corta": ["ojos"]})
    nb = ("ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 45 años, sin canas. Macro de su boca, bigote corto; "
          "susurra sereno, sin manos. no text.")
    a = con_frase_nb(nb, oc)
    assert a.startswith("ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 45 años, sin canas. Super close-up en "
                        "la boca, ojos off-screen, sin manos en cuadro. Macro de su boca"), a
    assert con_frase_nb(a, oc) == a and revisar(a, oc) == [] and FRASE_RE.search(a) and CORTA_OJOS.search(a)
    assert con_frase_nb("Boca de frente. no text.", oc).startswith("Super close-up en la boca, ojos off-screen")
    assert con_frase_nb("Sobre «X»: más luz.", oc) == "Sobre «X»: Super close-up en la boca, ojos off-screen, sin manos " \
                                                      "en cuadro. más luz."
    r = revisar(nb.replace("sin manos.", "mirada baja, sin manos."), oc)
    assert any("«mirada»" in x for x in r) and any(x.startswith("falta") for x in r), r
    bl = ('[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Mirá lo que te digo." Expresiones: tono tranquilo, gesticula '
          'activamente con manos. ACCENT: rioplatense. encuadre fijo.')
    e = en_expresiones(bl, oc)
    assert "Expresiones: tono tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT" in e, e
    assert revisar(e, oc) == [], revisar(e, oc)                       # «Mirá» del audioline no cuenta
    assert revisar(bl, oc, exigir_frase=False) == ["«gesticula … manos» con las manos off-screen"]
    h74 = ("ugc, iphone shot. MISMA mujer de la foto adjunta. Super close-up en la boca, ojos off-screen: el cuadro "
           "corta justo debajo de la nariz; susurra serena, sin manos en cuadro. no text.")   # retoque a mano H74
    assert revisar(h74, oc) == [] and not FRASE_RE.search(h74)       # dice la frase; y se cuenta entera (40 pal.)
    assert con_frase_nb(h74, oc) == h74                              # y armar_bloques no se la duplica
    assert "gesticula" in en_expresiones(bl, {"ve": "la boca", "corta": ["ojos"]})
    assert en_expresiones(bl, None) == bl and en_expresiones(bl, {"ve": "x"}) == bl and con_frase_nb(nb, {}) == nb
    c = {"imagenes": [["A", "madre", "ugc"], ["B", "derivada", "Sobre «A»: x"], ["C", "derivada", "Sobre «B»: y"]],
         "off_screen": {"A": oc}}
    assert de_imagen(c, "C") is oc and de_imagen({"imagenes": [["Z", "madre", "z"]]}, "Z") is None
    assert declarados({"creativos": {"4": c}}) and not declarados({"creativos": {"1": {}}, "broll": [{"id": "x"}]})
    print("off_screen: autotest OK ·", frase(oc))
