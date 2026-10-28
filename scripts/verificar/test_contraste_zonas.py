# -*- coding: utf-8 -*-
"""test_contraste_zonas.py — 28-10 tarde (ERRORES-EDICION #93: `--sombra-ganancia 3.5` copiado de H66 a H67/H68 → la nube
del texto eventual se veía CAJA). Prueba:
  · `contraste_zonas`: la tabla por tercio (fondo claro → rojo NO / blanco SÍ; negro → rojo SÍ), el sub primero, el alfa
    del VIDEO (ALFA_POT: más conservador que el del PNG).
  · `cartel_contraste`: la salida de un eventual (estándar del tercio · sacar la sombra de más · moverlo · blanca/dorada ·
    MUESTRA si nada lee; NUNCA una ganancia > 1 ni caja) · `ganancia` · el aviso de SOMBRA DE MÁS con la línea exacta
    (una NOTA con «3,5» no cuenta) · `info_letra` (queda ≈ 0,5 estándar vs ≈ 0 caja) · la ventana quieta (sin la entrada
    ni otro texto animándose) · los `"eventual": true` de la lista se miden.
  · casos REALES si están en disco (H68 V2 sin aviso, H66 ad3 con aviso y salida, V1 entregado con aviso).
Uso: python scripts/verificar/test_contraste_zonas.py [--sin-reales]   (exit 0 = pasa)"""
import json
import re
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC))
import cartel_contraste as K  # noqa: E402
import contraste_zonas as CZ  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def prohibido(s):
    """Lo que una salida de eventual NUNCA puede decir."""
    return ("subí" in s or "cartel con fondo" in s or re.search(r"--sombra-ganancia`?\s+\d", s) is not None
            or ("caja" in s.replace("caja prohibida", "").replace("se ve CAJA", "")))


# ───────────── (1) tabla por tercio sobre cuadros sintéticos ─────────────
def cuadro(sup, med, inf):
    fr = np.zeros((CZ.H, CZ.W, 3), np.uint8)
    fr[:640], fr[640:1280], fr[1280:] = sup, med, inf
    return fr


tz = CZ.medir_cuadros([cuadro(0, 128, 235)] * 2)
chk("tabla: los 3 tercios", sorted(tz) == ["inferior", "medio", "superior"], str(list(tz)))
chk("negro (superior): rojo lee con C", tz["superior"]["estandar"]["rojo"] == "C", str(tz["superior"]["contraste"]))
chk("claro (inferior): rojo NO lee", tz["inferior"]["estandar"]["rojo"] is None, str(tz["inferior"]["contraste"]))
chk("claro (inferior): blanco lee con C", tz["inferior"]["estandar"]["blanco"] == "C", str(tz["inferior"]["contraste"]))
chk("D (nube-suave) nunca lee más que C", all(tz[t]["contraste"]["D"][c] <= tz[t]["contraste"]["C"][c] + 0.05
                                              for t in tz for c in CZ.COLORES))
_p = CZ.ALFA_POT
CZ.ALFA_POT = 1
t1 = CZ.medir_cuadros([cuadro(0, 128, 235)])
CZ.ALFA_POT = _p
t2 = CZ.medir_cuadros([cuadro(0, 128, 235)])
chk("alfa del video (ALFA_POT 2) es más conservador que el del PNG", CZ.ALFA_POT == 2
    and t2["inferior"]["contraste"]["C"]["blanco"] < t1["inferior"]["contraste"]["C"]["blanco"],
    f'{t2["inferior"]["contraste"]["C"]["blanco"]} vs {t1["inferior"]["contraste"]["C"]["blanco"]}')
z = {"tercios": tz, "sub": {"tercio": "inferior"}}
chk("orden: el tercio del sub primero", CZ.orden_tercios(z)[0] == "inferior", str(CZ.orden_tercios(z)))
chk("tercio_de", (CZ.tercio_de(100), CZ.tercio_de(700), CZ.tercio_de(1500)) == ("superior", "medio", "inferior"))


