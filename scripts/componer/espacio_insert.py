# -*- coding: utf-8 -*-
"""espacio_insert.py — dónde va un INSERT flotante: APILADO pegado a la cabeza (HF, piloto 22-10, Leandro).

    python scripts/componer/espacio_insert.py <base.mp4> --desde T0 --hasta T1 --alto 410 [--pegado auto|abajo|arriba]

Regla (Leandro 22-10, caso H46 ad9: cartel arriba, cabeza, hueco enorme, insert al fondo en y=1480): lo que se lee/mira se
APILA pegado a la cabeza. El insert va pegado DEBAJO del cuello (o del subtítulo si lo hay debajo) a ≈35 px; si arriba hay
más aire y el insert entra, va arriba del pelo (lo de siempre, a 24 px). Nunca un hueco grande en el medio.
  · abajo : y = max(fondo del cuello, fondo del sub si está debajo) + 35
  · arriba: y = pelo − 24 − alto   (debe quedar bajo el cartel, si lo hay, y dentro del safe zone 230)
  · auto  : el lado con MÁS AIRE en el que entra; si no entra en ninguno → None (exit 2 en el que llama: «full breve», BROLL)
Mide la cabeza+cuello con rembg (isnet) + `cabeza_cuello` de sub_vs_cabeza_pip, UNA vez: queda en `<edit>/_cabeza_cuello.json`
y se reutiliza si cubre el tramo. Sub: `texto_pantalla.subs_reales` (master.ass). Cartel: `<edit>/final_txt.json` (y, alto).
"""
import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts" / "verificar"))
sys.path.insert(0, str(REPO / "scripts" / "comun"))
import zonas as Z  # noqa: E402  03-11 (F1): la regla «insert PEGADO, nunca un hueco > 80 px» vive acá (insert_cerca = alarma)
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

W, H = 1080, 1920
SAFE_TOP = Z.BORDE_SUP              # 22-10 (T1): zona segura FUERA; el borde de arriba es y=0 (el PG tenía 230)
BAJO_MAX = Z.BORDE_INF              # 22-10 (T1): el borde de abajo es y=1920 (el PG tenía 1890)
GAP_ABAJO = Z.INSERT_GAP_ABAJO      # pegado al cuello / sub
GAP_ARRIBA = Z.INSERT_GAP_ARRIBA    # pegado al pelo (MARGEN de insert_recuadro)
GAP_CARTEL = Z.INSERT_GAP_CARTEL
NOMBRE_CACHE = "_cabeza_cuello.json"
CACHE_V = 2                         # 16-11: v2 = cuello con la caja YuNet (zonas.cuello_con_cara); las medidas viejas (sin «v») no se reusan


def _cache_leer(edit, desde, hasta):
    p = Path(edit) / NOMBRE_CACHE if edit else None
    if not p or not p.exists():
        return None
    try:
        d = json.loads(p.read_text(encoding="utf8"))
    except Exception:  # noqa: BLE001
        return None
    for r in d.get("tramos", []):
        if r.get("v", 1) >= CACHE_V and r["desde"] <= desde + 1e-6 and hasta <= r["hasta"] + 1e-6:
            return r
    return None


def _cache_guardar(edit, rec):
    if not edit or not Path(edit).exists():
        return
    p = Path(edit) / NOMBRE_CACHE
    d = {"tramos": []}
    if p.exists():
        try:
            d = json.loads(p.read_text(encoding="utf8"))
        except Exception:  # noqa: BLE001
            pass
    d["tramos"] = [r for r in d.get("tramos", []) if not (r["desde"] == rec["desde"] and r["hasta"] == rec["hasta"])] + [rec]
    try:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
    except OSError:          # carpeta de sólo lectura (calibración sobre entregadas / candado del playground): no pasa nada
        pass


