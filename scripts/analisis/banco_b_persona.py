# -*- coding: utf-8 -*-
"""BANCO B · persona por plano: orientacion (frente/diagonal/perfil), mirada a camara si/no, postura (sentado/de pie).
Sin Gemini. Fuentes: mediapipe face landmarker sobre el recorte de la cabeza (cache _boca.json: yaw/pitch),
YOLOv8n-pose (cache _f.json: orejas, nariz, caderas, rodillas, tobillos).

    .venv-voz/Scripts/python.exe scripts/analisis/banco_b_persona.py

La verdad NO registra estos campos en el JSON (esquema README: `desc` libre). Se contrasta con lo que el .md de la
auditoria DICE de forma explicita para cada plano (tabla VERDAD_MD de abajo, con la linea de donde sale). Lo que la
verdad no dice queda «sin medir». Reglas generales, umbrales unicos.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_comun import BANCO, CACHE, REFS, guardar, verdad  # noqa: E402

# (ref, indice de plano del JSON de la verdad, campo, valor)  -- origen: R68-jjN.md (texto de la auditoria)
VERDAD_MD = [
    ("R68-jj2", 1, "mirada", True), ("R68-jj2", 1, "orient", "frente"), ("R68-jj2", 1, "postura", "de_pie"),
    ("R68-jj1", 5, "mirada", False), ("R68-jj1", 5, "orient", "perfil"),
    ("R68-jj1", 4, "mirada", True), ("R68-jj1", 8, "mirada", True), ("R68-jj1", 12, "mirada", True),
    ("R68-jj1", 17, "mirada", True), ("R68-jj1", 20, "mirada", True),
    ("R68-jj3", 34, "mirada", True), ("R68-jj3", 50, "mirada", True),
    ("R68-jj3", 41, "mirada", False), ("R68-jj3", 41, "orient", "perfil"),
    ("R68-jj3", 46, "mirada", False), ("R68-jj3", 46, "orient", "perfil"),
    ("R68-jj3", 49, "mirada", False), ("R68-jj3", 49, "orient", "perfil"),
    ("R68-jj3", 51, "mirada", False), ("R68-jj3", 51, "orient", "perfil"),
    ("R68-jj3", 32, "orient", "perfil"), ("R68-jj3", 32, "postura", "de_pie"),
    ("R68-jj4", 1, "mirada", True), ("R68-jj4", 9, "mirada", True), ("R68-jj4", 10, "mirada", True),
    ("R68-jj4", 3, "mirada", False), ("R68-jj4", 3, "orient", "perfil"),
    ("R68-jj5", 5, "mirada", True), ("R68-jj5", 5, "orient", "frente"), ("R68-jj5", 5, "postura", "sentado"),
    ("R68-jj6", 0, "mirada", True), ("R68-jj6", 0, "postura", "sentado"), ("R68-jj6", 8, "mirada", True),
    ("R68-jj6", 11, "mirada", True), ("R68-jj6", 13, "mirada", True), ("R68-jj6", 15, "mirada", True),
    ("R68-jj6", 9, "mirada", False), ("R68-jj6", 9, "orient", "perfil"), ("R68-jj6", 9, "postura", "sentado"),
    ("R68-jj7", 4, "mirada", True), ("R68-jj7", 4, "postura", "de_pie"),
]

U_FRENTE = 0.10     # |yaw| (0 = de frente): mira a camara
U_PERFIL = 0.30     # |yaw| >= : perfil; entre medio = diagonal / 3/4
KP_MIN = 0.5
KP_PIERNA = 0.25    # caderas y rodillas: con confianza baja (cuerpo cortado por el borde / sentado detras de un escritorio)


def cargar(ref):
    f = json.loads((CACHE / f"{ref}_f.json").read_text(encoding="utf8"))["cuadros"]
    b = json.loads((CACHE / f"{ref}_boca.json").read_text(encoding="utf8"))["cuadros"]
    return f, b


def medir(ref, t0, t1, f, b):
    a, z = t0 + 0.12 * (t1 - t0), t1 - 0.12 * (t1 - t0)
    out = {"yaw": None, "orient": None, "mirada": None, "postura": None}
    yaws = [c["yaw"] for c in b if a <= c["t"] < z and c.get("ok") and "yaw" in c]
    if len(yaws) >= 3:
        y = float(np.median(yaws))
        out["yaw"] = round(y, 3)
        out["orient"] = "frente" if abs(y) < U_FRENTE else ("perfil" if abs(y) >= U_PERFIL else "diagonal")
        out["mirada"] = abs(y) < U_FRENTE and abs(float(np.median([c["pitch"] for c in b if a <= c["t"] < z and c.get("ok")]) )) < 0.2
    else:
        # sin cara de mediapipe: orejas de YOLO (una sola oreja visible + nariz = perfil; dos = frente/diagonal)
        v = []
        for c in f:
            if a <= c["t"] < z and c["yolo"]:
                k = np.array(c["yolo"][0]["kp"])
                v.append((k[3, 2] > KP_MIN) + (k[4, 2] > KP_MIN) + 10 * (k[0, 2] > KP_MIN))
        if v:
            m = float(np.median(v))
            if m == 11:
                out["orient"], out["mirada"] = "perfil", False
            elif m == 12:
                out["orient"] = "frente"
    # postura: caderas + rodillas (+tobillos) visibles y dentro del cuadro
    ps = []
    for c in f:
        if a <= c["t"] < z and c["yolo"]:
            k = np.array(c["yolo"][0]["kp"])
            if k[[5, 6], 2].min() > KP_MIN and k[[11, 12], 2].min() > KP_PIERNA and k[[13, 14], 2].min() > KP_PIERNA:
                torso = abs(k[[11, 12], 1].mean() - k[[5, 6], 1].mean())
                muslo = k[[13, 14], 1].mean() - k[[11, 12], 1].mean()
                if torso > 0.03:
                    ps.append("sentado" if muslo < 0.55 * torso else "de_pie")
    if len(ps) >= 2:
        out["postura"] = max(set(ps), key=ps.count)
    return out


def medir_yolo(ref, t0, t1, f, b):
    """Candidato B: SOLO YOLOv8n-pose (sin cara de mediapipe). Ojos/nariz/orejas por cuadro: un ojo visible = perfil; dos ojos
    y la nariz entre ellos (desvio < 0,25 de la distancia entre ojos) = frente a camara; el resto = diagonal."""
    a, z = t0 + 0.12 * (t1 - t0), t1 - 0.12 * (t1 - t0)
    out = {"yaw": None, "orient": None, "mirada": None, "postura": None}
    v = []
    for c in f:
        if a <= c["t"] < z and c["yolo"]:
            k = np.array(c["yolo"][0]["kp"])
            if k[0, 2] < KP_MIN:
                continue
            ojos = [i for i in (1, 2) if k[i, 2] > KP_MIN]
            if len(ojos) == 2:
                d = abs(k[1, 0] - k[2, 0]) or 1e-6
                v.append(abs(k[0, 0] - (k[1, 0] + k[2, 0]) / 2) / d)
            elif len(ojos) == 1:
                v.append(9.0)
    if len(v) >= 2:
        m = float(np.median(v))
        out["yaw"] = round(m, 3)
        out["orient"] = "perfil" if m >= 9 else ("frente" if m < 0.25 else "diagonal")
        out["mirada"] = m < 0.25
    return out


def main():
    cache, res = {}, {}
    modo = "yolo" if "--yolo" in sys.argv else "mp"
    for ref, k, campo, val in VERDAD_MD:
        if ref not in cache:
            cache[ref] = cargar(ref)
        p = verdad(ref)["planos"][k]
        m = (medir_yolo if modo == "yolo" else medir)(ref, p["t0"], p["t1"], *cache[ref])
        pred = m[campo]
        r = res.setdefault(campo, {"n": 0, "medido": 0, "ok": 0, "fallos": []})
        r["n"] += 1
        if pred is None:
            continue
        r["medido"] += 1
        # frente/diagonal no se distinguen en la verdad (dice «frente»): diagonal cuenta como frente solo para `orient`
        okk = (pred == val) or (campo == "orient" and val == "frente" and pred == "diagonal")
        r["ok"] += bool(okk)
        if not okk:
            r["fallos"].append(f"{ref} k{k} {p['t0']:.1f}-{p['t1']:.1f} verdad={val} sis={pred} yaw={m['yaw']}")
    for c, r in res.items():
        print(f"{c}: n={r['n']} medido={r['medido']} acierto={r['ok']}/{r['medido']}")
        for f_ in r["fallos"]:
            print("   x", f_)
    guardar(BANCO / ("persona_yolo.json" if modo == "yolo" else "persona.json"), res)


if __name__ == "__main__":
    main()
