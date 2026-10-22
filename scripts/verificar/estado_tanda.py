# -*- coding: utf-8 -*-
"""Genera `<TANDA>/_ESTADO.md`: TODO lo que hace falta para retomar la tanda sin la sesión.

    python scripts/verificar/estado_tanda.py R64
    python scripts/verificar/estado_tanda.py R64 --cerro c3   # además avisa si conviene cortar

⛔ PARA QUÉ. Una sesión larga es cara: el contexto medio fue 526k tokens y **el 89 % es historia
acumulada**. Cortar en la frontera de una pieza la abarata 3,5×. Pero cortar pierde lo que sólo
vivía en la conversación, y eso tiene tres capas — las tres van acá:

  1. LO DERIVABLE     guión, producción, avatares, jobs, entregables → se LEE del disco
  2. LAS INDICACIONES lo que pidió Leandro para esta renovación → se ESCRIBE a mano
  3. LO VOLÁTIL       parches a mano · qué está bloqueado · **qué ya descarté** → a mano

⭐ La capa 3 es la que ningún resumen automático guarda, y la más cara de reconstruir: sin el
«ya probé X y no era», la sesión siguiente repite el diagnóstico fallido.

⛔ LAS SECCIONES A MANO SE PRESERVAN entre corridas: van entre marcas `<!-- MANUAL:inicio -->` y
`<!-- MANUAL:fin -->`, y el script las copia tal cual. Regenerar sin eso borraría justo lo que no
se puede recuperar.
"""
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _ruta import tanda as ruta_tanda  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path.home() / "Downloads" / "EdicionClaude"
FINAL = Path.home() / "Downloads" / "FINAL CLAUDE"
MARCA_INI, MARCA_FIN = "<!-- MANUAL:inicio -->", "<!-- MANUAL:fin -->"

PLANTILLA_MANUAL = """## Lo que NO está en el disco

### Indicaciones de edición de ESTA renovación
_Lo que pidió Leandro y no se deduce del disco. Se mantiene a mano._

- (vacío)

### Parches a mano
_⚠ Lo que NO se puede regenerar sin perderlo._

- (vacío)

### Ya descartado
_Lo que probé y NO era la causa. Es lo más caro de reconstruir: sin esto la sesión siguiente
repite el diagnóstico fallido._

- (vacío)

### Sin verificar
_Quedó verde pero no se volvió a chequear._

- (vacío)
"""


def dur(p):
    if not p.exists():
        return None
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", str(p)],
                       capture_output=True, text=True).stdout.strip()
    try:
        return float(o)
    except ValueError:
        return None


def edicion_a_replicar(nom_tanda):
    """Qué hace la REFERENCIA de cada pieza, que es lo que hay que replicar.

    ⛔ Leandro, 2026-09-23: *«también se debe guardar la edición a replicar del video de la
    referencia»*. Sin esto, al retomar una tanda se sabe qué bloques hay y qué falta, pero no
    **qué tiene que parecer la pieza** — que es el trabajo de edición en sí.

    Sale de `analisis/<TANDA>-BROLL-Y-ENCUADRE.md`, que ya lo tiene medido plano por plano; acá
    va la forma corta (referencia · largo · cuántos tramos · cuántos ya colocados · qué NO se
    copia) y el puntero. El detalle no se duplica: se duplicaría y se desincronizaría.
    """
    doc = next((REPO / "analisis").glob("*BROLL-Y-ENCUADRE.md"), None)
    if not doc:
        return {}, None
    txt = doc.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(rf"^### {re.escape(nom_tanda)} · (\w+) — (.+)$", txt, re.M):
        pieza, cab = m.group(1), m.group(2)
        cuerpo = txt[m.end():]
        sig = re.search(r"^### ", cuerpo, re.M)
        if sig:
            cuerpo = cuerpo[:sig.start()]
        # ⚠ las filas de datos son las que van DESPUÉS del separador `|---|`; filtrar el
        # encabezado por su contenido falla (`| # |` se caza, `| t |` no) y el conteo sale +1.
        filas, visto_sep = [], False
        for l in cuerpo.split("\n"):
            if not l.startswith("|"):
                continue
            if set(l) <= set("|-: "):
                visto_sep = True
                continue
            if visto_sep:
                filas.append(l)
        out[pieza] = {
            "cab": re.sub(r"\s+", " ", cab).strip(),
            "planos": len(filas),
            "puestos": sum(1 for l in filas if "✅" in l),
            "no_copia": [re.sub(r"\s+", " ", l.split("|")[-2]).strip()[:88]
                         for l in filas if "⛔" in l],
        }
    return out, doc


