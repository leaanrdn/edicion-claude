# -*- coding: utf-8 -*-
"""audio_editor.py — V19c: datos de AUDIO del editor de retoques (banco de sonidos, bancos de música, vistas previas) y
lectura del contrato `cambios.sfx` / `cambios.musica`. Lo usan `exportar_editor.py` (datos) y `aplicar_editor.py` (motor).

CONTRATO (cambios/<pieza>; claves ausentes = nada cambia, salida idéntica):
  sfx:    [{id, t, vol_db, archivo?, borrar?}]   LISTA COMPLETA de los sonidos que la pieza tiene que llevar.
            · id de un sonido que ya traía la pieza ("apertura" | "tinnitus" | "ambiente"; salen en `datos.sfx[].id`): se compara
              con lo exportado → se mueve (`t`), cambia de volumen (`vol_db`) o se borra (`borrar:true` o faltando de la lista).
            · id nuevo (cualquiera que NO esté en el export, p. ej. "n1") + `archivo` (nombre del banco, `audio.sfx[].archivo`):
              sonido agregado.
            · `t` = segundo (del video) donde cae el ATAQUE del sonido (no el inicio del archivo): lo resuelve el motor.
            · `vol_db` = nivel respecto de la VOZ en dB (0 = como la voz, −9 = 9 abajo). Agregados y apertura: 50 ms más fuertes
              del sonido contra el p95 de los 50 ms de la voz; tinnitus/ambiente: su definición de siempre (RMS vs voz, −12 / −26).
            · el sonido de APERTURA no se puede borrar (regla de la casa «el sonido de apertura jamás se quita»): se mueve y se
              le cambia el volumen (sfx_vol 0,2-1,0 = hasta ~+2,5 dB sobre el actual).
  musica: {archivo, vol_db}  archivo = ruta relativa a MUSIC/ (como `datos.musica.ruta` / `audio.musica[].archivo`);
          vol_db = nivel respecto de la voz (voz a −14 LUFS fijo) → music_lufs = −14 + vol_db; default de la casa −18 (−32 LUFS).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
SND = EDIC / "SONIDOS"
MUS = EDIC / "MUSIC"
sys.path.insert(0, str(EDIC / "scripts"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

VOZ_LUFS = -14.0
MUSICA_DEF_DB = -18.0              # default de la casa: voz −14 / música −32 LUFS (reglas/TRANSICIONES-RITMO-SONIDO.md)
MUSICA_MIN_DB, MUSICA_MAX_DB = -40.0, 0.0
SFX_MIN_DB, SFX_MAX_DB = -40.0, 3.0
PREVIA_MUSICA_S = 24.0             # recorte de la vista previa de música (desde el segundo 0, que es donde arranca en la pieza)
SFX_DEF_DB = -9.0
# nombres cortos legibles (archivo → nombre). El resto: el nombre del archivo sin extensión.
SFX_NOMBRES = {
    "Bell 2.WAV": "Campana", "Computer Mouse Click.WAV": "Clic de mouse", "Ding.WAV": "Ding",
    "Fast Whoosh 10.WAV": "Whoosh rápido", "Whoosh Large.WAV": "Whoosh grande", "click.WAV": "Clic",
    "pitido-tinnitus-2s-norm.wav": "Pitido 2 s", "Tinnitus 3 7500 Hz Tone .mp3": "Tinnitus 7500 Hz",
    "tinnitus-4000hz.mp3": "Tinnitus 4000 Hz", "Tinnitus Screeching Tone 2.mp3": "Tinnitus chillido",
    "Tinnitus grillos.WAV": "Grillos",
}
SFX_OMITIR = {"Tinnitus 4 4000 Hz Tone.mp3"}       # duplicado byte a byte de tinnitus-4000hz.mp3 (el que usa sonido_broll)
VOL_DEF_SFX = {"Fast Whoosh 10.WAV": -12.0, "Whoosh Large.WAV": -12.0}   # los whooshes pegan fuerte: sugerido más bajo


def _run(cmd):
    return subprocess.run(cmd, capture_output=True, **kwargs_sin_ventana())


def dur(f):
    r = _run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)])
    try:
        return float(r.stdout.decode().strip())
    except ValueError:
        return 0.0


def ataque(f, thr=0.10):
    """segundos hasta la 1.ª muestra al 10 % del pico (la misma regla que fx_pass.onset_s)."""
    import numpy as np
    r = _run(["ffmpeg", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", "48000", "-f", "s16le", "-"])
    a = np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32)
    if not a.size or float(np.abs(a).max()) == 0:
        return 0.0
    return round(int(np.argmax(np.abs(a) >= thr * np.abs(a).max())) / 48000, 4)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")[:48] or "x"


def previa(src, dst, dur_max=None, forzar=False):
    """mp3 mono 32 kHz 48 kb/s (voz y música livianas); dur_max = recorte desde 0. → True si quedó."""
    if not forzar and dst.exists() and dst.stat().st_mtime >= Path(src).stat().st_mtime and dst.stat().st_size > 500:
        return True
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src)] + (["-t", f"{dur_max:g}"] if dur_max else [])
    cmd += ["-vn", "-ac", "1", "-ar", "32000", "-c:a", "libmp3lame", "-b:a", "48k", str(dst)]
    return _run(cmd).returncode == 0 and dst.exists()


def banco_sfx(adir, forzar=False):
    out = []
    for f in sorted(SND.iterdir(), key=lambda x: x.name.lower()):
        if not f.is_file() or f.suffix.lower() not in (".wav", ".mp3") or f.name in SFX_OMITIR:
            continue
        d = f"sfx-{slug(f.stem)}.mp3"
        if not previa(f, adir / d, None, forzar):
            continue
        out.append({"archivo": f.name, "nombre": SFX_NOMBRES.get(f.name, f.stem.strip()), "dur": round(dur(f), 2),
                    "ataque": ataque(f), "vol_def": VOL_DEF_SFX.get(f.name, SFX_DEF_DB), "previa": f"audio/{d}"})
    return out


def _nombre_musica(rel):
    n = Path(rel).stem
    n = re.sub(r"\s*-?\s*Short version", "", n, flags=re.I)
    n = re.sub(r"\(\d{4,}\)", "", n)
    return re.sub(r"\s+", " ", n.replace("_", " ")).strip()


def banco_musica(tanda, adir, forzar=False):
    """MUSIC/ (casa) + MUSIC/monton/ + las referencias de ESTA tanda (MUSIC/referencias/<T>-*.wav)."""
    cand = [(f, "Casa") for f in sorted(MUS.glob("*.*"))]
    cand += [(f, "Montón") for f in sorted((MUS / "monton").glob("*.*"))]
    cand += [(f, f"Referencia {tanda}") for f in sorted((MUS / "referencias").glob(f"{tanda}-*.*"))]
    out = []
    for f, grupo in cand:
        if f.suffix.lower() not in (".wav", ".mp3", ".m4a", ".flac"):
            continue
        rel = f.relative_to(MUS).as_posix()
        d = f"mus-{slug(rel.replace('/', '-').rsplit('.', 1)[0])}.mp3"
        if not previa(f, adir / d, PREVIA_MUSICA_S, forzar):
            continue
        nom = _nombre_musica(rel)
        if grupo.startswith("Referencia"):
            nom = f"Ref. {Path(rel).stem.split('-', 1)[-1]}"
        out.append({"archivo": rel, "nombre": nom, "grupo": grupo, "dur": round(dur(f), 1), "previa": f"audio/{d}",
                    "previa_s": min(PREVIA_MUSICA_S, round(dur(f), 1))})
    return out


def bancos(tanda, out_dir, forzar=False):
    """→ dict para `editor.json` clave `audio`; escribe las vistas previas en <out_dir>/audio/."""
    adir = Path(out_dir) / "audio"
    adir.mkdir(parents=True, exist_ok=True)
    sfx, mus = banco_sfx(adir, forzar), banco_musica(tanda, adir, forzar)
    peso = sum(f.stat().st_size for f in adir.glob("*.mp3"))
    return {"sfx": sfx, "musica": mus, "musica_def_db": MUSICA_DEF_DB, "voz_lufs": VOZ_LUFS,
            "sfx_db": [SFX_MIN_DB, SFX_MAX_DB], "musica_db": [MUSICA_MIN_DB, MUSICA_MAX_DB], "peso_mb": round(peso / 1e6, 2)}


# ---------------------------------------------------------------- lectura del fx (apertura movida)
def ataque_pedido(fx):
    """`--apertura-ataque X` dentro del fx de _edicion.json → X (s) o None."""
    t = str(fx).split()
    for i, k in enumerate(t):
        if k == "--apertura-ataque" and i + 1 < len(t):
            try:
                return float(t[i + 1])
            except ValueError:
                return None
    return None


def fx_con_ataque(fx, ataque_s):
    """fx con `--apertura-ataque` puesto (None o el ataque de fábrica 0,087 → lo saca)."""
    t, out, i = str(fx).split(), [], 0
    while i < len(t):
        if t[i] == "--apertura-ataque":
            i += 2
            continue
        out.append(t[i])
        i += 1
    if ataque_s is not None:
        out += ["--apertura-ataque", f"{ataque_s:.3f}"]
    return " ".join(out)


def _frames_db(a, sr, ms=50):
    import numpy as np
    k = int(sr * ms / 1000)
    m = len(a) // k
    if not m:
        return np.zeros(0)
    return 10 * np.log10(np.mean(np.square(a[:m * k].reshape(m, k)), axis=1) + 1e-12)


def ref_voz_db(a, sr):
    """p95 de los RMS de 50 ms (> −40 dB) = la voz activa de la pieza (misma definición que sfx_retoques.py)."""
    import numpy as np
    f = _frames_db(a, sr)
    f = f[f > -40]
    return float(np.percentile(f, 95)) if len(f) else -20.0


def nivel50_db(a, sr):
    f = _frames_db(a, sr)
    return float(f.max()) if len(f) else -60.0


# ---------------------------------------------------------------- datos de la pieza
def completar(res, voz_ref_db=None, vol_apertura_db=None):
    """Agrega a `res['sfx']` / `res['musica']` (de capas_audio) los campos del contrato: id, t, vol_db, borrable, ataque."""
    n = {}
    for s in res.get("sfx") or []:
        tipo = s.get("tipo") or "sfx"
        if tipo == "agregado":          # ya trae id / t / vol_db (de edit/_sfx_retoques.json)
            s.update({"t": s["ataque"], "borrable": True, "movible": True})
            continue
        n[tipo] = n.get(tipo, 0) + 1
        s["id"] = {"whoosh": "apertura"}.get(tipo, tipo) + (str(n[tipo]) if n[tipo] > 1 else "")
        if tipo == "whoosh":
            s["vol_db"] = vol_apertura_db
            s["borrable"] = False
        else:
            s["ataque"] = s.get("ataque", s["t0"])
            s["vol_db"] = -float(s["db_bajo_voz"]) if s.get("db_bajo_voz") is not None else None
            s["borrable"] = True
        s["t"] = s["ataque"]
        s["movible"] = True
    m = res.get("musica")
    if m:
        m["vol_db"] = round(float(m["lufs"]) - VOZ_LUFS, 1) if m.get("lufs") is not None else MUSICA_DEF_DB
    return res


# ---------------------------------------------------------------- aplicar (motor)
TOL_T, TOL_DB = 0.004, 0.05
EXISTENTES = ("apertura", "tinnitus", "ambiente")


def _f(x, defecto=None):
    try:
        return float(x)
    except (TypeError, ValueError):
        return defecto


def _leer_json(f):
    try:
        return json.loads(Path(f).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _banco_sfx_nombres():
    return {f.name.lower(): f.name for f in SND.iterdir() if f.is_file() and f.name not in SFX_OMITIR}


def plan(C, D, e, p, fx_actual, sonido_broll_cfg, dur_video, avisos):
    """Traduce `cambios.sfx` / `cambios.musica` a los archivos del motor. NO escribe nada.
    → dict(cambia_sfx, cambia_mus, sfx_ret (obj para edit/sfx_retoques.json), fx (nuevo fx de _edicion o None),
           sb (dict nuevo de `sonido_broll` o None), musica ((ruta_relativa, vol_db) o None), copiados)."""
    out = {"cambia_sfx": False, "cambia_mus": False, "sfx_ret": None, "fx": None, "sb": None, "musica": None, "copiados": []}
    ant = _leer_json(Path(e) / "sfx_retoques.json") or {}
    ant_ag, ant_ex = ant.get("agregar") or [], dict(ant.get("existentes") or {})
    # ---------------- SONIDOS
    if "sfx" in C:
        Dm = {s["id"]: s for s in (D.get("sfx") or []) if s.get("id")}
        Cm = {}
        for s in C.get("sfx") or []:
            if s.get("id"):
                Cm[s["id"]] = s
        ex, ag = {k: dict(v) for k, v in ant_ex.items()}, []
        fx = fx_actual
        for i, d in Dm.items():                                    # lo que la pieza ya traía
            if d.get("tipo") not in ("whoosh", "tinnitus", "ambiente", "agregado"):
                continue
            c = Cm.get(i)
            borrar = c is None or bool(c.get("borrar"))
            if d.get("tipo") == "agregado":
                continue                                           # los agregados se reconstruyen abajo desde C
            if borrar:
                if i == "apertura":
                    avisos.append("!! sonido de APERTURA: no se borra (regla de la casa «el sonido de apertura jamás se quita»): se ignora")
                else:
                    ex.setdefault(i, {})["borrar"] = True
                continue
            ex.get(i, {}).pop("borrar", None)
            t, vol = _f(c.get("t")), _f(c.get("vol_db"))
            dt = (t - float(d["t"])) if t is not None else 0.0
            if abs(dt) > TOL_T:
                if i == "apertura":
                    fx = fx_con_ataque(fx, max(0.0, t))
                    if t > 1.5:
                        avisos.append(f"!! apertura: el sonido de apertura acompaña el zoom-out (0,0-0,3 s); en {t:g} s suena suelto")
                else:
                    ex.setdefault(i, {})["desp"] = round(float(ex.get(i, {}).get("desp", 0.0)) + dt, 3)
            if vol is not None and d.get("vol_db") is not None and abs(vol - float(d["vol_db"])) > TOL_DB:
                if i == "apertura":
                    import apertura_editor as AP
                    a = AP.leer(fx)
                    nuevo = a["sfx_vol"] * 10 ** ((vol - float(d["vol_db"])) / 20)
                    lim = min(AP.SFX_VOL_MAX if hasattr(AP, "SFX_VOL_MAX") else 1.0, max(AP.SFX_VOL_MIN, nuevo))
                    if abs(lim - nuevo) > 1e-9:
                        avisos.append(f"!! apertura: volumen pedido {vol:+g} dB fuera de rango (sfx_vol {nuevo:.2f}); queda en {lim:.2f} "
                                      f"({20 * __import__('math').log10(lim / a['sfx_vol']):+.1f} dB sobre el actual)")
                    a["sfx_vol"] = round(lim, 3)
                    fx, cop = AP.escribir(fx, a)
                    out["copiados"] += cop
                else:
                    ex.setdefault(i, {})["vol_db"] = round(max(SFX_MIN_DB, min(SFX_MAX_DB, vol)), 1)
        nombres = _banco_sfx_nombres()
        for i, c in Cm.items():                                    # agregados (ids nuevos o ya agregados antes)
            if i in Dm and Dm[i].get("tipo") != "agregado":
                continue
            if c.get("borrar"):
                continue
            arch = nombres.get(str(c.get("archivo") or (Dm.get(i) or {}).get("archivo") or "").lower())
            t = _f(c.get("t"))
            if arch is None or t is None:
                avisos.append(f"!! sonido {i}: falta archivo del banco o t ({c.get('archivo')!r}, t={c.get('t')!r}): se ignora")
                continue
            if t < 0 or (dur_video and t > dur_video - 0.05):
                avisos.append(f"!! sonido {i} «{arch}»: t={t:g} s cae fuera del video ({dur_video:.2f} s): se ignora")
                continue
            vol = _f(c.get("vol_db"), SFX_DEF_DB)
            ag.append({"id": i, "archivo": arch, "t": round(t, 3), "vol_db": round(max(SFX_MIN_DB, min(SFX_MAX_DB, vol)), 1)})
        ag.sort(key=lambda x: (x["t"], x["id"]))
        ex = {k: v for k, v in ex.items() if v}
        if ag != sorted(ant_ag, key=lambda x: (x["t"], x["id"])) or ex != {k: v for k, v in ant_ex.items() if v} or fx != fx_actual:
            out["cambia_sfx"] = True
            out["sfx_ret"] = {"agregar": ag, "existentes": ex}
            if fx != fx_actual:
                out["fx"] = fx
            # tinnitus/ambiente/agregados corren dentro de sonido_broll.py: con `"sonido_broll": false` no correrían
            if (ag or ex) and sonido_broll_cfg is False:
                out["sb"] = {"tinnitus": False, "ambiente": False}
                avisos.append("sonido_broll estaba apagado: se reemplaza por {tinnitus:false, ambiente:false} (sigue sin tinnitus ni ambiente, "
                              "pero deja correr los sonidos del editor)")
    # ---------------- MÚSICA
    m = C.get("musica")
    if isinstance(m, dict) and m:
        d = D.get("musica") or {}
        ruta0 = str(d.get("ruta") or d.get("archivo") or "").replace("\\", "/")
        ruta = str(m.get("archivo") or ruta0).replace("\\", "/")
        if not (MUS / ruta).exists():                      # la página puede mandar sólo el nombre del archivo (`datos.musica.archivo`)
            if Path(ruta).name.lower() == Path(ruta0).name.lower():
                ruta = ruta0
            else:
                hits = [q.relative_to(MUS).as_posix() for q in MUS.rglob(Path(ruta).name)
                        if not any(x.startswith("_") for x in q.relative_to(MUS).parts)]
                ruta = hits[0] if len(hits) == 1 else ruta
        vol = _f(m.get("vol_db"), d.get("vol_db", MUSICA_DEF_DB))
        vol = max(MUSICA_MIN_DB, min(MUSICA_MAX_DB, vol))
        cambia_ruta = ruta.lower() != ruta0.lower()
        cambia_vol = abs(vol - float(d.get("vol_db", MUSICA_DEF_DB))) > TOL_DB
        if cambia_ruta or cambia_vol:
            f = MUS / ruta
            if not f.exists():
                avisos.append(f"!! música «{ruta}»: no existe en MUSIC/: se ignora")
            else:
                out["cambia_mus"], out["musica"] = True, (ruta, round(vol, 1))
                if vol > -10:
                    avisos.append(f"!! música a {vol:+g} dB de la voz: casi tan fuerte como ella (la casa va a −18)")
                dm = dur(f)
                if dur_video and dm < dur_video - 0.1:
                    avisos.append(f"música «{ruta}» dura {dm:.1f} s y el video {dur_video:.1f} s: suena una vez, con degradé, y el resto queda sin música")
    return out
