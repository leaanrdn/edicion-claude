# -*- coding: utf-8 -*-
"""test_zooms_alternados.py — P6a ZOOMS-ALTERNADOS (17-11, técnica Z02 de _recursos-xception/CATALOGO-Y-PLAN.md: punch-in SECO
alternado 100 % ↔ f cada ≈0,7 s; refs 41, 23): `scripts/componer/zooms_alternados.py` genera/fusiona `edit/zooms.json`.

    python -P scripts/verificar/test_zooms_alternados.py                 (rc 0 = todo verde; ~20-40 s, 1 render de 14 s)
    python -P scripts/verificar/test_zooms_alternados.py --sin-reales    (sin el caso real H75 ad3)

1. SINTÉTICO (14 s de a-roll): palabras cada 0,24 s (coma cada 5, punto cada 9), corte de toma a 6,0 s, recorte interno a 10,0 s,
   b-roll full (split.json planos) 2,5-3,6, insert chico (compose.json) 11,0-11,8, cortes_forzados [12,6], y un zoom PROGRESIVO
   ya escrito 7,0-8,2 (se FUSIONA: no se pisa, se avisa).
   - todos los tramos nuevos: "tipo":"seco", f 1,12, marcados `_por` zooms_alternados; el zoom viejo queda igual
   - sin solapes (todos), ningún tramo sobre b-roll / insert / el zoom viejo, ninguno cruza un corte ni un corte forzado
   - cada salto cae en el borde de una palabra (±1 cuadro), salvo el fin de un tramo en el borde de su segmento
   - salto a salto dentro de un segmento: 0,7 ± 0,2 s · ningún plano < 0,3 s (micro_plano) · nunca f < 1,0 (aroll_escala)
   - `zoom_tramos.py` (sin --aplicar) acepta el json y renderiza · re-correr = mismo json (idempotente) · --out no toca edit/
2. REAL (sólo LEE `Downloads/H75/ad3/edit`: split hook + 5 b-roll full + cortes_forzados + un seco a mano + sufijo endcard):
   mismas reglas medidas con `huecos_broll.cobertura` y `cortes_aroll.cortes`; mediana del salto 0,6-0,8 s; ≥85 % en ±0,2.
"""
import json
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
GEN = REPO / "scripts" / "componer" / "zooms_alternados.py"
ZT = REPO / "scripts" / "componer" / "zoom_tramos.py"
REAL = Path.home() / "Downloads" / "H75" / "ad3" / "edit"
PY = sys.executable
FPS, CUADRO = 30, 1 / 30
REALES = "--sin-reales" not in sys.argv
FALLAS = []
sys.path.insert(0, str(REPO / "scripts" / "verificar"))
sys.path.insert(0, str(REPO / "scripts" / "comun"))
import cortes_aroll as CA  # noqa: E402
import huecos_broll as HB  # noqa: E402


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + (f"  ({info})" if info else ""))
    if not ok:
        FALLAS.append(nombre)


def gen(edit, *extra):
    if not GEN.exists():
        return subprocess.CompletedProcess([], 2, "", f"no existe {GEN}")
    return subprocess.run([PY, "-P", str(GEN), str(edit), *extra], capture_output=True, text=True, encoding="utf-8",
                          errors="replace")


def lee(p, default=None):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else default


def solapan(Z):
    Z = sorted(Z, key=lambda z: z["t0"])
    return [(a, b) for a, b in zip(Z, Z[1:]) if b["t0"] < (a.get("t_fin", a["t1"]) if a.get("mantener") else a["t1"]) - 1e-6]


