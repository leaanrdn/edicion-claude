# -*- coding: utf-8 -*-
"""test_texto_vs_cara_geometria.py — 16-11 (HERRAMIENTA E, gate texto_vs_cara_final 12,5 % rojo → raíz).

RAÍZ (dos, medidas con los logs de la tanda H70-H77 y un cuadro de H77 ad2 54,6 s):
 (a) el que UBICA el sub (espacio_insert.medir_persona → mv_cara/texto_pantalla) medía el «cuello» con los HOMBROS de rembg
     (`cabeza_cuello`) y el que MIDE (texto_vs_cara_final) con la caja YuNet (baja ~0,2×alto más allá del mentón): sub a 32 px del
     hombro = −2…−29 px sobre el «cuello» del gate (H70-LEAN ad6 «..-Soy el», H71 «hago es taparlo»…). Ahora UNA función:
     `zonas.cuello_con_cara` (placer) y `zonas.cajas_de_cara` (gate).
 (b) el gate contaba como «cabeza» cualquier componente de rembg ≥ 15000 px² SIN cara aunque la persona se viera: el VASO que
     sostiene (H77 ad2 54,6 s hb=[758,1254,1000,1526], caras=[[415,483,796,1020]]) → «subtítulo sobre cabeza». Ahora
     `zonas.cabeza_es_de_persona`.
 (c) texto de la ESCENA (rótulo, pizarra) contaba como capa: el gate ahora cuenta sólo el texto NUESTRO (tamano_texto.eventos_pieza
     + ventanas de cartel/insert/pip), y ningún texto menor a zonas.ALTO_MIN_TEXTO (≥ el piso de lectura 0,024) es capa.

    python -P scripts/verificar/test_texto_vs_cara_geometria.py            (geometría pura; segundos)
    python -P scripts/verificar/test_texto_vs_cara_geometria.py --real     (+ gate sobre un clip SINTÉTICO armado en el temp con el a-roll
                                                                             de H77 ad2 (sólo se LEE): sub encima de la cara = ROJO;
                                                                             sub bajo el cuello = verde; texto de escena = verde; ~2-3 min)
Forma copiada de test_cartel_vs_sub_abajo.py (chk + geometría pura + --real en un dir temporal).
"""
import os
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


# ── 1. el placer y el gate miden el MISMO cuello ──
# números reales H71-LEAN ad6 5,6 s: sub «..-Soy el» top 1276 vs «cuello» del gate y1253-1291; el placer pone el sub a hombros+32.
cc, cdc, ccap = getattr(Z, "cajas_de_cara", None), getattr(Z, "cuello_con_cara", None), getattr(Z, "cabeza_es_de_persona", None)
chk("zonas.cajas_de_cara / cuello_con_cara / cabeza_es_de_persona existen (la cuenta compartida placer/gate)", all((cc, cdc, ccap)))
if all((cc, cdc, ccap)):
    cara = (354, 559, 719, 1291)          # YuNet 1080×1920: x0,y0,x1,y1
    cajas = dict((n, (b, m)) for n, b, m in cc(cara))
    chk("cajas_de_cara: «cara» hasta 0,85×alto, margen 30; «cuello» hasta el fondo de la caja, margen 5",
        abs(cajas["cara"][0][3] - (559 + 0.85 * 732)) < 1 and cajas["cara"][1] == Z.MARGEN_CARA
        and cajas["cuello"][0][3] == 1291 and cajas["cuello"][1] == Z.MARGEN_CUELLO, cajas)
    hombros = 1244
    cue = cdc(hombros, [cara])
    chk("cuello_con_cara toma el MÁS BAJO (la caja YuNet, no los hombros)", cue == 1291, cue)
    chk("sin cara: el cuello de siempre (hombros)", cdc(hombros, []) == hombros)
    lado, y_top, y_bot = Z.zona_sub(300, cue, 148)
    sub = (180, y_top, 900, y_bot)
    ok = all(Z.holgura(sub, b) >= m for n, (b, m) in cajas.items())
    chk("el sub que pone el PLACER (cuello_con_cara + gap) no lo marca el GATE (holgura ≥ margen en cara y cuello)", ok, (y_top, cajas))
    lado0, y0_, _ = Z.zona_sub(300, hombros, 148)
    chk("(control) con los hombros a secas el gate SÍ lo marcaba",
        not all(Z.holgura((180, y0_, 900, y0_ + 148), b) >= m for n, (b, m) in cajas.items()))
    # cabeza falsa: el vaso de H77 ad2
    chk("H77 ad2 54,6 s: el vaso hb=[758,1254,1000,1526] con una cara en otro lado NO es cabeza",
        not ccap((758, 1254, 1000, 1526), [(415, 483, 796, 1020)]))
    chk("el componente con la cara adentro SÍ es cabeza", ccap((22, 272, 890, 1042), [(415, 483, 796, 1020)]))
    chk("sin ninguna cara en la muestra (perfil/espalda) el componente de rembg SÍ cuenta", ccap((758, 1254, 1000, 1526), []))
    # VERDADEROS que siguen rojos
    chk("VERDADERO: un sub centrado sobre la cara sigue en ROJO (holgura < margen)",
        any(Z.holgura((200, 700, 880, 850), b) < m for n, (b, m) in cajas.items()))
    chk("VERDADERO: el sub pegado al mentón (sin colchón) sigue en ROJO",
        any(Z.holgura((200, 1285, 880, 1430), b) < m for n, (b, m) in cajas.items()))
