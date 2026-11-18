# -*- coding: utf-8 -*-
"""manos.py — UNA sola fuente de QUÉ OBJETO VA EN CADA MANO, del primer al último cuadro: se declara en el spec y la
línea sale sola en la madre, en el bloque a-roll y en el Veo del b-roll; el gate frena lo que la contradice
(Leandro 16-11, H77 ad2).

POR QUÉ: en H77 ad2 (VELIA) T4 decía «En la mano … sostiene el paquete … Acción: Termina de verter el polvo» sin decir
qué tenía la otra mano ni que el paquete seguía ahí: Veo lo soltó (flotaba), lo cambió de mano y vertió LÍQUIDO. T5 tenía
las dos manos llenas (vaso + paquete) y la acción pedía «revolver con un mezclador»: una 3.ª mano que no existe, el vaso
flotó. Leandro: «siempre cuando hay acciones con objeto en mano designa que objeto hay en cada mano, si se mantiene desde
el primer al ultimo frame en la misma mano, etc etc». Regla: reglas/PROMPTS-E-IMAGENES.md (MANOS, 16-11); la forma de la
línea es la que se escribió a mano en cola-h77-v3 (T4r/T5r).

Spec (forma de `off_screen`: por imagen del creativo; en una entrada de b-roll, el dict suelto):
    "manos": {"Cocina": {"der": "sostiene el frasco de gotero Mentra a la altura del pecho", "izq": null}}
    `der`/`izq` = la mano de la PERSONA (null = vacía) · `no_hay` (opcional) = lo que NO está («mezclador», …) ·
    `cuadro: false` = sin «(a la izquierda del cuadro)» (persona que no está de frente). Una derivada «Sobre «X»: …»
    hereda la de su madre (`off_screen.de_imagen(c, nom, clave="manos")`). El texto, en el idioma del prompt (Veo: inglés).

API:
    linea(m, en=False) -> str        «MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la
                                     izquierda del cuadro) …; su mano izquierda (…) …. Son los dos únicos objetos. …»
    con_manos(prompt, m)             la línea antes de «Acción:»/«Audioline:» (Veo sin eso: después de la 1.ª oración);
                                     idempotente; con objeto en mano saca «, gesticula activamente con manos»
    frase_imagen(m) / con_frase_imagen(prompt, m)   las mismas manos para la madre (cuadro 0), antes de la cola fija
    FRASE_RE (regex)                 esa frase: guarda, no descripción (qa_prompts_imagen no la cuenta en las 40 palabras)
    validar(m) -> str|None           None = bien formado (dos objetos en UNA mano → error)
    pide_manos(texto) -> bool        ¿acción con un objeto en la mano? (ES/EN; brazos, ojos, «una mano» sola: no)
    revisar(texto) -> [rojos]        sin la línea · herramienta sin mano («con un mezclador» con las dos llenas = 3.ª mano)
                                     · se suelta/apoya/flota · vierte sin decir QUÉ cae · «dos»/«único» que no cuadra
    revisar_spec(spec) -> [fallas]   imagen, b-roll o `accion` con objetos en mano sin `manos` (lo corta armar_bloques)
    aplica(x) -> bool                H78 o posterior (H77 y antes ya están generadas: no se frenan)
Lo usan: armar_bloques.py (`_manos_spec`, `_cola_bloque`, fallas H78+), scripts/flow/cola.py (`alarma_manos`: cola desde
el doc H78+ y `--revisar` sobre cualquier cola) y qa_prompts_imagen.py (FRASE_RE).

Prueba: `python -P scripts/comun/manos.py` (autotest) · scripts/verificar/test_manos_quien_habla.py.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etiqueta_mentra as _EM  # noqa: E402
import off_screen as _OS  # noqa: E402

DESDE = 78
FRASE_RE = re.compile(r"En cada mano: su mano derecha[^.]*\.")
_INI = re.compile(r"MANOS, del primer al último cuadro|HANDS, from the first to the last frame")
_FIN = re.compile(r"\b(?:flota|floats)\b[^.]*\.")
_LADOS = {False: (("su mano derecha", "a la izquierda del cuadro"), ("su mano izquierda", "a la derecha del cuadro")),
          True: (("the right hand", "frame left"), ("the left hand", "frame right"))}
_VACIA = {False: "queda vacía, sin agarrar nada", True: "stays empty, holding nothing"}
_ES = re.compile(r"Audioline:|Acción:|Escena:|\b(el|la|los|las|del|con|que|una|sostiene)\b", re.I)

_V = (r"sostien\w*|sosten\w*|agarr\w*|levant\w*|alz[aó]\w*|gir[aó]\w*|muestr\w*|mostr\w*|acerc\w*|ofrec\w*|revuelv\w*"
      r"|revolv\w*|mezcl\w*|sirv\w*|apriet\w*|sacud\w*|destap\w*|empuñ\w*|tom[aeá]\w*|ceba\w*|abre|abriendo"
      r"|hold\w*|lift\w*|pick\w* up|rais\w*|grab\w*|grip\w*|pour\w*|stir\w*|offer\w*|squeez\w*|shak\w*|open\w*|tilt\w*"
      r"|carr(?:y|ies|ying|ied)|bring\w*|show\w*|turn\w*|twist\w*|cradl\w*|clutch\w*|tighten\w*")
_VERBO = re.compile(rf"\b(?:{_V})\b", re.I)
_TOOL = re.compile(r"\b(revuelv\w*|revolv\w*|mezcl\w*|bat[eií]\w*|unt[aá]\w*|stir\w*|mix\w*|whisk\w*|spread\w*)\b"
                   r"[^.;:]{0,60}?\b(?:con|with)\s+(?:un|una|el|la|su|a|an|the|his|her|their)\s+([\wáéíóúñ]+)", re.I)
_VIERTE = re.compile(r"\b(vert(?:er|ía|iendo|ido|ió)|viert(?:e|en|a|o)|vuelc(?:a|an|o)|volc(?:ar|ando|ó)"
                     r"|pour(?:s|ing|ed)?)\b", re.I)
_SUELTA = re.compile(r"\b(se le cae|suelta|soltando|deja caer|apoya (?:el|la|los|las)|flota|flotando|drops|dropping"
                     r"|lets go|sets (?:it|the \w+) down|puts (?:it|the \w+) down|floats|floating)\b", re.I)
_NEG = re.compile(r"\b(no|ni|sin|nunca|ninguno|never|not|without|nothing)\b[^.;]*$", re.I)
_DOS = re.compile(r"\b(?:y|e|and)\s+(?:el|la|los|las|un|una|unos|unas|the|a|an|his|her)\s+\w+", re.I)
_DET = re.compile(r"^(?:(?:un poco de|algo de|a little|a bit of|\w+mente|\w{3,}ly|apenas|firme|bien|despacio|gently|again"
                  r"|el|la|los|las|un|una|unos|unas|su|sus|del|al|este|esta|ese|esa|the|a|an|his|her|their|its|my|your"
                  r"|this|that|some|one)\s+)+", re.I)
_CUERPO = set("mano manos brazo brazos bracitos dedo dedos pulgar cabeza cara rostro ojo ojos ceja cejas mirada vista "
              "boca labios hombro hombros espalda pierna piernas pie pies cuerpo pelo cuello mentón sorbo trago aire "
              "sonrisa cámara voz derecha izquierda costado lado frente hand hands arm arms finger fingers thumb head "
              "face eye eyes eyebrow eyebrows brow gaze mouth lips shoulder shoulders back leg legs foot feet body hair "
              "neck chin sip breath smile camera voice glance look side".split())
_FUNC = set("que como cómo con sin en de hacia para por se lo le sobre entre hasta desde mientras muy más nada todo "
            "algo cuando donde y o a to toward towards at in on with from into up down and or it them out away "
            "around over off while as then nothing".split())
_MATERIAL = set("polvo polvito líquido liquido agua jugo bebida gotas gota leche café cafe té aceite powder liquid "
                "water juice drops drink milk coffee tea oil".split())


def aplica(x) -> bool:
    return _EM.aplica(x, desde=DESDE)


def _ingles(t) -> bool:
    return not _ES.search(t or "")


def _llenas(m) -> int:
    return sum(bool((m.get(k) or "").strip()) for k in ("der", "izq"))


def _manos_txt(m, en):
    out = []
    for (mano, cuadro), k in zip(_LADOS[en], ("der", "izq")):
        t = (m.get(k) or "").strip().rstrip(".") or _VACIA[en]
        out.append(f"{mano} ({cuadro}) {t}" if m.get("cuadro", True) is not False else f"{mano} {t}")
    return "; ".join(out)


def validar(m):
    if not isinstance(m, dict):
        return '`manos` va como {"der": "…", "izq": "…"} (la mano de la persona; null = vacía)'
    if set(m) - {"der", "izq", "no_hay", "cuadro"}:
        return f"claves de más {sorted(set(m) - {'der', 'izq', 'no_hay', 'cuadro'})}: van `der`, `izq`, `no_hay`, `cuadro`"
    for k in ("der", "izq"):
        if m.get(k) is not None and not isinstance(m[k], str):
            return f"`{k}` es un texto o null"
        if m.get(k) and _DOS.search(m[k]):
            return f"`{k}`: «{m[k]}» pone DOS objetos en una mano: uno por mano (lo que sobra, a la otra o fuera de cuadro)"
    if not _llenas(m):
        return "ninguna mano tiene objeto: sin objetos en mano no se declara `manos`"
    if not isinstance(m.get("no_hay", []), list):
        return "`no_hay` es una lista"
    return None


def linea(m, en=False) -> str:
    nh, dos = [x for x in m.get("no_hay") or [] if x], _llenas(m) == 2
    if en:
        cuales = "These are the only two objects" if dos else "This is the only object"
        cuales += f": there is no {', '.join(nh)} and nothing else" if nh else ""
        cierre = ("Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats."
                  if dos else "It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never "
                              "set down and never floats.")
        return f"HANDS, from the first to the last frame, never changing: {_manos_txt(m, True)}. {cuales}. {cierre}"
    cuales = "Son los dos únicos objetos" if dos else "Es el único objeto"
    cuales += f": no hay {', '.join(nh)} ni nada más" if nh else ""
    cierre = ("Cada uno queda en SU mano todo el clip: ninguno se suelta, cambia de mano, se apoya ni flota." if dos else
              "Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota.")
    return f"MANOS, del primer al último cuadro, sin cambiar nunca: {_manos_txt(m, False)}. {cuales}. {cierre}"


def con_manos(prompt, m):
    if not prompt or not m or validar(m) or _INI.search(prompt):     # mal declarado lo corta revisar_spec
        return prompt
    anclas = [i for i in (prompt.find("Acción:"), prompt.find("Audioline:")) if i >= 0]
    if anclas:
        i = min(anclas)
    else:
        f = re.search(r"\.\s+", prompt)
        i = f.end() if f else len(prompt)
    pre = prompt[:i] if not i or prompt[:i].endswith(" ") else prompt[:i] + " "
    s = f"{pre}{linea(m, _ingles(prompt))} {prompt[i:]}".rstrip()
    return s.replace(", gesticula activamente con manos", "")     # con objeto en mano no gesticula con las dos


def frase_imagen(m) -> str:
    return f"En cada mano: {_manos_txt(m, False)}."


def con_frase_imagen(prompt, m):
    if not prompt or not m or validar(m) or frase_imagen(m) in prompt:
        return prompt
    s = prompt.rstrip()
    for cola in ("NO BLUR, 9:16.", "no text."):
        if s.endswith(cola):
            return f"{s[:-len(cola)].rstrip()} {frase_imagen(m)} {cola}"
    return f"{s} {frase_imagen(m)}"


def _visual(texto):
    """Lo que se VE: sin lo que se DICE (el audioline entre comillas)."""
    return re.sub(r'Audioline:\s*(".*?"|“.*?”)', " ", texto or "", flags=re.S)


def _sustantivo(despues, cuerpo=True):
    """El primer sustantivo de la cláusula que sigue al verbo (salteando adverbios y artículos); None si es parte del
    cuerpo / algo que no se agarra (con `cuerpo`) o una palabra de función."""
    cl = re.split(r"[.,;:()]", despues, 1)[0].strip()
    w = re.findall(r"[\wáéíóúñü]+", _DET.sub("", cl).lower())
    frase = next((w[:i] for i, x in enumerate(w) if x in _FUNC), w)      # «wallet and look» → «wallet»
    if not w or w[0] in _FUNC or len(w[0]) < 3 or (cuerpo and any(x in _CUERPO for x in frase[:3])):
        return None
    return w[0]


def _objetos(v):
    return [f"{m.group(0)} {n}" for m in _VERBO.finditer(v) for n in [_sustantivo(v[m.end():])] if n]


def _herramientas(v):
    return [(m.group(1), m.group(2).lower()) for m in _TOOL.finditer(v) if m.group(2).lower() not in _CUERPO]


def pide_manos(texto) -> bool:
    v = _visual(texto)
    return bool(_objetos(v) or _herramientas(v))


def _partir(texto):
    """-> (la línea MANOS o None, el resto visual)."""
    v = _visual(texto)
    i = _INI.search(v)
    if not i:
        return None, v
    f = _FIN.search(v, i.end())
    j = f.end() if f else len(v)
    return v[i.start():j], v[:i.start()] + " " + v[j:]


def _leer(ln):
    """La línea → ({mano: texto ('' = vacía)}, [no_hay], dice_dos)."""
    cuerpo = ln.split(":", 1)[1] if ":" in ln else ln
    k = re.search(r"\b(Son los|Es el único|These are|This is)\b", cuerpo)
    manos_t, resto = (cuerpo[:k.start()], cuerpo[k.start():]) if k else (cuerpo, "")
    ll = {}
    for m in re.finditer(r"(?:su mano|the) (derecha|izquierda|right|left)(?: hand)?\s*(?:\([^)]*\))?\s*([^;]*)",
                         manos_t, re.I):
        t = m.group(2).strip().rstrip(".")
        ll[m.group(1).lower()] = "" if re.match(r"queda vac|stays empty", t, re.I) else t
    nh = re.search(r"(?:no hay|there is no)\s+(.*?)\s+(?:ni nada más|and nothing else)", resto, re.I)
    no_hay = [x.strip().lower() for x in re.split(r",| ni | or ", nh.group(1)) if x.strip()] if nh else []
    return ll, no_hay, bool(re.match(r"Son los dos|These are the only two", resto))


def _vierte(t):
    out = []
    for m in _VIERTE.finditer(t):
        obj = _sustantivo(t[m.end():], cuerpo=False)
        antes = re.search(r"([\wáéíóúñ]+)\s+(?:se|is|are|gets)\s*$", t[:m.start()], re.I)
        if obj in _MATERIAL or (antes and antes.group(1).lower() in _MATERIAL):
            continue
        out.append(f"«{m.group(0)}» sin decir QUÉ cae (polvo o líquido): Veo elige (H77 ad2 vertió líquido en vez de "
                   "polvo)")
    return out


def revisar(texto):
    ln, resto = _partir(texto)
    if ln is None:
        ej = (_objetos(resto) or [f"{v} … {t}" for v, t in _herramientas(resto)] or [None])[0]
        out = [f"MANOS: acción con objeto en mano («{ej}») sin la línea MANOS: qué objeto en cada mano, del primer al "
               "último cuadro (`manos` en el spec; la escribe la herramienta)"] if ej else []
        return out + _vierte(resto)
    ll, no_hay, dos = _leer(ln)
    n, out = sum(bool(t) for t in ll.values()), []
    if dos != (n == 2):
        out.append(f"MANOS dice «{'dos objetos' if dos else 'un objeto'}» y hay {n} mano(s) con objeto")
    for verbo, t in _herramientas(resto):
        if any(t[:6] in x.lower() for x in ll.values()):
            continue
        tambien = f" (y la línea MANOS dice que no hay {t})" if any(t[:6] in x for x in no_hay) else ""
        out.append(f"«{verbo} … con un {t}» pide una 3.ª mano: las dos ya tienen objeto (MANOS){tambien}; sacá la "
                   "acción o cambiá lo que tiene una mano" if n >= 2 else
                   f"«{t}» sin mano asignada: declaralo en `manos` (va en la mano libre)")
    for m in _SUELTA.finditer(resto):
        if not _NEG.search(resto[max(0, m.start() - 25):m.start()]):
            out.append(f"«{m.group(0)}» contradice MANOS: ningún objeto se suelta, se apoya ni flota")
    return out + _vierte(resto)


def _declarar(nom):
    return f'"manos": {{"{nom}": {{"der": "…", "izq": "…"}}}} (qué objeto en cada mano, del primer al último cuadro)'


def revisar_spec(spec):
    out = []
    for b in spec.get("broll") or []:
        m, bid = b.get("manos"), b.get("id")
        if m:
            e = validar(m)
            out += [f"b-roll {bid}: `manos` {e}"] if e else [f"b-roll {bid}: {x}" for x in revisar(b.get("veo") or "")]
        elif pide_manos(b.get("veo") or "") or pide_manos(b.get("nanobanana") or ""):
            out.append(f'b-roll {bid}: objetos en mano sin `manos`: declaralo en la entrada, "manos": {{"der": "…", '
                       '"izq": null}} (qué objeto en cada mano, del primer al último cuadro)')
    for k, c in (spec.get("creativos") or {}).items():
        imgs = ([(c["imagen"], c.get("prompt") or "")] if c.get("imagen") else []) + \
               [(x[0], x[2]) for x in c.get("imagenes") or []]
        for nom, pr in imgs:
            m = _OS.de_imagen(c, nom, clave="manos")
            if m and validar(m):
                out.append(f"c{k} «{nom}»: `manos` {validar(m)}")
            elif not m and pide_manos(pr):
                out.append(f"c{k} «{nom}»: objetos en mano sin `manos`: declaralo en el spec, {_declarar(nom)}")
        for et, par in (c.get("accion") or {}).items():
            tx = par[1] if isinstance(par, (list, tuple)) and len(par) > 1 else str(par)
            if pide_manos(tx) and not c.get("manos"):
                out.append(f"c{k} acción [{et}]: objetos en mano y la pieza no declara `manos` (por imagen)")
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    m1 = {"der": "sostiene el frasco de gotero Mentra a la altura del pecho", "izq": None}
    m2 = {"der": "sostiene el vaso", "izq": "sostiene el paquete", "no_hay": ["cuchara"]}
    assert validar(m1) is None and validar(m2) is None and validar({"der": None, "izq": None})
    assert validar({"der": "sostiene el vaso y el paquete", "izq": None}) and validar({"der": "x", "pie": "y"})
    a = con_manos('[UGC, MALE, 45.] Audioline: "Mirá." Expresiones: tono tranquilo, gesticula activamente con manos.', m1)
    assert a.startswith("[UGC, MALE, 45.] MANOS, del primer") and "Es el único objeto" in a and "gesticula" not in a, a
    assert con_manos(a, m1) == a and revisar(a) == [], revisar(a)
    b = con_manos("Escena: cocina. Acción: revuelve el café con una cuchara, sonríe.", m2)
    assert "no hay cuchara ni nada más" in b and any("3.ª mano" in x and "cuchara" in x for x in revisar(b)), revisar(b)
    assert revisar("Acción: sostiene el vaso, sonríe.") and not revisar("Acción: levanta apenas una ceja.")
    assert any("cae" in x for x in revisar(con_manos("Acción: vierte el contenido del paquete al vaso.", m2)))
    assert not revisar(con_manos("Acción: vierte el polvo del paquete al vaso.", m2))
    assert any("flota" in x for x in revisar(con_manos("Acción: el vaso flota.", m2)))
    e = con_manos("Handheld shot. She lifts the cup. No dialogue.", {"der": "holds a white mug", "izq": None})
    assert e.startswith("Handheld shot. HANDS, from the first") and revisar(e) == [], e
    f = con_frase_imagen("ugc, iphone shot. Mujer en la cocina. NO BLUR, 9:16.", m1)
    assert f.endswith(f"{frase_imagen(m1)} NO BLUR, 9:16.") and FRASE_RE.search(f) and con_frase_imagen(f, m1) == f
    assert aplica("H78") and aplica("guiones/H80/x.md") and not aplica("H77") and not aplica("R80")
    print("manos: autotest OK ·", linea(m1)[:80], "…")
