#!/usr/bin/env python
"""juez_verdad_local.py — resuelve EN LOCAL (sin tokens de Claude) los valores de la verdad que el texto no decide.

Uso:  PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/verificar/juez_verdad_local.py [--casos] [--sin-r69] [--modelo qwen3vl8b]
  --casos   solo cuenta los casos (sin GPU, sin servidor)
Por cada caso UNA pregunta CERRADA (letra) con las opciones del esquema (`scripts/comun/esquema_referencia.py`) que combina la
DESCRIPCION escrita por Claude (la del JSON v1, `_v1/`) con 1-3 cuadros del tramo (transiciones: tira de 5 cuadros).
Modelo = Qwen3-VL 8B (llama.cpp CUDA, `banco_c3_llama.py`), DISTINTO de la Gemma E4B que usa el sistema bajo prueba (no es circular).
GPU dentro del candado `scripts/comun/gpu_lock.py` (espera, no lo fuerza).

1) VALIDA en R68: esconde la etiqueta v2 de casos equivalentes (manos/pov/render_3d/2d/placa/producto/persona, medio foto/video/animada,
   tipo de overlay, tipo de transicion), decide el juez y mide el acierto contra la verdad v2 (recall de la clase verdadera y precision de
   la predicha). Una clase con recall o precision < 90 % (o n < 3) NO se confia: en R69 queda `revisar` y fuera del puntaje.
2) RESUELVE R69 (control ciego; solo la verdad y los cuadros: nunca salidas de un sistema): los planos cuyo tipo era `otro`/invalido, los
   overlays sin tipo valido y las transiciones con tipo invalido. Cada valor lleva fuente `juez_local_qwen3vl` y `confianza` (prob. de la letra).
Salidas en `analisis/verdad-referencias/_juez/`: `casos.json` (todo lo respondido), `validacion_R68.json`, `juez_R69.json` (lo que el
comparador aplica con `--incluir-control`), `_informe.md`.
"""
import json
import os
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import esquema_referencia as ESQ  # noqa: E402

VERDAD = RAIZ / "analisis" / "verdad-referencias"
JUEZ = VERDAD / "_juez"
VIDEOS = RAIZ / "referencias" / "verdad"
FUENTE = "juez_local_qwen3vl"
UMBRAL = 0.90
N_MIN = 3
TOK = 140

TIPOS = [("A", "persona", "una persona con la cara visible (habla o actua)"),
         ("B", "manos", "close-up de SOLO manos como objeto principal, sin cara"),
         ("C", "pov", "vista en primera persona de quien filma (pantalla de celular, objeto o lugar frente a el) donde las manos no son lo principal"),
         ("D", "producto", "el producto (caja, sobre, frasco) como protagonista"),
         ("E", "render_3d", "render 3D o imagen generada por IA (personajes, organos, anatomia, fantasia)"),
         ("F", "ilustracion_2d", "ilustracion o dibujo plano 2D"),
         ("G", "placa", "placa de diseno grafico con titulo, textos y boton")]
MEDIOS = [("A", "foto", "imagen quieta (puede tener un zoom lento)"), ("B", "video", "video con movimiento propio de la escena"),
          ("C", "animada", "placa de fondo quieto en la que se mueven textos y producto")]
OVERLAYS = [("A", "cartel", "texto en una caja o placa puesto sobre el video"), ("B", "rotulo", "etiqueta o pastilla pegada a un objeto"),
            ("C", "globo", "globo de historieta"), ("D", "flecha", "flecha"), ("E", "circulo", "circulo o aro de resaltado"),
            ("F", "boton", "boton"), ("G", "sello", "sello o insignia"), ("H", "forma", "otra forma o grafico")]
TRANS = [("A", "luz", "destello de luz calida que tapa el corte"), ("B", "barra_luz", "una barra o franja de luz que barre la imagen"),
         ("C", "disolvencia", "mezcla gradual donde se ven las dos imagenes superpuestas")]


def cargar(p):
    return json.loads(Path(p).read_text(encoding="utf8"))


