# -*- coding: utf-8 -*-
"""test_bajadas_a_pieza.py — lo que baja de Flow (`<T>/_flow/bajadas-*/`) llega a `<T>/adN/` con NOMBRE = ID (12-11, H74).

Copia la forma de test_vigilar_bajadas.py / test_bajada_flow.py (chk + fallas + exit 1). Lo que rompía en H74:
  1. desempacar_aroll: zip con sufijo (`ad6-b1-descarga (2).zip`, «Descargar lote» de p2) → AttributeError.
  2. desempacar_aroll: zip + sueltos `aroll/ad6-b1-1/-2` con los MISMOS bytes → el seco listaba `__v3`/`__v4`.
  3. desempacar_aroll: bloque de una palabra («Todo.» = `todo`, < 8 letras) → «no coincide con ningún bloque».
  4. ordenar_ads.piezas: los CLIPS MUDOS (text-stack, ad2 = «01·02·03» = Flow B1–B3) no contaban → «0/0 completo».
  5. no había herramienta para el b-roll suelto `broll/ad<N>-B<K>.mp4` → `adN/<id>.mp4` (COPIA: Flow sigue bajando).
  7. desempacar_aroll: DUALCAST (`Audioline: hombre … (no-lipsync): "¿…?" hombre … (perfect lipsync): "…"`, H74 ad3)
     → leía el prompt entero («ugc male 47…») y ningún bloque coincidía.
  8. el B<K> de Flow es el B-ROLL K del PDF SÓLO si el doc de Flow numera igual que el PDF: en H29 (réplica, doc
     armado aparte) el doc tiene 21 b-roll y el PDF 20 → copiar por número les ponía el id de OTRO plano. Sin doc
     o con numeración distinta, esa pieza no se copia (se avisa).
  6. ordenar_ads.hoja buscaba el a-roll con `id_aroll` y desempacar lo escribe con `ids_bloques` (etiqueta repetida
     → `-B<k>`): un a-roll de testimonios repetidos quedaba «FALTA».
Las tandas reales se leen y NO se tocan (H74 sólo en seco).
"""
import contextlib
import io
import json
import sys
import tempfile
import zipfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DLR = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "flow"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import asistido_flow  # noqa: E402,F401  (desempacar lo importa adentro y reconfigura stdout: antes del redirect)
import desempacar_aroll as D  # noqa: E402
import ordenar_ads as O  # noqa: E402


def correr(argv):
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            rc = D.main(argv)
    except Exception as e:  # noqa: BLE001
        return f"EXC {type(e).__name__}: {e}", out.getvalue()
    return rc, out.getvalue()


DOC = """# doc de prueba

## HTEST · c6 · enfermera

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Hace meses que me pita el oído de noche y no paro." Expresiones: seria.
```

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Todo. Pensalo un segundo, fijate bien en esto." Expresiones: firme.
```
"""
CLIPS = """# HTEST · ad6

## A-roll

| bloque | dice | clip |
|---|---|---|
| 1 · HOOK | Hace meses que me pita el oído de noche y no paro. | **FALTA** |
| 2 · TODO | Todo. | **FALTA** |
"""

