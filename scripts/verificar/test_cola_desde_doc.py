# -*- coding: utf-8 -*-
"""test_cola_desde_doc.py — Cola Flow 0.7.2.18 (Paso 1 B, 13-11): `scripts/flow/cola.py` arma la cola DESDE EL DOC de
producción con `brief_tanda_flow.datos` (la MISMA lectura que el brief de los agentes y `vigilar_bajadas`), no con su
propia lectura de `_bloques-*.json` / `*-avatar-bloques.md` / `broll-planos.json`.
Copia la forma de test_brief_tanda_flow.py (chk + fallas + exit 1). H75 = el doc del árbol (`<raíz>/../MENTRA-H75-
PRODUCCION.md`); H74 = el doc armado en un temporal con `test_doc_flow_adjuntos.armar` + `doc_pdf` (como el otro test).
Cada ítem lleva: el nombre a renombrar (`ren`), los adjuntos por nombre, el fotograma «Iniciar» por nombre, las copias
(29-11, `cupos_flow.copias`: Lite a-roll ×3, Lite b-roll ×2 → destino `ad<N>-B<K>{-j}.mp4`, modelo que cobra ×1) y el modelo (LP; la pizarra faceless = Omni 10 s). Los destinos de las bajadas son los
de `vigilar_bajadas.esperado` (paridad). El ritmo de una pestaña (8/6 en curso, pausa 35-50 s cada ~15) sale de
`cupos_flow.UNA_PESTANA` y la extensión lo lee de selectores-v2.json `ritmo_video` (paridad).
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(EDIC / "scripts" / "flow"))
DOC75 = EDIC.parent / "MENTRA-H75-PRODUCCION.md"
EXT = EDIC / "scripts" / "flow" / "extension-v2"
DEST_A = re.compile(r"^Downloads/.+/_flow/bajadas-\d{4}/aroll/ad(\d+)-b(\d+)-(\{j\}|1)\.mp4$")
DEST_B = re.compile(r"^Downloads/.+/_flow/bajadas-\d{4}/broll/ad(\d+)-B(\d+)(\{-j\})?\.mp4$")   # 29-11: b-roll ×2 → «{-j}»
DEST_F = re.compile(r"^Downloads/.+/_flow/bajadas-\d{4}/broll/ad(\d+)-B(\d+)\.jpg$")   # b-roll IMAGEN fija (13-11, H76)
DOC76 = EDIC.parent / "MENTRA-H76-PRODUCCION.md"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def por_ren(items, ren):
    return next((x for x in items if x.get("ren") == ren), None)


def nombres_de(items):
    """Los nombres de archivo que la cola pide bajar (con {j} = 1..copias) → {(n, 'aroll'|'broll', nombre)}."""
    out = set()
    for x in items:
        m = (DEST_A if x["tipo"] == "video_aroll" else DEST_F if x["tipo"] == "imagen" else DEST_B).match(x.get("destino") or "")
        if not m:
            continue
        nombre = x["destino"].rsplit("/", 1)[1]
        sub = "aroll" if x["tipo"] == "video_aroll" else "broll"
        for j in range(1, (x.get("copias") or 1) + 1):
            out.add((int(m.group(1)), sub, nombre.replace("{j}", str(j)).replace("{-j}", "" if j == 1 else f"-{j}")))
    return out


def nombres_vigilar(esp):
    out = set()
    for n, p in esp.items():
        out |= {(n, "aroll", f"ad{n}-b{k}-{j}.mp4") for k, m in p["aroll"].items() for j in range(1, m + 1)}
        out |= {(n, "broll", f"ad{n}-B{k}" + ("" if j == 1 else f"-{j}") + ".mp4") for k in p["broll"]
                for j in range(1, p.get("broll_copias", 1) + 1)}
        out |= {(n, "broll", f"ad{n}-B{k}.jpg") for k in p.get("fija", [])}
    return out


def orden_ok(items):
    vistos = set()
    for x in items:
        if any(d not in vistos for d in x.get("depende_de") or []):
            return x["id"]
        vistos.add(x["id"])
    return None


if __name__ == "__main__":
    try:
        import cola as C
        C.cola_desde_doc
    except (ImportError, AttributeError) as e:
        chk("existe cola.cola_desde_doc", False, f"({e})")
        print(f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
        sys.exit(1)
    import cupos_flow as CU
    import vigilar_bajadas as VB

    # ---- H75 (doc del árbol): madres, derivadas, a-roll ×2 LP con su Iniciar, b-roll ×1 con sus adjuntos
    r = C.cola_desde_doc("H75", [DOC75])
    its = r["items"]
    chk("H75: sale la cola sin avisos", its and not r["avisos"], f"({len(its)} ítems · avisos {r['avisos'][:3]})")
    m1 = por_ren(its, "H75c1 ProfePizarra MADRE")
    chk("H75 c1 madre: imagen con su prompt y adjuntos por nombre", m1 and m1["tipo"] == "imagen" and len(m1["prompt_imagen"] or "") > 100
        and m1["adjuntos"] == ["h DANIEL(36).png", "productoMentra.png"] and m1["derivada_de"] is None, f"({m1 and {k: m1[k] for k in ('id', 'adjuntos', 'derivada_de')}})")
    s = por_ren(its, "H75c1 Sangre")
    f3 = por_ren(its, "H75c1 TresFlechas")
    chk("H75 c1 derivadas: Sangre de la MADRE, TresFlechas de Sangre (copia → derivada_de + depende_de)",
        m1 and s and f3 and s["derivada_de"] == m1["id"] and m1["id"] in s["depende_de"] and f3["derivada_de"] == s["id"]
        and s["adjuntos"] == [], f"({s and s['derivada_de']} · {f3 and f3['derivada_de']})")
    b2 = next((x for x in its if x["id"] == "c1-aroll-b2"), None)
    chk("H75 c1 b2: a-roll ×3 LP 8 s (29-11: Lite a-roll ×3), Iniciar «H75c1 Sangre» por nombre, depende de esa imagen",
        b2 and b2["tipo"] == "video_aroll" and b2["iniciar"] == "H75c1 Sangre" and b2["copias"] == 3 and b2["modelo"] == "lp"
        and b2["dur"] == "8 s" and b2["depende_de"] == [s["id"]] and b2["prompt_video"].startswith("[UGC")
        and b2["etiqueta"] == "b2", f"({b2 and {k: b2[k] for k in ('iniciar', 'copias', 'modelo', 'dur', 'depende_de')}})")
    chk("H75 c1 b2: destino Downloads/<T>/_flow/bajadas-<ddmm>/aroll/ad1-b2-{j}.mp4", b2 and DEST_A.match(b2["destino"])
        and b2["destino"].endswith("/aroll/ad1-b2-{j}.mp4"), f"({b2 and b2['destino']})")
    B1 = next((x for x in its if x["id"] == "c2-broll-B1"), None)
    B3 = next((x for x in its if x["id"] == "c2-broll-B3"), None)
    chk("H75 c2 B3: b-roll ×2 LP 4 s (29-11; 27-11 «b-roll = 4 s»), copia de B1 (derivada_de), renombrar e Iniciar «H75c2 B3», su «Veo:»",
        B1 and B3 and B3["tipo"] == "video_broll" and B3["derivada_de"] == B1["id"] and B1["id"] in B3["depende_de"]
        and B3["ren"] == B3["iniciar"] == "H75c2 B3" and B3["copias"] == 2 and B3["modelo"] == "lp" and B3["dur"] == "4 s"
        and len(B3["prompt_imagen"] or "") > 50 and (B3["prompt_video"] or "").startswith("Static shot")
        and B3["destino"].endswith("/broll/ad2-B3{-j}.mp4"), f"({B3 and {k: B3[k] for k in ('derivada_de', 'iniciar', 'copias', 'dur', 'destino')}})")
    chk("copias: UNA fuente (cupos_flow.copias): cobra ×1 · Lite b-roll ×2 · Lite a-roll ×3",
        hasattr(CU, "copias") and (CU.copias("aroll"), CU.copias("broll"), CU.copias("aroll", cobra=True), CU.copias("broll", cobra=True)) == (3, 2, 1, 1),
        f"({getattr(CU, 'COPIAS_LITE', None)})")
    c3b1 = next((x for x in its if x["id"] == "c3-broll-B1"), None)
    c3m = por_ren(its, "H75c3 EllaCama MADRE")
    chk("H75 c3 B1: adjunta la madre POR NOMBRE y depende de ella (va después)", c3b1 and c3m and
        c3b1["adjuntos"] == ["H75c3 EllaCama MADRE"] and c3m["id"] in c3b1["depende_de"] and c3b1["derivada_de"] is None)
    chk("H75: cada ítem va después de lo que necesita", orden_ok(its) is None, f"({orden_ok(its)})")
    ids = [x["id"] for x in its]
    chk("H75: ids únicos, también sin mayúsculas (Windows)", len({i.lower() for i in ids}) == len(ids))
    chk("H75: paridad de nombres de bajada con vigilar_bajadas.esperado",
        nombres_de(its) == nombres_vigilar(VB.esperado("H75", [DOC75])),
        f"(sobran {sorted(nombres_de(its) - nombres_vigilar(VB.esperado('H75', [DOC75])))[:3]} · faltan "
        f"{sorted(nombres_vigilar(VB.esperado('H75', [DOC75])) - nombres_de(its))[:3]})")
    chk("H75: ninguna pieza es pizarra faceless (c1 es pizarrón CON cara) → ningún Omni",
        not any(x.get("modelo") == "omni" for x in its))
    r2 = C.cola_desde_doc("H75", [DOC75], quiero={3})
    chk("--piezas: sólo c3", r2["items"] and all(x["pieza"] == "c3" for x in r2["items"]))

    # ---- H76 (doc del árbol, 13-11): b-roll IMAGEN FIJA (réplica de NOTICIERO, planos 3-5 y 16). El doc dice
    # «Veo: — IMAGEN fija, no se anima»: es una IMAGEN que se genera y se BAJA, no un video con ese marcador como prompt
    if DOC76.exists():
        r6 = C.cola_desde_doc("H76", [DOC76])
        i6 = r6["items"]
        fijas = [x for x in i6 if x["id"] in {f"c2-broll-B{k}" for k in (3, 4, 5, 15)}]
        chk("H76 c2 B3/B4/B5/B15 (IMAGEN fija): imagen que se baja a broll/ad2-B<K>.jpg, renombrar «H76c2 B<K>», sin Veo",
            len(fijas) == 4 and all(x["tipo"] == "imagen" and x.get("bajar") is True and x["prompt_video"] is None
                                    and DEST_F.match(x["destino"]) and x["destino"].endswith(f"/broll/ad2-{x['etiqueta']}.jpg")
                                    and x["ren"] == f"H76c2 {x['etiqueta']}" and len(x["prompt_imagen"] or "") > 50
                                    and not x.get("copias") and not x.get("modelo") for x in fijas),
            f"({[{k: x.get(k) for k in ('id', 'tipo', 'bajar', 'destino', 'prompt_video')} for x in fijas]})")
        chk("H76: ningún ítem lleva «IMAGEN fija» como prompt de Veo",
            not any("IMAGEN fija" in (x.get("prompt_video") or "") for x in i6))
        f15 = next((x for x in fijas if x["etiqueta"] == "B15"), None)
        chk("H76 c2 B15: la fija adjunta la foto del frasco por nombre", f15 and f15["adjuntos"] == ["productoMentra.png"],
            f"({f15 and f15['adjuntos']})")
        # el ⛔ de producto (13-11, cola.alarma_producto) lo cubre test_producto_mentra_adjunto.py: el doc vivo de H76
        # es el de antes del arreglo (c1 B12–B21 sin la foto) y no se reescribe
        av6 = [a for a in r6["avisos"] if "productoMentra.png" not in a]
        chk("H76: sin avisos (las fijas no piden «Veo:»)", not av6, f"({av6[:3]})")
        tipos = {t: sum(x["tipo"] == t for x in i6) for t in ("video_broll", "imagen", "video_aroll")}
        chk("H76: 32 b-roll video + 4 imágenes fijas, 0 a-roll", tipos == {"video_broll": 32, "imagen": 4, "video_aroll": 0},
            f"({tipos})")
        chk("H76: paridad de nombres de bajada con vigilar_bajadas.esperado (las fijas = ad<N>-B<K>.jpg)",
            nombres_de(i6) == nombres_vigilar(VB.esperado("H76", [DOC76])),
            f"(sobran {sorted(nombres_de(i6) - nombres_vigilar(VB.esperado('H76', [DOC76])))[:3]} · faltan "
            f"{sorted(nombres_vigilar(VB.esperado('H76', [DOC76])) - nombres_de(i6))[:3]})")
        chk("H76: cada ítem va después de lo que necesita", orden_ok(i6) is None, f"({orden_ok(i6)})")
    else:
        chk("H76: el doc del árbol existe", False, f"({DOC76})")

    # ---- H74 (doc armado en un temporal): c1 = pizarra faceless → Omni 10 s ×1; c3 = ×2 LP
    from test_doc_flow_adjuntos import armar, doc_pdf
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        pr, bmd = armar(td)
        chk("el doc de H74 se arma en el temporal", pr.returncode == 0, pr.stdout[-300:])
        md = doc_pdf(td, bmd)
        r4 = C.cola_desde_doc("H74", [md])
        i4 = r4["items"]
        p1 = [x for x in i4 if x["pieza"] == "c1" and x["tipo"] == "video_aroll"]
        chk("H74 c1 (FACELESS · PIZARRÓN): a-roll Omni 10 s ×1, nombre ad1-b<K>-1.mp4", p1 and all(
            x["copias"] == 1 and x["modelo"] == "omni" and x["dur"] == "10 s" and x["destino"].endswith(f"/aroll/ad1-{x['etiqueta']}-1.mp4")
            for x in p1), f"({[(x['id'], x['copias'], x['modelo'], x['dur']) for x in p1][:2]})")
        p3 = [x for x in i4 if x["pieza"] == "c3" and x["tipo"] == "video_aroll"]
        chk("H74 c3: a-roll ×3 LP 8 s", p3 and all(x["copias"] == 3 and x["modelo"] == "lp" and x["dur"] == "8 s" for x in p3))
        chk("H74: paridad de nombres con vigilar_bajadas (--x1 ad1)", nombres_de(i4) == nombres_vigilar(VB.esperado("H74", [md], x1={"ad1"})),
            f"({len(nombres_de(i4))} vs {len(nombres_vigilar(VB.esperado('H74', [md], x1={'ad1'})))})")
        chk("H74: cada ítem va después de lo que necesita", orden_ok(i4) is None, f"({orden_ok(i4)})")
        chk("H74: los b-roll van con Iniciar = su imagen «H74c<N> B<K>»", all(
            x["iniciar"] == f"H74c{x['pieza'][1:]} B{x['etiqueta'][1:]}" for x in i4 if x["tipo"] == "video_broll"))

        # ---- la CLI: --doc --seco imprime y no escribe; --out escribe ahí con el formato de siempre + los campos nuevos
        cli = [sys.executable, "-P", str(EDIC / "scripts/flow/cola.py"), "H75", "--doc", str(DOC75)]
        env = {**__import__("os").environ, "PYTHONIOENCODING": "utf-8"}
        c1 = subprocess.run(cli + ["--seco"], capture_output=True, text=True, encoding="utf-8", env=env)
        chk("CLI --doc --seco: imprime la cola y no escribe", c1.returncode == 0 and "(--seco: no se escribe nada)" in c1.stdout
            and "desde el doc" in c1.stdout, (c1.stdout[-300:] + c1.stderr[-300:]))
        out = td / "cola.json"
        c2 = subprocess.run(cli + ["--out", str(out), "--piezas", "c2"], capture_output=True, text=True, encoding="utf-8", env=env)
        cj = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        chk("CLI --out: cola.json con tanda/items/piezas y los campos nuevos", c2.returncode == 0 and cj.get("tanda") == "H75"
            and cj.get("origen") == "doc" and cj.get("bajarVideos") is True and cj.get("items")
            and all({"ren", "adjuntos", "iniciar", "copias", "modelo", "dur", "destino"} <= set(x) for x in cj["items"]),
            c2.stdout[-300:] + c2.stderr[-300:])

    # ---- la extensión: los campos nuevos sobreviven a CF.cargarCola (CF.CAMPOS es la lista blanca)
    comun = (EXT / "comun.js").read_text(encoding="utf-8")
    m = re.search(r"CF\.CAMPOS = \[(.*?)\];", comun, re.S)
    campos = set(re.findall(r"'(\w+)'", m.group(1))) if m else set()
    chk("comun.js CF.CAMPOS lleva ren, adjuntos, iniciar, copias, modelo, dur", {"ren", "adjuntos", "iniciar", "copias", "modelo", "dur"} <= campos,
        f"({sorted(campos)})")
    # 29-11: «{-j}» = copia 1 SIN sufijo (el principal ad<N>-B<K>.mp4), copia j → «-j» (CF.nombresCopias, comun.js)
    jn = subprocess.run(["node", "-e", "const CF=require(process.argv[1]);const f=CF.nombresCopias||(()=>null);console.log(JSON.stringify("
                         "[f('x/ad2-B3{-j}.mp4',2),f('x/ad1-b2-{j}.mp4',3),f('x/ad1-b1-1.mp4',1),f('x/ad2-B3.mp4',2)]))", str(EXT / "comun.js")],
                        capture_output=True, text=True, encoding="utf-8")
    try:
        nc = json.loads(jn.stdout.strip().splitlines()[-1])
    except Exception:
        nc = None
    chk("CF.nombresCopias: {-j} → ad2-B3.mp4 + ad2-B3-2.mp4 · {j} → -1..-3 · ×1 tal cual · ×2 sin marcador → null",
        nc == [["x/ad2-B3.mp4", "x/ad2-B3-2.mp4"], ["x/ad1-b2-1.mp4", "x/ad1-b2-2.mp4", "x/ad1-b2-3.mp4"], ["x/ad1-b1-1.mp4"], None],
        f"({nc} {jn.stderr[-200:]})")
    ct = (EXT / "content.js").read_text(encoding="utf-8")
    md = re.search(r"function destinoDirecto\(item, lista\) \{(.+?)\n  \}", ct, re.S)
    chk("content.js destinoDirecto usa CF.nombresCopias", bool(md and "CF.nombresCopias(" in md.group(1)), "")

    # ---- el ritmo: UNA fuente (cupos_flow.UNA_PESTANA) y la extensión con lo mismo (selectores-v2.json ritmo_video)
    v2 = json.loads((EXT / "selectores-v2.json").read_text(encoding="utf-8"))
    up = getattr(CU, "UNA_PESTANA", None)
    chk("ritmo: cupos_flow.UNA_PESTANA = el del PROCEDIMIENTO §3b (8 ×2 · 6 ×1 · pausa 35-50 s cada ~15)",
        up == {"en_curso_x2": 8, "en_curso_x1": 6, "pausa_cada": 15, "pausa_s": [35, 50]}, f"({up})")
    chk("ritmo: selectores-v2.json ritmo_video = cupos_flow.UNA_PESTANA", up is not None and v2.get("ritmo_video") == up,
        f"({v2.get('ritmo_video')})")

    # ---- CF.ritmo (comun.js): la regla del ritmo que usa el plan de la extensión, con el ritmo_video del json
    js = ("const CF=require(process.argv[1]);const r=" + json.dumps(v2.get("ritmo_video") or {}) + ";"
          "const f=CF.ritmo||(()=>null);console.log(JSON.stringify([f(r,6,2,0),f(r,7,2,0),f(r,5,1,0),f(r,6,1,0),f(r,0,2,15),f(r,0,1,14)]))")
    pn = subprocess.run(["node", "-e", js, str(EXT / "comun.js")], capture_output=True, text=True, encoding="utf-8")
    try:
        rs = json.loads(pn.stdout.strip().splitlines()[-1])
    except Exception:
        rs = [None] * 6
    sale = [bool(x and x.get("sale")) for x in rs]
    chk("CF.ritmo: ×2 sale con 6 en curso (6+2 ≤ 8) y no con 7 · ×1 sale con 5 (≤ 6) y no con 6 · a los 15 enviados, pausa",
        sale == [True, False, True, False, False, True] and bool(rs[4] and rs[4].get("pausa")), f"({rs} {pn.stderr[-200:]})")

    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
