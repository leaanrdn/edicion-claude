# -*- coding: utf-8 -*-
"""test_cartel_vs_sub_abajo.py — 16-11 (HERRAMIENTA A1, gate texto_vs_cara_final «TEXTO SOBRE TEXTO» 33 % → raíz).

RAÍZ: `texto_pantalla.py` pone el cartel ABAJO de la cabeza (lado con más aire, 22-10) centrado en mentón→1920 y SALTEA la guarda
«el cartel NUNCA pisa el subtítulo» cuando el lado es abajo → el sub (pegado bajo el cuello, una altura por formato) queda DENTRO
del cartel. Casos reales: H71-LEAN ad6 (cartel y1296-1579 · sub 1362-1510, 13 choques), H73-LEAN ad2 (1290-1578 · 1356-1504),
H29 ad1/ad2/ad7, H70 ad6, H74 ad6. El sub no se mueve (no salta de altura): el CARTEL esquiva la banda del sub.

Arreglo = UNA cuenta en `zonas.hueco_sin_sub` (el hueco menos la banda del sub con MARGEN_TEXTO, el aire que pide el gate):
la usan texto_pantalla (al armar) y cartel_centro_hueco (al medir, para que el cartel corrido no dé «no centrado»).

    python -P scripts/verificar/test_cartel_vs_sub_abajo.py            (geometría pura + gate; segundos)
    python -P scripts/verificar/test_cartel_vs_sub_abajo.py --real     (+ texto_pantalla sobre una COPIA recortada de H71-LEAN ad6
                                                                         en el scratch/temp; ~1-2 min; la tanda real sólo se LEE)
Forma copiada de test_zonas.py (chk) + test_caja_seleccion_video.py (texto_pantalla en un dir temporal).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "comun"))
sys.path.insert(0, str(REPO / "scripts" / "verificar"))
import zonas as Z  # noqa: E402

NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
ENV = {**os.environ, "PYTHONUTF8": "1"}
FALLAS = []


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + ("" if ok else f"  ({info})"))
    if not ok:
        FALLAS.append(nombre)


def no_pisa(pieza, banda, m=Z.MARGEN_TEXTO):
    return pieza is not None and (pieza[1] <= banda[0] - m or pieza[0] >= banda[1] + m)


# ── 1. geometría pura (zonas.hueco_sin_sub) con los números REALES de los logs de texto_pantalla ──
hs = getattr(Z, "hueco_sin_sub", None)
chk("zonas.hueco_sin_sub existe (la cuenta compartida herramienta/gate)", hs is not None)
if hs:
    # H71-LEAN ad6: «→ cartel ABAJO … centrado en y 945-1920» · «subtítulo real (master.ass): y 1362-1510» · cartel 283 px
    p = hs(945, 1920, 283, (1362, 1510))
    chk("H71 ad6: el pedazo elegido no pisa la banda del sub (+20 px)", no_pisa(p, (1362, 1510)), p)
    chk("H71 ad6: va ARRIBA del sub (cartel arriba, sub al medio — 18-10) y entra", p is not None and p[1] <= 1342 and p[1] - p[0] >= 283, p)
    # H73-LEAN ad2: abajo 935-1920 · sub 1356-1504 · cartel 288 px
    p = hs(935, 1920, 288, (1356, 1504))
    chk("H73 ad2: no pisa el sub", no_pisa(p, (1356, 1504)) and p[1] - p[0] >= 288, p)
    # H74 ad3: abajo 985-1920 · sub 976-1124 (el sub ya está pegado al mentón) → el cartel va DEBAJO del sub
    p = hs(985, 1920, 150, (976, 1124))
    chk("H74 ad3: sub pegado al mentón → el cartel va debajo del sub", p is not None and p[0] >= 1124 + Z.MARGEN_TEXTO, p)
    chk("sin banda de sub → el hueco entero", hs(945, 1920, 283, None) == (945, 1920))
    chk("sub OCULTO (subs_reales = H, H) → el hueco entero", hs(945, 1920, 283, (1920, 1920)) == (945, 1920))
    chk("banda fuera del hueco (arriba: 0→pelo) → el hueco entero", hs(0, 514, 283, (1362, 1510)) == (0, 514))
    chk("no entra en ningún pedazo → None (ese lado no sirve: se prueba el otro)", hs(945, 1920, 283, (1100, 1700)) is None)
    # 16-11 (2.ª vuelta, re-corrida de los 33 casos): el pedazo de ARRIBA del sub queda sobre el CUELLO (capa_vs_persona pide
    # MARGEN_CAPA_CUELLO) → con `piso` (cuello + margen) se elige el de ABAJO del sub. Números reales de texto_pantalla.log:
    # H73-LEAN ad1 «cuello (rembg) en 966 … queda a -146 px» · H70-LEAN ad6 «cuello (rembg) en 992 … queda a 8 px».
    try:
        p = hs(808, 1920, 283, (1116, 1264), piso=966 + Z.MARGEN_CAPA_CUELLO)
        chk("H73 ad1: arriba del sub pisa el cuello → el cartel va DEBAJO del sub", p is not None and p[0] >= 1264 + Z.MARGEN_TEXTO, p)
        p = hs(944, 1920, 327, (1375, 1523), piso=992 + Z.MARGEN_CAPA_CUELLO)
        chk("H70 ad6: arriba del sub queda a 8 px del cuello → DEBAJO del sub", p is not None and p[0] >= 1523 + Z.MARGEN_TEXTO, p)
        p = hs(945, 1920, 283, (1362, 1510), piso=900 + Z.MARGEN_CAPA_CUELLO)
        chk("H71 ad6: cuello lejos (900) → sigue ARRIBA del sub", p is not None and p[1] <= 1362 - Z.MARGEN_TEXTO, p)
        p = hs(808, 1920, 283, (1150, 1700), piso=986)
        chk("cuello en conflicto y abajo NO entra → arriba igual (texto_pantalla avisa capa_vs_persona)", p == (808, 1130), p)
        # el CONTROL mide la capa donde ESTÁ (capa = y0, y1 medidos): arriba o abajo de la banda; si la pisa, el hueco entero
        chk("control: capa debajo del sub → el pedazo de abajo", hs(945, 1920, 283, (1362, 1510), capa=(1560, 1843)) == (1530, 1920))
        chk("control: capa arriba del sub → el pedazo de arriba", hs(945, 1920, 283, (1362, 1510), capa=(1000, 1283)) == (945, 1342))
        chk("control: capa que PISA el sub → el hueco entero (el choque lo marca texto_vs_cara_final)",
            hs(945, 1920, 283, (1362, 1510), capa=(1296, 1579)) == (945, 1920))
    except TypeError as e:
        chk("zonas.hueco_sin_sub acepta piso= (cuello) y capa= (control)", False, repr(e))

# ── 2. el GATE mide contra el MISMO sub-hueco (cartel_centro_hueco.sub_hueco con master.ass al lado) ──
try:
    import cartel_centro_hueco as CCH  # noqa: E402
    td = Path(tempfile.mkdtemp(prefix="test_cvsa_gate_"))
    (td / "master.ass").write_text(
        "[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
        "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        "Style: Sub,Poppins,134,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,4,2,2,60,60,190,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
        "Dialogue: 1,0:00:00.00,0:00:03.00,Sub,,0,0,,{\\an2\\pos(540,1510)}Si te zumba\n", encoding="utf-8")
    CCH._CF[(0.0, 3.0)] = []            # sin caras del fondo (no hace falta video)
    za, zb = CCH.sub_hueco(td, None, 0.0, 3.0, 945, 1920, (134, 1000, 943, 1283))
    chk("gate: el espacio inferior se mide SIN la banda del sub (misma cuenta que texto_pantalla)",
        no_pisa((za, zb), (1362, 1510)), (za, zb))
    za, zb = CCH.sub_hueco(td, None, 0.0, 3.0, 945, 1920, (134, 1560, 943, 1843))
    chk("gate: cartel DEBAJO del sub (cuello arriba) → se mide contra el pedazo de abajo", (za, zb) == (1530, 1920), (za, zb))
    shutil.rmtree(td, ignore_errors=True)
except Exception as e:  # noqa: BLE001
    chk("gate: cartel_centro_hueco.sub_hueco se puede medir", False, repr(e))

# ── 3. --real: texto_pantalla sobre una COPIA recortada (0-4 s) de la pieza, con el sub donde estaba al armar ──
def real(tanda, pieza, texto, estilo, y, banda, ass_de=None, ass_a=None):
    """H71-LEAN ad6: sub movido después a 1730 → se vuelve a 1510 (ass_de → ass_a). H70-LEAN ad6: su master.ass real (1523)."""
    orig = Path.home() / "Downloads" / tanda / pieza / "edit"
    if not (orig / "av_nosubs.mp4").exists():
        print(f"SIN DATOS --real: falta {tanda}/{pieza}/edit (no se mide)")
        return
    T = Path(tempfile.mkdtemp(prefix="test_cvsa_real_")) / pieza / "edit"
    T.mkdir(parents=True)
    for j in orig.glob("*.json"):
        if j.name != "final_txt.json":
            shutil.copy2(j, T / j.name)
    ass = (orig / "master.ass").read_text(encoding="utf-8")
    (T / "master.ass").write_text(ass.replace(ass_de, ass_a) if ass_de else ass, encoding="utf-8")
    for v in ("av_nosubs.mp4", "av_nosubs_prebroll.mp4", "final.mp4", "video_concat.mp4"):
        if (orig / v).exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(orig / v), "-t", "4", "-c", "copy", str(T / v)],
                           check=True, creationflags=NO_WINDOW)
    r = subprocess.run([sys.executable, "-P", str(REPO / "texto_pantalla.py"), texto, "--video", str(T / "av_nosubs.mp4"),
                        "--out-video", str(T / "final_txt.mp4"), "--estilo", estilo, "--desde", "0", "--hasta", "3",
                        "--tapar-cabeza", "--y", str(y)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(REPO), env=ENV,
                       creationflags=NO_WINDOW)
    sal = r.stdout + r.stderr
    print("\n".join("   | " + ln for ln in sal.splitlines()
                    if ("subtítulo" in ln or "LADO" in ln or "cartel" in ln or "cuello" in ln) and "WARN" not in ln))
    sc = json.loads((T / "final_txt.json").read_text(encoding="utf-8")) if (T / "final_txt.json").exists() else {}
    if not sc:
        chk(f"--real {tanda} {pieza}: texto_pantalla armó el cartel", False, sal[-600:])
    else:
        caja = (sc["y"] + sc.get("tinta_top", 0), sc["y"] + sc.get("tinta_bot", sc["alto"]))
        chk(f"--real {tanda} {pieza}: el cartel (y {caja[0]}-{caja[1]}, lado {sc.get('hueco', {}).get('lado')}) no pisa el sub "
            f"{banda[0]}-{banda[1]}", no_pisa(caja, banda), caja)
        cu = [ln.strip() for ln in sal.splitlines() if ln.strip().startswith("!! cuello")]
        chk(f"--real {tanda} {pieza}: sin «!! cuello» (capa_vs_persona no va a avisar)", not cu, cu[:1])
    shutil.rmtree(T.parents[1], ignore_errors=True)


if "--real" in sys.argv:
    real("H71-LEAN", "ad6", "¿La tele prendida\nno te soluciona\nel zumbido en el oído?", "roja", 1587, (1362, 1510),
         "\\pos(540,1730)", "\\pos(540,1510)")
    real("H70-LEAN", "ad6", "Te dijeron que el\nzumbido en el oído\nes por la edad", "blanca", 64, (1375, 1523))

print()
print(f"{len(FALLAS)} FALLA(S)" if FALLAS else "TODO OK")
sys.exit(1 if FALLAS else 0)
