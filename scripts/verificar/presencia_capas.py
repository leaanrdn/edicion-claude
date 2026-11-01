# -*- coding: utf-8 -*-
"""presencia_capas.py — GATE del cierre, NO declarable (24-10, § G / B2 del MAPA-PASOS-FUERA-DE-RUTA): mide que lo que se
DECLARÓ esté de verdad en el mp4. Un re-quemado (`--desde subs|cartel|fx`) borraba inserts, recuadros y el tono sin que nada lo viera.

    python scripts/verificar/presencia_capas.py <tanda> <adN> [--video <mp4>] [--base <mp4>] [--solo a|b|c] [-v]
    rc 0 = todo lo declarado está (o no aplica) · rc 1 = ROJO (líneas «!!») · rc 2 = argumentos

  (a) `_edicion.json[adN].post_fx`: cada paso está en el entregable, por DIFERENCIA contra `edit/_pre_post.mp4` (la base que deja
      `post_fx.py`; `--base` la cambia para calibrar). El TIPO de medición de cada paso y TODOS los umbrales viven en
      `scripts/comun/decisiones/post_fx.json` (registro `presencia.tipo` + § presencia_capas), no acá:
        · tipo `video` (insert_recuadro, insert_oido): cuadros dentro de la ventana; fracción de píxeles con |Δ| de gris > umbral
          (270x480) >= mínimo en todos (un re-encode de la misma base da 0,0 %).
        · tipo `audio_linea` (tinnitus): la línea de la banda (4 kHz) sube >= N dB contra la base Y su prominencia sobre la banda de
          referencia sube >= N dB (DIFERENCIAL: el umbral absoluto falla, el prototipo lo mostró: la voz ya tiene 4 kHz).
          01-11: con `sonido` declarado (grillo…) se miden las bandas de ESE sonido (`presencia.bandas_de` del registro →
          scripts/comun/decisiones/sonidos_tinnitus.json); sin `sonido`, las de 4 kHz de siempre.
      Sin `post_fx` declarado, o sin `_pre_post.mp4` (pieza anterior a post_fx): «no aplica» (no hay nada que medir).
  (b) `edit/zooms.json` aplicado: en cada ventana de zoom algún cuadro de `av_nosubs.mp4` difiere de `av_nosubs_sin_zoom.mp4`
      (|Δ| medio >= 1,0 y >= 2,5 x el ruido de un cuadro fuera de toda ventana). Sin `av_nosubs_sin_zoom.mp4` o sin zooms: no aplica.
  (c) `edit/final_sinmusica.mp4` (si hay `spine_fv4.wav` = FOUNDER) NO es más viejo que el entregable.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))

sys.path.insert(0, str(EDIC / "scripts" / "componer"))
import post_fx as PF  # noqa: E402  (registro de pasos y ventana_de: el gate no conoce ningún paso por nombre)

# ⛔ umbrales = decisión de Leandro, NO código: scripts/comun/decisiones/post_fx.json § presencia_capas (con fuente y fecha)
_D = PF.decisiones()["presencia_capas"]
UMBRAL_PX = _D["umbral_px_gris"]            # |Δ| de gris que cuenta como «píxel distinto»
FRAC_INSERT = _D["frac_insert_min"]         # fracción de píxeles distintos en cada cuadro de la ventana
CUADROS = _D["cuadros_por_ventana"]
DB_TONO = _D["db_tono_min"]                 # subida de la línea de 4 kHz y de su prominencia contra la base
LINEA_HZ, REF_HZ = _D["banda_linea_hz"], _D["banda_ref_hz"]
ZOOM_MIN, ZOOM_VECES = _D["zoom_delta_min"], _D["zoom_veces_ruido"]
SR = 22050


def _tanda(t):
    p = Path(t)
    if p.is_dir():
        return p.resolve()
    for c in (Path.home() / "Downloads" / t, Path.home() / "Downloads" / "FOUNDER" / t):
        if c.is_dir():
            return c
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tanda_nombre as TN
    return TN.dl_o(t, True)


def cuadro(v, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", str(v), "-frames:v", "1",
                        "-vf", "scale=270:480,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    return a.reshape(480, 270).astype(np.int16) if a.size == 270 * 480 else None


def dur(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def audio(v, t0, t1):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", str(v), "-vn", "-ac", "1",
                        "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)


def linea_4k(x, linea=None, ref=None):
    """(potencia de la línea 3.900-4.100 Hz, prominencia en dB sobre la mediana de 3,5-4,5 kHz). 01-11: `linea`/`ref` = las bandas
    de OTRO sonido (grillo: 4,5-4,7 / 4,1-5,1 kHz, de scripts/comun/decisiones/sonidos_tinnitus.json); sin ellas, las globales."""
    linea, ref = linea or LINEA_HZ, ref or REF_HZ
    if len(x) < 1024:
        return 0.0, 0.0
    f = np.fft.rfftfreq(len(x), 1 / SR)
    P = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    pico = float(P[(f >= linea[0]) & (f <= linea[1])].max())
    med = float(np.median(P[(f >= ref[0]) & (f <= ref[1])])) + 1e-20
    return pico, 10 * np.log10(max(pico, 1e-20) / med)


def bandas_paso(p, spec):
    """(linea_hz, ref_hz) del paso: `presencia.bandas_de` = parámetro con el sonido (sonido_tinnitus.bandas); None/legado → globales."""
    k = (spec.get("presencia") or {}).get("bandas_de")
    if not k or not p.get(k):
        return LINEA_HZ, REF_HZ
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import sonido_tinnitus as ST
    b = ST.bandas(p[k])
    return (LINEA_HZ, REF_HZ) if b is None else b


def frac_distinta(a, b):
    return float((np.abs(a - b) > UMBRAL_PX).mean()) if a is not None and b is not None else None


def chequeo_a(edit, ent, base, pasos, v):
    """Cada paso declarado se mide según `presencia.tipo` de SU entrada en el registro (video | audio_linea): sumar un paso nuevo
    del mismo tipo no toca este archivo. Un paso del registro sin `presencia` no se mide (se avisa)."""
    F = PF.fase("post_fx")
    rojo, ok, d_ent = [], [], dur(ent)
    for p in pasos:
        spec = F["pasos"].get(p.get("paso"))
        if spec is None:
            rojo.append(f"!! post_fx «{p.get('paso')}»: no está en el registro de pasos")
            continue
        tipo = (spec.get("presencia") or {}).get("tipo")
        etq = spec.get("etiqueta", p["paso"])
        w = PF.ventana_de(p, spec, edit)
        if tipo is None:
            ok.append(f"{etq}: sin medición declarada en el registro (no se mide)")
            continue
        if w is None:
            rojo.append(f"!! post_fx «{p.get('paso')}»: no pude saber su ventana")
            continue
        t0, t1 = w[0], min(w[1], d_ent - 0.05)
        if tipo == "audio_linea":
            try:
                lin, ref = bandas_paso(p, spec)
            except ValueError as e:
                rojo.append(f"!! post_fx «{p.get('paso')}»: {e}")
                continue
            pe, ge = linea_4k(audio(ent, t0, t1), lin, ref)
            pb, gb = linea_4k(audio(base, t0, t1), lin, ref)
            sube, prom = 10 * np.log10(max(pe, 1e-20) / max(pb, 1e-20)), ge - gb
            son = f" ({p['sonido']})" if p.get("sonido") else ""
            msg = f"{etq}{son} {t0:g}-{t1:g} s: línea {lin[0] / 1000:g}-{lin[1] / 1000:g} kHz {sube:+.1f} dB · prominencia {prom:+.1f} dB (piden >= {DB_TONO:g})"
            bien = sube >= DB_TONO and prom >= DB_TONO
            (ok if bien else rojo).append(msg if bien else f"!! FALTA el {etq} · " + msg)
        else:
            fr = [frac_distinta(cuadro(ent, t0 + (t1 - t0) * q), cuadro(base, t0 + (t1 - t0) * q)) for q in CUADROS]
            fr = [x for x in fr if x is not None]
            msg = f"{etq} {t0:g}-{t1:g} s: píxeles distintos " + "/".join(f"{x * 100:.1f}" for x in fr) + f" % (piden >= {FRAC_INSERT * 100:g} en todos)"
            bien = bool(fr) and min(fr) >= FRAC_INSERT
            (ok if bien else rojo).append(msg if bien else f"!! FALTA el {etq} en el entregable · " + msg)
    return rojo, ok


def chequeo_b(edit):
    zj, av, sz = edit / "zooms.json", edit / "av_nosubs.mp4", edit / "av_nosubs_sin_zoom.mp4"
    if not zj.exists() or not av.exists() or not sz.exists():
        return [], ["(b) zooms: no aplica (falta zooms.json o av_nosubs_sin_zoom.mp4)"]
    Z = json.loads(zj.read_text(encoding="utf-8"))
    if not Z:
        return [], ["(b) zooms: no aplica (zooms.json vacío)"]
    d = dur(av)
    fuera = [t for t in np.linspace(0.3, max(d - 0.3, 0.4), 12) if not any(z["t0"] - 0.1 <= t <= z["t1"] + 0.1 for z in Z)]
    ruido = 0.3
    if fuera:
        dif = [float(np.abs(cuadro(av, t) - cuadro(sz, t)).mean()) for t in fuera[:3]
               if cuadro(av, t) is not None and cuadro(sz, t) is not None]
        ruido = max(dif) if dif else ruido
    rojo, ok = [], []
    for z in Z:
        t0, t1 = float(z["t0"]), min(float(z["t1"]), d - 0.05)
        ts = [t0 + (t1 - t0) * q for q in (0.15, 0.4, 0.65, 0.9)]
        m = max((float(np.abs(a - b).mean()) for a, b in ((cuadro(av, t), cuadro(sz, t)) for t in ts) if a is not None and b is not None),
                default=0.0)
        msg = f"zoom {z['t0']:g}-{z['t1']:g} s ({z.get('tipo', 'progresivo')} x{z.get('f', '?')}): |Δ| medio {m:.2f} (ruido {ruido:.2f})"
        bien = m >= ZOOM_MIN and m >= ZOOM_VECES * ruido
        (ok if bien else rojo).append(msg if bien else "!! zoom NO aplicado en av_nosubs.mp4 (se perdió en un build?) · " + msg)
    return rojo, ok


def chequeo_c(edit, ent):
    fsm = edit / "final_sinmusica.mp4"
    if not (edit / "spine_fv4.wav").exists():
        return [], ["(c) final_sinmusica: no aplica (no es FOUNDER)"]
    if not fsm.exists():
        return [], ["(c) final_sinmusica: no existe todavía (lo hace el cierre)"]
    if fsm.stat().st_mtime < ent.stat().st_mtime:
        return [f"!! final_sinmusica.mp4 es MÁS VIEJO que el entregable ({ent.name}): el hook del completo saldría con el video anterior → "
                f"python scripts/componer/final_sinmusica.py <T> {edit.parent.name} --out \"{ent}\""], []
    return [], ["(c) final_sinmusica al día"]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    ap.add_argument("--video"); ap.add_argument("--base"); ap.add_argument("--solo", choices=["a", "b", "c"])
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args(argv)
    tanda = _tanda(a.tanda)
    edit = tanda / a.pieza / "edit"
    if a.video:
        ent = Path(a.video)
    else:
        import editar
        ent = editar.entregable(tanda, a.pieza, editar.Cfg(tanda))[0]
    if not ent.exists():
        print(f"!! no existe el entregable {ent}")
        return 2
    try:
        E = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        E = {}
    pasos = (E.get(a.pieza) or {}).get("post_fx") or []
    rojo, ok = [], []
    if a.solo in (None, "a"):
        base = Path(a.base) if a.base else edit / "_pre_post.mp4"
        if not pasos:
            ok.append("(a) post_fx: no aplica (no hay pasos declarados)")
        elif not base.exists():
            ok.append(f"(a) post_fx: no aplica ({base.name} no existe: pieza anterior a post_fx o fx aún sin correr)")
        else:
            r, o = chequeo_a(edit, ent, base, pasos, a.v)
            rojo += r; ok += o
    if a.solo in (None, "b"):
        r, o = chequeo_b(edit)
        rojo += r; ok += o
    if a.solo in (None, "c"):
        r, o = chequeo_c(edit, ent)
        rojo += r; ok += o
    for l in rojo:
        print(l)
    if a.v or rojo:
        for l in ok:
            print("   " + l)
    if rojo:
        print(f"ROJO presencia_capas {a.pieza}: {len(rojo)} capa(s) declarada(s) NO están en el mp4 (NO declarable)")
        return 1
    print(f"OK — presencia_capas {a.pieza}: lo declarado está en el entregable ({len(ok)} chequeo(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