# ───────────── (2) salida de un eventual ─────────────
def z_manual(lee):
    """lee = {tercio: {color: [looks]}} → tabla mínima (contraste 5,0 si lee, 2,0 si no)."""
    T = {}
    for t, _, _ in CZ.TERCIOS:
        le = {c: list((lee.get(t) or {}).get(c, [])) for c in CZ.COLORES}
        T[t] = {"lee": le, "contraste": {"C": {c: (5.0 if le[c] else 2.0) for c in CZ.COLORES},
                                         "D": {c: 2.0 for c in CZ.COLORES}},
                "estandar": {c: ("C" if "C" in le[c] else None) for c in CZ.COLORES}, "fondo": 100}
    return {"tercios": T, "sub": {"tercio": "inferior"}}


salidas = []
s = K.salida_eventual(z, "inferior", "rojo", 1.0)
salidas.append(s)
chk("rojo en tercio claro: moverlo al tercio donde lee", "movelo al tercio superior" in s, s)
chk("rojo en tercio claro: o letra blanca en el mismo tercio", "letra blanca en el mismo tercio (inferior)" in s, s)
s = K.salida_eventual(z_manual({}), "medio", "rojo", 1.0)
salidas.append(s)
chk("nada lee: MUESTRA a Leandro (rojo no declarable)", "MUESTRA a Leandro" in s and "NINGÚN tercio" in s, s)
s = K.salida_eventual(z_manual({"inferior": {"blanco": ["C"]}}), "inferior", "blanco", 0.72)
salidas.append(s)
chk("nube-suave en rojo y C lee: el estándar de su tercio (sin más opciones)",
    "el estándar de su tercio" in s and "movelo" not in s, s)
s = K.salida_eventual(z_manual({"inferior": {"blanco": ["C"]}}), "inferior", "blanco", 3.5, rojo=False)
salidas.append(s)
chk("3,5 en verde: sacá la sombra de más", "sacá la sombra de más" in s, s)
s = K.salida_eventual(z_manual({"inferior": {"blanco": ["C"]}}), "inferior", "blanco", 1.0, de_mas=True, rojo=False)
salidas.append(s)
chk("sombra de más MEDIDA (config 1,0): sacá la sombra de más", "sacá la sombra de más" in s, s)
s = K.salida_eventual(z_manual({"superior": {"dorado": ["C"]}, "inferior": {"dorado": ["C"]}}), "superior", "rojo", 1.0)
salidas.append(s)
chk("rojo: letra dorada #C8941E si blanco no lee", "letra dorada #C8941E en el mismo tercio" in s, s)
s = K.salida_eventual(z_manual({"medio": {"blanco": ["C"]}}), "inferior", "rojo", 1.0)
salidas.append(s)
chk("sin tercio ni color en el mismo tercio: blanco en otro tercio", "letra blanca en el tercio medio" in s, s)
chk("sin tabla: la salida genérica", K.salida_eventual(None, "inferior", "rojo", 1.0) == K.SALIDA_EVENTUAL)
chk("color fuera de la paleta: la salida genérica", K.salida_eventual(z, "inferior", "negro", 1.0) == K.SALIDA_EVENTUAL)
chk("TODAS las salidas: nunca ganancia > 1, «subí» ni caja", not any(prohibido(x) for x in salidas),
    " | ".join(x for x in salidas if prohibido(x)))
chk("TODAS las salidas: dicen que ganancia > 1 NO", all(K.NO_GANANCIA in x for x in salidas))
chk("salida genérica: sin caja y con la tabla", not prohibido(K.SALIDA_EVENTUAL) and "contraste_zonas.py" in K.SALIDA_EVENTUAL)

# ───────────── (3) ganancia ─────────────
chk("ganancia: default 1,0", K.ganancia("--estilo sombra --sombra nube") == 1.0)
chk("ganancia: nube-suave = 0,72", K.ganancia("--sombra nube-suave") == K.GANANCIA_SUAVE == 0.72)
chk("ganancia: explícita manda", K.ganancia("--sombra nube --sombra-ganancia 3.5") == 3.5
    and K.ganancia("--sombra nube-suave --sombra-ganancia 0.5") == 0.5)
chk("ganancia: espejo de texto_pantalla", abs(K.GANANCIA_SUAVE - float(__import__("texto_pantalla").NUBE_SUAVE_GANANCIA)) < 1e-9)

