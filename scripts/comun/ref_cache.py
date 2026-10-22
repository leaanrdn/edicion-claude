# -*- coding: utf-8 -*-
"""ref_cache.py — caché GLOBAL del análisis de referencias, por CONTENIDO del video (Leandro 05-10: «muchos videos de
referencia se van a repetir entre renovadas… así no hacés un re-análisis al pedo»).

Medido 05-10 sobre R64-R73: 72 videos → 64 distintos. Se repiten con OTRO NOMBRE (`R68/jj7` = `R70/G1`,
`R66/slideshow_AQP` = `R71/G12`) o RE-EXPORTADOS (`R65/vid3` = `R66/n1`: otros bytes, misma imagen). Y hay VARIANTES
(`R71/G7` / `G9`: mismo cuerpo, otro hook) que NO se reusan: el hook es justo lo que cambia.

    python scripts/comun/ref_cache.py <Downloads/RNN>      restaura en la tanda lo ya analizado en otra (no analiza)
    python scripts/comun/ref_cache.py --sembrar           guarda al caché lo analizado en TODAS las Downloads/R*/
    python scripts/comun/ref_cache.py --lista             qué hay en el caché (una línea por video)

Lo usan solos (no hace falta llamarlo a mano): `analizar_referencias.py`, `preflight_referencias.py` y
`musica_referencias.py` — `restaurar_tanda()` al arrancar, `guardar_tanda()` al terminar. `--rehacer` lo saltea.

Cómo reconoce un video repetido:
  1. SHA-256 del archivo (idéntico, aunque tenga otro nombre).
  2. si no, FIRMA visual: duración ±0,2 s y 10 cuadros 16×16 en gris (4 en el hook: 0,5/1,5/3/5 s + 6 repartidos),
     diferencia media ≤ 4 en TODOS → «re-exportada» (medido: re-export ≤ 2,5 · variante de hook 5,2-96).
     Si coinciden ≥ la mitad pero no todos → «VARIANTE»: se avisa y se analiza entera.

Qué guarda por video (`analisis/_cache-referencias/<sha16>/`, sobrevive al borrado de la tanda): todo archivo de
`<RNN>/_referencias/` que sea de esa referencia (`<ref>.json`, `<ref>.md`, `<ref>.<algo>.txt`, `<ref>_*`, carpetas
`<ref>/`) — transcripción, `_analisis/`, `_auditoria/`, `_preflight/`, cachés de etapa — salvo audio, imágenes y
archivos > 8 MB; y la entrada de `_musica.json` (+ la ruta de su pista en `MUSIC/referencias/`).
Al restaurar: renombra al nombre NUEVO (archivos, «<RNN>-<ref>» y el nombre suelto adentro de .json/.md/.txt), nunca
pisa un archivo que ya está en la tanda, y anota en `_analisis/_reusadas.json` de dónde vino cada una.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tanda_nombre as _TN  # noqa: E402


def _canon(n):
    return _TN.canon(n) if re.match(r"^[RH]\d", str(n)) else str(n)

RAIZ = Path(__file__).resolve().parents[2]
STORE = RAIZ / "analisis" / "_cache-referencias"
INDICE = STORE / "indice.json"
MEMO = STORE / "_sha_memo.json"
MUSIC = RAIZ / "MUSIC" / "referencias"
VIDEOS = (".mp4", ".mov", ".webm", ".m4v")
NO_SE_GUARDA = {".wav", ".mp3", ".m4a", ".png", ".jpg", ".jpeg", ".webp", ".bmp", *VIDEOS}
MAX_BYTES = 8 * 1024 * 1024
TEXTO = {".json", ".md", ".txt"}
FIRMA_T = (0.5, 1.5, 3.0, 5.0)                 # el HOOK: donde difieren las variantes
FIRMA_F = (0.2, 0.35, 0.5, 0.65, 0.8, 0.95)
UMBRAL = 4.0
TOL_DUR = 0.2


def _jload(p, defecto=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {} if defecto is None else defecto


def _jsave(p, d):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(p)


# ---------------------------------------------------------------- huellas
def sha(video):
    video = Path(video).resolve()
    st = video.stat()
    clave = f"{video}|{st.st_size}|{st.st_mtime_ns}"
    memo = _jload(MEMO)
    if clave in memo:
        return memo[clave]
    h = hashlib.sha256()
    with open(video, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    memo[clave] = h.hexdigest()
    _jsave(MEMO, memo)
    return memo[clave]


def duracion(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def _tiempos(dur):
    return [t for t in FIRMA_T if t < dur - 0.1] + [dur * f for f in FIRMA_F]


def _cuadro(video, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(video), "-frames:v", "1",
                        "-vf", "scale=16:16,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    return r.stdout.hex() if len(r.stdout) == 256 else ""


def firma(video, dur=None):
    """-> {"dur": s, "cuadros": [hex de 256 bytes]} (cuadro vacío = "")."""
    dur = dur if dur else duracion(video)
    return {"dur": round(dur, 2), "cuadros": [_cuadro(video, t) for t in _tiempos(dur)]}


def _dif(a, b):
    return sum(abs(x - y) for x, y in zip(bytes.fromhex(a), bytes.fromhex(b))) / 256


def comparar(fa, fb, video=None):
    """-> 'igual' | 'variante' | None. Con `video` (el de `fa`), un punto que no coincide se re-mide a ±0,1/±0,25 s:
    una re-exportación corre unos ms los cortes de plano y el cuadro que cae justo en un corte sale distinto
    (medido 05-10: f5 re-exportado, 9 puntos ≤ 0,7 y el del 95 % en 111). Una variante/otro final sigue distinta."""
    if not fa or not fb or abs(fa["dur"] - fb["dur"]) > TOL_DUR or len(fa["cuadros"]) != len(fb["cuadros"]):
        return None
    tiempos = _tiempos(fa["dur"])
    ok = n = 0
    for i, (a, b) in enumerate(zip(fa["cuadros"], fb["cuadros"])):
        if not a or not b:
            continue
        n += 1
        bien = _dif(a, b) <= UMBRAL
        if not bien and video is not None and i < len(tiempos):
            bien = any((c := _cuadro(video, tiempos[i] + d)) and _dif(c, b) <= UMBRAL for d in (-0.1, 0.1, -0.25, 0.25))
        ok += bien
    if n >= 4 and ok == n:
        return "igual"
    if n and ok * 2 >= n:
        return "variante"
    return None


# ---------------------------------------------------------------- archivos de una referencia
def _es_de(nombre, stem):
    return nombre == stem or nombre.startswith(stem + ".") or nombre.startswith(stem + "_")


def archivos_de(refs_dir, stem):
    """Rutas relativas (a `_referencias/`) de lo que pertenece a la referencia `stem`."""
    out = []
    for p in Path(refs_dir).rglob("*"):
        if not p.is_file() or p.suffix.lower() in NO_SE_GUARDA or p.stat().st_size > MAX_BYTES:
            continue
        rel = p.relative_to(refs_dir)
        if len(rel.parts) == 1:          # lo suelto de la raíz es de la tanda (_musica.json, _PREFLIGHT.md, el .docx)
            continue
        if rel.parts[-1].endswith(".tmp"):
            continue
        if _es_de(rel.parts[-1], stem) or any(c == stem for c in rel.parts[:-1]):
            out.append(rel)
    return out


def _renombrar_rel(rel, viejo, nuevo):
    partes = []
    for c in rel.parts:
        if c == viejo:
            c = nuevo
        elif _es_de(c, viejo):
            c = nuevo + c[len(viejo):]
        partes.append(c)
    return Path(*partes)


def _reemplazar_json(x, mapa):
    if isinstance(x, dict):
        return {k: _reemplazar_json(v, mapa) for k, v in x.items()}
    if isinstance(x, list):
        return [_reemplazar_json(v, mapa) for v in x]
    if isinstance(x, str) and x in mapa:
        return mapa[x]
    return x


def _copiar_renombrado(src, dst, t_viejo, s_viejo, t_nuevo, s_nuevo):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix.lower() not in TEXTO or (t_viejo, s_viejo) == (t_nuevo, s_nuevo):
        shutil.copyfile(src, dst)     # copyfile (no copy2): mtime = ahora → los cachés por fecha lo ven fresco
        return
    txt = src.read_text(encoding="utf-8", errors="replace")
    if src.suffix.lower() == ".json":
        try:
            d = _reemplazar_json(json.loads(txt), {f"{t_viejo}-{s_viejo}": f"{t_nuevo}-{s_nuevo}", s_viejo: s_nuevo})
            dst.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            return
        except ValueError:
            pass
    txt = txt.replace(f"{t_viejo}-{s_viejo}", f"{t_nuevo}-{s_nuevo}")
    if s_viejo != s_nuevo:
        txt = re.sub(rf"(?<![\w-]){re.escape(s_viejo)}(?![\w-])", s_nuevo.replace("\\", r"\\"), txt)
    dst.write_text(txt, encoding="utf-8")


# ---------------------------------------------------------------- guardar
def guardar_tanda(refs_dir, log=print):
    """Guarda en el caché global lo analizado de cada video de la tanda. Devuelve cuántos guardó/actualizó."""
    refs_dir = Path(refs_dir)
    tanda = refs_dir.parent.name
    indice = _jload(INDICE)
    musica = _jload(refs_dir / "_musica.json").get("referencias") or {}
    reusadas = _jload(refs_dir / "_analisis" / "_reusadas.json")
    n = 0
    for v in sorted(p for p in refs_dir.iterdir() if p.is_file() and p.suffix.lower() in VIDEOS):
        rels = archivos_de(refs_dir, v.stem)
        if not rels and v.stem not in musica:
            continue
        h = sha(v)
        e = indice.get(h) or {}
        origen = f"{tanda}/{v.stem}"
        vistos = sorted(set(e.get("vistos") or []) | {origen})
        ultimo = max((refs_dir / r).stat().st_mtime for r in rels) if rels else 0
        mus = musica.get(v.stem)
        # un video recién RESTAURADO no se vuelve a copiar (sería la misma copia): sólo se anota que se vio acá
        if v.stem in reusadas and e and (e.get("analisis") or not (refs_dir / "_analisis" / f"{v.stem}.json").exists()):
            e["vistos"] = vistos
            indice[h] = e
            continue
        if e and e.get("ultimo", 0) >= ultimo and (e.get("musica") or not mus) and len(e.get("archivos") or []) >= len(rels):
            if vistos != e.get("vistos"):
                e["vistos"] = vistos
                indice[h] = e
            continue
        dest = STORE / h[:16]
        if dest.exists():
            shutil.rmtree(dest)
        for r in rels:
            (dest / r).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(refs_dir / r, dest / r)
        mus_entry = None
        if mus:
            wav = MUSIC / f"{tanda}-{v.stem}.wav"
            mus_entry = {"entrada": mus, "wav": str(wav.relative_to(RAIZ)) if wav.exists() else None}
        indice[h] = {"tanda": tanda, "stem": v.stem, "vistos": vistos, "firma": e.get("firma") or firma(v),
                     "archivos": [r.as_posix() for r in rels], "analisis": any(r.as_posix() == f"_analisis/{v.stem}.json" for r in rels),
                     "musica": mus_entry, "ultimo": ultimo, "guardado": time.strftime("%Y-%m-%d %H:%M")}
        n += 1
    _jsave(INDICE, indice)
    if n:
        log(f"[caché refs] {tanda}: {n} referencia(s) guardadas en {STORE.relative_to(RAIZ)}")
    return n


# ---------------------------------------------------------------- restaurar
def buscar(video, indice=None):
    """-> (sha, entrada, 'idéntica'|'re-exportada'|'variante'|None)."""
    indice = _jload(INDICE) if indice is None else indice
    h = sha(video)
    if h in indice:
        return h, indice[h], "idéntica"
    if not indice:
        return h, None, None
    dur = duracion(video)
    f = None
    variante = None
    for hh, e in indice.items():
        fe = e.get("firma")
        if not fe or abs(fe["dur"] - dur) > TOL_DUR:
            continue
        f = f or firma(video, dur)
        c = comparar(f, fe, video)
        if c == "igual":
            return hh, e, "re-exportada"
        if c == "variante" and not variante:
            variante = (hh, e, "variante")
    return variante or (h, None, None)


def restaurar_tanda(refs_dir, videos=None, log=print):
    """Trae del caché lo que falte de cada video ya analizado en otra tanda (o con otro nombre).
    -> {stem: {"origen": "R68/jj7", "como": "idéntica"|"re-exportada", "analisis": bool}} (sólo los restaurados AHORA;
    las variantes se avisan por `log` y no se restauran)."""
    refs_dir = Path(refs_dir)
    tanda = refs_dir.parent.name
    indice = _jload(INDICE)
    if not indice:
        return {}
    videos = videos or sorted(p for p in refs_dir.iterdir() if p.is_file() and p.suffix.lower() in VIDEOS)
    reg_p = refs_dir / "_analisis" / "_reusadas.json"
    reg = _jload(reg_p)
    mj = refs_dir / "_musica.json"
    musica = _jload(mj)
    hechos = {}
    for v in videos:
        v = Path(v)
        h, e, como = buscar(v, indice)
        if not e:
            continue
        o_t, o_s = e["tanda"], e["stem"]
        if (_canon(o_t), o_s) == (_canon(tanda), v.stem):   # (16-10) «R76-H29» y «H29» son la misma tanda
            continue
        if como == "variante":
            log(f"[caché refs] {v.stem}: VARIANTE de {o_t}/{o_s} (el arranque cambia) → se analiza entera")
            continue
        src_dir = STORE / h[:16]
        copiados = 0
        for r in e.get("archivos") or []:
            src = src_dir / r
            dst = refs_dir / _renombrar_rel(Path(r), o_s, v.stem)
            if src.exists() and not dst.exists():
                _copiar_renombrado(src, dst, o_t, o_s, tanda, v.stem)
                copiados += 1
        m = e.get("musica")
        mus_ok = False
        if m and v.stem not in (musica.get("referencias") or {}):
            entrada = dict(m["entrada"])
            wav_src = RAIZ / m["wav"] if m.get("wav") else None
            wav_dst = MUSIC / f"{tanda}-{v.stem}.wav"
            if not entrada.get("musica"):
                mus_ok = True
            elif wav_src and wav_src.exists():
                if not wav_dst.exists():
                    shutil.copyfile(wav_src, wav_dst)
                entrada["archivo"] = f"referencias/{wav_dst.name}"   # el que lee editar.py: con el nombre NUEVO
                mus_ok = True
            if mus_ok:
                musica.setdefault("referencias", {})[v.stem] = entrada
                musica.setdefault("tanda", tanda)
        if not copiados and not mus_ok:
            continue
        analisis = (refs_dir / "_analisis" / f"{v.stem}.json").exists()
        hechos[v.stem] = {"origen": f"{o_t}/{o_s}", "como": como, "analisis": analisis, "archivos": copiados,
                          "musica": mus_ok, "fecha": time.strftime("%Y-%m-%d %H:%M")}
        log(f"[caché refs] {v.stem}: REUSADA de {o_t}/{o_s} ({como}) · {copiados} archivos"
            + (" + música" if mus_ok else "") + ("" if analisis else " · sin análisis completo en el origen"))
    if hechos:
        reg.update(hechos)
        _jsave(reg_p, reg)
        if any(x["musica"] for x in hechos.values()):
            _jsave(mj, musica)
        indice = _jload(INDICE)
        for v in videos:
            if Path(v).stem in hechos:
                h = sha(v)
                if h in indice:
                    indice[h]["vistos"] = sorted(set(indice[h].get("vistos") or []) | {f"{tanda}/{Path(v).stem}"})
        _jsave(INDICE, indice)
    return hechos


def reusadas(refs_dir):
    """{stem: registro} de las referencias de la tanda que vinieron del caché (persistente entre corridas)."""
    return _jload(Path(refs_dir) / "_analisis" / "_reusadas.json")


# ---------------------------------------------------------------- CLI
def _main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "--lista":
        for h, e in sorted(_jload(INDICE).items(), key=lambda x: x[1].get("guardado", "")):
            print(f"{h[:12]} {e['tanda']}/{e['stem']:<16} {'análisis' if e.get('analisis') else 'parcial ':<8} "
                  f"{len(e.get('archivos') or []):>3} arch · visto en {', '.join(e.get('vistos') or [])}")
        return 0
    if argv[0] == "--sembrar":
        base = Path.home() / "Downloads"
        tot = 0
        for d in sorted(list(base.glob("R*/_referencias")) + list(base.glob("H*/_referencias"))):   # (16-10) R viejas + H nuevas
            tot += guardar_tanda(d, log=lambda s: None)
        print(f"caché refs: {tot} guardadas · {len(_jload(INDICE))} videos distintos en {STORE}")
        return 0
    t = Path(argv[0])
    if not t.is_dir():
        t = _TN.dl_dir(argv[0])          # (16-10) «H29» / «R76» / «R75» → la carpeta que exista
    refs = t / "_referencias"
    if not refs.is_dir():
        print(f"no existe {refs}")
        return 1
    h = restaurar_tanda(refs)
    print(f"{t.name}: {len(h)} referencia(s) restauradas del caché" if h else f"{t.name}: nada para reusar")
    return 0


if __name__ == "__main__":
    sys.exit(_main(sys.argv[1:]))
