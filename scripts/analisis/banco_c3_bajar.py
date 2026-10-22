# -*- coding: utf-8 -*-
"""BANCO C3 - baja / borra modelos de la caché HF CUIDANDO EL DISCO (C: casi lleno y otros agentes escriben GB en el temporal).

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c3_bajar.py bajar <repo> <archivo>... [--piso 5] [--espera 1800]
    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c3_bajar.py borrar <repo>

bajar  : espera (poll cada 15 s, hasta --espera s) a que libres >= tamaño de los archivos + piso (GB, default 5); baja con huggingface_hub a la caché
         estándar y ANOTA el repo en _banco/C3/_descargas.json.
borrar : borra models--<repo> de la caché SÓLO si el repo está en _descargas.json (lo bajamos nosotros); nunca toca lo que ya estaba.
"""
import json
import os
import shutil
import sys
import time
import urllib.request
from pathlib import Path

try:
    import truststore
    truststore.inject_into_ssl()      # sin esto hf_hub_download falla («client has been closed» / CERTIFICATE_VERIFY_FAILED en esta máquina)
except ImportError:
    pass

RAIZ = Path(__file__).resolve().parents[2]
MANIFIESTO = RAIZ / "analisis" / "verdad-referencias" / "_banco" / "C3" / "_descargas.json"
HF = Path(os.path.expanduser("~/.cache/huggingface/hub"))


def libre_gb():
    return shutil.disk_usage("C:/").free / 2**30


def tamanos(repo, archivos):
    d = json.loads(urllib.request.urlopen(f"https://huggingface.co/api/models/{repo}?blobs=true", timeout=60).read())
    tam = {s["rfilename"]: s.get("size") or 0 for s in d["siblings"]}
    faltan = [a for a in archivos if a not in tam]
    if faltan:
        raise SystemExit(f"no existen en {repo}: {faltan}")
    return {a: tam[a] for a in archivos}


def leer():
    return json.loads(MANIFIESTO.read_text(encoding="utf8")) if MANIFIESTO.exists() else {}


def bajar(repo, archivos, piso, espera):
    from huggingface_hub import hf_hub_download
    tam = tamanos(repo, archivos)
    need = sum(tam.values()) / 2**30
    t0 = time.time()
    while libre_gb() < need + piso:
        if time.time() - t0 > espera:
            raise SystemExit(f"DISCO: libres {libre_gb():.1f} GB < {need:.1f} GB + piso {piso} GB tras {espera} s; no se baja")
        time.sleep(15)
    m = leer()
    m[repo] = {"archivos": archivos, "gb": round(need, 2), "t": time.strftime("%Y-%m-%d %H:%M")}
    MANIFIESTO.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf8")
    rutas = []
    for a in archivos:
        if libre_gb() < 2.0:        # red: si otro agente se comió el disco a mitad de bajada, parar antes del archivo siguiente
            raise SystemExit(f"DISCO: libres {libre_gb():.1f} GB < 2 GB, se corta la descarga")
        rutas.append(hf_hub_download(repo, a))
    print(json.dumps({"repo": repo, "gb": round(need, 2), "libres_gb": round(libre_gb(), 1), "rutas": rutas}, ensure_ascii=False))


def borrar(repo):
    m = leer()
    if repo not in m:
        raise SystemExit(f"{repo} NO está en _descargas.json: no lo bajamos nosotros, no se borra")
    d = HF / ("models--" + repo.replace("/", "--"))
    gb = sum(f.stat().st_size for f in d.rglob("*") if f.is_file()) / 2**30 if d.exists() else 0
    shutil.rmtree(d, ignore_errors=True)
    m[repo]["borrado"] = time.strftime("%Y-%m-%d %H:%M")
    MANIFIESTO.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"borrado {d.name} ({gb:.1f} GB); libres {libre_gb():.1f} GB")


def main(argv):
    def arg(n, d):
        return float(argv[argv.index(n) + 1]) if n in argv else d
    pos = [a for i, a in enumerate(argv) if not a.startswith("--") and not (i and argv[i - 1] in ("--piso", "--espera"))]
    if pos[0] == "bajar":
        bajar(pos[1], pos[2:], arg("--piso", 5), arg("--espera", 1800))
    elif pos[0] == "borrar":
        borrar(pos[1])
    else:
        raise SystemExit(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
