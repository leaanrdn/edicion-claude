#!/usr/bin/env python
"""onda_placa.py — PLACA DE ONDA (video mudo, SIN texto): un TRAZO DE AUDIO sobre fondo oscuro que cambia de ESTADO con
la voz. Nació para H67-R1 ad2 (27-10): la mitad de ARRIBA de un split `orden: clip_arriba` (Gonza abajo) — onda BLANCA
que ondula (el ruido de hoy) · LÍNEA PLANA dorada (el silencio) · onda ROJA que se agita (el zumbido) · línea plana dorada
con zoom seco en «noche». Determinista (numpy + OpenCV, sin IA, sin Remotion): ~2-4 s por estado.

  python scripts/componer/onda_placa.py --out <pieza>/broll/h67-ad2-onda.mp4 \
      --estados "ondula@0@1.88,plana@1.88@3.34,agitada@3.34@4.37,plana@4.37@6.02" --zoom 5.68@1.35 \
      [--transcript <pieza>/edit/transcripts/01.json] [--split-json <pieza>/edit/split.json [--pisar] [--delta auto|N]] \
      [--cola 0.25] [--costura 960 --fundido 100] [--fondo 1A1A1A] [--grosor 9] [--nota "…"] \
      [--tira Downloads/MUESTRA-x.png --tira-t 1.0,2.6,3.8,5.0,5.9] [--cuadros <carpeta>]

⛔ TOPE (Leandro 27-10): la onda NO tiene la exención de la pizarra (`pizarra_placa.py`, marca «origen: pizarra_placa»):
cada ESTADO sale en SU mp4 (`<out>-o1.mp4`, `-o2`…, un plano de split cada uno) y cada mp4 dura ≤ 2,2 s
(`tope_broll.TOPE_BROLL_S`); un estado más largo corta con error (partirlo en dos estados). Nombres y contenido distintos →
ningún gate los toma por el mismo clip repetido (todos comparan por nombre de archivo). Con `--out …-onda.mp4` los nombres
terminan en `-onda-oN`: `broll_reuso_founder` los reconoce como placa generada (no es un clip del banco ni una copia).

--estados  nombre[:RRGGBB]@t0@t1 (lista con coma; segundos de la PIEZA = los del split.json; el editor los re-mide contra
           la voz de SU timeline y re-renderiza con el mismo --out):
             ondula   onda suave que ondula (3 senos que viajan, envolvente que se apaga en las puntas) · default BLANCO
             plana    LÍNEA PLANA con puntas redondeadas (el silencio) · default DORADO C8941E
             agitada  onda alta y nerviosa que cambia en cada cuadro (5 senos, fase con temblor fijo por semilla) · ROJO E53935
--zoom     t@factor (lista con coma): ZOOM SECO mantenido desde t (segundos de pieza) sobre el centro de la onda; vale en el
           mp4 del estado que contiene t (también en su cola). Trazo y halo escalan con el zoom; `t@1` vuelve.
--cola     segundos de MÁS al final de cada mp4 (el mismo estado sigue) para que el editor tenga margen si el plano queda un
           poco más largo (split_aroll ESTIRA un clip más corto que el plano). Default 0,25; nunca pasa el tope de 2,2 s.
--costura/--fundido  los MISMOS del split.json (default 960/100). Sale 1080×1920, NO 1080×960: split_aroll hace cover a
           1080×1920 y deja visible `costura + fundido/2` filas desde `franja_y`; la onda se centra en lo visible
           (0 → costura − fundido/2 − 40 px, como la pizarra; el sub CHICO en la costura queda libre).
--transcript  palabras de cada estado (sidecar y consola) · --split-json  escribe el split.json de EJEMPLO (un plano por
           estado; no pisa uno existente sin --pisar) · --delta  delta de esos planos (default auto; ⚠ con varios planos
           seguidos «auto» se mide POR PLANO y Gonza puede saltar unos px en cada corte → poner el MISMO número en todos:
           el que imprime `split_aroll` en el 1.er build).
Sidecar `<mp4>.json` por estado: «origen: onda_placa», estado, color, t0/t1 de pieza, palabras, duración, bytes/sha1.
NO es la marca de la pizarra: no exime del tope ni de nada.
"""
import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np

W, H, FPS = 1080, 1920, 30
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import tope_broll as TB  # noqa: E402

