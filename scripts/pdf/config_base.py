# -*- coding: utf-8 -*-
"""config_base.py — el ESQUELETO del config del PDF de producción de una tanda, armado del guión y del análisis local.

    python scripts/pdf/config_base.py R<NN> [--titulo "R72 / R73"] [--out analisis/_pdf-rNN-produccion.json] [--forzar]
    después: pdf_produccion_desde_bloques.py <config> <avatar-bloques.md> R<NN> → frames_clave.py <config> Downloads/R<NN>
             → pdf_auditoria.py <config>

Por qué (05-10, R72): el config base (títulos, tablero, REFERENCIA con el frame del avatar) se armaba A MANO copiando el de
la tanda anterior: leer su estructura, sacar frames con ffmpeg, adivinar el formato del pie que lee `frames_clave.py`
(«(plano N, a-b s): es nuestro a-roll») y que la imagen se llame COMO LA REFERENCIA (`<ref>.jpg`; si no, frames_clave dice
«no encontré el video»). ~15 pasos de hilo. Esto lo hace en uno:
  · piezas = las secciones `## N · …` del guión de trabajo (`guiones/R<NN>/mentra-*.md` sin `-avatar-bloques`), con su
    `REFERENCIA: <ref>`; el formato sale de la Matriz del día (columna 2);
  · frame del AVATAR = el medio del 1.er plano `quien == "aroll"` de `Downloads/R<NN>/_referencias/_analisis/<ref>.json`
    (sin a-roll: el plano 1) → `analisis/_img-r<nn>/<ref>.jpg` (540 px); pie con el formato que lee frames_clave;
  · tablero: bloques y clips contados del doc de bloques (si ya existe); resumen/lectura/cierre: plantillas a completar.
NO pisa un config existente (sólo agrega las piezas que falten) salvo `--forzar`. Un 2.º avatar (otra persona que habla) se
agrega a mano como sección `REFERENCIA · <quién>` (pdf_produccion_desde_bloques la mantiene pegada a REFERENCIA).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

E = Path(__file__).resolve().parents[2]
DL = E.parent
DL_T = None
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(E / "scripts" / "comun"))
import tanda_nombre as TN  # noqa: E402  (16-10) H29 nuevo / R76 viejo


def _guion(T):
    g = sorted(p for p in TN.guiones_dir(T).glob("mentra-*.md") if "avatar-bloques" not in p.name)
    if not g:
        sys.exit(f"no hay guión de trabajo en guiones/{T}/")
    return g[0]


def piezas(guion):
    txt = guion.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^## (\d+) · (.+)$", txt, re.M):
        n = int(m.group(1))
        fin = txt.find("\n## ", m.end())
        cuerpo = txt[m.end(): fin if fin > 0 else None]
        ref = re.search(r"^REFERENCIA:\s*(.+?)\s*$", cuerpo, re.M)
        out[n] = {"titulo": f"{n} · {m.group(2).strip()}", "ref": ref.group(1) if ref else None}
    # Matriz: | # | formato | voz | … | referencia |
    for m in re.finditer(r"^\|\s*(\d+)\s*\|\s*([^|]+)\|\s*([^|]+)\|", txt, re.M):
        n = int(m.group(1))
        if n in out:
            out[n]["formato"] = m.group(2).strip()
            out[n]["voz"] = m.group(3).strip()
    return out


def frame(T, ref, img_dir):
    T = DL_T   # carpeta de Downloads de la tanda (resolvedor; `--dl` la fuerza)
    aj = Path(T) / "_referencias" / "_analisis" / f"{ref}.json"
    video = next((p for p in (Path(T) / "_referencias").glob(f"{ref}.*") if p.suffix.lower() in (".mp4", ".mov", ".webm", ".m4v")), None)
    if not aj.exists() or not video:
        return None, f"sin análisis o video de «{ref}» (correr analizar_referencias.py Downloads/{T})"
    a = json.loads(aj.read_text(encoding="utf-8"))
    pl = a.get("planos") or []
    k = next((i for i, p in enumerate(pl) if p.get("quien") == "aroll"), None)
    i = k if k is not None else 0
    p = pl[i]
    t = round((p["t0"] + p["t1"]) / 2, 1)
    img_dir.mkdir(parents=True, exist_ok=True)
    out = img_dir / f"{ref}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(video), "-frames:v", "1",
                    "-vf", "scale=540:-1", "-q:v", "3", str(out)], check=False)
    f = lambda x: f"{x:.1f}".replace(".", ",")  # noqa: E731
    desc = (p.get("desc") or "").strip().rstrip(".")
    if k is not None:
        cap = f"{ref} @ {f(t)} s · {desc} (plano {i + 1}, {f(p['t0'])}-{f(p['t1'])} s): es nuestro a-roll."
    else:
        cap = f"{ref} @ {f(t)} s · {desc} (plano 1 de {len(pl)})."
    return out, cap


def conteo(T, n):
    bl = next(TN.guiones_dir(T).glob("*avatar-bloques.md"), None)
    if not bl:
        return ""
    import pdf_produccion_desde_bloques as pp
    d = pp.piezas_del_doc(bl).get(n)
    if not d:
        return ""
    return f"{len(d['bloques'])} bloques + {len(d['broll']) + len(d['clips'])} clips"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("T")
    ap.add_argument("--titulo")
    ap.add_argument("--out")
    ap.add_argument("--forzar", action="store_true")
    ap.add_argument("--dl", help="carpeta de Downloads si no se llama como la tanda (R76 → R76-H29)")
    a = ap.parse_args()
    T = TN.canon(a.T.upper()); t = T.lower()     # R76 → H29
    global DL_T
    DL_T = (DL / a.dl) if a.dl else TN.dl_dir(T)
    out = Path(a.out) if a.out else E / "analisis" / f"_pdf-{t}-produccion.json"
    img_dir = E / "analisis" / f"_img-{t}"
    tit = a.titulo or T
    ps = piezas(_guion(T))
    if out.exists() and not a.forzar:
        cfg = json.loads(out.read_text(encoding="utf-8"))
    else:
        cfg = {
            # 06-11 (H70): el nombre del archivo usa lo de ANTES de « · » («H70 · réplicas de Lean» → MENTRA-H70-PRODUCCION.pdf)
            "out": str(DL / f"MENTRA-{tit.split(' · ')[0].replace(' / ', '-').replace(' ', '')}-PRODUCCION.pdf").replace("\\", "/"),
            "pie": f"EdicionClaude · Mentra Labs · {tit} · doc de producción",
            "titulo": f"MENTRA — {tit} · doc de producción",
            "subtitulo": f"Las <b>{len(ps)} piezas</b> de {T}. COMPLETAR: de dónde vienen y qué se replica.",
            "resumen": [["COMPLETAR", "Qué se replica · voz · qué cambia respecto de la referencia (lo dice el guión)."]],
            "tablero": {"titulo": f"LAS {len(ps)} PIEZAS", "cols": ["pieza", "referencia", "formato", "a generar"],
                        "widths": [55, 60, 295, 60], "rows": []},
            "lectura": [["Qué es un bloque", "Un bloque = <b>un clip de Veo de 8 s</b> con la voz. El relleno (en rojo) va "
                                             "pegado al final del audioline y se corta en edición."],
                        ["Qué es un clip", "Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de "
                                           "Veo, MUDO. «DEL BANCO» no se genera."]],
            "videos": [],
            "cierre": [{"t": "ESTADO DE LOS CONTROLES", "secciones": [{"t": "COMPLETAR con la última corrida de qa_reno",
                                                                        "bullets": [f"<b>{T}</b> — …"]}]}],
        }
    hay = {v["n"] for v in cfg["videos"]}
    filas = {r[0]: r for r in cfg["tablero"]["rows"]}
    for n, p in sorted(ps.items()):
        nom = f"{T} · c{n}"
        filas[nom] = [nom, p["ref"] or "—", p.get("formato", ""), conteo(T, n)]
        if nom in hay:
            continue
        sec = []
        if p["ref"]:
            img, cap = frame(T, p["ref"], img_dir)
            if img:
                sec.append({"t": "REFERENCIA", "img": str(img).replace("\\", "/"), "img_w": 44, "img_cap": cap})
            else:
                print(f"!! {nom}: {cap}")
        cfg["videos"].append({"n": nom, "archivo": p["titulo"],
                              "meta": f"Referencia <b>{p['ref'] or '—'}</b> · {p.get('voz', '')}.",
                              "veredicto_badge": "", "secciones": sec})
        print(f"{nom}: {p['ref']} · {sec[0]['img_cap'] if sec else 'SIN frame'}")
    cfg["tablero"]["rows"] = [filas[k] for k in sorted(filas, key=lambda s: int(s.rsplit("c", 1)[1]))]
    out.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"→ {out}  (completar «COMPLETAR» en subtitulo/resumen/cierre; después pdf_produccion_desde_bloques.py)")


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    main()
