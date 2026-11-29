# -*- coding: utf-8 -*-
"""test_flow_rapido.py — flow_rapido.js (lo puro, con node) + flow_rapido.py (mover/ritmo con archivos falsos).

Qué cuida (FLOW-RAPIDO.md, 29-11):
  · CADENCIA: una tanda por tipo cada 60 s (video 4 · imagen 3), imágenes aparte; la tanda siguiente sale recién con la
    anterior BAJADA (29-11; imagen: terminada); el reenvío de un ítem de la tanda en curso sale; freno = nada sale.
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
const enviar = (it, t) => { if (L.anotarEnTanda) L.anotarEnTanda(st, it, t); it.st = 'enviado'; it.t_envio = t; st.envios.push({ tipo: it.tipo, t, id: it.id }); };
const de = (id) => st.cola.find((i) => i.id === id);
out.primero = L.puedeEnviar(st, 'video', T).item.id;
// 29-11: tanda de video = 4 (estándar de Leandro); imagen sigue en 3
for (const id of ['v1', 'v2', 'v3', 'v4']) enviar(de(id), T);
out.cuarto_mismo_min = L.puedeEnviar(st, 'video', T + 30000);
out.imagen_aparte = L.puedeEnviar(st, 'imagen', T + 30000).sale;
for (const id of ['i1', 'i2', 'i3']) enviar(de(id), T);
out.imagen_cuarta = L.puedeEnviar(st, 'imagen', T + 30000).sale;
// 29-11 (2.º cambio) Leandro: la tanda siguiente sale apenas la anterior TERMINA DE GENERARSE (la bajada 1080p corre en paralelo)
out.min_sig_sin_bajar = L.puedeEnviar(st, 'video', T + 60001);
['v1', 'v2'].forEach((id) => { de(id).st = 'bajado'; });
de('v3').st = 'listo';        // terminó en Flow, todavía sin bajar: ya NO traba
de('v4').st = 'generando';    // todavía generándose: traba
out.min_sig_uno_sin_bajar = L.puedeEnviar(st, 'video', T + 60001).sale;
de('v4').st = 'listo';
out.min_sig_listos = L.puedeEnviar(st, 'video', T + 60001).sale;
de('v4').st = 'error';   // un error no traba la tanda siguiente
out.min_sig_bajada = L.puedeEnviar(st, 'video', T + 60001).sale;
out.bajada_mismo_min = L.puedeEnviar(st, 'video', T + 30000).sale;   // generada antes del minuto: igual espera el minuto
// renglón de bajada (29-11): VIDEO = el que EMPIEZA con 1080p, nunca el 4K; costo ≠ 0 → no se baja
const rb = L.renglonBajada || (() => 'NO_EXISTE');
out.rb_veo = rb(['270p GIF animado', '720p Tamaño original', '1080p Resolución mejorada', '4K Reescalado · 50 créditos'], 'video');
out.rb_es419 = rb(['720p Tamaño original', '1080p Reescalado', '4K Reescalado · 50 créditos'], 'video');
out.rb_cobra = rb(['720p Tamaño original', '1080p Reescalado · 2 créditos', '4K Reescalado · 50 créditos'], 'video');
out.rb_sin1080 = rb(['720p Tamaño original', '4K Reescalado · 50 créditos'], 'video');
out.rb_img = rb(['1K', '2K · 5 créditos'], 'imagen');
// imágenes (no se bajan por defecto): «terminada» = hecha en Flow
['i1', 'i2'].forEach((id) => { de(id).st = 'hecho'; });
out.img_sin_terminar = L.puedeEnviar(st, 'imagen', T + 60001).sale;
de('i3').st = 'hecho';
out.img_terminada = L.puedeEnviar(st, 'imagen', T + 60001).sale;
// reenvío (perdida / sin tarjeta) de un ítem de la tanda en curso: sale aunque el resto no bajó (es su lugar, no una tanda nueva)
st = mk([v('r1'), v('r2'), v('r3'), v('r4'), v('r5')]);
for (const id of ['r1', 'r2', 'r3', 'r4']) enviar(de(id), T);
de('r2').st = 'pendiente';
const rre = L.puedeEnviar(st, 'video', T + 90000);
out.reenvio = rre.sale ? rre.item.id : rre.motivo;
// sin tope de vuelo propio: la tanda manda (tope_videos_vuelo fuera)
out.sin_tope_vuelo = !('tope_videos_vuelo' in L.CFG);
out.modelo_imagen = L.CFG.modelo_imagen + ' · ' + L.CFG.calidad_imagen;
out.img_calidad = L.normItem(im('cal')).calidad;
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
// (29-11 tarde) bajada con la tarjeta fuera de la grilla virtual: el 1.º «listo» sin tarjeta no frena a los demás; a los
// sin_tarjeta_bajar ticks → sin_bajar (no error, no regenera); con tarjeta el contador vuelve a 0
const eb = L.elegirBajada || null;
if (eb) {
  const sb = mk([v('b1'), v('b2'), v('b3')]);
  sb.cola.forEach((i) => { i.st = 'listo'; });
  const tiene = (i) => i.id !== 'b1';
  const r1 = eb(sb.cola, tiene);
  out.eb_primero = r1.item && r1.item.id;
  let ult = r1;
  for (let k = 1; k < (L.CFG.sin_tarjeta_bajar || 99); k++) ult = eb(sb.cola, tiene);
  out.eb_sin_bajar = [sb.cola[0].st, ult.sinBajar.join(','), sb.cola[1].st];
  out.eb_terminado = L.TERMINADO.includes('sin_bajar');
  out.eb_resumen = L.resumen(sb, T).includes('sin bajar 1');
  const sc = mk([v('c1')]); sc.cola[0].st = 'listo';
  eb(sc.cola, () => false); eb(sc.cola, () => true);
  out.eb_reset = sc.cola[0].sin_tarjeta;
} else out.eb_primero = 'NO_EXISTE';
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
chk("29-11: al minuto siguiente NO sale si la tanda anterior se sigue generando", o["min_sig_sin_bajar"]["sale"] is False
    and "sin terminar de generar" in o["min_sig_sin_bajar"].get("motivo", ""), o["min_sig_sin_bajar"].get("motivo"))
chk("29-11: con UNO de la tanda anterior generándose tampoco sale", o["min_sig_uno_sin_bajar"] is False)
chk("29-11: tanda anterior GENERADA (listos en Flow, sin bajar) → sale (la bajada va en paralelo)", o["min_sig_listos"] is True)
chk("29-11: un error cuenta como terminado → sale", o["min_sig_bajada"] is True)
chk("29-11: generada antes del minuto → igual espera el minuto", o["bajada_mismo_min"] is False)
chk("29-11: bajada de video = «1080p Resolución mejorada» (nunca 720p ni 4K)", o["rb_veo"] == {"i": 2}, str(o["rb_veo"]))
chk("29-11: es-419 «1080p Reescalado» sí, el «4K Reescalado» no", o["rb_es419"] == {"i": 1}, str(o["rb_es419"]))
chk("29-11: la 1080p de un Veo que COBRA no se baja (aviso)", isinstance(o["rb_cobra"], dict) and o["rb_cobra"].get("costo") == 2
    and "i" not in o["rb_cobra"], str(o["rb_cobra"]))
chk("29-11: sin 1080p → error con lo que vio (nunca otra)", isinstance(o["rb_sin1080"], dict) and "error" in o["rb_sin1080"], str(o["rb_sin1080"]))
chk("imagen: tamaño original / 1K, nunca lo que cobra", o["rb_img"] == {"i": 0}, str(o["rb_img"]))
chk("29-11: imágenes: la tanda siguiente espera a que terminen las 3", o["img_sin_terminar"] is False and o["img_terminada"] is True)
chk("29-11: el reenvío de un ítem de la tanda en curso sale (no es tanda nueva)", o["reenvio"] == "r2", str(o["reenvio"]))
chk("29-11: sin tope_videos_vuelo (la tanda bajada manda)", o["sin_tope_vuelo"] is True)
chk("29-11: imagen estándar = Nano Banana 2.1 · Medio (Nivel de pensamiento, medido en vivo)", o["modelo_imagen"] == "Nano Banana 2.1 · Medio", o["modelo_imagen"])
chk("29-11: el ítem de imagen lleva su calidad (Medio por defecto)", o["img_calidad"] == "Medio", str(o["img_calidad"]))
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
chk("29-11 tarde: un «listo» sin tarjeta dibujada no frena: se baja el 1.º CON tarjeta", o["eb_primero"] == "b2", str(o["eb_primero"]))
chk("29-11 tarde: sin tarjeta N ticks → sin_bajar (los demás siguen listos)", o.get("eb_sin_bajar") == ["sin_bajar", "b1", "listo"], str(o.get("eb_sin_bajar")))
chk("29-11 tarde: sin_bajar cuenta como generado (no traba la tanda) y se ve en el resumen", o.get("eb_terminado") is True and o.get("eb_resumen") is True)
chk("29-11 tarde: con tarjeta de nuevo, el contador vuelve a 0", o.get("eb_reset") == 0, str(o.get("eb_reset")))
_src = JSF.read_text(encoding="utf-8")
import re as _re  # noqa: E402
_mb = _re.search(r"async function bajar\(it, t\) \{(.+?)\n  \}", _src, _re.S)
chk("29-11 tarde: bajar() cierra/verifica que no quede un menú de OTRA tarjeta antes de abrir el suyo",
    bool(_mb and _mb.group(1).index("menuAbierto()") < _mb.group(1).index("Más opciones")), "")
_tk = _re.search(r"async function tick\(\) \{(.+?)\n  \}\n", _src, _re.S)
chk("29-11 tarde: tick usa L.elegirBajada y la bajada PEDIDA no queda «bajado» (la anota mirarBajando)",
    bool(_tk and "L.elegirBajada(" in _tk.group(1) and "ab.st = 'bajado'" not in _tk.group(1)), "")
_mir = _re.search(r"function mirarBajando\(\) \{(.+?)\n  \}", _src, _re.S)
chk("29-11 tarde: 1080p vencida 3 veces → sin_bajar (no error: FR.reintentar regeneraría)",
    bool(_mir and "'sin_bajar'" in _mir.group(1) and "ab.st = 'error'" not in _mir.group(1)), "")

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
    # IMPREVISTOS 29-11: el ÚLTIMO clip bajó 2 veces (idéntico, 2 s después) y quedó suelto en Downloads → se aparta; uno distinto queda
    (desc / "c3 (1).mp4").write_bytes(b"c" * 10)    # idéntico al c3 ya movido
    (desc / "c1 (1).mp4").write_bytes(b"otro")      # mismo id pero OTRO contenido: no se toca
    ap = FRP.apartar_duplicados(items, cola_dir, desc, bit, espera_estable=0.01) if hasattr(FRP, "apartar_duplicados") else None
    chk("mover: la copia idéntica de un id ya movido se aparta a _flow_rapido/_duplicados/",
        ap == ["c3"] and not (desc / "c3 (1).mp4").exists() and (cola_dir / "_flow_rapido" / "_duplicados" / "c3 (1).mp4").exists(), str(ap))
    chk("mover: una copia DISTINTA queda en Downloads", (desc / "c1 (1).mp4").exists())
    chk("mover: sigue 15 s tras el último (--cola-s 15 por defecto)", getattr(FRP, "COLA_S", None) == 15)
    t0 = time.time()
    r = FRP.ritmo_de([{"t_bajado": t0 + k * 20} for k in range(7)])   # 7 clips en 2 min
    chk("ritmo: 7 clips en 2 min = 3,5/min", r["por_min"] == 3.5, str(r))
    chk("verificar: duración fuera de ±0,6 s", "dura" in FRP.verificar(Path("x"), {"tipo": "video", "dur": 4.0}, probe=lambda p: (720, 1280, 8.0)))

print()
print("FALLAS:", fallas if fallas else "ninguna")
sys.exit(1 if fallas else 0)
