# -*- coding: utf-8 -*-
"""test_producto_mentra_adjunto.py — (13-11, HERRAMIENTA; Leandro 22:1x) «siempre que el prompt hable de Mentra, se
debe poner la imagen de Mentra»: toda imagen cuyo prompt NOMBRA «Mentra» (sin importar mayúsculas) lleva
`productoMentra.png` adjunto. Madre, derivada, b-roll, b-roll copia de otro, `adjuntar` explícito y clip mudo; aunque
el padre ya tenga el frasco (el prompt dice «la foto adjunta»).
Falla medida: H76 c1 B12–B18, B20, B21 (pilot Cola Flow 0.7.2.18) salieron «_copia de «H76c1 B1»_ → renombrar …» SIN
la foto: `adjuntos_flow.broll()` sumaba el frasco sólo en `elif not copia:` y la derivada de imagen sólo «si lo suma
ella» → Cola Flow mandó `adjuntos: []` y las imágenes salieron con un frasco inventado. Pasó también con Claude in
Chrome (los agentes pegan con `asistido_flow.py --pegar` y adjuntan lo que dice esa misma línea).
Copia la forma de test_doc_flow_adjuntos.py (chk + fallas + exit 1; el doc se arma en un temporal con
pdf_produccion_desde_bloques + pdf_auditoria, como su `doc_pdf`). Nada vivo se escribe: ni el doc de H76, ni
`Downloads/H76/_flow/cola.json`, ni el portapapeles, ni la bitácora (la CLI de asistido se corre sólo en el caso que
FRENA, que sale antes de copiar y de anotar).
  1. criterio único `etiqueta_mentra.nombra_mentra` / `falta_producto` (el que importan los tres)
  2. `avatar_a_adjuntar.adjuntos_flow` sintético: madre · derivada con padre que ya tiene frasco · b-roll copia ·
     `adjuntar: avatar` · «MENTRA» sólo en mayúscula · clip mudo · b-roll sin Mentra (no suma nada)
  3. H76 real, armado en un temporal: c1 B12–B18, B20, B21 = «copia de «…» + adjuntá `productoMentra.png`»; toda otra
     línea de Flow = la del doc tal como salió el 13-11 (fixture); ninguna imagen nombra Mentra sin el producto
  4. `cola.cola_desde_doc` sobre el fixture → aviso ⛔ en `avisos` en exactamente esas 9; sobre el doc nuevo, ninguno
  5. `asistido_flow`: `--pegar B12-imagen` sobre el fixture → rojo, código ≠ 0, sin el texto del prompt
  6. regresión: todos los docs del disco (como test_asistido_derivada_broll.py) — cuántas imágenes nombran Mentra sin
     el producto (informa); H75 y H76 rearmados con el generador nuevo → 0
"""
import contextlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
for _p in (EDIC / "scripts" / "flow", EDIC / "scripts" / "pdf", EDIC / "scripts" / "comun", EDIC):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
FIX = Path(__file__).resolve().parent / "fixtures_producto_mentra" / "MENTRA-H76-PRODUCCION.sin-producto-1311.md"
FOTO = "productoMentra.png"
MAL_H76 = {12: 1, 13: 12, 14: 12, 15: 12, 16: 1, 17: 1, 18: 1, 20: 12, 21: 10}   # B<K> de c1: copia de B<padre>
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def doc_tanda(td, T):
    """El doc de producción de `T` (config de analisis/ + doc de bloques de guiones/<T>/) armado en `td`, sin .html.
    La forma de test_doc_flow_adjuntos.doc_pdf (que es sólo H74, con el spec migrado). -> el .md gemelo."""
    td = Path(td)
    cfg = json.loads((EDIC / "analisis" / f"_pdf-{T.lower()}-produccion.json").read_text(encoding="utf-8"))
    cfg["out"], cfg["html"] = str(td / f"MENTRA-{T}-PRODUCCION.pdf"), False
    cp = td / f"_pdf-{T.lower()}-produccion.json"
    cp.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    import avatar_a_adjuntar
    import pdf_produccion_desde_bloques as PB
    avatar_a_adjuntar.DESCARGAS = td           # nada de copias «<T>-AVATAR-…» en Downloads
    with contextlib.redirect_stdout(io.StringIO()):
        PB.main(str(cp), str(next((EDIC / "guiones" / T).glob("*-avatar-bloques.md"))), T)
    r = subprocess.run([sys.executable, "-P", str(EDIC / "pdf_auditoria.py"), str(cp)], capture_output=True,
                       text=True, encoding="utf-8", cwd=str(EDIC), env=ENV)
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    return td / f"MENTRA-{T}-PRODUCCION.md"