def revisar(nombre, edit, Z, viejos, prohibidas, cortes, words, fin, estricto):
    """Reglas comunes. `prohibidas` = [(t0, t1, qué)] (b-roll, inserts, zooms viejos) · `cortes` = [t] (toma, recorte, forzados)."""
    nuevos = [z for z in Z if str(z.get("_por", "")).startswith("zooms_alternados")]
    chk(f"{nombre}: genera tramos", len(nuevos) >= 3, len(nuevos))
    chk(f"{nombre}: los zooms que ya estaban quedan IGUALES", all(v in Z for v in viejos) and len(Z) == len(viejos) + len(nuevos))
    chk(f"{nombre}: todos seco, f 1,12 (nunca < 1,0)", all(z.get("tipo") == "seco" and abs(float(z["f"]) - 1.12) < 1e-9 for z in nuevos))
    chk(f"{nombre}: sin solapes (nuevos + viejos)", not solapan(Z), solapan(Z)[:2])
    malos = [(z["t0"], z["t1"], q, a, b) for z in nuevos for a, b, q in prohibidas if z["t0"] < b - 1e-6 and z["t1"] > a + 1e-6]
    chk(f"{nombre}: ningún tramo sobre b-roll / insert / zoom viejo", not malos, malos[:3])
    cruza = [(z["t0"], z["t1"], c) for z in nuevos for c in cortes if z["t0"] + CUADRO < c < z["t1"] - CUADRO]
    chk(f"{nombre}: ningún tramo cruza un corte (toma, recorte, forzado)", not cruza, cruza[:3])
    chk(f"{nombre}: todo dentro del a-roll (0-{fin:.2f} s)", all(0 <= z["t0"] < z["t1"] <= fin + 1e-6 for z in nuevos))
    bordes = sorted({w["s"] for w in words} | {w["e"] for w in words})
    lim = sorted({a for a, _, _ in prohibidas} | {b for _, b, _ in prohibidas} | set(cortes) | {0.0, fin})

    def en_palabra(t):
        return min(abs(t - b) for b in bordes) <= CUADRO + 1e-3

    saltos = sorted({z["t0"] for z in nuevos} | {z["t1"] for z in nuevos})
    fuera = [t for t in saltos if not en_palabra(t)]
    chk(f"{nombre}: cada salto (t0 Y t1) en el borde de una palabra (±1 cuadro)", not fuera, fuera[:4])
    pegados = [t for t in saltos if min(abs(t - b) for b in lim) < 0.3 - 1e-6]
    chk(f"{nombre}: ningún tramo empieza/termina en un corte o borde de b-roll (cada segmento arranca y termina al 100 %)",
        not pegados, pegados[:4])
    # salto a salto dentro de un mismo segmento (entre límites)
    difs, planos = [], []
    for a, b in zip(lim, lim[1:]):
        s = [t for t in saltos if a < t < b]
        difs += [y - x for x, y in zip(s, s[1:])]
        if s:
            planos += [s[0] - a, b - s[-1]] + [y - x for x, y in zip(s, s[1:])]
    dentro = [d for d in difs if 0.5 - CUADRO - 1e-6 <= d <= 0.9 + CUADRO + 1e-6]
    med = statistics.median(difs) if difs else 0
    if estricto:
        chk(f"{nombre}: salto a salto 0,7 ± 0,2 s (todos)", difs and len(dentro) == len(difs),
            f"{len(dentro)}/{len(difs)} · fuera {[round(d, 3) for d in difs if d not in dentro][:5]}")
    else:
        chk(f"{nombre}: salto a salto 0,7 ± 0,2 s (≥85 %) y mediana 0,6-0,8", difs and len(dentro) >= 0.85 * len(difs)
            and 0.6 <= med <= 0.8, f"{len(dentro)}/{len(difs)} · mediana {med:.3f}")
    chk(f"{nombre}: ningún plano < 0,3 s (micro_plano)", planos and min(planos) >= 0.3 - 1e-6, f"mín {min(planos) if planos else None}")
    return nuevos


def words_sinteticos(fin):
    ws, t, k = [], 0.0, 0
    while t + 0.2 <= fin - 0.05:
        k += 1
        txt = f"p{k}" + ("." if k % 9 == 0 else "," if k % 5 == 0 else "")
        ws.append({"take": 0 if t < 6.0 else 1, "text": txt, "s": round(t, 3), "e": round(t + 0.2, 3)})
        t += 0.24 + (0.08 if txt.endswith(".") else 0.0)
    return ws


