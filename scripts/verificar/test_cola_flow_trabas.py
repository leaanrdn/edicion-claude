# -*- coding: utf-8 -*-
"""test_cola_flow_trabas.py — las 6 trabas de Cola Flow de la semana 22-29/11 (FLOW-RAPIDO.md) + el ritmo por minuto (Leandro 29-11).

1. DUDOSO: frena los envíos nuevos sólo sus primeros `dudoso_tope_s` (300 s, regla «ninguna acción en Flow > 5 min»); después
   ocupa SÓLO su lugar. Sin pausa global. La corrida lo mira sola también con algo en vuelo cuando venció, y lo reenvía UNA vez.
2. RITMO POR MINUTO: tandas de 4 videos y 3 imágenes por minuto, 1-3 s entre envíos de la tanda, ≤ 12 videos en vuelo; la tanda
   nueva sale con la anterior TERMINADA DE GENERAR (29-11; la bajada no la frena). Las DOS copias de selectores.json iguales.
3. BAJADA 1080p (29-11, pisa la 720p del 26-11): la preferida es la 1080p, nunca el 4K; sin ella, el original con aviso; el
   respaldo (CF.calidadBajada) nunca pasa de 720p; PIEZA COMPLETA con lado ≥ 1080; el rótulo del puente dice 1080p.
4. `cola --reemplazar` sin estado.json: lo que está en `flow/<id>.mp4` o en su `destino` se carga «en disco».
5. La ✕ del ingrediente: 2.ª ronda (hover en cada ingrediente) antes del error.
6. «actividad inusual» en UNA tarjeta = reintentar ese ítem y seguir (sin FRENO TOTAL ni BLOQUEO); el MCP no dice «se frena».
Funciones puras en comun.js (node) + puente_flow.py (import) + lecturas del código donde vive en content.js (DOM).
Uso: python scripts/verificar/test_cola_flow_trabas.py
"""
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
FLOW = EDIC / "scripts" / "flow"
EXT = FLOW / "extension-v2"
COMUN = EXT / "comun.js"
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det if not ok else "")
    if not ok:
        fallas.append(n)


sel_ext = json.loads((EXT / "selectores.json").read_text(encoding="utf-8"))
sel_raiz = json.loads((FLOW / "selectores.json").read_text(encoding="utf-8"))
sel_v2 = json.loads((EXT / "selectores-v2.json").read_text(encoding="utf-8"))
X = sel_ext.get("ext") or {}
T = sel_ext.get("tiempos") or {}
content = (EXT / "content.js").read_text(encoding="utf-8")
server = (FLOW / "mcp" / "server.mjs").read_text(encoding="utf-8")

