# -*- coding: utf-8 -*-
"""tanda_nombre.py — UN solo lugar que resuelve el NOMBRE de una renovada (Leandro 16-10).

Desde 16-10 las renovadas se nombran por su H<NN> (el número que trae la carpeta/zip de Gonza): carpeta
`Downloads/H29/`, `guiones/H29/`, archivos `MENTRA-H29-PRODUCCION.pdf`, `mentra-h29-*.md`, `_bloques-h29.json`,
`costo_renovacion.py H29`, finales `FINAL CLAUDE/H29-ad1.mp4`. Las tandas viejas (R<NN>, también `R75-H19`,
`R74-H16`, `R64`…) NO se renombran y siguen valiendo: todo script acepta LOS DOS.

API (todo acepta «R76», «H29», «R76-H29», «guiones/H29/», «Downloads/R75-H19/ad1», rutas absolutas, «FOUNDER-H39»):
    resolver(x)        -> Tanda  (.tipo 'R'|'H'|'F'|'', .num int, .canon 'H29'|'R75'|'FOUNDER-H39', .alias 'R76' o None,
                                 .prefijo 'h29' (minúscula, para mentra-<prefijo>-*.md y _bloques-<prefijo>.json),
                                 .PREFIJO 'H29', .nombres [todos los nombres válidos, canon primero])
    canon(x)           -> 'H29'            (R76 -> H29 por ALIAS_R_A_H; R75 -> 'R75')
    prefijo(x)         -> 'h29'
    dl_dir(x)          -> Path de la tanda en Downloads (existente: canon, alias, o `<nombre>-*`; FOUNDER-* en Downloads/FOUNDER/);
                          si no existe ninguna, la ruta del canon (para crearla)
    guiones_dir(x)     -> Path en guiones/ (igual: `H29`, `R76`, `R75-H19`, `R76-VIERNES`…); canon si no existe
    es_tanda(x)        -> bool: ¿el texto parece el nombre de una tanda (R/H<NN>…)?
    nombre_en_texto(s) -> lista de canon hallados dentro de un texto/comando (para costos)
    final_nombre(x, pieza) -> 'H29-ad1' (nombre de entregable sin .mp4)
    mismos(a, b)       -> bool: ¿a y b son la MISMA tanda (R76 == H29)?
ALIAS_R_A_H: el R<NN> interno de preparaciones del 16-10 que pasó a llamarse por su H (R76 = H29, R77 = H30). Las filas de
costo ya escritas con «R76» se encuentran con `.nombres` (canon + alias). Para sumar un alias, una línea acá.
"""
import re
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent                      # C:/Users/user/Downloads
GUIONES = EDIC / "guiones"

ALIAS_R_A_H = {"R76": "H29", "R77": "H30",
               # 06-11: réplicas de Lean (artifact de Gonza) — Leandro «continua titulandolos con H, no R»
               "R78": "H70", "R79": "H71", "R80": "H72", "R81": "H73"}
ALIAS_H_A_R = {v: k for k, v in ALIAS_R_A_H.items()}

_PAT = re.compile(r"(?<![A-Za-z0-9])(FOUNDER-)?([RH])(\d{1,3})(?![0-9])", re.I)


class Tanda:
    def __init__(self, tipo, num, founder=False):
        self.tipo, self.num, self.founder = tipo, num, founder
        base = f"{tipo}{num}"
        self.nombre = ("FOUNDER-" if founder else "") + base
        if founder:
            self.canon, self.alias = self.nombre, None
        elif base in ALIAS_R_A_H:
            self.canon, self.alias = ALIAS_R_A_H[base], base
        else:
            self.canon, self.alias = base, ALIAS_H_A_R.get(base)

    @property
    def prefijo(self):
        return self.canon.lower().replace("founder-", "")

    @property
    def PREFIJO(self):
        return self.prefijo.upper()

    @property
    def nombres(self):
        out = [self.canon]
        if self.alias:
            out.append(self.alias)
        return out

    def __str__(self):
        return self.canon

    def __repr__(self):
        return f"Tanda({self.canon!r}, alias={self.alias!r})"


