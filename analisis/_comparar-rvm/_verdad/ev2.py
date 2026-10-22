import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ev
from ev import V_, R, S, leer_cuadros, evaluar
sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\componer")
import capa_objeto as co
INI = 9
idx = sorted(n for n in V_ if V_[n] is not None)
allidx = sorted(V_)
rvm = leer_cuadros(R + r"\tramo_rvm_alfa.mp4", allidx, True)


def con_capa(T):
    def f(n):
        i = n - INI
        if n not in rvm:
            return None
        cap = T[i] if 0 <= i < len(T) else np.zeros((ev.PH, ev.PW), np.uint8)
        return co.unir_capas(rvm[n][None], cap[None])[0] > 127
    return f


def falsos(nombre, T):
    """cuadros sin frasco (Gemini): % del cuadro con capa de objeto (debería ser ~0)"""
    s = []
    for n in allidx:
        if V_[n] is None:
            i = n - INI
            s.append((n, round(float(((T[i] > 0).mean() * 100)), 2) if 0 <= i < len(T) else 0.0))
    print("   capa en cuadros SIN frasco (% cuadro):", s)


if __name__ == "__main__":
    print("verdad:", len(idx), "cuadros con frasco; sin frasco:", [n for n in allidx if V_[n] is None])
    for nom, f in (("VIEJO MatAnyone", R + r"\tramo_alfa.mp4"), ("RAPIDO previo (SAM2 sin atras)", R + r"\rapido\tramo_alfa.mp4")):
        evaluar(nom, ev.alfa_mp4(f), V_)
    for nom, fn in sys.argv[1:] and [a.split("=") for a in sys.argv[1:]] or []:
        T = np.load(fn if os.path.isabs(fn) else os.path.join(S, fn))
        fil = evaluar(nom, con_capa(T), V_)
        print("   por cuadro:", [(a, round(100 * b)) for a, b, c in fil])
        falsos(nom, T)
