# -*- coding: utf-8 -*-
"""¿SPLIT, INSERT (recuadro) o PANTALLA COMPLETA? — por GEOMETRÍA, sin modelo que opine.

    python scripts/verificar/caja_sobre_aroll.py <video> [--ref 6,7,8,25] [--planos <json>] [--hasta 68] [--fps 5]

`--ref` = segundos donde el que habla está A PANTALLA COMPLETA y sin nada encima (cámara fija).
Sin `--ref`, los cuadros limpios salen solos: los planos `quien=aroll` + `composicion=full` del JSON del
sistema (`--planos`, esquema de analisis/verdad-referencias/README.md); el plano a medir se compara contra
los K limpios más cercanos EN EL TIEMPO. Sin `--hasta` se mide el video entero.
Cada cuadro se compara contra esos de referencia: la zona que CAMBIA es lo superpuesto.
  FULL-aroll      nada encima
  CAJA x a-b y c-d  hay algo encima sólo en esa caja (% del ancho / % del alto):
                    todo el ancho + una franja = SPLIT (el a-roll sigue igual en la otra franja)
                    con márgenes a los costados = INSERT (recuadro)
                    una caja que CRECE de un tramo al siguiente = insert con APERTURA
  TODO-distinto   otro plano entero (b-roll full, o split con el a-roll REENCUADRADO)
Nació el 01-10 (R68-c1): tres lecturas de jj1 se contradecían (pantalla completa / recuadro /
pantalla dividida) y un modelo de visión sobre cuadros sueltos no las desempataba.
Sólo sirve con a-roll de cámara fija. Devuelve texto; no se miran frames.

Como biblioteca (lo usa scripts/analisis/paso_c.py): `decodificar`, `refs_limpios`, `caja_de_plano`,
`costura_de_plano`.
"""
import json
import subprocess
import sys

import numpy as np

W, H = 135, 240


def duracion(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        str(video)], capture_output=True, text=True)
    return float(r.stdout.strip())


