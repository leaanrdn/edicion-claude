"""prueba_autonomia.py (0.7.2.35, Leandro 23-11 «Cola Flow AUTÓNOMA») — lo que el PUENTE hace solo (autonomia_flow.py), SIN Chrome,
sin Flow, sin ffprobe real (la medida se inyecta) y sin matar ningún proceso (listar/matar se inyectan):
  I · PIEZA COMPLETA: una pieza con todos sus videos bajados ≥ 1080 se anota UNA vez en _flow/piezas_completas.jsonl (pieza, hora,
      archivos) y en el log; una con un clip en 720 o sin bajar, no; `reabrir` (regenerar) la vuelve a avisar cuando se completa;
      `lineas_piezas` da el renglón de `estado`.
  D · GPU: no_dibuja ×2 → mata SÓLO el brave.exe --type=gpu(-process), una vez por episodio, y encola el F5 forzado tras la espera;
      con un freno de cuenta no toca nada; la sonda se encola sólo con la corrida corriendo.
  E · bajo_1080 lista sólo los clips < 1080.
  python -I -X utf8 scripts/flow/_pruebas/prueba_autonomia.py      (antes de 0.7.2.35: falla, no existe autonomia_flow)
"""
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FALLAS = []


def chequeo(ok, que):
    print(("OK   " if ok else "FALLA ") + que)
    if not ok:
        FALLAS.append(que)


try:
    spec = importlib.util.spec_from_file_location("autonomia_flow", AQUI.parent / "autonomia_flow.py")
    A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
except Exception as e:
    print(f"FALLA no existe autonomia_flow.py ({e!r}): el puente no avisa PIEZA COMPLETA ni reinicia la GPU")
    sys.exit(1)


def armar(tmp: Path):
    dl = tmp / "Downloads"
    base = dl / "T-PRUEBA"
    (base / "_flow" / "extension").mkdir(parents=True)
    items = [
        {"id": "p01-img", "pieza": "p01", "carpeta": "p01-uno", "tipo": "imagen"},
        {"id": "p01-a1", "pieza": "p01", "carpeta": "p01-uno", "tipo": "video_aroll"},
        {"id": "p01-a2", "pieza": "p01", "carpeta": "p01-uno", "tipo": "video_aroll"},
        {"id": "p02-a1", "pieza": "p02", "carpeta": "p02-dos", "tipo": "video_aroll"},
        {"id": "p03-img", "pieza": "p03", "carpeta": "p03-solo-img", "tipo": "imagen"},
    ]
    (base / "_flow" / "cola.json").write_text(json.dumps({"tanda": "T-PRUEBA", "items": items}), encoding="utf-8")
    medidas = {}

    def clip(item, carpeta, nombre, wh):
        p = base / carpeta / "flow" / nombre
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"x")
        medidas[str(p)] = wh
        return f"Downloads/T-PRUEBA/{carpeta}/flow/{nombre}"

    def manif(item_id, tipo, variantes, destino=None):
        (base / "_flow" / "extension" / f"{item_id}.json").write_text(json.dumps({"id": item_id, "tipo": tipo, "variantes": variantes, "destino": destino}), encoding="utf-8")

    manif("p01-a1", "video_aroll", [clip("p01-a1", "p01-uno", "p01-a1 (1).mp4", (1080, 1920)), clip("p01-a1", "p01-uno", "p01-a1 (2).mp4", (1080, 1920))])
    manif("p02-a1", "video_aroll", [clip("p02-a1", "p02-dos", "p02-a1.mp4", (720, 1280))])
    return dl, base, medidas, manif, clip


