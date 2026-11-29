# -*- coding: utf-8 -*-
"""cupos_flow.py — cupos de video POR PESTAÑA de Flow, para CUALQUIER tanda (12-11: una sola herramienta).

Leandro 11-11: «el mismo ritmo POR pestaña, no combinado». Las pestañas ven el MISMO proyecto, así que en pantalla
aparecen los videos en curso de todas; esto cuenta sólo los de UNA, desde la bitácora (`bitacora_flow.py`): un video
está en curso si se pegó (PEGAR) y todavía no tiene LISTO (ni se cerró a mano).

    python -P scripts/flow/cupos_flow.py <T> ver <p1|p2>                     # ANTES de cada envío de video: ¿hay cupo?
    python -P scripts/flow/cupos_flow.py <T> pausa <p1|p2>                   # la pausa de cada ~21 videos de ESTA pestaña
    python -P scripts/flow/cupos_flow.py <T> cerrar <p1|p2> <adN> <bK|BK> "<motivo>"   # sacar de la cuenta algo pegado
                                                                             #   que NO quedó en curso (no se envió / falló)

Qué pieza va en qué pestaña lo dice `<T>/_flow/_pestanas.json` (el coordinador lo escribe al repartir):
    {"pestanas": {"p1": ["ad2", "ad3"], "p2": ["ad5", "ad6"]}, "desde": "2026-11-12T15:00"}
    · si dos pestañas comparten pieza, por clase: "p1": {"aroll": ["ad1", "ad7"], "broll": ["ad5"]}
    · "desde": las pausas de antes no cuentan (la hora en que arrancan las pestañas)
El estado (`_cupos_cerrados.json`, `_cupos_pausas.json`) vive al lado, en `<T>/_flow/`.

Reglas (las del 11-11, para CADA pestaña por separado):
  · envío ×2 (a-roll) sólo si EN CURSO ≤ 14 · envío ×1 (b-roll) sólo si EN CURSO ≤ 15 → máximo 16 en curso
  · cada ~21 videos de esta pestaña desde su última pausa → `pausa` (35-50 s, `bitacora_flow.py esperar`)
  · objetivo de Leandro: ~63 envíos de video cada 25 min POR PESTAÑA (el ritmo se imprime, no frena)

Reemplaza a las copias por tanda del scratchpad (cupos_flow.py = H72, cupos_flow_h73.py, cupos_flow_h29.py; guardadas
en `scripts/flow/_viejos/`). Test de paridad contra ellas: `scripts/verificar/test_cupos_flow.py`.
"""
import csv
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bitacora_flow as B  # noqa: E402

TOPE_X2, TOPE_X1 = 14, 15     # en curso máximo para mandar ×2 / ×1
PAUSA_CADA = 21               # videos de la pestaña desde su última pausa
VENTANA_MIN, OBJETIVO = 25, 63
# (13-11, Cola Flow 0.7.2.18) UNA sola pestaña (PROCEDIMIENTO §3b, Leandro 10-11): hasta 8 videos en curso si el envío es ×2,
# 6 si es ×1; cada ~15 videos enviados (un ×2 cuenta 2) una pausa de 35-50 s; imágenes sin pausa. Los topes de arriba son POR
# PESTAÑA con varias. La extensión lo lee de selectores-v2.json `ritmo_video` (paridad: test_cola_desde_doc.py)
UNA_PESTANA = {"en_curso_x2": 8, "en_curso_x1": 6, "pausa_cada": 15, "pausa_s": [35, 50]}
# (29-11 ~02:00, Leandro) COPIAS por envío de video — UNA definición. Modelo que COBRA créditos (Omni…) = ×1 («el ×2 cobra el doble;
# con Omni ×1 casi no falla») · Veo 3.1 Lite [Lower Priority] (0 créditos): b-roll ×2 · a-roll ×3 (pisa «a-roll ×2 · b-roll ×1» del
# 10-11 y el «×1» de VIDAL 26-11, momentáneo). Consumidores: cola.cola_desde_doc (copias + destino) · vigilar_bajadas.esperado (lo
# que falta bajar). Test: verificar/test_cola_desde_doc.py
COPIAS_COBRA = 1
COPIAS_LITE = {"aroll": 3, "broll": 2}
# Tandas generadas ANTES del 29-11 (regla 10-11: a-roll ×2 · b-roll ×1): para medir lo bajado de una tanda vieja
# (`vigilar_bajadas.py --copias-10-11`, test_vigilar_bajadas sobre H73/H29/H74).
COPIAS_10_11 = {"aroll": 2, "broll": 1}


