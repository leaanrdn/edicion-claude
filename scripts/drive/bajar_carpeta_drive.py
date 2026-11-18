"""bajar_carpeta_drive.py — baja una carpeta PÚBLICA (por link) de Google Drive, archivo por archivo.

El listado sale del HTML de la carpeta, NO de la API/búsqueda de Drive: la búsqueda devolvió 3 de 7
archivos sin avisar (memoria `drive-api-listado-incompleto`, 2026-09-22). Cada archivo se baja por
`drive.usercontent.google.com` con `confirm=t` (salta el aviso de «no se pudo escanear» de los
videos grandes). Un .docx se convierte además a `<nombre>.docx.md` (con `markitdown` o `pandoc`).

    python scripts/drive/bajar_carpeta_drive.py <URL o ID de carpeta> --tanda R66     # ⭐ el uso normal
    python scripts/drive/bajar_carpeta_drive.py <URL o ID> [<URL o ID> …] [--destino DIR]

⛔ **Las referencias de una tanda van a `Downloads/<TANDA>/_referencias/`** (IMPREVISTOS §7: los
videos de R64/R65 vivieron en el scratchpad; los de R66/R67 quedaron en `Downloads/RENOVADA 3/`
y hubo que moverlos). Con `--tanda` van ahí directo. Sin `--tanda` ni `--destino`, cada carpeta va a
`~/Downloads/<nombre de la carpeta en Drive>/` — ⚠ el Drive REUSA nombres («RENOVADA 4» fue R55 y
también R67): ese nombre no identifica una tanda. Lo ya bajado con el mismo tamaño no se vuelve a
bajar. Al final imprime cuántos listó el HTML y cuántos quedaron en disco.
"""
import html, re, shutil, subprocess, sys, urllib.request
from pathlib import Path


def fid(x):
    m = re.search(r"folders/([\w-]+)", x)
    return m.group(1) if m else x.strip()


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=120)


def listar(folder):
    h = get(f"https://drive.google.com/drive/folders/{folder}").read().decode("utf-8", "replace")
    titulo = html.unescape(re.search(r"<title>(.*?) - Google Drive</title>", h).group(1)).strip()
    filas, vistos = [], set()
    for i, tip in re.findall(r'data-id="([\w-]+)"[^>]*?data-tooltip="([^"]*)"', h):
        if i in vistos: continue
        vistos.add(i)
        tip = html.unescape(tip)
        # el tooltip es «<nombre> <tipo>»: el tipo son las últimas palabras (Video, Microsoft Word, …)
        m = re.match(r"(.+\.\w{2,5})\s+(.+)$", tip)
        nombre, tipo = (m.group(1), m.group(2)) if m else (tip, "")
        # 15-11 (H77): una subcarpeta no tiene extensión; su tooltip es «<nombre> Shared folder» (UI en inglés)
        # o «<nombre> Carpeta [compartida]» → antes caía como archivo y la bajada daba 404.
        c = re.match(r"(.+?)\s+((?:Shared\s+)?folder|Carpeta(?:\s+compartida)?)$", tip, re.I) if not m else None
        if c: nombre, tipo = c.group(1), "Carpeta"
        filas.append((i, nombre, tipo))
    return titulo, filas


