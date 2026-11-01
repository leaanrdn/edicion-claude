# -*- coding: utf-8 -*-
"""test_sub_encima_cartel.py — ORDEN DE CAPAS (01-11; 15:1x DEFAULT ENCENDIDO, Leandro: «primero cartel, luego subs»).
(1) `sub_encima_cartel`: activo/explicito (default ON) · base_sin_subs · motivo_no_soportado · `decidir` (única fuente): pieza nueva =
nuevo · `false` explícito = viejo · Remotion sin la clave = viejo + aviso · Remotion con `true` = ROJO · ENTREGADA sin marca = conserva
el viejo · `true` la pasa al nuevo · marcas nueva/vieja/del 01-11 · final.mp4 que no sale de la base = viejo (con `true` = rojo)
(2) `editar.cmds_pieza("cartel")` en seco: qué base y si cierra con sub_encima_cartel.py en cada caso (íconos solos: nunca) + la marca
la escribe sólo la corrida real · (3) `quemar` de verdad: el sub queda DELANTE de una caja opaca · (4) `main()` del script: quema sólo
si la cadena rehízo final_txt (marca pendiente), una vez, y nunca sobre un final_txt viejo (sub doble) · (5) `parche_ventana.
etapa_sub_encima` = mismo cuadro que la ruta completa (F0 > 0) · (6) `texto_vs_cara_final.sub_encima_de` lee el orden EN DISCO.
Todo en un temporal (ninguna tanda real).
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_sub_encima_cartel.py   (exit 0 = todo pasa)"""
import io
import json
import os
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
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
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


