# -*- coding: utf-8 -*-
"""Batería de tests del CORTE — el motor (`build.py`) y el instrumento (`qa_cortes.py`).

    python scripts/verificar/test_cortes.py              # sintéticos: motor + instrumento
    python scripts/verificar/test_cortes.py --reales     # además, todo take editado en disco
    python scripts/verificar/test_cortes.py --reales R64 # sólo esa tanda

Sale con código 1 si algo falla. ⛔ SE CORRE DESPUÉS DE TOCAR `build.py` O `qa_cortes.py`,
y antes de editar una tanda si hace días que no corre (Leandro, 2026-09-23: *«haz muchos
testeos de cortes para que tengas control SIEMPRE»*).

⛔ POR QUÉ EXISTE. Todo lo que rompió el corte rompió **en silencio**: el proceso termina, los
gates dan verde y el defecto aparece en el entregable (el «Corten» de R64-c2, la alucinación de
Whisper que pegaba el corte, el ancla por Whisper tarde, los falsos «secos»). Y el instrumento
también miente. Un corte no se da por bueno porque el build termine: se prueba contra casos donde
**la respuesta se conoce de antemano**.

CAPA 1 · EL MOTOR, DE PUNTA A PUNTA. Clips sintéticos (voz simulada: armónicos modulados a 5 Hz,
−12 dBFS, piso de ruido −62 dBFS) donde cada palabra, su caída y su silencio están puestos al
milisegundo, con un transcript «de Whisper» que trae los errores reales de Whisper (fin de palabra
temprano, «Corten», alucinación). Se corre el `build.py` REAL con el job de la casa
(`fin_por_guion` + `tail 0.05`) y se verifica `a1`/`cut0`/`removed` del timeline contra la verdad.
CAPA 2 · EL INSTRUMENTO. Cortes hechos MAL a propósito → `qa_cortes` tiene que marcarlos
(y el corte bien hecho, no).
CAPA 3 · LO ENTREGADO (`--reales`). Todo `timeline.json` en disco: nivel EN el corte y ancla
colada en lo que quedó. Mide el pasado — un rojo acá es un entregable a revisar.
"""
import io
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
BUILD = Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py"
QA = REPO / "qa_cortes.py"
SR = 48000
VOZ_DB, PISO_DB = -12.0, -62.0
SIL_DB = -35.0                 # = build.SIL_DB = qa_cortes.SIL_CORTE
sys.path.insert(0, str(REPO / "scripts"))
from comun.ancla import es_ancla  # noqa: E402  (12-11: UNA regla del ancla; «me lo cortó Mentra» no es ancla)
rng = np.random.default_rng(7)


# ─────────────────────────── síntesis ───────────────────────────
def _voz(n, db=VOZ_DB):
    """`db` opcional (caso 15, 2026-09-27): una palabra puede sonar más BAJITO que el resto —el
    default sigue siendo VOZ_DB, cero cambio para los 14 casos viejos."""
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 150 * t) + .6 * np.sin(2 * np.pi * 300 * t)
         + .4 * np.sin(2 * np.pi * 600 * t) + .3 * np.sin(2 * np.pi * 1200 * t))
    s *= (0.7 + 0.3 * np.sin(2 * np.pi * 5 * t))
    s /= np.sqrt((s ** 2).mean())
    return s * 10 ** (db / 20)


