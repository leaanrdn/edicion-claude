# -*- coding: utf-8 -*-
"""test_ventana_fija_0723.py — (0.7.2.23, Leandro 20-11 «que la ventana de google Flow SIEMPRE esté adelante de todo, no completa,
sino redimensionada a 1/3 (dividido horizontalmente) de la pantalla del lado derecho. ponlo en cola flow»)

La ventana de Brave con la pestaña de Cola Flow queda FIJA arriba de todo (WS_EX_TOPMOST de verdad, no el «subir y soltar» de
subir_brave_sin_foco.ps1), normal (ni maximizada ni minimizada), pegada a la DERECHA del área de trabajo de su monitor, con todo
el alto y 1/3 del ancho + VENTANA_EXTRA_PX (Leandro 20-11 «que no sea 1/3 solo, sino que ocupe 100px más»).
(Leandro 20-11 «que la pestaña de Flow sea en una ventana particular. NUNCA agarrar una ventana ya abierta») Sólo se ubica y se
fija una ventana PROPIA (la creó Cola Flow: `abrir`, o la mudanza al Empezar/Seguir) con UNA pestaña; una ajena (la de Leandro)
no se toca nunca, y si la que estaba fija deja de ser propia y sola, se suelta.
La extensión sólo DICE cuál es (foto.ventana_corrida: bounds en DIP + windowId + título + propia + pestañas); el puente
(ventana_flow.py, user32) la busca por ese rectángulo, la ubica y la fija SIN activarla, y la vuelve a poner si alguien la mueve,
la maximiza, la minimiza o le saca el «siempre arriba». `ajustes --ventana-fija no` la suelta (HWND_NOTOPMOST) y deja de moverla.

Prueba: el cálculo del rectángulo (1920×1032 → 1180,0 740×1032; otro monitor al 125 %; barra a la izquierda), el match de la
ventana por rectángulo con 2 candidatas (escala, minimizada, título, ambigua), la idempotencia (ya bien = ni un SetWindowPos)
con una ventana de mentira, la ventana ajena (no se toca), el lugar para crear la propia (objetivo, en DIP), el rectángulo REAL
en `estado`, que nunca se usa nada que active, y la CLI / la extensión (comun.js de verdad con node; lo de chrome.windows lo
prueba la maqueta v2l: v2l-ventana-ajena y las v2l-abrir-*).
Forma copiada de test_puente_acceso_0720.py (casa temporal COLA_FLOW_HOME antes del import · encargar de mentira).
"""
import contextlib
import copy
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

CASA_PRUEBA = tempfile.mkdtemp(prefix="cf-ventana-0723-")
os.environ["COLA_FLOW_HOME"] = CASA_PRUEBA   # ANTES del import: CASA / puente.log salen de acá
os.environ["COLA_FLOW_SONAR"] = "0"

FLOW = Path(__file__).resolve().parents[1] / "flow"
sys.path.insert(0, str(FLOW))
EXT = FLOW / "extension-v2"
COMUN = EXT / "comun.js"
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import puente_flow as PF  # noqa: E402

chk("la casa del puente es la de la prueba", str(PF.CASA) == CASA_PRUEBA, str(PF.CASA))
VF = getattr(PF, "VF", None)
chk("el puente carga ventana_flow.py (al lado, como puente_control.py)", VF is not None)
if VF is None:
    print(f"\n✗ {len(fallas)} falla(s)")
    sys.exit(1)

