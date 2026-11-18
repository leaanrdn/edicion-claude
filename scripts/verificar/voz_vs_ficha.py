# -*- coding: utf-8 -*-
"""Gate `voz_vs_ficha`: el SEXO de la voz de cada toma contra el del avatar/personaje de la ficha. NO declarable.

    python -P scripts/verificar/voz_vs_ficha.py <T> <pieza>                  # lo que corre el cierre: edit/spine.wav
    python -P scripts/verificar/voz_vs_ficha.py <T> <pieza> --video <mp4>    # auditar un final: aísla la voz (.venv-voz)
    python -P scripts/verificar/voz_vs_ficha.py --clip <mp4> --esperado mujer|hombre   # un clip de Flow antes de editar

rc 0 = verde o no aplica (sin sexo declarado / pieza de dos voces) · rc 1 = ROJO (una toma suena del otro sexo).

⛔ POR QUÉ EXISTE (18-11, H77 ad6 V2, Leandro): VELIA-6 salió de Veo con VOZ DE HOMBRE aunque la cola pedía «voz de
mujer joven»; el pick, `qa_clips_generados`, `mapear_pieza` y el cierre no miraban el sexo de la voz → se entregó.

LA MEDIDA (no F0): el pyin no ve la voz de hombre rasposa (aperiódica, sin tono) y las voces expresivas de Veo se pisan
(hombre P50 hasta 187 Hz, mujer desde 184). Lo que separa es la fracción de energía GRAVE por cuadro,
E(60-160 Hz) / E(60-1000 Hz) (STFT 2048/256 a 16 kHz, sólo cuadros con energía > P95 − 25 dB), mediana por toma.
Medida en ~283 tomas (H64-H77): mujeres ≤ 0,015 · hombres casi siempre ≥ 0,024 · VELIA-6 V2 = 0,060 · VELIA-6 bueno 0,001.
  · mujer esperada → ROJO si graves ≥ 0,035
  · hombre esperado → ROJO sólo con prueba fuerte: graves < 0,002 Y F0 P50 > 200 Y F0 P10 > 165 Hz (hombres de Veo dan graves
    0,003-0,005 con saltos de octava del pyin: la regla floja dio 2 falsos rojos en H71/H73-LEAN)

EL SEXO ESPERADO, en este orden (`sexo_esperado`):
  1. `_edicion.json[adN].voz_sexo` = "mujer" | "hombre" | "mixta" | {"GRUPO": "mujer", …}   ← también es el APAGADO («mixta»)
  2. cola de Flow `<T>/_flow/cola*.json`: `voz` = [PERSONAJE, «voz de mujer…»] de la pieza → por GRUPO de toma
     (`c6-VELIA-6__…` → VELIA; INYECCION ↔ INY por prefijo)
  3. guion: DUALCAST / VOX-POP / «la VO es» / «Cruce de género» / testimonios / «en diálogo» / bloques «VO:» «A:»
     → mixta (varias voces a propósito: no aplica)
  4. guion: 1.er renglón en negrita «**Mujer…» / «**Hombre…» / «**La misma mujer…» / «**El mismo hombre…», o «voz de hombre/mujer»
  5. doc de bloques `*avatar-bloques*.md`: `AVATARS/m …` / `AVATARS/h …` de la sección
  6. PLANOS de la referencia (`_referencias/_analisis/<ref>_PLANOS.json`, `persona.sexo` ≥ 80 %), salvo ANIMADO
  Sin ninguna → «no aplica» (rc 0, visible).

Copié la lectura de spine + timeline de `aire_bloques.py:588-605` (rangos exactos por `frames`) y la sección del guion
de `subs_vs_guion.py::bloques_md`.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from _ruta import tanda as _tanda  # noqa: E402

EDIC = Path(__file__).resolve().parents[2]
VENV_VOZ = Path(os.environ.get("VENV_VOZ") or EDIC / ".venv-voz" / "Scripts" / "python.exe")   # = cierre_pieza.py:128
SR, HOP, NFFT = 16000, 256, 2048
GRAVE, TOTAL = (60, 160), (60, 1000)
MUJER_MAX = 0.035      # mujer esperada: rojo si la mediana de la toma llega a esto (mujeres medidas ≤ 0,015)
# hombre esperado: rojo sólo con prueba FUERTE (graves casi nulos + F0 de mujer en P50 Y en P10). Medido 18-11 en H70-H73 LEAN:
# hombres de Veo con graves 0,003-0,005 y F0 P50 222-398 por saltos de octava del pyin (P10 149-153) → con la regla floja
# (< 0,006 y P50 > 185) eran 2 falsos rojos (H71-LEAN ad7 PRODUCTO-3-3, H73-LEAN ad2 DOLOR-PRODUCTO).
HOMBRE_MIN = 0.002
F0_MUJER, F0_MUJER_P10 = 200.0, 165.0
MIN_CUADROS = 20       # ~0,32 s de cuadros con energía; menos = no se juzga la toma
# piezas de VARIAS voces a propósito (no aplica): dualcast, vox-pop, testimonios (H72-LEAN ad7), consulta en diálogo (H71-LEAN ad2)
MULTIVOZ = re.compile(r"DUALCAST|VOX[- ]?POP|la VO es|Cruce de g[eé]nero|testimonios|personas que hablan|en di[aá]logo|entrevista",
                      re.I)
DIALOGO = re.compile(r"^`\[[^\]]+\]`\s*(?:VO|[A-Z])\s*:", re.M)      # bloque «`[HOOK]` VO: …» / «A: …» = dos que hablan


def _norm(s):
    s = unicodedata.normalize("NFKD", str(s))
    return "".join(c for c in s if not unicodedata.combining(c)).upper().strip()


def grupo(m):
    """`c6-VELIA-6__v2_x103` → VELIA · `c1-PRODUCTO-3__v1` → PRODUCTO · `c2-OFERTA-CTA__v1` → OFERTA-CTA."""
    mm = re.match(r"^c\d+-(.+?)__", m)
    g = mm.group(1) if mm else m
    return _norm(re.sub(r"-\d+$", "", g))


def _sexo_de(t):
    t = _norm(t)
    if re.search(r"\bMUJER|FEMENIN", t):
        return "mujer"
    if re.search(r"\bHOMBRE|MASCULIN|\bVARON\b", t):
        return "hombre"
    return None


def _seccion(md, n):
    """La sección `## n ·` del guion (misma partición que `subs_vs_guion.bloques_md`)."""
    ms = list(re.finditer(r"^## (\d+)\s*·", md, re.M))
    i = next((k for k, m in enumerate(ms) if m.group(1) == str(n)), None)
    if i is None:
        return ""
    return md[ms[i].start(): ms[i + 1].start() if i + 1 < len(ms) else len(md)]


def _intro(sec):
    """Encabezado + descripción de la pieza: hasta el primer bloque `[…]` (los parlamentos no cuentan)."""
    out = []
    for l in sec.splitlines():
        if l.strip().startswith("`["):
            break
        out.append(l)
    return "\n".join(out)


def _cfg(T):
    p = Path(T) / "_edicion.json"
    try:
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    except Exception:
        return {}


def _desde_cfg(v):
    if isinstance(v, str):
        v = v.strip().lower()
        return "mixta" if v == "mixta" else ({"*": v} if v in ("mujer", "hombre") else None)
    if isinstance(v, dict):
        return {(_norm(k) if k != "*" else "*"): str(s).lower() for k, s in v.items()}
    return None


def _cola_personajes(T, n):
    """{PERSONAJE: (sexo, item)} de las colas de Flow de la pieza n (`pieza` = ref6 / ad6 / c6 …). La más nueva manda."""
    out = {}
    colas = sorted((Path(T) / "_flow").glob("cola*.json"), key=lambda p: p.stat().st_mtime)
    for c in colas:
        try:
            d = json.loads(c.read_text(encoding="utf-8"))
        except Exception:
            continue
        items = d.get("items", []) if isinstance(d, dict) else d
        for it in items if isinstance(items, list) else []:
            if not isinstance(it, dict) or not it.get("voz"):
                continue
            num = re.search(r"\d+", str(it.get("pieza") or it.get("carpeta") or ""))
            if not num or int(num.group()) != int(n):
                continue
            v = it["voz"]
            nom, desc = (v[0], " ".join(map(str, v[1:]))) if isinstance(v, list) and v else ("", str(v))
            sx = _sexo_de(desc)
            if nom and sx:
                out[_norm(nom)] = (sx, f"{c.name} {it.get('id')} «{desc[:40]}»")
    return out


def _empareja(g, personajes):
    for k in personajes:
        if len(k) >= 3 and (g.startswith(k) or k.startswith(g)):
            return k
    return None


def sexo_esperado(T, pieza, tomas=()):
    """(esperado, fuente). esperado = {"*": sexo} | {GRUPO: sexo} | "mixta" | None."""
    T = Path(T)
    cfg = _cfg(T)
    c, d = cfg.get(pieza, {}) or {}, cfg.get("_default", {}) or {}
    if c.get("voz_sexo") is not None:
        return _desde_cfg(c["voz_sexo"]), f"_edicion.json[{pieza}].voz_sexo"
    n = c.get("n") or int((re.search(r"\d+", pieza) or re.search(r"\d", "0")).group())
    g = c.get("guion") or d.get("guion")
    gp = (Path(g) if Path(g).is_absolute() else EDIC / g) if g else None
    sec = _seccion(gp.read_text(encoding="utf-8"), n) if gp and gp.exists() else ""
    intro = _intro(sec)
    pers = _cola_personajes(T, n)
    if pers:
        esp, fu = {}, []
        for m in tomas:
            gr = grupo(m)
            k = _empareja(gr, pers)
            if k and gr not in esp:
                esp[gr] = pers[k][0]
                fu.append(f"{gr}←{pers[k][1]}")
        if esp:
            return esp, "cola de Flow: " + " · ".join(fu)
    mv = MULTIVOZ.search(intro) or DIALOGO.search(sec)
    if mv:
        return "mixta", f"guion §{n}: «{mv.group().strip()[:30]}» (varias voces a propósito)"
    for l in intro.splitlines()[1:]:
        m = re.match(r"^\*\*\s*(?:la misma |el mismo |una |un )?(mujer|hombre)\b", l.strip(), re.I)
        if m:
            return {"*": m.group(1).lower()}, f"guion §{n}: «{l.strip()[:50]}»"
    m = re.search(r"voz\s+de\s+\**\s*(mujer|hombre)", intro, re.I)
    if m:
        return {"*": m.group(1).lower()}, f"guion §{n}: «{m.group()}»"
    if gp:
        for ab in sorted(gp.parent.glob("*avatar-bloques*.md")):
            s2 = _seccion(ab.read_text(encoding="utf-8"), n)
            sx = {("mujer" if x.lower() == "m" else "hombre") for x in re.findall(r"AVATARS/([hm]) ", s2, re.I)}
            if len(sx) == 1:
                return {"*": sx.pop()}, f"{ab.name} §{n}: avatar adjunto"
            if len(sx) > 1:
                return "mixta", f"{ab.name} §{n}: avatares de los dos sexos"
    cab = sec.split("\n", 1)[0] if sec else ""
    if not re.search(r"ANIMAD", cab, re.I):
        # la referencia de la pieza: «RÉPLICA ref1» (H77) · «REFERENCIA: O01» / «## 1 · de O01 —» (H70-H73 LEAN) · si no, n
        ids = [m.group(1) for m in (re.search(r"\bref(\d+)\b", cab, re.I),
                                    re.search(r"REFERENCIA:\s*`?([A-Za-z0-9_-]+)", intro),
                                    re.search(r"·\s*de\s+([A-Z]{1,3}\d+)\b", cab)) if m] + [str(n)]
        pl = next((p for p in (T / "_referencias" / "_analisis" / f"{i}_PLANOS.json" for i in ids) if p.exists()), None)
        if pl:
            try:
                cnt = Counter((p.get("persona") or {}).get("sexo") for p in json.loads(pl.read_text(encoding="utf-8")).get("planos", []))
            except Exception:
                cnt = Counter()
            cnt.pop(None, None)
            tot = sum(cnt.values())
            if tot:
                sx, k = cnt.most_common(1)[0]
                if sx in ("mujer", "hombre") and k / tot >= 0.8:
                    return {"*": sx}, f"{pl.name}: persona.sexo {k}/{tot}"
    return None, "sin sexo declarado (ni _edicion.json voz_sexo, ni guion, ni cola, ni avatar, ni PLANOS)"


# ─────────────────────────────────────────────────────────────── la medida

def _cargar(wav):
    import librosa
    y, _ = librosa.load(str(wav), sr=SR)
    return y


def graves_por_cuadro(y):
    """(ratio grave por cuadro, máscara de cuadros con energía, tiempos)."""
    import librosa
    S = np.abs(librosa.stft(y, n_fft=NFFT, hop_length=HOP)) ** 2
    fr = librosa.fft_frequencies(sr=SR, n_fft=NFFT)
    r = S[(fr >= GRAVE[0]) & (fr < GRAVE[1])].sum(0) / (S[(fr >= TOTAL[0]) & (fr < TOTAL[1])].sum(0) + 1e-12)
    db = 10 * np.log10(S.sum(0) + 1e-12)
    hab = db > np.percentile(db, 95) - 25
    return r, hab, np.arange(len(r)) * HOP / SR


def f0_mediana(y, t0, t1):
    """(F0 P50, F0 P10) en Hz del tramo; (0, 0) sin voz con tono."""
    import librosa
    seg = y[int(t0 * SR): int(t1 * SR)]
    if len(seg) < SR // 4:
        return 0.0, 0.0
    f0, vf, _ = librosa.pyin(seg, fmin=70, fmax=450, sr=SR, frame_length=1024, hop_length=HOP)
    v = vf & ~np.isnan(f0)
    return (float(np.median(f0[v])), float(np.percentile(f0[v], 10))) if v.sum() > 10 else (0.0, 0.0)


def tramos(tl):
    """[(take, t0, t1)] en el tiempo del spine/entregable. Igual que `aire_bloques.py:597-605`: con `frames`, exacto
    (acumulado desde `prefijo_s`); sin `frames`, out0/out1."""
    tk = tl.get("takes", [])
    if tk and all("frames" in t for t in tk):
        acc, out = float(tl.get("prefijo_s", 0)), []
        for t in tk:
            out.append((t, acc, acc + t["frames"] / 30.0))
            acc += t["frames"] / 30.0
        return out
    return [(t, float(t["out0"]), float(t["out1"])) for t in tk]


def medir_tomas(y, tl):
    r, hab, t = graves_por_cuadro(y)
    out = []
    for tk, t0, t1 in tramos(tl):
        m = (t >= t0) & (t < t1) & hab
        out.append({"m": tk.get("m", f"take{tk.get('i')}"), "t0": t0, "t1": t1, "n": int(m.sum()),
                    "graves": float(np.median(r[m])) if m.sum() else 0.0, "f0": 0.0})
    return out


def _sexo_de_toma(m, esperado):
    if not isinstance(esperado, dict):
        return None
    return esperado.get(grupo(m)) or esperado.get("*")


def veredicto(med, esperado):
    """Tomas en rojo. `med[i]["f0"]` sólo hace falta en las de hombre esperado con graves bajos (lo llena `revisar`)."""
    rojos = []
    for x in med:
        sx = _sexo_de_toma(x["m"], esperado)
        if not sx or x["n"] < MIN_CUADROS:
            continue
        if sx == "mujer" and x["graves"] >= MUJER_MAX:
            rojos.append({**x, "esperado": "mujer", "suena": "hombre"})
        elif (sx == "hombre" and x["graves"] < HOMBRE_MIN and x.get("f0", 0) > F0_MUJER
              and x.get("f0_p10", 0) > F0_MUJER_P10):
            rojos.append({**x, "esperado": "hombre", "suena": "mujer"})
    return rojos


def aislar(video, dest_dir):
    """Voz aislada del video con `scripts/audio/aislar_voz.py` (Mel-RoFormer «voz», en `.venv-voz`). Sale `<stem>_voz_voz.wav`."""
    subprocess.run([str(VENV_VOZ), str(EDIC / "scripts" / "audio" / "aislar_voz.py"), str(video), "--out", str(dest_dir)],
                   check=True, capture_output=True)
    w = Path(dest_dir) / f"{Path(video).stem}_voz_voz.wav"
    if not w.exists():
        raise SystemExit(f"!! aislar_voz no dejó {w}")
    return w


def revisar(T, pieza, video=None, wav=None):
    """(rc, rojos, mediciones). Lee `edit/spine.wav` (la voz ANTES de la música) o la voz aislada de `video`."""
    T = _tanda(str(T)) if not Path(T).is_absolute() else Path(T)
    e = T / pieza / "edit"
    tlp = e / "timeline.json"
    if not tlp.exists():
        print(f"   no aplica: no hay {tlp} (pieza sin a-roll de tomas)")
        return 0, [], []
    tl = json.loads(tlp.read_text(encoding="utf-8"))
    nombres = [t.get("m", "") for t in tl.get("takes", [])]
    esp, fuente = sexo_esperado(T, pieza, nombres)
    if esp is None or esp == "mixta":
        print(f"   no aplica — {fuente}")
        return 0, [], []
    tmp = None
    if wav is None and video is not None:
        if not VENV_VOZ.exists():
            print(f"!! falta el venv de voz {VENV_VOZ} para aislar la voz de {video} (env VENV_VOZ=<python.exe>)")
            return 1, [], []
        tmp = tempfile.mkdtemp(prefix="voz_vs_ficha_")
        wav = aislar(video, tmp)
    wav = Path(wav) if wav else e / "spine.wav"
    if not wav.exists():
        print(f"   no aplica: no hay {wav}")
        return 0, [], []
    y = _cargar(wav)
    med = medir_tomas(y, tl)
    for x in med:
        if _sexo_de_toma(x["m"], esp) == "hombre" and x["graves"] < HOMBRE_MIN and x["n"] >= MIN_CUADROS:
            x["f0"], x["f0_p10"] = f0_mediana(y, x["t0"], x["t1"])
    rojos = veredicto(med, esp)
    print(f"   sexo esperado {esp} — {fuente}")
    print(f"   medido sobre {wav.name}: {len(med)} tomas · graves P50 por toma "
          + " ".join(f"{grupo(x['m'])[:8]}={x['graves']:.3f}" for x in med))
    for x in rojos:
        print(f"   ROJO  {x['m']}  {x['t0']:.2f}-{x['t1']:.2f} s · graves {x['graves']:.3f}"
              + (f" · F0 {x['f0']:.0f} Hz" if x["f0"] else "")
              + f" → suena a {x['suena'].upper()}, la ficha dice {x['esperado']}")
    if rojos:
        print(f"!! ROJO — {len(rojos)} toma(s) con la voz del otro sexo: otra toma de ese bloque o regenerar el clip "
              f"(`voz_vs_ficha.py --clip <mp4> --esperado {rojos[0]['esperado']}` antes de editarlo). "
              f"Si la ficha está mal: `_edicion.json[{pieza}].voz_sexo`.")
        return 1, rojos, med
    print(f"OK — la voz de las {len(med)} tomas coincide con la ficha")
    return 0, rojos, med


def clip(mp4, esperado):
    """(rojo, graves P50) de un clip de Flow entero, sin aislar. Para frenar ANTES de editar (la cola dice el sexo)."""
    w = Path(tempfile.mkdtemp(prefix="voz_clip_")) / "a.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-vn", "-ac", "1", "-ar", str(SR), str(w)], check=True)
    y = _cargar(w)
    r, hab, t = graves_por_cuadro(y)
    g = float(np.median(r[hab])) if hab.sum() else 0.0
    x = {"m": "*", "t0": 0.0, "t1": float(t[-1]) if len(t) else 0.0, "n": int(hab.sum()), "graves": g, "f0": 0.0}
    if esperado == "hombre" and g < HOMBRE_MIN:
        x["f0"], x["f0_p10"] = f0_mediana(y, 0.0, x["t1"])
    return bool(veredicto([x], {"*": esperado})), g


def main(a):
    if "--clip" in a:
        f = a[a.index("--clip") + 1]
        esp = a[a.index("--esperado") + 1] if "--esperado" in a else "mujer"
        rojo, g = clip(f, esp)
        print(f"{Path(f).name}: graves P50 {g:.3f} · esperado {esp} → {'ROJO (suena del otro sexo)' if rojo else 'ok'}")
        return 1 if rojo else 0
    video = None
    if "--video" in a:
        i = a.index("--video")
        video = a[i + 1]
        a = a[:i] + a[i + 2:]
    if len(a) < 2:
        raise SystemExit(__doc__)
    print(f"===== voz_vs_ficha · {Path(a[0]).name}/{a[1]}")
    rc, _, _ = revisar(a[0], a[1], video=video)
    return rc


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