# ---------------------------------------------------------------- node: funciones puras de comun.js
JS = r"""
const CF = require(process.argv[1]);
const X = JSON.parse(process.argv[2]);
const out = {};
const ahora = 1e12;
const df = CF.dudosoFrena;
out.df = df ? [
  df({ clic: 'x', clicMs: ahora - 60e3 }, ahora, 300),
  df({ clic: 'x', clicMs: ahora - 301e3 }, ahora, 300),
  df({ clic: 'x', clicMs: ahora - 10e3, llegada: 'y' }, ahora, 300),
  df({ clicMs: ahora - 10e3 }, ahora, 300),
  df({ clic: 'x', clicMs: ahora - 299e3 }, ahora),
  df({ clic: 'x' }, ahora, 300),
] : 'NO_EXISTE';
const rm = CF.ritmoMinuto;
const R = X.ritmo_minuto || {};
out.rm = rm ? {
  vacia: rm(R, { inicio: 0, n: 0 }, ahora, 0, 1, 'video', 0),
  misma: rm(R, { inicio: ahora - 5e3, n: 1 }, ahora, 1, 1, 'video', 1),
  llena: rm(R, { inicio: ahora - 5e3, n: 4 }, ahora, 4, 1, 'video', 4),
  minuto: rm(R, { inicio: ahora - 61e3, n: 4 }, ahora, 0, 1, 'video', 0),
  // 29-11 (2.º cambio) Leandro: la tanda siguiente sale apenas la anterior TERMINA DE GENERARSE (la bajada 1080p va en paralelo)
  minuto_sin_generar: rm(R, { inicio: ahora - 61e3, n: 4 }, ahora, 2, 1, 'video', 3),
  primera_sin_generar: rm(R, { inicio: 0, n: 0 }, ahora, 0, 1, 'video', 2),
  img_sin_generar: rm(R, { inicio: ahora - 61e3, n: 3 }, ahora, 0, 3, 'imagen', 1),
  tope: rm(R, { inicio: ahora - 5e3, n: 1 }, ahora, 11, 2, 'video', 1),
  justo: rm(R, { inicio: ahora - 5e3, n: 1 }, ahora, 10, 2, 'video', 1),
  sin: rm(null, { inicio: ahora, n: 9 }, ahora, 99, 1),
  anota1: CF.tandaAnotar ? CF.tandaAnotar({ inicio: 0, n: 0 }, ahora, R) : 'NO_EXISTE',
  anota2: CF.tandaAnotar ? CF.tandaAnotar({ inicio: ahora - 5e3, n: 1 }, ahora, R) : 'NO_EXISTE',
  anota3: CF.tandaAnotar ? CF.tandaAnotar({ inicio: ahora - 61e3, n: 3 }, ahora, R) : 'NO_EXISTE',
} : 'NO_EXISTE';
const cb = CF.calidadBajada;
const n = (a) => a.map(CF.norm);
out.cb = cb ? {
  veo: cb(n(['270p GIF animado', '720p Tamaño original', '1080p Resolución mejorada', '4K Reescalado · 50 créditos']), false, X),
  solo_reesc: cb(n(['1080p Reescalado', '4K Reescalado · 50 créditos']), false, X),
  orig360: cb(n(['270p GIF animado', '360p Tamaño original', '720p Resolución mejorada']), false, X),
  sust720: cb(n(['720p', '1080p']), false, X),
  solo1080: cb(n(['1080p']), false, X),
  alto_sin_rotulo: cb(n(['480p', '720p HD', '1080p Full HD']), false, X),
  mejorada720: cb(n(['720p Resolución mejorada']), false, X),
  imagen: cb(n(['1K', '2K']), true, X),
} : 'NO_EXISTE';
// (0.7.2.46) bajada 1080p EN PARALELO: la regla del vigía
const b8 = CF.bajada1080;
const ok = { estado: 'listo', ok: true, archivo: 'H1/p01-a1.mp4' };
out.b8 = b8 ? {
  espera: b8({ t0: ahora - 30e3, intento: 1 }, ahora, X),
  casi: b8({ t0: ahora - 269e3, intento: 1 }, ahora, X),
  vence: b8({ t0: ahora - 271e3, intento: 1 }, ahora, X),
  vence2: b8({ t0: ahora - 271e3, intento: 2 }, ahora, X),
  listo: b8({ t0: ahora - 60e3, intento: 1, bajada: ok }, ahora, X),
  recarga_listo_vencido: b8({ t0: ahora - 900e3, intento: 2, bajada: ok }, ahora, X),
  falla1: b8({ t0: ahora - 60e3, intento: 1, bajada: { estado: 'listo', ok: false, error: 'NETWORK' } }, ahora, X),
  falla2: b8({ t0: ahora - 60e3, intento: 2, bajada: { estado: 'listo', ok: false, error: 'NETWORK' } }, ahora, X),
  en_curso_vencido: b8({ t0: ahora - 280e3, intento: 1, bajada: { estado: 'en curso' } }, ahora, X),
  tope_cfg: b8({ t0: ahora - 100e3, intento: 1 }, ahora, { timeout_descarga_mejorada_s: 90 }),
} : 'NO_EXISTE';
console.log(JSON.stringify(out));
"""
p = subprocess.run(["node", "-e", JS, str(COMUN), json.dumps(X)], capture_output=True, text=True, encoding="utf-8")
try:
    r = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    r = {}
    chk("node corre comun.js", False, (p.stderr or p.stdout)[-400:])

