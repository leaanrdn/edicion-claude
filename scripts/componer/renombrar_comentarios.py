"""renombrar_comentarios.py — nombra cada captura de comentario con el TEXTO que muestra (OCR local, 0 tokens).

Uso:
  .venv-voz/Scripts/python.exe scripts/componer/renombrar_comentarios.py            # propone (no toca nada)
  .venv-voz/Scripts/python.exe scripts/componer/renombrar_comentarios.py --aplicar  # renombra + agrega a _RENOMBRADOS.md
  ... --nombres fix.json   # {"archivo.png": "Texto corregido"} pisa la propuesta del OCR (acentos, cifras)
  ... --carpeta <dir>      # default Downloads/comments

Toma sólo las capturas SIN nombrar todavía (`postfully-*`, `ad*.png`, o lo que no esté en _RENOMBRADOS.md).
OCR = RapidOCR (sólo en .venv-voz) con la imagen ampliada 2× (a 1× confunde «10» con «e1o»).
Saca el encabezado («Respondiendo a @x», «Responde al comentario de x», «Reply to x's comment»), los «¿?¡!:»
(Windows no acepta «?» ni «:») y deja las comas. El OCR pierde ACENTOS y a veces la «¿» inicial sale «i»/«;»/«2»:
revisar la propuesta y corregir con --nombres antes de --aplicar. Duplicados exactos (mismo md5) → « (2)».
"""
import argparse, hashlib, json, os, re, sys

HDR = re.compile(r"^(respondiendo ?a|responde ?al ?comentario ?de|reply(ing)? ?to)\b", re.I)


def ocr_lineas(ocr, ruta):
    import numpy as np
    from PIL import Image
    im = Image.open(ruta).convert("RGB")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    r, _ = ocr(np.array(im))
    return [t.strip() for _, t, _s in (r or []) if t.strip()]


def es_usuario(s):
    return " " not in s and (("@" in s) or re.search(r"[._\d]", s) is not None)


def limpiar(lineas):
    out, saltar_usuario = [], False
    for s in lineas:
        if HDR.match(s):
            resto = HDR.sub("", s).strip(" @'’s")
            saltar_usuario = not resto          # el usuario viene en la línea siguiente
            continue
        if s.lower() in ("comment", "comentario") or "@" in s:
            saltar_usuario = False
            continue
        if saltar_usuario and (es_usuario(s) or " " not in s):   # «Sandragomez» no lleva ni . ni _
            saltar_usuario = False
            continue
        saltar_usuario = False
        out.append(s)
    t = " ".join(out)
    t = re.sub(r"^[;:i2¿¡](?=[A-ZÁÉÍÓÚÑ])", "", t)          # «¿» inicial mal leída
    t = re.sub(r"[¿?¡!:*\"<>|/\\]", "", t)
    t = re.sub(r"\.\s+(?=\S)", ", ", t)                     # punto intermedio → coma
    t = re.sub(r"\s+", " ", t).strip(" .,;")
    return t[:1].upper() + t[1:] if t else t


def ya_renombrados(carpeta):
    p = os.path.join(carpeta, "_RENOMBRADOS.md")
    if not os.path.exists(p):
        return set()
    return {m.group(1).strip() for m in re.finditer(r"^\| (.+?) \|", open(p, encoding="utf-8").read(), re.M)}


def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # consola cp1252 rompía el print de «→» (26-10)
    ap = argparse.ArgumentParser()
    ap.add_argument("--carpeta", default=os.path.expanduser(r"~\Downloads\comments"))
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--nombres", help="json {archivo: texto} que pisa al OCR")
    ap.add_argument("--solo", action="append", help="sólo este archivo (repetible); el resto queda como está")
    a = ap.parse_args()
    d = a.carpeta
    hechos = ya_renombrados(d)
    fix = json.load(open(a.nombres, encoding="utf-8")) if a.nombres else {}
    pend = sorted(f for f in os.listdir(d)
                  if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")) and f not in hechos
                  and (f.startswith("postfully-") or re.match(r"^ad\w*\.png$", f, re.I) or f in fix)
                  and (not a.solo or f in a.solo))
    if not pend:
        print("nada nuevo para nombrar"); return
    ocr = None
    if any(f not in fix for f in pend):
        from rapidocr_onnxruntime import RapidOCR
        ocr = RapidOCR()
    existentes = {f.lower() for f in os.listdir(d)}
    hashes = {}
    plan = []
    for f in pend:
        texto = fix.get(f) or limpiar(ocr_lineas(ocr, os.path.join(d, f)))
        ext = os.path.splitext(f)[1]
        h = md5(os.path.join(d, f))
        nuevo, n = texto + ext, 2
        while nuevo.lower() in existentes:
            nuevo = f"{texto} ({n}){ext}"; n += 1
        existentes.add(nuevo.lower())
        dup = f"  ⚠ IGUAL a {hashes[h]}" if h in hashes else ""
        hashes.setdefault(h, nuevo)
        plan.append((f, nuevo))
        print(f"{f}  →  {nuevo}{dup}")
    if not a.aplicar:
        print("\n(propuesta; revisar acentos/cifras, corregir con --nombres y correr con --aplicar)"); return
    filas = []
    for f, nuevo in plan:
        os.rename(os.path.join(d, f), os.path.join(d, nuevo))
        filas.append(f"| {nuevo} | {f} |")
    p = os.path.join(d, "_RENOMBRADOS.md")
    if not os.path.exists(p):
        open(p, "w", encoding="utf-8").write("# Comentarios — nombre = texto del comentario\n\n"
                                             "| nombre nuevo | nombre anterior |\n|---|---|\n")
    open(p, "a", encoding="utf-8").write("\n".join(filas) + "\n")
    print(f"{len(plan)} renombrados → {p}")


if __name__ == "__main__":
    sys.exit(main())
