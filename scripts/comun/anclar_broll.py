# -*- coding: utf-8 -*-
"""anclar_broll.py — el que COMPONE ancla cada borde de b-roll al CUADRO y al CORTE (F2 «controles bien de entrada», 03-11).

La regla vive acá y la usan los que arman/componen (`split_aroll.py` al cargar split.json, `plan_broll.py --aplicar` antes de
escribir); `bordes_broll` · `micro_plano` quedan como ALARMA (miden el render contra la base y deberían salir verdes solos).

    python scripts/comun/anclar_broll.py <carpeta edit/> [--aplicar]      (sin --aplicar: dice qué movería y sale 1 si algo)

Qué hace, en este orden, sobre los planos de `split.json` (y los `inserts` de `compose.json` con `--compose`):
  1. GRILLA: t0/t1 al cuadro exacto de 30 fps (un borde entre cuadros lo redondea cada compositor distinto → 1 cuadro de a-roll).
  2. BORDE COMPARTIDO: dos b-rolls que se pisan ≤ 2 cuadros o dejan < 0,45 s de a-roll entre ellos comparten UN borde
     (17-11 ritmo Magic Clean: `TB.DESTELLO_ENTRE_S`, antes 0,3; el «split t1 6,4333 vs croma t0 6,4» de H67-SI).
     Si cerrar el hueco pasa a uno de su tope (persona caminando 2,0 s), entra antes el otro.
  3. CORTE: borde a ≤ 0,25 s de un corte del a-roll (fin de toma o RECORTE interno), sin voz en medio → la ventana de
     `cortes_aroll.evaluar` (salida = corte..+3 cuadros, ≤ ataque; entrada = corte−3..corte, ≥ fin de la palabra previa).
     Dos b-rolls que se tocan quedan exentos (no se ve a-roll). Sin tope fijo (17-11: el b-roll del a-roll está ANCLADO a sus
     palabras, `TB.excede(..., anclado=True)`); sólo la persona caminando sigue con 2,0 s.
  4. CABEZA/COLA: a-roll < 0,35 s antes del 1.er b-roll o después del último → el b-roll llega al borde del video
     (`TB.DESTELLO_BORDE_S`, 17-11).
  5. MATERIAL: `in`/`src_t0` + duración ≤ largo del clip − 1 cuadro (si no, el clip se termina y asoma el a-roll o se estira);
     en compose, `src_t0` ≥ 2 cuadros (marco_pip toma 2 cuadros de pre-roll: con 0,0 el 1.er cuadro llega tarde).
"""
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cortes_aroll as CA  # noqa: E402
import tope_broll as TB  # noqa: E402

MICRO = 0.3        # s: plano mínimo (micro_plano.PISO) — largo mínimo de un plano que queda al mover un borde compartido
ENTRE = TB.DESTELLO_ENTRE_S   # 17-11: hueco de cara < 0,45 s entre b-rolls → se cubre (antes MICRO)
BORDE = TB.DESTELLO_BORDE_S   # 17-11: < 0,35 s de cara en la cabeza / cola → el b-roll llega al borde (antes MICRO)
SOLAPE_F = 2       # cuadros: un solape ≤ 2 cuadros entre b-rolls es un error de redondeo, no una decisión
EPS = 1e-6


def _fr(t, fps):
    return round(t * fps + EPS)


def _q(f, fps):
    return round(f / fps, 4)


def dur_ffprobe(p):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                           capture_output=True, text=True, timeout=60)
        return float(r.stdout.strip())
    except Exception:
        return None


def _nombre(x):
    return str(x.get("clip") or x.get("src") or "")


def _es_insert(x):
    return x.get("modo") == "insert" or (not x.get("card") and "zona" in x and TB.zona_es_recuadro(x.get("zona")))


def _excede(x, d):
    return (not _es_insert(x)) and TB.excede(d, _nombre(x), anclado=True)   # 17-11: anclado a palabras → sólo caminando


