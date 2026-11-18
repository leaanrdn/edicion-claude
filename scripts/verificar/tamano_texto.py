# -*- coding: utf-8 -*-
"""¿El TEXTO en pantalla del entregable es tan grande (y legible) como el de su REFERENCIA?

    .venv-voz/Scripts/python.exe scripts/verificar/tamano_texto.py <entregable.mp4> <referencia.mp4> \
        [--ref-hasta 60] [--fps 1] [--cache-dir DIR]

Mide con OCR (RapidOCR vía `texto_en_video.py --cache`, sin Claude ni Gemini) el ALTO DE CADA LÍNEA de texto
(caja OCR / alto del cuadro) en los dos videos y compara las medianas, separando:
  · TEXTO de edición = líneas con ≥ 8 letras y confianza ≥ 0,80 (subtítulos, carteles, textos en pantalla);
  · se descartan las líneas cortas (etiquetas del frasco, «MENTRA LABS», «60ml»), que no son texto de edición.
ROJO si la mediana del entregable es < 0,85 × la de la referencia, o si alguna línea de edición queda bajo el
piso de LECTURA (`--piso`, default 0,024 del alto = 46 px en 1920).

Nació el 04-10 (Leandro, R68-ad7/ad5: «los textos son más chicos que las referencias… al ser tan chicos son
poco legibles»; medido: ad7 0,028 de alto de letra contra 0,035-0,072 de jj7; el cartel del hook de ad5,
cajas de 0,023). Ningún gate medía el TAMAÑO del texto contra la referencia.
"""
import argparse
import json
import statistics as st
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
from zonas import PISO_LECTURA  # noqa: E402  16-11: UN piso de lectura para tamano_texto y texto_vs_cara_final
OCR = EDIC / "scripts" / "verificar" / "texto_en_video.py"
if str(OCR.parent) not in sys.path:   # texto_vs_cara_final / clasificar_texto (con `python -P` no entra la carpeta del script)
    sys.path.insert(0, str(OCR.parent))

# 07-10 (Leandro: «los textos en pantalla de los videos de referencia salen más chicos de lo ideal, todos. aumentale un
# 20%»): los GENERADORES de texto en pantalla de una réplica (cartel_auto, slideshow_sin_voz, presets_inserts,
# render_ugc robles) apuntan a FACTOR_REF × el alto medido de la referencia. Sólo texto en pantalla, NO subtítulos
# (Leandro). El gate de abajo sigue con su piso (≥ 0,85 × la mediana): la mediana mezcla subtítulos, que no se agrandan.
FACTOR_REF = 1.20   # ⛔ 07-10 SÓLO DATO: el objetivo de tamaño es el ESTÁNDAR FIJO (texto_estandar.py), ya no ×ref


# ── 07-10 ESTÁNDAR FIJO de texto en pantalla (scripts/comun/texto_estandar.py): los carteles (NO subtítulos) del
# ENTREGABLE miden ascendente 49 px ±10 % y margen lateral ≥ 133 px (148 − 15). Rojo SIN declaración.
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
from texto_estandar import ALTO_ASCENDENTE, MARGEN_LATERAL, TOLERANCIA   # noqa: E402
MARGEN_MIN = MARGEN_LATERAL - 15
# La caja del OCR cubre desde la punta del ascendente hasta el fondo de la letra MÁS baja del renglón: con descendentes
# (g j p q y) agrega ~0,28 × el ascendente (Poppins/Montserrat). `K_OCR` = holgura propia de RapidOCR (medida 07-10).
R_DESC = 0.36   # medido sobre Poppins Bold: g 0,37 · j/p/q/y 0,36 del ascendente
K_OCR = 1.0
ALTAS = set("bdfhklt")
BAJAS = set("gjpqyçQ")


