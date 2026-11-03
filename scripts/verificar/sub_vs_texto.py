# -*- coding: utf-8 -*-
"""sub_vs_texto.py — GATE del cierre, NO declarable (Leandro 15-10, H35, 2.ª vez: «cuando aparecen los textos, no deben
haber los subtítulos»): CERO cuadros con subtítulo QUEMADO mientras hay un texto (cartel / renglón) o un preset en pantalla.

    python scripts/verificar/sub_vs_texto.py <tanda> <adN>            # <tanda> absoluta o relativa a Downloads
    python scripts/verificar/sub_vs_texto.py <tanda> <adN> --contraste  # además: contraste núcleo/anillo de cada renglón (informativo)
    (rc 0 = 0 cuadros · rc 1 = ROJO)

MIDE LO QUE SE QUEMA: no el `ocultar_sub` del job sino los eventos del `edit/master.ass` (lo que `subs.py` terminó escribiendo,
ya recortado en centésimas), cuadro a cuadro a 30 fps (cuadro n ↔ t = n/30; evento activo si inicio ≤ t < fin). Ventanas de texto:
  · `cartel[].opts` (--desde/--hasta, cuadro = round(t·30)) y `rotulos` de `_edicion.json` → pieza
  · presets: `edit/_remotion/presets_meta.json` (ventana de sus elementos) y los eventos de estilo Preset del master.ass
Eventos de subtítulo = estilos Sub / KCaja / Caja (cualquier capa).
(18-10, Leandro) El CARTEL = texto CON FONDO (`--estilo` con caja; sin `--estilo` = `blanca`) VA A LA VEZ que el subtítulo:
no abre ventana (se lista como «exento»). Los textos SIN fondo (sombra · renglon · contorno · mayuscula), rótulos y presets siguen
sin sub a la vez. Estilo desconocido = sin fondo (estricto). Copia previa: `_backup-motor/2026-10-18-cartel-con-sub/`.
"""
import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
FPS = 30
ESTILOS_SUB = {"Sub", "KCaja", "Caja"}
# estilos de texto_pantalla.ESTILOS con CAJA (fondo) → cartel que va con el sub (18-10)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import zonas as Z  # noqa: E402  F1-b (03-11): la lista vive en zonas.py (UNA lectura por tramo: zonas.sub_convive)
CON_FONDO = set(Z.CON_FONDO)


def primer_cuadro(desde, estilo=None):
    """28-10: el 1.er cuadro en que el cartel ESTÁ en pantalla. `texto_pantalla` lo superpone con `between(t,desde,…)` → cuadro
    ⌈desde·30⌉; sólo el estilo `renglon` entra «cuadro-exacto» en round(desde·30). Antes se usaba round() para todos: con
    desde 25,95 el gate miraba el cuadro 778 aunque el texto entra en el 779, y el sub que (bien) sigue hasta el 778 daba ROJO.
    ⌈⌉ ≥ round → la ventana sólo se achica en el cuadro en que el texto todavía NO está: no esconde ninguna superposición real."""
    import math
    if estilo == "renglon":
        return round(desde * FPS)
    # el overlay por fases escribe `gte(t,{desde:.3f})`: con 3 decimales puede entrar un cuadro antes → el menor de los dos.
    # Y nunca ANTES del round() viejo: la ventana jamás crece (no nace un rojo nuevo).
    k = min(math.ceil(desde * FPS - 1e-6), math.ceil(round(desde, 3) * FPS - 1e-6))
    return max(round(desde * FPS), k)
EXENTOS = []          # carteles con fondo que no abren ventana (se listan en la salida)


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _t2s(x):
    h, m, s = x.split(":")
    return int(h) * 3600 + int(m) * 60 + Fraction(s)


def eventos_ass(ass):
    """([(t0, t1, estilo, texto)] en Fraction) de los Dialogue con texto visible."""
    out = []
    for ln in Path(ass).read_text(encoding="utf-8", errors="ignore").splitlines():
        if not ln.startswith("Dialogue:"):
            continue
        p = ln[9:].split(",", 8)      # Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text
        if len(p) < 9:
            continue
        txt = p[8]
        limpio = re.sub(r"\{[^}]*\}", "", txt).strip()
        if "\\p1" in txt or not limpio:
            continue
        out.append((_t2s(p[1]), _t2s(p[2]), p[3], limpio))
    return out