def copias(clase, cobra=False, lite=None):
    """Copias de un envío de video: `clase` "aroll" | "broll"; `cobra` = modelo con créditos (Omni…) → ×1;
    `lite` = otra tabla para Lite (p. ej. COPIAS_10_11 en tandas viejas); por defecto COPIAS_LITE."""
    return COPIAS_COBRA if cobra else (lite or COPIAS_LITE)[clase]


def nombres_copias(destino, n):
    """Los nombres de bajada de las `n` copias de un `destino` — gemela de CF.nombresCopias (comun.js): «{j}» → 1..n (a-roll
    ad1-b2-1..3) · «{-j}» → la 1.ª SIN sufijo (ad2-B3.mp4, el principal) y la j.ª «-j» · ×1 tal cual · ×N sin marcador → None.
    (29-11 tarde) Consumidores: puente_flow.en_disco_de (lo ya bajado no se regenera) · vigilar_bajadas.faltan."""
    d = str(destino or "")
    n = max(1, int(n or 1))
    if n > 1 and not re.search(r"\{-?j\}", d):
        return None
    return [d.replace("{-j}", f"-{j + 1}" if j else "").replace("{j}", str(j + 1)) for j in range(n)]


def carpeta_flow(T):
    """`Downloads/<T>-LEAN/_flow` o `Downloads/<T>/_flow` (tandas sin -LEAN) — la misma de la bitácora."""
    return B.carpeta(T).parent


def _json(p, d):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return d


def normalizar(cfg):
    """Cada pestaña → {"aroll": set, "broll": set, "piezas": [...]}. Una lista = las dos clases de esas piezas."""
    pest = {}
    for q, v in cfg["pestanas"].items():
        if isinstance(v, dict):
            ar, br = list(v.get("aroll", [])), list(v.get("broll", []))
        else:
            ar = br = list(v)
        piezas = list(dict.fromkeys(ar + br))
        pest[q] = {"aroll": set(ar), "broll": set(br), "piezas": piezas}
    return {"pestanas": pest, "desde": cfg.get("desde", "")}


def cargar_config(fl):
    p = fl / "_pestanas.json"
    if not p.exists():
        sys.exit(f"✗ falta {p} — escribilo al repartir las pestañas, p. ej.:\n"
                 '  {"pestanas": {"p1": ["ad2", "ad3"], "p2": ["ad5", "ad6"]}, "desde": "2026-11-12T15:00"}')
    return normalizar(json.loads(p.read_text(encoding="utf-8")))


def leer_filas(bitacora):
    with open(bitacora, encoding="utf-8", newline="") as f:
        return [r for r in csv.reader(f) if len(r) >= 4]


def clave_video(bloque):
    """('b3', 2) para a-roll · ('B5', 1) para b-roll · None si no es video."""
    if re.fullmatch(r"b\d+", bloque):
        return bloque, 2
    m = re.fullmatch(r"(B\d+)-video", bloque)
    return (m.group(1), 1) if m else None


def _toca(cfg, quien, pieza, w):
    p = cfg["pestanas"][quien]
    return pieza in (p["aroll"] if w == 2 else p["broll"])


def estado(cfg, quien, filas, cerrados, ult_pausa, ahora):
    """(en curso {(pieza, bloque): peso}, videos desde la última pausa, videos en los últimos 25 min) de UNA pestaña."""
    hoy = ahora.strftime("%Y-%m-%d")
    F = [r for r in filas if r[0].startswith(hoy)]
    listos = {(r[2], r[3].replace("-video", "")) for r in F if r[1] == "LISTO"}   # LISTO con o sin «-video»

    def mio(r):
        if r[1] != "PEGAR":
            return None
        cv = clave_video(r[3])
        return cv if cv and _toca(cfg, quien, r[2], cv[1]) else None

    pegados = {}
    for r in F:
        cv = mio(r)
        if cv:
            pegados[(r[2], cv[0])] = cv[1]
    en_curso = {k: w for k, w in pegados.items() if k not in listos and k not in cerrados}
    desde_pausa, vistos = 0, set()
    for r in F:
        cv = mio(r) if r[0] > ult_pausa else None
        if cv and (r[2], cv[0]) not in vistos:
            vistos.add((r[2], cv[0]))
            desde_pausa += cv[1]
    hace = (ahora - timedelta(minutes=VENTANA_MIN)).strftime("%Y-%m-%dT%H:%M:%S")
    ult = {(r[2], cv[0]) for r in F if r[0][:19] >= hace and (cv := mio(r))}
    return en_curso, desde_pausa, len(ult)


