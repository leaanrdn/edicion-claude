"""inicio_de_toma.py — ¿alguna toma de una grabación REAL (FOUNDER) quedó cortada en la PRIMERA palabra? (16-10)

⛔ POR QUÉ (gemelo de `fin_de_toma.py`, que sólo mira el FINAL): el 16-10 dos tomas salieron cortadas al INICIO con todo
en verde. FOUNDER-CUERPO-LOTAPA ad1/03: Whisper oyó «El» por «Al» → nota 0,5 < 0,6 → el matcher de `tomas_founder.py`
cortó en «mes» y se oía «…s, afloja». FOUNDER-H40 ad3/01: faltaba «Con». Esta prueba mira el CLIP YA CORTADO (no el
crudo) con dos pruebas independientes:

  1. PALABRA: Whisper escucha SÓLO los primeros ~2,5 s del clip y se compara la 1.ª palabra oída con la 1.ª del guión
     (`_tomas.json` → `txt`). Igual (≥ 0,8) → OK · parecida (0,4-0,8: «al»/«el») → DUDOSO · otra (< 0,4) → ROJO.
     Whisper puede equivocarse igual que el matcher → por eso existe la 2.
  2. VOLUMEN (no depende de Whisper): un clip bien cortado arranca con un silencito/respiración. Se mide la energía
     de los primeros 30 ms (3 ventanas de 10 ms) contra el p90 del clip: ≥ -14 dB (voz ya a pleno) → ROJO ·
     -14…-20 dB → DUDOSO · más bajo → OK. Calibrado 16-10 con 40 tomas buenas (peor: -17,3) y 2 malas (-0,9 y -11,3).

Resultado por toma OK / DUDOSO / ROJO con la razón; el peor de las dos pruebas manda. Sale 1 si hay ROJO — y también
si encuentra 0 tomas (con el NOMBRE de un proyecto que no resuelve, `fin_de_toma` daba «0 tomas · verde»).

    python scripts/verificar/inicio_de_toma.py <proyecto FOUNDER: nombre o ruta> [adN ...] [--sin-whisper] [--todo]
    python scripts/verificar/inicio_de_toma.py FOUNDER-H40
    python scripts/verificar/inicio_de_toma.py C:/Users/user/Downloads/FOUNDER/FOUNDER-H40 ad3

`--todo` imprime también las OK. `--sin-whisper` = sólo volumen (rápido, 0 GPU). Corre en `editar.py` (paso qa_build)
junto a `fin_de_toma.py`. Whisper usa `gpu_lock.cargar_whisper` (turno + caché; la 2.ª corrida no carga el modelo).
"""
import json
import re
import subprocess
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))

SEG_PALABRA = 2.5           # s del clip que escucha Whisper
VOL_ROJO = -14.0            # dB bajo el p90: ≥ esto = la voz ya está a pleno en los primeros 30 ms
VOL_DUDOSO = -20.0
P_OK = 0.8                  # parecido 1.ª palabra oída vs guión
P_ROJO = 0.4
ORDEN = {"OK": 0, "DUDOSO": 1, "ROJO": 2}


def norm(txt):
    t = unicodedata.normalize("NFD", txt.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]+", " ", t).split()


def _pcm(clip, dur):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-t", f"{dur:.2f}", "-vn", "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16)


def prueba_volumen(clip):
    """(veredicto, razón, dB) — energía de los primeros 30 ms contra el p90 del clip (envolvente 10 ms)."""
    import numpy as np
    x = _pcm(clip, 6.0).astype(float)
    n = len(x) // 160
    if n < 10:
        return "ROJO", "el clip no tiene audio medible", None
    e = 20 * np.log10(np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-9)
    p90 = float(np.percentile(e, 90))
    if p90 < 20:
        return "ROJO", f"el clip está casi mudo (p90 {p90:.0f} dB)", None
    d = float(e[:3].mean() - p90)
    if d >= VOL_ROJO:
        return "ROJO", f"arranca con la voz ya a pleno ({d:+.1f} dB del habla en los primeros 30 ms; umbral {VOL_ROJO:g})", d
    if d >= VOL_DUDOSO:
        return "DUDOSO", f"arranca con volumen alto ({d:+.1f} dB; rojo ≥ {VOL_ROJO:g}, dudoso ≥ {VOL_DUDOSO:g})", d
    return "OK", f"arranca desde el silencio ({d:+.1f} dB)", d


_M = {}


def _whisper():
    if "m" not in _M:
        from scripts.comun.gpu_lock import cargar_whisper
        _M["m"] = cargar_whisper("medium", "inicio_de_toma")
    return _M["m"]


