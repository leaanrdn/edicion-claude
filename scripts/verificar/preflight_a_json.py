#!/usr/bin/env python
"""preflight_a_json.py — pasa lo que el sistema YA dejo en disco de una referencia al esquema de
analisis/verdad-referencias/README.md, para medirlo con sistema_vs_auditoria.py.

Uso:
  python scripts/verificar/preflight_a_json.py <_referencias_dir> <jjN> --out <sistema.json>
    ej.: ... Downloads/R68/_referencias jj3 --out analisis/verdad-referencias/_base-02-10/R68-jj3.json

Lee: <_referencias_dir>/_preflight/<jjN>.planos.txt (planos), <_referencias_dir>/<jjN>.mp4 (UNA corrida de ffmpeg
con scene score 0,12 para las transiciones: racimo de >=3 cuadros marcados en 0,3 s = «luz») y
<_referencias_dir>/_musica.json. Lo que el sistema actual no mide (costura, caja, overlays, subtitulo,
estructura) queda null/ausente a proposito: asi el puntaje base muestra que NO se mide.
Convencion: composicion = split_h si el plano dice «pantalla dividida», si no full; quien = aroll si HABLA y no es
split, si no broll; medio = VIDEO/IMAGEN -> video/foto (el «¿?» no cambia el valor); bn si dice «blanco y negro».
"""
import json
import os
import re
import subprocess
import sys

PLANO = re.compile(r"^\s*(\d+)\.\s+([\d.]+)-\s*([\d.]+)\s+(HABLA|mudo)\s+(VIDEO|IMAGEN)(¿\?)?\s+(.*)$")


def tipo_de(resto, habla):
    r = resto.lower()
    if "selfie espejo" in r:
        return "selfie_espejo"
    if r.startswith("selfie"):
        return "selfie"
    if r.startswith("pov"):
        return "pov"
    if r.startswith("3d"):
        return "3d"
    if r.startswith("2d"):
        return "2d"
    if r.startswith("producto") or r.startswith("product"):
        return "producto"
    if r.startswith("filmado por otro"):
        return "habla_a_camara" if habla else "persona_muda"
    return "otro"


def parsea_planos(path):
    bloques, cur = [], None
    for ln in open(path, encoding="utf8"):
        ln = ln.rstrip("\n")
        m = PLANO.match(ln)
        if m:
            cur = {"m": m, "txt": ln}
            bloques.append(cur)
        elif cur is not None and ln.startswith("  "):
            cur["txt"] += " " + ln.strip()
        else:
            cur = None if not ln.strip() else cur
    planos = []
    for b in bloques:
        n, t0, t1, hab, med, dudoso, resto = b["m"].groups()
        txt = b["txt"].lower()
        split = "pantalla dividida" in txt
        habla = hab == "HABLA"
        planos.append({"t0": float(t0), "t1": float(t1),
                       "quien": "aroll" if (habla and not split) else "broll",
                       "composicion": "split_h" if split else "full",
                       "costura": None, "caja": None,
                       "medio": "video" if med == "VIDEO" else "foto",
                       "bn": "blanco y negro" in txt,
                       "tipo_imagen": tipo_de(resto, habla),
                       "desc": resto[:90]})
    for a, b in zip(planos, planos[1:]):  # contiguos: el limite es el t0 del siguiente
        a["t1"] = b["t0"]
    return planos


def scene_times(mp4):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-vf",
           "scale=-2:480,select='gt(scene,0.12)',metadata=print:file=-", "-an", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf8", errors="replace")
    return sorted(float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stdout))


def racimos(ts, ventana=0.3, minimo=3):
    out, i = [], 0
    while i < len(ts):
        j = i
        while j + 1 < len(ts) and ts[j + 1] - ts[i] <= ventana:
            j += 1
        if j - i + 1 >= minimo:
            out.append({"t": round((ts[i] + ts[j]) / 2, 2), "tipo": "luz"})
            i = j + 1
        else:
            i += 1
    return out


def main(argv):
    pos = [a for a in argv if not a.startswith("--")]
    out = argv[argv.index("--out") + 1]
    pos = [a for a in pos if a != out]
    refdir, jj = pos[0], pos[1]
    tanda = os.path.basename(os.path.dirname(os.path.abspath(refdir)))
    planos = parsea_planos(os.path.join(refdir, "_preflight", f"{jj}.planos.txt"))
    mus = json.load(open(os.path.join(refdir, "_musica.json"), encoding="utf8"))["referencias"].get(jj, {})
    sis = {"ref": f"{tanda}-{jj}", "dur_s": planos[-1]["t1"] if planos else None, "auditado_hasta_s": None,
           "planos": planos,
           "transiciones": racimos(scene_times(os.path.join(refdir, f"{jj}.mp4"))),
           "cortes_falsos_scene": [], "overlays": None, "subtitulo": None,
           "musica": mus.get("musica"), "estructura": None, "no_determinado": []}
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf8") as f:
        json.dump(sis, f, ensure_ascii=False, indent=1)
    print(f"{jj}: {len(planos)} planos, {len(sis['transiciones'])} transiciones -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
