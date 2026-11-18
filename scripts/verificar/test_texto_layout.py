# -*- coding: utf-8 -*-
"""test_texto_layout.py — P12 TEXTO-LAYOUT (XCEPTION 17-11): TIPEO con cursor (S09), ESPACIADO / JUSTIFICADO (S10), TRACKING por
palabra (D11) y LÍNEA ACTIVA con historial difuminado (D09), en presets_texto (ASS / libass) y el tipeo en texto_pantalla (cartel).

    python -P scripts/verificar/test_texto_layout.py      (rc 0 = todo verde)

Forma copiada de test_entradas_texto.py (P1: chk + FALLAS, render libass en %TEMP%, GOLDEN contra la copia de antes ejecutada con su
`__file__` real). Spec del catálogo (§ D.2 P12): «Jardinero» → hoy 1 evento, esperado 9 + cursor. El tipeo SIGUE AL AUDIO (cada
palabra aparece cuando se dice, letras repartidas dentro de la palabra = forma de buscador_tipeado.py); sin voz que coincida (o cps
pedido) = cps de la tabla (entradas.json «tipeo», 15 car/s medido). GOLDEN: sin las claves nuevas, ASS / MP4 / PNG / JSON
BYTE-IGUALES a `scripts/presets/_viejos/presets_texto.antes-xc-p12-1711.py` y `_viejos/texto_pantalla.antes-xc-p12-1711.py`.
"""
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import types
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "scripts" / "presets"))
PT_VIEJO = REPO / "scripts" / "presets" / "_viejos" / "presets_texto.antes-xc-p12-1711.py"
TP = REPO / "texto_pantalla.py"
TP_VIEJO = REPO / "_viejos" / "texto_pantalla.antes-xc-p12-1711.py"
TMP = Path(tempfile.mkdtemp(prefix="test_layout_"))

FALLAS = []


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + ("" if ok else f"  ({info})"))
    if not ok:
        FALLAS.append(nombre)


def seg(c):
    h, m, s = c.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def partes(linea):
    """Dialogue → (inicio s, fin s, Name, texto). Format de presets_texto = 9 campos (sin MarginV): el texto es el 9.º."""
    f = linea.split(",", 8)
    return seg(f[1]), seg(f[2]), f[4], f[8]


def visible(texto):
    """Lo que se VE de un evento de tipeo: lo de antes del ocultado {\\1a&HFF&\\3a&HFF&\\4a&HFF&}, sin tags."""
    return re.sub(r"\{[^}]*\}", "", texto.split("{\\1a&HFF&\\3a&HFF&\\4a&HFF&}")[0])


from comun import entradas as EN  # noqa: E402
import presets_texto as PT  # noqa: E402

# ───────────────────────── 1. la tabla: «tipeo» en entradas.json (no es una curva de TEXTO de P1) ─────────────────────────
try:
    c = EN.curva("tipeo")
    chk("entradas.json «tipeo»: 2 cuadros por letra = 15 car/s, rango 12-30, cursor", c["cuadros"] == 2 and c["ms"] == 67
        and list(c["cps_rango"]) == [12, 30] and c["cursor_px_min"] == 2, c)
except Exception as e:  # noqa: BLE001
    chk("entradas.json tiene el tipo «tipeo»", False, repr(e))
chk("tipos('texto') sigue = los 5 de P1 (el tipeo no es una curva)", set(EN.tipos("texto")) == {"blur", "blur_lento", "sube_borde", "asienta",
                                                                                              "desliza_blur"}, EN.tipos("texto"))
chk("ENTRADAS: «tipeo» AL FINAL, lo de antes igual adelante", "tipeo" in PT.ENTRADAS and PT.ENTRADAS[:8] == (
    "corte", "fundido", "sube", "baja", "pop", "revela", "derecha", "izquierda") and PT.ENTRADAS[-1] == "tipeo", PT.ENTRADAS)
an = PT._anim_entrada({"tipo": "tipeo"})
chk("_anim_entrada(tipeo) → {'tipeo': cps 15 de la tabla, cursor}", isinstance(an.get("tipeo"), dict) and abs(an["tipeo"].get("cps", 0) - 15) < 1e-6
    and an["tipeo"].get("cursor") is True, an)
