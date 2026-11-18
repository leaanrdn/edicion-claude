# -*- coding: utf-8 -*-
"""test_liberar_intermedios.py — `liberar_disco.py --intermedios` (28-10, #73): qué borra y qué NUNCA. Downloads falso en tempdir
(LIBERAR_DL + BRF_RAIZ): no toca ninguna tanda real. Incluye un JUNCTION (24-10) que apunta afuera de la tanda."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DLF = Path(tempfile.mkdtemp(prefix="test_inter_"))
os.environ["LIBERAR_DL"] = str(DLF)
os.environ["BRF_RAIZ"] = str(DLF)
sys.path.insert(0, str(EDIC / "scripts" / "sistema"))
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "banco"))
import liberar_disco as LD  # noqa: E402

fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def f(rel, txt="x" * 2000):
    p = DLF / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")
    return p


T = "FOUNDER/FOUNDER-H99-PRUEBA"
E = f"{T}/ad1/edit"
borrables = [f"{E}/av_nosubs_zoom.mp4", f"{E}/av_nosubs_cards_largo.mp4", f"{E}/final_txt_1.mp4", f"{E}/final_txt_2.mp4",
             f"{E}/_old/pre-fv4/av_nosubs.mp4", f"{E}/_old/pre-verdes/av_nosubs_ORIGINAL.mp4"]
quedan = [f"{T}/_stock/q/pexels_11111.mp4",          # 04-11: ni adoptado ni usado, pero es un CLIP B-ROLL («también guarda…»)
f"{E}/av_nosubs.mp4", f"{E}/av_nosubs_prebroll.mp4", f"{E}/av_nosubs_sin_zoom.mp4", f"{E}/av_nosubs_precards.mp4",
          f"{E}/_compose/av_nosubs_ORIGINAL.mp4", f"{E}/final_txt.mp4", f"{E}/final.mp4",
          f"{E}/_old/pre-quitar-0101/av_nosubs_sin_zoom.mp4", f"{E}/_old/v1/final.mp4",
          f"{T}/_stock/q/pexels_22222.mp4",          # usado por la pieza (split.json)
          f"{T}/_stock/q/pexels_33333.mp4",          # adoptado al banco
          f"{T}/_stock/q/pexels_55555.mp4",          # citado sin extensión en el ledger de la tanda
          "FINAL CLAUDE/FOUNDER-H99-PRUEBA-ad1.mp4"]
for r in borrables + quedan:
    f(r)
f(f"{T}/_stock/q/pexels_11111.json", '{"fuente": "pexels", "id": "11111"}')
f(f"{E}/_old/pre-verdes/job.1027.json", "{}")
f(f"{E}/split.json", json.dumps({"planos": [{"clip": str(DLF / T / "_stock/q/pexels_22222.mp4")}]}))
f(f"{T}/_BROLL-USADOS.md", "| ad1 | cuerpo | _stock/q/pexels_55555 |\n")
f("BANCO CLIPS MENTRA LABS/stock/capsulas.json", '{"fuente": "pexels", "id": "33333", "adoptado": "2026-10-27"}')
# junction dentro de la tanda → carpeta de AFUERA (no se entra nunca)
ext = f("EXTERNO/_stock/z/pexels_44444.mp4").parent
jx = DLF / T / "_stock" / "jx"
r = subprocess.run(["cmd", "/c", "mklink", "/J", str(jx), str(ext)], capture_output=True, creationflags=0x08000000)
chk("junction de prueba creado", r.returncode == 0 and jx.exists())

tanda = DLF / T
b, pr = LD.intermedios_de(tanda)
lista = sorted(str(Path(p).relative_to(DLF)).replace("\\", "/") for v in b.values() for p, _ in v)
chk("SECO: borraría EXACTAMENTE los intermedios", lista == sorted(borrables))
chk("categorías: av_nosubs 2 · final_txt_N 2 · _old 2 · _stock 0 (04-11: el clip de stock es b-roll y se guarda)",
    [len(b[k]) for k in LD.CATS_INTER] == [2, 2, 2, 0])
mot = {Path(p).name + "@" + Path(p).parent.name: w for p, _, w in pr}
chk("stock ni adoptado ni usado: protegido como CLIP B-ROLL", "CLIP B-ROLL" in (mot.get("pexels_11111.mp4@q") or ""))
chk("stock usado en split.json: protegido", any("pexels_22222" in k for k in mot))
chk("stock adoptado al banco: protegido", "pexels_33333.mp4@q" in mot)
chk("stock citado sin extensión en el ledger: protegido", "pexels_55555.mp4@q" in mot)
rc = LD.intermedios(["--intermedios", str(tanda)])
chk("SECO no borra nada", rc == 0 and all((DLF / x).exists() for x in borrables))
try:
    LD.intermedios(["--intermedios", "--aplicar"])
    chk("--aplicar sin <T> no corre", False)
except SystemExit as e:
    chk("--aplicar sin <T> no corre (pide la tanda)", "pide la tanda" in str(e) and all((DLF / x).exists() for x in borrables))
rc = LD.intermedios(["--intermedios", str(tanda), "--aplicar"])
chk("--aplicar rc 0 (huella de broll_reuso_founder igual)", rc == 0)
chk("--aplicar borró los intermedios", not any((DLF / x).exists() for x in borrables))
chk("--aplicar dejó bases del motor, entregado, FINAL CLAUDE y protegidos", all((DLF / x).exists() for x in quedan))
chk("los .json (lista de ids) y _old/ quedan", (DLF / T / "_stock/q/pexels_11111.json").exists()
    and (DLF / E / "_old/pre-verdes/job.1027.json").exists() and (DLF / E / "_old/pre-fv4").is_dir())
chk("el junction NO se siguió: lo de afuera sigue entero", (ext / "pexels_44444.mp4").exists())
os.rmdir(jx)   # saca SÓLO el junction (nunca rmtree sobre él)
sys.exit(1 if fallas else 0)
