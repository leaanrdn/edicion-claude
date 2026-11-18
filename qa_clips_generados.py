# -*- coding: utf-8 -*-
"""QA de una tanda de clips recién generados, ANTES de editar.

    python qa_clips_generados.py "<carpeta del proyecto>" guiones/<tanda>.md

Corre los cuatro chequeos que en R33 destaparon problemas reales, en orden:

  1. **MAPEO por diálogo** — cada clip a su bloque comparando el transcript contra el guión.
     El motor numera mal y los nombres mienten (`Woman_speaking_about_hearing`), así que el orden
     del spine NUNCA sale del nombre de archivo.
  2. **DRIFT contra el guión** — qué clips dicen una versión VIEJA del texto. En R33 aparecieron
     **7 clips de 4 piezas** generados antes de una corrección de hooks: se editan igual, pero hay
     que saberlo antes y no después de entregar.
  3. **ACENTO** — marcas de español neutro (aquí · tú · puedes · tienes…). Un clip neutro se
     descarta y se regenera; no se arregla en edición.
  4. **ANCLA** — clips donde el motor siguió hablando DESPUÉS de `Corte` (ad-libs tipo «dale,
     mandale mecha»). Esos hay que normalizarlos con `normalizar_ancla.py` o el improvisado se
     cuela en el corte final.

Requiere los transcripts ya hechos (`transcribe_batch.py --model medium`, nunca `base`).
"""
import json, re, sys, unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
_SCRIPTS = Path(__file__).resolve().parent / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
from comun.ancla import indices_ancla  # noqa: E402  (12-11: UNA regla del ancla, H74 ad3)

# ⚠ Dos acentos equivocados distintos, no uno (2026-08-20). Esta lista sólo tenía el NEUTRO/mexicano
# (aquí, tú, puedes, sabes) y dejaba pasar el PENINSULAR: el CTA del c3 decía «Volvéis a dormir,
# tenéis el link» y el gate quedó mudo. Las formas de vosotros están en el fix dict de
# `armar_job.py` —o sea que el subtítulo salía bien— y por eso nadie las miraba: el defecto se
# arreglaba en el cartel y seguía sonando en el audio. Medido sobre los 23 clips de la tanda: lo
# marca en 1, así que es señal alta y no ruido.
NEUTRO = (r"\b(aquí|tú|contigo|puedes|tienes|quieres|debes|haces|sabes|vosotros|coge|ahorita"
          r"|ten[eé]is|volv[eé]is|pod[eé]is|quer[eé]is|sab[eé]is|hac[eé]is|vuestr[oa])\b")
FIXW = {"jingo": "ginkgo", "jinggo": "ginkgo", "gingo": "ginkgo", "guingo": "ginkgo",
        "mentral": "mentra", "apps": "labs", "mientras": "mentra"}
# ⛔ 14-11: los números ya NO van en FIXW (era una lista a mano cifra→palabra: "45": "cuarenta y cinco"… agregada caso
# por caso desde R36-c7, y cualquier número fuera de la lista daba DRIFT falso). Ahora `norm` pasa los dos lados por
# `numeros_es.py` (LA regla, la misma de subs.py y subs_vs_guion): «cuarenta y cinco» = «45», «cinco mil» = «5 .000».
sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll"))
import numeros_es as _N  # noqa: E402


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"\b(vo|a|r|e|s)\s*:", " ", s)
    s = " ".join(_N.comparables(s))           # número en cifra canónica, ANTES de pelar la puntuación («5.000» → «5000»)
    s = re.sub(r"[^\w ]", " ", s)
    return " ".join(w for w in (FIXW.get(x, x) for x in s.split()) if w and w != "corte")


def bloques(md, n):
    ini = md.index("# PARTE 1")
    fin = md.index("# PARTE 2") if "# PARTE 2" in md else len(md)
    for sec in re.split(r"^## ", md[ini:fin], flags=re.M)[1:]:
        m = re.match(r"(\d+)", sec)
        if m and int(m.group(1)) == n:
            return re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M)
    return []


