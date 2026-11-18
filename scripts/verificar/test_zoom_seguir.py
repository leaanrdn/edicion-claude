# -*- coding: utf-8 -*-
"""test_zoom_seguir.py — P6b SEGUIMIENTO-CARA (17-11, nota de Leandro en la ref 29 «seguimiento de camara-cara», técnica Z01 de
_recursos-xception/CATALOGO-Y-PLAN.md): `zoom_tramos.py` tipo "seguir" + `scripts/componer/cara_traza.py`.

    python -P scripts/verificar/test_zoom_seguir.py                 (rc 0 = todo verde; ~1-2 min, renders de 6-7 s)
    python -P scripts/verificar/test_zoom_seguir.py --sin-reales    (sin el golden real ni la cara real de Mentra)

1. SINTÉTICO: clip 1080×1920 con un CUADRADO blanco de 160 px que se mueve (x ±70 px, y ±60 px). Su traza (la que daría
   cara_traza: una muestra cada 3 cuadros, con jitter, 2 huecos y 1 falso como la mano de la ref 29 a 10,2 s) va a la caché
   `edit/_cara_traza.json`; timeline.json con cortes a 2,0 y 4,0 s y PALABRAS cada 0,2 s («nunca más.» 1,6 s · «Mentra» 3,4 s).
   - sin seguir: el centro oscila > 10 % del ancho (original y con zoom progresivo/seco)
   - con seguir: el centro queda a ±1,5 % del ancla (0,52; 0,34) en todo el tramo
   - v2 (17-11, regla «ZOOM = LO QUE SE DICE»): la escala cambia SÓLO en las palabras de `saltos_en` (y en t0/t1); nada por
     reloj: sin deriva, sin saltos en los cortes; `deriva`/`saltos` → ERROR; palabra que no está → ERROR; tramo abierto y cerrado
     por palabras (`por` + `hasta`); techo default 1,3 (medido: gotero entero en cuadro; H75 ad3 con la mano baja lo toca a ×1,35)
   - escala < 1,0 rechazada (gate aroll_escala) · seguir sobre b-roll rechazado (cobertura de huecos_broll)
2. GOLDEN: sin "seguir", av_nosubs_zoom.mp4 es BYTE-IGUAL al de zoom_tramos de antes (`_viejos/zoom_tramos.antes-xc-1711.py`):
   sintético (progresivo in + out encadenados, seco, mantener, encuadres.json) y un zooms.json REAL
   (FOUNDER-H60-RENOVADA-7 ad4, su video recortado a 7 s en %TEMP%; sólo se LEE la pieza).
3. cara_traza: suavizado puro (mediana + EMA ida y vuelta, por segmento) y YuNet sobre 3 s de un a-roll real de Mentra (H75 ad3).
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
ZT = REPO / "scripts" / "componer" / "zoom_tramos.py"
VIEJO = REPO / "scripts" / "componer" / "_viejos" / "zoom_tramos.antes-xc-1711.py"
DL = Path.home() / "Downloads"
REAL_ZOOM = DL / "FOUNDER" / "FOUNDER-H60-RENOVADA-7" / "ad4" / "edit"
REAL_CARA = DL / "H75" / "ad3" / "edit" / "av_nosubs_prebroll.mp4"   # a-roll Mentra sin b-roll (sólo se LEE)
PY = sys.executable
W, H, FPS, LADO = 1080, 1920, 30, 160
ANCLA = (0.52, 0.34)
REALES = "--sin-reales" not in sys.argv
FALLAS = []


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + (f"  ({info})" if info else ""))
    if not ok:
        FALLAS.append(nombre)


def correr_zt(script, edit, *extra):
    """zoom_tramos (nuevo o el de _viejos/, cuyo sys.path a ../verificar no existe → se lo da runpy) sobre `edit`."""
    argv = [str(script), str(edit), str(edit / "zooms.json"), *extra]
    code = (f"import runpy, sys; sys.path.insert(0, {str(REPO / 'scripts' / 'verificar')!r}); sys.argv = {argv!r}; "
            f"runpy.run_path({str(script)!r}, run_name='__main__')")
    return subprocess.run([PY, "-P", "-c", code], capture_output=True, text=True, encoding="utf-8", errors="replace")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest() if Path(p).exists() else None


def cuadrado(video):
    """[(cx, cy, ancho_px)] por cuadro (cx, cy normalizados) del cuadrado blanco (luma > 150); None si no está."""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    out = []
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H:
            break
        m = np.frombuffer(b, np.uint8).reshape(H, W) > 150
        cx, cy = np.nonzero(m.any(0))[0], np.nonzero(m.any(1))[0]
        out.append(None if not len(cx) else ((cx[0] + cx[-1] + 1) / 2 / W, (cy[0] + cy[-1] + 1) / 2 / H, cx[-1] - cx[0] + 1))
    p.stdout.close(); p.wait()
    return out


def edit_sintetico(tmp, nombre, src):
    e = tmp / nombre / "edit"
    e.mkdir(parents=True)
    shutil.copy2(src, e / "av_nosubs.mp4")
    return e


tmp = Path(tempfile.mkdtemp(prefix="test_zoom_seguir_"))
try:
    # ── clip sintético (6 s, 30 fps, con audio como el a-roll) ─────────────────────────────────────────────────────────────
    SRC = tmp / "src.mp4"
    xs, ys = "555+70*sin(2*PI*t/4)-80", "690+60*sin(2*PI*t/3)-80"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x303030:s={W}x{H}:r={FPS}:d=6",
                    "-f", "lavfi", "-i", f"color=c=white:s={LADO}x{LADO}:r={FPS}:d=6", "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-filter_complex", f"[0:v][1:v]overlay=x='{xs}':y='{ys}'[v]", "-map", "[v]",
                    "-map", "2:a", "-t", "6", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", str(SRC)],
                   check=True)
    VERDAD = cuadrado(SRC)
    NV = len(VERDAD)
    chk("clip sintético: 180 cuadros con el cuadrado", NV == 180 and all(VERDAD), NV)
    ccx = [v[0] for v in VERDAD]
    chk("SIN seguir (original): el centro oscila > 10 % del ancho", max(ccx) - min(ccx) > 0.10, f"{max(ccx) - min(ccx):.3f}")

    # ── GOLDEN sintético: sin "seguir" = byte-igual al viejo ──────────────────────────────────────────────────────────────
    ZG = [{"t0": 0.5, "t1": 2.0, "f": 1.1, "tipo": "progresivo"}, {"t0": 2.0, "t1": 3.0, "f": 1.1, "dir": "out", "tipo": "progresivo"},
          {"t0": 3.5, "t1": 4.5, "f": 1.08, "tipo": "seco"}, {"t0": 4.6, "t1": 5.0, "f": 1.06, "mantener": True, "t_fin": 5.8}]
    ENC = [{"t0": 1.0, "t1": 2.5, "escala": 1.2, "x": 540, "y": 900}]
    hs = []
    for nom, script in (("g_viejo", VIEJO), ("g_nuevo", ZT)):
        e = edit_sintetico(tmp, nom, SRC)
        (e / "zooms.json").write_text(json.dumps(ZG), encoding="utf-8")
        (e / "encuadres.json").write_text(json.dumps(ENC), encoding="utf-8")
        r = correr_zt(script, e)
        hs.append(sha(e / "av_nosubs_zoom.mp4"))
        if r.returncode:
            print(r.stdout[-800:], r.stderr[-800:])
    chk("GOLDEN sintético (progresivo in+out, seco, mantener, encuadre): byte-igual al viejo", hs[0] and hs[0] == hs[1],
        f"{hs[0] and hs[0][:12]} vs {hs[1] and hs[1][:12]}")
    gz = cuadrado(tmp / "g_nuevo" / "edit" / "av_nosubs_zoom.mp4")
    gx = [v[0] for v in gz[15:165] if v]
    chk("SIN seguir (zoom progresivo/seco de hoy): el centro sigue oscilando > 10 %", max(gx) - min(gx) > 0.10,
        f"{max(gx) - min(gx):.3f}")

    # ── SEGUIR ────────────────────────────────────────────────────────────────────────────────────────────────────────
    e = edit_sintetico(tmp, "seguir", SRC)
    WORDS = [{"take": i // 10, "text": f"pal{i}", "s": round(0.2 * i, 3), "e": round(0.2 * i + 0.18, 3)} for i in range(30)]
    for i, txt in ((8, "nunca"), (9, "más."), (12, "Mentra,"), (17, "Mentra"), (20, "fin."), (29, "chau.")):
        WORDS[i]["text"] = txt
    tl = {"out_end": 6.0, "words": WORDS, "takes": [{"i": i, "m": f"t{i}", "out0": 2.0 * i, "out1": 2.0 * (i + 1), "frames": 60,
                                                  "removed": [], "cut0": 0.0, "ins": []} for i in range(3)]}
    (e / "timeline.json").write_text(json.dumps(tl), encoding="utf-8")
    try:
        sys.path.insert(0, str(REPO / "scripts" / "componer"))
        import cara_traza as CT  # noqa: E402
    except ImportError as ex:
        CT = None
        chk("cara_traza.py existe (scripts/componer)", False, ex)
    if CT is not None:
        rng = np.random.default_rng(29)
        mu = []
        for n in range(0, NV, 3):
            cx, cy, _ = VERDAD[n]
            mu.append([n, round(cx * W + rng.uniform(-2, 2), 1), round(cy * H + rng.uniform(-2, 2), 1), LADO])
        for n in (30, 33):                       # 2 huecos (sin cara)
            mu[n // 3][1:] = [None, None, None]
        mu[60 // 3][1] += 300                   # 1 falso (la mano de la ref 29): la mediana lo mata
        CT.guardar(e, e / "av_nosubs.mp4", 3, mu)
    # «Mentra» está 2 veces en el tramo (cuadros 71 y 101) → «Mentra#2» (como zoom_palabra). f de saltos_en = escala ABSOLUTA.
    SAL = [{"por": "nunca más", "f": 1.3, "dura": "efimero"}, {"por": "Mentra#2", "f": 1.25}]
    # como lo escribe zoom_palabra: t0/t1 ya resueltos + "por"/"dura" de su ancla → mandan t0/t1 (no se re-resuelve «pal3»)
    Z = {"t0": 0.5, "t1": 5.5, "f": 1.16, "tipo": "seguir", "ancla": list(ANCLA), "saltos_en": SAL, "por": "pal3", "dura": "frase",
         "_por": "zoom_palabra"}
    (e / "zooms.json").write_text(json.dumps([Z]), encoding="utf-8")
    r = correr_zt(ZT, e)
    print("   " + (r.stdout.strip().replace("\n", "\n   ") or "(sin salida)"))
    chk("zoom_tramos acepta tipo seguir con saltos_en (palabras)", r.returncode == 0, (r.stdout + r.stderr).strip()[-300:])
    if r.returncode == 0:
        M = cuadrado(e / "av_nosubs_zoom.mp4")
        n0, n1 = 15, 165
        dev = [max(abs(M[n][0] - ANCLA[0]), abs(M[n][1] - ANCLA[1])) for n in range(n0, n1)]
        chk("CON seguir: el centro queda a ±1,5 % del ancla en todo el tramo", max(dev) <= 0.015,
            f"máx {max(dev) * 100:.2f} % en el cuadro {n0 + int(np.argmax(dev))}")
        chk("fuera del tramo queda como el original", all(abs(M[n][0] - VERDAD[n][0]) < 0.003 for n in list(range(0, 14)) + list(range(166, NV))))

        def s_esp(n):    # «nunca más.» = cuadros 47-58 (ataque − 1 cuadro → fin de «más.») · «Mentra» = 101 → fin del tramo
            return 1.3 if 47 <= n < 59 else 1.25 if n >= 101 else 1.16
        es = [abs(M[n][2] / LADO / s_esp(n) - 1) for n in range(n0, n1)]
        chk("escala = f, y la de cada palabra de saltos_en mientras actúa (±2 %)", max(es) <= 0.02,
            f"máx {max(es) * 100:.2f} % en el cuadro {n0 + int(np.argmax(es))}")
        cambios = [n for n in range(n0 + 1, n1 + 1) if abs(M[n][2] / M[n - 1][2] - 1) > 0.01]
        chk("la escala cambia SÓLO en las palabras (y en t0/t1): nada por reloj", set(cambios) <= {15, 47, 59, 101, 165}, cambios)
        chk("los cortes del a-roll (2,0 y 4,0 s) NO cambian la escala", all(abs(M[c][2] / M[c - 1][2] - 1) <= 0.01 for c in (60, 120)),
            [round(M[c][2] / M[c - 1][2], 3) for c in (60, 120)])
        chk("sin deriva: la escala no crece con el tiempo", abs(M[46][2] / M[16][2] - 1) <= 0.01 and abs(M[164][2] / M[102][2] - 1) <= 0.01,
            (round(M[46][2] / M[16][2], 3), round(M[164][2] / M[102][2], 3)))
        chk("nunca < 1,0", min(M[n][2] / LADO for n in range(NV)) >= 0.99)
        chk("caché de la traza en edit/_cara_traza.json", (e / "_cara_traza.json").exists())
    # tramo ABIERTO y CERRADO por palabras: «nunca más» → hasta «Mentra» (t0/t1 los resuelve zoom_tramos contra timeline.json)
    Zp = {"tipo": "seguir", "f": 1.2, "por": "nunca más", "hasta": "Mentra#2", "ancla": list(ANCLA)}
    (e / "zooms.json").write_text(json.dumps([Zp]), encoding="utf-8")
    r = correr_zt(ZT, e)
    ok = r.returncode == 0
    if ok:
        M = cuadrado(e / "av_nosubs_zoom.mp4")
        fuera = [n for n in list(range(0, 47)) + list(range(108, NV)) if abs(M[n][2] / LADO - 1) > 0.02]
        dentro = [n for n in range(47, 107) if abs(M[n][2] / LADO / 1.2 - 1) > 0.02]
        ok = not fuera and not dentro
    chk("tramo por palabras: entra en «nunca más» (cuadro 47) y sale al terminar «Mentra» (107)", ok,
        (r.stdout + r.stderr).strip()[-300:] if r.returncode else f"fuera {fuera[:6]} dentro {dentro[:6]}")
    # palabra que arranca JUSTO en un corte (toma 1 = 2,0 s): entra en el corte, no 1 cuadro antes sobre la toma anterior
    Zc = {"tipo": "seguir", "f": 1.2, "por": "pal10", "hasta": "pal11", "ancla": list(ANCLA)}
    (e / "zooms.json").write_text(json.dumps([Zc]), encoding="utf-8")
    r = correr_zt(ZT, e)
    M = cuadrado(e / "av_nosubs_zoom.mp4") if r.returncode == 0 else None
    chk("palabra en un corte: entra EN el corte (cuadro 60), no en el 59", M is not None and abs(M[59][2] / LADO - 1) <= 0.02
        and abs(M[60][2] / LADO / 1.2 - 1) <= 0.02, (r.stdout + r.stderr).strip()[-200:] if M is None else (M[59][2], M[60][2]))
    # rechazos (no renderizan)
    for nom, z, txt in (("f 0,9 → rechazado (nunca < 1,0, aroll_escala)", dict(Z, f=0.9), "1,0"),
                        ("salto en palabra con f < 1,0 → rechazado", dict(Z, saltos_en=[{"por": "Mentra", "f": 0.9}]), "1,0"),
                        ("deriva (escala por reloj) → rechazada (regla 17-11)", dict(Z, deriva=0.035), "deriva"),
                        ("saltos en los cortes (no son palabras) → rechazados", dict(Z, saltos=[1, 1.44]), "saltos"),
                        ("palabra de saltos_en que no está en timeline.json → ERROR", dict(Z, saltos_en=[{"por": "pitido", "f": 1.2}]),
                         "no está"),
                        ("palabra repetida en el tramo sin #n → ERROR", dict(Z, saltos_en=[{"por": "Mentra", "f": 1.2}]), "veces"),
                        ("#n mayor que las veces que está → ERROR", dict(Z, saltos_en=[{"por": "Mentra#3", "f": 1.2}]), "#3"),
                        ("techo default 1,3 (gotero en cuadro): salto f 1,35 → rechazado (1,3 pasa: el caso de arriba)", dict(Z, saltos_en=[{"por": "Mentra", "f": 1.35}]),
                         "techo")):
        (e / "zooms.json").write_text(json.dumps([z]), encoding="utf-8")
        r = correr_zt(ZT, e)
        chk(nom, r.returncode != 0 and txt in (r.stdout + r.stderr) and "seguir" in (r.stdout + r.stderr), (r.stdout + r.stderr).strip()[-200:])
    (e / "compose.json").write_text(json.dumps({"inserts": [{"t0": 1.0, "t1": 2.0, "zona": [0, 0, 1080, 1920]}]}), encoding="utf-8")
    (e / "zooms.json").write_text(json.dumps([Z]), encoding="utf-8")
    r = correr_zt(ZT, e)
    chk("seguir sobre b-roll → rechazado", r.returncode != 0 and "NO es a-roll solo" in (r.stdout + r.stderr))

    # ── cara_traza: suavizado puro ─────────────────────────────────────────────────────────────────────────────────────
    if CT is not None:
        ns = np.arange(0, 90, 3)
        v = 500 + 40 * np.sin(2 * np.pi * ns / 120.0)
        vr = v.copy(); vr[10] += 250; vr[[4, 5]] = np.nan
        s = CT.suavizar(ns, vr)
        chk("suavizar: mata el falso, rellena huecos, sin retraso (≤ 3 px)", s is not None and np.nanmax(np.abs(s - v)) <= 3,
            None if s is None else f"{np.nanmax(np.abs(s - v)):.2f}")
        chk("suavizar: segmento sin cara → None", CT.suavizar(ns, np.full(len(ns), np.nan)) is None)

    # ── GOLDEN REAL + cara real ───────────────────────────────────────────────────────────────────────────────────────
    if REALES and (REAL_ZOOM / "zooms.json").exists() and (REAL_ZOOM / "av_nosubs_sin_zoom.mp4").exists():
        hs = []
        for nom, script in (("r_viejo", VIEJO), ("r_nuevo", ZT)):
            er = tmp / nom / "edit"; er.mkdir(parents=True)
            for f in ("zooms.json", "timeline.json"):
                shutil.copy2(REAL_ZOOM / f, er / f)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(REAL_ZOOM / "av_nosubs_sin_zoom.mp4"), "-t", "7", "-c", "copy",
                            str(er / "av_nosubs_sin_zoom.mp4")], check=True)
            shutil.copy2(er / "av_nosubs_sin_zoom.mp4", er / "av_nosubs.mp4")
            r = correr_zt(script, er)
            hs.append(sha(er / "av_nosubs_zoom.mp4"))
            if r.returncode:
                print(r.stdout[-800:], r.stderr[-800:])
        chk("GOLDEN real (H60-RENOVADA-7 ad4: progresivo in+out + seco): byte-igual al viejo", hs[0] and hs[0] == hs[1],
            f"{hs[0] and hs[0][:12]} vs {hs[1] and hs[1][:12]}")
    else:
        print("SKIP golden real")
    if REALES and CT is not None and REAL_CARA.exists():
        corto = tmp / "cara_real.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(REAL_CARA), "-t", "3", "-an", "-c:v", "libx264", "-crf", "18",
                        str(corto)], check=True)
        mu = CT.medir(corto, 3)
        con = [m for m in mu if m[1] is not None]
        try:
            json.dumps(mu); ok_json = True
        except TypeError as ex:
            ok_json = ex
        chk("medir → muestras guardables en la caché JSON (no float32 de numpy)", ok_json is True, ok_json)
        chk("YuNet (zonas.caras_grandes) ve la cara en ≥ 80 % de las muestras de un a-roll real de Mentra",
            len(mu) >= 25 and len(con) >= 0.8 * len(mu), f"{len(con)}/{len(mu)}")
        chk("la cara real cae en el cuadro (x 15-85 %, y 10-70 %)", all(0.15 * W < m[1] < 0.85 * W and 0.10 * H < m[2] < 0.70 * H for m in con))
    else:
        print("SKIP cara real")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{'VERDE' if not FALLAS else 'ROJO'}: {len(FALLAS)} falla(s)" + ("" if not FALLAS else " — " + " · ".join(FALLAS)))
sys.exit(1 if FALLAS else 0)
