"""registro_renovadas.py — la CUENTA de renovadas FOUNDER: qué se entregó, qué falta editar, qué no tiene material.

Leandro 23-10 noche: «llevá una cuenta de lo que se editó/entregó y de lo que falta editar; si más tarde se añade
algo para editar, comparás con este registro» + «que sean FOUNDER». La verdad vive en `RENOVADAS-REGISTRO.json`
(raíz de EdicionClaude); `RENOVADAS-REGISTRO.md` lleva arriba la tabla que escribe este script.

    python scripts/estado/registro_renovadas.py                      # la cuenta: falta editar · entregadas · sin material
    python scripts/estado/registro_renovadas.py --comparar "H60=editar H63=editar H64=falta H65=editar"
        # lectura NUEVA del artifact (estados: entrego | editar | falta) contra el registro → qué cambió
    python scripts/estado/registro_renovadas.py --comparar "..." --guardar   # además la asienta (json + md)
    python scripts/estado/registro_renovadas.py --md                 # reescribe sólo la tabla del .md

En la lectura alcanza con poner las H FOUNDER que se vieron; una H que no está en el registro sale como NUEVA.
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
JSON = RAIZ / "RENOVADAS-REGISTRO.json"
MD = RAIZ / "RENOVADAS-REGISTRO.md"
ESTADOS = ("entrego", "editar", "falta")
INI, FIN = "<!-- CUENTA-FOUNDER (la escribe registro_renovadas.py) -->", "<!-- /CUENTA-FOUNDER -->"


def _num(h):
    return int(h[1:])


def cargar():
    return json.loads(JSON.read_text(encoding="utf-8"))


def pendientes(ren):
    return [h for h in sorted(ren, key=_num) if ren[h]["estado"] == "editar" and not ren[h].get("hecha")]


def cuenta(reg):
    ren = reg["renovadas"]
    pend = pendientes(ren)
    hechas_marcadas = [h for h in ren if ren[h]["estado"] == "editar" and ren[h].get("hecha")]
    entregadas = [h for h in sorted(ren, key=_num) if ren[h]["estado"] == "entrego"]
    faltan = [h for h in sorted(ren, key=_num) if ren[h]["estado"] == "falta"]
    out = [f"Renovadas FOUNDER · registro {reg['actualizado']} · {len(ren)} en total",
           f"FALTA EDITAR ({len(pend)}):"]
    out += [f"  {h:<4} sem {ren[h]['semana']} {ren[h]['dia']:<9} {ren[h]['nota']}" for h in pend]
    if hechas_marcadas:
        out.append(f"  (el artifact también marca «editar»: {', '.join(sorted(hechas_marcadas, key=_num))} · ya HECHAS según Leandro)")
    out.append(f"ENTREGADAS ({len(entregadas)}): {' '.join(entregadas)}")
    out.append(f"SIN MATERIAL DE GONZA ({len(faltan)}): {' '.join(faltan)}")
    if reg.get("fuera_de_la_cuenta"):
        out.append(f"Fuera de la cuenta: {reg['fuera_de_la_cuenta']}")
    return "\n".join(out)


def leer_lectura(texto):
    nuevo = {}
    for h, e in re.findall(r"\b(H\d+)\s*[=:]\s*([a-zA-ZóÓ]+)", texto):
        e = e.lower().replace("ó", "o")
        e = {"entregado": "entrego", "entregada": "entrego", "edicion": "editar", "faltagonza": "falta"}.get(e, e)
        if e not in ESTADOS:
            sys.exit(f"estado desconocido {h}={e} (usar {' | '.join(ESTADOS)})")
        nuevo[h.upper()] = e
    if not nuevo:
        sys.exit("lectura vacía: formato «H60=editar H63=entrego …»")
    return nuevo


def comparar(reg, nuevo):
    ren = reg["renovadas"]
    lineas, cambios = [], {}
    for h in sorted(nuevo, key=_num):
        e = nuevo[h]
        if h not in ren:
            lineas.append(f"  NUEVA en el artifact  {h} = {e}" + ("   ← PARA EDITAR" if e == "editar" else ""))
            cambios[h] = e
            continue
        antes = ren[h]["estado"]
        if antes == e:
            continue
        cambios[h] = e
        if e == "editar":
            que = "PARA EDITAR (llegó material de Gonza)" if antes == "falta" else "VOLVIÓ a editar (¿corrección?)"
        elif e == "entrego":
            que = "ENTREGADA"
        else:
            que = "pasó a «falta Gonza» (¿se borró la carpeta?)"
        lineas.append(f"  {h:<4} {antes} → {e}   {que}")
    no_vistas = [h for h in pendientes(ren) if h not in nuevo]
    if no_vistas:
        lineas.append(f"  (pendientes del registro que no vinieron en la lectura: {' '.join(no_vistas)})")
    return (lineas or ["  sin cambios contra el registro"]), cambios


def tabla_md(reg):
    ren = reg["renovadas"]
    filas = ["| H | semana · día | estado | nota |", "|---|---|---|---|"]
    orden = {"editar": 0, "entrego": 1, "falta": 2}
    for h in sorted(ren, key=lambda h: (orden[ren[h]["estado"]] + (0.5 if ren[h].get("hecha") else 0), _num(h))):
        r = ren[h]
        est = {"editar": "**FALTA EDITAR**", "entrego": "entregó", "falta": "falta Gonza"}[r["estado"]]
        if r.get("hecha"):
            est = "hecha (artifact: editar)"
        filas.append(f"| {h} | {r['semana']} · {r['dia']} | {est} | {r['nota']} |")
    pend = pendientes(ren)
    cab = (f"## Cuenta FOUNDER · {reg['actualizado']} · falta editar: {', '.join(pend) or '—'}\n"
           f"> Fuente: {reg['fuente']}. Datos en `RENOVADAS-REGISTRO.json`; comparar una lectura nueva con "
           f"`python scripts/estado/registro_renovadas.py --comparar \"H60=editar …\"`.\n")
    pie = f"\nFuera de la cuenta: {reg['fuera_de_la_cuenta']}\n" if reg.get("fuera_de_la_cuenta") else ""
    return f"{INI}\n{cab}\n" + "\n".join(filas) + f"\n{pie}{FIN}"


def escribir_md(reg):
    txt = MD.read_text(encoding="utf-8") if MD.exists() else ""
    bloque = tabla_md(reg)
    if INI in txt and FIN in txt:
        txt = txt[:txt.index(INI)] + bloque + txt[txt.index(FIN) + len(FIN):]
    else:
        partes = txt.split("\n", 1)
        txt = partes[0] + "\n\n" + bloque + "\n\n" + (partes[1] if len(partes) > 1 else "")
    MD.write_text(txt, encoding="utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--comparar", help="lectura nueva: «H60=editar H63=entrego …»")
    ap.add_argument("--guardar", action="store_true", help="con --comparar: asienta los cambios en json + md")
    ap.add_argument("--md", action="store_true", help="reescribe la tabla del .md desde el json")
    a = ap.parse_args()
    reg = cargar()
    if a.comparar:
        nuevo = leer_lectura(a.comparar)
        lineas, cambios = comparar(reg, nuevo)
        print("Lectura nueva contra el registro del", reg["actualizado"])
        print("\n".join(lineas))
        if a.guardar and cambios:
            for h, e in cambios.items():
                r = reg["renovadas"].setdefault(h, {"semana": "?", "dia": "?", "estado": e, "nota": "nueva (completar)"})
                r["estado"] = e
                if e != "editar":
                    r.pop("hecha", None)
            reg["actualizado"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
            JSON.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            escribir_md(reg)
            print(f"asentado: {len(cambios)} cambio(s) → {JSON.name} + {MD.name}")
        return 0
    if a.md:
        escribir_md(reg)
        print(f"tabla escrita en {MD.name}")
        return 0
    print(cuenta(reg))
    return 0


if __name__ == "__main__":
    sys.exit(main())
