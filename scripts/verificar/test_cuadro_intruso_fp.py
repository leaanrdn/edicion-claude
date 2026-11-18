# -*- coding: utf-8 -*-
"""`cuadro_intruso` sin sus falsos positivos medidos, y sin perder los intrusos de verdad (16-11, HERRAMIENTA B).

    python -P scripts/verificar/test_cuadro_intruso_fp.py      (exit 0 = todo pasa)

⛔ POR QUÉ EXISTE. `cuadro_intruso` (gate NO declarable: en una costura de tomas es el «corte bug») dio 4 % de rojo de
entrada y 62 % siguió rojo tras re-chequear. El gate mira la LUMA MEDIA de 9 celdas: un cuadro es intruso si en una
celda se aleja de sus dos vecinos y los vecinos «se parecen» (misma media). Dos rojos que siguieron en el disco eran
del INSTRUMENTO, con medias que coincidían por casualidad y contenidos que no se parecen en nada:
  1. H72-LEAN ad7 9,533 s (11-11, celda 2,2, 102 → 85 → 105, 2 cuadros): un gesto de la mano en los últimos cuadros
     de la toma (hombre) justo antes de la costura a OTRA escena (cocina de la mujer). Antes (hombre) y después
     (cocina) dan 102 y 105 de media, pero por píxel difieren 69,5; el tramo se parece al de ANTES (38,4).
  2. H73-LEAN ad2 30,6 s (11-11, celda 2,1, 67 → 91 → 74; aceptado a mano en la entrega): entra el b-roll (granito)
     con el sub «DE TRATAMIENTO» un cuadro más y al siguiente cambia a «Y ENCIMA». Dos pasos legítimos pegados:
     cada píxel del tramo es igual a uno de los vecinos (error 1,4), pero las medias armaban «sube y baja».
Arreglo (en la función compartida `intrusos`, consumidores: `cierre_pieza` y `autocorregir` por línea de comandos,
`cielo_timelapse.medir_parpadeo` importándola): la celda marcada se confirma POR PÍXEL — si el tramo se parece a UNO
de sus vecinos más de lo que los vecinos se parecen entre sí (/PARECIDO), es movimiento o dos pasos legítimos, no un
cuadro suelto. Sin píxeles (`intrusos(c)`) queda el criterio viejo.

Fixture `fixtures_cuadro_intruso/cuadros.npz` = ventanas de cuadros REALES a 54×96 gris (lo mismo que lee el gate):
los 2 falsos positivos tal cual, y POSITIVOS fabricados sobre cuadros reales de H77 ad6 (en disco no queda ningún
intruso real: se re-editaron): un cuadro de b-roll en una costura de tomas (misma escena y escena que cambia,
MAD 101), un negro, la persona o la cabeza que faltan 1 cuadro (capa de abajo), el sub que falta 2 cuadros, y sub1
→ 2 cuadros sin sub → sub2 (tipo H66, IMPREVISTOS 28-10). Todos tienen que seguir en ROJO.
Copié la forma de `scripts/verificar/test_coherencia_fp.py:26-36,104-109` (`chk` y la tabla de resultados).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.stdout.reconfigure(encoding="utf-8")
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))  # noqa: E731
Z = np.load(Path(__file__).with_name("fixtures_cuadro_intruso") / "cuadros.npz")
R = 4  # cuadros de cada lado del tramo en cada ventana

import cuadro_intruso as CI  # noqa: E402


def hits(nombre, con_pixeles=True):
    f = Z[nombre].astype(np.float32)
    c = f.reshape(-1, 3, 32, 3, 18).mean(axis=(2, 4)).reshape(len(f), 9)
    if con_pixeles:
        try:
            hs = CI.intrusos(c, f)
        except TypeError:   # antes del arreglo `intrusos` no recibe píxeles: se mide el criterio viejo (falla por la razón real)
            hs = CI.intrusos(c)
    else:
        hs = CI.intrusos(c)
    return [(i, largo, f"{k // 3},{k % 3}") for i, largo, k, *_ in hs]


# 1. FALSOS POSITIVOS reales → verde
h = hits("fp_h72ad7_gesto_costura")
chk("H72-LEAN ad7 9,533 s: gesto antes de la costura a otra escena → sin intruso", h == [], str(h))
h = hits("fp_h73ad2_broll_y_sub")
chk("H73-LEAN ad2 30,6 s: b-roll y cambio de sub a 1 cuadro → sin intruso", h == [], str(h))

# 2. POSITIVOS (no se pierden)
for nom, txt in (("tp_broll_en_costura", "1 cuadro de b-roll en una costura de tomas (misma escena)"),
                 ("tp_broll_en_costura_otra_escena", "1 cuadro de b-roll en una costura que cambia de escena (MAD 101)"),
                 ("tp_negro", "1 cuadro negro"),
                 ("tp_persona_falta", "la persona falta 1 cuadro (se ve la capa de abajo)"),
                 ("tp_cabeza_falta", "la cabeza falta 1 cuadro"),
                 ("tp_sub_falta_2", "el sub falta 2 cuadros"),
                 ("tp_sub1_hueco_sub2", "sub1 → 2 cuadros sin sub → sub2 (tipo H66)")):
    h = hits(nom)
    chk(f"ROJO sigue: {txt}", any(i == R for i, _, _ in h), str(h))

# 3. API vieja (sin píxeles) = criterio de antes
h = hits("fp_h72ad7_gesto_costura", con_pixeles=False)
chk("sin píxeles `intrusos(c)` da lo de antes (H72-LEAN ad7: 2 cuadros, celda 2,2)", h == [(R, 2, "2,2")], str(h))

# 4. punta a punta: la línea de comandos que corren cierre_pieza y autocorregir lee los píxeles
T = Path(tempfile.mkdtemp(prefix="test_cuadro_intruso_"))
for nom, rc_esperado in (("fp_h73ad2_broll_y_sub", 0), ("tp_negro", 1)):
    mp4 = T / f"{nom}.mp4"
    f = Z[nom]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "54x96", "-r", "30",
                    "-i", "-", "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv444p", str(mp4)],
                   input=np.ascontiguousarray(f).tobytes(), check=True)
    r = subprocess.run([sys.executable, str(EDIC / "scripts" / "verificar" / "cuadro_intruso.py"), str(mp4)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    chk(f"cuadro_intruso.py {nom}.mp4 → rc {rc_esperado}", r.returncode == rc_esperado, (r.stdout + r.stderr).strip()[:200])

print()
for n, r, d in RES:
    print(f"  {'✅' if r == 'PASA' else '⛔'} {n}" + (f"\n       {d}" if d and r != "PASA" else ""))
ok = all(r == "PASA" for _, r, _ in RES)
print("\n" + ("✅ PASA" if ok else "⛔ FALLA"))
sys.exit(0 if ok else 1)
