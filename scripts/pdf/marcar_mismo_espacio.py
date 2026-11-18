# -*- coding: utf-8 -*-
"""marcar_mismo_espacio.py — en el doc de producción, marca en CIAN cada b-roll cuyo plano de la referencia ocurre en el
MISMO LUGAR que otro (Leandro 07-11: «identificación de misma escenografía/espacio entre escenas/planos/cortes; para
perfeccionamiento de prompts» → eligió «texto + marca»: mismas palabras de lugar en los prompts y una marca en el PDF;
nada se adjunta en Flow).

    python scripts/pdf/marcar_mismo_espacio.py <config.json> <TANDA> [--seco]     (suelto; normalmente lo llama
                                                                                 `pdf_produccion_desde_bloques.py`)

De dónde sale: el espacio de cada plano lo mide `scripts/analisis/espacios.py` (fondo sin persona ni carteles) y llega
al `_analisis/<ref>.json` / `<ref>_PLANOS.json` como `espacio` ("E2"). El plano de cada fila sale de su NOTA
(«<ref> plano 7 · 9,4-10,8 s», igual que `planos_vs_prompts.py`). Sin espacios medidos (tandas viejas) → no marca nada.

Marcas (casilla izquierda, debajo de las de `marcar_mismo_avatar.py`, con SU regex: aquella no la borra):
  · ■ MISMO ESPACIO que el A-ROLL           el lugar del espacio es también el de NUESTRO a-roll (los planos de las
                                            líneas `PLANO FUERA: … — es nuestro a-roll` de la pieza; sin esas líneas,
                                            los planos medidos «habla a cámara» seguros. NO cualquiera que hable: en
                                            S19 hablan un médico y una pareja en la cocina y no son nuestro avatar)
  · ■ MISMO ESPACIO que «<id>»              el primer b-roll de ese espacio (legible.py lo cambia por «B-ROLL n»)
  · ■ MISMO ESPACIO: vuelve en «<id>», …    en el primero, para generarlos con el mismo lugar
Idempotente: borra sus marcas viejas antes de poner las nuevas.
"""
import json
import re
import sys
from pathlib import Path

CIAN = "#00838F"
MARCA_RE = re.compile(r"<br/><font size=7 color='" + CIAN + r"'><b>■ MISMO ESPACIO.*?</b></font>")


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def _marca(texto):
    return f"<br/><font size=7 color='{CIAN}'><b>■ {texto}</b></font>"


def _pvp():
    p = str(Path(__file__).resolve().parents[1] / "verificar")
    if p not in sys.path:
        sys.path.insert(0, p)
    import planos_vs_prompts as PV
    return PV


def espacio_por_fila(T, ref, filas, n=None):
    """{ident: "E2"} para las filas [(ident, nota)] + set de espacios donde está NUESTRO a-roll. ({}, set()) sin datos."""
    if not T or not ref:
        return {}, set()
    PV = _pvp()
    M, _ = PV.medido(T, ref)
    if not M:
        return {}, set()
    planos = PV.planos_de(T, ref)
    por_n = {p[0]: p for p in planos}

    def en(p):
        best = max(M, key=lambda m: min(m[1], p[2]) - max(m[0], p[1]))
        return best if min(best[1], p[2]) - max(best[0], p[1]) > 0 else None
    out = {}
    for ident, nota in filas:
        if "otro espacio" in nota.lower():
            continue
        esp = {m[3] for k in PV.planos_de_nota(nota, planos, ref) if k in por_n
               for m in [en(por_n[k])] if m and m[3]}
        if len(esp) == 1:
            out[ident] = esp.pop()
    sec = PV.seccion_de(PV.guion_de(T), n) if n else ""
    if "PLANO FUERA:" in sec:     # lo que el agente declaró a-roll mirando los cuadros (VO sin a-roll → vacío)
        aroll = {m[3] for k in PV.fuera_de(sec)[1] if k in por_n for m in [en(por_n[k])] if m and m[3]}
    else:                         # sin PLANO FUERA: los planos medidos que hablan A CÁMARA seguros
        aroll = {m[3] for m in M if m[3] and (m[2] or {}).get("modo") == "habla_a_camara"
                 and (m[2] or {}).get("seguro", True)}
    return out, aroll


def marcar_video(v, T, ref):
    """Marca las filas de B-ROLL de UNA pieza. -> lista de ids marcados."""
    filas = []
    for s in v["secciones"]:
        t_sec = s.get("t", "")
        if not s.get("tabla") or not (t_sec.startswith("B-ROLL") or t_sec.startswith("BLOQUES A-ROLL (POV")):
            continue
        for fila in s["tabla"]["rows"]:
            fila[0] = MARCA_RE.sub("", fila[0])
            ident = next((x for x in re.findall(r"<b>([^<]+)</b>", fila[0])
                          if not re.match(r"(BLOQUE|B-ROLL) \d+$", x)), "")
            celda_i = next((c for c in fila[1:] if "<i>" in c), fila[0] if "<i>" in fila[0] else "")
            nota = _txt(celda_i.rsplit("<i>", 1)[1]) if celda_i else ""
            filas.append((fila, ident, nota))
    pieza = re.search(r"c(\d+)$", v.get("n", ""))
    esp, aroll = espacio_por_fila(T, ref, [(i, nt) for _, i, nt in filas], pieza.group(1) if pieza else None)
    grupos = {}
    for _, ident, _ in filas:
        if ident in esp:
            grupos.setdefault(esp[ident], []).append(ident)
    marcados = []
    for fila, ident, _ in filas:
        e = esp.get(ident)
        if not e:
            continue
        otros = grupos[e]
        if e in aroll:
            fila[0] += _marca("MISMO ESPACIO que el A-ROLL")
        elif len(otros) < 2:
            continue           # lugar repetido en la ref, pero un solo b-roll nuestro cae ahí: nada que igualar
        elif otros[0] != ident:
            fila[0] += _marca(f"MISMO ESPACIO que «{otros[0]}»")
        else:
            fila[0] += _marca("MISMO ESPACIO: vuelve en " + ", ".join(f"«{x}»" for x in otros[1:]))
        marcados.append(ident)
    return marcados


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if len(argv) < 2:
        print(__doc__)
        return 2
    p, T = Path(argv[0]), argv[1]
    cfg = json.loads(p.read_text(encoding="utf-8"))
    PV = _pvp()
    gdir = PV.TN.guiones_dir(T)
    spec = next(iter(sorted(gdir.glob("_bloques-*.json"))), None)
    crs = json.loads(spec.read_text(encoding="utf-8")).get("creativos", {}) if spec else {}
    tot = 0
    for v in cfg["videos"]:
        m = re.search(r"c(\d+)$", v.get("n", ""))
        ref = (crs.get(m.group(1)) or {}).get("winner") if m else None
        ids = marcar_video(v, T, ref)
        tot += len(ids)
        if ids:
            print(f"{v['n']} ({ref}): {len(ids)} b-roll con lugar repetido — {', '.join(ids)}")
    print(f"total: {tot} marcados")
    if "--seco" not in argv:
        p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
