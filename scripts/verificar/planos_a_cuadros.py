"""Un cuadro por PLANO de cada referencia + manifiesto con todo lo que el sistema ya sabe de ese plano.

Para describir el CONTENIDO de cada plano sin Gemini (sin cuota; Leandro 07-10: «reemplaza gemini con
claude»): un agente Sonnet mira SÓLO estos cuadros (uno por plano, 540 px) y escribe los prompts.
El análisis local (`analizar_referencias.py --sin-gemini`) da tiempos, quién, composición, tipo de imagen y
persona (Gemma), pero NO qué se ve; eso es lo que el agente completa.

Uso:  python scripts/verificar/planos_a_cuadros.py Downloads/R74 [t4 t5 …] [--out DIR] [--cache-espacios DIR]
      (sin refs = todas; `--out` = escribir cuadros y _PLANOS.json en otra carpeta, p. ej. para calibrar sin tocar
       lo que leen las piezas; `--cache-espacios` = carpeta con `<ref>/espacios_pares.npz`)
Sale: <T>/_referencias/_analisis/_planos/<ref>_pNN.jpg + <ref>_PLANOS.json
      (por plano: n, t0, t1, quien, composicion, tipo_imagen, medio, persona, dice = lo que la VOZ de la
       referencia dice en ese tramo, la respuesta de `_dudosos/_RESPUESTAS.json` si el plano fue dudoso,
       07-11: `habla_camara` {modo, seguro, por} y `espacio` "E2"; arriba `habla_camara` (resumen) y `espacios`;
       29-11: `camara` {tipo, seguro, veo, por} = movimiento de cámara medido por `scripts/analisis/camara_plano.py`)

07-11 (Leandro: «que identifique cuando la persona habla a cámara» + «misma escenografía entre planos»): si el
análisis es anterior y no trae esos campos, se calculan acá desde la caché (`_work_sin_gemini/<ref>/b_boca.json`,
`espacios_pares.npz`; sin caché de espacios → GPU una vez para las refs que falten). El `<ref>.json` NO se toca.
"""
import json, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def cuadro(video, t, out):
    for atras in (0, 0.3, 0.8):
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t - atras, 0):.3f}", "-i", str(video),
                            "-frames:v", "1", "-vf", "scale=540:-1", "-q:v", "4", str(out)])
        if r.returncode == 0 and Path(out).exists():
            return
    raise RuntimeError(f"sin cuadro: {video} t={t}")


def _mods():
    for p in (str(RAIZ), str(RAIZ / "scripts" / "analisis")):
        if p not in sys.path:
            sys.path.insert(0, p)
    import espacios as ES
    import habla_camara as HC
    return HC, ES


def habla_y_espacios(ref_dir, ref, d, words, cache_esp=None, modelos=None):
    """Completa `habla_camara` por plano (en memoria) y devuelve (resumen_hc, espacios) — los del análisis si ya
    vienen; si no, desde la caché. `espacios` None = sin caché y sin `modelos`."""
    HC, ES = _mods()
    an = Path(ref_dir) / "_analisis"
    work = an / "_work_sin_gemini" / ref
    planos = d["planos"]
    hc = d.get("habla_camara")
    if not hc or not all(p.get("habla_camara") for p in planos):
        cuadros, combos = HC.cargar_cache(work)
        if cuadros is not None:
            HC.aplicar(planos, cuadros, words, combos if combos and len(combos) == len(planos) else None)
            hc = HC.resumen(planos, d.get("dur_s"))
    esp = d.get("espacios")
    if not esp_v4(esp):   # 07-11 noche: análisis anterior a v4 (sin mismo clip/mosaico) → caché o GPU; si no hay, el viejo
        cd = Path(cache_esp) / ref if cache_esp else work
        nuevo = ES.calcular(Path(ref_dir) / f"{ref}.mp4", work / "ocr_denso.json", planos, float(d.get("dur_s") or 0),
                            cd, modelos, ref)
        if nuevo is not None:
            esp = nuevo
            ES.aplicar(planos, esp)
    return hc, esp


def camara(ref_dir, ref, d):
    """29-11 (Leandro: el movimiento de cámara de la ref no llegaba al Veo): `camara` por plano {tipo, seguro, por, mov,
    veo} — la del análisis si ya viene; si no, `camara_plano.por_planos` (CPU, caché `_work_sin_gemini/<ref>/camara.json`)."""
    planos = d["planos"]
    if planos and all(p.get("camara") for p in planos):
        return [p["camara"] for p in planos]
    p = str(RAIZ / "scripts" / "analisis")
    if p not in sys.path:
        sys.path.insert(0, p)
    import camara_plano as CP
    return CP.por_planos(Path(ref_dir) / f"{ref}.mp4", planos, Path(ref_dir) / "_analisis" / "_work_sin_gemini" / ref)


def esp_v4(esp):
    """True si los espacios ya traen `repetidos` (v4). Sin eso, «0 clips reusados» sería mentira: no se midió."""
    return esp is not None and "repetidos" in esp


