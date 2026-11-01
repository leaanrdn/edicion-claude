# -*- coding: utf-8 -*-
"""tinnitus_en_clip.py — pone un sonido de TINNITUS (default: el tono de 4 kHz de siempre) sobre UNA ventana elegida a mano.

    python scripts/componer/tinnitus_en_clip.py <carpeta pieza> <entregable.mp4> T0 T1 [--sonido grillo|4000|<ruta>] [--db 12] [--dry]
    python scripts/componer/tinnitus_en_clip.py <carpeta pieza> <entregable.mp4> --desde-tramo-que-dice grillo [--tramo-min 1.0]
                                                [--ocurrencia N] [--sonido grillo] [--db 12] [--dry]

Para cuando `sonido_broll.py` no elige el clip pedido (p. ej. «el b-roll que entra DESPUÉS de decir pitido en el oído»:
el script sólo toma el clip que CONTIENE el inicio de la mención). Misma receta que sonido_broll: nivel = `--db` (12)
por debajo de la voz de ese tramo (RMS de los 50 ms más fuertes), fades 0,06/0,25 s, la mezcla de la pieza no se toca
(limitador local por bloques de 10 ms sólo sobre lo agregado). Parte de `edit/_sonido_broll_base.mp4` si el entregable
es el que dejó sonido_broll (idempotente); si no, del entregable tal cual. Va DESPUÉS de `editar.py --hasta fx`
(con `"sonido_broll": {"ambiente": false}` para que no suene el ambiente en ese mismo clip: nunca dos sonidos a la vez).
Lo normal es DECLARARLO (`post_fx.py <T> <adN> --agregar tinnitus …`, mismos flags): editar.py lo repite solo en `fx`.

01-11 (Leandro, H66 R4 ad4: «sonido de tinnitus GRILLO desde el tramo que se nombre (si es muy poco tiempo, desde el anterior)»):
  --sonido       nombre corto de `scripts/comun/decisiones/sonidos_tinnitus.json` (`4000` = default, `grillo`) o ruta a un archivo.
                 Sin `--sonido` = el tono de siempre, leído bit a bit como antes. Si la ventana es más larga que el archivo (el grillo
                 dura 1,5 s) va en LOOP sobre su parte estable con crossfade de 0,1 s (empalme por correlación: sin clic). Fades del
                 registro (grillo 0,06/0,15 s). El nivel es el mismo `--db` bajo la voz que el tono (+ `ajuste_db` del registro, 0).
  --desde-tramo-que-dice PALABRA(S)  ventana MECÁNICA en vez de T0 T1 (sonido_tinnitus.ventana_por_tramo): t0 = inicio del tramo de
                 sub (master.ass) donde se dice; si ese tramo dura < `--tramo-min` (1,0 s), t0 = inicio del tramo ANTERIOR; t1 = fin
                 del tramo de sub de la última palabra de esa oración (tope +0,25 s y el final del video); mínimo 1,2 s.
`_sonido_broll.json` registra `sonido` y `lineas_hz` (audio_agregado acepta ESOS tonos dentro de la ventana declarada).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "comun"))
import sonido_broll as SB  # noqa: E402
import sonido_tinnitus as ST  # noqa: E402

TONO_MIN_S = 1.2  # Leandro 24-10: el tinnitus nunca dura menos de 1,2 s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pieza")
    ap.add_argument("entregable")
    ap.add_argument("t0", type=float, nargs="?")
    ap.add_argument("t1", type=float, nargs="?")
    ap.add_argument("--db", type=float, default=12.0)
    ap.add_argument("--sonido", help="grillo | 4000 (default) | <ruta>  (scripts/comun/decisiones/sonidos_tinnitus.json)")
    ap.add_argument("--desde-tramo-que-dice", dest="tramo_dice", metavar="PALABRA")
    ap.add_argument("--tramo-min", type=float, help="tramo más corto que esto → desde el anterior (default del registro: 1,0 s)")
    ap.add_argument("--ocurrencia", type=int, default=1)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    pieza, ent = Path(a.pieza), Path(a.entregable)
    try:
        spec = ST.resolver(a.sonido)
    except ValueError as e:
        sys.exit(f"⛔ {e}")
    if not spec["ruta"].exists():
        sys.exit(f"⛔ falta el archivo del sonido «{spec['nombre']}»: {spec['ruta']}")
    if a.tramo_dice:
        try:
            a.t0, a.t1, info = ST.ventana_por_tramo(pieza, a.tramo_dice, a.tramo_min, a.ocurrencia)
        except (ValueError, OSError) as e:
            sys.exit(f"⛔ --desde-tramo-que-dice: {e}")
        print(f"   ventana por tramo «{a.tramo_dice}»: tramo {info['tramo']} «{info['tramo_texto']}»"
              + (f" < {a.tramo_min or ST.registro()['ventana_por_tramo']['tramo_min_s']:g} s → desde el anterior "
                 f"{info['tramo_anterior']} «{info['tramo_anterior_texto']}»" if info["anterior"] else "")
              + f" · fin de oración «{info['ultima']}» {info['t_ultima_fin']:g} s → {a.t0:g}-{a.t1:g} s"
              + (f" (estirado al mínimo: {', '.join(info['estirado'])})" if info["estirado"] else ""))
    elif a.t0 is None or a.t1 is None:
        sys.exit("⛔ falta la ventana: T0 T1 o --desde-tramo-que-dice PALABRA")
    # 24-10 (Leandro): «el sonido de tinnitus NO debe durar menos de 1.2segs» (H63-V2 ad2/ad4/ad5 salieron con 0,70-0,84 s).
    if a.t1 - a.t0 < TONO_MIN_S - 1e-6:
        sys.exit(f"⛔ tono de {a.t1 - a.t0:.2f} s: el tinnitus dura como MÍNIMO {TONO_MIN_S} s (Leandro 24-10). "
                 f"Ventana ≥ {TONO_MIN_S} s (reglas/TRANSICIONES-RITMO-SONIDO.md § Sonido sobre el b-roll).")
    edit = pieza / "edit"
    base, info_p = edit / "_sonido_broll_base.mp4", edit / "_sonido_broll.json"
    st = ent.stat()
    info = json.loads(info_p.read_text(encoding="utf-8")) if info_p.exists() else {}
    if info.get("salida") == [st.st_size, st.st_mtime_ns] and base.exists():
        src = base                                   # el entregable ya es base + sonidos: se parte de la base limpia
    else:
        src = ent                                    # entregable recién salido de fx = base limpia
        if not a.dry:
            shutil.copy2(ent, base)
            src = base
    SB.CH = SB.canales(src)
    mix = SB.leer_audio(src)
    d = a.t1 - a.t0
    i0 = int(a.t0 * SB.SR)
    n_ven = max(0, min(int(round(d * SB.SR)), len(mix) - i0))
    if spec.get("legado"):
        tono = SB.leer_audio(spec["ruta"], 0, d)     # el tono de siempre: MISMA lectura que antes (bit a bit)
        if tono is not None and len(tono) < n_ven:   # ventana más larga que el archivo (antes quedaba muda al final) → loop
            tono = ST.senal(spec, n_ven, SB.CH)
    else:
        tono = ST.senal(spec, n_ven, SB.CH)
    ref = SB.voz_db(mix, a.t0, a.t1)
    db = a.db - float(spec.get("ajuste_db") or 0)
    g = 10 ** ((ref - db - SB.rms_db(tono)) / 20)
    fin, fout = (spec.get("fades_s") or [0.06, 0.25])[:2]
    tono = SB.fades(tono * g, fin, fout)
    out = mix.copy()
    n = min(len(tono), len(out) - i0)
    out[i0:i0 + n] += tono[:n]
    print(f"   tinnitus_en_clip: {spec['nombre']} {a.t0:.3f}-{a.t1:.3f} s ({a.db:g} dB bajo la voz {ref:.1f} dB"
          + (f", ajuste {spec['ajuste_db']:+g} dB" if spec.get("ajuste_db") else "") + ")")
    if a.dry:
        return 0
    add = out - mix
    lim = np.ones(len(out), dtype=np.float32)
    if np.any(np.abs(out) > 0.95):
        gg = np.min(np.clip((0.95 - np.abs(mix)) / np.maximum(np.abs(add), 1e-9), 0.0, 1.0), axis=1)
        b = 480
        nb = -(-len(gg) // b)
        gb = np.minimum.reduceat(gg, np.arange(0, len(gg), b))
        gb = np.minimum(gb, np.minimum(np.r_[gb[1:], 1.0], np.r_[1.0, gb[:-1]]))
        lim = np.minimum(np.interp(np.arange(len(gg)), np.arange(nb) * b + b / 2, gb).astype(np.float32), gg)
        out = mix + add * lim[:, None]
    print(f"   tinnitus_en_clip: pico {float(np.max(np.abs(out))):.3f} (base {float(np.max(np.abs(mix))):.3f})")
    tmp_wav, tmp_mp4 = edit / "_tin_clip.f32", edit / "_tin_clip_tmp.mp4"
    out.astype(np.float32).tofile(tmp_wav)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-f", "f32le", "-ar", str(SB.SR), "-ac", str(SB.CH),
                        "-i", str(tmp_wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", str(tmp_mp4)], capture_output=True, text=True)
    tmp_wav.unlink(missing_ok=True)
    if r.returncode:
        print("   !! ffmpeg falló:\n" + r.stderr[-800:])
        return 1
    os.replace(tmp_mp4, ent)
    st = ent.stat()
    son = {"tipo": "tinnitus", "t0": a.t0, "t1": a.t1, "voz_db": round(ref, 1), "db_bajo_voz": a.db, "clip": "manual"}
    if not (spec.get("legado") and not a.sonido):    # el default sin --sonido escribe lo MISMO que antes
        son.update(sonido=spec["nombre"], lineas_hz=ST.lineas(spec))
    if a.tramo_dice:
        son["tramo_dice"] = a.tramo_dice
    info_p.write_text(json.dumps({"salida": [st.st_size, st.st_mtime_ns], "sonidos": [son], "agregados_x": 1.0},
                                 ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
