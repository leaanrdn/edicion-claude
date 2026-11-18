# -*- coding: utf-8 -*-
"""test_puente_acceso_0720.py — (0.7.2.20, Leandro 15-11 «quiero que tengas acceso completo a cola flow, like mcp») lo que hasta
ahora hacía SÓLO el panel, también por el puente, con la llave `--lo-pidio-leandro` (Claude la pone sólo cuando Leandro lo pidió
en el chat) y su renglón «(Claude, puente, lo pidió Leandro)»:

  · `alternar ID --lo-pidio-leandro` sobre un RECHAZADO por Flow · `vaciar --lo-pidio-leandro` (nunca con la corrida viva)
  · `seguir|empezar --lo-pidio-leandro` sobre una PAUSA SÓLO PANEL · `ajustes --bajar-videos/--a-la-vez/--pausa-* --lo-pidio-leandro`
    con la corrida viva · `elegir P01 1` con el id CORTO (CF.idCorto; ambiguo → ✗ con los ids enteros)
  · `estado` dice «⚠ tarea trabada» (cuál, desde cuándo) en vez de sólo «tareas en cola N» (deadlock real 15-11 esp11-CASA)

Lo que NO cambia: el FRENO DE CUENTA (desafío de Google / costo ≠ 0) lo levanta SÓLO Leandro, sin llave posible; sin la llave todo
se niega como antes. Forma copiada de test_reintento_rechazado_pedido.py (el puente en Python + comun.js de verdad con node).
La casa del puente es una carpeta temporal (COLA_FLOW_HOME, ANTES de importar): nunca la del puente vivo (~/.cola-flow).
"""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

CASA_PRUEBA = tempfile.mkdtemp(prefix="cf-acceso-0720-")
os.environ["COLA_FLOW_HOME"] = CASA_PRUEBA   # ANTES del import: CASA / puente.log salen de acá
os.environ["COLA_FLOW_SONAR"] = "0"
os.environ.pop("COLA_FLOW_TRABADA_S", None)   # el default (20 s)

FLOW = Path(__file__).resolve().parents[1] / "flow"
sys.path.insert(0, str(FLOW))
COMUN = FLOW / "extension-v2" / "comun.js"
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import puente_flow as PF  # noqa: E402

chk("la casa del puente es la de la prueba", str(PF.CASA) == CASA_PRUEBA, str(PF.CASA))

# ── 1) el puente (2.ª llave): traba_puente ──
V = PF.version_disco()   # la foto de una extensión al día (si no, la traba de versión contesta antes)


def foto(estado="terminado", **extra):
    return {"version": V, "run": {"estado": estado}, "items": [{"id": "c2-broll-B12", "estado": "error", "rechazo": True},
                                                                 {"id": "c2-broll-B13", "estado": "dudoso"}], **extra}


t = PF.traba_puente(foto(), "alternar", {"item": "c2-broll-B12"})
chk("alternar un RECHAZADO sin la llave: se niega", bool(t) and "RECHAZ" in t, repr(t))
t = PF.traba_puente(foto(), "alternar", {"item": "c2-broll-B12", "lo_pidio_leandro": True})
chk("alternar un RECHAZADO con la llave: pasa", t is None, repr(t))
t = PF.traba_puente(foto(), "alternar", {"item": "c2-broll-B12", "lo_pidio_leandro": "si"})
chk("la llave es True de verdad (no un texto)", bool(t) and "RECHAZ" in t, repr(t))

t = PF.traba_puente(foto(), "vaciar", {})
chk("vaciar sin la llave: se niega", bool(t) and "--lo-pidio-leandro" in t, repr(t))
for est in ("corriendo", "espera", "pausa"):
    t = PF.traba_puente(foto(est), "vaciar", {"lo_pidio_leandro": True})
    chk(f"vaciar con la llave y la corrida «{est}»: se niega (frená antes)", bool(t) and "Frená" in t, repr(t))
for est in ("terminado", "frenado", "inactivo"):
    t = PF.traba_puente(foto(est), "vaciar", {"lo_pidio_leandro": True})
    chk(f"vaciar con la llave y la corrida «{est}»: pasa", t is None, repr(t))
t = PF.traba_puente(None, "vaciar", {"lo_pidio_leandro": True})
chk("vaciar sin foto: espera la 1.ª foto (escribe el storage)", t == PF.SIN_FOTO, repr(t))
chk("vaciar está en ACCIONES y NECESITAN_FOTO", "vaciar" in PF.ACCIONES and "vaciar" in PF.NECESITAN_FOTO)