def opciones_txt(ops):
    return "\n".join(f"{l}) {v}: {d}" for l, v, d in ops)


def prompt_tipo(desc):
    return (f"Un auditor describio este plano de un anuncio asi: «{desc}». Mira el/los cuadro(s) del mismo plano. "
            f"Que tipo de imagen es? Responde solo con una letra.\n{opciones_txt(TIPOS)}\nLetra:")


def prompt_medio(desc):
    return (f"Cuadros sucesivos (separados ~1 s) de un mismo plano. Descripcion del auditor: «{desc}». Es una foto, un video o una placa animada? "
            f"Responde solo con una letra.\n{opciones_txt(MEDIOS)}\nLetra:")


def prompt_overlay(texto, caja):
    t = f" con el texto «{texto}»" if texto else " (sin texto)"
    c = f" en la zona {caja}" if caja else ""
    return (f"El auditor anoto un elemento grafico agregado en edicion sobre el video{t}{c}. Que clase de elemento es? "
            f"Responde solo con una letra.\n{opciones_txt(OVERLAYS)}\nLetra:")


def prompt_trans():
    return ("Estos 5 cuadros consecutivos (0,1 s entre si) cruzan el corte entre dos planos de un anuncio. Que efecto tapa el corte? "
            f"Responde solo con una letra.\n{opciones_txt(TRANS)}\nLetra:")


def muestras(p, n):
    a, b = p["t0"], p["t1"]
    if b - a < 1.5:
        n = 1
    fr = [0.5] if n == 1 else [(i + 1) / (n + 1) for i in range(n)]
    return [round(a + f * (b - a), 3) for f in fr]


def desc_v1(ref, t0):
    d = cargar(VERDAD / "_v1" / f"{ref}.json")
    q = next((p for p in d["planos"] if abs(p["t0"] - t0) < 0.05), None)
    return (q or {}).get("desc") or ""


def construir():
    """lista de casos: dict(id, ref, grupo(R68|R69), clase(tipo|medio|overlay|trans), t, verdad(solo R68), desc/texto, tiempos, ops)"""
    casos = []

    def add(ref, grupo, clase, t, verdad, tiempos, prompt, ops, extra=None):
        casos.append({"id": f"{ref}|{clase}|{t}", "ref": ref, "grupo": grupo, "clase": clase, "t": t, "verdad": verdad,
                      "tiempos": tiempos, "prompt": prompt, "ops": {l: v for l, v, _ in ops}, **(extra or {})})
    # --- R68: etiqueta v2 escondida ---
    for fn in sorted(VERDAD.glob("R68-jj*.json")):
        ref, d = fn.stem, cargar(fn)
        T = d.get("auditado_hasta_s") or 1e9
        ps = [p for p in d["planos"] if p["t0"] < T]
        n_persona = n_video = 0
        for p in ps:
            ti = ESQ.clase_visual(p.get("tipo_imagen"))
            keep = ti in ("manos", "pov", "render_3d", "ilustracion_2d", "producto", "placa")
            if ti == "persona":
                n_persona += 1
                keep = n_persona % 4 == 0
            if keep:
                add(ref, "R68", "tipo", p["t0"], ti, muestras(p, 3), prompt_tipo(desc_v1(ref, p["t0"])), TIPOS)
            m = p.get("medio")
            if m in ("foto", "animada") or (m == "video" and (n_video := n_video + 1) % 9 == 0):
                add(ref, "R68", "medio", p["t0"], m, muestras(p, 3), prompt_medio(desc_v1(ref, p["t0"])), MEDIOS)
        for o in d.get("overlays") or []:
            if o.get("tipo") in ESQ.OVERLAY_TIPO and o["t0"] < T:
                add(ref, "R68", "overlay", o["t0"], o["tipo"], [round((o["t0"] + o["t1"]) / 2, 3)],
                    prompt_overlay(o.get("texto"), o.get("caja")), OVERLAYS)
        for x in d.get("transiciones") or []:
            if x.get("tipo") in ESQ.TRANSICION and x["t"] < T:
                add(ref, "R68", "trans", x["t"], x["tipo"], [max(0.0, round(x["t"] + k * 0.1, 3)) for k in (-2, -1, 0, 1, 2)],
                    prompt_trans(), TRANS)
    # --- R69: lo que el texto no decidio ---
    for fn in sorted(VERDAD.glob("R69-f*.json")):
        ref, d, v1 = fn.stem, cargar(fn), cargar(VERDAD / "_v1" / f"{fn.stem}.json")
        v1t = {round(p["t0"], 2): p.get("tipo_imagen") for p in v1["planos"]}
        for p in d["planos"]:
            orig = v1t.get(round(p["t0"], 2))
            if orig == "otro" or p.get("tipo_imagen") not in ESQ.TIPO_IMAGEN:
                add(ref, "R69", "tipo", p["t0"], None, muestras(p, 3), prompt_tipo(desc_v1(ref, p["t0"])), TIPOS, {"origen": orig})
        for o in d.get("overlays") or []:
            if o.get("tipo") not in ESQ.OVERLAY_TIPO:
                add(ref, "R69", "overlay", o["t0"], None, [round((o["t0"] + o["t1"]) / 2, 3)],
                    prompt_overlay(o.get("texto"), o.get("caja")), OVERLAYS, {"origen": o.get("tipo")})
        for x in d.get("transiciones") or []:
            if x.get("tipo") not in ESQ.TRANSICION:
                add(ref, "R69", "trans", x["t"], None, [max(0.0, round(x["t"] + k * 0.1, 3)) for k in (-2, -1, 0, 1, 2)],
                    prompt_trans(), TRANS, {"origen": x.get("tipo")})
    return casos


