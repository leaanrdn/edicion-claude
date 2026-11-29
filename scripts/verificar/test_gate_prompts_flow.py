# -*- coding: utf-8 -*-
"""test_gate_prompts_flow.py — (01-11, HERRAMIENTA gate-prompts) gate de prompts de Flow: casos reales + unitarios.

Fixtures en `fixtures_gate_prompts/` (copias de Downloads, NO se tocan allá):
  h67-r3-viejo-3010.md · h69-r3-viejo-3110.md   docs con los errores de CUADRO 0 que encontró Leandro (30/31-10)
  h66-r4-borrador.md                             el baúl («cierra el baúl» + video «closes the trunk»)
  h66-r2-con-analogias-2910.md                   tablero/alarma, cable/lamparita, panal, ciudad (29-10)
  h67-r2-ad5-pendulo-bosque-CONSTRUIDO.md        reloj de péndulo + bosque nevado: CONSTRUIDO desde la ficha (los
                                                 prompts reales sólo se pasaron en el chat)
  h67-r3-corregido-0111.md · h69-r3-corregido-0111.md   los corregidos de hoy (H67 R3 n.º 5 «ceba un mate» = hallazgo REAL)
Uso: python scripts/verificar/test_gate_prompts_flow.py   (rc 0 = todo OK)
"""
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.stdout.reconfigure(encoding="utf-8")
import gate_prompts_flow as g  # noqa: E402

FIX = AQUI / "fixtures_gate_prompts"
OK = []
MAL = []


def chk(nombre, cond, detalle=""):
    (OK if cond else MAL).append(nombre)
    print(("  ok   " if cond else "  FALLA ") + nombre + ("" if cond else f"  → {detalle}"))


def rojos(H, regla=None):
    return {h["clip"] for h in H if h["nivel"] == g.ROJO and (regla is None or regla in h["regla"])}


def amarillos(H, regla=None):
    return {h["clip"] for h in H if h["nivel"] == g.AMARILLO and (regla is None or regla in h["regla"])}


def doc(clips, extra=""):
    """arma un doc mínimo: clips = [(id, oracion|None, imagen|None, video, notas)]"""
    out = ["# prueba", extra, ""]
    for cid, ora, img, vid, notas in clips:
        out += [f"## {cid} · ad1 · ACTING · prueba → `x.mp4`", ""]
        if ora:
            out += [f"<p class=\"oracion\"><span style='color:#888'>Oración:</span> {ora}</p>", ""]
        out += [notas, ""] if notas else []
        if img is not None:
            out += ["Nanobanana Pro", "", "```", img, "```", ""]
        out += ["Veo 3.1 Lite", "", "```", vid, "```", ""]
    return "\n".join(out)


TMP = Path(tempfile.mkdtemp(prefix="test_gate_prompts_"))


def correr(texto, nombre="caso.md"):
    p = TMP / nombre
    p.write_text(texto, encoding="utf-8")
    return g.revisar(p)[0]


print("── fixtures reales")
H, n = g.revisar(FIX / "h67-r3-viejo-3010.md")
r0 = rojos(H, "cuadro 0")
esperado = {"1", "2", "3", "4", "9", "10", "13", "15"}
chk("H67 R3 viejo: cuadro 0 ROJO en 1·2·3·4·9·10·13 (7 de 8 por léxico)", {"1", "2", "3", "4", "9", "10", "13"} <= r0, r0)
chk("H67 R3 viejo: n.º 15 (músculo que se contrae) al menos AMARILLO", "15" in r0 | amarillos(H, "cuadro 0"), H)
chk("H67 R3 viejo: ningún esperado sin marca", esperado <= r0 | amarillos(H, "cuadro 0"))
chk("H67 R3 viejo: «Static camera» ROJO", len(rojos(H, "Static camera")) >= 10)

H, n = g.revisar(FIX / "h69-r3-viejo-3110.md")
r0 = rojos(H, "cuadro 0")
chk("H69 R3 viejo: cuadro 0 ROJO en 1·2·3·4·10·13·14 (7 de 7)", {"1", "2", "3", "4", "10", "13", "14"} <= r0, r0)

