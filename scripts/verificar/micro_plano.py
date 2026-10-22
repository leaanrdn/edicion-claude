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


def cortes_timeline(e, dur):
    """cortes VISIBLES según la composición real. → (cortes, descripcion)"""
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
    except (OSError, ValueError):
        pass
    # dedupe (un b-roll que sale donde entra otro = UN corte)
    cs = []
    for c in sorted(cortes):
        if not cs or c - cs[-1] > TOL:
            cs.append(round(c, 3))
    return cs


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
    n_tl = None
    if (e / "timeline.json").exists():
        try:
            ct = cortes_timeline(e, d)
            n_tl = len(ct)
            for t0, t1 in micros_de_cortes(ct, d):
                donde = "FIN del video" if abs(t1 - d) < 0.01 else ("INICIO del video" if t0 == 0 else "entre dos cortes")
                rojos.append(f"MICRO-PLANO {t0:.3f}-{t1:.3f} = {t1 - t0:.3f} s ({round((t1 - t0) * 30)} cuadros, {donde}; piso {PISO} s)")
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
    print(f"micro_plano {proy.name}/{ad}: {d:.3f} s · {n_tl if n_tl is not None else '?'} cortes de timeline · {len(rojos)} micro-plano(s) < {PISO} s"
          + ("  → ROJO (NO declarable: estirar el último cutaway hasta el fin o terminar en a-roll ≥ 0,3 s; ver scripts/_RECETAS.md)" if rojos else " · OK"))
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
