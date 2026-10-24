# -*- coding: utf-8 -*-
"""Tests del GATE DE VARIEDAD (scripts/plan/variedad_tanda.py, N1, 24-10). Sin renders, sin tandas reales.

    python scripts/verificar/test_variedad_tanda.py            # sintéticos + fixtures (calibración)
    python scripts/verificar/test_variedad_tanda.py --reales   # además las tandas reales de Downloads (sólo lectura)

Las fixtures `fixtures_variedad/` son: H61-V1 y H62 RECONSTRUIDOS (no dejaron plan) y H61-V2 / H63-V2 (copias de los
planes reales). Sale con código 1 si algo falla.
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "plan"))
os.environ.pop("VARIEDAD_APERTURAS", None)   # los tests no dependen de otra rama
import variedad_tanda as V  # noqa: E402

FIX = AQUI / "fixtures_variedad"
CAT = V.CAT
ENCABEZADO = "| video | ARRANQUE | resto | sub: letra · modo · animación · tamaño | cartel | acento · eventuales |\n|---|---|---|---|---|---|\n"


def correr(args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = V.main(args)
    return rc, buf.getvalue()


def fila(i, arr, sub, acento="SIN color de acento", cartel="SIN cartel", resto=""):
    return f"| ad{i} | {arr} | {resto} | {sub} | {cartel} | {acento} |\n"


def plan_tmp(filas, extra="", nombre="FOUNDER-TEST-1"):
    d = Path(tempfile.mkdtemp()) / nombre
    d.mkdir()
    (d / "_PLAN-EDICION.md").write_text(f"# plan\nTipo: FOUNDER\n{extra}\n" + ENCABEZADO + "".join(filas), encoding="utf-8")
    return d


def nivel(salida):
    return [ln for ln in salida.splitlines() if ln.startswith("VARIEDAD")][0].split()[1]


FMTS = ["**PANTALLA DIVIDIDA**", "**DESENFOQUE + TEXTOS EVENTUALES**", "**INSERTS DE IMÁGENES**", "**CROMA**", "**ÍCONOS TACHADOS**", "**CAMBIO DE PLANO**"]
SUBS = ["POPPINS · 2 renglones · REVELA · GRANDE", "INTER · 1 renglón · REVELA SECO · CHICO", "MONTSERRAT · 2 renglones · REVELA SECO · CHICO",
        "ROBOTO · 1 renglón · REVELA · GRANDE", "REDHAT · 1 renglón · REVELA SECO · GRANDE", "GOTHAM · palabra por encuadre · POP · GRANDE"]
ACS = ["rosa #FF5FA2", "azul #4D8DFF", "SIN color de acento", "verde #22C55E", "naranja #FF8A00", "violeta #A78BFA"]


def plan_bueno(**kw):
    filas = [fila(i + 1, FMTS[i], SUBS[i], ACS[i]) for i in range(6)]
    return filas


class Parseo(unittest.TestCase):
    def test_sub_celda(self):
        s = V.parse_sub("RED HAT DISPLAY Bold · 1 renglón · REVELA SECO · CHICO")
        self.assertEqual((s["letra"], s["modo"], s["anim"], s["tamano"]), ("REDHAT", "1r", "REVELA-SECO", "CHICO"))
        s = V.parse_sub("GOTHAM Bold · palabra por encuadre · POP · GRANDE")
        self.assertEqual((s["letra"], s["modo"], s["anim"], s["tamano"]), ("GOTHAM", "palabra", "POP", "GRANDE"))
        s = V.parse_sub("MONTSERRAT ExtraBold · 2 renglones · REVELA · CHICO")
        self.assertEqual((s["letra"], s["modo"], s["anim"]), ("MONTSERRAT", "2r", "REVELA"))
        s = V.parse_sub("Montserrat Apretada Bold · palabra por encuadre · apertura que sube · GRANDE")
        self.assertEqual((s["letra"], s["anim"]), ("APRETADA", "SUBE"))

    def test_acento_familias(self):
        self.assertEqual(V.familia_hex("#FF2D2D"), "rojo")
        self.assertEqual(V.familia_hex("#FF5FA2"), "rosa")
        self.assertEqual(V.familia_hex("#4D8DFF"), "azul")
        self.assertEqual(V.familia_hex("#5BC8FF"), "celeste")
        self.assertEqual(V.familia_hex("#F5C542"), "amarillo")
        self.assertEqual(V.familia_hex("#A78BFA"), "violeta")
        self.assertIsNone(V.familia_hex("#FFFFFF"))
        self.assertEqual(V.bgr_a_hex("&H00D8FF"), "#FFD800")
        self.assertTrue(V.parse_acento("SIN color de acento (todo blanco)")["sin"])
        self.assertEqual(V.parse_acento("dorado #F5C542 en «CARO» · eventuales blancos")["familias"], ["amarillo"])

    def test_formato(self):
        self.assertEqual(V.clasificar_formato("CAMBIO DE PLANO"), "cambio_de_plano")
        self.assertEqual(V.clasificar_formato("RÁFAGA de b-roll full"), "rafaga_broll")
        self.assertEqual(V.clasificar_formato("INSERT DE COMENTARIO desde el cuadro 0"), "insert_comentario")
        self.assertEqual(V.clasificar_formato("CARDS DE COMENTARIO en secuencia"), "insert_comentario")
        self.assertEqual(V.clasificar_formato("PANTALLA DIVIDIDA INVERTIDA"), "split")

    def test_recurso_negado(self):
        r = V.recursos_en({"arranque": "x", "resto": "SIN blanco y negro; sin desenfoque"})
        self.assertEqual(r, {})
        r = V.recursos_en({"arranque": "**DESENFOQUE + TEXTOS**", "resto": "BLANCO Y NEGRO en la cita"})
        self.assertEqual(r, {"desenfoque": "arranque", "byn": "resto"})


class Catalogo(unittest.TestCase):
    def test_limpieza(self):
        an = CAT["animaciones"]
        for k in ("APERTURA-FUNDIDO", "APERTURA-SUBE", "APERTURA-POP"):
            self.assertNotIn(k, an)
        self.assertFalse(any("fundido" in json.dumps(v).lower() for v in an.values()))
        for k in ("REVELA", "REVELA-SECO", "POP", "SECO", "SUBE"):
            self.assertTrue(an[k]["founder"])
        for k, v in an.items():
            if v["familia"] in ("karaoke", "kbold"):
                self.assertFalse(v["founder"], k)
                self.assertEqual(v["modos"], ["1r"])
        self.assertEqual(an["POP"]["modos"], ["palabra"])
        self.assertEqual(an["REVELA"]["modos"], ["2r", "1r"])
        self.assertTrue(CAT["sombras"]["nube"]["sin_entrada"])
        self.assertIn("caja", CAT["no_se_sortean"])
        self.assertIn("sombreado", CAT["no_se_sortean"])

    def test_umbrales_con_fuente(self):
        self.assertEqual(V.UMBRALES["fecha"], "2026-10-24")
        for k, d in V.DIMS.items():
            self.assertTrue(d.get("fuente"), k)
        self.assertEqual(V.DIMS["apertura"]["rojo_desde"], 3)


class Reglas(unittest.TestCase):
    def test_plan_bueno_verde(self):
        d = plan_tmp(plan_bueno(), "APERTURA: sin en todas")
        rc, out = correr([str(d)])
        self.assertEqual((rc, nivel(out)), (0, "VERDE"), out)

    def test_formato_repetido_rojo(self):
        f = plan_bueno()
        f[1] = fila(2, FMTS[0], SUBS[1], ACS[1])
        d = plan_tmp(f, "APERTURA: sin en todas")
        rc, out = correr([str(d)])
        self.assertEqual(rc, 1)
        self.assertIn("formato de arranque «split» en 2 de 6", out)
        rc, out = correr([str(d), "--aviso"])
        self.assertEqual(rc, 0)
        self.assertIn("modo AVISO", out)

    def test_declarada_no_es_rojo(self):
        f = plan_bueno()
        f[1] = fila(2, FMTS[0], SUBS[1], ACS[1])
        d = plan_tmp(f, "APERTURA: sin en todas\nVARIEDAD DECLARADA: formato — el guion de ad1 y ad2 pide split\n")
        rc, out = correr([str(d)])
        self.assertEqual(rc, 0, out)
        self.assertIn("decl.", out)

    def test_apertura_implicita_rojo_y_declarable(self):
        # 3 arranques que NO traen formato propio y sin columna APERTURA -> el default del motor en 3 = ROJO (§26)
        f = [fila(1, "**CAMBIO DE PLANO**", SUBS[0], ACS[0]), fila(2, "**DESENFOQUE + EVENTUALES**", SUBS[1], ACS[1]),
             fila(3, "**ÍCONOS TACHADOS**", SUBS[2], ACS[2]), fila(4, "**PANTALLA DIVIDIDA**", SUBS[3], ACS[3]),
             fila(5, "**CROMA**", SUBS[4], ACS[4]), fila(6, "**INSERTS DE IMÁGENES**", SUBS[5], ACS[5])]
        d = plan_tmp(f)
        rc, out = correr([str(d)])
        self.assertEqual(rc, 1, out)
        self.assertIn("apertura", out)
        d2 = plan_tmp(f, "VARIEDAD DECLARADA: apertura — la prueba pide el default en todas")
        rc, out = correr([str(d2)])
        self.assertEqual(rc, 0, out)

    def test_apertura_sin_no_cuenta(self):
        f = plan_bueno()
        d = plan_tmp(f, "APERTURA: sin en todas")
        rc, out = correr([str(d)])
        self.assertEqual(rc, 0)

    def test_modo_animacion(self):
        f = plan_bueno()
        f[0] = fila(1, FMTS[0], "POPPINS · 2 renglones · KARAOKE · GRANDE", ACS[0])
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)
        self.assertIn("karaoke", out.lower())
        f[0] = fila(1, FMTS[0], "POPPINS · 2 renglones · POP · GRANDE", ACS[0])
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)
        self.assertIn("no vale en modo «2r»", out)
        # las reglas duras no se declaran
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas\nVARIEDAD DECLARADA: animacion — x"))])
        self.assertEqual(rc, 1)

    def test_palabra_chico_rojo(self):
        f = plan_bueno()
        f[5] = fila(6, FMTS[5], "GOTHAM · palabra por encuadre · POP · CHICO", ACS[5])
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)
        self.assertIn("palabra por encuadre en CHICO", out)

    def test_tamano_todo_igual_rojo(self):
        f = [fila(i + 1, FMTS[i], SUBS[i].replace("CHICO", "GRANDE"), ACS[i]) for i in range(6)]
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)
        self.assertIn("GRANDE y CHICO tienen que ir mezclados", out)

    def test_acento_repetido(self):
        f = [fila(i + 1, FMTS[i], SUBS[i], "rojo #FF2D2D") for i in range(6)]
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)
        self.assertIn("acento «rojo»", out)
        # 4 de 6 = sólo aviso (calibrado con H62); 'sin acento' no cuenta como repetición
        f = [fila(i + 1, FMTS[i], SUBS[i], "rojo #FF2D2D" if i < 4 else "SIN color de acento") for i in range(6)]
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual((rc, nivel(out)), (0, "AVISO"), out)

    def test_tres_acentos_rojo(self):
        f = plan_bueno()
        f[0] = fila(1, FMTS[0], SUBS[0], "rosa #FF5FA2 y azul #4D8DFF y verde #22C55E")
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)

    def test_recurso_mismo_como(self):
        f = plan_bueno()
        f[0] = fila(1, "**DESENFOQUE + TEXTOS**", SUBS[0], ACS[0])
        f[1] = fila(2, "**B-ROLL FULL**", SUBS[1], ACS[1], resto="desenfoque a mitad")
        d = plan_tmp(f, "APERTURA: sin en todas")
        rc, out = correr([str(d)])
        self.assertEqual(nivel(out), "VERDE", out)   # arranque vs resto = OTRA manera
        f[1] = fila(2, "**B-ROLL FULL**", SUBS[1], ACS[1], resto="desenfoque a mitad")
        f[2] = fila(3, "**INSERTS DE IMÁGENES**", SUBS[2], ACS[2], resto="desenfoque otra vez")
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)
        self.assertIn("el mismo «cómo»", out)

    def test_estilo_sub_igual(self):
        f = plan_bueno()
        f[1] = fila(2, FMTS[1], SUBS[0], ACS[1])
        rc, out = correr([str(plan_tmp(f, "APERTURA: sin en todas"))])
        self.assertEqual(rc, 1)
        self.assertIn("mismo estilo de sub", out)

    def test_pocas_piezas_no_mide_reparto(self):
        d = plan_tmp(plan_bueno()[:3], "APERTURA: sin en todas")
        rc, out = correr([str(d)])
        self.assertEqual(rc, 0)

    def test_sin_plan(self):
        d = Path(tempfile.mkdtemp()) / "FOUNDER-X"
        d.mkdir()
        rc, _ = correr([str(d)])
        self.assertEqual(rc, 2)

    def test_replica_no_aplica(self):
        d = Path(tempfile.mkdtemp()) / "R75-H19"
        d.mkdir()
        (d / "_PLAN-EDICION.md").write_text("x\n" + ENCABEZADO + "".join(fila(i + 1, "**A-ROLL + CARTEL**", SUBS[0]) for i in range(6)), encoding="utf-8")
        rc, out = correr([str(d)])
        self.assertEqual(rc, 0)
        self.assertIn("NO APLICA", out)


class Contra(unittest.TestCase):
    def test_solo_si_comparten_cuerpo(self):
        ant = plan_tmp(plan_bueno(), "Cuerpo: `FINAL CLAUDE/FOUNDER-CUERPO-RENOVADAS/x-sinmusica.mp4`\nAPERTURA: sin en todas", "FOUNDER-ANT")
        nue = plan_tmp(plan_bueno(), "Cuerpo: `FINAL CLAUDE/FOUNDER-CUERPO-RENOVADAS/x-sinmusica.mp4`\nAPERTURA: sin en todas", "FOUNDER-NUE")
        rc, out = correr([str(nue), "--contra", str(ant)])
        self.assertIn("ya lo usó", out)
        otro = plan_tmp(plan_bueno(), "Cuerpo: `FINAL CLAUDE/FOUNDER-CUERPO-LOTAPA/x.mp4`\nAPERTURA: sin en todas", "FOUNDER-OTRO")
        rc, out = correr([str(nue), "--contra", str(otro)])
        self.assertNotIn("ya lo usó", out)
        self.assertIn("no comparten cuerpo", out)


class Despues(unittest.TestCase):
    def _tanda(self, job_sub, plan_tam="GRANDE"):
        d = plan_tmp([fila(1, "**PANTALLA DIVIDIDA**", f"MONTSERRAT · 2 renglones · REVELA SECO · {plan_tam}", "rosa #FF5FA2"),
                      fila(2, "**CROMA**", SUBS[1], ACS[1]), fila(3, "**INSERTS DE IMÁGENES**", SUBS[2], ACS[2]),
                      fila(4, "**ÍCONOS TACHADOS**", SUBS[3], ACS[3]), fila(5, "**DESENFOQUE**", SUBS[4], ACS[4]),
                      fila(6, "**CAMBIO DE PLANO**", SUBS[5], ACS[5])], "APERTURA: sin en todas")
        ed = {"_default": {"fx": "--every 0 --solo-apertura --apertura off --no-audio"}}
        for i in range(1, 7):
            ed[f"ad{i}"] = {"font": "Montserrat", "revela_seco": True, "sub": job_sub, "cartel": []}
            (d / f"ad{i}" / "edit").mkdir(parents=True)
            (d / f"ad{i}" / "edit" / "job.json").write_text(json.dumps({"font": "Montserrat", "revela_seco": True, "sub": job_sub, "estilo": "montserrat2"}), encoding="utf-8")
        (d / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")
        return d

    def test_plan_no_llego_al_job(self):
        d = self._tanda(100, "GRANDE")   # el plan pide GRANDE y el job quedó en CHICO (100)
        rc, out = correr([str(d), "--despues"])
        self.assertEqual(rc, 1, out)
        self.assertIn("el plan dice GRANDE y el job tiene CHICO", out)

    def test_coincide(self):
        d = self._tanda(134, "GRANDE")
        rc, out = correr([str(d), "--despues"])
        self.assertIn("el plan dice", out)    # ad1 coincide en tamaño; el resto del plan no coincide con este job sintético
        self.assertNotIn("ad1: el plan dice GRANDE", out)

    def test_apertura_real_default_seis(self):
        d = self._tanda(134)
        ed = json.loads((d / "_edicion.json").read_text(encoding="utf-8"))
        ed["_default"]["fx"] = "--every 0 --solo-apertura"
        (d / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")
        rc, out = correr([str(d), "--despues"])
        self.assertEqual(rc, 1)
        self.assertIn("apertura «zoom_out_borroso» en 6 de 6", out)

    def test_eventual_con_caja_y_nube(self):
        d = self._tanda(134)
        ed = json.loads((d / "_edicion.json").read_text(encoding="utf-8"))
        ed["ad1"]["cartel"] = [{"texto": "X", "eventual": True, "opts": "--estilo negra --desde 1 --hasta 2"},
                               {"texto": "Y", "eventual": True, "opts": "--estilo sombra --sombra nube --entrada sube --desde 3 --hasta 4"}]
        (d / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")
        rc, out = correr([str(d), "--despues"])
        self.assertIn("EVENTUAL con caja", out)
        self.assertIn("--sombra nube Y --entrada", out)


class Calibracion(unittest.TestCase):
    """La tanda rechazada da ROJO; las buenas no; la perfecta de Leandro no da ROJO; la réplica no aplica."""

    def test_v1_rojo(self):
        rc, out = correr([str(FIX / "H61-V1")])
        self.assertEqual((rc, nivel(out)), (1, "ROJO"), out)
        for k in ("«aroll_cartel» en 4 de 6", "apertura «zoom_out_borroso» en 4 de 6", "acento «rojo»"):
            self.assertIn(k, out)

    def test_v2_solo_apertura(self):
        rc, out = correr([str(FIX / "H61-V2")])
        rojos = [ln for ln in out.splitlines() if "[ROJO ]" in ln]
        self.assertEqual(len(rojos), 1, out)
        self.assertIn("apertura", rojos[0])
        self.assertIn("ad1, ad3, ad6", rojos[0])   # las 3 que el juez neutro vio abrir igual

    def test_h63_verde(self):
        rc, out = correr([str(FIX / "H63-V2")])
        self.assertEqual((rc, nivel(out)), (0, "VERDE"), out)

    def test_h62_no_rojo(self):
        rc, out = correr([str(FIX / "H62")])
        self.assertEqual(rc, 0, out)
        self.assertNotEqual(nivel(out), "ROJO")


@unittest.skipUnless("--reales" in sys.argv, "sólo con --reales")
class Reales(unittest.TestCase):
    DL = AQUI.parents[2]

    def test_reales(self):
        casos = {"FOUNDER-H61-RENOVADA-5": 1, "FOUNDER-H63-RENOVADA-8": 0}
        for t, rc_esp in casos.items():
            if not (self.DL / "FOUNDER" / t).is_dir():
                self.skipTest(f"{t} no está en disco")
            rc, out = correr([t])
            self.assertEqual(rc, rc_esp, out)
        v1 = self.DL / "AUDITORIA-SISTEMA-2026-10-24" / "golden" / "_entradas_v1"
        if v1.is_dir():
            rc, out = correr(["FOUNDER-H61-RENOVADA-5", "--despues", "--dir", str(v1), "--plan", str(v1 / "_no_hay_plan.md")])
            self.assertEqual(rc, 1, out)


if __name__ == "__main__":
    unittest.main(argv=[a for a in sys.argv if a != "--reales"], verbosity=1)
