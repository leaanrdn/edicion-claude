# -*- coding: utf-8 -*-
"""edicion_vs_referencia.py — GATE: ¿la EDICIÓN del entregable es la de SU referencia? (03-10, RETRO 02-10 E1-E3)

    python scripts/verificar/edicion_vs_referencia.py <entregable.mp4> <TANDA> <ref> [--pieza adN] [--json out.json]

Mide EN EL ENTREGABLE (ffmpeg + numpy + OCR RapidOCR en CPU; sin Claude, sin Gemini, sin modelo de visión):
  · cortes y su tipo (`limites_plano.detectar`, sin TransNet) y nº de LUCES/transiciones (`transiciones_video`)
  · tramos PERSONA SOLA / A-ROLL + capa (split, insert) / B-ROLL sin a-roll: cada muestra (4/s) se compara por
    histograma HSV contra las tomas de a-roll de la pieza (`edit/job.json` → `takes`; con `storyboard.json` = VO
    sobre b-roll, no hay a-roll) en dos bandas: arriba (22-55 %) y abajo (63-71 % + 80-95 %, esquivando el sub)
  · largo de cada b-roll · formato del primer plano · carteles (OCR: nº y texto; el del hook contra el TEXTO HOOK
    del guión) · altura y MAYÚSCULAS del subtítulo por tramo · textos del endcard
y compara con la referencia (verdad v2 > análisis local; `estructura_referencia.py`). La ESTRUCTURA se compara por
CONTENIDO: el tiempo de la ref pasa a nuestro tiempo por el mapeo oración↔oración del guión (no por % del video).
Una línea por diferencia: OK · AVISO (no corta) · ROJO (no se entrega) · DECLARADA (motivo en
`<pieza>/edit/diferencias_declaradas.json`: {"luces": "motivo", "tramos": "…"}; claves: cortes luces persona_sola
tramos largo_broll primer_plano carteles cartel_hook subtitulo subtitulo_mayus endcard).
Sale 0 = VERDE, 1 = ROJO, 2 = no se pudo medir. Corre con `.venv-voz` (se re-lanza solo si falta cv2).
Validación 03-10: `FINAL CLAUDE/R68-ad1.mp4` (01-10, 11 luces, b-rolls repartidos) → ROJO; `R68-ad2.mp4` → ver TOOLING.
"""
import difflib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = EDIC.parent
VENV = EDIC / ".venv-voz" / "Scripts" / "python.exe"
os.environ["OCR_GPU"] = "0"            # CPU: la GPU la usan otros agentes
os.environ.setdefault("HF_HUB_OFFLINE", "1")
try:
    import cv2  # noqa: F401
except ImportError:
    if VENV.exists() and Path(sys.executable).resolve() != VENV.resolve():
        sys.exit(subprocess.run([str(VENV), str(Path(__file__).resolve()), *sys.argv[1:]],
                                env=dict(os.environ, PYTHONUTF8="1")).returncode)
    print("FALTA cv2: correr con .venv-voz/Scripts/python.exe")
    sys.exit(2)
import cv2  # noqa: E402
import numpy as np  # noqa: E402