chk("_anim_entrada(tipeo, cps 50) se recorta al rango medido (30)", abs(PT._anim_entrada({"tipo": "tipeo", "cps": 50}).get("tipeo", {}).get("cps", 0) - 30) < 1e-6)

# ───────────────────────── 2. «Jardinero» (sin voz ligada = cps): 9 eventos + cursor ─────────────────────────
COL = "&HFFFFFF&"
FS = PT.fs_de_cap("anton", 80)
lj = PT.elemento("JARDINERO", "anton", FS, 540.0, 1000.0, 2, 1.0, 3.0, COL, PT._anim_entrada({"tipo": "tipeo"}), PT.LAYER0)
txt = [l for l in lj if "\\p1" not in l]
cur = [l for l in lj if "\\p1" in l]
chk("«JARDINERO» → 9 eventos de letra (hoy 1)", len(txt) == 9, len(txt))
chk("«JARDINERO» → cursor en cada estado (9 eventos de dibujo)", len(cur) == 9, len(cur))
chk("lo que se ve: J, JA, … JARDINERO", [visible(partes(l)[3]) for l in txt] == ["JARDINERO"[:k] for k in range(1, 10)],
    [visible(partes(l)[3]) for l in txt])
t_ini = [partes(l)[0] for l in txt]
chk("cps 15 desde t0: letra k a 1,00 + k/15 s (±1 cs)", all(abs(t - (1.0 + k / 15.0)) <= 0.011 for k, t in enumerate(t_ini)), t_ini)
lc = PT.elemento("JARDINERO", "anton", FS, 540.0, 1000.0, 2, 1.0, 3.0, COL, {"fade_ms": 0, "op0": 1.0, "mov_ms": 0, "sube": 0}, PT.LAYER0)
chk("el último estado = la MISMA línea quieta del corte (texto y tags)", txt[-1].split(",", 3)[3] == lc[-1].split(",", 3)[3],
    (txt[-1][-120:], lc[-1][-120:]))
chk("cursor: Name «cursor_tipeo» (los gates saltan \\p1)", all(partes(l)[2] == "cursor_tipeo" for l in cur), [partes(l)[2] for l in cur][:2])
l30 = [l for l in PT.elemento("JARDINERO", "anton", FS, 540.0, 1000.0, 2, 1.0, 3.0, COL, PT._anim_entrada({"tipo": "tipeo", "cps": 30}),
                              PT.LAYER0) if "\\p1" not in l]
chk("cps 30 pedido: 9 letras en 8/30 s", abs(partes(l30[-1])[0] - (1.0 + 8 / 30.0)) <= 0.011, partes(l30[-1])[0])
lsc = [l for l in PT.elemento("JARDINERO", "anton", FS, 540.0, 1000.0, 2, 1.0, 1.3, COL, PT._anim_entrada({"tipo": "tipeo"}), PT.LAYER0)
       if "\\p1" not in l]
chk("ventana corta (0,3 s): el tipeo se comprime y termina antes del fin", len(lsc) == 9 and partes(lsc[-1])[0] <= 1.3 - 0.04,
    [partes(l)[0] for l in lsc][-2:])

# ───────────────────────── 3. sigue al AUDIO (eventos de un tramo, forma buscador_tipeado) ─────────────────────────
W_A = [("Hoy", 0.30, 0.55), ("el", 0.80, 0.90), ("jardinero", 1.00, 1.60), ("del", 1.70, 1.85), ("bosque", 1.95, 2.50), ("vuelve.", 3.20, 3.60)]
WORDS_A = [{"text": w, "s": s, "e": e} for w, s, e in W_A]


def tramo(spec, words=WORDS_A, fin=4.0):
    tr = PT.resolver([json.loads(json.dumps(spec))], words)
    meta = []
    return PT.eventos(tr, words, None, fin, meta), meta


