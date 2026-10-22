# -*- coding: utf-8 -*-
"""leer_guion.py — CEREBRO capa 1 (LECTURA): parte lo que dice la pieza en oraciones alineadas a las palabras del
timeline y las etiqueta (bloque del arco, TENSIÓN, remate con cara, visibles, enumeración).

    python scripts/cerebro/leer_guion.py <TANDA> <pieza> [--rehacer] [--modelo gemini-3.8-flash] [--local]

Escribe `Downloads/<TANDA>/<pieza>/edit/_lectura.json` (esquema: `analisis/CEREBRO-EDICION.md`). Los índices w0/w1 son
SIEMPRE los de `edit/timeline.json` → `words` (segundos de SALIDA). Sin timeline.json (pieza VO/slideshow) sale con
código 2: fuera de alcance v1.

Por qué: cada script de edición decide su capa solo; la capa 2/3 del cerebro necesita saber, por oración, qué se
puede mostrar, dónde hay intriga (sin b-roll) y dónde el final vale por la CARA. Eso se LEE (criterio), una vez por
pieza, con UNA llamada de texto a Gemini (`scripts/comun/gemini.py`: rotación de claves, registro de uso); 0 tokens de
Claude. Si el JSON vuelve inválido: 1 reintento y después Gemma local (`leer_frames.local_cargar`, sólo texto).
Caché por contenido: SHA-256(oraciones + versión del prompt) → `analisis/_cache-cerebro/<sha>.json`.
Override: `edit/_lectura_override.json` = lista de {i, <claves>} que pisa claves de esas oraciones al final.
"""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DOWN = RAIZ.parent
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
sys.path.insert(0, str(RAIZ))

VERSION_PROMPT = "v3"
CACHE = RAIZ / "analisis" / "_cache-cerebro"
BLOQUES = ("HOOK", "DOLOR", "SEMILLA", "PRODUCTO", "PRUEBA", "OFERTA", "CTA", "OTRO")
PESOS = ("identidad", "prueba", "mecanismo", "demo", "producto", "dato", "sintoma", "objeto")
MAX_PAL = 38          # una "oración" sin puntuación más larga que esto se parte en la coma/pausa más cercana

