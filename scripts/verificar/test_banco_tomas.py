# -*- coding: utf-8 -*-
"""test_banco_tomas.py — (16-11, HERRAMIENTA H) BANCO DE TOMAS UGC desde H77: las tomas que Veo/Flow YA demostró que
puede hacer, con el prompt EXACTO que se mandó, su estado y para qué FORMA de producto sirven.

    python -P -X utf8 scripts/verificar/test_banco_tomas.py          # ~10 s (sin miniaturas, banco en un temporal)

Leandro 16-11: «esto es porque es util para cuando se necesite crear videos ugc desde 0 (no ref) con caracteristicas
similares y POSIBLES para replicar esas tomas (con los prompts que usaste ayer)» · «te dije 'mientras sea POSIBLE' porque
hay productos que no aplica 100% igual. por ejemplo un frasco de pastillas o un gotero».

Forma copiada de test_manos_quien_habla.py (chk + fallas + exit 1; lo vivo de H77 sólo se LEE y se comprueba por mtime)
y la del script de prompt_origen.py (`construir([T])` → JSON del banco). El banco de prueba se escribe en un temporal;
las notas curadas de H77 se leen de `Downloads/BANCO-TOMAS/_notas/H77.json` (sólo lectura).

  1. 26 tomas UGC propias de H77 (refs 1, 2, 3, 5), una por madre; ninguna de la ref 6
  2. los 14 «sigue» (otra toma sobre la MISMA madre) = continuación de su toma, no toma nueva
  3. la ref 6 = 11 tomas aparte, estilo «animado_3d»; en el md, sección propia
  4. ad2 polvo (ref2 T4) = no_salio (Omni: flota · regenerada: vertía LÍQUIDO · va el clip de Leandro); ref2 T5 =
     con_cuidado (T5 flotaba → T5r con MANOS y sin mezclador); ref1 T4 (verter polvo, entró) = probada
  5. prompts EXACTOS = los de `_flow/extension/<id>.json`; plantillas sin «VELIA», con {PRODUCTO}; claves que la
     hicieron salir (SIN_SOBRE, «la mirada en el vaso», «Cámara estática. encuadre fijo.»)
  6. FORMA: `--forma gotero` NO muestra ninguna toma de verter como probada (sale la variante «no_probada» bajo la lengua),
     no ofrece «el agua se pone roja» ni revolver/sorbo (Mentra es sublingual), sí las universales con su estado;
     `--forma frasco` → cápsula en la palma; `--forma polvo` → la toma probada tal cual. Gotero Mentra: producto adjunto
     + la etiqueta dictada de `etiqueta_mentra.py`
  7. CLI `--forma gotero --json --banco <tmp>` · H77 no se tocó (mtime y cantidad de archivos)
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = EDIC.parent
H77 = DL / "H77"
for _p in (EDIC / "scripts" / "banco", EDIC / "scripts" / "comun"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

fallas = []


def chk(ok, msg, extra=""):
    print(f"  {'✓' if ok else '✗'} {msg}" + (f"  {extra}" if (extra and not ok) else ""))
    if not ok:
        fallas.append(msg)


TOMAS_H77 = {(3, 1), (3, 2), (1, 4), (2, 1), (5, 3), (1, 1), (1, 3), (1, 5), (1, 6), (1, 7), (2, 2), (2, 4), (2, 5),
             (2, 12), (2, 14), (3, 4), (3, 5), (3, 8), (3, 9), (3, 11), (3, 13), (3, 14), (5, 1), (5, 2), (5, 4), (5, 5)}
SIGUE_H77 = {"ref5-aroll-T3b": "ref5-aroll-T3", "ref5-aroll-T3c": "ref5-aroll-T3", "ref1-aroll-T1b": "ref1-aroll-T1",
             "ref1-aroll-T5b": "ref1-aroll-T5", "ref1-aroll-T6b": "ref1-aroll-T6", "ref2-aroll-T8": "ref2-aroll-T5",
             "ref2-aroll-T8b": "ref2-aroll-T5", "ref2-aroll-T13": "ref2-aroll-T12", "ref2-aroll-T16": "ref2-aroll-T14",
             "ref2-aroll-T16b": "ref2-aroll-T14", "ref3-aroll-T12": "ref3-aroll-T11", "ref3-aroll-T12b": "ref3-aroll-T11",
             "ref5-aroll-T5b": "ref5-aroll-T5", "ref5-aroll-T5c": "ref5-aroll-T5"}
ANIM_H77 = {"V1", "V2", "I1", "V3", "J1", "I2", "V4", "V5", "V6", "V7", "J2"}


def foto_h77():
    """mtime + cantidad de archivos de lo vivo de H77 (nada se escribe ahí)."""
    vivos = list((H77 / "_flow").glob("*.json")) + list((H77 / "_flow" / "extension").glob("*.json"))
    vivos += [p for a in H77.glob("ad*") for p in a.rglob("*") if p.is_file()]
    return len(vivos), {str(p): p.stat().st_mtime for p in vivos}


def main():
    antes = foto_h77()
    try:
        import banco_tomas as BT
    except Exception as e:  # noqa: BLE001
        chk(False, f"importa scripts/banco/banco_tomas.py ({type(e).__name__}: {e})")
        print("\n" + f"{len(fallas)} FALLA(S): " + " · ".join(fallas))
        sys.exit(1)

    with tempfile.TemporaryDirectory() as tmp:
        banco_dir = Path(tmp) / "BANCO-TOMAS"
        banco = BT.agregar("H77", banco=banco_dir, notas_dir=BT.BANCO / "_notas", miniaturas=False)
        tomas = [t for t in banco["tomas"] if t["tanda"] == "H77"]
        ugc = [t for t in tomas if t["estilo"] == "ugc_realista"]
        anim = [t for t in tomas if t["estilo"] == "animado_3d"]
        cont = [c for c in banco["continuaciones"] if c["tanda"] == "H77"]
        por_aroll = {t["aroll_id"]: t for t in tomas}

        print("1. 26 tomas UGC propias")
        claves = {(t["ref"], int(t["toma"].lstrip("T"))) for t in ugc}
        chk(len(ugc) == 26 and claves == TOMAS_H77, f"26 tomas UGC = las de armar_cola_h77 ({len(ugc)})",
            f"faltan {sorted(TOMAS_H77 - claves)} · sobran {sorted(claves - TOMAS_H77)}")
        chk(all(t["ref"] != 6 for t in ugc), "ninguna toma UGC de la ref 6")
        chk(len({t["madre_id"] for t in ugc}) == 26, "una madre por toma UGC")

        print("2. «sigue» = continuación de su toma madre")
        got = {c["aroll_id"]: (por_aroll.get(c["continuacion_de"]) or {}).get("aroll_id") for c in cont}
        chk(got == SIGUE_H77, f"14 continuaciones con su toma ({len(cont)})",
            f"{ {k: v for k, v in got.items() if SIGUE_H77.get(k) != v} } · faltan {set(SIGUE_H77) - set(got)}")
        chk(not (set(SIGUE_H77) & set(por_aroll)), "ningún «sigue» cuenta como toma")
        t5 = por_aroll.get("ref2-aroll-T5", {})
        chk(set(t5.get("continuaciones", [])) == {c["id"] for c in cont if c["aroll_id"] in ("ref2-aroll-T8",
                                                                                            "ref2-aroll-T8b")},
            "la toma ref2 T5 lista sus continuaciones T8 y T8b", f"{t5.get('continuaciones')}")

        print("3. ref 6 aparte (animado 3D)")
        chk({t["toma"] for t in anim} == ANIM_H77 and all(t["ref"] == 6 for t in anim),
            f"11 tomas animadas V1…J2 ({sorted(t['toma'] for t in anim)})")
        chk(all("{" in t["plantilla"]["aroll"] for t in anim), "las animadas también tienen plantilla")
        md = (banco_dir / "BANCO-TOMAS.md").read_text(encoding="utf-8")
        i_anim = md.find("## Animado 3D")
        chk(i_anim > 0 and all(f"`{t['id']}`" in md[i_anim:] for t in anim)
            and not any(f"`{t['id']}`" in md[:i_anim] for t in anim),
            "md: sección «## Animado 3D» propia con las 11 (y no mezcladas con las UGC)")
        chk(all(f"`{t['id']}`" in md[:i_anim] for t in ugc), "md: las 26 UGC antes de la sección animada")

        print("4. estados: ad2 polvo no_salio")
        t4 = por_aroll.get("ref2-aroll-T4", {})
        ints = {i["id"]: i for i in t4.get("intentos", [])}
        chk(t4.get("estado") == "no_salio", f"ref2 T4 (ad2 polvo) = no_salio ({t4.get('estado')})")
        chk("flota" in (ints.get("ref2-aroll-T4", {}).get("porque") or "").lower()
            and "líquido" in (ints.get("ref2-aroll-T4r", {}).get("porque") or "").lower(),
            "intentos: T4 «flota» · T4r «líquido»", f"{ {k: v.get('porque') for k, v in ints.items()} }")
        chk("Man_pours_powder" in json.dumps(t4.get("reemplazo"), ensure_ascii=False),
            "el reemplazo nombra el clip de Leandro", f"{t4.get('reemplazo')}")
        chk(t4.get("categoria", "").startswith("verter"), f"ref2 T4 categoría verter ({t4.get('categoria')})")
        chk(t5.get("estado") == "con_cuidado" and any(i["id"] == "ref2-aroll-T5" and i["estado"] == "no_salio"
                                                       for i in t5.get("intentos", [])),
            f"ref2 T5 = con_cuidado con el intento T5 no_salio ({t5.get('estado')})")
        t14 = por_aroll.get("ref1-aroll-T4", {})
        chk(t14.get("estado") == "probada" and t14.get("categoria") == "verter",
            f"ref1 T4 (verter polvo, entró en ad1/ad4) = probada ({t14.get('estado')}, {t14.get('categoria')})")
        t54 = por_aroll.get("ref5-aroll-T4", {})
        chk(t54.get("estado") == "con_cuidado", f"ref5 T4 (ruido de hielo en la cabeza) = con_cuidado ({t54.get('estado')})")
        est = {t["estado"] for t in tomas}
        chk(est <= {"probada", "con_cuidado", "no_salio"}, f"estados válidos ({est})")
        chk(any(i["estado"] == "no_salio" for i in por_aroll.get("ref6-aroll-J1", {}).get("intentos", [])),
            "ref6 J1: el intento que repetía la línea / lo decía el paquete queda no_salio")

        print("5. prompts exactos + plantillas")
        ext = json.loads((H77 / "_flow" / "extension" / "ref1-aroll-T4.json").read_text(encoding="utf-8"))
        exm = json.loads((H77 / "_flow" / "extension" / "ref1-IMG-T4.json").read_text(encoding="utf-8"))
        chk(t14.get("prompt_aroll") == ext["prompt_video"] and t14.get("prompt_madre") == exm["prompt_imagen"],
            "ref1 T4: prompts de madre y a-roll = los enviados (extension/*.json)")
        chk(t14.get("aroll", {}).get("modelo") == "Omni 1.2 Flash" and t14["aroll"].get("modo") == "Ingredientes"
            and t14["aroll"].get("dur") == "6 s" and t14["aroll"].get("fonemas") == 84,
            f"ref1 T4: Omni 1.2 Flash · Ingredientes · 6 s · 84 fonemas ({t14.get('aroll')})")
        chk(all(t.get("prompt_madre") and t.get("prompt_aroll") for t in tomas), "toda toma con prompt de madre y a-roll")
        sucias = [t["id"] for t in tomas if "VELIA" in t["plantilla"]["aroll"] + t["plantilla"]["madre"]]
        chk(not sucias, "ninguna plantilla dice «VELIA»", f"{sucias[:5]}")
        chk("{PRODUCTO}" in por_aroll["ref3-aroll-T13"]["plantilla"]["aroll"], "plantilla con {PRODUCTO}")
        cl = " ".join(c["texto"] for c in t14.get("claves", []))
        chk("mirada en el" in cl and "Cámara estática. encuadre fijo." in cl and "no hay sobres chicos" in cl,
            "claves de ref1 T4: la mirada en el vaso · SIN_SOBRE · cámara estática", cl[:300])
        chk("{AVATAR}" in t14["plantilla"]["aroll"] and "{LUGAR}" in t14["plantilla"]["aroll"],
            "plantilla con {AVATAR} y {LUGAR}")
        chk("Recreá la foto adjunta 1" not in t14["plantilla"].get("madre_desde_cero", "x"),
            "madre desde cero: no pide recrear un cuadro de referencia que no existe")

        print("6. FORMA de producto")
        g = BT.filtrar(banco, "gotero")
        gid = {x["id"]: x for x in g}
        verter = [x for x in g if x["categoria"].startswith("verter")]
        chk(verter and not any(x["estado"] == "probada" for x in verter),
            "--forma gotero: ninguna toma de verter aparece como probada",
            f"{[(x['id'], x['estado']) for x in verter if x['estado'] == 'probada']}")
        v14 = gid.get(t14.get("id"), {})
        chk(v14.get("estado") == "no_probada" and "lengua" in v14.get("accion", ""),
            f"ref1 T4 con gotero = variante no_probada bajo la lengua ({v14.get('estado')})", v14.get("accion", "")[:120])
        chk(t4.get("id") not in gid, "«el agua se pone roja» (solo su forma) no se ofrece para gotero")
        chk(not any(x["categoria"] in ("revolver", "sorbo") for x in g), "revolver/sorbo no se ofrecen (gotero sublingual)")
        u = gid.get(por_aroll["ref3-aroll-T2"]["id"], {})
        chk(u.get("forma_tipo") == "universal" and u.get("estado") == por_aroll["ref3-aroll-T2"]["estado"],
            f"universal (entra caminando con productos) aparece con su estado ({u.get('estado')})")
        rell = banco["rellenos"].get("Mentra Labs", {})
        import etiqueta_mentra as EM
        chk(rell.get("ETIQUETA", {}).get("madre") == EM.LINEA_NB and "productoMentra.png" in json.dumps(rell),
            "gotero Mentra: etiqueta dictada de etiqueta_mentra + productoMentra.png adjunto")
        f = {x["id"]: x for x in BT.filtrar(banco, "frasco")}
        chk("cápsula" in f.get(t14.get("id"), {}).get("accion", ""), "--forma frasco: verter → cápsula en la palma")
        p = {x["id"]: x for x in BT.filtrar(banco, "polvo")}
        chk(p.get(t14.get("id"), {}).get("estado") == "probada" and t4.get("id") in p,
            "--forma polvo: ref1 T4 probada tal cual y ref2 T4 (no_salio) visible")

        print("6b. VASO de bebida + se_diluye (coordinador 16-11: gotero/frasco no tienen bebida)")
        import re
        con_vaso = {t["id"] for t in tomas if re.search(r"vaso|bebida", (t.get("accion") or "") + " " + (t.get("escena") or ""), re.I)}
        mal = [x["id"] for x in g if x["id"] in con_vaso and x["forma_tipo"] == "universal" and x["estado"] == "probada"]
        chk(con_vaso and not mal, "--forma gotero: ninguna toma con vaso sale 🟢 universal", f"{mal}")
        de_vaso = [por_aroll[a]["id"] for a in ("ref1-aroll-T3", "ref2-aroll-T14", "ref2-aroll-T5", "ref3-aroll-T8",
                                                 "ref2-aroll-T12", "ref5-aroll-T3")]
        chk(not [i for i in de_vaso if i in gid], "gotero: producto_y_vaso / hablar_con_vaso (el vaso ES la acción) no se ofrecen",
            f"{[i for i in de_vaso if i in gid]}")
        chk(not [i for i in de_vaso if i in f], "frasco: tampoco (no se diluye)")
        acc = gid.get(por_aroll["ref1-aroll-T1"]["id"], {})
        chk(acc.get("forma_tipo") == "adaptable" and acc.get("estado") == "no_probada" and "vaso" not in acc.get("accion", "x")
            and "vaso" not in (acc.get("plantilla_madre") or "vaso") and "vaso" not in (acc.get("plantilla_aroll") or "vaso")
            and "{PRODUCTO}" in (acc.get("plantilla_aroll") or ""),
            f"gotero: ref1 T1 (vaso delante = accesorio) → adaptable ⚪ sin vaso ({acc.get('forma_tipo')}, {acc.get('estado')})",
            acc.get("accion", "")[:160])
        chk(gid.get(por_aroll["ref2-aroll-T1"]["id"], {}).get("forma_tipo") == "universal",
            "gotero: ref2 T1 (muestra el producto, sin vaso) sigue universal")
        ga = {x["id"]: x for x in BT.filtrar(banco, "gotero_agua")}
        chk(ga.get(de_vaso[0], {}).get("estado") == "no_probada",
            "gotero_agua (se diluye): producto_y_vaso se ofrece como adaptable no_probada", f"{ga.get(de_vaso[0], {}).get('estado')}")
        chk(p.get(de_vaso[0], {}).get("estado") == "probada", "polvo: producto_y_vaso con su estado real (probada)")
        chk(banco["rellenos"].get("Mentra Labs", {}).get("se_diluye") is False
            and banco["rellenos"].get("VELIA", {}).get("se_diluye") is True, "atributo de marca se_diluye: VELIA sí · Mentra no")
        ofr, exc = BT.clasificar(banco, "gotero")
        chk(len(ofr) + len(exc) == len(banco["tomas"]) and all(e.get("motivo") for e in exc),
            f"clasificar(gotero): ofrecidas {len(ofr)} + excluidas {len(exc)} = {len(banco['tomas'])}, cada excluida con motivo")

        print("7. CLI y H77 intacto")
        r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(EDIC / "scripts" / "banco" / "banco_tomas.py"),
                            "--forma", "gotero", "--json", "--banco", str(banco_dir)],
                           capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
        try:
            cli = json.loads(r.stdout)
        except Exception:  # noqa: BLE001
            cli = None
        chk(isinstance(cli, list) and {x["id"] for x in cli} == set(gid), "CLI --forma gotero --json = filtrar()",
            (r.stderr or r.stdout)[-300:])

        def _cli(*extra):
            return subprocess.run([sys.executable, "-P", "-X", "utf8", str(EDIC / "scripts" / "banco" / "banco_tomas.py"),
                                   "--forma", "gotero", "--banco", str(banco_dir), *extra], capture_output=True, text=True,
                                  encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"}).stdout
        txt, txa, res = _cli(), _cli("--animado"), _cli("--resumen")
        chk("ref6-" not in txt and "--animado" in txt, "CLI --forma gotero: sin el animado (detrás de --animado)", txt[-200:])
        chk("Animado 3D" in txa and "ref6-" in txa and txa.index("Animado 3D") < txa.index("ref6-")
            and txa.index("Animado 3D") > txa.index("ref1-"), "CLI --animado: la ref 6 en un bloque aparte, después de las UGC")
        chk("excluidas" in res and "ref6-" not in res and "Animado 3D" in res,
            "CLI --forma gotero --resumen: conteo UGC (🟢/⚪/excluidas) y el animado en su línea", res[-300:])
    chk(foto_h77() == antes, "lo vivo de H77 (_flow/*.json, extension/, ad*/) no se tocó")
    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
