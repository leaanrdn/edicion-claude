# -*- coding: utf-8 -*-
"""auditar_reglas_tanda.py — AUDITORÍA de piezas YA ENTREGADAS contra las reglas vigentes (22-10 noche, Leandro: «también
pueden haber otros problemas, así que revisá con los nuevos problemas»). Sólo LEE: no toca config ni videos.

    python scripts/verificar/auditar_reglas_tanda.py <proy> [adN ...] [--hilos 3] [--md salida.md]
    (<proy> relativo a Downloads o absoluto; sin piezas = todas las adN con edit/final_txt.mp4 o edit/final.mp4)

Por qué existe: los gates nuevos del cierre (`cartel_caracteres`, `cartel_contraste`) sólo corren en piezas NUEVAS, y varias
reglas del 22-10 viven en la CONFIG, no en el video (fases, fundido, posición a mano, animación según el modo). Para rehacer una
pieza vieja con TODO lo de su fila hace falta la lista completa ANTES de lanzar el editor (la ficha la arregla de una vez).

QUÉ MIRA
  · gates del cierre, corridos DIRECTO (sin la marca de pieza nueva): cartel_caracteres · cartel_contraste · cartel_centro_hueco ·
    cartel_lado_aire · cartel_hook_una_altura · interlineado_cartel · texto_min_vs_sub · sub_vs_texto · sub_un_renglon ·
    karaoke_vs_kbold.
  · config (`_edicion.json` + `edit/job.json` + `edit/split.json`): cartel en FASES · FUNDIDO (cartel o sub) · posición/tamaño A MANO
    (--pelo, --base-y, --ancho-pct = LEGADO desde 28-10, --fs) · color de acento > 1 (cartel incluido) · zona segura (1460/230) · animación del
    sub según el MODO (apertura sube/pop sólo en palabra por encuadre; FOUNDER sin karaoke/k-bold) · palabra por encuadre o
    Instrument Serif en CHICO · sub a altura FIJA (`mv` sin `mv_zonas`: no pegado a cabeza+cuello) · split al arranque: cartel
    sobre la costura · texto eventual (preset) con caja.
Salida: tabla pieza × problema (markdown) + detalle por pieza.
"""
import argparse
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = EDIC.parent
SYS_PY = Path(r"C:\Program Files\Python312\python.exe")
SYS_PY = SYS_PY if SYS_PY.exists() else Path(sys.executable)
VOZ_PY = EDIC / ".venv-voz" / "Scripts" / "python.exe"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
GATES = [("cartel_caracteres", SYS_PY, ["--json"]), ("cartel_contraste", SYS_PY, ["--json"]),
         ("cartel_centro_hueco", VOZ_PY, []), ("cartel_lado_aire", VOZ_PY, []), ("cartel_hook_una_altura", SYS_PY, []),
         ("interlineado_cartel", SYS_PY, []), ("texto_min_vs_sub", SYS_PY, []), ("sub_vs_texto", SYS_PY, []),
         ("sub_un_renglon", SYS_PY, []), ("karaoke_vs_kbold", SYS_PY, [])]
BLANCOS = {"#FFFFFF", "#FFF", "BLANCO", "WHITE", "&HFFFFFF"}


def correr(py, script, args, tope=480):
    try:
        r = subprocess.run([str(py), str(script)] + args, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=tope, creationflags=NO_WINDOW)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, "COLGADO"


def _ultima(texto):
    ls = [x.strip() for x in texto.strip().splitlines() if x.strip() and "WARN" not in x and not x.startswith("[")]
    rojas = [x for x in ls if "ROJO" in x or x.startswith("!!")]
    return " · ".join(rojas[-2:])[:260] if rojas else (ls[-1][:220] if ls else "")


def gates(tdir, pieza):
    out = []
    for nom, py, extra in GATES:
        sc = AQUI / f"{nom}.py"
        if not sc.exists():
            continue
        rc, tx = correr(py, sc, [str(tdir), pieza] + extra)
        if rc == 0:
            continue
        if extra == ["--json"]:
            try:
                d = json.loads(tx[tx.find("{"):])
                for r in d.get("textos", []):
                    if nom == "cartel_caracteres":
                        for x in r.get("rojos") or []:
                            out.append((nom, x.split("→")[0].strip()[:150]))
                    elif r.get("rojo"):
                        malas = [f for f in r["filas"] if f.startswith("!!")]
                        out.append((nom, f"«{r['texto'][:30]}» " + " · ".join(m[2:].strip()[:60] for m in malas[:2])))
                continue
            except Exception:  # noqa: BLE001
                pass
        out.append((nom, ("ERROR " if "Traceback" in tx else "") + _ultima(tx)))
    return out


def _cfg(tdir, pieza):
    try:
        ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}
    return {**(ed.get("_default") or {}), **(ed.get(pieza) or {})}


