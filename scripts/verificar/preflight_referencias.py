# -*- coding: utf-8 -*-
"""⛔ REEMPLAZADO (02-10) por `scripts/verificar/analizar_referencias.py <Downloads/RNN>` (un comando, sin Claude:
transcribe, Gemini estructurado, OCR, transiciones, geometría, música; deja `_referencias/_ESTRUCTURA.md`,
`_analisis/<ref>.md` y `<ref>.json`). Este script queda sólo para el formato viejo `_PREFLIGHT.md`.

PREFLIGHT de una renovada con referencias: TODO lo visual de TODAS las referencias, en TEXTO, en un comando.

    python scripts/verificar/preflight_referencias.py <Downloads/RNN> [--modelo M] [--rehacer] [--solo jj4,f6] [--hilos 3]

Corre, por cada video de `<RNN>/_referencias/`, las tres herramientas Gemini (1 llamada c/u, sin
frames ni tokens de Claude):
  · planos_referencia.py   → plano a plano · ¿HABLA en cuadro o es VO? · selfie/espejo · quién (sexo/edad)
  · objeto_en_mano.py      → qué tiene en la mano el que habla y desde cuándo
  · inserts_referencia.py --broll → todo lo que no es a-roll: recuadro (insert) o pantalla completa
y escribe `<RNN>/_referencias/_PREFLIGHT.md` con un `## <video>` por referencia + una TABLA de
veredictos arriba (HABLA/VO por video). Ese .md es lo que lee el subagente de ficha
(`analisis/_PROMPT-ficha-visual-referencias.md`) y lo que se muestra en la matriz.

Por qué existe (auditoría 30-09 de R64-R69): los errores de réplica salieron todos de leer mal la
referencia — R67-c1 y R68-c2 armadas a-roll siendo VO («mira a cámara» ≠ habla), R68-c1 con el
sexo cambiado, prompts sin el objeto en la mano o con el insert metido en el fondo. Las
herramientas existían, pero eran 3 comandos × 7 videos a mano y se salteaban.

Cachea cada salida en `<RNN>/_referencias/_preflight/<video>.<herramienta>.txt`: re-correr no
vuelve a gastar cuota (cuota gratis de gemini-3.5-flash: ~20/día → `--modelo gemini-3.8-flash`).
Si hay un Whisper `<video>.json` al lado del video, se pasa como `--transcript` (ubica la frase).
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
VIDEOS = (".mp4", ".mov", ".webm", ".m4v")
# 30-09: `planos_referencia.py` ya pregunta objeto en mano, composición (insert/recuadro), estilo,
# IMAGEN/VIDEO, fondo y resaltado → por default UNA llamada por video (la cuota gratis es ~20/modelo/día
# y 3 por video la agotaba a mitad de tanda). `--completo` suma las otras dos herramientas.
HERRAMIENTAS = [("planos", "planos_referencia.py", [])]
EXTRA = [("mano", "objeto_en_mano.py", []),
         ("inserts", "inserts_referencia.py", ["--broll"])]


def _python_con_gemini():
    """Un intérprete que tenga `truststore` + `google.genai`. En Git Bash `python` es el venv de
    video-use, que no los tiene (30-09: las 21 llamadas fallaron con ModuleNotFoundError)."""
    for py in (sys.executable, r"C:\Program Files\Python312\python.exe",
               str(AQUI.parents[1] / ".venv-voz" / "Scripts" / "python.exe")):
        if Path(py).exists() and subprocess.run([py, "-c", "import truststore, google.genai"],
                                                capture_output=True).returncode == 0:
            return py
    sys.exit("ningún Python con truststore + google-genai (pip install truststore google-genai)")


PY = None


def correr(video, nombre, script, extra, modelo, rehacer, cache):
    out = cache / f"{video.stem}.{nombre}.txt"
    if out.exists() and not rehacer and out.stat().st_size > 40:
        return out.read_text(encoding="utf-8")
    cmd = [PY, str(AQUI / script), str(video), *extra]
    # 02-10: la transcripción vive en `_referencias/edit/transcripts/<ref>.json` (la deja
    # `analizar_referencias.py`); antes buscaba `<ref>.json` al lado del video y nunca la encontraba,
    # por eso `_PREFLIGHT.md` de R68 no traía ninguna línea «suena:».
    tr = video.parent / "edit" / "transcripts" / f"{video.stem}.json"
    if not tr.exists():
        tr = video.with_suffix(".json")
    if tr.exists() and nombre != "inserts":
        cmd += ["--transcript", str(tr)]
    if modelo:
        cmd += ["--modelo", modelo]
    # Tope por llamada (01-10: jj3, una referencia de varios minutos, colgó la corrida 40 min y R69
    # no llegó a arrancar). Uno colgado se informa como falla y el resto sigue.
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env={**__import__("os").environ, "PYTHONUTF8": "1"}, timeout=600)
    except subprocess.TimeoutExpired:
        return "!! FALLÓ: más de 10 min (¿video largo? cortalo a lo que cubre el guión y re-corré)"
    txt = (r.stdout or "").strip()
    if r.returncode or not txt:
        return f"!! FALLÓ ({r.returncode}): {(r.stderr or '').strip()[-400:]}"
    out.write_text(txt, encoding="utf-8")
    return txt


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    modelo = a[a.index("--modelo") + 1] if "--modelo" in a else None
    hilos = int(a[a.index("--hilos") + 1]) if "--hilos" in a else 3
    rehacer = "--rehacer" in a
    if "--completo" in a:
        HERRAMIENTAS.extend(EXTRA)
    refs = Path(a[0]) / "_referencias"
    if not refs.is_dir():
        sys.exit(f"no existe {refs}")
    videos = sorted(p for p in refs.iterdir() if p.suffix.lower() in VIDEOS)
    if not videos:
        sys.exit(f"sin videos en {refs}")
    cache = refs / "_preflight"
    cache.mkdir(exist_ok=True)
    # caché GLOBAL por contenido (05-10): una referencia ya pasada en otra renovada trae su preflight renombrado
    sys.path.insert(0, str(AQUI.parents[0] / "comun"))
    import ref_cache
    if not rehacer:
        try:
            ref_cache.restaurar_tanda(refs, videos)
        except Exception as e:  # noqa: BLE001
            print(f"[caché refs] no se pudo restaurar: {e}")
    global PY
    PY = _python_con_gemini()

    trabajos = [(v, n, s, e) for v in videos for n, s, e in HERRAMIENTAS]
    with ThreadPoolExecutor(hilos) as ex:
        # `--solo jj4,f6` (01-10): rehace SÓLO esos videos y deja el resto del cache (uno que falló por
        # cuota no obliga a pagar otra vez los demás). Implica `--rehacer` para los nombrados.
        solo = set(a[a.index("--solo") + 1].split(",")) if "--solo" in a else None
        res = list(ex.map(lambda t: correr(*t, modelo, (t[0].stem in solo) if solo else rehacer, cache), trabajos))
    por = {}
    for (v, n, _, _), txt in zip(trabajos, res):
        por.setdefault(v.name, {})[n] = txt

    filas, cuerpo, fallas = [], [], 0
    for v in videos:
        d = por[v.name]
        ver = next((l.split("→", 1)[-1].strip() for l in d["planos"].splitlines()
                    if l.startswith("VEREDICTO")), "?")
        filas.append(f"| {v.name} | {ver} |")
        cuerpo.append(f"## {v.name}\n")
        for n, _, _ in HERRAMIENTAS:
            fallas += d[n].startswith("!!")
            cuerpo.append(f"### {n}\n```\n{d[n]}\n```\n")
    md = ["# PREFLIGHT de referencias — " + refs.parent.name, "",
          "> Generado por `scripts/verificar/preflight_referencias.py`. ⛔ HABLA/VO, sexo y edad del",
          "> avatar salen de ACÁ (no se cambian por variedad); lo superpuesto (insert) NO va al prompt-avatar.",
          "", "| referencia | veredicto |", "|---|---|", *filas, "", *cuerpo]
    dest = refs / "_PREFLIGHT.md"
    dest.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(["| referencia | veredicto |", "|---|---|", *filas]))
    print(f"\n→ {dest}  ({len(videos)} videos · {len(trabajos)} llamadas, cacheadas en {cache.name}/)"
          + (f"  ⚠ {fallas} FALLARON (cuota? → --modelo gemini-3.8-flash)" if fallas else ""))
    try:
        ref_cache.guardar_tanda(refs)
    except Exception as e:  # noqa: BLE001
        print(f"[caché refs] no se pudo guardar: {e}")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
