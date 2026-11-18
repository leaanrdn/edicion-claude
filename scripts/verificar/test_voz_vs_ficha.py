# -*- coding: utf-8 -*-
"""Prueba del gate `voz_vs_ficha` (el SEXO de la voz de cada toma contra el del avatar/personaje de la ficha).

    python -P scripts/verificar/test_voz_vs_ficha.py

⛔ POR QUÉ EXISTE (18-11, H77 ad6 V2, Leandro): VELIA-6 salió de Veo con VOZ DE HOMBRE (la cola pedía «voz de mujer
joven»); el pick, `qa_clips_generados` (mapeo/drift/acento/ancla), `mapear_pieza` y el cierre no miran el sexo de la
voz → se entregó. El F0 (pyin) NO lo ve: la voz de hombre rasposa es aperiódica (sin F0) y Veo da voces expresivas que
se pisan (hombre P50 hasta 187 Hz, mujer desde 184). Lo que sí separa es la fracción de energía GRAVE: E(60-160 Hz) /
E(60-1000 Hz) por cuadro, mediana por toma — medida en ~283 tomas H64-H77: mujeres ≤ 0,015 · hombres ≥ 0,024 casi
siempre · VELIA-6 V2 = 0,060 · VELIA-6 bueno = 0,001.

Copié la forma de `scripts/verificar/test_micro_plano_pose.py` (chequeo/saltear, entregables reales; si el archivo ya
no está, el caso se SALTEA, no falla).

Casos:
  1. PURO     fuentes del sexo esperado: guion («**Mujer» / «**Hombre» / «**La misma mujer»), cola de Flow por personaje
              (ad6: VELIA/INY/JUEZA «voz de mujer»), «voz de hombre», avatar `AVATARS/m …`, DUALCAST/VOX-POP = mixta
              (no aplica), `_edicion.json` `voz_sexo` manda
  2. PURO     veredicto: mujer esperada + toma 0,060 → rojo · 0,015 → verde · hombre esperado + 0,003 con F0 200 → rojo
  3. REAL V2  `_viejos/H77-ad6-V2-voz-hombre.mp4` (voz aislada) → ROJO en VELIA-6
  4. REAL     los spines de H77 ad1-ad6 (lo que mide el cierre) → verde los 6 (ad2/ad3 hombre, el resto mujer)
  5. FP       el final bueno `H77-ad6.mp4` (voz aislada) → verde
  6. CLIP     `ad6/_viejos/c6-VELIA-6__v1_x1056.mp4` contra «mujer» → rojo · `c6-VELIA-6__v2_x103.mp4` → verde
"""
import json
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
try:
    import voz_vs_ficha as VZ  # noqa: E402
except ImportError as e:
    VZ = None
    _err = e

DL = Path.home() / "Downloads"
FIN = DL / "FINAL CLAUDE" / "H77-V2"
H77 = DL / "H77"
ok = True


def chequeo(bien, nom, detalle):
    global ok
    ok &= bool(bien)
    print(f"  {'✅' if bien else '⛔'} {nom}")
    print(f"       {detalle}")


def saltear(nom, falta):
    print(f"  ·· SALTEADO {nom} (no está {falta})")


if VZ is None or not all(hasattr(VZ, f) for f in ("sexo_esperado", "medir_tomas", "veredicto", "revisar", "clip")):
    chequeo(False, "existe voz_vs_ficha con sexo_esperado/medir_tomas/veredicto/revisar/clip",
            f"NO ({_err if VZ is None else 'faltan funciones'}): ningún paso compara la voz con el sexo del avatar — "
            "VELIA-6 con voz de hombre pasa verde")
    print("\n⛔ test_voz_vs_ficha FALLA")
    sys.exit(1)

print("1 · PURO: de dónde sale el sexo esperado")
ESP = {"ad1": {"*": "mujer"}, "ad2": {"*": "hombre"}, "ad3": {"*": "hombre"}, "ad4": {"*": "mujer"},
       "ad5": {"*": "mujer"}, "ad6": {"VELIA": "mujer", "INYECCION": "mujer", "JUEZA": "mujer"}}