def callar(f, *a, **k):
    b = io.StringIO()
    with redirect_stdout(b):
        r = f(*a, **k)
    return r, b.getvalue()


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
    chk("activo: DEFAULT encendido (sin la clave / None)", SEC.activo({}) is True and SEC.activo(None) is True and SEC.DEFAULT is True)
    chk("activo: `false` explícito lo apaga, `true` lo prende", SEC.activo({"sub_encima_cartel": False}) is False
        and SEC.activo({"sub_encima_cartel": True}) is True)
    chk("explicito: sólo booleanos («true» texto = sin declarar)", SEC.explicito({"sub_encima_cartel": "true"}) is None
        and SEC.explicito({"sub_encima_cartel": False}) is False and SEC.explicito({}) is None)
    e = tmp / "p" / "edit"
    e.mkdir(parents=True)
    chk("motivo: falta master.ass", "master.ass" in (SEC.motivo_no_soportado({}, e) or ""))
    (e / "master.ass").write_text(ASS.format(detras=""), encoding="utf-8")
    chk("motivo: falta la base", "av_nosubs" in (SEC.motivo_no_soportado({}, e) or ""))
    ff("-f", "lavfi", "-i", "color=c=0x204060:s=360x640:r=30:d=2", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
       "-shortest", "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", "-c:a", "aac", e / "av_nosubs.mp4")
    chk("motivo: None con master.ass + base", SEC.motivo_no_soportado({}, e) is None)
    chk("motivo: robles = Remotion", "Remotion" in (SEC.motivo_no_soportado({"estilo": "robles"}, e) or ""))
    chk("motivo: ugc-dinamico sin motor ass = Remotion", "Remotion" in (SEC.motivo_no_soportado({"estilo": "ugc-dinamico"}, e) or ""))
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

    # decidir — final.mp4 = la base con el audio COPIADO (lo que deja subs.py)
    ff("-i", e / "av_nosubs.mp4", "-c", "copy", e / "final.mp4")
    D = SEC.decidir
    d = D({}, e)
    chk("decidir: pieza NUEVA sin la clave = orden nuevo (DEFAULT)", d["orden"] == "nuevo" and not d["rojo"] and "DEFAULT" in d["motivo"], d)
    d = D({"sub_encima_cartel": False}, e)
    chk("decidir: `false` explícito = viejo", d["orden"] == "viejo" and not d["rojo"], d)
    d = D({"estilo": "robles"}, e)
    t = SEC.texto_orden(d)
    chk("decidir: Remotion SIN la clave = viejo + aviso visible (nunca rojo)", d["orden"] == "viejo" and not d["rojo"]
        and t.startswith("orden viejo") and "Remotion" in t, t)
    d = D({"estilo": "ugc-dinamico", "sub_encima_cartel": True}, e)
    chk("decidir: Remotion con `true` = ROJO", d["rojo"] and "Remotion" in d["motivo"], d)
    d = D({"sub_encima_cartel": "false"}, e)
    chk("decidir: valor no booleano = default + nota", d["orden"] == "nuevo" and "no es true/false" in d["motivo"], d)
    # ENTREGADA en el orden viejo: final_txt.mp4 SIN marca
    shutil.copy2(e / "final.mp4", e / "final_txt.mp4")
    d = D({}, e)
    chk("decidir: ENTREGADA sin marca y sin la clave = conserva el VIEJO", d["orden"] == "viejo" and d["entregada"] == "viejo"
        and "ENTREGADA" in d["motivo"], d)
    d = D({"sub_encima_cartel": True}, e)
    chk("decidir: ENTREGADA vieja + `true` = pasa al nuevo (y lo dice)", d["orden"] == "nuevo" and not d["rojo"] and "pasa al nuevo" in d["motivo"], d)
    (e / SEC.MARCA).write_text(json.dumps({"orden": "nuevo", "mtime_ns": 1}), encoding="utf-8")
    chk("decidir: marca «nuevo» = nuevo", D({}, e)["orden"] == "nuevo")
    (e / SEC.MARCA).write_text(json.dumps({"orden": "viejo"}), encoding="utf-8")
    chk("decidir: marca «viejo» = viejo (conserva)", D({}, e)["orden"] == "viejo")
    (e / SEC.MARCA).write_text(json.dumps({"mtime_ns": 1, "base": "av_nosubs.mp4", "crf": 18}), encoding="utf-8")
    chk("orden_en_disco: marca del 01-11 (sin «orden») = nuevo", SEC.orden_en_disco(e) == "nuevo")
    (e / SEC.MARCA).unlink()
    (e / "final_txt.mp4").unlink()
    chk("orden_en_disco: sin final_txt ni marca = None (pieza nueva)", SEC.orden_en_disco(e) is None)
    # procedencia: final.mp4 con OTRO audio que la base (prefijo sin fuentes, pops, mezcla a mano)
    shutil.copy2(e / "final.mp4", e / "final_ok.mp4")
    ff("-i", e / "final_ok.mp4", "-f", "lavfi", "-i", "sine=f=440:r=48000:d=2", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
       "-c:a", "aac", "-shortest", e / "final.mp4")
    d = D({}, e)
    chk("decidir: final.mp4 que NO sale de la base = viejo + motivo", d["orden"] == "viejo" and "audio" in d["motivo"], d)
    chk("decidir: ídem con `true` = ROJO", D({"sub_encima_cartel": True}, e)["rojo"])
    chk("decidir: procedencia=False no mira el audio", D({}, e, procedencia=False)["orden"] == "nuevo")
    os.replace(e / "final_ok.mp4", e / "final.mp4")

    # ── (2) editar.cmds_pieza("cartel") en seco
    T = tmp / "TT"
    for ad in ("ad1", "ad2", "ad3", "ad4", "ad5", "ad6", "ad7"):
        (T / ad / "edit").mkdir(parents=True)
        for f in ("master.ass", "av_nosubs.mp4", "final.mp4"):
            shutil.copy2(e / f, T / ad / "edit" / f)
    shutil.copy2(e / "final.mp4", T / "ad4" / "edit" / "final_txt.mp4")          # ad4 = ENTREGADA en el orden viejo
    (T / "ad7" / "edit" / "iconos_tachados.json").write_text(json.dumps({"items": "parlante@1"}), encoding="utf-8")
    cartel = [{"texto": "HOLA", "opts": "--banda arriba --desde 0 --hasta 1.5 --estilo plano"}]
    (T / "_edicion.json").write_text(json.dumps({
        "_default": {},
        "ad1": {"pieza": "ad1", "cartel": cartel, "sub_encima_cartel": True},
        "ad2": {"pieza": "ad2", "cartel": cartel},
        "ad3": {"pieza": "ad3", "cartel": cartel, "sub_encima_cartel": False},
        "ad4": {"pieza": "ad4", "cartel": cartel},
        "ad5": {"pieza": "ad5", "cartel": cartel, "estilo": "robles"},
        "ad6": {"pieza": "ad6", "cartel": cartel, "estilo": "robles", "sub_encima_cartel": True},
        "ad7": {"pieza": "ad7"}}), encoding="utf-8")
    cfg = editar.Cfg(T)
    C, OUT = {}, {}
    for ad in ("ad1", "ad2", "ad3", "ad4", "ad5", "ad6", "ad7"):
        C[ad], OUT[ad] = callar(editar.cmds_pieza, "cartel", T, ad, cfg, {}, False, dry=True)
    J = {k: [" ".join(map(str, c)) for c in (v or [])] for k, v in C.items()}

    def desde(ad, nombre):
        return bool(J[ad]) and nombre in J[ad][0].split("--out")[0]

    def cierra(ad):
        return bool(J[ad]) and "sub_encima_cartel.py" in J[ad][-1]
    chk("cmds `true`: parte de av_nosubs y cierra con sub_encima_cartel.py", desde("ad1", "av_nosubs.mp4") and cierra("ad1"), J["ad1"][:1])
    chk("cmds SIN la clave (pieza nueva) = DEFAULT: parte de av_nosubs y cierra con sub_encima_cartel.py",
        desde("ad2", "av_nosubs.mp4") and cierra("ad2") and "orden de capas NUEVO" in OUT["ad2"], OUT["ad2"][-300:])
    chk("cmds `false`: parte de final.mp4 y no quema el sub", desde("ad3", "final.mp4") and not any("sub_encima_cartel.py" in x for x in J["ad3"])
        and "orden viejo" in OUT["ad3"])
    chk("cmds: misma cantidad de eslabones + 1", len(C["ad1"]) == len(C["ad3"]) + 1, f"{len(C['ad1'])} vs {len(C['ad3'])}")
    chk("cmds ENTREGADA vieja sin la clave: conserva el orden viejo y lo DICE", desde("ad4", "final.mp4") and not cierra("ad4")
        and "ENTREGADA" in OUT["ad4"], OUT["ad4"][-300:])
    chk("cmds Remotion sin la clave: orden viejo + aviso «orden viejo … Remotion», sin rojo", C["ad5"] is not None and desde("ad5", "final.mp4")
        and not cierra("ad5") and "orden viejo" in OUT["ad5"] and "Remotion" in OUT["ad5"], OUT["ad5"][-300:])
    chk("cmds Remotion con `true`: ROJO (None)", C["ad6"] is None and "NO SOPORTADO" in OUT["ad6"], OUT["ad6"][-300:])
    chk("cmds íconos SOLOS (sin cartel): no re-quema el sub (sería doble)", bool(J["ad7"]) and "iconos_aplicar.py" in J["ad7"][-1]
        and not any("sub_encima_cartel.py" in x for x in J["ad7"]), J["ad7"])
    chk("cmds en seco: no escribe marcas", not any((T / ad / "edit" / SEC.MARCA).exists() for ad in C))
    callar(editar.cmds_pieza, "cartel", T, "ad2", cfg, {}, False, dry=False)
    m2 = SEC.leer_marca(T / "ad2" / "edit")
    chk("cmds de verdad: deja la marca «nuevo» PENDIENTE antes de la cadena", m2.get("orden") == "nuevo" and m2.get("pendiente") is True, m2)
    callar(editar.cmds_pieza, "cartel", T, "ad4", cfg, {}, False, dry=False)
    chk("cmds de verdad (entregada vieja): marca «viejo»", SEC.leer_marca(T / "ad4" / "edit").get("orden") == "viejo")
    chk("editar.sub_encima = activo (default ON; `false` = no)", editar.sub_encima(cfg, "ad2") and not editar.sub_encima(cfg, "ad3"))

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

    # ── (4) main() del script: quema sólo si la cadena rehízo final_txt, UNA vez, nunca sobre uno viejo
    E2 = T / "ad2" / "edit"            # marca pendiente (de la corrida «de verdad» de arriba), sin final_txt todavía
    (E2 / "fonts").mkdir(exist_ok=True)
    # = la cadena del cartel dejó final_txt (caja, sin sub); testsrc2 para que pese como un video (main descarta salidas < 10 KB)
    ff("-f", "lavfi", "-i", "testsrc2=s=360x640:r=30:d=2", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
       "-vf", "drawbox=x=40:y=220:w=280:h=200:color=0xE03030:t=fill", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p",
       "-c:a", "aac", E2 / "final_txt.mp4")
    rc1, o1 = callar(SEC.main, [str(T), "ad2"])
    m = SEC.leer_marca(E2)
    chk("main: marca pendiente + final_txt nuevo → quema y deja la marca al día", rc1 == 0 and "OK ->" in o1
        and m.get("mtime_ns") == (E2 / "final_txt.mp4").stat().st_mtime_ns and not m.get("pendiente"), o1[-300:])
    rc2, o2 = callar(SEC.main, [str(T), "ad2"])
    chk("main: 2.ª corrida = no se repite (sin sub doble)", rc2 == 0 and "no se repite" in o2, o2[-200:])
    SEC.fijar_orden(E2, "nuevo")                        # se arma el paso otra vez, pero la cadena NO corre
    rc3, o3 = callar(SEC.main, [str(T), "ad2"])
    chk("main: pendiente y final_txt SIN cambiar = no quema, rc 1", rc3 == 1 and "no cambió" in o3, o3[-200:])
    (E2 / SEC.MARCA).unlink()
    rc4, o4 = callar(SEC.main, [str(T), "ad2"])
    chk("main: final_txt SIN marca (hecho en el orden viejo) = vieja → nada que quemar", rc4 == 0 and "orden viejo" in o4, o4[-200:])
    rc5, o5 = callar(SEC.main, [str(T), "ad1"])          # `true` explícito, pero ad1 no tiene final_txt
    chk("main: `true` sin final_txt = rc 1 (falta)", rc5 == 1 and "falta" in o5, o5[-200:])
    shutil.copy2(e / "final.mp4", T / "ad1" / "edit" / "final_txt.mp4")
    rc6, o6 = callar(SEC.main, [str(T), "ad1"])
    chk("main: `true` + final_txt SIN marca (viejo, ya con sub) = NO quema encima (sub doble), rc 1", rc6 == 1 and "sub doble" in o6, o6[-200:])
    rc7, o7 = callar(SEC.main, [str(T), "ad5"])
    chk("main: Remotion sin la clave = orden viejo, nada que quemar (rc 0)", rc7 == 0 and "Remotion" in o7, o7[-200:])

    # ── (5) parche_ventana.etapa_sub_encima (F0 > 0) = el cuadro de la ruta completa
    import parche_ventana as PV  # noqa: E402
    largo = tmp / "largo.mp4"
    ff("-f", "lavfi", "-i", "testsrc2=s=360x640:r=30:d=4", "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", largo)
    (e / "master.ass").write_text(ASS.format(detras="").replace("0:00:00.00,0:00:02.00", "0:00:02.00,0:00:03.00"), encoding="utf-8")
    completo = tmp / "completo.mp4"
    rc, err = SEC.quemar(e, largo, completo, crf=0)
    ven = tmp / "ventana.mp4"
    ff("-i", largo, "-vf", "trim=start_frame=45:end_frame=105,setpts=PTS-STARTPTS", "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv420p", ven)
    salida = tmp / "ventana_sub.mp4"
    try:
        callar(PV.etapa_sub_encima, e, ven, 45, 60, 0, salida)

        def psnr(x, y):
            m_ = float(np.mean((x - y) ** 2))
            return 99.0 if m_ == 0 else 10 * np.log10(255 ** 2 / m_)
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

    # ── (6) texto_vs_cara_final.sub_encima_de: el orden EN DISCO (marca), o `true` explícito
    try:
        import texto_vs_cara_final as TVC  # noqa: E402
        chk("gate: entregada vieja (final_txt sin marca… ahora marca «viejo») = sub NO encima", TVC.sub_encima_de(T / "ad4" / "edit") is False)
        SEC.fijar_orden(T / "ad3" / "edit", "nuevo")
        chk("gate: marca «nuevo» = sub encima (aunque la clave diga otra cosa: manda lo hecho)", TVC.sub_encima_de(T / "ad3" / "edit") is True)
        chk("gate: `true` explícito sin marca = sub encima (ventana de parche_ventana)", TVC.sub_encima_de(T / "ad1" / "edit") is True)
        chk("gate: pieza sin final_txt ni marca ni clave = no", TVC.sub_encima_de(T / "ad5" / "edit") is False)
    except Exception as ex:  # noqa: BLE001
        chk("gate: texto_vs_cara_final importa", False, f"{type(ex).__name__}: {ex}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

for n, e_, x in RES:
    print(f"{e_:6} {n}" + (f"  [{x}]" if e_ != "PASA" else ""))
print(f"\n{sum(1 for r in RES if r[1] == 'PASA')}/{len(RES)} pasan")
sys.exit(1 if any(e_ == "FALLA" for _, e_, _ in RES) else 0)
