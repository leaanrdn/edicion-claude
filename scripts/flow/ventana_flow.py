# -*- coding: utf-8 -*-
"""ventana_flow.py — (0.7.2.23, Leandro 20-11 «que la ventana de google Flow SIEMPRE esté adelante de todo, no completa, sino
redimensionada a 1/3 (dividido horizontalmente) de la pantalla del lado derecho. ponlo en cola flow»)

(0.7.2.24, Leandro 20-11 «que la pestaña de Flow sea en una ventana particular. NUNCA agarrar una ventana ya abierta» · «que no
sea 1/3 solo, sino que ocupe 100px más»)

La ventana PROPIA de Cola Flow (la creó la extensión: `abrir`, o la mudanza de la pestaña al Empezar/Seguir; con UNA sola pestaña,
la de Flow) queda:
  · FIJA arriba de todo: WS_EX_TOPMOST de verdad (HWND_TOPMOST). No el «subir y soltar» de subir_brave_sin_foco.ps1 (19-11,
    SOLVIS: tapada entera → «⏸ Chrome minimizado / pestaña detrás» y el coordinador moviéndola a mano), que esto reemplaza.
  · normal (ni maximizada ni minimizada), pegada a la DERECHA del área de trabajo de SU monitor (sin la barra de tareas), todo el
    alto, 1/3 del ancho + VENTANA_EXTRA_PX: 1920×1032 → 1180,0 740×1032. Lo VISIBLE ocupa eso: los bordes invisibles de Windows
    (7 px a 100 %) van afuera.
  · SIN activarla nunca: SetWindowPos con SWP_NOACTIVATE y SetWindowPlacement con SW_SHOWNOACTIVATE. Este archivo no nombra
    ninguna función que dé el foco (el test lo mira). Sólo se llama a Windows si algo está mal (nada de parpadeo).
Una ventana AJENA (la de Leandro, con sus pestañas) NO se toca nunca, aunque tenga la pestaña de Flow: `estado` dice por qué y la
pestaña se muda sola a la ventana propia al Empezar/Seguir (salvo clics en curso o una subida; 29-11) o con `puente_flow.py abrir`. Si la que estaba
fija deja de ser propia y sola, se suelta (NOTOPMOST).

Quién hace qué: la EXTENSIÓN sólo DICE cuál es (foto.ventana_corrida: windowId + propia + pestañas + bounds en DIP + estado +
título de la pestaña activa) y crea la propia en el lugar que le pasa el puente (`objetivo`, por /api/pendientes); el PUENTE (este
módulo, en un hilo de `puente_flow.py servidor`) la busca entre las ventanas de brave.exe por ese rectángulo, la ubica y la fija.
Por qué no chrome.windows.update(state:'normal'): en Windows restaura con SC_RESTORE, que ACTIVA la ventana (le roba el foco a
Leandro), y el «siempre arriba» lo pone sólo user32 igual.

SÓLO CON CORRIDA VIVA (Leandro 20-11 «perfecto; esta reorganización que sea SOLO cuando debas generar en google flow con
colaflow»; pisa el «SIEMPRE» de la mañana). corrida(foto) lo decide con los estados que la extensión ya escribe (comun.js
CF.ACTIVOS; el puente: instancia_ok / traba_puente), sin estado nuevo:
  · VIVA (fija + franja): 'corriendo' · 'espera' (pestaña detrás, elección, dudoso, cupo, reintento) · 'pausa' AUTOMÁTICA (la
    escribe la extensión CON su cartel: inusual, límite, sin créditos, fuera de Flow…) · freno de cuenta · inusual esperando
    Seguir · la corrida esperando la mano. Las pausas cortas NO la sueltan (un vaivén movería todo: Brave reacomoda sus ventanas
    cada vez que cambia el área de trabajo).
  · SIN CORRIDA (suelta): 'terminado' · 'frenado' (Frenar / Vaciar / el freno al cambiar de página) · 'inactivo' / sin run · la
    pausa PEDIDA (content.js MSG_PAUSA «En pausa (pedida)…», sin cartel: el panel o `mando pausa`) · cortada (no late > 90 s).
    Suelta = HWND_NOTOPMOST sin moverla ni activarla (también una propia que quedó TOPMOST de un puente anterior; la ajena,
    nunca) + la franja ABM_REMOVE (el área de trabajo vuelve entera). Empezar / Seguir la vuelve a fijar en ≤ 1,5 s.
  · El puente se APAGA → suelta las dos (Fijador.soltar_todo, con el hilo ya frenado): sin puente nadie la maneja. Si muere de
    golpe (taskkill, cuelgue), el proceso de la franja vigila su pid (`--puente PID`) y suelta la reserva + el TOPMOST solo.
Cuándo se queda QUIETA (no la mueve ni la restaura; si ya estaba fija, sigue fija): freno de cuenta, un inusual que espera Seguir,
o la corrida esperando la mano de Leandro — ahí le toca a Leandro y puede querer agrandarla. También con pantalla completa (F11).
`puente_flow.py ajustes --ventana-fija no` = nunca (la suelta y deja de moverla); `si` (por defecto) = fija durante las corridas.

(Leandro 20-11 «se puede que las demás ventanas ocupen el resto disponible únicamente? porque parte de esas ventanas queda oculto
detrás de la ventana Flow») FRANJA RESERVADA: la columna de la ventana (1180–1920) se reserva como la barra de tareas puesta a un
costado, con una AppBar de Windows (SHAppBarMessage ABM_NEW · QUERYPOS · SETPOS, ABE_RIGHT; ABM_REMOVE al soltar). Windows achica el
área de trabajo a 0–1180 y las ventanas MAXIMIZADAS de cualquier programa se reacomodan solas; a las demás no se las toca.
  · La registra un proceso chico SIN ventana visible (`ventana_flow.py franja --guarda HWND --puente PID`, pythonw: ventana OCULTA +
    su bucle de mensajes), atado a la VENTANA de Flow y al PUENTE: si la ventana se cierra suelta la reserva y se va; si el puente
    muere, suelta la reserva + el TOPMOST de la ventana y se va; sin corrida, `ajustes --ventana-fija no` (o la ventana deja de ser
    la propia) el puente lo para. Uno solo a la vez (candado: mutex «Local\\ColaFlowFranja»); si muere, Windows la libera solo
    (vivo 20-11: < 1 s).
  · La cuenta: la franja es la columna de zona_derecha (fuente única) y TODO cálculo usa el área SIN la reserva propia
    (sin_franja / libre; el proceso, ABM_QUERYPOS del monitor entero, que nunca cuenta la propia): con el área ya achicada la
    ventana se encogería en bucle (1180 → 687 → …).
  · Ancho = lo VISIBLE de la ventana (740): el borde de una maximizada cae justo en 1180, sin rendija ni solape a la vista; los 7 px
    de borde invisible de Brave (1173–1180) quedan encima de la maximizada (ahí el mouse agarra el borde de Flow).
  · El proceso lo lanza el hilo del puente (Franja.asegurar) cuando la ventana está fija en su lugar; el puente lo encuentra por la
    clase de su ventana oculta (FRANJA_CLASE) y lee del TÍTULO qué ventana guarda y qué franja puso. Su registro va a puente.log
    con `--log` (abre y agrega por línea; por la salida heredada pisaba las líneas del puente, vivo 20-11 15:41).
  · Vivo 20-11: Brave acomoda SUS ventanas al área nueva cada vez que cambia (también las NO maximizadas: la de Leandro pasó de
    8–1912 a 8–1172) y empuja la de Flow adentro del área; el Fijador la devuelve a 1180 en ≤ 1,5 s (un salto, sólo al poner la
    reserva). Un puente VIEJO (sin sin_franja) con la reserva puesta la achicaba a 687 y peleaba contra el mínimo de Brave (~500 px).
  · CLI: `ventana_flow.py franja --estado` (qué hay y el área) · `franja --soltar` (YA; con una corrida viva el puente la vuelve
    a poner: para que no vuelva, `puente_flow.py ajustes --ventana-fija no`).

(29-11, Leandro «arreglá y dejá clean el re-sizing de las ventanas: ventana ÚNICA de Cola Flow en el tercio derecho, y el resto la
otra ventana») Por qué casi nunca quedaba armada, y qué cambió (el diseño de arriba NO cambia):
  · La MUDANZA al Seguir no pasaba nunca: control.js aPropia pedía «nada en vuelo» con el criterio de RECARGAR (CF.ocupado + la
    memoria de la pestaña) y además «la corrida está pausa»; tras una pausa siempre hay un video generándose o «preparando un
    envío» → la pestaña se quedaba en la ventana de Leandro y acá sólo se veía «sin fijar — … no la toco». Mudar no recarga (misma
    pestaña, Flow sigue generando): ahora la frenan sólo los clics en curso o una subida (comun.js CF.noMudar).
  · DOS «propias»: `abrir` creaba una y la mudanza otra (hasta 10 anotadas). Ahora UNA sola anotada; si ya hay una propia con sólo
    pestañas de Flow (las de `abrir`), la de la corrida ENTRA ahí (tabs.move) y esas se cierran (son de Cola Flow).
  · Las ventanas NO maximizadas de otros programas debajo de la franja quedaban tapadas (Windows sólo acomoda las maximizadas):
    Fijador._correr_otras las corre a 0–1180 (correr_fuera) sin activarlas, una vez por corrida; al soltar la franja vuelven a su
    lugar si siguen donde las dejé (_devolver_otras). Si el puente muere de golpe, quedan corridas (la franja sí se suelta sola).
  · La pausa automática por RECARGA («Se recargó la pestaña» / «Se cortó (¿se cerró Chrome?)», cartel 'recarga') no se retoma
    sola: ahora cuenta como SIN corrida (PAUSAS_ESPERAN_SEGUIR) y suelta; antes dejaba la pantalla partida hasta el próximo Seguir.
  · Sigue abierto (no es de este archivo): con 740 px Flow esconde el ⚙ («vídeos silenciosos» pide la mano, IMPREVISTOS 23-11 G) y
    la ventana sin foco puede dejar un clic sin entrar (27-11); con la ventana TOPMOST y visible Chrome no la da por tapada, pero el
    foco del SO no se roba nunca (diseño).
"""
from __future__ import annotations

