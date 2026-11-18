# -*- coding: utf-8 -*-
"""micro_plano.py — GATE del cierre (10-10, H22 ad6 «corte bug»): ningún PLANO del entregable dura < 0,3 s.

    python scripts/verificar/micro_plano.py <proy> <adN> [--video X] [--sin-scene]   # gate: timeline real + scene-detect
    python scripts/verificar/micro_plano.py --video X.mp4                              # sólo scene-detect (completos, reportes)
    (rc 0 verde · rc 1 ROJO · NO declarable. <proy> relativo a Downloads o absoluto)

POR QUÉ: `plan_broll` ponía el fin del último cutaway en el borde de la VOZ y el motor termina el video en voz + cola:
quedaban 1-4 cuadros de a-roll DESPUÉS del último cutaway (flash). `bordes_broll` mide que el b-roll calce en SUS bordes y
`cuadro_intruso` sólo mira costuras de tomas: nadie medía el largo del plano que queda.
Plano = tramo entre dos cortes VISIBLES contando el inicio y el fin del video. Cortes: bordes de los tramos de
`bordes_broll.tramos` (split.json + cutaways del job + compose) y cortes de toma de `timeline.json` que NO caen dentro de
un cutaway full (ahí no se ven). Largo del video = el del mp4 entregable. Sin excepción por enumeración: el piso es 0,3 s.
Confirmación con scene-detect de ffmpeg (`select='gt(scene,0.25)',showinfo`): los cortes detectados a < 0,3 s entre sí o
del inicio/fin; los pares que son la LUZ del fx (mismo flash: ráfaga de cuadros contiguos) se fusionan en uno. En el modo
gate un micro-plano que sólo ve scene-detect se AVISA (⚠); sólo el de timeline pone rojo.

18-11 (H77 ad3 «corte bug en 0:41», Leandro): el corte de una PAUSA INTERNA recortada (timeline `removed` con s > 0) también
es un corte visible si la pose salta — y no estaba en la lista: 7 cuadros (V2) y 1 cuadro (V3 entregado, 41,800 s) de otra
pose antes de la costura pasaron verdes (scene-detect no lo ve: el salto da ≈ 13,8 de luma, bajo 0,25; `cuadro_intruso`
sólo ve A→B→A y esto es A→B→C). Ahora `cortes_timeline(e, dur, video)` suma cada pausa interna cuyo cuadro SALTA
(luma media abs 108×192 ≥ max(4, 3 × la mediana de ±0,5 s)) y el rojo lleva su MUESTRA sola (tira de cuadros consecutivos,
`Downloads/MUESTRA-<T>-<pieza>-micro_plano.png`, nunca pisa una). Apagar sólo esto: `--sin-pausas`.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
PISO = 0.3
TOL = 0.004
POSE_MIN = 4.0      # luma media abs (108×192) de un salto de pose visible: ad3 V3 13,8; cuerpo que habla ≈ 1-2
POSE_REL = 3.0      # … y ≥ 3× el movimiento normal de ese tramo (mediana de ±0,5 s sin el salto)
CORTE_LUMA = 20.0   # ≥ esto es un corte de plano (otro clip), no cuenta para la mediana


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def dur_video(v):
    """duración del STREAM de video (no del contenedor, que puede traer audio más largo)."""
    for args in (["-select_streams", "v:0", "-show_entries", "stream=duration"], ["-show_entries", "format=duration"]):
        try:
            o = subprocess.run(["ffprobe", "-v", "error", *args, "-of", "csv=p=0", str(v)],
                               capture_output=True, text=True, timeout=60).stdout.strip().splitlines()
            if o and o[0] not in ("", "N/A"):
                return float(o[0])
        except (ValueError, subprocess.SubprocessError):
            pass
    return None


def scene_cortes(v, umbral=0.25, desde=None, hasta=None):
    """tiempos (s) de cambio de escena de ffmpeg. Ráfagas de cuadros contiguos (≤ 0,12 s, p. ej. la luz del fx) = UN corte."""
    pre = []
    if desde is not None:
        pre += ["-ss", f"{max(0.0, desde):.3f}"]
    if hasta is not None:
        pre += ["-t", f"{hasta - (desde or 0):.3f}"]
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *pre, "-i", str(v), "-an", "-vf",
                        f"scale=270:480,select='gt(scene,{umbral})',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    ts = [float(m.group(1)) + (desde or 0) for m in re.finditer(r"pts_time:([\d.]+)", r.stderr)]
    out = []
    for t in ts:
        if t - (desde or 0) < 0.07:      # el 1.er cuadro puntúa alto sin ser un corte
            continue
        if out and t - out[-1] <= 0.12:
            continue
        out.append(round(t, 3))
    return out


def micros_de_cortes(cortes, dur, piso=PISO):
    """[(t0, t1)] de los planos < piso entre cortes consecutivos, contando 0 y `dur`."""
    pts = [0.0] + sorted(c for c in cortes if TOL < c < dur - TOL) + [dur]
    return [(round(a, 3), round(b, 3)) for a, b in zip(pts, pts[1:]) if b - a < piso - TOL]


def cortes_pausa(tl):
    """[(t, toma)] del corte de cada PAUSA INTERNA recortada (`removed` con s > 0, antes de a1) en el tiempo del
    entregable: out0 + lo que quedó de la toma antes de la pausa (mismo `remap` que build.py)."""
    o = float(tl.get("prefijo_s") or 0.0)
    out = []
    for t in tl.get("takes", []):
        rm = []
        for s, e_ in sorted((float(s), float(e_)) for s, e_ in (t.get("removed") or [])):
            if rm and s <= rm[-1][1] + 1e-6:
                rm[-1] = (rm[-1][0], max(rm[-1][1], e_))
            else:
                rm.append((s, e_))
        a1 = float(t.get("a1") or 0.0)
        for s, _ in rm:
            if s <= 0.0 or s >= a1:
                continue
            antes = sum(min(e2, s) - s2 for s2, e2 in rm if s2 < s)
            out.append((round(float(t.get("out0", 0)) + o + s - antes, 3), str(t.get("m") or t.get("i"))))
    return out


def difs_luma(v, fps=30):
    """d[k] = luma media abs entre el cuadro k y el k-1 (108×192, gris) de todo el video."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(v), "-vf", f"fps={fps},scale=108:192,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8)[: len(raw) // (108 * 192) * 108 * 192].reshape(-1, 192, 108).astype(np.float32)
    d = np.zeros(len(f), np.float32)
    if len(f) > 1:
        d[1:] = np.abs(f[1:] - f[:-1]).mean(axis=(1, 2))
    return d


def salto_pose(d, t, fps=30, otros=()):
    """¿el cuadro del corte en `t` SALTA? → (sí/no, valor, base). Mira k-1..k+1 (el corte cae ±1 cuadro) SIN los cuadros
    de los `otros` cortes (H77 ad2 53,08: la pausa a 0,6 cuadros de la costura tomaba el salto de la costura)."""
    import numpy as np
    k = int(round(t * fps))
    if k < 1 or k >= len(d):
        return False, 0.0, 0.0
    fuera = {int(round(c * fps)) for c in otros}
    ven = [float(d[j]) for j in range(max(1, k - 1), min(len(d), k + 2)) if j not in fuera]
    if not ven:
        return False, 0.0, 0.0
    v = max(ven)
    zona = [float(d[j]) for j in range(max(1, k - fps // 2), min(len(d), k + fps // 2 + 1))
            if abs(j - k) > 2 and d[j] < CORTE_LUMA]
    base = float(np.median(zona)) if zona else 1.0
    return v >= max(POSE_MIN, POSE_REL * base), v, base


def cortes_timeline(e, dur, video=None, detalle=None):
    """cortes VISIBLES según la composición real. → (cortes, descripcion)
    `video`: además, el corte de cada pausa interna recortada cuya pose SALTA (18-11); `detalle` {t: texto} los nombra."""
    import bordes_broll as BB
    tr, _ = BB.tramos(e)
    full = [(a, b) for a, b, m in tr if m == "full"]
    cortes = []
    # 11-10 (H21 ad1, falso positivo 4.333-4.400): un plano `full` de split.json es OPACO y va ENCIMA de compose.json (inserts +
    # pip): los bordes de capas de compose que caen DENTRO de él no se ven. Los de split.json son los de más arriba (siempre visibles).
    sj_planos = set()
    full_split = []
    try:
        for p in json.loads((e / "split.json").read_text(encoding="utf-8")).get("planos", []):
            sj_planos.add((round(float(p["t0"]), 2), round(float(p["t1"]), 2)))
            if p.get("modo") == "full":
                full_split.append((float(p["t0"]), float(p["t1"])))
    except (OSError, ValueError, KeyError):
        pass
    tapado = lambda t: any(a + TOL < t < b - TOL for a, b in full_split)  # noqa: E731
    for a, b, m in tr:
        if (round(a, 2), round(b, 2)) in sj_planos:      # plano de split.json: sus bordes se ven
            cortes += [a, b]
        else:                                            # capa de compose / cutaway del job: sólo si NO la tapa un full de split
            cortes += [t for t in (a, b) if not tapado(t)]
    try:
        tl = json.loads((e / "timeline.json").read_text(encoding="utf-8"))
        o = float(tl.get("prefijo_s") or 0.0)
        for t in tl.get("takes", []):
            x = float(t.get("out0", 0)) + o
            if x > 0.05 and not any(a + TOL < x < b - TOL for a, b in full):
                cortes.append(x)
        if video is not None:
            d_ = difs_luma(video)
            otros = list(cortes)
            for x, toma in cortes_pausa(tl):
                if x <= 0.05 or x >= dur - TOL or any(a + TOL < x < b - TOL for a, b in full):
                    continue
                si, val, base = salto_pose(d_, x, otros=otros)
                if si:
                    cortes.append(x)
                    if detalle is not None:
                        detalle[round(x, 3)] = f"pausa interna de {toma[:28]}: la pose salta {val:.1f} (normal {base:.1f})"
    except (OSError, ValueError):
        pass
    # dedupe (un b-roll que sale donde entra otro = UN corte)
    cs = []
    for c in sorted(cortes):
        if not cs or c - cs[-1] > TOL:
            cs.append(round(c, 3))
    return cs


def tira_rojos(v, micros, proy, ad, fps=30, maximo=4, out=None):
    """MUESTRA sola del rojo (18-11): por cada micro-plano, 6 cuadros CONSECUTIVOS (2 antes · el plano · 1-2 después),
    «cuadro N · t s» arriba. Nombre libre de `muestra_rojo.salida_libre` (nunca pisa una MUESTRA)."""
    import muestra_rojo as MR
    from hoja_contacto import hoja_contacto
    items = []
    for t0, t1 in micros[:maximo]:
        k0, k1 = int(round(t0 * fps)), int(round(t1 * fps))
        ks = sorted({k for k in (k0 - 2, k0 - 1, k0, k1 - 1, k1, k1 + 1) if k >= 0})
        while len(ks) < 6:
            ks.append(ks[-1] + 1)
        # -ss justo ANTES del pts del cuadro k (con +0,001 ffmpeg daba el k+1: la tira corría un cuadro)
        items += [(max(0.0, k / fps - 0.004), f"cuadro {k} · {k / fps:.3f} s" + (" · PLANO" if k0 <= k < k1 else ""))
                  for k in ks[:6]]
    out = out or MR.salida_libre(MR.TN.DL, proy, ad, "micro_plano")
    return out if hoja_contacto(v, items, out, ancho=216, alto=384) else None


def main():
    a = sys.argv[1:]

    def opt(k):
        return a[a.index(k) + 1] if k in a else None
    vid = opt("--video")
    pos = [x for x in a if not x.startswith("--") and x != vid]
    sin_scene = "--sin-scene" in a
    if not pos:
        if not vid:
            sys.exit(__doc__)
        v = Path(vid)
        d = dur_video(v)
        sc = scene_cortes(v)
        mic = micros_de_cortes(sc, d)
        for t0, t1 in mic:
            print(f"  !! MICRO-PLANO (scene-detect) {t0:.3f}-{t1:.3f} = {t1 - t0:.3f} s (< {PISO} s)")
        print(f"micro_plano {v.name}: {d:.2f} s · {len(sc)} cortes · {len(mic)} micro-plano(s)")
        sys.exit(1 if mic else 0)
    if len(pos) < 2:      # 19-10: sin <pieza> daba IndexError
        sys.exit("micro_plano.py <tanda> <pieza> [--video <mp4>]   ·   o solo:  micro_plano.py --video <mp4>\n" + (__doc__ or ""))
    proy = Path(pos[0]) if Path(pos[0]).is_absolute() else _dlx(pos[0], True)
    ad = pos[1]
    import _ruta
    v = Path(vid) if vid else _ruta.entregable_proy(proy, ad)
    if not v.exists():
        print(f"micro_plano: NO VERIFICADO — no existe el entregable {v}")
        sys.exit(1)
    d = dur_video(v)
    e = proy / ad / "edit"
    rojos = []
    micros = []
    n_tl = None
    if (e / "timeline.json").exists():
        try:
            det = {}
            ct = cortes_timeline(e, d, None if "--sin-pausas" in a else v, det)
            n_tl = len(ct)
            for t0, t1 in micros_de_cortes(ct, d):
                donde = "FIN del video" if abs(t1 - d) < 0.01 else ("INICIO del video" if t0 == 0 else "entre dos cortes")
                pz = [det[x] for x in (round(t0, 3), round(t1, 3)) if x in det]
                micros.append((t0, t1))
                rojos.append(f"MICRO-PLANO {t0:.3f}-{t1:.3f} = {t1 - t0:.3f} s ({round((t1 - t0) * 30)} cuadros, {donde}; piso {PISO} s)"
                             + (f" · SALTO DE POSE: {pz[0]} (corte bug: fin de toma por onda, build.py absorber_pedazo_cola)" if pz else ""))
        except Exception as ex:  # noqa: BLE001
            print(f"  ⚠ timeline no medible ({type(ex).__name__}: {ex}); sólo scene-detect")
    sc_av = []
    if not sin_scene:
        sc = scene_cortes(v)
        for t0, t1 in micros_de_cortes(sc, d):
            if not any(abs(t0 - float(m.split()[1].split("-")[0])) < 0.15 for m in rojos):
                sc_av.append(f"scene-detect ve un plano de {t1 - t0:.3f} s en {t0:.3f}-{t1:.3f} (no está en el timeline: luz del fx, "
                             f"zoom o corte de otra capa; mirar con leer_frames.py)")
    for r in rojos:
        print("  !! " + r)
    for r in sc_av:
        print("  ⚠ " + r)
    if micros and "--sin-muestra" not in a:
        try:
            print(f"  MUESTRA {tira_rojos(v, micros, proy, ad)}")
        except Exception as ex:  # noqa: BLE001
            print(f"  ⚠ no pude armar la MUESTRA ({type(ex).__name__}: {ex})")
    print(f"micro_plano {proy.name}/{ad}: {d:.3f} s · {n_tl if n_tl is not None else '?'} cortes de timeline · {len(rojos)} micro-plano(s) < {PISO} s"
          + ("  → ROJO (NO declarable: estirar el último cutaway hasta el fin o terminar en a-roll ≥ 0,3 s; ver scripts/_RECETAS.md)" if rojos else " · OK"))
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