PROMPT = """Sos el lector de guiones de un estudio de anuncios UGC de respuesta directa (Mentra Labs: gotero sublingual para el tinnitus; también puede ser otra marca del estudio). Te paso las ORACIONES de un video ya editado, cada una con sus palabras numeradas [índice]palabra. Devolvé SÓLO un JSON (sin texto alrededor) que etiquete cada oración.

Formato exacto:
{"oraciones":[{"i":0,"bloque":"HOOK","tension":[{"w0":0,"w1":5,"por":"..."}],"remate_con_cara":false,"por_remate":"","visibles":[{"w":3,"texto":"frasco","gatillo":1,"peso":"producto"}],"enumeracion":null}, ...]}
Una entrada por oración, en orden, todas. Los índices w, w0, w1 son los de las palabras que te paso (globales, inclusive).

DEFINICIONES
- bloque: HOOK (abre, frena el scroll: miedo/curiosidad; sólo las primeras oraciones) · DOLOR (lo que el espectador vive/sufre) · SEMILLA (consecuencia futura, lo que pasa si sigue así, o el giro «hay otra explicación») · PRODUCTO (qué es y cómo actúa: mecanismo, ingredientes, vía) · PRUEBA (testimonio, resultado, colectivo, autoridad) · OFERTA (garantía, descuento, envío, pack) · CTA (pedido de acción: link, comprá) · OTRO. Si el video es un testimonio sin ese arco, elegí el más cercano.
- tension: la INTRIGA ANTES de entregar el contenido: bucle abierto, anticipo, pregunta que se responde después, «esperá», «lo que pasó después…», «y sabés qué», «hay algo que nadie te dice». Es un TRAMO de palabras (puede ser parte de una oración, una entera o varias seguidas); termina donde se entrega lo prometido. [] si no hay. No marques como tensión la simple descripción de un dolor ni la explicación ya entregada. Sé selectivo: lo normal es que 1 de cada 4-5 oraciones tenga tensión, no todas.
- remate_con_cara: true si el FINAL de la oración vale por QUIÉN lo dice: resultado en 1.ª persona («y hoy duermo»), emoción, reclamo, opinión personal, CTA dicho a cámara. false si es información que se puede ilustrar sin perder nada (mecanismo, dato, descripción, enumeración de opciones, explicación). Sé estricto: en un video típico sólo 1 de cada 4-5 oraciones lo cumple (el testimonio en 1.ª persona, el reclamo, el cierre). por_remate: motivo breve (vacío si false).
- visibles: palabras que nombran algo que se puede MOSTRAR en imagen (no abstracciones). Para cada una el gatillo (1-8): 1 objeto/producto nombrado · 2 demostración/imperativo («mirá») · 3 mecanismo/proceso interno/anatomía/ingrediente (cóclea, sangre, nervio, ginkgo) · 4 dato/número/consecuencia cuantificada · 5 síntoma/estado (sensación o escena: «no podés seguir una charla») · 6 resultado/after-state («se calmó», «duermo») · 7 producto/marca/CTA (frasco, pack, marca) · 8 lo que la oración da por obvio (deíctico sin antecedente: «este gotero», «esta cajita»). `w` = índice de la palabra clave. `texto` = esa palabra. `peso` ∈ identidad (la voz no dice quién/qué es y el ojo lo pregunta) · prueba (afirma un resultado que no puede probar) · mecanismo · demo · producto · dato · sintoma · objeto (redundancia pura: la voz nombra una cosa cotidiana y mostramos eso). Máximo 3 por oración; sólo las que de verdad ganan imagen. [] si la oración es opinión, emoción o reaseguro.
- enumeracion: si la oración lista (3 o más cosas separadas por comas o «uno, dos, tres») ítems visibles uno tras otro, {"w0":..,"w1":..,"items":[{"w":..,"texto":".."},..]}; si no, null.

Respondé en español en los campos «por». No inventes índices fuera de rango.

ORACIONES:
"""


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def log(m):
    print(m, file=sys.stderr)


def cargar_palabras(pieza_dir):
    """Palabras en tiempo de SALIDA (resuelve `prefijo_s`) vía linea_tiempo.palabras; None si la pieza no aplica."""
    sys.path.insert(0, str(RAIZ / "scripts" / "cerebro"))
    import linea_tiempo as LT
    try:
        pal = LT.palabras(pieza_dir.parent.name, pieza_dir.name)
    except LT.NoAplica:
        return None
    raw = json.loads((pieza_dir / "edit" / "timeline.json").read_text(encoding="utf-8"))["words"]
    return [{"text": x["text"], "s": float(x["s"]), "e": float(x["e"]), "take": r.get("take")}
            for x, r in zip(pal, raw)]


def partir_oraciones(pal):
    """Parte por . ? ! … y cambio de toma; una tira sin puntuación > MAX_PAL se parte en la coma más cercana al medio."""
    res, ini = [], 0
    for k, w in enumerate(pal):
        fin = re.search(r"[.?!…]+[\"'»”)]*$", w["text"]) is not None
        cambio = k + 1 < len(pal) and pal[k + 1]["take"] != w["take"] and w["take"] is not None
        if fin or cambio or k == len(pal) - 1:
            res.append((ini, k))
            ini = k + 1
    out = []
    for a, b in res:
        while b - a + 1 > MAX_PAL:
            medio = (a + b) // 2
            cand = [j for j in range(a + 5, b - 4) if pal[j]["text"].endswith((",", ";", ":"))]
            c = min(cand, key=lambda j: abs(j - medio)) if cand else medio
            out.append((a, c))
            a = c + 1
        out.append((a, b))
    return out


