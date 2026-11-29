# -*- coding: utf-8 -*-
"""test_franja_derecha.py — (Leandro 20-11 «se puede que las demás ventanas ocupen el resto disponible únicamente? porque parte
de esas ventanas queda oculto detrás de la ventana Flow»)

La columna de la ventana PROPIA de Flow (derecha, 1/3 + 100 px; 1920×1032 → 1180–1920) se RESERVA como la barra de tareas puesta
a un costado: una AppBar de Windows (SHAppBarMessage ABM_NEW / QUERYPOS / SETPOS, ABE_RIGHT; ABM_REMOVE al soltar). Windows achica
el área de trabajo a 0–1180 y las ventanas MAXIMIZADAS de cualquier programa se reacomodan solas; las demás no se tocan.
La registra un proceso chico (ventana OCULTA + su bucle de mensajes: `ventana_flow.py franja --guarda HWND`) atado a la VENTANA de
Flow, no al puente: si la ventana se cierra suelta la reserva y se va; `ajustes --ventana-fija no` también la suelta. Uno solo a la
vez (candado = mutex con nombre). Si muere, Windows la libera solo (medido 20-11).

Prueba (sin tocar el escritorio: el Windows de la AppBar es de mentira; el candado es un mutex de verdad con otro nombre):
  1) la cuenta: la franja = la columna de zona_derecha (fuente única) y el área SIN la reserva propia (sin_franja) → con la reserva
     puesta la ventana NO se encoge (sin la guarda: 1180 → 687 → …, en bucle);
  2) la Reserva (el proceso): ABM_NEW + QUERYPOS + SETPOS a 1180–1920; nuestro propio SETPOS dispara 2 ABN_POSCHANGED → ni un
     SETPOS más (idempotente); cambio de pantalla → se reubica; la ventana se cierra → ABM_REMOVE una vez y termina;
  3) el candado: un 2.º proceso no la toma (y la toma cuando el 1.º la suelta: el relevo al cambiar de ventana);
  4) el Fijador (puente): con la franja puesta la ventana queda quieta en 1180,0 740×1032; lanza la franja cuando la ventana está
     fija en su lugar; `--ventana-fija no` y la ventana ajena la paran; quieta / sin foto no la tocan;
  5) `estado`: «franja reservada: 1180–1920 …» o por qué no; el cableado del puente (lanzar_fondo, Franja) y la ventana oculta
     (nunca se muestra, nada que dé el foco).
Forma copiada de test_ventana_fija_0723.py (casa temporal COLA_FLOW_HOME antes del import · Falsa con SÓLO los métodos de Win32).
"""
import copy
import os
import subprocess
import sys
import tempfile
from pathlib import Path

CASA_PRUEBA = tempfile.mkdtemp(prefix="cf-franja-")
os.environ["COLA_FLOW_HOME"] = CASA_PRUEBA   # ANTES del import: CASA / puente.log salen de acá
os.environ["COLA_FLOW_SONAR"] = "0"

FLOW = Path(__file__).resolve().parents[1] / "flow"
sys.path.insert(0, str(FLOW))
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import puente_flow as PF  # noqa: E402

VF = PF.VF
chk("el puente carga ventana_flow.py", VF is not None)
if VF is None:
    sys.exit(1)
TIENE = {n: hasattr(VF, n) for n in ("franja_de", "sin_franja", "libre", "Reserva", "Franja", "tomar_candado", "linea_franja",
                                     "titulo_franja", "leer_franja")}
chk("ventana_flow.py tiene la franja (franja_de · sin_franja · libre · Reserva · Franja · tomar_candado · linea_franja · títulos)",
    all(TIENE.values()), str([n for n, v in TIENE.items() if not v]))
if not all(TIENE.values()):
    print(f"\n✗ {len(fallas)} falla(s)")
    sys.exit(1)

# ── 1) la cuenta ──
chk("franja = la columna de zona_derecha: 1920×1032 → 1180,0–1920,1032", VF.franja_de((0, 0, 1920, 1032)) == (1180, 0, 1920, 1032),
    str(VF.franja_de((0, 0, 1920, 1032))))
