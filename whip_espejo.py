# -*- coding: utf-8 -*-
"""WHIP ESPEJO — la transición medida de x10.mp4 en 0:09 (2026-08-20).

QUÉ ES. No es un slide con una placa espejada metida en el medio. Es UNA capa que se desplaza
horizontal con relleno de borde por ESPEJO (reflect-101), y la FUENTE CAMBIA de A a B en el
frame exacto en que el desplazamiento vale un ancho de pantalla: ahí el wrap devuelve el cuadro
entero dado vuelta. El "frame espejado y borroso" NO se agrega — es la consecuencia del relleno,
y es el PRIMER FRAME DEL CLIP QUE ENTRA, espejado (corr. 0,899 contra B volteado · 0,435 sin
voltear · 0,207 contra A volteado). Por eso el corte es invisible: cae en el pico de velocidad,
con el cuadro 100 % abstracto.

LO MEDIDO en el original (1080x1920, 60 fps; reconstruido con corr. 0,89-0,999 frame a frame):
  · recorrido total DOS ANCHOS: A sale por la izquierda, B entra desde la derecha — los dos
    clips viajan hacia el mismo lado. El corte cae en el medio exacto.
  · 24 frames = 0,400 s. El tramo rápido (>50 px/f) son 12 frames = 0,200 s.
  · velocidades px/frame:  2·4·6·13·23·37·57·88·124·174·236·315 ‖ 315·236·174·124·88·57·37·
    23·13·6·4·2 — perfectamente espejadas alrededor del corte. Pico 315 px/frame = 18.900 px/s
    = 17,5 anchos de pantalla por segundo (el 29 % del cuadro en un solo frame).
  · la curva viaja en el script como TABLA medida frame a frame, no como fórmula: el mejor
    ajuste analítico es un ease-in-out de potencia 3,85 (5,5 px RMS) pero deja el pico en 307,
    porque la curva real es más plana al principio y más filosa en el medio que cualquier
    potencia. La familia cubic-bezier simétrica tampoco le gana. Está como --curva potencia.
  · motion blur DIRECCIONAL horizontal ~ 0,17 x la velocidad del frame: el gradiente H cae 64 %
    y el V sólo 18 % (ratio H/V 0,96 -> 0,43). No es gaussiano ni de obturador completo.
  · SIN zoom: traslación pura, la escala no cambia en ningún frame.
  · el offset del frame del corte es W-1 (1079), no W: es el punto donde reflect-101 —de período
    2W-2— devuelve el volteo EXACTO. Por eso el recorrido total es 2(W-1) = 2158 px, que es
    justo lo que dio la medición.

DOS COSAS QUE NO VIENEN CON EL EFECTO:
  · SIN WHOOSH. En el original el whip va MUDO y cae en un hueco del VO (la ráfaga de agudos de
    9,06 s es la "ch" de "michi", no un SFX; la pieza no tiene ni cama musical). Es un estímulo
    ALTO visual yendo solo — el borde inverso de la regla de /ritmo. Si le ponés sonido es una
    decisión aparte y consciente, no algo que el efecto arrastre.
  · Los subtítulos y overlays van compositados DESPUÉS: en el original no se desplazan, no se
    espejan y no se blurean. Correr ESTO ANTES de subs.py.

En el video de origen es la ÚNICA transición así — los otros ~9 cambios de plano son cortes
secos de un frame. Es un acento puntual, no el estilo de transición de la pieza.

Uso:
  # sobre un spine YA CONCATENADO, en el/los corte(s) (t = primer frame del clip que entra):
  python whip_espejo.py in.mp4 out.mp4 --en 9.117
  python whip_espejo.py in.mp4 out.mp4 --en 9.117 21.78 26.92
  # uniendo dos clips sueltos:
  python whip_espejo.py --dos A.mp4 B.mp4 out.mp4
  Ajustes: --dur 0.40 --blur 0.17 --sentido izq|der --curva medida|potencia [--k 3.85]
           --dur 0.30  = más seco   ·   --blur 0 = sin motion blur (queda duro, no recomendado)
"""
import argparse
import subprocess
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/edicion-aroll"))
from venc import venc   # ⛔ 28-09: NVENC si hay GPU (CQ=CRF+4), si no libx264

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


