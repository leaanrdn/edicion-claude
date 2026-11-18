# -*- coding: utf-8 -*-
"""costura.py — EL HUECO entre frases, UNA vez para todos: la regla de la casa (27-09) + la réplica de una ref PAUSADA (16-11).

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun import costura as COS
    COS.objetivo(edit_dir, job=None)     -> {"seguido": 0.080, "aparte": 0.185 | pausa de SU ref PAUSADA}
    COS.bandas(edit_dir, job=None)       -> {clase: (objetivo − 0,03, objetivo + 0,03)}
    COS.pausas_ref(edit_dir, job=None)   -> {"aparte_s", "ref", "cadencia", "pausas_por_min"} | None   (el LECTOR)
    COS.pausas_ref_pieza(tdir, pieza)    -> lo mismo, derivado de `_referencias/_cadencia.json`         (el que ESCRIBE)
    COS.pausa_frase(removed, ws, aparte, borde, desde, hasta) -> (removed, log)   el recorte interno que deja la pausa
    COS.linea(pr) -> str                 la línea para el log del motor / la ficha

REGLA 27-09 (Leandro, `reglas/EDICION-CORTES-Y-MOTOR.md` «LA COSTURA ENTRE CLIPS»): hueco fin audible → ataque, medido con
el instrumento de `aire_bloques` sobre la voz sola: punto y APARTE 0,185 s · coma / punto SEGUIDO 0,080 s, ±0,03. Los
silencios internos se recortan siempre (03-11).

REGLA 16-11 (Leandro, H77 ad6): la pieza que REPLICA una referencia PAUSADA (`<T>/_referencias/_cadencia.json`, de
`scripts/analisis/cadencia_ref.py`; el mismo archivo que lee `cadencia_fonemas.cadencia_de`) conserva la pausa de esa
ref: el punto y aparte dura su `pausa_mediana_s` (H77 ref 6: 0,48 s) — en la COSTURA y en el fin de frase DENTRO de una
toma (lo que `cadencia_fonemas.frase_pausas` le pide a Veo que haga). La coma sigue en 0,080; una pieza que no replica
una ref PAUSADA no cambia. H77 ad6 salió con 3,4 pausas/min contra 22,5 de su ref: `build.py` recortaba cada pausa a
~0,18 s y `aire_bloques` rechazaba el hueco largo.
  · Un fin de frase donde la toma NO trae silencio NO se estira (no se inventa silencio): queda como vino y se anota
    («corta») en el `timeline.json` del motor (`takes[].pausas_ref`).
  · Tono de sala: NO se agrega. El aire de la costura sigue siendo silencio digital sobre cuadros reales (como siempre);
    `aire_bloques` cuenta > −80 dB en la cola como «ruido del clip colgando» (rojo) y la cama de música lo tapa.

DE DÓNDE SALE EL VALOR (una sola cadena, sin sincronizar nada):
  1. `job.json` `"pausas_ref"` (override de un job a mano; `null` = apagado) →
  2. `<T>/_edicion.json` [pieza] `"pausas_ref"` (lo escribe `scripts/guion/prellenar_edicion.py`; `null` = apagado) →
  3. derivado de `_cadencia.json` + la ref de la pieza (`cartel_auto.referencia`: `_musica.json` mapa →
     `estructura_referencia.winner_de`). Así una tanda prellenada ANTES del 16-11 también sale bien.
La pieza = la carpeta de `edit_dir` (`<T>/<pieza>/edit`).

LOS QUE LEEN (todos con esta función; nombrarlos al tocarla — SISTEMA-Y-PROTOCOLO § HERRAMIENTA):
  · `~/.claude/skills/edicion-aroll/build.py` — `COSTURA_HUECO` (aire de la costura) + `pausa_frase` (recorte interno).
  · `scripts/verificar/aire_bloques.py` — `main` (a-roll) y `main_vo` (`--vo`): la banda de cada costura/pausa.
  · `~/.claude/skills/ugc-broll-ad/build_av.py` — los huecos por clase de la VO sobre b-roll.
  · `scripts/componer/cortar_entregable.py` — `--pausa T --tipo punto|coma` (parche de una entregada): punto = el aparte.
  · `scripts/guion/prellenar_edicion.py` — escribe `pausas_ref` (por qué: la ref y sus pausas/min).
  · `scripts/guion/ficha_pieza.py` — la línea de la costura en la FICHA del editor.
  No leen el valor por pieza (a propósito): `scripts/componer/hook_mas_cuerpo.py` (hook → cuerpo COMPARTIDO de FOUNDER, no
  es una réplica: usa `OBJETIVO["aparte"]`) · `scripts/verificar/test_cortes.py` (casos sintéticos de la regla 27-09).
Test: `scripts/verificar/test_pausas_ref.py` (regla + prellenado + build.py/aire_bloques sintéticos).
"""
import json
from pathlib import Path

OBJETIVO = {"seguido": 0.080, "aparte": 0.185}   # Leandro 27-09 (medido sobre R66-c1, ver aire_bloques)
TOLERANCIA = 0.030
APARTE_MAX = 1.0      # tope sano de la pausa de una ref (una mediana > 1 s es un error de medición, no una pausa)
FIN_FRASE = (".", "?", "!", "…")
_EDIC = Path(__file__).resolve().parents[2]


