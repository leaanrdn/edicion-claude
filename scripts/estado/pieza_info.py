"""pieza_info.py — TODO lo que hay que saber de una pieza en ≤ 60 líneas, sin abrir JSON a mano.

    python scripts/estado/pieza_info.py <TANDA> <pieza> [config|timeline|texto|media|todo]   (default todo)

    config    la config RESUELTA (`_edicion.json` pieza > `_default` > música de su referencia, como `editar.py`)
              + lo que importa de `edit/job.json`, `storyboard.json`, `edit/split.json`, `edit/compose.json`,
              `slideshow.json`, y el nombre del ENTREGABLE (`FINAL CLAUDE/<T>-<pieza>.mp4`)
    timeline  t_in–t_out · clip · dur · zoom/foco (de `edit/timeline.json`, `slideshow_timeline.json` o el storyboard)
              + capas encima (planos del split, inserts/pips/carteles del compose)
    texto     qué se DICE en cada clip/beat (palabras del timeline o `edit/transcripts/*.json`) + texto de los subs (.ass)
    media     duraciones ffprobe: VO, música, video_concat, av_nosubs, finales, entregable; clips 8 s / 4 s / raros
    informe   `<pieza>/_INFORME.json` del editor, una línea por campo (en vez de `cat _INFORME.json`)        (09-10)
    rojo      `edit/_ROJO.md` (qué gate cortó y por qué) (en vez de `cat`)                                    (09-10)
    log [x]   logs de `<tanda>/_logs/` de la pieza: lista + líneas marcadas + cola del más reciente o del que
              contenga «x» (en vez de `tail -n`/`cat` de .log)                                                (09-10)
    json <f>  vista compacta de CUALQUIER json de la pieza/edit/tanda (en vez de `cat`/`head -c`/`python -c`) (09-10)
    probe <f> [lufs]  ffprobe de UN archivo: duración, fps, códecs, audio (+ LUFS con `lufs`)                 (09-10)

Existe por un costo MEDIDO (R68, 04-10): 32 M tokens de agentes `editor` inspeccionando a mano con
`python -c`/sed/ffprobe la config, los timelines y los transcripts. Sólo LEE; rápido, sin GPU.
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

E = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
ENTREGA = DL / "FINAL CLAUDE"
MUSIC = E / "MUSIC"
ANCHO = 150
CLAVES = ("music", "estilo", "silueta_fuerza", "karaoke_caja", "mv", "fx", "cartel", "cartel_opts", "cartel_auto",
          "sub_zonas", "motor", "karaoke", "tono", "entrega", "sin_voz", "guion", "pieza", "n")


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def leer(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def corto(v, n=70):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    s = re.sub(r"\s+", " ", s)
    return s if len(s) <= n else s[:n - 1] + "…"


def recorte(s, n):
    """como `corto` pero conserva los espacios (alineación de las tablas)."""
    return s if len(s) <= n else s[:n - 1] + "…"


def nom(p, n=30):
    s = Path(str(p)).name
    return s if len(s) <= n else s[:n - 1] + "…"


def f2(x):
    try:
        return f"{float(x):6.2f}"
    except Exception:  # noqa: BLE001
        return "   ?  "


def resumen(d, prefer=CLAVES, n=60):
    """escalares primero (los de `prefer` adelante), listas/dicts como conteo; `_notas` fuera."""
    if not isinstance(d, dict):
        return f"[{len(d)}]" if isinstance(d, list) else corto(d, n)
    ks = [k for k in d if not k.startswith("_")]
    ks.sort(key=lambda k: (prefer.index(k) if k in prefer else 99))
    esc = [f"{k}={corto(d[k], n)}" for k in ks if not isinstance(d[k], (list, dict)) or k in ("sub_zonas",)]
    col = [f"{k}[{len(d[k])}]" for k in ks if isinstance(d[k], (list, dict)) and k not in ("sub_zonas",)]
    return " · ".join(esc + col)


class Pieza:
    def __init__(self, t, p):
        tp = Path(t)
        self.tanda = tp if tp.is_dir() else _dlx(t)
        self.p = p
        self.d = self.tanda / p
        self.ed = self.d / "edit"
        if not self.d.is_dir():
            sys.exit(f"!! no existe {self.d}")
        self.cfg = leer(self.tanda / "_edicion.json")
        self.mapa = leer(self.tanda / "_mapa.json")
        # 16-11: misma regla que editar.Cfg (ref PARCIAL → "" = sin música de fondo; comun/musica_ref_pendiente)
        if str(Path(__file__).resolve().parents[1]) not in sys.path:
            sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # scripts/
        from comun import musica_ref_pendiente as MRP
        self.mref = MRP.piezas_musica(leer(self.tanda / "_referencias" / "_musica.json"))
        self.job = leer(self.ed / "job.json")
        self.sb = leer(self.d / "storyboard.json")
        self.split = leer(self.ed / "split.json")
        self.comp = leer(self.ed / "compose.json")
        self.ss = leer(self.d / "slideshow.json")
        self.tl = leer(self.ed / "timeline.json")
        self.sstl = leer(self.ed / "slideshow_timeline.json")

    def get(self, k, default=None):
        """Como `editar.Cfg.get`: pieza > (música de su referencia) > _default."""
        pz, df = self.cfg.get(self.p, {}), self.cfg.get("_default", {})
        if k == "music" and "music" not in pz and self.p in self.mref:
            return self.mref[self.p], "ref"
        if k in pz:
            return pz[k], "pieza"
        if k in df:
            return df[k], "default"
        return default, None

    def formato(self):
        f = []
        if self.sb:
            f.append("VO sobre b-roll (storyboard.json)")
        if self.split:
            f.append("split (edit/split.json)")
        if self.comp:
            f.append("compose/PIP (edit/compose.json)")
        if self.ss:
            f.append("slideshow (slideshow.json)")
        if not f:
            f.append("a-roll (edit/job.json)" if self.job else "sin config de build")
        return " + ".join(f)

    def entregable(self):
        nombre = self.get("pieza")[0]
        if not nombre:
            m = self.mapa.get(self.p)
            nombre = m[0] if isinstance(m, list) and m else self.p
        dest = self.get("entrega")[0]
        base = Path(dest) if dest else ENTREGA
        if dest and not base.is_absolute():
            base = (E / base).resolve()
        cands = [base / f"{self.tanda.name}-{nombre}.mp4", self.d / f"{self.tanda.name}-{nombre}-PROVISORIO.mp4"]
        if self.ss.get("entregable"):
            cands.insert(0, Path(self.ss["entregable"]))
        return cands

    def musica_path(self, m):
        if not m:
            return None
        for c in (self.d / m, MUSIC / m, Path(m)):
            if c.exists():
                return c
        return MUSIC / m


# ─────────────────────────────────────────────────────────── secciones

def sec_config(P):
    o = [f"## CONFIG · {P.tanda.name} {P.p} · formato: {P.formato()}"]
    pz, df = P.cfg.get(P.p, {}), P.cfg.get("_default", {})
    claves = [k for k in dict.fromkeys(list(CLAVES) + list(pz) + list(df)) if not k.startswith("_")]
    vals = []
    for k in claves:
        v, src = P.get(k)
        if src:
            vals.append(f"{k}={corto(v, 90 if k.startswith('cartel') else 60)}" + ("" if src == "pieza" else f" [{src}]"))
    o.append("_edicion: " + " · ".join(vals))
    notas = [k for k in pz if k.startswith("_")]
    if notas:
        o.append("  notas en _edicion.json[" + P.p + "]: " + " ".join(notas))
    ent = P.entregable()
    hay = [c for c in ent if c.exists()]
    o.append("entregable: " + (str(hay[0]) + " (existe)" if hay else str(ent[0]) + " (NO existe)"))
    if P.job:
        o.append("job.json: " + resumen({k: v for k, v in P.job.items() if k not in ("root", "clips_dir", "broll_dir")}))
    if P.sb:
        o.append("storyboard: " + resumen({k: v for k, v in P.sb.items() if k not in ("root",)}))
    if P.split:
        modos = {}
        for x in P.split.get("planos", []):
            modos[x.get("modo")] = modos.get(x.get("modo"), 0) + 1
        o.append("split.json: " + resumen(P.split) + " · modos " + " ".join(f"{k}={v}" for k, v in modos.items()))
    if P.comp:
        o.append("compose.json: " + resumen(P.comp))
    if P.ss:
        o.append("slideshow.json: " + resumen(P.ss))
    if P.tl:
        o.append("timeline.json: " + resumen(P.tl))
    return o


def sec_timeline(P, tope=34):
    o = [f"## TIMELINE · {P.tanda.name} {P.p}"]
    filas = []
    sbb = P.sb.get("beats", []) if P.sb else []
    if P.tl.get("beats"):
        o.append("  i  t_in    t_out    dur  clip                            zoom/foco          beat")
        for b in P.tl["beats"]:
            t0, t1 = (b.get("out") or [None, None])[:2]
            sb = sbb[b["i"]] if isinstance(b.get("i"), int) and b["i"] < len(sbb) else {}
            zf = " ".join(x for x in (f"z{sb['zoom']}" if "zoom" in sb else "", f"f{sb['foco']}" if "foco" in sb else "") if x)
            filas.append(f"{b.get('i', ''):>3} {f2(t0)} {f2(t1)} {f2((t1 or 0) - (t0 or 0))}  {nom(b.get('clip'), 30):30}  "
                         f"{corto(zf, 18):18} {corto(b.get('_b', ''), 40)}")
    elif P.tl.get("takes"):
        o.append("  i  t_in    t_out    dur  clip                            costura   rec  corte")
        for t in P.tl["takes"]:
            c = t.get("costura") or {}
            filas.append(f"{t.get('i', ''):>3} {f2(t.get('out0'))} {f2(t.get('out1'))} "
                         f"{f2((t.get('out1') or 0) - (t.get('out0') or 0))}  {nom(t.get('file') or t.get('m'), 30):30}  "
                         f"{corto(c.get('tipo', '') if isinstance(c, dict) else c, 9):9} {len(t.get('removed') or []):>3}  "
                         f"{round(t['corte_s'], 3) if isinstance(t.get('corte_s'), (int, float)) else ''}")
    elif P.sstl.get("planos") or P.ss.get("planos"):
        sp = {x.get("id"): x for x in P.ss.get("planos", [])}
        o.append("  id    t_in    t_out    dur  clip                            ss     foco_y")
        for x in P.sstl.get("planos") or []:
            s = sp.get(x.get("id"), {})
            clip = nom(s.get("clip"), 30)
            if not s.get("clip") and isinstance(s.get("split"), dict):   # plano partido arriba/abajo
                ar, ab = s["split"].get("arriba", {}), s["split"].get("abajo", {})
                clip = "split " + nom(ar.get("clip", "?"), 11) + "/" + nom(ab.get("clip", "?"), 11)
            filas.append(f"{x.get('id', ''):>5} {f2(x.get('desde'))} {f2(x.get('hasta'))} "
                         f"{f2((x.get('hasta') or 0) - (x.get('desde') or 0))}  {clip:30}  "
                         f"{s.get('ss', '')!s:6} {s.get('foco_y', '')}")
        if not P.sstl:
            filas += [f"{x.get('id')}: {nom(x.get('clip'))} ss {x.get('ss')} dur {x.get('dur')}" for x in P.ss["planos"]]
    elif sbb:
        o.append("  (sin edit/timeline.json: beats del storyboard, t = arranque pedido)")
        for i, b in enumerate(sbb):
            filas.append(f"{i:>3} {f2(b.get('t'))}  {nom(b.get('clip'), 30):30} in {b.get('in', '')} "
                         f"{'z' + str(b['zoom']) if 'zoom' in b else ''} {corto(b.get('_b', ''), 40)}")
    else:
        filas.append("(sin timeline: ni edit/timeline.json, ni slideshow_timeline.json, ni storyboard)")
    if P.tl.get("out_end") is not None:
        filas.append(f"    fin {f2(P.tl.get('out_end'))}" + (f" · vo_min_s {P.tl['vo_min_s']}" if "vo_min_s" in P.tl else ""))
    capas = []
    for x in P.split.get("planos", []):
        capas.append(f"split {f2(x.get('t0'))}-{f2(x.get('t1'))} {x.get('modo', ''):5} {nom(x.get('clip'), 34)}")
    for x in P.split.get("placas", []):
        capas.append(f"placa {f2(x.get('t0'))}-{f2(x.get('t1'))} {nom(x.get('png'))} y{x.get('y')}")
    for k, etq in (("inserts", "insert"), ("pips", "pip"), ("carteles", "cartel")):
        for x in P.comp.get(k, []):
            que = nom(x["src"], 34) if x.get("src") else "«" + corto(x.get("texto", ""), 50) + "»"
            capas.append(f"{etq:6}{f2(x.get('t0'))}-{f2(x.get('t1'))} {que} "
                         f"{corto(x.get('_idea') or x.get('_modo') or x.get('_pos') or '', 50)}")
    for x in P.sstl.get("textos", []):
        capas.append(f"texto {f2(x.get('desde'))}-{f2(x.get('hasta'))} «{corto(x.get('texto', ''), 50)}» tam {x.get('tam')}")
    if len(filas) + len(capas) > tope and capas:
        resto = max(4, tope - len(filas))
        capas = capas[:resto] + [f"… (+{len(capas) - resto} capas)"] if len(capas) > resto else capas
    if len(filas) > tope:
        filas = filas[:tope - 1] + [f"… (+{len(filas) - tope + 1} filas)"]
    return o + filas + (["  capas encima:"] + ["   " + c for c in capas] if capas else [])


def palabras_transcript(f):
    d = leer(f)
    ws = d.get("words") or []
    return [w for w in ws if w.get("type", "word") == "word"], d.get("text", "")


def sec_texto(P, tope=22):
    o = [f"## TEXTO · {P.tanda.name} {P.p}"]
    words = P.tl.get("words") or []
    filas = []
    if P.tl.get("beats") and words:
        for b in P.tl["beats"]:
            t0, t1 = (b.get("out") or [0, 0])[:2]
            txt = " ".join(w["text"] for w in words if t0 - 0.02 <= (w["s"] + w["e"]) / 2 < t1)
            filas.append(f"{f2(t0)}-{f2(t1)} {nom(b.get('clip'), 18):18} {txt or '·'}")
    elif P.tl.get("takes") and words:
        for t in P.tl["takes"]:
            txt = " ".join(w["text"] for w in words if w.get("take") == t.get("i"))
            filas.append(f"{t.get('i'):>2} {f2(t.get('out0'))} {nom(t.get('m') or t.get('file'), 22):22} {txt}")
    elif P.sstl.get("textos") or P.ss.get("textos"):
        for x in P.sstl.get("textos") or P.ss.get("textos"):
            filas.append(f"{f2(x.get('desde', 0))} «{corto(x.get('texto', ''), 110)}»")
    else:
        for f in sorted((P.ed / "transcripts").glob("*.json")):
            ws, txt = palabras_transcript(f)
            filas.append(f"{nom(f.stem, 26):26} {txt or ' '.join(w['text'] for w in ws)}")
    filas = [recorte(x, ANCHO) for x in filas] or ["(sin palabras: ni timeline con words ni edit/transcripts/)"]
    if len(filas) > tope:
        filas = filas[:tope - 1] + [f"… (+{len(filas) - tope + 1})"]
    o += filas
    for ass in [P.ed / "master.ass", P.ed / "textos.ass"]:
        if ass.exists():
            evs, prev, ncampos, en_eventos = [], None, 10, False
            for ln in ass.read_text(encoding="utf-8", errors="replace").splitlines():
                if ln.strip().lower() == "[events]":
                    en_eventos = True
                elif en_eventos and ln.startswith("Format:"):
                    ncampos = len(ln[7:].split(","))   # el Text es el último campo y puede tener comas
                elif ln.startswith("Dialogue:"):
                    t = re.sub(r"\{[^}]*\}", "", ln[9:].split(",", ncampos - 1)[-1]).replace("\\N", " ").replace("\\n", " ").strip()
                    if t and t != prev:
                        evs.append(t)
                    prev = t
            junto = " / ".join(evs)
            o.append(f"subs {ass.name}: {len(evs)} carteles · " + corto(junto, ANCHO * 2 - 40))
    return o


def dur(p):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                           capture_output=True, text=True, timeout=20)
        return float(r.stdout.strip())
    except Exception:  # noqa: BLE001
        return None


def sec_media(P):
    o = [f"## MEDIA · {P.tanda.name} {P.p}"]
    items = []
    if P.sb.get("audio"):
        items.append(("VO", P.d / P.sb["audio"]))
    m_cfg = P.get("music")[0]
    for etq, m in (("música cfg", m_cfg), ("música job", P.job.get("music")), ("música sb", P.sb.get("music")),
                   ("música ss", P.ss.get("music"))):
        if m:   # la misma pista en varias fuentes se imprime una vez (`vistos`)
            items.append((etq, P.musica_path(m)))
    for n in ("spine.wav", "voice_trimmed.wav", "video_concat.mp4", "av_nosubs.mp4", "sin_texto.mp4", "final_txt.mp4",
              "final_cartel.mp4", "final.mp4"):
        if (P.ed / n).exists():
            items.append((n, P.ed / n))
    for c in P.entregable():
        items.append(("ENTREGABLE" if "PROVISORIO" not in c.name else "provisorio", c))
    clips = [f for f in P.d.iterdir() if f.is_file() and f.suffix.lower() == ".mp4"]
    with ThreadPoolExecutor(8) as ex:
        ds = list(ex.map(lambda x: dur(x[1]) if x[1] and Path(x[1]).exists() else None, items))
        dc = list(ex.map(dur, clips))
    vistos = set()
    for (etq, p), d in zip(items, ds):
        if p is None or str(p) in vistos:
            continue
        vistos.add(str(p))
        if p.exists():
            o.append(f"{etq:16} {f2(d)} s  {corto(str(p.relative_to(DL)) if str(p).startswith(str(DL)) else str(p), 110)}")
        elif etq in ("ENTREGABLE",) or etq.startswith("música"):
            o.append(f"{etq:16}   —     NO existe: {corto(str(p), 100)}")
    g = {"8 s": 0, "4 s": 0}
    raros = []
    for f, d in zip(clips, dc):
        if d is not None and abs(d - 8) <= 0.35:
            g["8 s"] += 1
        elif d is not None and abs(d - 4) <= 0.35:
            g["4 s"] += 1
        else:
            raros.append(f"{nom(f, 26)} {f2(d).strip()}")
    imgs = sum(1 for f in P.d.iterdir() if f.suffix.lower() in (".jpg", ".jpeg", ".png"))
    o.append(f"clips en {P.p}/: {len(clips)} mp4 ({g['8 s']} de 8 s · {g['4 s']} de 4 s · {len(raros)} otros) · {imgs} imágenes")
    if raros:
        o.append("  otros: " + corto(" · ".join(raros), ANCHO))
    return o


# ─────────────────────────────────────────────────────────── secciones nuevas (09-10, punto 10 del plan de tokens)
# Salen de `mediciones_a_mano.py` (3587 mediciones a mano en una semana): `cat/head -c <json>`, `cat _INFORME.json`,
# `tail <log>`, `cat _ROJO.md`, `ffprobe` de streams. Una línea por dato; sólo LEEN.

def sec_informe(P):
    """`_INFORME.json` que deja el `editor`: lo que el coordinador leía con `cat`."""
    d = leer(P.d / "_INFORME.json")
    if not d:
        return [f"## INFORME · {P.tanda.name} {P.p}: no hay {P.p}/_INFORME.json (el editor no terminó o no lo escribió)"]
    o = [f"## INFORME · {P.tanda.name} {P.p}"]
    for k, v in d.items():
        if isinstance(v, list):
            o.append(f"{k}[{len(v)}]: " + (" | ".join(corto(x, 90) for x in v[:6]) if v else "—") + (f" | … +{len(v) - 6}" if len(v) > 6 else ""))
        else:
            o.append(f"{k}: {corto(v, 140)}")
    return o


def sec_rojo(P):
    """`edit/_ROJO.md` (lo escribe `editar.py` cuando un gate corta): las primeras líneas útiles."""
    f = P.ed / "_ROJO.md"
    if not f.exists():
        return [f"## ROJO · {P.tanda.name} {P.p}: no hay edit/_ROJO.md (ningún gate cortó, o aún no se corrió editar.py)"]
    ls = [x.rstrip() for x in f.read_text(encoding="utf-8", errors="replace").splitlines() if x.strip()]
    return [f"## ROJO · {P.tanda.name} {P.p} ({len(ls)} líneas)"] + ls[:40] + ([f"… (+{len(ls) - 40}) abrir {f}"] if len(ls) > 40 else [])


RE_MALO = re.compile(r"(ROJO|FAIL|FALL|ERROR|Traceback|!!|✗|❌|⛔|CORTA|rojo\b)", re.I)


def sec_log(P, filtro=""):
    """Logs de `editar.py` de la pieza en `<tanda>/_logs/` (`<p>_cierre/*.log`, `<p>_*.log`, `*.log` de la tanda):
    lista los 12 más recientes con hora, y de los `filtro` (o del más reciente) muestra las líneas malas + la cola."""
    ld = P.tanda / "_logs"
    if not ld.is_dir():
        return [f"## LOG · {P.tanda.name} {P.p}: no hay {ld}"]
    import time
    cand = list((ld / f"{P.p}_cierre").glob("*.log")) + list(ld.glob(f"{P.p}_*.log"))
    if not cand:   # sin logs propios de la pieza: los de la tanda (pueden mezclar piezas)
        cand = list(ld.glob("*.log"))
    cand = sorted(set(cand), key=lambda x: x.stat().st_mtime, reverse=True)
    if not cand:
        return [f"## LOG · {P.tanda.name} {P.p}: {ld} sin .log"]
    o = [f"## LOG · {P.tanda.name} {P.p} ({len(cand)} logs; más reciente primero)"]
    for c in cand[:12]:
        o.append(f"  {time.strftime('%d-%m %H:%M', time.localtime(c.stat().st_mtime))}  {c.stat().st_size // 1024:>5} KB  {c.relative_to(ld)}")
    sel = [c for c in cand if filtro.lower() in str(c.relative_to(ld)).lower()] if filtro else cand[:1]
    for c in sel[:2]:
        ls = c.read_text(encoding="utf-8", errors="replace").splitlines()
        malas = [x for x in ls if RE_MALO.search(x) and "UserWarning" not in x]
        o.append(f"--- {c.relative_to(ld)} ({len(ls)} líneas): {len(malas)} marcadas")
        o += ["  ! " + x.strip() for x in malas[-8:]]
        o += ["  " + x.rstrip() for x in ls[-8:]]
    if not filtro:
        o.append("  (otro log: `… log <parte-del-nombre>`)")
    return o


def sec_json(P, rel):
    """Vista compacta de CUALQUIER json de la pieza o de la tanda (reemplaza `cat`/`head -c`/`python -c`):
    claves con tipo y valor corto, listas con su largo y el primer elemento resumido."""
    cand = [P.d / rel, P.ed / rel, P.tanda / rel, Path(rel)]
    f = next((c for c in cand if c.is_file()), None)
    if f is None:
        return [f"!! no encuentro «{rel}» en {P.p}/, {P.p}/edit/ ni en la tanda"]
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"!! {f.name} no es JSON válido: {e}"]
    o = [f"## JSON · {f} ({f.stat().st_size // 1024} KB)"]

    def ver(v, ind, prof):
        pad = "  " * ind
        if isinstance(v, dict):
            for k, x in list(v.items())[:40]:
                if isinstance(x, (dict, list)) and prof > 0:
                    o.append(f"{pad}{k}: {'{' + str(len(x)) + '}' if isinstance(x, dict) else '[' + str(len(x)) + ']'}")
                    ver(x, ind + 1, prof - 1)
                elif isinstance(x, (dict, list)):
                    o.append(f"{pad}{k}: {'{' + str(len(x)) + '}' if isinstance(x, dict) else '[' + str(len(x)) + ']'} {corto(x, 60)}")
                else:
                    o.append(f"{pad}{k}: {corto(x, 90)}")
            if len(v) > 40:
                o.append(f"{pad}… (+{len(v) - 40} claves)")
        elif isinstance(v, list):
            for i, x in enumerate(v[:3]):
                o.append(f"{pad}[{i}] {corto(x, 120)}")
            if len(v) > 3:
                o.append(f"{pad}… (+{len(v) - 3} elementos)")
        else:
            o.append(f"{pad}{corto(v, 120)}")
    ver(d, 0, 1)
    return o


def sec_probe(P, rel, lufs=False):
    """ffprobe de UN archivo: duración, tamaño, fps, códecs, audio (y LUFS con `lufs`). Reemplaza el ffprobe a mano."""
    cand = [P.d / rel, P.ed / rel, P.tanda / rel, ENTREGA / rel, Path(rel)]
    f = next((c for c in cand if c.is_file()), None)
    if f is None:
        return [f"!! no encuentro «{rel}» en {P.p}/, {P.p}/edit/, la tanda ni FINAL CLAUDE"]
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels:stream_tags=encoder",
                            "-of", "json", str(f)], capture_output=True, text=True, timeout=30)
        d = json.loads(r.stdout)
    except Exception as e:  # noqa: BLE001
        return [f"!! ffprobe falló en {f}: {e}"]
    fm = d.get("format", {})
    o = [f"## PROBE · {f}", f"duración {f2(fm.get('duration')).strip()} s · {int(fm.get('size', 0)) // 1024} KB · {int(fm.get('bit_rate') or 0) // 1000} kb/s"]
    for s in d.get("streams", []):
        if s.get("codec_type") == "video":
            try:
                a, b = s.get("r_frame_rate", "0/1").split("/")
                fps = round(int(a) / max(int(b), 1), 3)
            except Exception:  # noqa: BLE001
                fps = "?"
            # 24-10 (E): qué codificador lo escribió (h264_nvenc / libx264): la cola y el código decían cosas distintas
            enc = (s.get("tags") or {}).get("encoder", "")
            o.append(f"video {s.get('codec_name')} {s.get('width')}x{s.get('height')} {fps} fps · {s.get('nb_frames', '?')} cuadros"
                     + (f" · codificador {enc}" if enc else ""))
        elif s.get("codec_type") == "audio":
            o.append(f"audio {s.get('codec_name')} {s.get('sample_rate')} Hz · {s.get('channels')} canales")
    if lufs:
        try:
            r = subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"],
                               capture_output=True, text=True, timeout=120)
            m = re.search(r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS.*?LRA:\s*([\d.]+) LU.*?True peak:\s*Peak:\s*(-?[\d.]+) dBFS", r.stderr, re.S)
            o.append(f"loudness I {m.group(1)} LUFS · LRA {m.group(2)} LU · pico {m.group(3)} dBFS" if m else "loudness: sin audio o no medible")
        except Exception as e:  # noqa: BLE001
            o.append(f"loudness: falló ({e})")
    else:
        o.append("(LUFS: agregar `lufs`)")
    return o


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 2)
    que = sys.argv[3] if len(sys.argv) > 3 else "todo"
    P = Pieza(sys.argv[1], sys.argv[2])
    if que == "config":
        out = sec_config(P)
    elif que == "timeline":
        out = sec_timeline(P, tope=55)
    elif que == "texto":
        out = sec_texto(P, tope=50)
    elif que == "media":
        out = sec_media(P)
    elif que == "todo":
        out = sec_config(P) + sec_timeline(P, tope=20) + sec_texto(P, tope=10) + sec_media(P)
    elif que == "informe":
        out = sec_informe(P)
    elif que == "rojo":
        out = sec_rojo(P)
    elif que == "log":
        out = sec_log(P, sys.argv[4] if len(sys.argv) > 4 else "")
    elif que in ("json", "probe"):
        if len(sys.argv) < 5:
            sys.exit(f"!! falta el archivo: pieza_info.py <T> <p> {que} <archivo>")
        out = sec_json(P, sys.argv[4]) if que == "json" else sec_probe(P, sys.argv[4], "lufs" in sys.argv[5:])
    else:
        sys.exit("!! sección: config|timeline|texto|media|informe|rojo|log [parte]|json <archivo>|probe <archivo> [lufs]|todo")
    largas = ("subs ", "_edicion", "job.json", "storyboard", "split.json", "compose.json", "slideshow.json",
              "timeline.json")
    out = [recorte(x, ANCHO * 2 if x.startswith(largas) else ANCHO) for x in out]
    if len(out) > 60:
        out = out[:59] + [f"… (+{len(out) - 59} líneas: pedir una sección)"]
    print("\n".join(out))


if __name__ == "__main__":
    main()
