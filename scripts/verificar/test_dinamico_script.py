# -*- coding: utf-8 -*-
"""test_dinamico_script.py — (XCEPTION 17-11, P13 DINÁMICO-SCRIPT) texto dinámico corrido de 2 renglones: el 1 transcribe en la A
del video, el 2 en SCRIPT del banco ×2,2 con entrada `blur` (entradas.json), SIN caja, SÓLO donde se pide.

    python -P scripts/verificar/test_dinamico_script.py      (rc 0 = todo verde)

Pedido: `_edicion.json[adN].dinamico_script: [{"r2": "<texto>", "por": "<palabras habladas>[#n]"}]` →
`scripts/componer/textos_renglones.py <T> <adN> --script [--aplicar]` (la herramienta de texto dinámico corrido que YA existe:
se extiende, no hay herramienta nueva) + `texto_pantalla.py --estilo renglon --fuente-script <ttf>` (la A del video ya no pisa
el script del renglón 2).

Antes (falla): `--script` no existe → textos_renglones sale con «no hay "textos"» y texto_pantalla no conoce `--fuente-script`.
Chequea con una tanda SINTÉTICA en %TEMP% (timeline + job + master.ass + spine.wav con silencios + caras medidas):
  · el ancla se resuelve por palabras HABLADAS; «#n» elige entre repetidas; no está / repetida sin n → ERROR con candidatos
  · r1 automático = palabras justo antes del ancla, frena en puntuación · minipausa real · r1_max_palabras
  · r1 explícito que no es lo que se dice → ERROR con lo que se dice
  · r2: `--entrada blur` SIN `--entrada-cuadros` (cuadros de la tabla), script del banco, ascendente ×ratio del r1;
    r1 ≥ el sub (PISO = SUB); r2 que no entra en el ancho → achicado con AVISO o ROJO bajo ratio_min
  · tantos r2 como pedidos (sin densidad/cadencia/cuota); sin cara medida ni video → ROJO
  · --aplicar FUNDE: conserva el cartel que ya estaba y las ventanas de ocultar_sub ajenas; correrlo dos veces = mismo archivo
  · texto_pantalla: `--fuente-script` dibuja el renglón con el script aunque haya A (sidecar `fuente_script`, ascendente real)
Golden: modo `textos` (sin `--script`, con o sin la clave `dinamico_script`) = byte a byte la salida de
`scripts/componer/_viejos/textos_renglones.antes-xc-1711.py` (stdout + _edicion.json + job.json).

Forma copiada de test_zonas.py (chk/FALLAS) + test_fuentes_banco.py (tanda sintética en tempfile, subprocess real)."""
import json
import math
import random
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
TR = REPO / "scripts" / "componer" / "textos_renglones.py"
TR_VIEJO = REPO / "scripts" / "componer" / "_viejos" / "textos_renglones.antes-xc-1711.py"
TP = REPO / "texto_pantalla.py"
DEC = REPO / "scripts" / "comun" / "decisiones" / "dinamico_script.json"
A_TTF = "fonts/EventualA/32-hanken_grotesk.ttf"
FPS = 30
FALLAS = []


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + ("" if ok else f"  ({str(info)[-900:]})"))
    if not ok:
        FALLAS.append(nombre)


# ── tanda sintética ────────────────────────────────────────────────────────────────────────────────────────────────────────
PALABRAS = [("Dejé", 0.00, 0.50), ("de", 0.56, 0.62), ("pelearme", 0.64, 1.00), ("con", 1.04, 1.16), ("el", 1.18, 1.30),
            ("pitido", 1.34, 1.70), ("y", 1.70, 1.90), ("ahí", 1.94, 2.04), ("bajó.", 2.06, 2.43),
            ("Cuanto", 2.56, 2.88), ("más", 2.90, 3.02), ("lo", 3.04, 3.20), ("peleaba", 3.30, 3.60), ("de", 3.62, 3.82),
            ("noche,", 3.84, 4.22), ("más", 4.39, 4.60), ("fuerte", 4.63, 4.89), ("lo", 4.89, 5.10), ("escuchaba", 5.11, 5.45),
            ("al", 5.47, 5.60), ("otro", 5.61, 5.80), ("día.", 5.81, 6.00),
            ("Es", 6.17, 6.35), ("un", 6.35, 6.55), ("círculo", 6.55, 6.87), ("que", 6.87, 7.01), ("se", 7.01, 7.23),
            ("repite.", 7.23, 7.62)]
