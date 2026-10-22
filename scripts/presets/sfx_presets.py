# -*- coding: utf-8 -*-
"""sfx_presets.py — mezcla el POP OPCIONAL de los presets de texto sobre el entregable (28-09).

Leandro 28-09, sobre un pop en las palabras doradas: «sí y también no» → parámetro por aplicación
`"sfx": true` en el preset del job (default false). Referencia: `videomm.mp4` P16-P19, un SFX agudo a
+0,12 s de cada corte = con cada palabra dorada (analisis/REF-videomm-PLANO-A-PLANO.md).

Cadena:
  subs.py (presets_texto.eventos → exportar_sfx) deja <edit>/presets_sfx.json con el t0 de cada palabra
  → este script pone un pop con su ATAQUE (50 % del pico) en el CUADRO donde aparece la palabra
    (1er cuadro k con k/fps ≥ t0 redondeado a centésimas, que es como libass la muestra)
  → re-mux: el video va COPIADO, sólo cambia el audio (como remusica.py).

Por qué así (y no en el build): el pop depende de los tiempos del preset, que existen recién en subs;
meterlo en av_nosubs obligaría a re-quemar subs. La memoria «sfx-post-master-no-entra» avisa que un
click sumado al master a nivel de la voz no entra (pico 0,84): acá el pop es SUTIL (voz −10 dB, casa:
acentos sutiles) y, si la suma pasara 0,95, se baja el POP — nunca la voz ni un limitador que se lo coma.
El nivel se fija por PICO en ventana corta, nunca por RMS (un transitorio se diluye en el RMS).

Idempotente: parte siempre de <edit>/_presets/final.sin_sfx.mp4 mientras final.mp4 sea el que este
script escribió (se refresca solo cuando subs.py re-quema).

    python scripts/presets/sfx_presets.py <carpeta edit/> [--entrada final.mp4] [--salida final.mp4] [--medir-video]

Imprime por pop: cuadro de aparición plan, ataque medido en el audio resultante (± cuadros) y nivel
relativo a la voz (plan y medido sobre audio_salida − audio_base). --medir-video además mide en el
VIDEO el cuadro en que aparece cada palabra (diferencia final vs av_nosubs en su caja).
"""
import argparse, json, math, shutil, subprocess, sys
from pathlib import Path

import numpy as np
import soundfile as sf

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
S = json.loads((AQUI / "presets_texto.json").read_text(encoding="utf-8"))["comun"]["sfx"]
SR = 48000
TECHO = 0.95


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: sys.exit(f"!! falló: {' '.join(map(str, cmd[:5]))}…\n{r.stderr[-1500:]}")
    return r


def fps_de(v):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
             "-of", "default=nw=1:nk=1", str(v)]).stdout.strip()
    # 03-10: con `csv=p=0` el mp4 de Remotion daba «30/1,» (coma de más) y cortaba con ValueError
    a, b = r.splitlines()[0].strip().rstrip(",").split("/"); return float(a) / float(b)


def dur_de(v):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)]).stdout.strip())


def audio(v, dst):
    run(["ffmpeg", "-y", "-v", "error", "-i", str(v), "-vn", "-ac", "2", "-ar", str(SR), str(dst)])
    a, _ = sf.read(dst, always_2d=True)
    return a


def pop_sintetico():
    """seno que cae 1100 → 380 Hz en 55 ms, ataque 2 ms y caída exponencial: un «pop» corto, sin grave."""
    n = int(0.055 * SR); t = np.arange(n) / SR
    f = 380 + (1100 - 380) * np.exp(-t / 0.012)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1.0, t / 0.002) * np.exp(-t / 0.014)
    return y / np.abs(y).max()


# tipo → (archivo del banco SONIDOS/, dB por debajo del pico de la voz). Derivado: whoosh suave y clic apenas audible
# (la ref de Remotion: «whoosh suave / pop» al entrar placas, «clics mecánicos rápidos» al contar; casa: acentos sutiles)
TIPOS = {"whoosh": ("SONIDOS/Fast Whoosh 10.WAV", 14), "click": ("SONIDOS/Computer Mouse Click.WAV", 20)}


def cargar_archivo(p):
    y, sr = sf.read(p, always_2d=True); y = y.mean(axis=1)
    if sr != SR:
        y = np.interp(np.arange(int(len(y) * SR / sr)) / SR, np.arange(len(y)) / sr, y)
    return y / max(1e-9, np.abs(y).max())