import os
import re
import sys
import time

VENTANA_EXTRA_PX = 100   # px de pantalla sobre 1/3 del ancho (Leandro 20-11 «que no sea 1/3 solo, sino que ocupe 100px más»)
TOL = 2           # px: ya está en su lugar (nada de parpadeo por 1 px)
TOL_MATCH = 3     # px: el rectángulo de la extensión (DIP → px) contra el de Windows
CADA_S = 1.5      # cada cuánto mira (una ventana minimizada vuelve sola en ≤ 1,5 s)
PAUSA_PEDIDA = "En pausa (pedida)"   # = el comienzo de content.js MSG_PAUSA: la pausa de Leandro / `mando pausa` (sin cartel)
# (29-11) pausas automáticas que NO se retoman solas (cartel de comun.js; la de «Se recargó la pestaña» / «Se cortó (¿se cerró
# Chrome?)»): esperan un Seguir de Leandro o de Claude, a veces horas → sin corrida (suelta). Vivo 29-11 03:02: con la pestaña en la
# propia, la pausa «Se cortó» dejaba la pantalla partida y la ventana arriba de todo sin generar nada.
PAUSAS_ESPERAN_SEGUIR = ("recarga",)

SWP_NOSIZE, SWP_NOMOVE, SWP_NOACTIVATE = 0x1, 0x2, 0x10
SWP_COLOCAR = SWP_NOACTIVATE                           # mover + tamaño + HWND_TOPMOST, en UNA llamada
SWP_FIJAR = SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE   # sólo el «siempre arriba» (o soltarlo)
HWND_TOPMOST, HWND_NOTOPMOST = -1, -2
SW_SIN_ACTIVAR = 4                                     # SW_SHOWNOACTIVATE: restaura (minimizada / maximizada) sin activar
WPF_RESTORETOMAXIMIZED = 0x2

# la franja reservada (AppBar)
ABM_NEW, ABM_REMOVE, ABM_QUERYPOS, ABM_SETPOS = 0, 1, 2, 3
ABE_RIGHT = 2
ABN_POSCHANGED = 1
FRANJA_CLASE = "ColaFlowFranja"            # la clase de la ventana OCULTA del proceso (el puente la busca con FindWindowW)
FRANJA_CANDADO = "Local\\ColaFlowFranja"   # mutex con nombre: un solo proceso de franja a la vez
FRANJA_ESTILO = 0x80000000                 # WS_POPUP, SIN WS_VISIBLE: nunca se muestra
FRANJA_ESTILO_EX = 0x80 | 0x08000000       # WS_EX_TOOLWINDOW (sin botón en la barra) | WS_EX_NOACTIVATE
WM_FRANJA = 0x8000 + 0x31                  # WM_APP + 0x31: los avisos de la AppBar (ABN_*)
TIC_FRANJA_MS = 1000                       # cada cuánto mira si la ventana de Flow sigue viva / cambió de monitor
RELANZAR_S = 5.0                           # el puente no relanza la franja antes (arranca en < 1 s); con fallas seguidas, ×2 hasta 300 s


# ===================================================================== lo puro (el test lo prueba sin Windows)
def zona_derecha(trabajo) -> tuple:
    """Área de trabajo (izq, arr, der, aba) en px → lo visible de la ventana (x, y, ancho, alto): pegada a la derecha, todo el
    alto, 1/3 del ancho + VENTANA_EXTRA_PX. 1920×1032 → 1180,0 740×1032."""
    l, t, r, b = (int(v) for v in trabajo)
    w = round((r - l) / 3) + VENTANA_EXTRA_PX
    return (r - w, t, w, b - t)


def franja_de(trabajo) -> tuple:
    """La franja a reservar (izq, arr, der, aba): la MISMA columna que lo visible de la ventana (zona_derecha), todo el alto del
    área. 1920×1032 → 1180,0–1920,1032. `trabajo` = el área SIN la reserva propia (sin_franja / libre)."""
    x, y, w, h = zona_derecha(trabajo)
    return (x, y, x + w, y + h)


def sin_franja(trabajo, franja) -> tuple:
    """El área de trabajo SIN la reserva propia. Con la franja puesta Windows achica el área (0–1180); si la cuenta usara ésa, la
    ventana se encogería en bucle. Si el borde derecho del área cae dentro de la franja (franja.izq − TOL ≤ der ≤ franja.der) y se
    solapan en alto (mismo monitor), el borde vuelve a franja.der; si no (otra pantalla, sin franja), el área queda igual."""
    l, t, r, b = (int(v) for v in trabajo)
    if not franja:
        return (l, t, r, b)
    fl, ft, fr, fb = (int(v) for v in franja)
    if fl - TOL <= r <= fr and ft < b and fb > t:
        return (l, t, fr, b)
    return (l, t, r, b)


def libre(c: dict) -> tuple:
    """El área de la ventana (info de Win32: «trabajo» = el que dice Windows, «franja» = la reservada) sin la reserva propia."""
    return sin_franja(c["trabajo"], c.get("franja"))


def titulo_franja(guarda, rect, puente=None) -> str:
    """El título de la ventana oculta del proceso: qué ventana guarda, qué puente la lanzó (pid, 20-11) y qué franja puso (el
    puente lo lee: no hay archivos)."""
    return (f"{FRANJA_CLASE} guarda={int(guarda)}" + (f" puente={int(puente)}" if puente else "")
            + (" franja={},{},{},{}".format(*(int(v) for v in rect)) if rect else ""))


def leer_franja(titulo: str) -> dict | None:
    """titulo_franja al revés: {"guarda": hwnd, "rect": (izq, arr, der, aba) | None[, "puente": pid]}, o None si no es una franja.
    "puente" sólo si el título lo trae (las lanzadas antes del 20-11 no)."""
    m = re.match(rf"{FRANJA_CLASE} guarda=(\d+)(?: puente=(\d+))?(?: franja=(-?\d+),(-?\d+),(-?\d+),(-?\d+))?$", str(titulo or ""))
    if not m:
        return None
    d = {"guarda": int(m.group(1)), "rect": tuple(int(v) for v in m.groups()[2:]) if m.group(3) is not None else None}
    if m.group(2) is not None:
        d["puente"] = int(m.group(2))
    return d


def linea_franja(f) -> str | None:
    """El 2.º renglón de `estado`: «franja reservada: 1180–1920 · …» o por qué no."""
    if not isinstance(f, dict):
        return None
    if f.get("activa") and f.get("rect"):
        l, t, r, b = f["rect"]
        tr = f.get("trabajo")
        return (f"franja reservada: {l}–{r} (las ventanas MAXIMIZADAS usan el resto"
                + (f": área de trabajo {tr[0]},{tr[1]}–{tr[2]},{tr[3]}" if tr else "") + ")")
    return "franja: sin reservar — " + str(f.get("motivo") or "?")


def correr_fuera(vis, izq, der, ajustable=True) -> tuple:
    """(29-11, Leandro «el resto la otra ventana») Lo VISIBLE (x, y, w, h) de una ventana NO maximizada que se mete en la franja →
    adónde va para quedar entera en izq–der (el área libre, 0–1180): se corre a la izquierda lo justo (pegada a la franja) sin cambiar
    el tamaño; si es más ancha que el área, ocupa el área entera (sólo si es `ajustable`; si no, queda pegada a izq). Alto y y, igual."""
    x, y, w, h = (int(v) for v in vis)
    izq, der = int(izq), int(der)
    if w >= der - izq:
        return (izq, y, der - izq if ajustable else w, h)
    return (min(x, der - w) if x + w > der else x, y, w, h)


def con_bordes(vis, bordes) -> tuple:
    """Lo VISIBLE (x, y, w, h) + los bordes invisibles (izq, arr, der, aba) = el rectángulo de la ventana (SetWindowPos)."""
    x, y, w, h = vis
    il, it, ir, ib = bordes
    return (x - il, y - it, w + il + ir, h + it + ib)


def bordes_tipicos(escala) -> tuple:
    """Los bordes invisibles de Windows 10/11 sin medir (7 px a 100 %, arriba 0): para restaurar una maximizada (su marco de DWM
    no sirve) y para el lugar de una ventana que todavía no existe."""
    s = round(7 * float(escala or 1.0))
    return (s, 0, s, s)


def objetivo_dip(trabajo, escala, bordes=None) -> dict:
    """El lugar de la ventana PROPIA para chrome.windows.create (DIP = px / escala; con los bordes invisibles, como
    chrome.windows los cuenta). Así nace donde va y el puente sólo le pone el «siempre arriba»."""
    s = float(escala or 1.0)
    x, y, w, h = con_bordes(zona_derecha(trabajo), bordes or bordes_tipicos(s))
    return {"left": round(x / s), "top": round(y / s), "width": round(w / s), "height": round(h / s)}


def bordes_de(c) -> tuple:
    """Bordes invisibles medidos: GetWindowRect − DWMWA_EXTENDED_FRAME_BOUNDS (sólo valen con la ventana normal)."""
    (x, y, w, h), (mx, my, mw, mh) = c["rect"], c["marco"]
    b = (mx - x, my - y, (x + w) - (mx + mw), (y + h) - (my + mh))
    return b if all(0 <= v <= 40 for v in b) else (0, 0, 0, 0)


def cerca(a, b, tol=TOL) -> bool:
    return a is not None and b is not None and len(a) == len(b) and all(abs(int(p) - int(q)) <= tol for p, q in zip(a, b))


def _fmt(r) -> str:
    x, y, w, h = r
    return f"{x},{y} {w}×{h}"


