# -*- coding: utf-8 -*-
"""sonido_tinnitus.py — QUÉ sonido de tinnitus suena y DESDE CUÁNDO (01-11, Leandro, H66 R4 ad4: «poné sonido de tinnitus
GRILLO desde el tramo que se nombre (si es muy poco tiempo, desde el anterior)»; 2.ª vez: la 1.ª fue H63 ad1, a mano).

    python scripts/comun/sonido_tinnitus.py --lista
    python scripts/comun/sonido_tinnitus.py --ventana <carpeta pieza> <palabra(s)> [--tramo-min 1.0] [--ocurrencia N]

Lo usan `tinnitus_en_clip.py` (y por él el paso `tinnitus` de post_fx), `presencia_capas.py` y `audio_agregado.py`:
  resolver(sonido)   nombre corto del registro (`grillo`, `4000`) o ruta a un archivo → spec {nombre, ruta, lineas_hz, bandas, fades_s,
                     loop_xfade_s, ajuste_db, legado}. Sin sonido = el default del registro («4000», el tono de siempre).
  senal(spec, n, leer)  n muestras del sonido; si la ventana es más larga que el archivo, LOOP sobre su parte estable con crossfade
                     (el empalme se elige por correlación cruzada: misma fase de la portadora y del pulso del grillo, sin clic).
  bandas(sonido)     (banda_linea_hz, banda_ref_hz) que mide presencia_capas; None = las globales de post_fx.json (el 4000).
  lineas(sonido)     Hz de las líneas del sonido (audio_agregado acepta esos tonos DENTRO de su ventana declarada).
  ventana_por_tramo(pieza_dir, palabra) → (t0, t1, info): t0 = inicio del TRAMO de sub (master.ass) donde se dice la palabra; si ese
                     tramo dura < `tramo_min_s` (1,0 s), el del tramo anterior; t1 = fin del tramo de sub de la última palabra de esa
                     oración (puntuación del guión de job.json; tope: esa palabra + 0,25 s y el final del video); mínimo 1,2 s.
⛔ Los nombres, archivos, bandas y umbrales viven en `scripts/comun/decisiones/sonidos_tinnitus.json` (con su fuente), no acá.
"""
import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
REGISTRO = EDIC / "scripts" / "comun" / "decisiones" / "sonidos_tinnitus.json"
SR = 48000
_REG = None


def registro():
    global _REG
    if _REG is None:
        _REG = json.loads(REGISTRO.read_text(encoding="utf-8"))
    return _REG


def nombres():
    return list(registro()["sonidos"])


# ─────────────────────────────────────────────────────────────────── qué sonido
def resolver(sonido=None):
    """spec del sonido (dict). ValueError si no es un nombre del registro ni un archivo que exista."""
    R = registro()
    nom = str(sonido).strip() if sonido not in (None, "") else R["default"]
    k = nom.lower()
    if k in R["sonidos"]:
        s = dict(R["sonidos"][k])
        cands = [EDIC / a for a in s["archivos"]]
        ruta = next((p for p in cands if p.exists()), cands[-1])
        s.update(nombre=k, ruta=ruta, legado=bool(s.get("legado")))
        return s
    p = Path(nom)
    cands = [p] if p.is_absolute() else [EDIC / p, EDIC / "SONIDOS" / p, EDIC / "SONIDOS" / "sonido tinnitus" / p, Path.cwd() / p]
    ruta = next((c for c in cands if c.is_file()), None)
    if ruta is None:
        raise ValueError(f"sonido «{nom}»: no es uno de {', '.join(nombres())} ni un archivo que exista")
    d = R["sonidos"][R["default"]]
    return {"nombre": str(ruta), "ruta": ruta, "lineas_hz": None, "bandas": None, "fades_s": d["fades_s"],
            "loop_xfade_s": d["loop_xfade_s"], "ajuste_db": 0, "legado": False, "archivo_suelto": True}


