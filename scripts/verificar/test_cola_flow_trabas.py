# -*- coding: utf-8 -*-
"""test_cola_flow_trabas.py — las 6 trabas de Cola Flow de la semana 22-29/11 (FLOW-RAPIDO.md) + el ritmo por minuto (Leandro 29-11).

1. DUDOSO: frena los envíos nuevos sólo sus primeros `dudoso_tope_s` (300 s, regla «ninguna acción en Flow > 5 min»); después
   ocupa SÓLO su lugar. Sin pausa global. La corrida lo mira sola también con algo en vuelo cuando venció, y lo reenvía UNA vez.
2. RITMO POR MINUTO: tandas de 3 videos y 3 imágenes por minuto, 1-3 s entre envíos de la tanda, ≤ 6 videos en vuelo; la bajada
   no frena el envío siguiente. Las DOS copias de selectores.json iguales.
3. BAJADA 720p «Tamaño original»: ningún camino elige 1080p / 4K / reescalado; el rótulo del puente dice 720p; `rebajar-1080` no baja.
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
  vacia: rm(R, { inicio: 0, n: 0 }, ahora, 0, 1),
  misma: rm(R, { inicio: ahora - 5e3, n: 1 }, ahora, 1, 1),
  llena: rm(R, { inicio: ahora - 5e3, n: 4 }, ahora, 4, 1),
  minuto: rm(R, { inicio: ahora - 61e3, n: 4 }, ahora, 4, 1),
  tope: rm(R, { inicio: ahora - 61e3, n: 4 }, ahora, 7, 2),
  justo: rm(R, { inicio: ahora - 61e3, n: 4 }, ahora, 6, 2),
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
    chk("2 pasó el minuto: tanda nueva", rm["minuto"].get("sale") is True and rm["minuto"].get("nueva") is True, repr(rm["minuto"]))
    chk("2 tope ≤ 8 videos en vuelo (7 + 2 no sale)", rm["tope"].get("sale") is False, repr(rm["tope"]))
    chk("2 6 + 2 = 8 sí sale", rm["justo"].get("sale") is True, repr(rm["justo"]))
    chk("2 sin ritmo_minuto = como antes (sale)", rm["sin"].get("sale") is True, repr(rm["sin"]))
    chk("2 CF.tandaAnotar abre / suma / reabre", rm["anota1"] == {"inicio": 1e12, "n": 1} and rm["anota2"].get("n") == 2 and rm["anota3"] == {"inicio": 1e12, "n": 1},
        f"{rm['anota1']} {rm['anota2']} {rm['anota3']}")
RMc = X.get("ritmo_minuto") or {}
chk("2 ext.ritmo_minuto: videos 4 (estándar 29-11) · imágenes 3 · cada 60 s · pausa 1-3 s · ≤ 8 en vuelo",
    RMc.get("videos") == 4 and RMc.get("imagenes") == 3 and RMc.get("cada_s") == 60 and RMc.get("pausa_s") == [1, 3] and RMc.get("vuelo_max") == 8, repr(RMc))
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
chk("3 sin preferida 1080p en selectores", not X.get("descarga_video_preferida_regex"), repr(X.get("descarga_video_preferida_regex")))
chk("3 calidadDescarga usa CF.calidadBajada", re.search(r"function calidadDescarga\(d, esImagen, omni\) \{.+?CF\.calidadBajada", content, re.S) is not None, "")
chk("3 autonomia.lado_min = 720 (PIEZA COMPLETA con 720p)", (sel_ext.get("autonomia") or {}).get("lado_min") == 720, repr((sel_ext.get("autonomia") or {}).get("lado_min")))

spec = importlib.util.spec_from_file_location("puente_flow_t", FLOW / "puente_flow.py")
PF = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]]
try:
    spec.loader.exec_module(PF)
except SystemExit:
    pass
lc = PF.lineas_cuentas({"cuenta": "x", "cfg": {}, "cuentas": [{"email": "a@b"}]}) if hasattr(PF, "lineas_cuentas") else []
chk("3 el rótulo del puente dice «bajada 720p»", bool(lc) and "bajada 720p" in lc[0] and "1080" not in lc[0], lc[0] if lc else "")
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

print("\nOK" if not fallas else f"\nFALLAN {len(fallas)}")
sys.exit(1 if fallas else 0)
