# -*- coding: utf-8 -*-
"""test_bajada_flow.py — bajada_flow.py: esperar el mp4 de Flow, moverlo con su nombre y anotarlo, en UNA llamada (12-11).

Antes, por cada par descargado el agente gastaba una llamada entera en `sleep 5; ls -t | head -3` sólo para ver el
nombre que puso Flow, y otra escribiendo `mv Man_talking_about_tinnitus_d53a1812.mp4 …` a mano (H74 p1, 14:41–14:45:
~17 k por video). Copia la forma de test_vigilar_bajadas.py (chk + fallas + exit 1). Todo en una carpeta temporal:
Downloads falso (`B.DL`) con una tanda falsa `HTEST`.
  1. un `.crdownload` que empezó ANTES espera su turno: no se mueve el archivo más nuevo en su lugar (FIFO real).
  2. par de a-roll → `-1`/`-2`; si ya hay `-1`/`-2` (en cualquier `bajadas-*`) → `-3`/`-4`; filas DESCARGA.
  3. b-roll libre → `adN-BK.mp4`; ocupado → `adN-BK-2.mp4` y lo avisa.
  4. no toca mp4 viejos (> 5 min), ni archivos que no son de Flow; sin candidato → «no bajó» (exit 1).
  5. FIFO: con dos nuevos y n=1 mueve el más viejo.
  6. demasiados candidatos (> n+2) → exit 2 y no mueve nada. Nunca borra: los archivos sólo cambian de lugar.
"""
import contextlib
import csv
import io
import os
import sys
import tempfile
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "flow"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


try:
    import bajada_flow as BF  # noqa: E402
    import bitacora_flow as B  # noqa: E402
