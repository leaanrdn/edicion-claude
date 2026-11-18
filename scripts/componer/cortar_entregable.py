# -*- coding: utf-8 -*-
"""cortar_entregable.py — QUITAR UN TRAMO del entregable (pausa con basura) cortando el mp4 EN EL PUNTO, sin re-render total (19-10).

    python scripts/componer/parche_ventana.py <proy> adN --quitar T0 T1 [--quitar T0' T1'] [--salida DIR] [--final-anterior X.mp4]
        [--entregar-como …-v6.mp4 --aplicar]        # T = segundos del VIDEO ENTREGADO; se pasan a cuadros UNA vez (round(t·30))
    python scripts/componer/parche_ventana.py <proy> adN --pausa T --tipo punto|coma [...]   # acorta la pausa de T al hueco de la casa

Cómo: el video se corta por cuadros enteros. Fuera de las ventanas los paquetes H.264 se COPIAN; cada costura es una ventana de
GOP a GOP (cuadros clave del entregable, ≥ 3 cuadros de solape) que se re-codifica con el MISMO codificador y se empalma
(`video_au`-style, por paquetes, pts/dts corridos). El audio se decodifica, se quita el tramo en MUESTRAS (fundido de 3 ms a cada lado,
mismo largo exacto que el video) y se re-codifica AAC 192k UNA vez. Nada se re-renderiza: los subtítulos, carteles, b-roll y capas ya
están en los cuadros.
--pausa: mide la envolvente (hp 300 Hz, la del motor), toma la pausa que rodea a T, busca el tramo LIMPIO de tipo (0,185/0,080 s; el
punto de una réplica PAUSADA = la pausa de su ref, `comun/costura.py`, 16-11) más silencioso y quita el resto (basura: click, respiración).
NO SOPORTADO (sale con error ANTES de escribir): el tramo tiene VOZ · una luz del fx o la entrada/salida animada de un cartel cae en la
costura · GOP irregular · entregable con música sin `--sin-musica`... (el audio se corta igual, la música también se corta: ver LEEME).
Gates (rojo = no se entrega): q1 largo = viejo − quitado · q2 cuadros decodificados IDÉNTICOS fuera de las ventanas (con el corrimiento) ·
q3 solape en cada costura PSNR ≥ 37 dB · q4 salto de imagen en la costura (aviso/rojo si ≫ lo habitual) · q5 audio nuevo = audio viejo
empalmado (desfase 0 ±1 ms en todas las ventanas) y largo = video ±1 cuadro · q6 costura medida con `aire_bloques.costura` = objetivo ±0,03 (si hay
tipo) · q7 micro_plano sobre el estado remapeado (`remap_cuadros.py` en la COPIA).
El estado del proyecto (job/split/compose/_edicion) se remapea con `remap_cuadros.py` SÓLO con --aplicar; la base de video (av_nosubs…) NO se corta:
`parche_ventana` lo detecta (largo ≠ entregable) y manda a la ruta completa. `job.takes[].removed` NO se actualiza: si se re-hace con build vuelve la pausa.
"""
import json
import math
import os
import shutil
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import parche_ventana as PV  # noqa: E402
import aire_bloques as AB  # noqa: E402
import parche_integridad as PI  # noqa: E402

VA = PV.VA
FPS = 30
OBJ = {"punto": 0.185, "coma": 0.080}   # = comun/costura.OBJETIVO; `desde_parche` lo fija POR PIEZA (réplica PAUSADA, 16-11)
T0 = time.time()


def fr(t):
    return int(round(float(t) * FPS))


# ───────────────────────────────────────────────────────── audio
def pcm(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0",
                        str(path)], capture_output=True, text=True).stdout.strip().split(",")
    sr, ch = int(r[0]), int(r[1])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-f", "s16le", "-ac", str(ch), "-ar", str(sr), "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).reshape(-1, ch).copy(), sr, ch


def cortar_pcm(x, sr, cuts):
    """quita [a,b) cuadros (muestras exactas) con fundido de 3 ms a cada lado de la costura (el largo no cambia por el fundido)."""
    spf = sr // FPS
    f = max(1, int(0.003 * sr))
    partes, pos = [], 0
    for a, b in cuts:
        seg = x[pos:a * spf].astype(np.float32)
        seg[-f:] *= np.linspace(1, 0, f)[:, None]
        partes.append(seg)
        pos = b * spf
    seg = x[pos:].astype(np.float32)
    seg[:f] *= np.linspace(0, 1, f)[:, None]
    partes.append(seg)
    return np.clip(np.concatenate(partes), -32768, 32767).astype(np.int16)


