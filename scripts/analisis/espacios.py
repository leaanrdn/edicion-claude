# -*- coding: utf-8 -*-
"""«MISMO ESPACIO» entre planos de una referencia (07-11, Leandro: «identificación de misma escenografía/espacio
entre escenas/planos/cortes; para perfeccionamiento de prompts»).

Antes no existía: la regla «MISMA PERSONA, OTRO FONDO» y «una imagen por cambio real de cuadro» dependían de que el
agente lo notara mirando cuadros sueltos. Acá se compara el FONDO de cada par de planos, sin la persona y sin los
carteles, y se agrupan los planos del mismo lugar → E1, E2… GPU (YOLO + SigLIP + DINOv2) dentro de `with gpu(...)`,
0 tokens.

Por plano, 3 cuadros (20/50/80 %; 1 si el plano dura < 0,5 s). En cada cuadro se tapan las personas (cajas de
`yolov8n-pose.pt`) y los textos (`ocr_denso.json` del análisis). Señales por par de planos (máximo sobre sus cuadros):
  sigf   coseno SigLIP (`google/siglip-base-patch16-224`) del cuadro con persona y texto tapados = el FONDO
  sig    coseno SigLIP del cuadro entero (el que más pesa en el ajuste; con la misma persona sube aunque cambie el
         lugar: S15, el mismo hombre en 6 cuartos, es el peor caso, F1 0,49)
  hist   correlación del histograma HSV del fondo
  orb    puntos ORB del fondo que casan por geometría (homografía RANSAC) = la misma pared/mueble/ventana
  dcls   coseno DINOv2 (`facebook/dinov2-base`, 224×392) del cuadro entero — v3 (07-11): SigLIP ve «consultorio» y
         «consultorio» casi igual en una ref ANIMADA (S05: dos consultorios distintos 0,90, el mismo clip 0,965);
         DINOv2 reconoce la instancia (AUC S05 0,947 contra 0,859 de SigLIP)
  dbg    coseno DINOv2 del promedio de los parches de FONDO (sin personas ni textos)
Placas no tienen lugar: quedan fuera (`sin_espacio`). Render 3D / ilustración (v2, 07-11 — S05 animada estilo Pixar:
v1 los sacaba a todos y perdía las escenas animadas con lugar): quedan fuera sólo si SigLIP los ve ANATÓMICOS
(`anat` = parecido a «anatomía/células/rayos X» − parecido al mejor lugar > `U_ANAT`); una escena animada con lugar se
compara como una filmada. Probabilidad de «mismo lugar» por par
(logística, `COEF`) y grupos por enlace PROMEDIO (`U_PROB`); un par en grupos distintos con probabilidad ≥ `U_DUDA`
queda DUDOSO (el agente mira esos cuadros). Sólo los grupos de ≥ 2 planos reciben id (un lugar único no condiciona).
Nombre tentativo del lugar por SigLIP cero-disparo («≈ cocina»): es una pista, el agente escribe el lugar real.

v4 (07-11 noche, Leandro: «a veces lo que identificas como planos en el mismo lugar, son el mismo clip invertido (en
espejo)» · «p125 es un clip pero 4 a la vez, uno en cada esquina»): `repetidos()` separa MISMO CLIP de MISMO LUGAR.
  nn / nf  correlación de miniaturas 36×64 grises (normal / contra el cuadro espejado)
  df       coseno DINOv2 contra el cuadro espejado
  mismo clip = nn ≥ 0,95 y dcls ≥ 0,90 · espejado = nf ≥ 0,95, df ≥ 0,90 y nf > nn + 0,1 (mismo lugar con otro
  clip, S05 P88/P90: nn 0,14) · MOSAICO 2×2 = ≥ 3 cuartos del cuadro del medio casan con OTRO plano (DINOv2 ≥ 0,83 y
  ncc ≥ 0,40; S05 P125 = 122+124+119+123, P138 = 134+136+128+132). Fuera los pares de a-roll que habla (la misma
  toma cortada). Salida `repetidos` [{planos, espejo}] y `mosaicos` [{plano, de}] (desde 1) → en la réplica el plano
  que reusa un clip NO es otro prompt (se espeja/arma en edición).

    python -P scripts/analisis/espacios.py <Downloads/TANDA> [refs] [--cache DIR]   espacios por ref (no pisa nada)
    python -P scripts/analisis/espacios.py --eval                                    contra analisis/verdad-espacios/
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(Path(__file__).resolve().parent))

MODELO = "google/siglip-base-patch16-224"
DINO = "facebook/dinov2-base"      # 07-11 v3; se bajó con truststore (Python sin los certificados raíz del sistema)
DINO_W, DINO_H = 224, 392          # 16 × 28 parches de 14 px (vertical sin recortar)
RASGOS = ("sig", "sigf", "hist", "orb", "dcls", "dbg")
SIN_LUGAR = {"placa", "render_3d", "ilustracion_2d"}   # v1 (hasta 07-11): todos fuera. v2: ver `sin_lugar()`
SIEMPRE_SIN_LUGAR = {"placa"}
ANIMABLE = {"render_3d", "ilustracion_2d"}           # fuera sólo si son anatómicos (`anat` > U_ANAT)
FPS_DEC = 10
W, H = 360, 640
VERSION = 4   # v2 (07-11): `embp` (SigLIP medio) y `anat` por plano · v3 (07-11): `dcls`/`dbg` DINOv2; caché vieja → GPU
              # v4 (07-11 noche): MISMO CLIP / ESPEJO / MOSAICO (`repetidos()`): `nn`/`nf`/`df` + cuartos `q_*`
REP = ("nn", "nf", "df", "q_mejor", "q_d", "q_n")
# 07-11 noche (Leandro: «a veces lo que identificás como planos en el mismo lugar son el mismo clip invertido (en
# espejo)» · «P125 es un clip pero 4 a la vez, uno en cada esquina»). Medido en las 26 de REPLICAS-LEAN: el mismo clip
# da correlación de miniatura gris 36×64 ≥ 0,98 y DINOv2 ≥ 0,93; el mismo LUGAR con otro clip (S05 P88/P90) 0,14 / 0,67;
# espejo = la correlación contra el cuadro dado vuelta (S05 P51~P175: 0,997 espejado contra 0,51 derecho). Mosaico 2×2
# (S05 P125, P138): cada cuarto agrandado casa con un plano entero (DINOv2 ≥ 0,84, correlación ≥ 0,43); ningún otro
# plano de las 26 refs llega a 3 cuartos.
U_REP_N, U_REP_D = 0.95, 0.90   # mismo clip: correlación miniatura ≥ 0,95 y DINOv2 ≥ 0,90 (máximo sobre sus cuadros)
U_MOS_D, U_MOS_N, MOS_MIN = 0.83, 0.40, 3   # mosaico: ≥ 3 de 4 cuartos casan con OTRO plano entero
U_ANAT = 0.02  # margen SigLIP «anatomía» − «mejor lugar» por plano. `--eval` 07-11 (13 refs): 0 deja fuera los decorados
               # de gotas de S03; 0,05 mete 15 planos sin lugar más en grupos; 0,02 = el mejor F1 sin contaminar
ANATOMIA = {
    "anatomía 3D": "a 3D medical illustration of human anatomy and internal organs",
    "tejido": "a close-up render of human tissue, veins and blood vessels",
    "células": "a microscopic view of cells and nerves",
    "rayos X": "an x-ray scan of the human body",
    "oído interno": "a cross-section illustration of the inner ear and cochlea",
}

# 07-11: puntaje logístico de «mismo lugar» por par + enlace PROMEDIO (no union-find: encadenaba consultorio →
# cocina → porche en S19). Rasgos: sig, sigf, hist, orb/60 (tope 1), orb >= 10, dcls, dbg.
# v1: 9 refs filmadas, LOO F1 0,934. v3 (07-11 tarde): 13 refs = + 4 ANIMADAS/3D (S03, S05, S21, PR05; S05 corregida
# por Leandro: P1, P2, P4 consultorios distintos). Antes de DINOv2: F1 0,794 (S05 0,35 · PR05 0,35 · S03 0,22);
# con DINOv2: F1 0,860 (precisión 0,904, recall 0,820), LOO 0,838; S05 0,54 · PR05 0,46 · S03 0,40 · S19 0,73;
# filmadas igual (S07 0,92 · S09 0,99 · S13 0,98 · O05/PR03 1,0). El peso negativo de sig = colineal con dcls.
COEF = (-5.194, 6.561, 2.324, 1.397, 1.284, 9.058, 0.553)
INTERCEPTO = -7.82
U_PROB = 0.7          # enlace promedio: dos grupos se unen si su probabilidad media de «mismo lugar» es >= 0,7
U_DUDA = 0.5          # par de planos en grupos DISTINTOS con probabilidad >= 0,5 → DUDOSO (el agente mira)

LUGARES = {
    "cocina": "a photo of a kitchen",
    "consultorio": "a doctor's office or medical consulting room",
    "living": "a living room with a sofa",
    "dormitorio": "a bedroom with a bed",
    "baño": "a bathroom",
    "auto": "the inside of a car",
    "oficina / escritorio": "an office with a desk and a computer",
    "depósito": "a warehouse or storage room with boxes",
    "negocio": "a shop or a store",
    "jardín / patio": "a garden or a backyard",
    "calle": "a street outdoors in a city",
    "fondo liso": "a plain studio background wall",
    "hospital": "a hospital room",
    "estudio de podcast": "a podcast studio with microphones",
    "entrada de casa": "the front door entrance of a house",
    "comedor": "a dining room with a table",
    "laboratorio": "a laboratory",
    "pizarra": "a classroom with a whiteboard",
    "biblioteca": "a room with bookshelves",
    "exterior / naturaleza": "nature outdoors, trees and sky",
}


# ------------------------------------------------------------------------------------------------ cuadros
def tiempos(t0, t1):
    d = t1 - t0
    return [(t0 + t1) / 2] if d < 0.5 else [t0 + 0.2 * d, (t0 + t1) / 2, t0 + 0.8 * d]


def leer_cuadros(video, objetivos, dur):
    """{índice de cuadro a FPS_DEC: BGR} para los tiempos pedidos (una sola pasada de ffmpeg, sin disco)."""
    import subprocess
    quiero = {min(int(round(t * FPS_DEC)), max(int(dur * FPS_DEC) - 1, 0)) for t in objetivos}
    cmd = ["ffmpeg", "-v", "quiet", "-t", str(dur + 0.2), "-i", str(video), "-an", "-vf",
           f"fps={FPS_DEC},scale={W}:{H}:flags=area", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"]
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    out, i, n = {}, 0, W * H * 3
    try:
        while len(out) < len(quiero):
            b = pr.stdout.read(n)
            if len(b) < n:
                break
            if i in quiero:
                out[i] = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
            i += 1
    finally:
        pr.kill()
        pr.wait()
    return out


def mascara(bgr, t, yolo, ocr):
    """True = FONDO (sin personas ni textos)."""
    m = np.ones(bgr.shape[:2], bool)
    r = yolo(bgr, verbose=False, conf=0.3, device=0)[0]
    if r.boxes is not None:
        for x0, y0, x1, y1 in r.boxes.xyxy.cpu().numpy():
            dx, dy = 0.04 * (x1 - x0), 0.03 * (y1 - y0)
            m[max(0, int(y0 - dy)):int(y1 + dy), max(0, int(x0 - dx)):int(x1 + dx)] = False
    for ln in ocr:
        if abs(ln["t"] - t) <= 0.5:
            x0, y0, x1, y1 = ln["x0"] * W, ln["y0"] * H, ln["x1"] * W, ln["y1"] * H
            m[max(0, int(y0 - 6)):int(y1 + 6), max(0, int(x0 - 6)):int(x1 + 6)] = False
    return m


def miniatura(bgr):
    """Gris 36×64 centrado y normalizado (producto punto = correlación): el MISMO clip ≥ 0,95, otro clip del mismo
    lugar ≪ (la persona y la cámara se movieron)."""
    import cv2
    g = cv2.cvtColor(cv2.resize(bgr, (36, 64), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = (g - g.mean()).ravel()
    return g / (np.linalg.norm(g) + 1e-6)


def hist_fondo(bgr, m):
    import cv2
    if m.sum() < 500:
        return None
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    h = cv2.calcHist([hsv], [0, 1, 2], m.astype(np.uint8), [16, 6, 6], [0, 180, 0, 256, 0, 256])
    return cv2.normalize(h, h).flatten()


# ------------------------------------------------------------------------------------------------ rasgos
def dino_cuadros(torch, dino, rgbs, mks):
    """DINOv2 por cuadro: (CLS normalizado, promedio normalizado de los parches de FONDO). Un parche es fondo si ≥ 50 %
    de sus píxeles lo son; con < 20 parches de fondo se promedian todos."""
    from PIL import Image
    gw, gh = DINO_W // 14, DINO_H // 14
    media = torch.tensor([0.485, 0.456, 0.406], device="cuda").view(1, 3, 1, 1)
    desv = torch.tensor([0.229, 0.224, 0.225], device="cuda").view(1, 3, 1, 1)
    C, B = [], []
    for a in range(0, len(rgbs), 32):
        x = np.stack([np.asarray(Image.fromarray(im).resize((DINO_W, DINO_H), Image.BICUBIC)) for im in rgbs[a:a + 32]])
        x = torch.from_numpy(x).cuda().permute(0, 3, 1, 2).float() / 255
        with torch.no_grad():
            h = dino(pixel_values=((x - media) / desv).half()).last_hidden_state.float()
        c = h[:, 0]
        P = h[:, 1:]
        P = P / P.norm(dim=-1, keepdim=True)
        for j, mk in enumerate(mks[a:a + 32]):
            g = np.asarray(Image.fromarray(mk.astype(np.uint8) * 255).resize((gw, gh), Image.BOX)) >= 128
            sel = torch.from_numpy(g.reshape(-1)).cuda()
            b = P[j][sel].mean(0) if int(sel.sum()) >= 20 else P[j].mean(0)
            B.append((b / b.norm()).cpu().numpy())
        C.append((c / c.norm(dim=-1, keepdim=True)).cpu().numpy())
    return np.concatenate(C), np.stack(B)


def rasgos(video, planos, dur, ocr, yolo, siglip, dino=None):
    """Por cuadro: plano, t, emb (entero), embf (fondo), dcls/dbg (DINOv2), hist, fondo_frac, ORB (kp, desc)."""
    import cv2
    from PIL import Image
    torch, m, proc = siglip
    filas = []
    for k, p in enumerate(planos):
        for t in tiempos(float(p["t0"]), float(p["t1"])):
            filas.append({"plano": k, "t": t})
    cuadros = leer_cuadros(video, [f["t"] for f in filas], dur)
    orb = cv2.ORB_create(nfeatures=600)
    ims, imsf, rgbs, mks = [], [], [], []
    for f in filas:
        i = min(int(round(f["t"] * FPS_DEC)), max(int(dur * FPS_DEC) - 1, 0))
        bgr = cuadros.get(i)
        if bgr is None:
            bgr = cuadros[min(cuadros, key=lambda j: abs(j - i))]
        mk = mascara(bgr, f["t"], yolo, ocr)
        f["fondo_frac"] = round(float(mk.mean()), 3)
        f["hist"] = hist_fondo(bgr, mk)
        g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        kp, de = orb.detectAndCompute(g, mk.astype(np.uint8) * 255)
        f["kp"] = np.float32([q.pt for q in kp]) if kp else np.zeros((0, 2), np.float32)
        f["de"] = de
        f["th"], f["thf"] = miniatura(bgr), miniatura(bgr[:, ::-1])
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        rgbs.append(rgb)
        mks.append(mk)
        ims.append(Image.fromarray(rgb))
        tap = rgb.copy()
        tap[~mk] = 127
        imsf.append(Image.fromarray(tap))
    E, Ef = [], []
    for a in range(0, len(ims), 32):
        for lista, dst in ((ims, E), (imsf, Ef)):
            x = proc(images=lista[a:a + 32], return_tensors="pt")["pixel_values"].cuda().half()
            with torch.no_grad():
                e = m.get_image_features(pixel_values=x)
            e = e.pooler_output if hasattr(e, "pooler_output") else e
            e = e / e.norm(dim=-1, keepdim=True)
            dst.append(e.float().cpu().numpy())
    E, Ef = np.concatenate(E), np.concatenate(Ef)
    for f, e, ef in zip(filas, E, Ef):
        f["emb"], f["embf"] = e, ef
    if dino is not None:
        DC, DB = dino_cuadros(torch, dino, rgbs, mks)
        for f, c, b in zip(filas, DC, DB):
            f["dcls"], f["dbg"] = c, b
        # v4: el cuadro ESPEJADO (mismo clip dado vuelta) y los 4 CUARTOS del cuadro del medio (mosaico 2×2)
        DF, _ = dino_cuadros(torch, dino, [im[:, ::-1].copy() for im in rgbs], [mk[:, ::-1].copy() for mk in mks])
        for f, c in zip(filas, DF):
            f["dclsf"] = c
        medio = {}
        for i, f in enumerate(filas):
            medio.setdefault(f["plano"], []).append(i)
        hh, ww = rgbs[0].shape[:2]
        cuartos, de = [], []
        for k, idx in medio.items():
            i = idx[len(idx) // 2]
            for y0, x0 in ((0, 0), (0, ww // 2), (hh // 2, 0), (hh // 2, ww // 2)):
                q = cv2.resize(rgbs[i][y0:y0 + hh // 2, x0:x0 + ww // 2], (ww, hh), interpolation=cv2.INTER_CUBIC)
                cuartos.append(q)
            de.append(i)
        QC, _ = dino_cuadros(torch, dino, cuartos, [np.ones((hh, ww), bool)] * len(cuartos))
        for j, i in enumerate(de):
            filas[i]["q_cls"] = QC[4 * j:4 * j + 4]
            filas[i]["q_th"] = np.stack([miniatura(cv2.cvtColor(q, cv2.COLOR_RGB2BGR)) for q in cuartos[4 * j:4 * j + 4]])
    return filas


def textos_lugares(siglip, frases=None):
    torch, m, proc = siglip
    frases = list(LUGARES.values()) if frases is None else list(frases)
    t = proc(text=frases, padding="max_length", max_length=64, return_tensors="pt").to(m.device)
    with torch.no_grad():
        e = m.get_text_features(input_ids=t["input_ids"])
    e = e.pooler_output if hasattr(e, "pooler_output") else e
    e = e / e.norm(dim=-1, keepdim=True)
    return e.float().cpu().numpy()


def orb_inliers(a, b):
    import cv2
    if a["de"] is None or b["de"] is None or len(a["de"]) < 8 or len(b["de"]) < 8:
        return 0
    bf = cv2.BFMatcher(cv2.NORM_HAMMING)
    mm = bf.knnMatch(a["de"], b["de"], k=2)
    buenos = [x[0] for x in mm if len(x) == 2 and x[0].distance < 0.75 * x[1].distance]
    if len(buenos) < 8:
        return 0
    pa = a["kp"][[x.queryIdx for x in buenos]]
    pb = b["kp"][[x.trainIdx for x in buenos]]
    Hm, ok = cv2.findHomography(pa, pb, cv2.RANSAC, 6.0)
    if Hm is None:
        return 0
    # una homografía casi nula (todo el fondo a un punto) o con escala absurda no es el mismo lugar
    det = float(np.linalg.det(Hm[:2, :2]))
    if not 0.2 < det < 5:
        return 0
    return int(ok.sum())


def pares(filas, n):
    """Matrices n×n por plano (máximo sobre sus cuadros): sig, sigf, hist, orb, dcls, dbg, y fondo_frac por plano."""
    import cv2
    por = [[] for _ in range(n)]
    for i, f in enumerate(filas):
        por[f["plano"]].append(i)
    E = np.stack([f["emb"] for f in filas])
    Ef = np.stack([f["embf"] for f in filas])
    SE, SF = E @ E.T, Ef @ Ef.T
    DC = np.stack([f["dcls"] for f in filas]) if "dcls" in filas[0] else None
    SDC = DC @ DC.T if DC is not None else None
    SDB = (lambda X: X @ X.T)(np.stack([f["dbg"] for f in filas])) if DC is not None else None
    M = {k: np.zeros((n, n), np.float32) for k in RASGOS}
    for a in range(n):
        for b in range(a + 1, n):
            ia, ib = por[a], por[b]
            M["sig"][a, b] = SE[np.ix_(ia, ib)].max()
            if SDC is not None:
                M["dcls"][a, b] = SDC[np.ix_(ia, ib)].max()
                M["dbg"][a, b] = SDB[np.ix_(ia, ib)].max()
            sf = SF[np.ix_(ia, ib)]
            M["sigf"][a, b] = sf.max()
            hs = [cv2.compareHist(filas[x]["hist"], filas[y]["hist"], cv2.HISTCMP_CORREL)
                  for x in ia for y in ib if filas[x]["hist"] is not None and filas[y]["hist"] is not None]
            M["hist"][a, b] = max(hs) if hs else 0.0
            if M["sigf"][a, b] >= 0.6:       # ORB sólo donde SigLIP no descarta: el par de cuadros más parecido
                x, y = np.unravel_index(int(sf.argmax()), sf.shape)
                M["orb"][a, b] = orb_inliers(filas[ia[x]], filas[ib[y]])
    if "th" in filas[0] and DC is not None and "dclsf" in filas[0]:   # v4: mismo clip / espejo / mosaico
        TH, THF = np.stack([f["th"] for f in filas]), np.stack([f["thf"] for f in filas])
        DCF = np.stack([f["dclsf"] for f in filas])
        SN, SNF, SDF = TH @ TH.T, TH @ THF.T, DC @ DCF.T
        for k in ("nn", "nf", "df"):
            M[k] = np.zeros((n, n), np.float32)
        for a in range(n):
            for b in range(a + 1, n):
                ia, ib = por[a], por[b]
                M["nn"][a, b] = SN[np.ix_(ia, ib)].max()
                M["nf"][a, b] = SNF[np.ix_(ia, ib)].max()
                M["df"][a, b] = SDF[np.ix_(ia, ib)].max()
    for k in M:
        M[k] = M[k] + M[k].T
    if "nn" in M:
        kk = np.array([f["plano"] for f in filas])
        qm, qd, qn = np.full((n, 4), -1, np.int32), np.zeros((n, 4), np.float32), np.zeros((n, 4), np.float32)
        for f in filas:
            if "q_cls" not in f:
                continue
            s, s2 = f["q_cls"] @ DC.T, f["q_th"] @ TH.T
            s[:, kk == f["plano"]], s2[:, kk == f["plano"]] = -1, -1
            for q in range(4):
                j = int(s[q].argmax())
                qm[f["plano"], q], qd[f["plano"], q], qn[f["plano"], q] = kk[j], s[q, j], s2[q, j]
        M["q_mejor"], M["q_d"], M["q_n"] = qm, qd, qn
    ff = np.array([max(filas[i]["fondo_frac"] for i in por[k]) for k in range(n)], np.float32)
    return M, ff


# ------------------------------------------------------------------------------------------------ grupos
def sin_lugar(p, anat=None, u_anat=None):
    """True = el plano no se compara (no tiene lugar). Placa siempre; 3D/ilustración sólo si es ANATÓMICO
    (`anat` > U_ANAT). Sin `anat` (caché vieja) → como v1: todo 3D/ilustración fuera."""
    if p.get("quien") == "placa" or p.get("tipo_imagen") in SIEMPRE_SIN_LUGAR:
        return True
    if p.get("tipo_imagen") in ANIMABLE:
        return anat is None or float(anat) > (U_ANAT if u_anat is None else u_anat)
    return False


def rasgos_par(M, a, b):
    o = float(M["orb"][a, b])
    return [float(M["sig"][a, b]), float(M["sigf"][a, b]), float(M["hist"][a, b]), min(o, 60) / 60, float(o >= 10),
            float(M["dcls"][a, b]), float(M["dbg"][a, b])]


def prob_matriz(M, coef=COEF, b0=INTERCEPTO):
    """n×n probabilidad de «mismo lugar» (logística sobre los rasgos del par)."""
    o = M["orb"].astype(np.float64)
    z = (b0 + coef[0] * M["sig"] + coef[1] * M["sigf"] + coef[2] * M["hist"] + coef[3] * np.minimum(o, 60) / 60
         + coef[4] * (o >= 10) + coef[5] * M["dcls"] + coef[6] * M["dbg"])
    P = 1 / (1 + np.exp(-z))
    np.fill_diagonal(P, 1.0)
    return P


def agrupar(M, planos, coef=COEF, b0=INTERCEPTO, u_prob=U_PROB, anat=None, u_anat=None):
    """-> (grupo por plano [int o None], pares dudosos [(a, b, p)]). Enlace promedio sobre 1 - P; fuera los planos
    sin lugar (`sin_lugar()`: placa; 3D/ilustración anatómicos)."""
    from scipy.cluster.hierarchy import fcluster, linkage
    from scipy.spatial.distance import squareform
    n = len(planos)
    P = prob_matriz(M, coef, b0)
    keep = [k for k, p in enumerate(planos) if not sin_lugar(p, None if anat is None else anat[k], u_anat)]
    g = [None] * n
    if len(keep) == 1:
        g[keep[0]] = 0
    elif keep:
        D = 1 - P[np.ix_(keep, keep)]
        D = (D + D.T) / 2
        np.fill_diagonal(D, 0)
        c = fcluster(linkage(squareform(D, checks=False), method="average"), t=1 - u_prob, criterion="distance")
        for k, ci in zip(keep, c):
            g[k] = int(ci)
    dud = [(a, b, float(P[a, b])) for i, a in enumerate(keep) for b in keep[i + 1:]
           if g[a] != g[b] and P[a, b] >= U_DUDA]
    dud.sort(key=lambda x: -x[2])
    return g, dud


def resultado(ref, planos, g, dud):
    """Esquema de salida: espacios con ≥ 2 planos (E1, E2… por orden de aparición), plano → espacio, dudosos."""
    from collections import defaultdict
    miembros = defaultdict(list)
    for k, r in enumerate(g):
        if r is not None:
            miembros[r].append(k)
    grupos = sorted((v for v in miembros.values() if len(v) >= 2), key=lambda v: v[0])
    esp, por_plano = [], {}
    for i, ks in enumerate(grupos, 1):
        eid = f"E{i}"
        seg = sum(float(planos[k]["t1"]) - float(planos[k]["t0"]) for k in ks)
        esp.append({"id": eid, "planos": [k + 1 for k in ks], "seg": round(seg, 1)})
        for k in ks:
            por_plano[str(k + 1)] = eid
    dd = [{"planos": [a + 1, b + 1], "espacios": [por_plano.get(str(a + 1)), por_plano.get(str(b + 1))], "p": round(p, 2)}
          for a, b, p in dud]
    return {"ref": ref, "version": VERSION, "espacios": esp, "plano_espacio": por_plano,
            "sin_espacio": [k + 1 for k, r in enumerate(g) if r is None], "dudosos": dd[:40]}


def repetidos(M, planos):
    """v4 (07-11 noche): {"repetidos": [{"planos": [8, 51, 175], "espejo": [51, 175]}], "mosaicos": [{"plano": 125,
    "de": [122, 124, 119, 123], "cuadrantes": [122, 124, 119, 123]}]}. MISMO CLIP = el mismo video reusado (igual o espejado), no otro plano del mismo
    lugar: en la réplica no es otro prompt. Fuera los pares de a-roll que habla (la misma toma cortada en pedazos)."""
    if "nn" not in M:
        return {}
    n = len(planos)
    habla = {k for k, p in enumerate(planos) if p.get("quien") == "aroll" or p.get("hablando") or p.get("_hablando")
             or str((p.get("habla_camara") or {}).get("modo", "")).startswith("habla")}
    padre = list(range(n))

    def raiz(a):
        while padre[a] != a:
            padre[a] = padre[padre[a]]
            a = padre[a]
        return a
    for a in range(n):
        for b in range(a + 1, n):
            if a in habla and b in habla:
                continue
            igual = M["nn"][a, b] >= U_REP_N and M["dcls"][a, b] >= U_REP_D
            espejo = (not igual and M["nf"][a, b] >= U_REP_N and M["df"][a, b] >= U_REP_D
                      and M["nf"][a, b] > M["nn"][a, b] + 0.1)
            if igual or espejo:
                padre[raiz(a)] = raiz(b)
    from collections import defaultdict
    g = defaultdict(list)
    for k in range(n):
        g[raiz(k)].append(k)
    reps = []
    for ks in sorted((v for v in g.values() if len(v) > 1), key=lambda v: v[0]):
        k0 = ks[0]
        # espejado RESPECTO del 1.º del grupo (S05: P8 = P51 igual, nn 1,00 · P175 espejado, nf 1,00 / nn 0,51)
        e = {b for b in ks[1:] if M["nf"][k0, b] > M["nn"][k0, b]}
        reps.append({"planos": [k + 1 for k in ks], "espejo": sorted(k + 1 for k in e)})
    mos = []
    if "q_mejor" in M:
        for k in range(n):
            ok = [int(M["q_mejor"][k, q]) + 1 for q in range(4)
                  if M["q_mejor"][k, q] >= 0 and M["q_d"][k, q] >= U_MOS_D and M["q_n"][k, q] >= U_MOS_N]
            if len(ok) >= MOS_MIN:
                # `cuadrantes` = [arriba-izq, arriba-der, abajo-izq, abajo-der] (None = ese cuarto no coincide): `de`
                # sola pierde la posición cuando coinciden 3 de 4
                cu = [int(M["q_mejor"][k, q]) + 1 if M["q_mejor"][k, q] >= 0 and M["q_d"][k, q] >= U_MOS_D
                      and M["q_n"][k, q] >= U_MOS_N else None for q in range(4)]
                mos.append({"plano": k + 1, "de": ok, "cuadrantes": cu})
    return {"repetidos": reps, "mosaicos": mos}


def aplicar(planos, res):
    """`p["espacio"]` = "E2" (o None: lugar único / sin lugar) por plano, en el lugar. v4: `p["mismo_clip"]` =
    {"de": 8, "espejo": true} en los planos que reusan un clip anterior; `p["mosaico_de"]` = [122, 124, …]."""
    res = res or {}
    pe = res.get("plano_espacio") or {}
    rep = {}
    for r in res.get("repetidos") or []:
        for k in r["planos"][1:]:
            rep[k] = {"de": r["planos"][0], "espejo": k in r.get("espejo", [])}
    mos = {m["plano"]: m["de"] for m in res.get("mosaicos") or []}
    for k, p in enumerate(planos, 1):
        p["espacio"] = pe.get(str(k))
        if k in rep:
            p["mismo_clip"] = rep[k]
        if k in mos:
            p["mosaico_de"] = mos[k]
    return planos


def linea_md(res):
    """Una línea del `<ref>.md`."""
    if not res or not res.get("espacios"):
        return "Espacios (fondo comparado sin persona ni textos): ningún lugar se repite entre planos."
    f = lambda ns: ", ".join(map(str, ns[:12])) + (" …" if len(ns) > 12 else "")  # noqa: E731
    partes = [f"{e['id']} {e.get('lugar_tentativo', '')} planos {f(e['planos'])} ({e['seg']:.0f} s)".replace("  ", " ")
              for e in res["espacios"][:6]]
    out = "Espacios (mismo lugar = mismas palabras en los prompts): " + " · ".join(partes)
    if res.get("dudosos"):
        out += f" · DUDOSOS {len(res['dudosos'])} pares (mirar: " + ", ".join(
            f"{d['planos'][0]}~{d['planos'][1]}" for d in res["dudosos"][:5]) + ")"
    return out + linea_repetidos(res)


def linea_repetidos(res):
    """« · MISMO CLIP (reusado, no otro prompt): 8=51 esp=175 esp · … · MOSAICO 2×2: 125 = 122+124+119+123»."""
    out = ""
    reps = (res or {}).get("repetidos") or []
    if reps:
        f = lambda r: str(r["planos"][0]) + "".join(  # noqa: E731
            f"={k}{' esp' if k in r.get('espejo', []) else ''}" for k in r["planos"][1:])
        out += f" · MISMO CLIP reusado ({len(reps)}; no es otro prompt): " + " · ".join(f(r) for r in reps[:8]) \
            + (" …" if len(reps) > 8 else "")
    mos = (res or {}).get("mosaicos") or []
    if mos:
        out += " · MOSAICO 2×2 (se arma en edición con esos clips): " + " · ".join(
            f"{m['plano']} = {'+'.join(map(str, m['de']))}" for m in mos)
    return out


# ------------------------------------------------------------------------------------------------ correr
def cargar_modelos():
    import torch
    from transformers import AutoModel, AutoProcessor
    from ultralytics import YOLO
    m = AutoModel.from_pretrained(MODELO, dtype=torch.float16).cuda().eval()
    p = AutoProcessor.from_pretrained(MODELO)
    d = AutoModel.from_pretrained(DINO, dtype=torch.float16).cuda().eval()
    return YOLO(str(RAIZ / "yolov8n-pose.pt")), (torch, m, p), d


def clave_de(planos):
    """Caché válida mientras los planos sean los mismos (cantidad y bordes, a 2 decimales: `armar` redondea a 3)."""
    return "v%d|%d|%s" % (VERSION, len(planos), ",".join(f"{float(p['t0']):.2f}" for p in planos))


def calcular(video, ocr_json, planos, dur, cache_dir, modelos=None, ref=""):
    """Espacios de una ref (con caché de las matrices de pares en `cache_dir/espacios_pares.npz`).
    `modelos` = salida de `cargar_modelos()` (DENTRO de `with gpu`), o None si sólo se reagrupa desde la caché
    (→ None si no hay caché). `ocr_json` = `_work_sin_gemini/<ref>/ocr_denso.json` (los textos se tapan)."""
    if not planos:
        return None
    cache_dir = Path(cache_dir)
    cz = cache_dir / "espacios_pares.npz"
    clave = clave_de(planos)
    if cz.exists() and str(np.load(cz, allow_pickle=False)["clave"]) == clave:
        z = np.load(cz, allow_pickle=False)
        M = {k: z[k] for k in RASGOS + REP if k in z.files}
        lug = [str(x) for x in z["lugar"]]
        anat = z["anat"]
    else:
        if modelos is None:
            return None
        from scripts.comun import gpu_lock
        gpu_lock.exigir("espacios")
        yolo, siglip, dino = modelos
        oc = Path(ocr_json) if ocr_json else None
        ocr = json.loads(oc.read_text(encoding="utf-8")).get("lineas", []) if oc and oc.exists() else []
        filas = rasgos(Path(video), planos, dur, ocr, yolo, siglip, dino)
        M, ff = pares(filas, len(planos))
        T_lug = textos_lugares(siglip)
        T_anat = textos_lugares(siglip, ANATOMIA.values())
        lug, embp, anat = [], [], []
        for k in range(len(planos)):
            emb = np.mean([f["emb"] for f in filas if f["plano"] == k], axis=0)
            emb = emb / np.linalg.norm(emb)
            s_lug = T_lug @ emb
            lug.append(list(LUGARES)[int(s_lug.argmax())])
            embp.append(emb)
            anat.append(float((T_anat @ emb).max() - s_lug.max()))   # > 0: se parece más a anatomía que a un lugar
        embp, anat = np.stack(embp).astype(np.float16), np.array(anat, np.float32)
        cache_dir.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(cz, clave=np.array(clave), lugar=np.array(lug), fondo_frac=ff, embp=embp, anat=anat, **M)
    g, dud = agrupar(M, planos, anat=anat)
    res = resultado(ref, planos, g, dud)
    res.update(repetidos(M, planos))
    # nombre tentativo del espacio = el lugar SigLIP más votado entre sus planos
    from collections import Counter
    for e in res["espacios"]:
        e["lugar_tentativo"] = "≈ " + Counter(lug[n - 1] for n in e["planos"]).most_common(1)[0][0]
    return res


def refs_de(T, refs):
    an = Path(T) / "_referencias" / "_analisis"
    out = []
    for js in sorted(an.glob("*.json")):
        r = js.stem
        if r.startswith("_") or r.endswith(("_PLANOS", "_ESPACIOS")) or (refs and r not in refs):
            continue
        out.append(r)
    return out


def correr(T, refs, cache_raiz=None, forzar_gpu=True):
    """{ref: resultado}. Calcula con GPU las refs sin caché (un solo `with gpu` y una carga de modelos)."""
    from scripts.comun.gpu_lock import gpu
    T = Path(T)
    an = T / "_referencias" / "_analisis"
    out, faltan = {}, []
    datos = {}
    for r in refs_de(T, refs):
        d = json.loads((an / f"{r}.json").read_text(encoding="utf-8"))
        cd = Path(cache_raiz) / r if cache_raiz else an / "_work_sin_gemini" / r
        datos[r] = (d, cd)
        res = calcular(T / "_referencias" / f"{r}.mp4", an / "_work_sin_gemini" / r / "ocr_denso.json", d["planos"],
                       float(d["dur_s"]), cd, None, r)
        if res is None:
            faltan.append(r)
        else:
            out[r] = res
    if faltan and forzar_gpu:
        with gpu("espacios " + ",".join(faltan)):
            modelos = cargar_modelos()
            for r in faltan:
                t0 = time.time()
                d, cd = datos[r]
                out[r] = calcular(T / "_referencias" / f"{r}.mp4", an / "_work_sin_gemini" / r / "ocr_denso.json",
                                  d["planos"], float(d["dur_s"]), cd, modelos, r)
                print(f"[espacios {r}] {len(d['planos'])} planos en {time.time() - t0:.0f}s", flush=True)
            del modelos
            import torch
            torch.cuda.empty_cache()
    return out


# ------------------------------------------------------------------------------------------------ calibración
def evaluar():
    """Pares de planos con verdad (los dos en algún espacio de `analisis/verdad-espacios/<ref>.json`): precisión /
    recall de «mismo espacio» DESPUÉS de agrupar, con los coeficientes vigentes y leave-one-ref-out (re-ajuste sin la
    ref evaluada, sklearn)."""
    from sklearn.linear_model import LogisticRegression
    V = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (RAIZ / "analisis" / "verdad-espacios").glob("*.json")}
    if not V:
        sys.exit("sin verdad en analisis/verdad-espacios/")
    T = RAIZ.parent / "REPLICAS-LEAN"
    cache = RAIZ / "analisis" / "_banco" / "espacios" / "cache"
    correr(T, set(V), cache)                                      # llena la caché (GPU una vez)
    an = T / "_referencias" / "_analisis"
    D = {}
    for r, v in V.items():
        z = np.load(cache / r / "espacios_pares.npz", allow_pickle=False)
        D[r] = ({n: e["id"] for e in v["espacios"] for n in e["planos"]}, {k: z[k] for k in RASGOS},
                json.loads((an / f"{r}.json").read_text(encoding="utf-8"))["planos"], z["anat"], set(v.get("sin_espacio") or []))

    def xy(refs):
        X, Y = [], []
        for r in refs:
            lab, M, pl, _, _ = D[r]
            for a in range(len(pl)):
                for b in range(a + 1, len(pl)):
                    if a + 1 in lab and b + 1 in lab:
                        X.append(rasgos_par(M, a, b))
                        Y.append(lab[a + 1] == lab[b + 1])
        return np.array(X), np.array(Y)

    def contar(r, coef, b0):
        lab, M, pl, anat, sin = D[r]
        g, dud = agrupar(M, pl, coef, b0, anat=anat)
        tp = fp = fn = 0
        for a in range(len(pl)):
            for b in range(a + 1, len(pl)):
                if a + 1 in lab and b + 1 in lab:
                    y, p = lab[a + 1] == lab[b + 1], g[a] is not None and g[a] == g[b]
                    tp, fp, fn = tp + (y and p), fp + ((not y) and p), fn + (y and not p)
        return np.array([tp, fp, fn]), len(dud)

    def f1(t):
        pr, rc = t[0] / max(t[0] + t[1], 1), t[0] / max(t[0] + t[2], 1)
        return 2 * pr * rc / max(pr + rc, 1e-9), pr, rc
    tot, tot_loo, filas = np.zeros(3), np.zeros(3), []
    # 07-11 v2: planos SIN lugar en la verdad que el detector compara igual (3D anatómico «metido») y planos CON lugar
    # que el detector deja afuera (escena animada «perdida»)
    for r in sorted(D):
        lab, M, pl, anat, sin = D[r]
        fuera = {k + 1 for k, p in enumerate(pl) if sin_lugar(p, anat[k])}
        metidos, perdidos = sorted(sin - fuera), sorted(set(lab) & fuera)
        if metidos or perdidos:
            print(f"{r:5s} sin lugar comparados {len(metidos)} {metidos[:12]} · con lugar dejados fuera {len(perdidos)} {perdidos[:12]}")
    for r in sorted(D):
        t, nd = contar(r, COEF, INTERCEPTO)
        X, Y = xy([x for x in D if x != r])
        m = LogisticRegression(C=1.0, max_iter=1000, class_weight="balanced").fit(X, Y)
        tl, _ = contar(r, tuple(m.coef_[0]), float(m.intercept_[0]))
        tot, tot_loo = tot + t, tot_loo + tl
        print(f"{r:5s} vigente F1 {f1(t)[0]:.3f} (FP {t[1]}, FN {t[2]}) · LOO F1 {f1(tl)[0]:.3f} · pares dudosos {nd}")
        filas.append({"ref": r, "vigente": t.tolist(), "loo": tl.tolist(), "dudosos": nd})
    print("TOTAL vigente F1 %.3f precisión %.3f recall %.3f" % f1(tot))
    print("TOTAL LOO     F1 %.3f precisión %.3f recall %.3f" % f1(tot_loo))
    X, Y = xy(list(D))
    m = LogisticRegression(C=1.0, max_iter=1000, class_weight="balanced").fit(X, Y)
    print("coeficientes con las", len(D), "refs:", [round(float(x), 3) for x in m.coef_[0]], round(float(m.intercept_[0]), 3))
    dst = RAIZ / "analisis" / "_banco" / "espacios"
    (dst / "eval.json").write_text(json.dumps({"refs": filas, "vigente": f1(tot), "loo": f1(tot_loo)},
                                              ensure_ascii=False, indent=1), encoding="utf-8")
    print("->", dst / "eval.json")


def main():
    import os
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if "--eval" in a:
        return evaluar()
    cache = a[a.index("--cache") + 1] if "--cache" in a else None
    sueltos = {a.index("--cache") + 1} if "--cache" in a else set()
    T = Path(a[0])
    refs = {x for i, x in enumerate(a[1:], 1) if not x.startswith("--") and i not in sueltos}
    for r, res in correr(T, refs, cache).items():
        print(f"{r}: {linea_md(res)}")


if __name__ == "__main__":
    main()