# 1 · dudoso
df = r.get("df")
chk("1 CF.dudosoFrena existe", isinstance(df, list), repr(df))
if isinstance(df, list):
    chk("1 dudoso de 1 min frena", df[0] is True, repr(df))
    chk("1 dudoso de > 5 min YA NO frena (ocupa sólo su lugar)", df[1] is False, repr(df))
    chk("1 con llegada no es dudoso", df[2] is False, repr(df))
    chk("1 sin clic no es dudoso", df[3] is False, repr(df))
    chk("1 tope por defecto = 300 s", df[4] is True, repr(df))
    chk("1 sin clicMs (tras recarga) no frena para siempre", df[5] is False, repr(df))
m_hd = re.search(r"const hayDudoso = (.+)", content)
chk("1 hayDudoso usa CF.dudosoFrena (no frena por siempre)", bool(m_hd and "CF.dudosoFrena" in m_hd.group(1)), m_hd.group(1)[:160] if m_hd else "no está")
m_dud = re.search(r"async function dudoso\(item, campo, g, motivo, pausar\) \{(.+?)\n  \}", content, re.S)
chk("1 dudoso() no pausa la corrida (sólo con ext.dudoso_pausa true)", bool(m_dud and "X.dudoso_pausa === true" in m_dud.group(1)), "")
chk("1 la corrida mira sus dudosos vencidos aunque haya algo en vuelo", "dudososVencidos" in content and re.search(r"autoDudosos\(dudosos\)", content) is not None, "")
m_ad = re.search(r"async function autoDudosos\(dudosos\) \{(.+?)\n  \}", content, re.S)
chk("1 autoDudosos reenvía UNA vez (ext.dudoso_auto_reenvios)", bool(m_ad and "dudoso_auto_reenvios" in content and "dud_auto" in content), "")
chk("1 ext.dudoso_tope_s = 300 · dudoso_pausa false", X.get("dudoso_tope_s") == 300 and X.get("dudoso_pausa") is False, f"{X.get('dudoso_tope_s')} {X.get('dudoso_pausa')}")

# 2 · ritmo por minuto
rm = r.get("rm")
chk("2 CF.ritmoMinuto existe", isinstance(rm, dict), repr(rm))
if isinstance(rm, dict):
    chk("2 sin tanda: sale y abre tanda", rm["vacia"].get("sale") is True and rm["vacia"].get("nueva") is True, repr(rm["vacia"]))
    chk("2 2.º de la tanda: sale seguido (misma tanda)", rm["misma"].get("sale") is True and rm["misma"].get("nueva") is False, repr(rm["misma"]))
    chk("2 tanda de 4 llena: espera al minuto", rm["llena"].get("sale") is False and 50e3 <= (rm["llena"].get("espera_ms") or 0) <= 56e3, repr(rm["llena"]))
    chk("2 pasó el minuto y la anterior bajó: tanda nueva", rm["minuto"].get("sale") is True and rm["minuto"].get("nueva") is True, repr(rm["minuto"]))
    chk("2 (29-11) pasó el minuto con la anterior SIN TERMINAR DE GENERAR: no sale", rm["minuto_sin_generar"].get("sale") is False
        and rm["minuto_sin_generar"].get("generacion") is True, repr(rm["minuto_sin_generar"]))
    chk("2 (29-11) primera tanda con envíos viejos generándose (tras recargar): espera", rm["primera_sin_generar"].get("sale") is False, repr(rm["primera_sin_generar"]))
    chk("2 (29-11) imágenes: la tanda nueva espera a que la anterior termine de generar", rm["img_sin_generar"].get("sale") is False, repr(rm["img_sin_generar"]))
    chk("2 tope ≤ 12 videos en vuelo (= tanda 4 × a-roll ×3; 11 + 2 no sale)", rm["tope"].get("sale") is False, repr(rm["tope"]))
    chk("2 10 + 2 = 12 sí sale", rm["justo"].get("sale") is True, repr(rm["justo"]))
    chk("2 sin ritmo_minuto = como antes (sale)", rm["sin"].get("sale") is True, repr(rm["sin"]))
    chk("2 CF.tandaAnotar abre / suma / reabre", rm["anota1"] == {"inicio": 1e12, "n": 1} and rm["anota2"].get("n") == 2 and rm["anota3"] == {"inicio": 1e12, "n": 1},
        f"{rm['anota1']} {rm['anota2']} {rm['anota3']}")
