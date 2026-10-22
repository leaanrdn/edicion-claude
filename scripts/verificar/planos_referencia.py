# -*- coding: utf-8 -*-
"""PLANO A PLANO de un video de REFERENCIA, en texto — ¿es a-roll (habla a cámara) o VO sobre b-roll?

    python scripts/verificar/planos_referencia.py <video.mp4> [--transcript <whisper.json>] [--modelo …]

Leandro, 2026-09-29 (R68-c2): «c2 es b-roll. revisalo» — la ficha visual de jj2 lo había leído como
«diario en SELFIE que mira a cámara» y el guión salió a-roll con lipsync; en la referencia el hombre
NO habla: es VO sobre b-roll. Misma trampa que R67-c1 (27-09). Mirar a cámara ≠ hablar.

Sube el VIDEO ENTERO a Gemini en UNA llamada (sin frames ni tokens de Claude) y vuelve la lista de
planos: desde/hasta, qué se ve, quién, si HABLA (boca en sincronía con la voz), tipo de toma
(selfie · selfie espejo · filmado por otro · 3D · producto · gráfico), si mira a cámara y el texto
quemado. Con `--transcript` cada plano se imprime con la frase que suena encima (ubica el BLOQUE).
Al final, el VEREDICTO: % del tiempo con alguien hablando en cuadro → a-roll o VO sobre b-roll.
Clave y SSL: igual que `objeto_en_mano.py` (~/.gemini_key, truststore).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from objeto_en_mano import _cliente, _reintentar, frase_en, preguntar_video  # noqa: E402,F401

import time  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

PREGUNTA = """Sos asistente de edición. Este es un anuncio vertical. Separalo en PLANOS (cada corte de
cámara o cambio de imagen es un plano nuevo — un detector ya encontró cortes en: {cortes} s; usalos
como bordes, partí más si hay un cambio que no detectó). Para cada plano decime, en español:
Respondé SOLO un JSON válido:
{{"superpuesto_fijo": "lo que queda SUPERPUESTO por encima de muchos planos (presentador chico en una esquina tipo PIP —foto, 2D o 3D, dónde, % del ancho, si mueve la boca—, logo, marco), o \\"\\"",
 "planos": [{{"desde": 0.0, "hasta": 0.0,
             "que_se_ve": "descripción corta y concreta (lugar, acción, objetos, encuadre: close-up / plano medio / POV)",
             "quien": "nadie | mujer 50 | hombre 40 ... (con ropa si se ve: buzo con capucha, chaleco, bata)",
             "habla": "sí (su boca se mueve en sincronía con la voz) | no (la voz es en off o no hay voz)",
             "toma": "selfie | selfie espejo | POV mano | filmado por otro | 3D pixar | 3D realista/médico | 2D ilustración | radiografía/escaneo | producto | endcard | gráfico/placa",
             "fijo": "IMAGEN (cuadro quieto, foto o render fijo, aunque tenga zoom lento) | VIDEO (algo se mueve)",
             "fondo": "lugar o color dominante (p. ej. gimnasio, cabina de camión, turquesa liso)",
             "resaltado": "zona marcada con color/brillo y su color (p. ej. 'oído a cerebro en naranja'), o \\"\\"",
             "en_mano": "objeto/producto en la mano, o \\"\\"",
             "composicion": "pantalla completa | recuadro sobre otro plano (insert) | pantalla dividida",
             "mira_camara": "sí | no | n/a",
             "orientacion": "de frente | de perfil | diagonal | de espaldas | n/a (cómo está girado el cuerpo/cara respecto de la cámara)",
             "postura": "de pie | sentado | acostado | agachado | caminando | n/a",
             "frente_a": "qué tiene adelante o dónde se apoya: escritorio | mesa | mesada de cocina | espejo | volante | cama | sillón | nada",
             "animo": "ánimo/expresión de la persona en 1-3 palabras (cansado, preocupada, aliviado, sonríe, seria, dolorida…), o \\"\\" si no hay persona",
             "tono": "tono de la IMAGEN en pocas palabras: cálido | frío | apagado/desaturado | luminoso | oscuro | blanco y negro, y la luz (suave de ventana, dura, de consultorio…)",
             "texto_quemado": "texto grande en pantalla que no sea subtítulo, o \\"\\""}}]}}