with tempfile.TemporaryDirectory() as tmp:
    dl = Path(tmp)
    D.DL = dl
    td = dl / "HTEST"
    (td / "ad6").mkdir(parents=True)
    (td / "ad6" / "_CLIPS.md").write_text(CLIPS, encoding="utf-8")
    doc = dl / "doc.md"
    doc.write_text(DOC, encoding="utf-8")
    bj = td / "_flow" / "bajadas-1211"
    (bj / "zips").mkdir(parents=True)
    (bj / "aroll").mkdir()
    A1, A2, B1 = b"hook-toma-uno" * 50, b"hook-toma-dos" * 50, b"todo-toma-uno" * 50
    with zipfile.ZipFile(bj / "zips" / "ad6-b1-descarga (2).zip", "w") as z:     # p2: «Descargar lote» con sufijo
        z.writestr("Woman_talking_aaaa1111.mp4", A1)
        z.writestr("Woman_talking_bbbb2222.mp4", A2)
    (bj / "aroll" / "ad6-b1-1.mp4").write_bytes(A2)                               # el orden -1/-2 es arbitrario
    (bj / "aroll" / "ad6-b1-2.mp4").write_bytes(A1)
    (bj / "aroll" / "ad6-b2-1.mp4").write_bytes(B1)                               # ×1 (como la pizarra de ad1)

    rc, out = correr(["HTEST", "6", "--doc", str(doc)])
    chk("zip con sufijo «-descarga (2)» no revienta y mapea", rc == 0, f"(rc {rc})")
    chk("«Todo.» (una palabra) mapea a su bloque", "no coincide" not in out and "c6-TODO__v1" in out,
        f"({[x for x in out.splitlines() if 'TODO' in x or 'coincide' in x][:2]})")
    chk("seco: zip + sueltos iguales → sólo __v1/__v2, sin __v3/__v4", rc == 0 and "__v3" not in out
        and "c6-HOOK__v1" in out and "c6-HOOK__v2" in out, f"({[x for x in out.splitlines() if 'HOOK' in x]})")
    chk("seco: no escribe nada", not list((td / "ad6").glob("*.mp4")))

    rc, out = correr(["HTEST", "6", "--doc", str(doc), "--aplicar"])
    hechos = sorted(p.name for p in (td / "ad6").glob("*.mp4"))
    chk("aplicar: 3 mp4 (HOOK ×2 + TODO ×1), sin duplicados", rc == 0 and hechos == ["c6-HOOK__v1.mp4", "c6-HOOK__v2.mp4",
                                                                                   "c6-TODO__v1.mp4"], f"({hechos})")
    chk("aplicar: los bytes son las 2 tomas distintas", {(td / "ad6" / h).read_bytes() for h in hechos[:2]} == {A1, A2})
    rc, out = correr(["HTEST", "6", "--doc", str(doc), "--aplicar"])
    chk("re-correr aplicar no agrega nada", rc == 0 and sorted(p.name for p in (td / "ad6").glob("*.mp4")) == hechos)
    chk("los zips y sueltos siguen en _flow (no se borra nada)",
        len(list(bj.rglob("*.zip"))) == 1 and len(list((bj / "aroll").glob("*.mp4"))) == 3)

    # 5. b-roll suelto → adN/<id>.mp4 (COPIA)
    hx = dl / "HX"
    br = hx / "_flow" / "bajadas-1211" / "broll"
    br.mkdir(parents=True)
    (hx / "ad2").mkdir()
    X1, X1b, X2, X3, OTRO = (bytes([i]) * 300 for i in range(1, 6))
    for nom, datos in (("ad2-B1.mp4", X1), ("ad2-B1-2.mp4", X1b), ("ad2-B2.mp4", X2), ("ad2-B3.mp4", X3), ("ad2-B9.mp4", X3)):
        (br / nom).write_bytes(datos)
    (hx / "ad2" / "c2-02.mp4").write_bytes(X2)                                    # ya copiado antes: idéntico
    (hx / "ad2" / "c2-03.mp4").write_bytes(OTRO)                                  # otro archivo con ese nombre
    (br / "ad2-B4.jpg").write_bytes(X2 + b"jpg")                                  # 13-11 (H76): IMAGEN fija bajada
    ps = [{"n": 2, "brolls": [{"n": k, "id": f"c2-0{k}", "banco": ""} for k in (1, 2, 3, 4)]},
          {"n": 3, "brolls": [{"n": k, "id": f"c3-P0{k}", "banco": ""} for k in (1, 2)]}]

    def _bloque(k):
        return (f"**0{k} · plano {k}**\nNanobanana:\n```\nugc, iphone shot. imagen del plano {k}, larga.\n```\n"
                f"Veo:\n```\nHandheld shot. The plano {k} moves slowly. No dialogue.\n```\n\n")
    hdoc = dl / "hx.md"     # c2 numera 1..3 = el PDF · c3 numera 1..3 y el PDF 1..2 (como H29: no se copia)
    fija4 = ("**04 · plano 4**\nNanobanana:\n```\nugc, iphone shot. imagen del plano 4, larga.\n```\n"
             "Veo:\n```\n— **IMAGEN fija**, no se anima\n```\n\n")
    hdoc.write_text("## HX · c2\n\n" + "".join(_bloque(k) for k in (1, 2, 3)) + fija4 +
                    "## HX · c3\n\n" + "".join(_bloque(k) for k in (1, 2, 3)), encoding="utf-8")
    (br / "ad3-B1.mp4").write_bytes(X1)
    try:
        sin_doc = [d for _, d, _ in O.plan_copias(hx, "HX", ps, []) if d]
        chk("b-roll: sin doc de Flow no se copia nada", not sin_doc, f"({sin_doc})")
        plan = O.plan_copias(hx, "HX", ps, [hdoc])
        dest = {o.name: (d.relative_to(hx).as_posix() if d else None) for o, d, _ in plan}
        chk("b-roll: B1 → ad2/c2-01.mp4 · B1-2 → _variantes/c2-01__v2.mp4",
            dest.get("ad2-B1.mp4") == "ad2/c2-01.mp4" and dest.get("ad2-B1-2.mp4") == "ad2/_variantes/c2-01__v2.mp4", f"({dest})")
        chk("b-roll: idéntico ya en el ad → no se copia; OTRO con ese nombre → no se toca; B9 fuera del PDF → no",
            dest.get("ad2-B2.mp4") is None and dest.get("ad2-B3.mp4") is None and dest.get("ad2-B9.mp4") is None, f"({dest})")
        chk("b-roll IMAGEN fija (13-11): ad2-B4.jpg → ad2/c2-04.jpg", dest.get("ad2-B4.jpg") == "ad2/c2-04.jpg", f"({dest})")
        O.copiar(plan)
        chk("b-roll: COPIA (el original sigue en bajadas-*) y con los mismos bytes",
            (br / "ad2-B1.mp4").exists() and (hx / "ad2" / "c2-01.mp4").read_bytes() == X1
            and (hx / "ad2" / "_variantes" / "c2-01__v2.mp4").read_bytes() == X1b
            and (hx / "ad2" / "c2-03.mp4").read_bytes() == OTRO)
        chk("b-roll: doc con numeración ≠ PDF (c3: 3 vs 2) → esa pieza no se copia",
            dest.get("ad3-B1.mp4") is None and any("numera" in m for o, _, m in plan if o.name == "ad3-B1.mp4"),
            f"({[(o.name, m) for o, _, m in plan if o.name.startswith('ad3')]})")
        chk("b-roll: re-correr no copia nada", not [d for _, d, _ in O.plan_copias(hx, "HX", ps, [hdoc]) if d])
    except (AttributeError, TypeError) as e:
        chk("existe ordenar_ads.plan_copias / copiar (b-roll suelto → adN/<id>.mp4)", False, f"({e})")

    # 4. clips mudos de H74 ad2 (config real, sólo lectura) + hoja los cuenta
    try:
        p2 = O.piezas("H74")[1]
        chk("H74 ad2: 3 clips mudos c2-01..c2-03 con n 1..3 (= Flow B1–B3)",
            [(b["n"], b["id"]) for b in p2["brolls"]] == [(1, "c2-01"), (2, "c2-02"), (3, "c2-03")],
            f"({[(b['n'], b['id']) for b in p2['brolls']]})")
        for k in (1, 2, 3):
            (hx / "ad2" / f"c2-0{k}.mp4").write_bytes(bytes([k]) * 10)
        _, (oa, na, ob, nb, estado) = O.hoja(hx, "H74", p2, {})
        chk("H74 ad2: hoja cuenta 3/3 clips mudos", (ob, nb) == (3, 3), f"({ob}/{nb} · {estado[:50]})")
    except Exception as e:  # noqa: BLE001
        chk("H74 ad2: piezas/hoja", False, f"({type(e).__name__}: {e})")

    # 6. etiqueta repetida: hoja usa los mismos ids que desempacar (ids_bloques)
    (hx / "ad7").mkdir()
    for k in (1, 2):
        (hx / "ad7" / f"c7-PRUEBA-SOCIAL-B{k}__v1.mp4").write_bytes(b"x")
    p7 = {"n": 7, "titulo": "t", "ref": "", "bloques": [(1, "PRUEBA SOCIAL", "a"), (2, "PRUEBA SOCIAL", "b")],
          "vo": "", "brolls": [], "pov": []}
    _, (oa, na, *_r) = O.hoja(hx, "H74", p7, {})
    chk("hoja: etiqueta repetida (`-B<k>` de ids_bloques) cuenta 2/2", (oa, na) == (2, 2), f"({oa}/{na})")

# H74 real, en SECO (sólo lee): ad6 (zips con sufijo + sueltos), ad4 («Todo.») y ad3 (dualcast)
D.DL = DLR
H74DOC = DLR / "MENTRA-H74-PRODUCCION.md"
if H74DOC.exists() and (DLR / "H74" / "ad6" / "_CLIPS.md").exists():
    for N, tot in ((6, 7), (4, 7), (3, 9)):
        rc, out = correr(["H74", str(N), "--doc", str(H74DOC)])
        chk(f"H74 ad{N} real (seco): rc 0 · {tot}/{tot} bloques · sin __v3", rc == 0 and f"{tot}/{tot} bloques" in out
            and "__v3" not in out, f"(rc {rc} · {[x for x in out.splitlines() if '/' in x and 'bloques' in x]})")
else:
    print("(sin H74 en disco: se saltea la prueba real)")

print("\nOK" if not fallas else f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
sys.exit(1 if fallas else 0)
