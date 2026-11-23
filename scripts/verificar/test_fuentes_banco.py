# -*- coding: utf-8 -*-
"""test_fuentes_banco.py — (17-11, XCEPTION P10 FUENTES) las fuentes nuevas del BANCO `fonts/` se encuentran, son estáticas en su
peso y están calibradas en `ratios_fuente.json`.

Pedido (CATALOGO-Y-PLAN § D.2 P10, decisión D17 de Leandro 17-11): script (Pinyon Script, Allura), extendida (Syncopate Bold),
condensada (Barlow Condensed SemiBold/ExtraBold), redondeada (Fredoka SemiBold), Nunito Bold e itálicas (Montserrat y Poppins
Bold/ExtraBold Italic) → al BANCO (`palabras_estilo.font` de subs.py, `--fuente*` de texto_pantalla), NUNCA a `fonts/EventualA/`
ni a `eventual_tipografia_a.json` (lista cerrada de 54).

Antes (falla): `subs.py` con `"palabras_estilo": [{"s":…, "font": "Pinyon Script"}]` imprime «no encontré la fuente «Pinyon
Script» en el banco (se ignora)» y la palabra sale con la letra del sub.
Chequea, por fuente: (1) archivo en `fonts/<Familia>/` (o `static/`) con su OFL.txt, ESTÁTICO (sin `fvar`: una variable sin
instanciar sale fina) y con el peso/itálica pedidos; (2) clave calibrada en `ratios_fuente.json` con la convención de
`subs._fuente_palabra` (familia = nombre 1, bold = nombre 2 «Bold…»); (3) subs.py REAL (job sintético) la encuentra, la copia a
`edit/fonts` y escribe `\\fn<familia>` en master.ass; (4) texto_pantalla `_fuente_pal` (rglob por nombre de archivo) la encuentra.
Golden: las claves que ya estaban en `ratios_fuente.json` quedan byte a byte (`_viejos/ratios_fuente.antes-xc-1711.json`), y
ninguna fuente nueva entra a EventualA.

Forma copiada de test_huerfana_subs.py (job sintético mínimo: video negro + timeline + job, corre subs.py de la skill con
SUBS_SIN_QUEMAR=1).

Uso: PYTHONIOENCODING=utf-8 python -P -X utf8 scripts/verificar/test_fuentes_banco.py   (rc 0 = verde)
     EDICION_AROLL=<copia de la skill> para probar una copia."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from fontTools.ttLib import TTFont

REPO = Path(__file__).resolve().parents[2]
FONTS = REPO / "fonts"
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
RATIOS = SKILL / "ratios_fuente.json"
GOLDEN = SKILL / "_viejos" / "ratios_fuente.antes-xc-1711.json"
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_fuentes_"))

# (pedido en palabras_estilo.font, archivo relativo a fonts/, usWeightClass, itálica)
NUEVAS = [
    ("Pinyon Script", "PinyonScript/PinyonScript-Regular.ttf", 400, False),
    ("Allura", "Allura/Allura-Regular.ttf", 400, False),
    ("Syncopate Bold", "Syncopate/Syncopate-Bold.ttf", 700, False),
    ("Barlow Condensed SemiBold", "BarlowCondensed/BarlowCondensed-SemiBold.ttf", 600, False),
    ("Barlow Condensed ExtraBold", "BarlowCondensed/BarlowCondensed-ExtraBold.ttf", 800, False),
    ("Fredoka SemiBold", "Fredoka/Fredoka-SemiBold.ttf", 600, False),
    ("Nunito Bold", "Nunito/Nunito-Bold.ttf", 700, False),
    ("Montserrat BoldItalic", "Montserrat/static/Montserrat-BoldItalic.ttf", 700, True),
    ("Montserrat ExtraBoldItalic", "Montserrat/static/Montserrat-ExtraBoldItalic.ttf", 800, True),
    ("Poppins BoldItalic", "Poppins/Poppins-BoldItalic.ttf", 700, True),
    ("Poppins ExtraBoldItalic", "Poppins/Poppins-ExtraBoldItalic.ttf", 800, True),
]
FAMILIAS_NUEVAS = ("pinyon", "allura", "syncopate", "barlow", "fredoka")   # Nunito ya estaba en EventualA (56-nunito) antes de P10


def convencion_subs(ttf):
    """(familia, bold) como `subs._fuente_palabra`: nombre 1 (Windows) y nombre 2 empieza con «bold»."""
    n = TTFont(str(ttf))["name"]
    n1, n2 = n.getName(1, 3, 1, 0x409), n.getName(2, 3, 1, 0x409)
    return str(n1), str(n2 or "").lower().startswith("bold")


# 1) archivo en el banco: estático, peso/itálica, OFL
for pedido, rel, peso, ital in NUEVAS:
    f = FONTS / rel
    if not f.exists():
        chk(f"{pedido}: está en fonts/{rel}", False, "no existe")
        continue
    t = TTFont(str(f))
    chk(f"{pedido}: ESTÁTICA (sin fvar)", "fvar" not in t)
    chk(f"{pedido}: peso {peso}", t["OS/2"].usWeightClass == peso, t["OS/2"].usWeightClass)
    chk(f"{pedido}: itálica={ital}", bool(t["OS/2"].fsSelection & 1) == ital, bin(t["OS/2"].fsSelection))
    fam_dir = FONTS / rel.split("/")[0]
    # licencia junto a la fuente: OFL.txt (Syncopate es Apache 2.0 en google/fonts → LICENSE.txt)
    chk(f"{pedido}: licencia en {fam_dir.name}/", (fam_dir / "OFL.txt").exists() or (fam_dir / "LICENSE.txt").exists())

# 2) calibrada en ratios_fuente.json con la convención de subs.py (ANTES de correr subs.py, que también calibraría)
try:
    _rat = json.loads(RATIOS.read_text(encoding="utf-8"))
except Exception as ex:  # noqa: BLE001
    _rat = {}
    chk("ratios_fuente.json se lee", False, ex)
for pedido, rel, _p, _i in NUEVAS:
    f = FONTS / rel
    if not f.exists():
        continue
    fam, bold = convencion_subs(f)
    k = f"v3|{f.name}|{fam}|{int(bold)}|{f.stat().st_size}"
    v = _rat.get(k)
    chk(f"{pedido}: calibrada ({k})", bool(v) and 0.4 <= v.get("r", 0) <= 1.3, v)
    # sin RECORTE: la tinta de cada texto de prueba / su ancho PIL es pareja (una letra extendida como Syncopate pasaba el
    # lienzo de 1080 de ratio_fuente → 3 de 4 textos recortados, r 0,83-1,03 y el ancho real subestimado)
    if v and v.get("px"):
        from PIL import ImageFont
        _pf = ImageFont.truetype(str(f), 72)
        _rs = [p / (_pf.getbbox(t)[2] - _pf.getbbox(t)[0]) for t, p in
               zip(("el veloz murciélago", "hindú comía feliz", "No lo compres y que", "cardillo y kiwi en vos"), v["px"])]
        chk(f"{pedido}: calibración sin recorte (px/PIL parejo ±6 %)", max(_rs) / min(_rs) <= 1.06,
            [round(x, 3) for x in _rs])

# golden: lo que ya estaba queda byte a byte (sólo se AGREGAN claves al final)
if GOLDEN.exists():
    viejo, nuevo = GOLDEN.read_bytes(), RATIOS.read_bytes()
    _cierre = b"\r\n}" if viejo.endswith(b"\r\n}") else b"\n}"
    pref = viejo[:-len(_cierre)]
    chk("golden: ratios_fuente.json viejo = prefijo byte a byte del nuevo",
        nuevo == viejo or (nuevo.startswith(pref) and nuevo[len(pref):len(pref) + 1] == b","), f"{len(viejo)} → {len(nuevo)} bytes")
    _v, _n = json.loads(viejo.decode("utf-8")), json.loads(nuevo.decode("utf-8"))
    chk("golden: ninguna clave vieja cambió de valor", all(_n.get(k) == v for k, v in _v.items()))
else:
    chk("golden: existe _viejos/ratios_fuente.antes-xc-1711.json", False, str(GOLDEN))

# golden de ratio_fuente._medir (lienzo ancho sólo si la tinta toca el borde): una letra que entra en 1080 mide EXACTO lo de antes
sys.path.insert(0, str(SKILL))
import ratio_fuente as _RF  # noqa: E402
for _rel, _fam, _b in (("Montserrat/static/Montserrat-SemiBold.ttf", "Montserrat SemiBold", False),
                       ("BebasNeue/BebasNeue-Regular.ttf", "Bebas Neue", False)):
    _f = FONTS / _rel
    _k = f"v3|{_f.name}|{_fam}|{int(_b)}|{_f.stat().st_size}"
    _g = json.loads(GOLDEN.read_text(encoding="utf-8")).get(_k) if GOLDEN.exists() else None
    chk(f"ratio_fuente re-mide {_f.name} igual que antes (sin cache)", _g is not None and _RF._medir(str(_f), _fam, _b) == _g, _k)

# D17: nada nuevo en EventualA (lista cerrada de 54)
_ea = [p.name.lower() for p in (FONTS / "EventualA").iterdir() if p.is_file()]   # 22-11: `_tracking/` = copias apretadas
chk("EventualA sigue con 54 archivos", len(_ea) == 54, len(_ea))                    # de la MISMA A (Inter −74), no fuentes nuevas
_trk = FONTS / "EventualA" / "_tracking"
chk("EventualA/_tracking (22-11): sólo copias de archivos que ya están en la lista A",
    not _trk.exists() or all(p.name.lower() in _ea for p in _trk.iterdir() if p.suffix.lower() == ".ttf"),
    [p.name for p in _trk.iterdir()] if _trk.exists() else None)
# 22-11: el homónimo de `_tracking/` no le gana a la original en las búsquedas POR NOMBRE de fonts/** (cartel = sin tracking)
_hit = next(iter(FONTS.rglob("24-inter.ttf")), None)
chk("rglob por nombre «24-inter.ttf» da la ORIGINAL (no la copia apretada de _tracking/)",
    _hit is not None and _hit.parent.name == "EventualA", _hit)
chk("EventualA sin las familias nuevas", not any(x in n for n in _ea for x in FAMILIAS_NUEVAS))
_dec = (REPO / "scripts" / "comun" / "decisiones" / "eventual_tipografia_a.json").read_text(encoding="utf-8").lower()
chk("eventual_tipografia_a.json sin las familias nuevas", not any(x in _dec for x in FAMILIAS_NUEVAS))

# 4) texto_pantalla `_fuente_pal`: rglob del NOMBRE de archivo en fonts/** (las nuevas, sin homónimos)
for pedido, rel, _p, _i in NUEVAS:
    hits = list(FONTS.rglob(Path(rel).name))
    chk(f"{pedido}: texto_pantalla la encuentra por nombre ({Path(rel).name})", len(hits) >= 1, hits)

# 3) subs.py REAL: una palabra por fuente
ed = T / "subs" / "edit"
ed.mkdir(parents=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=14",
                "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "14", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-c:a", "aac", str(ed / "av_nosubs.mp4")], check=True)
ws, pe = [], []
for i, (pedido, _r, _p, _i) in enumerate(NUEVAS):
    s = round(0.3 + i * 1.1, 3)
    ws += [{"text": "Zumbido", "s": s, "e": s + 0.45, "take": 0}, {"text": "fuerte.", "s": s + 0.5, "e": s + 0.95, "take": 0}]
    pe.append({"s": s, "font": pedido})
(ed / "timeline.json").write_text(json.dumps({"words": ws, "out_end": 14.0}), encoding="utf-8")
(ed / "job.json").write_text(json.dumps({"estilo": "2", "mv": 470, "palabras_estilo": pe}), encoding="utf-8")
env = dict(os.environ, SUBS_SIN_QUEMAR="1", PYTHONIOENCODING="utf-8")
r = subprocess.run([sys.executable, "-X", "utf8", str(SKILL / "subs.py"), str(ed / "job.json")], capture_output=True, text=True,
                   encoding="utf-8", errors="replace", cwd=str(ed), env=env)
out = r.stdout + r.stderr
ass = ed / "master.ass"
chk("subs.py corre", r.returncode == 0 and ass.exists(), out[-600:])
A = ass.read_text(encoding="utf-8") if ass.exists() else ""
for pedido, rel, _p, _i in NUEVAS:
    chk(f"{pedido}: subs.py NO dice «no encontré la fuente»", f"no encontré la fuente «{pedido}»" not in out,
        next((l for l in out.splitlines() if pedido in l), ""))
    f = FONTS / rel
    if f.exists():
        fam, bold = convencion_subs(f)
        chk(f"{pedido}: master.ass lleva \\fn{fam}\\b{int(bold)}", f"\\fn{fam}\\b{int(bold)}" in A,
            sorted(set(re.findall(r"\\fn[^\\}]+", A))))
        chk(f"{pedido}: copiada a edit/fonts", (ed / "fonts" / f.name).exists())

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
print("VERDE" if all(e == "PASA" for _, e, _ in RES) else "ROJO")
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