# ── 1) el rectángulo: pegado a la DERECHA del ÁREA DE TRABAJO (sin la barra de tareas), todo el alto, 1/3 + 100 px de ancho ──
chk("VENTANA_EXTRA_PX = 100 (px de pantalla; Leandro 20-11 «que ocupe 100px más»)", getattr(VF, "VENTANA_EXTRA_PX", None) == 100, str(getattr(VF, "VENTANA_EXTRA_PX", None)))
zd = getattr(VF, "zona_derecha", lambda t: None)
chk("1920×1032 (barra abajo) → 1180,0 740×1032", zd((0, 0, 1920, 1032)) == (1180, 0, 740, 1032), str(zd((0, 0, 1920, 1032))))
chk("otro monitor (a la derecha, 125 %: 2560×1392 px) → 3527,0 953×1392", zd((1920, 0, 4480, 1392)) == (3527, 0, 953, 1392), str(zd((1920, 0, 4480, 1392))))
chk("barra a la izquierda (48 px) → 1196,0 724×1080", zd((48, 0, 1920, 1080)) == (1196, 0, 724, 1080), str(zd((48, 0, 1920, 1080))))
chk("los bordes invisibles de Windows (7,0,7,7) se suman afuera: 1173,0 754×1039", VF.con_bordes((1180, 0, 740, 1032), (7, 0, 7, 7)) == (1173, 0, 754, 1039))
bt = getattr(VF, "bordes_tipicos", lambda s: None)
chk("bordes típicos (sin medir): 7,0,7,7 al 100 % · 9,0,9,9 al 125 %", bt(1.0) == (7, 0, 7, 7) and bt(1.25) == (9, 0, 9, 9), f"{bt(1.0)} {bt(1.25)}")
od = getattr(VF, "objetivo_dip", lambda *a: None)
chk("objetivo para chrome.windows.create (DIP, con bordes): 100 % → 1173,0 754×1039", od((0, 0, 1920, 1032), 1.0) == {"left": 1173, "top": 0, "width": 754, "height": 1039},
    str(od((0, 0, 1920, 1032), 1.0)))
chk("objetivo al 125 % (principal 2400×1290 px): px 1491,0 918×1299 → DIP 1193,0 734×1039", od((0, 0, 2400, 1290), 1.25) == {"left": 1193, "top": 0, "width": 734, "height": 1039},
    str(od((0, 0, 2400, 1290), 1.25)))


# ── 2) cuál es la ventana: por el rectángulo que dice la extensión (2 candidatas) ──
def cand(hwnd, rect, titulo, marco=None, escala=1.0, iconic=False, zoomed=False, topmost=False, normal=None, trabajo=(0, 0, 1920, 1032)):
    x, y, w, h = rect
    return {"hwnd": hwnd, "rect": rect, "marco": marco or (x + 7, y, w - 14, h - 7), "normal": normal or rect, "iconic": iconic,
            "zoomed": zoomed, "topmost": topmost, "titulo": titulo, "escala": escala, "trabajo": trabajo}


WA = cand(101, (-8, -8, 1936, 1048), "(8) WhatsApp - Brave", marco=(0, 0, 1920, 1032), zoomed=True)
FL = cand(202, (200, 100, 1000, 800), "Flow - Brave")
rep = {"windowId": 7, "left": 200, "top": 100, "width": 1000, "height": 800, "state": "normal", "titulo": "Flow", "propia": True, "pestanas": 1}
chk("2 ventanas de Brave: elige la del rectángulo de la extensión", VF.elegir(rep, [WA, FL]) == (202, None), str(VF.elegir(rep, [WA, FL])))
repWA = {"windowId": 3, "left": -8, "top": -8, "width": 1936, "height": 1048, "state": "maximized", "titulo": "(8) WhatsApp", "propia": True, "pestanas": 1}
chk("la maximizada también se encuentra (rect con bordes invisibles)", VF.elegir(repWA, [WA, FL])[0] == 101, str(VF.elegir(repWA, [WA, FL])))
FL125 = cand(303, (250, 125, 1250, 1000), "Flow - Brave", escala=1.25)
chk("escala 125 %: DIP 200,100 1000×800 = px 250,125 1250×1000", VF.elegir(rep, [WA, FL125])[0] == 303, str(VF.elegir(rep, [WA, FL125])))
MIN = cand(404, (-32000, -32000, 160, 28), "Flow - Brave", iconic=True, normal=(1173, 0, 754, 1039))
repMin = {"windowId": 7, "left": 1173, "top": 0, "width": 754, "height": 1039, "state": "minimized", "titulo": "Flow", "propia": True, "pestanas": 1}
chk("minimizada: se busca por su lugar «normal» (GetWindowPlacement)", VF.elegir(repMin, [WA, MIN])[0] == 404, str(VF.elegir(repMin, [WA, MIN])))
GEM = cand(505, (200, 100, 1000, 800), "Gmail - Brave")
chk("dos en el mismo lugar: desempata el título de la pestaña activa", VF.elegir(rep, [GEM, FL])[0] == 202, str(VF.elegir(rep, [GEM, FL])))
GEM2 = cand(606, (200, 100, 1000, 800), "Flow - Brave")
h, mot = VF.elegir(rep, [FL, GEM2])
chk("dos iguales (lugar y título): ninguna, con el motivo (nunca adivina)", h is None and bool(mot) and "2" in mot, repr(mot))
chk("dos iguales, una es la que ya estaba fija: ésa", VF.elegir(rep, [FL, GEM2], recordada=606)[0] == 606)
h, mot = VF.elegir(rep, [WA])
chk("ninguna en ese lugar: ninguna, con el motivo", h is None and bool(mot), repr(mot))