RMc = X.get("ritmo_minuto") or {}
chk("2 ext.ritmo_minuto: videos 4 (estándar 29-11) · imágenes 3 · cada 60 s · pausa 1-3 s · ≤ 12 en vuelo · espera la GENERACIÓN (no la bajada)",
    RMc.get("videos") == 4 and RMc.get("imagenes") == 3 and RMc.get("cada_s") == 60 and RMc.get("pausa_s") == [1, 3] and RMc.get("vuelo_max") == 12
    and RMc.get("esperar_generacion") is True and "esperar_bajada" not in RMc, repr(RMc))
chk("2 (29-11) tandaTraba pasa lo SIN TERMINAR DE GENERAR de ese tipo a CF.ritmoMinuto",
    re.search(r"CF\.ritmoMinuto\(r, TANDA\[t\], Date\.now\(\), vuelo, copias, t, sinGenerar\(t\)\)", content) is not None, "")
AJ = ((sel_ext.get("sel") or sel_ext).get("ajustes") or {}) if isinstance(sel_ext.get("sel"), dict) else (sel_ext.get("ajustes") or {})
chk("2 (29-11) Cola Flow: imagen estándar Nano Banana 2.1 · «Medio» (Nivel de pensamiento, medido en vivo) en ajustes.textos",
    X.get("modelo_imagen") == "Nano Banana 2.1" and X.get("calidad_imagen") == "Medio" and "calidadImagen(item, nombre)" in content
    and {"Bajo", "Medio", "Alto"} <= set(AJ.get("textos") or []), f"{X.get('modelo_imagen')} · {X.get('calidad_imagen')} · {AJ.get('textos')}")
chk("2 imágenes de a 3 (a_la_vez_imagen y lote_imagenes)", X.get("a_la_vez_imagen") == 3 and X.get("lote_imagenes") == 3, f"{X.get('a_la_vez_imagen')} {X.get('lote_imagenes')}")
chk("2 pausa_entre_envios_s = [1, 3]", T.get("pausa_entre_envios_s") == [1, 3], repr(T.get("pausa_entre_envios_s")))
chk("2 las DOS copias de selectores.json iguales", sel_ext == sel_raiz, "extension-v2/selectores.json ≠ scripts/flow/selectores.json")
chk("2 enviar() usa la pausa corta de la tanda", re.search(r"const pz = azar\(RMIN\(\) \? RMIN\(\)\.pausa_s : CFG\.pausaEnvio\)", content) is not None, "")
chk("2 el envío se anota en su tanda al clic", "tandaAnotarTipo(" in content, "")
m_plan = re.search(r"  function plan\(\) \{(.+?)\n  \}\n", content, re.S)
chk("2 plan(): un envío listo sale ANTES que una bajada (ext.enviar_antes_de_bajar)",
    bool(m_plan and "enviar_antes_de_bajar" in m_plan.group(1) and "planEnvio()" in m_plan.group(1)), "")
chk("2 ext.enviar_antes_de_bajar true", X.get("enviar_antes_de_bajar") is True, repr(X.get("enviar_antes_de_bajar")))
chk("2 ritmo_minuto saca la pausa cada 15 videos (ritmoTraba)", re.search(r"CF\.ritmo\(RMIN\(\) \? \{ \.\.\.r, pausa_cada: null \} : r", content) is not None, "")

# 3 · bajada 720p
cb = r.get("cb")
chk("3 CF.calidadBajada existe", isinstance(cb, dict), repr(cb))
if isinstance(cb, dict):
    chk("3 menú de Veo Lite → «720p Tamaño original»", cb["veo"] == 1, repr(cb["veo"]))
    chk("3 sólo reescalados → ninguna (pausa; nunca 1080p/4K)", cb["solo_reesc"] == -1, repr(cb["solo_reesc"]))
    chk("3 original 360p → el original (no la 720p mejorada)", cb["orig360"] == 1, repr(cb["orig360"]))
    chk("3 «720p» suelto de sustituto", cb["sust720"] == 0, repr(cb["sust720"]))
    chk("3 sólo «1080p» → ninguna", cb["solo1080"] == -1, repr(cb["solo1080"]))
    chk("3 «la más alta» nunca pasa de 720p", cb["alto_sin_rotulo"] == 1, repr(cb["alto_sin_rotulo"]))
    chk("3 «720p Resolución mejorada» (reescala) no", cb["mejorada720"] == -1, repr(cb["mejorada720"]))
    chk("3 la imagen como antes (1K)", cb["imagen"] == 0, repr(cb["imagen"]))
