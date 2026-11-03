"""huecos_broll.py — ¿dónde corre el talking-head SOLO más de N s? (Leandro 29-09, FOUNDER GON: «no pasar más de 5
segundos sin b-roll… cuando deja de ser pantalla dividida pasa mucho tiempo corriendo solo el talking-head»).

Cuenta como B-ROLL VISIBLE (lo que ya tiene la pieza):
  · `edit/compose.json`: `pips` (b-roll de fondo detrás del PIP) · `tramos` con modo split/pip · `inserts` a pantalla
    completa (zona 0,0,1080,1920)
  · `edit/split.json` y `edit/_compose/split*.json` (ventana `split`)
  · `edit/_broll_extra.json` — lo que se agrega en esta pasada: {"tramos": [{"t0","t1","tipo": "cutaway"|"fondo",
    "src", "zona"?}]} (cutaway = b-roll a pantalla completa; fondo = Gonza recortada sobre b-roll, `zona` = su caja)
  · `edit/_hablante.json` (tramos de b-roll full del build, zona null — ad5)
NO cuenta: el insert chico en recuadro (producto del CTA).

    python scripts/verificar/huecos_broll.py <carpeta edit/> [--max 3.0]      # o: <tanda> <pieza> (como el cierre)

⛔ 21-10 (Leandro, FOUNDER): CADA 3 s de a-roll FULL-SCREEN tiene que pasar algo distinto (reemplaza el «5 s de TH solo»).
Modelo nuevo (`main`): a-roll full = todo el video MENOS lo que no es a-roll full (split · pip · fondo/croma · b-roll full
tapando). Esos bordes CORTAN la cuenta. Dentro de cada tramo de a-roll full, EVENTOS (puntos en t0 y t1):
  zooms (`edit/zooms.json`) · presets/texto eventual (`_remotion/presets_meta.json`, `cartel_opts`/`rotulos` de _edicion.json)
  · inserts (compose.json `inserts` aun chicos, `_insert_oido.json`, `cards/cards.json`, y desde 28-10 los `insert_*` de
    `_edicion.json[adN].post_fx`, con la ventana del registro de post_fx.py).
  NO cuenta: el insert chico de producto del CTA (src/clave con cta · producto · endcard · frasco).
Rojo (rc 1) si algún intervalo entre eventos (o borde de tramo) supera --max (default 3.0). Imprime además, informativo,
los inserts con ANIMACIÓN de entrada/salida (regla «inserts EN SECO»: fade/pop/golpe) con archivo y flag.
Sin timeline/compose: usa lo que haya. `--legacy` = el modelo viejo (talking-head sin b-roll, default 5 s).
⛔ 28-10 (H67-SI ad1): el PREFIJO/SUFIJO de `prefijo_sufijo.py` (`edit/prefijo_sufijo.json`; plano mudo antes, endcard/placa
después) NO es a-roll: cuenta como cobertura («algo distinto») en los DOS modos (`prefijo_sufijo_cub`). Se mira sólo si
`--aplicar` corrió (`prefijo_s`/`sufijo_s` en timeline.json) y según el largo medido: av_nosubs compuesto con `--fuentes`
(prefijo+a-roll+sufijo) · sin `--fuentes` (sólo a-roll) · sin av_nosubs (out_end = prefijo+a-roll). Con prefijo, los datos de
edit/ (compose, split, zooms, cards, presets, timeline `ins`/words) están en tiempo del A-ROLL y se corren +prefijo_s; los de
`_edicion.json` (cartel/rótulos/post_fx) y `_insert_oido.json` van DESPUÉS de `--aplicar` (cartel → fx) y no se corren.
`cobertura(E)` (la de zoom_tramos.py) NO cambia: los zooms van en tiempo del a-roll, antes de que exista el sufijo.
"""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