SILENCIOS = [(2.43, 2.56), (3.20, 3.30), (4.22, 4.39), (6.00, 6.17), (7.62, 8.00)]   # el resto suena (huecos < 50 ms no son pausa)
OUT_END = 8.0
CARTEL_HOOK = {"texto": "Pitido en el oído", "opts": "--estilo sombra --sombra nube --lado arriba --desde 0 --hasta 0.5"}
ASS = """[Script Info]
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat ExtraBold,134,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,2,40,40,470,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:08.00,Sub,,0,0,0,,pitido
"""


def armar(raiz, pieza_extra, caras=True):
    """<raiz>/TX/_edicion.json (ad1) + ad1/edit/{timeline,job,master.ass,spine.wav,caras}. Devuelve la tanda."""
    t = raiz / "TX"
    if t.exists():
        shutil.rmtree(t)
    e = t / "ad1" / "edit"
    e.mkdir(parents=True)
    pieza = {"eventual_a": A_TTF, "cartel": [CARTEL_HOOK]}
    pieza.update(pieza_extra)
    # formateado a mano como los _edicion.json reales (2 espacios, una clave por renglón)
    cuerpo = ",\n".join(f'    {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in pieza.items())
    (t / "_edicion.json").write_text('{\n  "ad1": {\n' + cuerpo + "\n  }\n}\n", encoding="utf-8")
    (e / "timeline.json").write_text(json.dumps({"out_end": OUT_END, "words": [
        {"take": 0, "text": w, "s": s, "e": f} for w, s, f in PALABRAS]}, ensure_ascii=False), encoding="utf-8")
    (e / "job.json").write_text(json.dumps({"type": "aroll", "sub": 134, "mv": 470, "ocultar_sub": [[0.0, 0.5]]}, indent=1) + "\n",
                                encoding="utf-8")
    (e / "master.ass").write_text(ASS, encoding="utf-8")
    sr = 16000
    rnd = random.Random(7)
    with wave.open(str(e / "spine.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        fr = bytearray()
        for k in range(int(OUT_END * sr)):
            tt = k / sr
            calla = any(a <= tt < b for a, b in SILENCIOS)
            v = rnd.uniform(-1, 1) * (0.00003 if calla else 0.3)
            fr += struct.pack("<h", int(v * 32767))
        w.writeframes(bytes(fr))
    if caras:
        n = int(OUT_END / 0.5) + 1
        (e / "_rasgos_cara.json").write_text(json.dumps({"paso_s": 0.5, "rasgos": [
            {"ojos": [380, 420, 700, 480], "boca": [470, 620, 610, 680]} for _ in range(n)]}), encoding="utf-8")
        (e / "_cabeza_cuello.json").write_text(json.dumps({"paso_s": 0.5, "cajas": [
            [[300, 250, 780, 1180]] for _ in range(n)]}), encoding="utf-8")
    return t


def correr(script, args, viejo=False):
    """(rc, salida) de textos_renglones (viejo = el respaldo, corrido con __file__ = el real: misma raíz del repo)."""
    if viejo:
        cmd = [sys.executable, "-P", "-X", "utf8", "-c",
               "import sys; p, f = sys.argv[1], sys.argv[2]; sys.argv = [f] + sys.argv[3:]; "
               "g = {'__name__': '__main__', '__file__': f}; "
               "exec(compile(open(p, encoding='utf-8').read(), f, 'exec'), g)", str(TR_VIEJO), str(TR), *args]
    else:
        cmd = [sys.executable, "-P", "-X", "utf8", str(script), *args]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(REPO))
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def carteles(t):
    return json.loads((t / "_edicion.json").read_text(encoding="utf-8"))["ad1"].get("cartel")


def opt(o, k):
    m = re.search(r"(?:^| )%s (\S+)" % re.escape(k), o)
    return m.group(1) if m else None


def asc(ttf, fs):
    from PIL import ImageFont
    return -ImageFont.truetype(str(REPO / ttf) if not Path(ttf).is_absolute() else ttf, 200).getbbox("lhk", anchor="ls")[1] / 200 * fs


T = Path(tempfile.mkdtemp(prefix="test_dinscript_"))
try:
    D = json.loads(DEC.read_text(encoding="utf-8")) if DEC.exists() else {}
    chk("decisión scripts/comun/decisiones/dinamico_script.json existe", bool(D), DEC)
    RATIO, RMIN = float(D.get("ratio", 2.2)), float(D.get("ratio_min", 1.5))
    S_TTF = (D.get("fuentes") or {}).get(D.get("fuente"), "fonts/Allura/Allura-Regular.ttf")
    chk("decisión SIN densidad/cadencia/cuota", not any(re.search(r"densid|cadenc|cuota|pct_bloq|cada_|frecuen", k, re.I)
                                                      for k in D), list(D))
    chk("el script del banco NO es EventualA", "EventualA" not in S_TTF and (REPO / S_TTF).exists(), S_TTF)

    # 1) pedido normal: 3 anclas → tabla + --aplicar
    PED = [{"r2": "pitido", "por": "pitido"}, {"r2": "noche", "por": "noche"}, {"r2": "círculo", "por": "círculo"}]
    t = armar(T, {"dinamico_script": PED})
    rc, o = correr(TR, [str(t), "ad1", "--script"])
    chk("--script sin --aplicar: rc 0 (antes: «no hay textos»)", rc == 0 and "no hay" not in o, o)
    chk("--script sin --aplicar no escribe", carteles(t) == [CARTEL_HOOK], carteles(t))
    rc, o = correr(TR, [str(t), "ad1", "--script", "--aplicar"])
    chk("--script --aplicar: rc 0", rc == 0, o)
    cs = carteles(t) or []
    nuevos = [c for c in cs if c.get("_por") == "dinamico_script"]
    r2s = [c for c in nuevos if "--fuente-script" in c["opts"]]
    r1s = [c for c in nuevos if "--fuente-script" not in c["opts"]]
    chk("conserva el cartel que ya estaba (primero, intacto)", cs[:1] == [CARTEL_HOOK], cs[:1])
    chk("tantos r2 como pedidos (3), ni uno más", len(r2s) == len(PED), [c["texto"] for c in r2s])
    chk("r2 = los textos pedidos, en orden", [c["texto"] for c in r2s] == ["pitido", "noche", "círculo"], [c["texto"] for c in r2s])
    chk("r1 auto: «pelearme con el» (tope r1_max_palabras=3) · «peleaba de» (frena en la minipausa) · «es un» (frena en «día.»)",
        [c["texto"] for c in r1s] == ["pelearme con el", "peleaba de", "es un"], [c["texto"] for c in r1s])
    ok_blur = bool(r2s) and all(opt(c["opts"], "--entrada") == "blur" and "--entrada-cuadros" not in c["opts"] for c in r2s)
    chk("r2 entra con `blur` de entradas.json (sin --entrada-cuadros: cuadros de la tabla)", ok_blur, [c["opts"] for c in r2s])
    chk("r1 entra con corte seco", bool(r1s) and all(opt(c["opts"], "--entrada") == "corte" for c in r1s), [c["opts"] for c in r1s])
    chk("r2 en el script del banco", bool(r2s) and all(Path(opt(c["opts"], "--fuente-script")).name == Path(S_TTF).name for c in r2s),
        [opt(c["opts"], "--fuente-script") for c in r2s])
    chk("r1 en la A del video", bool(r1s) and all(Path(opt(c["opts"], "--fuente")).name == Path(A_TTF).name for c in r1s),
        [opt(c["opts"], "--fuente") for c in r1s])
    chk("estilo renglon, sin caja", bool(nuevos) and all(opt(c["opts"], "--estilo") == "renglon" for c in nuevos), [c["opts"] for c in nuevos])
    # tiempos: r2 en el ataque de su palabra −2 cuadros; r1 en el de su 1.ª palabra −2
    d2 = [round(float(opt(c["opts"], "--desde")) * FPS) for c in r2s]
    d1 = [round(float(opt(c["opts"], "--desde")) * FPS) for c in r1s]
    chk("r2 entra en el ataque −2 cuadros (pitido 38 · noche 113 · círculo 194: 6,55·30 = 196,5 → round 196)", d2 == [38, 113, 194], d2)
    chk("r1 entra en el ataque −2 cuadros (pelearme 17 · peleaba 97 · es 183)", d1 == [17, 97, 183], d1)
    # tamaño: r1 = piso del sub · r2 = ratio × r1 (ascendente «lhk»)
    import importlib
    sys.path.insert(0, str(REPO / "scripts" / "comun"))
    TE = importlib.import_module("texto_estandar")
    piso = TE.sub_tinta_px(t / "ad1" / "edit" / "master.ass")
    rat = []
    for c1, c2 in zip(r1s, r2s):
        a1 = asc(A_TTF, float(opt(c1["opts"], "--fs-px")))
        a2 = asc(S_TTF, float(opt(c2["opts"], "--fs-px")))
        rat.append((round(a1, 1), round(a2 / a1, 3)))
    chk(f"r1 ≥ el sub (PISO = SUB, {piso:.1f} px)", bool(rat) and all(a >= piso - 1.5 for a, _ in rat), rat)
    chk(f"r2 = ×{RATIO} el r1 (tinta del ascendente)", bool(rat) and all(abs(r - RATIO) <= 0.02 for _, r in rat), rat)
    y1 = [float(opt(c["opts"], "--base-y")) for c in r1s]
    y2 = [float(opt(c["opts"], "--base-y")) for c in r2s]
    chk("r2 debajo del r1", bool(y1) and all(b > a for a, b in zip(y1, y2)), (y1, y2))
    chk("el bloque no pisa cabeza+cuello (y ≤ 1180 + holgura)", bool(nuevos) and all(float(opt(c["opts"], "--y")) >= 1180 + 30 for c in nuevos),
        [opt(c["opts"], "--y") for c in nuevos])
    job = json.loads((t / "ad1" / "edit" / "job.json").read_text(encoding="utf-8"))
    oc = job.get("ocultar_sub") or []
    chk("ocultar_sub conserva la ventana ajena [0, 0.5] y suma una por bloque", oc[:1] == [[0.0, 0.5]] and len(oc) == 4, oc)
    chk("AVISO de palabras habladas que quedan sin transcribir", "sin transcribir" in o, o[-600:])
    ed1, jb1 = (t / "_edicion.json").read_bytes(), (t / "ad1" / "edit" / "job.json").read_bytes()
    rc, o2 = correr(TR, [str(t), "ad1", "--script", "--aplicar"])
    chk("idempotente: 2.ª pasada = mismos _edicion.json y job.json",
        rc == 0 and (t / "_edicion.json").read_bytes() == ed1 and (t / "ad1" / "edit" / "job.json").read_bytes() == jb1, o2[-400:])

    # 2) anclas: repetida sin n · #n · no está · r1 explícito
    t = armar(T, {"dinamico_script": [{"r2": "más", "por": "más"}]})
    rc, o = correr(TR, [str(t), "ad1", "--script"])
    chk("ancla repetida sin n → ERROR con los candidatos #1/#2", rc != 0 and "2 veces" in o and "#1" in o and "#2" in o, o[-500:])
    t = armar(T, {"dinamico_script": [{"r2": "más fuerte", "por": "más#2"}]})
    rc, o = correr(TR, [str(t), "ad1", "--script", "--aplicar"])
    r2 = [c for c in (carteles(t) or []) if "--fuente-script" in c.get("opts", "")]
    chk("«más#2» = la 2.ª (4,39 s → cuadro 130)", rc == 0 and r2 and round(float(opt(r2[0]["opts"], "--desde")) * FPS) == 130, o[-500:])
    t = armar(T, {"dinamico_script": [{"r2": "zumbido", "por": "zumbido"}]})
    rc, o = correr(TR, [str(t), "ad1", "--script"])
    chk("ancla que no se dice → ERROR con «Parecidas»", rc != 0 and "no está en timeline.json" in o and "Parecidas" in o, o[-500:])
    t = armar(T, {"dinamico_script": [{"r2": "pitido", "por": "pitido", "r1": "con el"}]})
    rc, o = correr(TR, [str(t), "ad1", "--script", "--aplicar"])
    r1 = [c for c in (carteles(t) or []) if c.get("_por") == "dinamico_script" and "--fuente-script" not in c["opts"]]
    chk("r1 explícito = lo que se dice → entra en su 1.ª palabra («con» → 29)",
        rc == 0 and r1 and r1[0]["texto"] == "con el" and round(float(opt(r1[0]["opts"], "--desde")) * FPS) == 29, o[-500:])
    t = armar(T, {"dinamico_script": [{"r2": "pitido", "por": "pitido", "r1": "con la"}]})
    rc, o = correr(TR, [str(t), "ad1", "--script"])
    chk("r1 explícito que NO se dice → ERROR con lo que se dice", rc != 0 and "con el" in o, o[-500:])

    # 3) ancho: r2 largo se achica con AVISO; muy largo = ROJO
    t = armar(T, {"dinamico_script": [{"r2": "pitido eterno", "por": "pitido"}]})
    rc, o = correr(TR, [str(t), "ad1", "--script", "--aplicar"])
    cs = [c for c in (carteles(t) or []) if c.get("_por") == "dinamico_script"]
    c1 = [c for c in cs if "--fuente-script" not in c["opts"]]
    c2 = [c for c in cs if "--fuente-script" in c["opts"]]
    r_ = (asc(S_TTF, float(opt(c2[0]["opts"], "--fs-px"))) / asc(A_TTF, float(opt(c1[0]["opts"], "--fs-px")))) if c1 and c2 else 0
    chk(f"r2 que no entra a ×{RATIO} → achicado (AVISO), ≥ ratio_min", rc == 0 and "achicado" in o and RMIN <= r_ < RATIO - 0.05,
        (round(r_, 3), o[-500:]))
    t = armar(T, {"dinamico_script": [{"r2": "pitido que no se va nunca jamás", "por": "pitido"}]})
    rc, o = correr(TR, [str(t), "ad1", "--script"])
    chk("r2 que ni achicado entra (< ratio_min) → ROJO", rc != 0 and "ROJO" in o, o[-500:])

    # 4) sin cara medida ni video para medirla → ROJO (nunca tapar la cara a ciegas)
    t = armar(T, {"dinamico_script": [{"r2": "pitido", "por": "pitido"}]}, caras=False)
    rc, o = correr(TR, [str(t), "ad1", "--script"])
    chk("sin _rasgos_cara/_cabeza_cuello ni av_nosubs → ROJO", rc != 0 and "cara" in o.lower(), o[-400:])

    # 5) texto_pantalla --fuente-script: el script gana a la A (PNG + sidecar, sin video)
    out = T / "r2.png"
    r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(TP), "pitido", "--estilo", "renglon", "--eventual-a", A_TTF,
                        "--fuente-script", S_TTF, "--fs-px", "200", "--base-y", "1500", "--desde", "1", "--hasta", "2",
                        "--entrada", "blur", "--out", str(out)], capture_output=True, text=True, encoding="utf-8", cwd=str(REPO))
    sc = json.loads(out.with_suffix(".json").read_text(encoding="utf-8")) if out.with_suffix(".json").exists() else {}
    chk("texto_pantalla --fuente-script: rc 0 + sidecar con fuente_script", r.returncode == 0 and
        sc.get("fuente_script") == Path(S_TTF).name, (r.returncode, (r.stdout + r.stderr)[-500:], sc))
    chk("texto_pantalla --fuente-script: ascendente del SCRIPT (no de la A)",
        abs(float(sc.get("asc_px", 0)) - asc(S_TTF, 200)) < 1.0, (sc.get("asc_px"), asc(S_TTF, 200), asc(A_TTF, 200)))
    out_a = T / "r1.png"
    r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(TP), "pitido", "--estilo", "renglon", "--eventual-a", A_TTF,
                        "--fs-px", "200", "--base-y", "1500", "--desde", "1", "--hasta", "2", "--out", str(out_a)],
                       capture_output=True, text=True, encoding="utf-8", cwd=str(REPO))
    sa = json.loads(out_a.with_suffix(".json").read_text(encoding="utf-8")) if out_a.with_suffix(".json").exists() else {}
    chk("texto_pantalla sin el flag = como antes (la A, sin fuente_script)",
        r.returncode == 0 and "fuente_script" not in sa and abs(float(sa.get("asc_px", 0)) - asc(A_TTF, 200)) < 1.0, sa)
    r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(TP), "pitido", "--estilo", "sombra", "--fuente-script", S_TTF,
                        "--out", str(T / "x.png")], capture_output=True, text=True, encoding="utf-8", cwd=str(REPO))
    chk("--fuente-script fuera de --estilo renglon → ROJO", r.returncode != 0 and "ROJO" in (r.stdout + r.stderr), (r.stdout + r.stderr)[-300:])

    # 6) GOLDEN: modo textos (sin --script) byte a byte = el respaldo, con y sin la clave dinamico_script
    TEXTOS = [{"r1": "con el", "r2": "PITIDO", "p1": "con", "p2": "pitido"}, {"r2": "CÍRCULO", "p2": "círculo"}]
    for nom, extra in (("sin la clave", {"textos": TEXTOS}), ("con la clave dinamico_script", {"textos": TEXTOS, "dinamico_script": PED})):
        for args in (["--aplicar"], []):
            res = []
            for viejo in (True, False):
                t = armar(T, extra)
                rc, o = correr(TR, [str(t), "ad1", *args], viejo=viejo)
                res.append((rc, o, (t / "_edicion.json").read_bytes(), (t / "ad1" / "edit" / "job.json").read_bytes()))
            chk(f"GOLDEN modo textos {nom} {' '.join(args) or '(tabla)'}: rc + stdout + _edicion.json + job.json = respaldo",
                res[0] == res[1] and res[0][0] == 0, (res[0][1][-300:], res[1][1][-300:]))
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'VERDE' if not FALLAS else 'ROJO'}: {len(FALLAS)} falla(s)" + ("" if not FALLAS else " → " + " · ".join(FALLAS)))
sys.exit(1 if FALLAS else 0)
