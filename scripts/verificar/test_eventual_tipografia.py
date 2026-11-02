# -*- coding: utf-8 -*-
"""test_eventual_tipografia.py — 02-11 (Leandro): TEXTO DINÁMICO (= eventual) BIEN DE ENTRADA, letra A / letra B.
(1) `eventual_tipografia`: lista A (54, archivos en disco) · resolver por n.º/archivo/nombre · DM Serif y la B no son A ·
    elección DETERMINISTA y SIN REPETIR en la tanda · A ya escrita se conserva · pieza con edit/final.mp4 (editada/entregada)
    no recibe A · escribir con backup · marcas «_» (renglón, palabras, cruzando renglones, desparejas) · decidir (todo-B,
    1 renglón) · mayúsculas como el video · índices · escala de la B · `a_de_video` en una tanda temporal ·
(2) `texto_pantalla.py --eventual` (PNG, sin video): sin A = LEGADO (sin `tipografia_ab`) · con A = una sola letra en MAYÚS ·
    B en 2 renglones · palabra A dentro del renglón B en MAYÚS · todo-B / B en 1 renglón / `--fuente` (B, DM Serif, otra A) →
    la A + 1 línea · A tomada del `_edicion.json` de la tanda por la ruta de `--out` ·
(3) alarma `eventual_serif_un_renglon.py`: B anulada por la herramienta = OK · B dibujada en 1 renglón = ROJO · legado igual ·
(4) `eventual_barra.letra_y_texto` · `textos_renglones` (A de la pieza) · `ficha_pieza.decisiones_auto` asigna y escribe la A ·
(5) LUMINA (skill, fuera del repo; se saltea si no está): sin A = Montserrat (igual que la copia previa si existe) · con A =
    familias LuminaEventualA/B.
Uso: python scripts/verificar/test_eventual_tipografia.py   (exit 0 = pasa; todo en carpetas temporales)
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import eventual_tipografia as ET  # noqa: E402
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

TP = EDIC / "texto_pantalla.py"
GATE = EDIC / "scripts" / "verificar" / "eventual_serif_un_renglon.py"
LUMINA = Path.home() / ".claude" / "skills" / "subtitulos-lumina" / "subs_lumina.py"
LUMINA_PREVIA = EDIC / "_backup-motor" / "2026-11-02-texto-dinamico" / "_skill_subtitulos-lumina" / "subs_lumina.py"
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{str(extra)[-700:]}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def wj(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def rj(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def run(args, cwd):
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(cwd), env={**os.environ, "PYTHONUTF8": "1"}, **kwargs_sin_ventana())
    return r.returncode, r.stdout + r.stderr


def cargar(nombre, ruta):
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


TMP = Path(tempfile.mkdtemp(prefix="test_eventual_ab_"))
A8 = ET.resolver_a(8)["archivo"]          # Red Hat Display 800 (la A de la referencia)
A29 = ET.resolver_a(29)["archivo"]
try:
    # ───────── (1) eventual_tipografia ─────────
    L = ET.lista_a()
    chk("lista A = 54 letras, todos los archivos en disco, ninguna B ni DM Serif",
        len(L) == 54 and all(ET.ruta(e["archivo"]).exists() for e in L)
        and not any(ET.es_b(e["archivo"]) or ET.es_dm_serif(e["archivo"]) for e in L), len(L))
    chk("B en disco = Instrument Serif Italic", ET.ruta(ET.archivo_b()).exists() and ET.es_b(ET.archivo_b()))
    e8 = ET.resolver_a("8")
    chk("resolver_a: n.º, archivo, ruta relativa y absoluta, nombre → la misma entrada",
        e8 and all(ET.resolver_a(v) == e8 for v in (8, Path(A8).name, A8, str(ET.ruta(A8)), e8["nombre"])), e8)
    chk("resolver_a: B, DM Serif, vacío, n.º fuera → None",
        all(ET.resolver_a(v) is None for v in ("InstrumentSerif-Italic.ttf", "DMSerifDisplay-Regular.ttf", "", None, "999")))
    chk("es_dm_serif reconoce «DM Serif» con guiones/espacios", ET.es_dm_serif("fonts/DM_Serif/DMSerifDisplay-Italic.ttf")
        and ET.es_dm_serif("DM-Serif Text.ttf") and not ET.es_dm_serif(A8))

    piezas = [f"ad{i}" for i in range(1, 8)]
    ag1, _ = ET.asignar({}, piezas, "H99-TEST")
    ag2, _ = ET.asignar({}, piezas, "H99-TEST")
    arch = [ag1[p][0] for p in piezas]
    chk("asignar: determinista (misma tanda → mismas A)", ag1 == ag2)
    chk("asignar: 7 piezas → 7 A distintas, todas de la lista", len(set(arch)) == 7 and all(ET.resolver_a(x) for x in arch), arch)
    grupos = [ET.resolver_a(x)["grupo"] for x in arch]
    chk("asignar: piezas seguidas de grupos distintos", all(g1 != g2 for g1, g2 in zip(grupos, grupos[1:])), grupos)
    otra, _ = ET.asignar({}, piezas, "H98-OTRA")
    chk("asignar: otra tanda arranca en otro lugar de la lista", [otra[p][0] for p in piezas] != arch)
    ecfg = {"_default": {}, "ad1": {ET.CLAVE: A8}, "ad2": {ET.CLAVE: "fonts/Otra/Inventada.ttf"},
            "ad3": {"textos": [{"opts": f"--eventual --fuente fonts/EventualA/{Path(A29).name}"}]}}
    ag, av = ET.asignar(ecfg, ["ad1", "ad2", "ad3", "ad4"], "H99-TEST")
    chk("A ya escrita se conserva (ad1 no se reasigna)", "ad1" not in ag, ag)
    chk("A inválida no se pisa y se avisa (ad2)", "ad2" not in ag and any("ad2" in x and "NO es de la lista" in x for x in av), av)
    chk("las A usadas (clave y rutas EventualA en opts) no se repiten", ag.get("ad3", ("",))[0] not in (A8, A29)
        and ag.get("ad4", ("",))[0] not in (A8, A29, ag.get("ad3", ("",))[0]), ag)
    usadas = [e["archivo"] for e in L]
    e_lleno, por = ET.elegir_a(usadas, "H99-TEST")
    chk("las 54 usadas → la menos usada, con aviso", ET.resolver_a(e_lleno["archivo"]) and "⚠" in por, por)

    T = TMP / "H99-TEST"
    wj(T / "_edicion.json", {"_default": {"estilo": "x"}, "ad1": {"music": "m1"}, "ad2": {}, "ad3": {ET.CLAVE: A8}})
    (T / "ad2" / "edit").mkdir(parents=True)
    (T / "ad2" / "edit" / "final.mp4").write_bytes(b"0")
    ag, av = ET.asignar(rj(T / "_edicion.json"), ["ad1", "ad2", "ad3"], T.name, T)
    chk("pieza con edit/final.mp4 (editada/entregada) no recibe A, con aviso", "ad2" not in ag and any("ad2" in x for x in av), av)
    ag_i, _ = ET.asignar(rj(T / "_edicion.json"), ["ad2"], T.name, T, incluir_editadas=True)
    chk("--incluir-editadas: la editada sí recibe A", "ad2" in ag_i)
    dst = ET.escribir(T, ag)
    cfg = rj(T / "_edicion.json")
    chk("escribir: agrega sólo la clave, no toca lo demás, deja backup",
        dst and cfg["ad1"].get(ET.CLAVE) == ag["ad1"][0] and cfg["ad1"]["music"] == "m1" and cfg["ad3"][ET.CLAVE] == A8
        and ET.CLAVE not in cfg["ad2"] and cfg["_default"] == {"estilo": "x"} and list((T / "_backup").glob("_edicion.*.json")), cfg)
    ag3, _ = ET.asignar(cfg, ["ad1"], T.name, T)
    chk("re-asignar no cambia una A ya escrita", ag3 == {})
    r = ET.a_de_video(T / "ad3" / "edit" / "final_txt3.png")
    chk("a_de_video: la A de la pieza dueña de la ruta", r and r[0]["archivo"] == A8 and r[2] == "ad3" and r[1] == T, r)
    chk("a_de_video: pieza sin A / fuera de una tanda → None",
        ET.a_de_video(T / "ad2" / "edit" / "x.png") is None and ET.a_de_video(TMP / "suelto.png") is None)

    lin, av = ET.parsear_marcas("¿Y si el silencio\n_no existiera?_")
    chk("marcas: renglón B entero", lin == [[("¿Y", False), ("si", False), ("el", False), ("silencio", False)],
                                            [("no", True), ("existiera?", True)]] and not av, lin)
    lin, _ = ET.parsear_marcas("_Un sonido_\n_sin fuente_ externa.")
    chk("marcas: palabras B en los dos renglones, «externa.» A",
        [b for f in lin for _, b in f] == [True, True, True, True, False], lin)
    lin, _ = ET.parsear_marcas("_uno dos\ntres_ cuatro")
    chk("marcas: la B puede cruzar renglones", [b for f in lin for _, b in f] == [True, True, True, False], lin)
    lin, av = ET.parsear_marcas("_hola mundo")
    chk("marcas desparejas → sin B + aviso", not ET.hay_b(lin) and av, (lin, av))
    lin, _ = ET.parsear_marcas("¿_no_ existiera?")
    chk("marca después de un signo de apertura", [b for f in lin for _, b in f] == [True, False], lin)
    chk("los «_» nunca se dibujan", "_" not in ET.texto_de(ET.parsear_marcas("_Un sonido_\n_sin fuente_ externa.")[0]))

    lin, av = ET.decidir(ET.parsear_marcas("_todo en b_")[0])
    chk("decidir: todo-B → sin B + aviso", not ET.hay_b(lin) and av and "todo" in av[0], av)
    lin, av = ET.decidir(ET.parsear_marcas("hace _diez_ años")[0])
    chk("decidir: B en 1 renglón → sin B + aviso", not ET.hay_b(lin) and av and "1 renglón" in av[0], av)
    lin, av = ET.decidir(ET.parsear_marcas("¿Y si el silencio\n_no existiera?_")[0], renglones_reales=1)
    chk("decidir: cuentan los renglones REALES", not ET.hay_b(lin) and av)
    lin, av = ET.decidir(ET.parsear_marcas("¿Y si el silencio\n_no existiera?_")[0])
    chk("decidir: B en 2 renglones queda", ET.hay_b(lin) and not av)

    m = ET.mayusculas(ET.parsear_marcas("hace 10 años")[0])
    chk("mayúsculas: una sola letra → MAYÚS", ET.texto_de(m) == "HACE 10 AÑOS", m)
    m = ET.mayusculas(ET.parsear_marcas("¿Y si el silencio\n_NO EXISTIERA?_")[0])
    chk("mayúsculas: renglón A como se escribe · B en oración (aunque venga en MAYÚS)",
        ET.texto_de(m) == "¿Y si el silencio\nno existiera?", ET.texto_de(m))
    m = ET.mayusculas(ET.parsear_marcas("_Un sonido_\n_sin fuente_ externa.")[0])
    chk("mayúsculas: palabra A dentro de un renglón B → MAYÚS", ET.texto_de(m) == "Un sonido\nsin fuente EXTERNA.", ET.texto_de(m))
    m = ET.mayusculas(ET.parsear_marcas("Pasó algo.\n_ESO CAMBIÓ_ todo")[0])
    chk("mayúsculas: B que abre oración lleva inicial mayúscula", ET.texto_de(m) == "Pasó algo.\nEso cambió TODO", ET.texto_de(m))
    ib, iam = ET.indices(ET.mayusculas(ET.parsear_marcas("_Un sonido_\n_sin fuente_ externa.")[0]))
    chk("índices: B = 0-3, A-en-renglón-B = 4", ib == [0, 1, 2, 3] and iam == [4], (ib, iam))
    chk("escala_b: con la A de la referencia = 118/92; con cualquier A entre 1,0 y 1,6",
        abs(ET.escala_b(ET.REF_A) - round(118 / 92, 3)) < 0.002 and all(1.0 <= ET.escala_b(e["archivo"]) <= 1.6 for e in L[::9]))
    d = ET.armar("¿Y si el silencio _no existiera?_", A8)
    chk("armar: B en un solo renglón escrito → se parte como el cartel y la B queda si salen 2",
        (d["b"] and d["texto"].count("\n") >= 1) or (not d["b"] and d["avisos"]), d)
    chk("linea_ficha: con A dice la letra y la marca «_»; sin A pide asignar",
        "Red Hat Display" in ET.linea_ficha(e8) and "_…_" in ET.linea_ficha(e8) and "--asignar" in ET.linea_ficha(None))

    # ───────── (2) texto_pantalla.py --eventual ─────────
    S = TMP / "suelto"
    S.mkdir()

    def tp(texto, *extra, out=None):
        out = Path(out or S / "c.png")
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.with_suffix(".json").exists():
            out.with_suffix(".json").unlink()
        rc, o = run([TP, texto, "--estilo", "sombra", "--eventual", *extra, "--out", out], TMP)
        sc = rj(out.with_suffix(".json")) if out.with_suffix(".json").exists() else {}
        return rc, o, sc

    rc, o, sc = tp("hace 10 años")
    chk("texto_pantalla sin A (fuera de una tanda) = LEGADO: avisa y no escribe tipografia_ab",
        rc == 0 and "SIN letra A asignada" in o and "tipografia_ab" not in sc and sc.get("texto") == "hace 10 años", o)
    rc, o, sc = tp("hace 10 años", "--eventual-a", "8")
    ab = sc.get("tipografia_ab") or {}
    chk("con A: una sola letra → MAYÚS, en la A, 1 renglón, sin B",
        rc == 0 and sc.get("texto") == "HACE 10 AÑOS" and ab.get("a") == A8 and ab.get("b") is None
        and ab.get("renglones") == 1 and "una sola letra" in o, o)
    rc, o, sc = tp("¿Y si el silencio\n_no existiera?_", "--eventual-a", "8")
    ab = sc.get("tipografia_ab") or {}
    chk("con A: B en 2 renglones REALES (el renglón marcado), mayúsculas como el video",
        rc == 0 and ab.get("b") == ET.ARCH_B and ab.get("renglones") == 2 and ab.get("b_palabras") == ["no", "existiera?"]
        and sc.get("texto") == "¿Y si el silencio\nno existiera?" and sc.get("texto_pedido") == "¿Y si el silencio\n_no existiera?_"
        and "ROJO" not in o, o)
    rc, o, sc = tp("_Un sonido_\n_sin fuente_ externa.", "--eventual-a", "8")
    ab = sc.get("tipografia_ab") or {}
    chk("con A: palabra A dentro del renglón B → MAYÚS",
        rc == 0 and ab.get("b") and sc.get("texto") == "Un sonido\nsin fuente EXTERNA." and ab.get("renglones") == 2, o)
    rc, o, sc = tp("_todo en b_", "--eventual-a", "8")
    ab = sc.get("tipografia_ab") or {}
    chk("todo-B → la A en MAYÚS + 1 línea", rc == 0 and ab.get("b") is None and sc.get("texto") == "TODO EN B"
        and "⚠ TEXTO DINÁMICO" in o, o)
    rc, o, sc = tp("hace _diez_ años", "--eventual-a", "8")
    ab = sc.get("tipografia_ab") or {}
    chk("B en 1 renglón → la A en MAYÚS + 1 línea", rc == 0 and ab.get("b") is None and sc.get("texto") == "HACE DIEZ AÑOS"
        and "1 renglón" in o, o)
    for f, por in (("fonts/InstrumentSerif/InstrumentSerif-Italic.ttf", "la B se marca"),
                   ("fonts/DMSerifDisplay/DMSerifDisplay-Regular.ttf", "DM Serif"), (A29, "otra A")):
        rc, o, sc = tp("hace 10 años", "--eventual-a", "8", "--fuente", f)
        ab = sc.get("tipografia_ab") or {}
        chk(f"--fuente {Path(f).name} en un eventual con A → IGNORADO ({por}) y queda la A",
            rc == 0 and ab.get("a") == A8 and "IGNORADO" in o and por in o, o)
    rc, o, sc = tp("hace 10 años", "--eventual-a", "8", "--fuente-palabra", "años:" + A29)
    chk("--fuente-palabra con otra letra → IGNORADO", rc == 0 and "--fuente-palabra" in o and "IGNORADO" in o, o)
    wj(T / "ad4" / "x.txt", {})
    cfg = rj(T / "_edicion.json")
    cfg["ad4"] = {ET.CLAVE: A29}
    wj(T / "_edicion.json", cfg)
    rc, o, sc = tp("hace 10 años", out=T / "ad4" / "edit" / "final_txt1.png")
    ab = sc.get("tipografia_ab") or {}
    chk("A tomada del `_edicion.json` de la tanda por la ruta de --out", rc == 0 and ab.get("a") == A29
        and "eventual_a" in str(ab.get("origen")), o)

    # ───────── (3) alarma eventual_serif_un_renglon ─────────
    G = TMP / "H97-GATE"
    opts_b = "--estilo sombra --eventual --fuente fonts/InstrumentSerif/InstrumentSerif-Italic.ttf --desde 3.2"

    def gate(texto, sidecar):
        wj(G / "_edicion.json", {"ad1": {"textos": [{"texto": texto, "eventual": True, "opts": opts_b}]}})
        for f in (G / "ad1" / "edit").glob("final_txt*.json") if (G / "ad1" / "edit").exists() else []:
            f.unlink()
        if sidecar:
            wj(G / "ad1" / "edit" / "final_txt1.json", sidecar)
        return run([GATE, G, "ad1"], TMP)

    rc, o = gate("hace 10 años", {"texto": "hace 10 años", "renglones": 1})
    chk("gate LEGADO (sin tipografia_ab): B en 1 renglón = ROJO como antes", rc == 1 and "!!" in o, o)
    rc, o = gate("hace _diez_ años", {"texto": "HACE DIEZ AÑOS", "texto_pedido": "hace _diez_ años", "renglones": 1,
                                      "tipografia_ab": {"a": A8, "b": None, "renglones": 1}})
    chk("gate: B pedida que la herramienta anuló = OK", rc == 0 and o.startswith("OK"), o)
    rc, o = gate("hace _diez_ años", {"texto": "hace diez años", "texto_pedido": "hace _diez_ años", "renglones": 1,
                                      "tipografia_ab": {"a": A8, "b": ET.ARCH_B, "renglones": 1}})
    chk("gate: B DIBUJADA en 1 renglón = ROJO (alarma)", rc == 1 and "la herramienta debía anularla" in o, o)
    rc, o = gate("¿Y si el silencio\n_no existiera?_", {"texto": "¿Y si el silencio\nno existiera?", "renglones": 2,
                                                       "texto_pedido": "¿Y si el silencio\n_no existiera?_",
                                                       "tipografia_ab": {"a": A8, "b": ET.ARCH_B, "renglones": 2}})
    chk("gate: B en 2 renglones = OK", rc == 0, o)

    # ───────── (4) eventual_barra · textos_renglones · ficha ─────────
    EB = cargar("eventual_barra_t", EDIC / "scripts" / "componer" / "eventual_barra.py")
    ttf, tx, ab, av = EB.letra_y_texto("en una _semana_", eventual_a="29")
    chk("eventual_barra: A del video, MAYÚS, sin «_», la B anulada con aviso",
        Path(ttf).name == Path(A29).name and tx == "EN UNA SEMANA" and ab and ab["b"] is None and av, (ttf, tx, av))
    ttf, tx, ab, av = EB.letra_y_texto("EN UNA SEMANA", fuente=None, out=str(TMP / "suelto" / "b.mov"))
    chk("eventual_barra sin A = Bebas como antes", Path(ttf).name == "BebasNeue-Regular.ttf" and ab is None and tx == "EN UNA SEMANA")
    ttf, tx, ab, av = EB.letra_y_texto("en una semana", out=str(T / "ad3" / "broll" / "x.mov"))
    chk("eventual_barra: A de la pieza dueña de --out", Path(ttf).name == Path(A8).name and ab and "eventual_a" in ab["origen"])
    src = (EDIC / "scripts" / "componer" / "textos_renglones.py").read_text(encoding="utf-8")
    chk("textos_renglones: RENGLÓN en la A de la pieza (rg_layout con font) y sin «_»",
        src.count("font=fuente_a") >= 2 and "ET.a_de_cfg(pieza)" in src and 'r1.replace("_", "")' in src)
    sys.path.insert(0, str(EDIC))
    import texto_pantalla as TPm  # noqa: E402
    l_pop = TPm.rg_layout("y si el silencio", "NO EXISTIERA", 600)
    l_a = TPm.rg_layout("y si el silencio", "NO EXISTIERA", 600, font=ET.ruta(A29))
    chk("rg_layout con la A: mide con esa letra (otro tamaño que Poppins) y entra en el ancho",
        abs(l_pop["fs2"] - l_a["fs2"]) > 0.5 and l_a["fs2"] > 20, (l_pop["fs2"], l_a["fs2"]))
    sys.path.insert(0, str(EDIC / "scripts" / "guion"))
    FP = cargar("ficha_pieza_t", EDIC / "scripts" / "guion" / "ficha_pieza.py")
    F = TMP / "H96-FICHA"
    wj(F / "_edicion.json", {"_default": {}, "ad1": {ET.CLAVE: A8}, "ad2": {}})
    (F / "ad2").mkdir(parents=True)
    ecfg = rj(F / "_edicion.json")
    try:
        lineas = FP.decisiones_auto("H96-FICHA", "ad2", F, None, ecfg)
        cfg = rj(F / "_edicion.json")
        a2 = cfg["ad2"].get(ET.CLAVE)
        chk("ficha --decisiones-auto: asigna la A a la pieza sin A, distinta de la otra, y la escribe",
            a2 and a2 != A8 and ET.resolver_a(a2) and cfg["ad1"][ET.CLAVE] == A8, cfg)
        chk("ficha --decisiones-auto: renglón «Texto dinámico» con la letra", any("Texto dinámico" in x and
            ET.resolver_a(a2)["nombre"] in x for x in lineas), [x for x in lineas if "dinámico" in x])
    except SystemExit as ex:
        chk("ficha --decisiones-auto corre en una tanda temporal", False, ex)

    # ───────── (5) LUMINA ─────────
    if LUMINA.exists():
        LU = cargar("lumina_t", LUMINA)
        for modo in ("seco", "animado"):
            ass = LU.build_ass(LU.DEMO, modo)
            igual = True
            if LUMINA_PREVIA.exists():
                igual = cargar(f"lumina_previa_{modo}", LUMINA_PREVIA).build_ass(LU.DEMO, modo) == ass
            chk(f"LUMINA {modo} sin A = Montserrat como antes", "LuminaEventual" not in ass and "Montserrat" in ass and igual)
        fa = LU.resolver_fuente_a({"fuente_a": "8"})
        ass = LU.build_ass(LU.DEMO, "seco", fa)
        chk("LUMINA con A: base/key en LuminaEventualA, acento en LuminaEventualB, sin Montserrat en los diálogos",
            "LuminaEventualA" in ass and "LuminaEventualB" in ass
            and not any("Montserrat" in ln for ln in ass.splitlines() if ln.startswith("Dialogue")), ass[-400:])
        dd = LU.fontsdir_ab(fa, TMP / "lumina_fonts")
        chk("LUMINA: fontsdir con las 2 copias renombradas", sorted(p.stem for p in dd.iterdir()) == ["LuminaEventualA", "LuminaEventualB"])
    else:
        print("SALTA LUMINA (la skill no está en este equipo)")
finally:
    shutil.rmtree(TMP, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
