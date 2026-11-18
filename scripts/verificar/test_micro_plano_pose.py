# -*- coding: utf-8 -*-
"""Prueba del gate `micro_plano` con el corte de PAUSA INTERNA (salto de pose / flash de 1-7 cuadros antes de un corte).

    python -P scripts/verificar/test_micro_plano_pose.py

⛔ POR QUÉ EXISTE (18-11, H77 ad3 V2 «corte bug en 0:41», Leandro): 7 cuadros de otra pose (vaso levantado) entre la pausa
interna recortada de c3-PRODUCTO-4 y la costura; el V3 entregado conserva 1 cuadro (41,800 s). `micro_plano` sólo
contaba cortes de toma y bordes de b-roll (la pausa interna no estaba en la lista), scene-detect no ve un salto de
luma 13,8 y `cuadro_intruso` sólo ve A→B→A: los tres verdes. Con el `micro_plano.py` de antes del cambio
(`_backup-motor/2026-11-18-bordes-voz-sub/`) el V3 entregado da «0 micro-plano(s) · OK».

Copié la forma de `scripts/verificar/test_pedazo_cola.py` (chequeo/caso) y los casos reales de `test_cuadro_intruso_fp.py`
(entregables reales; si el archivo ya no está, el caso se SALTEA, no falla).

Casos:
  1. PURO     `cortes_pausa` ubica la pausa de c3-PRODUCTO-4 en el tiempo del entregable (V2 41,775 · V3 41,805)
  2. REAL V2  `_viejos/H77-ad3-V2-respondo.mp4`: la pose salta en 41,775 → micro-plano 41,775-42,000 (7 cuadros)
  3. REAL V3  `H77-ad3.mp4` entregado + su timeline: micro-plano 41,805-41,833 (1 cuadro)
  4. FP       `H77-ad2.mp4` 53,08: pausa a 0,6 cuadros de la costura — el salto es el de la costura → NO rojo
  5. FP       los 6 finales H77-V2: sólo los saltos mirados a ojo (ad1 23,18 · ad3 33,16 / 41,805 / 47,02), nada más
  6. MUESTRA  la tira sale sola, 6 cuadros consecutivos por micro-plano
"""
import json
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comun"))
import micro_plano as MP  # noqa: E402

DL = Path.home() / "Downloads"
FIN = DL / "FINAL CLAUDE" / "H77-V2"
H77 = DL / "H77"
ok = True


def chequeo(bien, nom, detalle):
    global ok
    ok &= bool(bien)
    print(f"  {'✅' if bien else '⛔'} {nom}")
    print(f"       {detalle}")


def saltear(nom, falta):
    print(f"  ·· SALTEADO {nom} (no está {falta})")


tiene = all(hasattr(MP, f) for f in ("cortes_pausa", "difs_luma", "salto_pose", "tira_rojos"))
if not tiene:
    chequeo(False, "micro_plano tiene cortes_pausa/difs_luma/salto_pose/tira_rojos",
            "NO: la pausa interna recortada no entra a la lista de cortes visibles (el corte bug de ad3 pasa verde)")
    print("\n⛔ test_micro_plano_pose FALLA")
    sys.exit(1)

# take 8 del V2 (H77/_logs/build.log: out[38.37-42.00] N=108+1aire) y del V3 (H77/ad3/edit/timeline.json)
T8_V2 = {"m": "c3-PRODUCTO-4__v1_x106", "out0": 38.37, "out1": 42.0, "a1": 5.12,
         "removed": [[0.0, 1.065], [2.99, 3.15], [4.63, 4.925]]}
T8_V3 = {"m": "c3-PRODUCTO-4__v1_x106", "out0": 38.4, "out1": 41.833, "a1": 5.12,
         "removed": [[0.0, 1.065], [2.99, 3.15], [4.63, 5.12]]}

print("1 · PURO: la pausa interna en el tiempo del entregable")
for nom, tk, esp in (("V2", T8_V2, 41.775), ("V3", T8_V3, 41.805)):
    cp = MP.cortes_pausa({"takes": [tk]})
    chequeo(any(abs(x - esp) < 0.002 for x, _ in cp), f"{nom}: pausa [4,63…] de c3-PRODUCTO-4 en {esp:.3f} s",
            f"cortes de pausa: {cp}")

print("2 · REAL V2 (el entregable con el bug, en _viejos)")
v2 = FIN / "_viejos" / "H77-ad3-V2-respondo.mp4"
if v2.exists():
    d2 = MP.difs_luma(v2)
    si, val, base = MP.salto_pose(d2, 41.775, otros=[38.37, 42.0])
    mic = MP.micros_de_cortes([38.37, 41.775, 42.0], MP.dur_video(v2))
    chequeo(si and (41.775, 42.0) in mic, "V2: la pose salta en 41,775 y queda un plano de 7 cuadros hasta la costura",
            f"salto {val:.1f} (normal {base:.1f}) · micro-planos {mic}")
else:
    saltear("V2", v2)

print("3-5 · REALES: los 6 finales H77-V2 con su timeline")
ESPERADOS = {"ad1": [23.182], "ad2": [], "ad3": [33.16, 41.805, 47.022], "ad4": [], "ad5": [], "ad6": []}
micros_ad3 = []
for ad, esp in ESPERADOS.items():
    v, e = FIN / f"H77-{ad}.mp4", H77 / ad / "edit"
    if not (v.exists() and (e / "timeline.json").exists()):
        saltear(ad, v)
        continue
    dur = MP.dur_video(v)
    det = {}
    mic = MP.micros_de_cortes(MP.cortes_timeline(e, dur, v, det), dur)
    pose = [round(t0, 3) for t0, t1 in mic if round(t0, 3) in det or round(t1, 3) in det]
    if ad == "ad3":
        micros_ad3 = mic
    bien = len(pose) == len(esp) and all(any(abs(p - x) < 0.02 for p in pose) for x in esp)
    nom = {"ad3": "V3 entregado: 41,805-41,833 (1 cuadro de vaso en la boca) + 33,16 y 47,02",
           "ad2": "FP: 53,08 (pausa pegada a la costura) NO es rojo"}.get(ad, f"{ad}: sólo los saltos mirados a ojo")
    chequeo(bien, nom, f"micro-planos por salto de pose {pose} · esperados {esp}")

print("6 · MUESTRA sola en rojo")
v3 = FIN / "H77-ad3.mp4"
if v3.exists() and micros_ad3:
    out = Path(tempfile.gettempdir()) / "test_micro_plano_pose_MUESTRA.png"
    out.unlink(missing_ok=True)
    r = MP.tira_rojos(v3, micros_ad3, H77, "ad3", out=out)
    from PIL import Image
    tam = Image.open(out).size if r and out.exists() else None
    chequeo(tam is not None and tam[0] == 6 * 216, "la tira tiene 6 cuadros consecutivos por micro-plano",
            f"{out} · {tam}")
else:
    saltear("MUESTRA", v3)

print("\n" + ("✅ test_micro_plano_pose OK" if ok else "⛔ test_micro_plano_pose FALLA"))
sys.exit(0 if ok else 1)