# ------------------------------------------------------------------ la curva
# LA TABLA MEDIDA (mitad del whip, 12 pasos + el corte), en px sobre un recorrido de 2158.
# Sale del eje del espejo frame a frame (err 0,004 — precisión de ±2 px) promediando las dos
# mitades, que dieron simétricas. La otra mitad es 1 menos ésta: el whip es un espejo perfecto
# alrededor del corte. Es la verdad de terreno; la potencia de abajo es el ajuste paramétrico.
TABLA = [0, 2, 6, 12, 25, 48, 85, 142, 230, 354, 528, 764, 1079]
RECORRIDO_MEDIDO = 2158.0


def ease(u, k, curva="medida"):
    """avance del whip (0->1) en el instante u (0-1).

    'medida'   = la tabla de arriba interpolada — reproduce el pico real de 315 px/frame.
    'potencia' = ease-in-out simétrico de potencia k. k=3,85 es el mejor ajuste (5,5 px RMS)
                 pero deja el pico en 307: la curva real es un poco más plana al principio y
                 más filosa en el medio que cualquier potencia. Usalo si cambiás mucho --dur.
    """
    u = min(1.0, max(0.0, u))
    if curva == "potencia":
        if u < 0.5:
            return 0.5 * (2.0 * u) ** k
        return 1.0 - 0.5 * (2.0 - 2.0 * u) ** k
    if u > 0.5:                                   # la segunda mitad es el espejo de la primera
        return 1.0 - ease(1.0 - u, k, "medida")
    x = (u / 0.5) * (len(TABLA) - 1)              # u=0,5 cae en el último punto de la tabla
    i = min(int(x), len(TABLA) - 2)
    y = TABLA[i] + (TABLA[i + 1] - TABLA[i]) * (x - i)
    return y / RECORRIDO_MEDIDO


def offset(u, W, k, sentido, curva="medida"):
    """desplazamiento en px del frame en el instante u (0-1) del whip.

    s>0 = el contenido se va hacia la IZQUIERDA (el clip que entra viene de la derecha).
    El recorrido total es 2(W-1); en u=0,5 vale exactamente W-1 = el cuadro entero espejado.
    """
    t = 2.0 * (W - 1) * ease(u, k, curva)
    s = t if u < 0.5 else t - 2.0 * (W - 1)
    return s if sentido == "izq" else -s


# ------------------------------------------------------------------ la capa
def wrap_espejo(img, s):
    """la capa desplazada s px con relleno de borde por ESPEJO (reflect-101), en float32.

    Es lo que hace todo el efecto: el hueco que deja el contenido al correrse NO se rellena con
    negro ni con el otro clip, sino con el reflejo del propio clip. Con |s| = W-1 no queda nada
    de contenido y el cuadro es el volteo horizontal exacto.
    """
    H, W = img.shape[:2]
    per = 2.0 * W - 2.0
    r = np.mod(np.arange(W, dtype=np.float64) + float(s), per)
    m = np.where(r <= W - 1, r, per - r)          # reflect-101: el borde no se repite
    i0 = np.floor(m).astype(np.intp)
    i1 = np.minimum(i0 + 1, W - 1)
    f = (m - i0).astype(np.float32)[None, :, None]
    a = img[:, i0].astype(np.float32)
    return a + (img[:, i1].astype(np.float32) - a) * f


def frame_whip(src, s, v, blur):
    """un frame del whip: la capa en s, con motion blur horizontal proporcional a la velocidad.

    El blur se aplica DESPUÉS del wrap (promediando sub-posiciones), no antes: así el propio eje
    del espejo se smerea, que es lo que hace el original.
    """
    largo = abs(v) * blur
    if largo < 1.0:
        return np.clip(wrap_espejo(src, s), 0, 255).astype(np.uint8)
    muestras = int(min(24, max(3, round(largo / 3.0))))
    acc = np.zeros(src.shape, np.float32)
    for d in np.linspace(-largo / 2.0, largo / 2.0, muestras):
        acc += wrap_espejo(src, s + float(d))
    return np.clip(acc / muestras, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ i/o
def sondear(ruta):
    def q(campo, stream):
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream,
                            "-show_entries", f"stream={campo}", "-of", "csv=p=0",
                            str(ruta)], capture_output=True, text=True)
        return r.stdout.strip().splitlines()
    w = q("width", "v:0")
    if not w:
        raise SystemExit(f"no pude leer el video de {ruta}")
    fr = q("r_frame_rate", "v:0")[0]
    num, den = (fr.split("/") + ["1"])[:2]
    cap = cv2.VideoCapture(str(ruta))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()
    return dict(W=int(w[0]), H=H, fps=float(num) / float(den), total=total,
                audio=bool(q("codec_type", "a:0")))