for _p in (str(AQUI), str(EDIC / "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import estructura_referencia as er  # noqa: E402

FPS_M = 4.0
W, H = 90, 160
UMBRAL = 0.42           # Bhattacharyya: misma escena ≈ 0,1-0,3; otra ≈ 0,5-0,9 (calibrado en R68-ad1 03-10)
TOL = {"persona_sola": 0.15, "tramos": 0.20, "sub_y": 0.05, "sub_frac": 0.70, "largo": 0.5, "cortes": 2.5}
ETIQUETA = re.compile(r"^(labs|suplement\w*|equilibri\w*|descan\w*|oidos|industri\w*|argentin\w*|liquid\w*|aliment\w*|mentra|ml)$")
CLASE = {"persona_sola": "PERSONA SOLA", "capa": "A-ROLL + capa (split/insert)", "broll": "B-ROLL sin a-roll", "placa": "ENDCARD"}


def _f(x):
    return f"{x:.1f}".replace(".", ",")


def frames(video, fps=None, n_max=None):
    vf = (f"fps={fps}," if fps else "") + f"scale={W}:{H}:flags=area,format=rgb24"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf", vf, "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    out, sz = [], W * H * 3
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz or (n_max and len(out) >= n_max):
            break
        out.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    p.stdout.close()
    p.wait()
    return out


BANDAS = {"arriba": [(0.22, 0.55)], "abajo": [(0.63, 0.71), (0.80, 0.95)]}


def hists(fr):
    hsv = cv2.cvtColor(fr, cv2.COLOR_RGB2HSV)
    out = {}
    for k, bs in BANDAS.items():
        reg = np.concatenate([hsv[int(a * H):int(b * H)] for a, b in bs], axis=0)
        h = cv2.calcHist([reg], [0, 1, 2], None, [12, 6, 4], [0, 180, 0, 256, 0, 256])
        out[k] = cv2.normalize(h, h).flatten()
    return out


def zooms(fr):
    yield fr
    for z in (1.15, 1.3):
        h2, w2 = int(H / z), int(W / z)
        y0, x0 = (H - h2) // 2, (W - w2) // 2
        yield cv2.resize(np.ascontiguousarray(fr[y0:y0 + h2, x0:x0 + w2]), (W, H), interpolation=cv2.INTER_AREA)


def tomas_aroll(pdir):
    # slideshow sin voz (04-10, R68-ad7): no hay a-roll; sin esto caía al «todo .mp4 de la pieza» y tomaba los
    # b-rolls generados como tomas → 87 % «persona sola» y 3 ROJOS falsos de estructura.
    if (pdir / "storyboard.json").exists() or (pdir / "slideshow.json").exists():
        return None
    job = pdir / "edit" / "job.json"
    out = []
    if job.exists():
        j = json.loads(job.read_text(encoding="utf-8"))
        cd = Path(j.get("root") or pdir) / (j.get("clips_dir") or ".")
        nombres = {t.get("m") for t in j.get("takes", []) if t.get("m")}
        if cd.exists():
            out = [f for f in cd.iterdir() if f.stem in nombres and f.suffix.lower() in (".mp4", ".mov")]
    if not out and pdir.exists():
        out = [f for f in pdir.iterdir() if f.suffix.lower() in (".mp4", ".mov")]
    return out


def clasificar(video, tomas):
    """-> (ts, clases[str], dist) por muestra a FPS_M."""
    fr = frames(video, FPS_M)
    ts = [i / FPS_M for i in range(len(fr))]
    if not tomas:
        return ts, ["broll"] * len(fr), None
    refs = []
    for t in tomas:
        for x in frames(t, 0.5, 6):
            refs += [hists(z) for z in zooms(x)]
    cl, dist = [], []
    for x in fr:
        h = hists(x)
        d = {k: min(cv2.compareHist(h[k], r[k], cv2.HISTCMP_BHATTACHARYYA) for r in refs) for k in h}
        arr, aba = d["arriba"] < UMBRAL, d["abajo"] < UMBRAL
        cl.append("persona_sola" if arr and aba else ("capa" if arr or aba else "broll"))
        dist.append(d)
    # suavizado: moda en ventana de 3 muestras
    sm = [max(set(cl[max(0, i - 1):i + 2]), key=cl[max(0, i - 1):i + 2].count) for i in range(len(cl))]
    return ts, sm, dist


def segmentos(ts, cl, dur, minimo=0.5):
    seg = []
    for t, c in zip(ts, cl):
        if seg and seg[-1]["c"] == c:
            seg[-1]["t1"] = t + 1 / FPS_M
        else:
            seg.append({"c": c, "t0": t, "t1": t + 1 / FPS_M})
    i = 1
    while i < len(seg) - 1:      # tramos < minimo se funden con el vecino
        if seg[i]["t1"] - seg[i]["t0"] < minimo:
            seg[i - 1]["t1"] = seg[i]["t1"]
            del seg[i]
            if seg[i - 1]["c"] == seg[i]["c"]:
                seg[i - 1]["t1"] = seg[i]["t1"]
                del seg[i]
            continue
        i += 1
    if len(seg) > 1 and seg[0]["t1"] - seg[0]["t0"] < minimo:      # 1er tramo de 0,2 s (cartel entrando) = ruido
        seg[1]["t0"] = seg[0]["t0"]
        del seg[0]
    if seg:
        seg[-1]["t1"] = min(seg[-1]["t1"], dur)
    return seg


def ocr(video, planos):
    """`planos` = tramos entre cortes medidos: con ellos `texto_en_video` separa el texto PEGADO al plano (etiqueta del
    frasco, cartel de un b-roll) de los carteles de edición (sin ellos, R68-ad1 contaba la etiqueta como cartel)."""
    import texto_en_video as tev
    lineas, d, _ = tev.ocr_video(str(video), 2.0, planos, None)
    return tev.analizar(lineas, d, planos, 0.5), lineas


def es_cartel(o, vocab, y_sub):
    """Cartel de EDICIÓN legible: ≥ 2 palabras, la mitad (≥3 letras) en el vocabulario del guión/doc de la tanda (un
    cartel nuestro sale del texto del cliente; la etiqueta del frasco en movimiento sale como «CIOOS DESCONEO»,
    «LIQUIGO») y fuera de la banda del subtítulo (una línea de sub mal agrupada no es cartel). Medido R68-ad2 03-10."""
    pal = re.findall(r"[^\W\d_]{2,}", er._norm(o.get("texto", "")))
    largas = [w for w in pal if len(w) >= 3]
    if len(pal) < 2 or (largas and sum(w in vocab for w in largas) / len(largas) < 0.5):
        return False
    if largas and sum(bool(ETIQUETA.match(w)) for w in largas) / len(largas) >= 0.4:
        return False            # etiqueta del frasco Mentra («LABS … OIDOS EQUILIBRIO»): texto del plano, no cartel
    caja = o.get("caja") or []
    return not (y_sub and len(caja) == 4 and abs((caja[1] + caja[3]) / 2 - y_sub) < 0.05)


def dur_de(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def declaradas(pdir):
    p = pdir / "edit" / "diferencias_declaradas.json"
    if not p.exists():
        return {}
    d = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(d, dict) and "diferencias" in d:
        d = {x.get("clave"): x.get("motivo") for x in d["diferencias"]}
    return {k: v for k, v in (d or {}).items() if k and isinstance(v, str) and v.strip()}


def main():
    a = sys.argv[1:]
    sys.stdout.reconfigure(encoding="utf-8")
    opt = {}
    for k in ("--pieza", "--json"):
        if k in a:
            i = a.index(k)
            opt[k] = a[i + 1]
            del a[i:i + 2]
    debug = "--debug" in a
    a = [x for x in a if x != "--debug"]
    if len(a) < 3:
        print(__doc__)
        return 2
    video, T, ref = Path(a[0]), a[1], Path(a[2]).stem
    tdir = er.tdir_de(T)
    m = re.match(rf"{re.escape(tdir.name)}-([^-]+?)(?:-PROVISORIO)?$", video.stem)
    pieza = opt.get("--pieza") or (m.group(1) if m else (video.parents[1].name if video.parent.name == "edit" else None))
    if not video.exists() or not pieza:
        print(f"no encuentro el entregable o la pieza ({video}; usar --pieza)")
        return 2
    pdir = tdir / pieza
    R = er.cargar(T, ref)
    if not R:
        print(f"sin verdad ni análisis de {ref}")
        return 2
    s = er.resumen(R)
    bl, hook, md = er.guion_pieza(T, pieza)
    mapa = er.Mapa(R["words"], bl)
    dur = dur_de(video)
    decl = declaradas(pdir)
    # ⛔ TRAMO (coordinador 03-10): la pieza puede replicar sólo una PARTE de la ref (R68-c1 ~68 s ↔ jj1 0-66,2 s de
    # 333 s). Proporciones, estructura, largo de b-roll, luces y carteles se miden SÓLO en ese tramo.
    tr0, tr1, motivo_tr, parcial = er.tramo_replicado(R, s, pdir)
    if parcial:
        s = er.resumen_tramo(s, tr0, tr1)
        mapa.set_lineal(tr0, tr1)
    voz_tr = (tr1 - tr0) if parcial else ((R["words"][-1]["end"] - R["words"][0]["start"]) if R["words"] else s["dur"])
    factor = dur / max(voz_tr, 0.1)          # el mismo del DESCANSO VISUAL: nuestro tiempo / tiempo de la ref
    tramo_txt = (f"tramo ref {_f(tr0)}-{_f(tr1)} s ↔ pieza 0-{_f(dur)} s (×{str(round(factor, 2)).replace('.', ',')}; "
                 f"{motivo_tr}; mapa {'LINEAL' if parcial else 'por contenido del guión'})")
    res = []

    def linea(clave, ok, txt, aviso=False):
        est = "OK" if ok else ("DECLARADA" if clave in decl else ("AVISO" if aviso else "ROJO"))
        res.append({"clave": clave, "estado": est, "detalle": txt + (f" — motivo: {decl[clave]}" if est == "DECLARADA" else "")})

    # ---- cortes y luces
    import limites_plano as lp
    Rg = lp.rasgos(str(video), con_tn=False)
    lims = lp.detectar(str(video), R=Rg)
    luces = [x for x in Rg["tv"]["transiciones"] if x["tipo"] in ("luz", "barra_luz") and x["t"] > 1.0]
    otras = [x for x in Rg["tv"]["transiciones"] if x["tipo"] not in ("luz", "barra_luz") and x["t"] > 1.0]
    n_ref_l = len(s["luces"])
    voz_ref = (R["words"][-1]["end"] - R["words"][0]["start"]) if R["words"] else s["dur"]
    if n_ref_l == 0:
        linea("luces", len(luces) <= 1, f"luces: {len(luces)} en el entregable contra 0 de la ref"
              + ("" if len(luces) <= 1 else f" ({', '.join(_f(x['t']) for x in luces[:12])} s) → cortes SECOS: `fx --every 0 --solo-apertura`"))
    else:
        linea("luces", abs(len(luces) - n_ref_l) <= max(1, n_ref_l // 2),
              f"luces: {len(luces)} contra {n_ref_l} de la ref ({', '.join(_f(x['t']) for x in s['luces'])} s ref)")
    tipos = {}
    for x in lims:
        tipos[x["tipo"]] = tipos.get(x["tipo"], 0) + 1
    # densidad de cortes donde la ref corta: planos de la ref en su tramo con cortes (hasta su último cambio de plano)
    pl = s["planos"]
    ult = pl[-2]["t1"] if len(pl) > 1 else s["dur"]
    dens_ref = (len(pl) - 1) / max(ult, 1) * 60
    dens = len(lims) / dur * 60
    rz = dens / max(dens_ref, 0.1)
    linea("cortes", 1 / TOL["cortes"] <= rz <= TOL["cortes"],
          f"cortes: {len(lims)} ({', '.join(f'{k} {v}' for k, v in tipos.items())}) = {_f(dens)}/min contra {_f(dens_ref)}/min de la ref "
          f"(sus {len(pl) - 1} cambios de plano hasta {_f(ult)} s)" + (f"; otras transiciones medidas: {len(otras)}" if otras else ""), aviso=True)
    # ---- estructura
    tomas = tomas_aroll(pdir)
    ts, cl, dist = clasificar(video, tomas)
    seg = segmentos(ts, cl, dur)
    if debug and dist:
        q = np.percentile([d["arriba"] for d in dist], [5, 25, 50, 75, 95])
        print("debug dist arriba p5-p95", np.round(q, 2), "abajo", np.round(np.percentile([d["abajo"] for d in dist], [5, 25, 50, 75, 95]), 2))
        print("debug tramos", [(round(x["t0"], 1), round(x["t1"], 1), x["c"]) for x in seg])
    sola = sum(x["t1"] - x["t0"] for x in seg if x["c"] == "persona_sola") / dur
    linea("persona_sola", abs(sola - s["pct_sola"]) <= TOL["persona_sola"],
          f"persona sola: {round(sola * 100)} % del entregable contra {round(s['pct_sola'] * 100)} % de la ref"
          + ("" if tomas is not None else " (VO sobre b-roll: sin a-roll)"))
    # esperado en NUESTRO tiempo: t nuestro -> fracción del guión -> t de la ref (mapeo inverso) -> clase del plano
    cola = min(max(s["dur"] - (R["words"][-1]["end"] if R["words"] else s["dur"]), 0), 3.0)
    s1 = max(dur - cola, 1.0)
    grid = np.arange(tr0, tr1, 0.1)
    fr_ref = np.array([mapa.frac(t) if mapa.ok else t / s["dur"] for t in grid])

    def clase_ref(t_nuestro):
        if t_nuestro >= s1 and s["placas"]:
            return "placa"
        f = min(t_nuestro / s1, 1.0)
        tr = float(np.interp(f, fr_ref, grid))
        p = next((p for p in pl if p["t0"] <= tr < p["t1"]), pl[-1])
        return p["_modo"]
    malos, b_donde_sola, sola_donde_b = [], 0.0, 0.0
    for t, c in zip(ts, cl):
        e = clase_ref(t)
        es_b, ref_b = c in ("broll", "capa"), e in ("broll", "capa")
        if es_b and e == "persona_sola":
            b_donde_sola += 1 / FPS_M
            malos.append((t, "b-roll donde la ref tiene PERSONA SOLA"))
        elif c == "persona_sola" and ref_b:
            sola_donde_b += 1 / FPS_M
            malos.append((t, "persona sola donde la ref tiene B-ROLL"))
    fr_mal = (b_donde_sola + sola_donde_b) / dur
    tramos_mal = []
    for t, why in malos:
        if tramos_mal and tramos_mal[-1][2] == why and t - tramos_mal[-1][1] <= 0.6:
            tramos_mal[-1][1] = t + 1 / FPS_M
        else:
            tramos_mal.append([t, t + 1 / FPS_M, why])
    tramos_mal = [x for x in tramos_mal if x[1] - x[0] >= 0.75]
    det = "; ".join(f"{_f(x[0])}-{_f(x[1])} s {x[2]}" for x in tramos_mal[:6]) + (" …" if len(tramos_mal) > 6 else "")
    linea("tramos", fr_mal <= TOL["tramos"],
          f"tramos: {round(fr_mal * 100)} % del entregable no sigue la estructura de la ref (b-roll donde va persona sola "
          f"{_f(b_donde_sola)} s · persona sola donde va b-roll {_f(sola_donde_b)} s; mapeo por "
          f"{'tramo lineal' if parcial else ('contenido del guión' if mapa.ok else '% del video (sin guión/transcripción)')})" + (f": {det}" if det else ""))
    # largo de b-roll
    bs = sorted(x["t1"] - x["t0"] for x in seg if x["c"] in ("broll", "capa"))
    if tomas is None:          # VO: cada corte es un plano nuevo
        cortes = [0.0] + [x["t"] for x in lims] + [dur]
        bs = sorted(b - a2 for a2, b in zip(cortes, cortes[1:]) if b - a2 > 0.2)
    if bs and s["largo_med"]:
        med = bs[len(bs) // 2]
        esp = s["largo_med"] * min(factor, 1.0)      # VO más corto → los planos de la ref se achican con el factor
        linea("largo_broll", med >= TOL["largo"] * esp or esp < 1.5,
              f"largo de b-roll: mediana {_f(med)} s (n={len(bs)}, máx {_f(bs[-1])}) contra {_f(esp)} s de la ref en el tramo"
              + (f" ({_f(s['largo_med'])} s × {str(round(factor, 2)).replace('.', ',')})" if factor < 1 else ""))
    # primer plano
    c0 = seg[0]["c"] if seg else "?"
    e0 = pl[0]["_modo"] if pl else "?"
    linea("primer_plano", c0 == e0 or {c0, e0} <= {"broll", "capa"} and tomas is None,
          f"primer plano: {er.MODO_ROT.get(c0, c0)} contra {er.MODO_ROT.get(e0, e0)} de la ref "
          f"({(pl[0].get('composicion') or 'full')}, {(pl[0].get('desc') or '')[:50]})")
    # ---- textos (OCR)
    cortes_t = [0.0] + [x["t"] for x in lims] + [dur]
    tx, lineas = ocr(video, [{"t0": a2, "t1": b} for a2, b in zip(cortes_t, cortes_t[1:]) if b - a2 > 0.1])
    # endcard nuestro = desde el último corte SECO de la ventana final (sus textos son de la placa, no carteles)
    ec0 = dur
    if s["placas"]:
        pdur = s["placas"][-1]["t1"] - s["placas"][-1]["t0"]
        cand = [x["t"] for x in lims if x["tipo"] == "seco" and x["t"] >= dur - max(4.0, 2 * pdur + 1)]
        ec0 = cand[-1] if cand else s1
    ecfg_p = {}
    if (tdir / "_edicion.json").exists():
        ecfg_p = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8")).get(pieza, {})
    vocab = set(re.findall(r"[^\W\d_]{3,}", er._norm(md + " " + json.dumps(ecfg_p, ensure_ascii=False) + " " + (hook or ""))))
    y_sub = (tx.get("subtitulo") or {}).get("y_centro")
    crudos = tx.get("overlays") or []
    ovs = [o for o in crudos if o["t0"] < ec0 - 0.3 and es_cartel(o, vocab, y_sub)]
    if debug:
        print("debug overlays OCR:", [(round(o["t0"], 1), round(o["t1"], 1), [round(c, 2) for c in o.get("caja") or []], o.get("texto", "")[:40],
                                       o in ovs) for o in crudos], "endcard desde", round(ec0, 2))
    hook_ref = any(o["t0"] < 1.5 for o in s["carteles"])
    # 24-10 (Leandro, REFORMAS chat 6): «en una réplica se replica el video, nada más». El TEXTO HOOK del doc va como cartel
    # SÓLO si la referencia tiene cartel al arranque; sin cartel en la ref no se suma a los esperados ni se exige
    # (antes: +1 esperado y `cartel_hook` ROJO aunque la ref arrancara sin texto; sombra R75-H19 ad1, parecido 0,35).
    esperado = len(s["carteles"])
    # un cartel de 2-3 renglones sale como overlays separados que empiezan juntos: se agrupan por inicio (±0,6 s)
    grupos = []
    for o in sorted(ovs, key=lambda o: o["t0"]):
        if grupos and abs(o["t0"] - grupos[-1][0]["t0"]) <= 0.6:
            grupos[-1].append(o)
        else:
            grupos.append([o])
    txt_g = [" ".join(o.get("texto", "") for o in g) for g in grupos]
    linea("carteles", abs(len(grupos) - esperado) <= 1,
          f"carteles: {len(grupos)} en el entregable contra {esperado} esperados (los de la ref)"
          + (": " + " · ".join(f"{_f(g[0]['t0'])} s «{t[:50]}»" for g, t in zip(grupos, txt_g)) if grupos else ""))
    if hook and not hook_ref:
        linea("cartel_hook", True, "cartel del hook: la ref arranca SIN cartel → no se exige el TEXTO HOOK (réplica = el video, nada más)")
    elif hook:
        ini = " ".join(t for g, t in zip(grupos, txt_g) if g[0]["t0"] < 3.0)
        ini = ini or " ".join(l["txt"] for l in lineas if l["t"] < 3.0)
        r = difflib.SequenceMatcher(None, er._norm(hook), er._norm(ini)).ratio() if ini else 0.0
        linea("cartel_hook", r >= 0.6, f"cartel del hook: parecido {r:.2f} con el TEXTO HOOK «{hook[:70]}» (OCR 0-3 s: «{ini[:70]}»)")
    st, sr = tx.get("subtitulo") or {}, s["sub"]
    if sr.get("hay") and st.get("hay") and sr.get("y_centro") is not None:
        trs = st.get("tramos") or []
        tot = sum(x["t1"] - x["t0"] for x in trs) or 1
        en = sum(x["t1"] - x["t0"] for x in trs if abs(x["y"] - sr["y_centro"]) <= TOL["sub_y"]) / tot
        fuera = [x for x in trs if abs(x["y"] - sr["y_centro"]) > TOL["sub_y"]]
        linea("subtitulo", en >= TOL["sub_frac"] if sr.get("altura_fija") else abs(st["y_centro"] - sr["y_centro"]) <= 0.08,
              f"subtítulo: y {str(st['y_centro']).replace('.', ',')} ({round(en * 100)} % del tiempo a la altura de la ref) contra "
              f"y {str(sr['y_centro']).replace('.', ',')} {'FIJA' if sr.get('altura_fija') else ''} de la ref"
              + (" · fuera: " + " · ".join(f"{_f(x['t0'])}-{_f(x['t1'])} y {x['y']}" for x in fuera[:4]) if fuera else ""))
        if sr.get("mayusculas") is not None and st.get("mayusculas") is not None:
            linea("subtitulo_mayus", bool(sr["mayusculas"]) == bool(st["mayusculas"]),
                  f"subtítulo en MAYÚSCULAS: {'sí' if st['mayusculas'] else 'no'} contra {'sí' if sr['mayusculas'] else 'no'} de la ref "
                  f"(ref: {sr.get('estilo')} → {er.estilo_motor(sr)})")
    elif sr.get("hay") and not st.get("hay"):
        linea("subtitulo", False, "subtítulo: el OCR no encontró subtítulo y la ref lo tiene")
    if s["placas"]:
        ysub = st.get("y_centro") or -1
        fin = {l["txt"] for l in lineas if l["t"] >= min(ec0, dur - 2.6) and abs((l["y0"] + l["y1"]) / 2 - ysub) > 0.06}
        linea("endcard", len(fin) >= 2, f"endcard (desde {_f(ec0)} s): {len(fin)} textos fuera del subtítulo"
              + (f" («{' · '.join(sorted(fin)[:4])[:90]}»)" if fin else "") + " — la ref cierra con una PLACA con textos", aviso=True)
    # ---- salida
    rojos = [x for x in res if x["estado"] == "ROJO"]
    print(f"== edicion_vs_referencia · {video.name} ({_f(dur)} s) contra {ref} · {R['fuente']}")
    print(f"   {tramo_txt}")
    print(f"   tramos medidos: " + " · ".join(f"{_f(x['t0'])}-{_f(x['t1'])} {x['c']}" for x in seg[:14]) + (" …" if len(seg) > 14 else ""))
    for x in res:
        print(f"{x['estado']:9s} {x['detalle']}")
    print(("ROJO (%d) — no se entrega: corregir, o declarar la diferencia con su motivo en `%s`" % (len(rojos), pdir / "edit" / "diferencias_declaradas.json"))
          if rojos else "VERDE")
    if opt.get("--json"):
        Path(opt["--json"]).write_text(json.dumps({"video": str(video), "ref": ref, "dur": dur, "resultado": res,
                                                   "tramos": seg, "luces": luces, "limites": [x["t"] for x in lims]},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if rojos else 0


if __name__ == "__main__":
    sys.exit(main())
