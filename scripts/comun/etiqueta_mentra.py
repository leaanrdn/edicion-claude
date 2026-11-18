# -*- coding: utf-8 -*-
"""etiqueta_mentra.py — UNA sola fuente del TEXTO EXACTO de la etiqueta del frasco Mentra (Leandro 07-11).

POR QUÉ: Nanobanana y Veo deforman las letras de la etiqueta (09-08 salió «SERUMENTO ALMINESANT CIGNE»; cada
tanda, un frasco distinto). Leandro vio el prompt de MenLab que DICTA el texto de su etiqueta letra por letra y
eligió (07-11) «texto exacto + foto oficial adjunta». Rige DESDE H74: H70-H73 ya estaban en generación, no se tocan.

La regla vieja sigue en pie: el frasco se NOMBRA («frasco de gotero Mentra»), no se describe («frasco ámbar»,
«etiqueta clara»… siguen cortando en `qa_prompts_imagen.py`). Lo nuevo: a ese nombre se le suma, SIEMPRE IGUAL, la
línea que dicta la etiqueta (la pone `armar_bloques.py`, nadie la escribe a mano), y en Nanobanana se ADJUNTA la
foto oficial (la marca ■ PRODUCTO MENTRA del PDF/HTML lo recuerda).

Texto leído de la foto oficial `Downloads/AVATARS/productoMentra.png` (07-11), de arriba a abajo: logo M · MENTRA ·
LABS · SUPLEMENTO ALIMENTARIO LÍQUIDO · OÍDOS · EQUILIBRIO · DESCANSO · hoja · 60 ml · INDUSTRIA ARGENTINA.
⚠ El clip del banco `frasco/real/Contenido_frasco_no_ui_202606041720.mp4` muestra OTRA etiqueta (ENFOQUE ·
CLARIDAD · RENDIMIENTO): no es la oficial. «sin comillas» va adentro de la línea por R42-c2 (la etiqueta salió
«GiNKGO» con los guillemets quemados).

API:
    LINEA_NB, LINEA_VEO, FOTO, DESDE
    aplica(x) -> bool              ¿la tanda (ruta, nombre «H74», o texto con «# H74 …») es H74 o posterior?
    con_frasco(texto) -> bool      ¿el prompt tiene el frasco Mentra en cuadro? (misma detección que la marca verde)
    nombra_mentra(prompt) -> bool  (13-11) ¿el prompt de IMAGEN nombra «Mentra»? → `productoMentra.png` adjunto, SIEMPRE
    falta_producto(prompt, adjuntos) -> bool  nombra Mentra y lo adjunto (lista, o la línea del doc) no trae la foto
    con_etiqueta_nb(prompt) -> str agrega LINEA_NB si hay frasco y no la tiene (antes de la cola fija «NO BLUR, 9:16.»)
    con_etiqueta_veo(veo, frasco=None) -> str  agrega LINEA_VEO (antes de «No dialogue.» si cierra así)
    sin_lineas(texto) -> str       saca las dos líneas (los gates viejos no las cuentan como descripción ni texto)
    revisar(texto, veo=False) -> str|None   None = bien; si no, el motivo («falta» / «deriva»)

Prueba: `python -P scripts/comun/etiqueta_mentra.py` (autotest).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

FOTO = Path(r"C:\Users\user\Downloads\AVATARS\productoMentra.png")
DESDE = 74          # primera tanda H con la etiqueta dictada

LINEA_NB = ("La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», "
            "«SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; "
            "ninguna letra cambia.")
LINEA_VEO = "The label keeps reading MENTRA LABS exactly as in the image; the letters never change."

# lo que delata una línea de etiqueta escrita a mano o retocada (deriva): se exige la EXACTA
_RASTRO_NB = re.compile(r"etiqueta[^.]{0,40}se lee|M-E-N-T-R-A|SUPLEMENTO ALIMENTARIO|OÍDOS · EQUILIBRIO", re.I)
_RASTRO_VEO = re.compile(r"label[^.]{0,30}(reading|reads|says)|MENTRA LABS|letters never change", re.I)
_NIEGA = re.compile(r"sin (el |ning[uú]n )?frasco|sin producto|ning[uú]n frasco|deja el frasco|without the bottle"
                    r"|no bottle", re.I)
# colas fijas que tienen que seguir siendo lo último del prompt
_COLAS = ("NO BLUR, 9:16.", "misma imagen exacta.", "No dialogue.")


def aplica(x, desde=None) -> bool:
    """H74 o posterior (`desde`: otra H de arranque, p. ej. 78 para `manos.aplica`, 16-11). Acepta ruta
    (`guiones/H74/…`), nombre (`H74`, `FOUNDER-H80`) o el texto de un doc (`# H74 …` en su primera línea). Lo que no
    se reconoce como tanda H → False (no corta lo viejo)."""
    s, d = str(x or ""), DESDE if desde is None else desde
    m = re.search(r"^# H(\d{2,3})\b", s, re.M)
    if m:
        return int(m.group(1)) >= d
    if "\n" in s:          # el texto de un doc sin «# H<NN>» arriba: no se adivina la tanda por lo que nombre adentro
        return False
    try:
        import tanda_nombre
        t = tanda_nombre.resolver(s)
        return t.tipo in ("H", "F") and bool(t.num) and t.num >= d
    except Exception:  # noqa: BLE001
        m = re.search(r"(?<![A-Za-z0-9])H(\d{2,3})(?![0-9])", s, re.I)
        return bool(m) and int(m.group(1)) >= d


def sin_lineas(texto: str) -> str:
    return (texto or "").replace(" " + LINEA_NB, "").replace(LINEA_NB, "") \
                        .replace(" " + LINEA_VEO, "").replace(LINEA_VEO, "")


def con_frasco(texto: str) -> bool:
    t = sin_lineas(texto)
    return bool(re.search(r"\bMentra\b", t)) and not _NIEGA.search(t)


# ⛔⛔ (13-11, Leandro 22:1x, tras H76 c1 B12–B21 con un frasco inventado — Cola Flow y antes Claude in Chrome): «siempre
# que el prompt hable de Mentra, se debe poner la imagen de Mentra». EL criterio de la foto oficial adjunta, UNO para los
# tres que lo usan: el generador del doc (`avatar_a_adjuntar.adjuntos_flow`: madre, derivada, b-roll, copia, clip mudo),
# la alarma de Cola Flow (`cola.alarma_producto`) y el freno al pegar de Claude in Chrome (`asistido_flow.sin_producto`).
# Más amplio que `con_frasco` (que sigue para la LÍNEA de la etiqueta): sin mayúsculas, sin \b y sin `_NIEGA` — «sin el
# frasco Mentra» también la lleva. Test: scripts/verificar/test_producto_mentra_adjunto.py
MENTRA_RE = re.compile(r"mentra", re.I)


def nombra_mentra(prompt) -> bool:
    return bool(MENTRA_RE.search(str(prompt or "")))


def falta_producto(prompt, adjuntos) -> bool:
    """¿el prompt de IMAGEN nombra Mentra y lo adjunto no trae la foto oficial? `adjuntos` = lista de nombres o rutas
    (la cola, el spec) o el TEXTO del doc que precede al prompt (ahí está la línea «_adjuntá …_ → renombrar «…»»)."""
    if not nombra_mentra(prompt):
        return False
    if isinstance(adjuntos, str):
        return FOTO.name not in adjuntos
    return not any(re.split(r"[\\/]", str(a))[-1] == FOTO.name for a in adjuntos or [])


def _antes_de_cola(s: str, linea: str) -> str:
    s = (s or "").rstrip()
    for cola in _COLAS:
        if s.endswith(cola):
            return f"{s[:-len(cola)].rstrip()} {linea} {cola}"
    return f"{s} {linea}"


def con_etiqueta_nb(prompt: str) -> str:
    if not prompt or LINEA_NB in prompt or not con_frasco(prompt):
        return prompt
    return _antes_de_cola(prompt, LINEA_NB)


def con_etiqueta_veo(veo: str, frasco=None) -> str:
    """`frasco` = el frasco está en la imagen que Veo anima (lo decide quien llama: el Nanobanana del plano o la
    toma del a-roll). Sin dato, se mira el propio texto del Veo («the Mentra bottle»)."""
    if not veo or LINEA_VEO in veo:
        return veo
    if not (con_frasco(veo) if frasco is None else frasco):
        return veo
    return _antes_de_cola(veo, LINEA_VEO)


def revisar(texto: str, veo: bool = False):
    linea, rastro = (LINEA_VEO, _RASTRO_VEO) if veo else (LINEA_NB, _RASTRO_NB)
    if not con_frasco(texto) or linea in (texto or ""):
        return None
    if rastro.search(texto or ""):
        return "deriva: la línea de la etiqueta no es la EXACTA de scripts/comun/etiqueta_mentra.py"
    return "falta la línea de la etiqueta (la pone armar_bloques desde H74; no se escribe a mano)"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    nb = "ugc, iphone shot. Frasco de gotero Mentra sobre la mesada, el frasco llena medio cuadro, nadie en cuadro."
    a = con_etiqueta_nb(nb)
    assert a.endswith(LINEA_NB) and con_etiqueta_nb(a) == a, a
    px = "Frasco de gotero Mentra 3D pixar sobre negro. NO BLUR, 9:16."
    assert con_etiqueta_nb(px).endswith(f"{LINEA_NB} NO BLUR, 9:16."), con_etiqueta_nb(px)
    assert con_etiqueta_nb("ugc, iphone shot. Mujer en la cocina.") == "ugc, iphone shot. Mujer en la cocina."
    assert con_etiqueta_nb("Sobre «X»: sin el frasco Mentra, mira a cámara.").endswith("cámara.")
    v = "Handheld shot. She shows the Mentra bottle to the camera. No dialogue."
    assert con_etiqueta_veo(v).endswith(f"{LINEA_VEO} No dialogue."), con_etiqueta_veo(v)
    assert con_etiqueta_veo("Static camera. Light moves.", frasco=True).endswith(LINEA_VEO)
    assert revisar(a) is None and revisar(nb).startswith("falta")
    assert revisar(nb + " La etiqueta se lee MENTRA LABS.").startswith("deriva")
    assert revisar(con_etiqueta_veo(v), veo=True) is None and revisar(v, veo=True).startswith("falta")
    assert not con_frasco(LINEA_NB) and sin_lineas(a) == nb
    assert nombra_mentra("gotero dibujado con «MENTRA»") and nombra_mentra("Sobre «X»: sin el frasco Mentra.")
    assert not nombra_mentra("Mujer en la cocina.") and not nombra_mentra(None)
    assert falta_producto(nb, []) and not falta_producto(nb, [str(FOTO)]) and not falta_producto("Mujer.", [])
    assert falta_producto(nb, "_copia de «H76c1 B1»_ → renombrar «H76c1 B12»")
    assert not falta_producto(nb, "_copia de «H76c1 B1» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B12»")
    assert aplica("guiones/H74/mentra-h74-x.md") and aplica("# H80 SABADO — imágenes y bloques\n")
    assert not aplica("guiones/H72/mentra-h72-viernes-7.md") and not aplica("R75") and not aplica("")
    assert not aplica("# R75 LUNES — imágenes\nvisto en H80 y H90")
    print("etiqueta_mentra: autotest OK ·", len(LINEA_NB.split()), "palabras NB ·", FOTO.exists() and "foto OK")