Segundos con un decimal. Sé estricto con «habla»: mirar a cámara NO es hablar.
Si dos planos se PARECEN (misma persona, mismo lugar, misma acción), en «que_se_ve» de CADA uno decí
explícitamente en qué se diferencia del otro (encuadre, postura, hacia dónde mira, qué hace, qué tiene, fondo)."""

# Cadena de modelos (30-09): cada modelo tiene su propia cuota DIARIA gratis (~20 videos). Con la
# cuota agotada `_reintentar` esperaba ~5 min en 6 reintentos inútiles; ahora un 429 «PerDay» salta
# al siguiente. Gemma 4 NO sirve acá: no acepta video ni audio (para eso `planos_gemma.py`, por cuadros).
# Probados con VIDEO el 01-10 (jj2, 25 s; respuesta correcta = 9 planos + la primera frase oída + el
# titular del endcard): 3.6-flash ✅ 16 s · 3-flash-preview ✅ 17 s (9 planos, oye el audio) ·
# flash-lite (3.5 y latest) leen el video y el audio pero CUENTAN MAL los planos (13 en vez de 9) → no
# van en esta cadena · 2.5-flash / 2.5-flash-lite / 2.5-pro dan 404 aunque la clave los lista (fuera) ·
# los «pro» y omni dan cuota diaria agotada sin haberlos usado (nivel gratis sin cupo).
CADENA = ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash",
          "gemini-3-flash-preview", "gemini-flash-latest"]


def cortes_ffmpeg(video, umbral=0.25):
    """Los cortes del detector de `analizar-anuncio` (filtro ffmpeg `scene`), como pista."""
    import subprocess
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf",
                        f"select='gt(scene,{umbral})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return [round(float(l.split("pts_time:")[1].split()[0]), 1)
            for l in r.stderr.splitlines() if "pts_time:" in l]


def planos(video, modelo):
    preg = PREGUNTA.format(cortes=", ".join(map(str, cortes_ffmpeg(video))) or "ninguno")
    # 01-10: MODELO × CLAVE (el mejor modelo en todas las claves antes de bajar al siguiente)
    txt, planos.modelo, _ = preguntar_video(video, preg, CADENA, modelo)
    txt = txt.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        d = json.loads(txt)
        planos.superpuesto = d.get("superpuesto_fijo", "")
        return d.get("planos", [])
    except json.JSONDecodeError:
        print("!! respuesta no JSON:\n" + txt)
        return []


def main():
    a = sys.argv[1:]
    modelo = None                      # sin `--modelo`: el primero de CADENA (el mejor) con la clave más rápida
    if "--modelo" in a:
        i = a.index("--modelo"); modelo = a[i + 1]; del a[i:i + 2]
    words = []
    if "--transcript" in a:
        i = a.index("--transcript")
        d = json.loads(Path(a[i + 1]).read_text(encoding="utf-8")); del a[i:i + 2]
        words = d.get("words") or [w for s in d.get("segments", []) for w in s.get("words", [])]
    video = Path(a[0])
    ps = planos(video, modelo)
    print(f"== {video.name} · {len(ps)} planos ({getattr(planos, 'modelo', modelo)})")
    # 01-10 (R69 f6): el presentador chico fijo en la esquina no aparece en NINGÚN plano — la
    # pregunta por plano describe el fondo. Se pide aparte y se imprime arriba.
    if getattr(planos, "superpuesto", ""):
        print(f"SUPERPUESTO FIJO: {planos.superpuesto}")
    # IMAGEN fija vs VIDEO también MEDIDO (diferencia de cuadros al 20 % y 80 % del plano): lo que
    # Gemini dice en «fijo» es su lectura; si las dos no coinciden, se imprime «¿?» y manda la medida.
    import tempfile
    from planos_gemma import movimiento
    tmp = Path(tempfile.mkdtemp(prefix="planos_"))
    total = habla = 0.0
    for n, p in enumerate(ps, 1):
        d0, d1 = float(p.get("desde", 0)), float(p.get("hasta", 0))
        # el endcard/producto final no cuenta para HABLA/VO (01-10, R69 f4: 12 s de endcard
        # daban «VO» a un testimonio en selfie que habla todo su tramo)
        if not re.search(r"endcard|producto", str(p.get("toma", "")), re.I):
            total += max(0.0, d1 - d0)
        h = str(p.get("habla", "")).lower().startswith("s")
        habla += max(0.0, d1 - d0) if h else 0.0
        try:
            mov = movimiento(video, d0, max(d1, d0 + 0.1), tmp, n)
            med = "IMAGEN" if mov < 2.5 else "VIDEO"
        except Exception:  # noqa: BLE001
            mov, med = -1, "?"
        dice = "IMAGEN" if str(p.get("fijo", "")).upper().startswith("IMAGEN") else "VIDEO"
        fijo = med if med == dice or med == "?" else f"{med}¿?"
        # 01-10 (Leandro): tono de la imagen, ánimo, postura, frente a qué y orientación van al prompt.
        # ⛔ «diagonal» NO se escribe en el prompt: se pone «persona no mira a cámara» (lo dijo él).
        ori = str(p.get("orientacion", "")).lower()
        if "diagonal" in ori:
            p["mira_camara"], ori = "no", "persona no mira a cámara (en la ref está en diagonal)"
        nada = ("", "n/a", "nada", "ninguno")
        extra = " · ".join(x for x in (
            ori if ori not in nada else "",
            str(p.get("postura")) if str(p.get("postura", "")).lower() not in nada else "",
            f"frente a: {p['frente_a']}" if str(p.get("frente_a", "")).lower() not in nada else "",
            f"ánimo: {p['animo']}" if p.get("animo") else "",
            f"tono: {p['tono']}" if p.get("tono") else "",
            f"fondo: {p['fondo']}" if p.get("fondo") else "",
            f"en mano: {p['en_mano']}" if p.get("en_mano") else "",
            f"resaltado: {p['resaltado']}" if p.get("resaltado") else "",
            "" if "completa" in str(p.get("composicion", "completa")) else str(p.get("composicion")),
            f"TEXTO «{p['texto_quemado']}»" if p.get("texto_quemado") else "") if x)
        print(f"{n:2d}. {d0:5.1f}-{d1:5.1f}  {'HABLA' if h else 'mudo '}  {fijo:<8} {p.get('toma', ''):<18} "
              f"{p.get('quien', ''):<14} mira:{p.get('mira_camara', '?'):<3} {p.get('que_se_ve', '')}"
              + (f"\n        {extra}" if extra else ""))
        if words:
            print(f"        suena: «{frase_en(words, (d0 + d1) / 2, ancho=(d1 - d0) / 2 + 0.3)}»")
    if total:
        pct = 100 * habla / total
        ver = "A-ROLL (habla a cámara)" if pct >= 50 else "VO SOBRE B-ROLL (nadie habla en cuadro la mayor parte)"
        print(f"\nVEREDICTO: {pct:.0f}% del tiempo alguien HABLA en cuadro → {ver}")


if __name__ == "__main__":
    main()