def elegir(rep: dict, cands: list, recordada=None):
    """Cuál de las ventanas de brave.exe es la que dice la extensión (bounds en DIP × su escala = px). Devuelve (hwnd, None) o
    (None, motivo). Minimizada: por su lugar «normal». Varias en el mismo lugar: desempata el título de la pestaña activa, después
    la que ya estaba fija; si igual quedan varias, NINGUNA (nunca adivina: fijar la equivocada taparía la de Flow)."""
    try:
        dip = tuple(float(rep[k]) for k in ("left", "top", "width", "height"))
    except Exception:
        return None, "la extensión no dijo el lugar de la ventana"
    hits = []
    for c in cands:
        s = float(c.get("escala") or 1.0)
        px = tuple(round(v * s) for v in dip)
        tol = max(TOL_MATCH, round(2 * s))
        rects = [c.get("rect"), c.get("marco")] + ([c.get("normal")] if c.get("iconic") or c.get("zoomed") else [])
        if any(cerca(px, r, tol) for r in rects if r):
            hits.append(c)
    if len(hits) == 1:
        return hits[0]["hwnd"], None
    if not hits:
        return None, f"ninguna ventana de Brave en {_fmt(tuple(round(v) for v in dip))} (el lugar que dice la extensión)"
    t = str(rep.get("titulo") or "").strip()
    if t:
        tt = [c for c in hits if str(c.get("titulo") or "").startswith(t)]
        if len(tt) == 1:
            return tt[0]["hwnd"], None
        hits = tt or hits
    if recordada is not None and any(c["hwnd"] == recordada for c in hits):
        return recordada, None
    return None, (f"{len(hits)} ventanas de Brave en el mismo lugar{' y con el mismo título' if t else ''}: "
                  "no sé cuál es la de Flow (no fijo ninguna)")


def plan(c: dict, bordes=None):
    """(acciones, rectángulo de la ventana, rectángulo visible). Acciones: «restaurar» (minimizada / maximizada: primero),
    «mover» (lo visible no está en su lugar), «fijar» (le falta WS_EX_TOPMOST). Ya bien → [] (ni una llamada a Windows).
    Minimizada / maximizada: se restaura directo a su lugar con los bordes ya medidos o, sin medir, los típicos (vivo 20-11 14:22:
    con 0,0,0,0 quedaba 14 px más angosta y el «mover» del mismo paso, con el marco de DWM todavía viejo, la dejaba 664).
    El área es la de SIN la reserva propia (libre): con la franja puesta la ventana no se mueve ni se encoge."""
    vis = zona_derecha(libre(c))
    if c.get("iconic") or c.get("zoomed"):
        return ["restaurar"] + ([] if c.get("topmost") else ["fijar"]), con_bordes(vis, bordes or bordes_tipicos(c.get("escala"))), vis
    obj = con_bordes(vis, bordes_de(c))
    acc = ([] if cerca(c.get("marco") or c.get("rect"), vis) else ["mover"]) + ([] if c.get("topmost") else ["fijar"])
    return acc, obj, vis


def mano(foto: dict) -> str | None:
    """Le toca a Leandro (quieta: no la muevo ni la restauro)."""
    if foto.get("freno_cuenta"):
        return "freno de cuenta"
    if (foto.get("inusual") or {}).get("espera"):
        return "«actividad inusual» esperando Seguir"
    if foto.get("necesita_mano"):
        return "la corrida espera tu mano"
    return None


def corrida(foto) -> tuple[bool, str]:
    """(Leandro 20-11 «…SOLO cuando debas generar en google flow con colaflow») ¿hay una CORRIDA VIVA? → (viva, por qué). Con los
    estados que la extensión ya escribe (ver el docstring del módulo); test: verificar/test_ventana_solo_corrida.py."""
    if not isinstance(foto, dict):
        return False, "sin foto de la extensión"
    m = mano(foto)   # freno de cuenta · inusual esperando Seguir · la mano: la corrida sigue (quieta, no la suelto)
    if m:
        return True, m
    run = foto.get("run") or {}
    est = str(run.get("estado") or "")
    if est in ("corriendo", "espera"):
        if run.get("cortado"):
            return False, "Cola Flow no late hace > 90 s (la corrida se cortó)"
        return True, "genera" if est == "corriendo" else "espera (" + (str(run.get("msg") or "")[:60] or "?") + ")"
    if est == "pausa":
        if not run.get("cartel") and str(run.get("msg") or "").startswith(PAUSA_PEDIDA):
            return False, "pausa pedida (Seguir la vuelve a fijar)"
        if str((run.get("cartel") or {}).get("clave") or "") in PAUSAS_ESPERAN_SEGUIR:   # (29-11) no se retoma sola: no genera
            return False, "pausa por " + str((run.get("cartel") or {}).get("corto") or "recarga")[:60] + " (Seguir la vuelve a fijar)"
        return True, "pausa automática (" + str((run.get("cartel") or {}).get("corto") or run.get("msg") or "?")[:60] + ")"
    if est == "frenado":
        return False, "la cola está frenada (Empezar / Seguir la vuelve a fijar)"
    if est == "terminado":
        return False, "la cola terminó"
    return False, "no corrió nada todavía"


def linea(r: dict | None) -> str:
    """El renglón de `puente_flow.py estado`."""
    if not r:
        return "ventana: (todavía no la miré)"
    if r.get("sin_corrida"):
        return "ventana: suelta (sin corrida) · " + str(r.get("motivo") or "?") + " · área de trabajo entera"
    if r.get("apagado"):
        return "ventana: suelta (" + str(r.get("motivo") or "puente apagado") + ")"
    if r.get("fija") is False:
        return "ventana: suelta (ajustes --ventana-fija no) · para fijarla otra vez: puente_flow.py ajustes --ventana-fija si"
    if r.get("quieta"):
        return "ventana: quieta — " + str(r.get("motivo") or "")
    if r.get("motivo") or not r.get("rect"):
        return "ventana: sin fijar — " + str(r.get("motivo") or "?")
    o = r.get("objetivo")   # el rectángulo REAL (medido); si está lejos de donde va, también adónde va
    return (f"ventana: fija + franja (corrida viva) · arriba de todo · derecha, 1/3 + {VENTANA_EXTRA_PX} px · " + _fmt(r["rect"])
            + (f" (objetivo {_fmt(o)})" if o and not cerca(r["rect"], o) else ""))


def ajena(v: dict) -> str | None:
    """(Leandro 20-11 «NUNCA agarrar una ventana ya abierta») por qué NO se toca la ventana de la pestaña de Flow, o None si es la
    PROPIA de Cola Flow con UNA sola pestaña."""
    remedio = (": no la toco · se muda sola a la ventana propia al Empezar/Seguir (salvo clics en curso o una subida) o abrí "
               "una: puente_flow.py abrir")
    if "propia" not in v:
        return "la extensión no dice si la ventana es propia (v < 0.7.2.24: puente_flow.py recargar)" + remedio
    if v.get("propia") is not True:
        return "la pestaña de Flow está en una ventana que no abrió Cola Flow" + remedio
    n = int(v.get("pestanas") or 0)
    if n != 1:
        return f"la ventana de Cola Flow tiene {n} pestañas" + remedio
    return None


