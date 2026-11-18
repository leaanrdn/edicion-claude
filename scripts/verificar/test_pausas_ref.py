# -*- coding: utf-8 -*-
"""RÉPLICA de una referencia PAUSADA → el punto y aparte dura la pausa de SU referencia (Leandro 16-11, HERRAMIENTA G).

    python -P -X utf8 scripts/verificar/test_pausas_ref.py            # ~1 min: regla + prellenado + 2 builds sintéticos
    python -P -X utf8 scripts/verificar/test_pausas_ref.py --rapido   # sin el motor

CASO REAL: H77 ad6 replica la ref 6 (`_referencias/_cadencia.json`: PAUSADA, pausa mediana 0,48 s, 22,5 pausas/min) y
salió con 3,4 pausas/min: `build.py` recortó cada silencio interno a ~0,18 s y cerró cada costura «aparte» en 0,185, y
`aire_bloques` rechaza un hueco más largo. Regla: `reglas/EDICION-CORTES-Y-MOTOR.md` (16-11). Función única:
`scripts/comun/costura.py` (motor, gate, VO y prellenado leen el MISMO valor por pieza).

Forma copiada de `test_cortes.py` (capa_motor: clips sintéticos → `build.py` REAL → timeline + el gate) y de
`test_musica_ref_parcial.py` (tanda de juguete en un temporal; nada se escribe en una tanda real).

  R1  la regla: tanda con `_cadencia.json` {6: PAUSADA 0,48 · 1: NORMAL} → ad6 aparte 0,48 · ad1 0,185; coma 0,080 en
      las dos; `"pausas_ref": null` en `_edicion.json` la apaga. (Código viejo: no hay valor por pieza → 0,185 → FALLA.)
  P1  el que escribe: `prellenar_edicion.calcular` agrega `pausas_ref` SÓLO a ad6.
  M1  el motor: build.py sobre las MISMAS dos tomas en ad6 y en ad1 (pausa interna de PUNTO de 0,9 s, de COMA de 0,9 s,
      una frase sin pausa natural y una costura APARTE):
        · ad6: la pausa del punto queda ≈ 0,48 · la de la coma ≈ 0,18 (como siempre) · la frase sin pausa NO se estira
          (no se inventa silencio) y queda anotada · costura medida por `aire_bloques` ≈ 0,48 y el gate en verde.
        · ad1: todo como antes (punto ≈ 0,18 · costura ≈ 0,185 · gate en verde).
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
for _p in (AQUI, EDIC / "scripts", EDIC / "scripts" / "guion"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import test_cortes as TC          # noqa: E402  la síntesis de voz y Whisper con errores reales (armar/W/S/a_mp4)
import aire_bloques as AB         # noqa: E402

PAUSA_REF = 0.48
CAD = {"6": {"cadencia": "PAUSADA", "pausa_mediana_s": PAUSA_REF, "pausas_por_min": 22.5, "frase_mediana_s": 1.7},
       "1": {"cadencia": "NORMAL", "pausa_mediana_s": 0.72, "pausas_por_min": 2.9, "frase_mediana_s": 10.8}}
FALLAS = []


def chk(ok, msg):
    print(f"  {'✓' if ok else '✗'} {msg}")
    if not ok:
        FALLAS.append(msg)


def tanda_juguete(tmp):
    t = tmp / "HZZ"
    (t / "_referencias").mkdir(parents=True)
    (t / "_referencias" / "_cadencia.json").write_text(json.dumps(CAD), encoding="utf-8")
    (t / "_referencias" / "_musica.json").write_text(json.dumps({"mapa": {"ad1": "1", "ad6": "6"}, "referencias": {}}),
                                                       encoding="utf-8")
    for r in ("1", "6"):
        (t / "_referencias" / f"{r}.mp4").write_bytes(b"")      # `cartel_auto.referencia` sólo pide que exista
    for p in ("ad1", "ad6"):
        (t / p / "edit").mkdir(parents=True)
    (t / "_edicion.json").write_text(json.dumps({"_default": {}, "ad1": {"n": 1}, "ad6": {"n": 6}}), encoding="utf-8")
    return t


def objetivo_de(edit_dir):
    """Lo que el gate juzga para ESA pieza. Código viejo (sin `comun/costura`): la constante de `aire_bloques`."""
    try:
        from comun import costura
    except ImportError:
        return dict(AB.OBJETIVO)
    return costura.objetivo(edit_dir)


def capa_regla(t):
    print("── R1 · la regla (comun/costura)")
    o6, o1 = objetivo_de(t / "ad6" / "edit"), objetivo_de(t / "ad1" / "edit")
    chk(abs(o6["aparte"] - PAUSA_REF) < 1e-6, f"ad6 (ref 6 PAUSADA) aparte = {o6['aparte']:.3f} (la ref: {PAUSA_REF})")
    chk(abs(o1["aparte"] - 0.185) < 1e-6, f"ad1 (ref 1 NORMAL) aparte = {o1['aparte']:.3f} (0,185 de siempre)")
    chk(abs(o6["seguido"] - 0.080) < 1e-6 and abs(o1["seguido"] - 0.080) < 1e-6,
        f"la coma/seguido no cambia: ad6 {o6['seguido']:.3f} · ad1 {o1['seguido']:.3f}")
    ed = json.loads((t / "_edicion.json").read_text(encoding="utf-8"))
    ed["ad6"]["pausas_ref"] = None
    (t / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")
    o6n = objetivo_de(t / "ad6" / "edit")
    chk(abs(o6n["aparte"] - 0.185) < 1e-6, f"`\"pausas_ref\": null` la apaga (ad6 → {o6n['aparte']:.3f})")
    del ed["ad6"]["pausas_ref"]
    (t / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")


def capa_prellenar(t):
    print("── P1 · el que escribe (prellenar_edicion.calcular)")
    import prellenar_edicion as PE
    ecfg = json.loads((t / "_edicion.json").read_text(encoding="utf-8"))
    with io.StringIO() as buf:
        _o = sys.stdout
        sys.stdout = buf
        try:
            agrega, _ = PE.calcular(str(t), t, ecfg, ["ad1", "ad6"], True, {})
        finally:
            sys.stdout = _o
    pr6 = (agrega.get("ad6") or {}).get("pausas_ref")
    chk(bool(pr6) and abs(pr6[0].get("aparte_s", 0) - PAUSA_REF) < 1e-6,
        f"ad6 recibe pausas_ref = {pr6[0] if pr6 else None}")
    chk("pausas_ref" not in (agrega.get("ad1") or {}), "ad1 (ref NORMAL) no recibe pausas_ref")


# ─────────────────────────── el motor (copiado de test_cortes.capa_motor) ───────────────────────────
EV_A = [TC.S(.3), TC.W("Uno", .4), TC.W("dos.", .5, .06), TC.S(.9), TC.W("Tres,", .5, .06), TC.S(.9),
        TC.W("cuatro", .4), TC.W("cinco.", .5, .06), TC.S(1.2)]
G_A = "Uno dos. Tres, cuatro cinco."
EV_B = [TC.S(.3), TC.W("Seis.", .45, .06), TC.S(.12), TC.W("Siete", .4), TC.W("ocho.", .5, .06), TC.S(1.2)]
G_B = "Seis. Siete ocho."


def armar_pieza(t, p):
    pz = t / p
    (pz / "edit" / "transcripts").mkdir(parents=True, exist_ok=True)
    ver = {}
    for m, ev in (("tomaA", EV_A), ("tomaB", EV_B)):
        TC.rng = __import__("numpy").random.default_rng(7)
        audio, v, ws = TC.armar(ev)
        TC.verdad_de_senal(audio, v)
        TC.a_mp4(audio, pz / f"{m}.mp4")
        (pz / "edit" / "transcripts" / f"{m}.json").write_text(json.dumps({"words": ws}), encoding="utf-8")
        ver[m] = v
    job = {"type": "aroll", "root": str(pz), "clips_dir": ".", "transitions": False, "broll": {}, "inserts": {},
           "takes": [{"m": "tomaA", "g": G_A, "seccion": "DOLOR", "fin_por_guion": True, "tail": 0.05},
                     {"m": "tomaB", "g": G_B, "seccion": "PRODUCTO", "fin_por_guion": True, "tail": 0.05}]}
    (pz / "edit" / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    return ver


def queda(removed, a, b):
    """Silencio que QUEDA entre a y b (verdad de la señal) después de los recortes del motor."""
    return (b - a) - sum(max(0.0, min(e, b) - max(s, a)) for s, e in removed)


def correr_pieza(t, p):
    ver = armar_pieza(t, p)
    env = {**os.environ, "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, str(TC.BUILD), str(t / p / "edit" / "job.json")], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    tl = t / p / "edit" / "timeline.json"
    if r.returncode or not tl.exists():
        print("!! build.py FALLÓ:\n" + (r.stderr or r.stdout)[-2500:])
        return None
    meta = {x["m"]: x for x in json.loads(tl.read_text(encoding="utf-8"))["takes"]}
    g = subprocess.run([sys.executable, str(AQUI / "aire_bloques.py"), str(t), p], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    fila = re.search(r"^\s*0→1\s+[\d.]+\s+(\w+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", g.stdout, re.M)
    vA, rA = ver["tomaA"], [tuple(x) for x in meta["tomaA"].get("removed", [])]
    vB, rB = ver["tomaB"], [tuple(x) for x in meta["tomaB"].get("removed", [])]
    return {"punto": queda(rA, TC.fonde(vA, "dos.")["silencio"], TC.fonde(vA, "Tres,")["on"]),
            "coma": queda(rA, TC.fonde(vA, "Tres,")["silencio"], TC.fonde(vA, "cuatro")["on"]),
            "sin_pausa": queda(rB, TC.fonde(vB, "Seis.")["silencio"], TC.fonde(vB, "Siete")["on"]),
            "natural_sin_pausa": TC.fonde(vB, "Siete")["on"] - TC.fonde(vB, "Seis.")["silencio"],
            "tipo": fila.group(1) if fila else None, "hueco": int(fila.group(4)) / 1000 if fila else None,
            "obj": int(fila.group(5)) / 1000 if fila else None, "gate_rc": g.returncode,
            "log": meta["tomaA"].get("pausas_ref"), "logB": meta["tomaB"].get("pausas_ref"),
            "gate": g.stdout[-1200:]}


def capa_motor(t):
    print("── M1 · el motor (build.py real) + el gate (aire_bloques) — ad6 PAUSADA vs ad1 NORMAL")
    ed = json.loads((t / "_edicion.json").read_text(encoding="utf-8"))
    ed["ad6"]["pausas_ref"] = {"aparte_s": PAUSA_REF, "ref": "6", "cadencia": "PAUSADA"}  # lo que escribe el prellenado
    (t / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")
    r6, r1 = correr_pieza(t, "ad6"), correr_pieza(t, "ad1")
    if not r6 or not r1:
        chk(False, "build.py corrió en las dos piezas")
        return
    print(f"     ad6: punto {r6['punto']:.3f} · coma {r6['coma']:.3f} · frase sin pausa {r6['sin_pausa']:.3f} "
          f"(natural {r6['natural_sin_pausa']:.3f}) · costura {r6['tipo']} {r6['hueco']} (obj {r6['obj']}) rc {r6['gate_rc']}")
    print(f"     ad1: punto {r1['punto']:.3f} · coma {r1['coma']:.3f} · frase sin pausa {r1['sin_pausa']:.3f} "
          f"· costura {r1['tipo']} {r1['hueco']} (obj {r1['obj']}) rc {r1['gate_rc']}")
    chk(abs(r6["punto"] - PAUSA_REF) <= 0.06, f"ad6: la pausa interna de PUNTO queda en ≈{PAUSA_REF} ({r6['punto']:.3f})")
    chk(r6["coma"] <= 0.26, f"ad6: la de COMA se recorta como siempre ({r6['coma']:.3f})")
    chk(abs(r6["sin_pausa"] - r6["natural_sin_pausa"]) <= 0.02,
        f"ad6: la frase SIN pausa natural no se estira ({r6['sin_pausa']:.3f} = natural {r6['natural_sin_pausa']:.3f})")
    corta = [x for x in (r6["logB"] or []) if x.get("estado") == "corta"]
    chk(bool(corta), f"ad6: queda anotada la frase donde la toma no trae la pausa ({corta[:1]})")
    chk(r6["tipo"] == "aparte" and r6["hueco"] is not None and abs(r6["hueco"] - PAUSA_REF) <= AB.TOLERANCIA,
        f"ad6: costura APARTE medida por aire_bloques ≈ {PAUSA_REF} ({r6['hueco']})")
    chk(r6["gate_rc"] == 0, f"ad6: aire_bloques en VERDE (rc {r6['gate_rc']})")
    chk(abs(r1["punto"] - 0.18) <= 0.06, f"ad1: la pausa de PUNTO sigue en ≈0,18 ({r1['punto']:.3f})")
    chk(r1["tipo"] == "aparte" and r1["hueco"] is not None and abs(r1["hueco"] - 0.185) <= AB.TOLERANCIA,
        f"ad1: costura APARTE ≈ 0,185 ({r1['hueco']})")
    chk(r1["gate_rc"] == 0, f"ad1: aire_bloques en VERDE (rc {r1['gate_rc']})")
    for p, r in (("ad6", r6), ("ad1", r1)):
        if r["gate_rc"] != 0 or "--verbose" in sys.argv:
            print(f"     [{p}] aire_bloques:\n" + r["gate"])


def main():
    tmp = Path(tempfile.mkdtemp(prefix="test_pausas_ref_"))
    try:
        t = tanda_juguete(tmp)
        capa_regla(t)
        capa_prellenar(t)
        if "--rapido" not in sys.argv:
            capa_motor(t)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("=" * 60)
    if FALLAS:
        print(f"!! FALLA — {len(FALLAS)} chequeo(s): " + " · ".join(FALLAS[:4]))
        return 1
    print("OK — la réplica de una ref PAUSADA conserva su pausa; el resto, como siempre.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
