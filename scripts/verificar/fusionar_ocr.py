"""fusionar_ocr.py - pisa en el JSON del sistema (piloto Gemini) lo que el OCR mide mejor.

Uso (PYTHONUTF8=1):
    python scripts/verificar/fusionar_ocr.py <sistema.json> <texto_en_video.json> <salida.json>

Regla general (sin casos por video):
  subtitulo.hay / y_centro / altura_fija / tramos  <- OCR (posicion y estabilidad son geometria, no vision).
      Estilo, color, mayusculas, karaoke y texto se conservan de Gemini. Si el OCR no ve subtitulo
      se deja el de Gemini tal cual.
  overlays <- los de TEXTO salen del OCR (tiempos y caja medidos); los de FORMA sin texto
      (flecha, circulo, resaltado: el OCR no los ve) se conservan de Gemini; los de texto de Gemini que el
      OCR no confirma se descartan (en las pruebas eran texto de la imagen o inventados).
"""
import json
import sys
from pathlib import Path


def fusionar(sis, ocr):
    out = dict(sis)
    so = ocr.get("subtitulo") or {}
    sub = dict(sis.get("subtitulo") or {})
    if so.get("hay"):
        sub["hay"] = True
        sub["y_centro"] = so["y_centro"]
        sub["altura_fija"] = so["altura_fija"]
        sub["tramos"] = so.get("tramos")
        sub["fuente_pos"] = "ocr"
    out["subtitulo"] = sub
    ov = [dict(o, fuente="ocr") for o in ocr.get("overlays") or []]
    for o in sis.get("overlays") or []:
        if not o.get("texto"):
            ov.append(dict(o, fuente="gemini"))
    out["overlays"] = sorted(ov, key=lambda o: o["t0"])
    return out


def main(a):
    sis = json.load(open(a[0], encoding="utf8"))
    ocr = json.load(open(a[1], encoding="utf8"))
    Path(a[2]).parent.mkdir(parents=True, exist_ok=True)
    json.dump(fusionar(sis, ocr), open(a[2], "w", encoding="utf8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
