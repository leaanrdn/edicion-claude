# -*- coding: utf-8 -*-
"""mapear_pieza.py — UN comando: clip -> bloque resuelto, apenas llegan los clips de una pieza.

    python scripts/verificar/mapear_pieza.py <TANDA> <pieza> [--ver]

POR QUÉ (auditoría 27-09): el agente de R67-c5 gastó 27 pasos / ~3,7 M tokens sólo para decir
«falta OFERTA» — leyó reglas, movió archivos a mano, transcribió, corrió 3 herramientas sueltas.
Esto hace lo mismo en UNA corrida:

  1. Si hay a-roll en `<pieza>/a-roll/` (visto en R67 c4 y c5), lo mueve a la raíz de la pieza.
     El b-roll MANUAL de un composite (`<pieza>/b-roll/`) no se toca — no es del pipeline estándar.
  2. Transcribe SÓLO esta pieza (Whisper `medium`, saltea lo ya transcripto) — nunca la tanda
     entera: `transcribir.py <TANDA> --solo transcribir` sobre toda la tanda revienta con clips
     mudos de OTRA pieza (IMPREVISTOS §7).
  3. Mapea por DIÁLOGO cada clip contra los bloques `` `[ETIQUETA]` `` de la sección `## N ·` del
     guión de la pieza (`_edicion.json` -> `guion`), con el mismo motor de `qa_clips_generados.py`:
     b-roll mudo/alucinación fuera de la cuenta, tomas repetidas (mismo guión en 2 clips: se elige
     la de mejor score/cadencia y se lista la sobrante), relleno detectado contra el spec
     `_bloques-*.json`, y un clip que cubre DOS bloques juntos (no es una falta).
     NOMBRE = ID (06-10, `scripts/flow/`): un clip que se llama EXACTAMENTE `<id>` o `<id>__vK` (id = `c<N>-<ETIQUETA>`,
     `flow_ids.id_aroll`; p. ej. `c3-DOLOR-1-2.mp4`) se asigna directo a ese bloque ANTES del heurístico por diálogo
     (lo imprime como «~ NOMBRE = ID»); el FINAL CORTADO se sigue verificando. Los clips viejos siguen por diálogo.
  4. Última línea: `LISTO PARA EDITAR` (exit 0) o una `FALTA: <bloque> «texto»` por cada bloque
     sin clip (exit 1) — un bloque que falta nunca se rellena ni se da por bueno solo: se le
     pregunta a Leandro.

`--ver`: SÓLO MIRA — no mueve `a-roll/` ni corre Whisper sobre clips nuevos, mapea con lo que ya
hay en `edit/transcripts/`. Usarlo en una pieza YA EDITADA para no tocarle un archivo.
"""
import json
import os
import re
import subprocess
import sys
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

