"""muestra_presets.py — renderiza CADA preset de texto (presets_texto.py) sobre una COPIA de R65/ad6.

Uso:  python scripts/presets/muestra_presets.py [preset …] [--sin-verificar]

Por preset: toma de R65/ad6/edit (sólo lectura) una frase con largo/rol parecido al plano original,
recorta av_nosubs + timeline a esa ventana (1,8 s antes y después, para ver el subtítulo normal
antes y después del reemplazo), escribe un job con `"presets": [...]` y quema con `subs.py` DE VERDAD.
Salida: Downloads/MUESTRA PRESETS/<preset>.mp4. Trabajo en %TEMP%/muestra_presets/<preset>/edit
(ahí queda meta.json + av_nosubs recortado, que usa verificar_presets.py).
Nunca toca el original ni FINAL CLAUDE.
"""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import presets_texto as PT

SRC = Path(r"C:\Users\user\Downloads\R65\ad6\edit")
SUBS = Path.home() / ".claude" / "skills" / "edicion-aroll" / "subs.py"
SALIDA = Path(r"C:\Users\user\Downloads\MUESTRA PRESETS")
TRABAJO = Path(tempfile.gettempdir()) / "muestra_presets"
MARGEN = 1.8

# frase de R65/ad6 elegida para cada preset (rol/largo parecido al plano de la referencia)
# 29-09: textos recortados a ≤34 letras (regla de Leandro 28-09, la corta presets_texto.MAX_LETRAS)
MUESTRAS = {
    "hook_pregunta_apilada": {"desde": "Meses antes", "hasta": "del todo,",
                              "textos": ["Meses antes de que", "el zumbido", "SE INSTALE"]},
    "coro_acumulado": {"desde": "Si no se atiende", "hasta": "a tiempo,"},                      # automático
    # 29-09 (Leandro: «demasiados renglones comprimidos; puedes resolver 'Todas esas señales' - 'Tienen la - MISMA
    # RAÍZ'») → DOS carteles seguidos (el 2º: chico «Tienen la» + GRANDE «MISMA RAÍZ»)
    "todos_repiten": {"_specs": [
        {"preset": "todos_repiten", "desde": "Todas esas señales", "hasta": "Todas esas señales", "textos": ["Todas esas señales"]},
        {"preset": "todos_repiten", "desde": "tienen la misma", "hasta": "misma raíz.", "textos": ["Tienen la", "MISMA RAÍZ"]}]},
    # 29-09: «la microcirculación / EMPEZANDO A FALLAR» = 3 renglones (la GRANDE se parte en 2) → no entra en el
    # espacio; la muestra va con una frase de UNA palabra clave, como la armaría ugc_dinamico
    "keyword_dos_niveles": {"desde": "indican que el", "hasta": "el nervio",
                            "textos": ["Indican que el", "NERVIO"]},
    "nombre_producto": {"desde": "Mentra los combina", "hasta": "gotero sublingual,",
                        "textos": ["MENTRA", "GOTERO", "SUBLINGUAL"]},
    "enumeracion_items": {"desde": "El insomnio,", "hasta": "el aislamiento."},                 # automático
    "dos_carteles_escalonados": {"desde": "Hoy va", "hasta": "envío gratis.",
                                 "textos": ["Hoy va", "2X1", "CON ENVÍO GRATIS"]},
    "palabra_fantasma": {"desde": "perder concentración,", "hasta": "niebla mental,"},          # automático
    "atributos": {"desde": "Entra directo", "hasta": "el día.",
                  "textos": ["Directo", "A LA SANGRE", "apoyo", "CONSTANTE"]},
    "cifra_cruza_cortes": {"desde": "Más de 5.000", "hasta": "personas."},                      # automático
    "lista_apilada": {"desde": "Ginkgo, melisa,", "hasta": "y selenio,",
                      "textos": ["GINKGO", "MELISA", "VITAMINAS B", "D3 Y SELENIO"]},
    # cta_carteles: RETIRADO 29-09 (Leandro: «no tiene nada, son solo subtítulos»)
    # 28-09 (Leandro: «sí y también no» al pop en las palabras doradas → opcional): la MISMA frase de
    # enumeracion_items con "sfx": true → después de subs, sfx_presets.py mezcla los pops (re-mux)
    "enumeracion_items_sfx": {"preset": "enumeracion_items", "desde": "El insomnio,", "hasta": "el aislamiento.",
                              "sfx": True},
}
# 28-09: Leandro no entendió «35 %» en abstracto y pidió VERLO → la frase de palabra_fantasma 3 veces
# seguidas con la palabra grande al 20 / 35 / 55 % antes de decirse, con un rótulo arriba en cada tramo
OPACIDADES = [0.20, 0.35, 0.55]
# ⚠ NO es la frase de palabra_fantasma.mp4: ahí el chico es UNA palabra («Perder» → CONCENTRACIÓN) y la fantasma
# dura 0,09 s / 0,15 s (3-5 cuadros) antes de pasar a blanco — la opacidad no se llega a ver (medido 28-09).
# En la ref la fantasma vive ~0,8 s (entra con «Olvidate de pagar», se dice en 24,36). Esta frase es su análogo
# (lo que se deja atrás) y deja la fantasma ~0,9-1,0 s a la vista.
# 29-09: acortada a ≤34 letras (antes «A diferencia de las PASTILLAS lo sublingual…», 57); la fantasma
# DIGESTIÓN sigue a la vista durante «no se pierde en la»
FRASE_OPACIDADES = {"desde": "no se pierde", "hasta": "la digestión.",
                    "textos": ["no se pierde en la", "DIGESTIÓN"]}
