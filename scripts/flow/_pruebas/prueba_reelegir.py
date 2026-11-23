"""prueba_reelegir.py (0.7.2.36, Leandro 23-11 11:4x «Monje = la 1, rehacé») — `puente_flow.py reelegir <id> <n> --de-leandro`, la
parte del PUENTE (sin Chrome ni Flow; la extensión se reemplaza por una respuesta inyectada en `encargar`):
  R1 · dependientes (gemela de CF.dependientesDe) con la cola REAL de p13 (FORMATOS-13): la madre monje → monje-prod (adjunto +
       depende_de), a1-a3 («Iniciar» = su ren) y a4-a5 (EN CADENA, por monje-prod); b1-b4 y las otras madres NO
       (el ren «F13 p13 MADRE monje con SERENA» empieza igual que «F13 p13 MADRE monje»: no cuenta por pedazo).
  R2 · el puente conoce la acción (ACCIONES / NECESITAN_FOTO) y la traba: sin --de-leandro se niega; con freno de cuenta, también.
  R3 · cmd_reelegir con la orden ACEPTADA: la copia vieja de la elegida (.jpg, como la baja Flow) y su destino van a _old/ ANTES
       de encargar (la extensión baja la nueva al mismo nombre: no pisa) · lo bajado, la copia y el manifiesto de cada dependiente
       también · b1 queda · la pieza se reabre (piezas_completas.jsonl).
  R4 · con la orden NEGADA por la extensión: la copia vieja vuelve a su lugar y no se mueve nada de los dependientes (sale 1).
  python -I -X utf8 scripts/flow/_pruebas/prueba_reelegir.py      (antes de 0.7.2.36: falla, no existe `reelegir`)
"""
import argparse
import importlib.util
import json
import os
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FALLAS = []


def chequeo(ok, que):
    print(("OK   " if ok else "FALLA ") + que)
    if not ok:
        FALLAS.append(que)


def cargar(nombre, archivo):
    spec = importlib.util.spec_from_file_location(nombre, archivo)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


TMP = Path(tempfile.mkdtemp(prefix="reelegir-"))
os.environ["COLA_FLOW_HOME"] = str(TMP / "casa")
os.environ["COLA_FLOW_DOWNLOADS"] = str(TMP / "Downloads")
A = cargar("autonomia_flow", AQUI.parent / "autonomia_flow.py")
sys.path.insert(0, str(AQUI.parent))
P = cargar("puente_flow", AQUI.parent / "puente_flow.py")

T = "FORMATOS-13-2026-11-22"
C = "p13-serena-monje"
dst = lambda n: f"Downloads/{T}/{C}/flow/{n}"
# la cola REAL de p13 (cola.json de FORMATOS-13, 23-11), con los campos que miran las dependencias
ITEMS = [
    {"id": "p13-img-prod", "tipo": "imagen", "ren": "F13 p13 PRODUCTO", "depende_de": [], "adjuntos": []},
    {"id": "p13-img-monje", "tipo": "imagen", "ren": "F13 p13 MADRE monje", "depende_de": [], "adjuntos": []},
    {"id": "p13-img-monje-prod", "tipo": "imagen", "ren": "F13 p13 MADRE monje con SERENA",
     "depende_de": ["p13-img-monje", "p13-img-prod"], "adjuntos": ["F13 p13 MADRE monje", "F13 p13 PRODUCTO"]},
    {"id": "p13-img-pixar", "tipo": "imagen", "ren": "F13 p13 MADRE mujer azul no duerme", "depende_de": [], "adjuntos": []},
    {"id": "p13-img-cortisol", "tipo": "imagen", "ren": "F13 p13 MADRE cabeza cortisol", "depende_de": [], "adjuntos": []},
    {"id": "p13-img-caso", "tipo": "imagen", "ren": "F13 p13 MADRE caso hombre 52 en la cama", "depende_de": [], "adjuntos": []},
    *[{"id": f"p13-a{k}", "tipo": "video_aroll", "depende_de": ["p13-img-monje"], "iniciar": "F13 p13 MADRE monje",
       "ingredientes": ["F13 p13 MADRE monje"]} for k in (1, 2, 3)],
    *[{"id": f"p13-a{k}", "tipo": "video_aroll", "depende_de": ["p13-img-monje-prod", "p13-img-prod"],
       "iniciar": "F13 p13 MADRE monje con SERENA", "ingredientes": ["F13 p13 MADRE monje con SERENA", "F13 p13 PRODUCTO"]} for k in (4, 5)],
    {"id": "p13-b1-pixar", "tipo": "video_aroll", "depende_de": ["p13-img-pixar"], "iniciar": "F13 p13 MADRE mujer azul no duerme"},
    {"id": "p13-b2-cortisol", "tipo": "video_aroll", "depende_de": ["p13-img-cortisol"], "iniciar": "F13 p13 MADRE cabeza cortisol"},
    {"id": "p13-b3-caso", "tipo": "video_aroll", "depende_de": ["p13-img-caso"], "iniciar": "F13 p13 MADRE caso hombre 52 en la cama"},
    {"id": "p13-b4-gota", "tipo": "video_aroll", "depende_de": ["p13-img-prod"], "iniciar": "F13 p13 PRODUCTO"},
]
for i in ITEMS:
    i.update({"pieza": "p13", "carpeta": C, "destino": dst(i["id"] + (".jpg" if i["tipo"] == "imagen" else ".mp4"))})