def asc_estimado(txt, h_px):
    """ascendente (px) que corresponde a una caja OCR de alto h_px para ese texto; None si el renglón no tiene
    letras altas (sin referencia de ascendente)."""
    if not any(c in ALTAS or c.isupper() or c.isdigit() for c in txt):
        return None
    return h_px / K_OCR / (1 + (R_DESC if any(c in BAJAS for c in txt) else 0.0))


def _casa(l, eventos, pareo=0.6):
    """¿la línea OCR `l` es el texto de algún evento (t0, t1, texto) vivo en su instante (±0,55 s)? La regla de siempre de
    `sin_subtitulos`: el bloque común más largo cubre ≥ 60 % de la línea (el OCR pierde tildes y alguna letra)."""
    from difflib import SequenceMatcher
    from texto_vs_cara_final import norm   # la misma normalización que el gate de texto sobre cara
    n = norm(l["txt"])
    for e in eventos:
        if e[0] - 0.55 <= l["t"] < e[1] + 0.55 and _en_su_lugar(l, e[3] if len(e) > 3 else None):
            m = norm(e[2])
            if SequenceMatcher(None, n, m).find_longest_match(0, len(n), 0, len(m)).size >= max(3, pareo * len(n)):
                return True
    return False


# 16-11 (H77 ad3): el sub dice «activador del metabolismo» MIENTRAS el paquete lo tiene impreso → el rótulo casaba por texto.
# Un evento del ASS se dibuja en su lugar y a su tamaño: centro de la línea OCR en [y_base − 2,2·fs, y_base + 1,2·fs] (sub de 2
# renglones \an2 o centrado) y alto de la caja OCR ≥ 0,40·fs. Medido en H77 (FINAL CLAUDE): subs reales dy −1,4…+0,7·fs y
# alto 0,43-0,68·fs; rótulos +3,7/+6,5/−2,9·fs o alto 0,25-0,37·fs. El alto es relativo al fs del PROPIO evento: un sub quemado
# chico (fs chico) sigue entrando y el gate lo ve.
DY_ASS = (-2.2, 1.2)
H_ASS_MIN = 0.40


def _en_su_lugar(l, geo):
    if not isinstance(geo, dict) or not geo.get("fs"):
        return True
    fs = geo["fs"]
    yc, h = (l["y0"] + l["y1"]) / 2 * 1920, (l["y1"] - l["y0"]) * 1920
    return DY_ASS[0] * fs <= yc - geo["yb"] <= DY_ASS[1] * fs and h >= H_ASS_MIN * fs


def sin_subtitulos(E, ass, pareo=0.6):
    """líneas de OCR que NO son el subtítulo del master.ass (cartel, placa, rótulo, destacado)."""
    from texto_vs_cara_final import leer_ass   # la misma lectura del ASS que el gate de texto sobre cara
    ev = [e[:3] for e in leer_ass(ass)]
    return [l for l in E if not _casa(l, ev, pareo)]


# ── 16-11 (HERRAMIENTA A2, H77 ad1-ad6: 6 de 6 ROJO por el rótulo del paquete VELIA, «ACOMPAÑA», «elmtacsnno»; y la mediana
# de la ref 1 = 0,0177 era su etiqueta «CLINICALLY STUDIED», no sus subtítulos de ~0,04): el gate mide SÓLO el texto que pone
# la EDICIÓN. Antes se medía todo el OCR del cuadro y se tapaba con `--ignorar` por pieza (un regex que crecía pieza a pieza).
def eventos_pieza(edit):
    """[(t0, t1, texto)] que la edición quemó en la pieza: eventos del `master.ass` (sub, eventual; sin la caja) + cada renglón
    de cada cartel (`final_txt*.json` de texto_pantalla: desde/hasta/renglones_texto) + renglones de presets (props.json)."""
    edit = Path(edit)
    ev = []
    if (edit / "master.ass").exists():
        from texto_vs_cara_final import leer_ass
        m = re.search(r"^PlayResY:\s*(\d+)", (edit / "master.ass").read_text(encoding="utf-8", errors="ignore"), re.M)
        k = 1920.0 / float(m.group(1)) if m else 1.0   # y_base y fs del ASS → px de 1920
        ev += [(e[0], e[1], e[2], {"yb": e[4] * k, "fs": e[5] * k}) for e in leer_ass(edit / "master.ass")]
    for js in sorted(edit.glob("final_txt*.json")):
        try:
            d = json.loads(js.read_text(encoding="utf-8"))
        except Exception:
            continue
        t0, t1 = float(d.get("desde") or 0.0), float(d.get("hasta") or 1e9)
        for r in d.get("renglones_texto") or str(d.get("texto", "")).split("\n"):
            if str(r).strip():
                ev.append((t0, t1, str(r).strip()))
    try:
        props = json.loads((edit / "_remotion" / "props.json").read_text(encoding="utf-8"))
        ev += [(0.0, 1e9, str(r.get("texto", ""))) for r in props.get("renglones") or props.get("rs") or [] if r.get("texto")]
    except Exception:
        pass
    return ev