t = PF.traba_puente(foto("corriendo"), "ajustes", {"bajar_videos": False})
chk("bajar videos con la corrida viva sin la llave: se niega", bool(t) and "--lo-pidio-leandro" in t, repr(t))
t = PF.traba_puente(foto("corriendo"), "ajustes", {"bajar_videos": False, "lo_pidio_leandro": True})
chk("bajar videos con la corrida viva con la llave: pasa", t is None, repr(t))
t = PF.traba_puente(foto("terminado"), "ajustes", {"bajar_videos": False})
chk("bajar videos con la corrida quieta: pasa (como antes)", t is None, repr(t))

SP = "Pausaste desde el panel: seguís vos"
for acc in ("seguir", "empezar"):
    t = PF.traba_puente(foto("pausa", solo_panel=SP), acc, {})
    chk(f"{acc} sobre una PAUSA SÓLO PANEL sin la llave: se niega", bool(t) and "PAUSA SÓLO PANEL" in t and "--lo-pidio-leandro" in t, repr(t))
    t = PF.traba_puente(foto("pausa", solo_panel=SP), acc, {"lo_pidio_leandro": True})
    chk(f"{acc} sobre una PAUSA SÓLO PANEL con la llave: pasa", t is None, repr(t))
    # el FRENO DE CUENTA (desafío de Google / costo ≠ 0): SÓLO Leandro, ni con la llave
    fc = {"motivo": "desafío de Google", "texto": "Verificá que sos vos", "t": "15:00"}
    t = PF.traba_puente(foto("pausa", freno_cuenta=fc), acc, {"lo_pidio_leandro": True})
    chk(f"{acc} con FRENO DE CUENTA y la llave: se niega igual", bool(t) and "FRENO DE CUENTA" in t, repr(t))
    t = PF.traba_puente(foto("pausa", freno_cuenta=fc, solo_panel=SP), acc, {"lo_pidio_leandro": True, "avisado": True})
    chk(f"{acc} con FRENO DE CUENTA + sólo panel + llave + avisado: se niega igual", bool(t) and "FRENO DE CUENTA" in t, repr(t))
t = PF.traba_puente(foto("pausa", freno_cuenta={"motivo": "costo", "texto": "cuesta 10"}), "alternar",
                    {"item": "c2-broll-B13", "lo_pidio_leandro": True})
chk("un DUDOSO con FRENO DE CUENTA y la llave: se niega igual", bool(t) and "FRENO DE CUENTA" in t, repr(t))

# ── 2) `estado`: la tarea trabada (antes: «tareas en cola 3» y nada más) ──
tareas = [{"task_id": "a1", "accion": "alternar", "estado": "entregada", "creada": 940, "entregada": 950, "datos": {"item": "c1-IMG-Profe"}},
          {"task_id": "b2", "accion": "pausa", "estado": "en_cola", "creada": 960, "datos": {}},
          {"task_id": "c3", "accion": "frenar", "estado": "en_cola", "creada": 995, "datos": {}},
          {"task_id": "d4", "accion": "seguir", "estado": "hecha", "creada": 900, "datos": {}}]
tt = PF.tarea_trabada(tareas, ahora=1000)
chk("tarea_trabada: la más vieja sin contestar (la entregada, por su hora de entrega)",
    bool(tt) and tt["task_id"] == "a1" and tt["accion"] == "alternar" and tt["item"] == "c1-IMG-Profe"
    and tt["estado"] == "entregada" and tt["hace_s"] == 50 and tt["otras"] == 1, repr(tt))
chk("tarea_trabada: sólo frescas (< 20 s) o hechas → None", PF.tarea_trabada(tareas[2:], ahora=1000) is None)
tl = PF.tarea_trabada([{"task_id": "e5", "accion": "reintentar", "estado": "en_cola", "creada": 900, "datos": {"items": ["x", "y"]}}], ahora=1000)
chk("tarea_trabada: varios ítems → «x, y»", bool(tl) and tl["item"] == "x, y" and tl["estado"] == "en_cola", repr(tl))
ls = PF.lineas_trabada({"puente": {"tarea_trabada": tt}, "puente_vuelo": [{"accion": "alternar", "item": "c1-IMG-Profe", "desde": "15:00:00", "hace_s": 45},
                                                                          {"accion": "mirar", "desde": "15:00:40", "hace_s": 3}]})
chk("lineas_trabada: «⚠ tarea trabada: alternar c1-IMG-Profe (a1) hace 50 s» + lo que tiene la extensión",
    len(ls) == 2 and ls[0].startswith("⚠ tarea trabada: alternar c1-IMG-Profe (a1) hace 50 s") and "la tomó y no contestó" in ls[0]
    and "+1 más" in ls[0] and "en la extensión: alternar c1-IMG-Profe" in ls[1], repr(ls))
ls2 = PF.lineas_trabada({"puente": {"tarea_trabada": tl}})
chk("lineas_trabada: en_cola = la extensión no la tomó", len(ls2) == 1 and "no la tomó" in ls2[0], repr(ls2))
chk("lineas_trabada: nada trabado → nada", PF.lineas_trabada({"puente": {"tarea_trabada": None}, "puente_vuelo": []}) == [])