def bandas_de(obj):
    return {k: (v - TOLERANCIA, v + TOLERANCIA) for k, v in obj.items()}


BANDAS = bandas_de(OBJETIVO)


def _leer(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def pausa_de_cadencia(c):
    """La pausa (s) que conserva la réplica de una ref con cadencia `c` (`_cadencia.json`[ref]); None si no es PAUSADA.
    Sin mediana medida → 0,5 (el mismo default que `cadencia_fonemas.frase_pausas`, lo que se le pidió a Veo)."""
    if not isinstance(c, dict) or c.get("cadencia") != "PAUSADA":
        return None
    p = float(c.get("pausa_mediana_s") or 0.5)
    return round(min(APARTE_MAX, max(OBJETIVO["aparte"], p)), 3)


def _ref_de(tdir, pieza):
    """El nombre de la ref de la pieza como lo resuelve `cartel_auto.referencia` (mapa → winner_de); None si no hay."""
    import sys
    comp = str(_EDIC / "scripts" / "componer")
    if comp not in sys.path:
        sys.path.append(comp)                        # al final: no tapa a nadie del que importa
    try:
        import cartel_auto
        f = cartel_auto.referencia(Path(tdir), pieza, None)
    except BaseException:  # noqa: BLE001  (cartel_auto puede hacer sys.exit; igual que cierre_pieza.ref_de_pieza)
        f = None
    if f:
        return Path(f).stem
    ref = (_leer(Path(tdir) / "_referencias" / "_musica.json").get("mapa") or {}).get(pieza)
    return str(ref) if ref else None


def pausas_ref_pieza(tdir, pieza):
    """El que ESCRIBE (y el último recurso del lector): `{"aparte_s", "ref", "cadencia", "pausas_por_min"}` si la pieza
    replica una ref PAUSADA de `<tdir>/_referencias/_cadencia.json`; None en cualquier otro caso."""
    tdir = Path(tdir)
    cad = _leer(tdir / "_referencias" / "_cadencia.json")
    if not cad or not any(isinstance(c, dict) and c.get("cadencia") == "PAUSADA" for c in cad.values()):
        return None                                  # barato: sin refs PAUSADAS ni se busca la ref de la pieza
    ref = _ref_de(tdir, pieza)
    c = cad.get(str(ref)) if ref is not None else None
    p = pausa_de_cadencia(c)
    if p is None:
        return None
    return {"aparte_s": p, "ref": str(ref), "cadencia": "PAUSADA", "pausas_por_min": c.get("pausas_por_min")}


def _normal(v):
    if v is None or v is False:
        return None
    if isinstance(v, (int, float)):
        v = {"aparte_s": float(v)}
    if not isinstance(v, dict):
        return None
    try:
        a = float(v.get("aparte_s"))
    except (TypeError, ValueError):
        return None
    if a <= 0:
        return None
    return {**v, "aparte_s": round(min(APARTE_MAX, a), 3)}


def pausas_ref(edit_dir=None, job=None):
    """El LECTOR: job → `_edicion.json` de la pieza → derivado de `_cadencia.json`. None = la regla de siempre."""
    if isinstance(job, dict) and "pausas_ref" in job:
        return _normal(job["pausas_ref"])
    if edit_dir is None:
        return None
    pdir = Path(edit_dir).resolve().parent
    tdir, pieza = pdir.parent, pdir.name
    ed = _leer(tdir / "_edicion.json")
    pc = ed.get(pieza) if isinstance(ed.get(pieza), dict) else {}
    if "pausas_ref" in pc:
        return _normal(pc["pausas_ref"])
    return pausas_ref_pieza(tdir, pieza)


def aparte_s(edit_dir=None, job=None):
    pr = pausas_ref(edit_dir, job)
    return pr["aparte_s"] if pr else None


def objetivo(edit_dir=None, job=None):
    a = aparte_s(edit_dir, job)
    return {**OBJETIVO, **({"aparte": a} if a else {})}


def bandas(edit_dir=None, job=None):
    return bandas_de(objetivo(edit_dir, job))


def linea(pr):
    if not pr:
        return ""
    ppm = pr.get("pausas_por_min")
    return (f"RÉPLICA PAUSADA (ref {pr.get('ref', '?')}" + (f", {ppm} pausas/min" if ppm is not None else "")
            + f"): punto y aparte {pr['aparte_s']:.3f} s ±{TOLERANCIA:.2f} en la costura y en el fin de frase dentro de "
            f"la toma · coma {OBJETIVO['seguido']:.3f} (Leandro 16-11)")


def fronteras(ws):
    """Fines de frase DENTRO de una toma (tiempo del clip): [(fin de la palabra con . ? ! …, inicio de la siguiente, palabra)]."""
    out = []
    for k in range(1, len(ws)):
        t = (ws[k - 1].get("text") or "").strip().rstrip("»\"'”’)")
        if t.endswith(FIN_FRASE):
            out.append((float(ws[k - 1]["end"]), float(ws[k]["start"]), t))
    return out


def pausa_frase(removed, ws, aparte, borde, desde=0.0, hasta=None, tol=0.15, fijos=()):
    """El recorte interno de una toma con la pausa de la ref: en cada fin de frase, los recortes que caen en esa pausa se
    ACHICAN (desde el centro, parejo a los dos lados) hasta que lo que queda de silencio ≈ `aparte`. Lo que queda hoy se
    estima como el tramo de los recortes + `borde` a cada lado (los recortes del motor dejan KEEP_EDGE contra cada
    palabra). Nunca agrega silencio: si la pausa natural es más corta, queda entera («corta» en el log).
    `removed` = [(s, e)] en tiempo del clip (s ≤ 0 = la cabeza, no se toca). `fijos` = recortes que NO vuelven aunque
    caigan en la pausa (en `build.py`: los ruidos de `strange_sounds` y los `removed` manuales del take).
    -> (removed nuevo, ordenado y unido, log)."""
    rem = [[float(s), float(e)] for s, e in removed]
    log, vuelven = [], []
    for pe, ns, pal in fronteras(ws):
        if ns <= desde or (hasta is not None and ns >= hasta):
            continue
        idx = [i for i, (s, e) in enumerate(rem) if s > 0 and s < ns + tol and e > pe - tol]
        if not idx:
            nat = max(0.0, ns - pe)
            log.append({"t": round(pe, 3), "palabra": pal, "natural_s": round(nat, 3), "queda_s": round(nat, 3),
                        "estado": "corta" if nat < aparte - TOLERANCIA else "natural"})
            continue
        s0 = min(rem[i][0] for i in idx) - borde
        e0 = max(rem[i][1] for i in idx) + borde
        quitado = sum(rem[i][1] - rem[i][0] for i in idx)
        nat, ya = e0 - s0, (e0 - s0) - quitado
        falta = aparte - ya
        if falta > 0.005:
            for i in sorted(idx, key=lambda i: rem[i][0] - rem[i][1]):        # el recorte más largo primero
                s, e = rem[i]
                if (e - s) - falta >= 0.04:
                    rem[i] = [s + falta / 2, e - falta / 2]
                    falta = 0.0
                    break
                falta -= e - s
                rem[i] = None
            rem = [x for x in rem if x is not None]
            vuelven += [[float(s), float(e)] for s, e in fijos if s > 0 and s < ns + tol and e > pe - tol]
        queda = min(nat, aparte) if falta <= 0.005 else nat
        log.append({"t": round(pe, 3), "palabra": pal, "natural_s": round(nat, 3), "queda_s": round(queda, 3),
                    "estado": "ref" if nat >= aparte - TOLERANCIA else "corta"})
    mg = []
    for s, e in sorted(rem + vuelven):
        if mg and s <= mg[-1][1] + 1e-6:
            mg[-1][1] = max(mg[-1][1], e)
        else:
            mg.append([s, e])
    return [(round(s, 3), round(e, 3)) for s, e in mg], log


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    ws = [{"text": "Uno", "start": 0.3, "end": 0.7}, {"text": "dos.", "start": 0.7, "end": 1.2},
          {"text": "Tres,", "start": 2.16, "end": 2.66}, {"text": "cuatro", "start": 3.62, "end": 4.0},
          {"text": "Seis.", "start": 4.0, "end": 4.4}, {"text": "Siete", "start": 4.6, "end": 5.0}]
    rem = [(0.0, 0.14), (1.35, 2.07), (2.81, 3.53)]     # punto 0,9 s · coma 0,9 s → recortes con 0,09 de borde
    nuevo, log = pausa_frase(rem, ws, 0.48, 0.09, desde=0.14, hasta=5.0)
    punto = [r for r in nuevo if r[0] > 1 and r[0] < 2.2]
    assert nuevo[0] == (0.0, 0.14) and (2.81, 3.53) in nuevo, nuevo           # cabeza y coma intactas
    assert punto and abs((punto[0][0] - 1.26) + (2.16 - punto[0][1]) - 0.48) < 0.011, punto   # queda ≈ 0,48
    assert [x["estado"] for x in log] == ["ref", "corta"], log                # «Seis.» → «Siete» sin pausa: anotada
    clic = pausa_frase(rem, ws, 0.48, 0.09, desde=0.14, hasta=5.0, fijos=[(1.30, 1.36)])[0]
    assert (1.3, 1.36) in clic, clic                                          # un ruido recortado no vuelve
    corto = pausa_frase([(1.25, 1.55)], ws, 0.48, 0.09, hasta=5.0)[0]
    assert corto == [], corto                                                 # pausa natural 0,48: queda entera
    assert pausa_de_cadencia({"cadencia": "NORMAL", "pausa_mediana_s": 0.7}) is None
    assert pausa_de_cadencia({"cadencia": "PAUSADA", "pausa_mediana_s": 0.48}) == 0.48
    assert objetivo(job={"pausas_ref": {"aparte_s": 0.5}})["aparte"] == 0.5 and objetivo()["aparte"] == 0.185
    assert objetivo(job={"pausas_ref": None})["seguido"] == 0.080
    print("OK")
