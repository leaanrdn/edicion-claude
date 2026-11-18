# -*- coding: utf-8 -*-
"""LA COSTURA ENTRE CLIPS, costura por costura, sobre el audio que SUENA.

    python scripts/verificar/aire_bloques.py R66 c1           # gate: sale 1 si algo cae afuera
    python scripts/verificar/aire_bloques.py R66 c1 --segs    # la medición vieja (media de segs/)
    python scripts/verificar/aire_bloques.py R67 c1 --vo      # VO sobre b-roll (build_av): pausa por
        pausa de la voz, fin audible → ataque, clase por el guión (ver «MODO --vo» más abajo).
        El guión y la VO cruda salen del timeline (build_av los escribe); si no: --guion <md> --n <N> --audio <vo>

La regla (Leandro, 2026-09-27, `reglas/EDICION-CORTES-Y-MOTOR.md` «LA COSTURA ENTRE CLIPS»):
  1. en ≥80 % de las costuras el clip siguiente arranca JUSTO antes del ataque de su 1ª palabra;
  2. nunca se muerde la palabra;
  3. el hueco (cola del que sale + cabeza del que entra) es PAREJO: ni pegado ni una pausa.

QUÉ SE MIDE Y DÓNDE
  · Sobre `edit/spine.wav` (la VOZ sola que `build.py` mezcla con la música) en los puntos de
    costura del `timeline.json` (`out1` de cada take). ⛔ No sobre el entregable directamente: la
    música a −32 LUFS nunca baja de −35 dB y todo daría 0 ms ([[hueco-entre-bloques-silencio-real-no-whisper]]).
  · ⛔ Pero SE CONFIRMA que lo medido es lo que suena: se compara la duración del spine con la del
    entregable y, en cada costura, se busca por correlación el desfase entre el spine y el audio del
    entregable. Si alguna costura se corre >10 ms (o el entregable no existe) el instrumento NO
    representa lo que se escucha: sale 2 y no se juzga nada.
  · Envolvente RMS de 5 ms con PASA-ALTOS 300 Hz y umbrales RELATIVOS a la voz de cada lado
    (ver `costura()`). ⛔ Ya NO el −35 dBFS fijo de la casa: el tono de sala de Veo vive en
    −34…−45 y el −35 lo contaba como voz (R66: «cabeza ≤20 ms en 36 de 42» era eso; medidas bien,
    la mayoría eran 130-175 ms = el `head_pad` de 160 ms del motor).

CÓMO SE JUZGA
  · CABEZA justa: ≤ CABEZA_JUSTA (40 ms) entre la costura y el ataque. El motor deja 25 ms de
    guarda (`COSTURA_GUARDA`); 40 absorbe la ventana de 5 ms y el redondeo a cuadro.
  · MORDIDA sospechada: la primera ventana del take que entra (o la última del que sale) ya está
    sobre el umbral — la palabra arranca (o sigue) justo en el corte. Se confirma con `qa_cortes`.
  · HUECO: DOS objetivos según la costura (Leandro, 27-09: *«cuando hablamos de oraciones dignas
    de punto y aparte, un hueco como el del anteúltimo y último clip de r66 c1. si es digno de
    coma o punto y seguido debe ser como entre 0:13 y 0:14»*). Medidos con ESTE instrumento sobre
    la voz sola de esa versión (R66-c1 del 05:20, spine re-armado y verificado contra el
    entregable), confirmados a −35 dBFS fijo y por espectro: SEGUIDO 80 ms, APARTE 185 ms.
    Tolerancia ±30 ms (resolución 5 ms + redondeo a cuadro del aire, 33 ms). La clase sale del
    guión con la MISMA regla que `build.py::tipo_costura` (reimplementada acá, a propósito: el gate
    no importa el motor) — `seccion`/`costura`/`g` del job.
    ⚠ La banda única 100-180 (y el «<100 suena pegado» del 11-09) quedó SUPERADA por esta regla.

⚠ HISTORIA DEL INSTRUMENTO (2026-09-27, R66): la versión anterior medía `segs/a_NN.wav` y daba
UN promedio (cabeza media + cola media). Las dos cosas escondían el problema: el promedio de c1
decía ~100 ms mientras las costuras iban de 10 a 240, y sumaba la cabeza del 1er take y la cola
del último, que no son costuras. `segs/` sí incluye el aire insertado (el `apad`); el aire que
«falta» (colas <120 con `aire` 0,12) es REAL: `build.py` lo recorta a los cuadros que hay hasta
`vlim` (cambio de plano / ancla / fin del clip), y en clips de 8 s la voz llega casi al final.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from _ruta import edit, entregable  # noqa: E402
if str(Path(__file__).resolve().parents[1] / "comun") not in sys.path:
    sys.path.append(str(Path(__file__).resolve().parents[1] / "comun"))   # al final: no tapa a nadie
try:
    import costura as COS  # noqa: E402  16-11: el hueco por pieza (réplica de una ref PAUSADA) — UNA función, ver costura.py
except ImportError:
    COS = None

sys.stdout.reconfigure(encoding="utf-8")

PASA_ALTOS = 300       # Hz: el tono de sala de Veo es GRAVE (<300 Hz); la /s/ y la voz pasan
SALTO_DB = 20.0        # voz segura: ≥ voz(p95) − 20 dB, sostenida 10 ms
BORDE_DB = 31.0        # borde de la palabra: hasta voz(p95) − 31 dB (≈ −44 dBFS con voz a −13)
HOP = 0.005            # envolvente de 5 ms
CABEZA_JUSTA = 0.040   # «justo antes» del ataque
PCT_JUSTAS = 0.80      # la regla: ≥80 % de las cabezas justas
OBJETIVO = {"seguido": 0.080, "aparte": 0.185}   # = build.COSTURA_HUECO = comun/costura.OBJETIVO (ver docstring)
TOLERANCIA = 0.030
if COS is not None:
    OBJETIVO, TOLERANCIA = dict(COS.OBJETIVO), COS.TOLERANCIA
AIRE_DB = -80.0        # «aire insertado»: el silencio digital sale del loudnorm/resample a −100…−180, no a cero exacto
COLGADO_MAX = 0.070   # cola que NO es aire: guarda 30 ms + redondeo a cuadro ≤17 + 5 de ventana
BANDAS = {k: (v - TOLERANCIA, v + TOLERANCIA) for k, v in OBJETIVO.items()}


def objetivo_pieza(E_dir):
    """(OBJETIVO, BANDAS) de ESTA pieza (16-11, Leandro): la réplica de una ref PAUSADA mide el aparte contra la pausa
    de su ref (`comun/costura.py`, el mismo valor que usó `build.py`/`build_av.py`); cualquier otra, la regla 27-09."""
    if COS is None:
        return OBJETIVO, BANDAS
    job = None
    try:
        job = json.loads((Path(E_dir) / "job.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    pr = COS.pausas_ref(E_dir, job)
    if pr:
        print("   " + COS.linea(pr))
    return COS.objetivo(E_dir, job), COS.bandas(E_dir, job)


def tipo_costura(takes, i):
    """La MISMA regla que build.py::tipo_costura, escrita aparte (el gate no importa el motor)."""
    t, n = takes[i], takes[i + 1]
    if t.get("costura") in ("aparte", "seguido"):
        return t["costura"]
    g = (t.get("g") or "").rstrip().rstrip("»\"'”’)")
    if not g or g[-1] not in ".?!…":
        return "seguido"
    sec = lambda s: [p.strip().split()[0] for p in (s or "").upper().split("+") if p.strip()]
    a, b = sec(t.get("seccion")), sec(n.get("seccion"))
    if not a or not b:
        return "seguido"
    return "aparte" if a[-1] != b[0] else "seguido"
BUSCA = 0.60           # hasta dónde se busca voz a cada lado de la costura
DESFASE_MAX = 0.010    # spine vs entregable: más que esto = el instrumento no mide lo que suena
SR = 48000


def audio(p, sr=SR, hp=None):
    af = ["-af", f"highpass=f={hp},highpass=f={hp}"] if hp else []
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), *af, "-ac", "1", "-ar", str(sr),
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)


def envolvente(x, sr=SR):
    h = int(HOP * sr)
    n = len(x) // h
    if not n:
        return np.array([])
    x = x[:n * h].reshape(n, h)
    return 20 * np.log10(np.maximum(np.sqrt((x.astype(np.float64) ** 2).mean(axis=1)), 1e-9))


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)


FLOJO_SOBRE_PISO = 12.0   # arranque FLOJO de la voz: ≥ sala + 12 dB (la sala de Veo vive a ≤ +8 del piso, H77 ad4)
FLOJO_POZO_DB = 10.0      # pozo entre un sonido previo y la voz (H75 ad3 2→3: 22 dB; la /t/ de H77 ad2: 5 dB)
ANILLO_DB = -70.0         # techo del «anillo» del filtro sobre el aire: lo de abajo no es sala (H77 ad5 2→3: −80/−73)


def umbrales_voz(w, piso, aire=AIRE_DB):
    """(salto, borde) en dB para el tramo w: LA fórmula de la voz, UNA vez (18-11, HERRAMIENTA «sin rojo»).
    salto = voz(p95) − SALTO_DB; borde = voz − BORDE_DB, nunca debajo de min(sala + 6, salto − 3).
    LOS QUE LA LEEN: `costura()` (cola y cabeza del gate) · `~/.claude/skills/edicion-aroll/build.py` `_umbrales`
    (ataque_voz / fin_voz_audible, `aire=-150`: su envolvente 16 kHz) y `_cola_render` · vía `costura`:
    `medir_pausa` (main_vo, build_av, `_ataque_gate`), `scripts/componer/cortar_entregable.py`."""
    w = w[w > aire]     # el aire (cero digital con el «ring» del filtro, −70…−180) no es sala
    if not len(w):
        return -33.0, -44.0
    v = float(np.percentile(w, 95))
    return v - SALTO_DB, max(v - BORDE_DB, min(piso + 6.0, v - SALTO_DB - 3.0))


def ataque_desde_corte(E, piso, corte):
    """El ataque (s) que el gate VA A MEDIR si el take arranca en `corte` (s): la cabeza de `costura(flojo=True)`.
    Lo pregunta `build.py` (`_ataque_de_la_costura`) antes de cortar: así corta donde mide el gate (18-11)."""
    return corte + costura(E, corte, (piso, piso), flojo=True)[1]


def arranque_sobre_sala(E, piso, t0, t1):
    """Arranque (s) del 1.er sonido ≥ sala + FLOJO_SOBRE_PISO sostenido 10 ms en [t0, t1), caminado hacia atrás hasta
    sala + 6; None si no hay. Separa una palabra FLOJA real separada de la voz por un pozo (test_cortes 15/16: «y»/«que»
    13-17 dB sobre la sala tras el pasa-altos) del tono de sala de Veo (≤ +8: H77 ad4 6, donde el `ataque_voz` angosto
    caía en 0,065). Lo usa `build.py` `_ataque_de_la_costura` (18-11)."""
    u = piso + FLOJO_SOBRE_PISO
    i0, i1 = max(1, int(t0 / HOP)), min(len(E), int(t1 / HOP))
    for i in range(i0 + 1, i1):
        if E[i] >= u and E[i - 1] >= u:
            j = i - 1
            while j > i0 and E[j - 1] >= piso + 6.0:
                j -= 1
            return j * HOP
    return None


def costura(E, s, pisos=None, flojo=False):
    """(cola, cabeza, mordida_cola, mordida_cabeza, borde_dB) en segundos, alrededor de s.
    `flojo` (18-11): la cabeza cuenta el arranque FLOJO pegado a la voz (≥ sala + FLOJO_SOBRE_PISO, sin pozo) — la
    costura a-roll de `main` y el motor (`ataque_desde_corte`); las pausas de VO (`medir_pausa`) siguen como antes.

    ⛔ NO con −35 fijo (2026-09-27, R66): el tono de sala de los clips de Veo anda en −34…−45 dBFS,
    justo sobre el umbral, y el −35 lo contaba como voz — R66-c1 costura 0→1 daba «cabeza 10 ms»
    con el ataque real 150 ms después (el análisis espectral lo confirmó: 100 ms de zumbido grave
    y recién ahí la /s/ de «Soy»). Ahora: la envolvente sale de la voz con PASA-ALTOS 300 Hz (el
    tono de sala es grave; la /s/ y los formantes pasan), y los umbrales van RELATIVOS A LA VOZ
    de cada lado (percentil 95 de 2 s del clip que sale / del que entra): la voz es un SALTO,
    2 ventanas seguidas (10 ms) ≥ voz − SALTO_DB, y desde ahí se camina hacia el silencio mientras
    la envolvente siga ≥ voz − BORDE_DB (el ataque suave de una /s/, la sílaba final baja, entran).
    Medido en R66 (pasa-altos, voz p95 ≈ −13): tono de sala −40…−55, sílaba final baja −30…−39.
    Validado contra el VAD armónico del motor (`speech_bounds`) en 30 cabezas de R66: coinciden
    ±25 ms en 26; las 4 que no, arrancan con un murmullo grave que el VAD cuenta como voz.
    ⚠ Probado y descartado el mismo día (el resultado se MOVÍA con el umbral = instrumento malo):
    (a) núcleo absoluto −30 sin pasa-altos: la sílaba final baja («resignar-SE») quedaba afuera →
    cola 255 ms donde había 0; (b) piso común a los dos lados: tomaba el tono de sala del clip que
    entra como voz → cabeza 5 ms donde había 155; (c) piso = percentil del tramo: en una cola de
    cero digital (`apad`) casi no hay tono de sala para medirlo y el «piso» salía de la voz →
    cola 360 ms donde había ~125.
    ⚠ Y el borde nunca baja del tono de sala + 6 dB (`pisos`: percentil 2 de TODO el take, sin
    el cero del `apad`): con voz baja (−19,6) el voz−31 caía en −50,6, DEBAJO del tono de sala
    (−44…−50), y la «caída» no terminaba nunca (R66-c6 take 2: 180 ms de sala contados como voz).
    """
    k = int(round(s / HOP))
    n = int(BUSCA / HOP)
    pc, ph = pisos if pisos else (-90.0, -90.0)

    umbrales = umbrales_voz

    # cola: hacia atrás hasta el último salto sostenido, y de ahí hacia adelante por la caída.
    # Voz y piso sobre el TAKE ENTERO que sale (E[:k] es ese take, alineado a su arranque): con una
    # ventana de 2 s, correrla lo que dura el aire movía el borde 0,3 dB y una meseta de −42 dB
    # caía de un lado o del otro (R66-c5 take 1: 35 vs 95 ms). Mismo criterio que el motor.
    sc, bc = umbrales(E[:k], pc)
    i = k - 1
    while i >= max(1, k - n) and not (E[i] >= sc and E[i - 1] >= sc):
        i -= 1
    cola_ini = i + 1
    # la caída termina con 10 ms SOSTENIDOS bajo el borde: un solo pozo de 5 ms en una meseta
    # de −42 dB daba vuelta la decisión por 0,3 dB (lectura s16 vs f32) — R66-c2 take 1: 125 vs 150
    while cola_ini < k and not (E[cola_ini] < bc and (cola_ini + 1 >= k or E[cola_ini + 1] < bc)):
        cola_ini += 1
    cola = (k - cola_ini) * HOP
    # cabeza: hacia adelante hasta el primer salto sostenido, y de ahí hacia atrás por el ataque
    sh, bh = umbrales(E[k:k + 400], ph)
    ata = k
    while ata < min(len(E) - 1, k + n) and not (E[ata] >= sh and E[ata + 1] >= sh):
        ata += 1
    while ata > k and E[ata - 1] >= bh:
        ata -= 1
    if flojo:
        # 18-11 (H77 ad2 7→8, «Tiene»): el arranque FLOJO pegado a la voz (la /t/: −45…−51 dB, 15-20 dB sobre la sala,
        # SIN pozo hasta la vocal) es voz: se sigue caminando mientras quede ≥ sala + FLOJO_SOBRE_PISO. Una respiración
        # o un ruido SEPARADO de la voz por un pozo (H72 ad4 1→2, H73 ad1 2→3: −35 dB, 35-50 ms a −50) sigue siendo cabeza.
        # El pozo también cuenta SOBRE la sala+12 (H75 ad3 2→3: ruido a −29, pozo a −51 con sala −66, voz a −28): si
        # hacia atrás la envolvente vuelve a SUBIR > FLOJO_POZO_DB sobre el mínimo, lo de antes es otro sonido → se
        # queda en el pozo. La /t/ (sube 5 dB tras su oclusión) entra. La mordida sigue con el ataque ESTRICTO.
        ata_estricto, m = ata, ata
        # La sala se mide TAMBIÉN en la propia cabeza (2.º valor más bajo, sin el aire): el p2 del take USADO sale alto
        # cuando el take casi no trae sala (H77 ad2 7→8 en el spine: p2 −51,6 vs sala real −62 en la cabeza → la /t/
        # quedaba bajo sala+12). Así el motor (clip crudo, `ataque_desde_corte`) y el gate (spine) miden lo mismo.
        # Sin el aire NI su anillo (−70…−180, `umbrales_voz`): en H77 ad5 2→3 la rampa −80/−73 del aire pasaba por sala
        # y 50 ms de ruido a −32…−40 (sala del take −41) contaban como voz.
        w = E[k:ata_estricto]
        w = np.sort(w[w > ANILLO_DB])
        sala = min(ph, float(w[1])) if len(w) >= 3 else ph
        while ata > k and E[ata - 1] >= sala + FLOJO_SOBRE_PISO:
            ata -= 1
            if E[ata] < E[m]:
                m = ata
            elif E[ata] > E[m] + FLOJO_POZO_DB:
                ata = m if m == ata_estricto else m + 1
                break
        cabeza = (ata - k) * HOP
        return cola, cabeza, cola_ini >= k, ata_estricto <= k, (bc, bh)
    cabeza = (ata - k) * HOP
    return cola, cabeza, cola_ini >= k, ata <= k, (bc, bh)


def piso_take(E, t0, t1):
    """Tono de sala de UN take: percentil 2 de su envolvente sin el cero digital del `apad`."""
    w = E[int(t0 / HOP):int(t1 / HOP)]
    w = w[w > AIRE_DB]
    return float(np.percentile(w, 2)) if len(w) else -90.0


def desfase(spine, ent, s, sr=16000, ven=0.40, lag=0.08):
    """Desfase (s) del spine contra el audio del entregable alrededor de la costura s."""
    a0, a1 = int((s - ven) * sr), int((s + ven) * sr)
    L = int(lag * sr)
    if a0 - L < 0 or a1 + L > min(len(spine), len(ent)):
        return 0.0, 1.0
    ref = spine[a0:a1].astype(np.float64)
    ref = ref - ref.mean()
    best, bl = -2.0, 0
    for d in range(-L, L + 1, 8):     # paso de 0,5 ms
        seg = ent[a0 + d:a1 + d].astype(np.float64)
        seg = seg - seg.mean()
        c = float(np.dot(ref, seg) / (np.linalg.norm(ref) * np.linalg.norm(seg) + 1e-12))
        if c > best:
            best, bl = c, d
    return bl / sr, best


def medir_segs(E_dir):
    """La medición VIEJA (sólo informativa): media de cabeza y cola por segmento."""
    ws = sorted((E_dir / "segs").glob("a_*.wav"))
    cab, col = [], []
    for p in ws:
        e = envolvente(audio(p))
        if not len(e):
            continue
        voz = np.where(e > float(e.max()) - 35.0)[0]
        if len(voz):
            cab.append(voz[0] * HOP)
            col.append((len(e) - 1 - voz[-1]) * HOP)
    print(f"segs/: {len(ws)} · cabeza media {np.mean(cab)*1000:.0f} ms · cola media "
          f"{np.mean(col)*1000:.0f} ms  (⚠ promedio: NO es el gate)")


# ═══════════════════════════════════════════════════════════════════════ MODO --vo
# VO SOBRE B-ROLL (`build_av.py`, /ugc-broll-ad): no hay clips con voz, hay UNA lectura corrida y
# las «costuras» son las PAUSAS entre palabras. Misma regla (Leandro 27-09): aparte 185 ± 30 ms ·
# seguido/coma 80 ± 30 ms, del FIN AUDIBLE al ATAQUE, medido sobre la SEÑAL (Whisper sólo UBICA
# qué pausa es: llega ~83-100 ms tarde). La clase sale del GUIÓN (`## N ·`, una línea `[SECCIÓN]`
# por bloque): termina en . ? ! y la sección del arco cambia → aparte; coma/punto y seguido → seguido.
# Una pausa sin puntuación (respiración) también es silencio → se recorta a «seguido».
# «Los silencios se recortan siempre»: una pausa natural más CORTA que su objetivo no se alarga
# (no se inserta silencio) → queda «CORTO natural», reportada, no es rojo. Rojo = LARGO (el silencio
# no se recortó) o PEGADO (el motor recortó por debajo de lo que la VO traía).
# ⚠ `build_av.py` IMPORTA de acá `clasificar_vo` y `medir_pausa`: motor y gate clasifican y miden
# igual por construcción; lo que el gate agrega es medirlo sobre la VOZ QUE QUEDÓ (voice_trimmed,
# ya con loudnorm) y confirmar por correlación que es lo que suena en el entregable.
PUNT_FUERTE = ".?!…"
PUNT_DEBIL = ",;:—–"
PAUSA_SIN_PUNT = 0.060   # una pausa sin puntuación se cuenta desde acá (natural, sobre la señal)


def _norm(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return "".join(c for c in s if c.isalnum())


def guion_vo(md, n):
    """Tokens de la pieza `n` del .md: [(norm, puntuación final, índice de bloque, sección)]."""
    import re
    txt = Path(md).read_text(encoding="utf-8")
    m = re.search(rf"^## {n} ·.*?$(.*?)(?=^## |\Z)", txt, re.M | re.S)
    if not m:
        raise SystemExit(f"!! no encuentro «## {n} ·» en {md}")
    toks = []
    bi = -1
    for ln in m.group(1).splitlines():
        mm = re.match(r"^\s*`?\[([^\]]+)\]`?\s*(.+)$", ln.strip())
        if not mm:
            continue
        bi += 1
        sec, texto = mm.group(1).strip(), mm.group(2)
        texto = re.sub(r"([—–])", r" \1 ", texto)
        for raw in texto.split():
            nn = _norm(raw)
            if not nn:            # «—» suelto: es puntuación del token anterior
                if toks:
                    toks[-1][1] += raw
                continue
            p = ""
            j = len(raw)
            while j and not raw[j - 1].isalnum():
                j -= 1
            p = raw[j:]
            toks.append([nn, p, bi, sec])
    return toks


def _clase_de(p_prev, sec_a, sec_b, bloque_cambia):
    if any(c in p_prev for c in PUNT_FUERTE):
        if bloque_cambia:
            sec = lambda s: [x.strip().split()[0] for x in (s or "").upper().split("+") if x.strip()]
            a, b = sec(sec_a), sec(sec_b)
            if a and b and a[-1] != b[0]:
                return "aparte"
        return "seguido"
    if any(c in p_prev for c in PUNT_DEBIL):
        return "seguido"
    return None           # sin puntuación: sólo cuenta si hay pausa


def clasificar_vo(words, toks):
    """Para cada frontera palabra i → i+1 (palabras de Whisper): (clase|None, puntuación, origen).
    Alinea Whisper con el guión por texto normalizado; la puntuación y la sección salen del GUIÓN.
    Palabra que no alinea (Whisper oyó otra cosa: «chinko») → la puntuación de Whisper."""
    import difflib
    wn = [_norm(w["text"]) for w in words]
    gn = [t[0] for t in toks]
    sm = difflib.SequenceMatcher(None, wn, gn, autojunk=False)
    mp = {}
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            mp[a + k] = b + k
    out = []
    for i in range(len(words) - 1):
        j = mp.get(i)
        if j is not None and j + 1 < len(toks):
            t, u = toks[j], toks[j + 1]
            out.append((_clase_de(t[1], t[3], u[3], t[2] != u[2]), t[1], "guión"))
        else:
            txt = words[i]["text"]
            k = len(txt)
            while k and not txt[k - 1].isalnum():
                k -= 1
            out.append((_clase_de(txt[k:], None, None, False), txt[k:], "whisper"))
    return out


def medir_pausa(E, piso, fin_w, ini_w, lo, hi):
    """(fin audible, ataque) en s, sobre la envolvente E (pasa-altos, 5 ms) de UNA voz corrida.
    Whisper sólo UBICA: se busca el punto más silencioso entre fin_w−0,12 e ini_w+0,12 (acotado a
    [lo, hi], la mitad de cada palabra vecina) y desde ahí `costura()` camina a la voz de cada lado."""
    a, b = max(lo, fin_w - 0.12), min(hi, ini_w + 0.12)
    i0, i1 = int(a / HOP), max(int(a / HOP) + 1, int(b / HOP) + 1)
    seg = E[i0:i1]
    if len(seg) >= 4:
        seg = np.convolve(seg, np.ones(4) / 4, mode="same")
    k = i0 + int(np.argmin(seg))
    cola, cab, _, _, _ = costura(E, k * HOP, (piso, piso))
    return k * HOP - cola, k * HOP + cab


def medir_frontera(words, i, E, piso, ks="start", ke="end"):
    """(fin, ataque) de la frontera palabra i → i+1, se haya contado o no como pausa."""
    w0, w1 = words[i], words[i + 1]
    return medir_pausa(E, piso, w0[ke], w1[ks], (w0[ks] + w0[ke]) / 2, (w1[ks] + w1[ke]) / 2)


def env_hp(p):
    x = audio(p, hp=PASA_ALTOS)
    E = envolvente(x)
    w = E[E > AIRE_DB]
    return E, (float(np.percentile(w, 2)) if len(w) else -90.0)


def pausas_vo(words, clases, E, piso, key_s="start", key_e="end"):
    """[(i, clase, fin, ataque)] de cada frontera con puntuación o con pausa real sobre la señal."""
    res = []
    for i, (cl, p, org) in enumerate(clases):
        w0, w1 = words[i], words[i + 1]
        lo = (w0[key_s] + w0[key_e]) / 2
        hi = (w1[key_s] + w1[key_e]) / 2
        fin, ata = medir_pausa(E, piso, w0[key_e], w1[key_s], lo, hi)
        gap = max(0.0, ata - fin)
        punt = cl is not None
        if cl is None:
            if gap < PAUSA_SIN_PUNT:
                continue
            cl = "seguido"
        # Whisper llega ~90 ms tarde: dónde «debería» estar la pausa según su frontera
        esper = (w0[key_e] + w1[key_s]) / 2 - 0.09
        res.append([i, cl, fin, ata, p, org, punt, abs((fin + ata) / 2 - esper)])
    # ⚠ Dos fronteras vecinas pueden caer en la MISMA pausa de la señal (palabras cortas: «y ya
    # está.» — R67-c1): se queda UNA, la de puntuación del guión y, si empatan, la más cercana a
    # donde Whisper la ubica (corrido 90 ms). Contarla dos veces la recortaba dos veces.
    # «La misma pausa» = los tramos [fin, ataque] se SOLAPAN (no «fin a <12 ms»: «y hoy 2x1» dio
    # fin 41,27 y 41,30 para la misma pausa y se recortó dos veces).
    out = []
    for r in res:
        if out and r[2] < out[-1][3] - 0.005 and r[3] > out[-1][2] + 0.005:
            q = out[-1]
            if (r[6], -r[7]) > (q[6], -q[7]):
                out[-1] = r
            continue
        out.append(r)
    return [tuple(r[:6]) for r in out]


def main_vo(tanda, pieza):
    E_dir = edit(tanda, pieza)
    OBJETIVO, BANDAS = objetivo_pieza(E_dir)
    tlp, vp = E_dir / "timeline.json", E_dir / "voice_trimmed.wav"
    for p in (tlp, vp):
        if not p.exists():
            sys.exit(f"!! no existe {p} — ¿corriste build_av.py?")
    tl = json.loads(tlp.read_text(encoding="utf-8"))
    args = sys.argv
    val = lambda f: args[args.index(f) + 1] if f in args else None
    g = tl.get("guion") or {}
    md, n = val("--guion") or g.get("md"), val("--n") or g.get("n")
    raw = val("--audio") or tl.get("audio")
    if not raw:
        c = [p for p in E_dir.parent.iterdir() if p.suffix.lower() in (".mp3", ".wav", ".m4a")]
        raw = str(c[0]) if len(c) == 1 else None
    if not (md and n and raw):
        sys.exit("!! --vo necesita el guión (--guion <md> --n <N>, o `guion` en el timeline) y la VO cruda "
                 "(--audio, o `audio` en el timeline)")
    words = tl["words"]
    toks = guion_vo(md, n)
    clases = clasificar_vo(words, toks)

    # ── 1. ¿lo medido es lo que suena? (voz sola vs entregable, por correlación) ──
    ent = entregable(tanda, pieza)
    if not ent.exists() or ent.stat().st_mtime < vp.stat().st_mtime:
        ent = E_dir / "av_nosubs.mp4"
        print("(entregable ausente o más viejo que el build: se confirma contra av_nosubs.mp4)")
    Ef, pf = env_hp(vp)
    Er, pr = env_hp(Path(raw))
    # ⚠ Qué fronteras se juzgan: las con puntuación + las que en la VO CRUDA tenían pausa (≥60 ms).
    # No las que tienen pausa en la final: una respiración recortada de más quedaría invisible.
    nat = {i: (f, a) for i, _, f, a, _, _ in pausas_vo(words, clases, Er, pr, "os", "oe")}
    fin_d = {r[0]: r for r in pausas_vo(words, clases, Ef, pf, "s", "e")}
    fin_rows = []
    for i in sorted(set(nat) | set(fin_d)):
        if i in fin_d:
            fin_rows.append(fin_d[i])
        else:
            f, a = medir_frontera(words, i, Ef, pf, "s", "e")
            fin_rows.append((i, clases[i][0] or "seguido", f, a, clases[i][1], clases[i][2]))
    x16, e16 = audio(vp, 16000), audio(ent, 16000)
    lags = [desfase(x16, e16, (f + a) / 2) for _, _, f, a, _, _ in fin_rows] or [(0.0, 1.0)]
    med = float(np.median([l for l, _ in lags]))
    peor = max(abs(l - med) for l, _ in lags)
    d_v, d_e = dur(vp), dur(ent)
    print(f"instrumento: voz {d_v:.3f} s · {ent.name} {d_e:.3f} s · corrimiento {med*1000:.1f} ms · "
          f"desvío máx {peor*1000:.1f} ms · correlación mín {min(c for _, c in lags):.2f}")
    if abs(d_v - d_e) > 0.08 or peor > DESFASE_MAX / 2 or abs(med) > 0.030:
        print("!! INSTRUMENTO: la voz medida NO mapea al entregable. No se juzga.")
        return 2

    # ── 2. pausa por pausa: final vs natural (la misma frontera sobre la VO cruda) ──
    print(f"\n{len(fin_rows)} pausas · pasa-altos {PASA_ALTOS} Hz · 5 ms · "
          + " · ".join(f"{k} {a*1000:.0f}-{b*1000:.0f} ms" for k, (a, b) in BANDAS.items()) + "\n")
    print("  t(s)   frontera                       clase    natural  HUECO  obj.   dif.  estado")
    rojo, cortos = [], []
    # Silencios DEJADOS a propósito porque la VO recortada quedaba corta (build_av, Leandro 03-10): su banda
    # es la del hueco que el motor decidió (±TOLERANCIA), no la de la clase — y se verifica igual.
    dejadas = {int(k): float(v) for k, v in (tl.get("devueltas") or {}).items()}
    # Cola/cabeza de VOZ baja que build_av NO recortó (04-10, R68-ad3/ad4: −35…−46 dB que este instrumento, con
    # umbral relativo y pasa-altos, cuenta como silencio; `voz_recortada.py` la cuenta como voz). Gana la VOZ:
    # el hueco puede pasar la banda en lo que se protegió (+15 ms), no más.
    protegida = {int(k): float(v) for k, v in (tl.get("voz_protegida") or {}).items()}
    for i, cl, f, a, p, org in fin_rows:
        h = round(max(0.0, a - f), 4)
        if i in nat:
            hn = max(0.0, nat[i][1] - nat[i][0])
        else:   # en la cruda no llegaba a pausa: se mide igual
            fn, an = medir_frontera(words, i, Er, pr, "os", "oe")
            hn = max(0.0, an - fn)
        lo_, hi_ = BANDAS[cl]
        if i in dejadas:
            lo_, hi_ = dejadas[i] - TOLERANCIA, dejadas[i] + TOLERANCIA
        # Pausa que el motor NO tocó (ningún recorte cae dentro de su silencio natural): las muestras
        # son las mismas de la VO cruda × la ganancia, así que su hueco ES el natural. Re-medirla en
        # la final, dentro de habla corrida, a veces engancha otra caída de consonante (R67-c1
        # «que → tiene»: natural 85, «final» 10 sin haberse recortado nada) = ruido del instrumento.
        rem = tl.get("removed")
        if rem is not None and i in nat:
            nf, na = nat[i]
            if not any(s < na and e > nf for s, e in rem):
                h = round(hn, 4)
        if h > hi_ and i in protegida and h <= hi_ + protegida[i] + 0.015:
            est = f"ok (cola de VOZ protegida {protegida[i]*1000:.0f} ms: no es silencio)"
        elif h > hi_:
            est = "LARGO (silencio sin recortar)"; rojo.append(i)
        elif h < lo_:
            if h >= hn - 0.015:
                est = "CORTO natural (no se agrega silencio)"; cortos.append(i)
            else:
                est = "PEGADO (el motor recortó de más)"; rojo.append(i)
        else:
            est = "ok" if i not in dejadas else f"ok (SILENCIO dejado {dejadas[i]*1000:.0f} ms: VO corta)"
        fr = f"{words[i]['text']}{'' if p and p in words[i]['text'] else p} → {words[i+1]['text']}"
        print(f"{f:6.2f}   {fr[:30]:30} {cl:7}  {hn*1000:6.0f}  {h*1000:5.0f}  {OBJETIVO[cl]*1000:4.0f}  "
              f"{(h-OBJETIVO[cl])*1000:+5.0f}  {est}{'' if org == 'guión' else '  (puntuación de Whisper)'}")
    print(f"\nen banda {len(fin_rows)-len(rojo)-len(cortos)}/{len(fin_rows)} · cortos naturales {len(cortos)} "
          f"(reportados) · rojos {len(rojo)}")
    # ── 3. la VO final contra su piso (silencios dejados porque quedaba corta) ──
    piso_vo = tl.get("vo_min_s")
    if piso_vo:
        esperada = float(tl.get("out_end") or d_v)   # el largo que build_av decidió (remap del fin)
        print(f"VO final {d_v:.2f} s · decidida por el motor {esperada:.2f} s · piso {float(piso_vo):.2f} s · "
              f"silencios dejados {len(dejadas)}"
              + ("" if d_v >= float(piso_vo) - 0.10 else
                 f"  ⚠ {float(piso_vo) - d_v:.2f} s bajo el piso (no hay más pausas naturales: más planos cortos o "
                 "`PLANO FUERA`, decide el coordinador)"))
        if abs(d_v - esperada) > 0.10:
            print("!! ROJO — la VO que suena no dura lo que decidió build_av: los tiempos de los silencios dejados "
                  "no se aplicaron (re-armar `--desde build`).")
            return 1
    if rojo:
        print("!! ROJO — huecos fuera de banda que el motor debía recortar. build_av.py arma los huecos "
              "por clase (IMPREVISTOS.md §2 «LA COSTURA ENTRE CLIPS»).")
        return 1
    print("OK — huecos de la VO en verde" + (" (con los cortos naturales reportados)" if cortos else ""))
    return 0


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    tanda, pieza = sys.argv[1], sys.argv[2]
    if "--vo" in sys.argv:
        return main_vo(tanda, pieza)
    E_dir = edit(tanda, pieza)
    OBJETIVO, BANDAS = objetivo_pieza(E_dir)
    if "--segs" in sys.argv:
        medir_segs(E_dir)
        return 0
    sp, tlp = E_dir / "spine.wav", E_dir / "timeline.json"
    for p in (sp, tlp):
        if not p.exists():
            sys.exit(f"!! no existe {p} — ¿corriste el build?")
    tl = json.loads(tlp.read_text(encoding="utf-8"))
    seams = [(t["i"], float(t["out1"])) for t in tl["takes"][:-1]]
    # los bordes EXACTOS de cada take en el spine: cada segmento de audio mide `frames`×1600
    # muestras (build.py lo corta a cuadro). `out0/out1` vienen redondeados a ms y corrían el corte
    # ~30 muestras: la 1ª ventana de la cabeza traía la cola del take anterior (R66-c1 take 2).
    if all("frames" in t for t in tl["takes"]):
        # `prefijo_s` (scripts/componer/prefijo_sufijo.py, 04-10): plano mudo antepuesto al a-roll → el spine arranca ese tiempo después
        acc, rng = int(float(tl.get("prefijo_s", 0)) * SR), {}
        for t in tl["takes"]:
            rng[t["i"]] = (acc / SR, (acc + t["frames"] * (SR // 30)) / SR)
            acc += t["frames"] * (SR // 30)
        seams = [(t["i"], rng[t["i"]][1]) for t in tl["takes"][:-1]]
    else:
        rng = {t["i"]: (float(t["out0"]), float(t["out1"])) for t in tl["takes"]}
    if not seams:
        print("una sola toma: no hay costuras")
        return 0

    # ── 1. ¿lo medido es lo que suena? ───────────────────────────────────────────────────
    # El entregable si está al día; si es más viejo que el spine (corrida en `qa_build`, antes de
    # fx) se confirma contra `av_nosubs.mp4`, que es lo que el build acaba de mezclar.
    ent = entregable(tanda, pieza)
    if not ent.exists() or ent.stat().st_mtime < sp.stat().st_mtime:
        ent = E_dir / "av_nosubs.mp4"
        print("(entregable ausente o más viejo que el build: se confirma contra av_nosubs.mp4 — "
              "re-correr después de fx)")
    if not ent.exists():
        print(f"!! INSTRUMENTO: no existe {ent} — no se puede confirmar que el spine sea lo que suena.")
        return 2
    d_sp, d_en = dur(sp), dur(ent)
    x16, e16 = audio(sp, 16000), audio(ent, 16000)
    lags = [desfase(x16, e16, s) for _, s in seams]
    # ⚠ Hay un corrimiento CONSTANTE de ~5 ms por cada re-encode AAC (medido R66-c1: av_nosubs
    # +5 ms, entregable +10 ms, igual en las 8 costuras). No cambia ningún hueco: lo que invalida
    # la medición es que una costura se corra DISTINTO que las demás.
    med = float(np.median([l for l, _ in lags]))
    peor = max(abs(l - med) for l, _ in lags)
    print(f"instrumento: spine {d_sp:.3f} s · entregable {d_en:.3f} s · corrimiento constante "
          f"{med*1000:.1f} ms · desvío entre costuras máx {peor*1000:.1f} ms · correlación mín "
          f"{min(c for _, c in lags):.2f}")
    if abs(d_sp - d_en) > 0.05 or peor > DESFASE_MAX / 2 or abs(med) > 0.030:
        print("!! INSTRUMENTO: el spine NO mapea al entregable (duración o desfase). Algo se "
              "corrió después del build (¿huecos.py --ajustar, un recorte a mano?). No se juzga.")
        return 2

    # ── 2. costura por costura ───────────────────────────────────────────────────────────
    # ⚠ Las ventanas de 5 ms se alinean al ARRANQUE DE CADA TAKE (como el render del motor), no al
    # 0 del spine: con la fase corrida, un repunte de −34 dB a 23 dB bajo la voz pasaba el umbral
    # de un lado y no del otro, y motor y gate discrepaban 80 ms en la misma cola (R66-c1 take 4).
    # ⚠ Y el pasa-altos se aplica a CADA TAKE POR SEPARADO (como el motor): filtrado sobre el spine
    # entero, el filtro «suena» unos ms después de un corte con voz y el silencio del arranque del
    # take siguiente dejaba de medir como silencio (R66-c1 take 2: 45 ms de aire invisibles).
    XR = audio(sp)

    def hp(x):
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                            "-af", f"highpass=f={PASA_ALTOS},highpass=f={PASA_ALTOS}", "-f", "f32le", "-"],
                           input=x.astype(np.float32).tobytes(), capture_output=True)
        return np.frombuffer(r.stdout, np.float32)

    def local(t0, s, t1):
        """Envolvente de [t0, s) alineada a t0 + la de [s, t1) alineada a s; costura en len(Ec)."""
        Ec = envolvente(hp(XR[int(round(t0 * SR)):int(round(s * SR))]))
        Eh = envolvente(hp(XR[int(round(s * SR)):int(round(t1 * SR))]))
        return np.concatenate([Ec, Eh]), len(Ec) * HOP, Ec, Eh
    print(f"\n{len(seams)} costuras · pasa-altos {PASA_ALTOS} Hz · 5 ms · cabeza justa ≤{CABEZA_JUSTA*1000:.0f} ms · "
          + " · ".join(f"{k} {a*1000:.0f}-{b*1000:.0f} ms" for k, (a, b) in BANDAS.items()) + "\n")
    jp = E_dir / "job.json"
    jt = json.loads(jp.read_text(encoding="utf-8"))["takes"] if jp.exists() else []
    if len(jt) != len(tl["takes"]):
        print(f"⚠ el job tiene {len(jt)} takes y el timeline {len(tl['takes'])}: sin clase por guión, todo «seguido»")
        jt = []
    sin_sec = sum(1 for t in jt if not t.get("seccion"))
    if jt and sin_sec:
        print(f"⚠ {sin_sec} take(s) sin `seccion` en el job → esas costuras van «seguido» por default. "
              "Parchear: scripts/verificar/parchar_job.py <tanda> <pieza> --secciones <guion.md>")
    # MATERIAL (lo escribe build.py desde el 27-09): cuánto silencio con cuadros reales había en los
    # clips fuente. Si ni sumando todo llega a la banda, el PEGADO no es del motor: el clip de Veo
    # corta de toma pegado a la voz y el siguiente arranca hablando en el cuadro 0 → se REGENERA o
    # se acepta declarado; editando no hay de dónde sacarlo sin congelar imagen.
    mat = {t["i"]: t.get("costura") or {} for t in tl["takes"]}
    print(" #   t(s)   clase    cola  cabeza  HUECO  obj.   dif.   estado")
    justas, cedidas, fuera, mord, H, sin_mat, colgados = 0, 0, 0, 0, [], [], 0
    for ti, s in seams:
        EL, sl, Ec, Eh = local(rng[ti][0], s, rng[ti + 1][1])
        cola, cab, mc, mh, _ = costura(EL, sl, (piso_take(Ec, 0, 1e9), piso_take(Eh, 0, 1e9)), flojo=True)
        h = cola + cab
        H.append(h)
        est = []
        tipo = tipo_costura(jt, ti) if jt else "seguido"
        BANDA = BANDAS[tipo]
        tm = mat.get(ti, {}).get("tipo")
        if tm and tm != tipo:
            est.append(f"⚠ el build la armó como {tm}")
        cm, hm = mat.get(ti, {}).get("cola_mat"), mat.get(ti + 1, {}).get("cab_mat")
        # material = cola con cuadros + cabeza con cuadros (el aire puede ir sobre la cabeza EN SILENCIO)
        tope = (cm + hm) if (cm is not None and hm is not None) else None
        # la cabeza «justa» se mide sobre el SONIDO DEL CLIP: el cero digital del arranque es aire
        # insertado sobre cuadros reales (build.py, `_mudo`), no el clip empezando antes
        k0 = len(Ec)
        aire_cab = 0
        while aire_cab < len(Eh) and Eh[aire_cab] < AIRE_DB:
            aire_cab += 1
        cab_propia = max(0.0, cab - aire_cab * HOP)
        if aire_cab:
            est.append(f"aire en cabeza {aire_cab*HOP*1000:.0f} ms")
        if cab_propia <= CABEZA_JUSTA:
            justas += 1
        else:
            est.append("cabeza larga")
        # la cola: lo que NO es el cero digital del aire es ruido del clip colgando (Leandro 27-09:
        # el hueco se arma con aire «sin dejar colgado el ruido del clip»). El motor deja 30 ms de
        # guarda + ≤17 de redondeo a cuadro.
        k = len(Ec)
        colg = int(np.sum(EL[k - int(round(cola / HOP)):k] > AIRE_DB)) * HOP if cola > 0 else 0.0
        if colg > COLGADO_MAX:
            est.append(f"ruido del clip colgando {colg*1000:.0f} ms"); colgados += 1
        h = round(h, 4)   # la banda es INCLUSIVA (185±30 = 155…215): sin esto 0,215 caía afuera por redondeo
        if h < BANDA[0]:
            if tope is not None and tope < BANDA[0] + 0.015:
                est.append(f"PEGADO sin material (el clip tenía {tope*1000:.0f} ms)")
                sin_mat.append(ti)
            else:
                est.append("PEGADO"); fuera += 1
        elif h > BANDA[1]:
            est.append("LARGO"); fuera += 1
        if mc or mh:
            # el clip que ENTRA ya arranca hablando en su cuadro 0 = material, no un corte del motor
            if mh and not mc and hm is not None and hm < 0.010:
                est.append("arranca hablando en el cuadro 0 del clip (material)")
            elif mc and not mh and cm is not None and cm < 0.010:
                # el clip trae el relleno/ancla PEGADO a la última palabra: el build cortó en el fin
                # de palabra (COLA CERO, avisado en su log) y el borde lo juzga `qa_cortes`
                est.append("cola cero: relleno pegado en el clip (material · lo juzga qa_cortes)")
            else:
                est.append("¿MUERDE? " + ("cola" if mc else "") + (" cabeza" if mh else ""))
                mord += 1
        print(f"{ti:2}→{ti+1:<2}{s:6.2f}  {tipo:7}  {cola*1000:4.0f}  {cab*1000:5.0f}  {h*1000:5.0f}  "
              f"{OBJETIVO[tipo]*1000:4.0f}  {(h-OBJETIVO[tipo])*1000:+5.0f}   {' · '.join(est) or 'ok'}")
    n = len(seams)
    H = np.array(H) * 1000
    pj = (justas + cedidas) / n
    print(f"\ncabezas justas {justas}/{n} ({justas/n*100:.0f} % estricto"
          + (f"; {pj*100:.0f} % contando {cedidas} cedida(s) por cola sin cuadros" if cedidas else "")
          + f") · hueco {H.min():.0f}-{H.max():.0f} ms "
          f"(mediana {np.median(H):.0f}) · fuera de banda {fuera} · ¿muerde? {mord}"
          + (f" · sin material {len(sin_mat)}" if sin_mat else ""))
    if sin_mat:
        print(f"   ⚠ {len(sin_mat)} costura(s) SIN MATERIAL ({', '.join(f'{k}→{k+1}' for k in sin_mat)}): "
              "no cuentan como rojo del motor; se REPORTAN — regenerar ese clip o aceptarlo declarado.")
    rojo = []
    if pj < PCT_JUSTAS:
        rojo.append(f"cabezas justas {pj*100:.0f} % < {PCT_JUSTAS*100:.0f} %")
    if fuera:
        rojo.append(f"{fuera} hueco(s) fuera de su banda (aparte/seguido)")
    if mord:
        rojo.append(f"{mord} costura(s) con sospecha de mordida (confirmar con qa_cortes)")
    if colgados:
        rojo.append(f"{colgados} cola(s) con ruido del clip colgando (el hueco va con AIRE)")
    if rojo:
        print("!! ROJO — " + " · ".join(rojo) + "\n   La costura la arma build.py (COSTURA_*); "
              "IMPREVISTOS.md §2 «LA COSTURA ENTRE CLIPS».")
        return 1
    print("OK — costuras en verde")
    return 0


if __name__ == "__main__":
    sys.exit(main())