# ── 3) qué hacer: ya bien = nada (idempotente) ──
BIEN = cand(707, (1173, 0, 754, 1039), "Flow - Brave", topmost=True)
acc, obj, vis = VF.plan(BIEN)
chk("ya en su lugar y fija: NADA (ni un SetWindowPos)", acc == [] and vis == (1180, 0, 740, 1032), f"{acc} {obj} {vis}")
acc, obj, vis = VF.plan({**BIEN, "topmost": False})
chk("en su lugar pero sin «siempre arriba»: sólo fijar", acc == ["fijar"], str(acc))
acc, obj, vis = VF.plan({**BIEN, "rect": (1174, 1, 754, 1039), "marco": (1181, 1, 740, 1032)})
chk("1 px corrida: tolerancia 2 px, nada", acc == [], str(acc))
acc, obj, vis = VF.plan(FL)
chk("en otro lado: mover (con los bordes medidos) y fijar", acc == ["mover", "fijar"] and obj == (1173, 0, 754, 1039), f"{acc} {obj}")
acc, obj, vis = VF.plan(WA)
chk("maximizada: restaurar primero", acc[:1] == ["restaurar"], str(acc))
acc, obj, vis = VF.plan(MIN)
chk("minimizada: restaurar primero", acc[:1] == ["restaurar"], str(acc))


# ── 4) el Fijador con una ventana de mentira: lo que llama, nada más (sin activar nunca) ──
class Falsa:
    """Windows de mentira: SÓLO los 5 métodos del puente (si el Fijador pidiera otra cosa —activar, foco— revienta)."""
    def __init__(self, vs):
        self.v = {c["hwnd"]: dict(c) for c in vs}
        self.llamadas = []

    def ventanas(self):
        return [copy.deepcopy(c) for c in self.v.values()]

    def info(self, hwnd):
        return copy.deepcopy(self.v.get(hwnd))

    def colocar(self, hwnd, rect):
        self.llamadas.append(("colocar", hwnd, rect))
        c = self.v[hwnd]
        if rect:
            x, y, w, h = rect
            c.update(rect=rect, marco=(x + 7, y, w - 14, h - 7), normal=rect)
        c["topmost"] = True

    def restaurar(self, hwnd, rect):
        self.llamadas.append(("restaurar", hwnd, rect))
        x, y, w, h = rect
        self.v[hwnd].update(iconic=False, zoomed=False, rect=rect, marco=(x + 7, y, w - 14, h - 7), normal=rect)

    def soltar(self, hwnd):
        self.llamadas.append(("soltar", hwnd))
        self.v[hwnd]["topmost"] = False

    def principal(self):
        return {"trabajo": (0, 0, 1920, 1032), "escala": 1.0}


def foto_v(v=rep, **extra):
    return {"version": "0.7.2.23", "run": {"estado": "corriendo"}, "cfg": {"ventanaFija": True}, "ventana_corrida": dict(v), **extra}


W = Falsa([WA, FL])
F = VF.Fijador(W)
r = F.paso(foto_v())
chk("1.er paso: mueve la de Flow a la derecha (1/3 + 100, con bordes) y la fija, en UNA llamada", W.llamadas == [("colocar", 202, (1173, 0, 754, 1039))]
    and r.get("rect") == [1180, 0, 740, 1032] and r.get("fija") is True, f"{W.llamadas} {r}")