def eventos_ref(ref):
    """Texto de EDICIÓN de la referencia, con lo que ya decidió su análisis (`clasificar_texto` / `eventos_video`, sin Claude):
    eventos = sus overlays (carteles) · words = su voz (`_referencias/edit/transcripts/<ref>.json`; subtítulo = lo que la voz
    dice, `clasificar_texto.cobertura_voz` ≥ MIN_VOZ) · banda = la banda del subtítulo que midió `eventos_video` (y0-y1 + alto
    de letra; sirve aunque la transcripción haya salido traducida, H77). Todo vacío → no se filtra (comportamiento viejo)."""
    ref = Path(ref)
    out = {"eventos": [], "words": None, "banda": None}
    refs = ref.parent
    try:
        d = json.loads((refs / "_analisis" / f"{ref.stem}.json").read_text(encoding="utf-8"))
        out["eventos"] = [(float(o.get("t0") or 0.0), float(o.get("t1") or 1e9), str(o.get("texto", "")))
                          for o in d.get("overlays") or [] if o.get("texto")]
        s = (d.get("eventos") or {}).get("subtitulo") or {}
        if s.get("hay") and s.get("y0") is not None and s.get("y1") is not None and s.get("h_letra"):
            out["banda"] = (float(s["y0"]), float(s["y1"]), float(s["h_letra"]))
    except Exception:
        pass
    try:
        import clasificar_texto as CT
        w = json.loads((refs / "edit" / "transcripts" / f"{ref.stem}.json").read_text(encoding="utf-8")).get("words") or []
        hay, buenas, _ = CT.voz_real(w)
        out["words"] = buenas if hay else None
    except Exception:
        pass
    return out


def solo_edicion(ls, eventos, words=None, banda=None):
    """Las líneas OCR que son texto de edición: casan con un evento (`_casa`), o transcriben la voz en su instante (`words`),
    o están en la banda del subtítulo con su alto de letra (±`H_TOL_SUB` de clasificar_texto). Sin nada con qué separar
    (ni eventos, ni voz, ni banda) devuelve todas: el gate mide como antes."""
    if not eventos and not words and not banda:
        return list(ls)
    if words or banda:
        import clasificar_texto as CT
    out = []
    for l in ls:
        if eventos and _casa(l, eventos):
            out.append(l)
        elif words and CT.cobertura_voz(l["txt"], l["t"], l["t"], words) >= CT.MIN_VOZ:
            out.append(l)
        elif banda:
            y0, y1, hl = banda
            yc, h = (l["y0"] + l["y1"]) / 2, l["y1"] - l["y0"]
            if y0 - 0.01 <= yc <= y1 + 0.01 and abs(h - hl) <= CT.H_TOL_SUB * hl:
                out.append(l)
    return out