def lee(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def cobertura(E, planos=None):
    """[(t0, t1, qué)] donde se ve b-roll (split · PIP · fondo · cutaway · insert full). Lo usa también zoom_tramos.py
    (Leandro 29-09: zooms SÓLO sobre a-roll solo, nunca en split/PIP/fondo/cutaway).
    `planos` (03-11, F2): los planos de split.json que todavía NO se escribieron (plan_broll mide su plan con ESTA cuenta)."""
    cub = []
    C = lee(E / "compose.json")
    cub += [(p["t0"], p["t1"], "pip") for p in C.get("pips") or []]
    for t in C.get("tramos") or []:
        m = t.get("modo", "")
        if "split" in m or "pip" in m: cub.append((t["desde"], t["hasta"], m))
    for i in C.get("inserts") or []:
        z = i.get("zona") or []
        if z and z[2] - z[0] >= 1000 and z[3] - z[1] >= 1800: cub.append((i["t0"], i["t1"], "insert full"))
    for p in [E / "split.json"] + sorted((E / "_compose").glob("split*.json")):
        s = lee(p).get("split")
        if s: cub.append((s[0], s[1], "split"))
    # (07-10, R4-ANG «single») cutaways del JOB (`inserts` por toma, relativos al out0 de su toma en timeline.json)
    import sys as _s; _s.path.insert(0, str(Path(__file__).resolve().parent))
    from bordes_broll import cutaways_job          # una sola fuente: `ins` de timeline.json (o aprox. + aviso)
    cub += [(a, b, "cutaway job") for a, b, _ in cutaways_job(E)]
    for f in ("_broll_extra.json", "_hablante.json"):
        cub += [(t["t0"], t["t1"], t.get("tipo", f)) for t in lee(E / f).get("tramos") or []]
    # 03-10 (crudo → editado solo): b-roll por tramos de split_aroll.py (`planos` de split.json) y PLACAS de Remotion a
    # pantalla completa (ugc-dinámico: tapan a la persona igual que un cutaway)
    for p in (lee(E / "split.json").get("planos") or []) if planos is None else planos:
        cub.append((p["t0"], p["t1"], f"b-roll {p.get('modo', 'full')}"))
    pr = lee(E / "_remotion" / "props.json")
    if pr.get("placas"):
        cub += [(p["t0"], p["t1"], "placa full") for p in pr["placas"] if p.get("modo") == "full"]
    elif (E.parent / "_placas_auto.json").exists() and (E / "timeline.json").exists():
        import sys as _s; _s.path.insert(0, str(Path(__file__).resolve().parents[1] / "remotion"))
        import render_ugc as RU
        ws = lee(E / "timeline.json").get("words") or []
        cub += [(a, b, "placa (antes del render)") for a, b, _ in RU.ventanas(lee(E.parent / "_placas_auto.json").get("placas"), ws)]
    return sorted(cub)


TOL_LARGO = 0.2      # s: av_nosubs (video) vs los largos de timeline.json (audio) difieren en 1-2 cuadros


def prefijo_sufijo_cub(E, dur):
    """28-10 (H67-SI ad1: la endcard-SUFIJO contaba como a-roll full → 2 rojos NO declarables). ([(t0, t1, qué)], off):
    cobertura del prefijo/sufijo de prefijo_sufijo.py en el tiempo de `dur` (el largo medido) y el corrimiento `off` de los
    datos de edit/ (en tiempo del a-roll). Sin prefijo_sufijo aplicado → ([], 0.0): la pieza mide igual que antes."""
    cfg, tl = lee(E / "prefijo_sufijo.json"), lee(E / "timeline.json")
    if not cfg and "prefijo_s" not in tl:
        return [], 0.0
    if "prefijo_s" not in tl:                   # json sin `--aplicar` (o un rebuild lo borró): el video no lo trae
        print("   ~ prefijo_sufijo.json sin aplicar (timeline.json sin `prefijo_s`): no cuenta")
        return [], 0.0
    D, S = float(tl.get("prefijo_s") or 0.0), float(tl.get("sufijo_s") or 0.0)
    for k, v in (("pre", D), ("post", S)):
        dj = float((cfg.get(k) or {}).get("dur") or 0.0)
        if cfg and abs(dj - v) > 1e-3:
            print(f"   ⚠ prefijo_sufijo.json «{k}.dur» {dj} ≠ timeline {v}: uso el de timeline.json (el que se aplicó)")
    if dur <= 0:
        print("   ~ prefijo_sufijo: sin av_nosubs.mp4 (largo 0): no se descuentan")
        return [], 0.0
    aroll = float(tl.get("out_end") or 0.0) - D            # out_end ya viene corrido +D por --aplicar
    casos = [(D + aroll + S, D, D > 0, S > 0, "compuesto (--fuentes)"),
             (aroll, 0.0, False, False, "sólo a-roll (sin --fuentes)"),
             (D + aroll, D, D > 0, False, "out_end (sin av_nosubs)")]
    largo, off, con_pre, con_post, como = min(casos, key=lambda c: abs(c[0] - dur))
    if abs(largo - dur) > TOL_LARGO:
        print(f"   ⚠ prefijo_sufijo: largo medido {dur:.2f} s no coincide con prefijo {D} + a-roll {aroll:.2f} + sufijo {S} "
              f"(ni sus partes): NO se descuentan (revisar `prefijo_sufijo.py --fuentes`)")
        return [], 0.0
    clip = lambda k: Path(str((cfg.get(k) or {}).get("clip", ""))).name.lower()  # noqa: E731
    cub = []
    if con_pre:
        cub.append((0.0, D, f"prefijo ({'endcard' if 'endcard' in clip('pre') else 'plano mudo'})"))
    if con_post:
        cub.append((max(D + aroll, dur - S), dur, f"sufijo ({'endcard' if 'endcard' in clip('post') else 'placa'})"))
    for a0, b0, q in cub:
        print(f"   ~ {q} {a0:.2f}-{b0:.2f} s: no es a-roll → cuenta como «algo distinto» ({como})")
    return cub, (off if con_pre else 0.0)


def main_legacy(a):
    E = Path(a.edit)
    if E.name != "edit" and (E / "edit").exists(): E = E / "edit"
    cub = cobertura(E)
    av = E / "av_nosubs.mp4"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(av)],
                               capture_output=True, text=True).stdout.strip() or 0)
    ps, off = prefijo_sufijo_cub(E, dur)          # 28-10: prefijo/sufijo de prefijo_sufijo.py = no es talking-head
    if ps or off:
        cub = sorted([(a0 + off, b0 + off, q) for a0, b0, q in cub] + ps)
    huecos, t = [], 0.0
    for a0, b0, _ in cub:
        if a0 > t: huecos.append((t, a0))
        t = max(t, b0)
    if dur > t: huecos.append((t, dur))
    malos = [(x, y) for x, y in huecos if y - x > a.max + 1e-6]
    print(f"== huecos sin b-roll · {E.parent.name} · {dur:.2f} s · tope {a.max:.1f} s")
    print(f"   b-roll visible: {len(cub)} tramo(s) · talking-head solo: {sum(y - x for x, y in huecos):.1f} s")
    for x, y in malos:
        n = math.ceil((y - x) / (a.max + 3.0) - 1e-9)   # cada b-roll de ≤3 s + ≤5 s de TH
        print(f"   !! {x:6.2f}-{y:6.2f} s  ({y - x:.1f} s de talking-head solo) → al menos {max(1, n)} b-roll(s)")
    if not malos:
        print("   verde — ningún tramo de talking-head solo pasa el tope")
    sys.exit(1 if malos else 0)