chk("la de WhatsApp (maximizada, de Leandro) ni se toca", all(x[1] != 101 for x in W.llamadas))
W.llamadas.clear()
r = F.paso(foto_v())   # la foto vieja (hasta 10 s) sigue diciendo el lugar de antes: la ventana es la misma (windowId)
chk("2.º paso con la foto vieja: NADA (idempotente; la ventana se recuerda por windowId)", W.llamadas == [], str(W.llamadas))
LINEA_OK = "ventana: fija + franja (corrida viva) · arriba de todo · derecha, 1/3 + 100 px · 1180,0 740×1032"   # (20-11: sólo con corrida)
chk(f"linea: «{LINEA_OK}»", VF.linea(F.resumen()) == LINEA_OK, VF.linea(F.resumen()))
ob = getattr(F, "objetivo", lambda: None)()
chk("objetivo() para crear la ventana propia: DIP con bordes 1173,0 754×1039", ob == {"left": 1173, "top": 0, "width": 754, "height": 1039}, str(ob))
W.v[202]["marco"] = (1180, 0, 740, 1031)   # 1 px menos de alto (dentro de la tolerancia): no se toca, pero `estado` dice el REAL
r = F.paso(foto_v())
chk("rect = el MEDIDO (no el objetivo): 740×1031, sin tocarla", W.llamadas == [] and r.get("rect") == [1180, 0, 740, 1031], f"{W.llamadas} {r}")
chk("linea con el rectángulo real", VF.linea(F.resumen()).endswith("1180,0 740×1031"), VF.linea(F.resumen()))
W.v[202]["marco"] = (1180, 0, 740, 1032)
F.paso(foto_v())   # vuelve a medir los bordes (7,0,7,7) con la ventana normal
W.llamadas.clear()

W.v[202].update(iconic=True, rect=(-32000, -32000, 160, 28))   # Leandro (u otro) la minimiza
r = F.paso(foto_v())
chk("minimizada: la restaura SIN activar a su lugar (con los bordes ya medidos) y nada más", W.llamadas == [("restaurar", 202, (1173, 0, 754, 1039))], str(W.llamadas))
W.llamadas.clear()
W.v[202].update(zoomed=True, rect=(-8, -8, 1936, 1048), marco=(0, 0, 1920, 1032))   # la maximiza
F.paso(foto_v())
chk("maximizada: restaurar + nada más (ya queda en su lugar)", [x[0] for x in W.llamadas] == ["restaurar"], str(W.llamadas))
W.llamadas.clear()
W.v[202]["topmost"] = False   # otro programa le sacó el «siempre arriba»
F.paso(foto_v())
chk("perdió el «siempre arriba»: sólo lo vuelve a poner (sin mover)", W.llamadas == [("colocar", 202, None)], str(W.llamadas))
W.llamadas.clear()
W.v[202].update(rect=(600, 50, 754, 1039), marco=(607, 50, 740, 1032))   # la arrastraron
F.paso(foto_v())
chk("la movieron: vuelve a su lugar", W.llamadas == [("colocar", 202, (1173, 0, 754, 1039))], str(W.llamadas))
W.llamadas.clear()

apagada = foto_v()
apagada["cfg"]["ventanaFija"] = False
r = F.paso(apagada)
chk("--ventana-fija no: la suelta (NOTOPMOST) una vez", W.llamadas == [("soltar", 202)] and r.get("fija") is False, f"{W.llamadas} {r}")
W.llamadas.clear()
F.paso(apagada)
chk("--ventana-fija no, 2.º paso: nada (ni la mueve)", W.llamadas == [], str(W.llamadas))
chk("linea apagada dice cómo prenderla", "--ventana-fija si" in VF.linea(F.resumen()), VF.linea(F.resumen()))
chk("--ventana-fija no: sin objetivo (la ventana propia nueva se crea sin lugar fijo)", getattr(F, "objetivo", lambda: 0)() is None, str(getattr(F, "objetivo", lambda: 0)()))
F.paso(foto_v())
chk("--ventana-fija si otra vez: la vuelve a fijar", W.llamadas == [("colocar", 202, None)], str(W.llamadas))
W.llamadas.clear()

