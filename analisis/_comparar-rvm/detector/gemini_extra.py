"""Verdad extra de Gemini (caja del frasco con gotero, NO microfono) en H4N y SUSC cada 15 cuadros. Salida _cache/gemini_extra.json"""
import sys, os, json, subprocess, time, threading
sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\verificar")
import leer_frames as L
D = os.path.dirname(os.path.abspath(__file__))
CR = os.path.dirname(D)
Q = ("Busca un FRASCO PEQUENO CON GOTERO (botellita con tapa de goma negra) en la imagen. Un microfono NO es un frasco. "
     "Dame su caja ajustada como box_2d [ymin,xmin,ymax,xmax] en escala 0-1000. Si no se ve, visible=false. Responde SOLO JSON: "
     '{"visible": true/false, "box_2d": [ymin,xmin,ymax,xmax], "nota": "..."}')
jobs = [("H4N", CR + r"\capas-H4-N\tramo.mp4", n) for n in range(0, 135, 15)] + [("SUSC", CR + r"\SUSC-F3\tramo.mp4", n) for n in range(0, 180, 20)]
SALIDA = "gemini_extra.json"
if len(sys.argv) > 1 and sys.argv[1] == "sinprod":  # 2.ª tanda: ¿los clips «sin producto» de verdad no lo tienen? cada 30 cuadros
    jobs = [("F4", CR + r"\capas-F4\tramo.mp4", n) for n in range(0, 180, 30)] + \
           [("LEJO", CR + r"\LEJO-F4\tramo.mp4", n) for n in range(0, 179, 30)] + \
           [("GOTAS", CR + r"\capas-GOTAS-F1\tramo.mp4", n) for n in range(0, 180, 30)]
    SALIDA = "gemini_extra2.json"
out, lock = {}, threading.Lock()
os.makedirs(D + r"\_cache\gx", exist_ok=True)


def uno(i, k, v, n):
    img = D + rf"\_cache\gx\{k}_{n:03d}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-vf", f"select=eq(n\\,{n}),scale=720:1280", "-frames:v", "1", img])
    for ki in range(5):
        try:
            r = L.leer(L._cliente((i + ki) % 5), img, "gemini-flash-latest", Q)
            with lock:
                out[f"{k}_{n:03d}"] = r
            print(k, n, json.dumps(r, ensure_ascii=False)[:160], flush=True)
            return
        except Exception as e:
            print("  err", k, n, type(e).__name__, str(e)[:80], flush=True)


ths = []
for i, (k, v, n) in enumerate(jobs):
    t = threading.Thread(target=uno, args=(i, k, v, n)); t.start(); ths.append(t)
    while sum(x.is_alive() for x in ths) >= 4:
        time.sleep(1)
for t in ths:
    t.join()
json.dump(out, open(D + "\\_cache\\" + SALIDA, "w"), ensure_ascii=False, indent=1)