def decodificar(video, fps=5, hasta=None, w=W, h=H):
    """Cuadros en gris (n, h, w) int16 a `fps`. Sin `hasta` = video entero."""
    cmd = ["ffmpeg", "-v", "error"] + (["-t", str(hasta)] if hasta else []) + [
        "-i", str(video), "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)


def refs_limpios(planos, fr, fps, t, k=3, min_dur=0.5):
    """K cuadros limpios del a-roll (quien=aroll, composicion=full) más cercanos en el tiempo a `t`.
    Devuelve lista de cuadros (vacía si el JSON no trae a-roll a pantalla completa)."""
    cand = [p for p in planos if p.get("quien") == "aroll" and p.get("composicion") == "full"
            and p["t1"] - p["t0"] >= min_dur]
    cand.sort(key=lambda p: min(abs(p["t0"] - t), abs(p["t1"] - t)))
    out = []
    for p in cand[:k]:
        # tres puntos del plano (20/50/80 %) para cubrir el movimiento natural de quien habla
        for u in (0.2, 0.5, 0.8):
            i = int((p["t0"] + u * (p["t1"] - p["t0"])) * fps)
            out.append(fr[min(len(fr) - 1, max(0, i))])
    return out


def mascara(f, refs, umbral=28):
    return np.min([np.abs(f - r) for r in refs], axis=0) > umbral


def caja_de_mascara(d, rel=None, minimo=0.12):
    """(x0,x1,y0,y1) en px + cobertura, o None si no hay caja. Por default filas/columnas con >45 % cambiado;
    con `rel` el umbral es relativo al máximo (rel x máx, piso `minimo`): para un insert cuya imagen se parece
    al fondo y sólo cambia 30-50 % de cada fila (jj1 3,9-5,2 s: cov 11 %)."""
    fil = d.mean(1)
    ry = np.where(fil > (0.45 if rel is None else max(minimo, rel * fil.max())))[0]
    if len(ry) < 6:
        return None
    y0, y1 = ry[0], ry[-1]
    col = d[y0:y1 + 1].mean(0)
    cx = np.where(col > (0.45 if rel is None else max(2 * minimo, rel * col.max())))[0]
    x0, x1 = (cx[0], cx[-1]) if len(cx) else (0, 0)
    return (x0, x1 + 1, y0, y1 + 1, d.mean())


def caja_de_plano(fr, fps, t0, t1, refs, umbral=28, margen=0.25):
    """Caja [x0,y0,x1,y1] en fracciones (esquema del README) de lo SUPERPUESTO en el plano, o None.
    Mediana de las máscaras de los cuadros del plano (se omite el primer `margen` del plano: la apertura del
    insert crece y su estado estable es el que cuenta)."""
    if not refs:
        return None
    a = int((t0 + margen * (t1 - t0)) * fps)
    b = max(a + 1, int(t1 * fps))
    idx = [i for i in range(a, min(b, len(fr)))]
    if not idx:
        return None
    masks = np.array([mascara(fr[i], refs, umbral) for i in idx])
    d = np.median(masks.astype(np.uint8), axis=0) > 0
    c = caja_de_mascara(d, rel=0.5)
    if c is None or c[4] > 0.8:
        return None
    x0, x1, y0, y1, _ = c
    return [round(float(x0) / fr.shape[2], 3), round(float(y0) / fr.shape[1], 3),
            round(float(x1) / fr.shape[2], 3), round(float(y1) / fr.shape[1], 3)]


def costura_de_plano(fr, fps, t0, t1, eje="h", rango=(0.3, 0.7), fuerza_min=3.0):
    """Costura de un split: fracción (y para `h`, x para `v`) de la línea que es borde duro en TODOS los
    cuadros del plano (el borde del contenido se mueve, la costura no: percentil 25 temporal del gradiente
    de la línea). Devuelve (fracción, fuerza) o (None, fuerza) si el pico no destaca (fuerza = pico / mediana)."""
    frac, fuerza, _ = costura_con_borde(fr, fps, t0, t1, eje, rango, fuerza_min)
    return frac, fuerza


def costura_con_borde(fr, fps, t0, t1, eje="h", rango=(0.3, 0.7), fuerza_min=3.0):
    """Como `costura_de_plano` pero devuelve (fracción|None, fuerza, borde): `borde` = -1/+1 si el máximo dentro de
    `rango` cae en su límite inferior/superior (la costura real puede estar más allá: el que llama ensancha la
    ventana), 0 si el pico es interior."""
    a = int((t0 + 0.1 * (t1 - t0)) * fps)
    b = min(len(fr), max(a + 2, int(t1 * fps)))
    seg = fr[a:b].astype(np.float32)
    if len(seg) < 2:
        return None, 0.0, 0
    if eje == "v":
        seg = seg.transpose(0, 2, 1)       # (n, columnas, filas): el eje de líneas pasa a ser el 1
    # ESCALÓN, no línea: media de k líneas de un lado contra k del otro, por columna (una raya fina de 1-2
    # líneas queda diluida; una costura entre dos imágenes distintas no). Después el percentil 25 temporal.
    k = 4
    c = np.cumsum(np.pad(seg, ((0, 0), (1, 0), (0, 0))), axis=1)
    L = seg.shape[1]
    ys = np.arange(k, L - k)
    arriba = (c[:, ys, :] - c[:, ys - k, :]) / k
    abajo = (c[:, ys + k, :] - c[:, ys, :]) / k
    g = np.abs(abajo - arriba).mean(axis=2)           # (n, L-2k)
    perfil = np.percentile(g, 25, axis=0)
    n = perfil.shape[0]
    # el índice j del perfil corresponde a la línea de corte ys[j] (entre ys[j]-1 y ys[j])
    sel = np.where((ys >= rango[0] * L) & (ys <= rango[1] * L))[0]
    j = int(sel[np.argmax(perfil[sel])])
    fuerza = float(perfil[j] / (np.median(perfil) + 1e-6))
    frac = round(float(ys[j]) / L, 3)
    borde = -1 if j == sel[0] else (1 if j == sel[-1] else 0)
    return (frac if fuerza >= fuerza_min else None), fuerza, borde


def main():
    a = sys.argv[1:]

    def val(flag, default):
        if flag in a:
            i = a.index(flag)
            v = a[i + 1]
            del a[i:i + 2]
            return v
        return default

    refs_s = val("--ref", "")
    refs_t = [float(x) for x in refs_s.split(",") if x]
    planos_json = val("--planos", None)
    hasta_s = val("--hasta", None)
    hasta = float(hasta_s) if hasta_s else None
    fps = int(val("--fps", "5"))
    umbral = int(val("--umbral", "28"))
    if not a or not (refs_t or planos_json):
        print(__doc__)
        sys.exit(2)
    fr = decodificar(a[0], fps, hasta)
    if refs_t:
        refs_fijos = [fr[min(len(fr) - 1, int(t * fps))] for t in refs_t]
        refs_de = lambda t: refs_fijos  # noqa: E731
    else:
        planos = json.load(open(planos_json, encoding="utf8"))["planos"]
        refs_de = lambda t: refs_limpios(planos, fr, fps, t) or None  # noqa: E731

    filas = []
    for i, f in enumerate(fr):
        refs = refs_de(i / fps)
        if not refs:
            filas.append((i / fps, "SIN-REF", None))
            continue
        c = caja_de_mascara(mascara(f, refs, umbral))
        if c is None:
            filas.append((i / fps, "FULL-aroll", None))
            continue
        x0, x1, y0, y1, cov = c
        caja = (round(100 * x0 / W), round(100 * x1 / W), round(100 * y0 / H), round(100 * y1 / H),
                round(100 * cov))
        filas.append((i / fps, "TODO-distinto" if cov > 0.8 else "CAJA", caja))

    def clave(o):
        return (o[1],) if o[2] is None else (o[1],) + tuple(int(round(v / 6)) for v in o[2][:4])

    prev, ini, ult = None, 0.0, None
    for o in filas + [(len(fr) / fps, "FIN", None)]:
        k = clave(o)
        if k != prev:
            if prev is not None:
                det = "" if ult[2] is None else (
                    f"x {ult[2][0]}-{ult[2][1]} %  y {ult[2][2]}-{ult[2][3]} %  "
                    f"(cambia {ult[2][4]} % del cuadro)")
                print(f"{ini:6.1f}-{o[0]:6.1f}  {ult[1]:14s} {det}")
            ini, prev = o[0], k
        ult = o


if __name__ == "__main__":
    main()