def bloque_veo(doc, n, etiqueta):
    """El bloque Veo LITERAL de `<pieza n>` / `[etiqueta]`, del doc que generó `armar_bloques.py`.

    ⛔ Leandro, 2026-09-23: *«siempre cuando falta un clip, colocar inmediatamente el bloque veo
    tal cual para copiar y pegar»*. Decir «falta un clip» obliga a averiguar cuál y a abrir el
    doc: el pedido de regeneración tiene que quedar a un copiar-pegar de distancia.
    """
    if not (doc and doc.exists()):
        return None, None
    txt = doc.read_text(encoding="utf-8")
    m = re.search(rf"^## {n} · .*$", txt, re.M)
    if not m:
        return None, None
    cuerpo = txt[m.end():]
    sig = re.search(r"^## \d+ · ", cuerpo, re.M)
    if sig:
        cuerpo = cuerpo[:sig.start()]
    b = re.search(rf"(?:▸ \*\*a-roll: ([^*]+)\*\*\s*\n)?"
                  rf"\*\*\[{re.escape(etiqueta)}\]\*\*\s*`([^`]+)`", cuerpo)
    if not b:
        return None, None
    return b.group(2).strip(), (b.group(1) or "").strip() or None


def manual_previo(dst):
    """Rescata las secciones escritas a mano de la corrida anterior."""
    if not dst.exists():
        return PLANTILLA_MANUAL
    t = dst.read_text(encoding="utf-8")
    if MARCA_INI in t and MARCA_FIN in t:
        return t.split(MARCA_INI, 1)[1].split(MARCA_FIN, 1)[0].strip("\n")
    return PLANTILLA_MANUAL