SP_A = {"preset": "cta_carteles", "desde": "el", "hasta": "bosque", "textos": ["el jardinero del bosque"], "entrada": {"tipo": "tipeo"}}
la, ma = tramo(SP_A)
ta = [l for l in la if "\\p1" not in l]
ini = {}
for l in ta:
    ini.setdefault(visible(partes(l)[3]), partes(l)[0])
# cta_carteles parte «el jardinero del bosque» en 2 renglones (2 elementos): cada uno tipea lo suyo con los tiempos de sus palabras
esp = {"e": 0.80, "el ": 0.90, "el j": 1.00, "el jardinero": 1.00 + 0.60 * (8 / 9) * 0.92,
       "d": 1.70, "del ": 1.85, "del b": 1.95, "del bosque": 1.95 + 0.55 * (5 / 6) * 0.92}
mal = {k: (ini.get(k), round(v, 3)) for k, v in esp.items() if ini.get(k) is None or abs(ini[k] - v) > 0.011}
chk("AUDIO: cada palabra entra cuando se dice; letras dentro de la palabra (0,92); el espacio al terminarla", not mal, mal)
chk("AUDIO: el renglón no aparece antes de su 1.ª palabra (cta_carteles adelanta 0,11 s sin tipeo)", ta and min(partes(l)[0] for l in ta) >= 0.80 - 1e-6,
    min([partes(l)[0] for l in ta] or [None]))
chk("meta: anim.tipeo + modo audio", ma and ma[0]["elementos"] and ma[0]["elementos"][0].get("tipeo", {}).get("modo") == "audio",
    ma and ma[0]["elementos"] and ma[0]["elementos"][0].get("tipeo"))
lb, mb = tramo(dict(SP_A, textos=["EL GUARDIÁN 2X1"], desde="el", hasta="bosque"))
tb = [l for l in lb if "\\p1" not in l]
chk("texto que NO se dice (otra palabra): cps de la tabla desde t0", tb and mb[0]["elementos"][0].get("tipeo", {}).get("modo") == "cps"
    and abs((partes(tb[1])[0] - partes(tb[0])[0]) - 1 / 15) <= 0.011, [partes(l)[0] for l in tb][:3])
lr, _ = tramo(dict(SP_A, entrada=None, renglones=[{"entrada": "tipeo"}]))
chk("renglones[].entrada «tipeo» (por renglón) también tipea", sum("\\p1" in l for l in lr) >= 10, len(lr))

# ───────────────────────── 4. libass: el cursor sigue a la letra y el renglón no se mueve ─────────────────────────
HDR = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
       "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
       "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
       + PT.ESTILO + "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text\n")
(TMP / "fonts").mkdir(exist_ok=True)
for f in ("Anton/Anton-Regular.ttf",):
    shutil.copy(REPO / "fonts" / f, TMP / "fonts")
for fam, rel, *_ in PT.FUENTES.values():
    shutil.copy(REPO / "fonts" / rel, TMP / "fonts")


def render(lineas, cuadros, nombre, dur=4.0):
    (TMP / f"{nombre}.ass").write_text(HDR + "\n".join(lineas) + "\n", encoding="utf-8")
    sel = "+".join(f"eq(n\\,{k})" for k in cuadros)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=30:d={dur}",
                        "-vf", f"ass={nombre}.ass:fontsdir=fonts,select='{sel}'", "-vsync", "0", f"{nombre}_%02d.png"],
                       cwd=TMP, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-400:])
        return {}
    return {k: np.asarray(Image.open(TMP / f"{nombre}_{i + 1:02d}.png").convert("L")).astype(np.float64) for i, k in enumerate(cuadros)}


def cols_tinta(L, thr=100):
    c = np.where((L > thr).any(0))[0]
    return (int(c[0]), int(c[-1])) if len(c) else (None, None)


