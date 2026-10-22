# -*- coding: utf-8 -*-
"""PLANO A PLANO de un video de referencia con GEMMA 4 (imágenes) — cuando Gemini no tiene cuota.

    python scripts/verificar/planos_gemma.py <ref.mp4> [...] [--umbral 0.25] [--hilos 4] [--out <md>]

Leandro, 2026-09-30 (R68-c2): «primer plano IMAGEN cerebro 2d radiografía… segundo plano IMAGEN
selfie mirror shot… tercer plano video producto en mano UGC POV close-up… cuarto VIDEO pixar 3d…»
— así quiere ver CADA plano b-roll de las referencias: qué se ve, en qué ESTILO, si es IMAGEN fija o
VIDEO. El c2 se había armado como 12 clips en el mismo living; la referencia cambiaba de estilo en
cada plano. Y la cuota diaria gratis de Gemini (video entero) se agota con ~20 llamadas.

Gemma 4 (`gemma-4-26b-a4b-it`, misma clave `~/.gemini_key`) NO acepta video ni audio (400/500),
pero sí imágenes. Entonces:
  1. ffmpeg detecta los cortes (`scene > umbral`); planos < 0,25 s se funden con el anterior.
  2. IMAGEN fija vs VIDEO se MIDE, no se adivina: diferencia media entre los cuadros al 20 % y al
     80 % del plano (0-255). < 2,5 → IMAGEN (o imagen con zoom lento si 2,5-6, ver «mov»).
  3. Un cuadro del medio de cada plano va a Gemma con un cuestionario fijo (estilo, qué se ve,
     persona, producto en mano, fondo, texto, recuadro o pantalla completa). Sin tokens de Claude.
  4. Si hay un Whisper `<ref>.json` al lado, cada plano lleva la frase que suena encima.
⚠ Con UN cuadro no se sabe si alguien HABLA: eso lo da `planos_referencia.py` (Gemini, con audio)
o el guión del cliente. Este script es para el QUÉ y el CÓMO de cada plano.
"""
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from leer_frames import _cliente, leer  # noqa: E402

MODELO = "gemma-4-26b-a4b-it"
PREGUNTA = """Es UN cuadro de un plano de un anuncio vertical. Respondé SOLO un JSON, en español rioplatense:
{"estilo": "uno de: UGC selfie · selfie en ESPEJO (se ve el celular) · POV/primer plano de mano · UGC filmado por otro · 3D estilo PIXAR · 3D realista/médico · 2D ilustración · radiografía/escaneo · gráfico o placa de texto · endcard de producto · producto solo (close-up) · otro",
 "que_se_ve": "una oración concreta: quién/qué, acción, encuadre (close-up, plano medio…)",
 "persona": "sexo, edad aparente, ropa, dónde está — o 'nadie'",
 "producto_en_mano": "qué objeto/producto tiene en la mano, o 'no'",
 "fondo": "lugar o color dominante del fondo (p. ej. 'turquesa liso', 'gimnasio', 'cabina de camión')",
 "resaltado": "si hay una zona del cuerpo marcada con color/brillo, cuál y de qué color — o 'no'",
 "texto": "texto quemado legible, literal — o ''",
 "composicion": "pantalla completa · recuadro superpuesto sobre otro plano · pantalla dividida"}"""


def cortes(video, umbral):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                "csv=p=0", str(video)], capture_output=True, text=True).stdout.strip())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf",
                        f"select='gt(scene,{umbral})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    ts = [float(l.split("pts_time:")[1].split()[0]) for l in r.stderr.splitlines() if "pts_time:" in l]
    bordes = [0.0]
    for t in ts:
        if t - bordes[-1] >= 0.25 and dur - t >= 0.25:
            bordes.append(t)
    bordes.append(dur)
    return list(zip(bordes[:-1], bordes[1:]))


def cuadro(video, t, dest, ancho=640):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                    "-vf", f"scale={ancho}:-2", "-q:v", "3", str(dest)], check=True)
    return dest


def movimiento(video, a, b, tmp, i):
    f1 = cuadro(video, a + 0.2 * (b - a), tmp / f"m{i}a.jpg", 240)
    f2 = cuadro(video, a + 0.8 * (b - a), tmp / f"m{i}b.jpg", 240)
    x = np.asarray(Image.open(f1).convert("L"), dtype=float)
    y = np.asarray(Image.open(f2).convert("L"), dtype=float)
    return float(np.abs(x - y).mean()) if x.shape == y.shape else 99.0


def frase(words, a, b):
    return " ".join(w.get("word", w.get("text", "")).strip() for w in words
                    if a - 0.05 <= float(w.get("start", 0)) < b).strip()


def analizar(video, umbral, hilos, cli):
    tr = video.with_suffix(".json")
    words = []
    if tr.exists():
        d = json.loads(tr.read_text(encoding="utf-8"))
        words = d.get("words") or [w for s in d.get("segments", []) for w in s.get("words", [])]
    ps = cortes(video, umbral)
    tmp = Path(tempfile.mkdtemp(prefix="planos_"))

    def uno(i_ab):
        i, (a, b) = i_ab
        mov = movimiento(video, a, b, tmp, i)
        img = cuadro(video, (a + b) / 2, tmp / f"p{i}.jpg")
        r = leer(cli, img, MODELO, PREGUNTA)
        return i, a, b, mov, r

    with ThreadPoolExecutor(hilos) as ex:
        res = sorted(ex.map(uno, enumerate(ps)))
    lineas = [f"## {video.name} · {len(ps)} planos ({MODELO}, umbral {umbral})", "",
              "| # | desde-hasta | IMAGEN/VIDEO | estilo | qué se ve | persona · mano · fondo | texto / resaltado | suena |",
              "|---|---|---|---|---|---|---|---|"]
    for i, a, b, mov, r in res:
        tipo = "IMAGEN" if mov < 2.5 else ("IMAGEN+zoom?" if mov < 6 else "VIDEO")
        comp = r.get("composicion", "")
        est = r.get("estilo", r.get("_crudo", "?")[:60]) + ("" if "completa" in comp else f" · {comp}")
        pm = " · ".join(str(r.get(k, "")) for k in ("persona", "producto_en_mano", "fondo"))
        tx = " · ".join(x for x in (f"«{r['texto']}»" if r.get("texto") else "",
                                    "" if str(r.get("resaltado", "no")).lower().startswith("no")
                                    else f"resaltado: {r['resaltado']}") if x)
        lineas.append(f"| {i + 1} | {a:.1f}-{b:.1f} | {tipo} (mov {mov:.1f}) | {est} | {r.get('que_se_ve', '')} | "
                      f"{pm} | {tx} | {frase(words, a, b)[:90]} |")
    return "\n".join(lineas)


def main():
    a = sys.argv[1:]
    umbral = float(a[a.index("--umbral") + 1]) if "--umbral" in a else 0.25
    hilos = int(a[a.index("--hilos") + 1]) if "--hilos" in a else 4
    out = Path(a[a.index("--out") + 1]) if "--out" in a else None
    for flag in ("--umbral", "--hilos", "--out"):
        if flag in a:
            i = a.index(flag); del a[i:i + 2]
    cli = _cliente()
    txt = "\n\n".join(analizar(Path(v), umbral, hilos, cli) for v in a)
    print(txt)
    if out:
        out.write_text(txt + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
