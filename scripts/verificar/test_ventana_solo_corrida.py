# -*- coding: utf-8 -*-
"""test_ventana_solo_corrida.py — (Leandro 20-11 «perfecto; esta reorganización que sea SOLO cuando debas generar en google flow
con colaflow»)

La ventana PROPIA de Flow fija arriba de todo (TOPMOST, 1180,0 740×1032) + la franja reservada (AppBar 1180–1920) SÓLO con una
CORRIDA VIVA. Sin corrida se sueltan las dos: la ventana HWND_NOTOPMOST (sin moverla ni activarla) y la franja ABM_REMOVE (el área
de trabajo vuelve a 0–1920).
  · corrida viva = los estados de la extensión (comun.js CF.ACTIVOS; el puente: instancia_ok / traba_puente): 'corriendo' /
    'espera' (pestaña detrás, elección, dudoso, cupo, reintento) · 'pausa' AUTOMÁTICA (la escribe la extensión con su cartel:
    inusual, límite, sin créditos, fuera de Flow…) · FRENO DE CUENTA · inusual esperando Seguir · la corrida espera la mano;
  · sin corrida = 'terminado' · 'frenado' (Frenar / Vaciar / el freno al cambiar de página) · 'inactivo' / sin run · la pausa
    PEDIDA (msg «En pausa (pedida)…», sin cartel: panel o `mando pausa`) · cortada (la extensión no late hace > 90 s) · el puente
    apagado (se suelta al apagarlo; si muere de golpe, el proceso de la franja lo ve y suelta las dos).
Prueba (sin tocar el escritorio: Windows de mentira; el vigía del puente con un proceso hijo de verdad, sin AppBar):
  1) corrida(foto): la tabla de arriba, con los textos COPIADOS de la extensión (content.js / comun.js / background.js);
  2) el Fijador: sin corrida suelta (también una TOPMOST que dejó otro puente) · con corrida fija · las pausas automáticas no
     sueltan · terminar la cola suelta · idempotente (ni una llamada de más) · `--ventana-fija no` = nunca;
  3) estado: «ventana: suelta (sin corrida)» / «ventana: fija + franja (corrida viva)»;
  4) el puente apagado: soltar_todo (ventana + franja), el hilo se frena antes (no la vuelve a fijar) · el proceso de la franja
     vigila al puente (--puente PID): muerto el puente, ABM_REMOVE + NOTOPMOST y termina;
  4b) la franja lleva el pid de su puente en el título: un puente de PRUEBA (las suites levantan `servidor` de verdad) nunca
     para la del puente de verdad; la vieja sin pid, la propia o la de un puente muerto sí;
  5) la MAQUETA (la extensión de verdad, sin Chrome): las fotos de cada fase de una corrida → clasificadas y pasadas al Fijador.
Forma copiada de test_franja_derecha.py (casa temporal COLA_FLOW_HOME antes del import · Falsa con SÓLO los métodos de Win32).
"""
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

CASA_PRUEBA = tempfile.mkdtemp(prefix="cf-solo-corrida-")
os.environ["COLA_FLOW_HOME"] = CASA_PRUEBA   # ANTES del import: CASA / puente.log salen de acá
os.environ["COLA_FLOW_SONAR"] = "0"

FLOW = Path(__file__).resolve().parents[1] / "flow"
EXT = FLOW / "extension-v2"
sys.path.insert(0, str(FLOW))
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import puente_flow as PF  # noqa: E402

VF = PF.VF
chk("el puente carga ventana_flow.py", VF is not None)
TIENE = {n: hasattr(VF, n) for n in ("corrida", "vigia_proceso")}
TIENE["Fijador.soltar_todo"] = hasattr(getattr(VF, "Fijador", None), "soltar_todo")
chk("ventana_flow.py tiene corrida(foto) · Fijador.soltar_todo · vigia_proceso", all(TIENE.values()),
    str([n for n, v in TIENE.items() if not v]))
if VF is None or not all(TIENE.values()):
    print(f"\n✗ {len(fallas)} falla(s)")
    sys.exit(1)