H, n = g.revisar(FIX / "h66-r4-borrador.md")
chk("H66 R4 borrador: n.º 4 baúl ROJO", "4" in rojos(H, "cuadro 0 (cerrar"), H)

H, n = g.revisar(FIX / "h67-r2-ad5-pendulo-bosque-CONSTRUIDO.md")
chk("H67 R2 ad5 (construido): n.º 13 reloj/péndulo y 14 bosque/nieve ROJO", rojos(H, "analogía") == {"13", "14"}, H)

H, n = g.revisar(FIX / "h66-r2-con-analogias-2910.md")
chk("H66 R2 con analogías: 7b·8b·10b·15 ROJO", {"7b", "8b", "10b", "15"} <= rojos(H, "analogía"), rojos(H, "analogía"))

H, n = g.revisar(FIX / "h69-r3-corregido-0111.md")
chk("H69 R3 corregido 01-11: VERDE (0 rojos)", not rojos(H), [g.formatear(h) for h in H if h["nivel"] == g.ROJO])
H, n = g.revisar(FIX / "h67-r3-corregido-0111.md")
chk("H67 R3 corregido 01-11: único rojo = n.º 5 «ceba un mate» (hallazgo REAL)",
    [(h["clip"], "llenar" in h["regla"] or "cebar" in h["regla"]) for h in H if h["nivel"] == g.ROJO] == [("5", True)],
    [g.formatear(h) for h in H if h["nivel"] == g.ROJO])

print("── cámara")
H = correr(doc([("1", "x", "Render 3d: un frasco.", "Macro static shot. The bottle sits on the table.", "")]))
chk("«Macro static shot.» permitido", not H, H)
for v in ("static camera on tripod. The man waits.", "Static Camera. The man waits.", "Very slow push-in. The ear glows.",
          "Slow camera push-in. The ear glows.", "Slow push-in. The ear glows.", "Push in slowly. The ear glows."):
    H = correr(doc([("1", "x", "Render 3d: oído.", v, "")]))
    chk(f"ROJO cámara: «{v[:28]}…»", "1" in rojos(H, "cámara"), H)
H = correr(doc([("1", "x", "ugc, iphone shot. Hombre sentado.", "Static camera. The man waits.", "")]))
chk("arreglo persona = «Handheld shot.»", any("Handheld shot" in h["arreglo"] for h in H), H)
H = correr(doc([("1", "x", "Render 3d: oído.", "Push in. The ear glows.", ""),
                ("2", "x", "Hombre.", "Handheld shot. The man waits.", ""),
                ("3", "x", "Hombre.", "Handheld POV. Hands on the table.", ""),
                ("4", "x", "Calle.", "Tracking shot following the man. He walks.", "")]))
chk("aperturas de la lista: sin hallazgos", not H, H)
H = correr(doc([("1", "x", "Hombre.", "Handheld selfie. The man talks.", "")]))
chk("«Handheld selfie.» fuera de lista = AMARILLO (no frena)", amarillos(H, "apertura") == {"1"} and not rojos(H), H)
# 29-11 (Leandro): en réplicas la apertura copia la cámara MEDIDA de la ref (camara_plano.py) → esas aperturas valen
H = correr(doc([("1", "x", "Hombre.", "Locked-off tripod shot. The man waits.", ""),
                ("2", "x", "Hombre.", "Pan left. The man waits.", ""),
                ("3", "x", "Hombre.", "Pan right. The man waits.", ""),
                ("4", "x", "Hombre.", "Tilt up. The man waits.", ""),
                ("5", "x", "Hombre.", "Tilt down. The man waits.", ""),
                ("6", "x", "Render 3d: oído.", "Pull back. The ear glows.", "")]))
chk("aperturas de réplica (Locked-off tripod / Pan / Tilt / Pull back): sin hallazgos", not H, H)
H = correr(doc([("1", "x", "Hombre.", "Locked-off static camera. The man waits.", "")]))
chk("«…static camera» sigue ROJO aunque diga locked-off", "1" in rojos(H, "cámara"), H)

