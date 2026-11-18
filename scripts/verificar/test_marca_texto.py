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
GOLDEN_SUBRAYADO = "3ea5182e7838013962171d993c5bd878"   # md5 de los cuadros RGBA de la v1 (antes del tachado v2 de 17-11)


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
sys.path.insert(0, str(REPO / "scripts"))
from comun import entradas as EN  # noqa: E402  (la tabla ÚNICA: los cuadros de la raya y la apertura del reemplazo salen de acá)
try:                                                    # cuadros del draw-on de la raya (tachado = subrayado, Leandro 17-11)
    NR = round(float(EN.curva("raya")["cuadros"]))
    chk("tabla: entradas.json trae tipos.raya (draw-on de la raya, una sola fuente)", True)
except ValueError as e_:
    NR = 4
    chk("tabla: entradas.json trae tipos.raya (draw-on de la raya, una sola fuente)", False, str(e_)[:120])
CB = EN.cuadros(EN.curva("blur"))                       # cuadros de la apertura «blur» (default del reemplazo)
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
    chk(f"tachado: la raya se dibuja en {NR} cuadros = los del subrayado (entradas.json tipos.raya)",
        sc["raya"]["cuadros"] == NR and NR >= 4, f"{sc['raya'].get('cuadros')} vs tabla {NR}")
    # ancho de la tinta MEDIDO (letra blanca, sin la nube) en el cuadro anterior a la raya (no el del sidecar)
    cols = np.where(blanco(F[kr - 1])[y0:y1].any(axis=0))[0]
    mx0, mx1 = (int(cols.min()), int(cols.max()) + 1) if cols.size else (x0, x1)
    chk("tachado: tinta medida ≈ tinta del sidecar (±6 px)", abs(mx0 - x0) <= 6 and abs(mx1 - x1) <= 6,
        f"medida {mx0}-{mx1} · sidecar {x0}-{x1}")
    ry, rg = sc["raya"]["y"], sc["raya"]["grosor"]          # y = fila de ARRIBA de la raya
    banda = (ry - 2, ry + rg + 2)

    def punta(k):                                           # columna más a la derecha con raya roja (−1 = no hay raya)
        c_ = np.where(rojo(F[k])[banda[0]:banda[1]].any(axis=0))[0]
        return int(c_.max()) if c_.size else -1
    cov0 = cobertura(rojo(F[kr]), *banda, mx0, mx1)
    chk("tachado: en t0 (inicio de la raya) todavía no hay raya", cov0 < 0.02, f"{cov0:.3f}")
    pts = [punta(kr + j) for j in range(1, NR + 1)]
    parciales = [j for j in range(1, NR) if 0 <= pts[j - 1] < pts[-1] - 2]
    chk("tachado: la raya se DIBUJA (como el subrayado): parcial en ≥ 3 cuadros intermedios, la punta siempre avanza",
        len(parciales) >= 3 and all(b > a for a, b in zip(pts, pts[1:])), f"puntas {pts}")
    covf = cobertura(rojo(F[kr + NR]), *banda, mx0, mx1)
    chk(f"tachado: en t0+{NR} (raya completa) cubre ≥ 95 % del ancho del texto", covf >= 0.95, f"{covf:.3f}")
    chk("tachado: la raya va de izquierda a derecha (t0+1 arranca en el borde izquierdo)",
        rojo(F[kr + 1])[banda[0]:banda[1], mx0:mx0 + 10].any() and not rojo(F[kr + 1])[banda[0]:banda[1], mx1 - 10:mx1].any())
    a0, a5, a6, a10 = (float(F[k][y0:y1, x0:x1, 3].mean()) for k in (0, 5, 6, 10))
    chk("tachado: fade de 6 cuadros (cuadro 0 ya se ve, sube, el 6 está lleno)",
        0 < a0 < a5 < a6 and abs(a6 - a10) < 1.0, f"{a0:.1f} {a5:.1f} {a6:.1f} {a10:.1f}")
    rx0, ry0, rx1, ry1 = sc["tinta_reemplazo"]
    debajo = lambda k: rojo(F[k])[y1 + 4:, :]
    alfa_rep = lambda k: float(F[k][ry0:ry1, rx0:rx1, 3].mean())
    kp = kr + NR                                            # el reemplazo arranca cuando la raya TERMINA
    chk("tachado: el reemplazo NO está mientras la raya se dibuja",
        all(alfa_rep(k) < 1.0 for k in range(kr, kp)), [round(alfa_rep(k), 1) for k in range(kr, kp)])
    ent = sc.get("entrada_reemplazo") or {}
    chk(f"tachado: el reemplazo entra con APERTURA «blur» de la tabla ({CB} cuadros) cuando la raya termina",
        ent.get("tipo") == "blur" and ent.get("cuadro") == kp and ent.get("cuadros") == CB, ent)
    nitido = lambda k: int((rojo(F[k]) & (F[k][..., 3] >= 250))[y1 + 4:, :].sum())   # letra roja LLENA (ni borrosa ni translúcida)
    nit = [nitido(k) for k in range(kp, kp + CB + 1)]
    al = [alfa_rep(k) for k in range(kp, kp + CB + 1)]
    chk("tachado: apertura del reemplazo: arranca borroso/translúcido (alfa sube cada cuadro; letra llena < 50 % y nunca baja)",
        al[0] > 1.0 and all(b > a for a, b in zip(al, al[1:])) and all(b >= a for a, b in zip(nit, nit[1:]))
        and nit[0] < 0.5 * nit[-1],
        f"nitidez {nit} · alfa {[round(x, 1) for x in al]}")
    quieto = nitido(kp + CB + 6)
    chk("tachado: terminada la apertura, el reemplazo queda nítido y quieto (rojo, debajo)",
        nit[-1] > 2000 and quieto == nit[-1] and np.array_equal(F[kp + CB], F[kp + CB + 6]), f"{nit[-1]} vs {quieto}")
    chk("tachado: reemplazo con mayúscula ×1,6 de la línea 1 (±0,05)",
        abs(sc["cap_reemplazo"] / sc["cap_texto"] - 1.6) <= 0.05, f"{sc['cap_reemplazo']} / {sc['cap_texto']}")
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

