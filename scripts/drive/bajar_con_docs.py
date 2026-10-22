"""Usa bajar_carpeta_drive (sin tocarlo) y además: Google Docs -> .docx exportado + .md; subcarpetas -> recursivo."""
import re, sys, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bajar_carpeta_drive as B

sys.stdout.reconfigure(encoding="utf-8")


def limpio(n):
    return re.sub(r'[<>:"/\\|?*]', "_", n).strip()


def exportar_doc(i, dest):
    url = f"https://docs.google.com/document/d/{i}/export?format=docx"
    with B.get(url) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f, 1 << 20)
    return B.a_md(dest)


def carpeta(fid, dest, nivel=0):
    titulo, filas = B.listar(fid)
    dest.mkdir(parents=True, exist_ok=True)
    pre = "   " * nivel
    print(f"{pre}== {titulo} ({len(filas)}) -> {dest}", flush=True)
    for i, nombre, tipo in filas:
        t = tipo.lower()
        try:
            if t.startswith("carpeta") or t == "folder" or nombre.endswith(" Carpeta"):
                carpeta(i, dest / limpio(re.sub(r"\s+Carpeta$", "", nombre)), nivel + 1)
            elif nombre.endswith(" Google Docs") or "google docs" in t:
                n = limpio(re.sub(r"\s+Google Docs$", "", nombre)) + ".docx"
                print(f"{pre}   {n:60.60}  doc -> {exportar_doc(i, dest / n)}", flush=True)
            else:
                d = dest / limpio(nombre)
                print(f"{pre}   {nombre:60.60}  {B.bajar(i, d)}", flush=True)
                if d.suffix.lower() == ".docx": print(f"{pre}      -> {B.a_md(d)}")
        except Exception as e:
            print(f"{pre}   !! {nombre}: {e}", flush=True)


if __name__ == "__main__":
    carpeta(B.fid(sys.argv[1]), Path(sys.argv[2]))
