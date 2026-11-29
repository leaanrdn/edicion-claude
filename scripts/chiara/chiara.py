"""chiara.py (29-11, HERRAMIENTA) — UN SOLO armador para los videos 3D de Chiara (marca personal, estilo Pixar, Omni en Flow).

Un video = UN JSON (`Downloads/<carpeta>/video.json`; ejemplo vivo: `scripts/chiara/ejemplos/v6-la-ex.json`). De ahí sale TODO, sin
copiar ni editar código por video:
  prompts   → `<carpeta>/_work/textos.md` en el formato CORTO del V1 (estilo → escena 1 línea → personajes → «Cada una mira a la
              persona con la que habla; nadie mira a cámara.» salvo el CTA → SHOTS con la emoción de la cara → voces + ACCENT
              rioplatense + «perfect lipsync» + sin texto). Pasa ANTES el filtro «menores» (`filtro_menores.json`): reemplaza o FALLA.
  cola      → `<carpeta>/_flow/cola.json` para Cola Flow (lista con SU proyecto de Flow: `proyecto`; Omni 1.2 Flash 720p ×1 9:16 por
              ingredientes; imágenes Nano Banana 2.1 «Medio»; bajada 1080p a `flow/<prefijo>-<id>.mp4`). Cargar:
              `python -I scripts/flow/puente_flow.py cola <carpeta> --reemplazar` → `… empezar` (MCP cola-flow: `cola` + `mando empezar`).
  palabras · base · audio · final · tira · x112  → el MONTAJE de armar_v6.py (Whisper por palabra → base → voz aislada + PIXY slowed
              → subs NEGATIVO (o normales con --subs normales) → ×vel). Salida `FINAL CLAUDE/CHIARA/<salida>[-subs-normales][-x112].mp4`.
  todo      = palabras base audio final x112.

  python -I scripts/chiara/chiara.py <video.json> prompts|cola|palabras|base|audio|final|tira|x112|todo [--work DIR] [--fin DIR]
      [--subs normales] [--sin-filtro]
Copiado de: CHIARA-V6-2026-11-29/armar_v6fmt.py (prompts) y armar_v6.py (montaje), V1 armar_cola.py (cola). Test:
`python -I scripts/verificar/test_chiara.py`.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DOWNLOADS = Path(os.environ.get("CHIARA_DOWNLOADS", r"C:/Users/user/Downloads"))
FILTRO = AQUI / "filtro_menores.json"

# ---------- formato CORTO (V1 → V6). Un JSON puede pisar cualquiera con "estilo" / "fin" / "mirada" ----------
ESTILO = ("Fotograma de película de animación 3D de estudio clásico (personajes originales), proporciones apelativas, ojos con doble "
          "destello (catchlight), cejas muy expresivas, subsurface scattering suave, pelo con groom, materiales PBR, 24 fps, lente de 50 mm, "
          "luz motivada con fuente visible en cuadro, vertical 9:16. Micro-actuación: parpadeos, peso corporal real, nada rígido. ")
FIN = ("ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural, hablan rápido. perfect lipsync. Sin música. "
       "Sin texto, subtítulos, letras ni interfaz en pantalla.")
MIRADA = "Cada una mira a la persona con la que habla; nadie mira a cámara. "
CHIARA_INGR = "CH MADRE CHIARA"          # su cara 3D, ya subida en Flow
PROYECTO_DEF = "f498d226-5f03-4774-9cca-8af49502585e"   # «Chiara V5» (Flow, leaaroldan)


def _sin_tildes(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


# ======================================================================= FILTRO «menores»
class Rechazo(Exception):
    pass


def reglas_filtro(ruta: Path = FILTRO) -> list[dict]:
    d = json.loads(ruta.read_text(encoding="utf-8"))
    out = []
    for r in d["reglas"]:
        out.append({**r, "rx": re.compile(r["buscar"], re.IGNORECASE)})
    return out


def filtrar(texto: str, reglas: list[dict], donde: str = "") -> tuple[str, list[str], list[str]]:
    """→ (texto seguro, cambios, errores). Aplica las reglas en orden; reemplazo null = error (no hay alternativa genérica)."""
    cambios, errores = [], []
    for r in reglas:
        def sub(m, r=r):
            if r["reemplazo"] is None:
                errores.append(f"{donde}: «{m.group(0).strip()}» → {r['motivo']}")
                return m.group(0)
            rep = r["reemplazo"]
            t0 = m.group(0).lstrip(", ")
            if t0[:1].isupper() and rep[:1].islower():
                rep = rep[:1].upper() + rep[1:]
            cambios.append(f"{donde}: «{m.group(0).strip()}» → «{rep.strip(', ')}» ({r['motivo']})")
            return rep
        texto = r["rx"].sub(sub, texto)
    return texto, cambios, errores


def filtrar_video(v: dict, reglas: list[dict] | None = None) -> tuple[dict, list[str]]:
    """Filtra TODO texto del video (personajes, escenas, imágenes, shots, voces, guion). Error → Rechazo con la lista entera."""
    reglas = reglas if reglas is not None else reglas_filtro()
    v = json.loads(json.dumps(v))
    cambios, errores = [], []

    def f(s, donde):
        t, c, e = filtrar(s, reglas, donde)
        cambios.extend(c)
        errores.extend(e)
        return t
    for k in list(v.get("personajes", {})):
        v["personajes"][k] = f(v["personajes"][k], "personaje " + k)
    for k in list(v.get("escenas", {})):
        v["escenas"][k] = f(v["escenas"][k], "escena " + k)
    for im in v.get("imagenes", []):
        im["prompt"] = f(im["prompt"], "imagen " + im["id"])
    for c in v["clips"]:
        for campo in ("shots", "voces"):
            if c.get(campo):
                c[campo] = f(c[campo], f"{c['id']} {campo}")
        if c.get("guion"):
            c["guion"] = [[q, f(l, f"{c['id']} guion")] for q, l in c["guion"]]
    if errores:
        raise Rechazo("FILTRO «menores» (scripts/chiara/filtro_menores.json): no se manda nada. Cambiá esto en el JSON:\n  - "
                      + "\n  - ".join(errores))
    return v, cambios


# ======================================================================= JSON del video
def cargar(ruta: Path) -> dict:
    v = json.loads(Path(ruta).read_text(encoding="utf-8"))
    for k in ("carpeta", "prefijo", "rotulo", "personajes", "escenas", "clips", "salida"):
        if k not in v:
            raise SystemExit(f"{ruta}: falta «{k}»")
    ids = [c["id"] for c in v["clips"]]
    if len(set(ids)) != len(ids):
        raise SystemExit(f"{ruta}: ids de clip repetidos {ids}")
    for c in v["clips"]:
        if int(c["dur"]) not in (4, 6, 8, 10):
            raise SystemExit(f"{c['id']}: dur {c['dur']} (Omni: 4, 6, 8 o 10 s)")
        if c["escena"] not in v["escenas"]:
            raise SystemExit(f"{c['id']}: escena «{c['escena']}» no está en escenas")
        for p in c.get("personajes", []):
            if p not in v["personajes"]:
                raise SystemExit(f"{c['id']}: personaje «{p}» no está en personajes")
    if sum(1 for c in v["clips"] if c.get("cta")) > 1:
        raise SystemExit("más de un clip con cta: true")
    return v


def carpeta(v: dict) -> Path:
    return DOWNLOADS / v["carpeta"]


def ingredientes(v: dict, c: dict) -> list[str]:
    """Chiara (su cara) si está en el clip + las hojas de personajes del video si aparece alguien más. El clip puede fijarlos."""
    if c.get("ingredientes"):
        return list(c["ingredientes"])
    pers = c.get("personajes", [])
    out = [v.get("chiara_ingrediente", CHIARA_INGR)] if any(p.startswith("CHI") for p in pers) else []
    if any(not p.startswith("CHI") for p in pers):
        out += [f"{v['rotulo']} {im['id']}" for im in v.get("imagenes", [])]
    return out


def prompt_clip(v: dict, c: dict) -> str:
    pers = "".join(v["personajes"][p] for p in c.get("personajes", []))
    mir = "" if c.get("cta") else v.get("mirada", MIRADA)
    return (f"{v.get('estilo', ESTILO)}{v['escenas'][c['escena']]}{pers}{mir}{c['shots']} {c['voces']} {v.get('fin', FIN)}")


def textos(v: dict) -> str:
    out = []
    for im in v.get("imagenes", []):
        adj = im.get("adjuntos") or []
        out.append(f"## {v['rotulo']} {im['id']} (imagen, Nano Banana, " + (("adjuntos: " + " + ".join(adj)) if adj else "sin adjuntos")
                   + ")\n" + im["prompt"] + "\n")
    for c in v["clips"]:
        out.append(f"## {v['rotulo']} {c.get('n', c['id'])} · {c['dur']} s · ingredientes: {' + '.join(ingredientes(v, c))}\n"
                   f"{prompt_clip(v, c)}\n")
    return "\n".join(out)


COMILLAS = re.compile(r"«([^»]+)»")


def guion(c: dict) -> list[tuple[str, str]]:
    """(quién, línea) del clip: `guion` explícito (lo que DICE el clip generado) o las «…» del shot con `hablan` (CH = Chiara)."""
    if c.get("guion"):
        return [(q, l) for q, l in c["guion"]]
    citas = COMILLAS.findall(c.get("shots", ""))
    hab = c.get("hablan") or []
    if len(hab) != len(citas):
        raise SystemExit(f"{c['id']}: «hablan» tiene {len(hab)} y el shot {len(citas)} frases entre «»: {citas}")
    return list(zip(hab, citas))


def cola(v: dict) -> dict:
    """La cola de Cola Flow: lista con SU proyecto (no frena por tarjetas viejas del proyecto), Omni 720p ×1, imágenes 2.1 «Medio»."""
    pre, T = v["prefijo"], v["carpeta"]
    items = []
    img_ids = {}
    for im in v.get("imagenes", []):
        iid = f"{pre}-IMG-{im['id']}"
        img_ids[f"{v['rotulo']} {im['id']}"] = iid
        ren = f"{v['rotulo']} {im['id']}"
        items.append({"id": iid, "pieza": pre, "carpeta": ".", "tipo": "imagen", "prompt_imagen": im["prompt"], "prompt_video": None,
                      "derivada_de": None, "depende_de": [], "titulo": ren, "etiqueta": iid, "ren": ren,
                      "destino": f"Downloads/{T}/flow/{iid}.jpg", "adjuntos": list(im.get("adjuntos") or []),
                      "modelo_imagen": im.get("modelo", "Nano Banana 2.1"), "calidad_imagen": im.get("calidad", "Medio"),
                      "copias": None, "modelo": None, "dur": None, "iniciar": None})
    for c in v["clips"]:
        ing = ingredientes(v, c)
        items.append({"id": f"{pre}-{c['id']}", "pieza": pre, "carpeta": ".", "tipo": "video_aroll", "prompt_imagen": None,
                      "prompt_video": prompt_clip(v, c), "derivada_de": None, "depende_de": [img_ids[i] for i in ing if i in img_ids],
                      "titulo": f"{v['rotulo']} {c.get('n', c['id'])}", "etiqueta": c.get("n", c["id"]), "ren": None,
                      "destino": f"Downloads/{T}/flow/{pre}-{c['id']}.mp4", "modo": "Ingredientes", "adjuntos": [],
                      "ingredientes": ing, "iniciar": None, "copias": 1, "modelo": "omni", "dur": f"{int(c['dur'])} s",
                      "guion": " ".join(l for _, l in guion(c))})
    return {"tanda": T, "origen": "chiara.py", "proyecto": v.get("proyecto", PROYECTO_DEF), "ignorar_ajenas": True,
            "resolucion_minima": v.get("resolucion", "720p"), "bajarVideos": True, "piezas": {pre: {"carpeta": "."}}, "items": items}


# ======================================================================= MONTAJE (= armar_v6.py, parametrizado)
W, H, FPS = 1080, 1920, 30
UF = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft/Windows/Fonts"
FONT = str(UF / "Montserrat-Bold.ttf")
MUSICA = Path(r"C:/Users/user/Downloads/PIXY - LEGACY (Slowed down).mp3")
AISLAR = [str(Path(r"C:/Users/user/Downloads/EdicionClaude/.venv-voz/Scripts/python.exe")),
          r"C:/Users/user/Downloads/EdicionClaude/scripts/audio/aislar_voz.py"]
BLANCO, AMARILLO = (255, 255, 255), (255, 229, 0)
SUB_Y, SUB_PX = 960, 56
ENLACE = {"a", "de", "en", "el", "la", "las", "les", "con", "esa", "eso", "y", "que", "no", "son", "te", "lo", "ya", "un", "tu",
          "mis", "por", "si"}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, errors="ignore")
    if r.returncode:
        sys.exit("ERROR:\n" + r.stderr[-3000:])
    return r.stderr


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def dur_de(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout)


def limpiar(w):
    return re.sub(r"^[¿¡«\"]+|[?!.,»\"]+$", "", w)


def alinear(gt, wt):
    sm = difflib.SequenceMatcher(None, gt, [w[0] for w in wt], autojunk=False)
    t = [None] * len(gt)
    for op, a, b, c, d in sm.get_opcodes():
        if op == "equal" or (op == "replace" and b - a == d - c):
            for k in range(b - a):
                t[a + k] = (wt[c + k][1], wt[c + k][2])
        elif op == "replace":
            s0, s1 = wt[c][1], wt[d - 1][2]
            for k in range(b - a):
                t[a + k] = (s0 + (s1 - s0) * k / (b - a), s0 + (s1 - s0) * (k + 1) / (b - a))
    for i in range(len(t)):
        if t[i] is None:
            prev = next((t[j][1] for j in range(i - 1, -1, -1) if t[j]), 0.0)
            nxt = next((t[j][0] for j in range(i + 1, len(t)) if t[j]), prev + 0.3)
            t[i] = (prev, max(prev + 0.05, min(nxt, prev + 0.3)))
    return t


class Montaje:
    """La lógica de armar_v6.py con el video como datos. base = carpeta del video (lee flow/), work = _work (o --work)."""

    def __init__(self, v: dict, work: Path | None = None, fin: Path | None = None, neg: bool = True):
        m = v.get("montaje", {})
        self.v, self.base = v, carpeta(v)
        self.work = Path(work) if work else self.base / "_work"
        self.fin = Path(fin) if fin else Path(r"C:/Users/user/Downloads/FINAL CLAUDE/CHIARA")
        self.pre = v["prefijo"]
        self.guion = {c["id"]: guion(c) for c in v["clips"] if not c.get("mudo")}
        self.mudos = {c["id"]: tuple(c["mudo"]) for c in v["clips"] if c.get("mudo")}
        self.orden = [c["id"] for c in v["clips"]]
        self.cta = next((c["id"] for c in v["clips"] if c.get("cta")), None)
        self.vel = float(m.get("vel", 1.12))
        self.xf_cta = float(m.get("xf_cta", 0.4))
        self.aire_ini, self.aire_fin = m.get("aire", [0.08, 0.25])
        self.desde_cero, self.hasta_fin = set(m.get("desde_cero", [])), set(m.get("hasta_fin", []))
        self.punch = {k: tuple(x) for k, x in m.get("punch", {}).items()}
        self.mute_desde = m.get("mute_desde", {})
        self.ambiente = tuple(m.get("ambiente", []))
        self.amb_rel, self.amb_tope = m.get("amb_rel", 6), m.get("amb_tope", 15)
        self.amb_rel_por = m.get("amb_rel_por", {})
        self.cartel = {k: tuple(x) for k, x in m.get("cartel", {}).items()}
        self.cta_txt = tuple(m.get("cta_txt", ["Comentá ", "\"ESCALA\""]))
        self.musica_ini, self.musica_bajo, self.cta_duck = m.get("musica_ini", 0.0), m.get("musica_bajo", 16), m.get("cta_duck", 9)
        self.neg = neg
        self._wcache = {}

    # ---- clips en disco
    def variantes(self, b):
        fs = sorted([*(self.base / "flow").glob(f"{self.pre}-{b}*.mp4"), *(self.base / "flow/_variantes").glob(f"{self.pre}-{b}*.mp4")])
        return [f for f in fs if f.stem == f"{self.pre}-{b}" or f.stem.startswith(f"{self.pre}-{b}__")]

    def elegido(self, b):
        e = self.work / "elegidos.json"
        if e.exists():
            d = json.loads(e.read_text(encoding="utf-8"))
            if b in d:
                return Path(d[b])
        return self.variantes(b)[0]

    def texto(self, b):
        return " ".join(l for _, l in self.guion.get(b, []))

    def paso_palabras(self):
        os.environ.setdefault("NUMBA_CACHE_DIR", str(self.work / "numba"))
        import whisper
        m = whisper.load_model(os.environ.get("WHISPER_MODELO", "small"))
        e = self.work / "elegidos.json"
        ele = json.loads(e.read_text(encoding="utf-8")) if e.exists() else {}
        ele = {k: v for k, v in ele.items() if Path(v).exists()}
        for b in self.orden:
            best = None
            for f in self.variantes(b):
                wj = self.work / f"{f.stem}.words.json"
                if wj.exists() and wj.stat().st_mtime > f.stat().st_mtime:
                    ws = json.loads(wj.read_text(encoding="utf-8"))
                else:
                    r = m.transcribe(str(f), language="es", word_timestamps=True, initial_prompt=self.texto(b))
                    ws = [{"w": w["word"].strip(), "s": w["start"], "e": w["end"]} for s in r["segments"] for w in s["words"]]
                    wj.write_text(json.dumps(ws, ensure_ascii=False), encoding="utf-8")
                oido = norm(" ".join(w["w"] for w in ws))
                score = difflib.SequenceMatcher(None, norm(self.texto(b)), oido).ratio() if b in self.guion else 1.0 - min(1.0, len(oido) / 40)
                print(f"{f.name}: {score:.0%} · «{' '.join(w['w'] for w in ws)}»")
                if best is None or score > best[0]:
                    best = (score, f)
            if best:
                ele[b] = str(best[1])
        e.write_text(json.dumps(ele, ensure_ascii=False, indent=1), encoding="utf-8")
        print("elegidos:", {k: Path(v).name for k, v in ele.items()})

    def palabras(self, b):
        f = self.elegido(b)
        return json.loads((self.work / f"{f.stem}.words.json").read_text(encoding="utf-8"))

    def timeline(self):
        segs, pal, off = [], [], 0.0
        for b in [x for x in self.orden if self.variantes(x)]:
            f = self.elegido(b)
            if b in self.guion:
                toks = [(w, q) for q, l in self.guion[b] for w in l.split()]
                wt = [(norm(w["w"]), w["s"], w["e"]) for w in self.palabras(b) if norm(w["w"])]
                tt = alinear([norm(w) for w, _ in toks], wt)
                t0 = 0.0 if b in self.desde_cero else max(0.0, tt[0][0] - self.aire_ini)
                t1 = dur_de(f) if b in self.hasta_fin else min(dur_de(f), tt[-1][1] + self.aire_fin)
                for (w, q), (a, e) in zip(toks, tt):
                    pal.append((w, off + a - t0, off + e - t0, bool(re.search(r"[.,?!]$", w)), q, b))
            else:
                t0, t1 = self.mudos[b]
                t1 = min(t1, dur_de(f))
            segs.append((b, f, t0, t1, off))
            off += t1 - t0
        return segs, pal, off

    def paso_base(self):
        segs, _, dur = self.timeline()
        W_, H_ = W, H
        inp, fc, cat, catb = [], [], "", ""
        i_cta = next((k for k, s in enumerate(segs) if s[0] == self.cta), None)
        for k, (b, f, t0, t1, o) in enumerate(segs):
            inp += ["-i", str(f)]
            v = (f"[{k}:v]trim={t0}:{t1},setpts=PTS-STARTPTS,fps={FPS},scale={W_}:{H_}:force_original_aspect_ratio=increase,"
                 f"crop={W_}:{H_},setsar=1")
            if b in self.punch:
                tp, cx, cy, cw = self.punch[b]
                ch = cw
                v += (f",split[pa{k}][pb{k}];[pa{k}]trim=0:{tp - t0:.3f},setpts=PTS-STARTPTS[pc{k}];[pb{k}]trim={tp - t0:.3f},"
                      f"setpts=PTS-STARTPTS,crop={int(W_ * cw)}:{int(H_ * ch)}:{int(W_ * cx)}:{int(H_ * cy)},scale={W_}:{H_},setsar=1"
                      f"[pd{k}];[pc{k}][pd{k}]concat=n=2:v=1:a=0")
            if b in self.guion:
                a = (f"[{k}:a]atrim={t0}:{t1},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                     f"afade=t=in:d=0.01,afade=t=out:st={t1 - t0 - 0.01:.3f}:d=0.01")
                if b in self.mute_desde:
                    a += f",volume=0:enable='gte(t,{self.mute_desde[b] - t0:.3f})'"
            else:
                a = f"anullsrc=r=48000:cl=stereo,atrim=0:{t1 - t0:.3f}"
            fc += [v + f"[v{k}]", a + f"[a{k}]"]
            cat += f"[a{k}]"
            catb += f"[v{k}]"
        fc.append(cat + f"concat=n={len(segs)}:v=0:a=1[a]")
        if i_cta and self.xf_cta:
            va = "".join(f"[v{k}]" for k in range(i_cta)); vb = "".join(f"[v{k}]" for k in range(i_cta, len(segs)))
            fc.append(f"{va}concat=n={i_cta}:v=1:a=0,tpad=stop_mode=clone:stop_duration={self.xf_cta}[vA]")
            fc.append(f"{vb}concat=n={len(segs) - i_cta}:v=1:a=0[vB]")
            fc.append(f"[vA][vB]xfade=transition=fade:duration={self.xf_cta}:offset={segs[i_cta][4]:.3f}[v]")
        else:
            fc.append(catb + f"concat=n={len(segs)}:v=1:a=0[v]")
        run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-crf", "12",
             "-preset", "fast", "-pix_fmt", "yuv420p", "-an", str(self.work / "base_v.mp4"),
             "-map", "[a]", "-c:a", "pcm_s16le", str(self.work / "voz.wav")])
        print(f"base: {dur:.2f} s · " + " | ".join(f"{s[0]} {s[1].name} {s[2]:.2f}-{s[3]:.2f}@{s[4]:.1f}" for s in segs))

    @staticmethod
    def lufs(f):
        e = run(["ffmpeg", "-i", str(f), "-af", "ebur128", "-f", "null", "-"])
        return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])

    def voz_aislada(self):
        """voz.wav → voz_sep/voz_voz*.wav. (29-11) se reusa si voz_sep/.fuente = sha1 de ESTE voz.wav (armar_v6 aislaba siempre)."""
        sep, src = self.work / "voz_sep", self.work / "voz.wav"
        h = hashlib.sha1(src.read_bytes()).hexdigest()
        marca = sep / ".fuente"
        va = next(sep.glob("voz_voz*.wav"), None) if sep.exists() else None
        if not (va and marca.exists() and marca.read_text().strip() == h):
            run(AISLAR + [str(src), "--motor", "voz-llena", "--out", str(sep)])
            marca.write_text(h)
        return next(sep.glob("voz_voz*.wav"))

    def voz_activa(self, t0, t1, umbral=-40.0):
        import numpy as np
        va = next((self.work / "voz_sep").glob("voz_voz*.wav"), None)
        if va is None:
            return None
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", str(va), "-ac", "1",
                              "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
        a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
        w = 160
        on = [20 * np.log10(np.sqrt((a[i:i + w] ** 2).mean()) + 1e-9) > umbral for i in range(0, len(a) - w, w)]
        best, ini = None, None
        for i, x in enumerate(on + [False]):
            if x and ini is None:
                ini = i
            elif not x and ini is not None:
                if best is None or i - ini > best[1] - best[0]:
                    best = (ini, i)
                ini = None
        return (t0 + best[0] * 0.01, t0 + best[1] * 0.01) if best else None

    def paso_audio(self, vel=1.0, mix="mix.wav"):
        segs, pal, dur = self.timeline()
        va = self.voz_aislada()
        lv, lm = self.lufs(va), self.lufs(MUSICA)
        rel = self.musica_bajo
        g = (lv - rel) - lm
        md = dur_de(MUSICA) - self.musica_ini
        dur = dur / vel
        fin = min(md, dur)
        x = next((s[4] for s in segs if s[0] == self.cta), dur * vel) / vel
        k = 10 ** (-self.cta_duck / 20)
        duck = f"volume='if(lt(t,{x - 0.3:.2f}),1,if(lt(t,{x + 0.2:.2f}),1-{1 - k:.4f}*(t-{x - 0.3:.2f})/0.5,{k:.4f}))':eval=frame"
        amb_in, amb_fc, amb_lbl = [], [], []
        for b, f, t0, t1, off in segs:
            if b not in self.ambiente:
                continue
            fin_t = t1
            if b in self.guion:
                vv = self.voz_activa(off, off + t1 - t0)
                fin_t = t0 + (vv[0] - off) - 0.08 if vv else t1
            tramo = self.work / f"amb_{b}.wav"
            run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t0:.3f}", "-to", f"{fin_t:.3f}", "-i", str(f), "-ac", "2", "-ar", "48000",
                 "-c:a", "pcm_s16le", str(tramo)])
            ga = min(self.amb_tope, (lv - self.amb_rel_por.get(b, self.amb_rel)) - self.lufs(tramo))
            kk = len(amb_in) // 2 + 2
            amb_in += ["-i", str(tramo)]
            amb_fc.append(f"[{kk}:a]volume={ga:.2f}dB,afade=t=in:d=0.05,afade=t=out:st={max(0, fin_t - t0 - 0.25):.2f}:d=0.25,"
                          f"atempo={vel},adelay={int(off / vel * 1000)}:all=1[amb{kk}]")
            amb_lbl.append(f"[amb{kk}]")
        pre = self.work / "mix_pre.wav"
        mezcla = (";" + ";".join(amb_fc) + ";" + "".join(amb_lbl) + f"amix=inputs={len(amb_lbl)}:duration=longest:normalize=0[amb]"
                  if amb_lbl else "")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(va), "-i", str(MUSICA), *amb_in, "-filter_complex",
             f"[1:a]atrim=start={self.musica_ini}:end={self.musica_ini + fin:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
             f"volume={g:.2f}dB,{duck},"
             f"apad=whole_dur={dur:.3f},afade=t=in:d=0.3,afade=t=out:st={fin - 1.5:.2f}:d=1.5[m];"
             f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atempo={vel}[v]" + mezcla + ";"
             + ("[v][m][amb]amix=inputs=3:duration=first:normalize=0[o]" if amb_lbl else "[v][m]amix=inputs=2:duration=first:normalize=0[o]"),
             "-map", "[o]", "-c:a", "pcm_s24le", str(pre)])
        e = run(["ffmpeg", "-i", str(pre), "-af", "loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json", "-f", "null", "-"])
        j = json.loads(e[e.rfind("{"):e.rfind("}") + 1])
        run(["ffmpeg", "-y", "-v", "error", "-i", str(pre), "-af",
             f"loudnorm=I=-14:TP=-2.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
             f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000",
             "-c:a", "pcm_s24le", str(self.work / mix)])
        print(f"audio ×{vel}: voz {lv} · música {lm} · relación {rel:.1f} dB → música {g:+.1f} dB · música {md:.1f} s / video {dur:.1f} s")

    # ---- texto
    @staticmethod
    def render_partes(partes, size, sombra=0.8):
        from PIL import Image, ImageDraw, ImageFilter, ImageFont
        f = ImageFont.truetype(FONT, size)
        full = "".join(t for t, _ in partes)
        l, t, r, b = f.getbbox(full)
        pad = 20
        im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
        m_all = Image.new("L", im.size, 0)
        ImageDraw.Draw(m_all).text((pad - l, pad - t), full, font=f, fill=255)
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh.putalpha(m_all.point(lambda v: int(v * sombra)).filter(ImageFilter.GaussianBlur(4)))
        im.alpha_composite(sh, (0, 3))
        x = pad - l
        for txt, col in partes:
            m = Image.new("L", im.size, 0)
            ImageDraw.Draw(m).text((x, pad - t), txt, font=f, fill=255)
            c = Image.new("RGBA", im.size, col + (0,))
            c.putalpha(m)
            im.alpha_composite(c)
            x += f.getlength(txt)
        return im

    @staticmethod
    def grupos(pal):
        out, cur = [], []
        for p in pal:
            if cur and (p[4] != cur[-1][4] or p[5] != cur[-1][5]):
                out.append(cur); cur = []
            cur.append(p)
            largo = len(" ".join(limpiar(x[0]) for x in cur))
            if p[3] or len(cur) == 2 or largo > 14:
                if len(cur) == 2 and not cur[0][3] and norm(cur[1][0]) in ENLACE and not p[3]:
                    out.append([cur[0]]); cur = [cur[1]]; continue
                out.append(cur); cur = []
        if cur:
            out.append(cur)
        g = []
        for i, grp in enumerate(out):
            a = grp[0][1]
            nxt = out[i + 1][0][1] if i + 1 < len(out) else 1e9
            b = min(nxt, grp[-1][2] + 0.3)
            g.append((a, max(b, min(nxt, a + 0.25)), " ".join(limpiar(p[0]) for p in grp), grp[0][4], grp[0][5]))
        return g

    def capas(self):
        from PIL import Image, ImageDraw, ImageFont
        segs, pal, dur = self.timeline()
        for b, f, t0, t1, off in segs:
            idx = [i for i, p in enumerate(pal) if p[5] == b]
            if len(idx) == 1:
                va = self.voz_activa(off, off + t1 - t0)
                if va:
                    p = pal[idx[0]]
                    pal[idx[0]] = (p[0], va[0], va[1], p[3], p[4], p[5])
        out = []
        i_cta = next((p[1] for p in pal if p[5] == self.cta and norm(p[0]) == "comenta"), None)
        if i_cta is None:
            i_cta = max(0.0, dur - 2.5)
        fin_clip = {s[0]: s[4] + s[3] - s[2] for s in segs}
        if self.neg:
            fneg = ImageFont.truetype(str(UF / "Montserrat-Black.ttf"), 108)
            for i, p in enumerate(pal):
                if p[1] >= i_cta - 0.01:
                    continue
                nxt = pal[i + 1][1] if i + 1 < len(pal) else 1e9
                b0 = min(nxt, p[2] + 0.25) if nxt - p[2] < 0.6 else p[2] + 0.2
                b0 = min(max(b0, p[1] + 0.12), nxt, fin_clip.get(p[5], 1e9), i_cta)
                txt = limpiar(p[0]).upper()
                asc, desc = fneg.getmetrics()
                m = Image.new("L", (int(fneg.getlength(txt)) + 40, asc + desc + 40), 0)
                ImageDraw.Draw(m).text((20, 20), txt, font=fneg, fill=255)
                m = m.crop(m.getbbox())
                out.append((p[1], b0, m, H // 2))
        else:
            for a, b, txt, q, clip in self.grupos(pal):
                if a >= i_cta - 0.01:
                    continue
                b = min(b, fin_clip.get(clip, b))
                out.append((a, min(b, i_cta), self.render_partes([(txt, BLANCO if q == "CH" else AMARILLO)], SUB_PX), SUB_Y))
        for b, f, t0, t1, off in segs:
            if b in self.cartel:
                txt, d = self.cartel[b]
                out.append((off + 0.15, off + 0.15 + d, self.render_partes([(txt, BLANCO)], SUB_PX), SUB_Y))
        r1 = self.render_partes([(self.cta_txt[0].strip(), BLANCO)], 60)
        r2 = self.render_partes([(self.cta_txt[1], AMARILLO)], 60)
        cta_im = Image.new("RGBA", (max(r1.width, r2.width), r1.height + r2.height - 18), (0, 0, 0, 0))
        cta_im.alpha_composite(r1, ((cta_im.width - r1.width) // 2, 0))
        cta_im.alpha_composite(r2, ((cta_im.width - r2.width) // 2, r1.height - 18))
        out.append((i_cta, dur + 1, cta_im, SUB_Y))
        return segs, out, dur

    def paso_final(self, salida):
        import numpy as np
        segs, cap, dur = self.capas()
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(self.work / "base_v.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                               stdout=subprocess.PIPE)
        enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-i", str(self.work / "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17",
                                "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                                "-movflags", "+faststart", str(salida)], stdin=subprocess.PIPE)
        pre = [(a, b, np.asarray(im).astype(np.float32) / 255.0, yc) for a, b, im, yc in cap]
        n, fb = 0, W * H * 3
        while True:
            buf = dec.stdout.read(fb)
            if len(buf) < fb:
                break
            fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
            t = n / FPS
            for a, b, arr, yc in pre:
                if not (a <= t < b):
                    continue
                h, w = arr.shape[:2]
                x0, y0 = (W - w) // 2, int(yc - h / 2)
                ys, xs = slice(max(0, y0), min(H, y0 + h)), slice(max(0, x0), min(W, x0 + w))
                sub = arr[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
                if sub.ndim == 2:
                    m = sub[..., None]
                    fr[ys, xs] = fr[ys, xs] * (1 - m) + (255 - fr[ys, xs]) * m
                    continue
                al = sub[..., 3:4]
                fr[ys, xs] = fr[ys, xs] * (1 - al) + sub[..., :3] * 255 * al
            enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
            n += 1
        enc.stdin.close(); enc.wait(); dec.wait()
        print(f"final: {n} cuadros ({n / FPS:.2f} s) → {salida}")

    def tira(self, mp4, png, cada=2.0):
        import numpy as np
        from PIL import Image, ImageDraw
        d = dur_de(mp4)
        ims = []
        for t in list(np.arange(0.5, d, cada)):
            p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=216:384",
                                "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
            im = Image.open(io.BytesIO(p)).convert("RGB")
            ImageDraw.Draw(im).text((4, 4), f"{t:.1f}s", fill=(255, 0, 0))
            ims.append(im)
        cols = 9
        sh = Image.new("RGB", (cols * 216, ((len(ims) + cols - 1) // cols) * 384))
        for i, im in enumerate(ims):
            sh.paste(im, ((i % cols) * 216, (i // cols) * 384))
        sh.save(png)

    def salida(self):
        return self.fin / (self.v["salida"] + ("" if self.neg else "-subs-normales") + ".mp4")

    def paso_vel(self):
        sal = self.salida()
        xn = sal.with_name(sal.stem + f"-x{round(self.vel * 100)}.mp4")
        self.paso_audio(self.vel, "mix_vel.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(sal), "-i", str(self.work / "mix_vel.wav"), "-map", "0:v", "-map", "1:a",
             "-vf", f"setpts=PTS/{self.vel},fps={FPS}", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(xn)])
        print(f"x{self.vel} → {xn} ({dur_de(xn):.2f} s)")


# ======================================================================= CLI
def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video", help="el JSON del video (Downloads/<carpeta>/video.json)")
    ap.add_argument("pasos", nargs="+", help="prompts cola palabras base audio final tira x112 todo")
    ap.add_argument("--work", help="carpeta de trabajo del montaje (default <carpeta>/_work)")
    ap.add_argument("--fin", help="carpeta de salida (default FINAL CLAUDE/CHIARA)")
    ap.add_argument("--subs", choices=["negativo", "normales"], default=os.environ.get("CHIARA_SUBS") == "normales" and "normales" or "negativo")
    ap.add_argument("--sin-filtro", action="store_true", help="no pasar el filtro «menores» (sólo para comparar con un texto viejo)")
    a = ap.parse_args(argv)
    v = cargar(Path(a.video))
    if not a.sin_filtro:
        try:
            v, cambios = filtrar_video(v)
        except Rechazo as e:
            sys.exit(str(e))
        for c in cambios:
            print("✎ filtro menores · " + c)
    pasos = ["palabras", "base", "audio", "final", "x112"] if "todo" in a.pasos else a.pasos
    base = carpeta(v)
    if "prompts" in pasos:
        (base / "_work").mkdir(parents=True, exist_ok=True)
        p = base / "_work" / "textos.md"
        p.write_text(textos(v), encoding="utf-8")
        print(f"prompts → {p}")
    if "cola" in pasos:
        (base / "_flow").mkdir(parents=True, exist_ok=True)
        (base / "flow").mkdir(exist_ok=True)
        p = base / "_flow" / "cola.json"
        c = cola(v)
        p.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"cola → {p} ({len(c['items'])} ítems, proyecto …{c['proyecto'][-12:]}) · cargar: python -I scripts/flow/puente_flow.py cola "
              f"\"{base}\" --reemplazar  →  … empezar")
    mon = [x for x in pasos if x in ("palabras", "base", "audio", "final", "tira", "x112")]
    if mon:
        m = Montaje(v, a.work, a.fin, neg=a.subs != "normales")
        m.work.mkdir(parents=True, exist_ok=True); m.fin.mkdir(parents=True, exist_ok=True)
        if "palabras" in mon: m.paso_palabras()
        if "base" in mon: m.paso_base()
        if "audio" in mon: m.paso_audio()
        if "final" in mon: m.paso_final(m.salida())
        if "tira" in mon: m.tira(m.salida(), m.work / f"tira_{v['salida']}.png")
        if "x112" in mon: m.paso_vel()


if __name__ == "__main__":
    main()
