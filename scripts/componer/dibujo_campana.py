"""dibujo_campana.py — DIBUJO de una CAMPANA en trazo BLANCO que se balancea sin parar y suelta ARCOS ROJOS (el zumbido).

QUÉ ES
  Hermano de `dibujo_oido.py` (mismo trazo, misma nube, mismo pop) para el INSERT DEL OÍDO tipo DIBUJO cuando la oreja
  ya se usó. Nació para H69 ad6: su formato hermano (H68 ad6/ad1) llevó la oreja, y Leandro (28-10) pidió que ningún
  b-roll de hook se repita en la vida, tampoco los dibujos de código, y que un hook de formato parecido no repita el
  TIPO de visual. Es el zumbido del tinnitus SIN mostrar una oreja: campana clásica de frente (argolla, copa, cintura,
  vuelo, labio con su franja, brillo y badajo) en trazo BLANCO con los gruesos EN PANTALLA de la oreja de dibujo_oido
  pegada al 45 % (contorno 9,2 px · detalle 6,3 px), colgada de la argolla y BALANCEÁNDOSE sin parar (±14° a 2,5 Hz,
  badajo con retraso, desenfoque de movimiento de 8 sub-cuadros: con 4 el badajo salía en copias). En cada golpe del
  badajo nace, del lado del golpe, un ARCO ROJO #E53935 de 12,6 px (más fino se desatura en el h264 4:2:0: IMPREVISTOS
  28-10, zigzag de dibujo_oido) que nace con un tercio del largo entrando con fundido, se alarga mientras viaja hacia
  afuera y se apaga con FUNDIDO sin bajar de la mitad del largo (encogido hasta 0 quedaba unos cuadros como un PUNTO
  rojo suelto). Arranca ya sonando (hay arcos en vuelo desde el 1.er cuadro) y como mucho van 2 por lado → el rojo no
  domina (rojo/blanco medido en el sidecar: 0,30, máx 0,33, como la oreja). Fondo TRANSPARENTE + la nube negra de
  dibujo_oido (#1A1A1A, blur → min(1, v·1,9)·0,60, 3 px abajo, medida a tamaño de PANTALLA): es la nube de la casa SIN
  multiplicador («ganancia 1»; no hay flag para subirla). SIN texto, SIN borde, SIN placa. Entra con el pop de
  dibujo_oido (4 cuadros, escala 0,78 → ≤ 1,01 → 1, alfa en 3; `--sin-pop` lo saca).

SALIDA
  `--out <x.mov>` cuadrado de `--lado` px (default 400 = el lienzo de la lámina de H68 ad6 en el mismo letterbox; lo
  visible ≈ 0,88 × 0,74 del lado: con 400, x 24→375 · y 56→351), ProRes 4444 etiquetado bt709 (setparams), `--fps`
  30, mudo, `--dur` 2,2 s
  (tope de b-roll de código: `overlay_alfa.py` lo corta SECO en su `--hasta`; sin --hasta el overlay desaparece al
  terminar el .mov → que nunca sea más corto que la ventana). Se pega a TAMAÑO NATIVO (overlay_alfa no escala): el lado
  ES el tamaño en pantalla y `--escala-pantalla` vale sola lado/1080. Si se escala al pegar (insert_recuadro
  --ancho-pct P) → `--escala-pantalla P/100`, para que trazo y nube midan lo de la casa en pantalla.
  Sidecar `<x.mov>.json`: sha1, probe, blanco y rojo medidos en el .mov decodificado, `bbox_visible` (unión de todos los
  cuadros, alfa ≥ 8, en px del lienzo: lo que hay que alejar ≥ 30 px de cara y apilado), `borde_alfa_max` (0 = nada se
  corta), `rojo_sobre_blanco` (medio y máximo), `choque_px` (arco que pisa la campana = 0). Borde ≠ 0 o choque → frena
  (rc 1, el .mov queda para mirar). Nunca pisa sin `--forzar`.
  `--tira <jpg>` (filas sobre gris oscuro, gris claro y BLANCO; 6 instantes: pop, extremo izq., centro, extremo der.,
  1,3 s y el final) / `--cuadros <dir>` (sobre gris medio, para `leer_frames.py`): cuadros del .mov YA codificado.

PEGAR (H69 ad6: dentro de la ventana del letterbox, LADO OPUESTO al apilado, ≥ 30 px de cara y apilado, sin borde,
SIN tono, `pop!.WAV` −10 dB en el ataque; precedente de lugar: la lámina de H68 ad6, `--x 40` o `--x 1080−40−lado`,
`--y 1400−lado`)
  python scripts/componer/overlay_alfa.py <proy>/ad6/broll/h69-ad6-campana.mov --video <in> --out-video <out> \
      --t0 <ataque de «zumbido» en el ARMADO> --hasta <pausa del fin de la oración> --x <x> --y <y>
  ⛔ Los arcos van a los DOS lados: el de ADENTRO es lo que más se acerca a la cara. Probado sobre un cuadro real de
  H69 ad6 con el crop de H68 (crop_y 340): en los lugares de H68 ad6 (y 1000→1400) el arco de adentro roza la barba,
  y la caja cabeza+cuello de `capa_vs_persona.py` (margen 30) llega hasta la fila de los hombros. Si da rojo: bajar la
  campana (lo visible arranca 56 px debajo del --y y termina en --y+351, que tiene que quedar ≤ 1530), correrla
  hacia el borde (lo visible arranca 24 px a la derecha del --x), o regenerarla con `--lado 340`.

USO
  .venv-voz/Scripts/python.exe scripts/componer/dibujo_campana.py --out <proy>/ad6/broll/h69-ad6-campana.mov --forzar \
      [--lado 400] [--dur 2.2] [--fps 30] [--tira <x.jpg>] [--cuadros <dir>]
"""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dibujo_oido import (BLANCO, F, NO_WINDOW, NUBE_BAJA_PX, NUBE_COLOR, NUBE_GAIN, NUBE_OP,  # noqa: E402
                         NUBE_SIGMA_PX, ROJO, SH, a_rgba8, bez, camino, decod_rgba, medir, pop, probe, sha1, sstep)

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