if (H77 / "_edicion.json").exists():
    for ad, esp in ESP.items():
        tomas = [t["m"] for t in json.loads((H77 / ad / "edit" / "timeline.json").read_text(encoding="utf-8"))["takes"]] \
            if (H77 / ad / "edit" / "timeline.json").exists() else []
        sx, fuente = VZ.sexo_esperado(H77, ad, tomas)
        chequeo(sx == esp, f"H77 {ad}: {esp}", f"sale {sx} · fuente: {fuente}")
else:
    saltear("H77 _edicion.json", H77 / "_edicion.json")

tmp = Path(tempfile.mkdtemp(prefix="test_voz_vs_ficha_"))
(tmp / "g.md").write_text(
    "## 1 · FACELESS · PIZARRÓN · «x»\n\n**Sin cara: la mano señala** · voz de **hombre de 45** · dibujo\n\n`[HOOK]` hola.\n\n"
    "## 2 · DUALCAST · QA · «y»\n\n**Administrativa de 44** · la VO es **su marido** (hombre ~44), fuera de cuadro\n\n"
    "## 3 · TALKING-HEAD · cartel · «z»\n\n**Enfermera de guardia de 44** · habla a cámara\n\n"
    "## 4 · VOX-POP · BOCAS · «w»\n\n**Siete bocas** (h45 · m42)\n\n"
    "## 6 · de PR13 — «Les pido perdón» · NIVEL PRODUCTO (Disculpa + varios testimonios)\n\nREFERENCIA: PR13\n\n"
    "`[HOOK]` Mirá.\n\n"
    "## 7 · de S13 — Familiar lo lleva al médico · NIVEL SOLUCIÓN\n\nREFERENCIA: S13\n\n"
    "`[HOOK]` VO: Doctor, tiene un zumbido.\n`[DOLOR]` A: ¿Qué probaron?\n", encoding="utf-8")
(tmp / "g-avatar-bloques.md").write_text(
    "## 3 · TALKING-HEAD · ENFERMERA 44\n\n> ADJUNTAR EN FLOW (madre): `Downloads/AVATARS/m CLAUDIA(21).png` + "
    "`Downloads/AVATARS/productoMentra.png`.\n", encoding="utf-8")
(tmp / "_edicion.json").write_text(json.dumps({"_default": {"guion": str(tmp / "g.md")}, "ad1": {"n": 1},
                                               "ad2": {"n": 2}, "ad3": {"n": 3}, "ad4": {"n": 4},
                                               "ad5": {"n": 1, "voz_sexo": "mujer"}, "ad6": {"n": 6},
                                               "ad7": {"n": 7}}), encoding="utf-8")
for ad, esp, nom in (("ad1", {"*": "hombre"}, "«voz de **hombre de 45**» → hombre"),
                     ("ad2", "mixta", "DUALCAST / «la VO es» → mixta (no aplica)"),
                     ("ad3", {"*": "mujer"}, "avatar `AVATARS/m CLAUDIA(21).png` del doc de bloques → mujer"),
                     ("ad4", "mixta", "VOX-POP → mixta (no aplica)"),
                     ("ad5", {"*": "mujer"}, "`_edicion.json` voz_sexo manda sobre el guion"),
                     ("ad6", "mixta", "«varios testimonios» (H72-LEAN ad7) → mixta (no aplica)"),
                     ("ad7", "mixta", "bloques «VO: …» / «A: …» (H71-LEAN ad2, consulta) → mixta (no aplica)")):
    sx, fuente = VZ.sexo_esperado(tmp, ad, ["c1-HOOK__v1"])
    chequeo(sx == esp, nom, f"sale {sx} · fuente: {fuente}")

print("2 · PURO: veredicto por toma")
med = [{"m": "c1-HOOK__v1", "t0": 0.0, "t1": 3.0, "graves": 0.060, "n": 200, "f0": 0},
       {"m": "c1-DOLOR__v1", "t0": 3.0, "t1": 6.0, "graves": 0.015, "n": 200, "f0": 190}]