def bajar(i, dest):
    url = f"https://drive.usercontent.google.com/download?id={i}&export=download&confirm=t"
    with get(url) as r:
        largo = int(r.headers.get("Content-Length") or 0)
        if dest.exists() and largo and dest.stat().st_size == largo:
            return "ya estaba"
        tmp = dest.with_suffix(dest.suffix + ".part")
        with open(tmp, "wb") as f: shutil.copyfileobj(r, f, 1 << 20)
    tmp.replace(dest)
    return f"{dest.stat().st_size / 1e6:.1f} MB"


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def docx_texto(docx):
    """Sin librerías: párrafos (títulos con #), tablas como filas «a | b», saltos de línea respetados."""
    import zipfile, xml.etree.ElementTree as ET
    body = ET.fromstring(zipfile.ZipFile(docx).read("word/document.xml")).find(W + "body")

    def par(p):
        s = "".join("\n" if n.tag in (W + "br", W + "cr") else "\t" if n.tag == W + "tab" else n.text or ""
                    for n in p.iter() if n.tag in (W + "t", W + "br", W + "cr", W + "tab"))
        st = p.find(f"{W}pPr/{W}pStyle")
        m = re.search(r"(?:Heading|Ttulo|Título)\s*(\d)", st.get(W + "val", "")) if st is not None else None
        return ("#" * int(m.group(1)) + " " + s) if m and s.strip() else s

    out = []
    for el in body:
        if el.tag == W + "p": out.append(par(el))
        elif el.tag == W + "tbl":
            for tr in el.iter(W + "tr"):
                out.append(" | ".join(" / ".join(par(p) for p in tc.iter(W + "p")).strip() for tc in tr.iter(W + "tc")))
            out.append("")
    return "\n".join(out)


def a_md(docx):
    md = docx.with_name(docx.name + ".md")
    for cmd in (["markitdown", str(docx)], ["pandoc", str(docx), "-t", "gfm", "--wrap=none"]):
        if shutil.which(cmd[0]):
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
            if r.returncode == 0 and r.stdout.strip():
                md.write_text(r.stdout, encoding="utf-8"); return md.name
    md.write_text(docx_texto(docx), encoding="utf-8")
    return md.name + " (conversor propio: texto y tablas, sin imágenes)"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    destino = None
    if "--destino" in args:
        k = args.index("--destino"); destino = Path(args[k + 1]); del args[k:k + 2]
    if "--tanda" in args:
        k = args.index("--tanda")
        _nom = args[k + 1].upper()
        _base = Path.home() / "Downloads" / _nom
        if not _base.is_dir():                   # 16-10: si ya existe con el TIPO (H29-REF) NO crear una carpeta corta paralela
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
            import tanda_nombre as _TN
            _x = _TN.dl_dir(_nom)
            _base = _x if _x.is_dir() else _base
        destino = _base / "_referencias"; del args[k:k + 2]
    for x in args:
        titulo, filas = listar(fid(x))
        carpeta = destino or Path.home() / "Downloads" / titulo
        carpeta.mkdir(parents=True, exist_ok=True)
        print(f"== {titulo}  ({len(filas)} en el HTML)  ->  {carpeta}")
        for i, nombre, tipo in filas:
            if tipo.lower().startswith("carpeta") or tipo.lower() == "folder":
                # 15-11 (H77): la subcarpeta («transcripciones») se baja a <carpeta>/<nombre>/, un nivel
                sub = carpeta / re.sub(r'[<>:"/\|?*]', "_", nombre); sub.mkdir(exist_ok=True)
                _, hijos = listar(i)
                print(f"   [subcarpeta] {nombre}  ({len(hijos)} en el HTML)  ->  {sub}")
                for j, n2, t2 in hijos:
                    if t2 == "Carpeta": print(f"      (sub-subcarpeta, no se baja) {n2}"); continue
                    d2 = sub / re.sub(r'[<>:"/\|?*]', "_", n2)
                    print(f"      {n2:57.57}  {bajar(j, d2)}", flush=True)
                    if d2.suffix.lower() == ".docx": print(f"         -> {a_md(d2)}")
                continue
            d = carpeta / re.sub(r'[<>:"/\\|?*]', "_", nombre)
            print(f"   {nombre:60.60}  {bajar(i, d)}", flush=True)
            if d.suffix.lower() == ".docx": print(f"      -> {a_md(d)}")
        en_disco = [p for p in carpeta.iterdir() if (p.is_file() and not p.name.endswith((".md", ".part")))
                    or (p.is_dir() and any(f for _, f, t in filas if t == "Carpeta" and p.name == re.sub(r'[<>:"/\|?*]', "_", f)))]
        print(f"   en disco: {len(en_disco)} de {len(filas)}")


if __name__ == "__main__":
    main()
