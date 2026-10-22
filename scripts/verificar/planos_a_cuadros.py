"""Un cuadro por PLANO de cada referencia + manifiesto con todo lo que el sistema ya sabe de ese plano.

Para describir el CONTENIDO de cada plano sin Gemini (sin cuota; Leandro 07-10: «reemplaza gemini con
claude»): un agente Sonnet mira SÓLO estos cuadros (uno por plano, 540 px) y escribe los prompts.
El análisis local (`analizar_referencias.py --sin-gemini`) da tiempos, quién, composición, tipo de imagen y
persona (Gemma), pero NO qué se ve; eso es lo que el agente completa.

Uso:  python scripts/verificar/planos_a_cuadros.py Downloads/R74 [t4 t5 …]   (sin refs = todas)
Sale: <T>/_referencias/_analisis/_planos/<ref>_pNN.jpg + <ref>_PLANOS.json
      (por plano: n, t0, t1, quien, composicion, tipo_imagen, medio, persona, dice = lo que la VOZ de la
       referencia dice en ese tramo, y la respuesta de `_dudosos/_RESPUESTAS.json` si el plano fue dudoso)
"""
import json, re, subprocess, sys
from pathlib import Path


def cuadro(video, t, out):
    for atras in (0, 0.3, 0.8):
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t - atras, 0):.3f}", "-i", str(video),
                            "-frames:v", "1", "-vf", "scale=540:-1", "-q:v", "4", str(out)])
        if r.returncode == 0 and Path(out).exists():
            return
    raise RuntimeError(f"sin cuadro: {video} t={t}")


def main(T, refs):
    ref_dir = Path(T) / "_referencias"
    an = ref_dir / "_analisis"
    outd = an / "_planos"
    outd.mkdir(parents=True, exist_ok=True)
    resp = {}
    rp = an / "_dudosos" / "_RESPUESTAS.json"
    if rp.exists():
        resp = json.loads(rp.read_text(encoding="utf-8"))
    jsons = sorted((p for p in an.glob("*.json") if not p.stem.startswith("_") and not p.stem.endswith("_PLANOS")),
                   key=lambda p: (int(re.sub(r"\D", "", p.stem) or 0), p.stem))
    for js in jsons:
        ref = js.stem
        if refs and ref not in refs:
            continue
        d = json.loads(js.read_text(encoding="utf-8"))
        gp = an / "_work_sin_gemini" / ref / "gemma.json"
        gem = json.loads(gp.read_text(encoding="utf-8"))["planos"] if gp.exists() else []
        tp = ref_dir / "edit" / "transcripts" / f"{ref}.json"
        words = json.loads(tp.read_text(encoding="utf-8"))["words"] if tp.exists() else []
        words = [w for w in words if w.get("type", "word") == "word"]
        out = []
        for n, p in enumerate(d["planos"]):
            t0, t1 = p["t0"], p["t1"]
            # número de plano DESDE 1 = el que usa `planos_vs_prompts.py` sobre el análisis (i + 1); los ids de
            # `_dudosos` usan el índice desde 0
            img = f"{ref}_p{n + 1:02d}.jpg"
            cuadro(ref_dir / f"{ref}.mp4", (t0 + t1) / 2, outd / img)
            g = gem[n] if n < len(gem) else {}
            dice = " ".join(w["text"] for w in words if t0 - 0.05 <= (w["start"] + w["end"]) / 2 < t1)
            e = {"plano": n + 1, "t0": round(t0, 2), "t1": round(t1, 2), "dur": round(t1 - t0, 2), "img": img,
                 "quien": p.get("quien"), "hablando": p.get("_hablando"), "composicion": p.get("composicion"),
                 "tipo_imagen": p.get("tipo_imagen"), "medio": p.get("medio"), "toma": g.get("toma"),
                 "persona": g.get("persona") or p.get("persona"), "apertura": (p.get("apertura") or {}).get("tipo"),
                 "dice": dice}
            for k, v in resp.items():   # respuesta de los dudosos (id <ref>_<tipo><n>)
                if re.fullmatch(rf"{ref}_(medio|mirada){n}", k):
                    e["dudoso_resuelto"] = v
            out.append(e)
        ov = [{"t0": o["t0"], "t1": o["t1"], "texto": o.get("texto"), "tipo": o.get("tipo"),
               "estilo": (o.get("estilo") or {}).get("estilo")} for o in d.get("overlays", [])]
        (an / f"{ref}_PLANOS.json").write_text(json.dumps({"ref": ref, "dur_s": d.get("dur_s"), "planos": out,
                                                            "overlays": ov}, ensure_ascii=False, indent=1),
                                               encoding="utf-8")
        print(f"{T} {ref}: {len(out)} planos -> {outd}")


if __name__ == "__main__":
    main(sys.argv[1], set(sys.argv[2:]))