fr = render(lj, (32, 39, 80), "tipeo")      # 1,067 s = «J» · 1,300 s = «JARDI» (1,333 ya es «JARDIN») · 2,67 s = quieto
if fr:
    # en «JARDI» el cursor (columna de tinta más a la derecha) queda pegado a la I y el borde izquierdo es el del renglón quieto
    x0_q, x1_q = cols_tinta(fr[80])
    x0_m, x1_m = cols_tinta(fr[39])
    w_jardi = PT.ancho("JARDI", "anton", FS)
    chk("libass: el renglón NO se mueve mientras tipea (mismo borde izquierdo)", None not in (x0_m, x0_q) and abs(x0_m - x0_q) <= 2, (x0_m, x0_q))
    chk("libass: cursor justo después de «JARDI» (±0,15 cap)", None not in (x1_m, x0_q) and abs(x1_m - (x0_q + w_jardi)) <= 0.15 * PT.cap_px("anton", FS) + 10,
        (x1_m, x0_q + w_jardi))
    filas = np.where(fr[39][:, x1_m - 1] > 100)[0] if x1_m else []
    cap = PT.cap_px("anton", FS)
    chk("libass: cursor de ascendente a descendente (≈1,35 cap)", len(filas) and 1.2 * cap <= filas[-1] - filas[0] + 1 <= 1.5 * cap,
        (len(filas) and filas[-1] - filas[0] + 1, cap))
    chk("libass: en «J» se ve ≈1 letra (tinta < 25 % del quieto)", fr[32].sum() < 0.25 * fr[80].sum(), round(fr[32].sum() / fr[80].sum(), 3))
else:
    chk("render libass del tipeo", False, "ffmpeg falló")

# ───────────────────────── 5. tracking por palabra · espaciado · justificado (claves del spec, por ancla textual) ─────────────────────────
FRASE = ("Meses antes de que el zumbido se instale del todo, el insomnio, la ansiedad y el aislamiento aparecen. "
         "Mentra los combina en un gotero sublingual. Hoy va 2x1 con envío gratis. Más de 5.000 personas ya lo usan. "
         "Entra directo a la sangre y te da apoyo constante todo el día.")
WORDS = [{"text": w, "s": round(0.1 + i * 0.31, 3), "e": round(0.1 + i * 0.31 + 0.26, 3)} for i, w in enumerate(FRASE.split())]
OUT_END = WORDS[-1]["e"] + 0.5
SP_T = {"preset": "cta_carteles", "desde": "Hoy va", "hasta": "envío gratis.", "textos": ["envío gratis"]}


def caja(spec):
    tr = PT.resolver([json.loads(json.dumps(spec))], WORDS)
    meta = []
    ls = PT.eventos(tr, WORDS, None, OUT_END, meta)
    return ls, meta[0]["elementos"]


l0, m0 = caja(SP_T)
l1, m1 = caja(dict(SP_T, palabras_tracking=[{"w": "gratis", "pct": 60}]))
fam, rel, capu, wa, wd, upem = PT.FUENTES[m0[0]["fuente"]]
em = m0[0]["fs"] * upem / (wa + wd)
px = em * 0.60
w0 = m0[0]["caja1080"][2] - m0[0]["caja1080"][0]
w1 = m1[0]["caja1080"][2] - m1[0]["caja1080"][0]
chk("tracking «gratis» 60 %: caja +5·(60 % del em) (convención tracking_pct de subs.py)", abs((w1 - w0) - 5 * px) <= 2, (w1 - w0, 5 * px))
chk("tracking: \\fsp sólo en la palabra pedida (no en «envío»)", any("{\\fsp" in l and "GRATI{\\fsp0}S" in l for l in l1)
    and not any("ENVÍ{\\fsp0}O" in l or "}ENVÍ{" in l for l in l1), [l[-80:] for l in l1][:2])
f0 = render(l0, (int(m0[0]["t0"] * 30) + 8,), "trk0", dur=OUT_END)
f1 = render(l1, (int(m1[0]["t0"] * 30) + 8,), "trk1", dur=OUT_END)
if f0 and f1:
    a0, b0 = cols_tinta(list(f0.values())[0])
    a1, b1 = cols_tinta(list(f1.values())[0])
    chk("libass: tracking ensancha la tinta lo mismo que la caja (±6 px)", None not in (a0, a1) and abs(((b1 - a1) - (b0 - a0)) - 5 * px) <= 6,
        (None if None in (a0, a1) else (b1 - a1) - (b0 - a0), 5 * px))