def texto_prompt(pal, ors):
    lin = []
    for i, (a, b) in enumerate(ors):
        pw = " ".join(f"[{k}]{pal[k]['text']}" for k in range(a, b + 1))
        lin.append(f"#{i} ({pal[a]['s']:.1f}-{pal[b]['e']:.1f}s) {pw}")
    return "\n".join(lin)


def validar(js, pal, ors):
    """-> lista normalizada de len(ors) o lanza ValueError."""
    if isinstance(js, list):
        js = {"oraciones": js}
    lst = js.get("oraciones") if isinstance(js, dict) else None
    if not isinstance(lst, list):
        raise ValueError("falta «oraciones»")
    por_i = {}
    for x in lst:
        if isinstance(x, dict) and isinstance(x.get("i"), int):
            por_i[x["i"]] = x
    if len(por_i) < len(ors) or any(i not in por_i for i in range(len(ors))):
        raise ValueError(f"faltan oraciones ({len(por_i)} de {len(ors)})")
    out = []
    for i, (a, b) in enumerate(ors):
        x = por_i[i]
        bl = str(x.get("bloque", "OTRO")).upper()
        bl = bl if bl in BLOQUES else "OTRO"
        ten = []
        for t in x.get("tension") or []:
            w0, w1 = t.get("w0"), t.get("w1")
            if not (isinstance(w0, int) and isinstance(w1, int)):
                raise ValueError(f"oración {i}: tensión sin índices")
            w0, w1 = max(w0, a), min(w1, b)
            if w1 < w0:
                raise ValueError(f"oración {i}: tensión fuera de rango")
            ten.append({"w0": w0, "w1": w1, "por": str(t.get("por", ""))[:160]})
        vis = []
        for v in x.get("visibles") or []:
            w = v.get("w")
            if not isinstance(w, int) or not a <= w <= b:
                raise ValueError(f"oración {i}: visible fuera de rango ({w})")
            g = v.get("gatillo")
            g = g if isinstance(g, int) and 1 <= g <= 8 else None
            pe = v.get("peso") if v.get("peso") in PESOS else "objeto"
            vis.append({"w": w, "texto": pal[w]["text"].strip("—-.,;:¿?¡!…\"'"), "gatillo": g, "peso": pe})
        enu = x.get("enumeracion")
        if enu:
            try:
                enu = {"w0": max(int(enu["w0"]), a), "w1": min(int(enu["w1"]), b),
                       "items": [{"w": int(it["w"]), "texto": str(it.get("texto", ""))} for it in enu.get("items", [])
                                 if isinstance(it.get("w"), int) and a <= it["w"] <= b]}
            except (KeyError, TypeError, ValueError):
                enu = None
        rc = bool(x.get("remate_con_cara"))
        out.append({"bloque": bl, "tension": ten, "remate_con_cara": rc,
                    "por_remate": str(x.get("por_remate", ""))[:160] if rc else "",
                    "visibles": vis, "enumeracion": enu or None})
    return out


def llamar_gemini(prompt, modelo, pal, ors):
    import gemini
    gemini.instrumentar()
    gemini.os.environ.setdefault("MENTRA_TAREA", "cerebro-lectura")
    ultimo = None
    for intento in (1, 2):
        r = gemini.preguntar([prompt], modelos=[modelo] if modelo else None, temperatura=0, timeout=180, presupuesto=420,
                             log=log)
        try:
            return validar(r["json"], pal, ors), r["modelo"]
        except ValueError as e:
            ultimo = e
            log(f"   ! JSON inválido (intento {intento}): {e}")
    raise ValueError(f"JSON inválido dos veces: {ultimo}")


def llamar_local(prompt, pal, ors):
    sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
    import leer_frames as LF
    carga = LF.local_cargar()
    try:
        M, modelo, proc = carga[:3]
        txt, _ = M.preguntar(modelo, proc, [], prompt, max_nuevos=4000)
    finally:
        carga[4].__exit__(None, None, None)
    txt = txt.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return validar(json.loads(txt), pal, ors), LF.MODELO_LOCAL


