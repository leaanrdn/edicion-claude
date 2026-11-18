# -*- coding: utf-8 -*-
"""test_cartel_reflow_caja.py — 16-11 (HERRAMIENTA A2): `cartel_caracteres` 12 % rojo de entrada, 77 % sigue tras «arreglar». Dos causas:
(A) HERRAMIENTA — `texto_estandar.partir_renglones` respetaba A CIEGAS los «\\n» del texto aunque dieran 4 renglones o un renglón de
    23 car. (H70-LEAN ad3 «Se rieron / cuando dije que / el zumbido en el oído / se podía revertir», H71-LEAN ad1 «La pastilla para
    dormir» = 23): avisaba «reescribir más corto» y quemaba igual → rojo. Ahora, si los «\\n» no entran, re-parte LAS MISMAS PALABRAS
    (mismo orden) en ≤ 3 renglones válidos; el aviso queda sólo si ni así entra (H70-LEAN ad1: hay que reescribir).
    Consumidores: texto_estandar.info_cartel → texto_pantalla (cartel estándar) y cartel_auto (renglones fijos); eventual_tipografia.
(B) GATE — CON caja clara sobre fondo claro la diferencia final_txt − final PIERDE el borde de la caja y mide la letra (H72-LEAN ad7
    70,9 % vs 74,4 % quemado; ad5 «¿Cómo lo pedís?» 70,3 vs 75,0). La diferencia nunca inventa caja: si el PNG quemado (sidecar
    `ancho_pct`) es más ancho, manda el sidecar.
Forma copiada de test_cartel_ancho.py (chk/fallas, import directo del módulo) + video sintético como test_x2_subs_mvzonas.py.
Uso: "C:/Program Files/Python312/python.exe" -P scripts/verificar/test_cartel_reflow_caja.py   (exit 0 = pasa)"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import texto_estandar as TE  # noqa: E402
import cartel_caracteres as C  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra else ""))
    if not ok:
        fallas.append(n)


def valido(lns, mayus=False):
    return len(lns) <= TE.MAX_RENGLONES and all(len(TE._sin_marcas(l)) <= TE.max_chars(l, mayus) for l in lns)


def mismas_palabras(a, lns):
    return a.replace("\n", " ").split() == " ".join(lns).split()


# ── A. partir_renglones: los «\n» que no entran se re-parten con las mismas palabras ─────────────────────────────────
for nom, tx in (("H71-LEAN ad1 (renglón de 23 car.)", "La pastilla para dormir\nno te baja el zumbido\nen el oído"),
                ("H70-LEAN ad3 (4 renglones)", "Se rieron\ncuando dije que\nel zumbido en el oído\nse podía revertir")):
    lns, av = TE.partir_renglones(tx)
    chk(f"{nom}: ≤3 renglones válidos sin aviso", valido(lns) and av is None, f"{lns} aviso={av}")
    chk(f"{nom}: mismas palabras, mismo orden", mismas_palabras(tx, lns), str(lns))

tx = "Doce años poniendo\ngrillos en el celular\npor el zumbido\nen el oído"      # H70-LEAN ad1: ni re-partido entra (25 car.)
lns, av = TE.partir_renglones(tx)
chk("H70-LEAN ad1: no entra ni re-partido → aviso «reescribir más corto»", av == "reescribir más corto", f"{lns} aviso={av}")

tx = "La tele prendida.\nEl ruido blanco.\n¿Y el pitido sigue?"                  # H70-LEAN ad7: los «\n» válidos se respetan
lns, av = TE.partir_renglones(tx)
chk("«\\n» válidos: se respetan tal cual", lns == tx.split("\n") and av is None, str(lns))
lns, av = TE.partir_renglones("ENVÍO GRATIS\nA TODO EL PAÍS HOY MISMO", mayusculas=True)
chk("MAYÚSCULAS: re-parte a ≤15 car.", valido(lns, True) and av is None and mismas_palabras("ENVÍO GRATIS A TODO EL PAÍS HOY MISMO", lns), str(lns))
lns, av = TE.partir_renglones("Si tomás uno por día bajás de peso sin dieta")
chk("sin «\\n»: igual que antes (parte solo)", valido(lns) and av is None, str(lns))

ttf = EDIC / "fonts" / "Poppins" / "Poppins-Bold.ttf"
if ttf.exists():
    inf = TE.info_cartel("La pastilla para dormir\nno te baja el zumbido\nen el oído", ttf)
    chk("info_cartel (texto_pantalla/cartel_auto) recibe el re-partido", valido(inf["renglones"]) and inf["aviso"] is None,
        f"{inf['renglones']} aviso={inf['aviso']}")


# ── B. gate: caja blanca sobre fondo claro → la diferencia pierde la caja; manda el PNG quemado del sidecar ───────────
def video(ruta, cuadro, seg=2, fps=10):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "1080x1920", "-r", str(fps),
                          "-i", "-", "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv420p", str(ruta)], stdin=subprocess.PIPE)
    for _ in range(seg * fps):
        p.stdin.write(cuadro.tobytes())
    p.stdin.close()
    p.wait()


T = Path(tempfile.mkdtemp(prefix="test_cartel_caja_"))
try:
    ed = T / "ad1" / "edit"
    ed.mkdir(parents=True)
    fondo = np.full((1920, 1080), 235, np.uint8)                 # pared clara
    con = fondo.copy()
    con[290:470, 135:945] = 255                                  # CAJA blanca 810 px = 75 % (diferencia 20 < umbral 60)
    con[320:372, 250:830] = 20                                   # renglón 1 (letra negra, 580 px)
    con[392:444, 300:780] = 20                                   # renglón 2
    video(ed / "final.mp4", fondo)
    video(ed / "final_txt.mp4", con)
    texto = "¿Cuánto tarda Mentra\nen bajar el zumbido"
    (T / "_edicion.json").write_text(json.dumps({"ad1": {"cartel": [{"texto": texto, "opts": "--estilo blanca --desde 0 --hasta 2"}]}}),
                                     encoding="utf-8")
    (ed / "final_txt.json").write_text(json.dumps({"texto": texto, "estilo": "blanca", "fs": 70, "ancho_pct": 75.0,
                                                   "renglones_texto": texto.split("\n"), "desde": 0.0, "hasta": 2.0}), encoding="utf-8")
    res = C.medir_pieza(T, "ad1", video=True, cuadros=3)
    r = res["textos"][0] if res["textos"] else {}
    chk("caja clara sobre fondo claro: mide la CAJA quemada (75 %), no la letra", abs((r.get("ancho_pct") or 0) - 75.0) <= 1.0,
        f"ancho {r.get('ancho_pct')} % · {r.get('rojos')}")
    chk("caja clara sobre fondo claro: sin rojo de ancho", not any("mide" in x for x in r.get("rojos", [])), str(r.get("rojos")))
    # el sidecar NUNCA achica lo que el video ve (dos carteles juntos / caja más ancha en el video): manda el mayor
    (ed / "final_txt.json").write_text(json.dumps({"texto": texto, "estilo": "blanca", "fs": 70, "ancho_pct": 40.0,
                                                   "renglones_texto": texto.split("\n"), "desde": 0.0, "hasta": 2.0}), encoding="utf-8")
    C._CACHE.clear()
    r = C.medir_pieza(T, "ad1", video=True, cuadros=3)["textos"][0]
    chk("sidecar más angosto que el video: manda el video", (r.get("ancho_pct") or 0) > 50, f"ancho {r.get('ancho_pct')} %")

    # ── C. render real (texto_pantalla): los renglones que partió info_cartel NO se vuelven a partir. Con CONTORNO el trazo
    #       (2·0,09·fs) no estaba en la cuenta del wrap → «para dormir no te baja» salía «para dormir no te / baja» (4 renglones) ──
    vd = T / "tp"
    vd.mkdir()
    video(vd / "base.mp4", np.full((1920, 1080), 90, np.uint8), seg=3)
    for est in ("contorno", "blanca"):
        sal = vd / f"final_txt_{est}.mp4"
        p = subprocess.run([sys.executable, "-P", str(EDIC / "texto_pantalla.py"), "La pastilla para dormir\nno te baja el zumbido\nen el oído",
                            "--video", str(vd / "base.mp4"), "--out-video", str(sal), "--estilo", est, "--desde", "0", "--hasta", "2",
                            "--lado", "arriba", "--sin-hueco"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        sc = sal.with_suffix(".json")
        rt = json.loads(sc.read_text(encoding="utf-8")).get("renglones_texto") if sc.exists() else None
        chk(f"texto_pantalla {est}: quema los 3 renglones re-partidos (no 4)", bool(rt) and valido(rt) and len(rt) == 3,
            f"rc={p.returncode} renglones={rt} {(p.stdout + p.stderr)[-200:] if not rt else ''}")
finally:
    shutil.rmtree(T, ignore_errors=True)

print("\nTODO PASA" if not fallas else f"\n{len(fallas)} FALLA(S): {fallas}")
sys.exit(1 if fallas else 0)
