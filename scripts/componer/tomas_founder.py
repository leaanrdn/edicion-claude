# -*- coding: utf-8 -*-
"""tomas_founder.py — de una GRABACIÓN LARGA con varias tomas por párrafo (founder real) a un clip por tramo.

    python scripts/componer/tomas_founder.py <PROYECTO> F1 [F2 …]        # corta + escribe el .md de bloques
    python scripts/componer/tomas_founder.py <PROYECTO> F1 --plan        # sólo informa qué toma elige
    python scripts/componer/tomas_founder.py <PROYECTO> F1 --transcribir # re-transcribe el crudo (ver abajo)

⛔ EL TRANSCRIPT DEL CRUDO SE HACE ACÁ, NO CON `transcribir.py`: en una grabación que repite párrafos, Whisper
con `condition_on_previous_text` (el default) ALUCINA repeticiones con tiempos comprimidos (F7: el hook entero
en 1,3 s en el segundo 39) y deja HUECOS sin transcribir (F7 60-70 s). `--transcribir` usa
`condition_on_previous_text=False` + vocabulario de la marca; el viejo queda como `FN.v1.json`. Además toda
candidata que dura menos de MIN_S_TOK por token se descarta (es una alucinación, nadie habla tan rápido).

Nació con FOUNDER R1 GONZA (28-09): 9 grabaciones de 1-4 min donde Gonza lee cada párrafo 2-5 veces y
el motor (`build.py`) trabaja con UNA toma por clip. Sin esto había que elegir tomas a ojo.

ENTRADA
  <PROYECTO>/../<PROYECTO>-CRUDOS/FN.mp4                    la grabación entera (fuera del proyecto: `listar`
  <PROYECTO>/../<PROYECTO>-CRUDOS/transcripts/FN.json       es recursivo y la tomaría por un clip)
  guiones/<PROYECTO>/guion-*.md                             el guión APROBADO: `## FN · …` + `**HOOK** — …`,
                                                            `**CUERPO** — …`, `**CTA** — …`
CRITERIO (Leandro 28-09: «armo el guión y lo aprobás»; la toma que va es la ÚLTIMA COMPLETA de cada oración)
  · cada oración del guión se busca en las palabras de Whisper (tokens normalizados, sin tildes, números
    unificados) con SequenceMatcher; candidata = ≥ UMBRAL de sus tokens + arranque y final presentes;
  · de las candidatas va la ÚLTIMA (la toma corregida suele ser la última: F1 suma «B12» recién en la 4ª);
  · oraciones seguidas del guión cuyas tomas están seguidas en la grabación → UN clip (menos costuras);
    nunca se junta a través de HOOK / CUERPO / CTA (el cambio de modo va en un corte);
  · el clip se corta con margen hasta la mitad del hueco con la palabra vecina (tope 0,35 s): el recorte fino
    lo hace `build.py` por VAD.
SALIDA
  <PROYECTO>/adN/NN.mp4 + <PROYECTO>/adN/_tomas.json (FN → adN: qa_clips sólo reconoce `ad<número>`) (qué oración, de qué segundo del crudo, ratio)
  guiones/<PROYECTO>/<proyecto>-bloques.md   (formato de tanda: `# PARTE 1`, `## N · FN`, `` `[ETQ]` texto``),
  regenerado con TODAS las piezas cortadas — es el `guion` de `_edicion.json`.
ROJO (sale 1): una oración sin ninguna toma completa (p. ej. F7 «la razón uno» no está grabada) — se informa y
  la pieza no se corta hasta resolverla en el guión.
"""
import json, re, subprocess, sys, unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))
UMBRAL = 0.80
UMBRAL_2 = 0.62         # 2º intento, avisado: el guión APROBADO corrige lo que Whisper oyó mal («LARMELLO»)
MIN_S_TOK = 0.12        # s por token: menos que esto es una alucinación de Whisper, no una toma
MARGEN = 0.35
VOCAB = ("Mentra, ginkgo biloba, melisa, B6, B9, B12, D3, selenio, sublingual, gotas sublinguales, "
         "la fórmula que armé yo, zumbido, pitido, tinnitus, 2x1, 5.000.")
