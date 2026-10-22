# -*- coding: utf-8 -*-
"""ENCUADRE + PROGRESIONES DE ESCALA sobre el a-roll ya armado.

    python escala_pass.py "<proyecto>" [--base 1.32] [--paso 0.02] [--max 3]
                          [--apertura 1.60] [--apertura-s 0.20]
                          [--deriva 0.04] [--deriva-s 3.0] [--sin-denoise] [--techo 1.10]
                          [--broll "0.7-2.2,12.0-13.9"] [--qy 0.35] [--aplicar]

Hace DOS cosas en un solo resample (no encadena zooms):

1. **ENCUADRE.** Recorta y reescala para que la cara ocupe lo que tiene que ocupar. El talking-head
   que sale del motor viene ANCHO —en el reel o1 la cara medía **14,8 % del alto** contra el
   **20-23 %** del reel de referencia que le gustó a Leandro— y todo ese aire de más es lo que hace
   que la pieza se lea vacía. El ancla NO es el centro del cuadro: es **la cara**, medida con Haar
   (mediana, no media: una detección que se va marea el promedio), y se la deja con **los ojos al
   `--qy`** (35 % por default, que es donde los tiene la referencia).

2. **PROGRESIONES DE ESCALA ancladas a la PALABRA.** La gramática medida en el reel de la
   fonoaudióloga ([[keyframe-sigue-la-palabra]], `analisis/El tinnitus…/INFORME.md` §6):
   **salto seco = entra un dato nuevo · rampa continua = se está explicando · meseta = se afirma.**
   Acá: un escalón de `--paso` sobre cada palabra elegida (30 ms ANTES del ataque, como la
   referencia, que cae entre −60 y +33 ms), la escalera **no vuelve entre golpes** dentro de un
   mismo tramo —así los golpes se leen como una lista y no como tres eventos sueltos— y **al final
   del tramo la rampa devuelve todo el terreno**, para que el corte siguiente entre en neutro.

**El b-roll queda en 1,0×.** Los inserts son ilustración 3D que ya llena el cuadro: recortarlos
sería comerse la cóclea. Como la entrada de un insert es corte seco, el salto de escala ahí
es invisible.

Entra `edit/av_nosubs.mp4`, sale `edit/av_zoom.mp4`. Con `--aplicar` además deja el original como
`av_nosubs_plano.mp4` y pone el zoom en su lugar, así `subs.py` corre sin cambiarle nada — los
subtítulos se queman DESPUÉS y por lo tanto **no se escalan** (si se zoomea el final ya subtitulado,
el cartel se sale del safe zone).
"""
import json, os, re, subprocess, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W, H, FPS = 1080, 1920, 30

# Palabras que NO llevan golpe: el punch marca DATO NUEVO, y en la referencia los tramos planos
# son exactamente los tramos sin información («El tinnitus es percibir un» va en 100 % clavado).
VACIAS = set("""el la los las un una unos unas de del al a ante bajo con contra desde durante en
entre hacia hasta para por segun sin sobre tras y e o u ni que qué quien quién como cómo cuando
cuándo donde dónde porque pues si sí no ya muy mas más pero aunque tambien también solo sólo
este esta esto estos estas ese esa eso esos esas aquel aquella aquello mi tu su sus mis tus nuestro
me te se nos les lo le les yo vos tu él ella ellos ellas usted ustedes es son era eran fue fueron
ser estar esta están hay habia había he ha han haber tiene tienen tener va van ir hace hacen
bien mal asi así entonces despues después antes ahora siempre nunca cada todo toda todos todas
otro otra otros otras mismo misma tan tanto cosa cosas vez veces
poder puede puedo podes pueden podia podria podrias podrian
querer quiere quiero queres deber debe debo debes suele suelen
sigue sigo segui seguis dejar deja dejo dejas parece parecen""".split())
# Los MODALES y AUXILIARES nunca son el énfasis: «para poder trabajarlo bien» no se subraya en
# «poder», se subraya en «trabajarlo». Sin esto el selector, que es puramente léxico, agarra el
# auxiliar porque cumple el largo mínimo.