# ───────────── (4) aviso de SOMBRA DE MÁS con la línea exacta · eventuales de la lista ─────────────
T = Path(tempfile.mkdtemp(prefix="test_czonas_"))
ed = {
    "ad1": {"cartel": [{"texto": "OTRO", "eventual": True, "opts": "--estilo sombra --sombra nube --sombra-ganancia 3.5"}]},
    "ad2": {"cartel_opts": "--estilo sombra --sombra nube --sombra-ganancia 3.5 --eventual",
            "nota": "en V1 iba --sombra-ganancia 3,5 y se veía caja",
            "cartel": [{"texto": "A", "eventual": True, "opts": "--sombra nube --sombra-ganancia 1.0"},
                       {"texto": "B", "eventual": True, "opts": "--sombra nube --sombra-ganancia 2"}]},
    "ad3": {"nota": "se probó --sombra-ganancia 3,5 y quedó CAJA", "cartel": [{"texto": "C", "eventual": True,
                                                                               "opts": "--sombra nube"}]},
    "ad4": {"cartel": [{"texto": "NO", "opts": "--estilo negra --desde 0 --hasta 3"},
                       {"texto": "SÍ", "eventual": True, "opts": "--estilo sombra --sombra nube --desde 1.5 --hasta 2.5 --entrada pop"}]},
}
crudo = json.dumps(ed, ensure_ascii=False, indent=2)
(T / "_edicion.json").write_text(crudo, encoding="utf-8")
ls = crudo.splitlines()


def linea(sub, desde=0):
    return next(i + 1 for i, l in enumerate(ls) if i >= desde and sub in l)


ini2 = linea('"ad2"')
a2 = K.avisos_ganancia(T, "ad2")
chk("aviso: 2 ganancias > 1 en ad2 (3,5 y 2; 1,0 no)", [x[1] for x in a2] == [3.5, 2.0], str(a2))
chk("aviso: línea exacta de cada una (no la de ad1)",
    [x[0] for x in a2] == [linea('"cartel_opts"', ini2), linea("--sombra-ganancia 2", ini2)],
    f"{[x[0] for x in a2]} vs {[linea('cartel_opts', ini2), linea('--sombra-ganancia 2', ini2)]}")
chk("aviso: el texto del eventual", a2[1][2] == "B" if len(a2) > 1 else False, str(a2))
chk("aviso: ad1 en su línea", [x[0] for x in K.avisos_ganancia(T, "ad1")] == [linea("--sombra-ganancia 3.5")])
chk("aviso: una NOTA con «3,5» no cuenta (H68 ad6)", K.avisos_ganancia(T, "ad3") == [])
chk("aviso: pieza sin bloque = nada", K.avisos_ganancia(T, "ad9") == [])
ev = K.eventuales_lista(T, "ad4")
chk("eventuales de la lista: sólo los `eventual: true`", [e["nombre"] for e in ev] == ["eventual[1]"], str(ev))
chk("eventuales de la lista: ventana de --desde/--hasta", ev and ev[0]["fases"][0]["t0"] == 1.5 and ev[0]["fases"][0]["t1"] == 2.5)
chk("eventuales de la lista: marcados", ev and ev[0]["eventual_lista"] is True)
for f in T.iterdir():
    f.unlink()
T.rmdir()


# ───────────── (5) info_letra: queda del fondo (estándar ≈ 0,5 · caja ≈ 0 · fondo oscuro = None) ─────────────
def par(fondo, factor):
    a0 = np.full((400, 600), float(fondo))
    letra = np.zeros(a0.shape, bool)
    letra[150:210, 100:500] = True
    a1 = a0.copy()
    nube = K._dil(letra, 20) & ~letra
    a1[nube] = a0[nube] * factor
    a1[letra] = 255.0
    return a0, a1


i1 = K.info_letra(*par(150, 0.5))
i3 = K.info_letra(*par(150, 0.0))
io = K.info_letra(*par(40, 0.0))
chk("info_letra: nube estándar deja ~0,5", i1 is not None and abs(i1["queda"] - 0.5) < 0.03, str(i1))
chk("info_letra: nube 3,5 deja ~0 (< QUEDA_MIN → aviso)", i3 is not None and i3["queda"] < K.QUEDA_MIN, str(i3))
chk("info_letra: estándar NO dispara el aviso", i1 is not None and i1["queda"] >= K.QUEDA_MIN)
chk("info_letra: fondo oscuro = sin veredicto (None)", io is not None and io["queda"] is None, str(io))
chk("info_letra: altura de la letra", i1 is not None and 170 <= i1["y"] <= 190, str(i1))

