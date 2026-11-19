# -*- coding: utf-8 -*-
"""Pruebas de «herramientas de edición sin rojo» (18-11, HERRAMIENTA B): cada arreglo con el caso REAL de H77.

    python -P scripts/verificar/test_sin_rojo_1811.py [costura|vueltas|placeholder|subs|resto|contraste|tamano]

⛔ POR QUÉ EXISTE: H77 editó con 67 comandos fallidos y 94 min de vueltas (`tasa_rojos_gates.py H77`, sección PASOS).
Cada sección reproduce un rojo medido y demuestra el arreglo en la HERRAMIENTA que hace la cosa (no en el gate):
  costura      build.py corta la cabeza DONDE la mide el gate (`aire_bloques.costura(…, flojo=True)`):
               · ad4 6 (c4-PRODUCTO-4__v1-rc): el `ataque_voz` angosto caía en el tono de sala (0,065) y el gate
                 medía 0,295 → «cabeza larga» 135 ms (5→6). Debe quedar 0,295.
               · ad2 8 (c2-PRODUCTO-6__v1): la /t/ de «Tiene» (−45 dB, 20 dB sobre la sala) quedaba como «cabeza
                 larga» 55 ms (7→8) en el gate. El gate la cuenta como voz → cabeza ≤ 40 ms.
               Fixtures: los primeros 3 s del audio de cada clip (`fixtures_costura_flojo/`).
  vueltas      editar.py no repite un build ni una etapa con las MISMAS entradas (21 rebuilds idénticos, 19,9 min).
  placeholder  `<SECCIÓN>_INI/_FIN` (HOOK_FIN…) se resuelven contra timeline.json; sin resolver (o «HASTA») frenan
               ANTES de texto_pantalla.py con un mensaje claro (H77 ad4/ad1: 6 rc=2 «invalid float value»).
  subs         subs.py: una palabra de duración 0 («Mmm») no arma un sub invisible: se une a la vecina.
  resto        (19-11) build.py no deja en el timeline el pedacito (< 40 ms) que un `removed`/a1 dejó de una palabra más
               larga (H77 ad3 «lados. lados», «para para»); la red de `fundir_ceros` lo saca si el timeline ya lo trae.
  contraste    editar paso subs: `qa_contraste_render --aplicar` elige la sombra ANTES de quemar (H77 ad2: 3 rojos
               iguales «silueta 60 %») y el sello verde evita re-medir en qa_subs.
  tamano       la etapa `texto` lee la declaración `_cierre_tamano` con la MISMA función que el cierre (y la clave sola vale).

Copié la forma de `scripts/verificar/test_cabeza_ruido.py` (fixture wav real + `exec` de la función sola de build.py:
importarlo lo ejecuta).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
BUILD = Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py"
FIX_COS = AQUI / "fixtures_costura_flojo"
sys.path.insert(0, str(AQUI))
import aire_bloques as AB  # noqa: E402

FALLAS = []


def ok(cond, msg):
    print(("   ✓ " if cond else "   ✗ ") + msg)
    if not cond:
        FALLAS.append(msg)


def extraer(src, nombre, ns):
    """La función sola de un script (o None si todavía no existe) — = test_cabeza_ruido.extraer."""
    m = re.search(rf"^def {nombre}\(.*?(?=^\S)", src, re.S | re.M)
    if not m:
        return None
    exec(m.group(0), ns)
    return ns[nombre]


# ───────────────────────── costura ─────────────────────────
def t_costura():
    print("\n=== costura: build corta donde mide el gate (H77 ad4 5→6, ad2 7→8)")
    a4 = FIX_COS / "h77-ad4-c4-PRODUCTO-4__v1-rc_cabeza.wav"
    a2 = FIX_COS / "h77-ad2-c2-PRODUCTO-6__v1_cabeza.wav"
    E4, p4 = AB.env_hp(a4)
    E2, p2 = AB.env_hp(a2)
    try:
        c4 = AB.costura(E4, 0.040, (p4, p4), flojo=True)
        c2 = AB.costura(E2, 0.125, (p2, p2), flojo=True)
    except TypeError as ex:
        ok(False, f"aire_bloques.costura sin `flojo` ({ex})")
        return
    ok(abs(0.040 + c4[1] - 0.295) <= 0.015,
       f"ad4: desde el corte del motor (0,040) el gate ve la voz en {0.040 + c4[1]:.3f} (≈0,295: lo de antes es sala)")
    ok(c2[1] <= AB.CABEZA_JUSTA,
       f"ad2: la /t/ de «Tiene» es voz → cabeza {c2[1]*1000:.0f} ms ≤ {AB.CABEZA_JUSTA*1000:.0f} (antes 55, «cabeza larga»)")
    import numpy as np
    sala, voz = [-66.0] * 40, [-12.0] * 400
    # el MISMO 7→8 en el spine rearmado (%TEMP%): normalizado +8 dB y el take usado casi sin sala → p2 −51,6 (la sala
    # real, −62, está en la cabeza). Sin medir la sala en la cabeza, el gate volvía a dar 55 ms aunque el motor cortara bien.
    sp = [-72, -62, -56, -57, -59, -45, -40, -40, -39, -44, -44, -39, -30, -24, -22, -20, -17]
    c = AB.costura(np.array(sala + sp + voz, float), 0.200, (-51.6, -51.6), flojo=True)
    ok(c[1] <= AB.CABEZA_JUSTA, f"ad2 7→8 en el spine (p2 del take −51,6): la /t/ es voz → cabeza {c[1]*1000:.0f} ms (antes 55)")
    # lo que NO tiene que cambiar (comparado sobre las 41 piezas en disco): perfiles medidos, 5 ms por valor
    h75 = [-64, -50, -43, -35, -36, -29, -34, -30, -36, -35, -39, -41, -44, -48, -50, -51, -28, -31, -31, -34, -31, -24]
    c = AB.costura(np.array(sala + h75 + voz, float), 0.200, (-65.9, -65.9), flojo=True)
    ok(c[1] >= 0.075, f"H75 ad3 2→3: ruido a −29 + POZO a −51 (sobre sala+12) antes de la voz → sigue cabeza {c[1]*1000:.0f} ms (no 5)")
    h77a5 = [-101, -94, -89, -80, -73, -38, -32, -34, -34, -35, -39, -33, -33, -36, -40, -31, -23, -22, -21, -19, -18]
    c = AB.costura(np.array(sala + h77a5 + voz, float), 0.200, (-41.0, -41.0), flojo=True)
    ok(c[1] >= 0.070, f"H77 ad5 2→3: la rampa del aire (−80/−73) no es sala; 50 ms de ruido a −32…−40 (sala −41) siguen "
                      f"cabeza {c[1]*1000:.0f} ms (no 25)")
    h72 = [-51, -33, -34, -29, -33, -31, -31]
    c = AB.costura(np.array(sala + h72 + voz, float), 0.200, (-64.4, -64.4), flojo=True)
    ok(not c[3], "H72 ad4 3→4: la voz desde el 1.er cuadro tras el corte no se vuelve «¿MUERDE?» (la mordida usa el ataque estricto)")
    # el motor: de sus candidatos (ancho, gate, angosto) adopta el más temprano QUE EL GATE CONFIRMA
    src = BUILD.read_text(encoding="utf-8")
    ns = {"_AB": AB, "COSTURA_GUARDA": 0.025}
    f = extraer(src, "_ataque_de_la_costura", ns)
    if f is None:
        ok(False, "build.py no tiene `_ataque_de_la_costura` (adopta el más temprano sin preguntarle al gate)")
        return
    a = f(a4, [0.065, 0.295, 0.295])
    ok(abs(a - 0.295) <= 0.015, f"ad4: el motor descarta el angosto en la sala (0,065) → {a:.3f} (≈0,295)")
    b = f(a2, [0.15, 0.18, 0.18])
    ok(abs(b - 0.15) <= 0.010, f"ad2: el motor conserva la /t/ (0,15) → {b:.3f}")
    ok(f(a4, [None, 0.295]) == 0.295 and f(a4, []) is None, "candidatos vacíos/None no rompen")


# ───────────────────────── vueltas ─────────────────────────
def t_vueltas():
    print("\n=== vueltas: build/etapa con las MISMAS entradas no se repiten (H77: 21 rebuilds + 164 controles iguales)")
    import os
    import shutil
    import tempfile
    sys.path.insert(0, str(EDIC))
    import editar  # noqa: E402
    import cierre_pieza as CP  # noqa: E402
    if not hasattr(editar, "build_igual") or not hasattr(CP, "rojo_previo"):
        ok(False, "editar.build_igual / cierre_pieza.rojo_previo no existen (el rebuild y la etapa se repiten a ciegas)")
        return
    tmp = Path(tempfile.mkdtemp())
    T = tmp / "HXX"
    e = T / "adX" / "edit"
    (e / "transcripts").mkdir(parents=True)
    clip = T / "adX" / "c1.mp4"
    clip.write_bytes(b"x" * 100)
    (e / "transcripts" / "c1.json").write_text("{}", encoding="utf-8")
    job = {"root": str(T / "adX"), "takes": [{"m": "c1", "src": str(clip)}]}
    (e / "job.json").write_text(json.dumps(job), encoding="utf-8")
    (T / "_edicion.json").write_text(json.dumps({"adX": {"x": 1}}), encoding="utf-8")
    editar.sellar_build(T, "adX")
    ok(editar.build_igual(T, "adX")[0], "recién sellado → mismas entradas (el rebuild NO corre)")
    (e / "job.json").write_text(json.dumps({**job, "takes": [{"m": "c1", "src": str(clip), "tail": 0.1}]}),
                                encoding="utf-8")
    ok(not editar.build_igual(T, "adX")[0], "job parchado (tail) → el rebuild SÍ corre")
    (e / "job.json").write_text(json.dumps(job), encoding="utf-8")
    ok(editar.build_igual(T, "adX")[0], "job vuelto al original → igual otra vez (huella por CONTENIDO del job)")
    st = clip.stat()
    os.utime(clip, ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))
    ok(not editar.build_igual(T, "adX")[0], "clip rehecho (mtime) → el rebuild SÍ corre")
    editar.sellar_build(T, "adX")
    (T / "_edicion.json").write_text(json.dumps({"adX": {"x": 2}}), encoding="utf-8")
    ok(not editar.build_igual(T, "adX")[0], "config de la pieza en _edicion.json cambió → corre")
    src = (EDIC / "editar.py").read_text(encoding="utf-8")
    i_ig, i_rb = src.find("igual, fb = build_igual(tanda, pieza)"), src.find('b = cmds_pieza("build", tanda, pieza')
    ok(0 < i_ig < i_rb, "editar.py pregunta `build_igual` ANTES de rehacer el build en el bucle de qa_build")
    # etapa: el rojo con la misma huella no se re-corre
    CP.sellar_rojo(e, "texto", "f1", ["tamano_texto: 46 px < 52"])
    rp = CP.rojo_previo(e, "texto", "f1")
    ok(bool(rp) and rp["rojos"] == ["tamano_texto: 46 px < 52"], "etapa texto en ROJO con la misma huella → se reusa el rojo")
    ok(CP.rojo_previo(e, "texto", "f2") is None, "otra huella (algo cambió) → corre")
    CP.sellar_rojo(e, "av", "f1", ["x"])
    ok(CP.rojo_previo(e, "av", "f1") is None, "etapa av NUNCA se saltea (lee estado de otras renovadas)")
    CP.sellar_rojo(e, "texto", "f1", [])
    ok(CP.rojo_previo(e, "texto", "f1") is None, "en VERDE se borra el rojo guardado")
    shutil.rmtree(tmp, ignore_errors=True)


# ───────────────────────── placeholder ─────────────────────────
def t_placeholder(editar_mod=None):
    print("\n=== placeholder: `--hasta HOOK_FIN` (H77 ad1/ad4, 6 rc=2 de texto_pantalla) se resuelve o frena ANTES")
    import io
    import contextlib
    import shutil
    import tempfile
    sys.path.insert(0, str(EDIC))
    sys.path.insert(0, str(EDIC / "scripts"))
    editar = editar_mod
    if editar is None:
        import editar  # noqa: E402
    fx = AQUI / "fixtures_sin_rojo" / "h77-ad4-edit"      # job.json + timeline.json de H77/ad4 entregada

    def paso_cartel(opts, con_tl):
        T = Path(tempfile.mkdtemp()) / "HXX"
        e = T / "ad4" / "edit"
        e.mkdir(parents=True)
        shutil.copy(fx / "job.json", e)
        if con_tl:
            shutil.copy(fx / "timeline.json", e)
        (T / "_edicion.json").write_text(json.dumps({"ad4": {"cartel": [{"texto": "¿Antojos todo el día?", "opts": opts}]}}),
                                         encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            cs = editar.cmds_pieza("cartel", T, "ad4", editar.Cfg(T), {}, False, dry=True)
        shutil.rmtree(T.parent, ignore_errors=True)
        return cs, buf.getvalue()

    cs, _ = paso_cartel("--lado arriba --desde 0 --hasta HOOK_FIN", True)
    cmd = " ".join(map(str, cs[-1])) if cs else ""
    ok("--hasta 4.533" in cmd and "HOOK_FIN" not in cmd,
       "con el build hecho, HOOK_FIN = fin del take HOOK (4,533; el editor había puesto 4,41 a mano) → texto_pantalla recibe un número")
    cs, out = paso_cartel("--lado arriba --desde 0 --hasta HOOK_FIN", False)
    ok(cs is None and "HOOK_FIN" in out and "timeline" in out,
       "sin timeline (build no corrió) → el paso cartel FRENA con el marcador y qué hacer, sin llamar a texto_pantalla")
    cs, out = paso_cartel("--lado arriba --desde 0 --hasta HASTA", True)
    ok(cs is None and "HASTA" in out, "«--hasta HASTA» (otro placeholder de H77 ad4) también frena con su nombre")
    try:
        from comun import marcadores_tiempo as MT
    except ImportError:
        ok(False, "falta scripts/comun/marcadores_tiempo.py")
        return
    r, f = MT.resolver("--hasta CUERPO_FIN", fx)
    ok(f and "PRUEBA_SOCIAL" in f[0], "marcador sin sección → frena listando las secciones del armado")
    ok(MT.resolver("--banda arriba --desde 0.2 --hasta 3", fx) == ("--banda arriba --desde 0.2 --hasta 3", []),
       "opts sin marcadores: idénticas (golden)")
    ok(abs(MT.secciones(fx)["PRUEBA_SOCIAL"][0] - 19.833) < 1e-3 and "PRUEBA_SOCIAL_2" in MT.secciones(fx),
       "«PRUEBA SOCIAL 1/2» responde a PRUEBA_SOCIAL_* y a cada parte")


# ───────────────────────── subs ─────────────────────────
SKILL = BUILD.parent


def t_subs(subs_py=None):
    print("\n=== subs: «Mmm,» de duración 0 (H77 ad4 44,875–44,875; ad1 igual) no arma un sub invisible — se une a «está»")
    import os
    import shutil
    import tempfile
    subs_py = Path(subs_py or SKILL / "subs.py")
    fx = AQUI / "fixtures_sin_rojo" / "h77-ad4-edit"
    tmp = Path(tempfile.mkdtemp()) / "ad4" / "edit"
    tmp.mkdir(parents=True)
    job = json.loads((fx / "job.json").read_text(encoding="utf-8"))
    job.pop("fix_seq", None)            # el parche A MANO del editor ({"mmm está": "Mmm, está"}): sin él, el caso crudo
    (tmp / "job.json").write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8")
    shutil.copy(fx / "timeline.json", tmp)
    env = {**os.environ, "SUBS_SIN_QUEMAR": "1", "PYTHONPATH": str(SKILL)}   # el respaldo en _viejos importa venc/numeros_es de la skill
    r = subprocess.run([sys.executable, "-P", str(subs_py), str(tmp / "job.json")], cwd=str(tmp), env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    ass = (tmp / "master.ass").read_text(encoding="utf-8") if (tmp / "master.ass").exists() else ""
    shutil.rmtree(tmp.parents[1], ignore_errors=True)

    def seg(x):
        h, m, s = x.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    evs = [(seg(m.group(1)), seg(m.group(2)), m.group(3)) for m in
           re.finditer(r"^Dialogue: \d+,([^,]+),([^,]+),Sub,[^\n]*?\}([^{\n]*Mmm[^\n]*)$", ass, re.M)]
    ok(r.returncode == 0 and evs, f"subs.py (SUBS_SIN_QUEMAR) escribe master.ass con el «Mmm» (rc={r.returncode})")
    ok(evs and all(b - a >= 0.08 for a, b, _ in evs),
       "ningún evento del «Mmm» dura < 0,08 s (INVISIBLE_S de subs_vs_guion) — antes: 4 capas de 0,00 s en 44,88")
    ok(any("Mmm, está" in t for _, _, t in evs), "el «Mmm,» sale pegado a «está» (= el `fix_seq` que el editor puso a mano)")

    sys.path.insert(0, str(EDIC / "scripts" / "presets"))
    import presets_texto as PT
    if not hasattr(PT, "fundir_ceros"):
        ok(False, "falta presets_texto.fundir_ceros")
        return
    w = lambda t, s, e, k=0: {"text": t, "s": s, "e": e, "take": k}   # noqa: E731
    sin = [w("hola", 0, .3), w("che", .3, .6)]
    ok(PT.fundir_ceros(sin) == (sin, 0), "sin palabras de duración 0: idénticas (golden: master.ass igual)")
    o, n = PT.fundir_ceros([w("tengo", 0, .4), w("dinero.", .4, .4), w("Y", .9, 1.0)])
    ok(n == 1 and o[0]["text"] == "tengo dinero." and o[0]["e"] == .4 and len(o) == 2,
       "«dinero.» (cierra oración, duración 0) va con la ANTERIOR")
    rem = [w("a", 0, .3), w("x", .3, .3), w("y", .3, .3), w("z", .3, .3), w("b", .3, .6)]
    ok(PT.fundir_ceros(rem) == (rem, 0), "corrida ≥ 3 en el mismo instante (`removed`, `cortada`) NO se toca")
    o, n = PT.fundir_ceros([w("fin.", 0, .3, 7), w("Mmm,", .5, .5, 8), w("está", .5, .9, 8)])
    ok(n == 1 and o[1]["text"] == "Mmm, está" and o[1]["take"] == 8 and o[1]["s"] == .5,
       "no cruza takes: el «Mmm,» del take 8 va con «está» (8), nunca con «fin.» (7)")
    gem = EDIC / "_skill_copia" / "edicion-aroll" / "subs.py"
    ok((SKILL / "subs.py").read_bytes() == gem.read_bytes(), "subs.py de la skill y su gemelo _skill_copia: byte a byte iguales")
    ok("PT.fundir_ceros(words)" in (EDIC / "scripts" / "presets" / "ugc_dinamico.py").read_text(encoding="utf-8"),
       "ugc_dinamico.cargar funde igual que subs.py (los desde/hasta de los presets se buscan en esas palabras)")


# ───────────────────────── resto ─────────────────────────
# H77 ad3 take 9 (c3-PRODUCTO-5__v1), copiado de la pieza ENTREGADA (meta de timeline.json + transcripts/): el test no lee
# Downloads. `removed` [5,58–6,36] (a mano) se lleva «los días a las apuradas o» y deja 20 ms de la 1.ª «para» (5,56–5,70);
# [7,4–8,455] se lleva la repetición «Llevarlo a todos lados.», pero su «lados.» (8,10–8,72) pasa el a1 → el filtro 29-09
# (palabra ENTERA dentro del recorte) no la ve y queda en 0 ms. Sub entregado: «Ideal para» · «para llevarlo» · «a todos lados. lados».
T9 = {"i": 9, "file": "c3-PRODUCTO-5__v1.mp4", "out0": 41.833, "a1": 8.455, "corte_s": None, "cut0": 0.33,
      "removed": [[0.0, 0.33], [2.99, 3.19], [4.129104, 5.03], [5.58, 6.36], [7.4, 8.455]]}
TR9 = [("Solo", 0.0, 0.7), ("una", 0.7, 1.0), ("medida", 1.0, 1.26), ("por", 1.26, 1.52), ("día", 1.52, 1.72),
       ("en", 1.72, 1.94), ("un", 1.94, 2.06), ("vaso", 2.06, 2.34), ("de", 2.34, 2.4), ("agua", 2.4, 2.54),
       ("fría", 2.54, 3.18), ("antes", 3.18, 3.6), ("de", 3.6, 3.72), ("almorzar.", 3.72, 4.0), ("Ideal", 5.24, 5.56),
       ("para", 5.56, 5.7), ("los", 5.7, 5.82), ("días", 5.82, 6.06),
       ("a", 6.06, 6.06), ("las", 6.06, 6.06), ("apuradas", 6.06, 6.06),          # insertadas por anclar_bloques (0 s)
       ("o", 6.06, 6.38), ("para", 6.38, 6.54), ("llevarlo", 6.54, 6.84), ("a", 6.84, 6.94), ("todos", 6.94, 7.08),
       ("lados.", 7.08, 7.4), ("Llevarlo", 7.58, 7.82), ("a", 7.82, 7.94), ("todos", 7.94, 8.1), ("lados.", 8.1, 8.72)]
# = timeline.json entregado, palabras 130–150 SIN la #145 («para» 45,962–45,982) ni la #151 («lados.» 47,022–47,022)
ESP9 = [("Solo", 41.833, 42.203), ("una", 42.203, 42.503), ("medida", 42.503, 42.763), ("por", 42.763, 43.023),
        ("día", 43.023, 43.223), ("en", 43.223, 43.443), ("un", 43.443, 43.563), ("vaso", 43.563, 43.843),
        ("de", 43.843, 43.903), ("agua", 43.903, 44.043), ("fría", 44.043, 44.493), ("antes", 44.493, 44.903),
        ("de", 44.903, 45.023), ("almorzar.", 45.023, 45.303), ("Ideal", 45.642, 45.962), ("para", 46.002, 46.162),
        ("llevarlo", 46.162, 46.462), ("a", 46.462, 46.562), ("todos", 46.562, 46.702), ("lados.", 46.702, 47.022)]
# H77 ad4 take 8 (c4-OFERTA-CTA__v1): el «Mmm,» que anclar_bloques insertó en 1,5–1,5 SÍ se dice → tiene que seguir llegando
T8_AD4 = {"i": 8, "file": "c4-OFERTA-CTA__v1.mp4", "out0": 44.5, "a1": 6.5, "corte_s": 6.51, "cut0": 1.125,
          "removed": [[0.0, 1.125], [1.87, 2.03], [3.67, 4.07]]}
TR8_AD4 = [("Mmm,", 1.5, 1.5), ("está", 1.5, 2.22), ("riquísimo", 2.22, 2.9), ("así", 2.9, 3.26), ("que", 3.26, 3.48),
           ("bueno", 3.48, 3.86), ("te", 3.86, 4.28), ("dejo", 4.28, 4.52), ("el", 4.52, 4.68), ("link", 4.68, 4.92),
           ("ahora", 4.92, 5.24), ("mismo", 5.24, 5.44), ("está", 5.44, 5.64), ("en", 5.64, 5.78), ("descuento", 5.78, 6.5)]


def t_resto(subs_py=None):
    print("\n=== resto: el pedacito que un corte deja de una palabra («lados. lados», «para para», H77 ad3 46,46 s) no llega al sub")
    import contextlib
    import io
    import os
    import shutil
    import tempfile
    tr = lambda xs: [{"text": t, "start": s, "end": e} for t, s, e in xs]   # noqa: E731
    src = BUILD.read_text(encoding="utf-8")
    ns = {}
    tiene_regla = extraer(src, "resto_del_corte", ns) is not None
    pt = extraer(src, "palabras_take", ns)
    if pt is None:
        ok(False, "build.py no tiene `palabras_take` (las palabras del timeline se arman en línea dentro de build_aroll)")
        return
    with contextlib.redirect_stdout(io.StringIO()):
        got = [(w["text"], w["s"], w["e"]) for w in pt(T9, tr(TR9), T9["out0"])]
        got8 = [(w["text"], w["s"], w["e"]) for w in pt(T8_AD4, tr(TR8_AD4), T8_AD4["out0"])]
    cortas = [(t, round((e - s) * 1000)) for t, s, e in got if e - s < 0.040]
    ok(not cortas, f"build ad3 take 9: ninguna palabra con < 40 ms que en el transcript duraba más (hoy: {cortas})")
    ok(got == ESP9, "build ad3 take 9: el resto = el timeline entregado, idéntico (golden; sólo salen los 2 pedacitos)")
    ok(got8[0] == ("Mmm,", 44.875, 44.875) and len(got8) == len(TR8_AD4),
       "build ad4 take 8: el «Mmm,» insertado (0 s en el transcript) sigue en el timeline (44,875–44,875) y nada más cambia")
    ok(tiene_regla and "resto_del_corte(" in src.split("def build_animated", 1)[1].split("\ndef ", 1)[0],
       "build_animated (VO/animado) usa la MISMA `resto_del_corte` que build_aroll")

    sys.path.insert(0, str(EDIC / "scripts" / "presets"))
    import presets_texto as PT
    w = lambda t, s, e, k=0: {"text": t, "s": s, "e": e, "take": k}   # noqa: E731
    # red en subs.py (timeline YA armado, como el entregado de ad3): palabras 143–152 reales
    a3 = [w("almorzar.", 45.023, 45.303, 9), w("Ideal", 45.642, 45.962, 9), w("para", 45.962, 45.982, 9),
          w("para", 46.002, 46.162, 9), w("llevarlo", 46.162, 46.462, 9), w("a", 46.462, 46.562, 9),
          w("todos", 46.562, 46.702, 9), w("lados.", 46.702, 47.022, 9), w("lados.", 47.022, 47.022, 9),
          w("Está", 47.167, 47.402, 10)]
    o, n = PT.fundir_ceros(a3)
    ok(n == 2 and [x["text"] for x in o] == ["almorzar.", "Ideal", "para", "llevarlo", "a", "todos", "lados.", "Está"]
       and o[2]["s"] == 46.002 and o[6]["e"] == 47.022,
       f"fundir_ceros ad3: descarta la «para» de 20 ms y la «lados.» de 0 ms (gemelas más largas al lado) → n={n}")
    a4 = [w("antojos.", 43.998, 44.333, 7), w("Mmm,", 44.875, 44.875, 8), w("está", 44.875, 45.435, 8),
          w("riquísimo", 45.435, 46.115, 8)]
    o, n = PT.fundir_ceros(a4)
    ok(n == 1 and [x["text"] for x in o] == ["antojos.", "Mmm, está", "riquísimo"],
       "fundir_ceros ad4 (real): el «Mmm,» de 0 s se sigue fundiendo con «está» (no se descarta)")
    o, n = PT.fundir_ceros([w("muy", .5, .5), w("muy", .5, .5), w("bien", .5, .9)])
    ok(n == 1 and o[0]["text"] == "muy muy bien", "dos gemelas de 0 s (ninguna más larga): se funden, no se descarta ninguna")
    rep = [w("para", 0, .05), w("para", .05, .3)]
    ok(PT.fundir_ceros(rep) == (rep, 0), "repetición real ≥ 40 ms («para para» dicho): intacta")
    o, n = PT.fundir_ceros([w("lados.", 0, .3, 1), w("lados.", .3, .3, 2), w("Y", .3, .6, 2)])
    ok(len(o) == 3, "la gemela de OTRO take no cuenta (no se descarta a través de una costura)")

    # subs.py de punta a punta sobre el timeline ENTREGADO de ad3 (con los 2 pedacitos): la red los saca
    subs_py = Path(subs_py or SKILL / "subs.py")
    fx = AQUI / "fixtures_sin_rojo" / "h77-ad3-edit"
    tmp = Path(tempfile.mkdtemp()) / "ad3" / "edit"
    tmp.mkdir(parents=True)
    job = json.loads((fx / "job.json").read_text(encoding="utf-8"))
    job["root"] = str(tmp.parent)        # no lee el _edicion.json de Downloads
    (tmp / "job.json").write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8")
    shutil.copy(fx / "timeline.json", tmp)
    env = {**os.environ, "SUBS_SIN_QUEMAR": "1", "PYTHONPATH": str(SKILL)}
    r = subprocess.run([sys.executable, "-P", str(subs_py), str(tmp / "job.json")], cwd=str(tmp), env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    ass = (tmp / "master.ass").read_text(encoding="utf-8") if (tmp / "master.ass").exists() else ""
    shutil.rmtree(tmp.parents[1], ignore_errors=True)
    evs = [m.group(1) for m in re.finditer(r"^Dialogue: 1,[^,]+,[^,]+,Sub,[^\n]*?\}([^{\n]*)$", ass, re.M)]
    toks = [PT.norm(t) for e in evs for t in e.split() if PT.norm(t)]
    rep2 = sorted({toks[k] for k in range(1, len(toks)) if toks[k] == toks[k - 1]})
    ok(r.returncode == 0 and len(evs) > 50, f"subs.py (SUBS_SIN_QUEMAR) escribe el master.ass de ad3 (rc={r.returncode}, {len(evs)} subs)")
    ok(evs and not rep2, f"master.ass de ad3: ninguna palabra repetida seguida (antes: «para para», «lados. lados»; hoy: {rep2})")
    ok("ideal para llevarlo a todos lados esta en descuento" in " ".join(toks),
       "la frase sale entera y una sola vez: «Ideal para llevarlo a todos lados.» → «Está en descuento» (las palabras dichas quedan)")


# ───────────────────────── contraste ─────────────────────────
def t_contraste(qcr=None, editar_mod=None):
    print("\n=== contraste: H77 ad2 «2.6:1 con lo que tiene -> silueta 60 % da 5.9:1» (3 rojos iguales de qa_subs) se elige ANTES de quemar")
    import io
    import contextlib
    import os
    import shutil
    import tempfile
    sys.path.insert(0, str(EDIC))
    sys.path.insert(0, str(EDIC / "scripts"))
    if qcr is None:
        import qa_contraste_render as qcr  # noqa: E402
    if not all(hasattr(qcr, f) for f in ("claves_pedido", "huella", "verde_previo", "sellar_verde", "aplicar_claves")):
        ok(False, "qa_contraste_render sin claves_pedido/huella/sello/aplicar (el rojo se copia a mano y se re-mide igual)")
    else:
        ok(qcr.claves_pedido("silueta 60 %") == {"shadow_style": "silueta", "silueta_fuerza": 0.6},
           "«silueta 60 %» (el texto REAL de H77 ad2) → shadow_style silueta + silueta_fuerza 0.6")
        ok(qcr.claves_pedido("fuerza 0.80") == {"silueta_fuerza": 0.8} and qcr.claves_pedido("SIN MEDIR") is None,
           "«fuerza 0.80» (presets) → 0.8 · «SIN MEDIR» → nada que aplicar")
        T = Path(tempfile.mkdtemp()) / "HXX"
        e = T / "ad2" / "edit"
        e.mkdir(parents=True)
        job = {"estilo": "montserrat2", "root": str(T / "ad2")}
        (e / "job.json").write_text(json.dumps(job), encoding="utf-8")
        (e / "timeline.json").write_text("{}", encoding="utf-8")
        (e / "av_nosubs.mp4").write_bytes(b"x" * 64)
        (T / "_edicion.json").write_text(json.dumps({"ad2": {"estilo": "montserrat2"}}), encoding="utf-8")
        ad = T / "ad2"
        qcr.sellar_verde(ad, "montserrat2")
        ok(bool(qcr.verde_previo(ad, "montserrat2")), "sello verde con la misma huella → no se re-mide")
        ok(qcr.verde_previo(ad, "palabra") is None, "otro estilo pedido → se mide")
        (e / "job.json").write_text(json.dumps({**job, "silueta_fuerza": 0.25}), encoding="utf-8")
        ok(qcr.verde_previo(ad, "montserrat2") is None, "job cambiado → se mide")
        (e / "job.json").write_text(json.dumps(job), encoding="utf-8")
        st = (e / "av_nosubs.mp4").stat()
        os.utime(e / "av_nosubs.mp4", ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))
        ok(qcr.verde_previo(ad, "montserrat2") is None, "av_nosubs rehecho (build) → se mide")
        # la escalera de H77 ad2, sin quemar: `probar` y `peores_momentos` simulados con los números del log real
        llamadas = []
        esc = [[("tal cual", (2.6,)), ("silueta 40 %", (4.7,)), ("silueta 60 %", (5.9,))]]
        qcr.peores_momentos = lambda ad_, n: [2.76]
        qcr.probar = lambda ad_, t, est, tmp: llamadas.append(t) or esc[0]
        (e / SELLO_C).unlink(missing_ok=True)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc_gate = qcr.main(T, ["ad2"], "montserrat2", Path(tempfile.gettempdir()))
        ok(rc_gate == 1 and '"silueta_fuerza": 0.6' in buf.getvalue(), "sin --aplicar: el gate da el MISMO rojo que H77 (rc 1, 0.6)")
        with contextlib.redirect_stdout(io.StringIO()):
            rc = qcr.main(T, ["ad2"], "montserrat2", Path(tempfile.gettempdir()), aplicar=True)
        j = json.loads((e / "job.json").read_text(encoding="utf-8"))
        ed = json.loads((T / "_edicion.json").read_text(encoding="utf-8"))["ad2"]
        ok(rc == 0 and j.get("shadow_style") == "silueta" and j.get("silueta_fuerza") == 0.6
           and ed.get("silueta_fuerza") == 0.6 and ed.get("estilo") == "montserrat2",
           "--aplicar: silueta 0.6 escrita en job y _edicion.json[ad2] (lo demás de la pieza intacto), rc 0")
        esc[0] = [("tal cual", (5.9,))]          # `probar`: si «tal cual» pasa, corta ahí (no pide el escalón siguiente)
        with contextlib.redirect_stdout(io.StringIO()):
            qcr.main(T, ["ad2"], "montserrat2", Path(tempfile.gettempdir()), aplicar=True)   # mide con 0.6 → verde → sello
        n0 = len(llamadas)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = qcr.main(T, ["ad2"], "montserrat2", Path(tempfile.gettempdir()))   # = el qa_subs de después
        ok(rc == 0 and len(llamadas) == n0 and "no se re-mide" in buf.getvalue(),
           "el qa_subs que sigue (mismas entradas) NO re-quema los instantes: usa el sello verde")
        esc[0] = [("tal cual", (2.0,)), ("silueta 100 %", (3.9,))]
        (e / "job.json").write_text(json.dumps(job), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            rc = qcr.main(T, ["ad2"], "montserrat2", Path(tempfile.gettempdir()), aplicar=True)
        ok(rc == 0 and "shadow_style" not in json.loads((e / "job.json").read_text(encoding="utf-8")),
           "ni la silueta completa alcanza → --aplicar NO escribe (criterio: sombreado fuerte o caja); el rojo lo da qa_subs")
        shutil.rmtree(T.parent, ignore_errors=True)
    # editar.py: el paso subs mide (--aplicar) justo ANTES del subs.py final
    editar = editar_mod
    if editar is None:
        import editar  # noqa: E402
    fx = AQUI / "fixtures_sin_rojo" / "h77-ad4-edit"

    def paso_subs(estilo):
        T = Path(tempfile.mkdtemp()) / "HXX"
        e = T / "ad4" / "edit"
        e.mkdir(parents=True)
        shutil.copy(fx / "job.json", e)
        shutil.copy(fx / "timeline.json", e)
        (T / "_edicion.json").write_text(json.dumps({"ad4": {"estilo": estilo, "mv": 470}}), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            cs = editar.cmds_pieza("subs", T, "ad4", editar.Cfg(T), {}, False, dry=True) or []
        shutil.rmtree(T.parent, ignore_errors=True)
        return [" ".join(map(str, c)) for c in cs]

    cs = paso_subs("montserrat2")
    i_q = [i for i, c in enumerate(cs) if "qa_contraste_render.py" in c and "--aplicar" in c]
    i_s = [i for i, c in enumerate(cs) if re.search(r"[\\/]subs\.py(\s|$)", c)]
    ok(bool(i_q) and bool(i_s) and i_q[-1] == i_s[-1] - 1 and "--estilo montserrat2" in cs[i_q[-1]],
       "editar.py paso subs: `qa_contraste_render --estilo <el de qa_subs> --aplicar` justo antes del subs.py final")
    ok(not any("qa_contraste_render" in c for c in paso_subs("ugc-dinamico")),
       "ugc-dinámico (Remotion, su propio gate de presets) no lo corre")


# ───────────────────────── tamano ─────────────────────────
def t_tamano(cp=None):
    print("\n=== tamano: la etapa `texto` y el cierre leen `_cierre_tamano` con la MISMA función (H77: 11 etapas ROJAS por el rótulo VELIA)")
    import shutil
    import tempfile
    sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    if cp is None:
        import cierre_pieza as cp  # noqa: E402
    src_et = (EDIC / "scripts" / "verificar" / "etapa_pieza.py").read_text(encoding="utf-8")
    src_cp = (EDIC / "scripts" / "verificar" / "cierre_pieza.py").read_text(encoding="utf-8")
    ok('cierre_pieza.main([a[0], a[1], "--etapa"' in src_et and src_cp.count("control_tamano(") == 2,
       "etapa_pieza = cierre_pieza.main --etapa y `control_tamano` tiene UNA sola llamada (etapa y cierre: misma función, mismo declarado)")
    ok('"--edit-dir"' in src_cp.split("def control_tamano", 1)[1].split("\ndef ", 1)[0],
       "16-11 (confirmado): tamano_texto mide sólo el texto de EDICIÓN (`--edit-dir`), no el rótulo del frasco")
    T = Path(tempfile.mkdtemp()) / "HXX"
    (T / "ad4" / "edit").mkdir(parents=True)

    def decl(ed, label="tamano_texto", folder="ad4"):
        (T / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=2), encoding="utf-8")
        return cp.buscar_declarado(T, folder, folder, label)
    h77 = ("ad4 tamano_texto aceptado (OCR del rótulo del paquete VELIA en cuadro: «ACOMPAÑA» / «el metabolismo», no es "
           "texto de edición; sin cartel) · criterio Claude 15-11")
    ok(bool(decl({"ad4": {"_cierre_tamano": h77}})), "la declaración REAL de H77 ad4 (`_cierre_tamano` con «ad4 tamano_texto») se acepta (golden)")
    ok(bool(decl({"ad4": {"_cierre_tamano": "aceptado: OCR del rótulo VELIA del paquete, no es texto de edición"}})),
       "la clave `_cierre_tamano` que DOCUMENTA control_tamano vale sola en la pieza (antes sólo `_cierre_tamano_texto`)")
    ok(decl({"ad1": {"_cierre_tamano": "aceptado: rótulo"}, "ad4": {}}) is None, "la de OTRA pieza no acepta ésta")
    ok(decl({"ad4": {"_cierre_tamano": "aceptado: rótulo"}}, label="coherencia") is None,
       "`_cierre_tamano` no declara OTRO control")
    ok(decl({"ad4": {"_cierre_tamano": "pendiente de mirar"}}) is None, "sin «aceptado»/«falso positivo» no declara")
    decl({"ad4": {}})
    f0 = cp.firma_etapa(T, "ad4", "texto", T / "ad4" / "edit" / "final.mp4")
    decl({"ad4": {"_cierre_tamano": "aceptado: rótulo"}})
    ok(cp.firma_etapa(T, "ad4", "texto", T / "ad4" / "edit" / "final.mp4") != f0,
       "escribir la declaración cambia la huella de la etapa → se re-corre y la lee (no se reusa el rojo de antes)")
    shutil.rmtree(T.parent, ignore_errors=True)


SELLO_C = "_contraste_verde.json"
SECCIONES = {"costura": t_costura, "vueltas": t_vueltas, "placeholder": t_placeholder, "subs": t_subs,
             "resto": t_resto, "contraste": t_contraste, "tamano": t_tamano}


def main():
    pedidas = [a for a in sys.argv[1:] if a in SECCIONES] or list(SECCIONES)
    for s in pedidas:
        SECCIONES[s]()
    print(f"\n{'VERDE' if not FALLAS else 'ROJO'} · {len(FALLAS)} falla(s)")
    for x in FALLAS:
        print("   ✗ " + x)
    sys.exit(1 if FALLAS else 0)


if __name__ == "__main__":
    main()
