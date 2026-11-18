# -*- coding: utf-8 -*-
"""test_contador_rodar.py — XCEPTION 17-11 tarde, P8 CONTADOR v2: Leandro vio la MUESTRA P8 y pidió «que el contador tenga
animación en los números 30-60-90» + regla 17-11 «los recursos de énfasis van con lo que se DICE, no por reloj»
(`reglas/TRANSICIONES-RITMO-SONIDO.md` § ZOOM = LO QUE SE DICE). `contador_placa.py --valores` ahora RUEDA entre valores
(cuenta 30→31→…→60 con ease-out y termina en la llegada; asienta con el pop corto «asienta» de entradas.json), el 1.er valor
entra con una entrada de texto de entradas.json (`--entrada-numero`, default asienta) y cada valor LLEGA en el ataque de la
palabra que lo dice (`--en-palabras` contra `edit/timeline.json`, + `prefijo_s`).
Forma copiada de `test_contador_generico.py` (render real en tmp, cuadros decodificados, GOLDEN con la copia `_viejos/` que
corre con el mismo `__file__`).

Uso: python -P scripts/verificar/test_contador_rodar.py   (exit 0 = pasa; ~1 min)

Casos: (0) ANTES: la v1 (`_viejos/contador_placa.antes-xc-1711-v2.py`) NO acepta --animar-valores ni --en-palabras ·
(1) GOLDEN: `$ N` byte-igual a la copia pre-P8 y `--animar-valores seco` byte-igual a la v1 (mp4/.mov, framemd5, tira PNG,
sidecar salvo fecha, stdout) · (2) rodar por cadencia: el número que se LEE en cada cuadro (OCR por render de referencia
30…90, normalizado por escala) está quieto antes, CUENTA en los cuadros de transición (intermedios, sin bajar, ≥ 6 distintos)
y llega EXACTO en el cuadro de la llegada; entrada y pop de llegada agrandan y vuelven a reposo; avisa «sólo pruebas» ·
(3) --en-palabras: nada antes de la 1.ª palabra, cada valor llega en el cuadro del ataque de su palabra (+ prefijo_s), sin
aviso; también con cifras («30,60,90») · (4) errores: palabra que no se dice, cantidad distinta, palabra fuera de los
tramos, --en-palabras sin --edit, --animar-valores sin --valores → error y no escribe."""
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "componer" / "contador_placa.py"
VIEJO_P8 = REPO / "scripts" / "componer" / "_viejos" / "contador_placa.antes-xc-1711.py"      # antes de P8 (golden $ N)
VIEJO_V1 = REPO / "scripts" / "componer" / "_viejos" / "contador_placa.antes-xc-1711-v2.py"   # P8 v1 (golden seco)
NOW = 0x08000000 if sys.platform == "win32" else 0
CORRER_VIEJO = ("import sys; v, real = sys.argv[1], sys.argv[2]; sys.argv = [real] + sys.argv[3:]; "
                "g = {'__name__': '__main__', '__file__': real}; "
                "exec(compile(open(v, encoding='utf-8').read(), real, 'exec'), g)")
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def correr(*args, viejo=None):
    cmd = ([sys.executable, "-P", "-c", CORRER_VIEJO, str(viejo), str(SCRIPT)] if viejo
           else [sys.executable, "-P", str(SCRIPT)]) + [str(x) for x in args]
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NOW)


def cuadros(vid):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(vid), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, creationflags=NOW)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, 1920, 1080, 3)


def framemd5(vid):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(vid), "-f", "framemd5", "-"], capture_output=True, text=True,
                       creationflags=NOW)
    return [ln for ln in r.stdout.splitlines() if not ln.startswith("#")]


def side(vid):
    p = Path(str(vid) + ".json")
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def huella(fr):
    """(máscara de la cifra recortada a su caja y llevada a 100x140 = independiente de la escala, alto de la caja) o None."""
    m = fr[..., 0] > 128
    ys, xs = np.nonzero(m)
    if len(xs) < 50:
        return None
    c = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32)
    return cv2.resize(c, (100, 140), interpolation=cv2.INTER_AREA), int(ys.max() - ys.min() + 1)


