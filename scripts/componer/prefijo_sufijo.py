#!/usr/bin/env python
"""prefijo_sufijo.py -- ANTEPONE un plano mudo (b-roll con SFX) y POSPONE una placa (endcard) a un a-roll ya subtitulado.

Caso: replica cuya referencia abre con un plano mudo (p. ej. doctor 4 s) ANTES de que hable la persona y cierra con una placa
silenciosa DESPUES de la voz (R69-ad4). El motor (`build.py`) no tiene «plano antes de la 1.a toma», asi que se compone encima de
`edit/final.mp4` (la salida de `subs`), se corre el tiempo de `timeline.json` y `master.ass` y despues siguen `cartel` -> `fx` -> cierre.

Config: `<pieza>/edit/prefijo_sufijo.json`
  {"pre":  {"clip": "<ruta>", "in": 2.0, "dur": 4.0, "sfx": "<wav>", "sfx_at": 2.0, "sfx_lufs": -22},
   "post": {"clip": "<ruta>", "in": 0.0, "dur": 6.0},
   "musica": "<wav original>", "musica_post": "<wav recortado, lo crea --musica>", "musica_lufs": -32}
  05-10 (R70 ad2/ad4): `pre` y `post` son OPCIONALES (falta uno → no se pone; `pre` sin `sfx` → sólo música);
  `pre.musica_lufs` / `post.musica_lufs` = nivel propio del tramo mudo (default `musica_lufs`); `post.musica: true`
  → el sufijo lleva la MISMA pista que sigue donde la dejó el a-roll (offset D + a-roll) con degradé final
  (`post.fade`, 1,5 s); sin eso el sufijo va en silencio (R69-ad4). Un sufijo de VARIOS planos (planos mudos +
  endcard, con carteles) se arma antes con `slideshow_sin_voz.py` sin música y se pasa como un solo `post.clip`.

Uso (orden):
  1. python scripts/componer/prefijo_sufijo.py <T> <p> --musica   # crea musica_post = musica[dur_pre:]  -> ponerla en job.json "music"
  2. python editar.py <T> <p> --desde build --hasta qa_subs       # (con la musica nueva)
  3. python scripts/componer/prefijo_sufijo.py <T> <p> --aplicar   # compone final.mp4 + corre timeline/ass dur_pre s
  4. python editar.py <T> <p> --desde cartel                       # cartel sobre el plano de apertura, fx, cierre
Idempotente: si `timeline.json` ya trae `prefijo_s`, --aplicar no hace nada (un rebuild lo borra y se vuelve a aplicar).
"""
import json, re, subprocess, sys, shutil
from pathlib import Path

DL = Path.home() / "Downloads"


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print("!! ffmpeg rc", r.returncode, "\n", r.stderr[-1500:])
        sys.exit(1)
    return r


def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=none", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.findall(r"I:\s+(-?\d+\.\d+) LUFS", r.stderr)
    return float(m[-1])


def ganancias(cfg, pre, post):
    """dB a aplicar a la musica del prefijo y del sufijo, y al sfx (05-10: cada tramo mudo con su propio nivel)."""
    ref = cfg["musica_post"] if Path(cfg.get("musica_post", "")).is_file() else cfg["musica"]
    l_mus = lufs(ref)
    base = float(cfg.get("musica_lufs", -32))
    g_pre = float(pre.get("musica_lufs", base)) - l_mus if pre else 0.0
    g_post = float(post.get("musica_lufs", base)) - l_mus if post else 0.0
    g_sfx = float(pre.get("sfx_lufs", -22)) - lufs(pre["sfx"]) if pre and pre.get("sfx") else 0.0
    return g_pre, g_post, g_sfx


