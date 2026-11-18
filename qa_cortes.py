# -*- coding: utf-8 -*-
"""¿Está bien cortado cada take? — la ONDA + lo que Whisper dice que quedó detrás.

Es la versión automatizada de lo que uno hace a ojo en CapCut: mirar la forma de onda y cortar
justo después de la última palabra, dejando afuera el ruido raro o la palabra que sobra.

    python qa_cortes.py "<proyecto>" [adN...]

Por cada take responde las cuatro preguntas:
  1. ¿cuál es la última palabra que queda?          (transcript)
  2. ¿qué quedó AFUERA del corte?                    (transcript — el ancla, un ad-lib, un fantasma)
  3. ¿la onda ya bajó cuando cortamos?               (envolvente a 5 ms del CLIP FUENTE)
  4. ¿hay un CHASQUIDO en el aire que quedó adentro? (pico corto y aislado)

⛔ Se mide sobre el CLIP FUENTE, nunca sobre `av_nosubs.mp4`: ese ya tiene la música mezclada y
la cola siempre da energía ([[medir-mal-antes-de-arreglar]]).

⛔ Y un PICO no es VOZ. La primera versión tomaba el máximo de la ventana y marcó «voz plena
pegada al corte» por un chasquido de boca de 5 ms — el corte estaba perfecto. La voz se sostiene:
para contar, la energía tiene que estar alta **3 frames seguidos (15 ms)**. Un pico aislado se
reporta aparte, como CHASQUIDO, que es otro problema y se arregla distinto:
  · corte que muerde  -> el corte está mal, hay que correrlo
  · chasquido adentro -> el corte está bien, pero conviene acortar el aire («tail» por take)
"""
import glob, io, json, re, subprocess, sys
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")

VOZ_PLENA, COLA = -15.0, -25.0      # dB sobre el fondo típico de estos clips
SIL_CORTE = -35.0                   # = SIL_DB de build.py: por arriba, la voz suena EN el corte
SOSTEN = 3                          # frames de 5 ms que la energía debe mantenerse para ser voz
BASURA = re.compile(r"suscr[ií]b|gracias por ver|subt[ií]tul|amara\.org", re.I)


def envolvente(clip):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768
    W = 80
    if len(a) < W * 2:
        return np.array([-99.0])
    e = np.array([np.sqrt((a[i:i + W] ** 2).mean()) for i in range(0, len(a) - W, W)])
    return 20 * np.log10(np.maximum(e, 1e-6))