print("── cuadro 0")
H = correr(doc([("4", "x", "ugc, iphone shot. Hombre, cierra el baúl del auto.", "Handheld shot. The man closes the car trunk.", "")]))
chk("imagen que HACE la acción (cierra) → ROJO", "4" in rojos(H, "cuadro 0"), H)
H = correr(doc([("4", "x", "ugc, iphone shot. Hombre, el baúl cerrado del auto.", "Handheld shot. The man closes the car trunk.", "")]))
chk("imagen con el estado FINAL (cerrado) → ROJO", "4" in rojos(H, "cuadro 0"), H)
H = correr(doc([("4", "x", "ugc, iphone shot. Hombre, el baúl del auto bien abierto, la mano en la tapa.",
                 "Handheld shot. The man closes the car trunk.", "")]))
chk("imagen con el estado INICIAL (abierto) → sin hallazgo", not H, H)
H = correr(doc([("4", "x", "ugc, iphone shot. Hombre junto a su auto en la vereda.", "Handheld shot. The man closes the car trunk.", "")]))
chk("imagen sin ninguno de los dos → AMARILLO DUDOSO", amarillos(H, "DUDOSO") == {"4"} and not rojos(H), H)
H = correr(doc([("2", "x", "Mujer sentada, con los anteojos en la mano, todavía sin ponérselos.",
                 "Handheld shot. The woman puts on her glasses.", "")]))
chk("negación «todavía sin ponérselos» → sin hallazgo", not H, H)
H = correr(doc([("12", "x", "Hombre sentado en el sillón, mira al frente, no se toca la oreja.",
                 "Handheld shot. The man rubs his face.", "")]))
chk("negación «no se toca la oreja» no cuenta como acción", not rojos(H), H)
H = correr(doc([("11", "x", "Render 3d: cientos de orejas doradas en filas, algunas encendidas con luz dorada.",
                 "Push in. The golden ears light up one after another.", "")]))
chk("estado parcial «algunas encendidas» → no ROJO", not rojos(H), H)
H = correr(doc([("3", "x", "Render 3d: glóbulos rojos sueltos, fondo gris carbón.", "Push in. The red blood cells lose their color.", "")]))
chk("«fondo gris carbón» no es el estado final", not rojos(H), H)
H = correr(doc([("2", "x", "Primer plano de un par de pantuflas junto a la cama, sin personas ni caras.",
                 "Handheld shot. A pair of feet slides out of the slippers.", "")]))
chk("imagen «sin personas» y el video mueve pies → ROJO", "2" in rojos(H, "no está en la imagen"), H)
H = correr(doc([("7", "x", "Render 3d: cabeza translúcida, destellos rojos en el oído interno.",
                 "Push in. Small red flashes keep flickering inside the inner ear.", "")]))
chk("acción CONTINUA («keep flickering») no dispara", not H, H)
H = correr(doc([("1", "x", "ugc, iphone shot. Hombre, cierra el baúl del auto.", "Handheld shot. The man closes the car trunk.", ""),
                ("2", "x", None, "Handheld shot. The man walks away from the car.",
                 "Nanobanana Pro: NO hace falta, se usa la imagen del n.º 1."),
                ("3", "x", None, "Handheld shot. The man closes the car trunk again.",
                 "Nanobanana Pro: NO hace falta, se usa la imagen del n.º 1.")]))
chk("clip sin imagen propia usa la del n.º 1 (y la nombra)",
    "3" in rojos(H, "cuadro 0") and any("imagen del n.º 1" in h["texto"] for h in H if h["clip"] == "3"), H)
H = correr(doc([("4", "x", "ugc, iphone shot. Hombre, cierra el baúl del auto.", "Handheld shot. The man closes the car trunk.",
                 "CUADRO 0 DECLARADO: Leandro quiere el baúl a medio cerrar")]))
chk("«CUADRO 0 DECLARADO:» exime el cuadro 0", not rojos(H), H)

