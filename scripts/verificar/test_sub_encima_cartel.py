# -*- coding: utf-8 -*-
"""test_sub_encima_cartel.py — `"sub_encima_cartel": true` (01-11, H66 R4 ad2: «el fondo del cartel tapa el sub, poné el sub ADELANTE»).
(1) `sub_encima_cartel.activo / base_sin_subs / motivo_no_soportado` · (2) `editar.cmds_pieza("cartel")` en seco: con la clave la cadena
parte de av_nosubs y cierra con sub_encima_cartel.py; sin la clave, los comandos de siempre · (3) `quemar` de verdad sobre un clip
sintético: el sub queda DELANTE de una caja opaca (la caja del cartel) · (4) `parche_ventana.etapa_sub_encima` = mismo cuadro que la
ruta completa en una ventana con F0 > 0. Todo en un temporal (ninguna tanda real).
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_sub_encima_cartel.py   (exit 0 = todo pasa)"""
import io
import json
import shutil
import subprocess
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
import editar  # noqa: E402
import sub_encima_cartel as SEC  # noqa: E402

RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


def ff(*a):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stderr[-600:]


def cuadro(mp4, n, w=360, h=640):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"select='eq(n\\,{n})'", "-fps_mode", "passthrough",
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.uint8).reshape(h, w, 3).astype(int)


ASS = """[Script Info]
ScriptType: v4.00+
PlayResX: 360
PlayResY: 640

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Arial,90,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
{detras}
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:02.00,Sub,,0,0,0,,{{\\pos(180,320)}}HHHH
"""

