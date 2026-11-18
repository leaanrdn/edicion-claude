# -*- coding: utf-8 -*-
"""cadencia_fonemas.py — ninguna cola llega a Flow con un a-roll por DEBAJO del piso de fonemas de su clip, y el objetivo
de cada pieza sale de la cadencia de SU referencia (Leandro 16-11, H77: los clips a-roll hablaron 7-20 % más lento que su
ref en 5 de 6 piezas y la ref 6 PAUSADA perdió sus pausas).

POR QUÉ (medido 16-11 sobre H77 + H70-H75, 49 + 113 clips con lo PEDIDO al motor reconstruido):
  · NO era fonemas-vs-sílabas: fonemas por sílaba 2,0-2,7 (mediana 2,24); corr(tiempo hablado, fonemas) 0,815 vs sílabas
    0,814; dispersión de velocidad 17,3 % vs 17,0 %. La unidad de medida sigue siendo fonemas; las sílabas se muestran al lado.
  · La causa: la cola de H77 la armó un script de tanda (H77/_MEDICION/armar_cola_h77.py) que ESCALÓ el piso al largo de cada
    Omni (4-12 s): toma de 5 s → «piso» 70. Pedido 55-85 fonemas → 10,6 fon/s hablando; 100-120 → 14,6 (corr 0,55). Las
    tandas con el piso de 112 (H70-H75, Veo LP 8 s, 113 clips) hablaron PLANO a 15,2 fon/s (corr 0,06): el piso ES lo que
    mantenía la cadencia. Veo/Omni estira la voz cuando le piden poco texto.
  · REGLA DE LEANDRO (27-09, «que el mínimo sea 112 fonemas») NO se baja: un clip MÁS CORTO que 8 s no baja el piso
    (`rango_clip(max(8, clip_s))`); uno más LARGO lo sube a su escala (10 s = 140). Una toma que no llega se junta con la
    vecina o se alarga con relleno hasta el piso; no se manda corta.

OBJETIVO por pieza (informativo, nunca baja el piso): sil/s objetivo de la ref (`_referencias/_cadencia.json`, de
`scripts/analisis/cadencia_ref.py`) × fon/sil del texto (o 2,24) × segundos de habla del clip (clip − 0,5 s de aire), acotado
a [piso, techo de empaquetado]. Una ref RÁPIDA sube el objetivo por encima del piso; una PAUSADA NO lo baja: el piso manda
y las pausas se piden explícitas en el bloque (`frase_pausas`). La edición las CONSERVA (16-11, HERRAMIENTA G):
`comun/costura.py` da a la réplica de una ref PAUSADA el aparte de su ref (`pausa_mediana_s`, el mismo default 0,5 de acá)
en `build.py` (costura + fin de frase dentro de la toma), `aire_bloques`, `build_av` y `cortar_entregable`.

API:
    clip_s(item) -> int                 «8 s» → 8 (por defecto 8)
    pedido(item) -> str                 el texto que SE LE PIDE al motor (Audioline del prompt; si no, audioline + relleno)
    piso_techo(item) -> (piso, techo)   rango_clip(max(8, clip_s))
    objetivo(item, cad) -> int|None     ver arriba (None si no hay cadencia de su ref)
    revisar(items, cad=None) -> [(id, rojo, aviso, fila)]   rojo = bajo el piso · aviso = bajo el objetivo de su ref
    frase_pausas(c) -> str|None         ref PAUSADA: la pausa explícita que se pide en el bloque
    cadencia_de(T) -> dict              Downloads/<T>/_referencias/_cadencia.json ({} si no existe)
    fila_informe(fila) -> str           «fon … (sil …)»: sílabas al lado de fonemas
    aplica(x) -> bool                   H78 o posterior (lo ya generado no se frena en el armado; `--revisar` corre siempre)
Lo usa: scripts/flow/cola.py (`alarma_fonemas`: `--revisar` sobre cualquier cola y `cola_desde_doc` H78+).
Prueba: `python -P scripts/comun/cadencia_fonemas.py` (autotest) · scripts/verificar/test_cadencia_fonemas.py.
"""
import json
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
for _p in (EDIC, EDIC / "scripts" / "analisis", Path(__file__).resolve().parent):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
from fonemas import fonemas, rango_clip                  # noqa: E402
from cadencia_ref import silabas_es, FON_POR_SIL         # noqa: E402  (sílabas: informativo · 2,24 fon/sil, una sola fuente)
import etiqueta_mentra as _EM                            # noqa: E402

AIRE_S = 0.5            # aire al final del clip (el mismo que cadencia_clip.py --meta)
DESDE = 78              # como `manos`: H77 y antes ya están generadas
_AUDIOLINE = re.compile(r'Audioline:\s*["“](.+?)["”]\s*(?:Expresiones:|ACCENT:|$)', re.S)


def clip_s(it) -> int:
    m = re.search(r"\d+", str(it.get("dur") or ""))
    return int(m.group()) if m else 8