# 29-11 (2.º cambio, Leandro; pisa «BAJAR en 720p» del 26-11): BAJADA ESTÁNDAR = 1080p (es «1080p Resolución mejorada», es-419
# «1080p Reescalado»), NUNCA el 4K; un Veo cuya 1080p cobra no se baja (pausa de ESE ítem); Omni con su costo autorizado sí
pref = X.get("descarga_video_preferida_regex") or ""
rxp = re.compile(pref, re.I) if pref else None
chk("3 (29-11) preferida = la 1080p (es y es-419) y nunca el 4K", bool(rxp) and all(rxp.search(t) for t in ("1080p resolucion mejorada", "1080p reescalado"))
    and not any(rxp.search(t) for t in ("4k reescalado · 50 creditos", "720p tamano original", "270p gif animado")), repr(pref))
chk("3 (29-11) sin 1080p → baja el original CON aviso (no pausa la corrida)", X.get("descarga_video_sin_preferida") == "original", repr(X.get("descarga_video_sin_preferida")))
chk("3 Omni: 1080p autorizada con costo 1-4", X.get("descarga_1080_omni_costo_autorizado") == [1, 2, 3, 4], repr(X.get("descarga_1080_omni_costo_autorizado")))
chk("3 calidadDescarga: la 1080p primero (preferida), CF.calidadBajada de respaldo", re.search(r"function calidadDescarga\(d, esImagen, omni(, sin1080)?\) \{.+?descarga_video_preferida_regex.+?CF\.calidadBajada", content, re.S) is not None, "")
chk("3 (29-11) autonomia.lado_min = 1080 (PIEZA COMPLETA con 1080p)", (sel_ext.get("autonomia") or {}).get("lado_min") == 1080, repr((sel_ext.get("autonomia") or {}).get("lado_min")))

spec = importlib.util.spec_from_file_location("puente_flow_t", FLOW / "puente_flow.py")
PF = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]]
try:
    spec.loader.exec_module(PF)
except SystemExit:
    pass
lc = PF.lineas_cuentas({"cuenta": "x", "cfg": {}, "cuentas": [{"email": "a@b"}]}) if hasattr(PF, "lineas_cuentas") else []
chk("3 (29-11) el rótulo del puente dice «bajada 1080p»", bool(lc) and "bajada 1080p" in lc[0] and "720p" not in lc[0], lc[0] if lc else "")
chk("3 `rebajar-1080` ya no baja nada (no lo encarga)", re.search(r"def cmd_rebajar\(a\) -> None:\n(?:    .*\n){0,6}?    sys\.exit\(", (FLOW / "puente_flow.py").read_text(encoding="utf-8")) is not None, "")

