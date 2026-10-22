"""Sonda B (revision de sobreajuste, CPU, OCR en CPU): clips SINTETICOS hechos con ffmpeg sobre planos REALES de R68 para probar
huecos del diseño de eventos_video.py que R68 no ejercita:
  cartel   un cartel de texto (caja amarilla o texto con contorno) que entra y sale con fundidos de 0,08 / 0,5 / 1,0 / 1,6 s,
           opaco o al 50 %, sobre un fondo QUIETO (a-roll fijo) y sobre un fondo EN MOVIMIENTO (3D)
  kb       foto con zoom / paneo lento (Ken Burns) a varias velocidades -> movimiento_plano() debe decir foto (fijo|zoom_paneo)
  insert   imagen fija insertada con recuadro (sin corte duro) con fundidos de 0,05 / 0,3 / 0,6 s -> debe salir un `insert`
Uso: .venv-voz/Scripts/python.exe <este archivo> <dir_videos_R68> <dir_salida> <cartel|kb|insert|todo>
OCR en CPU (OCR_GPU=0). Sin rutas dentro. Los clips quedan en <dir_salida>/sint/ (cortos, 360x640).
"""
import gc
import json
import os
import subprocess
import sys
from pathlib import Path

os.environ.setdefault("OCR_GPU", "0")
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
sys.path.insert(0, str(RAIZ))
import eventos_video as ev  # noqa: E402

FONT = "C\\:/Windows/Fonts/arialbd.ttf"


def ff(args):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-400:])


