# -*- coding: utf-8 -*-
"""quitar_tramo.py — «sacar un tramo de una toma» de una pieza FOUNDER YA COMPUESTA, en UN comando (C2, 01-10).

    python scripts/componer/quitar_tramo.py <PROYECTO> <adN> <toma> <t0> <t1> [--dry] [opciones]

  <toma> = el "m" del take en edit/job.json (p. ej. 03) · t0 t1 = SEGUNDOS DEL CLIP crudo a sacar (tiempo del clip,
  el mismo que `removed` del job y que `intentos_repetidos.py`, que es quien PROPONE el tramo: queda siempre el ÚLTIMO
  intento de la frase). Antes se hacía a mano (agente, 14-21 min, 35-50 pasos; R2-GON ad5/ad6 01-10).

Qué hace (en este orden; cada paso se mide y va a <tanda>/_logs/<adN>_quitar_<paso>.log):
  1 respaldo   edit/_old/pre-quitar-<fecha-hora>/ (job, timeline, compose, split, zooms, _broll_extra, transcript de la
               toma, _edicion.json, _PRESETS-CURADOS, video_concat, av_nosubs, av_split, spine(_fv4), final, entregable)
  2 job        "removed" [t0,t1] en el take (SIN --rehacer-job; con --reemplazar saca antes los removed manuales que se pisan)
  3 build      build.py directo (NO `editar.py --desde build`: con split.json de founder `split_aroll --job` revienta,
               IMPREVISTOS) + qa_build (cortes / costuras / intentos_repetidos / orden)
  4 palabras   si las palabras de la toma junto al corte no siguen el guión (Whisper las tenía estiradas, ad5 «curro» /
               ad6 «Ahí está el»): re-transcribe SÓLO la ventana del spine, parcha transcripts/<m>.json y re-build
  5 mapa       corrimiento EN CUADROS tomado de timeline viejo → nuevo (cada tiempo viejo → clip → tiempo nuevo; lo que cae
               DENTRO del tramo se recorta/borra y SE AVISA) y se re-ubican compose.json, split.json (+planos), zooms.json,
               _broll_extra.json y los `--cuts` de la luz en _edicion.json. El matte NO se rehace: pip_src/matte son
               selecciones de cuadros del crudo, siguen valiendo; se verifica por PSNR contra el video_concat nuevo.
  6 compuesto  marco_pip → (split_founder + empalme) → cuadro_intruso → av_nosubs
  7 zoom       zoom_tramos --aplicar        8 fv4   voz_fv4_en_base.py (si la pieza ya usaba FV4)
  9 texto      ugc_dinamico --plan --cabeza / --aplicar (si el estilo es ugc-dinamico)
 10 cierre     editar.py --desde subs --seguir (subs · qa_subs · cartel · fx · qa_final · cierre) + video = voz

  --dry            imprime el plan (corrimiento ESTIMADO, qué capas toca, qué cae dentro) sin tocar nada
  --reemplazar     la corrección PISA un `removed` manual anterior (R2-GON ad5 2ª versión)
  --desde PASO     reanuda en compuesto|zoom|fv4|texto|cierre (los pasos 1-5 ya hechos)
  --contra EDIT    al final compara duración/cuadros/capas contra el edit/ ENTREGADO de referencia (guarda de calidad)
  --sin-cierre     corta antes de subs (se corre a mano `editar.py … --desde subs --seguir`)

NO cubre (avisa y para ANTES de tocar nada, o lo deja dicho): un split que CRUZA el tramo, un PIP con matte que cruza el
tramo, tramo dentro de un split con planos por voz, dos tramos a la vez, toma de otro formato (VO sobre b-roll, animado),
b-roll/destacado de texto que cae DENTRO del tramo (se borra y se avisa: reponerlo es decisión del coordinador).
Reglas que respeta: recortar del CRUDO (nunca del compuesto ni de la música), voz aislada FV4 antes de la música.
"""
import datetime
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
FPS = 30
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
ENTREGA = Path(os.environ.get("FINAL_CLAUDE") or Path.home() / "Downloads" / "FINAL CLAUDE")
_PY312 = Path(r"C:\Program Files\Python312\python.exe")
PY = str(_PY312 if _PY312.exists() else sys.executable)
ENV = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"}
ENV.pop("VIRTUAL_ENV", None)   # IMPREVISTOS: el python del PATH era video-use/.venv (sin whisper/cv2/rembg)
ENV["PATH"] = ";".join(p for p in ENV.get("PATH", "").split(";") if "video-use" not in p.lower())

try:
    sys.stdout.reconfigure(line_buffering=True, encoding="utf-8")
except Exception:
    pass

T0 = time.time()
LOGDIR = None
LOGAD = ""
AVISOS = []


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def jsave(p, o, indent=1):
    Path(p).write_text(json.dumps(o, ensure_ascii=False, indent=indent), encoding="utf-8")


def fr(t):
    return round(t * FPS)


def aviso(msg):
    AVISOS.append(msg)
    print("   ⚠ " + msg)


def die(msg):
    print("!! " + msg)
    sys.exit(1)


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def correr(cmd, nombre, tolerar=False, cwd=None):
    """Corre un paso; todo el volcado va a _logs; devuelve (rc, texto). Rojo = aborta salvo `tolerar`."""
    t = time.time()
    for intento in range(3):   # GPU/RAM compartidas: «CUDA out of memory» / MemoryError pasan solos (IMPREVISTOS)
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=ENV, cwd=str(cwd or EDIC))
        txt = (r.stdout or "") + (r.stderr or "")
        if r.returncode and re.search(r"out of memory|MemoryError|malloc failed|Cannot allocate memory|not enough memory|OOM", txt, re.I) and intento < 2:
            print(f"   [{nombre}] sin memoria (GPU/RAM compartida): reintento {intento + 1}/2 en 15 s")
            time.sleep(15)
            continue
        break
    LOGDIR.mkdir(parents=True, exist_ok=True)
    (LOGDIR / f"{LOGAD}_quitar_{nombre}.log").write_text(txt, encoding="utf-8")
    print(f"   [{nombre}] rc={r.returncode} {time.time() - t:.0f} s")
    if r.returncode and not tolerar:
        print("\n".join(txt.strip().splitlines()[-18:]))
        die(f"paso «{nombre}» en rojo — log {LOGDIR / (LOGAD + '_quitar_' + nombre + '.log')}")
    return r.returncode, txt