l2, m2 = caja(dict(SP_T, espaciado_palabras=3))
spw = PT.ancho(" ", m0[0]["fuente"], m0[0]["fs"])
w2 = m2[0]["caja1080"][2] - m2[0]["caja1080"][0]
chk("espaciado_palabras 3: el espacio mide ×3 (caja +2 espacios)", abs((w2 - w0) - 2 * spw) <= 1.5, (w2 - w0, 2 * spw))
l4, m4 = caja(dict(SP_T, espaciado_palabras=9))
w4 = m4[0]["caja1080"][2] - m4[0]["caja1080"][0]
chk("espaciado_palabras se recorta a ×4 (medido S10)", abs((w4 - w0) - 3 * spw) <= 1.5, (w4 - w0, 3 * spw))
l3, m3 = caja(dict(SP_T, justificar=True))
w3 = m3[0]["caja1080"][2] - m3[0]["caja1080"][0]
chk("justificar: caja = 90 % del ancho (972 px)", abs(w3 - 972) <= 1.5, w3)
f3 = render(l3, (int(m3[0]["t0"] * 30) + 8,), "just", dur=OUT_END)
if f3:
    a3, b3 = cols_tinta(list(f3.values())[0])
    chk("libass: justificado — 1.ª palabra en el borde izq., última en el der. (54-1026 ±14 px)", a3 is not None and abs(a3 - 54) <= 14
        and abs(b3 - 1026) <= 14, (a3, b3))
l5, m5 = caja(dict(SP_T, textos=["GRATIS"], justificar=True))
chk("justificar: un renglón de UNA palabra no se estira", abs((m5[0]["caja1080"][2] - m5[0]["caja1080"][0]) - PT.ancho("GRATIS", m5[0]["fuente"], m5[0]["fs"])) <= 1)

# ───────────────────────── 6. línea activa (D09): el renglón anterior queda difuminado ≈30 % + flecha en el activo ─────────────────────────
SP_L = {"preset": "lista_apilada", "desde": "el insomnio,", "hasta": "aislamiento aparecen.", "textos": ["INSOMNIO", "ANSIEDAD", "AISLAMIENTO"]}
lL0, mL0 = caja(SP_L)
lL, mL = caja(dict(SP_L, linea_activa=True))
t0s = [e["t0"] for e in mL]
chk("línea activa: mismos renglones y tiempos que sin ella (sólo se agrega)", [(e["texto"], e["t0"]) for e in mL] == [(e["texto"], e["t0"]) for e in mL0])
fl = [l for l in lL if partes(l)[2] == "flecha_linea_activa"]
chk("línea activa: una flecha por renglón, del t0 al t0 del siguiente", len(fl) == 3 and all(abs(partes(fl[i])[1] - t0s[i + 1]) <= 0.011 for i in range(2)),
    [(partes(l)[0], partes(l)[1]) for l in fl])
DIM = "\\1a" + PT._alfa(0.30)   # 30 % medido (ficha 17 R4) con el _alfa de la casa (= &HB2&)
chk("línea activa: los renglones anteriores pasan a 30 % + blur (\\t con \\bord0\\blur + \\1a 30 %)", sum(DIM in l and "\\bord0\\blur" in l for l in lL) >= 2)
k3 = int(round((t0s[2] + 0.4) * 30))
k1 = int(round((t0s[0] + 0.3) * 30))
fa = render(lL, (k1, k3), "activa", dur=OUT_END)
fz = render(lL0, (k1, k3), "activa0", dur=OUT_END)
if fa and fz:
    y0, y1 = mL[0]["caja1080"][1] - 30, mL[0]["caja1080"][3] + 30
    s_act, s_his = fz[k3][y0:y1, 300:].sum(), fa[k3][y0:y1, 300:].sum()
    chk("libass: el 1.er renglón, ya historial, se ve al 20-45 % (difuminado)", 0.2 < s_his / max(1, s_act) < 0.45, round(s_his / max(1, s_act), 3))
    xa = mL[2]["caja1080"][0]
    ya0, ya1 = mL[2]["caja1080"][1], mL[2]["caja1080"][3]
    izq = fa[k3][ya0:ya1, :max(1, xa - 4)]
    chk("libass: flecha a la izquierda del renglón activo", (izq > 100).sum() > 200, int((izq > 100).sum()))
