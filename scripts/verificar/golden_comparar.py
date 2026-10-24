#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""golden_comparar.py A.mp4 B.mp4 — ¿la salida es «la misma calidad»? (auditoría 24-10, N13)

Niveles (umbrales en scripts/comun/decisiones/golden.json, con fuente y fecha):
  T0  idéntico: hash de cada unidad de acceso (cuadro) H.264 y PCM de audio decodificado, igual.
  T1  mismos cortes (±t1_corte_tolerancia_cuadros) y, si se pasan --ass-a/--ass-b, el master.ass igual.
  T2  parecido: SSIM por tramo >= t2_ssim_min, audio con diferencia <= t2_audio_dif_db_max por tramo, y largos iguales.
Se calculan los tres; el rc depende de --nivel (default T2). «Nivel alcanzado» = el más estricto que pasa.
rc 0 = pasa el nivel pedido · 1 = no pasa · 2 = error de uso/entrada.
Uso: golden_comparar.py A B [--ass-a X.ass --ass-b Y.ass] [--nivel T0|T1|T2] [--json] [--reencodar-a [CRF]]
--reencodar-a (Leandro 24-10, G2 pregunta 11): B pasó UNA codificación más que A (p. ej. el COMPLETO contra su entregable:
  SSIM 0,994 sólo por el re-encode). A se re-codifica una vez con el codificador del MOTOR (`venc(CRF)` de la skill,
  default 18; audio copiado) y se compara ESO contra B: el umbral no se afloja, la vara queda pareja.
