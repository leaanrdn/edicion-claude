"""zoom_tramos.py — zooms PROGRESIVOS (default) y SECOS sobre `edit/av_nosubs.mp4`, ANTES de subs (Leandro 29-09 FOUNDER GON;
progresivo 06-10).

⛔ VOCABULARIO (Leandro 06-10): «zoom» = PROGRESIVO: del encuadre normal a uno más cerrado a la persona, de a poco.
«zoom-out/unzoom» = al revés (cerrado → normal). El punch-in SECO ya no es «zoom»: se pide `"tipo": "seco"`.

    python scripts/componer/zoom_tramos.py <edit/> <zooms.json> [--aplicar]

zooms.json — lista de tramos [t0, t1] (s), sin pisarse, t0<t1:
  {"t0": 3.9, "t1": 5.9, "f": 1.10}                              progresivo in (default): escala 1,00 → f, ease-in-out
  {"t0": 8.0, "t1": 9.5, "f": 1.10, "dir": "out"}                unzoom: f → 1,00
  {"t0": 12, "t1": 13, "f": 1.08, "tipo": "seco"}                punch-in seco (entra y sale de golpe, como antes)
  {"t0": 20, "t1": 22, "f": 1.12, "mantener": true, "t_fin": 30} progresivo in que se queda en f hasta t_fin (default: fin del video)
  {"t0": 2.0, "t1": 12.2, "f": 1.16, "tipo": "seguir", "por": "nunca más", "saltos_en": [{"por": "Mentra", "f": 1.3}]}
                                                                 SEGUIR la cara (P6b v2 17-11, abajo)
  opcionales: "cy" (centro vertical del recorte, px 1080x1920; x siempre centrado) · "ancla_y" (default 1300: ese y queda en su
  lugar y la cabeza crece hacia arriba) · "_por" (nota).
  seguir (P6b, ref 29 «seguimiento de camara-cara»; v2 17-11 = regla «ZOOM = LO QUE SE DICE», TRANSICIONES-RITMO-SONIDO): el
  recorte SIGUE la cara (`cara_traza.py`, caché `edit/_cara_traza.json`) y la deja en "ancla" [x, y] (fracción del cuadro;
  default 0,52/0,34). Escala = f fija; NADA por reloj (sin deriva, sin escalones por tiempo ni en los cortes: "deriva"/"saltos"
  → ERROR). El tramo lo abren y cierran PALABRAS: t0/t1 (ya resueltos, p. ej. por zoom_palabra.py: si están, MANDAN y el "por"
  que venga al lado es sólo nota) o "por" (t0 = ataque − 1 cuadro) + "hasta" (t1 = fin de esas palabras) o "dura" "efimero"
  (fin de "por") | "frase" (default: fin de su oración). Entra y sale EN SECO en la palabra, no en un corte: es lo buscado.
  Escalones SÓLO en palabras: "saltos_en": [{"por": "<palabras textuales DENTRO del tramo>" | "t": s, "f": F, "dura": "sigue"
  (default: hasta el próximo escalón o t1) | "efimero" (fin de esas palabras) | "frase" (fin de su oración), o "hasta":
  "<palabras>" | "t1": s}]. F = escala ABSOLUTA del escalón (no × f; al terminar vuelve a f). Palabras contra timeline.json
  `words`, normalizadas como zoom_palabra (minúscula, sin tildes ni puntuación); «texto#n» = n-ésima vez (1-based; en
  saltos_en, contada dentro del tramo; en "hasta", después de "por"); no está / repetida sin #n → ERROR. Resueltos: "t"/"t1"
  quedan en zooms.json con --aplicar. f y cada F en 1,0-"techo" (default 1,3 = medido 17-11 en 6 a-rolls Mentra + H75 ad3
  cada ~3 s: con la mano baja, H75 ad3 12,2 s, el gotero toca el borde a ×1,35) · nunca < 1,0 (aroll_escala) · "tol" [0.06,
  0.05] = aviso si la cara no puede quedar en el ancla (no hay cuadro para recortar).
  progresivo: f en 1,03-1,20. Al terminar t1 vuelve a 1,00 EN SECO salvo que el tramo siguiente empiece en t1 (out encadenado)
  o `mantener`. Recomendado: in + out encadenados (t0 del out = t1 del in) para no dar golpe al volver.
  Un json viejo SIN `tipo` en ninguna entrada y con mtime < 2026-10-06 se trata como SECO (avisa).
Motor progresivo: filtro `perspective` por cuadro (interpolación cúbica, esquinas flotantes → sin redondeo a pixel entero, sin
temblor). Curva 0,5-0,5·cos(π·p). Audio `-c:a copy`, duración y cuadros iguales al original.
Criterio (/ritmo + CLAUDE.md): sólo sobre TALKING-HEAD a pantalla completa (nunca en split, PIP ni b-roll) · t0 y t1 en
el borde de una palabra (idealmente minipausa) · lejos (≥ 0,5 s) de una luz de corte · ~1 cada 10-15 s de talking-head.
Sin --aplicar escribe `av_nosubs_zoom.mp4`; con --aplicar guarda el original en `av_nosubs_sin_zoom.mp4` (si no existía)
y pisa `av_nosubs.mp4`. Después: borrar `_cabeza_cuello.json`/`_rasgos_cara.json` (la cabeza cambió de tamaño).
ENCUADRE (V7 11-10, editor de retoques): si existe `edit/encuadres.json` [{"t0","t1","escala","x","y"}] (escala 0,5-2,0; x,y =
centro del video en px 1080x1920, default 540/960) el a-roll se ENCUADRA antes del zoom, en el mismo ffmpeg: escala<1 → borde NEGRO,
>1 → recorte. Estático. Sólo sobre a-roll solo (se restan split/PIP/b-roll/cutaway/insert). El zoom se MULTIPLICA sobre el encuadre.
⚠ Un rebuild o una re-composición pisa `av_nosubs.mp4`: los zooms se re-aplican (el json queda en edit/).
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

E = Path(sys.argv[1]); ZP = Path(sys.argv[2]); Z = json.loads(ZP.read_text(encoding="utf-8"))
aplicar = "--aplicar" in sys.argv
W, H, FPS = 1080, 1920, 30
TECHO_SEGUIR = 1.3      # (P6b v2 17-11) medido: el gotero entero en cuadro (peor: H75 ad3 12,2 s, mano baja → ×1,35 lo toca)
PUNT, FIN_ORACION = ".,¿?¡!:;\"“”«»…()[]'", (".", "?", "!", "…")    # = keywords_auto.PUNT (P2a) / zoom_palabra


def norm(t):    # = keywords_auto.norm (P2a), como zoom_palabra: minúscula, sin tildes ni puntuación
    import re
    import unicodedata
    s = unicodedata.normalize("NFD", str(t or "").strip().strip(PUNT).strip().lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9%]", "", s)


def palabras(k, words, por, desde=-1.0, hasta=1e9, que="por"):
    """(i0, i1) en `words` de las palabras TEXTUALES `por` («texto#n» = n-ésima vez, 1-based) que empiezan en [desde, hasta).
    No están, o están más de una vez sin #n → ERROR (como zoom_palabra)."""
    import re
    m = re.fullmatch(r"(.*?)#(\d+)", str(por).strip())
    txt, n = (m.group(1).strip(), int(m.group(2))) if m else (str(por).strip(), None)
    obj = [norm(x) for x in txt.split() if norm(x)]
    toks = [(i, norm(w.get("text"))) for i, w in enumerate(words) if desde - 1e-6 <= float(w["s"]) < hasta - 1e-6]
    toks = [(i, t) for i, t in toks if t]
    occ = [(toks[p][0], toks[p + len(obj) - 1][0]) for p in range(len(toks) - len(obj) + 1)
           if obj and [t for _, t in toks[p:p + len(obj)]] == obj]
    zona = f" entre {max(desde, 0):.2f} y {hasta:.2f} s" if hasta < 1e8 else (f" después de {desde:.2f} s" if desde > 0 else "")
    if not occ: sys.exit(f"!! zoom {k}: seguir {que} «{por}» no está en timeline.json (words){zona}")
    if n is None and len(occ) > 1:
        sys.exit(f"!! zoom {k}: seguir {que} «{por}» está {len(occ)} veces{zona}: elegí con «{txt}#n» ("
                 + " · ".join(f"#{j + 1} {float(words[a]['s']):.2f} s" for j, (a, _) in enumerate(occ)) + ")")
    if n is not None and not 1 <= n <= len(occ): sys.exit(f"!! zoom {k}: seguir {que} «{por}»: #{n}, pero está {len(occ)} vez/veces{zona}")
    return occ[(n or 1) - 1]


def ataque(words, i0, cortes):   # entrada (grilla) = ataque − 1 cuadro, sin cruzar hacia atrás un corte (como zoom_palabra)
    n = round(float(words[i0]["s"]) * FPS)
    return round(max([n - 1] + [c for c in cortes if n - 1 < c <= n]) / FPS, 4)


def fin_de(words, i1, dura):    # t1 (grilla) al terminar las palabras (efimero) o su oración (frase)
    j = i1
    while dura == "frase" and j < len(words) - 1 and not str(words[j]["text"]).strip().rstrip('"”\'»').endswith(FIN_ORACION): j += 1
    return round(round(float(words[j]["e"]) * FPS) / FPS, 4)


def seguir_validar(k, z):
    """(P6b v2 17-11, regla «ZOOM = LO QUE SE DICE») resuelve palabras → tiempos EN `z` (t0/t1 y saltos_en[].t/t1) y valida:
    nada por reloj (deriva/saltos → ERROR), f y cada escalón en 1,0-techo (default 1,3: el gotero en cuadro), ancla 0-1."""
    for v in ("deriva", "saltos"):
        if v in z: sys.exit(f"!! zoom {k}: seguir \"{v}\" = escala por RELOJ / en los cortes: ya no va (Leandro 17-11 «los zooms SIEMPRE "
                             "tienen que ver con lo que se dice»): escalones EN palabras con \"saltos_en\": [{\"por\": …, \"f\": …}]")
    techo, f = float(z.get("techo", TECHO_SEGUIR)), float(z.get("f", 1.16))
    if not 1.0 <= techo <= 2.0: sys.exit(f"!! zoom {k}: seguir techo {techo} fuera de 1,0-2,0")
    if not all(0 < float(v) < 1 for v in z.get("ancla", [0.52, 0.34])): sys.exit(f"!! zoom {k}: seguir ancla {z['ancla']} (fracción 0-1)")
    sal = z.get("saltos_en") or []
    if not isinstance(sal, list) or not all(isinstance(s, dict) for s in sal): sys.exit(f"!! zoom {k}: seguir saltos_en {sal!r} (lista de {{por, f}})")
    for nom, F in [("f", f)] + [(f"saltos_en[{j}] «{s.get('por', s.get('t'))}» f", float(s.get("f", f))) for j, s in enumerate(sal)]:
        if F < 1.0: sys.exit(f"!! zoom {k}: seguir {nom}={F}: la escala no puede bajar de 1,0 (aroll_escala)")
        if F > techo + 1e-9: sys.exit(f"!! zoom {k}: seguir {nom}={F} pasa el techo {techo} (default 1,3: más saca el gotero de cuadro)")
    words = None
    if "por" in z and not ("t0" in z and "t1" in z) or any("t" not in s for s in sal):
        tl = E / "timeline.json"
        if not tl.exists(): sys.exit(f"!! zoom {k}: seguir con palabras (por) pero no hay {tl}: no hay contra qué resolverlas")
        words = json.loads(tl.read_text(encoding="utf-8")).get("words") or []
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comun"))
        from cortes_aroll import cortes
        cf = [round(c["t"] * FPS) for c in cortes(E)]
    if not ("t0" in z and "t1" in z):
        if not z.get("por"): sys.exit(f"!! zoom {k}: seguir sin t0/t1 ni \"por\": el tramo lo abre una palabra")
        i0, i1 = palabras(k, words, z["por"])
        z.setdefault("t0", max(0.0, ataque(words, i0, cf)))
        if "t1" not in z:
            if z.get("hasta"): z["t1"] = fin_de(words, palabras(k, words, z["hasta"], float(words[i1]["e"]), que="hasta")[1], "efimero")
            else: z["t1"] = fin_de(words, i1, z.get("dura", "frase"))
    elif not z.get("por") and not z.get("_por"):
        print(f"   ⚠ seguir {k}: {z['t0']}-{z['t1']} s sin \"por\": ¿qué palabra lo abre? (regla 17-11 «ZOOM = LO QUE SE DICE»)")
    t0, t1 = float(z["t0"]), float(z["t1"])
    res = []
    for j, s in enumerate(sal):
        s = dict(s)
        if "t" not in s:
            if not s.get("por"): sys.exit(f"!! zoom {k}: seguir saltos_en[{j}] sin \"por\" ni \"t\": cada escalón entra EN una palabra")
            i0, i1 = palabras(k, words, s["por"], t0, t1, que=f"saltos_en[{j}]")
            s["t"] = ataque(words, i0, cf)
            if "t1" not in s:
                if s.get("hasta"): s["t1"] = fin_de(words, palabras(k, words, s["hasta"], float(words[i1]["e"]), t1, que=f"saltos_en[{j}] hasta")[1], "efimero")
                elif s.get("dura", "sigue") in ("efimero", "frase"): s["t1"] = fin_de(words, i1, s["dura"])
                elif s.get("dura", "sigue") != "sigue": sys.exit(f"!! zoom {k}: seguir saltos_en[{j}] dura {s['dura']!r} (sigue|efimero|frase)")
        if not t0 - 1e-6 <= float(s["t"]) < t1: sys.exit(f"!! zoom {k}: seguir saltos_en[{j}] t {s['t']} fuera del tramo {t0}-{t1}")
        res.append(s)
    res.sort(key=lambda s: float(s["t"]))
    for a, b in zip(res, res[1:]):
        if round(float(a["t"]) * FPS) == round(float(b["t"]) * FPS): sys.exit(f"!! zoom {k}: seguir dos escalones en el mismo cuadro ({a['t']} s)")
    for j, s in enumerate(res):     # «sigue» = hasta el próximo escalón o t1; ninguno pisa al siguiente
        sig = float(res[j + 1]["t"]) if j + 1 < len(res) else t1
        s["t1"] = round(min(float(s.get("t1", sig)), sig, t1), 4)
    if sal: z["saltos_en"] = res


if Z and not any("tipo" in z for z in Z) and ZP.stat().st_mtime < time.mktime((2026, 10, 6, 0, 0, 0, 0, 0, -1)):
    print("!! zooms.json viejo (< 06-10) sin `tipo`: era SECO -> se trata como seco (agregá \"tipo\" para cambiarlo)")
    for z in Z: z["tipo"] = "seco"
for k, z in enumerate(Z):
    z.setdefault("tipo", "progresivo")
    if z["tipo"] not in ("progresivo", "seco", "seguir"): sys.exit(f"!! zoom {k}: tipo {z['tipo']!r} (progresivo|seco|seguir)")
    if z["tipo"] == "seguir": seguir_validar(k, z)   # (P6b v2 17-11) palabras → tiempos; escala 1,0-techo; nada por reloj
    if z.get("dir", "in") not in ("in", "out"): sys.exit(f"!! zoom {k}: dir {z['dir']!r} (in|out)")
    if not z["t0"] < z["t1"]: sys.exit(f"!! zoom {k}: t0 {z['t0']} >= t1 {z['t1']}")
    if z["tipo"] == "progresivo" and not 1.03 <= float(z.get("f", 1.08)) <= 1.20:
        sys.exit(f"!! zoom {k}: f={z.get('f')} fuera de 1,03-1,20 (progresivo)")
Z = sorted(Z, key=lambda z: z["t0"])
for a, b in zip(Z, Z[1:]):
    fin = float(a["t_fin"]) if a.get("mantener") and "t_fin" in a else a["t1"]
    if b["t0"] < fin - 1e-6: sys.exit(f"!! zooms se pisan ({a['t0']}-{fin} / {b['t0']}-{b['t1']})")
# ⛔ Leandro 29-09: «en pantalla dividida NO ZOOMs. los zooms/unzooms sólo cuando es a-roll, sin fondo» → un zoom que
# pise split · PIP · b-roll de fondo · cutaway · insert full se corta (misma cobertura que huecos_broll.py)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "verificar"))
from huecos_broll import cobertura  # noqa: E402
cub = cobertura(E)
malos = [(k, z, a, b, q) for k, z in enumerate(Z) for a, b, q in cub if z["t0"] < b and z["t1"] > a]
if malos:
    sys.exit("!! zoom sobre algo que NO es a-roll solo (sólo a-roll a pantalla completa, sin fondo):\n" + "\n".join(
        f"   zoom {k} {z['t0']:.2f}-{z['t1']:.2f} s pisa {q} {a:.2f}-{b:.2f} s" for k, z, a, b, q in malos))
AV = E / "av_nosubs.mp4"; OUT = E / "av_nosubs_zoom.mp4"
# 29-09 (FOUNDER ad5): re-aplicar sobre un av_nosubs YA zoomeado doblaba el zoom → si existe el respaldo sin zoom, se
# parte SIEMPRE de él (⚠ si después cambiaste la imagen —cutaways, fondo—, borrá el respaldo antes de re-aplicar)
SRC = E / "av_nosubs_sin_zoom.mp4" if (E / "av_nosubs_sin_zoom.mp4").exists() else AV
if SRC != AV: print(f"   partiendo de {SRC.name} (respaldo sin zoom)")


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout.strip())