# --- gruesos EN PANTALLA (px): los de dibujo_oido pegado al 45 % (19 / 13 / 26 u × 0,486 px/u) ----------------------
W_CONTORNO_PX, W_DETALLE_PX, W_ROJO_PX = 9.2, 6.3, 12.6

# --- campana: diseño 1000×1000 (1000 u = el lado), coordenadas LOCALES desde la argolla (eje del balanceo), y abajo --
PIVOTE = (500.0, 215.0)          # centro de la argolla en el lienzo
CAMPANA_ESC = 1.0                # escala de la campana entera alrededor de la argolla
ARGOLLA_R = 40.0
PERFIL = [  # medio perfil DERECHO de la copa (cúbicas): tope → hombro → cintura → vuelo → labio
    ((0, 44), (70, 44), (112, 62), (122, 120)),
    ((122, 120), (132, 200), (130, 300), (142, 380)),
    ((142, 380), (152, 440), (190, 470), (232, 492)),
    ((232, 492), (244, 497), (246, 512), (232, 516)),
]
BOCA = ((232, 516), (120, 530), (-120, 530), (-232, 516))     # labio de abajo (curva suave: la boca vista de frente)
FRANJA = ((-186, 458), (-90, 474), (90, 474), (186, 458))     # franja del labio (lo que la hace campana)
BRILLO = ((-80, 150), (-94, 230), (-94, 300), (-86, 372))     # brillo del lado izquierdo
BADAJO_Y, BADAJO_R = 590.0, 36.0                              # bola del badajo, debajo de la boca

# --- balanceo ---------------------------------------------------------------------------------------------------------
BAL_A, BAL_F = 14.0, 2.5         # ±grados, Hz (θ > 0 = la boca va a la IZQUIERDA)
BADAJO_B, BADAJO_LAG = 8.0, 35.0 # el badajo se corre ±8° respecto de la copa, con 35° de retraso
SUBCUADROS, OBTURADOR = 8, 0.5   # desenfoque de movimiento: 8 sub-cuadros en medio cuadro (con 4 el badajo salía en copias)