COLA = {"tanda": T, "items": ITEMS}
ESPERADOS = ["p13-img-monje-prod", "p13-a1", "p13-a2", "p13-a3", "p13-a4", "p13-a5"]

# ---------------------------------------------------------------- R1
dep = getattr(A, "dependientes", None)
chequeo(callable(dep), "R1: autonomia_flow.dependientes existe")
if callable(dep):
    r = dep(COLA, "p13-img-monje")
    chequeo(r == ESPERADOS, f"R1: dependientes de p13-img-monje = monje-prod + a1..a5 (dio {r})")
    chequeo(dep(COLA, "p13-img-pixar") == ["p13-b1-pixar"], "R1: los de pixar = sólo b1")
    chequeo(dep(COLA, "p13-a1") == [], "R1: un video no tiene dependientes")

# ---------------------------------------------------------------- R2
chequeo("reelegir" in P.ACCIONES and "reelegir" in P.TRABA_VERSION, "R2: el puente conoce `reelegir` (ACCIONES, traba de versión)")
foto = {"items": [], "run": {"estado": "corriendo"}, "claude_elige": True, "version": P.version_disco()}
t1 = P.traba_puente(foto, "reelegir", {"item": "p13-img-monje", "n": 1})
chequeo(bool(t1) and "--de-leandro" in t1, f"R2: sin --de-leandro se niega ({t1})")
t2 = P.traba_puente({**foto, "freno_cuenta": {"motivo": "desafío"}}, "reelegir", {"item": "p13-img-monje", "n": 1, "de_leandro": True})
chequeo(bool(t2) and "FRENO DE CUENTA" in t2, "R2: con freno de cuenta se niega")
t3 = P.traba_puente(foto, "reelegir", {"item": "p13-img-monje", "n": 1, "de_leandro": True})
chequeo(t3 is None, f"R2: con --de-leandro (y la misma versión) pasa ({t3})")


# ---------------------------------------------------------------- R3 / R4
def armar(tmp: Path) -> tuple[Path, Path]:
    dl = tmp / "Downloads"
    base = dl / T
    for d in ("_flow/extension", "_flow/elegidas", f"{C}/flow"):
        (base / d).mkdir(parents=True, exist_ok=True)
    (base / "_flow" / "cola.json").write_text(json.dumps(COLA), encoding="utf-8")
    for n in ("p13-img-monje.jpg", "p13-img-prod.jpg"):
        (base / "_flow" / "elegidas" / n).write_bytes(b"vieja")
    for n in ("p13-a1.mp4", "p13-a2.mp4", "p13-a3.mp4", "p13-a3 (1).mp4", "p13-b4-gota.mp4", "p13-a10.mp4"):
        (base / C / "flow" / n).write_bytes(b"clip")   # p13-a10: otro ítem (no es una «variante» de p13-a1)
    man = lambda i, vs: (base / "_flow" / "extension" / f"{i}.json").write_text(json.dumps(
        {"id": i, "tipo": "video_aroll", "destino": dst(i + ".mp4"), "variantes": vs}), encoding="utf-8")
    man("p13-a1", [dst("p13-a1.mp4")])
    man("p13-a2", [dst("p13-a2.mp4")])
    # como en el disco real (23-11): el manifiesto de la 2.ª bajada lista sólo «p13-a3 (1).mp4»; «p13-a3.mp4» (la 1.ª, también con
    # el monje viejo) queda en su destino sin que nadie la nombre
    man("p13-a3", [dst("p13-a3 (1).mp4")])
    man("p13-b4-gota", [dst("p13-b4-gota.mp4")])
    (base / "_flow" / "extension" / "p13-img-monje-prod.json").write_text(json.dumps({"id": "p13-img-monje-prod", "tipo": "imagen", "variantes": []}), encoding="utf-8")
    return dl, base