sys.path.insert(0, str(EDIC / "scripts"))
from comun import decisiones as _D  # noqa: E402  (capas y mínimo: scripts/comun/decisiones/sub_chico.json; ancho: cartel_ancho.json)
CAPAS_DENSAS = tuple(_D.valor("sub_chico", "capas_densas"))


def chico_declarado(c, tdir, pieza):
    """§15b (Leandro 24-10): el sub CHICO en PALABRA POR ENCUADRE se permite SÓLO con una capa gráfica DENSA declarada:
    `_edicion.json[<pieza>].sub_chico_capa_densa = {"capas": ["cartel","card","placa","inserts"] (≥2 a la vez), "motivo": "…"}`.
    Lo verificable se corrobora (cartel -> la pieza lleva `cartel`; card -> existe `<pieza>/cards/cards.json`).
    -> (True, "") si vale, (False, motivo del rechazo) si no."""
    d = c.get("sub_chico_capa_densa")
    if not isinstance(d, dict):
        return False, "sin `sub_chico_capa_densa` declarada"
    capas = [str(x).lower() for x in (d.get("capas") or [])]
    capas = [x for x in capas if x in CAPAS_DENSAS]
    minimo = _D.valor("sub_chico", "minimo_capas")
    if len(set(capas)) < minimo:
        return False, f"capa densa = al menos {minimo} capas a la vez entre " + "/".join(CAPAS_DENSAS)
    if not str(d.get("motivo", "")).strip():
        return False, "falta el motivo"
    if "cartel" in capas and not _carteles(c):
        return False, "declara cartel pero la pieza no lleva"
    if "card" in capas and not (Path(tdir) / pieza / "cards" / "cards.json").exists():
        return False, "declara card pero no hay cards/cards.json"
    return True, ""


def _carteles(c):
    v = c.get("cartel")
    if isinstance(v, str):
        return [{"texto": v, "opts": c.get("cartel_opts") or ""}]
    return [x for x in (v or []) if isinstance(x, dict)]


def _num(opts, flag):
    m = re.search(rf"{re.escape(flag)}\s+(-?[\d.]+)", opts or "")
    return float(m.group(1)) if m else None