# 4 · cola --reemplazar: lo que ya está en disco
fn = getattr(PF, "en_disco_de", None)
chk("4 puente_flow.en_disco_de existe", callable(fn), "")
if callable(fn):
    with tempfile.TemporaryDirectory() as td:
        base = Path(td) / "H99"
        (base / "p01" / "flow").mkdir(parents=True)
        (base / "p01" / "_variantes").mkdir(parents=True)
        (base / "broll").mkdir(parents=True)
        (base / "p01" / "flow" / "p01-a1.mp4").write_bytes(b"x")
        (base / "p01" / "_variantes" / "p01-a2__v1.mp4").write_bytes(b"x")
        (base / "broll" / "p01-B1.mp4").write_bytes(b"x")
        items = [{"id": "p01-a1", "pieza": "p01"}, {"id": "p01-a2", "pieza": "p01"},
                 {"id": "p01-b1", "pieza": "p01", "destino": "Downloads/{T}/broll/p01-B1.mp4"},
                 {"id": "p01-a3", "pieza": "p01"}, {"id": "p01-a4", "pieza": "p01", "destino": "Downloads/{T}/aroll/p01-b4-{j}.mp4"}]
        d = fn(base, items, "")
        chk("4 flow/<id>.mp4 cuenta como en disco", "p01-a1" in d, repr(d))
        chk("4 _variantes/<id>__v*.mp4 sigue contando", "p01-a2" in d, repr(d))
        chk("4 su «destino» cuenta como en disco", "p01-b1" in d, repr(d))
        chk("4 lo que no está queda afuera", "p01-a3" not in d and "p01-a4" not in d, repr(d))
        # (29-11 tarde) copias en el destino: «{-j}» (b-roll ×2: 1.ª sin sufijo) y «{j}» (a-roll ×3) se expanden con las copias
        # del ítem (antes «{» en el destino = no se mira → cola --reemplazar REGENERABA el b-roll ×2 ya bajado; IMPREVISTOS 23/26-11)
        (base / "aroll").mkdir(parents=True)
        (base / "broll" / "p01-B5.mp4").write_bytes(b"x")
        (base / "broll" / "p01-B6-2.mp4").write_bytes(b"x")
        (base / "aroll" / "p01-b7-2.mp4").write_bytes(b"x")
        (base / "aroll" / "p01-b7-3.mp4").write_bytes(b"x")
        items2 = [{"id": "p01-B5", "pieza": "p01", "copias": 2, "destino": "Downloads/{T}/broll/p01-B5{-j}.mp4"},
                  {"id": "p01-B6", "pieza": "p01", "copias": 2, "destino": "Downloads/{T}/broll/p01-B6{-j}.mp4"},
                  {"id": "p01-b7", "pieza": "p01", "copias": 3, "destino": "Downloads/{T}/aroll/p01-b7-{j}.mp4"},
                  {"id": "p01-B8", "pieza": "p01", "copias": 2, "destino": "Downloads/{T}/broll/p01-B8{-j}.mp4"}]
        d2 = fn(base, items2, "")
        chk("4 destino {-j}: la copia 1 (sin sufijo) cuenta como en disco", d2.get("p01-B5") == ["Downloads/H99/broll/p01-B5.mp4"], repr(d2))
        chk("4 destino {-j}: la copia 2 sola («-2») cuenta como en disco", d2.get("p01-B6") == ["Downloads/H99/broll/p01-B6-2.mp4"], repr(d2))
        chk("4 destino {j} ×3: las copias 2 y 3 cuentan", d2.get("p01-b7") == ["Downloads/H99/aroll/p01-b7-2.mp4", "Downloads/H99/aroll/p01-b7-3.mp4"], repr(d2))
        chk("4 destino {-j} sin nada en disco queda afuera", "p01-B8" not in d2, repr(d2))
# nombres de copias: UNA definición en Python (cupos_flow.nombres_copias, gemela de CF.nombresCopias)
sys.path.insert(0, str(FLOW))
try:
    from cupos_flow import nombres_copias
except ImportError:
    nombres_copias = None
chk("4 cupos_flow.nombres_copias existe", callable(nombres_copias), "")
if callable(nombres_copias):
    chk("4 nombres_copias = CF.nombresCopias", (nombres_copias("b/ad2-B3{-j}.mp4", 2), nombres_copias("a/ad1-b2-{j}.mp4", 3),
        nombres_copias("x.mp4", 1), nombres_copias("x.mp4", 2)) == (["b/ad2-B3.mp4", "b/ad2-B3-2.mp4"],
        ["a/ad1-b2-1.mp4", "a/ad1-b2-2.mp4", "a/ad1-b2-3.mp4"], ["x.mp4"], None), "")
    _pf = (FLOW / "puente_flow.py").read_text(encoding="utf-8")
    _vb = (FLOW / "vigilar_bajadas.py").read_text(encoding="utf-8")
    chk("4 consumidores usan nombres_copias (puente_flow.en_disco_de · vigilar_bajadas.faltan)",
        "nombres_copias(" in _pf and "nombres_copias(" in _vb and 'if not d or "{" in d:' not in _pf, "")
src_pf = (FLOW / "puente_flow.py").read_text(encoding="utf-8")
m_cc = re.search(r"def cmd_cola\(a\) -> None:(.+?)\n\ndef ", src_pf, re.S)
chk("4 cmd_cola mira el disco también SIN --estado", bool(m_cc and "en_disco_de(" in m_cc.group(1) and not re.search(r"\n    if a\.estado:\n        ep = ", m_cc.group(1))), "")

