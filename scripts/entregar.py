# -*- coding: utf-8 -*-
"""entregar.py — deja un archivo de una pieza en Descargas para Leandro, con NOMBRE FIJO y duración medida.

    python scripts/entregar.py <TANDA> <pieza> musica|vo|final|muestra|cel [--seg N] [--desde S] [--sufijo X] [--src F]

  musica  → C:/Users/user/Downloads/<T>-<p>-MUSICA.wav   (la de la pieza: storyboard.json `music` → edit/job.json
            `music` → _edicion.json `music` → _referencias/_musica.json `piezas`; relativa a MUSIC/)
  vo      → <T>-<p>-VO.mp3   (storyboard.json `audio`, si no el VO*.mp3/.m4a/.wav de la carpeta de la pieza)
  final   → <T>-<p>.mp4      (el entregable de FINAL CLAUDE: <T>-<nombre>.mp4; si no, el <T>-<p>-PROVISORIO.mp4)
  muestra → MUESTRA-<T>-<p>-<sufijo>.mp4   (default: edit/final_txt.mp4 → edit/final.mp4; `--src` pisa)
  cel     → <T>/_cel/<T>-<p>-<V>-cel.mp4   (18-11) copia LIVIANA para el celular de Leandro: el entregable (con
            `--sufijo V2` el de FINAL CLAUDE/<T>-V2/; sin sufijo el más nuevo y la V sale de su carpeta) a 1280 de alto,
            crf 28, aac 128k, +faststart. Mismo freno de cierre que `final`. En H77 se armaba con ffmpeg a mano y el
            recordatorio SIN MANOS (control_contexto.py) ahora rechaza ese ffmpeg en la sesión que coordina.

`--seg N` recorta N s desde `--desde S` (default 0) y el nombre lleva `-<N>s`: NUNCA pisa el completo.
Imprime la ruta y la duración medida con ffprobe. Sólo lee la pieza; escribe sólo en Descargas.
Nació el 04-10 (R68: cada entrega a Leandro se armaba a mano con ffmpeg y nombres distintos).
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[1]
DL = Path.home() / "Downloads"
MUSIC = EDIC / "MUSIC"
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import tanda_nombre as TN  # noqa: E402  (16-10) H29 nuevo / R76 viejo
import musica_ref_pendiente as _mrp  # noqa: E402  (16-11) pieza → música de su ref (parcial → "")
FINAL = DL / "FINAL CLAUDE"
# 18-11: la copia al celular, con los argumentos EXACTOS con que el coordinador la armaba a mano en H77
CEL_ARGS = ["-vf", "scale=-2:1280", "-c:v", "libx264", "-crf", "28", "-preset", "veryfast", "-c:a", "aac", "-b:a",
            "128k", "-movflags", "+faststart"]


def leer(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else {}
    except json.JSONDecodeError:
        return {}


def tanda_dir(t):
    p = Path(t)
    if p.is_absolute() and p.is_dir():
        return p
    for base in (Path.cwd(), EDIC, DL):
        if (base / t).is_dir():
            return (base / t).resolve()
    d = TN.dl_dir(t)             # (16-10) H29 / R76 / R75 (→ R75-H19) / FOUNDER-H39 (→ Downloads/FOUNDER/)
    if d.is_dir():
        return d.resolve()
    sys.exit(f"!! no encuentro la tanda «{t}»")


def dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def musica_de(tdir, p, pdir):
    ed = leer(tdir / "_edicion.json").get(p) or {}
    for v in (leer(pdir / "storyboard.json").get("music"), leer(pdir / "edit" / "job.json").get("music"),
              ed.get("music") if isinstance(ed, dict) else None,
              _mrp.piezas_musica(leer(tdir / "_referencias" / "_musica.json")).get(p)):   # 16-11: parcial → ""
        if v:
            f = Path(v) if Path(v).is_absolute() else MUSIC / v
            if f.exists():
                return f
            f2 = pdir / v
            if f2.exists():
                return f2
    return None


def vo_de(pdir):
    a = leer(pdir / "storyboard.json").get("audio")
    if a and (pdir / a).exists():
        return pdir / a
    c = [f for f in pdir.iterdir() if f.is_file() and re.match(r"(?i)vo", f.name) and f.suffix.lower() in (".mp3", ".m4a", ".wav")]
    c.sort(key=lambda f: (f.suffix.lower() != ".mp3", f.suffix.lower() != ".m4a", f.name))
    return c[0] if c else None


def nombre_final(tdir, p):
    """`<T>-<nombre>.mp4` del entregable (nombre = `_edicion.json` pieza → `_mapa.json` → la carpeta)."""
    ed = leer(tdir / "_edicion.json").get(p) or {}
    nombre = ed.get("pieza") if isinstance(ed, dict) else None
    mapa = leer(tdir / "_mapa.json").get(p)
    nombre = nombre or (mapa[0] if isinstance(mapa, list) and mapa else p)
    return f"{tdir.name}-{nombre}.mp4"


def cel_de(tdir, p, sufijo=None):
    """(fuente, V) de la copia al celular: con `sufijo` → FINAL CLAUDE/<T>-<sufijo>/<T>-<nombre>.mp4 si existe; si no
    `final_de` (el más nuevo). La V sale de la carpeta «<T>-V<n>» de la fuente cuando no se pasa."""
    src = None
    if sufijo:
        f = FINAL / f"{tdir.name}-{sufijo}" / nombre_final(tdir, p)
        src = f if f.exists() else None
    src = src or final_de(tdir, p)
    if not sufijo and src:
        m = re.fullmatch(re.escape(tdir.name) + r"-(V\d+)", src.parent.name, re.I)
        sufijo = m.group(1).upper() if m else None
    return src, sufijo


def final_de(tdir, p):
    # 26-10 (H49): `editar.py` deja el final en FINAL CLAUDE/<T>/<T>-<nombre>.mp4 (subcarpeta por tanda); «final» sólo miraba
    # FINAL CLAUDE/ plano y decía «no encuentro el archivo». Ahora: plano · subcarpeta de la tanda · cualquier subcarpeta.
    n = nombre_final(tdir, p)
    nombre = n[len(tdir.name) + 1:-4]
    for f in (FINAL / n, FINAL / tdir.name / n, tdir / p / f"{tdir.name}-{nombre}-PROVISORIO.mp4"):
        if f.exists():
            return f
    hall = sorted(FINAL.glob(f"*/{n}"), key=lambda f: f.stat().st_mtime, reverse=True) if FINAL.is_dir() else []
    return hall[0] if hall else None


def cierre_de(tdir, p):
    """⛔ 11-10 (Leandro: «me dices que terminaste un video pero saltan rojos»): (fase, faltas) de la pieza según
    `estado_reno` (la MISMA lectura del cierre que ve el coordinador). None si no se pudo leer."""
    try:
        sys.path.insert(0, str(EDIC))
        sys.path.insert(0, str(EDIC / "scripts" / "estado"))
        import editar  # noqa: E402
        import estado_reno as ER  # noqa: E402
        lg = tdir / "_logs"
        logs = {f.stem: ER.bloques_log(f) for f in lg.glob("*.log")} if lg.is_dir() else {}
        r = ER.estado_pieza(tdir, p, editar.Cfg(tdir), logs)
        return r.get("fase", ""), list(r.get("falta") or [])
    except Exception as ex:  # noqa: BLE001
        print(f"   ⚠ no pude leer el cierre ({type(ex).__name__}: {ex})")
        return None


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("que", choices=("musica", "vo", "final", "muestra", "cel"))
    ap.add_argument("--seg", type=float, help="recortar N segundos (el nombre lleva -<N>s)")
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--sufijo", help="muestra: sufijo del nombre (default: nombre del archivo fuente) · cel: la versión "
                                     "(V2 → FINAL CLAUDE/<T>-V2/; default: la de la carpeta del más nuevo)")
    ap.add_argument("--src", help="archivo fuente (pisa la búsqueda)")
    ap.add_argument("--con-rojo", metavar="MOTIVO",
                    help="final: entregar aunque el cierre no esté verde (sólo a pedido de Leandro; el motivo se imprime)")
    a = ap.parse_args(argv)
    tdir = tanda_dir(a.tanda)
    pdir = tdir / a.pieza
    if not pdir.is_dir():
        # «c2» del doc ↔ carpeta «ad2» (R68): si hay UNA sola carpeta con ese número, es ésa
        alt = [d.name for d in tdir.iterdir() if d.is_dir() and not d.name.startswith("_")
               and re.sub(r"\D", "", d.name) == re.sub(r"\D", "", a.pieza)]
        if len(alt) != 1:
            sys.exit(f"!! no existe {pdir}" + (f" — ¿quisiste {', '.join(alt)}?" if alt else ""))
        print(f"   ({a.pieza} no es carpeta: uso {alt[0]})")
        a.pieza, pdir = alt[0], tdir / alt[0]
    T, p = tdir.name, a.pieza

    if a.que == "cel":                                  # 18-11: la V sale de la carpeta de la fuente si no se pasa
        src, a.sufijo = (Path(a.src), a.sufijo or cel_de(tdir, p, a.sufijo)[1]) if a.src else cel_de(tdir, p, a.sufijo)
    elif a.src:
        src = Path(a.src)
    elif a.que == "musica":
        src = musica_de(tdir, p, pdir)
    elif a.que == "vo":
        src = vo_de(pdir)
    elif a.que == "final":
        src = final_de(tdir, p)
    else:
        src = next((f for f in (pdir / "edit" / "final_txt.mp4", pdir / "edit" / "final.mp4") if f.exists()), None)
    if not src or not src.exists():
        sys.exit(f"!! {T} {p}: no encuentro el archivo de «{a.que}»" + (f" ({src})" if src else ""))

    # ⛔ 11-10: un FINAL sólo sale con el cierre VERDE (o con rojos DECLARADOS) y el cierre más nuevo que el entregable.
    # La muestra (trabajo en curso) no se frena: se avisa.
    if a.que in ("final", "muestra", "cel") and not a.src:
        ce = cierre_de(tdir, p)
        malo = None
        if ce is None:
            malo = "no se pudo leer el cierre"
        else:
            fase, faltas = ce
            sin = [f for f in faltas if f.startswith(("rojo:", "informe: ROJO", "sin cierre"))]
            if fase in ("entregada CON ROJO", "FINAL EN ROJO") or sin:
                malo = f"{fase} · " + " · ".join(sin or faltas)[:300]
            elif any(f.startswith("cierre más viejo") for f in faltas):
                # corrección por la ruta `--hasta fx` (sin cierre, regla «corrección = sólo lo pedido"): la cubren las
                # ETAPAS, que corren solas antes de subs/fx y no dejan renderizar con rojo → aviso, no freno
                print("   ⚠ el cierre es más viejo que el entregable (corrección `--hasta fx`: la midieron las etapas)")
        if malo and a.que in ("final", "cel"):
            if not a.con_rojo:
                print(f"!! {T} {p}: NO se entrega — {malo}")
                print(f"   arreglar y `python editar.py {T} {p} --solo cierre` (o `--con-rojo \"<motivo>\"` si Leandro lo pidió)")
                return 1
            print(f"   ⚠⚠ ENTREGA CON ROJO a pedido («{a.con_rojo}»): {malo}")
        elif malo:
            print(f"   ⚠ muestra de trabajo EN CURSO (el cierre no está verde: {malo})")

    seg = f"-{a.seg:g}s" if a.seg else ""
    if a.que == "musica":
        dst, ext = DL / f"{T}-{p}-MUSICA{seg}.wav", ".wav"
    elif a.que == "vo":
        dst, ext = DL / f"{T}-{p}-VO{seg}.mp3", ".mp3"
    elif a.que == "final":
        dst, ext = DL / f"{T}-{p}{seg}.mp4", ".mp4"
    elif a.que == "cel":
        (tdir / "_cel").mkdir(exist_ok=True)
        v = "-" + re.sub(r"[^\w.-]+", "-", a.sufijo) if a.sufijo else ""
        dst, ext = tdir / "_cel" / f"{T}-{p}{v}{seg}-cel.mp4", ".mp4"
    else:
        suf = re.sub(r"[^\w.-]+", "-", a.sufijo or src.stem)
        dst, ext = DL / f"MUESTRA-{T}-{p}-{suf}{seg}.mp4", ".mp4"
    if a.seg and dst.name == dst.name.replace(seg, ""):
        sys.exit("!! el recorte no lleva -<N>s en el nombre: no se pisa el completo")

    recorte = ["-ss", f"{a.desde:.3f}", "-t", f"{a.seg:.3f}"] if a.seg else (["-ss", f"{a.desde:.3f}"] if a.desde else [])
    mismo_formato = src.suffix.lower() == ext
    if not recorte and mismo_formato and a.que != "cel":
        shutil.copy2(src, dst)
    else:
        if a.que == "cel":
            codec = CEL_ARGS
        elif ext == ".wav":
            codec = ["-vn", "-c:a", "pcm_s16le"]
        elif ext == ".mp3":
            codec = ["-vn", "-c:a", "libmp3lame", "-q:a", "2"]
        else:
            codec = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac",
                     "-b:a", "192k", "-movflags", "+faststart"]
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), *recorte, *codec, str(dst)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            sys.exit(f"!! ffmpeg falló:\n{r.stderr[-800:]}")
    d = dur(dst)
    print(f"{dst}  ·  {d:.2f} s" if d is not None else f"{dst}  ·  duración no medida")
    print(f"   fuente: {src}")
    if a.que == "cel":                 # copia de un final que ya sonó al entregarse
        return 0
    # Leandro 20-10: sonido en la PC cada vez que un video queda listo
    sys.path.insert(0, str(Path(__file__).resolve().parent / "comun"))
    from avisar_listo import sonar
    sonar()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