else:
    chk("render libass de la línea activa", False, "ffmpeg falló")

# ───────────────────────── 7. GOLDEN presets_texto: sin las claves nuevas = byte-igual a la copia de antes de P12 ─────────────────────────


def cargar_viejo(ruta, real, nombre):
    m = types.ModuleType(nombre)
    m.__file__ = str(real)
    exec(compile(ruta.read_text(encoding="utf-8"), str(real), "exec"), m.__dict__)
    return m


CASOS = [
    {"preset": "hook_pregunta_apilada", "desde": "Meses antes", "hasta": "del todo,", "textos": ["Meses antes de que", "el zumbido", "SE INSTALE"]},
    {"preset": "keyword_dos_niveles", "desde": "el insomnio,", "hasta": "la ansiedad", "textos": ["el insomnio y", "ANSIEDAD"]},
    {"preset": "enumeracion_items", "desde": "el insomnio,", "hasta": "aislamiento aparecen."},
    {"preset": "nombre_producto", "desde": "Mentra los", "hasta": "gotero sublingual.", "textos": ["MENTRA", "GOTERO", "SUBLINGUAL"]},
    {"preset": "dos_carteles_escalonados", "desde": "Hoy va", "hasta": "envío gratis.", "textos": ["Hoy va", "2X1", "CON ENVÍO GRATIS"]},
    {"preset": "atributos", "desde": "Entra directo", "hasta": "todo el día.", "textos": ["Directo", "A LA SANGRE", "apoyo", "CONSTANTE"]},
    {"preset": "cifra_cruza_cortes", "desde": "Más de", "hasta": "personas."},
    {"preset": "palabra_fantasma", "desde": "se instale", "hasta": "del todo,"},
    {"preset": "coro_acumulado", "desde": "el insomnio,", "hasta": "aislamiento aparecen."},
    {"preset": "todos_repiten", "desde": "Mentra los", "hasta": "combina en", "textos": ["Mentra los combina"]},
    {"preset": "lista_apilada", "desde": "el insomnio,", "hasta": "aislamiento aparecen.", "textos": ["INSOMNIO", "ANSIEDAD", "AISLAMIENTO"]},
    {"preset": "cta_carteles", "desde": "Hoy va", "hasta": "envío gratis."},
]
VARIANTES = [{}, {"entrada": {"tipo": "fundido", "ms": 180}}, {"entrada": {"tipo": "sube"}}, {"entrada": {"tipo": "pop"}},
             {"entrada": {"tipo": "revela", "ms": 300}}, {"entrada": {"tipo": "derecha"}}, {"salida": {"tipo": "baja", "ms": 200}},
             {"lectura": True, "dy": 40, "sombra": 1.3}, {"palabras_color": [{"w": "insomnio", "color": "dorado"}, {"w": "gratis", "color": "#FF0000"}]},
             {"renglones": [{"entrada": "izq_der"}, {"entrada": {"tipo": "sube"}, "desfase": 300}]},
             {"entrada": {"tipo": "blur"}}, {"entrada": {"tipo": "asienta"}}, {"entrada": {"tipo": "desliza_blur"}},
             {"renglones": [{"entrada": "blur"}, {"entrada": "sube_borde", "desfase": 300}]}]


def eventos_de(mod, spec):
    try:
        tr = mod.resolver([json.loads(json.dumps(spec))], WORDS)
        meta = []
        return ("ok", mod.eventos(tr, WORDS, None, OUT_END, meta), json.dumps(meta, ensure_ascii=False, sort_keys=True, default=str))
    except BaseException as e:  # noqa: BLE001
        return ("error", type(e).__name__, str(e))


if not PT_VIEJO.exists():
    chk("golden presets: existe la copia de antes de P12", False, str(PT_VIEJO))
