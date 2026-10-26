"""MUESTRA-NUBE-REF.mp4 (25-10): sub POP (ASS, nube de la ref) + texto eventual/cartel (texto_pantalla, nube de la ref) y, al lado, la
palabra de la referencia (H62-HOOK1, frames reales a 60 fps). 1080x1920, 2 tramos de 2 s: fondo blanco | a-roll real.
Uso: python scripts/analisis/muestra_nube_ref.py [--aroll ruta.mp4] [--out ruta.mp4]"""
import sys, argparse, subprocess, tempfile
from pathlib import Path
from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
import texto_pantalla as tp

AN = RAIZ / "analisis" / "sombreado-nube-2026-10-25"
FONTS = RAIZ / "fonts"
AROLL = "C:/Users/user/Downloads/FOUNDER/FOUNDER-H65-RENOVADA-10/ad2/edit/av_nosubs.mp4"
HDR = open(Path(__file__).with_name("calibrar_nube_ass.py"), encoding="utf-8").read().split('HDR = """')[1].split('"""')[0]
WIDE, NARROW = (0.145, 0.105, 0.72), (0.030, 0.040, 0.42)   # = SHADOW_LAYERS de subs.py (SSTYLE «nube»)


def ass_pop(fs, H, x, y, texto, t0, t1):
    """Las mismas líneas que arma subs.py: 2 capas de sombra corridas (+0,047/+0,046 H) con la entrada POP + letra nítida."""
    pop = lambda px, py: (f"\\move({px:.1f},{py - round(0.03 * 1.2 * fs):.1f},{px:.1f},{py:.1f},32,33)\\fscx94\\fscy94\\t(32,33,\\fscx100\\fscy100)")
    ev = ""
    for dil, bl, A in (WIDE, NARROW):
        al = "%02X" % round(255 * (1 - A))
        ev += (f"Dialogue: 0,0:00:{t0:05.2f},0:00:{t1:05.2f},Sub,,0,0,,{{\\an2{pop(x + .047 * H, y + .046 * H)}\\bord{dil * H:.1f}\\shad0\\blur{bl * H:.1f}"
               f"\\1c&H000000&\\3c&H000000&\\1a&H{al}&\\3a&H{al}&}}{texto}\n")
    ev += f"Dialogue: 1,0:00:{t0:05.2f},0:00:{t1:05.2f},Sub,,0,0,,{{\\an2{pop(x, y)}\\bord0}}{texto}\n"
    return ev


def tramo(bg, out, t0, ref_t, H_sub, fs_ass, fs_cartel, y_sub, y_cartel, y_ref, aroll_ss=None):
    d = Path(tempfile.mkdtemp())
    # cartel eventual con la nube nueva, entrada POP de la ref (PNG entero 94 % -> 100 %)
    tp.NUBE = True
    png = d / "cartel.png"
    im, _ = tp.render("segundos", "sombra", fs=fs_cartel, out=str(png))
    tp.NUBE = False
    tp.POP_NUBE = True
    lst, _, _ = tp._anim_nube(str(png), "pop", 0, None, 0, 1.6, "m")
    ass = d / "m.ass"
    ass.write_text(HDR.format(font="Montserrat", fs=fs_ass) + ass_pop(fs_ass, H_sub, 540, y_sub, "segundos", t0, t0 + 1.6), encoding="utf-8")
    a = ass.as_posix().replace(":", "\\:")
    fd = FONTS.as_posix().replace(":", "\\:")
    w, h = im.size
    # ref: frames h_01..h_15 a 60 fps (recorte alrededor de la palabra) y luego el último cuadro quieto
    ent = ["-i", bg] if not aroll_ss else ["-ss", str(aroll_ss), "-t", "2", "-i", bg]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + ent + [
        "-f", "concat", "-safe", "0", "-i", str(lst),
        "-framerate", "60", "-start_number", "1", "-i", str(AN / "frames" / "h_%02d.png"),
        "-filter_complex",
        f"[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,subtitles='{a}':fontsdir='{fd}'[b];"
        f"[1:v]format=rgba,setpts=PTS+{t0}/TB[c];"
        f"[b][c]overlay=x=(W-w)/2:y={y_cartel}-h/2:eof_action=pass[b2];"
        f"[2:v]crop=600:260:660:740,tpad=stop_mode=clone:stop_duration=3,setpts=PTS+{ref_t}/TB,format=rgba[r];"
        f"[b2][r]overlay=x=(W-w)/2:y={y_ref}:eof_action=pass,fps=30,format=yuv420p[v]",
        "-map", "[v]", "-t", "2", "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(out)]
    if not aroll_ss:
        cmd[4:6] = ["-f", "lavfi", "-i", "color=white:s=1080x1920:r=30:d=2"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-1500:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aroll", default=AROLL)
    ap.add_argument("--out", default="C:/Users/user/Downloads/MUESTRAS-RECURSOS/MUESTRA-NUBE-REF.mp4")
    a = ap.parse_args()
    d = Path(tempfile.mkdtemp())
    # tramo 1: blanco. Misma H que la ref (99): sub ASS H=99 (Montserrat fs 164) y cartel Poppins fs 98; la ref debajo, a la par
    tramo("white", d / "t1.mp4", 0.30, 0.30, 99, 164, 98, 600, 920, 1130)
    # tramo 2: a-roll real. Sub abajo (H ~ 80), cartel arriba; la ref queda en el centro-izquierda de abajo para comparar
    tramo(a.aroll, d / "t2.mp4", 0.30, 0.30, 80, 133, 80, 1500, 320, 1000, aroll_ss=2.0)
    (d / "l.txt").write_text(f"file '{(d / 't1.mp4').as_posix()}'\nfile '{(d / 't2.mp4').as_posix()}'\n", encoding="utf-8")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(d / "l.txt"), "-c", "copy", a.out],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-800:])
    print("OK", a.out)


if __name__ == "__main__":
    main()
