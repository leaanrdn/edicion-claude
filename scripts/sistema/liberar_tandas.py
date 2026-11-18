# -*- coding: utf-8 -*-
"""liberar_tandas.py — `liberar_disco.py --aplicar tandas` (§32, Leandro 24-10): borra de una tanda CERRADA sólo los MEDIOS y deja el texto.

    python scripts/sistema/liberar_disco.py --aplicar tandas --seco [--tanda H50 | --todas]      # lista qué borraría y cuánto libera
    python scripts/sistema/liberar_disco.py --aplicar tandas --tanda H50 --ok-leandro            # borra (UNA tanda por corrida)

Qué es «medio» (extensiones), qué carpetas nunca se tocan y cómo se reconoce una tanda: DATOS en
`scripts/comun/decisiones/liberar_disco.json`. Sin `--ok-leandro` NO borra (muestra lo que haría). Sólo dentro de Downloads, nunca en
`FINAL CLAUDE`/`_PREVIEW`/banco. CONTROL (siempre): se calcula la «huella» de `broll_reuso_founder` (qué clip usó cada proyecto/pieza,
leído de ledgers/json de texto) ANTES, y de nuevo después de cada subcarpeta de la tanda; si cambia, FRENA (rc 3) y dice dónde.
Leandro marca qué tandas tienen feedback (tanda sin feedback no se borra: se lo pregunta el coordinador).
"""
import hashlib
import json
import os
import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
sys.path.insert(0, str(RAIZ / "scripts" / "banco"))
from comun import decisiones  # noqa: E402

DL = Path(os.environ.get("LIBERAR_DL") or r"C:\Users\user\Downloads")
GB = 1024 ** 3


def medios(carpeta):
    """-> [(ruta, bytes)] de los medios de la tanda (extensiones del json), sin entrar en carpetas_nunca."""
    ext = {e.lower() for e in decisiones.valor("liberar_disco", "extensiones_medios")}
    nunca = {n.lower() for n in decisiones.valor("liberar_disco", "carpetas_nunca")}
    out = []
    for r, dirs, fs in os.walk(carpeta):
        dirs[:] = [d for d in dirs if d.lower() not in nunca]
        for f in fs:
            if os.path.splitext(f)[1].lower() in ext:
                p = os.path.join(r, f)
                try:
                    out.append((p, os.path.getsize(p)))
                except OSError:
                    pass
    return out


RE_MEDIO = re.compile(r"""[A-Za-z0-9_\-\.\(\) :\\/\*]+?\.(?:mp4|mov|wav|npy|png)""", re.I)
_PROT = {}


def _resolver_ref(ref, base=None):
    """Ruta citada en un texto -> archivos reales (acepta `*`). Prueba relativa a Downloads (tras «Downloads/»), a `base` y a Downloads/FOUNDER."""
    import glob
    r = ref.replace("\\", "/").strip(" :`'\"")
    i = r.lower().find("downloads/")
    if i >= 0:
        r = r[i + len("downloads/"):]
    cands = [r] if re.match(r"^[A-Za-z]:/", r) else [str(DL / r), str(DL / "FOUNDER" / r)] + ([str(Path(base) / r)] if base else [])
    out = set()
    for c in cands:
        if "/" in r or Path(c).exists() or "*" in c:
            out |= {str(Path(x).resolve()) for x in glob.glob(c) if os.path.isfile(x)}
    return out


def _refs_de(texto):
    return {m.strip() for m in RE_MEDIO.findall(texto) if "/" in m or "\\" in m}


def _citas_de_tanda(t):
    """Medios que cita la config de la tanda `t` (_edicion.json, cards.json, job.json, compose.json). Con caché por corrida."""
    k = ("tanda", str(t))
    if k in _PROT:
        return _PROT[k]
    out = {}
    for js in list(t.glob("_edicion.json")) + list(t.glob("*/cards/cards.json")) + list(t.glob("*/edit/job.json")) + list(t.glob("*/edit/compose.json")):
        try:
            tx = js.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for ref in _refs_de(tx.replace("\\\\", "/")):
            for p in _resolver_ref(ref, base=t):
                out.setdefault(p, f"citado por la tanda {t.name} ({js.name})")
    _PROT[k] = out
    return out


def _fuentes_fijas():
    """Citas en código/reglas/skills + protegidos_extra (iguales para toda tanda; caché por corrida)."""
    if "fijas" in _PROT:
        return _PROT["fijas"]
    out = {}
    _fuentes_fijas_llenar(out)
    _PROT["fijas"] = out
    return out


