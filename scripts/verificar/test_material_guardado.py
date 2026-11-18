# -*- coding: utf-8 -*-
"""test_material_guardado.py — Leandro 04-11: «también guarda las cards, inserts y clips b-rolls» (como el cuerpo editado).
Ninguna herramienta de limpieza (liberar_tandas · liberar_disco --intermedios · archivar_tandas) los manda a la Papelera, los zipea
ni los borra. Los renders del motor que sólo los NOMBRAN (av_nosubs_prebroll, _sonido_broll_base, _con_insert…) sí pueden irse.
Casos = rutas reales del disco (04-11). Copia en scratch (Downloads falso)."""
import json
import os
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DLF = Path(tempfile.mkdtemp(prefix="test_material_"))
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


T = "FOUNDER/FOUNDER-H36-EN-FAMILIA"
SI = {
    "CARD": [f"{T}/ad4/cards/r1_2.png", "FOUNDER/FOUNDER-H21/ad7/cards/golpe_2/g3.png",
             "FOUNDER/FOUNDER-H63-RENOVADA-8/ad6/edit/_old_v1/cards_v1/card_nadie.png", "ren9/_cuerpo-abajo/hookcards/R9a.png",
             "FOUNDER/FOUNDER-H50/ad1/pip/cards_real/c1.png", "R51/ad9/edit/_card.png",
             "FOUNDER/FOUNDER-H63-RENOVADA-8/ad4/edit/_card_pitido.png", "_SOMBRA-REPLICA-2410/ad1/edit/_card_pregunta.png",
             "R51/ad9/Escribir_comentario_sobre_mareo_…_202608282313.jpeg",
             "comments/comentario_dormir_volvieron-a-dormir-silvia-reali.png"],
    "INSERT": [f"{T}/ad10/edit/_insert_oido.mp4", f"{T}/ad10/edit/_insert_oido_placa.png", "R66/c1/inserts/otoscopio_r65c5.mp4",
               "R66/c1/inserts/n1-doctor.png"],
    "CLIP B-ROLL": [f"{T}-CRUDOS/BROLL/H36-01.mp4", "FOUNDER/FOUNDER-H35-CRUDOS/BROLL-V2/H03-a.mp4",
                    "FOUNDER/FOUNDER-H46-TRES-RAZONES-CRUDOS/broll/c3-pastilla/pexels_123.mp4",
                    f"{T}/ad4/_stock/living/pexels_5813772.mp4", "FOUNDER/FOUNDER-H60-RENOVADA-7/_stock2/mixkit_998.mp4",
                    "FOUNDER/GON/FOUNDER-R5-GON/ad2/edit/_broll_extra/c1.mp4", "FOUNDER/FOUNDER-R5-GON/ad2/edit/_broll/A.mp4",
                    "H40/CUERPO/Hand_presses_vibrating_alarm_clock_20261017184142.mp4",
                    "H59 H60 HOOKS/Hand_turning_volume_knob_20261020191202.mp4", "R70/ad3/b-roll/plano2.mov",
                    # 04-11: nombres de Flow que se fueron a la Papelera (8 hex) y los del BANCO (12 cifras)
                    "Orbiting_particles_in_brain_9af3d802.mp4", "Woman_discussing_weight_loss_sup…_b6acd512.mp4",
                    "h29 falta/Camera_moving_toward_cochlea_35ca997d.mp4", "R51/ad3/Woman_speaking_about_blood_flow_202608282312.mp4",
                    "BANCO CLIPS MENTRA LABS/oido/circulacion/3D_ear_with_blood_flow_202607142000 (1).mp4"],
}
NO = [f"{T}/ad1/edit/av_nosubs_prebroll.mp4", f"{T}/ad1/edit/_sonido_broll_base.mp4", f"{T}/ad2/edit/_con_insert_v2.mp4",
      "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad1/edit/_con_insert.mp4", "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad1/_salidas/base_sin_insert.mp4",
      "FINAL CLAUDE/FOUNDER-H60-RENOVADA-7/_old/ad4-sin-insert.mp4", f"{T}/ad1/edit/final.mp4", f"{T}/ad1/edit/segs/v_1_2.mp4",
      f"{T}/ad1/01.mp4", f"{T}-CRUDOS/F3.mp4", f"{T}/ad1/edit/video_concat.mp4", "FINAL CLAUDE/FOUNDER-H25-ad1-completo.mp4",
      f"{T}/_stock/living/pexels_5813772.json", "FOUNDER/FOUNDER-R4-JOACO/ad6/edit/_cards1.mp4",
      "FOUNDER/FOUNDER-H22/ad1/edit/_pre_cards2.mp4", "FOUNDER/FOUNDER-R4-SUSC/ad2/edit/_compose/con_card.mp4",
      f"{T}/ad1/edit/seg_a48cde16.mp4", f"{T}/ad1/edit/comentario.json"]