ORIGEN = "onda_placa"
COLOR = {"ondula": "FFFFFF", "plana": "C8941E", "agitada": "E53935"}
X0, X1, NP = 0.08, 0.92, 900          # extremos de la onda (fracción del ancho) y puntos del trazo
AMP = {"ondula": 0.38, "plana": 0.0, "agitada": 0.72}     # amplitud (fracción de media franja visible)


def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def palabras(words, t0, t1):
    """palabras cuyo centro cae en [t0, t1)."""
    return " ".join(str(w.get("word", w.get("text", ""))).strip() for w in words
                    if t0 - 1e-6 <= (float(w["start"]) + float(w["end"])) / 2 < t1 - 1e-6)


def leer_words(transcript):
    if not transcript:
        return []
    d = json.loads(Path(transcript).read_text(encoding="utf-8"))
    return d.get("words") or [w for s in d.get("segments", []) for w in s.get("words", [])]


def nombre_salida(out, i):
    out = Path(out)
    return out.with_name(f"{out.stem}-o{i}{out.suffix or '.mp4'}")


def onda_y(estado, u, t, f, A, seed):
    """desplazamiento vertical (px, + hacia abajo) de cada punto u∈[0,1] del trazo en el tiempo t (cuadro f)."""
    if estado == "plana":
        return np.zeros_like(u)
    env = np.sin(np.pi * u) ** 0.9                     # se apaga en las puntas (un tramo de audio, no una senoide infinita)
    if estado == "ondula":
        y = (0.55 * np.sin(2 * np.pi * (2.2 * u - 0.9 * t)) + 0.30 * np.sin(2 * np.pi * (4.7 * u + 1.3 * t) + 1.1)
             + 0.15 * np.sin(2 * np.pi * (9.1 * u - 2.1 * t) + 2.3))
        return A * env * y * (0.85 + 0.15 * np.sin(2 * np.pi * 0.8 * t))
    base = np.random.default_rng(seed)                 # agitada: fases base fijas + temblor por cuadro (nervioso, no ruido)
    ph0 = base.uniform(0, 2 * np.pi, 5)
    r = np.random.default_rng(seed * 1000 + f)
    y = np.zeros_like(u)
    for k, (fr, am, vel) in enumerate(((5.5, 0.40, 3.1), (9.0, 0.27, -4.3), (13.5, 0.17, 5.2), (19.0, 0.10, -6.7),
                                       (27.0, 0.06, 8.1))):
        y += am * np.sin(2 * np.pi * (fr * u + vel * t) + ph0[k] + r.uniform(-0.7, 0.7))
    return A * env * y * (0.78 + 0.22 * r.random())


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True, help="base: <pieza>/broll/<x>-onda.mp4 → <x>-onda-o1.mp4, -o2…")
    ap.add_argument("--estados", required=True)
    ap.add_argument("--zoom", default="")
    ap.add_argument("--cola", type=float, default=0.25)
    ap.add_argument("--costura", type=int, default=960)
    ap.add_argument("--fundido", type=int, default=100)
    ap.add_argument("--franja-y", type=int, help="fila del clip donde arranca lo visible (default: la de split_aroll)")
    ap.add_argument("--fondo", default="1A1A1A")
    ap.add_argument("--grosor", type=float, default=9.0)
    ap.add_argument("--seed", type=int, default=67)
    ap.add_argument("--transcript")
    ap.add_argument("--split-json")
    ap.add_argument("--pisar", action="store_true")
    ap.add_argument("--delta", default="auto")
    ap.add_argument("--nota", default="", help="texto libre que va a cada sidecar (de dónde salen los tiempos)")
    ap.add_argument("--tira")
    ap.add_argument("--tira-t")
    ap.add_argument("--cuadros")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass

    est = []
    for it in filter(None, (x.strip() for x in a.estados.split(","))):
        nom, t0, t1 = it.rsplit("@", 2)
        nom, col = (nom.split(":", 1) + [None])[:2]
        if nom not in COLOR:
            sys.exit(f"!! estado «{nom}» no existe: {sorted(COLOR)}")
        t0, t1 = float(t0), float(t1)
        if t1 <= t0:
            sys.exit(f"!! {nom}: t1 ({t1}) <= t0 ({t0})")
        if t1 - t0 > TB.TOPE_BROLL_S + TB.TOLERANCIA_S:
            sys.exit(f"!! {nom}@{t0}@{t1} dura {t1 - t0:.2f} s > tope {TB.TOPE_BROLL_S} s: la onda NO está exenta "
                     f"(Leandro 27-10) → partirlo en dos estados")
        est.append({"estado": nom, "color": (col or COLOR[nom]).lstrip("#").upper(), "t0": t0, "t1": t1})
    for x, y in zip(est, est[1:]):
        if y["t0"] < x["t1"] - 1e-6:
            sys.exit(f"!! los estados se pisan: {x['estado']} termina {x['t1']} y {y['estado']} arranca {y['t0']}")
    zooms = []
    for z in filter(None, (x.strip() for x in a.zoom.split(","))):
        tz, fz = z.split("@")[:2]
        zooms.append((float(tz), float(fz)))
    zooms.sort()

    F2 = a.fundido // 2
    hb = a.costura + F2                                 # filas del clip que split_aroll deja ver (incluye el fundido)
    fy = a.franja_y if a.franja_y is not None else max(0, (H - hb) // 2)
    banda_h = a.costura - F2 - 40
    cy = banda_h / 2.0
    bg = hexrgb(a.fondo)
    u = np.linspace(0.0, 1.0, NP)
    xs0 = W * X0 + u * W * (X1 - X0)
    words = leer_words(a.transcript)

    def zoom_de(e, t):
        z = 1.0
        for tz, fz in zooms:
            if e["t0"] - 1e-6 <= tz < e["t1"] - 1e-6 and t >= tz - 1e-6:
                z = fz
        return z

    def cuadro(e, f):
        """cuadro f (0 = inicio del mp4) del estado e → RGB uint8 1080×1920."""
        t = e["t0"] + f / FPS
        z = zoom_de(e, t)
        y = onda_y(e["estado"], u, t, f, AMP[e["estado"]] * banda_h / 2, a.seed)
        xs = W / 2 + (xs0 - W / 2) * z
        ys = cy + y * z
        m = np.zeros((hb, W), np.uint8)
        pts = np.round(np.stack([xs, ys], 1) * 16).astype(np.int32)
        cv2.polylines(m, [pts], False, 255, max(1, int(round(a.grosor * z))), cv2.LINE_AA, shift=4)
        al = m.astype(np.float32) / 255.0
        halo = cv2.GaussianBlur(al, (0, 0), 9 * z) * 0.9 + cv2.GaussianBlur(al, (0, 0), 26 * z) * 0.6
        al = np.clip(al + 0.55 * halo, 0, 1)[..., None]
        out = np.empty((H, W, 3), np.float32)
        out[:] = bg
        out[fy:fy + hb] = bg * (1 - al) + hexrgb(e["color"]) * al
        return out.clip(0, 255).astype(np.uint8)

    planos, filas = [], []
    for i, e in enumerate(est, 1):
        outp = nombre_salida(a.out, i)
        outp.parent.mkdir(parents=True, exist_ok=True)
        plano_s = e["t1"] - e["t0"]
        dur = min(plano_s + max(0.0, a.cola), TB.TOPE_BROLL_S)
        nf = int(round(dur * FPS))
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "16",
                               "-pix_fmt", "yuv420p", "-r", str(FPS), str(outp)], stdin=subprocess.PIPE,
                              creationflags=NO_WINDOW)
        Path(str(outp) + ".json").unlink(missing_ok=True)      # el sidecar viejo nunca describe un mp4 nuevo
        try:
            for f in range(nf):
                ff.stdin.write(cuadro(e, f).tobytes())
        except BaseException:   # 27-10: disco lleno → MemoryError dejó un mp4 a medias (13/18 cuadros) sin sidecar → se borra
            ff.kill()
            ff.wait()
            outp.unlink(missing_ok=True)
            raise
        ff.stdin.close()
        if ff.wait():
            outp.unlink(missing_ok=True)
            sys.exit(f"!! ffmpeg salió con error en {outp}")
        e["mp4"], e["nf"], e["dur"] = outp, nf, nf / FPS
        e["palabras"] = palabras(words, e["t0"], e["t1"]) if words else ""
        zs = [(tz, fz) for tz, fz in zooms if e["t0"] - 1e-6 <= tz < e["t1"] - 1e-6]
        side = {"origen": ORIGEN, "estado": e["estado"], "color": "#" + e["color"], "fondo": "#" + a.fondo.lstrip("#").upper(),
                "pieza_t0": round(e["t0"], 3), "pieza_t1": round(e["t1"], 3), "plano_s": round(plano_s, 3),
                "dur_mp4": round(nf / FPS, 3), "cuadros": nf, "cola_s": round(nf / FPS - plano_s, 3),
                "zoom": [{"t": tz, "en_mp4": round(tz - e["t0"], 3), "factor": fz} for tz, fz in zs],
                "palabras": e["palabras"], "transcript": str(a.transcript or ""), "nota": a.nota,
                "costura": a.costura, "fundido": a.fundido, "franja_y": fy, "w": W, "h": H, "fps": FPS,
                "tope": f"SIN exención: cuenta como b-roll, cada mp4 ≤ {TB.TOPE_BROLL_S} s (tope_broll; Leandro 27-10)",
                "bytes": outp.stat().st_size, "sha1": sha1(outp), "fecha": time.strftime("%Y-%m-%d %H:%M:%S")}
        Path(str(outp) + ".json").write_text(json.dumps(side, ensure_ascii=False, indent=1), encoding="utf-8")
        planos.append({"t0": round(e["t0"], 3), "t1": round(e["t1"], 3), "modo": "split", "orden": "clip_arriba",
                       "clip": str(outp.resolve()).replace("\\", "/"), "in": 0, "franja_y": fy,
                       "delta": a.delta if a.delta == "auto" else int(a.delta)})
        zt = "".join(f" · zoom seco ×{fz:g} en {tz:.2f} (mp4 {tz - e['t0']:.2f} s)" for tz, fz in zs)
        filas.append(f"   o{i} {outp.name} · {e['estado']:7s} #{e['color']} · pieza {e['t0']:.2f}→{e['t1']:.2f} "
                     f"(plano {plano_s:.2f} s) · mp4 {nf / FPS:.2f} s{zt}" + (f" · «{e['palabras']}»" if e["palabras"] else ""))

    print(f"OK {len(est)} placas de onda {W}x{H} {FPS} fps · franja visible filas {fy}-{fy + a.costura - F2} "
          f"(costura {a.costura}, fundido {a.fundido}) · onda centrada en la fila {fy + cy:.0f}")
    print("\n".join(filas))
    print(f"   tope: cada mp4 ≤ {TB.TOPE_BROLL_S} s (la onda NO está exenta) · sidecar <mp4>.json «origen: {ORIGEN}»")
    sj = {"costura_y": a.costura, "fundido": a.fundido, "planos": planos}
    if a.split_json:
        p = Path(a.split_json)
        if p.exists() and not a.pisar:
            print(f"   ⚠ {p} ya existe: NO se pisó (--pisar para reemplazarlo). Planos para pegar:")
            print("   " + json.dumps(sj, ensure_ascii=False))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(sj, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"   split.json de EJEMPLO → {p} ({len(planos)} planos, delta {a.delta})")
    else:
        print("   split.json → " + json.dumps(sj, ensure_ascii=False))
    if a.delta == "auto" and len(planos) > 1:
        print("   ⚠ delta auto en planos seguidos: se mide POR PLANO → Gonza puede saltar en cada corte; poner el MISMO número")

    if a.tira or a.cuadros:
        ts = [float(x) for x in a.tira_t.split(",")] if a.tira_t else [round((e["t0"] + e["t1"]) / 2, 2) for e in est]
        tiles = []
        for t in ts:
            e = next((x for x in est if x["t0"] - 1e-6 <= t < x["t1"] - 1e-6), est[-1])
            f = min(e["nf"] - 1, max(0, int(round((t - e["t0"]) * FPS))))
            im = cuadro(e, f)[fy:fy + a.costura - F2]
            if a.cuadros:
                Path(a.cuadros).mkdir(parents=True, exist_ok=True)
                cv2.imwrite(str(Path(a.cuadros) / f"onda_t{t:05.2f}.png"), cv2.cvtColor(im, cv2.COLOR_RGB2BGR))
            sm = cv2.resize(im, (360, int(360 * im.shape[0] / W)), interpolation=cv2.INTER_AREA)
            lab = np.full((44, 360, 3), 30, np.uint8)
            cv2.putText(lab, f"{e['mp4'].stem[-2:]} t={t:.2f}s c{f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.75,
                        (255, 255, 255), 2, cv2.LINE_AA)
            tiles.append(np.vstack([lab, sm, np.full((6, 360, 3), 255, np.uint8)]))
        if a.tira:
            sep = np.full((tiles[0].shape[0], 6, 3), 255, np.uint8)
            fila = np.hstack([x for tl in tiles for x in (tl, sep)][:-1])
            Path(a.tira).parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(a.tira), cv2.cvtColor(fila, cv2.COLOR_RGB2BGR))
            print(f"   tira -> {a.tira} ({len(ts)} cuadros: {', '.join(f'{t:.2f}' for t in ts)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
