# -*- coding: utf-8 -*-
"""bajada_flow.py — espera el mp4 que bajó de Flow, lo mueve con su nombre de bloque y lo anota. UNA llamada.

12-11 (costo por clip): en H74 el agente gastaba, por cada par descargado, una llamada entera de `sleep 5; ls -t |
head -3` sólo para ver el nombre que puso Flow (`Man_talking_about_tinnitus_d53a1812.mp4`) y otra escribiendo el
`mv` largo a mano (~17 k por video). Con esto, en el MISMO mensaje van `bajada_flow.py` de la tarjeta anterior y el
batch de la siguiente (siguiente → zoom al prompt → ⬇ → «1080p», Leandro 22-11; Flow la reescala ~42 s antes de bajarla,
por eso `--espera` es 180 por defecto). Reglas de nombres: PROCEDIMIENTO-FLOW-CHROME.md §4.

    python -P scripts/flow/bajada_flow.py <T> <adN> <bK|BK> [n=1] [--dia ddmm] [--espera 180]
        bK (minúscula) = a-roll → bajadas-<ddmm>/aroll/ad<N>-b<K>-<j>.mp4 (j libre siguiente: un par = n 2)
        BK (mayúscula) = b-roll → bajadas-<ddmm>/broll/ad<N>-B<K>.mp4 (ocupado → -2, -3… y lo avisa)

Qué archivo es: los mp4 con nombre de Flow (`<Palabras>_<8 hex>.mp4`; 22-11: la 1080p, `<Palabras>_<8 hex>_1080p.mp4`) y los `.crdownload` en curso de Downloads,
modificados en los últimos 5 min, por ORDEN DE CREACIÓN (= orden de los clics; Chrome conserva la creación al
renombrar el .crdownload). Se lleva los `n` más viejos; si el más viejo todavía se está bajando, espera su turno
(nunca se adelanta uno más nuevo). Más de n+2 candidatos (n de éste + un par en curso de la siguiente) = hay algo
ajeno → no mueve nada (exit 2). Sin nada en `--espera` s → «no bajó» (exit 1). Nunca borra ni pisa: sólo mueve.
Libre = en CUALQUIER `bajadas-*` de la tanda (el glob de vigilar_bajadas / desempacar_aroll).
Test: `scripts/verificar/test_bajada_flow.py`.
"""
import argparse
import re
import sys
import time
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bitacora_flow as B  # noqa: E402
from cupos_flow import carpeta_flow  # noqa: E402

# (22-11) la bajada «1080p» de la Flow nueva agrega `_1080p` (medido: Man_describing_gout_pain_4556f33d_1080p.mp4); 4K, `_4k`/`_2160p`
FLOW_MP4 = re.compile(r"^\w[\w\-'…]*_[0-9a-f]{8}(_(\d{3,4}p|4k))?\.mp4$", re.I)
EN_4K = re.compile(r"_(4k|2160p)\.mp4$", re.I)   # 25-11: bajada equivocada (exit 3, no se mueve)
VENTANA_S = 300
ESTABLE_S = 1.0
SOBRA = 2                     # candidatos de más tolerados: la descarga siguiente ya en curso (un par de a-roll)


def _creado(st):
    return getattr(st, "st_birthtime", None) or st.st_ctime


def candidatos(dl, ventana=VENTANA_S):
    """[(creación, Path, en_curso)] de Downloads, por orden de creación."""
    hasta = time.time() - ventana
    out = []
    for p in dl.iterdir():
        if not p.is_file():
            continue
        en_curso = p.suffix.lower() == ".crdownload"
        if not (en_curso or FLOW_MP4.match(p.name)):
            continue
        try:
            st = p.stat()
        except OSError:
            continue
        if st.st_mtime >= hasta:
            out.append((_creado(st), p, en_curso))
    return sorted(out, key=lambda x: x[0])