rutas = {}
for t, rr in SI.items():
    for r in rr:
        rutas[r] = f(r)
        chk(f"{t:11}: {r}", L.es_material_guardado(rutas[r]) == t)
for r in NO:
    rutas[r] = f(r)
    chk(f"NO es material: {r}", L.es_material_guardado(rutas[r]) is None)
chk("motivo_siempre: el cuerpo editado sigue primero",
    L.motivo_siempre(f("FINAL CLAUDE/FOUNDER-CUERPO-X/FOUNDER-CUERPO-X-ad1.mp4")) == L.CUERPO_MOTIVO)

clip = rutas[f"{T}-CRUDOS/BROLL/H36-01.mp4"]
card = rutas[f"{T}/ad4/cards/r1_2.png"]
comp = rutas[f"{T}/ad1/edit/av_nosubs_prebroll.mp4"]
P = L.protegidos()
chk("protegidos(): `in` responde por un clip b-roll que nadie cita", str(clip.resolve()) in P and not dict.__contains__(P, str(clip.resolve())))
chk("protegidos(): [] y .get dan el motivo", P[str(card.resolve())] == L.MATERIAL_MOTIVO.format("CARD") == P.get(str(card.resolve())))
chk("protegidos(): el render compuesto sigue sin estar", str(comp.resolve()) not in P and P.get(str(comp.resolve())) is None)

# liberar_tandas.partir: en la tanda, el material queda; el render compuesto se puede borrar
f(f"{T}/_edicion.json", "{}")
b, pr = L.partir(DLF / T)
prot = {Path(p) for p, _, _ in pr}
borr = {Path(p) for p, _ in b}
chk("partir: cards, inserts y clips de la tanda quedan protegidos",
    all(rutas[r] in prot for t in SI for r in SI[t] if r.startswith(T + "/")))
chk("partir: av_nosubs_prebroll / _sonido_broll_base / final se pueden borrar",
    {rutas[f"{T}/ad1/edit/av_nosubs_prebroll.mp4"], rutas[f"{T}/ad1/edit/_sonido_broll_base.mp4"], rutas[f"{T}/ad1/edit/final.mp4"]} <= borr)

# liberar_disco --intermedios: un _stock no adoptado ni usado ya no se borra (es un clip b-roll)
import liberar_disco as LD  # noqa: E402
bi, pi = LD.intermedios_de(DLF / T, P=P, usados=set(), adoptados=set())
stock = rutas[f"{T}/ad4/_stock/living/pexels_5813772.mp4"]
chk("liberar_disco --intermedios: el clip de _stock queda", not any(Path(p) == stock for p, _ in bi.get("_stock", []))
    and any(Path(p) == stock for p, _, _ in pi))

# archivar_tandas: tanda vieja → el material QUEDA (ni Papelera ni zip), NI SIQUIERA repetido (Leandro 04-11: «b-rolls no quiero que
# borres. ni tampoco cards ni inserts. bastante claro te lo dejé.»); el render compuesto y lo repetido que NO es material siguen
GRANDE = "b" * 1_200_000
for r in (f"{T}/ad4/_stock/living/pexels_5813772.mp4", "BANCO CLIPS MENTRA LABS/stock/pexels_5813772.mp4"):
    rutas[r] = f(r, GRANDE)
for r in (f"{T}/_stock/tv/pexels_777.mp4", f"{T}/ad5/_stock/tv/pexels_777.mp4",   # repetido en la tanda y en otra
          "FOUNDER/FOUNDER-H46-TRES-RAZONES-CRUDOS/broll/c9/pexels_777.mp4"):
    rutas[r] = f(r, "d" * 1_200_000)
rutas[f"{T}-CRUDOS/BROLL/H36-07.mp4"] = f(f"{T}-CRUDOS/BROLL/H36-07.mp4", "c" * 1_200_000)
for r in (f"{T}/ad2/referencia.mp4", "BANCO CLIPS MENTRA LABS/varios/referencia.mp4"):  # NO material, copia exacta en el banco
    rutas[r] = f(r, "m" * 1_200_000)