def juzgar(db, ws, a1):
    """EL juez de un corte (14-11: función única). `db` = envolvente del CLIP FUENTE (`envolvente`),
    `ws` = palabras del transcript, `a1` = punto de corte. Devuelve un dict con `veredicto` ∈
    {muerde, chasquido, seco, ok, sin_aire} + los números. Lo usan `main()` (este gate, dentro de
    `qa_build`) y `build.py` (resumen de COLA CERO): una sola medición, dos lectores."""
    dentro = [w for w in ws if w["end"] <= a1 + 0.02]
    fuera = [w for w in ws if w["start"] >= a1 - 0.02]
    ult = (dentro[-1].get("text") or "").strip() if dentro else "—"
    cola = " ".join((w.get("text") or "").strip() for w in fuera)[:28] or "(nada)"
    if BASURA.search(cola):
        cola += " ←fantasma"
    r = {"ult": ult, "cola": cola, "veredicto": "ok", "sostenido": None, "pico": None,
         "t_pico": None, "db_corte": None}
    i1 = min(int(a1 / 0.005), len(db) - 1)
    # ⛔ el AIRE arranca donde termina la última palabra, no 120 ms antes del corte.
    # Con cola cero (el corte pegado al fin de la palabra) esa ventana fija caía DENTRO
    # de la palabra y reportaba su propio pico como «chasquido» — falso positivo medido
    # en R54b-ad11. Si no hay aire, no hay nada que medir.
    fin_voz = dentro[-1]["end"] if dentro else a1
    # ⛔ PALABRA QUE CRUZA EL CORTE (2026-09-23, R64-c3): Whisper estira la última palabra
    # sobre el silencio final («permanente.» hasta 6,00 con la voz terminada en 5,66), y el
    # motor ya corta en el fin de voz REAL. Medir desde el fin de la palabra ANTERIOR metía
    # la palabra entera en el «aire» → falso MUERDE. Si una palabra cruza el corte, se mide
    # la onda de los 40 ms previos al corte: voz sostenida ahí = muerde de verdad.
    cruza = [w for w in ws if w["start"] < a1 - 0.02 < w["end"]]
    if cruza:
        fin_voz = max(fin_voz, a1 - 0.04)
    i0 = max(0, min(int(fin_voz / 0.005), i1 - SOSTEN))
    if i1 - i0 < SOSTEN:                       # cola cero: sin aire que analizar
        r["veredicto"] = "sin_aire"
        return r
    tramo = db[i0:i1]
    # VOZ = energía sostenida; PICO = un máximo que no se sostiene
    sostenido = max(tramo[k:k + SOSTEN].min() for k in range(len(tramo) - SOSTEN + 1))
    pico = float(tramo.max())
    r["sostenido"], r["pico"] = sostenido, pico
    r["db_corte"] = float(db[max(0, i1 - SOSTEN):i1].max())
    if sostenido > VOZ_PLENA:
        r["veredicto"] = "muerde"
    elif pico > VOZ_PLENA:
        r["veredicto"] = "chasquido"
        r["t_pico"] = (i0 + int(np.argmax(tramo))) * 0.005
    # ⛔ «seco» se mide EN EL CORTE, no en todo el aire (2026-09-23). El aire arranca en el
    # fin de palabra de Whisper, que llega TEMPRANO: la caída natural de la voz cae adentro
    # y `sostenido` la veía aunque el corte ya estuviera en silencio. En R64-c2 marcaba
    # «seco» dos takes cortados a −39 y −42 dB; el único con voz en el corte (−25,6) era
    # otro. Umbral = SIL_DB de build.py (cola al silencio).
    elif r["db_corte"] > SIL_CORTE:
        r["veredicto"] = "seco"
    return r


def palabras(tr):
    return [w for w in json.load(io.open(tr, encoding="utf-8")).get("words", [])
            if (w.get("text") or "").strip()]


def juzgar_take(clip, tr, a1):
    """`juzgar` desde disco: clip fuente + transcript. Para lectores de afuera (`build.py`).
    ⛔ Sin señal NO es «sin aire»: `envolvente` de un clip que no está devuelve [-99] y el juez lo
    leería como corte sin aire (= bueno). Acá se levanta la excepción y el lector decide."""
    if a1 is None:
        raise ValueError("take sin a1 en el timeline")
    db = envolvente(clip)
    if not Path(clip).exists() or len(db) < 2:
        raise FileNotFoundError(f"sin señal medible: {clip}")
    return juzgar(db, palabras(tr), a1)


def resumen_cola_cero(items):
    """14-11 (Ola 1 · ítem 2): COLA CERO deja de ser una SEGUNDA alarma sin medición. `build.py`
    llama esto al cerrar con los takes cuyo corte quedó pegado al fin de la palabra
    (`items` = [(nombre, clip, transcript, a1)]) y se juzgan con `juzgar` — el MISMO juez que corre
    `qa_build`. Sólo el que MUERDE sale con «!!» (el agente lo ve y corrige el corte); el resto es
    DATO, sin ninguna palabra que levante `editar.IMPORTA`: el agente no puede escuchar, y el viejo
    «ESCUCHAR» lo hacía re-correr build/anclar (33 vueltas en 14 piezas, revisión 14-11 B.3).
    Un take que no se pudo medir (sin clip/transcript, falla de ffmpeg) NO se da por bueno: «!!»."""
    malos, datos = [], []
    for nombre, clip, tr, a1 in items:
        try:
            r = juzgar_take(clip, tr, a1)
        except Exception as e:                      # sin medir = no se afloja: queda la alarma
            malos.append(f"     {nombre}: SIN MEDIR ({type(e).__name__}) — correr qa_cortes")
            continue
        if r["veredicto"] == "muerde":
            malos.append(f"     {nombre}: «{r['ult']}» voz sostenida {r['sostenido']:.1f} dB en el corte")
        elif r["veredicto"] == "seco":
            datos.append(f"     {nombre}: voz en el corte {r['db_corte']:.0f} dB, sin mordida (no frena)")
        else:
            datos.append(f"     {nombre}: " + {"ok": "corte en silencio",
                                               "sin_aire": "sin aire que medir (el corte es el fin de la voz)",
                                               "chasquido": "pico aislado en el aire (lo juzga qa_build)"}[r["veredicto"]])
    lin = []
    if malos:
        lin += [f"\n!! {len(malos)} take(s) con COLA CERO que MUERDEN la última palabra (medido con "
                f"qa_cortes): correr el corte o cambiar de take:"] + malos
    if datos:
        lin += [f"\n   cola cero en {len(datos)} take(s), medida con qa_cortes: 0 mordidas (dato, no alarma)"] + datos
    return lin


