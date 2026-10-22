# -*- coding: utf-8 -*-
"""banco_medios.py — medios LIVIANOS del banco de b-roll para el EDITOR DE RETOQUES (Artifact), una vez y se reusan.

    python scripts/artifact/banco_medios.py [--forzar] [--hilos 6]
    → BANCO CLIPS MENTRA LABS/_EDITOR_MEDIOS/
        banco.json          [{k: ruta relativa, d: descripción, t: tags, p: "M 60"|"", c3d, cam (caminando), ch, n}]
        reel_NN.mp4         100 clips × 1,5 s (216×384, sin audio, keyframe al inicio de cada clip) → vista previa
        sprite_NN.jpg       10×10 miniaturas 108×192 (cuadro 0,5 s del rollo) → buscador
Cada clip = su `mejor_ventana_2s.desde` del índice Gemini (o 0,5 s). Los grupos (NN) son FIJOS en el orden en que
entraron los clips (`manifest.json`): un clip nuevo va a un grupo nuevo, así un rollo viejo nunca se regenera.
Endcards y clips que no existen en disco quedan afuera. ~8 min la primera vez (CPU, 0 tokens).
Lo usa `exportar_editor.py` (copia los archivos a `<T>/_editor/banco/`).
"""
import argparse
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402
import tope_broll as TB  # noqa: E402

BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")
OUT = BANCO / "_EDITOR_MEDIOS"
POR_GRUPO, SEG, W, H, TW, TH = 100, 1.5, 216, 384, 108, 192
FPS = 30


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kwargs_sin_ventana())


def persona(v):
    ps = v.get("personas") or []
    if not ps:
        return ""
    g = {"hombre": "M", "mujer": "F"}
    return " ".join(f"{g.get(str(x.get('genero', '')).lower(), '?')} {x.get('edad_aprox', '')}".strip() for x in ps[:2])


def segundos(x, defecto=0.5):
    """`mejor_ventana_2s.desde` viene como 1.5, "1.5" o "00:05.750" según el modelo que indexó."""
    try:
        s = str(x).strip()
        if ":" in s:
            p = [float(q) for q in s.split(":")]
            return sum(v * 60 ** i for i, v in enumerate(reversed(p)))
        return float(s) if s else defecto
    except (TypeError, ValueError):
        return defecto


def ficha(k, v):
    mv = v.get("mejor_ventana_2s") or {}
    return {"k": k, "d": v.get("descripcion", ""), "t": " ".join(v.get("tags") or [])[:160],
            "s": " ".join(v.get("sirve_para") or [])[:160] if isinstance(v.get("sirve_para"), list) else str(v.get("sirve_para") or "")[:160],
            "p": persona(v), "c3d": "/3d/" in k.replace("\\", "/") or "3d" in str(v.get("estilo", "")).lower(),
            "cam": TB.es_caminando(Path(k).name, v.get("descripcion", "")), "est": v.get("estilo", ""),
            "_desde": segundos(mv.get("desde"))}


def clip_corto(f, tmp):
    src = BANCO / f["k"]
    dst = tmp / f"{abs(hash(f['k']))}.mp4"
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,"
          f"fps={FPS},format=yuv420p,setsar=1")
    for ss in (f["_desde"], 0.0):
        r = run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ss:.2f}", "-i", str(src), "-t", f"{SEG}", "-vf", vf,
                 "-frames:v", str(int(SEG * FPS)), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "31",
                 "-g", str(int(SEG * FPS)), "-keyint_min", str(int(SEG * FPS)), "-sc_threshold", "0", str(dst)])
        if r.returncode == 0 and dst.exists() and dst.stat().st_size > 1000:
            # rellena hasta 45 cuadros exactos (clip más corto que 1,5 s) para que el rollo no se corra
            n = run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                     "stream=nb_read_frames", "-of", "csv=p=0", str(dst)]).stdout.strip()
            if n.isdigit() and int(n) == int(SEG * FPS):
                return dst
            pad = tmp / f"p{dst.name}"
            run(["ffmpeg", "-y", "-v", "error", "-i", str(dst), "-vf", f"tpad=stop_mode=clone:stop=45,fps={FPS}",
                 "-frames:v", str(int(SEG * FPS)), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "31",
                 "-g", "45", "-keyint_min", "45", "-sc_threshold", "0", str(pad)])
            if pad.exists():
                return pad
    return None