# ───────────── (6) ventana quieta y tramos sin otro texto animándose ─────────────
a, b = K.ventana_quieta(4.0, 5.0, "--entrada pop")
chk("ventana quieta: recorta la entrada (250 ms + 1 cuadro)", abs(a - (4.25 + 1 / 30)) < 1e-6 and b == 5.0, f"{a} {b}")
a, b = K.ventana_quieta(4.0, 5.0, "--entrada sube --salida baja --salida-ms 300", "UNO\nDOS")
chk("ventana quieta: 2 renglones (+desfase) y salida", abs(a - (4.0 + 0.25 + 0.12 + 1 / 30)) < 1e-6
    and abs(b - (5.0 - 0.3 - 1 / 30)) < 1e-6, f"{a} {b}")
a, b = K.ventana_quieta(4.0, 4.2, "--entrada sube --salida baja")
chk("ventana quieta: muy corta → punto medio", a == b and 4.0 <= a <= 4.2, f"{a} {b}")
chk("ventana quieta: corte = entera", K.ventana_quieta(4.0, 5.0, "--entrada corte") == (4.0, 5.0))
vs = [("ev0", "30", 5.90, 6.83, True, True, [(255, 255, 255)], "--entrada pop"),
      ("ev1", "SEGUNDOS", 6.17, 6.83, True, True, [(255, 255, 255)], "--entrada pop")]
q = K.tramos_quietos(vs)
chk("H68 ad4: «30» no se mide mientras entra «SEGUNDOS»", q[0][0] >= 6.17 + 0.25 + 1 / 30 - 1e-6, str(q))
chk("H68 ad4: «SEGUNDOS» = su ventana quieta", abs(q[1][0] - (6.17 + 0.25 + 1 / 30)) < 1e-6, str(q))

# ───────────── (7) casos REALES (sólo si están en disco; sólo LEE: guardar=False) ─────────────
if "--sin-reales" not in sys.argv:
    raiz = next((r for r in (EDIC.parent, Path.home() / "Downloads") if (r / "FOUNDER").is_dir()), None)
    h68 = raiz / "FOUNDER" / "FOUNDER-H68-R1-REVERTIR" if raiz else None
    h66 = raiz / "FOUNDER" / "FOUNDER-H66-R1-SUPLEMENTO" if raiz else None
    v1 = raiz / "FINAL CLAUDE" / "FOUNDER-H68-R1-REVERTIR-ad2.mp4" if raiz else None
    if h68 and (h68 / "ad2" / "edit" / "final_txt.mp4").exists():
        r = K.medir_pieza(h68, "ad2", guardar=False)
        chk("REAL H68 V2 ad2: sin rojo y sin aviso de sombra", not r["rojo"] and not r.get("avisos_sombra"),
            str(r.get("avisos_sombra")))
        if v1.exists():
            r = K.medir_pieza(h68, "ad2", video=v1, guardar=False)
            chk("REAL V1 entregado ad2 (3,5): aviso SOMBRA DE MÁS medido",
                any("SOMBRA DE MÁS (medido)" in x for x in r.get("avisos_sombra") or []), str(r.get("avisos_sombra")))
        else:
            print("SALTA REAL V1 (no está el entregable)")
    else:
        print("SALTA REAL H68 (no está la pieza)")
    if h66 and (h66 / "ad3" / "edit" / "final_txt.mp4").exists():
        r = K.medir_pieza(h66, "ad3", guardar=False)
        sal = " ".join(t.get("salida_sombra") or t.get("salida") or "" for t in r["textos"])
        chk("REAL H66 ad3 (rojo + 3,5): aviso config con línea + medido",
            any("_edicion.json:" in x and "--sombra-ganancia 3.5" in x for x in r.get("avisos_sombra") or [])
            and any("(medido)" in x for x in r.get("avisos_sombra") or []), str(r.get("avisos_sombra")))
        chk("REAL H66 ad3: la salida es letra blanca en su tercio, sin caja ni ganancia", "letra blanca" in sal
            and not prohibido(sal), sal)
    else:
        print("SALTA REAL H66 (no está la pieza)")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
