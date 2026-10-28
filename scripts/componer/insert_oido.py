# -*- coding: utf-8 -*-
"""insert_oido.py — pega el INSERT DEL OÍDO (imagen con zoom lento, recuadro SIN borde) sobre un video, desde `adN/edit/_insert_oido.json`.

    python scripts/componer/insert_oido.py <proyecto> <pieza> --video <base.mp4> --out <salida.mp4> [--json <otro.json>] [--seco] [--fade S]

⛔ 21-10 (Leandro, «inserts SIEMPRE en seco»): entra y sale al CORTE, fade 0 por default. `--fade 0.15` (o "fade" en el json) = el fade
viejo, SÓLO con orden de Leandro. Se pasa explícito a insert_recuadro (no depende de su default).

Hace en UN comando los 3 pasos que se hacían a mano (19-10, H39/H40; IMPREVISTOS «el insert del oído»):
  1) imagen -> recorte CUADRADO centrado -> escala 1640 -> `zoompan` 1,00 -> 1,08 (N = round((hasta-desde+0,1)*30) cuadros, 30 fps)
     a un mp4 cuadrado de 820 px  (se GUARDA en `adN/edit/_insert_oido.mp4`: ya no hay que reconstruirlo);
  2) `insert_recuadro.py <mp4> --video <base> --out-video <out> --desde --hasta --ancho-pct 38 --pegado auto` (SIN borde; 22-10: pegado a la cabeza, ya no y=1480);
  3) la salida queda con los MISMOS cuadros que la base (insert_recuadro ya no alarga: 19-10).
JSON (`<proyecto>/adN/edit/_insert_oido.json`): imagen (ruta absoluta, relativa a Downloads/ o a EdicionClaude/), desde, hasta,
ancho_pct (38), y ("auto" = pegado; o un N fijo), borde (false). Las claves extra (zoom, version, fecha, mp4) se ignoran/actualizan.
27-10 22:xx (H66 ad5: el editor sacó a mano un PNG de un clip del banco y el gate `broll_reuso_founder` no vio el clip):
"imagen" puede ser un CLIP (.mp4/.mov…) + "t_clip" (s, default 0): saca ese cuadro a `edit/_insert_oido_cuadro.png` y lo usa;
el json queda con la ruta del clip → el índice de entregados lo cuenta como usado. PNG hecho a mano → poner "origen": <clip>
en el json (o `scripts/banco/registrar_broll.py … --cuadro`); si la imagen vive en el proyecto y no hay "origen", AVISA.
Nunca escribe sobre `--video`; `--out` debe ser otro archivo. El `hook_mas_cuerpo.py` lo llama solo sobre el completo.
Exit: 0 ok · 2 falta json/imagen/base · 1 ffmpeg falló.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC / "scripts"))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
try:
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # noqa: BLE001
    def kwargs_sin_ventana(detach=False):
        return {}

PY = "C:/Program Files/Python312/python.exe"   # el del PATH no siempre tiene PIL/cv2 (IMPREVISTOS 19-10)
VIDEO_EXT = (".mp4", ".mov", ".webm", ".mkv", ".m4v")
LADO = 820
FPS = 30


def carpeta_proyecto(p):
    pr = Path(p)
    if pr.is_absolute():
        return pr
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tanda_nombre as TN
    return TN.dl_o(p, True)


def resolver_imagen(s):
    p = Path(s)
    for c in ([p] if p.is_absolute() else [DL / s, EDIC / s, EDIC / s.replace("EdicionClaude/", "", 1)]):
        if c.exists():
            return c
    return None


def hacer_mp4(img, desde, hasta, out_mp4):
    n = max(2, round((hasta - desde + 0.1) * FPS))
    vf = (f"crop='min(iw,ih)':'min(iw,ih)',scale=1640:1640,"
          f"zoompan=z='1+0.08*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={LADO}x{LADO}:fps={FPS},format=yuv420p")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(img), "-vf", vf, "-frames:v", str(n),
                        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-an", str(out_mp4)],
                       capture_output=True, text=True, **kwargs_sin_ventana())
    if r.returncode:
        print(r.stderr[-1500:])
        sys.exit(1)
    return n


def pegar(proy, ad, base, out, json_path=None, seco=False, fade=None):
    """Devuelve 0 si pegó. Reutilizable desde hook_mas_cuerpo (misma firma que la CLI)."""
    jp = Path(json_path) if json_path else proy / ad / "edit" / "_insert_oido.json"
    if not jp.exists():
        print(f"!! {ad}: no hay {jp}")
        return 2
    cfg = json.loads(jp.read_text(encoding="utf8"))
    img = resolver_imagen(cfg["imagen"])
    if not img:
        print(f"!! {ad}: no encuentro la imagen del insert: {cfg['imagen']}")
        return 2
    base, out = Path(base), Path(out)
    if not base.exists():
        print(f"!! {ad}: no existe el video base {base}")
        return 2
    if base.resolve() == out.resolve():
        print("!! --out no puede ser el mismo archivo que --video (lo entregado no se pisa)")
        return 2
    if img.suffix.lower() in VIDEO_EXT:   # 27-10 22:xx: imagen = CLIP → se saca el cuadro acá (el json conserva el clip)
        cuadro = jp.with_name("_insert_oido_cuadro.png")
        t = float(cfg.get("t_clip", 0) or 0)
        print(f"{ad}: imagen = clip {img.name} → cuadro t={t:.2f} s → {cuadro.name}")
        if not seco:
            r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t}", "-i", str(img), "-frames:v", "1", str(cuadro)],
                               capture_output=True, text=True, **kwargs_sin_ventana())
            if r.returncode or not cuadro.exists():
                print(r.stderr[-1500:])
                return 1
        img = cuadro
    elif not cfg.get("origen") and "/founder/" in img.as_posix().lower():
        print(f"   ~ AVISO {ad}: la imagen {img.name} vive en el proyecto y el json no dice de qué clip salió: si es un cuadro de un "
              f"b-roll, poné \"imagen\": <clip> + \"t_clip\" (o \"origen\": <clip>) — si no, broll_reuso_founder no lo cuenta")
    desde, hasta = float(cfg["desde"]), float(cfg["hasta"])
    ancho = cfg.get("ancho_pct", 38)
    # (HF 22-10) default nuevo: "auto" = pegado a la cabeza (abajo del cuello/sub o arriba del pelo, el lado con más aire). "y": N = fijo (viejo).
    y = cfg.get("y", "auto")
    pegado = cfg.get("pegado") or (y if isinstance(y, str) else None)
    if pegado is not None and pegado not in ("auto", "abajo", "arriba"):
        pegado = "auto"
    y = None if pegado else int(y)
    mp4 = jp.with_suffix(".mp4")
    print(f"{ad}: insert {img.name} {desde:.2f}-{hasta:.2f} s · ancho {ancho} % · {'pegado ' + pegado if pegado else 'y ' + str(y)} · {'CON' if cfg.get('borde') else 'sin'} borde")
    if seco:
        return 0
    n = hacer_mp4(img, desde, hasta, mp4)
    cmd = [PY if Path(PY).exists() else sys.executable, str(EDIC / "scripts" / "componer" / "insert_recuadro.py"), str(mp4),
           "--video", str(base), "--out-video", str(out), "--desde", f"{desde}", "--hasta", f"{hasta}",
           "--ancho-pct", f"{ancho}", "--out-png", str(jp.with_name("_insert_oido_placa.png")),
           "--info-json", str(jp.with_name("_insert_oido_pos.json"))]
    cmd += ["--pegado", pegado] if pegado else ["--y", str(y)]
    if cfg.get("borde"):
        cmd.append("--con-borde")
    # 21-10 (Leandro: «inserts SIEMPRE en seco»): fade 0 por default, pasado EXPLÍCITO a insert_recuadro (no depende de su default).
    # `--fade S` (o "fade" en el json) lo vuelve a pedir: sólo con orden de Leandro.
    fd = fade if fade is not None else cfg.get("fade", 0.0)
    cmd += ["--fade", f"{float(fd)}"]
    print(f"   insert {'EN SECO (fade 0)' if not float(fd) else 'con fade ' + str(fd) + ' s'}")
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", **kwargs_sin_ventana())
    if r.stdout.strip():
        print("   " + "\n   ".join(l for l in r.stdout.strip().splitlines() if "PEGADO" in l or "NO ENTRA" in l))
    if r.returncode:
        print((r.stdout + r.stderr)[-1500:])
        return 2 if r.returncode == 2 else 1       # 2 = no entra pegado: full breve (reglas/BROLL.md)
    print(f"   zoom mp4 {n} cuadros -> {mp4.name} · salida {out}")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto")
    ap.add_argument("pieza")
    ap.add_argument("--video", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--json", default=None)
    ap.add_argument("--seco", action="store_true", help="solo muestra qué haría (dry-run; NO es el fade)")
    ap.add_argument("--fade", type=float, default=None, help="fade in/out en s (default 0 = EN SECO, regla 21-10; 0.15 = el viejo)")
    a = ap.parse_args()
    sys.exit(pegar(carpeta_proyecto(a.proyecto), a.pieza, a.video, a.out, a.json, a.seco, a.fade))


if __name__ == "__main__":
    main()
