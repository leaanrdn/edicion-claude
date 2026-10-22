# -*- coding: utf-8 -*-
"""Re-render de toda la tanda R40 con el 1×punch + zoom-out.

    python rehacer_r40.py [cN ...]

Por pieza: `escala_pass --aplicar` → `subs.py` → `fx_pass`. **La decisión de si lleva
encuadre-activo la toma el script, no yo**: si `escala_pass` falla o avisa que la curva cubre
menos del 60 %, se restaura el plano y la pieza sale por `build → subs → fx_pass` con la
apertura por defecto (que es el caso de las piezas cuyos inserts dejan la curva agujereada).
"""
import re, shutil, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\user\Downloads\DOM9")
OUT = Path(r"C:\Users\user\Downloads\FINAL CLAUDE")
SK = Path(r"C:\Users\user\.claude\skills\edicion-aroll")
EC = Path(__file__).parent

# SOLO TRES PIEZAS LLEVAN ENCUADRE-ACTIVO (Leandro, 2026-08-11: *«solo 3 videos deben ser
# encuadre-activo, el resto son encuadres sin tocar»*). Se eligen por MEDICIÓN, no por gusto:
# el estilo existe para cerrar un plano que el motor sacó ancho, así que van las tres piezas
# con la cara más chica —c2 15,6 % · c9 15,9 % · c5 16,6 %—, todas por debajo de la banda de
# referencia (20-23 %). Las otras seis vienen entre 19,1 % y 24,8 %: ya están dentro o pasadas,
# y cerrarlas no suma nada mientras que el resample sí les agrega centelleo (la fuente es 720p).
ACTIVO = {2: 1.38, 9: 1.35, 5: 1.30}
BASES = {1: 1.10, 2: 1.38, 3: 1.10, 4: 1.08, 5: 1.30, 6: 1.08, 8: 1.08, 9: 1.35, 10: 1.08}
NOM = {1: "r40-c1_dualcast_otorrina-desde-adentro_mujeres55-64",
       2: "r40-c2_dualcast_fonoaudiologa-se-puede-aflojar_mujeres55-64",
       3: "r40-c3_dualcast_gaste-tanto-en-audifonos_mujeres55-64",
       4: "r40-c4_talkinghead_pitido-del-covid-mes-a-mes_mujeres55-64",
       5: "r40-c5_talkinghead_el-amigo-cardiologo_mujeres55-64",
       6: "r40-c6_talkinghead_cinco-efectos-secundarios_mujeres55-64",
       8: "r40-c8_talkinghead_unboxing-con-logistica_mujeres55-64",
       9: "r40-c9_talkinghead_otorrina-contrarian_mujeres55-64",
       10: "r40-c10_talkinghead_la-etiqueta-como-documento_mujeres55-64"}


def corre(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", **kw)


def pieza(n):
    E = BASE / f"ad{n}" / "edit"
    plano, nosubs = E / "av_nosubs_plano.mp4", E / "av_nosubs.mp4"
    if plano.exists():                                  # arrancar siempre del plano
        shutil.copy(plano, nosubs); plano.unlink()
    if n not in ACTIVO:
        activo, motivo_no = False, "encuadre sin tocar"
    else:
        r = corre([sys.executable, str(EC / "escala_pass.py"), str(BASE / f"ad{n}"),
                   "--base", str(BASES[n]), "--aplicar"])
        o = r.stdout or ""
        hueco = "la curva cubre" in o
        fallo = "ffmpeg falló" in o
        activo = not (hueco or fallo)
        motivo_no = "curva con huecos" if hueco else "ffmpeg falló"
    if not activo and plano.exists():                   # deshacer un aplicado a medias
        shutil.copy(plano, nosubs); plano.unlink()
    if activo:
        g = re.search(r"(\d+) golpes", o)
        motivo = f"ENCUADRE-ACTIVO · {g.group(1) if g else '?'} golpes"
    else:
        motivo = motivo_no

    if corre([sys.executable, str(SK / "subs.py"), str(E / "job.json")]).returncode:
        return f"c{n:<3} !! subs.py falló"
    fx = [sys.executable, str(SK / "scripts" / "fx_pass.py"), str(E / "final.mp4"),
          str(OUT / (NOM[n] + ".mp4")), "--cuts-from-timeline", str(E / "timeline.json")]
    if activo:
        fx += ["--zoom", "1.0"]                         # la apertura ya la puso escala_pass
    rf = corre(fx)
    if rf.returncode:
        return f"c{n:<3} !! fx_pass falló"
    dur = re.search(r"-> ?([\d.]+)s OK", rf.stdout or "")
    return f"c{n:<3} {motivo}"


for n in ([int(a[1:]) for a in sys.argv[1:] if a.startswith("c")] or sorted(NOM)):
    print(pieza(n), flush=True)
print("listo")
