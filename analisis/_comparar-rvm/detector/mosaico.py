"""A) MOSAICO: 1 cuadro cada PASO (15), recortado a la caja de la persona (union en las muestras + margen), casillas de NC por mosaico;
una pasada del detector de hoy (isnet+pose+acepta, con la placa tambien en mosaico) por mosaico; refinado por busqueda binaria con el
detector de hoy en el hueco anterior->casilla (entrada) y casilla->siguiente (salida).
uso: python mosaico.py [paso=15] [cols=4] [filas=3] [clips,coma]   -> imprime y guarda _cache/mosaico_<paso>_<cols>x<filas>.json"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
from scipy import ndimage

PASO = int(sys.argv[1]) if len(sys.argv) > 1 else 15
COLS = int(sys.argv[2]) if len(sys.argv) > 2 else 4
FILAS = int(sys.argv[3]) if len(sys.argv) > 3 else 3
SEL = sys.argv[4].split(",") if len(sys.argv) > 4 and sys.argv[4] != "-" else list(CLIPS)
LADO = int(sys.argv[5]) if len(sys.argv) > 5 else 0   # 0 = mosaico a escala nativa; N = lado largo del mosaico (isnet lo reduce a 1024 igual)
NC = COLS * FILAS
GUT = 24
MARG = 0.2


def ventana(al, idxs):
    ys, xs = np.nonzero(np.any([al[i] > 127 for i in idxs], axis=0))
    if len(ys) < 50:
        return 0, 0, PW, PH
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    mx, my = int((x1 - x0) * MARG), int((y1 - y0) * MARG)
    x0, y0, x1, y1 = max(0, x0 - mx), max(0, y0 - my), min(PW, x1 + mx), min(PH, y1 + my)
    return x0 // 2 * 2, y0 // 2 * 2, x1 // 2 * 2, y1 // 2 * 2


def armar(fr, al, fo, idxs, win):
    x0, y0, x1, y1 = win
    cw, ch = x1 - x0, y1 - y0
    Wm, Hm = COLS * cw + (COLS + 1) * GUT, FILAS * ch + (FILAS + 1) * GUT
    M = np.full((Hm, Wm, 3), 127, np.uint8)
    hM = np.zeros((Hm, Wm), bool)
    pM = np.zeros((Hm, Wm, 3), np.float32)
    oM = np.zeros((Hm, Wm), bool)
    celdas = []
    for j, i in enumerate(idxs):
        r, c = divmod(j, COLS)
        yy, xx = GUT + r * (ch + GUT), GUT + c * (cw + GUT)
        M[yy:yy + ch, xx:xx + cw] = fr[i][y0:y1, x0:x1]
        hM[yy:yy + ch, xx:xx + cw] = al[i][y0:y1, x0:x1] > 127
        if fo is not None:
            pM[yy:yy + ch, xx:xx + cw] = fo[0][y0:y1, x0:x1]
            oM[yy:yy + ch, xx:xx + cw] = fo[1][y0:y1, x0:x1]
        celdas.append((yy, xx))
    s = 1.0
    if LADO and max(Hm, Wm) > LADO:
        import cv2
        s = LADO / max(Hm, Wm)
        sz = (int(Wm * s), int(Hm * s))
        M = cv2.resize(M, sz, interpolation=cv2.INTER_AREA)
        hM = cv2.resize(hM.astype(np.uint8) * 255, sz, interpolation=cv2.INTER_AREA) > 127
        if fo is not None:
            pM = cv2.resize(pM, sz, interpolation=cv2.INTER_AREA)
            oM = cv2.resize(oM.astype(np.uint8) * 255, sz, interpolation=cv2.INTER_AREA) > 200
        celdas = [(int(a * s), int(b * s)) for a, b in celdas]
        cw, ch = int(cw * s), int(ch * s)
    return M, hM, ((pM, oM) if fo is not None else None), celdas, (cw, ch, s)


def detectar_mosaico(M, hM, fo2, celdas, cs):
    """Devuelve lista bool por casilla (objeto aceptado >= OBJ_NUEVO_PCT) y pct por casilla."""
    _, objs = mm.candidatos(M, False, hM)
    sv = ndimage.uniform_filter(M.astype(np.float32), size=(5, 5, 1)) if fo2 is not None else None
    cw, ch, esc = cs
    hay, pct = [False] * len(celdas), [0.0] * len(celdas)
    for o in objs:
        for j, (yy, xx) in enumerate(celdas):
            sub = o["m"][yy:yy + ch, xx:xx + cw]
            if sub.sum() < 100:
                continue
            m = np.zeros_like(o["m"]); m[yy:yy + ch, xx:xx + cw] = sub
            oj = dict(o, m=m, borde=False, contacto=0.0, pct=100 * sub.sum() / esc ** 2 / (PW * PH))
            if mm.acepta(oj, fo2, sv)[0] and oj["pct"] >= mm.OBJ_NUEVO_PCT:
                hay[j] = True
                pct[j] = max(pct[j], oj["pct"])
    return hay, pct


def refinar(fr, al, fo, a, b, buscar_entrada):
    """a<b, hay objeto en b (entrada) / en a (salida) y no en el otro: busqueda binaria con el detector de hoy. Devuelve (cuadro, llamadas)."""
    ll = 0
    lo, hi = a, b  # entrada: lo=sin objeto, hi=con objeto ; salida: lo=con objeto, hi=sin objeto
    while hi - lo > 1:
        mid = (lo + hi) // 2
        h, _, _ = detector_hoy(fr[mid], al[mid] > 127, fo)
        ll += 1
        if buscar_entrada:
            lo, hi = (lo, mid) if h else (mid, hi)
        else:
            lo, hi = (mid, hi) if h else (lo, mid)
    return (hi if buscar_entrada else lo), ll


def correr(k):
    fr, al, fo = frames(CLIPS[k][0]), rvm_alfa(k), fondo(k)
    n = len(fr)
    samp = list(range(0, n, PASO))
    t_tot = time.perf_counter()
    win = ventana(al, samp)
    flags, pcts, t_mos = {}, {}, []
    for a0 in range(0, len(samp), NC):
        idxs = samp[a0:a0 + NC]
        sync(); t = time.perf_counter()
        M, hM, fo2, celdas, cs = armar(fr, al, fo, idxs + [idxs[-1]] * (NC - len(idxs)), win)
        hay, pct = detectar_mosaico(M, hM, fo2, celdas, cs)
        sync(); t_mos.append(time.perf_counter() - t)
        for j, i in enumerate(idxs):
            flags[i], pcts[i] = hay[j], pct[j]
    pos = [i for i in samp if flags[i]]
    entrada = salida = None
    ll = 0
    if pos:
        i1, i2 = pos[0], pos[-1]
        # tramo = primer grupo de muestras con objeto (hueco <= 1 muestra sin objeto se une, como UNIR_S)
        run = [i1]
        for i in pos[1:]:
            if i - run[-1] <= 2 * PASO:
                run.append(i)
            else:
                break
        i1, i2 = run[0], run[-1]
        t = time.perf_counter()
        if i1 == 0:
            entrada = 0
        else:
            entrada, c = refinar(fr, al, fo, i1 - PASO, i1, True); ll += c
        j = samp.index(i2)
        if j == len(samp) - 1:
            salida = n - 1
        else:
            salida, c = refinar(fr, al, fo, i2, samp[j + 1], False); ll += c
        t_ref = time.perf_counter() - t
    else:
        t_ref = 0.0
    t_all = time.perf_counter() - t_tot
    r = dict(clip=k, n=n, muestras=len(samp), mosaicos=len(t_mos), ms_mosaico=1000 * float(np.mean(t_mos)), ll_refinado=ll, ms_refinado=1000 * t_ref,
             ms_total=1000 * t_all, ms_por_cuadro=1000 * t_all / n, flags=[i for i in samp if flags[i]], entrada=entrada, salida=salida, ventana=list(map(int, win)))
    print(f"{k:6s} n={n} ventana={win} mosaicos={len(t_mos)} ({r['ms_mosaico']:.0f} ms c/u) refinado {ll} llamadas {r['ms_refinado']:.0f} ms | total {r['ms_total']:.0f} ms = {r['ms_por_cuadro']:.1f} ms/cuadro | "
          f"muestras+ {r['flags']} -> entrada {entrada} salida {salida}", flush=True)
    return r


if __name__ == "__main__":
    # calentar isnet/pose para que el primer clip no pague la carga
    k0 = SEL[0]
    fr0, al0 = frames(CLIPS[k0][0])[:2], rvm_alfa(k0)[:2]
    mm.candidatos(fr0[0], False, al0[0] > 127)
    res = {k: correr(k) for k in SEL}
    json.dump(res, open(os.path.join(CACHE, f"mosaico_{PASO}_{COLS}x{FILAS}_L{LADO}.json"), "w"))