class Fijador:
    """Un paso por vez (el hilo `vigilar` lo llama cada CADA_S). `win`: Win32 de verdad o una de mentira (el test), con SÓLO
    ventanas() · info(hwnd) · colocar(hwnd, rect|None) · restaurar(hwnd, rect) · soltar(hwnd) · principal().
    `franja`: Franja (lanza / para el proceso de la reserva) o None (sin franja, como 0.7.2.24)."""

    def __init__(self, win, franja=None) -> None:
        self.win = win
        self.franja = franja
        self.hwnd = None     # la ventana que fijé (se recuerda por windowId: la foto puede tener hasta 10 s)
        self.wid = None
        self.fijada = False
        self.bordes = None   # los bordes invisibles medidos con la ventana normal (para restaurarla directo a su lugar)
        self.ultimo = None
        self.obj = None
        self.corridas = {}   # (29-11) las otras ventanas que corrí fuera de la franja: hwnd → (rect original, rect que le puse)

    def resumen(self) -> dict | None:
        return self.ultimo

    def objetivo(self) -> dict | None:
        """Dónde crear la ventana PROPIA (DIP, para chrome.windows.create; lo lleva /api/pendientes). None = --ventana-fija no."""
        return self.obj

    def paso(self, foto) -> dict:
        r = self._paso(foto)
        r.setdefault("hizo", [])
        if self.franja is not None:
            r["franja"] = self._franja(r, foto)
        r["t"] = round(time.time(), 1)
        self.ultimo = r
        self.obj = self._objetivo(foto)
        return r

    def soltar_todo(self, motivo: str = "el puente se apaga") -> dict:
        """El puente se APAGA (servidor, con el hilo `vigilar` ya frenado: si no, la volvería a fijar): sin él nadie la maneja →
        NOTOPMOST de la que fijé (sin moverla) + para la franja. Idempotente."""
        hizo = []
        if self.hwnd is not None and self.fijada:
            self.win.soltar(self.hwnd)
            hizo.append("soltar")
        self.fijada = False
        r = {"fija": False, "apagado": True, "motivo": motivo, "hwnd": self.hwnd, "hizo": hizo}
        if self.franja is not None:
            try:
                self.franja.parar()
                hizo += self._devolver_otras()
                r["franja"] = {"activa": False, "motivo": f"{motivo}: el área de trabajo vuelve entera"}
            except Exception as e:
                r["franja"] = {"activa": False, "motivo": f"error {e!r}"[:200]}
        self.ultimo = r
        return r

    def _suelta(self, foto: dict) -> list:
        """Sin corrida / `--ventana-fija no`: NOTOPMOST (sin moverla ni activarla) la que fijé y la PROPIA que diga la extensión si
        quedó TOPMOST (de un puente anterior, o uno que murió). La ajena no se busca. Ya suelta → ni una llamada (info no cuenta)."""
        hizo = []
        if self.hwnd is not None and self.fijada:
            self.win.soltar(self.hwnd)
            hizo.append("soltar")
        hecha = self.hwnd if hizo else None
        self.fijada = False
        v = foto.get("ventana_corrida")
        if isinstance(v, dict) and not ajena(v):
            cands = self.win.ventanas()
            hw = self.hwnd if (self.hwnd is not None and v.get("windowId") == self.wid
                               and any(c["hwnd"] == self.hwnd for c in cands)) else elegir(v, cands, self.hwnd)[0]
            if hw is not None:
                self.hwnd, self.wid = hw, v.get("windowId")   # la recuerdo: Empezar / Seguir la fija sin buscarla
                if hw != hecha and (self.win.info(hw) or {}).get("topmost"):
                    self.win.soltar(hw)
                    hizo.append("soltar (quedó arriba de antes)")
        return hizo

    def _franja(self, r: dict, foto) -> dict:
        """La reserva de la derecha sigue a la ventana FIJA: se asegura cuando la ventana quedó fija en su lugar; se para sin corrida,
        con `--ventana-fija no` o si dejó de ser la propia; quieta / sin foto / transitorio → la que haya, sin tocarla."""
        try:
            no_fija = isinstance(foto, dict) and (foto.get("cfg") or {}).get("ventanaFija") is False
            if no_fija or r.get("sin_corrida") or "soltar" in r["hizo"]:
                self.franja.parar()
                r["hizo"] += self._devolver_otras()
                return {"activa": False, "motivo": ("--ventana-fija no: el área de trabajo vuelve entera" if no_fija
                                                    else "sin corrida: el área de trabajo vuelve entera" if r.get("sin_corrida")
                                                    else "la ventana de Flow ya no es la propia (ver «ventana:»): la solté")}
            if r.get("rect") and not r.get("motivo") and r.get("hwnd") is not None:
                d = dict(self.franja.asegurar(r["hwnd"]))
                if d.get("activa") and d.get("rect"):
                    r["hizo"] += self._correr_otras(r, d["rect"])
            else:
                d = dict(self.franja.estado())
            if r.get("trabajo"):
                d["trabajo"] = r["trabajo"]
            return d
        except Exception as e:   # nunca tira abajo el paso de la ventana
            return {"activa": False, "motivo": f"error {e!r}"[:200]}

    def _correr_otras(self, r: dict, franja) -> list:
        """(29-11, Leandro «el resto la otra ventana») Con la franja PUESTA, las ventanas NO maximizadas de otros programas que se
        meten en ella (VS Code a 16–1820, p. ej.) se corren a 0–1180 (correr_fuera) SIN activarlas ni cambiar su orden. Cada una UNA
        vez por corrida: si Leandro la vuelve a llevar a la derecha, queda donde la puso (nada de vaivén). Las maximizadas las
        acomoda Windows y las de Brave, Brave (IMPREVISTOS 20-11); minimizadas, «siempre arriba» y pantalla completa, no se tocan.
        `win` sin otras() (las de mentira viejas, otros sistemas) → nada."""
        if not hasattr(self.win, "otras"):
            return []
        fl, ft, fr, fb = (int(v) for v in franja)
        izq = int((r.get("trabajo") or (0,))[0])
        hizo = []
        for c in self.win.otras():
            h = c["hwnd"]
            if h == r.get("hwnd") or h in self.corridas or c.get("iconic") or c.get("zoomed") or c.get("topmost"):
                continue
            mx, my, mw, mh = (int(v) for v in (c.get("marco") or c["rect"]))
            if mx + mw <= fl + TOL or mx >= fr or my >= fb or my + mh <= ft:   # no se mete en la franja (u otro monitor)
                continue
            vis = correr_fuera((mx, my, mw, mh), izq, fl, c.get("ajustable", True))
            obj = con_bordes(vis, bordes_de(c))
            self.win.mover_otra(h, obj)
            self.corridas[h] = (tuple(c["rect"]), tuple(obj))
            hizo.append(f"corrí la ventana {h} «{str(c.get('titulo') or '')[:40]}» a {_fmt(vis)}")
        return hizo

    def _devolver_otras(self) -> list:
        """Al soltar la franja: cada ventana corrida vuelve a su lugar SI sigue donde la dejé (si Leandro la movió, la maximizó o la
        minimizó, queda como él la dejó). Sin activarlas. Idempotente (la lista se vacía)."""
        hizo = []
        for h, (orig, puesto) in list(self.corridas.items()):
            try:
                i = self.win.info(h)
            except Exception:
                i = None
            if i and not i.get("iconic") and not i.get("zoomed") and cerca(i.get("rect"), puesto):
                self.win.mover_otra(h, orig)
                hizo.append(f"devolví la ventana {h} a {_fmt(orig)}")
        self.corridas.clear()
        return hizo

    def _objetivo(self, foto) -> dict | None:
        if isinstance(foto, dict) and (foto.get("cfg") or {}).get("ventanaFija") is False:
            return None
        try:
            i = self.win.info(self.hwnd) if (self.hwnd is not None and self.fijada) else None
            if i:   # el monitor y los bordes de la que ya está fija
                return objetivo_dip(libre(i), i.get("escala"), self.bordes)
            p = self.win.principal()
            return objetivo_dip(libre(p), p.get("escala")) if p else None
        except Exception:
            return None

    def _paso(self, foto) -> dict:
        if not isinstance(foto, dict):
            return {"fija": None, "motivo": "sin foto de la extensión todavía"}
        if (foto.get("cfg") or {}).get("ventanaFija") is False:
            return {"fija": False, "hizo": self._suelta(foto), "hwnd": self.hwnd}
        viva, por = corrida(foto)
        if not viva:   # (Leandro 20-11) sólo mientras Cola Flow genera
            return {"fija": False, "sin_corrida": True, "motivo": por, "hizo": self._suelta(foto), "hwnd": self.hwnd}
        m = mano(foto)
        if m:
            return {"fija": True, "quieta": True, "hwnd": self.hwnd, "motivo": f"{m}: le toca a Leandro (no la muevo)"}
        v = foto.get("ventana_corrida")
        if not isinstance(v, dict):
            return {"fija": True, "motivo": "la extensión no dice cuál es (sin pestaña de Flow, o v < 0.7.2.23: puente_flow.py recargar)"}
        aj = ajena(v)
        if aj:   # la de Leandro (o una propia con más pestañas): ni se busca; la que estaba fija se suelta
            hizo = []
            if self.hwnd is not None and self.fijada:
                self.win.soltar(self.hwnd)
                hizo.append("soltar")
            self.hwnd, self.wid, self.fijada = None, None, False
            return {"fija": True, "motivo": aj, "hizo": hizo}
        if str(v.get("state") or "") in ("fullscreen", "locked-fullscreen"):
            return {"fija": True, "motivo": "pantalla completa (F11): no la toco"}
        cands = self.win.ventanas()
        hw = self.hwnd if (self.hwnd is not None and v.get("windowId") == self.wid
                           and any(c["hwnd"] == self.hwnd for c in cands)) else None
        hizo = []
        if hw is None:
            hw, mot = elegir(v, cands, self.hwnd)
            if hw is None:
                return {"fija": True, "motivo": mot}
            if self.hwnd is not None and self.hwnd != hw and self.fijada:
                self.win.soltar(self.hwnd)   # la corrida pasó a otra ventana: la vieja deja de tapar
                hizo.append("soltar la anterior")
            self.hwnd, self.wid, self.fijada = hw, v.get("windowId"), False
        c = next(c for c in cands if c["hwnd"] == hw)
        acc, obj, vis = plan(c, self.bordes)
        if "restaurar" in acc:
            self.win.restaurar(hw, obj)
            hizo.append("restaurar")
            c = self.win.info(hw) or c
            acc, obj, vis = plan(c, self.bordes)
            # recién restaurada, el marco de DWM puede ser el viejo: en ESTE paso sólo el «siempre arriba»; medir y mover, el próximo
            acc = [a for a in acc if a == "fijar"]
        elif not (c.get("iconic") or c.get("zoomed")):
            self.bordes = bordes_de(c)
        if "mover" in acc or "fijar" in acc:
            self.win.colocar(hw, obj if "mover" in acc else None)
            hizo += [a for a in acc if a in ("mover", "fijar")]
        self.fijada = True
        ci = self.win.info(hw) or c   # `estado` dice el rectángulo REAL (medido después de tocarla), no el que debería tener
        if ci.get("iconic"):
            return {"fija": True, "hwnd": hw, "hizo": hizo, "motivo": "minimizada: la vuelvo a poner en el próximo paso"}
        return {"fija": True, "hwnd": hw, "rect": list(ci.get("marco") or ci.get("rect")), "objetivo": list(vis), "hizo": hizo, "motivo": None,
                "trabajo": list(ci["trabajo"]) if ci.get("trabajo") else None}   # el área REAL que dice Windows (con la franja: 0–1180)


def vigilar(fij: Fijador, leer_foto, log=None, cada: float = CADA_S, parar=None) -> None:
    """El hilo del puente: un paso cada `cada` s. Al registro sólo lo que HIZO o un cambio de motivo (nunca cada vuelta)."""
    antes, err = None, None
    while not (parar is not None and parar.is_set()):
        try:
            r = fij.paso(leer_foto())
            fr = r.get("franja") or {}
            clave = (r.get("fija"), r.get("quieta"), r.get("motivo"), tuple(r.get("rect") or ()),
                     fr.get("activa"), tuple(fr.get("rect") or ()), fr.get("motivo"))
            if log and (r.get("hizo") or clave != antes):
                log(linea(r) + (f" · hice: {', '.join(r['hizo'])} (hwnd {r.get('hwnd')})" if r.get("hizo") else "")
                    + (" · " + linea_franja(fr) if fr else ""))
            antes, err = clave, None
        except Exception as e:   # nunca tira abajo el puente; el mismo error, una sola vez
            if log and repr(e) != err:
                log(f"ventana: error {e!r}"[:300])
            err = repr(e)
        if parar is not None:
            parar.wait(cada)   # al apagar el puente se frena YA (y no la vuelve a fijar después de soltar_todo)
        else:
            time.sleep(cada)


