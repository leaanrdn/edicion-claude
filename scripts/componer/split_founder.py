"""split_founder.py — el cuerpo del FOUNDER en PANTALLA DIVIDIDA: el founder arriba (re-encuadrado),
una pista de b-roll abajo con la costura DIFUMINADA, y el CTA a pantalla completa.

Nació con FOUNDER ALEJO (2026-09-24), replicando el formato FOUNDER de Gonza (FINAL CLAUDE/FOUNDER-*):
es la receta de la memoria `split-cuerpo-merge-encuadre-subs` hecha herramienta.

    python scripts/componer/split_founder.py <carpeta edit/>

Lee `<edit>/split.json`:
  broll      : la pista de b-roll (un video vertical con los planos ya elegidos)
  planos     : [{t0, t1, src_t0, src_t1, _voz}] — cada plano de la pista (src_t0..src_t1) va a la
               ventana [t0, t1] del video; si dura distinto se estira/acelera (tope 1,45×, avisa)
  split      : [t0, t1] — la ventana en pantalla dividida (fuera de ella, el founder a pantalla completa)
  costura_y  : dónde empieza la mitad de abajo (840) · fundido: px de degradé en la costura (130)
  delta      : cuántos px se SUBE al founder durante el split (medir: centro de cara − 420)
  broll_crop_y: qué franja de 1080 px de alto del b-roll se muestra (default 420 = el centro)
Lee `av_nosubs.mp4` (salida del build) y escribe `av_split.mp4` (con el audio del build, sin tocar).
Todo va a la grilla de 30 cuadros: la pista de abajo se arma CONTINUA (concat de los planos
re-temporizados), así no hay hueco entre planos (el «cuadro intruso» de R64-c3).
"""
import json, subprocess, sys
from pathlib import Path

EDIT = Path(sys.argv[1]).resolve()
S = json.load(open(EDIT / "split.json", encoding="utf-8"))
FPS, W, H = 30, 1080, 1920
AV = EDIT / "av_nosubs.mp4"; OUT = EDIT / "av_split.mp4"; TMP = EDIT / "_split"; TMP.mkdir(exist_ok=True)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: sys.exit("ffmpeg falló:\n" + r.stderr[-2500:])


cy, fun, dl = S.get("costura_y", 840), S.get("fundido", 130), int(S["delta"])
bh = H - cy; by = S.get("broll_crop_y", (H - bh) // 2)
s0, s1 = S["split"]
# 1) la pista de abajo, continua y en la grilla: cada plano con su factor de tiempo
segs = []
for k, p in enumerate(S["planos"]):
    f0, f1 = round(p["t0"] * FPS), round(p["t1"] * FPS); n = f1 - f0
    src_d = p["src_t1"] - p["src_t0"]; fac = (n / FPS) / src_d
    if fac > 1.45 or fac < 0.7: print(f"  ⚠ plano {k} ({p.get('_voz','')}): factor {fac:.2f}× — se nota")
    o = TMP / f"p{k:02d}.mp4"; segs.append(o)
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{p['src_t0']:.3f}", "-t", f"{src_d:.3f}", "-i", str(Path(S["broll"])),
         "-vf", f"setpts={fac:.5f}*(PTS-STARTPTS),fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},crop={W}:{bh}:0:{by},trim=end_frame={n},setsar=1",
         "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), str(o)])
lst = TMP / "lista.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in segs), encoding="utf-8")
PISTA = TMP / "pista.mp4"
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-crf", "16",
     "-pix_fmt", "yuv420p", "-r", str(FPS), "-fps_mode", "cfr", str(PISTA)])
# 2) máscara de la costura: transparente arriba → opaca en `fundido` px
MASK = TMP / "mascara.png"
run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=white:s={W}x{bh}", "-vf",
     f"format=gray,geq=lum='if(lt(Y,{fun}),255*Y/{fun},255)'", "-frames:v", "1", str(MASK)])
# 3) composición: founder subido en la ventana del split + pista abajo con el degradé
a, b = (round(s0 * FPS) - 0.5) / FPS, (round(s1 * FPS) - 0.5) / FPS
fc = (f"[0:v]split[base][up0];[up0]crop={W}:{H - dl}:0:{dl},pad={W}:{H}:0:0:black[up];"
      f"[base][up]overlay=0:0:enable='between(t,{a:.4f},{b:.4f})'[b1];"
      f"[1:v]setpts=PTS-STARTPTS+{round(s0 * FPS)}/({FPS}*TB),format=rgba[pb];[2:v]format=gray[m];"
      f"[pb][m]alphamerge[pm];[b1][pm]overlay=0:{cy}:eof_action=pass:enable='between(t,{a:.4f},{b:.4f})',format=yuv420p[v]")
run(["ffmpeg", "-v", "error", "-y", "-i", str(AV), "-i", str(PISTA), "-loop", "1", "-i", str(MASK), "-filter_complex", fc,
     "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "copy", "-r", str(FPS),
     "-shortest", str(OUT)])
print(f"OK -> {OUT}  · split {s0:.2f}-{s1:.2f} s · {len(segs)} planos · founder subido {dl} px")