def sinac(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def ventanas_broll(video, n_esperados=None):
    """Los inserts se detectan MIRANDO EL VIDEO, no reconstruyendo el job.

    El job guarda el insert relativo al take y `build.py` después lo mueve (`snap()` lo lleva al
    borde de oración) y le resta las transiciones previas: reconstruir esa cuenta a mano es
    exactamente el error de [[gates-ciegos-y-gates-que-mienten]].

    Se detecta por **CORTE DURO**, no por brillo: el brillo clasifica bien pero **redondea el
    borde**, y un solo cuadro mal clasificado en la vuelta del insert es un salto de escala
    visible (pasó en o1 en t=2,667). El corte duro da el frame EXACTO. La transición de las
    juntas de take (slideleft/right, 0,15 s) no se confunde porque dura **5 cuadros seguidos**
    elevados, mientras que un insert es **un pico aislado**.
    """
    import cv2, numpy as np
    cap = cv2.VideoCapture(str(video)); br = []; df = [0.0]; prev = None
    while True:
        ok, f = cap.read()
        if not ok: break
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        br.append(float(g.mean()))
        if prev is not None:
            df.append(float(np.abs(g.astype(np.int16) - prev.astype(np.int16)).mean()))
        prev = g
    cap.release()
    b = np.array(br); d = np.array(df); N = len(b)
    umb = max(8 * float(np.median(d)), 14.0)
    cortes = [i for i in range(1, N - 1)
              if d[i] > umb and d[i] > 2.2 * max(d[i - 1], d[i + 1])]     # pico AISLADO
    tramos = list(zip([0] + cortes, cortes + [N]))
    claro = max(float(b[a:z].mean()) for a, z in tramos if z > a)
    # tiempos CRUDOS del frame del corte. El corrimiento de medio cuadro lo hace `expr` y SOLO
    # ahí: aplicarlo en los dos lados corre un cuadro entero, y eso deja **un frame sin zoom
    # pegado a cada insert** — el "entra y sale raro" que marcó Leandro el 2026-08-10.
    vs = [(a / FPS, z / FPS) for a, z in tramos
          if z - a >= 8 and float(b[a:z].mean()) < claro - 25]            # el insert es OTRA imagen
    if n_esperados is not None and len(vs) != n_esperados:
        print(f"  !! detecté {len(vs)} inserts y el job declara {n_esperados} — revisá a ojo "
              f"antes de aplicar (pasá --broll a mano si hace falta)")
    return vs, N / FPS


def anclar_cara(video, tramos):
    """Dónde está la cara (mediana de Haar sobre los tramos de a-roll)."""
    import cv2, numpy as np
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    cap = cv2.VideoCapture(str(video)); i = 0; xs, ys, hs = [], [], []
    while True:
        ok, f = cap.read()
        if not ok: break
        t = i / FPS; i += 1
        if i % 6 or not any(a <= t <= b for a, b in tramos): continue
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        fs = casc.detectMultiScale(cv2.resize(g, (W // 3, H // 3)), 1.15, 6, minSize=(28, 28))
        if len(fs):
            x, y, w, h = [v * 3 for v in max(fs, key=lambda r: r[2] * r[3])]
            xs.append((x + w / 2) / W); ys.append((y + h * .42) / H); hs.append(h / H)
    cap.release()
    if not xs: return .5, .38, None, 0
    return float(np.median(xs)), float(np.median(ys)), float(np.median(hs)), len(xs)


def _limpia(w):
    return sinac(re.sub(r"[^\wáéíóúñ]", "", w["text"], flags=re.I))


def _contenido(w, conc):
    t = _limpia(w)
    return bool(t) and t not in VACIAS and (t in conc or len(t) >= 5)


# El golpe dice «prestá atención a ESTO». Si cae adentro de una negación, subraya justo la palabra
# que la frase está desmintiendo. En «no es una **sentencia** de por vida que solo va a
# **empeorar**» los dos golpes caían sobre las dos palabras que dan miedo — o sea que la edición
# reinstalaba el miedo que el copy saca. Es la misma doctrina de [[no-asegurar-la-solucion-es-peor]]
# llevada a la imagen: el resultado se AFIRMA, y lo que se subraya también.
NEGADORES = {"no", "ni", "nunca", "jamas", "nada", "nadie", "tampoco", "sin"}
# La negación en español manda hasta el fin de la cláusula. Resetean el punto/signo y los
# conectores que abren predicado nuevo. `que` NO resetea: «no es una sentencia QUE va a empeorar»
# sigue negado.
RESETEAN = {"porque", "pero", "sino", "aunque", "igual", "encima"}


def _negado(ws, k):
    """¿La palabra k cae bajo el alcance de una negación?"""
    for x in range(k - 1, -1, -1):
        t = _limpia(ws[x])
        if t in NEGADORES: return True
        if t in RESETEAN: return False
        if ws[x]["text"].rstrip().endswith((".", "?", "!")): return False
    return False


MIN_SPAN3, MAX_SPAN3, MAX_PAL_ITEM = 1.0, 5.0, 2


def enumeracion3(ws, conc):
    """El caso ÚNICO de 3 golpes: **tres cosas IMPORTANTES nombradas seguidas.**

    Es el patrón `A, B o/y C` — el «zumbido, silbido o pitido» del reel de referencia, donde los
    tres síntomas se llevan un escalón cada uno. **Fuera de eso el estilo va con UN golpe**, así
    que el detector es deliberadamente estrecho. Las dos condiciones que puso Leandro el
    2026-08-11, además de la coma + conjunción:

    1. **Los tres NO pueden caer dentro de 1 s.** Amontonados no se leen como tres golpes: se leen
       como un temblor. (La referencia los tiene en 1,40 · 2,00 · 2,80 → 1,4 s de span.)
    2. **Cada ítem de 1 o 2 palabras**, y de énfasis clave. Es lo que separa
       «zumbido, silbido o pitido» (1 palabra cada uno ✓) de «hábitos de sueño, manejo del estrés
       y sostener un protocolo» (3 palabras cada uno ✗) — este último **no** va con tres golpes
       aunque enumere tres cosas, porque son sintagmas, no palabras-golpe.

    El largo se mide sobre el **ítem 2** (entre la coma y la conjunción), que es el único que se
    puede delimitar sin ambigüedad, y sobre la **distancia de la conjunción al ítem 3**. Con esos
    dos acotados, el ítem 1 es paralelo por construcción.
    ⚠ Por eso mismo se sacó el salto de incisos («y, en muchos casos, sostener…»): ese caso no
    califica, así que no hay nada que rescatar.
    """
    for i, w in enumerate(ws):
        if not w["text"].rstrip().endswith(","): continue
        if not _contenido(w, conc): continue
        for j in range(i + 1, min(i + 2 + MAX_PAL_ITEM, len(ws))):
            if _limpia(ws[j]) not in ("y", "e", "o", "u"): continue
            n2 = j - i - 1                                   # palabras del ítem 2
            if not (1 <= n2 <= MAX_PAL_ITEM): break
            if not _contenido(ws[j - 1], conc): break
            tercero = next((x for x in ws[j + 1:j + 1 + MAX_PAL_ITEM] if _contenido(x, conc)), None)
            if not tercero: break
            span = tercero["s"] - w["s"]
            if MIN_SPAN3 <= span <= MAX_SPAN3:
                return [(w["s"], w["text"]), (ws[j - 1]["s"], ws[j - 1]["text"]),
                        (tercero["s"], tercero["text"])]
            break
    return []


def recortar(segs, ventanas):
    """Saca de la curva los tramos que pisan un b-roll (que va en 1,0×).

    La deriva se calcula sobre el CLIP entero y recién después se le sacan los inserts, así que
    **sigue corriendo por detrás**: cuando el a-roll vuelve, el encuadre está donde habría estado
    si nunca se hubiera ido. Es lo que hace una cámara real que no paró de moverse."""
    out = []
    for a, b, z0, z1, *r in segs:
        piezas = [(a, b)]
        for va, vb_ in ventanas:
            nuevas = []
            for pa, pb in piezas:
                if vb_ <= pa or va >= pb: nuevas.append((pa, pb)); continue
                if pa < va: nuevas.append((pa, va))
                if vb_ < pb: nuevas.append((vb_, pb))
            piezas = nuevas
        for pa, pb in piezas:
            if pb - pa < .02: continue
            f = lambda t: z0 + (z1 - z0) * ((t - a) / (b - a) if b > a else 0)
            out.append((pa, pb, round(f(pa), 4), round(f(pb), 4), *r))
    return sorted(out)


def curva(words, takes, ventanas, base, paso, nmax, concepts, deriva, deriva_s, techo=1.10):
    """ESTILO **ENCUADRE-ACTIVO** — la unidad es el CLIP A-ROLL (el take), no el tramo.

    Dos patrones por clip (Leandro, 2026-08-10):
    · **con golpes → `1×punch + zoom-out`**: los escalones sobre la palabra y, desde el último,
      un **zoom-out progresivo superlento** (`--deriva` cada `--deriva-s`) hasta que termina el
      clip. N=2 normalmente; **N=3 sólo si el guión nombra tres opciones seguidas**.
    · **sin golpes → el ESTÁNDAR de retención activa**: deriva pura, **alternando por clip** —
      el primero zoom-IN desde el encuadre base, el siguiente zoom-OUT desde base+X aterrizando
      en base, y así. X sale de la propia deriva (`deriva × dur / deriva_s`), o sea que el clip
      **empieza donde tiene que empezar para terminar en el encuadre normal**.
    """
    conc = {sinac(c) for c in concepts}
    out, golpes, notas = [], [], []
    for i, tk in enumerate(takes):
        T0, T1 = tk["out0"], tk["out1"]
        # Una palabra que cae DENTRO de un insert (o pegada a su vuelta) no puede llevar golpe:
        # ese cuadro no se ve, `recortar` borra el escalón y el clip se queda sin golpes sin que
        # nadie avise. Pasó en el clip 0 de o1, donde «zumbido» y «empeora» caen en el b-roll.
        def visible(t):
            return not any(va - .05 <= t < vb_ + .30 for va, vb_ in ventanas)
        ws = [w for w in words if T0 <= w["s"] < T1]
        tres = [x for x in (enumeracion3(ws, conc) if nmax >= 3 else []) if visible(x[0])]
        if tres and _negado(ws, next(k for k, w in enumerate(ws) if w["s"] == tres[0][0])):
            tres = []
        if len(tres) < 3: tres = []
        if tres:
            cand = tres
            notas.append(f"clip {i}: ENUMERACIÓN de 3 → tres golpes en "
                         + " · ".join(f"«{p}»" for _, p in tres))
        else:
            cand = []
            for k, w in enumerate(ws):
                if not (T0 + .35 <= w["s"] <= T1 - 1.30): continue
                if not visible(w["s"]): continue
                if not _contenido(w, conc): continue
                if _negado(ws, k): continue            # nunca subrayar lo que la frase niega
                if cand and w["s"] - cand[-1][0] < 1.20: continue
                cand.append((w["s"], w["text"]))
                # UN golpe por clip (Leandro, 2026-08-11: *«reemplazá el 2xpunch+zoom-out por
                # 1xpunch+zoom-out»*). Con dos, el segundo escalón compite con el zoom-out que
                # tiene que arrancar desde el golpe: el clip queda con dos acentos y ninguno
                # manda. El 3×punch de la enumeración sigue siendo la excepción declarada.
                if len(cand) >= min(nmax, 1): break
        # TECHO. La deriva del estándar corre sobre el clip ENTERO, así que en un clip largo el
        # recorrido se dispara (a −4 pp/3 s, 6,7 s dan +8,9 pp y 15 s darían +20). El límite es el
        # mismo criterio que fija `--base`: **el prop más bajo que tiene que quedar en cuadro**.
        total = min(deriva * (T1 - T0) / deriva_s, base * (techo - 1.0))
        if cand:                                    # N×punch + zoom-out
            z = base; t = T0
            for k, (a, pal) in enumerate(cand):
                g = max(T0, a - 0.03)               # el golpe llega 30 ms ANTES del ataque
                if g > t + .02: out.append((t, g, z, z))
                z = round(base + (k + 1) * paso, 4)  # ESCALERA: no vuelve entre golpes
                t = g; golpes.append((g, pal, z))
            if T1 - t > .05:
                out.append((t, T1, z, round(z - deriva * (T1 - t) / deriva_s, 4)))
        else:                                       # estándar: deriva pura, alternada
            hi = round(base + total, 4)
            out.append((T0, T1, base, hi) if i % 2 == 0 else (T0, T1, hi, base))
            notas.append(f"clip {i}: estándar {'zoom-IN' if i % 2 == 0 else 'zoom-OUT'} "
                         f"{base:.3f}↔{hi:.3f} ({total * 100:+.1f}% en {T1 - T0:.1f}s)")
    return recortar(out, ventanas), golpes, notas


def apertura_zoomout(segs, factor, dur):
    """El ZOOM-OUT DE APERTURA, con el mismo ancla que todo lo demás.

    Leandro (2026-08-10): *«el frame inicial +115 %, progresión ultrarápida (0,2 s) hacia el
    encuadre normal — o en este caso, al encuadre al que le quitaste vacío»*, y al rato
    **subido a +160 %**: con 115 % el arranque casi no se nota.

    Va ACÁ y no en `fx_pass.py` por dos razones: (a) fx_pass usa `scale`+`crop`, que **congela el
    `x`/`y` del recorte** y encima lo clampea a medida que el zoom baja, o sea que el arranque
    **desliza**; (b) fx_pass corre DESPUÉS de quemar los subtítulos, así que su zoom también
    escala el cartel. Acá el ancla es la cara y el sub todavía no existe.
    Sale con `p=0.5` (ease-out): entra rápido y **frena** al llegar al encuadre, que es lo que
    hace que se lea como un aterrizaje y no como un tirón.
    """
    if factor <= 1.0 or dur <= 0 or not segs: return segs
    a, b, z0, z1, *_ = segs[0]
    fin = min(b, a + dur)
    nuevo = [(a, fin, round(z0 * factor, 4), z0, 0.5)]
    resto = [(fin, b, z0, z1)] if b - fin > .02 else []
    return nuevo + resto + segs[1:]


def expr(segs, fuera=1.0, T="ot"):
    """Curva → expresión ffmpeg. Suma de términos con compuerta, no ifs anidados.

    `T` es la variable de tiempo del filtro: en zoompan es **`ot`** (tiempo de salida), no `t` —
    con `t` la expresión evalúa a 0 y el zoom sale plano sin que ffmpeg avise."""
    # La compuerta se corre MEDIO CUADRO: si el borde cae justo sobre el timestamp de un frame,
    # el redondeo decimal lo deja afuera de todos los tramos y ese cuadro sale con `fuera`
    # (en o1 daba un frame sin zoom en la vuelta del insert). Con el borde entre dos cuadros,
    # cada frame cae en exactamente un tramo.
    h = 0.5 / FPS
    ps = []
    for a, b, z0, z1, *rest in segs:
        p = rest[0] if rest else 1.0                 # exponente: <1 = ease-out (frena al llegar)
        # `max(0, …)`: la compuerta empieza MEDIO CUADRO antes que `a`, así que en esos ~17 ms
        # `t-a` es NEGATIVO — y `pow(negativo, 0.5)` es NaN, que ffmpeg rechaza con -22 sin decir
        # dónde. No saltaba antes porque la apertura arrancaba en t=0 (a=0, nunca negativo);
        # apareció al poner un b-roll de apertura, que corre la apertura al primer a-roll (R40).
        u = f"(max(0,({T}-{a:.4f}))/{max(b - a, 1e-3):.4f})"
        u = u if abs(p - 1.0) < 1e-6 else f"pow({u},{p:g})"
        e = f"{z0:.5f}" if abs(z1 - z0) < 1e-6 else f"({z0:.5f}+({z1 - z0:.5f})*{u})"
        ps.append(f"(gte({T},{a - h:.4f})*lt({T},{b - h:.4f})*{e})")
    dentro = "+".join(f"(gte({T},{a - h:.4f})*lt({T},{b - h:.4f}))" for a, b, *_ in segs)
    ps.append(f"((1-({dentro}))*{fuera:.5f})")
    return "+".join(ps)


def main(proj, base, paso, nmax, qy, broll_man, aplicar, apertura, apertura_s,
         deriva, deriva_s, denoise, techo):
    P = Path(proj); E = P / "edit"
    # IDEMPOTENTE: si ya se aplicó una vez, el plano original está en `av_nosubs_plano.mp4` y
    # `av_nosubs.mp4` es el zoomeado. Volver a correr sobre ese último zoomearía sobre lo
    # zoomeado (y encima mediría la cara del recorte, no la del plano).
    plano = E / "av_nosubs_plano.mp4"
    nosubs = E / "av_nosubs.mp4"
    # Si `build.py` volvió a correr (cambió la música, el spine, un insert), `av_nosubs.mp4` es más
    # NUEVO que el plano y el plano quedó VIEJO. Sin esta guarda la pasada leería el plano rancio y
    # el cambio del build no llegaría al entregable **sin que nada avise** — el caso concreto:
    # se cambia la música, se rebuildea, y sale el video con la música anterior.
    if plano.exists() and nosubs.exists() and nosubs.stat().st_mtime > plano.stat().st_mtime + 1:
        print(f"  (!) {nosubs.name} es más nuevo que el plano: build.py volvió a correr. "
              f"Descarto el plano viejo y arranco de cero.")
        plano.unlink()
    src = plano if plano.exists() else nosubs
    if not src.exists(): print(f"!! no existe {src}"); return 1
    if src is plano: print(f"  (re-corrida: leo el plano {plano.name}, no el zoomeado)")
    tl = json.loads((E / "timeline.json").read_text(encoding="utf-8"))
    job = json.loads((E / "job.json").read_text(encoding="utf-8"))

    if broll_man:
        vb = [tuple(float(x) for x in p.split("-")) for p in broll_man.split(",") if p.strip()]
        dur = tl["out_end"]
    else:
        vb, dur = ventanas_broll(src, sum(len(v) for v in job.get("inserts", {}).values()) or None)
    print(f"  duración {dur:.2f}s · b-roll {'(manual)' if broll_man else 'por corte duro'}:")
    for a, b in vb: print(f"      {a:6.2f} - {b:6.2f}   ({b - a:.2f}s)")

    # tramos de A-ROLL = lo que queda, cortado además en cada junta de takes (ahí hay corte y
    # transición: el reset de escala es invisible, y arrancar cada bloque en base es la regla).
    cortes = sorted({0.0, dur} | {t["out0"] for t in tl["takes"]} | {t["out1"] for t in tl["takes"]}
                    | {x for ab in vb for x in ab})
    tramos = []
    for a, b in zip(cortes, cortes[1:]):
        if b - a < .35: continue
        m = (a + b) / 2
        if not any(c <= m <= d for c, d in vb): tramos.append((a, b))

    px, py, hcara, n = anclar_cara(src, tramos)
    print(f"  cara: mediana alto {hcara * 100:.1f}% · centro x {px * 100:.1f}% · ojos {py * 100:.1f}%"
          f"  ({n} detecciones)")
    if hcara: print(f"  con base {base:.2f}x la cara pasa a **{hcara * base * 100:.1f}%** "
                    f"(referencia: 20-23%)")
    # La mediana de UNA detección no es una mediana. Pasa en las piezas donde el avatar mira
    # hacia abajo casi todo el tiempo —un unboxing, alguien leyendo una etiqueta—: el Haar es
    # frontal y no la ve. Sin este aviso el número se lee como medido y no lo está (R40-c8:
    # «1 detecciones» y el encuadre decidido sobre ese único cuadro).
    if n < 25:
        print(f"  ⚠ SOLO {n} detección(es) de cara en toda la pieza: el {hcara*100:.1f}% NO es "
              f"confiable. Mirá un contact sheet y elegí el `--base` a ojo; con la duda, el piso "
              f"(1.08), que casi no recorta y deja aire para las rampas.")

    segs, golpes, notas = curva(tl["words"], tl["takes"], vb, base, paso, nmax,
                                job.get("concepts", []) + job.get("proper", []),
                                deriva, deriva_s, techo)
    segs = apertura_zoomout(segs, apertura, apertura_s)
    for n in notas: print("  " + n)
    # COBERTURA: la curva tiene que cubrir casi toda la pieza. Si quedan huecos grandes es que
    # el detector de inserts se comió tramos enteros — y pasa cuando `transitions` está en false:
    # ahí TODAS las juntas de take son corte duro y el detector no las distingue de la entrada de
    # un b-roll (la heurística de «5 cuadros elevados vs 1» sólo funciona si hay transición).
    # Sin este aviso el zoom sale casi plano y encima el filtro puede reventar sin que se note.
    cub = sum(b - a for a, b, *_ in segs)
    if tl.get("out_end") and cub / tl["out_end"] < 0.60:
        print(f"  ⚠ la curva cubre {100*cub/tl['out_end']:.0f}% de la pieza: quedan huecos. "
              f"Con `transitions: false` el detector de inserts lee las juntas de take como "
              f"b-roll y las saltea. Revisá los inserts del job, o editá esta pieza SIN "
              f"encuadre-activo (build → subs → fx_pass con su apertura por defecto).")
    print("\n  CURVA:")
    for a, b, z0, z1, *r in segs:
        g = next((p for gt, p, _ in golpes if abs(gt - a) < .001), None)
        tipo = "APERT." if r else ("meseta" if abs(z1 - z0) < 1e-6 else "RAMPA ")
        print(f"      {a:6.2f}-{b:6.2f}  {tipo}  {z0:.3f} → {z1:.3f}"
              + (f"   ← golpe en «{g}»" if g else "")
              + ("   (ease-out)" if r else ""))
    print(f"  {len(golpes)} golpes · pico {max([z for *_, z in golpes] + [base]):.3f}x")

    # ── LA CADENA, y por qué es ésta ────────────────────────────────────────────────────────
    # `scale` a un tamaño FIJO (lanczos) → `perspective` elige el rectángulo variable →
    # `scale` de vuelta a 1080×1920 (lanczos).
    #
    # NO `crop`: en ffmpeg 8 congela `x`/`y` en el init (no solo `w`/`h`) y el zoom queda anclado
    # en la ESQUINA — la deriva diagonal que marcó Leandro. NO `zoompan`: dropea cuadros.
    # Y `scale`+`overlay`, que era lo anterior, **TIEMBLA**: los dos trabajan en una grilla de
    # 1 píxel entero, así que en una deriva lenta (7 px/s) el cuadro se queda quieto 5-8 frames y
    # pega un salto. Peor: `w` y `h` se redondean por separado, así que saltan en cadencias
    # distintas (medido en o1: w cada 8,4 cuadros, h cada 4,8) y encima la relación de aspecto
    # oscila. Medido con phaseCorrelate: **sacudida media 0,390 px, pico 1,78 px**.
    # `perspective` toma coordenadas FLOAT y resuelve con 1/256 de píxel: **0,049 px de sacudida,
    # pico 0,21**. Y el sándwich de lanczos recupera la nitidez que la cúbica sola perdía
    # (92,4 → 100,8, contra 101,2 del lanczos puro).
    # ⚠ `perspective` NO conoce `t`: la curva se expresa en NÚMERO DE CUADRO (`on/FPS`).
    zmax = max([max(s[2], s[3]) for s in segs] + [base])
    SW, SH = int(W * zmax / 2) * 2, int(H * zmax / 2) * 2
    # `on` de perspective arranca en **1**, no en 0: sin el −1 toda la curva queda corrida
    # un cuadro y la apertura PIERDE su frame pico (medido: arrancaba en 1,788 y no 2,112).
    Z = expr(segs, fuera=1.0, T=f"((on-1)/{FPS})")
    xi = f"clip({px:.4f}*{SW}-{SW}/(2*({Z})),0,{SW}-{SW}/({Z}))"
    yi = f"clip({py:.4f}*{SH}-{qy:.4f}*{SH}/({Z}),0,{SH}-{SH}/({Z}))"
    wi, hi = f"{SW}/({Z})", f"{SH}/({Z})"
    # DENOISE TEMPORAL antes de ampliar. El fuente de Veo es 720×1280, `build.py` ya lo sube a
    # 1080×1920 y acá lo ampliamos 1,32× más: en total ~2× sobre el original, así que el ruido de
    # compresión queda magnificado y **hierve** cuadro a cuadro. Medido sobre el negatoscopio del
    # o1: el centelleo baja de 1,42 a 1,10 junto con la deriva a la mitad (piso teórico: 1,03).
    # ESPACIAL LIVIANO (1:1) + TEMPORAL FUERTE (12:9): el que hierve es el ruido que cambia
    # cuadro a cuadro, así que la palanca es la temporal; subir la espacial sólo emplasta la
    # cara. Medido: 1,13 → 1,10 de centelleo contra 2:1.5:6:4, con la misma nitidez.
    pre = "hqdn3d=1:1:12:9," if denoise else ""
    fc = (f"[0:v]{pre}scale={SW}:{SH}:flags=lanczos,"
          f"perspective=sense=source:eval=frame:interpolation=cubic"
          f":x0='{xi}':y0='{yi}':x1='{xi}+{wi}':y1='{yi}'"
          f":x2='{xi}':y2='{yi}+{hi}':x3='{xi}+{wi}':y3='{yi}+{hi}',"
          f"scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p[v]")
    print(f"  intermedio {SW}x{SH} (zmax {zmax:.3f}x) · geometría sub-píxel con perspective")
    out = E / "av_zoom.mp4"
    # La curva se repite 8 veces (los 4 vértices × x,y) y con ~15 tramos el filtro pasa los
    # 20.000 caracteres: Windows corta la línea de comandos en 32.767 y ffmpeg ni arranca
    # («el nombre del archivo o la extensión es demasiado largo»). Va a ARCHIVO.
    fscript = E / "_zoom.filter"
    fscript.write_text(fc, encoding="utf-8")
    # CRF 16 (el build usa 18): esta pasada agrega una generación, no hay que pagarla dos veces.
    cmd = ["ffmpeg", "-y", "-v", "error", "-stats", "-i", str(src),
           "-filter_complex_script", str(fscript),
           "-map", "[v]", "-map", "0:a?",
           "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
           "-video_track_timescale", "30000", "-c:a", "copy", str(out)]
    print(f"\n  -> {out}")
    # Capturado a propósito: cuando esto falla, `av_zoom.mp4` queda en 0 bytes y la capa de
    # arriba (subs) sigue como si nada. Un «!! ffmpeg falló» pelado no alcanza para saber por qué.
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        err = [l for l in (r.stderr or "").splitlines() if l.strip()][-6:]
        print("!! ffmpeg falló:\n    " + "\n    ".join(err)); return 1
    if aplicar:
        dst = E / "av_nosubs.mp4"
        if not plano.exists(): src.rename(plano)
        elif dst.exists(): dst.unlink()
        out.replace(dst)
        # El plano queda MÁS NUEVO que el zoomeado, a propósito. Si no, la guarda de arriba lee
        # «nosubs es más nuevo que el plano» —que acá es cierto y no significa nada, porque el
        # nosubs nuevo lo acabamos de escribir NOSOTROS— borra el plano y la corrida siguiente
        # zoomea sobre lo ya zoomeado, sin avisar. Aparece apenas se retoca `--base` dos veces,
        # que es lo normal al ajustar el encuadre pieza por pieza (R40, 2026-08-11). Un build.py
        # posterior vuelve a dejar el nosubs más nuevo y la guarda dispara como corresponde.
        t = dst.stat().st_mtime + 2
        os.utime(plano, (t, t))
        print(f"  aplicado: el plano quedó en {plano.name}; ahora corré subs.py y fx_pass.py")
    return 0


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a: print(__doc__); sys.exit(2)
    g = lambda f, d: (sys.argv[sys.argv.index(f) + 1] if f in sys.argv else d)
    sys.exit(main(a[0], float(g("--base", 1.32)), float(g("--paso", .02)), int(g("--max", 3)),
                  float(g("--qy", .35)), g("--broll", None), "--aplicar" in sys.argv,
                  float(g("--apertura", 1.60)), float(g("--apertura-s", 0.20)),
                  float(g("--deriva", 0.04)), float(g("--deriva-s", 3.0)),
                  "--sin-denoise" not in sys.argv, float(g("--techo", 1.10))))