def lector(refs):
    def leer(fr):
        h = huella(fr)
        if h is None:
            return None, None
        d = {v: float(np.abs(h[0] - r).mean()) for v, r in refs.items()}
        v = min(d, key=d.get)
        return (v if d[v] < 0.08 else "?"), h[1]
    return leer


tmp = Path(tempfile.mkdtemp(prefix="test_contador_rodar_"))
try:
    # ── (0) ANTES: la v1 no conoce --animar-valores / --en-palabras ──
    r1 = correr("--out", tmp / "v0" / "x-contador.mp4", "--tramos", "0@1.0", "--valores", "30,60", "--animar-valores", "rodar",
                viejo=VIEJO_V1)
    r2 = correr("--out", tmp / "v0" / "x-contador.mp4", "--tramos", "0@1.0", "--valores", "30,60", "--en-palabras",
                "treinta,sesenta", "--edit", tmp, viejo=VIEJO_V1)
    chk("(0) ANTES: la v1 NO acepta --animar-valores ni --en-palabras (argparse)",
        r1.returncode != 0 and r2.returncode != 0 and not (tmp / "v0").exists(), (r1.stderr + r2.stderr)[-300:])

    # ── (1) GOLDEN ──
    GOLD = [("$ N contra la copia pre-P8", VIEJO_P8, ".mp4",
             ["--tramos", "0@0.5,0.5@1.1", "--pregunta", "0.8", "--cola", "0.1", "--tira", "{d}/t.png"], []),
            ("--animar-valores seco = la v1 (insignia + anillo + tira)", VIEJO_V1, ".mp4",
             ["--valores", "87,214,431", "--cadencia", "0.5", "--tramos", "0@1.2,1.2@2.0", "--insignia", "PACK 3x2", "--anillo",
              "--tira", "{d}/t.png"], ["--animar-valores", "seco"]),
            ("--animar-valores seco --alfa = la v1 (.mov)", VIEJO_V1, ".mov",
             ["--valores", "30,60,90", "--cadencia", "0.25", "--tramos", "0@1.0", "--cola", "0", "--anillo", "--insignia",
              "PACK 3x2", "--alfa", "--x", "300", "--ancho", "0.4", "--y", "600"], ["--animar-valores", "seco"])]
    for nom, viejo, ext, args, nuevos in GOLD:
        res = {}
        for cual in ("viejo", "nuevo"):
            d = tmp / "g" / nom[:4].strip("-$ ") / cual
            r = correr("--out", d / f"x-contador{ext}", *[x.replace("{d}", str(d)) for x in args],
                       *([] if cual == "viejo" else nuevos), viejo=(viejo if cual == "viejo" else None))
            vids = sorted(d.glob(f"*{ext}"))
            res[cual] = {"rc": r.returncode, "stdout": r.stdout.replace(str(d), "<d>"),
                         "bytes": {m.name: m.read_bytes() for m in vids}, "fmd5": {m.name: framemd5(m) for m in vids},
                         "png": {str(p.relative_to(d)): p.read_bytes() for p in sorted(d.rglob("*.png"))},
                         "side": {m.name: {k: v for k, v in side(m).items() if k != "fecha"} for m in vids}}
        v, n = res["viejo"], res["nuevo"]
        chk(f"(1) GOLDEN {nom}: rc {v['rc']}/{n['rc']} · {len(v['bytes'])} videos · bytes + framemd5 + PNG + sidecar + stdout iguales",
            v["rc"] == n["rc"] == 0 and len(v["bytes"]) >= 1 and all(v[k] == n[k] for k in ("bytes", "fmd5", "png", "side", "stdout")),
            [k for k in ("rc", "bytes", "fmd5", "png", "side", "stdout") if v[k] != n[k]])

    # referencia para LEER el número: 30, 31, … 90, uno por cuadro (seco), misma fuente/tamaño
    COM = ["--cola", "0", "--y", "700", "--ancho", "0.5"]
    dref = tmp / "ref"
    correr("--out", dref / "r-contador.mp4", "--valores", ",".join(str(x) for x in range(30, 91)), "--animar-valores", "seco",
           "--cadencia", "0.0333333333", "--tramos", "0@2.04", *COM)
    R = cuadros(dref / "r-contador-k1.mp4")
    refs = {30 + j: huella(R[j])[0] for j in range(61)}
    leer = lector(refs)
    chk("(2) la referencia 30…90 se lee a sí misma (61 cuadros)", [leer(R[j])[0] for j in range(61)] == list(range(30, 91)))

    # ── (2) rodar por cadencia (sólo prueba): quieto → CUENTA → llega exacto; entrada y pop de entradas.json ──
    d = tmp / "rod"
    r = correr("--out", d / "x-contador.mp4", "--valores", "30,60,90", "--cadencia", "1.0", "--tramos", "0@2.2", *COM)
    mp4 = d / "x-contador-k1.mp4"
    chk("(2) rodar renderiza (default con --valores) y AVISA «sólo pruebas» por stderr",
        r.returncode == 0 and mp4.exists() and "SÓLO PARA PRUEBAS" in r.stderr and "SÓLO PARA PRUEBAS" not in r.stdout,
        (r.stdout + r.stderr)[-300:])
    if mp4.exists():
        F = cuadros(mp4)
        L = [leer(fr) for fr in F]
        val, alto = [x[0] for x in L], [x[1] for x in L]
        s = side(mp4).get("animar") or {}
        chk("(2) sidecar: rodar · entra asienta · pop «asienta» de entradas.json · llegadas en los cuadros 0, 30, 60",
            s.get("modo") == "rodar" and s.get("entrada_numero") == "asienta" and (s.get("pop_llegada") or {}).get("curva") == "asienta"
            and s.get("llegadas_cuadro_mp4") == [0, 30, 60], str(s)[:300])
        rod = s.get("rodar_s") or [0, 0.42, 0.42]
        f_ini = math.ceil((1.0 - rod[1]) * 30 - 1e-6)                    # 1.er cuadro que cuenta (18)
        tr = val[f_ini:30]
        chk(f"(2) quieto en 30 antes de rodar (cuadros 14…{f_ini - 1})", all(x == 30 for x in val[14:f_ini]), str(val[10:f_ini]))
        chk(f"(2) CUENTA en los cuadros de transición {f_ini}…29: intermedios 31…59, nunca baja, ≥ 6 distintos",
            all(isinstance(x, int) and 30 < x < 60 for x in tr) and tr == sorted(tr) and len(set(tr)) >= 6, str(tr))
        chk("(2) llega EXACTO: cuadro 29 < 60, cuadro 30 = 60 · cuadro 59 < 90, cuadro 60 = 90",
            isinstance(val[29], int) and val[29] < 60 and val[30] == 60 and isinstance(val[59], int) and val[59] < 90
            and val[60] == 90, str(val[28:32] + val[58:62]))
        quieto = alto[45]
        chk("(2) la entrada (asienta) y el pop de llegada agrandan (> 1,10) y a los 13 / 6 cuadros vuelven a reposo (±2 %)",
            alto[0] > 1.10 * quieto and alto[30] > 1.10 * quieto and abs(alto[13] - quieto) <= 0.02 * quieto
            and abs(alto[36] - quieto) <= 0.02 * quieto and abs(alto[25] - quieto) <= 0.02 * quieto,
            f"{alto[0]} {alto[13]} {alto[25]} {alto[30]} {alto[36]} quieto {quieto}")

    # ── (3) --en-palabras: cada valor llega en el ataque de la palabra que lo dice (timeline.json + prefijo_s) ──
    PAL = [("Con", 0.00, 0.20), ("uno", 0.22, 0.32), ("treinta", 0.35, 0.70), ("días,", 0.70, 0.95), ("con", 0.98, 1.05),
           ("dos", 1.05, 1.10), ("sesenta,", 1.12, 1.50), ("y", 1.52, 1.60), ("con", 1.62, 1.70), ("tres", 1.70, 1.85),
           ("noventa.", 1.87, 2.05)]
    for nom, textos, dice in (("pal", None, "treinta,sesenta,noventa"), ("cif", {2: "30", 6: "60,", 10: "90."}, "30,60,90")):
        e = tmp / nom / "edit"
        e.mkdir(parents=True)
        ws = [{"take": 0, "text": (textos or {}).get(i, t), "s": s0, "e": e0} for i, (t, s0, e0) in enumerate(PAL)]
        (e / "timeline.json").write_text(json.dumps({"words": ws, "prefijo_s": 0.1, "takes": []}), encoding="utf-8")
        d = tmp / nom / "out"
        r = correr("--out", d / "x-contador.mp4", "--valores", "30,60,90", "--en-palabras", dice, "--edit", e,
                   "--tramos", "0@2.2", *COM)
        mp4 = d / "x-contador-k1.mp4"
        s = side(mp4).get("animar") or {}
        llega = [w.get("ataque_s") for w in s.get("por") or [] if isinstance(w, dict)]
        chk(f"(3) --en-palabras «{dice}»: llega en el ataque + prefijo_s (0,45 · 1,22 · 1,97 s = cuadros 14, 37, 60), sin aviso",
            r.returncode == 0 and llega == [0.45, 1.22, 1.97] and s.get("llegadas_cuadro_mp4") == [14, 37, 60]
            and "SÓLO PARA PRUEBAS" not in r.stderr, (str(s)[:200] + r.stderr[-200:]))
        if nom == "pal" and mp4.exists():
            F = cuadros(mp4)
            val = [leer(fr)[0] for fr in F]
            chk("(3) nada en pantalla antes de «treinta» (cuadros 0…13); 30 entra en el 14",
                all(x is None for x in val[:14]) and val[14] == 30, str(val[:16]))
            chk("(3) rueda hacia «sesenta» y llega en el cuadro 37 (36 intermedio) · «noventa» en el 60 (59 intermedio)",
                isinstance(val[36], int) and 30 < val[36] < 60 and val[37] == 60 and isinstance(val[59], int)
                and 60 < val[59] < 90 and val[60] == 90, str(val[30:40] + val[55:62]))

    # ── (4) errores: no escribe nada ──
    e = tmp / "pal" / "edit"
    ERR = [("palabra que no se dice («cien»)", ["--valores", "30,60,100", "--en-palabras", "treinta,sesenta,cien", "--edit", e,
                                              "--tramos", "0@2.2"]),
           ("2 palabras para 3 valores", ["--valores", "30,60,90", "--en-palabras", "treinta,sesenta", "--edit", e, "--tramos", "0@2.2"]),
           ("«noventa» (1,97 s) fuera del tramo 0@1.5", ["--valores", "30,60,90", "--en-palabras", "treinta,sesenta,noventa",
                                                          "--edit", e, "--tramos", "0@1.5"]),
           ("--en-palabras sin --edit", ["--valores", "30,60,90", "--en-palabras", "treinta,sesenta,noventa", "--tramos", "0@2.2"]),
           ("--animar-valores sin --valores", ["--pregunta", "0.5", "--animar-valores", "rodar", "--tramos", "0@1.0"])]
    for i, (nom, args) in enumerate(ERR):
        d = tmp / f"err{i}"
        r = correr("--out", d / "x-contador.mp4", *args)
        chk(f"(4) {nom} → error, no escribe", r.returncode != 0 and not d.exists(), (r.stdout + r.stderr)[-200:])
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(("FALLAN %d test_contador_rodar" % len(fallas)) if fallas else "OK test_contador_rodar")
sys.exit(1 if fallas else 0)