def armar_grupo(nn, fichas, hilos):
    tmp = Path(tempfile.mkdtemp(prefix=f"banco_{nn:02d}_"))
    with ThreadPoolExecutor(hilos) as ex:
        partes = list(ex.map(lambda f: clip_corto(f, tmp), fichas))
    ok = [(f, p) for f, p in zip(fichas, partes) if p]
    lst = tmp / "l.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for _, p in ok), encoding="utf-8")
    reel = OUT / f"reel_{nn:02d}.mp4"
    # (11-10) `-c copy` juntaba clips con cabeceras H.264 distintas: leído de corrido (como el navegador) 85 % salía
    # NEGRO aunque el seek por tiempo andaba → se RECODIFICA el rollo, keyframe al inicio de cada clip
    g = int(SEG * FPS)
    r = run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-an", "-c:v", "libx264",
             "-preset", "veryfast", "-crf", "31", "-pix_fmt", "yuv420p", "-g", str(g), "-keyint_min", str(g),
             "-sc_threshold", "0", "-force_key_frames", f"expr:eq(mod(n,{g}),0)", "-movflags", "+faststart", str(reel)])
    if r.returncode:
        sys.exit(f"!! concat grupo {nn}: {r.stderr[-400:]}")
    sprite(nn)
    for _, p in ok:
        p.unlink(missing_ok=True)
    return [f["k"] for f, _ in ok]


def sprite(nn):
    # (11-10) `select='eq(mod(n\,45)\,15)'` salía NEGRO en 85 % de las miniaturas (escape de la coma en una lista de
    # subprocess) → trim + framestep: sin comas dentro de una expresión
    run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / f"reel_{nn:02d}.mp4"), "-vf",
         f"trim=start_frame=15,framestep={int(SEG * FPS)},scale={TW}:{TH},tile=10x10", "-frames:v", "1", "-q:v", "5",
         str(OUT / f"sprite_{nn:02d}.jpg")])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--forzar", action="store_true", help="regenera todos los grupos")
    ap.add_argument("--hilos", type=int, default=6)
    ap.add_argument("--solo-sprites", action="store_true", help="rehace sólo las hojas de miniaturas desde los rollos")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    if a.solo_sprites:
        for f in sorted(OUT.glob("reel_*.mp4")):
            sprite(int(f.stem.split("_")[1]))
        print(f"OK · {len(list(OUT.glob('sprite_*.jpg')))} hojas")
        return
    idx = json.loads((BANCO / "_INDICE_GEMINI.json").read_text(encoding="utf-8"))
    fichas = {k: ficha(k, v) for k, v in idx.items() if (BANCO / k).exists() and not TB.es_endcard(k)}
    man_f = OUT / "manifest.json"
    man = [] if a.forzar or not man_f.exists() else json.loads(man_f.read_text(encoding="utf-8"))
    vistos = {k for g in man for k in g}
    nuevos = [k for k in sorted(fichas) if k not in vistos]
    grupos = [nuevos[i:i + POR_GRUPO] for i in range(0, len(nuevos), POR_GRUPO)]
    for g in grupos:
        nn = len(man)
        print(f"grupo {nn:02d}: {len(g)} clips …", flush=True)
        man.append(armar_grupo(nn, [fichas[k] for k in g], a.hilos))
        man_f.write_text(json.dumps(man, ensure_ascii=False), encoding="utf-8")
    out = []
    for nn, g in enumerate(man):
        for n, k in enumerate(g):
            if k in fichas:
                f = {x: y for x, y in fichas[k].items() if not x.startswith("_")}
                out.append({**f, "ch": nn, "n": n})
    (OUT / "banco.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    tam = sum(p.stat().st_size for p in OUT.glob("*.*")) / 1e6
    print(f"OK · {len(out)} clips en {len(man)} grupos · {tam:.1f} MB en {OUT}")


if __name__ == "__main__":
    main()