W.v[202].update(zoomed=True, rect=(-8, -8, 1936, 1048), marco=(0, 0, 1920, 1032))
for k, v in (("freno_cuenta", {"motivo": "desafío"}), ("necesita_mano", "Falta tu mano"), ("inusual", {"t": "x", "espera": "freno"})):
    r = F.paso(foto_v(**{k: v}))
    chk(f"«{k}» (le toca a Leandro): quieta, no la mueve ni la restaura", W.llamadas == [] and "Leandro" in (r.get("motivo") or ""), f"{W.llamadas} {r}")
r = F.paso(foto_v(inusual={"t": "x", "espera": None}))
chk("un inusual YA destrabado (sin espera) no la deja quieta", [x[0] for x in W.llamadas] == ["restaurar"], str(W.llamadas))
W.llamadas.clear()

r = F.paso({"version": "0.7.2.22", "run": {"estado": "corriendo"}, "cfg": {}})   # (20-11) con la corrida viva: sin corrida se suelta (test_ventana_solo_corrida.py)
chk("extensión vieja (sin ventana_corrida): nada, y dice recargar", W.llamadas == [] and "recargar" in (r.get("motivo") or ""), str(r))
r = F.paso(None)
chk("sin foto: nada", W.llamadas == [] and r.get("motivo"), str(r))
r = F.paso(foto_v({**rep, "state": "fullscreen"}))
chk("pantalla completa (F11): no la toca", W.llamadas == [] and "F11" in (r.get("motivo") or ""), str(r))

repOtra = {"windowId": 3, "left": -8, "top": -8, "width": 1936, "height": 1048, "state": "maximized", "titulo": "(8) WhatsApp", "propia": True, "pestanas": 1}
F.paso(foto_v(repOtra))   # la corrida pasó a la otra ventana: suelta la vieja, ubica la nueva
chk("cambió de ventana (otro windowId): suelta la vieja y ubica la nueva", [x[:2] for x in W.llamadas][:2] == [("soltar", 202), ("restaurar", 101)]
    and W.v[101]["topmost"] is True and W.v[202]["topmost"] is False, str(W.llamadas))
W.llamadas.clear()

# (vivo 20-11 14:22) maximizada SIN bordes medidos: recién restaurada, el marco de DWM todavía no es el nuevo y el «mover» del mismo
# paso la dejó 664 de ancho (el paso siguiente la corrigió). Ahora: restaura con los bordes típicos (7 px × escala) y mide recién
# en el paso siguiente (con 7,0,7,7 de verdad, ni se mueve)
W3 = Falsa([WA])
F3 = VF.Fijador(W3)
F3.paso(foto_v(repWA))
chk("maximizada sin bordes medidos: restaura con los típicos (1173,0 754×1039) y fija; no mueve en el mismo paso",
    W3.llamadas == [("restaurar", 101, (1173, 0, 754, 1039)), ("colocar", 101, None)], str(W3.llamadas))
W3.llamadas.clear()
F3.paso(foto_v(repWA))
chk("…y el paso siguiente (bordes 7,0,7,7 medidos) no hace nada", W3.llamadas == [], str(W3.llamadas))

# ── 4b) Leandro 20-11 «NUNCA agarrar una ventana ya abierta»: sólo la PROPIA (la abrió Cola Flow) y con UNA pestaña ──
# (vivo 20-11 14:22: `abrir` metió la pestaña en la ventana maximizada de Leandro y el puente la achicó y la fijó)
AJ = cand(808, (-8, -8, 1936, 1048), "Google Flow - Brave", marco=(0, 0, 1920, 1032), zoomed=True)
repAJ = {"windowId": 9, "left": -8, "top": -8, "width": 1936, "height": 1048, "state": "maximized", "titulo": "Google Flow",
         "propia": False, "pestanas": 12}
