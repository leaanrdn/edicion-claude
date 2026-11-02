# -*- coding: utf-8 -*-
"""test_hook_mas_cuerpo_hook.py — 01-11 (H67-R3 ad5/ad6 -V2): `hook_mas_cuerpo.py --hook <mp4> [--sufijo]`.
(1) nombre: adN y sufijo salen del nombre del hook; completo `<T>-adN-<SUF>-completo.mp4`; clave «adN-<SUF>» en _musica.json.
(2) guardas (`validar_hook`): sin --hook, hook inexistente, 2+ adN, adN distinto del nombre, nombre de la V1 sin --sufijo,
    sufijo «completo», completo que YA existe → FRENAN; el caso bueno devuelve ([adN], hook, SUF).
(3) `anotar_musica` SUMA la fila nueva y deja las otras (la V1 incluida).
(4) señales: `residuo_fuera_sfx` (~0 si es la base + SFX, alto si no) y `correlacion_voz` (misma voz desfasada vs otra).
(5) `sinmusica_de_hook` con ffmpeg (mp4 sintético de 2 s): la misma voz → remux en tmp con video del mp4; otra voz → FRENA.
Uso: python scripts/verificar/test_hook_mas_cuerpo_hook.py   (exit 0 = pasa; ~3 s)
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "componer"))
sys.stdout.reconfigure(encoding="utf-8")
import hook_mas_cuerpo as H  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def frena(f, *a):
    """True si f(*a) sale con sys.exit(≠0)."""
    try:
        f(*a)
    except SystemExit as ex:
        return ex.code not in (None, 0)
    return False


tmp = Path(tempfile.mkdtemp(prefix="test_hmc_hook_"))
try:
    T = "FOUNDER-H67-R3-DIA-A-DIA"
    proy = tmp / T
    # ── (1) nombres ──────────────────────────────────────────────────────────────────────────────────────────────────
    chk("(1a) adN del nombre «…-ad5-V2.mp4»", H.ad_de_hook(f"{T}-ad5-V2.mp4") == "ad5")
    chk("(1b) adN de 2 cifras y sufijo largo", H.ad_de_hook(f"{T}-ad12-V3b.mp4") == "ad12")
    chk("(1c) adh (hook)", H.ad_de_hook("X-adh2-V2.mp4") == "adh2")
    chk("(1d) la V1 «…-ad5.mp4» → ad5", H.ad_de_hook(f"{T}-ad5.mp4") == "ad5")
    chk("(1e) sin adN → None", H.ad_de_hook("cualquier-cosa.mp4") is None)
    chk("(1f) sufijo «V2»", H.sufijo_de_hook(f"{T}-ad5-V2.mp4", "ad5") == "V2")
    chk("(1g) la V1 no trae sufijo", H.sufijo_de_hook(f"{T}-ad5.mp4", "ad5") is None)
    chk("(1h) completo con sufijo", H.nombre_completo(proy, "ad5", "V2") == f"{T}-ad5-V2-completo.mp4")
    chk("(1i) completo V1 igual que antes", H.nombre_completo(proy, "ad5") == f"{T}-ad5-completo.mp4")
    chk("(1j) clave de _musica.json", H.clave_musica("ad5", "V2") == "ad5-V2" and H.clave_musica("ad5") == "ad5")

    # ── (2) guardas ──────────────────────────────────────────────────────────────────────────────────────────────────
    out_dir = tmp / "FINAL" / T
    out_dir.mkdir(parents=True)
    v2 = tmp / "FINAL" / f"{T}-ad5-V2.mp4"
    v1 = tmp / "FINAL" / f"{T}-ad5.mp4"
    v2.write_bytes(b"x")
    v1.write_bytes(b"x")
    chk("(2a) --sufijo sin --hook FRENA", frena(H.validar_hook, None, "V2", [], proy, out_dir))
    chk("(2b) hook inexistente FRENA", frena(H.validar_hook, str(tmp / "no.mp4"), None, [], proy, out_dir))
    chk("(2c) 2 adN con --hook FRENA", frena(H.validar_hook, str(v2), None, ["ad5", "ad6"], proy, out_dir))
    chk("(2d) adN distinto del nombre FRENA", frena(H.validar_hook, str(v2), None, ["ad6"], proy, out_dir))
    chk("(2e) hook V1 sin --sufijo FRENA (saldría el nombre de la V1)", frena(H.validar_hook, str(v1), None, [], proy, out_dir))
    chk("(2f) --sufijo completo FRENA", frena(H.validar_hook, str(v2), "completo", [], proy, out_dir))
    r = H.validar_hook(str(v2), None, [], proy, out_dir)
    chk("(2g) caso bueno: adN y sufijo del nombre", r == (["ad5"], v2, "V2"), r)
    r = H.validar_hook(str(v1), "V9", ["ad5"], proy, out_dir)
    chk("(2h) --sufijo explícito gana", r == (["ad5"], v1, "V9"), r)
    (out_dir / f"{T}-ad5-V2-completo.mp4").write_bytes(b"entregado")
    chk("(2i) el completo -V2 YA existe → FRENA (no se pisa)", frena(H.validar_hook, str(v2), None, [], proy, out_dir))
    (out_dir / f"{T}-ad5-completo.mp4").write_bytes(b"V1")
    r = H.validar_hook(str(v2), "V3", [], proy, out_dir)
    chk("(2j) el completo V1 existente no frena una -V3", r[2] == "V3", r)

    # ── (3) _musica.json suma ───────────────────────────────────────────────────────────────────────────────────────
    reg = out_dir / "_musica.json"
    reg.write_text(json.dumps({"ad1": "monton/A.WAV", "ad5": "monton/V1.WAV"}), encoding="utf8")
    H.anotar_musica(out_dir, "ad5", "C:/x/EdicionClaude/MUSIC/monton/Lounge Sax Groove.WAV", "V2")
    d = json.loads(reg.read_text(encoding="utf8"))
    chk("(3a) _musica.json: fila «ad5-V2» nueva, «ad1» y «ad5» (V1) intactas",
        d == {"ad1": "monton/A.WAV", "ad5": "monton/V1.WAV", "ad5-V2": "monton/Lounge Sax Groove.WAV"}, d)

    # ── (4) señales ──────────────────────────────────────────────────────────────────────────────────────────────────
    sr = 48000
    rng = np.random.default_rng(1)
    b = rng.normal(0, 0.1, sr * 3)
    sfx = np.zeros_like(b)
    sfx[sr:sr + sr // 2] = rng.normal(0, 0.05, sr // 2)
    son = [{"t0": 1.0, "t1": 1.5, "tipo": "tinnitus"}]
    chk("(4a) residuo ~0 si el hook = base + SFX", H.residuo_fuera_sfx(b + sfx, b, son) < 0.01)
    chk("(4b) residuo alto si el hook es otra mezcla", H.residuo_fuera_sfx(rng.normal(0, 0.1, sr * 3), b, son) > H.RESIDUO_SFX_MAX)
    lag = int(0.03 * sr)
    c, l_ = H.correlacion_voz(np.concatenate([np.zeros(lag), b])[:len(b)], b)
    chk("(4c) misma voz desfasada 30 ms: correlación alta, desfase medido", c > 0.9 and abs(l_ - 0.03) < 0.002, (c, l_))
    c, _ = H.correlacion_voz(rng.normal(0, 0.1, sr * 3), b)
    chk("(4d) otra voz: correlación baja", c < H.CORR_VOZ_MIN, c)

    # ── (5) sinmusica_de_hook con ffmpeg ─────────────────────────────────────────────────────────────────────────────
    e = proy / "ad5" / "edit"
    e.mkdir(parents=True)
    voz = tmp / "voz.wav"
    otra = tmp / "otra.wav"
    for w, s in ((voz, "0.3*sin(2*PI*220*t)*sin(2*PI*3*t)"), (otra, "0.3*sin(2*PI*700*t)*sin(2*PI*5*t+1)")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"aevalsrc={s}:s=48000:d=2", str(w)], check=True)
    hook = tmp / f"{T}-ad5-V2.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=108x192:r=30:d=2", "-i", str(voz),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(hook)], check=True)
    shutil.copy(voz, e / "spine_fv4.wav")
    th = tmp / "th"
    th.mkdir()
    o = H.sinmusica_de_hook(proy, "ad5", hook, th)
    ok = o.exists() and o.parent == th and not (e / "final_sinmusica.mp4").exists()
    chk("(5a) misma voz → remux en la carpeta temporal; edit/final_sinmusica.mp4 NO se crea", ok, o)
    shutil.copy(otra, e / "spine_fv4.wav")
    chk("(5b) spine_fv4 de OTRA voz → FRENA", frena(H.sinmusica_de_hook, proy, "ad5", hook, th))
    (e / "spine_fv4.wav").unlink()
    chk("(5c) sin spine_fv4 → FRENA", frena(H.sinmusica_de_hook, proy, "ad5", hook, th))
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(S): ' + ', '.join(fallas)}")
sys.exit(1 if fallas else 0)
