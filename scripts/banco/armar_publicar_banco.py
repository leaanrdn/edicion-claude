# -*- coding: utf-8 -*-
"""Arma `Downloads/<TANDA>/_publicar_banco.json` SOLO: los B-ROLL GENERADOS de la tanda que usan sus
entregables → carpeta/nombre del banco, + el ledger de cada pieza. Después lo aplica `publicar.py`.

    python scripts/banco/armar_publicar_banco.py <TANDA>            # escribe el JSON y lo resume
    python scripts/banco/armar_publicar_banco.py <TANDA> --publicar # además corre publicar.py + índice local + resumen

⛔ Leandro 04-10: «Los clips b-rolls que se van generando de las renovadas, al finalizarla completa, deben ser
añadidas al banco de Mentra, con todo el proceso que incluye». Antes el JSON se escribía A MANO (R64) y en
R65-R68 nunca se hizo: el banco no crecía con lo generado.

Qué entra (por pieza `adN`, leyendo storyboard.json · edit/job.json · edit/split.json · edit/compose.json ·
slideshow.json · edit/prefijo_sufijo.json · edit/*slideshow*.json): todo .mp4 ORIGINAL de la pieza (raíz o `b-roll/`) que el armado usa, salvo:
  · lo que YA es del banco (ruta dentro de «BANCO CLIPS MENTRA LABS») → sólo va al ledger;
  · el A-ROLL que habla (tiene transcripción en `edit/transcripts/` con palabras) → no es b-roll;
  · placas / endcards (llevan la oferta escrita: «placa», «endcard», «anuncio publicitario»…);
  · derivados del armado (`_pre/`, `_compose/`, `segs/`, `edit/…`).
Carpeta: por palabras del nombre (el título que le pone el generador) → la categoría del banco; lo dudoso va a
`otros/varios` (se re-ubica con el índice). Nombre: `<tanda>-<pieza>_<slug>.mp4` (convención de R64).
"""
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
EDIC = DL / "EdicionClaude"
BANCO = DL / "BANCO CLIPS MENTRA LABS"
CONFIGS = ["storyboard.json", "slideshow.json", "edit/job.json", "edit/split.json", "edit/compose.json"]
PLACA = re.compile(r"placa|endcard|anuncio.?publicitario|animar.?endcard", re.I)
DERIVADO = re.compile(r"(^|/)(_pre|_compose|segs|_muestras|_slideshow|edit)/", re.I)

# (regex sobre el nombre en minúscula, carpeta del banco) — el PRIMERO que coincide gana
CATEGORIAS = [
    (r"tongue|sublingual|under.?the.?tongue|drop.?absorb|lengua", "sublingual/3d"),
    (r"bottle|mentra|dropper|frasco|gotero", "frasco/real"),
    (r"pill|capsule|tablet|supplement|stomach|pastill", "pastillas/genericas"),
    (r"blood|vessel|capillar|circulat|artery|flow|tube|cochlea|canal|inner.?ear|tissue|cilia|ear.?canal", "oido/circulacion"),
    (r"nerve|brain|neuron|electric|synap|spark", "oido/cerebro-nervio"),
    (r"doctor|medic|patient|physician|lectern|otoscop", "medico/ugc"),
    (r"sleep|bed|insomni|night", "insomnio/ugc"),
    (r"smil|relief|calm|guitar|walk|peaceful|happy|green", "alivio/ugc"),
    (r"headache|temple|pinch|winc|stress|tired|typing|laptop|screen|office|annoyed|waist|pain", "niebla-fatiga/ugc"),
    (r"ear|hearing|ring|tinnit", "pitido/ugc"),
]


def slug(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()
    t = re.sub(r"_?\d{12,}$", "", t)              # el sello de fecha del generador
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:60] or "clip"


RENDER = re.compile(r"\b3d\b|render|microscop|hologra|particle|sphere|trail|glowing|translucent", re.I)


def categoria(nombre):
    """Carpeta del banco por el nombre; un RENDER 3D va a la subcarpeta `3d` de su categoría si existe."""
    n = nombre.lower().replace("_", " ")
    cat = next((c for rx, c in CATEGORIAS if re.search(rx, n)), "otros/varios")
    if cat.endswith("/ugc") and RENDER.search(n) and (BANCO / cat.replace("/ugc", "/3d")).is_dir():
        cat = cat.replace("/ugc", "/3d")
    return cat


def habla(pieza, f):
    t = pieza / "edit" / "transcripts" / f"{f.stem}.json"
    if not t.exists():
        return False
    try:
        # >8 (05-10): Whisper alucina 3-5 palabras sobre b-roll mudo («Man_covers_ear_in_bed» R70 ad2 = 5) y lo sacaba
        # del banco como si fuera a-roll; un bloque de a-roll de 8 s trae 16+ palabras.
        return len(json.loads(t.read_text(encoding="utf-8")).get("words", [])) > 8
    except Exception:
        return False


