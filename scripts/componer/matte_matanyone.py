"""matte_matanyone.py — quitar el fondo de un video dejando la PERSONA y lo que tenga EN LA MANO (MatAnyone 2).

Leandro 30-09: MatAnyone 2 (CVPR 2026) es el motor de recorte de video, uso sólo en creación de videos.
A diferencia de `matte_pip.py` (rembg cuadro por cuadro, `u2net_human_seg` pierde el frasco y el borde
tiembla), MatAnyone parte de la máscara del PRIMER cuadro y la sigue con memoria: lo que esté en esa
máscara (persona + gotero/frasco/lapicera) se mantiene todo el video, con borde fino de pelo y dedos.

Corre en el venv `.venv-matanyone` (reusa el torch CUDA del Python 3.12 del sistema, igual que `.venv-voz`):
    .venv-matanyone/env/Scripts/python scripts/componer/matte_matanyone.py <video> [opciones]

Opciones:
    --mascara PNG   máscara del 1er cuadro hecha a mano (blanco = se queda). Sin ella se arma sola con
                    rembg `isnet-general-use` (objeto destacado: persona + lo que tiene en la mano).
    --solo-persona  máscara automática con `u2net_human_seg` (deja afuera los objetos).
    --desde N       cuadro donde arranca (la máscara se toma de ESE cuadro; útil si el objeto entra tarde).
    --max 720       lado corto al que se procesa (la alfa vuelve al tamaño original). 8 GB de VRAM: ≤1080.
    --out DIR       carpeta de salida (default: junto al video).
    --rgba          además un .mov con transparencia (ProRes 4444) para usar fuera del pipeline.
    --sin-placa     sin la limpieza por placa de fondo (ver `placa_de_fondo`).
    --sin-verde     no escribir `<nombre>_verde.mp4` (la muestra sobre verde para mirar a ojo).
    --solo-mascara  sólo decide la máscara de arranque e imprime cada objeto (+ entra / - afuera, y por qué).
DEFAULT (Leandro 09-10 02:25, «RVM + SAM estandarizalo; el sistema viejo dejalo dormido»): RVM (10 ms/cuadro) en el
clip ENTERO; en los tramos con objeto en mano (pose + isnet cada 6 cuadros, reglas de `acepta`; ±0,5 s) la alfa es
RVM ∪ capa objeto de SAM 2.1 tiny (`capa_objeto.seguir_objeto`, máscara de arranque de ESE cuadro) con el hueco del
frasco tapado (`capa_objeto.unir_capas`); fundido de alfa de 5 cuadros en los bordes. Misma salida y mismos cuadros.
Sin objeto en todo el clip no carga SAM ni MatAnyone. Enchufe del motor: `alfa_objeto_tramo(a, motor, ini, fin, ...)`.
    SAM SÓLO EN EL 1.er TRAMO con producto (Leandro 09-10): los tramos posteriores con objeto van con RVM solo
                    (frasco ~31 % ahí). Opt-in para volver a todos: `--sam-todos-los-tramos`.
    --rapido        alias del default (no hace falta).
    --motor-objeto  `sam` (default) | `matanyone` (DORMIDO: MatAnyone sólo en los tramos con objeto).
    --sistema-viejo DORMIDO, NO USAR salvo pedido de Leandro: MatAnyone 2 sobre el clip entero (el recorte de antes,
                    101 s por 6 s de video). `--mascara PNG` lo activa solo (la máscara a mano es de un cuadro).
PERSONA = RVM (Robust Video Matting, 6 ms/cuadro): en el análisis (máscara de arranque, placa, control) y en
`limite_persona`, que corre junto a MatAnyone y no deja que la alfa salga de la persona + 4 px salvo los objetos
en mano (seguidos cuadro a cuadro). Arregló el techo pegado a la cabeza y el fantasma de las manos (LEJO F8).
CONTROL FINAL (30-09): en las ~30 muestras del análisis compara la alfa contra persona y objeto en mano:
objeto cubierto <75 %, hueco de persona o fondo colado >2 % del cuadro → `!!`.
AUTÓNOMO: corre solo el gate `alfa_parpadeo.py` (¿algo entra/sale del recorte?), una pasada; la última línea
dice `OK: recorte estable` o `!! …` y el código de salida lo repite (0 / 1). No hace falta mirar frames.
Sale `<nombre>_alfa.mp4` (gris, mismo fps y MISMA cantidad de cuadros → sirve a `marco_pip.py` con
`alphamerge`, igual que `_compose/matte.mp4`) y `<nombre>_mascara0.png` (la máscara de arranque, para
revisar en texto: % del cuadro cubierto). Modelo en `.venv-matanyone/modelos/`.
"""
import argparse
import subprocess
import sys
import time
import warnings
from pathlib import Path

import truststore

warnings.filterwarnings("ignore")  # nanmedian de píxeles sin placa y avisos de torch: ruido en el log
truststore.inject_into_ssl()  # esta PC inspecciona HTTPS: la descarga del modelo usa el almacén de Windows

import numpy as np  # noqa: E402
import torch  # noqa: E402
from PIL import Image  # noqa: E402
import torch.nn.functional as F  # noqa: E402

from matanyone2.inference.inference_core import InferenceCore  # noqa: E402
from matanyone2.utils.download_util import load_file_from_url  # noqa: E402
from matanyone2.utils.get_default_model import get_matanyone2_model  # noqa: E402
from matanyone2.utils.inference_utils import gen_dilate, gen_erosion  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
MODELOS = RAIZ / ".venv-matanyone" / "modelos"
URL = "https://github.com/pq-yang/MatAnyone2/releases/download/v1.0.0/matanyone2.pth"
WARMUP = 10
UMBRAL_PLACA = 14  # diferencia máx. (0-255, suavizada 5 px) para «se ve igual que el fondo»


def probe(src):
    """Ancho y alto TAL COMO LOS ENTREGA ffmpeg (ya rotados). ⛔ Los crudos de celular (LEJO F1-F8, 30-09) son
    verticales guardados como 1920x1080 con rotación −90: sin esto los cuadros llegaban desarmados a MatAnyone y
    la alfa se «derramaba» al 90 % del cuadro."""
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate,avg_frame_rate:stream_side_data=rotation", "-of", "json",
                        str(src)], capture_output=True, text=True).stdout
    import json
    st = json.loads(o)["streams"][0]
    W, H = int(st["width"]), int(st["height"])
    rot = next((int(sd.get("rotation", 0)) for sd in st.get("side_data_list", []) if "rotation" in sd), 0)
    if abs(rot) % 180 == 90:
        W, H = H, W
    # ⛔ el ritmo REAL es avg_frame_rate: LEJO F8 dice r_frame_rate 179/6 (29,833) y corre a 29,863 → con r_frame_rate
    # la alfa quedaba 3,4 cuadros atrasada al final y la mano se veía «desfasada» (Leandro 30-09)
    fps = st.get("avg_frame_rate", "0/0")
    return W, H, fps if fps not in ("0/0", "0/1") else st["r_frame_rate"]


def ritmo_parejo(src, out_dir):
    """Si el crudo tiene cuadros de verdad IRREGULARES (celular), devuelve una copia de ritmo fijo en `out_dir` y se
    trabaja sobre ella (así video y alfa van cuadro a cuadro); si es parejo, devuelve el mismo `src`."""
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time",
                        "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout
    t = np.sort(np.array([float(x.strip().rstrip(",")) for x in o.splitlines() if x.strip().rstrip(",")]))
    dt = np.diff(t)
    if len(dt) < 2 or dt.max() <= 1.25 * np.median(dt):
        return src
    W, H, fps = probe(src)
    cfr = Path(out_dir) / f"{Path(src).stem}_cfr.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", f"fps={fps}", "-c:v", "libx264", "-crf", "14",
                    "-c:a", "copy", str(cfr)], check=True)
    print(f"  ⚠ ritmo irregular (intervalos {dt.min() * 1000:.0f}-{dt.max() * 1000:.0f} ms) → se trabaja sobre {cfr.name}"
          " (usar ESE video con la alfa)")
    return cfr


SESIONES = {}


POSE = []
OBJ_MAX_PCT = 3.0  # un objeto en mano ocupa poco del cuadro; la mesa/el mueble, mucho (R68: mesa 7 %, gotero 1,8 %)
CONTACTO_MAX = 0.25  # y toca un tramo corto del borde; la mesa se apoya a lo largo (R68: 64 % del lado de abajo)


def rembg_mask(im, modelo):
    from rembg import new_session, remove
    if modelo not in SESIONES:
        SESIONES[modelo] = new_session(modelo)
    return np.asarray(remove(Image.fromarray(im), session=SESIONES[modelo], only_mask=True).convert("L")) > 127


