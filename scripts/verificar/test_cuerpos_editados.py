# -*- coding: utf-8 -*-
"""test_cuerpos_editados.py — Leandro 04-11: «los cuerpos JAMÁS debes eliminarlos» (el CUERPO EDITADO que se concatena a cada hook).
Ninguna herramienta de limpieza (liberar_tandas · liberar_disco --intermedios · archivar_tandas) puede mandarlo a la Papelera ni borrarlo.
El CRUDO del cuerpo sí puede irse («prefiero que elimines el crudo», 03-11). Copia en scratch (Downloads falso)."""
import os
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DLF = Path(tempfile.mkdtemp(prefix="test_cuerpo_"))
os.environ["LIBERAR_DL"] = str(DLF)
sys.path.insert(0, str(EDIC / "scripts" / "sistema"))
import liberar_tandas as L  # noqa: E402

fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def f(rel, txt="x"):
    p = DLF / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")
    return p


# los casos reales del disco (04-11)
fc_ren = f("FINAL CLAUDE/FOUNDER-CUERPO-RENOVADAS/FOUNDER-CUERPO-RENOVADAS-sinmusica.mp4")   # el que archivar mandaba a la Papelera
fc_h66 = f("FINAL CLAUDE/FOUNDER-CUERPO-H66-FR-V2/FOUNDER-CUERPO-H66-FR-ad1.mp4")
fc_sub = f("FINAL CLAUDE/FOUNDER-CUERPO-FAMILIA/ad1-v2.mp4")                                  # carpeta de cuerpo, nombre sin «cuerpo»
fc_hook = f("FINAL CLAUDE/FOUNDER-H25-ad1-completo.mp4")                                    # entregado común: NO es un cuerpo
f("FOUNDER/FOUNDER-CUERPO-RENOVADAS/_edicion.json", "{}")
pr_fin = f("FOUNDER/FOUNDER-CUERPO-RENOVADAS/ad1/edit/final.mp4")
pr_rec = f("FOUNDER/FOUNDER-CUERPO-RENOVADAS/ad1/01.mp4")
pr_old = f("FOUNDER/FOUNDER-CUERPO-RENOVADAS/ad1/edit/_old/av_nosubs.mp4")
ct_fin = f("EdicionClaude/ct_FOUNDER-CUERPO-LOTAPA_ad1/edit/final.mp4")
alejo = f("FOUNDER/ALEJO-EDIT/CUERPO-CTA-ALEJO-split_fv4.mp4")
noche = f("FOUNDER/CUERPO+CTANOCHE-SUBTITULOS/CUERPO+CTANOCHE-SUBTITULOS-1(4).mp4")
crudo = f("FOUNDER/FOUNDER-H36-EN-FAMILIA-CRUDOS/CUERPO.mp4")                               # crudo: sí puede irse
crudo2 = f("FOUNDER/FOUNDER-CUERPO-RENOVADAS-CRUDOS/F1.mp4")
broll = f("H40/CUERPO/Hand_shakes_empty_bottle_20261017184132.mp4")                          # b-roll generado, no editado
f("H40/_edicion.json", "{}")
f("H40/ad1/edit/final.mp4")

for p in (fc_ren, fc_h66, fc_sub, pr_fin, pr_rec, pr_old, ct_fin, alejo, noche):
    chk(f"cuerpo editado protegido: {p.relative_to(DLF)}", L.es_cuerpo_editado(p))
for p in (fc_hook, crudo, crudo2, broll):
    chk(f"NO es cuerpo editado: {p.relative_to(DLF)}", not L.es_cuerpo_editado(p))

P = L.protegidos()
k = str(fc_sub.resolve())                         # ningún .py/regla lo cita (fc_ren sí: la regla del 04-11 lo nombra)
chk("protegidos(): `in` responde por un cuerpo que nadie cita", k in P and not dict.__contains__(P, k))
chk("protegidos(): [] y .get dan el motivo", P[k] == L.CUERPO_MOTIVO and P.get(k) == L.CUERPO_MOTIVO)
chk("protegidos(): el cuerpo citado también está", str(fc_ren.resolve()) in P)
chk("protegidos(): lo demás sigue sin estar", str(fc_hook.resolve()) not in P and P.get(str(fc_hook.resolve())) is None)