def usados(pieza):
    """{ruta absoluta: config que la nombra} de todo .mp4 que nombran los configs de la pieza."""
    out = {}
    # 05-10 (R70 ad2/ad4/ad5): las piezas con planos mudos antes/después del a-roll los nombran en
    # `edit/prefijo_sufijo.json` y en slideshows intermedios (`edit/prefijo_slideshow.json`, `edit/sufijo_slideshow.json`);
    # sin leerlos, 10 de 25 b-rolls generados quedaban fuera del banco.
    # (+ R71-ad2: el prefijo se armó como pieza temporal `edit/_pre_p/slideshow.json`, un nivel más abajo)
    extra = ["edit/prefijo_sufijo.json"] + sorted(str(x.relative_to(pieza)).replace("\\", "/")
                                                    for g in ("*slideshow*.json", "*/slideshow.json")
                                                    for x in (pieza / "edit").glob(g)
                                                    if not x.name.startswith("_"))
    for c in CONFIGS + extra + ["_crudos_banco.json"]:
        p = pieza / c
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        for m in re.findall(r'"([^"]+\.(?:mp4|mov))"', txt, re.I):
            m = m.replace("\\", "/")
            cand = [Path(m)] if Path(m).is_absolute() else [pieza / m, p.parent / m, pieza / "b-roll" / Path(m).name]
            f = next((x for x in cand if x.exists()), None)
            if f:
                # copia de armado (p. ej. `edit/bn/<clip>.mp4`, el B/N de ad2 R70) → al banco va el ORIGINAL homónimo
                try:
                    rel = f.resolve().relative_to(pieza.resolve()).as_posix()
                except ValueError:
                    rel = ""
                if rel and DERIVADO.search(rel):
                    orig = next((x for x in (pieza / f.name, pieza / "b-roll" / f.name) if x.exists()), None)
                    f = orig or f
                out.setdefault(f.resolve(), c)
    return out


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return 2
    tanda = a[0]
    raiz = DL / tanda
    if not raiz.is_dir():                         # 16-10: carpeta con el TIPO (H29-REF)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        raiz = _TN.dl_dir(tanda)
    copiar, ledger, fuera = {}, {}, []
    # --crudos ad1,c2 (Leandro 04-10: «también con lo que hay de R69 (ad1 y ad2)»): pieza VO SIN editar → todos sus
    # .mp4 generados (raíz y b-roll/) entran al banco y al ledger a nombre de la pieza, vía `<pieza>/_crudos_banco.json`,
    # para que ningún otro video los tome. Sólo para piezas VO (mudas): un a-roll sin editar no se distingue.
    crudos = set()
    if "--crudos" in a and a.index("--crudos") + 1 < len(a):
        crudos = {x.strip().lower() for x in a[a.index("--crudos") + 1].split(",") if x.strip()}
    # piezas = `adN` (R68+) o `cN` (R64-R67): con sólo `ad*` R66 y R67 daban «0 b-roll» (04-10)
    for pieza in sorted(p for p in raiz.iterdir() if p.is_dir() and re.fullmatch(r"(ad|c)\d+[a-z]?", p.name, re.I)):
        cfgs = [c for c in CONFIGS if (pieza / c).exists()]
        if not cfgs and pieza.name.lower() in crudos:
            clips = sorted(f for f in list(pieza.glob("*.mp4")) + list(pieza.glob("b-roll/*.mp4"))
                           if not PLACA.search(f.name))
            man = pieza / "_crudos_banco.json"
            man.write_text(json.dumps({"_comentario": "clips generados de la pieza SIN editar, publicados al banco "
                                       "(armar_publicar_banco.py --crudos, Leandro 04-10); ledger a nombre de la pieza",
                                       "clips": [{"clip": f.relative_to(pieza).as_posix()} for f in clips]},
                                      ensure_ascii=False, indent=1), encoding="utf-8")
            cfgs = ["_crudos_banco.json"]
        if not cfgs:
            continue
        ledger[f"{tanda.lower()}-{pieza.name}"] = [f"{pieza.name}/{c}" for c in cfgs]
        for f, c in usados(pieza).items():
            if "BANCO CLIPS MENTRA LABS" in str(f):
                continue
            try:
                rel = f.relative_to(raiz.resolve()).as_posix()
            except ValueError:
                continue
            motivo = ("derivado" if DERIVADO.search(rel) else "a-roll" if habla(pieza, f)
                      else "placa/endcard" if PLACA.search(f.name) else None)
            if motivo:
                fuera.append((rel, motivo))
                continue
            dst = f"{categoria(f.stem)}/{tanda.lower()}-{pieza.name}_{slug(f.stem)}{f.suffix.lower()}"
            copiar[rel] = dst
    cfg = {"_comentario": f"B-roll GENERADO en {tanda} que entra al banco (armado por armar_publicar_banco.py; "
                          "Leandro 04-10). src → carpeta/nombre del banco. Revisar las carpetas «otros/varios».",
           "copiar": copiar, "ledger": ledger}
    (raiz / "_publicar_banco.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(f"{tanda}: {len(copiar)} b-roll generados → banco · {len(ledger)} piezas al ledger · {len(fuera)} fuera")
    for cat, n in Counter(v.split("/")[0] + "/" + v.split("/")[1] for v in copiar.values()).most_common():
        print(f"   {n:3d}  {cat}")
    for mot, n in Counter(m for _, m in fuera).items():
        print(f"   fuera ({mot}): {n}")
    print(f"→ {raiz / '_publicar_banco.json'}")
    if "--publicar" in a:
        py = sys.executable
        subprocess.run([py, str(EDIC / "scripts" / "banco" / "publicar.py"), tanda], check=True)
        nuevos = [str(BANCO / d) for d in copiar.values() if (BANCO / d).exists()]
        subprocess.run([py, str(EDIC / "scripts" / "banco" / "indexar_local.py"), "--procesos", "3", "--clips", *nuevos])
        subprocess.run([py, str(EDIC / "scripts" / "banco" / "indexar_local.py"), "--consolidar"])
        subprocess.run([py, str(EDIC / "scripts" / "banco" / "resumen_banco.py")])
    return 0


if __name__ == "__main__":
    sys.exit(main())