def armar(eventos):
    """eventos: ("s", dur) silencio · ("w", texto, dur, caida, dW_ini, dW_fin) palabra con su
    caída exponencial hasta el piso; dW_* = error de Whisper sobre el borde real ·
    ("r", dur, db) ráfaga · ("click", db). Devuelve (audio, verdad, words_whisper)."""
    partes, verdad, ws, t = [], [], [], 0.0
    for e in eventos:
        k = e[0]
        if k == "s":
            partes.append(np.zeros(int(e[1] * SR))); t += e[1]
        elif k == "w":
            _, txt, d, caida, dwi, dwf, db = (list(e) + [0.0, 0.0, VOZ_DB])[:7]
            n = int(d * SR); v = _voz(n, db)
            ramp = int(0.01 * SR); v[:ramp] *= np.linspace(0, 1, ramp)
            # el final de una palabra real no corta a volumen pleno: baja ~8 dB en 60 ms. Sin
            # esto, TODO corte parecía morder (la 1ª corrida del test lo dio así: el instrumento
            # de prueba mintiendo, no el motor).
            tp = int(0.06 * SR); v[-tp:] *= np.logspace(0, -8 / 20, tp)
            nc = int(caida * SR)
            if nc:
                tau = caida / math.log(10 ** ((db - PISO_DB + 6) / 20))
                # la caída CONTINÚA desde donde terminó la palabra (−8 dB del taper), sin salto
                cola = _voz(nc, db) * 10 ** (-8 / 20) * np.exp(-np.arange(nc) / SR / tau)
                v = np.concatenate([v, cola])
            partes.append(v)
            verdad.append({"text": txt, "on": t, "fin_voz": t + d, "silencio": t + d + caida})
            ws.append({"text": txt, "start": round(t + dwi, 3), "end": round(t + d + dwf, 3)})
            t += d + caida
        elif k == "r":
            partes.append(_voz(int(e[1] * SR)) * 10 ** ((e[2] - VOZ_DB) / 20)); t += e[1]
            verdad.append({"text": "<rafaga>", "on": t - e[1], "fin_voz": t, "silencio": t})
        elif k == "click":
            n = int(0.005 * SR); c = np.zeros(n); c[: n // 2] = 10 ** (e[1] / 20)
            c[n // 2:] = -10 ** (e[1] / 20)
            partes.append(c); verdad.append({"text": "<click>", "on": t, "fin_voz": t + .005,
                                             "silencio": t + .005}); t += .005
    a = np.concatenate(partes)
    a += rng.normal(0, 10 ** (PISO_DB / 20), len(a))
    return a, verdad, ws


def a_mp4(audio, dst):
    wav = dst.with_suffix(".wav")
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
    dur = len(audio) / SR
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                    f"color=c=0x404850:s=720x1280:r=24:d={dur:.3f}", "-i", str(wav),
                    "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(dst)], check=True)
    wav.unlink()


def env5(clip):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    if len(raw) < 320:
        # ruta con «…»/unicode: ffmpeg no la abre en Windows (IMPREVISTOS §7) → temporal ASCII
        tmp = Path(tempfile.gettempdir()) / "_tc_env.mp4"
        shutil.copy2(clip, tmp)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(tmp), "-ac", "1", "-ar", "16000",
                              "-f", "s16le", "-"], capture_output=True).stdout
        tmp.unlink(missing_ok=True)
    a = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768
    W = 80
    e = np.array([np.sqrt((a[i:i + W] ** 2).mean()) for i in range(0, len(a) - W, W)])
    return 20 * np.log10(np.maximum(e, 1e-6))


def nivel_en(e, t):
    if len(e) == 0:
        return float("nan")
    i = min(int(t / 0.005), len(e))
    return float(e[max(0, i - 3):max(1, i)].max())


def W(txt, d, caida=0.06, dwi=0.0, dwf=0.0, db=VOZ_DB):
    """Palabra. Whisper marca el fin donde termina la parte plena: la CAÍDA (`caida`) es justo
    lo que Whisper no ve — ése es su error real, no un corrimiento sobre la voz plena.
    `db` (caso 15): nivel de ESTA palabra, default VOZ_DB — una palabra más floja que el resto."""
    return ("w", txt, d, caida, dwi, dwf, db)