def dur_v(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration,nb_frames",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    d, n = (r.stdout.strip().split(",") + ["0", "0"])[:2]
    return float(d or 0), int(n) if n.isdigit() else 0


def dur_f(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


# ═══════════════════════════════════════════════ modelo del timeline: clip ↔ salida
def kept(tk):
    """Intervalos del CLIP que quedan (build.py: [0, a1] menos `removed`, ya fundidos)."""
    out, cur, a1 = [], 0.0, float(tk["a1"])
    for s, e in sorted((float(x[0]), float(x[1])) for x in (tk.get("removed") or [])):
        if s > cur:
            out.append((cur, min(s, a1)))
        cur = max(cur, e)
    if cur < a1:
        out.append((cur, a1))
    return [(s, e) for s, e in out if e - s > 1e-6]


def acum(kp, c):
    """segundos de material que quedan ANTES del instante c del clip (plano dentro de un recorte)."""
    return sum(min(max(c - s, 0.0), e - s) for s, e in kp)


def clip_de(kp, rel):
    for s, e in kp:
        if rel <= (e - s) + 1e-9:
            return s + rel
        rel -= e - s
    return kp[-1][1] if kp else 0.0


def mk_f(A, B):
    """f(T_viejo) → T_nuevo: T → (toma, clip) → posición en la toma nueva; la cola (aire) se ancla al final de la toma."""
    def f(T):
        ta_l, tb_l = A["takes"], B["takes"]
        if T >= A["out_end"] - 1e-9:
            return B["out_end"] - (A["out_end"] - T)
        for ta, tb in zip(ta_l, tb_l):
            if ta["out0"] - 1e-9 <= T < ta["out1"] - 1e-9:
                ka, kb = kept(ta), kept(tb)
                rel = T - ta["out0"]
                tot = sum(e - s for s, e in ka)
                if rel <= tot + 1e-9:
                    return tb["out0"] + acum(kb, clip_de(ka, rel))
                return tb["out1"] - (ta["out1"] - T)
        return T
    return f


def zona_perdida(A, B, i, c0=None, c1=None):
    """(Rs, Re, S, d0, d1): lo que A tenía y B ya no, en tiempo VIEJO de la salida y S en tiempo NUEVO. Con c0/c1 (el
    tramo pedido, tiempo del clip) sólo cuenta lo perdido que lo toca: al re-transcribir, otros recortes automáticos de
    la toma pueden cambiar unos milisegundos y NO son «el tramo» (ad5: la zona se estiraba hasta 26,6 s)."""
    ta, tb = A["takes"][i], B["takes"][i]
    ka, kb = kept(ta), kept(tb)
    drop = []
    for s, e in ka:
        cur = s
        for s2, e2 in kb:
            if e2 <= cur or s2 >= e:
                continue
            if s2 > cur:
                drop.append((cur, s2))
            cur = max(cur, e2)
        if cur < e:
            drop.append((cur, e))
    if c0 is not None:
        drop = [x for x in drop if x[0] < c1 and x[1] > c0]
    if not drop:
        return None
    d0, d1 = min(x[0] for x in drop), max(x[1] for x in drop)
    return (ta["out0"] + acum(ka, d0), ta["out0"] + acum(ka, d1), tb["out0"] + acum(kb, d0), d0, d1)


def timeline_estimado(A, i, rem_nuevo):
    """Timeline ESTIMADO tras el recorte (sólo para --dry): el take pierde lo que cae en `rem_nuevo`; lo posterior corre."""
    B = json.loads(json.dumps(A))
    tk = B["takes"][i]
    k0 = sum(e - s for s, e in kept(A["takes"][i]))
    tk["removed"] = rem_nuevo
    k1 = sum(e - s for s, e in kept(tk))
    D = (fr(k0) - fr(k1)) / FPS
    tk["out1"] = round(tk["out1"] - D, 4)
    for t2 in B["takes"][i + 1:]:
        t2["out0"] = round(t2["out0"] - D, 4)
        t2["out1"] = round(t2["out1"] - D, 4)
    B["out_end"] = round(B["out_end"] - D, 4)
    return B


# ═══════════════════════════════════════════════ re-ubicación de capas
def fmt(x):
    return round(float(x), 4)


def remapear(edit, ad_cfg_cuts, f, zona, SB, A, B):
    """Devuelve {archivo: objeto nuevo} + lista de avisos. NO escribe."""
    Rs, Re = zona[0], zona[1]
    cambios, av = {}, []

    def mover(it, etiqueta, a_key="t0", b_key="t1"):
        a, b = it[a_key], it[b_key]
        na, nb = fmt(f(a)), fmt(f(b))
        dentro = a < Re - 1e-6 and b > Rs + 1e-6
        if dentro:
            if a >= Rs - 1e-6 and b <= Re + 1e-6:
                av.append(f"{etiqueta} {a:.3f}-{b:.3f} cae ENTERO dentro del tramo: se BORRA")
                return None
            if a < Rs and b > Re:
                av.append(f"{etiqueta} {a:.3f}-{b:.3f} CRUZA el tramo: queda {na:.3f}-{nb:.3f} (más corto)")
            else:
                av.append(f"{etiqueta} {a:.3f}-{b:.3f} toca el tramo: queda {na:.3f}-{nb:.3f}")
        if nb - na < 2 / FPS - 1e-6 and b - a >= 2 / FPS:
            av.append(f"{etiqueta} {a:.3f}-{b:.3f} queda de {nb - na:.2f} s: se BORRA")
            return None
        if dentro and "in" in it and Rs + 1e-6 < a < Re - 1e-6 and b > Re + 1e-6:
            it["in"] = fmt(it["in"] + (Re - a))   # (08-10) arranca DENTRO del tramo: lo que se ve empieza donde el tramo termina
        it[a_key], it[b_key] = na, nb
        return it

    # compose.json
    cp = edit / "compose.json"
    if cp.exists():
        C = jload(cp)
        for sec in ("inserts", "pips", "carteles", "voz_reemplazo", "freeze"):
            nuevos = []
            for k, it in enumerate(C.get(sec, [])):
                it2 = mover(dict(it), f"compose.{sec}[{k}]")
                if it2 is None:
                    continue
                if sec == "pips":
                    es_vc = Path(it["src"]).name == "video_concat.mp4"
                    if es_vc:
                        it2["src_t0"] = it2["t0"]
                    elif it["t0"] < Rs - 1e-6 and it["t1"] > Re + 1e-6:
                        die(f"el PIP con matte {it['t0']:.2f}-{it['t1']:.2f} CRUZA el tramo: no cubierto "
                            "(hay que partir pip_src/matte) — nada se tocó")
                if sec == "freeze" and "src_t" in it2:
                    it2["src_t"] = fmt(f(it["src_t"]))
                nuevos.append(it2)
            if sec in C:
                C[sec] = nuevos
        cambios["compose.json"] = C
    # zooms
    zp = edit / "zooms.json"
    if zp.exists():
        Z = jload(zp)
        cambios["zooms.json"] = [z for z in (mover(dict(z), f"zoom[{k}]") for k, z in enumerate(Z)) if z]
    # b-roll extra
    bp = edit / "_broll_extra.json"
    if bp.exists():
        X = jload(bp)
        X["tramos"] = [z for z in (mover(dict(z), f"broll_extra[{k}]") for k, z in enumerate(X.get("tramos", []))) if z]
        cambios["_broll_extra.json"] = X
    # split (founder): ventana + planos
    sp = edit / "split.json"
    if sp.exists():
        S = jload(sp)
        if "split" not in S:
            # (08-10) formato NUEVO de R4: sólo `planos` con t0/t1 ABSOLUTOS de la salida y `modo` full/split
            pl = []
            for k, p in enumerate(S.get("planos", [])):
                p2 = mover(dict(p), f"split.plano[{k}] ({p.get('modo')})")
                if p2 is not None:
                    pl.append(p2)
            S["planos"] = pl
            S["placas"] = [q for q in (mover(dict(q), f"split.placa[{k}]") for k, q in enumerate(S.get("placas", []))) if q]
            cambios["split.json"] = S
            S = None
    else:
        S = None
    if sp.exists() and S is not None:
        s0, s1 = S["split"]
        if s0 < Rs - 1e-6 and s1 > Re + 1e-6:
            die(f"el SPLIT {s0:.2f}-{s1:.2f} CRUZA el tramo {Rs:.2f}-{Re:.2f}: no cubierto (los planos van por la voz) — nada se tocó")
        n0, n1 = fmt(f(s0)), fmt(f(s1))
        if s0 < Re and s1 > Rs and (n0 != s0 or n1 != s1):
            av.append(f"split {s0:.3f}-{s1:.3f} → {n0:.3f}-{n1:.3f}")
        if n1 - n0 <= 0.5:
            die("el split desaparecería (< 0,5 s): no cubierto — nada se tocó")
        S["split"] = [n0, n1]
        nuevo = n1 - n0
        pl = []
        for p in S["planos"]:
            if p["t0"] >= nuevo - 1e-6:
                av.append(f"plano {p['t0']}-{p['t1']} del split queda fuera: se BORRA")
                continue
            if p["t1"] > nuevo + 1e-6:
                fac = (p["t1"] - p["t0"]) / (p["src_t1"] - p["src_t0"])
                p = dict(p, t1=fmt(nuevo), src_t1=fmt(p["src_t0"] + (nuevo - p["t0"]) / fac))
            pl.append(p)
        S["planos"] = pl
        cambios["split.json"] = S
    # (08-10) split_modos.json (lista de planos) y _hablante.json (tramos): sólo tiempos de la salida
    smp = edit / "split_modos.json"
    if smp.exists():
        cambios["split_modos.json"] = [q for q in (mover(dict(q), f"split_modos[{k}]") for k, q in enumerate(jload(smp))) if q]
    hp = edit / "_hablante.json"
    if hp.exists():
        Hb = jload(hp)
        Hb["tramos"] = [q for q in (mover(dict(q), f"hablante[{k}]") for k, q in enumerate(Hb.get("tramos", []))) if q]
        cambios["_hablante.json"] = Hb
    # (08-10) pantallas verdes SIN compose.json (R4: recomposición manual, plan en _compose/recomp_plan.json)
    rp = edit / "_compose" / "recomp_plan.json"
    if rp.exists() and not cp.exists():
        P = jload(rp)
        Dc = fr(A["out_end"]) - fr(B["out_end"])
        P["_quitar"] = {"zona_vieja": [fmt(Rs), fmt(Re)], "corte_nuevo": fmt(SB), "cuadros_menos": Dc}
        for sg in P["segmentos"]:
            a, b = sg["t0"], sg["t1"]
            if a < Rs + 1e-6 and b > Re - 1e-6:                    # contiene el tramo
                if sg.get("tipo") != "centrado":
                    die(f"la pantalla verde «{sg['nombre']}» ({sg.get('tipo')}) contiene el tramo: sólo se recompone la 'centrado' — nada se tocó")
                sg["contiene_tramo"] = True
                sg["frente_orig"] = sg.get("frente_orig", sg["frente"])
                sg["alfa_orig"] = sg.get("alfa_orig", sg["alfa"])
                fo = []
                for k, fd in enumerate(sg["fondos"]):
                    x = mover(dict(fd), f"verde {sg['nombre']}.fondo[{k}] {Path(fd['clip']).stem[:40]}")
                    if x is not None:
                        fo.append(x)
                sg["fondos"] = fo
                sg["t1"] = fmt(f(b))
                av.append(f"verde {sg['nombre']} {a:.3f}-{b:.3f} → {sg['t0']:.3f}-{sg['t1']:.3f} (recorta {Dc} cuadros de frente/alfa)")
            elif a >= Re - 1e-6:                                   # posterior: sólo corre
                sg["t0"], sg["t1"] = fmt(f(a)), fmt(f(b))
                sg["ventana_cuadro0"] = sg["ventana_cuadro0"] - Dc if "ventana_cuadro0" in sg else None
                for fd in sg.get("fondos", []):
                    fd["t0"], fd["t1"] = fmt(f(fd["t0"])), fmt(f(fd["t1"]))
            elif b > Rs + 1e-6:
                die(f"la pantalla verde «{sg['nombre']}» toca el tramo sin contenerlo: no cubierto — nada se tocó")
        cambios["_compose/recomp_plan.json"] = P
    # luces (--cuts) de _edicion.json
    if ad_cfg_cuts:
        cuts = [fmt(f(c)) for c in ad_cfg_cuts]
        vistos, final = set(), []
        for c, c0 in zip(cuts, ad_cfg_cuts):
            if Rs + 1e-6 < c0 < Re - 1e-6:
                av.append(f"luz --cuts {c0} cae dentro del tramo: queda en el corte {c}")
            if round(c, 3) not in vistos:
                vistos.add(round(c, 3))
                final.append(c)
        for a, b in zip(final, final[1:]):
            if b - a < 2.0:
                av.append(f"luces {a} y {b} a {b - a:.2f} s (<2 s, regla «nunca dos luces a <2 s»)")
        cambios["_cuts"] = final
    return cambios, av


def aplicar_fondos(cambios, ruta, edit):
    """--fondos <json>: lista [{clip,in,t0,t1,(vel)}] en tiempos de la salida NUEVA que REEMPLAZA los fondos de la pantalla
    verde que contiene el tramo (p. ej. regla «croma centrado = fondo 3D/frasco»); sincroniza _broll_extra.json."""
    av = []
    if not ruta:
        return av
    P = cambios.get("_compose/recomp_plan.json")
    sg = next((s for s in (P or {}).get("segmentos", []) if s.get("contiene_tramo")), None)
    if not sg:
        die("--fondos: ninguna pantalla verde contiene el tramo")
    nuevos = jload(ruta)
    if abs(nuevos[0]["t0"] - sg["t0"]) > 0.02 or abs(nuevos[-1]["t1"] - sg["t1"]) > 0.02:
        die(f"--fondos no cubre la ventana nueva {sg['t0']}-{sg['t1']} de la verde {sg['nombre']}")
    nuevos[0]["t0"], nuevos[-1]["t1"] = sg["t0"], sg["t1"]   # tolerancia 0,02 s de arriba: los bordes son los de la ventana
    for fd in nuevos:
        if fd["t1"] - fd["t0"] > 3.0 + 1e-6:
            die(f"--fondos: fondo de {fd['t1'] - fd['t0']:.2f} s > 3 s (regla del tope)")
        if not Path(fd["clip"]).exists():
            die(f"--fondos: no existe {fd['clip']}")
    sg["fondos"] = nuevos
    X = cambios.get("_broll_extra.json")
    if X is not None:
        banco = "BANCO CLIPS MENTRA LABS/"
        X["tramos"] = [t for t in X["tramos"] if not (t.get("tipo") == "fondo" and t["t0"] >= sg["t0"] - 0.06 and t["t1"] <= sg["t1"] + 0.06)]
        for fd in nuevos:
            rel = fd["clip"].replace("\\", "/").split(banco)[-1]
            X["tramos"].append({"t0": fd["t0"], "t1": fd["t1"], "tipo": "fondo", "src": rel[:-4] if rel.endswith(".mp4") else rel})
        X["tramos"].sort(key=lambda t: t["t0"])
    av.append(f"fondos de la verde {sg['nombre']} REEMPLAZADOS por {ruta} ({len(nuevos)} clips)")
    return av


def verificar_pip_src(edit, C, f_vc):
    """El matte NO se rehace: cada PIP con máscara tiene que seguir mostrando los MISMOS cuadros del crudo que el
    video_concat nuevo en su t0 (PSNR). Devuelve lista de (pip, psnr)."""
    res = []
    vc = edit / "video_concat.mp4"
    for k, p in enumerate(C.get("pips", [])):
        if not p.get("mask") or Path(p["src"]).name == "video_concat.mp4":
            continue
        src = edit / p["src"] if (edit / p["src"]).exists() else Path(p["src"])
        n_vc = fr(p["t0"]) + 6
        n_ps = fr(p.get("src_t0", 0.0)) + 6
        lav = (f"[0:v]select=eq(n\\,{n_vc}),setpts=PTS-STARTPTS,scale=270:480[x];"
               f"[1:v]select=eq(n\\,{n_ps}),setpts=PTS-STARTPTS,scale=270:480[y];[x][y]psnr")
        r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(vc), "-i", str(src), "-lavfi", lav, "-frames:v", "1", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        m = re.search(r"average:([\d.]+|inf)", r.stderr)
        ps = float("inf") if (m and m.group(1) == "inf") else (float(m.group(1)) if m else -1.0)
        res.append((k, p["t0"], ps))
    return res


# ═══════════════════════════════════════════════ pantalla verde CENTRADA recompuesta (R4, sin compose.json) — 08-10
def recortar_matte(edit, sg, nS, Dc):
    """Saca de frente y alfa los MISMOS cuadros que salieron del video_concat: índice de matte = cuadro − ventana_cuadro0.
    El matte es por cuadro del crudo: se RECORTA, no se rehace. Escribe <nombre>q_frente/alfa.mp4 (los originales quedan)."""
    V0 = sg["ventana_cuadro0"]
    i0, i1 = nS - V0, nS - V0 + Dc
    sel = f"select='lt(n\\,{i0})+gte(n\\,{i1})',setpts=N/(30*TB)"
    sal = {}
    for k in ("frente", "alfa"):
        src = edit / sg[k + "_orig"]
        dst = edit / "_compose" / "mat" / (sg["nombre"] + "q_" + k + ".mp4")
        # alfa = gris (cada cuadro es una máscara): crf 10 para no ensuciar bordes
        correr(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", sel, "-an", "-r", "30", "-c:v", "libx264", "-crf", "10",
                "-preset", "fast", "-pix_fmt", "yuv420p", dst], f"matte_{sg['nombre']}_{k}")
        sal[k] = dst
    return sal


def render_verde(edit, sg, frente, alfa, f0, f1, out):
    """Compone la pantalla verde CENTRADA de f0 a f1 (cuadros de la salida): fondos (cover 1080x1920) + persona (frente+alfa)
    encima. Mismo procedimiento que la composición manual de 07-10 (verificado contra el av_nosubs_sin_zoom ENTREGADO)."""
    V0 = sg["ventana_cuadro0"]
    cmd = ["ffmpeg", "-y", "-v", "error"]
    fc = []
    for k, fd in enumerate(sg["fondos"]):
        a, b = fr(fd["t0"]), fr(fd["t1"])
        if k == 0:
            a = f0
        if k == len(sg["fondos"]) - 1:
            b = f1
        vel = float(fd.get("vel", 1.0))
        cmd += ["-ss", f"{fd['in']:.3f}", "-t", f"{(b - a) / FPS * vel + 0.5:.3f}", "-i", fd["clip"]]
        fc.append(f"[{k}:v]fps=30,setpts=(PTS-STARTPTS)/{vel},scale=1080:1920:force_original_aspect_ratio=increase,"
                  f"crop=1080:1920,setsar=1,trim=end_frame={b - a},setpts=PTS-STARTPTS[b{k}]")
    n = len(sg["fondos"])
    cmd += ["-i", frente, "-i", alfa]
    fc.append("".join(f"[b{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0[bg]")
    fc.append(f"[{n}:v]trim=start_frame={f0 - V0}:end_frame={f1 - V0},setpts=PTS-STARTPTS,format=rgb24[fg]")
    fc.append(f"[{n + 1}:v]trim=start_frame={f0 - V0}:end_frame={f1 - V0},setpts=PTS-STARTPTS,format=gray[al]")
    fc.append("[fg][al]alphamerge[p];[bg][p]overlay=0:0:format=auto,format=yuv420p[v]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-r", "30", "-frames:v", str(f1 - f0), "-c:v", "libx264", "-crf", "12", "-preset", "fast", out]
    correr(cmd, f"verde_{sg['nombre']}")


def recomp_compuesto(edit, base_rangos=None):
    """Re-compone SÓLO la ventana de la pantalla verde que contiene el tramo; todo lo demás sale del av_nosubs_sin_zoom
    ENTREGADO (respaldo) por corrimiento exacto de cuadros (video) + audio del build nuevo. Deja av_nosubs.mp4."""
    P = jload(edit / "_compose" / "recomp_plan.json")
    q = P.get("_quitar")
    sg = next((s for s in P["segmentos"] if s.get("contiene_tramo")), None)
    if not q or not sg:
        die("recomp_plan.json no está remapeado (falta _quitar / contiene_tramo)")
    Dc, nS = q["cuadros_menos"], fr(q["corte_nuevo"])
    olds = sorted((edit / "_old").glob("pre-quitar-*/av_nosubs_sin_zoom.mp4"))
    if not olds:
        die("no hay respaldo av_nosubs_sin_zoom.mp4 (edit/_old/pre-quitar-*): sin el compuesto viejo no se recompone")
    viejo = olds[0]   # el PRIMER respaldo = el entregado
    base = edit / "_compose" / "av_nosubs_ORIGINAL.mp4"   # build nuevo (sin b-roll ni verde), guardado por main antes
    if not base.exists():
        die("falta _compose/av_nosubs_ORIGINAL.mp4 (el av_nosubs del build nuevo)")
    mats = recortar_matte(edit, sg, nS, Dc)
    f0, f1 = fr(sg["t0"]), fr(sg["t1"])
    w = edit / "_compose" / "w_verde_nueva.mp4"
    render_verde(edit, sg, mats["frente"], mats["alfa"], f0, f1, w)
    nvid = dur_v(base)[1]
    # segmentos [(fuente, a, b)] en cuadros de la salida NUEVA: 0 = compuesto viejo (índice + Dc), 1 = verde recompuesta,
    # 2 = base sin b-roll del build nuevo (--base-cuadros: cuadros donde el snap pide a-roll y el viejo mostraba b-roll)
    pedazos = [(0, 0, f0), (1, f0, f1)]
    cur = f1
    for a_, b_ in sorted(base_rangos or []):
        if a_ > cur:
            pedazos.append((0, cur, a_))
        pedazos.append((2, a_, b_))
        cur = b_
    pedazos.append((0, cur, None))
    fcs, ins = [], []
    for k, (src, a_, b_) in enumerate(pedazos):
        if src == 1:
            fcs.append(f"[1:v]setpts=PTS-STARTPTS[p{k}]")
            continue
        off = Dc if src == 0 and a_ >= f1 else 0
        rng = f"start_frame={a_ + off}" + (f":end_frame={b_ + off}" if b_ is not None else "")
        fcs.append(f"[{0 if src == 0 else 2}:v]trim={rng},setpts=PTS-STARTPTS[p{k}]")
    fc = ";".join(fcs) + ";" + "".join(f"[p{k}]" for k in range(len(pedazos))) + f"concat=n={len(pedazos)}:v=1:a=0[v]"
    out = edit / "_compose" / "compuesto_sin_texto.mp4"
    correr(["ffmpeg", "-y", "-v", "error", "-i", viejo, "-i", w, "-i", base, "-filter_complex", fc, "-map", "[v]", "-map", "2:a",
            "-r", "30", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
            "-frames:v", str(dur_v(base)[1]), out], "recomp_empalme")   # (sin -shortest: el audio del build puede ser 1 cuadro más corto y comía un cuadro de video)
    nn = dur_v(out)[1]
    print(f"   [recomp] verde {sg['nombre']} {f0}-{f1} re-compuesta; resto copiado del compuesto entregado (corrido −{Dc}); "
          f"{nn} cuadros (build {nvid})")
    if nn != nvid:
        die(f"el compuesto tiene {nn} cuadros y el build {nvid}: no coinciden")
    return out


# ═══════════════════════════════════════════════ palabras junto al corte
def toks_guion(g):
    return [norm(w) for w in re.findall(r"[\wáéíóúüñÁÉÍÓÚÜÑ%]+", g) if norm(w)]


def chequeo_palabras(B, i, g, S_new):
    """¿Las N palabras de la toma justo antes y después del corte siguen el guión de corrido?"""
    ws = [w for w in B["words"] if w["take"] == i and w["e"] - w["s"] > 0.001]
    pre = [norm(w["text"]) for w in ws if w["s"] < S_new - 1e-3][-4:]
    post = [norm(w["text"]) for w in ws if w["s"] >= S_new - 1e-3][:4]
    pre, post = [x for x in pre if x], [x for x in post if x]
    gt = toks_guion(g)
    sec = pre + post
    ok = False
    for k in range(len(gt) - len(sec) + 1):
        if all(a == b or difflib.SequenceMatcher(None, a, b).ratio() >= 0.75 for a, b in zip(gt[k:k + len(sec)], sec)):
            ok = True
            break
    return ok, pre, post


def realinear_ventana(edit, job, tm, B, i, S_new, m, t0, t1):
    """Re-transcribe SÓLO la ventana del spine junto al corte y parcha transcripts/<m>.json (tiempos del CLIP)."""
    spine = edit / "spine.wav"
    tb = B["takes"][i]
    kb = kept(tb)
    tp = edit / "transcripts" / f"{m}.json"
    T = jload(tp)
    # SÓLO lo que Whisper tenía mal: las palabras viejas que tocan el tramo (±0,3 s) y hasta donde se estiraban (ad6
    # «insomnio» 10,24-15,56); la ventana va desde 1,2 s antes del corte (el fin de «curro») hasta ese fin. Antes se
    # re-transcribían −4/+6 s y se degradaba texto bueno («apoyás»→«apoyá», subs_vs_guion rojo, ad6 02-10).
    ov = [w for w in T["words"] if w["end"] > t0 - 0.3 and w["start"] < t1 + 0.3]
    c_hi = max([w["end"] for w in ov] + [t1])
    out_hi = tb["out0"] + acum(kb, c_hi)
    w0 = max(tb["out0"], S_new - 1.2)
    w1 = min(tb["out1"], max(out_hi + 2.0, w0 + 2.5))   # +2 s: con menos Whisper cortaba «Lo que los convenció» (ad5)
    wav = edit / "_quitar_ventana.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{w0:.3f}", "-t", f"{w1 - w0:.3f}", "-i", str(spine), "-ac", "1",
                    "-ar", "16000", str(wav)], check=True)
    # Whisper en un SUBPROCESO: vivo en este proceso se quedaba con GPU/RAM y el FV4 / ffmpeg siguientes morían
    # («CUDA out of memory», «Cannot allocate memory»; medido 02-10)
    wj = edit / "_quitar_ventana.json"
    correr([PY, __file__, "--whisper", wav, wj], "whisper")
    nuevas = [(w[0], w[1], w[2]) for w in jload(wj)]
    wj.unlink(missing_ok=True)

    def a_clip(t_out):
        return clip_de(kb, max(0.0, t_out - tb["out0"]))
    pal = [{"type": "word", "text": t, "start": round(a_clip(w0 + a), 3), "end": round(a_clip(w0 + b), 3), "speaker_id": None}
           for t, a, b in nuevas]
    # la ventana arranca a mitad de una palabra buena: su fragmento inicial (pegado al borde) no sustituye a la palabra vieja
    if w0 > tb["out0"] + 1e-6 and nuevas and nuevas[0][1] < 0.08:
        pal = pal[1:]
        nuevas = nuevas[1:]
    c0 = a_clip(w0 + (nuevas[0][1] if nuevas else 0.0)) - 0.02
    c1 = max(c_hi, a_clip(w1))
    mant = [w for w in T["words"] if not (w["end"] > c0 - 0.02 and w["start"] < c1 + 0.02)]
    T["words"] = sorted(mant + pal, key=lambda w: w["start"])
    jsave(tp, T, indent=None)
    wav.unlink(missing_ok=True)
    return pal, (c0, c1)


