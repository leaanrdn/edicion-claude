# -*- coding: utf-8 -*-
"""Publicar al banco = COPIAR + ASENTAR + INDEXAR (memoria `publicar-al-banco-son-tres-pasos`).

    python scripts/banco/publicar.py <TANDA>        # lee Downloads/<TANDA>/_publicar_banco.json
    python scripts/banco/publicar.py <TANDA> -n     # sólo muestra qué haría

El JSON trae:
  "copiar": {"<src relativo a la tanda>": "<carpeta/nombre en el banco>"}   (no pisa si ya existe)
  "ledger": {"<clave del video>": "<storyboard.json o job.json relativo a la tanda>"}
  "_alias": {"<src>": "<ruta en el banco>"}  — clips de la pieza que son copias de uno del banco
El ledger asienta, por pieza, TODOS los clips que su storyboard/job usa (los src copiados, con su
nombre nuevo en el banco; los del banco, con su ruta). Después indexa lo copiado con Gemini.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BANCO = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
LEDGER = Path.home() / "Downloads" / "EdicionClaude" / "MENTRALABS B-ROLL" / "_LEDGER.json"


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def main():
    a = sys.argv[1:]
    seco = "-n" in a
    tanda = [x for x in a if x != "-n"][0]
    raiz = _dlx(tanda, True)
    cfg = json.loads((raiz / "_publicar_banco.json").read_text(encoding="utf-8"))
    mapa = {**cfg.get("copiar", {}), **cfg.get("_alias", {})}
    nuevos = []
    for src, dst in cfg.get("copiar", {}).items():
        s, d = raiz / src, BANCO / dst
        if d.exists():
            print(f"= ya está  {dst}")
            continue
        print(f"+ copia    {src} → {dst}")
        if not seco:
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
            nuevos.append(dst)
    led = json.loads(LEDGER.read_text(encoding="utf-8"))
    for clave, docs in cfg.get("ledger", {}).items():
        # 04-10: una pieza puede nombrar sus b-roll en VARIOS configs (job + split + compose): lista o uno solo
        docs = docs if isinstance(docs, list) else [docs]
        txt = "\n".join((raiz / d).read_text(encoding="utf-8") for d in docs if (raiz / d).exists())
        doc = " ".join(docs)
        usados = []
        for m in re.findall(r'"clip":\s*"([^"]+\.mp4)"', txt) + re.findall(r'"([^"]+\.mp4)"', txt):
            p = m.replace("\\", "/")
            rel = next((v for k, v in mapa.items() if p.endswith(k.split("/", 1)[1]) and k.split("/")[0] in doc), None)
            if rel is None and "BANCO CLIPS MENTRA LABS/" in p:
                rel = p.split("BANCO CLIPS MENTRA LABS/", 1)[1]
            if rel and rel not in usados:
                usados.append(rel)
        print(f"~ ledger   {clave}: {len(usados)} clips")
        if not seco:
            led.setdefault("videos", {})[clave] = {"reno": tanda.lower(), "clips": usados}
    if not seco:
        LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")
        if nuevos:
            # 04-10 (Leandro: «usa gemma, obviamente no en cada cuadro. haz seguimiento de tokens»): índice con
            # Gemma sobre 4 cuadros chicos por clip (~2.400 tokens/clip medidos), con TOPE de tokens por corrida.
            tope = str(max(50_000, 3_000 * len(nuevos)))
            # 10-10: el `python` por defecto (uv 3.13) no tiene truststore → el indexado moría DESPUÉS de copiar
            py = Path("C:/Program Files/Python312/python.exe")
            subprocess.run([str(py) if py.exists() else sys.executable, str(Path(__file__).with_name("indexar_gemini.py")), "--gemma",
                            "--hilos", "2", "--tope-tokens", tope, *nuevos])


if __name__ == "__main__":
    main()
