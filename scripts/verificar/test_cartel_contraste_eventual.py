# -*- coding: utf-8 -*-
"""test_cartel_contraste_eventual.py — 28-10 (H66 cuerpo «60 días de garantía», 1,4:1): `cartel_contraste` en un TEXTO EVENTUAL
sugiere una salida SIN caja (28-10 tarde: estándar del tercio · moverlo · letra blanca/dorada; `--sombra-ganancia` > 1 NO);
en un CARTEL sigue «sombreado fuerte o cartel con fondo». El rojo NO cambia (sólo la salida que se sugiere). Sin videos: se
simulan `armar_items` y `medir_pieza`.
Uso: python scripts/verificar/test_cartel_contraste_eventual.py   (exit 0 = pasa)"""
import contextlib
import io
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import cartel_contraste as K  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


# (1) la vara de texto_pantalla
chk("--eventual explícito", K.es_eventual("--estilo sombra --eventual"))
chk("--desde 22.3 sin --cartel = eventual", K.es_eventual("--estilo sombra --desde 22.3 --hasta 23.4"))
chk("--desde 22.3 con --cartel = cartel", not K.es_eventual("--estilo negra --desde 22.3 --cartel"))
chk("--desde 0 = cartel inicial", not K.es_eventual("--estilo negra --desde 0 --hasta 3"))
chk("sin --desde = cartel", not K.es_eventual("--estilo negra"))
chk("opts vacío = cartel", not K.es_eventual(""))

# (2) ventanas() lleva la marca
_orig = K.CC.armar_items
K.CC.armar_items = lambda tdir, pieza: ([
    {"nombre": "final_txt", "texto": "60 días", "opts": "--estilo sombra --desde 40.33 --hasta 41.6",
     "fases": [{"texto": "60 días", "t0": 40.33, "t1": 41.6}]},
    {"nombre": "final_txt_1", "texto": "TINNITUS", "opts": "--estilo negra --desde 0 --hasta 3",
     "fases": [{"texto": "TINNITUS", "t0": 0.0, "t1": 3.0}]}], [])
vs, _ = K.ventanas(Path("."), "ad1")
K.CC.armar_items = _orig
chk("ventanas: eventual marcado", [v[5] for v in vs] == [True, False], str(vs))
# 28-10 (merge falsos rojos + contraste_zonas): v[7] = opts (lo usa tramos_quietos), v[8] = (mínimo, motivo) de `umbral`
chk("ventanas: v[7] sigue siendo opts", vs[0][7] == "--estilo sombra --desde 40.33 --hasta 41.6", str(vs[0]))
chk("ventanas: el eventual lleva mínimo 4,5", vs[0][8][0] == 4.5 and "eventual" in vs[0][8][1], str(vs[0][8]))


# (3) la salida que imprime main()
def correr(textos):
    T = Path(tempfile.mkdtemp(prefix="test_contraste_"))
    K.medir_pieza = lambda tdir, pieza, minimo=4.5, **kw: {"textos": textos, "avisos": [],
                                                            "rojo": any(t["rojo"] for t in textos)}
    argv, sys.argv = sys.argv, ["cartel_contraste.py", str(T), "ad1"]
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = K.main()
    sys.argv = argv
    T.rmdir()
    return rc, out.getvalue()


def t(nom, rojo, ev):
    return {"nombre": nom, "texto": nom, "t0": 1.0, "t1": 2.0, "filas": [], "rojo": rojo, "eventual": ev,
            "salida": (K.SALIDA_EVENTUAL if ev else K.SALIDA_CARTEL) if rojo else None}


rc, txt = correr([t("ev", True, True)])
chk("eventual en rojo: rc 1 (el rojo no cambia)", rc == 1)
# 28-10 tarde (ERRORES-EDICION #93): la salida vieja «subí `--sombra-ganancia` (p. ej. 1.5)» terminó en 3,5 copiado y la
# nube parecía CAJA → ahora: estándar del tercio · moverlo al tercio donde lee · letra blanca/dorada; ganancia > 1 = NO.
chk("eventual en rojo: NO dice «subí --sombra-ganancia»", "subí" not in txt and "p. ej. 1.5" not in txt, txt)
chk("eventual en rojo: dice que ganancia > 1 NO", "`--sombra-ganancia` > 1 NO" in txt, txt)
chk("eventual en rojo: sugiere tercio + blanca/dorada + la tabla", all(s in txt for s in ("tercio", "blanca", "dorada",
                                                                                          "contraste_zonas.py")), txt)
chk("eventual en rojo: NO sugiere caja", "cartel con fondo" not in txt, txt)
rc, txt = correr([t("cartel", True, False)])
chk("cartel en rojo: sombreado fuerte o cartel con fondo", rc == 1 and "cartel con fondo" in txt and "--sombra-ganancia" not in txt, txt)
rc, txt = correr([t("ev", True, True), t("cartel", True, False)])
chk("mezcla: dice las dos salidas", "cartel con fondo" in txt and "contraste_zonas.py" in txt, txt)
rc, txt = correr([t("ev", False, True)])
chk("eventual en verde: rc 0, sin «→ salida»", rc == 0 and "→ salida" not in txt, txt)
chk("eventual en verde: el resumen NO sugiere caja", "cartel con fondo" not in txt and "sin caja" in txt, txt)
rc, txt = correr([t("cartel", False, False)])
chk("cartel en verde: el resumen de siempre", rc == 0 and "cartel con fondo" in txt, txt)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
