# -*- coding: utf-8 -*-
"""medir_estilo_ref.py — TODA la medición de una referencia para /copiar-estilo, en una llamada (26-11).

    python scripts/verificar/medir_estilo_ref.py <url o .mp4> <slug> [--sin-gemini] [--ocr-fps 6]

Nació de copiar-estilo (26-11, colección «edicion» de xception): el coordinador corrió a mano 2 veces lo mismo
(bajar, wav, Whisper, OCR, cortes, zoom, música, hoja 1 fps, Gemini, línea del sub). Ahora:
  analisis/estilos/<slug>/ref/ref.mp4                 la referencia (yt-dlp --no-check-certificates; X con cookies de XCEPTION)
  analisis/estilos/<slug>/med/palabras.json          [[t0,t1,palabra]] (Whisper medium, idioma auto, turno de GPU)
  analisis/estilos/<slug>/med/ocr_crudo.json         OCR crudo (texto_en_video --cache) → sirve a tipografia_referencia --ocr
  analisis/estilos/<slug>/med/hoja/hNN.jpg           1 fps, grilla 6×5 (hNN = s 30·(NN-1) … 30·NN-1)
  analisis/estilos/<slug>/med/texto.json             Gemini (estilo_texto_referencia --animacion --inventario), tope 900 s
  analisis/estilos/<slug>/med/musica.json            identificar_musica
  analisis/estilos/<slug>/med/RESUMEN.md             TODO lo anterior resumido (lo que lee el agente; no re-medir)
Salida 3 = el post no tiene video (carrusel/imagen/tweet de texto) → `med/NO_VIDEO.txt`.
Trampas resueltas acá (IMPREVISTOS 26-11): SSL de yt-dlp · `transcribir_vo` con RuntimeError (se usa whisper directo
con `gpu_lock.cargar_whisper`) · drawtext segfault (hoja sin drawtext) · `tile` + `-frames:v`.
"""
import argparse
import collections
import json
import os
import re
import shutil
import statistics as st
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
VENV = RAIZ / ".venv-voz" / "Scripts" / "python.exe"
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")


def run(cmd, timeout=None, **kw):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=timeout, env=ENV, cwd=str(RAIZ), **kw)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", "TIMEOUT")


def bajar(url, ref_dir):
    ref = ref_dir / "ref.mp4"
    if ref.exists() and ref.stat().st_size > 10000:
        return ref
    base = [sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--no-check-certificates", "--no-playlist",
            "-o", str(ref_dir / "ref.%(ext)s"), "-f", "bv*+ba/b", "--merge-output-format", "mp4"]
    r = run(base + [url], timeout=600)
    # (26-11) NO se usan las cookies de XCEPTION: no son formato Netscape y yt-dlp imprime su VALOR en el error.
    if not ref.exists():
        cands = sorted(ref_dir.glob("ref.*"))
        vids = [c for c in cands if c.suffix.lower() in (".mp4", ".mkv", ".webm", ".mov")]
        if vids:
            vids[0].rename(ref)
    errs = [l for l in (r.stderr or r.stdout or "").splitlines() if l.startswith("ERROR")]
    return ref if ref.exists() else (errs[-1][:300] if errs else "sin salida de yt-dlp")


def probe(ref):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(ref)])
    j = json.loads(r.stdout or "{}")
    s = (j.get("streams") or [{}])[0]
    n, d = (s.get("r_frame_rate") or "30/1").split("/")
    return dict(w=s.get("width"), h=s.get("height"), fps=round(float(n) / float(d or 1), 3),
                dur=round(float(j.get("format", {}).get("duration") or 0), 2))