def munecas(f):
    """Muñecas (keypoints 9 y 10 de `yolov8n-pose.pt`, en la raíz del proyecto) de todas las personas, y si
    FALTA alguna con su hombro a la vista: la mano está fuera del cuadro o tapada — justo el caso del frasco
    cortado por el borde (gotero recortado a la izquierda, 30-09: la muñeca quedó afuera)."""
    if not POSE:
        from ultralytics import YOLO
        POSE.append(YOLO(str(RAIZ / "yolov8n-pose.pt")))
    r = POSE[0](np.ascontiguousarray(f[..., ::-1]), verbose=False)[0]
    if r.keypoints is None or r.keypoints.xy.shape[1] < 11:
        return [], True
    xy = r.keypoints.xy.cpu().numpy()
    cf = r.keypoints.conf.cpu().numpy() if r.keypoints.conf is not None else np.ones(xy.shape[:2])
    # (0,0) = punto inválido de YOLO: en un plano cerrado (GON H4-D) devolvía la muñeca ahí con confianza y el gotero
    # quedaba «lejos de las muñecas»
    vistas = [(float(xy[p, j, 0]), float(xy[p, j, 1])) for p in range(len(xy)) for j in (9, 10)
              if cf[p, j] > 0.3 and (xy[p, j, 0] > 1 or xy[p, j, 1] > 1)]
    falta = any(cf[p, j - 4] > 0.5 and cf[p, j] <= 0.3 for p in range(len(xy)) for j in (9, 10))
    return vistas, falta


RVM = []
MARGEN_PX = 4          # margen alrededor de la persona de RVM (a 720 de lado corto) que la alfa puede ocupar
OBJ_NUEVO_PCT = 0.2    # un objeto que APARECE junto a una muñeca a mitad del clip: al menos este % del cuadro
FALTA_REANCLA = 0.01   # si a la alfa le falta persona de RVM por más de esto (1 % del cuadro) → completar + reanclar
FALTA_PARCHE = 0.0025  # …o si falta un parche suelto de persona de al menos este % (0,25 %)
BORDE_PX = 12          # franja del contorno (a 720) donde se descontamina el color del fondo
CONTRASTE_MIN = (40 / 255) ** 2  # |Fin−B|² mínimo para descontaminar (piel contra pared beige: no se toca)
PASO_OBJ = 6         # cada cuántos cuadros (~0,2 s) se buscan objetos que ENTRAN en la mano (isnet, ~0,3 s c/u)


# DETECTOR DEL PRIMER TRAMO CON PRODUCTO (10-10, default): YOLO COCO v8s (clase botella/vaso/celular/jarrón) sobre el RECORTE
# de la persona (caja de la alfa de RVM + 25 %), 640 px, cada YOLO_PASO cuadros (~4 ms/cuadro del clip). Reemplaza a isnet(CPU,
# ~510 ms por cuadro mirado) + pose, que era ciego en H4-N/SUSC. El viejo queda detrás de `--detector isnet`.
YOLO_PESOS = MODELOS / "yolov8s.pt"
YOLO_CLASES = [39, 41, 67, 75]   # bottle, cup, cell phone, vase
YOLO_PASO = 3
YOLO_CONF = 0.25
YOLO_SOLAPE = 0.15      # la caja debe solapar ≥15 % con la persona (alfa RVM)
YOLO_UNIR_S = 1.0       # aciertos a menos de esto (segundos) son el MISMO tramo (SUSC con paso 3: huecos de hasta 0,7 s)
YOLO_MIN_ACIERTOS = 2   # un acierto suelto no es tramo (GOTAS/F4: 1-2 sueltos, falsos)
YOLO_ARRANQUE = 4       # la caja de arranque de SAM = la de mayor confianza entre los primeros N aciertos del tramo
YOLO = []
YOLO_MS = []            # ms de cada llamada a YOLO (informe)


def modelo_yolo():
    if not YOLO:
        from ultralytics import YOLO as _Y
        YOLO.append(_Y(str(YOLO_PESOS)))
    return YOLO[0]


def yolo_objeto(f, alfa8, pw, ph):
    """(conf, [x0,y0,x1,y1] en pw×ph) del mejor objeto de interés pegado a la persona, o None. `f` rgb, `alfa8` uint8 de RVM."""
    ys, xs = np.nonzero(alfa8[::4, ::4] > 127)
    if len(ys) < 12:
        return None
    x0, x1, y0, y1 = xs.min() * 4, xs.max() * 4, ys.min() * 4, ys.max() * 4
    mx, my = int((x1 - x0) * 0.25), int((y1 - y0) * 0.25)
    x0, y0, x1, y1 = max(0, x0 - mx), max(0, y0 - my), min(pw, x1 + mx), min(ph, y1 + my)
    m = modelo_yolo()
    t = time.perf_counter()
    r = m.predict(np.ascontiguousarray(f[y0:y1, x0:x1, ::-1]), imgsz=640, conf=YOLO_CONF, classes=YOLO_CLASES,
                  verbose=False, half=torch.cuda.is_available(), device=0 if torch.cuda.is_available() else "cpu")[0]
    YOLO_MS.append(1000 * (time.perf_counter() - t))
    mejor = None
    for s, q in zip(r.boxes.conf.cpu().numpy(), r.boxes.xyxy.cpu().numpy()):
        xa, ya = max(0, int(round(q[0] + x0))), max(0, int(round(q[1] + y0)))
        xb, yb = min(pw, int(round(q[2] + x0))), min(ph, int(round(q[3] + y0)))
        if xb > xa and yb > ya and (alfa8[ya:yb, xa:xb] > 127).mean() >= YOLO_SOLAPE and (mejor is None or s > mejor[0]):
            mejor = (float(s), [xa, ya, xb, yb])
    return mejor


def tramos_yolo(ac, n, fps):
    """aciertos [(cuadro, conf, caja)] → [(ini, fin, k_arranque, caja)] por rachas (huecos ≤ YOLO_UNIR_S, ≥ YOLO_MIN_ACIERTOS).
    ini/fin con ±MARGEN_S (fin + YOLO_PASO); k/caja = el acierto de mayor confianza entre los primeros YOLO_ARRANQUE."""
    unir, marg = round(YOLO_UNIR_S * _fps_num(fps)), round(MARGEN_S * _fps_num(fps))
    rachas, run = [], []
    for x in ac:
        if run and x[0] - run[-1][0] > unir:
            rachas.append(run)
            run = []
        run.append(x)
    if run:
        rachas.append(run)
    out = []
    for run in rachas:
        if len(run) < YOLO_MIN_ACIERTOS:
            continue
        b = max(run[:YOLO_ARRANQUE], key=lambda r: r[1])
        out.append((max(0, run[0][0] - marg), min(n, run[-1][0] + YOLO_PASO + marg), b[0], b[2]))
    return out


def modelo_rvm(dev):
    """Robust Video Matting mobilenetv3 (15 MB, en `.venv-matanyone/modelos/hub`), cargado UNA vez."""
    if not RVM:
        torch.hub.set_dir(str(MODELOS / "hub"))
        RVM.append(torch.hub.load("PeterL1n/RobustVideoMatting", "mobilenetv3", trust_repo=True).eval().to(dev))
    return RVM[0]


def persona_rvm(src, desde, pw, ph, indices):
    """PERSONA con Robust Video Matting (mobilenetv3, 15 MB, ~6 ms/cuadro): recorre el clip ENTERO de corrido (tiene
    memoria entre cuadros) y devuelve {índice: (cuadro rgb, máscara)} de los índices pedidos. El 1er cuadro se repite
    10 veces para que la memoria arranque asentada (como el calentamiento de MatAnyone).
    ⛔ Reemplaza a `u2net_human_seg` en el análisis (30-09, LEJO F8): u2net tomaba como «pelo» un pedazo de TECHO de
    madera pegado a la cabeza (y ~4,5 % del cuadro de fondo alrededor en el cuadro 0) → entraba a la máscara de
    arranque y la placa nunca lo veía como fondo; Leandro lo vio en la muestra. RVM coincide con la alfa de
    MatAnyone ±0,1 % y deja el techo afuera."""
    m = modelo_rvm("cuda" if torch.cuda.is_available() else "cpu")
    dev = next(m.parameters()).device
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-vf",
                            f"select=gte(n\\,{desde}),scale={pw}:{ph}:flags=area", "-vsync", "0", "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    fb, falta, out, rec, n = pw * ph * 3, set(indices), {}, [None] * 4, 0
    with torch.no_grad():
        while falta:
            b = dec.stdout.read(fb)
            if len(b) < fb:
                break
            f = np.frombuffer(b, np.uint8).reshape(ph, pw, 3)
            x = torch.from_numpy(f.copy()).to(dev).permute(2, 0, 1)[None].float() / 255
            for _ in range(10 if n == 0 else 1):
                _, pha, *rec = m(x, *rec, downsample_ratio=0.4)
            if n in falta:
                out[n] = (f, (pha[0, 0] > 0.5).cpu().numpy())
                falta.discard(n)
            n += 1
    dec.kill()
    return out


