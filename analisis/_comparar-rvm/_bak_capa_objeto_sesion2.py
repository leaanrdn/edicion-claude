"""capa_objeto.py — CAPA OBJETO de «RVM con capas»: sigue el objeto en mano (frasco/gotero) con SAM 2.1 tiny.

Leandro 09-10 (opción C del plan `analisis/_comparar-rvm/_PLAN-RVM-RAPIDO-Y-CAPAS.md`): RVM solo recorta la
persona 50× más rápido que MatAnyone pero pierde el frasco (toma el centro oscuro como mano y deja un ANILLO). Alfa
final = persona (RVM) ∪ esta capa (sólo el objeto) + `binary_fill_holes`. Acá sólo se arma la capa objeto.

Corre en el venv `.venv-matanyone` (reusa el torch CUDA y el numpy del Python 3.12 del sistema; `sam2` se instaló con
`--no-deps`; pesos `sam2.1_hiera_tiny.pt` en `.venv-matanyone/modelos/`):
    .venv-matanyone/env/Scripts/python scripts/componer/capa_objeto.py <video> [--desde N] [--hasta M] [--max 720]
        [--out DIR] [--solo-detectar] [--sin-redetectar] [--cpu]

    --desde/--hasta  cuadros del tramo (hasta excluido; sin --hasta = hasta el final).
    --solo-detectar  no corre SAM: imprime cada 6 cuadros los objetos que aceptaría (`candidatos` + `acepta` de
                     matte_matanyone) → sirve para ubicar el cuadro donde el frasco ENTRA.
    --sin-redetectar sólo sigue el objeto del 1er cuadro (no suma los que entran después).
    --cpu            fuerza CPU (la GPU puede estar ocupada por llama-server).
Sale `<DIR>/<nombre>_objeto.mp4` (gris, 1 cuadro por cuadro del tramo, tamaño de proceso) y, por stdout, % de
cuadros con objeto.

Desde Python (lo usa `comparar_capas_objeto.py` y el futuro `--motor-objeto sam` de matte_matanyone):
    seguir_objeto(video, desde, hasta, mascara0, max_lado=720, fondo=None, redetectar=True) -> np.ndarray uint8 (n,h,w)
IMPORTA (no copia) `candidatos`, `acepta`, `persona_rvm`, `analizar`, `probe`, `OBJ_MIN_PCT`, `OBJ_NUEVO_PCT` de
`matte_matanyone.py`. El objeto que ENTRA a mitad del clip (GON H4-D): cada PASO_OBJ=6 cuadros se re-detecta y lo que
aparece fuera de lo ya seguido se suma como prompt nuevo y se vuelve a propagar desde ahí.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
if "--cpu" in sys.argv:  # ANTES de importar torch (después ultralytics se confunde con «Invalid device id»)
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import torch  # noqa: E402

import matte_matanyone as mm  # noqa: E402

RAIZ = mm.RAIZ
PESOS = mm.MODELOS / "sam2.1_hiera_tiny.pt"
CONFIG = "configs/sam2.1/sam2.1_hiera_t.yaml"
PASO_OBJ = 6              # cada cuántos cuadros se re-detectan objetos nuevos
MAX_SUMAS = 6             # tope de objetos nuevos sumados (cada uno re-propaga desde su cuadro)
SOLAPE_MAX = 0.35         # un candidato con más de esto ya cubierto por lo seguido NO es nuevo
PREDICTOR = []
STATS = {}                # de la última `seguir_objeto`: detectar_s, propagar_s, prompts, cuadros_propagados


def dims(W, H, max_lado):
    s = min(1.0, max_lado / min(W, H))
    return int(W * s) // 2 * 2, int(H * s) // 2 * 2


def predictor(dev):
    """SAM 2.1 tiny cargado UNA vez (Hydra se inicializa una sola vez, como `modelo_ma`)."""
    if not PREDICTOR:
        from sam2.build_sam import build_sam2_video_predictor
        PREDICTOR.append(build_sam2_video_predictor(CONFIG, str(PESOS), device=dev, apply_postprocessing=False))
    return PREDICTOR[0]


def objetos_aceptados(f, h, fondo=None):
    """Máscara (bool, tamaño de f) de los objetos pegados a la persona `h` que el recorte actual ACEPTARÍA en este
    cuadro (`candidatos` + `acepta` + OBJ_MIN_PCT, tal cual `analizar`)."""
    from scipy import ndimage
    _, objs = mm.candidatos(f, False, h)
    suave = ndimage.uniform_filter(f.astype(np.float32), size=(5, 5, 1))
    m = np.zeros(h.shape, bool)
    for o in objs:
        if mm.acepta(o, fondo, suave)[0] and o["pct"] >= mm.OBJ_MIN_PCT:
            m |= o["m"]
    return m


def unir_capas(alfa_rvm, objeto, cerca_px=12, hueco_chico=40):
    """Alfa final = persona (RVM, 0-255) ∪ capa objeto (0/255), tapando los HUECOS de la unión (el ANILLO del frasco).
    ⛔ NO `binary_fill_holes` a secas (GOTAS F1 09-10: RVM deja huecos encerrados de hasta 5,8 % del cuadro —aire entre
    el brazo y el torso, el vaso— y rellenarlos metía 5 % de fondo): se tapa sólo el hueco que TOCA la capa objeto
    (a `cerca_px`) o el que es chico (< `hueco_chico` px). Devuelve uint8 (n, h, w)."""
    from scipy import ndimage
    u = np.maximum(alfa_rvm, objeto)
    b = u > 127
    out = u.copy()
    for i in range(len(b)):
        hueco = ndimage.binary_fill_holes(b[i]) & ~b[i]
        if not hueco.any():
            continue
        lab, k = ndimage.label(hueco)
        cerca = ndimage.binary_dilation(objeto[i] > 127, iterations=cerca_px) if (objeto[i] > 127).any() else None
        area = np.bincount(lab.ravel(), minlength=k + 1)
        tapar = area <= hueco_chico
        if cerca is not None:
            tapar[np.unique(lab[hueco & cerca])] = True
        tapar[0] = False
        out[i][tapar[lab]] = 255
    return out


def cuadros_a_jpg(video, desde, hasta, pw, ph, carpeta):
    sel = f"select=gte(n\\,{desde})" if hasta is None else f"select=between(n\\,{desde}\\,{hasta - 1})"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vf", f"{sel},scale={pw}:{ph}:flags=area",
                    "-vsync", "0", "-q:v", "2", "-start_number", "0", str(Path(carpeta) / "%05d.jpg")], check=True)
    return len(list(Path(carpeta).glob("*.jpg")))


def detectar(video, desde, n, pw, ph, fondo=None):
    """{índice relativo: (cuadro, persona, objetos aceptados)} cada PASO_OBJ cuadros (RVM de corrido + isnet + pose)."""
    idx = list(range(0, n, PASO_OBJ))
    rv = mm.persona_rvm(video, desde, pw, ph, idx)
    return {i: (rv[i][0], rv[i][1], objetos_aceptados(rv[i][0], rv[i][1], fondo)) for i in sorted(rv)}


def _propagar(pred, st, desde_idx, T, ids):
    """Propaga hacia adelante desde `desde_idx` y deja en T[i] la unión de todos los objetos seguidos."""
    t0 = time.perf_counter()
    T[desde_idx:] = False
    for i, oids, lg in pred.propagate_in_video(st, start_frame_idx=desde_idx):
        m = (lg > 0).any(0)[0] if len(oids) else None
        if m is not None:
            T[i] = m.cpu().numpy()
        STATS["cuadros_propagados"] = STATS.get("cuadros_propagados", 0) + 1
    STATS["propagar_s"] = STATS.get("propagar_s", 0.0) + time.perf_counter() - t0
    STATS["prompts"] = ids


@torch.inference_mode()
def seguir_objeto(video, desde, hasta, mascara0, max_lado=720, fondo=None, redetectar=True, dev=None, det=None):
    """Máscara del objeto en mano por cuadro → np.ndarray uint8 (n, h, w) con 0/255, h×w = tamaño de proceso
    (lado corto = max_lado, como `geometria` de matte_matanyone).

    video      ruta del crudo/tramo.
    desde, hasta  cuadros [desde, hasta) del tramo (hasta=None → hasta el final). Cuadro 0 de la salida = `desde`.
    mascara0   máscara del objeto (SIN la persona) en el cuadro `desde`: bool/uint8 de cualquier tamaño (se escala
               por vecino más cercano) o None si el objeto todavía no está (entra después).
    fondo      placa de fondo de `matte_matanyone.analizar` (2º valor que devuelve) o None: afina `acepta`.
    redetectar cada 6 cuadros busca objetos nuevos y los suma como prompts (objeto que entra a mitad del clip).
    det        resultado de `detectar(...)` ya calculado (evita repetir RVM+isnet); se arma solo si falta.
    """
    from scipy import ndimage
    video = Path(video)
    W, H, _ = mm.probe(video)
    pw, ph = dims(W, H, max_lado)
    dev = dev or ("cuda" if torch.cuda.is_available() else "cpu")
    tmp = Path(tempfile.mkdtemp(prefix="capa_obj_"))
    try:
        n = cuadros_a_jpg(video, desde, hasta, pw, ph, tmp)
        pred = predictor(dev)
        T = np.zeros((n, ph, pw), bool)
        sumados = []  # (cuadro, máscara) de cada prompt
        if mascara0 is not None and np.asarray(mascara0).any():
            m0 = np.asarray(mascara0) > 0
            if m0.shape != (ph, pw):
                m0 = np.asarray(__import__("PIL.Image", fromlist=["Image"]).fromarray(m0.astype(np.uint8) * 255)
                                .resize((pw, ph))) > 127
            sumados.append((0, m0))
        STATS.clear()
        if redetectar and det is None:
            t0 = time.perf_counter()
            det = detectar(video, desde, n, pw, ph, fondo)
            STATS["detectar_s"] = time.perf_counter() - t0
        with torch.autocast("cuda", dtype=torch.bfloat16, enabled=(dev == "cuda")):
            st = pred.init_state(video_path=str(tmp), offload_video_to_cpu=True)
            oid = 0
            for k, m in sumados:
                oid += 1
                pred.add_new_mask(st, frame_idx=k, obj_id=oid, mask=torch.from_numpy(m))
            if sumados:
                _propagar(pred, st, 0, T, oid)
            if redetectar:
                for k in sorted(det):
                    if oid - len(sumados) >= MAX_SUMAS or k == 0 and sumados:
                        continue
                    c = det[k][2]
                    nuevo = c & ~ndimage.binary_dilation(T[k], iterations=6)
                    nuevo = ndimage.binary_opening(nuevo, iterations=2)
                    if c.sum() == 0 or nuevo.sum() < mm.OBJ_NUEVO_PCT / 100 * c.size:
                        continue
                    if (c & T[k]).sum() / max(c.sum(), 1) > 1 - SOLAPE_MAX and nuevo.sum() < 0.3 * c.sum():
                        continue
                    oid += 1
                    pred.add_new_mask(st, frame_idx=k, obj_id=oid, mask=torch.from_numpy(nuevo))
                    _propagar(pred, st, k, T, oid)
        # sin huecos (el anillo del frasco) cuadro a cuadro
        for i in range(n):
            if T[i].any():
                T[i] = ndimage.binary_fill_holes(T[i])
        return (T * 255).astype(np.uint8)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--desde", type=int, default=0)
    ap.add_argument("--hasta", type=int)
    ap.add_argument("--max", type=int, default=720)
    ap.add_argument("--out")
    ap.add_argument("--solo-detectar", action="store_true")
    ap.add_argument("--sin-redetectar", action="store_true")
    ap.add_argument("--cpu", action="store_true")
    a = ap.parse_args()
    src = Path(a.video).resolve()
    W, H, fps = mm.probe(src)
    pw, ph = dims(W, H, a.max)
    n = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                            "stream=nb_read_packets", "-of", "csv=p=0", str(src)], capture_output=True,
                           text=True).stdout.strip().rstrip(","))
    hasta = a.hasta or n
    t0 = time.perf_counter()
    # placa de fondo del análisis de matte_matanyone (sin ella `acepta` cae a la regla de la muñeca, que en un plano
    # cerrado no ve el brazo: GON H4-D daba 0 objetos)
    fondo = mm.analizar(src, a.desde, pw, ph, False)[1]
    if a.solo_detectar:
        det = detectar(src, a.desde, hasta - a.desde, pw, ph, fondo)
        for k in sorted(det):
            m = det[k][2]
            print(f"cuadro {a.desde + k} ({(a.desde + k) / eval(fps):.2f} s): objeto {100 * m.mean():.2f} % del cuadro")
        print(f"OK: detección {time.perf_counter() - t0:.1f} s")
        return 0
    det = detectar(src, a.desde, hasta - a.desde, pw, ph, fondo)
    m0 = det[0][2] if det[0][2].any() else None
    T = seguir_objeto(src, a.desde, hasta, m0, a.max, fondo, not a.sin_redetectar, det=det)
    out = Path(a.out) if a.out else src.parent
    out.mkdir(parents=True, exist_ok=True)
    dest = out / f"{src.stem}_objeto.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{pw}x{ph}",
                            "-r", fps, "-i", "-", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(dest)],
                           stdin=subprocess.PIPE)
    enc.communicate(T.tobytes())
    con = int((T.reshape(len(T), -1).any(1)).sum())
    print(f"OK: {len(T)} cuadros, objeto presente en {con} ({100 * con / max(len(T), 1):.0f} %), "
          f"{(time.perf_counter() - t0) / max(len(T), 1) * 1000:.0f} ms/cuadro → {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
