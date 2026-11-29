# -*- coding: utf-8 -*-
"""asistido_flow.py — MODO ASISTIDO de Google Flow: Leandro pega y envía A MANO; la herramienta le prepara cada prompt.

Leandro 10-11 (tras el «actividad inusual» con la extensión): «ve armando el modo asistido».
La extensión NO toca Flow. Por cada prompt de la pieza (en orden del doc):
  1. lo deja en el portapapeles (Win32, verificado) y anota PEGAR en la bitácora;
  2. muestra qué es (bloque / imagen / b-roll), con qué fotograma va y el comienzo del texto;
  3. Leandro, en Flow: clic en la caja → ctrl+A → ctrl+V → enviar → vuelve acá y aprieta Enter
     → anota ENVIADO con la hora (así quedan los TIEMPOS de los envíos a mano, igual que los de la extensión).

    python -P scripts/flow/asistido_flow.py <T> <adN> [--solo aroll,img,broll] [--desde b3|img2|B4]
                                            [--fotogramas "1-6=MADRE,7=FRASCO"] [--doc archivo.md] [--lista]

Teclas en cada paso: Enter = ya lo envié · r = volver a copiar · s = saltear · a = salió un AVISO (anota y sale) ·
q = salir. Doc por defecto: `Downloads/MENTRA-H70-H73-PRODUCCION-FALTA.md` (sección «## <T> · c<N>»); los bloques
salen tal cual el doc, con el relleno adentro como texto (sin `**`). Bitácora: `Downloads/<T>-LEAN/_flow/bitacora.csv`;
`tiempos_flow.py <T>` cuenta los ENVIADO como envíos «a mano».
⛔ 13-11 (Leandro, tras H76 c1 B12–B21 — pasó con Claude in Chrome y con Cola Flow): una IMAGEN cuyo prompt nombra Mentra
y cuya línea de Flow del doc no trae `productoMentra.png` NO se copia: rojo y código 3 (`sin_producto`, criterio
`etiqueta_mentra.falta_producto`). Test: scripts/verificar/test_producto_mentra_adjunto.py
"""
import argparse
import html
import re
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bitacora_flow as bf  # noqa: E402

DL = Path.home() / "Downloads"
DOCS = [DL / "MENTRA-H70-H73-PRODUCCION-FALTA.md", DL / "MENTRA-H70-H73-AROLL.md"]
UNIDAD = re.compile(r"```[^\n]*\n(.*?)\n```|<div style='white-space:pre-wrap[^']*'>(.*?)</div>", re.S)


def seccion(doc, T, n):
    txt = doc.read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(T)} · c{n}\b.*$", txt, re.M)
    if not m:
        return None
    fin = re.search(r"^## ", txt[m.end():], re.M)
    return txt[m.end(): m.end() + fin.start()] if fin else txt[m.end():]


