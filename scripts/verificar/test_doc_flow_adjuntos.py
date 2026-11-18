# -*- coding: utf-8 -*-
"""test_doc_flow_adjuntos.py — el doc de producción dice, para Flow, QUÉ ADJUNTAR y CÓMO RENOMBRAR cada imagen, y lo
saca del SPEC (12-11, HERRAMIENTA). Hasta H74 lo escribía el coordinador a mano en `Downloads/<T>/_flow/brief-<t>.md`
(tablas de madres, b-roll, copias e Iniciar) y el doc imprimía sólo «adjuntá la foto del frasco»: el avatar faltaba.
Copia la forma de test_vigilar_bajadas.py (chk + fallas + exit 1). TODO corre sobre COPIAS en un temporal: el doc vivo
(`Downloads/MENTRA-H74-PRODUCCION.md`), su PDF y `Downloads/H74/` no se tocan (dos agentes generan H74 con él).
  1. «El video, en orden» respeta el `mapa`: H74 c1 = cada bloque con SU derivada (antes, la madre en los 6).
  2. madres: avatar + frasco (c3, c5, c6) · pizarra faceless sin nada (c1) · bocas sólo su avatar (c4, `sin_frasco`).
  3. b-roll y clips mudos: `_adjuntá: …_ → renombrar «H74c<N> B<K>»` (la tabla completa contra brief-h74.md la
     compara test_brief_tanda_flow.py).
  4. `solo_edicion`: [TARJETAS · OFERTA] de c4 no se genera y va en EN EDICIÓN = lo que hacía `post_h74.py` a mano.
  5. gate: madre o b-roll «de la foto adjunta» sin avatar declarado → corta desde H75; en H74, aviso `~~`.
  6. `asistido_flow.unidades` (lo que pegan los agentes con `--pegar`): doc nuevo = doc vivo en H74 (sólo cambia el
     ORDEN de c1, por el punto 1; el spec lleva lo corregido a mano después de generar: `a_mano_h74`) y, en H73/H29, igual al módulo anterior con y sin las líneas `_adjuntá`.
`armar(td)` y `doc_pdf(td, md)` se importan desde test_brief_tanda_flow.py.
"""
import contextlib
import importlib.util
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
for _p in (EDIC / "scripts" / "flow", EDIC / "scripts" / "pdf"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

# lo que brief-h74.md decía a mano, escrito donde va: en el spec (la «migración» del spec de H74; el vivo, en
# guiones/H74, no se toca mientras docs-h74 trabaja)
AVATAR = {"2": "h RICARDO(46).png", "3": "h ROBERTO(9).png", "5": "h DANIEL(36).png", "6": "m CLAUDIA(21).png"}
ADJ_BROLL = {"c3-B01-COMPANERO-OIDO": "h ALBERTO(3).png",      # otro avatar (el compañero de la VO)
             "c5-B08-LABURO": "madre", "c6-B03-VUELTAS-EN-LA-CAMA": "madre"}   # ■ mismo lugar que el a-roll
BOCAS = ["h RAMIRO(5).png", "m BEATRIZ(8).png", "h Gustavo.png", "m ELSA(59).png", "h JORGE (frank).png",
         "m LILIANA (24).png", "m SUSANA(25).jpeg"]
TARJETAS = "TARJETAS · OFERTA"
# Lo corregido a mano DESPUÉS de generar H74 (brief-h74.md § Regeneración p3 y p4, 12-11), escrito donde va: en el spec.
# p4 (Leandro): las 7 bocas sin ojos ni manos = RÉPLICA susurrada de keWQ (doc de bloques y doc de producción).
# p3 (coordinador): c3 B6 «SIN ANTEOJOS» + B7, y el TODO de c4 «Todo. Todo.» sin «Posta.» (sólo el doc de producción).
REF_C4 = "keWQXADKt2augKYk"
MADRE_P4 = (("Macro de su boca centrada, ", "Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la "
             "nariz, labios grandes al centro, mentón abajo; "), (", mirada baja, sin manos.", ", sin manos en cuadro."))
TODO_P3 = ("Todo. Pensalo un segundo. Fijate bien en esto. Guardate este dato. Te lo digo en serio. Es un punto clave. Es "
           "así, de verdad. Quedate con esto.")          # relleno = el 2.º «Todo.» de repuesto + lo de antes sin «Posta.»
B7_C3 = {"id": "c3-B07-SE-DUERME", "titulo": "el guardia se duerme en su cama de mañana", "para": "c3 [PRUEBA SOCIAL]",
         "tramo": "me quedo dormido enseguida.", "org": "madre", "estilo": "ACTING",
         "nanobanana": "ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 47 años, sin canas, SIN ANTEOJOS, remera "
                       "gris, acostado de costado en su cama de mañana, persiana baja con luz tenue que se filtra, la cara "
                       "hacia cámara, ojos cerrados, relajado.",
         "veo": "Static shot. He sinks into the pillow, breathes out slowly and falls asleep. Mouth closed. No dialogue.",
         "nota": "OTRO espacio que la garita: ADJUNTAR la foto de REFERENCIA `Downloads/AVATARS/h ROBERTO(9).png`."}


def a_mano_h74(d, G):
    """p3 + p4 sobre el spec ya migrado (c4 en `imagenes`). Cada reemplazo, exactamente donde estaba."""
    c4 = d["creativos"]["4"]
    for viejo, nuevo in MADRE_P4:
        assert all(pr.count(viejo) == 1 for _, _, pr in c4["imagenes"]), viejo
    c4["imagenes"] = [[n, o, pr.replace(*MADRE_P4[0]).replace(*MADRE_P4[1])] for n, o, pr in c4["imagenes"]]
    c4.update({"winner": REF_C4, "direccion_voz": "susurra",
               "off_screen": {n: {"ve": "la boca", "corta": ["ojos", "manos"]} for n, _, _ in c4["imagenes"]}})
    assert c4["relleno"]["TODO"] == TODO_P3[6:] + " Posta."
    c4["relleno"]["TODO"] = TODO_P3
    f = G / "_raw" / "broll-c3.json"
    bl = json.loads(f.read_text(encoding="utf-8"))
    b6 = next(b for b in bl if b["id"] == "c3-B06-LLEGA-A-CASA")
    assert b6["nanobanana"].count("sin canas, campera") == 1
    b6["tramo"] = "y ahora " + b6["tramo"]
    b6["nanobanana"] = b6["nanobanana"].replace("sin canas, campera", "sin canas, SIN ANTEOJOS, campera")
    f.write_text(json.dumps(bl + [B7_C3], ensure_ascii=False, indent=1), encoding="utf-8")


def migrar_h74(G, a_mano=True):
    """El spec de H74 + los campos nuevos. c4 vuelve a `imagenes`+`mapa` (post_h74 lo había pasado a `raw_file` sólo
    para sacar el bloque de las tarjetas) con `solo_edicion`. `a_mano`: + lo corregido a mano después (`a_mano_h74`)."""
    sp = G / "_bloques-h74.json"
    d = json.loads(sp.read_text(encoding="utf-8"))
    C = d["creativos"]
    for n, av in AVATAR.items():
        C[n]["avatar"] = av
    raw = (G / C["4"]["raw_file"]).read_text(encoding="utf-8")
    imgs = re.findall(r"^### ▸ Imagen \*\*([^*]+)\*\* \(([^)]+)\)\s*\n\s*\n`Nanobanana Pro:` `(.+)`\s*$", raw, re.M)
    nombres = [i[0] for i in imgs]
    mapa, voces = {}, {}
    for im, et, gen, ed in re.findall(r"^▸ \*\*a-roll: ([^*]+)\*\*\s*\n\*\*\[([^\]]+)\]\*\* `\[UGC, (MALE|FEMALE), (\d+),",
                                      raw, re.M):
        mapa[et] = nombres.index(im.strip())
        voces[im.strip()] = [gen, int(ed)]
    c4 = {k: v for k, v in C["4"].items() if k not in ("raw_file", "raw")}
    c4.update({"imagenes": [list(i) for i in imgs], "mapa": mapa, "voces": voces, "multi_avatar": True,
               "avatares": dict(zip(nombres, BOCAS)),
               "sin_frasco": "vox-pop de bocas en macro: sin gotero (excepción aprobada por Leandro el 12-11)",
               "solo_edicion": {TARJETAS: "tarjetas en pantalla y logo con bajada, en EDICIÓN"}})
    c4["relleno"] = {k: v for k, v in (c4.get("relleno") or {}).items() if k != TARJETAS}   # el relleno de mentira
    C["4"] = c4
    if a_mano:
        a_mano_h74(d, G)
    sp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    for f in d.get("broll_files", []):
        bl = json.loads((G / f).read_text(encoding="utf-8"))
        for b in bl:
            if b["id"] in ADJ_BROLL:
                b["adjuntar"] = ADJ_BROLL[b["id"]]
        (G / f).write_text(json.dumps(bl, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(imgs), mapa


def armar(td, tanda="H74", migrar=True, sacar_avatar=None, a_mano=True):
    """Copia guiones/H74 a `td/<tanda>/`, migra el spec y corre armar_bloques. -> (proceso, ruta del avatar-bloques)."""
    G = Path(td) / tanda
    shutil.copytree(EDIC / "guiones" / "H74", G)
    if migrar:
        migrar_h74(G, a_mano)
    if sacar_avatar:
        sp = G / "_bloques-h74.json"
        d = json.loads(sp.read_text(encoding="utf-8"))
        d["creativos"][sacar_avatar].pop("avatar", None)
        sp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([sys.executable, "-P", str(EDIC / "armar_bloques.py"), str(G / "mentra-h74-jueves-6.md")],
                       capture_output=True, text=True, encoding="utf-8", env={**__import__("os").environ,
                                                                              "PYTHONIOENCODING": "utf-8"})
    return r, G / "mentra-h74-jueves-avatar-bloques.md"


def doc_pdf(td, bloques_md):
    """El config de H74 (copia, salida al temporal, sin .html) → pdf_produccion_desde_bloques + pdf_auditoria.
    -> el .md gemelo."""
    td = Path(td)
    cfg = json.loads((EDIC / "analisis" / "_pdf-h74-produccion.json").read_text(encoding="utf-8"))
    cfg["out"], cfg["html"] = str(td / "MENTRA-H74-PRODUCCION.pdf"), False
    cp = td / "_pdf-h74-produccion.json"
    cp.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    import avatar_a_adjuntar
    import pdf_produccion_desde_bloques as PB
    avatar_a_adjuntar.DESCARGAS = td           # nada de copias «<T>-AVATAR-…» en Downloads
    with contextlib.redirect_stdout(io.StringIO()):
        PB.main(str(cp), str(bloques_md), "H74")
    r = subprocess.run([sys.executable, "-P", str(EDIC / "pdf_auditoria.py"), str(cp)], capture_output=True,
                       text=True, encoding="utf-8", cwd=str(EDIC),
                       env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    return td / "MENTRA-H74-PRODUCCION.md"


def seccion(md, n):
    t = Path(md).read_text(encoding="utf-8")
    m = re.search(rf"^## H74 · c{n}\b.*$", t, re.M)
    fin = re.search(r"^## ", t[m.end():], re.M)
    return t[m.end(): m.end() + fin.start()] if fin else t[m.end():]


def en_orden(sec):
    """columna «imagen» de «El video, en orden» → [nombre de la imagen de cada bloque]."""
    return [re.sub(r"\s*\((?:madre|derivada de)[^)]*\)\s*$", "", ln.split("|")[4].strip())
            for ln in sec.splitlines() if re.match(r"\|\s*\d+\s*\|", ln)]


def lineas_flow(sec):
    """[(encabezado o B-ROLL, línea _adjuntá/_copia de … → renombrar «…»)] en el orden del doc."""
    out, cab = [], ""
    for ln in sec.splitlines():
        if ln.startswith(("#### Paso", "**B-ROLL", "**0", "**1")):
            cab = ln
        elif "→ renombrar «" in ln:
            out.append((cab, ln.strip()))
    return out


fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


if __name__ == "__main__":
    import asistido_flow as A

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        r, bmd = armar(td)
        chk("armar_bloques corre con el spec migrado", r.returncode == 0, r.stdout[-400:] + r.stderr[-400:])
        if r.returncode:
            print(f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
            sys.exit(1)
        md = doc_pdf(td, bmd)
        vivo = DL / "MENTRA-H74-PRODUCCION.md"

        # 1. «El video, en orden» = el mapa
        c1 = en_orden(seccion(md, 1))
        esp1 = ["Oído con ondas", "Círculo", "Círculo", "Hojas y corte", "Hojas y corte", "Círculo abierto"]
        chk("c1: cada bloque con SU imagen (mapa), no la madre", c1 == esp1, f"({c1})")
        c3 = en_orden(seccion(md, 3))
        chk("c3: una sola imagen, igual que antes", set(c3) == {"Guardia en la garita"} and len(c3) == 9, f"({c3[:2]}…)")

        # 2. madres
        L = {n: lineas_flow(seccion(md, n)) for n in range(1, 7)}
        for n, av in (("3", "h ROBERTO(9).png"), ("5", "h DANIEL(36).png"), ("6", "m CLAUDIA(21).png")):
            ln = next((x for c, x in L[int(n)] if "· madre —" in c), "")
            chk(f"c{n}: la madre adjunta avatar + frasco",
                f"`{av}`" in ln and "`productoMentra.png`" in ln and re.search(rf"renombrar «H74c{n} \S+.* MADRE»", ln),
                f"({ln})")
        ln1 = [x for c, x in L[1] if c.startswith("#### Paso")]
        chk("c1 (pizarra faceless): madre sin adjuntos, 4 copias",
            len(ln1) == 5 and "nada (sólo texto)" in ln1[0] and "MADRE»" in ln1[0]
            and sum(x.startswith("_copia de «H74c1 ") for x in ln1[1:]) == 4, f"({ln1})")
        hojas = next((x for c, x in L[1] if "Hojas y corte" in c), "")
        chk("c1: «Hojas y corte» es copia de «Círculo» (su «Sobre «…»»), no de la madre",
            hojas.startswith("_copia de «H74c1 Circulo»"), f"({hojas})")
        ln4 = [x for c, x in L[4] if c.startswith("#### Paso")]
        chk("c4 (bocas): 7 madres, cada una SÓLO su avatar",
            len(ln4) == 7 and all(f"`{a}`" in x and "productoMentra" not in x for a, x in zip(BOCAS, ln4)), f"({ln4[:2]}…)")
        viejo = sum("adjuntá la foto del frasco" in seccion(md, n) for n in range(1, 7))
        chk("ya no queda la línea vieja «adjuntá la foto del frasco» sola", viejo == 0, f"({viejo} piezas)")

        # 3. b-roll y clips mudos (muestra; la tabla entera, test_brief_tanda_flow)
        def br(n, k):
            return next((x for c, x in L[n] if re.match(rf"\*\*(B-ROLL {k} |0{k} · )", c)), "")
        for n, k, esp in ((2, 1, "_adjuntá: `h RICARDO(46).png`_"), (2, 2, "_adjuntá: nada (sólo texto)_"),
                          (2, 3, "_adjuntá: `productoMentra.png`_"), (3, 1, "_adjuntá: `h ALBERTO(3).png`_"),
                          (3, 6, "_adjuntá: `h ROBERTO(9).png`_"), (5, 8, "_adjuntá: la imagen «H74c5 "),
                          (6, 2, "_adjuntá: `m CLAUDIA(21).png`_"), (6, 3, "_adjuntá: la imagen «H74c6 "),
                          (6, 4, "_adjuntá: nada (sólo texto)_")):
            x = br(n, k)
            chk(f"c{n} B{k}: {esp}", x.startswith(esp) and x.endswith(f"→ renombrar «H74c{n} B{k}»"), f"({x})")

        # 4. solo_edicion (c4)
        s4 = seccion(md, 4)
        chk("c4: [TARJETAS · OFERTA] no se genera (7 bloques)",
            len(re.findall(r"^#### Bloque \d+", s4, re.M)) == 7 and "Todo lo tapa" not in s4.split("### EN EDICIÓN")[0],
            f"({len(re.findall(r'^#### Bloque', s4, re.M))} bloques)")
        chk("c4: EN EDICIÓN dice el bloque de las tarjetas", re.search(r"### EN EDICIÓN[\s\S]*\[TARJETAS · OFERTA\]", s4)
            is not None)
        vivo4 = re.search(r"\n## 4 · .*?(?=\n---\n\n## 5 · )", (EDIC / "guiones/H74/mentra-h74-jueves-avatar-bloques.md")
                          .read_text(encoding="utf-8"), re.S).group(0)
        nuevo4 = re.search(r"\n## 4 · .*?(?=\n---\n\n## 5 · )", bmd.read_text(encoding="utf-8"), re.S).group(0)
        # el TODO de p3 se cambió sólo en el doc de producción: el de bloques vivo quedó con el audioline de antes
        todo_viejo = f'"Todo. {TODO_P3[6:]} Posta."'
        chk("c4: el doc de bloques vivo trae UNA vez el TODO de antes de p3", vivo4.count(todo_viejo) == 1)
        vivo4 = vivo4.replace(todo_viejo, f'"Todo. {TODO_P3}"')
        # renglones con texto (la rama `imagenes` deja un renglón vacío más después de la nota que el raw de post_h74)
        llenas = lambda s: [x for x in s.splitlines() if x.strip() and not x.startswith("> 🎬 **[")]  # noqa: E731
        chk("c4: el doc de bloques = el vivo corregido a mano (p4; + el TODO de p3) más la línea 🎬 de EDICIÓN",
            llenas(nuevo4) == llenas(vivo4) and len(llenas(nuevo4)) > 20,
            f"({len(llenas(nuevo4))} vs {len(llenas(vivo4))} renglones)")

        # 6. unidades en H74: doc nuevo = doc vivo (mismo texto y etiqueta; c1 cambia sólo el orden)
        for n in range(1, 7):
            nu = [u[:3] for u in A.unidades(A.seccion(md, "H74", n))]
            vi = A.unidades(A.seccion(vivo, "H74", n))
            igual = nu == vi if n != 1 else (sorted(nu) == sorted(vi) and nu != vi)
            chk(f"H74 c{n}: unidades del doc nuevo = del vivo" + (" (c1: mismo conjunto, otro orden)" if n == 1 else ""),
                igual, f"({len(nu)} vs {len(vi)})")
        u1 = [e for _, e, _ in A.unidades(A.seccion(md, "H74", 1))]
        chk("H74 c1: cada imagen antes de SUS bloques",
            u1 == ["img1 madre", "img2 derivada", "b1", "img3 derivada", "b2", "b3", "img4 derivada", "b4", "b5",
                   "img5 derivada", "b6"], f"({u1})")
        con = A.unidades(A.seccion(md, "H74", 3), con_ctx=True) if "con_ctx" in A.unidades.__code__.co_varnames else []
        chk("unidades(con_ctx=True) trae el contexto con el «renombrar»",
            bool(con) and "renombrar «H74c3 " in con[0][3] and [u[:3] for u in con] == A.unidades(A.seccion(md, "H74", 3)))

    # 5. gate
    with tempfile.TemporaryDirectory() as td:
        r75, _ = armar(Path(td), "H75", sacar_avatar="5")
        chk("H75: madre «de la foto adjunta» sin `avatar` → corta", r75.returncode == 1 and "c5" in r75.stdout
            and "avatar" in r75.stdout, r75.stdout[-300:])
    with tempfile.TemporaryDirectory() as td:
        r74, _ = armar(Path(td), "H74", sacar_avatar="5")
        chk("H74: lo mismo es sólo aviso (no corta a docs-h74)", r74.returncode == 0 and re.search(r"~~ c5.*avatar", r74.stdout),
            r74.stdout[-300:])
    with tempfile.TemporaryDirectory() as td:
        r0, _ = armar(Path(td), "H74", migrar=False)
        chk("el spec vivo de H74 (sin campos nuevos) sigue armando", r0.returncode == 0, r0.stdout[-300:])

    # 6b. H73 y H29 (docs a mano): el módulo nuevo = el anterior, y las líneas `_adjuntá … → renombrar` no cambian nada
    spec = importlib.util.spec_from_file_location("asistido_viejo", EDIC / "scripts/flow/_viejos/asistido_flow.antes-con-ctx-1211.py")
    V = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(V)
    for T, doc in (("H73", DL / "H73-LEAN" / "_flow" / "h73.md"), ("H29", DL / "H29" / "_flow" / "h29.md")):
        txt = doc.read_text(encoding="utf-8")
        ns = sorted({int(x) for x in re.findall(rf"^## {T} · c(\d+)\b", txt, re.M)})
        sin = Path(tempfile.mkdtemp()) / doc.name
        # sólo las líneas de Flow (`_adjuntá: …_` / `_copia de …_`); el encabezado «PROMPT DE IMAGEN — X … → renombrar»
        # de h29.md se queda: de ahí sale el nombre «imgN X»
        sin.write_text("\n".join(ln for ln in txt.splitlines() if not re.match(r"_(adjuntá|copia de)\b", ln))
                       + "\n", encoding="utf-8")
        dif = [n for n in ns if A.unidades(A.seccion(doc, T, n)) != V.unidades(V.seccion(doc, T, n))
               or A.unidades(A.seccion(sin, T, n)) != A.unidades(A.seccion(doc, T, n))]
        chk(f"{T}: unidades = módulo anterior, con y sin las líneas `_adjuntá`", ns and not dif,
            f"({len(ns)} piezas · distintas {dif})")
        shutil.rmtree(sin.parent, ignore_errors=True)

    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