# ===================================================================== la franja reservada (AppBar)
class Reserva:
    """Lo que hace el PROCESO de la franja (un paso por mensaje de Windows). `api`: ApiFranja de verdad o un Windows de mentira (el
    test), con SÓLO existe(hwnd) · areas(hwnd) → (trabajo, monitor) · appbar(msg, rect) → rect · titular(texto) (+ soltar_ventana
    (hwnd), sólo con `puente_vivo`). `puente_vivo()`: False = el puente murió (vigia_proceso) → suelta todo y termina. `puente`:
    su pid, va en el título (Franja.ajena: otro puente vivo, p. ej. el de una prueba, no la toca)."""

    def __init__(self, api, guarda, log=None, puente_vivo=None, puente=None) -> None:
        self.api, self.guarda, self.log = api, int(guarda), log
        self.puente_vivo, self.puente = puente_vivo, puente
        self.rect = None       # la franja puesta (izq, arr, der, aba)
        self.monitor = None    # el monitor de la ventana cuando se ubicó (si cambia, se reubica)
        self.registrada = False
        self._dentro = self._otra = False

    def _l(self, msg: str) -> None:
        if self.log:
            self.log(msg)

    def empezar(self) -> bool:
        if not self.api.appbar(ABM_NEW):
            self._l("franja: Windows no aceptó la AppBar (ABM_NEW): sin reserva")
            return False
        self.registrada = True
        self.ubicar()
        return True

    def ubicar(self) -> bool:
        """ABN_POSCHANGED · cambio de pantalla / DPI / monitor. Idempotente: nuestro propio SETPOS dispara 2 ABN_POSCHANGED (vivo
        20-11) y no hacen nada. True = movió la franja."""
        if not self.registrada:
            return False
        if self._dentro:   # Windows puede mandar el aviso DURANTE nuestro SETPOS: se repite una vez al terminar
            self._otra = True
            return False
        self._dentro, movio = True, False
        try:
            for _ in range(3):
                self._otra = False
                movio = self._ubicar() or movio
                if not self._otra:
                    break
        finally:
            self._dentro = False
        return movio

    def _ubicar(self) -> bool:
        trabajo, monitor = self.api.areas(self.guarda)
        self.monitor = tuple(monitor)
        # el borde derecho libre: QUERYPOS del monitor entero (Windows le saca la barra y las OTRAS AppBar, nunca la propia: vivo
        # 20-11 con la franja puesta → 1920); izq / arr / aba del área de trabajo (la franja de la derecha no los cambia)
        q = self.api.appbar(ABM_QUERYPOS, tuple(monitor))
        quiero = franja_de((trabajo[0], trabajo[1], q[2], trabajo[3]))
        if self.rect is not None and cerca(quiero, self.rect):
            return False
        ancho = quiero[2] - quiero[0]
        q = self.api.appbar(ABM_QUERYPOS, quiero)
        pos = (q[2] - ancho, q[1], q[2], q[3])
        self.api.titular(titulo_franja(self.guarda, pos, self.puente))   # ANTES del SETPOS: el puente nunca ve el área achicada
        fin = tuple(self.api.appbar(ABM_SETPOS, pos))                     # sin su franja
        if fin != pos:
            self.api.titular(titulo_franja(self.guarda, fin, self.puente))
        antes, self.rect = self.rect, fin
        t2, _ = self.api.areas(self.guarda)
        self._l(f"franja: {'reservada' if antes is None else 'reubicada'} {fin[0]}–{fin[2]} (alto {fin[1]}–{fin[3]}) · área de "
                f"trabajo {t2[0]},{t2[1]}–{t2[2]},{t2[3]} · guarda la ventana {self.guarda}")
        return True

    def tic(self) -> bool:
        """Cada TIC_FRANJA_MS. False = terminar (la ventana de Flow se cerró, o el puente murió: ya soltó la reserva)."""
        if not self.api.existe(self.guarda):
            self.soltar("la ventana de Flow se cerró")
            return False
        if self.puente_vivo is not None and not self.puente_vivo():   # (20-11) sin puente nadie maneja la ventana: suelta las dos
            self.soltar("el puente se apagó")
            self.api.soltar_ventana(self.guarda)   # NOTOPMOST, sin moverla ni activarla
            self._l(f"ventana: suelta (el puente se apagó) · hwnd {self.guarda}")
            return False
        _, monitor = self.api.areas(self.guarda)
        if self.monitor is not None and tuple(monitor) != self.monitor:
            self.ubicar()
        return True

    def soltar(self, motivo: str = "") -> bool:
        """ABM_REMOVE (una sola vez): Windows devuelve el área entera."""
        if not self.registrada:
            return False
        self.api.appbar(ABM_REMOVE)
        self.registrada, self.rect = False, None
        self.api.titular(titulo_franja(self.guarda, None, self.puente))
        self._l("franja: soltada" + (f" ({motivo})" if motivo else "") + " · el área de trabajo vuelve entera")
        return True


class Franja:
    """Del lado del PUENTE: lanza / para el proceso de la reserva y dice cómo está (no la mantiene él: vive atada a la ventana y
    vigila al puente por su pid).
    `win`: Win32 (franja() · cerrar_franja(hwnd)); `lanzar(hwnd)`: arranca `ventana_flow.py franja --guarda hwnd` en el fondo.
    `vivo(pid)`: ¿sigue vivo ese proceso? (proceso_vivo; el test lo finge)."""

    def __init__(self, win, lanzar, vivo=None) -> None:
        self.win, self.lanzar = win, lanzar
        self.vivo = vivo or proceso_vivo
        self.t = 0.0          # cuándo la lancé por última vez
        self.fallas = 0       # lanzadas seguidas sin que aparezca puesta

    def ajena(self, f) -> bool:
        """(20-11) La franja la lanzó OTRO puente que sigue vivo (el de una prueba al lado del de verdad, que sin corrida la pararía
        cada 1,5 s): no se toca. Sin pid (lanzada antes del 20-11), la de este puente o la de un puente muerto → es para parar."""
        p = (f or {}).get("puente")
        return bool(p) and int(p) != os.getpid() and bool(self.vivo(int(p)))

    def _de(self, f) -> dict:
        if f and f.get("rect"):
            self.fallas = 0
            return {"activa": True, "rect": list(f["rect"]), "guarda": f.get("guarda")}
        return {"activa": False, "motivo": "arrancando la reserva" if f else "no hay (se pone con la ventana fija en su lugar)"}

    def estado(self) -> dict:
        return self._de(self.win.franja())

    def asegurar(self, hwnd) -> dict:
        f = self.win.franja()
        if f and self.ajena(f):
            return {"activa": False, "motivo": f"la reserva es de otro puente vivo (pid {f['puente']}): no la toco"}
        if f and f.get("guarda") == int(hwnd):
            return self._de(f)
        if f:   # guarda OTRA ventana (la corrida se mudó): la suelto; la nueva toma el candado cuando la vieja termina
            self.win.cerrar_franja(f["hwnd"])
        espera = min(300.0, RELANZAR_S * (2 ** self.fallas))
        if time.time() - self.t < espera:
            return {"activa": False, "motivo": "arrancando la reserva"}
        if self.t:
            self.fallas += 1
        self.t = time.time()
        self.lanzar(int(hwnd))
        return {"activa": False, "motivo": "arrancando la reserva"}

    def parar(self) -> bool:
        """Cierra la franja (WM_CLOSE → ABM_REMOVE). La de otro puente vivo no (ajena). True = cerró una."""
        f = self.win.franja()
        self.t, self.fallas = 0.0, 0
        if not f or self.ajena(f):
            return False
        self.win.cerrar_franja(f["hwnd"])
        return True


def tomar_candado(nombre: str = FRANJA_CANDADO, espera_s: float = 3.0):
    """Mutex con nombre: un solo proceso de franja a la vez. Si hay otro, espera hasta `espera_s` a que suelte (el relevo cuando la
    corrida se muda de ventana) y si no, None. Windows lo suelta solo si el proceso muere."""
    import ctypes
    from ctypes import wintypes as wt
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateMutexW.argtypes, k.CreateMutexW.restype = [ctypes.c_void_p, wt.BOOL, wt.LPCWSTR], wt.HANDLE
    k.WaitForSingleObject.argtypes, k.WaitForSingleObject.restype = [wt.HANDLE, wt.DWORD], wt.DWORD
    k.CloseHandle.argtypes = [wt.HANDLE]
    h = k.CreateMutexW(None, True, nombre)
    if not h:
        return None
    if ctypes.get_last_error() == 183:   # ERROR_ALREADY_EXISTS: no es mío todavía
        if k.WaitForSingleObject(h, int(max(0.0, espera_s) * 1000)) not in (0, 0x80):   # WAIT_OBJECT_0 / WAIT_ABANDONED
            k.CloseHandle(h)
            return None
    return h


def vigia_proceso(pid):
    """() → True mientras viva el proceso `pid` (el puente que lanzó la franja). Por su HANDLE, abierto acá una vez: un pid reusado
    no engaña (el handle es del muerto, ya señalado). Sin handle (ya murió / no existe) → siempre False."""
    import ctypes
    from ctypes import wintypes as wt
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.OpenProcess.argtypes, k.OpenProcess.restype = [wt.DWORD, wt.BOOL, wt.DWORD], wt.HANDLE
    k.WaitForSingleObject.argtypes, k.WaitForSingleObject.restype = [wt.HANDLE, wt.DWORD], wt.DWORD
    h = k.OpenProcess(0x00100000, False, int(pid))   # SYNCHRONIZE: sólo para esperarlo
    if not h:
        return lambda: False
    return lambda: k.WaitForSingleObject(h, 0) == 0x102   # WAIT_TIMEOUT = sigue vivo (0 = terminó)


