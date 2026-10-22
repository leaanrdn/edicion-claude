import sys, json, glob, time, os
sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\verificar")
import leer_frames as L
S = os.path.dirname(os.path.abspath(__file__))
Q = ("La persona sostiene un frasco/gotero pequeno (producto). Dame la caja AJUSTADA del frasco con su tapa/gotero "
     "(sin la mano ni los dedos) como box_2d [ymin,xmin,ymax,xmax] en escala 0-1000 sobre la imagen completa. "
     "Si el frasco no se ve o esta cortado por el borde, decilo. Responde SOLO JSON: "
     '{"visible": true/false, "box_2d": [ymin,xmin,ymax,xmax], "nota": "..."}')
mod = sys.argv[1] if len(sys.argv) > 1 else "gemini-flash-latest"
out = {}
D = sys.argv[2] if len(sys.argv) > 2 else "vf"
for img in sorted(glob.glob(S + "\\" + D + r"\f*.jpg")):
    t = time.time()
    for ki in range(5):
        try:
            cli = L._cliente(ki)
            r = L.leer(cli, img, mod, Q)
            out[os.path.basename(img)] = r
            print(os.path.basename(img), round(time.time() - t, 1), json.dumps(r, ensure_ascii=False)[:300], flush=True)
            break
        except Exception as e:
            print("  clave", ki, type(e).__name__, str(e)[:120], flush=True)
json.dump(out, open(S + "\\gemini_boxes_" + D + ".json", "w"), ensure_ascii=False, indent=1)