W4 = Falsa([AJ])
F4 = VF.Fijador(W4)
r = F4.paso(foto_v(repAJ))
chk("ventana AJENA de Brave con la pestaña de Flow: ni una llamada (ni restaurar, ni mover, ni fijar)", W4.llamadas == [], str(W4.llamadas))
chk("…y lo dice: «no la toco» + cómo tener la propia (abrir)", "no la toco" in (r.get("motivo") or "") and "abrir" in (r.get("motivo") or ""), str(r))
chk("…linea «ventana: sin fijar»", VF.linea(F4.resumen()).startswith("ventana: sin fijar"), VF.linea(F4.resumen()))
ob = F4.objetivo()
chk("…igual da el objetivo (para que la PROPIA nazca en su lugar): 1173,0 754×1039 desde el monitor principal", ob == {"left": 1173, "top": 0, "width": 754, "height": 1039}, str(ob))
r = F4.paso(foto_v({**repAJ, "propia": True, "pestanas": 2}))
chk("propia pero con 2 pestañas: tampoco se toca", W4.llamadas == [] and "2 pestañas" in (r.get("motivo") or ""), f"{W4.llamadas} {r}")
r = F4.paso(foto_v({k: v for k, v in repAJ.items() if k not in ("propia", "pestanas")}))
chk("extensión sin «propia» (vieja): tampoco se toca", W4.llamadas == [], str(W4.llamadas))
W5 = Falsa([FL, AJ])
F5 = VF.Fijador(W5)
F5.paso(foto_v())
chk("la propia (1 pestaña) se fija", W5.llamadas == [("colocar", 202, (1173, 0, 754, 1039))], str(W5.llamadas))
W5.llamadas.clear()
r = F5.paso(foto_v({**rep, "propia": False, "pestanas": 3}))   # la corrida terminó en una ajena: se SUELTA la que estaba fija
chk("la corrida pasó a una ventana ajena: suelta la fija y no toca la ajena", W5.llamadas == [("soltar", 202)] and W5.v[808]["topmost"] is False
    and "no la toco" in (r.get("motivo") or ""), f"{W5.llamadas} {r}")
W5.llamadas.clear()
F5.paso(foto_v({**rep, "propia": False, "pestanas": 3}))
chk("…y el paso siguiente no hace nada", W5.llamadas == [], str(W5.llamadas))

W2 = Falsa([FL, GEM2])
F2 = VF.Fijador(W2)
r = F2.paso(foto_v())
chk("dos iguales al empezar: ninguna se toca y lo dice", W2.llamadas == [] and r.get("motivo") and VF.linea(F2.resumen()).startswith("ventana: sin fijar"), f"{W2.llamadas} {r}")

# ── 5) nunca activar: por construcción (el código de user32 no tiene con qué) ──
SRC = (FLOW / "ventana_flow.py").read_text(encoding="utf-8")
malos = [x for x in ("SetForegroundWindow", "SetActiveWindow", "BringWindowToTop", "SetFocus", "SwitchToThisWindow", "AttachThreadInput") if x in SRC]
chk("ventana_flow.py no nombra nada que dé el foco", not malos, str(malos))
chk("SetWindowPos siempre con SWP_NOACTIVATE", VF.SWP_NOACTIVATE == 0x10 and (VF.SWP_FIJAR & 0x10) and (VF.SWP_COLOCAR & 0x10), hex(VF.SWP_COLOCAR))
chk("restaurar = SW_SHOWNOACTIVATE (4), nunca SW_RESTORE (9)", VF.SW_SIN_ACTIVAR == 4 and "SW_RESTORE" not in SRC)

# ── 6) el puente: estado, traba y CLI ──
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": True, "rect": [1180, 0, 740, 1032], "motivo": None}}})
chk(f"estado: «{LINEA_OK}»", ls == [LINEA_OK], repr(ls))
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": True, "rect": [1180, 0, 740, 1031], "objetivo": [1180, 0, 740, 1032], "motivo": None}}})
chk("estado: el rectángulo REAL (1 px menos, dentro de la tolerancia: sin «objetivo»)", ls == [LINEA_OK.replace("740×1032", "740×1031")], repr(ls))
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": True, "rect": [1180, 0, 664, 1032], "objetivo": [1180, 0, 740, 1032], "motivo": None}}})
chk("estado: real lejos del objetivo → lo dice", len(ls) == 1 and "1180,0 664×1032" in ls[0] and "objetivo 1180,0 740×1032" in ls[0], repr(ls))
SRCP = (FLOW / "puente_flow.py").read_text(encoding="utf-8")
chk("puente: /api/pendientes le pasa a la extensión «ventana_objetivo» (lugar de la ventana propia)", '"ventana_objetivo"' in SRCP)
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": True, "motivo": "2 ventanas de Brave iguales"}}})
chk("estado: el motivo cuando no pudo", len(ls) == 1 and ls[0].startswith("ventana: sin fijar") and "2 ventanas" in ls[0], repr(ls))
V = PF.version_disco()
t = PF.traba_puente({"version": V, "run": {"estado": "corriendo"}}, "ajustes", {"ventana_fija": False})
chk("ajustes ventana_fija con la corrida viva: pasa SIN --lo-pidio-leandro (lo pidió Leandro explícito)", t is None, repr(t))

