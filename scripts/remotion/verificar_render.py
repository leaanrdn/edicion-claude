# -*- coding: utf-8 -*-
"""verificar_render.py — el render de Remotion (ugc-dinámico) contra lo que pidió Python, EN NÚMEROS (sin mirar
cuadros; Leandro 27-09: «utiliza las transcripciones solamente»).

    python scripts/remotion/verificar_render.py <carpeta edit> [--video <mp4>] [--offset <s>] [--n 40]
                                                [--ref <render ASS de la misma pieza>]

Para una muestra de renglones (quietos y completos: 0,15 s antes de salir) saca el cuadro del render y el mismo de
la base (av_nosubs), y mide la caja de los píxeles de TEXTO (difieren > 60 y son claros: blanco o amarillo) dentro
de la banda del renglón (sin las cajas de los otros renglones en pantalla).
  · con `--ref` (lo justo): mide IGUAL el render ASS (subs.py normal) y compara LETRA POR LETRA (centro de cada
    grupo de columnas): mediana ≤ 6 px, ≥ 70 % de las letras con pareja a ≤ 15 px, arriba/abajo ±12 px. Texto blanco
    sobre ropa clara no se distingue del fondo y una letra tenue entra en un render y no en el otro: por eso no se
    comparan bordes (piloto R65/ad6: con bordes daba 4 falsos rojos con las letras alineadas a 1-3 px).
  · sin `--ref`: contra `caja` (la de presets_texto): |Δx0|, |Δx1| ≤ 14 px · arriba entre −0,45·mayúscula (tildes)
    y +8 px · abajo entre −8 px y +0,35·mayúscula (descendentes)
Placas: a mitad de su tiempo quieto, la tarjeta (píxeles casi blancos) cubre ≥ 25 % de su caja.
`--video` (default `_remotion/remotion_v.mp4`) y `--offset` (s del timeline donde arranca ese video: tramo de prueba).
Exit 1 si algo falla.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920


def _dec(video):
    # ⛔ VP8/VP9 con alfa: el decodificador nativo de ffmpeg descarta el alfa → libvpx
    return ["-c:v", "libvpx"] if str(video).lower().endswith(".webm") else []


_PRE = {}   # (video, nº de cuadro, "rgb"|"alfa") → cuadro ya sacado (WebM: todo en UNA pasada de corrido)
FPS = 30.0


def precargar(video, tiempos, fps):
    """WebM VP8 con alfa: el alfa va en un flujo aparte con OTROS cuadros clave; saltar con -ss a mitad del archivo
    falla («Bitstream not supported by this decoder», 02-10). Se sacan todos los cuadros pedidos leyendo de corrido."""
    global FPS
    FPS = fps
    ns = sorted({max(0, int(round(t * fps))) for t in tiempos})
    if not ns: return
    sel = "+".join(f"eq(n\\,{n})" for n in ns)
    for tipo, vf, pix, bpp in (("alfa", f"select='{sel}',alphaextract", "gray", 1), ("rgb", f"select='{sel}'", "rgb24", 3)):
        r = subprocess.run(["ffmpeg", "-v", "error", *_dec(video), "-i", str(video), "-vf", vf, "-fps_mode", "passthrough",
                            "-f", "rawvideo", "-pix_fmt", pix, "-"], capture_output=True)
        tam = W * H * bpp
        for k, n in enumerate(ns):
            b = r.stdout[k * tam:(k + 1) * tam]
            if len(b) == tam:
                a = np.frombuffer(b, np.uint8).reshape((H, W, 3) if bpp == 3 else (H, W))
                _PRE[(str(video), n, tipo)] = a.astype(np.int16) if bpp == 3 else a


def cuadro(video, t):
    pre = _PRE.get((str(video), max(0, int(round(t * FPS))), "rgb"))
    if pre is not None: return pre
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", *_dec(video), "-i", str(video), "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-"], capture_output=True)
    if len(r.stdout) != W * H * 3: return None
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3).astype(np.int16)


def alfa(capa, t):
    """canal alfa del cuadro t de la CAPA de Remotion (ProRes 4444): la tinta exacta, sin fondo que la confunda."""
    pre = _PRE.get((str(capa), max(0, int(round(t * FPS))), "alfa"))
    if pre is not None: return pre
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", *_dec(capa), "-i", str(capa), "-frames:v", "1",
                        "-vf", "alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W) if len(r.stdout) == W * H else None


def glifo(M, C, color):
    """la LETRA en la capa: alfa alto Y del color del texto. Con una sombra densa el alfa junto a la letra también es
    ~255 (piloto 02-10: «Que el zumbido» daba 31.025 px de «glifo», el triple) → sin el color, la sombra cuenta como letra."""
    rgb = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    if sum(rgb) > 450:
        return (M > 200) & (C.min(axis=2) > 170)
    if max(rgb) < 110:
        return (M > 200) & (C.max(axis=2) < 110)
    # 07-10: texto de COLOR (dorado #E09C24 suma 416 → caía en «oscuro» y la letra no aparecía: rojo fijo en SUSC ad2
    # «GRATIS») → la letra es lo que está cerca de SU color
    return (M > 200) & (np.abs(C[..., :3].astype(int) - np.array(rgb)).max(axis=2) < 80)


def caja_texto(A, B, r, t, props, M=None):
    """caja [x0, y0, x1, y1] de los píxeles de texto del renglón `r` en el cuadro A (contra la base B), o None.
    Con `M` (máscara de la LETRA en la capa, `glifo`) la tinta es exacta."""
    x0, y0, x1, y1 = r["caja"]; cap = r["cap_px"]
    b0, b1 = int(max(0, y0 - 0.5 * cap)), int(min(H, y1 + 0.4 * cap))
    if M is not None:
        m = M[b0:b1].copy()
    else:
        d = np.abs(A - B).max(axis=2)[b0:b1]
        claro = A[b0:b1].min(axis=2) > 170 if r["color"].upper() == "#FFFFFF" else A[b0:b1].max(axis=2) > 200
        m = (d > 60) & claro
    for o in props["renglones"]:   # los OTROS renglones en pantalla no cuentan (el chico encima de la GRANDE)
        if o is r or not (o["t0"] <= t < o["t1"]): continue
        ox0, oy0, ox1, oy1 = o["caja"]; oc = o["cap_px"]
        # con alfa la caja del vecino es su tinta exacta: +4 px (con la interlínea apretada de «robles» el margen de
        # 35 % de mayúscula se comía la tilde de «crónico», piloto 02-10); sin alfa, el margen ancho de antes
        ya, yb = ((int(oy0) - 4 - b0, int(oy1) + 4 - b0) if M is not None
                  else (int(oy0 - 0.45 * oc) - b0, int(oy1 + 0.35 * oc) - b0))
        if yb > 0 and ya < m.shape[0]: m[max(0, ya):max(0, yb), max(0, int(ox0) - 6):int(ox1) + 6] = False
    # (03-10) lo que NO es letra del renglón: la insignia ✓/✕ (`marca_caja`, trazo blanco) y los inserts de caja fija
    # (la cápsula del conteo: tarjeta blanca) → afuera de la máscara, con 6 px de aire
    otras = [o["marca_caja"] for o in props["renglones"] if o.get("marca_caja") and o["t0"] <= t < o["t1"]]
    otras += [p["caja"] for p in props["placas"] if p["modo"] == "insert" and p["t0"] <= t < p["t1"]]
    for qx0, qy0, qx1, qy1 in otras:
        ya, yb = int(qy0) - 6 - b0, int(qy1) + 6 - b0
        if yb > 0 and ya < m.shape[0]: m[max(0, ya):max(0, yb), max(0, int(qx0) - 6):int(qx1) + 6] = False
    # bordes por GRUPOS de columnas (letras): un grupo de < 50 px es una letra sobre fondo claro que casi no se ve
    # (piloto 02-10: la «S» de «Señal» daba 8 px en un render y 30 en el otro → Δx0 +51 con las letras alineadas a 1 px)
    col = m.sum(axis=0); grupos, s = [], None
    piso = 1 if M is not None else 50   # con alfa no hay letras tenues: cuenta todo
    for x in range(W + 1):
        v = col[x] if x < W else 0
        if v > 0 and s is None: s = x
        if v == 0 and s is not None:
            if col[s:x].sum() >= piso: grupos.append((s, x - 1))
            s = None
    if not grupos: return None
    gx0, gx1 = grupos[0][0], grupos[-1][1]
    # arriba/abajo: con alfa, el borde exacto (las tildes cuentan); sin alfa, percentil 1 % / 99 % (píxeles tenues)
    filas = m[:, gx0:gx1 + 1].sum(axis=1); acum = np.cumsum(filas); tot = acum[-1]
    if M is not None:
        nz = np.nonzero(filas)[0]; y_ar, y_ab = int(nz[0]), int(nz[-1])
    else:
        y_ar, y_ab = int(np.searchsorted(acum, 0.01 * tot)), int(np.searchsorted(acum, 0.99 * tot))
    return [int(gx0), y_ar + b0, int(gx1), y_ab + b0, [(a + b) / 2 for a, b in grupos]]


def _lum(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def contraste(capa, base, t, off, A, G, ca, C):
    """contraste WCAG del texto contra su fondo INMEDIATO, sobre la composición real (capa con su alfa `A` encima de
    la base): luminancia del núcleo de la letra (`G`) vs. el 90 % más claro de un anillo de 2-8 px alrededor (ya
    oscurecido por la sombra). Es el peor caso que ve el que lee (02-10: la sombra suave de la ref sobre ropa clara)."""
    import cv2
    B = cuadro(base, t)
    if C is None or B is None: return None
    a = (A.astype(np.float32) / 255.0)[..., None]
    comp = C * a + B * (1 - a)
    x0, y0, x1, y1 = ca[:4]
    y0, y1, x0, x1 = max(0, y0 - 12), min(H, y1 + 12), max(0, x0 - 12), min(W, x1 + 12)
    g = G[y0:y1, x0:x1].astype(np.uint8)
    if g.sum() < 30: return None
    d2 = cv2.dilate(g, np.ones((5, 5), np.uint8)); d8 = cv2.dilate(g, np.ones((17, 17), np.uint8))
    anillo = (d8 > 0) & (d2 == 0); nucleo = cv2.erode(g, np.ones((3, 3), np.uint8)) > 0
    if not anillo.any() or not nucleo.any(): return None
    L = _lum(comp[y0:y1, x0:x1])
    lt, lf = float(np.median(L[nucleo])), float(np.percentile(L[anillo], 90))
    hi, lo = max(lt, lf), min(lt, lf)
    return (hi + 0.05) / (lo + 0.05)


def letras_alineadas(ca, cr):
    """con referencia: cada grupo de letras de un render contra el más cercano del otro. Una letra tenue entra en uno
    y no en el otro (bordes ±50 px con las letras a 1 px, piloto 02-10) → se compara POSICIÓN DE LETRAS, no bordes.
    → (mediana |Δ| px, fracción de grupos con pareja a ≤ 15 px)."""
    a, b = ca[4], cr[4]
    if not a or not b: return 99.0, 0.0
    ds = [min(abs(x - y) for y in b) for x in a]
    par = [d for d in ds if d <= 15]
    return (float(np.median(par)) if par else 99.0), len(par) / max(len(a), len(b))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit"); ap.add_argument("--video"); ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--n", type=int, default=40); ap.add_argument("--ref")
    ap.add_argument("--capa", help="la CAPA con alfa de Remotion (capa.mov / tramo_capa.mov): mide la tinta exacta")
    a = ap.parse_args()
    E = Path(a.edit); pub = E / "_remotion"
    props = json.loads((pub / "props.json").read_text(encoding="utf-8"))
    vid = Path(a.capa) if a.capa else Path(a.video) if a.video else pub / "remotion_v.mp4"
    base = E / props["base"] if props.get("base") else pub / props["video"]   # el original, no la copia de trabajo
    dur_v = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(vid)],
                                 capture_output=True, text=True).stdout or 0)
    lo, hi = a.offset, a.offset + dur_v
    cand = [r for r in props["renglones"] if r["t1"] - r["t0"] >= 0.5 and lo + 0.2 < r["t1"] - 0.15 < hi - 0.05]
    paso = max(1, len(cand) // a.n)
    tinta = (props.get("tema") or {}).get("estilo") == "robles"
    if a.capa and str(vid).lower().endswith(".webm"):   # VP8: todos los cuadros en una pasada de corrido
        fn_ = props.get("final_negro_s") or 0
        ts = [min(r["t1"] - 0.15, props["duracion_s"] - fn_ - 0.04 if fn_ else 1e9) - a.offset for r in cand[::paso][: a.n]]
        ts += [(p["t0"] + p["t1"]) / 2 - a.offset for p in props["placas"] if lo <= (p["t0"] + p["t1"]) / 2 < hi]
        precargar(vid, ts, props["fps"])
    malos, n, contrastes = [], 0, []
    for r in cand[::paso][: a.n]:
        t = r["t1"] - 0.15
        # fondo de placa FULL: no se compara así (un insert de caja fija no tapa el fondo: se enmascara en caja_texto)
        if any(p["t0"] <= t < p["t1"] and p["modo"] == "full" for p in props["placas"]): continue
        # 03-10 (FOUNDER-R3-GOTAS «Escribime por WhatsApp» 47,02 s): dentro del fundido a negro final el texto se
        # apaga A PROPÓSITO → se mide antes del fundido (o no se mide si no hay tiempo)
        fn = props.get("final_negro_s") or 0
        if fn and t > props["duracion_s"] - fn:
            t = props["duracion_s"] - fn - 0.04
            if t < r["t0"] + 0.15: continue
        x0, y0, x1, y1 = r["caja"]; cap = r["cap_px"]
        if a.capa:
            Aal, Crgb = alfa(vid, t - a.offset), cuadro(vid, t - a.offset)
            M = glifo(Aal, Crgb, r["color"]) if Aal is not None and Crgb is not None else None
            ca = caja_texto(None, None, r, t, props, M) if M is not None else None
        else:
            A, B = cuadro(vid, t - a.offset), cuadro(base, t)
            if A is None or B is None: continue
            ca = caja_texto(A, B, r, t, props)
        if ca is None:
            malos.append(f"{t:6.2f} s «{r['texto']}»: no aparece en el render"); continue
        n += 1
        if a.capa:   # tinta exacta contra la tinta esperada (PIL, la misma fuente): ±8 px por antialias y redondeo del tamaño
            d = [ca[i] - r["caja"][i] for i in range(4)]
            ok = all(abs(v) <= 8 for v in d)
            linea = (f"{t:6.2f} s «{r['texto'][:28]}» capa Δx0 {d[0]:+d} · arriba {d[1]:+d} · Δx1 {d[2]:+d} · abajo {d[3]:+d} "
                     f"(mayúscula {cap:.0f})")
            k = contraste(vid, base, t, a.offset, Aal, M, ca, Crgb)
            if k is not None: contrastes.append((k, t, r["texto"]))
        elif a.ref:
            R = cuadro(Path(a.ref), t)
            cr = caja_texto(R, B, r, t, props) if R is not None else None
            if cr is None: n -= 1; continue
            med, frac = letras_alineadas(ca, cr)
            dy0, dy1 = ca[1] - cr[1], ca[3] - cr[3]
            ok = med <= 6 and frac >= 0.7 and abs(dy0) <= 12 and abs(dy1) <= 12
            linea = (f"{t:6.2f} s «{r['texto'][:28]}» Remotion − ASS: letras a {med:.1f} px (mediana) · "
                     f"{frac * 100:.0f} % con pareja · arriba {dy0:+d} · abajo {dy1:+d} (mayúscula {cap:.0f})")
        elif tinta:   # estilo con caja de TINTA (render_ugc._caja, 02-10): los cuatro bordes contra la tinta esperada
            dx0, dx1 = ca[0] - x0, ca[2] - x1
            ok = abs(dx0) <= 14 and abs(dx1) <= 14 and abs(ca[1] - y0) <= 12 and abs(ca[3] - y1) <= 12
            linea = (f"{t:6.2f} s «{r['texto'][:28]}» tinta Δx0 {dx0:+d} Δx1 {dx1:+d} · arriba {ca[1] - y0:+d} · "
                     f"abajo {ca[3] - y1:+d} (mayúscula {cap:.0f})")
        else:
            dx0, dx1 = ca[0] - x0, ca[2] - x1
            ok = abs(dx0) <= 14 and abs(dx1) <= 14 and -0.45 * cap - 2 <= ca[1] - y0 <= 8 and -8 <= ca[3] - y1 <= 0.35 * cap + 2
            linea = (f"{t:6.2f} s «{r['texto'][:28]}» Δx0 {dx0:+d} Δx1 {dx1:+d} · arriba {ca[1] - y0:+d} · "
                     f"abajo {ca[3] - y1:+d} (mayúscula {cap:.0f})")
        if not ok: malos.append(linea)
    print(f"renglones medidos: {n} · fuera de tolerancia: {len(malos)}")
    for x in malos[:12]: print("   ✗ " + x)
    if contrastes:
        contrastes.sort()
        k, t, txt = contrastes[0]
        print(f"contraste texto/fondo inmediato (peor 10 % del anillo de 2-8 px, ya con la sombra): mín. {k:.1f}:1 "
              f"(«{txt[:20]}» {t:.2f} s) · mediana {contrastes[len(contrastes) // 2][0]:.1f}:1"
              + ("  ⚠ AVISO: < 3:1 (texto grande, WCAG AA) — subir la sombra del estilo" if k < 3.0 else ""))
    pm = []
    for p in props["placas"]:
        t = (p["t0"] + p["t1"]) / 2
        if not (lo <= t < hi): continue
        A = cuadro(vid, t - a.offset)
        if A is None: continue
        x0, y0, x1, y1 = p["caja"]
        if p.get("fondo") == "azul":   # sin tarjeta: el cuadro es azul pleno y el texto blanco va en su caja
            azul = ((A[..., 2] > 150) & (A[..., 2] - A[..., 0] > 80)).mean()
            # texto = claramente más claro que el azul (> 180 en los tres canales: VP8 comprime el blanco a ~220-240 y
            # en el karaoke las palabras todavía no dichas van atenuadas)
            blanco = (A[int(y0):int(y1), int(x0):int(x1)].min(axis=2) > 180).mean()
            print(f"placa {p['id']} {p['tipo']:12} {p['modo']:6} a {t:6.2f} s: fondo azul {azul * 100:4.0f} % del cuadro · texto {blanco * 100:4.1f} % de su caja")
            if azul < 0.5 or blanco < 0.005: pm.append(p["id"])
            continue
        # tarjeta blanca pura; sobre el fondo claro (#F3F6FA, mín. 243) sólo cuenta ≥ 252
        umbral = 251 if p.get("fondo") == "claro" else 235
        blanco = (A[int(y0):int(y1), int(x0):int(x1)].min(axis=2) > umbral).mean()
        print(f"placa {p['id']} {p['tipo']:12} {p['modo']:6} a {t:6.2f} s: tarjeta {blanco * 100:4.0f} % de su caja")
        if blanco < 0.25: pm.append(p["id"])
    if malos or pm:
        print("ROJO"); sys.exit(1)
    print("verde")


if __name__ == "__main__":
    main()