def proceso_vivo(pid) -> bool:
    """Una mirada (abre, pregunta, cierra; no deja handles): True si el proceso `pid` sigue vivo. Para Franja.ajena."""
    import ctypes
    from ctypes import wintypes as wt
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.OpenProcess.argtypes, k.OpenProcess.restype = [wt.DWORD, wt.BOOL, wt.DWORD], wt.HANDLE
    k.WaitForSingleObject.argtypes, k.WaitForSingleObject.restype = [wt.HANDLE, wt.DWORD], wt.DWORD
    k.CloseHandle.argtypes = [wt.HANDLE]
    h = k.OpenProcess(0x00100000, False, int(pid))
    if not h:
        return False
    try:
        return k.WaitForSingleObject(h, 0) == 0x102
    finally:
        k.CloseHandle(h)


def soltar_candado(h) -> None:
    import ctypes
    from ctypes import wintypes as wt
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.ReleaseMutex.argtypes = k.CloseHandle.argtypes = [wt.HANDLE]
    k.ReleaseMutex(h)
    k.CloseHandle(h)


# ===================================================================== user32 (sólo Windows; ctypes, sin PowerShell)
class Win32:
    """Las ventanas de nivel superior de brave.exe (visibles, sin dueño, con título). Todo en px de verdad: el hilo se pone
    DPI-aware por monitor (pythonw no lo es y Windows le daría coordenadas virtualizadas)."""

    def __init__(self, exe: str = "brave.exe") -> None:
        import ctypes
        from ctypes import wintypes as wt
        self.c, self.wt, self.exe = ctypes, wt, exe.lower()
        self.u = ctypes.WinDLL("user32", use_last_error=True)
        self.k = ctypes.WinDLL("kernel32", use_last_error=True)
        self.d = ctypes.WinDLL("dwmapi")

        class RECT(ctypes.Structure):
            _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]

        class POINT(ctypes.Structure):
            _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

        class WINDOWPLACEMENT(ctypes.Structure):
            _fields_ = [("length", wt.UINT), ("flags", wt.UINT), ("showCmd", wt.UINT), ("ptMinPosition", POINT),
                        ("ptMaxPosition", POINT), ("rcNormalPosition", RECT)]

        class MONITORINFO(ctypes.Structure):
            _fields_ = [("cbSize", wt.DWORD), ("rcMonitor", RECT), ("rcWork", RECT), ("dwFlags", wt.DWORD)]

        self.RECT, self.WP, self.MI, self.PT = RECT, WINDOWPLACEMENT, MONITORINFO, POINT
        u, k = self.u, self.k
        H = wt.HWND
        self.ENUM = ctypes.WINFUNCTYPE(wt.BOOL, H, wt.LPARAM)
        u.EnumWindows.argtypes = [self.ENUM, wt.LPARAM]
        for f in ("IsWindowVisible", "IsIconic", "IsZoomed", "IsWindow"):
            getattr(u, f).argtypes = [H]
        u.GetWindow.argtypes, u.GetWindow.restype = [H, wt.UINT], H
        u.GetWindowThreadProcessId.argtypes = [H, ctypes.POINTER(wt.DWORD)]
        u.GetWindowRect.argtypes = [H, ctypes.POINTER(RECT)]
        u.GetWindowTextLengthW.argtypes = [H]
        u.GetWindowTextW.argtypes = [H, wt.LPWSTR, ctypes.c_int]
        u.GetClassNameW.argtypes = [H, wt.LPWSTR, ctypes.c_int]
        u.GetWindowLongW.argtypes = [H, ctypes.c_int]
        u.GetWindowPlacement.argtypes = [H, ctypes.POINTER(WINDOWPLACEMENT)]
        u.SetWindowPlacement.argtypes = [H, ctypes.POINTER(WINDOWPLACEMENT)]
        u.SetWindowPos.argtypes = [H, H, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wt.UINT]
        u.MonitorFromWindow.argtypes, u.MonitorFromWindow.restype = [H, wt.DWORD], wt.HANDLE
        u.MonitorFromPoint.argtypes, u.MonitorFromPoint.restype = [POINT, wt.DWORD], wt.HANDLE
        u.GetMonitorInfoW.argtypes = [wt.HANDLE, ctypes.POINTER(MONITORINFO)]
        u.GetDpiForWindow.argtypes, u.GetDpiForWindow.restype = [H], wt.UINT
        u.SetThreadDpiAwarenessContext.argtypes, u.SetThreadDpiAwarenessContext.restype = [ctypes.c_void_p], ctypes.c_void_p
        u.FindWindowW.argtypes, u.FindWindowW.restype = [wt.LPCWSTR, wt.LPCWSTR], H
        u.PostMessageW.argtypes = [H, wt.UINT, wt.WPARAM, wt.LPARAM]
        self.d.DwmGetWindowAttribute.argtypes = [H, wt.DWORD, ctypes.c_void_p, wt.DWORD]
        k.OpenProcess.argtypes, k.OpenProcess.restype = [wt.DWORD, wt.BOOL, wt.DWORD], wt.HANDLE
        k.QueryFullProcessImageNameW.argtypes = [wt.HANDLE, wt.DWORD, wt.LPWSTR, ctypes.POINTER(wt.DWORD)]
        k.CloseHandle.argtypes = [wt.HANDLE]

    def _px(self) -> None:   # DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2, en ESTE hilo (no toca el resto del puente)
        try:
            self.u.SetThreadDpiAwarenessContext(self.c.c_void_p(-4))
        except Exception:
            pass

    def _exe(self, hwnd) -> str:
        pid = self.wt.DWORD()
        self.u.GetWindowThreadProcessId(hwnd, self.c.byref(pid))
        h = self.k.OpenProcess(0x1000, False, pid.value)   # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return ""
        try:
            b = self.c.create_unicode_buffer(520)
            n = self.wt.DWORD(520)
            return b.value.rsplit("\\", 1)[-1].lower() if self.k.QueryFullProcessImageNameW(h, 0, b, self.c.byref(n)) else ""
        finally:
            self.k.CloseHandle(h)

    @staticmethod
    def _r(r) -> tuple:
        return (r.l, r.t, r.r - r.l, r.b - r.t)

    def _monitor(self, hwnd):
        mi = self.MI()
        mi.cbSize = self.c.sizeof(self.MI)
        self.u.GetMonitorInfoW(self.u.MonitorFromWindow(hwnd, 2), self.c.byref(mi))   # MONITOR_DEFAULTTONEAREST
        return mi

    def ventanas(self) -> list:
        self._px()
        hs = []

        def cb(h, _l):
            if h and self.u.IsWindowVisible(h) and not self.u.GetWindow(h, 4):   # GW_OWNER: sin popups con dueño
                hs.append(h)
            return True

        self.u.EnumWindows(self.ENUM(cb), 0)
        out = []
        for h in hs:
            if self.u.GetWindowTextLengthW(h) <= 0 or self._exe(h) != self.exe:
                continue
            cl = self.c.create_unicode_buffer(64)
            self.u.GetClassNameW(h, cl, 64)
            if cl.value != "Chrome_WidgetWin_1":
                continue
            i = self.info(h)
            if i:
                out.append(i)
        return out

    def info(self, hwnd) -> dict | None:
        self._px()
        if not self.u.IsWindow(hwnd):
            return None
        r = self.RECT()
        self.u.GetWindowRect(hwnd, self.c.byref(r))
        m = self.RECT()
        marco = self._r(m) if self.d.DwmGetWindowAttribute(hwnd, 9, self.c.byref(m), self.c.sizeof(m)) == 0 else self._r(r)
        wp = self.WP()
        wp.length = self.c.sizeof(self.WP)
        self.u.GetWindowPlacement(hwnd, self.c.byref(wp))
        f1 = self._franja_rect()   # la franja ANTES y DESPUÉS del área: la que haya en alguna de las dos (ver _franja_rect)
        mi = self._monitor(hwnd)
        f2 = self._franja_rect()
        dx, dy = mi.rcWork.l - mi.rcMonitor.l, mi.rcWork.t - mi.rcMonitor.t   # rcNormalPosition está en coordenadas del ÁREA DE TRABAJO
        nx, ny, nw, nh = self._r(wp.rcNormalPosition)
        n = self.u.GetWindowTextLengthW(hwnd)
        b = self.c.create_unicode_buffer(n + 1)
        self.u.GetWindowTextW(hwnd, b, n + 1)
        return {"hwnd": int(hwnd), "rect": self._r(r), "marco": marco, "normal": (nx + dx, ny + dy, nw, nh),
                "iconic": bool(self.u.IsIconic(hwnd)), "zoomed": bool(self.u.IsZoomed(hwnd)),
                "topmost": bool(self.u.GetWindowLongW(hwnd, -20) & 0x8), "titulo": b.value,   # GWL_EXSTYLE & WS_EX_TOPMOST
                "escala": (self.u.GetDpiForWindow(hwnd) or 96) / 96.0,
                "trabajo": (mi.rcWork.l, mi.rcWork.t, mi.rcWork.r, mi.rcWork.b), "franja": f2 or f1}

    def franja(self) -> dict | None:
        """La ventana OCULTA del proceso de la franja (FindWindowW por su clase; encuentra ocultas) y lo que dice su título:
        {"hwnd", "guarda", "rect"}, o None si no hay proceso. Buffer fijo: nada de WM_GETTEXTLENGTH a otro proceso."""
        h = self.u.FindWindowW(FRANJA_CLASE, None)
        if not h:
            return None
        b = self.c.create_unicode_buffer(160)
        self.u.GetWindowTextW(h, b, 160)
        return {"hwnd": int(h), **(leer_franja(b.value) or {"guarda": None, "rect": None})}

    def _franja_rect(self):
        """La franja puesta (izq, arr, der, aba) o None. El proceso escribe el título ANTES del SETPOS y lo limpia DESPUÉS del
        REMOVE: leída antes y después del área, la que no es None es la que achicó (o achicaba) esa área."""
        try:
            f = self.franja()
        except Exception:
            return None
        return tuple(f["rect"]) if f and f.get("rect") else None

    def cerrar_franja(self, hwnd) -> None:
        """WM_CLOSE a la ventana oculta: el proceso hace ABM_REMOVE y termina. Sólo si ese hwnd sigue siendo una franja."""
        cl = self.c.create_unicode_buffer(64)
        if self.u.GetClassNameW(hwnd, cl, 64) and cl.value == FRANJA_CLASE:
            self.u.PostMessageW(hwnd, 0x0010, 0, 0)   # WM_CLOSE

    def principal(self) -> dict | None:
        """El área de trabajo (px) y la escala del monitor PRINCIPAL: adonde nace la ventana propia si todavía no hay una fija."""
        self._px()
        mi = self.MI()
        mi.cbSize = self.c.sizeof(self.MI)
        h = self.u.MonitorFromPoint(self.PT(0, 0), 1)   # MONITOR_DEFAULTTOPRIMARY
        f1 = self._franja_rect()
        if not h or not self.u.GetMonitorInfoW(h, self.c.byref(mi)):
            return None
        f2 = self._franja_rect()
        escala = 1.0
        try:   # shcore.GetDpiForMonitor(MDT_EFFECTIVE_DPI); sin shcore (Windows viejo) → 100 %
            dx, dy = self.wt.UINT(), self.wt.UINT()
            if self.c.WinDLL("shcore").GetDpiForMonitor(self.wt.HANDLE(h), 0, self.c.byref(dx), self.c.byref(dy)) == 0 and dx.value:
                escala = dx.value / 96.0
        except Exception:
            pass
        return {"trabajo": (mi.rcWork.l, mi.rcWork.t, mi.rcWork.r, mi.rcWork.b), "escala": escala, "franja": f2 or f1}

    def colocar(self, hwnd, rect) -> None:
        """HWND_TOPMOST + (si hay rect) lugar y tamaño, en una llamada, SIN activar."""
        self._px()
        if rect:
            x, y, w, h = (int(v) for v in rect)
            self.u.SetWindowPos(hwnd, HWND_TOPMOST, x, y, w, h, SWP_COLOCAR)
        else:
            self.u.SetWindowPos(hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_FIJAR)

    def restaurar(self, hwnd, rect) -> None:
        """Minimizada o maximizada → normal en `rect`, SIN activar (SetWindowPlacement + SW_SHOWNOACTIVATE)."""
        self._px()
        wp = self.WP()
        wp.length = self.c.sizeof(self.WP)
        self.u.GetWindowPlacement(hwnd, self.c.byref(wp))
        mi = self._monitor(hwnd)
        dx, dy = mi.rcWork.l - mi.rcMonitor.l, mi.rcWork.t - mi.rcMonitor.t
        x, y, w, h = (int(v) for v in rect)
        wp.rcNormalPosition.l, wp.rcNormalPosition.t = x - dx, y - dy
        wp.rcNormalPosition.r, wp.rcNormalPosition.b = x - dx + w, y - dy + h
        wp.flags &= ~WPF_RESTORETOMAXIMIZED
        wp.showCmd = SW_SIN_ACTIVAR
        self.u.SetWindowPlacement(hwnd, self.c.byref(wp))

    def soltar(self, hwnd) -> None:
        """HWND_NOTOPMOST: deja de estar «siempre arriba» (no la mueve ni la activa)."""
        self._px()
        self.u.SetWindowPos(hwnd, HWND_NOTOPMOST, 0, 0, 0, 0, SWP_FIJAR)

    def otras(self) -> list:
        """(29-11) Las ventanas de los DEMÁS programas que se pueden correr fuera de la franja: de nivel superior, visibles, sin dueño,
        con título y barra de título, no minimizadas ni maximizadas, ni «siempre arriba», ni herramienta, ni ocultas por DWM (las de
        UWP que no se ven), ni el escritorio / la barra, ni pantalla completa. Las de Brave no (Brave acomoda las suyas al área nueva;
        la de Leandro no se toca)."""
        self._px()
        hs = []

        def cb(h, _l):
            if h and self.u.IsWindowVisible(h) and not self.u.GetWindow(h, 4):
                hs.append(h)
            return True

        self.u.EnumWindows(self.ENUM(cb), 0)
        out = []
        for h in hs:
            if self.u.GetWindowTextLengthW(h) <= 0 or self.u.IsIconic(h) or self.u.IsZoomed(h):
                continue
            ex, st = self.u.GetWindowLongW(h, -20), self.u.GetWindowLongW(h, -16)
            if ex & (0x80 | 0x8) or (st & 0x00C00000) != 0x00C00000:   # WS_EX_TOOLWINDOW | WS_EX_TOPMOST · sin WS_CAPTION
                continue
            cl = self.c.create_unicode_buffer(64)
            self.u.GetClassNameW(h, cl, 64)
            if cl.value in ("Progman", "WorkerW", "Shell_TrayWnd", "Shell_SecondaryTrayWnd", FRANJA_CLASE):
                continue
            oculta = self.wt.DWORD()
            if self.d.DwmGetWindowAttribute(h, 14, self.c.byref(oculta), 4) == 0 and oculta.value:   # DWMWA_CLOAKED
                continue
            if self._exe(h) == self.exe:
                continue
            i = self.info(h)
            if not i:
                continue
            mon = self._monitor(h).rcMonitor
            mx, my, mw, mh = i["marco"]
            if mx <= mon.l and my <= mon.t and mx + mw >= mon.r and my + mh >= mon.b:   # pantalla completa
                continue
            i["ajustable"] = bool(st & 0x00040000)   # WS_THICKFRAME: se le puede cambiar el ancho
            out.append(i)
        return out

    def mover_otra(self, hwnd, rect) -> None:
        """Lugar y tamaño de una ventana ajena SIN activarla ni cambiarle el orden (SWP_NOACTIVATE | SWP_NOZORDER |
        SWP_NOOWNERZORDER). Una de un programa elevado no se deja (UIPI): queda donde estaba y no se reintenta."""
        self._px()
        x, y, w, h = (int(v) for v in rect)
        self.u.SetWindowPos(hwnd, None, x, y, w, h, SWP_NOACTIVATE | 0x4 | 0x200)


