# -*- coding: utf-8 -*-
"""test_cableado_xc.py — CONSOLIDACIÓN XCEPTION (17-11): cada clave de `_edicion.json[adN]` entra sola por `python editar.py <T>`
en su paso (build → subs → cartel → fx), y SIN las claves editar.py arma EXACTAMENTE los mismos comandos que antes.

Forma copiada de test_editar_claves_xc.py (editar importado, `chk`, RESULTADO) + el golden contra la copia de antes cargada con
exec y el `__file__` real (= test_cartel_variantes). Todo en %TEMP%: tandas sintéticas (job + timeline + _edicion.json); nunca se
toca una pieza real ni se renderiza nada acá (los renders van en la prueba integral).

Secciones:
  A. GOLDEN: piezas SIN claves nuevas (plana, cartel, lista, rótulos+cartel, rótulos solos, post_fx a mano) → cmds_pieza de
     build/subs/cartel/fx IGUALES a `scripts/_viejos/editar.antes-xc-cableado-1711.py` (dry y el job de subs no-dry byte-igual).
  B. Por clave: zoom_palabra · letterbox (rota negro/blanco/desenfocado) · letterbox+zoom · dinamico_script · keywords (+ --quitar)
     · tachado/subrayado (ocultar_sub + marca_texto) · cartel_entrada (rota / explícita / `_por` / `--entrada` propia) · cartel_chat
     (en sitio al final de la cadena · sólo chat) · stickers/chips/collage/contador → post_fx --sincronizar-overlays + --aplicar.
  C. post_fx.sincronizar_overlays (idempotente, la mano no se toca, contador hasta = t0 del siguiente, sin claves → se van).
  D. anclas (fix 7) + tramos del contador.
  E. cartel_chat: la burbuja es un INSERT de mensaje (Leandro 17-11) → espacio_insert.decidir; sin persona → hueco de arriba.
  F. fix 4 ocultar_sub_huerfano cuenta los pasos visuales de post_fx (overlay_card) · G. fix 5 variedad_tanda lee `apertura` ·
  H. fix 8 subs.py: la x de una zona de 4 se limita para que el renglón entre en 0–1080.
  I–O (fix 9, fix 3, fix 6 y lo hallado en la prueba integral 17-11): textos_renglones · zoom_palabra seguir · parche_ventana enfoque
     · letterbox por tramo (choque_zoom, mv_zona del sub, tramo por palabras) · indent 1 · burbuja/insert vs sub pegado a la cabeza.
Uso: python -P scripts/verificar/test_cableado_xc.py [--sin-subs]   (exit 0 = VERDE)
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
import editar  # noqa: E402

sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
from comun import anclas as AN  # noqa: E402

fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, ("" if ok else str(d)[:400]))
    if not ok:
        fallas.append(n)


def viejo():
    src = (EDIC / "scripts" / "_viejos" / "editar.antes-xc-cableado-1711.py").read_text(encoding="utf-8")
    m = types.ModuleType("editar_viejo")
    m.__file__ = str(EDIC / "editar.py")
    exec(compile(src, str(EDIC / "editar.py"), "exec"), m.__dict__)
    return m


FRASE = ("Hace treinta años que me zumban los oídos de noche. Probé de todo y nada. "
         "Con Mentra a los sesenta días bajó y a los noventa casi no lo escucho.").split()
WORDS = [{"text": w, "s": round(0.5 + i * 0.35, 3), "e": round(0.8 + i * 0.35, 3), "take": 0} for i, w in enumerate(FRASE)]
TL = {"words": WORDS, "prefijo_s": 0.0, "out_end": 11.5}
TMP = Path(tempfile.mkdtemp(prefix="test_cableado_xc_"))


def tanda(nombre, ed, job_extra=None, master=()):
    T = TMP / nombre
    for ad in [k for k in ed if k != "_default"]:
        e = T / ad / "edit"
        e.mkdir(parents=True, exist_ok=True)
        (e / "job.json").write_text(json.dumps({"mv": 470, **((job_extra or {}).get(ad) or {})}, ensure_ascii=False), encoding="utf-8")
        (e / "timeline.json").write_text(json.dumps(TL, ensure_ascii=False), encoding="utf-8")
        if ad in master:
            (e / "master.ass").write_text("[Script Info]\n", encoding="utf-8")
    (T / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    return T


def cmds(mod, paso, T, ad, dry=True):
    cfg = mod.Cfg(T)
    return mod.cmds_pieza(paso, T, ad, cfg, {}, False, dry=dry)


def plano(cs):
    return [[str(x) for x in c] for c in (cs or [])]


def idx(cs, nombre):
    return next((i for i, c in enumerate(cs or []) if any(nombre in str(x) for x in c[:3])), -1)


def cmd_de(cs, nombre):
    i = idx(cs, nombre)
    return [str(x) for x in cs[i]] if i >= 0 else []


def sin_contraste(cs):
    """18-11 (HERRAMIENTA «sin rojo»): el paso subs mide el contraste antes del subs.py final (`qa_contraste_render --aplicar`)
    en TODA pieza que no sea ugc-dinámico/robles; no es una clave XC → el golden lo saca. Su test: test_sin_rojo_1811.py contraste."""
    return [c for c in (cs or []) if not (any(Path(str(x)).name == "qa_contraste_render.py" for x in c[:3]) and "--aplicar" in map(str, c))]


PASOS = ("build", "subs", "cartel", "fx")

# ───────────────────────────────────────── A. GOLDEN sin claves nuevas ─────────────────────────────────────────
print("── A. golden (sin claves nuevas: mismos comandos que la copia de antes)")
V = viejo()
ED_G = {"_default": {"pieza": "golden"},
        "ad1": {},
        "ad2": {"cartel": "TE ZUMBAN LOS OÍDOS", "cartel_opts": "--banda arriba --estilo blanca"},
        "ad3": {"cartel": [{"texto": "UNO", "opts": "--banda arriba"}, {"texto": "DOS", "opts": "--desde 3 --hasta 5 --banda abajo"}]},
        "ad4": {"cartel": "HOLA", "rotulos": [{"texto": "DÍA 0", "desde": 0, "hasta": 1.2, "y": 232}]},
        "ad5": {"rotulos": [{"texto": "DÍA 1", "desde": 0, "hasta": 1.2, "y": 232}]},
        "ad6": {"post_fx": [{"paso": "overlay_card", "imagen": "x.png", "desde": 1, "hasta": 2}], "apertura": "enfoque"}}
for ad in [k for k in ED_G if k != "_default"]:
    for paso in PASOS:
        TG = tanda(f"G-{ad}-{paso}", {k: v for k, v in ED_G.items() if k in ("_default", ad)})
        try:
            nv, vj = plano(sin_contraste(cmds(editar, paso, TG, ad))), plano(cmds(V, paso, TG, ad))
            chk(f"golden {ad} {paso}: mismos comandos que antes", nv == vj, f"\nNUEVO {nv}\nVIEJO {vj}")
        except Exception as e:  # noqa: BLE001
            chk(f"golden {ad} {paso}: corre", False, repr(e))
# subs NO dry: el job queda byte-igual (ocultar_sub de carteles, mv_zonas…)
for ad in ("ad1", "ad3"):
    T1 = tanda(f"GS1-{ad}", {k: v for k, v in ED_G.items() if k in ("_default", ad)})
    T2 = tanda(f"GS2-{ad}", {k: v for k, v in ED_G.items() if k in ("_default", ad)})
    try:
        cmds(editar, "subs", T1, ad, dry=False)
        cmds(V, "subs", T2, ad, dry=False)
        chk(f"golden {ad} subs no-dry: job.json byte-igual", (T1 / ad / "edit" / "job.json").read_bytes() == (T2 / ad / "edit" / "job.json").read_bytes())
    except Exception as e:  # noqa: BLE001
        chk(f"golden {ad} subs no-dry corre", False, repr(e))

# ───────────────────────────────────────── B. por clave ─────────────────────────────────────────
print("── B. claves")
ED_B = {
    "ad1": {"letterbox": "TREINTA AÑOS CON ZUMBIDO", "zoom_palabra": [{"por": "zumban"}]},
    "ad2": {"letterbox": {"cita": "DOS"}},
    "ad3": {"letterbox": {"cita": "TRES", "renglones": 1, "tramo": [1.0, 2.0]}, "zoom_palabra": [{"por": "zumban"}]},
    "ad4": {"zoom_palabra": [{"por": "zumban"}], "keywords": [{"por": "Mentra"}], "dinamico_script": [{"r2": "PROBÉ DE TODO", "por": "Probé de todo"}]},
    "ad5": {"dinamico_script": [{"r2": "NADA", "por": "nada"}]},
    "ad6": {"tachado": [{"texto": "PROBÉ DE TODO", "reemplazo": "PROBÁ MENTRA", "por": "Probé de todo"}],
            "subrayado": [{"texto": "a los sesenta días bajó", "subrayar": "bajó", "por": "bajó"}]},
    "ad7": {"cartel": "HOLA", "cartel_entrada": True},
    "ad8": {"cartel": [{"texto": "A", "opts": "--banda arriba"}, {"texto": "B", "opts": "--banda arriba --entrada blur_lento"},
                       {"texto": "C", "opts": "--desde 4 --hasta 5", "_por": "dinamico_script"}], "cartel_entrada": "asienta"},
    "ad9": {"cartel": "HOLA", "cartel_chat": [{"texto": "¿Te zumban?", "por": "zumban", "dura": 1.5}]},
    "ad10": {"cartel_chat": [{"texto": "¿Te zumban?", "desde": 1.0, "hasta": 2.5, "entrada": "desliza_blur"}]},
    "ad11": {"stickers": [{"emoji": "🔥", "por": "zumban"}], "chips": [{"texto": "30 AÑOS", "por": "treinta"}],
             "contador": {"valores": [30, 60, 90], "en_palabras": ["treinta", "sesenta", "noventa"], "animar": "rodar"}},
    "ad12": {},
}
TB = tanda("B", ED_B, job_extra={"ad5": {"palabras_estilo": [{"s": 1.0, "color": "amarillo", "_origen": "keywords_auto"}]}},
           master=("ad5",))


def B(paso, ad, dry=True):
    try:
        return cmds(editar, paso, TB, ad, dry)
    except Exception as e:  # noqa: BLE001
        chk(f"{ad} {paso} corre", False, repr(e))
        return []


# zoom_palabra: antes de reaplicar_tras_build (que aplica zooms.json), aunque zooms.json todavía no exista
cb = B("build", "ad4")
chk("zoom_palabra: entra en build", idx(cb, "zoom_palabra.py") >= 0, plano(cb))
chk("zoom_palabra: ANTES de reaplicar_tras_build", 0 <= idx(cb, "zoom_palabra.py") < idx(cb, "reaplicar_tras_build.py"), plano(cb))
# letterbox: 1x1, sin degradé, variante que rota y 2 renglones de titular
for ad, fondo, reng in (("ad1", "negro", "2"), ("ad2", "blanco", "2"), ("ad3", "desenfocado", "1")):
    c = cmd_de(B("build", ad), "letterbox.py")
    ok = c and all(x in c for x in ("--formato", "1x1", "--difuminado", "0", "--cita", "--fuente"))
    chk(f"letterbox {ad}: --formato 1x1 --difuminado 0 + cita + fuente", bool(ok), c)
    chk(f"letterbox {ad}: variante «{fondo}» (rota entre piezas)", c[c.index("--fondo") + 1] == fondo if "--fondo" in c else False, c)
    chk(f"letterbox {ad}: --cita-renglones {reng}", c[c.index("--cita-renglones") + 1] == reng if "--cita-renglones" in c else False, c)
cb1 = B("build", "ad1")
chk("letterbox + zoom_palabra: el zoom NO se corre (letterbox.py --zoom va dentro de la ventana)", idx(cb1, "zoom_palabra.py") < 0, plano(cb1))
chk("letterbox va DESPUÉS de todo lo del build (último)", idx(cb1, "letterbox.py") == len(cb1) - 1, plano(cb1))
cb3 = B("build", "ad3")
chk("letterbox con «tramo» + zoom_palabra: el zoom SÍ se corre (fuera de la ventana no hay choque) y el letterbox lleva --tramo",
    0 <= idx(cb3, "zoom_palabra.py") < idx(cb3, "letterbox.py") and "--tramo" in (cmd_de(cb3, "letterbox.py") or []), plano(cb3))
# subs: dinamico_script (sin master.ass → subs.py una vez antes) y keywords antes del subs.py del paso
cs4 = B("subs", "ad4")
i_tr, i_kw = idx(cs4, "textos_renglones.py"), idx(cs4, "keywords_auto.py")
i_subs = [i for i, c in enumerate(cs4) if str(c[1]).endswith("subs.py")]
chk("dinamico_script: textos_renglones --script --aplicar en subs", i_tr >= 0 and "--script" in cmd_de(cs4, "textos_renglones.py")
    and "--aplicar" in cmd_de(cs4, "textos_renglones.py"), plano(cs4))
chk("dinamico_script sin master.ass: subs.py corre ANTES (textos_renglones pide master.ass) y otra vez al final",
    len(i_subs) == 2 and i_subs[0] < i_tr < i_subs[1], plano(cs4))
chk("keywords: keywords_auto --segun-edicion --escribir DESPUÉS de textos_renglones y ANTES de subs.py",
    i_tr < i_kw < i_subs[-1] and "--segun-edicion" in cmd_de(cs4, "keywords_auto.py"), plano(cs4))
cs5 = B("subs", "ad5")
chk("dinamico_script con master.ass: subs.py una sola vez", sum(1 for c in cs5 if str(c[1]).endswith("subs.py")) == 1, plano(cs5))
chk("sin `keywords` y con palabras_estilo de keywords_auto en el job → keywords_auto --quitar", "--quitar" in cmd_de(cs5, "keywords_auto.py"), plano(cs5))
cs12 = sin_contraste(B("subs", "ad12"))
chk("sin claves: subs = [subs.py]", len(cs12) == 1 and str(cs12[0][1]).endswith("subs.py"), plano(cs12))
# tachado / subrayado: ocultar_sub (TEXTO DINÁMICO que reemplaza al sub) con la ventana de ocultar_sub_carteles
B("subs", "ad6", dry=False)
oc = json.loads((TB / "ad6" / "edit" / "job.json").read_text(encoding="utf-8")).get("ocultar_sub") or []
d_t, d_s = 4.0, 7.85
esp_t = [editar._inicio_oculto(d_t), round(d_t + 4.0 + editar.MARGEN_OCULTAR_SUB[1], 3)]
esp_s = [editar._inicio_oculto(d_s), round(d_s + 2.0 + editar.MARGEN_OCULTAR_SUB[1], 3)]
chk(f"tachado: ocultar_sub {esp_t} en el job", any(abs(a - esp_t[0]) < 1e-3 and abs(b - esp_t[1]) < 1e-3 for a, b in oc), oc)
chk(f"subrayado: ocultar_sub {esp_s} en el job", any(abs(a - esp_s[0]) < 1e-3 and abs(b - esp_s[1]) < 1e-3 for a, b in oc), oc)
B("subs", "ad6", dry=False)
oc2 = json.loads((TB / "ad6" / "edit" / "job.json").read_text(encoding="utf-8")).get("ocultar_sub") or []
chk("tachado/subrayado: ocultar_sub idempotente (2.ª corrida no duplica)", oc2 == oc, (oc, oc2))
cf6 = B("fx", "ad6")
mt = [plano([c])[0] for c in cf6 if "marca_texto.py" in str(c[1])]
chk("tachado + subrayado: 2 marca_texto ANTES de fx_pass", len(mt) == 2 and max(idx(cf6, "marca_texto.py"), 0) < idx(cf6, "fx_pass.py"), plano(cf6))
chk("tachado: --reemplazo y --desde de la ancla (4 s)", mt and "--reemplazo" in mt[0] and mt[0][mt[0].index("--desde") + 1] == "4", mt)
chk("fx con overlays: post_fx --sincronizar-overlays y --aplicar (sin clave post_fx)",
    0 <= idx(cf6, "post_fx.py") and any("--sincronizar-overlays" in c for c in plano(cf6)) and any("--aplicar" in c for c in plano(cf6) if "post_fx.py" in c[1]),
    plano(cf6))
# cartel_entrada
c7 = cmd_de(B("cartel", "ad7"), "texto_pantalla.py")
import claves_xc as _XCm  # noqa: E402
# 17-11 (prueba integral H77 ad1): «pop» sólo lo dibuja texto_pantalla con --estilo renglon o sombra+nube; el cartel ad7 es el
# estilo de siempre (blanca) → la rotación va entre las entradas que ESE cartel puede hacer (las 5 curvas). Antes: pop → rc 1.
esp7 = _XCm.rotar([e for e in _XCm.entradas_cartel() if e != "pop"], "ad7")
chk(f"cartel_entrada true: --entrada {esp7} (rota entre las que su estilo hace: pieza 7 → la {(7 - 1) % 5 + 1}.ª de 5, sin pop)",
    c7[-2:] == ["--entrada", esp7] and esp7 != "pop", c7)
_ro = ("rota", "ad1")
chk("rota + cartel blanca (H77 ad1 = la 1.ª): no le toca «pop» (texto_pantalla: «--entrada pop sólo vale con --estilo renglon…»)",
    _XCm.con_entrada(["x", "HOLA"], _XCm.entrada_cartel(types.SimpleNamespace(get=lambda f, k: True), "ad1"))[-1] != "pop")
chk("rota + cartel --estilo renglon: la 1.ª pieza SÍ lleva pop (las 6)",
    _XCm.con_entrada(["x", "HOLA", "--estilo", "renglon"], _XCm.entrada_cartel(types.SimpleNamespace(get=lambda f, k: True), "ad1"))[-2:]
    == ["--entrada", "pop"])
chk("rota + --estilo sombra --sombra nube: pop vale",
    _XCm.con_entrada(["x", "H", "--estilo", "sombra", "--sombra", "nube"], _XCm.entrada_cartel(types.SimpleNamespace(get=lambda f, k: "auto"), "ad1"))[-1] == "pop")
chk("explícita «pop» sobre un cartel blanca: pasa TAL CUAL (manda; el rojo claro lo da texto_pantalla, no se cambia en silencio)",
    _XCm.con_entrada(["x", "H"], _XCm.entrada_cartel(types.SimpleNamespace(get=lambda f, k: "pop"), "ad1"))[-2:] == ["--entrada", "pop"])
_tp = (EDIC / "texto_pantalla.py").read_text(encoding="utf-8")
chk("la regla copiada sigue igual en texto_pantalla (pop: renglon o sombra+nube)",
    'if a.entrada == "pop" and a.sombra == "nube" and a.estilo == "sombra":' in _tp
    and "--entrada pop sólo vale con --estilo renglon (cuadro-exacto) o con --estilo sombra --sombra nube" in _tp)
c8 = [plano([c])[0] for c in B("cartel", "ad8") if "texto_pantalla.py" in str(c[1])]
chk("cartel_entrada explícita en la lista: el 1.º lleva --entrada asienta", len(c8) == 3 and c8[0][-2:] == ["--entrada", "asienta"], c8)
chk("cartel_entrada: el que ya trae --entrada no se toca", len(c8) == 3 and c8[1].count("--entrada") == 1 and "blur_lento" in c8[1], c8)
chk("cartel_entrada: el de dinamico_script (`_por`) no se toca", len(c8) == 3 and "--entrada" not in c8[2], c8)
# cartel_chat
c9 = B("cartel", "ad9", dry=False)
ch9 = cmd_de(c9, "cartel_chat.py")
ft = str(TB / "ad9" / "edit" / "final_txt.mp4")
chk("cartel_chat: último eslabón del texto, EN SITIO sobre final_txt.mp4 (el sidecar final_txt.json del cartel queda)",
    ch9[2:4] == [ft, ft] and idx(c9, "cartel_chat.py") > idx(c9, "texto_pantalla.py"), plano(c9))
chk("cartel_chat: --estilo burbuja + items en edit/_cartel_chat.json", ch9[-2:] == ["--estilo", "burbuja"] and ch9[4].endswith("_cartel_chat.json"), ch9)
it9 = json.loads((TB / "ad9" / "edit" / "_cartel_chat.json").read_text(encoding="utf-8")) if (TB / "ad9" / "edit" / "_cartel_chat.json").exists() else []
chk("cartel_chat: «por» → desde = cuando se dice (zumban 2,25 s), hasta = desde + dura", it9 and it9[0]["desde"] == 2.25 and it9[0]["hasta"] == 3.75, it9)
c10 = B("cartel", "ad10", dry=False)
ch10 = cmd_de(c10, "cartel_chat.py")
chk("cartel_chat sin cartel ni rótulos: dibuja sobre la base y escribe final_txt.mp4", ch10 and ch10[3] == str(TB / "ad10" / "edit" / "final_txt.mp4")
    and ch10[2] != ch10[3], plano(c10))
(TB / "ad10" / "edit" / "final_txt.mp4").write_bytes(b"x")
cf10 = B("fx", "ad10")
chk("cartel_chat solo: fx parte de final_txt.mp4", cmd_de(cf10, "fx_pass.py")[2:3] == [str(TB / "ad10" / "edit" / "final_txt.mp4")], cmd_de(cf10, "fx_pass.py"))
# overlays
cf11 = B("fx", "ad11")
for s in ("emoji_sticker.py", "chip_pildora.py", "contador_placa.py"):
    chk(f"{s} antes de fx_pass", 0 <= idx(cf11, s) < idx(cf11, "fx_pass.py"), plano(cf11))
cc = cmd_de(cf11, "contador_placa.py")
chk("contador: --alfa, valores de la clave y en_palabras", "--alfa" in cc and cc[cc.index("--valores") + 1] == "30,60,90"
    and cc[cc.index("--en-palabras") + 1] == "treinta,sesenta,noventa", cc)
tr = cc[cc.index("--tramos") + 1].split(",") if "--tramos" in cc else []
chk("contador: tramos ≤ 2,2 s desde que se dice «treinta» (0,85 s)", tr and tr[0].startswith("0.85@")
    and all(float(b) - float(a) <= 2.2 + 1e-6 for a, b in (x.split("@") for x in tr)), tr)
cf12 = B("fx", "ad12")
chk("sin claves: fx sin post_fx", idx(cf12, "post_fx.py") < 0, plano(cf12))

# ───────────────────────────────────────── C. post_fx.sincronizar_overlays ─────────────────────────────────────────
print("── C. post_fx --sincronizar-overlays")
try:
    import post_fx as PF  # noqa: E402
    TC = tanda("C", {"ad1": {"stickers": [{"emoji": "🔥", "por": "zumban"}], "tachado": [{"texto": "X", "reemplazo": "Y", "por": "nada"}],
                             "contador": {"valores": [30, 60], "en_palabras": ["treinta", "sesenta"]},
                             "post_fx": [{"paso": "overlay_card", "imagen": "a_mano.png", "desde": 9, "hasta": 9.5}]}})
    E = TC / "ad1" / "edit"
    (E / "xc").mkdir()
    for f in ("a_mano.png", "s1.mov", "c1.mov", "xc/tachado-1.mov", "xc/contador-k1.mov", "xc/contador-k2.mov"):
        (E / f).write_bytes(b"x")                        # validar() de post_fx pide que la imagen/clip exista
    S1, C1, MANO = str(E / "s1.mov"), str(E / "c1.mov"), str(E / "a_mano.png")
    edj = json.loads((TC / "_edicion.json").read_text(encoding="utf-8"))
    edj["ad1"]["post_fx"][0]["imagen"] = MANO
    (TC / "_edicion.json").write_text(json.dumps(edj, ensure_ascii=False), encoding="utf-8")
    (E / "stickers.json").write_text(json.dumps([
        {"_por": "emoji_sticker", "post_fx": {"paso": "overlay_card", "imagen": S1, "desde": 2.25, "hasta": 3.4, "x": 10, "y": 20}},
        {"_por": "chip_pildora", "post_fx": {"paso": "overlay_card", "imagen": C1, "desde": 1, "hasta": 2, "x": 0, "y": 0}}]),
        encoding="utf-8")
    rel_t = os.path.relpath(E / "xc" / "tachado-1.mov", EDIC)    # marca_texto escribe la imagen RELATIVA a EdicionClaude
    (E / "xc" / "tachado-1.mov.json").write_text(json.dumps({"aplicar": {"post_fx": {"paso": "overlay_card", "imagen": rel_t,
                                                                                   "desde": 5.4, "hasta": 9.4, "x": 0, "y": 300}}}), encoding="utf-8")
    for k, t0 in ((1, 0.85), (2, 3.05)):
        (E / "xc" / f"contador-k{k}.mov.json").write_text(json.dumps({"pieza_t0": t0, "dur_mp4": 2.45}), encoding="utf-8")
    PF.sincronizar_overlays(TC, "ad1")
    pf = json.loads((TC / "_edicion.json").read_text(encoding="utf-8"))["ad1"]["post_fx"]
    xc = [p for p in pf if p.get("_origen") == "xc_overlays"]
    chk("sincronizar: la de a mano queda", any(p.get("imagen") == MANO for p in pf), pf)
    chk("sincronizar: sticker (clave presente) entra; chip (sin clave chips) no", any(p.get("imagen") == S1 for p in xc)
        and not any(p.get("imagen") == C1 for p in xc), xc)
    chk("sincronizar: tachado con la imagen ABSOLUTA", any(p.get("_de") == "tachado" and Path(p["imagen"]).is_absolute() for p in xc), xc)
    ck = sorted([p for p in xc if p.get("_de") == "contador"], key=lambda p: p["desde"])
    chk("sincronizar: contador k1 hasta = t0 de k2 (nunca dos cifras a la vez); k2 hasta = t0 + dur", len(ck) == 2 and ck[0]["hasta"] == 3.05
        and abs(ck[1]["hasta"] - 5.5) < 1e-6, ck)
    PF.sincronizar_overlays(TC, "ad1")
    pf2 = json.loads((TC / "_edicion.json").read_text(encoding="utf-8"))["ad1"]["post_fx"]
    chk("sincronizar: idempotente", pf2 == pf, (pf, pf2))
    edj = json.loads((TC / "_edicion.json").read_text(encoding="utf-8"))
    for k in ("stickers", "tachado", "contador"):
        edj["ad1"].pop(k)
    (TC / "_edicion.json").write_text(json.dumps(edj, ensure_ascii=False), encoding="utf-8")
    PF.sincronizar_overlays(TC, "ad1")
    pf3 = json.loads((TC / "_edicion.json").read_text(encoding="utf-8"))["ad1"]["post_fx"]
    chk("sincronizar: sin las claves, las de xc se van y la de a mano queda", pf3 == [p for p in pf if p.get("_origen") != "xc_overlays"], pf3)
    r = subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "componer" / "post_fx.py"), str(TC), "ad1", "--sincronizar-overlays"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    chk("post_fx.py --sincronizar-overlays (CLI) corre", r.returncode == 0, r.stdout + r.stderr)
except Exception as e:  # noqa: BLE001
    chk("post_fx.sincronizar_overlays existe y corre", False, repr(e))

# ───────────────────────────────────────── D. anclas + contador ─────────────────────────────────────────
print("── D. anclas (fix 7) + tramos del contador")
chk("anclas: «los#2» = la 2.ª ocurrencia", AN.tiempo(WORDS, "los#2") == (WORDS[18]["s"], WORDS[18]["e"]))
try:
    AN.tiempo(WORDS, "los")
    chk("anclas: «los» 3 veces sin #n → ERROR con las candidatas", False, "no cortó")
except AN.ErrorAncla as e:
    chk("anclas: «los» 3 veces sin #n → ERROR con las candidatas", "3 veces" in str(e), e)
try:
    AN.tiempo(WORDS, "zumbán fuerte")
    chk("anclas: texto que no se dice → ERROR con parecidas (nunca adivina)", False, "no cortó")
except AN.ErrorAncla as e:
    chk("anclas: texto que no se dice → ERROR con parecidas (nunca adivina)", "Parecidas" in str(e), e)
try:  # fix 7 · collage (P9b final, 17-11): consumidor DIRECTO de anclas.py, no de rebote vía emoji_sticker
    import collage_bordes as CB  # noqa: E402
    import anclas as _ANm  # noqa: E402  (el mismo módulo que importan zoom_palabra/emoji_sticker)
    _src_cb = Path(CB.__file__).read_text(encoding="utf-8")
    chk("anclas: collage_bordes importa anclas.py (AN) y usa SU resolver/partir_por/ErrorAncla, no los de emoji_sticker",
        getattr(CB, "AN", None) is _ANm and CB.ErrorAncla is _ANm.ErrorAncla
        and "ES.resolver(" not in _src_cb and "ES.partir_por(" not in _src_cb,
        (getattr(CB, "AN", None), "ES.resolver(" in _src_cb, "ES.partir_por(" in _src_cb))
    chk("anclas: zoom_palabra · emoji_sticker · collage_bordes = UNA sola clase ErrorAncla",
        CB.ES.ErrorAncla is CB.ZP.ErrorAncla is _ANm.ErrorAncla)
except Exception as e:  # noqa: BLE001
    chk("anclas: collage_bordes importable", False, repr(e))
trs = _XCm.tramos_contador([1.0, 3.0, 5.0], 1.0)
chk("tramos_contador: 1→6 s en 3 pedazos iguales ≤ 2,2 s, contiguos", len(trs) == 3 and trs[0][0] == 1.0 and trs[-1][1] == 6.0
    and all(abs((b - a) - 5 / 3) < 1e-2 for a, b in trs), trs)

# ───────────────────────────────────────── E. cartel_chat: burbuja = INSERT de mensaje ─────────────────────────────────────────
print("── E. cartel_chat burbuja = INSERT (regla de espacio_insert)")
try:
    import cartel_chat as CC  # noqa: E402
    import espacio_insert as EI  # noqa: E402
    import zonas as Z  # noqa: E402
    orig = (EI.medir_persona, EI.sub_en_tramo, EI.cartel_abajo, CC.TP.banda_cabeza)
    EI.medir_persona = lambda *a, **k: {"top": 420, "cuello": 980, "x0": 300, "x1": 780}
    EI.sub_en_tramo = lambda *a, **k: None
    EI.cartel_abajo = lambda *a, **k: None
    CC.TP.banda_cabeza = lambda *a, **k: (420, 760)
    y, cab, nota = CC.y_de_burbuja(str(TMP / "x.mp4"), {"desde": 1.0, "hasta": 2.0}, 200)
    esp, _ = Z.insert_pegado(420, 980, 200)
    chk(f"burbuja sin «y»: la pone espacio_insert (pegada, y={esp}), no el hueco de arriba del cartel", y == esp, (y, nota))
    y2, _, _ = CC.y_de_burbuja(str(TMP / "x.mp4"), {"desde": 1.0, "hasta": 2.0, "y": 100}, 200)
    chk("burbuja con «y» a mano: se respeta", y2 == 100, y2)
    y3, _, _ = CC.y_de_burbuja(str(TMP / "x.mp4"), {"desde": 1.0, "hasta": 2.0}, 200, colocar="cartel")
    chk("--colocar cartel: el hueco de arriba (lo de antes)", y3 == CC.y_burbuja(200, (420, 760)), y3)
    EI.medir_persona = lambda *a, **k: None
    y4, _, nota4 = CC.y_de_burbuja(str(TMP / "x.mp4"), {"desde": 1.0, "hasta": 2.0}, 200)
    chk("sin persona medida: hueco de arriba + aviso", y4 == CC.y_burbuja(200, (420, 760)) and "⚠" in nota4, (y4, nota4))
    EI.medir_persona, EI.sub_en_tramo, EI.cartel_abajo, CC.TP.banda_cabeza = orig
except Exception as e:  # noqa: BLE001
    chk("cartel_chat.y_de_burbuja existe", False, repr(e))
# en sitio (entrada == salida): lo que hace el cableado al final de la cadena del cartel
SRC = TMP / "chat.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x6a7a5a:s=1080x1920:r=30:d=1.5", "-f", "lavfi", "-i",
                "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(SRC)], check=True)
antes = SRC.stat().st_mtime_ns
it = TMP / "chat_items.json"
it.write_text(json.dumps([{"texto": "¿Te zumban?", "desde": 0.2, "hasta": 1.2}], ensure_ascii=False), encoding="utf-8")
r = subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "componer" / "cartel_chat.py"), str(SRC), str(SRC), str(it), "--estilo",
                    "burbuja", "--colocar", "cartel"], capture_output=True, text=True, encoding="utf-8", errors="replace")
chk("cartel_chat entrada == salida: escribe en sitio (temporal + reemplazo)", r.returncode == 0 and SRC.stat().st_mtime_ns != antes
    and SRC.stat().st_size > 10_000, (r.stdout + r.stderr)[-400:])

# ───────────────────────────────────────── F. fix 4: ocultar_sub_huerfano cuenta overlay_card ─────────────────────────────────────────
print("── F. fix 4 ocultar_sub_huerfano")
try:
    import ocultar_sub_huerfano as OSH  # noqa: E402
    TF = tanda("F", {"ad1": {"post_fx": [{"paso": "overlay_card", "imagen": "x.mov", "desde": 3.0, "hasta": 4.2},
                                         {"paso": "tinnitus", "t0": 6.0, "t1": 7.0}]}},
               job_extra={"ad1": {"ocultar_sub": [[2.97, 4.25], [6.0, 7.0]]}})
    oc_, hu = OSH.medir(TF, "ad1")
    chk("ocultar_sub tapado por un overlay_card de post_fx: NO es huérfano", [2.97, 4.25] not in [list(h) for h in hu], hu)
    chk("tinnitus (sonido) no justifica tapar el sub: sigue huérfano", (6.0, 7.0) in [tuple(h) for h in hu], hu)
    # prueba integral 17-11: en la etapa texto (antes de fx) el ocultar_sub de tachado/subrayado YA está en el job (paso subs) pero
    # su overlay_card recién se sincroniza en fx → la CLAVE misma es la dueña (ventana = claves_xc.ventanas_marca, la de editar).
    pm = {"tachado": [{"texto": "de todo", "reemplazo": "DE TODO", "por": "Probé"}],
          "subrayado": [{"texto": "casi no lo escucho", "subrayar": "escucho", "por": "casi", "dur": 1.5}]}
    TF2 = tanda("F2", {"ad1": pm})
    j2 = TF2 / "ad1" / "edit" / "job.json"
    editar.ocultar_sub_marcas(j2, TF2 / "ad1" / "edit", pm)
    oc2 = json.loads(j2.read_text(encoding="utf-8")).get("ocultar_sub") or []
    oc_, hu2 = OSH.medir(TF2, "ad1")
    chk("tachado/subrayado escriben 2 ventanas de ocultar_sub (paso subs)", len(oc2) == 2, oc2)
    chk("antes de fx (sin overlay_card): la clave tachado/subrayado es la dueña → NO huérfano", not hu2, hu2)
    TF3 = tanda("F3", {"ad1": {}}, job_extra={"ad1": {"ocultar_sub": oc2}})
    chk("las mismas ventanas SIN la clave siguen huérfanas", len(OSH.medir(TF3, "ad1")[1]) == 2, OSH.medir(TF3, "ad1"))
except Exception as e:  # noqa: BLE001
    chk("ocultar_sub_huerfano.medir corre", False, repr(e))


# ───────────────────────────────────────── P. contador = TEXTO DINÁMICO → reemplaza al sub (coordinador 17-11) ─────────────────────
# Prueba integral: «90 DÍAS» arriba + el sub «90 días» a la vez = doble lectura. Regla vigente: UNA sola lectura por tramo, el texto
# dinámico (animado) REEMPLAZA al sub → misma vía que tachado/subrayado (claves_xc.ventanas_marca → editar.ocultar_sub_marcas →
# job.ocultar_sub; ocultar_sub_huerfano lo toma como dueño). Ventana = la del overlay que pega fx: 1.er t0 → último t0 + su mp4
# (plano + cola de contador_placa, con el tope), la misma cuenta que `contador_placa.cuadros_pieza`.
print("── P. contador reemplaza al sub (una lectura por tramo)")
try:
    import ocultar_sub_huerfano as OSHp  # noqa: E402
    import contador_placa as CPp  # noqa: E402
    pc = {"contador": {"valores": [60, 90], "en_palabras": ["sesenta", "noventa"]}}
    TP_ = tanda("P", {"ad1": pc})
    jp = TP_ / "ad1" / "edit" / "job.json"
    _trs = _XCm.tramos_contador([WORDS[19]["s"], WORDS[25]["s"]], 1.0)
    _fin = _trs[-1][0] + CPp.cuadros_pieza(_trs[-1][1] - _trs[-1][0]) / CPp.FPS
    chk("contador_placa.cuadros_pieza = la cuenta de cada mp4 (plano + cola 0,25, tope)",
        CPp.cuadros_pieza(1.0) == int(round(1.25 * 30)) and CPp.cuadros_pieza(9.0) == int(round(CPp.TB.TOPE_BROLL_S * 30)),
        (CPp.cuadros_pieza(1.0), CPp.cuadros_pieza(9.0)))
    _vm = _XCm.ventanas_marca(TP_ / "ad1" / "edit", pc, lambda d: d, (0.0, 0.0, "s"))
    chk("ventanas_marca: el contador da UNA ventana [dice el 1.er valor, fin del último mp4]",
        len(_vm) == 1 and abs(_vm[0][0] - WORDS[19]["s"]) < 1e-6 and abs(_vm[0][1] - round(_fin, 3)) < 1e-6, (_vm, _fin))
    editar.ocultar_sub_marcas(jp, TP_ / "ad1" / "edit", pc)
    ocp = json.loads(jp.read_text(encoding="utf-8")).get("ocultar_sub") or []
    _esp_p = [editar._inicio_oculto(WORDS[19]["s"]), round(_fin + editar.MARGEN_OCULTAR_SUB[1], 3)]
    chk("paso subs: el contador escribe su ventana en job.ocultar_sub (fórmula de tachado/subrayado)",
        len(ocp) == 1 and all(abs(a_ - b_) < 1e-6 for a_, b_ in zip(ocp[0], _esp_p)), (ocp, _esp_p))
    chk("antes de fx (sin overlay_card): la clave contador es la dueña → NO huérfano", not OSHp.medir(TP_, "ad1")[1],
        OSHp.medir(TP_, "ad1"))
    TP2 = tanda("P2", {"ad1": {}}, job_extra={"ad1": {"ocultar_sub": ocp}})
    chk("la misma ventana SIN la clave sigue huérfana", len(OSHp.medir(TP2, "ad1")[1]) == 1, OSHp.medir(TP2, "ad1"))
    _vt = _XCm.ventanas_marca(TP_ / "ad1" / "edit", {"contador": {"valores": [90], "en_palabras": ["noventa"], "tramos": "2@3.5"}},
                              lambda d: d, (0.0, 0.0, "s"))
    chk("contador con «tramos» a mano: la ventana sale de esos tramos",
        _vt == [[2.0, round(2.0 + CPp.cuadros_pieza(1.5) / CPp.FPS, 3)]], _vt)
    chk("sin contador ni marcas: ventanas_marca = [] (golden)", _XCm.ventanas_marca(TP_ / "ad1" / "edit", {}, lambda d: d,
                                                                                    (0.0, 0.0, "s")) == [])
except Exception:  # noqa: BLE001
    import traceback
    chk("P contador una lectura: corre", False, traceback.format_exc()[-700:])

# ───────────────────────────────────────── G. fix 5: variedad_tanda.real_de_pieza lee `apertura` ─────────────────────────────────────────
print("── G. fix 5 variedad_tanda")
try:
    sys.path.insert(0, str(EDIC / "scripts" / "plan"))
    import variedad_tanda as VT  # noqa: E402
    TGv = tanda("Gv", {"ad1": {"apertura": "enfoque"}, "ad2": {"fx": "--every 0 --apertura corte_seco"}, "ad3": {}})
    ed = json.loads((TGv / "_edicion.json").read_text(encoding="utf-8"))
    r1 = VT.real_de_pieza(TGv, "ad1", ed, None)
    chk("real_de_pieza: `apertura: enfoque` → enfoque", r1["apertura"] == "enfoque", r1["apertura"])
    r2 = VT.real_de_pieza(TGv, "ad2", ed, None)
    chk("real_de_pieza: sin la clave, lo de antes (fx --apertura corte_seco)", r2["apertura"] == "corte_seco", r2["apertura"])
    ed["ad2"]["apertura"] = "whip"
    chk("real_de_pieza: la clave manda sobre el fx (editar.py la pone DESPUÉS: argparse, gana la última)",
        VT.real_de_pieza(TGv, "ad2", ed, None)["apertura"] == "whip")
except Exception as e:  # noqa: BLE001
    chk("variedad_tanda.real_de_pieza corre", False, repr(e))

# ───────────────────────────────────────── H. fix 8: subs.py clamp de la x ─────────────────────────────────────────
if "--sin-subs" not in sys.argv:
    print("── H. fix 8 subs.py x de mv_zonas")
    import numpy as np  # noqa: E402
    SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
    W8 = [("No", 0.30, 0.55), ("es", 0.60, 0.80), ("normal.", 0.85, 1.50)]
    ed8 = TMP / "H" / "edit"
    ed8.mkdir(parents=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=2", "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=mono", "-t", "2", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(ed8 / "av_nosubs.mp4")],
                   check=True)
    (ed8 / "timeline.json").write_text(json.dumps({"words": [{"text": w, "s": s, "e": e, "take": 0} for w, s, e in W8], "out_end": 2.0}),
                                       encoding="utf-8")

    def ass_x(xz):
        (ed8 / "job.json").write_text(json.dumps({"estilo": "poppins", "mv": 470, "mv_zonas": [[0, 2, 470, xz]]}), encoding="utf-8")
        r = subprocess.run([sys.executable, "-P", "-X", "utf8", str(SKILL / "subs.py"), str(ed8 / "job.json")], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", cwd=str(ed8), env=dict(os.environ, SUBS_SIN_QUEMAR="1", PYTHONIOENCODING="utf-8"))
        if r.returncode:
            return None, r.stdout + r.stderr
        e = lambda p: Path(p).as_posix().replace(":", "\\:")
        f = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=1.5", "-vf",
                            f"ass='{e(ed8 / 'master.ass')}':fontsdir='{e(ed8 / 'fonts')}',select='eq(n,36)'", "-vsync", "0", "-frames:v", "1",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        a = np.frombuffer(f, np.uint8).reshape(1920, 1080, 3).astype(int)
        cols = np.where(((a[..., 0] > 200) & (a[..., 1] > 200) & (a[..., 2] > 200)).any(0))[0]
        return cols, ""
    import re as _re

    def pos_x():
        m = _re.search(r"\\pos\((-?\d+),", (ed8 / "master.ass").read_text(encoding="utf-8"))
        return int(m.group(1)) if m else None
    cols_c, err = ass_x(540)
    a0 = (ed8 / "master.ass").read_bytes()
    chk("zona x=540 (entra): \\pos(540,…) sin cambio", b"\\pos(540," in a0, (a0[-300:], err[-300:]))
    w = int(cols_c.max() - cols_c.min() + 1) if cols_c is not None and len(cols_c) else 0
    cols, err = ass_x(1060)
    x = pos_x()
    chk(f"zona x=1060: la x baja para que el renglón (tinta {w} px) entre entero: x + ancho/2 ≤ 1080",
        x is not None and x < 1060 and x + w / 2 <= 1082 and cols is not None and len(cols) and cols.max() < 1080, (x, w, err[-300:]))
    cols, err = ass_x(20)
    x = pos_x()
    chk(f"zona x=20: la x sube para que el renglón entre entero (la tinta no se corta en 0)", x is not None and x > 20 and cols is not None
        and len(cols) and cols.min() > 0, (x, cols.min() if cols is not None and len(cols) else None, err[-300:]))
    # 2+ frases: el bucle de capas de sombra usaba `_txt` como variable y pisaba la función _txt() que mide `_anc_real` → la 2.ª frase
    # caía con «'str' object is not callable» (lo vio test_subs_opt_in; con una sola frase no se veía)
    (ed8 / "timeline.json").write_text(json.dumps({"words": [{"text": w, "s": s, "e": e, "take": 0} for w, s, e in
                                                             W8 + [("Pasa", 1.55, 1.70), ("seguido.", 1.72, 1.95)]], "out_end": 2.0}), encoding="utf-8")
    cols, err = ass_x(540)
    n_pos = len(_re.findall(r"\\pos\(540,", (ed8 / "master.ass").read_text(encoding="utf-8"))) if cols is not None else 0
    chk("2 frases: subs.py corre y dibuja las dos (el ancho real no choca con la variable de la sombra)", cols is not None and n_pos >= 2,
        (n_pos, err[-300:]))

# ───────────────────────────────────────── I. fix 9: textos_renglones ─────────────────────────────────────────
print("── I. fix 9 textos_renglones (ojos sin el cuadro de salida · cutaways full de split.json · altura del sub de master.ass)")
try:
    import textos_renglones as TRm  # noqa: E402
    # (a) el cuadro de SALIDA (n_out) ya no muestra el texto: la muestra de rasgos que arranca ahí (cutaway) no cuenta
    _L = {"ancho": 400, "ink_top": 400, "ink_bot": 470}
    _ojo_lejos, _ojo_encima = {"ojos": [380, 900, 700, 960]}, {"ojos": [380, 420, 700, 460]}
    _ras = {"paso_s": 0.5, "rasgos": [_ojo_lejos] * 6 + [_ojo_encima] * 4}     # muestra 6 = 3,0 s = la del cutaway
    _err = []
    TRm.cara_y_cuello(dict(_L), 435, lambda c_: dict(_L), 60, 90, (2.0, 3.0, "a-roll"), {}, _ras, [], _err)
    chk("textos (a): texto 2,0-3,0 s (sale en el cuadro 90) no choca con los ojos medidos a 3,0 s (ya es el cutaway)", not _err, _err)
    _err = []
    TRm.cara_y_cuello(dict(_L), 435, lambda c_: dict(_L), 60, 91, (2.0, 3.04, "a-roll"), {}, _ras, [], _err)
    chk("textos (a): si el texto sigue en el cuadro 90, la muestra de 3,0 s SÍ cuenta (ROJO por ojos)", bool(_err), _err)
    # (b) cutaways «full» de split.json = tramo b-roll (contiguos = un bloque), como los inserts de compose.json
    _ed9 = TMP / "t9" / "ad1" / "edit"
    _ed9.mkdir(parents=True)
    (_ed9 / "split.json").write_text(json.dumps({"costura_y": 1056, "planos": [
        {"t0": 1.0, "t1": 2.0, "modo": "full", "in": 0.0, "clip": "x.mp4"}, {"t0": 2.0, "t1": 3.0, "modo": "full", "in": 0.0, "clip": "y.mp4"},
        {"t0": 4.0, "t1": 5.0, "modo": "arriba", "in": 0.0, "clip": "z.mp4"}]}), encoding="utf-8")
    _trs, _nts = TRm.tramos_de(_ed9, {}, 6.0)
    chk("textos (b): split full 1-2 + 2-3 = UN tramo b-roll 1,0-3,0 (con aviso b-roll→b-roll); el split «arriba» sigue con la persona",
        (1.0, 3.0, "b-roll") in _trs and (4.0, 5.0, "a-roll") in _trs and any("b-roll→b-roll" in n for n in _nts), (_trs, _nts))
    # (c) la línea del sub = la del master.ass (subs.py la pega a cabeza+cuello sin escribir `mv`: H74 ad6 1130 vs 470 del job)
    _t9 = TMP / "t9"
    (_t9 / "_edicion.json").write_text(json.dumps({"ad1": {"textos": [{"r2": "PITIDO", "p2": "pitido"}]}}), encoding="utf-8")
    (_ed9 / "split.json").unlink()
    (_ed9 / "timeline.json").write_text(json.dumps({"out_end": 4.0, "words": [
        {"text": w, "s": s, "e": e} for w, s, e in (("Tengo", 0.1, 0.4), ("un", 0.45, 0.6), ("pitido", 0.65, 1.1), ("fuerte.", 1.15, 1.6))]}),
        encoding="utf-8")
    (_ed9 / "job.json").write_text(json.dumps({"type": "aroll", "sub": 134, "mv": 470}), encoding="utf-8")
    (_ed9 / "master.ass").write_text(
        "[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, "
        "Effect, Text\nDialogue: 0,0:00:00.10,0:00:01.60,Sub,,0,0,0,,{\\an2\\pos(540,1130)}TENGO UN PITIDO\n", encoding="utf-8")
    (_ed9 / "_rasgos_cara.json").write_text(json.dumps({"paso_s": 0.5, "rasgos": [{"ojos": [380, 300, 700, 340]}] * 9}), encoding="utf-8")
    (_ed9 / "_cabeza_cuello.json").write_text(json.dumps({"paso_s": 0.5, "cajas": [[[300, 150, 780, 700]]] * 9}), encoding="utf-8")
    _r9 = subprocess.run([sys.executable, "-P", "-X", "utf8", str(EDIC / "scripts" / "componer" / "textos_renglones.py"), str(_t9), "ad1"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(EDIC))
    _o9 = _r9.stdout + _r9.stderr
    chk("textos (c): la línea del sub sale del master.ass (yb=1130), no del `mv` 470 del job (yb=1450)", "sub yb=1130" in _o9, _o9[-600:])
except Exception as e:  # noqa: BLE001
    import traceback
    chk("fix 9 textos_renglones: corre", False, traceback.format_exc()[-600:])

# ───────────────────────────────────────── J. fix 3: zoom_palabra seguir ─────────────────────────────────────────
print("── J. fix 3 zoom_palabra seguir (#n en saltos_en · nada por reloj · techo 1,3 de zoom_tramos)")
try:
    import zoom_palabra as ZPm  # noqa: E402
    import re as _re3
    _A0 = types.SimpleNamespace(ancla=None)
    _SEGS = [(0.0, 30.0, "cobertura", "cobertura")]

    def _zp(ancla):
        """(nuevos, errores) de anclas_de + resolver; ErrorAncla de anclas_de → ([], [mensaje])."""
        try:
            an = ZPm.anclas_de(_A0, {"zoom_palabra": [ancla]})
        except ZPm.ErrorAncla as e:
            return [], [str(e)]
        return ZPm.resolver(an, WORDS, 30, _SEGS, [])
    _BASE = {"por": "Con Mentra", "tipo": "seguir", "f": 1.16, "dura": "frase"}
    _n, _e = _zp(dict(_BASE, saltos_en=[{"por": "los#2", "f": 1.2}]))
    chk("zoom seguir: saltos_en «los#2» = la 2.ª vez DENTRO del tramo (antes: «no está dentro»)", len(_n) == 1 and not _e, _e)
    _n, _e = _zp(dict(_BASE, saltos_en=[{"por": "los", "f": 1.2}]))
    chk("zoom seguir: saltos_en repetido en el tramo sin #n → ERROR con las candidatas (zoom_tramos cortaba recién en fx)",
        not _n and _e and "2 veces" in _e[0] and "los#n" in _e[0], (_n, _e))
    _n, _e = _zp(dict(_BASE, saltos_en=[{"por": "los#3", "f": 1.2}]))
    chk("zoom seguir: saltos_en «los#3» (está 2 veces) → ERROR", not _n and _e and "#3" in _e[0], (_n, _e))
    for _k in ("deriva", "saltos"):
        _n, _e = _zp(dict(_BASE, **{_k: 0.03 if _k == "deriva" else [1.0]}))
        chk(f"zoom seguir: «{_k}» (escala por RELOJ) → ERROR al anclar, no recién en zoom_tramos", not _n and _e and _k in _e[0], (_n, _e))
    _techo_zt = float(_re3.search(r"^TECHO_SEGUIR = ([\d.]+)", (EDIC / "scripts" / "componer" / "zoom_tramos.py").read_text(encoding="utf-8"),
                                  _re3.M).group(1))
    _n, _e = _zp(dict(_BASE, f=_techo_zt + 0.1))
    chk(f"zoom seguir: f {_techo_zt + 0.1:g} > techo {_techo_zt:g} de zoom_tramos → ERROR (antes F_SEGUIR dejaba hasta 2,0)",
        not _n and _e and "techo" in _e[0], (_n, _e))
    _n, _e = _zp(dict(_BASE, saltos_en=[{"por": "noventa", "f": _techo_zt + 0.05}]))
    chk("zoom seguir: escalón de saltos_en sobre el techo → ERROR", not _n and _e and "techo" in _e[0], (_n, _e))
    _n, _e = _zp(dict(_BASE, f=1.4, techo=1.5, saltos_en=[{"por": "noventa", "f": 1.5}]))
    chk("zoom seguir: con «techo» 1,5 explícito, f 1,4 y escalón 1,5 pasan (y techo viaja a zooms.json)",
        len(_n) == 1 and not _e and _n[0][0].get("techo") == 1.5, (_n, _e))
    _n, _e = _zp(dict(_BASE, f=_techo_zt))
    chk(f"zoom seguir: f = techo {_techo_zt:g} pasa", len(_n) == 1 and not _e, _e)
except Exception:  # noqa: BLE001
    import traceback
    chk("fix 3 zoom_palabra: corre", False, traceback.format_exc()[-600:])

# ───────────────────────────────────────── K. fix 6: parche_ventana con apertura enfoque ─────────────────────────────────────────
print("── K. fix 6 parche_ventana · apertura enfoque (fuera de sus cuadros = sólo la pasada de codificación, como whip)")
try:
    import parche_ventana as PV  # noqa: E402
    import fx_pass as FPm  # noqa: E402
    _nf = int(json.loads((EDIC / "scripts" / "comun" / "decisiones" / "aperturas.json").read_text(encoding="utf-8"))["tipos"]["enfoque"]["cuadros"])
    chk("parche_ventana reproduce la apertura «enfoque» (antes: NO SOPORTADO en cualquier ventana)",
        "enfoque" in getattr(PV, "APERTURAS_PARCHE", ()), getattr(PV, "APERTURAS_PARCHE", "sin APERTURAS_PARCHE"))
    _va = getattr(PV, "ventana_apertura", None)
    chk(f"enfoque: ventana desde el cuadro 0 y desde el {_nf - 1} → NO SOPORTADO (toca el focus-pull de {_nf} cuadros)",
        _va is not None and all(_va("enfoque", f)[1] and "enfoque" in _va("enfoque", f)[1] for f in (0, _nf - 1)))
    chk(f"enfoque: ventana desde el cuadro {_nf} → soportada, F0 igual", _va is not None and _va("enfoque", _nf) == (_nf, None))
    chk("whip: igual que antes (F0 3 → 0 · F0 8 queda) · agresiva/off: no toca F0",
        _va is not None and _va("whip", 3) == (0, None) and _va("whip", 8) == (8, None) and _va("agresiva", 0) == (0, None)
        and _va("off", 5) == (5, None))
    # la premisa del arreglo, medida: los cuadros ≥ nf salen del pre-paso enfoque IGUALES al render (con y sin base sin texto)
    _dK = TMP / "K"
    _dK.mkdir(parents=True, exist_ok=True)
    _rend, _base = _dK / "render.mkv", _dK / "base.mkv"
    _src = "testsrc2=s=540x960:r=30:d=1"
    for _o, _vf in ((_base, "format=yuv420p"), (_rend, "drawbox=x=120:y=600:w=300:h=80:color=white:t=fill,format=yuv420p")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", _src, "-vf", _vf, "-c:v", "ffv1", str(_o)], check=True)

    def _md5s(*args):
        r = subprocess.run(["ffmpeg", "-v", "error", *args, "-f", "framemd5", "-"], capture_output=True, text=True)
        return [ln.split(",")[-1].strip() for ln in r.stdout.splitlines() if ln and not ln.startswith("#")]
    _ref = _md5s("-i", str(_rend), "-vf", "format=yuv420p")
    for _con_base in (False, True):
        _ch = FPm.enfoque_chain(str(_base) if _con_base else None)[0]
        _ins = ["-i", str(_rend)] + (["-i", str(_base)] if _con_base else [])
        _got = _md5s(*_ins, "-filter_complex", _ch, "-map", "[v]")
        chk(f"pre-paso enfoque ({'con' if _con_base else 'sin'} base sin texto): cuadros ≥ {_nf} idénticos al render, los primeros no",
            len(_got) == len(_ref) == 30 and _got[_nf:] == _ref[_nf:] and _got[0] != _ref[0], (len(_got), len(_ref)))
except Exception:  # noqa: BLE001
    import traceback
    chk("fix 6 parche_ventana enfoque: corre", False, traceback.format_exc()[-600:])

# ───────────────────────────────────────── L. letterbox por TRAMO + zoom_palabra (hallado en la prueba integral 17-11) ───────
# editar.py corre zoom_tramos (reaplicar_tras_build) ANTES del letterbox: la base ya tiene el zoom (av_nosubs_sin_zoom.mp4) y
# letterbox.py la rechazaba siempre, aunque el letterbox fuera de un TRAMO y ningún zoom cayera adentro (H77 ad1: build en rojo).
print("── L. letterbox.choque_zoom: con --tramo sólo choca un zoom que cae DENTRO del tramo (fuera de él el cuadro pasa tal cual)")
try:
    import letterbox as LB  # noqa: E402
    _cz = getattr(LB, "choque_zoom", None)
    chk("letterbox.choque_zoom existe (la regla del choque en una función, no en main)", _cz is not None)
    _dL = TMP / "L" / "edit"
    _dL.mkdir(parents=True, exist_ok=True)

    def _zl(zs):
        (_dL / "zooms.json").write_text(json.dumps(zs), encoding="utf-8")
    if _cz is not None:
        chk("sin zoom aplicado → nunca choca", _cz(_dL, None, False) is None and _cz(_dL, [41.2, 43.9], False) is None)
        (_dL / "av_nosubs_sin_zoom.mp4").write_bytes(b"x")
        _zl([{"t0": 5.3, "t1": 5.97, "f": 1.12}, {"t0": 36.07, "t1": 36.73, "f": 1.12}])
        chk("letterbox de TODA la pieza sobre una base con zoom (1.ª corrida) → ERROR como antes",
            bool(_cz(_dL, None, False)) and "--zoom" in _cz(_dL, None, False))
        chk("letterbox de toda la pieza re-corrido (ya hay preletterbox) → como antes, no frena", _cz(_dL, None, True) is None)
        chk("letterbox por TRAMO [41.2, 43.9] con los zooms fuera (5,3 · 36,1) → no choca (H77 ad1)", _cz(_dL, [41.2, 43.9], False) is None)
        _zl([{"t0": 42.0, "t1": 42.6, "f": 1.12, "por": "solo"}])
        _m = _cz(_dL, [41.2, 43.9], False)
        chk("zoom DENTRO del tramo → ERROR (se agrandaría 2 veces: va con letterbox.py --zoom)", bool(_m) and "--zoom" in _m and "solo" in _m, _m)
        chk("… también en una re-corrida (ya hay preletterbox)", bool(_cz(_dL, [41.2, 43.9], True)))
        _zl([{"t0": 30.0, "t1": 31.0, "f": 1.1, "mantener": True}])
        chk("progresivo «mantener» sin t_fin (= hasta el final) que arranca antes del tramo → choca", bool(_cz(_dL, [41.2, 43.9], False)))
        _zl([{"t0": 30.0, "t1": 31.0, "f": 1.1, "mantener": True, "t_fin": 40.0}])
        chk("«mantener» con t_fin antes del tramo → no choca", _cz(_dL, [41.2, 43.9], False) is None)
        _zl([{"tipo": "seguir", "por": "acelera", "f": 1.16}])
        chk("zoom sin t0/t1 resueltos (no se sabe dónde cae) → choca (nunca adivina)", bool(_cz(_dL, [41.2, 43.9], False)))
        _zl({"tramos": [{"t0": 42.0, "t1": 42.5}]})
        chk("zooms.json en otra forma (no lista) → choca, no se adivina", bool(_cz(_dL, [41.2, 43.9], False)))
    import claves_xc as CXl  # noqa: E402
    _ed = TMP / "L2" / "edit"
    _ed.mkdir(parents=True, exist_ok=True)
    import io
    import contextlib
    _buf = io.StringIO()
    with contextlib.redirect_stdout(_buf):
        _c = CXl.zoom_palabra(_ed, {"zoom_palabra": [{"por": "cintura"}], "letterbox": {"cita": "X", "tramo": [41.2, 43.9]}})
    chk("claves_xc con letterbox por tramo: zoom_palabra corre y el aviso nombra el ERROR de letterbox (no «se agranda 2 veces»)",
        len(_c) == 1 and "2 veces" not in _buf.getvalue() and "ERROR" in _buf.getvalue(), _buf.getvalue())
except Exception:  # noqa: BLE001
    import traceback
    chk("L letterbox + zoom: corre", False, traceback.format_exc()[-600:])

# ───────────────────────────────────────── M. textos_renglones --aplicar con _edicion.json de indent 1 (prueba integral 17-11) ─
# reemplazar_cartel / _cartel_a_lista buscaban la pieza con EXACTAMENTE 2 espacios (`^  "ad1": {`); H73–H77 tienen indent 1 →
# «ad1 no está en _edicion.json» y dinamico_script (y el modo textos) no se podían aplicar en ninguna tanda reciente.
print("── M. textos_renglones.reemplazar_cartel con cualquier indentación (H73–H77 = indent 1)")
try:
    import textos_renglones as TRm  # noqa: E402
    _base = {"_default": {"estilo": "x", "hook_de": {"ad1": {"no": "tocar"}}}, "ad1": {"guion": "g", "cartel": "VIEJO"},
             "ad2": {"cartel": [{"texto": "B"}]}}
    _nuevo = [{"texto": "NUEVO", "opts": "--desde 1 --hasta 2", "_por": "dinamico_script"}]
    for _ind in (2, 1, 4):
        _t = json.dumps(_base, ensure_ascii=False, indent=_ind)
        try:
            _r = TRm.reemplazar_cartel(TRm._cartel_a_lista(_t, "ad1"), "ad1", _nuevo)
            _j = json.loads(_r)
            chk(f"indent {_ind}: el cartel de ad1 se reemplaza y lo demás queda igual (ni el «ad1» anidado de _default)",
                _j["ad1"]["cartel"] == _nuevo and _j["ad1"]["guion"] == "g" and _j["_default"] == _base["_default"]
                and _j["ad2"] == _base["ad2"], _r[:300])
        except SystemExit as e:
            chk(f"indent {_ind}: el cartel de ad1 se reemplaza y lo demás queda igual (ni el «ad1» anidado de _default)", False, e)
    _t2 = json.dumps(_base, ensure_ascii=False, indent=2)
    chk("indent 2 (el de prellenar): salida byte-igual a la de antes del arreglo",
        TRm.reemplazar_cartel(_t2, "ad2", _nuevo) == _t2.replace('"cartel": [\n      {\n        "texto": "B"\n      }\n    ]',
                                                                  '"cartel": [\n      ' + json.dumps(_nuevo[0], ensure_ascii=False) + "]"))
    try:
        TRm.reemplazar_cartel(json.dumps(_base, indent=1), "ad9", _nuevo)
        chk("pieza que no está → sale con «no está en _edicion.json»", False, "no salió")
    except SystemExit as e:
        chk("pieza que no está → sale con «no está en _edicion.json»", "no está" in str(e), e)
except Exception:  # noqa: BLE001
    import traceback
    chk("M textos_renglones indent: corre", False, traceback.format_exc()[-600:])

# ───────────────────────────────────────── N. letterbox por tramo: el sub va arriba del borde de abajo de la ventana (prueba integral) ─
# H77 ad1 17-11: en el tramo letterbox el a-roll baja (ventana 420–1500) y el sub seguía con la altura medida en cuadro completo
# (mv 969 → y≈844-926) ENCIMA de la cara → texto_vs_cara_final ROJO. Regla (FOUNDER § LETTERBOX 25-10): sub PEGADO arriba del
# borde de abajo de la ventana, nunca en el piso de la barra. La altura la da letterbox.mv_sub; editar la suma como mv_zona.
print("── N. letterbox por tramo → mv_zona del sub dentro de la ventana")
try:
    import letterbox as LBn  # noqa: E402
    import claves_xc as CXn  # noqa: E402
    _info = {"tramo": [41.2, 43.9], "ventana_y": 420, "ventana_alto": 1080, "difuminado": 0}
    _mv = LBn.mv_sub(_info)
    chk("letterbox.mv_sub 1x1: el ancla del sub queda dentro de la ventana, pegada al borde de abajo (1500)",
        1500 - 40 <= 1920 - _mv <= 1500, _mv)
    chk("letterbox.mv_sub clásico (difuminado 130): por encima del difuminado",
        1920 - LBn.mv_sub({"ventana_y": 430, "ventana_alto": 1100, "difuminado": 130}) <= 1530 - 130, None)
    TN = tanda("N", {"ad1": {"letterbox": {"cita": "NO TE ACELERA", "tramo": [41.2, 43.9]}}, "ad2": {}},
               job_extra={"ad1": {"mv_zonas": [[0.0, 44.81, 969], [44.81, 46.05, 955]]}})
    (TN / "ad1" / "edit" / "_letterbox.json").write_text(json.dumps(_info), encoding="utf-8")
    (TN / "ad2" / "edit" / "_letterbox.json").write_text(json.dumps(_info), encoding="utf-8")   # json viejo sin la clave
    chk("claves_xc.mv_letterbox con la clave: [[t0, t1, mv_sub]]",
        CXn.mv_letterbox(TN / "ad1" / "edit", {"letterbox": {"cita": "X", "tramo": [41.2, 43.9]}}) == [[41.2, 43.9, _mv]], None)
    chk("sin la clave (aunque quede un _letterbox.json viejo): []", CXn.mv_letterbox(TN / "ad2" / "edit", {}) == [], None)
    chk("clave sin _letterbox.json (build sin correr): []", CXn.mv_letterbox(TMP / "nada", {"letterbox": "X"}) == [], None)
    cmds(editar, "subs", TN, "ad1", dry=False)
    _z = json.loads((TN / "ad1" / "edit" / "job.json").read_text(encoding="utf-8")).get("mv_zonas")
    chk("paso subs: el tramo letterbox entra como mv_zona y parte la zona medida",
        _z == [[0.0, 41.2, 969], [41.2, 43.9, _mv], [43.9, 44.81, 969], [44.81, 46.05, 955]], _z)
    cmds(editar, "subs", TN, "ad1", dry=False)
    chk("idempotente (2.ª corrida igual)", json.loads((TN / "ad1" / "edit" / "job.json").read_text(encoding="utf-8")).get("mv_zonas") == _z, None)
    # H77 real: mv_cara GUARDA sus zonas (medidas en cuadro completo) en _edicion.json[ad1].mv_zonas y cubren toda la pieza → si las
    # «fijas» mandaran, la del letterbox no entraba nunca (2.ª corrida integral: mismo ROJO). En su tramo manda el letterbox.
    TN2 = tanda("N2", {"ad1": {"letterbox": {"cita": "X", "tramo": [41.2, 43.9]},
                               "mv_zonas": [[0.0, 44.81, 969], [44.81, 46.05, 955]]}},
                job_extra={"ad1": {"mv_zonas": [[0.0, 44.81, 969], [44.81, 46.05, 955]]}})
    (TN2 / "ad1" / "edit" / "_letterbox.json").write_text(json.dumps(_info), encoding="utf-8")
    cmds(editar, "subs", TN2, "ad1", dry=False)
    _z2 = json.loads((TN2 / "ad1" / "edit" / "job.json").read_text(encoding="utf-8")).get("mv_zonas")
    chk("con mv_zonas de _edicion.json (las que guarda mv_cara) el tramo letterbox igual entra: manda en su tramo",
        _z2 == [[0.0, 41.2, 969], [41.2, 43.9, _mv], [43.9, 44.81, 969], [44.81, 46.05, 955]], _z2)
    TN4 = tanda("N4", {"ad1": {"mv_zonas": [[0.0, 44.8105, 969]]}}, job_extra={"ad1": {"mv_zonas": [[0.0, 49.0, 900]]}})
    cmds(editar, "subs", TN4, "ad1", dry=False)
    chk("sin la clave: las fijas de _edicion.json se copian como antes (sin redondear)",
        json.loads((TN4 / "ad1" / "edit" / "job.json").read_text(encoding="utf-8")).get("mv_zonas")
        == [[0.0, 44.8105, 969], [44.81, 49.0, 900]], None)
    TN3 = tanda("N3", {"ad1": {}}, job_extra={"ad1": {"mv_zonas": [[0.0, 44.81, 969]]}})
    cmds(editar, "subs", TN3, "ad1", dry=False)
    chk("sin la clave: mv_zonas del job intactas (golden)",
        json.loads((TN3 / "ad1" / "edit" / "job.json").read_text(encoding="utf-8")).get("mv_zonas") == [[0.0, 44.81, 969]], None)
    # 3.ª corrida integral: tramo [41.2, 43.9] a ojo y el sub «No te acelera» arranca en 41.19 (la palabra) → su altura salía de la
    # zona anterior (subs.py mira el arranque del evento) → sobre la cara. El tramo sale de lo que se DICE: {"por", "hasta"?}.
    _tlN = TMP / "N5" / "ad1" / "edit"
    _tlN.mkdir(parents=True, exist_ok=True)
    (_tlN / "timeline.json").write_text(json.dumps(TL, ensure_ascii=False), encoding="utf-8")
    _w = {w["text"]: w for w in WORDS}
    _esp = [_w["Probé"]["s"], _w["nada."]["e"]]
    chk("letterbox tramo {por, hasta}: de que ARRANCA «por» a que TERMINA «hasta» (la 1.ª después de «por»)",
        CXn.tramo_letterbox(_tlN, {"tramo": {"por": "Probé de", "hasta": "nada"}}) == _esp,
        CXn.tramo_letterbox(_tlN, {"tramo": {"por": "Probé de", "hasta": "nada"}}))
    chk("tramo {por} solo = lo que dura esa frase",
        CXn.tramo_letterbox(_tlN, {"tramo": {"por": "Probé de todo"}}) == [_w["Probé"]["s"], _w["todo"]["e"]], None)
    chk("tramo [t0, t1] en segundos = como antes", CXn.tramo_letterbox(_tlN, {"tramo": [1.0, 2.0]}) == [1.0, 2.0], None)
    for _mal, _qu in (({"por": "Probé", "hasta": "Hace"}, "«hasta» antes de «por»"), ({"por": "inexistente"}, "«por» que no se dice"),
                      ({"hasta": "nada"}, "sin «por»")):
        try:
            CXn.tramo_letterbox(_tlN, {"tramo": _mal})
            chk(f"tramo con {_qu} → ErrorClave", False, "no frenó")
        except CXn.ErrorClave as e:
            chk(f"tramo con {_qu} → ErrorClave", True, e)
    _cl = CXn.letterbox(_tlN, {"letterbox": {"cita": "X", "tramo": {"por": "Probé", "hasta": "nada"}}}, "ad1")[0]
    _i = [str(x) for x in _cl].index("--tramo")
    chk("letterbox.py recibe --tramo con los segundos de las palabras",
        [float(_cl[_i + 1]), float(_cl[_i + 2])] == _esp, _cl[_i:_i + 3])
    # 4.ª corrida integral (`--desde build`): el `_letterbox.json` de la corrida anterior hacía que zoom_palabra se negara SIEMPRE
    # («pieza LETTERBOX») aunque el letterbox fuera de un TRAMO → build en rojo en toda re-corrida. Sólo frena el de toda la pieza.
    import zoom_palabra as ZPn  # noqa: E402
    chk("zoom_palabra: letterbox de TODA la pieza (tramo [0, fin]) → frena como antes",
        ZPn.letterbox_toda_la_pieza({"tramo": [0.0, 49.2]}, 49.228) and ZPn.letterbox_toda_la_pieza({}, 49.228), None)
    chk("zoom_palabra: letterbox por TRAMO → sigue (letterbox.choque_zoom frena sólo un zoom adentro)",
        not ZPn.letterbox_toda_la_pieza({"tramo": [41.19, 44.27]}, 49.228)
        and not ZPn.letterbox_toda_la_pieza({"tramo": [0.0, 6.0]}, 49.228), None)
except Exception:  # noqa: BLE001
    import traceback
    chk("N letterbox mv_zona: corre", False, traceback.format_exc()[-600:])

# ───────────────────────────────────────── O. burbuja/insert: el sub PEGADO a la cabeza (tope sobre la mitad) también es obstáculo ─
# Prueba integral 17-11 (H77 ad1 30,3 s): el sub va pegado a cabeza+cuello (pos 540,951 → banda 803-951) y `espacio_insert.sub_en_tramo`
# lo descartaba («sub None»: `subs_reales` sólo devuelve subs de la mitad de abajo) → la burbuja «¿Tiene cafeína?» quedó en y 835-1034,
# DEBAJO del sub. El insert se pega al fondo del sub (zonas.insert_pegado: ancla = max(cuello, fondo del sub) + 35).
print("── O. insert/burbuja vs sub pegado a la cabeza")
try:
    import espacio_insert as EIo  # noqa: E402
    import cartel_chat as CCo  # noqa: E402
    import zonas as Zo  # noqa: E402
    import texto_pantalla as TPo  # noqa: E402
    _eo = TMP / "O" / "edit"
    _eo.mkdir(parents=True, exist_ok=True)
    _sty = "Style: Sub,Montserrat,134,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,0,2,2,60,60,470,1"

    def _ass(y, t0="0:00:29.16", t1="0:00:30.41", txt="nada de cafeína"):
        tag = "{" + chr(92) + "an2" + chr(92) + f"pos(540,{y})" + chr(92) + "shad0}"
        (_eo / "master.ass").write_text("[V4+ Styles]\n" + _sty + "\n[Events]\n"
                                        + f"Dialogue: 0,{t0},{t1},Sub,,0,0,,{tag}{txt}\n", encoding="utf-8")
    _v = str(_eo / "final_txt.mp4")
    _ass(951)
    _sb = EIo.sub_en_tramo(_v, 29.677, 31.277)
    chk("sub pegado a la cabeza (pos y 951): sub_en_tramo lo ve (banda 803-951)", _sb == (803, 951), _sb)
    chk("subs_reales por defecto sigue igual (sólo mitad de abajo: None) para sus otros consumidores",
        TPo.subs_reales(_v, None, 29.677, 31.277) is None, TPo.subs_reales(_v, None, 29.677, 31.277))
    _ass(1450)
    chk("sub abajo (pos y 1450): como antes", EIo.sub_en_tramo(_v, 29.677, 31.277) == (1302, 1450), EIo.sub_en_tramo(_v, 29.677, 31.277))
    _ass(951, "0:00:10.00", "0:00:11.00")
    chk("sub oculto en el tramo (ningún evento): None como antes", EIo.sub_en_tramo(_v, 29.677, 31.277) is None,
        EIo.sub_en_tramo(_v, 29.677, 31.277))
    _ass(951)
    _orig = (EIo.medir_persona, EIo.cartel_abajo, CCo.TP.banda_cabeza)
    EIo.medir_persona = lambda *a, **k: {"top": 0, "cuello": 800, "x0": 49, "x1": 1000}
    EIo.cartel_abajo = lambda *a, **k: None
    CCo.TP.banda_cabeza = lambda *a, **k: (0, 708)
    try:
        _y, _c, _n = CCo.y_de_burbuja(_v, {"desde": 29.677, "hasta": 31.277}, 199)
    finally:
        EIo.medir_persona, EIo.cartel_abajo, CCo.TP.banda_cabeza = _orig
    chk("burbuja (H77 ad1 30,3 s): pegada DEBAJO del sub (y = 951 + 35), no encima", _y == 951 + Zo.INSERT_GAP_ABAJO, (_y, _n))
except Exception:  # noqa: BLE001
    import traceback
    chk("O insert vs sub pegado: corre", False, traceback.format_exc()[-600:])

shutil.rmtree(TMP, ignore_errors=True)
print("\nRESULTADO:", "VERDE" if not fallas else f"ROJO ({len(fallas)})")
sys.exit(1 if fallas else 0)
