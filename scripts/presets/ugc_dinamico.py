"""ugc_dinamico.py — estilo de subtítulo UGC-DINÁMICO: TODA la pieza con presets de texto, cada frase con el suyo
(como la referencia `Downloads/videomm.mp4`), en lugar del subtítulo normal.

Leandro 28-09: «Definí el uso constante de todos los presets como estilo de subtítulos ugc-dinámico».
Sólo cuando Leandro lo pide: se declara `"estilo": "ugc-dinamico"` en `_edicion.json` de la pieza. En el HOOK
va cualquier preset; el cartel del hook ya no es obligatorio con este estilo.

    python scripts/presets/ugc_dinamico.py <TANDA> <pieza> --plan        # <pieza>/_PLAN-UGC-DINAMICO.md (revisar ANTES)
    python scripts/presets/ugc_dinamico.py <TANDA> <pieza> --aplicar     # PARCHE: escribe "presets" en edit/job.json
    python scripts/presets/ugc_dinamico.py <TANDA> <pieza> --verificar   # gate (editar.py lo corre en `subs`)
    python editar.py <TANDA> <pieza> --desde subs                        # quema como siempre

<TANDA> = nombre en Downloads o ruta absoluta. Lee `edit/job.json` (rol = `seccion` de cada take),
`edit/timeline.json` (tiempos de palabra) y, si el take no trae `seccion`, la etiqueta del bloque del `.md`
del guión (`_edicion.json` → `guion`, parser de `ficha_pieza.py`). Nunca re-corre `armar_job`.

REGLAS VIGENTES (Leandro 28-09 y 29-09; detalle y porqué: analisis/PRESETS-VIDEOMM.md § CATÁLOGO 29-09;
datos: presets_texto.json → "catalogo"):
  · CARTELES: cada oración se reparte en carteles cortos sucesivos (ideal ≤ 20 letras, tope 34), cortando por
    sentido; el cartel puede RESUMIR relleno pero nunca inventa ni reordena («lo más fiel al guión posible»).
    Tamaño estándar fijo (chica 60 px / GRANDE 144 px): lo que no entra se PARTE, no se achica. Dos niveles: máx.
    2 renglones a la vez con GRANDE, 3 si es todo chico (el hook, 3).
  · QUÉ PRESET: el MOMENTO del guión (hook, nombre del producto, número, 3 ítems, contraste, «lo mejor…», oferta,
    lugares, prueba social, advertencia → coro, mecanismo) y, si no, la BASE GDR 1 (todos_repiten; >5 palabras,
    hook_pregunta_apilada). Rótulos de ENUMERACIÓN («Señal uno») = obligatorios, su propio cartel, el MISMO GDR 2
    en toda la pieza (varía entre piezas; --enum-preset). cta_carteles retirado.
  · FRECUENCIA: en toda ventana de 8 s ≤ 2 presets DISTINTOS de oportunidad (GDR 2/3; A-B-A y repetir valen; la
    base no cuenta) y ≥ 1 oportunidad (si pasan 5,5 s sin una, se fuerza, rotando). GDR 3: máx. 2 por pieza.
  · DÓNDE: GDR 1 SIEMPRE en el mismo espacio de la pieza (`espacio_gdr1`, ±30 px). El resto busca EL ESPACIO
    (arriba de la cabeza / abajo del cuello, sin tocarlos); permisos «centro» y «detrás de la cabeza» (compositor
    detras_cabeza.py, la persona tapa ≤ 30 %); lista_apilada fija; coro superpuesto. El subtítulo (donde no hay
    preset) va a la altura del renglón chico de la base (`mv_sub` → "mv" del job).
  · LECTURA MÍNIMA: renglón ≥ max(0,5 s, letras/20), cartel ≥ max(0,8 s, letras/20); el renglón corto entra antes
    dentro de su conjunto; el conjunto siguiente NUNCA se atrasa: si la voz va más rápido, falta ≤ 0,1 s = aviso.
  · COLOR: BLANCO, sin amarillo (03-10 Leandro: «el estándar es sin el amarillo»; antes acento amarillo del karaoke y
    «a veces amarillo» en la base: sólo con `"amarillo": true` en la pieza). CONTRASTE: lo elige qa_contraste_render por
    pieza contra el umbral (halo del sub y de los presets juntos, "silueta_fuerza").
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parent.parent
DL = EDIC.parent
sys.path.insert(0, str(AQUI))
import presets_texto as PT  # noqa: E402
import numeros_es as _N  # noqa: E402  (14-11: LA regla de números de subs.py; presets_texto ya puso la skill en el path)

ANCHO = 0.795                         # centrado: 540 + 0,795·540 = 969 (+8 de halo ≤ 980)
SAFE = (0, 0, 1080, 1920)             # 22-10 noche: zona segura FUERA (T1) = bordes del cuadro; x0 ≥, y0 ≥, x1 ≤, y1 ≤ (px 1080×1920)
MARGEN_CAB = 30
PASO_CAB = 0.5
MAXW = 8                              # palabras por frase (el hook, hasta 14 en 3 renglones)
# 29-09: el catálogo (GDR · ubicación · permisos) vive en presets_texto.json → "catalogo"
CATG = PT.CAT["presets"]
FREC = PT.CAT["frecuencia"]
RETIRADOS = {p for p in CATG if PT.catalogo(p)["estado"] == "retirado"}      # cta_carteles
GDR = {p: PT.catalogo(p)["gdr"] for p in PT.PRESETS}
BASE_GDR1 = ["todos_repiten", "hook_pregunta_apilada"]                        # la base: siempre en el MISMO espacio
ROTA_GDR2 = ["keyword_dos_niveles", "atributos", "palabra_fantasma", "dos_carteles_escalonados"]   # rompe-monotonía
TOL_BANDA = 30                                         # px que un bloque GDR 1 alto puede correrse dentro de su espacio
# 29-09 (Leandro: «cuando se enumera razones, señales, etc etc ponerlo con un GDR 2 (el mismo cada enumeración en el
# mismo video. entre videos puede variar)») → el RÓTULO de cada ítem («Señal uno:», «Razón dos», «la primera señal»)
# es su propio cartel, con UN preset GDR 2 fijo para toda la pieza (elegido por pieza entre estos, o --enum-preset)
ENUM_OPC = ["keyword_dos_niveles", "atributos", "palabra_fantasma"]
ENUM_NOMBRES = {"senal", "senales", "razon", "motivo", "paso", "error", "clave", "beneficio", "sintoma", "habito", "mito",
                "consejo", "tip", "causa", "regla", "secreto", "etapa", "fase", "punto", "cosa", "forma", "manera"}
ENUM_NUM = {"uno", "una", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez"}
ENUM_ORD = {"primero", "primera", "primer", "segundo", "segunda", "tercero", "tercera", "tercer", "cuarto", "cuarta",
            "quinto", "quinta", "sexto", "sexta", "ultimo", "ultima"}
MODIF_CLAVE = {"misma", "mismo", "mismas", "mismos", "unica", "unico", "gran", "principal", "verdadera", "verdadero",
               "real", "sola", "solo", "propia", "propio", "nueva", "nuevo", "mejor", "peor"}   # «la MISMA RAÍZ»
_ENUM = {"spans": []}  # [(i0, i1)] rótulos de enumeración de la pieza (los arma marcas_enum)
SIL_W, SIL_H = 27, 48                                # grilla de la silueta (celdas de 40 px)
ALTO_GDR1 = 300                                       # px 1080: chica (60) + aire + GRANDE (144) con tilde/desc/halo
RE_ENFASIS = re.compile(r"\b(si no se|si no lo|nunca|jamas|no da tregua|ni de dia ni de noche|cada vez peor)\b")
MAX_LETRAS = PT.MAX_LETRAS                             # 34
PESO_OJOS_BOCA = 60                                    # costo de tapar ojos o boca (ambos a la vez = prohibido)
EST_PX = (PT.EST["chico_cap"] * PT.K, PT.EST["grande_cap"] * PT.K)   # 60 / 144 px de mayúscula (1080x1920)

# 07-10 (Leandro): ESTÁNDAR de texto en pantalla (scripts/comun/texto_estandar.py): margen 148 px/lado (bloque ≤ 784),
# ascendente 49 px (Montserrat → cap 46 px = 0,767 × la chica de 60), GRANDE conserva su proporción. Por pieza:
# `"texto_estandar": true` en su entrada de _edicion.json → cada spec lleva ancho_max, est_f y los caps escalados.
STD_F = [None]


def _std_factor():
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import texto_estandar as TE
    from PIL import ImageFont
    ft = ImageFont.truetype(str(EDIC / "fonts" / PT.FUENTES["montserrat"][1]), 200)
    asc = ft.getbbox("lhk")[3] - ft.getbbox("lhk")[1]; cap = ft.getbbox("H")[3] - ft.getbbox("H")[1]
    return (TE.ALTO_ASCENDENTE * cap / asc) / EST_PX[0], TE.ANCHO_MAX / 1080


def std_spec(sp):
    """aplica el estándar de texto en pantalla a un spec (no-op si la pieza no lo pidió)."""
    if not STD_F[0]: return sp
    f, am = STD_F[0]
    sp["ancho_max"] = round(am, 4); sp["est_f"] = round(f, 4); sp["x_izq"] = 148
    base = PT.CFG["presets"][sp["preset"]]; cfg = dict(sp.get("cfg") or {})
    for k, v in base.items():
        if k in cfg: continue
        if k in ("cap", "caps", "paso", "escalon", "hueco") or k.endswith("_cap"):
            if isinstance(v, (int, float)) and not isinstance(v, bool): cfg[k] = round(v * f, 3)
            elif isinstance(v, list) and all(isinstance(x, (int, float)) for x in v): cfg[k] = [round(x * f, 3) for x in v]
    sp["cfg"] = cfg
    return sp


# 14-11: era una COPIA palabra por palabra de la tabla de subs.py (sin centenas: «ochocientos» quedaba en palabras);
# ahora es LA tabla (numeros_es.NUM). Copia vieja: _backup-motor/2026-11-14-numeros/ugc_dinamico.py
NUM = _N.NUM   # = subs.py (el disp que recibe el preset)
PESO = {
    "mentra": 10, "gotero": 8, "sublingual": 8, "gotitas": 7, "gotas": 7, "lengua": 8,
    "microcirculacion": 9, "circulacion": 8, "sangre": 8, "nervio": 8, "celulas": 7, "digestion": 7, "raiz": 7,
    "pastillas": 8, "melatonina": 8, "magnesio": 7,
    "pitido": 9, "pitidos": 9, "zumbido": 9, "tinnitus": 9, "silbido": 9, "ruido": 7, "oido": 6, "cronico": 8,
    "dolor": 7, "constante": 7, "insomnio": 8, "ansiedad": 8, "aislamiento": 8, "concentracion": 8, "niebla": 7, "silencio": 6,
    "presion": 7, "tapado": 6, "tregua": 7, "dormir": 6, "dormirse": 6, "intensidad": 6, "cerebro": 6,
    "otorrinolaringologo": 7, "senales": 7, "dano": 7, "familias": 6, "absorbidos": 6, "naturales": 5,
    "garantia": 8, "envio": 7, "gratis": 7, "2x1": 9, "stock": 6, "dinero": 7, "enlace": 7, "link": 7,
    "diferencia": 5, "personas": 5, "directo": 6, "proteger": 5, "recuperarse": 5, "normales": 5,
}
STOP = set("""a al ante bajo con contra de del desde en entre hacia hasta para por segun sin sobre tras y e o u ni que
el la los las un una unos unas lo le les se me te nos mi tu su sus mis tus este esta ese esa esos esas eso esto
es son era fue ser estar esta estan estas hay ha han he tiene tienen puede pueden suele suelen va van vas hace
hacen muy mas ya no si como cuando donde porque pero cada vez""".split())
CORTE_ANTES = set("que porque pero y o ni para sin con de del en a al el la los las un una se le lo cuando si tras".split())
PEGA = set("no ya muy tan mas ni".split())          # no se corta DESPUÉS de estas («no | se pierde»)
ACTIVOS = {"ginkgo", "melisa", "vitaminas", "vitamina", "b6", "b9", "b12", "d3", "selenio", "magnesio", "zinc", "biloba"}
MECANISMO = {"microcirculacion", "circulacion", "sangre", "nervio", "celulas", "digestion", "raiz", "lengua",
             "sublingual", "absorbidos", "cerebro"}
OFERTA = {"sublingual", "garantia", "envio", "gratis", "2x1", "stock", "devuelven", "dinero", "descuento", "promo"}
LUGARES = {"argentina", "mexico", "espana", "chile", "uruguay", "colombia", "peru", "latam", "paises", "mundo"}
RE_CONTRASTE = re.compile(r"\b(deja de|en vez de|en lugar de|ya no|a diferencia de|pastillas|melatonina)\b")
RE_MEJOR = re.compile(r"\b(lo mejor|y encima|la clave|lo mas importante)\b")
RE_CTA = re.compile(r"\b(enlace|link|abajo)\b")
RE_PRUEBA = re.compile(r"\b(cuentan|dicen|repiten|comentan|muchos|todos)\b")
RE_CORO = re.compile(r"\b(no sos el unico|no sos la unica|no estas solo|no estas sola|le pasa a muchos)\b")
N = PT.norm


# ───────────────────────── carga ─────────────────────────
def rutas(tanda, pieza):
    T = Path(tanda) if Path(tanda).is_absolute() else DL / tanda
    if not T.is_dir():                            # 16-10: carpeta con el TIPO (H29-REF)
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import tanda_nombre as _TN
        T = _TN.dl_dir(tanda)
    return T, T / pieza, T / pieza / "edit"


def cargar(T, P, E):
    job = json.loads((E / "job.json").read_text(encoding="utf-8"))
    tl = json.loads((E / "timeline.json").read_text(encoding="utf-8"))
    words = fix_seq(tl["words"], job)
    # 14-11 = subs.py: los números de varias palabras se funden en UNA en cifra («cinco mil» → «5.000») ANTES de armar
    # los `desde`/`hasta`; si no, un `desde` «más de cinco» no se encuentra entre las palabras de subs.py («más de 5.000»)
    words, _ = _N.fundir_palabras(words)
    words, _ = PT.fundir_ceros(words)   # 18-11 = subs.py: la palabra de duración cero que SÍ se dice va con su vecina
    # 29-09 (FOUNDER ad2): las palabras de un tramo `removed` del job quedan en el timeline con DURACIÓN CERO
    # (colapsadas en el punto del corte); el audio ya no las dice → no son texto. Sólo corridas de ≥ 3 (PT.cortada):
    # una palabra suelta de duración cero es de Whisper y SÍ se dice (ad1 «un»: sin esto se perdía del cartel)
    words = [w for i, w in enumerate(words) if not PT.cortada(words, i)]
    ecfg = json.loads((T / "_edicion.json").read_text(encoding="utf-8")) if (T / "_edicion.json").exists() else {}
    roles = [t.get("seccion") for t in job.get("takes", [])]
    if not all(roles):   # sin `seccion` en el job → etiqueta del bloque del .md, en orden de take
        g = (ecfg.get(P.name, {}) or {}).get("guion") or (ecfg.get("_default", {}) or {}).get("guion")
        n = (ecfg.get(P.name, {}) or {}).get("n") or int(re.sub(r"\D", "", P.name) or 0)
        bl = None
        if g and (EDIC / g).exists():
            sys.path.insert(0, str(EDIC / "scripts" / "guion"))
            from ficha_pieza import bloques
            bl, _, _ = bloques((EDIC / g).read_text(encoding="utf-8"), n)
        roles = [r or (bl[i][0] if bl and i < len(bl) else "?") for i, r in enumerate(roles or [None] * 99)]
    return job, tl, words, roles, ecfg


def fix_seq(words, job):
    """= subs.py: `fix_seq` funde tokens ANTES de todo (los índices del preset son los de subs.py)."""
    fs = {tuple(k.lower().split()): v for k, v in (job.get("fix_seq") or {}).items() if k.split()}
    if not fs: return words
    k_ = lambda t: t.strip().lower().strip('.,¿?¡!:;"“”')
    out, i = [], 0
    while i < len(words):
        hit = None
        for seq, rep in sorted(fs.items(), key=lambda kv: -len(kv[0])):
            L = len(seq)
            if i + L <= len(words) and tuple(k_(w["text"]) for w in words[i:i + L]) == seq \
               and len({w.get("take", 0) for w in words[i:i + L]}) == 1:
                hit = (L, rep); break
        if hit:
            L, rep = hit; a, b = words[i], words[i + L - 1]
            raw = b["text"].strip(); suf = raw[len(raw.rstrip('.,?!:;"”…')):]
            out.append({**a, "text": ("¿" if a["text"].strip().startswith("¿") else "") + rep + suf, "e": b["e"]}); i += L
        else:
            out.append(words[i]); i += 1
    return out


def disp_de(words, job):
    """réplica mínima del `disp` de subs.py (fix por token, números a dígitos, nombres propios)."""
    fix = job.get("fix") or {}
    if isinstance(fix, str):
        try: fix = json.loads(fix)
        except Exception: fix = {}
    proper = set(job.get("proper") or [])
    out = []
    for w in words:
        raw = w["text"].strip(); key = raw.lower().strip('.,¿?¡!:;"“”')
        d = _N.a_cifras(fix.get(key, key), sueltas=True)   # 14-11 = subs.py: la salida del fix también en cifra
        if any(p in proper for p in d.split()): d = " ".join(p.capitalize() if p in proper else p for p in d.split())
        out.append(d)
    return out


def rol_base(r):
    r = (r or "?").upper()
    for k in ("HOOK", "CTA", "OFERTA", "PRUEBA", "PRODUCTO", "SEMILLA", "DOLOR"):
        if r.startswith(k): return k
    return r.split()[0] if r.split() else "?"


# ───────────────────────── frases ─────────────────────────
def fin_de(raw, marcas):
    return raw.strip().rstrip("\"”'").endswith(marcas)


def chunk_dp(idx, words, maxw):
    """parte una lista de índices en trozos ≤ maxw, cortando antes de palabras-bisagra (que, y, de, el…)."""
    n = len(idx)
    if n <= maxw: return [idx]
    INF = 1e9; best = [INF] * (n + 1); prev = [0] * (n + 1); best[0] = 0
    for j in range(1, n + 1):
        for i in range(max(0, j - maxw), j):
            L = j - i
            bis = j == n or (N(words[idx[j]]["text"]) in CORTE_ANTES and N(words[idx[j - 1]]["text"]) not in PEGA)
            c = best[i] + 1 + (0 if L >= 2 else 4) + (0 if bis else 3)
            if c < best[j]: best[j] = c; prev[j] = i
    out, j = [], n
    while j > 0: out.append(idx[prev[j]:j]); j = prev[j]
    return out[::-1]


def frases(words, roles):
    """→ [{"idx": [...], "rol": str, "tipo": "normal"|"enum"|"activos"|"nombre"}] en orden, cubriendo todo."""
    # 1) oraciones (y corte donde cambia el ROL del bloque)
    ors, cur = [], []
    for i, w in enumerate(words):
        if cur and rol_base(roles[w["take"]]) != rol_base(roles[words[cur[-1]]["take"]]):
            ors.append(cur); cur = []
        cur.append(i)
        if fin_de(w["text"], (".", "?", "!")): ors.append(cur); cur = []
    if cur: ors.append(cur)
    out = []
    for k, o in enumerate(ors):
        rol = roles[words[o[0]]["take"]]
        # 2) piezas en la puntuación interna; las largas, por DP
        pz, c = [], []
        for i in o:
            c.append(i)
            if fin_de(words[i]["text"], (",", ";", ":")): pz.append(c); c = []
        if c: pz.append(c)
        # el primer tramo del HOOK va entero a la pila (hasta 14 palabras / 3 renglones)
        if k == 0 and rol_base(rol) == "HOOK" and len(pz[0]) <= 14:
            out.append({"idx": pz[0], "rol": rol, "tipo": "hook"}); pz = pz[1:]
        pz2 = []   # (piezas, es_resto_de_un_corte_DP)
        for p in pz:
            cs = chunk_dp(p, words, 7) if len(p) > MAXW + 1 else [p]
            pz2 += [(c, n > 0) for n, c in enumerate(cs)]
        # «Mentra» abre su propia frase de ≤ 3 palabras
        pz3 = []   # (piezas, tipo|None, elegible_para_enumeración)
        for p, resto in pz2:
            j = next((t for t, i in enumerate(p) if N(words[i]["text"]) == "mentra"), None)
            if j is None: pz3.append((p, None, not resto)); continue
            if p[:j]: pz3.append((p[:j], None, False))
            pz3.append((p[j:j + 3], "nombre", False))
            if p[j + 3:]: pz3.append((p[j + 3:], None, False))
        es_act = lambda p: any(N(words[x]["text"]) in ACTIVOS for x in p)
        rotulo = lambda p: fin_de(words[p[-1]]["text"], (":",))
        # 3) enumeraciones: ≥ 3 ÍTEMS seguidos de ≤ 4 palabras (puede abrir un rótulo «Señal cuatro:»); si hay
        #    activos, la corrida se achica a las piezas CON activo (tipo «activos»: nunca enumeracion_items)
        i = 0
        while i < len(pz3):
            j = i
            while j < len(pz3) and pz3[j][1] is None and pz3[j][2] and len(pz3[j][0]) <= 4 \
                    and (j == i or not rotulo(pz3[j][0])): j += 1
            a, b = i, j
            if any(es_act(p) for p, _, _ in pz3[a:b]):
                while a < b and not es_act(pz3[a][0]): a += 1
                while b > a and not es_act(pz3[b - 1][0]): b -= 1
            items = [p for p, _, _ in pz3[a:b] if not rotulo(p)]
            if (len(items) >= 3 or (b - a >= 2 and es_act(pz3[a][0]))) and a >= i:
                for p, t, _ in pz3[i:a]: out.append({"idx": list(p), "rol": rol, "tipo": "normal", "_or": k})
                idx = [x for p, _, _ in pz3[a:b] for x in p]
                act = es_act(idx)
                out.append({"idx": idx, "rol": rol, "tipo": "activos" if act else "enum",
                            "items": [p for p, _, _ in pz3[a:b]], "_or": k})
                i = b; continue
            p, t, _ = pz3[i]
            if t:
                out.append({"idx": p, "rol": rol, "tipo": t})
            elif out and out[-1]["tipo"] == "normal" and out[-1]["_or"] == k and (
                    len(out[-1]["idx"]) + len(p) <= MAXW or (rotulo(out[-1]["idx"]) and len(p) <= MAXW + 1)):
                out[-1]["idx"] += p   # junta piezas cortas de la MISMA oración
            else:
                out.append({"idx": list(p), "rol": rol, "tipo": "normal"})
            out[-1]["_or"] = k
            i += 1
        for f in out:
            f.setdefault("_or", k)
    # una frase de 1 palabra se pega a la anterior de su oración si entra
    # 29-09 (FOUNDER ad9 «con | mentra son 15»): una palabra suelta justo ANTES de «Mentra» (que abre su frase) se pega
    # a esa frase — sola duraba 0,31 s (lectura mínima 0,5); pasa sobre todo tras un cambio de modo, donde no puede
    # pegarse a la frase anterior
    # 29-09 (FOUNDER R2-LEJO ad2 «Lo que hace que | Mentra baje el»): lo mismo con un pedazo MÁS LARGO que no llega a
    # la lectura mínima de cartel (de su 1ª palabra a «Mentra»: 4 palabras en 0,66 s < 0,8 s) → se pega a la frase de
    # «Mentra» en vez de quedar como cartel ilegible (antes: rojo de lectura y el agente paraba)
    out2 = []
    for f in out:
        if out2 and f["tipo"] == "nombre" and out2[-1]["tipo"] == "normal" and out2[-1].get("_or") == f.get("_or"):
            prev_ = out2[-1]["idx"]
            dura = words[f["idx"][0]]["s"] - words[prev_[0]]["s"]
            if len(prev_) == 1 or (len(prev_) <= 4 and dura < PT.LECT["piso_cartel_s"]):
                f = {**f, "idx": out2.pop()["idx"] + f["idx"]}
        out2.append(f)
    out = out2
    fin = []
    for f in out:
        # 29-09 (FOUNDER ad4 «Por eso acá está | Mentra, | y acá…»): «Mentra» sola que no llega a la lectura mínima
        # (0,8 s hasta la palabra siguiente) se pega a la frase anterior de su oración → «Por eso acá está / MENTRA»
        if fin and f["tipo"] == "nombre" and len(f["idx"]) == 1 and fin[-1]["tipo"] == "normal" \
           and fin[-1].get("_or") == f.get("_or") and len(fin[-1]["idx"]) < MAXW + 2:
            i = f["idx"][0]
            sig = words[i + 1]["s"] if i + 1 < len(words) else words[i]["e"] + 0.35
            # (un cambio de MODO también la apaga: ad6 «MENTRA.» 7,58 s con el split en 8,07 → 0,34 s en pantalla)
            sig = min([sig] + [c - 0.15 for c in CORTES_MODO if c > words[i]["s"]])
            if sig - words[i]["s"] < PT.LECT["piso_cartel_s"]:
                fin[-1]["idx"] += f["idx"]; continue
        if fin and len(f["idx"]) == 1 and f["tipo"] == "normal" and fin[-1]["tipo"] == "normal" \
           and fin[-1]["_or"] == f["_or"] and len(fin[-1]["idx"]) < MAXW + 2:
            fin[-1]["idx"] += f["idx"]; continue
        fin.append(f)
    # 29-09 (FOUNDER R2-LEJO ad4 «Mentra es solo | un gotero y no…»: 0,53 s, «Mentra» dicha en 0,18 s): la frase de
    # «Mentra» que no llega a la lectura mínima de cartel toma palabras del ARRANQUE de la frase siguiente de su oración
    # hasta llegar (tope MAXW; si a la siguiente le quedarían < 2 palabras, se la lleva entera)
    piso = PT.LECT["piso_cartel_s"]
    for a in range(len(fin) - 1):
        f, g = fin[a], fin[a + 1]
        if f["tipo"] != "nombre" or g["tipo"] != "normal" or g.get("_or") != f.get("_or") or not g["idx"]:
            continue
        t0 = words[f["idx"][0]]["s"]
        while g["idx"] and len(f["idx"]) < MAXW and words[g["idx"][0]]["s"] - t0 < piso:
            f["idx"].append(g["idx"].pop(0))
        if 0 < len(g["idx"]) < 2 and len(f["idx"]) + len(g["idx"]) <= MAXW + 1:
            f["idx"] += g["idx"]; g["idx"] = []
    fin = [f for f in fin if f["idx"]]
    # 29-09 (FOUNDER R2-GON ad1 «Así | que si te dijeron…» 41,07 s: «Así» 0,28 s): frase corta (≤ 2 palabras) que ABRE
    # su oración — no tiene hacia atrás con qué pegarse — y no llega a la lectura mínima → se pega a la SIGUIENTE
    out3 = []
    for a, f in enumerate(fin):
        g = fin[a + 1] if a + 1 < len(fin) else None
        abre = not out3 or out3[-1].get("_or") != f.get("_or")
        if g and abre and f["tipo"] == "normal" and g["tipo"] == "normal" and len(f["idx"]) <= 2 \
           and g.get("_or") == f.get("_or") and len(f["idx"]) + len(g["idx"]) <= MAXW + 2 \
           and words[g["idx"][0]]["s"] - words[f["idx"][0]]["s"] < piso:
            g["idx"] = f["idx"] + g["idx"]; continue
        out3.append(f)
    return out3


def cortar_en_modos(fr, words, cortes):
    """29-09 (CLAUDE.md: «el cambio de modo del PIP … y el subtítulo abre cartel nuevo en ESE cuadro»; FOUNDER ad3:
    los 3 ⚠ que quedaban eran carteles que CRUZABAN un cambio full↔split y chocaban con la cabeza del otro modo):
    una frase que cruza un cambio de modo se parte en la primera palabra que arranca después del cambio."""
    if not cortes: return fr
    out = []
    for f in fr:
        idx = f["idx"]
        # 29-09 (FOUNDER R2-GON ad1: cambio de modo 41,07 s, «Así» arranca 41,067 s → «Así» quedaba sola 0,28 s): un
        # corte a < 50 ms del ARRANQUE de una palabra es el arranque de esa palabra, no un cruce (tolerancia simétrica)
        cut = [j for j in range(1, len(idx))
               if any(words[idx[j - 1]]["s"] + 0.05 < c <= words[idx[j]]["s"] + 0.05 for c in cortes)]
        if not cut or f["tipo"] not in ("normal", "hook"):
            out.append(f); continue
        for a, b in zip([0] + cut, cut + [len(idx)]):
            nf = {**f, "idx": idx[a:b]}
            nf.pop("vis", None)   # el resumen era del cartel entero (ad1 «Trabaja» mostraba «riego del oído»)
            out.append(nf)
    return out


def nletras(idx, disp):
    return sum(len(N(disp[i])) for i in idx)


def partir_letras(fr, words, disp):
    """28-09 (Leandro: «máximo 34 letras por preset»): toda frase de > 34 letras (sin espacios) se parte en dos o más
    aplicaciones ≤ 34. Enumeraciones/activos, por ÍTEMS; el resto, en la puntuación, si no antes de una bisagra
    (que, y, de…; nunca después de «no/ya/muy»), lo más parejo posible y sin dejar una palabra suelta."""
    out = []
    for f in fr:
        idx = f["idx"]
        if nletras(idx, disp) <= MAX_LETRAS: out.append(f); continue
        if f.get("items") and len(f["items"]) > 1:
            gr = [[]]
            for it in f["items"]:
                if gr[-1] and nletras([i for g in gr[-1] for i in g] + it, disp) > MAX_LETRAS: gr.append([])
                gr[-1].append(it)
            sub = []
            for g in gr:
                nf = {**f, "idx": [i for it in g for i in it], "items": g}
                if len(g) < 2: nf["tipo"] = "normal"; nf.pop("items")
                sub.append(nf)
            if len(sub) > 1: out += partir_letras(sub, words, disp); continue
            f = sub[0]   # un solo ítem ya pasa 34: se parte por palabras
        n = len(idx); best = None
        for c in range(1, n):
            la, lb = nletras(idx[:c], disp), nletras(idx[c:], disp)
            punt = fin_de(words[idx[c - 1]]["text"], (",", ";", ":"))
            bis = N(words[idx[c]]["text"]) in CORTE_ANTES and N(words[idx[c - 1]]["text"]) not in PEGA
            cost = ((0 if la <= MAX_LETRAS else 100 + la) + (0 if lb <= MAX_LETRAS else 50 + lb)
                    + (0 if punt else 6 if bis else 12) + 0.15 * abs(la - lb) + (8 if min(c, n - c) < 2 else 0))
            if best is None or cost < best[0]: best = (cost, c)
        c = best[1]
        partes = [{**f, "idx": idx[:c]}, {**f, "idx": idx[c:]}]
        for p in partes:
            if p["tipo"] in ("hook", "enum", "activos"): p["tipo"] = "normal"; p.pop("items", None)
        out += partir_letras(partes, words, disp)
    return out


IDEAL_LETRAS = 20      # Leandro 28-09: carteles cortos — ideal ≤ 20 letras (34 = tope duro)
# no se corta DESPUÉS de estas: artículo|sustantivo, preposición|término, clítico|verbo, auxiliar|verbo, conector|resto
NO_CORTAR_TRAS = set("""el la los las un una unos unas lo al del a de en con sin por para desde hasta hacia sobre entre
tras segun ante bajo contra mi tu su sus mis tus nuestro nuestra se le les me te nos que y o e u ni porque pero cuando si
como donde no ya muy tan mas puede pueden suele suelen va van vas hay empieza empiezan empezar esta estan es son fue era
tiene tienen hace hacen deja dejas""".split())
CONECTOR = set("que porque pero y o ni cuando si como donde aunque mientras".split())
ABRE = set("a al de del en con sin por para el la los las un una lo se le".split())   # un cartel puede abrir con estas
# 28-09 (Leandro, 2ª decisión del día: los carteles RESUMEN «lo más fiel al guión posible»): lo que se puede dejar
# afuera de un cartel largo, en este orden — muletillas → conector que abre → artículos → auxiliares/modales.
# Nunca se inventa ni se reordena: el cartel es una SUBSECUENCIA de lo dicho (gate `infiel` + subs_vs_guion modo fiel).
RELLENO_CARTEL = [
    set("bueno digamos tipo eh este mira mira che viste osea o sea realmente literalmente basicamente".split()),
    set("y e pero que porque".split()),       # sólo si ABRE el cartel
    set("el la los las un una unos unas lo".split()),
    set("puede pueden suele suelen".split()),   # sólo modales: «se van», «empieza a», «está teniendo» son el verbo
]


def tope_lectura(ii, words):
    """29-09 (lectura mínima): letras que se llegan a leer en lo que dura el cartel (de su 1ª palabra a la que
    sigue) → el tope del resumen (nunca más que IDEAL_LETRAS)."""
    j = ii[-1]
    fin = words[j + 1]["s"] if j + 1 < len(words) else words[j]["e"] + 0.35
    return min(IDEAL_LETRAS, max(4, int((fin - words[ii[0]]["s"]) * PT.LECT["letras_por_s"])))


def recorte(ii, words, disp, tope=None):
    """palabras VISIBLES de un cartel: todas si entra en el tope (IDEAL_LETRAS y, desde 29-09, lo que se llega a
    LEER en lo que dura el cartel); si no, saca relleno (RELLENO_CARTEL, en orden) hasta entrar — nunca la palabra
    clave ni la única que queda."""
    tope = min(IDEAL_LETRAS, tope_lectura(ii, words)) if tope is None else tope
    vis = list(ii)
    if nletras(vis, disp) <= tope or len(vis) <= 1: return vis
    kw = clave(vis, words)
    for n, grupo in enumerate(RELLENO_CARTEL):
        for i in list(vis):
            if nletras(vis, disp) <= tope or len(vis) <= 1: return vis
            if i == kw or N(words[i]["text"]) not in grupo: continue
            if n == 1 and i != vis[0]: continue      # el conector sólo se saca si abre el cartel
            vis.remove(i)
    # 29-09: se probó sacar también palabras de poco peso para llegar a la lectura mínima → resúmenes rotos («Fondo
    # y RECUPERAN», «MICROCIRCULACIÓN OÍDO»; 240/303 palabras a la vista en R65/ad6). NO: sólo el relleno.
    return vis


def carteles(fr, words, disp):
    """28-09 (Leandro: «PARTIR, NO ACHICAR» — «es mucho texto en un único renglón y obligadamente debes achicar»):
    cada frase se reparte en CARTELES CORTOS SUCESIVOS, cada uno = una unidad de sentido de 1-4 palabras, ideal
    ≤ 20 letras (34 tope duro), que entra en el cuadro de su primera palabra y reemplaza al anterior. El tramo de
    cada cartel cubre TODAS sus palabras dichas; lo que se MUESTRA puede resumir sacando relleno (`recorte`, 2ª
    decisión de Leandro del 28-09: «lo más fiel al guión posible»). DP por frase: se prefiere cortar en coma/punto,
    después antes de un conector o de una preposición/artículo; nunca después de artículo, preposición, clítico,
    auxiliar o conector («puede | ayudarte», «a las | personas» no). Enumeraciones, activos y el nombre del producto
    ya vienen en ítems (cada ítem es su cartel) y no se tocan."""
    # las frases de una MISMA oración (y mismo rol) se vuelven a juntar: `frases` las partió por cantidad de palabras
    # y dejaba cortes como «releer la misma frase porque | el cerebro…»; acá el DP corta por sentido
    jun = []
    for f in fr:
        if jun and f["tipo"] in ("normal", "hook") and jun[-1]["tipo"] in ("normal", "hook") \
           and jun[-1].get("_or") == f.get("_or") and jun[-1]["rol"] == f["rol"] and jun[-1]["idx"][-1] + 1 == f["idx"][0]:
            jun[-1] = {**jun[-1], "idx": jun[-1]["idx"] + f["idx"], "tipo": "normal"}; continue
        jun.append(dict(f))
    out = []
    for f in jun:
        idx = f["idx"]
        if f["tipo"] in ("enum", "activos", "nombre") or len(idx) <= 1:
            out.append(f); continue
        n = len(idx); INF = 1e18
        best = [INF] * (n + 1); prev = [0] * (n + 1); best[0] = 0.0

        def costo_tramo(i, j):
            # 29-09: el rótulo de una enumeración («Señal uno») es un cartel SOLO: ni se parte ni se junta con nada
            tr_ = idx[i:j]
            for a, b in _ENUM["spans"]:
                if (a in tr_) != (b in tr_): return INF
                if a in tr_ and (tr_[0] != a or tr_[-1] != b): return INF
            # 29-09: un cartel nunca cruza un cambio de MODO (full↔split↔PIP): el DP elige otro reparto
            # (una palabra sola nunca: sin eso una columna del DP quedaba toda en INF y juntaba cualquier cosa, ad1)
            # (misma regla que `cortar_en_modos`: el corte cae entre dos palabras si s[q-1] + 0,05 < c ≤ s[q] + 0,05;
            # 29-09 R2-GON ad1: a < 50 ms del arranque de una palabra es el arranque de ESA palabra, no un cruce)
            if any(words[idx[q - 1]]["s"] + 0.05 < c <= words[idx[q]]["s"] + 0.05 for q in range(i + 1, j) for c in CORTES_MODO):
                return INF
            vis = recorte(idx[i:j], words, disp)
            L = nletras(vis, disp); k = len(vis)
            c0 = 2.5 * (j - i - k)                                                 # cada palabra resumida cuesta
            if L > MAX_LETRAS and k > 1: return INF
            c = c0 + 3.0 + (2.5 * (L - IDEAL_LETRAS) if L > IDEAL_LETRAS else 0) + (2 * (k - 4) if k > 4 else 0)
            if k == 1 and L < 7: c += 5                                           # palabra corta suelta
            # cruzar una coma/punto adentro del cartel junta dos ideas («del todo, el cuerpo» se lee «del todo el cuerpo»)
            c += 8 * sum(1 for q in idx[i:j - 1] if fin_de(words[q]["text"], (",", ";", ":", ".", "?", "!")))
            # 29-09 (Leandro: lectura mínima): el cartel dura hasta la palabra que sigue; si no llega a max(0,8 s,
            # letras/17) cuesta mucho → el DP prefiere juntarlo con el vecino (≤ 34 letras)
            fin = words[idx[j - 1] + 1]["s"] if idx[j - 1] + 1 < len(words) else words[idx[j - 1]]["e"] + 0.35
            # el cartel se apaga en el cambio de MODO (corta_en = corte − 0,15): cuenta para la lectura (ad6 «MENTRA.»)
            fin = min([fin] + [c - 0.15 for c in CORTES_MODO if c > words[idx[j - 1]]["s"]])
            # (el cartel APARECE con su primera palabra MOSTRADA: si el resumen saca «y el», arranca más tarde — ad9
            # «Ingrediente especial» 0,82 s cuando el DP creía 1,21)
            falta = max(PT.LECT["piso_cartel_s"], L / PT.LECT["letras_por_s"]) - (fin - words[vis[0]]["s"])
            if falta > 0.03: c += 20 + 300 * falta   # 0,03 s de tolerancia = la del gate (1 cuadro)
            return c

        def costo_corte(j):   # corte entre idx[j-1] e idx[j]
            a, b = N(words[idx[j - 1]]["text"]), N(words[idx[j]]["text"])
            if fin_de(words[idx[j - 1]]["text"], (",", ";", ":", ".", "?", "!")): return 0.0
            if a in NO_CORTAR_TRAS: return 25.0
            if b in CONECTOR: return 1.0
            if b in ABRE: return 3.0
            return 8.0                                                             # entre dos palabras de contenido

        for j in range(1, n + 1):
            for i in range(max(0, j - 8), j):
                c = best[i] + costo_tramo(i, j) + (costo_corte(i) if i > 0 else 0)
                if c < best[j]: best[j] = c; prev[j] = i
        cortes, j = [], n
        while j > 0: cortes.append((prev[j], j)); j = prev[j]
        for i, j in reversed(cortes):
            nf = {**f, "idx": idx[i:j]}
            vis = recorte(idx[i:j], words, disp)
            if vis != idx[i:j]: nf["vis"] = vis
            if len(cortes) > 1 and nf["tipo"] == "hook": nf["tipo"] = "normal"
            out.append(nf)
    return out


# ───────────────────────── palabra clave y renglones ─────────────────────────
def peso(tok):
    n = N(tok)
    if not n: return -1
    if n in PESO: return PESO[n]
    if re.search(r"\d", n): return 9
    if n in STOP: return 0
    v = min(5.0, len(n) / 2.5)
    return v * 0.5 if re.search(r"(r|ndo)(te|me|se|nos|le|les|lo|los|la|las)?$", n) else v  # verbos (y sus clíticos)


def clave(idx, words):
    return max(idx, key=lambda i: (peso(words[i]["text"]), -idx.index(i) * 0.001))


def T(i, disp):
    return PT.limpio(disp[i])


def chico(ii, disp):
    t = " ".join(T(i, disp) for i in ii)
    return t[:1].upper() + t[1:] if t else t


def grande(ii, disp):
    return " ".join(T(i, disp) for i in ii).upper()


def tiene_min(s):
    return any(c.islower() for c in s)


KW_MIN = 3   # 28-09: la GRANDE sólo si el cartel TIENE palabra clave (peso ≥ 3: «atención», «señales», «nervio»…)


def tiene_clave(idx, words):
    return peso(words[clave(idx, words)]["text"]) >= KW_MIN


def pares(idx, words, disp):
    """renglones chico + GRANDE por segmento: la GRANDE = la palabra de más peso (con su cola si son ≤ 3).
    28-09: un cartel sin palabra clave (sólo funcionales/verbos cortos: «a tiempo», «Señal uno») va todo CHICO."""
    if not tiene_clave(idx, words):
        return alternar([("c", idx)], disp)
    out = []
    segs, c = [], []
    for i in idx:
        c.append(i)
        if fin_de(words[i]["text"], (",", ";", ":")): segs.append(c); c = []
    if c: segs.append(c)
    for s in segs:
        if len(s) <= 3 and fin_de(words[s[-1]]["text"], (":",)):   # rótulo «Señal cuatro:» → chico
            out.append(("c", s)); continue
        k = s.index(clave(s, words))
        if len(s) - k > 2:   # 28-09: si hay palabra clave entre las 2 ÚLTIMAS, va ésa → un solo par (chico + GRANDE):
            # con cola, la cola abre otro par y la GRANDE dura lo que tarda en decirse (R65/ad6 «60» 0,07 s)
            fin = [q for q in range(len(s) - 2, len(s)) if peso(words[s[q]]["text"]) >= KW_MIN]
            if fin: k = max(fin, key=lambda q: peso(words[s[q]]["text"]))
        # 29-09 (Leandro: «'Tienen la - MISMA RAÍZ'»): el modificador que va PEGADO a la clave entra en la GRANDE
        if k > 0 and N(words[s[k - 1]]["text"]) in MODIF_CLAVE: k -= 1
        pre = s[:k]
        if len(s) - k <= 2: g, post = s[k:], []
        else:
            g = s[k:k + 1]
            if peso(words[s[k + 1]]["text"]) >= 4 and N(words[s[k + 1]]["text"]) not in STOP: g = s[k:k + 2]
            post = s[k + len(g):]
        if pre: out.append(("c", pre))
        out.append(("g", g))
        if post: out.append(("c", post))
    return alternar(out, disp)


def alternar(rs, disp):
    """[("c"|"g", idx)] → renglones de texto, sin dos GRANDES pegadas (el preset las APILA y el grupo crece:
    se funden si entran en 3 palabras, si no la 2ª pasa a chico) ni un chico sin minúsculas (el preset lo
    tomaría por grande: se funde con la grande vecina)."""
    out = []
    for t, ii in rs:
        if t == "c" and not tiene_min(chico(ii, disp)):
            t = "g"
        if t == "g" and out and out[-1][0] == "g":
            if len(out[-1][1]) + len(ii) <= 3: out[-1] = ("g", out[-1][1] + ii); continue
            t = "c"
        if t == "c" and out and out[-1][0] == "c":
            out[-1] = ("c", out[-1][1] + ii); continue
        out.append((t, ii))
    txt = []
    for n, (t, ii) in enumerate(out):
        if t == "g": txt.append(grande(ii, disp))
        else:
            s = chico(ii, disp)
            txt.append(s if tiene_min(s) else s.lower())
    return txt


def activos(f, words, disp):
    """«Ginkgo, melisa, vitaminas B6…»: de a dos piezas, chico + GRANDE (sin enumerarlos con enumeracion_items)."""
    rs = []
    its = f["items"]
    for n in range(0, len(its), 2):
        par = its[n:n + 2]
        if len(par) == 2: rs += [("c", par[0]), ("g", par[1])]
        elif len(par[0]) >= 2: rs += [("c", par[0][:-1]), ("g", par[0][-1:])]
        else: rs += [("g", par[0])]
    return alternar(rs, disp)


def textos_de(preset, f, words, disp, opc=None):
    idx = f.get("vis") or f["idx"]; opc = opc or {}   # 28-09: lo VISIBLE (el cartel puede resumir relleno)
    if f.get("marca"):   # 29-09: rótulo de enumeración → «Señal» chico + «UNO» GRANDE; «la primera señal» → todo GRANDE
        ii = f["idx"]
        num = [i for i in ii if N(words[i]["text"]) in ENUM_NUM or N(words[i]["text"]).isdigit()]
        if num and num[0] == ii[-1]:   # el ordinal SIEMPRE en dígito («UNO» y «2» mezclados, 29-09)
            w = N(words[ii[-1]]["text"])
            dig = {"uno": "1", "una": "1"}.get(w) or NUM.get(w) or re.sub(r"\D", "", words[ii[-1]]["text"])
            return [chico(ii[:-1], disp), dig]
        return [grande(ii, disp)]
    if f["tipo"] == "activos" and preset in ("keyword_dos_niveles", "atributos", "todos_repiten"):
        return activos(f, words, disp)
    if preset == "hook_pregunta_apilada":
        ch = chunk_dp(idx, words, 5)[:3]
        if len(ch) == 1 and len(idx) > 2: ch = [idx[:-2], idx[-2:]]
        kw = clave(idx, words); gi = next((n for n, c in enumerate(ch) if kw in c), len(ch) - 1)
        if gi < len(ch) - 2: gi = len(ch) - 1
        r = []
        for n, c in enumerate(ch):
            if n == gi: r.append(grande(c, disp))
            else:
                s = chico(c, disp) if n == 0 else " ".join(T(i, disp) for i in c)
                r.append(s if tiene_min(s) else s.lower())
        return r
    if preset in ("keyword_dos_niveles", "atributos", "palabra_fantasma"):
        if preset == "palabra_fantasma":   # la GRANDE fantasma = lo que se deja atrás (pastillas, melatonina…)
            j = next((i for i in idx if N(words[i]["text"]) in {"pastillas", "melatonina", "magnesio"}), None)
            if j is not None:
                a = idx[:idx.index(j) + 1]; b = idx[idx.index(j) + 1:]
                return [chico(a[:-1], disp), grande([j], disp)] + (pares(b, words, disp) if b else [])
        return pares(idx, words, disp)
    if preset == "todos_repiten":
        if opc.get("compacto"):   # 29-09: la base no entra en su espacio → todo CHICO (1-2 renglones, sin GRANDE)
            return alternar([("c", idx)], disp)
        return pares(idx, words, disp)
    if preset == "dos_carteles_escalonados":
        # 28-09: las dos GRANDES = la palabra clave y lo que la sigue (apto_dos_carteles lo exige al final)
        k = idx.index(clave(idx, words)); tail = idx[k:]
        ch = [c for c in PT._chunks(idx[:k], 3, 14,
                                    [{"t": disp[i], "raw": words[i]["text"]} for i in range(len(words))])]
        r = [chico(c, disp) for c in ch]
        r = [s if tiene_min(s) else s.lower() for s in r]
        r1, r2 = tail[:1], tail[1:]
        return r + [grande(r1, disp)] + ([grande(r2, disp)] if r2 else [])
    if preset == "nombre_producto":
        return [grande([i], disp) for i in idx[:1]] + ([grande(idx[1:], disp)] if idx[1:] else [])
    if preset == "enumeracion_items":
        r = []
        for n, p in enumerate(f["items"]):
            # el rótulo va CHICO abajo (como la ref) o, si así no entra bajo el cuello, como un ítem más
            if n == 0 and fin_de(words[p[-1]]["text"], (":",)) and not opc.get("rotulo_item"): r.append(chico(p, disp))
            else: r.append(grande(p, disp))
        rest = [i for i in idx if i > f["items"][-1][-1]]
        if rest: r.append(chico(rest, disp).lower())
        return r
    if preset == "lista_apilada" and f.get("items"):   # un renglón por ítem, con TODAS sus palabras (cobertura)
        r = [grande(p, disp) for p in f["items"]]
        rest = [i for i in idx if i > f["items"][-1][-1]]
        return r + ([grande(rest, disp)] if rest else [])
    if preset == "cifra_cruza_cortes":
        jn = next(i for i in idx if re.search(r"\d", words[i]["text"]))
        pre = idx[:idx.index(jn)]; post = idx[idx.index(jn) + 1:]
        return [grande(pre + [jn], disp)] + ([" ".join(T(i, disp) for i in post).lower()] if post else [])
    return None   # cta_carteles / lista_apilada / coro: los arma el preset (muestran todas las palabras)


def es_cifra(f, words):
    idx = f["idx"]
    jn = next((i for i in idx if re.search(r"\d", words[i]["text"]) and "x" not in words[i]["text"].lower()), None)
    if jn is None: return False
    pre = [N(words[i]["text"]) for i in idx[:idx.index(jn)]]
    return all(p in {"mas", "de", "hasta", "casi", "unos", "unas", "sobre"} for p in pre) and len(idx) - idx.index(jn) <= 4


# ───────────────────────── asignación ─────────────────────────
def ideales(f, k, fr, words, roles, varias_caras):
    """[(preset, por qué)] del MOMENTO del guión, en prioridad."""
    idx = f["idx"]; txt = " ".join(N(words[i]["text"]) for i in idx)
    ns = {N(words[i]["text"]) for i in idx}
    rb = rol_base(f["rol"]); out = []
    if k == 0 and rb == "HOOK":
        out.append(("hook_pregunta_apilada", "hook (pila de 2-3 renglones)"))
    # 29-09: cta_carteles RETIRADO (Leandro: «no tiene nada, son solo subtítulos») → el CTA va con la base GDR 1
    if f["tipo"] == "nombre": out.append(("nombre_producto", "nombre del producto"))
    if es_cifra(f, words): out.append(("cifra_cruza_cortes", "número real"))
    if f["tipo"] == "enum": out.append(("enumeracion_items", "3 ítems"))
    if f["tipo"] in ("enum", "activos"):   # 28-09: la lista a la izquierda es la que le gustó a Leandro
        out.append(("lista_apilada", "ítems / activos en lista (renglón corto)"))
    if RE_CONTRASTE.search(txt): out.append(("palabra_fantasma", "contraste / camino alternativo"))
    if RE_MEJOR.search(txt): out.append(("dos_carteles_escalonados", "«lo mejor…» planteo-remate"))
    if ns & OFERTA: out.append(("atributos", "dato de oferta"))
    if ns & LUGARES: out.append(("lista_apilada", "lugares / alcance"))
    if rb == "PRUEBA":
        pr = [j for j, g in enumerate(fr) if rol_base(g["rol"]) == "PRUEBA" and not es_cifra(g, words)]
        todo = " ".join(N(words[i]["text"]) for g in fr if rol_base(g["rol"]) == "PRUEBA" for i in g["idx"])
        if pr and pr[-1] == k and RE_PRUEBA.search(todo): out.append(("todos_repiten", "remate de la prueba social"))
    # 29-09: coro_acumulado = GDR 3 (Leandro: corta monotonía, cambia la dinámica, énfasis en su oración o la próxima;
    # «NO BUSCAR EL ESPACIO, permiso de superposición») — ya no exige varias caras
    if RE_CORO.search(txt): out.append(("coro_acumulado", "normalizar (GDR 3)"))
    elif RE_ENFASIS.search(txt): out.append(("coro_acumulado", "advertencia / énfasis (GDR 3)"))
    if N(words[clave(idx, words)]["text"]) in MECANISMO: out.append(("keyword_dos_niveles", "mecanismo con palabra clave"))
    return out


def spec_de(preset, f, words, disp, opc=None):
    idx = f["idx"]
    raw = [words[i]["text"] for i in idx]
    sp = {"preset": preset, "desde": " ".join(raw[:3]), "hasta": " ".join(raw[-3:]), "al_cuadro": True, "ancho_max": ANCHO,
          "lectura": True}   # 29-09: lectura mínima (el renglón corto entra antes, dentro de su cartel)
    tx = textos_de(preset, f, words, disp, opc)
    if tx: sp["textos"] = PT.textos_casa([t for t in tx if t.strip()], preset)   # 07-10: renglón de abajo SIEMPRE en MAYÚSCULAS
    if preset == "dos_carteles_escalonados":
        # 28-09: los carteles chicos salen ANTES de que entren las dos grandes → van en el MISMO lugar que la 2ª grande
        # (no debajo): el grupo mide lo que miden las grandes y entra en el pecho en vez de subir hasta la boca
        sp["cfg"] = {"chico_base": PT.CFG["presets"][preset]["r2_base"]}
    # 28-09: sin "acento" → el color de la referencia videomm (acento_default del json: dorado en keyword,
    # nombre_producto, enumeracion_items y dos_carteles; blanco en el resto). "acento" lo pisa a mano por aplicación.
    return std_spec(sp)


def tramo_de(sp, f, words):
    """ubica el tramo con el MISMO resolver de subs.py y confirma que cae en la frase; si el `hasta` aparece
    antes dentro de la frase, se alarga hasta que resuelva exacto."""
    idx = f["idx"]
    for nh in range(min(3, len(idx)), len(idx) + 1):
        sp["hasta"] = " ".join(words[i]["text"] for i in idx[-nh:])
        i0 =PT._buscar(sp["desde"], words, idx[0]); h = PT._buscar(sp["hasta"], words, i0 if i0 is not None else 0)
        if i0 == idx[0] and h is not None and h + len([t for t in sp["hasta"].split() if N(t)]) - 1 == idx[-1]:
            return {"i0": i0, "i1": idx[-1], "spec": sp}
    raise SystemExit(f"!! no pude ubicar la frase «{' '.join(words[i]['text'] for i in idx)}»")


def cabezas(E, forzar=False):
    """cabeza+cuello de cada persona en av_nosubs cada PASO_CAB s (rembg isnet, como capa_vs_persona) → cache."""
    cache = E / "_cabeza_cuello.json"
    av = E / "av_nosubs.mp4"
    if cache.exists() and not forzar and cache.stat().st_mtime >= av.stat().st_mtime:
        d = json.loads(cache.read_text(encoding="utf-8"))
        if "silueta" in d: return d   # 29-09: sin la silueta (caches del 28-09) se re-mide
    import cv2, numpy as np
    from rembg import new_session, remove
    from PIL import Image
    sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    from sub_vs_cabeza_pip import cabeza_cuello, leer_video, dur
    ses = new_session("isnet-general-use")
    d = dur(av); n = int(d / PASO_CAB) + 1
    fr = leer_video(av, 540, 960, 0.0, PASO_CAB, n)
    out = {"_que_es": "cabeza+cuello (x0,y0,x1,y1 px 1080x1920) de cada persona de av_nosubs, cada paso_s; lo usa ugc_dinamico.py",
           "paso_s": PASO_CAB, "cajas": [], "silueta": [],
           "_silueta": f"29-09: persona sí/no en una grilla de {SIL_W}x{SIL_H} celdas de 40 px (fila = string de 0/1) — "
                       "mide cuánto tapa la persona a un preset que va DETRÁS de la cabeza"}
    for i in range(len(fr)):
        alfa = np.array(remove(Image.fromarray(fr[i]), session=ses, only_mask=True))
        g = cv2.resize((alfa > 128).astype(np.float32), (SIL_W, SIL_H), interpolation=cv2.INTER_AREA) > 0.5
        out["silueta"].append(["".join("1" if v else "0" for v in fila) for fila in g])
        nl, lab, st, _ = cv2.connectedComponentsWithStats((alfa > 128).astype(np.uint8))
        cs = []
        for c in range(1, nl):
            if st[c, cv2.CC_STAT_AREA] < 15000: continue
            cc = cabeza_cuello(np.where(lab == c, 255, 0).astype(np.uint8))
            if cc is not None: cs.append([int(v) * 2 for v in cc])
        out["cajas"].append(cs)
    cache.write_text(json.dumps(out), encoding="utf-8")
    print(f"   cabeza+cuello medido en {len(fr)} cuadros (cada {PASO_CAB} s) → {cache.name}")
    return out


def zonas_hablante(E):
    """29-09 (FOUNDER-R1-GON ad1: la base GDR 1 quedaba «sin lugar» y 30/44 carteles caían a `atributos`):
    rembg mide CUALQUIER persona/objeto saliente — el 3D de frascos detrás del PIP, el médico del b-roll, la
    mitad de abajo del split — y todo votaba como si fuera la cabeza del que habla. Sobre una persona de b-roll
    el texto SÍ puede ir (CLAUDE.md, captions: «sobre una persona de B-ROLL de fondo NO importa»).
    → [(t0, t1, zona|None)] donde está el HABLANTE: `edit/_hablante.json` (manda, a mano:
    {"tramos": [{"t0", "t1", "zona": [x0,y0,x1,y1] | null}]} — null = b-roll full sin hablante), si no, se
    deriva de `edit/compose.json` (pips · tramos split/pip con su config). Fuera de los tramos: sin filtro."""
    SPLITS.clear()
    f = E / "_hablante.json"
    cj = E / "compose.json"
    # `_hablante.json` manda sobre compose.json; `split.json` y `_broll_extra.json` se suman igual (ya no hay return
    # temprano: ad5 tiene _hablante.json Y necesita los cutaways nuevos)
    C = json.loads(cj.read_text(encoding="utf-8")) if cj.exists() and not f.exists() else {}
    def de_pips(Cx):
        out = []
        for p in Cx.get("pips") or []:
            cw, ch = p["crop"][2] - p["crop"][0], p["crop"][3] - p["crop"][1]
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
            from pip_estandar import pips_ancho
            an = pips_ancho(p, p["crop"][2], p["crop"][3])   # crop = [x,y,w,h] (marco_pip); sin ancho → estándar
            out.append((p["t0"], p["t1"], [p["x"] - 20, p["y"] - 20, p["x"] + an + 20,
                                           p["y"] + round(an * ch / cw) + 20]))
        return out
    z = de_pips(C)
    if f.exists():
        z += [(t["t0"], t["t1"], t.get("zona")) for t in json.loads(f.read_text(encoding="utf-8"))["tramos"]]
    for t in C.get("tramos") or []:
        cfg = str(t.get("config") or "").split(" ")[0]
        if not cfg: continue
        sub = E.parent / cfg
        if not sub.exists(): continue
        S = json.loads(sub.read_text(encoding="utf-8"))
        if "split" in t.get("modo", ""):
            z.append((t["desde"], t["hasta"], [0, 0, W1080, S.get("costura_y", 840) + S.get("fundido", 130) // 2]))
            SPLITS.append((t["desde"], t["hasta"], S.get("costura_y", 840)))
        elif "pip" in t.get("modo", ""):
            z += [(max(a, t["desde"]), min(b, t["hasta"]), zz) for a, b, zz in de_pips(S) if b > t["desde"] and a < t["hasta"]]
    # 29-09 (FOUNDER ad4/ad6): el split hecho con `split_founder.py` DIRECTO en edit/ (sin «tramos» en compose.json)
    # vive sólo en `edit/split.json` — sin leerlo, la regla del split no se aplicaba
    sj = E / "split.json"
    if sj.exists():
        S = json.loads(sj.read_text(encoding="utf-8"))
        if "split" in S:   # split_founder.py: UNA ventana de pantalla dividida
            a, b = S["split"]
            if not any(abs(x - a) < 0.2 for x, _, _ in SPLITS):
                z = [(x, y, zz) for x, y, zz in z if y <= a or x >= b]   # el split manda en su ventana
                z.append((a, b, [0, 0, W1080, S.get("costura_y", 840) + S.get("fundido", 130) // 2]))
                SPLITS.append((a, b, S.get("costura_y", 840)))
        # 03-10: split_aroll.py escribe OTRO split.json («planos» por tramo, sin «split»): antes cortaba con KeyError.
        # full = b-roll a pantalla completa sin hablante (null) · split = pantalla dividida con su costura
        for p in S.get("planos") or []:
            a, b = p["t0"], p["t1"]
            z = [(x, y, zz) for x, y, zz in z if y <= a or x >= b] + \
                [(x, a, zz) for x, y, zz in z if x < a < y] + [(b, y, zz) for x, y, zz in z if x < b < y]
            if p.get("modo") == "split":
                cy = S.get("costura_y", 1056); z.append((a, b, [0, 0, W1080, cy])); SPLITS.append((a, b, cy))
            elif p.get("modo", "full") == "full":
                z.append((a, b, None))
    # 29-09 (Leandro: «no pasar más de 5 s sin b-roll» · «también b-rolls de fondo a veces»): lo que se agrega en la
    # pasada de b-roll vive en `edit/_broll_extra.json` — cutaway = b-roll a pantalla completa (sin hablante: null),
    # fondo = Gonza recortada sobre b-roll (`zona` = su caja). Manda en su ventana.
    bx = E / "_broll_extra.json"
    if bx.exists():
        for t in json.loads(bx.read_text(encoding="utf-8")).get("tramos") or []:
            a, b = t["t0"], t["t1"]
            z = [(x, y, zz) for x, y, zz in z if y <= a or x >= b] + \
                [(x, a, zz) for x, y, zz in z if x < a < y] + [(b, y, zz) for x, y, zz in z if x < b < y]
            zz = t.get("zona")
            # (29-09) los agentes la escribieron a veces como [x, y, ancho, alto] (ad1/ad2/ad5) → a [x0, y0, x1, y1]
            if zz and (zz[2] <= zz[0] or zz[3] <= zz[1]): zz = [zz[0], zz[1], zz[0] + zz[2], zz[1] + zz[3]]
            z.append((a, b, None if t.get("tipo", "cutaway") == "cutaway" else zz))
    return sorted(z)


W1080 = 1080
# 29-09 (Leandro): «los pantalla dividida debe ser únicamente subtítulo y gdr1 SIEMPRE EN EL MEDIO (BORDE DE PANTALLA
# DIVIDIDA)» → [(t0, t1, costura_y)] de los tramos split (lo llena zonas_hablante desde compose.json)
SPLITS = []
# 03-10 (FOUNDER-R3-GOTAS, demostración muda con conteo): tramos DECLARADOS sin oportunidad GDR 2/3 —
# `"sin_oportunidad": [[t0, t1, "motivo"]]` en la pieza de _edicion.json; la ventana de 8 s que los toca no se exige
# (como el split). Sólo donde lo visible ES el contenido y ningún preset entra; se imprime en cada corrida
SIN_OPORTUNIDAD = []
FIN_PIEZA = [None]   # out_end del timeline (lo llena main): la última frase no dura más allá del video
CORTES_MODO = []   # los instantes de cambio de modo (lo llena solo_hablante; lo usa el DP de `carteles`)
# 02-10 (Remotion): [(t0, t1, "placa_<tipo>")] de las placas de la pieza (lo llena main desde _edicion.json con
# render_ugc.ventanas): cada placa es una OPORTUNIDAD y bajo ella la frase va con la base
PLACAS = []
AMARILLO_A_VECES = [False]   # 03-10: «el estándar es sin el amarillo» → sólo con "amarillo": true en la pieza


def split_en(t0, t1):
    """la costura_y del split donde cae el tramo [t0, t1] (por su punto medio), o None."""
    tm = (t0 + t1) / 2
    return next((c for a, b, c in SPLITS if a <= tm < b), None)


def solo_hablante(cab, zonas):
    """deja en `cajas`/`silueta` sólo lo que cae en la zona del hablante de cada tramo (ver zonas_hablante)."""
    if not cab or not zonas: return cab
    p = cab["paso_s"]; cajas, sil, modo, grupo = [], [], [], []
    for k, cs in enumerate(cab["cajas"]):
        t = k * p
        z = next((zz for a, b, zz in zonas if a <= t < b), "libre")
        # ±0,5 s de un cambio de modo = «borde» (no vota el espacio de ningún modo): el fundido/el cuadro del
        # cambio mezcla las dos posiciones (FOUNDER ad3 22,0 s: cabeza del split a y 200 votando en el full)
        borde = any(abs(t - x) < 0.5 for a, b, _ in zonas for x in (a, b))
        grupo.append(str(z))
        modo.append("borde" if borde else "full" if z == "libre" else "sin" if z is None
                    else "z" + ",".join(str(int(v)) for v in z))
        s = cab["silueta"][k] if k < len(cab["silueta"]) else None
        if z == "libre":
            cajas.append(cs); sil.append(s); continue
        if z is None:
            cajas.append([])
            sil.append(["0" * SIL_W] * SIL_H if s is not None else s); continue
        dentro = lambda x, y: z[0] <= x <= z[2] and z[1] <= y <= z[3]
        # 29-09 (ad1, PIP en la esquina): una mancha del b-roll de fondo pegada al borde de arriba del PIP (centro
        # dentro de la zona, tope 40 px afuera) entraba como «cabeza» y subía la caja; el PIP es un recorte: la
        # cabeza NO puede empezar por encima de su zona → en PIP chico (<700 px) se exige b[1] >= z[1]
        pipchico = (z[3] - z[1]) < 700 or (z[2] - z[0]) < 700   # 07-10: o de ANCHO chico (esquina con crop alto)
        kk = [b for b in cs if dentro((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) and (not pipchico or b[1] >= z[1])]
        # 07-10 (R4-MADRE ad3): el PIP de esquina se FUNDE con la persona del b-roll de fondo (un solo componente que
        # sale de la zona) y el cuadro queda sin cabeza → el subtítulo se medía contra nada. Sin caja dentro de una zona
        # de PIP chico, se usa la caja de la propia zona (su borde de arriba = tope de la cabeza).
        if pipchico and not kk and (z[2] - z[0]) < 700:
            kk = [[z[0] + 40, z[1], z[2] - 40, z[1] + 220]]
        cajas.append(kk)
        if s is not None:
            s = ["".join(c if c == "1" and dentro(gx * 40 + 20, gy * 40 + 20) else "0" for gx, c in enumerate(fila))
                 for gy, fila in enumerate(s)]
        sil.append(s)
    n = sum(1 for a, b, z in zonas)
    print(f"   hablante: {n} tramo(s) con zona (compose.json / _hablante.json) — b-roll de fondo fuera de la medición")
    # sólo cambios de MODO del hablante (PIP/split); el b-roll full (zona null, ad5) es un corte común y no parte
    # carteles (partirlos ahí dejaba carteles de una palabra y rompía `dividir`)
    cortes = sorted({x for a, b, zz in zonas if zz is not None for x in (a, b) if x > 0.1})
    CORTES_MODO[:] = cortes
    return {**cab, "cajas": cajas, "silueta": sil, "modo": modo, "grupo": grupo, "cortes_modo": cortes}


def suavizar(cab, ven=3):
    """⚠ `cabeza_cuello` se pasa de largo cuando la persona GESTICULA: la mano junto a la cara ensancha la
    «cabeza» y los hombros no se encuentran hasta mucho más abajo (R65/ad6: cuello en y≈1040 y cuadros
    sueltos a 1188-1238; una mano sola sale como «persona» en y 1320). Se toma la persona PRINCIPAL (la
    caja más grande) con MEDIANA MÓVIL de ±ven muestras (±1,5 s) y se descartan componentes que arrancan
    por debajo de su cuello (manos/objetos, no cabezas). El crudo queda en `cajas`."""
    import statistics as st
    main = [max(cs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1])) if cs else None for cs in cab["cajas"]]
    # GESTO = el cuello «baja» >100 px sobre la mediana de TODA la pieza (plano fijo: el cuello real no salta
    # 150-200 px en 0,5 s; R65/ad6 48-51 s alterna 1040 ↔ 1190-1226 cuadro a cuadro). Esos cuadros no votan.
    # 29-09 (ad3): la mediana POR MODO (grupo): con split + full, la del video entero la ponía el split (cara subida,
    # cuello ~650) y TODOS los cuadros full (cuello ~1300) salían «gesto»
    grp = cab.get("grupo") or [None] * len(main)
    topes = {}
    for g in set(grp):
        ys = sorted(b[3] for b, gg in zip(main, grp) if b and gg == g)
        topes[g] = ys[len(ys) // 2] + 100 if ys else 1e9
    cab["gesto"] = [bool(b and b[3] > topes[g]) for b, g in zip(main, grp)]
    tope = max(topes.values()) if topes else 1e9
    cab["tope_gesto"] = tope
    out = []
    # 29-09: la ventana no cruza un cambio de MODO (compuesto): mezclaba la cabeza del split con la del full
    gr = cab.get("grupo") or [None] * len(main)
    mismo = lambda j, k: gr[j] == gr[k]
    for k, cs in enumerate(cab["cajas"]):
        if not cs: out.append([]); continue
        tk = topes.get(gr[k], tope)   # el tope de gesto de SU modo
        vec = [main[j] for j in range(max(0, k - ven), min(len(main), k + ven + 1)) if main[j] and main[j][3] <= tk and mismo(j, k)] or \
              [main[j] for j in range(max(0, k - 3 * ven), min(len(main), k + 3 * ven + 1)) if main[j] and main[j][3] <= tk and mismo(j, k)] or [main[k]]
        # la ENVOLVENTE de la ventana sin los saltos de >60 px contra la mediana (el gesto): la mediana sola
        # quedaba ~50 px corta del cuello real en los cuadros de movimiento (capa_vs_persona lo marcó, 28-09)
        m = []
        for i in range(4):
            med = st.median(b[i] for b in vec)
            ok = [b[i] for b in vec if abs(b[i] - med) <= 60] or [b[i] for b in vec]
            m.append(round(min(ok) if i < 2 else max(ok)))
        otros = [b for b in cs if b is not main[k] and b[1] < m[3]]
        out.append([m] + otros)
    return {**cab, "cajas": out}


def y1_desc(e):
    x0, y0, x1, y1 = e["caja1080"]
    return y1 + (0.3 * (y1 - y0) if re.search(r"[gjpqy,]", e["texto"]) else 0)   # descendentes


def caja_render(e):
    """la caja que de verdad PINTA el renglón: `caja1080` es mayúscula→base; el render suma la tilde de la
    mayúscula (Ó Í É ≈ 22 % del alto) arriba, los descendentes abajo y el halo (bord 3 + blur 6 ≈ 8 px) alrededor.
    Medido 28-09 contra capa_vs_persona: la caja de mayúscula quedaba ~15-20 px corta arriba."""
    x0, y0, x1, y1 = e["caja1080"]
    return (x0 - 8, y0 - 0.22 * (y1 - y0) - 8, x1 + 8, y1_desc(e) + 8)


def rasgos(E, forzar=False):
    """28-09: OJOS · BOCA · CARA (óvalo) del que habla en av_nosubs cada PASO_CAB s (mediapipe FaceLandmarker, el
    modelo de scripts/banco/face_landmarker.task) → cache edit/_rasgos_cara.json. Cajas en px 1080x1920."""
    cache = E / "_rasgos_cara.json"
    av = E / "av_nosubs.mp4"
    if cache.exists() and not forzar and cache.stat().st_mtime >= av.stat().st_mtime:
        return json.loads(cache.read_text(encoding="utf-8"))
    import numpy as np
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    from sub_vs_cabeza_pip import leer_video, dur
    op = vision.FaceLandmarkerOptions(
        base_options=mpt.BaseOptions(model_asset_path=str(EDIC / "scripts" / "banco" / "face_landmarker.task")),
        running_mode=vision.RunningMode.IMAGE, num_faces=2, min_face_detection_confidence=0.5)
    det = vision.FaceLandmarker.create_from_options(op)
    OJOS = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246,
            362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]
    BOCA = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
    d = dur(av); n = int(d / PASO_CAB) + 1
    fr = leer_video(av, 540, 960, 0.0, PASO_CAB, n)
    caja = lambda lm, ii: [round(min(lm[i].x for i in ii) * 1080), round(min(lm[i].y for i in ii) * 1920),
                           round(max(lm[i].x for i in ii) * 1080), round(max(lm[i].y for i in ii) * 1920)]
    out = {"_que_es": "ojos/boca/cara (x0,y0,x1,y1 px 1080x1920) de la cara MÁS GRANDE de av_nosubs cada paso_s "
                      "(mediapipe); lo usa ugc_dinamico.ubicar", "paso_s": PASO_CAB, "rasgos": []}
    for i in range(len(fr)):
        r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(fr[i])))
        if not r.face_landmarks: out["rasgos"].append(None); continue
        lm = max(r.face_landmarks, key=lambda L: (max(p.x for p in L) - min(p.x for p in L)) * (max(p.y for p in L) - min(p.y for p in L)))
        out["rasgos"].append({"ojos": caja(lm, OJOS), "boca": caja(lm, BOCA), "cara": caja(lm, range(len(lm)))})
    cache.write_text(json.dumps(out), encoding="utf-8")
    print(f"   ojos/boca/cara medidos en {len(fr)} cuadros → {cache.name} "
          f"({sum(1 for x in out['rasgos'] if x)} con cara)")
    return out


def _rasgo(ras, k, ven=3):
    """rasgos del cuadro k; si mediapipe no vio cara ahí, el más cercano a ±ven muestras."""
    if not ras: return None
    R = ras["rasgos"]; G = ras.get("grupo")
    for dk in range(ven + 1):
        for kk in (k - dk, k + dk):
            # 29-09: nunca la cara de OTRO modo (ad4 7,0 s en PIP tomaba la cara subida del split de 8,5 s)
            if G and k < len(G) and kk < len(G) and G[kk] != G[k]: continue
            if 0 <= kk < len(R) and R[kk]: return R[kk]
    return None


def _inter(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def _union(bs):
    bs = [b for b in bs if b]
    return [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)] if bs else None


def _area(b):
    return max(1, (b[2] - b[0]) * (b[3] - b[1]))


def zonas(cab, ras, t0, t1):
    """cabeza+cuello, ojos, boca y cara del que habla durante [t0, t1] (UNIÓN de los cuadros medidos)."""
    z = {"hb": None, "ojos": None, "boca": None, "cara": None}
    if not cab: return z
    p = cab["paso_s"]; ks = range(int(t0 / p), int(t1 / p) + 1)
    z["hb"] = _union([cab["cajas"][k][0] for k in ks if k < len(cab["cajas"]) and cab["cajas"][k]])
    rr = [_rasgo(ras, k) for k in ks]
    for c in ("ojos", "boca", "cara"):
        z[c] = _union([r[c] for r in rr if r])
    return z


def evaluar(cajas, z):
    """→ (válido, costo, info) de un conjunto de cajas (px 1080) contra las zonas del avatar."""
    oj = bool(z["ojos"]) and any(_inter(c, z["ojos"]) for c in cajas)
    bo = bool(z["boca"]) and any(_inter(c, z["boca"]) for c in cajas)
    hbm = [z["hb"][0] - MARGEN_CAB, z["hb"][1] - MARGEN_CAB, z["hb"][2] + MARGEN_CAB, z["hb"][3] + MARGEN_CAB] if z["hb"] else None
    libre = not hbm or not any(_inter(c, hbm) for c in cajas)
    fc = min(1.0, sum(_inter(c, z["cara"]) for c in cajas) / _area(z["cara"])) if z["cara"] else 0.0
    fh = min(1.0, sum(_inter(c, z["hb"]) for c in cajas) / _area(z["hb"])) if z["hb"] else 0.0
    costo = (0 if libre else 20 + 40 * fc + 10 * fh) + PESO_OJOS_BOCA * (oj + bo)
    g = _union(cajas)
    if libre: zona = "pecho" if z["hb"] and g[1] >= z["hb"][3] else "libre"
    elif fc > 0: zona = "sobre cara" + (" (ojos)" if oj else " (boca)" if bo else " (frente/mentón)")
    else: zona = "pelo/cuello"
    return not (oj and bo), costo, {"zona": zona, "cara_pct": round(100 * fc), "ojos": oj, "boca": bo}


def _hb_ks(cab, t0, t1):
    p = cab["paso_s"]
    ks = [k for k in range(int(t0 / p), int(t1 / p) + 1) if k < len(cab["cajas"]) and cab["cajas"][k]]
    # 29-09 (FOUNDER ad6 26,93 s): la muestra de ANTES del arranque (floor) puede ser del modo anterior (split, cara
    # subida) y marcaba choque en un cartel que ya está en full → sólo votan las muestras del modo del cartel
    gr = cab.get("grupo")
    if gr:
        km = min(int((t0 + t1) / 2 / p), len(gr) - 1)
        ks = [k for k in ks if k < len(gr) and gr[k] == gr[km]] or ks
    return ks


def choca_cabeza(cajas, cab, t0, t1, margen=MARGEN_CAB):
    """¿alguna caja toca la cabeza+cuello de alguna persona en algún cuadro medido de [t0, t1]?"""
    if not cab: return False
    for k in _hb_ks(cab, t0, t1):
        for hb in cab["cajas"][k]:
            hm = [hb[0] - margen, hb[1] - margen, hb[2] + margen, hb[3] + margen]
            if any(_inter(c, hm) for c in cajas): return True
    return False


def tapado(cajas, cab, t0, t1):
    """fracción de las cajas del texto que cae sobre la persona (silueta), en el PEOR cuadro medido de [t0, t1]."""
    if not cab or not cab.get("silueta"): return 0.0
    p = cab["paso_s"]; peor = 0.0
    tot = sum(_area(c) for c in cajas)
    for k in range(int(t0 / p), int(t1 / p) + 1):
        if k >= len(cab["silueta"]): break
        s = cab["silueta"][k]; cub = 0
        for c in cajas:
            for gy in range(max(0, int(c[1] // 40)), min(SIL_H, int(c[3] // 40) + 1)):
                fila = s[gy]
                for gx in range(max(0, int(c[0] // 40)), min(SIL_W, int(c[2] // 40) + 1)):
                    if fila[gx] == "1":
                        cub += _inter(c, (gx * 40, gy * 40, gx * 40 + 40, gy * 40 + 40))
        peor = max(peor, cub / max(1, tot))
    return peor


def espacio_por_modo(cab):
    """29-09 (FOUNDER ad2/ad3: split + full en la misma pieza → «abajo · y 1160 · ⚠ no entra» y la base caía a
    GDR 2 que rompía el tope de 8 s): en un COMPUESTO la cabeza cambia de lugar con el MODO (full · split con la
    cara subida · PIP chico). Un solo espacio para todos no entra en ninguno. Criterio (coordinador, derivado de
    «no queremos que la persona vea a mil lugares distintos»): la base va SIEMPRE en el mismo espacio DENTRO DE CADA
    MODO — el ojo sólo se reubica donde el cuadro ya cambió de todos modos. Pieza sin modos → igual que antes.
    → el espacio del modo principal (full) + "por_modo" {modo: espacio}."""
    base = espacio_gdr1(cab, "full" if "full" in (cab or {}).get("modo", []) else None)
    if not base or not cab.get("modo"): return base
    base = dict(base); base["por_modo"] = {}
    for m in set(cab["modo"]):
        if m in ("full", "sin", "borde"): continue
        e = espacio_gdr1(cab, m)
        if e: base["por_modo"][m] = e
    return base


def gdr1_en(gdr1, cab, t0, t1):
    """el espacio de la base para el tramo [t0, t1]: el del modo del cuadro del medio."""
    if not gdr1 or not gdr1.get("por_modo") or not cab: return gdr1
    k = int((t0 + t1) / 2 / cab["paso_s"])
    m = cab["modo"][k] if k < len(cab["modo"]) else "full"
    return gdr1["por_modo"].get(m, gdr1)


def espacio_gdr1(cab, modo=None):
    """29-09 (Leandro: «los gdr1 SIEMPRE EN EL MISMO ESPACIO … no queremos que la persona vea a mil lugares distintos»):
    el espacio FIJO de la base de toda la pieza. ABAJO del cuello (el pecho, donde estaba «Prestarles ATENCIÓN») si
    entra el bloque (ALTO_GDR1) antes del borde del safe zone; si no, ARRIBA de la cabeza; si no entra en ninguno,
    el que tenga más lugar (el gate marca los tramos que choquen). Cuello = percentil 90 de la pieza (el gesto
    suelto no mueve la base); cabeza = percentil 10.
    → {"banda": "abajo"|"arriba", "y": px} — abajo: y = borde SUPERIOR del bloque; arriba: y = borde INFERIOR."""
    if not cab: return None
    ges = cab.get("gesto") or []
    md = cab.get("modo") or []
    hb = [cs[0] for k, cs in enumerate(cab["cajas"]) if cs and not (k < len(ges) and ges[k])
          and (modo is None or (k < len(md) and md[k] == modo))]
    if not hb: return None
    # el cuello MÁS BAJO y la cabeza MÁS ALTA de la pieza (sin los cuadros de gesto): con el percentil 90 el tramo
    # donde el avatar se acerca quedaba sin base (R65/ad6 43-57: 15 carteles GDR 2 seguidos, 29-09)
    ab = max(b[3] for b in hb) + MARGEN_CAB
    ar = min(b[1] for b in hb) - MARGEN_CAB
    lug_ab = SAFE[3] - ab; lug_ar = ar - SAFE[1]
    if lug_ab >= ALTO_GDR1: return {"banda": "abajo", "y": ab, "lugar": lug_ab}
    if lug_ar >= ALTO_GDR1: return {"banda": "arriba", "y": ar, "lugar": lug_ar}
    # 29-09 (FOUNDER ad5, primer plano: arriba 208 px): el borde se queda PEGADO a la cabeza/cuello — antes se corría
    # hasta que entrara el bloque de 300 px y quedaba ENCIMA de la cabeza (todo caía a GDR 2 «sin lugar»); así la
    # base compacta (todo chico, ~110 px) entra en su espacio y el bloque alto se parte o va compacto
    if lug_ab >= lug_ar: return {"banda": "abajo", "y": ab, "lugar": lug_ab, "no_entra": True}
    return {"banda": "arriba", "y": ar, "lugar": lug_ar, "no_entra": True}


def ubicar(meta, cab, ras, preset=None, gdr1=None):
    """29-09 (Leandro): la altura (dy, px) del tramo según el CATÁLOGO del preset —
      · ubicación «fijo» (lista_apilada) o «superpuesto» (coro_acumulado): la posición de la referencia, dy 0
        («nunca en el espacio ya que lo rompe» / «NO BUSCAR EL ESPACIO, permiso de superposición»).
      · GDR 1 (base): SIEMPRE el espacio fijo de la pieza (`espacio_gdr1`): abajo → el borde de arriba del bloque en y;
        arriba → el de abajo. Si ese tramo choca con cabeza/cuello no vale (el planificador pasa a otro preset).
      · resto («busca EL ESPACIO»): una altura donde NO toque cabeza ni cuello (arriba de la cabeza o abajo del
        cuello), lo más cerca del espacio de la base. Con permiso «centro»: primero el CENTRO absoluto del cuadro,
        detrás de la persona si la toca. Con permiso «detras_cabeza»: si no hay espacio, DETRÁS de la persona (spec
        "detras": true), donde menos la tape. Detrás vale sólo si la persona tapa ≤ 30 % del texto.
    → (dy, info{zona, detras, tapado, valido}). El tamaño NUNCA cambia (Leandro 28-09)."""
    if not meta: return 0.0, {"zona": "—", "cara_pct": 0, "ojos": False, "boca": False, "valido": True, "detras": False}
    if preset is not None:
        cat = PT.catalogo(preset)
        cj = [caja_render(e) for e in meta]; g = _union(cj)
        t0, t1 = min(e["t0"] for e in meta), max(e["t1"] for e in meta)
        mv = lambda dy: [(c[0], c[1] + dy, c[2], c[3] + dy) for c in cj]
        base = {"cara_pct": 0, "ojos": False, "boca": False, "detras": False, "tapado": 0.0}
        if cat["ubicacion"] in ("fijo", "superpuesto"):
            return 0.0, {**base, "zona": cat["ubicacion"], "valido": True}
        if not cab:
            return 0.0, {**base, "zona": "sin medir", "valido": True}
        lo, hi = SAFE[1] - g[1], SAFE[3] - g[3]
        if lo > hi: hi = lo
        cs = split_en(t0, t1)
        if cs is not None:   # 29-09 (Leandro): en split, la base SIEMPRE centrada en la costura; nada más
            if cat["gdr"] != 1:
                return 0.0, {**base, "zona": "split: sólo base y subtítulo", "valido": False}
            dy = min(max(cs - (g[1] + g[3]) / 2, lo), hi)
            return float(dy), {**base, "zona": "costura del split (fijo GDR 1)", "valido": True}
        gdr1 = gdr1_en(gdr1, cab, t0, t1)
        if cat["gdr"] == 1 and gdr1:
            dy0 = gdr1["y"] - (g[1] if gdr1["banda"] == "abajo" else g[3])
            dy = min(max(dy0, lo), hi)
            # un bloque que no entra en el espacio fijo NO se corre (dejaría de ser «el mismo espacio»): se parte
            ok = abs(dy - dy0) <= TOL_BANDA and not choca_cabeza(mv(dy), cab, t0, t1)
            return float(dy), {**base, "zona": f"espacio {gdr1['banda']} (fijo GDR 1)", "valido": ok}
        pref = 0.0
        if gdr1: pref = gdr1["y"] - (g[1] if gdr1["banda"] == "abajo" else g[3])
        pasos = sorted(set(list(range(int(lo), int(hi) + 1, 4)) + [int(hi)]))
        detras_ok = "detras_cabeza" in cat["permisos"] or "centro" in cat["permisos"]
        tope = FREC["tapado_max_detras"]
        if "centro" in cat["permisos"]:
            dy = min(max(960 - (g[1] + g[3]) / 2, lo), hi)
            if not choca_cabeza(mv(dy), cab, t0, t1, 0):
                return float(dy), {**base, "zona": "centro", "valido": True}
            tp = tapado(mv(dy), cab, t0, t1)
            if tp <= tope:
                return float(dy), {**base, "zona": "centro detrás", "detras": True, "tapado": round(tp, 2), "valido": True}
        libres = [dy for dy in pasos if not choca_cabeza(mv(dy), cab, t0, t1)]
        if libres:
            dy = min(libres, key=lambda d: abs(d - pref)); zona = "espacio"
            y_med = (g[1] + g[3]) / 2 + dy
            hbs = [cab["cajas"][k][0] for k in _hb_ks(cab, t0, t1)]
            if hbs: zona = "espacio abajo" if y_med > max(b[3] for b in hbs) else "espacio arriba"
            return float(dy), {**base, "zona": zona, "valido": True}
        if detras_ok:
            best = min(pasos, key=lambda d: (tapado(mv(d), cab, t0, t1), abs(d - pref)))
            tp = tapado(mv(best), cab, t0, t1)
            return float(best), {**base, "zona": "detrás de la cabeza", "detras": True, "tapado": round(tp, 2),
                                 "valido": tp <= tope}
        return float(min(max(pref, lo), hi)), {**base, "zona": "sin espacio", "valido": False}
    raise ValueError("ubicar: falta el preset (la ubicación sale de su catálogo)")


def problemas(meta, cab, fps, words=None, ras=None, sp=None):
    """29-09: + si el preset «busca EL ESPACIO» y no va detrás, tocar cabeza o cuello es ROJO; detrás, que la persona
    tape > 30 % del texto es ROJO. Lo demás, como el 28-09 (abajo)."""
    out = _problemas28(meta, cab, fps, words, None if (sp and sp.get("detras")) else ras)   # detrás no tapa ojos/boca
    # 29-09 (Leandro, sobre todos_repiten «Todas esas señales tienen / LA MISMA RAÍZ»: «demasiados renglones
    # comprimidos») → en DOS NIVELES a lo sumo 2 renglones a la vez (chico + GRANDE); el hook, 3. Si no, se parte.
    if sp and meta and PT.catalogo(sp["preset"])["familia"] == "dos_niveles":
        # todo CHICO (sin GRANDE): 3 renglones de 60 px ocupan lo que chico + GRANDE → tope 3 (decisión 29-09)
        tope = 3 if sp["preset"] == "hook_pregunta_apilada" or all(e["rol"] == "chico" for e in meta) else 2
        ts = sorted({e["t0"] for e in meta} | {e["t1"] - 1e-3 for e in meta})
        n = max(sum(1 for e in meta if e["t0"] <= t < e["t1"]) for t in ts)
        tope = max(tope, int(sp.get("renglones_max") or 0))   # 07-10 noche: curado a mano («2X1 / DÍA DE LA MADRE» wrappea a 3 renglones al estándar, Leandro lo pidió así)
        if n > tope: out.append(f"demasiados renglones a la vez ({n} > {tope}): partir el cartel")
    if sp and meta and cab:
        cat = PT.catalogo(sp["preset"])
        cj = [caja_render(e) for e in meta]; t0, t1 = min(e["t0"] for e in meta), max(e["t1"] for e in meta)
        if sp.get("detras"):
            tp = tapado(cj, cab, t0, t1)
            if tp > FREC["tapado_max_detras"]: out.append(f"detrás de la cabeza: la persona tapa {tp:.0%} del texto (tope {FREC['tapado_max_detras']:.0%})")
        # split: la costura es el lugar que pidió Leandro (29-09); ahí `cabeza_cuello` llega a los hombros de la
        # cara subida. Ojos y boca los sigue midiendo _problemas28 (ad2: 12 rojos del verificador por esto)
        elif cat["ubicacion"] == "espacio" and split_en(t0, t1) is None and choca_cabeza(cj, cab, t0, t1, 0):
            out.append("toca cabeza/cuello (tiene que ir en EL ESPACIO: arriba de la cabeza o abajo del cuello)")
    return out


def mv_sub(metas, gdr1=None):
    """29-09 (Leandro: «que el subtítulo esté en la misma altura que el primer renglón de los presets gdr 1»):
    MarginV del subtítulo tal que su LÍNEA DE BASE caiga en la del renglón CHICO de la base (mediana de los GDR 1 del
    plan). subs.py ancla el sub con \\an2\\pos(540, 1920−mv) = línea de base + descenso (Montserrat SemiBold fs 134)."""
    bs = sorted(e["caja1080"][3] for m in metas for e in m if e["rol"] == "chico")
    if not bs: return None
    base = bs[len(bs) // 2]
    _, _, _, wa, wd, _ = PT.FUENTES["montserrat"]
    return int(round(1920 - (base + 134 * wd / (wa + wd))))


def _problemas28(meta, cab, fps, words=None, ras=None):
    """[texto] de lo que falla en UN tramo — gate de ugc-dinámico desde 28-09: safe zone · tapar OJOS Y BOCA a la
    vez (en un mismo cuadro) · letras > 34 · alto de letra bajo el estándar (salvo palabra sola más ancha que el
    cuadro: sólo aviso) · sincro. Tapar la cara (frente, mejillas, mentón) ya NO es rojo por sí solo."""
    out = []
    nl = sum(PT.letras(e["texto"]) for e in meta)
    if nl > MAX_LETRAS: out.append(f"{nl} letras > {MAX_LETRAS}")
    for e in meta:
        x0, y0, x1, y1d = (round(v) for v in caja_render(e))
        if x0 < SAFE[0] or y0 < SAFE[1] or x1 > SAFE[2] or y1d > SAFE[3]:
            out.append(f"safe zone «{e['texto']}» caja {x0},{y0},{x1},{y1d}")
        if e.get("achicado") and len(e["texto"].split()) > 1:
            out.append(f"«{e['texto']}» {e['cap_px']:.0f} px < estándar {e['estandar_px']:.0f} px")
        # 29-09 (Leandro: «cada elemento debe mantenerse el suficiente tiempo mínimo para que el espectador lo pueda
        # leer»): cada renglón ≥ su lectura mínima (max(0,5 s, letras/17)); antes el piso era 0,15 s
        lec = e.get("lectura_s", PT.lectura(e["texto"]))
        # 29-09 (Leandro: «si son conjuntos consecutivos no atrasar»): el siguiente conjunto NUNCA se atrasa; si lo
        # que falta es ≤ voz_rapida_s (la voz va más rápido que la lectura y no hay otra salida) = AVISO, no rojo
        falta = lec - (e["t1"] - e["t0"])
        if falta > 0.02:
            out.append(("aviso: " if falta <= PT.LECT["voz_rapida_s"] else "")
                       + f"«{e['texto']}» dura {e['t1'] - e['t0']:.2f} s en pantalla (lectura mínima {lec:.2f} s)")
    if meta:
        tot = sum(PT.letras(e["texto"]) for e in meta)
        dur = max(e["t1"] for e in meta) - min(e["t0"] for e in meta)
        need = max(PT.LECT["piso_cartel_s"], tot / PT.LECT["letras_por_s"])
        # 03-10 (FOUNDER-R3-GOTAS «escribime por WhatsApp.» 0,88/1,00 s): el ÚLTIMO cartel llega hasta el fin del video
        # y no tiene otra salida (no hay después al que estirarse ni cartel que atrasar; la coma no se cruza) → hasta
        # 0,25 s de falta es AVISO; más, sigue rojo
        fin_video = FIN_PIEZA[0] is not None and max(e["t1"] for e in meta) >= FIN_PIEZA[0] - 0.05
        if dur < need - 0.02:
            out.append(("aviso: " if need - dur <= (0.25 if fin_video else PT.LECT["voz_rapida_s"]) else "")
                       + f"el cartel dura {dur:.2f} s (lectura mínima {need:.2f} s para {tot} letras)")
    if cab and ras:
        p = cab["paso_s"]
        for k in range(int(min(e["t0"] for e in meta) / p), int(max(e["t1"] for e in meta) / p) + 1):
            r = _rasgo(ras, k)
            if not r: continue
            vis = [caja_render(e) for e in meta if e["t0"] <= k * p < e["t1"]]
            if any(_inter(c, r["ojos"]) for c in vis) and any(_inter(c, r["boca"]) for c in vis):
                out.append(f"tapa OJOS Y BOCA @ {k * p:.1f}s"); break
    for e in meta:
        tol = 1.0 / fps + 0.006
        if e["rol"] == "fantasma":
            if e["luego"] and abs(e["luego"][0][0] - e["ancla"]) > tol + 0.02:
                out.append(f"sincro fantasma «{e['texto']}» pasa a blanco {e['luego'][0][0] - e['ancla']:+.3f}s")
        elif e.get("adelanto_lectura", 0) > 0:
            continue   # 29-09: entró antes a propósito (lectura mínima) — no es desincronía
        elif e["ancla"] is not None and abs(e["t0"] - e["ancla"]) > tol:
            out.append(f"sincro «{e['texto']}» entra {e['t0'] - e['ancla']:+.3f}s de su palabra")
    return out


def _nn(t):
    """29-09: número en palabra = número en dígito («uno» = «1»: el rótulo de enumeración va en dígito)."""
    n = N(t)
    return {"uno": "1", "una": "1"}.get(n) or NUM.get(n) or n


def infiel(tr, meta, disp):
    """28-09 (Leandro: los carteles resumen «lo más fiel al guión posible»): palabras MOSTRADAS que no son una
    subsecuencia de lo dicho en el tramo (inventadas, parafraseadas o fuera de orden). Vacío = fiel."""
    dich = [_nn(disp[i]) for i in range(tr["i0"], tr["i1"] + 1) if N(disp[i])]
    vist = [_nn(t) for e in meta for t in e["texto"].split() if N(t)]
    malas, j = [], 0
    for v in vist:
        try: j = dich.index(v, j) + 1
        except ValueError: malas.append(v)
    return malas


def apto(p, f, words):
    """condiciones de forma de un preset para ESTE cartel (28-09)."""
    idx = f.get("vis") or f["idx"]
    if p == "enumeracion_items": return bool(f.get("items"))   # 29-09: sólo con ítems (ahora también es último recurso)
    if p == "dos_carteles_escalonados":   # necesita palabra clave y que esté entre las 2 últimas
        return len(idx) >= 2 and tiene_clave(idx, words) and idx.index(clave(idx, words)) >= len(idx) - 2
    return True


def cobertura_vista(tr, meta, words, disp):
    """palabras del tramo que NO aparecen en ningún renglón (en orden)."""
    dich = [_nn(disp[i]) for i in range(tr["i0"], tr["i1"] + 1) if N(disp[i])]
    vist = [_nn(t) for e in meta for t in e["texto"].split() if N(t)]
    falt, j = [], 0
    for d in dich:
        if j < len(vist) and vist[j] == d: j += 1
        elif d in vist[j:]: j = vist.index(d, j) + 1
        else: falt.append(d)
    return falt


def leible(f, words, disp):
    """29-09: ¿el cartel dura (de su 1ª palabra a la palabra que sigue) su lectura mínima?"""
    idx = f["idx"]; j = idx[-1]
    fin = words[j + 1]["s"] if j + 1 < len(words) else words[j]["e"] + 0.35
    L = nletras(f.get("vis") or idx, disp)
    # tolerancia = la del AVISO de voz rápida (≤ 0,1 s): partir un cartel de 3 renglones vale más que ese déficit
    return fin - words[idx[0]]["s"] >= max(PT.LECT["piso_cartel_s"], L / PT.LECT["letras_por_s"]) - PT.LECT["voz_rapida_s"]


def marcas_enum(words):
    """29-09: rótulos de ítem de una ENUMERACIÓN → [(i0, i1)]: «señal uno», «razón 2», «la primera señal»,
    «primer paso». Cuenta sólo si el MISMO sustantivo aparece como rótulo ≥ 2 veces (una enumeración de verdad)."""
    n = [N(w["text"]) for w in words]
    cand = []
    for i in range(len(n) - 1):
        a, b = n[i], n[i + 1]
        if a in ENUM_NOMBRES and (b in ENUM_NUM or b.isdigit()):
            cand.append((a.rstrip("s") if a == "senales" else a, i, i + 1))
        elif a in ENUM_ORD and b in ENUM_NOMBRES:
            i0 = i - 1 if i > 0 and n[i - 1] in {"la", "el", "lo"} else i
            cand.append((b, i0, i + 1))
    from collections import Counter
    c = Counter(k for k, _, _ in cand)
    # 29-09 (FOUNDER ad8): un rótulo DENTRO de un split no es enumeración (el split sólo lleva la base GDR 1): «Razón
    # uno:» quedaba como cartel solo de 0,6 s (⚠ lectura mínima) → se trata como frase normal y se junta con la siguiente
    return [(i0, i1) for k, i0, i1 in cand if c[k] >= 2 and split_en(words[i0]["s"], words[i1]["e"]) is None]


def dividir(f, words, disp):
    """29-09: parte un cartel en dos por el mejor corte (coma/punto > antes de conector > antes de artículo/prep.;
    nunca después de artículo/preposición/clítico), lo más cerca de la mitad."""
    idx = f["idx"]; n = len(idx)
    if n < 2: return [{**f, "_div": 2}]   # 29-09: una palabra no se parte (ad1: min() vacío); _div 2 corta el re-intento

    def costo(j):
        a, b = N(words[idx[j - 1]]["text"]), N(words[idx[j]]["text"])
        c = 0.0 if fin_de(words[idx[j - 1]]["text"], (",", ";", ":", ".", "?", "!")) else \
            25.0 if a in NO_CORTAR_TRAS else 1.0 if b in CONECTOR else 3.0 if b in ABRE else 8.0
        return c + 2.0 * abs(j - n / 2)
    j = min(range(1, n), key=costo)
    out = []
    for part in (idx[:j], idx[j:]):
        nf = {**f, "idx": part, "tipo": "normal", "_div": f.get("_div", 0) + 1}
        nf.pop("vis", None)
        vis = recorte(part, words, disp)
        if vis != part: nf["vis"] = vis
        out.append(nf)
    return out


def planear(words, roles, disp, out_end, cab, fps, varias_caras, ras=None, enum_preset=ENUM_OPC[0], rot0=0):
    """28-09: el preset sale SÓLO del criterio (momento del guión → multiuso rotando); ya no se descarta por la cabeza:
    `ubicar` le busca la altura. Sólo se pasa al siguiente candidato si repite el anterior, está EXCLUIDO, o el gate
    queda en rojo (ojos Y boca a la vez, safe zone, letras, cobertura)."""
    _ENUM["spans"] = marcas_enum(words)
    # el corte por MODO va DESPUÉS de `carteles` (que re-junta las frases de una misma oración: ad3 «corto, | cura
    # no hay» cruzaba el fin del split)
    fr = cortar_en_modos(carteles(partir_letras(frases(words, roles), words, disp), words, disp),
                         words, (cab or {}).get("cortes_modo"))
    for f in fr:
        sp_ = next(((a, b) for a, b in _ENUM["spans"] if f["idx"][0] == a and f["idx"][-1] == b), None)
        if sp_: f["marca"] = sp_
    t_marcas = [words[f["idx"][0]]["s"] for f in fr if f.get("marca")]
    if t_marcas:
        print(f"   enumeración: {len(t_marcas)} rótulos → {enum_preset} en todos (el mismo GDR 2 en la pieza)")
    # 29-09: la rotación arranca en otro preset según la pieza (adN → N−1): la 1ª oportunidad cae en el HOOK y
    # todas salían con keyword_dos_niveles (los primeros 10 s tienen que ser distintos entre videos)
    plan, prev, rot = [], None, rot0 % len(ROTA_GDR2)
    gdr1 = espacio_por_modo(cab)
    if gdr1:
        for nom, e in [("", gdr1)] + [(f" [modo {m}]", e) for m, e in (gdr1.get("por_modo") or {}).items()]:
            print(f"   espacio de la base (GDR 1){nom}: {e['banda']} · y {e['y']:.0f} px · lugar {e['lugar']:.0f} px"
                  + ("  ⚠ el bloque no entra entero" if e.get("no_entra") else ""))
    hist = []   # [(preset, gdr, t)] de lo elegido
    k = -1
    while k + 1 < len(fr):
        k += 1; f = fr[k]
        t_f = words[f["idx"][0]]["s"]
        # FRECUENCIA (Leandro 29-09): GDR 1 = la base («la linealidad»), sin límite. Oportunidades (GDR 2/3): en TODA
        # ventana de 8 s ≤ 2 presets DISTINTOS («A-B-A», repetir seguido vale) y ≥ 1. Cuentan las ya elegidas y los
        # rótulos de enumeración que vienen (reservados, obligatorios). La base NO cuenta: contándola, el tipo de
        # oportunidad no podía cambiar nunca (R65/ad6 salió con atributos ×18).
        V = FREC["ventana_s"]
        t_var = sorted([t for _, g, t in hist if g > 1] + [a for a, _, _ in PLACAS if a <= t_f])
        # 02-10 (Remotion): una PLACA es LA oportunidad de su tramo — cuenta en la ventana de 8 s como un preset más
        ev = ([(t, p) for p, g, t in hist if g > 1] + [(t, enum_preset) for t in t_marcas if t > t_f]
              + [(a, n) for a, _, n in PLACAS])
        starts = [t_f - V + 0.25 * q for q in range(int(V / 0.25) + 1)]

        def distintos_ok(p):
            if GDR.get(p, 2) == 1: return True
            return all(len({q for x, q in ev if s0 <= x < s0 + V} | {p}) <= FREC["presets_distintos_max"] for s0 in starts)
        t_ult = t_var[-1] if t_var else words[0]["s"]
        # el split no lleva oportunidades (Leandro 29-09): su tiempo no cuenta como «sin oportunidad»
        t_ult = max([t_ult] + [b for a, b, _ in SPLITS if b <= t_f + 0.5])
        forzar = t_f - t_ult >= FREC["forzar_tras_s"]   # sin oportunidad hace 5,5 s → la ventana no puede quedar vacía
        # 29-09 (FOUNDER ad5): la PRIMERA ventana arranca en 0 s — si la primera oportunidad forzada a 5,5 s no
        # entraba (renglones), la siguiente caía a los 10 s y la ventana 0-8 quedaba vacía (rojo del verificador).
        # Sin ninguna oportunidad todavía, se empieza a intentar a los 3,5 s (varias frases de margen antes de 8 s)
        if not t_var: forzar = forzar or t_f - t_ult >= 3.5
        g3 = [t for _, g, t in hist if g == 3]
        g3_ok = len(g3) < FREC["gdr3_max_pieza"] and (not g3 or t_f - g3[-1] >= FREC["gdr3_min_s"])
        ide = [(p, w) for p, w in ideales(f, k, fr, words, roles, varias_caras) if p not in RETIRADOS]
        cands, descartes = [], []
        # 29-09 (Leandro): en PANTALLA DIVIDIDA, únicamente subtítulo y base GDR 1 (centrada en la costura):
        # ni oportunidades, ni forzar, ni rótulos de enumeración
        en_split = split_en(words[f["idx"][0]]["s"], words[f["idx"][-1]]["e"]) is not None
        if en_split:
            ide, forzar = [], False
            f = {**f, "marca": None}; fr[k] = f
        # 02-10 (Remotion): bajo una PLACA la frase va con la base (GDR 1): la placa ya es su oportunidad
        en_placa = any(a - 0.2 <= t_f < b for a, b, _ in PLACAS)
        if en_placa and not f.get("marca"):
            ide, forzar = [], False
        if f.get("marca"):   # 29-09: rótulo de enumeración → SIEMPRE el preset de enumeración de la pieza
            cands.append((enum_preset, "rótulo de enumeración (el mismo GDR 2 en toda la pieza)")); ide = []
        for p, why in ide:
            gp = GDR.get(p, 2)
            if gp == 3 and not g3_ok: descartes.append(f"{p}: GDR 3 (máx. {FREC['gdr3_max_pieza']} por pieza, ≥ {FREC['gdr3_min_s']:.0f} s)"); continue
            cands.append((p, why))
        if forzar:   # la rotación (varía); `distintos_ok` descarta el que sería el 3er tipo de oportunidad en 8 s
            for p in [ROTA_GDR2[(rot + n) % len(ROTA_GDR2)] for n in range(len(ROTA_GDR2))]:
                cands.append((p, f"rompe monotonía ({t_f - t_ult:.1f} s sin oportunidad, GDR 2)"))
        # más de 5 palabras a la vista → la variante de 2 chicos + GRANDE (hook_pregunta_apilada) primero
        base = BASE_GDR1[::-1] if len(f.get("vis") or f["idx"]) > 5 else BASE_GDR1
        cands += [(p, "base GDR 1") for p in base]
        cands.append(("todos_repiten", "base GDR 1 compacta (todo chico: la GRANDE no entraba en el espacio)"))
        # último recurso (la base no entra en su espacio en este tramo): un GDR 2 que pueda ir detrás/centro
        if not en_split:
            cands += [(p, "base sin lugar → GDR 2 con permiso detrás") for p in ("atributos", "enumeracion_items", "dos_carteles_escalonados", "palabra_fantasma")]
        elegido = None; vistos = set()
        for p, why in cands:
            if (p, why) in vistos: continue
            vistos.add((p, why))
            # 29-09 (2ª): repetir el mismo preset seguido VALE («cada uno puede tener el mismo preset consecutivo»);
            # lo que no vale es un 3er preset distinto en 8 s (el rótulo de enumeración manda igual)
            tercero = [] if (distintos_ok(p) or f.get("marca")) else ["sería el 3er preset distinto en 8 s"]
            if not apto(p, f, words): continue
            sp = spec_de(p, f, words, disp, {"compacto": True} if "compacta" in why else None)
            # 29-09: el cartel se apaga en el cambio de MODO que cae entre su última palabra y la siguiente
            i_ult = f["idx"][-1]
            sig = words[i_ult + 1]["s"] if i_ult + 1 < len(words) else out_end
            ce = [c for c in (cab or {}).get("cortes_modo") or [] if words[i_ult]["s"] < c <= sig + 0.6]
            # −0,15 s: el fundido del split/PIP (130 ms) ya mueve la cabeza antes del corte (ad3 22,0 s medido)
            if ce: sp["corta_en"] = round(max(words[i_ult]["e"], ce[0] - 0.15), 3)
            tr = tramo_de(sp, f, words)
            m = []
            PT.correr(tr, words, disp, out_end, m)
            dy, info = ubicar(m, cab, ras, preset=p, gdr1=gdr1)
            if round(dy) or info.get("detras"):
                if round(dy): sp["dy"] = round(dy)
                if info.get("detras"): sp["detras"] = True
                m = []
                PT.correr(tr, words, disp, out_end, m)
            _todo = tercero + problemas(m, cab, fps, ras=ras, sp=sp)
            av = [x for x in _todo if x.startswith("aviso:")]          # blando: sólo gana si no hay nada limpio
            pr = [x for x in _todo if not x.startswith("aviso:")]
            if en_split:   # la costura es el lugar que pidió Leandro: tocar el mentón ahí no descarta la base
                pr = [x for x in pr if "cabeza" not in x and "cuello" not in x]
            if not info.get("valido", True) and not any("cabeza" in x for x in pr): pr.append(f"sin lugar ({info.get('zona')})")
            mal = infiel(tr, m, disp)
            if mal: pr.append(f"no es fiel al guión: {' '.join(mal)}")
            if not pr and not av:
                elegido = (p, why, tr, m, [], info, []); break
            # el menos malo: un problema de LUGAR (cabeza/cuello, espacio fijo) pesa más que uno de tiempo; un AVISO
            # (lectura ≤ 0,1 s corta por voz rápida) pesa menos que cualquier rojo
            malo = lambda q, a: (len(q) + 2 * sum(1 for x in q if "cabeza" in x or "sin lugar" in x or "safe" in x
                                                  or "renglones" in x), len(a))
            if elegido is None or malo(pr, av) < malo(elegido[4], elegido[6]):
                elegido = (p, why, tr, m, pr, info, av)     # el menos malo, por si ninguno queda limpio
            descartes.append(f"{p}: {(pr or av)[0]}")
        p, why, tr, m, pr, info, _av = elegido
        # 29-09 «PARTIR, NO ACHICAR»: si ningún preset entra (el bloque partido en renglones no cabe en EL ESPACIO),
        # el cartel se parte en dos carteles más cortos y se vuelve a planear desde el primero
        lugar = any(("cabeza" in x or "sin lugar" in x or "safe zone" in x or "renglones" in x) for x in pr)
        if lugar and f["tipo"] in ("normal", "hook", "activos") and not f.get("marca") \
                and len(f.get("vis") or f["idx"]) >= 2 and f.get("_div", 0) < 2:
            partes = dividir(f, words, disp)
            if all(leible(pp, words, disp) for pp in partes):   # nunca partir en carteles que no se llegan a leer
                fr[k:k + 1] = partes; k -= 1
                continue
        if why.startswith("rompe"):
            rot = (ROTA_GDR2.index(p) + 1) % len(ROTA_GDR2)
        hist.append((p, GDR.get(p, 2), t_f))
        why = f"GDR {GDR.get(p, 2)} · " + why
        if descartes:
            why += " — descartado antes: " + "; ".join(descartes if pr else descartes[:2])
        plan.append({"frase": " ".join(words[i]["text"] for i in f["idx"]), "rol": f["rol"], "preset": p, "por_que": why,
                     "clave": [e["texto"] for e in m if e["rol"] not in ("chico", "cartel")],
                     "t": round(words[f["idx"][0]]["s"], 2), "tramo": tr, "meta": m, "problemas": pr, "ubic": info,
                     "letras": sum(PT.letras(e["texto"]) for e in m),
                     "resumidas": [words[i]["text"] for i in f["idx"] if i not in (f.get("vis") or f["idx"])]})
        prev = p
    # 29-09 (Leandro, FOUNDER GON): «de los subtítulos única corrección es usar A VECES amarillo chillante acentuante
    # en palabras clave» → la palabra GRANDE de la base (blanca por default) va en AMARILLO del karaoke en 1 de cada 3
    # bases que tienen GRANDE, con ≥ 4 s desde el último amarillo (a veces: no todas, no seguidas)
    # ⛔ 03-10 (Leandro: «no les pongas amarillo. el estándar es sin el amarillo»): APAGADO por default; sólo con
    # `"amarillo": true` en la pieza de _edicion.json (AMARILLO_A_VECES lo prende main)
    n_elig, t_am = 0, -1e9
    for x in plan if AMARILLO_A_VECES[0] else []:
        if GDR.get(x["preset"], 2) != 1 or not x["clave"] or x["tramo"]["spec"].get("acento"): continue
        n_elig += 1
        if n_elig % 3 == 1 and x["t"] - t_am >= 4.0:
            x["tramo"]["spec"]["acento"] = "amarillo"; t_am = x["t"]
            x["por_que"] += " · clave en AMARILLO (a veces, Leandro 29-09)"
    return plan


# ───────────────────────── salidas ─────────────────────────
def escribir_plan(P, plan, T):
    from collections import Counter
    c = Counter(x["preset"] for x in plan)
    L = [f"# PLAN UGC-DINÁMICO · {T.name} {P.name}", "",
         "> Generado por `scripts/presets/ugc_dinamico.py --plan`. Revisar ANTES de `--aplicar`. Cada frase va con su preset "
         "(criterio en `analisis/PRESETS-VIDEOMM.md` § ugc-dinámico); color = el de videomm por preset (acento_default). "
         "28-09: cada frase va en CARTELES CORTOS sucesivos (ideal ≤ 20 letras) que pueden RESUMIR relleno, fieles al guión.", "",
         f"**{len(plan)} carteles** · **{len(c)} presets distintos**: " + " · ".join(f"{k} ×{v}" for k, v in c.most_common()), "",
         f"Letras por cartel: máx. {max(x.get('letras', 0) for x in plan)} (tope {MAX_LETRAS}) · mediana "
         f"{sorted(x.get('letras', 0) for x in plan)[len(plan) // 2]} · ≤ {IDEAL_LETRAS}: "
         f"{sum(1 for x in plan if x.get('letras', 0) <= IDEAL_LETRAS)}/{len(plan)} · palabras resumidas: "
         f"{sum(len(x.get('resumidas', [])) for x in plan)} · zonas: "
         + " · ".join(f"{k} ×{v}" for k, v in Counter(x.get('ubic', {}).get('zona', '—').split(' (')[0] for x in plan).most_common())
         + f" · cara tapada máx. {max(x.get('ubic', {}).get('cara_pct', 0) for x in plan)} % · "
         f"alto de letra: chica ≥ {EST_PX[0]:.0f} px, GRANDE ≥ {EST_PX[1]:.0f} px (estándar «Prestarles ATENCIÓN»)", "",
         "| # | t (s) | frase | rol | preset | por qué | palabra clave | renglones | letras | alto px (chica/GRANDE) | zona · cara | dy |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, x in enumerate(plan, 1):
        ren = " / ".join(x["tramo"]["spec"].get("textos") or ["(auto)"])
        fl = " ⚠ " + "; ".join(x["problemas"]) if x["problemas"] else ""
        ch = [e["cap_px"] for e in x["meta"] if e["fuente"] == "montserrat"]
        gr = [e["cap_px"] for e in x["meta"] if e["fuente"] != "montserrat"]
        alto = f"{min(ch):.0f}" if ch else "—"
        alto += f" / {min(gr):.0f}" if gr else " / —"
        u = x.get("ubic", {})
        L.append(f"| {n} | {x['t']:.2f} | {x['frase']} | {x['rol']} | `{x['preset']}` | {x['por_que']}{fl} | "
                 f"{' · '.join(x['clave']) or '—'} | {ren} | {x.get('letras', '')} | {alto} | "
                 f"{u.get('zona', '—')} · {u.get('cara_pct', 0)} % | {x['tramo']['spec'].get('dy', 0)} |")
    (P / "_PLAN-UGC-DINAMICO.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"   plan → {P / '_PLAN-UGC-DINAMICO.md'}")


def avisos_tramos(P, specs, words):
    """07-10 (Leandro, TRAMOS POR MINIPAUSA): cada preset rige dentro de un tramo limitado por una minipausa. Con las
    minipausas reales de la voz (`scripts/verificar/tramos_minipausa.py`), avisa los presets que entran/salen EN PLENA VOZ y las
    oraciones de ≥ 3 tramos donde ninguno comparte tratamiento. Sólo AVISA (el cierre lo repite como aviso). → líneas."""
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
        import tramos_minipausa as TM
        trs = PT.resolver(specs, words)
        pre = [(words[t["i0"]]["s"], words[t["i1"]]["e"], t["spec"]["preset"]) for t in trs if GDR.get(t["spec"]["preset"], 2) >= 2]
        R = TM.analizar(P.parent, P.name, presets=pre)
    except Exception as ex:   # noqa: BLE001 — pieza sin timeline de a-roll, sin audio, etc.
        return [f"   (tramos por minipausa: no se pudo medir — {ex})"]
    L = [f"   tramos por minipausa: {len(R['tramos'])} tramos · presets {len(pre)} · en plena voz {len([x for x in R['plena_voz'] if x.startswith('preset')])}"
         f" · oraciones ≥3 tramos sin compartir {len(R['sin_compartir'])}"]
    L += ["   ⚠ " + x for x in R["plena_voz"] if x.startswith("preset")] + ["   ⚠ " + x for x in R["sin_compartir"]]
    return L


def verificar(job, words, disp, out_end, cab, fps, ras=None):
    specs = job.get("presets") or []
    rojo = []
    if not specs:
        print("   ROJO — la pieza declara ugc-dinámico y el job no tiene \"presets\" "
              "(python scripts/presets/ugc_dinamico.py <T> <p> --plan / --aplicar)")
        return 1
    trs = PT.resolver(specs, words)
    # 29-09 (Leandro): cada rótulo de una enumeración, en su propio cartel y con el MISMO preset GDR 2 en la pieza
    spans = marcas_enum(words)
    if spans:
        de = {}
        for a, b in spans:
            tr = next((t for t in trs if t["i0"] <= a <= t["i1"]), None)
            if tr is None: continue
            if tr["i0"] != a or tr["i1"] != b:
                rojo.append(f"rótulo de enumeración «{' '.join(words[i]['text'] for i in range(a, b + 1))}» no está en su propio cartel")
            de[a] = tr["spec"]["preset"]
        if len(set(de.values())) > 1 or any(GDR.get(p, 2) != 2 for p in de.values()):
            rojo.append(f"rótulos de enumeración con presets distintos o no GDR 2: {sorted(set(de.values()))}")
    cub = set(PT.indices(trs)); fal = [i for i in range(len(words)) if i not in cub]
    pct = 100.0 * (len(words) - len(fal)) / max(1, len(words))
    print(f"   cobertura de tramos: {len(words) - len(fal)}/{len(words)} palabras ({pct:.1f} %)")
    if fal: rojo.append(f"{len(fal)} palabra(s) fuera de todo tramo: " + " ".join(words[i]["text"] for i in fal[:12]))
    # 29-09: repetir seguido sólo vale en GDR 1 (la base)
    # 29-09 (2ª): repetir un preset seguido VALE (Leandro: «cada uno puede tener el mismo preset consecutivo»)
    ret = [f"#{k + 1} {tr['spec']['preset']}" for k, tr in enumerate(trs) if tr["spec"]["preset"] in RETIRADOS]
    if ret: avisos_cat = [f"preset RETIRADO 29-09 (job viejo; re-planear con --plan): {', '.join(ret)}"]
    else: avisos_cat = []
    # 29-09: los GDR 1 SIEMPRE en el mismo espacio (Leandro) — se mide el borde fijo de cada tramo base
    gdr1 = espacio_por_modo(cab)
    if gdr1:
        fuera = []
        for k, tr in enumerate(trs):
            if GDR.get(tr["spec"]["preset"], 2) != 1: continue
            m = []; PT.correr(tr, words, disp, out_end, m)
            if not m: continue
            g = _union([caja_render(e) for e in m])
            ta, tb = min(e["t0"] for e in m), max(e["t1"] for e in m)
            cs = split_en(ta, tb)
            if cs is not None:   # split: centrada en la costura (Leandro 29-09)
                cy = round((g[1] + g[3]) / 2)
                if abs(cy - cs) > TOL_BANDA + 1: fuera.append(f"#{k + 1} centro y{cy} (costura del split y {cs})")
                continue
            g1 = gdr1_en(gdr1, cab, ta, tb)
            b = round(g[1] if g1["banda"] == "abajo" else g[3])
            if abs(b - g1["y"]) > TOL_BANDA + 1: fuera.append(f"#{k + 1} y{b} (espacio {g1['banda']} y {g1['y']:.0f})")
        if fuera:
            rojo.append(f"GDR 1 fuera de su espacio fijo (± {TOL_BANDA}): " + ", ".join(fuera)[:300])
    # 29-09: frecuencia (derivada, ajustable en el catálogo) → aviso, no rojo
    gs = [GDR.get(tr["spec"]["preset"], 2) for tr in trs]
    if gs.count(3) > FREC["gdr3_max_pieza"]: avisos_cat.append(f"{gs.count(3)} GDR 3 (máx. {FREC['gdr3_max_pieza']})")
    # 29-09 (Leandro, 2ª): en TODA ventana de 8 s ≤ 2 presets DISTINTOS (la base cuenta) y ≥ 1 oportunidad (GDR 2/3)
    tp = [(words[tr["i0"]]["s"], tr["spec"]["preset"], g) for tr, g in zip(trs, gs)]
    tp += [(a, n, 2) for a, _, n in PLACAS]   # 02-10: las placas de Remotion son oportunidades
    V = FREC["ventana_s"]; t_a, t_b = words[0]["s"], out_end
    malas, vacias = [], []
    t = t_a
    while t + V <= t_b + 1e-6:
        en = [(p, g) for x, p, g in tp if t <= x < t + V]
        d = sorted({p for p, g in en if g > 1})   # la base no cuenta (sólo oportunidades, A-B-A)
        if len(d) > FREC["presets_distintos_max"]: malas.append((round(t, 1), d))
        # split = sólo base (Leandro 29-09): la ventana que TOCA un split no se exige (el planificador recién fuerza
        # 5,5 s después del fin del split; con «≥ 5,5 s fuera» ad6 24,5-32,5 quedaba rojo por 0,1 s de borde)
        toca_split = any(min(t + V, b) > max(t, a) for a, b, _ in SPLITS + SIN_OPORTUNIDAD)
        if sum(1 for _, g in en if g > 1) < FREC["oportunidades_min"] and not toca_split:
            vacias.append(round(t, 1))
        t += 0.5
    if malas:
        rojo.append(f"más de {FREC['presets_distintos_max']} presets distintos en 8 s en {len(malas)} ventanas (paso 0,5 s), p. ej. "
                    + "; ".join(f"{a:.1f}-{a + V:.1f} s: {', '.join(d)}" for a, d in malas[:3]))
    if vacias:
        rojo.append(f"ventanas de {V:.0f} s sin ninguna oportunidad GDR 2/3: {len(vacias)} (p. ej. desde {', '.join(map(str, vacias[:4]))} s)")
    nel, nv, maxl, cara, zon, chicos, grandes, avisos, ncart = 0, 0, 0, 0, {}, [], [], [], []
    for k, tr in enumerate(trs):
        m = []
        PT.correr(tr, words, disp, out_end, m)
        nel += len(m)
        # 28-09: el cartel puede RESUMIR (Leandro: «lo más fiel al guión posible») → rojo sólo lo INFIEL
        mal = infiel(tr, m, disp)
        if mal: rojo.append(f"#{k + 1} {tr['spec']['preset']}: no es fiel al guión «{' '.join(mal)}»")
        falt = cobertura_vista(tr, m, words, disp)
        nv += (tr["i1"] - tr["i0"] + 1) - len(falt)
        ncart.append(sum(PT.letras(e["texto"]) for e in m))
        for p in problemas(m, cab, fps, ras=ras, sp=tr["spec"]):
            if p.startswith("aviso: "):   # 29-09: la voz va más rápido que la lectura (≤ 0,1 s) y no se atrasa
                avisos_cat.append(f"#{k + 1} {tr['spec']['preset']}: {p[7:]} — la voz va más rápido; el conjunto siguiente no se atrasa")
            else:
                rojo.append(f"#{k + 1} {tr['spec']['preset']}: {p}")
        maxl = max(maxl, sum(PT.letras(e["texto"]) for e in m))
        chicos += [e["cap_px"] for e in m if e["fuente"] == "montserrat"]
        grandes += [e["cap_px"] for e in m if e["fuente"] != "montserrat"]
        avisos += [f"#{k + 1} «{e['texto']}» {e['cap_px']:.0f} px (su renglón tiene una palabra más ancha que el cuadro a tamaño estándar)"
                   for e in m if e.get("achicado") and len(e["texto"].split()) == 1]
        if m and cab:
            _, _, info = evaluar([caja_render(e) for e in m], zonas(cab, ras, min(e["t0"] for e in m), max(e["t1"] for e in m)))
            cara = max(cara, info["cara_pct"]); zz = info["zona"].split(" (")[0]; zon[zz] = zon.get(zz, 0) + 1
    import statistics
    print(f"   palabras MOSTRADAS: {nv}/{len(words)} (el resto, relleno resumido) · {len(trs)} carteles · {nel} renglones · "
          f"letras por cartel máx. {maxl}/{MAX_LETRAS}, mediana {statistics.median(ncart or [0]):.0f} "
          f"(ideal ≤ {IDEAL_LETRAS}: {sum(1 for x in ncart if x <= IDEAL_LETRAS)}/{len(ncart)}) · "
          f"alto de letra mín.: chica {min(chicos or [0]):.0f} px / GRANDE {min(grandes or [0]):.0f} px "
          f"(estándar {EST_PX[0]:.0f}/{EST_PX[1]:.0f}) · zonas {zon} · cara tapada máx. {cara} % · "
          f"cabeza/rasgos: {'medido' if cab and ras else 'SIN MEDIR'}")
    for a in avisos_cat + avisos[:8]: print("   aviso:", a)
    if rojo:
        for r in rojo[:25]: print("   !!", r)
        print(f"   ROJO — {len(rojo)} problema(s)")
        return 1
    print("   verde — 100 % cubierto, carteles fieles al guión, ≤ 34 letras, tamaño ≥ estándar, base en su espacio fijo, "
          "≤ 2 oportunidades distintas y ≥ 1 cada 8 s, enumeración con un solo preset, lectura mínima, dentro del safe zone"
          + (", nunca ojos y boca a la vez" if ras else ""))
    return 0


def fps_de(E):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate",
                            "-of", "csv=p=0", str(E / "av_nosubs.mp4")], capture_output=True, text=True).stdout.strip()
        a, b = r.split("/"); return float(a) / float(b)
    except Exception:
        return 30.0


# ───────────────────────── modo CURADO (Leandro 29-09 noche) ─────────────────────────
# «mejor lee e identifica el guión y de ahí selecciona qué presets van mejor para algunas pocas partes que quieras
# destacar del audio, no cualquier cosa y crear conjuntos sin sentido… bajarle la frecuencia» (2 cada 10-12 s).
# El resto: subtítulo estándar SIN karaoke, un renglón, la tipografía y el halo del renglón chico de los presets, y cada
# palabra se «revela» (opacidad) al decirse. Los destacados los ELIGE el coordinador (Opus) leyendo el guión y los escribe
# en `<pieza>/_PRESETS-CURADOS.json`: {"presets": [{"desde": "…", "hasta": "…", "preset": "…", "textos": [...]?,
# "acento": "amarillo"?, "_por": "…"}]} — un conjunto = una unidad de sentido (cortar en la pausa: «LA PRIMERA» sola,
# después «MELISA · VITAMINA B6»; «AYUDAN» afuera por el silencio); los textos resumen SIN cambiar ni agregar palabras.
SUB_ALTO, SUB_CAP = 95, 62   # px 1080×1920 del renglón del subtítulo (mayúscula+descendente+halo) y altura de mayúscula
SUB_BASE_MIN = None          # opcional, lo fija curado() desde "sub_base_min" del json curado
SUB_PISO = 1920            # el borde de abajo del subtítulo (ver base_de en mv_zonas)


def _segmentos(cab, out_end):
    """tramos de modo de cuadro (cortes de modo + bordes de split + cutaways) → [(t0, t1)]."""
    b = {0.0, out_end} | set(CORTES_MODO) | {x for a, b_, _ in SPLITS for x in (a, b_)}
    # (ad3 29-09) los ZOOMS agrandan la cabeza (el cuello baja ~60 px) y los CUTAWAYS no tienen hablante: cada uno es su
    # propio tramo, si no el subtítulo del tramo entero se medía contra el peor cuadro y caía sobre el cuello
    for f in ("zooms.json", "_broll_extra.json"):
        p = EDIT_DIR[0] / f if EDIT_DIR else None
        if p and p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            b |= {x for t in (d if isinstance(d, list) else d.get("tramos", [])) for x in (t["t0"], t["t1"])}
    return [(x, y) for x, y in zip(sorted(b), sorted(b)[1:]) if y - x > 0.05]


EDIT_DIR = []


def _ancho_zona(g):
    try:
        z = json.loads(g)
        return z[2] - z[0]
    except Exception:
        return 9999


def _alto_zona(g):
    """alto (px) de la zona del hablante codificada en `grupo` («[x0, y0, x1, y1]»); 9999 si no es una zona."""
    try:
        z = json.loads(g)
        return z[3] - z[1]
    except Exception:
        return 9999


def mv_zonas(cab, out_end):
    """el MarginV del subtítulo por tramo: split → centrado en la costura · hablante a su tamaño → abajo del cuello (si
    entra antes de y 1460) · si no (PIP en la esquina, cuello bajo) → arriba de la cabeza · sin hablante (cutaway) →
    el del tramo anterior. Devuelve [[t0, t1, mv]]."""
    # 29-09 (2ª): UNA posición por TIPO de cuadro — no una por tramo (saltaba arriba/abajo de la cabeza cada 3 s):
    #   split → centrado en la costura · PIP chico (zona < 700 px de alto: la esquina) → arriba de SU cabeza ·
    #   todo lo demás (a-roll full, b-roll de fondo a tamaño natural, cutaway, zoom) → el MISMO lugar abajo del cuello,
    #   medido sobre los cuadros de a-roll full (p95 del cuello, sin gestos). Los zooms se anclan en el cuello
    #   (`zoom_tramos.py`, ancla_y) así que no lo bajan.
    def base_de(ks, arriba=False):
        hb = [cab["cajas"][k][0] for k in ks if cab["cajas"][k] and not (cab.get("gesto") or [False] * 9999)[k]]
        if not hb: return None
        if arriba:
            return sorted(x[1] for x in hb)[len(hb) // 10] - MARGEN_CAB - (SUB_ALTO - SUB_CAP)
        cuello = max(x[3] for x in hb)
        # piso del subtítulo: 1485 (25 px bajo el safe zone de 1460) — con Gonza encuadrado bajo (cuello hasta 1362 al
        # inclinarse, ad3) el renglón no entra entre el cuello y 1460; «jamás sobre el cuello» manda sobre 25 px de safe
        return min(cuello + MARGEN_CAB // 2 + SUB_CAP + 10, SUB_PISO - (SUB_ALTO - SUB_CAP))
    gr = cab.get("grupo") if cab else None
    kfull = [k for k in range(len(cab["cajas"]))] if cab else []
    if gr: kfull = [k for k in kfull if gr[k] == "libre"]   # sólo a-roll full (el split sube la cara: no vota)
    base_full = base_de(kfull) if cab else None
    base_full = base_full or 1920   # 22-10: sin cara medida no hay y≈1450 por defecto (T6); el borde es el del cuadro
    # 29-09 (R2-LEJO ad2): `_PRESETS-CURADOS.json` puede traer "sub_base_min" (y del renglón, 1080x1920): el voto de
    # base_de EXCLUYE los cuadros de gesto (inclinado al arrancar, cuello 1236-1258) pero el gate los mide → rojo 30 px
    if SUB_BASE_MIN: base_full = max(base_full, SUB_BASE_MIN)
    out = []
    for a, b in _segmentos(cab, out_end):
        cs = split_en(a, b)
        if cs is not None:
            base = cs + SUB_CAP // 2
        else:
            km = int((a + b) / 2 / cab["paso_s"]) if cab else 0
            g = gr[km] if gr and km < len(gr) else "libre"
            # 07-10 (R4-MADRE ad3/ad4): un PIP de esquina con crop alto (480 px de ancho, 1462 de alto: la zona se sale
            # del cuadro) no es «alto < 700» pero SÍ es chico → también por ANCHO < 700
            if g not in ("libre", "None") and (_alto_zona(g) < 700 or _ancho_zona(g) < 700):   # PIP chico en la esquina
                ks = [k for k in range(int(a / cab["paso_s"]), int(b / cab["paso_s"]) + 1) if k < len(gr) and gr[k] == g]
                base = base_de(ks, arriba=True) or base_full
            else:
                base = base_full
        out.append([round(a, 3), round(b, 3), int(1920 - base)])
    fus = []
    for z in out:
        if fus and fus[-1][2] == z[2] and abs(fus[-1][1] - z[0]) < 1e-3: fus[-1][1] = z[1]
        else: fus.append(z)
    return fus


def curado(P, words, disp, out_end, cab, ras, fps):
    """→ (specs, informe[str], rojos[str]) de los destacados curados, ubicados con el MISMO `ubicar` del plan."""
    C = json.loads((P / "_PRESETS-CURADOS.json").read_text(encoding="utf-8"))
    global SUB_BASE_MIN
    SUB_BASE_MIN = C.get("sub_base_min")
    gdr1 = espacio_por_modo(cab)
    specs, inf, rojo, ptr = [], [], [], 0
    for k, c in enumerate(C["presets"]):
        m0 = PT._match(c["desde"], words, ptr)
        if not m0: rojo.append(f"#{k + 1} no encuentro «{c['desde']}»"); continue
        m1 = PT._match(c.get("hasta", c["desde"]), words, m0[0])
        if not m1: rojo.append(f"#{k + 1} no encuentro «{c.get('hasta')}» después de «{c['desde']}»"); continue
        i0, i1 = m0[0], m1[1]; ptr = i1 + 1
        f = {"idx": [i for i in range(i0, i1 + 1)], "rol": "", "tipo": "normal"}
        try:
            sp = spec_de(c["preset"], f, words, disp)
        except StopIteration:   # cifra_cruza_cortes sin dígito, etc.: los textos los tiene que dar el curado
            if not c.get("textos"): rojo.append(f"#{k + 1} {c['preset']}: no puedo armar los textos solo — pasalos en «textos»"); continue
            sp = std_spec({"preset": c["preset"], "al_cuadro": True, "ancho_max": ANCHO, "lectura": True})
        sp["desde"], sp["hasta"] = c["desde"], c.get("hasta", c["desde"])
        if c.get("textos"): sp["textos"] = PT.textos_casa(c["textos"], c["preset"])   # 07-10: renglón de abajo en MAYÚSCULAS
        if c.get("acento"): sp["acento"] = c["acento"]
        if c.get("dx"): sp["dx"] = c["dx"]   # 07-10: corrimiento horizontal a mano (px 1080)
        if c.get("acento_ultimo"): sp["acento_ultimo"] = True   # 07-10 tarde: el acento (dorado) sólo en el ÚLTIMO renglón grande («ENVÍO / GRATIS»: GRATIS dorado)
        if c.get("corta_en"): sp["corta_en"] = c["corta_en"]   # 07-10 tarde: el preset termina en ese instante (un RECORTE interno/corte de toma: un preset jamás cruza un corte)
        if c.get("renglones_max"): sp["renglones_max"] = int(c["renglones_max"])   # 07-10 noche: tope de renglones a la vez a mano (ver `problemas`)
        if c.get("extiende_s"): sp["extiende_s"] = c["extiende_s"]   # 07-10 tarde: el cartel sigue N s después de su palabra (palabra suelta que no llega a la lectura mínima; pisa al siguiente destacado ese rato)
        if c.get("cfg"): sp["cfg"] = {**(sp.get("cfg") or {}), **c["cfg"]}   # 07-10: pisada por destacado (p. ej. base0 de la lista)
        if sp.get("est_f") and "caps" in (c.get("cfg") or {}):   # lista a nivel NORMAL: baja también el piso GRANDE del estándar
            sp["est_f"] = round(max(c["cfg"]["caps"]) / PT.EST["grande_cap"], 4)
        tr = {"i0": i0, "i1": i1, "spec": sp}
        m = []; PT.correr(tr, words, disp, out_end, m)
        dy, info = ubicar(m, cab, ras, preset=c["preset"], gdr1=gdr1)
        dy +=float(c.get("dy_extra") or 0)   # 07-10: corrección a mano (px 1080x1920) sobre lo que ubicó `ubicar` (+ baja, − sube)
        if round(dy): sp["dy"] = round(dy)
        if info.get("detras") or c.get("detras"): sp["detras"] = True   # 07-10 tarde: "detras": true a mano en el curado
        m = []; PT.correr(tr, words, disp, out_end, m)
        pr =[x for x in problemas(m, cab, fps, ras=ras, sp=sp) if not x.startswith("aviso:")]
        if split_en(words[i0]["s"], words[i1]["e"]) is not None:
            pr = [x for x in pr if "cabeza" not in x and "cuello" not in x]
        if not info.get("valido", True): pr.append(f"sin lugar ({info.get('zona')})")
        mal = infiel(tr, m, disp)
        if mal: pr.append(f"no es fiel al guión: {' '.join(mal)}")
        t = words[i0]["s"]
        inf.append(f"   #{k + 1:<2} {t:6.2f} s  {c['preset']:<24} {' / '.join(sp.get('textos') or [])}  · {info.get('zona')}"
                   + (f"  !! {'; '.join(pr)}" if pr else ""))
        rojo += [f"#{k + 1} {c['preset']} {t:.2f} s: {x}" for x in pr]
        specs.append(sp)
    # frecuencia: 2 cada 10-12 s → en toda ventana de 12 s, entre 1 y 3 destacados (aviso, no rojo)
    ts = sorted(PT._match(s["desde"], words, 0)[0] for s in specs if PT._match(s["desde"], words, 0))
    ts = [words[i]["s"] for i in ts]
    return specs, inf, rojo, ts


def placas_auto_de(words, P, aire_s=1.0):
    """placas elegidas solas (`scripts/remotion/placas_auto.py`) sin pisarse: cada una con su ventana de LECTURA
    (`render_ugc.tiempos`) y ≥ `aire_s` de cámara con la anterior (en orden de aparición; la que pisa sale)."""
    import placas_auto as PA
    import render_ugc as RU
    W = [(PT.norm(w["text"]), w["s"], w["e"]) for w in words]
    out, fin = [], -1e9
    for sp in PA.sugerir(words):
        x = RU.tiempos(sp, W)
        if not x or x["t0"] < fin + aire_s: continue
        out.append({k: v for k, v in sp.items() if k != "_t"}); fin = x["t1"]
    (P / "_placas_auto.json").write_text(json.dumps({"_que_es": "placas elegidas por placas_auto.py (03-10); para "
                                                      "cambiarlas, declarar \"placas\" en _edicion.json", "placas": out},
                                                     ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   placas automáticas: {len(out)} → {P.name}/_placas_auto.json · "
          + ", ".join(f"{p['tipo']} «{p['desde']}»" for p in out))
    return out


def main_curado(a, T, P, E, job, words, disp, tl, cab, ras, fps):
    EDIT_DIR[:] = [E]
    specs, inf, rojo, ts = curado(P, words, disp, tl["out_end"], cab, ras, fps)
    print(f"   modo CURADO: {len(specs)} destacado(s) en {tl['out_end']:.1f} s "
          f"(≈ {len(specs) / max(1, tl['out_end']) * 11:.1f} cada 11 s; pedido: 2 cada 10-12 s)")
    for l in inf: print(l)
    for l in avisos_tramos(P, specs, words): print(l)   # 07-10: tramos por minipausa (aviso)
    mz = mv_zonas(cab, tl["out_end"])
    print("   subtítulo por tramo: " + " · ".join(f"{x:.1f}-{y:.1f} mv{m}" for x, y, m in mz))
    # el subtítulo no toca la cabeza del hablante en su tramo (fuera del split: ahí manda la costura)
    for x, y, m in mz:
        if split_en(x, y) is not None or not cab: continue
        base = 1920 - m
        caja = [(60, base - SUB_CAP - 10, 1020, base + SUB_ALTO - SUB_CAP)]
        if choca_cabeza(caja, cab, x, y, MARGEN_CAB // 2):
            ks = [k for k in _hb_ks(cab, x, y) if choca_cabeza(caja, cab, k * cab["paso_s"], k * cab["paso_s"], MARGEN_CAB // 2)]
            ej = ", ".join(f"{k * cab['paso_s']:.1f}s {cab['cajas'][k][0]}" for k in ks[:3])
            rojo.append(f"subtítulo {x:.1f}-{y:.1f} s (mv {m}) toca cabeza/cuello del hablante — {len(ks)} cuadro(s): {ej}")
    if a.aplicar:
        job["presets"] = specs; job["curado"] = True; job["revela"] = True
        # 07-10 (R4-MADRE/SUSC): UNIÓN con los cortes que el job ya traía (bordes de b-roll/split de la pasada de b-roll):
        # sobrescribirlos perdía los cartelitos partidos en cada b-roll
        job["mv_zonas"] = mz
        job["cortes_forzados"] = sorted({round(float(x), 3) for x in (job.get("cortes_forzados") or [])} | {z[0] for z in mz[1:]})
        (E / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"   job.json ← {len(specs)} presets curados + subtítulo «revela» + mv_zonas")
    if rojo:
        print(f"   ROJO — {len(rojo)} problema(s):"); [print(f"   !! {r}") for r in rojo]; return 1
    print("   verde — destacados curados ubicados, fieles al guión, subtítulo fuera de cabeza/cuello"); return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda"); ap.add_argument("pieza")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--plan", action="store_true"); g.add_argument("--aplicar", action="store_true")
    g.add_argument("--verificar", action="store_true")
    ap.add_argument("--cabeza", action="store_true", help="re-mide cabeza+cuello aunque haya cache")
    ap.add_argument("--sin-cabeza", action="store_true", help="no mide cabeza+cuello (sólo cobertura/sincro/safe)")
    ap.add_argument("--varias-caras", action="store_true", help="(sin efecto desde 29-09: coro_acumulado es GDR 3)")
    ap.add_argument("--enum-preset", choices=ENUM_OPC, help="preset de los rótulos de enumeración (default: uno por pieza)")
    a = ap.parse_args()
    T, P, E = rutas(a.tanda, a.pieza)
    job, tl, words, roles, ecfg = cargar(T, P, E)
    disp = disp_de(words, job)
    if {**(ecfg.get("_default") or {}), **(ecfg.get(P.name) or {})}.get("texto_estandar"):
        STD_F[0] = _std_factor()
        # 07-10 (Leandro): presets = estándar fijo × 1,2 «de ahora en adelante». Por pieza `"presets_f": 1.2` hasta que
        # terminen las correcciones en curso (SUSC ad2/ad3/ad4, MADRE ad6 van a 1,0); después pasa a default.
        pf = float({**(ecfg.get("_default") or {}), **(ecfg.get(P.name) or {})}.get("presets_f") or 1.0)
        if pf != 1.0: STD_F[0] = (STD_F[0][0] * pf, STD_F[0][1])
        print(f"   TEXTO ESTÁNDAR 07-10: factor {STD_F[0][0]:.3f} (ascendente {49 * pf:.0f} px, presets_f {pf}) · ancho máx {STD_F[0][1] * 1080:.0f} px (margen 148)")
    # 02-10: PLACAS de Remotion (`"placas"` de la pieza en _edicion.json) → ventanas que cuentan como oportunidad
    AMARILLO_A_VECES[0] = bool({**(ecfg.get("_default") or {}), **(ecfg.get(P.name) or {})}.get("amarillo"))
    FIN_PIEZA[0] = tl.get("out_end")
    for x in (ecfg.get(P.name) or {}).get("sin_oportunidad") or []:
        SIN_OPORTUNIDAD.append((float(x[0]), float(x[1]), str(x[2]) if len(x) > 2 else ""))
        print(f"   SIN OPORTUNIDAD DECLARADO: {float(x[0]):.2f}-{float(x[1]):.2f} s — {x[2] if len(x) > 2 else '(sin motivo)'}")
    pl = (ecfg.get(P.name) or {}).get("placas")
    sys.path.insert(0, str(EDIC / "scripts" / "remotion"))
    if pl in (None, "auto") and not (P / "_PRESETS-CURADOS.json").exists():
        # 03-10 (Leandro: «quiero que lo hagas vos sin que yo tenga que decirte dónde y cómo»): sin placas declaradas,
        # las elige el sistema por lo que se DICE (placas_auto) y las deja en <pieza>/_placas_auto.json (las lee render_ugc)
        pl = placas_auto_de(words, P)
    if pl:
        import render_ugc as RU
        PLACAS[:] = RU.ventanas(pl, words)
        print(f"   placas (Remotion): {len(PLACAS)} — " + ", ".join(f"{n[6:]} {a:.1f}-{b:.1f} s" for a, b, n in PLACAS))
    fps = fps_de(E)
    cab = None if a.sin_cabeza else suavizar(solo_hablante(cabezas(E, a.cabeza), zonas_hablante(E)))
    ras = None if a.sin_cabeza else rasgos(E, a.cabeza)
    # 29-09 (FOUNDER ad4 7,0 s «tapa OJOS Y BOCA»): mediapipe toma la cara MÁS GRANDE del cuadro, que en un PIP es la
    # del b-roll de fondo → sólo vale la cara que cae en la zona del hablante (sobre el b-roll el texto sí puede ir)
    zh = zonas_hablante(E)
    if ras and zh:
        p = ras["paso_s"]; ras["grupo"] = []
        for k, r in enumerate(ras["rasgos"]):
            z = next((zz for a0, b0, zz in zh if a0 <= k * p < b0), "libre")
            ras["grupo"].append(str(z))
            if r and z != "libre" and (z is None or not (z[0] <= (r["cara"][0] + r["cara"][2]) / 2 <= z[2]
                                                        and z[1] <= (r["cara"][1] + r["cara"][3]) / 2 <= z[3])):
                ras["rasgos"][k] = None
    print(f"== ugc-dinámico · {T.name}/{P.name} · {len(words)} palabras · {fps:.0f} fps")
    # 29-09 noche: con `<pieza>/_PRESETS-CURADOS.json` la pieza va en modo CURADO (destacados elegidos + subtítulo)
    if (P / "_PRESETS-CURADOS.json").exists():
        if a.plan: a.aplicar = False
        return main_curado(a, T, P, E, job, words, disp, tl, cab, ras, fps)
    if a.verificar:
        return verificar(job, words, disp, tl["out_end"], cab, fps, ras)
    import zlib   # 29-09: el preset de enumeración, fijo en la pieza y distinto entre piezas (por el nombre)
    enum_p = a.enum_preset or ENUM_OPC[zlib.crc32(f"{T.name}/{P.name}".encode()) % len(ENUM_OPC)]
    rot0 = max(0, int(re.sub(r"\D", "", P.name) or 1) - 1)
    plan = planear(words, roles, disp, tl["out_end"], cab, fps, a.varias_caras, ras, enum_preset=enum_p, rot0=rot0)
    if a.plan:
        escribir_plan(P, plan, T)
        for l in avisos_tramos(P, [x["tramo"]["spec"] for x in plan], words): print(l)
        malos = [x for x in plan if x["problemas"]]
        print(f"   {len(plan)} frases · {len(malos)} con problema" + ("" if not malos else " (ver ⚠ en el plan)"))
        return 0
    # --aplicar: PARCHE del job (sólo la clave "presets"; nunca armar_job)
    job["presets"] = [x["tramo"]["spec"] for x in plan]
    # 29-09: el subtítulo (donde no hay preset) a la altura del renglón CHICO de la base GDR 1
    mv = mv_sub([x["meta"] for x in plan if GDR.get(x["preset"], 2) == 1])
    if mv is not None:
        print(f"   subtítulo: mv {job.get('mv', 470)} → {mv} (línea de base = renglón chico de la base GDR 1)")
        job["mv"] = mv
    (E / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    escribir_plan(P, plan, T)
    print(f"   job.json ← {len(plan)} presets. Quemar: python editar.py {a.tanda} {a.pieza} --desde subs")
    return verificar(job, words, disp, tl["out_end"], cab, fps, ras)


if __name__ == "__main__":
    sys.exit(main())