def candidatos(f, solo_persona, h=None):
    """Persona (la de RVM si viene `h`; si no, u2net_human_seg) y los objetos que `isnet-general-use` suma PEGADOS a
    ella (cada uno con su bbox, si toca el borde, si está junto a una muñeca y su % del cuadro)."""
    from scipy import ndimage
    h = rembg_mask(f, "u2net_human_seg") if h is None else h
    if solo_persona:
        return h, []
    extra = ndimage.binary_opening(rembg_mask(f, "isnet-general-use") & ~h, iterations=3)
    cerca = ndimage.binary_dilation(h, iterations=15)
    wr, falta = munecas(f)
    radio = 0.15 * min(f.shape[:2])  # 0,10 dejaba afuera el gotero de R68 (a 73 px de la muñeca con radio 72)
    lab, _ = ndimage.label(extra)
    objs = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        c = lab == i
        if c.sum() < 500 or not (c & cerca).any():
            continue
        borde = sl[0].start == 0 or sl[1].start == 0 or sl[0].stop == c.shape[0] or sl[1].stop == c.shape[1]
        ys, xs = np.nonzero(c)
        mano = any(np.min((xs - x) ** 2 + (ys - y) ** 2) < radio ** 2 for x, y in wr)
        if borde and falta:
            mano = True  # la mano que lo sostiene quedó fuera del cuadro (sólo para lo que toca el borde)
        # CONTACTO: qué fracción del lado del cuadro ocupa (el lado donde más toca). Mesa R68: 64 %; frasco cortado: poco
        contacto = max(c[0].mean(), c[-1].mean(), c[:, 0].mean(), c[:, -1].mean())
        objs.append(dict(m=c, borde=borde, mano=mano, pct=100 * c.mean(), contacto=float(contacto),
                         bb=f"x{sl[1].start}-{sl[1].stop} y{sl[0].start}-{sl[0].stop}"))
    return h, objs