def y_expr(z, s):  # y0 del recorte (expresión ffmpeg en función de la escala s)
    if "cy" in z: return f"clip({int(z['cy'])}-{H}/(2*({s})),0,{H}-{H}/({s}))"
    return f"clip({float(z.get('ancla_y', 1300))}*(1-1/({s})),0,{H}-{H}/({s}))"


def persp(z, s):
    xl = f"({W}-{W}/({s}))/2"; xr = f"({W}+{W}/({s}))/2"
    y0 = y_expr(z, s); yb = f"({y0})+{H}/({s})"
    return (f"perspective=eval=frame:interpolation=cubic:x0='{xl}':y0='{y0}':x1='{xr}':y1='{y0}':"
            f"x2='{xl}':y2='{yb}':x3='{xr}':y3='{yb}'")


NV = round(dur(SRC) * FPS)


def encuadres_tramos():
    """(V7 11-10, editor de retoques) `edit/encuadres.json` [{t0,t1,escala,x,y}] (x,y = centro del video en px 1080x1920; escala 0,5-2,0)
    → [(n0, n1, escala, x, y)] en cuadros, SÓLO sobre a-roll solo: se restan split · PIP · b-roll · cutaway · insert (misma `cobertura`
    que los zooms). Sin el archivo: [] y el filtro queda idéntico al de siempre."""
    f = E / "encuadres.json"
    if not f.exists(): return []
    EN = json.loads(f.read_text(encoding="utf-8"))
    out = []
    for k, z in enumerate(sorted(EN, key=lambda z: z["t0"])):
        s, cx, cy = float(z.get("escala", 1)), float(z.get("x", W / 2)), float(z.get("y", H / 2))
        if not z["t0"] < z["t1"]: sys.exit(f"!! encuadre {k}: t0 {z['t0']} >= t1 {z['t1']}")
        if not 0.5 <= s <= 2.0: sys.exit(f"!! encuadre {k}: escala {s} fuera de 0,5-2,0")
        if abs(s - 1) < 1e-6 and abs(cx - W / 2) < 0.5 and abs(cy - H / 2) < 0.5: continue
        tr = [(float(z["t0"]), float(z["t1"]))]
        for a, b, _q in sorted(cub):          # restar la cobertura de b-roll
            tr = [p for t0, t1 in tr for p in ([(t0, t1)] if b <= t0 or a >= t1 else [(t0, min(t1, a)), (max(t0, b), t1)])]
        for t0, t1 in tr:
            n0, n1 = round(t0 * FPS), min(NV, round(t1 * FPS))
            if n1 - n0 >= 2: out.append((n0, n1, s, cx, cy))
    return out