def anclar(items, cs=(), W=(), fps=30, fin=None, vecinos=(), dur_clip=None, clave_in="in", pre_f=0):
    """Ancla en el lugar `items` (dicts con t0/t1; `clave_in` = 'in' en split, 'src_t0' en compose). `vecinos` = [(t0, t1, modo)]
    de OTRAS capas (no se mueven, pero cuentan para el borde compartido y la exención «toca a otro b-roll»).
    `fin` = largo del video (s). `dur_clip(x)` → largo del clip del ítem o None. Devuelve [notas] (una por cambio)."""
    notas = []
    compartido = set()                    # (id del ítem, borde) que ya comparte borde con otro b-roll: el corte no lo mueve

    def mover(x, k, f, porque):
        v = _q(f, fps)
        if abs(x[k] - v) > 1e-4:
            notas.append(f"{_nombre(x)[-34:] or '?'} {k} {x[k]:.4f}→{v:.4f} ({porque})")
            x[k] = v

    # 1. grilla
    for x in items:
        mover(x, "t0", _fr(x["t0"], fps), "grilla")
        mover(x, "t1", _fr(x["t1"], fps), "grilla")
    # 2. borde compartido (propios entre sí y contra vecinos)
    todos = [(x, True) for x in items] + [({"t0": a, "t1": b, "modo": m}, False) for a, b, m in vecinos]
    todos.sort(key=lambda z: z[0]["t0"])
    for (A, pa), (B, pb) in zip(todos, todos[1:]):
        if not (pa or pb):
            continue
        fa1, fb0 = _fr(A["t1"], fps), _fr(B["t0"], fps)
        hueco = fb0 - fa1
        if hueco == 0 or not (-SOLAPE_F <= hueco < ENTRE * fps - EPS):
            continue
        if hueco < 0:                        # se pisan 1-2 cuadros → el que sale, sale donde entra el otro
            if pa:
                mover(A, "t1", fb0, "solape con el b-roll siguiente")
                compartido.add((id(A), "t1"))
            elif pb:
                mover(B, "t0", fa1, "solape con el b-roll anterior")
                compartido.add((id(B), "t0"))
        else:                                # a-roll < 0,45 s entre dos b-rolls = destello de cara → se cierra (17-11)
            if pa and not _excede(A, (fb0 - _fr(A["t0"], fps)) / fps):
                mover(A, "t1", fb0, f"a-roll de {hueco / fps:.3f} s entre b-rolls")
                compartido.add((id(A), "t1"))
            elif pb and not _excede(B, (_fr(B["t1"], fps) - fa1) / fps):
                mover(B, "t0", fa1, f"a-roll de {hueco / fps:.3f} s entre b-rolls")
                compartido.add((id(B), "t0"))
            else:
                notas.append(f"⚠ a-roll de {hueco / fps:.3f} s entre b-rolls en {A['t1']:.3f}: cerrarlo pasa el tope → partir o mover")
    # 3. corte del a-roll
    if cs:
        for x in items:
            for k, tipo in (("t0", "entrada"), ("t1", "salida")):
                if (id(x), k) in compartido:
                    continue
                tr = [(y["t0"], y["t1"], y.get("modo", "verde")) for y in items] + list(vecinos)   # con lo ya movido
                r = CA.evaluar(x[k], tipo, cs, W, fps)
                if r is None or r["ok"] or CA.toca_otro_broll(x[k], tipo, (x["t0"], x["t1"]), tr, fps):
                    continue
                n0, n1 = (r["propuesto"], x["t1"]) if k == "t0" else (x["t0"], r["propuesto"])
                if _excede(x, n1 - n0) and not _excede(x, x["t1"] - x["t0"]):
                    notas.append(f"⚠ {_nombre(x)[-34:]} {k}: cubrir el corte {r['corte']:.3f} lo lleva a {n1 - n0:.2f} s > tope → partir")
                    continue
                # 03-11 (R4-ANG ad10, render en sombra): borde PEGADO a otro plano propio (split 5,6-7,0 → full 7,0: el split
                # muestra el a-roll, así que el full NO queda exento y entra en el corte 6,833). Si sólo se mueve el full, el split
                # sigue hasta 7,0 → «plano 3 se pisa» y split_aroll no compone NADA. El borde compartido se mueve ENTERO.
                fo, fn = _fr(x[k], fps), _fr(r["propuesto"], fps)
                ko = "t1" if k == "t0" else "t0"
                socios = [y for y in items if y is not x and _fr(y[ko], fps) == fo]
                corto = None
                for y in socios:
                    ly0, ly1 = (_fr(y["t0"], fps), fn) if ko == "t1" else (fn, _fr(y["t1"], fps))
                    if ly1 - ly0 < MICRO * fps - EPS or (_excede(y, (ly1 - ly0) / fps) and not _excede(y, y["t1"] - y["t0"])):
                        corto = y
                if corto is not None:
                    notas.append(f"⚠ {_nombre(x)[-34:]} {k}: cubrir el corte {r['corte']:.3f} deja a "
                                 f"{_nombre(corto)[-34:]} < {MICRO} s o > tope (comparten borde) → partir o mover")
                    continue
                mover(x, k, fn, f"corte {r['corte']:.3f}: {r['motivo']}")
                compartido.add((id(x), k))
                for y in socios:
                    mover(y, ko, fn, f"comparte el borde con {_nombre(x)[-20:]} (corte {r['corte']:.3f})")
                    compartido.add((id(y), ko))
    # 4. cabeza / cola
    if items:
        prim = min(items, key=lambda x: x["t0"])
        if 0 < prim["t0"] < BORDE - EPS and not any(a < prim["t0"] for a, _b, _m in vecinos) \
                and not _excede(prim, prim["t1"]):
            mover(prim, "t0", 0, f"a-roll de {prim['t0']:.3f} s en la cabeza")
        if fin:
            ff = _fr(fin, fps)
            for x in items:
                if _fr(x["t1"], fps) > ff:
                    mover(x, "t1", ff, "pasaba el fin del video")
            ult = max(items, key=lambda x: x["t1"])
            resto = ff - _fr(ult["t1"], fps)
            if 0 < resto < BORDE * fps - EPS and not any(b > ult["t1"] for _a, b, _m in vecinos) \
                    and not _excede(ult, (ff - _fr(ult["t0"], fps)) / fps):
                mover(ult, "t1", ff, f"a-roll de {resto / fps:.3f} s en la cola")
    # 5. material del clip
    if dur_clip:
        for x in items:
            if clave_in not in x and clave_in != "in":
                continue
            D = dur_clip(x)
            if not D:
                continue
            d = (_fr(x["t1"], fps) - _fr(x["t0"], fps)) / fps
            s0 = float(x.get(clave_in, 0) or 0)
            lo, hi = pre_f / fps, D - 1 / fps - d          # el clip tiene que alcanzar hasta el último cuadro (+1 de margen)
            if hi < lo - EPS:
                notas.append(f"⚠ {_nombre(x)[-34:]}: el clip dura {D:.2f} s y el tramo pide {d:.2f} s (+pre-roll) → se estira/asoma")
                continue
            s1 = min(max(s0, lo), hi)
            if abs(s1 - s0) > 1e-3:
                notas.append(f"{_nombre(x)[-34:]} {clave_in} {s0:.3f}→{s1:.3f} "
                             + ("(pre-roll de 2 cuadros)" if s1 > s0 else f"(el clip dura {D:.2f} s)"))
                x[clave_in] = round(s1, 4)
    return notas


