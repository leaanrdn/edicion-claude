# -*- coding: utf-8 -*-
"""test_pizarra_exenta.py — 27-10 (Leandro, H66-R1 ad2): la PIZARRA ANIMADA de `pizarra_placa.py` en un plano SPLIT queda
EXENTA de `broll_vs_reglas --solo-duracion` (17-11: cruzar el fin de frase; antes, el tope 2,2 s) y de B6/cuentas del modo
completo; a pantalla completa o sin marca, NO. Fixture sintético en tmp (tanda falsa con timeline/split; los mp4 son bytes, el gate no los abre).
Uso: python scripts/verificar/test_pizarra_exenta.py [--sin-render]   (exit 0 = pasa; --sin-render saltea el render real)

Casos: (1) pizarra marcada en split (split_modos + split.json absoluto) → verde · (2) clip de 7 s en split SIN marca → rojo ·
(3) pizarra marcada a PANTALLA COMPLETA → rojo · (4) marca vieja (el mp4 cambió) → rojo · (5) split.json relativo → verde ·
(6) modo completo: B6 (cruza el fin de frase) sólo en la de pantalla completa · (7) un render real de `pizarra_placa.py` deja la marca solo."""
import contextlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import broll_vs_reglas as BR  # noqa: E402
import tope_broll as TB  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def pieza(T, p, clip_rel, modo, marcar, modos=True, abs_split=True):
    """pieza falsa: 16 palabras de 0,5 s (0-8 s, DOS oraciones: punto en p7 y en p15), un plano 0-7,067 del clip en `modo`
    (17-11: el plano cruza el punto de p7 → rojo si no está exento; con una sola oración ya no hay tope que lo marque)."""
    r = T / p
    (r / "edit").mkdir(parents=True)
    words = [{"text": f"p{i}" + ("." if i in (7, 15) else ""), "s": i * 0.5, "e": i * 0.5 + 0.45} for i in range(16)]
    (r / "edit" / "timeline.json").write_text(json.dumps({"words": words, "takes": [{"i": 0, "m": "01", "out0": 0}]}),
                                             encoding="utf-8")
    mp4 = r / clip_rel
    mp4.parent.mkdir(parents=True, exist_ok=True)
    mp4.write_bytes(b"\x00\x00\x00\x18ftypisom" + p.encode() * 4000)
    if marcar:
        TB.escribir_marca_pizarra(mp4, escena="perfil_conducto")
    plano = {"t0": 0.0, "t1": 7.067, "modo": modo, "orden": "clip_arriba", "in": 0,
             "clip": mp4.as_posix() if abs_split else clip_rel}
    (r / "edit" / "split.json").write_text(json.dumps({"costura_y": 960, "fundido": 100, "planos": [plano]}), encoding="utf-8")
    if modos:     # lo que escribe split_aroll.py: sólo el NOMBRE del clip
        (r / "edit" / "split_modos.json").write_text(json.dumps([{"t0": 0.0, "t1": 7.0667, "modo": modo, "clip": mp4.name}]),
                                                     encoding="utf-8")
    return mp4


def gate(T, p):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = BR.solo_duracion([str(T), p])
    return rc, out.getvalue()


tmp = Path(tempfile.mkdtemp(prefix="test_pizarra_exenta_"))
try:
    T = tmp / "FOUNDER-HXX-TEST"
    pieza(T, "ad1", "broll/hxx-ad1-pizarra.mp4", "split", marcar=True)
    pieza(T, "ad2", "broll/hxx-ad2-clip7s.mp4", "split", marcar=False)
    pieza(T, "ad3", "broll/hxx-ad3-pizarra.mp4", "full", marcar=True)
    m4 = pieza(T, "ad4", "broll/hxx-ad4-pizarra.mp4", "split", marcar=True)
    m4.write_bytes(m4.read_bytes()[:-10] + b"0123456789")          # mismo largo, otro contenido: la marca ya no es de ESTE mp4
    pieza(T, "ad5", "broll/hxx-ad5-pizarra.mp4", "split", marcar=True, modos=False, abs_split=False)

    rc, s = gate(T, "ad1")
    chk("(1) pizarra marcada en SPLIT → verde y se informa exenta", rc == 0 and TB.EXENTO_PIZARRA in s and "!!" not in s, s)
    rc, s = gate(T, "ad2")
    chk("(2) clip de 7 s en split SIN marca → rojo", rc == 1 and "!! ad2 0.00-7.07" in s, s)
    rc, s = gate(T, "ad3")
    chk("(3) pizarra marcada a PANTALLA COMPLETA → rojo", rc == 1 and "!! ad3" in s and "full" in s, s)
    rc, s = gate(T, "ad4")
    chk("(4) marca vieja (mp4 cambiado, mismos bytes) → rojo", rc == 1 and "!! ad4" in s, s)
    rc, s = gate(T, "ad5")
    chk("(5) split.json con ruta RELATIVA, sin split_modos → verde", rc == 0 and TB.EXENTO_PIZARRA in s, s)
    rc, s = gate(T, "ad1")
    chk("(1b) la pizarra exenta no cuenta como b-roll", "ad1: 0 b-roll" in s and "1 exento(s)" in s, s)

    m1 = BR.medir(str(T), "ad1")
    m3 = BR.medir(str(T), "ad3")
    chk("(6) modo completo: split marcada sin B6 · full con B6 (cruza el fin de frase)",
        not any(r.startswith("B6") for r in m1[0]["rojos"]) and m1[0].get("exento")
        and any(r.startswith("B6") for r in m3[0]["rojos"]) and not m3[0].get("exento"), f"{m1} {m3}")

    if "--sin-render" not in sys.argv and shutil.which("ffmpeg"):
        out = tmp / "render" / "pz.mp4"
        pr = subprocess.run([sys.executable, str(EDIC / "scripts" / "componer" / "pizarra_placa.py"), "--out", str(out),
                             "--dibujos", "perfil@0@0.2", "--dur", "0.3"], capture_output=True, text=True, encoding="utf-8",
                            errors="replace", creationflags=0x08000000 if sys.platform == "win32" else 0)
        mk = TB.marca_pizarra(out) if out.exists() else None
        chk("(7) render real de pizarra_placa.py deja la marca válida", pr.returncode == 0 and bool(mk) and mk.get("cuadros") == 9,
            (pr.stdout + pr.stderr)[-400:])
        chk("(7b) esa pizarra en split → exenta · a pantalla completa → no",
            TB.exento_tope("split", out) == TB.EXENTO_PIZARRA and TB.exento_tope("full", out) is None)
    else:
        print("—    (7) render real salteado")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{'OK' if not fallas else 'FALLAN ' + str(len(fallas))} test_pizarra_exenta")
sys.exit(1 if fallas else 0)
