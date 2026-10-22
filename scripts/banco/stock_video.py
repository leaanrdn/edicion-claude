"""stock_video.py — b-roll de STOCK de internet (Pexels videos + Mixkit; licencia gratuita, uso comercial).

Nació con FOUNDER R4-MADRE ad1 (07-10 noche): Leandro pidió un clip de «flores» y otro de «perfume» que el banco
de Mentra no tiene. Pexels y Mixkit dan videos gratis sin atribución; Firecrawl (ya autenticado) scrapea la página
de búsqueda (como `scripts/componer/buscar_fondos_pexels.py`, que baja FOTOS).

    python scripts/banco/stock_video.py "<búsqueda en inglés>" <carpeta_salida> [--fuente pexels|mixkit|ambas]
                                          [--n 6] [--sin-describir] [--pesados]
    python scripts/banco/stock_video.py --adoptar <carpeta_salida>/<archivo>.mp4 [--nombre <nombre>] [--sin-recorte]

BÚSQUEDA — por candidato deja en <carpeta_salida>:
  <fuente>_<id>.mp4   el video (Pexels: el que da /download/video/<id>/ — a veces UHD 60 fps de 15-40 MB; con --pesados no
                      se baja lo que pesa > 150 MB) · Mixkit: -720.mp4
  <fuente>_<id>.json  {fuente, id, titulo, url_pagina, url_archivo, licencia, query, fecha, w, h, dur, vertical,
                       descripcion}   ← la URL de ORIGEN y la LICENCIA quedan al lado del archivo
  _candidatos.md      tabla para ELEGIR POR DESCRIPCIÓN (título + descripción de Gemma local si hay GPU)
`descripcion` = `leer_frames.py --local` (Gemma en la GPU, 0 Gemini, 0 Claude) sobre UN cuadro central. Si la GPU no
tiene ~6 GB libres queda en null y se elige por el título de la página (el scraper lo trae) — se re-describe con
`--describir <carpeta_salida>` cuando la GPU se libere.
Cuesta 1 crédito de Firecrawl por fuente.

ADOPTAR — normaliza el elegido al formato del banco (720x1280, 24 fps, mudo, cover-crop al centro; Mixkit/Pexels
horizontales se recortan a 9:16), lo copia a `BANCO CLIPS MENTRA LABS/stock/<nombre>.mp4` y deja `<nombre>.json`
(origen, URL, licencia). Origen para el ledger: «stock-pexels» / «stock-mixkit». No reindexa (el índice local usa
Gemma sobre 4 cuadros por clip: `scripts/banco/indexar_gemma_local.py` cuando se decida).
"""
import argparse, json, re, subprocess, sys, urllib.parse, urllib.request, datetime, shutil
from pathlib import Path

BANCO = Path(r"C:\Users\user\Downloads\BANCO CLIPS MENTRA LABS")
ROOT = Path(__file__).resolve().parents[2]
UA = {"User-Agent": "Mozilla/5.0"}
LICENCIA = {
    "pexels": "Pexels License (gratis, uso comercial, sin atribución) https://www.pexels.com/license/",
    "mixkit": "Mixkit Video Free License (gratis, uso comercial, sin atribución) https://mixkit.co/license/#videoFree",
}


def scrape(url, md):
    if not md.exists():
        subprocess.run(["firecrawl", "scrape", url, "--format", "markdown", "-o", str(md)], check=True,
                       capture_output=True, shell=sys.platform == "win32")
    return md.read_text(encoding="utf-8")


def buscar_pexels(q, out):
    url = f"https://www.pexels.com/search/videos/{urllib.parse.quote(q)}/?orientation=portrait"
    txt = scrape(url, out / "_busqueda_pexels.md")
    res, vistos = [], set()
    for m in re.finditer(r"\]\((https://www\.pexels\.com/video/([a-z0-9-]*?)-?(\d{5,9})/)\)", txt):
        pid = m.group(3)
        if pid in vistos:
            continue
        vistos.add(pid)
        res.append({"fuente": "pexels", "id": pid, "titulo": m.group(2).replace("-", " ") or "(sin título)",
                    "url_pagina": m.group(1), "url_archivo": f"https://www.pexels.com/download/video/{pid}/"})
    return res