# 5 · la ✕ del ingrediente
m_q = re.search(r"async function quitarChips\(\) \{(.+?)\n  \}", content, re.S)
chk("5 quitarChips: 2.ª ronda con hover en cada ingrediente antes del error", bool(m_q and "chip_quitar_rondas" in m_q.group(1) and "ingredientes()[(" in m_q.group(1)), "")

# 6 · actividad inusual en UNA tarjeta
m_bg = re.search(r"function bloqueoGolpe\(clase, tipo, envio, texto, s, itemId, otro\) \{(.+?)\n  \}", content, re.S)
chk("6 bloqueoGolpe: inusual de un envío nuestro = sin freno ni bloqueo (V.inusual_tarjeta_reintenta)",
    bool(m_bg and "inusual_tarjeta_reintenta" in m_bg.group(1)), "")
chk("6 selectores-v2: inusual_tarjeta_reintenta true", sel_v2.get("inusual_tarjeta_reintenta") is True, repr(sel_v2.get("inusual_tarjeta_reintenta")))
m_pi = re.search(r"async function porInusual\(item, campo, g, motivo, eran, extra, s, texto\) \{(.+?)\n  \}", content, re.S)
chk("6 porInusual cuenta el reintento (tope, nunca para siempre)", bool(m_pi and "reencolar(item, campo, g, motivo, eran, extra, notaBloq(B), 'actividad inusual', !!B)" in m_pi.group(1)), "")
chk("6 el MCP ya no dice «al 1.er actividad inusual se frena»", "al 1.er «actividad inusual» se frena" not in server, "")

# 7 · (0.7.2.46, Leandro 29-11) la 1080p se PIDE y se SUELTA: la corrida sigue enviando/eligiendo mientras Flow la reescala
b8 = r.get("b8")
chk("7 CF.bajada1080 existe", isinstance(b8, dict), repr(b8))
if isinstance(b8, dict):
    chk("7 recién pedida: esperar", b8["espera"] == "esperar" and b8["casi"] == "esperar", repr(b8))
    chk("7 vence a los 270 s: reintenta UNA vez", b8["vence"] == "reintentar", repr(b8))
    chk("7 vencida la 2.ª vez: baja 720p", b8["vence2"] == "bajar720", repr(b8))
    chk("7 el SW la tiene lista: listo", b8["listo"] == "listo", repr(b8))
    chk("7 recarga: lista en el SW aunque vencida → listo (no re-pide)", b8["recarga_listo_vencido"] == "listo", repr(b8))
    chk("7 descarga interrumpida: reintenta, después 720p", b8["falla1"] == "reintentar" and b8["falla2"] == "bajar720", repr(b8))
    chk("7 Chrome ya la está bajando al vencer: esperar (no se pide otra)", b8["en_curso_vencido"] == "esperar", repr(b8))
    chk("7 respeta ext.timeout_descarga_mejorada_s", b8["tope_cfg"] == "reintentar", repr(b8))
m_b = re.search(r"async function bajar\(o, nombre, [^)]*\) \{(.+?)\n  \}\n", content, re.S)
cb_ = m_b.group(1) if m_b else ""
chk("7 bajar() NO espera la 1080p dentro de esperar(", bool(m_b) and "timeout_descarga_mejorada_s" not in cb_ and "ponerB1080(" in cb_, "")
m_loop = re.search(r"const activos = gruposActivos\(\)[^\n]*\n\s*try \{[^\n]*\n\s*await vigia1080\(\);.{0,400}?const paso = plan\(\);", content, re.S)
chk("7 el vigía corre en cada vuelta ANTES de plan()", bool(m_loop), "")
m_pb = re.search(r"function pasoBajada\(\) \{(.+?)\n  \}", content, re.S)
chk("7 pasoBajada: con una 1080p viva no ofrece otra bajada de video", bool(m_pb and "libre1080(a)" in m_pb.group(1)), "")
m_dp = re.search(r"async function despejarPendientes\(nombre\) \{(.+?)\n  \}", content, re.S)
chk("7 despejarPendientes no olvida el nombre de la 1080p en vuelo", bool(m_dp and "B1080" in m_dp.group(1)), "")
chk("7 la lista no termina con una 1080p pendiente", re.search(r"if \(!B1080 && !vuelo\.length && !quedan\.length", content) is not None, "")
chk("7 al arrancar (recarga) lee la 1080p persistida", re.search(r"await leerB1080\(\)", content) is not None and "bajando1080" in content, "")
m_v = re.search(r"async function vigia1080\(\) \{(.+?)\n  \}", content, re.S)
chk("7 vigía: listo → anota con anotarVideo, sin re-pedir", bool(m_v and "CF.bajada1080(" in m_v.group(1) and "anotarVideo(" in m_v.group(1) and "pulsar(" not in m_v.group(1)), "")
m_bu = re.search(r"async function bajarUna\((.+?)\n  \}", content, re.S)
chk("7 el reintento re-pide con el MISMO nombre", bool(m_bu and "re ? re.nombre" in m_bu.group(1)), "")