def leer(ruta, ch, sr=SR):
    """El archivo entero, float32 (n, ch) a `sr`."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-vn", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True)
    if r.returncode or not r.stdout:
        raise ValueError(f"no pude leer el sonido {ruta}")
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, ch).copy()


def nucleo(x, sr=SR, ventana_s=0.25, caida_db=3.0):
    """(a, b) de la parte estable: nivel medio en `ventana_s` (cubre un pulso del grillo) a ≤ `caida_db` del máximo.
    Deja afuera el fundido de entrada/salida del archivo (el 4000 sube 20 dB en sus 2 primeros s; el grillo cae en sus 0,2 s finales)."""
    m = x.mean(axis=1) if x.ndim == 2 else x
    h = 480
    k = len(m) // h
    if k < 4:
        return 0, len(m)
    p = np.square(m[:k * h]).reshape(k, h).mean(axis=1)
    w = max(1, int(ventana_s * sr / h))
    ps = np.convolve(p, np.ones(w) / w, mode="same")
    db = 10 * np.log10(ps + 1e-20)
    idx = np.flatnonzero(db >= db.max() - caida_db)
    a, b = int(idx[0]) * h, min(len(m), (int(idx[-1]) + 1) * h)
    return (a, b) if b - a >= int(0.2 * sr) else (0, len(m))


def extender(x, n, sr=SR, xfade_s=0.1, buscar_s=0.3):
    """n muestras: el archivo tal cual hasta el fin de su parte estable y después LOOP de esa parte, cada empalme con crossfade
    lineal de `xfade_s` en el desplazamiento (dentro de `buscar_s`) de máxima correlación normalizada → sin clic ni salto de pulso."""
    if len(x) >= n:
        return x[:n].copy()
    a, b = nucleo(x, sr)
    c = x[a:b]
    L = max(16, min(int(xfade_s * sr), len(c) // 4))
    S = max(0, min(int(buscar_s * sr), (len(c) - L) // 2))
    out = x[:b].copy()
    rampa = np.linspace(0.0, 1.0, L, dtype=np.float32)[:, None]
    seg = c[:S + L].mean(axis=1).astype(np.float64)
    e = np.concatenate([[0.0], np.cumsum(seg ** 2)])
    N = 1 << int(np.ceil(np.log2(len(seg) + L)))
    Fseg = np.fft.rfft(seg, N)
    while len(out) < n:
        t = out[-L:].mean(axis=1).astype(np.float64)
        num = np.fft.irfft(Fseg * np.conj(np.fft.rfft(t, N)), N)[:S + 1]
        en = e[L:S + L + 1] - e[:S + 1]
        s = int(np.argmax(num / np.sqrt(en * float(np.dot(t, t)) + 1e-20)))
        mezcla = out[-L:] * (1 - rampa) + c[s:s + L] * rampa
        out = np.concatenate([out[:-L], mezcla, c[s + L:]])
    return out[:n]


def senal(spec, n, ch, leer_legado=None, sr=SR):
    """n muestras (n, ch) del sonido. `leer_legado(ruta, dur)` = el lector de siempre de sonido_broll: con el 4000 y una ventana que
    entra en el archivo, se lee EXACTAMENTE como antes (bit a bit); sólo si no entra se completa con el loop."""
    if spec.get("legado") and leer_legado is not None:
        x = leer_legado(spec["ruta"], n / sr)
        if x is not None and len(x) >= n:
            return x[:n]
    return extender(leer(spec["ruta"], ch, sr), n, sr, float(spec.get("loop_xfade_s") or 0.1))


def _lineas_medidas(ruta, cuantas=3, frac_min=0.08):
    x = leer(ruta, 1, 22050)[:, 0]
    F = np.fft.rfftfreq(len(x), 1 / 22050)
    P = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    tot = P.sum() + 1e-20
    out = []
    for i in np.argsort(P)[::-1]:
        f = float(F[i])
        if f < 200 or any(abs(f - g) < 250 for g in out):
            continue
        if P[(F > f - 125) & (F < f + 125)].sum() / tot < frac_min:
            break
        out.append(round(f))
        if len(out) >= cuantas:
            break
    return out


def lineas(sonido=None):
    s = sonido if isinstance(sonido, dict) else resolver(sonido)
    return list(s.get("lineas_hz") or _lineas_medidas(s["ruta"]))


def bandas(sonido=None):
    """(linea_hz, ref_hz) de presencia_capas; None con el default/legado (= las globales de post_fx.json § presencia_capas)."""
    s = sonido if isinstance(sonido, dict) else resolver(sonido)
    if s.get("legado"):
        return None
    if s.get("bandas"):
        return list(s["bandas"]["linea_hz"]), list(s["bandas"]["ref_hz"])
    f = lineas(s)[0]
    return [f - 100, f + 100], [f - 500, f + 500]


# ─────────────────────────────────────────────────────────────────── desde cuándo
def pelar(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return re.sub(r"[^a-z0-9ñ]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def _ts(s):
    h, m, x = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


def tramos_ass(ass):
    """[(t0, t1, texto pelado)] de los Dialogue de master.ass, sin repetidos (las capas de sombra traen el mismo tiempo)."""
    vistos, out, nf, ev = set(), [], 10, False
    for ln in Path(ass).read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.strip().lower() == "[events]":
            ev = True
        elif ev and ln.startswith("Format:"):           # nuestros master.ass traen 9 campos (sin MarginV): el texto es el último
            nf = len(ln.split(":", 1)[1].split(","))
        if not ln.startswith("Dialogue:"):
            continue
        partes = ln.split(",", nf - 1)
        if len(partes) < nf:
            continue
        t0, t1 = round(_ts(partes[1]), 3), round(_ts(partes[2]), 3)
        txt = " ".join(pelar(w) for w in re.sub(r"\{[^}]*\}", "", partes[nf - 1]).replace("\\N", " ").split())
        if (t0, t1) in vistos or t1 <= t0:
            continue
        vistos.add((t0, t1))
        out.append((t0, t1, txt))
    return sorted(out)


def _fines_de_oracion(words, job):
    """índices de timeline.words que cierran oración (. ! ? … en el guión de cada toma, alineado palabra a palabra)."""
    fines = set()
    takes = (job or {}).get("takes") or []
    for ti, tk in enumerate(takes):
        g = tk.get("g") or tk.get("text") or ""
        toks = [(pelar(w), bool(re.search(r"[.!?…]\W*$", w))) for w in g.split()]
        toks = [t for t in toks if t[0]]
        ids = [i for i, w in enumerate(words) if w.get("take", 0) == ti]
        if not toks or not ids:
            continue
        sm = difflib.SequenceMatcher(None, [t[0] for t in toks], [pelar(words[i]["text"]) for i in ids], autojunk=False)
        for blk in sm.get_matching_blocks():
            for j in range(blk.size):
                if toks[blk.a + j][1]:
                    fines.add(ids[blk.b + j])
    return fines


def ventana_por_tramo(pieza_dir, palabra, tramo_min=None, ocurrencia=1):
    """(t0, t1, info). ValueError si la palabra no aparece o no llega al mínimo ni estirando."""
    V = registro()["ventana_por_tramo"]
    tramo_min = V["tramo_min_s"] if tramo_min is None else float(tramo_min)
    edit = Path(pieza_dir) / "edit"
    tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))
    words = tl.get("words") or []
    fin_video = float(tl.get("out_end") or (words[-1]["e"] if words else 0))
    frase = [pelar(w) for w in str(palabra).split() if pelar(w)]
    if not frase:
        raise ValueError("--desde-tramo-que-dice vacío")
    pw = [pelar(w["text"]) for w in words]
    hits = [i for i in range(len(pw) - len(frase) + 1) if all(pw[i + j].startswith(frase[j]) for j in range(len(frase)))]
    if len(hits) < ocurrencia:
        raise ValueError(f"«{palabra}» no se dice {'' if ocurrencia == 1 else f'{ocurrencia} veces '}en la pieza "
                         f"(timeline.json: {' '.join(w['text'] for w in words)[:160]}…)")
    i = hits[ocurrencia - 1]
    ws = float(words[i]["s"])
    job = json.loads((edit / "job.json").read_text(encoding="utf-8")) if (edit / "job.json").exists() else {}
    fines = _fines_de_oracion(words, job)
    k = next((j for j in range(i + len(frase) - 1, len(words)) if j in fines), None)
    if k is None:                                     # sin puntuación alineable: el primer silencio ≥ 0,155 s, o la última palabra
        k = next((j for j in range(i + len(frase) - 1, len(words) - 1) if words[j + 1]["s"] - words[j]["e"] >= 0.155), len(words) - 1)
    we = float(words[k]["e"])
    ass = edit / "master.ass"
    tr = [t for t in tramos_ass(ass) if t[1] - t[0] <= V["tramo_largo_max_s"]] if ass.exists() else []

    def tramo_de(t, w=None):
        c = [x for x in tr if x[0] - 1e-3 <= t < x[1]]
        c = [x for x in c if w and w in x[2].split()] or c
        return min(c, key=lambda x: x[1] - x[0]) if c else None

    t_ini = tramo_de(ws + 1e-3, pw[i])
    t_fin = tramo_de(we - 1e-3, pw[k])
    info = {"palabra": words[i]["text"], "t_palabra": [ws, float(words[i]["e"])], "ultima": words[k]["text"], "t_ultima_fin": we,
            "tramo": list(t_ini[:2]) if t_ini else None, "tramo_texto": t_ini[2] if t_ini else None, "anterior": False}
    t0 = t_ini[0] if t_ini else ws
    if t_ini and t_ini[1] - t_ini[0] < tramo_min - 1e-6:
        prev = [x for x in tr if x[0] < t_ini[0] - 1e-3 and x[1] >= t_ini[0] - 0.3]
        if prev:
            p = max(prev, key=lambda x: (x[0], -(x[1] - x[0])))
            t0, info["anterior"], info["tramo_anterior"], info["tramo_anterior_texto"] = p[0], True, [p[0], p[1]], p[2]
    t1 = min(t_fin[1] if t_fin else we, we + V["cola_max_s"], fin_video)
    t1 = max(t1, min(we, fin_video))
    estirado = []
    while t1 - t0 < V["minimo_s"] - 1e-6:             # mínimo 1,2 s: primero se adelanta t0 tramo a tramo, después se estira t1
        prev = [x for x in tr if x[0] < t0 - 1e-3]
        if prev:
            t0 = max(x[0] for x in prev)
            estirado.append(f"t0←{t0:g}")
            continue
        if t1 < fin_video - 1e-3:
            t1 = min(fin_video, t0 + V["minimo_s"])
            estirado.append(f"t1→{t1:g}")
            continue
        raise ValueError(f"la ventana {t0:g}-{t1:g} s no llega a {V['minimo_s']} s ni estirándola (video de {fin_video:g} s)")
    info["estirado"] = estirado
    return round(t0, 3), round(t1, 3), info


def main(argv=None):
    import argparse
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="sonidos de tinnitus (registro) y ventana por tramo")
    ap.add_argument("--lista", action="store_true")
    ap.add_argument("--ventana", nargs=2, metavar=("PIEZA_DIR", "PALABRA"))
    ap.add_argument("--tramo-min", type=float)
    ap.add_argument("--ocurrencia", type=int, default=1)
    a = ap.parse_args(argv)
    if a.lista:
        R = registro()
        for k, s in R["sonidos"].items():
            r = resolver(k)
            print(f"{k:8s}{' (default)' if k == R['default'] else '':10s} {r['ruta'].relative_to(EDIC) if r['ruta'].is_relative_to(EDIC) else r['ruta']}"
                  f"{'' if r['ruta'].exists() else '  !! FALTA'} · líneas {s.get('lineas_hz')} Hz · {s.get('descripcion', '')}")
        return 0
    if a.ventana:
        t0, t1, info = ventana_por_tramo(a.ventana[0], a.ventana[1], a.tramo_min, a.ocurrencia)
        print(json.dumps({"t0": t0, "t1": t1, **info}, ensure_ascii=False))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