# 1b. otra apertura de la lista aprobada (pop = la escala de texto_pantalla.rg_pop, 0,80 → 1,06 → 1) y un tipo que no existe
mov_p = tmp / "tachado_pop.mov"
rc, log = correr(["tachado", "--out", str(mov_p), "--texto", "no es el estrés", "--reemplazo", "es el oído",
                  "--eventual-a", "42", "--pelo", "520", "--menton", "1010", "--entrada-reemplazo", "pop"])
chk("tachado --entrada-reemplazo pop: corre", rc == 0 and mov_p.exists(), log.strip()[-300:])
if rc == 0 and mov_p.exists():
    sp = json.loads(Path(str(mov_p) + ".json").read_text(encoding="utf-8"))
    Fp = cuadros(mov_p, *sp["lienzo"])
    kq, y1p = sp["entrada_reemplazo"]["cuadro"], sp["tinta_texto"][3]

    def ancho(k):
        c_ = np.where(rojo(Fp[k])[y1p + 4:].any(axis=0))[0]
        return int(c_.max() - c_.min() + 1) if c_.size else 0
    an = [ancho(kq + j) for j in range(0, 8)]
    chk("tachado pop: el reemplazo arranca más chico, se pasa y se asienta en su ancho", 0 < an[0] < an[-1] < max(an), an)
rc, log = correr(["tachado", "--out", str(tmp / "x.mov"), "--texto", "a", "--reemplazo", "b", "--entrada-reemplazo", "volar"])
chk("tachado --entrada-reemplazo inexistente: error que lista las válidas", rc != 0 and "blur" in log, log.strip()[-200:])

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
    chk(f"subrayado: la raya en {NR} cuadros de la MISMA tabla que el tachado", sc["raya"]["cuadros"] == NR, sc["raya"])
    import hashlib  # noqa: E402
    md5 = hashlib.md5(subprocess.run(["ffmpeg", "-v", "error", "-i", str(mov2), "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
                                     capture_output=True).stdout).hexdigest()
    chk("subrayado GOLDEN: sin flags nuevos, los cuadros son byte-iguales a la v1 (17-11)", md5 == GOLDEN_SUBRAYADO, md5)

print(f"\n{'VERDE' if not FALLAS else 'ROJO'} — {len(FALLAS)} falla(s)")
sys.exit(1 if FALLAS else 0)