# ── 3) la CLI: `-h` y lo que manda (encargar de mentira: nunca un puerto) ──
ENV = {**os.environ, "COLA_FLOW_HOME": CASA_PRUEBA, "COLA_FLOW_SONAR": "0"}
for cmd, debe in (("alternar", True), ("vaciar", True), ("seguir", True), ("empezar", True), ("ajustes", True), ("pausa", False), ("frenar", False)):
    ay = subprocess.run([sys.executable, "-P", "-X", "utf8", str(FLOW / "puente_flow.py"), cmd, "-h"], capture_output=True, text=True,
                        encoding="utf-8", env=ENV).stdout
    chk(f"`{cmd} -h` {'tiene' if debe else 'NO tiene'} --lo-pidio-leandro", ("--lo-pidio-leandro" in ay) == debe, " ".join(ay[-200:].split()))

PEDIDOS = []
RESULTADO = {"ok": True}


def encargar_falso(accion, datos, esperar_s):
    PEDIDOS.append((accion, datos))
    return {"estado": "hecha", "accion": accion, "resultado": dict(RESULTADO), "error": None}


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


CASOS = [(("alternar", "c2-broll-B12", "--lo-pidio-leandro"), ("alternar", {"item": "c2-broll-B12", "lo_pidio_leandro": True}), "alternar --lo-pidio-leandro: c2-broll-B12"),
         (("alternar", "c2-broll-B12"), ("alternar", {"item": "c2-broll-B12"}), None),
         (("vaciar", "--lo-pidio-leandro"), ("vaciar", {"lo_pidio_leandro": True}), "vaciar --lo-pidio-leandro"),
         (("vaciar",), ("vaciar", {}), None),
         (("seguir", "--lo-pidio-leandro"), ("seguir", {"lo_pidio_leandro": True}), "seguir --lo-pidio-leandro"),
         (("empezar", "--lo-pidio-leandro"), ("empezar", {"lo_pidio_leandro": True}), "empezar --lo-pidio-leandro"),
         (("seguir",), ("seguir", {}), None),
         (("ajustes", "--bajar-videos", "no", "--a-la-vez", "2", "--lo-pidio-leandro"),
          ("ajustes", {"a_la_vez": 2, "bajar_videos": False, "lo_pidio_leandro": True}), "ajustes --lo-pidio-leandro: a_la_vez, bajar_videos"),
         (("elegir", "P01", "1"), ("elegir", {"item": "P01", "n": 1}), None)]
for args, pedido, renglon in CASOS:
    antes = Path(PF.LOG_P).read_text(encoding="utf-8") if Path(PF.LOG_P).exists() else ""
    code, out, p = correr(*args)
    nuevo = (Path(PF.LOG_P).read_text(encoding="utf-8") if Path(PF.LOG_P).exists() else "")[len(antes):]
    chk(f"CLI `{' '.join(args)}` manda {pedido[1]} y dice «✓ {pedido[0]}»", code == 0 and p == pedido and out.startswith("✓ " + pedido[0]),
        f"código {code} · {p} · {out.strip()[:120]}")
    chk(f"CLI `{' '.join(args)}`: renglón en puente.log", (renglon in nuevo) if renglon else "lo-pidio-leandro" not in nuevo, repr(nuevo[-160:]))
RESULTADO = {"ok": False, "error": "Frená antes de vaciar"}
code, out, p = correr("vaciar", "--lo-pidio-leandro")
chk("CLI: la extensión dice que no → «✗ vaciar: …» y código 1", code == 1 and out.startswith("✗ vaciar") and "Frená" in out, f"{code} · {out.strip()[:160]}")

