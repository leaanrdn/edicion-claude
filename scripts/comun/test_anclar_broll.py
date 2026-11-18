# -*- coding: utf-8 -*-
"""test_anclar_broll.py — F2 (03-11): el que compone ancla el b-roll al cuadro y al corte (scripts/comun/anclar_broll.py).

    python scripts/comun/test_anclar_broll.py        (sale 0 si todo pasa)
"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anclar_broll as AB  # noqa: E402

TL = {"takes": [{"i": 0, "out0": 0.0, "out1": 3.0, "cut0": 0.0, "frames": 90, "removed": []},
                {"i": 1, "out0": 3.0, "out1": 8.0, "cut0": 0.0, "frames": 150, "removed": [[1.0, 1.5]]}],
      "words": [{"text": "uno", "s": 0.1, "e": 1.0}, {"text": "dos", "s": 1.1, "e": 2.9},
                {"text": "tres", "s": 3.1, "e": 3.9}, {"text": "cuatro", "s": 4.05, "e": 5.5}, {"text": "cinco", "s": 5.6, "e": 7.98}]}


def _edit(planos, inserts=None):
    d = Path(tempfile.mkdtemp()) / "ad1" / "edit"
    d.mkdir(parents=True)
    (d / "timeline.json").write_text(json.dumps(TL), encoding="utf-8")
    (d / "split.json").write_text(json.dumps({"planos": planos}), encoding="utf-8")
    if inserts is not None:
        (d / "compose.json").write_text(json.dumps({"inserts": inserts, "pips": []}), encoding="utf-8")
    return d


def test_grilla_cabeza_y_corte():
    P = [{"t0": 0.2, "t1": 1.433, "modo": "full", "clip": "a.mp4"}, {"t0": 1.433, "t1": 2.95, "modo": "full", "clip": "b.mp4"}]
    e = _edit(P)
    notas = AB.anclar_split(e, P, fin=8.0, dur_clip=lambda x: 10.0)
    assert P[0]["t0"] == 0, notas                       # 0,2 s de a-roll en la cabeza = micro-plano → el b-roll arranca en 0
    assert abs(P[0]["t1"] - 43 / 30) < 1e-4, notas      # 1,433 → cuadro 43 exacto
    assert abs(P[1]["t1"] - 3.0) < 1e-4, notas          # sale 1,5 cuadros ANTES del corte de toma 3,0 → cubre el corte


def test_solape_con_verde_y_material():
    P = [{"t0": 5.0, "t1": 6.0, "modo": "full", "clip": "c.mp4", "in": 9.5}]
    e = _edit(P, [{"t0": 4.2, "t1": 5.0333, "src": "v.mp4", "zona": [0, 0, 1080, 1920]}])
    notas = AB.anclar_split(e, P, fin=8.0, dur_clip=lambda x: 10.0)
    assert abs(P[0]["t0"] - 151 / 30) < 1e-4, notas     # pisaba 1 cuadro al verde → comparte su borde (sin micro-plano)
    assert P[0]["in"] + (P[0]["t1"] - P[0]["t0"]) <= 10.0 - 1 / 30 + 1e-3, notas   # el clip alcanza (no asoma a-roll)


def test_compose_preroll():
    C = {"inserts": [{"t0": 0.0, "t1": 1.8333, "src": "v.mp4", "src_t0": 0.0, "zona": [0, 0, 1080, 1920]}],
         "pips": [{"t0": 0.0, "t1": 1.833, "src": "f.mp4", "src_t0": 0.0}]}
    e = _edit([], C["inserts"])
    AB.dur_ffprobe = lambda p: 6.0
    AB.anclar_compose(e, C, fin=8.0)
    assert abs(C["inserts"][0]["src_t0"] - 2 / 30) < 1e-3, C   # pre-roll de 2 cuadros (marco_pip lo necesita)
    assert abs(C["pips"][0]["t1"] - 55 / 30) < 1e-4, C


def test_split_full_comparten_borde_en_un_recorte():
    # R4-ANG ad10 (render en sombra 03-11): split → full pegados DESPUÉS de un recorte. El full tiene que entrar en el corte y
    # el split salir con él: si sólo se mueve el full, «plano N se pisa» y split_aroll no compone ningún b-roll.
    P = [{"t0": 3.4, "t1": 4.0333, "modo": "split", "clip": "a.mp4"}, {"t0": 4.0333, "t1": 5.5, "modo": "full", "clip": "b.mp4"}]
    e = _edit(P)
    notas = AB.anclar_split(e, P, fin=8.0, dur_clip=lambda x: 10.0)
    assert P[1]["t0"] <= 4.0 + 1e-4, notas                  # el full cubre el recorte de 4,0
    assert abs(P[0]["t1"] - P[1]["t0"]) < 1e-4, notas       # mismo borde: ni solape ni micro-plano


def test_compose_pip_pegado_se_mueve_con_el_insert():
    # H35 ad9 (render en sombra 03-11, tras el merge de F2): insert + pip (pantalla verde) entran juntos 1 cuadro después del
    # corte de toma. El corte mueve el insert al cuadro del corte: si el pip se queda, hay 1 cuadro de b-roll solo (CUADRO INTRUSO).
    AB.dur_ffprobe = lambda p: 6.0
    C = {"inserts": [{"t0": 3.0333, "t1": 4.5, "src": "v.mp4", "src_t0": 0.1, "zona": [0, 0, 1080, 1920]}],
         "pips": [{"t0": 3.0333, "t1": 4.5, "src": "f.mp4", "src_t0": 3.0333}]}
    notas = AB.anclar_compose(_edit([], C["inserts"]), C, fin=8.0)
    assert abs(C["inserts"][0]["t0"] - 3.0) < 1e-4, (notas, C)                   # cubre el corte (cuadro 90)
    assert abs(C["pips"][0]["t0"] - 3.0) < 1e-4, (notas, C)                      # la persona entra en el MISMO cuadro
    assert abs(C["pips"][0]["src_t0"] - 3.0) < 1e-4, (notas, C)                  # y sigue al a-roll (src_t0 = t0)


def test_sin_tope_fijo_cabeza_035():
    # 17-11 (ritmo Magic Clean): sin tope fijo de 2,2 s; 0,30 s de cara en la cabeza (< 0,35) → el b-roll arranca en 0
    P = [{"t0": 0.3, "t1": 2.95, "modo": "full", "clip": "a.mp4"}]
    e = _edit(P)
    notas = AB.anclar_split(e, P, fin=8.0, dur_clip=lambda x: 10.0)
    assert P[0]["t0"] == 0, notas
    assert P[0]["t1"] >= 2.95 - 1e-4, notas                  # y cubre el corte de 3,0 aunque pase de 2,2 s


def test_destello_entre_brolls_045():
    # 17-11: un hueco de cara < 0,45 s entre dos b-roll se cubre (comparten borde); con 0,50 s la cara queda
    P = [{"t0": 5.6, "t1": 6.2, "modo": "full", "clip": "a.mp4"}, {"t0": 6.6, "t1": 7.5, "modo": "full", "clip": "b.mp4"}]
    notas = AB.anclar_split(_edit(P), P, fin=8.0, dur_clip=lambda x: 10.0)
    assert abs(P[0]["t1"] - P[1]["t0"]) < 1e-4, notas
    Q = [{"t0": 5.6, "t1": 6.2, "modo": "full", "clip": "a.mp4"}, {"t0": 6.7, "t1": 7.5, "modo": "full", "clip": "b.mp4"}]
    notas = AB.anclar_split(_edit(Q), Q, fin=8.0, dur_clip=lambda x: 10.0)
    assert abs(Q[0]["t1"] - 6.2) < 1e-4 and abs(Q[1]["t0"] - 6.7) < 1e-4, notas


def test_caminando_sigue_con_tope():
    # 17-11: la persona caminando sigue con 2,0 s (Leandro 08-10): cerrar el hueco no la estira por encima
    P = [{"t0": 4.3, "t1": 6.2, "modo": "full", "clip": "Man_walking.mp4"}, {"t0": 6.6, "t1": 7.5, "modo": "full", "clip": "b.mp4"}]
    notas = AB.anclar_split(_edit(P), P, fin=8.0, dur_clip=lambda x: 10.0)
    assert P[0]["t1"] - P[0]["t0"] <= 2.0 + 0.04 + 1e-6 and abs(P[1]["t0"] - P[0]["t1"]) < 1e-4, notas   # el otro entra antes


if __name__ == "__main__":
    fallas = 0
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            try:
                f(); print(f"ok  {n}")
            except AssertionError as ex:
                fallas += 1; print(f"FALLA {n}: {ex}")
    sys.exit(1 if fallas else 0)
