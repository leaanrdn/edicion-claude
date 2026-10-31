# -*- coding: utf-8 -*-
"""test_gates_cartel_eventual.py — 30-10 (H68-R2 ad4): cartel + TEXTO EVENTUAL simultáneos ya no se miden como UN cartel.
(1) `cartel_hook_una_altura`: con el eventual declarado (`"eventual": true` / `--eventual`) y su sidecar → OK; el MISMO video
    con el 2.º texto declarado como CARTEL → ROJO (como antes); cartel de VERDAD partido en 2 alturas → ROJO; eventual sin
    sidecar → se mide unido como antes, con aviso · (2) `capa_vs_persona.franjas`: 2 capas lejos = 2 cajas, renglones
    de un mismo cartel = 1 caja, mancha de ruido lejos se descarta, mancha cerca se suma · (3) `cierre_pieza`: la clave
    `_cierre_capa_vs_persona_cartel` declara (con «falso positivo»/«aceptado»), sin disparador no; un NO declarable nunca;
    `rojos_entrega.json` con las líneas exactas acepta también un control DECLARABLE, una línea nueva no.
Uso: python scripts/verificar/test_gates_cartel_eventual.py   (exit 0 = pasa; todo en una carpeta temporal)
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.stdout.reconfigure(encoding="utf-8")
W, H, FPS, DUR = 1080, 1920, 10, 3.0
GATE = EDIC / "scripts" / "verificar" / "cartel_hook_una_altura.py"

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def wj(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def video(p, cajas):
    """mp4 gris 60 con cajas blancas [(t0, t1, y0, y1)] (x 200-880)."""
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv420p", str(p)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)):
        t = k / FPS
        f = np.full((H, W), 60, np.uint8)
        for t0, t1, y0, y1 in cajas:
            if t0 <= t < t1:
                f[y0:y1, 200:880] = 255
        pr.stdin.write(f.tobytes())
    pr.stdin.close()
    pr.wait()


def pieza(base, nombre, cartel, capas, sidecars):
    """tanda temporal con ad1: _edicion.json + final.mp4 (vacío) + final_txt.mp4 (capas) + sidecars {nombre: dict}."""
    t = base / nombre
    e = t / "ad1" / "edit"
    e.mkdir(parents=True, exist_ok=True)
    wj(t / "_edicion.json", {"ad1": {"cartel": cartel}})
    video(e / "final.mp4", [])
    video(e / "final_txt.mp4", capas)
    for n, d in sidecars.items():
        wj(e / n, d)
    return t


def gate(t):
    r = subprocess.run([sys.executable, str(GATE), str(t), "ad1"], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def sc(texto, y, alto, desde, hasta, estilo="negra"):
    return {"estilo": estilo, "texto": texto, "y": y, "alto": alto, "tinta_top": 0, "tinta_bot": alto, "desde": desde, "hasta": hasta}


tmp = Path(tempfile.mkdtemp(prefix="test_gates_ev_"))
try:
    # ── (1) cartel_hook_una_altura ──────────────────────────────────────────────────────────────────────────────────────
    CART = {"texto": "ZUMBIDO +45", "opts": "--estilo negra --lado arriba --desde 0 --hasta 3"}
    EV = {"texto": "BIOQUÍMICO", "eventual": True, "opts": "--estilo sombra --sombra nube --eventual --desde 0.3 --hasta 1.0"}
    capas = [(0.0, 3.0, 200, 340), (0.3, 1.0, 1440, 1670)]
    scs = {"final_txt_1.json": sc("ZUMBIDO +45", 200, 140, 0.0, 3.0),
           "final_txt.json": sc("BIOQUÍMICO", 1440, 230, 0.3, 1.0, "sombra")}
    t = pieza(tmp, "A", [CART, EV], capas, scs)
    rc, out = gate(t)
    chk("(1a) cartel arriba + eventual abajo simultáneos → OK", rc == 0, out)
    chk("(1a) dice que sacó el eventual de la caja", "EVENTUAL(es) fuera de la caja" in out, out)

    EV2 = dict(EV, opts=EV["opts"])
    EV2.pop("eventual")                                        # sólo el flag --eventual en opts
    t = pieza(tmp, "A2", [CART, EV2], capas, scs)
    rc, out = gate(t)
    chk("(1b) eventual sólo por `--eventual` en opts → OK", rc == 0, out)

    # (el tramo del hook termina en el `--hasta` del ÚLTIMO cartel encadenado, no en el mayor: comportamiento de siempre, por
    # eso acá el 2.º cartel declara hasta 3 s)
    NOEV = {"texto": "BIOQUÍMICO", "opts": "--estilo negra --cartel --desde 0.3 --hasta 3"}
    t = pieza(tmp, "B", [CART, NOEV], capas, {"final_txt_1.json": sc("ZUMBIDO +45", 200, 140, 0.0, 3.0),
                                              "final_txt.json": sc("BIOQUÍMICO", 1440, 230, 0.3, 3.0, "sombra")})
    rc, out = gate(t)
    chk("(1c) mismo video con el 2.º texto como CARTEL → ROJO (como antes)", rc == 1 and "CAMBIA de lugar" in out, out)

    P1 = {"texto": "ZUMBIDO", "opts": "--estilo negra --desde 0 --hasta 1.5"}
    P2 = {"texto": "ZUMBIDO", "opts": "--estilo negra --cartel --desde 1.5 --hasta 3"}
    t = pieza(tmp, "C", [P1, P2], [(0.0, 1.5, 200, 340), (1.5, 3.0, 900, 1040)],
              {"final_txt_1.json": sc("ZUMBIDO", 200, 140, 0.0, 1.5), "final_txt.json": sc("ZUMBIDO", 900, 140, 1.5, 3.0)})
    rc, out = gate(t)
    chk("(1d) cartel de VERDAD partido en 2 alturas (video) → ROJO", rc == 1 and "CAMBIA de lugar" in out, out)

    P2y = dict(P2, opts=P2["opts"] + " --y-manual 900")
    t = pieza(tmp, "C2", [dict(P1, opts=P1["opts"] + " --y-manual 200"), P2y], [(0.0, 1.5, 200, 340), (1.5, 3.0, 900, 1040)],
              {"final_txt_1.json": sc("ZUMBIDO", 200, 140, 0.0, 1.5), "final_txt.json": sc("ZUMBIDO", 900, 140, 1.5, 3.0)})
    rc, out = gate(t)
    chk("(1e) partido por config (--y-manual distintos) → ROJO", rc == 1 and "posiciones distintas" in out, out)

    t = pieza(tmp, "D", [CART, EV], capas, {"final_txt_1.json": sc("ZUMBIDO +45", 200, 140, 0.0, 3.0)})
    rc, out = gate(t)
    chk("(1f) eventual SIN sidecar → se mide unido como antes, con AVISO (nunca en silencio)", "se mide UNIDO" in out, out)

    # ── (2) capa_vs_persona.franjas ────────────────────────────────────────────────────────────────────────────────────
    import capa_vs_persona as CVP
    d = np.zeros((H, W), bool)
    d[184:330, 130:960] = True
    d[1440:1640, 200:880] = True
    f = CVP.franjas(d, 160)
    chk("(2a) cartel arriba + eventual abajo = 2 cajas", f == [(130, 184, 959, 329), (200, 1440, 879, 1639)], str(f))
    d = np.zeros((H, W), bool)
    d[200:300, 150:900] = True
    d[400:500, 150:900] = True          # 2.º renglón del MISMO cartel (100 px de hueco)
    f = CVP.franjas(d, 160)
    chk("(2b) 2 renglones de un cartel = 1 caja", f == [(150, 200, 899, 499)], str(f))
    d[1000:1004, 500:504] = True        # ruido lejos (16 px)
    d[505:508, 600:604] = True          # mancha chica pegada al cartel
    f = CVP.franjas(d, 160)
    chk("(2c) ruido lejos se descarta, mancha cerca se suma", f == [(150, 200, 899, 507)], str(f))
    d = np.zeros((H, W), bool)
    d[700:704, 500:504] = True
    f = CVP.franjas(d, 160)
    chk("(2d) sin manchas grandes → la caja de todo (como antes)", f == [(500, 700, 503, 703)], str(f))
    d = np.zeros((H, W), bool)
    d[184:330, 130:960] = True
    d[640:900, 300:700] = True          # una capa SOBRE la cabeza (y 600-1190) sigue siendo su propia caja → choca
    hb = (180, 600, 870, 1190)
    hol = min(max(cb[1] - hb[3], hb[1] - cb[3], cb[0] - hb[2], hb[0] - cb[2]) for cb in CVP.franjas(d, 160))
    chk("(2e) una capa sobre la cabeza sigue chocando por franja", hol < 30, str(hol))

    # ── (3) cierre_pieza: declaraciones ────────────────────────────────────────────────────────────────────────────────
    import cierre_pieza as CP
    t = tmp / "E"
    (t / "ad1" / "edit").mkdir(parents=True, exist_ok=True)
    wj(t / "_edicion.json", {"ad1": {"_cierre_capa_vs_persona_cartel": "falso positivo obvio: une cartel + eventual"},
                             "ad2": {"_cierre_capa_vs_persona_cartel": "pendiente de mirar"},
                             "ad3": {"_cierre_cartel_hook_una_altura": "falso positivo obvio"}})
    for a_ in ("ad2", "ad3"):
        (t / a_ / "edit").mkdir(parents=True, exist_ok=True)
    chk("(3a) `_cierre_capa_vs_persona_cartel` con «falso positivo» declara",
        bool(CP.buscar_declarado(t, "ad1", "ad1", "capa_vs_persona(cartel)")))
    chk("(3b) la clave sin disparador no declara", CP.buscar_declarado(t, "ad2", "ad2", "capa_vs_persona(cartel)") is None)
    chk("(3c) la clave NO declara un NO declarable", CP.buscar_declarado(t, "ad3", "ad3", "cartel_hook_una_altura") is None)
    chk("(3d) la clave de ad1 no declara `capa_vs_persona(inserts)`",
        CP.buscar_declarado(t, "ad1", "ad1", "capa_vs_persona(inserts)") is None)
    L = "!!  0.50s capa y 184-1638 x 131-961 · cabeza+cuello y 618.1 x 182-874 · holgura -743px"
    wj(t / "ad2" / "edit" / "rojos_entrega.json",
       {"capa_vs_persona(cartel)": {"lineas": [L], "nota": "coordinador 30-10: falso positivo obvio"}})
    r = CP.evaluar(t, "ad2", "ad2", "capa_vs_persona(cartel)", 1, L + "\n   ROJO — 1 cuadro(s)", None)
    chk("(3e) rojos_entrega.json acepta un DECLARABLE con las líneas exactas", r.estado == "ACEPTADO", r.estado + " " + r.resumen)
    r = CP.evaluar(t, "ad2", "ad2", "capa_vs_persona(cartel)", 1,
                   L + "\n!!  0.75s capa y 184-1638 x 131-961 · cabeza+cuello y 620.0 x 182-874 · holgura -700px", None)
    chk("(3f) … una línea nueva sigue ROJO", r.estado == "ROJO", r.estado)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(S): ' + ', '.join(fallas)}")
sys.exit(1 if fallas else 0)