r = VZ.veredicto(med, {"*": "mujer"})
chequeo([x["m"] for x in r] == ["c1-HOOK__v1"], "mujer esperada: 0,060 rojo · 0,015 verde", f"rojos {r}")
med = [{"m": "c2-HOOK__v1", "t0": 0.0, "t1": 3.0, "graves": 0.001, "n": 200, "f0": 215, "f0_p10": 180},
       {"m": "c2-OFERTA__v1", "t0": 3.0, "t1": 6.0, "graves": 0.001, "n": 200, "f0": 150, "f0_p10": 110},
       {"m": "c2-CTA__v1", "t0": 6.0, "t1": 9.0, "graves": 0.150, "n": 200, "f0": 140, "f0_p10": 100},
       # los 2 falsos rojos de la regla floja (18-11): hombres de Veo con salto de octava del pyin
       {"m": "c7-PRODUCTO-3-3__v2", "t0": 26.6, "t1": 30.0, "graves": 0.003, "n": 200, "f0": 398, "f0_p10": 149},
       {"m": "c2-DOLOR-PRODUCTO__v2", "t0": 11.0, "t1": 17.2, "graves": 0.005, "n": 200, "f0": 222, "f0_p10": 153}]
r = VZ.veredicto(med, {"*": "hombre"})
chequeo([x["m"] for x in r] == ["c2-HOOK__v1"],
        "hombre esperado: graves 0,001 + F0 215/P10 180 rojo · F0 150, graves 0,150 y los 2 FP de H71/H73-LEAN verdes",
        f"rojos {[x['m'] for x in r]}")

print("3 · REAL V2: el final con VELIA-6 voz de hombre (voz aislada)")
v2 = FIN / "_viejos" / "H77-ad6-V2-voz-hombre.mp4"
if v2.exists() and VZ.VENV_VOZ.exists():
    rc, rojos, _ = VZ.revisar(H77, "ad6", video=v2)
    chequeo(rc == 1 and any("VELIA-6" in x["m"] for x in rojos),
            "V2: ROJO en VELIA-6 (voz de hombre en un personaje con «voz de mujer»)",
            f"rc {rc} · rojos {[(x['m'], round(x['graves'], 3), round(x['t0'], 2)) for x in rojos]}")
else:
    saltear("V2", v2 if not v2.exists() else VZ.VENV_VOZ)

print("4 · REAL: los spines de H77 (lo que mide el cierre)")
for ad in ESP:
    e = H77 / ad / "edit"
    if not ((e / "spine.wav").exists() and (e / "timeline.json").exists()):
        saltear(ad, e / "spine.wav")
        continue
    rc, rojos, med = VZ.revisar(H77, ad)
    chequeo(rc == 0, f"{ad}: verde ({len(med)} tomas medidas)",
            f"rc {rc} · rojos {[(x['m'], round(x['graves'], 3)) for x in rojos]}")

print("5 · FP: el final bueno de ad6 (voz aislada)")
v6 = FIN / "H77-ad6.mp4"          # el V3 (18-11), armado con el timeline de hoy (el de FINAL CLAUDE/ raíz es el V1 del 16-11)
if v6.exists() and VZ.VENV_VOZ.exists():
    rc, rojos, med = VZ.revisar(H77, "ad6", video=v6)
    chequeo(rc == 0, "H77-ad6.mp4 entregado: verde",
            f"rc {rc} · rojos {[(x['m'], round(x['graves'], 3)) for x in rojos]}")
else:
    saltear("final ad6", v6)

print("6 · CLIP de Flow, antes de editar")
for f, esp_rojo in ((H77 / "ad6" / "_viejos" / "c6-VELIA-6__v1_x1056.mp4", True),
                    (H77 / "ad6" / "c6-VELIA-6__v2_x103.mp4", False)):
    if not f.exists():
        saltear(f.name, f)
        continue
    rojo, g = VZ.clip(f, "mujer")
    chequeo(rojo == esp_rojo, f"{f.name} contra «mujer»: {'ROJO' if esp_rojo else 'verde'}", f"graves P50 {g:.3f}")

print("\n" + ("✅ test_voz_vs_ficha OK" if ok else "⛔ test_voz_vs_ficha FALLA"))
sys.exit(0 if ok else 1)
