# -*- coding: utf-8 -*-
"""test_asistido_clips_mudos.py — `asistido_flow.unidades()` etiqueta los CLIPS MUDOS como b-roll (12-11).

El formato «CLIPS MUDOS A GENERAR» (text-stack / VO sobre b-roll: `**01 · …` + «Nanobanana:» + «Veo:») salía como
`img1 madre … img6 madre`: el prompt de VIDEO se pegaba como imagen y `cupos_flow.py` no lo contaba. Ahora sale
`B1-imagen · B1-video · …`, igual que un «B-ROLL N». Copia la forma de test_aroll_escala.py (chk + fallas + exit 1).
  1. H74 c2 → B1..B3 imagen/video  ·  2. REGRESIÓN sobre TODOS los docs del disco contra la versión anterior
  (`scripts/flow/_viejos/asistido_flow.antes-clips-mudos-1211.py`): cada prompt sale igual; lo único que puede cambiar
  es un clip mudo que antes era «imgN …» y ahora es «BN-imagen|video», con el mismo texto.
"""
import importlib.util
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "flow"))
import asistido_flow as A  # noqa: E402

spec = importlib.util.spec_from_file_location("asistido_viejo", EDIC / "scripts/flow/_viejos/asistido_flow.antes-clips-mudos-1211.py")
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


doc = DL / "MENTRA-H74-PRODUCCION.md"
u = A.unidades(A.seccion(doc, "H74", 2))
et = [e for _, e, _ in u]
chk("H74 c2: los 3 clips mudos son b-roll imagen + video",
    et == ["B1-imagen", "B1-video", "B2-imagen", "B2-video", "B3-imagen", "B3-video"], f"({et})")
v = [t for _, e, t in u if e == "B2-video"]
chk("H74 c2 B2-video = el prompt de Veo", bool(v) and v[0].startswith("Macro static shot."))

h79 = DL / "EMMA-H79-PRODUCCION.md"
if h79.exists():
    for n in (2, 3, 5):
        et = [e for _, e, _ in A.unidades(A.seccion(h79, "H79", n))]
        chk(f"H79 c{n}: la madre (nombrada tras los B-ROLL superimportantes) sale imagen del a-roll",
            sum(1 for e in et if re.match(r"img\d+ madre", e)) == 1 and not any(re.fullmatch(r"B\d+-imagen", e) and "madre" in e for e in et),
            f"({et[:4]}…)")

docs = sorted(DL.glob("MENTRA-H*-PRODUCCION*.md")) + sorted(DL.glob("H*/_flow/h*.md"))
n_sec, cambios, dif, docs_cambio = 0, 0, [], set()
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
        nu, vi = A.unidades(sec), V.unidades(sec)
        if len(nu) != len(vi):
            dif.append(f"{d.name} {T} c{n} (cantidad)")
            continue
        rescate = False
        for (c1, e1, t1), (c0, e0, t0) in zip(nu, vi):
            if (c1, e1, t1) == (c0, e0, t0):
                continue
            if t1 == t0 and re.fullmatch(r"B\d+-imagen", e0) and re.match(r"img\d+ madre", e1):
                rescate = True   # madre tras «CLIPS SUPERIMPORTANTES» (24-11, H79; también H70 c6/c7): imagen del a-roll
                continue
            if rescate and t1 == t0 and re.match(r"img\d+ derivada", e0) and re.match(r"img\d+ derivada", e1):
                continue         # sus derivadas se renumeran detrás de ella
            if t1 == t0 and e0.startswith("img") and c1 == "broll" and re.fullmatch(r"B\d+-(imagen|video|fija)", e1):
                cambios += 1
                docs_cambio.add(d.name)
            elif t1 == t0 and c1 == c0 == "broll" and e1.split("-")[-1] == e0.split("-")[-1]:
                pass   # derivada de b-roll renumerada (12-11, H75): la cubre test_asistido_derivada_broll.py
            elif t1 == t0 and c1 == c0 == "broll" and e0.endswith("-video") and e1.endswith("-fija") and A.FIJA.match(t1):
                pass   # «Veo: — IMAGEN fija» = B<K>-fija (13-11, H76; también H29/H6): la cubre test_cola_desde_doc.py
            elif t1 == t0 and re.fullmatch(r"B\d+-imagen", e0) and re.fullmatch(r"img\d+ (madre|derivada).*", e1):
                pass   # madre tras «CLIPS SUPERIMPORTANTES» (24-11, H79; también H70 c6/c7): era B<n>-imagen, ahora imagen del a-roll
            else:
                dif.append(f"{d.name} {T} c{n} {e0}→{e1}")
chk("regresión: todo prompt igual salvo clip mudo img→B", n_sec > 100 and not dif,
    f"({n_sec} secciones en {len(docs)} docs · {cambios} clips mudos reetiquetados en {', '.join(sorted(docs_cambio)) or '-'} · "
    f"otros cambios: {', '.join(dif[:4]) or 'ninguno'})")

print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