def verdad_de_senal(audio, verdad):
    """El «silencio» de cada palabra se mide sobre la señal generada: el primer punto tras
    `fin_voz` donde la envolvente de 5 ms se sostiene 15 ms bajo SIL_DB. Es la verdad exacta,
    no una suposición sobre la forma de la caída."""
    a = audio[:: SR // 16000]
    W_ = 80
    e = 20 * np.log10(np.maximum(np.array([np.sqrt((a[i:i + W_] ** 2).mean())
                                           for i in range(0, len(a) - W_, W_)]), 1e-6))
    for v in verdad:
        k = int(v["fin_voz"] / 0.005)
        while k < len(e) - 3 and e[k:k + 3].max() >= SIL_DB:
            k += 1
        v["silencio"] = k * 0.005


def S(d):
    return ("s", d)


def fonde(verdad, txt, n=1):
    return [v for v in verdad if v["text"] == txt][n - 1]


# ─────────────────────────── CAPA 1: casos del motor ───────────────────────────
# Cada caso: eventos, guión `g`, extra de Whisper (alucinaciones), y el chequeo.
CASOS = []


def caso(nombre, eventos, g, chequeo, extra_ws=None, take=None):
    CASOS.append(dict(n=nombre, ev=eventos, g=g, chk=chequeo, extra=extra_ws or [], take=take or {}))


def _limpio(r):
    v = fonde(r["ver"], "mundo.")
    return [(r["a1"] >= v["silencio"] - 0.01, f"el corte llega al silencio ({r['a1']:.3f} ≥ {v['silencio']:.3f})"),
            (r["a1"] <= v["silencio"] + 0.12, f"sin aire de más ({r['a1'] - v['silencio']:+.3f} s)"),
            (r["lvl"] < SIL_DB, f"silencio EN el corte ({r['lvl']:.0f} dB)")]
caso("01 LIMPIO", [S(.3), W("hola", .5), W("mundo.", .6, .08), S(1.2)], "hola mundo.", _limpio)


def _cola_larga(r):
    v = fonde(r["ver"], "termina.")
    return [(r["a1"] >= v["silencio"] - 0.02, f"espera la caída de 300 ms ({r['a1']:.3f} vs silencio {v['silencio']:.3f})"),
            (r["lvl"] < SIL_DB, f"silencio EN el corte ({r['lvl']:.0f} dB)")]
caso("02 COLA LARGA (caída 300 ms, Whisper temprano)",
     [S(.3), W("esto", .5), W("termina.", .6, .30, 0, -.05), S(1.0)], "esto termina.", _cola_larga)


def _ancla(r):
    c = fonde(r["ver"], "Corte."); f = fonde(r["ver"], "final.")
    return [(r["a1"] <= c["on"] - 0.05, f"no entra al «Corte» ({r['a1']:.3f} < {c['on']:.3f})"),
            (r["a1"] >= f["fin_voz"], f"no muerde «final.» ({r['a1']:.3f} ≥ {f['fin_voz']:.3f})"),
            (r["lvl"] < SIL_DB, f"silencio EN el corte ({r['lvl']:.0f} dB)")]
caso("03 ANCLA «Corte.» + relleno",
     [S(.3), W("primero", .5), W("final.", .5), S(.30), W("Corte.", .4), S(.15),
      W("relleno", .5), W("dicho.", .5), S(.5)], "primero final.", _ancla)


def _corten(r):
    c = fonde(r["ver"], "Corten.")
    return [(r["a1"] <= c["on"] - 0.05, f"«Corten» afuera ({r['a1']:.3f} < {c['on']:.3f}) — R64-c2"),
            (r["lvl"] < SIL_DB, f"silencio EN el corte ({r['lvl']:.0f} dB)")]
caso("04 ANCLA MAL ESCRITA «Corten.» + relleno que REPITE la cola",
     [S(.3), W("ya", .25), W("lo", .25), W("bajaron.", .5), S(.25), W("Corten.", .4),
      W("ya", .25), W("lo", .25), W("bajaron.", .5), S(.6)], "ya lo bajaron.", _corten)


def _relleno_sin_ancla(r):
    s = fonde(r["ver"], "sangre,"); p = fonde(r["ver"], "poca")
    return [(r["a1"] <= s["on"], f"el ad-lib «sangre» queda afuera ({r['a1']:.3f} ≤ {s['on']:.3f})"),
            (r["a1"] >= p["fin_voz"] - 0.005, f"no muerde «poca» ({r['a1']:.3f} ≥ {p['fin_voz']:.3f})")]
caso("05 SIN ANCLA, ad-lib + relleno repetido (ginkgo R64-c2)",
     [S(.3), W("estaban", .4), W("recibiendo", .5), W("poca", .4, .05), S(.12), W("sangre,", .4),
      S(.3), W("que", .2), W("venían", .4), W("recibiendo", .5, .03), W("poca", .4, .03),
      W("sangre,", .4), S(.6)], "que estaban recibiendo poca.", _relleno_sin_ancla)


def _numeral(r):
    t = fonde(r["ver"], "te"); a = fonde(r["ver"], "activos.")
    return [(r["a1"] <= t["on"], f"el relleno «te lo digo en serio» queda afuera ({r['a1']:.3f} ≤ {t['on']:.3f})"),
            (r["a1"] >= a["fin_voz"] - 0.005, f"no muerde «activos.» ({r['a1']:.3f} ≥ {a['fin_voz']:.3f})")]
caso("17 GUIÓN CON CIFRA «7 activos», Whisper dice «siete» + relleno (R67-c2)",
     [S(.3), W("con", .3), W("siete", .4), W("activos.", .5, .05), S(.3), W("te", .2), W("lo", .2),
      W("digo", .3), W("en", .2), W("serio.", .5), S(.6)], "con 7 activos.", _numeral)


def _aluc(r):
    v = fonde(r["ver"], "real.")
    return [(r["a1"] <= v["silencio"] + 0.12, f"la alucinación no estira el corte ({r['a1'] - v['silencio']:+.3f} s)"),
            (r["a1"] >= v["fin_voz"], "no muerde «real.»")]
caso("06 ALUCINACIÓN de Whisper sobre el silencio",
     [S(.3), W("fin", .5), W("real.", .5), S(2.0)], "fin real.", _aluc,
     extra_ws=[{"text": "¡Suscríbete!", "rel": "real.", "ds": .8, "de": 1.6}])


def _pausa(r):
    o = fonde(r["ver"], "oído,"); q = fonde(r["ver"], "que")
    hueco = (o["silencio"], q["on"])
    quitado = sum(max(0, min(b, hueco[1]) - max(a, hueco[0])) for a, b in r["removed"])
    return [(quitado >= (hueco[1] - hueco[0]) - 0.35, f"saca la pausa interna ({quitado:.2f} de {hueco[1]-hueco[0]:.2f} s)"),
            (all(not (a < q["on"] - 0.02 < b) for a, b in r["removed"]), "no se come el arranque de «que»"),
            (r["lvl"] < SIL_DB, f"silencio EN el corte ({r['lvl']:.0f} dB)")]
caso("07 PAUSA INTERNA de 1,5 s (generación sin relleno)",
     [S(.3), W("en", .3), W("los", .3), W("vasos", .5), W("del", .3), W("oído,", .5), S(1.5),
      W("que", .3), W("estaban", .5), W("poca", .4), W("sangre.", .5), S(.8)],
     "en los vasos del oído, que estaban poca sangre.", _pausa)


def _click(r):
    c = fonde(r["ver"], "<click>")
    return [(r["a1"] <= c["on"], f"el chasquido queda afuera ({r['a1']:.3f} ≤ {c['on']:.3f})"),
            (r["lvl"] < SIL_DB, f"silencio EN el corte ({r['lvl']:.0f} dB)")]
caso("08 CHASQUIDO 120 ms después de la palabra",
     [S(.3), W("uno", .5), W("dos.", .5, .05), S(.12), ("click", -8.0), S(1.0)], "uno dos.", _click)


def _hueco(r):
    c = fonde(r["ver"], "Corten."); b = fonde(r["ver"], "bajaron.")
    return [(r["a1"] <= c["on"], f"nunca adentro del ancla ({r['a1']:.3f} ≤ {c['on']:.3f})"),
            (r["a1"] >= b["fin_voz"] - 0.03, f"no muerde «bajaron.» ({r['a1']:.3f} vs {b['fin_voz']:.3f})")]
caso("09 HUECO DE 40 ms contra el ancla (físico: cola cero)",
     [S(.3), W("ya", .3), W("lo", .3), W("bajaron.", .5, 0.0, 0, 0), S(.04), W("Corten.", .4), S(.6)],
     "ya lo bajaron.", _hueco)


def _leak(r):
    rf = fonde(r["ver"], "<rafaga>"); p = fonde(r["ver"], "palabra")
    return [(r["cut0"] >= rf["fin_voz"], f"la ráfaga previa queda afuera (cut0 {r['cut0']:.3f} ≥ {rf['fin_voz']:.3f})"),
            (r["cut0"] <= p["on"] + 0.005, f"no muerde el ataque de «palabra» (cut0 {r['cut0']:.3f} ≤ {p['on']:.3f})")]
caso("10 LEAK AL INICIO (ráfaga · 300 ms · palabra)",
     [S(.2), ("r", .15, -22.0), S(.30), W("palabra", .5, .06, .02), W("final.", .5), S(.8)],
     "palabra final.", _leak)


def _cola_muda(r):
    v = fonde(r["ver"], "permanente."); c = fonde(r["ver"], "<rafaga>")
    tira = [b for a, b in r["removed"] if a > 0.05 and r["a1"] - b < 0.25]
    return [(not tira, f"sin tira muda al final: ningún recorte termina a <0,25 s del corte ({tira})"),
            (r["a1"] <= v["silencio"] + 0.12, f"el take termina en el fin de voz ({r['a1'] - v['silencio']:+.3f} s)"),
            (r["a1"] < c["on"], f"el ancla queda afuera ({r['a1']:.3f} < {c['on']:.3f})")]
caso("11 COLA MUDA: Whisper estira la última palabra 400 ms (R64-c3 «parkinson»)",
     [S(.3), W("de", .2), W("forma", .4), W("permanente.", .6, .05, 0, .40), S(.45), ("r", .35, -20.0), S(.6)],
     "de forma permanente.", _cola_muda)


def _ancla_no_transcripta(r):
    s = fonde(r["ver"], "selenio."); c = fonde(r["ver"], "<rafaga>")
    return [(r["a1"] <= c["on"], f"el «Cor» NO transcripto queda afuera ({r['a1']:.3f} ≤ {c['on']:.3f}) — R64-c3 take 7"),
            (r["a1"] >= s["fin_voz"] - 0.03, f"no muerde «selenio.» ({r['a1']:.3f} vs {s['fin_voz']:.3f})")]
caso("12 ANCLA PEGADA (40 ms) que Whisper NO transcribió",
     [S(.3), W("y", .2), W("selenio.", .5, .03, 0, .04), S(.04), ("r", .2, -20.0), S(.05),
      ("r", .2, -20.0), S(.6)], "y selenio.", _ancla_no_transcripta)


def _costura_cola(r):
    # LA COSTURA (Leandro, 2026-09-27): la cola larga (1,0 s de silencio) se recorta al hueco
    # «aparte» (185 ms = ~160 de cola + ~25 de cabeza del siguiente), declarado en el take con
    # `"costura": "aparte"`. ⚠ Este caso va DESPUÉS del 12 (ancla pegada, sin cuadros para la
    # cola): su cabeza hereda la «deuda» y NO se chequea acá.
    b = fonde(r["ver"], "dos.")
    cola = r["a1"] + r["aire"] - b["silencio"]          # lo que suena después de la palabra
    return [(r["tipo"] == "aparte", f"el build la clasificó «{r['tipo']}» (declarada aparte)"),
            (cola >= 0.10, f"cola de APARTE, no de seguido ({cola*1000:.0f} ms tras el silencio, aire incluido)"),
            (cola <= 0.22, f"la cola larga se recorta ({cola*1000:.0f} ms tras el silencio)")]
caso("13 COSTURA APARTE: 1 s de cola se recorta al hueco de punto y aparte",
     [S(.3), W("uno", .5), W("dos.", .5, .06), S(1.0)], "uno dos.", _costura_cola, take={"costura": "aparte"})


def _costura_cabeza(r):
    # el take arranca JUSTO antes del ataque audible —una ráfaga suave (−30 dB, la «/s/») pegada a
    # la palabra— sin morderlo (el take anterior, el 13, sí tiene cuadros para su cola).
    s = fonde(r["ver"], "<rafaga>")
    return [(r["cut0"] <= s["on"] - 0.005, f"no muerde el ataque suave (cut0 {r['cut0']:.3f} < {s['on']:.3f})"),
            (r["cut0"] >= s["on"] - 0.045, f"cabeza JUSTA: ≤45 ms antes del ataque ({(s['on'] - r['cut0'])*1000:.0f} ms)")]
caso("14 COSTURA: 450 ms de cabeza con ataque suave («/s/») pegado a la palabra",
     [S(.45), ("r", .08, -30.0), W("sale", .5), W("bien.", .5, .06), S(1.0)], "sale bien.", _costura_cabeza)


def _cabeza_suave_perdida(r):
    # ⛔ CABEZA: la 1ª palabra puede sonar mucho más BAJITO que el resto (R66-c5 SEMILLA, 27-09:
    # la «Y» de «Y cuando todos» quedó AFUERA del take — el VAD de `speech_bounds` mide el pico de
    # TODO el clip y descarta lo que esté a más de 22 dB por debajo; una palabra floja al arranque
    # queda bajo ese piso y el head saltaba directo a la palabra siguiente, más fuerte, mordiendo
    # la real). El fix (`lead` toma el MÁS TEMPRANO entre VAD y Whisper, no siempre el VAD) tiene
    # que rescatarla igual que rescata el ataque suave del caso 14.
    y = fonde(r["ver"], "y")
    return [(r["cut0"] <= y["on"] + 0.005, f"no se come la palabra floja del arranque (cut0 {r['cut0']:.3f} ≤ {y['on']:.3f})"),
            (r["cut0"] >= y["on"] - 0.30, f"no arrastra medio segundo de silencio de más ({r['cut0']:.3f} vs {y['on']:.3f})")]
caso("15 CABEZA: primera palabra FLOJA (−38 dB, 22 dB por debajo del resto) que el VAD del head puede perder",
     [S(.3), W("y", .07, .02, 0, 0, db=-38.0), S(.02), W("cuando", .3), W("todos.", .5, .06), S(.8)],
     "y cuando todos.", _cabeza_suave_perdida)


def _que_flojo(r):
    # R65-c2 (27-09): costura `b05a_producto→b05b_producto`, la voz retoma con «que» — motor y
    # `aire_bloques.py` medían el ataque en dos lugares distintos (135 ms contra el objetivo de
    # 80). «Que» es una palabra corta y sin acento: en el habla real suena bastante más floja que
    # el sustantivo que la sigue. Mismo mecanismo que el caso 15, otra palabra, otro nivel (−30 dB,
    # 15 dB por debajo del resto — más chico que el caso 15 a propósito, para no probar siempre el
    # mismo margen).
    q = fonde(r["ver"], "que")
    return [(r["cut0"] <= q["on"] + 0.005, f"no se come «que» (cut0 {r['cut0']:.3f} ≤ {q['on']:.3f})"),
            (r["cut0"] >= q["on"] - 0.30, f"no arrastra medio segundo de silencio de más ({r['cut0']:.3f} vs {q['on']:.3f})")]
caso("16 CABEZA: «que» retoma FLOJO (−30 dB, 15 dB por debajo) tras la costura — R65-c2",
     [S(.25), W("que", .09, .02, 0, 0, db=-30.0), S(.02), W("necesitaba,", .4), W("dijo.", .5, .06), S(.8)],
     "que necesitaba, dijo.", _que_flojo)


# ─────────────────────────── ejecución ───────────────────────────
def correr_qa(proy, carpeta):
    out = subprocess.run([sys.executable, str(QA), str(proy), carpeta], capture_output=True,
                         text=True, encoding="utf-8", env={**__import__("os").environ, "PYTHONUTF8": "1"}).stdout
    ver = {}
    for ln in out.splitlines():
        m = re.match(r"^\s{2}(\d+)\s.*?(ok|!! MUERDE|!! CHASQUIDO|· seco|· sin aire)", ln)
        if m:
            ver[int(m.group(1))] = m.group(2)
    return ver, out


def capa_motor(tmp):
    print("=== CAPA 1 · EL MOTOR (build.py real sobre clips sintéticos)\n")
    proy = tmp / "proy"; c1 = proy / "c1"; edit = c1 / "edit"; (edit / "transcripts").mkdir(parents=True)
    takes = []
    for k, c in enumerate(CASOS):
        m = f"caso{k:02d}"
        audio, ver, ws = armar(c["ev"])
        verdad_de_senal(audio, ver)
        for x in c["extra"]:
            base = fonde(ver, x["rel"])
            ws.append({"text": x["text"], "start": round(base["fin_voz"] + x["ds"], 3),
                       "end": round(base["fin_voz"] + x["de"], 3)})
        a_mp4(audio, c1 / f"{m}.mp4")
        json.dump({"words": ws}, io.open(edit / "transcripts" / f"{m}.json", "w", encoding="utf-8"),
                  ensure_ascii=False)
        c["ver"] = ver
        takes.append({"m": m, "g": c["g"], "fin_por_guion": True, "tail": 0.05, **c["take"]})
    job = {"type": "aroll", "root": str(c1), "clips_dir": ".", "transitions": False,
           "broll": {}, "inserts": {}, "takes": takes}
    json.dump(job, io.open(edit / "job.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, str(BUILD), str(edit / "job.json")], capture_output=True,
                       text=True, encoding="utf-8", errors="replace",
                       env={**__import__("os").environ, "PYTHONUTF8": "1"})
    tl = edit / "timeline.json"
    if r.returncode or not tl.exists():
        print("!! build.py FALLÓ sobre el proyecto sintético:\n" + (r.stderr or r.stdout)[-2500:])
        return False, proy
    meta = {t["m"]: t for t in json.load(io.open(tl, encoding="utf-8"))["takes"]}
    fallas = 0
    for k, c in enumerate(CASOS):
        m = f"caso{k:02d}"; t = meta[m]
        e = env5(c1 / f"{m}.mp4")
        res = dict(ver=c["ver"], a1=t["a1"], cut0=t.get("cut0", 0.0),
                   removed=[tuple(x) for x in t.get("removed", [])], lvl=nivel_en(e, t["a1"]),
                   # el AIRE que el build sumó al final del take (s): duración de salida − lo limpio
                   aire=t["frames"] / 30.0 - (t["a1"] - sum(b - a for a, b in t.get("removed", []))),
                   tipo=(t.get("costura") or {}).get("tipo"))
        chks = c["chk"](res)
        ok = all(b for b, _ in chks)
        fallas += not ok
        print(f"  {'✓' if ok else '✗'} {c['n']}")
        for b, msg in chks:
            if not b or "--verbose" in sys.argv:
                print(f"       {'ok ' if b else '!! '}{msg}")
    # el instrumento sobre el resultado del motor: ningún MUERDE ni CHASQUIDO en los 10
    ver, out = correr_qa(proy, "c1")
    malos = {i: v for i, v in ver.items() if v in ("!! MUERDE", "!! CHASQUIDO")}
    print(f"  {'✓' if not malos else '✗'} qa_cortes sobre lo que cortó el motor: "
          f"{len(ver)} takes · {len(malos)} muerde/chasquido"
          + (f"  {malos}" if malos else ""))
    fallas += bool(malos) + (len(ver) != len(CASOS))
    if len(ver) != len(CASOS):
        print(f"       !! qa_cortes leyó {len(ver)} de {len(CASOS)} takes — el gate no midió todo")
    return fallas == 0, proy


def capa_instrumento(proy):
    print("\n=== CAPA 2 · EL INSTRUMENTO (cortes MAL hechos a propósito → qa_cortes tiene que verlos)\n")
    src = proy / "c1"; dst = proy / "c2"; (dst / "edit" / "transcripts").mkdir(parents=True)
    V = {c["n"][:2]: c["ver"] for c in CASOS}
    pruebas = [  # (id, caso fuente, a1, veredicto esperado, qué es)
        ("I1", "01", fonde(V["01"], "mundo.")["on"] + .3, "!! MUERDE", "corte a mitad de palabra"),
        ("I2", "08", fonde(V["08"], "<click>")["on"] + .15, "!! CHASQUIDO", "corte después del chasquido"),
        ("I3", "02", fonde(V["02"], "termina.")["fin_voz"] + .06, "· seco", "corte en plena caída de la voz"),
        ("I4", "01", fonde(V["01"], "mundo.")["silencio"] + .04, "ok", "corte limpio en el silencio"),
        ("I5", "02", fonde(V["02"], "termina.")["silencio"] + .04, "ok",
         "caída larga pero corte en silencio (el falso «seco» del 23-09)"),
    ]
    tl = []
    for k, (pid, ncaso, a1, _, _) in enumerate(pruebas):
        # por NOMBRE, no por posición: un caso insertado en el medio corría los índices y la prueba
        # I2 leía el caso 07 en vez del 08 (falso «✗ I2», 27-09)
        idx = next(i for i, c in enumerate(CASOS) if c["n"][:2] == ncaso)
        m = f"caso{idx:02d}"
        shutil.copy2(src / f"{m}.mp4", dst / f"{pid}.mp4")
        shutil.copy2(src / "edit" / "transcripts" / f"{m}.json", dst / "edit" / "transcripts" / f"{pid}.json")
        tl.append({"i": k, "m": pid, "file": f"{pid}.mp4", "a1": round(a1, 3)})
    json.dump({"takes": tl}, io.open(dst / "edit" / "timeline.json", "w", encoding="utf-8"))
    ver, _ = correr_qa(proy, "c2")
    fallas = 0
    for k, (pid, _, a1, esp, que) in enumerate(pruebas):
        got = ver.get(k, "—")
        ok = got == esp
        fallas += not ok
        print(f"  {'✓' if ok else '✗'} {pid} {que}: esperado «{esp}», dio «{got}»")
    return fallas == 0


def capa_reales(filtro):
    print("\n=== CAPA 3 · LO ENTREGADO (todo timeline.json en disco)\n")
    base = REPO.parent
    tls = sorted(p for p in base.glob("*/*/edit/timeline.json")
                 if (not filtro or p.parts[-4].upper().startswith(filtro.upper())))
    if not tls:
        print("  (no hay timelines en disco para medir)"); return True
    tot = seco = malos = 0
    for tl in tls:
        pieza = tl.parent.parent
        try:
            d = json.load(io.open(tl, encoding="utf-8"))
        except Exception:
            continue
        pz_malos = []
        for t in d.get("takes", []):
            clip = pieza / t.get("file", "")
            trp = pieza / "edit" / "transcripts" / f"{Path(t.get('file','')).stem}.json"
            if t.get("a1") is None or not clip.exists():
                continue
            tot += 1
            e = env5(clip); lvl = nivel_en(e, t["a1"])
            ancla = []
            if trp.exists():
                ws = json.load(io.open(trp, encoding="utf-8")).get("words", [])
                c0 = t.get("cut0", 0.0)
                ancla = [w["text"] for k, w in enumerate(ws)
                         if es_ancla(ws, k) and c0 <= w["start"] < t["a1"] - 0.02]
            if ancla or lvl > -15:
                malos += 1
                pz_malos.append(f"take {t['i']}: " + (f"ANCLA adentro {ancla}" if ancla else f"voz plena en el corte ({lvl:.0f} dB)"))
            elif lvl > SIL_DB:
                seco += 1
        rel = f"{pieza.parent.name}/{pieza.name}"
        if pz_malos:
            print(f"  ✗ {rel}: " + " · ".join(pz_malos))
    print(f"\n  {tot} takes medidos · {malos} con ancla o voz plena en el corte · "
          f"{seco} con la voz todavía sonando (>{SIL_DB:.0f} dB) · {tot - malos - seco} en silencio")
    return malos == 0


# ─────────────────────────── CAPA 4: VO sobre b-roll (build_av) ───────────────────────────
BUILD_AV = Path.home() / ".claude" / "skills" / "ugc-broll-ad" / "build_av.py"
AIRE = Path(__file__).resolve().parent / "aire_bloques.py"


def capa_vo(tmp):
    """(2026-09-27, R67-c1) `build_av.py` arma los huecos por CLASE sobre la señal y NUNCA congela.
    VO sintética con pausas conocidas y un Whisper que llega 90 ms tarde (su error real):
      · «Hola,» → «mundo»: coma, 400 ms naturales        → seguido, se recorta a 80
      · «mundo» → «lindo.»: respiración sin puntuación 350 → seguido, se recorta a 80
      · «lindo.» → «Chau,»: punto + cambia la sección     → APARTE, se recorta a 185
      · «Chau,» → «gente.»: coma con 25 ms naturales      → CORTO natural: NO se alarga, se reporta
    Y el FRENO: un tramo que pide más de lo que el clip tiene sale con código 3, sin congelar."""
    print("\n── CAPA 4 · VO sobre b-roll (build_av: huecos por clase + freno de congelado)")
    if not BUILD_AV.exists():
        print(f"   !! no existe {BUILD_AV}"); return False
    proy = tmp / "vo"; pz = proy / "c1"; (pz / "edit" / "transcripts").mkdir(parents=True)
    L = 0.09   # Whisper tarde
    ev = [S(.40), W("Hola,", .45, .05, L, L), S(.35), W("mundo", .45, .05, L, L), S(.30),
          W("lindo.", .55, .06, L, L), S(.55), W("Chau,", .40, .025, L, L), W("gente.", .50, .06, L, L), S(.50)]
    audio, ver, ws = armar(ev)
    wav = pz / "vo.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
    (pz / "edit" / "transcripts" / "vo.json").write_text(json.dumps({"words": ws}), encoding="utf-8")
    md = proy / "guion.md"
    md.write_text("## 1 · test\n\n`[HOOK]` Hola, mundo lindo.\n`[DOLOR]` Chau, gente.\n", encoding="utf-8")
    clip = pz / "clip.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=720x1280:r=30:d=8",
                    "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(clip)], check=True)
    corto = pz / "corto.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=720x1280:r=30:d=0.5",
                    "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(corto)], check=True)
    t_chau = ws[3]["start"]
    sb = {"root": str(pz), "audio": "vo.wav", "fps": 30, "w": 720, "h": 1280,
          "guion": {"md": str(md), "n": 1},
          "beats": [{"t": 0.0, "clip": "clip.mp4", "in": 0.0}, {"t": t_chau, "clip": "clip.mp4", "in": 4.0}]}
    sp = pz / "storyboard.json"; sp.write_text(json.dumps(sb), encoding="utf-8")
    env = {**__import__("os").environ, "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, str(BUILD_AV), str(sp)], capture_output=True, text=True, env=env)
    res = []
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-800:]); res.append((False, f"build_av salió {r.returncode}"))
    else:
        tl = json.loads((pz / "edit" / "timeline.json").read_text(encoding="utf-8"))
        est = {p["de"].rstrip(",."): p for p in tl["pausas"]}
        res.append(("Hola" in est and est["Hola"]["clase"] == "seguido", "«Hola,» → seguido"))
        res.append(("mundo" in est and est["mundo"]["estado"].startswith("recortada"),
                    "la respiración sin puntuación también se recorta"))
        res.append(("lindo" in est and est["lindo"]["clase"] == "aparte", "«lindo.» + cambio de sección → aparte"))
        res.append(("Chau" in est and est["Chau"]["estado"].startswith("CORTO"),
                    "la coma de 25 ms queda CORTO natural (no se inserta silencio)"))
        g = subprocess.run([sys.executable, str(AIRE), str(proy), "c1", "--vo"], capture_output=True,
                           text=True, env=env)
        res.append((g.returncode == 0, f"aire_bloques --vo en verde sobre lo armado (rc {g.returncode})"))
        if g.returncode != 0:
            print(g.stdout[-1500:])
    # el FRENO: el 2º tramo pide ~2 s y el clip da 0,5 → código 3, sin escribir un congelado
    sb["beats"][1] = {"t": t_chau, "clip": "corto.mp4", "in": 0.0}
    sp.write_text(json.dumps(sb), encoding="utf-8")
    r2 = subprocess.run([sys.executable, str(BUILD_AV), str(sp)], capture_output=True, text=True, env=env)
    res.append((r2.returncode == 3 and "NO ALCANZA" in r2.stdout, f"clip corto FRENA el build (rc {r2.returncode})"))
    ok = all(b for b, _ in res)
    for b, m in res:
        print(f"   {'ok ' if b else '!! '} {m}")
    return ok


def main():
    reales = "--reales" in sys.argv
    filtro = next((a for a in sys.argv[1:] if not a.startswith("-")), None)
    tmp = Path(tempfile.mkdtemp(prefix="test_cortes_"))
    try:
        if "--solo-vo" in sys.argv:
            ok = capa_vo(tmp)
            print("OK — capa VO" if ok else "!! FALLA — capa VO")
            return 0 if ok else 1
        ok1, proy = capa_motor(tmp)
        # 16-11 (H77 ad5): ruido de arranque contado como voz + pedazo suelto antes de la 1ª palabra
        _cr = subprocess.run([sys.executable, str(Path(__file__).parent / "test_cabeza_ruido.py")],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(f"\n  {'✓' if _cr.returncode == 0 else '✗'} CABEZA CON RUIDO (test_cabeza_ruido.py, crudo real H77 ad5)")
        ok1 = ok1 and _cr.returncode == 0
        # 16-11 (H77 ad1/ad4): cola por guión con palabra pegada/separada («re acelerada» = «reacelerada»)
        _cg = subprocess.run([sys.executable, str(Path(__file__).parent / "test_cola_guion.py")],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(f"  {'✓' if _cg.returncode == 0 else '✗'} COLA POR GUIÓN (test_cola_guion.py, H77 ad1/ad4)")
        ok1 = ok1 and _cg.returncode == 0
        ok2 = capa_instrumento(proy) if ok1 or (proy / "c1" / "edit" / "timeline.json").exists() else False
        ok2 = capa_vo(tmp) and ok2
        ok3 = capa_reales(filtro) if reales else True
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("\n" + "=" * 60)
    if ok1 and ok2 and ok3:
        print("OK — el corte y su control pasan todas las pruebas.")
        return 0
    print("!! FALLA — ver arriba. No se edita con el corte roto.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