def main(nom, cerro=None):
    T = ruta_tanda(nom)
    if not T.exists():
        sys.exit(f"!! no existe {T}")
    piezas = sorted((d.name for d in T.iterdir()
                     if d.is_dir() and re.fullmatch(r"(ad|c)\d+[A-Z]*", d.name)),
                    key=lambda s: (int(re.search(r"\d+", s).group()), s))

    cfg = {}
    ce = T / "_edicion.json"
    if ce.exists():
        cfg = json.loads(ce.read_text(encoding="utf-8"))
    guion_rel = (cfg.get("_default") or {}).get("guion", "")
    guion = REPO / guion_rel if guion_rel else None

    # --- guión: matriz + declaraciones por pieza ------------------------------------------------
    matriz, declara, titulos, bloques, etiquetas = [], {}, {}, {}, {}
    if guion and guion.exists():
        txt = guion.read_text(encoding="utf-8")
        for l in txt.split("\n"):
            if l.startswith("| ") and l.count("|") >= 6 and not set(l) <= set("|- "):
                matriz.append(l)
        for m in re.finditer(r"^## (\d+) · (.+)$", txt, re.M):
            n, tit = m.group(1), m.group(2)
            titulos[n] = tit
            cuerpo = txt[m.end():]
            cuerpo = cuerpo[:cuerpo.find("\n## ")] if "\n## " in cuerpo else cuerpo
            d = [x.strip() for x in re.findall(
                r"^((?:LISTA|LÉXICO|CONTEXTO|EXCEPCIÓN|CRITERIO|FRASE|YA|DIBUJO|CALCO)[^\n]*)",
                cuerpo, re.M)]
            declara[n] = d
            # ⛔ LA PRIMERA CUENTA DE LA CASA: bloques del guión contra takes del job. Si el job
            # tiene MENOS, falta un clip — y eso deja el gate de orden en rojo con TODOS los takes
            # corridos un lugar, que no es un error de orden sino el hueco. Es derivable del
            # disco, así que va acá y no depende de que alguien se acuerde.
            # etiqueta + texto de cada bloque, para saber CUÁL falta (no sólo cuántos)
            etiquetas[n] = re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", cuerpo, re.M)
            bloques[n] = len(etiquetas[n])

    # --- producción: avatar por pieza -----------------------------------------------------------
    prod = {}
    spec = next((REPO / "guiones" / Path(guion_rel).parent.name).glob("_bloques-*.json"), None) \
        if guion_rel else None
    if spec and spec.exists():
        js = json.loads(spec.read_text(encoding="utf-8"))
        for k, c in (js.get("creativos") or js).items():
            if isinstance(c, dict) and c.get("imagen"):
                prod[str(k)] = c

    L = [f"# {T.name} — ESTADO DE LA RENOVACIÓN",
         "",
         f"_Generado por `scripts/verificar/estado_tanda.py` el "
         f"{datetime.now():%Y-%m-%d %H:%M}. Lo de arriba se LEE del disco; lo de abajo de la "
         f"marca MANUAL se mantiene a mano y **no se pisa**._", ""]

    if guion:
        L += [f"**Guión:** `{guion_rel}`",
              f"**Spec de bloques:** `{spec.relative_to(REPO) if spec else '—'}`",
              f"**Config de edición:** `{T.name}/_edicion.json`", ""]

    if matriz:
        L += ["## La matriz del día", ""] + matriz + [""]

    # --- tabla de estado por pieza --------------------------------------------------------------
    L += ["## Por pieza", "",
          "| pieza | formato · referencia | avatar | música | bloques / takes | entregable | estado |",
          "|---|---|---|---|---|---|---|"]
    doc_bloques = next(guion.parent.glob("*-avatar-bloques.md"), None) if guion else None
    pend, faltan, faltan_det = [], {}, {}

    def _n(s):
        return re.sub(r"[^a-z0-9]", "", str(s).lower())

    for p in piezas:
        n = re.search(r"\d+", p).group()
        E = T / p / "edit"
        job = E / "job.json"
        jd = json.loads(job.read_text(encoding="utf-8")) if job.exists() else {}
        ntk = len(jd.get("takes", []))
        nbl = bloques.get(n, 0)
        # ⛔ CUÁL falta, no sólo cuántos: se compara el texto del bloque contra el `g` de cada take
        if nbl and ntk and ntk < nbl:
            dichos = [_n(t.get("g", "")) for t in jd.get("takes", [])]
            det = []
            for et, tx in etiquetas.get(n, []):
                k = _n(tx)
                if not any(k[:60] and k[:60] in d for d in dichos):
                    veo, img = bloque_veo(doc_bloques, n, et)
                    det.append((et, veo or f"(no encontré el bloque «{et}» en el doc)", img))
            if det:
                faltan_det[p] = det
        ent = FINAL / f"{T.name}-{(cfg.get(p) or {}).get('pieza', p)}.mp4"   # "pieza" de _edicion.json (ad1→c1)
        d = dur(ent)
        pr = prod.get(n, {})
        av = f"{pr.get('imagen','—')} · {pr.get('genero','')} {pr.get('edad','')}".strip()
        mus = Path(str(jd.get("music", "—"))).stem[:20]
        tit = titulos.get(n, "")
        if nbl and ntk and ntk < nbl:
            est = f"⛔ **faltan {nbl-ntk} clip(s)**"
            faltan[p] = nbl - ntk
            pend.append(p)
        elif d:
            est = "✅ entregada"
        elif ntk:
            est = "build pendiente"; pend.append(p)
        else:
            est = "sin job"; pend.append(p)
        L.append(f"| **{p}** | {tit[:38]} | {av} | {mus} | {nbl} / {ntk} | "
                 f"{f'{d:.1f} s' if d else '—'} | {est} |")
    L.append("")
    if faltan:
        L += ["⛔ **Las piezas con clips faltantes NO se entregan**: el gate de orden queda en rojo "
              "con todos los takes corridos un lugar — no es un error de orden, es el hueco. "
              "Hay que **pedir el clip**, no taparlo con otro (`IMPREVISTOS.md` §3).", ""]
        # ⛔ Y EL BLOQUE VEO VA ACÁ, LITERAL, PARA COPIAR Y PEGAR (Leandro, 2026-09-23). Decir
        # «falta un clip» obliga a ir a buscar cuál y a abrir el doc de bloques; el pedido de
        # regeneración tiene que estar a un copiar-pegar de distancia.
        L += ["## ⛔ CLIPS QUE FALTAN — bloques Veo para regenerar", ""]
        for p, blks in faltan_det.items():
            L.append(f"### {p}")
            for et, veo, img in blks:
                L += [f"**[{et}]**" + (f"  ·  imagen **{img}**" if img else ""), "",
                      "```", veo, "```", ""]

    # --- la edición a replicar, de CADA video de referencia --------------------------------------
    rep, doc_rep = edicion_a_replicar(T.name)
    if rep:
        refs = T / "_referencias"
        L += ["## La edición a replicar — qué hace cada video de referencia", "",
              "_Lo que hay que hacer parecido. El detalle plano por plano está en el doc de "
              f"análisis: `{doc_rep.relative_to(REPO) if doc_rep else ''}`._"]
        if refs.is_dir():
            L += ["", f"📹 **Los videos:** `{T.name}/_referencias/` "
                      f"({len(list(refs.glob('*.mp4')))} archivos). ⛔ Estuvieron sólo en un "
                      "scratchpad hasta el 2026-09-23 — o sea a punto de perderse, con todo el "
                      "plan de replicación encima. No volver a dejarlos ahí."]
        L += ["",
              "| pieza | la referencia | planos de b-roll | puestos | qué NO se copia |",
              "|---|---|---|---|---|"]
        # ⚠ se listan TODAS las referencias de la tanda, no sólo las piezas que ya tienen clips:
        # cuando lleguen los de c4/c6/c7 el plan de edición ya tiene que estar acá.
        orden = sorted(rep, key=lambda s: (int(re.search(r"\d+", s).group()), s))
        for p in orden:
            r = rep[p]
            nc = f"{len(r['no_copia'])}" if r["no_copia"] else "—"
            sin_clips = "" if (T / p).is_dir() else "  _(sin clips todavía)_"
            L.append(f"| **{p}**{sin_clips} | {r['cab'][:62]} | {r['planos'] or '—'} | "
                     f"{r['puestos'] or '—'} | {nc} |")
        L.append("")
        detalle = [(p, rep[p]["no_copia"]) for p in orden if rep[p]["no_copia"]]
        if detalle:
            L += ["⛔ **Lo que la referencia hace y nosotros NO copiamos:**", ""]
            for p, xs in detalle:
                for x in xs:
                    L.append(f"- **{p}** — {x}")
            L.append("")

    # --- declaraciones del guión ----------------------------------------------------------------
    hay = {k: v for k, v in declara.items() if v}
    if hay:
        L += ["## Declaraciones del guión", "",
              "_Las que hacen pasar un gate: se imprimen en cada corrida y no se borran._", ""]
        for k in sorted(hay, key=int):
            L.append(f"- **{k}** — " + " · ".join(f"`{x[:70]}`" for x in hay[k]))
        L.append("")

    # --- notas de producción --------------------------------------------------------------------
    notas = {k: c.get("nota") for k, c in prod.items() if c.get("nota")}
    if notas:
        L += ["## Notas de producción", ""]
        for k in sorted(notas, key=int):
            L.append(f"- **{k}** — {notas[k]}")
        L.append("")

    # --- lo que el job tiene y no se ve en ningún lado -------------------------------------------
    L += ["## Config de cada job (lo que un rebuild necesita)", "",
          "| pieza | música | LUFS | aire | fin_por_guion · tail | b-roll | pausa |",
          "|---|---|---|---|---|---|---|"]
    for p in piezas:
        E = T / p / "edit"
        job, tlf = E / "job.json", E / "timeline.json"
        if not job.exists():
            continue
        jd = json.loads(job.read_text(encoding="utf-8"))
        tk = jd.get("takes", [])
        fpg = sum(1 for t in tk if t.get("fin_por_guion"))
        tails = sorted({t.get("tail") for t in tk if t.get("tail") is not None})
        pausa = "—"
        if tlf.exists():
            pz = json.loads(tlf.read_text(encoding="utf-8")).get("pausa")
            if pz:
                pausa = f"{pz['dur']}s @ {pz['t']}s"
        L.append(f"| {p} | {Path(str(jd.get('music','—'))).stem[:20]} | "
                 f"{jd.get('music_lufs','—')} | {jd.get('aire','default 0.12')} | "
                 f"{fpg}/{len(tk)} · {tails or '—'} | {len(jd.get('broll') or {})} | {pausa} |")
    L += ["", "⛔ **No re-correr `armar_job`**: pisa el job y borra tails, fix dict, b-roll y los "
          "takes sacados a mano. Se parchea con `scripts/verificar/parchar_job.py`.", ""]

    L += ["---", "", MARCA_INI, "", manual_previo(T / "_ESTADO.md"), "", MARCA_FIN, ""]

    dst = T / "_ESTADO.md"
    dst.write_text("\n".join(L), encoding="utf-8")
    print(f"-> {dst}")
    print(f"   {len(piezas)} piezas · {len(piezas)-len(pend)} entregadas · {len(pend)} pendientes")

    # ⛔ y también por consola, que es donde se lee sin abrir nada
    for p, blks in faltan_det.items():
        for et, veo, img in blks:
            print(f"\n⛔ {p} — FALTA EL CLIP DE [{et}]" + (f"  · imagen: {img}" if img else ""))
            print(f"   {veo}")

    # --- el aviso de frontera -------------------------------------------------------------------
    if cerro:
        ent = FINAL / f"{T.name}-{(cfg.get(cerro) or {}).get('pieza', cerro)}.mp4"
        d = dur(ent)
        print()
        if not d:
            print(f"   ⚠ {cerro} NO tiene entregable: no es frontera, no cortes todavía.")
        elif pend:
            print(f"   ✅ {cerro} lista ({d:.1f} s) · estado guardado en _ESTADO.md")
            print(f"   💡 FRONTERA DE TAREA: conviene `/clear` antes de seguir con {pend[0]}.")
            print(f"      Al arrancar de nuevo: leer {T.name}/_ESTADO.md y IMPREVISTOS.md.")
            print(f"   ⛔ Antes de cortar, revisá que «Parches a mano» y «Ya descartado» de "
                  f"_ESTADO.md estén al día — eso no se recupera.")
        else:
            print(f"   ✅ {cerro} lista ({d:.1f} s) · la tanda está completa.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cerro = sys.argv[sys.argv.index("--cerro") + 1] if "--cerro" in sys.argv else None
    main(sys.argv[1], cerro)