with tempfile.TemporaryDirectory() as t:
    dl, base, medidas, manif, clip = armar(Path(t))
    medir = lambda p: medidas.get(str(p))   # noqa: E731
    logs = []
    foto = {"lista": {"origen": "cola", "tanda": "T-PRUEBA"}, "run": {"estado": "corriendo", "tabId": 7}}

    # I · p01 le falta p01-a2 · p02 en 720 · p03 sin videos → nada
    n = A.revisar_piezas(base, dl, medir, logs.append)
    chequeo(n == [], "I: sin todas las bajadas no avisa (p01 sin p01-a2, p02 en 720, p03 sin videos)")
    # (en vivo FORMATOS-13 p01-a1) la variante «x (1).mp4» ya renombrada a su destino por elegir.py cuenta por el destino
    manif("p01-a2", "video_aroll", ["Downloads/T-PRUEBA/p01-uno/flow/p01-a2 (1).mp4"], destino=clip("p01-a2", "p01-uno", "p01-a2.mp4", (1080, 1920)))
    n = A.revisar_piezas(base, dl, medir, logs.append)
    chequeo([d["pieza"] for d in n] == ["p01"] and len(n[0]["archivos"]) == 3 and n[0]["hora"], "I: p01 completa (p01-a2 renombrada a su destino) → UN evento con hora y sus 3 archivos")
    chequeo(any(l.startswith("PIEZA COMPLETA p01 · p01-uno") for l in logs), "I: renglón «PIEZA COMPLETA p01 · p01-uno» en el log")
    chequeo(A.revisar_piezas(base, dl, medir, logs.append) == [], "I: la 2.ª vuelta NO repite el evento")
    reg = [json.loads(l) for l in (base / "_flow" / "piezas_completas.jsonl").read_text(encoding="utf-8").splitlines()]
    chequeo(len(reg) == 1 and reg[0]["pieza"] == "p01" and reg[0]["archivos"], "I: _flow/piezas_completas.jsonl con 1 renglón {pieza, hora, archivos}")
    chequeo(A.lineas_piezas(base) and A.lineas_piezas(base)[0].startswith("PIEZA COMPLETA p01 · p01-uno"), "I: la línea de `estado`")
    A.reabrir(base, "p01")
    chequeo(A.lineas_piezas(base) == [], "I: regenerar la reabre (sale de `estado`)")
    n = A.revisar_piezas(base, dl, medir, logs.append)
    chequeo([d["pieza"] for d in n] == ["p01"], "I: completa de nuevo tras regenerar → otro evento")
    chequeo(A.base_de_foto(foto, dl) == base and A.base_de_foto({"lista": {"tanda": "../x"}}, dl) is None, "I: la tanda sale de la foto, sin rutas raras")

    # F
    cola_f = {"items": [{"id": "p05-v1", "pieza": "p05", "tipo": "video_aroll"}, {"id": "p05-img-der", "pieza": "p05", "tipo": "imagen", "derivada_de": "p05-img-madre"},
                        {"id": "p05-img-madre", "pieza": "p05", "tipo": "imagen"}, {"id": "p06-img", "pieza": "p06", "tipo": "imagen"}]}
    chequeo(A.ids_regenerar(cola_f, "p05") == ["p05-img-madre", "p05-img-der", "p05-v1"], "F: regenerar p05 = madre → derivada → videos (y nada de p06)")

    # E
    b = A.bajo_1080(base, dl, medir)
    chequeo([x["id"] for x in b] == ["p02-a1"] and b[0]["alto"] == 1280, "E: bajo_1080 lista sólo p02-a1 (720x1280)")

    # D
    filas = [{"ProcessId": 10, "Name": "brave.exe", "CommandLine": "brave.exe --type=renderer"},
             {"ProcessId": 11, "Name": "brave.exe", "CommandLine": "brave.exe --type=gpu-process --gpu-preferences=x"},
             {"ProcessId": 12, "Name": "brave.exe", "CommandLine": "brave.exe"},
             {"ProcessId": 13, "Name": "chrome.exe", "CommandLine": "chrome.exe --type=gpu-process"}]
    chequeo(A.pids_gpu(filas) == [11], "D: sólo el brave.exe --type=gpu-process (ni renderer, ni el principal, ni otro navegador)")
    reloj = [1000.0]
    muertos, cola = [], []
    V = A.Vigia(dl, logs.append, lambda a, d: cola.append((a, d)), medir=medir, listar=lambda: filas, matar=lambda p: muertos.append(p) or True,
                ahora=lambda: reloj[0])
    V.tic(foto)
    chequeo(cola == [("captura", {"sonda": True, "pestana": 7})], "D: la sonda se encola con la corrida corriendo")
    reloj[0] += 30
    V.tic(foto)
    chequeo(len(cola) == 1, "D: la sonda no se repite antes de sonda_s")
    colgada = {**foto, "control": {"no_dibuja": {"n": 2, "t": 555, "que": "Page.getLayoutMetrics"}}}
    V.tic({**colgada, "freno_cuenta": {"motivo": "desafío"}})
    chequeo(muertos == [], "D: con un freno de cuenta (desafío/costo) NO mata nada")
    V.tic(colgada)
    chequeo(muertos == [11], "D: no_dibuja ×2 → mata el pid 11 (GPU)")
    V.tic(colgada)
    chequeo(muertos == [11], "D: el mismo episodio no la vuelve a matar")
    reloj[0] += 9
    V.tic(colgada)
    chequeo(cola[-1] == ("f5", {"forzar": True, "pestana": 7}), "D: tras la espera, F5 forzado de la pestaña de la corrida")
    reloj[0] += 30
    V.tic({**colgada, "control": {"no_dibuja": {"n": 3, "t": 999}}})
    chequeo(muertos == [11], "D: un episodio nuevo dentro del enfriamiento no la mata")
    reloj[0] += 700
    V.tic({**colgada, "control": {"no_dibuja": {"n": 2, "t": 1999}}})
    chequeo(muertos == [11, 11], "D: pasado el enfriamiento, sí")
    V2 = A.Vigia(dl, logs.append, lambda a, d: cola.append((a, d)), cfg={"gpu_auto": False}, medir=medir, listar=lambda: filas,
                 matar=lambda p: muertos.append(p) or True, ahora=lambda: reloj[0])
    n0 = len(muertos)
    V2.tic(colgada)
    chequeo(len(muertos) == n0, "D: gpu_auto false = sólo el aviso (como 0.7.2.34)")

    # C · «RETOMA SIEMPRE TÚ»: el FRENO TOTAL del inusual, sin desafío ni costo, se levanta solo tras la espera (una vez por aviso)
    from datetime import datetime
    reloj2 = [5_000_000.0]
    cola2, logs2 = [], []
    V3 = A.Vigia(dl, logs2.append, lambda a, d: cola2.append((a, d)), cfg={"piezas_cada_s": 1e9, "sonda_s": 1e9}, medir=medir,
                 listar=lambda: [], matar=lambda p: True, ahora=lambda: reloj2[0])
    t_inu = datetime.fromtimestamp(reloj2[0]).strftime("%Y-%m-%d %H:%M:%S")
    inu = {"run": {"estado": "pausa"}, "inusual": {"espera": "freno", "t": t_inu, "cuenta": "x@gmail.com"}}
    reloj2[0] += 300
    V3.tic(inu)
    chequeo(cola2 == [], "C: a los 5 min todavía espera (inusual_retoma_s 600)")
    reloj2[0] += 301
    V3.tic({**inu, "freno_cuenta": {"motivo": "desafío"}})
    chequeo(cola2 == [], "C: con un desafío / costo ≠ 0 (freno de cuenta) NO sigue: es de Leandro")
    V3.tic({**inu, "inusual": {**inu["inusual"], "espera": "cuenta"}})
    chequeo(cola2 == [], "C: la pausa «no cambio de cuenta sola» no se levanta sola")
    V3.tic(inu)
    chequeo(cola2 == [("seguir", {"avisado": True, "retoma_sola": True})], "C: pasados 10 min sin desafío → Seguir solo")
    V3.tic(inu)
    chequeo(len(cola2) == 1, "C: una sola vez por aviso")
    chequeo(any("RETOMA SIEMPRE" in l for l in logs2), "C: queda en el log del puente")

print("VEREDICTO:", "OK" if not FALLAS else f"FALLA ({len(FALLAS)})")
sys.exit(1 if FALLAS else 0)
