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
  12-11 (H74 ad1/ad5: `--musica` → KeyError 'musica_post' con el JSON mínimo de la ficha): BASTA `pre`/`post`. Lo que falta
  de la música sale del JOB (`completar_musica`, en memoria, el JSON no se reescribe): `musica` = `job.json` `music`
  (relativa a `MUSIC/`) · `musica_lufs` = `job.json` `music_lufs` · `musica_post` = `edit/_musica_post.wav`. Sin `pre` y
  con sufijo mudo no hace falta música (ad4: ya no hay que poner `"musica": spine.wav` para que no falle). Test:
  scripts/verificar/test_prefijo_sufijo_musica.py.

Uso (orden):
  1. python scripts/componer/prefijo_sufijo.py <T> <p> --musica   # crea musica_post = musica[dur_pre:]  -> ponerla en job.json "music"
  2. python editar.py <T> <p> --desde build --hasta qa_subs       # (con la musica nueva)
  3. python scripts/componer/prefijo_sufijo.py <T> <p> --aplicar   # compone final.mp4 + corre timeline/ass dur_pre s + FUENTES
  4. python editar.py <T> <p> --desde cartel                       # cartel sobre el plano de apertura, fx, cierre
Idempotente: si `timeline.json` ya trae `prefijo_s`, --aplicar no toca final/timeline/ass (un rebuild lo borra y se vuelve a
aplicar) y sólo completa las fuentes que falten.
FUENTES (28-10, H67-SI cuerpo: falso «texto sobre cara» a 34,8 s): los gates comparan el entregable contra otras capas DEL MISMO
LARGO — `av_nosubs.mp4` (qa_caption_face), `video_concat.mp4`, `spine.wav` (aire_bloques) y las BASES a-roll puro
(`av_nosubs_prebroll.mp4`, `av_nosubs_prebroll_enc.mp4`, `_compose/av_nosubs_ORIGINAL.mp4`: texto_vs_cara_final y
bordes_broll; también pelo_aroll/cartel miden ahí en tiempo de SALIDA). `--aplicar` las compone con el MISMO prefijo/sufijo
POR DEFECTO (`--sin-fuentes` = no; `--fuentes` = sólo este paso). Idempotente POR DURACIÓN: la versión sin prefijo/sufijo
queda en `edit/_pre_prefijo/<nombre>` y se recompone sólo si la fuente NO dura ya respaldo + pre + post (antes el respaldo se
copiaba sólo si faltaba: tras un rebuild se componía desde el respaldo VIEJO). Una BASE que no dura lo del a-roll o es más
vieja que el `video_concat` del build NO se compone (sería una base de otro build: el gate la tomaría como buena y una cara
real se descartaría) — se avisa. Se conserva el orden de fechas entre fuentes y bases (split_aroll y base_pura lo leen).
Con PREFIJO las bases quedan en tiempo de SALIDA: re-correr split_aroll / recomponer_verdes / zoom_tramos sin rebuild parte de
ellas (como ya pasaba con av_nosubs) — la ruta es `editar.py --desde build` y volver a aplicar.
"""
import json, os, re, subprocess, sys, shutil, time
from pathlib import Path

DL = Path.home() / "Downloads"
EDIC = Path(__file__).resolve().parents[2]
MUSIC = EDIC / "MUSIC"
MUSICA_POST = "_musica_post.wav"   # 12-11: el nombre que ya usaban los editores (H74 ad1/ad3/ad5/ad6)
TOL = 0.1   # s: «dura lo mismo» (un par de cuadros + el redondeo del contenedor)
FUENTES = ("av_nosubs.mp4", "video_concat.mp4")      # siempre (como antes del 28-10)
BASES = ("av_nosubs_prebroll.mp4", "av_nosubs_prebroll_enc.mp4", "_compose/av_nosubs_ORIGINAL.mp4")   # 28-10: si existen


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


def completar_musica(cfg, edit):
    """12-11 (H74 ad1/ad5): completa EN MEMORIA lo que el JSON no trae de la música, desde `edit/job.json`; lo escrito a
    mano manda. `musica` = `music` del job (relativa a `MUSIC/`, como la lee el motor), `musica_lufs` = `music_lufs` del job,
    `musica_post` = `edit/_musica_post.wav`. -> [claves completadas]."""
    edit = Path(edit)
    try:
        job = json.loads((edit / "job.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        job = {}
    hecho = []
    m = str(job.get("music") or "").strip()
    if not cfg.get("musica") and m:
        p = Path(m) if Path(m).is_absolute() else MUSIC / m
        if p.name == MUSICA_POST and (cfg.get("pre") or {}).get("dur"):
            # el job ya apunta al RECORTE: sirve de original sólo si no hay prefijo (musica[0:] = la misma)
            raise SystemExit(f"!! {edit}: el job ya usa el recorte `{m}`; poné en prefijo_sufijo.json `musica` = la pista ORIGINAL")
        cfg["musica"] = str(p)
        hecho.append("musica")
    if "musica_lufs" not in cfg and job.get("music_lufs") is not None:
        cfg["musica_lufs"] = job["music_lufs"]
        hecho.append("musica_lufs")
    if not cfg.get("musica_post"):
        cfg["musica_post"] = str(edit / MUSICA_POST)
        hecho.append("musica_post")
    return hecho


def ganancias(cfg, pre, post):
    """dB a aplicar a la musica del prefijo y del sufijo, y al sfx (05-10: cada tramo mudo con su propio nivel)."""
    if not pre and not (post and post.get("musica")):
        return 0.0, 0.0, 0.0   # 12-11 (H74 ad4): ningún tramo lleva música (sufijo mudo) → no se mide ninguna pista
    if not cfg.get("musica") and not Path(cfg.get("musica_post", "")).is_file():
        raise SystemExit("!! prefijo/sufijo con música y sin pista: falta `music` en job.json o `musica` en prefijo_sufijo.json")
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


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def _compuesta(src, b, D, E):
    """¿`src` ya es su respaldo `b` + prefijo + sufijo? (por duración)"""
    if not b.exists():
        return False
    ds, db = dur(src), dur(b)
    return ds is not None and db is not None and abs(ds - (db + D + E)) <= TOL


def componer_fuentes(edit, cfg, pre, post, D, E):
    """28-10: compone con el MISMO prefijo/sufijo las fuentes y las bases a-roll puro que los gates comparan contra el
    entregable (ver la docstring, FUENTES). Devuelve 0, o 1 si falta algo imprescindible."""
    bak = edit / "_pre_prefijo"
    bak.mkdir(exist_ok=True)
    L0 = dur(bak / "final.mp4")
    if L0 is None:
        print("!! falta _pre_prefijo/final.mp4: primero --aplicar")
        return 1
    items = []      # [rel, src, respaldo, compuesta, mtime y duración de la versión SIN prefijo/sufijo]
    for rel in FUENTES + BASES:
        src = edit / rel
        if not src.exists():
            if rel in FUENTES:
                print(f"!! falta {rel}")
                return 1
            continue
        b = bak / Path(rel).name
        hecha = _compuesta(src, b, D, E)
        orig = b if hecha else src
        items.append([rel, src, b, hecha, orig.stat().st_mtime, dur(orig)])
    m_build = next(it[4] for it in items if it[0] == "video_concat.mp4")
    g, toc = None, []
    for it in sorted(items, key=lambda x: x[4]):
        rel, src, b, hecha, m0, d0 = it
        if hecha:
            print(f"= {rel}: ya compuesta ({dur(src):.3f} s)"
                  + (f"  ⚠ su respaldo dura {d0:.3f} s y el a-roll {L0:.3f} s: de OTRO build" if abs(d0 - L0) > TOL else ""))
            toc.append(it)
            continue
        if rel in BASES and (abs(d0 - L0) > TOL or m0 < m_build - 2):
            print(f"⚠ {rel}: NO se compone — " + (f"dura {d0:.3f} s y el a-roll {L0:.3f} s" if abs(d0 - L0) > TOL else
                  "es más vieja que el video_concat del build") + " (base de otro build: re-generarla del build actual)")
            continue
        if abs(d0 - L0) > TOL:
            print(f"⚠ {rel}: dura {d0:.3f} s y el a-roll {L0:.3f} s (se compone igual, como siempre)")
        if g is None:
            g = ganancias(cfg, pre, post)
        shutil.copy2(src, b)
        tmp = src.with_name(src.stem + ".tmp.mp4")
        compose(b, tmp, pre, post, cfg, D, E, *g)
        tmp.replace(src)
        print(f"OK {rel}: {d0:.3f} -> {dur(src):.3f} s")
        toc.append(it)
    # el MISMO orden de fechas que tenían (split_aroll: base más nueva que av_nosubs = no la pisa; base_pura: _enc vs prebroll)
    ahora = time.time()
    for k, it in enumerate(sorted(toc, key=lambda x: x[4])):
        os.utime(it[1], (ahora + k, ahora + k))
    sp, bs = edit / "spine.wav", bak / "spine.wav"
    if _compuesta(sp, bs, D, E):
        print(f"= spine.wav: ya compuesta ({dur(sp):.3f} s)")
    else:
        shutil.copy2(sp, bs)
        sh(["ffmpeg", "-y", "-v", "error", "-i", str(bs),
            "-af", f"adelay={int(D * 1000)}:all=1,apad=pad_dur={E}", "-c:a", "pcm_s16le", str(sp)])
        print(f"OK spine.wav: {dur(bs):.3f} -> {dur(sp):.3f} s")
    print(f"fuentes con prefijo {D:g} s + sufijo {E:g} s (en silencio salvo la música del cfg) · a-roll {L0:.3f} s")
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):   # 28-10: los avisos «⚠» revientan en cp1252 sin PYTHONUTF8 (revisión wf_49b1cd47)
        sys.stdout.reconfigure(encoding="utf-8")
    a =[x for x in sys.argv[1:] if not x.startswith("--")]
    flags = [x for x in sys.argv[1:] if x.startswith("--")]
    T, p = a[0], a[1]
    edit = _dlx(T, True) / p / "edit"
    cfg = json.load(open(edit / "prefijo_sufijo.json", encoding="utf-8"))
    pre, post = cfg.get("pre") or None, cfg.get("post") or None
    D = float(pre["dur"]) if pre else 0.0
    E = float(post["dur"]) if post else 0.0
    _compl = completar_musica(cfg, edit)   # 12-11: el JSON mínimo `{"post": {…}}` alcanza (lo demás sale del job)
    if _compl:
        print(f"   (del job.json: {', '.join(f'{k}={cfg[k]}' for k in _compl)})")

    if "--musica" in flags:
        if not cfg.get("musica"):
            sys.exit("!! --musica: sin pista (ni `musica` en prefijo_sufijo.json ni `music` en job.json)")
        out = Path(cfg["musica_post"])
        sh(["ffmpeg", "-y", "-v", "error", "-ss", str(D), "-i", cfg["musica"], "-c:a", "pcm_s16le", str(out)])
        print(f"musica_post -> {out} ({lufs(out):.1f} LUFS)  -> job.json \"music\": ruta de este archivo"
              + ("" if D else " (sin prefijo: es la misma pista; el job puede seguir con la original)"))
        return

    tl_p = edit / "timeline.json"
    tl = json.load(open(tl_p, encoding="utf-8"))

    if "--fuentes" in flags:
        # sólo las fuentes/bases (ver la docstring, FUENTES); --aplicar ya lo hace solo
        if "prefijo_s" not in tl:
            print("!! primero --aplicar")
            sys.exit(1)
        sys.exit(componer_fuentes(edit, cfg, pre, post, D, E))

    if "prefijo_s" in tl:  # (con pre ausente prefijo_s = 0: se mira la clave, no el valor)
        print(f"ya aplicado (prefijo_s={tl['prefijo_s']}): final/timeline/ass sin tocar")
        if "--sin-fuentes" not in flags:
            sys.exit(componer_fuentes(edit, cfg, pre, post, D, E))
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
    if "--sin-fuentes" not in flags:      # 28-10: las fuentes/bases de los gates, del MISMO largo (antes: paso aparte, olvidable)
        sys.exit(componer_fuentes(edit, cfg, pre, post, D, E))


if __name__ == "__main__":
    main()