NO_AROLL_FULL = ("split", "pip", "fondo", "croma", "verde")      # formatos que NO son a-roll full (cortan la cuenta)
CTA_CLAVES = ("cta", "producto", "endcard", "frasco")


def _dur(E):
    av = E / "av_nosubs.mp4"
    if av.exists():
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(av)],
                           capture_output=True, text=True).stdout.strip()
        if r:
            return float(r)
    return float(lee(E / "timeline.json").get("out_end") or 0)


def _opts_t(txt, flag):
    import re
    m = re.search(rf"{flag}\s+([0-9.]+)", txt or "")
    return float(m.group(1)) if m else None


def eventos(E, off=0.0):
    """([(t, qué)], [(t0, t1, qué) inserts con animación]) — los datos de edit/ (job, compose, zooms, presets, cards).
    `off` (28-10) = prefijo_s de prefijo_sufijo.py: lo que está en tiempo del a-roll (`ev`/`anim`) se corre +off; lo que va
    después de `--aplicar` (`_edicion.json` cartel/rótulos/post_fx · `_insert_oido.json`) ya está en tiempo del entregable."""
    ev, anim, ev_s, anim_s = [], [], [], []
    zj = lee(E / "zooms.json")
    for z in (zj if isinstance(zj, list) else zj.get("zooms") or []):
        ev += [(float(z["t0"]), f"zoom {z.get('tipo', '')}"), (float(z["t1"]), "zoom fin")]
    C = lee(E / "compose.json")
    for i in C.get("inserts") or []:
        z = i.get("zona") or []
        full = z and z[2] - z[0] >= 1000 and z[3] - z[1] >= 1800
        blob = (str(i.get("src", "")) + " " + " ".join(k for k in i if i.get(k) is True)).lower()
        if not full and any(c in blob for c in CTA_CLAVES):
            continue                                   # insert chico de producto del CTA: no cuenta
        if not full:
            ev += [(float(i["t0"]), "insert"), (float(i["t1"]), "insert fin")]
        for k in ("fade", "entrada", "salida", "anim", "pop", "golpe"):
            if i.get(k):
                anim.append((i["t0"], i["t1"], f"compose.json inserts[{k}={i[k]}]"))
    io = lee(E / "_insert_oido.json")
    if io.get("desde") is not None:
        ev_s += [(float(io["desde"]), "insert oído"), (float(io["hasta"]), "insert oído fin")]
        anim_s.append((io["desde"], io["hasta"], "insert_oido.py -> insert_recuadro.py sobre_video(fade=0.15) in+out; sin flag para quitarlo"))
    cj = lee(E.parent / "cards" / "cards.json")
    for c in cj.get("cards") or []:
        if "t0" in c and "t1" in c:
            ev += [(float(c["t0"]), "card"), (float(c["t1"]), "card fin")]
        if c.get("golpe") and c.get("t0", 0) > 0:
            anim.append((c["t0"], c["t1"], 'cards.json card "golpe": true (cards_detras.frames_golpe, entrada 0.18 s escala 1.6->1)'))
    pm = E / "_remotion" / "presets_meta.json"
    if pm.exists():
        pmj = json.loads(pm.read_text(encoding="utf-8"))
        for e in (pmj if isinstance(pmj, list) else []):
            els = e.get("elementos") or []
            a_ = [x["t0"] for x in els if "t0" in x]; b_ = [x["t1"] for x in els if "t1" in x]
            if a_ and b_:
                ev += [(float(min(a_)), f"preset {e.get('preset')}"), (float(max(b_)), "preset fin")]
    # 21-10 (bug H36 ad9): textos eventuales de `job.presets` (los que van al ASS) — t0/t1 numéricos, o `desde`/`hasta` = frases
    # del timeline (se buscan en orden en las palabras de timeline.json). Sin resolver = aviso, no evento.
    jp = lee(E / "job.json").get("presets") or []
    if any(p.get("fases") for p in jp):   # 21-10: «fases» = un tramo por fase (presets_texto.expandir_fases, la misma de resolver)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "presets")); import presets_texto as _PT; jp = _PT.expandir_fases(jp)
    if jp:
        import re as _re, unicodedata as _ud
        nz = lambda s: _re.sub(r"[^a-z0-9]", "", _ud.normalize("NFD", str(s).lower()).encode("ascii", "ignore").decode())
        W = [(nz(w.get("text", "")), w["s"], w["e"]) for w in lee(E / "timeline.json").get("words") or []]

        def busca(frase, ini):
            tk = [nz(x) for x in str(frase).split() if nz(x)]
            for i in range(ini, len(W) - len(tk) + 1):
                if all(W[i + k][0] == tk[k] for k in range(len(tk))):
                    return i, i + len(tk) - 1
            return None
        cur = 0
        for p in jp:
            if p.get("t0") is not None and p.get("t1") is not None:
                ev += [(float(p["t0"]), f"preset {p.get('preset')}"), (float(p["t1"]), "preset fin")]
                continue
            a_, b_ = p.get("desde"), p.get("hasta")
            if isinstance(a_, (int, float)) and isinstance(b_, (int, float)):
                ev += [(float(a_), f"preset {p.get('preset')}"), (float(b_), "preset fin")]
                continue
            x = busca(a_, cur) if a_ else None
            y = busca(b_, x[0]) if (x and b_) else None
            if x and y:
                ev += [(W[x[0]][1], f"preset {p.get('preset')}"), (W[y[1]][2], "preset fin")]
                cur = y[1]
            else:
                print(f"   ⚠ job.presets «{a_}»→«{b_}»: no encuentro la frase en timeline.json (no cuenta como evento)")
    ed = lee(E.parent.parent / "_edicion.json").get(E.parent.name) or {}
    d_, h_ = _opts_t(ed.get("cartel_opts"), "--desde"), _opts_t(ed.get("cartel_opts"), "--hasta")
    if d_ is not None and h_ is not None:
        ev_s += [(d_, "cartel"), (h_, "cartel fin")]
    if isinstance(ed.get("cartel"), list):          # formato nuevo: [{texto, opts}]
        for c in ed["cartel"]:
            d_, h_ = _opts_t(c.get("opts"), "--desde"), _opts_t(c.get("opts"), "--hasta")
            if d_ is not None and h_ is not None:
                ev_s += [(d_, "cartel"), (h_, "cartel fin")]
    for r in ed.get("rotulos") or []:
        if "desde" in r and "hasta" in r:
            ev_s += [(float(r["desde"]), "rótulo"), (float(r["hasta"]), "rótulo fin")]
    # 28-10 (H66 cuerpo): los `insert_*` declarados en `_edicion.json[adN].post_fx` (insert_recuadro, insert_oido…) son inserts
    # como los de compose.json; la ventana sale del MISMO registro que usa post_fx.py (`ventana_de`). Misma excepción del CTA.
    pfx = [p for p in (ed.get("post_fx") or []) if isinstance(p, dict) and str(p.get("paso", "")).startswith("insert_")]
    if pfx:
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "componer"))
            import post_fx as _PF
            _reg = _PF.fase("post_fx")["pasos"]
        except Exception as ex:  # noqa: BLE001
            _PF, _reg = None, {}
            print(f"   ⚠ post_fx: registro no cargado ({type(ex).__name__}: {ex}) → uso desde/hasta del paso")
        for p in pfx:
            if any(c in str(p.get("imagen", "")).lower() for c in CTA_CLAVES):
                continue                               # insert chico de producto del CTA: no cuenta
            spec = _reg.get(p["paso"]) or {"ventana": ["desde", "hasta"]}
            v = _PF.ventana_de(p, spec, E) if _PF else (
                (float(p["desde"]), float(p["hasta"])) if "desde" in p and "hasta" in p else None)
            if v:
                ev_s += [(v[0], f"post_fx {p['paso']}"), (v[1], f"post_fx {p['paso']} fin")]
            else:
                print(f"   ⚠ post_fx «{p['paso']}»: sin ventana (no cuenta como evento)")
    # LETTERBOX (25-10): zooms de la ventana y sub apilado cuentan como evento
    for z in (lee(E / "_letterbox.json").get("zooms") or []):
        ev.append((float(z[0]), "zoom letterbox"))
        if len(z) < 4 or z[3] != "mantener":
            ev.append((float(z[1]), "zoom letterbox fin"))
    for b in (lee(E / "_sub_apilado.json").get("bloques") or []):
        ev += [(b["t0"], "sub apilado"), (b["t1"], "sub apilado fin")]
        ev += [(f["t"], "sub apilado renglon") for f in b.get("filas", [])]
    if off:
        ev = [(float(t) + off, q) for t, q in ev]
        anim = [(float(t0) + off, float(t1) + off, q) for t0, t1, q in anim]
    return ev + ev_s, anim + anim_s


