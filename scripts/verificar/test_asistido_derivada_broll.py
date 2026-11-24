# -*- coding: utf-8 -*-
"""test_asistido_derivada_broll.py — `asistido_flow.unidades()` numera bien un b-roll DERIVADA (12-11, H75).

El encabezado «**B-ROLL 3 · … · ■ DERIVADA de B-ROLL 1**» tiene DOS «B-ROLL N»; `_una` tomaba el último (el padre)
y etiquetaba B3 y B8 de H75 c2 como «B1-imagen/B1-video»: `--pegar B3-imagen` no existía, `--pegar B1-imagen` daba 3
coincidencias, y vigilar_bajadas / ordenar_ads / brief_tanda_flow (mismo parser) esperaban B1 ×3. Copia la forma de
test_asistido_clips_mudos.py (chk + fallas + exit 1):
  1. H75 c2 → B1..B8 imagen/video, en orden  ·  2. REGRESIÓN sobre TODOS los docs del disco contra la versión anterior
  (`scripts/flow/_viejos/asistido_flow.antes-derivada-broll-1211.py`): cada prompt sale igual; lo único que puede
  cambiar es el NÚMERO de un b-roll cuyo encabezado dice «DERIVADA de B-ROLL», con el mismo texto y la misma clase.
"""
import importlib.util
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "flow"))
import asistido_flow as A  # noqa: E402

spec = importlib.util.spec_from_file_location("asistido_viejo", EDIC / "scripts/flow/_viejos/asistido_flow.antes-derivada-broll-1211.py")
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


doc = DL / "MENTRA-H75-PRODUCCION.md"
et = [e for _, e, _ in A.unidades(A.seccion(doc, "H75", 2))]
esperado = [f"B{k}-{c}" for k in range(1, 9) for c in ("imagen", "video")]
chk("H75 c2: B1..B8 imagen + video (B3 y B8 son derivadas de B1)", et == esperado, f"({et})")

docs = sorted(DL.glob("MENTRA-H*-PRODUCCION*.md")) + sorted(DL.glob("H*/_flow/h*.md"))
n_sec, cambios, dif = 0, 0, []
for d in docs:
    for line in d.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"## (H\d+) · c(\d+)\b", line)
        if not m:
            continue
        T, n = m.group(1), int(m.group(2))
        sec = A.seccion(d, T, n)
        if sec is None:
            continue
        n_sec += 1
        nu, vi = A.unidades(sec, con_ctx=True), V.unidades(sec, con_ctx=True)
        if len(nu) != len(vi):
            dif.append(f"{d.name} {T} c{n} (cantidad)")
            continue
        x_ant, rescate = "", False
        for (c1, e1, t1, x1), (c0, e0, t0, _x0) in zip(nu, vi):
            # 24-11 (H79; también H70 c6/c7): madre tras «CLIPS SUPERIMPORTANTES» = imagen del a-roll; sus derivadas se renumeran
            if t1 == t0 and re.fullmatch(r"B\d+-imagen", e0) and re.match(r"img\d+ madre", e1):
                rescate = True
                continue
            if rescate and t1 == t0 and re.match(r"img\d+ derivada", e0) and re.match(r"img\d+ derivada", e1):
                continue
            deriv = "DERIVADA de B-ROLL" in x1 or "DERIVADA de B-ROLL" in x_ant   # el video hereda el de su imagen
            x_ant = x1
            if (c1, e1, t1) == (c0, e0, t0):
                continue
            if c1 == c0 == "broll" and t1 == t0 and deriv \
                    and e1.split("-")[1] == e0.split("-")[1]:
                cambios += 1
                continue
            if c1 == c0 == "broll" and t1 == t0 and e0.endswith("-video") and e1.endswith("-fija") and A.FIJA.match(t1):
                continue   # «Veo: — IMAGEN fija» = B<K>-fija (13-11, H76; también H29/H6): la cubre test_cola_desde_doc.py
            dif.append(f"{d.name} {T} c{n}: {e0} → {e1}")
chk(f"regresión: {n_sec} secciones de {len(docs)} docs, sólo cambian derivadas de b-roll ({cambios})", not dif,
    "; ".join(dif[:6]))

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