FUENTE_ROTULO = AQUI.parent.parent / "fonts" / "Montserrat" / "static"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0: sys.exit(f"!! falló: {' '.join(map(str, cmd[:6]))}…\n{r.stderr[-1500:]}")
    return r


# 29-09 (Leandro, 0:17 de _SUBS-Y-CONTRASTE: «no tiene sentido la posición») → las muestras se ubican COMO EN UNA
# PIEZA (ugc_dinamico: base GDR 1 en su espacio fijo, el resto en EL ESPACIO/centro, sub a la altura del renglón chico
# de la base), no en la posición de la referencia. `--ref` vuelve a la posición de la referencia.
COMO_UGC = [True]
_UGC = {}


def como_ugc(sps, tl0):
    """→ (specs con "dy"/"detras" y las pisadas de ugc-dinámico, mv del subtítulo). Cabeza+cuello de R65/ad6 medido
    UNA vez sobre una copia de av_nosubs en %TEMP%/muestra_presets/_cab (el original no se toca)."""
    import ugc_dinamico as UD
    if "cab" not in _UGC:
        E = TRABAJO / "_cab"; E.mkdir(parents=True, exist_ok=True)
        if not (E / "av_nosubs.mp4").exists(): shutil.copy(SRC / "av_nosubs.mp4", E / "av_nosubs.mp4")
        cab = UD.suavizar(UD.cabezas(E)); _UGC["cab"] = cab; _UGC["gdr1"] = UD.espacio_gdr1(cab)
        # mv: el renglón chico de una base GDR 1 típica («Tienen la / MISMA RAÍZ») ubicada en su espacio
        base = {"preset": "todos_repiten", "desde": "tienen la misma", "hasta": "misma raíz.", "textos": ["Tienen la", "MISMA RAÍZ"]}
        b = _ubicar([base], tl0)[0]
        m = []; PT.correr(PT.resolver([b], tl0["words"])[0], tl0["words"], None, tl0["out_end"], m)
        _UGC["mv"] = UD.mv_sub([m])
    return _ubicar(sps, tl0), _UGC["mv"]


def _ubicar(sps, tl0):
    import ugc_dinamico as UD
    out = []
    for s in sps:
        s = {**s, "al_cuadro": True, "ancho_max": UD.ANCHO, "lectura": True}
        m = []; PT.correr(PT.resolver([s], tl0["words"])[0], tl0["words"], None, tl0["out_end"], m)
        dy, info = UD.ubicar(m, _UGC["cab"], None, preset=s["preset"], gdr1=_UGC["gdr1"])
        if round(dy): s["dy"] = round(dy)
        if info.get("detras"): s["detras"] = True
        print(f"   {s['preset']}: {info.get('zona')} · dy {round(dy)}" + ("" if info.get("valido", True) else "  ⚠ sin lugar"))
        out.append(s)
    return out