def aac(x, sr, out):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(sr), "-ac", str(x.shape[1]), "-i", "-", "-c:a", "aac",
                        "-b:a", "192k", str(out)], input=x.tobytes(), capture_output=True)
    if r.returncode:
        sys.exit("!! aac falló: " + r.stderr.decode(errors="replace")[-800:])


# ───────────────────────────────────────────────────────── pausa auto
def proponer_pausa(final, t, tipo):
    """(cortes en cuadros, texto): la pausa que rodea a `t` → se queda el tramo LIMPIO de OBJ[tipo] s más silencioso, se quita el resto."""
    x = AB.audio(final, hp=AB.PASA_ALTOS)
    E = AB.envolvente(x)
    v = float(np.percentile(E[E > AB.AIRE_DB], 95))
    voz = E >= v - AB.SALTO_DB
    k = int(t / AB.HOP)
    if voz[k]:
        PV.no_soportado(f"--pausa {t}: ahí hay voz (envolvente {E[k]:.0f} dB, voz ≈ {v:.0f})")
    i = k
    while i > 0 and not (voz[i] and voz[i - 1]):
        i -= 1
    j = k
    while j < len(E) - 1 and not (voz[j] and voz[j + 1]):
        j += 1
    g0, g1 = i + 1, j                      # entre el fin del salto de voz de un lado y el ataque del otro
    borde = v - AB.BORDE_DB
    while g0 < g1 and E[g0] >= borde:      # la cola de la palabra (decaimiento) no se corta
        g0 += 1
    while g1 > g0 and E[g1 - 1] >= borde:  # ni el ataque de la siguiente
        g1 -= 1
    S = int(round(OBJ[tipo] / AB.HOP))
    if g1 - g0 <= S + 2:
        PV.no_soportado(f"la pausa de {t} s mide {(g1 - g0) * AB.HOP:.3f} s: ya está en {OBJ[tipo]} s o menos, nada que quitar")
    pico = [(float(E[w:w + S].max()), w) for w in range(g0, g1 - S + 1)]
    mejor, w0 = min(pico)
    a1, b1 = math.ceil(g0 * AB.HOP * FPS), math.floor(w0 * AB.HOP * FPS)
    a2, b2 = math.ceil((w0 + S) * AB.HOP * FPS), math.floor(g1 * AB.HOP * FPS)
    cortes = [c for c in ((a1, b1), (a2, b2)) if c[1] - c[0] >= 2]
    txt = (f"pausa {g0 * AB.HOP:.3f}-{g1 * AB.HOP:.3f} s ({(g1 - g0) * AB.HOP:.3f} s) · tramo limpio {w0 * AB.HOP:.3f}-{(w0 + S) * AB.HOP:.3f} s "
           f"(pico {mejor:.0f} dB; voz {v:.0f}) · se quita {cortes}")
    return cortes, txt


# ───────────────────────────────────────────────────────── empalme con cortes
def empalmar_cortes(viejo, wins, audio, salida):
    import av as pyav
    ci, ca = pyav.open(str(viejo)), pyav.open(str(audio))
    vs, as_ = ci.streams.video[0], ca.streams.audio[0]
    tick = int(Fraction(1, FPS) / vs.time_base)
    pv = [p for p in ci.demux(vs) if p.size]
    out = pyav.open(str(salida), "w", format="mp4", options={"movflags": "+faststart"})
    ov, oa = out.add_stream_from_template(vs), out.add_stream_from_template(as_)
    orden, pos, quitado = [], 0, 0

    def corrido(ps, d):
        for p in ps:
            if p.pts is not None:
                p.pts += d
            if p.dts is not None:
                p.dts += d
            orden.append(p)
    for w in wins:
        corrido(pv[pos:w["F0"]], -quitado * tick)
        cw = pyav.open(str(w["mp4"]))
        ws = cw.streams.video[0]
        if bytes(vs.codec_context.extradata or b"") != bytes(ws.codec_context.extradata or b""):
            PV.no_soportado("SPS/PPS de la ventana ≠ los del entregable: no se puede empalmar sin recodificar")
        ratio = ws.time_base / vs.time_base
        pw = [p for p in cw.demux(ws) if p.size]
        if len(pw) != w["n"]:
            sys.exit(f"!! la ventana trae {len(pw)} paquetes y se esperaban {w['n']}")
        base = (w["F0"] - quitado) * tick
        for p in pw:
            if p.pts is not None:
                p.pts = int(round(p.pts * ratio)) + base
            if p.dts is not None:
                p.dts = int(round(p.dts * ratio)) + base
            p.duration = tick
            orden.append(p)
        quitado += sum(b - a for a, b in w["cuts"])
        pos = w["F1"]
    corrido(pv[pos:], -quitado * tick)
    ult = None
    for p in orden:
        if ult is not None and p.dts is not None and p.dts <= ult:
            sys.exit(f"!! dts no creciente en el empalme ({p.dts} ≤ {ult})")
        ult = p.dts if p.dts is not None else ult
        p.stream = ov
        p.time_base = vs.time_base
        out.mux(p)
    for p in ca.demux(as_):
        if p.size:
            p.stream = oa
            out.mux(p)
    out.close()
    ci.close()
    ca.close()