def alto_tinta(cap, l):
    """Alto REAL (px a 1080×1920) de la tinta del renglón OCR `l`: recorta su caja, binariza (Otsu) y toma el color
    MINORITARIO como tinta. La caja del OCR no sirve para medir letras (RapidOCR la agranda en proporción al largo del
    renglón: 56-66 px para un ascendente de 49, medido 07-10). None si no se puede."""
    import cv2
    import numpy as np
    cap.set(cv2.CAP_PROP_POS_MSEC, l["t"] * 1000)
    ok, fr = cap.read()
    if not ok:
        return None
    H, W = fr.shape[:2]
    s = H / 1920.0
    bh = (l["y1"] - l["y0"]) * H
    y0, y1 = int(max(0, l["y0"] * H)), int(min(H, l["y1"] * H))   # la caja del OCR ya es MÁS grande que la tinta
    x0, x1 = int(max(0, l["x0"] * W)), int(min(W, l["x1"] * W))
    g = cv2.cvtColor(fr[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
    if g.size == 0:
        return None
    _, b = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    if (b > 0).mean() > 0.5:
        b = 255 - b
    filas = np.where((b > 0).sum(axis=1) >= max(2, 0.004 * (x1 - x0)))[0]
    if not len(filas):
        return None
    return (filas.max() - filas.min() + 1) / s


def _norm(t):
    return re.sub(r"[^0-9a-záéíóúüñ]+", " ", str(t).lower()).strip()


def _presets_de(E):
    """07-10 (Leandro: presets 20 % más grandes): (presets_f de la pieza, {renglones de preset normalizados}).
    Los renglones salen de `_remotion/props.json` (lo quemado); presets_f de `<tanda>/_edicion.json` (default 1,0)."""
    E = Path(E)
    pf, pres = 1.0, set()
    try:
        ed = json.loads((E.parent.parent / "_edicion.json").read_text(encoding="utf-8"))
        pf = float({**(ed.get("_default") or {}), **(ed.get(E.parent.name) or {})}.get("presets_f") or 1.0)
    except Exception:
        pass
    try:
        props = json.loads((E / "_remotion" / "props.json").read_text(encoding="utf-8"))
        for r in props.get("renglones") or props.get("rs") or []:
            if r.get("preset"): pres.add(_norm(r.get("texto", "")))
    except Exception:
        pass
    return pf, pres


def chequeo_estandar(E, ass, video):
    """[(txt, motivo)] de los carteles que se salen del estándar; (None, aviso) si no se puede medir."""
    sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    try:
        import cv2
        carteles = sin_subtitulos(E, ass)
        cap = cv2.VideoCapture(str(video))
    except Exception as ex:   # sin cv2 / sin ASS legible
        return None, f"no se pudo separar subtítulo de cartel ({ex})"
    mal = {}
    pf, pres = _presets_de(E)
    for l in carteles:
        txt = l["txt"]
        h_tinta = alto_tinta(cap, l)
        asc = asc_estimado(txt, h_tinta if h_tinta else (l["y1"] - l["y0"]) * 1920 / 1.15)
        izq, der = l["x0"] * 1080, (1 - l["x1"]) * 1080
        obj = ALTO_ASCENDENTE * (pf if _norm(txt) in pres else 1.0)   # 07-10: presets = estándar × presets_f
        if asc is not None and abs(asc - obj) > TOLERANCIA * obj:
            mal[txt] = f"ascendente ≈ {asc:.0f} px (estándar {obj:.0f} ±{TOLERANCIA * 100:.0f} %)"
        elif min(izq, der) < MARGEN_MIN:
            mal[txt] = f"margen lateral {min(izq, der):.0f} px (< {MARGEN_MIN})"
    return sorted(mal.items()), f"{len(carteles)} línea(s) de cartel medidas"


def lineas(video, fps, cache, hasta=None, minlen=8):
    src = Path(video)
    if hasta:   # 16-11: + tamaño (las refs de H77 se llaman 1.mp4…6.mp4: otra tanda con «1.mp4» reusaba este recorte)
        tmp = Path(tempfile.gettempdir()) / f"_tt_{src.stem}_{src.stat().st_size}_{int(hasta)}.mp4"
        if not tmp.exists() and not cache.exists():   # con la caché hecha no hace falta recortar
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-t", str(hasta), "-an", "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "20", str(tmp)], check=True)
        src = tmp
    if not cache.exists():
        subprocess.run([sys.executable, str(OCR), str(src), "--fps", str(fps), "--cache", str(cache),
                        "--out", str(cache.with_suffix(".out.json"))], capture_output=True, env={**__import__("os").environ,
                                                                                               "PYTHONUTF8": "1"})
    d = json.loads(cache.read_text(encoding="utf-8"))
    return [l for l in d["lineas"] if len(l["txt"].replace(" ", "")) >= minlen and l.get("sc", 0) >= 0.80
            and not ETIQUETA.search(sin_tildes(l["txt"])) and not (IGNORAR and IGNORAR.search(sin_tildes(l["txt"])))]