# --- arcos rojos: nacen en cada golpe, del lado del golpe, y viajan hacia afuera ----------------------------------------
ARCO_C = (500.0, 445.0)          # centro común de los arcos (fijo en el lienzo: no se balancean)
ARCO_R0, ARCO_R1 = 285.0, 400.0  # radio al nacer → al morir (u)
ARCO_INCL = math.radians(22.0)   # los arcos miran hacia afuera y un poco arriba (de la cintura para arriba)
ARCO_H = math.radians(21.0)      # media apertura máxima (26° → rojo/blanco 0,44: dominaba)
ARCO_VIDA = 0.52                 # s que vive cada arco (≤ 2 por lado a la vez)
ARCO_NACE, ARCO_MUERE = 0.35, 0.50   # largo al nacer / al morir (fracción de ARCO_H): encogido a 0 quedaba un PUNTO rojo
ARCO_ENTRA, ARCO_SALE = 0.12, 0.35   # fundido de entrada / de salida (fracción de la vida)
GOLPE_DELAY = BADAJO_LAG / 360.0 / BAL_F   # el golpe cae cuando el badajo llega a su extremo
SEP_MIN_PX = 6.0                 # aire mínimo en pantalla entre un arco y la campana (si no: «choque»)


def theta(t):
    return math.radians(BAL_A) * math.cos(2 * math.pi * BAL_F * t)


def alfa_badajo(t):
    return math.radians(BADAJO_B) * math.cos(2 * math.pi * BAL_F * t - math.radians(BADAJO_LAG))