"""
import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comun"))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SIN_VENT = {"creationflags": 0x08000000} if sys.platform == "win32" else {}
SR = 16000


def umbrales():
    p = AQUI.parent / "comun" / "decisiones" / "golden.json"
    return json.loads(p.read_text(encoding="utf-8"))


def _run(cmd):
    return subprocess.run(cmd, capture_output=True, **SIN_VENT)


def fps_de(mp4):
    r = _run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
              "-of", "csv=p=0", str(mp4)]).stdout.decode().strip()
    try:
        a, b = r.split("/")
        return float(a) / float(b)
    except Exception:
        return 30.0


def tiene_audio(mp4):
    r = _run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_type",
              "-of", "csv=p=0", str(mp4)]).stdout.decode().strip()
    return bool(r)


def aus_hash(mp4):
    """lista de md5 por cuadro (unidad de acceso) del flujo H.264 Annex-B"""
    import video_au
    d, aus = video_au.leer_au(mp4)
    return [hashlib.md5(d[a[0]:a[1]]).hexdigest() for a in aus]


def pcm(mp4):
    raw = _run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def gris(mp4, w, h):
    raw = _run(["ffmpeg", "-v", "error", "-i", str(mp4), "-an", "-vf", f"scale={w}:{h}:flags=area,format=gray",
                "-f", "rawvideo", "-"]).stdout
    n = len(raw) // (w * h)
    return np.frombuffer(raw[:n * w * h], np.uint8).reshape(n, h, w)


def ssim(a, b):
    """SSIM medio de dos imágenes de luma (ventana gaussiana 7x7 con cv2; sin cv2, ventana de caja)."""
    a = a.astype(np.float64)
    b = b.astype(np.float64)
    try:
        import cv2
        f = lambda x: cv2.GaussianBlur(x, (7, 7), 1.5)
    except ImportError:
        def f(x):
            k = 7
            c = np.cumsum(np.cumsum(np.pad(x, ((1, 0), (1, 0))), 0), 1)
            return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    ma, mb = f(a), f(b)
    saa, sbb, sab = f(a * a) - ma * ma, f(b * b) - mb * mb, f(a * b) - ma * mb
    s = ((2 * ma * mb + c1) * (2 * sab + c2)) / ((ma * ma + mb * mb + c1) * (saa + sbb + c2))
    return float(s.mean())


def cortes(mp4, umbral):
    g = gris(mp4, 54, 96).astype(np.float32)
    if len(g) < 2:
        return []
    d = np.abs(np.diff(g, axis=0)).mean(axis=(1, 2))
    return [int(i) + 1 for i in np.nonzero(d > umbral)[0]]


def t0(a, b):
    r = {"video": None, "audio": None}
    ha, hb = aus_hash(a), aus_hash(b)
    dist = [i for i, (x, y) in enumerate(zip(ha, hb)) if x != y]
    r["video"] = {"cuadros_a": len(ha), "cuadros_b": len(hb), "distintos": len(dist) + abs(len(ha) - len(hb)),
                  "primeros": dist[:8], "ok": ha == hb}
    pa, pb = pcm(a), pcm(b)
    ok = len(pa) == len(pb) and bool(np.array_equal(pa, pb))
    r["audio"] = {"muestras_a": len(pa), "muestras_b": len(pb), "ok": ok}
    r["ok"] = r["video"]["ok"] and ok
    return r


def t1(a, b, ass_a, ass_b, U):
    ca, cb = cortes(a, U["t1_corte_umbral_dif"]), cortes(b, U["t1_corte_umbral_dif"])
    tol = U["t1_corte_tolerancia_cuadros"]
    libres = list(cb)
    sin_par = []
    for x in ca:
        m = next((y for y in libres if abs(x - y) <= tol), None)
        if m is None:
            sin_par.append(x)
        else:
            libres.remove(m)
    r = {"cortes_a": ca, "cortes_b": cb, "solo_en_a": sin_par, "solo_en_b": libres,
         "cortes_ok": not sin_par and not libres}
    if ass_a and ass_b:
        import comparar_salida as cs
        c = cs.cmp_ass({"ass": ass_a}, {"ass": ass_b}, 6)
        r["ass"] = {"estado": c["estado"], "lineas_distintas": c.get("lineas_distintas"), "muestra": c.get("muestra", [])}
        r["ass_ok"] = c["estado"] == "igual"
    else:
        r["ass"] = None
        r["ass_ok"] = True
    r["ok"] = r["cortes_ok"] and r["ass_ok"]
    return r


def t2(a, b, U):
    fps = fps_de(a)
    ga, gb = gris(a, 270, 480), gris(b, 270, 480)
    n = min(len(ga), len(gb))
    tr = max(1, int(round(U["t2_tramo_s"] * fps)))
    tramos = []
    for i in range(0, n, tr):
        v = [ssim(ga[k], gb[k]) for k in range(i, min(i + tr, n))]
        tramos.append({"desde_s": round(i / fps, 2), "ssim": round(float(np.mean(v)), 4)})
    peor_v = min(tramos, key=lambda t: t["ssim"]) if tramos else None
    r = {"cuadros_a": len(ga), "cuadros_b": len(gb), "ssim_peor": peor_v,
         "ssim_ok": bool(tramos) and peor_v["ssim"] >= U["t2_ssim_min"],
         "largo_video_ok": abs(len(ga) - len(gb)) <= U["t2_largo_video_tol_cuadros"]}
    if tiene_audio(a) and tiene_audio(b):
        pa, pb = pcm(a), pcm(b)
        m = min(len(pa), len(pb))
        ts = int(U["t2_tramo_s"] * SR)
        db = []
        for i in range(0, m, ts):
            x, y = pa[i:i + ts], pb[i:i + ts]
            k = min(len(x), len(y))
            x, y = x[:k], y[:k]
            if k < ts // 2:      # cola corta (priming/relleno del AAC): no es un tramo; el largo lo mide largo_dif_ms
                continue
            ra = float(np.sqrt(np.mean(x * x)))
            rd = float(np.sqrt(np.mean((x - y) ** 2)))
            if ra < 1e-6:
                v = -120.0 if rd < 1e-6 else 0.0   # silencio de referencia: sólo cuenta si B suena
            else:
                v = 20 * np.log10(max(rd, 1e-9) / ra)
            db.append({"desde_s": round(i / SR, 2), "dif_db": round(float(v), 1)})
        peor_a = max(db, key=lambda t: t["dif_db"]) if db else None
        dms = abs(len(pa) - len(pb)) * 1000.0 / SR
        r["audio"] = {"peor": peor_a, "largo_dif_ms": round(dms, 1)}
        r["audio_ok"] = (peor_a is None or peor_a["dif_db"] <= U["t2_audio_dif_db_max"]) and dms <= U["t2_largo_audio_tol_ms"]
    else:
        r["audio"] = None
        r["audio_ok"] = tiene_audio(a) == tiene_audio(b)
    r["ok"] = r["ssim_ok"] and r["largo_video_ok"] and r["audio_ok"]
    return r


def venc_motor(crf):
    skill = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
    sys.path.insert(0, str(skill))
    from venc import venc
    return [str(x) for x in venc(crf)]


def reencodar(a, crf):
    """A codificado UNA vez más con el codificador del motor (audio copiado: el PCM no cambia)."""
    v = venc_motor(crf)
    out = Path(tempfile.gettempdir()) / f"golden_reenc_{hashlib.md5(str(Path(a).resolve()).encode()).hexdigest()[:10]}.mp4"
    r = _run(["ffmpeg", "-v", "error", "-y", "-i", str(a), "-map", "0:v:0", "-map", "0:a?", *v, "-pix_fmt", "yuv420p",
              "-c:a", "copy", str(out)])
    if r.returncode or not out.is_file():
        raise RuntimeError(f"no se pudo re-codificar A: {r.stderr.decode(errors='replace')[-300:]}")
    return out, v


def comparar(a, b, ass_a=None, ass_b=None, nivel="T2"):
    U = umbrales()
    res = {"a": str(a), "b": str(b), "nivel_pedido": nivel, "umbrales": {k: v for k, v in U.items() if not k.startswith("_")}}
    res["T0"] = t0(a, b)
    res["T1"] = t1(a, b, ass_a, ass_b, U)
    res["T2"] = t2(a, b, U)
    ok = {k: res[k]["ok"] for k in ("T0", "T1", "T2")}
    res["nivel_alcanzado"] = "T0" if ok["T0"] else ("T1" if ok["T1"] else ("T2" if ok["T2"] else "NINGUNO"))
    res["pasa"] = ok[nivel]
    return res


def texto(r):
    L = [f"A={r['a']}", f"B={r['b']}"]
    t = r["T0"]
    L.append(f"T0 {'OK' if t['ok'] else 'NO'}: video {t['video']['cuadros_a']}/{t['video']['cuadros_b']} cuadros, "
             f"{t['video']['distintos']} distintos {t['video']['primeros']}; audio PCM {'igual' if t['audio']['ok'] else 'distinto'} "
             f"({t['audio']['muestras_a']}/{t['audio']['muestras_b']} muestras)")
    t = r["T1"]
    L.append(f"T1 {'OK' if t['ok'] else 'NO'}: cortes A={t['cortes_a']} B={t['cortes_b']}"
             + (f" · sin par A={t['solo_en_a']} B={t['solo_en_b']}" if not t["cortes_ok"] else "")
             + (f" · ass {t['ass']['estado']} ({t['ass']['lineas_distintas']} líneas)" if t["ass"] else " · ass no pedido"))
    t = r["T2"]
    pv = t["ssim_peor"]
    L.append(f"T2 {'OK' if t['ok'] else 'NO'}: SSIM peor tramo {pv['ssim'] if pv else '-'} desde {pv['desde_s'] if pv else '-'} s "
             f"(mín {r['umbrales']['t2_ssim_min']}) · cuadros {t['cuadros_a']}/{t['cuadros_b']}"
             + (f" · audio peor {t['audio']['peor']['dif_db']} dB desde {t['audio']['peor']['desde_s']} s "
                f"(máx {r['umbrales']['t2_audio_dif_db_max']}), largo Δ {t['audio']['largo_dif_ms']} ms" if t["audio"] and t["audio"]["peor"] else ""))
    L.append(f"NIVEL ALCANZADO: {r['nivel_alcanzado']} · pedido {r['nivel_pedido']} -> {'PASA' if r['pasa'] else 'NO PASA'}")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--ass-a")
    ap.add_argument("--ass-b")
    ap.add_argument("--nivel", default="T2", choices=["T0", "T1", "T2"])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--reencodar-a", nargs="?", const=18, type=int, metavar="CRF",
                    help="re-codificar A una vez con venc(CRF) del motor antes de comparar (B pasó una codificación más)")
    x = ap.parse_args()
    for p in (x.a, x.b):
        if not Path(p).is_file():
            print(f"no existe: {p}", file=sys.stderr)
            return 2
    try:
        a, reenc = x.a, None
        if x.reencodar_a is not None:
            a, reenc = reencodar(x.a, x.reencodar_a)
        r = comparar(a, x.b, x.ass_a, x.ass_b, x.nivel)
        if reenc:
            r["a_original"], r["a_reencodado_con"] = str(x.a), " ".join(reenc)
    except Exception as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if reenc and not x.json:
        print(f"A re-codificado una vez ({' '.join(reenc)}) antes de comparar")
    print(json.dumps(r, ensure_ascii=False, indent=1, default=str) if x.json else texto(r))
    return 0 if r["pasa"] else 1


if __name__ == "__main__":
    sys.exit(main())