F0 = (1180, 0, 1920, 1032)
chk("sin_franja: con la reserva puesta (área 0–1180) la cuenta usa 0–1920", VF.sin_franja((0, 0, 1180, 1032), F0) == (0, 0, 1920, 1032),
    str(VF.sin_franja((0, 0, 1180, 1032), F0)))
chk("sin_franja: Windows todavía no achicó (0–1920): igual", VF.sin_franja((0, 0, 1920, 1032), F0) == (0, 0, 1920, 1032))
chk("sin_franja: sin franja: igual", VF.sin_franja((0, 0, 1920, 1032), None) == (0, 0, 1920, 1032))
chk("sin_franja: la franja es de OTRO monitor (a la derecha): igual", VF.sin_franja((0, 0, 1920, 1032), (3527, 0, 4480, 1392)) == (0, 0, 1920, 1032))
chk("sin_franja: monitor de ABAJO (no se solapan en alto): igual", VF.sin_franja((0, 1080, 1920, 2112), F0) == (0, 1080, 1920, 2112))
# barra de tareas a la DERECHA (48 px): área sin la franja 0–1872 → franja 1148–1872 → área con la franja 0–1148
FB = VF.franja_de((0, 0, 1872, 1080))
chk("barra a la derecha: franja 1148–1872, pegada a la barra", FB == (1148, 0, 1872, 1080), str(FB))
chk("barra a la derecha: sin_franja(0–1148) = 0–1872", VF.sin_franja((0, 0, 1148, 1080), FB) == (0, 0, 1872, 1080))


def area_con(franja, monitor=(0, 0, 1920, 1080), barra=48):
    """Lo que hace Windows: el monitor menos la barra (abajo) menos la AppBar de la derecha."""
    l, t, r, b = monitor
    return (l, t, min(r, franja[0]) if franja else r, b - barra)


f, f_ingenua = F0, F0
for _ in range(4):   # 4 vueltas: el puente y el proceso re-calculan sobre el área que dejó la vuelta anterior
    f = VF.franja_de(VF.sin_franja(area_con(f), f))
    f_ingenua = VF.franja_de(area_con(f_ingenua))
chk("4 vueltas con la reserva puesta: la franja NO se encoge (1180–1920)", f == F0, str(f))
chk("(sin la guarda se encogería: 4 vueltas → otra cosa, así el test sabe distinguir)", f_ingenua != F0, str(f_ingenua))
CL = {"trabajo": (0, 0, 1180, 1032), "franja": F0}
chk("libre(c) = el área de la ventana sin la reserva propia", VF.libre(CL) == (0, 0, 1920, 1032) and VF.libre({"trabajo": (0, 0, 1920, 1032)}) == (0, 0, 1920, 1032))
t = VF.titulo_franja(919820, (1180, 0, 1920, 1032))
chk("título de la ventana oculta: dice qué guarda y la franja", VF.leer_franja(t) == {"guarda": 919820, "rect": (1180, 0, 1920, 1032)}, t)
chk("título sin franja (arrancando / soltada)", VF.leer_franja(VF.titulo_franja(5, None)) == {"guarda": 5, "rect": None})
chk("título ajeno: None", VF.leer_franja("Bloc de notas") is None)


# ── 2) la Reserva (lo que hace el proceso) con un Windows de mentira ──
class Mundo:
    """Windows de mentira para la AppBar: SÓLO existe · areas · appbar · titular (si la Reserva pidiera otra cosa, revienta)."""
    def __init__(self, monitor=(0, 0, 1920, 1080), barra=48):
        self.monitor, self.barra, self.vive, self.banda, self.reg = monitor, barra, True, None, False
        self.llamadas, self.titulo = [], None

    def trabajo(self):
        l, t, r, b = self.monitor
        return (l, t, min(r, self.banda[0]) if self.banda else r, b - self.barra)

    def existe(self, hwnd):
        return self.vive

    def areas(self, hwnd):
        return self.trabajo(), self.monitor

    def _ajustar(self, rect):   # QUERYPOS / SETPOS: le saca la barra de abajo; nunca cuenta la propia (vivo 20-11: 1920 con la franja puesta)
        l, t, r, b = rect
        return (l, t, min(r, self.monitor[2]), min(b, self.monitor[3] - self.barra))

    def appbar(self, msg, rect=None):
        self.llamadas.append((msg, tuple(rect) if rect else None))
        if msg == VF.ABM_NEW:
            self.reg = True
            return True
        if msg == VF.ABM_REMOVE:
            self.reg, self.banda = False, None
            return True
        q = self._ajustar(rect)
        if msg == VF.ABM_SETPOS:
            self.banda = q
        return q

    def titular(self, texto):
        self.llamadas.append(("titulo", texto))
        self.titulo = texto


