# -*- coding: utf-8 -*-
"""parche_vs_completo.py — PRUEBA del parche por ventana contra un render de REFERENCIA con las herramientas reales (07-10).

    python scripts/verificar/parche_vs_completo.py <proy> adN --parche <carpeta --salida del parche> [--split-json f.json]
        [--job-merge f.json] [--edicion-merge f.json] [--cuadros-fx-desde 30]

Arma una copia de trabajo APARTE (los dos mp4 grandes se COPIAN, nunca se enlazan: split_aroll los escribe), le aplica el MISMO
cambio y corre, sobre los mismos cuadros [F0, F1) que tomó el parche (`<parche>/_parche.json`), la cadena REAL:
  split_aroll.py (video COMPLETO, no el modo ventana) → render_ugc.py --desde-s/--hasta-s (compone con SU código) →
  fx_pass.fx (apertura agresiva + luces con la lista global de cortes) sobre ese tramo.
Después compara, cuadro a cuadro (índice entero), el final parchado contra esa referencia dentro de la ventana (PSNR luma a 1/4 de
resolución y a resolución completa) y fuera de la ventana (tiene que ser idéntico al entregable anterior, bit a bit por AU).
No toca el proyecto ni el parche.

01-11 `--referencia <mp4>`: NO arma la referencia; compara contra un render YA HECHO por la ruta completa (p. ej. la V2 que salió de
`editar.py --desde cartel --hasta fx` con el mismo cambio). Además del PSNR dentro de la ventana, informa el PSNR del entregable
ANTERIOR contra esa referencia en la misma ventana (= cuánto había que corregir) y, fuera de la ventana, nuevo vs referencia (info:
dos codificaciones distintas del mismo contenido). Sirve también para piezas sin Remotion (subtítulo ASS), que la ruta de abajo no cubre.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# (08-10) `python` de Git Bash = venv de video-use SIN cv2/av (split_aroll, render_ugc, video_au): se relanza solo
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import interprete  # noqa: E402
interprete.asegurar("av", "cv2", motor=True)   # el mismo Python que editar.py (rembg en .venv-voz muere sin cuDNN)

import numpy as np  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = EDIC.parent
sys.path.insert(0, str(AQUI)); sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll" / "scripts"))
import parche_integridad as PI  # noqa: E402
import video_au as VA  # noqa: E402

FPS = 30


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode:
        sys.exit("!! falló: " + " ".join(map(str, cmd))[:240] + "\n" + (r.stderr or r.stdout)[-1800:])
    return r


def comparar_con_referencia(P, pj, F0, F1, ref):
    """01-11: parche vs un render YA HECHO por la ruta completa. rc 0 = VERDE."""
    nuevo = P / "final_parchado.mp4"
    viejo = Path(pj.get("viejo") or (P / "final_gop30.mp4"))
    ks = [F0 + k for k in range(0, F1 - F0, 5)]
    n_ref = len(VA.leer_au(ref)[1])
    fuera = [k for k in range(0, n_ref, 15) if not (F0 <= k < F1)][:60]

    def ps(a_, b_, kk, w=None, h=None):
        ca = PI.leer_cuadros(a_, kk, w, h) if w else PI.leer_cuadros(a_, kk)
        cb = PI.leer_cuadros(b_, kk, w, h) if w else PI.leer_cuadros(b_, kk)
        return [PI.psnr(ca[k], cb[k]) for k in kk]
    p4 = ps(nuevo, ref, ks)
    pf = ps(nuevo, ref, ks, 1080, 1920)
    pv = ps(viejo, ref, ks)
    print(f"== referencia YA RENDERIZADA: {ref}")
    print(f"== DENTRO de la ventana [{F0},{F1}): {len(ks)} cuadros (1 de cada 5)")
    print(f"   ANTES  (entregable anterior vs referencia), 1/4: mín {min(pv):.1f} · media {np.mean(pv):.1f} dB")
    print(f"   DESPUÉS (parche vs referencia), 1/4: mín {min(p4):.1f} · media {np.mean(p4):.1f} · máx {max(p4):.1f} dB · "
          f"completa: mín {min(pf):.1f} · media {np.mean(pf):.1f} dB")
    if fuera:
        po = ps(nuevo, ref, fuera)
        print(f"   FUERA (parche vs referencia, info: dos codificaciones del mismo contenido), 1/4: mín {min(po):.1f} · media {np.mean(po):.1f} dB")
    d1, a1 = VA.leer_au(viejo); d2, a2 = VA.leer_au(nuevo)
    malos = [k for k in list(range(0, F0)) + list(range(F1, len(a1))) if d1[a1[k][0]:a1[k][1]] != d2[a2[k][0]:a2[k][1]]]
    print(f"== FUERA de la ventana vs entregable anterior: {len(a1) - (F1 - F0)} AUs, distintas: {len(malos)} "
          f"{'(IDÉNTICAS bit a bit)' if not malos else malos[:10]}")
    ok = min(p4) >= 37 and np.mean(p4) >= 40 and not malos
    print(f"== {'VERDE' if ok else 'ROJO'}: dentro mín ≥ 37 y media ≥ 40 dB (1/4) y fuera idéntico")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proy"); ap.add_argument("ad"); ap.add_argument("--parche", required=True)
    ap.add_argument("--split-json"); ap.add_argument("--job-merge"); ap.add_argument("--edicion-merge")
    ap.add_argument("--cuadros-fx-desde", type=int, default=30, help="los primeros N cuadros del tramo llevan la apertura agresiva del fx de referencia: no se comparan")
    ap.add_argument("--referencia", help="(01-11) mp4 ya renderizado por la ruta COMPLETA con el mismo cambio: no se arma la referencia")
    a = ap.parse_args()
    P = Path(a.parche).resolve()
    pj = json.loads((P / "_parche.json").read_text(encoding="utf-8"))
    F0, F1 = pj["ventana"]
    if a.referencia:
        sys.exit(comparar_con_referencia(P, pj, F0, F1, Path(a.referencia)))
    proy = _dlx(a.proy, True).resolve()
    ad = a.ad
    E = proy / ad / "edit"
    ST = P.parent / (P.name + "_ref")
    if ST.exists():
        shutil.rmtree(ST)
    ST.mkdir(parents=True)
    # copia de trabajo (con COPIAS de los mp4 que split_aroll/render_ugc escriben)
    TC = ST / "_pieza" / proy.name
    EC = TC / ad / "edit"
    EC.mkdir(parents=True)
    for f in [proy / "_edicion.json"]:
        shutil.copy2(f, TC / f.name)
    for f in (proy / ad).iterdir():
        if f.is_file() and f.suffix.lower() in (".json", ".md", ".txt", ".ass"):
            shutil.copy2(f, TC / ad / f.name)
    for f in E.iterdir():
        if f.is_dir() and f.name in ("fonts", "_remotion", "transcripts", "mat"):
            shutil.copytree(f, EC / f.name, ignore=shutil.ignore_patterns("*.mp4", "*.mov", "*.webm"))
        elif f.is_file() and (f.name in ("av_nosubs.mp4", "av_nosubs_prebroll.mp4", "av_nosubs_detras.mp4") or
                              (f.suffix.lower() not in (".mp4", ".mov", ".webm") and f.stat().st_size < 80e6)):
            shutil.copy2(f, EC / f.name)
    # ⛔ split_aroll toma como base el av_nosubs si es MÁS NUEVO que el prebroll (lo cree un rebuild) y compondría sobre un video ya
    # compuesto (a-roll corrido dos veces): la base tiene que quedar más nueva
    os.utime(EC / "av_nosubs_prebroll.mp4", None)
    if a.split_json:
        shutil.copy2(a.split_json, EC / "split.json")
    if a.job_merge:
        j = json.loads((EC / "job.json").read_text(encoding="utf-8"))
        for k, v in json.loads(Path(a.job_merge).read_text(encoding="utf-8")).items():
            j.setdefault(k, {}).update(v) if isinstance(v, dict) and isinstance(j.get(k), dict) else j.__setitem__(k, v)
        (EC / "job.json").write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
    ed = json.loads((TC / "_edicion.json").read_text(encoding="utf-8"))
    if a.edicion_merge:
        ed.setdefault(ad, {}).update(json.loads(Path(a.edicion_merge).read_text(encoding="utf-8")))
        (TC / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    import time
    t0 = time.time()
    if (EC / "split.json").exists() and pj["capas"] in ("video", "todo"):
        print("== referencia: split_aroll COMPLETO")
        run([sys.executable, str(EDIC / "scripts" / "componer" / "split_aroll.py"), str(EC)])
    # render_ugc con --desde-s/--hasta-s NO sirve de referencia: su `-ss` antes de `-i` reinicia el PTS y los subtítulos ASS «resto»
    # salen corridos (medido 07-10, PSNR 25 dB en la banda del subtítulo). La referencia es el render COMPLETO real.
    print("== referencia: render_ugc COMPLETO (Remotion + composición real) — varios minutos")
    # (08-10) mismo formato de capa que eligió el parche (ProRes si el entregable lo era: ad4/ad5), no vp8 fijo
    env = {**os.environ, "PYTHONUTF8": "1", "REMOTION_CAPA": os.environ.get("REMOTION_CAPA") or pj.get("capa_formato") or "vp8"}
    run([sys.executable, str(EDIC / "scripts" / "remotion" / "render_ugc.py"), str(TC), ad], env=env)
    print("== referencia: fx_pass.fx REAL sobre el final completo")
    import fx_pass as FP
    ep = {**(ed.get("_default") or {}), **(ed.get(ad) or {})}
    sys.path.insert(0, str(EDIC / "scripts" / "componer"))
    import parche_ventana as PV
    o, leaks, fuera = PV.luces_de(E, ep, None)
    cuts = o["cuts"] if o["cuts"] else FP.cuts_from_timeline(E / "timeline.json")
    ref_fx = ST / "referencia_fx.mp4"
    FP.fx(str(EC / "final.mp4"), str(ref_fx), cuts, every=o["every"], audio=False, solo_apertura=True, salvo=o["salvo"])
    print(f"   referencia lista en {time.time() - t0:.0f} s")
    # comparación por cuadro (el índice del cuadro es el MISMO en el parche y en la referencia)
    nuevo = P / "final_parchado.mp4"
    viejo = Path(pj.get("viejo") or (P / "final_gop30.mp4"))
    n = F1 - F0
    ks = [F0 + k for k in range(0, n, 5)]
    cuad_n = PI.leer_cuadros(nuevo, ks)
    cuad_r = PI.leer_cuadros(ref_fx, ks)
    cuad_n2 = PI.leer_cuadros(nuevo, ks, 1080, 1920)
    cuad_r2 = PI.leer_cuadros(ref_fx, ks, 1080, 1920)
    p4 = [PI.psnr(cuad_n[k], cuad_r[k]) for k in ks]
    pf = [PI.psnr(cuad_n2[k], cuad_r2[k]) for k in ks]
    sg = [float((cuad_n[k] - cuad_r[k]).mean()) for k in ks]
    print(f"== DENTRO de la ventana [{F0},{F1}): {len(ks)} cuadros muestreados (1 de cada 5)")
    print(f"   PSNR luma a 1/4 de resolución: mín {min(p4):.1f} · media {np.mean(p4):.1f} · máx {max(p4):.1f} dB")
    print(f"   PSNR luma a resolución completa: mín {min(pf):.1f} · media {np.mean(pf):.1f} dB · diferencia de luma media (nuevo − ref) {np.mean(sg):+.2f}")
    # fuera de la ventana: bit a bit contra el entregable anterior
    d1, a1 = VA.leer_au(viejo); d2, a2 = VA.leer_au(nuevo)
    malos = [k for k in list(range(0, F0)) + list(range(F1, len(a1))) if d1[a1[k][0]:a1[k][1]] != d2[a2[k][0]:a2[k][1]]]
    print(f"== FUERA de la ventana: {len(a1) - (F1 - F0)} AUs, distintas: {len(malos)} {'(IDÉNTICAS bit a bit)' if not malos else malos[:10]}")
    # (08-10) piso medido: ventana vs entregable en cuadros SIN cambio = 41,0 dB (a3), y el entregable vs una referencia
    # independiente nunca pasa de ~45 (IMPREVISTOS «PSNR ≈ 37-40»): exigir mín > 40 dentro de la ventana era más estricto que el
    # ruido de dos codificaciones (ad4 08-10: mín 38,3 · media 40,6 con el cambio de b-roll y fuera idéntico bit a bit).
    ok = min(p4) >= 37 and np.mean(p4) >= 40 and not malos
    print(f"== {'VERDE' if ok else 'ROJO'}: dentro mín ≥ 37 y media ≥ 40 dB (1/4) y fuera idéntico")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
