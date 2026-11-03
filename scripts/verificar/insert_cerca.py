# -*- coding: utf-8 -*-
"""insert_cerca.py — control del cierre (HF, piloto 22-10, Leandro): el insert flotante va APILADO pegado a lo que se lee/mira.

    python scripts/verificar/insert_cerca.py <proy> <adN> [--aviso-px 80] [--base X.mp4]
    (rc 0 verde · rc 1 ROJO DECLARABLE · rc 2 no aplica / no medible)

03-11 (Leandro, INTENCIÓN DEL RECURSO, reglas/BROLL.md § INSERTS): el modo sale de `zonas.intencion_recurso`. EN EL ESPACIO
(no pisa cabeza+cuello) → esta regla, hueco > 80 px = ROJO declarable. SUPERPUESTO a la cara de quien habla → modo FOCO: rc 2
«no aplica» (lo mide el tope de foco, ⏳ definición pendiente de Leandro); nunca verde.

Regla (22-10, caso H46 ad9: cartel arriba, cabeza, hueco enorme, insert en y=1480): hueco vertical entre el insert y lo más
CERCANO de {cabeza+cuello, sub, cartel} durante su tramo. > 80 px = hueco muerto en el medio.
Fuentes: `edit/_insert_oido.json` (+ `_insert_oido_pos.json` con la y real si el insert se pegó con `--pegado`), cabeza+cuello de
`edit/_cabeza_cuello.json` (o medida con rembg sobre el video SIN insert: _pre_insert.mp4 / video_concat.mp4 / av_nosubs.mp4),
sub de `edit/master.ass` (`subs_reales`), cartel de `edit/final_txt.json` (sólo si el insert arranca antes de 3,5 s: es el del hook;
el json no trae tiempos).
"""
import argparse
import json
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
W, H = 1080, 1920


def carpeta(p):
    pr = Path(p)
    if pr.is_absolute():
        return pr
    import tanda_nombre as TN
    return TN.dl_o(p, True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto")
    ap.add_argument("pieza")
    ap.add_argument("--aviso-px", type=int, default=None, help="default zonas.INSERT_HUECO_MAX (80)")
    ap.add_argument("--base", default=None, help="video SIN el insert para medir la cabeza (default: el primero que exista)")
    a = ap.parse_args()
    import zonas as Z          # 03-11 (F1): la regla vive en espacio_insert (zonas.insert_pegado); esto es la alarma
    if a.aviso_px is None:
        a.aviso_px = Z.INSERT_HUECO_MAX
    edit = carpeta(a.proyecto) / a.pieza / "edit"
    jp = edit / "_insert_oido.json"
    if not jp.exists():
        print("no aplica: la pieza no lleva insert del oído")
        return 2
    cfg = json.loads(jp.read_text(encoding="utf8"))
    desde, hasta = float(cfg["desde"]), float(cfg["hasta"])
    pos = edit / "_insert_oido_pos.json"
    if pos.exists():
        d = json.loads(pos.read_text(encoding="utf8"))
        y, alto = int(d["y"]), int(d["alto"])
        ancho = int(d.get("ancho") or round(W * cfg.get("ancho_pct", 38) / 100))
    elif isinstance(cfg.get("y", 1480), (int, float)):
        y, alto = int(cfg.get("y", 1480)), round(W * cfg.get("ancho_pct", 38) / 100)
        ancho = alto
    else:
        print("no medible: y automática sin _insert_oido_pos.json (re-pegar el insert)")
        return 2
    import espacio_insert as EI
    base = Path(a.base) if a.base else next((edit / n for n in ("_pre_insert.mp4", "video_concat.mp4", "av_nosubs.mp4") if (edit / n).exists()), None)
    per = EI._cache_leer(edit, desde, hasta)
    if per is None:
        if base is None:
            print("no medible: no hay video base sin insert")
            return 2
        per = EI.medir_persona(base, desde, hasta, edit)
    obst = {}
    if per:
        obst["cabeza+cuello"] = (per["top"], per["cuello"])
        # insert centrado en X (insert_recuadro: x = (W − w)/2); sin x0/x1 en el caché = todo el ancho (conservador)
        caja = ((W - ancho) // 2, y, (W + ancho) // 2, y + alto)
        modo, sol = Z.intencion_recurso(caja, (per.get("x0", 0), per["top"], per.get("x1", W), per["cuello"]))
        if modo != "espacio":
            print(f"no aplica — insert {desde:.2f}-{hasta:.2f}s caja {caja} · cabeza+cuello {per.get('x0', 0)}-{per.get('x1', W)} × "
                  f"{per['top']}-{per['cuello']} (solape {sol} px): "
                  + ("superpuesto a la cara: modo foco, lo mide el tope de foco (pendiente)" if modo == "superpuesto"
                     else "pantalla completa: no es un insert flotante"))
            return 2
    sb = EI.sub_en_tramo(edit / "final.mp4", desde, hasta)
    if sb:
        obst["sub"] = sb
    cart = None
    if desde < 3.5 and (edit / "final_txt.json").exists():
        try:
            c = json.loads((edit / "final_txt.json").read_text(encoding="utf8"))
            c = c[0] if isinstance(c, list) and c else c
            obst["cartel"] = (int(c["y"]), int(c["y"]) + int(c["alto"]))
        except Exception:  # noqa: BLE001
            pass
    if not obst:
        print("no medible: sin cabeza, sub ni cartel")
        return 2
    it, ib = y, y + alto
    gaps = {k: max(it - b, a_ - ib) for k, (a_, b) in obst.items()}
    k, _ = Z.insert_hueco(y, alto, obst)
    desc = " · ".join(f"{n} {a_}-{b} (hueco {gaps[n]})" for n, (a_, b) in obst.items())
    print(f"insert {desde:.2f}-{hasta:.2f}s en y {it}-{ib} · {desc} · más cercano: {k} a {gaps[k]} px")
    if gaps[k] > a.aviso_px:
        print(f"ROJO (declarable): insert EN EL ESPACIO a {gaps[k]} px de lo más cercano ({k}) > {a.aviso_px} px: hueco muerto en el "
              f"medio — pegarlo (insert_oido.py con \"y\": \"auto\").")
        return 1
    print("verde — insert pegado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
