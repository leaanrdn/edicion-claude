# -*- coding: utf-8 -*-
"""pagina_auditoria_broll.py — arma la PÁGINA de feedback (Artifact con base de datos) desde el set de
`auditoria_broll.py`: una tarjeta por elección de b-roll (cuadro del entregable + frase dicha + clip + lo que el
sistema sabía del clip) con botones PEGA / NO PEGA / DUDOSO, «¿la descripción es correcta?», motivos y «mejor sería…».

    python scripts/verificar/pagina_auditoria_broll.py analisis/auditoria-broll/R4.json
    → analisis/auditoria-broll/R4-pagina.html  (publicar con Artifact, capabilities {"db": {}})

Leandro 07-10 («los b-rolls no pegan… auditoría muestreo + feedback manual yo»). Las respuestas viven en la base del
artifact, colección `feedback`, doc = id de la fila con «.» → «_»; se bajan con ArtifactData list → `R4-feedback.json`.
Re-correr cuando el índice tenga más descripciones (Gemma local) y republicar al MISMO archivo: las respuestas quedan.
"""
import base64
import html
import io
import json
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ANCHO = 216


def thumb(p):
    try:
        with Image.open(p) as im:
            im = im.convert("RGB")
            im.thumbnail((ANCHO, ANCHO * 2))
            b = io.BytesIO()
            im.save(b, "JPEG", quality=72)
            return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    except (OSError, TypeError):
        return ""


def contexto(oracion, frase, n=14):
    """La frase tapada con hasta n palabras antes y después (el timeline casi no trae puntuación)."""
    o, f = oracion.split(), frase.split()
    for i in range(len(o) - len(f) + 1):
        if [w.lower().strip(",.") for w in o[i:i + len(f)]] == [w.lower().strip(",.") for w in f]:
            a, b = max(0, i - n), min(len(o), i + len(f) + n)
            return ("… " if a else "") + " ".join(o[a:i]), " ".join(o[i:i + len(f)]), " ".join(o[i + len(f):b]) + (" …" if b < len(o) else "")
    return "", frase, ""


def main():
    src = Path(sys.argv[1])
    d = json.loads(src.read_text(encoding="utf-8"))
    filas = []
    for r in d["filas"]:
        s = r.get("sistema") or {}
        antes, tap, despues = contexto(r.get("oracion") or "", r.get("frase_tapada") or "")
        c = r.get("corregido_0710") or {}
        filas.append({
            "id": r["id"].replace(".", "_"), "proy": r["proyecto"].replace("FOUNDER-R4-", ""), "pieza": r["pieza"],
            "t0": round(r["t0"], 1), "t1": round(r["t1"], 1), "modo": r.get("modo") or "—",
            "clip": r["clip"], "antes": antes, "tap": tap, "despues": despues,
            "desc": s.get("descripcion") or "", "sirve": (s.get("sirve_para") or [])[:3],
            "estilo": s.get("real_o_3d") or s.get("estilo") or "", "persona": s.get("hay_persona"),
            "texto": s.get("texto_visible") or "", "endcard": bool(s.get("es_endcard")), "modelo": s.get("modelo") or "",
            "img": thumb(r["frame"]) if r.get("frame") else "",
            "reemplazado": r.get("estado") == "reemplazado",
            "corr": {"malo": c.get("malo", ""), "reemplazo": c.get("reemplazo", ""), "nota": c.get("nota", "")} if c else None,
        })
    plantilla = (Path(__file__).with_name("pagina_auditoria_broll.html")).read_text(encoding="utf-8")
    out = src.with_name(src.stem + "-pagina.html")
    datos = json.dumps(filas, ensure_ascii=False).replace("</", "<\\/")
    out.write_text(plantilla.replace("/*__DATOS__*/[]", datos), encoding="utf-8")
    print(f"{out} · {len(filas)} filas · {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