CUERPO_MOTIVO = "CUERPO EDITADO: jamás se elimina (Leandro 04-11)"


@lru_cache(maxsize=None)
def _es_proyecto(d):
    """carpeta editada por el motor: tiene _edicion.json o edit/ (propio o en una pieza adN)."""
    d = Path(d)
    if (d / "_edicion.json").is_file() or (d / "edit").is_dir():
        return True
    try:
        return any(x.is_dir() and (x / "edit").is_dir() for x in d.iterdir())
    except OSError:
        return False


def es_cuerpo_editado(p):
    """Leandro 04-11: «los cuerpos JAMÁS debes eliminarlos» = el CUERPO EDITADO (el que se edita una vez y se concatena a cada hook
    con hook_mas_cuerpo.py). Es cuerpo editado: (a) un medio cuyo NOMBRE dice «cuerpo» (FOUNDER-CUERPO-RENOVADAS-sinmusica.mp4,
    CUERPO-CTA-ALEJO-split_fv4.mp4, CUERPO+CTANOCHE-SUBTITULOS-1(4).mp4); (b) todo medio de un PROYECTO de cuerpo = carpeta con
    «cuerpo» en el nombre que el motor editó (_edicion.json o edit/: FOUNDER/FOUNDER-CUERPO-*, EdicionClaude/ct_FOUNDER-CUERPO-*_ad1);
    (c) en FINAL CLAUDE, todo medio bajo una carpeta con «cuerpo». NO lo es el CRUDO (una carpeta *CRUDOS en la ruta: «prefiero que
    elimines el crudo», 03-11) ni una carpeta de b-roll generado que sólo se llama CUERPO (H40/CUERPO/: el motor no la editó)."""
    q = Path(os.path.abspath(str(p)))
    partes = [x.lower() for x in q.parts]
    if any(x.endswith("crudos") for x in partes[:-1]):
        return False
    if "cuerpo" in partes[-1]:
        return True
    if "final claude" in partes[:-1] and any("cuerpo" in x for x in partes[partes.index("final claude") + 1:-1]):
        return True
    return any("cuerpo" in x and _es_proyecto(str(d)) for x, d in zip(reversed(partes[:-1]), q.parents))


MATERIAL_MOTIVO = "{}: jamás se elimina (Leandro 04-11: «también guarda las cards, inserts y clips b-rolls»)"
_VIDEO = (".mp4", ".mov", ".webm", ".mkv", ".m4v")
# renders del motor que sólo NOMBRAN al b-roll/insert (el a-roll con el b-roll/insert ya puesto o sin él): se rehacen con el plan
_COMPUESTO = re.compile(r"prebroll|broll_base|(con|sin)_?(insert|broll)|nosubs", re.I)
# salida de Google Flow: Hand_turning_knob_20261017174222.mp4 · la vieja de 12 cifras (…_202608282312.mp4, todo el BANCO) ·
# la de 8 hex (Orbiting_particles_in_brain_9af3d802.mp4; ésta va contra el nombre ORIGINAL: empieza con mayúscula)
_FLOW = re.compile(r"_\d{12}(\d{2})?(\s*\(\d+\))?\.(mp4|mov)$", re.I)
_FLOW_HEX = re.compile(r"^[A-Z][A-Za-z0-9]*(_[^_\s]+)+_[0-9a-f]{8}(\s*\(\d+\))?\.(mp4|mov)$")
_STOCK = re.compile(r"(pexels|mixkit)_\d+", re.I)
_IMG = (".png", ".jpg", ".jpeg", ".webp")


