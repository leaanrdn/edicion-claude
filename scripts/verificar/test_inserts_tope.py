# -*- coding: utf-8 -*-
"""test_inserts_tope.py — 01-11 (Leandro, reglas/BROLL.md § «INSERTS: su tramo + hasta 2 tramos más»): un INSERT (b-roll
chico sobre el a-roll con la persona en cuadro) queda FUERA del tope 2,2 s de `broll_vs_reglas --solo-duracion` y PUEDE
cruzar el punto; su control es «≤ 3 tramos» (el suyo + 2). El tope SIGUE para b-roll full, planos del split y fondo de
pip/croma. Fixture sintético en tmp: 8 oraciones de 3 palabras de 0,5 s (tramo k = [1,5·k, 1,5·k + 1,45] s); sin audio.
Uso: python scripts/verificar/test_inserts_tope.py   (exit 0 = pasa)

17-11 (Leandro «si, pasalo», ritmo Magic Clean): el b-roll full / split / fondo ya NO tiene tope fijo; su techo es el FIN DE
FRASE (`tope_broll.cruza_frase`). Las formas de 2,5 s (4,0-6,5) tapan habla de 3 oraciones → siguen en rojo, ahora por CRUZA LA
FRASE. Cada pieza lleva antes un full de UNA oración (0,0-1,45) que debe pasar verde (antes gastaba la tolerancia de estirado)."""
import contextlib
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import broll_vs_reglas as BR  # noqa: E402
import tope_broll as TB  # noqa: E402

fallas = []
TEXTO = ["uno", "dos", "tres.", "cuatro", "cinco", "seis.", "siete", "ocho", "nueve.", "diez", "once", "doce.",
         "trece", "catorce", "quince.", "dieciséis", "diecisiete", "dieciocho.", "diecinueve", "veinte", "veintiuno.",
         "veintidós", "veintitrés", "veinticuatro."]
FULL_TOL = {"t0": 0.0, "t1": 1.45, "modo": "full", "clip": "broll/una_oracion.mp4"}   # full de una oración: verde


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra[-900:]}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def pieza(T, p, planos=(), compose=None, post_fx=None, detras=None, extra=None):
    r = T / p
    (r / "edit").mkdir(parents=True)
    words = [{"text": w, "s": i * 0.5, "e": i * 0.5 + 0.45} for i, w in enumerate(TEXTO)]
    (r / "edit" / "timeline.json").write_text(json.dumps({"words": words, "takes": [{"i": 0, "m": "01", "out0": 0}]}),
                                             encoding="utf-8")
    if planos:
        (r / "edit" / "split.json").write_text(json.dumps({"costura_y": 960, "planos": list(planos)}), encoding="utf-8")
        (r / "edit" / "split_modos.json").write_text(json.dumps(
            [{"t0": x["t0"], "t1": x["t1"], "modo": x["modo"], "clip": Path(x["clip"]).name} for x in planos]), encoding="utf-8")
    if compose is not None:
        (r / "edit" / "compose.json").write_text(json.dumps(compose), encoding="utf-8")
    if detras is not None:
        (r / "edit" / "inserts_detras.json").write_text(json.dumps({"inserts": detras}), encoding="utf-8")
    if extra is not None:
        (r / "edit" / "_broll_extra.json").write_text(json.dumps({"tramos": extra}), encoding="utf-8")
    if post_fx is not None:
        ej = T / "_edicion.json"
        ed = json.loads(ej.read_text(encoding="utf-8")) if ej.exists() else {}
        ed[p] = {"post_fx": post_fx}
        ej.write_text(json.dumps(ed), encoding="utf-8")


def gate(T, p):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = BR.solo_duracion([str(T), p])
    return rc, out.getvalue()


