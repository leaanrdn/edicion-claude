# -*- coding: utf-8 -*-
"""test_sin_voz_cierre.py — una pieza SIN VOZ no corre los gates de voz/subtítulo (12-11, H74 ad2).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía:
  H74 ad2 (`"sin_voz": true`, TEXT-STACK MUDO) daba `!! no existe H74/ad2/edit/master.ass` en `subs_vs_guion`: el cierre
  (y los pasos qa_build/qa_subs/qa_final de editar.py, que el cierre REUSA vía `editar.cmds_pieza`) corría igual
  qa_cortes, qa_orden_bloques, qa_subs_guion, qa_contraste_render (contraste del SUB), subs_vs_guion (el master.ass) y
  qa_final_video (Whisper sobre la música sola: «amara.org», «suscríbete» en R70 ad3/ad6, R71 ad4). El parche era
  declarar `_cierre_orden`/`_cierre_subs`/`_cierre_final` ACEPTADO a mano en cada pieza (prellenar_edicion lo escribía).
Ahora: `scripts/comun/tipo_pieza.sin_voz(ed, pieza)` = UNA condición (declarado en `_edicion.json` → si no, la regla
`prellenar_edicion.es_sin_voz` sobre el guión) y `editar._cmds_pieza` no arma esos gates para la pieza sin voz.
Todo se LEE (H74 real, `_edicion.json` copiado en memoria); el cierre corre en su pasada «colectar», que no ejecuta ni
escribe nada. Nada de H74/ad2 se escribe ni se renderiza.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts"))
H74 = Path.home() / "Downloads" / "H74"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


VOZ_SUBS = ("qa_cortes", "qa_orden_bloques", "qa_subs_guion", "aire_bloques", "qa_contraste_render", "subs_vs_guion",
            "qa_final_video")


def nombres(cs):
    return [Path(str(a)).stem for c in (cs or []) for a in c if str(a).endswith(".py")]


ED = json.loads((H74 / "_edicion.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- 1 · la condición única
try:
    from comun.tipo_pieza import sin_voz  # noqa: E402
except ImportError as e:
    sin_voz = None
    chk("existe scripts/comun/tipo_pieza.sin_voz(ed, pieza)", False, f"({e})")
if sin_voz:
    chk("H74 ad2 (declarado `sin_voz: true`) → sin voz", sin_voz(ED, "ad2") is True)
    ed2 = copy.deepcopy(ED)
    ed2["ad2"].pop("sin_voz", None)
    chk("H74 ad2 SIN la clave → sin voz igual (regla del guión: prellenar_edicion.es_sin_voz)", sin_voz(ed2, "ad2") is True)
    chk("H74 ad1 · ad3 · ad6 (con voz) → no", not any(sin_voz(ED, p) for p in ("ad1", "ad3", "ad6")),
        f"→ {[(p, sin_voz(ED, p)) for p in ('ad1', 'ad3', 'ad6')]}")
    ed3 = copy.deepcopy(ED)
    ed3["ad2"]["sin_voz"] = False
    chk("`sin_voz: false` declarado manda sobre el guión", sin_voz(ed3, "ad2") is False)

# ---------------------------------------------------------------- 2 · editar.cmds_pieza (lo que el cierre reusa)
import editar  # noqa: E402

cfg = editar.Cfg(H74)
cfg.ed = copy.deepcopy(cfg.ed)
for k in [k for k in cfg.ed.get("ad2", {}) if k.startswith("_cierre_")]:   # sin el parche a mano
    cfg.ed["ad2"].pop(k)
for paso in ("qa_build", "qa_subs", "qa_final"):
    cs = editar.cmds_pieza(paso, H74, "ad2", cfg, {}, False, dry=True)
    malos = [n for n in nombres(cs) if n in VOZ_SUBS]
    chk(f"ad2 sin voz · paso {paso}: ningún gate de voz/sub", not malos, f"→ {malos}")
cs = editar.cmds_pieza("qa_subs", H74, "ad1", cfg, {}, False, dry=True)
chk("ad1 con voz · qa_subs sigue con qa_contraste_render + subs_vs_guion",
    {"qa_contraste_render", "subs_vs_guion"} <= set(nombres(cs)), f"→ {nombres(cs)}")
cs = editar.cmds_pieza("qa_build", H74, "ad1", cfg, {}, False, dry=True)
chk("ad1 con voz · qa_build sigue con qa_cortes + qa_subs_guion", {"qa_cortes", "qa_subs_guion"} <= set(nombres(cs)),
    f"→ {nombres(cs)}")

# ---------------------------------------------------------------- 3 · el cierre real (pasada «colectar», stdout tragado)
PROG = r"""
import contextlib, io, json, sys
sys.path.insert(0, r"%s")
import cierre_pieza as C
C._MODO = "colectar"
with contextlib.redirect_stdout(io.StringIO()):      # como main(): la pasada 1 corre con stdout a un StringIO
    C._main([r"%s", "ad2"])
sys.__stdout__.write(json.dumps(sorted({lab for (_a, lab, _c) in C._TRABAJOS.values()})))
""" % (EDIC / "scripts" / "verificar", H74)
r = subprocess.run([sys.executable, "-c", PROG], capture_output=True, text=True, encoding="utf-8", errors="replace",
                   cwd=str(EDIC))
try:
    labs = json.loads(r.stdout.strip().splitlines()[-1])
except Exception:  # noqa: BLE001
    labs = None
chk("cierre H74 ad2 (pasada colectar, stdout a StringIO) arma la lista sin romperse", labs is not None,
    f"rc {r.returncode} {r.stderr[-300:]}")
if labs is not None:
    malos = [x for x in labs if x in VOZ_SUBS]
    chk("cierre H74 ad2: no programa subs_vs_guion ni otro gate de voz/sub", not malos, f"→ {malos} de {labs}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
