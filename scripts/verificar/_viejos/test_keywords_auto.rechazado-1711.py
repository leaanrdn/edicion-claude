# -*- coding: utf-8 -*-
"""test_keywords_auto.py — (17-11, XCEPTION P2a KEYWORDS-AUTO) `scripts/plan/keywords_auto.py` pinta 1 keyword por bloque
del sub en ≈60 % de los bloques, con `palabras_estilo` de subs.py (lo que ya existe; técnica S03 de CATALOGO-Y-PLAN § A).

Antes (falla): el job de una pieza Mentra real no trae `palabras_estilo` (0 entradas) y no hay herramienta que las ponga.
Chequea sobre una COPIA en %TEMP% de `Downloads/H74/ad3` (Mentra, montserrat2, sin karaoke; nunca se escribe en la pieza):
  (1) sin `--escribir` el job.json queda byte a byte igual (golden) y la carpeta edit/ no gana archivos;
  (2) con `--escribir`: 55–65 % de los bloques visibles con EXACTAMENTE 1 entrada, ninguno con 2+, ninguna en bloque con
      cifra, nunca la misma palabra en dos bloques resaltados seguidos;
  (3) subs.py REAL (SUBS_SIN_QUEMAR=1) corre, no avisa «palabras_estilo: ninguna palabra…», el master.ass trae
      `{\\1c<color>&}palabra{\\1c&HFFFFFF&}` en esas palabras y, sacando esos tags, es IDÉNTICO al de antes (los bloques no se
      mueven: el color no toca el chunker);
  (4) re-correr es idempotente; una entrada MANUAL se respeta (no se pisa y su bloque no recibe otra); `--quitar` devuelve
      el job original byte a byte;
  (5) k-bold (estilo 5, `H74/ad5`): sale con AVISO y no escribe nada; (6) paleta con 3 familias de acento (cartel rojo +
      `colores` celeste + amarillo) → ROJO rc 1, no escribe; (7) palabra por encuadre → AVISO, no escribe.

Forma copiada de test_fuentes_banco.py / test_huerfana_subs.py (copia en %TEMP%, subs.py de la skill con SUBS_SIN_QUEMAR=1).

Uso: PYTHONIOENCODING=utf-8 python -P -X utf8 scripts/verificar/test_keywords_auto.py   (rc 0 = verde)
     KW_TEST_TANDA=<carpeta de tanda Mentra> para otra pieza fuente; EDICION_AROLL=<copia de la skill> para otra subs.py."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
TOOL = REPO / "scripts" / "plan" / "keywords_auto.py"
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
FUENTE = Path(os.environ.get("KW_TEST_TANDA") or REPO.parent / "H74")
PIEZA, PIEZA_KB = "ad3", "ad5"
AMARILLO = "&H00FFFF"
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_kw_auto_"))
TT = T / FUENTE.name
ENV = dict(os.environ, PYTHONIOENCODING="utf-8")


def norm(s):
    s = unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


def copiar(pid):
    """<FUENTE>/<pid>/edit (*.json + fonts/) → %TEMP%; el `root` del job apunta a la copia (subs lee <root>/../_edicion.json)."""
    src, dst = FUENTE / pid / "edit", TT / pid / "edit"
    dst.mkdir(parents=True, exist_ok=True)
    for f in src.glob("*.json"):
        shutil.copy2(f, dst / f.name)
    if (src / "fonts").is_dir():
        shutil.copytree(src / "fonts", dst / "fonts", dirs_exist_ok=True)
    if (FUENTE / "_edicion.json").exists() and not (TT / "_edicion.json").exists():
        shutil.copy2(FUENTE / "_edicion.json", TT / "_edicion.json")
    raw = (dst / "job.json").read_bytes()
    jj = json.loads(raw)
    jj["root"] = str(dst.parent)
    eol = "\r\n" if b"\r\n" in raw else "\n"
    (dst / "job.json").write_bytes(json.dumps(jj, ensure_ascii=False, indent=1).replace("\n", eol).encode("utf-8"))
    return dst


def tool(*args):
    r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(TOOL), str(TT), *args], env=ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def subs(ed):
    """subs.py REAL sobre la copia, sin quemar → (rc, salida, texto de master.ass)."""
    a = ed / "master.ass"
    if a.exists():
        a.unlink()
    r = subprocess.run([sys.executable, "-X", "utf8", str(SKILL / "subs.py"), str(ed / "job.json")],
                       env=dict(ENV, SUBS_SIN_QUEMAR="1"), cwd=str(ed), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    txt = a.read_text(encoding="utf-8") if a.exists() else ""
    if a.exists():
        a.unlink()
    return r.returncode, (r.stdout or "") + (r.stderr or ""), txt


def coloreadas(ass, col):
    pat = re.compile(r"\{\\1c" + re.escape(col) + r"&\}([^{]*)\{\\1c&HFFFFFF&\}")
    return [m for ln in ass.splitlines() if ln.startswith("Dialogue: 1,") for m in pat.findall(ln)]


def sin_color(ass, col):
    return ass.replace("{\\1c" + col + "&}", "").replace("{\\1c&HFFFFFF&}", "")


def listado(ed):
    return sorted(p.name for p in ed.iterdir())


def main():
    ed = copiar(PIEZA)
    job0 = (ed / "job.json").read_bytes()
    n0 = len(json.loads(job0).get("palabras_estilo") or [])
    chk("hoy: la pieza Mentra no trae palabras_estilo", n0 == 0, f"{n0} entradas en {FUENTE.name}/{PIEZA}")
    chk("existe scripts/plan/keywords_auto.py", TOOL.exists(), str(TOOL))
    if not TOOL.exists():
        return
    rc_a, sal_a, ass_antes = subs(ed)
    chk("subs.py corre ANTES (base)", rc_a == 0 and "Dialogue: 1," in ass_antes, sal_a.strip().splitlines()[-1:] or "")

    # (1) golden: sin --escribir no toca nada
    ls0 = listado(ed)
    rc, sal = tool(PIEZA)
    chk("sin --escribir: rc 0 e imprime el plan", rc == 0 and "PLAN" in sal.upper(), f"rc {rc}")
    chk("sin --escribir: job.json byte a byte igual (golden)", (ed / "job.json").read_bytes() == job0)
    chk("sin --escribir: edit/ sin archivos nuevos", listado(ed) == ls0)

    # (2) con --escribir
    rc, sal = tool(PIEZA, "--escribir")
    jj = json.loads((ed / "job.json").read_bytes())
    pe = jj.get("palabras_estilo") or []
    chk("--escribir: rc 0 y escribe entradas", rc == 0 and len(pe) > 0, f"rc {rc}, {len(pe)} entradas\n{sal[-600:]}")
    chk("--escribir: edit/ sin archivos nuevos (sólo cambia job.json)", listado(ed) == ls0)
    chk("formato subs.py: {s, color} (+ claves «_» de anotación)",
        all(isinstance(e.get("s"), (int, float)) and e.get("color") == AMARILLO for e in pe), json.dumps(pe[:2], ensure_ascii=False))

    sys.path.insert(0, str(TOOL.parent))
    import keywords_auto as KA
    B = KA.bloques_sub(ed)
    vis = [b for b in B["bloques"] if b["visible"]]
    words = B["words"]

    def bloque_de(s):
        j = min(range(len(words)), key=lambda k: abs(words[k]["s"] - float(s)))
        if abs(words[j]["s"] - float(s)) >= 0.06:
            return None, j
        return next((b for b in B["bloques"] if j in b["idx"]), None), j

    por_b = {}
    huerf = 0
    for e in pe:
        b, j = bloque_de(e["s"])
        if b is None:
            huerf += 1
            continue
        por_b.setdefault(b["n"], []).append((j, e))
    uno = sum(1 for b in vis if len(por_b.get(b["n"], [])) == 1)
    dos = [b["texto"] for b in vis if len(por_b.get(b["n"], [])) >= 2]
    pct = uno / max(1, len(vis))
    chk("55–65 % de bloques visibles con EXACTAMENTE 1 keyword", 0.55 <= pct <= 0.65, f"{uno}/{len(vis)} = {pct:.0%}")
    chk("ningún bloque con 2+ keywords y toda entrada cae en un bloque", not dos and huerf == 0, f"{dos[:3]} · huérfanas {huerf}")
    cif = [b["texto"] for b in B["bloques"] if b["cifra"] and por_b.get(b["n"])]
    chk("ninguna keyword en bloque con cifra", not cif, str(cif[:3]))
    D = B["disp"]
    seq = [norm(D[por_b[b["n"]][0][0]]) for b in vis if por_b.get(b["n"])]
    rep = [w for a, w in zip(seq, seq[1:]) if a == w]
    chk("nunca la misma palabra en dos bloques resaltados seguidos", not rep, str(rep))
    chk("todas son de peso (no stopword, ≥4 letras o preferida)",
        all(KA.es_candidata(D[j]) for v in por_b.values() for j, _ in v),
        str([D[j] for v in por_b.values() for j, _ in v if not KA.es_candidata(D[j])][:5]))

    # (3) subs.py real con las entradas
    rc_d, sal_d, ass_desp = subs(ed)
    col = coloreadas(ass_desp, AMARILLO)
    chk("subs.py corre DESPUÉS sin avisos de palabras_estilo", rc_d == 0 and "palabras_estilo" not in sal_d,
        "\n".join(l for l in sal_d.splitlines() if "palabras_estilo" in l)[:300])
    esperadas = sorted(norm(e.get("_palabra", "")) for e in pe)
    chk("master.ass: el color está en ESAS palabras (capa nítida)", sorted(norm(c) for c in col) == esperadas,
        f"{len(col)} coloreadas vs {len(pe)} entradas")
    chk("master.ass: sacando los tags de color, IDÉNTICO al de antes (bloques intactos)",
        sin_color(ass_desp, AMARILLO) == ass_antes)

    # (4) idempotente · manual respetada · --quitar
    job1 = (ed / "job.json").read_bytes()
    tool(PIEZA, "--escribir")
    chk("re-correr --escribir: idempotente (byte a byte)", (ed / "job.json").read_bytes() == job1)
    bm = next(b for b in vis if por_b.get(b["n"]) and len(b["idx"]) >= 2)
    jk = por_b[bm["n"]][0][0]
    jm = next(j for j in bm["idx"] if j != jk)
    manual = {"s": words[jm]["s"], "color": AMARILLO}
    jj = json.loads(job1)
    jj["palabras_estilo"] = [manual] + jj["palabras_estilo"]
    (ed / "job.json").write_bytes(json.dumps(jj, ensure_ascii=False, indent=1).replace("\n", "\r\n").encode("utf-8"))
    rc, sal = tool(PIEZA, "--escribir")
    pe2 = json.loads((ed / "job.json").read_bytes()).get("palabras_estilo") or []
    en_bm = [e for e in pe2 if bloque_de(e["s"])[0] is bm]
    chk("entrada MANUAL respetada y su bloque no recibe otra", rc == 0 and manual in pe2 and en_bm == [manual],
        f"rc {rc}, en el bloque «{bm['texto']}»: {en_bm}")
    rc, sal = tool(PIEZA, "--quitar")
    pe3 = json.loads((ed / "job.json").read_bytes()).get("palabras_estilo") or []
    chk("--quitar saca sólo las propias (queda la manual)", rc == 0 and pe3 == [manual], f"rc {rc}, quedan {len(pe3)}")
    jj = json.loads((ed / "job.json").read_bytes())
    jj.pop("palabras_estilo", None)
    (ed / "job.json").write_bytes(json.dumps(jj, ensure_ascii=False, indent=1).replace("\n", "\r\n").encode("utf-8"))
    tool(PIEZA, "--escribir")
    tool(PIEZA, "--quitar")
    chk("--escribir + --quitar = job original byte a byte", (ed / "job.json").read_bytes() == job0)

    # (6) paleta: cartel rojo (#B71C1C de _edicion.json) + un `colores` celeste que ya estaba + el amarillo = 3 → ROJO
    jj = json.loads(job0)
    jj["colores"] = [{"s": words[vis[3]["idx"][0]]["s"], "color": "#33B5E5"}]
    jr = json.dumps(jj, ensure_ascii=False, indent=1).replace(chr(10), chr(13) + chr(10)).encode("utf-8")
    (ed / "job.json").write_bytes(jr)
    rc, sal = tool(PIEZA, "--escribir")
    chk("paleta: 3 familias de acento → ROJO rc 1, no escribe", rc == 1 and "ROJO" in sal and (ed / "job.json").read_bytes() == jr,
        f"rc {rc}: {sal.strip().splitlines()[-1:] if sal.strip() else ''}")

    # (7) palabra por encuadre: cada bloque es 1 palabra → no aplica
    jj = json.loads(job0)
    jj["estilo"] = "palabra"
    jr = json.dumps(jj, ensure_ascii=False, indent=1).replace(chr(10), chr(13) + chr(10)).encode("utf-8")
    (ed / "job.json").write_bytes(jr)
    rc, sal = tool(PIEZA, "--escribir")
    chk("palabra por encuadre: AVISO, rc 0, no escribe", rc == 0 and "AVISO" in sal and (ed / "job.json").read_bytes() == jr,
        f"rc {rc}: {sal.strip().splitlines()[-1:] if sal.strip() else ''}")

    # (5) k-bold
    ek = copiar(PIEZA_KB)
    jk0 = (ek / "job.json").read_bytes()
    rc, sal = tool(PIEZA_KB, "--escribir")
    chk("k-bold (estilo 5): AVISO, rc 0, no escribe", rc == 0 and "AVISO" in sal and (ek / "job.json").read_bytes() == jk0,
        f"rc {rc}: {sal.strip().splitlines()[-1:] if sal.strip() else ''}")


if __name__ == "__main__":
    try:
        main()
    finally:
        shutil.rmtree(T, ignore_errors=True)
    for n, e, d in RES:
        print(f"  {'ok   ' if e == 'PASA' else 'FALLA'} {n}" + (f"  — {d}" if d and e != "PASA" else ""))
    fallas = [r for r in RES if r[1] != "PASA"]
    print(("ROJO" if fallas else "VERDE") + f": {len(RES) - len(fallas)}/{len(RES)} chequeos")
    sys.exit(1 if fallas else 0)
