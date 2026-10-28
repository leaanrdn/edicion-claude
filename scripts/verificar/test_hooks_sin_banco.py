#!/usr/bin/env python
"""test_hooks_sin_banco.py — regla 27-10 (Leandro, «solo para h66-h69»): los HOOKS FOUNDER H66-H69 no usan el banco ni
repiten un clip de NINGÚN entregado; cuerpos, H65- y H70+ siguen con la regla vieja. Hermético: arma un Downloads falso
en una carpeta temporal y corre `broll_reuso_founder.py` con BRF_RAIZ (no toca ningún proyecto real).

    python scripts/verificar/test_hooks_sin_banco.py        # rc 0 = todos los casos dan lo esperado
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

GATE = Path(__file__).resolve().parents[1] / "banco" / "broll_reuso_founder.py"
REG = Path(__file__).resolve().parents[1] / "banco" / "registrar_broll.py"
B = "C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS/"
try:
    sys.stdout.reconfigure(encoding="utf-8")   # 27-10: en consola cp1252 el «→» de los casos tiraba UnicodeEncodeError
except Exception:  # noqa: BLE001
    pass


def pieza(raiz, proy, ad, clips, archivo="split.json"):
    e = raiz / proy / ad / "edit"
    e.mkdir(parents=True, exist_ok=True)
    (e / archivo).write_text(json.dumps({"planos": [{"t0": i, "t1": i + 1, "modo": "full", "clip": c}
                                                    for i, c in enumerate(clips)]}), encoding="utf-8")


def correr(raiz, *args, script=GATE):
    r = subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env={**os.environ, "BRF_RAIZ": str(raiz), "PYTHONUTF8": "1"})
    return r.returncode, r.stdout + r.stderr


def agujeros_2710(R):
    """27-10 22:xx (H66 ad4/ad5): un caso por cada agujero por el que un b-roll de un hook no contaba como usado."""
    def w(rel, txt):
        p = R / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(txt, encoding="utf-8")
    led = "FOUNDER/FOUNDER-H66-R8-LEDGER"   # (1) ledger con rutas SIN extensión + copia con blur anotada
    pieza(R, led, "ad1", [f"{R}/{led}/ad1/broll/h66-ad1-c1-blur.mp4"], "compose.json")
    w(f"{led}/_BROLL-USADOS.md", "| pieza | uso | clip |\n|---|---|---|\n"
      "| ad1 | fondo (blur) · copia `ad1/broll/h66-ad1-c1-blur.mp4` | _stock/h66-ad1-x/pexels_99999993 |\n")
    pieza(R, "FOUNDER/FOUNDER-H66-R3-LEDGER2", "ad1", [])
    w("FOUNDER/FOUNDER-H66-R3-LEDGER2/_BROLL-USADOS.md", "| ad1 | fondo F1 croma | frasco/real/Md_sinext_202601010011 |\n")
    # (2) caché VIEJA (sin "_v") que ya tenía ese md leído con el parser viejo (refs []): tiene que re-leerse
    md = R / led / "_BROLL-USADOS.md"
    st = md.stat()
    (R / "_cache_broll_entregados.json").write_text(json.dumps({str(md): [st.st_mtime_ns, st.st_size, []]}), encoding="utf-8")
    pfx = "FOUNDER/FOUNDER-H66-R7-POSTFX"   # (3) _edicion.json post_fx insert_recuadro (pitido: en hooks NO es exento)
    pieza(R, pfx, "ad1", [])
    pieza(R, pfx, "ad5", [])
    w(f"{pfx}/_edicion.json", json.dumps({"_default": {"estilo": "1"}, "ad1": {"post_fx": [
        {"paso": "insert_recuadro", "imagen": B + "pitido/ugc/Postfx_202601010012.mp4", "desde": 3.5, "hasta": 4.6}]},
        "ad5": {"post_fx": [{"paso": "insert_recuadro", "imagen": B + "pitido/ugc/Propio_202601010017.mp4"}]}}))
    w(f"{pfx}/ad2/edit/_post_fx.json", json.dumps({"pasos": [   # (4) _post_fx.json: el clip sólo dentro del texto del paso
        "insert_recuadro 3.5-4.64 s · imagen=Pasos_202601010013.mp4, ancho_pct=38.0, fade=0.0, y=auto"]}))
    w(f"{pfx}/ad3/edit/_insert_oido.json", json.dumps({"imagen": B + "oido/ciencia/Insert_clip_202601010014.mp4",   # (5a)
                                                       "t_clip": 1.0, "desde": 3.4, "hasta": 4.2}))
    w(f"{pfx}/ad4/edit/_insert_oido.json", json.dumps({"imagen": f"{R}/{pfx}/ad4/broll/oido.png", "desde": 3.4,   # (5b) PNG
                                                       "hasta": 4.2, "origen": B + "oido/ciencia/Insert_origen_202601010015.mp4"}))
    sin = "FOUNDER/FOUNDER-H66-R6-COPIA"    # (6) copia local sin origen → AVISO (no rojo)
    pieza(R, sin, "ad1", [f"{R}/{sin}/ad1/broll/copia_sin_registrar.mp4"], "compose.json")
    reg = "FOUNDER/FOUNDER-H66-R5-REGISTRADA"   # (7) registrar_broll.py anota el origen de la copia → sin aviso, origen usado
    pieza(R, reg, "ad1", [f"{R}/{reg}/ad1/broll/h66-ad1-f1.mp4"], "compose.json")
    rc, out = correr(R, "FOUNDER-H66-R5-REGISTRADA", "ad1", "frasco/real/Origen_reg_202601010016.mp4", "--copia",
                     f"{R}/{reg}/ad1/broll/h66-ad1-f1.mp4", "--uso", "fondo F1 croma (blur)", script=REG)
    if rc:
        print(f"FALLA registrar_broll.py rc {rc}: {out[-400:]}")
    pieza(R, "FOUNDER/FOUNDER-H66-R4-OTRO", "ad1", [B + "frasco/real/Md_sinext_202601010011.mp4"])
    pieza(R, "FOUNDER/FOUNDER-H66-R4-OTRO", "ad2", [B + "pitido/ugc/Postfx_202601010012.mp4"])
    pieza(R, "FOUNDER/FOUNDER-H66-R4-OTRO", "ad3", [B + "oido/ciencia/Insert_origen_202601010015.mp4"])
    return [  # (args, rc, texto que TIENE que estar, descripción, texto que NO tiene que estar)
        (("--donde", "pexels_99999993"), 1, "FOUNDER/FOUNDER-H66-R8-LEDGER ad1 (_BROLL-USADOS.md)",
         "ledger: `_stock/…/pexels_X` SIN extensión cuenta (y la caché vieja sin versión se re-lee)", None),
        (("FOUNDER-H66-R4-OTRO", "ad1"), 1, "USADO  md_sinext_202601010011  ->  FOUNDER/FOUNDER-H66-R3-LEDGER2 ad1",
         "ledger: `frasco/real/x` SIN extensión → otro hook que lo usa → ROJO", None),
        (("FOUNDER-H66-R8-LEDGER", "ad1"), 0, "OK FOUNDER-H66-R8-LEDGER ad1: 2 clips",
         "ledger: sus propios clips (copia + origen) no son reuso contra sí mismo → VERDE, sin aviso", "AVISO"),
        (("FOUNDER-H66-R4-OTRO", "ad2"), 1, "USADO  postfx_202601010012  ->  FOUNDER/FOUNDER-H66-R7-POSTFX ad1",
         "_edicion.json post_fx insert_recuadro (pitido/, no exento en hooks) → otro hook → ROJO", None),
        (("FOUNDER-H66-R7-POSTFX", "ad5"), 0, "OK FOUNDER-H66-R7-POSTFX ad5: 1 clips",
         "_edicion.json: el insert propio no es reuso contra sí mismo → VERDE", None),
        (("--donde", "pasos_2026"), 1, "FOUNDER/FOUNDER-H66-R7-POSTFX ad2 (_post_fx.json)",
         "_post_fx.json: «imagen=X.mp4» dentro del texto del paso cuenta", None),
        (("--donde", "insert_"), 1, "2 clip(s) con «insert_»",
         "_insert_oido.json: imagen = CLIP y PNG con \"origen\" cuentan los dos", None),
        (("FOUNDER-H66-R4-OTRO", "ad3"), 1, "USADO  insert_origen_202601010015  ->  FOUNDER/FOUNDER-H66-R7-POSTFX ad4",
         "_insert_oido.json \"origen\" del PNG → otro hook que usa el clip → ROJO", None),
        (("FOUNDER-H66-R6-COPIA", "ad1"), 0, "COPIA SIN ORIGEN «copia_sin_registrar.mp4»",
         "copia local que no figura en ningún ledger → AVISO (rc 0)", None),
        (("FOUNDER-H66-R5-REGISTRADA", "ad1"), 0, "OK FOUNDER-H66-R5-REGISTRADA ad1: 2 clips",
         "registrar_broll.py --copia: copia anotada → sin aviso, su origen cuenta como suyo", "AVISO"),
        (("--donde", "origen_reg"), 1, "FOUNDER/FOUNDER-H66-R5-REGISTRADA ad1 (_BROLL-USADOS.md)",
         "registrar_broll.py: el ORIGEN de la copia queda en el índice (`--donde` lo encuentra)", None),
    ]


def main():
    fallas = 0
    with tempfile.TemporaryDirectory() as td:
        R = Path(td)
        H66 = "FOUNDER/FOUNDER-H67-R9-PRUEBA"   # modo «sin_banco» (H67-H69); el H66 real va en modo «banco_nunca_usado»
        N66 = "FOUNDER/FOUNDER-H66-R9-NUNCA"
        pieza(R, N66, "ad1", [B + "oido/Nunca_usado_202601010006.mp4"])                                 # banco 0 usos → verde
        pieza(R, N66, "ad2", [B + "oido/Cuerpo_dos_202601010009.mp4"])                                   # lo usa el cuerpo H66
        pieza(R, "FOUNDER/FOUNDER-CUERPO-H66-PR", "ad2", [B + "oido/Cuerpo_dos_202601010009.mp4"])
        pieza(R, N66, "ad3", [B + "pitido/3d/Exento_prueba_202601010001.mp4"])                           # lo usa el H67 ad4
        bf = R / "BANCO CLIPS MENTRA LABS" / "oido"
        bf.mkdir(parents=True)
        for nm in ("Nunca_usado_202601010006.mp4", "Cuerpo_banco_202601010002.mp4", "Libre_202601010007.mp4"):
            (bf / nm).write_bytes(b"")
        (R / H66).mkdir(parents=True, exist_ok=True)   # el modo «sin_banco» ya sólo existe por pisado (27-10 20:5x)
        (R / H66 / "_edicion.json").write_text('{"regla_broll_hook": "sin_banco"}', encoding="utf-8")
        pieza(R, "FOUNDER/FOUNDER-CUERPO-H60-XX", "ad1", [B + "oido/Cuerpo_banco_202601010002.mp4"])     # 2 cuerpos: reusan
        pieza(R, "FOUNDER/FOUNDER-CUERPO-H66-PR", "ad3", [B + "oido/Doble_202601010010.mp4"] * 2)         # 2 veces en el video
        pieza(R, "FOUNDER/FOUNDER-H67-R1-MARCA", "ad1", [B + "oido/Marca_nunca_202601010008.mp4"])
        (R / "FOUNDER/FOUNDER-H67-R1-MARCA/_edicion.json").write_text('{"regla_broll_hook": "banco_nunca_usado"}',
                                                                       encoding="utf-8")
        pieza(R, H66, "ad1", [B + "oido/circulacion/Prueba_banco_202601010000.mp4"])                    # banco → rojo
        pieza(R, H66, "ad2", [f"{R}/{H66}/_stock/h66-ad2-x/pexels_99999991.mp4",                           # stock nuevo
                              f"{R}/{H66}/ad2/broll/h66-ad2-pizarra.mp4", "edit/_compose/fondo.mp4",       # placas: no
                              f"{R}/{H66}/ad2/edit/_anim/x.mp4", B + "otros/endcard/endcard_ok.mp4", "01.mp4"])
        pieza(R, H66, "ad3", [f"{R}/{H66}/_stock/h66-ad3/pexels_99999992 (1).mp4"])                       # copia de un usado
        pieza(R, "R70", "ad1", ["b-roll/pexels_99999992.mp4"], "job.json")                                 # (no FOUNDER)
        pieza(R, H66, "ad4", ["pitido/3d/Exento_prueba_202601010001.mp4"])                                 # exento → rojo igual
        pieza(R, H66, "ad5", [f"{R}/{H66}/_stock/h66-ad5/mixkit_88888.mp4"])
        (R / "OTRO-PROY").mkdir()
        (R / "OTRO-PROY" / "_BROLL-USADOS.md").write_text("| ad2 | stock/mixkit-88888-720.mp4 | ok |\n", encoding="utf-8")
        pieza(R, "FINAL CLAUDE/X", "ad1", [f"{R}/{H66}/_stock/h66-ad2-x/pexels_99999991.mp4"])             # se ignora
        pieza(R, "FOUNDER/FOUNDER-CUERPO-H66-PR", "ad1", [B + "oido/Cuerpo_banco_202601010002.mp4"])        # cuerpo
        pieza(R, "FOUNDER/FOUNDER-H70-R1-PRUEBA", "ad1", [B + "oido/H70_banco_202601010003.mp4"])           # H70: vieja
        pieza(R, "FOUNDER/FOUNDER-H65-PRUEBA", "ad1", [B + "oido/H65_banco_202601010004.mp4"])              # H65: vieja
        pieza(R, "FOUNDER/FOUNDER-H68-R1-MARCA", "ad1", [B + "oido/H68_banco_202601010005.mp4"])            # marca vieja
        (R / "FOUNDER/FOUNDER-H68-R1-MARCA/_edicion.json").write_text('{"regla_broll_hook": "vieja"}', encoding="utf-8")
        casos = agujeros_2710(R) + [  # (args, rc esperado, texto que tiene que aparecer, descripción[, texto prohibido])
            # ↑ 27-10 22:xx VAN PRIMERO: el 1.º prueba la caché vieja, antes de que otra corrida la rehaga
            (("FOUNDER-H67-R9-PRUEBA", "ad1"), 1, "BANCO  oido/circulacion/Prueba_banco", "hook H67 + clip del banco → ROJO"),
            (("FOUNDER-H67-R9-PRUEBA", "ad2"), 0, "OK FOUNDER-H67-R9-PRUEBA ad2: 1 clips", "hook H67 + stock nuevo (+ pizarra, _compose, _anim, endcard, a-roll) → VERDE"),
            (("FOUNDER-H67-R9-PRUEBA", "ad3"), 1, "USADO  stock:pexels_99999992  ->  R70 ad1", "hook H67 + pexels (copia) ya usado en otro proyecto → ROJO"),
            (("FOUNDER-H67-R9-PRUEBA", "ad4"), 1, "BANCO  pitido/3d/Exento_prueba", "hook H67 + carpeta exenta (pitido/) → ROJO"),
            (("FOUNDER-H67-R9-PRUEBA", "ad5"), 1, "USADO  stock:mixkit_88888  ->  OTRO-PROY ad2", "hook H67 + mixkit ya en un _BROLL-USADOS.md ajeno → ROJO"),
            (("FOUNDER-H66-R9-NUNCA", "ad1"), 0, "1 del banco NUNCA usado", "hook H66 (banco_nunca_usado) + banco con 0 usos → VERDE"),
            (("FOUNDER-H66-R9-NUNCA", "ad2"), 1, "USADO  cuerpo_dos_202601010009  ->  FOUNDER/FOUNDER-CUERPO-H66-PR ad2", "hook H66 + banco que ya usó el CUERPO H66 → ROJO"),
            (("FOUNDER-CUERPO-H66-PR", "ad2"), 1, "cuerpo_dos_202601010009  ->  FOUNDER-H66-R9-NUNCA ad2", "y viceversa: el CUERPO H66 ve el clip del hook (regla vieja) → ROJO"),
            (("FOUNDER-H66-R9-NUNCA", "ad3"), 1, "USADO  exento_prueba_202601010001  ->  FOUNDER/FOUNDER-H67-R9-PRUEBA ad4", "hook H66 + banco exento ya usado en otro hook → ROJO"),
            (("FOUNDER-H66-R9-NUNCA", "--libres", "oido"), 0, "3 clips · 1 sin uso", "--libres con un hook H66 → ofrece SÓLO lo nunca usado"),
            (("FOUNDER-H67-R1-MARCA", "ad1"), 0, "1 del banco NUNCA usado", '_edicion.json "regla_broll_hook": "banco_nunca_usado" pisa el H67'),
            (("FOUNDER-CUERPO-H66-PR", "ad1"), 0, "OK FOUNDER-CUERPO-H66-PR ad1: 1 clips, ninguno reusado", "CUERPO H66 + banco libre → VERDE (regla vieja)"),
            (("FOUNDER-H70-R1-PRUEBA", "ad1"), 0, "1 del banco NUNCA usado", "H70 → hook desde H66: banco nunca usado → VERDE"),
            (("FOUNDER-CUERPO-H60-XX", "ad1"), 0, "ninguno reusado", "CUERPO reutiliza un clip de OTRO cuerpo → VERDE (27-10 20:5x)"),
            (("FOUNDER-CUERPO-H66-PR", "ad3"), 1, "REPETIDO dentro del video", "CUERPO con el mismo clip 2 veces → ROJO"),
            (("FOUNDER-H65-PRUEBA", "ad1"), 0, "ninguno reusado", "H65 → regla vieja (banco libre)"),
            (("FOUNDER-H68-R1-MARCA", "ad1"), 0, "ninguno reusado", '_edicion.json "regla_broll_hook": "vieja" pisa el número'),
            (("FOUNDER-H67-R9-PRUEBA", "--libres", "oido"), 2, "el banco NO vale", "--libres con un hook H67 → no ofrece"),
        ]
        for args, rc_esp, txt, desc, *prohibido in casos:
            rc, out = correr(R, *args)
            ok = rc == rc_esp and txt in out and not (prohibido and prohibido[0] and prohibido[0] in out)
            fallas += not ok
            print(f"{'OK  ' if ok else 'FALLA'} {desc}" + ("" if ok else f"\n      rc {rc} (esperado {rc_esp})\n      {out.strip()[:600]}"))
    print(f"{'TODO BIEN' if not fallas else f'!! {fallas} FALLA(S)'} — test_hooks_sin_banco")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