def correr(tmp: Path, respuesta: dict):
    dl, base = armar(tmp)
    P.DOWNLOADS = dl
    P.escribir_log = lambda *_a, **_k: None
    pedidos = []

    def falso(accion, datos, esperar_s):
        pedidos.append((accion, datos, (base / "_flow" / "elegidas" / "p13-img-monje.jpg").exists()))
        return respuesta

    P.encargar = falso
    a = argparse.Namespace(item="p13-img-monje", n=1, de_leandro=True, tanda=str(base), esperar=240)
    code = 0
    try:
        P.cmd_reelegir(a)
    except SystemExit as e:
        code = e.code
    return base, pedidos, code


if hasattr(P, "cmd_reelegir"):
    base, pedidos, code = correr(TMP / "r3", {"estado": "hecha", "accion": "reelegir", "resultado": {"ok": True, "elegida": "m:nueva"}})
    fl = base / C / "flow"
    chequeo(code in (0, None), f"R3: aceptada → sale bien (código {code})")
    chequeo(len(pedidos) == 1 and pedidos[0][0] == "reelegir" and pedidos[0][1] == {"item": "p13-img-monje", "n": 1, "de_leandro": True},
            f"R3: encarga reelegir con item, n y de_leandro ({pedidos})")
    chequeo(bool(pedidos) and pedidos[0][2] is False, "R3: la copia vieja de la elegida ya no estaba al encargar (la nueva no sale «(1)»)")
    chequeo((base / "_flow" / "elegidas" / "_old" / "p13-img-monje.jpg").read_bytes() == b"vieja", "R3: la copia vieja quedó en _flow/elegidas/_old/")
    chequeo((base / "_flow" / "elegidas" / "p13-img-prod.jpg").exists(), "R3: la copia de OTRA imagen (prod) no se toca")
    chequeo(all((fl / "_old" / n).exists() and not (fl / n).exists() for n in ("p13-a1.mp4", "p13-a2.mp4", "p13-a3.mp4", "p13-a3 (1).mp4")),
            "R3: los clips bajados de a1-a3 (con su variante «(1)») a flow/_old/")
    chequeo((fl / "p13-b4-gota.mp4").exists(), "R3: b4 (no usa al monje) queda")
    chequeo((fl / "p13-a10.mp4").exists(), "R3: p13-a10 (otro ítem con el mismo prefijo) queda")
    ex = base / "_flow" / "extension"
    chequeo(all((ex / "_old" / f"{i}.json").exists() and not (ex / f"{i}.json").exists() for i in ("p13-a1", "p13-a2", "p13-a3", "p13-img-monje-prod")),
            "R3: los manifiestos de los dependientes a _flow/extension/_old/ (`cola --estado` no los repone «listo»)")
    chequeo((ex / "p13-b4-gota.json").exists(), "R3: el manifiesto de b4 queda")
    reg = (base / "_flow" / "piezas_completas.jsonl").read_text(encoding="utf-8") if (base / "_flow" / "piezas_completas.jsonl").exists() else ""
    chequeo('"reabierta"' in reg and "p13" in reg, "R3: la pieza p13 se reabre")

    base, pedidos, code = correr(TMP / "r4", {"estado": "hecha", "accion": "reelegir", "resultado": {"ok": False, "error": "no encuentro la candidata 1"}})
    fl = base / C / "flow"
    chequeo(code == 1, f"R4: negada → sale 1 (código {code})")
    chequeo((base / "_flow" / "elegidas" / "p13-img-monje.jpg").read_bytes() == b"vieja", "R4: la copia vieja volvió a su lugar")
    chequeo(all((fl / n).exists() for n in ("p13-a1.mp4", "p13-a2.mp4", "p13-a3.mp4")) and not (fl / "_old").exists(), "R4: no se movió nada de los dependientes")
    chequeo((base / "_flow" / "extension" / "p13-a1.json").exists(), "R4: los manifiestos quedan")
else:
    chequeo(False, "R3/R4: puente_flow.py no tiene cmd_reelegir")

print()
print(f"{'FALLA' if FALLAS else 'OK'} · {len(FALLAS)} falla(s)")
sys.exit(1 if FALLAS else 0)