def ventanas_texto(tanda, ad, edit, ev):
    """[(f0, f1, etiqueta)] en cuadros (f1 exclusivo)."""
    v = []
    try:
        pieza = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8")).get(ad, {})
    except Exception:  # noqa: BLE001
        pieza = {}
    cv = pieza.get("cartel")
    lista = cv if isinstance(cv, list) else ([{"texto": cv, "opts": pieza.get("cartel_opts", "")}] if cv else [])
    for c in lista:
        o = str(c.get("opts", ""))
        d, h = re.search(r"--desde\s+([\d.]+)", o), re.search(r"--hasta\s+([\d.]+)", o)
        es = re.search(r"--estilo\s+(\S+)", o)
        estilo = c.get("estilo") or (es.group(1) if es else "blanca")
        # 22-10 noche (T3): cartel en PANTALLA DIVIDIDA (`--split`) = SIN sub mientras está, con o sin fondo (no hay exención)
        split = bool(re.search(r"--split\b", o)) or bool(c.get("split"))
        # 22-10 noche: `"con_sub": true` = variante cartel + sub A LA VEZ (también sin fondo); en split nunca
        if d and h and (estilo in CON_FONDO or c.get("con_sub")) and not split:
            EXENTOS.append(f"cartel {estilo} «{c.get('texto')}» {float(d.group(1)):.2f}-{float(h.group(1)):.2f} s")
        elif d and h:
            v.append((primer_cuadro(float(d.group(1)), estilo), round(float(h.group(1)) * FPS),
                      f"cartel{' en SPLIT' if split else ''} «{c.get('texto')}»"))
    for js in sorted(Path(edit).glob("final_txt*.json")):     # 22-10 noche: sidecar de texto_pantalla con `split: true`
        try:
            sc = json.loads(js.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        if sc.get("split") and sc.get("desde") is not None and sc.get("hasta") is not None:
            v.append((primer_cuadro(float(sc["desde"]), sc.get("estilo")), round(float(sc["hasta"]) * FPS),
                      f"cartel en SPLIT «{sc.get('texto')}» ({js.name})"))
    for r in pieza.get("rotulos") or []:
        if "desde" in r and "hasta" in r:
            v.append((round(float(r["desde"]) * FPS), round(float(r["hasta"]) * FPS), f"rótulo «{r.get('texto')}»"))
    for pm in (edit / "_remotion" / "presets_meta.json", edit / "presets_meta.json"):
        if pm.exists():
            try:
                for e in json.loads(pm.read_text(encoding="utf-8")):
                    els = e.get("elementos") or []
                    t0s, t1s = [x["t0"] for x in els if "t0" in x], [x["t1"] for x in els if "t1" in x]
                    t0, t1 = (min(t0s) if t0s else None), (max(t1s) if t1s else None)
                    if t0 is None:
                        pal = e.get("palabras") or []
                        t0 = pal[0][1] if pal else None
                        t1 = e.get("t_fin")
                    if t0 is not None and t1 is not None:
                        v.append((round(float(t0) * FPS), round(float(t1) * FPS), f"preset {e.get('preset')}"))
            except Exception:  # noqa: BLE001
                pass
            break
    for t0, t1, est, txt in ev:                      # presets/destacados quemados por el .ass
        if est not in ESTILOS_SUB and est != "Default":
            v.append((int(t0 * FPS), int(t1 * FPS) + (0 if (t1 * FPS).denominator == 1 else 1), f"{est} «{txt[:20]}»"))
    return v


def medir(tanda, ad):
    edit = tanda / ad / "edit"
    ass = edit / "master.ass"
    if not ass.exists():
        return None
    ev = eventos_ass(ass)
    subs = [(a, b, t) for a, b, est, t in ev if est in ESTILOS_SUB]
    vent = ventanas_texto(tanda, ad, edit, ev)
    malos = {}            # cuadro -> (etiqueta texto, texto sub)
    for f0, f1, et in vent:
        for n in range(f0, f1):
            t = Fraction(n, FPS)
            for a, b, tx in subs:
                if a <= t < b:
                    malos.setdefault(n, (et, tx))
                    break
    return vent, malos


def rangos(ns):
    out, ini, prev = [], None, None
    for n in sorted(ns):
        if ini is None:
            ini = prev = n
        elif n == prev + 1:
            prev = n
        else:
            out.append((ini, prev)); ini = prev = n
    if ini is not None:
        out.append((ini, prev))
    return out


def contraste(tanda, ad):
    """Informativo: contraste WCAG núcleo/anillo de cada cartel de estilo `renglon`, por DIFERENCIA entre final_txt.mp4 (con texto)
    y final.mp4 (sin texto), en el cuadro quieto (entrada + 8 cuadros). Mismo método que qa_contraste_render."""
    import numpy as np
    from PIL import Image, ImageFilter
    edit = tanda / ad / "edit"
    pieza = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8")).get(ad, {})
    base, con = edit / "final.mp4", edit / "final_txt.mp4"
    if not (base.exists() and con.exists()):
        print("   contraste: falta final.mp4 o final_txt.mp4"); return
    lum = lambda a: 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]

    def lin(c):
        c = c / 255.0
        return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)

    def cuadro(v, n):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(v), "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-"], capture_output=True)
        return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080, 3).astype(np.float32) if len(r.stdout) == 1920 * 1080 * 3 else None
    for c in pieza.get("cartel") or []:
        o = str(c.get("opts", ""))
        if "--estilo renglon" not in o:
            continue
        d = round(float(re.search(r"--desde\s+([\d.]+)", o).group(1)) * FPS)
        h = round(float(re.search(r"--hasta\s+([\d.]+)", o).group(1)) * FPS)
        ncuad = int(re.search(r"--entrada-cuadros\s+(\d+)", o).group(1)) if "--entrada-cuadros" in o else 6
        n = min(d + ncuad + 2, h - 1)
        a, b = cuadro(base, n), cuadro(con, n)
        if a is None or b is None:
            print(f"   contraste «{c['texto']}»: no pude leer el cuadro {n}"); continue
        m = (b.mean(2) - a.mean(2)) > 40
        if m.sum() < 50:
            print(f"   contraste «{c['texto']}» cuadro {n}: SIN MEDIR (máscara vacía)"); continue
        mi = Image.fromarray((m * 255).astype(np.uint8))
        nuc = np.asarray(mi.filter(ImageFilter.MinFilter(5))) > 0
        anillo = (np.asarray(mi.filter(ImageFilter.MaxFilter(13))) > 0) & ~(np.asarray(mi.filter(ImageFilter.MaxFilter(3))) > 0)
        if nuc.sum() < 30 or anillo.sum() < 30:
            print(f"   contraste «{c['texto']}» cuadro {n}: SIN MEDIR (núcleo {int(nuc.sum())} px)"); continue
        Ln = float(lum(lin(b[nuc].mean(0))))
        La = float(lum(lin(b[anillo].mean(0))))
        cr = (max(Ln, La) + 0.05) / (min(Ln, La) + 0.05)
        print(f"   contraste «{c['texto']}» cuadro {n}: núcleo/anillo {cr:.1f}:1  ({'ok ≥4,5' if cr >= 4.5 else 'BAJO <4,5'})")


def main():
    pos = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(pos) < 2:
        sys.exit(__doc__)
    tanda = Path(pos[0]) if Path(pos[0]).is_absolute() else _dlx(pos[0], True)
    if not (tanda / "_edicion.json").exists() and (DL / "FOUNDER" / pos[0]).exists():
        tanda = DL / "FOUNDER" / pos[0]
    ad = pos[1]
    r = medir(tanda, ad)
    if r is None:
        print(f"sub_vs_texto {tanda.name}/{ad}: no aplica (no hay master.ass)")
        return 0
    vent, malos = r
    print(f"sub_vs_texto {tanda.name}/{ad}: {len(vent)} ventana(s) de texto/preset · {len(malos)} cuadro(s) con subtítulo a la vez")
    for x in EXENTOS:
        print(f"  exento (cartel con fondo va con sub, 18-10): {x}")
    for a, b in rangos(malos):
        et, tx = malos[a]
        print(f"  !! SUB + TEXTO a la vez: cuadros {a}-{b} ({a / FPS:.3f}-{(b + 1) / FPS:.3f} s) · {et} · sub «{tx}»")
    if "--contraste" in sys.argv:
        contraste(tanda, ad)
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