def config(tdir, pieza, cc_json=None):
    edit = tdir / pieza / "edit"
    c = _cfg(tdir, pieza)
    try:
        job = json.loads((edit / "job.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        job = {}
    founder = "FOUNDER" in str(tdir).upper()
    p, acentos = [], set()
    for k, ca in enumerate(_carteles(c)):
        o = ca.get("opts") or ""
        tag = f"cartel{k + 1 if len(_carteles(c)) > 1 else ''}"
        if "--fases-texto" in o or (re.search(r"--fases\s+(?!no\b)\S", o)):
            p.append(f"{tag}: en FASES")
        if re.search(r"--(entrada|salida)\s+fundido", o):
            p.append(f"{tag}: FUNDIDO")
        for fl, txt in (("--pelo", "pelo a mano"), ("--base-y", "altura a mano"), ("--y", "altura a mano"),
                        ("--fs", "tamaño a mano")):
            v = _num(o, fl)
            if v is not None:
                p.append(f"{tag}: {txt} ({fl} {v:g})")
        ap = _num(o, "--ancho-pct")
        # 28-10 (H66 #71): `--ancho-pct` = camino LEGADO de texto_pantalla (apaga el tamaño por renglón y deja `--fs`/`--cap-max` sin
        # efecto: de ahí salía el rojo de cartel_caracteres). Cualquier valor > 0 se marca; 0 = el default (lo escribía cartel_auto).
        # El ancho distinto (§15c: hasta 94 % SÓLO con 1 renglón; variante COMPACTA 56 %) va por `--ancho-pct-renglon`.
        _mx = _D.valor("cartel_ancho", "pct_max_un_renglon")
        if ap:
            p.append(f"{tag}: --ancho-pct {ap:g} LEGADO (apaga el tamaño por renglón; estándar = sin él · otro ancho → "
                     f"--ancho-pct-renglon, hasta {_mx:g} % sólo con 1 renglón)")
        for col in re.findall(r'"color"\s*:\s*"([^"]+)"', o) + re.findall(r"--color\s+(\S+)", o):
            if col.upper() not in BLANCOS:
                acentos.add(col.upper())
        if re.search(r"--estilo\s+roja", o):
            acentos.add("ROJA(caja)")
        if re.search(r"\b(1460|230)\b", o):
            p.append(f"{tag}: usa zona segura (1460/230)")
    for col in [job.get("karaoke_color")] + [x.get("color") for x in (job.get("colores") or []) if isinstance(x, dict)]:
        if col and str(col).upper() not in BLANCOS:
            acentos.add(str(col).upper())
    if len(acentos) > 1:
        p.append(f"color de acento ×{len(acentos)} ({', '.join(sorted(acentos))}): máx. 1 por video")
    # ── subtítulo
    est = str(job.get("estilo", "")).lower()
    pal = est in ("palabra", "single", "1palabra")
    tipos = set()
    se = job.get("sub_entrada")
    if isinstance(se, dict):
        tipos.add(se.get("tipo", ""))
    for z in job.get("sub_entrada_zonas") or []:
        if isinstance(z, dict):
            tipos.add(z.get("tipo", ""))
        elif isinstance(z, list) and len(z) > 2:
            tipos.add(str(z[2]))
    tipos -= {"", "corte"}
    if "fundido" in tipos or "fundido" in json.dumps(job.get("sub_salida") or "", ensure_ascii=False):
        p.append("sub: FUNDIDO")
    if not pal and tipos & {"sube", "pop", "baja", "derecha", "izquierda"}:
        p.append(f"sub: apertura «{'/'.join(sorted(tipos))}» fuera de palabra por encuadre (sólo revela/revela seco/karaoke/k-bold)")
    kb = est == "5" or bool(job.get("karaoke_caja"))
    if founder and (job.get("karaoke") or kb):
        p.append("sub: karaoke/k-bold en FOUNDER")
    fuente = str(job.get("font", "")) + str(job.get("fuente", ""))
    chico = str(job.get("sub_tamano", "")).lower() == "chico" or (isinstance(job.get("sub"), (int, float)) and job["sub"] < 117)
    if pal and chico:
        ok_c, why_c = chico_declarado(c, tdir, pieza)
        if not ok_c:
            p.append(f"sub: palabra por encuadre en CHICO (va GRANDE; CHICO sólo con capa gráfica densa declarada: {why_c})")
    if "instrument" in fuente.lower() and chico:
        p.append("sub: Instrument Serif en CHICO (va GRANDE)")
    if job.get("mv") is not None and not job.get("mv_zonas"):
        p.append(f"sub: altura FIJA mv {job['mv']} (no pegado a cabeza+cuello medido)")
    if re.search(r"\b1460\b", json.dumps({k: job.get(k) for k in ("mv", "mv_zonas", "mv_hook")}, ensure_ascii=False)):
        p.append("sub: usa zona segura 1460")
    for pr in job.get("presets") or []:
        if isinstance(pr, dict) and (pr.get("caja") or "caja" in str(pr.get("estilo", "")).lower()):
            p.append("texto eventual CON caja (van sin caja)")
            break
    # ── split al arranque: cartel sobre la costura
    try:
        sp = json.loads((edit / "split.json").read_text(encoding="utf-8"))
        pl = sp.get("planos") or []
        if pl and pl[0].get("modo") == "split" and float(pl[0].get("t0", 1)) == 0.0:
            cy = int(sp.get("costura_y", 960))
            caja = None
            for r in (cc_json or {}).get("textos", []):
                if r.get("caja") and float(r.get("t0") or 0) < 0.5:
                    caja = r["caja"]
                    break
            if caja:
                yc = (caja[1] + caja[3]) / 2
                if abs(yc - cy) > 40:
                    p.append(f"SPLIT al arranque: cartel centrado en y≈{yc:.0f}, no sobre la costura (y={cy})")
            else:
                p.append("SPLIT al arranque: posición del cartel sin medir")
    except FileNotFoundError:
        pass
    except Exception as e:  # noqa: BLE001
        p.append(f"split.json ilegible ({e})")
    return p


def auditar(tdir, pieza):
    g = gates(tdir, pieza)
    rc, tx = correr(SYS_PY, AQUI / "cartel_caracteres.py", [str(tdir), pieza, "--json"])
    try:
        ccj = json.loads(tx[tx.find("{"):])
    except Exception:  # noqa: BLE001
        ccj = None
    return pieza, g, config(tdir, pieza, ccj)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proy")
    ap.add_argument("piezas", nargs="*")
    ap.add_argument("--hilos", type=int, default=3)
    ap.add_argument("--md")
    a = ap.parse_args()
    t = Path(a.proy)
    tdir = t if t.is_absolute() else DL / a.proy
    piezas = a.piezas or sorted((d.name for d in tdir.glob("ad*") if (d / "edit" / "final.mp4").exists()),
                                key=lambda s: int(re.sub(r"\D", "", s) or 0))
    with ThreadPoolExecutor(a.hilos) as ex:
        res = list(ex.map(lambda p: auditar(tdir, p), piezas))
    ls = [f"# Auditoría de reglas vigentes — {tdir.name}", "",
          "| pieza | gates en rojo | config fuera de regla |", "|---|---|---|"]
    for pieza, g, c in res:
        gg = "<br>".join(f"**{n}**: {x}" for n, x in g) or "—"
        ls.append(f"| {pieza} | {gg} | {'<br>'.join(c) or '—'} |")
    md = "\n".join(ls) + "\n"
    print(md)
    if a.md:
        Path(a.md).write_text(md, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
