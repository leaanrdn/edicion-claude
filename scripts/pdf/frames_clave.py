# -*- coding: utf-8 -*-
"""frames_clave.py — en el doc de producción, debajo de REFERENCIA, los frames de la referencia que Leandro quiere VER
(05-10: «b-roll importante + avatar + endcard»; «al ver el documento quiero visualizar lo mejor posible esos que yo
creo que son superimportantes»).

    python scripts/pdf/frames_clave.py <config.json> <Downloads/RNN> [<Downloads/RMM> …] [--seco]
    después: python pdf_auditoria.py <config.json>   (Python312: reportlab)

Por pieza (`videos[]` del config):
  AVATAR      = el frame que ya trae REFERENCIA (a-roll; en una pieza sin voz, la persona del plano 1). No se toca.
  SUPERIMPORTANTES = cada clip de las tablas «CLIPS MUDOS…» / «B-ROLL…» que ARRANCA antes de 7 s en su referencia y
                que actúa SOLO: antes de que entre el a-roll (su tramo sale del pie de REFERENCIA, «(plano N, a-b s):
                es nuestro a-roll»; «(plano 1)» = desde 0) y que no es el plano del frame de REFERENCIA. Un split
                (03a/03b, mismo tramo) da UN frame.
  ENDCARD     = el clip «placa final… (endcard)»: frame 1 s antes de que termine (la endcard animada ya completa).
Frame = el MEDIO del tramo del clip en la ref (`ffmpeg -ss`, 540 px de ancho) → `<carpeta de la imagen de REFERENCIA>/
<ref>-<clip>.jpg`. No se miran (regla: frames no se analizan); van directo al PDF.
Escribe dos secciones con `imgs` (fila; `pdf_auditoria.py`) justo debajo de REFERENCIA y REEMPLAZA las que ya hubiera
(idempotente). Imprime una línea por pieza; `--seco` no escribe nada.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

LIMITE = 7.0
T_SUPER = "CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos"
T_END = "ENDCARD · frame de la referencia"
VIDEOS = (".mp4", ".mov", ".webm", ".m4v")


def num(s):
    return float(s.replace(",", "."))


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def limpio(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def tramo(fila):
    txt = limpio(" ".join(map(str, fila)))
    # 07-10 (R74/R75): también la nota que pide `planos_vs_prompts` — «t8 plano 16 · 63,9-67,6 s» —; sin esto
    # ninguna pieza de la tanda tenía superimportantes ni endcard («NO HAY» con la endcard en la ref)
    m = re.search(r"(?:ref[^0-9]{0,12}|de |planos? \d+[a-z]?\s*·\s*)(\d+,\d+)\s*(?:-|a)\s*(\d+,\d+)", txt)
    return (num(m.group(1)), num(m.group(2))) if m else None


def titulo(fila):
    c = str(fila[0])
    partes = [limpio(p) for p in re.split(r"<br\s*/?>", c)]
    b = partes[0]
    if re.match(r"^[\w-]+$", b) and len(partes) > 1 and not partes[1].startswith("["):   # «c2-P01-X» + descripción
        return b, f"<b>{b}</b> · {partes[1]}"
    ident = b.split(" · ")[0]
    return ident, f"<b>{b}</b>"


def es_endcard(fila):
    return bool(re.search(r"endcard", limpio(str(fila[0])), re.I))


def aroll_desde(cap):
    """Segundo en que entra el a-roll según el pie de REFERENCIA; None = pieza sin a-roll."""
    if "a-roll" not in cap:
        return None
    m = re.search(r"(\d+,\d+)\s*-\s*(\d+,\d+) s\)?:? es nuestro a-roll", cap)
    if m:
        return num(m.group(1))
    return 0.0 if re.search(r"\(plano 1\)", cap) else None


def ref_t(cap):
    m = re.search(r"@ (\d+(?:,\d+)?) s", cap)
    return num(m.group(1)) if m else None


def buscar_video(stem, carpetas):
    for d in carpetas:
        for ext in VIDEOS:
            p = Path(d) / "_referencias" / f"{stem}{ext}"
            if p.exists():
                return p
    return None


def frame(video, t, out, ancho=540, calidad=3):
    """`ancho`/`calidad` (07-11): el .html de producción (`html_produccion.py`) los pide de 360 px y más livianos."""
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t):.2f}", "-i", str(video), "-frames:v", "1",
                        "-vf", f"scale={ancho}:-2", "-q:v", str(calidad), str(out)], capture_output=True)
    return r.returncode == 0 and out.exists()


def pieza(v, carpetas, seco):
    secs = v["secciones"]
    i_ref = next((i for i, s in enumerate(secs) if s.get("t") == "REFERENCIA"), None)
    if i_ref is None:
        return f"{v['n']}: sin REFERENCIA — salteada"
    ref = secs[i_ref]
    cap = ref.get("img_cap") or ""
    stem = Path(ref.get("img", "")).stem or cap.split(" @")[0]
    video = buscar_video(stem, carpetas)
    if not video:
        return f"{v['n']}: no encontré el video de {stem} en {', '.join(map(str, carpetas))} — salteada"
    dir_img = Path(ref["img"]).parent
    t_aroll = aroll_desde(cap)
    t_ref = ref_t(cap)
    filas = [f for s in secs if s.get("tabla") and re.search(r"CLIPS|B-ROLL", s.get("t", ""))
             for f in s["tabla"]["rows"]]
    sup, end, vistos = [], None, set()
    for f in filas:
        tr = tramo(f)
        if not tr:
            continue
        t0, t1 = tr
        ident, cap_c = titulo(f)
        if es_endcard(f):
            end = (ident, cap_c, t0, t1)
            continue
        if t0 >= LIMITE or (t_aroll is not None and t0 >= t_aroll) or tr in vistos:
            continue
        if t_ref is not None and t0 <= t_ref < t1 and t_aroll is None:   # su frame ya es el de REFERENCIA (avatar)
            continue
        vistos.add(tr)
        sup.append((ident, cap_c, t0, t1))
    nuevas = []
    if sup:
        imgs = []
        for ident, cap_c, t0, t1 in sup:
            t = (t0 + t1) / 2
            out = dir_img / f"{stem}-{re.sub(r'[^A-Za-z0-9-]', '', ident.split('-', 1)[-1] if '-' in ident else ident)}.jpg"
            if not seco and not frame(video, t, out):
                continue
            imgs.append({"img": out.as_posix(), "cap": f"{cap_c} · {stem} @ {fmt(t)} s ({fmt(t0)}-{fmt(t1)} s)"})
        quien = (f"el a-roll recién entra a los {fmt(t_aroll)} s" if t_aroll else
                 "la pieza no tiene a-roll que hable: el hook lo cargan ellos")
        nuevas.append({"t": T_SUPER, "texto": f"Estos clips abren el video <b>solos</b> ({quien}): todo el impacto de los "
                                              "primeros 7 s depende de ellos. Frame de la referencia de cada uno.",
                       "imgs": imgs})
    if end:
        ident, cap_c, t0, t1 = end
        t = max(t0 + 0.5, t1 - 1.0)
        out = dir_img / f"{stem}-endcard.jpg"
        if seco or frame(video, t, out):
            nuevas.append({"t": T_END, "texto": "La placa final como queda en la referencia (estilo y textos; la oferta es la "
                                                "del cliente).",
                           "imgs": [{"img": out.as_posix(), "cap": f"{cap_c} · {stem} @ {fmt(t)} s ({fmt(t0)}-{fmt(t1)} s)"}]})
    resto = [s for s in secs if not str(s.get("t", "")).startswith(("CLIPS SUPERIMPORTANTES", T_END))]
    i = next(i for i, s in enumerate(resto) if s.get("t") == "REFERENCIA")
    v["secciones"] = resto[:i + 1] + nuevas + resto[i + 1:]
    return (f"{v['n']} ({stem}): avatar @ {fmt(t_ref) if t_ref is not None else '?'} s"
            + (f" · a-roll desde {fmt(t_aroll)} s" if t_aroll is not None else " · sin a-roll")
            + f" · superimportantes {[x[0] for x in sup] or '—'} · endcard {end[0] if end else 'NO HAY'}")


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    seco = "--seco" in argv
    args = [a for a in argv if a != "--seco"]
    if len(args) < 2:
        print(__doc__)
        return 2
    cfg_p = Path(args[0])
    sys.path.append(str(Path(__file__).resolve().parents[1] / "comun"))      # 16-10: carpeta con el TIPO / en FOUNDER/
    import tanda_nombre as _TN
    carpetas = [Path(a) if Path(a).is_dir() else _TN.dl_o(a, True) for a in args[1:]]
    cfg = json.loads(cfg_p.read_text(encoding="utf-8"))
    for v in cfg["videos"]:
        print(pieza(v, carpetas, seco))
    if not seco:
        cfg_p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"→ {cfg_p} (ahora: python pdf_auditoria.py {cfg_p})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