PEDIDOS = []


def encargar_falso(accion, datos, esperar_s):
    PEDIDOS.append((accion, datos))
    return {"estado": "hecha", "accion": accion, "resultado": {"ok": True}, "error": None}


PF.encargar = encargar_falso


def correr(*args):
    PEDIDOS.clear()
    sys.argv = ["puente_flow.py", *args]
    out = io.StringIO()
    code = 0
    with contextlib.redirect_stdout(out):
        try:
            PF.main()
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 1
    return code, out.getvalue(), (PEDIDOS[-1] if PEDIDOS else None)


for arg, val in (("no", False), ("si", True)):
    code, out, p = correr("ajustes", "--ventana-fija", arg)
    chk(f"CLI `ajustes --ventana-fija {arg}` manda ventana_fija={val}", code == 0 and p == ("ajustes", {"ventana_fija": val}), f"{code} {p} {out[:120]}")
MCP = (FLOW / "mcp" / "server.mjs").read_text(encoding="utf-8")
chk("MCP `ajustes` tiene ventana_fija → --ventana-fija", '["ventana_fija", "--ventana-fija", "v"]' in MCP)

# ── 7) la extensión: comun.js de verdad (node) + background.js ──
BG = (EXT / "background.js").read_text(encoding="utf-8")
toca = re.search(r"const toca = \[([^\]]*)\]", BG)
chk("background: ventana_fija NO está en `toca` (se cambia con la corrida viva)", bool(toca) and "ventana_fija" not in toca.group(1))
chk("background: la foto dice ventana_corrida", "ventana_corrida:" in BG and "async function ventanaCorrida" in BG)
chk("background: la foto dice cfg.ventanaFija (sí por defecto)", "ventanaFija: cfg.ventanaFija !== false" in BG)
chk("background: la extensión NO mueve la ventana (chrome.windows.update con state restaura con SC_RESTORE = activa)",
    not re.search(r"windows\.update\([^)]*state", BG))
chk("background: guarda ventanaObjetivo (del puente) y ventanasPropias, ambas internas (no disparan foto)",
    "ventanaObjetivo" in BG and bool(re.search(r"INTERNAS = new Set\([^)]*'ventanaObjetivo'[^)]*'ventanasPropias'", BG)), "INTERNAS")
chk("background: al arrancar Brave se olvidan las ventanas propias (los id no sobreviven)", bool(re.search(r"onStartup[\s\S]{0,400}ventanasPropias", BG)))
chk("background: ventanaCorrida dice si es propia y cuántas pestañas tiene", bool(re.search(r"async function ventanaCorrida[\s\S]{0,1600}propia[\s\S]{0,400}pestanas", BG)))
chk("background: Empezar/Seguir mudan la pestaña a una ventana propia (aPropia)", BG.count("aPropia(") >= 1)
CTRL = (EXT / "control.js").read_text(encoding="utf-8")
chk("control.js: `abrir` crea SIEMPRE una ventana propia (chrome.windows.create con url)", bool(re.search(r"windows\.create\(\{\s*url", CTRL)) and "ventanasNormales" not in CTRL)
chk("control.js: exporta aPropia y propias", bool(re.search(r"ColaFlowControl = Object\.freeze\(\{[^}]*aPropia[^}]*propias", CTRL)))
MAN = json.loads((EXT / "manifest.json").read_text(encoding="utf-8"))
chk("manifest ≥ 0.7.2.24 sin permisos nuevos (la versión sube con cada arreglo; los permisos, no)",   # (29-11) fijaba "0.7.2.24": rojo desde la .25
    tuple(int(x) for x in str(MAN.get("version", "0")).split(".")) >= (0, 7, 2, 24)
    and sorted(MAN.get("permissions", [])) == sorted(["debugger", "downloads", "storage", "unlimitedStorage", "sidePanel", "notifications", "alarms"]), str(MAN.get("version")))

