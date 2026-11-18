# -*- coding: utf-8 -*-
"""test_keywords_auto.py — (17-11, XCEPTION P2a → KEYWORDS-CLAVE) `scripts/plan/keywords_auto.py` pinta de color SÓLO las
palabras CLAVE que eligió quien leyó el guión (anclas), con `palabras_estilo` de subs.py. NUNCA por densidad ni cuota.

Regla: reglas/SUBS-CARTELES-OVERLAYS.md § «⛔⛔ PALABRA DE COLOR EN EL SUB = sólo palabras CLAVE…» (Leandro 17-11: «También
spameas en la muestra de keywords. Se colorea palabras clave, no una por bloque»). La versión «1 por bloque en ≈60 %» quedó
RECHAZADA (scripts/plan/_viejos/keywords_auto.rechazado-1711.py; su test en scripts/verificar/_viejos/).

Antes (falla): la versión rechazada no acepta anclas (`--palabra`, `_edicion.json[adN].keywords.palabras`) ni `--sugerir`, y
colorea por cuota. Chequea sobre una COPIA en %TEMP% de `Downloads/H74/ad3` (Mentra, montserrat2; la pieza nunca se escribe):
  (1) golden: sin `--escribir` el job.json queda byte a byte igual; sin anclas no escribe nada; `--sugerir` sólo imprime;
  (2) `--palabra Mentra --palabra ruido --palabra circulación --escribir` → EXACTAMENTE esas 3 entradas (cero de cuota);
  (3) palabra que aparece varias veces («pitido», 2 veces) → SÓLO la 1.ª; con `en` («pitido@nace en unas venitas») la indicada;
  (4) ancla que no está («zumbido») o `en` que no coincide → ERROR rc 2 con candidatas, no escribe;
  (5) subs.py REAL (SUBS_SIN_QUEMAR=1): el master.ass trae el color en ESAS palabras y, sacando los tags, es IDÉNTICO al de antes;
  (6) pedido por `_edicion.json[adN].keywords` con `--segun-edicion`; sin la clave «no pedido»;
  (7) freno anti-spam: más de ~1 ancla cada 3 oraciones → AVISO (no objetivo);
  (8) idempotente, entrada MANUAL respetada, `--quitar` = job original byte a byte; paleta >2 familias → ROJO; k-bold → AVISO.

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
T = Path(tempfile.mkdtemp(prefix="test_kw_clave_"))
TT = T / FUENTE.name
ENV = dict(os.environ, PYTHONIOENCODING="utf-8")
CRLF = lambda jj: json.dumps(jj, ensure_ascii=False, indent=1).replace(chr(10), chr(13) + chr(10)).encode("utf-8")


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
    jj = json.loads((dst / "job.json").read_bytes())
    jj["root"] = str(dst.parent)
    (dst / "job.json").write_bytes(CRLF(jj))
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


def pe_de(ed):
    return json.loads((ed / "job.json").read_bytes()).get("palabras_estilo") or []


def ultima(sal):
    return sal.strip().splitlines()[-1:] if sal.strip() else ""


def main():
    ed = copiar(PIEZA)
    job0 = (ed / "job.json").read_bytes()
    chk("hoy: la pieza Mentra no trae palabras_estilo", not pe_de(ed), f"{len(pe_de(ed))} entradas")
    chk("existe scripts/plan/keywords_auto.py", TOOL.exists(), str(TOOL))
    if not TOOL.exists():
        return
    rc_a, sal_a, ass_antes = subs(ed)
    chk("subs.py corre ANTES (base)", rc_a == 0 and "Dialogue: 1," in ass_antes, ultima(sal_a))
    ls0 = listado(ed)

    # (1) golden · sin anclas · --sugerir
    rc, sal = tool(PIEZA, "--palabra", "Mentra")
    chk("sin --escribir: rc 0 e imprime el plan", rc == 0 and "PLAN" in sal.upper(), f"rc {rc}: {ultima(sal)}")
    chk("sin --escribir: job.json byte a byte igual (golden) y edit/ sin archivos nuevos",
        (ed / "job.json").read_bytes() == job0 and listado(ed) == ls0)
    rc, sal = tool(PIEZA, "--escribir")
    chk("sin anclas: AVISO, rc 0, NO escribe (nada de cuota)", rc == 0 and "AVISO" in sal and (ed / "job.json").read_bytes() == job0,
        f"rc {rc}: {ultima(sal)}")
    rc, sal = tool(PIEZA, "--sugerir", "--escribir")
    chk("--sugerir: imprime candidatas con su oración (pitido, Mentra) y nunca escribe",
        rc == 0 and "pitido" in sal and "Mentra" in sal and "«" in sal and (ed / "job.json").read_bytes() == job0,
        f"rc {rc}: {sal[-300:]}")

    # (2) anclas por CLI: exactamente esas
    (ed / "job.json").write_bytes(job0)
    rc, sal = tool(PIEZA, "--palabra", "Mentra", "--palabra", "ruido", "--palabra", "circulación", "--escribir")
    pe = pe_de(ed)
    chk("--palabra ×3 --escribir: EXACTAMENTE 3 entradas, esas palabras, color resuelto",
        rc == 0 and sorted(norm(e.get("_palabra", "")) for e in pe) == ["circulacion", "mentra", "ruido"]
        and all(e.get("color") == AMARILLO and isinstance(e.get("s"), (int, float)) for e in pe),
        f"rc {rc}: {[e.get('_palabra') for e in pe]} {ultima(sal)}")
    chk("--escribir: edit/ sin archivos nuevos (sólo cambia job.json)", listado(ed) == ls0)

    # (5) subs.py real
    rc_d, sal_d, ass_desp = subs(ed)
    col = coloreadas(ass_desp, AMARILLO)
    chk("subs.py corre DESPUÉS sin avisos de palabras_estilo", rc_d == 0 and "palabras_estilo" not in sal_d,
        "\n".join(l for l in sal_d.splitlines() if "palabras_estilo" in l)[:300])
    chk("master.ass: el color está en ESAS 3 palabras (capa nítida)",
        sorted(norm(c) for c in col) == ["circulacion", "mentra", "ruido"], str(col))
    chk("master.ass: sacando los tags de color, IDÉNTICO al de antes (bloques intactos)", sin_color(ass_desp, AMARILLO) == ass_antes)

    # idempotente + manual + --quitar
    job1 = (ed / "job.json").read_bytes()
    tool(PIEZA, "--palabra", "Mentra", "--palabra", "ruido", "--palabra", "circulación", "--escribir")
    chk("re-correr con las mismas anclas: idempotente (byte a byte)", (ed / "job.json").read_bytes() == job1)

    # (3) repetida → sólo la 1.ª; con `en` → la indicada
    (ed / "job.json").write_bytes(job0)
    rc, sal = tool(PIEZA, "--palabra", "pitido", "--escribir")
    pe = pe_de(ed)
    chk("palabra repetida («pitido» ×2) → colorea SÓLO 1, la 1.ª", rc == 0 and len(pe) == 1 and abs(pe[0]["s"] - 12.68) < 0.06,
        f"rc {rc}: {[(e.get('_palabra'), e.get('s')) for e in pe]}")
    rc, sal = tool(PIEZA, "--palabra", "pitido@nace en unas venitas", "--escribir")
    pe = pe_de(ed)
    chk("con `en` («nace en unas venitas») → la de esa oración (26,7 s)", rc == 0 and len(pe) == 1 and abs(pe[0]["s"] - 26.73) < 0.06,
        f"rc {rc}: {[(e.get('_palabra'), e.get('s')) for e in pe]}")

    # (4) errores
    (ed / "job.json").write_bytes(job0)
    rc, sal = tool(PIEZA, "--palabra", "zumbido", "--palabra", "Mentra", "--escribir")
    chk("ancla que no está («zumbido») → ERROR rc 2 con candidatas, no escribe",
        rc == 2 and "ERROR" in sal and "candidat" in sal.lower() and (ed / "job.json").read_bytes() == job0, f"rc {rc}: {sal[-300:]}")
    rc, sal = tool(PIEZA, "--palabra", "pitido@esto no está en ninguna", "--escribir")
    chk("`en` que no coincide → ERROR rc 2, no escribe", rc == 2 and "ERROR" in sal and (ed / "job.json").read_bytes() == job0,
        f"rc {rc}: {ultima(sal)}")

    # (6) pedido por _edicion.json
    ej = TT / "_edicion.json"
    ej0 = ej.read_bytes()
    rc, sal = tool(PIEZA, "--segun-edicion", "--escribir")
    chk("--segun-edicion sin la clave: «no pedido», no escribe", rc == 0 and "no pedido" in sal and (ed / "job.json").read_bytes() == job0,
        f"rc {rc}: {ultima(sal)}")
    e = json.loads(ej0)
    e[PIEZA]["keywords"] = {"palabras": ["Mentra", {"por": "pitido", "en": "nace en unas venitas"}], "color": "amarillo"}
    ej.write_bytes(json.dumps(e, ensure_ascii=False, indent=1).encode("utf-8"))
    rc, sal = tool(PIEZA, "--segun-edicion", "--escribir")
    pe = pe_de(ed)
    chk("_edicion.json[adN].keywords {palabras:[str|{por,en}]} → esas 2", rc == 0 and len(pe) == 2
        and sorted(round(x["s"], 1) for x in pe) == [26.7, 34.1], f"rc {rc}: {[(x.get('_palabra'), x.get('s')) for x in pe]}")
    ej.write_bytes(ej0)

    # (7) freno anti-spam (21 oraciones → ~7)
    (ed / "job.json").write_bytes(job0)
    muchas = ["pita", "garita", "estudios", "perfectos", "pitido", "radio", "guardia", "dormir", "sangre", "ruido", "Mentra"]
    rc, sal = tool(PIEZA, *[x for p in muchas for x in ("--palabra", p)])
    chk("freno: 11 anclas en ~21 oraciones → AVISO de spam (no objetivo)", rc == 0 and "AVISO" in sal and "freno" in sal.lower(),
        f"rc {rc}: {ultima(sal)}")
    rc, sal = tool(PIEZA, "--palabra", "Mentra", "--palabra", "ruido")
    chk("2 anclas: sin aviso de freno", rc == 0 and "freno" not in sal.lower(), ultima(sal))

    # (8) manual respetada + --quitar
    (ed / "job.json").write_bytes(job0)
    rc, sal = tool(PIEZA, "--palabra", "Mentra", "--escribir")
    s_m = (pe_de(ed) or [{"s": -1}])[0]["s"]
    manual = {"s": 32.74, "color": AMARILLO}          # «ruido» puesto a mano
    jj = json.loads((ed / "job.json").read_bytes())
    jj["palabras_estilo"] = [manual] + (jj.get("palabras_estilo") or [])
    (ed / "job.json").write_bytes(CRLF(jj))
    rc, sal = tool(PIEZA, "--palabra", "Mentra", "--palabra", "ruido", "--escribir")
    pe = pe_de(ed)
    chk("entrada MANUAL respetada (el ancla igual no la duplica)", rc == 0 and manual in pe and len(pe) == 2
        and any(abs(x["s"] - s_m) < 0.01 for x in pe), f"rc {rc}: {pe}")
    rc, sal = tool(PIEZA, "--quitar")
    chk("--quitar saca sólo las propias (queda la manual)", rc == 0 and pe_de(ed) == [manual], f"rc {rc}: {pe_de(ed)}")
    (ed / "job.json").write_bytes(job0)
    tool(PIEZA, "--palabra", "Mentra", "--escribir")
    tool(PIEZA, "--quitar")
    chk("--escribir + --quitar = job original byte a byte", (ed / "job.json").read_bytes() == job0)

    # paleta: cartel rojo (#B71C1C) + un `colores` celeste que ya estaba + el amarillo = 3 → ROJO
    jj = json.loads(job0)
    jj["colores"] = [{"s": 4.46, "color": "#33B5E5"}]
    jr = CRLF(jj)
    (ed / "job.json").write_bytes(jr)
    rc, sal = tool(PIEZA, "--palabra", "Mentra", "--escribir")
    chk("paleta: 3 familias de acento → ROJO rc 1, no escribe", rc == 1 and "ROJO" in sal and (ed / "job.json").read_bytes() == jr,
        f"rc {rc}: {ultima(sal)}")

    # k-bold
    ek = copiar(PIEZA_KB)
    jk0 = (ek / "job.json").read_bytes()
    rc, sal = tool(PIEZA_KB, "--palabra", "Mentra", "--escribir")
    chk("k-bold (estilo 5): AVISO, rc 0, no escribe", rc == 0 and "AVISO" in sal and (ek / "job.json").read_bytes() == jk0,
        f"rc {rc}: {ultima(sal)}")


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