def analizar(src, desde, pw, ph, solo_persona, muestras=30):
    """Una pasada sobre ~30 cuadros → (máscara de arranque, placa de fondo).

    PLACA: cómo se ve cada píxel cuando no lo tapa la persona NI un posible objeto en mano (mediana). Donde es
    confiable, lo que se ve igual que la placa es fondo en TODO el clip (Leandro 30-09: la mesa no entra ni
    sale). None si la cámara se mueve.
    MÁSCARA (cuadro `desde`): persona + objetos pegados a ella y junto a una MUÑECA (≤15 % del lado corto): LEJO F7
    30-09 metía madera del fondo pegada a la cabeza con la regla vieja «pegado y sin tocar el borde». El que
    TOCA el borde (mesa… o el frasco cortado por el cuadro) entra sólo si está junto a una MUÑECA, es chico
    (<3 %) y toca un tramo corto del borde (<25 % del lado). La mesa: grande y apoyada a lo largo → afuera.
    (Descartado 30-09: «¿se ve igual en las otras muestras?» — en clips de Veo la mesa dio 34 % quieta.)
    Antes (30-09) todo lo del borde quedaba afuera y el frasco cortado por el cuadro se perdía."""
    from scipy import ndimage
    n = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                            "stream=nb_read_packets", "-of", "csv=p=0", str(src)],
                           capture_output=True, text=True).stdout.strip().rstrip(",")) - desde
    k = max(1, n // muestras)
    rv = persona_rvm(src, desde, pw, ph, range(0, n, k))
    idx = sorted(rv)
    fr = np.stack([rv[i][0] for i in idx])
    # float16: la pila de 30 cuadros en float32 eran ~330 MB y la corrida moría por memoria cuando otra sesión
    # ocupaba la PC (30-09)
    pila = np.full(fr.shape, np.nan, np.float16)
    pila_cruda = np.full(fr.shape, np.nan, np.float16)  # el FONDO REAL sin suavizar (descontaminar bordes)
    suave = [ndimage.uniform_filter(f.astype(np.float32), size=(5, 5, 1)) for f in fr]
    h0 = objs0 = None
    muestras_obj = []  # (cuadro, persona, objetos) → las decisiones van DESPUÉS de la placa (`acepta` la usa)
    for i, f in enumerate(fr):
        h, objs = candidatos(f, solo_persona, rv[idx[i]][1])
        if i == 0:
            h0, objs0 = h, objs
        muestras_obj.append((i, np.packbits(h), [dict(o, m=np.packbits(o["m"])) for o in objs]))
        per = h.copy()
        for o in objs:
            if o["mano"] or not o["borde"]:
                per |= o["m"]
        per = ndimage.binary_dilation(per, iterations=12)
        pila[i][~per] = suave[i][~per]
        pila_cruda[i][~per] = f[~per]
    validos = (~np.isnan(pila[..., 0])).sum(0)
    placa = np.nanmedian(pila, axis=0)
    ok = validos >= max(5, len(fr) // 5)
    desvio = np.nanmedian(np.abs(pila - placa[None]).max(axis=3), axis=0)
    mov = float(np.median(desvio[ok])) if ok.any() else 99
    fondo = None
    if mov > 10:
        print(f"  ⚠ placa de fondo: la imagen se mueve (desvío {mov:.1f}) → sin limpieza de fondo")
    else:
        fondo = (np.nan_to_num(placa), ok, np.nan_to_num(np.nanmedian(pila_cruda, axis=0)).astype(np.float32))
        print(f"  placa de fondo: {len(fr)} muestras · desvío {mov:.1f} · elegible {100 * ok.mean():.0f} % del cuadro")
    del pila, pila_cruda

    def desp(p):
        return np.unpackbits(p)[:pw * ph].reshape(ph, pw).astype(bool)

    control = []  # (cuadro, objeto en mano, persona) de cada muestra → `control_final` después de MatAnyone
    for i, h_p, objs in muestras_obj:
        en_mano = np.zeros((ph, pw), bool)
        for o in objs:
            o = dict(o, m=desp(o["m"]))
            if acepta(o, fondo, suave[i])[0] and o["pct"] >= OBJ_MIN_PCT:
                en_mano |= o["m"]
        control.append((i * k, np.packbits(en_mano), h_p))

    m0, del_borde = armar_m0(h0, objs0, fondo, suave[0], pw, ph)
    return m0, fondo, del_borde, control


def armar_m0(h0, objs0, fondo, suave0, pw, ph):
    """Máscara de arranque (persona + objetos aceptados por `acepta`) y la «guarda» del borde, de un cuadro."""
    from scipy import ndimage
    m0 = h0.copy()
    del_borde = np.zeros_like(h0)
    for o in objs0:
        entra, por = acepta(o, fondo, suave0)
        if entra:
            m0 |= o["m"]
            if o["borde"]:
                del_borde |= o["m"]
        print(f"  {'+' if entra else '-'} objeto {o['bb']} ({o['pct']:.1f} % del cuadro, "
              f"{100 * o['contacto']:.0f} % de borde): {por}")
    if del_borde.any():  # a la guarda: el objeto cortado por el borde puede no tener muñeca a la vista
        del_borde = ndimage.binary_dilation(del_borde, iterations=int(0.15 * min(pw, ph)))
    return np.where(m0, 255, 0).astype(np.uint8), del_borde


def no_es_fondo(o, fondo, suave):
    """Fracción del objeto que NO se ve igual que la placa de fondo (None si la placa no cubre ≥50 % del objeto)."""
    if fondo is None or suave is None:
        return None
    val = o["m"] & fondo[1]
    if val.sum() < 0.5 * o["m"].sum():
        return None
    igual = np.abs(suave - fondo[0]).max(axis=2) < UMBRAL_PLACA
    return float(1 - (igual & val).sum() / val.sum())


def acepta(o, fondo=None, suave=None):
    """¿Este objeto pegado a la persona va al recorte? (entra, por qué).
    1º, si la placa de fondo cubre el objeto: entra si NO es fondo (≥50 % distinto de la placa) — haya muñeca a la
    vista o no (GON H4-D 30-09: plano cerrado, la pose no veía el brazo y el gotero quedaba «lejos de las muñecas»);
    la madera del techo pegada a la cabeza SÍ es fondo y queda afuera. Lo que toca el borde además tiene que ser chico
    y con poco contacto (la mesa). 2º, sin placa: la regla de la muñeca."""
    nf = no_es_fondo(o, fondo, suave)
    if nf is not None:
        if nf < 0.5:
            return False, f"se ve igual que el fondo ({100 * (1 - nf):.0f} %)"
        if o["borde"] and not (o["pct"] < OBJ_MAX_PCT and o["contacto"] < CONTACTO_MAX):
            return False, "no es fondo pero toca el borde grande/apoyado (mueble)"
        return True, f"pegado a la persona y NO es fondo ({100 * nf:.0f} % distinto de la placa)"
    if not o["borde"]:
        return (True, "en la MANO") if o["mano"] else (False, "pegado a la persona pero lejos de las muñecas (fondo)")
    if o["mano"] and o["pct"] < OBJ_MAX_PCT and o["contacto"] < CONTACTO_MAX:
        return True, "toca el borde pero lo tiene la MANO"
    return False, "toca el borde" + ("" if o["mano"] else ", lejos de las muñecas") + \
        (", grande" if o["pct"] >= OBJ_MAX_PCT else "") + \
        (", apoyado a lo largo del borde" if o["contacto"] >= CONTACTO_MAX else "")


OBJ_MIN_CUBIERTO = 0.75   # control final: el objeto en mano cubierto al menos así (la referencia isnet marca de más).
#                           Calibrado 30-09 con Leandro sobre el gotero R68: 80-85 % = «se ve perfecto»; 44-61 % = cortado
OBJ_MIN_PCT = 0.4         # sólo objetos de al menos este % del cuadro (una manchita de 0,3 % junto a la mesa era ruido)
PERSONA_HUECO_MAX = 0.02  # no puede faltar una mancha de persona mayor a este % del cuadro
FONDO_COLADO_MAX = 0.02   # ni colarse una mancha de fondo mayor a esto. ⛔ Calibrado 30-09: con 0,15 % el gotero
#                           que Leandro vio «perfecto» daba 0,3-1,4 % (RVM no es exacta en clips de Veo) → falsa
#                           alarma. Un pedazo chico como el techo de F8 (~0,2 %) NO lo ve este control: se evita en la
#                           raíz (persona de RVM en el análisis)


def control_final(alfa_mp4, pw, ph, control):
    """Después de MatAnyone, en las MISMAS ~30 muestras del análisis (ya calculadas, sin modelos nuevos): ¿el objeto
    en mano está entero? ¿falta un pedazo de persona? Nació 30-09: la guarda le cortaba la punta al gotero y ningún
    gate lo vio (Leandro sí, en la muestra verde). Devuelve la lista de problemas (vacía = OK)."""
    from scipy import ndimage
    malos = []
    for cuadro, obj_p, h_p in control:
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(alfa_mp4), "-vf",
                            f"select=eq(n\\,{cuadro}),scale={pw}:{ph}", "-vsync", "0", "-vframes", "1",
                            "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
        if len(b) < pw * ph:
            continue
        a = np.frombuffer(b, np.uint8).reshape(ph, pw) > 127
        obj = np.unpackbits(obj_p)[:pw * ph].reshape(ph, pw).astype(bool)
        h = np.unpackbits(h_p)[:pw * ph].reshape(ph, pw).astype(bool)
        if obj.sum() > 300 and (a & obj).sum() / obj.sum() < OBJ_MIN_CUBIERTO:
            malos.append(f"cuadro {cuadro}: objeto en mano cubierto {100 * (a & obj).sum() / obj.sum():.0f} %")
        for zona, que, tope in ((h & ~a, "falta un pedazo de persona", PERSONA_HUECO_MAX),
                                (a & ~ndimage.binary_dilation(h | obj, iterations=4), "se coló fondo", FONDO_COLADO_MAX)):
            zona = ndimage.binary_opening(zona, iterations=3)
            lab, n = ndimage.label(zona)
            if n:
                mayor = np.bincount(lab.ravel())[1:].max() / zona.size
                if mayor > tope:
                    malos.append(f"cuadro {cuadro}: {que} ({100 * mayor:.1f} % del cuadro)")
    return malos


PASO_GUARDA = 5      # cada cuántos cuadros se buscan las muñecas (pose) en `limite_persona`
MODELO = []
# (La «guarda» vieja —u2net cada 5 cuadros + reanclas— se BORRÓ 30-09: cortaba el gotero y nació de un derrame que
# era el bug de rotación. La reemplaza `limite_persona` dentro de `recortar`, con RVM cuadro a cuadro y sin reanclas.)


def modelo_ma(dev):
    """El modelo se carga UNA vez: cargarlo de nuevo en el reintento rompía con «GlobalHydra is already
    initialized» (30-09) y el reintento automático nunca corría."""
    if not MODELO:
        MODELOS.mkdir(parents=True, exist_ok=True)
        MODELO.append(get_matanyone2_model(load_file_from_url(URL, str(MODELOS)), dev))
    return MODELO[0]


def geometria(a):
    src = Path(a.video).resolve()
    out = Path(a.out).resolve() if a.out else src.parent
    out.mkdir(parents=True, exist_ok=True)
    W, H, fps = probe(src)
    s = min(1.0, a.max / min(W, H))
    return src, out / (src.stem + getattr(a, "sufijo", "")), W, H, fps, int(W * s) // 2 * 2, int(H * s) // 2 * 2


def posproceso(a, umbral, fondo, dev, W, H):
    """(sin_fondo, descontaminar): la limpieza por placa de fondo y el borde sin color de fondo, comunes al recorte
    de MatAnyone y al empalme de `--rapido` (el tramo de sólo RVM pasa por lo MISMO). `sin_fondo` guarda estado
    (mayoría de 5 cuadros): llamarla en orden, una vez por cuadro."""
    if fondo:
        placa = torch.from_numpy(fondo[0]).permute(2, 0, 1).float().to(dev) / 255.
        eleg = torch.from_numpy(fondo[1]).to(dev)
        ultimos = []
    placa_c = torch.from_numpy(fondo[2]).permute(2, 0, 1).float().to(dev) / 255. if fondo else None

    def sin_fondo(alfa, img):
        """Fuera de la persona/objeto de arranque, lo que se ve IGUAL que la placa es fondo: alfa 0, siempre."""
        if not fondo:
            return alfa
        d = (F.avg_pool2d(img[None], 5, 1, 2)[0] - placa).abs().amax(0)
        bg = (eleg & (d < umbral / 255.)).float()[None, None]
        bg = -F.max_pool2d(-F.max_pool2d(bg, 5, 1, 2), 5, 1, 2)  # cierre: tapa agujeritos del fondo
        ultimos.append(bg)
        del ultimos[:-5]
        # mayoría de 5 cuadros (no titila) Y el cuadro ACTUAL también dice fondo: si no, la mano que entra rápido a
        # una zona de fondo quedaba cortada 2-3 cuadros (desfase, LEJO F8 30-09)
        bg = (torch.stack(ultimos).mean(0) >= 0.5).float() * bg
        bg = F.avg_pool2d(-F.max_pool2d(-bg, 7, 1, 3), 7, 1, 3)[0, 0]  # erosiona y suaviza el borde del corte
        return alfa * (1 - bg)

    def descontaminar(alfa, img, full):
        """BORDE SIN COLOR DE FONDO (Leandro 30-09: el fondo es SIEMPRE estático → la placa ES el fondo real).
        En el borde movido del pelo/manos el píxel es mezcla persona+pared y los modelos lo dan como persona → halo
        color pared (GON H4-D 9 s). En la franja de BORDE_PX del contorno, con el fondo B conocido y el color de
        adentro Fin (promedio del interior cercano): alfa' = proyección de (I−B) sobre (Fin−B) → alfa = mín(alfa,
        alfa'), y el color se limpia: F = (I − (1−alfa)·B)/alfa. Donde Fin y B se parecen (piel contra pared beige) no
        se toca: ahí la cuenta no distingue y se comería el borde de la cara. Devuelve (alfa, frente a resolución
        completa: el original con SÓLO la franja corregida)."""
        if not fondo or a.sin_descontaminar:
            return alfa, full
        with torch.autocast(dev, enabled=False):
            a1 = alfa.float()[None, None]
            dentro = -F.max_pool2d(-(a1 > 0.5).float(), 2 * BORDE_PX + 1, 1, BORDE_PX)
            banda = ((a1 > 0.02)[0, 0] & (dentro[0, 0] < 0.5)) & eleg
            if not bool(banda.any()):
                return alfa, full
            im = img.float()
            den = F.avg_pool2d(dentro, 31, 1, 15)[0]
            fin = F.avg_pool2d(im[None] * dentro, 31, 1, 15)[0] / den.clamp(min=1e-3)
            v = fin - placa_c
            nv = (v * v).sum(0)
            ok = banda & (den[0] > 0.05) & (nv > CONTRASTE_MIN)
            a_col = (((im - placa_c) * v).sum(0) / nv.clamp(min=1e-6)).clamp(0, 1)
            a_new = torch.where(ok, torch.minimum(alfa.float(), a_col), alfa.float())
            col = ((im - (1 - a_new)[None] * placa_c) / a_new.clamp(min=0.05)[None]).clamp(0, 1)
            col = torch.where((ok & (a_new > 0.05))[None], col, im)
            okf = F.interpolate(ok[None, None].float(), size=(H, W), mode="nearest")[0, 0] > 0.5
            ff = F.interpolate(col[None], size=(H, W), mode="bilinear", align_corners=False)[0]
            ft = torch.from_numpy(full.copy()).to(dev).permute(2, 0, 1).float() / 255.
            out = torch.where(okf[None], ff, ft)
        return a_new, (out * 255).round().clamp(0, 255).byte().permute(1, 2, 0).cpu().numpy()

    return sin_fondo, descontaminar


@torch.inference_mode()
def recortar(a, umbral, m0, fondo, extra):
    """MatAnyone 2 sobre el clip (o sobre el tramo `a.desde`..`a.hasta` si `a.hasta` está; `a.sufijo` cambia el nombre
    de la salida: así `--rapido` saca un `<nombre>_t<i>_alfa.mp4` por tramo con objeto)."""
    src, base, W, H, fps, pw, ph = geometria(a)
    hasta = getattr(a, "hasta", None)
    sel = f"select=gte(n\\,{a.desde})" if hasta is None else f"select=between(n\\,{a.desde}\\,{hasta - 1})"
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-vf", sel,
                            "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    fb = W * H * 3
    buf = dec.stdout.read(fb)
    f0 = np.frombuffer(buf, np.uint8).reshape(H, W, 3)

    dev = "cuda" if torch.cuda.is_available() else "cpu"
    modelo = modelo_ma(dev)
    proc = InferenceCore(modelo, cfg=modelo.cfg)

    yy, xx = np.mgrid[0:ph, 0:pw]
    radio2 = (0.15 * min(pw, ph)) ** 2
    rvm_m = None if a.sin_rvm else modelo_rvm(dev)
    est = dict(rec=[None] * 4, obj=None, manos=[])

    def limite_persona(t, img, alfa):
        """LÍMITE POR PERSONA (Leandro 30-09, LEJO F8: «desfase de movimiento de manos» a 0:42-0:49 — MatAnyone dejaba
        fondo donde la mano estaba un instante antes, hasta 1,35 % del cuadro, y bloques de pelo viejo). RVM corre
        cuadro a cuadro junto a MatAnyone (~6 ms) y la alfa no puede salir de su persona + MARGEN_PX. Fuera de ella
        sólo se conserva, ENTERA, cada mancha que sea un OBJETO EN MANO: la que sigue a la del cuadro anterior
        (arranca con los objetos aceptados en el cuadro 0) o una NUEVA junto a una muñeca que no se vea igual que la
        placa de fondo (el fantasma de la mano ES fondo; el frasco que entra no). Sin reanclas: la 1ª guarda
        reanclaba sin el gotero y lo cortaba."""
        from scipy import ndimage
        if rvm_m is None:
            return alfa, None
        # RVM y la pose FUERA del autocast de MatAnyone: el NMS de torchvision (YOLO) rompe con «CUDA error: unknown
        # error» en media precisión (30-09)
        with torch.no_grad(), torch.autocast(dev, enabled=False):
            x = img[None].float()
            for _ in range(10 if t == 0 else 1):
                _, pha, *est["rec"] = rvm_m(x, *est["rec"], downsample_ratio=0.4)
            if t % PASO_GUARDA == 0:
                est["manos"] = munecas((img.permute(1, 2, 0).float().clamp(0, 1).cpu().numpy() * 255)
                                       .astype(np.uint8))[0]
        g = ndimage.binary_dilation((pha[0, 0] > 0.3).cpu().numpy(), iterations=MARGEN_PX) | extra
        # >0,1: el vidrio, la pipeta y los bordes del objeto son semitransparentes (con >0,5 se perdían, 30-09)
        afuera = (alfa > 0.1).cpu().numpy() & ~g
        if t == 0:
            est["obj"] = (m0 > 0) & afuera
        sigue = np.zeros_like(g)
        if afuera.any():
            lab, k = ndimage.label(afuera)
            if est["obj"].any():
                ids = np.unique(lab[ndimage.binary_dilation(est["obj"], iterations=15) & afuera])
                sigue = np.isin(lab, ids[ids > 0])
            if est["manos"] and k:
                cerca = np.zeros_like(g)
                for x0, y0 in est["manos"]:
                    cerca |= (xx - x0) ** 2 + (yy - y0) ** 2 < radio2
                nuevos = [i for i in np.unique(lab[cerca & afuera & ~sigue]) if i > 0]
                if nuevos and fondo_np is not None:
                    fr = ndimage.uniform_filter(img.permute(1, 2, 0).float().cpu().numpy() * 255, size=(5, 5, 1))
                    igual = (np.abs(fr - fondo_np[0]).max(axis=2) < umbral) & fondo_np[1]
                    for i in nuevos:
                        c = lab == i
                        val = c & fondo_np[1]
                        if c.mean() * 100 >= OBJ_NUEVO_PCT and (val.sum() < 50 or (igual & c).sum() / val.sum() < 0.5):
                            sigue |= c
        # OBJETO QUE ENTRA: cada PASO_OBJ cuadros, isnet busca objetos pegados a la persona con las MISMAS reglas del
        # arranque (`candidatos` + `acepta`). ⛔ GON H4-D 30-09: el gotero entra a mitad del clip; no estaba en la
        # máscara de arranque, RVM sólo ve personas → salía en pedazos de etiqueta (lo vio Leandro)
        nuevo_obj = None
        if t % PASO_OBJ == 0 and not a.solo_persona:
            f_np = (img.permute(1, 2, 0).float().clamp(0, 1).cpu().numpy() * 255).astype(np.uint8)
            with torch.autocast(dev, enabled=False):  # la pose (YOLO) rompe en media precisión
                _, objs = candidatos(f_np, False, (pha[0, 0] > 0.5).cpu().numpy())
            sv = ndimage.uniform_filter(f_np.astype(np.float32), size=(5, 5, 1)) if fondo_np is not None else None
            per_np = (pha[0, 0] > 0.5).cpu().numpy()
            for o in objs:
                if acepta(o, fondo_np, sv)[0] and o["pct"] >= OBJ_NUEVO_PCT and \
                        (o["m"] & ~sigue).sum() > 0.5 * o["m"].sum():
                    # RELLENO: isnet∖RVM deja un ANILLO cuando RVM toma el centro oscuro del frasco como mano →
                    # se suma lo de RVM dentro del contorno y se rellenan los huecos (el «hueco» que vio Leandro)
                    full = ndimage.binary_fill_holes(o["m"] | (per_np & ndimage.binary_dilation(o["m"], iterations=8)))
                    nuevo_obj = full if nuevo_obj is None else (nuevo_obj | full)
            if nuevo_obj is not None:
                sigue = sigue | nuevo_obj
        est["obj"] = sigue
        g = g | ndimage.binary_dilation(sigue, iterations=3)
        gt = torch.from_numpy(g).float().to(dev)[None, None]
        alfa = alfa * F.avg_pool2d(gt, 5, 1, 2)[0, 0]
        # LO QUE ENTRA: MatAnyone sigue sólo lo que estaba en la máscara del 1er cuadro; una mano que ENTRA a cuadro
        # (GON H4-D 30-09: la mano con el gotero, faltaba hasta 7 % del cuadro) no aparece. Si RVM ve persona que la
        # alfa no tiene: se completa con RVM en este cuadro y se REANCLA con una máscara que SUMA (nunca recorta)
        per = pha[0, 0].float()
        falta = ndimage.binary_opening(((per > 0.5) & (alfa < 0.5)).cpu().numpy(), iterations=3)
        if falta.any() and fondo_np is not None:
            # lo que RVM llama persona pero se ve IGUAL que la placa NO se completa: RVM marca como «pelo» una franja
            # de pared alrededor de la cabeza (GON H4-D 9 s, halo de pared; el control dio «se coló fondo 2,3 %»)
            fr_s = ndimage.uniform_filter(img.permute(1, 2, 0).float().cpu().numpy() * 255, size=(5, 5, 1))
            falta &= ~((np.abs(fr_s - fondo_np[0]).max(axis=2) < UMBRAL_PLACA) & fondo_np[1])
            falta = ndimage.binary_opening(falta, iterations=2)
        lab_f, nf_ = ndimage.label(falta)
        parche = np.bincount(lab_f.ravel())[1:].max() / falta.size if nf_ else 0.0
        reancla = None
        if nuevo_obj is not None:
            alfa = torch.maximum(alfa, torch.from_numpy(nuevo_obj).float().to(dev))
        # total >1 % o un PARCHE suelto ≥0,25 % (el centro del frasco era <1 % del cuadro y no disparaba)
        if falta.mean() > FALTA_REANCLA or parche >= FALTA_PARCHE or nuevo_obj is not None:
            ft = torch.from_numpy(falta).float().to(dev)
            alfa = torch.maximum(alfa, per * ft)
            reancla = (((alfa > 0.5).cpu().numpy()) | sigue).astype(np.float32) * 255
        return alfa, reancla

    m = gen_erosion(gen_dilate(m0, 10, 10), 10, 10)
    m = torch.from_numpy(m).float().to(dev)
    m = F.interpolate(m[None, None], size=(ph, pw), mode="nearest")[0, 0]

    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{pw}x{ph}",
                            "-r", fps, "-i", "-", "-vf", f"scale={W}:{H}:flags=bicubic", "-c:v", "libx264",
                            "-crf", "12", "-pix_fmt", "yuv420p", f"{base}_alfa.mp4"], stdin=subprocess.PIPE)

    def tensor(fr):
        t = torch.from_numpy(fr.copy()).permute(2, 0, 1).float()[None].to(dev) / 255.
        return F.interpolate(t, size=(ph, pw), mode="area")[0]

    if a.sin_placa:
        fondo = None
    fondo_np = fondo
    sin_fondo, descontaminar = posproceso(a, umbral, fondo, dev, W, H)

    enc_f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", fps, "-i", "-", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p",
                              f"{base}_frente.mp4"], stdin=subprocess.PIPE)

    def arrancar(img, mascara):
        """Procesador NUEVO con esta máscara + el calentamiento del script oficial (el 1er cuadro repetido)."""
        p = InferenceCore(modelo, cfg=modelo.cfg)
        p.step(img, mascara, objects=[1])
        for _ in range(WARMUP):
            pr = p.step(img, first_frame_pred=True)
        return p, pr

    n, t0, reanclas, ultima = 0, time.time(), 0, -99
    with torch.autocast(dev, enabled=dev == "cuda"):
        img = tensor(f0)
        full = f0
        proc, prob = arrancar(img, m)
        while True:
            alfa, reancla = limite_persona(n, img, proc.output_prob_to_mask(prob).float())
            if reancla is not None and n - ultima >= PASO_GUARDA:
                proc, _ = arrancar(img, torch.from_numpy(reancla).to(dev))
                reanclas, ultima = reanclas + 1, n
            alfa = sin_fondo(alfa, img.float())
            alfa, frente = descontaminar(alfa, img, full)
            enc.stdin.write((alfa.clamp(0, 1) * 255).round().byte().cpu().numpy().tobytes())
            enc_f.stdin.write(np.ascontiguousarray(frente).tobytes())
            n += 1
            if n % 500 == 0:
                print(f"  {n} cuadros · {(time.time() - t0) / n:.2f} s/cuadro · reanclas {reanclas}", flush=True)
            buf = dec.stdout.read(fb)
            if len(buf) < fb:
                break
            full = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            img = tensor(full)
            prob = proc.step(img)
    enc.stdin.close(); enc.wait(); enc_f.stdin.close(); enc_f.wait(); dec.wait()
    print(f"alfa -> {base}_alfa.mp4  ({n} cuadros, {time.time() - t0:.0f} s, {reanclas} reanclas por lo que entra)")
    return src, base