def tramos_aroll_full(cub, dur):
    """a-roll full = [0,dur] menos TODA cobertura (split/pip/fondo/croma = otro formato; b-roll full lo tapa)."""
    seg, t = [], 0.0
    for a0, b0, _ in sorted(cub):
        if a0 > t:
            seg.append((t, a0))
        t = max(t, b0)
    if dur > t:
        seg.append((t, dur))
    return seg


def medir(E, max_s=3.0, planos=None, legacy=False, dur=None):
    """03-11 (F2 «el plan cuenta lo mismo que el render»): la MISMA cuenta del gate, sin imprimir, para `plan_broll`.
    → [(x, y)] tramos que pasan `max_s` (default: a-roll full sin evento; legacy: sólo cobertura). `planos` = split.json propuesto."""
    E = Path(E)
    dur = _dur(E) if dur is None else dur
    import contextlib
    import io
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import bordes_broll  # noqa: F401  (antes del silencio: su import reconfigura stdout)
    with contextlib.redirect_stdout(io.StringIO()):
        cub = cobertura(E, planos)
        ps, off = prefijo_sufijo_cub(E, dur)
        if ps or off:
            cub = sorted([(a0 + off, b0 + off, q) for a0, b0, q in cub] + ps)
        if legacy:
            huecos, t = [], 0.0
            for a0, b0, _ in sorted(cub):
                if a0 > t: huecos.append((t, a0))
                t = max(t, b0)
            if dur > t: huecos.append((t, dur))
            return [(x, y) for x, y in huecos if y - x > max_s + 1e-6]
        ev, _anim = eventos(E, off)
    malos = []
    for s0, s1 in tramos_aroll_full(cub, dur):
        marcas = [s0] + sorted({round(t, 3) for t, _ in ev if s0 - 1e-6 <= t <= s1 + 1e-6}) + [s1]
        malos += [(x, y) for x, y in zip(marcas, marcas[1:]) if y - x > max_s + 1e-6]
    return malos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit"); ap.add_argument("pieza", nargs="?")
    ap.add_argument("--max", type=float, default=3.0); ap.add_argument("--video", default=None)
    ap.add_argument("--legacy", action="store_true", help="modelo viejo (talking-head sin b-roll); default max 5")
    a = ap.parse_args()
    if a.pieza:                                   # forma del cierre: <tanda> <pieza>
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as TN
        a.edit = str(TN.dl_o(a.edit, True) / a.pieza / "edit")
    if a.legacy:
        return main_legacy(a)
    E = Path(a.edit)
    if E.name != "edit" and (E / "edit").exists(): E = E / "edit"
    dur = _dur(E)
    cub = cobertura(E)                         # (1.º: su import de bordes_broll pone stdout en utf-8)
    ps, off = prefijo_sufijo_cub(E, dur)       # 28-10: prefijo/sufijo de prefijo_sufijo.py = cobertura (no es a-roll)
    if ps or off:
        cub = sorted([(a0 + off, b0 + off, q) for a0, b0, q in cub] + ps)
    ev, anim = eventos(E, off)
    seg = tramos_aroll_full(cub, dur)
    malos, n_ev = [], 0
    for s0, s1 in seg:
        pts = sorted({round(t, 3) for t, _ in ev if s0 - 1e-6 <= t <= s1 + 1e-6})
        n_ev += len(pts)
        marcas = [s0] + pts + [s1]
        for x, y in zip(marcas, marcas[1:]):
            if y - x > a.max + 1e-6:
                malos.append((x, y))
    print(f"== cada {a.max:.1f} s · {E.parent.name} · {dur:.2f} s · a-roll full {sum(y - x for x, y in seg):.1f} s en {len(seg)} tramo(s) · "
          f"{n_ev} evento(s) dentro · cobertura no-a-roll: {len(cub)}")
    for x, y in malos:
        print(f"   !! {x:6.2f}-{y:6.2f} s  ({y - x:.1f} s de a-roll full SIN evento) → falta un zoom / texto / insert / b-roll cada ≤{a.max:.1f} s")
    for t0, t1, q in anim:
        print(f"   ~ insert ANIMADO {float(t0):.2f}-{float(t1):.2f} s: {q}")
    if not malos:
        print(f"   verde — ningún tramo de a-roll full pasa {a.max:.1f} s sin evento")
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
