# -*- coding: utf-8 -*-
"""recomponer_verdes.py — tras un (re)build, vuelve a componer SOLO las PANTALLAS VERDES (Gonza recortado con
MatAnyone sobre un fondo de b-roll: `edit/compose.json` + `marco_pip.py`) y la PANTALLA DIVIDIDA (`split_aroll.py`).

    python scripts/componer/recomponer_verdes.py <TANDA> <adN> [--sin-split] [--forzar]

Lo corre `editar.py` dentro del paso `build` cuando `_edicion.json` trae `"verdes_auto": true` (08-10, Leandro; antes
cada `--desde build` o el «rebuild 1/2» de un rojo de `qa_build` BORRABA la composición y `verdes_tras_build.py` frenaba
en ROJO para que el agente repitiera la receta a mano, R4-JOACO ad1-ad7).

ORDEN (confirmado contra el código, 08-10):
  1. base limpia: el `av_nosubs.mp4` recién construido → `_compose/av_nosubs_ORIGINAL.mp4` (sin b-roll ni verde: es contra
     lo que `bordes_broll` mide). Si no hay build nuevo (re-corrida), se parte del ORIGINAL ya guardado.
  2. `marco_pip.py <edit>`   (lee video_concat.mp4 + spine.wav + mattes; escribe av_nosubs.mp4 con el verde)
  3. `av_nosubs.mp4` → `av_nosubs_prebroll.mp4`  (base del split; `split_aroll` conserva su mtime)
  4. `split_aroll.py <edit> --job`  (sólo si `split.json` trae planos con `modo`; parchea `mv_zonas`/`cortes_forzados`)
  `marco_pip` mezcla la VOZ de spine.wav (no la FV4): en FOUNDER `editar.py` corre `voz_fv4_en_base.py` DESPUÉS.

CHEQUEOS (frena con 1 y un diagnóstico; nada se pisa antes de pasarlos):
  · cada `pips[]` trae `crop` [x,y,w,h]; sus archivos (`src`, `mask`) existen
  · `mask` mide w×h del `crop` (en ESQUINA la alfa va YA recortada: `crop=1080:H:0:Y0`)
  · `pips[].t1` = `t1` del último insert (el snap de `plan_broll` mueve uno y no el otro): si difieren ≤0,25 s se IGUALA
    al insert (con respaldo de compose.json y aviso); si no, frena
  · los tramos entran en el video_concat y en la matte (`t1 − t0 ≤` largo de la matte)
  · las mattes SIGUEN alineadas con el build: el `<nombre>.mp4` fuente del recorte (junto a `<nombre>_frente.mp4`) se
    compara cuadro a cuadro con video_concat; si el build cambió el largo/cortes del tramo del hook, ROJO (MatAnyone NO se
    recalcula solo: `matte_matanyone.py` con `.venv-matanyone/env`, ver IMPREVISTOS 08-10 R4-JOACO ad1).
Respaldos (`edit/_old/pre-verdes/`): compose.json y job.json con fecha, `av_nosubs.mp4` previo (una copia, la última).
Idempotente. Sale 0 si no hay composición (sigue con el split si lo hay) o si todo se re-aplicó; 1 con diagnóstico.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
E = Path(__file__).resolve().parents[2]
MAX_DIF_MATTE = 8.0     # diferencia media por píxel (0-255) video_concat vs fuente del recorte; un cuadro corrido da >> 15


def die(msg):
    print(f"!! ROJO recomponer_verdes: {msg}")
    sys.exit(1)


def run(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], capture_output=True, **kw)


def probe(p, campo="stream=width,height,nb_frames,duration"):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", campo, "-of", "json", p], text=True)
    try:
        return json.loads(r.stdout)["streams"][0]
    except Exception:  # noqa: BLE001
        return {}


def dur(p):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def cuadro(p, t, w=108, h=192):
    r = run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", p, "-frames:v", "1", "-vf", f"scale={w}:{h},format=gray",
             "-f", "rawvideo", "-"])
    a = np.frombuffer(r.stdout, np.uint8)
    return a.astype(np.float32) if a.size == w * h else None


def resolver(edit, root, p):
    p = Path(p)
    if p.is_absolute():
        return p
    return edit / p if (edit / p).exists() else root / p


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    tanda = Path(args[0])
    if not tanda.is_dir():
        tanda = next((b / args[0] for b in (E, Path.home() / "Downloads") if (b / args[0]).is_dir()), tanda)
    edit = tanda.resolve() / args[1] / "edit"
    if not edit.is_dir():
        die(f"no existe {edit}")
    t_ini = time.time()
    cj, jj = edit / "compose.json", edit / "job.json"
    vc, av, pre = edit / "video_concat.mp4", edit / "av_nosubs.mp4", edit / "av_nosubs_prebroll.mp4"
    comp = edit / "_compose"
    orig = comp / "av_nosubs_ORIGINAL.mp4"
    marca = comp / "recomponer.json"
    if not vc.exists() or not av.exists():
        die("faltan video_concat.mp4 / av_nosubs.mp4: corré el paso `build` primero")

    C = json.loads(cj.read_text(encoding="utf-8")) if cj.exists() else {}
    hay_verde = bool(C.get("pips") or C.get("inserts"))
    sp = edit / "split.json"
    hay_split = False
    if sp.exists() and "--sin-split" not in sys.argv:
        try:
            pl = json.loads(sp.read_text(encoding="utf-8")).get("planos") or []
        except Exception:  # noqa: BLE001
            pl = []
        hay_split = bool(pl) and all("modo" in p for p in pl)   # el split.json de split_founder.py (sin modo) no es éste
    if not hay_verde and not hay_split:
        print("recomponer_verdes: la pieza no tiene composición aparte (ni compose.json ni split) — sigue")
        return 0

    jjson = json.loads(jj.read_text(encoding="utf-8"))
    root = Path(jjson["root"])
    pre_dir = edit / "_old" / "pre-verdes"
    pre_dir.mkdir(parents=True, exist_ok=True)
    sello = time.strftime("%m%d-%H%M%S")

    # ------------------------------------------------------------ CHEQUEOS (nada se pisa todavía)
    if hay_verde:
        D = dur(vc)
        pips, inserts = C.get("pips", []), C.get("inserts", [])
        cambios = []
        if pips and inserts:
            t1_ins = max(x["t1"] for x in inserts)
            for k, p in enumerate(pips):
                d = p["t1"] - t1_ins
                if abs(d) > 0.004 and p["t1"] >= min(x["t0"] for x in inserts):
                    if abs(d) <= 0.25 and p["t0"] <= 0.01:      # pip del hook que arranca en 0 s: su fin es el del último insert
                        cambios.append((k, p["t1"], t1_ins))
                    elif abs(d) <= 0.25:
                        pass
        for k, p in enumerate(pips):
            if "crop" not in p or len(p["crop"]) != 4:
                die(f"pips[{k}] sin `crop` [x,y,w,h] ([0,0,1080,1920] si va centrado): marco_pip muere con KeyError")
            x, y, w, h = p["crop"]
            src = resolver(edit, root, p["src"])
            if not src.exists():
                die(f"pips[{k}].src no existe: {src}")
            if p.get("mask"):
                mk = resolver(edit, root, p["mask"])
                if not mk.exists():
                    die(f"pips[{k}].mask no existe: {mk}")
                pm = probe(mk)
                if pm and (int(pm.get("width", 0)), int(pm.get("height", 0))) != (int(w), int(h)):
                    die(f"pips[{k}]: la alfa mide {pm.get('width')}x{pm.get('height')} y el crop {w}x{h}. En ESQUINA la `mask` va YA "
                        f"recortada (ffmpeg crop=1080:H:0:Y0 sobre la alfa → alfa_esquina.mp4; H·480/1080 entero y par).")
                # ¿la matte sigue alineada con el build? (cuadro de la fuente del recorte vs video_concat)
                nombre = src.name.replace("_frente", "")
                fuente = src.parent / nombre
                lm = float(probe(mk).get("duration") or 0) if pm else 0.0
                tt = p["t1"] - p["t0"]
                if lm and tt > lm + 0.05:
                    die(f"pips[{k}] pide {tt:.2f} s de matte y `{mk.name}` dura {lm:.2f} s: las mattes se hicieron para otro largo "
                        f"del tramo. Re-recortar con matte_matanyone.py (.venv-matanyone/env) — no se recalcula solo.")
                if fuente.exists() and fuente != src:
                    difs = []
                    for f in (0.15, 0.5, 0.85):
                        t = p["t0"] + f * (p["t1"] - p["t0"])
                        a, b = cuadro(vc, t + p.get("src_t0", 0) * 0), cuadro(fuente, t - p["t0"] + p.get("src_t0", 0))
                        if a is not None and b is not None:
                            difs.append(float(np.abs(a - b).mean()))
                    if difs and np.mean(difs) > MAX_DIF_MATTE:
                        die(f"pips[{k}]: las MATTES SE DESFASARON del build (`{fuente.name}` vs video_concat: dif media "
                            f"{np.mean(difs):.1f}/255, límite {MAX_DIF_MATTE:g}). El build cambió el largo o los cortes del tramo "
                            f"del hook. Hay que re-recortar con `matte_matanyone.py` (.venv-matanyone/env) sobre el tramo nuevo; "
                            f"MatAnyone no se corre solo.")
                    print(f"   matte pips[{k}] alineada con el build (dif media {np.mean(difs):.1f}/255)" if difs else
                          f"   matte pips[{k}]: no pude comparar cuadros")
                else:
                    print(f"   (matte pips[{k}]: sin `{nombre}` junto a `{src.name}`, alineación no medida)")
            if p["t1"] > D + 0.05:
                die(f"pips[{k}].t1={p['t1']:.2f} pasa el largo del video_concat ({D:.2f} s)")
        for k, x in enumerate(inserts):
            if x["t1"] > D + 0.05:
                die(f"inserts[{k}].t1={x['t1']:.2f} pasa el largo del video_concat ({D:.2f} s)")
            if not resolver(edit, root, x["src"]).exists():
                die(f"inserts[{k}].src no existe: {x['src']}")
        if cambios:
            shutil.copy2(cj, pre_dir / f"compose.{sello}.json")
            for k, viejo, nuevo in cambios:
                C["pips"][k]["t1"] = nuevo
                print(f"   pips[{k}].t1 {viejo:.3f} → {nuevo:.3f} (igualado al t1 del último insert; respaldo compose.{sello}.json)")
            cj.write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")

    # ------------------------------------------------------------ base limpia
    mk = json.loads(marca.read_text(encoding="utf-8")) if marca.exists() else {}
    if mk:
        build_nuevo = abs(vc.stat().st_mtime - mk.get("vc_mtime", 0)) > 1
    else:   # sin marca (primera vez / pieza compuesta a mano): el ORIGINAL vale si es posterior al video_concat
        build_nuevo = not (orig.exists() and orig.stat().st_mtime >= vc.stat().st_mtime - 1)
    if build_nuevo and av.stat().st_mtime + 2 < vc.stat().st_mtime:
        die("av_nosubs.mp4 es más viejo que video_concat.mp4: el build no terminó")
    if not build_nuevo and not orig.exists():
        die("no hay build nuevo y falta _compose/av_nosubs_ORIGINAL.mp4: corré `editar.py … --desde build`")
    # respaldos
    shutil.copy2(jj, pre_dir / f"job.{sello}.json")
    if mk:                                     # el av_nosubs actual es una composición nuestra: se guarda antes de pisarla
        shutil.copy2(av, pre_dir / "av_nosubs.mp4")
    comp.mkdir(exist_ok=True)
    if build_nuevo:
        if orig.exists():
            shutil.copy2(orig, pre_dir / "av_nosubs_ORIGINAL.mp4")
        shutil.copy2(av, orig)                 # el build recién hecho = SIN b-roll y SIN verde
        print("   base limpia: av_nosubs del build → _compose/av_nosubs_ORIGINAL.mp4")
    else:
        shutil.copy2(orig, av)                 # re-corrida: se parte del ORIGINAL, no de la composición anterior
        print("   re-corrida: se parte del _compose/av_nosubs_ORIGINAL.mp4 ya guardado")
    shutil.copy2(av, pre)
    os.utime(pre, None)

    py = sys.executable
    # ------------------------------------------------------------ marco_pip
    if hay_verde:
        r = subprocess.run([py, str(E / "scripts" / "componer" / "marco_pip.py"), str(edit)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"})
        (edit / "_marco_pip.log").write_text((r.stdout or "") + (r.stderr or ""), encoding="utf-8")
        if r.returncode != 0 or "CUADRO INTRUSO" in (r.stdout or "").upper() and "!!" in (r.stdout or ""):
            print((r.stdout or "")[-1500:] + (r.stderr or "")[-1500:])
            die(f"marco_pip falló (log: {edit / '_marco_pip.log'}). av_nosubs.mp4 previo en {pre_dir}" if mk else
                f"marco_pip falló (log: {edit / '_marco_pip.log'}); el av_nosubs del build quedó en _compose/av_nosubs_ORIGINAL.mp4")
        for ln in (r.stdout or "").splitlines():
            if "CUADRO INTRUSO" in ln.upper() or ln.startswith("OK"):
                print("   marco_pip:", ln.strip()[:160])
        shutil.copy2(av, pre)                  # el compuesto con verde es la base del split
        os.utime(pre, None)
    # ------------------------------------------------------------ split
    if hay_split:
        r = subprocess.run([py, str(E / "scripts" / "componer" / "split_aroll.py"), str(edit), "--job"], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"})
        (edit / "_split_aroll.log").write_text((r.stdout or "") + (r.stderr or ""), encoding="utf-8")
        if r.returncode != 0:
            print((r.stdout or "")[-1200:] + (r.stderr or "")[-1500:])
            die(f"split_aroll falló (log: {edit / '_split_aroll.log'})")
        print("   split_aroll:", (r.stdout or "").strip().splitlines()[-1][:160] if (r.stdout or "").strip() else "OK")

    marca.write_text(json.dumps({"vc_mtime": vc.stat().st_mtime, "verde": hay_verde, "split": hay_split,
                                 "t": time.strftime("%Y-%m-%d %H:%M:%S")}), encoding="utf-8")
    print(f"recomponer_verdes OK ({'verdes' if hay_verde else 'sin verdes'}{' + split' if hay_split else ''}) · "
          f"{dur(av):.3f} s · {time.time() - t_ini:.0f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
