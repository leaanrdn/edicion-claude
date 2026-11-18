# -*- coding: utf-8 -*-
"""test_manos_quien_habla.py — (16-11, HERRAMIENTA C) dos fallas de los prompts de video de H77 (VELIA) que la
HERRAMIENTA tiene que evitar DE ENTRADA, no un gate que avise después:

  MANOS (ad2, Leandro 16-11: «siempre cuando hay acciones con objeto en mano designa que objeto hay en cada mano, si se
  mantiene desde el primer al ultimo frame en la misma mano, etc etc»). T4: el paquete se soltaba después de verter y
  flotaba (Veo además lo cambió de mano y vertió líquido en vez de polvo); T5: las dos manos llenas (vaso + paquete) y
  la acción pedía «revolver con un mezclador» → el vaso flotaba. Ejemplo bien escrito a mano: cola-h77-v3 T4r/T5r.
  QUIÉN HABLA (ad6, Leandro 16-11: «debes hacer una imagen close-up de la jueza, sin otro personaje/persona en el
  encuadre. y generas el clip con esa imagen close-up de la jueza»). J1 salió de la madre A (plano general, la jueza
  chiquita al fondo) y «¿En serio?» lo dijo el paquete. Ejemplo resuelto a mano: cola-h77-v3 ref6-IMG-J + J1r.

Causa raíz: la cola de H77 la armó un script de tanda (`Downloads/H77/_MEDICION/armar_cola_h77.py`, copia de
`armar_cola_magic.py`) que escribe «Escena: … Acción: …» sin modelo de manos y asigna cada clip a una madre sin mirar
quién domina el cuadro; ni armar_bloques ni cola.py tenían esas dos nociones.

Copia la forma de test_producto_mentra_adjunto.py (chk + fallas + exit 1; fixture copiada en `fixtures_…/`; la alarma
sobre los ítems de la cola, como `cola.alarma_producto`) y, para armar_bloques, la de test_off_screen.py (`TA.armar`
sobre una COPIA de guiones/H74 en un temporal). Nada vivo se escribe: ni Downloads/H77/_flow/*.json ni guiones/H74.
  1. manos.revisar: T4 y T5 originales → ROJO (acción con objetos en mano sin la línea MANOS); T4r y T5r → verde
  2. manos.con_manos: la línea sale sola desde `manos` (forma de T4r/T5r), antes de «Acción:», idempotente; con la
     línea, T5 SIGUE en rojo por el mezclador (pide una 3.ª mano); vertido sin decir QUÉ cae → rojo; dos objetos en
     una mano → rojo; inglés (b-roll Veo) detecta «lifts the cup» y no «opens its arms» / «eyes open»
  3. quien_habla: en ref6, J1 (y por la misma regla I2 y J2) → ROJO (no dominan el cuadro de la madre A); V1 (paquete en
     primer plano en A), V2 (plano medio del paquete), I1, V4–V7 → verde; J1r + IMG-J (v3) → verde
  4. quien_habla.close_up(J1): imagen derivada de «VL ref6 A MADRE», primer plano de la jueza sola, demás off-screen,
     Pixar → «NO BLUR, 9:16.»; el clip usa SÓLO esa imagen y su prompt no nombra a los otros personajes → verde
  5. cola.py --revisar sobre la cola original → sale 1 con T4, T5 y J1; sobre v3 → sale 0; --arreglar escribe OTRA
     cola con el close-up y el clip re-cableado (y no pisa la de entrada)
  6. armar_bloques (copia de H74): `manos` declarado → la línea en el Veo del b-roll (inglés), en la madre y en los
     bloques a-roll de esa madre; manos.revisar_spec frena (H78+) la imagen/b-roll con objetos en mano sin `manos`
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
for _p in (EDIC / "scripts" / "comun", EDIC / "scripts" / "flow", Path(__file__).resolve().parent):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
FIX = Path(__file__).resolve().parent / "fixtures_manos_quien_habla"
ORIG, V3 = FIX / "cola-h77-original.ref2-ref6.json", FIX / "cola-h77-v3.json"
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}
VIVOS = [Path.home() / "Downloads" / "H77" / "_flow" / f for f in ("cola.json", "cola-h77-v3.json",
                                                                    "cola-h77-original.json")]

# lo que dice cada mano en T4r / T5r (cola-h77-v3, escrito a mano por el coordinador el 16-11)
M_T4 = {"der": "agarra firme el paquete grande VELIA abierto por el borde de arriba, inclinado sobre el vaso",
        "izq": "sostiene el vaso de vidrio por abajo"}
M_T5 = {"der": "sostiene el vaso de vidrio con la bebida VELIA roja intensa a la altura del pecho, los dedos rodeando "
               "el vaso", "izq": "sostiene el paquete grande VELIA desde abajo, de frente a cámara",
        "no_hay": ["mezclador", "cuchara", "sorbete"]}
LINEA_T4 = ("MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) agarra "
            "firme el paquete grande VELIA abierto por el borde de arriba, inclinado sobre el vaso; su mano izquierda (a "
            "la derecha del cuadro) sostiene el vaso de vidrio por abajo. Son los dos únicos objetos. Cada uno queda en "
            "SU mano todo el clip: ninguno se suelta, cambia de mano, se apoya ni flota.")

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def items(p):
    return {x["id"]: x for x in json.loads(Path(p).read_text(encoding="utf-8"))["items"]}


def mod(nombre):
    try:
        return __import__(nombre)
    except ImportError as e:
        chk(f"existe scripts/comun/{nombre}.py", False, f"({e})")
        return None


def cola_cli(*args):
    return subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "flow" / "cola.py"), "H77", *map(str, args)],
                          capture_output=True, text=True, encoding="utf-8", env=ENV)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    antes = {f: f.stat().st_mtime for f in VIVOS if f.exists()}
    O, V = items(ORIG), items(V3)
    MA, QH = mod("manos"), mod("quien_habla")

    # 1-2. MANOS
    if MA:
        t4, t5 = O["ref2-aroll-T4"]["prompt_video"], O["ref2-aroll-T5"]["prompt_video"]
        r4, r5 = MA.revisar(t4), MA.revisar(t5)
        chk("manos: T4 original → ROJO (objetos en mano sin línea MANOS)", any("MANOS" in x for x in r4), f"({r4})")
        chk("manos: T5 original → ROJO (revuelve con un mezclador, sin línea MANOS)", any("MANOS" in x for x in r5),
            f"({r5})")
        for i in ("ref2-aroll-T4r", "ref2-aroll-T5r"):
            r = MA.revisar(V[i]["prompt_video"])
            chk(f"manos: {i} (v3, a mano) → verde", r == [], f"({r})")
        chk("manos.linea(T4) = la forma de T4r (lado de la persona + lado del cuadro, «Son los dos únicos objetos»)",
            MA.linea(M_T4) == LINEA_T4, f"\n      {MA.linea(M_T4)}")
        a4 = MA.con_manos(t4, M_T4)
        chk("manos.con_manos(T4): la línea va antes de «Acción:» y T4 queda verde",
            LINEA_T4 in a4 and a4.index(LINEA_T4) < a4.index("Acción:") and MA.revisar(a4) == [], f"({MA.revisar(a4)})")
        chk("manos.con_manos: idempotente", MA.con_manos(a4, M_T4) == a4)
        a5 = MA.con_manos(t5, M_T5)
        r = MA.revisar(a5)
        chk("manos: T5 CON la línea sigue ROJO: «revuelve … con un mezclador» pide una 3.ª mano",
            "Son los dos únicos objetos: no hay mezclador, cuchara, sorbete ni nada más." in a5
            and any("mezclador" in x for x in r), f"({r})")
        r = MA.revisar(a4.replace("termina de verter el polvo", "termina de verter el contenido").replace(
            "Termina de verter el polvo", "Termina de verter el contenido").replace("El polvo se vierte", "Se vierte"))
        chk("manos: «vierte» sin decir QUÉ cae (polvo/líquido) → ROJO (H77 ad2 vertió líquido)",
            any("cae" in x for x in r), f"({r})")
        chk("manos.validar: dos objetos en una mano → ROJO",
            bool(MA.validar({"der": "sostiene el vaso y el paquete", "izq": "sostiene la cuchara"})))
        chk("manos.validar: T4/T5 bien formados; una mano vacía vale", MA.validar(M_T4) is None
            and MA.validar(M_T5) is None and MA.validar({"der": "sostiene el frasco de gotero Mentra", "izq": None}) is None)
        chk("manos.linea con una mano vacía: «Es el único objeto»",
            "Es el único objeto" in MA.linea({"der": "sostiene el frasco de gotero Mentra", "izq": None}))
        en = ["Handheld shot. She lifts the cup, listens to the quiet kitchen. No dialogue.",
              "Handheld shot. She turns the bottle in her hand and smiles, relieved. No dialogue."]
        no = ["Push in. The ginkgo leaf opens its arms happily. No dialogue.",
              "Handheld shot. He lies still on the pillow, eyes open, then blinks slowly. No dialogue.",
              "Handheld shot. He sits motionless looking aside, then slowly lifts a hand toward his ear. No dialogue."]
        chk("manos.pide_manos (b-roll en inglés): «lifts the cup», «turns the bottle» sí; brazos/ojos/mano sola no",
            all(MA.pide_manos(x) for x in en) and not any(MA.pide_manos(x) for x in no),
            f"({[MA.pide_manos(x) for x in en + no]})")
        b = MA.con_manos(en[0], {"der": "holds a white mug by the handle", "izq": None})
        chk("manos.con_manos en inglés: «HANDS, from the first to the last frame…» después de la toma y verde",
            b.startswith("Handheld shot. HANDS, from the first to the last frame") and MA.revisar(b) == [],
            f"({b[:160]}… {MA.revisar(b)})")
        chk("manos.aplica: H78 sí, H77 no (lo viejo no se frena)", MA.aplica("H78") and not MA.aplica("H77"))

    # 3-4. QUIÉN HABLA
    if QH:
        mal = {i for i, _ in QH.revisar(list(O.values()))}
        r6 = {i for i in O if i.startswith("ref6-aroll-")}
        chk("quien_habla: J1 → ROJO (habla la jueza, domina el paquete de la madre A)", "ref6-aroll-J1" in mal,
            f"({sorted(mal)})")
        chk("quien_habla: misma regla → I2 y J2 también ROJO (A: domina el paquete)",
            {"ref6-aroll-I2", "ref6-aroll-J2"} <= mal, f"({sorted(mal)})")
        chk("quien_habla: V1–V7 e I1 → verde (dominan su cuadro)", not (mal & (r6 - {
            "ref6-aroll-J1", "ref6-aroll-I2", "ref6-aroll-J2"})), f"({sorted(mal)})")
        chk("quien_habla: ref2 (un solo personaje) → nada", not any(i.startswith("ref2") for i in mal))
        chk("quien_habla: J1r + IMG-J (v3, a mano) → verde", QH.revisar(list(V.values())) == [],
            f"({QH.revisar(list(V.values()))})")
        img, vid = QH.close_up(list(O.values()), "ref6-aroll-J1")
        pi = img["prompt_imagen"]
        chk("close_up: imagen derivada de «VL ref6 A MADRE» (adjunta, depende de ref6-IMG-A)",
            img["tipo"] == "imagen" and img["adjuntos"] == ["VL ref6 A MADRE"] and img["depende_de"] == ["ref6-IMG-A"]
            and img.get("derivada_de") is None,      # la extensión pone la madre de `derivada_de` Y los adjuntos: 1 vez
            f"({img['id']} · {img['ren']} · {img['adjuntos']} · {img['depende_de']})")
        chk("close_up: PRIMER PLANO de la jueza sola, los demás off-screen, Pixar → «NO BLUR, 9:16.»",
            "PRIMER PLANO (close-up) de la jueza sola en el cuadro" in pi and "off-screen" in pi
            and pi.endswith("NO BLUR, 9:16.") and not re.search(r"paquete|inyecci", pi, re.I), f"\n      {pi}")
        pv = vid["prompt_video"]
        chk("close_up: el clip usa SÓLO esa imagen (ingredientes/iniciar) y depende de ella",
            vid["ingredientes"] == [img["ren"]] and vid["iniciar"] == img["ren"] and vid["depende_de"] == [img["id"]],
            f"({vid['ingredientes']} · {vid['iniciar']} · {vid['depende_de']})")
        chk("close_up: el prompt del clip no nombra a los otros personajes y dice off-screen; audioline intacto",
            not re.search(r"paquete|inyecci|VELIA|escuchan", pv) and "off-screen" in pv and "Habla SOLO la jueza" in pv
            and O["ref6-aroll-J1"]["prompt_video"][O["ref6-aroll-J1"]["prompt_video"].index("Audioline:"):] in pv,
            f"\n      {pv[:400]}")
        chk("close_up: el par nuevo sale verde", QH.revisar([img, vid] + [O["ref6-IMG-A"]]) == [],
            f"({QH.revisar([img, vid])})")

    # 5. cola.py --revisar / --arreglar (sobre las fixtures; lo vivo no se toca)
    r = cola_cli("--revisar", ORIG)
    out = r.stdout + r.stderr
    chk("cola.py --revisar (original): sale 1 y marca T4, T5 (MANOS) y J1 (quién habla)",
        r.returncode == 1 and all(re.search(rf"{i}\b[^\n]*⛔", out) for i in ("T4", "T5", "J1")), out[-600:])
    r = cola_cli("--revisar", V3)
    # 16-11 (HERRAMIENTA F): --revisar suma CADENCIA (piso de fonemas); v3 es de H77 (92/106/62 fonemas en 8 s) y la
    # cadencia la cubre test_cadencia_fonemas.py → acá sólo se exige que MANOS / QUIÉN HABLA / producto den verde
    chk("cola.py --revisar (v3, a mano): ningún aviso de MANOS / QUIÉN HABLA / producto",
        not re.search(r"⛔ (MANOS|QUIÉN HABLA|el prompt de imagen)", r.stdout + r.stderr), (r.stdout + r.stderr)[-400:])
    with tempfile.TemporaryDirectory() as td:
        dst = Path(td) / "cola-arreglada.json"
        r = cola_cli("--revisar", ORIG, "--arreglar", dst)
        ok = dst.exists()
        A = items(dst) if ok else {}
        chk("cola.py --arreglar: escribe OTRA cola con el close-up de la jueza y J1 re-cableado",
            ok and any(x["tipo"] == "imagen" and x.get("adjuntos") == ["VL ref6 A MADRE"] and "jueza" in x["prompt_imagen"]
                       for x in A.values()) and A.get("ref6-aroll-J1", {}).get("depende_de", [""])[0] in A,
            (r.stdout + r.stderr)[-400:])
        chk("cola.py --arreglar: la cola arreglada ya no tiene rojos de quién habla",
            ok and QH is not None and QH.revisar(list(A.values())) == [], f"({QH and ok and QH.revisar(list(A.values()))})")
        r = cola_cli("--revisar", ORIG, "--arreglar", ORIG)
        chk("cola.py --arreglar: nunca pisa la cola de entrada", r.returncode != 0)

    # 6. armar_bloques sobre una COPIA de H74
    if MA:
        import test_doc_flow_adjuntos as TA  # noqa: E402  (armar)
        with tempfile.TemporaryDirectory() as td:
            r0, bmd = TA.armar(Path(td), a_mano=False)
            chk("base: armar_bloques corre sobre la copia de H74", r0.returncode == 0, r0.stdout[-300:])
            G = Path(td) / "H74"
            sp = G / "_bloques-h74.json"
            d = json.loads(sp.read_text(encoding="utf-8"))
            m5 = {"der": "sostiene el frasco de gotero Mentra a la altura del pecho", "izq": None}
            d["creativos"]["5"]["manos"] = {"Mecanico en el taller": m5}
            sp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            bf = None
            for f in d.get("broll_files", []):
                L = json.loads((G / f).read_text(encoding="utf-8"))
                for b in L:
                    if "tightens a bolt" in (b.get("veo") or ""):      # c5-B08 (el «mate» de c2 es `raw`, no entrada)
                        b["manos"] = {"der": "holds a wrench on the bolt", "izq": None}
                        bf = b["id"]
                        break
                if bf:
                    (G / f).write_text(json.dumps(L, ensure_ascii=False, indent=1), encoding="utf-8")
                    break
            r1 = subprocess.run([sys.executable, "-P", str(EDIC / "armar_bloques.py"), str(G / "mentra-h74-jueves-6.md")],
                                capture_output=True, text=True, encoding="utf-8", env=ENV)
            chk("armar_bloques corre con `manos` declarado (madre de c5 + un b-roll)", r1.returncode == 0,
                r1.stdout[-400:] + r1.stderr[-400:])
            md = bmd.read_text(encoding="utf-8")
            sec5 = md[md.find("\n## 5"):md.find("\n## 6")]
            linea5 = MA.linea(m5)
            chk("c5: la madre dice qué tiene en cada mano (cuadro 0)",
                "su mano derecha (a la izquierda del cuadro) sostiene el frasco de gotero Mentra" in sec5, sec5[:300])
            bl5 = [x for x in re.findall(r"`\[UGC[^`]*`", sec5) if "Audioline:" in x]
            chk("c5: cada bloque a-roll de esa madre lleva la línea MANOS antes del Audioline",
                bl5 and all(linea5 in x and x.index(linea5) < x.index("Audioline:") for x in bl5),
                f"({len(bl5)} bloques) {bl5[0][:200] if bl5 else ''}")
            chk("c5: con una mano ocupada, el bloque no pide «gesticula activamente con manos»",
                bl5 and not any("gesticula activamente con manos" in x for x in bl5))
            veo = re.search(r"`Veo 3\.1:` `([^`]*tightens a bolt[^`]*)`", md)
            chk(f"b-roll {bf}: el Veo lleva «HANDS, from the first to the last frame…»",
                bool(veo) and "HANDS, from the first to the last frame" in veo.group(1), veo.group(1)[:220] if veo else "")
        sint = {"creativos": {"1": {"imagen": "Cocina", "prompt": "ugc, iphone shot. MISMA mujer de la foto adjunta, "
                                    "sostiene el frasco de gotero Mentra a la altura del pecho. no text."}},
                "broll": [{"id": "B1", "veo": "Handheld shot. She lifts the cup and smiles. No dialogue."},
                          {"id": "B2", "veo": "Push in. The leaf opens its arms. No dialogue."}]}
        f = MA.revisar_spec(sint)
        chk("manos.revisar_spec (H78+): imagen con gotero en mano y b-roll «lifts the cup» sin `manos` → 2 frenos",
            len(f) == 2 and any("Cocina" in x for x in f) and any("B1" in x for x in f), f"({f})")
        sint["creativos"]["1"]["manos"] = {"Cocina": {"der": "sostiene el frasco de gotero Mentra a la altura del pecho",
                                                      "izq": None}}
        sint["broll"][0]["manos"] = {"der": "holds a white mug by the handle", "izq": None}
        sint["broll"][0]["veo"] = MA.con_manos(sint["broll"][0]["veo"], sint["broll"][0]["manos"])
        chk("manos.revisar_spec: con `manos` declarado → sin frenos", MA.revisar_spec(sint) == [],
            f"({MA.revisar_spec(sint)})")

    chk("lo vivo de H77 (_flow/cola.json, cola-h77-v3.json, original) no se tocó",
        antes == {f: f.stat().st_mtime for f in VIVOS if f.exists()})
    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
