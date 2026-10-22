"""buscar_fondos_pexels.py — baja candidatas de PEXELS (licencia gratuita, uso comercial sin atribución)
para el fondo rotativo de un hook, una búsqueda por idea de la frase.

Nació con FOUNDER ALEJO (2026-09-24): Leandro no quiere el banco `imag`, quiere imágenes de internet
según lo que dice el hook. Google Images no sirve (derechos de terceros en un anuncio) y las APIs de
Pexels/Unsplash piden clave; Firecrawl (ya autenticado) scrapea la página de búsqueda de Pexels.

    python scripts/componer/buscar_fondos_pexels.py <carpeta_salida> <etiqueta> "<búsqueda en inglés>" [n=8]

Baja las primeras n fotos VERTICALES a <carpeta_salida>/<etiqueta>_<k>.jpg (1080 de ancho) y arma
<carpeta_salida>/<etiqueta>_hoja.jpg (hoja de contacto numerada) para elegir mirando UNA imagen.
Cuesta 1 crédito de Firecrawl por búsqueda.
"""
import re, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

out, tag, q = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
n = int(sys.argv[4]) if len(sys.argv) > 4 else 8
out.mkdir(parents=True, exist_ok=True)
url = f"https://www.pexels.com/search/{urllib.parse.quote(q)}/?orientation=portrait"
md = out / f"_{tag}.md"
if not md.exists():   # re-correr no re-scrapea: rehace sólo lo que falte (y la hoja)
    subprocess.run(["firecrawl", "scrape", url, "--format", "markdown", "-o", str(md)], check=True,
                   capture_output=True, shell=sys.platform == "win32")
ids = []
for m in re.finditer(r"https://images\.pexels\.com/photos/(\d+)/", md.read_text(encoding="utf-8")):
    if m.group(1) not in ids: ids.append(m.group(1))
ok = []
for k, pid in enumerate(ids[:n]):
    if (out / f"{tag}_{k}.jpg").exists():
        ok.append((k, out / f"{tag}_{k}.jpg", pid)); continue
    src = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1080"
    dst = out / f"{tag}_{k}.jpg"
    try:
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        dst.write_bytes(urllib.request.urlopen(req, timeout=30).read()); ok.append((k, dst, pid))
    except Exception as e:
        print(f"  {tag}_{k}: {e}")
# hoja de contacto: miniaturas 9:16 numeradas
if ok:
    args, fc = [], ""
    for i, (k, dst, _) in enumerate(ok):
        args += ["-i", str(dst)]
        fc += (f"[{i}:v]scale=216:384:force_original_aspect_ratio=increase,crop=216:384,"
               # sin fontfile explícito drawtext crashea en Windows (fontconfig sin config)
               f"drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='{k}':fontsize=40:fontcolor=yellow:borderw=3:x=8:y=8[t{i}];")
    fc += "".join(f"[t{i}]" for i in range(len(ok))) + f"hstack=inputs={len(ok)}" if len(ok) > 1 else "[t0]null"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", fc.rstrip(";"), "-frames:v", "1",
                    str(out / f"{tag}_hoja.jpg")], check=True)
for k, dst, pid in ok:
    print(f"{tag}_{k}  pexels.com/photo/{pid}")
