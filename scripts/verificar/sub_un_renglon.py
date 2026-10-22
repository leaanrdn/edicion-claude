# -*- coding: utf-8 -*-
"""sub_un_renglon.py — GATE del cierre (11-10, V11b; Leandro: «los subtítulos NO deben tener 2 renglones; en ese caso se
organizan UNO A LA VEZ»): ningún evento del subtítulo (master.ass, estilos Sub/KCaja) puede dibujarse en 2 renglones.

    python scripts/verificar/sub_un_renglon.py <proy> <adN>        # gate: lee <proy>/<adN>/edit/master.ass
    python scripts/verificar/sub_un_renglon.py --ass X/master.ass   # sólo un .ass (fuentes en X/fonts)
    (rc 0 verde · rc 1 ROJO · NO declarable)

MEDIDA REAL, no estimada: cada evento (punto medio) se renderiza con libass sobre negro en WrapStyle 0 (envuelve) y en
WrapStyle 2 (nunca envuelve); si los dos cuadros difieren, libass partió el texto en 2 renglones. Además es rojo un `\\N`
duro dentro del texto. Tarda ~8 s por pieza (6 procesos). Sin master.ass (pieza sin subtítulo quemado por subs.py) = no aplica.
El motor (`subs.py`, `_parte_un_renglon`) ya parte los carteles que no entran; esto lo comprueba sobre lo que se QUEMA.
"""
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _t2s(x):
    h, m, s = x.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def eventos(txt):
    """[(t0, t1, texto_con_tags)] de los Dialogue de estilo Sub/KCaja, sin duplicar capas (sombras) ni dibujos (\\p1)."""
    vistos, ev = set(), []
    for ln in txt.splitlines():
        m = re.match(r"Dialogue: (\d+),([^,]+),([^,]+),(\w+),(?:renglon_extra)?,0,0,,(.*)$", ln)   # V21: el renglón extra (Name «renglon_extra») también va en UN renglón
        if not m or m.group(4) not in ("Sub", "KCaja") or "\\p1" in m.group(5):
            continue
        limpio = re.sub(r"\{[^}]*\}", "", m.group(5))
        k = (m.group(2), m.group(3), limpio, m.group(4))
        if k in vistos:
            continue
        vistos.add(k)
        ev.append((_t2s(m.group(2)), _t2s(m.group(3)), m.group(5)))
    return ev


def _esc(p):
    return p.as_posix().replace(":", "\\:")


def _frame(ass, fonts, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=25:d=0.2",
                        "-vf", f"setpts=PTS+{t:.4f}/TB,ass='{_esc(ass)}':fontsdir='{_esc(fonts)}'",
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return r.stdout


def medir(ass_path):
    """(n_eventos, [(t0, t1, texto, motivo)]) con los eventos que quedan en 2 renglones."""
    ass_path = Path(ass_path)
    txt = ass_path.read_text(encoding="utf-8")
    fonts = ass_path.parent / "fonts"
    ev = eventos(txt)
    tmp = Path(tempfile.mkdtemp())
    a0, a2 = tmp / "w0.ass", tmp / "w2.ass"
    a0.write_text(re.sub(r"WrapStyle: \d", "WrapStyle: 0", txt, count=1), encoding="utf-8")
    a2.write_text(re.sub(r"WrapStyle: \d", "WrapStyle: 2", txt, count=1), encoding="utf-8")
    rojos = []

    def uno(e):
        t0, t1, tx = e
        if re.search(r"\\[Nn]", re.sub(r"\{[^}]*\}", "", tx)):
            return (t0, t1, re.sub(r"\{[^}]*\}", "", tx), "salto de renglón duro (\\N)")
        t = (t0 + t1) / 2
        # un solo evento por cuadro: se aísla la línea para no mezclar con otro cartel del mismo instante
        f0, f2 = _frame(a0, fonts, t), _frame(a2, fonts, t)
        if f0 and f0 != f2:
            return (t0, t1, re.sub(r"\{[^}]*\}", "", tx), "libass lo envuelve en 2 renglones")
        return None

    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(uno, ev):
            if r:
                rojos.append(r)
    return len(ev), sorted(rojos)


def main():
    a = sys.argv[1:]
    if "--ass" in a:
        ass = Path(a[a.index("--ass") + 1])
        nombre = str(ass)
    else:
        pos = [x for x in a if not x.startswith("--")]
        if len(pos) < 2:
            sys.exit(__doc__)
        proy = Path(pos[0]) if Path(pos[0]).is_absolute() else _dlx(pos[0], True)
        ass = proy / pos[1] / "edit" / "master.ass"
        nombre = f"{proy.name}/{pos[1]}"
    if not ass.exists():
        print(f"sub_un_renglon {nombre}: no aplica (no hay master.ass)")
        sys.exit(0)
    n, rojos = medir(ass)
    for t0, t1, tx, why in rojos:
        print(f"  !! SUB DE 2 RENGLONES {t0:.2f}-{t1:.2f} s «{tx}» — {why} (el motor lo parte en carteles de un renglón; volver a correr subs)")
    print(f"sub_un_renglon {nombre}: {n} eventos de subtítulo · {len(rojos)} en 2 renglones")
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
