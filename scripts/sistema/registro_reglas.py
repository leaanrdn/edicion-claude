# -*- coding: utf-8 -*-
"""registro_reglas.py — REGISTRO MAESTRO de reglas (24-11, auditoría y purga; Leandro).

    python scripts/sistema/registro_reglas.py            # arma analisis/REGISTRO-REGLAS.md + .json
    python scripts/sistema/registro_reglas.py --resumen  # sólo la tabla por capa (no escribe)

Por qué existe: las reglas viven copiadas en hasta 5 lugares (`asentar_regla.py`: recordatorio, skill, CLAUDE.md,
reglas/, IMPREVISTOS) + memoria; cuando una nueva PISA a otra, las copias viejas quedan vivas («cosas cruzadas»).
Este script junta TODAS las unidades de regla en una tabla (fuente de verdad de la auditoría; NO se carga en cada
paso) y marca, sin modelo (0 tokens):
  · DUPLICADA      — el mismo texto (parecido por palabras raras) en 2+ lugares
  · PISADA VIVA?   — una regla más nueva dice «pisa» y hay otra más vieja y parecida sin marca de pisada
  · SIN MOTIVO     — no dice por qué existe (Why/porque/medido/causa…)
  · SIN PRIORIDAD  — no dice contra qué gana (pisa/manda sobre/prioridad…); la cantidad de ⛔ es sólo el tono
Las banderas son CANDIDATAS: la Fase 2 (agentes por capa) las confirma; la Fase 3 las pregunta a Leandro.
Reusa: lugares de `scripts/verificar/consistencia_reglas.py` · forma JSON de `scripts/sistema/asentar_regla.py`.
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
HOME = Path.home()
MEMORIA = HOME / ".claude/projects/c--Users-user-Downloads-EdicionClaude/memory"
SKILLS = HOME / ".claude/skills"
SALIDA_MD = RAIZ / "analisis/REGISTRO-REGLAS.md"
SALIDA_JSON = RAIZ / "analisis/REGISTRO-REGLAS.json"

MIN_CAR = 40
RE_FECHA = re.compile(r"\b(\d{1,2})-(\d{1,2})\b(?!-)|\b20\d\d-(\d\d)-(\d\d)\b")
RE_PISA = re.compile(r"(?i)\bpisa\b|\bpisan\b|\breemplaza\b|\bderoga\b")
RE_PISADO = re.compile(r"(?i)\bpisad[oa]s?\b|~~|\bya no\b|\bderogad|\bARCHIVAD|\bhist[oó]rico\b|\bantes\b.*\bahora\b")
RE_MOTIVO = re.compile(r"(?i)\*\*why:\*\*|\bporque\b|por qu[eé]|\bmotivo\b|\bmedido\b|\bcausa\b|\bpara que\b|"
                       r"\bya que\b|\bsi no\b|\bcost[oó]\b|\brompe\b|\bevita\b|\bpor eso\b")
RE_PRIORIDAD = re.compile(r"(?i)\bpisa\b|\bmanda sobre\b|\bgana\b|\bprioridad\b|\bprevalece\b|\bsalvo\b|"
                          r"\bexcepci[oó]n\b|\bsobre todo\b|\bpor encima\b|\bantes que\b|\bm[aá]s que\b")
STOP = set("para como pero esta este esto estos estas sobre entre desde hasta cuando donde porque cada todo toda "
           "todos todas tiene tienen solo sólo nunca siempre mismo misma otra otro otros otras hace hacer ahora "
           "leandro regla reglas antes despues después video videos tanda pieza piezas".split())


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ ]+", " ", t)


def tokens(t):
    return {w for w in norm(t).split() if len(w) >= 4 and w not in STOP and not w.isdigit()}


def fecha_clave(t):
    """Primera fecha del texto → (mes, día) para ordenar; None si no hay."""
    for m in RE_FECHA.finditer(t):
        if m.group(3):
            mes, dia = int(m.group(3)), int(m.group(4))
        else:
            dia, mes = int(m.group(1)), int(m.group(2))
        if 1 <= dia <= 31 and 1 <= mes <= 12:
            return (mes, dia)
    return None


def unidades_md(path, capa, tema=None):
    """Viñetas y párrafos de un .md → unidades (salta títulos, separadores de tabla y bloques de código)."""
    out, seccion, actual, en_codigo = [], "", None, False
    try:
        lineas = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return out

    def cerrar():
        if actual and len(actual["texto"]) >= MIN_CAR:
            out.append(actual)

    for n, ln in enumerate(lineas, 1):
        s = ln.strip()
        if s.startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo:
            continue
        if s.startswith("#"):
            cerrar(); actual = None
            seccion = s.lstrip("#").strip()[:90]
            continue
        if not s or re.fullmatch(r"\|?[\s:|-]+\|?", s) or s == "---":
            cerrar(); actual = None
            continue
        nueva = bool(re.match(r"([-*]|\d+[.)])\s", s)) or s.startswith("|") or actual is None
        if nueva:
            cerrar()
            actual = {"capa": capa, "lugar": f"{path.as_posix()}:{n}", "seccion": seccion,
                      "tema": tema or path.stem, "texto": s}
        else:
            actual["texto"] += " " + s
    cerrar()
    return out


def recolectar():
    u = []
    u += unidades_md(RAIZ / "CLAUDE.md", "CLAUDE.md", "indice")
    for p in sorted((RAIZ / "reglas").glob("*.md")):
        if not p.name.startswith("_"):
            u += unidades_md(p, "reglas/")
    for p in sorted((RAIZ / "scripts/sistema").glob("*.json")) + sorted((RAIZ / "scripts/sistema/_reglas").glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        texto = d.get("reglas_texto") or d.get("recordatorio") or d.get("linea_claude") or ""
        if len(texto) >= MIN_CAR:
            u.append({"capa": "asentadas(json)", "lugar": p.relative_to(RAIZ).as_posix(),
                      "seccion": d.get("reglas_seccion", ""), "tema": Path(d.get("reglas_archivo", "?")).stem,
                      "texto": f"({d.get('fecha', '')}) {texto}"})
    rec = RAIZ / ".claude/hooks/reglas_recientes.md"
    for x in unidades_md(rec, "recordatorio", "recordatorio"):
        u.append(x)
    for p in sorted(MEMORIA.glob("*.md")):
        if p.name == "MEMORY.md":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        desc = re.search(r"(?m)^description:\s*(.+)$", txt)
        tipo = re.search(r"(?m)^\s*type:\s*(\w+)", txt)
        cuerpo = re.sub(r"(?s)^---.*?---", "", txt, count=1).strip()
        u.append({"capa": "memoria", "lugar": p.as_posix(), "seccion": tipo.group(1) if tipo else "?",
                  "tema": p.stem, "texto": ((desc.group(1) + " · ") if desc else "") + re.sub(r"\s+", " ", cuerpo)[:1500]})
    for p in sorted(SKILLS.glob("*/SKILL.md")):
        txt = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"(?ms)^## Correcciones recientes\s*$(.*?)(?=^## |\Z)", txt)
        if not m:
            continue
        tmp = RAIZ / "_tmp_ignorar"  # sólo para la etiqueta de lugar
        for i, ln in enumerate(m.group(1).splitlines()):
            s = ln.strip()
            if s.startswith(("-", "*")) and len(s) >= MIN_CAR:
                u.append({"capa": "skills", "lugar": f"{p.as_posix()}#correcciones-{i}", "seccion": "Correcciones recientes",
                          "tema": p.parent.name, "texto": s})
    for i, x in enumerate(u):
        t = x["texto"]
        x["id"] = i
        f = fecha_clave(t)
        x["fecha"] = f"{f[1]:02d}-{f[0]:02d}" if f else ""
        x["_f"] = f
        x["pisa"] = bool(RE_PISA.search(t))
        x["pisada"] = bool(RE_PISADO.search(t))
        x["motivo"] = bool(RE_MOTIVO.search(t))
        x["prioridad"] = bool(RE_PRIORIDAD.search(t))
        x["tono"] = t.count("⛔")
        x["_tok"] = tokens(t)
    return u


def similares(u, umbral=0.5, df_max=40, min_comun=4):
    """Pares parecidos por palabras RARAS (índice invertido; evita n²)."""
    df = defaultdict(list)
    for x in u:
        for w in x["_tok"]:
            df[w].append(x["id"])
    comunes = defaultdict(int)
    for w, ids in df.items():
        if 2 <= len(ids) <= df_max:
            for i in range(len(ids)):
                for j in range(i + 1, len(ids)):
                    comunes[(ids[i], ids[j])] += 1
    pares = []
    for (a, b), c in comunes.items():
        if c < min_comun:
            continue
        A, B = u[a]["_tok"], u[b]["_tok"]
        jac = len(A & B) / max(1, len(A | B))
        if jac >= umbral:
            pares.append((a, b, round(jac, 2)))
    return pares


def tamanos():
    def kb(paths):
        return round(sum(p.stat().st_size for p in paths if p.exists()) / 1024, 1)
    return {
        "CLAUDE.md": kb([RAIZ / "CLAUDE.md"]),
        "reglas/": kb([p for p in (RAIZ / "reglas").glob("*.md")]),
        "IMPREVISTOS.md": kb([RAIZ / "IMPREVISTOS.md"]),
        "recordatorio": kb([RAIZ / ".claude/hooks/reglas_recientes.md"]),
        "memoria": kb(list(MEMORIA.glob("*.md"))),
        "MEMORY.md": kb([MEMORIA / "MEMORY.md"]),
        "skills (SKILL.md)": kb(list(SKILLS.glob("*/SKILL.md"))),
    }


def corto(t, n=170):
    t = re.sub(r"\s+", " ", t)
    return t if len(t) <= n else t[:n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--resumen", action="store_true")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    u = recolectar()
    pares_flojos = similares(u, umbral=0.25, min_comun=3)  # una regla que pisa dice OTRA cosa: se parece menos
    pares = [p for p in pares_flojos if p[2] >= 0.5]
    dup_de = defaultdict(set)
    for x, y, _ in pares:
        if u[x]["capa"] != u[y]["capa"] or u[x]["lugar"].split(":")[0] != u[y]["lugar"].split(":")[0]:
            dup_de[x].add(y); dup_de[y].add(x)
    # PISADA VIVA? = par parecido donde la más nueva dice «pisa» y la más vieja no está marcada como pisada
    vivas = []
    for x, y, j in pares_flojos:
        A, B = u[x], u[y]
        if not (A["_f"] and B["_f"]) or A["_f"] == B["_f"]:
            continue
        nueva, vieja = (A, B) if A["_f"] > B["_f"] else (B, A)
        if nueva["pisa"] and not vieja["pisada"] and not vieja["pisa"]:
            vivas.append((nueva, vieja, j))

    por_capa = defaultdict(lambda: defaultdict(int))
    for x in u:
        c = por_capa[x["capa"]]
        c["unidades"] += 1
        c["sin motivo"] += not x["motivo"]
        c["sin prioridad"] += not x["prioridad"]
        c["duplicada"] += x["id"] in dup_de
        c["marcada pisada"] += x["pisada"]
    tam = tamanos()

    cols = ["unidades", "duplicada", "sin motivo", "sin prioridad", "marcada pisada"]
    tabla = ["| capa | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for capa, c in por_capa.items():
        tabla.append(f"| {capa} | " + " | ".join(str(c[k]) for k in cols) + " |")
    tot = {k: sum(c[k] for c in por_capa.values()) for k in cols}
    tabla.append("| **TOTAL** | " + " | ".join(f"**{tot[k]}**" for k in cols) + " |")
    print("\n".join(tabla))
    print(f"\npares parecidos: {len(pares)} · PISADAS VIVAS candidatas: {len(vivas)}")
    print("tamaños KB: " + " · ".join(f"{k} {v}" for k, v in tam.items()))
    if a.resumen:
        return 0

    md = ["# REGISTRO DE REGLAS — auditoría (generado)", "",
          "> `scripts/sistema/registro_reglas.py` · banderas CANDIDATAS por heurística local (0 tokens): la Fase 2 las",
          "> confirma, la Fase 3 se las pregunta a Leandro. Prioridad vigente (24-11): VELOCIDAD > TOKENS > NO FALLAR.", "",
          "## Por capa", "", *tabla, "",
          "## Tamaños (KB)", "", "| capa | KB |", "|---|---|", *[f"| {k} | {v} |" for k, v in tam.items()], "",
          f"## PISADAS VIVAS candidatas ({len(vivas)}) — la nueva dice «pisa», la vieja parecida no está marcada", "",
          "| jac | nueva (fecha · lugar) | vieja que sigue viva (fecha · lugar) |", "|---|---|---|"]
    for nueva, vieja, j in sorted(vivas, key=lambda t: -t[2])[:300]:
        md.append(f"| {j} | {nueva['fecha']} · `{Path(nueva['lugar']).name}` — {corto(nueva['texto'], 120)} | "
                  f"{vieja['fecha']} · `{Path(vieja['lugar']).name}` — {corto(vieja['texto'], 120)} |")
    md += ["", "## DUPLICADAS — misma regla en varios lugares (grupos más grandes primero)", ""]
    vistos, grupos = set(), []
    for i in sorted(dup_de, key=lambda k: -len(dup_de[k])):
        if i in vistos:
            continue
        g = {i} | dup_de[i]
        vistos |= g
        grupos.append(sorted(g))
    for g in grupos[:200]:
        md.append(f"- **{len(g)} lugares** — {corto(u[g[0]]['texto'], 150)}")
        for k in g[:8]:
            md.append(f"  - {u[k]['capa']} · `{u[k]['lugar']}` · {u[k]['fecha'] or 's/f'}")
    md += ["", f"Grupos de duplicadas: {len(grupos)} (se listan hasta 200; todo en el .json).", ""]
    SALIDA_MD.write_text("\n".join(md), encoding="utf-8")
    limpio = [{k: v for k, v in x.items() if not k.startswith("_")} | {"duplicada_de": sorted(dup_de.get(x["id"], []))}
              for x in u]
    SALIDA_JSON.write_text(json.dumps({"unidades": limpio,
                                       "pisadas_vivas": [{"nueva": n["id"], "vieja": v["id"], "jac": j} for n, v, j in vivas],
                                       "tamanos_kb": tam}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"→ {SALIDA_MD.relative_to(RAIZ)} · {SALIDA_JSON.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
