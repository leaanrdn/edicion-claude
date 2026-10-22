"""Prototipo (09-10): RVM + residuo contra placa barata (sin isnet, sin pose, sin SAM). Offline sobre capas-*/ .
Uso: python proto_placa.py <carpeta capas-X> [--umbral 28] [--dil 40] [--ver]
"""
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from scipy import ndimage

D = Path(sys.argv[1])
UMB = float(sys.argv[sys.argv.index("--umbral") + 1]) if "--umbral" in sys.argv else 28
DIL = int(sys.argv[sys.argv.index("--dil") + 1]) if "--dil" in sys.argv else 40
dev = "cuda"
rvm = np.load(D / "capas_rvm.npy", mmap_mode="r")
obj_sam = np.load(D / "capas_obj.npy", mmap_mode="r") if (D / "capas_obj.npy").exists() else None
n, ph, pw = rvm.shape
print(D.name, rvm.shape, rvm.dtype)


def leer(path, w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={w}:{h}:flags=area", "-vsync", "0",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = []
    fb = w * h * 3
    while True:
        b = p.stdout.read(fb)
        if len(b) < fb:
            break
        out.append(np.frombuffer(b, np.uint8).reshape(h, w, 3).copy())
    return np.stack(out)


t0 = time.time()
fr = leer(D / "tramo.mp4", pw, ph)[:n]
print("frames", fr.shape, f"{time.time() - t0:.1f}s")
al = (np.asarray(rvm) > 127)


def placa(fr, al, k=30, dil=DIL):
    idx = np.linspace(0, len(fr) - 1, k).astype(int)
    pila = torch.empty((k, 3, ph, pw), dtype=torch.float16, device=dev)
    for j, i in enumerate(idx):
        x = torch.from_numpy(fr[i]).to(dev).permute(2, 0, 1).float()[None]
        x = F.avg_pool2d(x, 5, 1, 2)
        m = torch.from_numpy(al[i]).to(dev).float()[None, None]
        m = F.max_pool2d(m, 2 * dil + 1, 1, dil) > 0
        x = x.masked_fill(m, float("nan"))
        pila[j] = x[0].half()
    valid = (~torch.isnan(pila[:, 0])).sum(0)
    pl = torch.nanmedian(pila.float(), dim=0).values
    ok = valid >= max(5, k // 5)
    return torch.nan_to_num(pl), ok


torch.cuda.synchronize()
t0 = time.time()
pl, ok = placa(fr, al)
torch.cuda.synchronize()
print(f"placa {time.time() - t0:.2f}s elegible {100 * ok.float().mean().item():.0f}%")
t0 = time.time()
res = np.zeros((n, ph, pw), bool)
for i in range(n):
    x = torch.from_numpy(fr[i]).to(dev).permute(2, 0, 1).float()
    xs = F.avg_pool2d(x[None], 5, 1, 2)[0]
    d = (xs - pl).abs().amax(0)
    # croma: ignora sombra (brillo): residuo de color normalizado
    c = (d > UMB) & ok
    res[i] = c.cpu().numpy()
torch.cuda.synchronize()
print(f"residuo {time.time() - t0:.2f}s ({(time.time() - t0) / n * 1000:.1f} ms/cuadro con cpu)")

# candidato: residuo fuera de la persona, conexo a ella
old = None
alf = D / "tramo_alfa.mp4"
old = leer(alf, pw, ph)[..., 0][:n] > 127
iou = []
nuevo = np.zeros_like(al)
for i in range(n):
    r = res[i] & ~al[i]
    r = ndimage.binary_opening(r, iterations=2)
    near = ndimage.binary_dilation(al[i], iterations=6)
    lab, k = ndimage.label(r)
    keep = np.zeros_like(r)
    for j in np.unique(lab[near & r]):
        if j == 0:
            continue
        keep |= lab == j
    nuevo[i] = al[i] | keep
    # huecos: sólo si difieren de la placa (res) o chicos
    hu = ndimage.binary_fill_holes(nuevo[i]) & ~nuevo[i]
    if hu.any():
        lab2, k2 = ndimage.label(hu)
        area = np.bincount(lab2.ravel())
        dif = np.bincount(lab2.ravel(), weights=res[i].ravel().astype(float))
        tapar = (area <= 40) | (dif / np.maximum(area, 1) > 0.5)
        tapar[0] = False
        nuevo[i] |= tapar[lab2]


def stats(a, ref):
    inter = (a & ref).sum((1, 2))
    uni = (a | ref).sum((1, 2))
    return inter / np.maximum(uni, 1), (a & ~ref).mean((1, 2)) * 100, (ref & ~a).mean((1, 2)) * 100


for nom, a in (("RVM solo", al), ("RVM+placa", nuevo)):
    io, so, fa = stats(a, old)
    print(f"{nom:10s} vs viejo: IoU {io.mean() * 100:.2f}/{io.min() * 100:.2f} sobra {so.mean():.2f}/{so.max():.2f} falta {fa.mean():.2f}/{fa.max():.2f}")
if obj_sam is not None:
    conobj = np.asarray(obj_sam).reshape(n, -1).any(1)
    print("cuadros con objeto SAM:", int(conobj.sum()))
    if conobj.any():
        o = np.asarray(obj_sam)[conobj] > 0
        for nom, a in (("RVM solo", al), ("RVM+placa", nuevo), ("viejo", old)):
            cub = (a[conobj] & o).sum((1, 2)) / np.maximum(o.sum((1, 2)), 1)
            print(f"  objeto(SAM) cubierto por {nom:10s}: {cub.mean() * 100:.0f}/{cub.min() * 100:.0f}")
        io, so, fa = stats(nuevo[conobj], old[conobj])
        print(f"  en cuadros con objeto RVM+placa vs viejo: IoU {io.mean() * 100:.2f}/{io.min() * 100:.2f} sobra {so.mean():.2f}/{so.max():.2f}")
if "--ver" in sys.argv:
    np.save(D / "_proto_nuevo.npy", nuevo)