def dicho(tj):
    j = json.loads(Path(tj).read_text(encoding="utf-8"))
    ws = j.get("words") or []
    return " ".join(w.get("text", "") for w in ws) if ws else j.get("text", "")


def main(proyecto, guion, solo=None):
    """`solo` (12-10): carpetas a revisar (editar.py pasa las de CADA guion: el de la PIEZA, no el de la tanda)."""
    raiz = Path(proyecto)
    md = Path(guion).read_text(encoding="utf-8")
    # ⛔ MAYÚSCULAS (2026-08-19): la carpeta llega tal cual la sube Leandro y a veces viene
    # `AD1`. Con `re.fullmatch(r"ad\d+")` case-sensitive el gate imprimía «no encuentro carpetas
    # adN» y se salteaba la pieza entera — el mismo agujero por el que el `AD7` de R37 quedó sin
    # QA. Se acepta cualquier caja y se avisa, que es lo que un rename silencioso no hace.
    # ⭐ `c1`, `c2`… (2026-09-22): es como Leandro nombra las carpetas y como se llama la pieza en
    # el doc de bloques, así que **carpeta y creativo coinciden** y desaparece el desfasaje de
    # `numeracion-doc-vs-carpetas`. Mismo criterio que `editar.py::piezas_de`.
    carpetas = sorted([d for d in raiz.iterdir()
                       if d.is_dir() and re.fullmatch(r"(ad|c)\d+", d.name, re.I)],
                      key=lambda d: int(re.search(r"\d+", d.name).group()))
    if solo:
        carpetas = [d for d in carpetas if d.name.lower() in {s.lower() for s in solo}]
    if not carpetas:
        print("no encuentro carpetas adN ni cN en", raiz); return 1
    if raras := [d.name for d in carpetas if d.name != d.name.lower()]:
        print(f"  ~ carpetas en MAYÚSCULA: {', '.join(raras)} — este gate las lee igual, pero "
              f"`transcribir.py` y el resto esperan minúscula: conviene renombrarlas")

    problemas = 0
    for d in carpetas:
        n = int(re.search(r"\d+", d.name).group())   # `ad7` y `c7` dan lo mismo
        tdir = d / "edit" / "transcripts"
        tjs = sorted(tdir.glob("*.json")) if tdir.exists() else []
        # ── TRANSCRIPTS FANTASMA (2026-08-15, R42-c6): cuando Leandro REGENERA un clip lo sube
        # con OTRO nombre y borra el mp4 viejo — pero el transcript del viejo queda, y esta
        # cuenta veía «10 clips» donde hay 8, con pares de MISMO GUIÓN que no existen en disco.
        # Un transcript sin su mp4 no es un clip: se saltea y se avisa (no se borra solo — el
        # borrado lo decide el editor, que sabe si el mp4 se movió o se eliminó).
        fantasmas = [p for p in tjs if not any((d / (p.stem + ext)).exists()
                                               for ext in (".mp4", ".mov", ".webm"))]
        if fantasmas:
            print(f"\n~~ {d.name}: {len(fantasmas)} transcript(s) FANTASMA (el mp4 ya no está) — "
                  f"se saltean; borrarlos si el clip fue reemplazado: "
                  + ", ".join(p.stem[:38] for p in fantasmas[:4]))
            tjs = [p for p in tjs if p not in fantasmas]
        if not tjs:
            print(f"\n=== {d.name}: sin transcripts todavía"); continue
        bls = bloques(md, n)
        # 12-10: `"bloques_omitidos": [5]` (posiciones 1-based, en `_edicion.json[<pieza>]`) = bloques que la pieza no lleva
        try:
            omit = set(json.loads((raiz / "_edicion.json").read_text(encoding="utf-8"))
                       .get(d.name, {}).get("bloques_omitidos") or [])
        except Exception:
            omit = set()
        if omit and bls:
            bls = [x for i, x in enumerate(bls, 1) if i not in omit]
            print(f"  ~ {d.name}: bloques omitidos por pedido {sorted(omit)} (no se esperan)")
        # ── LA CUENTA QUE MANDA (Leandro, 2026-08-14): GUIONES DISTINTOS vs. BLOQUES ──────────
        # Contar archivos no sirve: el mapeo greedy asigna «el mejor clip disponible» a cada
        # bloque, así que UN DUPLICADO TAPA UN FALTANTE — en R42-c5 llegaron dos copias de
        # [RECOMENDÁS] y una quedó puesta sobre [LA EDAD] con score 0,30, con todo «asignado».
        # Y al revés: dos archivos con nombre casi igual (…832 y …832 (1)) parecían duplicados y
        # decían líneas distintas.
        # Si los guiones distintos son TANTOS COMO los bloques, la pieza está COMPLETA y toda
        # diferencia contra el .md es una EDICIÓN MANUAL hecha al generar: se adopta al guión,
        # no se reporta como problema.
        # ⛔ B-ROLL MUDO SUELTO no cuenta como guión (R67-c5, 27-09): un clip de 6 s sin voz transcribió
        # la alucinación «¡Suscríbete al canal!», contó como «guión distinto» y tapó el bloque OFERTA
        # faltante → título «LA CUENTA CIERRA» con «!! BLOQUES SIN CLIP: OFERTA» dos líneas abajo.
        # Menos de 6 palabras o una alucinación típica de Whisper = mudo: se lista y sale de la cuenta.
        _aluc = re.compile(r"suscr[ií]b|subt[ií]tul|gracias por ver|amara\.org", re.I)
        mudos = [p for p in tjs if len(norm(dicho(p)).split()) < 6 or _aluc.search(dicho(p) or "")]
        if mudos:
            print(f"  ~  {len(mudos)} clip(s) SIN VOZ (b-roll mudo / alucinación), fuera de la cuenta: "
                  + ", ".join(p.stem[:34] for p in mudos))
        grupos = []
        for p in [x for x in tjs if x not in mudos]:
            t = norm(dicho(p))
            for g in grupos:
                if SequenceMatcher(None, norm(dicho(g[0])), t).ratio() >= 0.90:
                    g.append(p); break
            else:
                grupos.append([p])
        completa = len(grupos) == len(bls)
        print(f"\n=== {d.name} (c{n}) · {len(tjs)} clips · {len(grupos)} guiones distintos "
              f"/ {len(bls)} bloques")
        for g in grupos:
            if len(g) > 1:
                print("  ~  MISMO GUIÓN en %d archivos: %s"
                      % (len(g), ", ".join(p.stem[:34] for p in g)))
        if completa:
            print("  ✓ LA CUENTA CIERRA — pieza completa. Lo que difiera del .md es EDICIÓN "
                  "MANUAL del guión al generar: ADOPTARLA (guión + `raw` del spec), no arreglarla.")
        elif len(grupos) < len(bls):
            print(f"  !! FALTAN {len(bls)-len(grupos)} guión(es) de verdad — pedir regeneración. "
                  "Ojo: un bloque puede faltar A PROPÓSITO, preguntar antes de darlo por error.")

        # FACELESS: un solo VO de ElevenLabs dice TODOS los bloques. Comparar clip-por-bloque da
        # un drift falso y N-1 "bloques sin clip"; lo que corresponde es medir la lectura entera
        # contra el guión entero.
        if len(tjs) == 1 and len(bls) > 2:
            dicho_todo = norm(dicho(tjs[0]))
            guion_todo = norm(" ".join(b for _, b in bls))
            s = SequenceMatcher(None, dicho_todo, guion_todo).ratio()
            if s >= 0.90:
                print(f"  OK — VO único ({len(bls)} bloques en una lectura), {s:.2f} contra el guión")
            else:
                problemas += 1
                print(f"  !! DRIFT del VO {s:.2f} — la lectura no coincide con el guión de hoy")
                print(f"       guión: {guion_todo[:96]}")
                print(f"       dicho: {dicho_todo[:96]}")
            for p in tjs:                       # el acento y el ancla se miran igual
                hits = sorted(set(m.group(0).lower() for m in re.finditer(NEUTRO, dicho(p), re.I)))
                if hits:
                    problemas += 1
                    print(f"  !! ACENTO {p.stem[:44]} -> {', '.join(hits)}")
            continue

        # 1+2 · mapeo greedy + drift
        filas = [(p.stem, norm(dicho(p))) for p in tjs]
        pares = sorted(((SequenceMatcher(None, t, norm(b)).ratio(), i, j)
                        for i, (_, t) in enumerate(filas)
                        for j, (_, b) in enumerate(bls)), reverse=True)
        asig, uc, ub = {}, set(), set()
        for s, i, j in pares:
            if i in uc or j in ub or s < 0.30:
                continue
            asig[j] = (filas[i][0], s); uc.add(i); ub.add(j)
        # un bloque puede estar repartido en VARIOS clips (el intercambio de un mixto, las tomas
        # cortas de un mismo hablante). Antes de gritar DRIFT, probar si sumar un clip suelto
        # completa el bloque — si no, cada bloque multiclip daba un falso positivo.
        for j in sorted(asig):
            stem, s = asig[j]
            if s >= 0.92:
                continue
            base = norm(dicho(tdir / (stem + ".json")))
            for i in list(range(len(filas))):
                if i in uc:
                    continue
                for junto in (base + " " + filas[i][1], filas[i][1] + " " + base):
                    s2 = SequenceMatcher(None, junto, norm(bls[j][1])).ratio()
                    if s2 > s + 0.05:
                        s, uc = s2, uc | {i}
                        asig[j] = (stem + " + " + filas[i][0], s)
                        base = junto
                        break
        sobran = [filas[i][0] for i in range(len(filas)) if i not in uc]
        for j in sorted(asig):
            stem, s = asig[j]
            if s < 0.92:
                # con la cuenta cerrada no es drift: es una edición manual que hay que ADOPTAR,
                # así que se imprime igual pero NO suma al contador de problemas.
                if not completa:
                    problemas += 1
                etq = "EDICIÓN MANUAL — adoptar al .md" if completa else "DRIFT"
                print(f"  !! {etq} [{bls[j][0]}] {s:.2f}")
                print(f"       guión: {norm(bls[j][1])[:96]}")
                uno = stem.split(" + ")[0]
                print(f"       clip : {norm(dicho(tdir / (uno + '.json')))[:96]}")
        sinclip = [bls[j][0] for j in range(len(bls)) if j not in asig]
        if sinclip:
            problemas += len(sinclip)
            print("  !! BLOQUES SIN CLIP:", ", ".join(sinclip))
        if sobran:
            print("  ~  clips sin bloque:", ", ".join(x[:40] for x in sobran))
        if not sinclip and all(s >= 0.92 for _, s in asig.values()):
            print("  OK — todos los clips dicen el guión de hoy")

        # 3 · acento
        for p in tjs:
            hits = sorted(set(m.group(0).lower() for m in re.finditer(NEUTRO, dicho(p), re.I)))
            if hits:
                problemas += 1
                print(f"  !! ACENTO {p.stem[:44]} -> {', '.join(hits)}")

        # 4 · ancla — 12-11 (H74 ad3): `comun.ancla` = UNA regla. Las variantes que Whisper escribe de oído
        # («corto?», «cortó», «curte») cuentan sólo como oración suelta, y nunca si el bloque asignado las dice:
        # «la zona se queda corta y te avisa con ese ruido» daba «!! ANCLA» con la lista vieja.
        gblo = {st: bls[j][1] for j, (stem, _s) in asig.items() for st in stem.split(" + ")}
        for p in tjs:
            ws = [w for w in json.loads(p.read_text(encoding="utf-8")).get("words", [])
                  if w.get("text", "").strip()]
            idx = indices_ancla(ws, guion=gblo.get(p.stem))
            if idx and idx[-1] != len(ws) - 1:
                problemas += 1
                cola = " ".join(w["text"] for w in ws[idx[-1] + 1:])
                print(f"  !! ANCLA  {p.stem[:38]} — habla después de «Corte»: «{cola[:44]}»")

    print(f"\n{'TODO EN ORDEN' if not problemas else f'{problemas} cosa(s) que mirar antes de editar'}")
    return 1 if problemas else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if len(args) < 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(args[0], args[1], args[2].split(",") if len(args) > 2 else None))