def lineas_flow(md):
    """{renombrar: línea `_adjuntá …_ / _copia de …_ → renombrar «…»`} del doc."""
    out = {}
    for ln in Path(md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^_(?:adjuntá|copia de)\b.*→ renombrar «([^»]+)»\s*$", ln)
        if m:
            out[m.group(1)] = ln.strip()
    return out


def sin_producto(A, EM, md):
    """[(T c<N> etiqueta)] de las imágenes del doc cuyo prompt nombra Mentra y cuyo texto previo (la línea de Flow) no
    trae productoMentra.png — con el criterio compartido si existe; si no, con /mentra/i (para contar lo viejo)."""
    txt = Path(md).read_text(encoding="utf-8", errors="replace")
    falta = getattr(EM, "falta_producto", None) or (lambda t, ctx: bool(re.search("mentra", t, re.I)) and FOTO not in ctx)
    out = []
    for m in re.finditer(r"^## (H\d+) · c(\d+)\b", txt, re.M):
        T, n = m.group(1), int(m.group(2))
        for c, et, t, ctx in A.unidades(A.seccion(Path(md), T, n), con_ctx=True):
            if (c == "img" or et.endswith("-imagen")) and falta(t, ctx):
                out.append(f"{T} c{n} {et.split()[0]}")
    return out


if __name__ == "__main__":
    import asistido_flow as A
    import avatar_a_adjuntar as AA
    import cola as C
    import etiqueta_mentra as EM

    # ---- 1. el criterio único
    nm, fp = getattr(EM, "nombra_mentra", None), getattr(EM, "falta_producto", None)
    chk("etiqueta_mentra.nombra_mentra existe", callable(nm))
    chk("etiqueta_mentra.falta_producto existe", callable(fp))
    if callable(nm) and callable(fp):
        chk("nombra_mentra: «Mentra», «MENTRA» y «mentra» sí; un prompt sin la palabra, no",
            nm("el frasco de gotero Mentra") and nm("el gotero dibujado con «MENTRA»") and nm("mentra") and
            not nm("un esqueleto en la cama de noche") and not nm(""))
        chk("falta_producto: lista de nombres o texto de la línea; sin Mentra nunca falta",
            fp("frasco Mentra", []) and fp("frasco Mentra", ["h ROBERTO(9).png"]) and not fp("frasco Mentra", [FOTO])
            and not fp("frasco Mentra", [r"C:\Users\user\Downloads\AVATARS\productoMentra.png"])
            and fp("frasco Mentra", "_copia de «H76c1 B1»_ → renombrar «H76c1 B12»")
            and not fp("frasco Mentra", "_copia de «H76c1 B1» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B12»")
            and not fp("un esqueleto", []))

    # ---- 2. adjuntos_flow sintético (la forma de las secciones de pdf_produccion_desde_bloques)
    v = {"n": "H99 · c1", "secciones": [
        {"t": "PROMPT DE IMAGEN — Madre", "texto": ""},
        {"t": "PROMPT DE IMAGEN — Derivada", "texto": ""},
        {"t": "B-ROLL A GENERAR", "tabla": {"rows": [[f"<b>b{k}</b><br/>título", "Nanobanana: …"] for k in range(1, 5)]}},
        {"t": "CLIPS MUDOS", "tabla": {"rows": [["<b>01 · texto</b>", "Nanobanana: …"]]}}]}
    c = {"avatar": "h ROBERTO(9).png"}
    p = {"imagenes": [("Madre", "", "ugc, iphone shot. Un hombre sostiene el frasco de gotero Mentra a la altura del pecho."),
                      ("Derivada", "", "Sobre «Madre»: el mismo hombre, ahora sentado, con el mismo frasco de gotero Mentra.")],
         "broll": [{"id": "b1", "nanobanana": "Render 3d: un esqueleto acostado en la cama de noche."},
                   {"id": "b2", "nanobanana": "Sobre «b1»: el mismo esqueleto mira el frasco de gotero Mentra en su mano."},
                   {"id": "b3", "nanobanana": "ugc, iphone shot. MISMO hombre de la foto adjunta con el frasco de gotero "
                                              "Mentra en la mesa.", "adjuntar": "avatar"},
                   {"id": "b4", "nanobanana": "Sobre «b1»: el esqueleto sostiene un gotero con la palabra «MENTRA»."}],
         "clips": [{"titulo": "01 · texto", "nanobanana": "Fondo liso; abajo el frasco de gotero MENTRA."}]}
    with contextlib.redirect_stdout(io.StringIO()):
        AA.adjuntos_flow(v, "H99", 1, c, p)
    s = v["secciones"]
    der = s[1]["texto"]
    filas = [f[1].split("<br/>")[0] for f in s[2]["tabla"]["rows"]]
    clip = s[3]["tabla"]["rows"][0][1].split("<br/>")[0]
    chk("madre que nombra Mentra: adjunta la foto", f"<code>{FOTO}</code>" in s[0]["texto"], f"({s[0]['texto']})")
    chk("derivada cuyo padre YA tiene el frasco: copia de la madre + adjuntá la foto",
        der.startswith(f"<i>copia de «H99c1 Madre MADRE» + adjuntá <code>{FOTO}</code></i> → renombrar «H99c1 Derivada»")
        and s[1]["flow"]["adjuntos"] == [FOTO], f"({der} · {s[1].get('flow')})")
    chk("b-roll sin Mentra: nada", filas[0] == "<i>adjuntá: nada (sólo texto)</i> → renombrar «H99c1 B1»", f"({filas[0]})")
    chk("b-roll «Sobre «B-ROLL 1»» con el frasco: «copia de «…» + adjuntá productoMentra.png»",
        filas[1] == f"<i>copia de «H99c1 B1» + adjuntá <code>{FOTO}</code></i> → renombrar «H99c1 B2»", f"({filas[1]})")
    chk("b-roll con `adjuntar: avatar` que nombra Mentra: avatar + la foto",
        filas[2] == f"<i>adjuntá: <code>h ROBERTO(9).png</code> + <code>{FOTO}</code></i> → renombrar «H99c1 B3»",
        f"({filas[2]})")
    chk("b-roll copia que nombra «MENTRA» sólo en mayúscula: también",
        filas[3] == f"<i>copia de «H99c1 B1» + adjuntá <code>{FOTO}</code></i> → renombrar «H99c1 B4»", f"({filas[3]})")
    chk("clip mudo con «MENTRA»: la foto", clip == f"<i>adjuntá: <code>{FOTO}</code></i> → renombrar «H99c1 B1»", f"({clip})")
    with contextlib.redirect_stdout(io.StringIO()):
        AA.adjuntos_flow(v, "H99", 1, c, p)            # 2.ª pasada (b-roll): no duplica la línea
    chk("b-roll: una 2.ª pasada no duplica la línea", s[2]["tabla"]["rows"][1][1].count("→ renombrar") == 1,
        f"({s[2]['tabla']['rows'][1][1][:200]})")

    # ---- 3 · 4 · 6. H76 real (temporal) + el fixture (el doc tal como salió el 13-11)
    vivo = DL / "MENTRA-H76-PRODUCCION.md"
    cola_viva = DL / "H76" / "_flow" / "cola.json"
    antes = {f: f.stat().st_mtime for f in (vivo, cola_viva) if f.exists()}
    viejas = lineas_flow(FIX)
    with tempfile.TemporaryDirectory() as td:
        md = doc_tanda(Path(td), "H76")
        nuevas = lineas_flow(md)
        esp = {f"H76c1 B{k}": f"_copia de «H76c1 B{pk}» + adjuntá `{FOTO}`_ → renombrar «H76c1 B{k}»"
               for k, pk in MAL_H76.items()}
        mal = {r: nuevas.get(r) for r in esp if nuevas.get(r) != esp[r]}
        chk("H76 c1 B12–B18, B20, B21: «copia de «…» + adjuntá `productoMentra.png`»", not mal, f"({mal})")
        otras = {r: (viejas.get(r), nuevas.get(r)) for r in set(viejas) | set(nuevas)
                 if r not in esp and viejas.get(r) != nuevas.get(r)}
        chk(f"H76: las otras {len(set(viejas) - set(esp))} líneas de Flow, iguales a las del 13-11", not otras,
            f"({sorted(otras.items())[:3]})")
        sp76 = sin_producto(A, EM, md)
        chk("H76 rearmado: ninguna imagen nombra Mentra sin el producto", not sp76, f"({sp76})")

        r_fix = C.cola_desde_doc("H76", [FIX])
        al = [a for a in r_fix["avisos"] if FOTO in a]
        al_et = sorted(int(m.group(1)) for a in al for m in [re.match(r"ad1 B(\d+)\b", a)] if m)
        chk("cola (fixture 13-11): aviso ⛔ en exactamente c1 B12–B18, B20, B21",
            al_et == sorted(MAL_H76) and len(al) == 9 and all("⛔" in a for a in al), f"({al[:2]} · {al_et})")
        r_nue = C.cola_desde_doc("H76", [md])
        chk("cola (doc rearmado): sin avisos de producto", not [a for a in r_nue["avisos"] if FOTO in a],
            f"({r_nue['avisos'][:3]})")
        b12 = next((x for x in r_nue["items"] if x["id"] == "c1-broll-B12"), {})
        chk("cola (doc rearmado): c1 B12 = derivada de B1 + adjuntos [productoMentra.png]",
            b12.get("adjuntos") == [FOTO] and b12.get("derivada_de") == "c1-broll-B1", f"({ {k: b12.get(k) for k in ('adjuntos', 'derivada_de')} })")
        chk("cola.alarma_producto (sintético): imagen que nombra Mentra sin la foto → aviso; con la foto o sin Mentra → no",
            hasattr(C, "alarma_producto") and len(C.alarma_producto([
                {"carpeta": "ad1", "etiqueta": "B2", "prompt_imagen": "frasco de gotero Mentra", "adjuntos": []},
                {"carpeta": "ad1", "etiqueta": "B3", "prompt_imagen": "frasco de gotero Mentra", "adjuntos": [FOTO]},
                {"carpeta": "ad1", "etiqueta": "B4", "prompt_imagen": "un esqueleto", "adjuntos": []},
                {"carpeta": "ad1", "etiqueta": "b1", "prompt_imagen": None, "adjuntos": []}])) == 1)

        # ---- 5. asistido_flow: la unidad que frena (función) y la CLI en el caso que frena (sale antes de copiar/anotar)
        fn = getattr(A, "sin_producto", None)
        u_fix = A.unidades(A.seccion(FIX, "H76", 1), con_ctx=True)
        u_nue = A.unidades(A.seccion(md, "H76", 1), con_ctx=True)
        if callable(fn):
            frena = sorted(int(re.match(r"B(\d+)", u[1]).group(1)) for u in u_fix if fn(*u))
            chk("asistido.sin_producto (fixture): frena exactamente c1 B12–B18, B20, B21", frena == sorted(MAL_H76),
                f"({frena})")
            chk("asistido.sin_producto (doc rearmado): no frena nada", not [u[1] for u in u_nue if fn(*u)])
            chk("asistido.sin_producto: los videos (Veo) no se miran (adjuntos = de la imagen)",
                not any(fn(*u) for u in u_fix if u[1].endswith("-video")))
            b12t = next(u[2] for u in u_fix if u[1] == "B12-imagen")
            cli = subprocess.run([sys.executable, "-P", str(EDIC / "scripts/flow/asistido_flow.py"), "H76", "ad1",
                                  "--pegar", "B12-imagen", "--doc", str(FIX)],
                                 capture_output=True, text=True, encoding="utf-8", env=ENV)
            chk("asistido --pegar B12-imagen (fixture): rojo, código ≠ 0 y SIN el texto del prompt",
                cli.returncode not in (0, None) and "⛔" in cli.stdout + cli.stderr and FOTO in cli.stdout + cli.stderr
                and b12t[:60] not in cli.stdout + cli.stderr, f"(rc {cli.returncode} · {(cli.stdout + cli.stderr)[-300:]})")
        else:
            chk("asistido_flow.sin_producto existe (la CLI no se corre sin él: copiaría al portapapeles)", False)

    # ---- 6. regresión: todos los docs del disco (informa) + H75 rearmado (0)
    docs = sorted(DL.glob("MENTRA-H*-PRODUCCION*.md")) + sorted(DL.glob("H*/_flow/h*.md"))
    tot = 0
    print("\n  imágenes que nombran Mentra sin productoMentra.png en su línea, por doc del disco:")
    for d in docs:
        n = len(sin_producto(A, EM, d))
        tot += n
        if n:
            print(f"   · {d.name}: {n}")
    print(f"   = {tot} en {len(docs)} docs (lo viejo queda como está: el freno de asistido_flow lo para al pegar)")
    with tempfile.TemporaryDirectory() as td:
        sp75 = sin_producto(A, EM, doc_tanda(Path(td), "H75"))
        chk("H75 rearmado: ninguna imagen nombra Mentra sin el producto", not sp75, f"({sp75})")

    chk("el doc de H76 y su cola.json no se tocaron", antes == {f: f.stat().st_mtime for f in antes})
    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