def whisper_ventana(wav, out):
    """Modo oculto (`--whisper <wav> <json>`): Whisper medium con tiempos por palabra → [[texto, ini, fin], …]."""
    sys.path.insert(0, str(EDIC))
    from scripts.comun.gpu_lock import cargar_whisper  # noqa: PLC0415 — 07-10: turno de Whisper del sistema
    model = cargar_whisper("medium", "quitar_tramo")
    r = model.transcribe(str(wav), language="es", word_timestamps=True, fp16=False)
    Path(out).write_text(json.dumps([[w["word"].strip(), w["start"], w["end"]] for s in r["segments"]
                                     for w in s.get("words", [])], ensure_ascii=False), encoding="utf-8")


# ═══════════════════════════════════════════════ main
def resolver(arg):
    p = Path(arg)
    if p.is_absolute() and p.is_dir():
        return p
    for b in (Path.cwd(), EDIC, Path.home() / "Downloads", Path.home() / "Downloads" / "FOUNDER"):
        if (b / p).is_dir():
            return (b / p).resolve()
    die(f"no encuentro el proyecto «{arg}»")


def cfg_de(tanda, ad):
    p = tanda / "_edicion.json"
    if not p.exists():
        return {}
    c = jload(p)
    return {**c.get("_default", {}), **c.get(ad, {})}


