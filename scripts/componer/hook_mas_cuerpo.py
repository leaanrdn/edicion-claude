"""Hook (final_sinmusica) + CUERPO sin música, con UNA sola pista de música de punta a punta (H21, 10-10).

Uso:  python scripts/componer/hook_mas_cuerpo.py <PROYECTO> [adN ...] --cuerpo <mp4> --musica <pista> [--out-dir DIR]
  <PROYECTO> = ruta (FOUNDER/FOUNDER-H21 o absoluta). Sin adN = todos los que tengan edit/final_sinmusica.mp4.
28-10 (H66 #75, A6): `--cuerpo` = el ENTREGABLE del cuerpo editado SIN música (voz + SFX de b-roll/tinnitus); FRENA con un
  `final_sinmusica` (sólo voz: el completo perdía los SFX) o si la pieza del cuerpo trae canción (job.json / mezcla del último
  build). Los límites de voz del cuerpo se miden en su `final_sinmusica`. La canción del completo: `--musica` (en un HOOK
  FOUNDER es obligatoria; ya no se toma del `edit/job.json` del hook).
Pasos: hook = adN/edit/final_sinmusica.mp4 (voz FV4, sin música) + cuerpo (sin música: medir antes con aislar_voz --resto);
  ambos 1080x1920, 30 fps, setsar=1; costura = 0,185 s entre el fin audible del hook y la 1.ª palabra del cuerpo
  (se recortan los silencios de las dos puntas); voz de cada tramo a -14 LUFS; whoosh de apertura (Fast Whoosh 10 @0,05 s,
  vol 0,75: la apertura jamás se quita y final_sinmusica lo perdió); música de _edicion.json[adN].music a -32 LUFS,
  de 0 a fin, fade-out 1,2 s. Salida FINAL CLAUDE/<carpeta proyecto>-adN-completo.mp4. Imprime LUFS de voz/música/mezcla.
27-10: imprime `!! B-ROLL REPETIDO <clip>` si el completo repite un b-roll entre el hook y el cuerpo (json de edición de las
  dos piezas, clave de `broll_reuso_founder.py`); la pieza del cuerpo sale de la ruta/nombre del mp4 o de `--cuerpo-pieza <proy>/adN`.
28-10: `--musica` GANA sobre la música de _edicion.json / edit/job.json (aviso de una línea). El chequeo `!! MICRO-PLANO` de la
  costura, con luz, mide los cortes sobre la composición SIN la luz (la luz daba 2 «cortes» falsos: subida + apagado).
01-11 (H67-R3 ad5/ad6 -V2): `--hook <mp4>` = el hook sale de ESE mp4 (p. ej. `FINAL CLAUDE/<T>-adN-V2.mp4`), no de la V1: su
  video + `edit/spine_fv4.wav` (remux en una carpeta temporal; `edit/final_sinmusica.mp4` NO se toca; frena si la voz del mp4 no
  es la de spine_fv4) y sus SFX propios. Un solo adN (o se saca del nombre). Salida `<T>-adN-<SUF>-completo.mp4`: SUF = `--sufijo`
  o lo que sigue a `-adN-` en el nombre del hook; FRENA si ya existe (la V1 y su completo no se pisan nunca). `_musica.json` suma
  la fila `adN-<SUF>` sin borrar las otras.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DL = RAIZ.parent
MUSICA = RAIZ / "MUSIC"
WHOOSH = RAIZ / "SONIDOS" / "Fast Whoosh 10.WAV"
if str(RAIZ / "scripts" / "comun") not in sys.path:
    sys.path.append(str(RAIZ / "scripts" / "comun"))   # al final: no tapa a nadie
from costura import OBJETIVO as _COSTURA  # noqa: E402
GAP = _COSTURA["aparte"]   # 0,185 · 16-11: hook → cuerpo COMPARTIDO no es una réplica (la pausa de una ref PAUSADA no aplica)
FPS = 30
FADE_HOOK = 0.2         # --musica-cuerpo: fundido de salida del hook / de entrada de la música del cuerpo (s)
SIN_INSERT = False      # 19-10: --sin-insert = no re-pegar adN/edit/_insert_oido.json sobre el completo
IGNORAR_SINMUSICA_VIEJO = False   # 24-10 (B3): --ignorar-sinmusica-viejo
RELLENO_CRUDO = False   # 12-10 Leandro: costura sin relleno de crudo (ver armar); --relleno-crudo lo vuelve a prender
CUERPO_PIEZA = None     # 27-10: --cuerpo-pieza <proyecto>/adN (chequeo de B-ROLL REPETIDO hook + cuerpo)
CUERPO_VOZ = None       # 28-10: mp4 donde se miden los límites de voz del cuerpo (voz_del_cuerpo)
CORR_VOZ_MIN = 0.6      # 01-11 --hook: correlación mínima entre el audio del mp4 dado y edit/spine_fv4.wav (misma voz)
RESIDUO_SFX_MAX = 0.1   # 01-11 --hook: |hook − _sonido_broll_base| fuera de las ventanas de SFX / |base| (misma mezcla, −20 dB)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf8", errors="replace")
    if r.returncode:
        sys.exit("ERROR ffmpeg: " + r.stderr[-600:])
    return r.stderr


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def lufs(p, af=""):
    e = run(["ffmpeg", "-nostats", "-i", str(p)] + (["-af", af + ",ebur128"] if af else ["-af", "ebur128"]) + ["-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    return float(m[-1])


def voz_limites(p, d):
    """(primer sonido, último sonido) en s = primera/última racha de >= 30 ms con RMS (ventanas de 10 ms) > -40 dBFS, como
    energia_ventana.py. 18-10 (H39): antes silencedetect -38 dB, y ffmpeg 8.1 cierra el silencio final en el EOF
    (silence_end = fin del archivo) → «fin voz» = largo del hook y costura medida 0,000 s; tampoco veía los 0,06 s de aire
    del arranque del cuerpo FINDEANO (picos > -38 dB)."""
    import numpy as np
    x, w = pcm(p), 480
    n = len(x) // w
    if n < 3:
        return 0.0, d
    db = 20 * np.log10(np.sqrt(np.mean(x[: n * w].reshape(n, w) ** 2, axis=1)) + 1e-9)
    m = db > -40
    on = np.nonzero(m[:-2] & m[1:-1] & m[2:])[0]
    if not len(on):
        return 0.0, d
    return on[0] * w / 48000, min(d, (on[-1] + 3) * w / 48000)


def pcm(p, t0=0.0, dur=None):
    import numpy as np
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-i", str(p), "-vn", "-ac", "1", "-ar", "48000"]
    if dur:
        cmd += ["-t", f"{dur:.4f}"]
    r = subprocess.run(cmd + ["-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def residuo_fuera_sfx(e, b, sonidos, sr=48000):
    """01-11: |e − b| / |b| (RMS) FUERA de las ventanas de SFX: ~0 si `e` es la mezcla de `b` + los SFX (mismo render)."""
    import numpy as np
    n = min(len(e), len(b))
    m = np.ones(n, bool)
    for x in sonidos:
        m[int(x["t0"] * sr):min(n, int(x["t1"] * sr))] = False
    if m.sum() < sr // 2:
        return 1.0
    d, bb = (e[:n] - b[:n])[m], b[:n][m]
    return float(np.sqrt(np.mean(d ** 2)) / (np.sqrt(np.mean(bb ** 2)) + 1e-9))


def sfx_propios(proy, ad, tmp, gain_voz_nueva, hook_dado=None):
    """SFX propios del hook (tinnitus bajo b-roll, ambiente) = entregable - base de sonido_broll, sólo en sus ventanas.
    Escalado por (voz nueva / voz del entregable) para conservar su nivel relativo a la voz. None si no hay.
    01-11 (`--hook`): el entregable es el mp4 DADO y nada más; vale si coincide [tamaño, mtime_ns] con «salida» o si su audio
    es la base + los SFX (residuo fuera de las ventanas < RESIDUO_SFX_MAX: una copia de entregar.py cambia el mtime)."""
    info = proy / ad / "edit" / "_sonido_broll.json"
    base = proy / ad / "edit" / "_sonido_broll_base.mp4"
    ent = DL / "FINAL CLAUDE" / f"{proy.name}-{ad}.mp4"
    if not (info.exists() and base.exists()):
        return None
    inf = json.loads(info.read_text(encoding="utf8"))
    sonidos = inf.get("sonidos", [])
    if not sonidos:
        return None
    if hook_dado:
        ent = Path(hook_dado)
        st = ent.stat()
        if [st.st_size, st.st_mtime_ns] != inf.get("salida"):
            r_ = residuo_fuera_sfx(pcm(ent), pcm(base), sonidos)
            if r_ > RESIDUO_SFX_MAX:
                print(f"   !! {ad}: SFX propios ({', '.join(x['tipo'] for x in sonidos)}) en _sonido_broll.json pero {ent.name} NO es "
                      f"la base + esos SFX (residuo {r_:.2f} > {RESIDUO_SFX_MAX}) → el completo sale SIN esos sonidos")
                return None
            print(f"   sfx propios: {ent.name} = _sonido_broll_base + SFX (residuo {r_:.3f}; mtime distinto del informe)")
        return _sfx_de(proy, ad, ent, base, sonidos, tmp, gain_voz_nueva)
    # 18-10 (H39 ad7-v2): el tono puede vivir en una VERSIÓN nueva (lo entregado no se pisa) → el mp4 que sonido_broll
    # mezcló es el que coincide con «salida» [tamaño, mtime_ns] de su informe, no siempre el espejo de la raíz
    cands = [ent, *sorted((DL / "FINAL CLAUDE" / proy.name).rglob(f"*-{ad}*.mp4"))]
    # 24-10 (H61-v2): la versión nueva vive en una carpeta HERMANA (`_edicion.json[adN].entrega` = …-V2/); sin esto el
    # completo salía SIN el tono (medido: 4 kHz −23,8 dB en el hook → −39,5 en el completo) y avisaba «ninguno».
    try:
        e_dir = (json.loads((proy / "_edicion.json").read_text(encoding="utf8")).get(ad) or {}).get("entrega")
        if e_dir:
            cands += sorted(Path(e_dir).glob(f"*-{ad}*.mp4"))
    except Exception:
        pass
    hallado = False
    for q in cands:
        try:
            st = q.stat()
        except OSError:
            continue
        if [st.st_size, st.st_mtime_ns] == inf.get("salida"):
            ent, hallado = q, True
            break
    if inf.get("salida") and not hallado:
        print(f"   !! {ad}: SFX propios ({', '.join(x['tipo'] for x in sonidos)}) en _sonido_broll.json pero NO encuentro el "
              f"entregable que mezcló sonido_broll (salida {inf.get('salida')}) → el completo sale SIN esos sonidos")
        return None
    if not ent.exists():
        return None
    return _sfx_de(proy, ad, ent, base, sonidos, tmp, gain_voz_nueva)


def _sfx_de(proy, ad, ent, base, sonidos, tmp, gain_voz_nueva):
    """(wav de los SFX propios = (ent − base) en sus ventanas, escalados a la voz nueva, [(tipo, t0, t1)])."""
    import numpy as np
    from scipy.signal import correlate
    print(f"   sfx propios del hook desde {ent.name}")
    e, b = pcm(ent), pcm(base)
    n = min(len(e), len(b))
    e, b = e[:n], b[:n]
    spine = pcm(proy / ad / "edit" / "spine_fv4.wav")
    spine = np.pad(spine, (0, max(0, n + 4000 - len(spine))))
    d = 8
    c = correlate(e[::d], spine[:n][::d], mode="full", method="fft")
    lag = int(np.clip((c.argmax() - (len(e[::d]) - 1)) * d, -3000, 3000))
    vv = np.roll(spine, lag)[:n]
    gv = float(np.dot(vv, e) / np.dot(vv, vv))      # ganancia de la voz en el entregable
    s = gain_voz_nueva / gv
    out = np.zeros(n)
    for x in sonidos:
        i0, i1 = int(x["t0"] * 48000), min(n, int(x["t1"] * 48000))
        out[i0:i1] = (e - b)[i0:i1] * s
    w = tmp / "sfx_propios.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", str(w)],
                   input=out.astype(np.float32).tobytes(), check=True)
    return w, [(x["tipo"], x["t0"], x["t1"]) for x in sonidos]


def cola_real(proy, ad):
    """(crudo, ini_cola, disponible) = cuadros reales del crudo DESPUÉS del fin de la toma usada (espejados)."""
    t = json.loads((proy / ad / "_tomas.json").read_text(encoding="utf8"))
    crudo = Path(t["crudo"])
    fin = t["tramos"][-1]["fin"]
    # 10-10 (H22 ad4): partir del FIN REAL de la última toma del hook (timeline takes[-1].a1, tiempo del clip, + `ini` de su
    # tramo), NO del `fin` del tramo: éste queda ~0,1 s después y la cola saltaba esos cuadros (salto de pose hook→cola)
    try:
        tk = json.loads((proy / ad / "edit" / "timeline.json").read_text(encoding="utf8"))["takes"][-1]
        tr = next(x for x in t["tramos"] if x.get("clip") == tk.get("file"))
        fin = tr["ini"] + float(tk["a1"])
    except (OSError, KeyError, StopIteration, ValueError, TypeError):
        pass
    return crudo, fin + 0.02, dur(crudo) - fin - 0.02


def grade_de(proy, ad):
    """filtro de color del a-roll del build (`grade` del job; default de build.py) con coma final, para que los cuadros crudos
    de la cola tengan el MISMO color que el hook (sin él la cola salta de brillo/contraste)."""
    try:
        g = json.loads((proy / ad / "edit" / "job.json").read_text(encoding="utf8")).get("grade", "eq=contrast=1.05:saturation=1.06:brightness=0.006")
    except (OSError, ValueError):
        g = "eq=contrast=1.05:saturation=1.06:brightness=0.006"
    return f"{g}," if g else ""


def cola_split(proy, ad, crudo, c0, n, tmp):
    """→ mp4 de `n` cuadros (1080x1920, 30 fps) = la COLA del hook en su último plano SPLIT: a-roll arriba (cuadros reales del
    crudo tras la toma, volteados si la toma lo está) + b-roll abajo (el mismo clip, siguiendo donde quedó), con la costura en
    degradé de split_aroll. Se corre `split_aroll.py --ventana` en una carpeta temporal con la base del hook EXTENDIDA con esos
    cuadros y el último plano alargado n cuadros (mismos filtros/codificador que el render del hook)."""
    edit = proy / ad / "edit"
    sj = json.loads((edit / "split.json").read_text(encoding="utf8"))
    base = edit / "av_nosubs_prebroll.mp4"
    if not base.exists():
        sys.exit("falta av_nosubs_prebroll.mp4")
    nb = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", str(base)], capture_output=True, text=True).stdout.strip().rstrip(",") or 0)
    flip = (proy / ad / "_volteado.json").exists()
    E = tmp / "cola_split" / "edit"
    E.mkdir(parents=True, exist_ok=True)
    norm = f"scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},format=yuv420p"
    normg = f"scale=1080:1920:flags=lanczos,{grade_de(proy, ad)}setsar=1,fps={FPS},format=yuv420p"   # la base ya trae el grade
    run(["ffmpeg", "-y", "-v", "error", "-i", str(base), "-ss", f"{c0:.4f}", "-i", str(crudo), "-filter_complex",
         f"[0:v]trim=end_frame={nb},setpts=PTS-STARTPTS,{norm}[a];"
         f"[1:v]{'hflip,' if flip else ''}trim=end_frame={n},setpts=PTS-STARTPTS,{normg}[b];[a][b]concat=n=2:v=1:a=0[v]",
         "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an",
         str(E / "av_nosubs_prebroll.mp4")])
    pl = sj["planos"]
    ult = pl[-1]
    f0 = round(ult["t0"] * FPS)
    ult["t1"] = round((nb + n) / FPS, 4)
    for p in pl:      # rutas relativas → absolutas (la carpeta temporal no es la pieza)
        c = Path(p["clip"])
        if not c.is_absolute():
            p["clip"] = str((proy / ad / c).resolve())
    (E / "split.json").write_text(json.dumps(sj, ensure_ascii=False), encoding="utf8")
    for aux in ("_cabeza_cuello.json", "anclas.json"):   # 20-10: split clip_arriba con delta auto lee _cabeza_cuello.json de su edit/
        if (edit / aux).exists():
            shutil.copy2(edit / aux, E / aux)
    salida = tmp / "cola_split" / "ventana.mp4"
    r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "componer" / "split_aroll.py"), str(E), "--ventana", str(f0), str(nb + n),
                        "--salida", str(salida)], capture_output=True, text=True, encoding="utf8", errors="replace")
    if r.returncode or not salida.exists():
        sys.exit((r.stdout + r.stderr)[-500:])
    if "estira" in r.stdout:
        sys.exit("el b-roll del split no tiene material para la cola (split_aroll lo estiraría): " + r.stdout.strip()[-200:])
    out = tmp / "cola_split.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(salida), "-vf", f"trim=start_frame={nb - f0}:end_frame={nb - f0 + n},setpts=PTS-STARTPTS",
         "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an", str(out)])
    return out


PIP_AUSENTE = []
TMPS = []      # 13-10: carpetas temporales de cada ad (~50-70 MB); main las borra al terminar el ad (disco al 99,9 % en H31)

_MEM_PAT = ("openblas", "memory allocation", "memoryerror", "insufficient memory", "cannot allocate", "out of memory",
            "numpy.core._exceptions", "arrayMemoryError".lower(), "unable to allocate", "not enough memory")


def cola_o_abortar(nombre, fn, *args):
    """11-10 (H22 ad3): si la cola (pip/split) falla NO se cae al crudo (= micro-plano de ~0,2 s en la costura): se ABORTA
    con rc != 0 sin escribir el completo. Si el error parece de MEMORIA (numpy/OpenBLAS/ffmpeg con 3-4 agentes + rembg)
    se avisa claro y se reintenta UNA vez tras una pausa."""
    import time
    for intento in (1, 2):
        try:
            return fn(*args)
        except SystemExit as ex:
            msg = str(ex)
            mem = any(m in msg.lower() for m in _MEM_PAT)
            if mem and intento == 1:
                print(f"  !! SIN MEMORIA ({nombre}): reintento una vez en 30 s · {msg[-200:]!r}")
                time.sleep(30)
                continue
            if mem:
                sys.exit(f"!! SIN MEMORIA: reintentar con menos agentes. La {nombre} falló dos veces; NO se escribió el completo. {msg[-300:]}")
            sys.exit(f"!! {nombre} falló: NO se escribió el completo (caer al crudo dejaría un micro-plano en la costura). {msg[-400:]}")


def cola_pip(proy, ad, crudo, c0, n, tmp):
    """→ mp4 de `n` cuadros = la COLA del hook cuando termina en PIP CROMA (compose.json: Gonza recortado RVM+SAM sobre un fondo de
    b-roll). Sin tocar nada de la pieza: carpeta temporal con `video_concat` EXTENDIDO con `n` cuadros reales del crudo (volteados
    si la toma lo está, con el `grade`), la alfa/frente EXTENDIDAS con el MISMO recortador (`matte_matanyone.py`, default RVM+SAM)
    corrido SÓLO sobre ~1 s de calentamiento + los `n` cuadros, `compose.json` con los inserts/pips alargados (el b-roll de fondo
    sigue con sus propios cuadros) y `marco_pip.py` (la misma geometría de pip) → se toman los últimos `n` cuadros."""
    edit = proy / ad / "edit"
    C = json.loads((edit / "compose.json").read_text(encoding="utf8"))
    vc = edit / "video_concat.mp4"
    nb = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", str(vc)], capture_output=True, text=True).stdout.strip().rstrip(",") or 0)
    flip = (proy / ad / "_volteado.json").exists()
    E = tmp / "cola_pip" / "edit"
    (E / "_compose").mkdir(parents=True, exist_ok=True)
    norm = f"scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},format=yuv420p"
    normg = f"scale=1080:1920:flags=lanczos,{grade_de(proy, ad)}setsar=1,fps={FPS},format=yuv420p"
    enc = ["-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
    cola = tmp / "cola_pip" / "cola.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{c0:.4f}", "-i", str(crudo), "-vf",
         f"{'hflip,' if flip else ''}trim=end_frame={n},setpts=PTS-STARTPTS,{normg}", *enc, str(cola)])
    # 1) video_concat extendido
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vc), "-i", str(cola), "-filter_complex",
         f"[0:v]trim=end_frame={nb},setpts=PTS-STARTPTS,{norm}[a];[1:v]{norm}[b];[a][b]concat=n=2:v=1:a=0[v]", "-map", "[v]", *enc,
         str(E / "video_concat.mp4")])
    # 2) recorte (alfa + frente) de la ventana de calentamiento + cola, con el recortador estándar; sólo esos cuadros
    ven = min(nb, FPS)
    win = tmp / "cola_pip" / "ventana.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(E / "video_concat.mp4"), "-vf",
         f"trim=start_frame={nb - ven}:end_frame={nb + n},setpts=PTS-STARTPTS", *enc, str(win)])
    mm = tmp / "cola_pip" / "mm"
    mm.mkdir(exist_ok=True)
    py = RAIZ / ".venv-matanyone" / "env" / "Scripts" / "python.exe"
    r = subprocess.run([str(py if py.exists() else sys.executable), str(RAIZ / "scripts" / "componer" / "matte_matanyone.py"), str(win),
                        "--out", str(mm)], capture_output=True, text=True, encoding="utf8", errors="replace")
    alfa_w, fre_w = mm / "ventana_alfa.mp4", mm / "ventana_frente.mp4"
    if r.returncode or not (alfa_w.exists() and fre_w.exists()):
        sys.exit("recorte de la cola falló: " + (r.stdout + r.stderr)[-400:])
    # 3) alfa/frente completos = los de la pieza + los n cuadros nuevos
    for nom, nuevo in (("alfa", alfa_w), ("frente", fre_w)):
        orig = edit / "_compose" / f"video_concat_{nom}.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(orig), "-i", str(nuevo), "-filter_complex",
             f"[0:v]trim=end_frame={nb},setpts=PTS-STARTPTS,format=yuv420p[a];"
             f"[1:v]trim=start_frame={ven}:end_frame={ven + n},setpts=PTS-STARTPTS,scale=1080:1920,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]",
             "-map", "[v]", *enc, str(E / "_compose" / f"video_concat_{nom}.mp4")])
    # 3b) 11-10 (H22 ad2, pip ESQUINA): la máscara del pip puede ser OTRO archivo (`_compose/alfa_esquina.mp4` = la alfa YA
    # recortada al `crop` del pip): se extiende con los cuadros nuevos de la alfa recortados con ese mismo crop. Lo mismo para un
    # `src` que no sea video_concat_frente.
    for p_ in C.get("pips", []):
        x_, y_, w_, h_ = p_["crop"]
        for k_, base_n, nuevo in (("mask", "video_concat_alfa.mp4", alfa_w), ("src", "video_concat_frente.mp4", fre_w)):
            if k_ not in p_ or Path(p_[k_]).name == base_n:
                continue
            o_ = Path(p_[k_])
            o_ = o_ if o_.is_absolute() else (edit / o_)
            ancho_o = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=height", "-of", "csv=p=0",
                                          str(o_)], capture_output=True, text=True).stdout.strip().rstrip(",") or 0)
            # el archivo ya viene recortado al crop (alto = h del crop) o es de cuadro entero
            rec = f"crop={w_}:{h_}:{x_}:{y_}," if (k_ == "mask" and ancho_o == h_ and h_ != 1920) else ""
            dest = E / "_compose" / o_.name
            run(["ffmpeg", "-y", "-v", "error", "-i", str(o_), "-i", str(nuevo), "-filter_complex",
                 f"[0:v]trim=end_frame={nb},setpts=PTS-STARTPTS,format=yuv420p[a];"
                 f"[1:v]trim=start_frame={ven}:end_frame={ven + n},setpts=PTS-STARTPTS,scale=1080:1920,{rec}format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]",
                 "-map", "[v]", *enc, str(dest)])
            p_[k_] = "_compose/" + o_.name
    # 4) compose.json con los tramos que llegan al fin alargados (el fondo sigue con sus cuadros: se exige material)
    fin_nuevo = round((nb + n) / FPS, 4)
    for it in C.get("inserts", []) + C.get("pips", []):
        if it.get("t1", 0) >= nb / FPS - 0.06:
            if "src" in it and not it.get("loop") and "mask" not in it and "key" not in it:   # fondo b-roll
                s = Path(it["src"])
                s = s if s.is_absolute() else (edit / s)
                if dur(s) + 0.02 < it.get("src_t0", 0) + (fin_nuevo - it["t0"]):
                    sys.exit(f"el fondo {s.name} no tiene material para la cola ({dur(s):.2f} s)")
            it["t1"] = fin_nuevo
    for it in C.get("pips", []):
        for k_ in ("src", "mask"):
            if k_ in it:
                q = Path(it[k_])
                it[k_] = str(q if q.is_absolute() else (E / q))
    # 11-10 (H22 ad6): chequeo de PRESENCIA del pip en la cola, medido en la MÁSCARA que usa marco_pip (no en diferencias de cuadros):
    # alfa media de los `n` cuadros de la cola vs los 6 últimos del hook; < 50 % = el pip desaparece en la costura.
    PIP_AUSENTE.clear()
    try:
        import numpy as np
        for k_i, p_ in enumerate(C.get("pips", [])):
            if "mask" not in p_ or p_.get("t1", 0) < fin_nuevo - 0.01:
                continue
            r_ = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p_["mask"]), "-vf", "scale=108:192,format=gray", "-f", "rawvideo", "-"],
                                capture_output=True)
            m_ = np.frombuffer(r_.stdout, np.uint8).reshape(-1, 192, 108).astype(float).mean(axis=(1, 2))
            if len(m_) >= nb + n and nb >= 6:
                hook_ = m_[nb - 6:nb].mean()
                cola_ = m_[nb:nb + n].mean()
                ok_ = hook_ < 1 or cola_ >= 0.5 * hook_
                print(f"  presencia del pip #{k_i + 1} en la cola: alfa media hook {hook_:.0f} → cola {cola_:.0f} (/255) · "
                      + ("OK" if ok_ else "!! PIP AUSENTE"))
                if not ok_:
                    PIP_AUSENTE.append((k_i + 1, hook_, cola_))
    except Exception as ex:  # noqa: BLE001
        if isinstance(ex, MemoryError) or any(m in str(ex).lower() for m in _MEM_PAT):
            sys.exit(f"chequeo de presencia del pip sin memoria ({type(ex).__name__}: {ex})")   # → cola_o_abortar reintenta/aborta
        print(f"  ⚠ chequeo de presencia del pip no corrió ({type(ex).__name__}: {ex})")
    (E / "compose.json").write_text(json.dumps(C, ensure_ascii=False), encoding="utf8")
    J = json.loads((edit / "job.json").read_text(encoding="utf8"))
    J["root"] = str(E)
    (E / "job.json").write_text(json.dumps(J, ensure_ascii=False), encoding="utf8")
    sp = edit / "spine.wav"
    D = fin_nuevo
    run(["ffmpeg", "-y", "-v", "error", "-i", str(sp), "-af", f"apad=whole_dur={D + 0.5:.3f}", "-t", f"{D + 0.5:.3f}", str(E / "spine.wav")])
    for f_ in ("_textura.png",):
        if (edit / f_).exists():
            shutil_copy(edit / f_, E / f_)
    r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "componer" / "marco_pip.py"), str(E)],
                       capture_output=True, text=True, encoding="utf8", errors="replace")
    vid = E / "_compose" / "video.mp4"
    if r.returncode or not vid.exists():
        sys.exit("marco_pip de la cola falló: " + (r.stdout + r.stderr)[-400:])
    out = tmp / "cola_pip.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vid), "-vf", f"trim=start_frame={nb}:end_frame={nb + n},setpts=PTS-STARTPTS",
         "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an", str(out)])
    return out


def shutil_copy(a, b):
    import shutil
    shutil.copy2(a, b)


MUSICA_DADA = None      # --musica: 28-10 GANA sobre _edicion.json / edit/job.json (antes sólo si ninguno la traía)


def _tipo_founder(proy):
    sys.path.insert(0, str(RAIZ / "scripts"))
    from comun.tipo_pieza import tipo_founder
    return tipo_founder(proy)


def musica_de(proy, ad):
    # 28-10 (H66 errores A6): ya NO se cae al `edit/job.json` del hook (un hook suelto va SIN música: lo que traiga su job es
    # el default del armado, no la canción del completo) y en un HOOK FOUNDER (`tipo_pieza`) tampoco vale `_edicion.json`
    # (Cfg lo fuerza a «»): la canción del completo se da con --musica.
    tipo = _tipo_founder(proy)
    m = None if tipo else (json.loads((proy / "_edicion.json").read_text(encoding="utf8")).get(ad) or {}).get("music")
    de = "_edicion.json"
    # 28-10 (H66-R1 ad1 salió con la canción del ad3): lo EXPLÍCITO gana. El json del hook no se toca (los hooks van SIN
    # música; escribirla ahí haría que un re-render del hook la gane): --musica pisa lo que traiga, con un aviso de una línea.
    if MUSICA_DADA:
        if m and Path(m).name != Path(MUSICA_DADA).name:
            print(f"  ⚠ {ad}: --musica ({MUSICA_DADA}) PISA la de {de} ({m})")
        else:
            print(f"  {ad}: musica de --musica ({MUSICA_DADA})")
        m = MUSICA_DADA
    if not m:
        job = proy / ad / "edit" / "job.json"
        try:
            jm = json.loads(job.read_text(encoding="utf8")).get("music") if job.exists() else None
        except Exception:  # noqa: BLE001
            jm = None
        sys.exit(f"{ad}: falta la canción del completo → --musica <pista relativa a MUSIC/>"
                 + (" (HOOK FOUNDER suelto: va SIN música; la del completo sólo con --musica)" if tipo
                    else " (sin 'music' en _edicion.json)")
                 + (f" · su edit/job.json trae {jm!r}: desde el 28-10 ya NO se toma de ahí" if jm else ""))
    p = MUSICA / m
    # 28-10: sólo el nombre → primero la de monton/ (el pool): `MUSIC/Funky Day.WAV` = 46 s recuperada, `monton/` = 115 s
    if Path(m).parent == Path(".") and (MUSICA / "monton" / m).exists():
        p = MUSICA / "monton" / m
    if not p.exists():
        c = sorted(MUSICA.rglob(Path(m).name), key=lambda q: (q.parent.name != "monton", len(q.parts), str(q)))
        if not c:
            sys.exit(f"{ad}: música no encontrada: {m}")
        p = c[0]
    return p


def aire_final_hook(proy, ad):
    """segundos de silencio que el hook conserva tras su última palabra (_edicion.json[adN].aire_final_hook) o None."""
    try:
        v = json.loads((proy / "_edicion.json").read_text(encoding="utf8"))[ad].get("aire_final_hook")
    except (OSError, ValueError, KeyError, AttributeError):
        return None
    return float(v) if v else None


def post_fx_declarado(proy, ad):
    """24-10 (B3): ¿`_edicion.json[adN].post_fx` declara pasos? Si sí, el entregable (y su remux `final_sinmusica`) YA los trae."""
    try:
        v = json.loads((proy / "_edicion.json").read_text(encoding="utf8")).get(ad, {}).get("post_fx")
    except (OSError, ValueError, AttributeError):
        return False
    return bool(v)


def frenar_si_sinmusica_viejo(proy, ad, hook):
    """24-10 (B3, § G): el hook sale de `edit/final_sinmusica.mp4` (remux del entregable). Si el entregable es MÁS NUEVO el hook
    saldría con el video viejo (ad1 H63-V2: final_sinmusica 13:09 vs entregable 13:17) y nada avisaba. 01-11: si falta o está viejo
    lo REGENERA solo (`final_sinmusica.py --out <entregable>`); frena con el comando sólo si sigue viejo."""
    if IGNORAR_SINMUSICA_VIEJO:
        return
    try:
        sys.path.insert(0, str(RAIZ))
        import editar
        ent = editar.entregable(proy, ad, editar.Cfg(proy))[0]
    except Exception as ex:  # noqa: BLE001
        print(f"  (no pude resolver el entregable de {ad} para chequear final_sinmusica: {type(ex).__name__}); se sigue)")
        return
    if ent.exists() and (not hook.exists() or hook.stat().st_mtime < ent.stat().st_mtime):
        # 01-11 (H66 R4 ad2): antes FRENABA y pedía el comando a mano (tras `editar.py --hasta fx`). `final_sinmusica.py` es un remux
        # de segundos e idempotente → se lo pide SOLO; frena únicamente si después sigue viejo (ffmpeg falló / no es FOUNDER).
        print(f"  {ad}: {hook.name} más viejo que el entregable ({ent.name}) → se regenera (final_sinmusica.py)")
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "componer" / "final_sinmusica.py"), str(proy), ad, "--out", str(ent)],
                           capture_output=True, text=True, encoding="utf8", errors="replace")
        print("   " + ((r.stdout or "") + (r.stderr or "")).strip()[-400:])
    if ent.exists() and hook.exists() and hook.stat().st_mtime >= ent.stat().st_mtime:
        return
    if ent.exists():
        sys.exit(f"{ad}: ⛔ {hook.name} es MÁS VIEJO que el entregable ({ent.name}) y no se pudo regenerar: el hook saldría con el video anterior.\n"
                 f"   Regeneralo: python scripts/componer/final_sinmusica.py {proy.name} {ad} --out \"{ent}\"   (o editar.py {proy.name} {ad} --solo cierre)\n"
                 f"   (si de verdad querés el viejo: --ignorar-sinmusica-viejo)")


def pieza_del_cuerpo(cuerpo, dada=None):
    """-> (carpeta del proyecto, 'adN') de la pieza que hizo el mp4 del cuerpo, o None. `dada` = «<proyecto>/adN» o «<ruta>/adN»
    (`--cuerpo-pieza`). Si no: el adN de la ruta (`<proy>/adN/edit/…mp4`) o el nombre del entregado de FINAL CLAUDE
    (`<proy>-adN[…].mp4` → Downloads/FOUNDER/<proy>, Downloads/<proy> o tanda_nombre)."""
    pz_re = re.compile(r"^adh?\d+$", re.I)
    if dada:
        p = Path(dada)
        p = p if p.is_absolute() else DL / p
        return (p.parent, p.name.lower()) if pz_re.match(p.name) and p.is_dir() else None
    c = Path(cuerpo).resolve()
    for par in c.parents:
        if pz_re.match(par.name) and (par / "edit").is_dir():
            return par.parent, par.name.lower()
    m = re.match(r"^(.+?)-(adh?\d+)(?:[-_ .].*)?$", c.stem, re.I)
    if not m:
        return None
    nom, pz = m.group(1), m.group(2).lower()
    cands = [DL / "FOUNDER" / nom, DL / nom]
    try:
        sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
        import tanda_nombre as _TN
        cands.append(Path(_TN.dl_dir(nom)))
    except Exception:  # noqa: BLE001
        pass
    for d in cands:
        if (d / pz / "edit").is_dir():
            return d, pz
    return None


def cuerpo_no_apto(cuerpo, cuerpo_pieza=None):
    """28-10 (H66 #75 / A6): `--cuerpo` = el ENTREGABLE del cuerpo (voz + SFX de b-roll/tinnitus, SIN música). -> None si
    sirve; si no, el motivo con el comando. Frena (a) un «sin música» (`final_sinmusica` = sólo la VOZ: los 6 completos H66
    salieron sin los SFX del cuerpo) y (b) un cuerpo con canción mezclada (`musica_registro.cancion_mezclada` de su pieza):
    se sumaría a la del completo (dos canciones)."""
    c = Path(cuerpo)
    if "sinmusica" in re.sub(r"[\s_-]", "", c.stem.lower()):
        return (f"--cuerpo {c.name} es un «sin música» (sólo la VOZ): el completo saldría SIN los SFX del cuerpo (#75). "
                f"Pasá el ENTREGABLE del cuerpo editado SIN música (FINAL CLAUDE/…/<cuerpo>-adN.mp4).")
    pc = pieza_del_cuerpo(c, cuerpo_pieza)
    if not pc:
        return (f"no ubiqué la pieza (adN) del cuerpo {c.name}: no puedo comprobar que venga SIN música → "
                f"--cuerpo-pieza <proyecto>/adN")
    sys.path.insert(0, str(RAIZ / "scripts" / "componer"))
    import musica_registro as MR
    can, de = MR.cancion_mezclada(pc[0] / pc[1] / "edit")
    if can:
        return (f"el cuerpo {pc[0].name} {pc[1]} trae canción ({can} en {de}): con la del completo serían DOS. "
                f"Re-renderizalo SIN música: python editar.py {pc[0].name} {pc[1]} --desde build (cuerpo suelto = sin música, 28-10)")
    return None


def voz_del_cuerpo(cuerpo, cuerpo_pieza=None):
    """28-10: el mp4 donde se MIDEN los límites de voz del cuerpo = su `edit/final_sinmusica.mp4` (misma voz, sin SFX) si dura
    lo mismo y no es más viejo; con el entregable (voz + SFX) un whoosh/ambiente en una punta correría la costura."""
    pc = pieza_del_cuerpo(cuerpo, cuerpo_pieza)
    f = pc[0] / pc[1] / "edit" / "final_sinmusica.mp4" if pc else None
    if f and f.exists() and f.stat().st_mtime >= Path(cuerpo).stat().st_mtime - 1 and abs(dur(f) - dur(cuerpo)) <= 0.05:
        return f
    print(f"  ⚠ límites de voz del cuerpo medidos en el entregable (sin final_sinmusica al día de {Path(cuerpo).name}): "
          f"un SFX en las puntas puede correr la costura")
    return Path(cuerpo)


def broll_repetido(proy, ad, cuerpo, cuerpo_pieza=None):
    """27-10 (Leandro, reglas/BROLL.md: jamás el mismo b-roll dos veces en un video): ¿el COMPLETO (hook + cuerpo) repite un
    clip? Clips = los de los json de edición (compose/split/job/storyboard) de la pieza del hook y de la del cuerpo, con el
    índice y la clave de `broll_reuso_founder.py` (`reunir_entregados()` + `stem()`: una copia o el mismo stock por ID = el
    mismo clip; pizarra/placas/endcard/a-roll no cuentan). Imprime `!! B-ROLL REPETIDO <clip>` por cada uno.
    -> lista de stems repetidos, o None si no se pudo ubicar la pieza del cuerpo."""
    sys.path.insert(0, str(RAIZ / "scripts" / "banco"))
    import broll_reuso_founder as BRF
    pc = pieza_del_cuerpo(cuerpo, cuerpo_pieza)
    if not pc:
        print(f"  ⚠ {ad}: no ubiqué la pieza (adN) del cuerpo {Path(cuerpo).name} → el chequeo de B-ROLL REPETIDO no corrió "
              f"(pasá --cuerpo-pieza <proyecto>/adN)")
        return None
    uso = BRF.reunir_entregados()

    def clips(pdir, pz):
        pr, out = BRF.proy_rel(pdir), {}
        for st, v in uso.items():
            for (p_, z, f, r) in v:
                if p_ == pr and z == pz and f in BRF.JSONS_ED:
                    out.setdefault(st, set()).add(r)
        if not out:      # pieza fuera del índice (carpeta que reunir_entregados no recorre): los mismos json, leídos directo
            for fn in BRF.JSONS_ED:
                j = Path(pdir) / pz / "edit" / fn
                if j.is_file():
                    refs = []
                    try:
                        BRF.refs_json(json.loads(j.read_text(encoding="utf8")), refs)
                    except Exception:  # noqa: BLE001
                        continue
                    for r in refs:
                        if BRF.es_broll(r):
                            out.setdefault(BRF.stem(r), set()).add(r)
        return out

    ch, cc = clips(proy, ad.lower()), clips(pc[0], pc[1])
    rep = sorted(set(ch) & set(cc))
    # 07-11 (Leandro: en las RÉPLICAS, donde la ref reusa/espeja/arma un mosaico con un clip, la edición hace lo mismo): un
    # clip que el hook o el cuerpo DECLARA con `reuso_ref` pasa y se lista; sin la declaración se sigue marcando.
    dec = (BRF.declarados_pieza(proy, ad.lower()) | BRF.declarados_pieza(pc[0], pc[1])) if hasattr(BRF, "declarados_pieza") else set()
    for st in [s for s in rep if s in dec]:
        print(f"  reuso como la ref: {st} (hook {ad} · cuerpo {pc[0].name} {pc[1]}; `reuso_ref` declarado)")
    rep = [s for s in rep if s not in dec]
    for st in rep:
        print(f"  !! B-ROLL REPETIDO {st}  (hook {ad}: {sorted(ch[st])[0]} · cuerpo {pc[0].name} {pc[1]}: "
              f"{sorted(cc[st])[0]}) — el completo muestra el mismo clip dos veces; NO entregar (cambiar el del hook)")
    if not rep:
        print(f"  b-roll del completo {ad}: hook {len(ch)} + cuerpo {len(cc)} ({pc[0].name} {pc[1]}) clips, ninguno repetido · OK")
    return rep


def ad_de_hook(hook):
    """01-11: «<T>-adN-V2.mp4» -> 'adN' (o None)."""
    m = re.search(r"-(adh?\d+)(?=-|$)", Path(hook).stem, re.I)
    return m.group(1).lower() if m else None


def sufijo_de_hook(hook, ad):
    """01-11: lo que sigue a «-adN-» en el nombre del hook («…-ad5-V2.mp4» -> 'V2'); None si el nombre termina en adN (la V1)."""
    m = re.search(rf"-{re.escape(ad)}-(.+)$", Path(hook).stem, re.I)
    s = m.group(1).strip(" -_") if m else ""
    return s or None


def nombre_completo(proy, ad, sufijo=None):
    """`<T>-adN-completo.mp4` (V1) o `<T>-adN-<SUF>-completo.mp4` (--hook)."""
    return f"{proy.name}-{ad}-{sufijo}-completo.mp4" if sufijo else f"{proy.name}-{ad}-completo.mp4"


def validar_hook(hook, sufijo, ads, proy, out_dir):
    """01-11: `--hook`/`--sufijo` → ([adN], Path del hook, sufijo); FRENA (sys.exit) si falta el mp4, si hay más de un adN o
    no coincide con el del nombre, si no hay sufijo, si el sufijo daría el nombre de la V1 o si el completo ya existe."""
    if not hook:
        sys.exit("!! --sufijo sólo va con --hook <mp4> (sin --hook el completo es el de la V1)")
    h = Path(hook)
    if not h.is_file():
        sys.exit(f"!! --hook: no existe {h}")
    del_nombre = ad_de_hook(h)
    if len(ads) > 1:
        sys.exit(f"!! --hook es UN hook: un solo adN (dados {', '.join(ads)})")
    ad = (ads[0] if ads else del_nombre)
    if not ad:
        sys.exit(f"!! --hook: no sale el adN del nombre de {h.name} → pasalo (… {proy.name} adN --hook …)")
    if del_nombre and del_nombre != ad.lower():
        sys.exit(f"!! --hook {h.name} es de {del_nombre} y se pidió {ad}")
    suf = (sufijo or sufijo_de_hook(h, ad) or "").strip(" -_")
    if not suf:
        sys.exit(f"!! --hook {h.name}: el nombre no trae sufijo tras «-{ad}» (¿es la V1?) → --sufijo V2")
    if suf.lower() == "completo" or not re.fullmatch(r"[\w.+-]+", suf):
        sys.exit(f"!! --sufijo «{suf}» no sirve (letras, números, . _ + -; nunca «completo»)")
    out = Path(out_dir) / nombre_completo(proy, ad, suf)
    if out.exists():
        sys.exit(f"!! ya existe {out} (lo entregado no se pisa): elegí otro --sufijo")
    print(f"  --hook {h.name} → {out.name} (la V1 y su completo no se tocan)")
    return [ad], h, suf


def clave_musica(ad, sufijo=None):
    """Clave del completo en `_musica.json`: 'adN' (V1) o 'adN-<SUF>' (--hook; la fila de la V1 queda)."""
    return f"{ad}-{sufijo}" if sufijo else ad


def anotar_musica(out_dir, ad, musica, sufijo=None):
    """24-10: la pista de cada completo en `<out_dir>/_musica.json` (relativa a MUSIC/). 01-11: con sufijo la fila es
    «adN-<SUF>» y se SUMA (las otras filas, la V1 incluida, quedan)."""
    reg = Path(out_dir) / "_musica.json"
    d = json.loads(reg.read_text(encoding="utf8")) if reg.exists() else {}
    d[clave_musica(ad, sufijo)] = str(musica).replace("\\", "/").split("/MUSIC/")[-1]
    reg.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
    return d


def correlacion_voz(a, b, d=8, tope=0.5, sr=48000):
    """(correlación normalizada en el mejor desfase, desfase s) entre dos señales mono; desfase buscado dentro de ±`tope` s."""
    import numpy as np
    from scipy.signal import correlate
    n = min(len(a), len(b))
    x, y = a[:n:d], b[:n:d]
    if not len(x) or not np.any(x) or not np.any(y):
        return 0.0, 0.0
    c = correlate(x, y, mode="full", method="fft")
    lags = np.arange(-(len(y) - 1), len(x))
    ok = np.abs(lags) <= int(tope * sr / d)
    i = int(np.argmax(np.abs(c) * ok))
    return float(abs(c[i]) / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-12)), float(lags[i] * d / sr)


def sinmusica_de_hook(proy, ad, hook_dado, tmp):
    """01-11 (--hook): el «sin música» del mp4 DADO = su video + `edit/spine_fv4.wav` (receta de final_sinmusica.py) en `tmp`;
    `edit/final_sinmusica.mp4` (el de la V1) NO se toca. FRENA si la voz del mp4 no es la de spine_fv4 (otro render / otra toma)."""
    wav = proy / ad / "edit" / "spine_fv4.wav"
    if not wav.exists():
        sys.exit(f"{ad}: --hook necesita {wav} (la voz FV4 sola) y no está")
    corr, lag = correlacion_voz(pcm(hook_dado), pcm(wav))
    if corr < CORR_VOZ_MIN:
        sys.exit(f"{ad}: ⛔ la voz de {Path(hook_dado).name} NO es la de {wav.name} (correlación {corr:.2f} < {CORR_VOZ_MIN}): "
                 f"el completo saldría con otra voz bajo ese video. Re-renderizá la pieza de ese hook o usá el hook que corresponde.")
    print(f"  {ad}: hook = {Path(hook_dado).name} (voz = {wav.name}: correlación {corr:.2f}, desfase {lag * 1000:+.0f} ms)")
    out = tmp / "hook_sinmusica.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(hook_dado), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-af", "volume=4.6dB,alimiter=limit=0.95", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(out)])
    return out


def armar(proy, ad, cuerpo, out_dir, forzar_luz=False, musica_cuerpo=None, hook_dado=None, sufijo=None):
    # 01-11 (--hook): el hook es el mp4 DADO (una -V2…), nunca la V1; el completo lleva su sufijo y no pisa nada que exista
    out = out_dir / nombre_completo(proy, ad, sufijo)
    if hook_dado:
        if not sufijo:
            sys.exit(f"{ad}: --hook sin sufijo: el completo se llamaría como el de la V1 ({out.name}) → --sufijo <V2…>")
        if out.exists():
            sys.exit(f"{ad}: ⛔ ya existe {out} (lo entregado no se pisa): elegí otro --sufijo")
        tmp_h = Path(tempfile.mkdtemp(prefix="hmc_hook_"))
        TMPS.append(tmp_h)
        hook = sinmusica_de_hook(proy, ad, Path(hook_dado), tmp_h)
    else:
        hook = proy / ad / "edit" / "final_sinmusica.mp4"
        frenar_si_sinmusica_viejo(proy, ad, hook)      # 01-11: si falta o está viejo, lo regenera (final_sinmusica.py)
    if not hook.exists():
        sys.exit(f"{ad}: falta {hook} (receta _RECETAS-MANUAL.md § Render SIN MÚSICA)")
    # 13-10 (H31): --musica-cuerpo = el hook trae SU música; se toma tal cual (entregado de FINAL CLAUDE: video + mezcla) y la
    # música nueva va sólo bajo el cuerpo. Los límites de voz se miden en final_sinmusica (sin música no hay silencios medibles).
    hook_lim = hook
    if musica_cuerpo:
        hook = DL / "FINAL CLAUDE" / proy.name / f"{proy.name}-{ad}.mp4"
        if not hook.exists():
            hook = DL / "FINAL CLAUDE" / f"{proy.name}-{ad}.mp4"
        if hook_dado:                 # 01-11: el entregado de ESA versión (video + su mezcla), nunca la V1
            hook = Path(hook_dado)
        if not hook.exists():
            sys.exit(f"{ad}: --musica-cuerpo pide el hook entregado y no está en FINAL CLAUDE")
        musica = Path(musica_cuerpo)
        if abs(dur(hook) - dur(hook_lim)) > 0.05:
            print(f"  ⚠ {ad}: el entregado dura {dur(hook):.2f} s y final_sinmusica {dur(hook_lim):.2f} s (límites de voz medidos en éste)")
    else:
        musica = musica_de(proy, ad)
    tmp = Path(tempfile.mkdtemp(prefix="hmc_"))
    TMPS.append(tmp)
    dh, db = dur(hook), dur(cuerpo)
    h0, h1 = voz_limites(hook_lim, dur(hook_lim))
    b0, b1 = voz_limites(CUERPO_VOZ or cuerpo, db)        # 28-10: la voz del cuerpo sin SFX (voz_del_cuerpo)
    cola = max(GAP / 2, GAP - b0)          # 18-10: si el cuerpo trae menos de la mitad del aire, el hook pone su cola real
    # 18-10 (H39 ad3, docx «Dejá 1 s de silencio después de la frase»): `aire_final_hook` en _edicion.json[adN] = segundos de
    # silencio que el hook CONSERVA tras su última palabra (el hook tiene que traerlos: final_sinmusica de esa duración); el
    # cuerpo entra con 0,05 s de aire propio (su 1.ª palabra no se muerde). Sin la clave, la costura de siempre (0,185 s).
    aire_fijo = aire_final_hook(proy, ad)
    if aire_fijo:
        cola = aire_fijo
        if h1 + cola > dh + 0.02:
            print(f"  ⚠ {ad}: aire_final_hook {cola:.2f} s y el hook sólo trae {dh - h1:.2f} s tras la voz")
    h_fin = min(dh, h1 + cola)             # cola de silencio del hook
    # 03-11 (F2, b-roll anclado al cuadro): h_fin y b_ini en la GRILLA. Antes caían entre cuadros: el video del hook salía
    # hasta 1 cuadro más largo que su audio y todo el cuerpo (sus cortes y bordes de b-roll, ya anclados) quedaba corrido una
    # fracción de cuadro. h_fin se redondea (sin pasar el último cuadro del hook) y b_ini se calcula DESPUÉS con la misma
    # fórmula y se redondea: el error del aire queda ≤ 1/60 s (tolerancia de la costura ±0,03).
    h_fin = min(int(dh * FPS + 1e-6), round(h_fin * FPS)) / FPS
    if aire_fijo:
        b_ini = max(0.0, b0 - max(GAP - (h_fin - h1), 0.05))
        print(f"  {ad}: aire_final_hook {h_fin - h1:.3f} s tras la última palabra del hook (EXCEPCIÓN DECLARADA)")
    else:
        b_ini = max(0.0, b0 - (GAP - (h_fin - h1)))  # lo que falta para llegar a 0,185 s de aire
    _fb = round(b_ini * FPS)
    if _fb / FPS > b0 >= b_ini:            # redondear no puede morder la 1.ª palabra del cuerpo
        _fb = int(b_ini * FPS + 1e-6)
    b_ini = _fb / FPS
    b_fin = min(db, b1 + 0.25)
    aire_h = h_fin - h1
    aire_b = b0 - b_ini
    # si el cuerpo arranca pegado a la 1.ª palabra, el aire que falta se agrega como silencio+hold
    extra = GAP - aire_h - aire_b
    real = 0.0
    crudo = None
    v_cut, cola_len = h_fin, 0.0      # el video del hook se corta en v_cut; después van cola_len s de cola (crudo o cutaway)
    cola_src, cola_ss, cola_flip = None, 0.0, False   # 18-10: sin hueco (aire_final_hook) no hay cola; antes quedaba sin definir
    if extra > 0.001:
        crudo, c0, disp = cola_real(proy, ad)
        nfr = min(int(round(extra * FPS)), int(max(disp, 0.0) * FPS))
        real = cola_len = nfr / FPS
        cola_src, cola_ss, cola_flip = crudo, c0, True
    # 10-10 (H22 ad4): el hook termina en PANTALLA DIVIDIDA → la cola de la costura NO puede ser Gonza full frame del crudo (flash
    # de 6 cuadros entre el split y el cuerpo = micro-plano). Se COMPONE la cola con la misma geometría (split_aroll --ventana
    # sobre la base del hook + cuadros reales del crudo + el b-roll que sigue), nunca freeze.
    sp0 = proy / ad / "edit" / "split.json"
    if extra > 0.001 and sp0.exists() and cola_len >= 1 / FPS:
        pl0 = [p for p in json.loads(sp0.read_text(encoding="utf8")).get("planos", []) if p.get("t1", 0) >= dh - 0.06]
        if pl0 and pl0[-1].get("modo") == "split":
            try:
                cs_ = cola_o_abortar(f"{ad}: cola de SPLIT", cola_split, proy, ad, crudo, c0, int(round(cola_len * FPS)), tmp)
                cola_src, cola_ss, cola_flip = cs_, 0.0, False
            except SystemExit as ex:   # 12-10 Leandro: mejor sin relleno que abortar o un corte bug
                print(f"  ⚠ {ad}: cola de SPLIT falló ({str(ex)[-160:]}) → costura SIN RELLENO")
    cj = proy / ad / "edit" / "compose.json"
    if extra > 0.001 and cj.exists() and cola_len >= 1 / FPS and cola_src == crudo:
        pips0 = json.loads(cj.read_text(encoding="utf8")).get("pips") or []
        if pips0 and max(p.get("t1", 0) for p in pips0) >= dh - 0.06:
            try:
                cola_src = cola_o_abortar(f"{ad}: cola de PIP", cola_pip, proy, ad, crudo, c0, int(round(cola_len * FPS)), tmp)
                cola_ss, cola_flip = 0.0, False
            except SystemExit as ex:   # 12-10 Leandro (H25 ad5: fondo_captura sin material): sin relleno, no abortar
                print(f"  ⚠ {ad}: cola de PIP falló ({str(ex)[-160:]}) → costura SIN RELLENO")
    # --cola-broll automático: el hook termina sobre un cutaway full del banco → se ESTIRA con sus propios cuadros
    # siguientes (sin luz, sin freeze). PREFERIDO sobre el crudo cuando cubre lo mismo: el crudo metería ~0,2 s de Gonza
    # entre el cutaway y el cuerpo (flash; H22 10-10). Los cuadros de a-roll que el hook deja DESPUÉS del t1 del cutaway
    # (p. ej. 1 cuadro: t1 5,83 vs hook 5,87) también se reemplazan con el cutaway: si no, flash de 1 cuadro (H22 ad6 10-10).
    sp = proy / ad / "edit" / "split.json"
    pl = []
    if sp.exists() and cola_src == crudo:
        pl = [p for p in json.loads(sp.read_text(encoding="utf8")).get("planos", [])
              if p.get("modo") == "full" and p.get("t1", 0) >= dh - 0.06 and "clip" in p]
    # 11-10 (H22 ad5): sin split.json, el cutaway full del final vive en compose.json `inserts` (zona = pantalla completa) y el
    # pip de Gonza ya terminó antes (t1 del pip < t0 del insert): se estira ese insert con sus propios cuadros. Si el pip llega al
    # fin (ad3/ad6/ad10: el insert es el FONDO del pip) ya se resolvió con `cola_pip`.
    if not pl and cj.exists() and cola_src == crudo:
        Cj = json.loads(cj.read_text(encoding="utf8"))
        if not any(q.get("t1", 0) >= dh - 0.06 for q in Cj.get("pips") or []):
            for it in Cj.get("inserts", []):
                zona = it.get("zona") or Cj.get("zona_default") or [0, 0, 1080, 1920]
                if it.get("t1", 0) >= dh - 0.06 and list(zona) == [0, 0, 1080, 1920] and it.get("src"):
                    s_ = Path(it["src"])
                    s_ = s_ if s_.is_absolute() else (proy / ad / "edit" / s_)
                    pl.append({"t0": it["t0"], "t1": it["t1"], "in": it.get("src_t0", 0.0), "clip": str(s_), "modo": "full"})
    if True:
        if pl:
            p = pl[-1]
            t1g = round(p["t1"] * FPS) / FPS          # 03-11 (F2): el corte del video del hook, en la grilla
            tail = max(0.0, h_fin - t1g)
            need = max(extra, 0.0) + tail
            ss = p.get("in", 0.0) + (p["t1"] - p["t0"])
            n2 = min(int(round(need * FPS)), int(max(dur(p["clip"]) - ss - 0.02, 0) * FPS))
            seam2 = n2 / FPS - tail
            if need > 0.001 and seam2 >= -1e-6 and (seam2 >= real - 1e-6 or seam2 >= extra - 0.03):
                real, cola_len, v_cut = max(seam2, 0.0), n2 / FPS, h_fin - tail
                cola_src, cola_ss, cola_flip = Path(p["clip"]), ss, False
    # 12-10 (Leandro, H26 ad1/ad3): «prefiero que no haya dicho silencio a que haya un corte bug». Los cuadros CRUDOS del final
    # de la toma salen sin las reseñas/stickers/titular del hook → plano de ~4 cuadros (micro_plano). Sin `--relleno-crudo`, la
    # costura NO se rellena con crudo: va pegada (aire = el que traen hook + cuerpo). B-roll estirado / split / pip compuestos
    # siguen (son el mismo plano); si fallan, también sin relleno.
    if extra > 0.001 and cola_src == crudo and not RELLENO_CRUDO:
        print(f"  {ad}: costura SIN RELLENO (aire {aire_h + aire_b:.3f} s en vez de {GAP:.3f}; regla Leandro 12-10)")
        extra, real, cola_len, v_cut = 0.0, 0.0, 0.0, h_fin
    if extra > 0.001 and extra - real <= 0.03:      # dentro de la tolerancia de la costura (0,185 ± 0,03)
        extra = real
    if extra > 0.001:                               # 03-11 (F2): el silencio agregado también en cuadros enteros
        extra = round(extra * FPS) / FPS
    # --- tramos de voz a -14 LUFS (cada uno) ---
    vh, vb = tmp / "vh.wav", tmp / "vb.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(hook), "-vn", "-t", f"{h_fin:.4f}", "-ar", "48000", "-ac", "1", str(vh)])
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{b_ini:.4f}", "-i", str(cuerpo), "-vn", "-t", f"{b_fin-b_ini:.4f}",
         "-ar", "48000", "-ac", "1", str(vb)])
    gh = -14 - lufs(vh)
    if musica_cuerpo:      # el hook queda con su mezcla (voz + su música) tal cual; sólo un fundido corto de salida en la costura
        gh = 0.0
    gb = -14 - lufs(vb)
    vfin = tmp / "voz.wav"
    sil = f"anullsrc=r=48000:cl=mono,atrim=0:{max(extra,0):.4f}" if extra > 0.001 else None
    sal = f",afade=t=out:st={max(h_fin - FADE_HOOK, 0):.3f}:d={FADE_HOOK}" if musica_cuerpo else ""
    fc = f"[0:a]volume={gh:.2f}dB{sal}[a];[1:a]volume={gb:.2f}dB[b];"
    ins = ["-i", str(vh), "-i", str(vb)]
    if sil:
        fc += f"{sil}[s];[a][s][b]concat=n=3:v=0:a=1[o]"
    else:
        fc += "[a][b]concat=n=2:v=0:a=1[o]"
    run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", fc, "-map", "[o]", str(vfin)])
    D = dur(vfin)
    # --- video ---
    norm = f"scale=1080:1920:flags=lanczos,setsar=1,fps={FPS},format=yuv420p"
    vv = tmp / "video.mp4"
    # NUNCA freeze (regla de la casa): el hueco se llena con cuadros REALES del crudo posterior a la toma (espejados);
    # si no alcanzan, el resto se tapa con la luz de la casa (opción c) y se avisa.
    opcion = "a (cola del hook)"
    luz = False
    ins = ["-i", str(hook), "-ss", f"{b_ini:.4f}", "-i", str(cuerpo)]
    if extra > 0.001 or cola_len >= 1 / FPS:
        faltan = max(extra - real, 0.0)
        opcion = "b (cuadros reales del crudo)"
        # 03-11 (F2): el fin del trim a MEDIO cuadro → exactamente round(v_cut·30) cuadros (con «:.4f» sobre la grilla,
        # 5,8667 > 5,86667 y entraba un cuadro de más)
        parts = [f"[0:v]trim=end={(round(v_cut * FPS) - 0.5) / FPS:.4f},setpts=PTS-STARTPTS,{norm}[h]"]
        seq = "[h]"
        if cola_len >= 1 / FPS:
            ins += ["-ss", f"{cola_ss:.4f}", "-t", f"{cola_len:.4f}", "-i", str(cola_src)]
            if cola_flip:
                parts.append(f"[2:v]hflip,setpts=PTS-STARTPTS,{norm}[t]")
            else:   # b-roll del banco: cubre el cuadro (igual que el cutaway full)
                parts.append(f"[2:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                             f"setpts=PTS-STARTPTS,{norm}[t]")
            if cola_src != crudo:
                opcion = {"cola_split.mp4": "split compuesto", "cola_pip.mp4": "pip compuesto (RVM+SAM)"}.get(Path(cola_src).name, "b-roll (cutaway estirado)")
            seq += "[t]"
        if faltan > 0.001:
            luz = True
            opcion = "c (luz sobre hueco)" if cola_len < 1 / FPS else "b+c (crudo + luz sobre el resto)"
            seq_h = f"[h]" if cola_len < 1 / FPS else "[h][t]"
            # el resto: se sostiene el último cuadro real; queda bajo el pico de la luz
            parts.append(f"{seq_h}concat=n={1 if cola_len < 1/FPS else 2}:v=1:a=0[pre]" if cola_len >= 1 / FPS else "[h]null[pre]")
            parts.append(f"[pre]tpad=stop_mode=clone:stop_duration={faltan:.4f}[hp]")
            seq = "[hp]"
        parts.append(f"[1:v]trim=0:{b_fin-b_ini:.4f},setpts=PTS-STARTPTS,{norm}[b]")
        parts.append(f"{seq}[b]concat=n={seq.count('[') // 1 + 1}:v=1:a=0[v0]")
        fc = ";".join(parts)
    else:
        fc = (f"[0:v]trim=end={(round(h_fin * FPS) - 0.5) / FPS:.4f},setpts=PTS-STARTPTS,{norm}[h];"
              f"[1:v]trim=0:{b_fin-b_ini:.4f},setpts=PTS-STARTPTS,{norm}[b];[h][b]concat=n=2:v=1:a=0[v0]")
    if forzar_luz and not luz:
        luz = True
        opcion += " + luz forzada"
    ins_v0, fc_v0 = list(ins), fc      # 28-10: la composición SIN la luz (para medir el micro-plano de la costura)
    if luz:
        sk = Path.home() / ".claude" / "skills" / "edicion-aroll" / "assets" / "lightleak-calido.mp4"
        lkd, vel = 1.001 / 2.4, 2.4
        peak = (0.5 / 1.001) * lkd
        ts = max(0.0, h_fin + GAP / 2 - peak)
        ins += ["-i", str(sk)]
        k = (len(ins) - 2) // 2 if False else None
        idx = sum(1 for x in ins if x == "-i") - 1
        fc += (f";[{idx}:v]setpts=PTS/{vel},scale=1080:1920,fps={FPS},format=gbrp,tpad=start_duration={ts:.3f}:start_mode=add:"
               f"stop_duration=0.2:stop_mode=add:color=black[lk];[v0]format=gbrp[v1];"
               f"[v1][lk]blend=all_mode=screen:shortest=0:repeatlast=1,format=yuv420p[v]")
    else:
        fc += ";[v0]null[v]"
    run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", fc, "-map", "[v]", "-t", f"{D:.4f}", "-r", str(FPS),
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", str(vv)])
    # --- whoosh de apertura + voz (voz final) ---
    vw = tmp / "voz_whoosh.wav"
    if musica_cuerpo:      # el entregado ya trae su whoosh de apertura y SFX propios: no se re-ponen
        sp = None
        vw = vfin
    else:
        g_nueva = 10 ** (4.6 / 20) * 10 ** (gh / 20)       # ganancia total de la voz del hook vs spine_fv4
        sp = sfx_propios(proy, ad, tmp, g_nueva, hook_dado=hook_dado)
        ins2 = ["-i", str(vfin), "-i", str(WHOOSH)] + (["-i", str(sp[0])] if sp else [])
        extra_in = "[2:a]aformat=sample_rates=48000:channel_layouts=mono[p];" if sp else ""
        run(["ffmpeg", "-y", "-v", "error"] + ins2 + ["-filter_complex",
             "[1:a]aformat=sample_rates=48000:channel_layouts=mono,adelay=50|50,volume=0.75[w];" + extra_in +
             f"[0:a][w]{'[p]' if sp else ''}amix=inputs={3 if sp else 2}:normalize=0:duration=first,alimiter=limit=0.95:level=false[o]",
             "-map", "[o]", str(vw)])
    # --- música única: -32 LUFS, de 0 a fin, fade-out ---
    # 24-10 (RECUPERACIÓN): la música rearmada tras el borrado es más corta que el original (Comfortable Tune 50,7 s) y un
    # completo FOUNDER dura ~53-56 s: el `-t` no alarga, el final quedaba SIN música y sin fade, sin aviso → frena
    necesita = D - (max(h_fin + max(extra, 0) - FADE_HOOK / 2, 0.0) if musica_cuerpo else 0.0)
    if dur(musica) < necesita - 0.05:
        sys.exit(f"{ad}: la música {musica.name} dura {dur(musica):.2f} s y el completo necesita {necesita:.2f} s "
                 f"(el final quedaría sin música): elegir otra pista con --musica")
    mraw = tmp / "m_raw.wav"
    if musica_cuerpo:      # sólo bajo el cuerpo: arranca FADE_HOOK/2 antes de la costura (crossfade con la música del hook)
        m0 = max(h_fin + max(extra, 0) - FADE_HOOK / 2, 0.0)
        run(["ffmpeg", "-y", "-v", "error", "-i", str(musica), "-t", f"{D - m0:.4f}", "-ar", "48000", "-ac", "1", str(mraw)])
        gm = -32 - lufs(mraw)
        mus = tmp / "musica.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(mraw), "-af",
             f"volume={gm:.2f}dB,afade=t=in:st=0:d={FADE_HOOK},afade=t=out:st={D-m0-1.2:.3f}:d=1.2,adelay={int(m0*1000)}|{int(m0*1000)},apad=whole_dur={D:.3f}", str(mus)])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", str(musica), "-t", f"{D:.4f}", "-ar", "48000", "-ac", "1", str(mraw)])
        gm = -32 - lufs(mraw)
        mus = tmp / "musica.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(mraw), "-af", f"volume={gm:.2f}dB,afade=t=out:st={D-1.2:.3f}:d=1.2", str(mus)])
    mix = tmp / "mix.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vw), "-i", str(mus), "-filter_complex",
         "amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95:level=false[o]", "-map", "[o]", str(mix)])
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / nombre_completo(proy, ad, sufijo)     # 01-11: con --hook, `<T>-adN-<SUF>-completo.mp4`
    if hook_dado and out.exists():                        # apareció mientras se armaba: tampoco se pisa
        sys.exit(f"{ad}: ⛔ ya existe {out} (lo entregado no se pisa): elegí otro --sufijo")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vv), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(out)])
    # 19-10 (H39 completos v2-v5): final_sinmusica NO trae el insert del oído (se pegaba a mano sobre el entregado) → si existe
    # adN/edit/_insert_oido.json se RE-PEGA solo sobre el completo (insert_oido.py; mismos cuadros, audio intacto). --sin-insert lo apaga.
    # 24-10 (B3): con `post_fx` declarado el entregable ya lleva el oído/recuadros/tono y final_sinmusica es su remux (medido: mismos
    # píxeles) → NO se re-pega (así un _insert_oido.json viejo no se pega sobre un hook que ya no lo tiene, IMPREVISTOS 2226).
    if not SIN_INSERT and post_fx_declarado(proy, ad):
        print(f"  insert del oído: NO se re-pega ({ad} declara post_fx: ya viene en final_sinmusica)")
    elif not SIN_INSERT and (proy / ad / "edit" / "_insert_oido.json").exists():
        try:
            sys.path.insert(0, str(RAIZ / "scripts" / "componer"))
            import insert_oido as IO
            tmp_in = out.with_name(out.stem + "__sininsert.mp4")
            out.replace(tmp_in)
            rc = IO.pegar(proy, ad, tmp_in, out)
            if rc:
                tmp_in.replace(out)
                print(f"  !! {ad}: insert del oído NO se pudo pegar (rc {rc}); el completo salió SIN insert")
            else:
                tmp_in.unlink()
                print(f"  insert del oído re-pegado sobre el completo ({ad})")
        except Exception as ex:  # noqa: BLE001
            if "tmp_in" in locals() and tmp_in.exists() and not out.exists():
                tmp_in.replace(out)
            print(f"  !! {ad}: insert del oído falló ({type(ex).__name__}: {ex}); el completo salió SIN insert")
    print(f"{ad}: {out}  {dur(out):.2f} s | hook {h_fin:.2f} s (fin voz {h1:.2f}) + cuerpo {b_fin-b_ini:.2f} s | "
          f"costura {aire_h + aire_b + max(extra,0):.3f} s, opción {opcion} | SFX propios {sp[1] if sp else 'ninguno'} | voz hook {lufs(vh)+gh:.1f} cuerpo {lufs(vb)+gb:.1f} LUFS | "
          f"música {lufs(mus):.1f} LUFS ({musica.name}) | mezcla {lufs(out):.1f} LUFS")
    # 24-10 (H63-V2): la pista de cada completo no quedaba en disco (hook sin música → `music` «») y para repetirla en
    # una V2 hubo que buscarla en un transcript → registro al lado de los completos
    try:
        anotar_musica(out_dir, ad, musica, sufijo)
    except Exception as ex:  # noqa: BLE001
        print(f"  (no pude anotar la música en _musica.json: {ex})")
    if PIP_AUSENTE and "pip compuesto" in opcion:
        print(f"  !! PIP AUSENTE en la costura de {ad}-completo: alfa del pip {PIP_AUSENTE} (hook→cola); NO entregar")
    # 27-10 (Leandro): el completo no repite un b-roll entre hook y cuerpo
    try:
        broll_repetido(proy, ad, cuerpo, CUERPO_PIEZA)
    except Exception as ex:  # noqa: BLE001
        print(f"  ⚠ chequeo de B-ROLL REPETIDO no corrió ({type(ex).__name__}: {ex})")
    # 10-10 (H22 ad6 «corte bug»): scene-detect alrededor de la costura (hook_fin ±1,5 s): dos cortes a < 0,3 s = micro-plano
    # 28-10 (H66-R1, 6/6 falsos; H35 8/8): la LUZ de la costura (leak 2,4×, 0,42 s, PERMITIDA hook → cuerpo compartido) da dos
    # ráfagas de scene-detect — la subida y su apagado ~0,27 s después — y se contaban como cortes. Con luz, los cortes se
    # miden sobre la MISMA composición SIN la luz (sólo la ventana): un plano real corto (cola de crudo, a-roll de pocos
    # cuadros) sigue saliendo; los destellos de la luz se informan aparte.
    try:
        sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
        import micro_plano as MP
        d0, d1 = max(0.0, h_fin - 1.5), h_fin + 1.5
        cs_out = MP.scene_cortes(out, desde=d0, hasta=d1)
        cs = cortes_costura(ins_v0, fc_v0, d0, d1, tmp) if luz else cs_out
        mic = micros_costura(cs, MP.PISO - MP.TOL)
        destellos = len(cs_out) - len(cs)
        nota = (f" (la luz de la costura suma {destellos} destello(s) al scene-detect: no son planos, medido sin la luz)"
                if luz and destellos > 0 else "")
        if mic:
            for a_, b_ in mic:
                print(f"  !! MICRO-PLANO en la costura de {ad}-completo: cortes en {a_:.3f} y {b_:.3f} = {b_ - a_:.3f} s "
                      f"({round((b_ - a_) * FPS)} cuadros, < {MP.PISO} s){' sin contar la luz' if luz else ''}: el hook termina "
                      f"con un a-roll de pocos cuadros; estirar el último cutaway del hook (plan_broll) y recomponer")
        else:
            print(f"  micro_plano costura {ad}: {len(cs)} corte(s) en {d0:.2f}-{d1:.2f} s, ninguno a < {MP.PISO} s · OK{nota}")
    except Exception as ex:  # noqa: BLE001
        print(f"  ⚠ micro_plano de la costura no corrió ({type(ex).__name__}: {ex})")
    return out


def micros_costura(cs, piso):
    """[(a, b)] de cortes consecutivos a menos de `piso` s."""
    return [(a_, b_) for a_, b_ in zip(cs, cs[1:]) if b_ - a_ < piso]


def cortes_costura(ins, fc_v0, d0, d1, tmp):
    """28-10: cortes de escena (s, tiempo del completo) en [d0, d1] de la composición del completo SIN la luz de la costura:
    `ins`/`fc_v0` = las entradas y el filter_complex del video hasta `[v0]` (antes del blend del leak). Render chico (270×480,
    ultrafast) sólo de la ventana; mismo detector que micro_plano.scene_cortes."""
    sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
    import micro_plano as MP
    det = Path(tmp) / "costura_sinluz.mp4"
    run(["ffmpeg", "-y", "-v", "error"] + list(ins) + ["-filter_complex",
         fc_v0 + f";[v0]trim=start={d0:.4f}:end={d1:.4f},setpts=PTS-STARTPTS,scale=270:480[v]", "-map", "[v]",
         "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-an", str(det)])
    return [round(t + d0, 3) for t in MP.scene_cortes(det)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto")
    ap.add_argument("ads", nargs="*")
    ap.add_argument("--cuerpo", required=True)
    # 11-10 (Leandro): los completos viven en UNA CARPETA POR RENOVADA: FINAL CLAUDE/<nombre del proyecto>/ (nada suelto en la raíz)
    ap.add_argument("--out-dir", default=None)
    # luz de la casa sobre la costura aunque haya cuadros reales (H21-ad10 10-10: los cuadros del crudo salen SIN
    # titular/subtítulo → «corte bug» doble hook→crudo→cuerpo en 0,2 s; la luz lo tapa)
    # 14-10 (Leandro): «al concatenar hook editado y cuerpo+cta ya hecho, pon una transición de luz rápida SIEMPRE» →
    # la luz va por default; `--luz` queda aceptado (no-op) y `--sin-luz` sólo si Leandro lo pide
    ap.add_argument("--luz", action="store_true")
    ap.add_argument("--sin-luz", action="store_true")
    # 12-10 (Leandro): por default la costura NO se rellena con cuadros crudos (corte bug); esto vuelve al relleno viejo
    ap.add_argument("--relleno-crudo", action="store_true")
    # 13-10 (H31): el hook ya trae SU música → se toma el entregado tal cual y esta canción va sólo bajo el cuerpo (-32 LUFS,
    # fundido corto en la costura). `--musica-cuerpo ad3=ruta.WAV` (repetible, una por ad) o `--musica-cuerpo ruta` (todos los ads dados)
    ap.add_argument("--musica-cuerpo", action="append", default=[])
    ap.add_argument("--ignorar-sinmusica-viejo", action="store_true", help="24-10: no frenar si final_sinmusica.mp4 es más viejo que el entregable")
    ap.add_argument("--sin-insert", action="store_true", help="19-10: NO re-pegar el insert del oído (_insert_oido.json) sobre el completo")
    # 23-10 (H61): hook editado SIN música (music "" en job y _edicion) → la pista de punta a punta se da acá (relativa a MUSIC/)
    # 28-10: GANA sobre la de _edicion.json / edit/job.json (aviso «⚠ adN: --musica (…) PISA la de …»); una sola para los ads dados
    ap.add_argument("--musica", default=None)
    # 27-10: pieza del cuerpo para el chequeo de B-ROLL REPETIDO cuando no sale de la ruta/nombre del mp4 (`<proyecto>/adN`)
    ap.add_argument("--cuerpo-pieza", default=None)
    # 01-11 (H67-R3 ad5/ad6 -V2): el hook sale de ESTE mp4 (una corrección -V2…), no de la V1; un solo adN (o el del nombre)
    ap.add_argument("--hook", default=None, help="01-11: mp4 del hook (p. ej. FINAL CLAUDE/<T>-adN-V2.mp4); la V1 no se toca")
    ap.add_argument("--sufijo", default=None, help="01-11: sufijo del completo con --hook (default: lo que sigue a «-adN-» en el nombre del hook)")
    a = ap.parse_args()
    global SIN_INSERT, MUSICA_DADA, CUERPO_PIEZA
    CUERPO_PIEZA = a.cuerpo_pieza
    global IGNORAR_SINMUSICA_VIEJO
    SIN_INSERT = a.sin_insert
    IGNORAR_SINMUSICA_VIEJO = a.ignorar_sinmusica_viejo
    MUSICA_DADA = a.musica
    mc = {}
    for x in a.musica_cuerpo:
        m_ = re.match(r"^(ad\d+)=(.+)$", x)
        if m_:
            mc[m_.group(1)] = m_.group(2)
        else:
            mc["*"] = x
    global RELLENO_CRUDO
    RELLENO_CRUDO = a.relleno_crudo
    proy = Path(a.proyecto)
    if not proy.is_absolute():
        proy = DL / proy
        if not proy.is_dir():                     # 16-10: carpeta con el TIPO (H29-REF)
            sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
            import tanda_nombre as _TN
            proy = _TN.dl_dir(a.proyecto)
    ads = a.ads or sorted(p.parent.parent.name for p in proy.glob("ad*/edit/final_sinmusica.mp4"))
    out_dir = Path(a.out_dir) if a.out_dir else DL / "FINAL CLAUDE" / proy.name
    hook_dado, sufijo = None, None
    if a.hook or a.sufijo:
        ads, hook_dado, sufijo = validar_hook(a.hook, a.sufijo, a.ads, proy, out_dir)
    # 28-10 (H66 #75): --cuerpo = el ENTREGABLE del cuerpo SIN música; un «sin música» o un cuerpo con canción FRENAN acá
    no = cuerpo_no_apto(a.cuerpo, CUERPO_PIEZA)
    if no:
        sys.exit(f"!! {no}")
    global CUERPO_VOZ
    CUERPO_VOZ = voz_del_cuerpo(a.cuerpo, CUERPO_PIEZA)
    fallos = []
    for ad in ads:
        try:
            armar(proy, ad, Path(a.cuerpo), out_dir, not a.sin_luz, mc.get(ad) or mc.get("*"), hook_dado, sufijo)
        except SystemExit as ex:      # 11-10: un ad que aborta no frena a los demás, pero el rc final es ≠ 0
            if ex.code in (None, 0):
                continue
            print(f"  !! {ad}: ABORTADO sin escribir completo: {ex.code}")
            fallos.append(ad)
        finally:
            import shutil
            while TMPS:
                shutil.rmtree(TMPS.pop(), ignore_errors=True)
    if fallos:
        sys.exit(f"!! {len(fallos)} ad(s) sin completo: {', '.join(fallos)}")


if __name__ == "__main__":
    main()
    # Leandro 20-10: sonido en la PC cada vez que un completo queda listo (si main falla, sale antes y no suena)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    from avisar_listo import sonar
    sonar()
