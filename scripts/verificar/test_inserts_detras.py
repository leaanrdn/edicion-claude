# -*- coding: utf-8 -*-
"""test_inserts_detras.py — 30-10 (pedido de Leandro: 2 inserts de VIDEO detrás de la cabeza, a-roll full). Casos SINTÉTICOS
1080x1920 a 10 fps (persona = rectángulo o cabeza+cuello+hombros en un alfa propio, clip rojo), todo en una carpeta temporal:
(1) utilidades de `inserts_detras.py`: máscara redondeada, cobertura, alto por aspecto, tramo en cuadros, validar, `_off`
(2) `componer`: cuadros EXACTOS, clip visible al costado, la persona ENCIMA (interior = base), fuera del tramo intacto, re-correr
    NO apila (parte de la copia previa), base NUEVA tras un rebuild se re-copia, tramo que no es a-roll puro → rc 2, recuadro
    fuera del cuadro → rc 2
(3) gate `detras_visible.py`: OK con ~12 % tapado · TAPADO (60 %) · NO SE PERCIBE (0 %) · NO ESTÁ (un build lo pisó) · recorte
    de otro build · modo texto: OK / TEXTO ENCIMA / NO LLEGÓ · sin spec = «no aplica» · `rachas` · `zoom_en` = fórmula de
    zoom_tramos (progresivo, seco, cy)
(4) `sugerir`: los 2 lados, cobertura entre 3 % y 15 %, mismo y y ancho, sobre los hombros, y FUERA de la banda de un cartel.
Uso: python scripts/verificar/test_inserts_detras.py   (exit 0 = pasa; ~1 min)
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.stdout.reconfigure(encoding="utf-8")
import inserts_detras as I  # noqa: E402
import detras_visible as G  # noqa: E402

W, H, FPS, N = 1080, 1920, 10, 20          # 2 s
GRIS, PIEL, ROJO = 60, (180, 140, 120), (220, 30, 30)
PX0, PX1, PY0 = 400, 680, 500               # persona «rectángulo»: x 400-680, y 500-1920
TOOL = EDIC / "scripts" / "componer" / "inserts_detras.py"
GATE = EDIC / "scripts" / "verificar" / "detras_visible.py"
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def escribir(p, frames, pix="rgb24", w=W, h=H):
    p.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", pix, "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-crf", "8", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(p)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in frames:
        pr.stdin.write(np.ascontiguousarray(f).tobytes())
    pr.stdin.close()
    pr.wait()


def persona_rect():
    m = np.zeros((H, W), bool)
    m[PY0:, PX0:PX1] = True
    return m


def persona_cabeza():
    """cabeza (elipse 340x460 centrada en 540,700) + cuello (480-600, 900-1050) + hombros (200-880 desde 1050)."""
    yy, xx = np.mgrid[0:H, 0:W]
    m = ((xx - 540) / 170.0) ** 2 + ((yy - 700) / 230.0) ** 2 <= 1
    m[900:1050, 480:600] = True
    m[1050:, 200:880] = True
    return m


def base_rgb(m, gris=GRIS, extra=None):
    f = np.full((H, W, 3), gris, np.uint8)
    f[m] = PIEL
    if extra:
        y0, y1, x0, x1, c = extra
        f[y0:y1, x0:x1] = c
    return f


def edit_sintetico(d, m, base_extra=None):
    """edit/ con video_concat = av_nosubs = base, recorte (_compose: alfa + frente) y un clip rojo 200x250 de 1 s."""
    e = d / "edit"
    b = base_rgb(m)
    escribir(e / "video_concat.mp4", [b] * N)
    if base_extra is None:
        shutil.copy2(e / "video_concat.mp4", e / "av_nosubs.mp4")
    else:
        escribir(e / "av_nosubs.mp4", [base_rgb(m, extra=base_extra) if 5 <= k < 15 else b for k in range(N)])
    escribir(e / "_compose" / "video_concat_alfa.mp4", [m.astype(np.uint8) * 255] * N, pix="gray")   # más nuevo que el vc
    escribir(e / "_compose" / "video_concat_frente.mp4", [b] * N)
    escribir(d / "clip_rojo.mp4", [np.full((250, 200, 3), ROJO, np.uint8)] * FPS, w=200, h=250)
    return e


def spec(e, x, y=600, ancho=300, t0=0.5, t1=1.5, fuente=None):
    L = [{"fuente": str(fuente or (e.parent / "clip_rojo.mp4")), "in": 0.0, "t0": t0, "t1": t1, "x": x, "y": y,
          "ancho": ancho, "aspecto": "4:5", "radio": 22, "lado": "izq"}]
    (e / I.SPEC).write_text(json.dumps({"inserts": L}, indent=1), encoding="utf-8")
    return L


def run(script, *args):
    r = subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def cuadro(p, k):
    return next(I.leer(p, desde=k, n=1, fps=FPS)).astype(np.int16)


def media(f, y0, y1, x0, x1):
    return f[y0:y1, x0:x1].reshape(-1, 3).mean(0)


tmp = Path(tempfile.mkdtemp(prefix="test_inserts_detras_"))
try:
    # ── (1) utilidades ─────────────────────────────────────────────────────────────────────────────────────────────────
    m = I.mascara(300, 375, 22)
    chk("(1a) máscara: esquina 0, centro 1, borde recto 1", m[0, 0] < 0.01 and m[187, 150] == 1 and m[0, 150] == 1)
    chk("(1b) máscara radio 0 = todo 1", I.mascara(10, 12, 0).min() == 1)
    a = np.zeros((H, W), np.uint8)
    a[:, 250:] = 255
    chk("(1c) cobertura: la mitad derecha tapada = 50 %", abs(I.cobertura(a, 100, 100, 300, 375, np.ones((375, 300), np.float32)) - 0.5)
        < 1e-6)
    chk("(1d) alto por aspecto 4:5 / alto explícito", I.alto_de({"ancho": 300, "aspecto": "4:5"}) == 375
        and I.alto_de({"ancho": 300, "alto": 200}) == 200 and I.caja({"x": 1, "y": 2, "ancho": 300}) == (1, 2, 300, 375))
    chk("(1e) tramo en cuadros (redondea y recorta al total)", I.tramo_cuadros({"t0": 0.52, "t1": 9.0}, 10, 20) == (5, 20))
    clip = tmp / "c.mp4"
    clip.write_bytes(b"x")
    errs = I.validar([{"fuente": str(clip), "t0": 1, "t1": 2, "x": 900, "y": 10, "ancho": 300},
                      {"fuente": str(tmp / "no.mp4"), "t0": 2, "t1": 1, "x": 0, "y": 0, "ancho": 100},
                      {"t0": 1}])
    chk("(1f) validar: fuera del cuadro · t0>=t1 · fuente inexistente · faltan campos",
        any("fuera del cuadro" in x for x in errs) and any("t0 2 >= t1 1" in x for x in errs)
        and any("no existe la fuente" in x for x in errs) and any("faltan" in x for x in errs), " | ".join(errs))
    (tmp / "s.json").write_text(json.dumps({"inserts": [{"x": 1}, {"x": 2, "_off": True}]}), encoding="utf-8")
    chk("(1g) cargar_spec saltea `_off`", len(I.cargar_spec(tmp / "s.json")) == 1)
    chk("(1h) rachas", G.rachas([0, 1, 1, 0, 1, 1, 1]) == [(1, 3), (4, 7)] and G.rachas([]) == [])

    # ── (2) componer ───────────────────────────────────────────────────────────────────────────────────────────────────
    A = tmp / "A"
    eA = edit_sintetico(A, persona_rect())
    spec(eA, x=136)                                   # 136 + 300 = 436: la persona pisa 36 px = 12 % del ancho
    rc, out = run(TOOL, eA)
    chk("(2a) compone rc 0", rc == 0, out[-600:])
    chk("(2b) cuadros EXACTOS de la base", I.cuadros(eA / "av_nosubs.mp4") == N)
    chk("(2c) copia previa + sello", (eA / I.PRE).exists() and (eA / I.SELLO).exists())
    f10, f2 = cuadro(eA / "av_nosubs.mp4", 10), cuadro(eA / "av_nosubs.mp4", 2)
    vis = media(f10, 620, 950, 150, 385)
    chk("(2d) en el tramo, el clip se ve al costado (rojo)", vis[0] > 170 and vis[1] < 80, str(vis.round()))
    per = media(f10, 620, 950, 406, 430)
    chk("(2e) la persona queda ENCIMA del insert (interior = base)", np.abs(per - PIEL).max() < 12, str(per.round()))
    fuera = media(f2, 620, 950, 150, 385)
    chk("(2f) fuera del tramo el recuadro está intacto", np.abs(fuera - GRIS).max() < 4, str(fuera.round()))
    rc, out = run(GATE, eA, "--modo", "visible")
    chk("(3a) gate visible: ~12 % tapado → OK", rc == 0 and "OK detras_visible" in out, out[-500:])
    rc, out = run(GATE, eA, "--modo", "texto")
    chk("(3b) gate texto sin final_txt → OK (lo mide la etapa texto)", rc == 0, out[-400:])
    shutil.copy2(eA / "av_nosubs.mp4", eA / "final_txt.mp4")
    rc, out = run(GATE, eA, "--modo", "texto")
    chk("(3c) final_txt = av_nosubs → OK", rc == 0, out[-400:])
    F = [cuadro(eA / "av_nosubs.mp4", k).astype(np.uint8) for k in range(N)]
    for k in range(5, 15):
        F[k] = F[k].copy()
        F[k][700:760, 180:380] = 255                  # un «sub» blanco encima del insert
    escribir(eA / "final_txt.mp4", F)
    rc, out = run(GATE, eA, "--modo", "texto")
    chk("(3d) sub encima del insert → TEXTO ENCIMA", rc == 1 and "TEXTO ENCIMA" in out, out[-400:])
    shutil.copy2(eA / I.PRE, eA / "final_txt.mp4")
    rc, out = run(GATE, eA, "--modo", "texto")
    chk("(3e) final_txt sin los inserts → NO LLEGÓ", rc == 1 and "NO LLEGÓ" in out, out[-400:])
    (eA / "final_txt.mp4").unlink()
    # re-correr con OTRO recuadro: si apilara, el rojo viejo seguiría ahí
    spec(eA, x=136, y=1100)
    rc, out = run(TOOL, eA)
    f10 = cuadro(eA / "av_nosubs.mp4", 10)
    viejo, nuevo = media(f10, 620, 950, 150, 385), media(f10, 1120, 1450, 150, 385)
    chk("(2g) re-correr NO apila (parte de la copia previa)", rc == 0 and np.abs(viejo - GRIS).max() < 4 and nuevo[0] > 170,
        f"rc {rc} viejo {viejo.round()} nuevo {nuevo.round()}")
    # rebuild: el objetivo cambia (fondo 66) → base NUEVA, se re-copia
    escribir(eA / "av_nosubs.mp4", [base_rgb(persona_rect(), gris=66)] * N)
    rc, out = run(TOOL, eA)
    f2 = cuadro(eA / "av_nosubs.mp4", 2)
    chk("(2h) objetivo cambiado (rebuild) → base NUEVA re-copiada", rc == 0 and "base NUEVA" in out
        and abs(media(f2, 620, 950, 700, 1000)[1] - 66) < 4, out[-500:])
    # el build lo pisó: av_nosubs = la copia previa → NO ESTÁ
    shutil.copy2(eA / I.PRE, eA / "av_nosubs.mp4")
    rc, out = run(GATE, eA, "--modo", "visible")
    chk("(3f) un build pisó los inserts → NO ESTÁ", rc == 1 and "NO ESTÁ" in out, out[-400:])

    B = tmp / "B"
    eB = edit_sintetico(B, persona_rect())
    spec(eB, x=280)                                   # 280 + 300 = 580: la persona tapa 180 px = 60 %
    rc, out = run(TOOL, eB)
    rc2, out2 = run(GATE, eB, "--modo", "visible")
    chk("(3g) la persona tapa 60 % → TAPADO", rc == 0 and rc2 == 1 and "TAPADO" in out2, out2[-400:])
    spec(eB, x=60)                                    # 60 + 300 = 360 < 400: nada de la persona pisa el recuadro
    rc, out = run(TOOL, eB)
    rc2, out2 = run(GATE, eB, "--modo", "visible")
    chk("(3h) tapa 0 % → NO SE PERCIBE DETRÁS", rc == 0 and rc2 == 1 and "NO SE PERCIBE" in out2, out2[-400:])
    escribir(eB / "_compose" / "video_concat_alfa.mp4", [persona_rect().astype(np.uint8) * 255] * (N - 1), pix="gray")
    rc2, out2 = run(GATE, eB, "--modo", "visible")
    chk("(3i) recorte con otros cuadros → rojo «OTRO build»", rc2 == 1 and "OTRO build" in out2, out2[-400:])
    (eB / I.SPEC).unlink()
    rc2, out2 = run(GATE, eB)
    chk("(3j) sin spec → OK «no aplica»", rc2 == 0 and "no aplica" in out2, out2[-300:])

    C = tmp / "C"                                     # b-roll AZUL debajo del recuadro en el tramo → no es a-roll puro
    eC = edit_sintetico(C, persona_rect(), base_extra=(600, 975, 136, 436, (30, 30, 200)))
    spec(eC, x=136)
    sello_antes = (eC / "av_nosubs.mp4").stat().st_mtime_ns
    rc, out = run(TOOL, eC)
    chk("(2i) tramo que no es a-roll puro → rc 2, objetivo intacto", rc == 2 and "A-ROLL" in out
        and (eC / "av_nosubs.mp4").stat().st_mtime_ns == sello_antes, out[-400:])
    spec(eC, x=900)
    rc, out = run(TOOL, eC)
    chk("(2j) recuadro fuera del cuadro → rc 2", rc == 2 and "fuera del cuadro" in out, out[-300:])

    # ── zoom_en = zoom_tramos ──────────────────────────────────────────────────────────────────────────────────────────
    (eA / "zooms.json").write_text(json.dumps([{"t0": 0.5, "t1": 1.5, "f": 1.2}]), encoding="utf-8")
    z0, z1 = G.zoom_en(eA, 15), G.zoom_en(eA, 44)
    chk("(3k) zoom progresivo: 1,00 al entrar · f en el último cuadro · ancla 1300",
        z0 and abs(z0[0] - 1) < 1e-9 and z1 and abs(z1[0] - 1.2) < 1e-9 and abs(z1[1] - 90) < 1e-6
        and abs(z1[2] - 1300 * (1 - 1 / 1.2)) < 1e-6, f"{z0} {z1}")
    (eA / "zooms.json").write_text(json.dumps([{"t0": 1.0, "t1": 1.2, "f": 1.15, "tipo": "seco"}]), encoding="utf-8")
    chk("(3l) zoom seco: adentro f, afuera None", G.zoom_en(eA, 31)[0] == 1.15 and G.zoom_en(eA, 40) is None)
    (eA / "zooms.json").write_text(json.dumps([{"t0": 0.5, "t1": 1.5, "f": 1.2, "cy": 1000}]), encoding="utf-8")
    chk("(3m) zoom con cy: y0 = cy − H/(2s)", abs(G.zoom_en(eA, 44)[2] - (1000 - 1920 / 2.4)) < 1e-6)

    # ── (4) sugerir ────────────────────────────────────────────────────────────────────────────────────────────────────
    D = tmp / "D"
    eD = edit_sintetico(D, persona_cabeza())
    S = I.sugerir(eD, 0.5, 1.5)
    L = S["inserts"]
    ok = len(L) == 2 and {i["lado"] for i in L} == {"izq", "der"}
    chk("(4a) sugiere los 2 lados con el mismo y y ancho", ok and L[0]["y"] == L[1]["y"] and L[0]["ancho"] == L[1]["ancho"], str(L))
    mk = persona_cabeza().astype(np.uint8) * 255
    cobs = []
    for i in L:
        x, y, w, h = I.caja(i)
        cobs.append(I.cobertura(mk, x, y, w, h, I.mascara(w, h, I.RADIO)))
    chk("(4b) cobertura de cada uno entre 3 % y 15 % (gate 2-20 %)", all(I.COB_MIN_SUG <= c <= I.COB_MAX_SUG for c in cobs), str(cobs))
    chk("(4c) los recuadros terminan sobre los hombros (y 1050)", all(i["y"] + I.alto_de(i) <= 1050 - I.GAP_HOMBRO for i in L))
    (eD / "final_txt.json").write_text(json.dumps({"texto": "CARTEL", "y": 400, "alto": 160, "desde": 0, "hasta": 2}),
                                       encoding="utf-8")
    S = I.sugerir(eD, 0.5, 1.5)
    y, h = S["inserts"][0]["y"], I.alto_de(S["inserts"][0])
    chk("(4d) con un cartel en y 400-560 el recuadro queda FUERA de su banda (+24 px)", y >= 560 + I.GAP_TEXTO or y + h <= 400 - I.GAP_TEXTO,
        f"y {y} h {h}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(S): ' + ', '.join(fallas)}")
sys.exit(1 if fallas else 0)
