# -*- coding: utf-8 -*-
"""Cupos de video POR PESTAÑA (11-11, Leandro: «el mismo ritmo POR pestaña, no combinado»).

Las dos pestañas ven el MISMO proyecto, así que en pantalla aparecen los videos en curso de las dos. Este script
cuenta sólo los de UNA pestaña, desde la bitácora: un video está en curso si se pegó (PEGAR) y todavía no tiene LISTO.

    python -P cupos_flow_h29.py ver <p1|p2>                    # ANTES de cada envío de video: ¿hay cupo?
    python -P cupos_flow_h29.py pausa <p1|p2>                  # la pausa de cada ~15 videos de ESTA pestaña (35-50 s)
    python -P cupos_flow_h29.py cerrar <p1|p2> <adN> <bK|BK> "<motivo>"   # sacar de la cuenta algo pegado que NO quedó en curso
                                                           #   (no se envió, o la tarjeta falló)

Reglas (las de hoy, para CADA pestaña por separado):
  · OBJETIVO desde 06:0x (Leandro: «63 clips cada 25 min… cada una»): ~63 envíos de video cada 25 min POR PESTAÑA
    (su ritmo a mano: 6 videos de 10-11 clips en 25 min). Los topes de en curso ya no frenan el ritmo:
    antes ×1.4 = 9/7 y pausa ~21 · ×1.2 = 10/7 y ~18 · ×1.0 = 8/6 y ~15
  · envío ×2 (a-roll) sólo si EN CURSO ≤ 14 → máximo 16 en curso
  · envío ×1 (b-roll) sólo si EN CURSO ≤ 15 → máximo 16 en curso
  · cada ~21 videos de esta pestaña desde su última pausa → `pausa` (35-50 s, igual)
Pestañas (H29, 11-11 ~13h): p1 = a-roll (ad1 b1=Bloque 13 · ad7 · ad5) + b-roll de ad5 · p2 = b-roll de ad6 · ad3 · ad7.
  Comparten ad7, así que la cuenta va por pieza Y clase (mio()).
  · 11-11 ~04:0x, tras el aviso de 03:30: Leandro «retoma con dos pestañas pero ritmo x1.0, no el x1.5».
"""
import csv, json, re, subprocess, sys, time
from datetime import datetime
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

T = "H29"   # 11-11 ~13h: copia de cupos_flow_h29.py para H29 (tanda vieja sin -LEAN)
BITACORA = Path.home() / "Downloads" / T / "_flow" / "bitacora.csv"
AQUI = Path(__file__).resolve().parent
CERRADOS = AQUI / "_cupos_cerrados_h29.json"
PAUSAS = AQUI / "_cupos_pausas_h29.json"
EDIC = Path.home() / "Downloads" / "EdicionClaude"
PESTANAS = {"p1": ["ad1", "ad7", "ad5"], "p2": ["ad6", "ad3", "ad7"]}   # H29
def mio(quien, pieza, w):
    """H29: p1 = todo el a-roll (×2) + el b-roll de ad5 · p2 = el b-roll de ad6, ad3 y ad7."""
    return (w == 2 or pieza == "ad5") if quien == "p1" else (w == 1 and pieza != "ad5")
DESDE = "2026-11-11T12:50"     # las pausas de antes de la regla por pestaña no cuentan


def _json(p, d):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return d


def filas():
    with open(BITACORA, encoding="utf-8", newline="") as f:
        return [r for r in csv.reader(f) if len(r) >= 4]


def clave_video(bloque):
    """('b3', 2) para a-roll · ('B5', 1) para b-roll · None si no es video."""
    if re.fullmatch(r"b\d+", bloque):
        return bloque, 2
    m = re.fullmatch(r"(B\d+)-video", bloque)
    return (m.group(1), 1) if m else None