def setpos(m):
    return [x for x in m.llamadas if x[0] == VF.ABM_SETPOS]


M = Mundo()
R = VF.Reserva(M, 919820, log=None)
ok = R.empezar()
chk("empezar: ABM_NEW + SETPOS 1180,0–1920,1032 → el área de trabajo pasa a 0–1180", ok and M.reg and M.banda == F0 and M.trabajo() == (0, 0, 1180, 1032),
    f"{M.banda} {M.trabajo()}")
i_tit = next((i for i, x in enumerate(M.llamadas) if x[0] == "titulo" and "franja=1180" in x[1]), 99)
i_set = next((i for i, x in enumerate(M.llamadas) if x[0] == VF.ABM_SETPOS), -1)
chk("el título con la franja va ANTES del SETPOS (el puente nunca ve el área achicada sin la franja que la achicó)", i_tit < i_set, str(M.llamadas))
M.llamadas.clear()
R.ubicar()
R.ubicar()   # nuestro propio SETPOS dispara 2 ABN_POSCHANGED (vivo 20-11)
chk("2 ABN_POSCHANGED (los nuestros): ni un SETPOS más (idempotente, nada de bucle)", setpos(M) == [] and M.banda == F0, str(M.llamadas))
chk("tic con la ventana viva y el mismo monitor: nada", R.tic() is True and setpos(M) == [] and not any(x[0] == VF.ABM_REMOVE for x in M.llamadas))
M.llamadas.clear()
M.monitor = (0, 0, 2560, 1440)   # cambió la resolución
R.ubicar()
chk("cambio de pantalla (2560×1440): se reubica a 1607–2560 (1/3 + 100 del área SIN la propia)", M.banda == (1607, 0, 2560, 1392), str(M.banda))
M.llamadas.clear()
M.monitor = (0, 0, 1920, 1080)
chk("tic: el monitor cambió → se reubica sola", R.tic() is True and M.banda == F0, str(M.banda))
M.llamadas.clear()
M.vive = False   # Leandro (o Brave) cerró la ventana de Flow
chk("la ventana de Flow se cerró: tic → ABM_REMOVE y termina (False)", R.tic() is False and M.llamadas.count((VF.ABM_REMOVE, None)) == 1
    and M.banda is None and M.trabajo() == (0, 0, 1920, 1032), str(M.llamadas))
M.llamadas.clear()
R.soltar("otra vez")
chk("soltar dos veces: un solo ABM_REMOVE", not any(x[0] == VF.ABM_REMOVE for x in M.llamadas), str(M.llamadas))
M2 = Mundo()
R2 = VF.Reserva(M2, 7, log=None)
R2.empezar()
R2.soltar("--ventana-fija no")
chk("soltar a pedido (WM_CLOSE): ABM_REMOVE y el área vuelve entera", M2.trabajo() == (0, 0, 1920, 1032) and (VF.ABM_REMOVE, None) in M2.llamadas)

# ── 3) el candado: un solo proceso a la vez (mutex con nombre de verdad; otro nombre que el vivo) ──
if os.name == "nt":
    NOMBRE = f"Local\\ColaFlowFranjaPrueba-{os.getpid()}"
    h = VF.tomar_candado(NOMBRE, 0)
    chk("candado: el 1.º lo toma", bool(h))
    HIJO = ("import sys; sys.path.insert(0, sys.argv[1]); import ventana_flow as VF; "
            "h = VF.tomar_candado(sys.argv[2], float(sys.argv[3])); sys.exit(0 if h else 7)")
    p = subprocess.run([sys.executable, "-I", "-c", HIJO, str(FLOW), NOMBRE, "0.3"], capture_output=True, text=True)
    chk("candado: un 2.º proceso NO lo toma (sale sin hacer nada)", p.returncode == 7, f"{p.returncode} {p.stderr[-200:]}")
    VF.soltar_candado(h)
    p = subprocess.run([sys.executable, "-I", "-c", HIJO, str(FLOW), NOMBRE, "0.3"], capture_output=True, text=True)
    chk("candado: soltado el 1.º, el siguiente lo toma (el relevo)", p.returncode == 0, f"{p.returncode} {p.stderr[-200:]}")
    chk("el candado vivo se llama Local\\ColaFlowFranja", VF.FRANJA_CANDADO == "Local\\ColaFlowFranja")