# ===================================================================== el PROCESO de la franja (ventana oculta + AppBar + bucle)
def _log(msg: str) -> None:
    """A la salida (a mano, en la terminal); mismo formato que escribir_log. pythonw sin salida → nada."""
    try:
        print(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}", flush=True)
    except Exception:
        pass


def log_a(ruta):
    """El registro del proceso (`franja --log puente.log`): abre, agrega UNA línea y cierra, como escribir_log del puente. Nunca
    por la salida heredada: su posición en el archivo queda vieja y pisa lo que el puente agregó mientras tanto (vivo 20-11 15:41)."""
    def log(msg: str) -> None:
        try:
            with open(ruta, "a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}\n")
        except OSError:
            pass
    return log


class ApiFranja:
    """El Windows de verdad del proceso: su ventana OCULTA (WS_POPUP sin WS_VISIBLE, toolwindow, noactivate: nunca se muestra ni
    toma el foco; sólo recibe los avisos de la AppBar), la AppBar (SHAppBarMessage) y el bucle de mensajes. Lo que la Reserva usa:
    existe · areas · appbar · titular. Px de verdad: el proceso es DPI-aware por monitor (v2)."""

    def __init__(self, log=None) -> None:
        import ctypes
        from ctypes import wintypes as wt
        self.c, self.wt, self.log = ctypes, wt, log or _log
        u = self.u = ctypes.WinDLL("user32", use_last_error=True)
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        self.sh = ctypes.WinDLL("shell32")
        try:
            u.SetProcessDpiAwarenessContext.argtypes = [ctypes.c_void_p]
            u.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))   # PER_MONITOR_AWARE_V2
        except Exception:
            pass

        class RECT(ctypes.Structure):
            _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]

        class APPBARDATA(ctypes.Structure):   # 48 bytes en 64 bits
            _fields_ = [("cbSize", wt.DWORD), ("hWnd", wt.HWND), ("uCallbackMessage", wt.UINT), ("uEdge", wt.UINT),
                        ("rc", RECT), ("lParam", wt.LPARAM)]

        class MONITORINFO(ctypes.Structure):
            _fields_ = [("cbSize", wt.DWORD), ("rcMonitor", RECT), ("rcWork", RECT), ("dwFlags", wt.DWORD)]

        LRESULT = ctypes.c_ssize_t
        WNDPROC = ctypes.WINFUNCTYPE(LRESULT, wt.HWND, wt.UINT, wt.WPARAM, wt.LPARAM)

        class WNDCLASSW(ctypes.Structure):
            _fields_ = [("style", wt.UINT), ("lpfnWndProc", WNDPROC), ("cbClsExtra", ctypes.c_int), ("cbWndExtra", ctypes.c_int),
                        ("hInstance", wt.HINSTANCE), ("hIcon", wt.HICON), ("hCursor", wt.HANDLE), ("hbrBackground", wt.HBRUSH),
                        ("lpszMenuName", wt.LPCWSTR), ("lpszClassName", wt.LPCWSTR)]

        self.RECT, self.ABD, self.MI = RECT, APPBARDATA, MONITORINFO
        H = wt.HWND
        u.DefWindowProcW.argtypes, u.DefWindowProcW.restype = [H, wt.UINT, wt.WPARAM, wt.LPARAM], LRESULT
        u.CreateWindowExW.argtypes = [wt.DWORD, wt.LPCWSTR, wt.LPCWSTR, wt.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                      ctypes.c_int, H, wt.HMENU, wt.HINSTANCE, wt.LPVOID]
        u.CreateWindowExW.restype = H
        u.RegisterClassW.argtypes, u.RegisterClassW.restype = [ctypes.POINTER(WNDCLASSW)], wt.ATOM
        u.DestroyWindow.argtypes = u.IsWindow.argtypes = [H]
        u.SetWindowTextW.argtypes = [H, wt.LPCWSTR]
        u.MonitorFromWindow.argtypes, u.MonitorFromWindow.restype = [H, wt.DWORD], wt.HANDLE
        u.GetMonitorInfoW.argtypes = [wt.HANDLE, ctypes.POINTER(MONITORINFO)]
        u.SetTimer.argtypes, u.SetTimer.restype = [H, ctypes.c_size_t, wt.UINT, ctypes.c_void_p], ctypes.c_size_t
        u.GetMessageW.argtypes, u.GetMessageW.restype = [ctypes.POINTER(wt.MSG), H, wt.UINT, wt.UINT], wt.BOOL
        u.TranslateMessage.argtypes = u.DispatchMessageW.argtypes = [ctypes.POINTER(wt.MSG)]
        u.PostQuitMessage.argtypes = [ctypes.c_int]
        u.SetWindowPos.argtypes = [H, H, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wt.UINT]
        self.sh.SHAppBarMessage.argtypes, self.sh.SHAppBarMessage.restype = [wt.DWORD, ctypes.POINTER(APPBARDATA)], ctypes.c_size_t
        k.GetModuleHandleW.argtypes, k.GetModuleHandleW.restype = [wt.LPCWSTR], wt.HMODULE

        self.reserva = None
        self._err = None
        self._proc = WNDPROC(self._wndproc)   # la referencia queda viva mientras viva la ventana
        wc = WNDCLASSW()
        wc.lpfnWndProc = self._proc
        wc.hInstance = k.GetModuleHandleW(None)
        wc.lpszClassName = FRANJA_CLASE
        u.RegisterClassW(ctypes.byref(wc))
        self.hwnd = u.CreateWindowExW(FRANJA_ESTILO_EX, FRANJA_CLASE, FRANJA_CLASE, FRANJA_ESTILO, 0, 0, 0, 0, None, None,
                                      wc.hInstance, None)
        if not self.hwnd:
            raise OSError(f"CreateWindowExW falló ({ctypes.get_last_error()})")

    def _wndproc(self, h, m, w, l):
        try:
            r = self.reserva
            if m == WM_FRANJA:   # avisos de la AppBar: sólo ABN_POSCHANGED importa (barra movida, otra AppBar, pantalla)
                if r is not None and int(w or 0) == ABN_POSCHANGED:
                    r.ubicar()
                return 0
            if m == 0x0113:      # WM_TIMER: ¿sigue viva la ventana de Flow? ¿cambió de monitor?
                if r is not None and not r.tic():
                    self.u.DestroyWindow(h)
                return 0
            if m in (0x007E, 0x02E0):   # WM_DISPLAYCHANGE · WM_DPICHANGED (también lo ve el tic)
                if r is not None:
                    r.ubicar()
            elif m == 0x0010:    # WM_CLOSE: a pedido (puente: --ventana-fija no / la corrida se mudó; `franja --soltar`)
                if r is not None:
                    r.soltar("me lo pidieron")
                self.u.DestroyWindow(h)
                return 0
            elif m == 0x0016:    # WM_ENDSESSION: Windows se apaga / cierra sesión
                if w and r is not None:
                    r.soltar("Windows cierra la sesión")
                return 0
            elif m == 0x0002:    # WM_DESTROY
                if r is not None:
                    r.soltar()
                self.u.PostQuitMessage(0)
                return 0
        except Exception as e:   # un error nunca tira abajo el bucle; el mismo, una sola vez
            if repr(e) != self._err:
                self.log(f"franja: error {e!r}"[:300])
            self._err = repr(e)
        return self.u.DefWindowProcW(h, m, w, l)

    # --- lo que usa la Reserva ---
    def existe(self, hwnd) -> bool:
        return bool(self.u.IsWindow(hwnd))

    def areas(self, hwnd):
        mi = self.MI()
        mi.cbSize = self.c.sizeof(self.MI)
        self.u.GetMonitorInfoW(self.u.MonitorFromWindow(hwnd, 2), self.c.byref(mi))   # MONITOR_DEFAULTTONEAREST
        return (mi.rcWork.l, mi.rcWork.t, mi.rcWork.r, mi.rcWork.b), (mi.rcMonitor.l, mi.rcMonitor.t, mi.rcMonitor.r, mi.rcMonitor.b)

    def appbar(self, msg, rect=None):
        a = self.ABD()
        a.cbSize = self.c.sizeof(self.ABD)
        a.hWnd, a.uCallbackMessage, a.uEdge = self.hwnd, WM_FRANJA, ABE_RIGHT
        if rect:
            a.rc.l, a.rc.t, a.rc.r, a.rc.b = (int(v) for v in rect)
        res = self.sh.SHAppBarMessage(msg, self.c.byref(a))
        if msg in (ABM_QUERYPOS, ABM_SETPOS):
            return (a.rc.l, a.rc.t, a.rc.r, a.rc.b)
        return bool(res)

    def titular(self, texto: str) -> None:
        self.u.SetWindowTextW(self.hwnd, texto)

    def soltar_ventana(self, hwnd) -> None:
        """El puente murió: la ventana de Flow deja de estar arriba de todo (como Win32.soltar: sin moverla ni activarla)."""
        if self.u.IsWindow(hwnd):
            self.u.SetWindowPos(hwnd, HWND_NOTOPMOST, 0, 0, 0, 0, SWP_FIJAR)

    # --- el bucle ---
    def bucle(self) -> None:
        self.u.SetTimer(self.hwnd, 1, TIC_FRANJA_MS, None)
        m = self.wt.MSG()
        while self.u.GetMessageW(self.c.byref(m), None, 0, 0) > 0:
            self.u.TranslateMessage(self.c.byref(m))
            self.u.DispatchMessageW(self.c.byref(m))

    def cerrar(self) -> None:
        if self.hwnd and self.u.IsWindow(self.hwnd):
            self.u.DestroyWindow(self.hwnd)