JS = r"""
const CF = require(process.argv[1]);
const mk = () => { const store = {}; return { store, S: { get: async (ks) => { const o = {}; for (const k of [].concat(ks)) o[k] = store[k]; return o; },
                                                        set: async (o) => Object.assign(store, o) } }; };
(async () => {
  const A = mk(); const no = await CF.ajustarCfg(A.S, { ventana_fija: false });
  const B = mk(); const si = await CF.ajustarCfg(B.S, { ventana_fija: true });
  const C = mk(); const txt = await CF.ajustarCfg(C.S, { ventana_fija: 'no' });
  console.log(JSON.stringify({ no, si, txt, cfgA: A.store.cfg, cfgC: C.store.cfg || null }));
})().catch((e) => { console.log(JSON.stringify({ error: String(e && e.stack || e) })); });
"""
p = subprocess.run(["node", "-e", JS, str(COMUN)], capture_output=True, text=True, encoding="utf-8")
try:
    out = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    out = {"error": "node no contestó"}
chk("CF.ajustarCfg ventana_fija false → cfg.ventanaFija false", not out.get("error") and out["no"].get("ok") is True and out["cfgA"].get("ventanaFija") is False, str(out)[:200])
chk("CF.ajustarCfg ventana_fija true → ok", not out.get("error") and out["si"].get("cfg", {}).get("ventanaFija") is True, str(out)[:200])
chk("CF.ajustarCfg ventana_fija «no» (texto) → error, no guarda", not out.get("error") and out["txt"].get("ok") is False and out["cfgC"] is None, str(out)[:200])

# ── 7b) (29-11, vivo 03:02) la pausa automática por RECARGA no se retoma sola (espera un Seguir, a veces horas) → suelta; las que se
# retoman solas (límite, inusual…) siguen fijas, y la del freno de cuenta, quieta ──
_rec = {"estado": "pausa", "msg": "Se cortó (¿se cerró Chrome?): Seguir (Claude por el puente o vos en el panel) y retomo donde quedó",
        "cartel": {"clave": "recarga", "corto": "Se cortó (¿se cerró Chrome?)"}}
chk("pausa por recarga («Se cortó» / «Se recargó la pestaña»): SIN corrida (suelta)", VF.corrida({"run": _rec})[0] is False, str(VF.corrida({"run": _rec})))
chk("pausa por límite (se retoma sola): sigue viva", VF.corrida({"run": {**_rec, "cartel": {"clave": "limite", "corto": "Límite de uso"}}})[0] is True)
chk("comun.js sigue llamando 'recarga' a esa pausa (el nombre que mira ventana_flow)", "recarga: 'Se recargó la pestaña'" in COMUN.read_text(encoding="utf-8"))

# ── 8) (29-11, Leandro «ventana ÚNICA de Cola Flow en el tercio derecho») la MUDANZA al Seguir: con la pausa y un video generándose
# la pestaña de la corrida entra a LA propia (no quedaba nunca: «hay algo en vuelo»); una sola propia anotada (maqueta v2l, sin Chrome)
MAQ = FLOW / "_pruebas" / "rev_v2c" / "maqueta_v2l.js"
p = subprocess.run(["node", str(MAQ), "v2l-seguir-a-propia"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
ver = [ln for ln in p.stdout.splitlines() if ln.startswith("VEREDICTO")]
chk("maqueta v2l-seguir-a-propia: Seguir tras una pausa mete la pestaña en la propia y deja UNA sola", bool(ver) and " OK" in ver[-1],
    (ver[-1] if ver else p.stdout[-600:] + p.stderr[-400:]))
chk("comun.js: CF.noMudar (mudar ≠ recargar) y control.js lo usa en aPropia", "CF.noMudar = " in COMUN.read_text(encoding="utf-8")
    and "CF.noMudar(" in CTRL and "ocupadoAhora()" not in CTRL[CTRL.find("async function aPropia"):CTRL.find("async function cerrarHuerfanas")])

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
