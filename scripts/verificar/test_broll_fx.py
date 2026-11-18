# -*- coding: utf-8 -*-
"""Test del b-roll ESPEJO + MOSAICO 2×2 + reuso «como la ref» (07-11) — en los TRES motores que dibujan b-roll.

    .venv-voz/Scripts/python.exe -P scripts/verificar/test_broll_fx.py               # todo (≈ 3-5 min)
    .venv-voz/Scripts/python.exe -P scripts/verificar/test_broll_fx.py --solo-motor  # sólo build.py
    ... --dir <carpeta>   arma todo ahí y lo deja (default: temporal que se borra)

Sale con código 1 si algo falla. ⛔ SE CORRE DESPUÉS DE TOCAR `broll_fx.py`, el bloque de inserts de `build.py`,
`clip_vf`/modo full de `split_aroll.py` o el render de beats de `build_av.py`.

⛔ POR QUÉ (Leandro 07-11): en las réplicas, donde la ref reusa, espeja o mosaiquea un clip, la edición hace lo mismo.
Un espejo que no espeja o un cuadrante cambiado de lugar NO lo ve ningún gate (el video sale, dura lo que tiene que
durar, los controles dan verde): se prueba contra una verdad conocida —b-rolls REALES del banco (sólo lectura) y la
correlación de cada cuadro de salida con el clip fuente derecho y espejado—.

CAPA 1 · build.py (job `broll_fx`): a-roll sintético (la voz de test_cortes) + 3 b-rolls reales: 1 reuso simple
  (mismo archivo en dos ix), 1 espejado, 1 mosaico con 2 cuadrantes espejados. Verifica:
  · el cuadro del medio del espejado correlaciona más con la fuente ESPEJADA que con la derecha;
  · cada cuarto del mosaico correlaciona con SU clip (y espejado donde corresponde) mejor que con cualquier otro;
  · duración, cuadros y `ins` del timeline idénticos a un build sin fx;
  · el control de repetidos pasa con `reuso_ref` (imprime «reuso como la ref») y MARCA sin él (mismo video igual);
  · un job VIEJO sin `broll_fx` da el MISMO video que el build.py de antes del cambio (framemd5 de TODOS los cuadros
    y del audio), contra el backup `_backup-motor/2026-11-07-broll-fx/skill-edicion-aroll/build.py`;
  · un `broll_fx` mal declarado (ix fuera de `broll`, clave desconocida, cuadrante null o inexistente) corta al arrancar.
CAPA 2 · split_aroll.py (claves del plano): espejo + mosaico en modo full sobre la base de la capa 1.
CAPA 3 · build_av.py (claves del beat): espejo + mosaico sobre una VO sintética.
CAPA 4 · los controles de «mismo clip repetido» del banco (plan_broll REPETIDO, broll_reuso_founder REP).
"""
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import test_cortes as TC  # noqa: E402  (síntesis de voz con la verdad conocida: armar, a_mp4, S, W)

SKILL = Path.home() / ".claude" / "skills" / "edicion-aroll"
BUILD = SKILL / "build.py"
BUILD_AV = Path.home() / ".claude" / "skills" / "ugc-broll-ad" / "build_av.py"
SPLIT = REPO / "scripts" / "componer" / "split_aroll.py"
VIEJO = REPO / "_backup-motor" / "2026-11-07-broll-fx" / "skill-edicion-aroll" / "build.py"
sys.path.insert(0, str(SKILL))
import broll_fx as BFX  # noqa: E402

BANCO = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
# 3 clips REALES y ASIMÉTRICOS (un frasco centrado no sirve: espejado se ve igual). Sólo se leen.
CLIPS = {"A": BANCO / "insomnio/ugc/Bedside_clock_turning_3_00_202607181135.mp4",      # reloj a la izquierda
         "B": BANCO / "ingredientes/real/Hand_lifting_dried_ginkgo_leaves_202609082139.mp4",  # guante desde la izq.
         "C": BANCO / "oido/ciencia/Clip_Plano_detalle__1783387557122.mp4"}               # pizarra a la derecha