# ── 4) la extensión (comun.js de verdad): CF.alternar · CF.vaciar · CF.idCorto ──
JS = r"""
const CF = require(process.argv[1]);
const mk = () => { const store = {}; return { store, S: { get: async (ks) => { const o = {}; for (const k of [].concat(ks)) o[k] = store[k]; return o; },
                                                        set: async (o) => Object.assign(store, o), remove: async (ks) => { for (const k of [].concat(ks)) delete store[k]; } } }; };
const base = (st, p) => { st.cola = { origen: 'cola', tanda: 'H98', items: [{ id: 'b', tipo: 'video_broll' }, { id: 'm', tipo: 'imagen' }] };
                          st.prog = { b: { estado: 'error', rechazo: true, error: 'Flow lo rechazó' }, m: p || { estado: 'pendiente' } }; };
(async () => {
  const A = mk(); base(A.store);
  const sin = await CF.alternar(A.S, 'b', 'puente');
  const B = mk(); base(B.store);
  const con = await CF.alternar(B.S, 'b', 'puente', { lo_pidio_leandro: true });
  const C = mk(); base(C.store);
  const txt = await CF.alternar(C.S, 'b', 'puente', { lo_pidio_leandro: 'si' });
  const D = mk(); base(D.store, { estado: 'en curso', t_inicio: '15:00' });
  const mano = await CF.alternar(D.S, 'm', 'puente', { sinEnvio: true });
  const E = mk(); base(E.store, { estado: 'en curso', t_inicio: '15:00' });
  const sinMano = await CF.alternar(E.S, 'm', 'puente');
  const F = mk(); base(F.store); F.store.run = { estado: 'corriendo', vivo: Date.now() };
  const vViva = await CF.vaciar(F.S);
  const G = mk(); base(G.store); G.store.run = { estado: 'terminado' }; G.store.log = ['x'];
  const vQuieta = await CF.vaciar(G.S);
  const L = [{ id: 'c9-P01-OREJA', etiqueta: 'P01' }, { id: 'c1-IMG-Profe' }, { id: 'c1-IMG-Sangre' }, { id: 'bf-02-frasco-gotero' }, { id: 'c1-broll-B12' }];
  const q = (s) => { const r = CF.idCorto(L, s); return r.it ? r.it.id : r.ambiguos ? 'AMB:' + r.ambiguos.join(',') : null; };
  const corto = { exacto: q('c1-IMG-Profe'), P01: q('P01'), profe: q('profe'), B02: q('B02'), c1B12: q('c1B12'), IMG: q('IMG'), IMG_Profe: q('IMG-Profe'), nada: q('XYZ'), vacio: q('') };
  console.log(JSON.stringify({ sin, con, txt, mano, sinMano, progB: B.store.prog.b, progD: D.store.prog.m, vViva, vQuieta, colaG: !!G.store.cola, colaF: !!F.store.cola, corto }));
})().catch((e) => { console.log(JSON.stringify({ error: String(e && e.stack || e) })); });
"""
p = subprocess.run(["node", "-e", JS, str(COMUN)], capture_output=True, text=True, encoding="utf-8")
try:
    out = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    sys.exit(1)
if out.get("error"):
    print(out["error"])
    sys.exit(1)
chk("CF.alternar: el rechazado desde el puente SIN la llave se niega", out["sin"].get("ok") is False and "--lo-pidio-leandro" in out["sin"].get("error", ""), str(out["sin"])[:200])
chk("CF.alternar: CON la llave pasa (error → pendiente, como el toque del panel) y deja de ser rechazado",
    out["con"].get("ok") is True and out["con"].get("estado") == "pendiente" and not out["progB"].get("rechazo"), str(out["con"])[:200])
chk("CF.alternar: la llave es True de verdad", out["txt"].get("ok") is False, str(out["txt"])[:200])
chk("CF.alternar sinEnvio: el ítem «en curso» de la mano (nada salió) → saltear", out["mano"].get("estado") == "saltear" and out["progD"].get("estado") == "saltear", str(out["mano"]))
chk("CF.alternar sin sinEnvio: «en curso» → pendiente (como antes)", out["sinMano"].get("estado") == "pendiente", str(out["sinMano"]))
chk("CF.vaciar con la corrida viva: se niega y no borra", out["vViva"].get("ok") is False and "Frená" in out["vViva"].get("error", "") and out["colaF"], str(out["vViva"]))
chk("CF.vaciar quieta: vacía", out["vQuieta"].get("ok") is True and not out["colaG"], str(out["vQuieta"]))
c = out["corto"]
chk("CF.idCorto: el id entero", c["exacto"] == "c1-IMG-Profe", str(c))
chk("CF.idCorto: «P01» → c9-P01-OREJA (un pedazo entero)", c["P01"] == "c9-P01-OREJA", str(c))
chk("CF.idCorto: «profe» → c1-IMG-Profe (sin mayúsculas)", c["profe"] == "c1-IMG-Profe", str(c))
chk("CF.idCorto: «B02» → bf-02-frasco-gotero (la etiqueta del panel)", c["B02"] == "bf-02-frasco-gotero", str(c))
chk("CF.idCorto: «c1B12» → c1-broll-B12 (la etiqueta del panel)", c["c1B12"] == "c1-broll-B12", str(c))
chk("CF.idCorto: «IMG-Profe» → c1-IMG-Profe (pedazos seguidos desde una punta)", c["IMG_Profe"] == "c1-IMG-Profe", str(c))
chk("CF.idCorto: «IMG» es ambiguo → los ids enteros, nunca adivina", c["IMG"] == "AMB:c1-IMG-Profe,c1-IMG-Sangre", str(c))
chk("CF.idCorto: lo que no está → nada", c["nada"] is None and c["vacio"] is None, str(c))

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