# ── 1) corrida(foto): los textos salen de la extensión (si la extensión los cambia, esto se entera) ──
def js_const(archivo, nombre):
    src = (EXT / archivo).read_text(encoding="utf-8")
    m = re.search(rf"\b{re.escape(nombre)}\s*=\s*'((?:[^'\\]|\\.)*)'", src)
    return m.group(1) if m else None


MSG_PAUSA = js_const("content.js", "MSG_PAUSA")
MSG_OCULTA = js_const("content.js", "MSG_OCULTA")
SOLO_PANEL = js_const("comun.js", "CF.SOLO_PANEL_PAUSA")
FUERA = js_const("background.js", "FUERA_DE_FLOW")
chk("los textos de la extensión (MSG_PAUSA · MSG_OCULTA · SOLO_PANEL_PAUSA · FUERA_DE_FLOW)", all((MSG_PAUSA, MSG_OCULTA, SOLO_PANEL, FUERA)),
    str((MSG_PAUSA, MSG_OCULTA, SOLO_PANEL, FUERA))[:300])
chk("la pausa pedida empieza con «En pausa (pedida)» (lo que corrida() reconoce)", str(MSG_PAUSA).startswith(VF.PAUSA_PEDIDA), str(MSG_PAUSA))


def f(run=None, **extra):
    return {"version": "0.7.2.24", **({"run": run} if run is not None else {}), "cfg": {"ventanaFija": True}, **extra}


CARTEL = {"corto": "Actividad inusual", "largo": "Flow dice «actividad inusual»", "flow": "x", "t": "20:00", "clave": "inusual", "soloPanel": False}
VIVAS = [
    ("corriendo", f({"estado": "corriendo", "msg": ""})),
    ("espera: pestaña detrás / Chrome minimizado", f({"estado": "espera", "msg": f"{MSG_OCULTA} · termino lo que ya genera (2)", "mano": False})),
    ("espera: elección pendiente (la mano)", f({"estado": "espera", "msg": "Esperan tu elección: u1", "mano": True}, necesita_mano="Esperan tu elección: u1")),
    ("espera: un dudoso", f({"estado": "espera", "msg": "Dudoso: u1 — no mando envíos nuevos hasta que lo resuelvas", "mano": False})),
    ("pausa automática con cartel (inusual / límite / créditos)", f({"estado": "pausa", "msg": "Flow dice «actividad inusual»", "cartel": CARTEL})),
    ("pausa fuera de Flow (sólo panel, con cartel)", f({"estado": "pausa", "msg": FUERA, "soloPanel": FUERA, "cartel": {**CARTEL, "clave": "fuera", "soloPanel": True}})),
    ("freno de «actividad inusual» esperando Seguir", f({"estado": "pausa", "msg": "inusual", "cartel": CARTEL}, inusual={"t": "x", "ms": 1, "espera": "freno"})),
    ("inusual esperando Seguir aunque la pausa diga «pedida»", f({"estado": "pausa", "msg": MSG_PAUSA, "cartel": None}, inusual={"t": "x", "ms": 1, "espera": "cuenta"})),
    ("FRENO DE CUENTA (estado frenado + freno_cuenta)", f({"estado": "frenado", "msg": "Frené: desafío"}, freno_cuenta={"motivo": "desafío", "texto": "Verificá"})),
    ("freno de cuenta tras navegar (pausa sin cartel + freno_cuenta)", f({"estado": "pausa", "msg": "Frené tras navegar (hl): freno de cuenta, sigue Leandro desde el panel", "cartel": None}, freno_cuenta={"motivo": "desafío"})),
    ("pausa vieja sólo-panel sin cartel (3 rechazos, 0.7.1)", f({"estado": "pausa", "msg": "3 rechazos de 5 envíos", "soloPanel": "3 rechazos de 5 envíos"})),
]
SUELTAS = [
    ("cola terminada", f({"estado": "terminado", "msg": "Terminó"})),
    ("frenada (Frenar / Vaciar)", f({"estado": "frenado", "msg": ""})),
    ("frenada al cambiar de página (como el vivo de hoy)", f({"estado": "frenado", "msg": "Cambió la página de Flow: frené"})),
    ("inactivo", f({"estado": "inactivo"})),
    ("run vacío (nunca corrió)", f({})),
    ("sin run", f()),
    ("pausa pedida desde el panel", f({"estado": "pausa", "msg": MSG_PAUSA, "cartel": None, "soloPanel": SOLO_PANEL}, solo_panel=SOLO_PANEL)),
    ("pausa pedida por el puente (mando pausa)", f({"estado": "pausa", "msg": MSG_PAUSA, "cartel": None})),
    ("pausa pedida con lo que ya genera", f({"estado": "pausa", "msg": MSG_PAUSA + " · termino lo que ya genera (2)", "cartel": None})),
    ("pausa pedida durante el cambio de página", f({"estado": "pausa", "msg": MSG_PAUSA + " · la pediste durante el cambio de página (?hl=es): Seguir retoma", "cartel": None})),
    ("corriendo pero CORTADA (sin latido > 90 s)", f({"estado": "corriendo", "msg": "", "cortado": True})),
    ("espera pero CORTADA", f({"estado": "espera", "msg": MSG_OCULTA, "cortado": True})),
]
for n, fo in VIVAS:
    v, por = VF.corrida(fo)
    chk(f"corrida viva: {n}", v is True and por, f"{v} {por!r}")