# archivar_tandas: el loop de FINAL CLAUDE usa `k in P` → el cuerpo QUEDA
sys.path.insert(0, str(EDIC / "scripts"))
import archivar_tandas as A  # noqa: E402
os.utime(fc_ren, (0, 0))
os.utime(fc_hook, (0, 0))                        # 1970: más de 8 días
items = {Path(x["p"]).name: x for x in A.clasificar() if x["t"] == "FINAL CLAUDE"}
chk("archivar_tandas: el cuerpo de FINAL CLAUDE con 8+ días QUEDA", items.get(fc_ren.name, {}).get("c") == "QUEDA")
chk("archivar_tandas: un entregado común sigue yendo a la Papelera", items.get(fc_hook.name, {}).get("c") == "PAPELERA")

# último freno: a_papelera / borrar_subidos no tocan un cuerpo aunque venga en la lista (manifiesto o zip viejo)
chk("a_papelera: lista con sólo un cuerpo → no llama a Windows, el archivo sigue", A.a_papelera([fc_ren]) == (0, False) and fc_ren.exists())
A.ARCH = DLF / "_ARCHIVO-DRIVE"
A.ARCH.mkdir()
A.ZIPS = A.ARCH / "_zips.json"
A.MANI = A.ARCH / "_manifiesto.json"
import json  # noqa: E402
A.ZIPS.write_text(json.dumps({"z1.zip": {"bytes": 7, "archivos": [str(fc_ren), str(fc_hook)], "subido": None}}), encoding="utf-8")
A.L.huella = lambda: {"hash": "igual"}
A.borrar_subidos(["z1.zip=7"])
chk("borrar_subidos: el cuerpo dentro de un zip verificado NO se borra", fc_ren.exists())
chk("borrar_subidos: lo demás del zip sí", not fc_hook.exists())

# índice acumulativo: lo que ya se fue en otra corrida no se pierde; lo que QUEDA se corrige
idx = DLF / "FINAL CLAUDE" / "_ARCHIVADO.md"
idx.write_text("# viejo\n\n- `FINAL CLAUDE/ya-se-fue.mp4` · 5.0 MB · va a la Papelera — entregado (FINAL CLAUDE)\n"
               f"- `{fc_ren.relative_to(DLF).as_posix()}` · 0.0 MB · va a la Papelera — entregado (FINAL CLAUDE)\n", encoding="utf-8")
A.indices([{"p": str(fc_ren), "b": 1, "c": "QUEDA", "por": "protegido: " + L.CUERPO_MOTIVO, "t": "FINAL CLAUDE"}])
txt = idx.read_text(encoding="utf-8")
chk("índice: el cuerpo pasa a «queda acá»", "queda acá — protegido: CUERPO EDITADO" in txt and "RENOVADAS-sinmusica.mp4` · 0.0 MB · va a la" not in txt)
chk("índice: el renglón de lo que ya se fue se conserva como «Papelera —»", "ya-se-fue.mp4` · 5.0 MB · Papelera — entregado" in txt)

# liberar_tandas en una tanda con un cuerpo editado adentro: no lo borra
f("H41/_edicion.json", "{}")
dentro = f("H41/ad3/edit/final_cuerpo.mp4")
otro = f("H41/ad3/edit/av_nosubs_zoom.mp4")
b, pr = L.partir(DLF / "H41")
chk("liberar_tandas.partir: el cuerpo editado de la tanda queda protegido", any(Path(p) == dentro for p, _, _ in pr))
chk("liberar_tandas.partir: lo demás se puede borrar", any(Path(p) == otro for p, _ in b))
sys.exit(1 if fallas else 0)
