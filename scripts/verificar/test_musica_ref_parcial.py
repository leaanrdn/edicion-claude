# -*- coding: utf-8 -*-
"""Referencia con música PARCIAL → la réplica va SIN música de fondo (Leandro 16-11, H77).

    python -P -X utf8 scripts/verificar/test_musica_ref_parcial.py

Forma copiada de `scripts/verificar/test_musica_ref_pendiente.py` (tanda temporal + editar/prellenar reales).

CASO REAL: H77 (VELIA). `musica_referencias.py` midió las refs 1 (0,43 de los tramos con «Music»), 4 (0,29) y
5 (0,17) como «⚠ PARCIAL» pero igual puso su pista sin voz ENTERA en `piezas` → cama de toda la pieza. Medido 16-11
(HERRAMIENTA D): en la MEZCLA original el AST da «Music» 0,00-0,01 en TODOS los tramos de 1/4/5 (la 6: 0,24-0,40);
la pista «sin voz» de 1/4 es rumble < 120 Hz + vasos/cubiertos, la de 5 hielo/vidrio + VOZ FILTRADA de la ref
(Whisper medium sin prompt: 177 palabras, 82 = la mezcla a ±1,5 s). Leandro: ad1 «corregir musica de fondo del
ad1. quitalo» · ad5 «quitar musica de fondo que le pusiste. dejarlo sin musica de fondo H77-ad5».
Se reproduce en una copia temporal (el `_musica.json` y `_edicion.json` reales de H77; nada se escribe en H77).

  E1  `editar.Cfg.get(p, "music")` sin "music" propia: ad1 → "" · ad5 → "" · ad6 → `referencias/H77-6.wav`
  E2  ad4 (0,29) → "" (qué le pasaría a ad4 con la regla; H77/ad4 NO se toca)
  P1  `prellenar_edicion.calcular`: ad1/ad5 → "music": "" (ni la pista parcial ni una del montón) · ad6 → su pista
  F1  ficha con el `_edicion.json` real (ad1 "music": "") → dice SIN música, no ofrece `H77-1.wav` como «la de SU ref»
  F2  ficha sin "music" propia → ad1 SIN música (ref parcial) · ad6 → `H77-6.wav`
  M1  `comun/musica_ref_pendiente.piezas_musica` (la regla, UNA vez) → ad1/ad4/ad5 "" · ad6 su pista; y
      `musica_referencias.py` arma `piezas` con ella (un `_musica.json` nuevo ya sale bien)
"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
H77 = Path(r"C:\Users\user\Downloads\H77")
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "scripts" / "guion"))
import editar  # noqa: E402
import ficha_pieza as FP  # noqa: E402
import prellenar_edicion as PE  # noqa: E402
from comun import musica_ref_pendiente as MRP  # noqa: E402

PISTA6 = "referencias/H77-6.wav"


def tanda_tmp(tmp, sin_music=()):
    t = tmp / "H77"; (t / "_referencias").mkdir(parents=True)
    shutil.copy2(H77 / "_referencias" / "_musica.json", t / "_referencias" / "_musica.json")
    ed = json.loads((H77 / "_edicion.json").read_text(encoding="utf-8"))
    for p in sin_music:
        ed[p].pop("music", None)
        ed[p].pop("music_pedido", None)
    (t / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    return t, ed


def linea_musica(T, p, t, ed):
    with contextlib.redirect_stdout(io.StringIO()):
        L = FP.decisiones_auto(T, p, t, {}, ed)
    return next((x for x in L if x.startswith("- **Música:**")), "(sin línea de música)")


def main():
    res = []
    tmp = Path(tempfile.mkdtemp(prefix="test_musica_parcial_"))
    try:
        t, ed = tanda_tmp(tmp / "e", sin_music=("ad1", "ad5"))
        cfg = editar.Cfg(t)
        got = {p: cfg.get(p, "music") for p in ("ad1", "ad4", "ad5", "ad6")}
        res.append((got["ad1"] == "" and got["ad5"] == "" and got["ad6"] == PISTA6,
                    f"E1 editar sin \"music\" propia: ad1 {got['ad1']!r} · ad5 {got['ad5']!r} · ad6 {got['ad6']!r}"))
        res.append((got["ad4"] == "", f"E2 ad4 (ref 0,29 parcial) → {got['ad4']!r} (esperado \"\": sin música)"))

        t, ed = tanda_tmp(tmp / "p", sin_music=("ad1", "ad5", "ad6"))
        with contextlib.redirect_stdout(io.StringIO()):
            agrega, _ = PE.calcular("H77", t, json.loads(json.dumps(ed)), ["ad1", "ad5", "ad6"], False,
                                    {"m": {p: ("Funky Day.WAV", "alegre") for p in ("ad1", "ad5", "ad6")}})
        puso = {p: ((agrega.get(p) or {}).get("music") or (None,))[0] for p in ("ad1", "ad5", "ad6")}
        res.append((puso["ad1"] == "" and puso["ad5"] == "" and puso["ad6"] == PISTA6,
                    f"P1 prellenar: ad1 {puso['ad1']!r} · ad5 {puso['ad5']!r} · ad6 {puso['ad6']!r}"))

        t, ed = tanda_tmp(tmp / "f1")                       # _edicion.json real: ad1 "music": "" (pedido de Leandro)
        ln = linea_musica("H77", "ad1", t, ed)
        res.append(("SIN música" in ln and "H77-1.wav` = la de SU" not in ln, f"F1 ficha ad1 (\"music\": \"\"): {ln[:150]}"))
        t, ed = tanda_tmp(tmp / "f2", sin_music=("ad1",))
        l1, l6 = linea_musica("H77", "ad1", t, ed), linea_musica("H77", "ad6", t, ed)
        res.append(("SIN música" in l1 and "H77-1.wav" not in l1.split("·")[0] and PISTA6 in l6,
                    f"F2 ficha sin \"music\": ad1 {l1[:110]}\n          ad6 {l6[:90]}"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    fn = getattr(MRP, "piezas_musica", None)
    mj = json.loads((H77 / "_referencias" / "_musica.json").read_text(encoding="utf-8"))
    pz = fn(mj) if fn else {}
    prod = (REPO / "scripts" / "musica" / "musica_referencias.py").read_text(encoding="utf-8")
    res.append((bool(fn) and [pz.get(p) for p in ("ad1", "ad4", "ad5", "ad6")] == ["", "", "", PISTA6]
                and "MRP.piezas_musica(" in prod,
                f"M1 regla única MRP.piezas_musica → {pz or '(no existe)'} · musica_referencias.py la usa: "
                f"{'MRP.piezas_musica(' in prod}"))
    for ok, msg in res:
        print(f"  {'✓' if ok else '✗'} {msg}")
    print("\n" + "=" * 60)
    if all(ok for ok, _ in res):
        print("OK — referencia con música parcial → la réplica va SIN música de fondo.")
        return 0
    print("!! FALLA — ver arriba.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