def buscar_mixkit(q, out):
    url = f"https://mixkit.co/free-stock-video/discover/{urllib.parse.quote(q.replace(' ', '-'))}/"
    txt = scrape(url, out / "_busqueda_mixkit.md")
    res, vistos = [], set()
    for m in re.finditer(r"\[([^\]]+)\]\((https://mixkit\.co/free-stock-video/[a-z0-9-]*?-(\d{2,6})/)\)", txt):
        pid = m.group(3)
        if pid in vistos:
            continue
        vistos.add(pid)
        res.append({"fuente": "mixkit", "id": pid, "titulo": m.group(1), "url_pagina": m.group(2),
                    "url_archivo": f"https://assets.mixkit.co/videos/{pid}/{pid}-720.mp4"})
    return res


def bajar(url, dst, tope_mb=None):
    # curl y no urllib: urllib falla con CERTIFICATE_VERIFY_FAILED («certificate has expired») en esta PC
    cmd = ["curl", "-sSL", "-A", UA["User-Agent"], "--max-time", "240", "-o", str(dst), url]
    if tope_mb:
        cmd[1:1] = ["--max-filesize", str(int(tope_mb * 1e6))]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        Path(dst).unlink(missing_ok=True)
        if r.returncode == 63:   # supera --max-filesize
            return False
        raise RuntimeError(r.stderr.strip()[:200] or f"curl rc {r.returncode}")
    return True


def sonda(mp4):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height:format=duration", "-of", "json", str(mp4)], capture_output=True, text=True)
    j = json.loads(r.stdout or "{}")
    s = (j.get("streams") or [{}])[0]
    return s.get("width"), s.get("height"), float(j.get("format", {}).get("duration") or 0)


def describir(carpeta):
    """Gemma local sobre un cuadro central de cada candidato sin descripción."""
    jsons = [j for j in sorted(carpeta.glob("*.json")) if not j.name.startswith("_")]
    pend = []
    lf = carpeta / "_lf"
    lf.mkdir(exist_ok=True)
    for j in jsons:
        d = json.loads(j.read_text(encoding="utf-8"))
        if d.get("descripcion"):
            continue
        mp4 = j.with_suffix(".mp4")
        if not mp4.exists():
            continue
        t = max(0.3, (d.get("dur") or 2) / 2)
        jpg = lf / f"{j.stem}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1",
                        "-vf", "scale=448:-2", str(jpg)], capture_output=True)
        if jpg.exists():
            pend.append((j, d, jpg))
    if not pend:
        return True
    pregunta = ("Describí en UNA oración corta en español qué muestra el cuadro (objeto o escena, acción, si hay "
                "persona, si hay texto o marca visible, si es de día).")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "verificar" / "leer_frames.py"), "--local",
                        "--pregunta", pregunta, str(lf)], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env={**__import__("os").environ, "PYTHONUTF8": "1"})
    salida = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 0:
        print("  ⚠ descripción Gemma NO disponible:", salida.strip().splitlines()[-1][:200] if salida.strip() else r.returncode)
        print("    → se elige por el título; reintentar con --describir cuando la GPU tenga ~6 GB libres")
        return False
    res_json = lf / "_leer_frames.json"
    datos = json.loads(res_json.read_text(encoding="utf-8")) if res_json.exists() else {}
    for j, d, jpg in pend:
        v = datos.get(jpg.name) or datos.get(str(jpg)) or {}
        txt = v if isinstance(v, str) else (v.get("respuesta") or v.get("pregunta") or json.dumps(v, ensure_ascii=False))
        d["descripcion"] = txt
        j.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def tabla(carpeta):
    filas = ["| id | fuente | formato | dur | título (página) | descripción (Gemma) |", "|---|---|---|---|---|---|"]
    for j in sorted(carpeta.glob("*.json")):
        if j.name.startswith("_"):
            continue
        d = json.loads(j.read_text(encoding="utf-8"))
        filas.append(f"| {d['fuente']}_{d['id']} | {d['fuente']} | {d.get('w')}x{d.get('h')}{' V' if d.get('vertical') else ' H'} "
                     f"| {d.get('dur', 0):.1f} | {d['titulo']} | {d.get('descripcion') or '—'} |")
    (carpeta / "_candidatos.md").write_text("\n".join(filas) + "\n", encoding="utf-8")
    print("\n".join(filas))


