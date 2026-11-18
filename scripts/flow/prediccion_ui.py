"""Predecir la interfaz de Google Flow y capturar sólo donde hace falta (Leandro 11-11).

Antes de cada clic se predice qué tiene que aparecer (la predicción de cada acción está en ACCIONES).
La captura lo verifica y se anota acierto o fallo:
  - con RACHA aciertos seguidos, esa acción ya no lleva captura propia: va dentro del browser_batch
    sin screenshot, y la verifica la próxima captura que igual haga falta;
  - un fallo se anota con lo que apareció de verdad, corta la racha (vuelve a VERIFICAR) y queda
    para el PROCEDIMIENTO.
Las de NUNCA siempre llevan captura: protegen los videos, el freno y lo que se elige mirando.

  python -P scripts/flow/prediccion_ui.py ver
  python -P scripts/flow/prediccion_ui.py anotar p1 abrir-tarjeta=ok volver=ok "renombrar=falla:el título no tomó el foco"
  python -P scripts/flow/prediccion_ui.py fallas          (todas las notas de fallo, para pasarlas al procedimiento)
"""
import csv
import datetime
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent
CSV = AQUI / "prediccion_ui.csv"
RACHA = 3
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # 11-11: sin PYTHONIOENCODING fallaba al anotar

ACCIONES = {
    "vista-imagenes": "clic en «Imágenes» (barra izq.) → grilla sólo de imágenes, lo más nuevo arriba",
    "vista-videos": "clic en «Vídeos» → filas de video, la más nueva arriba",
    "abrir-tarjeta": "clic en una miniatura → detalle: imagen grande, título arriba a la izq., ← en (24,24). ⚠ si la otra pestaña está generando, la grilla se corre y abre OTRA: confirmá título/prompt antes de renombrar",
    "volver": "← (24,24) → la grilla, en la misma vista",
    "renombrar": "triple-clic en el título (100,24) + nombre + Enter → el título muestra el nombre nuevo",
    "modo-imagen": "ajustes del composer → chip «Nano Banana 2.1 · 9:16 · ×2»",
    "modo-video": "ajustes del composer → chip Video · Fotogramas · 9:16 · Veo 3.1 - Lite [Lower Priority] · ×N",
    "buscar-activos": "«+» del composer → «Buscar activos» → panel con campo de búsqueda",
    "escribir-busqueda": "tipear el nombre → el panel filtra a ese nombre. ⚠ tipear sin el campo con foco escribe en la grilla y dispara atajos (11-11 cambió la vista a lista)",
    "agregar-instruccion": "«Agregar a la instrucción» → el panel se cierra y la miniatura aparece en el composer 1–3 s DESPUÉS (capturá después de esa espera, no al toque)",
    "quitar-referencia": "✕ sobre la miniatura del composer → la miniatura desaparece",
    "fotograma-iniciar": "clic en la miniatura «Iniciar» → se vacía → 2.º clic abre el selector",
    "cerrar-popover": "Escape → se cierra el menú o popover sin cambiar nada",
    "vista-lista": "botón de vista → lista: cada par de imágenes con su prompt a la derecha (sirve para identificar etiquetas)",
}

NUNCA = {
    "foco-composer": "zoom al cursor antes de ctrl+a/Delete (el 1.er clic a veces no toma foco; Delete con el foco afuera es peligroso)",
    "texto-pegado": "zoom al comienzo del texto pegado antes de enviar un VIDEO",
    "nombre-fotograma": "zoom al nombre del fotograma antes de enviar (prefijos B1 / B10…B19)",
    "post-envio": "captura ~8 s después de CADA envío: freno «actividad inusual»",
    "cupos-listo": "captura antes de cada envío de video: LISTO y cupos se anotan mirando (video tras video, la captura post-envío del anterior ES ésta: no se saca otra)",
    "elegir-imagen": "elegir la mejor de las 2 es mirar",
}

CAMPOS = ["fecha", "hora", "agente", "accion", "resultado", "nota"]


def leer():
    if not CSV.exists():
        return []
    with CSV.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def estado(filas):
    por = {}
    for r in filas:
        a = por.setdefault(r["accion"], {"ok": 0, "falla": 0, "racha": 0, "nota": ""})
        if r["resultado"] == "ok":
            a["ok"] += 1
            a["racha"] += 1
        else:
            a["falla"] += 1
            a["racha"] = 0
            a["nota"] = r["nota"]
    return por


def ver():
    por = estado(leer())
    print(f"SALTEAR = {RACHA}+ aciertos seguidos: sin captura propia (va en el batch). VERIFICAR = captura y anotá.")
    nombres = list(ACCIONES) + [a for a in por if a not in ACCIONES]
    for acc in nombres:
        a = por.get(acc, {"ok": 0, "falla": 0, "racha": 0, "nota": ""})
        est = "SALTEAR  " if a["racha"] >= RACHA else "VERIFICAR"
        pred = ACCIONES.get(acc, "(acción nueva)")
        linea = f"{est} {acc:<20} {a['ok']}✓ {a['falla']}✗ racha {a['racha']} · {pred}"
        if a["nota"]:
            linea += f"\n          último fallo: {a['nota']}"
        print(linea)
    print("NUNCA se saltean:")
    for acc, por_que in NUNCA.items():
        print(f"  {acc:<18} {por_que}")


def anotar(agente, items):
    ahora = datetime.datetime.now()
    nuevas = []
    for it in items:
        if "=" not in it:
            sys.exit(f"formato: accion=ok | accion=falla:qué apareció  (vino «{it}»)")
        acc, res = it.split("=", 1)
        acc = acc.strip()
        nota = ""
        if res.startswith("falla"):
            nota = res.split(":", 1)[1].strip() if ":" in res else ""
            res = "falla"
            if not nota:
                sys.exit(f"{acc}: un fallo lleva qué apareció de verdad (accion=falla:<qué>)")
        elif res != "ok":
            sys.exit(f"{acc}: resultado ok o falla:<qué apareció>")
        if acc in NUNCA:
            print(f"{acc}: no se anota, va SIEMPRE con captura ({NUNCA[acc]})")
            continue
        if acc not in ACCIONES:
            print(f"{acc}: acción nueva (anotada; Opus le pone la predicción)")
        nuevas.append({"fecha": ahora.strftime("%Y-%m-%d"), "hora": ahora.strftime("%H:%M:%S"),
                       "agente": agente, "accion": acc, "resultado": res, "nota": nota})
    if not nuevas:
        return
    existe = CSV.exists()
    with CSV.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        if not existe:
            w.writeheader()
        w.writerows(nuevas)
    por = estado(leer())
    for acc in dict.fromkeys(n["accion"] for n in nuevas):
        a = por[acc]
        est = "SALTEAR" if a["racha"] >= RACHA else "VERIFICAR"
        print(f"{acc}: {est} (racha {a['racha']}, {a['ok']}✓ {a['falla']}✗)")


def fallas():
    for r in leer():
        if r["resultado"] == "falla":
            print(f"{r['fecha']} {r['hora']} {r['agente']} {r['accion']}: {r['nota']}")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("ver", "anotar", "fallas"):
        sys.exit(__doc__)
    if sys.argv[1] == "ver":
        ver()
    elif sys.argv[1] == "fallas":
        fallas()
    else:
        if len(sys.argv) < 4:
            sys.exit("anotar <p1|p2|…> accion=ok …")
        anotar(sys.argv[2], sys.argv[3:])