def compose(main_in, dst, pre, post, cfg, D, E, g_pre, g_post, g_sfx):
    """[pre (musica previa + sfx opcional)] + main_in + [post (silencio, o la musica que SIGUE si post.musica)] -> dst.
    `pre` o `post` pueden faltar (05-10, R70: ad4 abre con el a-roll; ad2/ad4 cierran con planos mudos + endcard con musica).
    Si main_in no tiene audio, se usa silencio."""
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                         "-of", "csv=p=0", str(main_in)], capture_output=True, text=True)
    tiene_a = bool(pr.stdout.strip())
    dur_main = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                     str(main_in)], capture_output=True, text=True).stdout.strip())
    esc = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p"
    mono = "aformat=sample_rates=48000:channel_layouts=mono"
    ins, fc, vs, as_ = [], [], [], []

    def entrada(args):
        ins.extend(args)
        return sum(1 for x in ins if x == "-i") - 1

    if pre:
        iv = entrada(["-ss", str(pre["in"]), "-t", str(D), "-i", pre["clip"]])
        im = entrada(["-ss", "0", "-t", str(D), "-i", cfg["musica"]])
        fc.append(f"[{iv}:v]{esc}[vpre]")
        vs.append("[vpre]")
        fc.append(f"[{im}:a]{mono},atrim=0:{D},volume={g_pre:.2f}dB,apad=whole_dur={D}[mpre]")
        if pre.get("sfx"):
            is_ = entrada(["-i", pre["sfx"]])
            at_ms = int(float(pre.get("sfx_at", 0)) * 1000)
            fc.append(f"[{is_}:a]{mono},volume={g_sfx:.2f}dB,adelay={at_ms},apad=whole_dur={D}[spre]")
            fc.append(f"[mpre][spre]amix=inputs=2:normalize=0:duration=longest,atrim=0:{D},asetpts=PTS-STARTPTS[apre]")
        else:
            fc.append(f"[mpre]atrim=0:{D},asetpts=PTS-STARTPTS[apre]")
        as_.append("[apre]")
    im_ = entrada(["-i", str(main_in)])
    fc.append(f"[{im_}:v]fps=30,setsar=1,format=yuv420p[vmain]")
    vs.append("[vmain]")
    fc.append(f"[{im_}:a]{mono}[amain]" if tiene_a else
              f"anullsrc=r=48000:cl=mono,atrim=0:{dur_main},asetpts=PTS-STARTPTS[amain]")
    as_.append("[amain]")
    if post:
        iv = entrada(["-ss", str(post.get("in", 0)), "-t", str(E), "-i", post["clip"]])
        fc.append(f"[{iv}:v]{esc}[vpost]")
        vs.append("[vpost]")
        if post.get("musica"):
            # la pista SIGUE donde la dejo el a-roll (su job usa musica_post = musica[D:]) y se degrada al final
            fade = float(post.get("fade", 1.5))
            # `post.musica_offset` (05-10, Leandro sobre R70-ad4): si en la referencia la música ENTRA recién en el
            # sufijo (el a-roll que habla va sin música), la pista arranca acá desde 0 y el job del a-roll va sin música.
            off = float(post.get("musica_offset", D + dur_main))
            im = entrada(["-ss", f"{off:.3f}", "-t", str(E), "-i", cfg["musica"]])
            fc.append(f"[{im}:a]{mono},atrim=0:{E},volume={g_post:.2f}dB,apad=whole_dur={E},atrim=0:{E},"
                      f"afade=t=out:st={max(0.0, E - fade):.3f}:d={fade},asetpts=PTS-STARTPTS[apost]")
        else:
            fc.append(f"anullsrc=r=48000:cl=mono,atrim=0:{E},asetpts=PTS-STARTPTS[apost]")
        as_.append("[apost]")
    n = len(vs)
    fc.append("".join(vs) + f"concat=n={n}:v=1:a=0[v]")
    fc.append("".join(as_) + f"concat=n={n}:v=0:a=1[a]")
    sh(["ffmpeg", "-y", "-v", "error", *ins,
        "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(dst)])


def main():
    a =[x for x in sys.argv[1:] if not x.startswith("--")]
    flags = [x for x in sys.argv[1:] if x.startswith("--")]
    T, p = a[0], a[1]
    edit = _dlx(T, True) / p / "edit"
    cfg = json.load(open(edit / "prefijo_sufijo.json", encoding="utf-8"))
    pre, post = cfg.get("pre") or None, cfg.get("post") or None
    D = float(pre["dur"]) if pre else 0.0
    E = float(post["dur"]) if post else 0.0

    if "--musica" in flags:
        out = Path(cfg["musica_post"])
        sh(["ffmpeg", "-y", "-v", "error", "-ss", str(D), "-i", cfg["musica"], "-c:a", "pcm_s16le", str(out)])
        print(f"musica_post -> {out} ({lufs(out):.1f} LUFS)  -> job.json \"music\": ruta de este archivo")
        return

    tl_p = edit / "timeline.json"
    tl = json.load(open(tl_p, encoding="utf-8"))

    if "--fuentes" in flags:
        # los gates comparan el entregable contra av_nosubs.mp4 (qa_caption_face) y spine.wav (aire_bloques):
        # se componen igual (mismo prefijo/sufijo) para que sigan alineados. Se corre DESPUES de --aplicar.
        bak = edit / "_pre_prefijo"
        if "prefijo_s" not in tl:
            print("!! primero --aplicar")
            sys.exit(1)
        g_pre, g_post, g_sfx = ganancias(cfg, pre, post)
        for nombre in ("av_nosubs.mp4", "video_concat.mp4"):
            src = edit / nombre
            if not (bak / nombre).exists():
                shutil.copy2(src, bak / nombre)
            base = bak / nombre
            compose(base, src.with_suffix(".tmp.mp4"), pre, post, cfg, D, E, g_pre, g_post, g_sfx)
            src.with_suffix(".tmp.mp4").replace(src)
        if not (bak / "spine.wav").exists():
            shutil.copy2(edit / "spine.wav", bak / "spine.wav")
        sh(["ffmpeg", "-y", "-v", "error", "-i", str(bak / "spine.wav"),
            "-af", f"adelay={int(D * 1000)}:all=1,apad=pad_dur={E}", "-c:a", "pcm_s16le", str(edit / "spine.wav")])
        print("OK fuentes compuestas: av_nosubs.mp4 · video_concat.mp4 · spine.wav (+prefijo, +sufijo en silencio)")
        return

    if "prefijo_s" in tl:  # (con pre ausente prefijo_s = 0: se mira la clave, no el valor)
        print(f"ya aplicado (prefijo_s={tl['prefijo_s']}): nada que hacer")
        return
    final = edit / "final.mp4"
    bak = edit / "_pre_prefijo"
    bak.mkdir(exist_ok=True)
    shutil.copy2(final, bak / "final.mp4")
    shutil.copy2(tl_p, bak / "timeline.json")
    shutil.copy2(edit / "master.ass", bak / "master.ass")

    # ganancias: musica del prefijo/sufijo a su LUFS (default = el del resto); sfx a su LUFS objetivo
    g_pre, g_post, g_sfx = ganancias(cfg, pre, post)
    tmp = edit / "_prefijo_tmp.mp4"
    compose(bak / "final.mp4", tmp, pre, post, cfg, D, E, g_pre, g_post, g_sfx)
    tmp.replace(final)

    # correr el tiempo: timeline (sale del a-roll) y ASS
    for t in tl["takes"]:
        t["out0"] = round(t["out0"] + D, 3)
        t["out1"] = round(t["out1"] + D, 3)
    tl["out_end"] = round(tl["out_end"] + D, 3)
    tl["prefijo_s"] = D
    tl["sufijo_s"] = E
    tl["out_total"] = round(tl["out_end"] + E, 3)
    json.dump(tl, open(tl_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    def sh_t(m):
        h, mi, s = m.group(1), m.group(2), float(m.group(3))
        tot = int(h) * 3600 + int(mi) * 60 + s + D
        return f"{int(tot // 3600)}:{int(tot % 3600 // 60):02d}:{tot % 60:05.2f}"
    ass = (edit / "master.ass").read_text(encoding="utf-8")
    out = []
    for ln in ass.splitlines():
        if ln.startswith("Dialogue:"):
            ln = re.sub(r"(?<=,)(\d+):(\d+):(\d+\.\d+)(?=,)", sh_t, ln, count=2)
        out.append(ln)
    (edit / "master.ass").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"OK prefijo {D}s + a-roll {tl['out_end'] - D:.2f}s + sufijo {E}s = {tl['out_total']:.2f}s  "
          f"(musica pre {g_pre:+.1f} dB · post {g_post:+.1f} dB{'' if post and post.get('musica') else ' (sufijo en silencio)'}"
          f" · sfx {g_sfx:+.1f} dB)")


if __name__ == "__main__":
    main()
