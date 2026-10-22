"""Saca UN cuadro por cada DUDOSO del análisis local de referencias y arma el manifiesto de preguntas.

Para verificar los dudosos SIN Gemini (sin cuota): un agente (Sonnet) mira sólo estos cuadros y
responde cada pregunta en texto. Leandro 07-10: «reemplaza gemini con claude».

Uso:  python scripts/verificar/dudosos_a_cuadros.py Downloads/R74 [Downloads/R75 ...]
Sale: <T>/_referencias/_analisis/_dudosos/<ref>_<n>.jpg (+ _b.jpg en foto/video) y _dudosos/_MANIFIESTO.json
Respuestas (las escribe el agente): _dudosos/_RESPUESTAS.json  {id: {"respuesta": ..., "nota": ...}}
"""
import json, re, subprocess, sys
from pathlib import Path

PREG_CARTEL = ("El texto «{texto}» (zona x {x0:.2f}-{x1:.2f}, y {y0:.2f}-{y1:.2f} del cuadro): "
               "¿es CARTEL de edición, SUBTÍTULO o texto que es parte de la IMAGEN (envase, lámina, pantalla)? "
               "Transcribí el texto exacto y decí estilo (color de caja/letra, mayúsculas).")
PREG_MEDIO = ("Plano {n} ({t0:.2f}-{t1:.2f} s): comparando el cuadro A (inicio) y B (final), "
              "¿es IMAGEN FIJA (con o sin zoom/paneo) o VIDEO con movimiento propio del sujeto? Describí el plano en una línea.")
PREG_MIRADA = ("Plano {n} ({t0:.2f}-{t1:.2f} s): ¿la persona mira a cámara, mira a otro lado o no se le ve la cara? "
               "Postura, frente a qué está, orientación (frente / de perfil / no mira a cámara), ánimo.")


def cuadro(video, t, out):
    # el último plano puede terminar después del último cuadro decodificable: se reintenta antes
    for atras in (0, 0.3, 0.8):
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t - atras, 0):.3f}", "-i", str(video),
                            "-frames:v", "1", "-vf", "scale=540:-1", str(out)])
        if r.returncode == 0 and Path(out).exists():
            return
    raise RuntimeError(f"sin cuadro: {video} t={t}")


def planos_de(texto):
    m = re.search(r"\(([\d,\s]+)\)\s*$", texto)
    return [int(x) for x in m.group(1).split(",") if x.strip()] if m else []


def main(tandas):
    for T in tandas:
        ref_dir = Path(T) / "_referencias"
        outd = ref_dir / "_analisis" / "_dudosos"
        outd.mkdir(parents=True, exist_ok=True)
        man = []
        for js in sorted((ref_dir / "_analisis").glob("t*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0)):
            ref = js.stem
            video = ref_dir / f"{ref}.mp4"
            d = json.loads(js.read_text(encoding="utf-8"))
            planos = d.get("planos", [])
            for i, o in enumerate(d.get("overlays", [])):
                if not o.get("dudoso"):
                    continue
                id_ = f"{ref}_cartel{i}"
                t = (o["t0"] + o["t1"]) / 2
                cuadro(video, t, outd / f"{id_}.jpg")
                x0, y0, x1, y1 = o.get("caja", [0, 0, 1, 1])
                man.append({"id": id_, "ref": ref, "tipo": "cartel", "t": round(t, 2), "imagenes": [f"{id_}.jpg"],
                            "duda": o.get("_dudas"), "pregunta": PREG_CARTEL.format(texto=o.get("texto"), x0=x0, x1=x1, y0=y0, y1=y1)})
            for dud in d.get("_meta", {}).get("dudosos", []):
                if "foto/video" in dud:
                    tipo, preg = "medio", PREG_MEDIO
                elif "mirada" in dud:
                    tipo, preg = "mirada", PREG_MIRADA
                else:
                    continue
                # ⚠ los números entre paréntesis de `_meta.dudosos` son SEGUNDOS (t0 redondeado), no índices de plano
                for s in planos_de(dud):
                    n = next((k for k, p in enumerate(planos) if p["t0"] - 0.5 <= s < p["t1"]), None)
                    if n is None:
                        continue
                    p = planos[n]
                    id_ = f"{ref}_{tipo}{n}"
                    if any(m["id"] == id_ for m in man):   # dos segundos de la lista en el mismo plano
                        continue
                    if tipo == "medio":
                        dur = p["t1"] - p["t0"]
                        cuadro(video, p["t0"] + min(0.1, dur * 0.1), outd / f"{id_}_a.jpg")
                        cuadro(video, p["t1"] - min(0.1, dur * 0.1), outd / f"{id_}_b.jpg")
                        imgs = [f"{id_}_a.jpg", f"{id_}_b.jpg"]
                    else:
                        cuadro(video, (p["t0"] + p["t1"]) / 2, outd / f"{id_}.jpg")
                        imgs = [f"{id_}.jpg"]
                    man.append({"id": id_, "ref": ref, "tipo": tipo, "plano": n, "imagenes": imgs,
                                "pregunta": preg.format(n=n, t0=p["t0"], t1=p["t1"])})
        (outd / "_MANIFIESTO.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
        cuenta = {}
        for m in man:
            cuenta[m["tipo"]] = cuenta.get(m["tipo"], 0) + 1
        print(f"{T}: {len(man)} dudosos {cuenta} -> {outd}")


if __name__ == "__main__":
    main(sys.argv[1:])