def cargar_pop():
    if not S.get("archivo"):
        return pop_sintetico(), "pop sintetizado (1100→380 Hz, 55 ms)"
    p = Path(S["archivo"]); p = p if p.is_absolute() else RAIZ / p
    y, sr = sf.read(p, always_2d=True); y = y.mean(axis=1)
    if sr != SR:
        y = np.interp(np.arange(int(len(y) * SR / sr)) / SR, np.arange(len(y)) / sr, y)
    return y / np.abs(y).max(), p.name


def ataque_s(y):
    return int(np.argmax(np.abs(y) >= 0.5 * np.abs(y).max())) / SR


def cuadro_de(t, fps):
    """libass muestra un evento desde el 1er cuadro cuya hora ≥ inicio (en centésimas, como va al .ass)."""
    return int(math.ceil(round(t + 1e-9, 2) * fps - 1e-6))


def pico_db(x):
    return 20 * math.log10(max(1e-9, float(np.abs(x).max())))


def medir_video(final, base, items, fps):
    """cuadro en que aparece cada palabra: 1er cuadro con ≥ 10 % de los px que cambian (máx|ΔRGB|>40) en su caja."""
    W, H = [int(x) for x in run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                 "stream=width,height", "-of", "csv=p=0", str(final)]).stdout.strip().split(",")]
    def cuadros(v):
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(v), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             stdout=subprocess.PIPE)
        n = W * H * 3
        while True:
            b = p.stdout.read(n)
            if len(b) < n: break
            yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
        p.wait()
    sx, sy = W / 1080, H / 1920
    cajas = [(int(it["caja1080"][0] * sx) - 6, int(it["caja1080"][1] * sy) - 20,
              int(it["caja1080"][2] * sx) + 6, int(it["caja1080"][3] * sy) + 30) for it in items]
    # salto de cuadro a cuadro en la caja: Σ|final[k]−final[k−1]| − Σ|base[k]−base[k−1]| (lo que mueve el
    # fondo no cuenta). El cuadro de aparición es el de MAYOR salto a ±8 del plan: sirve igual para una palabra
    # que entra sola (1er cuadro del fade = el salto más grande) y para una que REEMPLAZA a otra en la misma
    # caja (un conteo «px distintos de base» ahí no ve el cambio: lo midió 3 cuadros antes en la 1ª versión).
    salto = [dict() for _ in items]; prev = None
    for k, (a, b) in enumerate(zip(cuadros(final), cuadros(base))):
        if prev is not None:
            for i, it in enumerate(items):
                if abs(k - it["cuadro_plan"]) <= 8:
                    x0, y0, x1, y1 = [max(0, v) for v in cajas[i]]
                    df = np.abs(a[y0:y1, x0:x1].astype(np.int16) - prev[0][y0:y1, x0:x1]).sum()
                    db = np.abs(b[y0:y1, x0:x1].astype(np.int16) - prev[1][y0:y1, x0:x1]).sum()
                    salto[i][k] = float(df - db)
        prev = (a, b)
    return [max(s, key=s.get) if s else None for s in salto]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit"); ap.add_argument("--entrada"); ap.add_argument("--salida")
    ap.add_argument("--medir-video", action="store_true")
    a = ap.parse_args()
    edit = Path(a.edit).resolve()
    lista = json.loads((edit / "presets_sfx.json").read_text(encoding="utf-8")).get("sfx", [])
    if not lista:
        print("sin SFX de presets (ningún preset del job trae \"sfx\": true)"); return
    ent = Path(a.entrada) if a.entrada else edit / "final.mp4"
    sal = Path(a.salida) if a.salida else ent
    pdir = edit / "_presets"; pdir.mkdir(exist_ok=True)
    orig = pdir / f"{ent.stem}.sin_sfx.mp4"
    est_f = pdir / "sfx_estado.json"
    est = json.loads(est_f.read_text(encoding="utf-8")) if est_f.exists() else {}
    if orig.exists() and est.get(ent.name) == ent.stat().st_mtime:
        print(f"   {ent.name} ya tiene los pops: parto de {orig.name}")
    else:
        shutil.copy2(ent, orig)
    fps = fps_de(orig); D = dur_de(orig)
    base = audio(orig, pdir / "_sfx_base.wav")
    pop, nombre_pop = cargar_pop(); att = ataque_s(pop)
    # 02-10 (placas de Remotion, render_ugc.sfx_placas): cada evento puede traer "tipo" → su sonido y su nivel
    # (whoosh al entrar la placa, clic del contador). Sin "tipo", el pop de siempre.
    sonidos = {"pop": (pop, att, S["db_bajo_voz"])}
    for tipo, (arch, db) in TIPOS.items():
        if any(it.get("tipo") == tipo for it in lista):
            y = cargar_archivo(RAIZ / arch); sonidos[tipo] = (y, ataque_s(y), db)
    mix = base.copy(); plan = []
    for it in lista:
        snd, att_i, db_i = sonidos.get(it.get("tipo") or "pop", sonidos["pop"])
        k = cuadro_de(it["t"], fps); tv = k / fps
        i0 = int(round((tv - att_i) * SR)); i0c = max(0, i0)
        seg_pop = snd[i0c - i0:]; n = min(len(seg_pop), len(mix) - i0c)
        if n <= 0: continue
        w0, w1 = max(0, int((tv - 0.25) * SR)), min(len(base), int((tv + 0.25) * SR))
        vp = float(np.abs(base[w0:w1]).max())
        g = vp * 10 ** (-db_i / 20); bajado = 0.0
        while g > 1e-5 and np.abs(mix[i0c:i0c + n] + g * seg_pop[:n, None]).max() > TECHO:
            g *= 10 ** (-1 / 20); bajado += 1
        mix[i0c:i0c + n] += g * seg_pop[:n, None]
        plan.append({**it, "cuadro_plan": k, "t_cuadro": round(tv, 4), "voz_pico_db": round(pico_db(base[w0:w1]), 1),
                     "pop_rel_voz_plan_db": round(20 * math.log10(g / vp), 1), "bajado_por_techo_db": bajado})
    wav = pdir / "_sfx_mix.wav"
    sf.write(wav, mix, SR, subtype="FLOAT")
    tmp = pdir / f"_sfx_out{sal.suffix}"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(orig), "-i", str(wav), "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{D:.3f}", str(tmp)])
    shutil.move(tmp, sal)
    if sal == ent:
        est[ent.name] = sal.stat().st_mtime; est_f.write_text(json.dumps(est, indent=1), encoding="utf-8")
    # ── medición sobre lo ENTREGADO: residuo = audio salida − audio base (los dos decodificados igual)
    out = audio(sal, pdir / "_sfx_out.wav")
    n = min(len(out), len(base)); res = np.abs(out[:n] - base[:n]).max(axis=1)
    vis = medir_video(sal, edit / "av_nosubs.mp4", plan, fps) if a.medir_video else [None] * len(plan)
    print(f"SFX de presets: {len(plan)} pops · {nombre_pop} (ataque a {att * 1000:.1f} ms del archivo) · {fps:.3f} fps")
    print("| palabra | preset | cuadro plan (t) | cuadro visto en VIDEO | ataque del pop medido | Δ cuadros | pop vs voz plan → medido (dB, pico) | bajado por techo |")
    print("|---|---|---|---|---|---|---|---|")
    for p, kv in zip(plan, vis):
        tv = p["t_cuadro"]; w0, w1 = int((tv - 0.10) * SR), int((tv + 0.15) * SR)
        r = res[w0:w1]; pk = float(r.max())
        ia = int(np.argmax(r >= 0.5 * pk)); ta = (w0 + ia) / SR
        dk = (ta - (kv / fps if kv is not None else tv)) * fps
        vp = float(np.abs(base[int((tv - 0.25) * SR):int((tv + 0.25) * SR)]).max())
        p.update({"ataque_medido_s": round(ta, 4), "cuadro_video": kv, "delta_cuadros": round(dk, 2),
                  "pop_rel_voz_medido_db": round(20 * math.log10(max(1e-9, pk) / vp), 1)})
        print(f"| {p['texto']} | {p['preset']} | {p['cuadro_plan']} ({tv:.3f} s) | {kv if kv is not None else '—'} | "
              f"{ta:.3f} s | {dk:+.2f} | {p['pop_rel_voz_plan_db']:+.1f} → {p['pop_rel_voz_medido_db']:+.1f} | {p['bajado_por_techo_db']:.0f} dB |")
    fuera = [p for p in plan if abs(p["delta_cuadros"]) > 1]
    print(f"pico del entregable: {pico_db(out):.1f} dBFS (base {pico_db(base):.1f})"
          + (f"  ⚠ {len(fuera)} pop(s) a más de ±1 cuadro de su palabra" if fuera else "  · todos los pops dentro de ±1 cuadro"))
    (pdir / "sfx_medicion.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    for f in ("_sfx_base.wav", "_sfx_mix.wav", "_sfx_out.wav"):
        (pdir / f).unlink(missing_ok=True)
    print(f"OK → {sal}")


if __name__ == "__main__":
    main()
