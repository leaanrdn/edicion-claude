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
(origen, URL, licencia). Origen para el ledger: «stock-pexels» / «stock-mixkit».
28-10 (H66 cuerpo #69: «audífonos, cuarto con vinilos» traía una MANO y un LIBRO que el mosaico 2×2 del índice no vio y el
plan lo eligió por el nombre): al adoptar se DESCRIBE con Gemma (API, `leer_frames.leer`) 3 cuadros a TAMAÑO REAL (20/50/80 %,
sin mosaico) preguntando manos · personas · objetos · texto, y se anota en `_INDICE_GEMINI.json["stock/<nombre>.mp4"]`
(manos → hay_persona/solo_manos: plan_broll avisa «declarado SIN persona; el índice dice CON»). Sin API → avisa y queda
SIN_INDICE (plan_broll lo dice); se re-hace con `--indexar <banco>/stock/<nombre>.mp4`. `--sin-describir` lo saltea.
"""
import argparse, json, os, re, subprocess, sys, tempfile, urllib.parse, urllib.request, datetime, shutil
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


PREGUNTA_ADOPTAR = """Sos asistente de edición de anuncios verticales. Esta imagen es UN cuadro de un clip de b-roll de
stock. Mirá TODO el cuadro, también los bordes y el fondo. Respondé SOLO un JSON válido, en español:
{"descripcion": "una oración: qué se ve (sujeto, qué hace, dónde)",
 "manos": false, "hay_persona": false, "personas": [{"genero": "mujer|hombre", "edad_aprox": 0}],
 "objetos": ["cada objeto visible, también los chicos o los del fondo"],
 "texto_visible": "todo texto o marca legible, o \\"\\"", "mira_a_camara": false, "producto_en_mano": false}
manos = true si se ve una mano o un brazo, aunque sea en un borde; hay_persona = true si se ve cualquier parte de una persona."""
CUADROS_ADOPTAR = (0.2, 0.5, 0.8)
INDICE = BANCO / "_INDICE_GEMINI.json"


def _guardar_indice(indice, k, e):
    """releer + merge + escribir atómico (mismo patrón que indexar_gemma_local._guardar: otra sesión puede haber escrito)."""
    indice = Path(indice)
    idx = json.loads(indice.read_text(encoding="utf-8")) if indice.exists() else {}
    idx[k] = {**(idx.get(k) or {}), **e}
    tmp = indice.with_suffix(".stock.tmp")
    with tmp.open("w", encoding="utf-8") as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1)); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, indice)


def describir_adoptado(mp4, k=None, indice=INDICE, modelo="gemma-4-26b-a4b-it", lector=None):
    """3 cuadros a tamaño real → Gemma → entrada del índice. `lector(jpg, pregunta) -> dict` (para tests). -> entrada | None."""
    mp4 = Path(mp4)
    k = k or f"stock/{mp4.name}"
    d = sonda(mp4)[2] or 3.0
    tmp = Path(tempfile.mkdtemp(prefix="stock_desc_"))
    resp = []
    try:
        if lector is None:
            sys.path.insert(0, str(ROOT / "scripts" / "verificar"))
            import leer_frames as LF
            cli = LF._cliente()
            lector = lambda img, preg: LF.leer(cli, img, modelo, preg)   # noqa: E731
        for i, fr in enumerate(CUADROS_ADOPTAR):
            jpg = tmp / f"c{i}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{d * fr:.2f}", "-i", str(mp4), "-frames:v", "1",
                            "-q:v", "3", str(jpg)], capture_output=True, creationflags=0x08000000 if os.name == "nt" else 0)
            if jpg.exists():
                resp.append(lector(jpg, PREGUNTA_ADOPTAR))
    except Exception as e:  # noqa: BLE001
        resp = [{"_error": str(e)[:160]}]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    ok = [r for r in resp if isinstance(r, dict) and "_crudo" not in r and "_error" not in r and r.get("descripcion")]
    if not ok:
        print(f"  ⚠ {k}: descripción Gemma NO disponible ({(resp or [{}])[0].get('_error', 'sin respuesta')[:100]}) → queda "
              f"SIN_INDICE; re-hacer con `stock_video.py --indexar {mp4}`")
        return None
    manos = any(r.get("manos") is True for r in ok)
    personas = max((r.get("personas") or [] for r in ok), key=len)
    personas = [p for p in personas if isinstance(p, dict) and p.get("genero")]
    hay = manos or bool(personas) or any(r.get("hay_persona") is True for r in ok)
    objetos = list(dict.fromkeys(str(o).strip() for r in ok for o in (r.get("objetos") or []) if str(o).strip()))
    texto = " · ".join(dict.fromkeys(str(r.get("texto_visible") or "").strip() for r in ok if str(r.get("texto_visible") or "").strip()))
    extra = (["se ve una mano"] if manos else []) + ([f"objetos: {', '.join(objetos[:8])}"] if objetos else [])
    st = mp4.stat()
    e = {"descripcion": ok[len(ok) // 2]["descripcion"] + (f" ({'; '.join(extra)})" if extra else ""),
         "hay_persona": hay, "personas": personas, "solo_manos": manos and not personas, "manos": manos,
         "objetos": objetos, "texto_visible": texto, "real_o_3d": "real",
         "mira_a_camara": any(r.get("mira_a_camara") is True for r in ok),
         "producto_en_mano": any(r.get("producto_en_mano") is True for r in ok),
         "_modelo": ok[0].get("_modelo") or modelo, "_firma": f"{st.st_size}-{int(st.st_mtime)}",
         "_fuente": f"stock_video --adoptar: {len(ok)} cuadros a tamaño real, sin mosaico"}
    _guardar_indice(indice, k, e)
    print(f"  índice {k}: {e['descripcion'][:140]} · persona={hay} manos={manos}" + (f" · texto «{texto[:40]}»" if texto else ""))
    return e


def adoptar(mp4, nombre, sin_recorte, describir_=True):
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
    if describir_:
        describir_adoptado(out)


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
    ap.add_argument("--indexar", metavar="MP4", help="(re)describir un clip YA adoptado (banco/stock/<x>.mp4) en el índice")
    a = ap.parse_args()
    if a.indexar:
        return 0 if describir_adoptado(a.indexar) else 2
    if a.adoptar:
        return adoptar(a.adoptar, a.nombre, a.sin_recorte, not a.sin_describir)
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
