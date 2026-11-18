"""zoom_tramos.py — zooms PROGRESIVOS (default) y SECOS sobre `edit/av_nosubs.mp4`, ANTES de subs (Leandro 29-09 FOUNDER GON;
progresivo 06-10).

⛔ VOCABULARIO (Leandro 06-10): «zoom» = PROGRESIVO: del encuadre normal a uno más cerrado a la persona, de a poco.
«zoom-out/unzoom» = al revés (cerrado → normal). El punch-in SECO ya no es «zoom»: se pide `"tipo": "seco"`.

    python scripts/componer/zoom_tramos.py <edit/> <zooms.json> [--aplicar]

zooms.json — lista de tramos [t0, t1] (s), sin pisarse, t0<t1:
  {"t0": 3.9, "t1": 5.9, "f": 1.10}                              progresivo in (default): escala 1,00 → f, ease-in-out
  {"t0": 8.0, "t1": 9.5, "f": 1.10, "dir": "out"}                unzoom: f → 1,00
  {"t0": 12, "t1": 13, "f": 1.08, "tipo": "seco"}                punch-in seco (entra y sale de golpe, como antes)
  {"t0": 20, "t1": 22, "f": 1.12, "mantener": true, "t_fin": 30} progresivo in que se queda en f hasta t_fin (default: fin del video)
  opcionales: "cy" (centro vertical del recorte, px 1080x1920; x siempre centrado) · "ancla_y" (default 1300: ese y queda en su
  lugar y la cabeza crece hacia arriba) · "_por" (nota).
  progresivo: f en 1,03-1,20. Al terminar t1 vuelve a 1,00 EN SECO salvo que el tramo siguiente empiece en t1 (out encadenado)
  o `mantener`. Recomendado: in + out encadenados (t0 del out = t1 del in) para no dar golpe al volver.
  Un json viejo SIN `tipo` en ninguna entrada y con mtime < 2026-10-06 se trata como SECO (avisa).
Motor progresivo: filtro `perspective` por cuadro (interpolación cúbica, esquinas flotantes → sin redondeo a pixel entero, sin
temblor). Curva 0,5-0,5·cos(π·p). Audio `-c:a copy`, duración y cuadros iguales al original.
Criterio (/ritmo + CLAUDE.md): sólo sobre TALKING-HEAD a pantalla completa (nunca en split, PIP ni b-roll) · t0 y t1 en
el borde de una palabra (idealmente minipausa) · lejos (≥ 0,5 s) de una luz de corte · ~1 cada 10-15 s de talking-head.
Sin --aplicar escribe `av_nosubs_zoom.mp4`; con --aplicar guarda el original en `av_nosubs_sin_zoom.mp4` (si no existía)
y pisa `av_nosubs.mp4`. Después: borrar `_cabeza_cuello.json`/`_rasgos_cara.json` (la cabeza cambió de tamaño).
ENCUADRE (V7 11-10, editor de retoques): si existe `edit/encuadres.json` [{"t0","t1","escala","x","y"}] (escala 0,5-2,0; x,y =
centro del video en px 1080x1920, default 540/960) el a-roll se ENCUADRA antes del zoom, en el mismo ffmpeg: escala<1 → borde NEGRO,
>1 → recorte. Estático. Sólo sobre a-roll solo (se restan split/PIP/b-roll/cutaway/insert). El zoom se MULTIPLICA sobre el encuadre.
⚠ Un rebuild o una re-composición pisa `av_nosubs.mp4`: los zooms se re-aplican (el json queda en edit/).
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

E = Path(sys.argv[1]); ZP = Path(sys.argv[2]); Z = json.loads(ZP.read_text(encoding="utf-8"))
aplicar = "--aplicar" in sys.argv
if Z and not any("tipo" in z for z in Z) and ZP.stat().st_mtime < time.mktime((2026, 10, 6, 0, 0, 0, 0, 0, -1)):
    print("!! zooms.json viejo (< 06-10) sin `tipo`: era SECO -> se trata como seco (agregá \"tipo\" para cambiarlo)")
    for z in Z: z["tipo"] = "seco"
for k, z in enumerate(Z):
    z.setdefault("tipo", "progresivo")
    if z["tipo"] not in ("progresivo", "seco"): sys.exit(f"!! zoom {k}: tipo {z['tipo']!r} (progresivo|seco)")
    if z.get("dir", "in") not in ("in", "out"): sys.exit(f"!! zoom {k}: dir {z['dir']!r} (in|out)")
    if not z["t0"] < z["t1"]: sys.exit(f"!! zoom {k}: t0 {z['t0']} >= t1 {z['t1']}")
    if z["tipo"] == "progresivo" and not 1.03 <= float(z.get("f", 1.08)) <= 1.20:
        sys.exit(f"!! zoom {k}: f={z.get('f')} fuera de 1,03-1,20 (progresivo)")
Z = sorted(Z, key=lambda z: z["t0"])
for a, b in zip(Z, Z[1:]):
    fin = float(a["t_fin"]) if a.get("mantener") and "t_fin" in a else a["t1"]
    if b["t0"] < fin - 1e-6: sys.exit(f"!! zooms se pisan ({a['t0']}-{fin} / {b['t0']}-{b['t1']})")
# ⛔ Leandro 29-09: «en pantalla dividida NO ZOOMs. los zooms/unzooms sólo cuando es a-roll, sin fondo» → un zoom que
# pise split · PIP · b-roll de fondo · cutaway · insert full se corta (misma cobertura que huecos_broll.py)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "verificar"))
from huecos_broll import cobertura  # noqa: E402
cub = cobertura(E)
malos = [(k, z, a, b, q) for k, z in enumerate(Z) for a, b, q in cub if z["t0"] < b and z["t1"] > a]
if malos:
    sys.exit("!! zoom sobre algo que NO es a-roll solo (sólo a-roll a pantalla completa, sin fondo):\n" + "\n".join(
        f"   zoom {k} {z['t0']:.2f}-{z['t1']:.2f} s pisa {q} {a:.2f}-{b:.2f} s" for k, z, a, b, q in malos))
AV = E / "av_nosubs.mp4"; OUT = E / "av_nosubs_zoom.mp4"
# 29-09 (FOUNDER ad5): re-aplicar sobre un av_nosubs YA zoomeado doblaba el zoom → si existe el respaldo sin zoom, se
# parte SIEMPRE de él (⚠ si después cambiaste la imagen —cutaways, fondo—, borrá el respaldo antes de re-aplicar)
SRC = E / "av_nosubs_sin_zoom.mp4" if (E / "av_nosubs_sin_zoom.mp4").exists() else AV
if SRC != AV: print(f"   partiendo de {SRC.name} (respaldo sin zoom)")
W, H, FPS = 1080, 1920, 30


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout.strip())


def y_expr(z, s):  # y0 del recorte (expresión ffmpeg en función de la escala s)
    if "cy" in z: return f"clip({int(z['cy'])}-{H}/(2*({s})),0,{H}-{H}/({s}))"
    return f"clip({float(z.get('ancla_y', 1300))}*(1-1/({s})),0,{H}-{H}/({s}))"


def persp(z, s):
    xl = f"({W}-{W}/({s}))/2"; xr = f"({W}+{W}/({s}))/2"
    y0 = y_expr(z, s); yb = f"({y0})+{H}/({s})"
    return (f"perspective=eval=frame:interpolation=cubic:x0='{xl}':y0='{y0}':x1='{xr}':y1='{y0}':"
            f"x2='{xl}':y2='{yb}':x3='{xr}':y3='{yb}'")


NV = round(dur(SRC) * FPS)


def encuadres_tramos():
    """(V7 11-10, editor de retoques) `edit/encuadres.json` [{t0,t1,escala,x,y}] (x,y = centro del video en px 1080x1920; escala 0,5-2,0)
    → [(n0, n1, escala, x, y)] en cuadros, SÓLO sobre a-roll solo: se restan split · PIP · b-roll · cutaway · insert (misma `cobertura`
    que los zooms). Sin el archivo: [] y el filtro queda idéntico al de siempre."""
    f = E / "encuadres.json"
    if not f.exists(): return []
    EN = json.loads(f.read_text(encoding="utf-8"))
    out = []
    for k, z in enumerate(sorted(EN, key=lambda z: z["t0"])):
        s, cx, cy = float(z.get("escala", 1)), float(z.get("x", W / 2)), float(z.get("y", H / 2))
        if not z["t0"] < z["t1"]: sys.exit(f"!! encuadre {k}: t0 {z['t0']} >= t1 {z['t1']}")
        if not 0.5 <= s <= 2.0: sys.exit(f"!! encuadre {k}: escala {s} fuera de 0,5-2,0")
        if abs(s - 1) < 1e-6 and abs(cx - W / 2) < 0.5 and abs(cy - H / 2) < 0.5: continue
        tr = [(float(z["t0"]), float(z["t1"]))]
        for a, b, _q in sorted(cub):          # restar la cobertura de b-roll
            tr = [p for t0, t1 in tr for p in ([(t0, t1)] if b <= t0 or a >= t1 else [(t0, min(t1, a)), (max(t0, b), t1)])]
        for t0, t1 in tr:
            n0, n1 = round(t0 * FPS), min(NV, round(t1 * FPS))
            if n1 - n0 >= 2: out.append((n0, n1, s, cx, cy))
    return out


EN = encuadres_tramos()
src0 = "[0:v]"
fc = []
if EN:
    fc.append(f"[0:v]split={len(EN) + 1}" + "".join(f"[e{k}]" for k in range(len(EN) + 1)))
    prev_e = "[e0]"
    for k, (n0, n1, s, cx, cy) in enumerate(EN):
        w, h = int(round(W * s / 2)) * 2, int(round(H * s / 2)) * 2
        px, py = int(round(cx - w / 2)), int(round(cy - h / 2))
        # el video escalado se pega sobre NEGRO (escala < 1 deja borde negro; > 1 se recorta solo) y ese cuadro tapa al original
        fc.append(f"[e{k + 1}]trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos,setsar=1[q{k}]")
        fc.append(f"color=c=black:s={W}x{H}:r={FPS}:d={(n1 - n0) / FPS:.4f}[bk{k}]")
        fc.append(f"[bk{k}][q{k}]overlay={px}:{py}:shortest=1,setsar=1,setpts=PTS+{n0 / FPS:.6f}/TB[c{k}]")
        fc.append(f"{prev_e}[c{k}]overlay=0:0:eof_action=pass[n{k}]")
        prev_e = f"[n{k}]"
    src0 = prev_e
    fc_enc, src_enc = list(fc), prev_e         # sólo la etapa de encuadre (se repite sobre la base sin b-roll, abajo)
    print(f"   {len(EN)} tramo(s) de encuadre (sólo a-roll; b-roll/split/insert quedan como están)")
fc.append(f"{src0}split={len(Z) + 1}" + "".join(f"[s{k}]" for k in range(len(Z) + 1)))
prev = "[s0]"
for k, z in enumerate(Z):
    f = float(z.get("f", 1.08))
    if z["tipo"] == "seco":
        if not 1.0 < f <= 1.2: sys.exit(f"!! zoom {k}: f={f} fuera de 1,0-1,2")
        w, h = int(round(W / f / 2)) * 2, int(round(H / f / 2)) * 2
        # 29-09 (ad3): el zoom se ANCLA en el cuello (`ancla_y`, default 1300): esa línea queda en su lugar y la cabeza crece
        # hacia arriba — si no, el cuello bajaba ~60 px y pisaba el subtítulo. `cy` (centro del recorte) lo pisa a mano.
        if "cy" in z:
            cy = int(z["cy"]); y = max(0, min(H - h, cy - h // 2))
        else:
            y = max(0, min(H - h, int(round(float(z.get("ancla_y", 1300)) * (1 - 1 / f)))))
        x = (W - w) // 2
        a, b = (round(z["t0"] * FPS) - 0.5) / FPS, (round(z["t1"] * FPS) - 0.5) / FPS   # a la grilla de cuadros
        fc.append(f"[s{k + 1}]crop={w}:{h}:{x}:{y},scale={W}:{H}:flags=lanczos,setsar=1[z{k}]")
        fc.append(f"{prev}[z{k}]overlay=0:0:enable='between(t,{a:.4f},{b:.4f})'[o{k}]")
        prev = f"[o{k}]"
        continue
    n0, n1 = round(z["t0"] * FPS), round(z["t1"] * FPS)
    n2 = min(NV, round(float(z.get("t_fin", NV / FPS)) * FPS)) if z.get("mantener") else n1
    p = f"min(in/{max(n1 - n0 - 1, 1)},1)"
    if z.get("dir", "in") == "out": S = f"({f:.5f}-{f - 1:.5f}*(0.5-0.5*cos(PI*{p})))"
    else: S = f"(1+{f - 1:.5f}*(0.5-0.5*cos(PI*{p})))"
    fc.append(f"[s{k + 1}]trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS,{persp(z, S)},setsar=1,"
              f"setpts=PTS+{n0 / FPS:.6f}/TB[z{k}]")
    fc.append(f"{prev}[z{k}]overlay=0:0:eof_action=pass[o{k}]")
    prev = f"[o{k}]"
    if n2 > n1 and z.get("dir", "in") == "in":
        fc.append(f"[s{k + 1}]trim=start_frame={n1}:end_frame={n2},setpts=PTS-STARTPTS,{persp(z, repr(f))},setsar=1,"
                  f"setpts=PTS+{n1 / FPS:.6f}/TB[h{k}]")
        fc.append(f"{prev}[h{k}]overlay=0:0:eof_action=pass[oh{k}]")
        prev = f"[oh{k}]"
FS = E / "_zoom_filter.txt"; FS.write_text(";\n".join(fc), encoding="utf-8")
cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-filter_complex_script", str(FS), "-map", prev, "-map", "0:a?", "-frames:v", str(NV),
       "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "copy", str(OUT)]
t_ini = time.time()
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
if r.returncode: sys.exit("ffmpeg falló:\n" + r.stderr[-2000:])
FS.unlink(missing_ok=True)
print(f"   {len(Z)} zoom(s) → {OUT.name} · {dur(OUT):.3f} s (original {dur(SRC):.3f} s) · render {time.time() - t_ini:.1f} s")
if aplicar:
    bk = E / "av_nosubs_sin_zoom.mp4"
    if not bk.exists(): shutil.copy2(AV, bk)
    shutil.copy2(OUT, AV)
    (E / "zooms.json").write_text(json.dumps(Z, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   aplicado: av_nosubs.mp4 (original en {bk.name}; zooms en edit/zooms.json)")
    # (V7) los controles que comparan el entregable contra la base a-roll SIN b-roll (bordes_broll · texto_vs_cara_final) necesitan esa
    # base con el MISMO encuadre; si no, el a-roll encuadrado les parece b-roll. Se rehace aquí (o se borra si ya no hay encuadres).
    PRE, PRE_ENC = E / "av_nosubs_prebroll.mp4", E / "av_nosubs_prebroll_enc.mp4"
    PRE_ENC.unlink(missing_ok=True)
    if EN and PRE.exists():
        FS2 = E / "_zoom_filter_pre.txt"; FS2.write_text(";\n".join(fc_enc), encoding="utf-8")
        r2 = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(PRE), "-filter_complex_script", str(FS2), "-map", src_enc, "-an",
                             "-frames:v", str(NV), "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS),
                             str(PRE_ENC)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        FS2.unlink(missing_ok=True)
        if r2.returncode: PRE_ENC.unlink(missing_ok=True); sys.exit("ffmpeg (base con encuadre) falló:\n" + r2.stderr[-2000:])
        print(f"   base sin b-roll con el mismo encuadre → {PRE_ENC.name} (para bordes_broll / texto_vs_cara_final)")
