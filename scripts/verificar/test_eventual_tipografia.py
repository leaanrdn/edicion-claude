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
(7) 22-11 INTER −74: la A 24 (Inter) se dibuja con `ttf_a` = copia apretada −7,4 % del em (espacios intactos) en los 4
    dibujantes y LUMINA; mide más ajustado; el mínimo compensado y el cartel del letterbox NO leen el tracking.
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

    # ───────── (1b) la A varía en TODA la H (02-11 noche, choque C) ─────────
    F = TMP / "FOUNDER"
    E54 = {f"ad{i}": {ET.CLAVE: e["archivo"]} for i, e in enumerate(L, 1)}          # las 54 A ocupadas
    SENUELOS = ["FOUNDER-H95-R1-T-CRUDOS", "FOUNDER-H95-R1-T-CRUDOS-CRUDOS", "_old-FOUNDER-H95-R9", "FOUNDER-H95-R8-old",
                "_SOMBRA-H95-R7", "FOUNDER-H95_backup", "FOUNDER-H95-R6-10S"]
    for s in SENUELOS:
        wj(F / s / "_edicion.json", E54)
    wj(TMP / "H95_bak" / "_edicion.json", E54)
    nombres95 = ["FOUNDER-H95-R1-T", "FOUNDER-CUERPO-H95-T", "H95-REF"]
    chk("clave_h: renovada/cuerpo/REF de la H95 → H95 · CRUDOS, 10S, _old, -old, _SOMBRA, _backup, _bak → None",
        all(ET.clave_h(n) == "H95" for n in nombres95) and all(ET.clave_h(n) is None for n in SENUELOS + ["H95_bak"]),
        {n: ET.clave_h(n) for n in nombres95 + SENUELOS + ["H95_bak"]})
    chk("clave_h: alias (FOUNDER-H60-RENOVADA-4 → H59 · R76-VIERNES → H29) · R vieja / muestra → None",
        ET.clave_h("FOUNDER-H60-RENOVADA-4") == "H59" and ET.clave_h("R76-VIERNES") == "H29"
        and ET.clave_h("FOUNDER-R2-GON") is None and ET.clave_h("R95-X") is None
        and ET.clave_h("MUESTRAS-ESTILO-2026-11-02") is None)

    def armar_h95(base):
        """4 renovadas FOUNDER × 6 + cuerpo (sin A) + una REF no-FOUNDER con A8 y A29 ya puestas → carpetas sin A."""
        rs = [base / "FOUNDER" / f"FOUNDER-H95-R{i}-T" for i in range(1, 5)] + [base / "FOUNDER" / "FOUNDER-CUERPO-H95-T"]
        for d in rs:
            wj(d / "_edicion.json", {"_default": {"x": 1}, **{f"ad{i}": {"music": "m"} for i in range(1, 7 if "-R" in d.name else 2)}})
        wj(base / "H95-REF" / "_edicion.json",
           {"ad1": {ET.CLAVE: A8}, "ad2": {"textos": [{"opts": f"--eventual --fuente fonts/EventualA/{Path(A29).name}"}]}})
        return rs

    def piezas_de(d):
        return sorted(k for k, v in rj(d / "_edicion.json").items() if not k.startswith("_") and isinstance(v, dict))

    def a_de(dirs):
        return [a for d in dirs for a in ET.usadas_en_tanda(rj(d / "_edicion.json"))]

    carp95 = armar_h95(TMP)
    porques = []
    for d in carp95:
        ag, av, _dst = ET.asignar_y_escribir(d, piezas_de(d))
        porques += [x for _, x in ag.values()]
    todas = a_de(carp95 + [TMP / "H95-REF"])
    chk("(a) H95 = 4 renovadas × 6 + cuerpo + REF (2 A ya puestas) → 27 A, 0 repetidas",
        len(todas) == 27 and len(set(todas)) == 27, (len(todas), len(set(todas))))
    chk("(a) el porqué dice «la H95 (n carpeta(s))»", len(porques) == 25 and all("la H95 (" in x for x in porques), porques[:2])
    chk("(c) los señuelos con las 54 A (CRUDOS, 10S, _old, -old, _SOMBRA, _backup, _bak) no cuentan: ningún ⚠",
        not any("⚠" in x for x in porques), [x for x in porques if "⚠" in x][:2])
    cfg1 = rj(carp95[0] / "_edicion.json")
    chk("(a) asignar_y_escribir sólo agrega la clave (lo demás intacto)",
        cfg1["_default"] == {"x": 1} and all(cfg1[p].get("music") == "m" and cfg1[p].get(ET.CLAVE) for p in piezas_de(carp95[0])), cfg1)
    casa2 = armar_h95(TMP / "casa2")
    for d in casa2:
        ET.asignar_y_escribir(d, piezas_de(d))
    chk("(b) determinista: la misma H armada en otra carpeta da las mismas A",
        all(rj(a / "_edicion.json") == rj(b / "_edicion.json") for a, b in zip(carp95, casa2)))
    antes = {d: (d / "_edicion.json").read_text(encoding="utf-8") for d in carp95}
    re_ag = [ET.asignar_y_escribir(d, piezas_de(d))[0] for d in carp95]
    chk("(b) re-asignar toda la H95 → nada nuevo y ningún _edicion.json cambia",
        all(x == {} for x in re_ag) and all((d / "_edicion.json").read_text(encoding="utf-8") == antes[d] for d in carp95), re_ag)
    R5 = F / "FOUNDER-H95-R5-NUEVA"
    wj(R5 / "_edicion.json", {f"ad{i}": {} for i in range(1, 7)})
    ag5, _, _ = ET.asignar_y_escribir(R5, piezas_de(R5))
    todas5 = a_de(carp95 + [TMP / "H95-REF", R5])
    chk("(b) renovada NUEVA de la H95 (6) → no mueve las viejas · 33 A sin repetir",
        len(ag5) == 6 and all((d / "_edicion.json").read_text(encoding="utf-8") == antes[d] for d in carp95)
        and len(todas5) == 33 and len(set(todas5)) == 33, (len(ag5), len(todas5), len(set(todas5))))
    wj(F / "FOUNDER-H94-R1-T" / "_edicion.json", E54)
    wj(F / "FOUNDER-H94-R2-T" / "_edicion.json", {"ad1": {}})
    ag94, _, _ = ET.asignar_y_escribir(F / "FOUNDER-H94-R2-T", ["ad1"])
    chk("(c) las 54 A ya usadas en la H94 → la menos usada + ⚠ «en la H94»",
        "ad1" in ag94 and "⚠" in ag94["ad1"][1] and "la H94" in ag94["ad1"][1] and ET.resolver_a(ag94["ad1"][0]), ag94)
    wj(TMP / "R95-Y" / "_edicion.json", {"ad1": {ET.CLAVE: A8}})
    wj(TMP / "R95-X" / "_edicion.json", {p: {} for p in piezas})
    agx, _, _ = ET.asignar_y_escribir(TMP / "R95-X", piezas)
    chk("(c) tanda sin H (R95-X, con hermana R95-Y) → como antes: sólo su carpeta, «la tanda»",
        agx == ET.asignar({}, piezas, "R95-X")[0] and all("en la tanda" in x for _, x in agx.values()), agx)
    SC = EDIC / "scripts" / "comun" / "eventual_tipografia.py"
    rc, out = run([SC, carp95[0], "--h"], EDIC)
    chk("--h: la H95 entera (7 carpetas, 33 A) sin repetir", rc == 0 and "# H95: 7 carpeta(s) · 33 A asignada(s)" in out
        and "sin repetir" in out and "CRUDOS" not in out, out)
    wj(F / "FOUNDER-H93-R1-T" / "_edicion.json", {"ad1": {ET.CLAVE: A8}})
    wj(F / "FOUNDER-H93-R2-T" / "_edicion.json", {"ad1": {ET.CLAVE: A8}})
    rc, out = run([SC, F / "FOUNDER-H93-R1-T", "--h"], EDIC)
    chk("--h: marca las REPETIDAS de la H", rc == 0 and "REPETIDAS" in out and Path(A8).stem in out, out)
    rc, out = run([SC, TMP / "R95-X", "--h"], EDIC)
    chk("--h: tanda sin H lo dice", rc == 0 and "no resuelve a una H" in out, out)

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

    # ───────── (7) 22-11 INTER −74: la A = Inter (24) lleva tracking −7,4 % del em (medición + quemado; espacios no) ─────────
    from fontTools.ttLib import TTFont  # noqa: E402
    A24 = ET.resolver_a("24")
    chk("(7) la A 24 es 24-inter.ttf con tracking_pct −7,4; la 25 (Inter Tight) y la 8 sin tracking",
        A24 and A24["archivo"].endswith("24-inter.ttf") and ET.tracking_pct(A24) == -7.4
        and ET.tracking_pct("25") == 0.0 and ET.tracking_pct(A8) == 0.0, A24)
    t24 = Path(ET.ttf_a(A24))
    chk("(7) ttf_a(24) = copia apretada en fonts/EventualA/_tracking/ con el MISMO nombre (resolver_a la reconoce)",
        t24.parent == ET.DIR_TRK and t24.name == "24-inter.ttf" and t24.exists()
        and (ET.resolver_a(t24.name) or {}).get("n") == 24, t24)
    fo, fn_ = TTFont(str(ET.ruta(A24["archivo"]))), TTFont(str(t24))
    upm = fo["head"].unitsPerEm
    dA = fo["hmtx"][fo.getBestCmap()[ord("A")]][0] - fn_["hmtx"][fn_.getBestCmap()[ord("A")]][0]
    esp = [(fo["hmtx"][fo.getBestCmap()[c]][0], fn_["hmtx"][fn_.getBestCmap()[c]][0]) for c in (0x20, 0xA0) if c in fo.getBestCmap()]
    chk("(7) la copia aprieta cada letra 7,4 % del em (A: −round(UPM·0,074)) y los ESPACIOS conservan su avance",
        dA == round(upm * 0.074) and esp and all(a == b for a, b in esp), (upm, dA, esp))
    chk("(7) ttf_a de una A SIN tracking (8, 29) = ruta() de siempre", Path(ET.ttf_a(A8)) == Path(ET.ruta(A8))
        and Path(ET.ttf_a(A29)) == Path(ET.ruta(A29)))
    chk("(7) sin_tracking: la copia → la original; otra ruta → igual",
        Path(ET.sin_tracking(t24)) == Path(ET.ruta(A24["archivo"])) and Path(ET.sin_tracking(ET.ruta(A8))) == Path(ET.ruta(A8)))
    MT = cargar("minimo_tipografia_t", EDIC / "scripts" / "comun" / "minimo_tipografia.py")
    chk("(7) el MÍNIMO compensado NO lee el tracking: ancho_relativo(copia apretada) == ancho_relativo(original)",
        abs(MT.ancho_relativo(str(t24)) - MT.ancho_relativo(str(ET.ruta(A24["archivo"])))) < 1e-9,
        (MT.ancho_relativo(str(t24)), MT.ancho_relativo(str(ET.ruta(A24["archivo"])))))
    _td = [p for p in MT._todas() if p.name.lower() == "24-inter.ttf"]
    chk("(7) minimo_tipografia --todas lista la 24 UNA vez y es la original (no la de _tracking/)",
        len(_td) == 1 and _td[0].parent.name == "EventualA", _td)
    l_o = TPm.rg_layout("y si el silencio", "NO EXISTIERA", 600, font=str(ET.ruta(A24["archivo"])))
    l_t = TPm.rg_layout("y si el silencio", "NO EXISTIERA", 600, font=str(t24))
    chk("(7) la MEDICIÓN usa el tracking: con la copia apretada el renglón entra MÁS GRANDE en el mismo ancho",
        l_t["fs2"] > l_o["fs2"] + 0.5, (l_o["fs2"], l_t["fs2"]))
    ttf, tx, ab, av = EB.letra_y_texto("en una semana", eventual_a="24")
    chk("(7) eventual_barra con la A 24 dibuja con la copia apretada", Path(ttf) == t24, ttf)
    _dir0 = ET.DIR_TRK
    try:
        ET.DIR_TRK = TMP / "trk"
        g1 = Path(ET.ttf_a(A24)); m1 = g1.stat().st_mtime_ns
        g2 = Path(ET.ttf_a(A24))
        chk("(7) ttf_a genera la copia si falta (nameID 3 = etiqueta) y no la regenera si está al día",
            g1 == TMP / "trk" / "24-inter.ttf" and g2.stat().st_mtime_ns == m1
            and TTFont(str(g1))["name"].getDebugName(3) == ET._etiqueta_trk(A24, -7.4)
            and not [x for x in (TMP / "trk").iterdir() if x.name.endswith(".tmp.ttf")], list((TMP / "trk").iterdir()))
    finally:
        ET.DIR_TRK = _dir0
    fuentes_dib = {"texto_pantalla.py": 1, "scripts/componer/eventual_barra.py": 1, "scripts/componer/textos_renglones.py": 2,
                   "scripts/componer/marca_texto.py": 1}
    cuenta = {k: (EDIC / k).read_text(encoding="utf-8").count("ET.ttf_a(") for k in fuentes_dib}
    cxc = (EDIC / "scripts" / "comun" / "claves_xc.py")
    chk("(7) los 4 dibujantes del texto dinámico usan ET.ttf_a; el cartel del letterbox (claves_xc) NO",
        all(cuenta[k] >= n for k, n in fuentes_dib.items()) and (not cxc.exists() or "ttf_a(" not in cxc.read_text(encoding="utf-8")),
        cuenta)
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
        chk("(7) LUMINA con la A 24 (Inter) usa la copia apretada; con la 8, la de siempre",
            Path(LU.resolver_fuente_a({"fuente_a": "24"})) == Path(ET.ttf_a("24")) and Path(ET.ttf_a("24")).parent == ET.DIR_TRK
            and Path(fa) == Path(ET.ruta(A8)), (LU.resolver_fuente_a({"fuente_a": "24"}), fa))
    else:
        print("SALTA LUMINA (la skill no está en este equipo)")

    # ───────── (6) editar.py: ningún video sin A (02-11 noche, choque D) ─────────
    # Tanda temporal con COPIA del _edicion.json de un cuerpo real (si está en el disco; si no, uno mínimo). El nombre
    # «FOUNDER-CUERPO-H92-…» es de la H92 pero `registro_costo` no lo anota; FINAL_CLAUDE a la carpeta temporal.
    TE = F / "FOUNDER-CUERPO-H92-E2E"
    REAL = EDIC.parent / "FOUNDER" / "FOUNDER-CUERPO-H66-FR" / "_edicion.json"
    ec = rj(REAL) if REAL.exists() else {"_default": {}, "ad1": {}}
    base_p = next((v for k, v in ec.items() if not k.startswith("_") and isinstance(v, dict)), {})
    base_p.pop(ET.CLAVE, None)
    ec = {**{k: v for k, v in ec.items() if k.startswith("_")}, "ad1": dict(base_p), "ad2": dict(base_p)}
    wj(TE / "_edicion.json", ec)
    for p in ("ad1", "ad2"):
        (TE / p / "edit").mkdir(parents=True)
    (TE / "ad2" / "edit" / "final.mp4").write_bytes(b"0")                      # ad2 = editada/entregada
    wj(F / "FOUNDER-H92-R1-T" / "_edicion.json", {"ad1": {ET.CLAVE: A29}})     # hermana de la H92 con A29
    origen = f"copia de {REAL.parent.name}" if REAL.exists() else "sintética"
    ENV_ED = {**os.environ, "PYTHONUTF8": "1", "EDITAR_DISCO_MIN_GB": "0", "FINAL_CLAUDE": str(TMP / "FINAL")}

    def editar(*args):
        r = subprocess.run([sys.executable, str(EDIC / "editar.py"), str(TE), "ad1", "ad2", *args], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", cwd=str(EDIC), env=ENV_ED, **kwargs_sin_ventana())
        lin = [x for x in (r.stdout + r.stderr).splitlines() if "letra A" in x]
        return r.returncode, lin, (TE / "_edicion.json").read_text(encoding="utf-8")

    crudo0 = (TE / "_edicion.json").read_text(encoding="utf-8")
    rc, lin, crudo = editar("--solo", "cierre", "-n")
    chk(f"(d) editar.py --solo cierre ({origen}): no asigna A", rc == 0 and not lin and crudo == crudo0, (rc, lin))
    rc, lin, crudo = editar("--solo", "cartel", "-n")
    chk("(d) editar.py -n (DRY): dice la A de ad1 en UNA línea y no escribe", rc == 0 and len(lin) == 1 and "ad1" in lin[0]
        and "(DRY" in lin[0] and crudo == crudo0, (rc, lin))
    rc, lin, crudo = editar("--solo", "cartel")          # el paso falla (pieza sin video): la A se asigna ANTES de editar
    e = json.loads(crudo)
    chk("(d) editar.py asigna la A a la pieza sin A y sin final.mp4, en UNA línea, distinta de la hermana de la H92",
        len(lin) == 1 and "ad1" in lin[0] and "la H92" in lin[0] and ET.a_de_cfg(e["ad1"])
        and e["ad1"][ET.CLAVE] != A29, (rc, lin, e["ad1"].get(ET.CLAVE)))
    chk("(d) editar.py no toca la pieza con final.mp4 (ad2 sin A) ni el resto del _edicion.json",
        ET.CLAVE not in e["ad2"] and {k: v for k, v in e["ad1"].items() if k != ET.CLAVE} == base_p
        and e["ad2"] == base_p, e.get("ad2"))
    a1 = e["ad1"][ET.CLAVE]
    rc, lin, crudo = editar("--solo", "cartel")
    chk("(d) editar.py otra vez: la A ya escrita no cambia y no repite la línea",
        not lin and json.loads(crudo)["ad1"][ET.CLAVE] == a1, lin)
finally:
    shutil.rmtree(TMP, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