FUNDIDO = 5          # --rapido: cuadros de fundido de alfa en cada borde de un tramo con objeto
MARGEN_S = 0.5       # --rapido: segundos de margen a cada lado de lo detectado (el objeto que entra se ve antes)
UNIR_S = 0.5         # --rapido: dos tramos con objeto a menos de esto se unen en uno
TOPE_TRAMOS = 0.9    # --rapido: si el objeto ocupa más de esta fracción del clip, va MatAnyone entero (no hay qué ahorrar)


def _fps_num(fps):
    n, _, d = str(fps).partition("/")
    return float(n) / float(d or 1)


def pasada_rvm(a, src, pw, ph, fondo, tmp):
    """PASADA ÚNICA `--rapido`: RVM sobre el clip ENTERO de corrido (memoria GRU) → alfa base `uint8 [N, ph, pw]` en un
    memmap de `tmp`; y cada PASO_OBJ cuadros (~0,2 s) el MISMO detector de objeto en mano de `limite_persona`
    (`candidatos` + `acepta`, pose + isnet). Devuelve (alfa base, N, [índices de muestra con objeto])."""
    from scipy import ndimage
    hasta = getattr(a, "hasta", None)
    n_tot = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                                "stream=nb_read_packets", "-of", "csv=p=0", str(src)],
                               capture_output=True, text=True).stdout.strip().rstrip(",")) - a.desde
    if hasta is not None:
        n_tot = min(n_tot, hasta - a.desde)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    m = modelo_rvm(dev)
    mm = np.lib.format.open_memmap(str(tmp / "rvm_alfa.npy"), mode="w+", dtype=np.uint8, shape=(n_tot, ph, pw))
    sel = f"select=gte(n\\,{a.desde})" if hasta is None else f"select=between(n\\,{a.desde}\\,{hasta - 1})"
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"{sel},scale={pw}:{ph}:flags=area",
                            "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    fb, rec, n, con = pw * ph * 3, [None] * 4, 0, []
    yolo, ac = getattr(a, "detector", "yolo") == "yolo", []
    # Leandro 10-10: «primer tramo de mentra en mano, yolo y sam. todo lo demás RVM» → YOLO deja de mirar cuando se cierra
    # el 1.er tramo (≥YOLO_MIN_ACIERTOS y un hueco > YOLO_UNIR_S); el resto del clip es RVM puro. Mismo tramo que tramos_yolo.
    corta = yolo and a.motor_objeto == "sam" and not a.sam_todos_los_tramos
    unir, mirar, racha = getattr(a, "yolo_unir", 30), True, []
    a.yolo_corte = None
    with torch.no_grad():
        while n < n_tot:
            b = dec.stdout.read(fb)
            if len(b) < fb:
                break
            f = np.frombuffer(b, np.uint8).reshape(ph, pw, 3)
            x = torch.from_numpy(f.copy()).to(dev).permute(2, 0, 1)[None].float() / 255
            for _ in range(10 if n == 0 else 1):
                _, pha, *rec = m(x, *rec, downsample_ratio=0.4)
            mm[n] = (pha[0, 0].clamp(0, 1) * 255).round().byte().cpu().numpy()
            if yolo and n % YOLO_PASO == 0 and not a.solo_persona:
                if mirar and corta and racha and n - racha[-1] > unir:
                    if len(racha) >= YOLO_MIN_ACIERTOS:
                        mirar, a.yolo_corte = False, n
                    else:
                        racha = []
                r = yolo_objeto(f, mm[n], pw, ph) if mirar else None
                if r:
                    ac.append((n, r[0], r[1]))
                    racha.append(n)
            elif not yolo and n % PASO_OBJ == 0 and not a.solo_persona:
                _, objs = candidatos(f, False, (pha[0, 0] > 0.5).cpu().numpy())
                sv = ndimage.uniform_filter(f.astype(np.float32), size=(5, 5, 1)) if fondo is not None else None
                if any(acepta(o, fondo, sv)[0] and o["pct"] >= OBJ_NUEVO_PCT for o in objs):
                    con.append(n)
            n += 1
    dec.kill()
    mm.flush()
    a.aciertos_yolo = ac
    return mm, n, con