def resolver(x):
    """Primer nombre de tanda hallado en `x` (texto o ruta). None si no hay."""
    s = str(x).replace("\\", "/")
    # se mira primero el componente que cuelga de guiones/ o Downloads/ (para no tomar `R75` de `R75-H19` como H19)
    comps = [c for c in s.split("/") if c]
    orden = []
    for i, c in enumerate(comps):
        if c.lower() in ("guiones", "downloads", "founder") and i + 1 < len(comps):
            orden.append(comps[i + 1])
    orden += comps[::-1] if not orden else []
    orden += [s]
    for c in orden:
        m = _PAT.match(c) or _PAT.search(c)
        if m:
            fo = bool(m.group(1)) or c.upper().startswith("FOUNDER-")
            t = m.group(2).upper()
            # `R75-H19`: el nombre de la tanda es el PRIMER token (R75); `H19` es su etiqueta de Gonza
            return Tanda(t, int(m.group(3)), founder=fo)
    return None


def canon(x):
    t = resolver(x)
    return t.canon if t else str(x)


def prefijo(x):
    t = resolver(x)
    return t.prefijo if t else str(x).lower()


def es_tanda(x):
    return resolver(x) is not None and bool(re.match(r"^(FOUNDER-)?[RH]\d{1,3}\b", Path(str(x)).name, re.I))


def _buscar(base, t, founder_sub=None, literal=None):
    bases = [base]
    if t.founder:
        bases = [base / "FOUNDER", base]
    # (24-10) el nombre COMPLETO pedido manda: «FOUNDER-H60-RENOVADA-7» se recortaba a FOUNDER-H60 y caía en el
    # primero por orden alfabético (FOUNDER-H60-RENOVADA-4 = H59) → un editor reescribió el job de otra tanda.
    if literal:
        for b in bases:
            if (b / literal).is_dir():
                return b / literal
    for b in bases:
        for n in t.nombres:
            p = b / n
            if p.is_dir():
                return p
        for n in t.nombres:                      # `R75` -> `R75-H19`, `R76` -> `R76-VIERNES`
            if b.is_dir():
                hall = sorted(d for d in b.iterdir() if d.is_dir() and re.match(rf"^{re.escape(n)}(-|$)", d.name, re.I))
                hall = [d for d in hall if not re.search(r"-(CRUDOS|10S)$", d.name, re.I)] or hall
                if hall:
                    return hall[0]
    return None


def dl_dir(x):
    t = resolver(x)
    if not t:
        p = Path(str(x))
        return p if p.is_absolute() else DL / str(x)
    p = Path(str(x))
    if p.is_absolute() and p.is_dir() and re.match(r"^(FOUNDER-)?[RH]\d", p.name, re.I):
        return p
    return _buscar(DL, t, literal=p.name) or ((DL / "FOUNDER" / t.canon) if t.founder else DL / t.canon)


def dl_o(x, estricto=False):
    """16-10: carpeta de trabajo de `x` (nombre corto `H29`, completo `H29-REF`, viejo `R76`, ruta). Reemplaza el `DL / x` a mano:
    el literal si existe; si no, el resolvedor (que busca tambien en Downloads/FOUNDER/ y acepta el TIPO en el nombre).
    estricto=True: si no la encuentra, corta con error claro (rc 1) en vez de devolver una ruta inexistente
    (nunca crear `Downloads/<nombre corto>` ni dar un gate en verde sobre una carpeta que no esta)."""
    p = Path(str(x))
    if p.is_absolute() or (DL / str(x)).is_dir():
        r = p if p.is_absolute() else DL / str(x)
    else:
        r = dl_dir(x)
    if estricto and not r.is_dir():
        raise SystemExit(f"!! no encuentro la carpeta de la tanda «{x}» (buscada en Downloads/ y Downloads/FOUNDER/): {r}")
    return r


def guiones_dir(x):
    t = resolver(x)
    if not t:
        return GUIONES / str(x)
    p = Path(str(x))
    if p.is_absolute() and p.is_dir() and p.parent.name.lower() == "guiones":
        return p
    return _buscar(GUIONES, t, literal=p.name.rstrip("/")) or GUIONES / t.canon


def nombre_en_texto(s):
    """canon de cada tanda nombrada en un texto (comando, pedido), sin repetir y en orden."""
    out = []
    for m in _PAT.finditer(str(s)):
        if m.group(1):
            continue
        t = Tanda(m.group(2).upper(), int(m.group(3)))
        if t.canon not in out:
            out.append(t.canon)
    return out


def final_nombre(x, pieza):
    return f"{canon(x)}-{pieza}"


def mismos(a, b):
    ta, tb = resolver(a), resolver(b)
    return bool(ta and tb and ta.canon == tb.canon)