def leer_tramo(inp, n0, N):
    cap = cv2.VideoCapture(str(inp))
    cap.set(cv2.CAP_PROP_POS_FRAMES, n0)
    frames = []
    for _ in range(N):
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    cap.release()
    return frames


def ensamblar(inp, out, tramos, fps):
    """tramos = [(t_ini, t_fin, carpeta_png)] procesados; el resto del clip queda intacto."""
    ins, fc = ["-i", str(inp)], []
    for _a, _b, d in tramos:
        ins += ["-framerate", f"{fps}", "-i", str(d / "e%04d.png")]
    partes, cur = [], 0.0
    for i, (a, b, _d) in enumerate(tramos):
        if a > cur + 1e-6:
            fc.append(f"[0:v]trim={cur:.6f}:{a:.6f},setpts=PTS-STARTPTS[p{len(partes)}]")
            partes.append(f"[p{len(partes)}]")
        fc.append(f"[{i+1}:v]setpts=PTS-STARTPTS[p{len(partes)}]")
        partes.append(f"[p{len(partes)}]")
        cur = b
    fc.append(f"[0:v]trim=start={cur:.6f},setpts=PTS-STARTPTS[p{len(partes)}]")
    partes.append(f"[p{len(partes)}]")
    fc.append("".join(partes) + f"concat=n={len(partes)}:v=1:a=0,format=yuv420p[v]")
    r = subprocess.run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fc),
                        "-map", "[v]", "-map", "0:a?", *venc(14),
                        "-pix_fmt", "yuv420p", "-c:a", "copy", str(out)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("ERR ensamblado:", r.stderr[-600:])
        return False
    return True


def concatenar(a, b, out, fps):
    """une dos clips con corte seco; el whip se aplica después en la unión."""
    ia, ib = sondear(a), sondear(b)
    if (ia["W"], ia["H"]) != (ib["W"], ib["H"]):
        raise SystemExit(f"los clips no miden igual: {ia['W']}x{ia['H']} vs {ib['W']}x{ib['H']}")
    con_audio = ia["audio"] and ib["audio"]
    v = (f"[0:v]fps={fps},setpts=PTS-STARTPTS[a0];[1:v]fps={fps},setpts=PTS-STARTPTS[a1];")
    if con_audio:
        fc = v + "[0:a]asetpts=PTS-STARTPTS[b0];[1:a]asetpts=PTS-STARTPTS[b1];" \
                 "[a0][b0][a1][b1]concat=n=2:v=1:a=1[v][au]"
        mapa = ["-map", "[v]", "-map", "[au]"]
    else:
        fc = v + "[a0][a1]concat=n=2:v=1:a=0[v]"
        mapa = ["-map", "[v]"]
    r = subprocess.run(["ffmpeg", "-y", "-i", str(a), "-i", str(b), "-filter_complex", fc,
                        *mapa, *venc(14), "-pix_fmt", "yuv420p",
                        str(out)], capture_output=True, text=True)
    if r.returncode != 0:
        print("ERR concat:", r.stderr[-600:])
        return None
    return ia["total"] / fps