def estadisticas(res):
    """por clase de caso (tipo/medio/overlay/trans): recall y precision por valor, sobre los R68 respondidos."""
    out = {}
    for clase in ("tipo", "medio", "overlay", "trans"):
        rs = [r for r in res if r["grupo"] == "R68" and r["clase"] == clase and r.get("pred")]
        vals = sorted({r["verdad"] for r in rs} | {r["pred"] for r in rs})
        o = {}
        for v in vals:
            real = [r for r in rs if r["verdad"] == v]
            dicho = [r for r in rs if r["pred"] == v]
            ok = sum(1 for r in real if r["pred"] == v)
            o[v] = {"n_real": len(real), "aciertos": ok, "recall": round(ok / len(real), 3) if real else None,
                    "n_dicho": len(dicho), "precision": round(sum(1 for r in dicho if r["verdad"] == v) / len(dicho), 3) if dicho else None}
        tot = sum(1 for r in rs if r["pred"] == r["verdad"])
        out[clase] = {"n": len(rs), "acierto": round(tot / len(rs), 3) if rs else None, "por_valor": o}
    return out


def confiable(est, clase, valor):
    v = est.get(clase, {}).get("por_valor", {}).get(valor)
    return bool(v and v["n_real"] >= N_MIN and (v["recall"] or 0) >= UMBRAL and (v["precision"] or 0) >= UMBRAL)


