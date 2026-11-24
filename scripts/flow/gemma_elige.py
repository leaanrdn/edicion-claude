# -*- coding: utf-8 -*-
"""gemma_elige.py — Cola Flow: la elección de la IMAGEN de un b-roll en modo «Fotogramas» la hace GEMMA LOCAL (0 tokens
de Claude), en vez de Claude mirando capturas (Leandro 24-11 ~09:45, opción 1 «que elija Gemma, local y gratis»).

    python scripts/flow/gemma_elige.py ITEM [--elegir]              # un ítem que «Espera elección» (c2-broll-B19 o c2B19)
    python scripts/flow/gemma_elige.py --vigilar [--cada 20] [--elegir] # loop: toma cada «Esperan elección» del puente
    python scripts/flow/gemma_elige.py --probar CAPTURA.jpg ITEM [--tanda H79] [--recortes DIR]   # offline, no elige
    python scripts/flow/_pruebas/prueba_gemma_elige.py              # DEMOSTRAR: contra lo que eligió el coordinador

⛔ MEDIDO 24-11 (16 ítems de H79 con la elección del coordinador conocida; al azar = 5,3/16; «siempre la 2» = 9/16):
Gemma-4-E4B local sí/no por candidata 1/16 (18 DUDA) · comparando las 3 juntas 5/16 (multi-imagen) y 6/16 (lámina)
· SigLIP local 5/16 · Gemma-4-26B por API (gratis, NO local) 5/16 y 154 s/ítem (sobrecarga). Con esta función
(prueba_gemma_elige.py, 19 ítems): 0/19 iguales, 17 DUDA — el E4B contesta «la foto 2» casi siempre: POSICIÓN, no
contenido. O sea: ninguno distingue la mejor de 3 miniaturas de 95×167 px (lo que da la captura de la pestaña). Por eso el DEFAULT es SECO (decide y
anota en el jsonl, NO toca Flow) y elige sólo si los 3 órdenes coinciden; `--elegir` existe para cuando un juez
pase la prueba (≥ «siempre la misma» y sin vallas rotas).

Por ítem: `puente_flow.py ver ITEM` (centra las candidatas, sin clic) → `captura` (JPEG de la pestaña) → RapidOCR busca
los rótulos «<etiqueta>-1/2/3» que pinta la extensión → el rótulo da la caja de cada candidata (geometría medida:
tile 95×167 a −7,−6 del rótulo; se escala con el paso entre rótulos) → se borra el rótulo (inpaint) → Gemma-4-E4B
local (la MISMA carga que `leer_frames.py --local` / `elegir.py`: `leer_frames.local_cargar`, `banco_c_gemma_modelo.
preguntar`, dentro de `gpu_lock`) recibe UNA lámina con las 3 lado a lado, numeradas, más el prompt y las VALLAS del
coordinador (`criterios`): persona/sexo o «nadie en cuadro» · panza hinchada que NO parezca embarazo (la menos redonda)
· frasco GENÉRICO que no se parezca al Emma (blanco, etiqueta verde/amarilla) · si el prompt nombra Emma, el Emma con
etiqueta legible · sin texto inventado. Se pregunta 3 veces rotando el orden (ORDENES: cada candidata pasa por cada
lugar) y elige sólo si los 3 votos coinciden. DUDA (no elige, imprime «DUDA <item>: <motivo>») si: no se encuentran
los n rótulos, cambia de candidata según el orden, dice que ninguna sirve, o error de Gemma/OCR.
Antes de `elegir` se re-lee `estado`: si ya no espera (lo eligió otro), no se hace nada. Cada decisión → un renglón en
`Downloads/<T>/_flow/elecciones_gemma.jsonl` {hora, item, n, votos, motivo, motivos_gemma, seg, captura, seco}.

GPU: Gemma se carga una vez y queda cargada mientras haya trabajo; se SUELTA (candado y VRAM) tras `--soltar` s sin
ítems o apenas otro proceso marca que espera la GPU (`gpu_lock.ESPERANDO`). Sin ventanas de consola (sin_ventana).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

EDIC = Path(__file__).resolve().parents[2]
for _p in (str(EDIC / "scripts" / "verificar"), str(EDIC / "scripts" / "flow"), str(EDIC / "scripts"), str(EDIC)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sistema.sin_ventana import kwargs_sin_ventana   # noqa: E402

PUENTE = EDIC / "scripts" / "flow" / "puente_flow.py"
DOWNLOADS = Path.home() / "Downloads"
# geometría de la grilla de Flow en la captura (medida 24-11 en 21 capturas de H79, ventana 740 px → JPEG 910 px):
# rótulo ámbar a (70,66); su candidata (63,60)-(157,226) = 95×167; paso entre candidatas 105-106 px
TILE_DX, TILE_DY, TILE_W, TILE_H, PASO_REF = -7, -6, 95, 167, 105.5
ROTULO_RX = re.compile(r"^\s*(c\d+)\s*b\s*(\d+)\s*[-.·_,:]?\s*(\d)\s*$", re.I)


# ─────────────────────────────────────────────── puente
def puente(*args, timeout=150):
    r = subprocess.run([sys.executable, "-X", "utf8", "-P", str(PUENTE), *map(str, args)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=timeout, cwd=str(EDIC), **kwargs_sin_ventana())
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def estado_json():
    rc, out = puente("estado", "--json", timeout=40)
    if rc != 0:
        raise RuntimeError(f"estado: rc {rc}: {out.strip()[:200]}")
    return json.loads(out)


def esperan(f):
    """[{id, etiqueta, n}] de lo que espera elección (opciones.items de la extensión)."""
    return list(((f or {}).get("opciones") or {}).get("items") or [])


def resolver_item(f, item):
    """«c2B19» o «c2-broll-B19» → (id, etiqueta, n) si espera; si no, (id_o_None, None, None)."""
    for o in esperan(f):
        if item in (o.get("id"), o.get("etiqueta")):
            return o.get("id"), o.get("etiqueta"), int(o.get("n") or 3)
    for it in (f or {}).get("items") or []:
        if item in (it.get("id"), it.get("etiqueta")):
            return it.get("id"), None, None
    return None, None, None


def frenos(f):
    """Lo que obliga a NO tocar nada (es de Leandro): actividad inusual, freno de cuenta, mano pedida."""
    out = []
    for k in ("inusual", "freno_cuenta", "necesita_mano"):
        if (f or {}).get(k):
            out.append(f"{k}: {json.dumps(f[k], ensure_ascii=False)[:120]}")
    return out


def capturar(item):
    """ver ITEM (centra, sin clic) → captura. -> Path del JPEG."""
    rc, out = puente("ver", item, "--esperar", "30", timeout=60)
    if rc != 0:
        raise RuntimeError(f"ver {item}: rc {rc}: {out.strip()[:200]}")
    time.sleep(1.2)   # que Flow termine de pintar tras el scroll
    rc, out = puente("captura", "--esperar", "40", timeout=70)
    m = re.search(r":\s*(\S+\.jpe?g)\s*\(", out)
    if rc != 0 or not m:
        raise RuntimeError(f"captura: rc {rc}: {out.strip()[:200]}")
    p = Path(m.group(1))
    return p if p.is_absolute() else (EDIC / p)


# ─────────────────────────────────────────────── recorte de las candidatas
_OCR = None


def _ocr():
    global _OCR
    if _OCR is None:
        from rapidocr_onnxruntime import RapidOCR
        _OCR = RapidOCR()
    return _OCR


def rotulos(captura):
    """{(etiqueta_normalizada, n): (x0, y0, x1, y1)} de los rótulos «c2B19-1» que lee RapidOCR en la captura."""
    res, _ = _ocr()(str(captura))
    out = {}
    for box, txt, _sc in res or []:
        m = ROTULO_RX.match(txt or "")
        if not m:
            continue
        xs, ys = [p[0] for p in box], [p[1] for p in box]
        out[(f"{m.group(1).lower()}b{m.group(2)}", int(m.group(3)))] = (min(xs), min(ys), max(xs), max(ys))
    return out


def _caja_rotulo(arr, caja):
    """Caja exacta del rótulo ámbar alrededor del texto OCR (el texto arranca ~5 px adentro)."""
    import numpy as np
    x0, y0, x1, y1 = (int(round(v)) for v in caja)
    H, W, _ = arr.shape
    xa, ya, xb, yb = max(0, x0 - 12), max(0, y0 - 8), min(W, x1 + 12), min(H, y1 + 8)
    sub = arr[ya:yb, xa:xb].astype(int)
    amb = (sub[..., 0] > 150) & (sub[..., 1] > 100) & (sub[..., 1] < 205) & (sub[..., 2] < 120) & (sub[..., 0] - sub[..., 2] > 80)
    ys, xs = np.nonzero(amb)
    if len(xs) < 40:
        return x0 - 5, y0 - 3, x1 + 5, y1 + 3
    return xa + int(np.percentile(xs, 1)), ya + int(np.percentile(ys, 1)), xa + int(np.percentile(xs, 99)), ya + int(np.percentile(ys, 99))


def candidatas(captura, etiqueta, n=3):
    """-> [PIL.Image] de las n candidatas (orden 1..n), rótulo borrado, o lanza ValueError con el motivo."""
    import numpy as np
    from PIL import Image
    import cv2
    etq = etiqueta.lower().replace("-", "")
    rs = rotulos(captura)
    mias = {k[1]: v for k, v in rs.items() if k[0] == etq}
    faltan = [i for i in range(1, n + 1) if i not in mias]
    if faltan:
        vistas = sorted({f"{k[0]}-{k[1]}" for k in rs})
        raise ValueError(f"no veo los rótulos {etiqueta}-{faltan} en la captura (vistos: {', '.join(vistas) or 'ninguno'})")
    im = Image.open(captura).convert("RGB")
    arr = np.asarray(im)
    H, W, _ = arr.shape
    cajas = {i: _caja_rotulo(arr, mias[i]) for i in range(1, n + 1)}
    xs = sorted(c[0] for c in cajas.values())
    pasos = [b - a for a, b in zip(xs, xs[1:]) if b - a > 40]
    esc = (sorted(pasos)[len(pasos) // 2] / PASO_REF) if pasos else 1.0
    if not 0.6 < esc < 1.8:
        esc = 1.0
    out = []
    for i in range(1, n + 1):
        cx0, cy0, cx1, cy1 = cajas[i]
        x0, y0 = int(round(cx0 + TILE_DX * esc)), int(round(cy0 + TILE_DY * esc))
        x1, y1 = min(W, x0 + int(round(TILE_W * esc))), min(H, y0 + int(round(TILE_H * esc)))
        x0, y0 = max(0, x0), max(0, y0)
        tile = arr[y0:y1, x0:x1].copy()
        # borrar el rótulo (si no, Gemma lo lee como «texto en la imagen»)
        mask = np.zeros(tile.shape[:2], np.uint8)
        mask[max(0, cy0 - y0 - 2):max(0, cy1 - y0 + 3), max(0, cx0 - x0 - 2):max(0, cx1 - x0 + 3)] = 255
        tile = cv2.inpaint(tile, mask, 5, cv2.INPAINT_TELEA)
        t = Image.fromarray(tile)
        out.append(t.resize((t.width * 4, t.height * 4), Image.LANCZOS))
    return out


# ─────────────────────────────────────────────── criterio
PANZA = re.compile(r"\b(panza|vientre|abdomen|barriga|belly|tummy|stomach)\b", re.I)
HINCHADA = re.compile(r"(inflad|hinchad|swollen|bloat|distend|abultad)", re.I)
FRASCO = re.compile(r"\b(frasco|botella|pote|envase|bottle|jar|container|cápsulas|capsulas|suplemento|pastillas|pills)\b", re.I)
EMMA = re.compile(r"\bemma\b", re.I)
MUJER = re.compile(r"\b(mujer|señora|chica|joven mujer|woman|female|ella)\b", re.I)
HOMBRE = re.compile(r"\b(hombre|señor|varón|chico|man|male)\b", re.I)
NADIE = re.compile(r"nadie en cuadro|sin personas|no people|nobody", re.I)


def limpiar_prompt(p):
    """El prompt sin lo que no se ve en una miniatura («ugc, iphone shot.», «no text.»)."""
    p = re.sub(r"^\s*ugc,?\s*(iphone|pov)[^.:]*[.:]\s*", "", p or "", flags=re.I)
    return re.sub(r"\bno text\.?", "", p, flags=re.I).strip()


def criterios(p):
    """Las VALLAS del coordinador (24-11) que dependen del prompt, en castellano para el juez."""
    c = []
    if NADIE.search(p):
        c.append("no tiene que aparecer ninguna persona ni parte de una persona")
    elif MUJER.search(p) and not HOMBRE.search(p):
        c.append("la persona tiene que ser una mujer")
    elif HOMBRE.search(p) and not MUJER.search(p):
        c.append("la persona tiene que ser un hombre")
    if PANZA.search(p) and HINCHADA.search(p):
        c.append("la panza tiene que verse hinchada por gases pero NO parecer un embarazo: preferí la panza MENOS redonda")
    if EMMA.search(p):
        c.append("tiene que verse el frasco blanco Emma con su etiqueta legible")
    elif FRASCO.search(p):
        c.append("el frasco NO tiene que parecerse al frasco Emma (blanco con etiqueta verde y amarilla)")
    c.append("sin texto inventado en la imagen")
    return c


ORDENES = ([0, 1, 2], [2, 0, 1], [1, 2, 0])   # cada candidata pasa por cada lugar una vez: anula el sesgo de posición


def lamina(ims, orden):
    """Las candidatas lado a lado, numeradas 1..n arriba, en el ORDEN dado (una imagen: el E4B compara mejor así)."""
    from PIL import Image, ImageDraw, ImageFont
    w, h = 285, 501
    out = Image.new("RGB", (w * len(orden) + 20 * (len(orden) - 1), h + 70), (255, 255, 255))
    d = ImageDraw.Draw(out)
    try:
        f = ImageFont.truetype("arialbd.ttf", 48)
    except Exception:   # noqa: BLE001
        f = None
    for k, i in enumerate(orden):
        out.paste(ims[i].resize((w, h)), (k * (w + 20), 70))
        d.text((k * (w + 20) + w // 2 - 14, 8), str(k + 1), fill=(0, 0, 0), font=f)
    return out


def pregunta_comparar(item, n):
    p = item.get("prompt_imagen") or ""
    return (f"La imagen tiene {n} fotos candidatas numeradas del 1 al {n} (de izquierda a derecha).\n"
            f"El pedido era: «{limpiar_prompt(p)}».\nCriterios: " + "; ".join(criterios(p)) + ".\n"
            f"¿Qué foto cumple MEJOR el pedido y los criterios? Si NINGUNA sirve, \"mejor\": 0. "
            f"Respondé SOLO un JSON: {{\"mejor\": 0..{n}, \"motivo\": \"…\"}}")


def leer_voto(txt, n):
    m = re.search(r'"mejor"\s*:\s*"?(\d)', txt or "") or re.search(r"\b([0-9])\b", txt or "")
    k = int(m.group(1)) if m else None
    return k if k is not None and 0 <= k <= n else None


def decidir(votos, minimo=3):
    """votos: candidata (1..n) que ganó en cada orden; 0 = «ninguna sirve»; None = no se entendió.
    -> (n|None, votos, motivo). Elige sólo si `minimo` órdenes coinciden (default: los 3 = unánime)."""
    from collections import Counter
    if any(v == 0 for v in votos):
        return None, votos, "en algún orden dijo que NINGUNA sirve"
    c = Counter(v for v in votos if v)
    if not c:
        return None, votos, "Gemma no contestó nada entendible"
    top, cnt = c.most_common(1)[0]
    if cnt < minimo:
        return None, votos, f"no se decide: cambia de candidata según el orden ({votos})"
    return top, votos, f"la eligió en {cnt}/{len(votos)} órdenes"


# ─────────────────────────────────────────────── Gemma
class Juez:
    """Gemma local cargada una vez (dentro de gpu_lock), copiada de `elegir.Gemma`; acá compara las n en una lámina."""

    def __init__(self):
        self.carga, self.lf, self.t_uso = None, None, 0.0

    def abrir(self):
        if self.carga:
            return
        import elegir as EL
        import leer_frames as LF
        self.lf = LF
        t0 = time.time()
        self.carga = EL.con_reintento(LF.local_cargar, "cargar Gemma")
        print(f"   gemma local cargado en {time.time() - t0:.0f} s", file=sys.stderr)

    def cerrar(self):
        if self.carga:
            import elegir as EL
            self.carga[4].__exit__(None, None, None)
            self.carga = None
            EL.liberar_gpu()
            print("   gemma local soltado (GPU libre)", file=sys.stderr)

    def juzgar(self, ims, item):
        """-> (votos, motivos): la candidata (1..n) que elige en cada orden de ORDENES (0 = ninguna, None = ilegible)."""
        self.abrir()
        M, modelo, proc = self.carga[:3]
        n = len(ims)
        q = pregunta_comparar(item, n)
        votos, motivos = [], []
        for orden in (ORDENES if n == 3 else ([*range(n)], [*range(n)][::-1])):
            txt, _ = M.preguntar(modelo, proc, [lamina(ims, orden)], q, max_nuevos=60)
            self.t_uso = time.time()
            k = leer_voto(txt, n)
            votos.append(orden[k - 1] + 1 if k else k)
            m = re.search(r'"motivo"\s*:\s*"([^"]*)', txt or "")
            motivos.append((m.group(1) if m else (txt or ""))[:80])
        return votos, motivos


# ─────────────────────────────────────────────── cola.json
def item_de_cola(tanda, item_id):
    for base in (DOWNLOADS / tanda / "_flow" / "cola.json",):
        if base.exists():
            c = json.loads(base.read_text(encoding="utf-8"))
            for it in (c.get("items") if isinstance(c, dict) else c) or []:
                if it.get("id") == item_id or it.get("etiqueta") == item_id:
                    return it
    raise KeyError(f"{item_id} no está en Downloads/{tanda}/_flow/cola.json")


def anotar(tanda, fila):
    p = DOWNLOADS / tanda / "_flow" / "elecciones_gemma.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(fila, ensure_ascii=False) + "\n")


def evaluar(juez, captura, etiqueta, n, item, recortes=None):
    """captura → (n_elegida|None, puntajes, motivo, resp). No toca el puente."""
    ims = candidatas(captura, etiqueta, n)
    if recortes:
        Path(recortes).mkdir(parents=True, exist_ok=True)
        for i, im in enumerate(ims, 1):
            im.save(Path(recortes) / f"{etiqueta}-{i}.jpg", quality=90)
    votos, motivos = juez.juzgar(ims, item)
    eleg, votos, mot = decidir(votos)
    return eleg, votos, mot, motivos


def un_item(juez, item_q, seco=False, tanda=None):
    """Un ítem en vivo. -> 'elegido' | 'duda' | 'no_espera' | 'freno'."""
    f = estado_json()
    fr = frenos(f)
    if fr:
        print(f"FRENO: no toco nada ({'; '.join(fr)})")
        return "freno"
    iid, etq, n = resolver_item(f, item_q)
    if not etq:
        print(f"{item_q}: no espera elección (nada que hacer)")
        return "no_espera"
    tanda = tanda or ((f.get("lista") or {}).get("tanda"))
    t0 = time.time()
    try:
        item = item_de_cola(tanda, iid)
        cap = capturar(iid)
        eleg, pun, mot, resp = evaluar(juez, cap, etq, n, item)
    except Exception as e:   # noqa: BLE001
        print(f"DUDA {iid}: {type(e).__name__}: {str(e)[:200]}")
        anotar(tanda, {"hora": datetime.now().strftime("%F %T"), "item": iid, "n": None, "motivo": f"error: {e}"[:300],
                       "seg": round(time.time() - t0, 1)})
        return "duda"
    seg = round(time.time() - t0, 1)
    fila = {"hora": datetime.now().strftime("%F %T"), "item": iid, "n": eleg, "votos": pun, "motivo": mot,
            "motivos_gemma": resp, "seg": seg, "captura": str(cap), "seco": seco or None}
    if eleg is None:
        print(f"DUDA {iid}: {mot} ({seg} s)")
        anotar(tanda, fila)
        return "duda"
    # carrera: ¿sigue esperando? (el coordinador o Leandro pudo elegir mientras Gemma pensaba)
    f2 = estado_json()
    if frenos(f2):
        print(f"FRENO: no elijo {iid} ({'; '.join(frenos(f2))})")
        return "freno"
    if resolver_item(f2, iid)[1] is None:
        print(f"{iid}: ya no espera (lo eligió otro) · Gemma hubiera elegido {eleg}")
        fila["motivo"] = "ya no esperaba · " + mot
        fila["n_no_aplicado"], fila["n"] = eleg, None
        anotar(tanda, fila)
        return "no_espera"
    if seco:
        print(f"SECO {iid} → Gemma diría {eleg} · {mot} ({seg} s) · no se eligió (falta --elegir)")
        anotar(tanda, fila)
        return "elegido"
    rc, out = puente("elegir", iid, eleg, "--esperar", "30", timeout=60)
    fila["elegir_rc"] = rc
    fila["elegir_out"] = out.strip()[:200]
    anotar(tanda, fila)
    if rc != 0:
        print(f"DUDA {iid}: `elegir {iid} {eleg}` falló (rc {rc}): {out.strip()[:160]}")
        return "duda"
    print(f"ELEGIDA {iid} → {eleg} · {mot} ({seg} s)")
    return "elegido"


def alguien_espera_gpu():
    try:
        from scripts.comun import gpu_lock as G   # el MISMO módulo que usa leer_frames.local_cargar
    except Exception:   # noqa: BLE001
        return False
    import os
    if not G.ESPERANDO.is_dir():
        return False
    for m in G.ESPERANDO.glob("*.gpu"):
        pid = m.name.split(".")[0]
        if pid != str(os.getpid()) and G._pid_vivo(pid):
            return True
    return False


def vigilar(cada, seco, soltar_s, tanda=None):
    juez = Juez()
    dudas = set()   # una DUDA se avisa una vez por ítem (el coordinador la mira); no se reintenta en loop
    print(f"vigilando «Esperan elección» cada {cada} s (Ctrl+C corta) · seco={seco}")
    try:
        while True:
            try:
                f = estado_json()
            except Exception as e:   # noqa: BLE001
                print(f"~ estado: {e}"[:200])
                time.sleep(cada)
                continue
            fr = frenos(f)
            if fr:
                print(f"FRENO: espero sin tocar nada ({'; '.join(fr)})")
                juez.cerrar()
                time.sleep(max(cada, 60))
                continue
            if not f.get("claude_elige"):
                time.sleep(cada)
                continue
            pend = [o for o in esperan(f) if o.get("id") not in dudas]
            for o in pend:
                r = un_item(juez, o["id"], seco=seco, tanda=tanda)
                if r == "duda" or (seco and r == "elegido"):
                    dudas.add(o["id"])
                if r == "freno":
                    break
            if juez.carga:
                try:
                    from scripts.comun import gpu_lock as G
                    G.renovar()
                except Exception:   # noqa: BLE001
                    pass
                if alguien_espera_gpu() or (time.time() - juez.t_uso > soltar_s):
                    juez.cerrar()
            time.sleep(cada)
    except KeyboardInterrupt:
        pass
    finally:
        juez.cerrar()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("item", nargs="?", help="ítem que espera elección (c2-broll-B19 o c2B19)")
    ap.add_argument("--vigilar", action="store_true")
    ap.add_argument("--cada", type=float, default=20)
    ap.add_argument("--soltar", type=float, default=240, help="s sin ítems tras los que se suelta la GPU (default 240)")
    ap.add_argument("--elegir", action="store_true",
                    help="corre `elegir` de verdad (sin esto: SECO = decide y anota, no toca Flow; ver MEDIDO arriba)")
    ap.add_argument("--seco", action="store_true", help="(default) decide y anota, NO corre `elegir`")
    ap.add_argument("--probar", metavar="CAPTURA", help="offline: decide sobre una captura vieja (no toca el puente)")
    ap.add_argument("--tanda", help="carpeta de la tanda (default: la cola cargada; con --probar, obligatoria o H79)")
    ap.add_argument("--recortes", help="carpeta donde guardar los recortes de las candidatas (para mirar)")
    a = ap.parse_args(argv)
    a.seco = not a.elegir
    if a.vigilar:
        return vigilar(a.cada, a.seco, a.soltar, a.tanda)
    if not a.item:
        ap.error("falta ITEM (o --vigilar)")
    juez = Juez()
    try:
        if a.probar:
            tanda = a.tanda or "H79"
            item = item_de_cola(tanda, a.item)
            t0 = time.time()
            eleg, pun, mot, resp = evaluar(juez, Path(a.probar), item["pieza"] + item["etiqueta"], 3, item, a.recortes)
            print(json.dumps({"item": item["id"], "n": eleg, "votos": pun, "motivo": mot, "motivos_gemma": resp,
                              "seg": round(time.time() - t0, 1)}, ensure_ascii=False))
            return 0
        r = un_item(juez, a.item, seco=a.seco, tanda=a.tanda)
        return 0 if r in ("elegido", "no_espera") else 1
    finally:
        juez.cerrar()


if __name__ == "__main__":
    sys.exit(main())