def prueba_palabra(clip, txt):
    """(veredicto, razón, oída) — 1.ª palabra que Whisper oye en los primeros 2,5 s vs 1.ª del guión."""
    import numpy as np
    pri = (norm(txt) or [""])[0]
    if not pri:
        return "DUDOSO", "el guión de la toma no tiene primera palabra", None
    a = _pcm(clip, SEG_PALABRA).astype(np.float32) / 32768.0
    if len(a) < 1600:
        return "ROJO", "el clip no tiene audio", None
    r = _whisper().transcribe(a, language="es", word_timestamps=True, condition_on_previous_text=False,
                              temperature=0.0, fp16=False)
    ws = [w for s in r["segments"] for w in s.get("words", []) if norm(w["word"])]
    if not ws:
        return "DUDOSO", "Whisper no oyó ninguna palabra en los primeros 2,5 s", None
    oida = norm(ws[0]["word"])[0]
    rr = SequenceMatcher(None, oida, pri).ratio()
    if oida == pri or rr >= P_OK:
        return "OK", f"1.ª palabra oída «{oida}» = guión «{pri}»", oida
    if pri.isdigit() or oida.isdigit():
        return "DUDOSO", f"1.ª palabra oída «{oida}» vs guión «{pri}» (número: no comparable)", oida
    if rr >= P_ROJO:
        return "PARECIDA", f"1.ª palabra oída «{oida}» ≠ guión «{pri}» (parecido {rr:.2f}; ¿Whisper o corte?)", oida
    # una respiración/muletilla oída antes y la del guión justo después: no es corte, pero se avisa
    if len(ws) > 1 and norm(ws[1]["word"]) and SequenceMatcher(None, norm(ws[1]["word"])[0], pri).ratio() >= P_OK \
            and len(oida) <= 3:
        return "DUDOSO", f"oyó «{oida}» antes de «{pri}» (¿ruido/muletilla al inicio?)", oida
    return "ROJO", f"la toma arranca en «{oida}» y el guión empieza «{pri}» (parecido {rr:.2f}) — falta el inicio", oida


def resolver_proyecto(x):
    p = Path(x)
    if p.is_dir():
        return p
    try:
        from scripts.comun import tanda_nombre as TN
        q = TN.dl_dir(x)
        if q and Path(q).is_dir():
            return Path(q)
    except Exception:  # noqa: BLE001
        pass
    for nom in (x, f"FOUNDER-{x}"):
        q = Path("C:/Users/user/Downloads/FOUNDER") / nom
        if q.is_dir():
            return q
    return p


def revisar_toma(pieza, t, con_whisper):
    clip = pieza / t["clip"]
    if not clip.exists():
        return "ROJO", f"no está el clip {clip}"
    vv, vr, _ = prueba_volumen(clip)
    if con_whisper:
        pv, pr, _ = prueba_palabra(clip, t["txt"])
    else:
        pv, pr = "OK", "(palabra no medida: --sin-whisper)"
    # «parecida» (al/el): Whisper puede oír mal la misma palabra que el matcher. Si el clip arranca desde el silencio,
    # la palabra no está cortada (una palabra cortada arranca a pleno) → OK con nota; si no, DUDOSO.
    if pv == "PARECIDA":
        if vv == "OK":
            pv, pr = "OK", pr + " — el clip arranca desde el silencio: Whisper oye mal, no hay corte"
        else:
            pv = "DUDOSO"
    # el crudo mismo empieza con la voz (ini ≈ 0): no se puede recortar antes; con la palabra bien oída es aviso, no rojo
    if vv == "ROJO" and pv == "OK" and con_whisper and float(t.get("ini", 1)) <= 0.1:
        vv = "DUDOSO"
        vr += " — el crudo ya empieza con la voz (ini ≤ 0,1 s): no se puede recortar antes; escuchar la 1.ª palabra"
    peor = vv if ORDEN[vv] >= ORDEN[pv] else pv
    partes = []
    if vv != "OK":
        partes.append("volumen: " + vr)
    if pv != "OK":
        partes.append("palabra: " + pr)
    return peor, " · ".join(partes) if partes else f"{pr}; {vr}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    con_whisper = "--sin-whisper" not in sys.argv
    todo = "--todo" in sys.argv
    if con_whisper:
        try:
            import whisper  # noqa: F401
        except ImportError:   # el Python de Git Bash (venv de video-use) no lo trae; el de los pasos de editar.py sí
            alt = Path(r"C:/Program Files/Python312/python.exe")
            if alt.exists() and Path(sys.executable) != alt:
                sys.exit(subprocess.call([str(alt), *sys.argv]))
            print("!! sin whisper instalado: se corre sólo la prueba de volumen")
            con_whisper = False
    proy = resolver_proyecto(args[0])
    if not proy.is_dir():
        print(f"== inicio_de_toma · {args[0]} · ROJO — no encuentro el proyecto (pasar la ruta completa)")
        sys.exit(1)
    piezas = [proy / p for p in args[1:]] or sorted(p for p in proy.glob("ad*") if p.is_dir())
    cuenta = {"OK": 0, "DUDOSO": 0, "ROJO": 0}
    n = 0
    for pz in piezas:
        tj = pz / "_tomas.json"
        if not tj.exists():
            continue
        for t in json.loads(tj.read_text(encoding="utf-8"))["tramos"]:
            n += 1
            v, razon = revisar_toma(pz, t, con_whisper)
            cuenta[v] += 1
            if v != "OK" or todo:
                print(f"   {'!!' if v == 'ROJO' else '~~' if v == 'DUDOSO' else '  '} {v:6s} {pz.name} {t['clip']} "
                      f"[{t.get('etq', '')}] {razon}")
    if n == 0:
        print(f"== inicio_de_toma · {proy.name} · ROJO — 0 tomas (¿nombre mal puesto o falta `_tomas.json`?)")
        sys.exit(1)
    print(f"== inicio_de_toma · {proy.name} · {n} tomas · OK {cuenta['OK']} · DUDOSO {cuenta['DUDOSO']} · ROJO "
          f"{cuenta['ROJO']} — " + (f"ROJO — {cuenta['ROJO']} toma(s) cortada(s) en la primera palabra" if cuenta["ROJO"]
                                    else "verde — ninguna toma corta la primera palabra"))
    sys.exit(1 if cuenta["ROJO"] else 0)


if __name__ == "__main__":
    main()