def pedido(it) -> str:
    """Lo que se le pide al motor, tal cual: el Audioline del prompt (lo que se PEGA en Flow); si el prompt no lo trae,
    audioline + relleno del ítem (cola desde el doc) o guion + relleno_txt (scripts de tanda)."""
    m = _AUDIOLINE.search(it.get("prompt_video") or "")
    if m:
        return m.group(1).strip()
    partes = [it.get("audioline") or it.get("guion"), it.get("relleno") or it.get("relleno_txt")]
    return " ".join(p for p in partes if isinstance(p, str) and p).strip()


def piso_techo(it):
    lo, hi, _ = rango_clip(max(8, clip_s(it)))
    return lo, hi


def _cad_ref(it, cad):
    if not cad:
        return None
    k = str(it.get("ref") or "")
    if k not in cad:
        k = re.sub(r"\D", "", str(it.get("pieza") or ""))
    return cad.get(k)


def objetivo(it, cad):
    c, t = _cad_ref(it, cad), pedido(it)
    if not c or not c.get("sil_s_es_objetivo"):
        return None
    sil = silabas_es(t) if t else 0
    fps = (fonemas(t) / sil) if sil >= 10 else FON_POR_SIL
    lo, hi = piso_techo(it)
    return max(lo, min(hi, round(c["sil_s_es_objetivo"] * fps * (clip_s(it) - AIRE_S))))


def frase_pausas(c):
    """Ref PAUSADA (< 4,0 sil/s en inglés): lo que se le pide explícito al bloque. Nunca baja el piso de fonemas."""
    if not c or c.get("cadencia") != "PAUSADA":
        return None
    p = c.get("pausa_mediana_s") or 0.5
    return (f"hace una pausa de ~{p:.1f} s entre frase y frase (la ref hace {c.get('pausas_por_min', 0):.0f} pausas por "
            f"minuto, frases de ~{c.get('frase_mediana_s', 0):.1f} s)")


def revisar(items, cad=None):
    """-> [(id, rojo|None, aviso|None, fila)] de los a-roll con texto. `rojo`: pedido < piso de SU clip (frena);
    `aviso`: pedido < objetivo de su ref (informa)."""
    out = []
    for it in items:
        if it.get("tipo") != "video_aroll":
            continue
        t = pedido(it)
        if not t:
            continue
        f, s = fonemas(t), silabas_es(t)
        lo, hi = piso_techo(it)
        ob = objetivo(it, cad)
        fila = {"id": it["id"], "fon": f, "sil": s, "piso": lo, "techo": hi, "objetivo": ob, "clip_s": clip_s(it),
                "cadencia": (_cad_ref(it, cad) or {}).get("cadencia")}
        rojo = aviso = None
        if f < lo:
            rojo = (f"CADENCIA: pide {f} fonemas ({s} sílabas) y el piso de su clip de {max(8, clip_s(it))} s es {lo} "
                    f"(Leandro 27-09, «que el mínimo sea 112»): Veo estira la voz cuando le piden poco — juntá la toma "
                    f"con la vecina o alargala con relleno hasta {lo}")
        elif ob and f < ob:
            aviso = (f"cadencia: {f} fonemas ({s} sílabas) < {ob} que pide la ref ({fila['cadencia']}, "
                     f"{_cad_ref(it, cad)['sil_s_es_objetivo']} sil/s) — subí el texto o el relleno")
        out.append((it["id"], rojo, aviso, fila))
    return out


def cadencia_de(T):
    p = DL / str(T) / "_referencias" / "_cadencia.json"
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


def fila_informe(fila) -> str:
    ob = f" · objetivo {fila['objetivo']}" if fila.get("objetivo") else ""
    return f"fon {fila['fon']} (sil {fila['sil']}) · piso {fila['piso']} en {max(8, fila['clip_s'])} s{ob}"


def aplica(x) -> bool:
    return _EM.aplica(x, desde=DESDE)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    base = "Escena: x. Audioline: \"%s\" Expresiones: tono tranquilo. ACCENT: voseo."
    corto = {"id": "a", "tipo": "video_aroll", "dur": "5 s", "pieza": "ref2", "ref": "2",
             "prompt_video": base % "Posta. Probalo y me contás."}
    r = revisar([corto], {"2": {"sil_s_es_objetivo": 6.89, "cadencia": "RÁPIDA"}})
    assert r and r[0][1] and "112" in r[0][1], r          # un clip de 5 s NO baja el piso
    largo = {"id": "b", "tipo": "video_aroll", "dur": "8 s", "audioline": "uno dos tres " * 40, "relleno": None}
    assert revisar([largo])[0][1] is None
    assert piso_techo({"dur": "10 s"})[0] == 140 and piso_techo({"dur": "4 s"})[0] == 112
    assert frase_pausas({"cadencia": "NORMAL"}) is None and "pausa" in frase_pausas(
        {"cadencia": "PAUSADA", "pausa_mediana_s": 0.7, "pausas_por_min": 22.5, "frase_mediana_s": 1.7})
    print("OK")
