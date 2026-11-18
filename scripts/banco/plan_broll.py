"""plan_broll.py — PLAN DE B-ROLL del COORDINADOR para una pieza FOUNDER de cutaways a pantalla completa (07-10, mejora 1
aprobada por Leandro: «el plan de b-roll lo arma el coordinador; el agente sólo lo aplica y verifica»).

    python scripts/banco/plan_broll.py <proy> <pieza> --tramos     # el habla partida en sus BORDES (minipausa/corte/oración)
    python scripts/banco/plan_broll.py <proy> <pieza>              # valida <pieza>/_PLAN-BROLL.json contra TODAS las reglas
    python scripts/banco/plan_broll.py <proy> <pieza> --aplicar    # + escribe edit/split.json, la ficha y _BROLL-USADOS.md
    python scripts/banco/plan_broll.py <proy> <pieza> --ventana-insert "texto" [--tramos-mas 0|1|2]   # 01-11: ventana de un INSERT
    (<proy> relativo a Downloads, p. ej. FOUNDER/FOUNDER-R4-ANG)

INSERTS (Leandro 01-11, reglas/BROLL.md § «INSERTS: su tramo + hasta 2 tramos más»): un insert (b-roll CHICO con la persona en
cuadro) NO tiene el techo de fin de frase («nunca cruza un punto»). `--ventana-insert` propone su tramo + 1 por default (máximo + 2)
sin pisar otro b-roll/insert/plano; si el tramo siguiente está ocupado se queda corto y lo dice. Sólo lectura (no toca el plan ni la
pieza). El gate (`broll_vs_reglas --solo-duracion`) da rojo si un insert abarca > 3 tramos. Los cutaways de este plan van ANCLADOS
a sus palabras (abajo).

`_PLAN-BROLL.json` (lo escribe Opus; cada cutaway se ANCLA AL TEXTO, no a segundos: si el build cambia, `--aplicar` de nuevo):
    {"cutaways": [
       {"texto": "antes del zumbido en el oído",             # palabras EXACTAS que cubre (contiguas, como en el transcript)
        "clip": "pitido/3d/NEW24_3d_digital_represent_1783833364200.mp4",   # relativo al banco (o absoluto)
        "in": 0.0, "persona": false, "pos": "INICIO CON DELAY", "por_que": "pitido 1.ª mención",
        "accion": false},                                      # 17-11: true = muestra un GESTO (piso 2,2 s); sin el campo, la descripción
       ...],
     "declarado": {"ULTIMO_NO_FRASCO": "motivo"}}           # códigos DECLARABLES (ver CODIGOS); los demás no se declaran
    07-11 (RÉPLICAS «como la ref»): un cutaway puede llevar además `espejo` (true), `mosaico` (4 clips TL, TR, BL, BR; `clip` =
    el 1.º; `espejo` = lista de 4), `mosaico_in` (4 s) y `reuso_ref` («S05 P26 = P7»: el reuso DECLARADO, que no es REPETIDO).
    Pasan tal cual al plano de split.json (contrato: ~/.claude/skills/edicion-aroll/broll_fx.py).

Duración y bordes (17-11, Leandro «si, pasalo» — ritmo de MAGIC-CLEAN v6, la regla vive en `comun/tope_broll.py`): cada
cutaway DURA LO QUE SE TARDA EN DECIR SUS PALABRAS ANCLA — entra 0,04 s antes de la 1.ª y sale 0,10 s después de la última
(`TB.ventana_ancla`; nunca en mitad de una palabra). SIN TOPE FIJO: el techo es el FIN DE FRASE (tapar habla de dos oraciones =
rojo CRUZA_FRASE, no declarable) y la entrada del cutaway siguiente. Piso 0,5 s (planos de 0,5-1 s valen); ACCIÓN (`"accion":
true`, o la descripción: rocía / aplica / gotero…) piso 2,2 s recortado por el fin de frase (si lo corta el cutaway siguiente:
aviso ACCION_CORTA). Hueco de cara < 0,45 s entre cutaways (< 0,35 s en la cabeza / cola) se cubre (`TB.cubrir_destellos`).
Persona caminando sigue ≤ 2,0 s. Avisos SIN_CARA (> 80 % del video con b-roll: la cara vuelve en las frases de confesión /
opinión) y RACHA (> 3 b-roll seguidos). Pisa el «tope 2,2 s / promedio ~1,9 s / borde en minipausa / switch entre palabras
sólo si lo fuerza el tope» del 08-10 / 10-10 / 20-10.
Borde en un corte de toma → cubre el corte (entrada ≤ 2 cuadros antes, salida ≤ 2 después).
Después de `--aplicar` el editor corre `editar.py <proy> <pieza> --desde build` (build + split_aroll) y el cierre.
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"


def _dl(n):
    """16-10: carpeta de la tanda (con el TIPO: H29-REF) si el literal DL/<n> no existe -> tanda_nombre.dl_dir."""
    p = DL / n
    if p.is_dir():
        return p
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    import tanda_nombre as _TN
    return _TN.dl_dir(n)


sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "banco"))
sys.path.insert(0, str(EDIC / "scripts" / "cerebro"))
import tramos_minipausa as TM  # noqa: E402
import elegir_broll as EB  # noqa: E402
import banco_para_doc as BPD  # noqa: E402
import linea_tiempo as LT  # noqa: E402
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import tope_broll as TB  # noqa: E402
import first_pitido as FP  # noqa: E402
import cortes_aroll as CA  # noqa: E402
import anclar_broll as AB  # noqa: E402  (03-11, F2: el borde se ancla al cuadro/corte ACÁ, igual que en split_aroll)
import tipo_pieza as TPZ  # noqa: E402  (12-11: es_founder = la MISMA condición del cierre; tipo_founder = cuerpo/hook)


def _rel_banco(clip):
    """Ruta del clip relativa al banco (acepta absoluta o relativa)."""
    s = str(clip).replace("\\", "/")
    b = str(EB.BANCO).replace("\\", "/").rstrip("/") + "/"
    return s[len(b):] if s.lower().startswith(b.lower()) else s

FPS = 30
# 17-11 (ritmo Magic Clean): la duración del cutaway sale de sus palabras ancla (`TB.ventana_ancla`), sin tope fijo; el techo es
# el fin de frase (`TB.cruza_frase`). Antes: tope 2,2 s + tolerancia de estirado 2,6 s (10-10 / 20-10 / 12-11).
MICRO = 0.3               # ningún plano < 0,3 s (gate micro_plano del cierre)
GONZA_MAX = 3.0           # 21-10 (Leandro): cada 3 s de a-roll full pasa algo (huecos_broll); antes 5,0 (derogada)
SIN_PERSONA_MIN = 0.70
CODIGOS = {  # código → (declarable, texto)
    # 27-10 (Leandro, «solo para h66-h69»): HOOK FOUNDER H66-H69 → ni banco ni nada ya entregado (broll_reuso_founder.main_hook)
    "BANCO_HOOK": (False, "clip del BANCO en un hook H66-H69: FLOW nuevo o STOCK NUEVO"),
    "USADO_ENTREGADO": (False, "clip ya usado en otro entregado (cualquier proyecto de Downloads)"),
    "CRUZA_FRASE": (False, "tapa habla de DOS oraciones (17-11: el techo del cutaway es el fin de frase)"),
    "TOPE_CAMINANDO": (False, "persona caminando más de 2,0 s (Leandro 08-10: monótono)"),
    "ENDCARD": (False, "endcard / texto de oferta como b-roll"),
    "SOLAPA": (False, "se pisa con el anterior"),
    "NO_EXISTE": (False, "el clip no existe"),
    "TEXTO": (False, "el texto no está en el transcript"),
    "REPETIDO": (False, "clip repetido dentro del video"),
    "USADO": (True, "clip ya usado en otra pieza (_BROLL-USADOS / split / compose)"),
    "SIN_PERSONA": (True, "< 70 % de los clips SIN persona"),
    "SIN_SUBLINGUAL": (True, "≥ 4 b-rolls y ninguno SUBLINGUAL 3D"),
    "PITIDO": (True, "1.ª/2.ª mención de pitido/zumbido con b-roll que no es pitido/oído"),
    "PITIDO_FIRST": (True, "frase con pitido/zumbido cubierta con un clip de fuera de `pitido/first pitido/` (Leandro 08-10)"),
    "ULTIMO_NO_FRASCO": (True, "el último b-roll no es frasco REAL"),
    "COLA_AROLL_MICRO": (False, "plano de a-roll < 0,3 s (inicio / entre cutaways / fin del video): flash de 1-8 cuadros"),
    "GONZA_5S": (True, "> 3 s de Gonza solo (sin b-roll; zoom/texto/insert también cuentan, el plan no los ve)"),
    # 12-11 (H74): GONZA_5S es regla FOUNDER (el cierre corre huecos_broll sólo ahí, `tipo_pieza.es_founder`); fuera de FOUNDER
    # va como AVISO informativo «⚠ GONZA_5S …» y no hace falta declararlo (antes H29 ad2 / H70 ad4 lo declaraban a mano).
    # 03-11 (F2): el plan mide con la MISMA cuenta del cierre (huecos_broll.medir); en CUERPO sólo cuenta la cobertura (--legacy
    # --max 4.0): ni zoom ni texto lo salvan después → rojo del plan, no declarable (huecos_broll_4s no se declara en el cierre)
    "HUECO_4S_CIERRE": (False, "a-roll sin b-roll > 4 s en un CUERPO: huecos_broll_4s del cierre lo da ROJO no declarable"),
}
fr = lambda x: round(round(float(x) * FPS) / FPS, 3)  # noqa: E731
norm = EB.norm


def _tok(s):
    return re.findall(r"[a-z0-9ñ]+", norm(s))


def _dur(clip):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(clip)],
                             capture_output=True, text=True, timeout=30).stdout.strip()
        return float(out)
    except (ValueError, subprocess.SubprocessError):
        return None


def _buscar(W, texto, desde):
    """→ (i0, i1) de la secuencia de palabras `texto` en W, buscando primero desde `desde` y después desde 0."""
    q = _tok(texto)
    wt = [" ".join(_tok(w["text"])) for w in W]
    if not q:
        return None
    for ini in (desde, 0):
        for i in range(ini, len(W)):
            j, k = i, 0
            while j < len(W) and k < len(q):
                toks = wt[j].split()
                if not toks:
                    j += 1
                    continue
                if toks != q[k:k + len(toks)]:
                    break
                k += len(toks)
                j += 1
            if k >= len(q):
                return i, j - 1
    return None


def _cortes(T, p):
    tl = LT._tl(T, p)
    o = LT._off(tl)
    cs = [float(t["out0"]) + o for t in tl["takes"] if float(t.get("out0", 0)) > 0.05]
    # 03-11 (F2): también los RECORTES internos de una toma (el a-roll salta ahí): la MISMA lista que mide bordes_broll
    try:
        e_ = LT.raiz(T, p) / "edit"
        if (e_ / "timeline.json").exists():
            cs = sorted(set(cs) | {c["t"] + o for c in CA.cortes(e_) if c["tipo"] == "recorte"})
    except Exception:  # noqa: BLE001
        pass
    return cs, tl


def _borde_en(Bs, i):
    return next((b for b in Bs if b["i"] == i), None)


def _ledger(proy, pieza, tag):
    """Texto normalizado de lo usado por OTRAS piezas (este proyecto + los proyectos que nombra la cabecera de su
    _BROLL-USADOS.md), sin las filas/archivos de esta pieza."""
    raiz = _dl(proy)
    txt, otros = [], []
    lu = raiz / "_BROLL-USADOS.md"
    if lu.exists():
        for ln in lu.read_text(encoding="utf-8", errors="ignore").splitlines():
            if ln.startswith("|") and ln.split("|")[1].strip() in (tag, pieza):
                continue
            txt.append(ln)
        otros = [DL / m.group(1) for m in re.finditer(r"`([^`]+?)/_BROLL-USADOS\.md`", lu.read_text(encoding="utf-8", errors="ignore"))]
    for pat in ("*/edit/split.json", "*/edit/compose.json"):
        for f in raiz.glob(pat):
            if f.parts[-3] != pieza:
                txt.append(f.read_text(encoding="utf-8", errors="ignore"))
    for o in otros:
        if o.resolve() != raiz.resolve():
            txt.append(EB.usados_ledger(str(o)))
    return norm("\n".join(txt))


def _usado(k, led):
    nm = norm(Path(k).stem)
    return len(nm) >= 8 and (nm in led or nm[:30] in led)


def tramos(T, p):
    W, Bs, tl = TM.bordes(T, p, recortes=True)
    tr = TM.tramos_de(W, Bs)
    menc = [i for i, w in enumerate(W) if re.search(r"pitido|zumbido|tinnitus", norm(w["text"]))]
    via = [i for i, w in enumerate(W) if re.search(r"lengua|sublingual|estomago|sangre", norm(w["text"]))]
    fin = float(tl.get("out_end") or W[-1]["e"])
    print(f"{T}/{p} · {len(W)} palabras · {fin:.2f} s · {len(Bs)} bordes  (borde = donde un b-roll puede entrar/salir sobre Gonza)")
    for t in tr:
        b = _borde_en(Bs, t["i1"])
        tipo = f"{b['tipo']} {1000 * (b['hi'] - b['lo']):.0f} ms" if b else "FIN"
        marcas = []
        if any(t["i0"] <= i <= t["i1"] for i in menc[:2]):
            marcas.append("PITIDO 1.ª/2.ª")
        if any(t["i0"] <= i <= t["i1"] for i in via):
            marcas.append("VÍA")
        if EB.tension(t["texto"]):
            marcas.append("TENSIÓN")
        print(f"{t['t0']:6.2f}-{t['t1']:6.2f} ({t['t1'] - t['t0']:4.2f}) {t['texto']}  ‖ {tipo}"
              + (f"  [{' · '.join(marcas)}]" if marcas else ""))


def libres(proy, pieza, carpeta):
    """Clips de `carpeta` (relativa al banco, recursiva) que NO usó ninguna otra pieza ni proyecto cruzado y no son
    endcard: «SIN/CON persona · duración · descripción». 07-10: `clip_info --solo-elegibles` no mira el ledger y 8 de 12
    clips de un plan salieron ya usados en R1-GON/R2-GON/R4-MADRE."""
    import broll_reuso_founder as BRF
    hk, mot, hk_usados = BRF.prohibidos_hook(str(_dl(proy)), pieza)
    if hk == "sin_banco":   # 27-10 (Leandro): en un HOOK H67-H69 el banco no vale → no se ofrece nada
        sys.exit(f"!! {proy}: {mot} → --libres no ofrece nada del banco; FLOW nuevo o STOCK NUEVO (stock_video.py)")
    if hk:   # "banco_nunca_usado" (H66): sólo clips con 0 usos en TODO Downloads (copias/IDs incluidos)
        print(f"({mot}: se ofrecen sólo los clips del banco NUNCA usados en ningún video)")
    G = EB.cargar(EB.BANCO / "_INDICE_GEMINI.json")
    L = EB.cargar(EB.BANCO / "_INDICE_LOCAL.json")
    ed = EB.cargar(_dl(proy) / "_edicion.json")
    tag = ((ed.get(pieza) or {}) if isinstance(ed, dict) else {}).get("pieza") or pieza
    led = _ledger(proy, pieza, tag)
    EB.cargar_founder_usados(proy, pieza)   # 11-10: mismo criterio que el gate broll_reuso_founder (todo FOUNDER + GON/*)
    base = EB.BANCO / carpeta
    n = omit_leg = 0
    for f in sorted(base.rglob("*.mp4")):
        k = str(f.relative_to(EB.BANCO)).replace("\\", "/")
        if "_DESCARTADOS" in k or "_DUPLICADOS" in k or _usado(k, led) or not f.exists() or EB.clave_usada(k, "", []):
            continue
        if hk and BRF.stem(k) in hk_usados:
            continue
        g, loc = G.get(k) or {}, L.get(k) or {}
        if BPD.es_oferta(k, g, loc):
            continue
        sinp = EB.tipo_persona(g, loc)[0] if (g or loc) else None
        # 19-10 (H40 ad2): `--libres` ofreció un clip nocturno B/N ilegible (r70-ad2) que Gemma rechazó 7/7 → se omiten los
        # oscuros/sin contraste y los de la lista negra / metáfora (misma medición cacheada que `elegir_broll.py`)
        if k in EB.lista_negra():
            omit_leg += 1
            continue
        mot_leg = EB.ilegible(k, EB.es_3d(k, g, loc))
        if mot_leg:
            omit_leg += 1
            continue
        d = (g.get("descripcion") or "").replace("\n", " ")[:110]
        uni = "  ⚠ nombre no-ASCII" if any(ord(c) > 127 for c in k) else ""
        print(f"{'SIN' if sinp else ('CON' if sinp is False else '¿? ')} · {k} · {d}{uni}")
        n += 1
    print(f"{n} libres en {carpeta}" + (f" ({omit_leg} omitidos: oscuros/ilegibles o lista negra)" if omit_leg else ""))


def fijos(raiz):
    """Planos de `edit/split.json` que NO vienen del plan y `--aplicar` CONSERVA: `"fijo": true` o clip fuera del banco
    (08-10, R4-ANG ad10: la pantalla negra del hook `edit/_negro_ondas.mp4` 0-2,40 se borraba al aplicar)."""
    sj = raiz / "edit" / "split.json"
    if not sj.exists():
        return []
    try:
        pl = json.loads(sj.read_text(encoding="utf-8")).get("planos") or []
    except (json.JSONDecodeError, OSError):
        return []
    out = []
    for p in pl:
        c = str(p.get("clip", "")).replace("\\", "/")
        fuera = EB.BANCO.as_posix().lower() not in c.lower() and not (raiz / c).resolve().is_relative_to(EB.BANCO.resolve())
        if p.get("fijo") or fuera:
            out.append(dict(p, fijo=True))
    return out


def _resolver_clip(k):
    """07-11: la MISMA resolución del clip de un cutaway (relativo al banco o absoluto; movido a `first pitido`; sin extensión)
    para los cuadrantes de un `mosaico`."""
    k = str(k or "").replace("\\", "/")
    ruta = Path(k) if Path(k).is_absolute() else EB.BANCO / k
    if not ruta.exists():
        ruta = FP.resolver(ruta)
    if not ruta.exists() and not ruta.suffix:
        ruta = ruta.with_suffix(".mp4")
    return ruta


def repetidos_plan(cut):
    """⛔ 07-11 (Leandro: en las RÉPLICAS, donde la ref reusa, espeja o arma un mosaico con un clip, la edición hace LO MISMO;
    excepción a «ningún clip repetido en el video» sólo en esos planos). -> (stems REPETIDOS sin declarar, declarados
    [«#n stem: reuso_ref»]). Un cutaway con `reuso_ref` (texto no vacío, «S05 P26 = P7») no cuenta para REPETIDO; un `mosaico`
    [4 clips] es UN uso de cada archivo distinto. Sin la declaración, el repetido se sigue marcando (no declarable)."""
    from collections import Counter
    cuenta, decl = Counter(), []
    for n, c in enumerate(cut, 1):
        arch = c.get("mosaico") if isinstance(c.get("mosaico"), list) else [c.get("clip", "")]
        sts = list(dict.fromkeys(Path(str(a)).stem for a in arch if a))
        r = c.get("reuso_ref")
        if isinstance(r, str) and r.strip():
            decl.append(f"#{n} {', '.join(sts)}: {r.strip()}")
            continue
        for st in sts:
            cuenta[st] += 1
    return sorted(k for k, v in cuenta.items() if v > 1), decl


def armar(proy, pieza, plan):
    """→ (planos, problemas[(código, texto)], avisos[str], filas)"""
    T = proy
    W, Bs, tl = TM.bordes(T, pieza, recortes=True)
    cortes, _ = _cortes(T, pieza)
    fin = float(tl.get("out_end") or W[-1]["e"])
    G = EB.cargar(EB.BANCO / "_INDICE_GEMINI.json")
    L = EB.cargar(EB.BANCO / "_INDICE_LOCAL.json")
    ed = EB.cargar(_dl(proy) / "_edicion.json")
    tag = ((ed.get(pieza) or {}) if isinstance(ed, dict) else {}).get("pieza") or pieza
    led = _ledger(proy, pieza, tag)
    import broll_reuso_founder as BRF
    hk, hk_mot, hk_usados = BRF.prohibidos_hook(str(_dl(proy)), pieza)   # 27-10: HOOK H66-H69 → ni banco ni ya entregado
    cut = plan.get("cutaways") or []
    prob, avis, planos, docs, meta, dclip = [], [], [], {}, [], []
    desde = 0
    spans = []
    for n, c in enumerate(cut, 1):
        r = _buscar(W, c.get("texto", ""), desde)
        if not r:
            prob.append(("TEXTO", f"#{n} «{c.get('texto')}» no aparece en el transcript (`--tramos` para verlo)"))
            spans.append(None)
            continue
        spans.append(r)
        desde = r[1] + 1

    # 17-11 (Leandro «si, pasalo», ritmo MAGIC-CLEAN v6): cada cutaway DURA LO QUE SE TARDA EN DECIR SUS PALABRAS ANCLA
    # (`TB.ventana_ancla`: entra −0,04 s / sale +0,10 s; ACCIÓN piso 2,2 s; techo = fin de frase o la entrada del cutaway
    # siguiente). Sin tope fijo: pisa el 2,2 s / 2,6 s del 10-10 / 20-10 y el «switch entre palabras sólo si lo fuerza el tope»
    # del 08-10. Un borde en un corte de toma lo CUBRE (entrada ≤ 2 cuadros antes, salida ≤ 2 después).
    def _corte_tras(i):
        """corte de toma entre W[i] y W[i+1] → (corte, fin de W[i], inicio de W[i+1]) o None."""
        if i is None or i < 0 or i >= len(W) - 1:
            return None
        a, b = W[i]["e"], W[i + 1]["s"]
        cc = [x for x in cortes if a - 0.25 <= x <= b + 0.25]
        return (cc[0], a, b) if cc else None

    def _entrada(i):
        c_ = _corte_tras(i - 1)
        return fr(max(c_[1], c_[0] - 2 / FPS)) if c_ else fr(TB.entrada_palabra(W, i))

    def _salida(t):
        c_ = _corte_tras(max((j for j, w in enumerate(W) if w["s"] < t - 1e-6), default=None))
        return fr(min(c_[2], c_[0] + 2 / FPS)) if c_ else fr(min(fin, t))

    for n, (c, r) in enumerate(zip(cut, spans), 1):
        if not r:
            continue
        i0, i1 = r
        nxt = spans[n] if n < len(cut) and spans[n] and spans[n][0] > i1 else None
        k = str(c.get("clip", "")).replace("\\", "/")
        ruta = Path(k) if Path(k).is_absolute() else EB.BANCO / k
        if not ruta.exists():
            ruta = FP.resolver(ruta)   # clip que Leandro movió a `pitido/first pitido/` (08-10)
        if not ruta.exists() and not ruta.suffix:
            ruta = ruta.with_suffix(".mp4")
        try:
            k = str(ruta.resolve().relative_to(EB.BANCO.resolve())).replace("\\", "/")
        except ValueError:
            pass
        g, loc = G.get(k) or {}, L.get(k) or {}
        texto = " ".join(w["text"] for w in W[i0:i1 + 1])
        accion = TB.es_accion(k, f"{g.get('descripcion') or ''} {c.get('por_que') or ''}", c.get("accion"))
        techo_frase = TB.salida_palabra(W, TB.fin_de_frase(W, i1))
        techo = min(techo_frase, _entrada(nxt[0])) if nxt else techo_frase
        t0 = _entrada(i0)
        _oa, ob = TB.ventana_ancla(W, i0, i1, accion=accion, techo=techo)
        t1 = min(_salida(ob), _entrada(nxt[0])) if nxt else _salida(ob)
        if accion and t1 - t0 < TB.ACCION_MIN_S - TB.TOLERANCIA_S:
            if nxt and techo_frase - t0 > t1 - t0 + 0.1:
                avis.append(f"ACCION_CORTA #{n} «{texto}» acción de {t1 - t0:.2f} s < {TB.ACCION_MIN_S} s: la corta el cutaway "
                            f"#{n + 1} y la frase daba hasta {techo_frase:.2f} → anclar el siguiente más adelante o sacarlo")
            else:
                avis.append(f"#{n} acción «{texto}»: el fin de frase la deja en {t1 - t0:.2f} s (piso {TB.ACCION_MIN_S} s; vale)")
        elif accion and ob > TB.salida_palabra(W, i1) + 1e-3:
            avis.append(f"#{n} acción «{texto}»: piso {TB.ACCION_MIN_S} s → {t0:.2f}-{t1:.2f} ({t1 - t0:.2f} s)")
        planos.append({"t0": t0, "t1": t1, "modo": "full", "in": float(c.get("in", 0) or 0), "clip": str(ruta).replace("\\", "/")})
        # 07-11: espejo / mosaico / reuso_ref «como la ref» pasan al plano de split.json tal cual (split_aroll los dibuja y
        # los valida con edicion-aroll/broll_fx.py); los cuadrantes del mosaico con la misma resolución que el clip
        for _k in ("espejo", "mosaico_in", "reuso_ref"):
            if _k in c:
                planos[-1][_k] = c[_k]
        if isinstance(c.get("mosaico"), list):
            _mq = [_resolver_clip(q) if q else None for q in c["mosaico"]]
            planos[-1]["mosaico"] = [str(q).replace("\\", "/") if q else q for q in _mq]
            for _c, _q in zip(("TL", "TR", "BL", "BR"), _mq):
                if _q is None or not _q.exists():
                    prob.append(("NO_EXISTE", f"#{n} mosaico cuadrante {_c}: {_q}"))
        if hk:
            _rb = BRF.es_del_banco(str(ruta)) if hk == "sin_banco" else None   # H66 «banco_nunca_usado»: el banco vale
            if _rb and not BRF.stock_nuevo_adoptado(_rb, BRF.regla_hooks().get("stock_adoptado_desde", "9999")):
                prob.append(("BANCO_HOOK", f"#{n} {k} — {hk_mot}"))
            if BRF.stem(str(ruta)) in hk_usados:
                prob.append(("USADO_ENTREGADO", f"#{n} {k} (`broll_reuso_founder.py --donde {Path(k).stem[:40]}`)"))
        d = round(t1 - t0, 3)
        docs[n] = (norm(f"{k} {g.get('descripcion') or ''}"), EB.es_3d(k, g, loc))
        if not ruta.exists():
            prob.append(("NO_EXISTE", f"#{n} {k}"))
        else:
            dclip.append((n, planos[-1], _dur(ruta)))   # el material se mide al final (después de cubrir destellos / la cola)
        if TB.excede(d, k, g.get("descripcion") or "", anclado=True):   # anclado: sólo queda el tope de persona caminando
            prob.append(("TOPE_CAMINANDO", f"#{n} «{texto}» {d:.2f} s con persona CAMINANDO: máx. 2,0 s → partir en 2 clips"))
        if d < TB.PISO_BROLL_S - TB.TOLERANCIA_S:
            avis.append(f"#{n} {d:.2f} s < {TB.PISO_BROLL_S} s")
        if BPD.es_oferta(k, g, loc):
            prob.append(("ENDCARD", f"#{n} {k}"))
        ocr = [(x.get("texto") if isinstance(x, dict) and (x.get("conf") or 0) >= 0.8 else (x if isinstance(x, str) else ""))
               for x in ((loc.get("ocr") or {}).get("textos") or [])]
        tv = " ".join([t for t in ocr if t] + [str(g.get("texto_visible") or "")])
        tv = re.sub(r"\b(mentra|labs|mentralabs|\d+ ?ml|gotero|sublingual)\b", " ", norm(tv), flags=re.I)
        if re.search(r"[a-z]{3,}", tv):
            avis.append(f"#{n} el índice ve TEXTO en el cuadro («{tv.strip()[:40]}»): texto_vs_cara_final lo marca (R4-ANG ad3 «LOUD»)")
        if _usado(k, led):
            prob.append(("USADO", f"#{n} {Path(k).stem}"))
        if ruta.exists() and not (g or loc):
            # 28-10 (H66 cuerpo #69): un stock sin índice se elegía por el NOMBRE (traía mano + libro) → aviso
            avis.append(f"#{n} SIN_INDICE {k}: nadie lo miró (manos/personas/objetos/texto) → "
                        f"`stock_video.py --indexar <clip>` (stock) o mirarlo con leer_frames antes de elegirlo")
        sinp_idx, _ = EB.tipo_persona(g, loc) if (g or loc) else (None, [])
        pers = bool(c.get("persona"))
        if sinp_idx is not None and sinp_idx == pers:
            avis.append(f"#{n} declarado {'CON' if pers else 'SIN'} persona; el índice dice {'SIN' if sinp_idx else 'CON'}")
        if EB.tension(texto):
            avis.append(f"#{n} «{texto}» parece TENSIÓN (va Gonza): confirmar")
        meta.append((n, planos[-1], texto, k, pers, c))   # la fila de la ficha se escribe al final (con los bordes ya movidos)
        if n > 1 and planos[-2]["t1"] > t0 + 1e-3:
            prob.append(("SOLAPA", f"#{n} entra {t0:.2f} antes de que salga #{n - 1} ({planos[-2]['t1']:.2f})"))
        if n > 1 and spans[n - 2]:
            ka, kb = Path(cut[n - 2].get("clip", "")).parent.as_posix(), Path(k).parent.as_posix()
            if ka == kb or (cut[n - 2].get("persona") and pers):
                avis.append(f"#{n - 1}→#{n} seguidos de «{kb}»{' y los dos CON persona' if pers else ''}: ¿cuentan cosas DISTINTAS?")
    _rep, _decl = repetidos_plan(cut)   # 07-11: el reuso DECLARADO «como la ref» (`reuso_ref`) no es REPETIDO
    for k in _rep:
        prob.append(("REPETIDO", k))
    for _d in _decl:
        avis.append(f"reuso como la ref: {_d}")
    if cut:
        sinp = sum(1 for c in cut if not c.get("persona"))
        if sinp / len(cut) < SIN_PERSONA_MIN:
            prob.append(("SIN_PERSONA", f"{sinp}/{len(cut)} = {100 * sinp / len(cut):.0f} %"))
        if len(cut) >= 4 and not any(re.search(r"sublingual/(3d/|the_|NEW)", str(c.get("clip", ""))) for c in cut):
            prob.append(("SIN_SUBLINGUAL", "agregar el 3D sublingual sobre la frase de la vía"))
        menc = [i for i, w in enumerate(W) if re.search(r"pitido|zumbido", norm(w["text"]))][:2]
        for n, (c, r) in enumerate(zip(cut, spans), 1):  # nombre O descripción del índice (r65-ad1_agujas-pulsan = oreja 3D)
            if r and any(r[0] <= i <= r[1] for i in menc) and not re.search(r"pitido|oido|oreja|\bear\b|tinnit|zumbid",
                                                                             (docs.get(n) or ("",))[0]):
                prob.append(("PITIDO", f"«{c.get('texto')}» → {Path(c['clip']).stem}"))
        # Leandro 08-10: «firstpitido son los PRIMEROS que deben elegirse al referirse al pitido/zumbido» → todo b-roll sobre
        # una frase que lo nombra sale de la carpeta mientras quede alguno sin usar en el video
        menc_all = [i for i, w in enumerate(W) if re.search(r"pitido|zumbido|tinnitus", norm(w["text"]))]
        rel = [_rel_banco(FP.resolver(c.get("clip", ""))) for c in cut]   # resolver: clip movido a first pitido
        usados = {Path(x).stem.lower() for x in rel}
        libres = [k for k in FP.claves() if Path(k).stem.lower() not in usados]
        for n, (c, r) in enumerate(zip(cut, spans), 1):
            if r and any(r[0] <= i <= r[1] for i in menc_all) and not FP.es_first(rel[n - 1]) and libres:
                prob.append(("PITIDO_FIRST", f"«{c.get('texto')}» → {Path(str(c['clip'])).stem}: va uno de `pitido/first pitido/` "
                                             f"({len(libres)} sin usar; `elegir_broll.py` los da primero)"))
        du, d3 = docs.get(len(cut)) or ("", True)
        if not (re.search(r"frasco/real", du) or (re.search(r"frasco|gotero|mentra", du) and not d3)):
            prob.append(("ULTIMO_NO_FRASCO", Path(str(cut[-1].get("clip", ""))).stem))
    fj = fijos(_dl(proy) / pieza)
    # 17-11 (ritmo Magic Clean, editar_magic.py L596): hueco de cara < 0,45 s entre dos cutaways (o un cutaway y un FIJO) y
    # < 0,35 s en la cabeza → se cubren (comparten borde); los FIJOS de split.json no se mueven. La cola va abajo (mide el material).
    TB.cubrir_destellos(sorted(planos + fj, key=lambda x: x["t0"]), None, fijo=lambda x: bool(x.get("fijo")), W=W)
    for f in fj:
        for n, p in enumerate(planos, 1):
            if f["t0"] < p["t1"] - 1e-3 and p["t0"] < f["t1"] - 1e-3:
                prob.append(("SOLAPA", f"#{n} ({p['t0']:.2f}-{p['t1']:.2f}) pisa el plano FIJO {Path(f['clip']).name} "
                                       f"{f['t0']:.2f}-{f['t1']:.2f} de split.json (se conserva al aplicar)"))
    # 11-10 (H21 ad2): re-aplicar el plan tras `bajar_aroll_titular` daba COLA_AROLL_MICRO (no declarable) porque el plano FIJO ya
    # termina en el borde SNAPEADO (2,733) y el plan calcula el crudo (2,833): el rojo abortaba TODO (nada se escribía, ni el
    # estirado del último cutaway, que igual se imprimía). Un cutaway que arranca a < MICRO s tras el fin de un FIJO se pega a él.
    for f in fj:
        for p in planos:
            if 0.001 < p["t0"] - f["t1"] < MICRO and not p.get("fijo"):
                avis.append(f"cutaway {Path(p['clip']).stem[:30]} {p['t0']:.3f} pegado al fin del plano FIJO {f['t1']:.3f} "
                            f"(a-roll de {p['t0'] - f['t1']:.3f} s = micro-plano)")
                p["t0"] = f["t1"]
    # 10-10 (H22 ad6 «corte bug»): el último cutaway termina en el borde de la VOZ y el motor termina el video en voz + cola →
    # quedan 1-4 cuadros de a-roll DESPUÉS (flash). Al final se ESTIRA el último cutaway hasta el FIN exacto del video (`out_end`
    # del timeline) si quedan < 0,35 s (17-11, `TB.DESTELLO_BORDE_S`), el clip tiene material y no es persona caminando; si no se
    # puede y quedan < 0,3 s, rojo con las salidas.
    # Lo mismo al principio y entre dos cutaways (ahí sólo rojo: no se mueve un borde que cae en minipausa).
    sal = ("salidas: (a) correr el INICIO del cutaway (anclarlo a menos texto) para que el clip alcance / no pase 2,0 s caminando; "
           "(b) recortar la cola de silencio del video (que `out_end` coincida con el fin de la voz); "
           "(c) terminar en a-roll con ≥ 0,3 s (acortar el cutaway)")
    todos = sorted(planos + fj, key=lambda x: x["t0"])
    if todos:
        if 0.001 < todos[0]["t0"] < MICRO:
            prob.append(("COLA_AROLL_MICRO", f"a-roll de {todos[0]['t0']:.3f} s ({round(todos[0]['t0'] * FPS)} cuadros) ANTES del primer cutaway: "
                                              f"empezar el cutaway en 0 o a ≥ {MICRO} s"))
        for a_, b_ in zip(todos, todos[1:]):
            if 0.001 < b_["t0"] - a_["t1"] < MICRO:
                prob.append(("COLA_AROLL_MICRO", f"a-roll de {b_['t0'] - a_['t1']:.3f} s entre dos cutaways ({a_['t1']:.3f}-{b_['t0']:.3f}): "
                                                  f"pegar los bordes o dejar ≥ {MICRO} s"))
        ult = todos[-1]
        cola = fin - ult["t1"]
        if 0.001 < cola < TB.DESTELLO_BORDE_S:
            if ult.get("fijo"):
                if cola < MICRO:
                    prob.append(("COLA_AROLL_MICRO", f"quedan {cola:.3f} s de a-roll tras el plano FIJO {Path(ult['clip']).name}; {sal}"))
            else:
                k_ = _rel_banco(ult["clip"])
                g_ = G.get(k_) or {}
                dn = round(fin - ult["t0"], 3)
                dc = _dur(Path(ult["clip"]))
                if TB.excede(dn, k_, g_.get("descripcion") or "", anclado=True):
                    if cola < MICRO:
                        prob.append(("COLA_AROLL_MICRO", f"quedan {cola:.3f} s ({round(cola * FPS)} cuadros) de a-roll tras el último "
                                                          f"cutaway y estirarlo a {dn:.2f} s pasa el tope de persona caminando "
                                                          f"({TB.TOPE_CAMINANDO_S:.1f} s); {sal}"))
                elif dc is not None and dc + 0.02 < ult["in"] + dn:
                    if cola < MICRO:
                        prob.append(("COLA_AROLL_MICRO", f"quedan {cola:.3f} s de a-roll tras el último cutaway y el clip no tiene "
                                                          f"material ({dc:.2f} s < in {ult['in']:.2f} + {dn:.2f}); {sal}"))
                else:
                    ult["t1"] = round(fin, 3)
                    avis.append(f"último cutaway ESTIRADO {cola:.3f} s ({round(cola * FPS)} cuadros) hasta el fin del video ({fin:.3f} s): "
                                f"sin a-roll de 1-10 cuadros al final")
    for n, p, dc in dclip:   # material del clip, con los bordes ya movidos
        if dc is not None and dc + 0.02 < p["in"] + (p["t1"] - p["t0"]):
            avis.append(f"#{n} el clip dura {dc:.2f} s y el tramo pide {p['in'] + p['t1'] - p['t0']:.2f} (desde in): split_aroll lo ESTIRA")
    # 17-11: el techo del cutaway es el FIN DE FRASE — tapar habla de dos oraciones es rojo (no declarable)
    for n, p, texto, *_r in meta:
        cf = TB.cruza_frase(p["t0"], p["t1"], W)
        if cf:
            prob.append(("CRUZA_FRASE", f"#{n} «{texto}» {p['t0']:.2f}-{p['t1']:.2f} tapa habla de dos oraciones ({cf}): un cutaway "
                                        f"por oración (o anclarlo a una sola)"))
    _tod = planos + fj
    _cub = TB.cobertura(_tod, fin)
    if _cub > TB.SIN_CARA_MAX:
        avis.append(f"SIN_CARA b-roll en el {100 * _cub:.0f} % del video (> {100 * TB.SIN_CARA_MAX:.0f} %): la cara vuelve en las frases "
                    f"de confesión / opinión (Magic Clean v1 dio 87 % y se bajó a 71 %)")
    _enu = []
    for a_, b_, k_ in TB.rachas(_tod, W=W, enumeraciones=_enu):
        avis.append(f"RACHA {k_} b-roll seguidos {a_:.2f}-{b_:.2f} (máx. {TB.RACHA_MAX}): dejar la cara en una frase del medio")
    for a_, b_, k_ in _enu:  # 17-11 Leandro «se puede»: en una enumeración valen > 3 seguidos (Magic Clean v6: 6)
        avis.append(f"(info) {k_} b-roll seguidos {a_:.2f}-{b_:.2f} en una ENUMERACIÓN: vale (Leandro 17-11)")
    if fj:
        avis.append(f"{len(fj)} plano(s) FIJO(s) de split.json se conservan: "
                    + ", ".join(f"{Path(f['clip']).name} {f['t0']:.2f}-{f['t1']:.2f}" for f in fj))
    huecos = []
    t = 0.0
    for pl in sorted(planos + fj, key=lambda x: x["t0"]) + [{"t0": fin, "t1": fin}]:
        if pl["t0"] - t > GONZA_MAX:
            huecos.append(f"{t:.2f}-{pl['t0']:.2f} ({pl['t0'] - t:.1f} s)")
        t = max(t, pl["t1"])
    if huecos:
        if TPZ.es_founder(_dl(proy)):
            prob.append(("GONZA_5S", " · ".join(huecos)))
        else:
            avis.append(f"GONZA_5S {' · '.join(huecos)}: > {GONZA_MAX:.0f} s de a-roll solo — informativo (regla FOUNDER; "
                        "fuera de FOUNDER el cierre no corre huecos_broll)")
    filas = [f"| {tag} | {p['t0']:.2f}-{p['t1']:.2f} «{tx}» | {k_.rsplit('.', 1)[0]} | full | "
             f"{'CON persona' if pe else 'sin persona'}{' · ' + c_['por_que'] if c_.get('por_que') else ''} |"
             for _n, p, tx, k_, pe, c_ in meta]
    return planos, prob, avis, filas, tag, (sum(1 for c in cut if not c.get("persona")), len(cut))


def _ficha(raiz, filas, resumen):
    f = raiz / "_FICHA.md"
    if not f.exists():
        return
    txt = f.read_text(encoding="utf-8")
    sec = ("## PLAN DE B-ROLL (coordinador — el editor NO elige clips; sólo cambia uno si un gate lo rechaza, y lo dice)\n"
           f"- Fuente: `_PLAN-BROLL.json` → `edit/split.json` por `scripts/banco/plan_broll.py --aplicar` ({time.strftime('%d-%m %H:%M')}). "
           "Si el build cambia, `plan_broll.py <proy> <pieza> --aplicar` de nuevo (ancla al texto) y `editar.py … --desde build`.\n"
           f"- {resumen}\n\n| pieza | tramo | clip | modo | nota |\n|---|---|---|---|---|\n" + "\n".join(filas) + "\n")
    m = re.search(r"^## PLAN DE B-ROLL.*?(?=^## |\Z)", txt, flags=re.S | re.M)
    txt = txt[:m.start()] + sec + "\n" + txt[m.end():] if m else txt.rstrip() + "\n\n" + sec
    f.write_text(txt, encoding="utf-8")


def _usados(raiz, tag, filas):
    f = raiz.parent / "_BROLL-USADOS.md"
    if not f.exists():
        return
    lns = [ln for ln in f.read_text(encoding="utf-8").splitlines() if not (ln.startswith("|") and ln.split("|")[1].strip() == tag)]
    f.write_text("\n".join(lns + filas) + "\n", encoding="utf-8")


def ventana_insert(proy, pieza, texto, mas):
    """01-11 (Leandro, reglas/BROLL.md § «INSERTS: su tramo + hasta 2 tramos más»): SÓLO LECTURA. Dónde entra y sale un INSERT que
    nombra `texto`: su tramo + `mas` tramos siguientes libres (default 1, máximo 2), bordes entre palabras, al cuadro. No escribe
    nada: imprime la ventana y los comandos para declararlo. El «cambio de objeto» no se mide: lo decide el coordinador."""
    import broll_vs_reglas as BR
    try:
        ts = BR.tramos_pieza(proy, pieza)
    except LT.NoAplica as ex:
        print(f"!! {proy}/{pieza}: {ex} → la ventana de un insert se mide sobre el ARMADO (`editar.py {proy} {pieza}` hasta build)")
        sys.exit(1)
    W = ts["words"]
    r = _buscar(W, texto, 0)
    if not r:
        print(f"!! «{texto}» no aparece tal cual en el habla de {proy}/{pieza} (`--tramos` muestra el texto partido)")
        sys.exit(1)
    v = BR.ventana_insert(proy, pieza, r[0], r[1], mas=mas, ts=ts)
    o = LT._off(LT._tl(proy, pieza))
    print(f"{proy}/{pieza} · insert que nombra «{texto}» (palabras {r[0]}-{r[1]})")
    print(f"  ventana {v['t0']:.3f}-{v['t1']:.3f} ({v['t1'] - v['t0']:.2f} s, tiempo del entregable) · su tramo + "
          f"{v['mas_dado']} (pedido + {v['mas_pedido']}, máximo + {TB.TRAMOS_INSERT_MAX - 1}) · sin techo de fin de frase")
    for k, t in zip(range(v["k0"], v["k1"] + 1), v["tramos"]):
        print(f"    tramo {k}: «{t}»")
    for x in v["avisos"]:
        print(f"  ⚠ {x}")
    print("  cambio de objeto: NO se mide (lo decide el coordinador); si el objeto cambia antes, cortar ahí, entre palabras")
    print(f"  recuadro sobre el entregable: python scripts/componer/post_fx.py {proy} {pieza} --agregar insert_recuadro "
          f"--imagen <ruta> --desde {v['t0']:.3f} --hasta {v['t1']:.3f}")
    print(f"  detrás de la cabeza (tiempo del a-roll): python scripts/componer/inserts_detras.py {proy}/{pieza}/edit --sugerir "
          f"--t0 {v['t0'] - o:.3f} --t1 {v['t1'] - o:.3f} --fuentes <clip> --escribir")
    print(f"VENTANA_INSERT t0={v['t0']:.3f} t1={v['t1']:.3f} tramos={v['k1'] - v['k0'] + 1}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proy")
    ap.add_argument("pieza")
    ap.add_argument("--tramos", action="store_true")
    ap.add_argument("--ventana-insert", metavar="TEXTO",
                    help="01-11: dónde entra/sale un INSERT que nombra TEXTO (su tramo + --tramos-mas libres); sólo lectura")
    ap.add_argument("--tramos-mas", type=int, default=TB.TRAMOS_INSERT_MAS_DEFAULT, choices=(0, 1, 2),
                    help=f"tramos siguientes que suma el insert (default {TB.TRAMOS_INSERT_MAS_DEFAULT}, máximo 2)")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--plan", help="leer el plan de otra ruta (validar en SECO sin tocar la pieza)")
    ap.add_argument("--libres", metavar="CARPETA", help="clips de esa carpeta del banco NO usados (ledger) ni endcard")
    a = ap.parse_args()
    proy = TM._tanda(a.proy)
    if a.tramos:
        return tramos(proy, a.pieza)
    if a.ventana_insert:
        return ventana_insert(proy, a.pieza, a.ventana_insert, a.tramos_mas)
    if a.libres:
        return libres(proy, a.pieza, a.libres)
    raiz = _dl(proy) / a.pieza
    pf = Path(a.plan) if a.plan else raiz / "_PLAN-BROLL.json"
    if a.plan and a.aplicar:
        sys.exit("--aplicar lee SIEMPRE <pieza>/_PLAN-BROLL.json (copiarlo ahí primero)")
    if not pf.exists():
        sys.exit(f"falta {pf} (lo escribe el coordinador; `--tramos` para planificar)")
    plan = json.loads(pf.read_text(encoding="utf-8"))
    planos, prob, avis, filas, tag, (sinp, tot) = armar(proy, a.pieza, plan)
    # 03-11 (F2 «controles bien de entrada»): el plan se ANCLA como lo va a componer split_aroll (cuadro exacto, cubre el corte,
    # borde compartido, cabeza/cola, material del clip; scripts/comun/anclar_broll.py) y se mide con la MISMA cuenta de huecos
    # que el cierre (huecos_broll.medir): lo que el plan dice = lo que el render mide. Sin edit/timeline.json no se ancla.
    edit_ = raiz / "edit"
    fj = fijos(raiz)   # leídos ANTES de pisar split.json
    if (edit_ / "timeline.json").exists():
        for n_ in AB.anclar_split(edit_, sorted(planos + fj, key=lambda x: x["t0"])):
            print(f"  ancla {n_}")
        try:
            import huecos_broll as HB
            cand_ = sorted(planos + fj, key=lambda x: x["t0"])
            fo_ = TPZ.es_founder(_dl(proy))   # 12-11: huecos_broll corre en el cierre SÓLO en FOUNDER
            for x_, y_ in HB.medir(edit_, 3.0, cand_):
                avis.append(f"HUECO {x_:.2f}-{y_:.2f} s ({y_ - x_:.1f} s de a-roll full sin nada distinto): "
                            + ("huecos_broll del cierre lo da ROJO si después no entra un zoom / texto eventual / insert ahí" if fo_
                               else "informativo (fuera de FOUNDER el cierre no corre huecos_broll)"))
            if fo_ and TPZ.tipo_founder(proy) == "cuerpo":
                for x_, y_ in HB.medir(edit_, 4.0, cand_, legacy=True):
                    prob.append(("HUECO_4S_CIERRE", f"{x_:.2f}-{y_:.2f} s ({y_ - x_:.1f} s sin b-roll)"))
        except Exception as ex_:  # noqa: BLE001
            avis.append(f"no pude medir los huecos como el cierre ({type(ex_).__name__}: {ex_})")
    decl = plan.get("declarado") or {}
    rojos = []
    for cod, txt in prob:
        declarable = CODIGOS.get(cod, (False,))[0]
        d = decl.get(cod) if declarable else None
        if isinstance(d, dict):  # por clip: {"USADO": {"<parte del nombre>": "motivo"}}
            d = next((v for kk, v in d.items() if kk in txt), None)
        if d:
            print(f"  DECLARADO {cod}: {txt} — {d}")
        else:
            rojos.append(f"  !! {cod} ({CODIGOS.get(cod, (0, ''))[1]}): {txt}" + ("" if declarable else "  [no declarable]"))
    for p in planos:
        print(f"  {p['t0']:6.2f}-{p['t1']:6.2f} ({p['t1'] - p['t0']:.2f})  {Path(p['clip']).stem[:60]}")
    for x in avis:
        print(f"  ⚠ {x}")
    print("\n".join(rojos))
    resumen = f"{tot} b-rolls · sin persona {sinp}/{tot} = {100 * sinp / max(tot, 1):.0f} %"
    print(f"plan_broll {proy}/{a.pieza} ({tag}): {resumen} · {len(rojos)} rojo(s) · {len(avis)} aviso(s)")
    if rojos:
        # 11-10 (H21 ad2): los avisos «ESTIRADO…» se imprimen ANTES de este corte y parecían escritos: con algún rojo NO se escribe nada
        if a.aplicar:
            print("!! NADA SE ESCRIBIÓ en edit/split.json (hay rojos): los avisos «ESTIRADO/pegado» de arriba NO quedaron aplicados")
        sys.exit(1)
    if not a.aplicar:
        print("(sin --aplicar: nada se escribió; los avisos «ESTIRADO/pegado» sólo se aplican con --aplicar)")
        return
    sj = raiz / "edit" / "split.json"
    base = {}
    if sj.exists():
        base = json.loads(sj.read_text(encoding="utf-8"))
        sj.with_name(f"split.json.bak-{time.strftime('%m%d-%H%M%S')}").write_text(sj.read_text(encoding="utf-8"), encoding="utf-8")
    out = {"_nota": f"PLAN DEL COORDINADOR ({tag}): cutaways full generados por scripts/banco/plan_broll.py desde "
                    f"_PLAN-BROLL.json + {len(fj)} plano(s) FIJO(s) conservados",
           "costura_y": base.get("costura_y", 1056), "planos": sorted(planos + fj, key=lambda x: x["t0"])}
    if base.get("placas"):
        out["placas"] = base["placas"]
    sj.parent.mkdir(parents=True, exist_ok=True)
    sj.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    _ficha(raiz, filas, resumen)
    _usados(raiz, tag, filas)
    print(f"→ {sj} · ficha § PLAN DE B-ROLL · _BROLL-USADOS.md ({len(filas)} filas de {tag})")
    # 03-11 (F2): las pantallas verdes / PIP (compose.json, si ya está) se anclan igual (grilla · corte · pre-roll de 2 cuadros ·
    # material del clip): marco_pip las compone tal cual y bordes_broll mide eso.
    cj = raiz / "edit" / "compose.json"
    if cj.exists() and (raiz / "edit" / "timeline.json").exists():
        C_ = json.loads(cj.read_text(encoding="utf-8"))
        n_ = AB.anclar_compose(raiz / "edit", C_)
        if n_:
            cj.with_name(f"compose.json.bak-{time.strftime('%m%d-%H%M%S')}").write_text(cj.read_text(encoding="utf-8"), encoding="utf-8")
            cj.write_text(json.dumps(C_, ensure_ascii=False, indent=1), encoding="utf-8")
            for x_ in n_:
                print(f"  ancla compose: {x_}")
    # 08-10 (pedido de la sesión coordinadora): si algún borde no cubre un corte de toma, `snap_broll_cortes --aplicar`
    # se corre acá mismo (ahorra una vuelta por pieza); su «receta de recomposición» no hace falta: el editor sigue con
    # `editar.py --desde build`, que recompone el split.
    # 08-10: el script vive en scripts/COMPONER (estaba apuntando a verificar/: «sin salida» y nunca se aplicaba)
    snap = [sys.executable, str(EDIC / "scripts" / "componer" / "snap_broll_cortes.py"), proy, a.pieza]
    r = subprocess.run(snap, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if not r.stdout.strip():
        sys.exit(f"!! snap_broll_cortes no corrió (rc {r.returncode}): {r.stderr.strip()[-300:]}")
    if r.returncode != 0:
        subprocess.run(snap + ["--aplicar"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        r = subprocess.run(snap, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print("snap_broll_cortes --aplicar corrido (bordes al corte de toma)")
    print("snap_broll_cortes:", (r.stdout.strip().splitlines() or ["(sin salida)"])[-1], "" if r.returncode == 0 else "← REVISAR")
    # postcondición (11-10, H21 ad2): lo impreso como aplicado TIENE que estar en el archivo FINAL (tras el snap): último plano del plan
    rel_ = json.loads(sj.read_text(encoding="utf-8")).get("planos") or []
    if planos:
        u_ = max(planos, key=lambda x: x["t0"])
        w_ = [q for q in rel_ if str(q.get("clip")) == str(u_["clip"])]
        if not w_ or abs(w_[-1]["t1"] - u_["t1"]) > 0.002:
            print(f"!! split.json NO quedó con el último cutaway {Path(u_['clip']).stem[:30]} t1={u_['t1']:.3f} "
                  f"(archivo: {w_[-1]['t1'] if w_ else 'ausente'}): revisar antes de seguir")
    print(f"siguiente: python editar.py {proy} {a.pieza} --desde build  (y el cierre)")


if __name__ == "__main__":
    main()
