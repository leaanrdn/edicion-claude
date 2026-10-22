"""pip_estandar.py — tamaño ESTÁNDAR del pip croma de esquina achicado (Leandro 12-10: ~45 % del alto del encuadre
9:16; antes 10-10: 33 %). UNA sola fuente para los que componen el pip y los que miden su caja.

compose.json:
  pips[] (marco_pip.py)          : `"alto": 0.33` (fracción del alto 1920, o px si > 1) · `"ancho"` en px pisa al
                                   alto (piezas viejas) · sin ninguno de los dos = el ESTÁNDAR (0.33 → 634 px)
  pip {} (hook_pip_founder.py)   : `"alto": 0.33` · `"ancho"` = fracción del ancho 1080 (viejo) · sin ninguno =
                                   0.55 del ancho (17 piezas R1/R2-GON lo usan así; NO se cambia en silencio)
El ancho sale del alto con la proporción del recorte (cw/ch), siempre par.
"""
W, H = 1080, 1920
ALTO = 0.45                     # fracción del alto del encuadre 9:16 → 864 px (Leandro 12-10: «aprox 45 %
                                # *NUEVO ESTANDAR*; si es tapado por el subtítulo achica un poco hasta que no lo tape»;
                                # antes 0.33 → 634 px). Si el sub lo tapa: `"alto"` menor en el item, de a 0.02, hasta
                                # que `sub_vs_cabeza_pip` dé verde — nunca menos de 0.38 sin decirlo.


def _par(v):
    return int(round(v / 2)) * 2


def alto_px(a, H=H):
    return _par(a * H if a <= 1 else a)


def pips_ancho(p, cw, ch, H=H):
    """Ancho en px de un item de compose.json["pips"] (crop de cw×ch)."""
    if p.get("ancho"):
        return int(p["ancho"])
    return _par(alto_px(p.get("alto", ALTO), H) * cw / max(1, ch))


def hook_pip_tam(P, cw, ch, W=W, H=H):
    """(pw, ph) del pip de hook_pip_founder.py (compose.json["pip"], crop de cw×ch)."""
    if "alto" in P and "ancho" not in P:
        ph = alto_px(P["alto"], H)
        return _par(ph * cw / max(1, ch)), ph
    pw = int(W * P.get("ancho", 0.55)) // 2 * 2
    return pw, int(ch * pw / cw) // 2 * 2