tmp = Path(tempfile.mkdtemp(prefix="test_zooms_alt_"))
try:
    # ── SINTÉTICO ──────────────────────────────────────────────────────────────────────────────────────────────────────
    E = tmp / "ad1" / "edit"
    E.mkdir(parents=True)
    FIN = 18.0                     # cola larga 12,6-18 (segmento con varios tramos)
    WS = words_sinteticos(FIN)
    tl = {"out_end": FIN, "words": WS, "takes": [
        {"i": 0, "m": "t0", "out0": 0.0, "out1": 6.0, "frames": 180, "removed": [], "cut0": 0.0, "ins": []},
        {"i": 1, "m": "t1", "out0": 6.0, "out1": 18.0, "frames": 360, "removed": [[4.0, 4.3]], "cut0": 0.0, "ins": []}]}
    (E / "timeline.json").write_text(json.dumps(tl), encoding="utf-8")
    (E / "split.json").write_text(json.dumps({"planos": [{"t0": 2.5, "t1": 3.6, "modo": "full"}]}), encoding="utf-8")
    (E / "compose.json").write_text(json.dumps({"inserts": [{"t0": 11.0, "t1": 11.8, "zona": [640, 1200, 1000, 1640],
                                                             "src": "BANCO/oido/x.png"}]}), encoding="utf-8")
    (E / "job.json").write_text(json.dumps({"cortes_forzados": [12.6]}), encoding="utf-8")
    VIEJO = [{"t0": 7.0, "t1": 8.2, "f": 1.08, "tipo": "progresivo", "_por": "a mano"}]
    (E / "zooms.json").write_text(json.dumps(VIEJO), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s=1080x1920:r={FPS}:d={FIN}", "-f", "lavfi",
                    "-i", "anullsrc=r=48000:cl=stereo", "-t", str(FIN), "-c:v", "libx264", "-preset", "ultrafast", "-crf", "30",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", str(E / "av_nosubs.mp4")], check=True)

    r = gen(E, "--f", "1.12", "--cada-s", "0.7")
    chk("sintético: zooms_alternados.py corre (rc 0)", r.returncode == 0, (r.stdout + r.stderr)[-600:])
    chk("sintético: avisa que FUSIONA con los zooms que ya había", "ya hay" in r.stdout, r.stdout[-300:])
    Z = lee(E / "zooms.json", [])
    cs = [c["t"] for c in CA.cortes(E)]
    chk("fixture: cortes de toma/recorte en 6,0 y 10,0", [round(c, 2) for c in cs] == [6.0, 10.0], cs)
    PROH = [(2.5, 3.6, "b-roll full"), (11.0, 11.8, "insert chico"), (7.0, 8.2, "zoom viejo")]
    if r.returncode == 0:
        revisar("sintético", E, Z, VIEJO, PROH, cs + [12.6], WS, FIN, estricto=True)
        # zoom_tramos lo acepta (sin --aplicar: escribe av_nosubs_zoom.mp4, no pisa av_nosubs.mp4)
        rz = subprocess.run([PY, "-P", str(ZT), str(E), str(E / "zooms.json")], capture_output=True, text=True, encoding="utf-8",
                            errors="replace")
        chk("sintético: zoom_tramos.py acepta el json y renderiza", rz.returncode == 0 and (E / "av_nosubs_zoom.mp4").exists(),
            (rz.stdout + rz.stderr)[-500:])
        antes = (E / "zooms.json").read_bytes()
        r2 = gen(E, "--f", "1.12", "--cada-s", "0.7")
        chk("sintético: re-correr da el MISMO zooms.json (no duplica los suyos)", r2.returncode == 0
            and (E / "zooms.json").read_bytes() == antes)
        alt = tmp / "otro.json"
        r3 = gen(E, "--f", "1.15", "--cada-s", "0.9", "--out", str(alt))
        z3 = lee(alt, [])
        chk("sintético: --out escribe aparte y NO toca edit/zooms.json", r3.returncode == 0 and (E / "zooms.json").read_bytes() == antes
            and any(abs(z.get("f", 0) - 1.15) < 1e-9 for z in z3), (r3.stdout + r3.stderr)[-300:])
    for f_mal in ("0.95", "1.0", "1.25"):
        rb = gen(E, "--f", f_mal, "--out", str(tmp / "malo.json"))
        chk(f"sintético: --f {f_mal} rechazado (aroll_escala / rango seco de zoom_tramos 1,0-1,2)",
            rb.returncode != 0 and not (tmp / "malo.json").exists(), (rb.stdout + rb.stderr)[-200:])
    E2 = tmp / "ad2" / "edit"
    shutil.copytree(E, E2, ignore=shutil.ignore_patterns("*.mp4", "zooms.json"))
    r4 = gen(E2)
    chk("sintético: sin zooms.json previo → lo crea sólo con los alternados (defaults f 1,12 · 0,7 s)", r4.returncode == 0
        and lee(E2 / "zooms.json") and all(str(z.get("_por", "")).startswith("zooms_alternados") for z in lee(E2 / "zooms.json")),
        (r4.stdout + r4.stderr)[-300:])

    # ── REAL (H75 ad3, sólo lectura: se copia el json a %TEMP%) ────────────────────────────────────────────────────────
    if REALES and REAL.exists():
        ER = tmp / "real" / "ad3" / "edit"
        ER.mkdir(parents=True)
        for f in ("timeline.json", "job.json", "split.json", "zooms.json", "prefijo_sufijo.json"):
            if (REAL / f).exists():
                shutil.copy2(REAL / f, ER / f)
        viejos = lee(ER / "zooms.json", [])
        rr = gen(ER, "--f", "1.12", "--cada-s", "0.7")
        chk("real H75 ad3: corre (rc 0)", rr.returncode == 0, (rr.stdout + rr.stderr)[-600:])
        if rr.returncode == 0:
            tlr = lee(ER / "timeline.json")
            finr = float(tlr["out_end"]) - float(tlr.get("prefijo_s") or 0)
            prohr = HB.cobertura(ER) + [(float(z["t0"]), float(z["t1"]), "zoom viejo") for z in viejos]
            cfr = [float(x) for x in lee(ER / "job.json", {}).get("cortes_forzados") or []]
            revisar("real H75 ad3", ER, lee(ER / "zooms.json", []), viejos, prohr, [c["t"] for c in CA.cortes(ER)] + cfr,
                    tlr["words"], finr, estricto=False)
    elif REALES:
        print(f"(sin {REAL}: se salta el caso real)")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{'TODO PASA' if not FALLAS else f'{len(FALLAS)} FALLA(N)'}")
sys.exit(1 if FALLAS else 0)
