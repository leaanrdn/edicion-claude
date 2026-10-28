# -*- coding: utf-8 -*-
"""test_cuerpo_hook_sin_musica.py — 28-10 (H66 errores, bloque A + B2 + C3a): CUERPO / HOOK FOUNDER suelto = SIN música.
(1) `tipo_pieza.tipo_founder` clasifica cuerpo / hook / None (y BRF la reusa) · (2) `editar.Cfg.get(…, "music")` = "" en
cuerpo/hook aunque pieza/_default lo traigan; en una renovada no FOUNDER, como antes · (3) `musica_registro`: escribe
`archivo: ""`, `sincronizar_job` respeta `""`, `cancion_mezclada` ignora un registro más viejo que `spine.wav` ·
(4) gate `gate_sin_musica` ROJO/OK y `musica` en la etapa av · (5) subs: `karaoke` false explícito, font/peso de la pieza
pisan, `maxw` llega · (6) `hook_mas_cuerpo.cuerpo_no_apto` frena final_sinmusica y cuerpo con canción · (7) disco < piso →
rc 2 sólo con pasos que renderizan · (8) `pip_box_de_compose` con pips[] → `--cortar-caja` sólo pips achicados; corte separa
componentes · (9) ficha: «SIN música» y regla de 4 s del cuerpo.
Uso: python scripts/verificar/test_cuerpo_hook_sin_musica.py   (exit 0 = pasa; todo en una carpeta temporal)
"""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "banco"))
sys.path.insert(0, str(EDIC / "scripts" / "guion"))
sys.stdout.reconfigure(encoding="utf-8")

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def wj(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")


def rj(p):
    return json.loads(p.read_text(encoding="utf-8"))


def callado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as b:
        r = fn(*a, **k)
    return r, b.getvalue()


def main():
    from comun.tipo_pieza import tipo_founder
    import broll_reuso_founder as BRF
    tmp = Path(tempfile.mkdtemp(prefix="test_sinmus_"))
    try:
        # ---- (1) tipo ----
        casos = {"FOUNDER-CUERPO-H66-FR": "cuerpo", "FOUNDER-H66-R1-SUPLEMENTO": "hook", "FOUNDER-H65-RENOVADA-10": None,
                 "R68": None, "H61-REF": None, "FOUNDER-H67-R1-SILENCIO-CRUDOS": None, "FOUNDER-CUERPO-FINDEANO": "cuerpo",
                 "FOUNDER-R4-ANG": None}
        mal = {k: tipo_founder(k) for k, v in casos.items() if tipo_founder(k) != v}
        chk("(1) tipo_founder: cuerpo/hook/None en 8 nombres reales", not mal, mal)
        chk("(1) BRF reusa es_cuerpo/numero_h de tipo_pieza",
            BRF.es_cuerpo(Path("x/FOUNDER-CUERPO-H66-FR")) and BRF.numero_h("FOUNDER-H66-R1") == 66
            and BRF.es_cuerpo.__module__.endswith("tipo_pieza"))
        # ---- (2) Cfg ----
        import editar
        cu = tmp / "FOUNDER-CUERPO-H99-T"
        hk = tmp / "FOUNDER-H99-R1-T"
        rn = tmp / "R99"
        for d in (cu, hk, rn):
            wj(d / "_edicion.json", {"_default": {"music": "monton/A.WAV"}, "ad1": {"music": "monton/B.WAV"}, "ad2": {}})
        cc, _ = callado(editar.Cfg, cu)
        ch, _ = callado(editar.Cfg, hk)
        cr, _ = callado(editar.Cfg, rn)
        chk("(2) cuerpo: music = \"\" aunque la pieza diga B", cc.get("ad1", "music") == "" and cc.get("ad2", "music") == "")
        chk("(2) hook: music = \"\"", ch.get("ad1", "music") == "" and ch.get("ad2", "music") == "")
        chk("(2) renovada no FOUNDER: como antes (pieza B, _default A)",
            cr.get("ad1", "music") == "monton/B.WAV" and cr.get("ad2", "music") == "monton/A.WAV")
        # ---- (3) musica_registro ----
        import musica_registro as MR
        e = cu / "ad1" / "edit"
        e.mkdir(parents=True, exist_ok=True)
        MR.escribir(e, "", -32, "build")
        chk("(3) escribir anota archivo \"\" (build sin música)", (e / MR.NOMBRE).exists() and rj(e / MR.NOMBRE)["archivo"] == "")
        wj(e / "job.json", {"music": "monton/Corporate Inspirational.WAV"})
        r = MR.sincronizar_job(cu, "ad1", rj(cu / "_edicion.json"), quiere="")
        chk("(3) sincronizar_job(quiere=\"\") saca la canción", r and r[1] == "" and rj(e / "job.json")["music"] == "", r)
        wj(rn / "_edicion.json", {"ad1": {"music": ""}, "ad2": {}})
        wj(rn / "ad1" / "edit" / "job.json", {"music": "monton/X.WAV"})
        wj(rn / "ad2" / "edit" / "job.json", {"music": "monton/X.WAV"})
        r1 = MR.sincronizar_job(rn, "ad1")
        r2 = MR.sincronizar_job(rn, "ad2")
        chk("(3) \"music\": \"\" explícito en _edicion.json se respeta; sin la clave no se toca", r1 and r1[1] == "" and r2 is None,
            (r1, r2))
        # registro viejo vs spine
        wj(e / "job.json", {"music": ""})
        wj(e / MR.NOMBRE, {"archivo": "monton/C.WAV", "ts": time.time() - 100})
        (e / "spine.wav").write_bytes(b"x")
        chk("(3) registro con canción MÁS VIEJO que spine.wav → ninguna", MR.cancion_mezclada(e) == ("", ""), MR.cancion_mezclada(e))
        wj(e / MR.NOMBRE, {"archivo": "monton/C.WAV", "ts": time.time() + 100})
        chk("(3) registro con canción del último build → la canción", MR.cancion_mezclada(e)[0] == "monton/C.WAV")
        wj(e / "job.json", {"music": "monton/D.WAV"})
        chk("(3) job.json con canción manda", MR.cancion_mezclada(e) == ("monton/D.WAV", "job.json"))
        # ---- (4) gate ----
        import cierre_pieza as CP
        g = CP.gate_sin_musica(e, "cuerpo", "T", "ad1")
        chk("(4) gate: cuerpo con canción → ROJO", g.estado == "ROJO" and "musica" in CP.NO_DECLARABLES, g.resumen)
        wj(e / "job.json", {"music": ""})
        MR.escribir(e, "", -32, "build")
        g = CP.gate_sin_musica(e, "hook", "T", "ad1")
        chk("(4) gate: sin canción → OK", g.estado == "OK", g.resumen)
        chk("(4) `musica` corre en la etapa av (frena antes de subs)", "musica" in CP.ETAPAS["av"])
        chk("(4) buscar_declarado NO acepta `musica`", CP.buscar_declarado(cu, "ad1", "ad1", "musica") is None)
        # ---- (5) subs: karaoke / font / maxw ----
        sb = tmp / "R98"
        wj(sb / "_edicion.json", {"_default": {"font": "Poppins"}, "ad1": {"estilo": "2", "karaoke": False, "font": "Inter",
                                                                         "peso": "Bold", "maxw": 1}})
        wj(sb / "ad1" / "edit" / "job.json", {"estilo": "2", "font": "Roboto", "peso": "ExtraBold", "maxw": 3})
        cfs, _ = callado(editar.Cfg, sb)
        try:
            callado(editar._cmds_pieza, "subs", sb, "ad1", cfs, {}, False, False)
            J = rj(sb / "ad1" / "edit" / "job.json")
            chk("(5) karaoke false explícito escrito aunque el job no traía la clave", J.get("karaoke") is False, J)
            chk("(5) font/peso de la PIEZA pisan al job", J.get("font") == "Inter" and J.get("peso") == "Bold", J)
            chk("(5) maxw de _edicion.json llega al job", J.get("maxw") == 1, J)
            wj(sb / "ad1" / "edit" / "job.json", {"estilo": "2", "font": "Fjalla_One", "peso": "Bold"})
            wj(sb / "_edicion.json", {"ad1": {"estilo": "2", "font": "Fjalla One", "peso": "Bold"}})
            cfs, _ = callado(editar.Cfg, sb)
            callado(editar._cmds_pieza, "subs", sb, "ad1", cfs, {}, False, False)
            chk("(5) mismo nombre escrito distinto («Fjalla One»/«Fjalla_One») no se toca",
                rj(sb / "ad1" / "edit" / "job.json")["font"] == "Fjalla_One")
            wj(sb / "_edicion.json", {"_default": {"font": "Poppins"}, "ad1": {"estilo": "2"}})
            wj(sb / "ad1" / "edit" / "job.json", {"estilo": "2", "font": "Roboto"})
            cfs, _ = callado(editar.Cfg, sb)
            callado(editar._cmds_pieza, "subs", sb, "ad1", cfs, {}, False, False)
            J = rj(sb / "ad1" / "edit" / "job.json")
            chk("(5) font del _default NO pisa al job (como antes) y sin karaoke en la pieza no se escribe",
                J["font"] == "Roboto" and "karaoke" not in J, J)
        except Exception as ex:  # noqa: BLE001
            chk("(5) paso subs corrió", False, f"{type(ex).__name__}: {ex}")
        # ---- (6) hook_mas_cuerpo ----
        import hook_mas_cuerpo as H
        no = H.cuerpo_no_apto(cu / "ad1" / "edit" / "final_sinmusica.mp4")
        chk("(6) --cuerpo final_sinmusica → FRENA", bool(no) and "SFX" in no, no)
        wj(e / "job.json", {"music": "monton/Corporate Inspirational.WAV"})
        no = H.cuerpo_no_apto(cu / "ad1" / "edit" / "entregable.mp4")
        chk("(6) cuerpo con canción → FRENA con el comando", bool(no) and "--desde build" in no, no)
        wj(e / "job.json", {"music": ""})
        MR.escribir(e, "", -32, "build")
        chk("(6) cuerpo SIN música → sirve", H.cuerpo_no_apto(cu / "ad1" / "edit" / "entregable.mp4") is None)
        H.MUSICA_DADA = None
        wj(hk / "_edicion.json", {"ad1": {"music": "monton/B.WAV"}})
        try:
            callado(H.musica_de, hk, "ad1")
            chk("(6) HOOK FOUNDER sin --musica → FRENA (no vale _edicion.json ni job.json)", False)
        except SystemExit as ex:
            chk("(6) HOOK FOUNDER sin --musica → FRENA (no vale _edicion.json ni job.json)", "--musica" in str(ex.code), ex.code)
        # ---- (7) disco ----
        viejo = editar.libre_gb
        try:
            editar.libre_gb = lambda p: 11.0
            rc, o = callado(editar.frenar_por_disco, cu, ["build", "qa_build", "subs"])
            chk("(7) 11 GB libres + build → rc 2 con `!!` y el comando de liberar_disco",
                rc == 2 and "!!" in o and "liberar_disco.py --intermedios FOUNDER-CUERPO-H99-T" in o, o)
            rc, _ = callado(editar.frenar_por_disco, cu, ["cierre"])
            chk("(7) --solo cierre (no renderiza) no frena", rc == 0)
            editar.libre_gb = lambda p: 40.0
            rc, _ = callado(editar.frenar_por_disco, cu, ["build"])
            chk("(7) 40 GB libres → sigue", rc == 0)
        finally:
            editar.libre_gb = viejo
        # ---- (8) pip_box_de_compose + cortar ----
        cj = tmp / "compose.json"
        wj(cj, {"pips": [{"t0": 7.4, "t1": 11.5, "crop": [0, 0, 1080, 1920], "alto": 1.0, "ancho": 1080},
                         {"t0": 18.6, "t1": 20.8, "crop": [0, 420, 1080, 1500], "alto": 0.45}]})
        args = CP.pip_box_de_compose(cj)
        chk("(8) pips[]: sólo el pip achicado → --cortar-caja con su tramo",
            args == ["--cortar-caja", "0,1057,622,1920@18.600-20.800"], args)    # y = 1920 − alto (sin "y" en el item)
        wj(cj, {"matte": {"crop": [0, 0, 1080, 1920]}, "pip": {"x": 30, "alto": 0.33}})
        args = CP.pip_box_de_compose(cj)
        chk("(8) formato viejo (matte): --sin-caja como antes", args[:1] == ["--sin-caja"] and len(args) == 2, args)
        try:
            import numpy as np
            import cv2
            import capa_vs_persona as CV
            alfa = np.zeros((960, 540), np.uint8)
            alfa[100:960, 300:540] = 255          # persona del fondo
            alfa[528:960, 0:311] = 255            # pip de esquina pegado (0,1056,622,1919 a media resolución)
            c = [CV.leer_corte("0,1056,622,1919@18.6-20.8")]
            n0 = cv2.connectedComponents((alfa > 128).astype(np.uint8))[0] - 1
            a1 = CV.cortar_cajas(alfa.copy(), c, 19.0)
            n1 = cv2.connectedComponents((a1 > 128).astype(np.uint8))[0] - 1
            a2 = CV.cortar_cajas(alfa.copy(), c, 25.0)
            chk("(8) corte en su tramo: 1 → 2 personas (pip y fondo separados, el pip NO se borra)",
                n0 == 1 and n1 == 2 and a1[700, 100] == 255, (n0, n1))
            chk("(8) fuera del tramo no se corta", (a2 == alfa).all())
        except ImportError as ex:
            print(f"(sin cv2/numpy: casos de corte salteados — {ex})")
        # ---- (9) ficha ----
        import ficha_pieza as FP
        chk("(9) la línea de música de REGLAS se reconoce (para reemplazarla)", FP.MUSICA_REGLA in FP.REGLAS)
        chk("(9) cuerpo: regla de 4 s con zoom/eventual que NO cortan", "Zoom, texto eventual e insert flotante NO" in FP.HUECO_CUERPO
            and "4 s" in FP.HUECO_CUERPO)
        chk("(9) C7: verificación visual con tiempos de pieza_info timeline → _INFORME.json",
            "pieza_info.py <T> <p> timeline" in FP.REGLAS and "_INFORME.json" in FP.REGLAS)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{'OK' if not fallas else 'FALLAN ' + str(len(fallas))}")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
