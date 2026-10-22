"""B(1)/B(2): YOLO sobre cuadro completo o recorte de la persona. Guarda TODAS las detecciones (clases de interés) por cuadro.
uso: python yolo_coco.py <pesos.pt> <full|crop> <imgsz> [clases_texto,separadas,por,coma]   (texto = YOLO-World)
Salida: _cache/yolo_<variante>.pkl = {clip: {"ms": [...], "det": [ [ (cls, conf, x0,y0,x1,y1 en el cuadro 720x1280) ... ] por cuadro ]}}"""
import sys, os, pickle, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
from ultralytics import YOLO

pesos, modo, imgsz = sys.argv[1], sys.argv[2], int(sys.argv[3])
texto = sys.argv[4].split(",") if len(sys.argv) > 4 else None
m = YOLO(os.path.join(D, "pesos", pesos))
if texto:
    m.set_classes(texto)
    clases = None
else:
    clases = [39, 41, 67, 75, 45]  # bottle cup cell phone vase bowl
nombre = f"{pesos[:-3]}_{modo}{imgsz}" + ("_world" if texto else "")


def caja_persona(a, marg=0.25):
    ys, xs = np.nonzero(a > 127)
    if len(ys) < 50:
        return 0, 0, PW, PH
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    mx, my = int((x1 - x0) * marg), int((y1 - y0) * marg)
    return max(0, x0 - mx), max(0, y0 - my), min(PW, x1 + mx), min(PH, y1 + my)


res = {}
for k in CLIPS:
    fr, al = frames(CLIPS[k][0]), rvm_alfa(k)
    ms, det = [], []
    m.predict(np.ascontiguousarray(fr[0][..., ::-1]), imgsz=imgsz, verbose=False, half=True, device=0)  # calentar
    for n in range(len(fr)):
        sync(); t = time.perf_counter()
        if modo == "crop":
            x0, y0, x1, y1 = caja_persona(al[n])
            img = np.ascontiguousarray(fr[n][y0:y1, x0:x1, ::-1])
        else:
            x0 = y0 = 0
            img = np.ascontiguousarray(fr[n][..., ::-1])
        r = m.predict(img, imgsz=imgsz, conf=0.03, classes=clases, verbose=False, half=True, device=0)[0]
        sync(); ms.append(1000 * (time.perf_counter() - t))
        b = r.boxes
        det.append([(int(c), float(s), float(q[0] + x0), float(q[1] + y0), float(q[2] + x0), float(q[3] + y0))
                    for c, s, q in zip(b.cls.cpu().numpy(), b.conf.cpu().numpy(), b.xyxy.cpu().numpy())])
    res[k] = dict(ms=ms, det=det)
    print(nombre, k, "ms/cuadro", round(float(np.mean(ms)), 1), "cuadros con det", sum(1 for d in det if d), flush=True)
pickle.dump(res, open(os.path.join(CACHE, f"yolo_{nombre}.pkl"), "wb"))