def main(argv):
    t_ini = time.perf_counter()
    casos = construir()
    if "--sin-r69" in argv:
        casos = [c for c in casos if c["grupo"] == "R68"]
    cnt = defaultdict(int)
    for c in casos:
        cnt[(c["grupo"], c["clase"])] += 1
    print("casos:", dict(cnt), flush=True)
    if "--casos" in argv:
        return 0
    import banco_c_comun as C  # noqa: E402
    import banco_c2_qwen25vl as Q  # noqa: E402
    import banco_c3_llama as L  # noqa: E402
    from PIL import Image
    modelo = argv[argv.index("--modelo") + 1] if "--modelo" in argv else "qwen3vl8b"
    JUEZ.mkdir(parents=True, exist_ok=True)
    cache = JUEZ / "_cache"
    t_cpu = time.perf_counter()
    for c in casos:   # cuadros (ffmpeg, CPU) antes de pedir la GPU
        vid = VIDEOS / f"{c['ref']}.mp4"
        c["_img"] = [str(C.cuadro(c["ref"], t, ancho=480, video_path=vid, cache=cache)) for t in c["tiempos"]]
    seg_cuadros = round(time.perf_counter() - t_cpu, 1)
    gguf, mmproj, dyn = L.rutas(modelo, argv)
    Q.URL = f"http://127.0.0.1:{L.PUERTO}"
    res, t_gpu = [], 0.0
    with C.gpu(f"juez_verdad_local {modelo}", espera=0.05) as espera:
        seg_espera = round(espera, 1)
        t1 = time.perf_counter()
        pr, pico, cmd, carga = L.lanzar(L.MOTORES["cuda"], gguf, mmproj, TOK if dyn else 0, 99, 8192, [], JUEZ / "_server.log")
        try:
            for i, c in enumerate(casos):
                ims = [Image.open(p).convert("RGB") for p in c["_img"]]
                letras = list(c["ops"])
                try:
                    letra, probs = Q.M.elegir(None, None, ims, c["prompt"], letras)
                    r = {k: v for k, v in c.items() if k not in ("_img", "prompt")}
                    r.update(pred=c["ops"][letra], confianza=probs[letra], probs={c["ops"][k]: v for k, v in probs.items()})
                except Exception as e:  # noqa: BLE001
                    r = {k: v for k, v in c.items() if k not in ("_img", "prompt")}
                    r.update(pred=None, error=f"{type(e).__name__}: {str(e)[:120]}")
                res.append(r)
                if i % 20 == 0:
                    print(f"  {i}/{len(casos)}", flush=True)
        finally:
            Q.cerrar(pr, pico)
        t_gpu = round(time.perf_counter() - t1, 1)
    (JUEZ / "casos.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
    est = estadisticas(res)
    (JUEZ / "validacion_R68.json").write_text(json.dumps(est, ensure_ascii=False, indent=1), encoding="utf8")
    # --- R69: resuelto vs revisar ---
    sal, resumen = defaultdict(lambda: {"planos": [], "overlays": [], "transiciones": []}), defaultdict(int)
    for r in (x for x in res if x["grupo"] == "R69"):
        ok = r.get("pred") and confiable(est, r["clase"], r["pred"])
        item = {"t": r["t"], "valor": r.get("pred"), "confianza": r.get("confianza"), "fuente": FUENTE,
                "estado": "resuelto" if ok else "revisar", "origen": r.get("origen")}
        k = {"tipo": "planos", "overlay": "overlays", "trans": "transiciones"}[r["clase"]]
        sal[r["ref"]][k].append(item)
        resumen[(r["clase"], item["estado"])] += 1
    (JUEZ / "juez_R69.json").write_text(json.dumps(sal, ensure_ascii=False, indent=1), encoding="utf8")
    seg = round(time.perf_counter() - t_ini, 1)
    L_ = ["# Juez local de la verdad (Qwen3-VL 8B, llama.cpp CUDA)", "",
          f"Casos: {dict((f'{g}/{c}', n) for (g, c), n in cnt.items())}. Segundos: total {seg} · cuadros (CPU) {seg_cuadros} · "
          f"espera del candado {seg_espera} · GPU (carga {carga} + preguntas) {t_gpu}.", "",
          f"## Acierto en R68 (umbral {UMBRAL:.0%} de recall y precision, n >= {N_MIN})", ""]
    for clase, e in est.items():
        L_.append(f"- **{clase}**: n={e['n']} acierto={e['acierto']}")
        for v, s in e["por_valor"].items():
            L_.append(f"    - {v}: recall {s['recall']} ({s['aciertos']}/{s['n_real']}) · precision {s['precision']} (dicho {s['n_dicho']}) -> "
                      f"{'CONFIABLE' if confiable(est, clase, v) else 'no confiable'}")
    L_ += ["", "## R69 (sin mirar ningun sistema)", ""] + [f"- {c}: {e} = {n}" for (c, e), n in sorted(resumen.items())]
    (JUEZ / "_informe.md").write_text("\n".join(L_) + "\n", encoding="utf8")
    print("\n".join(L_))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