def muestra(nombre, job0, tl0, conf=None, copiar=True, specs=None, margen=MARGEN):
    """`specs` (29-09): varios presets SEGUIDOS de un plan de ugc_dinamico (un cartel con sus vecinos) en vez de uno."""
    if specs is None and conf is None and "_specs" in MUESTRAS.get(nombre, {}):
        specs = MUESTRAS[nombre]["_specs"]
    if specs:
        sps = [dict(s) for s in specs]; sp = sps[0]
    else:
        conf = dict(conf if conf is not None else MUESTRAS[nombre])
        sp = {"preset": conf.pop("preset", nombre), **conf}; sps = [sp]
    words = tl0["words"]
    if COMO_UGC[0] and not any("dy" in s for s in sps):
        sps, mv = como_ugc(sps, tl0)
        if mv: job0 = {**job0, "mv": mv}
    trs = PT.resolver(sps, words); tr = {"i0": trs[0]["i0"], "i1": trs[-1]["i1"]}
    a = max(0.0, words[tr["i0"]]["s"] - margen); b = min(tl0["out_end"], words[tr["i1"]]["e"] + margen)
    ed = TRABAJO / nombre / "edit"
    if ed.parent.exists(): shutil.rmtree(ed.parent)
    ed.mkdir(parents=True)
    shutil.copytree(SRC / "fonts", ed / "fonts")
    # recorte exacto (re-codificado) de la ventana
    run(["ffmpeg", "-y", "-ss", f"{a:.3f}", "-i", str(SRC / "av_nosubs.mp4"), "-t", f"{b - a:.3f}",
         "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         str(ed / "av_nosubs.mp4")])
    ws = [{**w, "s": round(w["s"] - a, 3), "e": round(w["e"] - a, 3)} for w in words if w["s"] >= a - 1e-6 and w["e"] <= b + 1e-6]
    tks = []
    for t in tl0.get("takes", []):
        if t.get("out1", 0) > a and t.get("out0", 0) < b:
            tks.append({**t, "out0": max(0.0, t["out0"] - a), "out1": min(b - a, t["out1"] - a)})
    tl = {**tl0, "words": ws, "takes": tks, "out_end": round(b - a, 3)}
    json.dump(tl, open(ed / "timeline.json", "w", encoding="utf-8"), ensure_ascii=False)
    job = {**job0, "root": str(ed.parent), "presets": sps}
    job.pop("takes", None)   # los grupos de toma no aplican a la ventana (sólo los usa el mv_hook)
    json.dump(job, open(ed / "job.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    env = {**os.environ, "PYTHONUTF8": "1", "PRESETS_META": str(ed / "meta.json")}
    r = subprocess.run([sys.executable, str(SUBS), str(ed / "job.json")], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    if r.returncode != 0: sys.exit(f"!! subs.py falló en {nombre}:\n{r.stdout[-800:]}\n{r.stderr[-1500:]}")
    lin = [l for l in r.stdout.splitlines() if l.startswith("preset ")]
    if sp.get("sfx"):   # re-mux con los pops sobre final.mp4 (el video va copiado) + medición en números
        r2 = subprocess.run([sys.executable, str(AQUI / "sfx_presets.py"), str(ed), "--medir-video"], capture_output=True,
                            text=True, encoding="utf-8", errors="replace", env=env)
        if r2.returncode != 0: sys.exit(f"!! sfx_presets.py falló en {nombre}:\n{r2.stdout[-800:]}\n{r2.stderr[-1500:]}")
        print(r2.stdout)
    SALIDA.mkdir(parents=True, exist_ok=True)
    if copiar: shutil.copy(ed / "final.mp4", SALIDA / f"{nombre}.mp4")
    meta = json.load(open(ed / "meta.json", encoding="utf-8"))
    json.dump({"ventana_s": [a, b], **meta[0]}, open(ed / "meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"  {nombre}: ventana {a:.2f}-{b:.2f} s · {lin[0] if lin else ''}")
    return ed


def opacidades(job0, tl0):
    """palabra_fantasma_opacidades.mp4: 3 tramos (20/35/55 %) con rótulo chico arriba, concatenados."""
    partes = []
    for op in OPACIDADES:
        n = f"palabra_fantasma_op{round(op * 100)}"
        # 29-09: la fantasma se retiró (Leandro eligió el revelado de arriba hacia abajo); esta muestra queda sólo
        # como historia → "fantasma": true para reproducir el comportamiento viejo. No va al reel.
        ed = muestra(n, job0, tl0, {"preset": "palabra_fantasma", **FRASE_OPACIDADES, "fantasma": True, "fantasma_op": op},
                     copiar=False)
        dst = ed / "rotulada.mp4"
        # rótulo: Montserrat SemiBold 52 px, blanco sobre caja negra 60 %, centrado arriba (y 90); expansion=none
        # por el «%»; cwd en la carpeta de la fuente (drawtext no digiere «C:» en fontfile)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(ed / "final.mp4"), "-vf",
                        f"drawtext=fontfile=Montserrat-SemiBold.ttf:text='{round(op * 100)} %':expansion=none:fontsize=52:"
                        f"fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=18:x=(w-text_w)/2:y=90",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", str(dst)],
                       cwd=str(FUENTE_ROTULO), check=True)
        partes.append(dst)
    lst = TRABAJO / "opacidades.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
    SALIDA.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-crf", "16",
         "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(SALIDA / "palabra_fantasma_opacidades.mp4")])
    print(f"  palabra_fantasma_opacidades: {' + '.join(p.parent.parent.name for p in partes)}")
    return [p.parent.parent.name for p in partes]


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    nombres = args or list(MUESTRAS)
    if "--ref" in sys.argv: COMO_UGC[0] = False   # la posición de la referencia (como hasta el 29-09)
    job0 = json.load(open(SRC / "job.json", encoding="utf-8"))
    tl0 = json.load(open(SRC / "timeline.json", encoding="utf-8"))
    verif = []
    for n in nombres:
        if n == "palabra_fantasma_opacidades":
            verif += opacidades(job0, tl0); continue
        if n not in MUESTRAS: sys.exit(f"!! no hay muestra para '{n}'")
        muestra(n, job0, tl0); verif.append(n)
    print(f"OK → {SALIDA}")
    if "--sin-verificar" not in sys.argv:
        subprocess.run([sys.executable, str(AQUI / "verificar_presets.py"), *verif])


if __name__ == "__main__":
    main()
