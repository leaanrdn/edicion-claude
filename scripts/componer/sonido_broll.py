# -*- coding: utf-8 -*-
"""sonido_broll.py — dos sonidos sobre el b-roll del ENTREGABLE (Leandro 08-10). Sólo re-mezcla el AUDIO: el video va copiado.

  1. TINNITUS en el 1.er clip del pitido: el primer b-roll que cubre una mención de pitido/zumbido/tinnitus (si ninguno,
     el primero de `pitido/first pitido/`) lleva `SONIDOS/tinnitus-4000hz.mp3` («Tinnitus 4 4000 Hz Tone» de Leandro)
     durante todo el clip, `--tinnitus-db` (12) por debajo de la voz de ese tramo. En FOUNDER (Leandro 18-10, hooks) el
     tono «PASA»: sube → pasa → se va dentro del clip (`pasa()`, pico al nivel de la regla); `--plano` = el de punta a punta.
  2. AMBIENTE SUTILÍSIMO: UN b-roll que cae entre 0:12 y 0:20 (`--ventana`) suena con SU PROPIO audio (el ambiente que
     trae el clip de Veo), `--ambiente-db` (26) por debajo de la voz. Se elige el de más solape con la ventana, con audio
     audible (≥ -50 dB) y, si se puede, sin cara en el índice local (un clip con persona puede traer habla generada).

  3. RUIDO BLANCO (Leandro 20-10): todo b-roll que cubre una mención «ruido blanco» en la voz, o que la tanda DECLARA
     (`<tanda>/_edicion.json` → `[pieza]["sonido_broll"]["ruido_blanco"]` = {"H59-05a": "maquina", …}; la lista vieja
     ["H59-05a"] = tipo por deducción; también en `_default`), lleva el ruido del TIPO que SE VE (biblioteca
     `SONIDOS/ruido blanco/tipos.json` o `SONIDOS-PG/…`: lluvia · tele · maquina · ventilador). Tipo: declarado → palabras
     clave del nombre/descripción del banco → `leer_frames.py --local` (`--sin-vision` lo salta) → si nada, NO suena y avisa.
     Durante TODO el clip (loop), mismos fades que el tono, 6 dB MÁS BAJO (`--ruido-blanco-db`, 18 bajo la voz; 20-10). Encendido
     por defecto; `--sin-ruido-blanco` lo apaga. NUNCA dos sonidos a la vez: si el clip del tono es una fuente de ruido,
     suena el ruido blanco y el tono se OMITE (no se corre a otro clip ni a una pausa); el ruido blanco también pisa al
     ambiente (que elige otro clip o ninguno). Sin «ruido blanco» la pieza sale IDÉNTICA.

El nivel se MIDE: voz = RMS de los 50 ms más fuertes del tramo en la mezcla (como `sfx_cama.py`), nunca a ojo.
Lo corre `editar.py` como 2.º comando del paso `fx` (así también una corrección `--hasta fx` lo vuelve a poner).
Idempotente: guarda el entregable sin estos sonidos en `edit/_sonido_broll_base.mp4` y mezcla siempre desde ahí; si el
entregable cambió (fx nuevo), la base se refresca. Informe en `edit/_sonido_broll.json`.
⚠ `parche_ventana.py` re-mezcla el audio entero desde las capas: después de un parche, volver a correr este script.
Alcance v1: piezas con a-roll (`linea_tiempo`); VO sobre b-roll y slideshow → «fuera de alcance», sale 0.

    python scripts/componer/sonido_broll.py <carpeta pieza> <entregable.mp4> [--tinnitus-db 12] [--ambiente-db 26]
           [--ventana 12 20] [--sin-tinnitus] [--sin-ambiente] [--ruido-blanco-db 12] [--sin-ruido-blanco] [--dry]
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
for d in ("verificar", "cerebro", "banco", "comun"):
    sys.path.insert(0, str(EDIC / "scripts" / d))
import broll_vs_reglas as BR  # noqa: E402
import linea_tiempo as LT  # noqa: E402
import first_pitido as FP  # noqa: E402
import tope_broll as TB  # noqa: E402

SR = 48000
# 18-10 (H39): el tono se mudó a `SONIDOS/sonido tinnitus/` y la ruta vieja dejó TODOS los hooks sin tinnitus en silencio
TONO = next((p for p in (EDIC / "SONIDOS" / "tinnitus-4000hz.mp3", EDIC / "SONIDOS" / "sonido tinnitus" / "tinnitus-4000hz.mp3")
             if p.exists()), EDIC / "SONIDOS" / "sonido tinnitus" / "tinnitus-4000hz.mp3")
BANCO = FP.BANCO
PITIDO = re.compile(r"pitido|zumbido|tinnitus|tinitus|silbido|acufeno")


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", str(s).lower()) if unicodedata.category(c) != "Mn")


CH = 2   # canales del ENTREGABLE (main() lo fija): ⚠ los FOUNDER salen MONO y pasar mono→estéreo en ffmpeg baja 3 dB
         # TODA la pieza (medido 08-10, R4-ANG ad1 −14,5 → −17,5 dB): la mezcla se hace con los canales de la pieza


def canales(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels",
                        "-of", "csv=p=0", str(src)], capture_output=True, text=True)
    try:
        return int(r.stdout.strip().splitlines()[0])
    except (ValueError, IndexError):
        return 2


def leer_audio(src, ss=0.0, dur=None):
    """Audio float32 48 kHz (n, CH); None si no tiene pista de audio."""
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", str(src)]
    if dur:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-vn", "-ac", str(CH), "-ar", str(SR), "-f", "f32le", "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode or not r.stdout:
        return None
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, CH).copy()


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def voz_db(mix, t0, t1):
    """RMS (dB) de los 50 ms más fuertes del tramo = voz activa; si el tramo es mudo, el de toda la pieza (p95)."""
    def frames(a):
        n = int(0.05 * SR)
        k = len(a) // n
        return [rms_db(a[i * n:(i + 1) * n]) for i in range(k)] if k else []
    f = frames(mix[int(t0 * SR):int(t1 * SR)])
    if f and max(f) > -40:
        return float(max(f))
    g = frames(mix)
    return float(np.percentile(g, 95)) if g else -20.0


def menciones_ruido_blanco(W):
    """Inicio de cada «ruido blanco» (palabra «ruido» seguida de «blanco») en las palabras de la voz."""
    n = [norm(w["text"]).strip(".,;:!?¡¿\"'()") for w in W]
    return [W[i]["s"] for i in range(len(W) - 1) if n[i] == "ruido" and n[i + 1] == "blanco"]


_LIB = None


def biblioteca():
    """(tipos, orden, dirs): `tipos.json` de la biblioteca de ruidos (SONIDOS/ruido blanco/ o, en el playground, SONIDOS-PG/)."""
    global _LIB
    if _LIB is None:
        dirs = [EDIC / "SONIDOS" / "ruido blanco", EDIC / "SONIDOS-PG" / "ruido blanco"]
        j = {}
        for d in dirs:
            j = LT._j(d / "tipos.json") or {}
            if j.get("tipos"):
                break
        tipos = j.get("tipos") or {"lluvia": {"archivo": "Ruido Blanco Lluvia.mp3", "palabras": []}}
        _LIB = (tipos, j.get("orden") or list(tipos), dirs)
    return _LIB


def archivo_tipo(tipo):
    tipos, _, dirs = biblioteca()
    for d in dirs:
        if (d / tipos[tipo]["archivo"]).exists():
            return d / tipos[tipo]["archivo"]
    return None


def deducir_tipo(texto):
    """Tipo de ruido por las palabras clave (es/en) del texto (nombre + descripción del clip); None si ninguna."""
    tipos, orden, _ = biblioteca()
    t = norm(texto)
    for k in orden:
        if any(re.search(r"(?<![a-z0-9])" + re.escape(norm(p)) + r"(?![a-z0-9])", t) for p in tipos[k].get("palabras", [])):
            return k
    return None


def declarados_ruido_blanco(pieza):
    """Lo que la tanda declara: `<tanda>/_edicion.json` `_default` y [pieza] → sonido_broll.ruido_blanco. Forma nueva
    {"H59-05a": "maquina"}; forma vieja ["H59-05a"] (o "H59-05a") = tipo por deducción (None). → {nombre normalizado: tipo|None}"""
    ed = LT._j(pieza.parent / "_edicion.json") or {}
    tipos = biblioteca()[0]
    out = {}
    for fuente in (ed.get("_default"), ed.get(pieza.name)):
        sb = fuente.get("sonido_broll") if isinstance(fuente, dict) else None
        v = sb.get("ruido_blanco") if isinstance(sb, dict) else None
        if isinstance(v, dict):
            for k, t in v.items():
                out[norm(Path(str(k)).name)] = norm(t) if norm(t) in tipos else None
        else:
            for k in ([v] if isinstance(v, str) else list(v or [])):
                out[norm(Path(str(k)).name)] = None
    return out


_DESC = None


def texto_clip(nombre):
    """Nombre del clip + su descripción en el índice del banco (si existe)."""
    global _DESC
    if _DESC is None:
        _DESC = {}
        try:
            G = json.loads((BANCO / "_INDICE_GEMINI.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            G = {}
        for k, v in G.items():
            if isinstance(v, dict):
                tl = " ".join(str(x.get("que_pasa", "")) for x in (v.get("linea_de_tiempo") or []) if isinstance(x, dict))
                _DESC.setdefault(Path(k).name.lower(), f"{v.get('descripcion', '')} {tl}")
    return f"{Path(nombre).stem.replace('_', ' ').replace('-', ' ')} {_DESC.get(Path(nombre).name.lower(), '')}"


VISION = {"tele_estatica": "tele", "tele_lluvia": "lluvia", "lluvia": "lluvia", "parlante_maquina": "maquina",
          "ventilador": "ventilador"}


def tipos_por_vision(pend, edit):
    """pend: [(clave, ruta_clip, in_s, dur_s)] → {clave: tipo|None}. UNA llamada a `leer_frames.py --local` (Gemma, ~40 s de carga)
    con un cuadro del medio de cada clip; el resultado se cachea en edit/_ruido_blanco_vision.json."""
    cache_p = edit / "_ruido_blanco_vision.json"
    cache = LT._j(cache_p) or {}
    res, falta = {}, []
    for k, ruta, inn, dur in pend:
        if k in cache:
            res[k] = cache[k]
        else:
            falta.append((k, ruta, inn, dur))
    if falta:
        carpeta = edit / "_rb_frames"
        carpeta.mkdir(exist_ok=True)
        pngs = {}
        for k, ruta, inn, dur in falta:
            png = carpeta / (re.sub(r"\W", "_", k) + ".png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{inn + dur / 2:.2f}", "-i", str(ruta), "-frames:v", "1", str(png)],
                           capture_output=True)
            if png.exists():
                pngs[png.name] = k
        if pngs:
            preg = ("¿Qué fuente de ruido se ve? Elegí UNA de: tele_estatica (tele con estática o nieve), tele_lluvia (tele mostrando "
                    "una grabación de lluvia), lluvia (lluvia real), parlante_maquina (parlante o máquina de ruido blanco), "
                    "ventilador, ninguna. Respondé en 'respuesta' sólo esa palabra.")
            cmd = [sys.executable, str(EDIC / "scripts" / "verificar" / "leer_frames.py"), "--local",
                   *[str(carpeta / n) for n in pngs], "--pregunta", preg]
            try:
                o = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300).stdout
            except (subprocess.TimeoutExpired, OSError):
                o = ""
            for bloque in re.split(r"^== ", o, flags=re.M)[1:]:
                n = bloque.split()[0]
                m = re.search(r'"respuesta"\s*:\s*"([^"]*)"', bloque)
                if n in pngs and m:
                    cache[pngs[n]] = VISION.get(norm(m.group(1)).strip(" .").replace(" ", "_"))
            for k, *_ in falta:
                res[k] = cache.get(k)
            if not a_dry_global():
                cache_p.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


def a_dry_global():
    return "--dry" in sys.argv


def solapa(t0, t1, hechos):
    return any(min(t1, h["t1"]) - max(t0, h["t0"]) > 0.001 for h in hechos)


def fades(x, fin, fout):
    n = len(x)
    a, b = min(int(fin * SR), n // 2), min(int(fout * SR), n // 2)
    if a:
        x[:a] *= np.linspace(0, 1, a)[:, None]
    if b:
        x[n - b:] *= np.linspace(1, 0, b)[:, None]
    return x


def pasa(x, pico=0.4):
    """Leandro 18-10 (hooks FOUNDER): el tono «como si el sonido pasara» DENTRO del b-roll — sube → pasa → se va
    (coseno alzado hasta el `pico` del clip y se apaga hasta el final), no un tono plano de punta a punta.
    El pico queda al nivel de la regla (`--tinnitus-db` bajo la voz)."""
    n = len(x)
    if n < 4:
        return x
    k = max(1, int(n * pico))
    env = np.empty(n)
    env[:k] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
    env[k:] = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, n - k))
    return x * env[:, None]


_BANCO_IDX = None


def buscar(nombre, pieza):
    """Ruta real de un clip por nombre: pieza → banco (también lo movido a first pitido)."""
    global _BANCO_IDX
    p = Path(nombre)
    if p.is_absolute() and p.exists():
        return p
    for q in pieza.rglob(p.name):
        return q
    if _BANCO_IDX is None:
        _BANCO_IDX = {}
        for q in BANCO.rglob("*.mp4"):
            if "_DESCARTADOS" not in q.parts and "_DUPLICADOS" not in q.parts:
                _BANCO_IDX.setdefault(q.name.lower(), q)
    q = _BANCO_IDX.get(p.name.lower())
    return q or (FP.resolver(p) if FP.resolver(p) != p else None)


def fuentes(pieza):
    """nombre de clip → (ruta, in) desde split.json, compose.json, _broll_extra.json y job.json."""
    e = pieza / "edit"
    m = {}
    sj = LT._j(e / "split.json") or {}
    for x in sj.get("planos", []):
        if x.get("clip"):
            m.setdefault(Path(str(x["clip"])).name, (str(x["clip"]), float(x.get("in", 0) or 0)))
    for x in (LT._j(e / "compose.json") or {}).get("inserts", []):
        if x.get("src"):
            m.setdefault(Path(str(x["src"])).name, (str(x["src"]), float(x.get("in", x.get("ss", 0)) or 0)))
    for x in (LT._j(e / "_broll_extra.json") or {}).get("tramos", []):
        s = str(x.get("src", "")).split(" + ")[0].split("(")[0].strip()
        if s:
            m.setdefault(Path(s).name, (s, float(x.get("in", 0) or 0)))
    for v in ((LT._j(e / "job.json") or {}).get("broll") or {}).values():
        m.setdefault(Path(str(v)).name, (str(v), 0.0))
    return m


def sin_cara(nombre):
    try:
        L = json.loads((BANCO / "_INDICE_LOCAL.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    for k, v in L.items():
        if Path(k).name.lower() == nombre.lower() and isinstance(v, dict):
            c = (v.get("cara") or {}).get("frac_con_cara")
            return None if c is None else c == 0
    return None


def main():
    """V19c: tras el tinnitus/ambiente corre `sfx_retoques.py` (los sonidos sueltos del editor de retoques, sólo si hay)."""
    rc = _main()
    if rc == 0 and len(sys.argv) >= 3:
        import sfx_retoques as SRQ
        rc = SRQ.aplicar(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), "--dry" in sys.argv)
    return rc


def _retoque(pieza, clave):
    """V19c: lo que el editor de retoques pidió de un sonido que la pieza YA tenía (`edit/sfx_retoques.json` `existentes`):
    {borrar, desp (segundos que se corre), vol_db (nivel respecto de la voz: −12 = 12 dB abajo)}."""
    try:
        return ((json.loads((pieza / "edit" / "sfx_retoques.json").read_text(encoding="utf-8")).get("existentes") or {})
                .get(clave) or {})
    except (OSError, ValueError):
        return {}


def _main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pieza")
    ap.add_argument("entregable")
    ap.add_argument("--tinnitus-db", type=float, default=12.0)
    ap.add_argument("--ambiente-db", type=float, default=26.0)
    ap.add_argument("--ventana", type=float, nargs=2, default=[12.0, 20.0])
    ap.add_argument("--sin-tinnitus", action="store_true")
    ap.add_argument("--sin-ambiente", action="store_true")
    # Leandro 20-10 (H59 ad5): el ruido blanco 6 dB MÁS BAJO que el tono → 18 bajo la voz (el tono sigue en 12)
    ap.add_argument("--ruido-blanco-db", type=float, default=18.0)
    ap.add_argument("--sin-ruido-blanco", action="store_true", help="apaga el ruido blanco sobre los b-roll de ruido blanco (20-10)")
    ap.add_argument("--sin-vision", action="store_true", help="no consultar leer_frames --local para deducir el tipo de ruido")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--pasa", action="store_true", help="tono que PASA (sube → pasa → se va); default en FOUNDER (18-10)")
    ap.add_argument("--plano", action="store_true", help="tono plano de punta a punta (el de 08-10), también en FOUNDER")
    a = ap.parse_args()
    pieza, ent = Path(a.pieza).resolve(), Path(a.entregable).resolve()
    forma = "plano" if a.plano else ("pasa" if a.pasa or any(s.upper().startswith("FOUNDER") for s in pieza.parts)
                                     else "plano")
    if ent.exists():
        import sfx_retoques as SRQ     # V19c: si el entregable ya trae los sonidos sueltos, vuelve a su estado previo (no se suman 2 veces)
        if SRQ.restaurar_si_mio(pieza / "edit", ent):
            print("   sonido_broll: el entregable traía sfx_retoques → restaurado a su base antes de re-mezclar")
    T, p = str(pieza.parent), pieza.name
    try:
        bs = BR.broll_pantalla(T, p)
        W = LT.palabras(T, p)
    except LT.NoAplica as ex:
        print(f"   sonido_broll: fuera de alcance ({ex})")
        return 0
    if not ent.exists():
        print(f"   sonido_broll: no existe {ent}")
        return 1
    bs = [b for b in bs if not TB.es_endcard(b["clip"])]
    src = fuentes(pieza)
    edit = pieza / "edit"
    base, info_p = edit / "_sonido_broll_base.mp4", edit / "_sonido_broll.json"
    info = LT._j(info_p) or {}
    st = ent.stat()
    if info.get("salida") != [st.st_size, st.st_mtime_ns] or not base.exists():
        if not a.dry:
            shutil.copy2(ent, base)      # entregable recién salido de fx = base sin estos sonidos
    global CH
    CH = canales(base if base.exists() else ent)
    mix = leer_audio(base if base.exists() else ent)
    if mix is None:
        print("   sonido_broll: el entregable no tiene audio")
        return 1
    out = mix.copy()
    hechos = []

    # 1) tinnitus en el 1.er clip del pitido
    rr = _retoque(pieza, "ruido_blanco")
    rt, ra = _retoque(pieza, "tinnitus"), _retoque(pieza, "ambiente")    # V19c: borrar / mover / volumen desde el editor
    if rt.get("vol_db") is not None:
        a.tinnitus_db = -float(rt["vol_db"])
    if ra.get("vol_db") is not None:
        a.ambiente_db = -float(ra["vol_db"])
    if rt.get("borrar"):
        a.sin_tinnitus = True
    if ra.get("borrar"):
        a.sin_ambiente = True
    # 1a) ruido blanco (20-10): lo primero, porque si un clip es fuente de ruido gana sobre el tono (NUNCA dos sonidos a la vez).
    #     Qué clips: los que cubren una mención «ruido blanco» + los DECLARADOS (aunque la voz diga otra cosa).
    #     Qué tipo (lo que SE VE): declarado → palabras clave del nombre/descripción → leer_frames --local → si nada, NO suena.
    if rr.get("vol_db") is not None:
        a.ruido_blanco_db = -float(rr["vol_db"])
    if rr.get("borrar"):
        a.sin_ruido_blanco = True
    if not a.sin_ruido_blanco:
        mr, decl = menciones_ruido_blanco(W), declarados_ruido_blanco(pieza)
        rb, pend = [], []
        for b in bs:
            nom = Path(str(b["clip"])).name
            dk = next((k for k in decl if k and k in norm(nom)), None)
            if dk is None and not any(b["t0"] - 0.05 <= t < b["t1"] for t in mr):
                continue
            tipo = decl.get(dk) if dk else None
            if tipo is None:
                tipo = deducir_tipo(texto_clip(nom))
            if tipo is None:
                pend.append(b)
            rb.append([b, tipo])
        if pend and not a.sin_vision:
            vis = tipos_por_vision([(Path(str(b["clip"])).name, *(lambda r, i: (buscar(r, pieza) or r, i))(*src.get(b["clip"], (b["clip"], 0.0))),
                                     b["t1"] - b["t0"]) for b in pend], edit)
            for par in rb:
                if par[1] is None:
                    par[1] = vis.get(Path(str(par[0]["clip"])).name)
        for b, tipo in rb:
            if tipo is None:
                print(f"   sonido_broll: «{Path(str(b['clip'])).name[:45]}» cubre «ruido blanco» pero no sé qué fuente se ve "
                      "(declará el tipo en _edicion.json) → SIN ruido blanco ahí")
                continue
            arch = archivo_tipo(tipo)
            full = leer_audio(arch) if arch else None
            if full is None or not len(full):
                print(f"   !! sonido_broll: no pude leer el ruido «{tipo}» ({arch}) → SIN ruido blanco")
                return 1
            nn = int((b["t1"] - b["t0"]) * SR)
            seg = np.tile(full, (-(-nn // len(full)), 1))[:nn].copy()      # loop si el archivo es más corto que el clip
            ref = voz_db(mix, b["t0"], b["t1"])
            g = 10 ** ((ref - a.ruido_blanco_db - rms_db(seg)) / 20)
            seg = fades(seg * g, 0.06, 0.25)
            i0 = int(b["t0"] * SR)
            n = min(len(seg), len(out) - i0)
            out[i0:i0 + n] += seg[:n]
            hechos.append({"tipo": "ruido_blanco", "fuente": tipo, "t0": b["t0"], "t1": b["t1"], "clip": b["clip"],
                           "voz_db": round(ref, 1), "db_bajo_voz": a.ruido_blanco_db})

    # 1b) tinnitus: en SU clip (mención de pitido o first pitido). Si ese clip ya suena con el ruido blanco (porque se ve una
    #     fuente de ruido), el tono se OMITE con aviso: un sonido suena sólo mientras se nombra lo suyo.
    if not a.sin_tinnitus:
        menc = [w for w in W if PITIDO.search(norm(w["text"]))]
        cands_t = [b for b in bs if any(b["t0"] - 0.05 <= w["s"] < b["t1"] for w in menc)]
        cands_t += [b for b in bs if b not in cands_t and FP.es_first(
            str(src.get(b["clip"], ("", 0))[0]).replace("\\", "/").split("BANCO CLIPS MENTRA LABS/")[-1])]
        if cands_t:
            tono0 = leer_audio(TONO, 0, cands_t[0]["t1"] - cands_t[0]["t0"])
            if tono0 is None or not len(tono0):    # 18-10: antes salía 0 sin decir nada (H39: 10 hooks sin tono)
                print(f"   !! sonido_broll: no pude leer el tono {TONO} → SIN tinnitus en «{cands_t[0]['clip'][:45]}»")
                return 1
            tin = cands_t[0]
            if solapa(tin["t0"], tin["t1"], hechos):     # Leandro 20-10: nunca se corre a otro clip ni a una pausa
                print(f"   sonido_broll: el clip del tinnitus «{tin['clip'][:45]}» ya suena con lo que se ve (ruido blanco) "
                      "→ SIN tinnitus (omitido)")
                tin = None
            if tin:
                d = tin["t1"] - tin["t0"]
                tono = leer_audio(TONO, 0, d)
                ref = voz_db(mix, tin["t0"], tin["t1"])
                g = 10 ** ((ref - a.tinnitus_db - rms_db(tono)) / 20)
                tono = pasa(tono * g) if forma == "pasa" else fades(tono * g, 0.06, 0.25)
                tin = {**tin, "t0": max(0.0, tin["t0"] + float(rt.get("desp", 0.0)))}
                tin["t1"] = tin["t0"] + d
                i0 = int(tin["t0"] * SR)
                n = min(len(tono), len(out) - i0)
                out[i0:i0 + n] += tono[:n]
                hechos.append({"tipo": "tinnitus", "t0": tin["t0"], "t1": tin["t1"], "clip": tin["clip"],
                               "voz_db": round(ref, 1), "db_bajo_voz": a.tinnitus_db, "forma": forma})
        else:
            print("   sonido_broll: ningún b-roll cubre una mención de pitido/zumbido (ni es de first pitido) → sin tinnitus")

    # 2) ambiente sutilísimo de UN clip entre 0:12 y 0:20
    if not a.sin_ambiente:
        w0, w1 = a.ventana
        usado = {h["clip"] for h in hechos}
        cands = []
        for b in bs:
            sol = min(b["t1"], w1) - max(b["t0"], w0)
            if sol < 0.3 or b["clip"] in usado or solapa(b["t0"], b["t1"], hechos):     # nunca dos sonidos a la vez
                continue
            ruta, inn = src.get(b["clip"], (b["clip"], 0.0))
            r = buscar(ruta, pieza)
            if not r:
                continue
            aud = leer_audio(r, inn, b["t1"] - b["t0"])
            if aud is None or not len(aud) or rms_db(aud) < -50:
                continue
            sc = sin_cara(r.name)
            cands.append(((sc is not False), sol, b, r, aud))
        if cands:
            _, sol, b, r, aud = max(cands, key=lambda c: (c[0], c[1]))
            ref = voz_db(mix, b["t0"], b["t1"])
            g = 10 ** ((ref - a.ambiente_db - rms_db(aud)) / 20)
            aud = fades(aud * g, 0.2, 0.3)
            b = {**b, "t0": max(0.0, b["t0"] + float(ra.get("desp", 0.0)))}
            b["t1"] = b["t0"] + len(aud) / SR
            i0 = int(b["t0"] * SR)
            n = min(len(aud), len(out) - i0)
            out[i0:i0 + n] += aud[:n]
            hechos.append({"tipo": "ambiente", "t0": b["t0"], "t1": b["t1"], "clip": r.name,
                           "voz_db": round(ref, 1), "db_bajo_voz": a.ambiente_db})
        else:
            print(f"   sonido_broll: ningún b-roll con audio propio entre {w0:g} y {w1:g} s → sin ambiente")

    for h in hechos:
        print(f"   sonido_broll: {h['tipo']} {h['t0']:.2f}-{h['t1']:.2f} s «{h['clip'][:45]}» "
              f"({h['db_bajo_voz']:g} dB bajo la voz {h['voz_db']:g} dB)")
    if a.dry or not hechos:
        return 0
    # la mezcla de la pieza NUNCA se toca: si la suma pasara de 0,95, se bajan sólo los sonidos agregados (lo justo)
    # Ganancia LOCAL por bloques de 10 ms (el mínimo del bloque y sus vecinos, interpolado): un pico de voz baja el sonido
    # sólo ahí (medido 08-10: una k global dejaba el tinnitus ×0,64 entero por UN pico)
    add = out - mix
    lim = np.ones(len(out), dtype=np.float32)
    s = np.any(np.abs(out) > 0.95, axis=1)
    k = 1.0
    if s.any():
        g = np.min(np.clip((0.95 - np.abs(mix)) / np.maximum(np.abs(add), 1e-9), 0.0, 1.0), axis=1)
        b = 480
        nb = -(-len(g) // b)
        gb = np.minimum.reduceat(g, np.arange(0, len(g), b))
        gb = np.minimum(gb, np.minimum(np.r_[gb[1:], 1.0], np.r_[1.0, gb[:-1]]))   # vecinos: la rampa no se pasa
        lim = np.interp(np.arange(len(g)), np.arange(nb) * b + b / 2, gb).astype(np.float32)
        lim = np.minimum(lim, g)
        out = mix + add * lim[:, None]
        k = float(lim.min())
    pk = float(np.max(np.abs(out)))
    print(f"   sonido_broll: pico {pk:.3f} (base {float(np.max(np.abs(mix))):.3f})"
          + (f" · agregados bajados en {100 * float(np.mean(lim < 0.999)):.2f} % de las muestras (mín ×{k:.2f})" if k < 1 else ""))
    tmp_wav, tmp_mp4 = edit / "_sonido_broll.f32", edit / "_sonido_broll_tmp.mp4"
    out.astype(np.float32).tofile(tmp_wav)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-f", "f32le", "-ar", str(SR), "-ac", str(CH),
                        "-i", str(tmp_wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", str(tmp_mp4)], capture_output=True, text=True)
    tmp_wav.unlink(missing_ok=True)
    if r.returncode:
        print("   !! sonido_broll: ffmpeg falló:\n" + r.stderr[-800:])
        return 1
    os.replace(tmp_mp4, ent)
    st = ent.stat()
    info_p.write_text(json.dumps({"salida": [st.st_size, st.st_mtime_ns], "sonidos": hechos, "agregados_x": round(k, 3)},
                                 ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