def adoptar(mp4, nombre, sin_recorte):
    mp4 = Path(mp4)
    meta = json.loads(mp4.with_suffix(".json").read_text(encoding="utf-8"))
    nombre = nombre or f"stock-{meta['fuente']}_{meta['id']}"
    dest = BANCO / "stock"
    dest.mkdir(exist_ok=True)
    vf = "fps=24,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280" if not sin_recorte else "fps=24"
    out = dest / f"{nombre}.mp4"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-an", "-vf", vf, "-c:v", "libx264", "-crf", "16",
                        "-pix_fmt", "yuv420p", str(out)], capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg falló: " + r.stderr[-300:])
    meta.update({"origen_ledger": f"stock-{meta['fuente']}", "banco": str(out), "adoptado": datetime.date.today().isoformat()})
    out.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK {out}  (origen {meta['origen_ledger']} · {meta['url_pagina']})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?")
    ap.add_argument("salida", nargs="?")
    ap.add_argument("--fuente", default="ambas", choices=["pexels", "mixkit", "ambas"])
    ap.add_argument("--n", type=int, default=6, help="candidatos por fuente")
    ap.add_argument("--sin-describir", action="store_true")
    ap.add_argument("--pesados", action="store_true", help="no bajar archivos > 150 MB (Pexels da UHD 60 fps: 15-40 MB)")
    ap.add_argument("--describir", metavar="CARPETA", help="sólo (re)describir los candidatos de esa carpeta")
    ap.add_argument("--adoptar", metavar="MP4")
    ap.add_argument("--nombre")
    ap.add_argument("--sin-recorte", action="store_true")
    a = ap.parse_args()
    if a.adoptar:
        return adoptar(a.adoptar, a.nombre, a.sin_recorte)
    if a.describir:
        describir(Path(a.describir)); return tabla(Path(a.describir))
    if not a.query or not a.salida:
        ap.error("falta <búsqueda> y <carpeta_salida>")
    out = Path(a.salida)
    out.mkdir(parents=True, exist_ok=True)
    cands = []
    if a.fuente in ("pexels", "ambas"):
        try: cands += buscar_pexels(a.query, out)[:a.n]
        except Exception as e: print("  ⚠ pexels:", e)
    if a.fuente in ("mixkit", "ambas"):
        try: cands += buscar_mixkit(a.query, out)[:a.n]
        except Exception as e: print("  ⚠ mixkit:", e)
    for c in cands:
        stem = f"{c['fuente']}_{c['id']}"
        mp4, js = out / f"{stem}.mp4", out / f"{stem}.json"
        if not mp4.exists():
            try:
                if not bajar(c["url_archivo"], mp4, 150 if a.pesados else None):
                    print(f"  {stem}: > 150 MB, salteado"); continue
            except Exception as e:
                print(f"  {stem}: {e}"); continue
        w, h, dur = sonda(mp4)
        d = {**c, "licencia": LICENCIA[c["fuente"]], "query": a.query, "fecha": datetime.date.today().isoformat(),
             "w": w, "h": h, "dur": dur, "vertical": bool(w and h and h > w), "descripcion": None}
        if js.exists():
            d["descripcion"] = json.loads(js.read_text(encoding="utf-8")).get("descripcion")
        js.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    if not a.sin_describir:
        describir(out)
    tabla(out)


if __name__ == "__main__":
    main()
