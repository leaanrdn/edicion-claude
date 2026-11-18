# -*- coding: utf-8 -*-
"""test_marca_texto.py — 17-11 (XC P4 TACHADO-SUBRAYADO): `scripts/componer/marca_texto.py` = D05 (tachado + sustitución) y
D06 (subrayado que se dibuja bajo una palabra), texto DINÁMICO con alfa para `overlay_alfa.py`.

    python -P scripts/verificar/test_marca_texto.py      (rc 0 = todo verde)

Corre el script en %TEMP% (sin video: sólo el .mov ProRes 4444 + su sidecar), decodifica el .mov a RGBA y MIDE en los píxeles:
  tachado   · 4 s = 120 cuadros · la línea 1 entra en fade de 6 cuadros (cuadro 0 ya se ve, sube hasta el 6) ·
            · la raya ROJA se dibuja de izquierda a derecha en 2 cuadros: en t0 (inicio de la raya) no hay raya, en t0+1 parcial,
              en t0+2 cubre ≥ 95 % del ancho de la tinta de la línea 1 (EL criterio del paquete) ·
            · el reemplazo (rojo) recién aparece con la raya completa, DEBAJO, con mayúscula ×1,6 de la línea 1 ·
            · la letra = la A pedida (MAYÚS sin B) · el sidecar pide `ocultar_sub` = [editar._inicio_oculto(desde), hasta + 0,05]
  subrayado · raya BLANCA de 3 px bajo la palabra: t0+2 parcial, t0+4 ≥ 95 % del ancho de la palabra; nada debajo de las otras.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "componer" / "marca_texto.py"
FALLAS = []


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + ("" if ok else f"  ({info})"))
    if not ok:
        FALLAS.append(nombre)


def correr(args):
    r = subprocess.run([sys.executable, "-P", str(SCRIPT)] + args, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def cuadros(mov, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mov), "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
                         capture_output=True).stdout
    n = len(raw) // (w * h * 4)
    return np.frombuffer(raw[:n * w * h * 4], np.uint8).reshape(n, h, w, 4)


def rojo(fr):
    r, g, b, a = (fr[..., i].astype(int) for i in range(4))
    return (a > 128) & (r > 150) & (g < 110) & (b < 110)


def blanco(fr):
    r, g, b, a = (fr[..., i].astype(int) for i in range(4))
    return (a > 128) & (r > 200) & (g > 200) & (b > 200)


def cobertura(mask, y0, y1, x0, x1):
    """Fracción de columnas de [x0, x1) con al menos un píxel de la máscara entre las filas [y0, y1)."""
    cols = mask[max(0, y0):y1, x0:x1].any(axis=0)
    return float(cols.mean()) if cols.size else 0.0


tmp = Path(tempfile.mkdtemp(prefix="test_marca_texto_"))

# ─────────────────────────────── 1. tachado ───────────────────────────────
mov = tmp / "tachado.mov"
rc, log = correr(["tachado", "--out", str(mov), "--texto", "no es el estrés", "--reemplazo", "es el oído",
                  "--eventual-a", "42", "--desde", "10.0", "--pelo", "520", "--menton", "1010"])
chk("tachado: el script corre (rc 0)", rc == 0 and mov.exists(), log.strip()[-400:])
if rc == 0 and mov.exists():
    sc = json.loads(Path(str(mov) + ".json").read_text(encoding="utf-8"))
    W, H = sc["lienzo"]
    F = cuadros(mov, W, H)
    chk("tachado: 4 s = 120 cuadros", len(F) == 120 and sc["cuadros"] == 120, f"{len(F)} / {sc.get('cuadros')}")
    x0, y0, x1, y1 = sc["tinta_texto"]
    kr = sc["raya"]["cuadro"]
    chk("tachado: la raya arranca 0,5 s después del texto (cuadro 15)", kr == 15, kr)
    # ancho de la tinta MEDIDO (letra blanca, sin la nube) en el cuadro anterior a la raya (no el del sidecar)
    cols = np.where(blanco(F[kr - 1])[y0:y1].any(axis=0))[0]
    mx0, mx1 = (int(cols.min()), int(cols.max()) + 1) if cols.size else (x0, x1)
    chk("tachado: tinta medida ≈ tinta del sidecar (±6 px)", abs(mx0 - x0) <= 6 and abs(mx1 - x1) <= 6,
        f"medida {mx0}-{mx1} · sidecar {x0}-{x1}")
    ry, rg = sc["raya"]["y"], sc["raya"]["grosor"]          # y = fila de ARRIBA de la raya
    banda = (ry - 2, ry + rg + 2)
    cov = [cobertura(rojo(F[k]), *banda, mx0, mx1) for k in (kr, kr + 1, kr + 2)]
    chk("tachado: en t0 (inicio de la raya) todavía no hay raya", cov[0] < 0.02, f"{cov[0]:.3f}")
    chk("tachado: en t0+1 la raya va por la mitad (parcial)", 0.30 < cov[1] < 0.95, f"{cov[1]:.3f}")
    chk("tachado: en t0+2 la raya cubre ≥ 95 % del ancho del texto", cov[2] >= 0.95, f"{cov[2]:.3f}")
    chk("tachado: la raya va de izquierda a derecha (t0+1 arranca en el borde izquierdo)",
        rojo(F[kr + 1])[banda[0]:banda[1], mx0:mx0 + 10].any() and not rojo(F[kr + 1])[banda[0]:banda[1], mx1 - 10:mx1].any())
    a0, a5, a6, a10 = (float(F[k][y0:y1, x0:x1, 3].mean()) for k in (0, 5, 6, 10))
    chk("tachado: fade de 6 cuadros (cuadro 0 ya se ve, sube, el 6 está lleno)",
        0 < a0 < a5 < a6 and abs(a6 - a10) < 1.0, f"{a0:.1f} {a5:.1f} {a6:.1f} {a10:.1f}")
    debajo = lambda k: rojo(F[k])[y1 + 4:, :]
    chk("tachado: el reemplazo NO está antes de la raya completa (t0+1)", debajo(kr + 1).sum() < 50, int(debajo(kr + 1).sum()))
    chk("tachado: el reemplazo aparece con la raya completa (t0+2), rojo y debajo", debajo(kr + 2).sum() > 2000,
        int(debajo(kr + 2).sum()))
    chk("tachado: reemplazo con mayúscula ×1,6 de la línea 1 (±0,05)",
        abs(sc["cap_reemplazo"] / sc["cap_texto"] - 1.6) <= 0.05, f"{sc['cap_reemplazo']} / {sc['cap_texto']}")
    rx0, ry0, rx1, ry1 = sc["tinta_reemplazo"]
    chk("tachado: reemplazo debajo de la línea 1", ry0 > y1, f"{ry0} vs {y1}")
    ab = sc.get("tipografia_ab") or {}
    chk("tachado: letra = la A pedida (42 Epilogue) y MAYÚS sin B",
        ab.get("a") == "fonts/EventualA/42-epilogue.ttf" and sc["texto"] == "NO ES EL ESTRÉS"
        and sc["reemplazo"] == "ES EL OÍDO", f"{ab.get('a')} · {sc.get('texto')} · {sc.get('reemplazo')}")
    sys.path.insert(0, str(REPO))
    import editar  # noqa: E402  (la ventana del sub sale de la MISMA función que usa editar.py para los eventuales)
    esperado = [[editar._inicio_oculto(10.0), round(14.0 + editar.MARGEN_OCULTAR_SUB[1], 3)]]
    chk("tachado: sidecar pide ocultar_sub = [_inicio_oculto(desde), hasta + 0,05]", sc.get("ocultar_sub") == esperado,
        f"{sc.get('ocultar_sub')} vs {esperado}")
    chk("tachado: posición fuera de la cara (pelo 520 / mentón 1010 → abajo, tinta debajo del mentón + 30)",
        sc["pegar"]["y"] + y0 >= 1010 + 30, f"y {sc['pegar']['y']} + {y0}")

# ─────────────────────────────── 2. subrayado ───────────────────────────────
mov2 = tmp / "subrayado.mov"
rc, log = correr(["subrayado", "--out", str(mov2), "--texto", "falta de tiempo", "--subrayar", "tiempo",
                  "--eventual-a", "42", "--pelo", "520", "--menton", "1010"])
chk("subrayado: el script corre (rc 0)", rc == 0 and mov2.exists(), log.strip()[-400:])
if rc == 0 and mov2.exists():
    sc = json.loads(Path(str(mov2) + ".json").read_text(encoding="utf-8"))
    W, H = sc["lienzo"]
    F = cuadros(mov2, W, H)
    px0, py0, px1, py1 = sc["tinta_palabra"]
    tx0, ty0, tx1, ty1 = sc["tinta_texto"]
    ks, ry, rg = sc["raya"]["cuadro"], sc["raya"]["y"], sc["raya"]["grosor"]
    chk("subrayado: grosor 3 px", rg == 3, rg)
    chk("subrayado: la raya va DEBAJO de la palabra", ry >= py1, f"raya {ry} · palabra hasta {py1}")
    banda = (ry - 2, ry + rg + 2)
    cov = [cobertura(blanco(F[k]), *banda, px0, px1) for k in (ks, ks + 2, ks + 4)]
    chk("subrayado: en t0 no hay raya", cov[0] < 0.02, f"{cov[0]:.3f}")
    chk("subrayado: en t0+2 parcial", 0.20 < cov[1] < 0.95, f"{cov[1]:.3f}")
    chk("subrayado: en t0+4 cubre ≥ 95 % del ancho de la palabra", cov[2] >= 0.95, f"{cov[2]:.3f}")
    fila = blanco(F[ks + 4])[:, (px0 + px1) // 2]
    alto = int(fila[ry - 2:ry + rg + 3].sum())
    chk("subrayado: la raya mide 3 px de alto (±1)", abs(alto - 3) <= 1, alto)
    otras = cobertura(blanco(F[ks + 4]), *banda, tx0, max(tx0 + 1, px0 - 12))
    chk("subrayado: nada subrayado bajo las otras palabras", otras < 0.02, f"{otras:.3f}")
    chk("subrayado: letra A en MAYÚS", sc["texto"] == "FALTA DE TIEMPO", sc.get("texto"))

print(f"\n{'VERDE' if not FALLAS else 'ROJO'} — {len(FALLAS)} falla(s)")
sys.exit(1 if FALLAS else 0)