# ------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("args", nargs="*", help="in.mp4 out.mp4   |   --dos A.mp4 B.mp4 out.mp4")
    ap.add_argument("--dos", action="store_true", help="unir DOS clips sueltos con el whip")
    ap.add_argument("--en", type=float, nargs="+", default=None,
                    help="segundos del/los corte(s) = primer frame del clip que ENTRA")
    ap.add_argument("--dur", type=float, default=0.40, help="duración del whip (0,40 medido)")
    ap.add_argument("--curva", choices=["medida", "potencia"], default="medida",
                    help="medida = la tabla frame a frame del original (default)")
    ap.add_argument("--k", type=float, default=3.85,
                    help="potencia del ease-in-out, sólo con --curva potencia (3,85 = el ajuste)")
    ap.add_argument("--blur", type=float, default=0.17,
                    help="largo del motion blur como fracción de la velocidad (0,17 medido)")
    ap.add_argument("--sentido", choices=["izq", "der"], default="izq",
                    help="hacia dónde viajan los clips (izq = el original)")
    a = ap.parse_args()

    tmp_concat = None
    if a.dos:
        if len(a.args) != 3:
            raise SystemExit("--dos necesita: A.mp4 B.mp4 out.mp4")
        ca, cb, out = Path(a.args[0]), Path(a.args[1]), Path(a.args[2])
        fps = sondear(ca)["fps"]
        tmp_concat = out.parent / "_whip_concat.mp4"
        t_union = concatenar(ca, cb, tmp_concat, fps)
        if t_union is None:
            return 1
        inp, cortes = tmp_concat, [t_union]
        print(f"unidos {ca.name} + {cb.name} — el whip va en la unión ({t_union:.3f}s)")
    else:
        if len(a.args) != 2:
            raise SystemExit("uso: whip_espejo.py in.mp4 out.mp4 --en <s> [...]")
        inp, out = Path(a.args[0]), Path(a.args[1])
        if not a.en:
            raise SystemExit("falta --en <segundos del corte>")
        cortes = sorted(a.en)

    info = sondear(inp)
    W, fps, total = info["W"], info["fps"], info["total"]
    N = max(4, 2 * int(round(a.dur * fps / 2.0)))          # par: mitad y mitad del corte
    curva = a.curva if a.curva == "medida" else f"potencia k={a.k}"
    print(f"{W}x{info['H']} @ {fps:g} fps · whip de {N} frames ({N/fps:.3f} s) · "
          f"recorrido {2*(W-1)} px · curva {curva} · blur={a.blur} · sentido {a.sentido}")

    tmp = Path(out).parent / "_whip_tmp"
    tmp.mkdir(exist_ok=True)
    tramos = []
    for j, t in enumerate(cortes):
        n_cut = int(round(t * fps))
        n0, n1 = n_cut - N // 2, n_cut + N // 2
        if n0 < 0 or n1 >= total:
            print(f"  t={t:.3f}s: no hay {N//2} frames de un lado, salteado")
            continue
        frames = leer_tramo(inp, n0, N + 1)
        if len(frames) < N + 1:
            print(f"  t={t:.3f}s: el clip no llega, salteado")
            continue
        d = tmp / f"w{j}"
        d.mkdir(exist_ok=True)
        prev = 0.0
        pico = 0.0
        for i, fr in enumerate(frames):
            u = i / N
            reco = 2.0 * (W - 1) * ease(u, a.k, a.curva)
            v = reco - prev
            prev = reco
            pico = max(pico, abs(v))
            cv2.imwrite(str(d / f"e{i:04d}.png"),
                        frame_whip(fr, offset(u, W, a.k, a.sentido, a.curva), v, a.blur))
        tramos.append((n0 / fps, (n1 + 1) / fps, d))
        print(f"  whip en t={t:.3f}s (f{n_cut}) · frames f{n0}-f{n1} · "
              f"pico {pico:.0f} px/frame = {pico*fps/W:.1f} anchos/s · "
              f"el frame del corte queda 100 % espejado")

    ok = bool(tramos) and ensamblar(inp, out, tramos, fps)
    for f in tmp.glob("**/*.png"):
        f.unlink()
    for d in sorted(tmp.glob("*"), reverse=True):
        d.rmdir()
    tmp.rmdir()
    if tmp_concat and tmp_concat.exists():
        tmp_concat.unlink()
    if not ok:
        return 1

    salida = sondear(out)["total"]                          # el largo se verifica, no se supone
    if not a.dos and abs(salida - total) > 1:
        print(f"OJO: la salida tiene {salida} frames y la entrada {total} — algo se truncó")
        return 1
    print(f"-> {out}  ({salida} frames)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