tmp = Path(tempfile.mkdtemp(prefix="test_inserts_tope_"))
try:
    T = tmp / "FOUNDER-HXX-INSERTS"
    # (1) insert de split de 4 s (1,5-5,5) que cruza 2 puntos y abarca 3 tramos → verde, fuera del tope
    pieza(T, "ad1", planos=[{"t0": 1.5, "t1": 5.5, "modo": "insert", "clip": "broll/ins4s.mp4"}])
    # (2) insert de post_fx (insert_recuadro) de 4 tramos (1,5-7,1) → rojo
    pieza(T, "ad2", post_fx=[{"paso": "insert_recuadro", "imagen": "C:/x/lupa.mp4", "desde": 1.5, "hasta": 7.1}])
    # (3) b-roll FULL de 2,5 s que tapa 3 oraciones → rojo (cruza la frase)
    pieza(T, "ad3", planos=[FULL_TOL, {"t0": 4.0, "t1": 6.5, "modo": "full", "clip": "broll/full25.mp4"}])
    # (4) FONDO de pip de 2,5 s (compose a pantalla completa con pips) → rojo; el recuadro chico del mismo compose → insert
    pieza(T, "ad4", planos=[FULL_TOL], compose={
        "pips": [{"src": "pip.mp4", "t0": 3.0, "t1": 12.0}],
        "inserts": [{"src": "fondo25.mp4", "t0": 4.0, "t1": 6.5, "zona": [0, 0, 1080, 1920]},
                    {"src": "recuadro4s.mp4", "t0": 7.5, "t1": 11.5, "zona": [150, 230, 780, 280]}]})
    # (5) plano SPLIT de 2,5 s → rojo
    pieza(T, "ad5", planos=[FULL_TOL, {"t0": 4.0, "t1": 6.5, "modo": "split", "clip": "broll/split25.mp4"}])
    # (6) control: el MISMO 2,5 s como insert de split → verde (y no gasta la tolerancia: el full de 2,4 sigue con ella)
    pieza(T, "ad6", planos=[FULL_TOL, {"t0": 4.0, "t1": 6.5, "modo": "insert", "clip": "broll/ins25.mp4"}])
    # (7) franja de compose a todo el ancho (split de R64-c6) sin pips, 2,5 s → rojo (no es recuadro)
    pieza(T, "ad7", planos=[FULL_TOL], compose={
        "inserts": [{"src": "franja25.mp4", "t0": 4.0, "t1": 6.5, "zona": [0, 1188, 1080, 732]}]})
    # (8) inserts_detras: el par izq/der a la vez (1,5-5,5, 3 tramos) = UN insert verde · otra ventana de 4 tramos → rojo
    pieza(T, "ad8", detras=[{"fuente": "C:/x/a.mp4", "t0": 1.5, "t1": 5.5, "lado": "izq"},
                            {"fuente": "C:/x/b.mp4", "t0": 1.5, "t1": 5.5, "lado": "der"},
                            {"fuente": "C:/x/c.mp4", "t0": 6.0, "t1": 11.9, "lado": "izq"}])
    # (9) `_broll_extra` fondo de croma de 2,5 s → rojo (sigue con tope)
    pieza(T, "ad9", planos=[FULL_TOL], extra=[{"t0": 4.0, "t1": 6.5, "tipo": "fondo", "src": "croma25.mp4"}])
    # (10) card de compose (zona chica pero `card`) → NO es insert, sigue con tope
    pieza(T, "ad10", planos=[FULL_TOL], compose={
        "inserts": [{"src": "card.png", "t0": 4.0, "t1": 6.5, "zona": [100, 300, 700, 300], "card": True}]})

    ts = BR.tramos_pieza(str(T), "ad1")
    chk("(0) fixture: 8 tramos de 3 palabras (una oración cada uno)",
        len(ts["tramos"]) == 8 and all(t["i1"] - t["i0"] == 2 for t in ts["tramos"]), json.dumps(ts["tramos"])[:400])

    rc, s = gate(T, "ad1")
    chk("(1) insert de 4 s que cruza el punto (3 tramos) → verde, fuera del tope",
        rc == 0 and "!!" not in s and "ad1 1.50-5.50 insert 4.00 s · 3 tramo(s)" in s and "ad1: 0 b-roll" in s, s)
    rc, s = gate(T, "ad2")
    chk("(2) insert de 4 tramos (post_fx insert_recuadro) → rojo", rc == 1 and "!! ad2 1.50-7.10 insert abarca 4 tramos > 3" in s, s)
    rc, s = gate(T, "ad3")
    chk("(3) b-roll FULL de 2,5 s que tapa 3 oraciones → rojo CRUZA LA FRASE", rc == 1 and "!! ad3 4.00-6.50 cruza el fin de frase" in s
        and "(full" in s and "ad3 0.00" not in s, s)
    rc, s = gate(T, "ad4")
    chk("(4) FONDO de pip de 2,5 s → rojo · su recuadro chico de 4 s → insert verde",
        rc == 1 and "!! ad4 4.00-6.50 cruza el fin de frase" in s and "(pip" in s and "ad4 7.50-11.50 insert 4.00 s" in s
        and "!! ad4 7.50" not in s, s)
    rc, s = gate(T, "ad5")
    chk("(5) plano SPLIT de 2,5 s → rojo", rc == 1 and "!! ad5 4.00-6.50 cruza el fin de frase" in s and "(split" in s, s)
    rc, s = gate(T, "ad6")
    chk("(6) el mismo 2,5 s como INSERT → verde (puede cruzar el punto) y el full de una oración también",
        rc == 0 and "!!" not in s and "ad6: 1 b-roll" in s, s)
    rc, s = gate(T, "ad7")
    chk("(7) franja de compose a todo el ancho (split) de 2,5 s → rojo", rc == 1 and "!! ad7 4.00-6.50" in s, s)
    rc, s = gate(T, "ad8")
    chk("(8) inserts_detras: par a la vez = 1 insert verde · ventana de 4 tramos → rojo",
        rc == 1 and s.count("ad8 1.50-5.50 insert") == 1 and "!! ad8 6.00-11.90 insert abarca 4 tramos" in s
        and "2 insert(s) fuera del tope · 1 > 3 tramos" in s, s)
    rc, s = gate(T, "ad9")
    chk("(9) `_broll_extra` fondo de croma de 2,5 s → rojo", rc == 1 and "!! ad9 4.00-6.50 cruza el fin de frase" in s and "(verde" in s, s)
    rc, s = gate(T, "ad10")
    chk("(10) card de compose (zona chica + card) → NO es insert, sigue con tope", rc == 1 and "!! ad10 4.00-6.50" in s, s)

    # modo completo: B3/B6 no aplican al insert; B6 (cruza el punto) es ROJO para un full desde el 17-11 (sin tope fijo, el
    # fin de frase es el techo); B3 (> 2,6 s) ya no existe
    m1 = BR.medir(str(T), "ad1")
    m3 = BR.medir(str(T), "ad3")
    chk("(11) modo completo: insert sin B6 · full de 2,5 s cruza el punto → ROJO B6 · full de una oración limpio",
        m1[0].get("insert") and not any(r.startswith(("B3", "B6")) for r in m1[0]["rojos"])
        and not any(a.startswith("B6") for a in m1[0]["avisos"])
        and any(r.startswith("B6") for r in m3[1]["rojos"]) and not m3[1].get("insert")
        and not m3[0]["rojos"] and not any(r.startswith("B3") for x in m3 for r in x["rojos"]), f"{m1} {m3}")

    # PLANEADOR: entra en «cuatro» (palabra 3, tramo 1) → su tramo + 1 por default (sale tras «nueve.»), + 2 a pedido
    v1 = BR.ventana_insert(str(T), "ad1", 3, ts=ts, ocupados=[])
    v2 = BR.ventana_insert(str(T), "ad1", 3, mas=2, ts=ts, ocupados=[])
    v9 = BR.ventana_insert(str(T), "ad1", 3, mas=9, ts=ts, ocupados=[])
    chk("(12) planeador: default su tramo + 1 · --tramos-mas 2 → + 2 · más de 2 se recorta a 2",
        v1["mas_dado"] == 1 and v1["k0"] == 1 and v1["k1"] == 2 and abs(v1["t1"] - 4.5) < 0.04 and abs(v1["t0"] - 1.433) < 0.04
        and v2["mas_dado"] == 2 and abs(v2["t1"] - 6.0) < 0.04 and v9["mas_dado"] == 2, f"{v1} {v2} {v9}")
    vo = BR.ventana_insert(str(T), "ad1", 3, mas=2, ts=ts, ocupados=[(5.0, 6.5, "full broll/x.mp4")])
    chk("(13) planeador: el tramo siguiente OCUPADO por otro b-roll → no se extiende ahí y lo dice",
        vo["mas_dado"] == 1 and any("no se extiende" in a for a in vo["avisos"]), f"{vo}")
    chk("(14) la ventana del planeador (+2) pasa el gate (= 3 tramos, el máximo)",
        len(TB.tramos_de_ventana(ts["tramos"], ts["words"], v2["t0"], v2["t1"])) == TB.TRAMOS_INSERT_MAX, f"{v2}")
    chk("(15) zona_es_recuadro: recuadro sí · pantalla completa / franja / sin zona no",
        TB.zona_es_recuadro([150, 230, 780, 280]) and not TB.zona_es_recuadro([0, 0, 1080, 1920])
        and not TB.zona_es_recuadro([0, 1188, 1080, 732]) and not TB.zona_es_recuadro(None))
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{'OK' if not fallas else 'FALLAN ' + str(len(fallas))} test_inserts_tope")
sys.exit(1 if fallas else 0)
