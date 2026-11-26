# -*- coding: utf-8 -*-
"""musica_cambiar.py — cambia la MÚSICA de una pieza a-roll YA construida, sin rehacer el build (V19c, editor de retoques).

    python scripts/componer/musica_cambiar.py <T> <pieza> [--archivo "monton/Funky Day.WAV"] [--vol-db -20] [--seco]

`--archivo` (relativo a MUSIC/) y `--vol-db` (nivel de la música RESPECTO DE LA VOZ: la voz va a −14 LUFS, así que
`music_lufs = −14 + vol_db`; default de la casa −18 → −32) se escriben en `edit/job.json` (`music`, `music_lufs`; es el
mismo parche de `parchar_job.py --musica`, sin re-armar el job) y en `_edicion.json` (`<pieza>.music`, `music_pedido`) para
que un `--desde build` posterior no los pise. Sin flags usa lo que ya dice el job (sirve para re-aplicar / verificar).

Después re-mezcla el AUDIO de `edit/av_nosubs.mp4` (y de `av_nosubs_sin_*.mp4`, los respaldos que usan zoom/whip) con la MISMA
cadena de `build.py::music_mux` = `comun/voz_lufs.py` (voz `edit/spine.wav` a −14 LUFS con ganancia LINEAL + limitador,
música a `music_lufs`, fade, `music_desde`, corte al largo de la voz);
el video se copia (`-c:v copy`). Siguiente paso: `editar.py <T> <pieza> --desde subs` (subs + fx + cierre).
No toca nada si falta `spine.wav` (pieza sin voz suelta) → rc 2: usar la ruta completa (`--desde build`).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))   # 16-11: con `python -P` no se veía musica_registro (vecino)
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
MUS = EDIC / "MUSIC"
# 25-11 (Leandro: «los a-rolls deben tener siempre el MISMO LUFS»): la voz y la música salen de `comun/voz_lufs.py`
# (= build.py::music_mux). Antes acá había una copia del `loudnorm` dinámico que separaba las tomas 0,3 LU (H80 ad2).
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import voz_lufs as VL  # noqa: E402
VOZ_LUFS = VL.VOX_I


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def remezclar(video, spine, musica, lufs, fade_s, salida, desde=0.0):
    """misma cadena que build.py::music_mux (voz_lufs: voz lineal + limitador, música `musica_cadena`); devuelve rc.
    `musica` None (16-11 `--sin`) = la voz sola, misma cadena sin la canción."""
    vox = VL.vox_lineal(spine)
    if musica is None:
        fc = f"[1:a]{vox},volume=1.0,aformat=sample_rates=48000:channel_layouts=mono[v];[v]alimiter=limit=0.9:level=false[a]"
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(spine), "-filter_complex", fc,
                            "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(salida)],
                           capture_output=True, text=True)
        if r.returncode:
            print("!! ffmpeg:", r.stderr[-600:])
        return r.returncode
    adur = dur(spine)
    maf, _, _ = VL.musica_cadena(musica, adur, lufs, fade_s, desde)
    fc = (f"[1:a]{vox},volume=1.0,aformat=sample_rates=48000:channel_layouts=mono[v];"
          f"[2:a]{maf}[m];"
          f"[v][m]amix=inputs=2:duration=first:normalize=0[mx];[mx]alimiter=limit=0.9:level=false[a]")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(spine), "-i", str(musica),
                        "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", str(salida)], capture_output=True, text=True)
    if r.returncode:
        print("!! ffmpeg:", r.stderr[-600:])
    return r.returncode


def sin_musica(T, p, e, jf, job, a):
    """16-11: `--sin` — saca la canción: job.json y _edicion.json con `music: ""` (sincronizar_job y el gate `musica` ya lo leen
    como SIN música) y el audio de av_nosubs*.mp4 = la voz sola. Registro `_musica_mezclada.json` con archivo "" (como el build)."""
    spine = e / "spine.wav"
    objetivos = [q for q in [e / "av_nosubs.mp4"] + sorted(e.glob("av_nosubs_sin_*.mp4")) if q.exists()]
    print(f"   SIN música (antes: {job.get('music') or '—'}) · {len(objetivos)} archivo(s)")
    if not a.solo_job and (not spine.exists() or not objetivos):
        print("!! falta edit/spine.wav o edit/av_nosubs.mp4 → `--solo-job` y la ruta completa (`editar.py --desde build`)")
        return 2
    if a.seco:
        print("   --seco: nada escrito")
        return 0
    job["music"] = ""
    jf.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    edf = _dlx(T) / "_edicion.json"
    if edf.exists():
        ed = json.loads(edf.read_text(encoding="utf-8"))
        ed.setdefault(p, {}).update({"music": "", "music_pedido": "sin música (musica_cambiar --sin)"})
        edf.write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.solo_job:
        return 0
    for q in objetivos:
        tmp = q.with_name(q.stem + "_musica.mp4")
        if remezclar(q, spine, None, None, 0, tmp):
            tmp.unlink(missing_ok=True)
            return 1
        tmp.replace(q)
        print(f"   re-mezclado sin música {q.name}")
    import musica_registro
    musica_registro.escribir(e, "", None, "musica_cambiar --sin")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--archivo", help="relativo a MUSIC/")
    ap.add_argument("--vol-db", type=float, help="nivel respecto de la voz (−18 = default de la casa)")
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--solo-job", action="store_true", help="sólo parchea job.json y _edicion.json (después va `editar.py --desde build`)")
    ap.add_argument("--sin", action="store_true", help="16-11 (Leandro «corregir musica de fondo del ad1. quitalo»): SIN música: "
                    "job.json y _edicion.json quedan con `music: \"\"` (convención de musica_registro 28-10) y se re-mezcla la voz sola")
    a = ap.parse_args()
    T, p = a.tanda, a.pieza
    e = _dlx(T, True) / p / "edit"
    jf = e / "job.json"
    job = json.loads(jf.read_text(encoding="utf-8"))
    if a.sin:
        return sin_musica(T, p, e, jf, job, a)
    musica = a.archivo or job.get("music")
    if not musica:
        sys.exit("!! la pieza no lleva música (job.json sin `music`) y no se pidió --archivo")
    mf = Path(musica) if Path(musica).is_absolute() else MUS / musica
    if not mf.exists():
        sys.exit(f"!! no existe la música {mf}")
    lufs = job.get("music_lufs", -32) if a.vol_db is None else round(VOZ_LUFS + a.vol_db, 2)
    if lufs > -12:
        sys.exit(f"!! music_lufs {lufs} (vol_db {lufs - VOZ_LUFS:+g}) taparía la voz: máximo −12 LUFS (vol_db +2)")
    spine = e / "spine.wav"
    if a.solo_job:
        print(f"   música: {musica} · {lufs:g} LUFS → sólo job.json / _edicion.json")
        spine = None
    elif not spine.exists():
        print("!! sin edit/spine.wav: no hay atajo → ruta completa (`editar.py --desde build` con el job parcheado)")
        return 2
    objetivos = [] if a.solo_job else [q for q in [e / "av_nosubs.mp4"] + sorted(e.glob("av_nosubs_sin_*.mp4")) if q.exists()]
    if not objetivos and not a.solo_job:
        print("!! no existe edit/av_nosubs.mp4 → correr el build")
        return 2
    print(f"   música: {musica} · {lufs:g} LUFS (vol_db {lufs - VOZ_LUFS:+g} sobre la voz a −14) · {len(objetivos)} archivo(s)")
    if a.seco:
        print("   --seco: nada escrito")
        return 0
    job["music"], job["music_lufs"] = musica.replace("\\", "/"), lufs
    jf.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    edf = _dlx(T) / "_edicion.json"
    if edf.exists():
        ed = json.loads(edf.read_text(encoding="utf-8"))
        ed.setdefault(p, {}).update({"music": musica.replace("\\", "/"),
                                     "music_pedido": "editor de retoques (V19c)"})
        edf.write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    for q in objetivos:
        tmp = q.with_name(q.stem + "_musica.mp4")
        if remezclar(q, spine, mf, lufs, job.get("music_fade_s", 3.0), tmp, job.get("music_desde", 0)):
            tmp.unlink(missing_ok=True)
            return 1
        tmp.replace(q)
        print(f"   re-mezclado {q.name}")
    if objetivos:     # 26-10: el cierre (gate `musica`) compara esto con _edicion.json[pieza].music
        import musica_registro
        musica_registro.escribir(e, musica, lufs, "musica_cambiar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
