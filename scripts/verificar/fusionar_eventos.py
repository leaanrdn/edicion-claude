"""fusionar_eventos.py - pasa la linea de tiempo de EVENTOS (eventos_video.py) sobre el mejor resultado del analisis y PISA lo que
los eventos miden mejor. Sin Claude, sin API externa.

Uso (PYTHONUTF8=1, `.venv-voz/Scripts/python.exe`):
    python scripts/verificar/fusionar_eventos.py <dir_base> <dir_videos> <dir_salida> [--solo R68-jj3] [--cache-dir <dir>]
        dir_base   = JSON de planos con el esquema de analisis/verdad-referencias/README.md (p. ej. `_paso-ABC2/`)
        dir_videos = <ref>.mp4 con el mismo nombre que el JSON (referencias/verdad/)
Por cada `<ref>.json` escribe `<salida>/<ref>.json` = copia de la base con:
  subtitulo.y_centro / altura_fija   medidos por OCR de pocos cuadros (se conserva el estilo de la base)
  planos[].movimiento                fijo / zoom_paneo / video / indeterminado (+ movimiento_detalle; un plano partido trae movimiento_mitades)
  planos[].actividad_tramos          <= 2 tramos con su punto de cambio (solo planos de video)
  planos[].apertura / .salida        efecto SOLO del plano que entra / sale (desenfoque / zoom / fundido / deslizamiento, o seco); si el
                                     efecto toca a los DOS planos: tipo None + `transicion` (03-10, criterio Leandro)
  planos[].medio                     foto si fijo, video si video; zoom_paneo / indeterminado / a-roll: se queda el de la base
                                     (zoom_paneo = el movimiento lo explica una transformacion global; una foto con zoom y un video de una
                                     persona quieta filmada con zoom dan el mismo residuo: no decide el medio)
  overlays[]                         los de la base con t0/t1 corregidos si un elemento medido los solapa (marca `_t_fuente`)
  overlays_eventos[]                 los overlays que EMITIO eventos_video (no heredados de la base): t0, t1, caja, fuente, texto
  eventos                            la salida completa de eventos_video (cortes, elementos insert/pip/overlay con apertura, bandas del
                                     subtitulo por tramo, textos con su tiempo, composiciones parciales con su costura, tiempos por etapa,
                                     cuadros de OCR)
Nada va por nombre de video, de archivo ni por tiempo.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eventos_video as ev  # noqa: E402

TOL_T = 1.0   # un overlay de la base se corrige con el elemento medido si sus tiempos distan <= esto


def _solape(a, b):
    return max(0.0, min(a["t1"], b["t1"]) - max(a["t0"], b["t0"]))


def fusionar(base, res):
    out = json.loads(json.dumps(base))
    s = res.get("subtitulo") or {}
    if s.get("hay"):
        sub = out.get("subtitulo") or {}
        sub["y_centro"] = s["y_centro"]
        sub["altura_fija"] = s["altura_fija"]
        sub["_pos_fuente"] = "eventos_video (OCR de %d cuadros)" % s.get("n_obs", 0)
        out["subtitulo"] = sub
    for p, m in zip(out["planos"], res["planos_medidos"]):
        mv = m["movimiento"]
        p["movimiento"] = mv["movimiento"]
        p["movimiento_detalle"] = {k: v for k, v in mv.items() if k != "movimiento"}
        if "actividad_tramos" in m:
            p["actividad_tramos"] = m["actividad_tramos"]
        if "movimiento_mitades" in m:
            p["movimiento_mitades"] = m["movimiento_mitades"]
        p["apertura"] = m["apertura"]
        p["salida"] = m["salida"]
        if p.get("quien") != "aroll":
            # `zoom_paneo` = el movimiento lo explica UNA transformacion global (un still con zoom, pero tambien un video de una persona quieta
            # filmada con zoom / camara en mano: en R68 jj2 x2 y jj4 el residuo es igual al de una foto). No distingue foto de video: NO pisa el
            # `medio` de la base. Solo `fijo` (nada se mueve) y `video` (algo se mueve de otra forma) deciden.
            if mv["movimiento"] == "fijo":
                p["medio"] = "foto"
            elif mv["movimiento"] == "video":
                p["medio"] = "video"
    els = res["elementos"]
    for o in out.get("overlays") or []:
        c = [e for e in els if _solape(o, e) >= 0.3]
        if c:
            e = max(c, key=lambda e: _solape(o, e))
            if abs(e["t0"] - o["t0"]) <= TOL_T and abs(e["t1"] - o["t1"]) <= TOL_T:
                o["_t_base"] = [o["t0"], o["t1"]]
                o["t0"], o["t1"] = e["t0"], e["t1"]
                o["_t_fuente"] = "eventos_video"
    # overlays EMITIDOS por los eventos (no los heredados de la base): se listan aparte para medirlos y para quien no tenga base
    out["overlays_eventos"] = [{"t0": e["t0"], "t1": e["t1"], "tipo": "overlay", "caja": e.get("caja"), "fuente": e.get("fuente"),
                                "texto": (e.get("textos") or [{}])[0].get("texto")} for e in els if e["tipo"] == "overlay"]
    out["eventos"] = {k: v for k, v in res.items() if k not in ("planos_medidos", "_lineas_ocr")}
    out["eventos"]["_lineas_ocr"] = res.get("_lineas_ocr")
    out["_meta_eventos"] = "eventos_video.py + fusionar_eventos.py (determinista; OCR de pocos cuadros)"
    return out


def main(argv):
    a = [x for x in argv]
    solo, cache = None, None
    if "--solo" in a:
        i = a.index("--solo"); solo = a[i + 1]; del a[i:i + 2]
    if "--cache-dir" in a:
        i = a.index("--cache-dir"); cache = a[i + 1]; del a[i:i + 2]
    base_dir, vid_dir, out_dir = map(Path, a[:3])
    out_dir.mkdir(parents=True, exist_ok=True)
    tiempos = {}
    for f in sorted(base_dir.glob("*.json")):
        if f.name.startswith("_") or (solo and f.stem != solo):
            continue
        video = vid_dir / (f.stem + ".mp4")
        if not video.exists():
            print(f"sin video para {f.stem}")
            continue
        base = json.loads(f.read_text(encoding="utf-8"))
        t = time.time()
        res = ev.analizar_completo(video, base["planos"], cache or str(out_dir / "_cache_ocr"))
        res["_tiempo_total_s"] = round(time.time() - t, 2)
        fus = fusionar(base, res)
        (out_dir / f.name).write_text(json.dumps(fus, ensure_ascii=False, indent=1, default=ev._json_np), encoding="utf-8")
        tiempos[f.stem] = res["_tiempos"] | {"total_s": res["_tiempo_total_s"], "dur_video_s": res["dur_s"]}
        print(f"{f.stem}: {res['_tiempo_total_s']} s ({res['dur_s']} s de video) · {len(res['elementos'])} elementos · "
              f"OCR {res.get('_ocr_cuadros', 0)}+{res.get('_ocr_cuadros_elementos', 0)} cuadros", flush=True)
    (out_dir / "_tiempos.json").write_text(json.dumps(tiempos, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