FPS = 30
ENV = {**os.environ, "PYTHONUTF8": "1", "EDICION_NO_NVENC": "1"}   # libx264 = determinista (framemd5 comparable)
GW, GH = 135, 240        # tamaño de comparación (9:16)
FALLAS = []


def ok(cond, msg):
    print(f"   {'ok ' if cond else '!! '} {msg}")
    if not cond:
        FALLAS.append(msg)
    return cond


def correr(cmd, cwd=None, extra_env=None):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env={**ENV, **(extra_env or {})}, cwd=cwd)


# ─────────────────────────── medir ───────────────────────────
def gris(video, w, h):
    """TODOS los cuadros del video en gris w×h (float32) — índice = número de cuadro."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"scale={w}:{h}:flags=area,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w).astype(np.float32)


def corr(a, b):
    a = a - a.mean(); b = b - b.mean()
    d = float(np.sqrt((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 1e-6 else 0.0


def mejor(frame, fuente):
    """(mejor correlación con la fuente derecha, mejor con la fuente espejada) sobre TODOS sus cuadros."""
    der = max(corr(frame, f) for f in fuente)
    esp = max(corr(frame, f[:, ::-1]) for f in fuente)
    return der, esp


def md5s(video, stream):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-map", f"0:{stream}", "-f", "framemd5", "-"],
                         capture_output=True, text=True).stdout
    return [ln.split(",")[-1].strip() for ln in out.splitlines() if ln and not ln.startswith("#")]


def cuadros(video):
    return BFX.contar_cuadros(video)


def duracion(video):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(video)], capture_output=True, text=True).stdout.strip() or 0)


FUENTES = {}


def fuente(k, w=GW, h=GH):
    if (k, w, h) not in FUENTES:
        FUENTES[(k, w, h)] = gris(CLIPS[k], w, h)
    return FUENTES[(k, w, h)]


def chequear_espejo(frame, k, que):
    der, esp = mejor(frame, fuente(k, frame.shape[1], frame.shape[0]))
    ok(esp > der + 0.05 and esp > 0.8, f"{que}: espejado {esp:.3f} > derecho {der:.3f} (clip {k})")


def chequear_mosaico(frame, esperado, que):
    """esperado = [(clip, espejado)] TL, TR, BL, BR. Cada cuarto tiene que parecerse MÁS a su clip/orientación que a
    cualquier otra combinación (3 clips × 2 orientaciones)."""
    h, w = frame.shape
    cuartos = [frame[:h // 2, :w // 2], frame[:h // 2, w // 2:], frame[h // 2:, :w // 2], frame[h // 2:, w // 2:]]
    for nom, q, (k, e) in zip(BFX.CUADRANTES, cuartos, esperado):
        tabla = {}
        for kk in CLIPS:
            d, s = mejor(q, fuente(kk, q.shape[1], q.shape[0]))
            tabla[(kk, False)], tabla[(kk, True)] = d, s
        gan = max(tabla, key=tabla.get)
        otra = tabla[(k, not e)]
        ok(gan == (k, e) and tabla[(k, e)] > 0.8,
           f"{que} {nom}: {k}{' espejado' if e else ''} {tabla[(k, e)]:.3f} (la otra orientación {otra:.3f}; "
           f"mejor de todas: {gan[0]}{' esp.' if gan[1] else ''})")


# ─────────────────────────── capa 1: build.py ───────────────────────────
def armar_aroll(c1):
    """a-roll sintético: 14 palabras seguidas (~7,5 s de voz) sobre color plano 720×1280."""
    pal = "uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce.".split()
    ev = [TC.S(.40)]
    for i, p in enumerate(pal):
        ev.append(TC.W(p, .42, .06 if not p.endswith(".") else .08))
        ev.append(TC.S(.05 if not p.endswith(".") else 1.0))
    audio, ver, ws = TC.armar(ev)
    (c1 / "edit" / "transcripts").mkdir(parents=True, exist_ok=True)
    TC.a_mp4(audio, c1 / "aroll.mp4")
    json.dump({"words": ws}, io.open(c1 / "edit" / "transcripts" / "aroll.json", "w", encoding="utf-8"))
    return " ".join(pal)


BROLL = {"1": str(CLIPS["A"]), "2": str(CLIPS["B"]), "3": str(CLIPS["A"]), "4": str(CLIPS["C"]), "5": str(CLIPS["C"])}
# segundos FUENTE del take (sin snap: 4.º elemento True; `snap_valle` apagado → posiciones fijas)
INSERTS = [[1.00, 1.00, "1", True], [2.30, 1.00, "2", True], [3.60, 1.00, "3", True], [4.90, 1.20, "4", True]]
FX = {"2": {"espejo": True, "reuso_ref": "TEST P2 = P1 espejado"},
      "3": {"reuso_ref": "TEST P3 = P1"},
      "4": {"mosaico": ["4", "1", "2", "5"], "espejo": [False, True, False, True], "reuso_ref": "TEST P4 mosaico"}}
# lo que tiene que verse en el mosaico: TL = C, TR = A espejado, BL = B, BR = C espejado
MOSAICO_ESPERADO = [("C", False), ("A", True), ("B", False), ("C", True)]


def job(c1, g, fx=None):
    j = {"type": "aroll", "root": str(c1), "clips_dir": ".", "transitions": False, "snap_valle": False,
         "ledger_ok": True, "broll": dict(BROLL), "inserts": {"aroll": [list(x) for x in INSERTS]},
         "takes": [{"m": "aroll", "g": g, "fin_por_guion": True, "tail": 0.05}]}
    if fx is not None:
        j["broll_fx"] = fx
    return j


def build(c1, nombre, j, motor=BUILD):
    """Corre el motor sobre una COPIA del edit/ (cada variante en su carpeta) → (rc, salida, carpeta edit)."""
    ed = c1 / f"edit_{nombre}"
    if ed.exists():
        shutil.rmtree(ed)
    shutil.copytree(c1 / "edit", ed, ignore=shutil.ignore_patterns("segs", "*.mp4", "job.json", "timeline.json"))
    (ed / "job.json").write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
    extra = None
    if motor != BUILD:   # el backup no vive al lado de venc.py / scripts/ritmo_envolvente.py
        extra = {"PYTHONPATH": os.pathsep.join([str(SKILL), str(SKILL / "scripts")])}
    r = correr([sys.executable, str(motor), str(ed / "job.json")], extra_env=extra)
    return r.returncode, (r.stdout or "") + (r.stderr or ""), ed


def capa_motor(base):
    print("=== CAPA 1 · build.py (job `broll_fx`) — a-roll sintético + b-rolls reales del banco\n")
    c1 = base / "c1"
    g = armar_aroll(c1)
    print(f"   a-roll sintético {duracion(c1 / 'aroll.mp4'):.2f} s · b-rolls: "
          + ", ".join(f"{k}={p.name[:34]}" for k, p in CLIPS.items()))

    # 1) validación al arrancar (no renderiza nada)
    malos = [("ix fuera de `broll`", {"9": {"espejo": True}}, "no está en `broll`"),
             ("clave desconocida", {"2": {"espejar": True}}, "desconocida"),
             ("cuadrante null", {"4": {"mosaico": ["4", None, "2", "5"]}}, "cuadrante TR"),
             ("cuadrante que no existe", {"4": {"mosaico": ["4", "1", "2", "99"]}}, "cuadrante BR"),
             ("mosaico de 3", {"4": {"mosaico": ["4", "1", "2"]}}, "lista de 4"),
             ("broll[ix] ≠ 1.er cuadrante", {"4": {"mosaico": ["1", "1", "2", "5"]}}, "1.er cuadrante")]
    for que, fx, aguja in malos:
        rc, out, _ = build(c1, "malo", job(c1, g, fx))
        ok(rc != 0 and aguja in out and "av_nosubs" not in out.splitlines()[-1], f"valida al arrancar: {que} → corta (rc {rc})")

    # 2) los builds
    print()
    res = {}
    for nombre, fx, motor in (("viejo", None, BUILD), ("viejo_prefx", None, VIEJO), ("fx", FX, BUILD),
                              ("fx_sin_decl", {k: {kk: vv for kk, vv in v.items() if kk != "reuso_ref"}
                                               for k, v in FX.items()}, BUILD)):
        if motor == VIEJO and not VIEJO.exists():
            print(f"   (no está el backup {VIEJO}: no se compara contra el motor de antes)")
            continue
        rc, out, ed = build(c1, nombre, job(c1, g, fx), motor)
        if not ok(rc == 0 and (ed / "av_nosubs.mp4").exists(), f"build «{nombre}» terminó (rc {rc})"):
            print(out[-2500:])
            continue
        res[nombre] = (out, ed)
    if not {"viejo", "fx"} <= set(res):
        return False, None

    av0, avf = res["viejo"][1] / "av_nosubs.mp4", res["fx"][1] / "av_nosubs.mp4"
    tl0 = json.load(io.open(res["viejo"][1] / "timeline.json", encoding="utf-8"))
    tlf = json.load(io.open(res["fx"][1] / "timeline.json", encoding="utf-8"))
    n0, nf = cuadros(av0), cuadros(avf)
    print()
    ok(n0 == nf and n0 > 0, f"cuadros con fx = sin fx ({nf} = {n0})")
    ok(abs(duracion(av0) - duracion(avf)) < 1e-3, f"duración con fx = sin fx ({duracion(avf):.3f} = {duracion(av0):.3f} s)")
    ins0 = [x for t in tl0["takes"] for x in t["ins"]]
    insf = [x for t in tlf["takes"] for x in t["ins"]]
    ok(ins0 == insf and len(insf) == 4, f"los 4 inserts caen en el mismo lugar ({insf})")
    G = gris(avf, GW * 2, GH * 2)   # 270×480: el cuarto del mosaico = 135×240
    Gs = gris(avf, GW, GH)
    por_ix = {x[2]: x for x in insf}

    def medio(ix):
        t0, t1 = por_ix[ix][0], por_ix[ix][1]
        return round((t0 + t1) / 2 * FPS)
    print()
    chequear_espejo(Gs[medio("2")], "B", "ix 2 espejado (cuadro del medio)")
    d, e = mejor(Gs[medio("1")], fuente("A"))
    ok(d > e + 0.05, f"ix 1 SIN espejo sigue derecho: derecho {d:.3f} > espejado {e:.3f}")
    d, e = mejor(Gs[medio("3")], fuente("A"))
    ok(d > e + 0.05 and d > 0.8, f"ix 3 reuso simple (mismo archivo que ix 1) derecho: {d:.3f} > {e:.3f}")
    chequear_mosaico(G[medio("4")], MOSAICO_ESPERADO, "ix 4 mosaico")
    # el borde entre cuadrantes: PEGADOS (sin línea de color ni margen) — la fila/columna del corte no es plana
    fr4 = G[medio("4")]
    ok(fr4[:, GW - 1:GW + 1].std() > 3 and fr4[GH - 1:GH + 1, :].std() > 3,
       "cuadrantes pegados, sin línea de separación (la costura no es una franja plana)")

    # 3) controles: con reuso_ref pasa e imprime, sin él marca (y el video es el mismo)
    print()
    outf = res["fx"][0]
    ok(outf.count("reuso como la ref") >= 3, f"con `reuso_ref`: imprime «reuso como la ref» ({outf.count('reuso como la ref')} usos)")
    ok("mismo clip repetido" not in outf, "con `reuso_ref`: NO marca «mismo clip repetido»")
    if "fx_sin_decl" in res:
        outs = res["fx_sin_decl"][0]
        ok("mismo clip repetido" in outs and CLIPS["A"].name.lower() in outs.lower() and CLIPS["B"].name.lower() in outs.lower(),
           "sin `reuso_ref`: MARCA «mismo clip repetido» (el reloj y el ginkgo)")
        ok(md5s(res["fx_sin_decl"][1] / "av_nosubs.mp4", "v") == md5s(avf, "v"),
           "`reuso_ref` no cambia el render (mismos cuadros con y sin la declaración)")
    out0 = res["viejo"][0]
    ok("mismo clip repetido" in out0, "job viejo (clip A en ix 1 y 3, sin declarar) → lo marca como aviso, no corta")

    # 4) job VIEJO = mismo video que el motor de antes
    if "viejo_prefx" in res:
        avp = res["viejo_prefx"][1] / "av_nosubs.mp4"
        mv0, mvp = md5s(av0, "v"), md5s(avp, "v")
        ma0, map_ = md5s(av0, "a"), md5s(avp, "a")
        ok(mv0 == mvp and len(mv0) == n0, f"job sin broll_fx = MISMO video que el build.py de antes: {len(mv0)} cuadros, "
                                          f"framemd5 {'idénticos' if mv0 == mvp else 'DISTINTOS'}")
        ok(ma0 == map_, f"… y el mismo audio (framemd5 de {len(ma0)} paquetes)")
        tlp = json.load(io.open(res["viejo_prefx"][1] / "timeline.json", encoding="utf-8"))
        ok(tlp == tl0, "… y el mismo timeline.json")
    return True, res["viejo"][1]


# ─────────────────────────── capa 2: split_aroll.py ───────────────────────────
def capa_split(base, ed_viejo):
    print("\n=== CAPA 2 · split_aroll.py (claves del plano: espejo, mosaico, reuso_ref)\n")
    pz = base / "split" / "pz"
    ed = pz / "edit"
    if pz.parent.exists():
        shutil.rmtree(pz.parent)
    shutil.copytree(ed_viejo, ed, ignore=shutil.ignore_patterns("segs", "_split_aroll*"))
    (pz / "aroll.mp4").write_bytes((base / "c1" / "aroll.mp4").read_bytes())
    A, B, C = (str(CLIPS[k]).replace("\\", "/") for k in "ABC")
    planos = [{"t0": 0.6, "t1": 1.6, "modo": "full", "clip": A, "in": 1.0},
              {"t0": 2.0, "t1": 3.0, "modo": "full", "clip": B, "in": 0.5, "espejo": True, "reuso_ref": "TEST espejo"},
              {"t0": 3.4, "t1": 4.6, "modo": "full", "clip": C, "in": 0.5, "mosaico": [C, A, B, C],
               "espejo": [False, True, False, True], "mosaico_in": [0.5, 1.0, 0.5, 2.0], "reuso_ref": "TEST mosaico"}]
    (ed / "split.json").write_text(json.dumps({"planos": planos}, ensure_ascii=False, indent=1), encoding="utf-8")
    n_base = cuadros(ed / "av_nosubs.mp4")
    r = correr([sys.executable, str(SPLIT), str(ed)])
    out = (r.stdout or "") + (r.stderr or "")
    if not ok(r.returncode == 0, f"split_aroll terminó (rc {r.returncode})"):
        print(out[-2500:])
        return False
    av = ed / "av_nosubs.mp4"
    ok(cuadros(av) == n_base, f"mismos cuadros que la base ({cuadros(av)} = {n_base})")
    S = json.load(io.open(ed / "split.json", encoding="utf-8"))   # anclar_broll puede mover bordes: se mide lo anclado
    pl = sorted(S["planos"], key=lambda p: p["t0"])
    Gs, G = gris(av, GW, GH), gris(av, GW * 2, GH * 2)
    mid = lambda p: round((p["t0"] + p["t1"]) / 2 * FPS)  # noqa: E731
    d, e = mejor(Gs[mid(pl[0])], fuente("A"))
    ok(d > e + 0.05, f"plano sin espejo derecho: {d:.3f} > {e:.3f}")
    chequear_espejo(Gs[mid(pl[1])], "B", "plano espejado (cuadro del medio)")
    chequear_mosaico(G[mid(pl[2])], MOSAICO_ESPERADO, "plano mosaico")
    modos = json.load(io.open(ed / "split_modos.json", encoding="utf-8"))
    ok(any(m.get("mosaico") for m in modos) and any(m.get("espejo") is True for m in modos),
       "split_modos.json registra espejo y mosaico")
    ok("reuso como la ref" in out, "imprime «reuso como la ref»")
    # una clave mal puesta corta antes de renderizar
    planos[2]["modo"] = "split"
    (ed / "split.json").write_text(json.dumps({"planos": planos}, ensure_ascii=False, indent=1), encoding="utf-8")
    r2 = correr([sys.executable, str(SPLIT), str(ed)])
    ok(r2.returncode != 0 and "mosaico" in ((r2.stdout or "") + (r2.stderr or "")), "mosaico en modo split → corta con mensaje")
    return True


# ─────────────────────────── capa 3: build_av.py ───────────────────────────
def capa_vo(base):
    print("\n=== CAPA 3 · build_av.py (claves del beat: espejo, mosaico, reuso_ref)\n")
    pz = base / "vo" / "c1"
    if pz.parent.exists():
        shutil.rmtree(pz.parent)
    (pz / "edit" / "transcripts").mkdir(parents=True)
    ev = [TC.S(.30)]
    for p in "uno dos tres cuatro cinco seis siete ocho.".split():
        ev += [TC.W(p, .40, .06), TC.S(.05)]
    ev.append(TC.S(.40))
    audio, _, ws = TC.armar(ev)
    with wave.open(str(pz / "vo.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(TC.SR)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
    (pz / "edit" / "transcripts" / "vo.json").write_text(json.dumps({"words": ws}), encoding="utf-8")
    A, B, C = (str(CLIPS[k]).replace("\\", "/") for k in "ABC")
    t = [ws[0]["start"] - 0.2, ws[2]["start"], ws[4]["start"], ws[6]["start"]]
    sb = {"root": str(pz), "audio": "vo.wav", "fps": 30, "w": 1080, "h": 1920, "huecos": "legacy",
          "beats": [{"t": 0.0, "clip": A, "in": 0.5},
                    {"t": t[1], "clip": B, "in": 0.5, "espejo": True, "reuso_ref": "TEST espejo"},
                    {"t": t[2], "clip": C, "in": 0.5, "mosaico": [C, A, B, C], "espejo": [False, True, False, True],
                     "mosaico_in": [0.5, 1.0, 0.5, 2.0], "reuso_ref": "TEST mosaico"},
                    {"t": t[3], "clip": A, "in": 3.0}]}
    sp = pz / "storyboard.json"
    sp.write_text(json.dumps(sb, ensure_ascii=False), encoding="utf-8")
    r = correr([sys.executable, str(BUILD_AV), str(sp)])
    out = (r.stdout or "") + (r.stderr or "")
    if not ok(r.returncode == 0, f"build_av terminó (rc {r.returncode})"):
        print(out[-2500:])
        return False
    tl = json.load(io.open(pz / "edit" / "timeline.json", encoding="utf-8"))
    bs = tl["beats"]
    vc = pz / "edit" / "video_concat.mp4"
    ok(cuadros(vc) == sum(b["frames"] for b in bs), f"cuadros = suma de los beats ({cuadros(vc)})")
    for b in bs:
        sg = pz / "edit" / "segs" / f"seg_{b['i']:02d}.mp4"
        if b["i"] in (1, 2):
            ok(cuadros(sg) == b["frames"], f"beat {b['i']}: {cuadros(sg)} cuadros exactos de {b['frames']}")
    Gs, G = gris(vc, GW, GH), gris(vc, GW * 2, GH * 2)
    mid = lambda b: round((b["out"][0] + b["out"][1]) / 2 * FPS)  # noqa: E731
    chequear_espejo(Gs[mid(bs[1])], "B", "beat espejado (cuadro del medio)")
    chequear_mosaico(G[mid(bs[2])], MOSAICO_ESPERADO, "beat mosaico")
    ok(bs[2].get("mosaico") and bs[1].get("espejo") is True and bs[2].get("reuso_ref"),
       "timeline.json registra espejo / mosaico / reuso_ref del beat")
    ok("reuso como la ref" in out, "imprime «reuso como la ref»")
    sb["beats"][2]["mosaico"] = [C, A, None, C]
    sp.write_text(json.dumps(sb, ensure_ascii=False), encoding="utf-8")
    r2 = correr([sys.executable, str(BUILD_AV), str(sp)])
    ok(r2.returncode != 0 and "cuadrante BL" in ((r2.stdout or "") + (r2.stderr or "")),
       "cuadrante null → corta con mensaje")
    return True


# ─────────────────────────── capa 4: controles del banco ───────────────────────────
def capa_controles():
    print("\n=== CAPA 4 · controles de «mismo clip repetido» (aceptan reuso_ref, marcan sin él)\n")
    sys.path.insert(0, str(REPO / "scripts" / "banco"))
    from collections import Counter
    import broll_reuso_founder as BRF
    A, B = (str(CLIPS[k]).replace("\\", "/") for k in "AB")
    con = {"planos": [{"clip": A}, {"clip": A, "reuso_ref": "S05 P26 = P7"},
                      {"clip": B, "mosaico": [B, A, B, A], "reuso_ref": "S05 P125"}]}
    sin = {"planos": [{"clip": A}, {"clip": A}, {"clip": B, "mosaico": [B, A, B, A]}]}
    for nom, d, quiere in (("con reuso_ref", con, False), ("sin reuso_ref", sin, True)):
        s, dcl = Counter(), Counter()
        BRF.claves_json(d, s, dcl)
        rep = any(v > 1 for v in s.values())
        ok(rep == quiere, f"broll_reuso_founder {nom}: {'MARCA' if rep else 'pasa'} (sin declarar {dict(s)}, "
                          f"declarados {dict(dcl)})")
    try:
        import plan_broll as PB
    except Exception as ex:
        ok(False, f"no pude importar plan_broll ({ex})")
        return
    cut_con = [{"clip": A}, {"clip": A, "reuso_ref": "S05 P26 = P7"}, {"clip": B, "espejo": True, "reuso_ref": "x"}]
    cut_sin = [{"clip": A}, {"clip": A}, {"clip": B}]
    r1, d1 = PB.repetidos_plan(cut_con)
    r2, _ = PB.repetidos_plan(cut_sin)
    ok(not r1 and len(d1) == 2, f"plan_broll REPETIDO con reuso_ref: pasa ({len(d1)} declarados)")
    ok(bool(r2), f"plan_broll REPETIDO sin reuso_ref: marca {r2}")


def main():
    falta = [k for k, p in CLIPS.items() if not p.exists()]
    if falta:
        print(f"!! faltan b-rolls reales del banco: {[str(CLIPS[k]) for k in falta]}")
        return 1
    dir_ = next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--dir" and i + 1 < len(sys.argv)), None)
    base = Path(dir_) if dir_ else Path(tempfile.mkdtemp(prefix="test_broll_fx_"))
    base.mkdir(parents=True, exist_ok=True)
    try:
        hecho, ed_viejo = capa_motor(base)
        if "--solo-motor" not in sys.argv:
            if ed_viejo is not None:
                capa_split(base, ed_viejo)
            capa_vo(base)
            capa_controles()
    finally:
        if not dir_:
            shutil.rmtree(base, ignore_errors=True)
    print("\n" + "=" * 60)
    if FALLAS:
        print(f"!! FALLA — {len(FALLAS)} chequeo(s) en rojo:")
        for f in FALLAS:
            print(f"   - {f}")
        return 1
    print("OK — espejo, mosaico y reuso «como la ref» pasan en los motores probados" + (f" (dejado en {base})" if dir_ else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