def estado(quien):
    mias = PESTANAS[quien]
    hoy = datetime.now().strftime("%Y-%m-%d")
    F = [r for r in filas() if r[0].startswith(hoy)]
    cerr = {tuple(x) for x in _json(CERRADOS, [])}
    listos = {(r[2], r[3].replace("-video", "")) for r in F if r[1] == "LISTO"}  # 11-11: LISTO con o sin «-video»
    pegados = {}
    for r in F:
        if r[1] == "PEGAR" and r[2] in mias:
            cv = clave_video(r[3])
            if cv and mio(quien, r[2], cv[1]):
                pegados[(r[2], cv[0])] = cv[1]
    en_curso = {k: w for k, w in pegados.items() if k not in listos and k not in cerr}
    ult_pausa = _json(PAUSAS, {}).get(quien, DESDE)
    desde_pausa = 0
    vistos = set()
    for r in F:
        if r[1] == "PEGAR" and r[2] in mias and r[0] > ult_pausa:
            cv = clave_video(r[3])
            if cv and mio(quien, r[2], cv[1]) and (r[2], cv[0]) not in vistos:
                vistos.add((r[2], cv[0]))
                desde_pausa += cv[1]
    hace25 = datetime.fromtimestamp(time.time() - 25 * 60).strftime("%Y-%m-%dT%H:%M:%S")
    ult25 = {(r[2], clave_video(r[3])[0]) for r in F
             if r[1] == "PEGAR" and r[2] in mias and r[0][:19] >= hace25 and clave_video(r[3])
             and mio(quien, r[2], clave_video(r[3])[1])}
    return en_curso, desde_pausa, len(ult25)


def ver(quien):
    en_curso, desde_pausa, ult25 = estado(quien)
    n = sum(en_curso.values())
    lista = " · ".join(f"{p} {b}{'(×2)' if w == 2 else ''}" for (p, b), w in sorted(en_curso.items())) or "ninguno"
    print(f"{quien} · EN CURSO {n} video(s): {lista}")
    print(f"  ×2 a-roll: {'SÍ' if n <= 14 else 'NO (esperá a que terminen; mientras, imágenes)'}"
          f"  ·  ×1 b-roll: {'SÍ' if n <= 15 else 'NO (esperá a que terminen; mientras, imágenes)'}")
    print(f"  ritmo: {ult25} videos enviados por {quien} en los últimos 25 min (objetivo de Leandro: ~63 por pestaña)")
    if desde_pausa >= 21:
        print(f"  ⏸ llevás {desde_pausa} videos desde tu última pausa → ANTES de mandar otro: cupos_flow_h29.py pausa {quien}")
    else:
        print(f"  videos desde tu última pausa: {desde_pausa} (pausa a los ~21)")
    print("  (si en pantalla ves terminado alguno de esta lista: LISTO primero y volvé a correr esto)")
    return 0


def pausa(quien):
    r = subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "flow" / "bitacora_flow.py"), T, "esperar", "35", "50"],
                       cwd=str(EDIC))
    d = _json(PAUSAS, {})
    d[quien] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]
    PAUSAS.write_text(json.dumps(d), encoding="utf-8")
    print(f"pausa de {quien} anotada; la cuenta de videos de {quien} vuelve a 0")
    return r.returncode


def cerrar(quien, pieza, bloque, motivo):
    if pieza not in PESTANAS[quien]:
        sys.exit(f"✗ {pieza} no es de {quien}")
    b = bloque.replace("-video", "")
    d = _json(CERRADOS, [])
    d.append([pieza, b])
    CERRADOS.write_text(json.dumps(d), encoding="utf-8")
    subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "flow" / "bitacora_flow.py"), T, "NOTA",
                    f"{quien} cupo cerrado {pieza} {b}: {motivo}"], cwd=str(EDIC))
    print(f"{pieza} {b} fuera de la cuenta de {quien}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[1] in PESTANAS:
        if a[0] == "ver":
            sys.exit(ver(a[1]))
        if a[0] == "pausa":
            sys.exit(pausa(a[1]))
        if a[0] == "cerrar" and len(a) == 5:
            sys.exit(cerrar(a[1], a[2], a[3], a[4]))
    sys.exit(__doc__)