# ── 4) el Fijador (el puente) con la franja ──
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
    """El que lanza / para el proceso, de mentira: anota."""
    def __init__(self):
        self.llamadas = []
        self.guarda = None

    def asegurar(self, hwnd):
        self.llamadas.append(("asegurar", hwnd))
        self.guarda = hwnd
        return {"activa": True, "rect": [1180, 0, 1920, 1032], "guarda": hwnd}

    def parar(self):
        self.llamadas.append(("parar",))
        self.guarda = None
        return True

    def estado(self):
        return {"activa": self.guarda is not None, "rect": [1180, 0, 1920, 1032] if self.guarda else None, "motivo": None if self.guarda else "no hay"}


rep = {"windowId": 7, "left": 1173, "top": 0, "width": 754, "height": 1039, "state": "normal", "titulo": "Google Flow", "propia": True, "pestanas": 1}


def foto(v=rep, **extra):
    # (20-11) con la corrida VIVA: sin corrida la ventana y la franja se sueltan (test_ventana_solo_corrida.py)
    return {"version": "0.7.2.24", "run": {"estado": "corriendo"}, "cfg": {"ventanaFija": True}, "ventana_corrida": dict(v), **extra}


# la ventana YA en su lugar y la reserva puesta: Windows dice área 0–1180 → la cuenta (sin la propia) la deja quieta
BIEN = cand(919820, (1173, 0, 754, 1039), "Google Flow - Mentra Labs - Brave", topmost=True, trabajo=(0, 0, 1180, 1032), franja=F0)
acc, obj, vis = VF.plan(BIEN)
chk("plan con la reserva puesta (área 0–1180 + franja): NADA, la ventana sigue en 1180,0 740×1032", acc == [] and vis == (1180, 0, 740, 1032), f"{acc} {vis}")
W = Falsa([BIEN], principal={"trabajo": (0, 0, 1180, 1032), "escala": 1.0, "franja": F0})
FR = FranjaFalsa()
FJ = VF.Fijador(W, franja=FR)
r = FJ.paso(foto())
chk("Fijador con la reserva puesta: ni un SetWindowPos (no se encoge)", W.llamadas == [] and r.get("rect") == [1180, 0, 740, 1032], f"{W.llamadas} {r.get('rect')}")
chk("…y asegura la franja de ESA ventana", FR.llamadas == [("asegurar", 919820)], str(FR.llamadas))
chk("…resumen con la franja + el área de trabajo real (0–1180)", (r.get("franja") or {}).get("activa") is True and r["franja"].get("trabajo") == [0, 0, 1180, 1032], str(r.get("franja")))
ob = FJ.objetivo()
chk("objetivo de una ventana NUEVA con la reserva puesta: 1173,0 754×1039 (no se encoge)", ob == {"left": 1173, "top": 0, "width": 754, "height": 1039}, str(ob))
for _ in range(5):
    FJ.paso(foto())
chk("5 pasos más: la ventana quieta", W.llamadas == [], str(W.llamadas))
FR.llamadas.clear()

apagada = foto()
apagada["cfg"]["ventanaFija"] = False
r = FJ.paso(apagada)
chk("--ventana-fija no: suelta la ventana Y para la franja", W.llamadas == [("soltar", 919820)] and ("parar",) in FR.llamadas and r["franja"].get("activa") is False, f"{W.llamadas} {FR.llamadas} {r.get('franja')}")
chk("…linea: «franja: sin reservar — …--ventana-fija no…»", "sin reservar" in (VF.linea_franja(r["franja"]) or "") and "ventana-fija no" in VF.linea_franja(r["franja"]), VF.linea_franja(r["franja"]))
W.llamadas.clear()
FR.llamadas.clear()
W.v[919820].update(trabajo=(0, 0, 1920, 1032), franja=None)   # Windows devolvió el área entera
r = FJ.paso(foto())
chk("--ventana-fija si otra vez: fija la ventana y vuelve a asegurar la franja", W.llamadas == [("colocar", 919820, None)] and FR.llamadas == [("asegurar", 919820)], f"{W.llamadas} {FR.llamadas}")
FR.llamadas.clear()
W.llamadas.clear()

