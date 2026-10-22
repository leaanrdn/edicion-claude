# -*- coding: utf-8 -*-
"""¿Cada plano de la REFERENCIA que pide material tiene un prompt/clip nuestro? (réplica plano a plano)

    python scripts/verificar/planos_vs_prompts.py <TANDA> [--hasta 70]

Por pieza del spec (`guiones/<TANDA>/_bloques-*.json`, campo `winner` = la referencia):
  · lee los planos del preflight (`Downloads/<TANDA>/_referencias/_preflight/<ref>.planos.txt`);
  · PIEZA A-ROLL: piden material los planos `mudo` (b-roll a pantalla completa) y los que traen algo
    ENCIMA del que habla («pantalla dividida», «insert», «recuadro»). Cada uno tiene que estar citado
    en la `nota` de una entrada de b-roll de la pieza (`broll` / `broll_files`) como «<ref> plano N»;
  · PIEZA VO SOBRE B-ROLL (existe `_raw/cN-planos.md`): TODOS los planos piden clip; cada plano tiene
    que caer dentro del tramo «ref a-b s» de algún `### ▸ Clip NN`.
Lo que se deja afuera a propósito se declara en la sección de la pieza del guión:
    PLANO FUERA: jj1 plano 13, 18 — la otorrino a pantalla completa: es nuestro a-roll
`--hasta S` (default 70 en a-roll): sólo los planos que EMPIEZAN antes de S — las referencias largas
(jj1, 5 min) se replican en su primer minuto; el resto es un plano largo del que habla.
Sale 1 si falta alguno. Nació el 01-10: R68-c1 llegó a edición sin los 4 planos del hook (3 splits +
1 insert) porque el doc decía «los genera Leandro» y ningún control contaba planos contra prompts.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import tanda_nombre as TN  # noqa: E402  (16-10) H29 nuevo / R76 viejo: la carpeta de Downloads y la de guiones salen del resolvedor
DIR_TANDA = {}   # `--dl <carpeta>` fuerza la de Downloads (ya no hace falta: la resuelve tanda_nombre)


def _dl(T):
    return DL / DIR_TANDA[T] if T in DIR_TANDA else TN.dl_dir(T)
ENCIMA = re.compile(r"pantalla dividida|insert|recuadro|superpuest", re.I)


def num(s):
    return float(s.replace(",", "."))


def _id(s):
    """Número de plano: «12» → 12 · «3b» → "3b" (plano compuesto de la auditoría)."""
    s = s.strip().lower()
    return int(s) if s.isdigit() else s


def _ids(s):
    """Todos los números de plano citados en un texto («plano 3b, 4 y 7» → {"3b", 4, 7})."""
    return {_id(z) for z in re.findall(r"\d+[a-z]?(?![a-z])", s.lower())}


def _orden(z):
    return (int(re.match(r"\d+", str(z)).group()), str(z))


def planos_de(T, ref):
    """[(n, t0, t1, modo, resto)] de la referencia. Fuente, en orden (03-10, R70/R71 no tienen preflight y el
    gate salía «sin preflight» = verde ciego): la AUDITORÍA (`_auditoria/<ref>.md`, manda) → el análisis del
    sistema (`_analisis/<ref>.json`, `analizar_referencias.py`) → el preflight viejo (`_preflight/<ref>.planos.txt`).
    `modo`: «mudo» para b-roll y placa, «habla» para a-roll."""
    R = _dl(T) / "_referencias"
    au = R / "_auditoria" / f"{ref}.md"
    if au.exists():
        out = []
        en_tabla = False
        for ln in au.read_text(encoding="utf-8").splitlines():
            # SÓLO la tabla de planos (la que tiene encabezado «| # | s | tipo |»): la auditoría trae otras
            # tablas con filas «| n | a-b |» (jj3: «5. Plano de referencia → nuestro plan» → 103 en vez de 55)
            if ln.startswith("|") and re.match(r"^\|\s*#\s*\|\s*s\s*\|\s*tipo\b", ln, re.I):
                en_tabla = True
                continue
            if en_tabla and not ln.startswith("|"):
                if out:
                    break
                continue
            # tipo = la celda ENTERA (03-10: jj4 dice «VIDEO (render cinematográfico…)»; con `\w+` sólo
            # entraban las filas de tipo de una palabra y de 47 se leía 1 → «26 clips» falso)
            # ✅ 04-10: también filas con número COMPUESTO («3b», jj1) y tiempos aproximados o con nota
            # («6,60-~7,10», «~7,2-9,10», «143,87-144,59 (0,7 s)»): jj3 leía 48 de 55. Las transiciones «(T1)» no son planos.
            m = re.match(r"^\|\s*(\d+[a-z]?)\s*\|\s*~?\s*([\d,.]+)\s*-\s*~?\s*([\d,.]+)[^|]*\|([^|]*)\|(.*)$", ln) \
                if en_tabla else None
            if m:
                out.append((_id(m.group(1)), num(m.group(2)), num(m.group(3)),
                            "habla" if re.match(r"\s*a-?roll\b", m.group(4), re.I) else "mudo", m.group(5)))
        if out:
            return out
    an = R / "_analisis" / f"{ref}.json"
    if an.exists():
        pl = json.loads(an.read_text(encoding="utf-8")).get("planos", [])
        return [(i + 1, float(p["t0"]), float(p["t1"]), "habla" if p.get("quien") == "aroll" else "mudo",
                 f"{p.get('composicion', '')} {p.get('desc', '')}") for i, p in enumerate(pl)]
    pf = R / "_preflight" / f"{ref}.planos.txt"
    if pf.exists():
        return [(int(k), float(t0), float(t1), modo, resto) for k, t0, t1, modo, resto in
                re.findall(r"^\s*(\d+)\.\s+([\d.]+)-\s*([\d.]+)\s+(\S+)\s+(.*(?:\n\s{6,}.*)?)$", pf.read_text(encoding="utf-8"), re.M)]
    return []


PALABRA = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+")


def clips_para_cubrir(T, ref, planos, seccion):
    """VO sobre b-roll (Leandro 03-10: «si el video de referencia b-roll tiene menos texto que el guión, es
    necesario implementar más planos que cubran el guión»). Nuestra VO = las líneas `[ETQ]` de la sección de la
    pieza; la de la ref = su transcripción (`_referencias/edit/transcripts/<ref>.json`). Nuestra VO dura lo que
    tardaría la voz de la ref en decirla (sus palabras/s) y se cubre al ritmo de corte de la ref (su largo medio
    de plano). → (clips necesarios, palabras nuestras, palabras ref, s de VO, s por plano) o None si no es más
    largo o se declaró `CLIPS DECLARADOS: cN`. Lo contrario (guión MÁS CORTO) es el DESCANSO VISUAL, otra regla."""
    if re.search(r"^CLIPS DECLARADOS:", seccion, re.M):
        return None
    nuestras = sum(len(PALABRA.findall(re.sub(r"`\[[^\]]*\]`", "", l)))
                   for l in seccion.splitlines() if l.startswith("`["))
    tj = _dl(T) / "_referencias" / "edit" / "transcripts" / f"{ref}.json"
    if not nuestras or not tj.exists() or not planos:
        return None
    w = [x for x in json.loads(tj.read_text(encoding="utf-8")).get("words", []) if PALABRA.search(x.get("word", x.get("text", "")))]
    if len(w) < 5:
        return None
    span = max(float(w[-1]["end"]) - float(w[0]["start"]), 1.0)
    if nuestras <= len(w) * 1.05:
        return None
    vo = nuestras / (len(w) / span)
    medio = (planos[-1][2] - planos[0][1]) / len(planos)
    import math
    return math.ceil(vo / medio), nuestras, len(w), vo, medio


def main():
    a = sys.argv[1:]
    hasta = 70.0
    if "--hasta" in a:
        i = a.index("--hasta")
        hasta = float(a[i + 1])
        del a[i:i + 2]
    if not a:
        print(__doc__)
        return 2
    T = a[0]
    if "--dl" in a:
        DIR_TANDA[T] = a[a.index("--dl") + 1]
    gdir = TN.guiones_dir(T)
    spec = next(iter(sorted(gdir.glob("_bloques-*.json"))), None)
    if spec is None:
        print(f"no encontré el spec en `{gdir}`")
        return 2
    sj = json.loads(spec.read_text(encoding="utf-8"))
    todos = list(sj.get("broll", []))
    for bf in sj.get("broll_files", []):
        if (spec.parent / bf).exists():
            todos += json.loads((spec.parent / bf).read_text(encoding="utf-8"))
    guion = next((p.read_text(encoding="utf-8") for p in sorted(gdir.glob("mentra-*.md"))
                  if "avatar-bloques" not in p.name and "PARTE 1" in p.read_text(encoding="utf-8")), "")
    faltan = avisos = cortos = 0
    for n, cr in sorted((sj.get("creativos") or {}).items(), key=lambda kv: int(kv[0])):
        ref = cr.get("winner")
        planos = planos_de(T, ref) if ref else []
        if not planos:
            print(f"c{n}: — sin referencia o sin planos medidos (auditoría, análisis ni preflight de `{ref}`)")
            avisos += 1
            continue
        sec = re.search(rf"^## {n} ·.*?$(.*?)(?=^## \d+ ·|\Z)", guion, re.S | re.M)
        fuera = set()
        for l in re.findall(r"^PLANO FUERA:(.*)$", sec.group(1) if sec else "", re.M):
            fuera |= _ids(l.split("—")[0].split("plano", 1)[-1])
        raw = gdir / "_raw" / f"c{n}-planos.md"
        if raw.exists():   # VO sobre b-roll: todo plano pide clip, se cruza por el tramo «ref a-b s»
            tramos = [(num(x), num(y)) for x, y in re.findall(r"ref\s+([\d,.]+)\s*-\s*([\d,.]+)\s*s", raw.read_text(encoding="utf-8"))]
            piden = planos
            nclips = len(re.findall(r"^### ▸ Clip", raw.read_text(encoding="utf-8"), re.M))
            pide = clips_para_cubrir(T, ref, planos, sec.group(1) if sec else "")
            if pide and nclips < pide[0]:
                print(f"c{n} ({ref}): ⚠ GUIÓN MÁS LARGO que la referencia ({pide[1]} vs {pide[2]} palabras, ~{pide[3]:.0f} s de VO) → "
                      f"hacen falta ≥ {pide[0]} clips al ritmo de la ref ({pide[4]:.1f} s por plano) y hay {nclips}: "
                      f"agregar {pide[0] - nclips} plano(s) que cubran el guión (o `CLIPS DECLARADOS: c{n} — motivo`)")
                cortos += 1
            if not tramos:   # raw sin «ref a-b s» por clip (formato viejo, R68-c3): sólo se puede comparar la CUENTA
                dif = len(planos) - nclips
                print(f"c{n} ({ref}): {len(planos)} planos · {nclips} clips · el raw no declara «ref a-b s» por clip → "
                      + ("cuenta OK" if dif <= 0 else f"⚠ {dif} plano(s) más que clips (no se puede decir cuáles: agregar «ref a-b s» a cada clip)"))
                avisos += dif > 0
                continue
            cubre = lambda p: any(min(p[2], y) - max(p[1], x) > 0.2 for x, y in tramos)   # se solapan >0,2 s
            tipo = f"VO · {len(tramos)} clip(s) con tramo de la ref"
        else:              # a-roll: piden material los mudos y los que traen algo encima
            piden = [p for p in planos if p[1] < hasta and (p[3] == "mudo" or ENCIMA.search(p[4]))]
            # ⛔ Por TIEMPO, no por número de plano: re-correr el preflight RENUMERA (jj6: la nota «plano 8 ·
            # 15,5-17,0 s» es hoy el plano 6). Cada entrada cubre UN plano: el que más solapa con su «a-b s».
            # Sin tiempo en la nota, vale el número citado («<ref> plano N»).
            citados = set()
            for b in todos:
                if not (b.get("id", "").startswith(f"c{n}-") or f"c{n} " in b.get("para", "")):
                    continue
                nota = b.get("nota", "")
                t = re.search(r"([\d]+(?:,\d+)?)\s*-\s*([\d]+(?:,\d+)?)\s*s\b", nota)
                if t:
                    x, y = num(t.group(1)), num(t.group(2))
                    mejor = max(planos, key=lambda p: min(p[2], y) - max(p[1], x))
                    if min(mejor[2], y) - max(mejor[1], x) > 0:
                        citados.add(mejor[0])
                        continue
                for m in re.finditer(rf"{ref}\s+planos?\s+((?:\d+[a-z]?(?![a-z])|[,\s-]|\by\b)+)", nota):
                    citados |= _ids(m.group(1))
            cubre = lambda p: p[0] in citados
            tipo = f"a-roll · planos cubiertos por las entradas (por tiempo): {sorted(citados, key=_orden) or '—'}"
        sin = [p for p in piden if not cubre(p) and p[0] not in fuera]
        print(f"c{n} ({ref}): {len(planos)} planos · piden material {len(piden)} · declarados fuera {len(fuera & {p[0] for p in piden})} · "
              f"SIN prompt {len(sin)}   [{tipo}]")
        for p in sin[:8]:
            print(f"   falta: plano {p[0]} · {p[1]:.1f}-{p[2]:.1f} s · {p[3]} · {' '.join(p[4].split())[:120]}")
        if len(sin) > 8:
            print(f"   … y {len(sin) - 8} más")
        faltan += len(sin)
    print("\n" + ("OK — cada plano de las referencias tiene su prompt o está declarado fuera" if not faltan else
                  f"{faltan} plano(s) sin prompt: agregar la entrada (citando «<ref> plano N» en la `nota`) o declarar "
                  "`PLANO FUERA: <ref> plano N — motivo` en la sección de la pieza"))
    if cortos:
        print(f"{cortos} pieza(s) VO con el guión más largo que la referencia y menos clips de los que lo cubren")
    return 1 if faltan or cortos else 0


if __name__ == "__main__":
    sys.exit(main())