class Campana:
    def __init__(self, lado, escala_pantalla=None, ss=2):
        self.lado, self.ss = lado, ss
        self.N = lado * ss
        self.k = self.N / 1000.0
        esc = escala_pantalla if escala_pantalla else lado / 1080.0
        self.f = 1080.0 * esc / lado                    # px de pantalla por px del lienzo de salida
        self.sig_nube = NUBE_SIGMA_PX / self.f
        self.baja = max(0, int(round(NUBE_BAJA_PX / self.f)))
        der = camino(PERFIL)
        izq = der[::-1] * np.array([-1.0, 1.0])
        boca = bez(*BOCA)
        self.contorno = np.vstack([izq, der[1:], boca[1:-1]]) * CAMPANA_ESC
        self.franja = bez(*FRANJA) * CAMPANA_ESC
        self.brillo = bez(*BRILLO) * CAMPANA_ESC
        a = np.linspace(0, 2 * math.pi, 72, endpoint=False)
        self.argolla = np.stack([np.cos(a), np.sin(a)], 1) * ARGOLLA_R * CAMPANA_ESC
        sep = int(round((SEP_MIN_PX + W_CONTORNO_PX / 2 + W_ROJO_PX / 2) / self.f))
        self.k_sep = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * sep + 1, 2 * sep + 1))

    def P(self, pts):
        return np.round(np.asarray(pts, float) * self.k * F).astype(np.int32)

    def g(self, w_px):
        """grueso en px de PANTALLA → px del lienzo interno (supermuestreado)."""
        return max(1, int(round(w_px / self.f * self.ss)))

    def _a_salida(self, m):
        return cv2.resize(m, (self.lado, self.lado), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0

    @staticmethod
    def _rot(pts, ang):
        c, s = math.cos(ang), math.sin(ang)
        x, y = pts[:, 0], pts[:, 1]
        return np.stack([x * c - y * s, x * s + y * c], 1) + np.array(PIVOTE)

    def m_campana(self, t):
        th = theta(t)
        m = np.zeros((self.N, self.N), np.uint8)
        cv2.polylines(m, [self.P(self._rot(self.contorno, th))], True, 255, self.g(W_CONTORNO_PX), cv2.LINE_AA, SH)
        cv2.polylines(m, [self.P(self._rot(self.argolla, th))], True, 255, self.g(W_DETALLE_PX), cv2.LINE_AA, SH)
        for pts in (self.franja, self.brillo):
            cv2.polylines(m, [self.P(self._rot(pts, th))], False, 255, self.g(W_DETALLE_PX), cv2.LINE_AA, SH)
        bc = self._rot(np.array([[0.0, BADAJO_Y * CAMPANA_ESC]]), th + alfa_badajo(t))[0]
        c = tuple(int(v) for v in self.P(bc))
        cv2.circle(m, c, int(round(BADAJO_R * CAMPANA_ESC * self.k * F)), 255, -1, cv2.LINE_AA, SH)
        return m

    def arcos(self, t):
        """[(puntos, lado, opacidad)] de los arcos vivos en t (golpes desde antes del 1.er cuadro: arranca ya sonando).
        Nace con ARCO_NACE del largo y entra con fundido; muere bajando a ARCO_MUERE del largo con fundido. ⛔ v2 (28-10):
        un arco que se ACORTA hasta 0 sin fundido queda unos cuadros como un PUNTO rojo suelto (el grueso de 12,6 px
        pesa más que el largo) → nunca baja de la mitad y el que se apaga es el alfa."""
        out = []
        per = 1.0 / (2 * BAL_F)
        k0 = int(math.floor((t - ARCO_VIDA - GOLPE_DELAY) / per)) - 1
        for k in range(k0, k0 + int(ARCO_VIDA / per) + 4):
            u = (t - (k * per + GOLPE_DELAY)) / ARCO_VIDA
            if not 0.0 < u < 1.0:
                continue
            op = float(sstep(0.0, ARCO_ENTRA, u)) * (1.0 - float(sstep(1.0 - ARCO_SALE, 1.0, u)))
            if op < 0.02:
                continue
            h = (ARCO_H * (ARCO_NACE + (1.0 - ARCO_NACE) * float(sstep(0.0, 0.22, u)))
                 * (1.0 - (1.0 - ARCO_MUERE) * float(sstep(0.60, 1.0, u))))
            r = ARCO_R0 + (ARCO_R1 - ARCO_R0) * (1.0 - (1.0 - u) ** 2)
            lado = -1 if k % 2 == 0 else 1        # golpe par: la boca está a la izquierda (θ = +A)
            a0 = -ARCO_INCL if lado > 0 else math.pi + ARCO_INCL
            ph = np.linspace(a0 - h, a0 + h, max(8, int(math.degrees(2 * h))))
            out.append((np.stack([ARCO_C[0] + r * np.cos(ph), ARCO_C[1] + r * np.sin(ph)], 1), lado, op))
        return out

    def m_rojo(self, t):
        """cobertura × opacidad de cada arco (máximo entre arcos: uno que se apaga no borra al de al lado)."""
        m = np.zeros((self.N, self.N), np.uint8)
        capa = np.zeros_like(m)
        for pts, _, op in self.arcos(t):
            capa[:] = 0
            cv2.polylines(capa, [self.P(pts)], False, int(round(255 * op)), self.g(W_ROJO_PX), cv2.LINE_AA, SH)
            np.maximum(m, capa, out=m)
        return m

    def _uno(self, t):
        mc_hi = self.m_campana(t)
        mr_hi = self.m_rojo(t)
        # umbral bajo: un arco a medio fundido también cuenta como choque
        choque = int(np.count_nonzero((mr_hi > 20) & (cv2.dilate((mc_hi > 127).astype(np.uint8), self.k_sep) > 0)))
        mc, mr = self._a_salida(mc_hi), self._a_salida(mr_hi)
        union = np.maximum(mc, mr)
        nube = np.minimum(1.0, cv2.GaussianBlur(union, (0, 0), self.sig_nube) * NUBE_GAIN) * NUBE_OP
        if self.baja:
            nube = np.vstack([np.zeros((self.baja, self.lado), np.float32), nube[:-self.baja]])
        C = np.zeros((self.lado, self.lado, 3), np.float32)
        A = np.zeros((self.lado, self.lado), np.float32)
        for m, col in ((nube, NUBE_COLOR), (mc, BLANCO), (mr, ROJO)):
            C = C * (1 - m[..., None]) + (np.array(col, np.float32) / 255.0)[None, None, :] * m[..., None]
            A = A * (1 - m) + m
        return np.dstack([C, A]), mc, mr, choque

    def cuadro(self, t, fps):
        """RGBA PREMULTIPLICADO float32 0-1 (lado×lado×4) con desenfoque de movimiento + medidas del cuadro."""
        acc, sb, sr, ch = None, 0.0, 0.0, 0
        for j in range(SUBCUADROS):
            ts = t + ((j + 0.5) / SUBCUADROS - 0.5) * OBTURADOR / fps
            pm, mc, mr, c = self._uno(ts)
            acc = pm if acc is None else acc + pm
            sb += float(mc.sum())
            sr += float(mr.sum())
            ch = max(ch, c)
        return acc / SUBCUADROS, sr / max(sb, 1e-6), ch


def render(out, a):
    if out.exists() and not a.forzar:
        raise SystemExit(f"!! ya existe {out} (usar --forzar)")
    side = out.with_name(out.name + ".json")
    if side.exists():
        side.unlink()
    lado, fps = a.lado, a.fps
    esc = a.escala_pantalla or lado / 1080.0
    dib = Campana(lado, esc)
    nf = int(round(a.dur * fps))
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
           "-s", f"{lado}x{lado}", "-r", str(fps), "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:"
                  "colorspace=bt709:range=tv",
           "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-an", str(out)]
    union = np.zeros((lado, lado), np.float32)
    borde, ratios, choque, vacios = 0.0, [], 0, []
    e = 2
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_WINDOW)
    try:
        for i in range(nf):
            pm, rr, ch = dib.cuadro(i / fps, fps)
            if not a.sin_pop:
                pm = pop(pm, i, lado)
            al = pm[..., 3]
            union = np.maximum(union, al)
            borde = max(borde, float(al[:e].max()), float(al[-e:].max()), float(al[:, :e].max()),
                        float(al[:, -e:].max()))
            ratios.append(rr)
            choque = max(choque, ch)
            if (i >= 3 or a.sin_pop) and al.max() < 0.98:
                vacios.append(i)
            pr.stdin.write(a_rgba8(pm).tobytes())
        pr.stdin.close()
        if pr.wait() != 0:
            raise RuntimeError("ffmpeg falló")
    except BaseException:
        try:
            pr.kill()
            pr.wait(timeout=10)
        except Exception:
            pass
        try:
            if out.exists():
                out.unlink()
        except OSError:
            pass
        raise
    ys, xs = np.nonzero(union >= 8 / 255.0)
    bbox = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else None
    med = medir(decod_rgba(out, 1.0, lado))
    pb = probe(out)
    borde8 = int(round(borde * 255))
    info = {"script": "dibujo_campana.py", "lado": lado, "fps": fps, "dur": round(nf / fps, 3), "cuadros": nf,
            "escala_pantalla": round(esc, 4), "medido": med,
            "bbox_visible": bbox, "bbox_nota": "x0,y0,x1,y1 en px del lienzo (unión de todos los cuadros, alfa >= 8)",
            "borde_alfa_max": borde8, "choque_px": choque, "cuadros_vacios": vacios,
            "rojo_sobre_blanco": {"medio": round(float(np.mean(ratios)), 3), "max": round(float(np.max(ratios)), 3)},
            "probe": pb, "sha1": sha1(out), "bytes": out.stat().st_size}
    fallas = []
    if borde8 > 0:
        fallas.append(f"el dibujo toca el borde del lienzo (alfa {borde8}/255): se cortaría")
    if choque:
        fallas.append(f"un arco rojo pisa la campana ({choque} px)")
    if vacios:
        fallas.append(f"cuadros sin dibujo entero: {vacios[:8]}")
    info["ok"] = not fallas
    info["fallas"] = fallas
    side.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"ok {out} · {lado}px · {fps} fps · {info['dur']} s · {pb.get('codec_name')}/{pb.get('profile')} "
          f"{pb.get('pix_fmt')} {pb.get('color_space')}/{pb.get('color_primaries')}/{pb.get('color_transfer')} · blanco "
          f"{med.get('blanco', {}).get('dif_max', '—')} · rojo {med.get('rojo', {}).get('dif_max', '—')} · rojo/blanco "
          f"{info['rojo_sobre_blanco']['medio']} (máx {info['rojo_sobre_blanco']['max']}) · visible {bbox} · borde "
          f"{borde8} · choque {choque}")
    for f_ in fallas:
        print("!!", f_)
    return out, not fallas


