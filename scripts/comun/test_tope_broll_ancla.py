# -*- coding: utf-8 -*-
"""test_tope_broll_ancla.py — 17-11 (Leandro «si, pasalo»): el b-roll del a-roll dura lo que se tarda en decir sus palabras ancla
(ritmo Magic Clean v6, `Downloads/MAGIC-CLEAN/_MEDICION/editar_magic.py` L590-596). Reemplaza el tope fijo 2,2 / 2,6 s del 10-10.

Casos sacados de la v6 (`edit/prueba/_overlays.json`): «el inodoro» 0,56 s · B36 «un cepillo premium y tres trapitos…» 3,32 s ·
acción con piso 2,2 s recortado por el fin de frase · hueco de cara < 0,45 s cubierto · persona caminando sigue con 2,0 s.

    python -P scripts/comun/test_tope_broll_ancla.py        (sale 0 si todo pasa)
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tope_broll as TB  # noqa: E402


def W(*ps):
    """palabras [(texto, s, e)] → [{text, s, e}]"""
    return [{"text": t, "s": s, "e": e} for t, s, e in ps]


# «Limpié el inodoro. …» — la palabra ancla «el inodoro» (10,04-10,46) dura 0,42 s de habla
FRASE_CORTA = W(("Limpié", 9.40, 9.98), ("el", 10.04, 10.12), ("inodoro.", 10.14, 10.46), ("Y", 10.80, 10.90), ("listo.", 10.92, 11.30))
# B36: «un cepillo premium y tres trapitos de microfibra» 5,04-8,22 → 3,32 s en pantalla
LARGA = W(("Trae", 4.50, 4.98), ("un", 5.04, 5.14), ("cepillo", 5.16, 5.70), ("premium", 5.74, 6.30), ("y", 6.34, 6.40),
          ("tres", 6.44, 6.80), ("trapitos", 6.84, 7.40), ("de", 7.44, 7.52), ("microfibra.", 7.56, 8.22), ("Nada", 8.60, 9.00))
# acción: «Lo rocío y» (1,04-1,90) + resto de la frase: el fin de frase cae en «ya.» 2,50 → techo 2,60
ACCION_CORTA = W(("Lo", 1.04, 1.20), ("rocío", 1.24, 1.70), ("y", 1.74, 1.90), ("ya.", 2.10, 2.50), ("Después", 2.90, 3.40))
# la misma acción con una frase larga (fin 4,90): el piso 2,2 s se aplica entero
ACCION_LARGA = W(("Lo", 1.04, 1.20), ("rocío", 1.24, 1.70), ("y", 1.74, 1.90), ("queda", 2.00, 2.60), ("brillando", 2.64, 3.40),
                 ("como", 3.44, 3.80), ("nuevo", 3.84, 4.30), ("siempre.", 4.34, 4.90), ("Fin", 5.30, 5.60))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


# ── 1 · constantes de la regla (una sola fuente) ─────────────────────────────────────────────────────────────────────
chk("márgenes −0,04 / +0,10 · piso acción 2,2 · piso 0,5 · destellos 0,45 / 0,35",
    (TB.MARGEN_IN_S, TB.MARGEN_OUT_S, TB.ACCION_MIN_S, TB.PISO_BROLL_S, TB.DESTELLO_ENTRE_S, TB.DESTELLO_BORDE_S)
    == (0.04, 0.10, 2.2, 0.5, 0.45, 0.35))

# ── 2 · ventana anclada a las palabras ─────────────────────────────────────────────────────────────────────────────
a, b = TB.ventana_ancla(FRASE_CORTA, 1, 2)
chk("«el inodoro» → 0,56 s (10,00-10,56): un plano corto vale", abs(a - 10.00) < 1e-6 and abs(b - 10.56) < 1e-6, f"{a}-{b}")
a, b = TB.ventana_ancla(LARGA, 1, 8)
chk("B36 «un cepillo … microfibra» → 3,32 s sin tope fijo", abs((b - a) - 3.32) < 1e-6, f"{a}-{b} = {b - a:.2f}")
a, b = TB.ventana_ancla(ACCION_CORTA, 0, 2, accion=True)
chk("acción en frase corta: el piso 2,2 s se corta en el fin de frase (2,60) → 1,6 s",
    abs(a - 1.00) < 1e-6 and abs(b - 2.60) < 1e-6, f"{a}-{b}")
a, b = TB.ventana_ancla(ACCION_LARGA, 0, 2, accion=True)
chk("acción en frase larga: piso 2,2 s, borde en la salida de la palabra que lo alcanza («brillando», pegada a «como» → 3,47)",
    abs(a - 1.00) < 1e-6 and b - a >= 2.2 - 1e-6 and abs(b - 3.47) < 1e-6, f"{a}-{b}")
a, b = TB.ventana_ancla(FRASE_CORTA, 2, 2)
chk("ancla de 0,32 s al final de la frase: el piso 0,5 no la saca del punto (el fin de frase manda → 10,56)",
    abs(a - 10.10) < 1e-6 and abs(b - 10.56) < 1e-6, f"{a}-{b}")
a, b = TB.ventana_ancla(LARGA, 4, 4)
chk("ancla de 0,06 s («y») en mitad de frase: piso 0,5 → sale en la primera palabra que lo alcanza («tres», 6,87)",
    abs(a - 6.30) < 1e-6 and abs(b - 6.87) < 1e-6, f"{a}-{b}")
a, b = TB.ventana_ancla(W(("dale", 1.0, 1.60), ("que", 1.62, 1.90)), 0, 0)
chk("la salida no se mete en la palabra siguiente pegada (≤ su inicio + 0,03)", abs(b - 1.65) < 1e-6, f"{a}-{b}")

# ── 3 · destellos de cara ────────────────────────────────────────────────────────────────────────────────────────────
v = [{"t0": 1.0, "t1": 2.0}, {"t0": 2.40, "t1": 3.0}, {"t0": 3.50, "t1": 4.0}]
TB.cubrir_destellos(v, fin=10.0)
chk("hueco de cara de 0,40 s entre dos b-roll → cubierto (comparten borde)", abs(v[0]["t1"] - 2.40) < 1e-6, str(v[0]))
chk("hueco de 0,50 s → la cara queda", abs(v[1]["t1"] - 3.0) < 1e-6, str(v[1]))
v = [{"t0": 0.30, "t1": 1.0}, {"t0": 5.0, "t1": 9.70}]
TB.cubrir_destellos(v, fin=10.0)
chk("0,30 s de cara en la cabeza / la cola (< 0,35) → el b-roll llega al borde", v[0]["t0"] == 0.0 and v[1]["t1"] == 10.0, str(v))

# ── 4 · fin de frase ─────────────────────────────────────────────────────────────────────────────────────────────────
chk("b-roll dentro de una oración → no cruza", TB.cruza_frase(5.0, 8.32, LARGA) is None)
chk("b-roll que tapa habla de dos oraciones → CRUZA_FRASE", TB.cruza_frase(10.0, 11.0, FRASE_CORTA) is not None,
    str(TB.cruza_frase(10.0, 11.0, FRASE_CORTA)))
chk("salida +0,10 en la pausa del punto (sin tocar la oración siguiente) → no cruza", TB.cruza_frase(10.0, 10.56, FRASE_CORTA) is None)

# ── 5 · topes que siguen ─────────────────────────────────────────────────────────────────────────────────────────────
chk("anclado: un b-roll de 3,3 s NO excede (no hay tope fijo)", not TB.excede(3.3, "cepillo_premium.mp4", "", anclado=True))
chk("anclado: persona CAMINANDO de 2,3 s sigue excediendo (2,0 s, Leandro 08-10)",
    TB.excede(2.3, "Man_walking_toward_camera.mp4", "", anclado=True))
chk("sin anclar (VO / slideshow / placas): el tope 2,2 s no cambia", TB.excede(2.3, "x.mp4", "") and TB.TOPE_SIN_ANCLA_S == 2.2)
chk("tope_para anclado = None salvo caminando", TB.tope_para("x.mp4", "", anclado=True) is None
    and TB.tope_para("walk.mp4", "", anclado=True) == TB.TOPE_CAMINANDO_S)

# ── 6 · acción ───────────────────────────────────────────────────────────────────────────────────────────────────────
chk("es_accion: lo declarado manda", TB.es_accion("x.mp4", "una mano rocía", declarado=False) is False
    and TB.es_accion("x.mp4", "", declarado=True) is True)
chk("es_accion: por la descripción (rocía / aplica / gotero)", TB.es_accion("x.mp4", "una mujer rocía el espejo")
    and TB.es_accion("x.mp4", "mano que aplica gotas con el gotero bajo la lengua"))
chk("es_accion: un plano quieto no es acción", not TB.es_accion("frasco_real.mp4", "frasco sobre la mesa, luz cálida"))

# ── 7 · rachas (> 3 b-roll seguidos) ──────────────────────────────────────────────────────────────────────────────────
_v = lambda *ts: [{"t0": a, "t1": b} for a, b in ts]  # noqa: E731
chk("racha: 4 pegados = 1 racha de 4", TB.rachas(_v((0, 1), (1, 2), (2, 3), (3, 4))) == [(0, 4, 4)])
chk("racha: 3 pegados no es racha", TB.rachas(_v((0, 1), (1, 2), (2, 3))) == [])
chk("racha: con cara en el medio (hueco 0,5 s) no es racha", TB.rachas(_v((0, 1), (1, 2), (2.5, 3), (3, 4))) == [])
# H75 ad4 (17-11): el plan y el plano FIJO de split.json son el MISMO b-roll en el mismo lugar → no cuenta doble
chk("racha: plan + plano FIJO superpuestos (mismo lugar) no cuentan doble",
    TB.rachas(_v((1.37, 2.43), (1.43, 2.50), (2.43, 4.17), (2.57, 4.17))) == []
    and TB.rachas(_v((26.00, 27.00), (26.03, 27.00), (27.00, 28.20), (27.00, 28.20))) == [])
# 23-10 (Leandro «b-rolls en split: NO, no cuenta»): con la persona en cuadro (split / verde / verde-esq) no es racha ni tapa la cara
_s = [{"t0": 0, "t1": 1, "formato": "full"}, {"t0": 1, "t1": 2, "formato": "split"}, {"t0": 2, "t1": 3, "formato": "full"},
      {"t0": 3, "t1": 4, "modo": "split"}, {"t0": 4, "t1": 5, "formato": "verde-esq"}]
chk("racha: los b-roll en split / verde (persona en cuadro) no cuentan", TB.rachas(_s) == [])
chk("cobertura: sólo cuenta el b-roll que tapa a la persona (full)", abs(TB.cobertura(_s, 10.0) - 0.2) < 1e-6)

# 17-11 (Leandro «se puede»): en una ENUMERACIÓN valen > 3 b-roll seguidos — Magic Clean v6 7,20-15,02 (6 seguidos, 7,8 s)
_pal = lambda txt, t, d=0.3: [{"text": x, "s": round(t + i * d, 2), "e": round(t + i * d + d - 0.02, 2)}  # noqa: E731
                              for i, x in enumerate(txt.split())]
_Wm = _pal("el horno negro de grasa la campana sin tocar desde el verano y abajo de la bacha, cinco productos distintos "
           "y ninguno servía, hasta que apareció Magic Clean.", 7.34)
_vm = _v((7.20, 8.64), (8.62, 10.60), (10.60, 11.74), (11.72, 13.10), (13.08, 14.11), (14.11, 15.02))
_enu = []
chk("racha: enumeración en UNA oración (Magic Clean v6, 6 seguidos) no avisa y queda anotada como enumeración",
    TB.rachas(_vm, W=_Wm, enumeraciones=_enu) == [] and len(_enu) == 1 and _enu[0][2] == 6)
chk("racha: sin palabras (W) se avisa igual que antes", TB.rachas(_vm) == [(7.20, 15.02, 6)])
_Wc = _pal("Cansancio. Mareos. Zumbido. Y ese insomnio que no te deja en paz.", 0.0, 0.5)
chk("racha: oraciones cortas en tira («Cansancio. Mareos. Zumbido.») = enumeración",
    TB.rachas(_v((0, 0.5), (0.5, 1.0), (1.0, 1.5), (1.5, 6.0)), W=_Wc) == [])
_Wl = _pal("Las células del oído interno pierden la sangre que necesitan para funcionar bien todos los días "
           "y el cerebro llena ese silencio con un ruido que no para nunca.", 0.0)
chk("racha: una oración larga que EXPLICA (sin comas) no es enumeración → avisa",
    len(TB.rachas(_v((0, 2), (2, 4), (4, 6), (6, 8.2)), W=_Wl)) == 1)
_Wd = _pal("Hace años que tengo este zumbido en los dos oídos todas las noches. Probé gotas y pastillas que me "
           "recomendaron en la farmacia del barrio.", 0.0)
chk("racha: dos oraciones largas no son enumeración → avisa",
    len(TB.rachas(_v((0, 2), (2, 3.9), (3.9, 5.5), (5.5, 7.0)), W=_Wd)) == 1)

# ── 8 · borde de b-roll que PARTE una palabra (tramos_minipausa --alarma, 17-11) ─────────────────────────────────────
_W = [{"text": "lo", "s": 17.02, "e": 17.20}, {"text": "que", "s": 17.20, "e": 17.42},
      {"text": "necesitan.", "s": 17.42, "e": 17.96}, {"text": "Cada", "s": 18.18, "e": 18.32}]
chk("parte_palabra: H75 ad4 sale en 17,60 = parte «necesitan.» (aunque la «t» haga una minipausa en la onda)",
    (TB.parte_palabra(17.60, _W) or {}).get("text") == "necesitan.")
chk("parte_palabra: en el hueco entre dos oraciones (18,06) no parte nada", TB.parte_palabra(18.06, _W) is None)
chk("parte_palabra: a ±0,08 s del borde de la palabra cuenta como borde",
    TB.parte_palabra(17.46, _W) is None and TB.parte_palabra(17.90, _W) is None)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
