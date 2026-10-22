"""¿Sirve la CAJA del detector como arranque de SAM 2.1? H4-D: SAM desde una caja en el cuadro de entrada hallado (adelante hasta el fin del tramo + atras ATRAS),
tramo = [entrada-15, salida+21) como hace `tramos_con_objeto`. Mide frasco medio/peor con la verdad Gemini (_verdad/ev.py) y tiempo de SAM.
uso: python sam_caja.py <nombre> <cuadro_entrada> <cuadro_salida> <x0,y0,x1,y1>   (caja en 720x1280)
  o: python sam_caja.py yolo <variante.pkl sin 'yolo_'> <thr>      (arma entrada/salida/caja con la regla de yolo_tramo.py)"""
import sys, os, time, tempfile, shutil
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
sys.path.insert(0, CR + r"\_verdad")
import capa_objeto as co
from pathlib import Path


def seguir_desde_caja(video, ini, fin, k, caja, atras=co.ATRAS, max_lado=720):
    """T uint8 (fin-ini, ph, pw) 0/255 con el objeto seguido; prompt = caja (x0,y0,x1,y1 en pw x ph) en el cuadro absoluto k."""
    from scipy import ndimage
    W, H, _ = mm.probe(video)
    pw, ph = co.dims(W, H, max_lado)
    tmp = Path(tempfile.mkdtemp(prefix="sam_caja_"))
    try:
        n = co.cuadros_a_jpg(video, ini, fin, pw, ph, tmp)
        pred = co.predictor("cuda")
        T = np.zeros((n, ph, pw), bool)
        co.STATS.clear()
        sync(); t0 = time.perf_counter()
        with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
            st = pred.init_state(video_path=str(tmp), offload_video_to_cpu=True)
            pred.add_new_points_or_box(st, frame_idx=k - ini, obj_id=1, box=np.array(caja, np.float32))
            co._propagar(pred, st, k - ini, T, 1)
            if atras:
                co._propagar_atras(pred, st, k - ini, T, atras)
        for i in range(n):
            if T[i].any():
                T[i] = ndimage.binary_fill_holes(T[i])
        sync()
        return (T * 255).astype(np.uint8), time.perf_counter() - t0, n
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def evaluar_h4d(T, ini, nombre):
    import ev2
    ev2.INI = ini
    fil = ev2.evaluar(nombre, ev2.con_capa(T), ev2.V_)
    print("   por cuadro:", [(a, round(100 * b)) for a, b, c in fil])
    return fil


if __name__ == "__main__":
    nombre = sys.argv[1]
    ent, sal = int(sys.argv[2]), int(sys.argv[3])
    caja = [int(v) for v in sys.argv[4].split(",")]
    video = CLIPS["H4D"][0]
    ini, fin = max(0, ent - 15), min(180, sal + 6 + 15)
    T, seg, n = seguir_desde_caja(video, ini, fin, ent, caja)
    print(f"{nombre}: tramo {ini}-{fin} ({n} cuadros) · SAM desde caja {caja} en cuadro {ent}: {seg:.1f} s = {1000 * seg / n:.0f} ms/cuadro con objeto")
    np.save(os.path.join(CACHE, f"T_{nombre}.npy"), T)
    evaluar_h4d(T, ini, nombre)