for k, v in (("freno_cuenta", {"motivo": "desafío"}), ("necesita_mano", "Falta tu mano"), ("inusual", {"t": "x", "espera": "freno"})):
    FJ.paso(foto(**{k: v}))
chk("quieta (le toca a Leandro): ni asegura ni para la franja", FR.llamadas == [], str(FR.llamadas))
FJ.paso(None)
chk("sin foto (puente recién prendido): no para la franja", FR.llamadas == [], str(FR.llamadas))

W.llamadas.clear()
r = FJ.paso(foto({**rep, "propia": False, "pestanas": 3}))   # la corrida terminó en una ventana ajena
chk("la ventana fija dejó de ser la propia: suelta la ventana y para la franja", ("soltar", 919820) in W.llamadas and ("parar",) in FR.llamadas, f"{W.llamadas} {FR.llamadas}")

# sin franja (Falsa vieja / ninguna): el Fijador de siempre (los tests de 0723 siguen igual)
W9 = Falsa([cand(202, (200, 100, 1000, 800), "Flow - Brave")])
F9 = VF.Fijador(W9)
r = F9.paso(foto({**rep, "left": 200, "top": 100, "width": 1000, "height": 800}))
chk("Fijador SIN franja (como antes): mueve y fija, sin «franja» en el resumen", W9.llamadas == [("colocar", 202, (1173, 0, 754, 1039))] and "franja" not in r, f"{W9.llamadas} {r}")


# ── 4b) el que lanza / para (Franja) con un Win32 de mentira ──
class W32F:
    def __init__(self):
        self.f = None
        self.cerradas = []

    def franja(self):
        return copy.deepcopy(self.f)

    def cerrar_franja(self, hwnd):
        self.cerradas.append(hwnd)
        self.f = None


LANZ = []
w = W32F()
FRr = VF.Franja(w, lambda h: LANZ.append(h))
d = FRr.asegurar(919820)
chk("Franja: no hay → la lanza UNA vez (arrancando)", LANZ == [919820] and d.get("activa") is False and "arranc" in (d.get("motivo") or ""), f"{LANZ} {d}")
FRr.asegurar(919820)
chk("Franja: arrancando → no la relanza enseguida", LANZ == [919820], str(LANZ))
w.f = {"hwnd": 55, "guarda": 919820, "rect": (1180, 0, 1920, 1032)}
d = FRr.asegurar(919820)
chk("Franja: la que guarda ESA ventana → activa, nada que hacer", d.get("activa") is True and list(d.get("rect")) == [1180, 0, 1920, 1032] and w.cerradas == [], str(d))
w.f = {"hwnd": 55, "guarda": 111, "rect": (1180, 0, 1920, 1032)}
FRr.t = 0   # (la de antes ya arrancó hace rato)
FRr.asegurar(919820)
chk("Franja: guarda OTRA ventana (la corrida se mudó) → la cierra y lanza la nueva", w.cerradas == [55] and LANZ[-1] == 919820 and len(LANZ) == 2, f"{w.cerradas} {LANZ}")
w.f = {"hwnd": 56, "guarda": 919820, "rect": None}
chk("Franja.parar: cierra la que haya", FRr.parar() is True and w.cerradas[-1] == 56)
chk("Franja.parar sin ninguna: False", FRr.parar() is False)

# ── 5) estado, cableado, nunca el foco ──
LF = VF.linea_franja({"activa": True, "rect": [1180, 0, 1920, 1032], "trabajo": [0, 0, 1180, 1032]})
chk("linea: «franja reservada: 1180–1920 …área de trabajo 0,0–1180,1032…»", LF.startswith("franja reservada: 1180–1920") and "0,0–1180,1032" in LF, LF)
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": True, "rect": [1180, 0, 740, 1032], "motivo": None,
                                               "franja": {"activa": True, "rect": [1180, 0, 1920, 1032], "trabajo": [0, 0, 1180, 1032]}}}})