for n, fo in SUELTAS:
    v, por = VF.corrida(fo)
    chk(f"sin corrida: {n}", v is False and por, f"{v} {por!r}")


# ── 2) el Fijador ──
def cand(hwnd, rect, titulo, marco=None, topmost=False, trabajo=(0, 0, 1920, 1032), franja=None):
    x, y, w, h = rect
    return {"hwnd": hwnd, "rect": rect, "marco": marco or (x + 7, y, w - 14, h - 7), "normal": rect, "iconic": False,
            "zoomed": False, "topmost": topmost, "titulo": titulo, "escala": 1.0, "trabajo": trabajo, "franja": franja}


class Falsa:
    """Win32 de mentira: SÓLO los métodos del puente (ventanas · info · colocar · restaurar · soltar · principal)."""
    def __init__(self, vs, principal=None):
        self.v = {c["hwnd"]: dict(c) for c in vs}
        self.llamadas = []
        self.p = principal or {"trabajo": (0, 0, 1920, 1032), "escala": 1.0}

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

    def soltar(self, hwnd):
        self.llamadas.append(("soltar", hwnd))
        self.v[hwnd]["topmost"] = False

    def principal(self):
        return dict(self.p)


class FranjaFalsa:
    """El que lanza / para el proceso de la franja, de mentira: anota (y sabe si hay una puesta)."""
    def __init__(self):
        self.llamadas = []
        self.guarda = None

    def asegurar(self, hwnd):
        self.llamadas.append(("asegurar", hwnd))
        self.guarda = hwnd
        return {"activa": True, "rect": [1180, 0, 1920, 1032], "guarda": hwnd}

    def parar(self):
        self.llamadas.append(("parar",))
        hubo, self.guarda = self.guarda is not None, None
        return hubo

    def estado(self):
        return {"activa": self.guarda is not None, "rect": [1180, 0, 1920, 1032] if self.guarda else None, "motivo": None if self.guarda else "no hay"}


rep = {"windowId": 7, "left": 1173, "top": 0, "width": 754, "height": 1039, "state": "normal", "titulo": "Google Flow", "propia": True, "pestanas": 1}


def con_v(fo, v=rep):
    return {**copy.deepcopy(fo), "ventana_corrida": dict(v)}


EN_SU_LUGAR = cand(919820, (1173, 0, 754, 1039), "Google Flow - Mentra Labs - Brave")   # en su lugar, suelta (como ahora en el vivo)
W = Falsa([EN_SU_LUGAR])
FR = FranjaFalsa()
FJ = VF.Fijador(W, franja=FR)
TERMINADO = con_v(SUELTAS[0][1])
CORRIENDO = con_v(VIVAS[0][1])

r = FJ.paso(TERMINADO)
chk("sin corrida (terminada) y la ventana ya suelta: ni una llamada a Windows (ni colocar ni soltar)", W.llamadas == [], str(W.llamadas))
chk("…ni asegura la franja (no la lanza)", ("asegurar", 919820) not in FR.llamadas, str(FR.llamadas))
chk("…linea «ventana: suelta (sin corrida)»", VF.linea(r).startswith("ventana: suelta (sin corrida)"), VF.linea(r))
chk("…y la franja dice que no hay / sin corrida", (r.get("franja") or {}).get("activa") is False, str(r.get("franja")))

