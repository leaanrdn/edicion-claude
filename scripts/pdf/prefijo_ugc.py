# -*- coding: utf-8 -*-
"""prefijo_ugc.py — todo prompt de IMAGEN (Nanobanana) de un b-roll REALISTA arranca con «ugc, iphone shot.» (o su
variante: «ugc, POV:», «ugc, iphone selfie shot.»). Leandro 03-11: «en los prompts nanobanana, el b-roll si es realista
(si ugc, no render, 3d u otro) no debe perder la nomenclatura de 'ugc, iphone shot' o similar. veo que lo olvidaste y
pones directamente "Close-up.." o "Primer plano.."» — H29 v9: 9 PRODUCT de c2 sin el prefijo.

    python scripts/pdf/prefijo_ugc.py <config.json> [--seco]      (--seco: sólo lista; rc 1 si hay algo que arreglar)

Realista = todo lo que NO es: estilo 3D (3D DIGITAL / 3D GOLDEN) · prompt con render / 3d / ilustración / dibujo /
animado / pixar / cartoon / 2D / infografía / pizarra · derivada «Sobre «X»: …» (sale de otra imagen, no lleva prefijo,
`reglas/PROMPTS-E-IMAGENES.md` § POV). Al realista sin «ugc» se le antepone «ugc, iphone shot. » (formato de la era R,
19-10: PRODUCT = «ugc, iphone shot. Close-up del frasco…», ACTING = «ugc, iphone shot. <persona>…»).
Sólo las filas de «B-ROLL …». Idempotente. Lo corre solo `pdf_produccion_desde_bloques.py`; un doc de LO QUE FALTA
(config armado aparte), a mano antes de guardarlo en `analisis/` (junto con `avatar_a_adjuntar.py`).
"""
import json
import re
import sys
from pathlib import Path

PREFIJO = "ugc, iphone shot. "
NB_RE = re.compile(r"(<b>Nanobanana:</b>\s*)(.*?)(?=<br/>|$)", re.S)
NO_REALISTA = re.compile(r"\brender\b|\b3d\b|ilustraci|dibujo|animad|pixar|cartoon|\b2d\b|infograf|pizarr", re.I)
ESTILO_RE = re.compile(r"color='#888888'>([A-ZÁÉÍÓÚ0-9 ]+?) ·")


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def necesita(prompt, estilo=""):
    p = _txt(prompt)
    return bool(p) and not (p.lower().startswith("ugc") or p.startswith("Sobre «") or estilo.startswith("3D")
                            or NO_REALISTA.search(p))


def arreglar_video(v, aplicar=True):
    """-> [ids de b-roll a los que les faltaba el prefijo] de UNA pieza (y se lo pone si `aplicar`)."""
    out = []
    for s in v.get("secciones") or []:
        if not (s.get("tabla") and str(s.get("t", "")).startswith("B-ROLL")):
            continue
        for fila in s["tabla"]["rows"]:
            m = NB_RE.search(fila[-1])
            est = ESTILO_RE.search(fila[0])
            if not m or not necesita(m.group(2), est.group(1).strip() if est else ""):
                continue
            ident = re.search(r"<b>([^<]+)</b>", fila[0])
            out.append(ident.group(1) if ident else "?")
            if aplicar:
                fila[-1] = fila[-1][:m.start(2)] + PREFIJO + m.group(2).lstrip() + fila[-1][m.end(2):]
    return out


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    p, seco = Path(argv[0]), "--seco" in argv
    cfg = json.loads(p.read_text(encoding="utf-8"))
    total = 0
    for v in cfg["videos"]:
        ids = arreglar_video(v, aplicar=not seco)
        total += len(ids)
        if ids:
            print(f"{v['n']}: {len(ids)} b-roll realista sin «ugc, iphone shot.» — {', '.join(ids)}")
    print(f"total: {total} {'a arreglar' if seco else 'arreglados'}")
    if not seco and total:
        p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 1 if (seco and total) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
