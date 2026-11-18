# -*- coding: utf-8 -*-
"""ocultar_sub_huerfano.py — GATE del cierre (19-10, FINDEANO v4): todo intervalo de `job.ocultar_sub` debe coincidir con un texto en pantalla.

    python scripts/verificar/ocultar_sub_huerfano.py <tanda> <adN>      (rc 0 = todos con dueño · rc 1 = ROJO «ocultar_sub huérfano»)

POR QUÉ: `edit/job.json["ocultar_sub"]` = [[t0, t1], ...] apaga el subtítulo en esos tramos (lo escribe `textos_renglones.py --aplicar`
para cada cartel/renglón). Si el cartel se quita (p. ej. la leyenda legal de FINDEANO v3) y el intervalo queda, el subtítulo
desaparece SIN motivo y tapó el CTA: `subs_vs_guion` no lo ve (el guión se cumple en el audio) y ningún gate lo detectaba.
«Dueño» de un intervalo = alguna de estas ventanas lo toca (solape > 0,10 s):
  · `cartel[]` de `_edicion.json[adN]` (`--desde/--hasta` en opts, o `desde/hasta`) y `rotulos[]`
  · presets (`edit/_remotion/presets_meta.json`) y eventos del `master.ass` que NO son subtítulo (estilos Preset/Cartel…)
  · cards (`<pieza>/cards/cards.json`: t0/t1 o desde/hasta) e inserts (`edit/_insert_oido.json`, `edit/split.json` con clip arriba)
  · pasos VISUALES de `post_fx` (presencia «video» del registro: overlay_card de las claves XC, insert_recuadro…; 17-11) y, antes
    de fx, las claves XC de texto dinámico (tachado/subrayado/contador: `claves_xc.ventanas_marca`)
Excepción explícita (intervalo que debe ocultarse sin texto): `_edicion.json[adN]["ocultar_sub_ok"] = [[t0, t1], ...]`.
Pieza sin `ocultar_sub` = no aplica (rc 0).
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
TOL = 0.10          # solape mínimo (s) para que un texto "sea el dueño" del intervalo
ESTILOS_SUB = {"Sub", "KCaja", "Caja"}


def _dlx(n, estricto=False):
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _ass_t(x):
    h, m, s = x.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def ventanas(tanda, ad):
    """[(t0, t1, etiqueta)] en segundos de TODO lo que justifica tapar el sub."""
    v = []
    edit = tanda / ad / "edit"
    try:
        pieza = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8")).get(ad, {})
    except Exception:  # noqa: BLE001
        pieza = {}
    cv = pieza.get("cartel")
    for c in (cv if isinstance(cv, list) else ([{"texto": cv, "opts": pieza.get("cartel_opts", "")}] if cv else [])):
        o = str(c.get("opts", ""))
        d = re.search(r"--desde\s+([\d.]+)", o)
        h = re.search(r"--hasta\s+([\d.]+)", o)
        d = _num(d.group(1)) if d else _num(c.get("desde"))
        h = _num(h.group(1)) if h else _num(c.get("hasta"))
        if d is not None and h is not None:
            v.append((d, h, f"cartel «{str(c.get('texto'))[:24]}»"))
    for r in pieza.get("rotulos") or []:
        d, h = _num(r.get("desde")), _num(r.get("hasta"))
        if d is not None and h is not None:
            v.append((d, h, f"rótulo «{str(r.get('texto'))[:24]}»"))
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
                        v.append((float(t0), float(t1), f"preset {e.get('preset')}"))
            except Exception:  # noqa: BLE001
                pass
            break
    ass = edit / "master.ass"
    if ass.exists():
        for ln in ass.read_text(encoding="utf-8", errors="ignore").splitlines():
            if ln.startswith("Dialogue:"):
                p = ln[9:].split(",", 8)
                if len(p) >= 9 and p[3] not in ESTILOS_SUB and p[3] != "Default" and re.sub(r"\{[^}]*\}", "", p[8]).strip():
                    v.append((_ass_t(p[1]), _ass_t(p[2]), f"ass {p[3]}"))
    cj = tanda / ad / "cards" / "cards.json"
    if cj.exists():
        try:
            cj_ = json.loads(cj.read_text(encoding="utf-8"))
            for c in (cj_ if isinstance(cj_, list) else cj_.get("cards", [])):
                d = _num(c.get("t0", c.get("desde")))
                h = _num(c.get("t1", c.get("hasta")))
                if d is not None and h is not None:
                    v.append((d, h, "card"))
        except Exception:  # noqa: BLE001
            pass
    io = edit / "_insert_oido.json"
    if io.exists():
        try:
            j = json.loads(io.read_text(encoding="utf-8"))
            v.append((float(j["desde"]), float(j["hasta"]), "insert oído"))
        except Exception:  # noqa: BLE001
            pass
    # 17-11 (XC consolidación, fix 4): los pasos VISUALES de `post_fx` (presencia «video» del registro: overlay_card de tachado/
    # subrayado/stickers/contador, insert_recuadro, insert_oido) también son dueños; los de sonido (tinnitus) no tapan el sub.
    pf = pieza.get("post_fx") or []
    if pf:
        try:
            F = json.loads((Path(__file__).resolve().parents[1] / "comun" / "decisiones" / "post_fx.json").read_text(encoding="utf-8"))["post_fx"]
            for p in pf:
                spec = F["pasos"].get(p.get("paso")) if isinstance(p, dict) else None
                ks = (spec or {}).get("ventana") or []
                if (spec or {}).get("presencia", {}).get("tipo") == "video" and len(ks) == 2 and all(k in p for k in ks):
                    v.append((float(p[ks[0]]), float(p[ks[1]]), f"post_fx {p['paso']}" + (f" ({p['_de']})" if p.get("_de") else "")))
        except Exception as e:  # noqa: BLE001
            print(f"ocultar_sub_huerfano {ad}: ⚠ post_fx ilegible ({e}): sus pasos no cuentan como dueños")
    # 17-11 (prueba integral XC): las claves `tachado`/`subrayado`/`contador` (texto dinámico) escriben su ocultar_sub en el paso subs
    # y su overlay_card recién se sincroniza en fx → en la etapa texto la CLAVE es la dueña. Ventana = la de editar
    # (claves_xc.ventanas_marca), sin margen.
    if pieza.get("tachado") or pieza.get("subrayado") or pieza.get("contador"):
        try:
            _c = Path(__file__).resolve().parents[1] / "comun"
            if str(_c) not in sys.path:
                sys.path.append(str(_c))
            import claves_xc as _XC
            for a_, b_ in _XC.ventanas_marca(edit, pieza, lambda d: d, (0.0, 0.0, "s")):
                v.append((float(a_), float(b_), "tachado/subrayado/contador (clave XC)"))
        except Exception as e:  # noqa: BLE001
            print(f"ocultar_sub_huerfano {ad}: ⚠ tachado/subrayado/contador ilegible ({e}): no cuentan como dueños")
    _oks = pieza.get("ocultar_sub_ok") or []
    if not (isinstance(_oks, list) and all(isinstance(o_, (list, tuple)) and len(o_) == 2 and _num(o_[0]) is not None
                                           and _num(o_[1]) is not None for o_ in _oks)):
        print(f"ocultar_sub_huerfano {ad}: ROJO - `ocultar_sub_ok` en _edicion.json[{ad!r}] debe ser una lista [[t0, t1], …] "
              f"de segundos, p. ej. [[3.0, 4.2]] (hay {_oks!r})")
        sys.exit(1)
    for ok in _oks:
        v.append((float(ok[0]), float(ok[1]), "ocultar_sub_ok (declarado)"))
    return v


def medir(tanda, ad):
    jp = tanda / ad / "edit" / "job.json"
    if not jp.exists():
        return None
    ocultos = [(float(a), float(b)) for a, b in (json.loads(jp.read_text(encoding="utf-8")).get("ocultar_sub") or [])]
    if not ocultos:
        return []
    vent = ventanas(tanda, ad)
    huerfanos = []
    for a, b in ocultos:
        dueños = [et for d, h, et in vent if min(b, h) - max(a, d) > TOL]
        if not dueños:
            huerfanos.append((a, b))
    return ocultos, huerfanos


def main():
    pos = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(pos) < 2:
        sys.exit(__doc__)
    tanda = Path(pos[0]) if Path(pos[0]).is_absolute() else _dlx(pos[0], True)
    if not (tanda / "_edicion.json").exists() and (DL / "FOUNDER" / pos[0]).exists():
        tanda = DL / "FOUNDER" / pos[0]
    ad = pos[1]
    r = medir(tanda, ad)
    if r is None or r == []:
        print(f"ocultar_sub_huerfano {tanda.name}/{ad}: no aplica (sin job.json u `ocultar_sub` vacío)")
        return 0
    ocultos, huerf = r
    print(f"ocultar_sub_huerfano {tanda.name}/{ad}: {len(ocultos)} intervalo(s) · {len(huerf)} huérfano(s)")
    for a, b in huerf:
        print(f"   ROJO ocultar_sub huérfano [{a:.2f}, {b:.2f}] s: ningún cartel / rótulo / preset / card / insert lo justifica "
              f"(quitá el intervalo de edit/job.json['ocultar_sub'] o declaralo en _edicion.json[{ad!r}]['ocultar_sub_ok'])")
    return 1 if huerf else 0


if __name__ == "__main__":
    sys.exit(main())