TIEMPOS_TIRA = (1 / 30, 0.40, 0.50, 0.60, 1.30, 2.15)   # pop · extremo izq. · centro · extremo der. · medio · final


def cuadros_y_tira(out, a):
    lado = a.lado
    dur = int(round(a.dur * a.fps)) / a.fps
    tiempos = [min(t, dur - 1.0 / a.fps) for t in TIEMPOS_TIRA]
    fondos = (40, 205, 255)
    filas = {f: [] for f in fondos}
    tl = lado if lado <= 540 else lado // 2
    if a.cuadros:
        Path(a.cuadros).mkdir(parents=True, exist_ok=True)
    for t in tiempos:
        img = decod_rgba(out, t, lado)
        if img is None:
            continue
        al = img[..., 3:4].astype(np.float32) / 255.0
        for fondo in (90,) + fondos:
            comp = (img[..., :3].astype(np.float32) * al + fondo * (1 - al)).astype(np.uint8)[..., ::-1]
            if fondo == 90:
                if a.cuadros:
                    cv2.imwrite(str(Path(a.cuadros) / f"{out.stem}-t{t:.2f}.jpg"), comp,
                                [cv2.IMWRITE_JPEG_QUALITY, 92])
            else:
                filas[fondo].append(cv2.resize(comp, (tl, tl), interpolation=cv2.INTER_AREA))
    if a.tira and filas[fondos[0]]:
        n = len(filas[fondos[0]])
        hoja = np.full((len(fondos) * (tl + 6), n * (tl + 6), 3), 128, np.uint8)
        for r, fondo in enumerate(fondos):
            for i, t_ in enumerate(filas[fondo]):
                hoja[r * (tl + 6):r * (tl + 6) + tl, i * (tl + 6):i * (tl + 6) + tl] = t_
        Path(a.tira).parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(a.tira), hoja, [cv2.IMWRITE_JPEG_QUALITY, 90])
        print("tira:", a.tira, "· t =", ", ".join(f"{t:.2f}" for t in tiempos))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="salida .mov")
    ap.add_argument("--lado", type=int, default=400, help="px del lienzo cuadrado = px en pantalla (overlay_alfa)")
    ap.add_argument("--dur", type=float, default=2.2, help="s (1,0-2,2; overlay_alfa lo corta en su --hasta)")
    ap.add_argument("--fps", type=int, default=30, help="el del video donde se pega (ffprobe)")
    ap.add_argument("--escala-pantalla", type=float, default=None,
                    help="ancho en pantalla / 1080 (default lado/1080 = pegado a tamaño nativo con overlay_alfa)")
    ap.add_argument("--sin-pop", action="store_true")
    ap.add_argument("--tira", help="hoja de contacto JPG (sobre gris oscuro, gris claro y blanco)")
    ap.add_argument("--cuadros", help="carpeta de JPG sobre gris medio para leer_frames")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args(argv)
    if not 1.0 <= a.dur <= 2.2:
        raise SystemExit("!! --dur entre 1,0 y 2,2 s (tope de b-roll de código)")
    if not 240 <= a.lado <= 1080 or a.lado % 2:
        raise SystemExit("!! --lado par, entre 240 y 1080")
    if a.escala_pantalla is not None and not 0.15 <= a.escala_pantalla <= 1.0:
        raise SystemExit("!! --escala-pantalla entre 0,15 y 1,0")
    if not 12 <= a.fps <= 60:
        raise SystemExit("!! --fps entre 12 y 60")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    _, ok = render(out, a)
    if a.tira or a.cuadros:
        cuadros_y_tira(out, a)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