chk("estado: la línea de la ventana + la de la franja", len(ls) == 2 and ls[1].startswith("franja reservada: 1180–1920"), repr(ls))
ls = PF.lineas_ventana({"puente": {"ventana": {"fija": True, "rect": [1180, 0, 740, 1032], "motivo": None}}})
chk("estado sin franja en el resumen (puente viejo): una línea, como antes", len(ls) == 1, repr(ls))
SRC = (FLOW / "ventana_flow.py").read_text(encoding="utf-8")
malos = [x for x in ("SetForegroundWindow", "SetActiveWindow", "BringWindowToTop", "SetFocus", "SwitchToThisWindow", "AttachThreadInput", "ShowWindow") if x in SRC]
chk("ventana_flow.py no nombra nada que dé el foco ni que MUESTRE la ventana oculta", not malos, str(malos))
chk("la ventana oculta nace sin WS_VISIBLE, toolwindow + noactivate", not (VF.FRANJA_ESTILO & 0x10000000)
    and (VF.FRANJA_ESTILO_EX & 0x80) and (VF.FRANJA_ESTILO_EX & 0x08000000), f"{hex(VF.FRANJA_ESTILO)} {hex(VF.FRANJA_ESTILO_EX)}")
chk("ventana_flow.py se corre como proceso: `franja --guarda HWND` (y `--soltar` / `--estado`)", "def main(" in SRC and '"--guarda"' in SRC and '"--soltar"' in SRC)
SRCP = (FLOW / "puente_flow.py").read_text(encoding="utf-8")
chk("puente: el Fijador nace con la Franja (lanzar_franja)", "VF.Franja(" in SRCP and "def lanzar_franja" in SRCP)
# (vivo 20-11 15:41) el hijo escribía por la salida HEREDADA: su posición en el archivo quedaba vieja y PISABA las líneas que el
# puente agregó mientras tanto («� franja: sin reservar…»). El proceso escribe su registro abriendo el archivo en cada línea.
_lf = SRCP[SRCP.find("def lanzar_franja"):][:900]
chk("puente: lanzar_franja le pasa el registro (--log LOG_P): el hijo no escribe por la salida heredada", '"--log"' in _lf and "LOG_P" in _lf, _lf[:200])
chk("ventana_flow.py: `franja --log RUTA`", '"--log"' in SRC and hasattr(VF, "log_a"))
if hasattr(VF, "log_a"):
    _p = Path(CASA_PRUEBA) / "registro.log"
    _hijo = open(_p, "a", encoding="utf-8")   # la salida heredada (posición vieja)
    L = VF.log_a(_p)
    L("uno")
    with open(_p, "a", encoding="utf-8") as _g:
        _g.write("2026-11-20 00:00:00 el puente escribe en el medio\n")
    L("dos")
    _hijo.close()
    _ls = _p.read_text(encoding="utf-8").splitlines()
    chk("log_a: agrega al final aunque otro escriba en el medio (nada pisado)", len(_ls) == 3 and _ls[0].endswith(" uno")
        and "en el medio" in _ls[1] and _ls[2].endswith(" dos"), repr(_ls))
chk("puente: prender y la franja lanzan por el MISMO helper (lanzar_fondo)", SRCP.count("lanzar_fondo(") >= 3 and "def lanzar_fondo" in SRCP)

# ── 9) (29-11, Leandro «… y el resto la otra ventana») las ventanas NO maximizadas de otros programas debajo de la franja se corren a
# 0–1180 SIN activarlas, una vez por corrida (sin vaivén), y vuelven a su lugar al soltar si siguen donde las dejé ──
cf = getattr(VF, "correr_fuera", None)
chk("correr_fuera: VS Code 16–1820 (1804 de ancho, ajustable) → ocupa el área 0–1180", cf and cf((16, 5, 1804, 1032), 0, 1180) == (0, 5, 1180, 1032),
    str(cf and cf((16, 5, 1804, 1032), 0, 1180)))
chk("correr_fuera: 900–1700 (800 de ancho) → pegada a la franja, mismo tamaño: 380–1180", cf and cf((900, 100, 800, 600), 0, 1180) == (380, 100, 800, 600))
chk("correr_fuera: una que ya está en 0–1180 no se mueve", cf and cf((16, 5, 757, 1032), 0, 1180) == (16, 5, 757, 1032))
chk("correr_fuera: no ajustable y más ancha que el área → pegada a la izquierda, mismo ancho", cf and cf((100, 0, 1500, 800), 0, 1180, False) == (0, 0, 1500, 800))