def es_material_guardado(p):
    """Leandro 04-11: «también guarda las cards, inserts y clips b-rolls». -> "CARD" | "INSERT" | "CLIP B-ROLL" | None.
    CARD = carpeta con «card» (cards/, cards_v1/, hookcards/, pip/cards_real/), nombre que empieza con «card», o imagen
    _card*.png / con «comentario» (la card de comentario, comments/, R51 Escribir_comentario_…jpeg). INSERT = «insert» en
    el nombre o en una carpeta (c1/inserts/, edit/_insert_oido.mp4 y su placa). CLIP B-ROLL = video en una carpeta b-roll/broll/brolls
    (también -CRUDOS/BROLL/, edit/_broll_extra/) o _stock/stock, o con nombre de Flow (`_AAAAMMDDhhmm[ss].mp4`, `Titulo_<8 hex>.mp4`), de stock
    (pexels_/mixkit_<id>) o con «broll». NO lo es el render compuesto que sólo los nombra (av_nosubs_prebroll, _sonido_broll_base,
    _con_insert, base_sin_insert, ad4-sin-insert): es el a-roll, se rehace con el plan. Ante la duda, guarda."""
    q = Path(os.path.abspath(str(p)))
    partes = [x.lower() for x in q.parts]
    nom, dirs = partes[-1], partes[:-1]
    if _COMPUESTO.search(nom.replace("-", "_")):
        return None
    if (nom.startswith("card") or any("card" in d for d in dirs)
            or (q.suffix.lower() in _IMG and (nom.startswith("_card") or "comentario" in nom))):   # 04-11: edit/_card.png se fue a la Papelera
        return "CARD"
    if "insert" in nom or any("insert" in d for d in dirs):
        return "INSERT"
    if q.suffix.lower() in _VIDEO and ("broll" in nom or "b-roll" in nom or _FLOW.search(nom) or _FLOW_HEX.match(q.name)
                                       or _STOCK.match(nom)
                                       or any(re.search(r"b-?rolls?", d) or re.fullmatch(r"_?stock\d*", d) for d in dirs)):
        return "CLIP B-ROLL"
    return None


def motivo_siempre(p):
    """Motivo si `p` NO se elimina nunca, con o sin copia en Drive (cuerpo editado · card · insert · clip b-roll), si no None."""
    if es_cuerpo_editado(p):
        return CUERPO_MOTIVO
    t = es_material_guardado(p)
    return MATERIAL_MOTIVO.format(t) if t else None


class _Protegidos(dict):
    """{ruta: motivo} que además responde por TODO cuerpo editado, card, insert y clip b-roll aunque nadie lo cite (`in`, `[]`, `.get`):
    así ninguna herramienta que lea protegidos() (archivar_tandas, liberar_disco --intermedios, liberar_tandas) puede mandarlo a la
    Papelera ni borrarlo."""

    def __contains__(self, k):
        return dict.__contains__(self, k) or motivo_siempre(k) is not None

    def __missing__(self, k):
        m = motivo_siempre(k)
        if m:
            return m
        raise KeyError(k)

    def get(self, k, default=None):
        return self[k] if k in self else default


def protegidos(excluir=None):
    """Medios que NO se borran: (0) los CUERPOS EDITADOS y las CARDS, INSERTS y CLIPS B-ROLL, siempre (`motivo_siempre`, Leandro 04-11); (1) citados en
    scripts/**/*.py, reglas/*.md, RECURSOS-EDICION.md, agents y skills (p. ej. las endcards recicladas `R68/ad7/animar_endcard_*.mp4`);
    (2) citados por los _edicion/cards/job/compose.json de OTRAS tandas (una abierta sigue usando música/endcard/insert de una
    cerrada); (3) `protegidos_extra` de liberar_disco.json. El índice del banco (_INDICE_*.json) sólo referencia rutas del banco (el
    banco COPIA los b-roll de las tandas: armar_publicar_banco.py), no apunta a tandas.
    Se calcula en CADA corrida. -> {ruta: motivo} (un cuerpo editado responde aunque no esté en la lista)"""
    out = _Protegidos(_fuentes_fijas())
    for t in tandas_cerradas():
        if excluir is not None and t.resolve() == Path(excluir).resolve():
            continue
        for p, why in _citas_de_tanda(t).items():
            out.setdefault(p, why)
    return out


def _fuentes_fijas_llenar(out):
    fuentes = list((RAIZ / "scripts").rglob("*.py")) + list((RAIZ / "reglas").glob("*.md")) + list((RAIZ / ".claude" / "agents").glob("*.md"))
    fuentes += [DL / "RECURSOS-EDICION.md"] + list((Path.home() / ".claude" / "skills").rglob("*.md")) + list((Path.home() / ".claude" / "skills").rglob("*.py"))
    for f in fuentes:
        if f.name.startswith("test_") or f.name in ("liberar_tandas.py", "liberar_disco.py"):
            continue          # ejemplos de prueba y este mismo módulo no cuentan como fuentes
        try:
            t = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for ref in _refs_de(t):
            for p in _resolver_ref(ref):
                out.setdefault(p, "citado en " + f.name)
    for g in decisiones.valor("liberar_disco", "protegidos_extra"):
        for p in _resolver_ref(g):
            out.setdefault(p, "protegidos_extra (liberar_disco.json)")