def base(vid, nombre, ss, dur, out):
    if out.exists():
        return out
    ff(["-ss", str(ss), "-t", str(dur), "-i", str(vid / f"{nombre}.mp4"), "-an", "-vf", "scale=360:640,fps=30",
        "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)])
    return out


def cartel(b, out, fade, alfa, estilo, t_in=1.2, t_out=4.8, dur=7.0):
    if estilo == "caja":     # 300x80 de 360x640 = 0,83 de ancho x 0,125 de alto (tamano del cartel de hook de la casa)
        gen = f"color=c=0xFFD400:s=300x80:r=30:d={dur},format=rgba,drawtext=fontfile='{FONT}':text='OFERTA 2X1':fontcolor=black:fontsize=46:x=(w-text_w)/2:y=(h-text_h)/2"
    else:
        gen = f"color=c=black@0.0:s=320x80:r=30:d={dur},format=rgba,drawtext=fontfile='{FONT}':text='ENVIO GRATIS':fontcolor=white:fontsize=46:borderw=3:bordercolor=black:x=(w-text_w)/2:y=(h-text_h)/2"
    fl = f"fade=t=in:st={t_in}:d={fade}:alpha=1,fade=t=out:st={t_out - fade}:d={fade}:alpha=1"
    if alfa < 1:
        fl += f",colorchannelmixer=aa={alfa}"
    ff(["-i", str(b), "-f", "lavfi", "-i", gen, "-filter_complex", f"[1:v]{fl}[c];[0:v][c]overlay=x=(W-w)/2:y=70:format=auto",
        "-an", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-t", str(dur), str(out)])


def corrida_cartel(vid, sal):
    d = sal / "sint"
    d.mkdir(parents=True, exist_ok=True)
    fondos = {"quieto(jj5 a-roll)": base(vid, "R68-jj5", 20, 7.0, d / "base_quieto.mp4"),
              "movimiento(jj3 3D)": base(vid, "R68-jj3", 97.7, 5.8, d / "base_mov.mp4")}
    filas = []
    for fn, bp in fondos.items():
        dur = 7.0 if "quieto" in fn else 5.8
        t_out = 4.8 if "quieto" in fn else 4.6
        for estilo in ("caja", "texto"):
            for alfa in (1.0, 0.5):
                for fade in (0.08, 0.5, 1.0, 1.6):
                    nm = d / f"c_{'q' if 'quieto' in fn else 'm'}_{estilo}_{int(alfa * 100)}_{int(fade * 100)}.mp4"
                    cartel(bp, nm, fade, alfa, estilo, 1.2, t_out, dur)
                    r = ev.analizar(nm, ocr=True)
                    r.pop("_cache", None)
                    els = [(e["tipo"], e["t0"], e["t1"], [t["texto"] for t in e.get("textos", [])]) for e in r["elementos"]]
                    fila = {"fondo": fn, "estilo": estilo, "alfa": alfa, "fade_s": fade, "real_t0": 1.2, "real_t1": t_out,
                            "elementos": els, "n_cand": r["_candidatos_escalon"],
                            "cand": [(c["t_ini"], c["t_fin"], c["kind"], c["step"], c["nmax"]) for c in r["_cand"]],
                            "descartados": r.get("_descartados")}
                    filas.append(fila)
                    print(fn[:9], estilo, "alfa", alfa, "fade", fade, "->", els or "NADA", "| cand", fila["cand"], flush=True)
                    del r
                    gc.collect()
    (sal / "B_cartel.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")


def still(vid, nombre, t, out):
    if not out.exists():
        ff(["-ss", str(t), "-i", str(vid / f"{nombre}.mp4"), "-frames:v", "1", "-vf", "scale=720:1280", str(out)])
    return out


def kb(vid, nombre, t, etiqueta, d):
    s = still(vid, nombre, t, d / f"still_{etiqueta}.png")
    filas = []
    for vel in (0.0004, 0.001, 0.0025):
        out = d / f"kb_{etiqueta}_z{int(vel * 10000)}.mp4"
        ff(["-i", str(s), "-vf",
            f"scale=2880:5120:flags=lanczos,zoompan=z='min(zoom+{vel},1.6)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=360x640:fps=30", "-an", "-c:v", "libx264",
            "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)])
        filas.append((f"zoom {vel}/cuadro", out))
    out = d / f"kb_{etiqueta}_pan.mp4"           # paneo horizontal sin zoom: 1,25x fijo, x recorre 30 % del ancho
    ff(["-i", str(s), "-vf",
        "scale=2880:5120:flags=lanczos,zoompan=z=1.25:x='(iw-iw/zoom)*on/119':y='ih/2-(ih/zoom/2)':d=120:s=360x640:fps=30", "-an", "-c:v", "libx264", "-crf", "20",
        "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)])
    filas.append(("paneo 1,25x", out))
    return filas


def corrida_kb(vid, sal):
    d = sal / "sint"
    d.mkdir(parents=True, exist_ok=True)
    res = []
    for nombre, t, et in (("R68-jj3", 100.0, "3d_oscuro"), ("R68-jj5", 40.0, "persona"), ("R68-jj4", 32.5, "producto")):
        for lab, v in kb(vid, nombre, t, et, d):
            fps, u8 = ev.decodificar(v)
            m = ev.movimiento_plano(u8, fps, 0.0, len(u8) / fps)
            res.append({"fuente": et, "movimiento_real": lab, **{k: m.get(k) for k in ("movimiento", "act_10fps", "dif_principio_fin", "residuo", "transformacion", "motivo")}})
            print(et, lab, "->", m["movimiento"], {k: m.get(k) for k in ("act_10fps", "dif_principio_fin", "residuo", "transformacion")}, flush=True)
            del u8
    (sal / "B_kb.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def insert(b, st, out, fade, t_in=1.5, t_out=4.5, dur=7.0):
    fl = f"scale=252:224,format=rgba,fade=t=in:st={t_in}:d={fade}:alpha=1,fade=t=out:st={t_out - fade}:d={fade}:alpha=1"
    ff(["-i", str(b), "-loop", "1", "-t", str(dur), "-i", str(st), "-filter_complex", f"[1:v]{fl}[c];[0:v][c]overlay=x=54:y=70:format=auto",
        "-an", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-t", str(dur), str(out)])


def corrida_insert(vid, sal):
    d = sal / "sint"
    d.mkdir(parents=True, exist_ok=True)
    b = base(vid, "R68-jj5", 20, 7.0, d / "base_quieto.mp4")
    sin_texto = d / "still_sintexto.png"      # imagen sin texto (mandelbrot): el filtro de OCR no la puede rescatar
    if not sin_texto.exists():
        ff(["-f", "lavfi", "-i", "mandelbrot=s=504x448:end_scale=0.05", "-ss", "3", "-frames:v", "1", str(sin_texto)])
    stills = {"con texto quemado": still(vid, "R68-jj3", 100.0, d / "still_3d_oscuro.png"), "SIN texto": sin_texto}
    res = []
    for et, st in stills.items():
        for fade in (0.05, 0.3, 0.6):
            out = d / f"ins_{'t' if 'con' in et else 'nt'}_{int(fade * 100)}.mp4"
            insert(b, st, out, fade)
            r = ev.analizar(out, ocr=True)
            r.pop("_cache", None)
            els = [(e["tipo"], e["t0"], e["t1"], e.get("caja")) for e in r["elementos"]]
            res.append({"imagen": et, "fade": fade, "cortes": r["cortes"], "elementos": els, "n_cand": r["_candidatos_escalon"],
                        "descartados": r.get("_descartados"),
                        "cand": [(c["t_ini"], c["t_fin"], c["kind"], c["step"], c["nmax"]) for c in r["_cand"]]})
            print("insert", et, "fade", fade, "cortes", r["cortes"], "elementos", els or "NADA", "descartados", r.get("_descartados"), flush=True)
            del r
            gc.collect()
    (sal / "B_insert.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def main(argv):
    vid, sal, que = Path(argv[0]), Path(argv[1]), argv[2]
    if que in ("cartel", "todo"):
        corrida_cartel(vid, sal)
    if que in ("kb", "todo"):
        corrida_kb(vid, sal)
    if que in ("insert", "todo"):
        corrida_insert(vid, sal)


if __name__ == "__main__":
    main(sys.argv[1:])
