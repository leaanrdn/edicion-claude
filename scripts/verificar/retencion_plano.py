# -*- coding: utf-8 -*-
"""¿El plano RETIENE? — FOCO × ACCIÓN DEL FOCO, medidos sobre el tramo que se usa.

    python scripts/verificar/retencion_plano.py R64 c4                 # los beats de <pieza>/edit/storyboard.json
    python scripts/verificar/retencion_plano.py --lista <cal.json>     # [{clip,in,dur,label}] para calibrar

Criterio de Leandro (2026-09-24, R64-c4): un plano se va si tiene *«mucho espacio sin elementos
protagonistas (punto focal atractivo) + poco movimiento (sin moverse, sin acción)»*.
Es un PRODUCTO, no una suma: foco sin acción muere (la señora de espaldas mirando la tele) y
acción sin foco también (un cuerpo entero perdido en un comedor).

Las tres medidas (sobre K instantes repartidos en [in, in+dur]):
  FOCO    % del cuadro que ocupa el objeto principal — máscara de saliencia rembg `u2netp`
          (sirve para persona Y para 3D; el modelo de persona no ve una cabeza de partículas).
  ACCIÓN  movimiento DENTRO de la máscara, después de restarle el movimiento de cámara
          (mediana del flujo del fondo). Farneback a 270×480 entre dos cuadros separados 2/fps.
          Así «la tele parpadea» y «la cámara tiembla» no cuentan — el promedio de |Δpíxel| sí los
          contaba: la señora daba 8,6, más que la mujer de los cajones.
  ARRANQUE  acción del primer tercio del tramo vs. el resto (¿pasa algo apenas entra?).
⚠ PROTOTIPO — AVISO, NO GATE. Calibrado 2026-09-24 contra `analisis/retencion/calibracion-r64-c4.json`
(28 planos de c4, 4 rechazados por Leandro):
  · atrapa los 3 rechazos que encajan con el criterio: señora 0,04 · hombre del café 0,08 · mujer que
    se despierta 0,06 (acción 1,21 pero ARRANQUE 0,12: quieta al entrar). Umbral provisorio: <0,10 = mirar.
  · NO atrapa la biblioteca (1,53) y está bien: mirada, cierra el libro y se toca la sien — foco y acción
    de sobra. Su rechazo fue por OTRO motivo (Leandro no lo dijo). No se fuerza el instrumento a verlo.
  · marca además 4 no rechazados (MER1 0,01 · maqueta del cierre 0,04 · mujer de la mesada 0,09 ·
    sentada en la cama 0,07): pendientes de veredicto — «no marcado» no es «aprobado».
  · FOCO falla en 3D difuso (niebla 0 %, túnel 8 %): u2netp no encuentra objeto en una textura.
  · ✅ Y NO HACE FALTA QUE LO ENCUENTRE: la niebla retiene por OTRA vía (Leandro, 24-09) — *«no se
    entiende qué es; al haber movimiento hacia adelante juega con la TENSIÓN, retiene; al final se ve un
    cerebro»*. Medida: AVANCE (zoom de cámara %/s). Niebla 25 · túnel 10 · estómago 57 · cerebros 41;
    los tres rechazos por quietud 0-1. Regla: retiene si foco×acción ≥ 0,10 **o** avance ≥ 3 %/s.
  · COLOR (viveza Hasler-Süsstrunk, ΔE foco/fondo, saturación relativa, luma, contraste) se imprime
    pero NO entra al veredicto: sobre estos 28 ninguna medida separa. Faltan rechazos por color.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
K = 6          # instantes por plano
W, H = 270, 480


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _sesion():
    from rembg import new_session
    return new_session("u2netp")


def _mascara(sess, bgr):
    from rembg import remove
    from PIL import Image
    im = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    a = np.asarray(remove(im, session=sess, only_mask=True), dtype=np.float32) / 255.0
    return cv2.resize(a, (W, H)) > 0.5


def _color(bgr, m):
    """COLOR del cuadro, sin tokens (todo numérico):
      vivo     colorfulness de Hasler-Süsstrunk (2003): ~15 apagado · ~33 medio · ~60+ muy vivo
      dE       distancia de color Lab entre el FOCO y el FONDO: cuánto se despega el sujeto
      sat_rel  saturación del foco − saturación del fondo (el color llama al foco o al fondo)
      luma     brillo medio 0-255 · rms  contraste de luminancia (desvío de la luma)"""
    f = bgr.astype(np.float32)
    B, G, R = f[..., 0], f[..., 1], f[..., 2]
    rg, yb = R - G, 0.5 * (R + G) - B
    vivo = float(np.hypot(rg.std(), yb.std()) + 0.3 * np.hypot(rg.mean(), yb.mean()))
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
    lum = lab[..., 0] * 100 / 255
    if m.sum() > 50 and (~m).sum() > 50:
        dE = float(np.linalg.norm(lab[m].mean(0) - lab[~m].mean(0)) * 100 / 255)
        sat_rel = float(hsv[..., 1][m].mean() - hsv[..., 1][~m].mean())
    else:
        dE, sat_rel = 0.0, 0.0
    return {"vivo": vivo, "dE": dE, "sat_rel": sat_rel,
            "luma": float(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).mean()), "rms": float(lum.std())}


def medir(sess, clip, t_in, dur):
    c = cv2.VideoCapture(str(clip))
    fps = c.get(cv2.CAP_PROP_FPS) or 24
    n = int(c.get(cv2.CAP_PROP_FRAME_COUNT))
    fin = min(t_in + dur, (n - 3) / fps)
    ts = np.linspace(t_in + 0.05, max(t_in + 0.06, fin - 0.1), K)
    focos, acciones, colores, escalas = [], [], [], []
    for t in ts:
        f0 = int(t * fps)
        c.set(cv2.CAP_PROP_POS_FRAMES, f0)
        ok0, a = c.read()
        c.set(cv2.CAP_PROP_POS_FRAMES, f0 + 2)
        ok1, b = c.read()
        if not (ok0 and ok1):
            continue
        a, b = cv2.resize(a, (W, H)), cv2.resize(b, (W, H))
        m = _mascara(sess, a)
        focos.append(m.mean())
        colores.append(_color(a, m))
        g0, g1 = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
        fl = cv2.calcOpticalFlowFarneback(g0, g1, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        # Cámara = transformación de similitud (traslación+escala+rotación) ajustada sobre el FONDO.
        # Restar sólo la mediana no cancela un push-in (el zoom empuja los píxeles hacia afuera):
        # la biblioteca de R64-c4, un push-in lento, medía 2,55 de «acción».
        fondo = ~m
        yy, xx = np.mgrid[0:H, 0:W]
        pts = np.stack([xx, yy], axis=2).astype(np.float32)
        sel = fondo[::4, ::4]
        p0 = pts[::4, ::4][sel]
        p1 = p0 + fl[::4, ::4][sel]
        A = None
        if len(p0) > 30:
            A, _ = cv2.estimateAffinePartial2D(p0, p1, method=cv2.RANSAC, ransacReprojThreshold=1.0)
        # escala por cuadro de la cámara: >1 = avanza (push-in / dolly adelante). Sobre TODO el
        # cuadro, no sólo el fondo: en un viaje hacia adelante no hay «fondo» quieto.
        Ag, _ = cv2.estimateAffinePartial2D(pts[::4, ::4].reshape(-1, 2),
                                            (pts + fl)[::4, ::4].reshape(-1, 2),
                                            method=cv2.RANSAC, ransacReprojThreshold=2.0)
        if Ag is not None:
            escalas.append(float(np.hypot(Ag[0, 0], Ag[1, 0])))
        if A is not None:
            pred = pts @ A[:, :2].T + A[:, 2] - pts
        else:
            pred = np.zeros_like(fl)
        res = np.linalg.norm(fl - pred, axis=2)
        acciones.append(res[m].mean() if m.sum() > 50 else 0.0)
    if not focos:
        return None
    foco, acc = float(np.mean(focos)), float(np.mean(acciones))
    tercio = max(1, len(acciones) // 3)
    arranque = float(np.mean(acciones[:tercio]))
    # El plano vale lo que su tramo MÁS QUIETO: uno que arranca quieto no se salva por lo que pasa
    # después (la mujer que se despierta: acción 1,23, arranque 0,12).
    col = {k: float(np.mean([c[k] for c in colores])) for k in colores[0]}
    # TENSIÓN → REVELACIÓN (Leandro, 2026-09-24, sobre la niebla de c4: *«no se entiende qué es; al
    # haber movimiento hacia adelante, juega con la tensión, retiene; al final se ve un cerebro»*).
    # avance = % de zoom de cámara por segundo (escala por cuadro, 2 cuadros de separación).
    # revela = foco del último tercio − foco del primero (aparece algo que se entiende).
    avance = (float(np.mean(escalas)) - 1.0) * fps / 2 * 100 if escalas else 0.0
    revela = float(np.mean(focos[-tercio:]) - np.mean(focos[:tercio]))
    tension = avance >= 3.0
    score = foco * min(acc, arranque)
    return {"foco": foco, "accion": acc, "arranque": arranque, "score": score,
            "avance": avance, "revela": revela, "tension": tension, **col}


LECTURA = 0.6      # s que tarda el espectador en captar el punto focal
PASO = 3           # cuadros entre muestras de la serie de eventos


def eventos(sess, clip, t_in, dur):
    """⛔ NO VALIDADO — FALLA (24-09): el umbral es RELATIVO a la mediana del propio clip, así que un
    clip que se mueve todo el tiempo (viaje por el vaso, gota) no tiene «picos» y sale como el más
    muerto. Lo que SÍ contesta esta pregunta es `leer_frames.py --video` (Gemini con el tramo como
    video): la cama → «no pasa nada, 2,4 s sin cambios», igual que Leandro. Se imprime, no decide.
    TIEMPO MUERTO (Leandro, 24-09, sobre la sentada en la cama): *«el espectador, una vez que captó
    el punto focal, esperaba que suceda algo y no sucedía, incluso lo más mínimo»*.
    Serie de movimiento del SUJETO (flujo residual dentro de la máscara, sin la cámara) cada PASO
    cuadros; un EVENTO es una muestra que supera 1,6× la mediana de la serie y ≥0,6 px (un gesto, no el
    ruido). Devuelve el tramo más largo SIN evento después de LECTURA, y cuándo llega el primero."""
    c = cv2.VideoCapture(str(clip))
    fps = c.get(cv2.CAP_PROP_FPS) or 24
    f0, f1 = int(t_in * fps), int(min(t_in + dur, (c.get(cv2.CAP_PROP_FRAME_COUNT) - 2) / fps) * fps)
    c.set(cv2.CAP_PROP_POS_FRAMES, f0)
    frames = []
    for _ in range(f0, f1):
        ok, im = c.read()
        if not ok:
            break
        frames.append(cv2.resize(im, (W, H)))
    if len(frames) < PASO * 3:
        return {"muerto": dur, "primer_evento": dur}
    m = _mascara(sess, frames[len(frames) // 2])
    serie = []
    for k in range(0, len(frames) - PASO, PASO):
        g0 = cv2.cvtColor(frames[k], cv2.COLOR_BGR2GRAY)
        g1 = cv2.cvtColor(frames[k + PASO], cv2.COLOR_BGR2GRAY)
        fl = cv2.calcOpticalFlowFarneback(g0, g1, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        cam = np.median(fl[~m], axis=0) if (~m).sum() > 200 else np.zeros(2)
        res = np.linalg.norm(fl - cam, axis=2)
        serie.append(res[m].mean() if m.sum() > 50 else res.mean())
    serie = np.array(serie)
    umbral = max(0.6, 1.6 * float(np.median(serie)))
    t = np.arange(len(serie)) * PASO / fps
    ev = t[serie >= umbral]
    primer = float(ev[0]) if len(ev) else dur
    marcas = [LECTURA] + [x for x in ev if x > LECTURA] + [len(frames) / fps]
    muerto = float(max(np.diff(marcas))) if len(marcas) > 1 else dur
    return {"muerto": muerto, "primer_evento": primer}


def beats_de_storyboard(tanda, pieza):
    sb_p = _dlx(tanda, True) / pieza / "edit" / "storyboard.json"
    sb = json.loads(sb_p.read_text(encoding="utf-8"))
    root = Path(sb["root"])
    bs = sb["beats"]
    out = []
    for i, b in enumerate(bs):
        dur = (bs[i + 1]["t"] - b["t"]) if i + 1 < len(bs) else 2.8
        clip = Path(b["clip"]) if Path(b["clip"]).is_absolute() else root / b["clip"]
        out.append({"t": b["t"], "clip": str(clip), "in": float(b.get("in", 0.0)), "dur": dur})
    return out


def main():
    a = sys.argv[1:]
    if a and a[0] == "--lista":
        items = json.loads(Path(a[1]).read_text(encoding="utf-8"))
    elif len(a) == 2:
        items = beats_de_storyboard(a[0], a[1])
    else:
        sys.exit(__doc__)
    sess = _sesion()
    filas = []
    for it in items:
        r = medir(sess, it["clip"], it["in"], it["dur"])
        if r is None:
            print(f"!! no pude leer {it['clip']}")
            continue
        r.update(eventos(sess, it["clip"], it["in"], it["dur"]))
        r.update(it)
        filas.append(r)
    filas.sort(key=lambda r: r["score"])
    print(f"{'score':>6} {'foco':>5} {'acción':>6} {'arranq':>6} {'avance':>6} {'revela':>6} │ {'vivo':>5} {'dE':>5} {'satrel':>6} {'luma':>5} {'rms':>5}  {'label':8} plano")
    for r in filas:
        lab = r.get("label", "")
        t = f"{r['t']:5.2f} " if "t" in r else ""
        print(f"{r['score']:6.2f} {r['foco']*100:4.0f}% {r['accion']:6.2f} {r['arranque']:6.2f} "
              f"{r['avance']:5.1f}% {r['revela']*100:+5.0f}% │ "
              f"{r['vivo']:5.1f} {r['dE']:5.1f} {r['sat_rel']:6.1f} {r['luma']:5.0f} {r['rms']:5.1f}  "
              f"{lab:8} {t}{Path(r['clip']).name[:40]}")
    print("\n  VEREDICTO  retiene = foco×acción ≥ 0,10 (protagonista que hace algo)  O  avance ≥ 3 %/s (tensión)")
    for r in filas:
        via = "foco+acción" if r["score"] >= 0.10 else ("tensión" if r["tension"] else "")
        if not via:
            lab = f"  [{r['label']}]" if r.get("label") else ""
            print(f"  ⚠ MIRAR   {r.get('t', 0):5.2f}  {Path(r['clip']).name[:50]}{lab}")
    print("\n  TIEMPO MUERTO (después de captar el foco, sin que pase nada)  —  orden de peor a mejor")
    for r in sorted(filas, key=lambda r: -r["muerto"]):
        lab = f"[{r['label']}]" if r.get("label") else ""
        print(f"  {r['muerto']:4.2f} s muerto de {r['dur']:4.2f} · 1er evento {r['primer_evento']:4.2f} s · "
              f"viveza {r['vivo']:4.1f}  {lab:9} {Path(r['clip']).name[:44]}")
    labs = [r for r in filas if r.get("label") in ("rechazo", "ok")]
    if labs:
        print("\n  medida   rechazados (media)   aceptados (media)   ¿separa?")
        for k in ("vivo", "dE", "sat_rel", "luma", "rms"):
            rj = [r[k] for r in labs if r["label"] == "rechazo"]
            ok = [r[k] for r in labs if r["label"] == "ok"]
            sep = "sí (todos debajo)" if max(rj) < min(ok) else ("sí (todos arriba)" if min(rj) > max(ok) else "no")
            print(f"  {k:8} {np.mean(rj):10.1f} [{min(rj):.0f}-{max(rj):.0f}]  {np.mean(ok):8.1f} [{min(ok):.0f}-{max(ok):.0f}]   {sep}")
    labs = [r for r in filas if r.get("label") in ("rechazo", "ok")]
    if labs:
        rej = [r["score"] for r in labs if r["label"] == "rechazo"]
        ok = [r["score"] for r in labs if r["label"] == "ok"]
        print(f"\nrechazados: max {max(rej):.2f} · aceptados: min {min(ok):.2f} → "
              + ("SEPARA" if max(rej) < min(ok) else
                 f"NO separa ({sum(o <= max(rej) for o in ok)} aceptados por debajo del peor rechazado)"))


if __name__ == "__main__":
    main()