else:
    PTV = cargar_viejo(PT_VIEJO, REPO / "scripts" / "presets" / "presets_texto.py", "presets_texto_viejo_p12")
    n_ok = n_tot = n_lin = 0
    malos = []
    for caso in CASOS:
        for var in VARIANTES:
            sp = dict(caso, **var)
            a_, b_ = eventos_de(PTV, sp), eventos_de(PT, sp)
            n_tot += 1
            if a_ == b_:
                n_ok += 1
                n_lin += len(a_[1]) if a_[0] == "ok" else 0
            else:
                malos.append(f"{caso['preset']}+{list(var) or 'nada'}")
    chk(f"GOLDEN presets_texto: {n_tot} casos (preset × entradas viejas y de P1 / color / salida / renglones) byte-iguales ({n_lin} líneas ASS)",
        n_ok == n_tot and n_lin > 300, malos[:6])
    chk("ANTES: la copia de antes NO tipea (1 evento por renglón)", len(PTV.elemento("JARDINERO", "anton", FS, 540.0, 1000.0, 2, 1.0, 3.0, COL,
                                                                               PTV._anim_entrada({"tipo": "tipeo"}), PTV.LAYER0)) == 1)
    chk("ancho() fuera de un tramo = el de antes (los globales vuelven a None)", PT.ancho("ENVÍO GRATIS", "anton", FS) == PTV.ancho("ENVÍO GRATIS", "anton", FS))

# ───────────────────────── 8. texto_pantalla: --entrada tipeo (cartel SIN voz = cps de la tabla) + GOLDEN CLI ─────────────────────────
CORRER_VIEJO = ("import sys; v, real = sys.argv[1], sys.argv[2]; sys.argv = [real] + sys.argv[3:]; "
                "g = {'__name__': '__main__', '__file__': real}; "
                "exec(compile(open(v, encoding='utf-8').read(), real, 'exec'), g)")
TPD = TMP / "tp"
TPD.mkdir()
SRC = TMP / "src.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x6a7a5a:s=1080x1920:r=30:d=2",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(SRC)], check=True)
NUBE = ["--estilo", "sombra", "--sombra", "nube"]
BASE = ["ZUMBIDO", "--video", str(SRC), "--out-video", str(TPD / "o.mp4"), "--out", str(TPD / "o.png"), "--desde", "0.2",
        "--hasta", "1.8", "--y-manual", "500", "--sin-hueco", "--tapar-cabeza"]


def correr_tp(args, viejo=False):
    for p in TPD.iterdir():
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    cmd = ([sys.executable, "-P", "-c", CORRER_VIEJO, str(TP_VIEJO), str(TP)] if viejo else [sys.executable, "-P", str(TP)]) + args
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=TMP)
    arch = {str(p.relative_to(TPD)).replace("\\", "/"): p.read_bytes() for p in TPD.rglob("*") if p.is_file()}
    return r.returncode, arch, (r.stdout + r.stderr)[-700:]


def sin_listas(arch):
    return {k: v for k, v in arch.items() if not k.endswith("_lista.txt")}


GOLD = [("nube sin entrada", BASE + NUBE), ("nube --entrada blur", BASE + NUBE + ["--entrada", "blur"]),
        ("cartel sin entrada", BASE + ["--cartel"]), ("cartel --entrada sube --salida baja", BASE + ["--cartel", "--entrada", "sube", "--salida", "baja"]),
        ("cartel --entrada asienta", BASE + ["--cartel", "--entrada", "asienta"]),
        ("renglon --entrada pop", ["ZUMBIDO", "--estilo", "renglon", "--fs", "120", "--base-y", "700", "--desde", "0.2", "--hasta", "1.5",
                                   "--entrada", "pop", "--video", str(SRC), "--out-video", str(TPD / "r.mp4")])]
if not TP_VIEJO.exists():
    chk("golden texto_pantalla: existe la copia de antes de P12", False, str(TP_VIEJO))