def medir_persona(base, desde, hasta, edit=None, paso=0.25, usar_cache=True):
    """{'desde','hasta','top','cuello','x0','x1','muestras'} (px de 1920) de la persona más grande en el tramo; None si no se ve."""
    if usar_cache:
        r = _cache_leer(edit, desde, hasta)
        if r:
            return r
    import cv2
    import numpy as np
    from PIL import Image
    from rembg import new_session, remove
    from sub_vs_cabeza_pip import cabeza_cuello, leer_video
    ses = new_session("isnet-general-use")
    n = max(1, int(round((hasta - desde) / paso)))
    V = leer_video(str(base), W, H, desde, paso, n)
    det = Z.detector_caras()      # 16-11 (HERRAMIENTA E): el fondo del cuello = el MÁS BAJO entre los hombros de rembg y la caja YuNet (zonas.cuello_con_cara)
    tops, cuellos, x0s, x1s = [], [], [], []
    for fr in V:
        fr540 = np.array(Image.fromarray(fr).resize((540, 960)))
        alfa = np.array(remove(Image.fromarray(fr).resize((540, 960)), session=ses, only_mask=True))
        nlab, lab, st, _ = cv2.connectedComponentsWithStats((alfa > 128).astype(np.uint8))
        if nlab < 2:
            continue
        c = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        if st[c, cv2.CC_STAT_AREA] < 15000:
            continue
        cc = cabeza_cuello(np.where(lab == c, 255, 0).astype(np.uint8))
        if cc is None:
            continue
        x0, y0, x1, y1 = (int(v) * 2 for v in cc)
        caras = [f for f in Z.caras_grandes(det, fr540) if x0 - 20 <= (f[0] + f[2]) / 2 <= x1 + 20 and y0 - 20 <= (f[1] + f[3]) / 2 <= y1]
        y1 = Z.cuello_con_cara(y1, caras)
        tops.append(y0); cuellos.append(y1); x0s.append(x0); x1s.append(x1)
    if not tops:
        return None
    rec = {"desde": desde, "hasta": hasta, "top": int(min(tops)), "cuello": int(max(cuellos)), "x0": int(min(x0s)),
           "x1": int(max(x1s)), "muestras": len(tops), "v": CACHE_V}
    _cache_guardar(edit, rec)
    return rec


def sub_en_tramo(base, desde, hasta):
    """(top, bottom) del sub en el tramo, o None (sin ASS u oculto). 17-11 (XC prueba integral, H77 ad1 30,3 s): también el sub PEGADO
    a la cabeza con el tope sobre la mitad (`mitad_abajo=False`): antes daba None y la burbuja de cartel_chat quedó debajo del sub;
    zonas.insert_pegado sólo lo usa si su fondo pasa el cuello (un sub arriba de la cabeza no cambia nada)."""
    try:
        from texto_pantalla import subs_reales
        r = subs_reales(str(base), None, desde, hasta, mitad_abajo=False)
    except Exception:  # noqa: BLE001
        return None
    if not r or r[0] >= H:
        return None
    return r


def cartel_abajo(edit):
    """Fondo (y+alto) del cartel de `final_txt.json`, o None."""
    p = Path(edit) / "final_txt.json" if edit else None
    if not p or not p.exists():
        return None
    try:
        d = json.loads(p.read_text(encoding="utf8"))
        ls = d if isinstance(d, list) else [d]
        fondos = [int(x["y"]) + int(x["alto"]) for x in ls if isinstance(x, dict) and "y" in x and "alto" in x and int(x["y"]) < 960]
        return max(fondos) if fondos else None
    except Exception:  # noqa: BLE001
        return None


def decidir(base, desde, hasta, alto, modo="auto", edit=None):
    """(y | None, info). `modo`: abajo | arriba | auto. None = no entra (el que llama sale con 2 → full breve)."""
    edit = edit or Path(base).parent
    per = medir_persona(base, desde, hasta, edit)
    info = {"modo": modo}
    if per is None:
        info["error"] = "no se ve la persona en el tramo"
        return None, info
    sb = sub_en_tramo(base, desde, hasta)
    cart = cartel_abajo(edit)
    y, zi = Z.insert_pegado(per["top"], per["cuello"], alto, sb, cart, modo)
    info.update(pelo=per["top"], cuello=per["cuello"], sub=sb, cartel_fondo=cart, **zi)
    if y is not None:
        # 03-11 (F1): la MISMA medida que la alarma insert_cerca (hueco contra lo más cercano de cabeza+cuello / sub / cartel)
        obst = {"cabeza+cuello": (per["top"], per["cuello"])}
        if sb:
            obst["sub"] = tuple(sb)
        if cart:
            obst["cartel"] = (0, cart)
        k, hueco = Z.insert_hueco(y, alto, obst)
        info["hueco"], info["mas_cerca"] = hueco, k
        if hueco > Z.INSERT_HUECO_MAX:
            info["error"] = f"hueco {hueco} px a {k} > {Z.INSERT_HUECO_MAX}: no queda pegado"
            y = None
    info["y"] = y
    return y, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--desde", type=float, required=True)
    ap.add_argument("--hasta", type=float, required=True)
    ap.add_argument("--alto", type=int, default=410)
    ap.add_argument("--pegado", choices=("auto", "abajo", "arriba"), default="auto")
    a = ap.parse_args()
    y, info = decidir(a.base, a.desde, a.hasta, a.alto, a.pegado)
    print(json.dumps(info, ensure_ascii=False, default=str))
    return 0 if y is not None else 2


if __name__ == "__main__":
    sys.exit(main())