def huella():
    """Huella de broll_reuso_founder: hash de (clip -> usos) + conteos. Si cambia, algo que el gate lee cambió."""
    import broll_reuso_founder as B
    uso = B.reunir()
    filas = sorted((st, tuple(sorted(map(str, v)))) for st, v in uso.items())
    return {"hash": hashlib.sha256(json.dumps(filas, ensure_ascii=False).encode()).hexdigest()[:16], "clips": len(uso),
            "usos": sum(len(v) for v in uso.values()), "exentos": len(B.exentos()), "reusos": len(B.REP)}


def tandas_cerradas():
    pat = re.compile(decisiones.valor("liberar_disco", "patron_tanda"), re.I)
    c = [d for d in DL.iterdir() if d.is_dir() and pat.match(d.name)]
    f = DL / "FOUNDER"
    if f.is_dir():
        c += [d for d in f.iterdir() if d.is_dir() and pat.match(d.name)]
    return sorted(c)


def resolver_tanda(x):
    p = Path(x)
    if p.is_absolute() and p.is_dir():
        c = p
    else:
        sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
        import tanda_nombre as TN
        c = TN.dl_dir(x)
    c = c.resolve()
    if not c.is_dir():
        sys.exit(f"!! no encuentro la tanda «{x}»")
    try:
        c.relative_to(DL.resolve())
    except ValueError:
        sys.exit(f"!! {c} no está dentro de {DL}: no se borra nada fuera de Downloads")
    if c == DL.resolve() or c.name.lower() in {n.lower() for n in decisiones.valor("liberar_disco", "carpetas_nunca")}:
        sys.exit(f"!! {c.name} no es una tanda")
    return c


def partir(c):
    """-> (a_borrar, protegidos[(ruta, bytes, motivo)]) de los medios de la tanda."""
    P = protegidos(excluir=c)
    borrar, prot = [], []
    for p, s in medios(c):
        k = str(Path(p).resolve())
        (prot.append((p, s, P[k])) if k in P else borrar.append((p, s)))
    return borrar, prot


def seco(carpetas):
    tot = tp = 0
    nprot = 0
    for c in carpetas:
        b, pr = partir(c)
        s, sp = sum(x for _, x in b), sum(x for _, x, _ in pr)
        tot += s
        tp += sp
        nprot += len(pr)
        print(f"  {c.name:42} {len(b):5} medios  {s / GB:7.2f} GB" + (f"   | PROTEGIDOS {len(pr)} ({sp / GB:.2f} GB)" if pr else ""))
    print(f"TOTAL que liberaría: {tot / GB:.2f} GB en {len(carpetas)} tandas (no se borró nada)")
    print(f"PROTEGIDOS (no se tocan): {nprot} archivos, {tp / GB:.2f} GB")
    return tot


def aplicar(a):
    if "--seco" in a:
        if "--todas" in a:
            seco(tandas_cerradas())
        elif "--tanda" in a:
            seco([resolver_tanda(a[a.index("--tanda") + 1])])
        else:
            sys.exit("!! --seco necesita --tanda <carpeta> o --todas")
        return 0
    if "--tanda" not in a:
        sys.exit("!! falta --tanda <carpeta> (una tanda por corrida)")
    c = resolver_tanda(a[a.index("--tanda") + 1])
    m, pr = partir(c)
    print(f"tanda {c.name}: {len(m)} medios a borrar, {sum(s for _, s in m) / GB:.2f} GB · PROTEGIDOS (se quedan): {len(pr)}")
    for p, s, why in pr[:15]:
        print(f"   protegido: {Path(p).name} — {why}")
    if "--ok-leandro" not in a:
        print("sin --ok-leandro: NO se borra (es el OK explícito de Leandro por tanda). Fue un ensayo.")
        return 0
    antes = huella()
    print("control broll_reuso_founder ANTES:", antes)
    por_sub = {}
    for p, s in m:
        rel = Path(p).relative_to(c).parts
        por_sub.setdefault(rel[0] if len(rel) > 1 else ".", []).append((p, s))
    lib = 0
    for sub, items in sorted(por_sub.items()):
        for p, s in items:
            try:
                os.remove(p)
                lib += s
            except OSError as e:
                print(f"   (no pude borrar {p}: {e})")
        ahora = huella()
        if ahora != antes:
            print(f"!! FRENO: tras borrar los medios de «{sub}» la huella de broll_reuso_founder cambió:\n   antes {antes}\n   ahora {ahora}")
            print(f"   liberado hasta acá {lib / GB:.2f} GB. Los medios ya borrados no vuelven (bajar del Drive).")
            return 3
    print("control broll_reuso_founder DESPUÉS: igual (mismos números)")
    print(f"liberado {lib / GB:.2f} GB de {c.name}; queda el texto")
    return 0