chk("ALTO_MIN_TEXTO ≥ piso de lectura (0,024×1920 = 46 px)",
    getattr(Z, "ALTO_MIN_TEXTO", 0) >= round(getattr(Z, "PISO_LECTURA", 1) * 1920))


# ── 2. gate sobre un clip sintético ──
def real():
    VENV = Path(os.environ.get("VENV_VOZ") or REPO / ".venv-voz" / "Scripts" / "python.exe")
    fuente = Path.home() / "Downloads" / "H77" / "ad2" / "edit" / "av_nosubs.mp4"
    if not fuente.exists() or not VENV.exists():
        chk("--real: fuente H77 ad2 y .venv-voz", False, f"{fuente} {VENV}")
        return
    T = Path(tempfile.mkdtemp(prefix="tvc_geo_"))
    base = T / "base.mp4"
    import shutil
    shutil.copy(fuente.parent / "fonts" / "Montserrat-Bold.ttf", T / "f.ttf")     # drawtext: fuente relativa a cwd=T (sin «C:» en el filtro)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-t", "2.4", "-i", str(fuente), "-an", "-c:v", "libx264", "-crf", "20",
                    str(base)], check=True, creationflags=NO_WINDOW)
    import cv2
    cap = cv2.VideoCapture(str(base))
    cap.set(cv2.CAP_PROP_POS_MSEC, 1000)
    okf, fr = cap.read()
    cap.release()
    det = Z.detector_caras()
    caras = Z.caras_grandes(det, cv2.cvtColor(cv2.resize(fr, (540, 960)), cv2.COLOR_BGR2RGB)) if okf else []
    if not caras:
        chk("--real: YuNet ve la cara del clip sintético", False)
        return
    f = max(caras, key=lambda c: c[2] - c[0])
    cy, menton = int((f[1] + f[3]) / 2), int(f[3])

    def ass(nombre, texto, y_centro):
        p = T / f"{nombre}.ass"
        p.write_text("[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\n"
                     "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,"
                     "StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
                     "Style: S,Arial,110,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,2,10,10,10,1\n"
                     "[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"
                     f"Dialogue: 0,0:00:00.00,0:00:02.40,S,,0,0,0,,{{\\an2\\pos(540,{int(y_centro + 70)})}}{texto}\n", encoding="utf-8")
        return p

    def correr(nombre, texto, y_centro, escena=False):
        a = ass(nombre, texto, y_centro)
        v = T / f"{nombre}.mp4"
        # escena=True: el texto está en el VIDEO pero NO en el ASS (rótulo de la escena, p. ej. el paquete) y no está en la base
        filtro = (f"drawtext=fontfile=f.ttf:text='{texto}':fontsize=110:fontcolor=white:borderw=6:bordercolor=black:x=(w-tw)/2:y={int(y_centro - 70)}"
                  if escena else f"ass={a.name}")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-vf", filtro, "-an", "-c:v", "libx264", "-crf", "18", str(v)],
                       check=True, cwd=str(T), creationflags=NO_WINDOW)
        ass_arg = str(a) if not escena else str(ass("vacio", "x", 99999))
        r = subprocess.run([str(VENV), "-P", str(REPO / "scripts" / "verificar" / "texto_vs_cara_final.py"), str(v), "--base", str(base),
                            "--ass", ass_arg, "--paso", "0.2", "--sin-split"], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=ENV, cwd=str(REPO), creationflags=NO_WINDOW)
        return r.returncode, r.stdout

    rc, so = correr("sobre_cara", "SOBRE LA CARA", cy)
    chk("--real VERDADERO: el sub EN MEDIO DE LA CARA sigue en ROJO (TEXTO SOBRE CARA)", rc == 1 and "TEXTO SOBRE CARA" in so, so[-400:])
    rc, so = correr("bajo_cuello", "BAJO EL CUELLO", menton + 150)
    chk("--real: el sub 150 px bajo el mentón es verde", rc == 0, so[-400:])
    rc, so = correr("escena", "ROTULO ESCENA", cy, escena=True)
    chk("--real: texto de la ESCENA (no está en el ASS ni en una ventana de cartel) sobre la cara NO es rojo", rc == 0, so[-400:])
    print(f"   (scratch {T})")


if "--real" in sys.argv:
    real()

print()
print(f"{len(FALLAS)} FALLA(S)" if FALLAS else "TODO OK")
sys.exit(1 if FALLAS else 0)