def cortes(ref, dur):
    r = run(["ffmpeg", "-i", str(ref), "-vf", "select='gt(scene,0.2)',showinfo", "-an", "-f", "null", "-"], timeout=900)
    ts = sorted(float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr or ""))
    # ráfaga = cambios a < 0,25 s entre sí → UNA transición (glitch/flash/whip), no N cortes
    grupos = []
    for t in ts:
        if grupos and t - grupos[-1][-1] < 0.25:
            grupos[-1].append(t)
        else:
            grupos.append([t])
    reales = [g[0] for g in grupos]
    rafagas = [(round(g[0], 2), len(g)) for g in grupos if len(g) > 1]
    b = [0.0] + reales + [dur]
    planos = [b[i + 1] - b[i] for i in range(len(b) - 1) if b[i + 1] - b[i] > 0]
    por10 = [sum(1 for x in reales if k <= x < k + 10) for k in range(0, int(dur) + 1, 10)]
    return dict(cambios=len(ts), cortes=len(reales), rafagas=rafagas, tiempos=[round(x, 2) for x in reales],
                plano_med=round(st.median(planos), 2) if planos else None,
                plano_min=round(min(planos), 2) if planos else None,
                plano_max=round(max(planos), 2) if planos else None, por10=por10)


def whisper(wav, out):
    from scripts.comun.gpu_lock import cargar_whisper
    import warnings
    warnings.filterwarnings("ignore")
    m = cargar_whisper("medium", "medir_estilo_ref")
    r = m.transcribe(str(wav), word_timestamps=True)
    W = [[round(w["start"], 2), round(w["end"], 2), w["word"].strip()] for s in r["segments"] for w in s["words"]]
    out.write_text(json.dumps(W, ensure_ascii=False), encoding="utf-8")
    return W, r.get("language")