def tramos_con_objeto(con, n, fps):
    """Índices de muestra con objeto → tramos [ini, fin) en cuadros (margen ±MARGEN_S, unidos si quedan a <UNIR_S)."""
    marg, unir = round(MARGEN_S * _fps_num(fps)), round(UNIR_S * _fps_num(fps))
    tr = []
    for i in con:
        ini, fin = max(0, i - marg), min(n, i + PASO_OBJ + marg)
        if tr and ini - tr[-1][1] <= unir:
            tr[-1][1] = max(tr[-1][1], fin)
        else:
            tr.append([ini, fin])
    return tr


def alfa_objeto_tramo(a, motor, ini, fin, rvm, fondo, umbral, etiqueta):
    """⭐ PUNTO DE ENCHUFE del motor de objeto en mano. Recibe un tramo [ini, fin) (cuadros ABSOLUTOS del video; el
    índice en `rvm` es `ini - a.desde`), la alfa base de RVM (`uint8 [N, ph, pw]`, ya calculada) y la placa de fondo.
    Devuelve (ruta de la alfa del tramo: mp4 gris a resolución del video, fin-ini cuadros ;
              ruta del frente del tramo o None si el motor no lo trae → se usa el de RVM descontaminado).
    `matanyone` (único hoy): arranca con la máscara de ESE cuadro y corre el recorte actual (+ `limite_persona`)
    sólo sobre el tramo. Futuro `sam`: alfa RVM ∪ capa objeto (`capa_objeto.py`) + `binary_fill_holes`."""
    if motor == "sam" and (ini - a.desde, fin - a.desde) in getattr(a, "cajas_tramo", {}):
        import capa_objeto as co
        src, _, W, H, fps, pw, ph = geometria(a)
        k, caja = a.cajas_tramo[(ini - a.desde, fin - a.desde)]
        return co.seguir_objeto_caja(src, ini, fin, k - (ini - a.desde), caja, max_lado=a.max), None
    if motor == "sam":
        # RVM ∪ capa objeto (SAM 2.1 tiny, `capa_objeto.seguir_objeto`): devuelve la CAPA del tramo (uint8 n,ph,pw);
        # la unión + hueco del frasco se arma cuadro a cuadro en `recortar_rapido` (`capa_objeto.unir_capas`)
        from scipy import ndimage
        import capa_objeto as co  # import tardío: capa_objeto importa este módulo
        src, _, W, H, fps, pw, ph = geometria(a)
        f, h = persona_rvm(src, ini, pw, ph, [0])[0]
        m0 = co.objetos_aceptados(f, h, fondo)
        return co.seguir_objeto(src, ini, fin, m0 if m0.any() else None, max_lado=a.max, fondo=fondo), None
    if motor != "matanyone":
        raise SystemExit(f"--motor-objeto {motor}: desconocido (sam | matanyone)")
    import argparse as _ap
    ta = _ap.Namespace(**vars(a))
    ta.desde, ta.hasta, ta.sufijo, ta.mascara = ini, fin, f"_{etiqueta}", None
    src, base, W, H, fps, pw, ph = geometria(ta)
    from scipy import ndimage
    f, h = persona_rvm(src, ini, pw, ph, [0])[0]
    h, objs = candidatos(f, ta.solo_persona, h)
    m0, del_borde = armar_m0(h, objs, fondo, ndimage.uniform_filter(f.astype(np.float32), size=(5, 5, 1)), pw, ph)
    recortar(ta, umbral, m0, fondo, del_borde)
    return f"{base}_alfa.mp4", f"{base}_frente.mp4"


