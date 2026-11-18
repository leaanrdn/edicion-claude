# -*- coding: utf-8 -*-
"""test_stickers_chips.py — P3 STICKERS-CHIPS (XCEPTION 17-11): `scripts/componer/emoji_sticker.py` (E01 sticker/emoji 3D en la
palabra, C02 emoji suelto en una posición dada) y `scripts/componer/chip_pildora.py` (C05 chips promo/ubicación/sonido/@marca/
verificado, C06 `lower_third`, I08 tarjeta `follow`). Regla 17-11: cada elemento entra EN la palabra textual que lo justifica
(`por`, resuelta contra timeline.json), nunca por ritmo/cuota; dos a < 2 s → AVISO. Forma copiada de test_zoom_palabra.py.

    python -P scripts/verificar/test_stickers_chips.py                 (rc 0 = todo verde)
    python -P scripts/verificar/test_stickers_chips.py --sin-reales    (sin el caso real H75 ad3)

1. SINTÉTICO (gris 1080x1920, prefijo 0,4 s, 33 palabras con texto real):
   - sin anclas → no escribe nada · `--sticker oreja zumba` → 1 entrada con `por`, desde = palabra + prefijo, hasta − desde = 1,5 s,
     .mov ProRes 4444 CON ALFA de round(dura·30) cuadros; cuadro 0 invisible (pop desde 0), cuadro 4 = ancho final 14 % (±3 px)
   - `--entrada resorte` → sobrepaso ≥ 1,05 en los cuadros 5-8 y asienta en el ancho · `--dura frase` → hasta = fin de la oración
   - ERROR (rc 2, no escribe): ancla que no está (con parecidas) · repetida sin #n (con candidatas) · emoji que no existe · ancho
     fuera de 6-24 · chip sin `por` · tipo de chip desconocido · lower_third sin texto o sin `fuente` (dato real)
   - «oído#2» elige la 2.ª · dos a < 2 s → AVISO spam (escribe igual) · --sugerir sólo imprime · re-correr = mismos bytes
   - chips de _edicion.json[ad1].chips: se FUSIONAN con los stickers (no los pisan) · promo naranja #FF8C00, alto 3,7 %, ancho 62 %,
     cuadro 0 = 25 % (chip_crece) · ubicación alto 3,2 %, último cuadro con alfa 0 (fade 7) · lower_third amarillo #F5CF3C sin caja
   - `--aplicar` = mismos cuadros que el video y cambia los píxeles de la caja del sticker
   - golden: los tipos de entradas.json que ya estaban dan la MISMA curva (respaldo _viejos/entradas.antes-xc-1711-p3.json)
2. REAL (H75 ad3, Mentra; lee final.mp4 / av_nosubs.mp4 sin tocarlos; los json se copian a un temporal):
   - sticker en «oído sensible» con pos sobre la cara → ERROR «tapa la cara»; con pos auto → su caja no toca la cara medida aparte
   - chip promo en «sesenta días de garantía» en y 78 % sobre el b-roll del frasco → ERROR «tapa el producto»; auto lo corre y su
     caja no toca el frasco medido aparte (YOLO bottle)
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
EMO = REPO / "scripts" / "componer" / "emoji_sticker.py"
CHIP = REPO / "scripts" / "componer" / "chip_pildora.py"
REAL = Path.home() / "Downloads" / "H75" / "ad3" / "edit"
PY = sys.executable
FPS = 30
PRE = 0.4
REALES = "--sin-reales" not in sys.argv
FALLAS = []
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "scripts" / "comun"))


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + (f"  ({str(info)[-500:]})" if not ok and str(info) else ""))
    if not ok:
        FALLAS.append(nombre)


def corre(script, edit, *extra):
    if not script.exists():
        return subprocess.CompletedProcess([], 2, f"no existe {script}", "")
    return subprocess.run([PY, "-P", str(script), str(edit), *extra], capture_output=True, text=True, encoding="utf-8",
                          errors="replace")


def lee(p, default=None):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else default


def byts(p):
    return Path(p).read_bytes() if Path(p).exists() else None


def g(t):
    return round(t * FPS) / FPS


def edicion(raiz, ad, d):
    (raiz / "_edicion.json").write_text(json.dumps({ad: d}, ensure_ascii=False), encoding="utf-8")


def probe(p, campos="pix_fmt,width,height"):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                        f"stream={campos},nb_read_packets", "-of", "json", str(p)], capture_output=True, text=True)
    return (json.loads(r.stdout or "{}").get("streams") or [{}])[0]


def cuadros_rgba(mov):
    """[np.uint8 HxWx4] de todos los cuadros del .mov (alfa incluido)."""
    i = probe(mov)
    w, h = int(i["width"]), int(i["height"])
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mov), "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    return a.reshape(-1, h, w, 4)


def ancho_alfa(fr, umbral=128):
    m = fr[..., 3] > umbral
    xs, ys = np.where(m.any(0))[0], np.where(m.any(1))[0]
    return (0, 0, 0, 0) if not len(xs) else (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1)


def cuadro_video(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(p), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt",
                        "rgb24", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080, 3)


GUION = ("Hola. Me zumba el oído todas las noches. El oído me pide silencio. ¿Dormís mal? Probá Mentra hoy mismo. "
         "Sesenta días de garantía. En la oficina también funciona. Gracias.")


def fixture():
    raiz = Path(tempfile.mkdtemp(prefix="test_stickers_"))
    E = raiz / "ad1" / "edit"
    E.mkdir(parents=True)
    words, t = [], 0.5
    for x in GUION.split():
        words.append({"take": 0, "text": x, "s": round(t, 3), "e": round(t + 0.32, 3)})
        t += 0.36 + (0.3 if x[-1] in ".?" else 0)
    out_end = round(t + 0.3 + PRE, 3)
    (E / "timeline.json").write_text(json.dumps({"out_end": out_end, "prefijo_s": PRE, "sufijo_s": 0.0, "words": words},
                                                ensure_ascii=False), encoding="utf-8")
    for n in ("final.mp4", "av_nosubs.mp4"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x707070:s=1080x1920:r={FPS}:d={out_end}",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(E / n)], check=True)
    return raiz, E, words


def palabra(words, txt, k=1):
    return [w for w in words if w["text"].strip(".,¿?") == txt][k - 1]


def sinteticos():
    raiz, E, words = fixture()
    PL = E / "stickers.json"
    try:
        # --- sin anclas → nada
        edicion(raiz, "ad1", {})
        r = corre(EMO, E)
        chk("sin anclas: rc 0 y no escribe stickers.json", r.returncode == 0 and not PL.exists(), r.stdout + r.stderr)

        # --- un sticker en la palabra
        r = corre(EMO, E, "--sticker", "oreja", "zumba")
        P = lee(PL, [])
        chk("--sticker oreja zumba: rc 0 + 1 entrada", r.returncode == 0 and len(P) == 1, r.stdout + r.stderr)
        if P:
            e = P[0]
            s = palabra(words, "zumba")["s"]
            chk("entrada con por/_por/clase", e.get("por") == "zumba" and e.get("_por") == "emoji_sticker" and e.get("emoji") == "oreja", e)
            chk("desde = palabra + prefijo (a la grilla)", abs(e["desde"] - (g(s) + PRE)) < 0.02, (e["desde"], g(s) + PRE))
            chk("hasta − desde = 1,5 s (efímero)", abs(e["hasta"] - e["desde"] - 1.5) < 0.02, (e["desde"], e["hasta"]))
            chk("post_fx overlay_card con imagen/desde/hasta/x/y", (e.get("post_fx") or {}).get("paso") == "overlay_card"
                and all(k in e["post_fx"] for k in ("imagen", "desde", "hasta", "x", "y")), e.get("post_fx"))
            mov = E / e["mov"]
            i = probe(mov)
            chk(".mov ProRes 4444 con alfa", i.get("pix_fmt", "").startswith("yuva"), i)
            n = round((e["hasta"] - e["desde"]) * FPS)
            chk(f".mov de round(dura·30) = {n} cuadros", int(i.get("nb_read_packets", -1)) == n, i)
            fr = cuadros_rgba(mov)
            chk("cuadro 0 casi invisible (pop desde 0)", fr[0][..., 3].max() < 60, fr[0][..., 3].max())
            b4, bz = ancho_alfa(fr[4]), ancho_alfa(fr[-1])
            ancho = round(0.14 * 1080)
            chk(f"cuadro 4 = ancho final {ancho} px (±3)", abs((b4[2] - b4[0]) - ancho) <= 3 and abs((bz[2] - bz[0]) - ancho) <= 3,
                (b4, bz))
            caja = e.get("caja") or [0, 0, 0, 0]
            chk("caja = donde queda el sticker en el cuadro (±4 px)", abs(e["x"] + b4[0] - caja[0]) <= 4 and abs(e["y"] + b4[1] - caja[1]) <= 4,
                (e["x"], e["y"], b4, caja))
        uno = byts(PL)
        r = corre(EMO, E, "--sticker", "oreja", "zumba")
        chk("re-correr = mismos bytes", r.returncode == 0 and byts(PL) == uno, r.stdout + r.stderr)

        # --- errores: no escriben
        for nombre, args, pista in (
                ("ancla que no está → parecidas", ("--sticker", "oreja", "zumbido"), "Parecidas"),
                ("repetida sin #n → candidatas", ("--sticker", "oreja", "oído"), "2 veces"),
                ("emoji que no existe → lista", ("--sticker", "unicornio", "zumba"), "oreja"),
                ("ancho fuera de 6-24", ("--sticker", "oreja", "zumba", "--ancho", "30"), "6"),
                ("pos desconocida", ("--sticker", "oreja", "zumba", "--pos", "arribita"), "sup-der")):
            r = corre(EMO, E, *args)
            chk(f"ERROR {nombre} (rc 2, no escribe)", r.returncode == 2 and pista in r.stdout and byts(PL) == uno, r.stdout + r.stderr)

        # --- #n, frase, resorte, spam
        r = corre(EMO, E, "--sticker", "oreja", "oído#2", "--entrada", "resorte", "--dura", "frase")
        P = lee(PL, [])
        if r.returncode == 0 and len(P) == 1:
            e = P[0]
            chk("«oído#2» elige la 2.ª", abs(e["desde"] - (g(palabra(words, "oído", 2)["s"]) + PRE)) < 0.02, e["desde"])
            fin_or = palabra(words, "silencio")["e"]
            chk("dura frase = hasta el fin de la oración", abs(e["hasta"] - (g(fin_or) + PRE)) < 0.04, (e["hasta"], fin_or + PRE))
            fr = cuadros_rgba(E / e["mov"])
            an = [ancho_alfa(f)[2] - ancho_alfa(f)[0] for f in fr[:12]]
            fin = an[-1]
            chk("resorte: sobrepaso ≥ 1,05 en cuadros 5-8 y asienta", max(an[5:9]) >= 1.05 * fin and abs(fin - round(0.14 * 1080)) <= 3, an)
        else:
            chk("oído#2 resorte frase: rc 0", False, r.stdout + r.stderr)
        r = corre(EMO, E, "--sticker", "oreja", "zumba", "--sticker", "luna", "noches")
        chk("dos a < 2 s → AVISO spam (escribe igual)", r.returncode == 0 and "AVISO spam" in r.stdout and len(lee(PL, [])) == 2,
            r.stdout + r.stderr)
        antes = byts(PL)
        r = corre(EMO, E, "--sugerir")
        chk("--sugerir imprime candidatas y no escribe", r.returncode == 0 and "candidatas" in r.stdout and byts(PL) == antes,
            r.stdout + r.stderr)

        # --- chips desde _edicion.json (se fusionan con los stickers)
        chips = [{"tipo": "promo", "texto": "60 DÍAS DE GARANTÍA", "por": "Sesenta días de garantía"},
                 {"tipo": "ubicacion", "texto": "En la oficina", "por": "En la oficina"},
                 {"tipo": "lower_third", "texto": "Dra. Ana Pérez", "texto2": "Otorrinolaringóloga", "por": "Probá Mentra",
                  "fuente": "test sintético"}]
        edicion(raiz, "ad1", {"chips": chips})
        r = corre(CHIP, E)
        P = lee(PL, [])
        mios = [e for e in P if e.get("_por") == "chip_pildora"]
        chk("chips de _edicion.json: rc 0, 3 chips + los 2 stickers intactos", r.returncode == 0 and len(mios) == 3
            and len([e for e in P if e.get("_por") == "emoji_sticker"]) == 2, r.stdout + r.stderr)
        por_tipo = {e.get("tipo"): e for e in mios}
        if "promo" in por_tipo:
            e = por_tipo["promo"]
            fr = cuadros_rgba(E / e["mov"])
            b0, bz = ancho_alfa(fr[0]), ancho_alfa(fr[-1])
            w, h = bz[2] - bz[0], bz[3] - bz[1]
            chk("promo: ancho 62 % (±8 px) y alto 3,7 % (±3 px)", abs(w - 0.62 * 1080) <= 8 and abs(h - 0.037 * 1920) <= 3, (w, h))
            chk("promo: cuadro 0 = 25 % (chip_crece)", abs((b0[2] - b0[0]) - 0.25 * w) <= 8, (b0, w))
            op = fr[-1][fr[-1][..., 3] > 250][:, :3].astype(int)
            q = (op // 8) * 8
            vals, cnt = np.unique(q, axis=0, return_counts=True)
            moda = vals[cnt.argmax()] + 4
            chk("promo: color dominante ≈ #FF8C00", np.abs(moda - np.array([255, 140, 0])).max() <= 14, moda)
            chk("promo: entra en «Sesenta días…»", abs(e["desde"] - (g(palabra(words, "Sesenta")["s"]) + PRE)) < 0.02, e["desde"])
        if "ubicacion" in por_tipo:
            e = por_tipo["ubicacion"]
            fr = cuadros_rgba(E / e["mov"])
            b = ancho_alfa(fr[len(fr) // 2])
            chk("ubicación: alto 3,2 % (±3 px)", abs((b[3] - b[1]) - 0.032 * 1920) <= 3, b)
            chk("ubicación: sale en fade (último cuadro alfa ≈ 0, 8 antes opaco)", fr[-1][..., 3].max() <= 12
                and fr[-8][..., 3].max() >= 240, (fr[-1][..., 3].max(), fr[-8][..., 3].max()))
        if "lower_third" in por_tipo:
            e = por_tipo["lower_third"]
            fr = cuadros_rgba(E / e["mov"])
            f = fr[len(fr) // 2]
            op = f[f[..., 3] > 240][:, :3].astype(int)
            amar = (np.abs(op - np.array([245, 207, 60])).max(axis=1) <= 18).sum()
            b = ancho_alfa(f)
            lleno = (f[b[1]:b[3], b[0]:b[2], 3] > 128).mean() if b[2] > b[0] else 1
            chk("lower_third: letras amarillas #F5CF3C y SIN caja (relleno < 45 %)", amar > 500 and lleno < 0.45, (amar, round(float(lleno), 2)))
        uno = byts(PL)
        for nombre, d, pista in (("chip sin por", [{"tipo": "promo", "texto": "X"}], "por"),
                                 ("tipo desconocido", [{"tipo": "banner", "texto": "X", "por": "Gracias"}], "promo"),
                                 ("lower_third sin texto", [{"tipo": "lower_third", "por": "Gracias", "fuente": "x"}], "texto"),
                                 ("lower_third sin fuente (dato real)", [{"tipo": "lower_third", "texto": "Dr. X", "por": "Gracias"}], "fuente")):
            edicion(raiz, "ad1", {"chips": d})
            r = corre(CHIP, E)
            chk(f"ERROR {nombre} (rc 2, no escribe)", r.returncode == 2 and pista in r.stdout and byts(PL) == uno, r.stdout + r.stderr)
        r = corre(CHIP, E, "--tipo", "lower_third", "--texto", "Dra. Ana Pérez", "--texto2", "Otorrino", "--fuente", "test",
                  "--por", "Gracias", "--probar")
        chk("--tipo lower_third por CLI (--probar no escribe)", r.returncode == 0 and byts(PL) == uno, r.stdout + r.stderr)

        # --- aplicar
        out = raiz / "aplicado.mp4"
        r = corre(EMO, E, "--aplicar", "--video", str(E / "final.mp4"), "--out-video", str(out))
        okr = r.returncode == 0 and out.exists()
        chk("--aplicar: rc 0", okr, r.stdout + r.stderr)
        if okr:
            a, b = probe(E / "final.mp4"), probe(out)
            chk("--aplicar: mismos cuadros", a.get("nb_read_packets") == b.get("nb_read_packets"), (a, b))
            e = [x for x in lee(PL) if x.get("emoji") == "oreja"][0]
            x0, y0, x1, y1 = [int(v) for v in e["caja"]]
            t = e["desde"] + 0.5
            d = np.abs(cuadro_video(out, t)[y0:y1, x0:x1].astype(int) - cuadro_video(E / "final.mp4", t)[y0:y1, x0:x1].astype(int)).mean()
            chk("--aplicar: el sticker está en su caja", d > 15, round(float(d), 1))
    finally:
        shutil.rmtree(raiz, ignore_errors=True)


def golden():
    from comun import entradas as EN
    viejo = lee(REPO / "scripts" / "comun" / "decisiones" / "_viejos" / "entradas.antes-xc-1711-p3.json", None)
    nuevo = lee(REPO / "scripts" / "comun" / "decisiones" / "entradas.json")
    if viejo is None:
        chk("golden: respaldo de entradas.json", False, "falta _viejos/entradas.antes-xc-1711-p3.json")
        return
    chk("golden: los tipos que ya estaban quedan IGUALES", all(nuevo["tipos"].get(k) == v for k, v in viejo["tipos"].items()))
    chk("golden: EN.tipos('texto') igual", EN.tipos("texto") == tuple(k for k, v in viejo["tipos"].items() if "texto" in v["aplica"]))
    faltan = [k for k in ("overlay_pop", "overlay_resorte", "chip_crece", "chip_baja", "overlay_sube", "overlay_sube_blur")
              if k not in EN.tipos("overlay") + EN.tipos("chip")]
    chk("entradas.json tiene las curvas de P3 (pop/resorte/chip_crece/chip_baja/sube/sube_blur)", not faltan, faltan)


def reales():
    if not (REAL / "final.mp4").exists():
        print("   (sin H75 ad3: salteo los reales)")
        return
    import cv2
    from comun import zonas as Z
    raiz = Path(tempfile.mkdtemp(prefix="test_stickers_real_"))
    E = raiz / "ad3" / "edit"
    E.mkdir(parents=True)
    try:
        for p in REAL.glob("*.json"):
            shutil.copy2(p, E / p.name)
        V = ["--video", str(REAL / "final.mp4")]
        r = corre(EMO, E, "--sticker", "oreja", "oído sensible", "--pos", "0.55,0.25", *V)
        chk("REAL: sticker sobre la cara → ERROR «tapa la cara»", r.returncode == 2 and "tapa la cara" in r.stdout, r.stdout + r.stderr)
        r = corre(EMO, E, "--sticker", "oreja", "oído sensible", *V)
        P = lee(E / "stickers.json", [])
        chk("REAL: sticker auto rc 0", r.returncode == 0 and len(P) == 1, r.stdout + r.stderr)
        if P:
            e = P[0]
            det = Z.detector_caras()
            peor = 9e9
            for t in np.arange(e["desde"], e["hasta"], 0.25):
                rgb = cv2.resize(cuadro_video(REAL / "final.mp4", float(t)), (540, 960), interpolation=cv2.INTER_AREA)
                for f in Z.caras_grandes(det, rgb):
                    for _, caja, _m in Z.cajas_de_cara(f):
                        peor = min(peor, Z.holgura(e["caja"], caja))
            chk("REAL: el sticker auto no toca la cara (holgura ≥ 28 px)", peor >= 28, (e["caja"], peor))
        r = corre(CHIP, E, "--chip", "promo", "60 DÍAS DE GARANTÍA", "sesenta días de garantía", "--pos", "0.5,0.78", *V)
        chk("REAL: promo en y 78 % sobre el frasco → ERROR «tapa el producto»", r.returncode == 2 and "tapa el producto" in r.stdout,
            r.stdout + r.stderr)
        r = corre(CHIP, E, "--chip", "promo", "60 DÍAS DE GARANTÍA", "sesenta días de garantía", *V)
        P = [x for x in lee(E / "stickers.json", []) if x.get("_por") == "chip_pildora"]
        chk("REAL: promo auto rc 0 (se corre)", r.returncode == 0 and len(P) == 1, r.stdout + r.stderr)
        if P:
            e = P[0]
            from ultralytics import YOLO
            m = YOLO(str(REPO / "modelos" / "yolov8s.pt"))
            peor = 9e9
            for t in np.arange(e["desde"], e["hasta"], 0.25):
                fr = cuadro_video(REAL / "final.mp4", float(t))
                for b in m.predict(fr[..., ::-1], classes=[39], conf=0.35, verbose=False)[0].boxes.xyxy.tolist():
                    peor = min(peor, Z.holgura(e["caja"], b))
            chk("REAL: la promo auto no toca el frasco (YOLO bottle)", peor > 0, (e["caja"], peor))
    finally:
        shutil.rmtree(raiz, ignore_errors=True)


if __name__ == "__main__":
    sinteticos()
    golden()
    if REALES:
        reales()
    print("\n== TODO PASA" if not FALLAS else f"\n== {len(FALLAS)} FALLA(N): " + " · ".join(FALLAS))
    sys.exit(1 if FALLAS else 0)