tmp = Path(tempfile.mkdtemp(prefix="test_sub_encima_"))
try:
    # ── (1) funciones puras
    chk("activo: sólo `true` explícito", SEC.activo({"sub_encima_cartel": True}) and not SEC.activo({"sub_encima_cartel": "true"})
        and not SEC.activo({}) and not SEC.activo(None))
    e = tmp / "p" / "edit"
    e.mkdir(parents=True)
    chk("motivo: falta master.ass", "master.ass" in (SEC.motivo_no_soportado({}, e) or ""))
    (e / "master.ass").write_text(ASS.format(detras=""), encoding="utf-8")
    chk("motivo: falta la base", "av_nosubs" in (SEC.motivo_no_soportado({}, e) or ""))
    ff("-f", "lavfi", "-i", "color=c=0x204060:s=360x640:r=30:d=2", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
       "-shortest", "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", "-c:a", "aac", e / "av_nosubs.mp4")
    chk("motivo: None con master.ass + base", SEC.motivo_no_soportado({}, e) is None)
    chk("motivo: robles = NO SOPORTADO", "Remotion" in (SEC.motivo_no_soportado({"estilo": "robles"}, e) or ""))
    chk("motivo: ugc-dinamico sin motor ass = NO SOPORTADO", "Remotion" in (SEC.motivo_no_soportado({"estilo": "ugc-dinamico"}, e) or ""))
    chk("motivo: ugc-dinamico con motor ass = soportado", SEC.motivo_no_soportado({"estilo": "ugc-dinamico", "motor": "ass"}, e) is None)
    chk("base_sin_subs: sin detrás = av_nosubs", SEC.base_sin_subs(e).name == "av_nosubs.mp4")
    shutil.copy2(e / "av_nosubs.mp4", e / "av_nosubs_detras.mp4")
    chk("base_sin_subs: detrás SIN PresetDetras en el ass = av_nosubs", SEC.base_sin_subs(e).name == "av_nosubs.mp4")
    (e / "master.ass").write_text(ASS.format(detras="Style: PresetDetras,Arial,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,"
                                                    "1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1\n").replace(",Sub,,", ",PresetDetras,,", 0)
                              + "Dialogue: 0,0:00:00.00,0:00:01.00,PresetDetras,,0,0,0,,x\n", encoding="utf-8")
    chk("base_sin_subs: con PresetDetras = av_nosubs_detras", SEC.base_sin_subs(e).name == "av_nosubs_detras.mp4")
    (e / "av_nosubs_detras.mp4").unlink()
    (e / "master.ass").write_text(ASS.format(detras=""), encoding="utf-8")
    chk("filtro_ass: rutas con «:» escapado", "\\:" in SEC.filtro_ass(Path("C:/x/edit")) and SEC.filtro_ass(Path("C:/x/edit")).startswith("subtitles='"))

    # ── (2) editar.cmds_pieza("cartel") en seco
    T = tmp / "TT"
    for ad in ("ad1", "ad2"):
        (T / ad / "edit").mkdir(parents=True)
        for f in ("master.ass", "av_nosubs.mp4"):
            shutil.copy2(e / f, T / ad / "edit" / f)
        shutil.copy2(e / "av_nosubs.mp4", T / ad / "edit" / "final.mp4")
    cartel = [{"texto": "HOLA", "opts": "--banda arriba --desde 0 --hasta 1.5 --estilo plano"}]
    (T / "_edicion.json").write_text(json.dumps({"_default": {}, "ad1": {"pieza": "ad1", "cartel": cartel, "sub_encima_cartel": True},
                                                 "ad2": {"pieza": "ad2", "cartel": cartel}}), encoding="utf-8")
    cfg = editar.Cfg(T)
    with redirect_stdout(io.StringIO()):
        c1 = editar.cmds_pieza("cartel", T, "ad1", cfg, {}, False, dry=True) or []
        c2 = editar.cmds_pieza("cartel", T, "ad2", cfg, {}, False, dry=True) or []
    j1, j2 = [" ".join(map(str, c)) for c in c1], [" ".join(map(str, c)) for c in c2]
    chk("cmds con la clave: el cartel parte de av_nosubs", bool(j1) and "av_nosubs.mp4" in j1[0] and "final.mp4" not in j1[0].split("--out")[0],
        j1[:1])
    chk("cmds con la clave: el último es sub_encima_cartel.py", bool(j1) and "sub_encima_cartel.py" in j1[-1], j1[-1:])
    chk("cmds sin la clave: parte de final.mp4 y no quema el sub", bool(j2) and "final.mp4" in j2[0] and not any("sub_encima_cartel" in x for x in j2),
        j2[:1])
    chk("cmds: misma cantidad de eslabones + 1", len(c1) == len(c2) + 1, f"{len(c1)} vs {len(c2)}")

    # ── (3) quemar de verdad: caja opaca (= el cartel) y el sub ENCIMA
    con_caja = e / "final_txt.mp4"
    ff("-i", e / "av_nosubs.mp4", "-vf", "drawbox=x=40:y=220:w=280:h=200:color=0xE03030:t=fill", "-c:v", "libx264", "-qp", "0",
       "-pix_fmt", "yuv420p", "-c:a", "copy", con_caja)
    rc, err = SEC.quemar(e, con_caja, e / "quemado.mp4", crf=0)
    chk("quemar: rc 0", rc == 0, err[-300:])
    if rc == 0:
        a, b = cuadro(con_caja, 10), cuadro(e / "quemado.mp4", 10)
        zona = (slice(240, 400), slice(60, 300))
        blancos = int(((b[zona] > 220).all(axis=2)).sum())
        rojo_antes = int(((a[zona][:, :, 0] > 180) & (a[zona][:, :, 1] < 90)).sum())
        chk("quemar: el sub (blanco) se ve DELANTE de la caja roja", rojo_antes > 30000 and blancos > 1500, f"blancos {blancos} rojo {rojo_antes}")
        fuera = (slice(500, 640), slice(0, 360))
        chk("quemar: fuera del sub no cambia nada", int(np.abs(a[fuera] - b[fuera]).max()) <= 3)

    # ── (4) parche_ventana.etapa_sub_encima (F0 > 0) = el cuadro de la ruta completa
    import parche_ventana as PV  # noqa: E402
    largo = tmp / "largo.mp4"
    ff("-f", "lavfi", "-i", "testsrc2=s=360x640:r=30:d=4", "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", largo)
    shutil.copy2(e / "master.ass", e / "master.ass.bak")
    (e / "master.ass").write_text(ASS.format(detras="").replace("0:00:00.00,0:00:02.00", "0:00:02.00,0:00:03.00"), encoding="utf-8")
    completo = tmp / "completo.mp4"
    rc, err = SEC.quemar(e, largo, completo, crf=0)
    ven = tmp / "ventana.mp4"
    ff("-i", largo, "-vf", "trim=start_frame=45:end_frame=105,setpts=PTS-STARTPTS", "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", ven)
    salida = tmp / "ventana_sub.mp4"
    try:
        with redirect_stdout(io.StringIO()):
            PV.etapa_sub_encima(e, ven, 45, 60, 0, salida)
        def psnr(x, y):
            m = float(np.mean((x - y) ** 2))
            return 99.0 if m == 0 else 10 * np.log10(255 ** 2 / m)
        # 45+10 = 1,83 s (sin sub) · 45+20 = 2,17 s y 45+40 = 2,83 s (con sub) · 45+58 = 3,43 s (sin sub). El codificador es el de la
        # casa (venc: puede ser nvenc, con pérdida y el GOP en otro lugar) → se compara por PSNR, y el sub por la diferencia con la base
        filas, ok = [], True
        for k, con_sub in ((10, False), (20, True), (40, True), (58, False)):
            s, c, base = cuadro(salida, k), cuadro(completo, 45 + k), cuadro(largo, 45 + k)
            p, hay = psnr(s, c), int(((s > 230).all(axis=2) & ~(base > 230).all(axis=2)).sum()) > 800
            filas.append(f"{k}:{p:.1f}dB/{'sub' if hay else '-'}")
            ok = ok and p >= 38 and hay == con_sub
        chk("etapa_sub_encima: el cuadro k de la ventana = el 45+k de la ruta completa, con el sub sólo donde va", ok, filas)
    except Exception as ex:  # noqa: BLE001
        chk("etapa_sub_encima: corre", False, f"{type(ex).__name__}: {ex}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

for n, e_, x in RES:
    print(f"{e_:6} {n}" + (f"  [{x}]" if e_ != "PASA" else ""))
sys.exit(1 if any(e_ == "FALLA" for _, e_, _ in RES) else 0)