# 8 · (29-11 tarde) la 1080p a re-pedir / bajar en 720p con su tarjeta FUERA de la grilla virtual (IMPREVISTOS 22/23-11)
m_bv = re.search(r"async function bajarVideos\(a\) \{(.+?)\n  \}", content, re.S)
m_rf = re.search(r"async function rebajarFuera\(a, s\) \{(.+?)\n  \}", content, re.S)
chk("8 bajarVideos: sin la tarjeta del re-pedido (ni ninguna, ni ÉSA entre otras) → rebajarFuera, no error ni «hecho» sin ella",
    bool(m_bv and "rebajarFuera(a, re)" in m_bv.group(1) and "lista.some((o) => (o.key || 'x') === re.k0)" in m_bv.group(1)), "")
chk("8 rebajarFuera: la búsqueda ACOTADA de siempre (desdeAbajo, nunca un bucle propio) y sólo por clave firme m:/u:",
    bool(m_rf and "desdeAbajo({ key: s.k0 }" in m_rf.group(1) and "/^[mu]:/" in m_rf.group(1) and "scrollTop" not in m_rf.group(1)), "")
chk("8 rebajarFuera: no aparece → ⚠, B1080 libre, LISTO SIN BAJAR (sin_bajar + error visible) y Aplazar('descarga') (sin regenerar)",
    bool(m_rf and "ponerB1080(null)" in m_rf.group(1) and "sin_bajar" in m_rf.group(1) and "throw new Aplazar('descarga')" in m_rf.group(1)
         and "estado: 'pendiente'" not in m_rf.group(1)), "")
chk("8 bajarVideos: el reintento de lo «sin bajar» olvida el pedido viejo y, al cerrar, limpia su ⚠",
    bool(m_bv and "p0.sin_bajar" in m_bv.group(1) and "sin_bajar: null, error: null" in m_bv.group(1)), "")
chk("8 desdeAbajo sigue con tope bajo (25 pasos / 30 s)", re.search(r"buscar_abajo_pasos\) \|\| 25", content) is not None and re.search(r"buscar_abajo_s\) \|\| 30", content) is not None, "")

# 9 · (29-11 tarde) submenú abierto de OTRA tarjeta (IMPREVISTOS 22-11 «leyó 1080p · 2 créditos en una que no cobra»)
m_bj = re.search(r"async function bajar\(o, nombre, esImagen, anotar, omni, par, sin1080\) \{(.+?)\n  \}", content, re.S)
chk("9 bajar(): ANTES de abrir «Más opciones» verifica que no quede ningún menú abierto (sinMenuAbierto)",
    bool(m_bj and "sinMenuAbierto(" in m_bj.group(1) and m_bj.group(1).index("sinMenuAbierto(") < m_bj.group(1).index("botonMenu(o)")), "")
m_sm = re.search(r"async function sinMenuAbierto\(nombre\) \{(.+?)\n  \}", content, re.S)
chk("9 sinMenuAbierto: Escape + fondo + verificación; si sigue abierto NO abre (error)",
    bool(m_sm and "escape()" in m_sm.group(1) and "cerrarFondo()" in m_sm.group(1) and "throw new Error" in m_sm.group(1)), "")

print("\nOK" if not fallas else f"\nFALLAN {len(fallas)}")
sys.exit(1 if fallas else 0)