def main(T, refs, out_dir=None, cache_esp=None):
    ref_dir = Path(T) / "_referencias"
    an = ref_dir / "_analisis"
    dst = Path(out_dir) if out_dir else an
    outd = dst / "_planos"
    outd.mkdir(parents=True, exist_ok=True)
    resp = {}
    rp = an / "_dudosos" / "_RESPUESTAS.json"
    if rp.exists():
        resp = json.loads(rp.read_text(encoding="utf-8"))
    jsons = sorted((p for p in an.glob("*.json") if not p.stem.startswith("_") and not p.stem.endswith("_PLANOS")),
                   key=lambda p: (int(re.sub(r"\D", "", p.stem) or 0), p.stem))
    pend, datos = [], {}
    for js in jsons:
        ref = js.stem
        if refs and ref not in refs:
            continue
        d = json.loads(js.read_text(encoding="utf-8"))
        tp = ref_dir / "edit" / "transcripts" / f"{ref}.json"
        words = json.loads(tp.read_text(encoding="utf-8"))["words"] if tp.exists() else []
        words = [w for w in words if w.get("type", "word") == "word"]
        try:
            hc, esp = habla_y_espacios(ref_dir, ref, d, words, cache_esp)
        except Exception as e:  # noqa: BLE001 — sin habla/espacios el manifiesto sale igual (como antes del 07-11)
            print(f"{ref}: habla/espacios FALLÓ ({str(e)[:160]}) — sigue sin esos campos")
            hc, esp = d.get("habla_camara"), d.get("espacios")
        datos[ref] = [d, words, hc, esp]
        if not esp_v4(esp) and d.get("planos"):
            pend.append(ref)
    if pend:   # análisis viejo sin caché de espacios: GPU una sola vez para todas las que falten
        try:
            from scripts.comun.gpu_lock import gpu
            _, ES = _mods()
            with gpu("espacios (planos_a_cuadros) " + ",".join(pend)):
                modelos = ES.cargar_modelos()
                for ref in pend:
                    d, words = datos[ref][:2]
                    datos[ref][3] = habla_y_espacios(ref_dir, ref, d, words, cache_esp, modelos)[1]
                del modelos
        except Exception as e:  # noqa: BLE001
            print(f"espacios por GPU FALLÓ ({str(e)[:160]}) — {','.join(pend)} siguen sin espacio")
    for ref, (d, words, hc, esp) in datos.items():
        gp = an / "_work_sin_gemini" / ref / "gemma.json"
        gem = json.loads(gp.read_text(encoding="utf-8"))["planos"] if gp.exists() else []
        try:
            cam = camara(ref_dir, ref, d)
        except Exception as e:  # noqa: BLE001 — sin cámara el manifiesto sale igual (el brief usa la apertura de siempre)
            print(f"{ref}: cámara FALLÓ ({str(e)[:160]}) — sigue sin `camara`")
            cam = []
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
            h = p.get("habla_camara")
            if h:   # 07-11: HC habla a cámara (= PLANO FUERA) · HP habla sin mirar · MC mira muda (= VO, NO es a-roll)
                e["habla_camara"] = {k: h[k] for k in ("modo", "seguro", "por") if k in h}
            if n < len(cam) and cam[n]:   # 29-11: movimiento de cámara medido; `veo` = apertura del Veo (sólo si seguro)
                # `corte_interno` [t…] = tomas pegadas que limites_plano no separó → ahí hay planos de más (O03 p2)
                e["camara"] = {k: cam[n][k] for k in ("tipo", "seguro", "veo", "por", "temblor", "corte_interno")
                               if k in cam[n]}
            if esp is not None:
                e["espacio"] = (esp.get("plano_espacio") or {}).get(str(n + 1))
                # 07-11 noche (Leandro: «son el mismo clip invertido» · «p125 es un clip pero 4 a la vez»): el plano
                # REUSA el clip de otro (igual o espejado) / es un MOSAICO 2×2 de otros → en la réplica NO es otro prompt
                for r in esp.get("repetidos") or []:
                    if n + 1 in r["planos"][1:]:
                        e["mismo_clip"] = {"de": r["planos"][0], "espejo": n + 1 in r.get("espejo", [])}
                for m in esp.get("mosaicos") or []:
                    if m["plano"] == n + 1:
                        e["mosaico_de"] = m["de"]
            for k, v in resp.items():   # respuesta de los dudosos (id <ref>_<tipo><n>)
                if re.fullmatch(rf"{ref}_(medio|mirada){n}", k):
                    e["dudoso_resuelto"] = v
            out.append(e)
        ov = [{"t0": o["t0"], "t1": o["t1"], "texto": o.get("texto"), "tipo": o.get("tipo"),
               "estilo": (o.get("estilo") or {}).get("estilo")} for o in d.get("overlays", [])]
        man = {"ref": ref, "dur_s": d.get("dur_s"), "planos": out, "overlays": ov}
        if hc:
            man["habla_camara"] = hc
        if esp is not None:
            man["espacios"] = esp.get("espacios", [])
            man["espacios_dudosos"] = esp.get("dudosos", [])
            # 07-11: planos que el detector NO compara (placa; 3D/ilustración anatómicos). Un 3D con lugar (escena
            # animada) SÍ se compara: la hoja de espacios ya no los pinta a todos «sin lugar» por su tipo
            man["espacios_sin_lugar"] = esp.get("sin_espacio", [])
            if esp_v4(esp):   # sin v4 la clave NO se escribe (ausente = no medido; [] = medido y ninguno)
                man["repetidos"] = esp["repetidos"]          # [{"planos": [8, 51, 175], "espejo": [51, 175]}] (desde 1)
                man["mosaicos"] = esp.get("mosaicos", [])    # [{"plano": 125, "de": […], "cuadrantes": [TL, TR, BL, BR]}]
        (dst / f"{ref}_PLANOS.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{T} {ref}: {len(out)} planos -> {outd}"
              + (f" · {len(man.get('espacios', []))} espacios" if esp is not None else " · sin espacios")
              + (f" · HC {len(hc['planos']['habla_a_camara'])} planos" if hc else ""))


if __name__ == "__main__":
    a = sys.argv[1:]
    opt = {}
    for k in ("--out", "--cache-espacios"):
        if k in a:
            i = a.index(k)
            opt[k] = a[i + 1]
            del a[i:i + 2]
    main(a[0], set(a[1:]), opt.get("--out"), opt.get("--cache-espacios"))