def main():
    proy = Path(sys.argv[1])
    # ⛔ `cN` además de `adN` (2026-09-22). Con sólo `ad*`, sobre una carpeta `c1` este gate
    # imprimía «0 takes · 0 muerden · 0 limpios» — que PARECE verde y no midió nada. Es el caso
    # de [[gate-que-no-ve-el-caso-que-importa]]. Y `adhN` (2026-09-24, hooks FOUNDER): pasados
    # por argumento se descartaban en silencio y el gate medía otra carpeta.
    ads = [a for a in sys.argv[2:] if re.fullmatch(r"(adh?|c)\d+", a, re.I)] or \
          sorted((p.name for p in proy.iterdir()
                  if p.is_dir() and re.fullmatch(r"(adh?|c)\d+", p.name, re.I)
                  and (p / "edit/timeline.json").exists()),
                 key=lambda s: int(re.search(r"\d+", s).group()))
    if not ads:
        print("!! no encontré ninguna carpeta adN/cN con timeline — el gate NO midió nada")
        return 1
    tot, muerden, chasquidos, secos = 0, [], [], []
    for adn in ads:
        tl = proy / adn / "edit/timeline.json"
        if not tl.exists():
            continue
        d = json.load(io.open(tl, encoding="utf-8"))
        print(f"\n=== {adn} · {len(d['takes'])} takes")
        print(f"  {'take':5}{'última palabra':20}{'quedó AFUERA':30}{'onda antes':>11}  veredicto")
        for t in d["takes"]:
            clip, tr = proy / adn / t["file"], proy / adn / f"edit/transcripts/{t['m']}.json"
            if not (clip.exists() and tr.exists()) or t.get("a1") is None:
                continue
            # el juicio vive en `juzgar` (14-11): build.py lo usa para COLA CERO — un solo juez
            r = juzgar(envolvente(clip), palabras(tr), t["a1"])
            ult, cola, v = r["ult"], r["cola"], r["veredicto"]
            tot += 1
            if v == "sin_aire":
                print(f"  {t['i']:<5}{ult[:18]:20}{cola:30}{'—':>8}     · sin aire (cola cero)")
                secos.append((adn, t["i"]))
                continue
            sostenido = r["sostenido"]
            if v == "muerde":
                muerden.append((adn, t["i"], ult, sostenido)); v = "!! MUERDE la palabra"
            elif v == "chasquido":
                chasquidos.append((adn, t["i"], r["t_pico"], r["pico"]))
                v = f"!! CHASQUIDO a {r['t_pico']:.3f} s ({r['pico']:.0f} dB) — acortar «tail»"
            elif v == "seco":
                secos.append((adn, t["i"]))
                v = f"· seco: la voz suena en el corte ({r['db_corte']:.0f} dB)"
            print(f"  {t['i']:<5}{ult[:18]:20}{cola:30}{sostenido:8.1f} dB  {v}")

    print(f"\n  {tot} takes · {len(muerden)} muerden · {len(chasquidos)} con chasquido adentro · "
          f"{len(secos)} secos · {tot-len(muerden)-len(chasquidos)-len(secos)} limpios")
    for a, i, t_, v in chasquidos:
        print(f"     chasquido: {a} take {i} en {t_:.3f} s ({v:.0f} dB)")
    for a, i, w, v in muerden:
        print(f"     !! muerde: {a} take {i} «{w}» a {v:.1f} dB")
    return 1 if (muerden or chasquidos) else 0


if __name__ == "__main__":
    sys.exit(main())
