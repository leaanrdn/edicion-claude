# -*- coding: utf-8 -*-
"""test_flow_rapido.py — flow_rapido.js (lo puro, con node) + flow_rapido.py (mover/ritmo con archivos falsos).

Qué cuida (FLOW-RAPIDO.md, 29-11):
  · CADENCIA: ≤3 envíos por tipo en 60 s, ≤6 videos en vuelo, imágenes aparte; freno = nada sale.
  · ATRIBUCIÓN: la tarjeta nueva (no estaba en la foto de antes, sin dueño) con la huella del prompt; dos nuevas con la misma
    huella = AMBIGUA (nunca se elige por orden); el TÍTULO no cuenta (29-11: dos clips del mismo prompt, el mismo título).
  · ERRORES § 3: inusual / audio → reintentar · políticas → error y seguir · costo ≠ 0 y captcha → freno.
  · MOVER: `<id>.mp4` y `<id> (1).mp4` → destino, sin pisar (-2), 720p y duración verificadas, bitácora; lo ajeno no se toca.
Forma: test_flow_menciones.py (node -e sobre el módulo) + test_bajada_flow.py (archivos falsos en un tmp).
"""
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SCR = Path(__file__).resolve().parents[1]
JSF = SCR / "flow" / "flow_rapido.js"
sys.path.insert(0, str(SCR / "flow"))
import flow_rapido as FRP  # noqa: E402

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const L = require(process.argv[1]);
const out = {};
const mk = (arr) => ({ cola: arr.map(L.normItem), envios: [], log: [], freno: null });
const v = (id) => ({ id, tipo: 'video', prompt: 'Close-up of a coffee cup ' + id, dur: '4 s' });
const im = (id) => ({ id, tipo: 'imagen', prompt: 'A red apple ' + id });
// cadencia
let st = mk([v('v1'), v('v2'), v('v3'), v('v4'), v('v5'), im('i1'), im('i2'), im('i3'), im('i4')]);
const T = 1000000;
const enviar = (it, t) => { it.st = 'enviado'; it.t_envio = t; st.envios.push({ tipo: it.tipo, t, id: it.id }); };
out.primero = L.puedeEnviar(st, 'video', T).item.id;
// 29-11: tanda de video = 4 (estándar de Leandro); imagen sigue en 3
for (const id of ['v1', 'v2', 'v3', 'v4']) enviar(st.cola.find((i) => i.id === id), T);
out.cuarto_mismo_min = L.puedeEnviar(st, 'video', T + 30000);
out.imagen_aparte = L.puedeEnviar(st, 'imagen', T + 30000).sale;
for (const id of ['i1', 'i2', 'i3']) enviar(st.cola.find((i) => i.id === id), T);
out.imagen_cuarta = L.puedeEnviar(st, 'imagen', T + 30000).sale;
out.cuarto_min_siguiente = L.puedeEnviar(st, 'video', T + 60001).sale;
// tope 8 en vuelo: 8 videos en vuelo de minutos anteriores
st = mk([1, 2, 3, 4, 5, 6, 7, 8, 9].map((k) => v('w' + k)));
st.cola.slice(0, 8).forEach((it, k) => enviar(it, T - 200000 + k));
out.tope6 = L.puedeEnviar(st, 'video', T);
st.freno = 'captcha';
out.freno = L.puedeEnviar(st, 'imagen', T).sale;
// atribución
const h = L.huellaPrompt('Close-up of a coffee cup on a wooden table, soft morning light.');
const tarj = [
  { k: 'n1', texto: 'play_circle Close-up of a coffee cup on a wooden table, soft morning light. 12%', duenio: '' },
  { k: 'viejo', texto: 'Close-up of a coffee cup on a wooden table, soft morning light.', duenio: '' },
  { k: 'otro', texto: 'Steam rising from coffee cup', duenio: '' },
];
out.atrib_ok = L.atribuir(['viejo', 'otro'], tarj, h, 1);
out.atrib_titulo_no = L.atribuir(['n1', 'viejo', 'otro'], tarj, L.huellaPrompt('Steam rising from coffee cup'), 1);   // 'otro' estaba antes
out.atrib_con_duenio = L.atribuir(['viejo', 'otro'], [{ ...tarj[0], duenio: 'v9' }, ...tarj.slice(1)], h, 1);
out.atrib_ambigua = L.atribuir(['otro'], tarj, h, 1);
out.atrib_mencion = L.huellaPrompt('@[MAY1437 M1N] standing at a vanity') === L.huellaPrompt('standing at a vanity');
// (MEDIDO 29-11 frp-i2) mención en el MEDIO: la tarjeta muestra el nombre de la mención; la huella no puede cruzarla
out.atrib_mencion_medio = L.atribuir([], [{ k: 'i2', texto: 'Vertical photo of the woman from MAY1437 M1N holding a coffee cup', duenio: '' }],
  L.huellaPrompt('Vertical photo of the woman from @[MAY1437 M1N] holding a coffee cup'), 1);
