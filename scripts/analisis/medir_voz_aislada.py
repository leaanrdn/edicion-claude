# -*- coding: utf-8 -*-
"""medir_voz_aislada.py — A/B de la etapa T (03-10): transcripción sobre la MEZCLA vs sobre la voz AISLADA (`aislar_voz.aislar`,
motores `voz` y `voz-llena`), todo con la función de edición `transcribir.transcribir` (Whisper medium + guarda de cola).

Leandro 03-10: «para la etapa de la voz/transcripción debés usar lo mismo que usás para la transcripción al editar». Antes de
cambiar el default se mide en una tanda con verdad (R68): palabras, alucinaciones, palabras SIN energía de voz, el puntaje de
`quien` (habla vs VO: la boca contra la energía) y el de carteles/subtítulo (`clasificar_texto`), sobre las MISMAS medidas en
caché (cortes, banco B, eventos, OCR) — sólo cambian las palabras y la envolvente.

Uso (.venv-voz, PYTHONUTF8=1):  python scripts/analisis/medir_voz_aislada.py C:/Users/user/Downloads/R68 [--solo jj7] [--out DIR]
Cachés: <T>/_referencias/_analisis/_work/_voz/<ref>_<variante>.{wav,json}. Sale <out>/medicion.json + tabla.
"""
import argparse
import json
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
for _p in (str(RAIZ), str(RAIZ / "scripts" / "verificar"), str(RAIZ / "scripts" / "analisis"), str(RAIZ / "scripts" / "audio"),
           str(RAIZ / "scripts" / "comun")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

VARIANTES = ("mezcla", "voz", "voz-llena")


def jl(p):
    return json.loads(Path(p).read_text(encoding="utf8"))


def js(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")


def preparar(videos, cache, log=print):
    """GPU (un candado): aislar con los dos motores y transcribir las tres variantes con `transcribir.transcribir`."""
    import aislar_voz as AV
    import transcribir as TR
    from scripts.comun.gpu_lock import gpu
    seg = {}
    with gpu("medir_voz_aislada"):
        for motor in ("voz", "voz-llena"):
            falta = [v for v in videos if not (cache / f"{v.stem}_{motor}.wav").exists()]
            if not falta:
                continue
            sep = AV.separador(motor)
            for v in falta:
                t = time.time()
                AV.aislar(v, cache / f"{v.stem}_{motor}.wav", motor, sep=sep)
                seg[f"{v.stem}_{motor}_sep"] = round(time.time() - t, 1)
                log(f"  sep {v.stem} {motor} {seg[f'{v.stem}_{motor}_sep']} s")
            del sep
        model = TR.cargar_modelo()
        for v in videos:
            for var in VARIANTES:
                dst = cache / f"{v.stem}_{var}.json"
                if dst.exists():
                    continue
                src = str(v) if var == "mezcla" else str(cache / f"{v.stem}_{var}.wav")
                t = time.time()
                texto, words, aviso = TR.transcribir(src, model)
                js(dst, {"language": "es", "text": texto, "words": words, "_aviso": aviso, "_s": round(time.time() - t, 1)})
                log(f"  T {v.stem} {var}: {len(words)} palabras {round(time.time() - t, 1)} s {aviso.strip()}")
    return seg


def medir(tanda, refs, cache, verdad_dir):
    import banco_b_boca as BB
    import clasificar_texto as CT
    import sin_gemini as SG
    import sistema_vs_auditoria as SVA
    an = tanda / "_referencias" / "_analisis"
    out = {}
    for v in refs:
        r = v.stem
        w = an / "_work_sin_gemini" / r
        ver_p = verdad_dir / f"{tanda.name}-{r}.json"
        if not (w / "b_boca.json").exists() or not ver_p.exists():
            out[r] = {"error": "sin caché de banco B o sin verdad"}
            continue
        ver = jl(ver_p)
        dur = SG.duracion(v)
        cz, ff, boca = jl(w / "cortes.json"), jl(w / "b_features.json"), jl(w / "b_boca.json")
        res = jl(w / "eventos.json") if (w / "eventos.json").exists() else {}
        ocr = next((p for p in (w / "ocr_denso.json", an / "_work" / "_paso-A" / "_ocr" / f"{r}.json") if p.exists()), None)
        lin = jl(ocr) if ocr else []
        lin = lin.get("lineas", lin) if isinstance(lin, dict) else lin
        rms_voz = BB.rms_audio(cache / f"{r}_voz.wav", dur)
        fila = {}
        for var in VARIANTES:
            words = [x for x in jl(cache / f"{r}_{var}.json")["words"]]
            hay, sin_aluc, n_dist = CT.voz_real(words)
            env = boca["rms"] if var == "mezcla" else BB.rms_audio(cache / f"{r}_{var}.wav", dur)
            sin_energia = sum(1 for x in words if not SG.tiene_voz(x, rms_voz))
            gated = SG.palabras_con_voz(words, env) if var != "mezcla" else words
            b2 = dict(boca, rms=env)
            clasif, _ = SG.clasificar_b(v, dur, cz["planos"], ff, b2)
            planos = [{k: c[k] for k in ("t0", "t1", "quien", "composicion", "costura", "caja")} for c in clasif]
            t = CT.limpiar(CT.clasificar(lin, gated, res, planos, dur))
            doc = {"planos": [dict(p, medio=None, bn=None) for p in planos], "transiciones": [], "overlays": [],
                   "subtitulo": None, "estructura": {"broll_hasta_s": SG.broll_hasta(planos, dur)}}
            CT.aplicar(doc, t)
            M = SVA.medir(doc, json.loads(json.dumps(ver)))
            fila[var] = {"palabras": len(words), "alucinadas": len(words) - len(sin_aluc), "distintas": n_dist, "hay_voz": hay,
                         "sin_energia_voz": sin_energia, "voz_s": SG.voz_segundos(env) if var != "mezcla" else None,
                         "voz_real_final": bool(gated) and CT.voz_real(gated)[0],
                         **{k: f"{M[k]['num']}/{M[k]['den']}" for k in ("quien", "overlays", "overlays_P", "sub_estilo", "sub_y",
                                                                         "sub_fija", "estructura")}}
        out[r] = fila
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("--solo")
    ap.add_argument("--out", default=str(RAIZ / "analisis" / "verdad-referencias" / "_final-03-10" / "_voz"))
    ap.add_argument("--verdad", default=str(RAIZ / "analisis" / "verdad-referencias"))
    a = ap.parse_args(argv)
    tanda = Path(a.tanda)
    videos = sorted((tanda / "_referencias").glob("*.mp4"))
    if a.solo:
        videos = [v for v in videos if v.stem in a.solo.split(",")]
    cache = tanda / "_referencias" / "_analisis" / "_work" / "_voz"
    cache.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    seg = preparar(videos, cache)
    t1 = time.time()
    res = medir(tanda, videos, cache, Path(a.verdad))
    js(Path(a.out) / f"medicion-{tanda.name}.json", {"segundos_gpu": round(t1 - t0, 1), "segundos_medir": round(time.time() - t1, 1),
                                                    "sep": seg, "refs": res})
    cols = ("palabras", "alucinadas", "sin_energia_voz", "voz_s", "voz_real_final", "quien", "overlays", "overlays_P", "sub_estilo",
            "sub_y", "sub_fija", "estructura")
    print("ref  variante   " + " ".join(f"{c[:10]:>10}" for c in cols))
    for r, fila in res.items():
        if "error" in fila:
            print(r, fila["error"])
            continue
        for var, m in fila.items():
            print(f"{r:4} {var:10} " + " ".join(f"{str(m.get(c))[:10]:>10}" for c in cols))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