def correr_franja(guarda: int, log=None, puente=None) -> int:
    """`ventana_flow.py franja --guarda HWND --puente PID` (lo lanza el puente): candado → ventana oculta → AppBar → bucle, hasta que
    la ventana de Flow se cierre, el puente muera o le pidan soltar (WM_CLOSE). Al salir SIEMPRE ABM_REMOVE (y si el proceso muere,
    Windows la suelta sola)."""
    log = log or _log
    h = tomar_candado()
    if not h:
        log(f"franja: ya hay otro proceso reservando (candado {FRANJA_CANDADO}): no hago nada (guarda {guarda})")
        return 3
    api = res = None
    try:
        api = ApiFranja(log)
        if not api.existe(guarda):
            log(f"franja: la ventana {guarda} no existe: no reservo nada")
            return 4
        res = Reserva(api, guarda, log, puente_vivo=vigia_proceso(puente) if puente else None, puente=puente)
        api.reserva = res
        api.titular(titulo_franja(guarda, None, puente))   # «arrancando»: el puente no la relanza
        if not res.empezar():
            return 5
        api.bucle()
        return 0
    except Exception as e:
        log(f"franja: error {e!r}"[:300])
        return 1
    finally:
        try:
            if res is not None:
                res.soltar("fin del proceso")
            if api is not None:
                api.cerrar()
        finally:
            soltar_candado(h)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(prog="ventana_flow.py", description="La franja reservada a la derecha para la ventana de Flow "
                                 "(AppBar). La lanza / para el puente solo; a mano, sólo --estado o --soltar.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pf = sub.add_parser("franja", help="la franja reservada (AppBar ABE_RIGHT)")
    g = pf.add_mutually_exclusive_group(required=True)
    g.add_argument("--guarda", type=int, metavar="HWND", help="el proceso: reserva la columna de ESA ventana mientras exista")
    g.add_argument("--soltar", action="store_true", help="suelta la reserva YA (WM_CLOSE; si no contesta en 3 s, termina el "
                   "proceso: Windows la libera). Con una corrida viva el puente la vuelve a poner: para que no vuelva, "
                   "puente_flow.py ajustes --ventana-fija no")
    g.add_argument("--estado", action="store_true", help="qué franja hay y el área de trabajo del monitor principal")
    pf.add_argument("--log", metavar="RUTA", help="con --guarda: el registro (el puente pasa puente.log); sin esto, a la salida")
    pf.add_argument("--puente", type=int, metavar="PID", help="con --guarda: el pid del puente; si muere, suelta la reserva y el "
                    "«siempre arriba» de la ventana y termina")
    a = ap.parse_args(argv)
    if a.guarda is not None:
        return correr_franja(a.guarda, log=log_a(a.log) if a.log else None, puente=a.puente)
    w = Win32()
    f = w.franja()
    if a.estado:
        p = w.principal() or {}
        print(("franja: " + (f"guarda la ventana {f.get('guarda')} · " + (_fmt_franja(f["rect"]) if f.get("rect") else "arrancando")
                             + f" · proceso (ventana oculta {f['hwnd']})") if f else "franja: no hay (área entera)"))
        tr = p.get("trabajo")
        print(f"área de trabajo (principal): {tr[0]},{tr[1]}–{tr[2]},{tr[3]}" if tr else "área de trabajo: ?")
        return 0
    if not f:
        print("franja: no hay nada que soltar")
        return 0
    w.cerrar_franja(f["hwnd"])
    for _ in range(30):
        time.sleep(0.1)
        if not w.franja():
            print("franja: soltada (el área de trabajo vuelve entera)")
            return 0
    import os
    pid = w.wt.DWORD()
    w.u.GetWindowThreadProcessId(f["hwnd"], w.c.byref(pid))
    if pid.value and pid.value != os.getpid():
        os.kill(pid.value, 9)   # TerminateProcess: Windows libera la AppBar de un proceso muerto (vivo 20-11: < 1 s)
        print(f"franja: no contestó en 3 s; terminé su proceso (pid {pid.value}): Windows suelta la reserva")
    return 0


def _fmt_franja(rect) -> str:
    l, t, r, b = (int(v) for v in rect)
    return f"reservada {l}–{r} (alto {t}–{b})"


if __name__ == "__main__":
    sys.exit(main())