def decidir(n_en_curso, desde_pausa):
    return {"x2": n_en_curso <= TOPE_X2, "x1": n_en_curso <= TOPE_X1, "pausa": desde_pausa >= PAUSA_CADA}


def _estado_de(T, quien):
    fl = carpeta_flow(T)
    cfg = cargar_config(fl)
    if quien not in cfg["pestanas"]:
        sys.exit(f"✗ {quien} no está en {fl / '_pestanas.json'} ({', '.join(cfg['pestanas'])})")
    cerr = {tuple(x) for x in _json(fl / "_cupos_cerrados.json", [])}
    ult = _json(fl / "_cupos_pausas.json", {}).get(quien, cfg["desde"])
    return estado(cfg, quien, leer_filas(fl / "bitacora.csv"), cerr, ult, datetime.now())


def ver(T, quien):
    en_curso, desde_pausa, ult = _estado_de(T, quien)
    n = sum(en_curso.values())
    d = decidir(n, desde_pausa)
    lista = " · ".join(f"{p} {b}{'(×2)' if w == 2 else ''}" for (p, b), w in sorted(en_curso.items())) or "ninguno"
    no = "NO (esperá a que terminen; mientras, imágenes)"
    print(f"{T} {quien} · EN CURSO {n} video(s): {lista}")
    print(f"  ×2 a-roll: {'SÍ' if d['x2'] else no}  ·  ×1 b-roll: {'SÍ' if d['x1'] else no}")
    print(f"  ritmo: {ult} videos enviados por {quien} en los últimos {VENTANA_MIN} min (objetivo de Leandro: ~{OBJETIVO} por pestaña)")
    if d["pausa"]:
        print(f"  ⏸ llevás {desde_pausa} videos desde tu última pausa → ANTES de mandar otro: cupos_flow.py {T} pausa {quien}")
    else:
        print(f"  videos desde tu última pausa: {desde_pausa} (pausa a los ~{PAUSA_CADA})")
    print("  (si en pantalla ves terminado alguno de esta lista: LISTO primero y volvé a correr esto)")
    return 0


def pausa(T, quien):
    fl = carpeta_flow(T)
    if quien not in cargar_config(fl)["pestanas"]:
        sys.exit(f"✗ {quien} no está en {fl / '_pestanas.json'}")
    rc = B.main([T, "esperar", "35", "50"])
    p = fl / "_cupos_pausas.json"
    d = _json(p, {})
    d[quien] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]
    p.write_text(json.dumps(d), encoding="utf-8")
    print(f"pausa de {quien} anotada; la cuenta de videos de {quien} vuelve a 0")
    return rc


def cerrar_en(fl, cfg, quien, pieza, bloque, motivo, anotar=True):
    if quien not in cfg["pestanas"] or pieza not in cfg["pestanas"][quien]["piezas"]:
        sys.exit(f"✗ {pieza} no es de {quien}")
    b = bloque.replace("-video", "")
    p = fl / "_cupos_cerrados.json"
    d = _json(p, [])
    d.append([pieza, b])
    p.write_text(json.dumps(d), encoding="utf-8")
    if anotar:
        B.anotar(fl.parent.name, "NOTA", "", "", f"{quien} cupo cerrado {pieza} {b}: {motivo}")
    print(f"{pieza} {b} fuera de la cuenta de {quien}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[1] in ("ver", "pausa", "cerrar"):
        T, cmd, q = a[0], a[1], a[2]
        if cmd == "ver":
            sys.exit(ver(T, q))
        if cmd == "pausa":
            sys.exit(pausa(T, q))
        if cmd == "cerrar" and len(a) == 6:
            fl = carpeta_flow(T)
            sys.exit(cerrar_en(fl, cargar_config(fl), q, a[3], a[4], a[5]))
    sys.exit(__doc__)