r = FJ.paso(CORRIENDO)
chk("con corrida (Empezar/Seguir): la fija (TOPMOST, en su lugar: sin mover) y asegura la franja de ESA ventana",
    W.llamadas == [("colocar", 919820, None)] and ("asegurar", 919820) in FR.llamadas, f"{W.llamadas} {FR.llamadas}")
chk("…linea «ventana: fija + franja (corrida viva) · … 1180,0 740×1032»", VF.linea(r).startswith("ventana: fija + franja (corrida viva)")
    and VF.linea(r).endswith("1180,0 740×1032"), VF.linea(r))
W.llamadas.clear()
FR.llamadas.clear()

for n, fo in VIVAS[1:]:
    r = FJ.paso(con_v(fo))
    chk(f"pausa automática / espera «{n}»: NO suelta (ni NOTOPMOST ni para la franja)",
        not any(x[0] == "soltar" for x in W.llamadas) and ("parar",) not in FR.llamadas and W.v[919820]["topmost"] is True,
        f"{W.llamadas} {FR.llamadas} {r.get('motivo')}")
W.llamadas.clear()
FR.llamadas.clear()

PAUSA = con_v(SUELTAS[6][1])
r = FJ.paso(PAUSA)
chk("pausa PEDIDA: suelta (NOTOPMOST una vez, sin mover ni restaurar) y para la franja",
    W.llamadas == [("soltar", 919820)] and ("parar",) in FR.llamadas and W.v[919820]["topmost"] is False, f"{W.llamadas} {FR.llamadas}")
chk("…linea «ventana: suelta (sin corrida)» y dice por qué (pausa pedida)", VF.linea(r).startswith("ventana: suelta (sin corrida)")
    and "pausa" in VF.linea(r), VF.linea(r))
chk("…la franja: «sin reservar — sin corrida…»", "sin corrida" in (VF.linea_franja(r.get("franja")) or ""), VF.linea_franja(r.get("franja")))
W.llamadas.clear()
for _ in range(3):
    FJ.paso(PAUSA)
chk("pausa pedida, 3 pasos más: ni una llamada (idempotente: la ventana ya está suelta)", W.llamadas == [], str(W.llamadas))
FR.llamadas.clear()

FJ.paso(CORRIENDO)
chk("Seguir: la vuelve a fijar (sin mover: sigue en su lugar) y vuelve la franja", W.llamadas == [("colocar", 919820, None)]
    and ("asegurar", 919820) in FR.llamadas, f"{W.llamadas} {FR.llamadas}")
W.llamadas.clear()
FR.llamadas.clear()

r = FJ.paso(TERMINADO)
chk("TERMINAR LA COLA suelta: NOTOPMOST (sin mover) + para la franja", W.llamadas == [("soltar", 919820)] and ("parar",) in FR.llamadas,
    f"{W.llamadas} {FR.llamadas}")
chk("…y dice «la cola terminó»", "termin" in VF.linea(r), VF.linea(r))
W.llamadas.clear()
for n, fo in SUELTAS[1:]:
    FJ.paso(con_v(fo))
chk("todos los demás «sin corrida» con la ventana ya suelta: ni una llamada", W.llamadas == [], str(W.llamadas))

# un puente VIEJO (o uno que murió de golpe) dejó la ventana propia TOPMOST: el puente nuevo, sin corrida, la suelta igual
WV = Falsa([cand(919820, (1173, 0, 754, 1039), "Google Flow - Brave", topmost=True)])
FV = FranjaFalsa()
FV.guarda = 919820   # y una franja puesta
FJV = VF.Fijador(WV, franja=FV)
r = FJV.paso(con_v(SUELTAS[2][1]))   # frenada (el vivo de hoy)
chk("puente recién prendido, sin corrida, la propia quedó TOPMOST: la suelta (NOTOPMOST, sin mover) y para la franja vieja",
    WV.llamadas == [("soltar", 919820)] and ("parar",) in FV.llamadas and WV.v[919820]["topmost"] is False, f"{WV.llamadas} {FV.llamadas}")