def clases_texto(ocr_crudo, dur):
    """Agrupa el OCR en CLASES de texto (alto de caja × banda de y) y da su línea de tiempo."""
    L = json.loads(Path(ocr_crudo).read_text(encoding="utf-8")).get("lineas", [])
    L = [l for l in L if l.get("sc", 0) >= 0.75 and len(l.get("txt", "")) >= 2]
    if not L:
        return [], []
    # textos presentes > 50 % del video = CARTEL fijo
    pres = collections.defaultdict(set)
    for l in L:
        pres[l["txt"]].add(round(l["t"], 1))
    paso = min((b - a for a, b in zip(sorted({l["t"] for l in L}), sorted({l["t"] for l in L})[1:]) if b > a), default=0.2)
    fijos = {k for k, v in pres.items() if len(v) * paso > 0.5 * dur}
    cls = collections.defaultdict(list)
    for l in L:
        if l["txt"] in fijos:
            continue
        h = (l["y1"] - l["y0"]) * 1920
        hc = 0 if h < 50 else 1 if h < 80 else 2 if h < 120 else 3
        yb = int(((l["y0"] + l["y1"]) / 2) * 10)  # banda de 10 %
        cls[(hc, yb)].append(l)
    out = []
    for (hc, yb), ls in cls.items():
        ts = sorted({l["t"] for l in ls})
        # segmentos por texto
        seg = []
        for t in ts:
            txt = " / ".join(x["txt"] for x in sorted([x for x in ls if x["t"] == t], key=lambda x: x["y0"]))
            if seg and seg[-1][0] == txt and t - seg[-1][2] <= 2.5 * paso:
                seg[-1][2] = t
            else:
                seg.append([txt, t, t])
        seg = [s for s in seg if s[2] - s[1] >= paso]
        if len(seg) < 1:
            continue
        hs = [(l["y1"] - l["y0"]) * 1920 for l in ls]
        ws = [(l["x1"] - l["x0"]) * 100 for l in ls]
        cy = [((l["y0"] + l["y1"]) / 2) * 1920 for l in ls]
        cx = [((l["x0"] + l["x1"]) / 2) for l in ls]
        dd = [s[2] - s[1] + paso for s in seg]
        out.append(dict(alto_px=round(st.median(hs)), ancho_pct=round(st.median(ws)), cy_px=round(st.median(cy)),
                        cx=round(st.median(cx), 2), n=len(seg), dur_med=round(st.median(dd), 2),
                        dur_min=round(min(dd), 2), dur_max=round(max(dd), 2),
                        palabras_med=st.median([len(s[0].replace(" / ", " ").split()) for s in seg]),
                        cubre_pct=round(100 * sum(dd) / max(dur, 1)),
                        ejemplos=[(round(s[1], 2), s[0]) for s in seg[:6]] + [(round(s[1], 2), s[0]) for s in seg[-2:]]))
    out = [c for c in out if c["n"] >= 2 or c["dur_med"] >= 0.6]
    out.sort(key=lambda c: -c["n"])
    fij = []
    for k in fijos:
        ls = [l for l in L if l["txt"] == k]
        fij.append(dict(txt=k, alto_px=round(st.median([(l["y1"] - l["y0"]) * 1920 for l in ls])),
                        cy_px=round(st.median([((l["y0"] + l["y1"]) / 2) * 1920 for l in ls])),
                        ancho_pct=round(st.median([(l["x1"] - l["x0"]) * 100 for l in ls]))))
    return out, fij


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fuente")
    ap.add_argument("slug")
    ap.add_argument("--sin-gemini", action="store_true")
    ap.add_argument("--ocr-fps", type=float, default=6)
    a = ap.parse_args()
    D = RAIZ / "analisis" / "estilos" / a.slug
    M = D / "med"
    (D / "ref").mkdir(parents=True, exist_ok=True)
    (M / "hoja").mkdir(parents=True, exist_ok=True)
    (M / "crops").mkdir(exist_ok=True)
    if Path(a.fuente).exists():
        ref = D / "ref" / "ref.mp4"
        if not ref.exists():
            shutil.copy2(a.fuente, ref)
    else:
        ref = bajar(a.fuente, D / "ref")
    if not isinstance(ref, Path):
        (M / "NO_VIDEO.txt").write_text(f"{a.fuente}\n{ref}\n", encoding="utf-8")
        print(f"NO_VIDEO {a.slug}: {str(ref)[-300:]}")
        sys.exit(3)
    p = probe(ref)
    if not p["dur"]:
        (M / "NO_VIDEO.txt").write_text(f"{a.fuente}\nsin duración\n", encoding="utf-8")
        print(f"NO_VIDEO {a.slug}")
        sys.exit(3)
    wav = M / "ref.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(ref), "-vn", "-ac", "1", "-ar", "16000", str(wav)])
    # en paralelo: hoja, Gemini, música, zoom (CPU/red); GPU (OCR, Whisper) con candado
    procs = {}
    procs["hoja"] = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", str(ref), "-vf", "fps=1,scale=240:-1,tile=6x5",
                                      str(M / "hoja" / "h%02d.jpg")], cwd=str(RAIZ), env=ENV,
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not a.sin_gemini and not (M / "texto.json").exists():
        procs["gemini"] = subprocess.Popen([str(VENV), "scripts/verificar/estilo_texto_referencia.py", str(ref),
                                            "--animacion", "--inventario", "--out", str(M / "texto.json")],
                                           cwd=str(RAIZ), env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    procs["musica"] = subprocess.Popen([str(VENV), "scripts/musica/identificar_musica.py", str(ref), "--json",
                                        str(M / "musica.json")], cwd=str(RAIZ), env=ENV,
                                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                       encoding="utf-8", errors="replace")
    zoom = subprocess.Popen([sys.executable, "scripts/analisis/medir_zoom_apertura.py", str(ref), "--segundos", "4"],
                            cwd=str(RAIZ), env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                            encoding="utf-8", errors="replace")
    cor = cortes(ref, p["dur"])
    if not (M / "ocr_crudo.json").exists():
        run([sys.executable, "scripts/comun/gpu_lock.py", f"ocr {a.slug}", "--", str(VENV),
             "scripts/verificar/texto_en_video.py", str(ref), "--fps", str(a.ocr_fps), "--out", str(M / "ocr.json"),
             "--cache", str(M / "ocr_crudo.json")], timeout=3600)
    pal = M / "palabras.json"
    idioma = "?"
    if pal.exists():
        W = json.loads(pal.read_text(encoding="utf-8"))
    else:
        try:
            W, idioma = whisper(wav, pal)
        except Exception as e:  # noqa: BLE001
            W = []
            idioma = f"ERROR {type(e).__name__}: {e}"[:200]
    zout = zoom.communicate(timeout=900)[0] if zoom else ""
    mout = procs["musica"].communicate(timeout=900)[0]
    procs["hoja"].wait(timeout=900)
    if "gemini" in procs:
        try:
            procs["gemini"].wait(timeout=900)
        except subprocess.TimeoutExpired:
            procs["gemini"].kill()
    clases, fijos = clases_texto(M / "ocr_crudo.json", p["dur"]) if (M / "ocr_crudo.json").exists() else ([], [])
    # RESUMEN
    R = [f"# RESUMEN de medición — {a.slug}", "",
         f"fuente: {a.fuente}", f"video: {p['w']}×{p['h']} · {p['fps']} fps · {p['dur']} s · idioma {idioma}", ""]
    R += ["## Cortes (ffmpeg scene > 0,2; ráfaga = cambios a < 0,25 s = UNA transición)",
          f"cambios {cor['cambios']} → cortes/transiciones {cor['cortes']} · plano med {cor['plano_med']} s "
          f"(mín {cor['plano_min']} · máx {cor['plano_max']}) · por 10 s {cor['por10']}",
          f"tiempos: {' '.join(str(x) for x in cor['tiempos'])}",
          f"ráfagas (t, n): {cor['rafagas']}", ""]
    R += ["## Zoom de apertura (medir_zoom_apertura, 4 s)"] + \
         [l.strip() for l in zout.splitlines() if re.search(r"zoom|audio|apertura", l)][:6] + [""]
    gana = [l.strip() for l in mout.splitlines() if re.search(r"GANA|termina|ninguna|no se identific|sin coinc", l)]
    R += ["## Música (identificar_musica)"] + (gana[:3] or ["no identificada"]) + [""]
    R += ["## Texto — carteles FIJOS (> 50 % del video)"]
    R += [f"- «{f['txt']}» alto {f['alto_px']} px · centro y {f['cy_px']} · ancho {f['ancho_pct']} %" for f in fijos] or ["- ninguno"]
    R += ["", "## Texto — CLASES por alto de caja OCR × banda de y (px sobre 1080×1920; alto = caja OCR, no la mayúscula)"]
    for i, c in enumerate(clases[:8], 1):
        R.append(f"{i}. alto {c['alto_px']} px · centro y {c['cy_px']} · cx {c['cx']} · ancho {c['ancho_pct']} % · "
                 f"n {c['n']} · dura med {c['dur_med']} s ({c['dur_min']}-{c['dur_max']}) · palabras med "
                 f"{c['palabras_med']} · cubre {c['cubre_pct']} % del video")
        R.append("   ej: " + " · ".join(f"{t}s «{x}»" for t, x in c["ejemplos"]))
    if not clases:
        R.append("- sin texto en el OCR")
    R += ["", "## Transcripción (palabras con tiempo; [t] cada 10 palabras)"]
    R.append(" ".join((f"[{w[0]:.1f}]" if i % 10 == 0 else "") + w[2] for i, w in enumerate(W)) or "sin voz")
    if (M / "texto.json").exists():
        R += ["", "## Gemini (texto.json — descripción a 4 fps; confianza media, verificar lo que importe)",
              (M / "texto.json").read_text(encoding="utf-8")[:5000]]
    else:
        R += ["", "## Gemini: no corrió (cuota/tope o --sin-gemini)"]
    hojas = sorted((M / "hoja").glob("h*.jpg"))
    R += ["", f"## Hojas 1 fps: {len(hojas)} → " + " · ".join(str(h.relative_to(RAIZ)).replace('\\', '/') for h in hojas)]
    (M / "RESUMEN.md").write_text("\n".join(R), encoding="utf-8")
    print("\n".join(R[:40]))
    print(f"\n→ {M / 'RESUMEN.md'}")


if __name__ == "__main__":
    main()