// errores
out.c_inusual = L.clasificar('warning No se pudo completar la acción Detectamos actividad inusual. Ten en cuenta…');
out.c_audio = L.clasificar('No se pudo generar el audio');
out.c_menores = L.clasificar('Este contenido infringe nuestras políticas sobre menores de edad');
out.c_terceros = L.clasificar('puede infringir los intereses de proveedores de contenido de terceros');
out.c_ok = L.clasificar('play_circle');
out.costo0 = L.costo('… 4 s 6 s 8 s x1 x2 x3 x4 La generación usará 0 créditos');
out.costo_es = L.costo('La generación consumirá 20 puntos');
out.costo_nada = L.costo('sin texto');
out.freno_captcha = L.frenoPagina('Confirma que eres una persona: no soy un robot', false);
out.freno_inusual_tarjeta = L.frenoPagina('warning Detectamos actividad inusual en una tarjeta', false);
// vencidos
const it = L.normItem(v('x'));
it.st = 'enviado'; it.t_envio = T;
out.v_sin_tarjeta = L.vencido(it, T + 46000);
it.st = 'generando'; out.v_99 = L.vencido(it, T + 5 * 60000 + 1);
it.reenvios = 2; out.v_agotado = L.vencido(it, T + 5 * 60000 + 1);
// normItem
try { L.normItem({ id: 'mal', tipo: 'video', prompt: 'x', modelo: 'Veo 3.1 - Fast' }); out.modelo_fijo = 'NO TIRÓ'; } catch (e) { out.modelo_fijo = 'tiró'; }
try { L.normItem({ id: 'con espacio', tipo: 'video', prompt: 'x' }); out.id_raro = 'NO TIRÓ'; } catch (e) { out.id_raro = 'tiró'; }
out.dur = L.normItem({ id: 'd', tipo: 'video', prompt: 'x', dur: '4 s' }).dur + '|' + L.normItem({ id: 'd', tipo: 'video', prompt: 'x', dur: 6 }).dur;
out.img_no_baja = L.normItem(im('q')).bajar;
// segmentos sin comun.js (misma regla que CF.mencionesDelPrompt)
out.segs = L.segmentos(null, 'la mujer @[M1N] sonríe', ['uma.png']);
// resumen en UNA línea
st = mk([v('r1'), im('r2')]);
out.resumen = L.resumen(st, T);
console.log(JSON.stringify(out));
"""

p = subprocess.run(["node", "-e", JS, str(JSF)], capture_output=True, text=True, encoding="utf-8")
try:
    o = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    chk("node corre flow_rapido.js", False)
    sys.exit(1)

chk("cadencia: sale el 1.º pendiente", o["primero"] == "v1")
chk("cadencia: 5.º video en el mismo minuto NO sale (tanda de video = 4)", o["cuarto_mismo_min"]["sale"] is False and "tanda" in o["cuarto_mismo_min"]["motivo"], o["cuarto_mismo_min"].get("motivo"))
chk("cadencia: imágenes van aparte (salen aunque la tanda de video esté llena)", o["imagen_aparte"] is True)
chk("cadencia: 4.ª imagen en el mismo minuto NO sale (tanda de imagen = 3)", o["imagen_cuarta"] is False)
chk("cadencia: al minuto siguiente sale", o["cuarto_min_siguiente"] is True)
chk("tope 8 videos en vuelo", o["tope6"]["sale"] is False and "8" in o["tope6"]["motivo"], o["tope6"]["motivo"])
chk("freno: nada sale", o["freno"] is False)
chk("atribución: la nueva con la huella", o["atrib_ok"] == "n1", str(o["atrib_ok"]))
chk("atribución: nunca por título de una vieja", o["atrib_titulo_no"] is None, str(o["atrib_titulo_no"]))
chk("atribución: la que ya tiene dueño no se toma", o["atrib_con_duenio"] is None, str(o["atrib_con_duenio"]))
chk("atribución: 2 nuevas con la misma huella = AMBIGUA (no por orden)", o["atrib_ambigua"] == "AMBIGUA", str(o["atrib_ambigua"]))
chk("huella sin las menciones @[…]", o["atrib_mencion"] is True)
chk("huella con mención en el medio calza con la tarjeta (frp-i2, 29-11)", o["atrib_mencion_medio"] == "i2", str(o["atrib_mencion_medio"]))
chk("error: inusual en tarjeta → reintentar", o["c_inusual"] == {"clase": "inusual", "accion": "reintentar"}, str(o["c_inusual"]))
chk("error: audio → reintentar", o["c_audio"]["accion"] == "reintentar")
chk("error: menores → error y seguir", o["c_menores"] == {"clase": "politica-menores", "accion": "error"}, str(o["c_menores"]))
chk("error: terceros → error y seguir", o["c_terceros"]["clase"] == "politica-terceros")
chk("tarjeta normal no es error", o["c_ok"] is None)
chk("costo 0 (es-419 «usará 0 créditos»)", o["costo0"] == 0)
chk("costo ≠ 0 (es «consumirá 20 puntos»)", o["costo_es"] == 20)
chk("costo sin texto = None", o["costo_nada"] is None)
chk("freno: captcha", bool(o["freno_captcha"]))
chk("freno: «actividad inusual» de una tarjeta NO frena", o["freno_inusual_tarjeta"] is None)
chk("vencido: sin tarjeta en 45 s → reenviar", o["v_sin_tarjeta"] == "reenviar")
chk("vencido: > 5 min → reenviar", o["v_99"] == "reenviar")
chk("vencido: agotados los reenvíos → error", o["v_agotado"] == "error")
chk("modelo de video fijo (Lite [Lower Priority])", o["modelo_fijo"] == "tiró")
chk("id con espacio no se acepta (sería el nombre del archivo)", o["id_raro"] == "tiró")
chk("dur normalizada", o["dur"] == "4 s|6 s", o["dur"])
chk("imagen: por defecto no se baja", o["img_no_baja"] is False)
chk("segmentos: no citada al principio, @[…] en su lugar", o["segs"] == [{"m": "uma.png"}, {"t": "la mujer "}, {"m": "M1N"}, {"t": " sonríe"}], str(o["segs"]))
chk("resumen en una línea", "\n" not in o["resumen"] and "clips/min" in o["resumen"], o["resumen"][:120])

# ------------------------------------------------------------------ mover (archivos falsos)
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    desc = tmp / "Downloads"
    desc.mkdir()
    cola_dir = tmp / "TANDA"
    cola_dir.mkdir()
    cola = cola_dir / "cola.json"
    cola.write_text(json.dumps([
        {"id": "c1", "tipo": "video", "prompt": "x", "dur": "4 s", "destino": "broll"},
        {"id": "c2", "tipo": "video", "prompt": "x", "dur": "4 s", "destino": str(cola_dir / "fijo" / "C2.mp4")},
        {"id": "c3", "tipo": "video", "prompt": "x", "dur": "8 s"},
        {"id": "i1", "tipo": "imagen", "prompt": "x"},
    ]), encoding="utf-8")
    items = FRP.leer_cola(cola)
    chk("leer_cola: sólo lo que se baja (la imagen sin bajar queda afuera)", [i["id"] for i in items] == ["c1", "c2", "c3"])
    (desc / "c1.mp4").write_bytes(b"a" * 10)
    (desc / "c2 (1).mp4").write_bytes(b"b" * 10)
    (desc / "c3.mp4").write_bytes(b"c" * 10)
    (desc / "Steam_rising_from_coffee_cup_ab151d0b.mp4").write_bytes(b"x")   # ajeno: no se toca
    (desc / "c1x.mp4").write_bytes(b"x")                                       # otro id que empieza igual: no se toca
    (cola_dir / "broll").mkdir()
    (cola_dir / "broll" / "c1.mp4").write_bytes(b"viejo")                     # ocupado → c1-2.mp4
    probe = {"c1.mp4": (720, 1280, 4.0), "c2 (1).mp4": (720, 1280, 4.04), "c3.mp4": (1080, 1920, 8.0)}
    bit = cola_dir / "_flow_rapido.jsonl"
    hechos = set()
    mov = FRP.mover_una_vez(items, cola_dir, desc, hechos, bit, probe=lambda p: probe[p.name], espera_estable=0.01)
    chk("mover: los 3 ids", sorted(mov) == ["c1", "c2", "c3"], str(mov))
    chk("mover: nunca pisa (ocupado → -2)", (cola_dir / "broll" / "c1-2.mp4").exists() and (cola_dir / "broll" / "c1.mp4").read_bytes() == b"viejo")
    chk("mover: destino archivo + uniquify de Chrome «(1)»", (cola_dir / "fijo" / "C2.mp4").exists())
    chk("mover: sin destino → <cola>/_flow_rapido/", (cola_dir / "_flow_rapido" / "c3.mp4").exists())
    chk("mover: lo ajeno queda en Downloads", (desc / "Steam_rising_from_coffee_cup_ab151d0b.mp4").exists() and (desc / "c1x.mp4").exists())
    regs = [json.loads(x) for x in bit.read_text(encoding="utf-8").splitlines()]
    pr = {r["id"]: r["problema"] for r in regs}
    chk("mover: 1080p se marca (no es 720p)", "720p" in pr["c3"], pr["c3"])
    chk("mover: 720p y duración ok sin problema", pr["c1"] == "" and pr["c2"] == "")
    chk("mover: segunda pasada no repite", FRP.mover_una_vez(items, cola_dir, desc, FRP.ya_hechos(bit), bit, probe=lambda p: (720, 1280, 4), espera_estable=0.01) == [])
    t0 = time.time()
    r = FRP.ritmo_de([{"t_bajado": t0 + k * 20} for k in range(7)])   # 7 clips en 2 min
    chk("ritmo: 7 clips en 2 min = 3,5/min", r["por_min"] == 3.5, str(r))
    chk("verificar: duración fuera de ±0,6 s", "dura" in FRP.verificar(Path("x"), {"tipo": "video", "dur": 4.0}, probe=lambda p: (720, 1280, 8.0)))

print()
print("FALLAS:", fallas if fallas else "ninguna")
sys.exit(1 if fallas else 0)