def aplicar_override(oraciones, ruta):
    if not ruta.exists():
        return 0
    n = 0
    for o in json.loads(ruta.read_text(encoding="utf-8")):
        for x in oraciones:
            if x["i"] == o.get("i"):
                x.update({k: v for k, v in o.items() if k != "i"})
                n += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--rehacer", action="store_true", help="ignora el caché")
    ap.add_argument("--modelo", default=None)
    ap.add_argument("--local", action="store_true", help="directo a Gemma local")
    a = ap.parse_args()
    pdir = _dlx(a.tanda, True) / a.pieza
    pal = cargar_palabras(pdir)
    if not pal:
        print(f"{a.tanda}/{a.pieza}: sin edit/timeline.json (pieza VO/slideshow): fuera de alcance v1")
        sys.exit(2)
    ors = partir_oraciones(pal)
    cuerpo = texto_prompt(pal, ors)
    sha = hashlib.sha256((VERSION_PROMPT + "\n" + cuerpo).encode("utf-8")).hexdigest()[:24]
    cf = CACHE / f"{sha}.json"
    desde_cache = False
    modelo_usado = None
    if cf.exists() and not a.rehacer:
        c = json.loads(cf.read_text(encoding="utf-8"))
        etq, modelo_usado, desde_cache = c["etiquetas"], c["modelo"], True
    else:
        prompt = PROMPT + cuerpo
        etq = None
        from interprete import asegurar   # el `python` de Git Bash no trae truststore/torch: se relanza solo
        asegurar(*(("torch",) if a.local else ("truststore", "google.genai")))
        if not a.local:
            try:
                etq, modelo_usado = llamar_gemini(prompt, a.modelo, pal, ors)
            except Exception as e:  # noqa: BLE001
                log(f"   ! Gemini falló ({str(e)[:200]}); respaldo Gemma local")
        if etq is None:
            etq, modelo_usado = llamar_local(prompt, pal, ors)
        CACHE.mkdir(exist_ok=True)
        cf.write_text(json.dumps({"modelo": modelo_usado, "version": VERSION_PROMPT, "etiquetas": etq},
                                 ensure_ascii=False), encoding="utf-8")
    oraciones = []
    for i, ((w0, w1), e) in enumerate(zip(ors, etq)):
        oraciones.append({"i": i, "texto": " ".join(p["text"] for p in pal[w0:w1 + 1]), "w0": w0, "w1": w1,
                          "t0": round(pal[w0]["s"], 2), "t1": round(pal[w1]["e"], 2), **e})
    nov = aplicar_override(oraciones, pdir / "edit" / "_lectura_override.json")
    out = {"pieza": f"{a.tanda}/{a.pieza}", "modelo": modelo_usado, "fuente_palabras": "edit/timeline.json",
           "prompt": VERSION_PROMPT, "oraciones": oraciones}
    (pdir / "edit" / "_lectura.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for o in oraciones:
        t = "".join(f" [T:{x['w0']}-{x['w1']}]" for x in o["tension"])
        vis = ",".join(f"{v['texto']}({v['gatillo']},{v['peso']})" for v in o["visibles"]) or "-"
        pr = " ".join(o["texto"].split()[:8])
        print(f"{o['i']} {o['t0']:.1f}-{o['t1']:.1f} {o['bloque']}{t}{' [CARA]' if o['remate_con_cara'] else ''} "
              f"visibles={vis} «{pr}…»")
    print(f"→ {len(oraciones)} oraciones · tensión {sum(1 for o in oraciones if o['tension'])} · cara "
          f"{sum(1 for o in oraciones if o['remate_con_cara'])} · visibles {sum(len(o['visibles']) for o in oraciones)} · "
          f"{modelo_usado}{' (caché)' if desde_cache else ''}{f' · override {nov}' if nov else ''}")


if __name__ == "__main__":
    main()
