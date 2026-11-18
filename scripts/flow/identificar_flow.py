# -*- coding: utf-8 -*-
"""identificar_flow.py — organiza una carpeta de descargas de Flow contra la cola de una tanda (26-10, H29).

    python scripts/flow/identificar_flow.py <carpeta> --tanda H29 [--tandas-ajenas H6,R74,R75] [--seco] [--aplicar]
                                           [--simular <_IDENTIFICACION.json>] [--salida <prefijo>] [--umbral 0.8]
                                           [--desde "AAAA-MM-DD HH:MM"] [--forzar <parte-del-nombre>=<id>]… [--principal]

03-11 (2.ª tanda puesta a mano → al script): b-roll de la tanda va POR ID a `adN/<id>.mp4` y, si ya hay uno,
a `adN/_variantes/<id>__vK.mp4` (K libre); `--principal` = el nuevo pisa al principal y el viejo pasa a `_variantes`
(regeneración corregida: nuevo prompt, avatar adjunto). Gemma mira el CUADRO 0 (la imagen es el opening frame; con el
del medio rechazó 3 clips buenos). Gemma «no» con texto ≥ 0,4 → DUDOSO (lo mira Claude), nunca al banco. `--desde`:
la carpeta de bajadas acumula tandas; `--forzar`: el id que Claude ya confirmó mirando (el texto confunde palabras:
«opening» calzó con «open box» de c1-P05 y era c2-P19 desenroscar).

Método (el que se hizo a mano en H29, 26-10; antes ~60 min, ahora Gemma sólo para lo que el texto no resuelve):
  1. TEXTO (0 tokens, 0 GPU): el título de Flow (sin sello de tiempo, «…» truncado) contra `prompt_video` de la cola
     (inglés; la imagen suelta usa el mismo). Puntaje 0-1 (recall del título ·0,7 + precisión ·0,3). CLARO si el mejor
     ítem de la tanda llega a --umbral (0,8), le saca ≥0,15 al 2.º ítem de OTRO prompt y ninguna tanda ajena lo iguala.
  2. GEMMA local (`leer_frames --local`, 1 cuadro, sí/no ESTRICTO contra `prompt_imagen`) SÓLO si el texto no resuelve:
     puntaje medio (≥0,3), empate de ids con el mismo prompt, o una tanda ajena que lo iguala. <0,3 → ajeno sin Gemma.
  3. a-roll: mp4 de ≥7,5 s con título Woman_/Man_/Audioline_ o ≥7,5 s sin calce claro → Whisper medium contra el
     `audioline` (similitud ≥0,85, FINAL CORTADO, acento; motor de elegir.py). Alucinación «gracias por ver» = b-roll mudo.
  4. Hash contra lo ya puesto en `<T>/adN/` y contra TODO el banco → duplicados (quedan donde están). Si calza con un
     ítem de la tanda (texto/Gemma) gana el calce: va a `adN/` y el banco no se toca; en el .md figura «VIEJO» y el
     ítem sigue en FALTA (es un clip de otra tanda que sirve, no uno generado para éste; decide Leandro).
  5. Ajeno → banco `<categoría>/<origen>_<slug>.mp4` (origen = tanda+video si una cola ajena calza ≥0,6; si no
     `ajeno-<T>`), imágenes → `BANCO…/_IMAGENES-AJENAS-<T>/`, indexado local+Gemma; a-roll ajeno → `<T>/_AJENOS/`;
     dudoso → `<T>/_DUDOSOS/`. Sin --aplicar NO mueve nada (escribe sólo el informe, con sufijo -seco).
  6. `<T>/_IDENTIFICACION[-seco].json` (origen→destino, para deshacer) y `.md` (por video: id→archivos, FALTA).
--simular <manifest>: toma los NOMBRES de un manifiesto previo y busca cada archivo en su destino actual (para probar
el script sobre una carpeta ya organizada); no mueve ni compara contra los destinos de esos mismos archivos.
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
for _p in (str(EDIC / "scripts" / "comun"), str(EDIC / "scripts" / "verificar"), str(EDIC / "scripts" / "flow"), str(EDIC)):
    if _p not in sys.path:
        sys.path.insert(0, _p)
from interprete import asegurar  # noqa: E402
asegurar("numpy", "whisper")

DL = Path.home() / "Downloads"
BANCO = DL / "BANCO CLIPS MENTRA LABS"
STOP = set("the a an and of to in on at it its is her his she he while then no dialogue camera static slow push handheld pov macro shot subtle motion with from into over across toward for by as up down text".split())
HALU = re.compile(r"gracias por ver|suscr[ií]b", re.I)
VERBOS = re.compile(r"discussing|explaining|talking|speaking|presenting|reviewing|comparing|recording|sharing|unpacking|describing|advertising|Audioline", re.I)


def stem(w):
    w = w.lower()
    for s in ("ing", "ed", "es", "s"):
        if w.endswith(s) and len(w) - len(s) >= 3:
            return w[:-len(s)]
    return w


def toks(t):
    return {stem(w) for w in re.findall(r"[A-Za-z]+", t) if w.lower() not in STOP and len(w) > 2}


def titulo(n):
    return re.sub(r"_\d{14}\.\w+$", "", n).replace("…", "").replace("�", "")


def score(tt, pv):
    pt = toks(pv)
    if not pt or not tt:
        return 0.0
    i = len(tt & pt)
    return i / len(tt) * 0.7 + i / len(pt) * 0.3


def sha(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(p)],
                       capture_output=True, text=True, encoding="utf8")
    try:
        s = json.loads(r.stdout).get("streams", [])
        return round(max([float(x.get("duration", 0) or 0) for x in s] or [0]), 2)
    except Exception:
        return 0.0


def cargar_cola(T):
    f = DL / T / "_flow" / "cola.json"
    if not f.exists():          # cola de una tanda ajena: se calcula en memoria, sin escribir en su carpeta
        import pathlib, io, contextlib
        import cola as C
        cap = {}
        orig = pathlib.Path.write_text

        def wt(self, data, *a, **k):
            if self.name == "cola.json":
                cap["d"] = data
                return len(data)
            return orig(self, data, *a, **k)
        pathlib.Path.write_text = wt
        av = sys.argv
        try:
            sys.argv = ["cola.py", T]
            with contextlib.redirect_stdout(io.StringIO()):
                C.main()
        except BaseException:
            return []
        finally:
            pathlib.Path.write_text = orig
            sys.argv = av
        c = json.loads(cap["d"]) if cap else []
    else:
        c = json.loads(f.read_text(encoding="utf-8"))
    return c["items"] if isinstance(c, dict) and "items" in c else c


def categoria(n):
    t = titulo(n).lower()
    man = t.startswith(("man", "woman"))
    if re.search("blood|capill", t): return "oido/circulacion"
    if re.search("brain|nerve|impulse|spark|hair_cells|hair cells", t): return "oido/cerebro-nervio"
    if re.search("fade|fading|flatten|shrink", t): return "alivio/3d"
    if re.search("ear|halo|spiral|cochlea|thermal|wave|glow", t) and not man: return "oido/ciencia"
    if re.search("ginkgo_leaf_dropping|leaves_rotate", t): return "ingredientes/3d"
    if re.search("ginkgo|leaves|leaf|water_drop|daylight", t): return "ingredientes/real"
    if re.search("box", t): return "frasco/unboxing"
    if re.search("bottle|hand", t) and not man and "envelope" not in t: return "frasco/real"
    if re.search("thumb|pill", t): return "pastillas/genericas"
    if re.search("sleep|bed|pillow|awake|tele", t): return "insomnio/ugc"
    if re.search("ear|headphone|pointing|listening|covering|lowers|resigned|lowering", t): return "pitido/ugc"
    return "otros/varios"


def slug(n):
    t = re.sub(r"[^a-z0-9]+", "-", titulo(n).lower()).strip("-")
    return "-".join(t.split("-")[:7])


class Gemma:
    def __init__(self):
        self.carga = None
        self.llamadas = 0

    def sino(self, img, item):
        import leer_frames as L
        if self.carga is None:
            for i in range(6):
                try:
                    self.carga = L.local_cargar()
                    break
                except MemoryError:
                    time.sleep(60)
            self.L = L
        q = ("Be strict. Does this image show the following shot? Subject, person (man/woman, age, hair), action and setting "
             "must all match; if the person is a man or the setting differs, answer no. Shot: " + (item.get("prompt_imagen") or "")[:320]
             + '\nAnswer JSON {"respuesta": "yes or no", "por_que": "<short>"}')
        self.llamadas += 1
        o = self.L.leer_local(self.carga, img, q)
        return str(o.get("respuesta", "")).strip().lower().startswith("y")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--tanda", required=True)
    ap.add_argument("--tandas-ajenas", default="")
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--simular", default="")
    ap.add_argument("--salida", default="")
    ap.add_argument("--umbral", type=float, default=0.8)
    ap.add_argument("--desde", default="", help="sólo archivos bajados desde 'AAAA-MM-DD HH:MM' (la carpeta acumula tandas)")
    ap.add_argument("--forzar", action="append", default=[], help="'<parte del nombre>=<id>': lo que Claude ya miró")
    ap.add_argument("--principal", action="store_true", help="el clip nuevo pisa al principal <id>.mp4 (el viejo pasa a _variantes)")
    a = ap.parse_args()
    if a.aplicar and a.simular:
        sys.exit("--simular no se combina con --aplicar")
    t0 = time.time()
    # 07-11: `--tanda H70` hacía `DL / "H70"` y CREABA `Downloads/H70/` (informe + caché) en vez de usar `H70-LEAN`; esa
    # carpeta literal la toma después `tanda_nombre.dl_o("H70")` antes que la de verdad → se resuelve como el resto.
    import tanda_nombre as TN
    TD = TN.dl_o(a.tanda, estricto=True)
    T = TD.name
    cache = TD / "_flow" / "_ident_cache"
    cache.mkdir(parents=True, exist_ok=True)
    cola = cargar_cola(T)
    ajenas = {x: cargar_cola(x) for x in a.tandas_ajenas.split(",") if x}
    # ---- inventario
    arch = []
    nombres = {}
    if a.simular:
        for r in json.load(open(a.simular, encoding="utf8"))["archivos"]:
            if "B-ROLLS" in r["origen"]:
                p = Path(r["destino"]) if r.get("movido") and r.get("destino") else Path(r["origen"])
                if p.exists():
                    arch.append(p)
                    nombres[str(p).replace("\\", "/")] = r["nombre"]   # el nombre ORIGINAL (en el banco se renombró)
    else:
        arch = sorted(p for p in Path(a.carpeta).iterdir() if p.is_file() and p.suffix.lower() in (".mp4", ".jpg", ".jpeg", ".png"))
        if a.desde:
            t_desde = time.mktime(time.strptime(a.desde, "%Y-%m-%d %H:%M"))
            arch = [p for p in arch if p.stat().st_mtime >= t_desde]
    propios = {str(p).replace("\\", "/") for p in arch}
    prev = {}  # hash -> (path) de lo ya puesto en la tanda (fuera de la carpeta)
    for p in TD.glob("ad*/**/*"):
        if p.is_file() and p.suffix.lower() in (".mp4", ".jpg", ".png") and str(p).replace("\\", "/") not in propios:
            prev[sha(p)] = p
    recs = []
    for p in arch:
        recs.append({"origen": str(p).replace("\\", "/"), "nombre": nombres.get(str(p).replace("\\", "/"), p.name), "ext": p.suffix.lower(), "sha1": sha(p), "dur": probe(p) if p.suffix.lower() == ".mp4" else 0.04})
    # banco por hash (prefiltro por tamaño)
    tams = {Path(r["origen"]).stat().st_size for r in recs}
    hs = {r["sha1"] for r in recs}
    banco = {}
    for p in BANCO.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".mp4", ".jpg", ".png") and p.stat().st_size in tams:
            h = sha(p)
            if h in hs and str(p).replace("\\", "/") not in propios:
                banco.setdefault(h, str(p.relative_to(BANCO)).replace("\\", "/"))
    # ---- a-roll por voz
    items_aroll = {x: [i for i in c if i["tipo"] == "video_aroll"] for x, c in {T: cola, **ajenas}.items()}
    tr_f = cache / "trans.json"
    TR = json.loads(tr_f.read_text(encoding="utf8")) if tr_f.exists() else {}
    modelo = None
    import elegir as E
    from qa_clips_generados import norm
    nw = 0
    for r in recs:
        r["clase"] = None
        if r["ext"] != ".mp4" or r["dur"] < 7.5:
            continue
        h = r["sha1"]
        if h not in TR:
            if modelo is None:
                import transcribir as TT
                modelo = TT.cargar_modelo()
            tmp = tempfile.mkdtemp()
            cp = Path(tmp) / "x.mp4"
            shutil.copy(r["origen"], cp)
            texto, words, _ = TT.transcribir(str(cp), modelo)
            TR[h] = {"texto": texto, "words": words}
            nw += 1
            tr_f.write_text(json.dumps(TR, ensure_ascii=False), encoding="utf8")
        texto, words = TR[h]["texto"], TR[h]["words"]
        d = norm(texto)
        if len(d.split()) < 4 or HALU.search(texto):
            continue
        cands = []
        for x, its in items_aroll.items():
            for it in its:
                al = E.COLA_AUDIO.sub("", it.get("audioline") or "").strip()
                if not al:
                    continue
                rel = (it.get("relleno") or "").strip()
                cs = [norm(al)] + ([norm(al + " " + rel), norm(rel + " " + al)] if rel else [])
                cands.append((max(SequenceMatcher(None, d, c).ratio() for c in cs), x, it))
        if not cands:
            continue
        cands.sort(key=lambda c: -c[0])
        sim, x, it = cands[0]
        cort, _ = E.final_cortado(words, it.get("audioline") or "")
        ac = sorted({m.group(0).lower() for m in E._NEUTRO.finditer(texto)})
        r.update(tipo="a-roll", id=it["id"], pieza=it["pieza"], puntaje=round(sim, 3), tanda_id=x, metodo="whisper+similitud",
                 nota=f"final cortado: {'SI' if cort else 'no'}; acento: {','.join(ac) or 'ninguno'}")
        r["clase"] = "H29" if (x == T and sim >= E.SIM_OK) else ("AJENO-AROLL" if sim >= E.SIM_OK else "DUDOSO")
    if modelo is not None:  # 03-11: Whisper retenía GPU y turno → Gemma (~6 GB) no entraba (SinLocal con 3,7 GB libres)
        del modelo
        import gc
        gc.collect()
        try:
            import torch
            torch.cuda.empty_cache()
        except Exception:  # noqa: BLE001
            pass
        from scripts.comun import gpu_lock
        gpu_lock.soltar_whisper()
    # ---- b-roll / imágenes: texto -> Gemma sólo si hace falta
    brolls = [i for i in cola if i["tipo"] in ("video_broll", "imagen") and (i.get("prompt_video") or i.get("prompt_imagen"))]
    gem = Gemma()
    frames = cache / "frames"
    frames.mkdir(exist_ok=True)
    forz = dict(f.split("=", 1) for f in a.forzar)
    por_id = {i["id"]: i for i in cola}
    for r in recs:
        if r["clase"]:
            continue
        r["tipo"] = "imagen" if r["ext"] != ".mp4" else "b-roll"
        fz = next((v for k, v in forz.items() if k in r["nombre"]), None)
        if fz:   # 03-11: el texto confundió «Hands_opening_bottle_dropper» (c2-P19, desenroscar) con c1-P05 («open box»)
            if fz not in por_id:
                sys.exit(f"--forzar: {fz} no está en la cola de {T}")
            r.update(clase="H29", id=fz, pieza=por_id[fz]["pieza"], metodo="forzado (Claude miró el cuadro)")
            continue
        tt = toks(titulo(r["nombre"]))

        def cand(its):
            out = []
            for it in its:
                if r["ext"] == ".mp4" and it["tipo"] != "video_broll":
                    continue
                pv = it.get("prompt_video") or ""
                if not pv:
                    continue
                out.append((score(tt, pv), it))
            out.sort(key=lambda c: -c[0])
            return out
        cT = cand(brolls)
        cA = max(((s, x, it) for x, c in ajenas.items() for s, it in cand([i for i in c if i["tipo"] in ("video_broll", "imagen")])), key=lambda z: z[0], default=(0, None, None))
        if not cT:
            r["clase"] = "AJENO"; r["metodo"] = "sin candidatos"; continue
        s1, it1 = cT[0]
        pv1 = it1.get("prompt_video")
        s2 = max((s for s, it in cT[1:] if it.get("prompt_video") != pv1), default=0.0)
        empatados = [it for s, it in cT if abs(s - s1) < 1e-6 and s >= 0.3]
        r["puntaje"] = round(s1, 3)
        r["texto_top"] = it1["id"]
        otra = cA[0] >= s1 - 0.02 and cA[0] > 0
        if s1 >= a.umbral and s1 - s2 >= 0.15 and len(empatados) == 1 and not otra:
            r.update(clase="H29", id=it1["id"], pieza=it1["pieza"], metodo="texto")
        elif s1 < 0.3:
            r["clase"] = "AJENO"; r["metodo"] = "texto bajo (sin Gemma)"
        else:
            # 03-11: el CUADRO 0 (la imagen = opening frame del clip); con el del medio Gemma dijo «no» a 3 clips buenos de
            # H29 c2 (en la mitad ya entraba una mano o la caja estaba abierta) y los mandaba al banco
            img = frames / (r["sha1"][:10] + "_c0.jpg")
            if not img.exists():
                ss = ["-ss", "0.10"] if r["ext"] == ".mp4" else []
                subprocess.run(["ffmpeg", "-v", "error", "-y", *ss, "-i", r["origen"], "-frames:v", "1", "-vf", "scale=540:-2", str(img)], check=True)
            ok = None
            for it in (empatados if len(empatados) > 1 else [it1]):
                if gem.sino(img, it):
                    ok = it
                    break
            if ok:
                r.update(clase="H29", id=ok["id"], pieza=ok["pieza"], metodo="texto+gemma sí/no")
                if r["ext"] != ".mp4" and s1 < 0.5:
                    r["clase"] = "DUDOSO"; r["metodo"] += " (imagen con título flojo)"
            elif s1 >= 0.4:   # 03-11: texto alto + Gemma «no» = Gemma se equivoca seguido (H29: 6 de 6) → lo mira Claude, nunca al banco
                r["clase"] = "DUDOSO"; r["metodo"] = "gemma no con texto alto (lo mira Claude)"
            else:
                r["clase"] = "AJENO"; r["metodo"] = "gemma no"
        if r["clase"] == "AJENO":
            r["origen_tanda"] = f"{cA[1].lower()}-{cA[2]['pieza']}" if cA[2] is not None and cA[0] >= 0.6 else f"ajeno-{T.lower()}"
    # ---- duplicados y destinos
    vistos = {}
    for r in recs:
        h = r["sha1"]
        if r["clase"] is None:
            r["clase"] = "AJENO"
        if h in prev:
            r["nota"] = f"idéntico a {str(prev[h]).replace(chr(92), '/').split('Downloads/')[-1]}"
            r["dup"] = True
        elif h in vistos and r["clase"] != "AJENO-AROLL":
            r["nota"] = f"idéntico a {vistos[h]} (misma carpeta)"; r["dup"] = True
        elif h in banco and r["tipo"] != "a-roll" and r["clase"] != "H29":
            r["nota"] = f"ya estaba en el banco como {banco[h]}"; r["dup"] = True
        else:
            if h in banco and r["clase"] == "H29":  # 26-10: el calce con la tanda gana al hash del banco (el banco no se toca)
                r["nota"] = f"también en el banco: {banco[h]}"
            vistos[h] = r["nombre"]
    tomados, con_principal = set(), set()

    def variante_libre(sub, ident, ext):
        k = 1
        while (sub / "_variantes" / f"{ident}__v{k}{ext}").exists() or str(sub / "_variantes" / f"{ident}__v{k}{ext}") in tomados:
            k += 1
        tomados.add(str(sub / "_variantes" / f"{ident}__v{k}{ext}"))
        return sub / "_variantes" / f"{ident}__v{k}{ext}"
    for r in recs:
        if r.get("dup"):
            r["destino"] = None
            r["clase_final"] = "duplicado"
            continue
        c = r["clase"]
        r["clase_final"] = c
        if c == "H29" and r["tipo"] == "b-roll" and r.get("id"):
            # 03-11: por ID, como se venía poniendo a mano: adN/<id>.mp4 y el resto en adN/_variantes/<id>__vK.mp4
            sub = TD / ("ad" + r["pieza"][1:])
            prin = sub / (r["id"] + r["ext"])
            if not prin.exists() and str(prin) not in tomados:
                dst = prin
            elif a.principal and prin.exists() and r["id"] not in con_principal:
                r["desplaza"] = {"de": str(prin).replace("\\", "/"), "a": str(variante_libre(sub, r["id"], r["ext"])).replace("\\", "/")}
                dst = prin
            else:
                dst = variante_libre(sub, r["id"], r["ext"])
            if dst == prin:
                tomados.add(str(prin)); con_principal.add(r["id"])
            r["destino"] = str(dst).replace("\\", "/")
        elif c == "H29":
            sub = TD / ("ad" + r["pieza"][1:]) / ("a-roll" if r["tipo"] == "a-roll" else "")
            r["destino"] = str(sub / r["nombre"]).replace("\\", "/")
        elif c == "DUDOSO":
            r["destino"] = str(TD / "_DUDOSOS" / r["nombre"]).replace("\\", "/")
        elif c == "AJENO-AROLL":
            r["destino"] = str(TD / "_AJENOS" / r["nombre"]).replace("\\", "/")
        elif r["tipo"] == "imagen":
            r["banco"] = f"_IMAGENES-AJENAS-{T}/{r['nombre']}"
            r["destino"] = str(BANCO / r["banco"]).replace("\\", "/")
        else:
            o = r.get("origen_tanda") or f"ajeno-{T.lower()}"
            r["banco"] = f"{categoria(r['nombre'])}/{o}_{slug(r['nombre'])}.mp4"
            r["destino"] = str(BANCO / r["banco"]).replace("\\", "/")
    # ---- aplicar
    if a.aplicar:
        for r in recs:
            if not r.get("destino"):
                continue
            dst = Path(r["destino"])
            if r.get("desplaza"):   # el principal viejo pasa a _variantes antes de poner el nuevo
                Path(r["desplaza"]["a"]).parent.mkdir(parents=True, exist_ok=True)
                shutil.move(r["desplaza"]["de"], r["desplaza"]["a"])
            if dst.exists():
                if sha(dst) == r["sha1"]:
                    r["dup"] = True; r["clase_final"] = "duplicado"; r["nota"] = "ya estaba en destino"; r["destino"] = None
                    continue
                dst = dst.with_name(dst.stem + "__v2" + dst.suffix); r["destino"] = str(dst).replace("\\", "/")
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(r["origen"], str(dst)); r["movido"] = True
        claves = [r["banco"] for r in recs if r.get("movido") and r.get("banco", "").endswith(".mp4")]
        if claves:
            env = dict(os.environ, HF_HUB_OFFLINE="1", PYTHONUTF8="1")
            py = sys.executable
            subprocess.run([py, "scripts/banco/indexar_local.py", "--procesos", "2", "--clips", *claves], cwd=EDIC, env=env, stdout=subprocess.DEVNULL)
            subprocess.run([py, "scripts/banco/indexar_local.py", "--consolidar"], cwd=EDIC, env=env, stdout=subprocess.DEVNULL)
            subprocess.run([py, "scripts/banco/indexar_gemma_local.py", "--solo", ",".join(claves)], cwd=EDIC, env=env, stdout=subprocess.DEVNULL)
    # ---- informe
    pref = a.salida or ("_IDENTIFICACION" + ("" if a.aplicar else "-seco"))
    json.dump({"generado": time.strftime("%F %T"), "tanda": T, "aplicado": a.aplicar, "gemma_consultas": gem.llamadas, "whisper_clips": nw,
               "nota": "deshacer: mover cada destino de vuelta a su origen y después cada desplaza.a de vuelta a desplaza.de", "archivos": recs},
              open(TD / (pref + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    have = defaultdict(list)
    viejo = defaultdict(list)  # 26-10: calza con el ítem pero es un clip VIEJO (hash = banco): sirve, pero no cuenta como generado
    for r in recs:
        if r.get("id") and r["clase_final"] in ("H29", "duplicado"):
            if (r.get("nota") or "").startswith("también en el banco"):
                viejo[r["id"]].append(f"{r['nombre']} (VIEJO, {r['nota'].split(': ', 1)[-1]})")
            else:
                have[r["id"]].append(r["nombre"])
    previos = {}  # ya puestos en adN: por título contra lo asignado
    tit_id = {titulo(r["nombre"]): r["id"] for r in recs if r.get("id") and r["clase"] == "H29"}
    for h, p in prev.items():
        i = tit_id.get(titulo(p.name)) or (p.stem.split("__v")[0] if p.stem.split("__v")[0] in por_id else None)  # 03-11: puesto por id
        for r in recs:
            if r["sha1"] == h and r.get("id"):
                i = r["id"]
        if i:
            have[i].append(p.name + " (ya en " + p.parent.name + ")")
    md = [f"# {T} · identificación de material", "", f"Gemma: {gem.llamadas} consultas · Whisper: {nw} clips nuevos · {'APLICADO' if a.aplicar else 'SECO (nada se movió)'}", ""]
    for n in sorted({i["pieza"] for i in cola}):
        its = [i for i in cola if i["pieza"] == n and i["tipo"] != "imagen_fija"]
        falta = [i["id"].split("-", 1)[1] for i in its if i["id"] not in have]
        md += [f"## {n}", "", "| id | archivos |", "|---|---|"]
        md += [f"| {i['id'].split('-', 1)[1]} | {' · '.join(have[i['id']] + viejo[i['id']]) if have[i['id']] else ('**FALTA** (sirve uno viejo: ' + ' · '.join(viejo[i['id']]) + ')' if viejo[i['id']] else '**FALTA**')} |" for i in its]
        md += ["", f"Tiene {len(its) - len(falta)} de {len(its)} · falta: {', '.join(falta) or 'nada'}", ""]
    md += ["## Fuera de la tanda / dudosos / duplicados", ""]
    for r in recs:
        if r["clase_final"] != "H29":
            md.append(f"- {r['nombre']} · {r['clase_final']} · {r.get('banco') or r.get('nota') or r.get('destino') or ''}")
    (TD / (pref + ".md")).write_text("\n".join(md), encoding="utf-8")
    print(f"{len(recs)} archivos · Gemma {gem.llamadas} consultas · Whisper {nw} · {time.time() - t0:.0f} s · informe {TD / (pref + '.md')}")


if __name__ == "__main__":
    main()
