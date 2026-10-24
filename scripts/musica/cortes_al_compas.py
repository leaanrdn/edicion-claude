"""cortes_al_compas.py — los cortes van SOBRE EL BEAT; pocas veces, a propósito, se juega con él.

Leandro, 2026-09-26 (pisa el criterio del 24-09, que castigaba cortar en beat como «metrónomo»):
*«mejor hablar de BEATS […] los beats son LA referencia, y por eso mismo algunas pocas veces está
bueno jugar con eso y el corte no sea exacto en beat»*. El beat es la regla; la jugada (justo antes
o justo después del golpe) es la excepción que se lee CONTRA la regla — si abunda, deja de ser
jugada y el video se despega de su música. Un corte lejos del beat no es jugada: es desenganche.

    python scripts/musica/cortes_al_compas.py <TANDA> <pieza>              # mide y avisa
    python scripts/musica/cortes_al_compas.py <TANDA> <pieza> --ajustar    # corrige compose.json

CLASES (d = corte − beat más cercano; el beat sale de `analizar_musica.ficha`):
  sobre    |d| ≤ 40 ms               EN BEAT, el default (con ★ si ese beat es el 1 del compás)
  antes    −160 ≤ d < −40 ms        jugada: el corte «llama» al golpe
  despues  40 < d ≤ 160 ms          jugada: el golpe «empuja» el corte
  libre    más lejos                fuera del beat: ni regla ni jugada
ESTRUCTURALES = fin del hook (fin del take 0) · las luces declaradas (`fx --cuts` en _edicion.json) ·
  la entrada del ÚLTIMO insert (el cierre). Van SIEMPRE sobre, idealmente en el 1 del compás.
EL CONTROL sobre los NO estructurales (24-10: rc 3 = AVISO si hay «rojo»; sin música = NO APLICA, rc 0; rc 1 = falla real):
  ⛔ fuera del beat   menos del 60 % «sobre» (el beat dejó de ser la referencia)
  ⛔ jugada de más    «antes»+«después» por encima del 25 % («algunas pocas veces»)
  ⚠ jugadas pegadas  dos jugadas seguidas (una jugada se lee contra cortes EN beat alrededor)
  ⚠ «libre»          cada corte a más de 160 ms de un beat, listado
  ⚠ sin jugada       6+ cortes y ninguno juega (vale, pero se pierde el acento)
  ⚠ estructural que no cae sobre el beat
--ajustar (sólo piezas con compose.json, las de `marco_pip.py`): mueve cada borde ≤ 100 ms —la voz
  no se toca, el b-roll sigue a 0,2-0,5 s de su palabra— para que los estructurales caigan sobre
  el beat (el 1 si está a ≤250 ms) y el resto también, salvo ~1 de cada 5 que se deja como jugada
  (alternando antes/después, nunca dos seguidas). Si el beat queda a más de 100 ms, el borde va a la
  jugada más cercana; si tampoco alcanza, queda donde estaba. Arrastra el t1 del insert
  anterior, los bordes de PIP y los carteles que coincidían. Backup en `_compose/compose_prev_compas.json`.
  Después: `marco_pip.py <edit>` → `editar.py <TANDA> <pieza> --desde subs --seguir`.
La música entra en el segundo 0 de la pista (build/marco_pip usan `atrim=0`): beat de la pista = beat del video.
"""
import json, re, shutil, subprocess, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from analizar_musica import ficha  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
RC_AVISO = 3   # rc propio del «rojo» de este control (aviso aceptado, 27-09): editar.py lo trata como aviso, no como falla
SOBRE,CERCA, MOVE = 0.04, 0.16, 0.10


def clase(t, beats, comp):
    i = int(np.argmin(np.abs(beats - t))); d = t - beats[i]
    uno = bool(len(comp)) and np.min(np.abs(comp - beats[i])) < 1e-3
    if abs(d) <= SOBRE: c = "sobre"
    elif -CERCA <= d < -SOBRE: c = "antes"
    elif SOBRE < d <= CERCA: c = "despues"
    else: c = "libre"
    return c, d, uno