def main():
    global LOGDIR, LOGAD
    if len(sys.argv) == 4 and sys.argv[1] == "--whisper":
        whisper_ventana(sys.argv[2], sys.argv[3])
        return 0
    a = [x for x in sys.argv[1:]]
    flags = {x for x in a if x.startswith("--")}
    val = lambda f: a[a.index(f) + 1] if f in a and a.index(f) + 1 < len(a) else None
    pos, skip = [], False
    for x in a:
        if skip:
            skip = False
            continue
        if x in ("--desde", "--contra", "--fondos", "--base-cuadros"):
            skip = True
            continue
        if not x.startswith("--"):
            pos.append(x)
    if len(pos) != 5:
        print(__doc__)
        sys.exit(2)
    proyecto, ad, m, t0, t1 = pos[0], pos[1], pos[2], float(pos[3]), float(pos[4])
    dry = "--dry" in flags
    desde = val("--desde")
    tanda = resolver(proyecto)
    pieza = tanda / ad
    edit = pieza / "edit"
    LOGDIR, LOGAD = tanda / "_logs", ad
    if not (edit / "job.json").exists():
        die(f"no hay {edit / 'job.json'}")
    cfg = cfg_de(tanda, ad)
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    bk = edit / "_old" / f"pre-quitar-{ts}"
    PASOS_POST = ["compuesto", "zoom", "fv4", "texto", "cierre"]
    print(f"=== quitar_tramo · {tanda.name} {ad} toma {m} · sacar {t0:.3f}-{t1:.3f} s del clip" + ("   [DRY]" if dry else ""))

    job = jload(edit / "job.json")
    A = jload(edit / "timeline.json")
    ix = next((k for k, t in enumerate(job["takes"]) if str(t["m"]) == m), None)
    if ix is None:
        die(f"toma «{m}» no está en el job: {[t['m'] for t in job['takes']]}")
    if not (t0 < t1):
        die("t0 debe ser < t1")
    ta = A["takes"][ix]
    if t1 > ta["a1"] + 1e-6:
        die(f"t1 {t1} pasa el fin útil de la toma ({ta['a1']:.3f} s del clip)")
    if desde and desde not in PASOS_POST:
        die(f"--desde: {PASOS_POST}")

    if not desde:
        # ── plan (modelo ESTIMADO sobre el timeline viejo)
        rem = [list(x) for x in (job["takes"][ix].get("removed") or [])]
        if "--reemplazar" in flags:
            quitar = [x for x in rem if x[0] < t1 and x[1] > t0]
            rem = [x for x in rem if x not in quitar]
            if quitar:
                print(f"   --reemplazar: se saca el removed manual anterior {quitar}")
        elif any(x[0] <= t0 + 1e-9 and x[1] >= t1 - 1e-9 for x in rem):
            die("ese tramo ya está dentro de un `removed` del job")
        rem_job = rem + [[t0, t1]]
        rem_total = [list(x) for x in (ta.get("removed") or [])]
        if "--reemplazar" in flags:   # el timeline trae auto + manual: aproximación, sólo el estimado
            rem_total = [x for x in rem_total if not any(abs(x[0] - q[0]) < 0.3 and abs(x[1] - q[1]) < 0.3 for q in quitar)]
        Best = timeline_estimado(A, ix, rem_total + [[t0, t1]])
        zona = zona_perdida(A, Best, ix)
        if zona is None:
            die("el tramo no saca nada (ya estaba recortado)")
        Rs, Re, SB, d0, d1 = zona
        D = round(A["out_end"] - Best["out_end"], 4)
        print(f"   largo {A['out_end']:.3f} s → {Best['out_end']:.3f} s (ESTIMADO: −{D:.3f} s = −{fr(D)} cuadros); "
              f"zona en la salida vieja {Rs:.3f}-{Re:.3f} → corte nuevo {SB:.3f}")
        f_est = mk_f(A, Best)
        cuts = None
        m_cut = re.search(r"--cuts\s+((?:[\d.]+\s*)+)", str(cfg.get("fx", "")))
        if m_cut:
            cuts = [float(x) for x in m_cut.group(1).split()]
        # palabras de la zona (avisa lo que desaparece)
        pw = [w["text"] for w in A["words"] if w["take"] == ix and Rs - 1e-3 <= w["s"] and w["e"] <= Re + 1e-3]
        if pw:
            print(f"   palabras que se van del timeline: «{' '.join(pw)}»")
            ped = edit.parent / "_PRESETS-CURADOS.json"
            if ped.exists():
                for p in jload(ped):
                    txt = json.dumps(p, ensure_ascii=False)
                    if any(norm(w) and len(norm(w)) > 4 and norm(w) in norm(txt) for w in pw):
                        aviso(f"un destacado de _PRESETS-CURADOS.json nombra palabras del tramo: {txt[:110]}")
        # validar el modelo de mapeo con el transcript de la toma
        tp = edit / "transcripts" / f"{m}.json"
        if tp.exists():
            kp = kept(ta)
            ws_a = [w for w in A["words"] if w["take"] == ix]
            difs = []
            for tw in jload(tp)["words"]:
                if "text" not in tw or not any(s <= tw["start"] < e for s, e in kp):
                    continue
                o = ta["out0"] + acum(kp, tw["start"])
                cand = [w for w in ws_a if norm(w["text"]) == norm(tw["text"])]
                if cand:
                    difs.append(min(abs(w["s"] - o) for w in cand))
            if difs:
                difs.sort()
                med, mx = difs[len(difs) // 2], difs[-1]
                print(f"   modelo clip→salida contra {len(difs)} palabras del timeline: mediana {med * 1000:.0f} ms · máx {mx * 1000:.0f} ms")
                if med > 0.2:
                    die("el modelo clip→salida no valida contra el timeline (mediana > 200 ms): hay que mirar a mano")
        cambios, av = remapear(edit, cuts, f_est, zona, SB, A, Best)
        av += aplicar_fondos(cambios, val("--fondos"), edit)
        print(f"   capas: {', '.join(k for k in cambios if k != '_cuts')}" + (f" · luces {cuts} → {cambios['_cuts']}" if cuts else ""))
        for x in av:
            aviso(x)
        if dry:
            print("   (DRY: nada se tocó)  pasos reales: respaldo → job → build → palabras → mapa → compuesto → zoom → fv4 → texto → cierre")
            print(f"   propuesta del tramo: python scripts/verificar/intentos_repetidos.py {proyecto} {ad}")
            return 0

        # ── 1 respaldo
        t = time.time()
        bk.mkdir(parents=True, exist_ok=True)
        for rel in ("job.json", "timeline.json", "compose.json", "split.json", "zooms.json", "_broll_extra.json", "spine.wav",
                    "spine_fv4.wav", "video_concat.mp4", "av_nosubs.mp4", "av_split.mp4", "final.mp4", "av_nosubs_sin_zoom.mp4"):
            if (edit / rel).exists():
                shutil.copy2(edit / rel, bk / rel)
        if (edit / "transcripts" / f"{m}.json").exists():
            shutil.copy2(edit / "transcripts" / f"{m}.json", bk / f"transcript_{m}.json")
        for q in (tanda / "_edicion.json", pieza / "_PRESETS-CURADOS.json"):
            if q.exists():
                shutil.copy2(q, bk / q.name)
        ent = ENTREGA / f"{tanda.name}-{ad}.mp4"
        if ent.exists():
            shutil.copy2(ent, bk / ent.name)
        print(f"   [respaldo] {bk}  {time.time() - t:.0f} s")

        # ── 2 job
        job["takes"][ix]["removed"] = rem_job
        jsave(edit / "job.json", job)
        print(f"   [job] take {m} removed = {rem_job}")

        # ── 3 build + qa
        def build():
            correr([PY, SKILL / "build.py", edit / "job.json"], "build")
        build()
        B = jload(edit / "timeline.json")
        # ── 4 palabras junto al corte
        zona_r = zona_perdida(A, B, ix, t0, t1)
        if zona_r is None:
            die("tras el build el tramo no se sacó (timeline igual): ¿lo une otro `removed`? Mirar el log del build")
        Rs, Re, SB, d0, d1 = zona_r
        ok, pre, post = chequeo_palabras(B, ix, job["takes"][ix]["g"], SB)
        if not ok:
            aviso(f"las palabras junto al corte NO siguen el guión (antes {pre} · después {post}): re-transcribo la ventana")
            pal, rng = realinear_ventana(edit, job, tm=None, B=B, i=ix, S_new=SB, m=m, t0=t0, t1=t1)
            print(f"   [palabras] {len(pal)} palabras nuevas en el clip {rng[0]:.2f}-{rng[1]:.2f}: "
                  + " ".join(f"{p['text']}@{p['start']:.2f}" for p in pal[:14]))
            build()
            B = jload(edit / "timeline.json")
            ok2, pre, post = chequeo_palabras(B, ix, job["takes"][ix]["g"], zona_perdida(A, B, ix, t0, t1)[2])
            if not ok2:
                aviso(f"tras re-alinear siguen sin coincidir con el guión (antes {pre} · después {post}) — mirar a mano")
        qa = [PY, EDIC / "editar.py", tanda, ad, "--solo", "qa_build", "--seguir"]
        rc, txt = correr(qa, "qa_build", tolerar=True)
        rojos = [l for l in txt.splitlines() if re.search(r"!!|ROJO|MUERDE|muerde|chasquido|COLA CERO|en rojo", l)]
        if rojos:
            print("   qa_build:\n     " + "\n     ".join(rojos[:8]))

        # ── 5 mapa y capas
        zona_r = zona_perdida(A, B, ix, t0, t1)
        Rs, Re, SB, d0, d1 = zona_r
        f = mk_f(A, B)
        Dc = fr(A["out_end"] - B["out_end"])
        print(f"   [mapa] {A['out_end']:.3f} → {B['out_end']:.3f} s = −{Dc} cuadros ({Dc / FPS:.4f} s) · tramo en la salida vieja {Rs:.3f}-{Re:.3f}"
              f" · corte nuevo {SB:.3f} (cuadro {fr(SB)})")
        for k2 in range(ix + 1, len(A["takes"])):
            dk = fr(A["takes"][k2]["out0"] - B["takes"][k2]["out0"])
            if dk != Dc:
                aviso(f"la toma {k2} se corrió {dk} cuadros (no {Dc}): ±1 cuadro de cabeza en la costura")
        for k2 in range(0, ix):
            if abs(A["takes"][k2]["out1"] - B["takes"][k2]["out1"]) > 1e-3:
                aviso(f"la toma {k2} (ANTERIOR) cambió de largo")
        cambios, av = remapear(edit, cuts, f, zona_r, SB, A, B)
        av += aplicar_fondos(cambios, val("--fondos"), edit)
        for x in av:
            aviso(x)
        if "compose.json" in cambios:
            for k2, tp_, ps in verificar_pip_src(edit, cambios["compose.json"], f):
                print(f"   [matte] pip {k2} ({tp_:.2f} s): pip_src vs video_concat nuevo PSNR {ps:.1f} dB")
                if ps < 30:
                    die(f"el matte del PIP {k2} ya no corresponde al video (PSNR {ps:.1f} dB): hay que rehacer pip_src/matte "
                        "(receta IMPREVISTOS «INSERTA audio»). Los jsons NO se tocaron; el build ya corrió (job con removed)")
        for nombre, obj in cambios.items():
            if nombre == "_cuts":
                continue
            jsave(edit / nombre, obj, indent=2 if nombre == "compose.json" else 1)
        if cuts is not None:
            ep = tanda / "_edicion.json"
            E = jload(ep)
            fx = E[ad]["fx"] if "fx" in E.get(ad, {}) else E["_default"]["fx"]
            nuevo_fx = re.sub(r"--cuts\s+(?:[\d.]+\s*)+", "--cuts " + " ".join(f"{c:g}" for c in cambios["_cuts"]) + " ", fx).strip()
            E.setdefault(ad, {})["fx"] = nuevo_fx
            jsave(ep, E, indent=2)
            print(f"   [luces] fx = {nuevo_fx}")
        # (08-10) job.cortes_forzados / mv_zonas llevan tiempos de la salida (los parchea split_aroll --job, que acá no corre)
        jb = jload(edit / "job.json")
        bordes = sorted({p[k] for p in (cambios.get("split.json") or {}).get("planos", []) for k in ("t0", "t1")})
        if jb.get("cortes_forzados"):
            nuevos_cf = []
            for c in jb["cortes_forzados"]:
                n = fmt(f(c))
                n = next((bq for bq in bordes if abs(bq - n) <= 0.05), n)   # el borde de plano ya snapeado manda
                if n not in nuevos_cf:
                    nuevos_cf.append(n)
            print(f"   [job] cortes_forzados {jb['cortes_forzados'][-5:]} → {nuevos_cf[-5:]}")
            jb["cortes_forzados"] = nuevos_cf
        if jb.get("mv_zonas"):
            jb["mv_zonas"] = [[fmt(f(z[0])) if z[0] > 0 else 0.0, fmt(f(z[1])), z[2]] for z in jb["mv_zonas"]]
        jsave(edit / "job.json", jb)
        print(f"   [capas] reescritos:{', '.join(k for k in cambios if k != '_cuts')}")
        if "_compose/recomp_plan.json" in cambios:   # el build NUEVO (sin b-roll ni verde) es la base que mide bordes_broll
            (edit / "_compose").mkdir(exist_ok=True)
            shutil.copy2(edit / "av_nosubs.mp4", edit / "_compose" / "av_nosubs_ORIGINAL.mp4")
            shutil.copy2(edit / "av_nosubs.mp4", edit / "av_nosubs_prebroll.mp4")
        desde = "compuesto"
        if "--sin-compuesto" in flags:
            return 0

    # ═══ pasos posteriores (independientes del timeline viejo)
    idx = PASOS_POST.index(desde)
    sig = lambda p: PASOS_POST.index(p) >= idx
    flag_fv4 = edit / "_quitar_fv4.flag"   # sobrevive a un fv4 fallido (OOM) para que `--desde fv4` sepa que había FV4
    fv4_antes = (edit / "spine_fv4.wav").exists() or (edit / "_old" / "pre-fv4").exists() or flag_fv4.exists()
    if sig("compuesto"):
        if not (edit / "compose.json").exists() and (edit / "_compose" / "recomp_plan.json").exists():
            if val("--fondos") and desde == "compuesto":   # reanudando: los fondos nuevos se aplican al plan ya remapeado
                cj = {"_compose/recomp_plan.json": jload(edit / "_compose" / "recomp_plan.json")}
                if (edit / "_broll_extra.json").exists():
                    cj["_broll_extra.json"] = jload(edit / "_broll_extra.json")
                for x in aplicar_fondos(cj, val("--fondos"), edit):
                    aviso(x)
                for nm_, ob_ in cj.items():
                    jsave(edit / nm_, ob_, indent=1)
            bc = []
            for tr in (val("--base-cuadros") or "").split(","):
                if tr.strip():
                    bc.append(tuple(int(x) for x in tr.split("-")))
            comp = recomp_compuesto(edit, bc)
            rc, txt = correr([PY, EDIC / "scripts" / "verificar" / "cuadro_intruso.py", comp], "cuadro_intruso", tolerar=True)
            tail = [l for l in txt.splitlines() if "INTRUSO" in l.upper() or "OK" in l][-3:]
            print("   cuadro_intruso: " + (" | ".join(tail) if tail else "(sin salida)"))
            shutil.copy2(comp, edit / "av_nosubs.mp4")
            for rm in ("av_nosubs_sin_zoom.mp4", "_cabeza_cuello.json", "_rasgos_cara.json"):
                (edit / rm).unlink(missing_ok=True)
        elif (edit / "compose.json").exists():
            shutil.copy2(edit / "av_nosubs.mp4", edit / "_compose" / "av_nosubs_ORIGINAL.mp4") if (edit / "_compose").exists() else None
            rc, txt = correr([PY, EDIC / "scripts" / "componer" / "marco_pip.py", edit], "marco_pip", tolerar=True)
            if rc and "CUADRO INTRUSO" not in txt:
                print("\n".join(txt.strip().splitlines()[-15:]))
                die("marco_pip en rojo (no es el gate de cuadro intruso)")
            if rc:
                aviso("marco_pip: " + [l for l in txt.splitlines() if "CUADRO INTRUSO" in l][0][:200])
            shutil.copy2(edit / "av_nosubs.mp4", edit / "_compose" / "av_pip.mp4")
            comp = edit / "_compose" / "av_pip.mp4"
            if (edit / "split.json").exists():
                correr([PY, EDIC / "scripts" / "componer" / "split_founder.py", edit], "split_founder")
                s1 = jload(edit / "split.json")["split"][1]
                n = fr(s1)
                out = edit / "_compose" / "compuesto_sin_texto.mp4"
                fc = (f"[0:v]trim=end_frame={n},setpts=PTS-STARTPTS[v0];[0:a]atrim=end={n / FPS:.6f},asetpts=PTS-STARTPTS[a0];"
                      f"[1:v]trim=start_frame={n},setpts=PTS-STARTPTS[v1];[1:a]atrim=start={n / FPS:.6f},asetpts=PTS-STARTPTS[a1];"
                      "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
                correr(["ffmpeg", "-y", "-v", "error", "-i", edit / "av_split.mp4", "-i", comp, "-filter_complex", fc, "-map", "[v]",
                        "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "256k", out], "empalme")
                comp = out
            rc, txt = correr([PY, EDIC / "scripts" / "verificar" / "cuadro_intruso.py", comp], "cuadro_intruso", tolerar=True)
            tail = [l for l in txt.splitlines() if "INTRUSO" in l.upper() or "OK" in l][-3:]
            print("   cuadro_intruso: " + (" | ".join(tail) if tail else "(sin salida)"))
            shutil.copy2(comp, edit / "av_nosubs.mp4")
            for rm in ("av_nosubs_sin_zoom.mp4", "_cabeza_cuello.json", "_rasgos_cara.json"):
                (edit / rm).unlink(missing_ok=True)
    if sig("zoom"):
        zp = edit / "zooms.json"
        if zp.exists() and jload(zp):
            correr([PY, EDIC / "scripts" / "componer" / "zoom_tramos.py", edit, zp, "--aplicar"], "zoom")
    if sig("fv4"):
        if fv4_antes:
            flag_fv4.write_text("1", encoding="utf-8")
            (edit / "spine_fv4.wav").unlink(missing_ok=True)
            shutil.rmtree(edit / "_old" / "pre-fv4", ignore_errors=True)
            correr([PY, EDIC / "scripts" / "audio" / "voz_fv4_en_base.py", tanda, ad], "fv4")
            flag_fv4.unlink(missing_ok=True)
        else:
            print("   [fv4] la pieza no usaba voz aislada: se saltea")
    if sig("texto") and str(cfg.get("estilo", "")) == "ugc-dinamico":
        ug = EDIC / "scripts" / "presets" / "ugc_dinamico.py"
        # (medido: --plan + --aplicar = 145 + 208 s; --aplicar ya recalcula el mismo plan y devuelve rc≠0 si hay rojo)
        rc, txt = correr([PY, ug, tanda, ad, "--aplicar", "--cabeza"], "ugc_aplicar", tolerar=True)
        rojos = [l for l in txt.splitlines() if re.search(r"ROJO|no encuentro|sin lugar|sin espacio|!!", l)]
        if rc or rojos:
            print("   ugc_dinamico ROJO:\n     " + "\n     ".join(rojos[:8]))
            aviso("los textos dieron rojo (el job ya quedó con esos presets; el respaldo está en edit/_old/pre-quitar-*): "
                  "los destacados que nombran palabras del tramo hay que reponer/cambiar en _PRESETS-CURADOS.json")
            die("parado en texto (decisión del coordinador); al resolver: quitar_tramo.py … --desde texto")
    if sig("cierre") and "--sin-cierre" not in flags:
        # (08-10) GNU `nproc` obedece OMP_NUM_THREADS: con =1 Remotion creía tener 1 núcleo («concurrency is set higher than the
        # amount of CPU cores available: 1, value set: 4») y el quemado de ugc-dinámico fallaba. Sólo los pasos pesados lo quieren en 1.
        ENV.pop("OMP_NUM_THREADS", None)
        rc, txt = correr([PY, EDIC / "editar.py", tanda, ad, "--desde", "subs", "--seguir"], "subs_cierre", tolerar=True)
        for l in txt.splitlines():
            if re.search(r"!!|en rojo|OK —|entregable|MUERDE|cuadro_intruso|INTRUSO", l):
                print("     " + l.strip()[:200])

    # ═══ verificación final: video = voz
    d_v, n_v = dur_v(edit / "av_nosubs.mp4")
    d_s = dur_f(edit / "spine.wav")
    print(f"   [largo] av_nosubs video {d_v:.3f} s ({n_v} cuadros) vs voz {d_s:.3f} s → "
          + ("OK" if abs(d_v - d_s) <= 0.04 else "!! NO COINCIDEN"))
    if abs(d_v - d_s) > 0.04:
        aviso("el video no dura lo que la voz")
    fin = edit / "final.mp4"
    if fin.exists():
        d_f, n_f = dur_v(fin)
        print(f"   [final] final.mp4 {d_f:.3f} s ({n_f} cuadros)")
    ent = ENTREGA / f"{tanda.name}-{ad}.mp4"
    if ent.exists():
        d_e, n_e = dur_v(ent)
        print(f"   [entregable] {ent} {d_e:.3f} s ({n_e} cuadros)")
    contra = val("--contra")
    if contra:
        comparar(edit, Path(contra))
    print(f"=== listo en {time.time() - T0:.0f} s · avisos: {len(AVISOS)}")
    for x in AVISOS:
        print("   ⚠ " + x)
    return 0


def comparar(edit, ref):
    """Guarda de calidad: este edit/ contra uno ENTREGADO (tolerancia 1 cuadro en tiempos de capa)."""
    print(f"   [contra] {ref}")
    for nombre in ("compose.json", "zooms.json", "_broll_extra.json", "split.json"):
        if not (edit / nombre).exists() or not (ref / nombre).exists():
            continue
        x, y = jload(edit / nombre), jload(ref / nombre)
        tx, ty = [], []

        def recorre(o, dst):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("t0", "t1") and isinstance(v, (int, float)):
                        dst.append((k, float(v)))
                    elif k == "split" and isinstance(v, list):
                        dst.extend(("split", float(q)) for q in v)
                    else:
                        recorre(v, dst)
            elif isinstance(o, list):
                for v in o:
                    recorre(v, dst)
        recorre(x, tx)
        recorre(y, ty)
        if len(tx) != len(ty):
            print(f"     {nombre}: {len(tx)} tiempos vs {len(ty)} entregados (distinta cantidad de capas)")
            continue
        peor = max((abs(a[1] - b[1]) for a, b in zip(tx, ty)), default=0.0)
        malos = [(a[1], b[1]) for a, b in zip(tx, ty) if abs(a[1] - b[1]) > 1.001 / FPS]
        print(f"     {nombre}: {len(tx)} tiempos · peor diferencia {peor * FPS:.2f} cuadros · >1 cuadro: {malos[:6]}")
    for nombre in ("av_nosubs.mp4", "final.mp4"):
        if (edit / nombre).exists() and (ref / nombre).exists():
            a_, b_ = dur_v(edit / nombre), dur_v(ref / nombre)
            print(f"     {nombre}: {a_[0]:.3f} s / {a_[1]} cuadros  vs  entregado {b_[0]:.3f} s / {b_[1]} cuadros")
    if (edit / "timeline.json").exists() and (ref / "timeline.json").exists():
        a_, b_ = jload(edit / "timeline.json"), jload(ref / "timeline.json")
        print(f"     timeline.out_end {a_['out_end']} vs {b_['out_end']}")


if __name__ == "__main__":
    sys.exit(main())