EDIC = Path(__file__).resolve().parents[2]
for _p in (str(Path(__file__).resolve().parent), str(EDIC)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from _ruta import tanda as _tanda_dir              # noqa: E402  (Downloads/<TANDA>)
from qa_clips_generados import norm, dicho, bloques  # noqa: E402  (motor de mapeo, ya probado)
from editar import duracion                          # noqa: E402  (ffprobe, ya probado)
import fonemas as _fon                               # noqa: E402
sys.path.append(str(EDIC / "scripts" / "flow"))
import flow_ids as _fid                              # noqa: E402  (nombre de archivo = id del bloque)

ALUC = re.compile(r"suscr[ií]b|subt[ií]tul|gracias por ver|amara\.org", re.I)
UMBRAL = 0.30


def leer_cfg(tanda_dir):
    p = tanda_dir / "_edicion.json"
    if not p.exists():
        sys.exit(f"!! no existe {p} — sin _edicion.json no sé qué guión leer")
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        sys.exit(f"!! {p.name} no se pudo leer: {e}")


def cfg_get(cfg, pieza, clave):
    for d in (cfg.get(pieza, {}), cfg.get("_default", {})):
        if clave in d:
            return d[clave]
    return None


def cargar_relleno(guion_path, n):
    """`_bloques-*.json` (el que escribe `armar_bloques.py`) al lado del guión -> etiqueta->relleno.
    Si no existe o no tiene la forma esperada, no rompe: sólo no hay columna de relleno."""
    for f in sorted(guion_path.parent.glob("_bloques-*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            c = (d.get("creativos") or {}).get(str(n))
            if c and isinstance(c.get("relleno"), dict):
                return c["relleno"]
        except Exception:
            continue
    return {}


def mover_aroll(pieza_dir, ver):
    """Paso 1: a-roll en subcarpeta -> raíz de la pieza (R67 c4/c5)."""
    sub = pieza_dir / "a-roll"
    if not sub.is_dir():
        return
    clips = sorted(sub.glob("*.mp4"))
    if not clips:
        return
    if ver:
        print(f"~ {pieza_dir.name}/a-roll/: {len(clips)} clip(s) SIN mover (--ver)")
        return
    for f in clips:
        dst = pieza_dir / f.name
        if dst.exists():
            print(f"!! ya existe {dst.name} en la raíz — dejo el de a-roll/ sin mover")
            continue
        f.rename(dst)
        print(f"  mv a-roll/{f.name} -> {f.name}")
    restantes = list(sub.iterdir())
    if not restantes:
        sub.rmdir()
    else:
        print(f"  ~ a-roll/ no quedó vacía: {[p.name for p in restantes]}")


def transcribir_pieza(tanda_dir, pieza, ver, sin_transcript):
    """Paso 2: Whisper medium, SÓLO esta pieza, SÓLO lo que falta."""
    if not sin_transcript:
        return
    if ver:
        print(f"~ {len(sin_transcript)} clip(s) SIN transcript (--ver, no corro Whisper): "
              + ", ".join(f.stem[:40] for f in sin_transcript))
        return
    print(f"-- transcribiendo {len(sin_transcript)} clip(s) nuevo(s) de {pieza}…")
    # 09-10 (R74): `python` de Git Bash = venv de video-use SIN whisper → transcribir.py moría; Python312 lo tiene.
    py = sys.executable
    try:
        import whisper  # noqa: F401
    except ImportError:
        alt = Path(r"C:/Program Files/Python312/python.exe")
        if alt.exists():
            py = str(alt)
    r = subprocess.run([py, str(EDIC / "transcribir.py"), str(tanda_dir), pieza],
                       env={**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})
    if r.returncode != 0:
        sys.exit(f"!! transcribir.py devolvió {r.returncode} — no mapeo a ciegas")


def tiene_audio(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                        "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return bool(r.stdout.strip())


def es_mudo(p):
    t = dicho(p) or ""
    return len(norm(t).split()) < 6 or bool(ALUC.search(t))


def cadencia(p, clip):
    """fonemas/seg del clip — para desempatar tomas repetidas. None si no se puede medir."""
    dur = duracion(clip)
    if not dur:
        return None
    try:
        f = _fon.fonemas(dicho(p) or "")
    except Exception:
        return None
    return f / dur


def elegir_ganador(grupo, filas_idx, usados_clip, clip_de):
    """Entre clips con el MISMO guión: gana el que ya quedó asignado por score; si ninguno (o los
    dos), el de cadencia más cercana al estándar 112-119/8s."""
    usados = [p for p in grupo if filas_idx[p] in usados_clip]
    if len(usados) == 1:
        return usados[0]
    objetivo = sum(_fon.ESTANDAR) / 2 / 8.0
    candidatos = usados or grupo
    return min(candidatos, key=lambda p: abs((cadencia(p, clip_de[p]) or objetivo) - objetivo))


def main(argv):
    if len(argv) < 2 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    tanda_arg, pieza = argv[0], argv[1]
    ver = "--ver" in argv[2:]

    tanda_dir = _tanda_dir(tanda_arg)
    if not tanda_dir.is_dir():
        sys.exit(f"!! no existe la tanda {tanda_dir}")
    pieza_dir = tanda_dir / pieza
    if not pieza_dir.is_dir():
        sys.exit(f"!! no existe {pieza_dir}")

    cfg = leer_cfg(tanda_dir)
    g = cfg_get(cfg, pieza, "guion")
    if not g:
        sys.exit(f"!! {pieza}: sin \"guion\" en _edicion.json")
    guion_path = Path(g)
    if not guion_path.is_absolute():
        guion_path = (EDIC / g).resolve()
    if not guion_path.exists():
        sys.exit(f"!! no existe el guión {guion_path}")
    md = guion_path.read_text(encoding="utf-8")

    n = cfg_get(cfg, pieza, "n")
    if n is None:
        m = re.search(r"\d+", pieza)
        n = int(m.group()) if m else None
    if n is None:
        sys.exit(f"!! {pieza}: no pude deducir el número de pieza (poné \"n\" en _edicion.json)")
    n = int(n)

    bls = bloques(md, n)
    if not bls:
        sys.exit(f"!! no encontré la sección «## {n} ·» en {guion_path.name}")

    print(f"=== {tanda_dir.name}/{pieza} · sección {n} · {len(bls)} bloques del guión"
          + ("  [--ver: sólo mirar]" if ver else ""))

    # 1 · a-roll en subcarpeta -> raíz
    mover_aroll(pieza_dir, ver)

    # clips de la pieza: sólo la RAÍZ (ni edit/, ni a-roll/ ya movida, ni b-roll/ manual)
    clips = sorted(pieza_dir.glob("*.mp4"))
    if not clips:
        sys.exit(f"!! {pieza}: no hay ningún .mp4 en la raíz")

    # clips SIN pista de audio (b-roll de Veo) no se transcriben: ffmpeg revienta y transcribir.py
    # devuelve 1 (R69 04-10: b-roll suelto en la raíz). Van a `b-roll/` (sin --ver) y quedan fuera.
    sin_audio = [f for f in clips if not tiene_audio(f)]
    if sin_audio:
        print(f"~ {len(sin_audio)} clip(s) SIN pista de audio (b-roll) → `{pieza}/b-roll/`"
              + ("  [--ver: no se mueven]" if ver else ""))
        if not ver:
            (pieza_dir / "b-roll").mkdir(exist_ok=True)
            for f in sin_audio:
                f.rename(pieza_dir / "b-roll" / f.name)
        clips = [f for f in clips if f not in sin_audio]
    if not clips:
        sys.exit(f"!! {pieza}: no hay a-roll con voz en la raíz (sólo b-roll mudo) — pieza VO: "
                 f"usar `scripts/audio/transcribir_vo.py` + `scripts/guion/armar_storyboard.py`, no mapear_pieza")

    # 2 · transcribir sólo lo que falta
    tdir = pieza_dir / "edit" / "transcripts"
    existentes = {p.stem: p for p in tdir.glob("*.json")} if tdir.exists() else {}
    sin_transcript = [f for f in clips if f.stem not in existentes]
    transcribir_pieza(tanda_dir, pieza, ver, sin_transcript)
    existentes = {p.stem: p for p in tdir.glob("*.json")} if tdir.exists() else {}

    fantasmas = [s for s in existentes
                 if not any((pieza_dir / (s + ext)).exists() for ext in (".mp4", ".mov", ".webm"))]
    if fantasmas:
        print(f"~ {len(fantasmas)} transcript(s) FANTASMA (sin .mp4, no cuentan): "
              + ", ".join(s[:40] for s in fantasmas))

    usables = [f for f in clips if f.stem in existentes]
    sin_transcript_final = [f for f in clips if f.stem not in existentes]
    if sin_transcript_final:
        print(f"~ {len(sin_transcript_final)} clip(s) siguen SIN transcript, fuera del mapeo: "
              + ", ".join(f.stem[:40] for f in sin_transcript_final))

    tjs = [existentes[f.stem] for f in usables]
    clip_de = {p: (pieza_dir / (p.stem + ".mp4")) for p in tjs}

    # 3 · b-roll mudo / alucinación, fuera de la cuenta
    mudos = [p for p in tjs if es_mudo(p)]
    if mudos:
        print(f"~ {len(mudos)} clip(s) SIN VOZ (b-roll mudo/alucinación), fuera de la cuenta: "
              + ", ".join(p.stem[:40] for p in mudos))
    hablados = [p for p in tjs if p not in mudos]
    if not hablados:
        sys.exit(f"!! {pieza}: ningún clip con voz para mapear")

    relleno_map = cargar_relleno(guion_path, n)

    # 4 · matriz de scores clip x bloque (una sola vez; de acá salen TANTO las tomas
    # repetidas COMO el mapeo greedy)
    filas = [(p, norm(dicho(p))) for p in hablados]
    filas_idx = {p: i for i, (p, _) in enumerate(filas)}
    matriz = [[SequenceMatcher(None, t, norm(txt)).ratio() for _lab, txt in bls]
              for _, t in filas]

    # 4.bis · tomas repetidas = dos clips cuyo MEJOR bloque es el MISMO (no comparar clip
    # contra clip: un take con relleno pegado baja la similitud directa por debajo de 0,90 y
    # tapaba el retake, R67-c3 27-09 — `Man_discussing_sleep_relief…` (0,84 con relleno) vs.
    # `Man_sharing_personal_experience…` (1,00 sin relleno), los dos mejor con PRODUCTO 3/3)
    mejor_bloque = {}
    for i, fila in enumerate(matriz):
        s = max(fila)
        if s >= UMBRAL:
            mejor_bloque[i] = fila.index(s)
    por_bloque = {}
    for i, j in mejor_bloque.items():
        por_bloque.setdefault(j, []).append(filas[i][0])
    repetidos = [grp for grp in por_bloque.values() if len(grp) > 1]

    # 5 · mapeo greedy clip x bloque (mismo criterio que qa_clips_generados.py)
    pares = sorted(
        ((matriz[i][j], i, j) for i in range(len(filas)) for j in range(len(bls))),
        reverse=True)
    asig, usados_clip, usados_bloque = {}, set(), set()
    # 5.0 · NOMBRE = ID (06-10, `scripts/flow/`): un clip que se llama EXACTAMENTE `<id>` o `<id>__vK`
    # (`flow_ids.id_aroll(n, etiqueta)`, p. ej. `c3-DOLOR-1-2`) va directo a su bloque, antes del heurístico por
    # diálogo. Los clips viejos (`Man_discussing_…_2026….mp4`) no cumplen y siguen por el heurístico de siempre.
    ids_bl = _fid.ids_bloques(n, [lab for lab, _ in bls])  # 11-11: etiqueta repetida → `-B<k>` (H72 ad7)
    for j, (lab, _txt) in enumerate(bls):
        id_ = ids_bl[j]
        hits = sorted((i for i, (p, _) in enumerate(filas) if _fid.es_id(p.stem, id_)),
                      key=lambda i: (_fid.separar_variante(filas[i][0].stem)[1] is not None,
                                     _fid.separar_variante(filas[i][0].stem)[1] or 0))
        if hits:
            asig[j] = (hits[0], matriz[hits[0]][j])
            usados_clip.add(hits[0])
            usados_bloque.add(j)
            print(f"~ NOMBRE = ID: {filas[hits[0]][0].stem[:40]} → {lab}")
            for i in hits[1:]:
                usados_clip.add(i)
                print(f"~ variante sobrante de {id_}: {filas[i][0].stem[:40]}")
    for s, i, j in pares:
        if i in usados_clip or j in usados_bloque or s < UMBRAL:
            continue
        asig[j] = (i, s)
        usados_clip.add(i)
        usados_bloque.add(j)

    # 5.bis · un clip puede cubrir DOS bloques juntos (no es falta): el vecino ya asignado, con
    # su texto pegado al del bloque vacío, sube el score en vez de bajarlo.
    cubiertos_por = {}
    for j in [x for x in range(len(bls)) if x not in asig]:
        for j2 in (j - 1, j + 1):
            if not (0 <= j2 < len(bls)) or j2 not in asig or j2 in cubiertos_por:
                continue
            i2, s2 = asig[j2]
            t2 = filas[i2][1]
            combo = norm(bls[j2][1] + " " + bls[j][1]) if j2 == j - 1 \
                else norm(bls[j][1] + " " + bls[j2][1])
            s_combo = SequenceMatcher(None, t2, combo).ratio()
            if s_combo >= 0.75 or s_combo > s2 + 0.05:
                cubiertos_por[j] = (j2, s_combo)
                break

    # ── reporte: ganador/sobra de cada toma repetida
    perdedores = set()
    for grp in repetidos:
        ganador = elegir_ganador(grp, filas_idx, usados_clip, clip_de)
        perdidos = [p for p in grp if p != ganador]
        perdedores.update(perdidos)
        print(f"~ TOMA REPETIDA ({len(grp)}): usa {ganador.stem[:40]} · sobra "
              + " / ".join(p.stem[:40] for p in perdidos))

    print(f"\n{len(asig) + len(cubiertos_por)}/{len(bls)} bloques mapeados")
    for j, (lab, txt) in enumerate(bls):
        if j in asig:
            i, s = asig[j]
            clip = filas[i][0]
            rel_txt = relleno_map.get(lab)
            nota = ""
            if rel_txt:
                base = SequenceMatcher(None, filas[i][1], norm(txt)).ratio()
                full = SequenceMatcher(None, filas[i][1], norm(txt + " " + rel_txt)).ratio()
                nota = "  +relleno" if full > base + 0.02 else ""
            print(f"  {lab:32.32} {clip.stem[:40]:40.40} {s:.2f}{nota}")
        elif j in cubiertos_por:
            j2, s_combo = cubiertos_por[j]
            print(f"  {lab:32.32} (mismo clip que «{bls[j2][0]}»)              {s_combo:.2f}")
        else:
            print(f"  {lab:32.32} -- SIN CLIP --")

    sobran = [filas[i][0].stem for i in range(len(filas))
              if i not in usados_clip and filas[i][0] not in perdedores]
    if sobran:
        print("~ clips sin bloque (no son toma repetida, mirar): " + ", ".join(x[:40] for x in sobran))

    # FINAL CORTADO (R69 ad4 04-10): un bloque que no entró en 8 s llega con el audio cortado y la similitud
    # igual da ~0,76 → «LISTO». Se exige que las últimas palabras con contenido (≥4 letras) del bloque se oigan.
    cortados = []
    for j, (lab, txt) in enumerate(bls):
        if j not in asig:
            continue
        # sólo palabras con duración real: `anclar` agrega las que faltan con start == end
        try:
            ws = json.loads(Path(filas[asig[j][0]][0]).read_text(encoding="utf-8")).get("words") or []
            dichas = set(norm(" ".join(w["text"] for w in ws if w.get("end", 0) - w.get("start", 0) > 0.01)).split())
        except Exception:
            dichas = set(filas[asig[j][0]][1].split())
        cola = [w for w in norm(txt).split() if len(w) >= 4][-3:]
        if len(cola) >= 2 and sum(w in dichas for w in cola) < 2:
            cortados.append(j)
            print(f"FINAL CORTADO: {lab} — el clip {filas[asig[j][0]][0].stem[:40]} no dice «{' '.join(cola)}» "
                  "(bloque que no entró en 8 s): regenerar más corto o decidir recorte (texto del cliente → Leandro)")

    faltan = [j for j in range(len(bls)) if j not in asig and j not in cubiertos_por]
    if cortados and not faltan:
        return 1
    if faltan:
        for j in faltan:
            print(f"FALTA: {bls[j][0]} «{bls[j][1][:100]}»")
        return 1
    print("LISTO PARA EDITAR")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