def _ruta(edit, p):
    q = Path(p)
    return q if q.is_absolute() else (Path(edit).parent / q)


def _vecinos_compose(edit):
    c = Path(edit) / "compose.json"
    if not c.exists():
        return []
    d = json.loads(c.read_text(encoding="utf-8"))
    return [(x["t0"], x["t1"], "verde") for x in d.get("inserts", []) if "t0" in x and "t1" in x and not x.get("card")]


def _fin(edit):
    for n in ("av_nosubs_prebroll.mp4", "av_nosubs.mp4"):
        p = Path(edit) / n
        if p.exists():
            d = dur_ffprobe(p)
            if d:
                return d
    try:
        return max(t["out1"] for t in json.loads((Path(edit) / "timeline.json").read_text(encoding="utf-8"))["takes"])
    except Exception:
        return None


def anclar_split(edit, planos, fin=None, dur_clip=None):
    """Planos de split.json (en el lugar). Usa cortes/palabras de timeline.json si está y los inserts de compose.json como vecinos."""
    edit = Path(edit)
    tl = (edit / "timeline.json").exists()
    cs, W = (CA.cortes(edit), CA.palabras(edit)) if tl else ([], [])
    fps = CA.fps_de(edit) if tl else 30
    cache = {}

    def dc(x):
        c = x.get("clip")
        if not c or Path(c).suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
            return None
        if c not in cache:
            cache[c] = dur_ffprobe(_ruta(edit, c))
        return cache[c]
    movibles = [p for p in planos if p.get("modo") != "placa" and "t0" in p and "t1" in p]
    return anclar(movibles, cs, W, fps, fin if fin is not None else _fin(edit), _vecinos_compose(edit),
                  dur_clip or dc, "in", 0)