class ConOtras(Falsa):
    """+ las ventanas de los demás programas (otras · mover_otra) y lo que Leandro les hace."""
    def __init__(self, vs, otras, **kw):
        super().__init__(vs, **kw)
        self.o = {c["hwnd"]: dict(c) for c in otras}

    def otras(self):
        return [copy.deepcopy(c) for c in self.o.values()]

    def info(self, hwnd):
        return copy.deepcopy(self.v.get(hwnd) or self.o.get(hwnd))

    def mover_otra(self, hwnd, rect):
        self.llamadas.append(("mover_otra", hwnd, tuple(rect)))
        x, y, w, h = rect
        self.o[hwnd].update(rect=tuple(rect), marco=(x + 7, y, w - 14, h - 7))


VSC = cand(3001, (9, 5, 1818, 1039), "EdicionClaude - Visual Studio Code")            # visible 16–1820: se mete en la franja
IZQ = cand(3002, (9, 5, 771, 1039), "Explorador")                                      # visible 16–773: no la toca
MAXI = dict(cand(3003, (-8, -8, 1936, 1048), "Otra maximizada"), zoomed=True)         # la acomoda Windows
WO = ConOtras([BIEN], [VSC, IZQ, MAXI], principal={"trabajo": (0, 0, 1180, 1032), "escala": 1.0, "franja": F0})
FJO = VF.Fijador(WO, franja=FranjaFalsa())
r9 = FJO.paso(foto())
mov = [x for x in WO.llamadas if x[0] == "mover_otra"]
chk("con la franja puesta: corre SÓLO la que se mete (VS Code) a 0–1180 visible (con sus bordes: −7,5 1194×1039)",
    mov == [("mover_otra", 3001, (-7, 5, 1194, 1039))], str(mov))
chk("…y lo dice en lo que hizo (va a puente.log)", any("3001" in h for h in r9.get("hizo", [])), str(r9.get("hizo")))
WO.o[3001].update(rect=(9, 5, 1818, 1039), marco=(16, 5, 1804, 1032))   # Leandro la vuelve a llevar a la derecha
WO.llamadas.clear()
for _ in range(5):
    FJO.paso(foto())
chk("sin vaivén: la que Leandro volvió a poner a la derecha no se corre otra vez en la misma corrida", not [x for x in WO.llamadas if x[0] == "mover_otra"],
    str(WO.llamadas))
# otra corrida: la corre de nuevo; al soltar (sin corrida) vuelve a su lugar original
FJO.paso({**foto(), "run": {"estado": "terminado"}})
WO.llamadas.clear()
FJO.paso(foto())
chk("corrida nueva: la vuelve a correr", [x[1] for x in WO.llamadas if x[0] == "mover_otra"] == [3001], str(WO.llamadas))
WO.llamadas.clear()
r9 = FJO.paso({**foto(), "run": {"estado": "terminado"}})
chk("al soltar (la cola terminó): VS Code vuelve a su lugar (9,5 1818×1039), sin activarla", [x for x in WO.llamadas if x[0] == "mover_otra"] == [("mover_otra", 3001, (9, 5, 1818, 1039))],
    str(WO.llamadas))
WO.llamadas.clear()
FJO.paso(foto())
WO.o[3001].update(rect=(200, 100, 900, 700), marco=(207, 100, 886, 693))   # Leandro la acomodó a mano durante la corrida
WO.llamadas.clear()
FJO.soltar_todo("el puente se apaga")
chk("al apagar el puente: la que Leandro movió a mano queda como él la dejó", not [x for x in WO.llamadas if x[0] == "mover_otra"], str(WO.llamadas))
chk("Win32 de verdad: otras() y mover_otra() existen y mover_otra no activa ni cambia el orden (SWP_NOACTIVATE | SWP_NOZORDER)",
    hasattr(VF.Win32, "otras") and hasattr(VF.Win32, "mover_otra") and "SWP_NOACTIVATE | 0x4 | 0x200" in SRC)

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
