# -*- coding: utf-8 -*-
"""test_calibrar_uso.py — la barra de uso semanal leída en PÍXELES y la calibración de `plan_1pct_eq` (12-11, HERRAMIENTA;
Leandro mandó la captura «Weekly (7 day) · 36 % · Resets Sat, Nov 14 at 4:00 PM»: medir la barra en píxeles para tener
el % con decimales, y que la diferencia entre dos capturas dé cuántos tokens son el 1 % del plan).
Copia la forma de test_off_screen.py (chk + fallas + exit 1). TODO corre en un temporal: ni `analisis/_costos/` ni la vara
real se tocan (EDICION_COSTOS_DIR · MEDIDOR_VARA · MEDIDOR_PROYECTOS · CALIBRAR_VIEJOS · CALIBRAR_DESKTOP_HIST).
  1. lector: la captura real (414×86, tema oscuro) = 35,97 ± 0,05 % medido en las filas centrales con borde subpíxel;
     barras sintéticas en 0 %, 100 % y 50 % a zoom 2× con tema claro, en otro lugar del lienzo y con texto arriba
     (prueba que no hay coordenadas fijas); sin barra → para con mensaje; dos barras → pide --barra.
  2. cuentas con lecturas falsas: (a) desde el reset (DEDUCIDO) y (b) entre dos lecturas de la misma ventana (MEDIDO)
     con banda por la resolución en px; ningún tramo cruza ventanas; con 3 lecturas, la unidad que mejor sigue la barra
     y el aviso de mezcla de modelos.
  3. CLI: --guardar registra (copia del PNG + reset heredado); --aplicar con Δ% < 3 NO escribe (ni backup);
     con Δ% ≥ 3 escribe valor + nota «MEDIDO …» + backup en _viejos, sin tocar el resto ni el LF.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

EDIC = Path(__file__).resolve().parents[2]
SCRIPT = EDIC / "scripts" / "analisis" / "calibrar_uso.py"
FIX = Path(__file__).resolve().parent / "fixtures_uso_barra" / "captura-2026-11-12-1824.png"
VARA = EDIC / "analisis" / "_costos" / "vara-procesos.json"
sys.path.insert(0, str(SCRIPT.parent))

OSCURO = {"fondo": (25, 26, 27), "riel": (42, 43, 44), "relleno": (135, 136, 137), "texto": (200, 200, 200)}
CLARO = {"fondo": (250, 249, 245), "riel": (232, 230, 220), "relleno": (60, 110, 200), "texto": (40, 40, 40)}

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def barra_png(ruta, W, H, barras, tema, textos=(), linea=None, S=8):
    """Barras con extremos redondeados y antialias real (dibujadas a S× y promediadas por área).
    barras: [(x0, y0, largo, alto, pct)] en px (x0/largo pueden ser fraccionarios: múltiplos de 1/S)."""
    big = Image.new("RGB", (W * S, H * S), tema["fondo"])
    d = ImageDraw.Draw(big)
    for x0, y0, largo, alto, pct in barras:
        caja = [round(x0 * S), round(y0 * S), round((x0 + largo) * S) - 1, round((y0 + alto) * S) - 1]
        forma = Image.new("L", big.size, 0)
        ImageDraw.Draw(forma).rounded_rectangle(caja, radius=alto * S // 2, fill=255)
        big.paste(tema["riel"], mask=forma)
        if pct > 0:
            corte = Image.new("L", big.size, 0)
            ImageDraw.Draw(corte).rectangle([caja[0], caja[1], round((x0 + largo * pct / 100) * S) - 1, caja[3]], fill=255)
            big.paste(tema["relleno"], mask=ImageChops.multiply(forma, corte))
    f = ImageFont.load_default(size=14 * S)
    for x, y, t in textos:
        d.text((x * S, y * S), t, fill=tema["texto"], font=f)
    if linea is not None:                                   # separador de 1 px a lo ancho (no es una barra)
        d.rectangle([0, linea * S, W * S - 1, (linea + 1) * S - 1], fill=tema["riel"])
    big.resize((W, H), Image.BOX).save(ruta)
    return ruta


def leer(ruta, **kw):
    import calibrar_uso as CU
    try:
        return CU.leer_barra(ruta, **kw), None
    except Exception as e:  # noqa: BLE001  (SinBarra u otro: el mensaje es lo que se mira)
        return None, e


def correr(args, env):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, encoding="utf-8", env=env)


def msg_jsonl(mid, cuando, out_tokens=2_000_000, modelo="claude-sonnet-4-5"):
    return json.dumps({"type": "assistant", "timestamp": cuando.astimezone().isoformat(),
                       "message": {"id": mid, "model": modelo, "role": "assistant",
                                   "usage": {"input_tokens": 0, "output_tokens": out_tokens,
                                             "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}}})


if __name__ == "__main__":
    if not SCRIPT.exists():
        chk("existe scripts/analisis/calibrar_uso.py", False, "(todavía no)")
        print("\n" + f"{len(fallas)} FALLA(S): " + " · ".join(fallas))
        sys.exit(1)
    import calibrar_uso as CU

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)

        # ── 1. lector ────────────────────────────────────────────────────────────────────────────────────
        r, e = leer(FIX)
        chk("captura real: 35,97 ± 0,05 %", r is not None and abs(r["pct"] - 35.97) <= 0.05,
            f"({r and round(r['pct'], 3)} · {e})")
        chk("captura real: relleno ≈ 143,9 px y riel ≈ 399,9 px (filas centrales, borde subpíxel)",
            r is not None and abs(r["relleno_px"] - 143.86) <= 0.12 and abs(r["riel_px"] - 399.9) <= 0.12,
            f"({r and (round(r['relleno_px'], 2), round(r['riel_px'], 2), r.get('filas_centrales'))})")
        chk("captura real: resolución 0,25 %/px y tema oscuro detectado",
            r is not None and abs(r["res_pct_px"] - 0.25) <= 0.005 and r.get("tema") == "oscuro",
            f"({r and (round(r['res_pct_px'], 4), r.get('tema'))})")

        p0 = barra_png(td / "cero.png", 320, 70, [(20.375, 44, 250.25, 8, 0)], OSCURO,
                       textos=[(20, 6, "Weekly (7 day)"), (250, 6, "0%")])
        r, e = leer(p0)
        chk("sintética 0 % (oscuro, 320×70): 0,00 ± 0,05", r is not None and abs(r["pct"]) <= 0.05 and abs(r["riel_px"] - 250.25) <= 0.15,
            f"({r and (round(r['pct'], 3), round(r['riel_px'], 2))} · {e})")

        p100 = barra_png(td / "cien.png", 500, 90, [(31.5, 60, 420, 8, 100)], CLARO,
                         textos=[(30, 10, "Weekly (7 day)"), (420, 10, "100%")])
        r, e = leer(p100)
        chk("sintética 100 % (claro, 500×90): 100,00 ± 0,05", r is not None and abs(r["pct"] - 100) <= 0.05,
            f"({r and round(r['pct'], 3)} · {e})")

        p50 = barra_png(td / "cincuenta-2x.png", 900, 200, [(37.5, 150, 800, 12, 50)], CLARO,
                        textos=[(40, 40, "Weekly (7 day)"), (40, 80, "Resets Sat, Nov 14 at 4:00 PM"), (780, 60, "50%")],
                        linea=20)
        r, e = leer(p50)
        chk("sintética 50 % a zoom 2× y tema claro (900×200, separador de 1 px arriba): 50,00 ± 0,08",
            r is not None and abs(r["pct"] - 50) <= 0.08 and abs(r["riel_px"] - 800) <= 0.3 and r.get("tema") == "claro",
            f"({r and (round(r['pct'], 3), round(r['riel_px'], 2), r.get('tema'), r.get('filas'))} · {e})")
        chk("zoom 2×: la resolución se duplica (0,125 %/px)", r is not None and abs(r["res_pct_px"] - 0.125) <= 0.003,
            f"({r and round(r['res_pct_px'], 4)})")

        nada = barra_png(td / "nada.png", 400, 90, [], OSCURO, textos=[(10, 10, "Weekly (7 day)"), (10, 50, "36% used")])
        r, e = leer(nada)
        chk("sin barra (sólo texto): para con mensaje, no inventa", r is None and e is not None and "barra" in str(e).lower(),
            f"({r and r['pct']} · {e})")
        r, e = leer(barra_png(td / "liso.png", 300, 60, [], CLARO))
        chk("imagen lisa: para con mensaje", r is None and e is not None, f"({e})")

        dos = barra_png(td / "dos.png", 420, 140, [(10, 40, 400, 8, 20), (10, 110, 400, 8, 60)], OSCURO,
                        textos=[(10, 10, "Current session"), (10, 80, "Weekly (7 day)")])
        r, e = leer(dos)
        chk("dos barras: para y pide --barra", r is None and e is not None and "--barra" in str(e), f"({e})")
        r, e = leer(dos, barra=2)
        chk("dos barras con barra=2: la de abajo (60 %)", r is not None and abs(r["pct"] - 60) <= 0.08,
            f"({r and round(r['pct'], 3)} · {e})")

        # ── 2. cuentas con lecturas falsas ──────────────────────────────────────────────────────────────
        ep = lambda s: datetime.fromisoformat(s).timestamp()  # noqa: E731  (hora local naive)
        ev = CU.Eventos([
            (ep("2026-11-07 10:00"), "opus", 9e9, 9e9, 999e6),            # antes del reset: no cuenta
            (ep("2026-11-08 12:00"), "opus", 1000e6, 180e6, 300e6),       # reset → r1 (todo Opus)
            (ep("2026-11-09 18:00"), "sonnet", 800e6, 150e6, 150e6),      # r1 → r2 (todo Sonnet)
            (ep("2026-11-10 18:00"), "opus", 500e6, 90e6, 150e6),         # r2 → r3 (todo Opus)
            (ep("2026-11-15 08:00"), "sonnet", 100e6, 75e6, 75e6),        # ventana siguiente → r4
        ])
        L = [{"n": 1, "hora": "2026-11-09T12:00", "pct": 20.0, "riel_px": 400.0, "reset": "2026-11-14T16:00"},
             {"n": 2, "hora": "2026-11-10T12:00", "pct": 30.0, "riel_px": 400.0, "reset": "2026-11-14T16:00"},
             {"n": 3, "hora": "2026-11-11T12:00", "pct": 40.0, "riel_px": 400.0, "reset": "2026-11-14T16:00"},
             {"n": 4, "hora": "2026-11-15T10:00", "pct": 5.0, "riel_px": 400.0, "reset": "2026-11-21T16:00"}]
        R = CU.calibrar(L, ev)
        a1 = R["a"][0]
        chk("(a) #1: 300 M EQ_MODELO / 20 % = 15 M · EQ 9 M · CRUDO 50 M (lo de antes del reset no cuenta)",
            abs(a1["por_1pct"]["eq_modelo"] - 15e6) < 1 and abs(a1["por_1pct"]["eq"] - 9e6) < 1
            and abs(a1["por_1pct"]["crudo"] - 50e6) < 1, f"({a1['por_1pct']})")
        chk("(a) va marcada DEDUCIDO y #4 usa SU ventana (75 M / 5 % = 15 M)",
            a1["tipo"] == "DEDUCIDO" and abs(R["a"][3]["por_1pct"]["eq_modelo"] - 15e6) < 1, f"({R['a'][3]['por_1pct']})")
        b = {(x["de"], x["a"]): x for x in R["b"]}
        b12 = b.get((1, 2))
        chk("(b) #1→#2: 150 M / 10 % = 15 M, MEDIDO, banda 150/10,25 – 150/9,75 (±½ px por lectura)",
            b12 is not None and b12["tipo"] == "MEDIDO" and abs(b12["por_1pct"]["eq_modelo"] - 15e6) < 1
            and abs(b12["banda"]["eq_modelo"][0] - 150e6 / 10.25) < 10 and abs(b12["banda"]["eq_modelo"][1] - 150e6 / 9.75) < 10,
            f"({b12 and (b12['por_1pct']['eq_modelo'], b12['banda']['eq_modelo'])})")
        chk("(b) ningún tramo cruza ventanas (#3→#4 no existe)", (3, 4) not in b and set(b) == {(1, 2), (2, 3)}, f"({sorted(b)})")
        ba = R["b_ancho"]
        chk("(b) el par más ancho de la ventana es #1→#3 (Δ 20 %) = 15 M",
            ba is not None and (ba["de"], ba["a"]) == (1, 3) and abs(ba["por_1pct"]["eq_modelo"] - 15e6) < 1, f"({ba and (ba['de'], ba['a'])})")
        chk("(b) reparto por modelo en el tramo: #1→#2 100 % Sonnet",
            b12 is not None and abs(b12["mezcla"].get("sonnet", 0) - 1) < 1e-9, f"({b12 and b12['mezcla']})")
        U = R["unidad"]
        chk("3 lecturas: la unidad que mejor sigue la barra es EQ_MODELO (dispersión 0)",
            U is not None and U["mejor"] == "eq_modelo" and U["cv"]["eq_modelo"] < 1e-9 < U["cv"]["eq"], f"({U})")
        chk("aviso de mezcla: Opus 0–100 % entre tramos, EQ_MODELO la compensa",
            bool(R["mezcla"]) and "EQ_MODELO" in R["mezcla"], f"({R['mezcla']})")
        R2 = CU.calibrar(L[:2], ev)
        chk("con 2 lecturas no elige unidad (hace falta ≥ 3)", R2["unidad"] is None)

        # ── 3. CLI: registrar · --aplicar ───────────────────────────────────────────────────────────────
        costos, proy, viejos = td / "costos", td / "proy" / "P1", td / "viejos"
        costos.mkdir()
        proy.mkdir(parents=True)
        vara = td / "vara.json"
        vara.write_bytes(VARA.read_bytes())
        orig = vara.read_bytes()
        env = {**os.environ, "PYTHONIOENCODING": "utf-8", "EDICION_COSTOS_DIR": str(costos),
               "MEDIDOR_PROYECTOS": str(proy.parent), "MEDIDOR_VARA": str(vara), "CALIBRAR_VIEJOS": str(viejos),
               "CALIBRAR_DESKTOP_HIST": str(td / "no-hay.json")}
        T = lambda s: datetime.fromisoformat(s)  # noqa: E731
        lin = [msg_jsonl("antes", T("2026-11-07 10:00"), out_tokens=90_000_000)]
        lin += [msg_jsonl(f"a{i}", T("2026-11-09 12:00") + timedelta(hours=i)) for i in range(4)]   # #1 → #2: 40 M
        lin += [msg_jsonl(f"b{i}", T("2026-11-10 12:00") + timedelta(hours=i)) for i in range(3)]   # #2 → #3: 30 M
        (proy / "s1.jsonl").write_text("\n".join(lin) + "\n", encoding="utf-8")
        (proy / "s2.jsonl").write_text(msg_jsonl("a0", T("2026-11-09 12:00")) + "\n", encoding="utf-8")  # copia: id repetido

        pngs = [barra_png(td / f"l{i}.png", 414, 86, [(6, 54, 400, 6, p)], OSCURO) for i, p in enumerate((30, 32, 35), 1)]
        r1 = correr([str(pngs[0]), "--hora", "2026-11-09 10:00", "--reset", "2026-11-14 16:00", "--guardar"], env)
        r2 = correr([str(pngs[1]), "--hora", "2026-11-10 10:00", "--guardar"], env)
        J = json.loads((costos / "uso-barra.json").read_text(encoding="utf-8")) if (costos / "uso-barra.json").exists() else {}
        Ls = J.get("lecturas", [])
        chk("--guardar registra: 2 lecturas, % de la barra, px, reset heredado en la 2.ª y copia del PNG en uso-barra/",
            len(Ls) == 2 and r1.returncode == 0 and r2.returncode == 0 and abs(Ls[1]["pct"] - 32) < 0.1
            and Ls[1]["reset"].startswith("2026-11-14T16:00") and Ls[0]["riel_px"] > 399
            and all((costos / x["png"]).exists() for x in Ls),
            f"(rc {r1.returncode}/{r2.returncode}) {[(x.get('pct'), x.get('reset'), x.get('png')) for x in Ls]} " + (r1.stderr + r2.stderr)[-300:])
        r1b = correr([str(pngs[0]), "--hora", "2026-11-09 10:00", "--guardar"], env)
        n_ = len(json.loads((costos / "uso-barra.json").read_text(encoding="utf-8"))["lecturas"])
        chk("la misma captura dos veces no se duplica", n_ == 2, f"({n_}) " + r1b.stdout[-200:])

        ra = correr(["--aplicar"], env)
        chk("--aplicar con Δ% = 2 (< 3): NO escribe la vara ni hace backup, y lo dice",
            ra.returncode != 0 and vara.read_bytes() == orig and not (viejos.exists() and any(viejos.iterdir()))
            and "no aplico" in ra.stdout.lower(), f"(rc {ra.returncode}) " + (ra.stdout + ra.stderr)[-300:])

        r3 = correr([str(pngs[2]), "--hora", "2026-11-11 10:00", "--guardar"], env)
        chk("3.ª lectura: sin --aplicar sólo muestra lo que escribiría (vara intacta)",
            r3.returncode == 0 and vara.read_bytes() == orig and "escribiría" in r3.stdout.lower(),
            f"(rc {r3.returncode}) " + (r3.stdout + r3.stderr)[-300:])
        chk("--guardar escribe el informe uso-barra.md", (costos / "uso-barra.md").exists())

        rb = correr(["--aplicar"], env)
        try:
            nueva = json.loads(vara.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            nueva = {"_error": str(e)}
        vieja = json.loads(orig.decode("utf-8"))
        bak = list(viejos.glob("*")) if viejos.exists() else []
        chk("--aplicar con Δ% = 5 (#1→#3, 70 M deduplicado): plan_1pct_eq ≈ 14 M",
            rb.returncode == 0 and abs(float(nueva.get("plan_1pct_eq", 0)) - 14e6) <= 0.2e6,
            f"(rc {rb.returncode}) {nueva.get('plan_1pct_eq')} " + (rb.stdout + rb.stderr)[-300:])
        chk("nota «MEDIDO <fecha> · lecturas #1 … #3»",
            str(nueva.get("_plan_1pct_eq_nota", "")).startswith("MEDIDO") and "#1" in nueva.get("_plan_1pct_eq_nota", "")
            and "#3" in nueva.get("_plan_1pct_eq_nota", ""), f"({str(nueva.get('_plan_1pct_eq_nota'))[:160]})")
        chk("backup previo en _viejos con los bytes originales",
            len(bak) == 1 and hashlib.sha1(bak[0].read_bytes()).digest() == hashlib.sha1(orig).digest(), f"({bak})")
        otras = {k: v for k, v in nueva.items() if k not in ("plan_1pct_eq", "_plan_1pct_eq_nota")}
        chk("el resto de la vara igual y el LF respetado",
            otras == {k: v for k, v in vieja.items() if k not in ("plan_1pct_eq", "_plan_1pct_eq_nota")}
            and b"\r\n" not in vara.read_bytes())

    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