def cortes_de_video(av):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(av), "-vf", "scale=108:192,signalstats,metadata=print:file=-",
                        "-an", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    dif = [float(v) for v in re.findall(r"YDIF=([\d.]+)", r)]
    out, ult = [], -9
    for f, v in enumerate(dif):
        if v > 18 and f - ult > 6:
            out.append(round(f / 30, 3)); ult = f
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    tanda = Path(a[0]) if Path(a[0]).exists() else Path.home() / "Downloads" / a[0]
    if not tanda.exists():                        # 16-10: carpeta con el TIPO (H29-REF) / en Downloads/FOUNDER/
        sys.path.append(str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        tanda = _TN.dl_o(a[0], True)
    pieza = a[1]; edit = tanda / pieza / "edit"
    J = json.load(open(edit / "job.json", encoding="utf-8"))
    E = json.load(open(tanda / "_edicion.json", encoding="utf-8")).get(pieza, {})
    # ✅ 04-10 (R68-ad4 `KeyError: 'music'`): el job mínimo de una VO sobre b-roll no traía `music` (la mezcla la
    # hace build_av con la del storyboard). Sin `music` en el job, se toma la del `storyboard.json` de la pieza.
    if not J.get("music"):
        for sbp in (tanda / pieza / "storyboard.json", edit / "storyboard.json"):
            if sbp.exists():
                J["music"] = json.load(open(sbp, encoding="utf-8")).get("music")
                break
    if not J.get("music"):
        # 24-10 (auditoría X12): sin música NO HAY beat — no aplica (verde), no es un rojo. Antes: «!!» + rc 1 en el 11/14 de las
        # corridas de qa_final de F3b (jobs con `music: ""` desde el 22-10) y tapaba los rojos reales.
        print(f"{tanda.name}-{pieza}: NO APLICA — sin `music` en el job ni en el storyboard (sin música no hay beat contra qué medir)")
        sys.exit(0)
    mus = Path(J["music"])
    if not mus.is_absolute():   # rel. al pool `MUSIC/` (lo de siempre) o, como en build_av, a la carpeta de la pieza
        mus = next((p for p in (RAIZ / "MUSIC" / mus, tanda / pieza / mus) if p.exists()), RAIZ / "MUSIC" / mus)
    F = ficha(mus); beats = np.array(F["beats"]); comp = np.array(F["compases"])
    TL = json.load(open(edit / "timeline.json", encoding="utf-8"))
    # a-roll: el fin del hook es el fin del take 0 · b-roll puro (`build_av`, sin takes): los planos
    # de `beats` son los cortes y el fin del primero hace de fin del hook (R64-c7 se cayó acá, KeyError)
    planos = TL.get("beats") if "takes" not in TL else None
    estr = {round(TL["takes"][0]["out1"], 3)} if "takes" in TL else \
           ({round(planos[0]["out"][1], 3)} if planos else set())
    m = re.search(r"--cuts\s+([\d.\s]+)", str(E.get("fx", "")))
    if m: estr |= {round(float(x), 3) for x in m.group(1).split()}
    comp_json = edit / "compose.json"
    C = json.load(open(comp_json, encoding="utf-8")) if comp_json.exists() else None
    if C:
        ins = sorted(C.get("inserts", []), key=lambda x: x["t0"])
        cuts = sorted({round(x["t0"], 3) for x in ins} | {round(x["t1"], 3) for x in ins})
        cuts = [c for c in cuts if 0.2 < c < TL["out_end"] - 0.2]
        if ins: estr.add(round(ins[-1]["t0"], 3))
        origen = "compose.json"
    elif planos:
        cuts = [round(p["out"][0], 3) for p in planos[1:]]
        estr.add(cuts[-1]) if cuts else None
        origen = "planos del storyboard (b-roll puro)"
    else:
        cuts = cortes_de_video(edit / "av_nosubs.mp4"); origen = "detectados en av_nosubs"
    esest = lambda c: any(abs(c - s) < 0.05 for s in estr)
    print(f"{tanda.name}-{pieza} · {F['pista']} · {F['bpm']:.0f} BPM (beat cada {60 / F['bpm']:.2f} s) · "
          f"{len(cuts)} cortes ({origen})")

    def informe(cuts):
        filas = [(c,) + clase(c, beats, comp) for c in cuts]
        for c, k, d, uno in filas:
            print(f"  {c:7.2f}  {k:8} {d * 1000:+5.0f} ms{' ★1' if uno and k == 'sobre' else '   '}"
                  f"{'  ← ESTRUCTURAL' if esest(c) else ''}")
        rest = [k for c, k, d, u in filas if not esest(c)]
        cnt = {k: rest.count(k) for k in ("sobre", "antes", "despues", "libre")}
        print("  reparto (no estructurales): " + " · ".join(f"{k} {v}" for k, v in cnt.items()))
        rojo, amar = [], []
        jug = cnt["antes"] + cnt["despues"]
        if rest and cnt["sobre"] / len(rest) < 0.6:
            rojo.append(f"FUERA DEL BEAT: sólo {cnt['sobre']}/{len(rest)} sobre el beat (piso 60 %)")
        if rest and jug / len(rest) > 0.25:
            rojo.append(f"JUGADA DE MÁS: {jug}/{len(rest)} antes/después (techo 25 %, «algunas pocas veces»)")
        noest = [(c, k) for c, k, _, _ in filas if not esest(c)]
        for (c0, k0), (c1, k1) in zip(noest, noest[1:]):
            if k0 in ("antes", "despues") and k1 in ("antes", "despues"):
                amar.append(f"jugadas pegadas en {c0:.2f} y {c1:.2f} s: la jugada se lee contra cortes EN beat")
        if len(rest) >= 6 and not jug: amar.append("sin jugada: todo en beat (vale; se pierde el acento)")
        for c, k, d, u in filas:
            if k == "libre" and not esest(c): amar.append(f"libre {c:.2f} s ({d * 1000:+.0f} ms): ni en beat ni jugada")
            if esest(c) and k != "sobre": amar.append(f"estructural {c:.2f} s no cae sobre el beat ({d * 1000:+.0f} ms)")
        for x in rojo: print("  ⛔ " + x)
        for x in amar: print("  ⚠ " + x)
        if not rojo and not amar: print("  ✓ en beat, con pocas jugadas")
        return rojo

    rojo = informe(cuts)
    if "--ajustar" not in sys.argv:
        sys.exit(RC_AVISO if rojo else 0)   # 24-10 (X12): «rojo» de este control = AVISO (decisión 27-09: nunca cuenta como falla); rc propio
    if not C:
        sys.exit("!! --ajustar sólo sobre piezas con compose.json (marco_pip.py)")

    # ---- ajuste: todo al beat (estructurales al 1 si se puede); ~1 de cada 5 no estructurales se
    # deja como jugada, alternando antes/después y nunca dos seguidas
    nuevos = {}; prev = []; n_rest = 0; n_jug = 0; lado = "antes"
    for c in cuts:
        cand = []   # (tiempo, clase, es_el_1) alcanzables moviendo ≤ MOVE
        for b in beats[np.abs(beats - c) < MOVE + CERCA]:
            uno = np.min(np.abs(comp - b)) < 1e-3 if len(comp) else False
            if abs(b - c) <= (0.25 if esest(c) and uno else MOVE):
                cand.append((round(float(b), 3), "sobre", uno))
            # jugada: el punto de su franja (40-160 ms del golpe) más cercano al corte, a ≤ MOVE
            for k, lo, hi in (("antes", b - CERCA, b - SOBRE - 0.01), ("despues", b + SOBRE + 0.01, b + CERCA)):
                t = round(float(min(max(c, lo), hi)), 3)
                if abs(t - c) <= MOVE: cand.append((t, k, uno))
        if not cand:
            nuevos[c] = c; prev.append(clase(c, beats, comp)[0]); continue
        s = sorted([x for x in cand if x[1] == "sobre"], key=lambda x: (not x[2], abs(x[0] - c)))
        j = sorted([x for x in cand if x[1] != "sobre"], key=lambda x: (x[1] != lado, abs(x[0] - c)))
        if esest(c):
            elegido = s[0] if s else min(cand, key=lambda x: abs(x[0] - c))
        else:
            n_rest += 1
            toca_jugar = n_jug < n_rest // 5 and prev[-1:] != ["antes"] and prev[-1:] != ["despues"]
            elegido = (j[0] if toca_jugar and j else s[0] if s else j[0])
            if elegido[1] != "sobre": n_jug += 1; lado = "despues" if elegido[1] == "antes" else "antes"
        nuevos[c] = elegido[0]; prev.append(elegido[1])
    # no dejar inserts de menos de 0,8 s
    shutil.copy(comp_json, edit / "_compose" / "compose_prev_compas.json")
    mov = lambda t: nuevos.get(round(t, 3), t)
    for sec in ("inserts", "pips", "carteles"):
        for x in C.get(sec, []):
            t0, t1 = mov(x["t0"]), mov(x["t1"])
            if t1 - t0 >= 0.8:
                if sec == "pips" and Path(x["src"]).name == "video_concat.mp4": x["src_t0"] = t0
                x["t0"], x["t1"] = t0, t1
    json.dump(C, open(comp_json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    # la LUZ va pegada a su corte: si el estructural se movió, las `--cuts` de fx se mueven con él
    if m:
        ep = tanda / "_edicion.json"; EE = json.load(open(ep, encoding="utf-8"))
        viejas = [float(x) for x in m.group(1).split()]
        nuevas = [min(nuevos.items(), key=lambda kv: abs(kv[0] - v))[1] if nuevos and
                  min(abs(k - v) for k in nuevos) < 0.05 else v for v in viejas]
        if any(abs(a_ - b_) > 0.001 for a_, b_ in zip(viejas, nuevas)):
            EE[pieza]["fx"] = re.sub(r"--cuts\s+[\d.\s]+", "--cuts " + " ".join(f"{v:.3f}" for v in nuevas) + " ",
                                    EE[pieza]["fx"]).replace("  ", " ")
            json.dump(EE, open(ep, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print(f"  luces movidas con su corte: {viejas} -> {nuevas}")
    movidos = [(c, n) for c, n in nuevos.items() if abs(c - n) > 0.001]
    print(f"\n--ajustar: {len(movidos)} bordes movidos (máx {max((abs(c - n) for c, n in movidos), default=0) * 1000:.0f} ms)")
    print("  resultado:")
    informe(sorted({mov(c) for c in cuts}))
    print(f"\n  siguiente: python scripts/componer/marco_pip.py \"{edit}\"  →  python editar.py {tanda.name} {pieza} --desde subs --seguir")


if __name__ == "__main__":
    main()