def recortar_rapido(a, umbral, fondo):
    """`--rapido` (09-10, Leandro: «RVM solo en los tramos SIN nada en la mano»). RVM corre el clip entero (10 ms/cuadro);
    MatAnyone (560 ms/cuadro) sólo en los tramos CON objeto en mano (±0,5 s); empalme con fundido de alfa de FUNDIDO
    cuadros en cada borde. Misma salida y MISMA cantidad de cuadros que `recortar` (`_alfa.mp4` + `_frente.mp4`).
    Devuelve (src, base)."""
    src, base, W, H, fps, pw, ph = geometria(a)
    tmp = base.parent / f"_rapido_{src.stem}"
    tmp.mkdir(parents=True, exist_ok=True)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    t0 = time.time()
    a.yolo_unir = round(YOLO_UNIR_S * _fps_num(fps))
    rvm, n, con = pasada_rvm(a, src, pw, ph, fondo, tmp)
    a.cajas_tramo = {}
    if getattr(a, "detector", "yolo") == "yolo":
        ty = tramos_yolo(a.aciertos_yolo, n, fps)
        tr = [[i, f] for i, f, _, _ in ty]
        a.cajas_tramo = {(i, f): (k, c) for i, f, k, c in ty}
        print(f"  YOLO: {len(a.aciertos_yolo)} aciertos en {len(YOLO_MS)} cuadros mirados ({np.mean(YOLO_MS) if YOLO_MS else 0:.1f} ms c/u)"
              + (f" · arranque SAM: cuadro {ty[0][2]} caja {ty[0][3]}" if ty else "")
              + (f" · YOLO cortado en el cuadro {a.yolo_corte} (1.er tramo cerrado; resto RVM)" if a.yolo_corte else ""),
              flush=True)
    else:
        tr = tramos_con_objeto(con, n, fps)
    if tr and not a.cajas_tramo and sum(f - i for i, f in tr) > TOPE_TRAMOS * n:
        tr = [[0, n]]
    print(f"  RVM + detector: {n} cuadros en {time.time() - t0:.0f} s · tramos con objeto: "
          + (", ".join(f"{i}-{f} ({(f - i) / _fps_num(fps):.1f} s)" for i, f in tr) or "ninguno")
          + f" · {100 * sum(f - i for i, f in tr) / max(n, 1):.0f} % del clip", flush=True)
    ETAPAS.append(("RVM+detector", time.time() - t0))
    ma = []  # (ini, fin, alfa_mp4, frente_mp4|None)
    if a.motor_objeto == "sam" and not a.sam_todos_los_tramos and len(tr) > 1:
        # Leandro 09-10: SAM SÓLO en el PRIMER tramo con producto; el resto del clip va con RVM solo (decisión de velocidad)
        print(f"  SAM sólo en el 1.er tramo con objeto ({tr[0][0]}-{tr[0][1]}); RVM solo en los otros {len(tr) - 1}: "
              + ", ".join(f"{i}-{f}" for i, f in tr[1:]), flush=True)
        tr = tr[:1]
    for k, (i, f) in enumerate(tr):
        t1 = time.time()
        al, fr = alfa_objeto_tramo(a, a.motor_objeto, a.desde + i, a.desde + f, rvm, fondo, umbral, f"t{k}")
        ma.append((i, f, al, fr))
        ETAPAS.append((f"objeto tramo{k}({f - i}cuad)", time.time() - t1))
        print(f"  tramo con objeto {k}: cuadros {i}-{f} · {time.time() - t1:.0f} s", flush=True)
    t_emp = time.time()

    # peso de MatAnyone por cuadro: 1 adentro del tramo, rampa de FUNDIDO cuadros en cada borde
    peso = np.zeros(n, np.float32)
    for i, f, _, _ in ma:
        l = f - i
        r = np.minimum(np.arange(l) + 1, np.arange(l)[::-1] + 1)
        peso[i:f] = np.maximum(peso[i:f], np.clip(r / (FUNDIDO + 1), 0, 1) if l > 2 * FUNDIDO else
                               np.clip(r / (l / 2 + 1), 0, 1))
        if i == 0:
            peso[:FUNDIDO] = np.maximum(peso[:FUNDIDO], 1)  # el tramo arranca con el clip: sin rampa de entrada
        if f == n:
            peso[n - FUNDIDO:] = np.maximum(peso[n - FUNDIDO:], 1)

    sin_fondo, descontaminar = posproceso(a, umbral, fondo, dev, W, H)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"select=gte(n\\,{a.desde})", "-vsync", "0",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}",
                            "-r", fps, "-i", "-", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p",
                            f"{base}_alfa.mp4"], stdin=subprocess.PIPE)
    enc_f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", fps, "-i", "-", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p",
                              f"{base}_frente.mp4"], stdin=subprocess.PIPE)
    lect = {}  # índice de tramo → (lector alfa, lector frente|None)

    def abrir(ruta, fmt):
        return subprocess.Popen(["ffmpeg", "-v", "error", "-i", ruta, "-f", "rawvideo", "-pix_fmt", fmt, "-"],
                                stdout=subprocess.PIPE)

    for t in range(n):
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            print(f"  ⚠ el video dio {t} cuadros y RVM {n}")
            break
        full = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        img = torch.from_numpy(full.copy()).permute(2, 0, 1).float()[None].to(dev) / 255.
        img = F.interpolate(img, size=(ph, pw), mode="area")[0]
        al = torch.from_numpy(np.asarray(rvm[t])).float().to(dev) / 255.
        al = sin_fondo(al, img)
        k = next((j for j, (i, f, _, _) in enumerate(ma) if i <= t < f), None)
        w = float(peso[t])
        if w < 1:
            al, fr = descontaminar(al, img, full)
        else:
            fr = full
        al_up = F.interpolate(al[None, None], size=(H, W), mode="bicubic", align_corners=False)[0, 0].clamp(0, 1)
        if k is not None and w > 0 and isinstance(ma[k][2], np.ndarray):
            # motor sam: alfa = RVM ∪ capa objeto (+ hueco del frasco), con el peso del fundido
            from capa_objeto import unir_capas
            i, f, capa, _ = ma[k]
            r8 = (al.clamp(0, 1) * 255).round().byte().cpu().numpy()[None]
            u = unir_capas(r8, capa[t - i][None])[0]
            al = ((1 - w) * al + w * torch.from_numpy(u).float().to(dev) / 255.)
            al_up = F.interpolate(al[None, None], size=(H, W), mode="bicubic", align_corners=False)[0, 0].clamp(0, 1)
        elif k is not None and w > 0:
            i, f, ra, rf = ma[k]
            if k not in lect:
                lect[k] = (abrir(ra, "gray"), abrir(rf, "rgb24") if rf else None)
            ba = lect[k][0].stdout.read(W * H)
            bf = lect[k][1].stdout.read(W * H * 3) if lect[k][1] else b""
            if len(ba) == W * H:
                a_ma = torch.from_numpy(np.frombuffer(ba, np.uint8).reshape(H, W).copy()).float().to(dev) / 255.
                al_up = w * a_ma + (1 - w) * al_up
                if len(bf) == W * H * 3:
                    f_ma = np.frombuffer(bf, np.uint8).reshape(H, W, 3).astype(np.float32)
                    fr = (w * f_ma + (1 - w) * np.asarray(fr, np.float32)).round().astype(np.uint8)
            else:
                print(f"  ⚠ el tramo {k} dio menos cuadros de los esperados (cuadro {t})")
        enc.stdin.write((al_up * 255).round().byte().cpu().numpy().tobytes())
        enc_f.stdin.write(np.ascontiguousarray(fr).tobytes())
    dec.kill()
    for l in lect.values():
        for p in l:
            if p:
                p.kill()
    enc.stdin.close(); enc.wait(); enc_f.stdin.close(); enc_f.wait()
    del rvm
    import gc, shutil
    gc.collect()
    shutil.rmtree(tmp, ignore_errors=True)
    for i, f, ra, rf in ma:  # los tramos intermedios ya están empalmados
        for p in (ra, rf):
            if p is None or isinstance(p, np.ndarray):
                continue
            try:
                Path(p).unlink()
            except OSError:
                pass
    ETAPAS.append((f"empalme+posproceso+codificar({n}cuad)", time.time() - t_emp))
    print(f"alfa -> {base}_alfa.mp4  ({n} cuadros, {time.time() - t0:.0f} s, --rapido: {len(ma)} tramos con objeto)")
    return src, base


ETAPAS = []  # (nombre, segundos) de cada etapa de la corrida → una línea «etapas:» al final