def limpiar(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("**", "")
    return "\n".join(ln.rstrip() for ln in t.strip().splitlines())


FIJA = re.compile(r"^\W*IMAGEN fija\b", re.I)   # el «Veo:» de un b-roll que no se anima (13-11)


def unidades(sec, con_ctx=False):
    """[(clase, etiqueta, texto)] en el orden del doc. clase: aroll · img · broll.
    con_ctx=True (12-11, brief_tanda_flow.py): + 4.º elemento = el texto del doc que lo precede (ahí está la línea
    «_adjuntá: … → renombrar «…»_» de la imagen). La clasificación es la misma: sólo se agrega el contexto."""
    out, k, nimg, broll, prev = [], 0, 0, None, 0
    for m in UNIDAD.finditer(sec):
        ctx0 = sec[prev:m.start()]
        prev = m.end()
        # doc HTML (AROLL): un mismo <div> trae imagen + bloques separados por <br><br>
        partes = [m.group(1)] if m.group(1) is not None else re.split(r"<br>\s*<br>", m.group(2) or "")
        for j, crudo in enumerate(partes):
            ctx = ctx0 if j == 0 else ""
            t = limpiar(crudo)
            if len(t) < 20:
                continue
            n0 = len(out)
            k, nimg, broll = _una(out, ctx, t, k, nimg, broll)
            if con_ctx and len(out) > n0:
                out[-1] = out[-1] + (ctx,)
    return out


def _una(out, ctx, t, k, nimg, broll):
    """Clasifica un prompt por lo que lo precede en el doc; agrega a `out` y devuelve los contadores."""
    # el guión del VO (pieza VO, «### EL VO — …») no es un prompt: antes se leía como B1-imagen (10-11, H70 ad5)
    if re.search(r"^###\s*EL VO\b", ctx, re.M):
        return k, nimg, None
    # «**B-ROLL 3 · … · ■ DERIVADA de B-ROLL 1**»: el número es el del encabezado, no el del padre (12-11, H75 c2 B3/B8
    # salían «B1»). Test: test_asistido_derivada_broll.py
    mb = list(re.finditer(r"(?<!de )(?<!«)B-ROLL (\d+[a-z]?)\b", ctx))
    if mb:
        broll = mb[-1].group(1)
    # 24-11 (H79 c2/c3/c5/c7): «CLIPS SUPERIMPORTANTES» nombra B-ROLL n ANTES de la madre → la madre salía «B<n>-imagen»
    # y la pieza quedaba con 0 imágenes. Un «#### Paso N · madre|derivada» después del último B-ROLL = imagen del a-roll.
    mp = list(re.finditer(r"^#### Paso \d+ · (?:madre|derivada)", ctx, re.M))
    if mp and (not mb or mp[-1].start() > mb[-1].start()):
        broll = None
    # CLIPS MUDOS (text-stack / VO sobre b-roll, 12-11 H74 c2): «**01 · …» + «Nanobanana:» = el b-roll 1 (su «Veo:»
    # hereda el número). Antes salían «imgN madre» y el video se pegaba como imagen. Test: test_asistido_clips_mudos.py
    mc = list(re.finditer(r"^\*\*(\d{1,2}) · ", ctx, re.M))
    if mc and ctx.strip().endswith("Nanobanana:"):
        broll = str(int(mc[-1].group(1)))
    if t.startswith("[UGC"):
        k += 1
        out.append(("aroll", f"b{k}", t))
        broll = None
    elif broll and ctx.strip().endswith("Veo:"):
        # 13-11 (H76 c2): «Veo: — IMAGEN fija, no se anima» (b-roll sin `veo` en pdf_produccion_desde_bloques) = la imagen
        # del b-roll queda FIJA: no hay video. Antes salía «B<K>-video» con el marcador como prompt de Veo y Cola Flow lo
        # mandaba a Veo. Consumidores: brief_tanda_flow._pieza · cola.cola_desde_doc · vigilar_bajadas.esperado ·
        # ordenar_ads.numera_igual · costo_clips_tropiezos.tipo_et. Test: test_cola_desde_doc.py (H76)
        out.append(("broll", f"B{broll}-" + ("fija" if FIJA.match(t) else "video"), t))
    elif broll:
        out.append(("broll", f"B{broll}-imagen", t))
    else:
        nimg += 1
        mi = re.findall(r"PROMPT DE IMAGEN[^\n—]*—\s*([^\n·(]+)", ctx)
        nombre = mi[-1].strip() if mi else ("derivada" if t.startswith("Sobre «") else "madre")
        out.append(("img", f"img{nimg} {nombre}", t))
    return k, nimg, broll


def fotogramas(spec):
    mapa = {}
    for parte in (spec or "").split(","):
        if "=" not in parte:
            continue
        r, img = parte.split("=", 1)
        a, _, b = r.strip().partition("-")
        for i in range(int(a), int(b or a) + 1):
            mapa[f"b{i}"] = img.strip()
    return mapa


def _em():
    c = str(Path(__file__).resolve().parents[1] / "comun")
    if c not in sys.path:
        sys.path.append(c)
    import etiqueta_mentra
    return etiqueta_mentra


def sin_producto(c, et, t, ctx=""):
    """⛔ 13-11 (Leandro: «siempre que el prompt hable de Mentra, se debe poner la imagen de Mentra»): unidad de IMAGEN
    (img · B<K>-imagen) que nombra Mentra y cuyo texto previo en el doc (`ctx`, ahí está su línea «_adjuntá …_ /
    _copia de …_ → renombrar «…»») no trae productoMentra.png → no se pega. Los videos no: el adjunto es de la imagen."""
    return (c == "img" or et.endswith("-imagen")) and _em().falta_producto(t, ctx or "")


def frenar(pieza, et):
    print(f"\033[91m⛔ {pieza} {et}: el prompt de imagen nombra Mentra y la línea de Flow del doc NO adjunta "
          f"{_em().FOTO.name} — Flow inventa el frasco. NO se copia: rearmá el doc (pdf_produccion_desde_bloques; la "
          f"línea sale «… + adjuntá `{_em().FOTO.name}`») y volvé a pegar.\033[0m")
    return 3


def copiar_ok(texto):
    bf.copiar(texto.replace("\n", "\r\n"))
    return bf.leer().replace("\r\n", "\n") == texto


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("T")
    ap.add_argument("pieza", help="adN")
    ap.add_argument("--solo", default="aroll,img,broll")
    ap.add_argument("--desde")
    ap.add_argument("--fotogramas")
    ap.add_argument("--doc")
    ap.add_argument("--lista", action="store_true", help="sólo lista lo que hay, sin copiar nada")
    ap.add_argument("--pegar", metavar="ETIQUETA",
                    help="(agente, 10-11) copia SÓLO ese prompt (b3 · img2 · B4-imagen · B4-video), lo verifica, anota PEGAR y sale")
    a = ap.parse_args()
    T = a.T.upper().removesuffix("-LEAN")
    n = int(re.sub(r"\D", "", a.pieza))
    pieza = f"ad{n}"
    sec, doc = None, None
    for d in ([Path(a.doc)] if a.doc else DOCS):
        if d.exists():
            sec = seccion(d, T, n)
            if sec:
                doc = d
                break
    if not sec:
        sys.exit(f"✗ no encontré «## {T} · c{n}» en {', '.join(str(d) for d in DOCS)}")
    clases = {c.strip() for c in a.solo.split(",")}
    U = [u for u in unidades(sec, con_ctx=True) if u[0] in clases and not u[1].endswith("-fija")]   # la fija no se pega (13-11)
    if a.desde:
        idx = next((i for i, u in enumerate(U) if u[1].split()[0].lower() == a.desde.lower()), None)
        if idx is None:
            sys.exit(f"✗ --desde {a.desde}: no está (hay: {', '.join(u[1].split()[0] for u in U)})")
        U = U[idx:]
    fg = fotogramas(a.fotogramas)
    if a.pegar:
        hit = [u for u in U if u[1].split()[0] == a.pegar] or [u for u in U if u[1].split()[0].lower() == a.pegar.lower()]
        if len(hit) != 1:
            sys.exit(f"✗ --pegar {a.pegar}: {len(hit)} coincidencias (hay: {', '.join(u[1].split()[0] for u in U)})")
        c, et, t, ctx = hit[0]
        if sin_producto(c, et, t, ctx):              # ⛔ 13-11: antes de copiar y de anotar
            return frenar(pieza, et)
        bloque = et.split()[0]
        ok = copiar_ok(t)
        bf.anotar(T, "PEGAR", pieza, bloque, f"{len(t)} car. · agente" + ("" if ok else " · ✗ NO VERIFICADO"))
        print(f"{pieza} {et} · {len(t)} car.")
        print(t)
        print("portapapeles OK" if ok else "✗ portapapeles NO verificado: NO pegues")
        return 0 if ok else 2
    print(f"MODO ASISTIDO · {T} {pieza} · {doc.name} · {len(U)} prompt(s)\n")
    for i, (c, et, t, ctx) in enumerate(U, 1):
        extra = f"  [fotograma: {fg[et]}]" if et in fg else ""
        if sin_producto(c, et, t, ctx):
            extra += f"  ⛔ sin {_em().FOTO.name} (no se pega)"
        print(f"  {i:>2}. {c:<5} {et:<22} «{t[:70]}…»{extra}")
    if a.lista:
        return 0
    print("\nEn cada paso: Flow → clic en la caja → ctrl+A → ctrl+V → enviar → volvé acá y Enter.")
    print("Enter = enviado · r = recopiar · s = saltear · a = salió un AVISO · q = salir\n")
    ultimo = None
    for i, (c, et, t, ctx) in enumerate(U, 1):
        bloque = et.split()[0]
        if sin_producto(c, et, t, ctx):              # ⛔ 13-11: se frena acá, sin copiar
            return frenar(pieza, et)
        while True:
            ok = copiar_ok(t)
            bf.anotar(T, "PEGAR", pieza, bloque, f"{len(t)} car. · asistido" + ("" if ok else " · ✗ NO VERIFICADO"))
            if not ok:
                print("  ✗ el portapapeles no quedó igual: NO pegues. r = reintentar")
            print(f"\n▶ {i}/{len(U)} · {pieza} {et}" + (f" · fotograma: {fg[bloque]}" if bloque in fg else ""))
            from cupos_flow import copias as copias_de   # 29-11: las copias de video, UNA definición
            if c == "broll" and et.endswith("video"):
                print(f"  (video del b-roll: Fotogramas, 4 s, ×{copias_de('broll')}, con la imagen elegida de este b-roll en «Iniciar»)")
            elif t.startswith("Sobre «"):
                print("  (DERIVADA: ⋮ de la madre → Copiar → ctrl+V en la grilla → renombrar el duplicado → abrirlo"
                      " → «¿Qué quieres cambiar?» → pegá esto. La madre NO se edita directo)")
            elif c in ("img", "broll"):
                print("  (imagen: Nano Banana 2.1 «medium», 9:16, ×2)")   # 29-11 Leandro: Nano Banana 2.1 medium = estándar
            else:
                print(f"  (a-roll: Veo 3.1 - Lite [Lower Priority], Ingredientes (madre + producto, «Iniciar» vacío), 9:16, 8 s, ×{copias_de('aroll')})")   # 15-11 / 29-11 Leandro
            print(f"  «{t[:110]}…»" if len(t) > 110 else f"  «{t}»")
            if ultimo:
                print(f"  último envío hace {time.time() - ultimo:.0f} s")
            r = input("  Enter / r / s / a / q › ").strip().lower()
            if r == "r":
                continue
            break
        if r == "q":
            print("salgo.")
            return 0
        if r == "s":
            bf.anotar(T, "NOTA", pieza, bloque, "salteado en modo asistido")
            continue
        if r == "a":
            av = input("  texto del aviso (o Enter) › ").strip()
            bf.anotar(T, "AVISO", pieza, bloque, av or "actividad inusual (modo asistido)")
            print("FRENO: anotado. No sigas enviando.")
            return 1
        bf.anotar(T, "ENVIADO", pieza, bloque, "a mano")
        ultimo = time.time()
    print("\n✓ terminado. Tiempos: python -P scripts/flow/tiempos_flow.py " + T)
    return 0


if __name__ == "__main__":
    sys.exit(main())