def mapa_cuadros(cuts, N):
    seg, nuevo, partes = 0, 0, []
    for a, b in cuts:
        partes.append(f"{seg}-{a - 1}:{nuevo}")
        nuevo += a - seg
        seg = b
    partes.append(f"{seg}-{N - 1}:{nuevo}")
    return ",".join(partes)


def nuevo_t(t, cuts):
    n = float(t) * FPS
    sh = sum(min(max(n - a, 0), b - a) for a, b in cuts)
    return (n - sh) / FPS


def remap_estado(TC, ad, cuts, N):
    """job/split/compose/_edicion con `remap_cuadros.py` + master.ass y timeline.json (tiempos) en la carpeta TC (copia o proyecto)."""
    r = subprocess.run([PV.PY_CV2, str(AQUI / "remap_cuadros.py"), str(TC), ad, mapa_cuadros(cuts, N), "--aplicar", "--fin-nuevo",
                        f"{(N - sum(b - a for a, b in cuts)) / FPS:.3f}"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        return False, (r.stdout + r.stderr)[-600:]
    E = Path(TC) / ad / "edit"
    ass = E / "master.ass"
    if ass.exists():
        shutil.copy2(ass, str(ass) + ".pre_quitar")
        lines = []
        for ln in ass.read_text(encoding="utf-8", errors="replace").splitlines():
            if ln.startswith("Dialogue:"):
                p = ln[9:].split(",", 9)
                for k in (1, 2):
                    v = max(0.0, nuevo_t(PV._seg_ass(p[k].strip()), cuts))
                    p[k] = f"{int(v // 3600)}:{int(v % 3600 // 60):02d}:{v % 60:05.2f}"
                ln = "Dialogue:" + ",".join(p)
            lines.append(ln)
        ass.write_text("\n".join(lines), encoding="utf-8")
    tl = E / "timeline.json"
    if tl.exists():
        shutil.copy2(tl, str(tl) + ".pre_quitar")
        T = json.loads(tl.read_text(encoding="utf-8"))
        for w in T.get("words", []):
            w["s"], w["e"] = round(nuevo_t(w["s"], cuts), 3), round(nuevo_t(w["e"], cuts), 3)
        for t in T.get("takes", []):
            for k in ("out0", "out1"):
                if k in t:
                    t[k] = round(nuevo_t(t[k], cuts), 3)
        T["out_end"] = round(nuevo_t(T.get("out_end", N / FPS), cuts), 3)
        tl.write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
    return True, r.stdout[-300:]


# ───────────────────────────────────────────────────────── principal
def cortar(proy, ad, cuts, tipos, final_old, ST, ed_p, E, ruido_declarado=False):
    WK = ST / "_work"
    WK.mkdir(parents=True, exist_ok=True)
    d_au, au = VA.leer_au(final_old)
    idr = VA.idr(au)
    N = len(au)
    gaps = [b - a for a, b in zip(idr + [N], idr[1:] + [N])] if idr else [N]
    if max(gaps) > 31:
        PV.no_soportado(f"el entregable tiene GOP irregular (máx {max(gaps)} cuadros): parchear una ventana con parche_ventana.py (lo re-exporta con GOP 30) y reintentar")
    cuts = sorted(cuts)
    for (a, b), (a2, b2) in zip(cuts, cuts[1:]):
        if b >= a2:
            PV.no_soportado(f"dos tramos a quitar se tocan/pisan: {(a, b)} {(a2, b2)}")
    for a, b in cuts:
        if a < 30 or b > N - 30 or b - a < 2:
            PV.no_soportado(f"el tramo {(a, b)} cuadros queda a < 1 s de un borde o mide < 2 cuadros")
    quitado = sum(b - a for a, b in cuts)
    # 1 · el tramo no tiene VOZ (nada de cortar una palabra) · 2 · nada animado en la costura
    x = AB.audio(final_old, hp=AB.PASA_ALTOS)
    E5 = AB.envolvente(x)
    v = float(np.percentile(E5[E5 > AB.AIRE_DB], 95))
    for a, b in cuts:
        seg = E5[int(a / FPS / AB.HOP):int(b / FPS / AB.HOP)]
        if len(seg) > 1 and ((seg[:-1] >= v - AB.SALTO_DB) & (seg[1:] >= v - AB.SALTO_DB)).any():
            if ruido_declarado:
                # una respiración fuerte (≥ voz − 20 dB) la mide el instrumento de la casa como voz: SÓLO si alguien ESCUCHÓ el tramo y es basura
                print(f"   ⚠ RUIDO DECLARADO: el tramo {a / FPS:.2f}-{b / FPS:.2f} s pasa el umbral de voz (máx {seg.max():.0f} dB, voz ≈ {v:.0f}); "
                      f"se corta porque se declaró basura (respiración/click). El gate q6 mide igual el hueco que queda")
                continue
            PV.no_soportado(f"el tramo {a / FPS:.2f}-{b / FPS:.2f} s tiene VOZ (envolvente máx {seg.max():.0f} dB, voz ≈ {v:.0f}): no se corta una palabra")
    for c in PV.carteles_de(ed_p):
        h = c["hasta"] if c["hasta"] is not None else N / FPS
        for a, b in cuts:
            for lo, hi in ((c["desde"] - 0.05, c["desde"] + 0.5), (h - 0.5, h + 0.05)):
                if a / FPS < hi and b / FPS > lo:
                    PV.no_soportado(f"la costura {a / FPS:.2f}-{b / FPS:.2f} s cae en la entrada/salida animada del cartel «{c['texto'][:25]}» ({lo:.2f}-{hi:.2f})")
    o_fx, leaks, _ = PV.luces_de(E, ed_p, None)
    import fx_pass as FP
    for k, t in enumerate(leaks):
        la, lb = PV.intervalo_luz(FP, k, t)
        for a, b in cuts:
            if a < lb + 9 and b > la - 9:
                PV.no_soportado(f"la costura {a / FPS:.2f}-{b / FPS:.2f} s cae sobre una luz del fx ({t:.2f} s)")
    # ventanas de GOP a GOP
    wins = []
    for a, b in cuts:
        F0 = max([i for i in idr if i <= a - 3] or [0])
        F1 = min([i for i in idr + [N] if i >= b + 3])
        if wins and F0 <= wins[-1]["F1"]:
            wins[-1]["F1"] = max(F1, wins[-1]["F1"])
            wins[-1]["cuts"].append((a, b))
        else:
            wins.append({"F0": F0, "F1": F1, "cuts": [(a, b)]})
    inf, enc = PV.codificador(final_old, PV.parse_fx(ed_p.get("fx"))["crf"])
    tv = PV.tags_vf(inf)
    for i, w in enumerate(wins):
        sel = "*".join(f"not(between(n\\,{a - w['F0']}\\,{b - w['F0'] - 1}))" for a, b in w["cuts"])
        vf = f"trim=start_frame={w['F0']}:end_frame={w['F1']},setpts=PTS-STARTPTS,select='{sel}',setpts=N/(30*TB),format=yuv420p" + ("," + tv if tv else "")
        w["n"] = (w["F1"] - w["F0"]) - sum(b - a for a, b in w["cuts"])
        w["mp4"] = WK / f"ventana_q{i}.mp4"
        PV.run(["ffmpeg", "-y", "-v", "error", "-i", str(final_old), "-vf", vf, "-an", *enc, "-frames:v", str(w["n"]), str(w["mp4"])])
    PV.paso(f"{len(wins)} ventana(s) de costura re-codificadas", T0)
    t1 = time.time()
    xs, sr, ch = pcm(final_old)
    aud = WK / "audio_cortado.m4a"
    aac(cortar_pcm(xs, sr, cuts), sr, aud)
    PV.paso("audio cortado en muestras + AAC", t1)
    t1 = time.time()
    out = ST / "final_cortado.mp4"
    empalmar_cortes(final_old, wins, aud, out)
    PV.paso("empalme por paquetes (cuadros fuera de las ventanas copiados)", t1)

    # ── gates
    t1 = time.time()
    res = []

    def R(n, ok, d=""):
        res.append((n, ok))
        print(f"   {'verde ' if ok else 'ROJO  '} {n} — {d}")
    _, au2 = VA.leer_au(out)
    R("q1 largo = viejo − quitado", len(au2) == N - quitado, f"{len(au2)} = {N} − {quitado}")
    g_old, g_new = PI.leer_gris(final_old), PI.leer_gris(out)
    ok2, pos_o, pos_n, det = True, 0, 0, []
    for w in wins + [{"F0": N, "F1": N, "cuts": []}]:
        n = w["F0"] - pos_o
        same = n <= 0 or np.array_equal(g_old[pos_o:w["F0"]], g_new[pos_n:pos_n + n])
        ok2 &= same
        det.append((pos_o, w["F0"], same))
        pos_n += n + w["n"] if "n" in w else n
        pos_o = w["F1"]
    R("q2 cuadros decodificados idénticos fuera de las ventanas (con el corrimiento)", ok2, f"tramos {det}")
    sh = 0
    solape, saltos = [], []
    for a, b in cuts:
        idx_o = [a - 3, a - 2, a - 1, b, b + 1, b + 2]
        idx_n = [a - sh - 3, a - sh - 2, a - sh - 1, a - sh, a - sh + 1, a - sh + 2]
        co, cn = PI.leer_cuadros(final_old, idx_o), PI.leer_cuadros(out, idx_n)
        if co and cn:
            solape += [round(PI.psnr(co[i], cn[j]), 1) for i, j in zip(idx_o, idx_n)]
        loc = [float(np.abs(g_new[i + 1] - g_new[i]).mean()) for i in range(max(0, a - sh - 30), min(len(g_new) - 1, a - sh + 30)) if i != a - sh - 1]
        s = float(np.abs(g_new[a - sh] - g_new[a - sh - 1]).mean())
        saltos.append((round(s, 2), round(float(np.percentile(loc, 95)), 2)))
        sh += b - a
    R("q3 solape (3 cuadros a cada lado de la costura): PSNR ≥ 37 dB contra su cuadro viejo", bool(solape) and min(solape) >= 37, f"{solape}")
    R("q4 salto de imagen en la costura ≤ 6 × lo habitual de ±1 s (b-roll/persona que salta)", all(s <= 6 * max(p, 0.5) for s, p in saltos),
      f"(salto, p95 local) {saltos} (en escala 54×96)")
    xe = np.concatenate([xs[:, 0][:cuts[0][0] * (sr // FPS)].astype(np.float64)])  # sólo para tipo; el esperado se arma abajo
    esp = cortar_pcm(xs, sr, cuts)
    a_n = PI.audio_mono(out)
    a_e = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "s16le", "-ar", str(sr), "-ac", str(ch), "-i", "-", "-ac", "1", "-ar", str(PI.SR),
                                        "-f", "f32le", "-"], input=esp.tobytes(), capture_output=True).stdout, np.float32).astype(np.float64)
    lag = [v_ for v_ in PI.ventanas_lag(a_n, a_e, 0.5, min(len(a_n), len(a_e)) / PI.SR - 0.2) if v_[2] > 6]
    mal = [(round(t, 1), round(l, 2)) for t, l, f in lag if abs(l) > 1.0]
    R("q5 audio nuevo = audio viejo empalmado: desfase 0 ±1 ms en cada ventana de 2 s", bool(lag) and not mal, f"{len(lag)} ventanas · fuera {mal[:6]}")
    dv, da = PI.dur_stream(out, "v:0"), PI.dur_stream(out, "a:0")
    R("q5b largo del audio = largo del video (±1 cuadro)", abs(dv - da) <= 1 / FPS + 1e-4, f"video {dv:.4f} s · audio {da:.4f} s")
    xn = AB.audio(out, hp=AB.PASA_ALTOS)
    En = AB.envolvente(xn)
    sh = 0
    costuras = []
    for (a, b), tp in zip(cuts, tipos):
        s = (a - sh) / FPS
        cola, cab = AB.costura(En, s)[:2]
        costuras.append((round(s, 2), round(cola + cab, 3), tp))
        sh += b - a
    objetivo = [(g, tp) for _, g, tp in costuras if tp]
    R("q6 costura medida (cola+cabeza, instrumento de aire_bloques) = objetivo ±0,03 s", all(abs(g - OBJ[tp]) <= 0.03 for g, tp in objetivo),
      f"(t, hueco s, tipo) {costuras}" + ("" if objetivo else " · sin tipo declarado: sólo se mide"))
    PV.paso("gates q1-q6", t1)
    return out, res, N, cuts, costuras


def desde_parche(a):
    proy = PV._dlx(a.proy, True).resolve() if not Path(a.proy).is_absolute() else Path(a.proy)
    ad = a.ad
    E = proy / ad / "edit"
    import costura as COS   # 16-11 (Leandro): «punto» = el aparte de ESTA pieza (0,185 o la pausa de su ref PAUSADA)
    _o = COS.objetivo(E)
    OBJ.update({"punto": _o["aparte"], "coma": _o["seguido"]})
    from _ruta import entregable_proy
    final_old = Path(a.final_anterior) if a.final_anterior else entregable_proy(proy, ad)
    if not final_old.exists():
        PV.no_soportado(f"falta el entregable anterior {final_old}")
    ST = Path(a.salida).resolve() if a.salida else E / "_parche_quitar"
    ed = PV.rd(proy / "_edicion.json", {})
    ed_p = {**(ed.get("_default") or {}), **(ed.get(ad) or {})}
    cuts, tipos, notas = [], [], []
    for t0, t1 in (a.quitar or []):
        cuts.append((fr(t0), fr(t1)))
        tipos.append(a.tipo)
    for t in (a.pausa or []):
        if not a.tipo:
            sys.exit("!! --pausa necesita --tipo punto|coma")
        c, txt = proponer_pausa(final_old, t, a.tipo)
        print("   " + txt)
        for x in c:
            cuts.append(x)
            tipos.append(a.tipo if x is c[-1] else None)
    if not cuts:
        sys.exit("!! nada que quitar")
    orden = sorted(range(len(cuts)), key=lambda i: cuts[i])
    cuts, tipos = [cuts[i] for i in orden], [tipos[i] for i in orden]
    print(f"== cortar_entregable · {proy.name}/{ad} · quitar {[(a_ / FPS, b_ / FPS) for a_, b_ in cuts]} s · base {final_old.name} · salida {ST}")
    ST.mkdir(parents=True, exist_ok=True)
    out, res, N, cuts, costuras = cortar(proy, ad, cuts, tipos, final_old, ST, ed_p, E, bool(getattr(a, "ruido_declarado", False)))
    # estado remapeado en una COPIA + micro_plano
    t1 = time.time()
    TC, EC = PV.preparar(proy, ad, ST, None, None, None)
    ok, msg = remap_estado(TC, ad, cuts, N)
    if not ok:
        print("   ⚠ remap_cuadros en la copia falló:\n" + msg)
        res.append(("q7 remap", False))
    else:
        r = subprocess.run([PV.PY_CV2, str(EDIC / "scripts" / "verificar" / "micro_plano.py"), str(TC), ad, "--video", str(out), "--sin-scene"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        print("   " + ("verde " if r.returncode == 0 else "ROJO  ") + "q7 micro_plano sobre el estado remapeado — " + (r.stdout.strip().splitlines() or ["(sin salida)"])[-1][:200])
        res.append(("q7 micro_plano", r.returncode == 0))
    PV.paso("estado remapeado (copia) + micro_plano", t1)
    rojos = [n for n, ok_ in res if not ok_]
    (ST / "_quitar.json").write_text(json.dumps({"cortes_cuadros": cuts, "costuras": costuras, "rojos": rojos, "entregable_viejo": str(final_old),
                                                 "nuevo": str(out)}, indent=1), encoding="utf-8")
    print(f"== TOTAL {time.time() - T0:.0f} s · {'VERDE' if not rojos else 'ROJO: ' + str(rojos)} · {out}")
    if rojos:
        print("!! gates en ROJO: no se aplica")
        return 1
    if a.aplicar:
        if not a.entregar_como:
            sys.exit("!! --aplicar de un --quitar exige --entregar-como <archivo nuevo> (lo entregado no se pisa)")
        dest = Path(a.entregar_como)
        if dest.exists():
            sys.exit(f"!! {dest} ya existe")
        shutil.copy2(out, dest)
        ok, msg = remap_estado(proy, ad, cuts, N)
        print(f"   aplicado → {dest} · estado del proyecto remapeado: {ok} (respaldos *.pre_remap5 / *.pre_quitar). "
              f"⚠ av_nosubs/video_concat NO se cortaron y job.takes[].removed no lleva este corte: un build nuevo trae la pausa de vuelta")
    return 0