print("── analogías")
base = ("10b", "Hay un zumbido que no para nunca.", "Render 3d: panal de abejas de cera dorada.", "Push in. The bees move.")
H = correr(doc([base + ("",)]))
chk("panal sin nombrarse en la oración → ROJO", "10b" in rojos(H, "analogía"), H)
H = correr(doc([(base[0], "Es como un panal de abejas en el oído.", base[2], base[3], "")]))
chk("panal NOMBRADO en la oración → sin hallazgo", not rojos(H, "analogía"), H)
H = correr(doc([base + ("EXCEPCIÓN DECLARADA: Leandro lo pidió así",)]))
chk("«EXCEPCIÓN DECLARADA:» exime la analogía", not rojos(H, "analogía"), H)
H = correr(doc([("1", None, "Render 3d: reloj de péndulo dorado.", "Push in. The pendulum swings.", "")]))
chk("sin oración ni cita → AMARILLO (no frena)", amarillos(H, "analogía") == {"1"} and not rojos(H), H)
H = correr(doc([("8", "Si pasaste los 40…", "Hombre frente a una torta con velas encendidas, luz de vela.",
                 "Handheld shot. The man blows out the candles.", ""),
                ("10", "Andá a la causa.", "Pareja caminando por la rambla frente al mar.", "Handheld shot. The couple walks.", ""),
                ("14", "x", "Render 3d: sobre el mostrador una pila alta de cajitas blancas.", "Push in. A box slides.", ""),
                ("11", "x", "Manos que abren un sobre de papel madera con hojas secas.", "Handheld shot. The hands open the envelope.", "")]))
chk("escenografía literal (velas de torta, frente al mar, pila de cajitas, un sobre) → sin analogía", not rojos(H, "analogía"), H)
H = correr(doc([("5", "El oído se va apagando.", "Render 3d: una vela que se apaga sola.", "Push in. The candle flame goes out.", "")]))
chk("«vela que se apaga» (metáfora de Leandro) → ROJO", "5" in rojos(H, "analogía"), H)

print("── CLI y PDF")
vacio = TMP / "sin-prompts.md"
vacio.write_text("# nada\n\ntexto sin prompts\n", encoding="utf-8")
r = subprocess.run([sys.executable, str(AQUI / "gate_prompts_flow.py"), str(vacio)], capture_output=True, text=True, encoding="utf-8")
chk("doc sin prompts → rc 0", r.returncode == 0, r.stdout + r.stderr)
r = subprocess.run([sys.executable, str(AQUI / "gate_prompts_flow.py"), str(FIX / "h66-r4-borrador.md")],
                   capture_output=True, text=True, encoding="utf-8")
chk("CLI con rojo → rc 1 y línea «ROJO … n.º 4 · …»", r.returncode == 1 and "ROJO     n.º 4 · cuadro 0" in r.stdout, r.stdout[-400:])
r = subprocess.run([sys.executable, str(AQUI / "gate_prompts_flow.py"), str(TMP / "no-existe.md")], capture_output=True, text=True,
                   encoding="utf-8")
chk("CLI con archivo inexistente → rc 2", r.returncode == 2, r.stdout)

PDF = AQUI.parent / "pdf" / "prompts_md_a_pdf.py"
rojo_md = TMP / "prueba-PROMPTS.md"
rojo_md.write_text(doc([("1", "x", "Render 3d: oído.", "Static camera. The ear glows.", "")]), encoding="utf-8")
r = subprocess.run([sys.executable, str(PDF), str(rojo_md)], capture_output=True, text=True, encoding="utf-8", timeout=60)
chk("prompts_md_a_pdf con ROJO → rc 1, sin .html ni .pdf",
    r.returncode == 1 and not rojo_md.with_suffix(".pdf").exists() and not rojo_md.with_suffix(".html").exists()
    and "NO se renderiza" in r.stdout, r.stdout[-500:] + r.stderr[-300:])
r = subprocess.run([sys.executable, str(PDF), "--help"], capture_output=True, text=True, encoding="utf-8", timeout=60)
chk("prompts_md_a_pdf --help → rc 0 (ya no lo toma como ruta)", r.returncode == 0 and "gate_prompts_flow" in r.stdout, r.stdout + r.stderr)

print(f"\n{len(OK)}/{len(OK) + len(MAL)} OK" + (f" · FALLAN: {MAL}" if MAL else ""))
sys.exit(1 if MAL else 0)