def anclar_compose(edit, C, fin=None):
    """compose.json (en el lugar): inserts (grilla + corte + pre-roll/material); los pips siguen la grilla con su src_t0."""
    edit = Path(edit)
    tl = (edit / "timeline.json").exists()
    cs, W = (CA.cortes(edit), CA.palabras(edit)) if tl else ([], [])
    fps = CA.fps_de(edit) if tl else 30
    ins = [x for x in C.get("inserts", []) if "t0" in x and "t1" in x and not x.get("card")]
    cache = {}

    def dc(x):
        s = x.get("src")
        if not s or Path(s).suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
            return None
        if s not in cache:
            cache[s] = dur_ffprobe(_ruta(edit, s))
        return cache[s]
    # 03-11 (H35 ad9 en sombra, tras el merge de F2): insert y pip que arrancan/terminan en el MISMO cuadro son la pantalla verde
    # (la persona encima del fondo). Si el corte mueve ese borde del insert, el pip va con él: si no, el fondo cambia 1 cuadro
    # antes que la persona (b-roll solo = CUADRO INTRUSO, marco_pip rojo). Medido: la toma salta en el cuadro 58 (corte 1,950).
    pega = [(p, k, x) for p in C.get("pips", []) for k in ("t0", "t1") if k in p
            for x in ins if _fr(p[k], fps) == _fr(x[k], fps)]
    notas = anclar(ins, cs, W, fps, fin if fin is not None else _fin(edit), (), dc, "src_t0", 2)
    con_insert = {(id(p), k): x[k] for p, k, x in pega}
    for x in C.get("pips", []):                      # el pip sigue al a-roll (src_t0 = t0): se mueven juntos
        for k in ("t0", "t1"):
            if k in x:
                f = con_insert.get((id(x), k), _q(_fr(x[k], fps), fps))
                if k == "t0" and "src_t0" in x:
                    x["src_t0"] = round(x["src_t0"] + (f - x["t0"]), 4)
                x[k] = f
    return notas


def anclar_carpeta(edit, aplicar=False, compose=False):
    edit = Path(edit)
    notas = []
    s = edit / "split.json"
    if s.exists():
        S = json.loads(s.read_text(encoding="utf-8"))
        n = anclar_split(edit, S.get("planos", []))
        notas += ["split: " + x for x in n]
        if aplicar and n:
            shutil.copy2(s, str(s) + ".bak-anclar")
            s.write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
    c = edit / "compose.json"
    if compose and c.exists():
        C = json.loads(c.read_text(encoding="utf-8"))
        n = anclar_compose(edit, C)
        notas += ["compose: " + x for x in n]
        if aplicar and n:
            shutil.copy2(c, str(c) + ".bak-anclar")
            c.write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
    return notas


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    notas = anclar_carpeta(args[0], "--aplicar" in sys.argv, "--compose" in sys.argv)
    for n in notas:
        print("  ancla " + n)
    print(f"{len(notas)} borde(s) {'anclados' if '--aplicar' in sys.argv else 'por anclar'}")
    sys.exit(1 if notas and "--aplicar" not in sys.argv else 0)


if __name__ == "__main__":
    main()