sys.path.insert(0, str(EDIC / "scripts"))
import archivar_tandas as A  # noqa: E402
for r, p in rutas.items():
    os.utime(p, (0, 0))
for p in (DLF / T).rglob("*"):
    os.utime(p, (0, 0))
items = {Path(x["p"]).resolve(): x for x in A.clasificar()}
chk("archivar: el clip b-roll del CRUDOS no va a la Papelera ni al zip",
    items.get(clip.resolve(), {}).get("c") == "QUEDA")
chk("archivar: las cards de la tanda QUEDAN", items.get(card.resolve(), {}).get("c") == "QUEDA")
chk("archivar: el insert de edit/ QUEDA", items.get(rutas[f"{T}/ad10/edit/_insert_oido.mp4"].resolve(), {}).get("c") == "QUEDA")
chk("archivar: av_nosubs_prebroll sigue a la Papelera", items.get(comp.resolve(), {}).get("c") == "PAPELERA")
dup = rutas[f"{T}/ad4/_stock/living/pexels_5813772.mp4"].resolve()
chk("archivar: un clip con copia EXACTA en el banco QUEDA igual (ni la copia de la tanda se va, Leandro 04-11)",
    items.get(dup, {}).get("c") == "QUEDA")
r7 = [rutas[r].resolve() for r in (f"{T}/_stock/tv/pexels_777.mp4", f"{T}/ad5/_stock/tv/pexels_777.mp4",
                                   "FOUNDER/FOUNDER-H46-TRES-RAZONES-CRUDOS/broll/c9/pexels_777.mp4")]
chk("archivar: repetido entre/dentro de tandas → quedan TODAS las copias",
    all(items.get(p, {}).get("c") == "QUEDA" for p in r7))
chk("archivar: un clip grande sin copia en el banco QUEDA", items.get(rutas[f"{T}-CRUDOS/BROLL/H36-07.mp4"].resolve(), {}).get("c") == "QUEDA")
ref = items.get(rutas[f"{T}/ad2/referencia.mp4"].resolve(), {})
chk("archivar: lo que NO es material y está igual en el banco sigue a la Papelera",
    ref.get("c") == "PAPELERA" and "duplicado exacto de" in ref.get("por", ""))
chk("puede_ir_a_papelera: material NUNCA (con copia en el banco, repetido o solo) · cuerpo nunca · render sí",
    not A.puede_ir_a_papelera(str(dup)) and not A.puede_ir_a_papelera(str(r7[0])) and not A.puede_ir_a_papelera(clip)
    and not A.puede_ir_a_papelera(f("FINAL CLAUDE/FOUNDER-CUERPO-X/FOUNDER-CUERPO-X-ad1.mp4")) and A.puede_ir_a_papelera(comp))
chk("a_papelera: las copias repetidas de un clip en un mismo lote → ninguna va, no llama a Windows",
    A.a_papelera([str(r7[0]), str(r7[2]), str(dup)]) == (0, False) and r7[0].exists() and r7[2].exists() and dup.exists())
fc_si = rutas["FINAL CLAUDE/FOUNDER-H60-RENOVADA-7/_old/ad4-sin-insert.mp4"]
chk("archivar: un entregado «sin-insert» de FINAL CLAUDE sigue a la Papelera", items.get(fc_si.resolve(), {}).get("c") == "PAPELERA")

# último freno: a_papelera / borrar_subidos no tocan el material aunque venga en una lista o en un zip viejo
chk("a_papelera: lista con sólo material → no llama a Windows, los archivos siguen",
    A.a_papelera([clip, card]) == (0, False) and clip.exists() and card.exists())
A.ARCH = DLF / "_ARCHIVO-DRIVE"
A.ARCH.mkdir()
A.ZIPS = A.ARCH / "_zips.json"
A.MANI = A.ARCH / "_manifiesto.json"
A.ZIPS.write_text(json.dumps({"z1.zip": {"bytes": 7, "archivos": [str(clip), str(card), str(comp)], "subido": None}}), encoding="utf-8")
A.L.huella = lambda: {"hash": "igual"}
A.borrar_subidos(["z1.zip=7"])
chk("borrar_subidos: el clip y la card de un zip verificado NO se borran", clip.exists() and card.exists())
chk("borrar_subidos: el render compuesto del zip sí", not comp.exists())
sys.exit(1 if fallas else 0)