else:
    for nom, args in GOLD:
        rv, av, lv = correr_tp(args, viejo=True)
        rn, an_, ln = correr_tp(args)
        av, an_ = sin_listas(av), sin_listas(an_)
        dif = sorted(k for k in set(av) | set(an_) if av.get(k) != an_.get(k))
        chk(f"GOLDEN texto_pantalla «{nom}»: rc {rv}/{rn}, {len(av)} archivos byte-iguales (MP4/PNG/JSON)",
            rv == rn == 0 and not dif and any(k.endswith(".mp4") for k in av), (dif[:4], lv[-200:], ln[-200:]))
    rv, _, lv = correr_tp(BASE + ["--cartel", "--entrada", "tipeo"], viejo=True)
    chk("ANTES: la copia de antes NO acepta --entrada tipeo (argparse)", rv != 0)


def rgba(arch, k):
    return np.asarray(Image.open(io.BytesIO(arch[k])).convert("RGBA")).astype(np.float64)


def lista(arch):
    k = next((k for k in arch if k.endswith("_tipeo_lista.txt")), None)
    if not k:
        return []
    out, f = [], None
    for ln in arch[k].decode("utf-8").splitlines():
        if ln.startswith("file "):
            f = Path(ln[6:-1]).name
        elif ln.startswith("duration "):
            out.append((f, float(ln.split()[1])))
    return out


TEXTO2 = ["JARDINERO DEL BOSQUE"] + BASE[1:]
rn, an_, ln = correr_tp(TEXTO2 + ["--cartel", "--entrada", "tipeo"])
li = lista(an_)
chk("texto_pantalla --entrada tipeo corre (cuadros de tipeo + quieto + lista)", rn == 0 and len(li) >= 3, (len(li), ln[-300:]))
if rn == 0 and li:
    n_car = len("JARDINERO DEL BOSQUE")
    t_tip = sum(d for f, d in li if "_est" not in f)
    chk("cartel tipeo: cps 15 de la tabla → 19 letras en ≈19/15 s (±1 cuadro)", abs(t_tip - (n_car - 1) / 15.0) <= 1 / 30.0 + 1e-6, round(t_tip, 3))
    A0 = rgba(an_, "_anim/" + li[0][0])
    A1 = rgba(an_, "_anim/" + next(f for f, _ in li if "_est" in f))
    r0 = A0[..., 3].sum() / A1[..., 3].sum()
    chk("cartel tipeo: el 1.er cuadro muestra ≈1 letra + cursor (tinta 2-15 % del quieto)", 0.02 < r0 < 0.15, round(r0, 3))
    P = rgba(an_, "o.png")
    chk("cartel tipeo: el quieto = el cartel seco + el cursor (la letra no cambia de lugar)", A1.shape == P.shape
        and float((np.abs(A1 - P).max(axis=2) > 8).mean()) < 0.02, A1.shape)
rn, an_, ln = correr_tp(TEXTO2 + ["--cartel", "--entrada", "tipeo", "--tipeo-cps", "30"])
li30 = lista(an_)
chk("--tipeo-cps 30: la mitad de tiempo", rn == 0 and li30 and abs(sum(d for f, d in li30 if "_est" not in f) - 19 / 30.0) <= 1 / 30.0 + 1e-6,
    (ln[-200:], sum(d for f, d in li30 if "_est" not in f) if li30 else None))
rn, an_, ln = correr_tp(TEXTO2 + NUBE + ["--entrada", "tipeo"])
li = lista(an_)
chk("texto_pantalla --entrada tipeo con NUBE corre", rn == 0 and "o.mp4" in an_ and li, ln[-300:])
if rn == 0 and li:
    A0 = rgba(an_, "_anim/" + li[0][0])
    A1 = rgba(an_, "_anim/" + next(f for f, _ in li if "_est" in f))
    h, w = A0.shape[:2]
    chk("cartel tipeo con nube: la nube acompaña a lo tipeado (mitad derecha del 1.er cuadro vacía)", A0[:, w // 2:, 3].sum() < 0.02 * A1[:, w // 2:, 3].sum(),
        round(A0[:, w // 2:, 3].sum() / max(1, A1[:, w // 2:, 3].sum()), 4))

shutil.rmtree(TMP, ignore_errors=True)
print()
print(f"{len(FALLAS)} FALLA(S)" if FALLAS else "TODO VERDE")
sys.exit(1 if FALLAS else 0)