def cache_ref(ref, cd, hasta):
    """Caché del OCR de la referencia: nombre + TAMAÑO + segundos (16-11: con sólo el nombre, «1.mp4» de otra tanda
    devolvía el OCR de la ref 1 de H77). La usan el gate y cartel_auto."""
    ref = Path(ref)
    return Path(cd) / f"{ref.stem}_{ref.stat().st_size}_{int(hasta)}.ocr.json"


def lineas_ref(ref, fps, cd, hasta):
    """Líneas de TEXTO DE EDICIÓN de la referencia (los primeros `hasta` s). Consumidores: `main` (el gate) y
    `cartel_auto.modo_ocr` (la mediana de la ref, sólo dato)."""
    return solo_edicion(lineas(ref, fps, cache_ref(ref, cd, hasta), hasta), **eventos_ref(ref))


def sin_tildes(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")


import re  # noqa: E402
# La ETIQUETA del frasco Mentra (no es texto de edición; el OCR la lee mal: «DESCANBO», «EQUIIIBRIO»…, 04-10)
ETIQUETA = re.compile(r"desca[nm]|equ[il1ia]{0,3}[lbi]|enfoque|suplemento|alimentari|liquido|industri|argent|mentra\s*labs|60\s*ml",
                      re.I)
IGNORAR = None   # --ignorar «texto de fondo» (lámina del consultorio, rótulos de un 3D): no es texto de edición


def resumen(ls):
    h = sorted(l["y1"] - l["y0"] for l in ls)
    if not h:
        return None
    return {"n": len(h), "med": st.median(h), "p10": h[max(0, len(h) // 10)], "min": h[0]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entregable")
    ap.add_argument("referencia")
    ap.add_argument("--ref-hasta", type=float, default=60.0)
    ap.add_argument("--fps", type=float, default=1.0)
    ap.add_argument("--piso", type=float, default=PISO_LECTURA)  # 16-11: zonas.PISO_LECTURA (el gate texto_vs_cara_final ignora el OCR más chico: escena)
    ap.add_argument("--cache-dir", default=str(Path(tempfile.gettempdir()) / "tamano_texto"))
    ap.add_argument("--ass", help="master.ass del entregable (default: edit/master.ass junto al video o en su carpeta); "
                                  "sirve para separar subtítulo de cartel en el chequeo del ESTÁNDAR")
    ap.add_argument("--sin-estandar", action="store_true", help="omite el chequeo del estándar fijo (sólo piezas anteriores al 07-10)")
    ap.add_argument("--ignorar", help="regex de textos de FONDO que no son de edición (p. ej. 'inflamacion|vestibular'); "
                                      "16-11: casi nunca hace falta, el gate ya mide sólo el texto de edición (--edit-dir)")
    ap.add_argument("--edit-dir", help="carpeta edit/ de la pieza (master.ass + final_txt*.json): sólo se mide ESE texto. "
                                       "Default: la carpeta del entregable si se llama edit/ (el cierre la pasa para FINAL CLAUDE)")
    a = ap.parse_args()
    global IGNORAR
    IGNORAR = re.compile(a.ignorar, re.I) if a.ignorar else None
    cd = Path(a.cache_dir)
    cd.mkdir(parents=True, exist_ok=True)
    # ⛔ 04-10 (R68-ad7): la caché iba sólo por NOMBRE → tras re-quemar el entregable devolvía la medida VIEJA
    # (mismo 56 px antes y después). La clave lleva tamaño + mtime del archivo.
    st_e = Path(a.entregable).stat()
    E = lineas(a.entregable, a.fps, cd / f"{Path(a.entregable).stem}_{st_e.st_size}_{int(st_e.st_mtime)}.ocr.json")
    ed = Path(a.edit_dir) if a.edit_dir else (Path(a.entregable).parent if Path(a.entregable).parent.name == "edit" else None)
    ev_e = eventos_pieza(ed) if ed and ed.is_dir() else []
    n_e = len(E)
    E = solo_edicion(E, ev_e)
    print(f"   sólo texto de edición (16-11): entregable {len(E)} de {n_e} líneas OCR"
          + (f" ({len(ev_e)} eventos de master.ass + carteles)" if ev_e else " — SIN master.ass/carteles: se mide todo"))
    R = lineas_ref(a.referencia, a.fps, cd, a.ref_hasta)
    e, r = resumen(E), resumen(R)
    fmt = lambda x: "—" if not x else (f"mediana {x['med']:.4f} ({x['med'] * 1920:.0f} px) · p10 {x['p10']:.4f} · "
                                       f"mín {x['min']:.4f} · {x['n']} líneas")
    print(f"ENTREGABLE {Path(a.entregable).name}: {fmt(e)}")
    print(f"REFERENCIA {Path(a.referencia).name}: {fmt(r)}")
    rojo = []
    if e and r and e["med"] < 0.85 * r["med"]:
        rojo.append(f"texto {e['med'] / r['med'] * 100:.0f} % del de la referencia (< 85 %)")
    chicas = sorted({l["txt"] for l in E if l["y1"] - l["y0"] < a.piso})
    if chicas:
        rojo.append(f"{len(chicas)} línea(s) bajo el piso de lectura {a.piso:.3f} ({a.piso * 1920:.0f} px): "
                    + " · ".join(f"«{t[:30]}»" for t in chicas[:6]))
    if not a.sin_estandar:
        ent = Path(a.entregable)
        ass = Path(a.ass) if a.ass else next((p for p in (ent.parent / "master.ass", ent.parent / "edit" / "master.ass")
                                              if p.exists()), None)
        if not ass or not ass.exists():
            print("   estándar 07-10: sin master.ass → no se distingue subtítulo de cartel, chequeo del estándar OMITIDO "
                  "(pasar --ass o --sin-estandar)")
        else:
            Ec = solo_edicion(lineas(a.entregable, a.fps, cd / f"{ent.stem}_{st_e.st_size}_{int(st_e.st_mtime)}.ocr.json",
                                     minlen=4), ev_e)   # 16-11: el rótulo del frasco tampoco es «cartel fuera del estándar»
            mal, info = chequeo_estandar(Ec, ass, a.entregable)
            if mal is None:
                print(f"   estándar 07-10: {info}")
            else:
                print(f"   estándar 07-10 (ascendente {ALTO_ASCENDENTE} px ±10 %, margen ≥ {MARGEN_MIN} px): {info}")
                if mal:
                    rojo.append(f"{len(mal)} cartel(es) fuera del ESTÁNDAR FIJO: "
                                + " · ".join(f"«{t[:28]}» {m}" for t, m in mal[:6]))
    if rojo:
        print("!! ROJO — " + " | ".join(rojo))
        return 1
    print("OK — el texto es tan grande como el de la referencia y legible")
    return 0


if __name__ == "__main__":
    sys.exit(main())