def _cargar_alias_carpeta():
    """{carpeta: H que usa Leandro}: las notas de RENOVADAS-REGISTRO.json «proyecto en disco = FOUNDER-H59-RENOVADA-3*»
    (FOUNDER-H59-RENOVADA-3 es la H54). Si el json falta o cambia, queda el respaldo escrito a mano (nunca falla)."""
    out = {"FOUNDER-H59-RENOVADA-3": "H54", "FOUNDER-H60-RENOVADA-4": "H59"}
    try:
        import json
        reg = json.loads((EDIC / "RENOVADAS-REGISTRO.json").read_text(encoding="utf-8")).get("renovadas", {})
        for h, v in reg.items():
            m = re.search(r"en disco\s*=\s*(FOUNDER-[A-Z0-9-]*?)\*?(?:\s|$|[·.,;)])", str(v.get("nota", "")))
            if m:
                out[m.group(1).rstrip("-")] = h
    except Exception:
        pass
    return out


ALIAS_CARPETA = _cargar_alias_carpeta()


def alias_carpeta(x):
    """H que usa Leandro para una carpeta con alias (FOUNDER-H60-RENOVADA-4 -> H59); None si no tiene."""
    n = Path(str(x).replace("\\", "/")).name
    return ALIAS_CARPETA.get(re.sub(r"-(CRUDOS|10S)$", "", n, flags=re.I))


def clave_exacta(x):
    """Nombre LITERAL de la carpeta de la tanda (sin recortar «-RENOVADA-N»). `x` = nombre de carpeta o ruta existente.
    Nombre corto que matchea varias carpetas («FOUNDER-H60», «H60») o ninguna -> None (el medidor pide --desde/--hasta)."""
    p = Path(str(x))
    if p.is_absolute() and p.is_dir():
        return p.name
    n = p.name
    bases = [DL, DL / "FOUNDER"]
    for b in bases:
        if (b / n).is_dir():
            return n
    hall = set()
    for b in bases:
        if b.is_dir():
            hall |= {d.name for d in b.iterdir()
                     if d.is_dir() and re.match(rf"^{re.escape(n)}-", d.name, re.I) and not re.search(r"-(CRUDOS|10S)$", d.name, re.I)}
    return hall.pop() if len(hall) == 1 else None


_COMP_TANDA = re.compile(r"^(FOUNDER-)?[RH]\d{1,3}(?:-|$)", re.I)


def tanda_de_rutas(rutas):
    """(24-10) Tanda a la que pertenecen las rutas/textos de los argumentos de un script, o None. Sólo cuenta un
    COMPONENTE de ruta que ARRANCA como tanda (`H19`, `R75-H19`, `FOUNDER-H61-RENOVADA-5`): un `h12` suelto en un
    nombre de temporal no es una tanda. FOUNDER devuelve el nombre literal de la carpeta (sin `-CRUDOS`/`-10S`) para no
    juntar RENOVADA-4 con RENOVADA-7; el resto, el canon (`R76` -> `H29`). Sin disco: sólo mira el texto."""
    for x in rutas:
        for c in [c for c in str(x).replace("\\", "/").split("/") if c]:
            if _COMP_TANDA.match(c):
                t = resolver(c)
                if t:
                    return re.sub(r"-(CRUDOS|10S)$", "", c, flags=re.I).upper() if t.founder else t.canon
    return None


def fijar_tanda_pedido(valor, rutas):
    """(24-10) Deja en MENTRA_TANDA la tanda de un pedido a Gemini (la lee `gemini.registrar`): `--tanda` explícita
    > la que ya traía el entorno (un script padre) > deducida de `rutas` > «SIN-TANDA» (avisa por stderr UNA vez y el
    hijo ya hereda el valor). Nunca falla ni corta: la tanda es sólo contabilidad. -> el valor fijado."""
    import os
    import sys
    if valor and str(valor).strip():
        os.environ["MENTRA_TANDA"] = str(valor).strip()
    elif not os.environ.get("MENTRA_TANDA", "").strip():
        try:
            t = tanda_de_rutas([Path(r).resolve() for r in rutas])
        except Exception:
            t = None
        if not t:
            print("   (sin tanda: no se pudo deducir de las rutas → se registra «SIN-TANDA»; "
                  "pasala con --tanda <H29|FOUNDER-H61-RENOVADA-5>)", file=sys.stderr)
        os.environ["MENTRA_TANDA"] = t or "SIN-TANDA"
    return os.environ["MENTRA_TANDA"]


if __name__ == "__main__":
    import sys
    for a in sys.argv[1:] or ["R76", "H29", "R76-H29", "R75", "guiones/H29/", "FOUNDER-H35"]:
        t = resolver(a)
        print(a, "->", repr(t), "| dl:", dl_dir(a), "| guiones:", guiones_dir(a), "| prefijo:", prefijo(a))