WV.llamadas.clear()
FJV.paso(con_v(SUELTAS[2][1]))
chk("…el paso siguiente: nada", WV.llamadas == [], str(WV.llamadas))

# la ventana AJENA (la de Leandro) nunca se toca, ni para soltarla
AJ = cand(808, (-8, -8, 1936, 1048), "Google Flow - Brave", marco=(0, 0, 1920, 1032), topmost=True)
repAJ = {"windowId": 9, "left": -8, "top": -8, "width": 1936, "height": 1048, "state": "maximized", "titulo": "Google Flow", "propia": False, "pestanas": 12}
WA = Falsa([AJ])
FJA = VF.Fijador(WA, franja=FranjaFalsa())
FJA.paso(con_v(SUELTAS[0][1], repAJ))
chk("sin corrida con la pestaña en una ventana AJENA (aunque esté TOPMOST): ni se toca", WA.llamadas == [], str(WA.llamadas))

# --ventana-fija no: nunca (ni con la corrida viva)
WN = Falsa([cand(919820, (1173, 0, 754, 1039), "Google Flow - Brave")])
FN = FranjaFalsa()
FJN = VF.Fijador(WN, franja=FN)
no = con_v(VIVAS[0][1])
no["cfg"]["ventanaFija"] = False
r = FJN.paso(no)
chk("--ventana-fija no con la corrida viva: ni la fija ni lanza la franja", WN.llamadas == [] and ("asegurar", 919820) not in FN.llamadas, f"{WN.llamadas} {FN.llamadas}")
chk("…linea dice --ventana-fija no", "--ventana-fija" in VF.linea(r), VF.linea(r))

# ── 3) estado por el puente ──
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": False, "sin_corrida": True, "motivo": "la cola terminó",
                                               "franja": {"activa": False, "motivo": "sin corrida: el área de trabajo vuelve entera"}}}})
chk("estado sin corrida: «ventana: suelta (sin corrida) …» + «franja: sin reservar — sin corrida…»",
    len(ls) == 2 and ls[0].startswith("ventana: suelta (sin corrida)") and ls[1].startswith("franja: sin reservar") and "sin corrida" in ls[1], repr(ls))
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": True, "rect": [1180, 0, 740, 1032], "motivo": None,
                                               "franja": {"activa": True, "rect": [1180, 0, 1920, 1032], "trabajo": [0, 0, 1180, 1032]}}}})
chk("estado con corrida: «ventana: fija + franja (corrida viva) · …» + «franja reservada: 1180–1920 …»",
    len(ls) == 2 and ls[0].startswith("ventana: fija + franja (corrida viva)") and ls[1].startswith("franja reservada: 1180–1920"), repr(ls))

# ── 4) el puente apagado ──
W4 = Falsa([cand(919820, (1173, 0, 754, 1039), "Google Flow - Brave")])
F4 = FranjaFalsa()
FJ4 = VF.Fijador(W4, franja=F4)
FJ4.paso(CORRIENDO)
W4.llamadas.clear()
F4.llamadas.clear()
r = FJ4.soltar_todo("el puente se apaga")
chk("apagar el puente con la corrida viva: suelta la ventana (NOTOPMOST) y para la franja", W4.llamadas == [("soltar", 919820)]
    and ("parar",) in F4.llamadas and W4.v[919820]["topmost"] is False, f"{W4.llamadas} {F4.llamadas}")
chk("…y el resumen dice «suelta» (lo que `estado` mostraría)", VF.linea(r).startswith("ventana: suelta"), VF.linea(r))
W4.llamadas.clear()
FJ4.soltar_todo("otra vez")
chk("soltar_todo dos veces: ni una llamada de más a la ventana", W4.llamadas == [], str(W4.llamadas))


class FijStub:
    def __init__(self):
        self.n = 0

    def paso(self, foto):
        self.n += 1
        return {"fija": None, "motivo": "x", "hizo": []}