def _et(nombre, t0):
    ETAPAS.append((nombre, time.time() - t0))
    return time.time()


def main():
    """Autónomo (Leandro 30-09: «una tool que no haga falta respaldo constante de tokens»): recorta, corre el gate
    `alfa_parpadeo.py` solo (una pasada, sin reintentos que no cambian nada). Deja la muestra sobre verde
    para mirarla a ojo. Nadie tiene que revisar frames: la última línea dice OK o !! y el código de salida lo repite."""
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--mascara")
    ap.add_argument("--solo-persona", action="store_true")
    ap.add_argument("--desde", type=int, default=0)
    ap.add_argument("--max", type=int, default=720)
    ap.add_argument("--out")
    ap.add_argument("--rgba", action="store_true")
    ap.add_argument("--sin-placa", action="store_true")
    ap.add_argument("--sin-verde", action="store_true")
    ap.add_argument("--sin-rvm", action="store_true", help="sin el límite por persona de RVM (diagnóstico)")
    ap.add_argument("--sin-descontaminar", action="store_true", help="sin limpiar el color de fondo del borde")
    ap.add_argument("--sin-gate", action="store_true", help="un solo intento, sin el gate (diagnóstico)")
    ap.add_argument("--solo-mascara", action="store_true", help="sólo la máscara de arranque (sin MatAnyone)")
    ap.add_argument("--rapido", action="store_true", help="alias del DEFAULT (RVM + SAM); no hace falta pasarlo")
    ap.add_argument("--sistema-viejo", action="store_true",
                    help="DORMIDO, no usar salvo pedido de Leandro: MatAnyone en el clip entero (el recorte de antes)")
    ap.add_argument("--motor-objeto", default="sam", choices=["sam", "matanyone"],
                    help="motor de los tramos con objeto: sam (default, RVM ∪ SAM 2.1 tiny) | matanyone (dormido)")
    ap.add_argument("--detector", default="yolo", choices=["yolo", "isnet"],
                    help="disparador del tramo con producto: yolo (default 10-10, YOLO COCO v8s cada 3) | isnet (el viejo: pose + isnet cada 6)")
    ap.add_argument("--sam-todos-los-tramos", action="store_true",
                    help="OPT-IN: SAM en TODOS los tramos con objeto (el default, por decisión de Leandro 09-10, es sólo el primero)")
    a = ap.parse_args()
    if a.mascara and not a.sistema_viejo:
        print("  ⚠ --mascara (máscara a mano de UN cuadro) sólo la entiende el sistema viejo → se usa --sistema-viejo")
        a.sistema_viejo = True
    a.rapido = not a.sistema_viejo

    salida = Path(a.out).resolve() if a.out else Path(a.video).resolve().parent
    salida.mkdir(parents=True, exist_ok=True)
    t_ = time.time()
    a.video = str(ritmo_parejo(Path(a.video).resolve(), salida))
    src, base, W, H, fps, pw, ph = geometria(a)
    t_ = _et("ritmo+geometria", t_)
    m0, fondo, del_borde, control = analizar(src, a.desde, pw, ph, a.solo_persona)
    t_ = _et("analisis(placa+control)", t_)
    # u2net ya no se usa: se libera antes de MatAnyone (corridas que morían por memoria, 30-09); isnet sigue (objetos
    # que entran en la mano)
    import gc
    SESIONES.pop("u2net_human_seg", None)
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    if a.mascara:
        m0 = np.where(np.asarray(Image.open(a.mascara).convert("L").resize((pw, ph))) > 127, 255, 0).astype(np.uint8)
    Image.fromarray(m0).save(f"{base}_mascara0.png")
    print(f"máscara del cuadro {a.desde}: {100 * (m0 > 0).mean():.1f} % del cuadro", flush=True)
    if a.solo_mascara:
        return
    if a.mascara:  # lo marcado a mano puede no ser persona de RVM: el límite lo respeta
        del_borde = del_borde | (m0 > 0)

    # UNA pasada: el reintento con otro umbral de placa se sacó (30-09) — en LEJO F8 repitió 3 veces idéntico
    # (18 min perdidos) y en ningún clip cambió el resultado del gate
    if a.rapido:
        if a.sin_placa:
            fondo = None
        src, base = recortar_rapido(a, UMBRAL_PLACA, fondo)
    else:
        src, base = recortar(a, UMBRAL_PLACA, m0, fondo, del_borde)
    t_ = _et("recorte(" + ("rapido" if a.rapido else "viejo") + ")", t_)
    if a.sin_gate:
        return
    gate = RAIZ / "scripts" / "verificar" / "alfa_parpadeo.py"
    r = subprocess.run([sys.executable, str(gate), str(src), f"{base}_alfa.mp4", "--desde", str(a.desde)],
                       capture_output=True, text=True, encoding="utf-8")
    print((r.stdout or "").strip())
    if r.returncode and not (r.stdout or "").strip():   # el gate se cayó (26-10 H49 ad8: sin memoria) → decirlo, no romper
        print(f"  !! alfa_parpadeo NO corrió (rc={r.returncode}): {(r.stderr or '').strip()[-300:]} → correrlo aparte")
    t_ = _et("gate alfa_parpadeo", t_)
    malos = [] if a.mascara else control_final(f"{base}_alfa.mp4", pw, ph, control)
    t_ = _et("control_final", t_)
    for m_ in malos[:6]:
        print(f"  !! {m_}")

    # ⛔ ritmo REAL (avg_frame_rate), no FRAME_RATE: en LEJO F8 FRAME_RATE es el declarado (29,833) y la muestra
    # corría el video 1,5 cuadros a los 49 s y 2,9 a 1:36 → la mano/cabeza «desfasadas» (Leandro 30-09). La alfa
    # estaba bien; el defecto era de la muestra
    # Se compone con `_frente.mp4` (el original con el BORDE descontaminado, ya arrancado en `desde`) + la alfa, los
    # dos escritos por este script cuadro a cuadro → se emparejan por ÍNDICE (setpts=N en los dos). Ritmo REAL
    # (avg_frame_rate): con FRAME_RATE (el declarado) LEJO F8 se desfasaba 1,5 cuadros a 0:49 (Leandro 30-09)
    corte = f"[0:v]setpts=N/({fps})/TB"
    mascara_m = f"[1:v]setpts=N/({fps})/TB,format=gray[m]"
    frente = f"{base}_frente.mp4"
    if not a.sin_verde:
        v = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", frente, "-i", f"{base}_alfa.mp4", "-filter_complex",
                            # el verde sale de los MISMOS cuadros (drawbox relleno): igual tamaño, ritmo y píxel
                            # cuadrado. ⛔ 30-09: `color=16x16` + `scale2ref` dejaba SAR 16:9 y la muestra se
                            # veía ESTIRADA (Leandro)
                            f"{corte},split[v][b];[b]drawbox=x=0:y=0:w=iw:h=ih:color=0x00ff00:t=fill[g];"
                            f"{mascara_m};[v][m]alphamerge[fg];[g][fg]overlay=shortest=1,setsar=1",
                            "-r", fps, "-an", "-c:v", "libx264", "-crf", "20", f"{base}_verde.mp4"])
        print(f"muestra -> {base}_verde.mp4" if v.returncode == 0 else "  ⚠ la muestra sobre verde no salió")
    if a.rgba:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", frente, "-i", f"{base}_alfa.mp4", "-filter_complex",
                        f"{corte},format=rgba[v];{mascara_m};[v][m]alphamerge,setsar=1", "-r", fps, "-an",
                        "-c:v", "prores_ks",
                        "-profile:v", "4444", "-pix_fmt", "yuva444p10le", f"{base}_rgba.mov"], check=True)
        print(f"rgba -> {base}_rgba.mov")
    print(f"frente -> {frente}  (usar ESTE video con la alfa: el borde no trae color del fondo)")
    ok = r.returncode == 0 and not malos
    print("  etapas: " + " · ".join(f"{k} {v:.1f} s" for k, v in ETAPAS), flush=True)
    print("OK: recorte estable, persona y objeto en mano enteros" if ok else
          "!! " + ("algo entra/sale del recorte" if r.returncode else "") +
          (" · " if r.returncode and malos else "") +
          (f"recorte incompleto en {len(malos)} muestras" if malos else ""))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    # 06-10 (FOUNDER R4, 2 agentes en paralelo): dos corridas a la vez dan `_ArrayMemoryError` (IMPREVISTOS «Dos corridas de
    # matte_matanyone»). Ahora toda corrida va bajo el candado de GPU de la casa; la otra ESPERA en vez de morir.
    # Una corrida larga puede pasar los 30 min del candado: un hilo lo renueva cada 60 s para que no se lo roben.
    import threading
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from scripts.comun.gpu_lock import gpu, renovar

    def _renovar_cada_minuto():
        while True:
            time.sleep(60)
            renovar()

    with gpu("matte_matanyone") as espera:
        if espera > 1:
            print(f"[gpu_lock] esperé {espera:.0f} s la GPU", file=sys.stderr)
        threading.Thread(target=_renovar_cada_minuto, daemon=True).start()
        main()
