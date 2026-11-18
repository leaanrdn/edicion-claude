# -*- coding: utf-8 -*-
"""test_off_screen.py — lo que queda FUERA DE CUADRO se declara en el spec y sale solo en madre, bloque y gate
(12-11, HERRAMIENTA; Leandro sobre H74 c4: «en los planos del video de referencia, no se ven ojos… puedes ponerle
'super close-up en la boca, ojos off-screen'»). La madre decía «Macro de su boca centrada…, mirada baja» → ojos en
13 de 14 tomas; el bloque «gesticula activamente con manos» → manos en 10 de 14.
Copia la forma de test_doc_flow_adjuntos.py (chk + fallas + exit 1) y reusa su `migrar_h74` / `armar`. TODO corre
sobre COPIAS en un temporal: `guiones/H74/` y `Downloads/MENTRA-H74-PRODUCCION.md` (corregidos a mano) no se tocan.
  1. generador: c4 con `off_screen` + `direccion_voz` → armar_bloques CORTA si la madre todavía nombra la mirada;
     sin «mirada baja», la madre lleva sola la frase y el bloque la repite en Expresiones, sin «gesticula … manos»
     y con «susurra tranquilo» = lo que se corrigió a mano en H74. Las otras piezas, igual que antes.
  2. gate `planos_vs_prompts.control_off_screen`: ROJO con «mirada»/«ojos» en la madre o «gesticula … manos» en el
     bloque; verde en el doc generado y en el corregido a mano.
  3. qa_prompts_imagen: «ojos off-screen» resuelve POSE y MIRADA (antes exigía «mirada baja», la causa raíz) y la
     frase no se cuenta en el tope de 40 palabras (es guarda, como «NO BLUR, 9:16.»).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_doc_flow_adjuntos as TA  # noqa: E402  (migrar_h74 · armar)

ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}
OC = {"ve": "la boca", "corta": ["ojos", "manos"]}
FRASE = "super close-up en la boca, ojos off-screen, sin manos en cuadro"
EXPR_A_MANO = f"Expresiones: susurra tranquilo, {FRASE}."     # lo que quedó en el doc de H74 corregido a mano
VIVO = EDIC / "guiones" / "H74" / "mentra-h74-jueves-avatar-bloques.md"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def declarar(G, sacar_mirada):
    """c4: `off_screen` por imagen (forma de `voces`/`avatares`) + `direccion_voz` + `winner`; opcional, la madre sin «mirada baja»
    (el arreglo que le toca al guionista cuando armar_bloques corta)."""
    sp = G / "_bloques-h74.json"
    d = json.loads(sp.read_text(encoding="utf-8"))
    c4 = d["creativos"]["4"]
    c4["off_screen"] = {nom: dict(OC) for nom, _, _ in c4["imagenes"]}
    c4["direccion_voz"] = "susurra"
    c4["winner"] = "keWQXADKt2augKYk"            # réplica: sin `winner`, armar_bloques corta (test_expresiones)
    if sacar_mirada:
        c4["imagenes"] = [[n, o, pr.replace(" mirada baja,", "")] for n, o, pr in c4["imagenes"]]
    sp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    return d


def correr(G):
    return subprocess.run([sys.executable, "-P", str(EDIC / "armar_bloques.py"), str(G / "mentra-h74-jueves-6.md")],
                          capture_output=True, text=True, encoding="utf-8", env=ENV)


def piezas(md):
    sys.path.insert(0, str(EDIC / "scripts" / "pdf"))
    import pdf_produccion_desde_bloques as PB
    return PB.piezas_del_doc(md)


def qa(md):
    r = subprocess.run([sys.executable, "-P", str(EDIC / "qa_prompts_imagen.py"), str(md)], capture_output=True,
                       text=True, encoding="utf-8", env=ENV)
    return r.stdout + r.stderr


def gate(sj, md):
    try:
        import planos_vs_prompts as PV
        return PV.control_off_screen(sj, md)
    except (ImportError, AttributeError) as e:
        return None, [f"sin control_off_screen ({e})"]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        r0, bmd = TA.armar(td, a_mano=False)                     # copia + migración de c4 a `imagenes` (sin off_screen)
        chk("base: armar_bloques corre con el spec migrado", r0.returncode == 0, r0.stdout[-300:] + r0.stderr[-300:])
        if r0.returncode:
            sys.exit(1)
        G = td / "H74"
        antes = piezas(bmd)

        # 1a. madre que todavía dice «mirada baja» con los ojos fuera de cuadro → corta
        sj = declarar(G, sacar_mirada=False)
        r1 = correr(G)
        chk("armar_bloques CORTA: madre con «mirada» y ojos off-screen", r1.returncode == 1 and "off-screen" in r1.stdout
            and "mirada" in r1.stdout, f"(rc {r1.returncode}) " + r1.stdout[-300:].replace("\n", " | "))

        # 1b. sin «mirada baja»: la frase sola en madre y bloque
        sj = declarar(G, sacar_mirada=True)
        r2 = correr(G)
        chk("armar_bloques corre con off_screen + direccion_voz", r2.returncode == 0, r2.stdout[-300:] + r2.stderr[-300:])
        P = piezas(bmd)
        m4 = [pr for _, _, pr in P[4]["imagenes"]]
        b4 = [bl for _, _, bl in P[4]["bloques"]]
        chk("c4: las 7 madres llevan «Super close-up en la boca, ojos off-screen, sin manos en cuadro.»",
            len(m4) == 7 and all(f"{FRASE[0].upper()}{FRASE[1:]}." in pr for pr in m4), f"({m4[0][:150]}…)")
        chk("c4: la frase va después de «MISMO/A … foto adjunta …» (donde estaba el encuadre)",
            all(re.match(r"ugc, iphone shot\. MISM[OA] [^.]*foto adjunta[^.]*\. Super close-up en la boca", pr) for pr in m4))
        chk(f"c4: los 7 bloques dicen «{EXPR_A_MANO}» (= la corrección a mano de H74)",
            len(b4) == 7 and all(EXPR_A_MANO in bl for bl in b4), f"({b4[0][b4[0].find('Expresiones'):][:110]})")
        chk("c4: ningún bloque pide «gesticula … manos»", not any("gesticula" in bl for bl in b4))
        vivo = piezas(VIVO)[4]["bloques"]
        chk("c4: bloque generado = bloque corregido a mano (los 7, texto entero)",
            [bl for _, _, bl in vivo] == b4, f"({sum(a != b for (_, _, a), b in zip(vivo, b4))} distintos)")
        otros = all(P[n]["bloques"] == antes[n]["bloques"] and P[n]["imagenes"] == antes[n]["imagenes"]
                    for n in (1, 2, 3, 5, 6))
        chk("c1-c3, c5, c6: madres y bloques sin cambios (sin off_screen no cambia nada)", otros)

        # 2. gate (spec ↔ doc)
        rojos, L = gate(sj, bmd)
        chk("gate: el doc generado sale verde", rojos == 0, f"({rojos}) " + " | ".join(L[:3]))
        rojos, L = gate(sj, VIVO)
        chk("gate: el doc de H74 corregido a mano sale verde (sólo lectura)", rojos == 0, f"({rojos}) " + " | ".join(L[:3]))
        malo = td / "malo.md"
        t = bmd.read_text(encoding="utf-8")
        t = t.replace("labios entreabiertos, sin manos", "labios entreabiertos, mirada baja, sin manos", 1)
        t = t.replace(f"{FRASE}.", f"{FRASE}, gesticula activamente con manos.", 1)
        malo.write_text(t, encoding="utf-8")
        rojos, L = gate(sj, malo)
        chk("gate: ROJO por «mirada» en la madre y por «gesticula … manos» en el bloque",
            rojos == 2 and any("mirada" in x and "madre" in x for x in L) and any("gesticula" in x for x in L),
            f"({rojos}) " + " | ".join(L[:3]))
        chk("gate: «Mirá …» dentro del audioline no cuenta (es lo que dice, no lo que se ve)",
            rojos is not None and not any("BOCA 4" in x for x in L), " | ".join(L))

        # 2b. cableado: `planos_vs_prompts.py H74` (main) sale 1 con el doc malo aunque H74 no tenga planos medidos,
        # y qa_reno lo corre porque el spec declara `off_screen` (la condición `_OS.declarados`)
        import contextlib
        import io
        import planos_vs_prompts as PV
        PV.TN.guiones_dir = lambda T: G                  # la copia, no guiones/H74
        shutil.copy(malo, bmd)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            sys.argv = ["planos_vs_prompts.py", "H74"]
            rc = PV.main()
        chk("planos_vs_prompts H74 (main): sale 1 e imprime «⛔ off-screen» sin referencia medida",
            rc == 1 and buf.getvalue().count("⛔ off-screen") == 2, f"(rc {rc}) " + buf.getvalue()[-200:])
        try:
            sys.path.insert(0, str(EDIC / "scripts" / "comun"))
            import off_screen as OS
            vivo_sj = json.loads((EDIC / "guiones" / "H74" / "_bloques-h74.json").read_text(encoding="utf-8"))
            ok = OS.declarados(json.loads((G / "_bloques-h74.json").read_text(encoding="utf-8")), G) \
                and not OS.declarados(vivo_sj, EDIC / "guiones" / "H74")
        except ImportError:
            ok = False
        chk("qa_reno: la condición ve el `off_screen` del spec (y no lo inventa en el spec vivo de H74)", ok)

        # 3. qa_prompts_imagen: la causa raíz de «mirada baja»
        out = qa(bmd)
        boca = [ln for ln in out.splitlines() if re.match(r"Boca\w+\s+(sí|NO)", ln)]
        chk("qa_prompts_imagen: las 7 madres de bocas ya no salen «NO» en pose/mirada", not boca, " | ".join(boca[:2]))
        # 38 palabras de la madre + las 11 de la frase = 49: sólo pasa el tope (40) si la frase no se cuenta
        corta = td / "corta.md"
        corta.write_text("### ▸ Imagen **BocaX** (madre)\n\n`Nanobanana Pro:` `ugc, iphone shot. MISMO hombre de la "
                         "foto adjunta PERO de 45 años, sin canas. Super close-up en la boca, ojos off-screen, sin manos "
                         "en cuadro. Macro de su boca centrada, bigote corto, cuello de remera azul; cocina de mañana "
                         "desenfocada; susurra sereno, labios entreabiertos, sin manos. no text.`\n", encoding="utf-8")
        largo = [ln for ln in qa(corta).splitlines() if "BocaX" in ln and "de descripción" in ln]
        chk("qa_prompts_imagen: la frase off-screen no se cuenta en las 40 palabras", not largo, " | ".join(largo[:2]))

    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