st = FijStub()
pa = threading.Event()
h = threading.Thread(target=VF.vigilar, args=(st, lambda: None), kwargs={"cada": 30.0, "parar": pa}, daemon=True)
h.start()
time.sleep(0.3)
t0 = time.time()
pa.set()
h.join(3.0)
chk("vigilar se frena YA con `parar` (no espera sus 30 s): al apagar, el hilo no la vuelve a fijar después de soltarla",
    not h.is_alive() and time.time() - t0 < 2.0 and st.n >= 1, f"vivo {h.is_alive()} · {time.time() - t0:.1f} s · pasos {st.n}")

SRCP = (FLOW / "puente_flow.py").read_text(encoding="utf-8")
_srv = SRCP[SRCP.find("def servidor"):][:3500]
_fin = _srv[_srv.find("finally:"):]
chk("puente: al apagarse (finally de servidor) frena el hilo y suelta todo (soltar_todo)",
    "soltar_todo" in _fin and ".set()" in _fin and ".join(" in _fin and '"parar"' in _srv, _fin[:400])
_lf = SRCP[SRCP.find("def lanzar_franja"):][:1200]
chk("puente: lanzar_franja le pasa su pid al proceso de la franja (--puente os.getpid())", '"--puente"' in _lf and "os.getpid()" in _lf, _lf[:300])
SRC = (FLOW / "ventana_flow.py").read_text(encoding="utf-8")
chk("ventana_flow.py: `franja --guarda HWND --puente PID`", '"--puente"' in SRC)
_viejo = [ln.strip() for ln in SRCP.splitlines() if "SIEMPRE" in ln and ("ventana" in ln.lower() or "arriba" in ln)]
_uso = [ln for ln in SRCP.splitlines() if "ajustes --ventana-fija si|no" in ln]
chk("puente: el uso / la ayuda de --ventana-fija ya no dicen «SIEMPRE arriba» (dicen «SÓLO durante las corridas»)",
    not _viejo and _uso and "durante las corridas" in _uso[0], repr(_viejo or _uso)[:300])


class MundoP:
    """Windows de mentira del PROCESO de la franja + el puente (vivo / muerto) y el NOTOPMOST de la ventana que guarda."""
    def __init__(self):
        self.monitor, self.banda, self.vive, self.puente = (0, 0, 1920, 1080), None, True, True
        self.llamadas = []

    def trabajo(self):
        l, t, r, b = self.monitor
        return (l, t, min(r, self.banda[0]) if self.banda else r, b - 48)

    def existe(self, hwnd):
        return self.vive

    def areas(self, hwnd):
        return self.trabajo(), self.monitor

    def appbar(self, msg, rect=None):
        self.llamadas.append((msg, tuple(rect) if rect else None))
        if msg == VF.ABM_NEW:
            return True
        if msg == VF.ABM_REMOVE:
            self.banda = None
            return True
        l, t, r, b = rect
        q = (l, t, min(r, self.monitor[2]), min(b, self.monitor[3] - 48))
        if msg == VF.ABM_SETPOS:
            self.banda = q
        return q

    def titular(self, texto):
        self.llamadas.append(("titulo", texto))

    def soltar_ventana(self, hwnd):
        self.llamadas.append(("notopmost", hwnd))


M = MundoP()
R = VF.Reserva(M, 919820, log=None, puente_vivo=lambda: M.puente)
R.empezar()
chk("franja con vigía: puesta (área 0–1180)", M.trabajo() == (0, 0, 1180, 1032), str(M.trabajo()))
chk("tic con el puente vivo: sigue (nada)", R.tic() is True and (VF.ABM_REMOVE, None) not in M.llamadas)
M.puente = False   # el puente murió de golpe (taskkill, se colgó…)
seguir = R.tic()
chk("el puente MURIÓ: tic → ABM_REMOVE (área entera) + NOTOPMOST de la ventana que guardaba, y termina",
    seguir is False and M.llamadas.count((VF.ABM_REMOVE, None)) == 1 and ("notopmost", 919820) in M.llamadas and M.trabajo() == (0, 0, 1920, 1032),
    f"{seguir} {M.llamadas[-4:]}")
M0 = MundoP()
R0 = VF.Reserva(M0, 5, log=None)
R0.empezar()
M0.puente = False
chk("sin vigía (como antes): el tic no mira ningún puente", R0.tic() is True and ("notopmost", 5) not in M0.llamadas)

