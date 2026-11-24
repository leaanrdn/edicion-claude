# -*- coding: utf-8 -*-
"""Prueba de gemma_elige.py sobre capturas REALES de H79 (24-11 08:51-09:42) contra lo que eligió el coordinador.

    python scripts/flow/_pruebas/prueba_gemma_elige.py [--sin-gemma] [--recortes DIR] [--solo c2B6,c2B14]

VERDAD: las 7 que dictó el coordinador (brief 24-11) + las demás reconstruidas del 1.er cuadro del video bajado
(en «Fotogramas» el video ARRANCA en la imagen elegida): la candidata más parecida (gris 24×42, error medio) a ese
cuadro. La reconstrucción se valida contra las 7 dictadas antes de usarla.
Sin GPU (`--sin-gemma`): sólo rótulos (OCR), recortes y verdad. Con Gemma: % de coincidencia y segundos por ítem.
"""
import argparse
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import gemma_elige as GE   # noqa: E402

CAPS = Path.home() / "Downloads" / "COLA-FLOW" / "_capturas"
VIDEOS = Path.home() / "Downloads" / "H79-LEAN" / "_flow" / "bajadas-2411" / "broll"
TANDA = "H79"
DICTADAS = {"c1B11": 3, "c2B1": 2, "c2B2": 1, "c2B3": 2, "c2B6": 2, "c2B14": 2, "c2B19": 1}
DESDE, HASTA = "085100", "094300"


def capturas_rotuladas():
    out = {}
    for f in sorted(CAPS.glob("flow-*.jpg")):
        hhmmss = f.stem.split("-")[1]
        if not (DESDE <= hhmmss <= HASTA):
            continue
        etqs = {k[0] for k in GE.rotulos(f)}
        for e in etqs:
            out[e] = f   # la última captura de cada ítem
    return out


def primer_cuadro(video):
    d = Path(tempfile.mkdtemp(prefix="ge_"))
    p = d / "f0.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-frames:v", "1", str(p)], check=True,
                   **GE.kwargs_sin_ventana())
    return p


def mas_parecida(ims, cuadro):
    import numpy as np
    from PIL import Image

    def v(im):
        return np.asarray(im.convert("L").resize((24, 42), Image.BILINEAR), dtype=float)
    ref = v(Image.open(cuadro))
    err = [float(np.abs(v(im) - ref).mean()) for im in ims]
    orden = sorted(range(len(err)), key=lambda i: err[i])
    claro = err[orden[0]] < 30 and err[orden[1]] >= 1.5 * err[orden[0]]   # c2B13 (59/49/75): el video no arranca en ninguna
    return (orden[0] + 1 if claro else None), [round(e, 1) for e in err]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sin-gemma", action="store_true")
    ap.add_argument("--recortes")
    ap.add_argument("--solo")
    a = ap.parse_args()
    caps = capturas_rotuladas()
    solo = set(a.solo.split(",")) if a.solo else None
    casos, fallos_ok = [], 0
    for etq, cap in sorted(caps.items(), key=lambda kv: kv[1].name):
        if solo and etq not in solo:
            continue
        pieza, b = etq.split("b") if "b" in etq else (None, None)
        item_id = f"{pieza}-broll-B{b}"
        try:
            item = GE.item_de_cola(TANDA, item_id)
        except KeyError:
            continue
        try:
            ims = GE.candidatas(cap, etq, 3)
        except ValueError as e:
            print(f"!! {etq}: {e}")
            fallos_ok += 1
            continue
        if a.recortes:
            Path(a.recortes).mkdir(parents=True, exist_ok=True)
            for i, im in enumerate(ims, 1):
                im.save(Path(a.recortes) / f"{etq}-{i}.jpg", quality=90)
        vid = VIDEOS / f"{item['carpeta']}-B{b}.mp4"
        rec, err = (mas_parecida(ims, primer_cuadro(vid)) if vid.exists() else (None, None))
        dict_key = f"{pieza}B{b}"
        dic = DICTADAS.get(dict_key)
        casos.append({"etq": dict_key, "item": item_id, "cap": cap.name, "ims": ims, "item_d": item,
                      "dictada": dic, "video": rec, "err": err})
    # 1) la reconstrucción por video, contra las dictadas
    val = [(c["etq"], c["dictada"], c["video"], c["err"]) for c in casos if c["dictada"] and c["video"]]
    ok_val = sum(1 for _e, d, v, _r in val if d == v)
    print(f"verdad por video vs dictadas: {ok_val}/{len(val)} · {val}")
    for c in casos:
        c["verdad"] = c["dictada"] or c["video"]
    print(f"recortes: {len(casos)} ítems con 3 candidatas · {fallos_ok} sin rótulos completos")
    if a.sin_gemma:
        for c in casos:
            print(f"  {c['etq']:7} {c['cap']}  verdad={c['verdad']} (dictada={c['dictada']}, video={c['video']} err={c['err']})")
        return 0 if fallos_ok == 0 else 1
    juez = GE.Juez()
    try:
        juez.abrir()
        aciertos = dudas = errores = 0
        tiempos = []
        for c in casos:
            t0 = time.time()
            votos, motivos = juez.juzgar(c["ims"], c["item_d"])
            eleg, _v, mot = GE.decidir(votos)
            seg = time.time() - t0
            tiempos.append(seg)
            v = c["verdad"]
            marca = "s/v" if v is None else "DUDA" if eleg is None else ("OK" if eleg == v else "MAL")
            aciertos += marca == "OK"
            dudas += marca == "DUDA"
            errores += marca == "MAL"
            mayoria = max(set(x for x in votos if x) or {None}, key=lambda x: votos.count(x))
            c["mayoria"] = mayoria
            print(f"{marca:4} {c['etq']:7} gemma={eleg} verdad={v} votos={votos} {seg:4.1f}s · {mot[:90]}")
            print("        " + json.dumps(motivos, ensure_ascii=False))
        n = sum(1 for c in casos if c["verdad"])
        may = sum(1 for c in casos if c["verdad"] and c.get("mayoria") == c["verdad"])
        azar = max(sum(1 for c in casos if c["verdad"] == k) for k in (1, 2, 3))
        print(f"\nRESULTADO: {aciertos}/{n} iguales al coordinador · {dudas} DUDA · {errores} distintas "
              f"(+{len(casos) - n} sin verdad) · {sum(tiempos) / max(1, len(tiempos)):.1f} s/ítem (sin la carga)\n"
              f"  referencia: por mayoría de votos (sin DUDA) {may}/{n} · al azar {n / 3:.1f}/{n} · "
              f"«siempre la misma» (la mejor) {azar}/{n}")
    finally:
        juez.cerrar()
    return 0


if __name__ == "__main__":
    sys.exit(main())