EN = encuadres_tramos()
EXTRA = []   # (P6b) tramos «seguir» pre-renderizados: entradas 1..N del ffmpeg (sin «seguir» queda vacía → comando idéntico)


def seguir_tramo(k, z, n0, n1):
    """(P6b, ref 29 «seguimiento de camara-cara»; v2 17-11 «ZOOM = LO QUE SE DICE») el tramo [n0, n1) con el recorte que SIGUE
    la cara → mp4 en %TEMP%. Cara: `cara_traza.traza_tramo` (YuNet de zonas, suavizada por segmento entre cortes: la cara salta
    en el corte, la ESCALA no). Escala = f fija; en cada escalón de saltos_en (ya resuelto por seguir_validar) = su F mientras
    actúa. Nada por reloj. El recorte (W/S × H/S) deja la cara en `ancla` y se encierra en el cuadro. Encuadre (EN) + recorte =
    UN warp afín por plano YUV (cúbico, como el `perspective` del progresivo; sin pasar por RGB). Copia la forma del progresivo:
    el tramo vuelve al grafo con setpts en su cuadro y overlay eof_action=pass."""
    import tempfile
    import cv2
    import numpy as np
    for d in (Path(__file__).resolve().parent, Path(__file__).resolve().parent.parent / "comun"):
        if str(d) not in sys.path: sys.path.insert(0, str(d))
    import cara_traza as CT
    f = float(z.get("f", 1.16))
    ax, ay = (float(v) for v in z.get("ancla", [0.52, 0.34])); tx, ty = (float(v) for v in z.get("tol", [0.06, 0.05]))
    dentro = [c for c in CT.cortes_cuadros(E, FPS) if n0 < c < n1]
    fx, fy, crudo = CT.traza_tramo(E, SRC, n0, n1, dentro)
    S, esc = np.full(n1 - n0, f), []
    for s in z.get("saltos_en") or []:
        a, b = max(n0, round(float(s["t"]) * FPS)), min(n1, round(float(s["t1"]) * FPS))
        S[a - n0:b - n0] = float(s.get("f", f))
        esc.append(f"«{s.get('por', '(t)')}» {a / FPS:.2f}-{b / FPS:.2f} s ×{float(s.get('f', f)):.2f}")
    S = np.maximum(S, 1.0)
    print(f"   seguir {k}: «{z.get('por', '')}» entra/sale en seco en {n0 / FPS:.2f}/{n1 / FPS:.2f} s (en la palabra) · ×{f:.2f} fija"
          + (" · escalones en palabras: " + " · ".join(esc) if esc else " · sin escalones"))

    def enc(n):     # el encuadre de la etapa EN en el cuadro n: (ancho, alto, px, py) del video escalado sobre el negro
        for a, b, s, cx, cy in EN:
            if a <= n < b:
                we, he = int(round(W * s / 2)) * 2, int(round(H * s / 2)) * 2
                return we, he, int(round(cx - we / 2)), int(round(cy - he / 2))
        return W, H, 0, 0
    X0, Y0 = np.empty(n1 - n0), np.empty(n1 - n0)
    for i in range(n1 - n0):
        we, he, px, py = enc(n0 + i)
        cw, ch = W / S[i], H / S[i]
        if np.isnan(fx[i]):     # segmento sin cara: x centrado, y anclado en el cuello como el seco
            X0[i], Y0[i] = (W - cw) / 2, min(max(1300 * (1 - 1 / S[i]), 0), H - ch)
        else:
            X0[i] = min(max(px + fx[i] * we / W - ax * cw, 0), W - cw)
            Y0[i] = min(max(py + fy[i] * he / H - ay * ch, 0), H - ch)
    if np.isnan(fx).any():
        print(f"   ⚠ seguir {k}: {int(np.isnan(fx).sum())} cuadro(s) sin cara en la traza → recorte centrado (no sigue)")
    dev = []
    for i in np.nonzero(~np.isnan(fx))[0]:     # dónde queda la cara (traza) en el cuadro de salida: control contra el ancla
        we, he, px, py = enc(n0 + i)
        dev.append((abs((px + fx[i] * we / W - X0[i]) * S[i] / W - ax), abs((py + fy[i] * he / H - Y0[i]) * S[i] / H - ay)))
    if dev:
        dx, dy = max(d[0] for d in dev), max(d[1] for d in dev)
        mal = sum(d[0] > tx or d[1] > ty for d in dev)
        print(f"   seguir {k}: escala {S.min():.3f}-{S.max():.3f} · traza en {len(dentro) + 1} segmento(s) (cortes) · "
              f"{len(crudo)} muestras con cara · cara vs ancla máx x {dx * 100:.1f} % y {dy * 100:.1f} % (tol {tx * 100:.0f}/{ty * 100:.0f} %)"
              + (f" · ⚠ {mal} cuadro(s) fuera de tolerancia: no hay cuadro para recortar (subí f o mové el ancla)" if mal else ""))
    d = Path(tempfile.mkdtemp(prefix="zoom_seguir_")); out = d / f"seguir{k}.mp4"
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(SRC), "-vf", f"trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS",
                           "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"],
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "10", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)],
                          stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    ny, nc, i = W * H, W * H // 4, 0
    fl = cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP
    while i < n1 - n0:
        b = rd.stdout.read(ny + 2 * nc)
        if len(b) < ny + 2 * nc: break
        we, he, px, py = enc(n0 + i)
        Ax, Ay = W / (we * S[i]), H / (he * S[i])
        Bx, By = (X0[i] - px) * W / we, (Y0[i] - py) * H / he
        a = np.frombuffer(b, np.uint8)
        y = cv2.warpAffine(a[:ny].reshape(H, W), np.float32([[Ax, 0, Ax / 2 + Bx - 0.5], [0, Ay, Ay / 2 + By - 0.5]]), (W, H),
                           flags=fl, borderMode=cv2.BORDER_CONSTANT, borderValue=16)
        mc = np.float32([[Ax, 0, Ax / 2 + Bx / 2 - 0.5], [0, Ay, Ay / 2 + By / 2 - 0.5]])
        uv = [cv2.warpAffine(a[ny + q * nc:ny + (q + 1) * nc].reshape(H // 2, W // 2), mc, (W // 2, H // 2), flags=fl,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=128) for q in (0, 1)]
        wr.stdin.write(y.tobytes() + uv[0].tobytes() + uv[1].tobytes())
        i += 1
    rd.stdout.close(); rd.wait(); wr.stdin.close(); wr.wait()
    if wr.returncode or i < n1 - n0:
        shutil.rmtree(d, ignore_errors=True)
        sys.exit(f"!! zoom {k} (seguir): pre-render falló ({i}/{n1 - n0} cuadros, ffmpeg rc {wr.returncode})")
    return out


src0 = "[0:v]"
fc = []
if EN:
    fc.append(f"[0:v]split={len(EN) + 1}" + "".join(f"[e{k}]" for k in range(len(EN) + 1)))
    prev_e = "[e0]"
    for k, (n0, n1, s, cx, cy) in enumerate(EN):
        w, h = int(round(W * s / 2)) * 2, int(round(H * s / 2)) * 2
        px, py = int(round(cx - w / 2)), int(round(cy - h / 2))
        # el video escalado se pega sobre NEGRO (escala < 1 deja borde negro; > 1 se recorta solo) y ese cuadro tapa al original
        fc.append(f"[e{k + 1}]trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos,setsar=1[q{k}]")
        fc.append(f"color=c=black:s={W}x{H}:r={FPS}:d={(n1 - n0) / FPS:.4f}[bk{k}]")
        fc.append(f"[bk{k}][q{k}]overlay={px}:{py}:shortest=1,setsar=1,setpts=PTS+{n0 / FPS:.6f}/TB[c{k}]")
        fc.append(f"{prev_e}[c{k}]overlay=0:0:eof_action=pass[n{k}]")
        prev_e = f"[n{k}]"
    src0 = prev_e
    fc_enc, src_enc = list(fc), prev_e         # sólo la etapa de encuadre (se repite sobre la base sin b-roll, abajo)
    print(f"   {len(EN)} tramo(s) de encuadre (sólo a-roll; b-roll/split/insert quedan como están)")
fc.append(f"{src0}split={len(Z) + 1}" + "".join(f"[s{k}]" for k in range(len(Z) + 1)))
prev = "[s0]"
for k, z in enumerate(Z):
    f = float(z.get("f", 1.08))
    if z["tipo"] == "seguir":   # (P6b) el tramo se pre-renderiza (recorte por cuadro desde la traza) y entra como otra entrada
        n0, n1 = round(z["t0"] * FPS), min(NV, round(z["t1"] * FPS))
        EXTRA.append(seguir_tramo(k, z, n0, n1))
        fc.append(f"[s{k + 1}]nullsink")
        fc.append(f"[{len(EXTRA)}:v]settb=1/{FPS},setpts=N+{n0},setsar=1[z{k}]")
        fc.append(f"{prev}[z{k}]overlay=0:0:eof_action=pass[o{k}]")
        prev = f"[o{k}]"
        continue
    if z["tipo"] == "seco":
        if not 1.0 < f <= 1.2: sys.exit(f"!! zoom {k}: f={f} fuera de 1,0-1,2")
        w, h = int(round(W / f / 2)) * 2, int(round(H / f / 2)) * 2
        # 29-09 (ad3): el zoom se ANCLA en el cuello (`ancla_y`, default 1300): esa línea queda en su lugar y la cabeza crece
        # hacia arriba — si no, el cuello bajaba ~60 px y pisaba el subtítulo. `cy` (centro del recorte) lo pisa a mano.
        if "cy" in z:
            cy = int(z["cy"]); y = max(0, min(H - h, cy - h // 2))
        else:
            y = max(0, min(H - h, int(round(float(z.get("ancla_y", 1300)) * (1 - 1 / f)))))
        x = (W - w) // 2
        a, b = (round(z["t0"] * FPS) - 0.5) / FPS, (round(z["t1"] * FPS) - 0.5) / FPS   # a la grilla de cuadros
        fc.append(f"[s{k + 1}]crop={w}:{h}:{x}:{y},scale={W}:{H}:flags=lanczos,setsar=1[z{k}]")
        fc.append(f"{prev}[z{k}]overlay=0:0:enable='between(t,{a:.4f},{b:.4f})'[o{k}]")
        prev = f"[o{k}]"
        continue
    n0, n1 = round(z["t0"] * FPS), round(z["t1"] * FPS)
    n2 = min(NV, round(float(z.get("t_fin", NV / FPS)) * FPS)) if z.get("mantener") else n1
    p = f"min(in/{max(n1 - n0 - 1, 1)},1)"
    if z.get("dir", "in") == "out": S = f"({f:.5f}-{f - 1:.5f}*(0.5-0.5*cos(PI*{p})))"
    else: S = f"(1+{f - 1:.5f}*(0.5-0.5*cos(PI*{p})))"
    fc.append(f"[s{k + 1}]trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS,{persp(z, S)},setsar=1,"
              f"setpts=PTS+{n0 / FPS:.6f}/TB[z{k}]")
    fc.append(f"{prev}[z{k}]overlay=0:0:eof_action=pass[o{k}]")
    prev = f"[o{k}]"
    if n2 > n1 and z.get("dir", "in") == "in":
        fc.append(f"[s{k + 1}]trim=start_frame={n1}:end_frame={n2},setpts=PTS-STARTPTS,{persp(z, repr(f))},setsar=1,"
                  f"setpts=PTS+{n1 / FPS:.6f}/TB[h{k}]")
        fc.append(f"{prev}[h{k}]overlay=0:0:eof_action=pass[oh{k}]")
        prev = f"[oh{k}]"
FS = E / "_zoom_filter.txt"; FS.write_text(";\n".join(fc), encoding="utf-8")
cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(SRC), *[a for p in EXTRA for a in ("-i", str(p))],
       "-filter_complex_script", str(FS), "-map", prev, "-map", "0:a?", "-frames:v", str(NV),
       "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "copy", str(OUT)]
t_ini = time.time()
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
for p in EXTRA: shutil.rmtree(p.parent, ignore_errors=True)
if r.returncode: sys.exit("ffmpeg falló:\n" + r.stderr[-2000:])
FS.unlink(missing_ok=True)
print(f"   {len(Z)} zoom(s) → {OUT.name} · {dur(OUT):.3f} s (original {dur(SRC):.3f} s) · render {time.time() - t_ini:.1f} s")
if aplicar:
    bk = E / "av_nosubs_sin_zoom.mp4"
    if not bk.exists(): shutil.copy2(AV, bk)
    shutil.copy2(OUT, AV)
    (E / "zooms.json").write_text(json.dumps(Z, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   aplicado: av_nosubs.mp4 (original en {bk.name}; zooms en edit/zooms.json)")
    # (V7) los controles que comparan el entregable contra la base a-roll SIN b-roll (bordes_broll · texto_vs_cara_final) necesitan esa
    # base con el MISMO encuadre; si no, el a-roll encuadrado les parece b-roll. Se rehace aquí (o se borra si ya no hay encuadres).
    PRE, PRE_ENC = E / "av_nosubs_prebroll.mp4", E / "av_nosubs_prebroll_enc.mp4"
    PRE_ENC.unlink(missing_ok=True)
    if EN and PRE.exists():
        FS2 = E / "_zoom_filter_pre.txt"; FS2.write_text(";\n".join(fc_enc), encoding="utf-8")
        r2 = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(PRE), "-filter_complex_script", str(FS2), "-map", src_enc, "-an",
                             "-frames:v", str(NV), "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS),
                             str(PRE_ENC)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        FS2.unlink(missing_ok=True)
        if r2.returncode: PRE_ENC.unlink(missing_ok=True); sys.exit("ffmpeg (base con encuadre) falló:\n" + r2.stderr[-2000:])
        print(f"   base sin b-roll con el mismo encuadre → {PRE_ENC.name} (para bordes_broll / texto_vs_cara_final)")
