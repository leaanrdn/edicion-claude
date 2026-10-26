"""al_banco.py — suma clips NUEVOS de Leandro al banco y los indexa (13-10, H31/H32 MADRE).

uso: python scripts/banco/al_banco.py <lista.tsv>
     cada renglón: <nombre sin .mp4><TAB><carpeta del banco>   (p. ej. «Woman_x_2026...	alivio/ugc»)
El clip se busca en Downloads/<nombre>.mp4 y se COPIA (con su nombre original, así `broll_reuso_founder` lo reconoce)
a «BANCO CLIPS MENTRA LABS/<carpeta>/». Después: `indexar_local.py --clips` (2 procesos) → `--consolidar` →
`indexar_gemma_local.py --solo` (descripción). Imprime la línea de Gemma de cada clip.
Con `--prompts <doc.md>` y un 3.er campo `NN` (n.º del clip en el doc «**NN · título**» + «Nanobanana:» + «Veo:»), anota
el PROMPT DE ORIGEN en `_PROMPT_ORIGEN.json` (confianza alta: Leandro genera exactamente lo pedido). `--solo-origen`: sólo eso.
⚠ Gemma local a veces describe mal (13-10: café/abrazo/durmiendo «sin persona»; Leandro: «son exactamente lo que pediste»):
con prompt de origen, MANDA EL PROMPT.
"""
import json
import re
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from interprete import asegurar  # noqa: E402  (26-10: indexar_local necesita numpy; el Python del PATH no lo tiene)
asegurar("numpy")

DL = Path.home() / "Downloads"
B =DL / "BANCO CLIPS MENTRA LABS"
EC = Path(__file__).resolve().parents[2]
PY = sys.executable


def prompts_del_doc(md):
    """{'NN': {titulo, prompt_imagen, prompt_video}} de un doc «**NN · título**» / «Nanobanana:» / «Veo:»."""
    out, cur, campo = {}, None, None
    for ln in Path(md).read_text(encoding="utf8").splitlines():
        m = re.match(r"\*\*(\d+) · (.+?)\*\*", ln)
        if m:
            cur = out.setdefault(m.group(1).zfill(2), {"titulo": m.group(2), "prompt_imagen": "", "prompt_video": ""})
            campo = None
        elif cur and ln.strip().rstrip(":") == "Nanobanana":
            campo = "prompt_imagen"
        elif cur and ln.strip().rstrip(":") == "Veo":
            campo = "prompt_video"
        elif cur and campo and ln.strip() and not cur[campo]:
            cur[campo] = ln.strip()
            campo = None
    return out


def anotar_origen(pares, md):
    pr = prompts_del_doc(md)
    f = B / "_PROMPT_ORIGEN.json"
    d = json.loads(f.read_text(encoding="utf8")) if f.exists() else {}
    for clave, nn in pares:
        p = pr.get(nn.zfill(2))
        if not p:
            print(f"⚠ {nn}: no está en {md}")
            continue
        d[clave] = {"tanda": Path(md).stem, "pieza": "", "plano": nn.zfill(2), "plano_titulo": p["titulo"],
                    "prompt_imagen": p["prompt_imagen"], "prompt_video": p["prompt_video"], "ref_tramo": "",
                    "confianza": "alta", "como": "Leandro generó exactamente el prompt (al_banco.py)",
                    "fuente": str(md), "src": clave}
        print(f"origen {nn.zfill(2)} → {clave}")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    md =args[args.index("--prompts") + 1] if "--prompts" in args else None
    solo_origen = "--solo-origen" in args
    lista = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] != "--prompts")][0]
    claves, pares = [], []
    for ln in Path(lista).read_text(encoding="utf8").splitlines():
        if not ln.strip():
            continue
        campos = [x.strip() for x in ln.split("\t")]
        nom, car = campos[0].removesuffix(".mp4"), campos[1]
        dst = B / car / f"{nom}.mp4"
        if not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(DL / f"{nom}.mp4", dst)
        claves.append(f"{car}/{nom}.mp4")
        if len(campos) > 2 and campos[2]:
            pares.append((claves[-1], campos[2]))
    if md and pares:
        anotar_origen(pares, md)
    if solo_origen:
        return
    env = dict(os.environ, HF_HUB_OFFLINE="1", PYTHONUTF8="1")
    subprocess.run([PY, "scripts/banco/indexar_local.py", "--procesos", "2", "--clips", *claves], cwd=EC, env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    r = subprocess.run([PY, "scripts/banco/indexar_local.py", "--consolidar"], cwd=EC, env=env,
                       capture_output=True, text=True)
    print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:])
    r = subprocess.run([PY, "scripts/banco/indexar_gemma_local.py", "--solo", ",".join(claves)], cwd=EC, env=env,
                       capture_output=True, text=True)
    for l in r.stdout.splitlines():
        if l.startswith("[") or l.startswith("FIN"):
            print(l[:200])


if __name__ == "__main__":
    main()