except ImportError as e:
    chk("existe scripts/flow/bajada_flow.py", False, f"({e})")
    print(f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
    sys.exit(1)

BF.ESTABLE_S = 0.05


def flow_mp4(dl, nombre, contenido=b"mp4"):
    p = dl / nombre
    p.write_bytes(contenido)
    time.sleep(0.03)            # orden de creación distinto entre archivos (FIFO por hora de creación)
    return p


def correr(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            rc = BF.main(argv)
        except SystemExit as e:
            rc = e.code if isinstance(e.code, int) else 1
    return rc, out.getvalue()


def todos(dl):
    return sorted(p.name for p in dl.rglob("*") if p.is_file() and p.name != "bitacora.csv")


with tempfile.TemporaryDirectory() as td:
    dl = Path(td)
    B.DL = dl
    (dl / "HTEST").mkdir()
    fl = dl / "HTEST" / "_flow"
    dia = "1211"

    # 1. un .crdownload que empezó antes: no se adelanta el más nuevo
    cr = flow_mp4(dl, "Unconfirmed 123.crdownload")
    nuevo = flow_mp4(dl, "Man_talking_about_tinnitus_d53a1812.mp4")
    rc, out = correr(["HTEST", "ad3", "b5", "--dia", dia, "--espera", "0.4"])
    chk("1. el .crdownload más viejo tiene el turno: espera y no mueve el nuevo", rc == 1 and nuevo.exists(),
        f"(rc {rc} · {out.strip()[:90]})")
    cr.rename(dl / "Man_talking_about_tinnitus_aaaa1111.mp4")   # terminó: Chrome lo renombra (conserva la creación)
    rc, out = correr(["HTEST", "ad3", "b5", "2", "--dia", dia])
    a = fl / f"bajadas-{dia}" / "aroll"
    chk("2. par de a-roll → -1 (el que empezó antes) y -2",
        rc == 0 and (a / "ad3-b5-1.mp4").exists() and (a / "ad3-b5-2.mp4").exists() and not nuevo.exists(),
        f"(rc {rc} · {sorted(p.name for p in a.glob('*'))})")
    filas = list(csv.DictReader((fl / "bitacora.csv").open(encoding="utf-8")))
    chk("2. una fila DESCARGA por archivo, con la ruta relativa a _flow",
        [r["detalle"] for r in filas if r["evento"] == "DESCARGA"]
        == [f"bajadas-{dia}/aroll/ad3-b5-1.mp4", f"bajadas-{dia}/aroll/ad3-b5-2.mp4"], f"({[r['detalle'] for r in filas]})")

    # 2b. ya existen -1/-2 (en OTRA carpeta de bajadas) → -3/-4
    (fl / "bajadas-1311" / "aroll").mkdir(parents=True)
    (fl / "bajadas-1311" / "aroll" / "ad4-b1-1.mp4").write_bytes(b"x")
    (fl / "bajadas-1311" / "aroll" / "ad4-b1-2.mp4").write_bytes(b"x")
    flow_mp4(dl, "Woman_holding_dropper_11112222.mp4")
    flow_mp4(dl, "Woman_holding_dropper_33334444.mp4")
    rc, out = correr(["HTEST", "ad4", "b1", "2", "--dia", dia])
    chk("2b. -1/-2 ocupados en cualquier bajadas-* → -3/-4",
        rc == 0 and (a / "ad4-b1-3.mp4").exists() and (a / "ad4-b1-4.mp4").exists(), f"(rc {rc} · {out.strip()[:120]})")

    # 3. b-roll libre y ocupado
    flow_mp4(dl, "Ear_closeup_render_5555aaaa.mp4")
    rc, out = correr(["HTEST", "ad3", "B2", "--dia", dia])
    b = fl / f"bajadas-{dia}" / "broll"
    chk("3. b-roll libre → ad3-B2.mp4", rc == 0 and (b / "ad3-B2.mp4").exists(), f"(rc {rc})")
    flow_mp4(dl, "Ear_closeup_render_6666bbbb.mp4")
    rc, out = correr(["HTEST", "ad3", "B2", "--dia", dia])
    chk("3. b-roll ocupado → ad3-B2-2.mp4 y lo avisa",
        rc == 0 and (b / "ad3-B2-2.mp4").exists() and "ocupado" in out, f"(rc {rc} · {out.strip()[:120]})")

    # 4. viejos y ajenos no se tocan
    viejo = flow_mp4(dl, "Man_drawing_on_whiteboard_af088d61.mp4")
    hace = time.time() - 600
    os.utime(viejo, (hace, hace))
    ajeno = flow_mp4(dl, "H72-LEAN-ad2.mp4")
    foto = flow_mp4(dl, "productoMentra.png")
    rc, out = correr(["HTEST", "ad5", "b1", "--dia", dia, "--espera", "0.3"])
    chk("4. sin candidato nuevo de Flow → «no bajó» (exit 1) y no toca viejos ni ajenos",
        rc == 1 and viejo.exists() and ajeno.exists() and foto.exists() and "no bajó" in out, f"(rc {rc} · {out.strip()[:90]})")

    # 5. FIFO con n=1
    p1 = flow_mp4(dl, "Man_smiling_at_camera_77770000.mp4")
    p2 = flow_mp4(dl, "Man_smiling_at_camera_88880000.mp4")
    rc, out = correr(["HTEST", "ad5", "b1", "--dia", dia])
    chk("5. FIFO: mueve el más viejo y deja el siguiente", rc == 0 and not p1.exists() and p2.exists(), f"(rc {rc})")
    rc, out = correr(["HTEST", "ad5", "b2", "--dia", dia])
    chk("5. el siguiente llamado se lleva el que quedó", rc == 0 and not p2.exists() and (a / "ad5-b2-1.mp4").exists())

    # 5b. (22-11) la bajada en 1080p de la Flow nueva se llama `<Palabras>_<8 hex>_1080p.mp4` (medido: Man_describing_gout_pain_4556f33d_1080p.mp4)
    p3 = flow_mp4(dl, "Man_describing_gout_pain_4556f33d_1080p.mp4")
    rc, out = correr(["HTEST", "ad5", "B7", "--dia", dia, "--espera", "0.4"])
    chk("5b. el mp4 de Flow en 1080p (sufijo _1080p) también es candidato", rc == 0 and not p3.exists() and (b / "ad5-B7.mp4").exists(),
        f"(rc {rc} · {out.strip()[:90]})")

    # 5c. (25-11, Leandro: H79 bajó Woman_talking_about_product_relief_3b63a1c7_4K.mp4 por error) un mp4 en 4K = clic
    # equivocado en el submenú («4K Reescalado · 50 créditos» en vez de «1080p Reescalado») → NO se mueve, exit 3 y lo dice
    p4 = flow_mp4(dl, "Woman_talking_about_product_relief_3b63a1c7_4K.mp4")
    rc, out = correr(["HTEST", "ad5", "B8", "--dia", dia, "--espera", "0.4"])
    chk("5c. un mp4 en 4K → exit 3, no lo mueve y avisa «4K»", rc == 3 and p4.exists() and not (b / "ad5-B8.mp4").exists()
        and "4K" in out, f"(rc {rc} · {out.strip()[:120]})")
    p4.unlink(missing_ok=True)
    (b / "ad5-B8.mp4").unlink(missing_ok=True)

    # 6. demasiados candidatos → exit 2 sin mover
    antes = todos(dl)
    raros = [flow_mp4(dl, f"Stray_clip_{i}{i}{i}{i}abcd.mp4") for i in range(4)]
    rc, out = correr(["HTEST", "ad6", "B1", "--dia", dia])
    chk("6. > n+2 candidatos → exit 2 y no mueve nada", rc == 2 and all(p.exists() for p in raros), f"(rc {rc} · {out.strip()[:90]})")
    chk("6. nunca borra: sólo aparecen los 4 nuevos", todos(dl) == sorted(antes + [p.name for p in raros]))

print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