def libre(fl, sub, pieza, bloque):
    """Nombre libre en todas las `bajadas-*/<sub>/` de la tanda: a-roll `-j` siguiente; b-roll sin sufijo o `-2`…"""
    hay = {p.name for p in fl.glob(f"bajadas-*/{sub}/*.mp4")}
    if sub == "aroll":
        j = 1
        while f"{pieza}-{bloque}-{j}.mp4" in hay:
            j += 1
        return f"{pieza}-{bloque}-{j}.mp4"
    if f"{pieza}-{bloque}.mp4" not in hay:
        return f"{pieza}-{bloque}.mp4"
    s = 2
    while f"{pieza}-{bloque}-{s}.mp4" in hay:
        s += 1
    return f"{pieza}-{bloque}-{s}.mp4"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("T")
    ap.add_argument("pieza")
    ap.add_argument("bloque")
    ap.add_argument("n", nargs="?", type=int, default=1)
    ap.add_argument("--dia", default=datetime.now().strftime("%d%m"))
    ap.add_argument("--espera", type=float, default=180.0)   # 22-11: la 1080p se reescala (~42 s) antes de bajar
    a = ap.parse_args(argv)
    T = a.T.upper().removesuffix("-LEAN")
    pieza = a.pieza.lower()
    if not re.fullmatch(r"ad\d+", pieza):
        sys.exit(f"✗ pieza «{a.pieza}»: tiene que ser adN")
    m = re.fullmatch(r"([bB])(\d+)", a.bloque)
    if not m or a.n < 1:
        sys.exit(f"✗ bloque «{a.bloque}»: bK (a-roll) o BK (b-roll); n ≥ 1")
    sub = "aroll" if m.group(1) == "b" else "broll"
    fl = carpeta_flow(T)
    dl = B.DL
    fin = time.time() + a.espera

    while True:
        cand = candidatos(dl)
        if len(cand) > a.n + SOBRA:
            print(f"✗ {len(cand)} candidatos para {a.n} (hay algo ajeno en Downloads): NO muevo nada")
            for _, p, cur in cand:
                print(f"   {p.name}" + ("  (bajando)" if cur else ""))
            return 2
        mios = cand[:a.n]
        if len(mios) == a.n and not any(cur for _, _, cur in mios):
            t0 = [p.stat().st_size for _, p, _ in mios]
            time.sleep(ESTABLE_S)
            try:
                t1 = [p.stat().st_size for _, p, _ in mios]
            except OSError:
                t1 = None
            if t1 == t0 and all(t0):
                break
        if time.time() >= fin:
            hay = ", ".join(p.name + (" (bajando)" if cur else "") for _, p, cur in cand) or "nada"
            print(f"✗ no bajó en {a.espera:g} s: {pieza} {a.bloque} ×{a.n} · en Downloads: {hay}")
            return 1
        time.sleep(0.25)

    # (25-11, Leandro) la bajada es la «1080p Reescalado»; el 4K TAMBIÉN dice «Reescalado» («4K Reescalado · 50
    # créditos») y en H79 se bajó uno por error. Un mp4 en 4K no se mueve: se avisa y se re-baja la 1080p.
    malos = [p for _, p, _ in mios if EN_4K.search(p.name)]
    if malos:
        print(f"⛔ bajó en 4K (error: la bajada es «1080p Reescalado», nunca «4K Reescalado · 50 créditos»): "
              f"{', '.join(p.name for p in malos)} → NO lo muevo; avisá a Leandro (¿cobró?) y re-bajá en 1080p")
        return 3

    dest = fl / f"bajadas-{a.dia}" / sub
    dest.mkdir(parents=True, exist_ok=True)
    for _, p, _ in mios:
        nombre = libre(fl, sub, pieza, a.bloque)
        if sub == "broll" and nombre != f"{pieza}-{a.bloque}.mp4":
            print(f"⚠ {pieza}-{a.bloque}.mp4 ocupado → {nombre} (avisá)")
        mb = p.stat().st_size / 1e6
        p.rename(dest / nombre)                        # en Windows falla si existe: nunca pisa
        B.anotar(T, "DESCARGA", "", "", f"bajadas-{a.dia}/{sub}/{nombre}")
        print(f"  ← {p.name} ({mb:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