if os.name == "nt":
    hijo = subprocess.Popen([sys.executable, "-I", "-c", "import time; time.sleep(60)"])
    try:
        vivo = VF.vigia_proceso(hijo.pid)
        chk("vigia_proceso: el puente (un proceso de verdad) vivo → True", vivo() is True)
        hijo.kill()
        hijo.wait(10)
        t0 = time.time()
        while vivo() and time.time() - t0 < 3:
            time.sleep(0.1)
        chk("vigia_proceso: muerto → False (por su handle: un pid reusado no lo engaña)", vivo() is False, f"{time.time() - t0:.1f} s")
    finally:
        if hijo.poll() is None:
            hijo.kill()
    chk("vigia_proceso de un pid que no existe → False (suelta enseguida)", VF.vigia_proceso(4_000_000_000 // 4 * 4)() is False)
    chk("proceso_vivo (una mirada, sin dejar handles): este proceso → True · uno que no existe → False",
        VF.proceso_vivo(os.getpid()) is True and VF.proceso_vivo(4_000_000_000 // 4 * 4) is False)

# ── 4b) la franja es del PUENTE QUE LA LANZÓ: un puente de PRUEBA (las suites levantan `servidor` de verdad; sin corrida para la
#        franja cada 1,5 s y al apagarse) no puede cerrar la del puente de verdad en medio de una corrida ──
t = VF.titulo_franja(919820, (1180, 0, 1920, 1032), 4242)
chk("título de la franja con el pid de su puente", t == "ColaFlowFranja guarda=919820 puente=4242 franja=1180,0,1920,1032", t)
chk("leer_franja lee el pid", VF.leer_franja(t) == {"guarda": 919820, "rect": (1180, 0, 1920, 1032), "puente": 4242}, str(VF.leer_franja(t)))
chk("arrancando (sin franja) con pid", VF.leer_franja(VF.titulo_franja(5, None, 77)) == {"guarda": 5, "rect": None, "puente": 77})
chk("título viejo (lanzada antes del 20-11, sin pid): se sigue leyendo, sin la clave",
    VF.leer_franja("ColaFlowFranja guarda=5 franja=1,2,3,4") == {"guarda": 5, "rect": (1, 2, 3, 4)})
M5 = MundoP()
R5 = VF.Reserva(M5, 919820, log=None, puente=4242)
R5.empezar()
R5.soltar("x")
_tits = [x[1] for x in M5.llamadas if x[0] == "titulo"]
chk("el proceso de la franja pone su pid en CADA título (puesta y soltada)", _tits and all(" puente=4242" in x for x in _tits), str(_tits))
_cf = SRC[SRC.find("def correr_franja"):][:2000]
chk("correr_franja: el pid del puente va a la Reserva y al título de «arrancando»", "puente=puente" in _cf and "titulo_franja(guarda, None, puente)" in _cf)


class WinF:
    """Win32 de mentira del lado del puente: SÓLO franja() · cerrar_franja(hwnd)."""
    def __init__(self, f):
        self.f, self.cerradas = f, []

    def franja(self):
        return dict(self.f) if self.f else None

    def cerrar_franja(self, hwnd):
        self.cerradas.append(hwnd)


VIVOS = {4242}
PUESTA = {"hwnd": 9, "guarda": 919820, "rect": (1180, 0, 1920, 1032)}
for desc, extra, cierra in (("de OTRO puente vivo (el de verdad, visto desde una prueba) → no la toca", {"puente": 4242}, False),
                            ("de un puente que murió → la para", {"puente": 4243}, True),
                            ("sin pid (lanzada antes del 20-11, como la de hoy) → la para", {}, True),
                            ("la de ESTE puente → la para", {"puente": os.getpid()}, True)):
    w5 = WinF({**PUESTA, **extra})
    chk(f"Franja.parar: {desc}", VF.Franja(w5, lambda h: None, vivo=lambda p: p in VIVOS).parar() is cierra
        and w5.cerradas == ([9] if cierra else []), str(w5.cerradas))
w5, L5 = WinF({**PUESTA, "puente": 4242}), []
r5 = VF.Franja(w5, L5.append, vivo=lambda p: p in VIVOS).asegurar(777)
chk("Franja.asegurar con la de otro puente vivo: ni la cierra ni lanza otra", w5.cerradas == [] and L5 == [] and r5["activa"] is False
    and "otro puente" in r5["motivo"], f"{w5.cerradas} {L5} {r5}")
# el Fijador de un puente de prueba: sin corrida (y sin ventana_corrida) muchos pasos + apagarse → la franja de verdad, intacta
w5 = WinF({**PUESTA, "puente": 4242})
W5 = Falsa([cand(919820, (1180, 0, 740, 1032), "Google Flow - Brave", topmost=True)])
FJ5 = VF.Fijador(W5, franja=VF.Franja(w5, lambda h: None, vivo=lambda p: p in VIVOS))
for fo in ({"run": {}}, {"run": {"estado": "terminado"}}, {"run": {"estado": "frenado"}}):
    FJ5.paso(fo)
FJ5.soltar_todo("el puente de prueba se apaga")
chk("un puente de PRUEBA sin corrida (pasos + apagarse): no cierra la franja ni toca la ventana del puente de verdad",
    w5.cerradas == [] and W5.llamadas == [], f"{w5.cerradas} {W5.llamadas}")

# ── 5) la MAQUETA: la extensión de verdad (sin Chrome) pasa por cada fase; sus fotos, clasificadas y al Fijador ──
MAQ = FLOW / "_pruebas" / "rev_v2c" / "maqueta_v2l.js"
NODE = shutil.which("node")
if not NODE:
    chk("node para la maqueta", False, "sin node: la parte 5 no corrió")
else:
    salida = Path(CASA_PRUEBA) / "fotos_corrida.json"
    p = subprocess.run([NODE, str(MAQ), "v2l-corrida-ventana"], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, "MAQ_FOTOS": str(salida)}, timeout=300)
    ver = [ln for ln in p.stdout.splitlines() if ln.startswith("VEREDICTO")]
    chk("maqueta v2l-corrida-ventana: VEREDICTO OK", bool(ver) and " OK" in ver[-1], (ver[-1] if ver else p.stdout[-600:] + p.stderr[-400:]))
    fotos = json.loads(salida.read_text(encoding="utf-8")) if salida.exists() else []
    ESPERA = {"antes": False, "corriendo": True, "pausa_panel": False, "seguir": True, "pausa_puente": False, "seguir_puente": True,
              "freno_cuenta": True, "terminado": False, "empezar2": True, "frenado": False}
    fases = [x.get("fase") for x in fotos]
    chk("maqueta: una foto por fase", fases == list(ESPERA), str(fases))
    for x in fotos:
        v, por = VF.corrida(x)
        chk(f"maqueta · {x.get('fase')} (run {(x.get('run') or {}).get('estado')}): {'viva' if ESPERA.get(x.get('fase')) else 'sin corrida'}",
            v is ESPERA.get(x.get("fase")), f"{v} {por!r} · msg {str((x.get('run') or {}).get('msg'))[:80]!r}")
    # las MISMAS fotos, en orden, al Fijador (con la ventana propia de mentira): fija / suelta en cada cambio y nada más
    WM = Falsa([cand(919820, (1173, 0, 754, 1039), "Google Flow - Brave")])
    FM = FranjaFalsa()
    FJM = VF.Fijador(WM, franja=FM)
    hechos = []
    for x in fotos:
        WM.llamadas.clear()
        FJM.paso({**x, "ventana_corrida": dict(rep), "cfg": {"ventanaFija": True}})
        hechos.append((x.get("fase"), [c[0] for c in WM.llamadas], WM.v[919820]["topmost"]))
    QUIERO = [("antes", [], False), ("corriendo", ["colocar"], True), ("pausa_panel", ["soltar"], False), ("seguir", ["colocar"], True),
              ("pausa_puente", ["soltar"], False), ("seguir_puente", ["colocar"], True), ("freno_cuenta", [], True),
              ("terminado", ["soltar"], False), ("empezar2", ["colocar"], True), ("frenado", ["soltar"], False)]
    chk("maqueta → Fijador: fija al Empezar/Seguir, suelta en la pausa pedida / al terminar / frenada; el freno de cuenta la deja "
        "quieta (fija)",
        hechos == QUIERO, str(hechos))

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
