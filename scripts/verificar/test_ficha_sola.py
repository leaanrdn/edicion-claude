# -*- coding: utf-8 -*-
"""test_ficha_sola.py — el editor lee SÓLO la ficha (18-11, H77: los `editor` gastaron 19 % de su costo leyendo docs).

Forma copiada de test_ficha_material.py (chk + fallas + exit 1; la ficha se ejecuta con el __file__ de la real).
Genera fichas a %TEMP% con `--out` (nunca pisa un `_FICHA.md` real) y mira la parte GENERADA (todo lo de arriba de
«DECISIONES DEL COORDINADOR» + el bloque AUTO; lo que escribe el coordinador a mano no es de este script):
  1. H77 ad6 = RÉPLICA sin spec (la ref sale del `mapa` de `_referencias/_musica.json`, el resolvedor compartido
     `comun/costura._ref_de` = `cartel_auto.referencia`): trae los NÚMEROS de corte (transiciones de SU ref), la
     costura (pausa de la ref PAUSADA) y la endcard en segundos; el AUTO ya no dice «Sin referencia».
  2. H75 ad4 = NO réplica (H77 no tiene ninguna; ni spec `winner` ni `mapa`): cortes SECOS sin la cláusula de réplica,
     endcard del sufijo (`edit/prefijo_sufijo.json`) medida con ffprobe.
  3. H74 ad2 = SIN VOZ sin ref: la `velocidad` de la endcard reciclada sale con el largo MEDIDO (no «medirlo con ffprobe»).
  En las tres: ningún «leé/ver <archivo .md>» (sólo la ruta del guión, el mapa de la ref, el plano a plano de la VO y
  `grep … IMPREVISTOS.md`), nada de `reglas/…md` ni RUNBOOK ni `_RECETAS.md` entero, y `_HISTORIAL.md` sólo como «no».
  4. `.claude/agents/editor.md`: sin el puntero al RUNBOOK, nombra `receta.py`, `_HISTORIAL.md` sólo como «no».
  5. `scripts/sistema/receta.py`: imprime SÓLO la sección pedida (CRLF, tope de líneas con aviso, palabra suelta,
     sin match → rc 1) sobre un `_RECETAS` de prueba en %TEMP%, y la real de `prefijo_sufijo`.

    python -P scripts/verificar/test_ficha_sola.py                         # la ficha vigente
    python -P scripts/verificar/test_ficha_sola.py <otra ficha_pieza.py>   # p. ej. el backup de _viejos (tiene que FALLAR)
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
FICHA = EDIC / "scripts" / "guion" / "ficha_pieza.py"
SRC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else FICHA
RECETA = EDIC / "scripts" / "sistema" / "receta.py"
EDITOR = EDIC / ".claude" / "agents" / "editor.md"
DL = EDIC.parent
TMP = Path(tempfile.mkdtemp(prefix="test_ficha_sola_"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def ficha(tanda, pieza, *extra):
    """Escribe la ficha a %TEMP% (`--out`) con `SRC` y devuelve (texto, salida del proceso)."""
    out = TMP / f"{tanda}-{pieza}.md"
    prog = ("import sys; sys.argv = [%r, %r, %r, '--out', %r, *%r]; src = open(%r, encoding='utf-8').read(); "
            "exec(compile(src, %r, 'exec'), {'__name__': '__main__', '__file__': %r})"
            % (str(FICHA), tanda, pieza, str(out), list(extra), str(SRC), str(FICHA), str(FICHA)))
    r = subprocess.run([sys.executable, "-P", "-c", prog], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(EDIC))
    txt = out.read_text(encoding="utf-8") if out.exists() else ""
    return txt, (r.stdout + r.stderr)[-400:]


def generada(txt):
    """La parte que escribe ficha_pieza.py: lo de arriba de DECISIONES + el bloque AUTO."""
    arriba, _, abajo = txt.partition("## DECISIONES DEL COORDINADOR")
    auto = re.search(r"<!-- AUTO:.*?<!-- /AUTO -->", abajo, re.S)
    return arriba + ("\n" + auto.group(0) if auto else "")


NEG = re.compile(r"\b(no|nunca|ni|jamás)\b", re.I)


def punteros(txt):
    """Menciones de un `.md` que mandan a leer otro doc. Justificadas (quedan): la ruta del guión (material), el mapa
    de la ref y el plano a plano de la VO (los escribe la propia ficha / son de la pieza), `IMPREVISTOS*.md` dentro de
    un `grep`, y cualquier `.md` en una línea que lo PROHÍBE («no/nunca/ni …»)."""
    malos = []
    for ln in txt.splitlines():
        for m in re.finditer(r"[\w./\\:-]*[\w-]+\.md\b", ln):
            md = m.group(0)
            if ln.lstrip().startswith("- Guión:") or "MAPA-REFERENCIA" in md or re.search(r"c\d+-planos\.md$", md):
                continue
            if "IMPREVISTOS" in md and "grep" in ln:
                continue
            if NEG.search(ln) and not re.search(r"\b(le[eé]|ver|mir[aá]|abr[ií])\b\s+[^.;]{0,40}" + re.escape(md), ln, re.I):
                continue
            malos.append(f"{md} ← «{ln.strip()[:110]}»")
    return malos


def historial_ok(txt):
    """`_HISTORIAL.md` sólo aparece para decir que NO se escribe a mano."""
    return [ln.strip()[:120] for ln in txt.splitlines() if "_HISTORIAL" in ln and not NEG.search(ln)]


def comunes(nom, g):
    p = punteros(g)
    chk(f"{nom}: ningún «leé/ver <doc .md>» en lo generado", not p, f"→ {p[:4]}")
    chk(f"{nom}: sin `reglas/…md`, sin «medir sus cortes», sin `_RECETAS.md` entero",
        not re.search(r"reglas/[\w/-]+\.md|medir sus cortes|_RECETAS\.md", g), f"→ {re.findall(r'reglas/[\w/-]+\.md|medir sus cortes|_RECETAS\.md', g)[:3]}")
    h = historial_ok(g)
    chk(f"{nom}: `_HISTORIAL.md` sólo como «no lo escribís» (lo escribe `cola_actualizar.py`)", not h, f"→ {h[:2]}")
    chk(f"{nom}: «ver IMPREVISTOS» suelto → reemplazado por la línea concreta o un `grep`",
        not re.search(r"ver IMPREVISTOS", g))


print(f"ficha: {SRC}\n(salida en {TMP})\n")
try:
    # ------------------------------------------------------------ 1 · réplica (H77 ad6, ref por `mapa`, sin spec)
    if (DL / "H77" / "ad6").is_dir():
        txt, log = ficha("H77", "ad6", "--decisiones-auto")
        g = generada(txt)
        chk("H77 ad6: la ficha se generó en %TEMP%", bool(txt), log)
        comunes("H77 ad6", g)
        cl = next((l for l in g.splitlines() if "**Cortes de ESTA pieza:**" in l), "")
        chk("H77 ad6: «Cortes de ESTA pieza» = RÉPLICA de `6` con los números de SU ref (0 transiciones → SECOS)",
            "`6`" in cl and re.search(r"\b0 transicion", cl) and "--every 0 --solo-apertura" in cl, f"→ {cl[:160]}")
        chk("H77 ad6: costura (silencio) con el número de la ref PAUSADA", re.search(r"Costura de ESTA pieza:.*0\.480 s", g) is not None)
        el = next((l for l in g.splitlines() if "Endcard de ESTA pieza" in l), "")
        chk("H77 ad6: «Endcard de ESTA pieza» con el largo en segundos", re.search(r"\d+,\d+ s", el) is not None, f"→ {el[:160]}")
        chk("H77 ad6: AUTO reconoce la réplica (no «Sin referencia», sí «Referencia `6`»)",
            "Sin referencia" not in g and "Referencia `6`" in g)
    # ------------------------------------------------------------ 2 · NO réplica (H75 ad4: ni winner ni mapa)
    if (DL / "H75" / "ad4").is_dir():
        txt, log = ficha("H75", "ad4", "--decisiones-auto")
        g = generada(txt)
        chk("H75 ad4: la ficha se generó en %TEMP%", bool(txt), log)
        comunes("H75 ad4", g)
        cl = next((l for l in g.splitlines() if "**Cortes de ESTA pieza:**" in l), "")
        chk("H75 ad4: «Cortes de ESTA pieza» = NO réplica → SECOS `--every 0 --solo-apertura`",
            "réplica" in cl.lower() and "--every 0 --solo-apertura" in cl and "RÉPLICA de" not in cl, f"→ {cl[:160]}")
        chk("H75 ad4: la regla de Transiciones ya no trae la cláusula de réplica (no aplica)",
            not re.search(r"Transiciones:.*Si la pieza es RÉPLICA", g))
        el = next((l for l in g.splitlines() if "Endcard de ESTA pieza" in l), "")
        chk("H75 ad4: endcard del sufijo MEDIDA (`H74-ENDCARD.mp4` 7,43 s) + lo que usa el sufijo (4,0 s)",
            "H74-ENDCARD.mp4" in el and "7,43 s" in el and "4,0" in el, f"→ {el[:200]}")
    # ------------------------------------------------------------ 3 · sin voz (H74 ad2): velocidad con el largo medido
    if (DL / "H74" / "ad2").is_dir():
        txt, log = ficha("H74", "ad2")
        g = generada(txt)
        chk("H74 ad2: la ficha se generó en %TEMP%", bool(txt), log)
        comunes("H74 ad2", g)
        el = next((l for l in g.splitlines() if "Endcard reciclada" in l), "")
        chk("H74 ad2 (sin voz): la endcard reciclada trae su largo medido y no manda a «medirlo con ffprobe»",
            "medirlo con" not in el and re.search(r"animar_endcard_\d+\.mp4` = \*\*\d+,\d+ s\*\*", el) is not None, f"→ {el[:200]}")
    # ------------------------------------------------------------ 4 · editor.md
    ed = EDITOR.read_text(encoding="utf-8")
    chk("editor.md: sin el puntero al RUNBOOK (`RUNBOOK-EDITAR-ADN.md`)", "RUNBOOK-EDITAR-ADN" not in ed)
    chk("editor.md: nombra `scripts/sistema/receta.py`", "scripts/sistema/receta.py" in ed)
    rl = [l.strip()[:100] for l in ed.splitlines() if "_RECETAS.md" in l and "receta.py" not in l and "entero" not in l]
    chk("editor.md: `_RECETAS.md` sólo por `receta.py` (o para prohibir abrirlo entero)", not rl, f"→ {rl[:2]}")
    h = historial_ok(ed)
    chk("editor.md: `_HISTORIAL.md` sólo como «no» (lo escribe `cola_actualizar.py`, como dice la ficha)", not h, f"→ {h[:2]}")
    # ------------------------------------------------------------ 5 · receta.py
    chk("existe scripts/sistema/receta.py", RECETA.exists())
    if RECETA.exists():
        fx = TMP / "_RECETAS-prueba.md"
        largo = "\r\n".join(f"- paso {i}" for i in range(90))
        fx.write_bytes(("# RECETAS\r\n\r\n### uno.py\r\n`scripts/x/uno.py`\r\n- uso: hace uno\r\n\r\n"
                        "### dos.py\r\n- uso: hace dos (llama a uno.py)\r\n\r\n## Flujo largo de prueba\r\n" + largo + "\r\n"
                        "\r\n### tres.py\r\n- uso: tres\r\n").encode("utf-8"))

        def rec(*a):
            r = subprocess.run([sys.executable, "-P", str(RECETA), *a, "--archivo", str(fx)], capture_output=True,
                               text=True, encoding="utf-8", errors="replace", cwd=str(EDIC))
            return r.returncode, r.stdout

        rc, o = rec("uno.py")
        chk("receta uno.py: sólo SU sección (título + cuerpo, sin la de dos.py), sin «\\r»",
            rc == 0 and "### uno.py" in o and "hace uno" in o and "### dos.py" not in o and "\r" not in o, f"→ rc {rc} {o[:120]!r}")
        rc, o = rec("uno")
        chk("receta uno (sin .py): la misma sección", rc == 0 and "### uno.py" in o and "hace dos" not in o, f"→ {o[:80]!r}")
        rc, o = rec("flujo largo")
        n = len(o.splitlines())
        chk("receta «flujo largo»: tope de ~60 líneas con aviso de lo que falta",
            rc == 0 and n <= 64 and "- paso 0" in o and "- paso 89" not in o and "más" in o.splitlines()[-1], f"→ {n} líneas, última {o.splitlines()[-1][:80] if o else ''!r}")
        rc, o = rec("hace dos")
        chk("receta de una palabra que no está en ningún título: las secciones que la nombran (título + renglón)",
            rc == 0 and "dos.py" in o and "### uno.py" not in o, f"→ {o[:120]!r}")
        rc, o = rec("zzz_no_existe")
        chk("receta sin nada: rc 1 y lo dice", rc == 1 and "zzz_no_existe" in o, f"→ rc {rc} {o[:80]!r}")
        r = subprocess.run([sys.executable, "-P", str(RECETA), "prefijo_sufijo"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", cwd=str(EDIC))
        chk("receta prefijo_sufijo (el `_RECETAS.md` real): arranca en «### prefijo_sufijo.py» y no lo vuelca entero",
            r.returncode == 0 and r.stdout.lstrip().startswith(("_RECETAS.md L", "### prefijo_sufijo.py")) and "### prefijo_sufijo.py" in r.stdout
            and len(r.stdout.splitlines()) <= 64, f"→ rc {r.returncode} {len(r.stdout.splitlines())} líneas {r.stdout[:100]!r}")
finally:
    shutil.rmtree(TMP, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
