# -*- coding: utf-8 -*-
"""bordes_broll.py — GATE: ¿cada b-roll entra y sale EXACTO en su corte, sin que se cuele el a-roll (ni el b-roll) un cuadro?

    python scripts/verificar/bordes_broll.py FOUNDER/FOUNDER-R4-MADRE ad1 [ad2 …] [--video <entregable>] [--base <a-roll sin b-roll>]

Leandro 07-10: «CUANDO PONES O QUITAS UN CLIP B-ROLL, ESTE NO COINCIDE CON EL CORTE B-ROLL. DEBE SER EXACTO O QUE NO MUESTRE EL
CLIP A-ROLL QUE NO SE DEBERÍA DE VER» (visto en R71-ad2 ~0:17 y en piezas FOUNDER).
Cómo mide: decodifica el ENTREGABLE y la BASE (el a-roll sin b-roll: `edit/_compose/av_nosubs_ORIGINAL.mp4`, si no
`edit/av_nosubs_prebroll.mp4`) a 54×96 gris y calcula, por cuadro, cuánto difiere el entregable de la base EN LA ZONA del
b-roll (full: todo · split: la franja de abajo · verde: los costados, donde se ve el fondo). Dentro de un tramo de b-roll
(`compose.json` inserts + `split.json` planos) tiene que diferir; fuera, si no hay otro b-roll, tiene que coincidir.
Un borde corrido = cuadros del lado equivocado junto al t0/t1 → ROJO con el cuadro exacto. Los textos (sub, presets) ocupan
poco de la zona: se usa la MEDIANA de la diferencia, que no los ve. Las luces del fx aclaran todo el cuadro: un cuadro
«distinto» FUERA de un tramo que coincide con una luz se informa aparte, no como rojo.
Sale 1 si hay algún borde corrido.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
sys.path.insert(0, str(Path(__file__).resolve().parent))   # _ruta (también si lo importa otro script)
import cortes_aroll as CA  # noqa: E402
W, H, FPS = 54, 96, 30
UMBRAL = 14.0          # mediana de |entregable − base| (0-255) para decir «hay b-roll en la zona»
MARGEN = 4             # cuadros a cada lado del borde que se miran


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def leer(video):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"fps={FPS},scale={W}:{H},format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    n = len(raw) // (W * H)
    return np.frombuffer(raw[:n * W * H], np.uint8).reshape(n, H, W).astype(np.int16)


def zona(modo, costura=1056):
    m = np.zeros((H, W), bool)
    if modo in ("full", "insert"):
        m[:, :] = True
    elif modo == "split":
        y = int((costura + 80) / 1920 * H); m[y:, :] = True
    elif modo == "split-inv":   # 17-10: split con el CLIP arriba (`orden: clip_arriba`): el b-roll es la franja de ARRIBA
        y = int((costura - 80) / 1920 * H); m[:y, :] = True
    else:  # pantalla verde: los costados (centrado) o todo menos la esquina de abajo-izq (esquina)
        if modo == "verde-esq":
            m[:, :] = True; m[int(H * 0.6):, :int(W * 0.5)] = False
        else:
            m[:, :int(W * 0.12)] = True; m[:, int(W * 0.88):] = True
    return m


_AVISOS = set()


def _aviso(msg):
    """un aviso por tramo (zona_t se llama 3 veces por tramo)."""
    if msg not in _AVISOS:
        _AVISOS.add(msg)
        print(msg)


def _ancho_pip(x):
    """28-10 (H66 cuerpo, 3.ª vez): ancho REAL del pip como lo compone marco_pip (`pips_ancho`: `ancho` o, si falta, el que sale
    de `alto` × crop). Antes se leía sólo `ancho`: un croma al centro con `alto: 1.0` (sin `ancho`) medía los costados 12 %."""
    from pip_estandar import pips_ancho   # scripts/comun (en sys.path arriba)
    cw, ch = (x.get("crop") or [0, 0, 1080, 1920])[2:4]
    return pips_ancho(x, cw, ch)


def zona_t(modo, cost, e, a, b):
    """(13-10) PIP croma a pantalla completa (ancho del pip >= 1040 px, escala 1,0): los costados 12 % los ocupa el
    cuerpo y la mediana nunca ve el fondo. Zona = donde el ALFA del pip es transparente (fondo visible) en TODO el tramo."""
    z = zona(modo, cost)
    if modo != "verde":
        return z
    if not (e / "compose.json").exists():
        return z
    try:
        c = json.loads((e / "compose.json").read_text(encoding="utf-8"))
        p = next((x for x in c.get("pips", []) if _ancho_pip(x) >= 1040 and x["t0"] <= a + 1e-3 and x["t1"] >= b - 1e-3), None)
        if p is None:
            return z      # sin pip a pantalla completa en el tramo: los costados de siempre
        A = leer(e / p["mask"])
        # 26-10 (H31 ad5, H49 ad5): la máscara es del tiempo de la FUENTE: cuadro = src_t0 + (t − t0 del pip), como `mv_cara`.
        # Antes `a + src_t0` (sólo valía con t0 = 0): con t0 = src_t0 = 23,47 daba el cuadro 1408 de 845 → zona falsa.
        _o = p.get("src_t0", 0) - p.get("t0", 0)
        fa, fb = round((a + _o) * FPS), min(round((b + _o) * FPS), len(A))
        vis = (A[fa:fb].max(axis=0) < 40)
        if vis.sum() < 20:
            _aviso(f"   ⚠ tramo {a:.3f}-{b:.3f} [verde]: el alfa del pip {p['mask']} deja < 20 px de fondo visible → mido los costados 12 %")
            return z
        return vis
    except Exception as ex:  # noqa: BLE001  — 28-10: antes MUDO (el falso rojo del croma centro no decía por qué)
        _aviso(f"   ⚠ tramo {a:.3f}-{b:.3f} [verde]: zona del alfa del pip NO calculada ({type(ex).__name__}: {ex}) → mido los costados 12 %")
        return z


def cutaways_job(e):
    """(07-10, R4-ANG «single») cutaways del JOB (`inserts` por toma). Exacto: `ins` que build.py deja en cada toma de
    timeline.json (desde 07-10). Build anterior: aproximado (offset del clip − inicio de la toma − recortes previos,
    ±0,1 s por snap/valle) y se AVISA: re-correr `editar.py … --desde build` para medir exacto."""
    jb, tl = e / "job.json", e / "timeline.json"
    if not (jb.exists() and tl.exists()):
        return []
    ins = json.loads(jb.read_text(encoding="utf-8")).get("inserts") or {}
    if not isinstance(ins, dict) or not any(ins.values()):
        return []
    res, aprox = [], False
    for t in json.loads(tl.read_text(encoding="utf-8")).get("takes", []):
        if "ins" in t:
            res += [tuple(x) for x in t["ins"]]
            continue
        for x in ins.get(t["m"], []):
            aprox = True
            s = x[0] - t.get("cut0", 0.0) - sum(max(0.0, min(b, x[0]) - a) for a, b in t.get("removed") or [])
            res.append((round(t["out0"] + s, 3), round(t["out0"] + s + x[1], 3), x[2]))
    if aprox:
        print("   ⚠ cutaways del job con posición APROXIMADA (timeline sin `ins`: build anterior al 07-10) — "
              "re-correr `editar.py <T> <p> --desde build` para medir exacto")
    return sorted(res)


def tramos(e):
    out, cost = [], 1056
    s = e / "split.json"
    if s.exists():
        S = json.loads(s.read_text(encoding="utf-8")); cost = int(S.get("costura_y", 1056))
        out += [(x["t0"], x["t1"], "split-inv" if x.get("orden") == "clip_arriba" and x.get("modo", "split") == "split"
                 else x.get("modo", "split")) for x in S.get("planos", [])]
    # (07-10, R4-ANG «single») cutaways del JOB (`inserts` por toma: [ofs, dur, clave, …] relativos al out0 de la toma
    # en timeline.json): sin leerlos el gate daba «0 tramos» en verde sin medir nada
    out += [(a, b, "full") for a, b, _ in cutaways_job(e)]
    c = e / "compose.json"
    if c.exists():
        for x in json.loads(c.read_text(encoding="utf-8")).get("inserts", []):
            if x.get("card"):  # 08-10: card de comentario DETRAS de la cabeza (fondo = a-roll + card), no es b-roll
                continue
            out.append((x["t0"], x["t1"], "verde" if x.get("zona", [0, 0, 1080, 1920]) == [0, 0, 1080, 1920] else "verde-esq"))
    # 07-10: en R4-SUSC las pantallas verdes y cutaways quedaron anotados SÓLO en `_broll_extra.json`
    # ({"tramos": [{t0, t1, tipo: fondo|esquina|cutaway}]}); sin leerlo, el gate los tomaba por «b-roll de más»
    bx = e / "_broll_extra.json"
    if bx.exists():
        ya = {(round(a, 2), round(b, 2)) for a, b, _ in out}
        for x in json.loads(bx.read_text(encoding="utf-8")).get("tramos", []):
            tipo = {"fondo": "verde", "esquina": "verde-esq", "cutaway": "full"}.get(x.get("tipo"), None)
            if tipo and (round(x["t0"], 2), round(x["t1"], 2)) not in ya:
                out.append((x["t0"], x["t1"], tipo))
    return sorted(out), cost


def luces_fx(proy, ad, e):
    """→ ([cuadro de cada LUZ del fx], cuadros de la APERTURA). 08-10 (R4-ANG ad3/ad6, pedido de la sesión coordinadora):
    sólo se leían luces de un `--cuts` explícito en `_edicion.json`; con el default de la casa (`--every 1`, heredado de
    `_default`) la lista quedaba vacía y cada luz salía «B-ROLL de más» sobre el entregable (verde sobre `final.mp4`).
    Ahora se planean con las MISMAS funciones de `fx_pass.py` (`cuts_from_timeline` + `plan_luces`) y las mismas opciones
    que `editar.py` le pasa (fx de la pieza o de `_default`, default `--every 1 --solo-apertura`)."""
    import re
    import shlex
    # 20-10 («nunca luz»): default según pieza nueva/ya editada — MISMA fuente que editar.py (scripts/comun/fx_default.py)
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from comun import fx_default as _fxd  # noqa: PLC0415
        fx = _fxd.fx_por_defecto(e)
    except Exception:  # noqa: BLE001
        fx = "--every 1 --solo-apertura"
    ej = proy / "_edicion.json"
    if ej.exists():
        try:
            cfg = json.loads(ej.read_text(encoding="utf-8"))
            fx = (cfg.get(ad) or {}).get("fx") or (cfg.get("_default") or {}).get("fx") or fx
        except Exception:
            pass
    try:                        # 16-11 (H70-LEAN ad4, H72-LEAN ad7): «--cuts a,b,c» con comas tiraba ValueError → fx_args
        from comun import fx_default as _fxa  # noqa: PLC0415
        a = _fxa.fx_args(fx)
    except ImportError:
        a = shlex.split(fx) if isinstance(fx, str) else list(map(str, fx))

    def vals(k):
        if k not in a:
            return None
        out = []
        for x in a[a.index(k) + 1:]:
            if x.startswith("--"):
                break
            try:
                out.append(float(x))
            except ValueError:      # 15-10: `--apertura off` (texto, no número)
                out.append(x)
        return out
    apertura = 0 if "off" in (vals("--apertura") or []) or re.search(r"--apertura\s+off", fx if isinstance(fx, str) else "") else 8
    cuts = vals("--cuts")
    if cuts is None and (e / "timeline.json").exists():
        try:
            sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll" / "scripts"))
            import fx_pass as FXP  # noqa: PLC0415
            cuts = FXP.cuts_from_timeline(e / "timeline.json")
            every = int((vals("--every") or [1])[0])
            ms = (vals("--min-sep") or [FXP.MIN_SEP])[0]
            from comun import fx_default as _fxd2  # noqa: PLC0415
            saltos = FXP.saltos_from_timeline(e / "timeline.json") if (every == 0 and _fxd2.saltos_activos(e)) else None     # 20-10: luz de salto de plano (sólo piezas nuevas)
            import contextlib
            import io
            with contextlib.redirect_stdout(io.StringIO()):     # plan_luces avisa «van SECAS»: acá no hace falta
                cuts, _, _ = FXP.plan_luces(cuts, every, vals("--salvo"), ms, saltos)
        except Exception as ex:
            print(f"   (luces del fx no calculadas: {ex})")
            cuts = []
    return [round(float(x) * FPS) for x in (cuts or [])], apertura


def _med(x, z):
    return float(np.median(np.abs(x)[z]))


def aroll_asoma(V, B, z, f, fa, fb):
    """¿el cuadro `f` de un tramo de b-roll [fa, fb) muestra el A-ROLL en la zona `z`? Lo usan los 3 chequeos de ADENTRO del
    tramo (A-ROLL ASOMA en los bordes, B-ROLL AUSENTE, CORTE DESFASADO por cuadros); «B-ROLL de más fuera» sigue con la mediana.
    16-11 (H70-LEAN ad4 ginkgo con el fondo oscuro del a-roll; H29 ad5 la misma mujer en su cuarto): un b-roll PARECIDO al
    a-roll, bien pegado, da mediana |V−B| 3-12 ≤ UMBRAL → «AUSENTE 0 %» / «ASOMA» falsos. Ahora, además de la mediana baja,
    el cuadro tiene que parecerse a la BASE al menos tanto como a su propio b-roll (el cuadro del tramo más «b-roll» a 2-10
    cuadros). Fuga real (a-roll + sub): |V−B| ≈ 0-2 contra 5-13 al b-roll → sigue rojo. Test: test_bordes_similar.py."""
    dB = _med(V[f] - B[f], z)
    if dB > UMBRAL:
        return False
    cand = [g for g in range(max(fa, f - 10), min(fb, len(V), len(B), f + 11)) if abs(g - f) >= 2]
    if not cand:
        return True
    g = max(cand, key=lambda g: _med(V[g] - B[g], z))
    return dB <= _med(V[f] - V[g], z)


def revisar(proy, ad, video=None, base=None):
    e = proy / ad / "edit"
    from _ruta import entregable_proy
    video = Path(video) if video else entregable_proy(proy, ad)
    if not video.exists():
        # (07-10) antes `return 0` = VERDE sin medir: un gate no declarable que no encuentra el video da ROJO
        print(f"{ad}: ROJO — falta el entregable {video}"); return 1
    V = leer(video)
    if base is None:
        # 07-10 (R4-MADRE ad4): tras un re-build que alarga un take, `av_nosubs_ORIGINAL` (32,133 s) quedó VIEJO contra el
        # entregable (32,300 s) y el a-roll corrido 0,17 s dio «B-ROLL de más» falso. Base = la primera con el MISMO largo.
        cands = [p for p in (e / "_compose" / "av_nosubs_ORIGINAL.mp4", e / "av_nosubs_prebroll.mp4") if p.exists()]
        # (V7 11-10, editor de retoques) con ENCUADRE (`zoom_tramos.py` lo deja al aplicar) la base sin b-roll es la que tiene el mismo encuadre
        enc_ = e / "av_nosubs_prebroll_enc.mp4"
        if enc_.exists() and (e / "av_nosubs_prebroll.mp4").exists() and enc_.stat().st_mtime >= (e / "av_nosubs_prebroll.mp4").stat().st_mtime:
            cands = [enc_] + cands
        for p in cands:
            B = leer(p)
            if abs(len(B) - len(V)) <= 2:
                base = p; break
        if base is None:
            print(f"{ad}: !! ninguna base sin b-roll tiene el largo del entregable ({len(V)} cuadros): "
                  f"{', '.join(p.name for p in cands) or 'no hay'} — re-generar `av_nosubs_prebroll.mp4` del build actual")
            return 1
    else:
        base = Path(base)     # 07-10: `--base` llegaba como str y rompía en `base.name`
        B = leer(base)
    n = min(len(V), len(B))
    T, cost = tramos(e)
    D = np.abs(V[:n] - B[:n])
    # 07-10: zooms progresivos y luces del fx cambian el cuadro sin ser b-roll → no cuentan como «b-roll de más fuera»
    zooms = []
    zj = e / "zooms.json"
    if zj.exists():
        try:
            zooms = [(round(z["t0"] * FPS), round(z["t1"] * FPS)) for z in json.loads(zj.read_text(encoding="utf-8"))]
        except Exception:
            zooms = []
    luces, apertura = luces_fx(proy, ad, e)
    def ruido(f):
        return f < apertura or any(a <= f < b for a, b in zooms) or any(abs(f - c) <= 4 for c in luces)
    def dentro(f):
        return [k for k, (a, b, m) in enumerate(T) if round(a * FPS) <= f < round(b * FPS)]
    malos = []
    for k, (a, b, modo) in enumerate(T):
        z = zona_t(modo, cost, e, a, b)
        fa, fb = round(a * FPS), round(b * FPS)
        for f in range(max(0, fa - MARGEN), min(n, fb + MARGEN)):
            difiere = float(np.median(D[f][z])) > UMBRAL
            otro = [j for j in dentro(f) if j != k]
            esperado = fa <= f < fb
            if esperado and not difiere and f in (fa, fa + 1, fb - 2, fb - 1) and aroll_asoma(V, B, z, f, fa, fb):
                malos.append((f / FPS, k, modo, "A-ROLL ASOMA dentro del b-roll"))
            elif not esperado and difiere and not otro and not ruido(f) and (fa - MARGEN <= f < fa or fb <= f < fb + MARGEN):
                malos.append((f / FPS, k, modo, "B-ROLL de más fuera de su tramo (¿o una luz del fx?)"))
    # 07-10: el tramo ENTERO también se mide — en R4-MADRE ad6 una corrección re-armó desde build y las pantallas verdes
    # (compuestas aparte) desaparecieron: los bordes «asomaban» porque no había b-roll en ningún cuadro.
    for k, (a, b, modo) in enumerate(T):
        fa, fb = round(a * FPS), min(round(b * FPS), n)
        if fb <= fa:
            continue
        z = zona_t(modo, cost, e, a, b)
        cub = np.mean([not aroll_asoma(V, B, z, f, fa, fb) for f in range(fa, fb)])
        if cub < 0.6:
            malos.append((a, k, modo, f"B-ROLL AUSENTE: sólo {cub:.0%} de los cuadros del tramo lo muestran"))
    # 07-10 «CORTE DESFASADO» (no declarable): un borde de b-roll a ≤ 0,25 s de un CORTE del a-roll tiene que CUBRIR el corte
    # (salida ≥ corte, entrada ≤ corte, ventana de voz) — scripts/comun/cortes_aroll.py. (a) por json; (b) por el ENTREGABLE: en
    # corte ±4 cuadros, ningún cuadro dentro del tramo donde la zona muestre a-roll (SIN excluir luces: ahí es donde importa).
    try:
        cs, W_, fps_ = CA.cortes(e), CA.palabras(e), CA.fps_de(e)
    except Exception as ex:
        cs, W_, fps_ = [], [], FPS
        print(f"   (sin cortes del a-roll: {ex})")
    for k, (a, b, modo) in enumerate(T):
        z = zona_t(modo, cost, e, a, b)
        for t, tipo in ((a, "entrada"), (b, "salida")):
            r = CA.evaluar(t, tipo, cs, W_, fps_)
            if r is None:
                continue
            if CA.toca_otro_broll(t, tipo, (a, b), T, FPS):
                continue   # 07-10: dos b-rolls se tocan en este corte -> no se ve a-roll, borde exento
            if not r["ok"]:
                malos.append((t, k, modo, f"CORTE DESFASADO ({tipo} {t:.3f} vs corte {r['corte']:.3f}; válido {r['lo']:.3f}-{r['hi']:.3f}): {r['motivo']}"))
            fc = round(r["corte"] * FPS)
            fa, fb = round(a * FPS), round(b * FPS)
            for f in range(max(0, fc - MARGEN), min(n, fc + MARGEN + 1)):
                if fa <= f < fb and aroll_asoma(V, B, z, f, fa, fb) and not any(m[0] == f / FPS and m[1] == k for m in malos):
                    malos.append((f / FPS, k, modo, f"CORTE DESFASADO: a-roll asoma en el cuadro {f} junto al corte {r['corte']:.3f} ({tipo})"))
    print(f"== {ad} · {len(T)} tramos de b-roll · base {base.name}")
    # 28-10 (H66 cuerpo ad1, etapa av 02:30): `split_aroll` se cayó (KeyError «cajas») y el av_nosubs medido NO tenía los 14
    # b-rolls de split/full → 76 líneas; la MUESTRA mostró las 4 primeras («A-ROLL ASOMA» en los bordes) y se le echó la
    # culpa al zoom. Las «B-ROLL AUSENTE» (la causa) quedaban al FINAL, tapadas por «… 51 líneas más». Ahora van PRIMERO y,
    # si faltan en muchos tramos, una línea de diagnóstico (sin «!!»: no cambia el veredicto ni las líneas aceptadas).
    malos.sort(key=lambda m: 0 if "AUSENTE" in m[3] else 1)
    for t, k, modo, que in malos:
        a, b, _ = T[k]
        print(f"   !! t={t:6.3f}s (cuadro {round(t * FPS)})  tramo #{k + 1} {a:.3f}-{b:.3f} [{modo}]  {que}")
    if not malos:
        print("   verde — todos los bordes caen en su cuadro")
    aus = {m[1] for m in malos if "AUSENTE" in m[3]}
    if len(aus) >= max(3, len(T) / 2):
        sl = e / "_split_aroll.log"
        caida = sl.exists() and "Traceback" in sl.read_text(encoding="utf-8", errors="replace")
        print(f"   ROJO de ARMADO, no de bordes: {len(aus)}/{len(T)} tramos SIN b-roll compuesto en el video medido "
              f"({video.name}) — ¿falló build / split_aroll / recomponer_verdes?"
              + (" `edit/_split_aroll.log` trae un Traceback." if caida else "")
              + " No es el zoom ni el borde: arreglá el armado y volvé a medir.")
    # «B-ROLL de más fuera» (sin zoom ni luz cerca) también es rojo desde 07-10: el b-roll se ve donde no va
    return len(malos)


def main():
    def opt(k):
        return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    vals = {opt("--video"), opt("--base")}
    args = [a for a in sys.argv[1:] if not a.startswith("--") and a not in vals]
    if len(args) < 2:
        sys.exit(__doc__)
    proy = _dlx(args[0], True).resolve()
    rojos = sum(revisar(proy, ad, opt("--video"), opt("--base")) for ad in args[1:])
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
