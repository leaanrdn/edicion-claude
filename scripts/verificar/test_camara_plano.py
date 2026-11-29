# -*- coding: utf-8 -*-
"""test_camara_plano.py — camara_plano.py (movimiento de cámara por plano, 29-11) contra clips SINTÉTICOS con el
movimiento conocido, + `shot_analysis.camera_movement` (skill analizar-anuncio) que ahora llama al mismo módulo.
Casos: paneo der/izq · tilt abajo · push in · pull back · handheld (jitter + deriva al azar) · estática con un bloque
que cruza el centro (la «persona que gesticula» NO es cámara) · estática quieta · placa lisa (seguro false) · paneo
con temblor (sigue paneo) · por_planos: pip no se mide + caché.
Antes del 29-11 `shot_analysis.camera_movement` daba «estatica» al handheld (el promedio cancela el temblor) y movía
la cámara con el bloque: FALLA; con el módulo, PASA.
Uso: python -P scripts/verificar/test_camara_plano.py  (exit 0 = pasa)"""
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
import camara_plano as CP  # noqa: E402

W, H, FPS, N = 540, 960, 30, 90
GRANDE = (1500, 2400)          # textura de la que se recorta la «cámara»


def textura(seed, w, h):
    r = np.random.default_rng(seed)
    base = cv2.resize(r.integers(0, 255, (h // 30, w // 30, 3), dtype=np.uint8), (w, h), interpolation=cv2.INTER_CUBIC)
    fino = cv2.resize(r.integers(0, 255, (h // 8, w // 8, 3), dtype=np.uint8), (w, h), interpolation=cv2.INTER_LINEAR)
    img = cv2.addWeighted(base, 0.7, fino, 0.3, 0)
    for _ in range(120):
        cv2.circle(img, (int(r.integers(0, w)), int(r.integers(0, h))), int(r.integers(10, 60)),
                   [int(x) for x in r.integers(0, 255, 3)], -1)
    return img


FONDO = textura(1, *GRANDE)


def ventana(x, y, s=1.0):
    """La cámara mira la ventana W×H con esquina (x, y) de FONDO, con zoom s alrededor de su centro."""
    cx, cy = x + W / 2, y + H / 2
    M = np.array([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]], np.float32)
    return cv2.warpAffine(FONDO, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def escribir(frames, ruta):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r",
                          str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(ruta)],
                         stdin=subprocess.PIPE, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    p.wait()


fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, "" if ok else d)
    if not ok:
        fallas.append(n)


tmp = Path(tempfile.mkdtemp(prefix="camara_plano_"))
X0, Y0 = 400, 600
rng = np.random.default_rng(3)
# handheld: deriva lenta (random walk suavizado) + temblor por cuadro, amplitud de cámara en mano real (±1-2 % del ancho)
paso = rng.normal(0, 1.2, (N, 2))
deriva = np.cumsum(cv2.GaussianBlur(rng.normal(0, 1.0, (N, 2)), (1, 9), 3), axis=0)
jit = deriva + paso
casos = {
    "paneo_der": [ventana(X0 + 3.0 * i, Y0) for i in range(N)],            # la cámara va a la derecha
    "paneo_izq": [ventana(X0 + 270 - 3.0 * i, Y0) for i in range(N)],
    "tilt_abajo": [ventana(X0, Y0 + 3.0 * i) for i in range(N)],
    "push_in": [ventana(X0, Y0, 1 + 0.15 * i / (N - 1)) for i in range(N)],
    "pull_back": [ventana(X0, Y0, 1.15 - 0.15 * i / (N - 1)) for i in range(N)],
    "handheld": [ventana(X0 + jit[i, 0], Y0 + jit[i, 1]) for i in range(N)],
    "paneo_temblor": [ventana(X0 + 3.0 * i + paso[i, 0], Y0 + paso[i, 1]) for i in range(N)],
    "quieta": [ventana(X0, Y0) for _ in range(N)],
}
bloque = textura(9, 200, 260)
quieto_bloque = []
for i in range(N):   # fondo quieto + un bloque texturado que va y viene por el centro (≈ persona que gesticula)
    f = ventana(X0, Y0).copy()
    bx = int(170 + 90 * np.sin(i / 6)); by = int(350 + 40 * np.cos(i / 9))
    f[by:by + 260, bx:bx + 200] = bloque
    quieto_bloque.append(f)
casos["estatica_bloque"] = quieto_bloque
# 29-11 (O03 p2): 3 tomas DISTINTAS pegadas dentro de un mismo «plano» (limites_plano no vio los cortes) → corte interno
tomas = [cv2.resize(textura(s, 800, 1400), (W, H)) for s in (21, 22, 23)]
casos["tres_tomas"] = [cv2.warpAffine(tomas[i // 30], np.float32([[1, 0, 0], [0, 1, -2.0 * (i % 30)]]), (W, H),
                                      borderMode=cv2.BORDER_REFLECT) for i in range(N)]
casos["placa_lisa"] = [np.full((H, W, 3), 128, np.uint8) for _ in range(N)]

esperado = {"paneo_der": "paneo_der", "paneo_izq": "paneo_izq", "tilt_abajo": "tilt_abajo", "push_in": "push_in",
            "pull_back": "pull_back", "handheld": "handheld", "paneo_temblor": "paneo_der", "quieta": "estatica",
            "estatica_bloque": "estatica"}
rutas = {}
for k, fr in casos.items():
    rutas[k] = tmp / f"{k}.mp4"
    escribir(fr, rutas[k])

res = {}
for k, ruta in rutas.items():
    res[k] = CP.medir(ruta, 0, N / FPS, persona=False)
    print(f"   {k:16s} -> {res[k]['tipo']:12s} seguro={res[k]['seguro']} {res[k].get('mov')}")
for k, tipo in esperado.items():
    chk(f"{k}: tipo {tipo} y seguro", res[k]["tipo"] == tipo and res[k]["seguro"], str(res[k]))
chk("paneo_der: x ≈ -0,49 del ancho (±10 %)", abs(res["paneo_der"]["mov"]["x"] + 3.0 * (N - 7) / W) < 0.05,
    str(res["paneo_der"]["mov"]))
chk("push_in: zoom ≈ 1,14 (±0,02)", abs(res["push_in"]["mov"]["zoom"] - 1.14) < 0.02, str(res["push_in"]["mov"]))
chk("paneo_temblor: marca temblor", res["paneo_temblor"].get("temblor") is True, str(res["paneo_temblor"]))
chk("placa lisa: seguro false (no se puede medir)", res["placa_lisa"]["seguro"] is False, str(res["placa_lisa"]))
chk("estatica → veo «Locked-off tripod shot.»", res["quieta"].get("veo") == "Locked-off tripod shot.", str(res["quieta"]))
chk("paneo_izq → veo «Pan left.»", res["paneo_izq"].get("veo") == "Pan left.", str(res["paneo_izq"]))
chk("handheld → veo «Handheld shot.»", res["handheld"].get("veo") == "Handheld shot.", str(res["handheld"]))
chk("placa lisa → sin veo", "veo" not in res["placa_lisa"], str(res["placa_lisa"]))
ci = res["tres_tomas"].get("corte_interno") or []
chk("tres tomas pegadas: corte_interno en ≈1,0 y ≈2,0 s (±0,1)",
    len(ci) == 2 and abs(ci[0] - 1.0) <= 0.1 and abs(ci[1] - 2.0) <= 0.1, str(res["tres_tomas"]))
chk("tres tomas pegadas: seguro false y sin veo", res["tres_tomas"]["seguro"] is False and "veo" not in res["tres_tomas"],
    str(res["tres_tomas"]))
chk("los 9 de una sola toma: sin corte_interno", not any(res[k].get("corte_interno") for k in esperado),
    str({k: res[k].get("corte_interno") for k in esperado}))

# por_planos: un video con 3 planos (quieta | paneo der | pip) + caché
largo = tmp / "largo.mp4"
escribir(casos["quieta"] + casos["paneo_der"] + casos["handheld"], largo)
planos = [{"t0": 0.0, "t1": 3.0, "composicion": "full"}, {"t0": 3.0, "t1": 6.0, "composicion": "full"},
          {"t0": 6.0, "t1": 9.0, "composicion": "pip"}]
work = tmp / "work"
r1 = CP.por_planos(largo, planos, work, persona=False)
chk("por_planos: quieta / paneo_der", [r1[0]["tipo"], r1[1]["tipo"]] == ["estatica", "paneo_der"], str(r1))
chk("por_planos: pip → seguro false, sin veo", r1[2]["seguro"] is False and "veo" not in r1[2], str(r1[2]))
chk("por_planos: escribe camara.json", (work / "camara.json").exists())
r2 = CP.por_planos(Path("no-existe.mp4"), planos, work)   # todo desde la caché: no decodifica
chk("por_planos: 2.ª vez sale de la caché", r2 == r1, str(r2))

# shot_analysis.camera_movement (skill analizar-anuncio): antes promediaba el flujo de 6 cuadros salteados
SA = Path.home() / ".claude" / "skills" / "analizar-anuncio" / "scripts" / "shot_analysis.py"
if SA.exists():
    spec = importlib.util.spec_from_file_location("shot_analysis", SA)
    sa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sa)
    for k, sub in (("handheld", "handheld"), ("estatica_bloque", "estatica"), ("paneo_izq", "paneo izquierda"),
                   ("push_in", "push-in")):
        m = sa.camera_movement(rutas[k], 0, N / FPS, W, H)
        chk(f"shot_analysis.camera_movement {k} → «{sub}»", sub in m["type"], str(m))
else:
    print("(sin skill analizar-anuncio: no se prueba shot_analysis)")

print(f"\n{'OK' if not fallas else 'FALLAN: ' + ', '.join(fallas)}")
sys.exit(1 if fallas else 0)
