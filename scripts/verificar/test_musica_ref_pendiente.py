# -*- coding: utf-8 -*-
"""«!! MÚSICA: N referencias sin medir» sólo donde se puede actuar (Ola 1 · ítem 5, revisión real 14-11 B.7).

    python -P -X utf8 scripts/verificar/test_musica_ref_pendiente.py

CASO REAL: H74 — `_referencias/keWQXADKt2augKYk.mp4` sin `_musica.json` y las 6 piezas con "music" propia en
`_edicion.json` (montón o ""). `editar.py` imprimía el aviso en CADA corrida y la medición no podía cambiar nada
(la "music" de la pieza gana). Se reproduce en una copia temporal (el `_edicion.json` real + la referencia por hard
link), así el test sigue midiendo el caso aunque la referencia real ya esté medida.

  E1  H74 tal cual (todas con "music") → `editar.aviso_musica_referencias` no imprime nada
  E2  si UNA pieza de la corrida no tiene "music" → el aviso sale y nombra esa pieza (no se afloja)
  P1  `prellenar_edicion.calcular` con una pieza sin "music" y refs sin medir → NO le pone una del montón a ciegas
      y avisa UNA vez con el comando (es donde se decide la música)
  M1  la referencia real de H74 quedó medida (`H74/_referencias/_musica.json`)
"""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
H74 = Path(r"C:\Users\user\Downloads\H74")
REF = "keWQXADKt2augKYk.mp4"
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "scripts" / "guion"))
import editar  # noqa: E402
import prellenar_edicion as PE  # noqa: E402


def tanda_tmp(tmp, sin_music=()):
    t = tmp / "H74"; (t / "_referencias").mkdir(parents=True)
    try:
        os.link(H74 / "_referencias" / REF, t / "_referencias" / REF)
    except OSError:
        shutil.copy2(H74 / "_referencias" / REF, t / "_referencias" / REF)
    ed = json.loads((H74 / "_edicion.json").read_text(encoding="utf-8"))
    for p in sin_music:
        ed[p].pop("music", None)
    (t / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    return t, ed


def piezas_de(ed):
    return sorted(k for k, v in ed.items() if not k.startswith("_") and isinstance(v, dict))


def salida_editar(t, ed):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        editar.aviso_musica_referencias(t, editar.Cfg(t), piezas_de(ed))
    return buf.getvalue()


def main():
    res = []
    tmp = Path(tempfile.mkdtemp(prefix="test_musica_ref_"))
    try:
        t, ed = tanda_tmp(tmp / "e1")
        out = salida_editar(t, ed)
        res.append((not out.strip(), "E1 H74 (todas con \"music\"): editar no avisa"
                    + (f"\n          imprimió: {out.strip()[:160]}" if out.strip() else "")))
        t, ed = tanda_tmp(tmp / "e2", sin_music=("ad4",))
        out = salida_editar(t, ed)
        res.append(("sin medir" in out and "ad4" in out and editar.IMPORTA.search(out) is not None,
                    "E2 ad4 sin \"music\": el aviso sale y nombra ad4"
                    + (f"\n          imprimió: {out.strip()[:200] or '(nada)'}")))
        t, ed = tanda_tmp(tmp / "p1", sin_music=("ad4",))
        agrega, avisos = PE.calcular("H74", t, json.loads(json.dumps(ed)), ["ad4"], False,
                                     {"m": {"ad4": ("Funky Day.WAV", "alegre")}})
        puso = (agrega.get("ad4") or {}).get("music")
        av = [a for a in avisos if "sin medir" in a]
        res.append((puso is None and len(av) == 1,
                    f"P1 prellenar: ad4 sin música del montón a ciegas (puso {puso and puso[0]!r}) "
                    f"y 1 aviso con el comando ({len(av)})" + (f"\n          {av[0][:200]}" if av else "")))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    res.append(((H74 / "_referencias" / "_musica.json").exists(), "M1 la referencia real de H74 quedó medida"))
    for ok, msg in res:
        print(f"  {'✓' if ok else '✗'} {msg}")
    print("\n" + "=" * 60)
    if all(ok for ok, _ in res):
        print("OK — el aviso de música sale sólo donde se puede actuar.")
        return 0
    print("!! FALLA — ver arriba.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