NUM = {"cero": "0", "uno": "1", "una": "1", "dos": "2", "tres": "3", "cuatro": "4", "cinco": "5", "seis": "6",
       "siete": "7", "ocho": "8", "nueve": "9", "diez": "10", "quince": "15", "treinta": "30", "sesenta": "60"}


UMBRAL_EXT = 0.6        # extensión de la 1ª/última palabra mal oída por Whisper
UMBRAL_EXT_CORTA = 0.4  # 16-10: palabra de ≤3 letras (del guión o de Whisper): «Al» oído «El» (0,5), «Con» oído «Cuando» (0,44)


def _umbral_ext(a, b):
    return UMBRAL_EXT_CORTA if min(len(a), len(b)) <= 3 else UMBRAL_EXT


def norm(txt):
    t = unicodedata.normalize("NFD", txt.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"(\d)\.(\d{3})", r"\1\2", t)                    # 5.000 -> 5000
    t = re.sub(r"\bdos por uno\b", "2x1", t)
    t = re.sub(r"[^a-z0-9x ]+", " ", t)
    return [NUM.get(w, w) for w in t.split()]


def leer_guion(md, pieza):
    """[(seccion, oracion)] de la pieza, en orden."""
    out, dentro = [], False
    for ln in Path(md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (F\d+)\b", ln)
        if m:
            dentro = m.group(1) == pieza
            continue
        m = re.match(r"^\*\*(HOOK|CUERPO|CTA)\*\* — (.+)$", ln)
        if dentro and m:
            txt = re.sub(r"⚠\s*\*\*\[[^\]]*\]\*\*", " ", m.group(2))
            for o in re.split(r"(?<=[.?!])\s+", txt.strip()):
                if norm(o):
                    out.append((m.group(1), o.strip()))
    return out


def palabras(js):
    d = json.loads(Path(js).read_text(encoding="utf-8"))
    ws = [w for w in (d["words"] if isinstance(d, dict) else d) if w.get("type", "word") == "word"]
    toks, idx = [], []                      # un token normalizado puede venir de una palabra con dos («5.000»)
    for i, w in enumerate(ws):
        for t in norm(w["text"]):
            toks.append(t); idx.append(i)
    # Whisper parte los números en palabras sueltas («2» «x1», «5» «000»): se vuelven a juntar
    j = 0
    while j < len(toks) - 1:
        a, b = toks[j], toks[j + 1]
        if (a.isdigit() and b in ("x1", "x")) or (a.isdigit() and b == "000"):
            toks[j] = a + b if b != "x" else a + "x"
            del toks[j + 1]; del idx[j + 1]
            continue
        j += 1
    return ws, toks, idx


def transcribir(crudos, pieza, tdir=None, vocab=None, modo="pedacitos"):
    """⛔ 08-10 (R4-MADRE ad2): el pase LARGO de Whisper esconde intentos repetidos estirando palabras. Default = POR
    PEDACITOS DE VOZ (`scripts/comun/voz_pedacitos.py`): cada tramo de voz por energía, transcripto aislado; los que no
    coinciden con el guión (`vocab`) o tienen señales de alucinación van a "ruido" y no entran al texto. `modo="largo"` =
    el pase largo de siempre. `tdir` = otra carpeta de salida (para probar sin pisar el transcript existente)."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from scripts.comun.gpu_lock import cargar_whisper  # 07-10: turno de Whisper del sistema
    tdir = Path(tdir) if tdir else crudos / "transcripts"
    tdir.mkdir(parents=True, exist_ok=True)
    js = tdir / f"{pieza}.json"
    if js.exists() and not (tdir / f"{pieza}.v1.json").exists():
        js.rename(js.with_name(f"{pieza}.v1.json"))
    m = transcribir.modelo = getattr(transcribir, "modelo", None) or cargar_whisper("medium", "tomas_founder")
    if modo == "pedacitos":
        try:
            from scripts.comun import voz_pedacitos as VP
            ws, peds, ruido = VP.transcribir_crudo(crudos / f"{pieza}.mp4", m=m, vocab=vocab)
            js.write_text(json.dumps({"language": "es", "text": " ".join(w["text"] for w in ws), "words": ws,
                                      "pedacitos": peds, "ruido": ruido}, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"  transcripto {pieza} POR PEDACITOS: {len(peds)} pedacitos · {len(ws)} palabras · "
                  f"{len(ruido)} descartado(s) como ruido/alucinación")
            for r in ruido:
                print(f"     ~ ruido {r['a']:.2f}-{r['b']:.2f} s «{r['texto'][:50]}» ({r['motivo']})")
            return
        except Exception as e:  # noqa: BLE001  (red de seguridad: si el módulo nuevo falla, el pase largo de siempre)
            print(f"  ~~ pedacitos falló ({type(e).__name__}: {e}) → pase largo")
    r = m.transcribe(str(crudos / f"{pieza}.mp4"), language="es", word_timestamps=True,
                     condition_on_previous_text=False, initial_prompt=VOCAB)
    ws = [{"type": "word", "text": w["word"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3)}
          for s in r["segments"] for w in s.get("words", [])]
    js.write_text(json.dumps({"language": "es", "text": r["text"].strip(), "words": ws}, ensure_ascii=False,
                             indent=1), encoding="utf-8")
    print(f"  transcripto {pieza}: {len(ws)} palabras (sin arrastre de contexto)")


def ataque_real(crudo, t_whisper, antes=0.35, despues=0.45):
    """Ataque de la voz por ENVOLVENTE (RMS 5 ms, piso + 12 dB, sostenido 25 ms) cerca del start de Whisper.
    ⛔ Por qué (FOUNDER R1, 28-09): Whisper da el start de la 1ª palabra ANTES del ataque real (se come la
    respiración); con el clip cortado desde ahí `build.py` toma la respiración como ataque y la costura sale con
    «cabeza larga» 100-190 ms, que ni un `removed` manual en el job arregla (probado en ad2/ad4/ad7/ad8)."""
    import numpy as np
    ini = max(0.0, t_whisper - antes)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ini:.3f}", "-t", f"{antes + despues:.3f}", "-i", str(crudo),
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(float)
    if len(x) < 800:
        return None
    env = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(80) / 80, mode="valid")[::80]) + 1e-9)
    piso = np.percentile(env[: max(4, int(antes * 200 * 0.6))], 30)
    for k in range(len(env) - 5):
        if (env[k:k + 5] > piso + 12).all():
            return ini + k * 0.005
    return None


def _reintentos(ws, peds, wa, wb):
    """Intentos fallidos dentro de ws[wa..wb] (pedacitos guardados en el transcript). Nunca rompe: si el módulo falla, []."""
    if not peds:
        return []
    try:
        from scripts.comun import voz_pedacitos as VP
        return VP.reintentos_en_rango(ws, peds, wa, wb)
    except Exception as e:  # noqa: BLE001
        print(f"        ~~ reintentos no se pudo medir ({type(e).__name__}: {e})")
        return []


def candidatas(S, T, ws=None, idx=None, umbral=UMBRAL):
    n, out = len(S), []
    for i in range(0, max(1, len(T) - max(2, n // 2))):
        win = T[i:i + n + max(3, n // 4)]
        bl = [b for b in SequenceMatcher(None, S, win, autojunk=False).get_matching_blocks() if b.size]
        if not bl:
            continue
        hit = sum(b.size for b in bl)
        if hit / n < umbral:
            continue
        s_ini, s_fin = bl[0].a, bl[-1].a + bl[-1].size - 1
        if s_ini > 1 or s_fin < n - 2:                                # arranque y final presentes
            continue
        a, b = i + bl[0].b, i + bl[-1].b + bl[-1].size - 1
        if ws is not None and ws[idx[b]]["end"] - ws[idx[a]]["start"] < MIN_S_TOK * n:
            continue                                                  # demasiado rápida: alucinación
        out.append((a, b, hit / n))
    # la misma toma aparece en varias ventanas corridas: queda la mejor de cada grupo que se solapa
    res = []
    for c in sorted(out, key=lambda c: (c[0], -c[2])):
        if res and c[0] <= res[-1][1]:
            if c[2] > res[-1][2]:
                res[-1] = c
            continue
        res.append(c)
    return res


def main():
    argv = list(sys.argv[1:])
    tdir = None                                        # 08-10: --transcripts-dir DIR = leer/escribir transcripts en otra carpeta
    modo = "largo" if "--modo-largo" in argv else "pedacitos"
    if "--transcripts-dir" in argv:
        k = argv.index("--transcripts-dir")
        tdir = Path(argv[k + 1])
        del argv[k:k + 2]
    args = [a for a in argv if not a.startswith("--")]
    plan = "--plan" in sys.argv
    if len(args) < 2:
        sys.exit(__doc__)
    proy = Path(args[0]).resolve()
    crudos = proy.parent / (proy.name + "-CRUDOS")
    tdir = tdir or crudos / "transcripts"
    gdir = RAIZ / "guiones" / proy.name
    guion = next(iter(sorted(gdir.glob("guion-*.md"))), None)
    if not guion and "--transcribir" in sys.argv:
        # 29-09 (FOUNDER R2): el guión SALE de la transcripción → antes había que crear un guión vacío con `## FN` sólo
        # para poder transcribir. Sin guión: transcribe y termina (después se escribe el guión y se corre `--plan`).
        tdir.mkdir(parents=True, exist_ok=True)
        for pieza in args[1:]:
            transcribir(crudos, pieza, tdir, None, modo)
        print(f"\n  transcripts en {tdir} — ahora escribí guiones/{proy.name}/guion-*.md y corré --plan")
        return
    if not guion:
        sys.exit(f"!! no hay guiones/{proy.name}/guion-*.md (para sólo transcribir: --transcribir)")
    rojo = False
    for pieza in args[1:]:
        if "--transcribir" in sys.argv:
            vocab = None
            try:
                from scripts.comun import voz_pedacitos as _VP
                vocab = _VP.vocabulario([o for _, o in leer_guion(guion, pieza)]) or None   # el guión filtra el ruido
            except Exception:  # noqa: BLE001
                pass
            transcribir(crudos, pieza, tdir, vocab, modo)
        ors = leer_guion(guion, pieza)
        ws, T, idx = palabras(tdir / f"{pieza}.json")
        _dj = json.loads((tdir / f"{pieza}.json").read_text(encoding="utf-8"))
        peds_guardados = (_dj.get("pedacitos") or []) if isinstance(_dj, dict) else []
        # 08-10: en el TEXTO se marca qué va y qué no — las palabras de los intentos fallidos (pedacitos que repiten el
        # arranque del siguiente) no entran a la búsqueda: va el ÚLTIMO intento completo.
        _fall = set()
        for _ch in _reintentos(ws, peds_guardados, 0, max(0, len(ws) - 1)):
            for _a, _b in _ch["fallidos"]:
                _fall.update(range(_a, _b + 1))
        if _fall:
            _k = [n for n in range(len(T)) if idx[n] not in _fall]
            T, idx = [T[n] for n in _k], [idx[n] for n in _k]
            print(f"  ({len(_fall)} palabra(s) de intentos fallidos marcadas como NO VAN en el texto)")
        print(f"\n== {pieza}: {len(ors)} oraciones · {len(ws)} palabras en el crudo")
        elegidas = []
        for k, (sec, o) in enumerate(ors):
            cs, aviso = candidatas(norm(o), T, ws, idx), ""
            if not cs:
                cs, aviso = candidatas(norm(o), T, ws, idx, UMBRAL_2), "  ~~ umbral bajo: mirar"
            if not cs:
                print(f"  ROJO [{sec}] sin toma completa: «{o[:70]}»")
                rojo = True
                elegidas.append(None)
                continue
            a, b, r = cs[-1]
            wa, wb = idx[a], idx[b]
            elegidas.append((sec, o, wa, wb, r))
            dicho = " ".join(w["text"] for w in ws[wa:wb + 1])
            print(f"  {ws[wa]['start']:6.1f}-{ws[wb]['end']:6.1f}s  {len(cs)} toma(s) · {r:.2f}  [{sec}] {o[:60]}{aviso}"
                  + (f"\n        dice: {dicho[:110]}" if aviso else ""))
            for ch in _reintentos(ws, peds_guardados, wa, wb):          # 08-10: intentos fallidos DENTRO de la toma elegida
                print(f"        ⚠ INTENTO REPETIDO dentro de la toma: sacar {ch['sacar'][0]:.2f}-{ch['sacar'][1]:.2f} s del crudo "
                      f"(fallidos: " + " | ".join(f"«{t[:40]}»" for _, _, t in ch["intentos"]) + ")")
        if None in elegidas or plan:
            continue
        # tramos: oraciones seguidas en el guión Y en la grabación, misma sección
        tramos = []
        for e in elegidas:
            sec, o, wa, wb, r = e
            # ESTRICTO: la 1ª palabra de esta oración es la siguiente a la última de la anterior. Con tolerancia
            # (≤3 palabras) se colaban arranques en falso adentro del clip («Por eso acá está… Por eso acá está»)
            if tramos and tramos[-1]["sec"] == sec and wa - tramos[-1]["wb"] == 1:
                tramos[-1].update(wb=wb, txt=tramos[-1]["txt"] + " " + o, r=min(tramos[-1]["r"], r))
            else:
                tramos.append({"sec": sec, "wa": wa, "wb": wb, "txt": o, "r": r})
        dst = proy / f"ad{int(re.sub(r'\D', '', pieza))}"      # «adF1» no lo reconoce qa_clips: va «ad1»
        dst.mkdir(exist_ok=True)
        for v in dst.glob("[0-9][0-9].mp4"):
            v.unlink()
        crudo = crudos / f"{pieza}.mp4"
        for n, t in enumerate(tramos, 1):
            # ⛔ 30-09 (R2-GON ad2 «…con gotas.» sin «sublinguales»): `candidatas` tolera que la ÚLTIMA palabra del
            # guión no matchee (Whisper la oye mal: «linguales») y el tramo terminaba en la última que SÍ matcheó → el
            # corte caía justo al empezar la palabra que faltaba. Si la palabra siguiente del crudo se PARECE a la última
            # del guión (≥ 0,6) y va pegada (< 0,4 s), entra en la toma.
            ult = (norm(t["txt"]) or [""])[-1]
            k = t["wb"] + 1
            if k < len(ws) and ult and not set(norm(ws[t["wb"]]["text"])) & {ult}:
                sig = "".join(norm(ws[k]["text"]))
                if sig and SequenceMatcher(None, sig, ult).ratio() >= _umbral_ext(sig, ult) and ws[k]["start"] - ws[t["wb"]]["end"] < 0.4:
                    print(f"  toma {n:02d}: la última palabra del guión «{ult}» no matcheó; entra «{ws[k]['text']}» "
                          f"({ws[k]['start']:.2f} s) — Whisper la oyó distinto")
                    t["wb"] = k
            # ⛔ 30-09 (R2-GON ad3 «…no promete curarte» sin «Mentra» — Whisper: «Mientras»; ad1 «envío gratis» sin
            # «Tenés» — Whisper: «tienes»): lo mismo al INICIO. Si la palabra ANTERIOR del crudo se parece (≥ 0,6) a la
            # 1ª del guión y va pegada, entra — salvo que ya sea la última palabra de la toma anterior de esta pieza.
            pri = (norm(t["txt"]) or [""])[0]
            k = t["wa"] - 1
            usada = any(o is not t and o.get("wb") == k for o in tramos)
            if k >= 0 and pri and not usada and pri not in norm(ws[t["wa"]]["text"]):
                ant = "".join(norm(ws[k]["text"]))
                if ant and SequenceMatcher(None, ant, pri).ratio() >= _umbral_ext(ant, pri) and ws[t["wa"]]["start"] - ws[k]["end"] < 0.4:
                    print(f"  toma {n:02d}: la 1ª palabra del guión «{pri}» no matcheó; entra «{ws[k]['text']}» "
                          f"({ws[k]['start']:.2f} s) — Whisper la oyó distinto")
                    t["wa"] = k
            w0, w1 = ws[t["wa"]], ws[t["wb"]]
            prev_fin = ws[t["wa"] - 1]["end"] if t["wa"] > 0 else 0.0
            next_ini = ws[t["wb"] + 1]["start"] if t["wb"] + 1 < len(ws) else w1["end"] + MARGEN
            ini = max(w0["start"] - MARGEN, (prev_fin + w0["start"]) / 2, 0.0)
            ata = ataque_real(crudo, w0["start"])
            if ata is not None and ata - 0.06 > ini:
                ini = ata - 0.06                     # la cabeza arranca 60 ms antes del ataque REAL, no del de Whisper
            fin = min(w1["end"] + MARGEN, (w1["end"] + next_ini) / 2)
            t.update(ini=round(ini, 3), fin=round(fin, 3), clip=f"{n:02d}.mp4")
            # 08-10: intentos fallidos dentro del clip, en segundos del CLIP (= `removed` del job / quitar_tramo.py)
            t["sacar"] = [[round(c["sacar"][0] - ini, 2), round(c["sacar"][1] - ini, 2)]
                          for c in _reintentos(ws, peds_guardados, t["wa"], t["wb"])]
            if t["sacar"]:
                print(f"  toma {n:02d}: ⚠ sacar (s del clip) {t['sacar']} — intento(s) repetido(s); queda el último")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-i", str(crudo), "-t", f"{fin - ini:.3f}",
                            "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "aac", "-b:a", "192k",
                            str(dst / t["clip"])], check=True)
        cuenta = {}
        for t in tramos:
            cuenta[t["sec"]] = cuenta.get(t["sec"], 0) + 1
        vis = {}
        for t in tramos:
            vis[t["sec"]] = vis.get(t["sec"], 0) + 1
            t["etq"] = t["sec"] if cuenta[t["sec"]] == 1 else f"{t['sec']} {vis[t['sec']]}/{cuenta[t['sec']]}"
        (dst / "_tomas.json").write_text(json.dumps({"pieza": pieza, "crudo": str(crudo), "tramos": [
            {k: t[k] for k in ("clip", "etq", "ini", "fin", "r", "txt", "sacar")} for t in tramos]}, ensure_ascii=False, indent=1),
            encoding="utf-8")
        print(f"  -> {len(tramos)} clips en {dst}")
    if not plan:                       # 08-10: --plan "sólo informa": antes igual regeneraba el .md de bloques
        escribir_md(proy, gdir)
    sys.exit(1 if rojo else 0)


def escribir_md(proy, gdir):
    piezas = sorted(proy.glob("ad*/_tomas.json"), key=lambda p: int(re.sub(r"\D", "", p.parent.name)))
    if not piezas:
        return
    L = [f"# {proy.name} — bloques para EDITAR (generado por tomas_founder.py, NO editar a mano)", "",
         "> Un bloque = un clip de `adN/` = una toma elegida del crudo (la última completa). El texto es el del",
         "> guión APROBADO (`guion-*.md`); lo que cambie ahí se propaga re-corriendo `tomas_founder.py`.", "",
         "# PARTE 1 — LOS GUIONES", "",
         "EXCEPCIÓN DECLARADA: bases · dinámica · gemelos · registro · largo — grabación real del founder (Leandro, 28-09).",
         "TEXTO DEL CLIENTE: habla real de Gonza, verbatim (dosis, «riego», «cura no hay» incluidos).", ""]
    for p in piezas:
        d = json.loads(p.read_text(encoding="utf-8"))
        n = int(re.sub(r"\D", "", d["pieza"]))
        L += [f"## {n} · {d['pieza']} — founder Gonza", "", f"REFERENCIA: {d['pieza']}", ""]
        L += [f"`[{t['etq']}]` {t['txt']}" for t in d["tramos"]] + [""]
    out = gdir / f"{proy.name.lower()}-bloques.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"\nOK -> {out}")


if __name__ == "__main__":
    main()
